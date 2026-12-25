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
svg='<svg width="1140" height="560" viewBox="0 0 1140 560">'
for row,(k,nm,col) in enumerate([(3,'Τριγωνικοί',b),(4,'Τετραγωνικοί',g),(5,'Πενταγωνικοί',a)]):
    svg+=f'<text x="10" y="{100+row*185}" fill="{col}" font-size="27">{nm}</text>'
    for n in range(1,6):
        P=poly(k,n,26 if k==5 else 30);v=(n*((k-2)*n-(k-4)))//2;assert len(P)==v,(k,n,len(P),v)
        mx=sum(p[0] for p in P)/len(P);my=max(p[1] for p in P)
        cx=310+(n-1)*185;base=140+row*185
        xm=(min(p[0] for p in P)+max(p[0] for p in P))/2
        s=min(1,125/(my+1))
        svg+=dots([(cx+(p[0]-xm)*s,base-(my-p[1])*s) for p in P],7,col)+f'<text x="{cx}" y="{base+36}" fill="#fff" font-size="23" text-anchor="middle">{v}</text>'
svg+='</svg>'
card('nu1_1','<h1>Πολυγωνικοί αριθμοί</h1>'+svg,'Οι πέντε πρώτοι τριγωνικοί, τετραγωνικοί και πενταγωνικοί αριθμοί με κουκκίδες')
card('nu1_15',r'<h1>Googolplex</h1><div style="font-size:92px">\(10^{\,10^{100}}\)</div><div class=s>Το 1 ακολουθούμενο από ένα googol μηδενικά</div><div style="font-size:44px;margin-top:30px">\(1\text{ googol}=10^{100}\)</div>','Googolplex: ο αριθμός 10 υψωμένος στην 10¹⁰⁰')
R=''
for n in range(1,10):
    A=int(f'{n}'+'3'*n+f'{n+1:02d}');N=int('9'*(n+2));T=int(f'{n+1}'+'3'*n+f'{n:02d}');assert A+N==T
    R+=f'<div style="font:33px DejaVu Sans Mono;margin:4px"><span style="color:{b}">{n}</span>{"3"*n}<span style="color:{a}">{n+1:02d}</span> + {N} = <span style="color:{b}">{n+1}</span>{"3"*n}<span style="color:{a}">{n:02d}</span></div>'
