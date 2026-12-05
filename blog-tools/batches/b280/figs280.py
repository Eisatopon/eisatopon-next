import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
def bubble(x,y,t,c):
    return f'<rect x="{x-70}" y="{y-34}" width="140" height="56" rx="14" fill="#fff" stroke="{c}" stroke-width="3"/>'+txt(x,y+2,t,26,c,True)
def person(x,y,c):
    return f'<circle cx="{x}" cy="{y}" r="20" fill="{c}"/><rect x="{x-24}" y="{y+24}" width="48" height="64" rx="12" fill="{c}"/>'
b=''
for i,(n,t) in enumerate([('Ε','2'),('Γ','3'),('Κ','4'),('Ι','3'),('Β','5')]):
    x=110+i*155; b+=bubble(x,150,t+' ψεύτες',BLUE)+person(x,240,ORANGE)+txt(x,380,n,26,INK,True)
S['k7']=card(b,title='Πόσοι λένε ψέματα;')
b=''
for i,n in enumerate(['Αναστασία','Βασίλης','Κύριλλος','Δαβίδ','Έμμα']):
    x=110+i*155; b+=person(x,170,BLUE if i%2 else ORANGE)+txt(x,300,n,20,INK,True)
b+=txt(420,370,'οι καλοί λένε αλήθεια · οι κακοί ψέματα',22)
S['k16']=card(b,title='Καλοί και κακοί')
b=txt(420,170,'a·x + b·y + c·z = ;',44,BLUE,True)+txt(420,260,'δύο ερωτήσεις',28,ORANGE,True)+txt(420,330,'x, y, z φυσικοί αριθμοί',24)
S['k19']=card(b,title='Βρες τρεις κρυφούς αριθμούς')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b280/figs'))
