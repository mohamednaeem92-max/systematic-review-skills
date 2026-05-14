#!/bin/bash
# Run a date-limited PubMed search update
# Usage: bash scripts/search_update.sh "original search string" "2023-01-01"
QUERY_ORIG="$1"
SINCE_DATE="$2"

if [ -z "$QUERY_ORIG" ] || [ -z "$SINCE_DATE" ]; then
    echo "Usage: $0 \"original PubMed query\" \"YYYY-MM-DD\""
    echo "Example: $0 '((\"Myocardial Infarction\"[MeSH] AND \"Aspirin\"[MeSH]))' '2023-01-01'"
    exit 1
fi

FULL_QUERY="($QUERY_ORIG) AND (\"$SINCE_DATE\"[Date - Publication] : \"3000\"[Date - Publication])"
ENCODED=$(python3 -c "import urllib.parse; print(urllib.parse.quote('''$FULL_QUERY'''))")
RESULT=$(curl -s "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=$ENCODED&retmax=0&retmode=json")
COUNT=$(echo "$RESULT" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['esearchresult']['count'])")

echo "Search update: $COUNT new records since $SINCE_DATE"
