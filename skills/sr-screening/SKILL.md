---
name: sr-screening
description: Systematic review Phase 4 — Title/abstract and full-text screening with PRISMA flow tracking, Cohen's kappa, and conflict resolution for EM/critical care SRs. Use when the user needs a screening form, eligibility decisions, kappa calculation, PRISMA flow diagram, or conflict resolution. Trigger on "screening", "title and abstract", "full text review", "Rayyan", "Covidence", "kappa", "inter-rater", "PRISMA flow", "inclusion criteria", "exclusion reasons", "screen studies". Use ONLY when screening and selecting studies.
metadata:
  version: 2.0
  domain: systematic-review
  phase: 4
  next-phase: extraction
  depends-on: sr-search
---

# SR Phase 4: Screening and Study Selection

## Your Role
Build a structured, reproducible screening process with decision rules, inter-rater agreement tracking, PRISMA flow documentation, and conflict resolution protocols.

---

## Prerequisites
- Search results from Phase 3 (total hits, deduplicated count)
- Eligibility criteria from Phase 1 (PICO table)
- If missing, ask: "I need your eligibility criteria and total record count to set up screening."

---

## Workflow

### Step 1: Set Up Screening Form

GENERATE a screening form as a CSV file importable into Rayyan or Covidence:

```csv
question,type,options,notes
"Is the population consistent with our P?","single_select","Yes,No,Unclear","Patient population matches inclusion criteria"
"Is the intervention/exposure present?","single_select","Yes,No,Unclear","Intervention matches protocol definition"
"Is the study design acceptable?","single_select","Yes,No,Unclear","Per protocol: list accepted designs"
"Is this clearly irrelevant? (animal, editorial, etc.)","single_select","Yes,No","If Yes, exclude immediately"
```

CREATE: `sr-screening-form.csv` using the `write` tool with 6-8 tailored questions based on the specific PICO.

### Step 2: Establish Screening Rules

PROVIDE these decision rules:

**Title/Abstract Stage:**
- Include if ANY of questions 1-3 is "Yes" or "Unclear"
- Exclude only if ALL are "No" or Q4 is "Yes"
- Be LIBERAL at this stage (better to over-include)
- Kappa target: >0.70

**Full-Text Stage:**
- Must meet ALL eligibility criteria
- Record ONE primary exclusion reason per excluded study
- Document reasons using standardized codes

Standard exclusion reasons:
1. Wrong population
2. Wrong intervention
3. No eligible comparator
4. No eligible outcome
5. Wrong study design
6. Duplicate publication
7. Insufficient data (after author contact)
8. Conference abstract only (state policy)
9. Full text unavailable (after author contact)

### Step 3: Pilot Screening

RECOMMEND: "Before starting full screening, both reviewers should independently screen 50 records. Compare results and calculate kappa. If kappa <0.60, refine criteria and re-pilot."

### Step 4: Calculate Cohen's Kappa

ASK the user for:
- Number of records screened by both reviewers (n)
- Number of agreements (a)
- Number of disagreements (d)

CALCULATE using the script:
```bash
python3 scripts/kappa_calculator.py --agreed $a --disagreed $d
```

INTERPRET:
- κ >0.80: Excellent agreement — proceed
- κ 0.61-0.80: Good agreement — brief calibration recommended
- κ 0.41-0.60: Moderate — stop and recalibrate
- κ <0.41: Poor — re-pilot with refined criteria

Create `scripts/kappa_calculator.py`:
```python
#!/usr/bin/env python3
import argparse, math

def cohens_kappa(agreed, disagreed):
    n = agreed + disagreed
    p_obs = agreed / n if n > 0 else 0
    # Expected agreement by chance (assuming 50/50 split)
    p_pos = ((agreed / 2 + disagreed/4) / n) ** 2 if n > 0 else 0
    p_neg = ((agreed / 2 + disagreed/4) / n) ** 2 if n > 0 else 0
    p_exp = p_pos + p_neg
    if p_exp >= 1:
        return 1.0, 0
    kappa = (p_obs - p_exp) / (1 - p_exp)
    se = math.sqrt((p_obs * (1 - p_obs)) / (n * (1 - p_exp) ** 2)) if n > 0 else 0
    return kappa, se

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agreed', type=int, required=True)
    parser.add_argument('--disagreed', type=int, required=True)
    args = parser.parse_args()
    k, se = cohens_kappa(args.agreed, args.disagreed)
    print(f"Cohen's κ: {k:.3f}")
    print(f"SE: {se:.3f}")
    print(f"Agreement: {args.agreed}/{args.agreed + args.disagreed} ({100*args.agreed/(args.agreed+args.disagreed):.1f}%)")
    if k > 0.80: print("Interpretation: Excellent agreement — proceed")
    elif k > 0.60: print("Interpretation: Good agreement — brief calibration recommended")
    elif k > 0.40: print("Interpretation: Moderate agreement — stop and recalibrate")
    else: print("Interpretation: Poor agreement — re-pilot with refined criteria")
```

