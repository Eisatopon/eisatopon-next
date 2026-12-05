import sys,os; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import render
W,H=840,460
DEFS='''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fa4dd"/><stop offset=".7" stop-color="#bfe0f6"/><stop offset="1" stop-color="#f3f9fd"/></linearGradient>
<linearGradient id="far" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb8cf"/><stop offset="1" stop-color="#c6d6e3"/></linearGradient>
<linearGradient id="h1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b3d98a"/><stop offset="1" stop-color="#86bd62"/></linearGradient>
<linearGradient id="h2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fbf5b"/><stop offset="1" stop-color="#4f8f3a"/></linearGradient>
<linearGradient id="boiler" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a7aa3"/><stop offset=".35" stop-color="#2f4b70"/><stop offset="1" stop-color="#18263a"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c47a45"/><stop offset="1" stop-color="#8a4f27"/></linearGradient>
<linearGradient id="road" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d8d8d"/><stop offset="1" stop-color="#b0b0b0"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f2e6d2"/><stop offset="1" stop-color="#dccab0"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d6ecfa"/><stop offset="1" stop-color="#7fb2d8"/></linearGradient>
<linearGradient id="horse" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a0612f"/><stop offset="1" stop-color="#6b3b17"/></linearGradient>
<linearGradient id="car" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e05547"/><stop offset="1" stop-color="#9e2a1f"/></linearGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#fff6c8"/><stop offset=".5" stop-color="#ffd966"/><stop offset="1" stop-color="#ffd966" stop-opacity="0"/></radialGradient>
<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter><filter id="soft"><feGaussianBlur stdDeviation="2.5"/></filter>'''
def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif"><defs>{DEFS}<clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs><g clip-path="url(#r)">{b}</g></svg>'
def cloud(x,y,s=1,o=.95):
    return f'<g transform="translate({x},{y}) scale({s})" fill="#fff" opacity="{o}"><ellipse cx="0" cy="0" rx="42" ry="18"/><circle cx="-18" cy="-12" r="18"/><circle cx="10" cy="-20" r="24"/><circle cx="34" cy="-6" r="16"/></g>'
def tree(x,y,s=1,c='#3f7f34'):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="4" cy="2" rx="22" ry="5" fill="#000" opacity=".15"/><rect x="-4" y="-34" width="8" height="36" fill="#6d4a2b"/>'
            f'<circle cx="0" cy="-52" r="26" fill="{c}"/><circle cx="-14" cy="-40" r="16" fill="{c}"/><circle cx="14" cy="-42" r="17" fill="{c}"/><circle cx="-6" cy="-62" r="12" fill="#5c9e48" opacity=".7"/></g>')
def person(x,y,shirt,hair='#4a3020',s=1,old=False,sit=False):
    legs='' if sit else f'<rect x="-6" y="18" width="5" height="22" rx="2" fill="#34495e"/><rect x="1" y="18" width="5" height="22" rx="2" fill="#34495e"/>'
    if sit: legs='<path d="M-6 18 h22 v6 h-22Z" fill="#34495e"/><rect x="11" y="18" width="5" height="18" rx="2" fill="#34495e"/>'
    beard='<path d="M-8 -9 q8 4 16 0 q1 12 -8 14 q-9 -2 -8 -14Z" fill="#eeeeee"/>' if old else ''
    cane='<path d="M14 0 l6 40" stroke="#6d4a2b" stroke-width="3"/>' if old else ''
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="41" rx="12" ry="3" fill="#000" opacity=".15"/>{legs}'
            f'<rect x="-9" y="-2" width="18" height="24" rx="6" fill="{shirt}"/><rect x="-13" y="0" width="5" height="18" rx="2" fill="{shirt}"/><rect x="8" y="0" width="5" height="18" rx="2" fill="{shirt}"/>'
            f'<circle cx="0" cy="-12" r="9" fill="#f1c9a5"/><path d="M-10 -11 a10 10 0 0 1 20 0 q-3 -5 -10 -5 q-7 0 -10 5Z" fill="{hair}"/>{beard}{cane}'
            f'<circle cx="-3" cy="-12" r="1.2" fill="#263238"/><circle cx="3" cy="-12" r="1.2" fill="#263238"/></g>')
SKY=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'

