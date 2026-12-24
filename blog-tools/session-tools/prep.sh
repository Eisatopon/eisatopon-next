#!/bin/bash
# usage: prep.sh <batch> "<label>": fetch 50 posts, then images, duplicates and dead links side by side, commit backups
b=$1; S=/tmp/claude-0/s/436192197584/scratchpad; cd /home/user/eisatopon-next/blog-tools
POSTS=$S/posts2.json TL=300 timeout 200 python3 lprep.py "${2:-Αριθμοί}" batches/$b 50 > $S/lp$b.txt 2>&1; tail -2 $S/lp$b.txt | cut -c1-200
[ -s batches/$b/ids.txt ] || exit 1
(cd $S; python3 dumpnm.py $b >/dev/null 2>&1) & (cd batches; python3 $S/dupa.py $b > $S/dup$b.txt 2>&1) & python3 $S/deadcount.py $b > $S/dead$b.txt 2>&1 &
wait; cd batches/$b; python3 $S/txt.py $(seq 0 24) > $S/${b}_txt_AB.txt; python3 $S/txt.py $(seq 25 49) > $S/${b}_txt_CD.txt
wc -l ids.txt; cut -c1-300 $S/dead$b.txt; echo ==DUP
awk 'NF&&n[$1]++<4' $S/dup$b.txt | cut -c1-210
python3 -c "
import json,re,html
for k,p in enumerate(open('ids.txt').read().split()):
  j=json.load(open(p+'.json'));c=j['content'];print(k,j['published'][:10],j['title'][:100],len(re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',c)))),sorted(set(u[:80] for u in re.findall('href=\"(http[^\"]+)',c) if 'bp.blog' not in u and 'googleuser' not in u))[:3])"
cd /home/user/eisatopon-next; git add -A blog-tools; git commit -qm "$b: fetched batch before review

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_016yABAeVC7rMmNGbhoaupju"; git push -q origin claude/charming-fermi-71ki57 2>&1 | grep -vi moved
