#!/usr/bin/env python3
"""GRADE certainty of evidence calculator and SoF table generator."""

import argparse, json

STARTING_LEVELS = {
    'rct': 4, 'randomized': 4, 'randomized trial': 4,
    'observational': 2, 'obs': 2, 'cohort': 2, 'case-control': 2,
    'case series': 1, 'case report': 1,
    'diagnostic': 4, 'diagnostic accuracy': 4,
}

DISPLAY = {4: 'High', 3: 'Moderate', 2: 'Low', 1: 'Very Low'}
SYMBOLS = {4: '⨁⨁⨁⨁', 3: '⨁⨁⨁◯', 2: '⨁⨁◯◯', 1: '⨁◯◯◯'}

INTERPRETATIONS = {
    'High': 'We are very confident the true effect lies close to that of the estimate.',
    'Moderate': 'We are moderately confident in the effect estimate. The true effect is likely close to the estimate, but there is a possibility it is substantially different.',
    'Low': 'Our confidence in the effect estimate is limited. The true effect may be substantially different from the estimate.',
    'Very Low': 'We have very little confidence in the effect estimate. The true effect is likely substantially different from the estimate.',
}

def grade_certainty(starting_level, downgrades, upgrades):
    level = starting_level - downgrades + upgrades
    level = max(1, min(4, level))
    return level

def format_sof_row(outcome, n_studies, design, n_participants, estimate, ci_lower, ci_upper, abs_effect, certainty):
    level = DISPLAY.get(certainty, 'Very Low')
    sym = SYMBOLS.get(certainty, '⨁◯◯◯')
    return f"| {outcome} | {n_studies} {design} | {n_participants} | {estimate} ({ci_lower}-{ci_upper}) | {abs_effect} | {sym} {level} |"

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='GRADE certainty calculator')
    parser.add_argument('--study-design', choices=list(STARTING_LEVELS.keys()), required=True)
    parser.add_argument('--downgrade-rob', type=int, default=0, help='Risk of bias (-1 or -2)')
    parser.add_argument('--downgrade-inconsistency', type=int, default=0)
    parser.add_argument('--downgrade-indirectness', type=int, default=0)
    parser.add_argument('--downgrade-imprecision', type=int, default=0)
    parser.add_argument('--downgrade-pubbias', type=int, default=0)
    parser.add_argument('--upgrade-large-effect', type=int, default=0, help='+1 if RR>2 or <0.5, +2 if RR>5 or <0.2')
    parser.add_argument('--upgrade-dose-response', type=int, default=0)
    parser.add_argument('--upgrade-confounding', type=int, default=0)
    parser.add_argument('--outcome-name', default='Outcome')
    parser.add_argument('--json', action='store_true', help='Output as JSON')

    args = parser.parse_args()

    start = STARTING_LEVELS[args.study_design]
    total_downgrade = args.downgrade_rob + args.downgrade_inconsistency + args.downgrade_indirectness + args.downgrade_imprecision + args.downgrade_pubbias
    total_upgrade = args.upgrade_large_effect + args.upgrade_dose_response + args.upgrade_confounding
    final = grade_certainty(start, total_downgrade, total_upgrade)

    if args.json:
        print(json.dumps({
            'outcome': args.outcome_name,
            'study_design': args.study_design,
            'starting_level': DISPLAY[start],
            'downgrades': total_downgrade,
            'upgrades': total_upgrade,
            'final_level': DISPLAY[final],
            'certainty_symbol': SYMBOLS[final],
            'interpretation': INTERPRETATIONS[DISPLAY[final]],
        }, indent=2))
    else:
        print(f"Outcome: {args.outcome_name}")
        print(f"Study design: {args.study_design} (starting: {DISPLAY[start]})")
        print(f"Downgrades: {total_downgrade} (RoB:{args.downgrade_rob}, Inconsistency:{args.downgrade_inconsistency}, Indirectness:{args.downgrade_indirectness}, Imprecision:{args.downgrade_imprecision}, PubBias:{args.downgrade_pubbias})")
        print(f"Upgrades: {total_upgrade} (Large effect:{args.upgrade_large_effect}, Dose-response:{args.upgrade_dose_response}, Confounding:{args.upgrade_confounding})")
        print(f"Final certainty: {SYMBOLS[final]} {DISPLAY[final]}")
        print(f"Interpretation: {INTERPRETATIONS[DISPLAY[final]]}")
