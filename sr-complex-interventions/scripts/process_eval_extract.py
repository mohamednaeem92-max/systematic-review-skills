#!/usr/bin/env python3
"""Structured extraction for process evaluations: fidelity, dose, reach, adaptation, context."""
import argparse, json

FIELDS = [
    ('fidelity', 'Was the intervention delivered as intended? (high/moderate/low/not reported)'),
    ('dose', 'How much was delivered/received? (number/percentage/description)'),
    ('reach', 'Who participated? (proportion of target population)'),
    ('adaptation', 'Was it modified for local context? (yes/no/description)'),
    ('context', 'What contextual factors influenced outcomes? (description)'),
]

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process evaluation extraction')
    parser.add_argument('--study', required=True, help='Study identifier')
    parser.add_argument('--fidelity', help='Fidelity (high/moderate/low/not reported)')
    parser.add_argument('--dose', help='Dose delivered/received')
    parser.add_argument('--reach', help='Reach/proportion of target population')
    parser.add_argument('--adaptation', help='Adaptation for local context')
    parser.add_argument('--context', help='Contextual factors')
    parser.add_argument('--json', help='Output as JSON file')
    args = parser.parse_args()

    data = {'study': args.study}

    # Interactive mode if flags not provided
    for field, prompt in FIELDS:
        val = getattr(args, field, None)
        if not val:
            val = input(f"{prompt}: ").strip()
        data[field] = val

    print("\n=== Process Evaluation Summary ===")
    print(f"Study: {data['study']}")
    print(f"  Fidelity: {data.get('fidelity', 'not reported')}")
    print(f"  Dose: {data.get('dose', 'not reported')}")
    print(f"  Reach: {data.get('reach', 'not reported')}")
    print(f"  Adaptation: {data.get('adaptation', 'not reported')}")
    print(f"  Context: {data.get('context', 'not reported')}")

    if args.json:
        with open(args.json, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"\nSaved to: {args.json}")
