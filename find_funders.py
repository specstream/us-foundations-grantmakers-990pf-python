#!/usr/bin/env python3
"""Find US private foundations by state, cause, assets and grant size.

Data: data/us_foundations_grantmakers_990pf_2026.csv (CC BY 4.0, SpecStream SAS). Standard library only.
"""
import argparse
import csv
from pathlib import Path

DATA = Path(__file__).parent / "data" / "us_foundations_grantmakers_990pf_2026.csv"
NUMERIC = ("total_assets_usd", "grants_paid_latest_year_usd", "grants_listed_latest_return", "typical_grant_usd")


def load(path=DATA):
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            for col in NUMERIC:
                row[col] = int(row[col]) if row[col] else 0
            yield row


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--state", help="foundation state, such as CA")
    p.add_argument("--cause", help="text in the causes funded, such as Education or 'Health care'")
    p.add_argument("--ntee", help="NTEE code prefix of the foundation itself, such as T2")
    p.add_argument("--min-assets", type=int, default=0, help="lowest total assets, in US dollars")
    p.add_argument("--min-grants-paid", type=int, default=0, help="lowest grants paid in the latest year, in US dollars")
    p.add_argument("--typical-grant", type=int, nargs=2, metavar=("LOW", "HIGH"), help="typical grant between LOW and HIGH dollars")
    p.add_argument("--sort", choices=["grants", "assets", "typical"], default="grants")
    p.add_argument("--top", type=int, default=20)
    a = p.parse_args()

    rows = []
    for r in load():
        if a.state and r["state"] != a.state.upper():
            continue
        if a.cause and a.cause.lower() not in r["causes_funded"].lower():
            continue
        if a.ntee and not r["ntee_code"].upper().startswith(a.ntee.upper()):
            continue
        if r["total_assets_usd"] < a.min_assets or r["grants_paid_latest_year_usd"] < a.min_grants_paid:
            continue
        if a.typical_grant and not a.typical_grant[0] <= r["typical_grant_usd"] <= a.typical_grant[1]:
            continue
        rows.append(r)
    key = {"grants": "grants_paid_latest_year_usd", "assets": "total_assets_usd", "typical": "typical_grant_usd"}[a.sort]
    rows.sort(key=lambda r: -r[key])
    print(f"{len(rows):,} foundations match\n")
    for r in rows[: a.top]:
        print(f"{r['foundation']} ({r['city']}, {r['state']}), EIN {r['ein']}")
        print(f"  assets ${r['total_assets_usd']:,} | paid ${r['grants_paid_latest_year_usd']:,} in {r['tax_year']} "
              f"over {r['grants_listed_latest_return']:,} grants | typical ${r['typical_grant_usd']:,}")
        print(f"  {r['specstream_foundation_url']}")


if __name__ == "__main__":
    main()