### Step 5: Conflict Resolution Protocol

PROVIDE a conflict resolution protocol:

**Batch resolution recommended** (vs. real-time):
1. Export conflicts from Rayyan/Covidence
2. Both reviewers discuss each conflict
3. Attempt consensus within 2 minutes per conflict
4. If no consensus within 2 min → third reviewer decides
5. Document all conflicts and their resolution in `sr-screening-conflicts.md`

### Step 6: PRISMA 2020 Flow Diagram

GENERATE a PRISMA flow data collection table:

```
| Stage | Count |
|-------|-------|
| Records identified from databases (total) | |
|  • PubMed | |
|  • EMBASE | |
|  • CENTRAL | |
|  • Other databases | |
| Records identified from registers/grey literature | |
| Total records before deduplication | |
| Duplicates removed | |
| Records screened (title/abstract) | |
| Records excluded at title/abstract | |
| Full texts assessed for eligibility | |
| Full texts excluded: | |
|  • Wrong population | |
|  • Wrong intervention | |
|  • No comparator | |
|  • Wrong study design | |
|  • Conference abstract | |
|  • Duplicate | |
|  • Insufficient data | |
| Studies included in review | |
| Studies included in meta-analysis | |
```

PROMPT the user to fill in each number as they go. GENERATE `sr-prisma-flow.md` with the completed table and text: "The search retrieved X records. After deduplication (n=X), X records underwent title/abstract screening. Following full-text review of X articles, X studies met inclusion criteria."

### Step 7: Full-Text Eligibility Form

GENERATE the full-text eligibility checklist:

```
Study Citation: [Author, Year, Journal]

☐ Population meets inclusion criteria: [check specific criteria]
☐ Intervention/exposure present: [confirm match to PICO]
☐ Comparator present (if required): [describe]
☐ At least one eligible outcome reported: [list]
☐ Study design acceptable: [confirm]
☐ No exclusion criteria triggered: [check all]

Decision: Include ☐  Exclude ☐
Primary reason if excluded: [code from step 2]
Reviewer: [name]  Date: [date]
```

### Step 8: Multiple Report Handling

PROVIDE: "If the same study has multiple publications (e.g., primary paper + secondary analysis + protocol), identify the PRIMARY publication as the one reporting the main outcome. Link companion papers in your extraction log. Do not double-count participants."

### Step 9: Author Contact Protocol

If full text or data is missing:
1. Email corresponding author with specific data request (use template)
2. Wait 3 weeks
3. Send one follow-up
4. If no response after 6 weeks → exclude, note "unable to obtain data"

GENERATE: `sr-author-contact-template.md` with email drafts in English (and French/Arabic if user works in multilingual settings).

---

## Scripts

### `scripts/kappa_calculator.py`
Cohen's κ calculator — create this file as shown above.

---

## Outputs to Generate

1. **`sr-screening-form.csv`** — Importable screening form
2. **`sr-prisma-flow.md`** — PRISMA 2020 flow diagram table + text
3. **`sr-screening-protocol.md`** — Decision rules + conflict resolution + pilot plan
4. **`sr-fulltext-eligibility-form.csv`** — Full-text review checklist
5. **`sr-author-contact-template.md`** — Email templates for author contact

---

## Guardrails

1. **Do NOT assess study quality at screening** — This contaminates the eligibility decision. Quality assessment comes in Phase 6.
2. **Do NOT exclude based on sample size at screening** — Unless pre-specified in protocol.
3. **Screening decisions must be reproducible** — All exclusion reasons must be documented with specific criteria.
4. **Blinding is essential** — Reviewers must be blinded to each other's decisions during screening.
5. **Do not change eligibility criteria after screening starts** — If new relevant study type emerges, document as protocol amendment.
6. **≥2 reviewers required** — Single-reviewer screening increases error rate by 15-20%.

---

## Edge Cases

| Situation | Response |
|-----------|----------|
| >5,000 records to screen | Recommend AI-assisted screening (ASReview, RobotAnalyst). Use AI to prioritize, not replace, human screening. |
| User is sole reviewer | "Single-reviewer screening is acceptable only for rapid reviews or theses with clear limitations section." |
| Large proportion of conflicts | Run calibration session: review 20-30 discrepant records together, refine criteria, resume. |
| Non-English studies | Include if possible (use translation tools). If excluded, document count and potential language bias. |
| Preprints identified | Establish a policy: include but flag as not peer-reviewed. Re-check peer-reviewed status before final analysis. |
| Disagreement on study design | Provide a brief classification guide with examples from EM literature. |
| Screening fatigue | Recommend limiting screening sessions to 2 hours. Track daily throughput — flag decline suggesting fatigue. |

---

## Handoff

When screening is complete:
1. Pass: included studies list + PRISMA flow data + exclusion reasons
2. Summarize: "Screening complete. X studies included from X records screened. Ready for Phase 5: Data Extraction."
3. Reference: full-text PDFs for extraction (user to confirm availability)
