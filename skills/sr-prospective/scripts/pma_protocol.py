#!/usr/bin/env python3
"""Generate a Prospective Meta-Analysis (PMA) protocol template."""
import argparse, datetime

PMA_TEMPLATE = """# Prospective Meta-Analysis Protocol

## 1. Administrative Information

**Title:** {title}
**Investigators:** {investigators}
**Date:** {date}
**Version:** 1.0

---

## 2. Objectives

### Primary Objective
[State the primary research question using PICO format]

### Secondary Objectives
[Secondary research questions if any]

---

## 3. PICO Eligibility Criteria

| Element | Description |
|---------|-------------|
| Population | |
| Intervention | |
| Comparator | |
| Outcome (Primary) | |
| Outcome (Secondary) | |

---

## 4. Search Strategy and Study Identification

### Information Sources
- [Database list]
- Trial registries: ClinicalTrials.gov, WHO ICTRP
- Grey literature

### Search Strategy
[Search string will be developed and agreed upon by all investigators]

### Study Selection
- Two independent reviewers
- Conflict resolution by consensus or third reviewer
- Eligibility criteria as defined in Section 3

---

## 5. Data Extraction

### Variables to Extract
- Study characteristics
- Participant demographics
- Intervention details
- Outcome data (per PICO)
- Risk of bias items

### Process
- Standardized extraction form
- Dual extraction for primary outcome
- Author contact for missing data

---

## 6. Risk of Bias Assessment

- **Tool:** Cochrane RoB 2.0 (for RCTs)
- **Process:** Two independent assessors
- **Disagreement:** Consensus or third reviewer

---

## 7. Statistical Analysis Plan

### Primary Analysis
- Effect measure: [RR / MD / HR / SMD]
- Model: Random-effects (REML)
- Software: R (meta, metafor)

### Heterogeneity
- I², τ², Q statistic
- 95% prediction intervals

### Pre-Specified Subgroup Analyses
1. [Subgroup 1 - rationale]
2. [Subgroup 2 - rationale]

### Sensitivity Analyses
1. Exclude high risk of bias studies
2. Fixed-effect model
3. Leave-one-out analysis

---

## 8. Data Sharing and Governance

### Data Sharing Agreement
- All investigators agree to share individual trial data at the aggregate level
- Data to be submitted within 3 months of trial completion
- Format: standardized extraction form

### Steering Committee
- [List members]
- Responsibilities: protocol oversight, analysis decisions, publication policy

### Publication Policy
- All investigators will be co-authors on the primary PMA manuscript
- Individual trial results can be published independently before PMA submission
- PMA results will be submitted within 6 months of the last trial reporting out

---

## 9. Timeline

| Milestone | Date |
|-----------|------|
| Protocol finalization | |
| Trial identification | |
| Data collection | |
| Data analysis | |
| Manuscript submission | |

---

## 10. Registration

- This PMA is registered on PROSPERO: [ID]
- Individual trials are registered on ClinicalTrials.gov: [NCT numbers]
"""

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate PMA protocol template')
    parser.add_argument('--title', required=True, help='PMA title')
    parser.add_argument('--investigators', default='investigator1,investigator2',
                        help='Comma-separated investigator names')
    parser.add_argument('--output', default='sr-pma-protocol.md', help='Output file (default: sr-pma-protocol.md)')
    args = parser.parse_args()

    content = PMA_TEMPLATE.format(
        title=args.title,
        investigators=args.investigators.replace(',', ', '),
        date=datetime.date.today().isoformat()
    )

    with open(args.output, 'w') as f:
        f.write(content)
    print(f"PMA protocol written to: {args.output}")
    print(f"Title: {args.title}")
    print(f"Investigators: {args.investigators.replace(',', ', ')}")
