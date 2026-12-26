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

# 11 Yablo
rows=''.join(f'<div style="font-size:38px;margin:13px 0;text-align:left">\\(S_{n}\\): για κάθε \\(k&gt;{n}\\), η \\(S_k\\) είναι ψευδής</div>' for n in range(1,5))
card('11','<h1>Το παράδοξο του Yablo</h1><div style="display:inline-block;margin:10px auto">'+rows+'<div style="font-size:38px;margin:4px 0;text-align:left">\\(\\vdots\\)</div></div><div class=s>Κάθε πρόταση μιλά μόνο για τις επόμενές της, ποτέ για τον εαυτό της</div>','Οι προτάσεις του Yablo: η Sₙ λέει ότι για κάθε k > n η πρόταση S_k είναι ψευδής')
# 21 Carroll
assert 2*(1-1)==0==5*(1-1) and 2*(1+1)==4
card('21','<h1>«2 × 2 = 5»: Πού είναι το λάθος;</h1><div style="font-size:38px;line-height:1.2">\\(\\begin{aligned}x&=1,\\quad y=1\\\\[6pt]2(x^2-y^2)&=0,\\quad 5(x-y)=0\\\\[6pt]2(x^2-y^2)&=5(x-y)\\\\[6pt]2(x+y)&=5\\\\[6pt]2\\times2&=5\\end{aligned}\\)</div>','Ο συλλογισμός του Lewis Carroll: με x = y = 1, από 2(x² − y²) = 5(x − y) καταλήγει στο 2 × 2 = 5')
# 23 τεστ
TP,FP,FN,TN=8,18,2,72;assert TP+FP+FN+TN==100 and TP+FN==10 and abs(TP/(TP+FN)-.8)<1e-9 and abs(TN/(TN+FP)-.8)<1e-9
cols=['#ff7043']*TP+['#ffd166']*FP+['#ce93d8']*FN+['#4a7096']*TN
g=''
for i,c in enumerate(cols):
    r,k=divmod(i,10);cx,cy=40+k*52,34+r*52
    g+=f'<circle cx="{cx}" cy="{cy-11}" r="9" fill="{c}"/><path d="M{cx-14} {cy+20}q0 -20 14 -20t14 20z" fill="{c}"/>'
