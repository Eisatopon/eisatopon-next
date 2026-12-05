import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=''
for i in range(4):
    x=120+i*160
    b+=f'<rect x="{x}" y="130" width="120" height="100" rx="14" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'+txt(x+60,200,'??',50,bold=True,fill=BLUE)
b+=txt(420,330,'1  <  ( … )  <  2',48,bold=True,fill=RED)+txt(420,400,'πράξεις + − × ÷ και παρενθέσεις',24)
S['k0']=card(b,title='Τέσσερις διψήφιοι αριθμοί')
b=''
for i,n in enumerate(['Λαίδη Αντελίν','Σερ Μπέντζαμιν','Κόμισσα Ντελίλα','Καθ. Έντελσταϊν','Σέσιλ']):
    x=[160,420,680,290,550][i]
    y=150 if i<3 else 300
    b+=f'<rect x="{x-120}" y="{y-40}" width="240" height="80" rx="14" fill="#fff" stroke="{INK}" stroke-width="3"/>'+txt(x,y+8,n,22,bold=True)
S['k6']=card(b,title='Ποιος είναι ο δράστης;')
def jug(x,cap,h,lab):
    return f'<rect x="{x}" y="{380-h}" width="{70+cap*4 if cap<10 else 140}" height="{h}" rx="12" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'+txt(x+(70+cap*4 if cap<10 else 140)/2,410,lab,24,bold=True)
b=f'<ellipse cx="200" cy="250" rx="120" ry="140" fill="#bcaaa4" stroke="{INK}" stroke-width="4"/>'+txt(200,260,'80 λ',36,bold=True)
b+=jug(430,5,150,'5 λίτρα')+jug(620,4,120,'4 λίτρα')
S['k7']=card(b,title='Βαρέλι και δύο δοχεία')
b=''
for i,(n,c) in enumerate([('Αλήθεια',GREEN),('Ψέμα',RED),('Τυχαίος',ORANGE)]):
    x=180+i*240
    b+=f'<circle cx="{x}" cy="170" r="40" fill="{c}"/><rect x="{x-50}" y="215" width="100" height="120" rx="30" fill="{c}"/>'+txt(x,380,'?',36,bold=True)
b+=txt(420,430,'Απαντούν μόνο «ντα» ή «για»',26,bold=True)
S['k10']=card(b,title='Τρεις φρουροί')
b=''
for i,(cap,h,w) in enumerate([(10,220,130),(10,220,130),(5,140,100),(4,120,90)]):
    x=[120,290,470,620][i]
    b+=f'<rect x="{x}" y="{360-h}" width="{w}" height="{h}" rx="16" fill="#eceff1" stroke="{INK}" stroke-width="4"/>'+txt(x+w/2,400,f'{cap} λίτρα',24,bold=True)
S['k13']=card(b,title='Φιάλες με υδράργυρο')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b289/figs'))
