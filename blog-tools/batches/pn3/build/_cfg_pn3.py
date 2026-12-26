import json as _j
SKIP={k:'Διαγράφηκε ήδη με το pn1/pn2' for k in (8,10,15,19,33)}
SKIP.update({3:'Διπλότυπο της 5952939441975718734 (10^6400…)',21:'Διπλότυπο της pn1#6 (24 ψηφία)'})
DRAFT={}
EXTDEL={}
_K=(6,11)
IMGFIX={k:f'fix_pn3_{k}.jpg' for k in _K}
_A=_j.load(open('/home/user/eisatopon-next/blog-tools/batches/pn3/build/alts.json'));ALT={k:_A[str(k)] for k in _K}
NEWT={12:'Ο Fermat και το 1601: Έτος γέννησης, πρώτος αριθμός και άθροισμα δύο τετραγώνων'}
OVR={}
