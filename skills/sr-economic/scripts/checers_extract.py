#!/usr/bin/env python3
"""CHEC-list 19-item critical appraisal for economic evaluations — Cochrane Handbook Ch 20"""
import argparse, json

CHEC_ITEMS = [
    ("Q1", "Is the study population clearly described?"),
    ("Q2", "Are competing alternatives clearly described?"),
    ("Q3", "Is the research question clearly stated?"),
    ("Q4", "Is the study design appropriate for the question?"),
    ("Q5", "Are all relevant costs identified?"),
    ("Q6", "Are costs measured appropriately?"),
    ("Q7", "Are costs valued appropriately?"),
    ("Q8", "Are all relevant outcomes identified?"),
    ("Q9", "Are outcomes measured appropriately?"),
    ("Q10", "Are outcomes valued appropriately?"),
    ("Q11", "Is discounting applied (if >1 year)?"),
    ("Q12", "Is incremental analysis performed?"),
    ("Q13", "Are sensitivity analyses conducted?"),
    ("Q14", "Are results presented with uncertainty?"),
    ("Q15", "Do conclusions follow from the data?"),
    ("Q16", "Is the study free of sponsoring bias?"),
    ("Q17", "Are ethical and distributional issues discussed?"),
    ("Q18", "Are limitations discussed?"),
    ("Q19", "Are conflicts of interest reported?"),
]

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='CHEC-list economic critical appraisal')
    parser.add_argument('--study', required=True)
    parser.add_argument('--scores', required=True, help='Comma-separated Y/N/NA scores for 19 items')
    args = parser.parse_args()

    scores = args.scores.split(',')
    if len(scores) != 19:
        print(f"ERROR: Expected 19 items, got {len(scores)}")
        exit(1)
    
    total = 0
    max_possible = 0
    results = []
    for (qid, question), score in zip(CHEC_ITEMS, scores):
        score = score.strip().upper()
        if score == 'Y':
            total += 1
            max_possible += 1
            results.append((qid, question, '✓', 1))
        elif score == 'N':
            max_possible += 1
            results.append((qid, question, '✗', 0))
        elif score == 'NA':
            results.append((qid, question, '—', None))
        else:
            print(f"ERROR: Invalid score '{score}' for {qid}")
            exit(1)

    pct = (total / max_possible * 100) if max_possible > 0 else 0
    print(f"CHEC-list assessment for: {args.study}")
    print(f"{'Item':<5} {'Question':<65} {'Score':<6}")
    print("-" * 76)
    for qid, question, symbol, _ in results:
        print(f"{qid:<5} {question:<65} {symbol:<6}")
    print(f"\nScore: {total}/{max_possible} ({pct:.0f}%)")
    if pct >= 80: print("Quality: High")
    elif pct >= 50: print("Quality: Moderate")
    else: print("Quality: Low")
