import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
S['k0']=card(txt(230,260,'8888',64,bold=True,fill=BLUE)+txt(345,205,'9999',30,bold=True,fill=BLUE)+txt(420,250,'?',60,bold=True,fill=RED)+txt(560,260,'9999',64,bold=True,fill=GREEN)+txt(675,205,'8888',30,bold=True,fill=GREEN),title='Ποια δύναμη είναι μεγαλύτερη;')
b=''
for i in range(11):
    x=110+(i%6)*125 if i<6 else 170+(i-6)*125
    y=170 if i<6 else 310
    b+=f'<circle cx="{x}" cy="{y-30}" r="22" fill="{BLUE}"/><rect x="{x-26}" y="{y-5}" width="52" height="60" rx="16" fill="{BLUE}"/>'
b+=txt(420,420,'11 παίκτες: έγγαμοι ή άγαμοι, επαγγελματίες ή ερασιτέχνες',22)
S['k2']=card(b,title='Η ενδεκάδα του κρίκετ')
b=f'<rect x="200" y="140" width="440" height="200" rx="16" fill="#fff" stroke="{INK}" stroke-width="4" stroke-dasharray="10 6"/>'+txt(420,215,'ΕΙΣΙΤΗΡΙΟ',28,bold=True,fill=BLUE)+txt(420,290,'4 3 2 | 5 4 0',52,bold=True)
b+=txt(420,400,'4 + 3 + 2 = 5 + 4 + 0 → τυχερό',26,bold=True,fill=GREEN)
S['k3']=card(b,title=None)
b=f'<rect x="300" y="70" width="240" height="320" fill="#cfd8dc" stroke="{INK}" stroke-width="3"/>'
for i in range(8): b+=f'<line x1="300" y1="{110+i*40}" x2="540" y2="{110+i*40}" stroke="#90a4ae" stroke-width="2"/>'
b+=f'<ellipse cx="640" cy="160" rx="28" ry="36" fill="#fff8e1" stroke="{INK}" stroke-width="3"/><ellipse cx="710" cy="160" rx="28" ry="36" fill="#fff8e1" stroke="{INK}" stroke-width="3"/>'+txt(420,425,"100 όροφοι",26,bold=True)+txt(675,240,'2 αυγά',24,bold=True)
S['k5']=card(b,title=None)
b=f'<polygon points="120,130 360,130 280,350 200,350" fill="#90caf9" stroke="{INK}" stroke-width="4"/><polygon points="560,130 640,130 720,350 480,350" fill="#90caf9" stroke="{INK}" stroke-width="4"/>'
b+=f'<rect x="232" y="350" width="16" height="40" fill="{INK}"/><rect x="592" y="350" width="16" height="40" fill="{INK}"/>'+txt(240,430,'Δεξαμενή Χ',26,bold=True)+txt(600,430,'Δεξαμενή Ψ',26,bold=True)+txt(240,250,'1000 λ',26,bold=True)+txt(600,250,'1000 λ',26,bold=True)
S['k6']=card(b,title='Ποια αδειάζει πρώτη;')
S['k7']=card(txt(420,210,'a ∗ b = ab + a + b',54,bold=True,fill=BLUE)+txt(420,320,'n = a ∗ b ;',44,bold=True,fill=ORANGE),title='Το γινόμενο με αστεράκι')
S['k11']=card(txt(420,190,'a + b − c',52,bold=True,fill=BLUE)+txt(420,260,'↓',40,bold=True)+txt(420,330,'a × b ÷ c',52,bold=True,fill=RED)+txt(420,410,'Ίδιο αποτέλεσμα;',28,bold=True),title=None)
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b290/figs'))
