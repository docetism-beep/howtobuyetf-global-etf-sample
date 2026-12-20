#!/usr/bin/env python3
"""Validate the HowToBuyETF sample dataset files.

Checks that the three data files agree with each other, with the declared row/column
counts, and with datapackage.json / schema.json. No third-party dependencies.

Exit code 0 = all checks passed; 1 = at least one check failed.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_COUNT = 50
EXPECTED_GROUPS = {"us_listed": 20, "ucits_substitutes": 20, "asia_pacific_europe": 10}
MATCH_REASONS = {"same_index", "category_region", "category"}

errors: list[str] = []


def check(cond: bool, message: str) -> None:
    if not cond:
        errors.append(message)


def load_json(name: str) -> dict:
    path = ROOT / name
    try:
        with path.open(encoding="utf-8") as f:
            return json.load(f)
    except Exception as exc:  # noqa: BLE001
        errors.append(f"{name}: cannot parse JSON: {exc}")
        return {}


def main() -> int:
    etfs = load_json("sample_etfs.json")
    alts = load_json("sample_alternatives.json")
    datapackage = load_json("datapackage.json")
    schema = load_json("schema.json")

    # --- sample_etfs.json -------------------------------------------------
    meta = etfs.get("meta", {})
    data = etfs.get("data", [])
    check(meta.get("count") == EXPECTED_COUNT, f"sample_etfs.json: meta.count={meta.get('count')} != {EXPECTED_COUNT}")
    check(len(data) == EXPECTED_COUNT, f"sample_etfs.json: {len(data)} records != {EXPECTED_COUNT}")
    if data:
        fields = list(data[0].keys())
        for i, row in enumerate(data):
            check(list(row.keys()) == fields, f"sample_etfs.json: record {i} has different keys")
        tickers = [row.get("ticker") for row in data]
        check(len(set(tickers)) == len(tickers), "sample_etfs.json: duplicate tickers")
        check(all(isinstance(t, str) and t for t in tickers), "sample_etfs.json: empty ticker")
        groups: dict[str, int] = {}
        for row in data:
            groups[row.get("sample_group")] = groups.get(row.get("sample_group"), 0) + 1
            est = row.get("estimated_fields")
            if est is not None:
                check(isinstance(est, list), f"sample_etfs.json: {row.get('ticker')} estimated_fields is not a list")
                for name in est or []:
                    check(name in row, f"sample_etfs.json: {row.get('ticker')} estimated_fields names unknown field {name}")
        check(groups == EXPECTED_GROUPS, f"sample_etfs.json: groups {groups} != {EXPECTED_GROUPS}")
        check(meta.get("groups") == EXPECTED_GROUPS, f"sample_etfs.json: meta.groups {meta.get('groups')} != {EXPECTED_GROUPS}")
    else:
        fields = []

    # --- sample_etfs.csv --------------------------------------------------
    csv_path = ROOT / "sample_etfs.csv"
    check(csv_path.exists(), "sample_etfs.csv: missing")
    if csv_path.exists():
        with csv_path.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        check(len(rows) == EXPECTED_COUNT, f"sample_etfs.csv: {len(rows)} rows != {EXPECTED_COUNT}")
        if rows:
            header = list(rows[0].keys())
            check(header == fields, "sample_etfs.csv: header does not match sample_etfs.json fields")
            csv_tickers = [r.get("ticker") for r in rows]
            check(set(csv_tickers) == {r.get("ticker") for r in data}, "sample_etfs.csv: tickers differ from sample_etfs.json")
            for r in rows:
                check(r.get("ucits") in {"True", "False"}, f"sample_etfs.csv: {r.get('ticker')} ucits={r.get('ucits')!r} not True/False")
            # CSV estimated_fields is semicolon-separated
            for r in rows:
                if r.get("estimated_fields"):
                    for name in r["estimated_fields"].split(";"):
                        check(name in header, f"sample_etfs.csv: {r.get('ticker')} estimated_fields names unknown column {name}")

    # --- sample_alternatives.json ----------------------------------------
    ameta = alts.get("meta", {})
    adata = alts.get("data", [])
    check(ameta.get("count") == EXPECTED_COUNT, f"sample_alternatives.json: meta.count={ameta.get('count')} != {EXPECTED_COUNT}")
    check(len(adata) == EXPECTED_COUNT, f"sample_alternatives.json: {len(adata)} records != {EXPECTED_COUNT}")
    limit = ameta.get("limit_per_ticker")
    check(isinstance(limit, int) and limit > 0, "sample_alternatives.json: limit_per_ticker missing")
    etf_tickers = {r.get("ticker") for r in data}
    alt_tickers = [x.get("ticker") for x in adata]
    check(len(set(alt_tickers)) == len(alt_tickers), "sample_alternatives.json: duplicate tickers")
    check(set(alt_tickers) == etf_tickers, "sample_alternatives.json: tickers differ from sample_etfs.json")
    for entry in adata:
        items = entry.get("alternatives", [])
        check(isinstance(items, list), f"sample_alternatives.json: {entry.get('ticker')} alternatives is not a list")
        check(entry.get("count") == len(items), f"sample_alternatives.json: {entry.get('ticker')} count != len(alternatives)")
        if isinstance(limit, int):
            check(len(items) <= limit, f"sample_alternatives.json: {entry.get('ticker')} has {len(items)} > {limit} alternatives")
        for a in items:
            check(a.get("match_reason") in MATCH_REASONS, f"sample_alternatives.json: {entry.get('ticker')} bad match_reason {a.get('match_reason')!r}")
            check(isinstance(a.get("ter_diff"), (int, float)) or a.get("ter_diff") is None,
                  f"sample_alternatives.json: {entry.get('ticker')} ter_diff is not numeric")
            check(bool(a.get("ticker")), f"sample_alternatives.json: {entry.get('ticker')} alternative without ticker")

    # --- datapackage.json / schema.json ----------------------------------
    resources = datapackage.get("resources", [])
    check(len(resources) >= 3, "datapackage.json: expected at least 3 resources")
    for res in resources:
        path = ROOT / str(res.get("path", ""))
        check(path.is_file(), f"datapackage.json: resource path not found: {res.get('path')}")
    schema_fields = [f.get("name") for f in schema.get("fields", [])]
    check(schema_fields == fields, "schema.json: field list does not match sample_etfs.json field order")

    if errors:
        print(f"FAILED: {len(errors)} problem(s)")
        for e in errors[:50]:
            print(" -", e)
        return 1
    print(f"OK: {EXPECTED_COUNT} ETFs, {EXPECTED_COUNT} alternative sets, "
          f"{len(fields)} columns, packages and schema consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