card('nu1_16','<h1>Προσθέσεις με εννιάρια</h1>'+R,'Προσθέσεις με εννιάρια και τριάρια: 1302 + 999 = 2301, 23303 + 9999 = 33302 και επτά ακόμη')
for p,q,r,e in [(9,10,12,1),(6,8,9,-1),(135,138,172,-1),(11161,11468,14258,1),(791,812,1010,-1)]: assert p**3+q**3==r**3+e
card('nu1_30',r'''<h1>1729 και οι σχεδόν λύσεις του Ramanujan</h1><div style="font-size:52px">\(1729=1^3+12^3=9^3+10^3\)</div><div class=m style="margin-top:26px">\(\begin{aligned}9^3+10^3&=12^3+1\\ 6^3+8^3&=9^3-1\\ 135^3+138^3&=172^3-1\\ 791^3+812^3&=1010^3-1\\ 11161^3+11468^3&=14258^3+1\end{aligned}\)</div>''','1729 = 1³ + 12³ = 9³ + 10³ και πέντε σχέσεις κύβων που διαφέρουν κατά 1')
card('nu1_46',r'<h1>Το μηδέν κρατά τη θέση</h1><div style="font-size:120px;font-weight:700">1<span style="color:#ffd166">0</span>24 ≠ 124</div><div class=m style="margin-top:20px">\(a+0=a,\qquad a-0=a,\qquad a\cdot 0=0\)</div><div class=s style="margin-top:22px">Οι κανόνες του Brahmagupta, 628 μ.Χ.</div>','Το μηδέν στο 1024 και οι κανόνες του Brahmagupta για τις πράξεις με το μηδέν')
mp.dps=60
rho=mp.findroot(lambda x:x**3-x-1,1.3);assert mp.nstr(rho,9).startswith('1.3247179')
X=[i/100 for i in range(-20,190)];fx=lambda x:150+x*480;fy=lambda v:430-v*100
pl=lambda f,c:f'<polyline fill="none" stroke="{c}" stroke-width="5" points="'+' '.join(f'{fx(x):.1f},{fy(f(x)):.1f}' for x in X if -0.7<f(x)<3.9)+'"/>'
r=float(rho)
card('nu2_3',r'<h1>Ο πλαστικός αριθμός ρ</h1><div class=m>\(\rho^3=\rho+1,\qquad \rho\approx 1{,}324718\)</div>'+f'<svg width="1100" height="500" viewBox="0 0 1100 500"><line x1="60" y1="{fy(0)}" x2="1080" y2="{fy(0)}" stroke="#cfe0f2" stroke-width="2"/><line x1="{fx(0)}" y1="490" x2="{fx(0)}" y2="30" stroke="#cfe0f2" stroke-width="2"/>'+pl(lambda x:x**3,a)+pl(lambda x:x+1,b)+f'<line x1="{fx(r)}" y1="{fy(r+1)}" x2="{fx(r)}" y2="{fy(0)}" stroke="{y}" stroke-width="3" stroke-dasharray="8 7"/><circle cx="{fx(r)}" cy="{fy(r+1)}" r="10" fill="{y}"/><text x="{fx(r)}" y="{fy(0)+36}" fill="{y}" font-size="28" text-anchor="middle">ρ</text><text x="{fx(1.5)}" y="70" fill="{a}" font-size="28" text-anchor="end">y = x³</text><text x="{fx(1.62)}" y="{fy(2.1)}" fill="{b}" font-size="28">y = x + 1</text></svg>','Οι καμπύλες y = x³ και y = x + 1 τέμνονται στο x = ρ ≈ 1,3247, τον πλαστικό αριθμό')
rows=''.join(f'<tr><td>{n}5²</td><td>{n} · {n+1} = {n*(n+1)}</td><td><b><span style="color:{b}">{n*(n+1)}</span><span style="color:{a}">25</span></b></td></tr>' for n in range(1,10) if (10*n+5)**2==int(f'{n*(n+1)}25'))
assert rows.count('<tr>')==9
card('nu2_6','<h1>Τετράγωνο αριθμού που τελειώνει σε 5</h1><table style="font-size:32px"><tr><th>Αριθμός</th><th>Πολλαπλασιάζουμε</th><th>Αποτέλεσμα</th></tr>'+rows+'</table>','Πίνακας με τα τετράγωνα των 15, 25, …, 95: πολλαπλασιάζουμε n επί n + 1 και γράφουμε 25')
RN=[('I',1),('V',5),('X',10),('L',50),('C',100),('D',500),('M',1000)]
def rom(s):
    v=dict(RN);t=0
    for i,c in enumerate(s): t+=-v[c] if i+1<len(s) and v[c]<v[s[i+1]] else v[c]
    return t
