import json,re,html,os,base64,io,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor as E
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/436192197584/scratchpad/tt/';P=json.load(open(D+'posts.json'));R=json.load(open(D+'rows.json'))
def dl(k):
    if os.path.exists(D+f'img/{k}.jpg'): return 1
    m=re.findall(r'<img[^>]*?src="([^"]+)"',P[k]['content'])
    if not m: return 0
    u=m[0]
    try:
        if u.startswith('data:'): b=base64.b64decode(u.split(',',1)[1])
        else: b=urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(html.unescape(u),safe=':/?&=%+,;@~-_.!*()'),headers={'User-Agent':'eisatopon-image-research/1.0'}),timeout=20).read()
        i=Image.open(io.BytesIO(b)).convert('RGB');i.thumbnail((700,700));i.save(D+f'img/{k}.jpg',quality=80);return 1
    except Exception as e: return str(e)[:50]
py=[k for k in range(len(R)) if 'Πυθαγόρειο' in R[k][1][:25]]
print('pyth',len(py),[x for x in E(16).map(dl,py) if x!=1])
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
N=10;n=len(R);import math
rest=[k for k in range(n) if k not in set(py)]
packs=[py[:99],py[99:]]+[rest[i::9] and rest[math.floor(i*len(rest)/9):math.floor((i+1)*len(rest)/9)] for i in range(9)]
os.makedirs(D+'sheets',exist_ok=True)
for a,pk in enumerate(packs):
    im=[k for k in pk if os.path.exists(D+f'img/{k}.jpg') and (R[k][5] or a<2)]
    M={}
    for s in range(0,len(im),6):
        W=Image.new('RGB',(1560,1020),'white');d=ImageDraw.Draw(W);fn=f'sheets/p{a}_{s//6:02d}.jpg'
        for j,k in enumerate(im[s:s+6]):
            i=Image.open(D+f'img/{k}.jpg');i.thumbnail((505,465));x,y=(j%3)*520,(j//3)*510;W.paste(i,(x+6,y+36));d.text((x+8,y+6),f'#{k}',fill='red',font=F);d.rectangle((x,y,x+519,y+509),outline='gray');M[k]=fn
        W.save(D+fn,quality=85)
    with open(D+f'pack{a}.txt','w') as f:
        for k in pk:
            _,t,o,de,x,low,ni,lb,yr=R[k]
            f.write(f"#{k} [{yr}] ΤΩΡΑ: {t}\n"+(f"  ΑΡΧΙΚΟΣ: {o}\n" if o and o.strip()!=t.strip() else '')+f"  ΠΕΡ: {de}\n  ΚΕΙΜ: {x}\n"+(f"  ΕΙΚΟΝΑ: {M[k]}\n" if k in M else ''))
    print(a,len(pk),len(im),os.path.getsize(D+f'pack{a}.txt'))
