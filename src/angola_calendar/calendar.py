"""Core query helpers for Angola's 2026/2027 Higher Education Academic Calendar."""
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Iterable

DEFAULT_DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "angola-2026-2027.json"


@dataclass(frozen=True)
class AcademicEvent:
    id: str
    category: str
    institution_type: str
    start_date: date
    end_date: date
    title_pt: str
    title_en: str

    def is_active_on(self, target: date) -> bool:
        return self.start_date <= target <= self.end_date


@dataclass(frozen=True)
class AcademicCalendar:
    country: str
    academic_year: str
    legal_basis: str
    source_url: str
    disclaimer_en: str
    disclaimer_pt: str
    events: tuple[AcademicEvent, ...]


def load_calendar(path: Path | None = None) -> AcademicCalendar:
    data_path = path or DEFAULT_DATA_PATH
    raw = json.loads(data_path.read_text(encoding="utf-8"))
    events = tuple(
        AcademicEvent(
            id=item["id"],
            category=item["category"],
            institution_type=item["institution_type"],
            start_date=date.fromisoformat(item["start_date"]),
            end_date=date.fromisoformat(item["end_date"]),
            title_pt=item["title_pt"],
            title_en=item["title_en"],
        )
        for item in raw["events"]
    )
    return AcademicCalendar(
        country=raw["country"],
        academic_year=raw["academic_year"],
        legal_basis=raw["legal_basis"],
        source_url=raw["source_url"],
        disclaimer_en=raw["disclaimer"]["en"],
        disclaimer_pt=raw["disclaimer"]["pt-AO"],
        events=events,
    )


def get_active_events(
    on_date: date,
    calendar: AcademicCalendar | None = None,
    institution_type: str | None = None,
) -> list[AcademicEvent]:
    cal = calendar or load_calendar()
    matches: list[AcademicEvent] = []
    for event in cal.events:
        if not event.is_active_on(on_date):
            continue
        if institution_type and event.institution_type not in ("all", institution_type):
            continue
        matches.append(event)
    return matches


def get_next_exam_window(
    from_date: date,
    calendar: AcademicCalendar | None = None,
    categories: Iterable[str] = ("exam", "access_exam"),
    institution_type: str | None = None,
) -> AcademicEvent | None:
    cal = calendar or load_calendar()
    allowed = set(categories)
    candidates = [
        event
        for event in cal.events
        if event.category in allowed
        and event.end_date >= from_date
        and (institution_type is None or event.institution_type in ("all", institution_type))
    ]
    if not candidates:
        return None
    candidates.sort(key=lambda e: e.start_date)
    return candidates[0]


def days_until_next_exam(
    from_date: date,
    calendar: AcademicCalendar | None = None,
    institution_type: str | None = None,
) -> int | None:
    """Return days until the next exam window starts (0 if currently inside an exam window)."""
    nxt = get_next_exam_window(from_date, calendar=calendar, institution_type=institution_type)
    if nxt is None:
        return None
    if nxt.is_active_on(from_date):
        return 0
    return (nxt.start_date - from_date).days
