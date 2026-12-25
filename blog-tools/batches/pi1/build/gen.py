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

mp.dps=1200
P=mp.nstr(mp.pi,1100).replace('.','');D=P[1:]   # δεκαδικά
i=D.index('999999');assert i==761
hl=lambda s:f'<span style="color:{a};font-weight:700">{s}</span>'
card('4','<h1>Έξι συνεχόμενα 9 στα δεκαδικά του π</h1><div style="font:46px DejaVu Sans Mono">3,'+D[:20]+' …</div><div style="font:46px DejaVu Sans Mono;margin:44px 0">… '+D[i-11:i]+hl(D[i:i+6])+D[i+6:i+17]+' …</div><div class=s>Η εξάδα αρχίζει στο 762ο δεκαδικό ψηφίο</div>','Τα πρώτα 20 δεκαδικά του π και το τμήμα …51870721134 999999 83729780499…, με τα έξι εννιάρια που αρχίζουν στο 762ο δεκαδικό')
card('2','<h1>Προσεγγίσεις του π με εννέα ψηφία</h1><div style="font-size:230px;color:#ffd166;line-height:1.15">π</div><div style="font-size:74px;font-weight:700">'+' '.join(f'<span style="color:{c}">{n}</span>' for n,c in zip(range(1,10),[a,b,g,y]*3))+'</div><div class=s style="margin-top:34px">Κάθε ψηφίο από το 1 έως το 9 χρησιμοποιείται ακριβώς μία φορά</div>','Το σύμβολο π και τα ψηφία 1 έως 9: κάθε ψηφίο χρησιμοποιείται ακριβώς μία φορά')
mp.dps=60
cf=3+1/(7+1/(15+1/(1+mpf(1)/292)));assert abs(cf-mp.pi)<1e-8
def N_(e):
    z=0.0;n=0
    while z<=2: z=z*z+0.25+e;n+=1
    return n
