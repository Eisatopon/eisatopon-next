# gripub.sh K: δημοσίευση πακέτου Γρίφων
K=$1;A=/tmp/claude-0/s/436192197584/scratchpad/audit
python3 session-tools/edits_build.py gri$K $A/gri/fix$K | cut -c1-240 && python3 session-tools/content_apply.py gri$K 70 && python3 session-tools/titles_apply.py gri$K 30
python3 - $K <<'P'
import json,gzip,sys,bl
K=sys.argv[1];D=f'batches/gri{K}/';U={p['id']:p['url'] for p in json.load(open('/tmp/claude-0/s/436192197584/scratchpad/audit/rev.json'))}
dr=json.load(open(D+'drafts.json'))
for i in dr:
    p=bl.get(i)
    if p['status']=='LIVE': json.dump(p,open(f'removed-posts/reverted-{i}.json','w'),ensure_ascii=False);print('DRAFT',i,p['title'][:70],bl.revert(i).get('status'))
json.dump([U[i] for i in json.load(gzip.open(D+'new.json.gz')) if i not in dr],open(D+'urls.json','w'))
P
cp $A/gri/checked$K.txt batches/gri$K/; timeout 170 node session-tools/quick.js batches/gri$K/urls.json | cut -c1-250
