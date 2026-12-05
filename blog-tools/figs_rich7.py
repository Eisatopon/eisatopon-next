from rlib import *
import os
D=os.path.dirname(os.path.abspath(__file__))
def T(x,y,s,size=22,fill='#263238',bold=True,anchor='middle'):
    import html
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{" font-weight=\"bold\"" if bold else ""}>{html.escape(s)}</text>'
ROOM='<linearGradient id="room" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3e9da"/><stop offset="1" stop-color="#e2d3bc"/></linearGradient><linearGradient id="desk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8754a"/><stop offset="1" stop-color="#6e4526"/></linearGradient><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe082"/><stop offset=".5" stop-color="#f4b400"/><stop offset="1" stop-color="#b8860b"/></linearGradient><linearGradient id="hg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9ea7ad"/><stop offset=".4" stop-color="#eef2f4"/><stop offset="1" stop-color="#7d868c"/></linearGradient><linearGradient id="board" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f5d46"/><stop offset="1" stop-color="#1f4232"/></linearGradient><linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2a4a"/><stop offset="1" stop-color="#3d5a80"/></linearGradient>'
import rlib
rlib.DEFS+=ROOM
def svg2(b): return rlib.svg(b)
def room(wall='url(#room)'):
    b=f'<rect width="{W}" height="{H}" fill="{wall}"/>'
    b+=''.join(f'<rect x="{x}" y="0" width="2" height="{H}" fill="#000" opacity=".03"/>' for x in range(0,W,40))
    b+='<rect x="0" y="330" width="840" height="130" fill="url(#desk)"/><rect x="0" y="326" width="840" height="10" fill="#c08a5a"/>'
    return b
def window(x,y,w,h,sky='url(#sky)'):
    return f'<rect x="{x-8}" y="{y-8}" width="{w+16}" height="{h+16}" rx="4" fill="#fff"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}"/><line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="#fff" stroke-width="6"/><line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" stroke="#fff" stroke-width="6"/>'