lg=''.join(f'<rect x="600" y="{y0}" width="34" height="34" rx="6" fill="{c}"/><text x="652" y="{y0+27}" fill="#fff" font-size="30">{t}</text>' for y0,c,t in ((120,'#ff7043',f'{TP} άρρωστοι με θετικό τεστ'),(195,'#ffd166',f'{FP} υγιείς με θετικό τεστ'),(270,'#ce93d8',f'{FN} άρρωστοι με αρνητικό τεστ'),(345,'#4a7096',f'{TN} υγιείς με αρνητικό τεστ')))
card('23','<h1>100 άνθρωποι, τεστ με ακρίβεια 80%</h1><svg width="1130" height="540" viewBox="0 0 1130 540">'+g+lg+'</svg>',f'100 άνθρωποι: {TP} άρρωστοι και {FP} υγιείς με θετικό τεστ, {FN} άρρωστοι και {TN} υγιείς με αρνητικό')
# 25 φελλός
t=math.radians(30);bx,by=560,330;L=250;ax,ay=bx-L*math.sin(t),by-L*math.cos(t)
g=f'<defs><marker id="m" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="#ff7043"/></marker></defs>'
g+=f'<path d="M{ax-70:.0f} {ay:.0f}H{ax+30:.0f}" stroke="#cfe0f0" stroke-width="8"/><path d="M{ax:.1f} {ay:.1f}V{ay+215:.0f}" stroke="#cfe0f0" stroke-width="2" stroke-dasharray="9 9"/>'
g+='<path d="M720 60H590q-24 0 -24 24V120H606V100H720Z" fill="#cfe0f0"/>'
g+='<path d="M572 120H604V322C604 352 590 372 566 384C536 400 508 440 488 520H458C474 436 500 392 540 370C560 360 572 346 572 326Z" fill="#4fc3f7" fill-opacity="0.75"/>'
g+=f'<path d="M{ax:.1f} {ay:.1f}L{bx} {by}" stroke="#fff" stroke-width="4"/><circle cx="{bx}" cy="{by}" r="34" fill="#d7a86e" stroke="#fff" stroke-width="3"/>'
g+=f'<path d="M{ax:.1f} {ay+110:.1f}A110 110 0 0 0 {ax+110*math.sin(t):.1f} {ay+110*math.cos(t):.1f}" fill="none" stroke="{y}" stroke-width="3"/><text x="{ax+16:.0f}" y="{ay+150:.0f}" fill="{y}" font-size="28">30°</text>'
g+='<text x="735" y="92" fill="#fff" font-size="30">βρύση</text><text x="290" y="230" fill="#fff" font-size="30">κλωστή</text><text x="300" y="384" fill="#fff" font-size="30">μπάλα φελλού</text>'
g+='<path d="M560 330H680" stroke="#ff7043" stroke-width="6" marker-end="url(#m)"/><text x="715" y="340" fill="#ff7043" font-size="30">το νερό σπρώχνει τη μπάλα</text><text x="520" y="500" fill="#4fc3f7" font-size="30">το νερό φεύγει λοξά</text>'
card('25','<h1>Η μπάλα μένει μέσα στη ροή</h1><svg width="1130" height="540" viewBox="0 0 1130 540">'+g+'</svg>','Βρύση με κατακόρυφη ροή και μπάλα φελλού σε κλωστή με κλίση 30°· το νερό φεύγει λοξά και σπρώχνει τη μπάλα στη ροή')
# 27 πολύγωνα ίσης περιμέτρου
per=330;X0=[95,265,430,595,770,985];g=''
for cx,n in zip(X0,(3,4,5,6,12,0)):
    r=per/(2*n*math.sin(math.pi/n)) if n else per/(2*math.pi)
    if n:
        p=[(r*math.sin(2*math.pi*k/n+(math.pi/n if n%2==0 else 0)),-r*math.cos(2*math.pi*k/n+(math.pi/n if n%2==0 else 0))) for k in range(n)]
        assert abs(sum(math.dist(p[k],p[(k+1)%n]) for k in range(n))-per)<1e-6
        g+='<polygon points="'+' '.join(f'{cx+a:.1f},{130+b:.1f}' for a,b in p)+f'" fill="{y}" fill-opacity="0.2" stroke="{y}" stroke-width="5"/>'
    else: g+=f'<circle cx="{cx}" cy="130" r="{r:.1f}" fill="#4fc3f7" fill-opacity="0.2" stroke="#4fc3f7" stroke-width="5"/>'
    g+=f'<text x="{cx}" y="245" fill="#cfe0f0" font-size="28" text-anchor="middle">{"n = "+str(n) if n else "κύκλος"}</text>'
g+='<text x="878" y="142" fill="#fff" font-size="44" text-anchor="middle">…</text>'
card('27','<h1>Ο ίδιος σπάγκος, όλο και περισσότερες πλευρές</h1><svg width="1100" height="270" viewBox="0 0 1100 270">'+g+'</svg><div class=s>Όλα τα σχήματα έχουν την ίδια περίμετρο</div>','Κανονικά πολύγωνα με 3, 4, 5, 6 και 12 πλευρές και ένας κύκλος, όλα με την ίδια περίμετρο')
# 33 ζώνη
h=5/(2*math.pi);assert abs(h-.7958)<1e-4
def ball(cx,r,c,l):
    return f'<circle cx="{cx}" cy="190" r="{r}" fill="{c}"/><circle cx="{cx}" cy="190" r="{r+26}" fill="none" stroke="{y}" stroke-width="6"/><path d="M{cx+r} 190H{cx+r+26}" stroke="#fff" stroke-width="5"/><text x="{cx+r+44}" y="200" fill="#fff" font-size="32">0,80 m</text><text x="{cx}" y="400" fill="#fff" font-size="32" text-anchor="middle">{l}</text>'
card('33','<h1>Ζώνη μακρύτερη κατά 5 μέτρα</h1><svg width="1100" height="420" viewBox="0 0 1100 420">'+ball(270,140,'#2e7d9a','Γη')+ball(780,55,'#e07b39','μπάλα του μπάσκετ')+'</svg><div class=s>Το κενό είναι 5/(2π) ≈ 0,80 m και στις δύο περιπτώσεις (όχι σε κλίμακα)</div>','Ζώνη γύρω από τη Γη και γύρω από μια μπάλα του μπάσκετ: το κενό είναι και στις δύο περίπου 0,80 μέτρα')

