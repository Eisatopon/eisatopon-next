import sys, math; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
# 0 ρολόγια και διαμάντι
b=''
import random; random.seed(5)
pos=[(140,170),(300,140),(470,180),(640,150),(200,330),(380,330),(560,340),(720,300)]
for k,(x,y) in enumerate(pos):
    a=random.uniform(0,2*math.pi)
    b+=f'<circle cx="{x}" cy="{y}" r="46" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    for t in range(12):
        ang=t*math.pi/6; b+=f'<line x1="{x+38*math.cos(ang)}" y1="{y+38*math.sin(ang)}" x2="{x+44*math.cos(ang)}" y2="{y+44*math.sin(ang)}" stroke="{INK}" stroke-width="2"/>'
    b+=f'<line x1="{x}" y1="{y}" x2="{x+36*math.cos(a)}" y2="{y+36*math.sin(a)}" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>'
dx,dy=430,250
b+=f'<polygon points="{dx},{dy-18} {dx+16},{dy} {dx},{dy+22} {dx-16},{dy}" fill="#7fd3f7" stroke="{BLUE}" stroke-width="2"/>'
S['k0']=card(b,title='Πενήντα ρολόγια και ένα διαμάντι')
# 4 σελίδες
b=''
for i in range(4):
    x=90+i*80
    b+=f'<rect x="{x}" y="130" width="64" height="88" rx="6" fill="#fff" stroke="{BLUE}" stroke-width="3"/>'+''.join(f'<line x1="{x+10}" y1="{142+j*9}" x2="{x+54}" y2="{142+j*9}" stroke="{GREY}" stroke-width="2"/>' for j in range(8))
b+=txt(250,260,'60 γραμμές ανά σελίδα',22,BLUE,True)
for i in range(5):
    x=470+i*66
    b+=f'<rect x="{x}" y="130" width="54" height="88" rx="6" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>'+''.join(f'<line x1="{x+8}" y1="{141+j*8.5}" x2="{x+46}" y2="{141+j*8.5}" stroke="{GREY}" stroke-width="2"/>' for j in range(9))
b+=txt(630,260,'57 γραμμές: 2 σελίδες ακόμα',22,ORANGE,True)
b+=txt(420,360,'Πόσες σελίδες ήταν αρχικά;',26,INK,True)
S['k4']=card(b,title='Το ίδιο κείμενο σε δύο μορφές')
# 7 ρομπότ
b=''
for i,(n,l) in enumerate([('1ο','1 λ'),('2ο','2 λ'),('3ο','3 λ'),('…',''),('2022ο','2022 λ')]):
    x=90+i*165
    if n=='…': b+=txt(x,250,'…',44,INK,True); continue
    b+=f'<rect x="{x-50}" y="160" width="100" height="120" rx="18" fill="{BLUE}"/><circle cx="{x-20}" cy="200" r="8" fill="#fff"/><circle cx="{x+20}" cy="200" r="8" fill="#fff"/>'
    b+=txt(x,255,l,22,'#fff',True)+txt(x,310,n,22,INK,True)
for i in range(3):
    x=140+i*165
    b+=f'<line x1="{x}" y1="140" x2="{x+60}" y2="140" stroke="{ORANGE}" stroke-width="4"/><polygon points="{x+60},132 {x+74},140 {x+60},148" fill="{ORANGE}"/>'
b+=txt(420,380,'καθένα δίνει στο επόμενο το μισό του γάλακτος και μισό λίτρο',20)
S['k7']=card(b,title='Γάλα από ρομπότ σε ρομπότ')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b276/figs'))
