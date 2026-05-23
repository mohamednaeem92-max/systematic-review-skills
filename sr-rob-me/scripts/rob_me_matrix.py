#!/usr/bin/env python3
"""ROB-ME study × MA matrix generator — Cochrane Handbook Ch 13"""
import argparse, csv, json

class ROBME:
    CODES = {'available': '✓', 'not_measured': '~', 'unclear': '?', 'selective': 'X'}

    def __init__(self, studies, outcomes):
        self.studies = studies
        self.outcomes = outcomes
        self.matrix = {s: {o: '?' for o in outcomes} for s in studies}

    def set_status(self, study, outcome, status):
        if study not in self.matrix:
            raise ValueError(f"Unknown study: {study}")
        if outcome not in self.outcomes:
            raise ValueError(f"Unknown outcome: {outcome}")
        if status not in self.CODES:
            raise ValueError(f"Status must be one of: {', '.join(self.CODES.keys())}")
        self.matrix[study][outcome] = self.CODES[status]

    def generate_report(self):
        n_studies = len(self.studies)
        results = {}
        for outcome in self.outcomes:
            codes = [self.matrix[s][outcome] for s in self.studies]
            avail = codes.count('✓')
            missing = codes.count('∼') + codes.count('?') + codes.count('X')
            selective = codes.count('X')
            results[outcome] = {
                'studies': n_studies,
                'available': avail,
                'missing': missing,
                'selective_non_report': selective,
                'percent_missing': round(missing / n_studies * 100, 1),
            }
        return results

    def to_csv(self, filepath):
        with open(filepath, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Study'] + self.outcomes)
            for s in self.studies:
                row = [s] + [self.matrix[s][o] for o in self.outcomes]
                writer.writerow(row)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='ROB-ME matrix generator')
    parser.add_argument('--studies', required=True, help='Comma-separated study IDs')
    parser.add_argument('--outcomes', required=True, help='Comma-separated outcome names')
    parser.add_argument('--output', help='Output CSV path')
    args = parser.parse_args()

    studies = [s.strip() for s in args.studies.split(',')]
    outcomes = [o.strip() for o in args.outcomes.split(',')]
    rob = ROBME(studies, outcomes)
    print(f"ROB-ME matrix created: {len(studies)} studies × {len(outcomes)} outcomes")
    print(f"\nSet status for each study-outcome pair using: --set study,outcome,status")
    print(f"Status codes: available, not_measured, unclear, selective")
    print(f"\nMatrix preview:")
    print(f"{'Study':<20} {' | '.join(outcomes)}")
    print("-" * (20 + 5 * len(outcomes)))
    for s in studies:
        row = [f"{s:<20}"] + [rob.matrix[s][o] for o in outcomes]
        print("  ".join(row))
    if args.output:
        rob.to_csv(args.output)
        print(f"\nSaved to {args.output}")
