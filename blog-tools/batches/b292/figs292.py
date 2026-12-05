import sys,math; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
S['k0']=card(txt(420,230,'( ( ) ( ) ) ( ( ) )',60,bold=True,fill=BLUE)+txt(420,340,'Κάθε «(» κλείνει με ένα «)» που έρχεται μετά',24),title='Έγκυρες παρενθέσεις')
b=''
for i,(t,c) in enumerate([('Υπέρ',GREEN),('Κατά',RED),('Αποχή',GREY)]):
    x=200+i*220
    b+=f'<rect x="{x-80}" y="140" width="160" height="200" rx="14" fill="#fff" stroke="{c}" stroke-width="6"/>'+txt(x,250,t,30,bold=True,fill=c if c!=GREY else INK)
S['k11']=card(b+txt(420,400,'Τρεις προτάσεις, όλα τα μέλη παρόντα',24),title='Η γενική συνέλευση')
cx,cy,r=420,250,170
b=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="6"/>'
for h in range(1,13):
    a=math.radians(h*30); b+=txt(cx+135*math.sin(a),cy-135*math.cos(a)+12,str(h),30,bold=True)
m=23+1/13; ha=math.radians(7*30+m/2); ma=math.radians(6*m)
b+=f'<line x1="{cx}" y1="{cy}" x2="{cx+90*math.sin(ha)}" y2="{cy-90*math.cos(ha)}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
b+=f'<line x1="{cx}" y1="{cy}" x2="{cx+140*math.sin(ma)}" y2="{cy-140*math.cos(ma)}" stroke="{BLUE}" stroke-width="6" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>'
S['k13']=card(b,title=None)
b=''
b+=f'<rect x="120" y="150" width="400" height="180" rx="20" fill="#fff" stroke="{BLUE}" stroke-width="5"/>'+txt(320,260,'? άτομα',48,bold=True,fill=BLUE)
for i in range(2):
    x=640+i*80; b+=f'<circle cx="{x}" cy="190" r="26" fill="{ORANGE}"/><rect x="{x-30}" y="222" width="60" height="90" rx="18" fill="{ORANGE}"/>'
b+=txt(320,370,'στη σύσκεψη',24,bold=True,fill=BLUE)+txt(680,370,'δίδυμα',24,bold=True,fill=ORANGE)+txt(420,420,'μέσος όρος ηλικίας +7, μετά −3',24)
S['k15']=card(b,title=None)
b=''
for i,(n,p,c) in enumerate([('Μαρία','+10%',RED),('Γιάννης','+20%',BLUE),('Μέσος όρος','+14,5%',GREEN)]):
    x=200+i*220; hgt=[130,180,160][i]
    b+=f'<rect x="{x-50}" y="{360-hgt}" width="100" height="{hgt}" fill="{c}"/>'+txt(x,350-hgt,p,28,bold=True,fill=c)+txt(x,395,n,24,bold=True)
S['k17']=card(b,title='Οι αυξήσεις των μισθών')
b=f'<rect x="210" y="110" width="420" height="260" fill="#fff" stroke="{INK}" stroke-width="3"/><line x1="420" y1="110" x2="420" y2="370" stroke="{INK}" stroke-width="3"/><line x1="210" y1="240" x2="630" y2="240" stroke="{INK}" stroke-width="3"/>'
b+=txt(315,95,'Χημεία',24,bold=True)+txt(525,95,'Φυσική',24,bold=True)+txt(195,185,'Γαλλικά',22,bold=True,anchor='end')+txt(195,315,'Γερμανικά',22,bold=True,anchor='end')
b+=txt(525,190,'12',40,bold=True,fill=BLUE)+txt(315,190,'?',40,bold=True,fill=RED)+txt(315,320,'?',40,bold=True,fill=RED)+txt(525,320,'?',40,bold=True,fill=RED)
S['k19']=card(b,title=None)
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b292/figs'))
