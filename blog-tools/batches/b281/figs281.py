import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
b=''
for i in range(3):
    x=170+i*250; b+=f'<rect x="{x-80}" y="120" width="160" height="240" rx="10" fill="{BLUE if i!=1 else ORANGE}"/><circle cx="{x+50}" cy="250" r="9" fill="#fff"/>'+txt(x,400,str(i+1),30,INK,True)
S['k0']=card(b,title='Τρεις πόρτες: αλλάζεις ή μένεις;')
b=txt(420,200,'3   9   5',56,BLUE,True)+txt(420,290,'12   17',44,ORANGE,True)+txt(420,370,'παράδειγμα: αριθμοί και ενδιάμεσα αθροίσματα',22)
S['k1']=card(b,title='Τα ψηφία 1 ως 9 στον πίνακα')
b=txt(420,200,'; ; : ; ; : ; ;',56,BLUE,True)+txt(420,300,'πέντε ενδείξεις',30,INK,True)+txt(420,360,'κάθε ψηφίο 0–9 ακριβώς τρεις φορές',24,ORANGE)
S['k2']=card(b,title='Ψηφιακό ρολόι')
b=''
for i in range(14):
    x=60+i*52; c=[BLUE,ORANGE][(i//3)%2]
    b+=f'<rect x="{x}" y="200" width="40" height="60" fill="{c}"/><polygon points="{x-4},200 {x+20},172 {x+44},200" fill="{c}"/>'
b+=f'<rect x="40" y="275" width="760" height="30" fill="#9aa5b1"/>'+txt(420,370,'σπίτια σε απόσταση 11 ή 16 θέσεων: ίδιο χρώμα',22)
S['k8']=card(b,title='Τα σπίτια της παραλίας')
b=f'<rect x="170" y="160" width="500" height="120" rx="14" fill="{INK}"/>'+txt(420,245,'3 4 2 1 5',64,'#fff',True)+txt(420,340,'πέντε διαδοχικά ψηφία · γύρος 40.000 km',24,ORANGE)
S['k9']=card(b,title='Ο χιλιομετρητής του Φιλέα Φογκ')
b=txt(240,200,'Γήινοι',34,BLUE,True)+txt(240,260,'20 δάχτυλα',26)+txt(600,200,'Αρειανοί',34,RED,True)+txt(600,260,'+6 όντα',26)+txt(420,360,'αλλά ένα δάχτυλο λιγότερο συνολικά',24,ORANGE)
S['k14']=card(b,title='Η πρώτη διάσκεψη Γης–Άρη')
b=txt(230,170,'Βίκτωρας',30,BLUE,True)+txt(610,170,'Φαίδρα',30,RED,True)
for i,t in enumerate(['«Είμαι 14»','«Η Φ. είναι 12»','«Η Φ. λέει ψέματα»']): b+=txt(230,220+i*50,t,22)
for i,t in enumerate(['«Είμαι 13»','«Ο Β. είναι 13»','«Ο Β. λέει ψέματα»']): b+=txt(610,220+i*50,t,22)
S['k16']=card(b,title='Έξι δηλώσεις')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b281/figs'))
