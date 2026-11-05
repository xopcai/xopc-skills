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
    shape(payload, ["schemaVersion", "entity", "account", "currency", "cutoff", "bank_balance", "book_balance", "adjustments"], ["unresolved_items"])
    entity, currency = identity(payload)
    account = text(payload["account"])
    cutoff = iso_date(payload["cutoff"])
    bank, book = amount(payload["bank_balance"]), amount(payload["book_balance"])
    adjustments = payload["adjustments"]
    if not isinstance(adjustments, list) or len(adjustments) > 10000:
        raise ValueError("adjustment list required")
    ids = set()
    for item in adjustments:
        shape(item, ["id", "side", "category", "amount", "evidence"])
        item_id = text(item["id"])
        if item_id in ids:
            raise ValueError("duplicate item")
        ids.add(item_id)
        if item["side"] not in ["bank", "book"] or item["category"] not in ["timing", "correction"]:
            raise ValueError("invalid side or category")
        text(item["evidence"])
        value = amount(item["amount"])
        if item["side"] == "bank":
            bank += value
        else:
            book += value
    unresolved = unique_texts(payload.get("unresolved_items", []))
    if ids.intersection(unresolved):
        raise ValueError("item appears in adjustments and unresolved list")
    difference = bank - book
    return {"schemaVersion": 1, "entity": entity, "account": account,
            "currency": currency, "cutoff": cutoff,
            "adjusted_bank": format(bank, "f"), "adjusted_book": format(book, "f"),
            "difference": format(difference, "f"), "arithmetic_equal": difference == 0,
            "unresolved_count": len(unresolved), "arithmetic_only": True,
            "posting_authorized": False}


if __name__ == "__main__":
    sys.exit(main())