# ================= ΤΡΕΝΟ
b=SKY+'<circle cx="300" cy="80" r="70" fill="url(#sun)"/><circle cx="300" cy="80" r="26" fill="#ffe680"/>'
b+=cloud(130,70,1)+cloud(470,50,.8,.85)+cloud(790,110,.6,.8)
b+='<path d="M0 230 L90 160 L160 210 L250 140 L360 220 L470 170 L560 215 L650 150 L760 210 L840 180 V260 H0Z" fill="url(#far)"/>'
b+='<path d="M250 140 L232 156 L248 154 L262 162 L270 150Z M650 150 L632 166 L650 162 L664 170 L668 160Z" fill="#fff" opacity=".8"/>'
b+='<path d="M0 255 Q160 215 330 250 T660 235 T840 250 V460 H0Z" fill="url(#h1)"/>'
b+=''.join(tree(x,y,s,'#4f8f3a') for x,y,s in ((330,262,.45),(360,258,.5),(720,250,.45),(760,256,.5),(790,252,.42)))
b+='<path d="M0 340 Q220 300 460 330 T840 318 V460 H0Z" fill="url(#h2)"/>'
# στύλοι
for x in (120,300,480,660,840):
    b+=f'<rect x="{x-2}" y="300" width="4" height="72" fill="#6d4a2b"/><rect x="{x-12}" y="304" width="24" height="3" fill="#6d4a2b"/>'
b+='<path d="M0 306 Q60 316 120 305 Q210 316 300 305 Q390 316 480 305 Q570 316 660 305 Q750 316 840 305" stroke="#333" stroke-width="1" fill="none"/>'
# λόφος παιδιών
b+='<path d="M-10 380 Q90 300 210 372Z" fill="#5f9e48"/>'+tree(30,352,.55,'#356f2b')
b+=person(92,315,'#e8833a','#3b2516',.8,sit=True)+person(128,312,'#c0392b','#c98b2b',.8,sit=True)
# γραμμή
b+='<rect x="0" y="398" width="840" height="62" fill="#a08b6c"/>'
b+=''.join(f'<rect x="{x}" y="396" width="14" height="20" rx="2" fill="#6d5843"/>' for x in range(0,840,24))
b+='<rect x="0" y="398" width="840" height="5" fill="#9aa5ad"/><rect x="0" y="409" width="840" height="5" fill="#9aa5ad"/>'
b+='<ellipse cx="470" cy="402" rx="280" ry="8" fill="#000" opacity=".18"/>'
def wagon(x):
    w=f'<rect x="{x}" y="318" width="128" height="66" rx="4" fill="url(#wood)"/>'
    w+=''.join(f'<line x1="{x}" y1="{y}" x2="{x+128}" y2="{y}" stroke="#7a4420" stroke-width="2"/>' for y in (334,350,366))
    w+=f'<path d="M{x+6} 322 L{x+60} 380 M{x+60} 322 L{x+6} 380 M{x+68} 322 L{x+122} 380 M{x+122} 322 L{x+68} 380" stroke="#7a4420" stroke-width="3"/>'
    w+=f'<rect x="{x-4}" y="312" width="136" height="8" rx="2" fill="#5c3418"/><rect x="{x+128}" y="372" width="10" height="5" fill="#333"/>'
    w+=''.join(f'<circle cx="{x+cx}" cy="390" r="13" fill="#222"/><circle cx="{x+cx}" cy="390" r="8" fill="#555"/><circle cx="{x+cx}" cy="390" r="3" fill="#bbb"/>' for cx in (26,102))
    return w
