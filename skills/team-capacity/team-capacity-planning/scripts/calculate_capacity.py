#!/usr/bin/env python3
"""XOPC-authored capacity arithmetic; Apache-2.0, Copyright (c) 2026 XOPC.

Read normalized local role-period pools; never pool away specialist deficits.
"""
import argparse
import json
import sys
from decimal import Decimal, InvalidOperation, localcontext
from pathlib import Path

HOURS = ("gross_hours", "leave_hours", "overhead_hours", "reserve_hours",
         "committed_hours", "proposed_hours")


def number(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, Decimal)):
        raise ValueError(f"{label} must be a finite nonnegative JSON number")
    try:
        result = Decimal(value)
        if not result.is_finite() or result < 0 or result > Decimal("1000000000"):
            raise ValueError(f"{label} is outside supported finite hour limits")
        if result.as_tuple().exponent < -6:
            raise ValueError(f"{label} supports at most six decimal places")
        return result
    except InvalidOperation as error:
        raise ValueError(f"{label} is not a valid hour value") from error


def decimal_text(value):
    return format(value, "f")


def calculate(payload):
    if not isinstance(payload, dict) or type(payload.get("schemaVersion")) is not int or payload["schemaVersion"] != 1:
        raise ValueError("schemaVersion must be 1")
    pools = payload.get("pools")
    if not isinstance(pools, list) or not pools:
        raise ValueError("pools must be a nonempty list")
    seen = set()
    result = []
    with localcontext() as context:
        context.prec = 40
        for index, pool in enumerate(pools):
            label = f"pool {index + 1}"
            if not isinstance(pool, dict):
                raise ValueError(f"{label} must be an object")
            identity = []
            for key in ("period", "role"):
                value = pool.get(key)
                if not isinstance(value, str) or not value.strip():
                    raise ValueError(f"{label} requires nonempty {key}")
                identity.append(value.strip())
            identity = tuple(identity)
            if identity in seen:
                raise ValueError(f"{label} duplicates a period/role pool")
            seen.add(identity)
            values = {key: number(pool.get(key), f"{label}.{key}") for key in HOURS}
            deductions = sum(values[key] for key in ("leave_hours", "overhead_hours", "reserve_hours"))
            net = values["gross_hours"] - deductions
            if net < 0:
                raise ValueError(f"{label} deductions exceed gross hours")
            demand = values["committed_hours"] + values["proposed_hours"]
            remaining = net - demand
            output = {
                "period": identity[0], "role": identity[1],
                "net_hours": decimal_text(net),
                "existing_headroom_hours": decimal_text(net - values["committed_hours"]),
                "scenario_demand_hours": decimal_text(demand),
                "remaining_hours": decimal_text(remaining),
                "deficit_hours": decimal_text(max(Decimal(0), -remaining)),
                "utilization_ratio": decimal_text(demand / net) if net else None,
            }
            result.append(output)
    return {"schemaVersion": 1, "unit": "hours", "pools": result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="explicit local capacity JSON path")
    args = parser.parse_args()
    try:
        # Reject nonstandard JSON NaN/Infinity through the numeric validator.
        payload = json.loads(args.input.read_text(encoding="utf-8"), parse_float=Decimal,
                             parse_constant=lambda value: Decimal(value))
        result = calculate(payload)
    except (OSError, UnicodeError, ValueError, InvalidOperation):
        # Do not print private input values or file contents in diagnostics.
        print("Invalid capacity input: check schema, unique pools, finite nonnegative hours and deductions.", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
