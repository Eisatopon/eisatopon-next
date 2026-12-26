from lib import *
from sympy import factorint,isprime
fo=lambda X,Y,ww,h,t,z=40,c=w: f'<foreignObject x="{X}" y="{Y}" width="{ww}" height="{h}"><div style="color:{c};font-size:{z}px;text-align:center">{t}</div></foreignObject>'
def house(X,Y,c,k=1): return G([(X-24*k,Y+20*k),(X-24*k,Y-6*k),(X,Y-30*k),(X+24*k,Y-6*k),(X+24*k,Y+20*k)],c,w,3)
# 3235
s=Ci(600,385,215,'none',bl,12)
for i in range(6):
    t=pi*i/3;s+=house(600+215*sin(t),385-215*cos(t),a)
    t+=pi/6;s+=T(600+268*sin(t),395-268*cos(t),'?',38,y,b=1)
s+=T(600,380,'31 km',46,w,b=1)+T(600,425,'κυκλικός δρόμος',25,gr)
S(3235,'Έξι σπίτια σε κυκλικό δρόμο',s,'Κυκλικός δρόμος 31 km με έξι σπίτια και ερωτηματικά στη θέση των αποστάσεων ανάμεσά τους','Ακέραιες αποστάσεις, διαφορετικές για κάθε ζεύγος σπιτιών (σχήμα ενδεικτικό)')
ds=lambda n:2*sum(map(int,str(n)));assert ds(123)==12 and ds(3)==6
H(3363,'Διπλάσιο άθροισμα ψηφίων','<div class=r><div class=bx><div class=s style="margin:0 0 10px">Ο κανόνας</div><div class=m>$123\\to 2\\cdot(1+2+3)=12$</div><div class=m>$3\\to 2\\cdot 3=6$</div></div></div><table style="margin-top:44px;font-size:34px"><tr><th>Μέρα</th><td>0</td><td>1</td><td>2</td><td>…</td><td>2025</td></tr><tr><th>Αριθμός</th><td>37</td><td>?</td><td>?</td><td>…</td><td style="color:#7fe0c3">?</td></tr></table>','Ο κανόνας με το διπλάσιο άθροισμα ψηφίων, π.χ. 123 δίνει 12, και πίνακας ημερών που αρχίζει από το 37')
# 3611
def pr(u,v,z): return (170+u*88+v*62,585-z*88-v*38)
E=lambda p,q,c=w,t=3,d='':L(*pr(*p),*pr(*q),c,t,d)
s=G([pr(0,0,0),pr(0,3,0),pr(0,3,3),pr(0,0,3)],a,'none',0,.2)+G([pr(7.5,0,0),pr(7.5,3,0),pr(7.5,3,3),pr(7.5,0,3)],g,'none',0,.2)
for p,q in(((0,0,0),(7.5,0,0)),((0,0,3),(7.5,0,3)),((0,3,3),(7.5,3,3)),((0,0,0),(0,0,3)),((7.5,0,0),(7.5,0,3)),((7.5,3,0),(7.5,3,3)),((0,0,3),(0,3,3)),((7.5,0,3),(7.5,3,3)),((7.5,0,0),(7.5,3,0))): s+=E(p,q)
for p,q in(((0,3,0),(0,0,0)),((0,3,0),(7.5,3,0)),((0,3,0),(0,3,3))): s+=E(p,q,gr,2,'8 8')
sp_,fl=(0,1.5,2.75),(7.5,1.5,.25)
s+=E(sp_,(0,1.5,3),y,4)+E(fl,(7.5,1.5,0),y,4)+D(*pr(*sp_),a,12)+D(*pr(*fl),g,12)
u,v=pr(*sp_);s+=L(u,v-16,u,150,a,2,'4 6')+T(u-60,135,'αράχνη: 25 cm κάτω από την οροφή',25,a,'start')
u,v=pr(*fl);s+=L(u,v+14,u,612,g,2,'4 6')+T(u-225,640,'μύγα: 25 cm πάνω από το πάτωμα',25,g,'start')
s+=T(480,628,'7,5 m',30,w)+T(955,570,'3 m',30,w,'start')+T(1032,330,'3 m',30,w,'start')
S(3611,'Αράχνη εναντίον μύγας',s,'Αίθουσα 7,5 × 3 × 3 m με την αράχνη ψηλά στον έναν μικρό τοίχο και τη μύγα χαμηλά στον απέναντι','Πώς φτάνει στη μύγα περπατώντας μόνο 10 m;')
s=''
for i,(n,h,c,t) in enumerate((('κόκκινες',86,'#e2574c','14% λιγότερες'),('μπλε',100,'#4f8fe6','βάση σύγκρισης'),('κίτρινες',114,'#ffd23f','14% περισσότερες'))):
    X=300+i*300;hh=h*3.3;s+=R(X-80,570-hh,160,hh,c,'none',0,10)+T(X,608,n,30,w)+T(X,645,t,23,gr)
