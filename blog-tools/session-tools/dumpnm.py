import json,re,html,sys,urllib.request,io,os
from PIL import Image,ImageDraw
N=sys.argv[1];B=f'/home/user/eisatopon-next/blog-tools/batches/{N}/';S='/tmp/claude-0/s/436192197584/'
ids=open(B+'ids.txt').read().split();out=open(S+f'{N}full.txt','w')
for k,p in enumerate(ids):
    j=json.load(open(B+p+'.json'));c=j['content'];c=re.sub(r'<!--.*?-->','',c,flags=re.S)
    links=re.findall(r'href="([^"]+)"',c)
    t=re.sub(r'<img\b[^>]*>','[IMG]',c);t=re.sub(r'<iframe\b[^>]*src="([^"]+)"[^>]*>','[IFR \\1]',t)
    t=re.sub(r'<(p|div|li|br|h\d|tr)[^>]*>','\n',t);t=html.unescape(re.sub(r'<[^>]+>','',t));t=re.sub(r'\n\s*\n+','\n',t).strip()
    print(f'==== #{k} {j["published"][:10]} {j["title"]} | {j["url"]} | art={"<article" in c}',file=out);print(t[:800],file=out);print('LINKS:',[l[:110] for l in links if 'blogger.googleusercontent' not in l and 'bp.blogspot' not in l][:5],file=out)
os.makedirs(S+N+'i',exist_ok=True);F=[]
for k,p in enumerate(ids):
    c=json.load(open(B+p+'.json'))['content']
    for j,u in enumerate(re.findall(r'<img\b[^>]*src="([^"]+)"',c)):
        if u.startswith('data:') or 'mathematica.gr' in u: continue
        u2=re.sub(r'/(?:s\d{1,4}|w\d+-h\d+[^/]*)/','/s1600/',u);u2=re.sub(r'=(?:s|w)\d+[^/"]*$','=s1600',u2)
        try:
            im=Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u2,headers={'User-Agent':'eisatopon-image-research/1.0'}),timeout=40).read()));im.seek(0);im=im.convert('RGBA')
            bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im);im=bg.convert('RGB')
            f=S+f'{N}i/{k:02d}_{j:02d}.jpg';im.save(f,quality=90);F.append(f)
        except Exception as e: print(k,j,'ERR',str(e)[:60],u[:80])
F=sorted(F)
for s in range(0,len(F),4):
    W=Image.new('RGB',(1400,1100),'white');d=ImageDraw.Draw(W)
    for i,f in enumerate(F[s:s+4]):
        im=Image.open(f);sz=im.size;im.thumbnail((690,530));x,y=(i%2)*700,(i//2)*550
        W.paste(im,(x,y+18));d.text((x+5,y+3),f.split('/')[-1][:-4]+f' {sz}',fill='red')
    W.save(S+f'{N}s{s//4:02d}.jpg',quality=88)
print(len(F),(len(F)+3)//4)
