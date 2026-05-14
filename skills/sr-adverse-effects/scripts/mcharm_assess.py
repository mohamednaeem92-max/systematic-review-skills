#!/usr/bin/env python3
"""McHarm AE-specific risk of bias assessment tool."""
import argparse, json

ITEMS = [
    {
        'id': 1,
        'item': 'Were adverse events (AEs) defined and classified?',
        'detail': 'E.g., using MedDRA coding, CTCAE grades, or pre-specified definitions',
        'options': ['Yes', 'Partial', 'No', 'Unclear']
    },
    {
        'id': 2,
        'item': 'Was there a pre-specified AE collection method?',
        'detail': 'Active surveillance (e.g., scheduled assessments, diaries) vs passive (e.g., spontaneous reports)',
        'options': ['Yes - active', 'Yes - passive', 'No', 'Unclear']
    },
    {
        'id': 3,
        'item': 'Were AEs assessed by blinded assessors?',
        'detail': 'Blinding of outcome assessors for AE determination',
        'options': ['Yes', 'No', 'Unclear', 'Not applicable']
    },
    {
        'id': 4,
        'item': 'Was the duration of AE follow-up adequate?',
        'detail': 'Sufficient to capture relevant AEs based on intervention half-life and known AE profile',
        'options': ['Yes', 'No', 'Unclear']
    },
    {
        'id': 5,
        'item': 'Were all AEs reported (including those deemed unrelated)?',
        'detail': 'Complete AE reporting regardless of attribution; both SAEs and non-serious AEs',
        'options': ['Yes - all AEs', 'Yes - SAEs only', 'No - selective', 'Unclear']
    },
]

def assess(study_name):
    judgments = {}
    print(f"\nMcHarm Assessment for: {study_name}\n")
    print("=" * 60)

    overall = 0
    max_score = len(ITEMS) * 2

    for item in ITEMS:
        print(f"\nItem {item['id']}: {item['item']}")
        print(f"  ({item['detail']})")
        print(f"  Options: {', '.join(item['options'])}")
        answer = input(f"  Enter judgment: ").strip().lower()

        while answer not in [o.lower() for o in item['options']]:
            print(f"  Invalid. Choose from: {', '.join(item['options'])}")
            answer = input("  Enter judgment: ").strip().lower()

        judgments[item['id']] = answer

        # Score: Yes=2, Partial/Yes-passive/Yes-SAEsonly=1, No/Unclear/No-selective=0
        high_score = ['yes', 'yes - active', 'yes - all aes']
        mid_score = ['partial', 'yes - passive', 'yes - saes only']
        if answer in high_score:
            score = 2
        elif answer in mid_score:
            score = 1
        else:
            score = 0
        overall += score

    pct = (overall / max_score) * 100 if max_score > 0 else 0

    print("\n" + "=" * 60)
    print(f"\nMcHarm Results for: {study_name}")
    print(f"  Score: {overall}/{max_score} ({pct:.0f}%)")
    if pct >= 80:
        print("  Overall: Low risk of AE bias")
    elif pct >= 50:
        print("  Overall: Moderate risk of AE bias")
    else:
        print("  Overall: High risk of AE bias")

    print(f"\n  Item-level judgments:")
    for item in ITEMS:
        j = judgments.get(item['id'], 'N/A')
        print(f"    Item {item['id']}: {j}")

    return {'study': study_name, 'score': overall, 'max_score': max_score, 'pct': pct, 'judgments': judgments}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='McHarm AE risk of bias assessment')
    parser.add_argument('--study', required=True, help='Study identifier')
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    args = parser.parse_args()

    result = assess(args.study)
    if args.json:
        print(json.dumps(result, indent=2))
