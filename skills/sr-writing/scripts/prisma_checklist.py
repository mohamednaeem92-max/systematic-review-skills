#!/usr/bin/env python3
"""Generate a PRISMA 2020 compliance checklist from accumulated phase data."""

import argparse

PRISMA_2020_ITEMS = [
    ("1", "Title", "Identify the report as a systematic review.", "Title"),
    ("2", "Abstract", "See PRISMA 2020 for Abstracts checklist.", "Abstract"),
    ("3", "Rationale", "Describe the rationale for the review in the context of existing knowledge.", "Introduction"),
    ("4", "Objectives", "Provide an explicit statement of the objective(s) or question(s) addressed.", "Introduction"),
    ("5", "Eligibility criteria", "Specify inclusion and exclusion criteria for the review.", "Methods"),
    ("6", "Information sources", "Specify all databases, registers, websites, organisations, reference lists.", "Methods"),
    ("7", "Search strategy", "Present the full search strategy for at least one database.", "Methods/Appendix"),
    ("8", "Selection process", "Specify the methods used to decide whether a study met inclusion criteria.", "Methods"),
    ("9", "Data extraction", "Specify the methods used to extract data from reports.", "Methods"),
    ("10", "Risk of bias", "Specify the methods used to assess risk of bias in included studies.", "Methods"),
    ("11", "Effect measures", "Specify for each outcome the effect measure(s) used.", "Methods"),
    ("12", "Synthesis methods", "Describe the processes used to synthesise results.", "Methods"),
    ("13", "Reporting bias", "Specify methods used to assess risk of bias due to missing results.", "Methods"),
    ("14", "Certainty assessment", "Describe methods used to assess certainty in the body of evidence.", "Methods"),
    ("15", "Study selection", "Document the number of studies screened, assessed, and included.", "Results"),
    ("16", "Study characteristics", "Cite each included study and present its characteristics.", "Results"),
    ("17", "Risk of bias", "Present assessments of risk of bias for each included study.", "Results"),
    ("18", "Results of studies", "Present results for each included study for each outcome.", "Results"),
    ("19", "Synthesized results", "Present results of all statistical syntheses conducted.", "Results"),
    ("20", "Reporting bias", "Present results of assessments of reporting bias.", "Results"),
    ("21", "Certainty of evidence", "Present assessments of certainty in the body of evidence.", "Results"),
    ("22", "Discussion", "Provide a general interpretation of the results in the context of other evidence.", "Discussion"),
    ("23", "Limitations", "Discuss limitations of the evidence and the review process.", "Discussion"),
    ("24", "Conclusions", "Provide a general interpretation and implications for practice and research.", "Conclusion"),
    ("25", "Registration", "Provide registration information, including registration number.", "Methods"),
    ("26", "Funding", "Describe sources of funding and role of funders.", "Declarations"),
    ("27", "Conflicts of interest", "Declare any competing interests.", "Declarations"),
]

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='PRISMA 2020 checklist generator')
    parser.add_argument('--output', default='prisma-2020-checklist.md')
    parser.add_argument('--format', choices=['md', 'csv'], default='md')
    args = parser.parse_args()

    with open(args.output, 'w') as f:
        if args.format == 'md':
            f.write("# PRISMA 2020 Checklist\n\n")
            f.write("| Item | Section | Description | Location | Status |\n")
            f.write("|------|---------|-------------|----------|--------|\n")
            for num, section, desc, location in PRISMA_2020_ITEMS:
                f.write(f"| {num} | {section} | {desc} | {location} | ☐ |\n")
        else:
            import csv
            writer = csv.writer(f)
            writer.writerow(['Item', 'Section', 'Description', 'Location', 'Status'])
            for num, section, desc, location in PRISMA_2020_ITEMS:
                writer.writerow([num, section, desc, location, ''])

    print(f"PRISMA 2020 checklist written to {args.output}")
    print(f"Total items: {len(PRISMA_2020_ITEMS)}")
