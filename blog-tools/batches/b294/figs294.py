import sys,math; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
days=['Δε','Τρ','Τε','Πε','Πα','Σα','Κυ']
b=''
for r,(n,lie,c) in enumerate([('Μαρία',{1,3,5},RED),('Νίκος',{0,1,2},BLUE)]):
    y=150+r*120; b+=txt(150,y+38,n,28,bold=True,fill=c,anchor='end') if False else txt(110,y+38,n,26,bold=True,fill=c)
    for i,d in enumerate(days):
        x=190+i*85
        b+=f'<rect x="{x}" y="{y}" width="75" height="60" rx="8" fill="{"#ffcdd2" if i in lie else "#c8e6c9"}" stroke="{INK}"/>'+txt(x+37,y+40,d,24,bold=True)
b+=txt(420,410,'κόκκινο: λέει ψέματα · πράσινο: λέει αλήθεια',22)
S['k0']=card(b,title='Πότε λέει ψέματα ο καθένας')
def dodec(cx,cy,r,rot):
    pts=' '.join(f'{cx+r*math.cos(math.radians(rot+30*k)):.1f},{cy+r*math.sin(math.radians(rot+30*k)):.1f}' for k in range(12))
    return f'<polygon points="{pts}" fill="#f2c94c" stroke="{INK}" stroke-width="4"/>'
R=140; a=R*math.cos(math.radians(15))
b=dodec(420-a,260,R,15)+dodec(420+a,260,R,15)
yt=260-R*math.sin(math.radians(15))
b+=txt(420,yt-25,'θ',34,bold=True,fill=RED)
S['k7']=card(b,title='Δύο κανονικά δωδεκάγωνα πλάι πλάι')
nm=['Αντρέας','Βέτα','Χαρά','Δαβίδ','Ελένη','Φωτεινή','Γρηγόρης','Χαρίκλεια','Ιβάν']
rep={0:2,1:7,2:8,3:6,4:1,5:0,6:4,7:3,8:5}
b=''
for i,n in enumerate(nm):
    y=95+i*38; b+=txt(330,y,n,20,bold=True,anchor='end')+txt(420,y,'→',22,bold=True,fill=RED)+txt(510,y,nm[rep[i]],20,bold=True,anchor='start')
S['k12']=card(b,title=None)
S['k14']=card(txt(420,200,'Α Β Γ Δ Ε Ζ Η Θ Ι Κ Λ Μ',40,bold=True,fill=BLUE)+txt(420,270,'Ν Ξ Ο Π Ρ Σ Τ Υ Φ Χ Ψ Ω',40,bold=True,fill=GREEN)+txt(420,360,'κάθε νέο γράμμα δίπλα σε ήδη γραμμένο γείτονά του',22),title='Το ελληνικό αλφάβητο')
b=f'<line x1="100" y1="380" x2="740" y2="120" stroke="#5d4037" stroke-width="10" stroke-linecap="round"/><circle cx="100" cy="380" r="16" fill="#8d6e63"/>'
b+=f'<ellipse cx="520" cy="210" rx="22" ry="14" fill="{INK}"/>'+txt(190,425,'ρίζα: +1 cm/ώρα',22,bold=True)+txt(470,280,'ψείρα: 2 cm/ώρα',22,bold=True,fill=RED)+txt(660,215,'3 cm',24,bold=True,fill=BLUE)
S['k16']=card(b,title='Η ψείρα πάνω στην τρίχα')
b=f'<rect x="405" y="150" width="30" height="260" fill="#8d6e63"/><polygon points="440,170 650,170 690,205 650,240 440,240" fill="#f5deb3" stroke="{INK}" stroke-width="3"/><polygon points="400,260 190,260 150,295 190,330 400,330" fill="#f5deb3" stroke="{INK}" stroke-width="3"/>'
b+=txt(560,215,';',36,bold=True)+txt(280,305,';',36,bold=True)+txt(420,110,'Ένας δρόμος οδηγεί στη Ζωή και ένας στον Θάνατο',22,bold=True)
S['k17']=card(b,title=None)
b=''
for i,n in enumerate(['Γιάννης','Κώστας','Νίκος']):
    x=200+i*220; b+=f'<rect x="{x-70}" y="150" width="140" height="90" rx="12" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'+txt(x,190,n,22,bold=True)+txt(x,225,'10 €',24,bold=True,fill=BLUE)
b+=txt(420,310,'λογαριασμός 25 € · ρέστα 1 € στον καθένα · 2 € κράτησε',22,bold=True)+txt(420,370,'9 × 3 + 2 = 29 ;',40,bold=True,fill=RED)
S['k18']=card(b,title='Το χαμένο ευρώ')
S['k19']=card(txt(420,190,'a b c',60,bold=True,fill=BLUE)+txt(420,280,'ab + ac + ba + bc + ca + cb',34,bold=True)+txt(420,360,'÷ (a + b + c) = ;',40,bold=True,fill=RED),title='Ένα κόλπο με τριψήφιο αριθμό')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b294/figs'))
