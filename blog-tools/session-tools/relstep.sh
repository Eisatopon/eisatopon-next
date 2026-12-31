#!/bin/bash
# relstep.sh <n> <παλιό n>: από το q/all<n>.json (feed) → scratchpad/rel<n>/new, εσωτερικοί νεκροί σύνδεσμοι, έλεγχος διαγραμμένων
n=$1;o=$2;S=/tmp/claude-0/s/436192197584/scratchpad;cd /home/user/eisatopon-next/blog-tools
python3 - $n $o <<'P'
import json,sys,glob
n,o=sys.argv[1:];S='/tmp/claude-0/s/436192197584/scratchpad/q/';g=set()
for f in glob.glob('batches/misc/*_dels.json'):
    d=json.load(open(f));g|={x if isinstance(x,str) else x['id'] for x in (d.get('delete',[]) if isinstance(d,dict) else d)}
a=json.load(open(f'{S}all{n}.json'));b=[p for p in a if p['id'] not in g];q={p['id'] for p in json.load(open(f'{S}all{o}.json'))}
print('ζωντανές',len(a),'χωρίς διαγραμμένες',len(b),'νέες',[(p['id'],p['t']) for p in b if p['id'] not in q]);json.dump(b,open(f'{S}all{n}.json','w'),ensure_ascii=False)
P
sed "s/all6/all$n/" $S/deadint9.py > $S/deadint_$n.py; python3 $S/deadint_$n.py &
mkdir -p $S/rel$n; cp $S/rel$o/dims.json $S/rel$n/; cd session-tools; R="python3 relbuild.py $S/q/all$n.json /home/user/eisatopon-data/related2 $S/rel$n/new $S/rel$n/dims.json"
$R >/dev/null 2>&1; REL=rel$n python3 reldims.py 2>&1|tail -1; $R 2>&1|tail -1; wait
timeout 100 node reltest.js $S/rel$n/new 24 > $S/reltest$n.txt 2>&1; echo "δοκιμή $(wc -l <$S/reltest$n.txt) κακές $(grep -vc '"noimg":0' $S/reltest$n.txt)"
python3 - $n <<'P'
import json,sys,os,glob
from urllib.parse import urlparse
n=sys.argv[1];S='/tmp/claude-0/s/436192197584/scratchpad/';t=''.join(open(f'{S}rel{n}/new/{f}').read() for f in os.listdir(f'{S}rel{n}/new'));u=set()
live={urlparse(p['u']).path for p in json.load(open(f'{S}q/all{n}.json'))}
for f in glob.glob('../batches/misc/*_dels.json'):
    d=json.load(open(f));u|={urlparse(x['url']).path for x in (d.get('delete',[]) if isinstance(d,dict) else d) if isinstance(x,dict) and x.get('url')}
import re
z=set(re.findall(r'/\d{4}/\d\d/[^"/]+?\.html',t));print('διαγραμμένες στη λίστα',len((u-live)&z),'από',len(u),'· διευθύνσεις',len(z))
P
