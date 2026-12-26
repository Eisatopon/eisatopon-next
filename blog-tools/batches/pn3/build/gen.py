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
def part(n): return [(p,n-p) for p in range(2,n//2+1) if isprime(p) and isprime(n-p)]
def tab(ns): return '<table style="font-size:33px;text-align:left">'+''.join(f'<tr><td style="color:{y}">{n}</td><td>'+' = '.join(f'{p} + {q}' for p,q in part(n))+'</td></tr>' for n in ns)+'</table>'
assert all(part(n) for n in range(4,10001,2))
card('11','<h1>Κάθε άρτιος, άθροισμα δύο πρώτων;</h1><div style="display:flex;gap:50px;align-items:flex-start">'+tab(range(4,18,2))+tab(range(18,32,2))+'</div><div class=s style="margin-top:24px">Εικασία του Γκόλντμπαχ (1742): ισχύει για κάθε άρτιο από το 4 και πάνω;</div>','Πίνακας με όλους τους τρόπους να γραφούν οι άρτιοι από το 4 ως το 30 ως άθροισμα δύο πρώτων')
assert 100==3+97 and isprime(97) and 101==3+19+79 and isprime(19) and isprime(79)
bx=lambda c,t1,t2,ex:f'<div style="border:3px solid {c};border-radius:18px;padding:26px;width:500px"><div style="color:{c};font-size:36px;font-weight:bold">{t1}</div><div style="font-size:30px;margin:20px 0;line-height:1.4">{t2}</div><div style="font-size:38px">{ex}</div></div>'
card('6','<h1>Εικασία του Γκόλντμπαχ: δύο μορφές</h1><div style="display:flex;gap:40px">'+bx(a,'Ισχυρή','Κάθε άρτιος μεγαλύτερος του 2 είναι άθροισμα δύο πρώτων','100 = 3 + 97')+bx(b,'Αδύναμη','Κάθε περιττός μεγαλύτερος του 5 είναι άθροισμα τριών πρώτων','101 = 3 + 19 + 79')+'</div><div style="display:flex;gap:40px;font-size:30px;margin-top:22px"><div style="width:500px;color:#ff9f7f">παραμένει ανοιχτή</div><div style="width:500px;color:#7fe0c3">απόδειξη του Helfgott, 2013</div></div>','Οι δύο μορφές της εικασίας του Γκόλντμπαχ: η ισχυρή με δύο πρώτους (100 = 3 + 97) και η αδύναμη με τρεις (101 = 3 + 19 + 79)')

import json
for k,(h_,_) in C.items(): open(f'{O}/{k}.html','w').write(CSS+h_)
json.dump({k:v[1] for k,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
