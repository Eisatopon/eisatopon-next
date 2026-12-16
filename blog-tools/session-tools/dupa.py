import json,re,html,glob,sys,os
def txt(c):
    c=re.sub(r'<!--.*?-->|<script.*?</script>|<style.*?</style>','',c,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>',' ',c)).lower()
    t=t.replace('διασκεδαστικά μαθηματικά','').replace('www.eisatopon.blogspot.com','')
    return re.sub(r'\s+','',t)
def sh(t,n=12): return {t[i:i+n] for i in range(0,max(0,len(t)-n+1))}
def imgs(c): return {u.split('/')[-1] for u in re.findall(r'<img[^>]*src="([^"]+)"',c) if not u.startswith('data')}|set(re.findall(r'AVvXsE[\w-]{40}',c))
cur=sys.argv[1];P={}
for d in sorted(glob.glob('*')):
    if not os.path.exists(d+'/ids.txt'): continue
    ids=open(d+'/ids.txt').read().split()
    for k,p in enumerate(ids):
        try: j=json.load(open(f'{d}/{p}.json'))
        except: continue
        P[(d,k)]=(j['published'][:10],j['title'][:50],sh(txt(j['content'])),imgs(j['content']))
for (d,k),(dt,ti,a,ia) in P.items():
    if d!=cur: continue
    for (d2,k2),(dt2,ti2,b,ib) in P.items():
        if (d2,k2)==(d,k) or (d2==cur and k2<k): continue
        r=len(a&b)/max(1,min(len(a),len(b))) if len(a)>20 and len(b)>20 else 0
        com=set()
        if r>0.5 or com: print(f'{d}#{k} {dt} {ti} <-> {d2}#{k2} {dt2} {ti2} r={r:.2f} {list(com)[:2]}')
