import re,html,json,bl,sys
from urllib.parse import unquote
from concurrent.futures import ThreadPoolExecutor as T
src=open('session-tools/airegen.py').read()
ix=json.load(open(sys.argv[1]));ids=list(ix.values()) if isinstance(ix,dict) else ix
def body(c):
    b=re.split(r'💡',c)[0].split('Ρώτα το AI')[0]
    b=re.sub(r'<(script|style).*?</\1>|<!--.*?-->','',b,flags=re.S);b=re.sub(r'<div[^>]*eis-meta[^>]*>.*?</div>','',b,flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>',' ',b))
nz=lambda s:re.sub(r'[\s\W_]+','',re.sub(r'\[Σχήμα:[^\]]*\]','',s))
R=[];E=[]
def f(i):
    try:p=bl.get(i)
    except Exception as e:
        if '404' not in str(e):E.append(i)
        return
    if p.get('status')!='LIVE':return
    c=p['content'];L=re.findall(r'href="(https://(?:chatgpt|chat\.openai|claude)[^"]+)"',c)
    if not L:return
    o=unquote(L[0].split('q=',1)[1])
    try:o=o[o.index('\n\n')+2:o.rindex('\n\nΔώσε μου')]
    except ValueError:R.append((i,'μορφή'));return
    a,b=nz(o),nz(body(c))
    if a not in b:R.append((i,'διαφορά'))
list(T(12).map(f,ids));json.dump(R,open('/tmp/claude-0/s/436192197584/scratchpad/q/aisweep2.json','w'));print(len(ids),'διαφορές',len(R),'σφάλματα',len(E))