s+=L(170,240,1030,240,bl,2,'8 8');assert abs(570-330-240)<1e-9
S(3932,'Καραμέλες σε τρία χρώματα',s,'Τρεις στήλες για κόκκινες, μπλε και κίτρινες καραμέλες: 14% λιγότερες και 14% περισσότερες από τις μπλε','Τι ποσοστό όλων των καραμελών είναι οι κίτρινες;')
pw=sorted({b**e for b in range(1,7) for e in range(2,6) if b**e<=36});assert pw==[1,4,8,9,16,25,27,32,36];assert [n for n in pw if n+1 in pw and n>1]==[8]
s=Ar(60,470,1150,470,gr,3)
for n in range(1,37):
    X=70+n*29;s+=L(X,462,X,478,gr,2)
    if n in pw: c=y if n in(8,9) else bl;s+=D(X,470,c,12 if n in(8,9) else 9)+T(X+(-6 if n==8 else 6 if n==9 else 0),520,n,26,c)
s+=fo(100,130,1000,100,'$a^p-b^q=1$',60)+fo(100,250,1000,100,'$3^2-2^3=9-8=1$',50,y)
S(3984,'Διαδοχικές τέλειες δυνάμεις',s,'Η εξίσωση aᵖ − b^q = 1, η λύση 3² − 2³ = 1 και οι τέλειες δυνάμεις ως το 36 πάνω σε αριθμητική ευθεία','Τέλειες δυνάμεις ως το 36: μόνο το 8 και το 9 είναι διαδοχικοί')
N=[7,13,21,29,34,42,56,67,78,93]
from itertools import combinations
P=[(sum(p),p,q) for r_ in(2,3) for p in combinations(N,r_) for q in combinations(N,3) if sum(p)==sum(q) and p<q and not set(p)&set(q)]
print(P[:8]);t,p,q=next(z for z in P if len(z[1])==2) if any(len(z[1])==2 for z in P) else P[0]
s=''
for i,n in enumerate(N):
    c=a if n in p else g if n in q else dk;X=105+i*110;s+=R(X-44,150,88,80,c,c,2,12,.35)+T(X,202,n,34)
