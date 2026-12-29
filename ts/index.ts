import calendarData from "../data/angola-2026-2027.json" with { type: "json" };

export type EventCategory = "access_exam" | "break" | "classes" | "exam";
export type InstitutionType = "all" | "public" | "private";

export interface AcademicEvent {
  readonly id: string;
  readonly category: EventCategory;
  readonly institution_type: InstitutionType;
  readonly start_date: string;
  readonly end_date: string;
  readonly title_pt: string;
  readonly title_en: string;
}

export interface AcademicCalendar {
  readonly country: string;
  readonly academic_year: string;
  readonly legal_basis: string;
  readonly source_url: string;
  readonly disclaimer: {
    readonly en: string;
    readonly "pt-AO": string;
  };
  readonly events: readonly AcademicEvent[];
}

export const ANGOLA_CALENDAR_2026_2027: AcademicCalendar = calendarData as AcademicCalendar;

function toUtcDay(isoDate: string): number {
  const [y, m, d] = isoDate.split("-").map(Number);
  return Date.UTC(y, m - 1, d);
}

export function getActiveEvents(
  isoDate: string,
  institutionType?: "public" | "private",
  calendar: AcademicCalendar = ANGOLA_CALENDAR_2026_2027
): AcademicEvent[] {
  return calendar.events.filter((ev) => {
    const inRange = ev.start_date <= isoDate && isoDate <= ev.end_date;
    const matchesInst =
      !institutionType || ev.institution_type === "all" || ev.institution_type === institutionType;
    return inRange && matchesInst;
  });
}

export function getNextExamWindow(
  fromIsoDate: string,
  institutionType?: "public" | "private",
  calendar: AcademicCalendar = ANGOLA_CALENDAR_2026_2027
): AcademicEvent | null {
  const candidates = calendar.events
    .filter(
      (ev) =>
        (ev.category === "exam" || ev.category === "access_exam") &&
        ev.end_date >= fromIsoDate &&
        (!institutionType || ev.institution_type === "all" || ev.institution_type === institutionType)
    )
    .sort((a, b) => a.start_date.localeCompare(b.start_date));

  return candidates[0] ?? null;
}

export function daysUntilNextExam(
  fromIsoDate: string,
  institutionType?: "public" | "private",
  calendar: AcademicCalendar = ANGOLA_CALENDAR_2026_2027
): number | null {
  const next = getNextExamWindow(fromIsoDate, institutionType, calendar);
  if (!next) return null;
  if (next.start_date <= fromIsoDate && fromIsoDate <= next.end_date) return 0;
  const diffMs = toUtcDay(next.start_date) - toUtcDay(fromIsoDate);
  return Math.round(diffMs / 86_400_000);
}
