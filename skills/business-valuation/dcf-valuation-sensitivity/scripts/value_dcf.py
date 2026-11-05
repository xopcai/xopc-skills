#!/usr/bin/env python3
"""XOPC-authored local numerical reference. Apache-2.0, Copyright (c) 2026 XOPC.

Reads explicit JSON, prints numerical checks only; no workbook/data-system writes.
"""
import argparse
import json
import re
import sys
from decimal import Decimal, localcontext
from pathlib import Path


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("nonempty text required")
    return value.strip()


def shape(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("missing or unknown fields")


def amount(value, nonnegative=False):
    if not isinstance(value, str) or not re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]{1,12})?", value):
        raise ValueError("plain decimal string required")
    result = Decimal(value)
    if result.copy_abs() > Decimal("1e18") or (nonnegative and result < 0):
        raise ValueError("amount outside limits")
    return result


def year(value):
    if type(value) is not int or not 1 <= value <= 9999:
        raise ValueError("integer year required")
    return value


def context_fields(payload):
    if type(payload["schemaVersion"]) is not int or payload["schemaVersion"] != 1:
        raise ValueError("schema version must be 1")
    for field in ("entity", "unit", "evidence"):
        text(payload[field])
    if not re.fullmatch(r"[A-Z]{3}", text(payload["currency"])):
        raise ValueError("uppercase currency label required")


def numbers(obj, keys, positives=()):
    shape(obj, keys)
    return {key: amount(obj[key], key in positives) for key in keys}


def output_number(value):
    return format(value, "f")


def pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON field")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("nonstandard JSON constant")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"),
                             object_pairs_hook=pairs, parse_constant=reject_constant)
        with localcontext() as context:
            context.prec = 50
            result = calculate(payload)
    except (OSError, UnicodeError, ValueError, TypeError):
        print("Invalid model input: verify documented fields, periods, decimal strings, limits and method conventions.", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


BRIDGE = ("cash", "non_operating_assets", "debt", "preferred", "non_controlling_interest", "diluted_shares")


def rate(value, wacc=False):
    result = amount(value)
    if (wacc and not 0 < result < 1) or (not wacc and not -1 < result < 1):
        raise ValueError("rate outside supported limits")
    return result


def axis(values, wacc=False):
    if not isinstance(values, list) or not 1 <= len(values) <= 31:
        raise ValueError("one to thirty-one axis values required")
    parsed = [rate(value, wacc) for value in values]
    if len(set(parsed)) != len(parsed):
        raise ValueError("duplicate sensitivity value")
    return parsed


def valuation(flows, wacc, growth, bridge):
    explicit = sum(flow / (1 + wacc) ** (index + 1) for index, flow in enumerate(flows))
    terminal_fcff = flows[-1] * (1 + growth)
    terminal = terminal_fcff / (wacc - growth)
    pv_terminal = terminal / (1 + wacc) ** len(flows)
    ev = explicit + pv_terminal
    equity = ev + bridge["cash"] + bridge["non_operating_assets"] - bridge["debt"] - bridge["preferred"] - bridge["non_controlling_interest"]
    return {"pv_explicit": explicit, "terminal_fcff": terminal_fcff, "terminal_value": terminal,
            "pv_terminal": pv_terminal, "enterprise_value": ev, "equity_value": equity,
            "per_share": equity / bridge["diluted_shares"]}


def calculate(payload):
    shape(payload, ("schemaVersion", "entity", "currency", "unit", "evidence", "valuation_year", "discount_convention", "forecast", "wacc", "terminal_growth", "bridge", "sensitivity"))
    context_fields(payload)
    last_year = year(payload["valuation_year"])
    if payload["discount_convention"] != "end_year":
        raise ValueError("only full annual end-year convention supported")
    forecasts = payload["forecast"]
    if not isinstance(forecasts, list) or not 1 <= len(forecasts) <= 30:
        raise ValueError("one to thirty forecasts required")
    flows, forecast_result = [], []
    wacc, growth = rate(payload["wacc"], True), rate(payload["terminal_growth"])
    if wacc <= growth:
        raise ValueError("base WACC must exceed growth")
    for forecast in forecasts:
        shape(forecast, ("year", "ebit", "operating_cash_tax", "da", "capex", "delta_nwc"))
        current_year = year(forecast["year"])
        if current_year != last_year + 1:
            raise ValueError("consecutive annual forecasts required")
        values = {k: amount(forecast[k], k in ("da", "capex")) for k in ("ebit", "operating_cash_tax", "da", "capex", "delta_nwc")}
        flow = values["ebit"] - values["operating_cash_tax"] + values["da"] - values["capex"] - values["delta_nwc"]
        flows.append(flow)
        forecast_result.append({"year": current_year, "fcff": output_number(flow),
                                "discount_exponent": len(flows),
                                "pv_fcff": output_number(flow / (1 + wacc) ** len(flows))})
        last_year = current_year
    bridge = numbers(payload["bridge"], BRIDGE, BRIDGE)
    if bridge["diluted_shares"] <= 0:
        raise ValueError("positive diluted shares required")
    shape(payload["sensitivity"], ("wacc", "terminal_growth"))
    wacc_axis = axis(payload["sensitivity"]["wacc"], True)
    growth_axis = axis(payload["sensitivity"]["terminal_growth"])
    if wacc not in wacc_axis or growth not in growth_axis:
        raise ValueError("base rates must be included in sensitivity")
    base = valuation(flows, wacc, growth, bridge)
    grid = []
    for discount in wacc_axis:
        row = []
        for terminal_growth in growth_axis:
            if discount <= terminal_growth:
                row.append({"status": "invalid_rate_pair", "enterprise_value": None, "equity_value": None, "per_share": None})
            else:
                values = valuation(flows, discount, terminal_growth, bridge)
                row.append({"status": "calculated", **{k: output_number(values[k]) for k in ("enterprise_value", "equity_value", "per_share")}})
        grid.append(row)
    return {"schemaVersion": 1, "currency": payload["currency"], "unit": payload["unit"],
            "discount_convention": "end_year", "forecast": forecast_result,
            "base": {k: output_number(v) for k, v in base.items()},
            "terminal_contribution_ratio": output_number(base["pv_terminal"] / base["enterprise_value"]) if base["enterprise_value"] else None,
            "bridge": {k: output_number(v) for k, v in bridge.items()},
            "sensitivity": {"wacc": [output_number(v) for v in wacc_axis], "terminal_growth": [output_number(v) for v in growth_axis], "cells": grid},
            "review_flags": {"nonpositive_terminal_fcff": base["terminal_fcff"] <= 0, "negative_equity": base["equity_value"] < 0},
            "arithmetic_only": True, "workbook_recalculated": False, "investment_recommendation": False}


if __name__ == "__main__":
    sys.exit(main())
