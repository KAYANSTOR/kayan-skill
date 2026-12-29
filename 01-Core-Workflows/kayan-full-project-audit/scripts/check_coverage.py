#!/usr/bin/env python3
"""Reconcile one frozen audit universe against a review evidence ledger."""
import argparse
import json
import sys
from pathlib import Path


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def read_document(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("document must be an object")
    for field in ("snapshot", "universe"):
        if not nonempty(data.get(field)):
            raise ValueError(f"missing or invalid {field}")
    if not isinstance(data.get("items"), list):
        raise ValueError("items must be a list")
    return data


def indexed(items, name):
    result = {}
    for item in items:
        if not isinstance(item, dict) or not nonempty(item.get("id")):
            raise ValueError(f"{name}: invalid item ID")
        key = item["id"]
        if key in result:
            raise ValueError(f"{name}: duplicate ID {key!r}")
        result[key] = item
    return result


def reconcile(inventory, ledger):
    for field in ("snapshot", "universe"):
        if inventory[field] != ledger[field]:
            raise ValueError(f"mismatched {field}")
    source = indexed(inventory["items"], "inventory")
    rows = indexed(ledger["items"], "ledger")
    excluded = set()
    for key, item in source.items():
        if "excluded_reason" in item:
            if not nonempty(item["excluded_reason"]):
                raise ValueError(f"invalid exclusion reason for {key!r}")
            excluded.add(key)
    eligible = set(source) - excluded
    unexpected = set(rows) - eligible
    if unexpected:
        raise ValueError(f"unknown or excluded ledger IDs: {sorted(unexpected)!r}")
    groups = {status: [] for status in ("reviewed", "skipped", "blocked", "pending")}
    for key in sorted(eligible):
        if key not in rows:
            groups["pending"].append(key)
            continue
        row = rows[key]
        status = row.get("status")
        if not isinstance(status, str) or status not in groups:
            raise ValueError(f"invalid status for {key!r}")
        required = ("evidence", "reviewer") if status == "reviewed" else ("reason",)
        for field in required:
            if not nonempty(row.get(field)):
                raise ValueError(f"{key!r}: {status} requires {field}")
        groups[status].append(key)
    reviewed = len(groups["reviewed"])
    count = len(eligible)
    return {
        "snapshot": inventory["snapshot"], "universe": inventory["universe"],
        "total_files_or_units": len(source), "excluded": len(excluded),
        "eligible": count, **{k: len(v) for k, v in groups.items()},
        "coverage_rate": round(100 * reviewed / count, 2) if count else None,
        "status": "N/A" if not count else ("COMPLETE" if reviewed == count else "PARTIAL"),
        "missing_ids": sorted(eligible - set(rows)),
        "excluded_ids": sorted(excluded),
        "unreviewed_ids": {k: v for k, v in groups.items() if k != "reviewed"},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory")
    parser.add_argument("ledger")
    args = parser.parse_args()
    try:
        report = reconcile(read_document(args.inventory), read_document(args.ledger))
    except (OSError, ValueError) as exc:
        print(json.dumps({"status": "INVALID", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["status"] == "PARTIAL" else 0


if __name__ == "__main__":
    sys.exit(main())
