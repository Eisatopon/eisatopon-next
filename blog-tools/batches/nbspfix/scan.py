"""Διορθώσεις διάταξης PDF/βίντεο (παράπονα χρήστη 11 Δεκ): (1) κενά &nbsp;/<br> πριν από το iframe, (2) class="separator" γύρω από το iframe (το θέμα το βάζει πλάι-πλάι με το κουμπί)."""
import sys,json,re,glob,os
sys.path.insert(0,'../..');import bl
R=re.compile(r'(<div[^>]*>)(?:\s|&nbsp;|<br\s*/?>)+(<div style="(?:text-align:center;margin:18px 0 0;|margin:18px auto;max-width:760px;)"><iframe)')
SEP=re.compile(r'<div class="separator" style="([^"]*)">(\s*<div style="(?:text-align:center;margin:18px 0 0;|margin:18px auto;max-width:760px;)"><iframe)')
ids=[]
for f in sorted(glob.glob('../c[0-9]*/ids.txt'),key=lambda x:int(re.search(r'c(\d+)',x).group(1))):
    ids+=[(f.split('/')[1],p) for p in open(f).read().split()]
bk=json.load(open('backup.json')) if os.path.exists('backup.json') else {}
log=json.load(open('log.json')) if os.path.exists('log.json') else {}
for d,p in ids:
    if p in log: continue
    try: j=bl.get(p)
    except RuntimeError as e:
        log[p]='gone';continue
    if j.get('status')!='LIVE': log[p]='notlive';continue
    c=j['content'];c2=R.sub(r'\1\2',c)
    c2=SEP.sub(r'<div style="\1">\2',c2)
    if c2==c: log[p]='ok';continue
    bk.setdefault(p,{'title':j['title'],'content':c});json.dump(bk,open('backup.json','w'),ensure_ascii=False)
    r=bl.patch(p,{'content':c2});log[p]={'batch':d,'url':r['url'],'n':len(R.findall(c))+len(SEP.findall(c))}
    json.dump(log,open('log.json','w'),ensure_ascii=False,indent=0)
json.dump(log,open('log.json','w'),ensure_ascii=False,indent=0)
print([ (v['batch'],v['url']) for v in log.values() if isinstance(v,dict)])
