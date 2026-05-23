# Study Data Model

Each study is a JSON file in `reviews/<name>/.revman/studies/s<id>.json`.

## Study File (`s001.json`)

```json
{
  "study_id": "s001",
  "citation": "Author et al. 2020",
  "title": "Randomized trial of X versus Y",
  "year": 2020,
  "design": "RCT",
  "setting": "hospital",
  "country": "UK",
  "sample_size": 200,
  "population": "Adults with condition Z",
  "arms": [
    {
      "arm_id": "a1",
      "label": "Intervention",
      "description": "Drug X 10mg daily",
      "n": 100
    },
    {
      "arm_id": "a2",
      "label": "Control",
      "description": "Placebo",
      "n": 100
    }
  ],
  "outcomes": [
    {
      "outcome_id": "o1",
      "label": "Mortality at 30 days",
      "timepoint": "30 days",
      "data_type": "dichotomous",
      "arm_data": {
        "a1": { "events": 15, "total": 100 },
        "a2": { "events": 25, "total": 100 }
      }
    }
  ],
  "notes": "",
  "added": "2026-05-16T00:00:00Z"
}
```

## Field Reference

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `study_id` | string | yes | Auto-generated: s001, s002... |
| `citation` | string | yes | Short citation for display |
| `title` | string | yes | Full study title |
| `year` | integer | yes | Publication year |
| `design` | string | yes | RCT, quasi-RCT, cohort, case-control, cross-sectional, qualitative |
| `setting` | string | no | e.g., hospital, community, primary care |
| `country` | string | no | Study location |
| `sample_size` | integer | yes | Total participants |
| `population` | string | yes | Brief description |
| `arms` | array | yes | At least 1 arm |
| `outcomes` | array | no | May be empty initially |
| `notes` | string | no | Free text |
| `added` | string | yes | ISO 8601 timestamp |

## Arm Fields

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `arm_id` | string | yes | a1, a2, a3... |
| `label` | string | yes | Descriptive name |
| `description` | string | no | Intervention details |
| `n` | integer | yes | Participants in this arm |

## Outcome Fields

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `outcome_id` | string | yes | o1, o2, o3... |
| `label` | string | yes | Outcome name |
| `timepoint` | string | no | e.g., "30 days", "6 months" |
| `data_type` | string | yes | `dichotomous` or `continuous` |
| `arm_data` | object | yes | Key: arm_id, Value: data object |

### Dichotomous arm_data values
```json
{ "events": 15, "total": 100 }
```

### Continuous arm_data values
```json
{ "mean": 50, "sd": 10, "n": 100 }
```

## Index File (`index.json`)

```json
{
  "studies": ["s001", "s002"],
  "next_id": 3
}
```
