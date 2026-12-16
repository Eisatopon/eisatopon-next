#!/bin/bash
# usage: chkrun.sh <batch> ; waits for other check runs, then runs the checks
b=$1; S=/tmp/claude-0/s/031302909318/scratchpad
cd /home/user/eisatopon-next/blog-tools/batches/$b
while pgrep -f "chkst[12]\.log" >/dev/null || pgrep -x node >/dev/null; do sleep 30; done
(node $S/gapcheck.cjs urls.json $S/gap$b.json; node $S/blur.cjs urls.json $S/blur$b.json; node $S/rawtex.cjs urls.json
python3 -c "import json;u=json.load(open('urls.json'));[print(' '.join(u[i:i+12])) for i in range(0,len(u),12)]" | while read L; do node $S/mjx.cjs $L; done) > $S/chk$b.log 2>&1
echo done $b
