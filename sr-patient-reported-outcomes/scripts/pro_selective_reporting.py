#!/usr/bin/env python3
"""Detect selective PRO reporting by comparing registered vs reported outcomes."""
import argparse, json, urllib.request, urllib.parse, sys

def fetch_clinicaltrials(nct_id):
    """Fetch study info from ClinicalTrials.gov API."""
    url = f"https://clinicaltrials.gov/api/v2/studies/{nct_id}"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read())
    except Exception as e:
        return None

def extract_pro_outcomes(data):
    """Extract PRO outcomes from ClinicalTrials.gov response."""
    pros = []
    try:
        outcomes = data.get('study', {}).get('protocolSection', {}).get('outcomesModule', {})
        for key in ('primaryOutcomes', 'secondaryOutcomes'):
            for outcome in outcomes.get(key, []):
                measure = outcome.get('measure', '')
                if any(kw in measure.lower() for kw in ['quality of life', 'qol', 'pain', 'questionnaire',
                                                         'score', 'scale', 'index', 'survey', 'report',
                                                         'eq-5d', 'sf-36', 'promis', 'vas', 'nrs',
                                                         'hads', 'patient']):
                    pros.append({
                        'type': key.replace('Outcomes', ''),
                        'measure': measure,
                        'time_frame': outcome.get('timeFrame', ''),
                        'description': outcome.get('description', ''),
                    })
    except Exception:
        pass
    return pros

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Detect selective PRO reporting')
    parser.add_argument('--nct', required=True, help='ClinicalTrials.gov identifier (NCTxxxxx)')
    parser.add_argument('--reported', help='JSON file with reported PROs from manuscript')
    parser.add_argument('--output', help='Output JSON file with comparison')
    args = parser.parse_args()

    print(f"Checking PRO selective reporting for: {args.nct}\n")

    # Fetch registration data
    print("Fetching trial registration from ClinicalTrials.gov...")
    data = fetch_clinicaltrials(args.nct)
    if data is None:
        print("Could not fetch trial data. Check the NCT ID or internet connection.")
        print("Manual check: https://clinicaltrials.gov/ct2/show/" + args.nct)
        sys.exit(1)

    registered_pros = extract_pro_outcomes(data)
    if not registered_pros:
        print("No PRO outcomes found in trial registration.")
        print("This may indicate PROs were not pre-specified — high risk of selective reporting.")
        registered_pros = []

    print(f"\nRegistered PROs ({len(registered_pros)}):")
    for pro in registered_pros:
        print(f"  [{pro['type']}] {pro['measure']} ({pro['time_frame']})")

    # Compare with reported PROs
    if args.reported:
        with open(args.reported) as f:
            reported_data = json.load(f)
        reported_pros = reported_data.get('reported_pros', [])

        print(f"\nReported PROs ({len(reported_pros)}):")
        for pro in reported_pros:
            print(f"  {pro.get('measure', pro)}")

        registered_names = set(p['measure'].lower().strip().rstrip('.') for p in registered_pros)
        reported_names = set(p['measure'].lower().strip().rstrip('.') if isinstance(p, dict) else p.lower().strip().rstrip('.') for p in reported_pros)

        missing = registered_names - reported_names
        extra = reported_names - registered_names

        print(f"\n=== Selective Reporting Assessment ===")
        if missing:
            print(f"⚠ MISSING from manuscript (registered but not reported):")
            for m in sorted(missing):
                print(f"  - {m}")
        else:
            print("✓ All registered PROs were reported.")

        if extra:
            print(f"\n⚠ EXTRA in manuscript (reported but not registered):")
            for e in sorted(extra):
                print(f"  - {e}")
        else:
            print("✓ No extra PROs beyond those registered.")

        if missing or extra:
            print("\n→ Potential selective PRO reporting detected.")
        else:
            print("\n→ No evidence of selective PRO reporting.")
    else:
        print("\nTo compare with manuscript, provide --reported JSON file.")
        print("Format: {\"reported_pros\": [\"EQ-5D-5L index\", \"VAS pain\", ...]}")
        print("\nTemplate for reported PROs:")
        template = {"reported_pros": [p['measure'] for p in registered_pros]}
        print(json.dumps(template, indent=2))

    if args.output:
        result = {
            'nct': args.nct,
            'registered_pros': registered_pros,
        }
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"\nResults saved to: {args.output}")