# 4 σκακιέρα 8x8 -> 5x13
Q=((8,3),)
def pg(P,c,ox,oy,u): return '<polygon points="'+' '.join(f'{ox+a*u:.2f},{oy+b*u:.2f}' for a,b in P)+f'" fill="{c}" stroke="#12304f" stroke-width="3"/>'
def area(P): return abs(sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))))/2
c1,c2,c3,c4='#ffb74d','#ff7043','#26a69a','#7986cb'
SQ=[([(0,0),(8,0),(0,3)],c1),([(8,0),(8,3),(0,3)],c2),([(0,3),(5,3),(3,8),(0,8)],c3),([(5,3),(8,3),(8,8),(3,8)],c4)]
RE=[([(0,0),(8,0),(8,3)],c1),([(5,5),(13,5),(5,2)],c2),([(0,0),(5,2),(5,5),(0,5)],c3),([(8,0),(13,0),(13,5),(8,3)],c4)]
side=lambda P:sorted(round(math.dist(P[i],P[(i+1)%len(P)]),9) for i in range(len(P)))
for (p,_),(q,_) in zip(SQ,RE): assert area(p)==area(q) and side(p)==side(q),(area(p),area(q))
assert sum(area(p) for p,_ in SQ)==64 and sum(area(p) for p,_ in RE)==64
u=46;g=f'<rect x="440" y="110" width="{13*u}" height="{5*u}" fill="#fff"/>'+''.join(pg(P,c,20,40,u) for P,c in SQ)+''.join(pg(P,c,440,110,u) for P,c in RE)
g+=f'<text x="{20+4*u}" y="450" fill="#fff" font-size="32" text-anchor="middle">8 × 8 = 64</text><text x="{440+6.5*u}" y="450" fill="#fff" font-size="32" text-anchor="middle">5 × 13 = 65;</text>'
card('4','<h1>Τα ίδια τέσσερα κομμάτια</h1><svg width="1060" height="470" viewBox="0 0 1060 470">'+g+'</svg>','Τετράγωνο 8 × 8 κομμένο σε τέσσερα κομμάτια που σχεδόν καλύπτουν ορθογώνιο 5 × 13· μένει ένα λεπτό λευκό κενό στη διαγώνιο')
# 9 Tristram Shandy
g='';
for k,n in enumerate((1,2,3,4,365)):
    cx=110+k*200+(40 if k==4 else 0)
    g+=f'<rect x="{cx-85}" y="20" width="170" height="80" rx="12" fill="#4fc3f7"/><text x="{cx}" y="71" fill="#12304f" font-size="30" font-weight="bold" text-anchor="middle">έτος {n}</text><path d="M{cx} 110V185" stroke="#fff" stroke-width="4"/><path d="M{cx-11} 180H{cx+11}L{cx} 200Z" fill="#fff"/><rect x="{cx-85}" y="210" width="170" height="80" rx="12" fill="{y}"/><text x="{cx}" y="261" fill="#12304f" font-size="26" font-weight="bold" text-anchor="middle">ημέρα {n}</text>'
g+='<text x="822" y="165" fill="#fff" font-size="44" text-anchor="middle">…</text><text x="1085" y="165" fill="#fff" font-size="44" text-anchor="middle">…</text>'
card('9','<h1>Ένας χρόνος γράψιμο για κάθε ημέρα</h1><svg width="1130" height="310" viewBox="0 0 1130 310">'+g+'</svg><div class=s>Στο έτος n γράφει για την ημέρα n: κάθε ημέρα έχει τη σειρά της</div>','Αντιστοιχία ετών και ημερών: στο έτος 1 γράφει για την ημέρα 1, στο έτος 2 για την ημέρα 2, στο έτος 365 για την ημέρα 365')
# 10 0,999...
L=1040;x0=45;g='';p=0
for k,c in ((1,'#26a69a'),(2,'#ff7043'),(3,'#ce93d8')):
    w=9*10**-k*L;g+=f'<rect x="{x0+p:.2f}" y="60" width="{w:.2f}" height="90" fill="{c}"/>';p+=w
