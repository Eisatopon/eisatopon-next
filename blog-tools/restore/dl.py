import json,re,io,os,hashlib,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageFilter,ImageStat
R=json.load(open('../removed_real.json'))
def sharp(g): 
    lap=g.filter(ImageFilter.Kernel((3,3),[0,1,0,1,-4,1,0,1,0],1,0)); return ImageStat.Stat(lap).var[0]
def one(t):
    d,pid,u=t
    if 'flagcdn' in u or 'twimg' in u: return (d,pid,u,'skip-icon',None)
    h=hashlib.md5(u.encode()).hexdigest()[:16]; fn=f'img/{h}'
    u2=re.sub(r'/s\d+(-[a-z0-9-]+)?/','/s1600/',u) if 'googleusercontent' in u or 'bp.blogspot' in u else u
    try:
        if not os.path.exists(fn):
            data=urllib.request.urlopen(urllib.request.Request(u2,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read(); open(fn,'wb').write(data)
        im=Image.open(fn); im.seek(0); W,H=im.size
        bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im.convert('RGBA')); im=bg.convert('RGB')
        im.thumbnail((640,640)); g=im.convert('L'); w,hh=g.size
        tiles=[]; 
        for x in range(0,w-63,64):
            for y in range(0,hh-63,64):
                t=g.crop((x,y,x+64,y+64))
                if ImageStat.Stat(t).stddev[0]>6: tiles.append(sharp(t))
        frac=sum(1 for s in tiles if s<40)/max(1,len(tiles))
        return (d,pid,u,'ok',dict(W=W,H=H,sh=round(sharp(g),1),blurfrac=round(frac,2),n=len(tiles),fn=fn))
    except Exception as e: return (d,pid,u,'err',str(e)[:60])
with ThreadPoolExecutor(16) as ex: res=list(ex.map(one,R))
json.dump(res,open('metrics.json','w'))
import collections; print(collections.Counter(r[3] for r in res))
