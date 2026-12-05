import sys,math; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=''
for i,(n,t,c) in enumerate([('Κάρολος','r την ημέρα',BLUE),('Κρίτων','r + 2',GREEN),('Ματθαίος','r + 4',ORANGE)]):
    x=180+i*240; b+=f'<circle cx="{x}" cy="160" r="40" fill="{c}"/><rect x="{x-50}" y="205" width="100" height="110" rx="28" fill="{c}"/>'+txt(x,350,n,24,bold=True)+txt(x,385,t,22,bold=True,fill=c)
S['k2']=card(b,title='Τρεις ρυθμοί επίλυσης')
b=f'<line x1="100" y1="300" x2="740" y2="300" stroke="{INK}" stroke-width="3"/>'
for i,h in enumerate(range(8,15)):
    x=100+i*(640/6); b+=f'<line x1="{x}" y1="292" x2="{x}" y2="308" stroke="{INK}" stroke-width="3"/>'+txt(x,335,f'{h}:00',20,bold=True)
b+=f'<rect x="100" y="170" width="320" height="34" rx="8" fill="{BLUE}" opacity="0.7"/><rect x="207" y="225" width="213" height="34" rx="8" fill="{ORANGE}" opacity="0.7"/>'+txt(470,197,"…;",30,bold=True,fill=BLUE)+txt(470,252,"…;",30,bold=True,fill=ORANGE)+f''+txt(80,195,'Α',24,bold=True,anchor='end')+txt(80,250,'Β',24,bold=True,anchor='end')
b+=f'<line x1="420" y1="150" x2="420" y2="280" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/>'+txt(420,140,'11:00 → μένει 45%',22,bold=True,fill=RED)
S['k3']=card(b,title='Δύο υπάλληλοι στο ταχυδρομείο')
b=''
for i,(l,c) in enumerate([('2 m',BLUE),('4 m',GREEN),('7 m',ORANGE)]):
    w=[60,120,210][i]; x=150; y=150+i*80
    b+=f'<path d="M{x} {y+40} Q{x+w/2} {y-10} {x+w} {y+40}" stroke="{c}" stroke-width="6" fill="none"/>'+txt(x+w+60,y+40,l,26,bold=True,fill=c)
b+=txt(600,260,'σύνολο: 1000 m',30,bold=True)
S['k4']=card(b,title='Τα άλματα του καγκουρό')
b=f'<rect x="120" y="140" width="250" height="200" rx="16" fill="#a5d6a7"/>'+txt(245,250,'60% νερό',32,bold=True)+txt(245,380,'1000 kg γρασίδι',24,bold=True)
b+=txt(420,250,'→',50,bold=True)+f'<rect x="470" y="140" width="250" height="200" rx="16" fill="#ffe082"/>'+txt(595,250,'15% νερό',32,bold=True)+txt(595,380,'? kg σανός',24,bold=True)
S['k6']=card(b,title=None)
b=''
pts=[(270,100),(570,100),(570,400),(270,400)]
for k in range(6):
    b+=f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="{["#fff","#ffcdd2","#fff59d","#ffcdd2","#fff59d","#ffcdd2"][k]}" stroke="{INK}" stroke-width="2"/>'
    pts=[((pts[i][0]+pts[(i+1)%4][0])/2,(pts[i][1]+pts[(i+1)%4][1])/2) for i in range(4)]
S['k7']=card(b,title=None,H=480)
b=''
P=[(420,90),(330,190),(240,290),(150,390),(510,190),(600,290),(690,390),(330,390),(510,390)]
for x,y in P: b+=f'<circle cx="{x}" cy="{y}" r="34" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'+txt(x,y+10,'?',28,bold=True)
S['k11']=card(f'<polygon points="420,90 150,390 690,390" fill="none" stroke="{GREY}" stroke-width="4"/>'+b,title=None,H=470)
b=''
for i,(l,r,v) in enumerate([('κεφάλι','αμφορέας','4'),('κουκουβάγια','κεφάλι','10'),('αμφορέας','κουκουβάγια','12')]):
    y=150+i*90; b+=f'<rect x="120" y="{y-35}" width="230" height="60" rx="30" fill="#f5deb3" stroke="{INK}"/>'+txt(235,y+5,l,24,bold=True)+txt(380,y+5,'+',30,bold=True)
    b+=f'<rect x="410" y="{y-35}" width="230" height="60" rx="30" fill="#f5deb3" stroke="{INK}"/>'+txt(525,y+5,r,24,bold=True)+txt(720,y+5,f'= {v}',30,bold=True,fill=BLUE)
S['k12']=card(b,title='Τρία είδη κερμάτων, δύο από το καθένα')
b=''
for r,(n,per) in enumerate([('Ρένα',5),('Ριχάρδος',6),('Λέανδρος',7)]):
    y=140+r*80; b+=txt(150,y+30,n,24,bold=True,anchor='end')
    for d in range(14):
        x=170+d*44; b+=f'<rect x="{x}" y="{y}" width="38" height="44" rx="6" fill="{GREEN if d%per<2 else "#fff"}" stroke="{INK}"/>'
b+=txt(420,420,'πράσινο: τρέχει · 1 και 2 Μαρτίου όλοι μαζί',22,bold=True)
S['k15']=card(b,title=None)
S['k17']=card(txt(420,200,'11¹¹ = ;',70,bold=True,fill=BLUE)+txt(420,310,'285 311 760 611',52,bold=True)+txt(420,380,'δύο διπλανά ψηφία άλλαξαν θέση',24),title=None)
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b296/figs'))
