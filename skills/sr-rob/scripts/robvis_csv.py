#!/usr/bin/env python3
"""Generate robvis-ready CSV from study-domain judgments."""

import csv, argparse

JUDGMENTS = ['Low', 'Some concerns', 'High risk', 'Critical risk', 'No information']
TOOLS = {
    'rob2': ['D1_Randomization', 'D2_Deviations', 'D3_Missing_data', 'D4_Outcome_measurement', 'D5_Selective_reporting'],
    'robins': ['D1_Confounding', 'D2_Selection', 'D3_Classification', 'D4_Deviations', 'D5_Missing_data', 'D6_Outcome_measurement', 'D7_Selective_reporting'],
    'quadas2': ['D1_Patient_selection', 'D2_Index_test', 'D3_Reference_standard', 'D4_Flow_timing'],
    'quips': ['D1_Participation', 'D2_Attrition', 'D3_Prognostic_factor', 'D4_Outcome', 'D5_Confounding', 'D6_Analysis'],
}

def overall_judgment(domain_judgments):
    if 'Critical risk' in domain_judgments:
        return 'Critical risk'
    if 'High risk' in domain_judgments:
        return 'High risk'
    if 'Some concerns' in domain_judgments:
        return 'Some concerns'
    return 'Low'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate robvis-ready CSV')
    parser.add_argument('--input', required=True, help='Input CSV: Study,Domain,Judgment')
    parser.add_argument('--output', required=True, help='Output CSV: Study per row, domains as columns')
    parser.add_argument('--tool', choices=list(TOOLS.keys()), required=True)
    args = parser.parse_args()

    studies = {}
    with open(args.input) as f:
        reader = csv.DictReader(f)
        for row in reader:
            study = row['Study']
            if study not in studies:
                studies[study] = {}
            studies[study][row['Domain']] = row['Judgment']

    domains = TOOLS[args.tool]
    with open(args.output, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Study'] + domains + ['Overall'])
        for study in sorted(studies.keys()):
            row = [study]
            domain_vals = []
            for d in domains:
                j = studies[study].get(d, 'No information')
                if j not in JUDGMENTS:
                    j = 'No information'
                row.append(j)
                domain_vals.append(j)
            row.append(overall_judgment(domain_vals))
            writer.writerow(row)

    print(f"robvis-ready CSV written to {args.output}")
    print(f"Studies: {len(studies)}, Tool: {args.tool}, Domains: {len(domains)}")
