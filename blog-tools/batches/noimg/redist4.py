"""Ανακατανομή με 19 μεγάλες εικόνες (≥600 px) χρήστη."""
import sys,json,re,os
sys.path.insert(0,'../..');import bl,userimg
log=json.load(open('log.json'));done=json.load(open('redist4.json')) if os.path.exists('redist4.json') else {}
R=re.compile(r'<div style="text-align:center;margin:0 0 10px;"><img src="data:image/jpeg;base64,[^"]+" alt="[^"]*" style="display:block;margin:0 auto;width:\d+px;max-width:100%;height:auto;" width="\d+" height="\d+"/></div>\n')
i=0
for pid,v in log.items():
    if 'img' not in v: continue
    b,n=userimg.blk(i);i+=1
    if pid in done: continue
    c=bl.get(pid)['content'];m=R.search(c);assert m,pid
    bl.patch(pid,{'content':c[:m.start()]+b+c[m.end():]})
    done[pid]=n;json.dump(done,open('redist4.json','w'),indent=0)
from collections import Counter;print(len(done),Counter(done.values()))
