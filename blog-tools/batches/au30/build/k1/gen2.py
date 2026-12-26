def tl(items,z=27): return tb([[f'<span style="color:{y};white-space:nowrap">{p}</span>',f'<b style="white-space:nowrap">{q}</b>',r_] for p,q,r_ in items],None,z,'left')
card(398,'Ποιος εφηύρε την Άλγεβρα;',tl([('1900–1600 π.Χ.','Βαβυλώνιοι','δευτεροβάθμιες εξισώσεις'),('1650 π.Χ.','Αιγύπτιοι','μέθοδος ψευδούς θέσης'),('3ος αι. μ.Χ.','Διόφαντος','πρώιμος συμβολισμός'),('9ος αι.','αλ-Χουαρίζμι','ο όρος «al-jabr»'),('11ος αι.','Ομάρ Καγιάμ','κυβικές εξισώσεις με γεωμετρία'),('16ος αι.','Viète','γράμματα για γνωστά και άγνωστα'),('17ος αι.','Descartes','αναλυτική γεωμετρία')]),'Χρονολόγιο της άλγεβρας από τους Βαβυλώνιους και τον Διόφαντο ως τον αλ-Χουαρίζμι, τον Viète και τον Descartes','Μια μακρά πορεία, όχι ένας εφευρέτης')
card(1760,'Η ιστορία της παραγώγου',tl([('287–212 π.Χ.','Αρχιμήδης','εμβαδά και όγκοι'),('1114–1185','Bhāskara II','στιγμιαία ταχύτητα πλανητών'),('1135–1213','al-Tūsī','μέγιστα κυβικών πολυωνύμων'),('1643–1727','Newton','μέθοδος των ροών'),('1646–1716','Leibniz','ο συμβολισμός dy/dx'),('1789–1857','Cauchy','η έννοια του ορίου'),('1815–1897','Weierstrass','αυστηρές αποδείξεις')]),'Χρονολόγιο από τον Αρχιμήδη και τον Bhāskara II ως τον Newton, τον Leibniz, τον Cauchy και τον Weierstrass')
card(580,'Ρίζες με γινόμενο από 3 έως 73',M(r'x^2-(2m-3)\,x+2m+1=0',52)+M(r'3\le x_1x_2\le73,\qquad m\in\mathbb Z',46)+M(r'S=x_1+x_2',46),'Η εξίσωση x² − (2m − 3)x + 2m + 1 = 0, η συνθήκη για το γινόμενο των ριζών και το άθροισμα S','Ποιο είναι το άθροισμα όλων των δυνατών τιμών του S;')
def vec(u,v,t1,c):
    o=(150,190) if c!=a else (170,190);k=42;s=AR(*o,o[0]+u[0]*k,o[1]-u[1]*k,g,6)+AR(*o,o[0]+v[0]*k,o[1]-v[1]*k,y,6)
    d_=u[0]*v[0]+u[1]*v[1]
    if d_==0: s+=RA(o,(u[0],-u[1]),(v[0],-v[1]),20)
    tx=lambda q:f'({q[0]}, {q[1]})'.replace('-','−')
    return f'<div style="border:3px solid {c};border-radius:16px;padding:14px;width:350px"><div style="color:{c};font-size:28px;font-weight:bold">{t1}</div>'+S(s,340,260)+f'<div style="font-size:25px;line-height:1.5"><span style="color:{g}">x = {tx(u)}</span><br><span style="color:{y}">y = {tx(v)}</span><br>⟨x, y⟩ = {str(d_).replace("-","−")}</div></div>'