b+=wagon(232)+wagon(374)
# ατμομηχανή
L='<rect x="516" y="372" width="200" height="12" fill="#1b1b1b"/>'
L+='<rect x="590" y="300" width="120" height="74" rx="30" fill="url(#boiler)"/>'
L+='<rect x="516" y="262" width="82" height="112" rx="5" fill="url(#boiler)"/><rect x="508" y="254" width="98" height="12" rx="4" fill="#18263a"/>'
L+='<rect x="530" y="276" width="26" height="30" rx="3" fill="url(#glass)"/><rect x="562" y="276" width="26" height="30" rx="3" fill="url(#glass)"/>'
L+='<rect x="590" y="330" width="120" height="6" fill="#c0392b"/>'+''.join(f'<circle cx="{x}" cy="318" r="2" fill="#9bb3d1"/>' for x in range(610,705,14))
L+='<path d="M628 300 q14 -26 28 0Z" fill="#c9a227"/>'
L+='<rect x="672" y="250" width="22" height="52" fill="#18263a"/><path d="M664 238 h38 l-6 14 h-26Z" fill="#18263a"/>'
L+='<circle cx="712" cy="318" r="9" fill="#ffe680" stroke="#18263a" stroke-width="3"/>'
L+='<path d="M708 384 L748 384 L708 352Z" fill="#c0392b"/>'
L+=''.join(f'<circle cx="{cx}" cy="388" r="{r}" fill="#222"/><circle cx="{cx}" cy="388" r="{r-6}" fill="#c0392b"/><circle cx="{cx}" cy="388" r="4" fill="#eee"/>' for cx,r in ((546,14),(606,20),(662,20)))
L+='<rect x="596" y="384" width="74" height="5" rx="2" fill="#bbb"/>'
b+=L
# καπνός κατακόρυφος
b+=''.join(f'<ellipse cx="{683+dx}" cy="{y}" rx="{r}" ry="{r*.8}" fill="#c3c9cf" opacity=".9" filter="url(#blur)"/>' for dx,y,r in ((0,226,16),(-5,196,22),(6,160,28),(-4,118,34),(5,72,40),(0,24,46)))
b+=''.join(f'<ellipse cx="{683+dx}" cy="{y}" rx="{r}" ry="{r*.7}" fill="#eef1f4" opacity=".7" filter="url(#soft)"/>' for dx,y,r in ((-3,190,10),(4,150,14),(-2,108,18)))
# άνεμος
b+=''.join(f'<path d="M{x} {y} q25 -12 50 0 t50 0 t50 0" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" opacity=".9"/>' for x,y in ((30,150),(190,190),(400,130)))
b+='<path d="M545 130 l-12 -9 m12 9 l-12 9" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>'
train=svg(b)

# ================= ΑΝΕΛΚΥΣΤΗΡΑΣ
b=SKY+cloud(110,80,1)+cloud(720,60,.9)+cloud(690,170,.6,.8)
b+='<path d="M0 360 L60 300 h40 v60Z M640 360 v-90 h50 v90Z M700 360 v-130 h60 v130Z M770 360 v-70 h70 v70Z" fill="#9fb8cf"/>'
b+='<rect x="0" y="400" width="840" height="60" fill="#9aa3a8"/><rect x="0" y="396" width="840" height="8" fill="#c7ced2"/>'
b+='<ellipse cx="440" cy="404" rx="230" ry="9" fill="#000" opacity=".2"/>'
bx,by,bw,bh,fl=250,36,360,364,15; h=(bh-26)/fl
b+=f'<rect x="{bx-10}" y="{by-12}" width="{bw+20}" height="16" rx="3" fill="#8c7a5f"/>'
b+=f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="url(#wall)" stroke="#8c7a5f" stroke-width="2"/>'
sx,sw=bx+140,80
for i in range(fl):
    y=by+i*h
    b+=f'<rect x="{bx}" y="{y+h-3}" width="{bw}" height="3" fill="#c4b192"/>'
    for x in (bx+14,bx+70,sx+sw+14,sx+sw+70):
        b+=f'<rect x="{x}" y="{y+5}" width="40" height="{h-12}" rx="2" fill="url(#glass)" stroke="#8c7a5f" stroke-width="1.2"/><line x1="{x+20}" y1="{y+5}" x2="{x+20}" y2="{y+h-7}" stroke="#8c7a5f" stroke-width="1"/>'
