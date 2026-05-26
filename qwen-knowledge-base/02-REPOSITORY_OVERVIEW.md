# Systematic Review Skills — OpenCode Agent Suite

A comprehensive collection of **31 OpenCode skills** for conducting systematic reviews and meta-analyses, aligned with the **Cochrane Handbook for Systematic Reviews of Interventions**.

These skills are designed for use with [OpenCode](https://github.com/opencode-ai) AI agents. Each skill provides structured, step-by-step workflows for a specific phase or topic within the systematic review process.

---

## Repository Structure

```
systematic-review-skills/
├── README.md
├── .gitignore
│
├── sr-brainstorm/             # Phase 0 — Topic brainstorming
├── sr-pico/                   # Phase 1 — PICO development
├── sr-protocol/               # Phase 2 — Protocol writing & PROSPERO
├── sr-search/                 # Phase 3 — Literature search
├── sr-screening/              # Phase 4 — Title/abstract & full-text screening
├── sr-extraction/             # Phase 5 — Data extraction
├── sr-rob/                    # Phase 6 — Risk of bias assessment
├── sr-synthesis/              # Phase 7 — Statistical synthesis & meta-analysis
├── sr-grade/                  # Phase 8 — GRADE & Summary of Findings
├── sr-writing/                # Phase 9 — Manuscript writing
├── sr-update/                 # Phase 10 — Living review maintenance
├── sr-master/                 # Master router — orchestrates all phases
├── sr-interpretation/         # Interpretation of results (Ch 15)
├── sr-narrative-synthesis/    # Non-meta-analytic synthesis (Ch 12)
│
├── sr-adverse-effects/        # Adverse effects (Ch 19)
├── sr-complex-interventions/  # Complex interventions (Ch 17)
├── sr-economic/               # Economic evidence (Ch 20)
├── sr-patient-reported-outcomes/ # Patient-reported outcomes (Ch 18)
├── sr-prospective/            # Prospective approaches (Ch 22)
├── sr-rct-variants/           # Non-standard RCT designs (Ch 23)
├── sr-rob-me/                 # Risk of bias due to missing evidence (Ch 13)
│
├── systematic-review/         # General SR framework (all disciplines)
├── general-sr-framework/      # PRISMA 2020 for non-clinical fields
│
└── revman-orchestrator/       # RevMan CLI orchestrator
    ├── revman-calculator/     #   RevMan data calculator
    ├── revman-forest/         #   Forest plot generation
    ├── revman-funnel/         #   Funnel plot generation
    ├── revman-prisma/         #   PRISMA flow diagram
    ├── revman-studio/         #   Study-centric data management
    ├── revman-project/        #   Project management
    └── revman-export/         #   Manuscript & data export
```

---

## Skill Index

### Core Phases (Cochrane Handbook-aligned)

| # | Skill | Phase | Handbook Chapter | Description |
|---|-------|-------|-----------------|-------------|
| 0 | `sr-brainstorm` | **Phase 0** | — | Topic brainstorming and research gap exploration. Takes a broad interest and produces specific SR questions. |
| 1 | `sr-pico` | **Phase 1** | Ch 2–5 | PICO(S) framework development, eligibility criteria, question formulation with FINER criteria. |
| 2 | `sr-protocol` | **Phase 2** | Ch 1–2 | PRISMA-P compliant protocol writing, PROSPERO registration mapping, timeline estimation. |
| 3 | `sr-search` | **Phase 3** | Ch 4 | Search string construction, PubMed/EMBASE/Cochrane translation, deduplication, PRISMA-S compliance. |
| 4 | `sr-screening` | **Phase 4** | Ch 4 | Title/abstract and full-text screening, Cohen's kappa, conflict resolution, PRISMA flow. |
| 5 | `sr-extraction` | **Phase 5** | Ch 5 | Extraction form design, missing data handling (Wan/Luo formulas), SD calculation, dual extraction. |
| 6 | `sr-rob` | **Phase 6** | Ch 8 | RoB 2.0, ROBINS-I, QUADAS-2, QUIPS, JBI tools, robvis visualizations, sensitivity analysis. |
| 7 | `sr-synthesis` | **Phase 7** | Ch 9–10 | Meta-analysis, effect size calculation, heterogeneity assessment, subgroup/sensitivity, publication bias. |
| 8 | `sr-grade` | **Phase 8** | Ch 14–15 | GRADE certainty assessment, Summary of Findings tables, evidence profiles. |
| 9 | `sr-writing` | **Phase 9** | Ch 11 | PRISMA 2020 manuscript, abstract, cover letter, response to reviewers, journal formatting. |
| 10 | `sr-update` | **Phase 10** | Ch 22 | Living review maintenance, search updates, new evidence integration, automated alerts. |

### Cross-Cutting Skills

| Skill | Chapter | Description |
|-------|---------|-------------|
| `sr-master` | All | Master router that detects current phase, tracks progress, and dispatches to the correct skill. |
| `sr-interpretation` | Ch 15 | NNT calculation, SMD re-expression, applicability assessment, implications for practice/research. |
| `sr-narrative-synthesis` | Ch 12 | When meta-analysis isn't possible: vote counting, Fisher's P-combine, albatross/harvest plots. |

### Special Topics

| Skill | Chapter | Description |
|-------|---------|-------------|
| `sr-adverse-effects` | Ch 19 | Harms, rare events, zero-event studies, Peto OR, safety SoF, McHarm appraisal. |
| `sr-complex-interventions` | Ch 17 | Multi-component interventions, logic models, BCT taxonomy, component analysis, QCA. |
| `sr-economic` | Ch 20 + 20.S | Cost-effectiveness, CHEERS 2022, ICER extraction, CHEC-list appraisal. |
| `sr-patient-reported-outcomes` | Ch 18 | PROs, COSMIN, MID, responder definition, EQ-5D, SF-36, selective reporting. |
| `sr-prospective` | Ch 22 | Prospective meta-analysis (PMA), trial sequential analysis (TSA), cumulative MA. |
| `sr-rct-variants` | Ch 23 | Cluster RCTs, crossover, stepped-wedge, equivalence/non-inferiority, multi-arm. |
| `sr-rob-me` | Ch 13 | Non-reporting bias, ORBIT classification, selection models, ROB-ME matrix. |

### General Frameworks

| Skill | Description |
|-------|-------------|
| `systematic-review` | General systematic review framework for any discipline. |
| `general-sr-framework` | PRISMA 2020-compliant framework for non-clinical fields (social sciences, CS, engineering, business, education). |

### RevMan Tools

| Skill | Description |
|-------|-------------|
| `revman-orchestrator` | CLI router — dispatches `revman` commands to the correct sub-skill. |
| `revman-calculator` | Computes SD from SE/CI/IQR/range, calculates contrast data, combines arms. |
| `revman-forest` | Publication-quality forest plots from synthesis data. |
| `revman-funnel` | Funnel plots with pseudo-95% CI and Egger's test. |
| `revman-prisma` | PRISMA 2020 flow diagram from screening numbers. |
| `revman-studio` | Study-centric data management with arm-level and outcome-level data. |
| `revman-project` | Project CRUD — list, create, open, delete, configure review projects. |
| `revman-export` | Export as manuscript, data package, PRISMA checklist, or archive. |

---

## Architecture

The SR skills follow a **10-phase pipeline** aligned with the Cochrane Handbook:

```
Phase 0  ──► Phase 1  ──► Phase 2  ──► Phase 3  ──► Phase 4
Brainstorm    PICO         Protocol      Search        Screening
                                │
Phase 10 ◄── Phase 9  ◄── Phase 8  ◄── Phase 7  ◄── Phase 5
Update        Writing       GRADE        Synthesis     Extraction
                                │
                           Phase 6
                           Risk of Bias
```

**`sr-master`** is the gateway — it detects where you are and routes to the right phase skill.

**`revman-orchestrator`** is a parallel CLI gateway for RevMan-specific operations.

Each skill contains:
- `SKILL.md` — the skill instructions and workflow
- `scripts/` — executable helpers (Python, R, Bash)
- `assets/` — reference templates, checklists, glossaries
- `references/` — detailed protocols and methodology docs

---

## Getting Started

### Prerequisites

- [OpenCode](https://github.com/opencode-ai) CLI
- Skills installed via:
  ```bash
  opencode skill install <skill-name>
  ```

### Starting a Review

```bash
# Start with topic brainstorming
opcode skill sr-brainstorm

# Or jump to any phase
opcode skill sr-pico
opcode skill sr-protocol
# ...
```

### Using the Master Router

The `sr-master` skill detects your current phase and routes commands:

```bash
opcode skill sr-master
# → "Welcome to your systematic review. Current phase: Phase 3 — Search."
```

### Using RevMan Tools

```bash
revman calc      → revman-calculator
revman forest    → revman-forest
revman project   → revman-project
# ... etc.
```

---

## Skill Composition

Each skill follows a consistent structure:

```
skill-name/
├── SKILL.md              # Main instructions (required)
├── scripts/              # Executable helpers
│   ├── *.py              # Python scripts
│   ├── *.R               # R scripts for meta-analysis
│   └── *.sh              # Shell automation
├── assets/               # Reference materials
│   ├── *.md              # Guides, templates, glossaries
│   ├── *.csv             # Template spreadsheets
│   └── *.Rmd             # R Markdown reports
└── references/           # Detailed protocols
    └── *.md              # Deep reference documentation
```

---

## License

All skills are provided under the [MIT License](LICENSE).

---

## References

- [Cochrane Handbook for Systematic Reviews of Interventions](https://training.cochrane.org/handbook)
- [PRISMA 2020 Statement](https://www.prisma-statement.org/)
- [PROSPERO](https://www.crd.york.ac.uk/prospero/)
- [GRADE Working Group](https://www.gradeworkinggroup.org/)
