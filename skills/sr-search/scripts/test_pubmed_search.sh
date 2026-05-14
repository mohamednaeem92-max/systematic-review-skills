#!/bin/bash
# Test PubMed search string and return hit count
# Usage: bash scripts/test_pubmed_search.sh "search query string"
QUERY="$1"
if [ -z "$QUERY" ]; then
    echo "Usage: $0 \"PubMed search query\""
    exit 1
fi

ENCODED=$(python3 -c "import urllib.parse; print(urllib.parse.quote('''$QUERY'''))")
RESULT=$(curl -s "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=$ENCODED&retmax=0&retmode=json")

COUNT=$(echo "$RESULT" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['esearchresult']['count'])")
echo "PubMed hit count: $COUNT"

if [ "$COUNT" -lt 20 ]; then
    echo "Warning: Very few results. Terms may be too narrow."
elif [ "$COUNT" -gt 10000 ]; then
    echo "Warning: Very large result set. Consider narrowing the search."
fi