assert abs(p/L-.999)<1e-9
g+=f'<rect x="{x0}" y="60" width="{L}" height="90" fill="none" stroke="#fff" stroke-width="3"/><text x="{x0+.45*L}" y="118" fill="#12304f" font-size="40" font-weight="bold" text-anchor="middle">0,9</text><text x="{x0+.945*L:.0f}" y="116" fill="#12304f" font-size="29" font-weight="bold" text-anchor="middle">0,09</text><text x="{x0}" y="185" fill="#fff" font-size="28" text-anchor="middle">0</text><text x="{x0+L}" y="185" fill="#fff" font-size="28" text-anchor="middle">1</text>'
card('10','<h1>0,999… = 1</h1><svg width="1130" height="200" viewBox="0 0 1130 200">'+g+'</svg><div style="font-size:38px;margin-top:18px">\\(\\displaystyle 0{,}9+0{,}09+0{,}009+\\cdots=\\frac{0{,}9}{1-0{,}1}=1\\)</div>','Το διάστημα από 0 έως 1 χωρισμένο στα μέρη 0,9, 0,09, 0,009 κ.λπ. και το άθροισμα της γεωμετρικής σειράς')
# 12 Ulam
from sympy import isprime
N=121;x=yy=0;dx,dy=1,0;st=1;n=1;pt={}
pt[(0,0)]=1
while n<N*N:
    for _ in range(2):
        for _ in range(st):
            x+=dx;yy+=dy;n+=1;pt[(x,yy)]=n
            if n==N*N: break
        dx,dy=dy,-dx
        if n==N*N: break
    st+=1