s+=T(600,340,' + '.join(map(str,p))+f' = {t}',46,a)+T(600,420,' + '.join(map(str,q))+f' = {t}',46,g)
s+=T(600,530,'2¹⁰ − 1 = 1023 μη κενά υποσύνολα',31,w)+T(600,585,'το πολύ 945 δυνατά αθροίσματα',31,w)
assert 2**10-1==1023 and sum(range(90,100))==945
S(4213,'Δύο υποσύνολα με το ίδιο άθροισμα',s,f'Δέκα αριθμοί κάτω από το 100 και δύο ξένα υποσύνολά τους, με διαφορετικά χρώματα, που έχουν άθροισμα {t}','Παράδειγμα με δέκα αριθμούς μικρότερους από το 100')
import sympy as sp
x=sp.symbols('x');assert sp.expand((x-2)*(x**2+2*x+2)+9-(x**3-2*x+5))==0
H(4228,'Θεώρημα υπολοίπου','<div class="m b">$f(x)=(x-k)\\,q(x)+f(k)$</div><div class=s>Το υπόλοιπο της διαίρεσης του f(x) με το x − k είναι f(k)</div><div class=bx style="margin-top:44px"><div class=s style="margin:0 0 8px">Παράδειγμα: k = 2</div><div class=m>$x^3-2x+5=(x-2)(x^2+2x+2)+9$</div><div class=m>$f(2)=2^3-2\\cdot2+5=9$</div></div>','Η ταυτότητα f(x) = (x − k)q(x) + f(k) και παράδειγμα διαίρεσης του x³ − 2x + 5 με το x − 2')
from mpmath import quad,exp,mpf
assert abs(quad(lambda t:(exp(-2*t)-exp(-3*t))/t,[0,1,60])-log(1.5))<1e-9
H(4830,'Το ολοκλήρωμα του Frullani','<div class="m" style="font-size:44px">$\\displaystyle\\int_0^{\\infty}\\frac{f(ax)-f(bx)}{x}\\,dx=\\bigl(f(\\infty)-f(0)\\bigr)\\ln\\frac ab$</div><div class=s>a, b θετικοί και f με πεπερασμένα όρια στο 0 και στο άπειρο</div><div class=bx style="margin-top:44px"><div class=s style="margin:0">Παράδειγμα με f(x) = e<sup>−x</sup>, a = 2, b = 3</div><div class=m>$\\displaystyle\\int_0^{\\infty}\\frac{e^{-2x}-e^{-3x}}{x}\\,dx=\\ln\\frac32$</div></div>','Ο τύπος του ολοκληρώματος του Frullani με παρονομαστή x και παράδειγμα με εκθετικές συναρτήσεις')
H(4952,'Μαθηματικά Προσανατολισμού Γ΄ Λυκείου','<div style="font-size:92px;font-weight:bold;margin:20px 0">9 Θέματα Β</div><div class=s style="font-size:34px">για επανάληψη</div><div class=r style="margin-top:50px;font-size:28px;gap:18px">'+''.join(f'<div class=bx style="padding:16px 20px;border-color:{c}">{t}</div>' for t,c in(('αντίστροφη',a),('όρια',g),('ασύμπτωτες',bl),('Bolzano',y),('Rolle',a)))+'</div>','Κάρτα με τίτλο 9 Θέματα Β για επανάληψη και θεματικές: αντίστροφη, όρια, ασύμπτωτες, Bolzano, Rolle')
H(5450,'Ολυμπιάδα Βιετνάμ 1981','<div class="m" style="margin:50px 0;font-size:42px">$\\dfrac1{\\cos^2 10^\\circ}+\\dfrac1{\\sin^2 20^\\circ}+\\dfrac1{\\sin^2 40^\\circ}-\\dfrac1{\\cos^2 45^\\circ}=\\;?$</div><div class=s style="font-size:32px">Χωρίς υπολογιστή τσέπης</div>','Η παράσταση με τα αντίστροφα τετράγωνα συνημιτόνων και ημιτόνων των 10°, 20°, 40° και 45°, Βιετνάμ 1981')
# 5904
k=92;ox,oy=110,610;s=''
for i in range(6): s+=L(ox+i*k,oy,ox+i*k,oy-5*k,dk,2)+L(ox,oy-i*k,ox+5*k,oy-i*k,dk,2)
s+=D(ox,oy,g,11)+D(ox+5*k,oy-5*k,a,11)+T(ox-8,oy+38,'(0,0)',28,g)+T(ox+5*k+18,oy-5*k-18,'(5,5)',28,a)
s+=Ar(ox,oy,ox+k-6,oy,y,5)+Ar(ox,oy,ox,oy-k+6,y,5)+Ar(ox,oy,ox+k-6,oy-k+6,y,5)
s+=T(700,200,'Βήματα: δεξιά, πάνω, διαγώνια',27,y,'start')
s+=T(700,290,'Επιτρέπεται',27,g,'start')+Ar(720,390,790,390,g,5)+Ar(795,390,860,325,g,5)
s+=T(960,290,'Απαγορεύεται',27,a,'start')+Ar(980,390,1050,390,a,5)+Ar(1055,390,1055,320,a,5)
s+=T(700,500,'Καμία στροφή ορθής γωνίας',27,w,'start')+T(700,550,'Πόσες διαδρομές υπάρχουν;',27,w,'start')
S(5904,'Διαδρομές σε πλέγμα',s,'Πλέγμα από το (0,0) ως το (5,5) με τα τρία επιτρεπτά βήματα και παράδειγμα απαγορευμένης ορθής στροφής')
s=''
for i,c in enumerate(['#e2574c']*2+['#4f8fe6']*3+['#ffd23f']): s+=Ci(225+i*150,230,55,c,w,4)
s+=T(300,335,'2 κόκκινες',28,gr)+T(675,335,'3 μπλε',28,gr)+T(975,335,'1 κίτρινη',28,gr)
for i,(n,t) in enumerate((('Χαράλαμπος','ίσως καμία'),('Υβόννη','τουλάχιστον μία'),('Ζαχαρίας','τουλάχιστον μία'))): s+=R(95+i*350,430,310,140,bl,bl,3,18,.12)+T(250+i*350,490,n,32,y)+T(250+i*350,540,t,27,w)
S(5935,'Πώς μοιράζονται οι καραμέλες;',s,'Δύο κόκκινες, τρεις μπλε και μία κίτρινη καραμέλα, και οι όροι για τον Χαράλαμπο, την Υβόννη και τον Ζαχαρία')
from sympy import primerange
import numpy as np
pv=1.0
N_=2*10**6;sv=np.ones(N_,bool);sv[:2]=0
for i in range(2,int(N_**.5)+1):
    if sv[i]: sv[i*i::i]=0
