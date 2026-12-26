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



# 34 μερικά αθροίσματα
PS=[2**k-1 for k in range(1,7)];assert PS==[1,3,7,15,31,63]
g='';u=5.0
for i,s in enumerate(PS):
    x=60+i*165;g+=f'<rect x="{x}" y="{370-u*s:.0f}" width="105" height="{u*s:.0f}" fill="{b}"/><text x="{x+52}" y="{358-u*s:.0f}" fill="#fff" font-size="32" text-anchor="middle">{s}</text><text x="{x+52}" y="410" fill="#cfe0f2" font-size="24" text-anchor="middle">{i+1} {"όρος" if i==0 else "όροι"}</text>'
g+=f'<path d="M30 370H1050" stroke="#cfe0f2" stroke-width="3"/>'
card('34','<h1>1 + 2 + 4 + 8 + 16 + 32 + …</h1><svg width="1080" height="430" viewBox="0 0 1080 430">'+g+'</svg><div class=s style="margin-top:14px">Τα μερικά αθροίσματα μεγαλώνουν χωρίς όριο, δεν πλησιάζουν το −1</div>','Τα μερικά αθροίσματα 1, 3, 7, 15, 31, 63 της σειράς 1 + 2 + 4 + 8 + … μεγαλώνουν χωρίς όριο')
# 45 χορδή
R=215;cx,cy=550,235
P=[(cx+R*math.cos(math.radians(q)),cy+R*math.sin(math.radians(q))) for q in (-90,30,150)]
side=math.dist(P[0],P[1]);assert abs(side-R*3**.5)<1e-9
pt=lambda q:(cx+R*math.cos(math.radians(q)),cy+R*math.sin(math.radians(q)))
L1=(pt(200),pt(350));L2=(pt(60),pt(110));assert math.dist(*L1)>side>math.dist(*L2)
ln=lambda A,B,c:f'<path d="M{A[0]:.1f} {A[1]:.1f}L{B[0]:.1f} {B[1]:.1f}" stroke="{c}" stroke-width="7" stroke-linecap="round"/>'
g=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#fff" stroke-width="4"/><polygon points="'+' '.join(f'{p:.1f},{q:.1f}' for p,q in P)+f'" fill="{y}" fill-opacity=".15" stroke="{y}" stroke-width="4"/>'+ln(*L1,a)+ln(*L2,b)
g+=f'<text x="790" y="180" fill="{a}" font-size="28">μεγαλύτερη</text><text x="790" y="214" fill="{a}" font-size="28">από την πλευρά</text><text x="310" y="440" fill="{b}" font-size="28" text-anchor="end">μικρότερη</text><text x="310" y="474" fill="{b}" font-size="28" text-anchor="end">από την πλευρά</text><path d="M325 445L{(L2[1][0]+0):.0f} {L2[1][1]+4:.0f}" stroke="{b}" stroke-width="2" stroke-dasharray="6 6"/>'
card('45','<h1>Μια χορδή στην τύχη</h1><svg width="1100" height="500" viewBox="0 0 1100 500">'+g+'</svg><div class=s>Πόσο πιθανό είναι να ξεπερνά την πλευρά του ισόπλευρου τριγώνου;</div>','Κύκλος με εγγεγραμμένο ισόπλευρο τρίγωνο, μια χορδή μεγαλύτερη και μια μικρότερη από την πλευρά του')

import json
for k,(h_,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h_)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
