import math,os,json,random,datetime
from math import comb,factorial,sin,cos,tan,exp,log,pi,sqrt,radians as rd
import numpy as np
exec(open('../gen.py').read().split("a,b,g,y=")[0])
a,b,g,y='#ff9f7f','#7fe0c3','#9fc5ff','#ffd166'
W={r[0]:r for r in json.load(open('../w1.json'))}
C={};O_=os.environ['OUT']
def card(n,title,body,alt,foot=''):
    C[n]=(f'<h1>{title}</h1>'+body+(f'<div class=s style="margin-top:20px">{foot}</div>' if foot else ''),alt)
def M(s,z=40): return f'<div style="font-size:{z}px">$${s}$$</div>'
def L(x1,y1,x2,y2,c='#fff',w=4,d=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
def T(x,Y,s,c='#fff',z=30,an='middle',it=False,w=''): return f'<text x="{x:.1f}" y="{Y:.1f}" fill="{c}" font-size="{z}" text-anchor="{an}" dominant-baseline="middle"'+(' font-style="italic"' if it else '')+(f' font-weight="{w}"' if w else '')+f'>{s}</text>'
def PL(p,c='#fff',w=4,f='none',close=False,d='',o=1): return f'<path d="M'+' L'.join(f'{x:.1f},{Y:.1f}' for x,Y in p)+('Z' if close else '')+f'" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" fill-opacity="{o}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
def D(x,Y,r=8,c=y): return f'<circle cx="{x:.1f}" cy="{Y:.1f}" r="{r}" fill="{c}"/>'
def CI(x,Y,r,c='#fff',w=4,f='none',d='',o=1): return f'<circle cx="{x:.1f}" cy="{Y:.1f}" r="{r:.1f}" fill="{f}" fill-opacity="{o}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
def AR(x1,y1,x2,y2,c='#fff',w=5,h=18):
    t=math.atan2(y2-y1,x2-x1);p=[(x2,y2),(x2-h*cos(t-.4),y2-h*sin(t-.4)),(x2-h*cos(t+.4),y2-h*sin(t+.4))]
    return L(x1,y1,x2-h*.7*cos(t),y2-h*.7*sin(t),c,w)+PL(p,c,1,c,True)
def RA(p,u,v,s=22,c='#fff'):
    n=lambda q:(q[0]/math.hypot(*q),q[1]/math.hypot(*q));u=n(u);v=n(v)
    return PL([(p[0]+s*u[0],p[1]+s*u[1]),(p[0]+s*(u[0]+v[0]),p[1]+s*(u[1]+v[1])),(p[0]+s*v[0],p[1]+s*v[1])],c,3)
def S(s,w=1100,h=520): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="DejaVu Sans">{s}</svg>'
def arc(cx,cy,r,t1,t2,n=80): return [(cx+r*cos(rd(t1+(t2-t1)*i/n)),cy-r*sin(rd(t1+(t2-t1)*i/n))) for i in range(n+1)]
def row(*z,gap=40): return f'<div style="display:flex;gap:{gap}px;align-items:stretch;justify-content:center">'+''.join(z)+'</div>'
def box(t,body,c=g,w=520): return f'<div style="border:3px solid {c};border-radius:16px;padding:20px;width:{w}px"><div style="color:{c};font-size:32px;font-weight:bold;margin-bottom:12px">{t}</div><div style="font-size:28px;line-height:1.45">{body}</div></div>'
def tb(rows,head=None,z=32,al='center'): return f'<table style="font-size:{z}px;text-align:{al}">'+('<tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>' if head else '')+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'

# 204
co=[(1,'x⁵'),(3,'3x⁴'),(-5,'5x²'),(1,'x'),(-7,'7')]
s='';X=[150,350,550,750,950];ch=0
for i,(v,t) in enumerate(co):
    c=b if v>0 else a;s+=T(X[i],60,('+ ' if v>0 and i else '− ' if v<0 else '')+t,'#fff',52)+CI(X[i],180,42,c,0,c)+T(X[i],180,'+' if v>0 else '−','#12304f',56,w='bold')
    if i and v*co[i-1][0]<0:
        ch+=1;m=(X[i]+X[i-1])/2;s+=PL([(m+100*cos(rd(t)),235-(-60)*sin(rd(t))) for t in range(0,181,6)],y,5)+T(m,335,f'{ch}η αλλαγή',y,28)
assert ch==3;print('descartes roots',[r for r in np.roots([1,3,0,-5,1,-7]) if abs(r.imag)<1e-9])
card(204,'Ο κανόνας των προσήμων του Descartes',S(s,1100,370),'Οι όροι του x⁵ + 3x⁴ − 5x² + x − 7 με τα πρόσημά τους και σημειωμένες τις τρεις αλλαγές προσήμου','Μετράμε πόσες φορές αλλάζει το πρόσημο των διαδοχικών συντελεστών')
card(484,'Πότε το άθροισμα ξεπερνά το 10;',M(r'\frac{1}{2\ln 2}+\frac{1}{3\ln 3}+\frac{1}{4\ln 4}+\frac{1}{5\ln 5}+\cdots',56),'Άπειρο άθροισμα κλασμάτων με παρονομαστές 2 ln 2, 3 ln 3, 4 ln 4, 5 ln 5 και ούτω καθεξής',f'Οι δέκα πρώτοι όροι δίνουν μόλις {sum(1/(k*log(k)) for k in range(2,12)):.2f}'.replace('.',','))
def tt(nm,f): return box(nm,tb([[p,q,f'<b style="color:{y}">{f(p,q)}</b>'] for p in (0,1) for q in (0,1)],['x','y','αποτέλεσμα'],30),b,430)
card(704,'George Boole (1815–1864): άλγεβρα της λογικής',M(r'x^2=x\qquad 0=\text{ψευδές},\quad 1=\text{αληθές}',36)+row(tt('ΚΑΙ (AND)',lambda p,q:p&q),tt('Ή (OR)',lambda p,q:p|q)),'Η σχέση x² = x της άλγεβρας Boole και οι πίνακες αλήθειας των πράξεων ΚΑΙ και Ή')
card(749,'Τρεις άγνωστοι αριθμοί x, y, z',M(r'S=a\,x+b\,y+c\,z',58)+'<div style="font-size:32px;margin:10px">Αν κανένας δεν ξεπερνά τον M και B = M + 1, ρωτάμε με συντελεστές 1, B, B²:</div>'+M(r'S=x+B\,y+B^2z',52),'Οι τύποι S = ax + by + cz και S = x + By + B²z για την ερώτηση που βρίσκει τρεις άγνωστους αριθμούς','Η απάντηση S γράφεται σε βάση B με ψηφία τους τρεις αριθμούς')
card(812,'Η εξίσωση ax + β = 0',row(box('Γενικά, με a ≠ 0',M(r'\begin{aligned}ax+\beta&=0\\ax&=-\beta\\x&=-\frac{\beta}{a}\end{aligned}',38),b),box('Παράδειγμα',M(r'\begin{aligned}2x-3&=0\\2x&=3\\x&=\frac32\end{aligned}',38),a)),'Τα βήματα επίλυσης της εξίσωσης ax + β = 0 και το παράδειγμα 2x − 3 = 0 δίπλα δίπλα')
# 891
A_,B_=9.,3.;k=68;r=(A_-B_)/2*k;d=(A_+B_)/2*k;O=(230,240);P=(O[0]+d,240);h=2*A_*B_/(A_+B_)*k;t2=sqrt(A_*B_)*k
F=(P[0]-h,240);Tt=(F[0],240-sqrt(t2*t2-h*h));assert abs(math.hypot(Tt[0]-O[0],Tt[1]-240)-r)<1e-6
Q=(O[0],240+r);assert abs(math.hypot(Q[0]-P[0],r)-k*sqrt((A_**2+B_**2)/2))<1e-6
s=CI(*O,r,g)+L(*O,*P)+L(*O,*Tt,g,3)+L(*O,*Q,g,3)+L(*Tt,*P,b,6)+L(*F,*Tt,'#cfe0f2',3,'8 6')+L(*F,*P,a,7)+L(*Q,*P,y,6)+RA(F,(0,-1),(1,0),16)+D(*O,6,'#fff')+D(*P,6,'#fff')
s+=T(F[0]+h/2+10,216,'H',a,32)+T((Tt[0]+P[0])/2+25,(Tt[1]+240)/2-26,'G',b,32)+T((O[0]+P[0])/2+20,(Q[1]+240)/2+38,'Q',y,32)+T(O[0]+130,264,'OP = A','#fff',26)+T(O[0]-16,240,'O','#fff',28,'end')+T(P[0]+14,240,'P','#fff',28,'start')+T(O[0]-14,330,'(a−b)/2',g,24,'end')
card(891,'Τέσσερις μέσοι σε ένα σχήμα',S(s,760,470)+M(r'\underbrace{\frac{2}{\frac1a+\frac1b}}_{H}\le\underbrace{\sqrt{ab}}_{G}\le\underbrace{\frac{a+b}{2}}_{A}\le\underbrace{\sqrt{\frac{a^2+b^2}{2}}}_{Q}',27),'Κύκλος ακτίνας (a − b)/2 και σημείο P: τα τέσσερα τμήματα είναι ο αρμονικός, γεωμετρικός, αριθμητικός και τετραγωνικός μέσος')
assert abs(sin(pi/3)**3-(3*sqrt(3)/(2*pi))**3*(pi/3)**3)<1e-12
for _ in range(20000):
    p,q=sorted((random.random()*pi,random.random()*pi));z=(p,q-p,pi-q);assert sin(z[0])*sin(z[1])*sin(z[2])<=(3*sqrt(3)/(2*pi))**3*z[0]*z[1]*z[2]+1e-12
s=PL([(110,250),(420,250),(190,40)],b,5,'none',True)+T(80,262,'A',y,32)+T(445,262,'B',y,32)+T(190,14,'C',y,32)
card(964,'Ανισότητα Abi-Khuzam (1974)',S(s,520,290)+M(r'\sin A\,\sin B\,\sin C\le\left(\frac{3\sqrt3}{2\pi}\right)^{3}ABC',50),'Τρίγωνο με γωνίες A, B, C και η ανισότητα sin A sin B sin C ≤ (3√3/(2π))³ · ABC','Οι γωνίες σε ακτίνια· ισότητα στο ισόπλευρο τρίγωνο')
card(1043,'Cauchy–Schwarz και Nesbitt',M(r'(a_1^2+\cdots+a_n^2)(b_1^2+\cdots+b_n^2)\ge(a_1b_1+\cdots+a_nb_n)^2',40)+'<div style="height:30px"></div>'+M(r'\frac{a}{b+c}+\frac{b}{c+a}+\frac{c}{a+b}\ge\frac32\qquad(a,b,c>0)',44),'Οι τύποι της ανισότητας Cauchy–Schwarz για n αριθμούς και της ανισότητας Nesbitt για τρεις θετικούς','Math Marathon 2026 · Ανισότητες, Μέρος 3')
import sympy as sp
x_,y_,z_=sp.symbols('x y z',positive=True);assert sp.simplify((x_/y_)*(y_/z_)*(z_/x_)-1)==0
card(1270,'Όταν abc = 1',M(r'a=\frac xy,\quad b=\frac yz,\quad c=\frac zx',50)+M(r'a+b+c=\frac xy+\frac yz+\frac zx',42)+M(r'\frac1a+\frac1b+\frac1c=\frac yx+\frac zy+\frac xz',42),'Η αλλαγή μεταβλητών a = x/y, b = y/z, c = z/x και πώς γράφονται με αυτήν τα a + b + c και 1/a + 1/b + 1/c','Η συνθήκη abc = 1 ικανοποιείται αυτόματα')
# 1317
fn=lambda n:exp(n+math.lgamma(n+1)-n*log(n)-.5*log(n));ys=lambda v:330-(v-2.48)/.26*300
s=L(90,330,1030,330)+L(90,20,90,330)+L(90,ys(sqrt(2*pi)),1030,ys(sqrt(2*pi)),y,4,'12 8')
for n in range(1,16): s+=D(90+n*60,ys(fn(n)),9,b)+T(90+n*60,352,str(n),'#cfe0f2',22)
s+=T(1035,ys(sqrt(2*pi))-62,'√(2π) ≈ 2,5066',y,28,'end')+T(82,ys(2.7),'2,7','#cfe0f2',22,'end')+T(82,ys(2.6),'2,6','#cfe0f2',22,'end')+T(82,ys(2.5),'2,5','#cfe0f2',22,'end')+T(190,ys(fn(1)),'n = 1: e ≈ 2,718',b,26,'start')
card(1317,'Όταν το παραγοντικό συναντά το π',M(r'\lim_{n\to\infty}\frac{e^n\,n!}{n^n\sqrt n}=\sqrt{2\pi}',42)+S(s,1100,370),'Οι τιμές της ακολουθίας για n από 1 έως 15 πλησιάζουν από πάνω την οριζόντια γραμμή της ρίζας του 2π')
# 1368
def plot(f,x0,x1,Y,w,h,N=4000,c=b,wd=3): return PL([((x-x0)/(x1-x0)*w,h/2-f(x)/Y*h/2) for x in np.linspace(x0,x1,N) if x!=0],c,wd)
s1=L(0,170,520,170,'#cfe0f2',2)+L(260,0,260,340,'#cfe0f2',2)+plot(lambda x:sin(1/x),-1,1,1.1,520,340,8000,a,2)
f=lambda x:exp(-1/x/x)*sin(1/x);e_=lambda x:exp(-1/x/x)
s2=L(0,170,520,170,'#cfe0f2',2)+L(260,0,260,340,'#cfe0f2',2)+''.join(PL([((x+3)/6*520,170-q*e_(x)/1.1*170) for x in np.linspace(-3,3,301) if abs(x)>.01],y,3,d='9 7') for q in (1,-1))+plot(f,-3,3,1.1,520,340)
card(1368,'Ταλαντώσεις που σβήνουν',row(f'<div>{S(s1,520,340)}'+M(r'y=\sin\frac1x',34)+'</div>',f'<div>{S(s2,520,340)}'+M(r'y=e^{-1/x^2}\sin\frac1x',34)+'</div>'),'Δύο γραφήματα: η sin(1/x) με πυκνές ταλαντώσεις γύρω από το 0 και η e^(−1/x²)·sin(1/x), που μηδενίζεται ομαλά','Με διακεκομμένη: y = ±e^(−1/x²), μέσα στις οποίες μένει η καμπύλη')
# 1422 truncated icosahedron
ph=(1+sqrt(5))/2;V=set()
import itertools
for t in [(0,1,3*ph),(1,2+ph,2*ph),(ph,2,2*ph+1)]:
    for sg in itertools.product((1,-1),repeat=3):
        q=tuple(round(sg[i]*t[i],9)+0 for i in range(3))
        for r_ in range(3): V.add(q[r_:]+q[:r_])
V=np.array(sorted(V));assert len(V)==60
DM=np.linalg.norm(V[:,None]-V[None],axis=2);assert (abs(DM-2)<1e-6).sum()==180
from scipy.spatial import ConvexHull
H=ConvexHull(V);FF={}
for eq in H.equations: FF.setdefault(tuple(np.round(eq,5)),0)
Fs=[(np.array(e[:3]),[i for i in range(60) if abs(V[i]@np.array(e[:3])+e[3])<1e-3]) for e in FF]
assert sorted(len(q) for _,q in Fs)==[5]*12+[6]*20
Rx=lambda t:np.array([[1,0,0],[0,cos(t),-sin(t)],[0,sin(t),cos(t)]]);Ry=lambda t:np.array([[cos(t),0,sin(t)],[0,1,0],[-sin(t),0,cos(t)]])
Rm=Rx(.35)@Ry(.42);s=''
for n_,idx in Fs:
    n2=Rm@n_
    if n2[2]>1e-6:
        P3=(Rm@V[idx].T).T;c_=P3.mean(0);u=P3[0]-c_;u/=np.linalg.norm(u);v=np.cross(n2,u);od=sorted(range(len(idx)),key=lambda i:math.atan2((P3[i]-c_)@v,(P3[i]-c_)@u))
        l=.55+.45*n2[2];cc=(20,40,60) if len(idx)==5 else (255,255,255)
        s+=PL([(250+P3[i][0]*48,250-P3[i][1]*48) for i in od],'#35577a',4,'rgb(%d,%d,%d)'%tuple(int(q*l) for q in cc),True)
card(1422,'Η κλασική μπάλα: κόλουρο εικοσάεδρο',row(S(s,500,500),'<div style="align-self:center;text-align:left;font-size:36px;line-height:1.7">12 πεντάγωνα<br>20 εξάγωνα<br>60 κορυφές<br>90 ακμές</div>',gap=70),'Κόλουρο εικοσάεδρο σαν μπάλα ποδοσφαίρου, με σκούρα πεντάγωνα και λευκά εξάγωνα')
# 1508
P=[(0,0),(1,0),(.5,sqrt(3)/2)];tr=[(P[:],1)];th=30
sides=[1]
while len(tr)<12:
    n_=(cos(rd(th)),sin(rd(th)));m=max(p[0]*n_[0]+p[1]*n_[1] for p in P);E=[p for p in P if abs(p[0]*n_[0]+p[1]*n_[1]-m)<1e-6]
    t_=(-n_[1],n_[0]);E.sort(key=lambda p:p[0]*t_[0]+p[1]*t_[1]);A1,B1=E[0],E[-1];l=math.dist(A1,B1)
    ap=((A1[0]+B1[0])/2+n_[0]*l*sqrt(3)/2,(A1[1]+B1[1])/2+n_[1]*l*sqrt(3)/2);tr.append(([A1,B1,ap],round(l)));assert abs(l-round(l))<1e-6;sides.append(round(l));P.append(ap);th+=60
assert sides==[1,1,1,2,2,3,4,5,7,9,12,16],sides
allp=[p for t in tr for p in t[0]];x0,x1=min(p[0] for p in allp),max(p[0] for p in allp);y0,y1=min(p[1] for p in allp),max(p[1] for p in allp);k=min(560/(x1-x0),500/(y1-y0));s=''
for i,(t,l) in enumerate(tr):
    q=[((p[0]-x0)*k+5,(y1-p[1])*k+5) for p in t];s+=PL(q,'#12304f',2,[a,b,g,y][i%4],True)+T(sum(p[0] for p in q)/3,sum(p[1] for p in q)/3,str(l),'#12304f',max(11,min(40,l*k*.3)),w='bold')
pr=max(r.real for r in np.roots([1,0,-1,-1]) if abs(r.imag)<1e-9);assert abs(pr-1.324717957244)<1e-11
card(1508,'Ακολουθία Padovan',row(S(s,int((x1-x0)*k+10),int((y1-y0)*k+10)),'<div style="align-self:center;font-size:28px;line-height:1.6;width:430px">1, 1, 1, 2, 2, 3, 4, 5, 7,<br>9, 12, 16, 21, 28, 37, …'+M(r'\lim_{n\to\infty}\frac{P(n)}{P(n-1)}=\rho\approx1{,}3247',28)+M(r'\rho^3=\rho+1',34)+'</div>'),'Σπείρα από δώδεκα ισόπλευρα τρίγωνα με πλευρές 1, 1, 1, 2, 2, 3, 4, 5, 7, 9, 12, 16 και το όριο του λόγου των όρων')
# 1778
X=lambda x:80+(x-2.4)/1.1*900;Yy=lambda v:400-v/.45*380
e0=math.e;s=PL([(X(e0),400),(X(e0),Yy(1/e0)),(X(pi),Yy(1/e0)),(X(pi),400)],a,3,a,True,'10 7',.18)+PL([(X(e0),400)]+[(X(t),Yy(1/t)) for t in np.linspace(e0,pi,60)]+[(X(pi),400)],b,2,b,True,o=.55)+PL([(X(t),Yy(1/t)) for t in np.linspace(2.4,3.5,100)],'#fff',5)+L(60,400,1040,400)+T(X(e0),428,'e',y,34)+T(X(pi),428,'π',y,34)+T(X(e0)-14,Yy(1/e0)+30,'1/e',a,30,'end')+T(X(3.38),Yy(1/3.38)-34,'y = 1/x','#fff',32)
card(1778,'e<sup>π</sup> ή π<sup>e</sup>: ποιος είναι μεγαλύτερος;',S(s,1080,450),'Η καμπύλη y = 1/x με το εμβαδόν από το e ως το π και το ορθογώνιο ύψους 1/e που το περικλείει','Συγκρίνουμε το πράσινο εμβαδόν κάτω από την καμπύλη με το ορθογώνιο ύψους 1/e')
# 2234
A2,B2=(60,400),(700,400);c_=640;aa,bb=c_*.6,c_*.8;Hx=700-aa*aa/c_;hh=aa*bb/c_;Cc=(Hx,400-hh)
s=PL([A2,(Hx,400),Cc],'#fff',4,g,True,o=.45)+PL([B2,(Hx,400),Cc],'#fff',4,a,True,o=.45)+L(Hx,400,*Cc,y,4,'10 7')+RA(Cc,(A2[0]-Cc[0],A2[1]-Cc[1]),(B2[0]-Cc[0],B2[1]-Cc[1]))+RA((Hx,400),(-1,0),(0,-1))+T((A2[0]+Cc[0])/2-22,(400+Cc[1])/2-16,'b','#fff',36,it=True)+T((700+Cc[0])/2+22,(400+Cc[1])/2-14,'a','#fff',36,it=True)+T(380,432,'c','#fff',36,it=True)+T(Hx-150,350,'k·b²','#fff',30)+T(Hx+72,350,'k·a²','#fff',30)
card(2234,'Πυθαγόρειο θεώρημα με όμοια τρίγωνα',S(s,760,460)+M(r'k\,a^2+k\,b^2=k\,c^2\;\Rightarrow\;a^2+b^2=c^2',38),'Ορθογώνιο τρίγωνο χωρισμένο από το ύψος σε δύο όμοια τρίγωνα με εμβαδά ανάλογα των a² και b²','Τα εμβαδά όμοιων τριγώνων είναι ανάλογα με τα τετράγωνα των υποτεινουσών')
s=PL([(40,330),(420,330),(170,60)],'#fff',5,'none',True)+PL(arc(40,330,56,0,64.3),y,4)+T(105,295,'γ',y,30)+T(230,362,'a',b,38,it=True)+T(80,185,'b',a,38,it=True)+T(325,185,'c',y,38,it=True)
card(2548,'Πόσο είναι το μήκος της πλευράς c;',row(S(s,460,390),'<div style="align-self:center;text-align:left;font-size:30px;line-height:1.5;width:600px">Η γωνία γ μένει σταθερή.<br><br><span style="color:#ff9f7f">b → b + 3</span>, με ίδιο a:<br>το τρίγωνο γίνεται ισόπλευρο.<br><br><span style="color:#7fe0c3">a → a + 2</span>, με ίδιο b:<br>το τρίγωνο γίνεται ορθογώνιο.</div>'),'Τρίγωνο με πλευρές a, b, c και γωνία γ απέναντι από την c, και δίπλα οι δύο αλλαγές των πλευρών','Το σχήμα δεν είναι υπό κλίμακα')
# 3100
cl=[a,b,a,b,g];hub=y;s='';O=(250,240);pts=[]
for i in range(5):
    t0=90+72*i-36;o=arc(*O,230,t0,t0+72);n_=arc(*O,95,t0+72,t0);s+=PL(o+n_,'#12304f',6,cl[i],True)
    pts.append((800+190*cos(rd(90+72*i)),250-190*sin(rd(90+72*i))))
s+=CI(*O,95,'#12304f',6,hub);ed=[(i,(i+1)%5) for i in range(5)]
assert all(cl[i]!=cl[j] for i,j in ed) and hub not in cl
assert not any(all(q[i]!=q[j] for i,j in ed) and all(q[5]!=q[i] for i in range(5)) for q in itertools.product(range(3),repeat=6))
s+=''.join(L(*pts[i],*pts[j]) for i,j in ed)+''.join(L(800,250,*p) for p in pts)+''.join(CI(*p,30,'#fff',3,cl[i]) for i,p in enumerate(pts))+CI(800,250,30,'#fff',3,hub)+T(530,240,'→','#fff',60)
card(3100,'Χάρτης, γράφος και τέσσερα χρώματα',S(s,1050,490),'Χάρτης με έξι περιοχές και ο γράφος του, χρωματισμένοι με τέσσερα χρώματα ώστε οι γείτονες να διαφέρουν','Κάθε περιοχή γίνεται κορυφή και κάθε κοινό σύνορο ακμή')
s=''
for i in range(7):
    x=80+i*155;s+=f'<path d="M{x-22},70 C{x-90},120 {x-75},250 {x-50},255 L{x+50},255 C{x+75},250 {x+90},120 {x+22},70 Z" fill="#c99a4b" stroke="#fff" stroke-width="3"/>'+PL([(x-34,40),(x-22,70),(x+22,70),(x+34,40)],'#fff',3,'#c99a4b')+L(x-26,70,x+26,70,a,8)+T(x,170,'?','#12304f',60,w='bold')
card(3211,'Επτά σακούλια, μία ζύγιση',S(s,1090,270)+'<div style="font-size:30px;margin-top:18px">100 νομίσματα σε κάθε σακούλι · βάρη νομίσματος σε γραμμάρια:</div><div style="font-size:42px;color:#7fe0c3;margin-top:12px">7 &nbsp; 8 &nbsp; 9 &nbsp; 10 &nbsp; 11 &nbsp; 12 &nbsp; 13</div>','Επτά σακούλια με ερωτηματικό και από κάτω τα πιθανά βάρη των νομισμάτων, από 7 έως 13 γραμμάρια','Ποιο βάρος έχει κάθε σακούλι;')
bxx=lambda x,Y,t,c:f'<rect x="{x}" y="{Y}" width="240" height="80" rx="14" fill="none" stroke="{c}" stroke-width="4"/>'+T(x+120,Y+42,t,c,34)
s=T(140,20,'1ος γύρος',y,28)+T(480,85,'2ος γύρος',y,28)+bxx(20,60,'Βέτα',a)+bxx(20,220,'Κλέων',g)+PL([(260,100),(310,100),(310,260),(260,260)],'#fff',4)+L(310,180,360,180)+bxx(360,140,'νικητής','#fff')+bxx(360,320,'Αλίκη',b)+PL([(600,180),(650,180),(650,360),(600,360)],'#fff',4)+AR(650,270,740,270)+bxx(750,230,'πρόεδρος',y)
card(3313,'Είναι δίκαιη η σειρά των μονομαχιών;',S(s,1010,420),'Σχέδιο εκλογής σε δύο γύρους: πρώτα Βέτα εναντίον Κλέωνα και μετά ο νικητής εναντίον της Αλίκης')
q=lambda x,Y:(90+x*460,480-Y*460)
s=PL([q(0,0),q(1,0),q(1,1),q(0,1)],'#fff',4,'none',True)+''.join(L(*q(*u),*q(*v)) for u,v in [((0,0),(1,1)),((0,1),(.75,.25)),((1,.5),(.5,0)),((.75,.75),(1,.5)),((.25,.25),(.75,.25))])+AR(*q(0,0),*q(1,0),a,8,28)+AR(*q(0,0),*q(0,1),b,8,28)+D(*q(0,0),9)+T(320,522,'α',a,40)+T(50,250,'β',b,40)+AR(304,498,336,498,a,2,9)+AR(34,226,66,226,b,2,9)
card(3969,'Εκφράστε τα διανύσματα με τα α και β',S(s,640,550),'Ορθογώνιο χωρισμένο σε επτά κομμάτια, με τα διανύσματα α και β στις πλευρές από την κάτω αριστερή κορυφή')
# 4217
f=lambda x:1+.45*x+1.1*sin(x*1.0);al,be=.6,5.2;sl=(f(be)-f(al))/(be-al);from scipy.optimize import brentq
df=lambda x:.45+1.1*cos(x)-sl;gr=np.linspace(al+.01,be-.01,400);rt=[brentq(df,u,v) for u,v in zip(gr,gr[1:]) if df(u)*df(v)<0];xi=rt[0];print('mvt',rt)
X=lambda x:90+x*150;Yy=lambda v:420-v*105
s=AR(40,420,960,420,'#cfe0f2',3)+AR(90,450,90,10,'#cfe0f2',3)+PL([(X(t),Yy(f(t))) for t in np.linspace(al,be,200)],'#fff',5)+L(X(al),Yy(f(al)),X(be),Yy(f(be)),a,4)+L(X(xi-1.1),Yy(f(xi)-1.1*sl),X(xi+1.6),Yy(f(xi)+1.6*sl),b,5)
for t,n_,c,nm in [(al,'α',a,'A'),(xi,'ξ',b,'M'),(be,'β',a,'B')]: s+=L(X(t),420,X(t),Yy(f(t)),'#cfe0f2',2,'7 6')+D(X(t),Yy(f(t)),9,c)+T(X(t),444,n_,c,32)+T(X(t)-(22 if nm!='B' else -24),Yy(f(t))-20,nm,c,30)
card(4217,'Θεώρημα Μέσης Τιμής',S(s,980,470)+M(r"f'(\xi)=\frac{f(\beta)-f(\alpha)}{\beta-\alpha}",34),'Γραφική παράσταση με χορδή ΑΒ και εφαπτομένη στο σημείο Μ με τετμημένη ξ, παράλληλη προς τη χορδή')
rep=lambda n,p,q:any((n-p*i)>=0 and (n-p*i)%q==0 for i in range(n//p+1))
assert max(n for n in range(200) if not rep(n,4,7))==17
s=''.join((lambda x,Y,o:f'<rect x="{x}" y="{Y}" width="84" height="70" rx="10" fill="{b if o else "#1d4468"}" stroke="{y if n==17 else "none"}" stroke-width="6"/>'+T(x+42,Y+37,str(n),'#12304f' if o else '#fff',32,w='bold'))(20+(n%10)*98,10+n//10*86,rep(n,4,7)) for n in range(30))
card(4273,'Θεώρημα του Sylvester',M(r'ap+bq,\quad p,q\ge0:\qquad\text{μέγιστος που λείπει}=ab-a-b',36)+S(s,1010,275),'Πίνακας 0 έως 29 με χρωματισμένους όσους γράφονται ως 4p + 7q και σημειωμένο τον 17','a = 4, b = 7: με πράσινο όσοι γράφονται ως 4p + 7q')
card(4344,'Βρείτε όλους τους πρώτους p, q',M(r'p\,(p^4+p^2+10q)=q\,(q^2+3)',58),'Η εξίσωση p(p⁴ + p² + 10q) = q(q² + 3) με αγνώστους τους πρώτους αριθμούς p και q','Αργεντινή · IberoAmerican TST 2024 · Πρόβλημα 1')
hx=[(270+230*cos(rd(120-60*i)),240-230*sin(rd(120-60*i))) for i in range(6)];md=lambda i,j:((hx[i][0]+hx[j][0])/2,(hx[i][1]+hx[j][1])/2);PQ=[md(0,1),md(2,3),md(4,5)]
s=PL(hx,'#fff',5,'none',True)+PL(PQ,b,5,b,True,o=.4)+''.join(T(270+262*cos(rd(120-60*i)),240-255*sin(rd(120-60*i)),'ABCDEF'[i],y,30) for i in range(6))+''.join(D(*p,8,b)+T(270+(p[0]-270)*1.13,240+(p[1]-240)*1.13,n_,b,30) for p,n_ in zip(PQ,'PQR'))
card(4701,'Ένα τυχαίο σημείο μέσα στο εξάγωνο',S(s.replace('<svg','<svg'),560,490),'Κανονικό εξάγωνο ABCDEF με σκιασμένο το τρίγωνο PQR που ενώνει τα μέσα των πλευρών AB, CD, EF','Ποια είναι η πιθανότητα να βρεθεί μέσα στο τρίγωνο PQR;')
G=lambda t:t+.25*t*t;Ff=lambda t:.9*t+1.0*sin(1.3*t);G1=lambda t:1+.5*t;F1=lambda t:.9+1.3*cos(1.3*t);A0,B0=.5,3.4
gg=lambda t:(Ff(B0)-Ff(A0))*G1(t)-(G(B0)-G(A0))*F1(t);gr=np.linspace(A0,B0,300);rt=[brentq(gg,u,v) for u,v in zip(gr,gr[1:]) if gg(u)*gg(v)<0];t0=rt[0];print('cauchy',rt)
X=lambda v:80+v*135;Yy=lambda v:380-v*90
tx=(G(t0),Ff(t0));m=(Ff(B0)-Ff(A0))/(G(B0)-G(A0))
s=AR(40,380,980,380,'#cfe0f2',3)+AR(80,405,80,10,'#cfe0f2',3)+T(960,408,'g(t)','#cfe0f2',28)+T(125,25,'f(t)','#cfe0f2',28)+PL([(X(G(t)),Yy(Ff(t))) for t in np.linspace(A0,B0,200)],'#fff',5)+L(X(G(A0)),Yy(Ff(A0)),X(G(B0)),Yy(Ff(B0)),a,4)+L(X(tx[0]-1.5),Yy(tx[1]-1.5*m),X(tx[0]+2),Yy(tx[1]+2*m),b,5)+D(X(tx[0]),Yy(tx[1]),9,b)+T(X(tx[0])-12,Yy(tx[1])-26,'t = x₀',b,28,'end')+D(X(G(A0)),Yy(Ff(A0)),9,a)+T(X(G(A0))+16,Yy(Ff(A0))+20,'t = a',a,28,'start')+D(X(G(B0)),Yy(Ff(B0)),9,a)+T(X(G(B0))+16,Yy(Ff(B0))+22,'t = b',a,28,'start')
card(5298,'Θεώρημα Μέσης Τιμής του Cauchy',S(s,1040,425)+M(r"[f(b)-f(a)]\,g'(x_0)=[g(b)-g(a)]\,f'(x_0)",36),'Καμπύλη με συντεταγμένες g(t), f(t), η χορδή των άκρων και εφαπτομένη παράλληλη στη χορδή','Η καμπύλη (g(t), f(t)) έχει εφαπτομένη παράλληλη στη χορδή των άκρων της')
sd=[2000,2006,2008,2009];sd+=[sd[0]+sd[1]-sd[3]];sd+=[sd[1]+sd[2]-sd[4]];p=(0.,0.);pp=[p]
for i,l in enumerate(sd): p=(p[0]+l*cos(rd(60*i)),p[1]+l*sin(rd(60*i)));pp.append(p)
assert math.hypot(*pp[-1])<1e-6
q=[(190+p[0]*.118,465-p[1]*.118) for p in pp[:6]];cx=sum(p[0] for p in q)/6;cy=sum(p[1] for p in q)/6
s=PL(q,'#fff',5,'none',True)
for i in range(6):
    m=((q[i][0]+q[(i+1)%6][0])/2,(q[i][1]+q[(i+1)%6][1])/2);s+=T(cx+(m[0]-cx)*1.24,cy+(m[1]-cy)*(1.13 if i in(0,3) else 1.24),str(sd[i]) if i<4 else '?',y if i<4 else a,32)+T(cx+(q[i][0]-cx)*.78,cy+(q[i][1]-cy)*.8,'120°','#cfe0f2',24)
card(5652,'Πόση είναι η περίμετρος του εξαγώνου;',S(s,640,510),'Εξάγωνο με όλες τις γωνίες 120°, τέσσερις διαδοχικές πλευρές 2000, 2006, 2008, 2009 και δύο άγνωστες')
card(5728,'Πόσα ζεύγη θετικών ακεραίων (m, n);',M(r'm^2\,n=20^{20}',90),'Η εξίσωση m²n = 20²⁰ με αγνώστους τους θετικούς ακεραίους m και n','Hong Kong International Mathematical Olympiad 2022')
f=lambda x:abs(x-1)+abs(x+1);X=lambda x:500+x*110;Yy=lambda v:430-v*68;c0=5.2
s=PL([(X(-c0/2),Yy(c0)),(X(-1),Yy(2)),(X(1),Yy(2)),(X(c0/2),Yy(c0))],b,1,b,True,o=.4)+AR(120,430,890,430,'#cfe0f2',3)+AR(500,455,500,10,'#cfe0f2',3)+PL([(X(t),Yy(f(t))) for t in(-3,-1,1,3)],'#fff',5)+L(150,Yy(c0),850,Yy(c0),y,5)+T(870,Yy(c0),'y = c',y,30,'start')+L(X(-1),430,X(-1),Yy(2),'#cfe0f2',2,'7 6')+L(X(1),430,X(1),Yy(2),'#cfe0f2',2,'7 6')+T(X(-1),454,'−1','#fff',26)+T(X(1),454,'1','#fff',26)+T(510,Yy(2)+22,'2','#fff',26,'start')+T(600,Yy(3.6),'E = 30','#fff',34)
card(5808,'Για ποιο c το εμβαδόν είναι 30;',S(s,1000,470),'Η γραφική παράσταση της y = |x − 1| + |x + 1|, η ευθεία y = c και σκιασμένο το χωρίο ανάμεσά τους','y = |x − 1| + |x + 1| · το σχήμα δεν είναι υπό κλίμακα')
random.seed(4);an=[i*36+random.uniform(-9,9) for i in range(10)];q=[(550+150*cos(rd(t)),255+118*sin(rd(t))) for t in an];s=''
for i,j in itertools.combinations(range(10),2):
    (x1,y1),(x2,y2)=q[i],q[j];l=math.hypot(x2-x1,y2-y1);ux,uy=(x2-x1)/l,(y2-y1)/l;s+=L(x1-1500*ux,y1-1500*uy,x1+1500*ux,y1+1500*uy,'#6f9cc8',1.3)
s+=PL(q,y,6,'none',True)+''.join(D(*p,7,a) for p in q)
card(5909,'Πλευρές και διαγώνιοι ενός 10-γώνου',S(s,1100,510),'Κυρτό δεκάγωνο με όλες τις πλευρές και τις διαγωνίους του προεκτεταμένες σε ευθείες','Πόσα σημεία τομής έχουν οι ευθείες έξω από το δεκάγωνο;')
from fractions import Fraction as Fr
def bor(ks):
    v=[Fr(1,k) for k in ks];n=len(v);tot=Fr(0)
    for sg in itertools.product((1,-1),repeat=n):
        e_=1+sum(p*q for p,q in zip(sg,v));sg_=np.prod(sg);tot+=int(sg_)*(e_**n)*(1 if e_>0 else -1 if e_<0 else 0)
    pr=Fr(1)
    for q in v: pr*=q
    return tot/(2**n*factorial(n)*pr)
assert bor([3,5,7,9,11,13])==1;z=bor([3,5,7,9,11,13,15]);dl=float(1-z)*pi/2;print('borwein',dl);assert abs(dl-2.31e-11)<1e-13 and z==Fr(467807924713440738696537864469,467807924720320453655260875000)
card(6414,'Το μοτίβο που σπάει',M(r'\int_0^\infty\frac{\sin x}{x}\,dx=\frac{\pi}{2}',34)+M(r'\int_0^\infty\frac{\sin x}{x}\cdot\frac{\sin(x/3)}{x/3}\,dx=\frac{\pi}{2}',34)+'<div style="font-size:30px;line-height:.7">⋮</div>'+M(r'\int_0^\infty\frac{\sin x}{x}\cdot\frac{\sin(x/3)}{x/3}\cdots\frac{\sin(x/13)}{x/13}\,dx=\frac{\pi}{2}',34)+f'<div style="color:{a}">'+M(r'\int_0^\infty\frac{\sin x}{x}\cdot\frac{\sin(x/3)}{x/3}\cdots\frac{\sin(x/15)}{x/15}\,dx\approx\frac{\pi}{2}-2{,}31\cdot10^{-11}',34)+'</div>','Τα ολοκληρώματα Borwein: ίσα με π/2 ως τον παράγοντα x/13 και ελάχιστα μικρότερο με τον παράγοντα x/15')
dn=['Δευτέρα','Τρίτη','Τετάρτη','Πέμπτη','Παρασκευή','Σάββατο','Κυριακή'];t=lambda R_:tb([[yr,(lambda k:f'<b style="color:{y}">{dn[k]}</b>' if k>4 else dn[k])(datetime.date(yr,1,1).weekday())] for yr in R_],['Έτος','1η Ιανουαρίου'],30)
card(6526,'1η Ιανουαρίου: Σάββατο ή Κυριακή;',row(t(range(2021,2029)),t(range(2029,2037)),gap=60),'Πίνακας με την ημέρα της εβδομάδας που πέφτει η 1η Ιανουαρίου από το 2021 ως το 2036','Σε βάθος χρόνου, ποια από τις δύο ημέρες είναι πιο πιθανή;')
bw=lambda t,q:box(t,q,b,340)
card(6574,'Τα τρία αξιώματα του Kolmogorov',row(bw('1',M(r'P(A)\ge0',38)+'για κάθε ενδεχόμενο A'),bw('2',M(r'P(\Omega)=1',38)+'για τον δειγματικό χώρο Ω'),bw('3',M(r'\begin{aligned}&P(A\cup B)=\\&P(A)+P(B)\end{aligned}',30)+'όταν A και B δεν γίνονται μαζί'),gap=26),'Τα τρία αξιώματα των πιθανοτήτων: μη αρνητικότητα, πιθανότητα 1 για το Ω και προσθετικότητα','Το τρίτο ισχύει και για άπειρη ακολουθία ξένων ανά δύο ενδεχομένων')
X=lambda x:70+x*2.4;Yy=lambda v:180-v*130
s=AR(40,180,1060,180,'#cfe0f2',3)+AR(70,350,70,10,'#cfe0f2',3)+PL([(X(t*t),Yy(cos(t))) for t in np.linspace(0,20,900)],b,5)+T(55,50,'1','#fff',26,'end')+T(55,310,'−1','#fff',26,'end')
for k_,n_ in [(1,'4π²'),(2,'16π²'),(3,'36π²')]: v=(2*pi*k_)**2;s+=L(X(v),50,X(v),180,y,2,'7 6')+D(X(v),50,8,y)+T(X(v),208,n_,y,28)
card(6791,'y = cos(√x)',S(s,1100,360),'Γραφική παράσταση της cos√x: οι κορυφές στα 0, 4π², 16π², 36π² απομακρύνονται ολοένα','Οι κορυφές βρίσκονται στα x = 0, 4π², 16π², 36π²: οι αποστάσεις τους μεγαλώνουν')
s='';n=0
for i in range(10):
    x=20+(i%5)*215;Y=20+(i//5)*180;s+=f'<rect x="{x}" y="{Y}" width="180" height="140" rx="16" fill="none" stroke="{y if i==6 else "#cfe0f2"}" stroke-width="5"/>'
    for dx in ([55,125] if i==6 else [90]): s+=D(x+dx,Y+70,24,a if i==6 else b);n+=1
assert n==11
card(6972,'Η αρχή του περιστερώνα',S(s,1090,360),'Έντεκα κουκκίδες μοιρασμένες σε δέκα κουτιά: ένα κουτί, σημειωμένο με κίτρινο, έχει δύο','11 αντικείμενα σε 10 κουτιά: κάποιο κουτί έχει τουλάχιστον 2')
card(107,'Μικρό Θεώρημα του Fermat',M(r'a^{p-1}\equiv1\pmod p',56)+'<div style="font-size:28px;margin:6px 0 26px">p πρώτος, ο a δεν διαιρείται από τον p</div>'+tb([['1913','Hensel','«der kleine Fermatsche Satz»'],['1939','Uspensky','«Fermat’s Little Theorem»'],['1945','Kaplansky','ο όρος σε άρθρο του American Mathematical Monthly']],None,27,'left'),'Η διατύπωση του μικρού θεωρήματος του Fermat και τρεις αναφορές του ονόματος: 1913, 1939, 1945')
exec(open('gen2.py').read())
for n,(h_,al_) in C.items(): open(f'{O_}/{W[n][1]}_{W[n][2]}.html','w').write(CSS.replace('''"DejaVu Sans"''','"DejaVu Sans",sans-serif')+h_)
json.dump({str(n):v[1] for n,v in C.items()},open('alts.json','w'),ensure_ascii=False,indent=1);print(len(C))
