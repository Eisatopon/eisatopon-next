import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
# 7 καταθέσεις
b=''
labs=[('1η','x'),('2η','y'),('3η','x + y'),('4η','x + 2y'),('5η','2x + 3y')]
for i,(n,v) in enumerate(labs):
    x=40+i*132
    b+=f'<rect x="{x}" y="150" width="118" height="90" rx="12" fill="#fff" stroke="{BLUE}" stroke-width="3"/>'+txt(x+59,185,n,20,BLUE)+txt(x+59,222,v,24,INK,True)
b+=txt(735,205,'…',40,INK,True)
b+=f'<rect x="230" y="290" width="380" height="96" rx="14" fill="{ORANGE}"/>'+txt(420,330,'20ή κατάθεση',22,'#fff')+txt(420,370,'1.000.000 €',32,'#fff',True)
S['k7']=card(b,title='Κάθε νέα κατάθεση: οι δύο προηγούμενες μαζί')
# 8 εταιρεία
def person(x,y,s,c):
    return f'<circle cx="{x}" cy="{y}" r="{14*s}" fill="{c}"/><rect x="{x-16*s}" y="{y+18*s}" width="{32*s}" height="{44*s}" rx="{10*s}" fill="{c}"/>'
b=person(140,170,1.6,ORANGE)+txt(140,330,'προϊστάμενος',22)+txt(140,370,'μέσος όρος + 13',22,ORANGE,True)
for i in range(5): b+=person(330+i*80,200,1.1,BLUE)
b+=txt(760,250,'…',40,INK,True)+txt(540,330,'εργάτες: ίδιος αριθμός ο καθένας',22)+txt(540,372,'πόσοι;',26,BLUE,True)
S['k8']=card(b,title='Αναμνηστικά: προϊστάμενος και εργάτες')
# 10 επίπεδο
b=f'<line x1="120" y1="400" x2="780" y2="400" stroke="{INK}" stroke-width="2"/><line x1="160" y1="420" x2="160" y2="90" stroke="{INK}" stroke-width="2"/>'
b+=f'<defs><marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{ORANGE}"/></marker></defs>'
P=(520,190); A=(330,330); B=(640,330)
b+=f'<line x1="{P[0]}" y1="{P[1]}" x2="{A[0]+12}" y2="{A[1]-10}" stroke="{ORANGE}" stroke-width="4" marker-end="url(#ar)"/>'
b+=f'<line x1="{P[0]}" y1="{P[1]}" x2="{B[0]-8}" y2="{B[1]-14}" stroke="{ORANGE}" stroke-width="4" marker-end="url(#ar)"/>'
for (x,y),l,c in [(P,'(a, b)',BLUE),(A,'(a − b, a)',RED),(B,'(a, b − a)',RED)]:
    b+=f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>'+txt(x,y-20 if (x,y)==P else y+40,l,26,c,True)
S['k10']=card(b,title='Επιτρεπτά τμήματα από το σημείο (a, b)')
# 13 μηχανή συνάρτησης
b=''
items=[('x',None),('μουμπ',1),('μουμπ',1),('3|x| − 4',None)]
xs=[70,260,480,715]
for (l,box),x in zip(items,xs):
    if box: b+=f'<rect x="{x-85}" y="180" width="170" height="100" rx="16" fill="{BLUE}"/>'+txt(x,240,l,30,'#fff',True)
    else: b+=txt(x,242,l,32,ORANGE if 'x|' in l else INK,True)
for x1,x2 in [(95,160),(350,380),(570,600)]:
    b+=f'<line x1="{x1}" y1="230" x2="{x2}" y2="230" stroke="{INK}" stroke-width="4"/><polygon points="{x2},220 {x2+14},230 {x2},240" fill="{INK}"/>'
b+=txt(410,360,'το πλήκτρο εκτέλεσης πατιέται δύο φορές',24)
S['k13']=card(b,title='Υπάρχει τέτοια συνάρτηση;')
# 15 κινητό × 5
b=f'<rect x="60" y="150" width="200" height="200" rx="26" fill="{INK}"/><rect x="78" y="172" width="164" height="156" rx="12" fill="#fff"/>'+txt(160,265,'; ; ;',34,BLUE,True)
b+=txt(320,265,'× 5 =',40,INK,True)
for i,d in enumerate('?????????'):
    x=410+i*42
    b+=f'<rect x="{x}" y="215" width="36" height="58" rx="8" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>'+txt(x+18,254,'?',28,ORANGE,True)
b+=txt(600,330,'τα ψηφία 1, 2, …, 9 από μία φορά',22)
S['k15']=card(b,title='Ο αριθμός του κινητού επί 5')
# 16 οκτώ τόμοι
order=[5,2,8,1,7,3,6,4]; cols=['#2f6fb5','#c0392b','#2e8b57','#8e44ad','#e8833a','#16a085','#7f8c8d','#d35400']
b=''
for i,v in enumerate(order):
    x=150+i*72
    b+=f'<rect x="{x}" y="170" width="60" height="200" rx="6" fill="{cols[v-1]}"/>'+txt(x+30,280,v,32,'#fff',True)+txt(x+30,400,f'{i+1}η',18)
b+=f'<path d="M{150+2*72+30},165 C{150+2*72+30},100 180,100 180,160" fill="none" stroke="{INK}" stroke-width="3" marker-end="url(#a2)"/>'
b+=f'<path d="M{150+7*72+30},165 C{150+7*72+30},80 170,80 168,160" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6" marker-end="url(#a2)"/>'
b=f'<defs><marker id="a2" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>'+b
S['k16']=card(b,title=None)
S['k16']=S['k16'].replace('</svg>',txt(420,440,'ο 3ος ή ο 8ος τόμος πηγαίνει πρώτος',22)+'</svg>')
P=render(S,'/home/user/eisatopon-next/blog-tools/batches/b274/figs')
print(P)
