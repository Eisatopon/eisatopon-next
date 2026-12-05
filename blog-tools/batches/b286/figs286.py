import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=f'<rect x="60" y="90" width="720" height="60" fill="#a5d6a7"/><rect x="60" y="150" width="720" height="220" fill="#90caf9"/><rect x="60" y="370" width="720" height="60" fill="#a5d6a7"/>'
b+=f'<line x1="300" y1="150" x2="300" y2="370" stroke="#fff" stroke-width="3" stroke-dasharray="8 6"/><line x1="560" y1="150" x2="560" y2="370" stroke="#fff" stroke-width="3" stroke-dasharray="8 6"/>'
b+=f'<circle cx="300" cy="250" r="9" fill="{RED}"/>'+txt(360,245,'575 m',24,bold=True,fill=RED)+f'<line x1="285" y1="150" x2="285" y2="250" stroke="{RED}" stroke-width="3"/>'
b+=f'<circle cx="560" cy="300" r="9" fill="{ORANGE}"/>'+txt(620,345,'320 m',24,bold=True,fill=ORANGE)+f'<line x1="575" y1="300" x2="575" y2="370" stroke="{ORANGE}" stroke-width="3"/>'
b+=txt(300,135,'1η συνάντηση',22,bold=True)+txt(560,415,'2η συνάντηση',22,bold=True)
S['k8']=card(b,title=None)
b=f'<rect x="60" y="300" width="720" height="110" fill="#90caf9"/><path d="M300 300 L540 300 L510 350 L330 350 Z" fill="#8d6e63"/>'
for i,t in enumerate(['λύκος','λύκος','σκύλος','κατσίκα','λάχανο']):
    x=120+i*150
    b+=f'<rect x="{x-62}" y="150" width="124" height="60" rx="12" fill="#fff" stroke="{INK}" stroke-width="3"/>'+txt(x,190,t,24,bold=True)
b+=txt(420,110,'Βάρκα: εσύ και δύο επιβάτες',26,bold=True)
S['k9']=card(b,title=None)
b=txt(420,220,'X = ? ? ? ?',80,bold=True,fill=BLUE)+txt(420,320,'Πρώτο ψηφίο: 1, 2, 3, 4  ή  5, 6, 7, 8, 9;',28)
S['k12']=card(b,title='Το πρώτο ψηφίο της απόστασης')
b=''
for i,(f,l) in enumerate([('Αλέξανδρος','Α…'),('Βασίλης','Β…'),('Γιάννης','Γ…'),('Δημήτρης','Δ…')]):
    y=110+i*80
    b+=f'<rect x="150" y="{y}" width="260" height="60" rx="10" fill="#fff" stroke="{BLUE}" stroke-width="3"/>'+txt(280,y+40,f,26,bold=True)
    b+=f'<rect x="480" y="{y}" width="200" height="60" rx="10" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>'+txt(580,y+40,'επώνυμο '+l,24,bold=True)
S['k13']=card(b,title=None)
b=''
for i,(n,t) in enumerate([('Ελισάβετ','2'),('Γιάννης','3'),('Κατερίνα','4'),('Ιγνάτιος','3'),('Βιολέτα','5')]):
    x=100+i*160
    b+=f'<rect x="{x-65}" y="130" width="130" height="110" rx="16" fill="#fff" stroke="{BLUE}" stroke-width="3"/><polygon points="{x-10},240 {x+10},240 {x},265" fill="#fff" stroke="{BLUE}" stroke-width="3"/>'+txt(x,205,t,56,bold=True,fill=RED)+txt(x,310,n,22,bold=True)
b+=txt(420,390,'«… από εμάς είναι ψεύτες!»',26)
S['k17']=card(b,title='Πόσοι λένε ψέματα;')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b286/figs'))
