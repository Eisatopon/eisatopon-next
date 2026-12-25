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

import random
R_,G_,B_='#ff6b6b','#5fd38d','#6aa8ff'
n=6;random.seed(4)
def allowed(i,j):  # σημείο γραμμής i (0..n), θέση j (0..i)· κορυφές: πάνω κόκκινο, κάτω αριστερά πράσινο, κάτω δεξιά μπλε
    if i==0: return 'R'
    if (i,j)==(n,0): return 'G'
    if (i,j)==(n,n): return 'B'
    if j==0: return 'RG'
    if j==i: return 'RB'
    if i==n: return 'GB'
    return 'RGB'
while True:
    c={(i,j):random.choice(allowed(i,j)) for i in range(n+1) for j in range(i+1)}
    T=[((i,j),(i+1,j),(i+1,j+1)) for i in range(n) for j in range(i+1)]+[((i,j),(i,j+1),(i+1,j+1)) for i in range(1,n) for j in range(i)]
    full=[t for t in T if {c[p] for p in t}==set('RGB')]
    assert len(full)%2==1 and len(T)==n*n
    if len(full)==5: break
P=lambda p:(330+(p[1]-p[0]/2)*96,40+p[0]*83)
sv='<svg width="660" height="570" viewBox="0 0 660 570">'
for t in T: sv+='<polygon points="'+' '.join(f'{P(p)[0]:.1f},{P(p)[1]:.1f}' for p in t)+f'" fill="{y if t in full else "none"}" fill-opacity="0.75" stroke="#cfe0f2" stroke-width="2"/>'
for p in c: sv+=f'<circle cx="{P(p)[0]:.1f}" cy="{P(p)[1]:.1f}" r="13" fill="{dict(R=R_,G=G_,B=B_)[c[p]]}" stroke="#12304f" stroke-width="2"/>'
sv+='</svg>'
card('5','<h1 style="margin-bottom:10px">Λήμμα του Sperner</h1><div style="display:flex;align-items:center;gap:30px">'+sv+f'<div style="font-size:31px;line-height:1.6;width:420px;text-align:left"><span style="color:{y}">{len(full)} τρίχρωμα τρίγωνα</span><br>σε σύνολο {n*n}<br><br>Το πλήθος τους είναι πάντα περιττό</div></div>',f'Τρίγωνο χωρισμένο σε {n*n} μικρά με χρωματισμό Sperner: {len(full)} από αυτά είναι τρίχρωμα και σκιασμένα')
def moe(k,N):
    r=list(range(1,N+1));rows=[]
    while k>1:
        rows.append((r,k));r=[v for q,v in enumerate(r,1) if q%k];o=[];t=0
        for v in r: t+=v;o.append(t)
        r=o;k-=1
    rows.append((r,1));return rows
rw=moe(3,15);assert rw[-1][0]==[1,8,27,64,125]
h=''
for r,k in rw:
    h+='<div style="margin:16px 0;font:34px DejaVu Sans Mono">'+' '.join(f'<span style="display:inline-block;min-width:52px;padding:6px 4px;border-radius:8px;'+(f'color:#7d93ab;text-decoration:line-through' if k>1 and q%k==0 else f'background:{y if k==1 else "#24507b"};color:{"#12304f" if k==1 else "#fff"}')+f'">{v}</span>' for q,v in enumerate(r,1))+'</div>'
