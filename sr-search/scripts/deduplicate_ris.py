#!/bin/bash
# Deduplicate RIS files by DOI and title similarity
# Usage: ./scripts/deduplicate_ris.py input.ris output.ris
python3 -c "
import re, sys
from collections import defaultdict

def parse_ris(content):
    records = []
    current = {}
    for line in content.split('\n'):
        if line.startswith('TY  -'):
            current = {}
        elif line.startswith('TI  -'):
            current['title'] = line[6:].strip().lower().rstrip('.')
        elif line.startswith('PY  -'):
            current['year'] = line[6:].strip()
        elif line.startswith('DO  -'):
            current['doi'] = line[6:].strip().lower()
        elif line.startswith('AU  -'):
            a = current.setdefault('authors', [])
            a.append(line[6:].strip())
        elif line.startswith('ER  -'):
            if current:
                records.append(current)
    return records

def deduplicate(records):
    seen = set()
    unique = []
    for r in records:
        key = r.get('doi', '') or (r.get('title', '')[:50] + r.get('year', ''))
        if key and key not in seen:
            seen.add(key)
            unique.append(r)
    return unique

with open(sys.argv[1]) as f:
    records = parse_ris(f.read())
print(f'Total records: {len(records)}')
unique = deduplicate(records)
print(f'After deduplication: {len(unique)}')
print(f'Duplicates removed: {len(records) - len(unique)}')
" "$1" "$2"
