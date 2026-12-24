#!/bin/bash
# usage: chkrun.sh <batch> ; phases run side by side, MathJax split in 3 lanes
b=$1; S=/tmp/claude-0/s/436192197584/scratchpad
cd /home/user/eisatopon-next/blog-tools/batches/$b
while pgrep -x node >/dev/null; do sleep 10; done
L=$S/chk$b
node $S/gapcheck.cjs urls.json $S/gap$b.json > $L.1 2>&1 &
node $S/blur.cjs urls.json $S/blur$b.json > $L.2 2>&1 &
node $S/rawtex.cjs urls.json > $L.3 2>&1 &
wait
for i in 0 1 2; do python3 -c "import json;u=json.load(open('urls.json'))[$i::3];[print(' '.join(u[j:j+6])) for j in range(0,len(u),6)]" | while read U; do node $S/mjx.cjs $U; done > $L.m$i 2>&1 & done
wait
cat $L.1 $L.2 $L.3 $L.m0 $L.m1 $L.m2 > $L.log
echo done $b