assert [v for v in moe(2,10)[-1][0]]==[1,4,9,16,25]
card('6','<h1>Θεώρημα του Moessner: πώς προκύπτουν οι κύβοι</h1>'+h+'<div class=s style="margin-top:14px">Διαγράφουμε κάθε 3ο αριθμό, παίρνουμε μερικά αθροίσματα, διαγράφουμε κάθε 2ο και ξαναπροσθέτουμε</div>','Από τους αριθμούς 1 έως 15 με διαγραφές και μερικά αθροίσματα προκύπτουν οι κύβοι 1, 8, 27, 64, 125')
from math import gcd,cos,sin,pi,exp,hypot
V=[(2,8),(6,8),(9,5),(7,1),(0,2)]
ar=abs(sum(V[i][0]*V[(i+1)%5][1]-V[(i+1)%5][0]*V[i][1] for i in range(5)))/2
def side(p,q,r): return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
on=[];inn=[]
for x in range(10):
    for w in range(10):
        z=[side(V[i],V[(i+1)%5],(x,w)) for i in range(5)]
        if all(t<0 for t in z): inn.append((x,w))
        elif any(t==0 and min(V[i][0],V[(i+1)%5][0])<=x<=max(V[i][0],V[(i+1)%5][0]) and min(V[i][1],V[(i+1)%5][1])<=w<=max(V[i][1],V[(i+1)%5][1]) for i,t in enumerate(z)): on.append((x,w))
assert (len(inn),len(on),ar)==(40,12,45.0) and ar==len(inn)+len(on)/2-1
q=lambda p:(35+p[0]*60,560-p[1]*60)
sv='<svg width="610" height="600" viewBox="0 0 610 600"><polygon points="'+' '.join(f'{q(p)[0]},{q(p)[1]}' for p in V)+f'" fill="{y}" fill-opacity="0.22" stroke="{y}" stroke-width="4"/>'
for x in range(10):
    for w in range(10):
        k=(x,w);sv+=f'<circle cx="{q(k)[0]}" cy="{q(k)[1]}" r="{9 if k in on or k in inn else 3}" fill="{B_ if k in on else R_ if k in inn else "#7d93ab"}"/>'
card('23','<h1 style="margin-bottom:8px">Θεώρημα του Pick</h1><div style="display:flex;align-items:center;gap:40px">'+sv+f'</svg><div style="font-size:32px;line-height:1.7;text-align:left"><span style="color:{R_}">Ι = 40 εσωτερικά</span><br><span style="color:{B_}">Β = 12 στην περίμετρο</span><br><br>'+r'\(A=I+\dfrac{B}{2}-1\)<br><br>\(A=40+6-1=45\)</div></div>','Πολύγωνο σε πλέγμα με 40 εσωτερικά σημεία και 12 στην περίμετρο: εμβαδόν 45 με τον τύπο του Pick')
H=[(1637,'Ο Fermat γράφει τον ισχυρισμό'),(1753,'Euler: απόδειξη για n = 3 (δημοσίευση 1770)'),(1825,'Dirichlet και Legendre: n = 5'),(1839,'Lamé: n = 7'),(1908,'Προκηρύσσεται το βραβείο Wolfskehl'),(1994,'Wiles και Taylor: η πλήρης απόδειξη')]
h=''
for i,(yy,t) in enumerate(H):
    h+=f'<div style="display:flex;gap:30px;align-items:center;width:960px;font-size:30px"><b style="color:{y};width:110px">{yy}</b><span>{t}</span></div>'
    if i<5: h+=f'<div style="width:960px;text-align:left;padding-left:18px;color:#7fe0c3;font-size:23px;margin:7px 0">↓ {H[i+1][0]-yy} χρόνια</div>'
card('25','<h1 style="margin-bottom:16px">Το Τελευταίο Θεώρημα του Fermat</h1>'+h,'Χρονολόγιο: Fermat 1637, Euler 1753, Dirichlet και Legendre 1825, Lamé 1839, βραβείο Wolfskehl 1908, Wiles 1994')
# Holditch: έλλειψη 5×3.6, χορδή a+b=3.4
A_,B2=5.0,3.6;a1,b1=1.9,1.5;L=a1+b1
E=lambda t:(A_*cos(t),B2*sin(t))
def other(t):
    lo,hi=t,t+pi
    for _ in range(80):
        m=(lo+hi)/2
        if hypot(E(m)[0]-E(t)[0],E(m)[1]-E(t)[1])<L: lo=m
        else: hi=m
    return lo