card(674,'Εσωτερικό γινόμενο: ⟨x, y⟩ = x₁y₁ + x₂y₂',row(vec((3,1),(2,2),'θετικό',b),vec((3,1),(-1,3),'μηδέν: κάθετα','#cfe0f2'),vec((3,1),(-3,1),'αρνητικό',a),gap=24),'Τρία ζεύγη διανυσμάτων με εσωτερικό γινόμενο θετικό, μηδέν και αρνητικό')
card(870,'Από τον λογάριθμο στη δύναμη',M(r'\log_b x=y\quad\Longleftrightarrow\quad b^{\,y}=x',62)+'<div style="height:24px"></div>'+M(r'\log_2 8=3\quad\text{αφού}\quad 2^3=8',42),'Η ισοδυναμία log με βάση b του x ίσον y και b στη δύναμη y ίσον x, με παράδειγμα το 2³ = 8','Άσκηση: (log₅49)(log₇125) = ;')
A3,B3=sp.symbols('A B');assert sp.expand((A3**2+2*B3**2+2*A3*B3)*(A3**2+2*B3**2-2*A3*B3)-A3**4-4*B3**4)==0
card(922,'Τρία εργαλεία για πολυώνυμα','<div style="display:flex;flex-direction:column;gap:14px">'+box('Ταυτότητα Sophie Germain',M(r'a^4+4b^4=(a^2+2b^2+2ab)(a^2+2b^2-2ab)',31),b,1080)+box('Ρητές ρίζες','Αν το κλάσμα p/q (ανάγωγο) είναι ρίζα πολυωνύμου με ακέραιους συντελεστές: p | a₀ και q | aₙ',y,1080)+box('Κριτήριο Eisenstein','p πρώτος, p | a₀, …, aₙ₋₁, p ∤ aₙ, p² ∤ a₀ ⇒ ανάγωγο στους ρητούς',a,1080)+'</div>','Η ταυτότητα Sophie Germain, το θεώρημα ρητών ριζών και το κριτήριο του Eisenstein για πολυώνυμα')
x4,y4,z4=2.2,3.2,4.6;a4,b4,c4=y4+z4,z4+x4,x4+y4;k=62;Bp=(60,400);Cp=(60+a4*k,400);cb=(a4**2+c4**2-b4**2)/(2*a4*c4);Ap=(60+c4*cb*k,400-c4*sqrt(1-cb*cb)*k)
sm=x4+y4+z4;In=tuple((a4*Ap[i]+b4*Bp[i]+c4*Cp[i])/(2*sm) for i in(0,1));ri=sqrt(x4*y4*z4/sm)*k;lp=lambda P,Q,t:(P[0]+(Q[0]-P[0])*t,P[1]+(Q[1]-P[1])*t)
Dd,Ee,Fg=lp(Bp,Cp,y4/a4),lp(Cp,Ap,z4/b4),lp(Ap,Bp,x4/c4);assert all(abs(math.dist(In,q)-ri)<1e-6 for q in(Dd,Ee,Fg))
s=CI(*In,ri,'#cfe0f2',4)
for P_,Q1,Q2,c,n_ in [(Ap,Ee,Fg,a,'x'),(Bp,Fg,Dd,b,'y'),(Cp,Dd,Ee,y,'z')]:
    for Q in(Q1,Q2):
        m=lp(P_,Q,.5);v=(m[0]-In[0],m[1]-In[1]);l=math.hypot(*v);s+=L(*P_,*Q,c,7)+T(m[0]+v[0]/l*28,m[1]+v[1]/l*28,n_,c,36)
