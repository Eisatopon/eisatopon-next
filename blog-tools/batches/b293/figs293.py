import sys,math; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=''
for i,(c1,c2,c3) in enumerate([(RED,BLUE,ORANGE),(GREEN,'#f2c94c','#ffffff'),(RED,'#f2c94c',ORANGE)]):
    x=120+i*230
    b+=f'<rect x="{x-60}" y="140" width="200" height="150" rx="14" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="{x-45}" y="185" width="50" height="50" fill="{c1}" stroke="{INK}"/><circle cx="{x+40}" cy="210" r="25" fill="{c2}" stroke="{INK}"/><polygon points="{x+80},235 {x+130},235 {x+105},185" fill="{c3}" stroke="{INK}"/>'
b+=txt(420,350,'τετράγωνο: πράσινο ή κόκκινο · κύκλος: μπλε ή κίτρινος',22)+txt(420,385,'τρίγωνο: πορτοκαλί ή λευκό',22)
S['k0']=card(b,title='Πλακίδια με τρία σχήματα')
b=f'<path d="M150 300 Q420 80 690 300" stroke="{RED}" stroke-width="5" fill="none" stroke-dasharray="12 8"/><circle cx="150" cy="300" r="10" fill="{INK}"/><circle cx="690" cy="300" r="10" fill="{INK}"/>'
b+=txt(150,350,'Λονδίνο',26,bold=True)+txt(690,350,'Λος Άντζελες',26,bold=True)+txt(150,390,'αναχώρηση 10:15 (+55′)',20)+txt(690,390,'8 ώρες πίσω',20)+txt(420,170,'10 ώρες κρουαζιέρα, +5% ταχύτητα',22,bold=True,fill=BLUE)
S['k1']=card(b,title='Η πτήση με καθυστέρηση')
b=''
for i,(t,c,n) in enumerate([('φράουλα + μύρτιλο',RED,'38'),('φράουλα + λεμόνι',ORANGE,'53'),('μύρτιλο + λεμόνι',BLUE,'41')]):
    x=170+i*250
    b+=f'<rect x="{x-110}" y="150" width="220" height="150" rx="16" fill="#fff" stroke="{c}" stroke-width="5"/>'+txt(x,205,t,17,bold=True,fill=c)+txt(x,270,n,50,bold=True)
S['k3']=card(b,title='Καραμέλες τριών γεύσεων')
b=f'<polygon points="80,360 380,360 380,380 80,380" fill="#bcaaa4"/><rect x="120" y="140" width="180" height="220" fill="#fff" stroke="{INK}" stroke-width="4"/>'
b+=f'<rect x="300" y="355" width="120" height="10" fill="{GREY}"/><polygon points="420,360 780,297 780,380 420,380" fill="#a5d6a7" stroke="{INK}" stroke-width="2"/>'
b+=f'<line x1="300" y1="140" x2="440" y2="382" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6"/>'
b+=txt(60,255,'20 ft',20,bold=True)+txt(360,345,'8 ft',20,bold=True)+txt(640,300,'10°',22,bold=True)+txt(560,150,'ήλιος 60°',24,bold=True,fill=ORANGE)
S['k6']=card(b,title=None)
b=f'<rect x="220" y="150" width="400" height="170" rx="24" fill="{INK}"/>'+txt(420,265,'?:??',96,bold=True,fill='#ff7043')+txt(420,390,'κάθε ψηφίο κατά 1 μεγαλύτερο από το προηγούμενο',22)
S['k8']=card(b,title='Το ψηφιακό ρολόι')
b=f'<line x1="120" y1="250" x2="720" y2="250" stroke="{INK}" stroke-width="4"/>'
for i,(t,l) in enumerate([('1/10/2022','αγορά: 1,05 € ανά ομόλογο'),('30/9/2023','τόκος 5%'),('30/9/2024','τόκος 5%'),('30/9/2025','τόκος 5% + 1 €')]):
    x=120+i*200
    b+=f'<circle cx="{x}" cy="250" r="14" fill="{BLUE}"/>'+txt(x,220,t,20,bold=True)+txt(x,300,l,17)
b+=txt(420,380,'οι τόκοι κατατίθενται με επιτόκιο 3%',24,bold=True,fill=GREEN)
S['k9']=card(b,title='Η επένδυση του Γιάννη')
S['k11']=card(txt(420,230,'3/7 = 1/? + 1/? + …',58,bold=True,fill=BLUE)+txt(420,330,'διαφορετικά μοναδιαία κλάσματα',26),title='Αιγυπτιακά κλάσματα')
b=''
cells=['a','O','d','b','X','e','c','X','O']
for i,cc in enumerate(cells):
    x=300+(i%3)*80; y=110+(i//3)*80
    b+=f'<rect x="{x}" y="{y}" width="80" height="80" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'+txt(x+40,y+55,cc,44 if cc in 'XO' else 34,bold=cc in 'XO',fill=RED if cc=='X' else (INK if cc=='O' else GREY))
b+=txt(420,400,'Όποιος κάνει τρίλιζα χάνει · παίζει ο Χ',24,bold=True)
S['k12']=card(b,title=None)
S['k15']=card(txt(420,220,'20.000 (δεκαδικό)',50,bold=True,fill=BLUE)+txt(420,290,'↓',44)+txt(420,370,'; (δεκαεξαδικό)',50,bold=True,fill=ORANGE),title=None)
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b293/figs'))
