# golive.sh <b> : δημοσίευση (διαγραφές μένουν εκκρεμείς)
b=$1; cp $S/_cfg_$b.py batches/$b/pending_full.py; sed -i -E 's/^(SKIP|DRAFT|EXTDEL)=.*/\1={}/' $S/_cfg_$b.py
( exec 9>$S/q/pub.lock; flock 9; timeout 110 bash session-tools/pub.sh $b $(date +%F)$b 2>&1 | grep -E 'published|rror' | cut -c1-300 )
