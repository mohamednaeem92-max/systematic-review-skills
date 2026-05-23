#!/usr/bin/env python3
"""Compare two independent extraction CSV files and flag discrepancies."""
import csv, argparse, sys

def load_extraction(filepath):
    data = {}
    with open(filepath) as f:
        reader = csv.DictReader(f)
        for row in reader:
            study = row.get('Study ID', row.get('study', ''))
            if study:
                data[study] = row
    return data, reader.fieldnames

def is_numeric(val):
    try:
        float(val)
        return True
    except (ValueError, TypeError):
        return False

def compare_extractions(primary, check, numeric_threshold=5.0):
    discrepancies = []
    for study, p_row in primary.items():
        if study not in check:
            discrepancies.append(f"MISSING: Study '{study}' not found in checking extraction")
            continue
        c_row = check[study]
        for key in p_row:
            if key not in c_row:
                discrepancies.append(f"   [{study}] Field '{key}' missing in checking extraction")
                continue
            p_val = p_row[key].strip() if p_row[key] else ''
            c_val = c_row[key].strip() if c_row[key] else ''
            if p_val == '' and c_val == '':
                continue
            if p_val == '' or c_val == '':
                discrepancies.append(f"   [{study}] Field '{key}': one entry missing (primary='{p_val}' vs check='{c_val}')")
                continue
            if is_numeric(p_val) and is_numeric(c_val):
                p_num = float(p_val)
                c_num = float(c_val)
                if abs(p_num) > 0 or abs(c_num) > 0:
                    denom = max(abs(p_num), abs(c_num), 1)
                    pct_diff = abs(p_num - c_num) / denom * 100
                    if pct_diff > numeric_threshold:
                        discrepancies.append(f"   [{study}] Field '{key}': numeric difference {pct_diff:.1f}% (primary={p_val}, check={c_val})")
            elif p_val.lower() != c_val.lower():
                discrepancies.append(f"   [{study}] Field '{key}': categorical mismatch (primary='{p_val}', check='{c_val}')")
    for study in check:
        if study not in primary:
            discrepancies.append(f"EXTRA: Study '{study}' found in checking extraction but not in primary")
    return discrepancies

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Compare two independent extraction CSV files')
    parser.add_argument('--primary', required=True, help='Primary extraction CSV')
    parser.add_argument('--check', required=True, help='Checking extraction CSV')
    parser.add_argument('--threshold', type=float, default=5.0, help='Numeric difference threshold %% (default: 5.0)')
    args = parser.parse_args()

    primary, p_fields = load_extraction(args.primary)
    check, c_fields = load_extraction(args.check)

    print(f"Primary extraction: {len(primary)} studies, fields: {len(p_fields)}")
    print(f"Checking extraction: {len(check)} studies, fields: {len(c_fields)}")
    print()

    discrepancies = compare_extractions(primary, check, args.threshold)
    if discrepancies:
        print(f"Found {len(discrepancies)} discrepancies:\n")
        for d in discrepancies:
            print(d)
    else:
        print("No discrepancies found — extractions match within threshold.")
