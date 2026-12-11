"""Αφαίρεση αριθμού από «Το ολοκλήρωμα της ημέρας N:» σε τίτλους και eis-meta περιγραφές (αίτημα χρήστη 2026-12-11)."""
import sys,json,re
sys.path.insert(0,'../..');import bl
R=re.compile(r'(ολοκλήρωμα της ημέρας)\s+\d+\s*:')
ids=set(json.load(open('fromBatches.json')))
try: ids|=set(json.load(open('found.json')))
except FileNotFoundError: pass
log={};bk={}
try: bk=json.load(open('backup.json'))
except FileNotFoundError: pass
try: log=json.load(open('log.json'))
except FileNotFoundError: pass
for pid in sorted(ids):
    if pid in log: continue
    try: j=bl.get(pid)
    except RuntimeError as e:
        if '404' in str(e): continue
        raise
    bk[pid]={'title':j['title'],'content':j['content']}
    if j.get('status')!='LIVE' or not R.search(j['title']): continue
    t=R.sub(r'\1:',j['title']);c=j['content']
    c2=re.sub(r'(data-desc="[^"]*?ολοκλήρωμα της ημέρας)\s+\d+\s*:',r'\1:',c)
    d={'title':t}
    if c2!=c: d['content']=c2
    r=bl.patch(pid,d)
    log[pid]={'old':j['title'],'new':r['title'],'desc':c2!=c}
    json.dump(log,open('log.json','w'),ensure_ascii=False,indent=1);json.dump(bk,open('backup.json','w'),ensure_ascii=False)
print(len(log))
