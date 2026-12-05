import sys,math; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
P='#7b3fa0'; PL='#a678c4'
# k5 cube, three purple faces meeting at a corner (top, front, right)
cx,cy,a=420,250,150
top=f'{cx-a},{cy-60} {cx},{cy-120} {cx+a},{cy-60} {cx},{cy}'
b=f'<polygon points="{top}" fill="{PL}" stroke="{INK}" stroke-width="3"/>'
b+=f'<polygon points="{cx-a},{cy-60} {cx},{cy} {cx},{cy+160} {cx-a},{cy+100}" fill="{P}" stroke="{INK}" stroke-width="3"/>'
b+=f'<polygon points="{cx},{cy} {cx+a},{cy-60} {cx+a},{cy+100} {cx},{cy+160}" fill="#5e2d7d" stroke="{INK}" stroke-width="3"/>'
b+=txt(cx-a-30,cy+30,'n',28,bold=True)+txt(cx+a+30,cy+30,'n',28,bold=True)+txt(cx-a/2-20,cy+150,'n',28,bold=True)
S['k5']=card(b,title='Κύβος με τρεις βαμμένες έδρες')
# k6 five doors
b=''
for i in range(5):
    x=90+i*140
    b+=f'<rect x="{x}" y="110" width="100" height="220" rx="6" fill="#8d6e63" stroke="{INK}" stroke-width="3"/><circle cx="{x+82}" cy="225" r="6" fill="#ffd54f"/>'+txt(x+50,160,str(i+1),34,fill='#fff',bold=True)
b+=txt(420,390,'Πέντε δωμάτια, πέντε τραπέζια, πέντε δάσκαλοι',24)
S['k6']=card(b,title='Το ξενοδοχείο των δασκάλων')
# k10 signpost
b=f'<rect x="405" y="90" width="22" height="320" fill="#8d6e63"/>'
b+=f'<polygon points="430,120 700,120 740,160 700,200 430,200" fill="#f5deb3" stroke="{INK}" stroke-width="3"/>'+txt(575,172,'Μεσοχώρι',30,bold=True)
b+=f'<polygon points="400,230 140,230 100,270 140,310 400,310" fill="#f5deb3" stroke="{INK}" stroke-width="3"/>'+txt(255,282,'Κεντρόπολη',30,bold=True)
S['k10']=card(b,title=None)
# k12 numbers without 7
b=txt(420,170,'1, 2, 3, 4, 5, 6,',40,bold=True)+txt(420,250,'8, 9, 10, …, 16, 18, …',40,bold=True)+txt(420,330,'…, 2023, 2024',40,bold=True)
b+=f'<line x1="250" y1="390" x2="590" y2="390" stroke="{RED}" stroke-width="0"/>'+txt(420,410,'χωρίς κανέναν αριθμό με ψηφίο 7',24,fill=RED)
S['k12']=card(b,title=None)
# k16 five fives
b=''
for i in range(5): b+=f'<rect x="{110+i*130}" y="150" width="100" height="130" rx="14" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'+txt(160+i*130,245,'5',80,fill=BLUE,bold=True)
for i in range(4): b+=txt(225+i*130,230,'?',34,fill=ORANGE,bold=True)
b+=txt(420,370,'Πέντε πεντάρια και πράξεις ανάμεσά τους',26)
S['k16']=card(b,title=None)
# k18 two equal circles overlapping, chord XY
R=140; cy=262; d=97  # half distance between centers ~ scaled 12/37*... use real ratio: centers 24 apart vs r 37
d=R*24/37
c1=420-d/2; c2=420+d/2; h=R*35/37
b=f'<circle cx="{c1}" cy="{cy}" r="{R}" fill="#ffd54f" stroke="{INK}" stroke-width="3"/>'
b+=f'<circle cx="{c2}" cy="{cy}" r="{R}" fill="#78909c" fill-opacity="0.92" stroke="{INK}" stroke-width="3"/>'
b+=f'<line x1="420" y1="{cy-h}" x2="420" y2="{cy+h}" stroke="#fff" stroke-width="3" stroke-dasharray="8 6"/>'
b+=txt(420,cy-h-12,'X',26,bold=True)+txt(420,cy+h+32,'Y',26,bold=True)
S['k18']=card(b,title='Ήλιος και Σελήνη στη φωτογραφία')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b283/figs'))