assert (rom('VIII'),rom('IV'),rom('IX'),rom('MMMCMXCIX'),rom('CM'),rom('XC'))==(8,4,9,3999,900,90)
card('nu2_40','<h1>Ρωμαϊκοί αριθμοί</h1><table style="font-size:44px"><tr>'+''.join(f'<td style="font:700 64px FreeSerif;color:{y}">{c}</td>' for c,_ in RN)+'</tr><tr>'+''.join(f'<td>{v}</td>' for _,v in RN)+'</tr></table><div style="margin-top:44px;font-size:38px">VIII = 5 + 1 + 1 + 1 = 8<br><br>IV = 5 − 1 = 4 &nbsp;&nbsp;&nbsp; IX = 10 − 1 = 9</div>','Τα επτά ρωμαϊκά σύμβολα με τις αξίες τους και τα παραδείγματα VIII, IV και IX')
u=lambda v:80+v*255
card('nu2_47','<h1>Πέντε αριθμοί σε λιγότερο από 4 μονάδες</h1><svg width="1140" height="330" viewBox="0 0 1140 330"><line x1="60" y1="190" x2="1120" y2="190" stroke="#cfe0f2" stroke-width="4"/>'+''.join(f'<line x1="{u(i)}" y1="178" x2="{u(i)}" y2="202" stroke="#cfe0f2" stroke-width="3"/><text x="{u(i)}" y="240" fill="#cfe0f2" font-size="26" text-anchor="middle">{i}</text>' for i in range(5))+''.join(f'<circle cx="{u(v)}" cy="190" r="13" fill="{c}"/><text x="{u(v)}" y="140" fill="{c}" font-size="46" text-anchor="middle">{n}</text>' for n,v,c in [('0',0,a),('1',1,b),('√2',2**.5,g),('e',math.e,y),('π',math.pi,a)])+'</svg><div class=s>√2 ≈ 1,414 &nbsp;&nbsp; e ≈ 2,718 &nbsp;&nbsp; π ≈ 3,142</div>','Οι αριθμοί 0, 1, √2, e και π πάνω στην αριθμητική γραμμή από το 0 έως το 4')
T=[('ℝ','Πραγματικοί',1,1,1),('ℂ','Μιγαδικοί',2,1,1),('ℍ','Τετραδόνια (quaternions)',4,0,1),('𝕆','Οκτόνια (octonions)',8,0,0),('𝕊','Σεδένια (sedenions)',16,0,0)]
card('nu3_11','<h1>Από τους πραγματικούς στους υπερσύνθετους</h1><table style="font-size:28px"><tr><th></th><th>Αριθμοί</th><th>Διάσταση</th><th>Μεταθετικός<br>πολλαπλασιασμός</th><th>Προσεταιριστικός<br>πολλαπλασιασμός</th></tr>'+''.join(f'<tr><td style="font-size:44px;color:{y}">{s}</td><td style="text-align:left">{n}</td><td>{d}</td><td>{"ναι" if c else "όχι"}</td><td>{"ναι" if e else "όχι"}</td></tr>' for s,n,d,c,e in T)+'</table>','Πίνακας: πραγματικοί, μιγαδικοί, quaternions, octonions και sedenions με διάσταση 1, 2, 4, 8 και 16')
v=1.01**365;assert abs(v-37.7834)<1e-3
card('nu3_18',r'<h1>Μία μικρή αλλαγή κάθε μέρα</h1><div style="font-size:66px;line-height:2">\(1{,}00^{365}=1\)<br>\(1{,}01^{365}\approx 37{,}78\)</div>','1,00 στην 365 κάνει 1, ενώ 1,01 στην 365 κάνει περίπου 37,78')
card('nu3_25',f'<h1>Ο 3999 με ρωμαϊκούς αριθμούς</h1><div style="font:700 100px FreeSerif;letter-spacing:4px"><span style="color:{a}">MMM</span><span style="color:{b}">CM</span><span style="color:{g}">XC</span><span style="color:{y}">IX</span></div><div style="font-size:42px;margin-top:34px"><span style="color:{a}">3000</span> + <span style="color:{b}">900</span> + <span style="color:{g}">90</span> + <span style="color:{y}">9</span> = 3999</div>','MMMCMXCIX = 3000 + 900 + 90 + 9 = 3999')
CN='零一二三四五六七八九十百千';vals=[0,1,2,3,4,5,6,7,8,9,10,100,1000]
for c,w in list(zip(CN,vals))[1:]: assert unicodedata.numeric(c)==w,(c)
assert unicodedata.numeric('万')==10000 and unicodedata.numeric('萬')==10000 and unicodedata.numeric('亿')==10**8 and unicodedata.numeric('億')==10**8
cell=lambda c,w:f'<div style="width:150px;padding:10px 0"><div style="font:64px WenQuanYi Zen Hei Mono;color:{y}">{c}</div><div style="font-size:25px">{w}</div></div>'
card('nu3_49','<h1>Οι αριθμοί στα κινέζικα</h1><div style="display:flex;flex-wrap:wrap;justify-content:center;width:1090px">'+''.join(cell(c,f'{w:,}'.replace(',','.')) for c,w in zip(CN,vals))+cell('万','10.000')+'</div>','Οι κινεζικοί χαρακτήρες για τους αριθμούς 0 έως 10, 100, 1.000 και 10.000')
def maya(n):
    B,D=divmod(n,5);s=''
    if n==0: return f'<ellipse cx="50" cy="60" rx="34" ry="19" fill="none" stroke="{y}" stroke-width="5"/><path d="M22 60 Q50 44 78 60 M22 60 Q50 76 78 60" fill="none" stroke="{y}" stroke-width="3"/>'
    for i in range(B): s+=f'<rect x="12" y="{78-i*18}" width="76" height="11" rx="4" fill="{b}"/>'
    for i in range(D): s+=f'<circle cx="{50+(i-(D-1)/2)*21}" cy="{84-B*18}" r="8" fill="{a}"/>'
    return s