# είσοδος
b+=f'<rect x="{bx+150}" y="{by+bh-26}" width="60" height="26" fill="#5b4632"/><rect x="{bx+140}" y="{by+bh-30}" width="80" height="6" fill="#8c7a5f"/>'
# φρεάτιο σε τομή
b+=f'<rect x="{sx}" y="{by}" width="{sw}" height="{bh-30}" fill="#46525b"/><rect x="{sx}" y="{by}" width="{sw}" height="{bh-30}" fill="none" stroke="#2c343a" stroke-width="3"/>'
b+=''.join(f'<rect x="{x}" y="{by}" width="4" height="{bh-30}" fill="#7d8a94"/>' for x in (sx+6,sx+sw-10))
cy=by+4*h+2
b+=f'<line x1="{sx+40}" y1="{by}" x2="{sx+40}" y2="{cy}" stroke="#222" stroke-width="2"/><line x1="{sx+46}" y1="{by}" x2="{sx+46}" y2="{cy}" stroke="#222" stroke-width="1.5"/>'
b+=f'<rect x="{sx+10}" y="{cy}" width="{sw-20}" height="{h*1.3}" rx="3" fill="#e8833a" stroke="#8a4a17" stroke-width="2"/>'
b+=f'<rect x="{sx+16}" y="{cy+5}" width="{(sw-32)/2-1}" height="{h*1.3-10}" fill="#f6b07a"/><rect x="{sx+sw/2+1}" y="{cy+5}" width="{(sw-32)/2-1}" height="{h*1.3-10}" fill="#f6b07a"/>'
b+=f'<rect x="{sx+62}" y="{by+11*h}" width="8" height="{h*1.2}" fill="#2c343a"/>'  # αντίβαρο
# όροφος παρατηρητή σε τομή
yf=by+13*h
b+=f'<rect x="{bx+84}" y="{yf}" width="56" height="{h-3}" fill="#fbf3e4"/><rect x="{sx-6}" y="{yf+3}" width="5" height="{h-9}" fill="#c0392b"/>'
b+=person(bx+112,yf+6,'#2f6fb5','#3b2516',.5)
b+=f'<g><rect x="{bx-62}" y="{yf-4}" width="52" height="28" rx="6" fill="#fff" opacity=".9"/><text x="{bx-36}" y="{yf+17}" font-size="20" font-weight="bold" fill="#263238" text-anchor="middle">2ος</text></g>'

b+=tree(90,404,1.2)+tree(140,404,.9,'#4f8f3a')+tree(700,404,1.1)+tree(760,404,.85,'#4f8f3a')
b+=f'<g transform="translate(120,190)"><circle r="40" fill="#fff" opacity=".85"/><text y="22" font-size="62" font-weight="bold" fill="#2f6fb5" text-anchor="middle">?</text></g>'
elev=svg(b)

# ================= ΑΛΟΓΟ ΚΑΙ ΑΥΤΟΚΙΝΗΤΟ
b=SKY+'<circle cx="120" cy="70" r="60" fill="url(#sun)"/><circle cx="120" cy="70" r="22" fill="#ffe680"/>'
b+=cloud(330,70,1)+cloud(560,50,.8,.85)
b+='<path d="M0 250 Q200 200 420 240 T840 225 V460 H0Z" fill="url(#h1)"/>'
# πόλη μακριά
for x,hh,c in ((640,90,'#8fa6bd'),(668,130,'#7891ab'),(706,105,'#9db2c7'),(738,150,'#6f88a2'),(776,115,'#8fa6bd'),(808,95,'#7891ab')):
    b+=f'<rect x="{x}" y="{240-hh}" width="30" height="{hh}" fill="{c}"/>'+''.join(f'<rect x="{x+5+dx}" y="{240-hh+8+dy}" width="6" height="7" fill="#eef4fa" opacity=".8"/>' for dx in (0,12) for dy in range(0,hh-14,16))
b+='<path d="M0 290 Q300 250 840 270 V460 H0Z" fill="url(#h2)"/>'
# δρόμος με προοπτική
b+='<path d="M120 460 L340 460 L700 262 L672 262Z" fill="url(#road)"/>'
b+='<path d="M230 460 L686 262" stroke="#fff" stroke-width="3" stroke-dasharray="20 16"/>'
# χωριό
for x,y,s,c in ((40,330,1,'#f6ead6'),(120,345,1.1,'#ffffff'),(28,392,1.2,'#f1e0c4')):
    b+=(f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="30" cy="2" rx="40" ry="5" fill="#000" opacity=".15"/><rect x="0" y="-44" width="60" height="44" fill="{c}" stroke="#b09878"/>'
        f'<path d="M-6 -42 L30 -70 L66 -42Z" fill="#c0392b"/><rect x="24" y="-24" width="13" height="24" fill="#6d4a2b"/><rect x="6" y="-34" width="12" height="12" fill="url(#glass)"/><rect x="42" y="-34" width="12" height="12" fill="url(#glass)"/></g>')
