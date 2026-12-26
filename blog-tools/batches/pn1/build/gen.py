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



from sympy import isprime
# 8 Brun
P=((3,5),(5,7),(11,13));assert all(isprime(p) and isprime(q) and q-p==2 for p,q in P)
card('8','<h1>Άθροισμα αντιστρόφων των δίδυμων πρώτων</h1><div style="display:flex;gap:26px;align-items:center;justify-content:center;margin:20px 0">'+'<div style="font-size:44px">+</div>'.join(f'<div style="border:3px solid {c};border-radius:18px;padding:16px 20px"><div style="font-size:44px">\\(\\dfrac1{{{p}}}+\\dfrac1{{{q}}}\\)</div><div style="color:{c};font-size:28px;margin-top:10px">({p}, {q})</div></div>' for (p,q),c in zip(P,(a,b,bl_,y)))+'<div style="font-size:44px">+ …</div></div><div style="font-size:44px;margin-top:34px">\\(B\\approx1{,}9021605\\)</div><div class=s style="margin-top:22px">Σταθερά του Brun: ο υπολογισμός της αποκάλυψε το σφάλμα του Pentium, 1994</div>','Το άθροισμα (1/3+1/5)+(1/5+1/7)+(1/11+1/13)+… των δίδυμων πρώτων πλησιάζει το 1,9021605')
# 9 πολύγωνα
def pol(cx,n,c,l):
    pp=[(cx+150*math.sin(2*math.pi*k/n),175-150*math.cos(2*math.pi*k/n)) for k in range(n)]
    s=f'<circle cx="{cx}" cy="175" r="150" fill="none" stroke="#4a7096" stroke-width="2"/><polygon points="'+' '.join(f'{p:.2f},{q:.2f}' for p,q in pp)+f'" fill="{c}" fill-opacity=".18" stroke="{c}" stroke-width="4"/>'+dots(pp,6,c)
    assert len(pp)==n
    return s+f'<text x="{cx}" y="385" fill="{c}" font-size="46" text-anchor="middle">{n}</text><text x="{cx}" y="425" fill="#cfe0f2" font-size="26" text-anchor="middle">{l}</text>'
assert [2**2**k+1 for k in range(5)]==[3,5,17,257,65537] and all(isprime(2**2**k+1) for k in range(5))
card('9','<h1>Πρώτοι του Fermat και κατασκευάσιμα πολύγωνα</h1><svg width="1120" height="440" viewBox="0 0 1120 440">'+pol(190,3,a,'τρίγωνο')+pol(560,5,b,'πεντάγωνο')+pol(930,17,y,'17-γωνο')+'</svg><div style="font-size:34px;margin-top:16px">Οι επόμενοι: 257 και 65537 πλευρές</div>','Κανονικό τρίγωνο, πεντάγωνο και 17-γωνο μέσα σε κύκλους· οι επόμενοι πρώτοι του Fermat είναι οι 257 και 65537')
# 12 παλίνδρομος
s='1808010808'*1560+'1';assert len(s)==15601 and s==s[::-1]
bk=lambda c:f'<span style="border:3px solid {c};border-radius:12px;padding:10px 14px;color:{c}">1808010808</span>'
card('12','<h1>Παλίνδρομος πρώτος με 15.601 ψηφία</h1><div style="font-size:36px;margin:40px 0 26px;white-space:nowrap">'+bk(b)+' '+bk(b)+' … '+bk(b)+f' <span style="color:{y};font-size:44px">1</span></div><div style="font-size:34px">το 1808010808 γραμμένο 1.560 φορές και στο τέλος ένα 1</div><div style="font-size:40px;margin-top:40px;color:#ffd166">1560 · 10 + 1 = 15.601</div>','Ο αριθμός που προκύπτει από το 1808010808 γραμμένο 1.560 φορές και ένα 1 στο τέλος, με 15.601 ψηφία')
# 14 κυματιστοί
W=(727,18181,72727);assert all(isprime(n) for n in W)
g=''
for (n,cx,c) in zip(W,(170,530,900),(a,b,y)):
    d=str(n);m=max(d);pp=[(cx+(i-(len(d)-1)/2)*72,(110 if x==m else 230)) for i,x in enumerate(d)]
    g+='<path d="M'+'L'.join(f'{p:.0f} {q}' for p,q in pp)+f'" fill="none" stroke="{c}" stroke-width="5" opacity=".6"/>'
    g+=''.join(f'<circle cx="{p:.0f}" cy="{q}" r="32" fill="{c}"/><text x="{p:.0f}" y="{q+13}" fill="#12304f" font-size="38" font-weight="bold" text-anchor="middle">{x}</text>' for (p,q),x in zip(pp,d))
    g+=f'<text x="{cx}" y="335" fill="#fff" font-size="40" text-anchor="middle">{n}</text>'
