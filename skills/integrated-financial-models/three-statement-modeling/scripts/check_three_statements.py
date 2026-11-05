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


BALANCE = ("cash", "ar", "inventory", "ppe", "other_assets", "ap", "other_liabilities", "debt", "contributed_capital", "retained_earnings")
INCOME = ("revenue", "cost_of_sales", "operating_expenses", "da", "interest", "tax", "net_income")
CASH_FLOW = ("net_income", "da", "delta_ar", "delta_inventory", "delta_ap", "other_operating", "capex", "other_investing", "borrowings", "repayments", "equity_issued", "dividends", "other_financing", "cfo", "cfi", "cff", "ending_cash")
ROLL = ("ppe_depreciation", "ppe_other", "debt_other", "capital_other", "retained_earnings_other")


def bs_residual(bs):
    return (sum(bs[k] for k in ("cash", "ar", "inventory", "ppe", "other_assets"))
            - sum(bs[k] for k in ("ap", "other_liabilities", "debt", "contributed_capital", "retained_earnings")))


def calculate(payload):
    shape(payload, ("schemaVersion", "entity", "currency", "unit", "evidence", "opening_year", "tolerance", "opening", "periods"))
    context_fields(payload)
    last_year = year(payload["opening_year"])
    tolerance = amount(payload["tolerance"], True)
    if tolerance > 1:
        raise ValueError("tolerance must not exceed one monetary unit")
    previous = numbers(payload["opening"], BALANCE)
    periods = payload["periods"]
    if not isinstance(periods, list) or not 1 <= len(periods) <= 30:
        raise ValueError("one to thirty periods required")
    opening_residual = bs_residual(previous)
    all_pass = abs(opening_residual) <= tolerance
    results = []
    for period in periods:
        shape(period, ("year", "income_statement", "cash_flow", "balance_sheet", "roll_forward"))
        current_year = year(period["year"])
        if current_year != last_year + 1:
            raise ValueError("consecutive annual periods required")
        income = numbers(period["income_statement"], INCOME)
        cf = numbers(period["cash_flow"], CASH_FLOW, ("da", "capex", "borrowings", "repayments", "equity_issued", "dividends"))
        bs = numbers(period["balance_sheet"], BALANCE)
        roll = numbers(period["roll_forward"], ROLL, ("ppe_depreciation",))
        residuals = {
            "balance_sheet": bs_residual(bs),
            "income_subtotal": income["net_income"] - (income["revenue"] - income["cost_of_sales"] - income["operating_expenses"] - income["da"] - income["interest"] - income["tax"]),
            "net_income_link": cf["net_income"] - income["net_income"],
            "da_link": cf["da"] - income["da"],
            "cfo_components": cf["cfo"] - (cf["net_income"] + cf["da"] - cf["delta_ar"] - cf["delta_inventory"] + cf["delta_ap"] + cf["other_operating"]),
            "cfi_components": cf["cfi"] - (-cf["capex"] + cf["other_investing"]),
            "cff_components": cf["cff"] - (cf["borrowings"] - cf["repayments"] + cf["equity_issued"] - cf["dividends"] + cf["other_financing"]),
            "cash_roll_forward": cf["ending_cash"] - (previous["cash"] + cf["cfo"] + cf["cfi"] + cf["cff"]),
            "cash_tie": bs["cash"] - cf["ending_cash"],
            "ar_change": bs["ar"] - previous["ar"] - cf["delta_ar"],
            "inventory_change": bs["inventory"] - previous["inventory"] - cf["delta_inventory"],
            "ap_change": bs["ap"] - previous["ap"] - cf["delta_ap"],
            "ppe_roll_forward": bs["ppe"] - (previous["ppe"] + cf["capex"] - roll["ppe_depreciation"] + roll["ppe_other"]),
            "debt_roll_forward": bs["debt"] - (previous["debt"] + cf["borrowings"] - cf["repayments"] + roll["debt_other"]),
            "capital_roll_forward": bs["contributed_capital"] - (previous["contributed_capital"] + cf["equity_issued"] + roll["capital_other"]),
            "retained_earnings_roll_forward": bs["retained_earnings"] - (previous["retained_earnings"] + income["net_income"] - cf["dividends"] + roll["retained_earnings_other"]),
        }
        passed = all(abs(value) <= tolerance for value in residuals.values())
        all_pass = all_pass and passed
        results.append({"year": current_year, "residuals": {k: output_number(v) for k, v in residuals.items()},
                        "checks_within_tolerance": passed, "negative_cash": bs["cash"] < 0})
        previous, last_year = bs, current_year
    return {"schemaVersion": 1, "opening_balance_residual": output_number(opening_residual),
            "tolerance": output_number(tolerance), "periods": results,
            "all_checks_within_tolerance": all_pass, "arithmetic_only": True,
            "workbook_recalculated": False, "accounting_approved": False}


if __name__ == "__main__":
    sys.exit(main())
