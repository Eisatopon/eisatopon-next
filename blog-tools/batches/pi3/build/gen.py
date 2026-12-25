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

mp.dps=30
def g(lam,N=60):
    t=mpf(4)
    for n in range(1,N):
        t+=(1/(n+lam)-mpf(4)/(2*n+1))*mp.rf(mpf((2*n+1)**2)/(4*(n+lam))-n,n-1)/mp.factorial(n)
    return t
r=g(mpf(10));print(r);assert abs(r-mp.pi)<1e-9
card('38',r"""<h1>Η σειρά των Saha και Sinha για το π (2024)</h1><div style="font-size:35px">\(\displaystyle\pi=4+\sum_{n=1}^{\infty}\frac1{n!}\left(\frac1{n+\lambda}-\frac4{2n+1}\right)\left(\frac{(2n+1)^2}{4(n+\lambda)}-n\right)_{n-1}\)</div><div style="font-size:30px;margin-top:54px">\((a)_m=a(a+1)\cdots(a+m-1)\)</div><div class=s style="margin-top:22px">Ο λ είναι παράμετρος που την επιλέγουμε εμείς</div>""",'Ο τύπος των Saha και Sinha για το π με την παράμετρο λ')

mp.dps=140;D=mp.nstr(mp.pi,130).replace('.','')[1:];assert D.index('0')==31
hl=lambda t:f'<span style="color:{y};font-weight:700">{t}</span>'
card('0','<h1>Μηδενικά στα δεκαδικά ψηφία του π</h1><div style="font:42px DejaVu Sans Mono">3,'+D[:31]+hl('0')+D[32:36]+'…</div><div class=s style="margin:12px 0 56px">Το πρώτο 0 είναι στην 32η θέση</div><div style="font:42px DejaVu Sans Mono">…87565581'+hl('00000000')+'12202360…</div><div class=s style="margin-top:12px">Οκτώ συνεχόμενα μηδενικά από τη θέση 172.330.850</div>','Το πρώτο 0 στα δεκαδικά του π στη θέση 32 και τα οκτώ συνεχόμενα μηδενικά από τη θέση 172.330.850')
cnt=[D[:100].count(str(d)) for d in range(10)];assert sum(cnt)==100
card('3','<h1>Τα πρώτα 100 δεκαδικά ψηφία του π</h1><div style="font:40px DejaVu Sans Mono;color:#7fe0c3;line-height:1.5">'+'<br>'.join(' '.join(D[i+j:i+j+5] for j in range(0,25,5)) for i in range(0,100,25))+'</div><table style="font-size:32px;margin-top:40px"><tr><th>Ψηφίο</th>'+''.join(f'<td>{d}</td>' for d in range(10))+'</tr><tr><th>Φορές</th>'+''.join(f'<td>{c}</td>' for c in cnt)+'</tr></table>','Τα πρώτα 100 δεκαδικά ψηφία του π και πόσες φορές εμφανίζεται το καθένα από τα ψηφία 0 έως 9')
card('4',r'<h1>Περιφέρεια του μοναδιαίου κύκλου</h1><div style="display:flex;align-items:center;gap:80px"><svg width="460" height="460" viewBox="0 0 460 460"><circle cx="230" cy="230" r="185" fill="none" stroke="'+b+'" stroke-width="7"/><line x1="230" y1="230" x2="415" y2="230" stroke="'+y+'" stroke-width="6"/><circle cx="230" cy="230" r="7" fill="#fff"/><text x="322" y="214" fill="'+y+r'" font-size="38" text-anchor="middle">r = 1</text></svg><div style="font-size:48px;line-height:1.9">\(L=2\pi r=2\pi\)<br>\(\approx 6{,}283185\ldots\)<br><span style="font-size:36px;color:#ffd166">άρρητος αριθμός</span></div></div>','Κύκλος ακτίνας 1 με περιφέρεια L = 2π ≈ 6,283185…, άρρητος αριθμός')
v=mp.cbrt(31);assert mp.nstr(v,9)=='3.14138065'
card('8',r'<h1>Η κυβική ρίζα του 31 και το π</h1><div style="font-size:96px">\(\sqrt[3]{31}\approx\pi\)</div><div style="font:44px DejaVu Sans Mono;margin-top:50px;line-height:1.6">³√31 = <span style="color:#7fe0c3">3,141</span>380…<br>&#160;&#160;π&#160;&#160;= <span style="color:#7fe0c3">3,141</span>592…</div>','Η κυβική ρίζα του 31 είναι 3,141380… και το π 3,141592…: συμφωνούν στα τρία πρώτα δεκαδικά')
import json
for k,(h,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