s+=''.join(D(*q,7,'#fff') for q in(Dd,Ee,Fg))+T(Ap[0],Ap[1]-24,'A','#fff',30)+T(34,410,'B','#fff',30)+T(Cp[0]+26,410,'C','#fff',30)
card(1089,'Αντικατάσταση Ravi',row(S(s,600,450),'<div style="align-self:center">'+M(r'\begin{aligned}a&=y+z\\b&=z+x\\c&=x+y\end{aligned}',46)+M(r'x,y,z>0',40)+'</div>',gap=60),'Τρίγωνο με τον εγγεγραμμένο κύκλο του: οι εφαπτόμενες από τις κορυφές έχουν μήκη x, y, z','Math Marathon 2026 · Ανισότητες, Μέρος 4')
xx=sp.symbols('t');assert sp.rem(xx**3-2*xx+5,(xx-1)*(xx-3),xx)==11*xx-7
card(1144,'Υπόλοιπο της διαίρεσης με (x − a)(x − b)',M(r'f(x)=(x-a)(x-b)\,q(x)+\underbrace{Ax+B}_{\text{υπόλοιπο}}',44)+M(r'f(a)=Aa+B\qquad f(b)=Ab+B',42)+M(r'A=\frac{f(a)-f(b)}{a-b},\qquad B=\frac{b\,f(a)-a\,f(b)}{b-a}',40),'Η ταυτότητα της διαίρεσης με (x − a)(x − b) και οι τύποι για τους συντελεστές A και B του υπολοίπου')
X5=sp.symbols('x y z');schur=lambda n:sum(X5[i]**n*(X5[i]-X5[(i+1)%3])*(X5[i]-X5[(i+2)%3]) for i in range(3))
assert sp.expand(schur(1)-(sum(v**3 for v in X5)+3*X5[0]*X5[1]*X5[2]-X5[0]*X5[1]*(X5[0]+X5[1])-X5[1]*X5[2]*(X5[1]+X5[2])-X5[2]*X5[0]*(X5[2]+X5[0])))==0
card(1186,'Η ανισότητα του Schur',M(r'x^n(x-y)(x-z)+y^n(y-z)(y-x)+z^n(z-x)(z-y)\ge0',36)+f'<div style="font-size:28px;margin:18px;color:{y}">Για n = 1:</div>'+M(r'x^3+y^3+z^3+3xyz\ge xy(x+y)+yz(y+z)+zx(z+x)',36),'Η ανισότητα του Schur στη γενική μορφή με εκθέτη n και η ισοδύναμη μορφή της για n = 1','x, y, z θετικοί πραγματικοί αριθμοί')
card(1237,'Να αποδειχθεί, για a, b, c, d &gt; 0',M(r'\begin{aligned}&\frac{1}{a^4+b^4+c^4+abcd}+\frac{1}{b^4+c^4+d^4+abcd}\\[14px]+\,&\frac{1}{c^4+d^4+a^4+abcd}+\frac{1}{d^4+a^4+b^4+abcd}\;\le\;\frac{1}{abcd}\end{aligned}',36),'Άθροισμα τεσσάρων κλασμάτων με παρονομαστές όπως a⁴ + b⁴ + c⁴ + abcd, μικρότερο ή ίσο του 1/(abcd)')
p5=[(150+125*cos(rd(90+72*i)),150-125*sin(rd(90+72*i))) for i in range(5)];ed5=list(itertools.combinations(range(5),2));assert len(ed5)==comb(5,2)==10
card(1373,'Συνδυαστική: με πόσους τρόπους;',row(box('Μεταθέσεις',M(r'n!=1\cdot2\cdot3\cdots n',36)+'4 βιβλία σε σειρά:<br>4! = 24 τρόποι',a,500),box('Συνδυασμοί',M(r'\binom nk=\frac{n!}{k!\,(n-k)!}',36)+'5 άτομα, όλες οι χειραψίες:<br>5 ανά 2 = 10',b,500))+S(''.join(L(*p5[i],*p5[j],'#cfe0f2',3) for i,j in ed5)+''.join(D(*q,13,b) for q in p5),300,285),'Οι τύποι των μεταθέσεων και των συνδυασμών και πέντε σημεία ενωμένα ανά δύο με δέκα γραμμές')
from mpmath import mp,mpf;mp.dps=50
hg=mp.exp(mp.pi*mp.sqrt(163));assert abs(hg-mpf('262537412640768743.99999999999925'))<mpf('1e-14')
phm=(1+mp.sqrt(5))/2;p30=phm**30;assert abs(p30-1860498)<1e-6;print('phi30',p30,'cos355',mp.cos(355)+1);cs=mp.cos(355)+1;assert abs(cs-4.5e-10)<5e-11
card(1397,'Αριθμητικές συμπτώσεις',M(r'2^3+1=3^2',42)+M(r'e^{\pi\sqrt{163}}\approx262\,537\,412\,640\,768\,743{,}999\,999\,999\,999\,25',36)+M(r'\varphi^{30}\approx1\,860\,497{,}999\,999\,5\qquad\varphi=\tfrac{1+\sqrt5}{2}',36)+M(r'\pi\approx\frac{22}{7}\qquad\cos 355\approx-1',38),'Τέσσερις συμπτώσεις: 2³ + 1 = 3², ο αριθμός e^(π√163), η τριακοστή δύναμη της χρυσής τομής και το 22/7',)
assert abs(p30-mpf('1860497.9999995'))<1e-7
A6=(80,30);B6=(560,400);B7=(700,400);yL=math.dist(A6,B6);dv=((B7[0]-80)/math.dist(A6,B7),(370)/math.dist(A6,B7));Dp=(80+dv[0]*yL,30+dv[1]*yL)
s=PL([A6,(80,400),B6],'#fff',5,g,True,o=.25)+PL([B6,B7,Dp],y,4,y,True,o=.5)+L(80,30,*Dp,b,5)+L(80,400,700,400,'#fff',5)+RA((80,400),(1,0),(0,-1))+T(52,215,'a','#fff',38,it=True)+T(320,430,'x','#fff',38,it=True)+T(630,430,'dx',y,34,it=True)+T(285,255,'y','#fff',38,it=True)+T(390,175,'y',b,38,it=True)+T(702,350,'dy',y,34,it=True)
card(1614,'Μικρή αύξηση dx της κάθετης x',row(S(s,760,450),'<div style="align-self:center">'+M(r'\frac{dy}{dx}=\frac xy',46)+M(r'y\,dy=x\,dx',38)+M(r'y^2=x^2+a^2',42)+'</div>'),'Ορθογώνιο τρίγωνο με κάθετη a, βάση x και υποτείνουσα y· το μικρό κίτρινο τρίγωνο έχει πλευρές dx και dy','Το μικρό τρίγωνο είναι, στο όριο, όμοιο με το μεγάλο')
assert 36*30==1080 and 36*2==72
s=f'<rect x="90" y="60" width="750" height="260" fill="{g}" fill-opacity=".5" stroke="#fff" stroke-width="4"/><rect x="840" y="60" width="120" height="260" fill="{a}" fill-opacity=".6" stroke="#fff" stroke-width="4"/>'+T(465,30,'30',y,40)+T(900,30,'2',y,40)+T(50,190,'36',y,40)+T(465,190,'36 × 30 = 1080','#fff',44)+T(900,170,'36 × 2','#fff',26)+T(900,210,'= 72','#fff',28)
card(1868,'36 × 32 με διάσπαση: 32 = 30 + 2',S(s,1000,340)+M(r'36\times32=36\times30+36\times2',46),'Ορθογώνιο 36 × 32 χωρισμένο σε δύο μέρη, 36 × 30 = 1080 και 36 × 2 = 72','Τέλος προσθέτουμε τα δύο μερικά γινόμενα')
rr=2/sqrt(15);RR=4*rr;assert abs(RR*RR-rr*rr-4)<1e-9;k=112;O=(290,250);mr=(RR+rr)/2
big=arc(*O,RR*k,90,270);inn=arc(O[0],O[1]-(RR-rr)/2*k,mr*k,90,270);sml=arc(*O,rr*k,90,-90);rout=arc(O[0],O[1]+(RR-rr)/2*k,mr*k,90,-90)
s=PL(big+rout[::-1]+sml+inn[::-1],'#fff',4,b,True,o=.75)+L(O[0],O[1]-RR*k,O[0],O[1]+RR*k,'#fff',3)+AR(O[0],O[1]-rr*k,O[0]-2*k,O[1]-rr*k,y,4)+AR(O[0]-60,O[1]-rr*k,O[0],O[1]-rr*k,y,4)+T(O[0]-95,O[1]-rr*k-26,'2',y,40)+RA((O[0],O[1]-rr*k),(-1,0),(0,1),18)+D(*O,7,'#fff')
card(2298,'Τέσσερα ημικύκλια',row(S(s,520,500),'<div style="align-self:center;text-align:left;font-size:32px;line-height:1.6;width:480px">Το μεγαλύτερο και το μικρότερο ημικύκλιο έχουν κοινό κέντρο.<br><br>Πόσο είναι το σκιασμένο εμβαδόν;</div>'),'Σκιασμένο σχήμα σε μορφή έλικα από τέσσερα ημικύκλια, με σημειωμένη οριζόντια απόσταση 2')
A7,B7_,C7=(60,430),(640,430),(230,60)
sd7=[math.dist(B7_,C7),math.dist(A7,C7),math.dist(A7,B7_)];pr7=sum(sd7);I7=tuple((sd7[0]*A7[i]+sd7[1]*B7_[i]+sd7[2]*C7[i])/pr7 for i in(0,1));r7=430-I7[1]
ar=abs((B7_[0]-A7[0])*(C7[1]-A7[1]))/2;R7=sd7[0]*sd7[1]*sd7[2]/4/ar;ox=350;oy=430-sqrt(R7*R7-290**2)
assert abs(math.dist((ox,oy),C7)-R7)<1e-6
s='<g transform="translate(150,-10) scale(.8)">'+CI(ox,oy,R7,'#cfe0f2',3)+CI(*I7,r7,b,4)+PL([A7,B7_,C7],y,6,'none',True)+D(*I7,7,b)+D(ox,oy,7,'#cfe0f2')+'</g>'
card(2571,'Γενικεύσεις κλασικών θεωρημάτων',S(s,860,515),'Τρίγωνο με τον περιγεγραμμένο και τον εγγεγραμμένο κύκλο του, εικόνα για αρχείο ευκλείδειας γεωμετρίας','Ευκλείδεια γεωμετρία · αρχείο στα αγγλικά')
# σφαίρα
nr=lambda v:np.array(v)/np.linalg.norm(v)
P0=nr([.35,-.35,.87]);e1=nr(np.cross([0,1,0],P0));e2=np.cross(P0,e1);aL,bL=.75,.85
Va=cos(aL)*P0+sin(aL)*(-e1);Vb=cos(bL)*P0+sin(bL)*e2;cL=math.acos(Va@Vb);assert abs(cos(cL)-cos(aL)*cos(bL))<1e-9
def gc(U,V_,n=60):
    w=math.acos(U@V_);return [(sin(w*(1-t))*U+sin(w*t)*V_)/sin(w) for t in np.linspace(0,1,n)]
