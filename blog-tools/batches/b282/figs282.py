import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=f'<rect x="60" y="330" width="720" height="16" fill="#8d6e63"/>'
for i,n in enumerate(['τσίλι','μοσχοκάρυδο','ρίγανη','τζίντζερ','πιπέρι']):
    x=130+i*145; b+=f'<rect x="{x-50}" y="130" width="100" height="200" rx="14" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="{x-50}" y="130" width="100" height="30" rx="10" fill="{INK}"/>'
    b+=f'<text x="{x}" y="250" text-anchor="middle" font-size="19" font-weight="bold" fill="{BLUE}" transform="rotate(-90 {x} 245)">{n}</text>'+txt(x,390,str(i+1),26,ORANGE,True)
S['k2']=card(b,title='Τα μπαχαρικά στο ράφι')
b=''
for i,(n,c) in enumerate([('Α',BLUE),('Β',RED),('Γ',GREEN)]):
    x=200+i*220; b+=f'<circle cx="{x}" cy="190" r="34" fill="{c}"/><rect x="{x-40}" y="230" width="80" height="100" rx="18" fill="{c}"/>'+txt(x,200,n,30,'#fff',True)
b+=txt(420,400,'Α: 12 παιχνίδια · Β: 8 · Γ: 14',26,INK,True)
S['k4']=card(b,title='Τρεις παίκτες, ένα τραπέζι')
pts=[(0,0),(12,0),(12,12),(0,12)]
b=''
for t in range(13):
    b+=f'<line x1="{300+t*20}" y1="100" x2="{300+t*20}" y2="340" stroke="{GREY}" stroke-width="2"/><line x1="300" y1="{100+t*20}" x2="540" y2="{100+t*20}" stroke="{GREY}" stroke-width="2"/>'
b+=f'<rect x="300" y="100" width="240" height="240" fill="none" stroke="{INK}" stroke-width="4"/>'+txt(420,400,'Τετράγωνο σε πλέγμα 12 × 12',24)
S['k9']=card(b,title='Ένα τετράγωνο κομμένο σε κομμάτια')
b=f'<rect x="300" y="250" width="240" height="150" fill="#fff" stroke="{BLUE}" stroke-width="4"/><rect x="340" y="150" width="160" height="100" fill="#fff" stroke="{BLUE}" stroke-width="4"/><rect x="380" y="100" width="80" height="50" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'
b+=txt(600,340,'3 m',24)+txt(540,215,'2 m',24)+txt(500,135,'1 m',24)
S['k15']=card(b,title='Πύργος από τρεις κύβους')
b=''
for r in range(8):
    for c in range(8):
        if (r+c)%2: b+=f'<rect x="{260+c*40}" y="90+{r*40}" width="40" height="40" fill="{INK}"/>'.replace('90+','') if False else f'<rect x="{260+c*40}" y="{90+r*40}" width="40" height="40" fill="{INK}"/>'
b+=f'<rect x="260" y="90" width="320" height="320" fill="none" stroke="{INK}" stroke-width="3"/>'
S['k16']=card(b,title=None)
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b282/figs'))
