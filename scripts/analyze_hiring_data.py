#!/usr/bin/env python3
"""
Reproducible analysis & integrity check for the InterviewChamp.AI
Tech Hiring & Ghost Jobs 2026 aggregate dataset.

Pure Python standard library (zero external dependencies).
Run: python scripts/analyze_hiring_data.py
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def load_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> None:
    summary = json.loads((DATA / "summary.json").read_text(encoding="utf-8"))
    lifespan = load_csv("lifespan_horizons.csv")
    work_model = load_csv("work_model.csv")
    ats = load_csv("ats_sources.csv")
    skills = load_csv("skills_demand.csv")
    metros = load_csv("metros.csv")

    total_postings = summary["totals"]["postings"]
    assert sum(int(r["postings"]) for r in ats) == total_postings, "ATS sum mismatch"
    assert sum(int(r["postings"]) for r in work_model) == total_postings, "Work model sum mismatch"
    assert summary["totals"]["live"] + summary["totals"]["closed"] == total_postings, "Live+closed mismatch"

    print("=== InterviewChamp.AI Tech Hiring & Ghost Jobs 2026 ===")
    print(f"Window: {summary['window_start']} to {summary['window_end']}")
    print(f"Tracked: {total_postings:,} postings across {summary['totals']['companies']:,} companies")
    print(f"ATS split: " + ", ".join(f"{r['ats_source']}={r['share_pct']}%" for r in ats))
    print()

    print("Survival horizons (overall cohort, n=5,783):")
    for row in lifespan:
        if row["segment_type"] == "overall":
            print(f"  Day {row['days']:>2}: {row['gone_pct']}% gone ({row['gone']}), {row['open_pct']}% still open")

    print("\nRemote vs On-Site Day-7 close rate:")
    rem7 = next(r for r in lifespan if r["segment"] == "remote" and r["days"] == "7")
    ons7 = next(r for r in lifespan if r["segment"] == "on_site" and r["days"] == "7")
    ratio = float(rem7["gone_pct"]) / float(ons7["gone_pct"])
    print(f"  Remote: {rem7['gone_pct']}% vs On-Site: {ons7['gone_pct']}% ({ratio:.2f}x faster in week 1)")

    print("\nPay disclosure rate by work model:")
    for row in work_model:
        print(f"  {row['work_model']:<8}: {row['pct']:>5}% of postings | {row['salary_disclosed_pct']:>5}% disclose pay")

    print("\nTop 5 skills by posting share:")
    for row in skills[:5]:
        print(f"  {row['skill']:<18}: {row['pct']:>5}% | median ${int(row['median_min_usd']):,} - ${int(row['median_max_usd']):,} | {row['pct_remote']}% remote")

    print(f"\nMetros tracked: {len(metros)} (top employer breadth: {metros[0]['metro']} with {metros[0]['companies']} companies)")
    print("All integrity assertions passed.")


if __name__ == "__main__":
    main()