pj=lambda v:(260+235*v[0],250-235*v[1]);ar3=[gc(P0,Va),gc(Va,Vb),gc(Vb,P0)];assert min(p[2] for q_ in ar3 for p in q_)>0
s=CI(260,250,235,'#cfe0f2',4,'#1d4468')
for lat in(-60,-30,0,30,60):
    pp_=[Rx(.35)@np.array([cos(rd(lat))*sin(t),sin(rd(lat)),cos(rd(lat))*cos(t)]) for t in np.linspace(0,2*pi,200)];s+=''.join(PL([pj(u),pj(v)],'#4f7ea8',1.5) for u,v in zip(pp_,pp_[1:]) if u[2]>0 and v[2]>0)
for lon in range(0,180,30):
    pp_=[Rx(.35)@np.array([sin(t)*sin(rd(lon)),cos(t),sin(t)*cos(rd(lon))]) for t in np.linspace(0,2*pi,200)];s+=''.join(PL([pj(u),pj(v)],'#4f7ea8',1.5) for u,v in zip(pp_,pp_[1:]) if u[2]>0 and v[2]>0)
s+=PL([pj(p) for q_ in ar3 for p in q_],y,5,b,True,o=.5)
u1,u2=gc(P0,Va)[8],gc(P0,Vb)[7];cr=nr(u1+u2-P0);s+=PL([pj(u1),pj(cr),pj(u2)],'#fff',3)
ce=nr(P0+Va+Vb)
for q_,n_ in zip(ar3,'acb'): m=pj(q_[30]);c0_=pj(ce);v=(m[0]-c0_[0],m[1]-c0_[1]);l=math.hypot(*v);s+=T(m[0]+v[0]/l*28,m[1]+v[1]/l*28,n_,y,38,it=True)
card(2882,'Πυθαγόρειο θεώρημα πάνω σε σφαίρα',row(S(s,520,500),'<div style="align-self:center"><div style="font-size:28px">Στο επίπεδο</div>'+M(r'c^2=a^2+b^2',44)+'<div style="font-size:28px;margin-top:30px">Στη σφαίρα ακτίνας 1</div>'+M(r'\cos c=\cos a\cdot\cos b',44)+'</div>',gap=60),'Σφαίρα με ορθογώνιο σφαιρικό τρίγωνο πλευρών a, b, c και η σχέση cos c = cos a · cos b')
# 3027
def X_(p,q,r_,s_):
    d=(p[0]-q[0])*(r_[1]-s_[1])-(p[1]-q[1])*(r_[0]-s_[0]);u=p[0]*q[1]-p[1]*q[0];v=r_[0]*s_[1]-r_[1]*s_[0];return ((u*(r_[0]-s_[0])-(p[0]-q[0])*v)/d,(u*(r_[1]-s_[1])-(p[1]-q[1])*v)/d)
