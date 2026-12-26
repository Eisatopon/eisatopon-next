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
p,q=10007,10009;assert isprime(p) and isprime(q);n=p*q
f=lambda x:f'{x:,}'.replace(',','.')
bx=lambda c,s:f'<div style="border:3px solid {c};border-radius:18px;padding:22px 26px;font-size:40px;color:{c};white-space:nowrap">{s}</div>'
ar=lambda c,t,rev:f'<div style="width:270px"><div style="font-size:28px;color:{c}">{t}</div><svg width="260" height="40"><path d="M10 20H250" stroke="{c}" stroke-width="6"/><path d="{"M10 20L34 6V34Z" if rev else "M250 20L226 6V34Z"}" fill="{c}"/></svg></div>'
card('1','<h1>Γιατί οι πρώτοι αριθμοί προστατεύουν μηνύματα</h1><div style="display:flex;align-items:center;gap:20px;margin-top:20px">'+bx(y,f'{f(p)} × {f(q)}')+'<div>'+ar(b,'εύκολο: γινόμενο',False)+ar(a,'δύσκολο: παράγοντες',True)+'</div>'+bx('#fff',f(n))+'</div><div class=s style="margin-top:44px;line-height:1.5">Στο RSA οι δύο πρώτοι έχουν εκατοντάδες ψηφία.<br>Το γινόμενό τους είναι δημόσιο, οι ίδιοι μένουν μυστικοί.</div>',f'Το γινόμενο {f(p)} × {f(q)} = {f(n)} υπολογίζεται εύκολα, ενώ το αντίστροφο, η εύρεση των παραγόντων, είναι δύσκολο')

import json
for k,(h_,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h_)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
