# pages.sh <b…> : quick/mob/flex παράλληλα ανά παρτίδα
for b in "$@"; do ( for t in quick mob flex; do echo "== $b $t"; timeout 150 node session-tools/$t.js batches/$b/urls.json 2>&1 | grep -viE ' ok$' | tail -7 | cut -c1-260; done > $S/pg_$b.txt ) & done; wait; for b in "$@"; do cat $S/pg_$b.txt; done
