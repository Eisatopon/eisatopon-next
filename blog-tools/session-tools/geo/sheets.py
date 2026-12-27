import os,json
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor as T
G='/tmp/claude-0/s/436192197584/scratchpad/audit/geo/';pk=json.load(open(G+'pk.json'))
F=sorted((tuple(map(int,f.split('_'))) for f in os.listdir(G+'im')))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
J=[]
for k in range(max(pk)+1):
    X=[x for x in F if pk[x[0]]==k]
    J+=[(k,s//9,X[s:s+9]) for s in range(0,len(X),9)]
def mk(j):
    k,s,X=j;S=Image.new('RGB',(1380,1290),'white');d=ImageDraw.Draw(S)
    for q,(n,i) in enumerate(X):
        x,y=q%3*460,q//3*430
        try:
            m=Image.open(f'{G}im/{n}_{i}').convert('RGBA');b=Image.new('RGBA',m.size,'white');b.alpha_composite(m);m=b.convert('RGB');r=min(450/m.width,395/m.height,2);m=m.resize((max(1,int(m.width*r)),max(1,int(m.height*r))));S.paste(m,(x+5,y+30))
        except Exception as e: d.text((x+20,y+200),'?',font=ft,fill='red')
        d.text((x+8,y+3),f'#{n}'+(f' ({i+1})' if i else ''),font=ft,fill='red');d.rectangle((x,y,x+459,y+429),outline='gray')
    S.save(f'{G}sheet{k}_{s:02d}.png')
if __name__=='__main__':
    with T() as t: list(t.map(mk,J))
    print(len(J))
