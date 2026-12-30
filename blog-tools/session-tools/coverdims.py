"""coverdims.py <batch> [πλάτος]: σωστές διαστάσεις στις ενσωματωμένες εικόνες που δεν είναι 1200×720 (μετά το postimg.py)."""
import json,re,sys,base64,io
from PIL import Image
b=sys.argv[1];W=int(sys.argv[2]) if len(sys.argv)>2 else 340;p=f'batches/{b}/new-content.json';N=json.load(open(p));n=0
def f(m):
    global n
    w,h=Image.open(io.BytesIO(base64.b64decode(re.search(r'base64,([^"]+)',m[0])[1]))).size
    if (w,h)==(1200,720):return m[0]
    n+=1;d=min(w,W if h>w else 640)
    return m[0].replace('data-original-width="1200" data-original-height="720" width="760"',f'data-original-width="{w}" data-original-height="{h}" width="{d}"')
for i,v in N.items():
    if 'data:image' in v['content']:v['content']=re.sub(r'<img[^>]*src="data:image[^>]*>',f,v['content'])
json.dump(N,open(p,'w'),ensure_ascii=False,indent=1);print('διαστάσεις',n)