def col(p,q,r_): return abs((q[0]-p[0])*(r_[1]-p[1])-(q[1]-p[1])*(r_[0]-p[0]))<1e-5
def ext(p,q,m=20): l=math.dist(p,q);return (p[0]-(q[0]-p[0])*m/l,p[1]-(q[1]-p[1])*m/l,q[0]+(q[0]-p[0])*m/l,q[1]+(q[1]-p[1])*m/l)
A8,B8,C8=(30,90),(150,66),(330,30);A9,B9,C9=(30,330),(180,330+20*150/295),(325,350);E8,F8,G8=X_(A8,B9,A9,B8),X_(A8,C9,A9,C8),X_(B8,C9,B9,C8);assert col(E8,F8,G8)
s1=L(*ext(A8,C8),'#fff',3)+L(*ext(A9,C9),'#fff',3)+''.join(L(*p,*q,c,2.5) for p,q,c in[(A8,B9,g),(A9,B8,g),(A8,C9,b),(A9,C8,b),(B8,C9,a),(B9,C8,a)])+L(*ext(E8,G8,55),y,5)+''.join(D(*p,7,'#fff') for p in(A8,B8,C8,A9,B9,C9))+''.join(D(*p,8,y) for p in(E8,F8,G8))
s1+=''.join(T(p[0],p[1]+d_,n_,'#fff',24) for p,n_,d_ in[(A8,'A',-24),(B8,'B',-24),(C8,'C',24),(A9,"A′",26),(B9,"B′",26),(C9,"C′",26)])
random.seed(5);bst=None
for _ in range(40000):
    O8=(0,random.uniform(100,300));t1=[(random.uniform(80,180),random.uniform(0,390)) for _ in range(3)];kt=[random.uniform(1.4,2.6) for _ in range(3)]
    t2_=[(O8[0]+(p[0]-O8[0])*k_,O8[1]+(p[1]-O8[1])*k_) for p,k_ in zip(t1,kt)]
    try: Z=[X_(t1[u],t1[v],t2_[u],t2_[v]) for u,v in((0,1),(1,2),(0,2))]
    except ZeroDivisionError: continue
    al_=[O8]+t1+t2_+Z
    if min(p[0] for p in al_)<0 or max(p[0] for p in al_)>340 or min(p[1] for p in al_)<0 or max(p[1] for p in al_)>380: continue
    sc=min(math.dist(p,q) for p,q in itertools.combinations(al_,2));A_r=lambda t:abs((t[1][0]-t[0][0])*(t[2][1]-t[0][1])-(t[2][0]-t[0][0])*(t[1][1]-t[0][1]))
    sc=min(sc,A_r(t1)/90)
    if bst is None or sc>bst[0]: bst=(sc,O8,t1,t2_)
