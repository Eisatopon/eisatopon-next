import sys, math; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
# 0 ρολόι άγνωστων ωρών (χωρίς να φαίνεται το πλήθος)
b=f'<circle cx="420" cy="250" r="160" fill="#fff" stroke="{INK}" stroke-width="6"/>'
b+=txt(420,330,'; ώρες',40,BLUE,True)+f'<line x1="420" y1="250" x2="420" y2="130" stroke="{ORANGE}" stroke-width="8" stroke-linecap="round"/>'
b+=txt(420,440,'από την 1η ως την 9η = από τη 10η ως τη 2η',22)
S['k0']=card(b,title='Το ρολόι ενός άλλου πλανήτη')
# 5 κρυπτάριθμος με ελληνικά γράμματα
b=txt(330,200,'Α Β Γ Δ',64,BLUE,True)+f'<line x1="190" y1="235" x2="470" y2="235" stroke="{INK}" stroke-width="5"/>'+txt(330,310,'Ε Ζ Η',64,BLUE,True)+txt(600,270,'= 9',72,ORANGE,True)
b+=txt(420,400,'το ΕΖΗ διαιρείται με το 11 · κανένα ψηφίο 0 ή 9',22)
S['k5']=card(b,title='Ένας κρυπτάριθμος')
# 7 κλάσματα
b=txt(420,220,'3/2 × 5/4 × 17/16 × 257/256 × …',40,BLUE,True)+txt(420,320,'= 1,99…',52,ORANGE,True)+txt(420,400,'πόσα εννιάρια μετά την υποδιαστολή;',22)
S['k7']=card(b,title='Ένα γινόμενο που πλησιάζει το 2')
# 15 διαδοχικοί
b=txt(420,190,'… + … + … = 2022',48,BLUE,True)+txt(420,290,'διαδοχικοί θετικοί ακέραιοι',26)+txt(420,370,'όλοι οι δυνατοί τρόποι',24,ORANGE,True)
S['k15']=card(b,title='Αθροίσματα διαδοχικών αριθμών')
# 17 τρίγωνο ημερομηνίας
A=(200,370);B=(640,370);C=(330,170)
b=f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="#fff" stroke="{BLUE}" stroke-width="5"/>'
b+=txt(420,410,'22',28,INK,True)+txt(240,265,'9',28,INK,True)+txt(520,260,'ημέρα',26,ORANGE,True)
S['k17']=card(b,title='Σεπτέμβριος 2022: ημέρα, μήνας, έτος')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b279/figs'))