q_=np.nonzero(sv)[0].astype(float);v_=float(np.exp(np.log1p(-q_/(q_**3-1)).sum()));print(v_);assert abs(v_-.57596)<1e-5
H(6631,'Η σταθερά του Stephens','<div class="m b" style="margin:44px 0">$\\displaystyle C_S=\\prod_{p}\\left(1-\\frac{p}{p^3-1}\\right)$</div><div style="font-size:46px;color:#7fe0c3">= 0,57596…</div><div class=s style="margin-top:44px">Το γινόμενο απλώνεται σε όλους τους πρώτους αριθμούς p</div>','Ο ορισμός της σταθεράς του Stephens ως γινομένου σε όλους τους πρώτους και η τιμή 0,57596')
# 6908
import random
random.seed(5);bf=list(range(1,13));af=bf[:];random.shuffle(af)
pos=lambda L_,v:L_.index(v);pairs=[(i,j) for i in bf for j in bf if i!=j and (pos(bf,j)-pos(bf,i))%12==(pos(af,j)-pos(af,i))%12]
assert pairs;i_,j_=pairs[0];gap=(pos(bf,j_)-pos(bf,i_))%12-1;print('6908',pairs[0],gap,af);s=''
for cx,Ls,t in((310,bf,'Πριν το διάλειμμα'),(890,af,'Μετά το διάλειμμα')):
    s+=Ci(cx,390,125,bl,w,4,'',.2)+T(cx,130,t,30,w)
    for n,v in enumerate(Ls): X,Y=cx+185*sin(pi*n/6),390-185*cos(pi*n/6);c=y if v in(i_,j_) else dk;s+=Ci(X,Y,33,c,w,3)+T(X,Y+10,v,27,'#12304f' if c==y else w)
S(6908,'Δώδεκα άνθρωποι σε στρογγυλό τραπέζι',s,'Δύο στρογγυλά τραπέζια με δώδεκα αριθμημένες θέσεις, πριν και μετά το διάλειμμα, και ένα ζεύγος χρωματισμένο',f'Παράδειγμα: από τον {i_} ως τον {j_}, δεξιόστροφα, μεσολαβούν και τις δύο φορές {gap} άτομα')
# 6996
X,Y,s=axes(110,370,0,250,-1,1,4,190,range(50,251,50),(-1,1))
s+=fn(X,Y,lambda v:cos(sqrt(v)),0,250,a,1500)
for m in(1,2): v=(2*pi*m)**2;s+=L(X(v),Y(0),X(v),Y(1),y,2,'6 6')+D(X(v),Y(1))+T(X(v),Y(1)-16,('4π²','16π²')[m-1],28,y)
s+=D(X(0),Y(1))
S(6996,'Η συνάρτηση cos√x',s,'Το γράφημα του συνημιτόνου της √x για x από 0 ως 250, με μέγιστα στα 0, 4π² και 16π² που απομακρύνονται','Η απόσταση ανάμεσα στα μέγιστα μεγαλώνει συνεχώς')
if __name__=='__main__': save()