sc,O8,t1,t2_=bst;print('des',sc)
Pd,Qd,Rd=X_(t1[0],t1[1],t2_[0],t2_[1]),X_(t1[1],t1[2],t2_[1],t2_[2]),X_(t1[0],t1[2],t2_[0],t2_[2]);assert col(Pd,Qd,Rd);DES=(O8,t1,t2_,Pd,Qd,Rd)
cc_=(175,120,155,100);an8=[200,255,320,160,75,20]
E_=[(cc_[0]+cc_[2]*cos(rd(t)),cc_[1]-cc_[3]*sin(rd(t))) for t in(155,95,30,205,265,335)]
AA,BB,CC,DD_,EE_,FF_=E_;p1,p2,p3=X_(AA,EE_,BB,DD_),X_(AA,FF_,CC,DD_),X_(BB,FF_,CC,EE_);assert col(p1,p2,p3)
s3='<g transform="translate(0,70)">'+f'<ellipse cx="{cc_[0]}" cy="{cc_[1]}" rx="{cc_[2]}" ry="{cc_[3]}" fill="none" stroke="#fff" stroke-width="3"/>'+''.join(L(*p,*q,c,2.5) for p,q,c in[(AA,EE_,g),(BB,DD_,g),(AA,FF_,b),(CC,DD_,b),(BB,FF_,a),(CC,EE_,a)])+L(*ext(p1,p3,90),y,5)+''.join(D(*p,7,'#fff') for p in E_)+''.join(D(*p,8,y) for p in(p1,p2,p3))+'</g>'
print('desargues',DES)
xs=[p[0] for p in[O8,Pd,Qd,Rd]+t1+t2_];ysx=[p[1] for p in[O8,Pd,Qd,Rd]+t1+t2_];kk=min(330/(max(xs)-min(xs)),340/(max(ysx)-min(ysx)));q_=lambda p:(10+(p[0]-min(xs))*kk,15+(p[1]-min(ysx))*kk)
s2=''.join(L(*q_(O8),*q_(p),'#cfe0f2',1.5) for p in t2_)+''.join(L(*q_(t[i]),*q_(X9),'#cfe0f2',1.5) for t in(t1,t2_) for i,X9 in((0,Pd),(1,Pd),(1,Qd),(2,Qd),(0,Rd),(2,Rd)))+PL([q_(p) for p in t2_],a,4,a,True,o=.35)+PL([q_(p) for p in t1],b,4,b,True,o=.6)
pts9=sorted([q_(Pd),q_(Qd),q_(Rd)],key=lambda p:p[1]);s2+=L(*ext(pts9[0],pts9[2],12),y,5)+''.join(D(*p,8,y) for p in pts9)+D(*q_(O8),8,'#fff')
cp=lambda t,s:f'<div><div style="font-size:32px;margin-bottom:12px">{t}</div>'+S(s,350,395)+'</div>'
card(3027,'Θεωρήματα της προβολικής γεωμετρίας',row(cp('Πάππος',s1),cp('Desargues',s2),cp('Pascal',s3),gap=30),'Τα σχήματα των θεωρημάτων του Πάππου, του Desargues και του Pascal, με τα τρία συνευθειακά σημεία','Με κίτρινο: τα τρία συνευθειακά σημεία κάθε θεωρήματος')
tr11=str(11**11);wr='285311760611';sw=[wr[:i]+wr[i+1]+wr[i]+wr[i+2:] for i in range(11)];assert tr11 in sw
card(3165,'Ποια είναι η σωστή τιμή του 11<sup>11</sup>;','<div style="font-size:32px;margin-bottom:26px">Η Έλλη έγραψε:</div><div style="display:flex;gap:6px;justify-content:center">'+''.join(f'<span style="border:3px solid {b};border-radius:10px;width:72px;padding:12px 0;font-size:52px;margin-right:{18 if i%3==2 and i<11 else 0}px">{c}</span>' for i,c in enumerate(wr))+'</div>','Ο αριθμός 285 311 760 611 σε δώδεκα κουτάκια, όπως τον αντέγραψε η Έλλη','Δύο διπλανά ψηφία έχουν αλλάξει θέση μεταξύ τους')
xe=(20+8*tan(rd(10)))/(tan(rd(60))+tan(rd(10)));ln=(xe-8)/cos(rd(10));print('skia',ln);assert abs(ln-3.3)<.05
k=20;g0=440;x0_=300;pt=lambda x,h_:(x0_+x*k,g0-h_*k);tip=pt(xe,(xe-8)*tan(rd(10)))
s=f'<rect x="{x0_-200}" y="{g0-400}" width="200" height="400" fill="#35577a" stroke="#fff" stroke-width="4"/>'+PL([pt(0,0),pt(8,0),pt(26,18*tan(rd(10)))],'#7fe0c3',7)+L(*pt(0,0),*pt(8,0),'#cfe0f2',8)+L(*pt(8,0),*pt(26,0),'#cfe0f2',2,'8 6')+L(*pt(-3,20+3*tan(rd(60))) if 0 else pt(-1.2,20+1.2*tan(rd(60))),*tip,y,4,'12 7')+L(*pt(8,0),*tip,a,10)+T(x0_-100,g0-200,'20 πόδια','#fff',30)+T(*pt(4,-1.4),'8 πόδια','#cfe0f2',26)+T(*pt(9.2,1.7),'?',a,46,w='bold')+T(*pt(17,.65),'10°',b,26)+T(*pt(22,5),'γκαζόν',b,28)+PL([pt(tip and 0,20),pt(5,20)],'#cfe0f2',2,d='7 6')+PL([(x0_+60*cos(rd(t)),g0-400+60*sin(rd(t))) for t in range(0,61,4)],y,3)+T(x0_+88,g0-362,'60°',y,28)+T(x0_+8,16,'ήλιος',y,26,'start')
card(3238,'Πόσο μακριά φτάνει η σκιά στο γκαζόν;',S(s,860,490),'Σπίτι ύψους 20 ποδιών, πλακόστρωτο 8 ποδιών, γκαζόν με κλίση 10° και ακτίνα ήλιου στις 60°')
qq=lambda w_,t,c:f'<div style="display:flex;gap:20px;margin:12px 0;font-size:31px;text-align:left"><b style="color:{c};width:220px">{w_}:</b><span>{t}</span></div>'
card(3591,'Ποιοι είναι οι αριθμοί x και y;',M(r'x>y>1,\qquad x+y\le100',38)+'<div>'+qq('Γινόμενος','«Δεν μπορώ να βρω τους αριθμούς.»',a)+qq('Άθροισμα','«Το ήξερα ότι δεν θα μπορούσες.»',b)+qq('Γινόμενος','«Τώρα τους ξέρω.»',a)+qq('Άθροισμα','«Τώρα τους ξέρω κι εγώ.»',b)+'</div>','Ο διάλογος του Γινόμενου και της κ. Άθροισμα σε τέσσερις φράσεις, με τις συνθήκες για τα x και y','Ο ένας ξέρει μόνο το x · y, η άλλη μόνο το x + y')
card(4143,'Να λυθεί η εξίσωση',M(r'3^x+x=30',110),'Η εξίσωση 3 στη δύναμη x συν x ίσον 30, με μεγάλα γράμματα','Τι δίνουν οι δοκιμές τιμών;')
card(4308,'Δύο προβλήματα από το AIME I 2026',row(box('Πρόβλημα 6',M(r'\sqrt[20]{x^{\log_{2026}x}}=26x',38)+'P = το γινόμενο των θετικών λύσεων.<br>Πόσους θετικούς διαιρέτες έχει ο P;',b),box('Πρόβλημα 7',M(r'\pi(\pi(\pi(\pi(\pi(\pi(a))))))=a',36)+'για κάθε a του {1, 2, 3, 4, 5, 6}.<br>Πόσες τέτοιες συναρτήσεις π (επί) υπάρχουν;',a)),'Οι εκφωνήσεις των προβλημάτων 6 και 7 του AIME I 2026, με μια λογαριθμική εξίσωση και μια μετάθεση')
n_='50201905';tw=[n_]
for _ in range(3): tw.append(tw[-1][:-2]+'2019'+'05')
assert tw[1]=='502019201905' and tw[3]=='50201920192019201905' and all(int(q)%13==0 for q in tw)
card(4510,'Όλοι διαιρούνται με το 13;','<div style="font:46px \'DejaVu Sans Mono\',monospace;line-height:1.8">'+'<br>'.join(q[:6]+''.join(f'<span style="color:{b if i%2 else a}">2019</span>' for i in range(j))+q[6+4*j:] for j,q in enumerate(tw))+'<br>⋮</div>','Οι αριθμοί 50201905, 502019201905 και οι επόμενοι σαν πύργος, με χρωματισμένα τα μπλοκ 2019','Σε κάθε βήμα μπαίνει ένα ακόμη μπλοκ 2019 πριν από το τελικό 05')
card(4632,'Το τετράγωνο λήγει στα ίδια τρία ψηφία','<div style="font-size:84px;margin:30px"><span style="color:#ffd166">abc</span><sup style="font-size:50px">2</sup> = …<span style="color:#ffd166">abc</span></div>'+M(r'n^2-n=n(n-1)\ \text{πολλαπλάσιο του}\ 1000',40),'Σχηματικά: το τετράγωνο ενός τριψήφιου abc λήγει πάλι σε abc, και η συνθήκη διαιρετότητας με το 1000','Ποιοι τριψήφιοι n το πετυχαίνουν;')
card(5612,'Βρείτε όλες τις συναρτήσεις f: ℝ → ℝ',M(r'f\big(x^2+y^2+2f(xy)\big)=\big(f(x+y)\big)^2',58),'Η συναρτησιακή εξίσωση f(x² + y² + 2f(xy)) = (f(x + y))² σε σκούρο φόντο','IMO Shortlist 2004')
k=880;A10=(70,470);B10=(70+k*sqrt(3)/2,470);C10=(70,470-k/2);random.seed(7);pt25=[]
while len(pt25)<25:
    u,v=random.random(),random.random()
    if u+v>.97 or u<.03 or v<.03: continue
    q=(70+u*k*sqrt(3)/2,470-v*k/2)
    if all(math.dist(q,p)>38 for p in pt25): pt25.append(q)