Nn=4000;PT=[]
for i in range(Nn):
    t=2*pi*i/Nn;u=other(t);p,r=E(t),E(u);PT.append((p[0]+(r[0]-p[0])*a1/L,p[1]+(r[1]-p[1])*a1/L))
inner=abs(sum(PT[i][0]*PT[(i+1)%Nn][1]-PT[(i+1)%Nn][0]*PT[i][1] for i in range(Nn)))/2
assert abs(pi*A_*B2-inner-pi*a1*b1)<1e-3
sc=lambda p:(350+p[0]*62,265-p[1]*62)
out=' '.join(f'{sc(E(2*pi*i/300))[0]:.1f},{sc(E(2*pi*i/300))[1]:.1f}' for i in range(300));ins=' '.join(f'{sc(p)[0]:.1f},{sc(p)[1]:.1f}' for p in PT[::12])
sv=f'<svg width="700" height="530" viewBox="0 0 700 530"><polygon points="{out}" fill="{y}" fill-opacity="0.35" stroke="{y}" stroke-width="4"/><polygon points="{ins}" fill="#12304f" stroke="{b}" stroke-width="4"/>'
for t,m in [(0.35,1),(1.3,0),(2.5,0),(3.7,0),(5.0,0)]:
    p,r=E(t),E(other(t));c_=(p[0]+(r[0]-p[0])*a1/L,p[1]+(r[1]-p[1])*a1/L);P1,P2,P3=sc(p),sc(r),sc(c_)
    sv+=f'<line x1="{P1[0]:.1f}" y1="{P1[1]:.1f}" x2="{P2[0]:.1f}" y2="{P2[1]:.1f}" stroke="{"#fff" if m else "#9fb4c8"}" stroke-width="{5 if m else 2}"/><circle cx="{P3[0]:.1f}" cy="{P3[1]:.1f}" r="{9 if m else 6}" fill="{a}"/>'
    if m: sv+=''.join(f'<text x="{X:.0f}" y="{Y_:.0f}" fill="#fff" font-size="28">{n}</text>' for n,X,Y_ in [('A',P1[0]+10,P1[1]+8),('B',P2[0]-4,P2[1]-14),('P',P3[0]-34,P3[1]+22)])
