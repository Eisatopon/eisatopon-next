import sys,math; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=''
for i,(n,c) in enumerate([('Αδέλα',BLUE),('Ιουστίνα',GREEN),('Ματθίλδη',ORANGE)]):
    x=200+i*220
    b+=f'<circle cx="{x}" cy="180" r="45" fill="{c}"/><rect x="{x-55}" y="230" width="110" height="120" rx="30" fill="{c}"/>'+txt(x,390,n,24,bold=True)
b+=f'<path d="M245 170 Q310 110 375 170" stroke="{INK}" stroke-width="5" fill="none"/>'+txt(310,110,'♪',40,bold=True,fill=RED)
S['k1']=card(b,title='Ένα ζευγάρι ακουστικά για τρεις')
b=''
for i,t in enumerate(['Μήλα','Πορτοκάλια','Μήλα και Πορτοκάλια']):
    x=[170,470,320][i]; y=[120,120,270][i]
    w=300 if i==2 else 220
    b+=f'<rect x="{x-w/2}" y="{y}" width="{w}" height="110" rx="10" fill="#fff" stroke="{INK}" stroke-width="4"/><rect x="{x-w/2+15}" y="{y+30}" width="{w-30}" height="50" rx="6" fill="#ffe082"/>'+txt(x,y+64,t,22,bold=True)
b+=txt(660,250,'Όλες οι',24,bold=True,fill=RED)+txt(660,285,'ετικέτες',24,bold=True,fill=RED)+txt(660,320,'είναι λάθος',24,bold=True,fill=RED)
S['k7']=card(b,title=None)
R=900;cx,cy=420,1150
b=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#a5d6a7" stroke="{INK}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{R+110}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="10 8"/>'
th=0.31
ax,ay=cx-R*math.sin(th),cy-R*math.cos(th); bx,by=cx+R*math.sin(th),cy-R*math.cos(th); px,py=cx,cy-R-110
b+=f'<polyline points="{ax},{ay} {px},{py} {bx},{by}" fill="none" stroke="{RED}" stroke-width="4"/><circle cx="{ax}" cy="{ay}" r="8" fill="{INK}"/><circle cx="{bx}" cy="{by}" r="8" fill="{INK}"/>'
b+=txt(640,110,'ιονόσφαιρα: 500 km',22,bold=True,fill=BLUE)+txt(420,310,'4000 km πάνω στη Γη',22,bold=True)
S['k9']=card(b,title='Ανάκλαση στην ιονόσφαιρα')
b=txt(420,190,'3, 4, 7, 11, 18, …',48,bold=True,fill=BLUE)+txt(420,290,'3, 7, 14, 25, …',48,bold=True,fill=GREEN)+txt(420,380,'Κάθε όρος της 2ης = άθροισμα όρων της 1ης',22)
S['k13']=card(b,title='Δύο ακολουθίες')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b291/figs'))
