"""md22: remaining 26 posts of the label; edits applied to the raw content, light finishing only."""
import json,re,html,sys,base64
sys.path.insert(0,'../..');import light
S='/tmp/claude-0/s/436192197584/scratchpad/'
o=open('ids.txt').read().split();C={k:json.load(open(p+'.json')) for k,p in enumerate(o)}
E={};D={};T={}
for g in 'ABCDE':
    s=open(S+f'md22_rep_{g}.md').read()+'\n## END\n'
    for m in re.finditer(r'^OLD:\n```\n(.*?)\n```\nNEW:\n```\n(.*?)\n?```\n(?=Evidence)',s,re.S|re.M):
        h=re.findall(r'^## (\d+)\b',s[:m.start()],re.M)[-1];E.setdefault(int(h),[]).append((m.group(1),m.group(2)))
    d=re.search(r'^## DESC\n(.*?)(?=^## )',s,re.S|re.M).group(1)
    for k,t in re.findall(r'^- (\d+): (.+)$',d,re.M): D[int(k)]=t.strip()
    for k,t in re.findall(r'^## TITLE (\d+): (.+)$',s,re.M): T[int(k)]=t.strip()
print({k:len(v) for k,v in E.items()},sum(map(len,E.values())),'desc',len(D),'titles',len(T))
EM='<div style="text-align:center;margin:10px 0;overflow-x:auto;">Να βρεθούν όλα τα ζεύγη των πρώτων αριθμών \\((p,q)\\) για τα οποία ισχύει: \\[p^3-127=q^6-121q^3\\]</div>\n<div style="text-align:right;">Πηγή: <a href="https://www.molympiad.net/2022/01/mym-2022.html">Mathematics and Youth, τεύχος 540</a></div>\n'
N={}
for k,p in enumerate(o):
    c=C[k]['content'];t=T.get(k,C[k]['title'].strip());sp=[]
    for a,b in E.get(k,[]):
        assert c.count(a)==1,(k,c.count(a),a[:80]);i=c.index(a);sp.append((i,i+len(a),b))
    sp.sort()
    for x,y in zip(sp,sp[1:]): assert x[1]<=y[0],(k,'overlap')
    for i,j,b in reversed(sp): c=c[:i]+b+c[j:]
    if k in (5,8): 
        u='data:image/jpeg;base64,'+base64.b64encode(open(S+f'fix{k}.jpg','rb').read()).decode()
        c,n=re.subn(r'(<img[^>]*src=")https://blogger[^"]+"',lambda m:m.group(1)+u+'"',c,count=1);assert n==1
    if k==13:
        i=re.search(r'<img[^>]*>(?:\s*</a>)?(?:\s*</div>)?',c).end();c=c[:i]+'\n'+EM+c[i:]
    desc=D[k];assert 60<=len(desc)<=180,(k,len(desc))
    assert len(t)<=100 and not re.match(r'^\W*[a-zA-Z]\b',t),(k,t)
    au=light.audit(c)
    if au['weakalt']: c=light.set_alts(c,{i:desc[:150] for i in au['weakalt']})
    m=re.search(r'<img\b[^>]*>',c)
    if m and 'fetchpriority' not in m.group(0):
        x=re.sub(r'\s+loading="[^"]*"','',m.group(0));c=c[:m.start()]+x.replace('<img','<img loading="eager" fetchpriority="high"',1)+c[m.end():]
    c=c.rstrip()+f'\n<div class="eis-meta" data-desc="{html.escape(desc,quote=True)}" style="display:none"></div>'
    N[p]={'content':c,'title':t}
    li=len(re.findall('<li[ >]',c));cl=set(re.findall(r'(\d{3})</?[^>]*>? ?μαθηματικών προβλημάτων|(\d{3}) (?:μαθηματικ|Μαθηματικ)[^ ]* ?(?:προβλ|Προβλ)',c+t))
    bad=re.findall(r'(?i)[^.<>]{0,40}(?:source-note|editorial note|transcription|in the source|the source|original statement)[^.<>]{0,40}',c)
    q=re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',c,re.S);lt=[x for x in (''.join(a) for a in q) if re.search(r'<',x)]
    print(k,'li',li,'counts',cl,'| title',t[:75],'| residue',bad[:3],'lt',len(lt),'div',c.count('<div')-c.count('</div>'),'art',c.count('<article')-c.count('</article>'))
json.dump(N,open('new-content.json','w'),ensure_ascii=False,indent=1)
