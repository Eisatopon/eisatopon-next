import sys,glob
from PIL import Image,ImageDraw
N=sys.argv[1];d0=f'img{N}'
for f in sorted(glob.glob(f'{d0}/*.img')):
    try:
        im=Image.open(f);im.seek(0);w=Image.new('RGBA',im.size,'white');w.alpha_composite(im.convert('RGBA'));w.convert('RGB').save(f[:-4]+'.png')
    except Exception as e: print(f,e)
fs=sorted(glob.glob(f'{d0}/*.png'),key=lambda f:(int(f.split('/')[-1].split('_')[0]),f))
for s in range(0,len(fs),6):
  ims=[Image.open(f).convert('RGB') for f in fs[s:s+6]]
  ims=[im.resize((600,int(600*im.height/im.width))) if im.width>600 else im for im in ims]
  h1=max(i.height for i in ims[:3]);H=h1+(max([i.height for i in ims[3:]] or [0]))+40
  sh=Image.new('RGB',(1830,H),'white');d=ImageDraw.Draw(sh)
  for j,(im,f) in enumerate(zip(ims,fs[s:s+6])):
    x=(j%3)*610;y=0 if j<3 else h1+20
    sh.paste(im,(x,y+15));d.text((x,y),f.split('/')[-1],fill='red')
  sh.save(f'/tmp/sheet{N}_{s//6}.png')
print(len(fs),'images')
