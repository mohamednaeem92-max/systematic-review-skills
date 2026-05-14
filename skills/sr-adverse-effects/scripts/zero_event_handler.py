#!/usr/bin/env python3
"""Test sensitivity of rare-events MA to continuity correction choice."""
import csv, argparse, math, sys

def peto_or(a, b, c, d):
    """Compute Peto OR for one study (a=events_I, b=n_I - events_I, c=events_C, d=n_C - events_C)."""
    n1 = a + b
    n2 = c + d
    total = n1 + n2
    if total == 0:
        return None, None
    # Expected events in intervention group
    e = (a + c) * n1 / total
    # Variance
    v = n1 * n2 * (a + c) * (b + d) / (total ** 2 * (total - 1)) if total > 1 else 1
    if v <= 0:
        return None, None
    o_minus_e = a - e
    log_or = o_minus_e / v
    se = math.sqrt(1 / v) if v > 0 else None
    return log_or, se

def mh_or_with_cc(a, b, c, d, cc=0.5):
    """Mantel-Haenszel OR with continuity correction."""
    a_adj = a + cc
    b_adj = b + cc
    c_adj = c + cc
    d_adj = d + cc
    num = a_adj * d_adj / (a_adj + b_adj + c_adj + d_adj)
    den = b_adj * c_adj / (a_adj + b_adj + c_adj + d_adj)
    if den == 0:
        return None, None
    log_or = math.log(num / den)
    # Variance approximation
    total = a_adj + b_adj + c_adj + d_adj
    se = math.sqrt(1/(a_adj+0.5) + 1/(b_adj+0.5) + 1/(c_adj+0.5) + 1/(d_adj+0.5)) if total > 0 else None
    return log_or, se

def load_data(filepath):
    studies = []
    with open(filepath) as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                studies.append({
                    'study': row.get('study', 'Unknown'),
                    'event_t': int(row.get('event_t', 0)),
                    'n_t': int(row.get('n_t', 0)),
                    'event_c': int(row.get('event_c', 0)),
                    'n_c': int(row.get('n_c', 0)),
                })
            except (ValueError, TypeError):
                pass
    return studies

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Test sensitivity of rare-events MA to continuity correction')
    parser.add_argument('--data', required=True, help='CSV with columns: study, event_t, n_t, event_c, n_c')
    parser.add_argument('--methods', default='0.5,0.01', help='Comma-separated CC values to test (default: 0.5,0.01)')
    args = parser.parse_args()

    studies = load_data(args.data)
    if not studies:
        print("No valid study data found.")
        sys.exit(1)

    cc_values = [float(x) for x in args.methods.split(',')]

    print(f"Studies loaded: {len(studies)}")
    print(f"Continuity corrections to test: {cc_values}\n")

    for cc in cc_values:
        log_ors = []
        ses = []
        for s in studies:
            if cc == 0:
                log_or, se = peto_or(s['event_t'], s['n_t'] - s['event_t'],
                                     s['event_c'], s['n_c'] - s['event_c'])
            else:
                log_or, se = mh_or_with_cc(s['event_t'], s['n_t'] - s['event_t'],
                                           s['event_c'], s['n_c'] - s['event_c'], cc=cc)
            if log_or is not None and se is not None:
                log_ors.append(log_or)
                ses.append(se)

        if not log_ors:
            print(f"  CC={cc}: No estimable studies")
            continue

        # Pool using inverse variance
        weights = [1/(se**2) for se in ses]
        total_w = sum(weights)
        if total_w > 0:
            pooled_log = sum(w * lo for w, lo in zip(weights, log_ors)) / total_w
            pooled_se = math.sqrt(1 / total_w)
            pooled_or = math.exp(pooled_log)
            ci_low = math.exp(pooled_log - 1.96 * pooled_se)
            ci_high = math.exp(pooled_log + 1.96 * pooled_se)
            print(f"  CC={cc}: Pooled OR = {pooled_or:.3f} (95% CI: {ci_low:.3f} to {ci_high:.3f})")
        else:
            print(f"  CC={cc}: Could not pool")

    print()
    print("If results differ across corrections: Findings are sensitive to continuity correction choice.")
    print("If all methods agree: Results are robust to continuity correction choice.")