card('nu4_0','<h1>Οι αριθμοί των Μάγια από το 0 έως το 19</h1><div style="display:flex;flex-wrap:wrap;width:1120px;justify-content:center">'+''.join(f'<div style="width:110px;margin-bottom:22px"><svg width="100" height="100">{maya(n)}</svg><div style="font-size:24px">{n}</div></div>' for n in range(20))+'</div><div class=s>Τελεία = 1, γραμμή = 5, κοχύλι = 0</div>','Οι αριθμοί των Μάγια από το 0 έως το 19 με τελείες, γραμμές και κοχύλι')
for n in (1,2,3): assert sum(x**n for x in (1,5,8,12))==sum(x**n for x in (2,3,10,11))
q=[sum(x**n for x in (1,5,8,12)) for n in (1,2,3)]
card('nu4_2','<h1>Ίσα αθροίσματα και ίσα αθροίσματα δυνάμεων</h1><div class=m>\\(\\begin{aligned}1+5+8+12&=2+3+10+11='+str(q[0])+'\\\\[14pt] 1^2+5^2+8^2+12^2&=2^2+3^2+10^2+11^2='+str(q[1])+'\\\\[14pt] 1^3+5^3+8^3+12^3&=2^3+3^3+10^3+11^3='+str(q[2])+'\\end{aligned}\\)</div>','Οι αριθμοί 1, 5, 8, 12 και 2, 3, 10, 11 έχουν ίσα αθροίσματα, ίσα αθροίσματα τετραγώνων και κύβων')
from sympy import factorint,divisor_count,divisor_sigma,totient
N=997411968;assert factorint(N)=={2:7,3:7,7:1,509:1} and divisor_count(N)==256 and divisor_sigma(N)==3412512000 and totient(N)==284414976
card('nu4_7',r'<h1>Ο αριθμός 997.411.968</h1><div style="font-size:52px">\(997.411.968=2^7\cdot 3^7\cdot 7\cdot 509\)</div><table style="margin-top:40px;font-size:34px"><tr><td>Πλήθος διαιρετών</td><td>256</td></tr><tr><td>Άθροισμα διαιρετών</td><td>3.412.512.000</td></tr><tr><td>Άθροισμα ψηφίων</td><td>'+str(sum(map(int,str(N))))+'</td></tr></table>','997411968 = 2⁷ · 3⁷ · 7 · 509, με 256 διαιρέτες')
G=[(138,42),(157,28),(159,48),(186,39),(198,27),(297,18),(483,12)]
for x,z in G: assert ''.join(sorted(f'{x}{z}{x*z}'))=='123456789'
card('nu4_8','<h1>Γινόμενα με όλα τα ψηφία 1 έως 9</h1><div style="font:44px DejaVu Sans Mono;line-height:1.55">'+'<br>'.join(f'<span style="color:{a}">{x}</span> × <span style="color:{b}">{z}</span> = <span style="color:{y}">{x*z}</span>' for x,z in G)+'</div>','Επτά γινόμενα που περιέχουν τα ψηφία 1 έως 9 από μία φορά, όπως 138 × 42 = 5796')
dv=''.join(chr(0x966+i) for i in range(10));ar=''.join(chr(0x660+i) for i in range(10))
for i in range(10): assert unicodedata.digit(dv[i])==i==unicodedata.digit(ar[i])
rw=lambda n,s,c,f:f'<tr><td style="text-align:left;font-size:27px">{n}</td>'+''.join(f'<td style="font:54px {f};color:{c};padding:14px 17px">{x}</td>' for x in s)+'</tr>'
card('nu5_9','<h1>Ινδοαραβικά ψηφία</h1><table>'+rw('Ινδία<br>(ντεβαναγκάρι)',dv,a,'FreeSerif')+rw('Αραβικός<br>κόσμος',ar,b,'DejaVu Sans')+rw('Ευρώπη',''.join(map(str,range(10))),y,'DejaVu Sans')+'</table>','Τα ψηφία 0 έως 9 σε γραφή ντεβαναγκάρι, στα αραβικά και στα ευρωπαϊκά ψηφία')
AA=7*S(2)-14*S(3)+44*S(5)-16*S(7)+11*S(11)-68*S(13)+31*S(17)-7*S(19)+18*S(23)-43*S(29)
BB=30*S(2)-50*S(3)+22*S(5)-24*S(7)+36*S(11)-19*S(13)-15*S(17)-33*S(19)+11*S(23)+27*S(29)+15
qq=mp.nstr(AA/BB,28);print(qq);assert qq.startswith('1729.0000000000000000000001')
card('nu5_11',r'''<h1>Μια προσέγγιση του 1729 με τετραγωνικές ρίζες</h1><div style="font-size:31px">\(\dfrac{\begin{array}{c}7\sqrt2-14\sqrt3+44\sqrt5-16\sqrt7+11\sqrt{11}\\ -68\sqrt{13}+31\sqrt{17}-7\sqrt{19}+18\sqrt{23}-43\sqrt{29}\end{array}}{\begin{array}{c}30\sqrt2-50\sqrt3+22\sqrt5-24\sqrt7+36\sqrt{11}\\ -19\sqrt{13}-15\sqrt{17}-33\sqrt{19}+11\sqrt{23}+27\sqrt{29}+15\end{array}}\)</div><div style="font-size:38px;margin-top:30px">\(\approx 1729{,}'''+'0'*21+r'''1\ldots\)</div>''','Πηλίκο με τετραγωνικές ρίζες πρώτων αριθμών που πλησιάζει τον 1729 με 21 μηδενικά μετά το κόμμα')
E=[('ℂ',540,'#24507a',['i','1 + i√2'],-1),('ℝ',455,'#2d6a6a',['√2','π','e'],0),('ℚ',370,'#7a5a24',['−2/3','7/11','−13,333…'],0),('𝔻',285,'#7a3a4a',['5,2654','−2,15'],0),('ℤ',200,'#4a3a7a',['−4','−9'],0),('ℕ',115,'#1c6a3c',['0','1','12'],0)]
sv='<svg width="1140" height="600" viewBox="0 0 1140 600">'
for s,rx,c,ex,_ in E:
    ry=rx*0.53;cy=590-ry
    sv+=f'<ellipse cx="570" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}" stroke="#fff" stroke-width="2"/>'
