import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=''
for i in range(11):
    b+=f'<line x1="{270+i*30}" y1="90" x2="{270+i*30}" y2="390" stroke="{INK}" stroke-width="2"/><line x1="270" y1="{90+i*30}" x2="570" y2="{90+i*30}" stroke="{INK}" stroke-width="2"/>'
b+=f'<rect x="620" y="200" width="30" height="270" fill="{BLUE}" opacity="0.8"/>'.replace('270" fill','270" fill') 
b=b.replace(f'<rect x="620" y="200" width="30" height="270" fill="{BLUE}" opacity="0.8"/>',f'<rect x="640" y="105" width="30" height="270" fill="{BLUE}" opacity="0.85"/>')+txt(655,420,'1 × 9',24,bold=True)+txt(420,430,'10 × 10',26,bold=True)
S['k7']=card(b,title=None)
b=''
for i,(t,c) in enumerate([('κουάκερ',BLUE),('αυγά',ORANGE),('τηγανίτες',GREEN)]):
    x=170+i*250
    b+=f'<circle cx="{x}" cy="220" r="85" fill="#fff" stroke="{c}" stroke-width="8"/>'+txt(x,230,t,28,bold=True,fill=c)
b+=txt(420,380,'14 πρωινά, ποτέ το ίδιο δύο μέρες στη σειρά',26)
S['k13']=card(b,title='Τα πρωινά της Μαρίας')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b288/figs'))
