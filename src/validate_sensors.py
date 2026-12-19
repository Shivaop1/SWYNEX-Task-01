#!/usr/bin/env python3
"""Validate fictional sensor-monitor records and add proposed unit metadata."""
import argparse
import json
import math
from datetime import datetime
from pathlib import Path

import pandas as pd

REQUIRED = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
UNITS = {"voltage": "V", "current": "A", "temperature": "°C"}
STATUSES = {"open", "pending", "closed"}

def validate_record(record):
    errors = []
    for field in REQUIRED:
        if field not in record or pd.isna(record[field]) or record[field] == "":
            errors.append(f"missing required field: {field}")
    if errors:
        return errors

    if not isinstance(record["sample_id"], str) or not record["sample_id"].strip():
        errors.append("sample_id must be a non-empty string")

    sensor = str(record["sensor"]).strip()
    if sensor not in UNITS:
        errors.append(f"unsupported sensor: {sensor}")

    for field in ("value", "threshold"):
        try:
            number = float(record[field])
            if not math.isfinite(number):
                errors.append(f"{field} must be finite")
            elif number < 0:
                errors.append(f"{field} must be non-negative")
        except (TypeError, ValueError):
            errors.append(f"{field} must be numeric")

    try:
        stamp = datetime.fromisoformat(str(record["timestamp"]).replace("Z", "+00:00"))
        if stamp.tzinfo is None:
            errors.append("timestamp must include timezone information")
    except (TypeError, ValueError):
        errors.append("timestamp must be valid ISO 8601 date/time")

    if str(record["status"]) not in STATUSES:
        errors.append(f"unsupported status: {record['status']}")
    return errors

def validate_dataset(records):
    if not records:
        return ["input contains no records"]
    errors = []
    for index, record in enumerate(records, start=1):
        row_errors = validate_record(record)
        errors.extend([f"record {index}: {e}" for e in row_errors])
    return errors

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="practice-data.csv")
    parser.add_argument("--output", default="sensor-monitor-output.csv")
    args = parser.parse_args()

    input_path = Path(args.input)
    data = pd.read_csv(input_path, dtype={"sample_id": str, "timestamp": str, "sensor": str, "status": str})
    records = data.to_dict(orient="records")
    errors = validate_dataset(records)
    if errors:
        print("VALIDATION FAILED")
        for err in errors:
            print("-", err)
        raise SystemExit(1)

    output = data.copy()
    output["unit"] = output["sensor"].map(UNITS)
    output.to_csv(args.output, index=False)
    print(f"VALIDATION PASSED: {len(records)} records")
    print(f"OUTPUT CREATED: {args.output}")
    print("Original six fields preserved; added unit metadata only.")

if __name__ == "__main__":
    main()
