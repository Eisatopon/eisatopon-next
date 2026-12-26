# rdpub.sh K: δημοσίευση πακέτου ανάγνωσης, έλεγχος σελίδων
K=$1;A=/tmp/claude-0/s/436192197584/scratchpad/audit
python3 session-tools/edits_build.py rd$K $A/rd/fix$K | cut -c1-240 && python3 session-tools/content_apply.py rd$K 70 && python3 session-tools/titles_apply.py rd$K 30
python3 - $K <<'P'
import json,gzip,sys,bl
K=sys.argv[1];D=f'batches/rd{K}/';U={p['id']:p['url'] for p in json.load(open('/tmp/claude-0/s/436192197584/scratchpad/audit/rev.json'))}
dr=json.load(open(D+'drafts.json'))
for i in dr:
    p=bl.get(i)
    if p['status']=='LIVE': json.dump(p,open(f'removed-posts/reverted-{i}.json','w'),ensure_ascii=False);print('DRAFT',i,p['title'][:70],bl.revert(i).get('status'))
json.dump([U[i] for i in json.load(gzip.open(D+'new.json.gz')) if i not in dr],open(D+'urls.json','w'))
P
cp $A/rd/checked$K.txt batches/rd$K/; timeout 110 node session-tools/quick.js batches/rd$K/urls.json | cut -c1-250
