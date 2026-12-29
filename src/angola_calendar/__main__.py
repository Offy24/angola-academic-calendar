"""CLI entry point: python -m angola_calendar --date 2027-01-15."""
from __future__ import annotations

import argparse
from datetime import date

from .calendar import days_until_next_exam, get_active_events, get_next_exam_window, load_calendar


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="angola_calendar",
        description="Inspect Angola Higher Education Academic Calendar (2026/2027).",
    )
    parser.add_argument(
        "--date",
        dest="target_date",
        default=date.today().isoformat(),
        help="ISO date YYYY-MM-DD (default: today).",
    )
    parser.add_argument(
        "--institution",
        choices=("public", "private"),
        default=None,
        help="Optional filter for public or private institutions.",
    )
    args = parser.parse_args(argv)

    target = date.fromisoformat(args.target_date)
    cal = load_calendar()
    active = get_active_events(target, calendar=cal, institution_type=args.institution)
    nxt = get_next_exam_window(target, calendar=cal, institution_type=args.institution)
    days = days_until_next_exam(target, calendar=cal, institution_type=args.institution)

    print(f"Angola Academic Calendar {cal.academic_year} ({cal.legal_basis})")
    print(f"Reference date: {target.isoformat()}")
    if active:
        print("Active events:")
        for ev in active:
            print(f"  - {ev.title_pt} ({ev.start_date.isoformat()} .. {ev.end_date.isoformat()})")
    else:
        print("Active events: none listed for this date.")

    if nxt is not None and days is not None:
        status = "in progress" if days == 0 else f"in {days} day(s)"
        print(f"Next exam window: {nxt.title_pt} ({nxt.start_date.isoformat()} .. {nxt.end_date.isoformat()}) — {status}")
    else:
        print("Next exam window: none remaining in 2026/2027 dataset.")

    print(f"Note: {cal.disclaimer_pt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
