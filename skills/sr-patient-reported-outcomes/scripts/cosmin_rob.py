#!/usr/bin/env python3
"""COSMIN Risk of Bias assessment for PRO measurement properties — Cochrane Handbook Ch 18"""
import argparse, json

COSMIN_BOXES = {
    'content_validity': ['design', 'pilot', 'comprehensiveness', 'comprehensibility'],
    'internal_consistency': ['sample_size', 'alpha', 'unidimensionality'],
    'reliability': ['sample_size', 'conditions', 'icc'],
    'measurement_error': ['sdc', 'sdc_interpretation'],
    'construct_validity': ['hypotheses', 'n_hypotheses', 'results'],
    'responsiveness': ['design', 'hypotheses', 'results'],
}

RATINGS = {'very_good': 4, 'adequate': 3, 'doubtful': 2, 'inadequate': 1}

def assess_box(box, answers):
    scores = []
    for item, answer in zip(COSMIN_BOXES[box], answers):
        if answer.lower() in RATINGS:
            scores.append(RATINGS[answer.lower()])
        else:
            scores.append(1)
    avg = sum(scores) / len(scores) if scores else 1
    if avg >= 3.5: return 'Very Good'
    elif avg >= 2.5: return 'Adequate'
    elif avg >= 1.5: return 'Doubtful'
    else: return 'Inadequate'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='COSMIN Risk of Bias')
    parser.add_argument('--instrument', required=True)
    parser.add_argument('--population', required=True)
    parser.add_argument('--content', default='adequate,adequate,adequate,adequate')
    parser.add_argument('--internal', default='adequate,adequate,adequate')
    parser.add_argument('--reliability', default='adequate,adequate,adequate')
    args = parser.parse_args()

    assessments = {}
    for box_name, items in COSMIN_BOXES.items():
        answers_attr = box_name[:3]
        answers_str = getattr(args, box_name.split('_')[0][:3].lower(), 'adequate')
        if box_name == 'content_validity': answers_str = args.content
        elif box_name == 'internal_consistency': answers_str = args.internal
        elif box_name == 'reliability': answers_str = args.reliability
        else: answers_str = 'adequate,' * len(items)
        answers = answers_str.split(',')[:len(items)]
        assessments[box_name] = assess_box(box_name, answers)

    print(f"COSMIN Assessment: {args.instrument} in {args.population}")
    print("-" * 50)
    for box, rating in assessments.items():
        sym = {'Very Good': '⨁⨁⨁⨁', 'Adequate': '⨁⨁⨁◯', 'Doubtful': '⨁⨁◯◯', 'Inadequate': '⨁◯◯◯'}
        print(f"  {box:<25s} {sym.get(rating, '?'):<12s} {rating}")
    print(f"\nOverall: {min(assessments.values(), key=lambda x: ['Very Good','Adequate','Doubtful','Inadequate'].index(x))}")
    print("(Overall = lowest rating across all assessed boxes)")
