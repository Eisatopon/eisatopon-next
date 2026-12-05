import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=f'<rect x="60" y="230" width="720" height="110" fill="#90caf9"/><rect x="60" y="180" width="720" height="50" fill="#a5d6a7"/>'
b+=f'<line x1="600" y1="285" x2="240" y2="285" stroke="{BLUE}" stroke-width="5"/><polygon points="240,273 215,285 240,297" fill="{BLUE}"/>'+txt(420,320,'ρεύμα: ταχύτητα c',24,bold=True,fill=BLUE)
b+=f'<line x1="250" y1="160" x2="600" y2="160" stroke="{ORANGE}" stroke-width="5"/><polygon points="600,148 625,160 600,172" fill="{ORANGE}"/>'+txt(420,140,'περπάτημα: 1,5 c',24,bold=True,fill=ORANGE)
b+=f'<ellipse cx="330" cy="250" rx="34" ry="10" fill="{INK}"/><rect x="314" y="226" width="32" height="24" rx="4" fill="{INK}"/>'+f'<line x1="480" y1="255" x2="560" y2="245" stroke="#8d6e63" stroke-width="8"/>'
b+=txt(330,390,'καπέλο',22,bold=True)+txt(520,390,'ραβδί',22,bold=True)
S['k15']=card(b,title='Το καπέλο και το ραβδί')
b=f'<line x1="80" y1="380" x2="760" y2="380" stroke="{INK}" stroke-width="3"/><rect x="110" y="140" width="40" height="240" fill="#bcaaa4" stroke="{INK}" stroke-width="3"/>'
b+=f'<circle cx="130" cy="125" r="16" fill="{BLUE}"/>'+txt(80,265,'9',28,bold=True)
b+=f'<path d="M690 372 q15 -12 30 0 q15 12 30 0" stroke="{GREEN}" stroke-width="7" fill="none"/>'
b+=f'<line x1="130" y1="410" x2="720" y2="410" stroke="{RED}" stroke-width="3"/>'+txt(425,440,'27 πήχεις',26,bold=True,fill=RED)
b+=txt(130,95,'παγώνι',22,bold=True)+txt(720,345,'φίδι',22,bold=True)
S['k16']=card(b,title=None)
b=txt(420,190,'1, 2, 3, 4, 5, …, 299, 300',40,bold=True,fill=BLUE)+txt(420,280,'πολλαπλάσια του 3 ή του 5 ή του 7',30,bold=True,fill=ORANGE)+txt(420,360,'S = ;',44,bold=True)
S['k17']=card(b,title='Ένα άθροισμα σαν του νεαρού Γκάους')
b=f'<rect x="260" y="110" width="330" height="320" fill="#fff" stroke="{INK}" stroke-width="5"/>'+txt(425,95,'33',28,bold=True)+txt(625,280,'32',28,bold=True)+txt(425,280,'?',80,bold=True,fill=BLUE)
S['k19']=card(b,title=None)
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b287/figs'))