card('14','<h1>Κυματιστοί πρώτοι αριθμοί</h1><svg width="1100" height="350" viewBox="0 0 1100 350">'+g+'</svg><div class=s style="margin-top:20px">Δύο ψηφία που εναλλάσσονται: πάνω, κάτω, πάνω, κάτω…</div>','Τρεις κυματιστοί πρώτοι αριθμοί, 727, 18181 και 72727, με τα ψηφία τους σε εναλλασσόμενα ύψη')

# 18 πιθανοί πρώτοι
r=8177207/339333;assert 24<r<24.2
Hh=400;h1=Hh/r
g=f'<path d="M150 450H950" stroke="#cfe0f2" stroke-width="3"/><rect x="250" y="{450-h1:.1f}" width="170" height="{h1:.1f}" fill="{a}"/><rect x="660" y="{450-Hh}" width="170" height="{Hh}" fill="{b}"/>'
g+=f'<text x="335" y="{450-h1-18:.0f}" fill="{a}" font-size="34" text-anchor="middle">339.333 ψηφία</text><text x="745" y="36" fill="{b}" font-size="34" text-anchor="middle">8.177.207 ψηφία</text><text x="335" y="490" fill="#fff" font-size="28" text-anchor="middle">Δεκέμβριος 2006</text><text x="745" y="490" fill="#fff" font-size="28" text-anchor="middle">Μάιος 2021</text>'
card('18','<h1 style="margin-bottom:14px">Οι μεγαλύτεροι γνωστοί πιθανοί πρώτοι</h1><svg width="1100" height="505" viewBox="0 0 1100 505">'+g+'</svg><div class=s>Περίπου 24 φορές περισσότερα ψηφία</div>','Ραβδόγραμμα: ο μεγαλύτερος γνωστός πιθανός πρώτος είχε 339.333 ψηφία το 2006 και 8.177.207 ψηφία το 2021')
# 19 πλέγμα
N='3139971973786634711391448651577269485891759419122938744591877656925789747974914319422889611373939731'
G=[N[10*i:10*i+10] for i in range(10)];ln=G+[''.join(x[j] for x in G) for j in range(10)]+[''.join(G[i][i] for i in range(10)),''.join(G[i][9-i] for i in range(10))]
assert len(N)==100 and isprime(int(N)) and isprime(int(N[::-1])) and len(set(ln))==22 and all(isprime(int(x)) and isprime(int(x[::-1])) for x in ln)
u=54;g=''
for i in range(10):
    for j in range(10):
        f=y if i==j else (b if i+j==9 else 'none');g+=f'<rect x="{3+j*u}" y="{3+i*u}" width="{u}" height="{u}" fill="{f}" fill-opacity="{1 if f!="none" else 0}" stroke="#6d8fb0" stroke-width="2"/><text x="{3+j*u+u/2}" y="{3+i*u+38}" fill="{"#12304f" if f!="none" else "#fff"}" font-size="32" text-anchor="middle">{G[i][j]}</text>'
card('19',f'<div style="display:flex;gap:50px;align-items:center"><svg width="{10*u+6}" height="{10*u+6}">{g}</svg><div style="width:440px;text-align:left"><h1 style="font-size:36px">22 δεκαψήφιοι πρώτοι σε ένα πλέγμα</h1><div style="font-size:30px;line-height:1.6">10 γραμμές<br>10 στήλες<br>2 διαγώνιοι</div><div class=s style="margin-top:24px">Μένουν όλοι πρώτοι και όταν διαβαστούν ανάποδα</div></div></div>','Πλέγμα 10×10 με τα ψηφία του 100ψήφιου αριθμού· γραμμές, στήλες και διαγώνιοι δίνουν 22 αντιστρέψιμους πρώτους')
# 29 Noll-Nickel
dg=lambda p:int(p*math.log10(2))+1
assert [dg(p) for p in (11213,19937,21701,23209)]==[3376,6002,6533,6987]
R=(('1963','\\(2^{11213}-1\\)','3.376'),('1971','\\(2^{19937}-1\\)','6.002'),('1978','\\(2^{21701}-1\\)','6.533'))
card('29','<h1>Ο μεγαλύτερος γνωστός πρώτος αριθμός</h1><table style="font-size:40px"><tr><th>Έτος</th><th>Αριθμός</th><th>Ψηφία</th></tr>'+''.join(f'<tr style="color:{y if k==2 else "#fff"}"><td>{p}</td><td>{q}</td><td>{z}</td></tr>' for k,(p,q,z) in enumerate(R))+'</table><div class=s style="margin-top:30px">Το ρεκόρ του 1978 ανήκει στους Curt Noll και Laura Nickel, 18 ετών</div>','Πίνακας με τους μεγαλύτερους γνωστούς πρώτους: 2^11213−1 (1963), 2^19937−1 (1971) και 2^21701−1 (1978) με 6.533 ψηφία')

import json
for k,(h_,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h_)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