b+='<rect x="196" y="268" width="18" height="78" fill="#f6ead6" stroke="#b09878"/><path d="M192 270 L205 238 L218 270Z" fill="#2f6fb5"/><circle cx="205" cy="284" r="4" fill="#c9a227"/>'
b+=tree(560,330,.7,'#4f8f3a')+tree(610,320,.6)+tree(790,400,1.1)
# φράχτης
b+=''.join(f'<rect x="{x}" y="420" width="5" height="26" fill="#a0784d"/>' for x in range(470,840,26))+'<rect x="465" y="426" width="380" height="4" fill="#a0784d"/><rect x="465" y="437" width="380" height="4" fill="#a0784d"/>'
# άλογο (σταθμευμένο)
H_=('<g transform="translate(330,360)"><ellipse cx="0" cy="44" rx="58" ry="7" fill="#000" opacity=".18"/>'
    '<path d="M-48 -6 Q-50 -30 -20 -30 L30 -30 Q42 -32 48 -44 L60 -70 Q66 -80 78 -76 L92 -64 Q96 -58 90 -54 L78 -56 Q70 -40 62 -24 Q56 4 40 6 L-30 6 Q-48 6 -48 -6Z" fill="url(#horse)"/>'
    '<path d="M62 -70 Q48 -60 46 -40 Q54 -52 64 -60Z" fill="#3b2010"/><path d="M-48 -18 Q-70 -10 -64 22 Q-58 2 -46 -6Z" fill="#3b2010"/>'
    '<g fill="#6b3b17"><rect x="-40" y="0" width="9" height="40" rx="3"/><rect x="-26" y="0" width="9" height="40" rx="3"/><rect x="22" y="0" width="9" height="40" rx="3"/><rect x="36" y="0" width="9" height="40" rx="3"/></g>'
    '<g fill="#2b1a0c"><rect x="-41" y="36" width="11" height="6"/><rect x="-27" y="36" width="11" height="6"/><rect x="21" y="36" width="11" height="6"/><rect x="35" y="36" width="11" height="6"/></g>'
    '<path d="M-12 -30 h30 v14 h-30Z" fill="#7b1f1f"/><circle cx="80" cy="-68" r="2" fill="#111"/><path d="M78 -56 L60 -40" stroke="#222" stroke-width="2"/></g>')
b+=H_
# αυτοκίνητο
C=('<g transform="translate(520,372)"><ellipse cx="0" cy="22" rx="78" ry="7" fill="#000" opacity=".2"/>'
   '<path d="M-74 10 Q-76 -8 -60 -12 L-36 -16 L-18 -40 Q-12 -46 0 -46 L34 -46 Q44 -46 50 -38 L64 -16 Q78 -14 78 0 L78 10Z" fill="url(#car)"/>'
   '<path d="M-28 -16 L-14 -36 Q-10 -40 -4 -40 L12 -40 L12 -16Z M18 -16 L18 -40 L32 -40 Q40 -40 44 -34 L54 -16Z" fill="url(#glass)"/>'
   '<rect x="66" y="-8" width="10" height="6" rx="2" fill="#ffe680"/><rect x="-76" y="-4" width="6" height="6" rx="1" fill="#ff8a80"/>'
   '<line x1="-6" y1="-10" x2="2" y2="-10" stroke="#5e1a13" stroke-width="2"/><line x1="40" y1="-10" x2="48" y2="-10" stroke="#5e1a13" stroke-width="2"/>'
   + ''.join(f'<circle cx="{cx}" cy="12" r="14" fill="#222"/><circle cx="{cx}" cy="12" r="7" fill="#c9ced3"/>' for cx in (-44,48)) + '</g>')
b+=C
# δύο ταξιδιώτες
b+=person(222,392,'#27ae60','#2b1a0c',1.25)+person(262,394,'#7f8c8d','#d9d9d9',1.25,old=True)
b+='<g transform="translate(242,326)"><circle r="20" fill="#fff" opacity=".9"/><text y="11" font-size="32" font-weight="bold" fill="#c0392b" text-anchor="middle">?</text></g>'
horse=svg(b)
d=os.path.dirname(os.path.abspath(__file__))
print(render({'train2':train,'elev2':elev,'horse2':horse},d))
