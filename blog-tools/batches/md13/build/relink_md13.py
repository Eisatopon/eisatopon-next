import json,re,html
S='/tmp/claude-0/s/436192197584/scratchpad/'
R={};D={}
for f in ('md13_rep_AB.md','md13_rep_CD.md'):
    s=open(S+f).read()+'\n## END\n'
    for m in re.finditer(r'^## RELINK (\d+)[^\n]*\n(.*?)(?=^## )',s,re.S|re.M):
        R[int(m.group(1))]=re.findall(r'^\s*-?\s*`?(https?://\S+?)`?\s*->\s*`?(https?://\S+?)`?\s*$',m.group(2),re.M)
    for m in re.finditer(r'^## DEADLINKS (\d+)[^\n]*\n(.*?)(?=^## )',s,re.S|re.M):
        if int(m.group(1)) in (11,23,41,45): D[int(m.group(1))]=re.findall(r'https?://[^\s`)]+',m.group(2))
ids=open('ids.txt').read().split();N=json.load(open('new-content.json'))
for k,L in R.items():
    p=ids[k]
    if p not in N: continue
    c=N[p]['content'];n=0
    for o,nw in L:
        for oo in {o,o.replace('&','&amp;')}:
            q='href="'+oo+'"'
            if q in c: c=c.replace(q,'href="'+nw+'"');n+=1
    print('relink',k,n,'/',len(L))
    N[p]['content']=c
for k,L in D.items():
    p=ids[k]
    if p not in N: continue
    c=N[p]['content'];n=0
    for u in L:
        for uu in {u,u.replace('&','&amp;')}:
            c,m=re.subn(r'<a\b[^>]*href="'+re.escape(uu)+r'"[^>]*>(.*?)</a>',r'\1',c,flags=re.S);n+=m
    print('unlink',k,n,'/',len(L))
    N[p]['content']=c
json.dump(N,open('new-content.json','w'),ensure_ascii=False,indent=1)
