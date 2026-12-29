# Angola Academic Calendar (2026/2027)

Machine-readable JSON dataset plus lightweight **Python** and **TypeScript** helpers for Angola's 2026/2027 Higher Education Academic Calendar (*Decreto Executivo n.º 135/26, Anexo I*).

Built for developers creating study tools, exam countdowns, scheduling dashboards, and student products in Angola.

> **Important Note:** Always confirm exact dates with your university or faculty.  
> **Nota Importante:** Confirma sempre as datas exatas na tua faculdade.

---

## Verified Key Dates (2026/2027)

| Period | Dates | Scope |
| --- | --- | --- |
| Access Exams — Public Institutions | `2026-08-24` to `2026-08-28` | Public higher education |
| Access Exams — Private Institutions | `2026-09-14` to `2026-09-18` | Private higher education |
| End of Year-End Break | Through `2027-01-01` | All institutions |
| 1st Semester Final Classes | `2027-01-04` to `2027-01-22` | All institutions |
| 1st Semester Exams (Normal & Appeal) | `2027-01-25` to `2027-02-26` | All institutions |
| 2nd Semester Start | `2027-03-08` | All institutions |

Source: *Decreto Executivo n.º 135/26, Anexo I* ([AngoLEX](https://angolex.com/paginas/decreto-executivo/calendario-do-ano-academico-2026a2027a-das-instituicoes-de-ensino-superior-135a-26a.html)).

---

## Usage

### Python (Zero Dependencies, Python 3.10+)

```python
from datetime import date
from angola_calendar import days_until_next_exam, get_active_events, get_next_exam_window

today = date(2027, 1, 15)
print(get_active_events(today))
print(get_next_exam_window(today))
print(days_until_next_exam(today))  # 10
```

CLI check:

```bash
PYTHONPATH=src python -m angola_calendar --date 2027-01-15
```

### TypeScript / ESM

```ts
import { daysUntilNextExam, getActiveEvents, getNextExamWindow } from "./ts/index.ts";

const active = getActiveEvents("2027-01-15");
const nextExam = getNextExamWindow("2027-01-15");
const daysLeft = daysUntilNextExam("2027-01-15"); // 10
```

---

## Running Tests

```bash
python -m unittest discover -s tests -v
```

---

## License

MIT — Orlando Fortuna (`@Offy24`).
