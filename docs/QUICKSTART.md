# Quick Start Guide

## For First-Time Users

### Step 1: Understand the Framework
This framework organizes systematic review methodology into **skills**, each representing a specific phase or methodological component.

### Step 2: Identify Your Starting Point

**New Review?** Start here:
```
sr-brainstorm → sr-pico → sr-protocol → sr-search → sr-screening → ...
```

**Already Have a Protocol?** Jump to:
```
sr-search (if ready to search)
sr-screening (if searches complete)
sr-extraction (if screening done)
```

**Need Specialized Methods?** Check:
- Diagnostic tests → `sr-diagnostic`
- Multiple interventions → `sr-network`
- Complex interventions → `sr-complex-interventions`
- Economic evaluations → `sr-economic`

### Step 3: Use the Skills

Each skill directory contains:
```
skill-name/
├── SKILL.md          # Main guidance (read this first!)
├── assets/           # Templates, checklists, examples
└── scripts/          # Python/R tools for analysis
```

### Step 4: Track Progress

Update `skills/sr-progress.json` as you complete phases:
```json
{
  "project_title": "Your Review Title",
  "status": "active",
  "current_phase": "screening",
  "completed_phases": ["brainstorm", "pico", "protocol", "search"]
}
```

## Common Workflows

### Standard Intervention Review
```bash
# Phase 0: Brainstorm
cd skills/sr-brainstorm && cat SKILL.md

# Phase 1: PICO
cd ../sr-pico && cat SKILL.md

# Phase 2: Protocol
cd ../sr-protocol && cat SKILL.md

# Continue through all phases...
```

### Diagnostic Test Accuracy Review
```bash
# Start with standard phases through protocol
# Then use specialized synthesis:
cd skills/sr-diagnostic && cat SKILL.md
# Follow DTA-specific guidance for QUADAS-2 and meta-analysis
```

### Network Meta-Analysis
```bash
# After standard SR methods through data extraction:
cd skills/sr-network && cat SKILL.md
# Learn about transitivity, inconsistency testing, rankings
```

## Essential Scripts

### Risk of Bias Visualization
```bash
python skills/sr-rob/scripts/robvis_csv.py \
  --input rob_assessments.csv \
  --output robvis_data.json
```

### Meta-Analysis
```R
source("skills/sr-synthesis/scripts/meta_analysis.R")
run_ma(data = "extracted_data.csv")
```

### Deduplication
```bash
python skills/sr-search/scripts/deduplicate_ris.py \
  --input raw_search_results.ris \
  --output deduplicated.ris
```

## Decision Trees

### Which Review Type?
```
Do you have a specific effectiveness question?
├─ Yes → Standard systematic review
│   └─ Comparing ≥3 interventions? → Network meta-analysis
├─ No, mapping a field → Scoping review (sr-scoping)
└─ Synthesizing existing reviews → Umbrella review (sr-umbrella)
```

### Can I Pool Data?
```
Are studies sufficiently similar?
├─ Yes → Meta-analysis (sr-synthesis)
└─ No
    ├─ But same outcome direction → Narrative synthesis (sr-narrative-synthesis)
    └─ Different outcomes → Harvest plot / Albatross plot
```

## Getting Help

1. **Check the skill's SKILL.md** - Comprehensive guidance
2. **Review templates in assets/** - Practical examples
3. **Run example scripts** - Test with sample data
4. **Consult Cochrane Handbook** - Primary source
5. **Contact methodologist** - Complex situations

## Next Steps

After reading this guide:
1. Browse the [README.md](../README.md) for full framework overview
2. Identify your current phase
3. Open the corresponding skill's SKILL.md
4. Download relevant templates from assets/
5. Begin applying the methodology

---

**Tip**: Bookmark this guide and the main README for quick reference throughout your review!
