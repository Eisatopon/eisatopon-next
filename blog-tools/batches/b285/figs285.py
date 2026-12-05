import sys,math; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=txt(420,200,'1, 2, 3, …, 99, 100, …',44,bold=True,fill=BLUE)+txt(420,280,'…, 2024, 2025',44,bold=True,fill=BLUE)+txt(420,370,'Κάθε χρονιά από το 1 μ.Χ. ως το 2025',24)
S['k2']=card(b,title='Το γιγάντιο χρονολόγιο')
b=''
days=['Δε','Τρ','Τε','Πε','Πα','Σα','Κυ']
for i,d in enumerate(days):
    x=175+i*70
    b+=f'<rect x="{x-32}" y="90" width="64" height="44" fill="{BLUE if d!="Πε" else ORANGE}"/>'+txt(x,121,d,22,fill='#fff',bold=True)
    for r in range(5): b+=f'<rect x="{x-32}" y="{140+r*56}" width="64" height="50" fill="#fff" stroke="{GREY}" stroke-width="2"/>'

S['k3']=card(b,title=None)
b=''
for i in range(5):
    x=110+i*155
    b+=f'<rect x="{x}" y="140" width="110" height="140" rx="10" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="{x+48}" y="280" width="14" height="90" fill="#8d6e63"/>'+txt(x+55,235,'?',60,bold=True,fill=BLUE)
S['k5']=card(b,title='Πέντε κριτές, πέντε βαθμοί')
D=[('Μαΐου',[14,15,18]),('Ιουνίου',[16,19]),('Ιουλίου',[12,15]),('Αυγούστου',[12,14,16])]
b=''
for i,(m,ds) in enumerate(D):
    y=130+i*75
    b+=txt(230,y+12,m,28,bold=True,anchor='end')
    for j,d in enumerate(ds): b+=f'<rect x="{270+j*110}" y="{y-25}" width="90" height="50" rx="10" fill="#fff" stroke="{BLUE}" stroke-width="3"/>'+txt(315+j*110,y+10,str(d),26,bold=True)
S['k11']=card(b,title='Οι δέκα πιθανές ημερομηνίες')
b=f'<rect x="170" y="150" width="500" height="150" rx="18" fill="#fff" stroke="{INK}" stroke-width="6"/><rect x="170" y="150" width="60" height="150" rx="18" fill="{BLUE}"/>'+txt(200,240,'GR',22,fill='#fff',bold=True)
b=f'<rect x="170" y="150" width="500" height="150" rx="18" fill="#fff" stroke="{INK}" stroke-width="6"/>'+txt(420,262,'23 – 45',90,bold=True)
b+=txt(420,380,'Βάλε σύμβολα ανάμεσα στα ψηφία για να γίνει ισότητα',24)
S['k14']=card(b,title='Το παιχνίδι με τις πινακίδες')
b=f'<rect x="300" y="100" width="240" height="280" rx="16" fill="#fff" stroke="{INK}" stroke-width="4"/><rect x="300" y="100" width="240" height="70" rx="16" fill="{RED}"/><rect x="300" y="140" width="240" height="30" fill="{RED}"/>'+txt(420,148,'Παρασκευή',32,fill='#fff',bold=True)+txt(420,320,'13',130,bold=True,fill=INK)
S['k16']=card(b,title=None)
b=f'<circle cx="420" cy="250" r="150" fill="#b71c1c" stroke="{INK}" stroke-width="3"/><circle cx="420" cy="250" r="75" fill="#f5deb3" stroke="{INK}" stroke-width="3"/>'
b+=f'<line x1="420" y1="250" x2="495" y2="250" stroke="{INK}" stroke-width="3"/><line x1="495" y1="250" x2="570" y2="250" stroke="#fff" stroke-width="3"/>'+txt(457,240,'r',26,bold=True)+txt(532,240,'r',26,bold=True,fill='#fff')
b+=f'<path d="M420 100 Q440 40 500 30" stroke="{GREEN}" stroke-width="6" fill="none"/>'
S['k18']=card(b,title=None)
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b285/figs'))
