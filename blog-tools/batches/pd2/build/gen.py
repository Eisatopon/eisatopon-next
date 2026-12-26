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


# 0 δολάριο / σεντ
assert 10*10==100
card('0','<h1>1 δολάριο = 1 σεντ; Το λάθος στις μονάδες</h1><div style="font-size:44px;line-height:1.5">\\(1\\,\\$=100\\,¢\\overset{?}{=}(10\\,¢)^2=(0{,}10\\,\\$)^2\\overset{?}{=}0{,}01\\,\\$=1\\,¢\\)</div><div style="font-size:40px;margin-top:34px;color:#7fe0c3">\\((10\\,¢)^2=100\\,¢^2\\), όχι \\(100\\,¢\\)</div><div style="font-size:40px;margin-top:14px;color:#7fe0c3">\\((0{,}10\\,\\$)^2=0{,}01\\,\\$^2\\), όχι \\(0{,}01\\,\\$\\)</div><div class=s style="margin-top:30px">Τα σεντ στο τετράγωνο δεν είναι σεντ</div>','Η ψεύτικη απόδειξη 1 δολάριο = 1 σεντ και το λάθος της: (10 ¢)² = 100 ¢², όχι 100 ¢')
# 5 Αχιλλέας
from fractions import Fraction as F
assert F(10)/(1-F(1,10))==F(100,9)
u=8.6;x0=70;pos=[0,100,110,111];g=f'<path d="M{x0} 250H{x0+u*118:.0f}" stroke="#cfe0f2" stroke-width="5"/>'
cs=[a,b,y]
for i,(l,sec) in enumerate((('100 m','10 s'),('10 m','1 s'),('1 m',''))):
    p,q=x0+u*pos[i],x0+u*pos[i+1]
    if i<2:
        r=(q-p)/2
        hh=110 if i==0 else 60
        g+=f'<path d="M{p:.1f} 240Q{(p+q)/2:.1f} {240-hh*1.5:.0f} {q:.1f} 240" fill="none" stroke="{cs[i]}" stroke-width="6"/>'
        g+=f'<text x="{(p+q)/2:.1f}" y="{240-hh*.75-18:.0f}" fill="{cs[i]}" font-size="30" text-anchor="middle">{l}</text>'
        g+=f'<text x="{(p+q)/2:.1f}" y="{240-hh*.75+45 if i==0 else 236:.0f}" fill="{cs[i]}" font-size="{30 if i==0 else 24}" text-anchor="middle">{sec}</text>'
