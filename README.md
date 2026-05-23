# Systematic Review Methodology Framework

A comprehensive, Cochrane Handbook-aligned systematic review methodology framework with 20+ specialized skills covering the entire SR lifecycle.

## 📋 Overview

This framework provides structured, evidence-based guidance for conducting systematic reviews from initial brainstorming through publication and updates. Each skill represents a specific phase or methodological component of the systematic review process.

## 🎯 Key Features

- **Cochrane-Aligned**: All methods follow Cochrane Handbook guidelines with specific chapter references
- **Phase-Based Organization**: 11 phases (0-10) covering complete SR lifecycle
- **EM/CC Specialization**: Emergency Medicine and Critical Care focused methodologies
- **Practical Tools**: Python/R scripts for common analytical tasks
- **Decision Rules**: Clear guidance for methodological choices
- **Exception Handling**: Guidance for edge cases and special scenarios

## 📁 Skill Architecture

### Phase 0: Brainstorming
- **sr-brainstorm**: Topic identification and feasibility assessment

### Phase 1: Question Formulation
- **sr-pico**: PICO(T) framework development

### Phase 2: Protocol Development
- **sr-protocol**: Protocol writing and registration
- **sr-prospective**: Prospective meta-analysis and living reviews

### Phase 3: Search Strategy
- **sr-search**: Comprehensive literature search design

### Phase 4: Study Selection
- **sr-screening**: Title/abstract and full-text screening

### Phase 5: Data Extraction
- **sr-extraction**: Standardized data extraction

### Phase 6: Risk of Bias Assessment
- **sr-rob**: RoB 2.0 for randomized trials
- **sr-rob-me**: Risk of Bias in Measurement Instruments
- **sr-adverse-effects**: Harms assessment methodology

### Phase 7: Synthesis
- **sr-synthesis**: Meta-analysis methods
- **sr-narrative-synthesis**: When meta-analysis isn't possible
- **sr-rct-variants**: Cluster, crossover, and multi-arm trials

### Phase 8: Special Topics
- **sr-complex-interventions**: Complex intervention reviews
- **sr-economic**: Economic evaluation synthesis
- **sr-patient-reported-outcomes**: PRO/COSMIN methodology

### Phase 9: Interpretation & Reporting
- **sr-grade**: GRADE certainty assessment
- **sr-interpretation**: Results interpretation
- **sr-writing**: Manuscript preparation

### Phase 10: Updates
- **sr-update**: Living and updating reviews

## 🚀 Quick Start

### For New Reviews
1. Start with `sr-brainstorm` to identify your topic
2. Move to `sr-pico` to formulate your question
3. Use `sr-protocol` to write your protocol
4. Follow the phase sequence through to completion

### For Ongoing Reviews
Check `skills/sr-progress.json` to see current status and next steps.

### Using Skills
Each skill directory contains:
- `SKILL.md`: Main guidance document
- `assets/`: Templates, checklists, and examples
- `scripts/`: Analytical tools (Python/R)

## 📊 Current Project Status

**Project**: ECPR for Refractory Cardiac Arrest: Patient Selection and Outcomes
- **Status**: Active
- **Current Phase**: Protocol development
- **Completed**: Brainstorming, PICO formulation

## 🔧 Available Scripts

### Risk of Bias
- `rob_kappa.py`: Inter-rater reliability calculation
- `robvis_csv.py`: Generate risk-of-bias visualization data

### Meta-Analysis
- `cluster_ma.R`: Cluster trial meta-analysis
- `rare_events_ma.R`: Bayesian rare events analysis
- `cumulative_ma.R`: Cumulative meta-analysis
- `tsa_analysis.R`: Trial sequential analysis

### Data Processing
- `deduplicate_ris.py`: Remove duplicate citations
- `zero_event_handler.py`: Handle zero-event studies
- `split_control.py`: Split shared control groups

### Visualization
- `harvest_plot.R`: Harvest plots for narrative synthesis
- `albatross_plot.R`: Albatross plots

## 🆕 Missing Components (Roadmap)

The following specialized skills are planned:

- [ ] **sr-diagnostic**: Diagnostic test accuracy reviews (QUADAS-2)
- [ ] **sr-scoping**: Scoping review workflow (PRISMA-ScR)
- [ ] **sr-network**: Network meta-analysis (PRISMA-NMA)
- [ ] **sr-umbrella**: Umbrella review methodology
- [ ] **sr-individual-patient-data**: IPD meta-analysis workflow

## 📖 Documentation

### Core References
- Cochrane Handbook for Systematic Reviews of Interventions (v6.4)
- PRISMA 2020 Statement
- GRADE Working Group guidance
- MECCIR standards for emergency care research

### Decision Trees
See individual skill documents for phase-specific decision trees.

### Glossary
- **ECPR**: Extracorporeal Cardiopulmonary Resuscitation
- **OHCA**: Out-of-Hospital Cardiac Arrest
- **EDCA**: Emergency Department Cardiac Arrest
- **RoB**: Risk of Bias
- **GRADE**: Grading of Recommendations Assessment, Development and Evaluation

## 🔗 Integration Opportunities

Future enhancements may include:
- Citation management (Zotero/EndNote) APIs
- PROSPERO API for protocol checking
- PubMed E-utilities integration
- Automatic PRISMA flow diagram generation
- Systematic review platform integrations (Covidence, DistillerSR)

## 📝 Example Projects

Templates and examples available in skill assets directories:
- Protocol templates (Word/LaTeX)
- Data extraction forms (Excel/REDCap)
- Analysis scripts with sample data
- PRISMA flow diagrams

## 🤝 Contributing

This framework follows Cochrane methodology updates. Contributions should:
1. Reference specific Cochrane Handbook chapters
2. Include practical examples
3. Provide templates where applicable
4. Test all scripts with sample data

## 📄 License

This methodology framework is provided for educational and research purposes. Users should verify all methods against current Cochrane guidance before application.

## 📞 Support

For questions about specific methods:
1. Check the relevant skill's SKILL.md file
2. Review asset templates and examples
3. Consult Cochrane Handbook directly
4. Contact your review team's methodologist

---

**Version**: 1.0  
**Last Updated**: 2024  
**Aligned with**: Cochrane Handbook v6.4
