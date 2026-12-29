# vidimg.py <posts.json>: ζωντανά βίντεο (oembed) και εικόνες κάθε ανάρτησης → κατάσταση ανά θέση
import sys,json,re,urllib.request,urllib.parse,html
from concurrent.futures import ThreadPoolExecutor as T
N=json.load(open(sys.argv[1]));UA={'User-Agent':'eisatopon-image-research/1.0'}
def get(u,n=300,t=25):
    for k in range(2):
        try:
            r=urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(u,safe=":/?&=%#,+~;@!$'()*"),headers=UA),timeout=t);return r.status,r.headers.get('Content-Type',''),r.read(n)
        except urllib.error.HTTPError as e:return e.code,'',b''
        except Exception as e:x=str(e)[:40]
    return 0,x,b''
def chk(a):
    k,u=a;u=html.unescape(u)
    m=re.search(r'(?:youtube(?:-nocookie)?\.com/(?:watch\?(?:.*&)?v=|embed/|v/)|youtu\.be/)([\w-]{11})',u);v=re.search(r'vimeo\.com/(?:video/)?(\d+)',u)
    if m:s,_,b=get('https://www.youtube.com/oembed?format=json&url='+urllib.parse.quote('https://www.youtube.com/watch?v='+m[1]),9999);kind='yt '+m[1]
    elif v:s,_,b=get('https://vimeo.com/api/oembed.json?url=https://vimeo.com/'+v[1],9999);kind='vim '+v[1]
    elif re.search(r'\.(jpe?g|png|gif|webp|svg)|googleusercontent|gstatic',u,re.I):
        if 'googleusercontent' in u and '--all' not in sys.argv:return
        s,c,b=get(u);return k,'img',u[:110],s,c
    else:return
    t=''
    if s==200:
        try:j=json.loads(b);t=j.get('title','')+' / '+j.get('author_name','')
        except Exception:pass
    return k,kind,s,t
J=sorted({(k,u) for k,p in enumerate(N) for u in re.findall(r'(?:href|src)=["\']((?:https?:)?//[^"\']+)',p['content'])})
with T(12) as e:R=[r for r in e.map(chk,J) if r]
json.dump(R,open(sys.argv[2],'w'),ensure_ascii=False)
for r in R:print(*r,sep=' | ')
