"""imgembed.py <batch>: βρίσκει αναρτήσεις του new-content.json με πρώτη εικόνα wikimedia/nasa/esa, παίρνει το αντίγραφο (φάκελος gnnew/<batch>_<k>.*) ή το κατεβάζει, το μικραίνει και γράφει το IMGFIX στο _cfg."""
import json,re,html,os,subprocess as sp,sys,time
from PIL import Image,ImageOps
S='/tmp/claude-0/s/436192197584/scratchpad/';b=sys.argv[1];o=open(f'batches/{b}/ids.txt').read().split();N=json.load(open(f'batches/{b}/new-content.json'));F={}
for k,i in enumerate(o):
    if i not in N:continue
    I=[html.unescape(u) for u in re.findall(r'<img[^>]*?src="([^"]+)"',N[i]['content'])]
    if not I or not re.search(r'wikimedia\.org|esahubble|esa\.int|nasa\.gov|eso\.org|loc\.gov',I[0]) or re.search(r'\.gif|\.svg$',I[0],re.I):continue
    f=next((S+f'gnnew/{b}_{k}.{e}' for e in('jpg','png') if os.path.exists(S+f'gnnew/{b}_{k}.{e}')),None);ok=False
    for t in range(4):
        if f:
            try:Image.open(f).verify();ok=True;break
            except Exception:pass
        f=S+f'gnnew/{b}_{k}.jpg';sp.run(['curl','-sL','-m','20','-A','eisatopon-image-research/1.0','-o',f,I[0]]);time.sleep(3)
        try:Image.open(f).verify();ok=True;break
        except Exception:time.sleep(5)
    if not ok:print(k,'ΔΕΝ ΚΑΤΕΒΗΚΕ',I[0][:90]);continue
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');z=im.size;im.thumbnail((900,760));g=f'{b}img_{k}.jpg'
    for q in(80,72,64,56):
        im.save(S+g,quality=q,optimize=True)
        if os.path.getsize(S+g)<110000:break
    F[k]=g;print(k,z,im.size,os.path.getsize(S+g)//1000,'KB',I[0][-60:])
p=S+f'_cfg_{b}.py';s=open(p).read();open(p,'w').write(re.sub(r'(?m)^IMGFIX=.*',lambda m:'IMGFIX='+repr(F),s))