assert abs(N_(1e-10)*1e-5-math.pi)<1e-3
card('16',r"""<h1>Πέντε εμφανίσεις του π</h1><table style="font-size:29px"><tr><td style="text-align:left">Σχετικά πρώτοι ακέραιοι</td><td>\(P=\dfrac{6}{\pi^2}\)</td></tr><tr><td style="text-align:left">Σύνολο Mandelbrot</td><td>\(N(\varepsilon)\,\sqrt{\varepsilon}\to\pi\) &#160;για&#160; \(c=\tfrac14+\varepsilon\)</td></tr><tr><td style="text-align:left">Σειρά του Ramanujan</td><td>\(\dfrac1\pi=\dfrac{2\sqrt2}{9801}\displaystyle\sum_{n=0}^{\infty}\dfrac{(4n)!\,(1103+26390n)}{(n!)^4\,396^{4n}}\)</td></tr><tr><td style="text-align:left">Ρητές προσεγγίσεις</td><td>\(\pi=3+\cfrac{1}{7+\cfrac{1}{15+\cfrac{1}{1+\cdots}}}\)</td></tr><tr><td style="text-align:left">Γινόμενο του Euler</td><td>\(\displaystyle\prod_{p}\left(1-\dfrac1{p^2}\right)^{-1}=\dfrac{\pi^2}{6}\)</td></tr></table>""",'Πίνακας με πέντε εμφανίσεις του π: σχετικά πρώτοι, σύνολο Mandelbrot, σειρά Ramanujan, ρητές προσεγγίσεις και γινόμενο Euler')
import sympy
pr=list(sympy.primerange(3,40))[:7]
card('21',r'<h1>Το π και οι περιττοί πρώτοι αριθμοί</h1><div style="font-size:44px;font-weight:700;margin-bottom:34px">'+' → '.join(f'<span style="color:{b if p%4==1 else a}">{p}</span>' for p in pr)+r' → … → <span style="color:#ffd166">π</span></div><div style="font-size:34px">\(\dfrac2\pi=\left(1-\dfrac13\right)\left(1+\dfrac15\right)\left(1-\dfrac17\right)\left(1-\dfrac1{11}\right)\left(1+\dfrac1{13}\right)\cdots\)</div>'+f'<div class=s style="margin-top:40px"><span style="color:{b}">p = 4k + 1: πρόσημο +</span> &#160;&#160;&#160; <span style="color:{a}">p = 4k + 3: πρόσημο −</span></div>','Οι περιττοί πρώτοι 3, 5, 7, 11, 13, 17, 19 και το γινόμενο που δίνει το 2/π, με πρόσημο + για 4k+1 και − για 4k+3')
f=int(mp.floor((mp.pi-3)*mpf(16)**44));hx=f'{f:044X}';assert hx.startswith('243F6A8885A308D313198A2E03707344')
card('29',r'<h1>Ο τύπος BBP</h1><div class=m>\(\displaystyle\pi=\sum_{k=0}^{\infty}\frac1{16^k}\left(\frac4{8k+1}-\frac2{8k+4}-\frac1{8k+5}-\frac1{8k+6}\right)\)</div><div style="font:32px DejaVu Sans Mono;margin-top:36px;line-height:1.7">π = 3.'+hx[:16]+'<br>&#160;&#160;&#160;&#160;&#160;&#160;'+hx[16:32]+'…</div><div class=s style="margin-top:24px">Τα πρώτα 32 δεκαεξαδικά ψηφία του π</div>','Ο τύπος Bailey–Borwein–Plouffe και τα πρώτα 32 δεκαεξαδικά ψηφία του π: 3.243F6A8885A308D3…')
v=mpf(2)**(mpf(5)**mpf('0.4'))-mpf('0.6')-(mpf('0.3')**9/7)**(mpf('0.8')**mpf('0.1'));assert abs(v-mp.pi)<1e-10
assert 9**(4**42)>0 if False else 3**(2**85) if False else (2*4**42==2**85)
card('30',r'<h1>Με τα ψηφία 1 έως 9 από μία φορά</h1><div style="font-size:50px">\(\pi\approx 2^{5^{0{,}4}}-0{,}6-\left(\dfrac{0{,}3^9}{7}\right)^{0{,}8^{0{,}1}}\)</div><div style="font-size:50px;margin-top:50px">\(e\approx\left(1+9^{-4^{7\cdot 6}}\right)^{3^{2^{85}}}\)</div>','Δύο τύποι με τα ψηφία 1 έως 9 από μία φορά: ο ένας προσεγγίζει το π και ο άλλος το e')
mp.dps=50010;DD=mp.nstr(mp.pi,50000).replace('.','')[1:];mp.dps=60
assert DD[:18]=='141592653589793238';q=DD.index('88419');assert q==33 and 141592+653589+793238==1588419
m6=lambda s,c:f'<span style="color:{c};font-weight:700">{s}</span>'
card('36','<h1>Τρεις εξάδες του π και το άθροισμά τους</h1><div style="font:44px DejaVu Sans Mono;margin-bottom:34px">3,'+m6(DD[:6],a)+' '+m6(DD[6:12],b)+' '+m6(DD[12:18],g)+'</div><div style="font:46px DejaVu Sans Mono">'+m6(DD[:6],a)+' + '+m6(DD[6:12],b)+' + '+m6(DD[12:18],g)+'<br>= 15'+m6('88419',y)+'</div><div style="font:40px DejaVu Sans Mono;margin-top:40px">… '+DD[18:33]+m6(DD[33:38],y)+DD[38:44]+' …</div><div class=s style="margin-top:16px">Το 88419 αρχίζει στο 34ο δεκαδικό ψηφίο</div>','141592 + 653589 + 793238 = 1588419 και το 88419 μέσα στα δεκαδικά του π, από την 34η θέση')
card('37','<h1>Ο Akira Haraguchi και τα ψηφία του π</h1><div style="font:38px DejaVu Sans Mono;color:#9fc5ff">3,'+DD[:30]+'…</div><table style="font-size:42px;margin-top:44px"><tr><th>Έτος</th><th>Ψηφία από μνήμης</th></tr><tr><td>2005</td><td>83.431</td></tr><tr><td>2006</td><td><b>100.000</b></td></tr></table><div class=s style="margin-top:34px">Η απαγγελία του 2006 κράτησε 16 ώρες και 28 λεπτά</div>','Τα πρώτα 30 δεκαδικά του π και οι επιδόσεις του Haraguchi: 83.431 ψηφία το 2005 και 100.000 το 2006')
import math as _m
arc=''.join(f'<text x="{300+235*_m.cos(_m.radians(t)):.0f}" y="{275+235*_m.sin(_m.radians(t)):.0f}" fill="{a}" font-size="44" text-anchor="middle" dominant-baseline="middle">8</text>' for t in (45,135,225,315))
card('41','<h1>Ο κύκλος του νομοσχεδίου της Ιντιάνα (1897)</h1><div style="display:flex;align-items:center;gap:60px"><svg width="600" height="550" viewBox="0 0 600 550"><circle cx="300" cy="275" r="195" fill="none" stroke="#fff" stroke-width="5"/><line x1="105" y1="275" x2="495" y2="275" stroke="'+g+'" stroke-width="5"/><line x1="300" y1="80" x2="300" y2="470" stroke="#35577a" stroke-width="3"/><text x="215" y="262" fill="'+g+'" font-size="40" text-anchor="middle">10</text>'+arc+r'</svg><div style="font-size:42px;line-height:1.8">διάμετρος: <span style="color:'+g+r'">10</span><br>περιφέρεια: 4 · <span style="color:'+a+r'">8</span> = 32<br>\(\dfrac{32}{10}=3{,}2\ne\pi\)</div></div>','Κύκλος με διάμετρο 10 και τέσσερα τόξα μήκους 8: περιφέρεια 32, άρα λόγος 3,2 αντί για π')
W='How I want a drink, alcoholic, of course, after the heavy lectures involving quantum mechanics'.split()
Ls=[len(w.strip(',')) for w in W];assert ''.join(map(str,Ls))=='3'+DD[:14]
card('47','<h1>Μία λέξη για κάθε ψηφίο του π</h1><div style="display:flex;flex-wrap:wrap;justify-content:center;gap:16px 30px;width:1080px">'+''.join(f'<div><div style="font-size:38px">{w}</div><div style="font-size:46px;font-weight:700;color:{y}">{n}</div></div>' for w,n in zip(W,Ls))+'</div><div style="font:48px DejaVu Sans Mono;margin-top:34px;color:#7fe0c3">3,'+DD[:14]+'</div>','Οι 15 λέξεις της φράσης «How I want a drink…» με το πλήθος γραμμάτων τους: 3,14159265358979')
ds='3'+DD[:14];wd=430.0;x=170.0;sv='<svg width="1140" height="420" viewBox="0 0 1140 420">'
for n,c in enumerate(ds):
    w_=wd/2**n;col_=[a,b,g,y][n%4]
    if w_>2: sv+=f'<rect x="{x:.2f}" y="40" width="{w_:.2f}" height="250" fill="none" stroke="#35577a" stroke-width="2"/><g transform="translate({x:.3f},0) scale({w_/170:.5f},1)"><text x="0" y="262" font-size="280" font-family="DejaVu Sans Mono" fill="{col_}">{c}</text></g>'
    x+=w_
