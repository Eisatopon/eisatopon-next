# φυσικές διαστάσεις κάθε μικρογραφίας όπως τη ζητά το θέμα (w400-h232) → dims.json
import json,sys,io,time,urllib.request
from PIL import Image,ImageFile
from concurrent.futures import ThreadPoolExecutor as T
sys.argv=['','/dev/null'];S='/tmp/claude-0/s/436192197584/scratchpad/'
import glob
R=__import__('os').environ.get('REL','rel2') # φάκελος scratchpad/REL με new/ και (προαιρετικά) παλιό dims.json
K=sorted({x[2] for f in glob.glob(S+R+'/new/[0-9]*.json') for l in json.load(open(f)).values() for x in l})
try:D={k:v for k,v in json.load(open(S+R+'/dims.json')).items() if v is not None}
except OSError:D={}
K=[k for k in K if k not in D];t0=time.time()
def g(k):
    u=(k if k.startswith('http') else 'https://blogger.googleusercontent.com/img/'+k).replace('~','w400-h232-p-k-no-nu')
    for a in range(3):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'eisatopon-image-research/1.0'}),timeout=20);p=ImageFile.Parser()
            while not p.image:
                b=r.read(4096)
                if not b:break
                p.feed(b)
            D[k]=list(p.image.size) if p.image else [0,0];return
        except Exception as e:
            c=getattr(e,'code',0)
            if c in(400,403,404):D[k]=[0,0];return
            time.sleep(1+a)
    D[k]=None
with T(40) as t:list(t.map(g,K))
json.dump(D,open(S+R+'/dims.json','w'));v=[x for x in D.values() if x]
print(len(K),'σε',int(time.time()-t0),'s· νεκρές',v.count([0,0]),'μικρές',sum(1 for x in v if x!=[0,0] and (x[0]<110 or x[1]<64)),'άγνωστες',sum(1 for x in D.values() if x is None))
