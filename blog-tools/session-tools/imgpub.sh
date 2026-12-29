# imgpub.sh K…: δημοσίευση διορθώσεων εικόνων (audit/imgfix), ενημέρωση συνδέσμων AI, έλεγχος σελίδων, commit
cd /home/user/eisatopon-next/blog-tools; export PYTHONPATH=.; S=/tmp/claude-0/s/436192197584/scratchpad; A=$S/audit/imgfix
exec 9>$S/q/pub.lock; flock 9
for K in "$@"; do
 mkdir -p $A/fix_$K; cut -d'|' -f1 $A/dec$K.txt | sort -u | while read i; do [ -f $A/fix/$i.json ] && cp $A/fix/$i.json $A/fix_$K/; done
 python3 session-tools/edits_build.py img$K $A/fix_$K | cut -c1-240 && python3 session-tools/content_apply.py img$K 90
 python3 - $K <<'P'
import json,gzip,sys,bl
D=f'batches/img{sys.argv[1]}/';ids=list(json.load(gzip.open(D+'new.json.gz')))
from concurrent.futures import ThreadPoolExecutor as T
json.dump(list(T(8).map(lambda i:bl.get(i)['url'],ids)),open(D+'urls.json','w'));open(D+'ids.txt','w').write('\n'.join(ids)+'\n')
P
 rm -f $S/q/ig_*; split -n l/6 batches/img$K/ids.txt $S/q/ig_
 for f in $S/q/ig_a?; do python3 -W ignore session-tools/airegen.py --go $(cat $f) > $f.out 2>&1 & done; wait; echo AI $(cat $S/q/ig_a?.out | grep -c '^   OK') $(cat $S/q/ig_a?.out | grep -c Traceback)
 cp $A/dec$K.txt batches/img$K/; timeout 170 node session-tools/quick.js batches/img$K/urls.json | cut -c1-250
done
git add -A ..; git commit -qm "Images: groups $*

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_016yABAeVC7rMmNGbhoaupju"; git push -q origin claude/charming-fermi-71ki57 2>&1 | grep -v remote; git status -sb | head -2
