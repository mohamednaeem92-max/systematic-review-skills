#!/usr/bin/env python3
"""Generate a Summary of Findings (SoF) table from structured JSON input."""
import argparse, json, sys

CERTAINTY_SYMBOLS = {
    'High': '⨁⨁⨁⨁',
    'Moderate': '⨁⨁⨁◯',
    'Low': '⨁⨁◯◯',
    'Very Low': '⨁◯◯◯',
}

EXAMPLE_INPUT = '''
{
  "outcomes": [
    {
      "name": "28-day mortality",
      "studies": 5,
      "design": "RCT",
      "participants": 1250,
      "effect_measure": "RR",
      "effect_estimate": 0.78,
      "ci_lower": 0.65,
      "ci_upper": 0.92,
      "absolute_effect": "45 fewer per 1000",
      "certainty": "Moderate",
      "comments": "Downgraded for imprecision (OIS not met)"
    }
  ],
  "baseline_risk": 0.20,
  "title": "Summary of Findings: [Intervention] for [Population]"
}
'''

def generate_sof(data):
    title = data.get('title', 'Summary of Findings Table')
    baseline_risk = data.get('baseline_risk', None)

    lines = []
    lines.append(f"## {title}\n")
    if baseline_risk:
        lines.append(f"Assumed comparator risk: {baseline_risk:.1%}\n")

    lines.append("| Outcome | Studies (N) | Design | Participants (N) | Effect Estimate (95% CI) | Absolute Effect | Certainty | Comments |")
    lines.append("|---------|-------------|--------|------------------|--------------------------|-----------------|-----------|----------|")

    for o in data.get('outcomes', []):
        name = o.get('name', 'Outcome')
        studies = o.get('studies', '—')
        design = o.get('design', '—')
        n = o.get('participants', '—')
        ee = o.get('effect_estimate', '—')
        em = o.get('effect_measure', '')
        ci_l = o.get('ci_lower', '')
        ci_u = o.get('ci_upper', '')
        if ee != '—' and ci_l and ci_u:
            effect_str = f"{em} {ee} ({ci_l} to {ci_u})"
        else:
            effect_str = str(ee)
        absolute = o.get('absolute_effect', '—')
        certainty = o.get('certainty', 'Very Low')
        symbol = CERTAINTY_SYMBOLS.get(certainty, '')
        comments = o.get('comments', '')
        lines.append(f"| {name} | {studies} | {design} | {n} | {effect_str} | {absolute} | {symbol} {certainty} | {comments} |")

    lines.append(f"\nGRADE certainty symbols:")
    for level, sym in CERTAINTY_SYMBOLS.items():
        lines.append(f"- {sym} = {level}")

    return '\n'.join(lines)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate GRADE Summary of Findings table')
    parser.add_argument('--input', help='JSON file with outcomes data')
    parser.add_argument('--output', help='Output markdown file (default: stdout)')
    args = parser.parse_args()

    if args.input:
        with open(args.input) as f:
            data = json.load(f)
    else:
        print("No input file specified. Reading from stdin (paste JSON, then Ctrl+D):")
        print(f"Example format:\n{EXAMPLE_INPUT}\n")
        data = json.load(sys.stdin)

    output = generate_sof(data)

    if args.output:
        with open(args.output, 'w') as f:
            f.write(output)
        print(f"SoF table written to: {args.output}")
    else:
        print(output)