for i,(s,rx,c,ex,_) in enumerate(E):
    ry=rx*0.53;top=590-2*ry
    Y=top+ (52 if i<5 else 62)
    sv+=f'<text x="570" y="{Y}" fill="{y}" font-size="34" text-anchor="middle">{s}</text>'
    if i<5:
        for j,t in enumerate(ex): 
            dx=(105 if len(ex)<3 else 100)*(1 if j%2 else -1)*(1 if j<2 else 1.95)
            sv+=f'<text x="{570+dx*(0.62+rx/1100)}" y="{Y+4+(12 if j<2 else 34)}" fill="#fff" font-size="{21 if i>2 else 23}" text-anchor="middle">{t}</text>'
    else: sv+=f'<text x="570" y="{Y+30}" fill="#fff" font-size="23" text-anchor="middle">0 &#160; 1 &#160; 12</text>'
sv+='</svg>'
card('nu5_18','<h1 style="margin-bottom:6px">Τα σύνολα αριθμών</h1>'+sv,'Τα σύνολα ℕ, ℤ, 𝔻, ℚ, ℝ και ℂ το ένα μέσα στο άλλο, με παραδείγματα')
from sympy import nextprime
PR=[41,43,47,53,59]
for p,z in zip(PR,PR[1:]): assert nextprime(p)==z
card('nu6_13','<h1>Έτη που είναι γινόμενο διαδοχικών πρώτων</h1><div style="font-size:56px;line-height:1.7">'+'<br>'.join(f'<span style="color:{y}">{p*z}</span> = <span style="color:{a}">{p}</span> × <span style="color:{b}">{z}</span>' for p,z in zip(PR,PR[1:]))+'</div>','1763 = 41 × 43, 2021 = 43 × 47, 2491 = 47 × 53 και 3127 = 53 × 59')
def sp(n):
    s=str(n**3).zfill(15);z=[s[:5],s[5:10],s[10:]];return s,z,sum(map(int,z))
