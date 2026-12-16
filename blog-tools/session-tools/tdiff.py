import json,re,html,difflib
ids=open('ids.txt').read().split();N=json.load(open('new-content.json'))
def t(c):
    c=re.sub(r'<!--.*?-->|<script.*?</script>|<style.*?</style>|<div class="eis-meta".*?</div>','',c,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>','\n',c));return [l.strip() for l in t.split('\n') if l.strip()]
for k,p in enumerate(ids):
    if p not in N: continue
    a=t(json.load(open(p+'.json'))['content']);b=t(N[p]['content'])
    d=[l for l in difflib.unified_diff(a,b,n=0,lineterm='') if l[:1] in '+-' and l[:3] not in ('+++','---')]
    d=[l for l in d if 'Διασκεδαστικά' not in l and 'eisatopon.blogspot' not in l and l[1:].strip() not in ('Μαθηματ','ικά','Διασκεδαστικά Μαθηματ')]
    if d: print('==',k); [print('  ',l[:230]) for l in d[:12]]
    if re.search(r'\\mathrm\{(?:συν|ημ|εφ|σφ)\}\\,[α-ωά-ώ]',N[p]['content']): print('DAMAGE?',k)
