#!/usr/bin/env python3
"""Assess applicability of evidence across 4 dimensions (Cochrane Handbook Ch 15.2)."""
import argparse, json

DIMENSIONS = [
    {
        'name': 'Biological variation',
        'description': 'Are the study populations similar to the target population?',
        'aspects': ['Age', 'Sex', 'Disease severity', 'Comorbidities']
    },
    {
        'name': 'Contextual variation',
        'description': 'Are the settings similar?',
        'aspects': ['Setting (ED, ICU, pre-hospital)', 'Resource availability', 'Staffing', 'Protocols']
    },
    {
        'name': 'Variation in adherence',
        'description': 'Would real-world adherence differ from trial conditions?',
        'aspects': ['Monitoring intensity', 'Follow-up frequency', 'Protocol compliance']
    },
    {
        'name': 'Values and preferences',
        'description': 'Would patients value outcomes the same way?',
        'aspects': ['Outcome importance', 'Risk tolerance', 'Treatment burden']
    },
]

def assess_applicability(pico, notes=None):
    print(f"\nApplicability Assessment for: {pico}\n")
    print("=" * 60)

    results = {}
    for dim in DIMENSIONS:
        print(f"\n{dim['name']}")
        print(f"  {dim['description']}")
        print(f"  Consider: {', '.join(dim['aspects'])}")
        rating = input("  Rating (direct/somewhat indirect/very indirect): ").strip().lower()
        while rating not in ['direct', 'somewhat indirect', 'very indirect', 'd', 'si', 'vi']:
            rating = input("  Choose: direct, somewhat indirect, or very indirect: ").strip().lower()
        rating_map = {'d': 'direct', 'si': 'somewhat indirect', 'vi': 'very indirect',
                      'direct': 'direct', 'somewhat indirect': 'somewhat indirect', 'very indirect': 'very indirect'}
        rating = rating_map.get(rating, rating)
        rationale = input("  Rationale (optional): ").strip()
        results[dim['name']] = {'rating': rating, 'rationale': rationale}

    print("\n" + "=" * 60)
    print(f"\nApplicability Summary for: {pico}\n")
    overall = 'direct'
    for dim in DIMENSIONS:
        r = results[dim['name']]['rating']
        print(f"  {dim['name']}: {r}")
        if r != 'direct':
            overall = 'somewhat indirect' if overall == 'direct' else 'very indirect'
    print(f"\n  Overall: The evidence is {overall} for the target population and setting.")
    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Assess applicability of evidence (Ch 15.2)')
    parser.add_argument('--pico', required=True, help='PICO summary (e.g., sepsis,vasopressors,mortality,icu)')
    parser.add_argument('--notes', help='Additional context notes')
    args = parser.parse_args()

    pico_clean = args.pico.replace(',', ' | ')
    assess_applicability(pico_clean, args.notes)