rk=.3*k
s=PL([A10,B10,C10],'#fff',5,'none',True)+RA(A10,(1,0),(0,-1))+''.join(D(*q,8,b) for q in pt25)+T(120,90,'60°',y,28)+T(B10[0]-125,452,'30°',y,28)+T((B10[0]+70)/2+30,470-k/4-32,'1',y,40)
s+='<g transform="translate(800,170)">'+PL(arc(0,0,rk,180,0),a,5,a,True,o=.2)+L(0,0,rk*cos(rd(50)),-rk*sin(rd(50)),a,3)+T(45,-105,'3/10',a,30,'end')+D(0,0,6,a)+'</g>'
card(5776,'25 σημεία σε τρίγωνο 30°–60°–90°',S(s.replace('translate(800,170)','translate(815,270)'),1100,500),'Ορθογώνιο τρίγωνο 30°–60°–90° με υποτείνουσα 1 και 25 σημεία μέσα του, και δίπλα ημικύκλιο ακτίνας 3/10','Να αποδειχθεί ότι κάποιο ημικύκλιο ακτίνας 3/10 καλύπτει 9 από αυτά')
card(5968,'Δύο σύνολα ακεραίων','<div style="display:flex;flex-direction:column;gap:20px">'+box('Πρόβλημα 1',M(r'A=\{a^2+ab+b^2\mid a,b\in\mathbb Z\}',38)+'Αν x ∈ A, τότε και x² ∈ A',b,900)+box('Πρόβλημα 2',M(r'B=\{a^2+4ab+b^2\mid a,b\in\mathbb Z\}',38)+'Αν x, y ∈ B, τότε και xy ∈ B',a,900)+'</div>','Τα σύνολα των ακεραίων a² + ab + b² και a² + 4ab + b² με τις ιδιότητες που ζητείται να αποδειχθούν')
k=22;X=lambda x:550+x*k;Yy=lambda v:260-v*k;s='';sq=sqrt(3)
for i in range(-10,11):
    s+=L(0,Yy(i),1100,Yy(i),g,1.6);
    for q,c in((sq,a),(-sq,b)): s+=L(X((-12-2*i)/q),Yy(-12),X((12-2*i)/q),Yy(12),c,1.6)
