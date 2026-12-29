"""Angola Higher Education Academic Calendar (2026/2027) dataset and helpers."""
from .calendar import (
    AcademicCalendar,
    AcademicEvent,
    days_until_next_exam,
    get_active_events,
    get_next_exam_window,
    load_calendar,
)

__all__ = [
    "AcademicCalendar",
    "AcademicEvent",
    "load_calendar",
    "get_active_events",
    "get_next_exam_window",
    "days_until_next_exam",
]
