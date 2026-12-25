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

from mpmath import e as E_,pi as PI
mp.dps=30
v=mp.nstr(PI+E_,11);assert v.startswith('5.85987448')
card('3',r'<h1>Είναι άρρητος ο π + e;</h1><div style="font-size:92px;margin:20px 0">\(\pi+e\)</div><div style="font:46px DejaVu Sans Mono;color:#7fe0c3">'+mp.nstr(PI,15)[:10].replace('.',',')+'… + '+mp.nstr(E_,15)[:10].replace('.',',')+'…<br>≈ '+v[:10].replace('.',',')+'…</div><div class=s style="margin-top:40px">Το άθροισμα δύο άρρητων αριθμών μπορεί να είναι ρητό ή άρρητο</div>','Το άθροισμα π + e = 5,85987448… και το ερώτημα αν είναι άρρητος αριθμός')
w=mpf(1)
for n in range(1,20001): w*=mpf(4*n*n)/(4*n*n-1)
assert abs(w-PI/2)<1e-4
assert abs(mp.nsum(lambda k:(-mpf(1)/3)**k/(2*k+1),[0,mp.inf])*S(12)-PI)<1e-12
card('8',r"""<h1>Τύποι για τον αριθμό π</h1><div style="font-size:31px;display:grid;grid-template-columns:1fr 1fr;gap:26px 40px;align-items:center"><div>\(\dfrac{223}{71}\lt\pi\lt\dfrac{22}{7}\)</div><div>\(\displaystyle\sum_{n=1}^{\infty}\dfrac1{n^2}=\prod_{p}\dfrac{p^2}{p^2-1}=\dfrac{\pi^2}{6}\)</div><div>\(\displaystyle\dfrac\pi2=\prod_{n=1}^{\infty}\dfrac{(2n)^2}{(2n-1)(2n+1)}\)</div><div>\(\dfrac\pi2=\dfrac21\cdot\dfrac23\cdot\dfrac43\cdot\dfrac45\cdot\dfrac65\cdot\dfrac67\cdots\)</div><div>\(\displaystyle\pi=\sqrt{12}\sum_{k=0}^{\infty}\dfrac{(-3)^{-k}}{2k+1}\)</div><div>\(\displaystyle\dfrac1\pi=\dfrac{2\sqrt2}{9801}\sum_{k=0}^{\infty}\dfrac{(4k)!\,(1103+26390k)}{(k!)^4\,396^{4k}}\)</div></div>""",'Τύποι για το π: φράγματα του Αρχιμήδη, γινόμενο του Wallis, άθροισμα 1/n², σειρά με √12 και σειρά του Ramanujan')
V=[99999485134,99999945664,100000480057,99999787805,100000357857,99999671008,99999807503,99999818723,100000791469,99999854780]
assert sum(V)==10**12
sv='<svg width="1120" height="500" viewBox="0 0 1120 500"><line x1="40" y1="290" x2="1100" y2="290" stroke="#cfe0f2" stroke-width="3"/>'
for d,z in enumerate(V):
    q=z-10**11;h=abs(q)/800000*240;x=60+d*105
    sv+=f'<rect x="{x}" y="{290-h if q>0 else 290:.1f}" width="70" height="{h:.1f}" fill="{b if q>0 else a}"/><text x="{x+35}" y="{(290-h-12) if q>0 else 290+h+28:.0f}" fill="#fff" font-size="21" text-anchor="middle">{"+" if q>0 else "−"}{abs(q):,}</text>'.replace(',','.')+f'<text x="{x+35}" y="{318 if q>0 else 278}" fill="{y}" font-size="30" text-anchor="middle">{d}</text>'
card('29','<h1 style="margin-bottom:4px">Απόκλιση κάθε ψηφίου από το 100.000.000.000</h1>'+sv+'</svg><div class=s>Πρώτα 10¹² δεκαδικά ψηφία του π</div>','Ραβδόγραμμα: πόσο απέχει το πλήθος εμφανίσεων κάθε ψηφίου 0–9 από τα 100 δισεκατομμύρια στο πρώτο 1 τρισ. ψηφία του π')
card('38',r'<h1>Ο αριθμός τ = 2π</h1><div style="display:flex;align-items:center;gap:80px"><svg width="460" height="460" viewBox="0 0 460 460"><circle cx="230" cy="230" r="185" fill="none" stroke="'+b+'" stroke-width="7"/><line x1="230" y1="230" x2="415" y2="230" stroke="'+y+'" stroke-width="6"/><circle cx="230" cy="230" r="7" fill="#fff"/><text x="322" y="214" fill="'+y+r'" font-size="42" text-anchor="middle">r</text></svg><div style="font-size:44px;line-height:1.9">\(\tau=2\pi\approx6{,}283185\)<br>περιφέρεια = τ · r<br>πλήρης στροφή = τ rad</div></div>','Κύκλος ακτίνας r: η περιφέρεια είναι τ·r και μία πλήρης στροφή είναι τ ακτίνια, όπου τ = 2π ≈ 6,283185')
import json
for k,(h,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
