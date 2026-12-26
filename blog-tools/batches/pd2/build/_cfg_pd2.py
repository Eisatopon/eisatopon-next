import json as _j
_d='Διαγράφηκε ήδη με το pd1'
SKIP={10:_d,13:_d,30:_d,38:_d,42:_d,45:_d,
14:'Διπλότυπο της #4 (δύο φάκελοι)',16:'Διπλότυπο της pd3#14 / pd5#24 (Banach–Tarski)',17:'Διπλότυπο της 5084333720825418911 (Monty Hall)',19:'Διπλότυπο της pd5#44 (0/0=2)',28:'Διπλότυπο της #23 (Burali-Forti)'}
DRAFT={}
EXTDEL={'337206667197738600':'Διπλότυπο της pd2 #3 Parrondo (pd3#21)','2105303577416842335':'Διπλότυπο της pd2 #34 Fermi (pd4#3)'}
_K=(0,5,15,46,47)
IMGFIX={k:f'fix_pd2_{k}.jpg' for k in _K}
_A=_j.load(open('/home/user/eisatopon-next/blog-tools/batches/pd2/build/alts.json'));ALT={k:_A[str(k)] for k in _K}
NEWT={11:'Οι δίδυμοι Scott και Mark Kelly: Πόσο λιγότερο γέρασε εκείνος που έζησε στο Διάστημα;',49:'Το παράδοξο της Αγίας Πετρούπολης με τον Lewis Carroll: Πόσο αξίζει το παιχνίδι;'}
OVR={}
