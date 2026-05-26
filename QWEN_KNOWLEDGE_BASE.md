# Systematic Review Skills — Knowledge Base Instructions

## Overview
This is a comprehensive collection of **31 OpenCode skills** for conducting systematic reviews and meta-analyses, aligned with the **Cochrane Handbook for Systematic Reviews of Interventions**. These skills are designed for AI agents to guide users through the complete systematic review workflow.

## Repository Structure
The repository contains:
- **10 Core Phases** (sr-brainstorm → sr-update): Sequential workflow from topic brainstorming to living review maintenance
- **7 Special Topics**: Adverse effects, complex interventions, economic evidence, patient-reported outcomes, prospective approaches, RCT variants, risk of bias due to missing evidence
- **2 General Frameworks**: Discipline-agnostic systematic review frameworks
- **7 RevMan Tools**: CLI-based automation for data calculation, forest/funnel plots, PRISMA diagrams, project management, and export

## Architecture
The SR skills follow a **10-phase pipeline**:
```
Phase 0 (Brainstorm) → Phase 1 (PICO) → Phase 2 (Protocol) → Phase 3 (Search) → Phase 4 (Screening)
                                                                    ↓
Phase 10 (Update) ← Phase 9 (Writing) ← Phase 8 (GRADE) ← Phase 7 (Synthesis) ← Phase 5 (Extraction) ← Phase 6 (RoB)
```

**`sr-master`** is the gateway router that detects the user's current phase and dispatches to the correct skill.

**`revman-orchestrator`** is the CLI gateway for RevMan-specific operations (e.g., `revman calc`, `revman forest`).

Each skill contains:
- `SKILL.md`: Main instructions and workflow
- `scripts/`: Executable helpers (Python, R, Bash)
- `assets/`: Reference templates, checklists, glossaries
- `references/`: Detailed protocols and methodology docs

## Usage Instructions

### Starting a Review
Use `sr-master` as the entry point. It will:
1. Detect which phase the user needs based on keywords
2. Track progress via `.opencode/sr-progress.json`
3. Route to the appropriate specialized skill
4. Maintain context across phases

### Command Triggers
| Keywords | Routes To |
|----------|-----------|
| "systematic review", "meta-analysis", "continue my review" | `sr-master` |
| PICO, research question, eligibility criteria | `sr-pico` |
| protocol, PROSPERO, PRISMA-P | `sr-protocol` |
| search string, database, deduplication | `sr-search` |
| screening, title/abstract, kappa, PRISMA flow | `sr-screening` |
| extraction, missing data, SD calculation | `sr-extraction` |
| risk of bias, RoB 2, ROBINS-I, QUADAS-2 | `sr-rob` |
| meta-analysis, forest plot, heterogeneity, I-squared | `sr-synthesis` |
| GRADE, certainty, SoF table | `sr-grade` |
| manuscript, PRISMA checklist, writing | `sr-writing` |
| update, living review | `sr-update` |

### RevMan CLI Commands
```bash
revman              # Show dashboard
revman help         # Display all commands
revman new "Title"  # Create new review
revman list         # List reviews
revman status       # Show current status
revman pico         # Phase 1: PICO development
revman protocol     # Phase 2: Protocol writing
revman search       # Phase 3: Literature search
revman screen       # Phase 4: Study screening
revman extract      # Phase 5: Data extraction
revman rob          # Phase 6: Risk of bias
revman synthesis    # Phase 7: Meta-analysis
revman grade        # Phase 8: GRADE assessment
revman write        # Phase 9: Manuscript writing
revman studio       # Study-centric data entry
revman calc         # Data calculator
revman forest       # Forest plot generation
revman funnel       # Funnel plot generation
revman prisma       # PRISMA flow diagram
revman export       # Export review
```

## Key Workflows

### Phase 1: PICO Development (sr-pico)
1. Collect clinical context (area, review type, motivation)
2. Build PICO elements iteratively (Population, Intervention, Comparator, Outcome, Timeframe)
3. Generate structured PICO table with inclusion/exclusion criteria
4. Apply FINER criteria (Feasible, Interesting, Novel, Ethical, Relevant)
5. Check PROSPERO for duplicate reviews
6. Output: `sr-pico-table.md`, `sr-prospero-readiness.md`