def plant(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-18 0 h36 l-6 34 h-24Z" fill="#c0392b"/><path d="M0 0 q-30 -40 -10 -70 q8 30 10 70Z M0 0 q30 -45 14 -80 q-12 34 -14 80Z M0 0 q-6 -50 6 -90 q6 40 -6 90Z" fill="#3f8f3a"/></g>'
OUT={}
# 1 Φιμπονάτσι καταθέσεις: στήλες νομισμάτων που μεγαλώνουν
b=room()+window(560,50,220,150)+plant(80,330,1.1)
hs=[1,1,2,3,5,8,13]
for i,hh in enumerate(hs):
    x=180+i*52
    for j in range(min(hh,14)):
        y=320-j*14
        b+=f'<ellipse cx="{x}" cy="{y+6}" rx="22" ry="7" fill="#b8860b"/><rect x="{x-22}" y="{y-6}" width="44" height="12" fill="url(#gold)"/><ellipse cx="{x}" cy="{y-6}" rx="22" ry="7" fill="#ffe082" stroke="#b8860b" stroke-width="1"/>'
b+='<g transform="translate(600,250)"><ellipse cx="0" cy="78" rx="80" ry="10" fill="#000" opacity=".2"/><ellipse cx="0" cy="20" rx="80" ry="58" fill="#f48fb1"/><circle cx="-62" cy="0" r="14" fill="#f48fb1"/><ellipse cx="-78" cy="22" rx="14" ry="11" fill="#f06292"/><circle cx="-82" cy="20" r="2.5" fill="#880e4f"/><circle cx="-74" cy="20" r="2.5" fill="#880e4f"/><circle cx="-50" cy="2" r="4" fill="#263238"/><path d="M-40 -30 l12 -22 l10 18Z" fill="#f06292"/><rect x="-14" y="-40" width="34" height="6" rx="3" fill="#880e4f"/><rect x="-50" y="62" width="14" height="20" fill="#f06292"/><rect x="30" y="62" width="14" height="20" fill="#f06292"/><path d="M78 12 q20 -6 10 -20" stroke="#f06292" stroke-width="5" fill="none"/></g>'
b+='<g transform="translate(600,140)"><rect x="-80" y="-24" width="160" height="40" rx="10" fill="#2e8b57"/>'+T(0,4,'1.000.000 €',24,'#fff')+'</g>'
b+=T(420,410,'κάθε κατάθεση = οι δύο προηγούμενες μαζί',22,'#fff')
OUT['fib']=b
# 2 Τένις: δύο παίζουν, ένας περιμένει
b=SKY+cloud(120,70)+cloud(700,60,.8)+tree(40,250,1)+tree(800,250,1.1)
b+='<path d="M60 430 L200 240 L640 240 L780 430Z" fill="#2e8b57"/><path d="M80 420 L210 250 L630 250 L760 420Z" fill="none" stroke="#fff" stroke-width="4"/><line x1="420" y1="250" x2="420" y2="420" stroke="#fff" stroke-width="3"/><path d="M140 335 H700" stroke="#fff" stroke-width="3"/>'
b+='<rect x="120" y="318" width="600" height="34" fill="url(#hg)" opacity=".0"/><path d="M118 332 H722" stroke="#eee" stroke-width="4"/>'+''.join(f'<line x1="{x}" y1="300" x2="{x}" y2="334" stroke="#ddd" stroke-width="1"/>' for x in range(130,720,12))+'<path d="M118 300 H722" stroke="#fff" stroke-width="5"/><rect x="114" y="296" width="8" height="40" fill="#555"/><rect x="718" y="296" width="8" height="40" fill="#555"/>'
def player(x,y,c,s=1.3):
    return person(x,y,c,'#3b2516',s)+f'<g transform="translate({x+18*s},{y})"><line x1="0" y1="0" x2="16" y2="-22" stroke="#555" stroke-width="3"/><ellipse cx="20" cy="-30" rx="10" ry="13" fill="none" stroke="#c0392b" stroke-width="3"/></g>'
b+=player(330,270,'#2f6fb5',1.1)+player(500,370,'#c0392b',1.4)
b+='<circle cx="430" cy="230" r="7" fill="#d4e157" stroke="#9e9d24"/>'
b+='<rect x="700" y="400" width="110" height="10" fill="#6d4a2b"/><rect x="708" y="410" width="6" height="24" fill="#6d4a2b"/><rect x="796" y="410" width="6" height="24" fill="#6d4a2b"/>'
b+=person(755,362,'#7f8c8d','#c98b2b',1.1)+'<g transform="translate(755,315)"><circle r="16" fill="#fff" opacity=".9"/>'+T(0,7,'…',22)+'</g>'
OUT['tennis']=b
# 3 Τρεις δωρεές στον δρόμο
b=SKY+cloud(150,70)+cloud(640,50,.9)
b+='<rect x="0" y="330" width="840" height="130" fill="#b0a99f"/><rect x="0" y="326" width="840" height="8" fill="#d8d2c8"/>'
for i,(x,c) in enumerate(((60,'#e8833a'),(300,'#2f6fb5'),(540,'#2e8b57'))):
    b+=f'<rect x="{x}" y="170" width="170" height="160" fill="#f6ead6" stroke="#b09878"/><path d="M{x-10} 172 h190 l-14 -30 h-162Z" fill="{c}"/>'+''.join(f'<rect x="{x-10+k*38}" y="172" width="19" height="16" fill="#fff" opacity=".85"/>' for k in range(5))
    b+=f'<rect x="{x+15}" y="230" width="140" height="60" fill="#8b5a2b"/><rect x="{x+15}" y="226" width="140" height="8" fill="#6d4a2b"/>'
    b+=''.join(f'<circle cx="{x+35+k*25}" cy="222" r="10" fill="{f}"/>' for k,f in enumerate(('#c0392b','#f4b400','#8bc34a','#e8833a','#c0392b')))
    b+=person(x+85,240,c,'#3b2516',.9)
    b+=f'<g transform="translate({x+85},130)"><circle r="20" fill="url(#gold)" stroke="#b8860b" stroke-width="2"/>'+T(0,8,str(i+1),20,'#7a5200')+'</g>'
b+='<g transform="translate(780,300)"><rect x="-30" y="-20" width="60" height="50" fill="#fff" stroke="#b09878"/><path d="M-38 -18 L0 -50 L38 -18Z" fill="#c0392b"/><rect x="-8" y="6" width="16" height="24" fill="#6d4a2b"/></g>'
b+=person(250,370,'#8e44ad','#3b2516',1.3)+'<g transform="translate(280,395)"><rect x="-12" y="-8" width="24" height="16" rx="3" fill="#6d4a2b"/></g>'
b+=T(640,420,'στο σπίτι: 10 λεπτά',24,'#c0392b')
OUT['shops']=b
# 4 Ημερολόγιο
b=room()+window(600,40,200,150)+plant(770,330,.9)
b+='<g transform="translate(130,40)"><rect x="6" y="6" width="380" height="290" rx="8" fill="#000" opacity=".2"/><rect width="380" height="290" rx="8" fill="#fff"/><rect width="380" height="60" rx="8" fill="#c0392b"/><rect y="40" width="380" height="20" fill="#c0392b"/>'
b+=''.join(f'<circle cx="{40+k*75}" cy="0" r="7" fill="#555"/>' for k in range(5))
b+=T(190,42,'? ? ?',26,'#fff')
days=['Δε','Τρ','Τε','Πε','Πα','Σα','Κυ']
for i,dd in enumerate(days):
    b+=T(27+i*54,84,dd,16,'#c0392b' if dd=='Πε' else '#455a64')
    for r in range(5):
        fill='#fff3e0' if dd=='Πε' else '#fafafa'
        b+=f'<rect x="{4+i*54}" y="{94+r*38}" width="48" height="34" rx="3" fill="{fill}" stroke="#e0e0e0"/>'
b+='<rect x="166" y="132" width="48" height="34" rx="3" fill="none" stroke="#e8833a" stroke-width="3"/>'+T(190,155,'n²',18,'#e8833a')
b+='</g>'
b+='<g transform="translate(600,370)"><ellipse cx="0" cy="14" rx="40" ry="8" fill="#000" opacity=".2"/><path d="M-30 -30 h60 v36 q0 14 -14 14 h-32 q-14 0 -14 -14Z" fill="#fff"/><path d="M30 -20 q20 0 20 14 q0 14 -20 14" stroke="#fff" stroke-width="6" fill="none"/><ellipse cx="0" cy="-30" rx="30" ry="6" fill="#6d4c41"/></g>'
b+='<g transform="translate(560,400) rotate(-20)"><rect width="140" height="10" rx="4" fill="#2f6fb5"/><path d="M140 0 l16 5 l-16 5Z" fill="#f1c9a5"/></g>'
OUT['calendar']=b
# 5 Φιάλες υδραργύρου (εργαστήριο)
b=room('#dfe9ef')+window(80,40,200,140)
b+='<rect x="430" y="60" width="380" height="10" fill="#8c7a5f"/>'+''.join(f'<rect x="{x}" y="{30}" width="22" height="30" rx="4" fill="{c}" opacity=".8"/>' for x,c in ((450,'#81d4fa'),(490,'#a5d6a7'),(530,'#ffcc80'),(740,'#ce93d8')))
def flask(x,lit,h,fill):
    w=h*.62
    g=f'<ellipse cx="{x}" cy="332" rx="{w/2+6}" ry="6" fill="#000" opacity=".2"/>'
    g+=f'<rect x="{x-w/2}" y="{330-h}" width="{w}" height="{h}" rx="{w/5}" fill="#e3f2fd" stroke="#78909c" stroke-width="3" opacity=".95"/>'
    if fill: g+=f'<rect x="{x-w/2+4}" y="{330-h*fill}" width="{w-8}" height="{h*fill-4}" rx="{w/6}" fill="url(#hg)"/>'
    g+=f'<rect x="{x-12}" y="{330-h-22}" width="24" height="24" rx="3" fill="#cfd8dc" stroke="#78909c" stroke-width="3"/>'
    g+=f'<rect x="{x-34}" y="{330-h/2-14}" width="68" height="28" rx="5" fill="#fff" stroke="#b0bec5"/>'+T(x,330-h/2+7,f'{lit} λ',18)
    return g
b+=flask(250,10,190,.98)+flask(400,10,190,.98)+flask(540,5,120,0)+flask(660,4,100,0)
OUT['mercury']=b
# 6 Δυνάμεις σε πίνακα τάξης
b=room('#e8eef3')
b+='<rect x="120" y="40" width="600" height="270" rx="8" fill="#8d6e63"/><rect x="134" y="54" width="572" height="242" fill="url(#board)"/><rect x="120" y="300" width="600" height="14" fill="#795548"/>'
b+='<g font-family="DejaVu Sans" fill="#f5f5f5" font-weight="bold"><text x="250" y="200" font-size="64" text-anchor="middle">8888</text><text x="345" y="140" font-size="30">9999</text><text x="440" y="195" font-size="54" text-anchor="middle" fill="#ffd54f">?</text><text x="580" y="200" font-size="64" text-anchor="middle">9999</text><text x="675" y="140" font-size="30" text-anchor="end">8888</text></g>'
b+='<path d="M170 240 q40 -10 80 0" stroke="#fff" stroke-width="2" fill="none" opacity=".4"/>'
b+='<rect x="580" y="304" width="40" height="8" rx="3" fill="#fff"/><rect x="630" y="303" width="50" height="10" rx="3" fill="#455a64"/>'
b+='<g transform="translate(160,372)"><ellipse cx="0" cy="22" rx="30" ry="6" fill="#000" opacity=".2"/><circle cx="-10" cy="0" r="22" fill="#e53935"/><circle cx="10" cy="0" r="22" fill="#e53935"/><path d="M0 -20 q4 -16 12 -20" stroke="#6d4a2b" stroke-width="4" fill="none"/><ellipse cx="18" cy="-30" rx="12" ry="6" fill="#43a047"/></g>'
b+='<g transform="translate(560,380)"><rect x="-70" y="-24" width="150" height="40" fill="#2f6fb5"/><rect x="-70" y="-24" width="150" height="8" fill="#fff" opacity=".3"/><rect x="-60" y="-36" width="140" height="14" fill="#e8833a"/></g>'
OUT['powers']=b
# 7 Ψηφιακό ρολόι στο κομοδίνο (νύχτα)
b=f'<rect width="{W}" height="{H}" fill="#2c3550"/>'+window(560,40,220,170,'url(#night)')+'<circle cx="720" cy="90" r="20" fill="#fff8d6"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff"/>' for x,y in ((600,70),(640,120),(690,150),(760,170),(620,170)))
b+='<rect x="0" y="330" width="840" height="130" fill="#5d4037"/><rect x="0" y="326" width="840" height="10" fill="#795548"/>'
b+='<g transform="translate(150,330)"><path d="M-40 0 h80 l-10 -40 h-60Z" fill="#8d6e63"/><rect x="-4" y="-120" width="8" height="80" fill="#bdbdbd"/><path d="M-60 -120 h120 l-30 -70 h-60Z" fill="#ffe082"/><ellipse cx="0" cy="-60" rx="140" ry="120" fill="#ffe082" opacity=".12"/></g>'
b+='<g transform="translate(430,330)"><ellipse cx="0" cy="6" rx="170" ry="10" fill="#000" opacity=".3"/><rect x="-160" y="-150" width="320" height="150" rx="26" fill="#263238"/><rect x="-140" y="-130" width="280" height="110" rx="12" fill="#10181c"/>'
b+='<text x="0" y="-48" font-size="78" font-weight="bold" fill="#ff7043" text-anchor="middle" font-family="DejaVu Sans Mono, monospace">?:??</text><ellipse cx="0" cy="-75" rx="150" ry="70" fill="#ff7043" opacity=".08"/></g>'
b+='<g fill="#90caf9"><text x="430" y="420" font-size="22" text-anchor="middle" font-weight="bold">κάθε ψηφίο = προηγούμενο + 1</text></g>'
OUT['clock']=b
print(rlib.render({k:svg2(v) for k,v in OUT.items()},D))
