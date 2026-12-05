import json,re,os
res=json.load(open('metrics.json')); M=json.load(open('m3.json'))
B='/home/user/eisatopon-next/blog-tools/batches/'
SOL=re.compile(r'(λύση|λυση|απάντηση|απαντηση|spoiler|<details|solution|answer)',re.I)
cands=[];why={}
cache={}
for d,pid,u,st,m in res:
    if st!='ok': why[st]=why.get(st,0)+1; continue
    o=json.load(open(B+f'{d}/{pid}.json'))['content']
    i=o.find(u); pre=re.sub(r'<[^>]+>',' ',o[:i])
    if SOL.search(pre[-3000:]) and i>len(o)*0.35: why['in-solution']=why.get('in-solution',0)+1; continue
    if min(m['W'],m['H'])<120: why['tiny']=why.get('tiny',0)+1; continue
    cands.append(dict(d=d,pid=pid,u=u,fn=m['fn'],W=m['W'],H=m['H'],p75=M.get(m['fn'],{}).get('p75',0)))
print(why,len(cands))
cands.sort(key=lambda c:c['p75'])
json.dump(cands,open('cands.json','w'))
from PIL import Image,ImageDraw
for s in range(0,len(cands),60):
    S=Image.new('RGB',(10*170,6*130),'white'); dr=ImageDraw.Draw(S)
    for i,c in enumerate(cands[s:s+60]):
        try: im=Image.open(c['fn']); im.seek(0); im=im.convert('RGB'); im.thumbnail((165,115)); S.paste(im,((i%10)*170,(i//10)*130+13))
        except: pass
        dr.text(((i%10)*170+2,(i//10)*130),str(s+i),fill='red')
    S.save(f'sheet{s//60:02d}.png')
print(len(range(0,len(cands),60)))