### Phase 7: Statistical Synthesis (sr-synthesis)
1. Decide whether to pool (≥2 compatible studies, similar outcomes/timepoints)
2. Select effect measure (RR for dichotomous, MD/SMD for continuous, HR for time-to-event)
3. Default model: Random-effects (REML)
4. Run meta-analysis in R via bash execution
5. Interpret heterogeneity (I², τ², prediction intervals)
6. Conduct pre-specified subgroup analyses (test interaction, not within-group p-values)
7. Perform sensitivity analyses (exclude high RoB, leave-one-out, alternative models)
8. Assess publication bias (funnel plot + Egger's test if ≥10 studies)
9. Output: Forest plots, funnel plots, GRADE-ready summaries

### Phase 8: GRADE Assessment (sr-grade)
1. Set starting level (High for RCTs, Low for observational)
2. Apply 5 downgrade domains: Risk of Bias, Inconsistency, Indirectness, Imprecision, Publication Bias
3. Apply 3 upgrade domains (observational only): Large Effect, Dose-Response, Confounding Reduces Effect
4. Calculate final rating (High/Moderate/Low/Very Low)
5. Generate Summary of Findings table with ⨁ symbols
6. Output: Evidence profiles, SoF tables, certainty narratives

## Guardrails & Best Practices

### Critical Rules
1. **Never skip PROSPERO registration** before Phase 3 (search) without flagging
2. **Never pool incompatible outcomes** (different definitions, timepoints, scales)
3. **Random-effects is default** for EM/critical care reviews (expect heterogeneity)
4. **Prediction intervals mandatory** for ≥3 studies (more clinically useful than I² alone)
5. **Funnel plot requires ≥10 studies** (underpowered with fewer)
6. **Do NOT upgrade RCTs** (only observational studies can be upgraded)
7. **Pre-specified subgroups only** (post-hoc subgroup analyses are observational)

### Edge Case Handling
- **Scoping review**: Use PCC framework instead of PICO; no RoB/GRADE/meta-analysis
- **Rapid review**: Single reviewer screening, abbreviated extraction, simplified synthesis
- **Zero events**: Use Mantel-Haenszel with continuity correction (0.5)
- **Extreme heterogeneity (I² >90%)**: Do not report pooled estimate as primary; investigate sources
- **<3 studies**: Can pool but prediction interval will be very wide; interpret cautiously
- **Diagnostic accuracy**: Use PIRD framework (Population, Index test, Reference standard, Diagnosis)

## Progress Tracking
Maintain state in `.opencode/sr-progress.json`:
```json
{
  "project_title": "Review title",
  "status": "active|completed|paused",
  "current_phase": "pico|protocol|search|...",
  "completed_phases": ["pico"],
  "phase_data": {
    "pico": {"status": "completed", "outputs": [...], "summary": "..."}
  },
  "total_studies": null,
  "included_studies": null,
  "last_updated": "ISO8601"
}
```

## File Outputs by Phase
- **Phase 1**: `sr-pico-table.md`, `sr-prospero-readiness.md`
- **Phase 5**: Extraction CSV, `sr-missing-data-report.md`
- **Phase 6**: `sr-rob-summary.md`, robvis visualizations
- **Phase 7**: `sr-meta-analysis-results.md`, forest/funnel plots, subgroup/sensitivity reports
- **Phase 8**: `sr-grade-evidence-profile.md`, `sr-grade-sof-table.md`, `sr-grade-certainty-text.md`
- **Phase 9**: PRISMA checklist, manuscript draft, cover letter, response to reviewers

## References
- Cochrane Handbook: https://training.cochrane.org/handbook
- PRISMA 2020: https://www.prisma-statement.org/
- PROSPERO: https://www.crd.york.ac.uk/prospero/
- GRADE: https://www.gradeworkinggroup.org/
