#!/usr/bin/env python3
"""Economic evaluation data extraction form — Cochrane Handbook Ch 20"""
import argparse, json

FIELDS = [
    'study', 'year', 'country', 'currency', 'currency_year', 'perspective',
    'time_horizon', 'discount_rate', 'intervention', 'comparator',
    'cost_intervention', 'cost_comparator', 'effect_intervention', 'effect_comparator',
    'effect_type', 'icer', 'icer_currency', 'sensitivity_type', 'results_robust',
    'funding', 'conflicts'
]

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Economic data extractor')
    parser.add_argument('--study', required=True)
    parser.add_argument('--perspective', choices=['healthcare', 'societal', 'patient', 'other'], default='healthcare')
    parser.add_argument('--cost-i', type=float, help='Cost intervention')
    parser.add_argument('--cost-c', type=float, help='Cost comparator')
    parser.add_argument('--effect-i', type=float, help='Effect intervention')
    parser.add_argument('--effect-c', type=float, help='Effect comparator')
    parser.add_argument('--effect-type', choices=['qaly', 'life_years', 'cases_prevented', 'natural'], default='qaly')
    parser.add_argument('--icer', type=float, help='Incremental cost-effectiveness ratio')
    parser.add_argument('--output-json', action='store_true')

    args = parser.parse_args()

    data = {
        'study': args.study,
        'perspective': args.perspective,
        'cost_intervention': args.cost_i,
        'cost_comparator': args.cost_c,
        'effect_intervention': args.effect_i,
        'effect_comparator': args.effect_c,
        'effect_type': args.effect_type,
        'icer': args.icer,
    }

    if args.output_json:
        print(json.dumps(data, indent=2))
    else:
        print(f"Economic extraction for: {args.study}")
        print(f"Perspective: {args.perspective}")
        if args.cost_i is not None and args.cost_c is not None:
            inc_cost = args.cost_i - args.cost_c
            print(f"Incremental cost: {inc_cost:.2f}")
        if args.effect_i is not None and args.effect_c is not None:
            inc_effect = args.effect_i - args.effect_c
            print(f"Incremental effect ({args.effect_type}): {inc_effect:.4f}")
        if args.icer is not None:
            print(f"ICER: {args.icer:.2f} per {args.effect_type}")
            threshold = 50000 if args.effect_type == 'qaly' else None
            if threshold and args.icer < threshold:
                print(f"Interpretation: Cost-effective at {threshold}/{args.effect_type} threshold")
            elif threshold:
                print(f"Interpretation: NOT cost-effective at {threshold}/{args.effect_type} threshold")
