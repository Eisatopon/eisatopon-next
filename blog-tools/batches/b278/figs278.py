import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=txt(420,200,'; ; ;   × 7 × 11 × 13',52,BLUE,True)+txt(420,290,'= ;',52,ORANGE,True)+txt(420,380,'διάλεξε οποιονδήποτε τριψήφιο',24)
S['k0']=card(b,title='Ένα κόλπο με τρεις πολλαπλασιασμούς')
b=''
for i in range(13):
    r,c=divmod(i,7); x=70+c*100+(50 if r else 0); y=110+r*120
    for a in range(4):
        for bb in range(4): b+=f'<circle cx="{x+a*18}" cy="{y+bb*18}" r="6" fill="{BLUE}"/>'
b+=f'<circle cx="420" cy="390" r="14" fill="{RED}"/>'+txt(470,398,'+ 1',30,RED,True,'start')
b+=txt(420,440,'13 ίδια τετράγωνα και ο βασιλιάς = ένα τετράγωνο',22)
S['k4']=card(b,title=None)
b=txt(420,230,'4² / 3² / 45²',72,BLUE,True)+txt(420,320,'= 16 / 09 / 2025',44,INK,True)+txt(420,390,'ημέρα / μήνας / έτος',22)
S['k10']=card(b,title='Μια ημερομηνία από τέλεια τετράγωνα')
def bottle(x,y,f,c):
    s=f'<rect x="{x-35}" y="{y}" width="70" height="170" rx="14" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="{x-14}" y="{y-36}" width="28" height="40" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    if f: s+=f'<rect x="{x-32}" y="{y+170-167*f}" width="64" height="{167*f-3}" rx="10" fill="{c}"/>'
    return s
b=f'<line x1="60" y1="340" x2="380" y2="340" stroke="{INK}" stroke-width="5"/><line x1="460" y1="340" x2="780" y2="340" stroke="{INK}" stroke-width="5"/>'
b+=bottle(220,165,0.5,ORANGE)+txt(220,390,'μισογεμάτο',22)
for i in range(4): b+=bottle(510+i*80,165,0,None)
b+=txt(620,390,'4 άδεια',22)+txt(420,250,'=',60,INK,True)
S['k19']=card(b,title='Μπουκάλια χυμού στη ζυγαριά')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b278/figs'))
