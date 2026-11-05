#!/usr/bin/env python3
"""XOPC-authored local arithmetic checker. Apache-2.0, Copyright (c) 2026 XOPC.

Read one explicit JSON input; no posting, network access or source mutation.
"""
import argparse
import json
import re
import sys
from datetime import date
from decimal import Decimal, localcontext
from pathlib import Path


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("nonempty text required")
    return value.strip()


def amount(value, nonnegative=False):
    if not isinstance(value, str) or not re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]{1,6})?", value):
        raise ValueError("decimal amount string required")
    value = Decimal(value)
    if abs(value) > Decimal("1e15") or (nonnegative and value < 0):
        raise ValueError("amount outside supported limits")
    return value


def shape(value, required, optional=()):
    if not isinstance(value, dict) or not set(required) <= set(value) or set(value) - set(required) - set(optional):
        raise ValueError("invalid object fields")


def unique_texts(values, nonempty=False):
    if not isinstance(values, list) or (nonempty and not values):
        raise ValueError("list required")
    values = [text(value) for value in values]
    if len(set(values)) != len(values):
        raise ValueError("duplicate identifier")
    return values


def identity(payload):
    if type(payload["schemaVersion"]) is not int or payload["schemaVersion"] != 1:
        raise ValueError("schema version must be 1")
    entity = text(payload["entity"])
    currency = text(payload["currency"])
    if not re.fullmatch(r"[A-Z]{3}", currency):
        raise ValueError("currency label required")
    return entity, currency


def iso_date(value):
    value = text(value)
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("ISO date required")
    date.fromisoformat(value)
    return value


def reject_constant(value):
    raise ValueError("nonstandard JSON constant")


def object_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate object field")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"),
                             parse_constant=reject_constant, object_pairs_hook=object_pairs)
        with localcontext() as context:
            context.prec = 50
            result = check(payload)
    except (OSError, UnicodeError, ValueError, TypeError):
        print("Invalid input: check the documented scope, fields, identifiers, dates and decimal-string amounts.", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


def check(payload):
    shape(payload, ["schemaVersion", "entity", "period", "posting_date", "currency", "memo", "allowed_accounts", "lines"])
    entity, currency = identity(payload)
    period = text(payload["period"])
    posting = iso_date(payload["posting_date"])
    if posting[:7] != period:
        raise ValueError("date outside period")
    text(payload["memo"])
    allowed = set(unique_texts(payload["allowed_accounts"], nonempty=True))
    lines = payload["lines"]
    if not isinstance(lines, list) or not 2 <= len(lines) <= 10000:
        raise ValueError("two or more draft lines required")
    debit_total = credit_total = Decimal(0)
    ids = set()
    for line in lines:
        shape(line, ["id", "account", "debit", "credit", "evidence"])
        line_id = text(line["id"])
        if line_id in ids:
            raise ValueError("duplicate line")
        ids.add(line_id)
        if text(line["account"]) not in allowed:
            raise ValueError("account not in supplied mapping")
        text(line["evidence"])
        debit, credit = amount(line["debit"], True), amount(line["credit"], True)
        if (debit > 0) == (credit > 0):
            raise ValueError("exactly one positive side per line required")
        debit_total += debit
        credit_total += credit
    difference = debit_total - credit_total
    return {"schemaVersion": 1, "entity": entity, "currency": currency,
            "period": period, "posting_date": posting,
            "debit_total": format(debit_total, "f"), "credit_total": format(credit_total, "f"),
            "difference": format(difference, "f"), "balanced": difference == 0,
            "arithmetic_only": True, "posting_authorized": False}


if __name__ == "__main__":
    sys.exit(main())