assert pt[(1,0)]==2 and pt[(1,-1)]==3 and pt[(0,-1)]==4 and pt[(-1,1)]==7 and pt[(1,1)]==9 and len(pt)==N*N
q=4.7;R=(N//2)*q+q;pr=[(a,b) for (a,b),v in pt.items() if isprime(v)]
g=''.join(f'<rect x="{R+a*q-1.9:.1f}" y="{R+b*q-1.9:.1f}" width="3.8" height="3.8" fill="{"#ffd166"}"/>' for a,b in pr)
card('12',f'<div style="font-size:36px;color:#ffd166;font-weight:bold;margin-bottom:12px">Σπείρα του Ulam: οι πρώτοι έως το 14.641</div><svg width="{2*R:.0f}" height="{2*R:.0f}">'+g+'</svg>',f'Η σπείρα του Ulam για τους αριθμούς 1 έως 14641: οι πρώτοι, με κίτρινα τετραγωνάκια, σχηματίζουν διαγώνιες γραμμές')
assert N*N==14641

# 34 Condorcet
prefs=[('X','Y','Z'),('Y','Z','X'),('Z','X','Y')]
for u_,v_ in (('X','Y'),('Y','Z'),('Z','X')): assert sum(p.index(u_)<p.index(v_) for p in prefs)==2
g='<defs><marker id="n" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="#fff"/></marker></defs>'
V={'X':(850,70),'Y':(1010,330),'Z':(690,330)}
for u_,v_ in ('XY','YZ','ZX'):
    (p1,p2),(q1,q2)=V[u_],V[v_];d=math.dist(V[u_],V[v_]);e1,e2=(q1-p1)/d,(q2-p2)/d
    g+=f'<path d="M{p1+e1*52:.1f} {p2+e2*52:.1f}L{q1-e1*58:.1f} {q2-e2*58:.1f}" stroke="#fff" stroke-width="6" marker-end="url(#n)"/>'
for k,(p1,p2) in V.items(): g+=f'<circle cx="{p1}" cy="{p2}" r="42" fill="{y}"/><text x="{p1}" y="{p2+14}" fill="#12304f" font-size="40" font-weight="bold" text-anchor="middle">{k}</text>'
for k,p in enumerate(prefs): g+=f'<text x="30" y="{120+k*95}" fill="#cfe0f0" font-size="30">Ομάδα {k+1}:</text><text x="215" y="{122+k*95}" fill="#fff" font-size="36" font-weight="bold">{" &gt; ".join(p)}</text>'
card('34','<h1>Κύκλος προτιμήσεων</h1><svg width="1110" height="390" viewBox="0 0 1110 390">'+g+'</svg><div class=s>Κάθε βέλος: τα 2/3 των ψηφοφόρων προτιμούν τον πρώτο από τον δεύτερο</div>','Τρεις ισάριθμες ομάδες με κατατάξεις X > Y > Z, Y > Z > X, Z > X > Y και ο κύκλος X → Y → Z → X')
# 37 Hilbert
X=lambda r:75+(r-1)*140
g='<defs><marker id="n2" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="#4fc3f7"/></marker></defs>'
for r in range(1,9):
    g+=f'<rect x="{X(r)-52}" y="20" width="104" height="74" rx="8" fill="#4a7096"/><text x="{X(r)}" y="69" fill="#fff" font-size="32" text-anchor="middle">{r}</text>'
    odd=r%2;g+=f'<rect x="{X(r)-52}" y="270" width="104" height="74" rx="8" fill="{y if odd else "#4fc3f7"}"/><text x="{X(r)}" y="319" fill="#12304f" font-size="32" font-weight="bold" text-anchor="middle">{r}</text>'
    if 2*r<=8: g+=f'<path d="M{X(r)} 100L{X(2*r)-(12 if r>1 else 8)} 262" stroke="#4fc3f7" stroke-width="5" marker-end="url(#n2)"/>'
card('37','<h1>Από το δωμάτιο n στο δωμάτιο 2n</h1><svg width="1130" height="360" viewBox="0 0 1130 360">'+g+'</svg><div class=s><span style="color:#4fc3f7">■</span> παλιοί πελάτες &#160;&#160; <span style="color:#ffd166">■</span> ελεύθερα για τους νέους: 1, 3, 5, 7, …</div>','Δωμάτια 1 έως 8: οι πελάτες των 1, 2, 3, 4 πηγαίνουν στα 2, 4, 6, 8 και τα μονά δωμάτια μένουν ελεύθερα')
# 38 Επιμενίδης
bx_=lambda t,c:f'<div style="border:3px solid {c};border-radius:12px;padding:12px 16px;margin:10px 0;font-size:27px">{t}</div>'
card('38','<h1>«Όλοι οι Κρήτες είναι ψεύτες», λέει ένας Κρητικός</h1><div style="display:flex;gap:50px;width:1100px"><div style="flex:1">'+bx_('<b>Αν είναι αλήθεια…</b>','#ff7043')+'↓'+bx_('ψεύτης είναι και ο ίδιος','#ff7043')+'↓'+bx_('άρα αυτό που λέει είναι ψέμα: <b>αντίφαση</b>','#ff7043')+'</div><div style="flex:1">'+bx_('<b>Αν είναι ψέμα…</b>','#26a69a')+'↓'+bx_('κάποιος Κρητικός δεν είναι ψεύτης','#26a69a')+'↓'+bx_('δεν χρειάζεται να είναι ο ίδιος: <b>καμία αντίφαση</b>','#26a69a')+'</div></div>','Οι δύο περιπτώσεις για τη φράση του Επιμενίδη: αν είναι αλήθεια προκύπτει αντίφαση, αν είναι ψέμα δεν προκύπτει')
# 43 Polchinski
g='<defs><marker id="p1" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="#fff"/></marker><marker id="p2" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="#ffd166"/></marker></defs>'
g+='<rect x="30" y="20" width="1070" height="440" rx="18" fill="#1b6b4a" stroke="#8d5a34" stroke-width="14"/>'
g+='<path d="M110 240H500" stroke="#fff" stroke-width="6" marker-end="url(#p1)"/><path d="M560 240H930" stroke="#fff" stroke-width="4" stroke-dasharray="14 12"/><path d="M550 215L690 95" stroke="#fff" stroke-width="6" marker-end="url(#p1)"/>'
g+='<path d="M430 392L508 272" stroke="#ffd166" stroke-width="6" marker-end="url(#p2)"/>'
g+='<circle cx="985" cy="240" r="46" fill="#0d1b2a" stroke="#4fc3f7" stroke-width="8"/><circle cx="405" cy="415" r="34" fill="#0d1b2a" stroke="#4fc3f7" stroke-width="8"/>'
g+='<circle cx="110" cy="240" r="24" fill="#fff"/><circle cx="532" cy="240" r="24" fill="#fff"/><circle cx="494" cy="288" r="0"/>'
g+='<text x="985" y="318" fill="#4fc3f7" font-size="28" text-anchor="middle">είσοδος</text><text x="455" y="428" fill="#4fc3f7" font-size="28">έξοδος, στο παρελθόν</text><text x="100" y="200" fill="#fff" font-size="28">η μπάλα ξεκινά</text><text x="560" y="300" fill="#ffd166" font-size="28">τη χτυπά ο εαυτός της</text><text x="705" y="92" fill="#fff" font-size="28">αλλάζει πορεία</text>'
card('43','<h1>Το παράδοξο του Polchinski</h1><svg width="1130" height="480" viewBox="0 0 1130 480">'+g+'</svg><div class=s>Αν εκτραπεί, δεν μπαίνει ποτέ στη σκουληκότρυπα. Ποιος τη χτύπησε τότε;</div>','Μπιλιάρδο με σκουληκότρυπα: η μπάλα πηγαίνει προς την είσοδο, αλλά την εκτρέπει ο εαυτός της που βγήκε από την έξοδο στο παρελθόν')
import json
for k,(h_,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h_)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
