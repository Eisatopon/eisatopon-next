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



# 20 λαχείο
from mpmath import harmonic,findroot,mpf,log,euler,exp
yr=mpf('365.25')/7
H=lambda n: float(harmonic(n))
assert abs(H(52)-4.54)<.005 and H(12367)>=10>H(12366) and abs(12367/yr-237)<.1
assert abs(H(int(15000*yr))-14.15)<.006
n100=exp(100-euler);assert abs(n100/yr/mpf(10)**41-2.9)<.05
R=(('1 εβδομάδα','1 δολάριο'),('1 χρόνος','4,54 δολάρια'),('237 χρόνια','10 δολάρια'),('15.000 χρόνια','14,15 δολάρια'),('\\(2{,}9\\cdot10^{41}\\) χρόνια','100 δολάρια'))
card('20','<h1>Το λαχείο με το «άπειρο» έπαθλο</h1><div style="font-size:42px;margin-bottom:22px">\\(1+\\dfrac12+\\dfrac13+\\dfrac14+\\cdots=\\infty\\)</div><table style="font-size:34px;text-align:left"><tr><th>Ύστερα από</th><th>έχετε πάρει περίπου</th></tr>'+''.join(f'<tr><td>{p}</td><td style="color:{b}">{q}</td></tr>' for p,q in R)+'</table>','Η αρμονική σειρά σαν εβδομαδιαίο λαχείο: 4,54 δολάρια σε έναν χρόνο, 10 σε 237 χρόνια, 100 σε 2,9·10⁴¹ χρόνια')
# 22 τυχαίος ακέραιος
g=f'<path d="M40 60H1060" stroke="#cfe0f2" stroke-width="4"/>'
for i,n in enumerate(range(-4,5)):
    x=150+i*100;g+=f'<path d="M{x} 48V72" stroke="#cfe0f2" stroke-width="4"/><text x="{x}" y="112" fill="#fff" font-size="32" text-anchor="middle">{str(n).replace("-","−")}</text><text x="{x}" y="34" fill="{y}" font-size="32" text-anchor="middle" font-style="italic">p</text>'
g+=f'<text x="60" y="112" fill="#fff" font-size="32" text-anchor="middle">…</text><text x="1040" y="112" fill="#fff" font-size="32" text-anchor="middle">…</text>'
card('22','<h1>Ένας τυχαίος ακέραιος, όλοι εξίσου πιθανοί;</h1><svg width="1100" height="130" viewBox="0 0 1100 130">'+g+'</svg><div style="font-size:38px;margin-top:40px;line-height:1.7">Αν \\(p=0\\): άθροισμα \\(0+0+0+\\cdots=0\\)<br>Αν \\(p\\gt0\\): άθροισμα \\(p+p+p+\\cdots=\\infty\\)</div><div class=s style="margin-top:24px">Το άθροισμα των πιθανοτήτων πρέπει να είναι 1</div>','Οι ακέραιοι με ίδια πιθανότητα p: αν p = 0 το άθροισμα είναι 0, αν p > 0 είναι άπειρο, ποτέ 1')
# 33 δύο πίτσες
def pizza(cx,ns,lab):
    s=f'<circle cx="{cx}" cy="190" r="170" fill="#c98a45"/><circle cx="{cx}" cy="190" r="148" fill="#ffdc8a"/>'
    for (dx,dy),n in zip(((0,-72),(-68,48),(68,48)),ns): s+=f'<circle cx="{cx+dx}" cy="{190+dy}" r="40" fill="#c0392b" stroke="#8e2a1f" stroke-width="4"/><text x="{cx+dx}" y="{190+dy+13}" fill="#fff" font-size="36" text-anchor="middle">{n}</text>'
    return s+f'<text x="{cx}" y="410" fill="#fff" font-size="30" text-anchor="middle">{lab}</text>'
card('33','<h1>Πόσα πεπερόνι έχουν οι δύο πίτσες;</h1><svg width="1100" height="430" viewBox="0 0 1100 430">'+pizza(300,(1,2,3),'«ένα, δύο, τρία»')+pizza(800,(6,5,4),'«έξι, πέντε, τέσσερα»')+'</svg><div style="font-size:36px;margin-top:14px">3 + 3 = 6, όχι 3 + 4 = 7</div>','Δύο πίτσες με τρία πεπερόνι η καθεμία, αριθμημένα 1, 2, 3 και 6, 5, 4')

import json
for k,(h_,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h_)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
