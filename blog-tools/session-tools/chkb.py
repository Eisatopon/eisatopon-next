import json,re,sys
b=sys.argv[1]
N=json.load(open(f'batches/{b}/new-content.json'));o=open(f'batches/{b}/ids.txt').read().split()
ab=[k for k,i in enumerate(o) if i not in N];print('absent',ab)
for k,i in enumerate(o):
    if i not in N: continue
    r=N[i];c=r if isinstance(r,str) else r['content']
    t='' if isinstance(r,str) else r.get('title','')
    v=re.sub(r'data:image[^"]+','',c);m=re.search(r'eis-meta" data-desc="([^"]*)"',c);f=[]
    if v.count('<div')!=v.count('</div'):f.append(('div',v.count('<div'),v.count('</div')))
    if 'katex' in v:f.append(('katex',v[max(0,v.find('katex')-80):v.find('katex')+80]))
    if not m or not 60<=len(m[1])<200:f.append(('meta',m and len(m[1])))
    if len(t)>95 or re.match(r'[A-Za-z]\b',t):f.append(('title',t))
    if len(re.findall('eis-meta"',c))!=1:f.append('nmeta')
    if f:print(k,i,f)
