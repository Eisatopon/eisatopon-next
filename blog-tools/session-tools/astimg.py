import json,re,os,html,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor as T
S='/tmp/claude-0/s/436192197584/scratchpad/';J=[]
for b in [int(x) for x in __import__('sys').argv[1:]]:
    d=S+f'ast{b}i';os.makedirs(d,exist_ok=True)
    for k,i in enumerate(open(f'batches/ast{b}/ids.txt').read().split()):
        c=json.load(open(f'batches/ast{b}/{i}.json'))['content']
        for n,u in enumerate(dict.fromkeys(re.findall(r'<img[^>]*\bsrc=["\']([^"\']+)',c))):
            if u.startswith('data:'):continue
            u=html.unescape(u);u='https:'+u if u.startswith('//') else u
            if 'googleusercontent' in u or 'bp.blogspot' in u:u=re.sub(r'/(?:s|w)\d+(?:-[a-z]+\d*)*/','/s1200/',u)
            J.append((f'{d}/{k:02d}_{n:02d}.jpg',u))
bad=[]
def g(j):
    f,u=j
    if os.path.exists(f):return
    try:
        r=urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(u,safe=":/?&=%#,+~;@!$'()*"),headers={'User-Agent':'eisatopon-image-research/1.0'}),timeout=20).read(20000000)
        if len(r)<100:raise Exception('tiny')
        open(f,'wb').write(r)
    except Exception as e:bad.append((f[-13:],str(e)[:40],u[:90]))
with T(24) as t:list(t.map(g,J))
print(len(J),'εικόνες, αποτυχίες',len(bad));json.dump(bad,open(S+'q/astimgbad.json','w'))
for x in bad[:25]:print(x)
