import sys,json,re,urllib.request,io
from PIL import Image,ImageFilter,ImageStat
def sharp(im):
    g=im.convert('L')
    lap=g.filter(ImageFilter.Kernel((3,3),[0,1,0,1,-4,1,0,1,0],1,0))
    return ImageStat.Stat(lap).var[0]
def scan(batch,outdir):
    ids=open(f'{batch}/ids.txt').read().split()
    res=[]
    for k,pid in enumerate(ids):
        c=json.load(open(f'{batch}/{pid}.json'))['content']
        for j,u in enumerate(re.findall(r'<img[^>]*src="([^"]+)"',c)):
            u2=re.sub(r'/s\d+(-[a-z0-9-]+)?/','/s1600/',u)
            fn=f'{outdir}/{k}_{j}.img'
            try:
                data=urllib.request.urlopen(u2,timeout=30).read();open(fn,'wb').write(data)
                im=Image.open(io.BytesIO(data));im.seek(0)
                rgb=Image.new('RGBA',im.size,'white');rgb.alpha_composite(im.convert('RGBA'))
                res.append((k,j,im.size,round(sharp(rgb.convert('RGB')),1),len(data)))
            except Exception as e: res.append((k,j,'ERR',str(e)[:40],0))
    return res
if __name__=='__main__':
    for r in scan(sys.argv[1],sys.argv[2]): print(*r)
