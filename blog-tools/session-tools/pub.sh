#!/bin/bash
# usage: pub.sh <batch> <purge-tag>: publish, delete with backup, commit; needs _cfg_<batch>.py
b=$1; tag=$2; S=/tmp/claude-0/s/436192197584/scratchpad; cd /home/user/eisatopon-next/blog-tools
python3 - $b <<'P'
import sys
b=sys.argv[1];S='/tmp/claude-0/s/436192197584/scratchpad/';ns={}
src=open(S+f'_cfg_{b}.py').read();exec(src,{'S':S},ns)
open(f'batches/{b}/pending_dels.py','w').write(f"SKIP={ns['SKIP']!r}\nDRAFT={ns['DRAFT']!r}\nDELS=dict(SKIP)\nEXTDEL={ns.get('EXTDEL',{})!r}\n")
P
sed "s/md22/$b/g" batches/md22/publish_pending.py > batches/$b/publish_pending.py
mkdir -p batches/$b/build; cp $S/_cfg_$b.py $S/${b}_rep_*.md $S/${b}_brief.md $S/fix_${b}_*.jpg batches/$b/build/ 2>/dev/null; cp $S/buildlight.py $S/pub.sh session-tools/
timeout 280 python3 batches/$b/publish_pending.py > $S/pub$b.txt 2>&1; tail -3 $S/pub$b.txt | cut -c1-200
grep -q '^published' $S/pub$b.txt || exit 1
[ -s batches/$b/del.args ] && xargs -0 python3 review/purge/delposts.py $tag < batches/$b/del.args 2>&1 | cut -c1-140
cd ..; git add -A docs blog-tools; git commit -qm "$b: published, deletions with backup

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_016yABAeVC7rMmNGbhoaupju"; git push -q origin claude/charming-fermi-71ki57 2>&1 | grep -vi moved
