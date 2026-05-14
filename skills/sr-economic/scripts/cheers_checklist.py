#!/usr/bin/env python3
"""CHEERS 2022 (28 items) compliance checklist generator for economic evaluations."""
import argparse, json

CHEERS_2022 = [
    ("1", "Title", "Identify the study as an economic evaluation.", "Title"),
    ("2", "Abstract", "Provide a structured summary with key parameters.", "Abstract"),
    ("3", "Background and objectives", "Describe context, existing evidence, and study question.", "Introduction"),
    ("4", "Health economic analysis plan", "Pre-specified plan registered or published.", "Methods"),
    ("5", "Study population", "Describe population and subgroups.", "Methods"),
    ("6", "Setting and location", "Describe the setting and geographic location.", "Methods"),
    ("7", "Perspective", "State the perspective (healthcare, societal, etc.).", "Methods"),
    ("8", "Comparators", "Describe all comparators.", "Methods"),
    ("9", "Time horizon", "State the time horizon and justify.", "Methods"),
    ("10", "Discount rate", "Report discount rate(s) and justify.", "Methods"),
    ("11", "Choice of health outcomes", "Describe outcomes and their selection.", "Methods"),
    ("12", "Measurement of outcomes", "Describe how outcomes were measured.", "Methods"),
    ("13", "Valuation of outcomes", "Describe the valuation method (e.g., EQ-5D, VAS).", "Methods"),
    ("14", "Measurement and valuation of resources and costs", "Describe cost measurement.", "Methods"),
    ("15", "Currency, price date, and conversion", "Report currency, year, and conversion method.", "Methods"),
    ("16", "Rationale and description of model", "Describe the decision-analytic model.", "Methods"),
    ("17", "Analytics and assumptions", "Describe analytic methods and key assumptions.", "Methods"),
    ("18", "Characterising uncertainty", "Describe sensitivity analyses.", "Methods"),
    ("19", "Approach to engagement with patients and others", "Describe stakeholder involvement.", "Methods"),
    ("20", "Study parameters", "Report all input parameters in a table.", "Results"),
    ("21", "Incremental costs and outcomes", "Present incremental costs and effects.", "Results"),
    ("22", "Characterising uncertainty", "Present deterministic and probabilistic results.", "Results"),
    ("23", "Characterising heterogeneity", "Present subgroup analyses.", "Results"),
    ("24", "Discussion", "Discuss findings, limitations, generalisability.", "Discussion"),
    ("25", "Effect of engagement with patients and others", "Describe impact of stakeholder input.", "Discussion"),
    ("26", "Conclusion", "State conclusions.", "Conclusion"),
    ("27", "Source of funding", "Report funding source.", "Other"),
    ("28", "Conflicts of interest", "Declare competing interests.", "Other"),
]

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='CHEERS 2022 compliance checklist')
    parser.add_argument('--study', required=True, help='Study identifier')
    parser.add_argument('--checklist', action='store_true', help='Output empty checklist for self-assessment')
    parser.add_argument('--json', help='JSON file with completed checklist for scoring')
    args = parser.parse_args()

    print(f"CHEERS 2022 Checklist: {args.study}")
    print()

    if args.checklist:
        print("| Item | Section | Description | Location | Completed |")
        print("|------|---------|-------------|----------|-----------|")
        for num, section, desc, location in CHEERS_2022:
            print(f"| {num} | {section} | {desc} | {location} | ☐ |")

    elif args.json:
        with open(args.json) as f:
            data = json.load(f)
        completed = 0
        print("| Item | Section | Description | Completed |")
        print("|------|---------|-------------|-----------|")
        for num, section, desc, _ in CHEERS_2022:
            status = data.get(num, {}).get('completed', False)
            mark = '✓' if status else '☐'
            notes = data.get(num, {}).get('notes', '')
            print(f"| {num} | {section} | {desc} | {mark} |")
            if notes:
                print(f"| | | _Notes: {notes}_ | |")
            if status:
                completed += 1
        pct = completed / len(CHEERS_2022) * 100
        print(f"\nScore: {completed}/{len(CHEERS_2022)} ({pct:.0f}%)")
        if pct == 100:
            print("Status: Fully CHEERS 2022 compliant")
        elif pct >= 75:
            print("Status: Substantially compliant - minor items missing")
        elif pct >= 50:
            print("Status: Partially compliant - major items missing")
        else:
            print("Status: Not compliant - significant reporting gaps")

    else:
        # Print empty checklist template as JSON
        template = {}
        for num, section, desc, location in CHEERS_2022:
            template[num] = {
                'section': section,
                'description': desc,
                'location': location,
                'completed': False,
                'notes': ''
            }
        print(json.dumps(template, indent=2))
