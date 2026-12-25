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

import cmath
assert abs(cmath.exp(1j*math.pi)+1)<1e-12
card('2',r'<h1>Η ταυτότητα του Euler</h1><div style="font-size:120px;margin:10px 0 36px">\(e^{i\pi}+1=0\)</div><div class=s style="font-size:30px">Πέντε σταθερές σε μία ισότητα: 0, 1, e, i, π</div>','Η ταυτότητα του Euler: e^(iπ) + 1 = 0')
for m in range(2,20):
    for n in range(1,m): assert (2*m*n)**2+(m*m-n*n)**2==(m*m+n*n)**2
card('28','<h1>Πυθαγόρειες τριάδες</h1><svg width="900" height="500" viewBox="0 0 900 500"><path d="M180 420H690V110Z" fill="'+y+'" fill-opacity="0.3" stroke="'+y+'" stroke-width="5"/><path d="M660 420V390H690" fill="none" stroke="#fff" stroke-width="3"/><text x="435" y="472" fill="#fff" font-size="40" text-anchor="middle">2mn</text><text x="712" y="280" fill="#fff" font-size="40">m² − n²</text><text x="400" y="235" fill="#fff" font-size="40" text-anchor="end">m² + n²</text></svg><div class=s>m &gt; n &gt; 0 &#160;&#160; π.χ. m = 2, n = 1 δίνει την τριάδα (3, 4, 5)</div>','Ορθογώνιο τρίγωνο με κάθετες 2mn και m² − n² και υποτείνουσα m² + n²')
import json
for k,(h,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