assert sp(54199)[2]==71272 and sp(71272)[2]==54199
ln=lambda n:f'<div style="margin:16px"><span style="color:{y}">{n}</span>³ = '+''.join(f'<span style="color:{c}">{z}</span>' for z,c in zip(sp(n)[1],(a,b,g)))+'<br>'+' + '.join(f'<span style="color:{c}">{z}</span>' for z,c in zip(sp(n)[1],(a,b,g)))+f' = <b style="color:{y}">{sp(n)[2]}</b></div>'
card('nu6_16','<h1>Από το 54199 στο 71272 και πίσω</h1><div style="font-size:46px;line-height:1.5">'+ln(54199)+ln(71272)+'</div>','54199³ = 159211275242599 με άθροισμα τμημάτων 71272 και 71272³ = 362040234715648 με άθροισμα 54199')
d=[54,57,45,47,74,75];assert sum(d)==352 and 352//16==22
card('nu6_22','<h1>Από το 547 στο 22</h1><div style="font-size:44px;line-height:2">'+' + '.join(map(str,d))+f' = <span style="color:{a}">352</span><br>5 + 4 + 7 = <span style="color:{b}">16</span><br><span style="color:{a}">352</span> : <span style="color:{b}">16</span> = <b style="color:{y};font-size:70px">22</b></div>','54 + 57 + 45 + 47 + 74 + 75 = 352, 5 + 4 + 7 = 16 και 352 : 16 = 22')
JP=[('一',1,'ichi'),('二',2,'ni'),('三',3,'san'),('四',4,'shi / yon'),('五',5,'go'),('六',6,'roku'),('七',7,'shichi / nana'),('八',8,'hachi'),('九',9,'kyū'),('十',10,'jū'),('百',100,'hyaku'),('千',1000,'sen'),('万',10**4,'man'),('億',10**8,'oku'),('兆',10**12,'chō')]
for c,w,_ in JP: assert unicodedata.numeric(c)==w or c=='兆',(c,unicodedata.numeric(c))
fmt=lambda w:f'{w:,}'.replace(',','.') if w<=10**4 else '10'+{10**8:'⁸',10**12:'¹²'}[w]
card('nu6_26','<h1>Οι αριθμοί στα ιαπωνικά</h1><div style="display:flex;flex-wrap:wrap;justify-content:center;width:1130px">'+''.join(f'<div style="width:218px;padding:9px 0"><div style="font:62px IPAGothic;color:{y}">{c}</div><div style="font-size:25px">{fmt(w)} &#160;<span style="color:{b}">{r_}</span></div></div>' for c,w,r_ in JP)+'</div>','Ιαπωνικοί χαρακτήρες και ανάγνωση για τους αριθμούς 1 έως 10, 100, 1.000, 10.000, 10⁸ και 10¹²')
tri=''
for n in range(0,13):
    tri+='<div style="height:43px;display:flex;justify-content:center">'
    for k in range(n+1):
        st=''
        if n%2==0 and n>0 and k==n//2: st=f'background:{y};color:#12304f;font-weight:700;'
        if n%2==0 and n>0 and k==n//2+1: st=f'background:{b};color:#12304f;font-weight:700;'
        tri+=f'<span style="width:80px;font-size:23px;padding:7px 0;border-radius:18px;{st}">{comb(n,k)}</span>'
    tri+='</div>'
