import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=''
for i in range(3): b+=f'<rect x="{180+i*170}" y="130" width="130" height="170" rx="16" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'+txt(245+i*170,260,'2',110,fill=BLUE,bold=True)
b+=txt(420,380,'Μόνο τρία δυάρια και μαθηματικά σύμβολα',26)
S['k0']=card(b,title=None)
b=''
xs=[(60,'x'),(250,'x²'),(440,'x² + α'),(650,'(x² + α)·β')]
for j,(x,t) in enumerate(xs):
    w=150 if j<3 else 170
    b+=f'<rect x="{x}" y="190" width="{w}" height="80" rx="12" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'+txt(x+w/2,240,t,28,bold=True)
    if j<3: b+=f'<line x1="{x+w+5}" y1="230" x2="{xs[j+1][0]-8}" y2="230" stroke="{ORANGE}" stroke-width="5"/><polygon points="{xs[j+1][0]-8},220 {xs[j+1][0]+2},230 {xs[j+1][0]-8},240" fill="{ORANGE}"/>'
b+=txt(420,360,'8 → 204  ·  3 → 39  ·  5 → ;',30,bold=True,fill=RED)
S['k4']=card(b,title='Το πρόγραμμα της Νίκης')
b=''
for i in range(7):
    x=110+i*103
    b+=f'<circle cx="{x}" cy="190" r="26" fill="{[BLUE,RED,GREEN,ORANGE,BLUE,RED,GREEN][i]}"/><rect x="{x-30}" y="222" width="60" height="90" rx="20" fill="{[BLUE,RED,GREEN,ORANGE,BLUE,RED,GREEN][i]}"/>'+txt(x,350,str(i+1),28,bold=True)
b+=txt(420,410,'Επτά φίλοι σε μία γραμμή',24)
S['k9']=card(b,title='Ποιος περπατά σε ποια θέση;')
b=txt(420,190,'16 ουρές',44,bold=True,fill=BLUE)+txt(420,270,'50 χέρια',44,bold=True,fill=GREEN)+txt(420,350,'40 μάτια',44,bold=True,fill=ORANGE)
S['k18']=card(b,title='Το κοπάδι της Θαλασσούπολης')
b=''
for i,(lbl,c) in enumerate([('1ος','?'),('2ος','?'),('3ος','?')]):
    x=170+i*200
    b+=f'<circle cx="{x}" cy="220" r="62" fill="#ffd54f" stroke="#b8860b" stroke-width="5"/>'+txt(x,236,'?',50,bold=True)+txt(x,320,lbl+' πωλητής',24)
b+=txt(420,400,'Στο σπίτι έμειναν 10 λεπτά',28,bold=True,fill=RED)
S['k19']=card(b,title='Τρεις δωρεές στον δρόμο')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b284/figs'))
