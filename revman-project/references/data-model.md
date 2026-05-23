# RevMan Data Model

Every review lives in `reviews/<short_name>/` with a `.revman/` subdirectory.

## Directory Structure

```
reviews/<short_name>/
├── .revman/
│   ├── review.json              # Review metadata
│   ├── progress.json            # Phase completion tracking
│   ├── pico.json                # PICO + synthesis PICOs
│   ├── protocol/                # Protocol drafts
│   ├── search/                  # Search strategies + results
│   ├── screening/               # Screening decisions + PRISMA flow
│   ├── studies/                 # Study registry + per-study data
│   ├── rob/                     # Risk of bias assessments
│   ├── synthesis/               # Analysis specs + forest/funnel outputs
│   ├── grade/                   # SoF tables + certainty ratings
│   ├── writing/                 # Manuscript sections
│   └── export/                  # Generated outputs
├── PRISMA_2020_flow.png
├── forest_plot_*.png
└── manuscripts/
```

---

## review.json

```json
{
  "$schema": "revman://schemas/review.json",
  "title": "Effect of X on Y: A Systematic Review",
  "short_name": "effect-of-x-on-y",
  "review_type": "intervention",
  "field": "medicine",
  "status": "active",
  "version": "1.0.0",
  "created": "2026-05-16T00:00:00Z",
  "updated": "2026-05-16T00:00:00Z",
  "authors": [],
  "registration": null,
  "total_studies": null,
  "included_studies": null
}
```

### Fields

| Field | Type | Required | Values |
|-------|------|----------|--------|
| `$schema` | string | no | Schema URL |
| `title` | string | yes | Full review title |
| `short_name` | string | yes | Directory name (lowercase, hyphens) |
| `review_type` | string | yes | `intervention`, `diagnostic`, `qualitative`, `scoping`, `methodology` |
| `field` | string | yes | `medicine`, `cs`, `social-sciences`, `education`, `business`, `engineering`, `humanities` |
| `status` | string | yes | `active`, `completed`, `paused`, `archived` |
| `version` | string | yes | Semver |
| `created` | string | yes | ISO 8601 |
| `updated` | string | yes | ISO 8601 |
| `authors` | array | yes | List of author names |
| `registration` | string | nullable | PROSPERO or OSF URL |
| `total_studies` | integer | nullable | Total after dedup |
| `included_studies` | integer | nullable | Final included count |

---

## progress.json

```json
{
  "current_phase": null,
  "completed_phases": [],
  "phase_data": {
    "pico":        { "status": "not_started", "outputs": [], "summary": null },
    "protocol":    { "status": "not_started", "outputs": [], "summary": null },
    "search":      { "status": "not_started", "outputs": [], "summary": null },
    "screening":   { "status": "not_started", "outputs": [], "summary": null },
    "extraction":  { "status": "not_started", "outputs": [], "summary": null },
    "rob":         { "status": "not_started", "outputs": [], "summary": null },
    "synthesis":   { "status": "not_started", "outputs": [], "summary": null },
    "grade":       { "status": "not_started", "outputs": [], "summary": null },
    "writing":     { "status": "not_started", "outputs": [], "summary": null },
    "update":      { "status": "not_started", "outputs": [], "summary": null }
  },
  "last_updated": "2026-05-16T00:00:00Z"
}
```

### Phase Status Values

`not_started`, `in_progress`, `completed`, `skipped`

---

## .revmanrc (workspace root)

```json
{
  "active_review": "effect-of-x-on-y",
  "reviews_dir": "reviews"
}
```

Stored in the workspace root. Tracks which review is currently active.
