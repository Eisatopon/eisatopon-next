# relgo.sh <νέο n> <παλιό> : feed, σχετικά, έλεγχοι, ανέβασμα μόνο αν όλα καθαρά, ζωντανός έλεγχος
n=$1;o=$2; sed "s/feed6/feed$n/;s/all6/all$n/" $S/q/feed6.py > $S/q/feed$n.py; python3 $S/q/feed$n.py 2>&1 | tail -1
bash session-tools/relstep.sh $n $o > $S/rs$n.txt 2>&1; tail -3 $S/rs$n.txt
Z=$(python3 - $n <<'P'
import json,os,re,sys
from urllib.parse import urlparse
S=os.environ['S'];n=sys.argv[1];live={urlparse(p['u']).path for p in json.load(open(f'{S}/q/all{n}.json'))};z=set()
for f in os.listdir(f'{S}/rel{n}/new'):z.update(re.findall(r'/\d{4}/\d\d/[^"/]+?\.html',open(f'{S}/rel{n}/new/{f}').read()))
print(len(z-live) if len(z)>30000 else 'ΛΙΓΕΣ')
P
); echo "μη ζωντανές $Z"
[ "$Z" = 0 ] && grep -q 'κακές 0' $S/rs$n.txt || { echo ΔΕΝ ΑΝΕΒΗΚΕ; exit 1; }
cd /home/user/eisatopon-data; cp $S/rel$n/new/* related2/; git add related2; git commit -qm "Related posts refresh after removals

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_016yABAeVC7rMmNGbhoaupju"; git push -q origin HEAD:main 2>&1 | grep -iE 'error|reject'; git log --oneline -1
sleep 120; cd /home/user/eisatopon-next; node blog-tools/session-tools/rellive.js /home/user/eisatopon-data/related2 24 > $S/rl$n.txt; echo "ζωντανά $(grep -c '"all":' $S/rl$n.txt) κακές $(grep -vc '"noimg":0' $S/rl$n.txt)"
