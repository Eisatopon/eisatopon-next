import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
def judge(x,y,c,lab=None):
    s=f'<circle cx="{x}" cy="{y}" r="22" fill="{c}"/><rect x="{x-30}" y="{y+26}" width="60" height="70" rx="14" fill="{c}"/>'
    if lab: s+=txt(x,y+140,lab,22,INK,True)
    return s
b=f'<rect x="40" y="110" width="300" height="300" rx="16" fill="#fff" stroke="{BLUE}" stroke-width="3"/>'+txt(190,150,'Συνοπτικό',26,BLUE,True)+judge(190,210,BLUE,'p')
b+=f'<rect x="380" y="110" width="420" height="300" rx="16" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>'+txt(590,150,'Ειδικό (πλειοψηφία)',26,ORANGE,True)
b+=judge(470,210,BLUE,'p')+judge(590,210,BLUE,'p')+judge(710,210,GREY.replace('#cfd8e3','#9aa5b1'),'½')
S={'k18':card(b,title='Ένας δικαστής ή τρεις;')}
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b275/figs'))
