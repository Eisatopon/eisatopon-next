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

mp.dps=130
ed=mp.nstr(mp.e,110).replace('.','')[1:101];assert ed.startswith('71828182845904523536')
card('20','<h1>Τα πρώτα 100 δεκαδικά ψηφία του e</h1><div style="font:52px DejaVu Sans Mono;line-height:1.6;color:#7fe0c3">2,'+'<br>'.join(' '.join(ed[i+j:i+j+5] for j in range(0,20,5)) for i in range(0,100,20))+' …</div>','Τα πρώτα 100 δεκαδικά ψηφία του e: 2,71828 18284 59045 23536…')
A=2**3+5**3+9**3+19**3+55**3+157**3;assert A==4043989
v=mp.cbrt(31+1/mp.cbrt(A));T=mpf(19)/2;T=T**5+19**5+29**5+36**5+48**5;w=(306+T**(-mpf(1)/5))**(mpf(1)/5)
print(mp.nstr(v-mp.pi,5),mp.nstr(w-mp.pi,5))
card('43',r'<h1>Δύο προσεγγίσεις του π με ριζικά</h1><div style="font-size:40px">\(\pi\approx\sqrt[3]{31+\dfrac{1}{\sqrt[3]{2^3+5^3+9^3+19^3+55^3+157^3}}}\)</div><div style="font-size:40px;margin-top:46px">\(\pi\approx\sqrt[5]{306+\dfrac{1}{\sqrt[5]{\left(\frac{19}{2}\right)^5+19^5+29^5+36^5+48^5}}}\)</div>','Δύο προσεγγίσεις του π: κυβική ρίζα του 31 συν ένα μικρό κλάσμα και πέμπτη ρίζα του 306 συν ένα μικρό κλάσμα')
L=mp.log
f=[12/S(130)*L((2+S(5))*(3+S(13))/S(2)),24/S(142)*L(S((10+11*S(2))/4)+S((10+7*S(2))/4)),12/S(190)*L((2*S(2)+S(10))*(3+S(10))),12/S(310)*L((3+S(5))*(2+S(2))/4*(5+2*S(10)+S(61+20*S(10)))),4/S(522)*L(((5+S(29))/S(2))**3*(5*S(29)+11*S(6))*(S((9+3*S(6))/4)+S((5+3*S(6))/4))**6)]
for q in f: print(mp.nstr(q-mp.pi,4));assert abs(q-mp.pi)<1e-13
card('41',r"""<h1 style="margin-bottom:8px">Πέντε προσεγγίσεις του π από τον Ramanujan</h1><div style="font-size:27px">\(\begin{aligned}&\tfrac{12}{\sqrt{130}}\log\dfrac{(2+\sqrt5)(3+\sqrt{13})}{\sqrt2}\\[8pt]&\tfrac{24}{\sqrt{142}}\log\left(\sqrt{\tfrac{10+11\sqrt2}{4}}+\sqrt{\tfrac{10+7\sqrt2}{4}}\right)\\[8pt]&\tfrac{12}{\sqrt{190}}\log\left((2\sqrt2+\sqrt{10})(3+\sqrt{10})\right)\\[8pt]&\tfrac{12}{\sqrt{310}}\log\left(\tfrac14(3+\sqrt5)(2+\sqrt2)\left(5+2\sqrt{10}+\sqrt{61+20\sqrt{10}}\right)\right)\\[8pt]&\tfrac{4}{\sqrt{522}}\log\left[\left(\tfrac{5+\sqrt{29}}{\sqrt2}\right)^3(5\sqrt{29}+11\sqrt6)\left(\sqrt{\tfrac{9+3\sqrt6}{4}}+\sqrt{\tfrac{5+3\sqrt6}{4}}\right)^6\right]\end{aligned}\)</div><div class=s style="margin-top:10px">log: φυσικός λογάριθμος</div>""",'Οι πέντε λογαριθμικές προσεγγίσεις του π του Ramanujan, με τους αριθμούς 130, 142, 190, 310 και 522')

import json
for k,(h,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