assert x<170+2*wd
sv+=f'<line x1="170" y1="330" x2="600" y2="330" stroke="{a}" stroke-width="5"/><text x="385" y="376" fill="{a}" font-size="34" text-anchor="middle">W</text><line x1="600" y1="330" x2="1030" y2="330" stroke="{b}" stroke-width="5"/><text x="815" y="376" fill="{b}" font-size="34" text-anchor="middle">W/2 + W/4 + W/8 + … = W</text></svg>'
card('44','<h1>Κάθε ψηφίο του π με το μισό πλάτος του προηγούμενου</h1>'+sv,'Τα ψηφία 3, 1, 4, 1, 5, 9… το καθένα με το μισό πλάτος του προηγούμενου: όλα μαζί χωρούν σε πλάτος 2W')
R2=''
for n_ in ('16470','44899'):
    k_=int(n_);assert DD[k_-1:k_+4]==n_
    R2+=f'<div style="margin-top:46px"><div class=s>Θέση {k_:,}'.replace(',','.')+f'</div><div style="font:52px DejaVu Sans Mono">… {DD[k_-9:k_-1]}{m6(n_,y)}{DD[k_+4:k_+12]} …</div></div>'
card('48','<h1>Αριθμοί στη θέση που δηλώνουν</h1>'+R2+'<div class=s style="margin-top:46px">Οι θέσεις μετρούν από το πρώτο δεκαδικό ψηφίο του π</div>','Τα ψηφία 16470 αρχίζουν στη θέση 16.470 και τα ψηφία 44899 στη θέση 44.899 των δεκαδικών του π')
import json
for k,(h,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