for k,q in enumerate(pos[:3]): g+=f'<circle cx="{x0+u*q:.1f}" cy="250" r="8" fill="#fff"/>'
m=x0+u*1000/9;g+=f'<path d="M{m:.1f} 215V285" stroke="{y}" stroke-width="4"/><text x="{m:.0f}" y="322" fill="{y}" font-size="28" text-anchor="middle">111,1… m</text>'
g+=f'<text x="{x0}" y="300" fill="#fff" font-size="28" text-anchor="middle">Αχιλλέας</text><text x="{x0+u*100-10:.0f}" y="300" fill="#fff" font-size="28" text-anchor="end">χελώνα (προβάδισμα 100 m)</text>'
card('5','<h1>Ο Αχιλλέας (10 m/s) και η χελώνα (1 m/s)</h1><svg width="1130" height="340" viewBox="0 0 1130 340">'+g+'</svg><div style="font-size:42px;margin-top:22px">\\(10+1+0{,}1+0{,}01+\\cdots=\\dfrac{100}{9}\\approx11{,}11\\ \\text{s}\\)</div>','Ο Αχιλλέας διανύει 100 m, 10 m, 1 m, …: 10 + 1 + 0,1 + 0,01 + … = 100/9 ≈ 11,11 δευτερόλεπτα')
# 15 Richard
L=(('«ο μικρότερος πρώτος αριθμός»','2'),('«το πλήθος των ημερών της εβδομάδας»','7'),('«το τετράγωνο του δώδεκα»','144'),('«χίλια επί χίλια»','1.000.000'))
assert 12**2==144 and 1000*1000==10**6
card('15','<h1>Φράσεις που ορίζουν αριθμούς</h1><table style="font-size:34px;text-align:left">'+''.join(f'<tr><td>{p}</td><td style="color:{b};text-align:right">{q}</td></tr>' for p,q in L)+f'<tr><td style="color:{y}">«ο μικρότερος ακέραιος που δεν ορίζεται<br>με λιγότερες από τριάντα λέξεις»</td><td style="color:{a};text-align:right;font-size:46px">;</td></tr></table>','Φράσεις που ορίζουν αριθμούς (2, 7, 144, 1.000.000) και η φράση «ο μικρότερος ακέραιος που δεν ορίζεται με λιγότερες από τριάντα λέξεις»')
# 46 νησί ανάμεσα σε δύο πλοία
def ship(x,s,c): return f'<g transform="translate({x} 330) scale({s} 1)"><path d="M-120 0H120L88 48H-96Z" fill="{c}"/><path d="M-60 0V-38H40V0Z" fill="{c}" opacity=".85"/><path d="M-30 -38V-72H10V-38Z" fill="{c}" opacity=".7"/><path d="M-10 -72V-112" stroke="{c}" stroke-width="6"/><path d="M50 -10H112" stroke="{c}" stroke-width="8"/></g>'
g='<rect x="0" y="372" width="1100" height="108" rx="10" fill="#1f5f8b"/>'
g+='<path d="M400 376Q550 262 700 376Z" fill="#e6c27a"/><path d="M548 318Q556 262 545 222" stroke="#8d5a2b" stroke-width="11" fill="none"/>'
for q in (-62,-28,28,62): g+=f'<path d="M545 222Q{545+q*.7:.0f} {196-abs(q)*.1:.0f} {545+q*1.35:.0f} {232+abs(q)*.25:.0f}" stroke="{b}" stroke-width="11" fill="none" stroke-linecap="round"/>'
g+=ship(180,1,a)+ship(920,-1,bl_)
g+=f'<path d="M315 300H400" stroke="#fff" stroke-width="5" stroke-dasharray="12 9"/><path d="M785 300H700" stroke="#fff" stroke-width="5" stroke-dasharray="12 9"/><path d="M400 288L422 300L400 312Z" fill="#fff"/><path d="M700 288L678 300L700 312Z" fill="#fff"/>'
g+=f'<text x="180" y="150" fill="{a}" font-size="32" text-anchor="middle">«ξέρω τι θα κάνεις»</text><text x="910" y="150" fill="{bl_}" font-size="32" text-anchor="middle">«ξέρω ότι το ξέρεις»</text>'
card('46','<h1>Δύο στόλοι, ένα νησί</h1><svg width="1100" height="490" viewBox="0 0 1100 490">'+g+'</svg><div class=s>Αν αποβιβαστούν και οι δύο, ξεσπά πόλεμος</div>','Ένα νησί ανάμεσα σε δύο πολεμικά πλοία: «ξέρω τι θα κάνεις» και «ξέρω ότι το ξέρεις»')
# 47 12 ντόμινο
D=[(3*i+(1 if j%2 else 0),2*j) for j in range(4) for i in range(3)]
cells={(p+k,q) for p,q in D for k in (0,1)}
assert len(cells)==24 and all(sum((p+dx,q+dy) in cells for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))==1 for p,q in cells)
u=52;g=''
for p in range(9):
    for q in range(7): g+=f'<rect x="{4+p*u}" y="{4+q*u}" width="{u}" height="{u}" fill="{y if (p,q) in cells else "none"}" stroke="#6d8fb0" stroke-width="2"/>'
card('47','<h1>24 βαμμένα κελιά: γίνεται. 25 κελιά;</h1>'+f'<svg width="{9*u+8}" height="{7*u+8}">'+g+'</svg><div class=s style="margin-top:20px">Κάθε βαμμένο κελί εδώ έχει ακριβώς έναν βαμμένο γείτονα (με κοινή πλευρά)</div>','Τετραγωνισμένο χαρτί με 24 βαμμένα κελιά σε 12 ζεύγη: κάθε βαμμένο κελί έχει ακριβώς έναν βαμμένο γείτονα')

import json
for k,(h_,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h_)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
