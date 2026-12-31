"""extimg.py <batch>: ξένες εικόνες (όχι Blogger/wikimedia/youtube) του new-content.json → μέσα στην ανάρτηση ως data: (jpg/png έως 110 KB, gif έως 700 KB), αλλιώς https αν απαντά. Τρέχει τελευταίο, μετά το coverdims."""
import json,re,html,sys,subprocess as sp,base64,io,hashlib,os
from PIL import Image
b=sys.argv[1];S='/tmp/claude-0/s/436192197584/scratchpad/';p=f'batches/{b}/new-content.json';N=json.load(open(p));o=open(f'batches/{b}/ids.txt').read().split();os.makedirs(S+'ext',exist_ok=True)
def get(u):
    f=S+'ext/'+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(f):sp.run(['curl','-sL','-m','20','-A','eisatopon-image-research/1.0','-o',f,u])
    return open(f,'rb').read() if os.path.exists(f) else b''
for i,v in N.items():
    for u in dict.fromkeys(re.findall(r'<img[^>]*?src="(https?://[^"]+)"',v['content'])):
        if re.search(r'googleusercontent|bp\.blogspot|wikimedia|ytimg|flagcdn|cambiaresearch|terrace|macdonald',u,re.I):continue
        d=get(html.unescape(u));k=o.index(i)
        try:im=Image.open(io.BytesIO(d));im.load()
        except Exception as e:print(k,'ΔΕΝ ΔΙΑΒΑΖΕΤΑΙ',u[:90],d[:12]);continue
        if im.format=='GIF' and getattr(im,'n_frames',1)>1:
            if len(d)>700000:
                h=u.replace('http://','https://');ok=sp.run(['curl','-sL','-m','15','-o','/dev/null','-w','%{http_code}',h],capture_output=True,text=True).stdout;print(k,'μεγάλο gif',len(d)//1000,'KB',h[:80],ok)
                if ok=='200':v['content']=v['content'].replace(u,h)
                continue
            m='gif';e=d
        else:
            w=im.convert('RGBA');g=Image.new('RGBA',w.size,'white');g.alpha_composite(w);w=g.convert('RGB');w.thumbnail((1000,1000));m='png';x=io.BytesIO();w.save(x,'PNG',optimize=True);e=x.getvalue()
            if len(e)>110000:
                m='jpeg'
                for q in(88,80,70,60):
                    x=io.BytesIO();w.save(x,'JPEG',quality=q,optimize=True);e=x.getvalue()
                    if len(e)<130000:break
        v['content']=re.sub(r'<a\b[^>]*href="'+re.escape(u)+r'"[^>]*>\s*(<img[^>]*>)\s*</a>',r'\1',v['content']).replace(u,f'data:image/{m};base64,'+base64.b64encode(e).decode());print(k,im.format,im.size,len(e)//1000,'KB',u[:80])
json.dump(N,open(p,'w'),ensure_ascii=False,indent=1)