card(6252,'63 ευθείες: πόσα ισόπλευρα τρίγωνα;',S(s,1100,520),'Οι 63 ευθείες y = k και y = ±√3x + 2k για k από −10 έως 10, σε τρία χρώματα, σχηματίζουν τριγωνικό πλέγμα','y = k, y = ±√3 x + 2k, για k = −10, …, 10')
random.seed(3);s='';P1,P2_=(90,190),(950,110)
for i in range(13):
    am=[random.uniform(-1,1)*75/(j**1.3) for j in range(1,5)]
    s+=PL([(P1[0]+(P2_[0]-P1[0])*t,P1[1]+(P2_[1]-P1[1])*t-sum(q*sin(pi*(j+1)*t) for j,q in enumerate(am))) for t in np.linspace(0,1,90)],[g,b,'#6f9cc8'][i%3],2)
s+=PL([P1,P2_],y,6)+D(*P1,11,a)+D(*P2_,11,a)+T(80,228,'(x₁, t₁)','#fff',28)+T(970,72,'(x₂, t₂)','#fff',28)
card(6403,'Όλες οι δυνατές διαδρομές',S(s,1060,300)+M(r'K(x_2,t_2;x_1,t_1)=\int\mathcal D[x(t)]\;e^{\,iS[x(t)]/\hbar}',44)+M(r'S[x(t)]=\int_{t_1}^{t_2}L(x,\dot x,t)\,dt',36),'Πολλές καμπύλες διαδρομές ανάμεσα σε δύο γεγονότα, με τονισμένη μία, και ο τύπος του ολοκληρώματος διαδρομής','Με κίτρινο η κλασική διαδρομή ελεύθερου σωματιδίου')
card(6488,'Δύο ρίψεις, δύο δειγματικοί χώροι',row(box('d’Alembert: πλήθος κεφαλών',M(r'\Omega=\{0,1,2\}',42)+M(r'A=\{1,2\}',38)+'Ισχυρισμός: P(A) = 2/3',a),box('Σειρά αποτελεσμάτων',M(r'\Omega=\{KK,K\Gamma,\Gamma K,\Gamma\Gamma\}',36)+M(r'A=\{KK,K\Gamma,\Gamma K\}',36)+'P(A) = 3/4',b)),'Δύο πλαίσια: ο δειγματικός χώρος {0, 1, 2} του d’Alembert και ο χώρος {ΚΚ, ΚΓ, ΓΚ, ΓΓ}','Κ = κεφαλή, Γ = γράμματα · Πού βρίσκεται το λάθος;')
card(6806,'Ποια είναι η ελάχιστη τιμή ως προς x;',M(r'\begin{aligned}y={}&2x^2-12ax-16bx\\&+18a^2+48ab+2a+32b^2-3b\end{aligned}',54),'Η συνάρτηση y = 2x² − 12ax − 16bx + 18a² + 48ab + 2a + 32b² − 3b σε δύο γραμμές','Το x μεταβάλλεται, οι a και b μένουν σταθεροί')
s=''
for m,(w_,c) in enumerate(zip(('15689','35679','13478'),(b,a,g))):
    assert all(p<q for p,q in zip(w_,w_[1:]))
    for i,dg in enumerate(w_): h_=int(dg)*34;s+=f'<rect x="{20+m*370+i*62}" y="{390-h_}" width="54" height="{h_}" rx="6" fill="{c}"/>'+T(47+m*370+i*62,425,dg,'#fff',42,w='bold')
card(6894,'Αριθμοί με αυστηρά αύξοντα ψηφία',S(s,1080,460),'Οι αριθμοί 15689, 35679 και 13478 με στήλες που ψηλώνουν, μία για κάθε ψηφίο','Κάθε ψηφίο είναι μεγαλύτερο από το προηγούμενό του')
assert factorial(5)//2==60 and comb(5,3)==10
def pd(x,h_,n_,l,c): return f'<rect x="{x}" y="{270-h_}" width="120" height="{h_}" fill="{c}"/>'+T(x+60,270-h_/2,n_,'#12304f',44,w='bold')+CI(x+60,270-h_-38,30,'#fff',3,'#35577a')+T(x+60,270-h_-37,l,'#fff',30)
s1=pd(40,110,'2','B',g)+pd(170,160,'1','A',y)+pd(300,70,'3','Γ',a);s2=CI(230,160,105,b,4,b,o=.15)+''.join(CI(230+58*cos(rd(t)),160-58*sin(rd(t)),30,'#fff',3,'#35577a')+T(230+58*cos(rd(t)),161-58*sin(rd(t)),l,'#fff',30) for t,l in((90,'A'),(210,'B'),(330,'Γ')))
card(7002,'Μετράει η σειρά;',row(box('Ναι: διατάξεις',S(s1,460,275)+M(r'P(n,r)=\frac{n!}{(n-r)!}',34)+'P(5, 3) = 60',y),box('Όχι: συνδυασμοί',S(s2,460,275)+M(r'C(n,r)=\frac{n!}{r!\,(n-r)!}',34)+'C(5, 3) = 10',b)),'Βάθρο με τρεις θέσεις για τις διατάξεις και ομάδα τριών ατόμων για τους συνδυασμούς, με τους τύπους')
