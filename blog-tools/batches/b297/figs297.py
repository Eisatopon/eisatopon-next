import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=txt(420,130,'37',60,bold=True,fill=BLUE)+txt(420,185,'↓  2 × (3 + 7)',28,bold=True)+txt(420,240,'20',52,bold=True,fill=BLUE)+txt(420,290,'↓  2 × (2 + 0)',28,bold=True)+txt(420,345,'4',52,bold=True,fill=BLUE)+txt(420,400,'↓  …  μέρα 2025;',28,bold=True,fill=RED)
S['k4']=card(b,title=None)
b=f'<line x1="60" y1="120" x2="780" y2="170" stroke="{INK}" stroke-width="6"/>'+txt(700,120,'230 V',28,bold=True,fill=RED)
b+=f'<circle cx="420" cy="230" r="28" fill="#ffe0b2" stroke="{INK}" stroke-width="3"/><line x1="395" y1="215" x2="380" y2="148" stroke="{INK}" stroke-width="7"/><line x1="445" y1="215" x2="460" y2="152" stroke="{INK}" stroke-width="7"/>'
b+=f'<rect x="390" y="260" width="60" height="100" rx="18" fill="{BLUE}"/><line x1="405" y1="360" x2="400" y2="430" stroke="{INK}" stroke-width="8"/><line x1="435" y1="360" x2="440" y2="430" stroke="{INK}" stroke-width="8"/>'
S['k8']=card(b,title='Κρέμεται από ένα μόνο καλώδιο')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b297/figs'))
