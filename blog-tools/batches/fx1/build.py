import json,re,sys,glob,html,os
S='/tmp/claude-0/s/436192197584/scratchpad/';F=S+'fx/'
B=json.load(open('batches/fx1/before.json'));PP=json.load(open(S+'tt/posts.json'));CUR=json.load(open('batches/tt2/new-titles.json'))
exec(open('batches/fx1/dels.py').read());exec(open('batches/fx1/own.py').read())
def content(k): return B[str(k)]['content'] if str(k) in B else PP[k]['content']
def pid(k): return PP[k]['id']
E={};D={};T={};DR={};X={};KP={}
for g in 'ABC':
    if not os.path.exists(F+f'rep{g}.txt'): print('missing',g);continue
    for b in re.split(r'^## ',open(F+f'rep{g}.txt').read(),flags=re.M)[1:]:
        k=int(b.split('\n',1)[0]);E.setdefault(k,[])
        for m in re.finditer(r'<<<<\n(.*?)\n====\n(.*?)\n?>>>>',b,re.S): E[k].append((m.group(1),m.group(2)))
        for a,d in(('DESC',D),('TITLE',T),('DRAFT',DR),('DELETE',X),('KEEP',KP)):
            m=re.search(rf'^{a} (.+)$',b,re.M)
            if m: d[k]=m.group(1).strip()
for k,v in OWN.items(): E.setdefault(k,[]).extend(v)
D.update(OD);T.update(OT)
for k in OKEEP: DR.pop(k,None);X.pop(k,None)
O={};bad=0
for k in sorted(set(E)|set(D)|set(T)|set(FOOT)):
    if k in DEL or k in DR or k in X: continue
    c0=c=content(k)
    for a,b in E.get(k,[]):
        aa=a
        if 'href="DATA"' in a: 
            r=re.compile(re.escape(a).replace('DATA','data:image[^"]+'));n=len(r.findall(c));c=r.sub(lambda m:b,c) if n==1 else c
        else: n=c.count(a);c=c.replace(a,b) if n==1 else c
        if n!=1: print('EDIT',k,n,repr(a[:90]));bad+=1
    if k in FOOT:
        i=c.find('Διασκεδαστικά Μαθηματ');i=c.rfind('<span',0,i);j=c.find('</div>',i);assert 0<i<j and 'blogspot' in c[i:j] and j-i<1800,k
        c=c[:i]+c[j:]
    if k==1732: c,n=re.subn(r'<img[^>]*bar\.gif"[^>]*>','',c);assert n==1
    if k in D:
        d=html.escape(html.unescape(D[k]),quote=True)
        if not 60<=len(html.unescape(d))<=180: print('DESC',k,len(d));bad+=1
        if 'eis-meta' in c: c,n=re.subn(r'(class="eis-meta" data-desc=")[^"]*',lambda m:m.group(1)+d,c);assert n==1,k
        else: c+=f'\n<div class="eis-meta" data-desc="{d}" style="display:none"></div>'
    if c.count('<div')!=c.count('</div') and c0.count('<div')-c0.count('</div')!=c.count('<div')-c.count('</div'): print('DIV',k,c0.count('<div')-c0.count('</div'),c.count('<div')-c.count('</div'))
    t=T.get(k);assert not t or len(t)<=95,(k,t)
    if c!=c0 or t: O[pid(k)]={'k':k,'content':c,'title':t or CUR[pid(k)]}
json.dump(O,open('batches/fx1/new.json','w'),ensure_ascii=False)
json.dump({'draft':{pid(k):(k,v) for k,v in DR.items() if k not in DEL},'del':{**{pid(k):(k,f'Διπλότυπο της {pid(v)}') for k,v in DEL.items()},**{pid(k):(k,v) for k,v in X.items() if k not in DEL}}},open('batches/fx1/plan.json','w'),ensure_ascii=False,indent=0)
print('update',len(O),'draft',{k:v[:60] for k,v in DR.items() if k not in DEL},'delete',len(DEL),'+',X,'keep',KP,'bad',bad)
