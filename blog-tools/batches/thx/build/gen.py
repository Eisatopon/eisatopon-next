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

F=[1,2,3,6,8,10,11];f=[v-i for i,v in enumerate(F,1)]
G=[sum(v<n for v in f)+n for n in range(1,6)]
assert G==[4,5,7,9,12] and sorted(F+G)==list(range(1,13)) and f==sorted(f)
X=lambda n:115+n*76
g=''
for lab,A,cy,col in (('F(n)',F,70,'#4fc3f7'),('G(n)',G,190,'#ff8a65')):
    g+=f'<text x="20" y="{cy+12}" fill="{col}" font-size="36" font-weight="bold">{lab}</text><line x1="{X(1)}" x2="{X(12)}" y1="{cy}" y2="{cy}" stroke="#4a7096" stroke-width="2"/>'
    for v in A: g+=f'<circle cx="{X(v)}" cy="{cy}" r="31" fill="{col}"/><text x="{X(v)}" y="{cy+12}" fill="#12304f" font-size="32" font-weight="bold" text-anchor="middle">{v}</text>'
card('1','<h1>Θεώρημα Lambek–Moser</h1><div style="font-size:36px;margin:6px 0 22px">\\(F(n)=f(n)+n,\\qquad G(n)=f^*(n)+n\\)</div><svg width="1070" height="260" viewBox="0 0 1070 260">'+g+'</svg><div class=s>Κάθε θετικός ακέραιος ανήκει σε μία μόνο από τις δύο ακολουθίες</div>','Οι αριθμοί 1 έως 12 μοιρασμένοι σε δύο ακολουθίες: F = 1, 2, 3, 6, 8, 10, 11 και G = 4, 5, 7, 9, 12')
import json
for k,(h,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1)
