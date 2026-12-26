"""im1: καθαρές εικόνες με υπολογισμένα στοιχεία στη θέση λανθασμένων/άσχετων."""
import math,unicodedata,os
from math import comb
from mpmath import mp,mpf,sqrt as S
O=os.environ['OUT'];W,H=1200,720
CSS='''<meta charset=utf8><script>MathJax={svg:{fontCache:'none'}}</script><script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
<style>*{box-sizing:border-box}body{margin:0;width:1200px;height:720px;background:#12304f;color:#fff;font:30px "DejaVu Sans";display:flex;flex-direction:column;align-items:center;justify-content:center;padding:30px;text-align:center}
h1{font-size:40px;margin:0 0 22px;color:#ffd166}.m{font-size:40px}.s{font-size:26px;color:#cfe0f2}table{border-collapse:collapse}td,th{padding:7px 22px;border-bottom:1px solid #35577a}th{color:#ffd166}mjx-container{margin:.25em 0!important}</style>'''
a,b,g,y='#ff9f7f','#7fe0c3','#9fc5ff','#ffd166'
bl_=g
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



R=[]
for p in (2,3,5,7):
    n=2**(p-1)*(2**p-1);d=[k for k in range(1,n) if n%k==0];assert sum(d)==n;R.append((p,n,d))
fmt=lambda n:f'{n:,}'.replace(',','.')
rw=''.join(f'<tr><td style="color:{y};font-size:42px">{fmt(n)}</td><td>\\(2^{p-1}(2^{p}-1)\\)</td><td style="font-size:{30 if len(d)<8 else 26}px">{" + ".join(map(str,d)) if len(d)<8 else " + ".join(map(str,d[:4]))+" + … + "+fmt(d[-1])}</td></tr>' for p,n,d in R)
card('49','<h1>Οι τέσσερις μικρότεροι τέλειοι αριθμοί</h1><table style="font-size:36px;text-align:left"><tr><th>Αριθμός</th><th>Ευκλείδης</th><th>Άθροισμα διαιρετών</th></tr>'+rw+'</table><div class=s style="margin-top:26px">Κάθε τέλειος αριθμός ισούται με το άθροισμα των γνήσιων διαιρετών του</div>','Πίνακας με τους τέλειους αριθμούς 6, 28, 496 και 8128, τη μορφή του Ευκλείδη και το άθροισμα των διαιρετών τους')

import json
for k,(h_,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h_)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
