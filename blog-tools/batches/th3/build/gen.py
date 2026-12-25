"""im1: καθαρές εικόνες με υπολογισμένα στοιχεία στη θέση λανθασμένων/άσχετων."""
import math,unicodedata,os
from math import comb
from mpmath import mp,mpf,sqrt as S
O=os.environ['OUT'];W,H=1200,720
CSS='''<meta charset=utf8><script>MathJax={svg:{fontCache:'none'}}</script><script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
<style>*{box-sizing:border-box}body{margin:0;width:1200px;height:720px;background:#12304f;color:#fff;font:30px "DejaVu Sans";display:flex;flex-direction:column;align-items:center;justify-content:center;padding:30px;text-align:center}
h1{font-size:40px;margin:0 0 22px;color:#ffd166}.m{font-size:40px}.s{font-size:26px;color:#cfe0f2}table{border-collapse:collapse}td,th{padding:7px 22px;border-bottom:1px solid #35577a}th{color:#ffd166}mjx-container{margin:.25em 0!important}</style>'''
a,b,g,y='#ff9f7f','#7fe0c3','#9fc5ff','#ffd166'
C={}
def card(k,body,alt): C[k]=(body,alt)
def dots(pts,r=9,col=a): return ''.join(f'<circle cx="{x:.1f}" cy="{Y:.1f}" r="{r}" fill="{col}"/>' for x,Y in pts)
def poly(k,n,step=30):
    """κουκκίδες k-γωνικού αριθμού τάξης n (εμφωλευμένα k-γωνα με κοινή κορυφή)"""
    P={(0.0,0.0)};L=[(0.0,0.0)]
    ang=[math.pi/2+ (math.pi-2*math.pi/k)/2 + 2*math.pi*i/k for i in range(k)]
    for m in range(1,n):
        x=Y=0.0;V=[(0,0)]
        t=math.pi/2-(math.pi-2*math.pi/k)/2
        for i in range(k-1):
            x+=m*step*math.cos(t);Y+=m*step*math.sin(t);V.append((x,Y));t+=2*math.pi/k
        for i in range(k):
            p,q=V[i],V[(i+1)%k]
            for j in range(m):
                z=(round(p[0]+(q[0]-p[0])*j/m,3),round(p[1]+(q[1]-p[1])*j/m,3))
                if all((z[0]-u)**2+(z[1]-v)**2>1 for u,v in L): L.append(z)
    return L

L=math.sinh(math.pi)/math.pi
assert abs(L-3.676078)<1e-6
P=[];p=1.0
for n in range(1,31):
    p*=1+1/n**2;P.append(p)
assert all(a<b<L for a,b in zip(P,P[1:]))
q=1.0
for n in range(1,10**6+1): q*=1+1/n**2
assert abs(q-L)<1e-5
X=lambda n:70+n*31
Y=lambda v:360-(v-1.8)*160
g=f'<line x1="70" y1="{Y(L):.1f}" x2="1020" y2="{Y(L):.1f}" stroke="{y}" stroke-width="3" stroke-dasharray="12 8"/><line x1="70" y1="360" x2="1020" y2="360" stroke="#cfe0f0" stroke-width="2"/>'
for n,v in enumerate(P,1): g+=f'<circle cx="{X(n)}" cy="{Y(v):.1f}" r="8" fill="#fff"/>'
for n in (1,10,20,30): g+=f'<text x="{X(n)}" y="396" fill="#cfe0f0" font-size="26" text-anchor="middle">{n}</text>'
g+=f'<text x="1034" y="{Y(L)+10:.1f}" fill="{y}" font-size="28">3,676…</text>'
card('28',r'<div style="font-size:44px;margin:0 0 14px">\(\displaystyle\prod_{n=1}^{\infty}\left(1+\frac{1}{n^2}\right)=\frac{\sinh\pi}{\pi}\)</div><svg width="1150" height="410" viewBox="0 0 1150 410">'+g+'</svg><div class=s>Τα γινόμενα των πρώτων n παραγόντων, για n = 1 έως 30</div>','Τα γινόμενα των πρώτων n παραγόντων 1 + 1/n² πλησιάζουν την τιμή sinh π / π, περίπου 3,676')
import json
for k,(h,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