card('30','<h1 style="margin-bottom:6px">Θεώρημα του Holditch</h1><div style="display:flex;align-items:center;gap:34px">'+sv+r'</svg><div style="font-size:32px;line-height:1.7;text-align:left">AP = a, PB = b<br><br>Εμβαδόν ανάμεσα<br>στις δύο καμπύλες:<br><span style="font-size:52px;color:#ffd166">\(\pi ab\)</span></div></div>','Χορδή σταθερού μήκους κινείται μέσα σε καμπύλη και το σημείο P διαγράφει δεύτερη καμπύλη: η διαφορά εμβαδών είναι πab')
st=' '.join(f'{140+105*cos(2*pi*(7*i%17)/17-pi/2):.1f},{140+105*sin(2*pi*(7*i%17)/17-pi/2):.1f}' for i in range(17))
sp=' '.join(f'{140+2.2*exp(0.17*t/10)*cos(t/10):.1f},{140+2.2*exp(0.17*t/10)*sin(t/10):.1f}' for t in range(0,228))
F=[('Αρχιμήδης','σφαίρα σε κύλινδρο',f'<circle cx="140" cy="140" r="90" fill="{b}" fill-opacity="0.35" stroke="{b}" stroke-width="4"/><path d="M50 50V230M230 50V230" stroke="{y}" stroke-width="4"/><ellipse cx="140" cy="50" rx="90" ry="20" fill="none" stroke="{y}" stroke-width="4"/><path d="M50 230A90 20 0 0 0 230 230" fill="none" stroke="{y}" stroke-width="4"/>'),
('Perigal','διαμέριση για το Πυθαγόρειο',f'<rect x="45" y="45" width="190" height="190" fill="{a}" fill-opacity="0.25" stroke="{a}" stroke-width="4"/><path d="M45 {140+95*.55:.1f}L235 {140-95*.55:.1f}M{140-95*.55:.1f} 45L{140+95*.55:.1f} 235" stroke="{a}" stroke-width="4"/>'),
('Gauss','αστέρι με 17 κορυφές',f'<polygon points="{st}" fill="none" stroke="{y}" stroke-width="3"/>'),
('Jakob Bernoulli','λογαριθμική σπείρα',f'<polyline points="{sp}" fill="none" stroke="{g}" stroke-width="5"/>')]
card('33','<h1>Σχήματα που συνδέθηκαν με τάφους μαθηματικών</h1><div style="display:flex;gap:4px">'+''.join(f'<div style="width:285px"><svg width="280" height="280" viewBox="0 0 280 280">{z}</svg><div style="font-size:30px;font-weight:700">{n}</div><div style="font-size:21px;color:#cfe0f2">{t}</div></div>' for n,t,z in F)+'</div>','Σφαίρα σε κύλινδρο (Αρχιμήδης), διαμέριση Perigal, αστέρι με 17 κορυφές (Gauss) και λογαριθμική σπείρα (Bernoulli)')
inv={'a':'A','A':'a','b':'B','B':'b'};dirs={'a':(1,0),'A':(-1,0),'b':(0,-1),'B':(0,1)};col={'a':R_,'A':G_,'b':B_,'B':y}
LEN=[185,92,46];nodes={'':(400,345)};sv=''
lv=['']
for d in range(3):
    nx=[]
    for w in lv:
        for ch in 'aAbB':
            if w and inv[w[-1]]==ch: continue
            X,Y_=nodes[w];q_=(X+dirs[ch][0]*LEN[d],Y_+dirs[ch][1]*LEN[d]);nodes[w+ch]=q_;nx.append(w+ch)
            sv+=f'<line x1="{X}" y1="{Y_}" x2="{q_[0]}" y2="{q_[1]}" stroke="{col[(w+ch)[0]]}" stroke-width="{5-d}"/>'
    lv=nx
assert len(nodes)==1+4+12+36 and len(set(nodes.values()))==len(nodes)
lab=lambda w:''.join(ch if ch in 'ab' else inv[ch]+'⁻¹' for ch in w[::-1])
for w,(X,Y_) in nodes.items():
    sv+=f'<circle cx="{X}" cy="{Y_}" r="{13 if not w else 9-2*len(w)+1}" fill="{y if not w else col[w[0]]}"/>'
    if 0<len(w)<3:
        dx,dy=dirs[w[-1]];v_=dy!=0
        sv+=f'<text x="{X+12}" y="{Y_-10}" fill="#fff" font-size="{26 if len(w)==1 else 19}" font-weight="700" stroke="#12304f" stroke-width="5" paint-order="stroke">{lab(w)}</text>'
sv+='<text x="414" y="334" fill="#fff" font-size="28" font-weight="700" stroke="#12304f" stroke-width="5" paint-order="stroke">1</text>'
card('42','<div style="display:flex;align-items:center;gap:10px"><svg width="800" height="690" viewBox="0 0 800 690">'+sv+f'</svg><div style="width:320px;text-align:left"><h1 style="font-size:36px">Η ελεύθερη ομάδα με γεννήτορες a, b</h1><div class=s>Κάθε κόμβος είναι μια ανηγμένη λέξη. Εδώ φαίνονται οι {len(nodes)} λέξεις με μήκος έως 3.</div></div></div>',f'Δέντρο της ελεύθερης ομάδας με γεννήτορες a και b: οι {len(nodes)} ανηγμένες λέξεις με μήκος έως 3, χωρίς κύκλους')
import json
for k,(h,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