cat=[comb(2*n,n)-comb(2*n,n+1) for n in range(1,7)];assert cat==[1,2,5,14,42,132]
card('nu6_28','<h1 style="margin-bottom:6px">Αριθμοί Catalan στο τρίγωνο του Pascal</h1>'+tri+'<div class=s style="margin-top:8px;font-size:23px">'+' &#160; '.join(f'{comb(2*n,n)} − {comb(2*n,n+1)} = <b style="color:#fff">{comb(2*n,n)-comb(2*n,n+1)}</b>' for n in range(1,7))+'</div>','Τρίγωνο του Pascal με σημειωμένο τον μεσαίο όρο και τον διπλανό του: οι διαφορές δίνουν 1, 2, 5, 14, 42, 132')
assert sum(i*i for i in range(2,12))==505==sum(range(46,56))==10*101//2
card('nu7_20',r'<h1>505</h1><div class=m>\(\begin{aligned}505&=2^2+3^2+4^2+\cdots+11^2\\[16pt] 505&=46+47+48+\cdots+55\\[16pt] 505&=\dfrac{10\,(10^2+1)}{2}\end{aligned}\)</div>','505 = 2² + 3² + … + 11² = 46 + 47 + … + 55 = 10·(10² + 1)/2')
assert all(str(x**5)[-1]==str(x)[-1] for x in range(1,1000))
card('nu7_24','<h1>Ίδιο τελευταίο ψηφίο: a και a⁵</h1><table style="font:36px DejaVu Sans Mono"><tr><th>a</th><th>a⁵</th></tr>'+''.join(f'<tr><td>{str(x)[:-1]}<b style="color:{a}">{str(x)[-1]}</b></td><td style="text-align:right">{str(x**5)[:-1]}<b style="color:{a}">{str(x**5)[-1]}</b></td></tr>' for x in (2,3,4,6,7,8,9,24))+'</table>','Πίνακας με τους αριθμούς a και a⁵ για a = 2, 3, 4, 6, 7, 8, 9 και 24: ίδιο ψηφίο μονάδων')
col=dict(zip('142857',['#ff9f7f','#7fe0c3','#9fc5ff','#ffd166','#ff8fd0','#c3ff8f']))
cs=lambda n:''.join(f'<span style="color:{col[c]}">{c}</span>' for c in str(n))
assert 3*142857==428571 and 4*142857==571428
card('nu7_26','<h1>Τα ίδια ψηφία, άλλη αρχή</h1><div style="font:700 74px DejaVu Sans Mono;line-height:1.9">3 × '+cs(142857)+' = '+cs(428571)+'<br>4 × '+cs(142857)+' = '+cs(571428)+'</div>','3 × 142857 = 428571 και 4 × 142857 = 571428, με το ίδιο χρώμα σε κάθε ψηφίο')
import json
for k,(h,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
