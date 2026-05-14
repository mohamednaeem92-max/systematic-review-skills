#!/usr/bin/env python3
import csv, argparse, math

def load_judgments(filepath):
    judgments = {}
    with open(filepath) as f:
        reader = csv.DictReader(f)
        for row in reader:
            study = row['Study']
            judgments[study] = {k: v for k, v in row.items() if k != 'Study'}
    return judgments

def compute_kappa(j1, j2):
    total = 0
    agreed = 0
    for study in j1:
        if study in j2:
            for domain in j1[study]:
                if domain in j2[study]:
                    total += 1
                    if j1[study][domain].lower() == j2[study][domain].lower():
                        agreed += 1
    if total == 0:
        return 0, 0, 0
    p_obs = agreed / total
    p_exp = 0.5
    kappa = (p_obs - p_exp) / (1 - p_exp) if p_exp < 1 else 1
    se = math.sqrt(p_obs * (1 - p_obs) / total) / (1 - p_exp) if p_exp < 1 else 0
    return kappa, se, p_obs

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Calculate inter-rater kappa for RoB domain judgments')
    parser.add_argument('--reviewer1', required=True, help='CSV from reviewer 1')
    parser.add_argument('--reviewer2', required=True, help='CSV from reviewer 2')
    args = parser.parse_args()

    j1 = load_judgments(args.reviewer1)
    j2 = load_judgments(args.reviewer2)
    kappa, se, agreement = compute_kappa(j1, j2)

    print(f"Overall agreement: {agreement:.1%}")
    print(f"Cohen's κ: {kappa:.3f}")
    print(f"SE: {se:.3f}")
    if kappa > 0.80:
        print("Interpretation: Excellent agreement")
    elif kappa > 0.60:
        print("Interpretation: Good agreement")
    elif kappa > 0.40:
        print("Interpretation: Moderate agreement — discuss discrepancies")
    else:
        print("Interpretation: Poor agreement — recalibrate before proceeding")
