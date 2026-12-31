import json,os,sys,subprocess,threading,time,re
from urllib.parse import urlsplit,quote
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; kind=sys.argv[1]
U=json.load(open(f'{S}/scan/{kind}.json')); out=f'{S}/scan/{kind}_res.jsonl'
seen=set()
if os.path.exists(out): seen={json.loads(l)['u'] for l in open(out)}
sem={}; L=threading.Lock(); f=open(out,'a')
def go(u):
    try: h=urlsplit(u).netloc
    except Exception: h='?'
    with L: s=sem.setdefault(h,threading.Semaphore(8 if 'googleusercontent' in h else 2))
    with s:
        q=quote(u,safe="%/:=&?~#+!$,;'@()*[]")
        r=subprocess.run(['curl','-sL','--max-time','20','--max-filesize','30000000','-r','0-60000','-A','eisatopon-image-research/1.0','-o','-','-w','\n@@%{http_code} %{content_type} %{url_effective}','--',q],capture_output=True)
        b,_,m=r.stdout.rpartition(b'\n@@'); m=m.decode('utf8','replace')
        if 'googleusercontent' not in h: time.sleep(.3)
    t=re.search(rb'<title[^>]*>(.*?)</title>',b,re.S|re.I)
    import hashlib
    d={'u':u,'m':m[:300],'rc':r.returncode,'n':len(b),'h':hashlib.md5(b).hexdigest() if kind=='imgs' else '','t':(t.group(1).decode('utf8','replace').strip()[:120] if t else ''),'mg':b[:8].hex()}
    with L: f.write(json.dumps(d,ensure_ascii=False)+'\n'); f.flush()
T=[u for u in U if u not in seen and u.startswith('http')]
import random; random.seed(1); random.shuffle(T)
with ThreadPoolExecutor(40) as e: list(e.map(go,T))
print(kind,'done',len(T))
