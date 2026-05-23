#!/usr/bin/env python3
"""Calculate or retrieve MIDs (Minimal Important Differences) for common PROs."""
import argparse, json, math

# Published MIDs for common PROs (from literature)
PUBLISHED_MIDS = {
    'EQ-5D-5L': {'index': 0.07, 'range': (0.05, 0.10), 'source': 'Pickard 2007'},
    'EQ-5D-3L': {'index': 0.074, 'range': (0.05, 0.10), 'source': 'Walters 2005'},
    'SF-36 PCS': {'score': 3.0, 'range': (2.0, 5.0), 'source': 'Wyrwich 2005'},
    'SF-36 MCS': {'score': 3.0, 'range': (2.0, 5.0), 'source': 'Wyrwich 2005'},
    'SF-6D': {'index': 0.041, 'range': (0.03, 0.05), 'source': 'Walters 2005'},
    'VAS pain (0-100)': {'mm': 15, 'range': (10, 20), 'source': 'Tubach 2005'},
    'VAS pain (0-10)': {'points': 1.5, 'range': (1.0, 2.0), 'source': 'Farrar 2001'},
    'NRS pain (0-10)': {'points': 1.5, 'range': (1.0, 2.0), 'source': 'Farrar 2001'},
    'HADS Anxiety': {'points': 1.5, 'range': (1.0, 2.0), 'source': 'Puhan 2008'},
    'HADS Depression': {'points': 1.5, 'range': (1.0, 2.0), 'source': 'Puhan 2008'},
}

def distribution_based_mid(sd, method='half_sd'):
    """Calculate distribution-based MID."""
    if method == 'half_sd':
        return 0.5 * sd, f"0.5 × SD = 0.5 × {sd} = {0.5 * sd:.3f}"
    elif method == 'sem':
        # SEM ≈ SD * sqrt(1 - reliability). Assumes reliability = 0.8
        reliability = 0.8
        sem = sd * math.sqrt(1 - reliability)
        return sem, f"SEM = SD × √(1 - r) = {sd} × √(0.2) = {sem:.3f}"
    elif method == 'third_sd':
        return 0.33 * sd, f"0.33 × SD = 0.33 × {sd} = {0.33 * sd:.3f}"
    else:
        raise ValueError(f"Unknown method: {method}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='MID calculator for patient-reported outcomes')
    parser.add_argument('--instrument', required=True, help='PRO instrument name')
    parser.add_argument('--method', default='published',
                        choices=['published', 'half_sd', 'sem', 'third_sd', 'anchor'],
                        help='MID estimation method')
    parser.add_argument('--sd', type=float, help='Standard deviation (for distribution-based methods)')
    parser.add_argument('--output', help='Output JSON file')
    args = parser.parse_args()

    result = {'instrument': args.instrument, 'method': args.method}

    if args.method == 'published':
        if args.instrument in PUBLISHED_MIDS:
            mid_info = PUBLISHED_MIDS[args.instrument]
            key = list(mid_info.keys())[0]
            mid = mid_info[key]
            result['mid'] = mid
            result['range'] = mid_info['range']
            result['source'] = mid_info['source']
            print(f"Instrument: {args.instrument}")
            print(f"Published MID: {mid} (range: {mid_info['range'][0]} to {mid_info['range'][1]})")
            print(f"Source: {mid_info['source']}")
        else:
            print(f"No published MID found for '{args.instrument}'. Available instruments:")
            for name in sorted(PUBLISHED_MIDS.keys()):
                print(f"  - {name}")
            print("Try a distribution-based method instead (--method half_sd).")
            exit(1)

    elif args.method in ('half_sd', 'sem', 'third_sd'):
        if args.sd is None:
            print("--sd is required for distribution-based methods.")
            exit(1)
        mid, formula = distribution_based_mid(args.sd, args.method)
        result['mid'] = mid
        result['sd'] = args.sd
        result['formula'] = formula
        print(f"Instrument: {args.instrument}")
        print(f"Method: {args.method}")
        print(f"SD: {args.sd}")
        print(f"MID: {mid:.3f}")
        print(f"Formula: {formula}")
        print()
        print("Interpretation:")
        if mid <= 0.2:
            print("  The MID is small relative to typical PRO values.")
        elif mid <= 0.5:
            print("  The MID is moderate.")
        else:
            print("  The MID is large. Ensure effects above this threshold are clinically relevant.")

    elif args.method == 'anchor':
        print("Anchor-based MID: Requires external anchor (e.g., patient global impression of change).")
        print("Collect data on: anchor question, target PRO change, anchor categories.")
        print()
        print("Example: 'Minimally improved' patients have mean PRO change of X → this is the MID.")
        result['engine'] = 'User-provided anchor data needed'

    if args.output:
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"Saved to: {args.output}")
