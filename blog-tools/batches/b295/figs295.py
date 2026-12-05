import sys,math; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=''
for i in range(3):
    x=200+i*220
    b+=f'<circle cx="{x}" cy="190" r="55" fill="#ffe0b2" stroke="{INK}" stroke-width="3"/><circle cx="{x-18}" cy="180" r="7" fill="{INK}"/><circle cx="{x+18}" cy="180" r="7" fill="{INK}"/><path d="M{x-25} 205 Q{x} 228 {x+25} 205" stroke="{INK}" stroke-width="4" fill="none"/><path d="M{x-40} 160 l25 25 M{x+15} 210 l25 -20" stroke="{RED}" stroke-width="6"/>'
    b+=f'<rect x="{x-60}" y="255" width="120" height="110" rx="30" fill="{[BLUE,ORANGE,GREEN][i]}"/>'
S['k1']=card(b,title='Τρεις σοφοί με βαμμένα πρόσωπα')
b=f'<circle cx="420" cy="250" r="150" fill="none" stroke="{GREY}" stroke-width="26"/>'
for k in range(6):
    a=math.radians(k*60+10); x=420+150*math.sin(a); y=250-150*math.cos(a)
    b+=f'<rect x="{x-18}" y="{y-18}" width="36" height="36" rx="6" fill="{[RED,BLUE,GREEN,ORANGE,BLUE,RED][k]}" stroke="{INK}" stroke-width="2"/>'
b+=txt(420,240,'κυκλικός δρόμος',24,bold=True)+txt(420,275,'31 km',30,bold=True,fill=BLUE)
S['k2']=card(b,title=None)
b=f'<circle cx="420" cy="260" r="150" fill="#90caf9" stroke="{INK}" stroke-width="3"/><circle cx="420" cy="260" r="175" fill="none" stroke="{ORANGE}" stroke-width="5" stroke-dasharray="10 6"/>'
b+=txt(420,270,'Γη',40,bold=True)+txt(420,62,'σχοινί: +1 μέτρο',26,bold=True,fill=ORANGE)
S['k4']=card(b,title=None)
S['k5']=card(txt(420,200,'α · β · γ = 36',56,bold=True,fill=BLUE)+txt(420,290,'α + β + γ = αριθμός σπιτιού',34,bold=True,fill=GREEN)+txt(420,370,'η μεγαλύτερη παίζει πιάνο',28,bold=True,fill=ORANGE),title='Οι ηλικίες των τριών κοριτσιών')
b=''
pos=[(420,140,'Αλίκη'),(260,340,'Βέτα'),(580,340,'Κλέων')]
for x,y,n in pos: b+=f'<circle cx="{x}" cy="{y}" r="62" fill="#fff" stroke="{INK}" stroke-width="4"/>'+txt(x,y+9,n,24,bold=True)
b+=f'<line x1="330" y1="340" x2="510" y2="340" stroke="{RED}" stroke-width="4"/>'+txt(420,325,'1ος γύρος',20,bold=True,fill=RED)
b+=txt(420,430,'ο νικητής αντιμετωπίζει την Αλίκη',24,bold=True)
S['k12']=card(b,title=None)
S['k17']=card(txt(420,190,'x > y > 1,   x + y ≤ 100',44,bold=True,fill=BLUE)+txt(250,290,'κ. Άθροισμα: x + y',28,bold=True,fill=GREEN)+txt(590,290,'κ. Γινόμενος: x · y',28,bold=True,fill=ORANGE)+txt(420,370,'«Δεν ξέρω» … «Το ήξερα» … «Τώρα ξέρω»',24),title=None)
b=''
for i in range(4):
    x=150+i*180; b+=f'<rect x="{x-60}" y="150" width="120" height="150" rx="12" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'+txt(x,250,'?',70,bold=True,fill=BLUE)
b+=txt(420,370,'βαθμοί 1 ως 6 · μέσος όρος 4',30,bold=True)
S['k18']=card(b,title='Τα τέσσερα διαγωνίσματα')
b=''
for (cx,cy) in [(270,300),(420,150),(570,300)]: b+=f'<circle cx="{cx}" cy="{cy}" r="150" fill="{BLUE}" fill-opacity="0.18" stroke="{BLUE}" stroke-width="3"/>'
for (cx,cy) in [(270,300),(420,150),(570,300)]: b+=f'<circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>'
b+=f'<rect x="405" y="285" width="30" height="30" fill="{RED}"/>'+txt(420,345,'κατασκήνωση',20,bold=True,fill=RED)
S['k19']=card(b,title=None,H=480)
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b295/figs'))
