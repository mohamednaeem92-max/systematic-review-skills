#!/usr/bin/env python3
"""ORBIT outcome classification system for missing result reasons (Kirkham 2018)."""
import argparse

ORBIT_CLASSIFICATIONS = {
    'A': ('Clear that outcome was measured and analyzed',
          'Yes — likely selective reporting'),
    'B': ('Clear that outcome was measured but not analyzed',
          'Yes — likely selective reporting'),
    'C': ('Unclear if outcome was measured',
          'Possibly selective — insufficient information'),
    'D': ('Clear that outcome was NOT measured',
          'No — not missing due to bias'),
    'E': ('Unable to classify (no information)',
          'Use best judgment'),
}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='ORBIT outcome classification for missing results')
    parser.add_argument('--study', required=True, help='Study identifier')
    parser.add_argument('--outcome', required=True, help='Outcome name')
    parser.add_argument('--code', required=True, choices=['A', 'B', 'C', 'D', 'E'],
                        help='ORBIT classification code')
    args = parser.parse_args()

    desc, impact = ORBIT_CLASSIFICATIONS[args.code]

    print(f"ORBIT Classification")
    print(f"  Study: {args.study}")
    print(f"  Outcome: {args.outcome}")
    print(f"  Code: {args.code}")
    print(f"  Description: {desc}")
    print(f"  Impact on ROB-ME: {impact}")
    print()
    if args.code in ('A', 'B'):
        print("  → This study should be flagged as a likely source of selective outcome reporting bias.")
    elif args.code == 'C':
        print("  → Best judgment needed. Consider contacting authors for clarification.")
    elif args.code == 'D':
        print("  → No bias concern — outcome was genuinely not measured.")
    else:
        print("  → Insufficient information. Seek trial registration or protocol.")
