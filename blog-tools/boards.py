"""Διακοσμητικοί πίνακες calculus (δικοί μας, SVG→PNG) και σχήματα."""
import math,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import figs
CH='#f4f1e6';YEL='#f3d36b';BLU='#9fd3f0';PNK='#f2a7b8'
def board(items,W=800,H=450,seed=0):
    fr=f'<rect width="{W}" height="{H}" rx="16" fill="#8a5a2b"/><rect x="16" y="16" width="{W-32}" height="{H-32}" rx="8" fill="#23443a"/>'
    noise=''.join(f'<circle cx="{(i*97+seed*31)%W}" cy="{(i*53+seed*17)%H}" r="{1+(i%3)}" fill="#ffffff" opacity="0.04"/>' for i in range(160))
    tray=f'<rect x="{W*0.3}" y="{H-20}" width="{W*0.4}" height="10" rx="4" fill="#6b4421"/><rect x="{W*0.36}" y="{H-26}" width="36" height="8" rx="3" fill="#f4f1e6"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Serif, serif">{fr}{noise}{items}{tray}</svg>'
def t(x,y,s,size=34,fill=CH,rot=0,it=True):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}"{" font-style=\"italic\"" if it else ""} transform="rotate({rot} {x} {y})">{s}</text>'
def curve(x0,y0,w,h,fn,a,b,col=CH,n=80):
    pts=[(x0+w*(i/n),y0-h*fn(a+(b-a)*i/n)) for i in range(n+1)]
    return '<polyline fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" points="%s"/>'%(col,' '.join(f'{x:.1f},{y:.1f}' for x,y in pts))
def axes(x0,y0,w,h,col=CH):
    return f'<g stroke="{col}" stroke-width="2.5" opacity="0.9"><line x1="{x0-10}" y1="{y0}" x2="{x0+w}" y2="{y0}"/><line x1="{x0}" y1="{y0+10}" x2="{x0}" y2="{y0-h}"/></g>'
def b1():
    it=t(60,95,'∫ₐᵇ f(x) dx = F(b) − F(a)',32,YEL)+t(60,170,'lim  sin x / x = 1',32)+t(98,196,'x→0',18,CH)
    it+=t(70,270,"f′(x₀) = lim  (f(x) − f(x₀))/(x − x₀)",26,BLU)+t(258,296,'x→x₀',16,CH)
    it+=f'<text x="80" y="360" font-size="30" fill="{PNK}" font-style="italic">e<tspan dy="-14" font-size="20">iπ</tspan><tspan dy="14"> + 1 = 0</tspan></text>'+t(330,380,'dy/dx',34,YEL,-6)
    fn=lambda x:40+30*math.sin(x)+0.9*x*x;a,b,X0,Y0,Wd=0,9.5,520,330,220
    it+=axes(X0,Y0,230,220)+curve(X0,Y0,Wd,1,fn,a,b)
    u=6.6;du=1e-5;m=(fn(u+du)-fn(u-du))/(2*du);px=X0+Wd*(u-a)/(b-a);py=Y0-fn(u)
    sl=-m*(b-a)/Wd;dx=50
    it+=f'<line x1="{px-dx}" y1="{py-sl*dx}" x2="{px+dx}" y2="{py+sl*dx}" stroke="{YEL}" stroke-width="3"/><circle cx="{px}" cy="{py}" r="5" fill="{YEL}"/>'+t(748,215,'f',28)
    return board(it,seed=1)
def b2():
    it=t(50,90,'Σ',36,YEL,0,False)+t(78,90,'1/n² = π²/6',32,YEL)+t(52,114,'n=1',14,CH)+t(58,56,'∞',16,CH)
    it+=t(420,95,'(fg)′ = f′g + fg′',30,BLU)+t(60,190,'∫ eˣ dx = eˣ + c',30)
    it+=t(420,190,'ln x = ∫₁ˣ dt/t',30,PNK)+t(60,285,'f(x) = x³ − 3x',30,CH)
    ox=470+270*(2.1/4.2);oy=390-75
    it+=f'<g stroke="{CH}" stroke-width="2.5" opacity="0.9"><line x1="455" y1="{oy}" x2="755" y2="{oy}"/><line x1="{ox}" y1="400" x2="{ox}" y2="225"/></g>'+curve(470,390,270,1,lambda x:75+18*(x**3-3*x),-2.1,2.1,YEL)+t(ox+6,oy+20,'O',16,CH,0,False)
    it+=t(70,380,'Δy/Δx → dy/dx',30,YEL,-3)
    return board(it,seed=2)
def b3():
    it=t(60,100,'lim (1 + 1/n)ⁿ = e',32,YEL)+t(100,124,'n→∞',16,CH)
    it+=t(450,100,'√2 ≈ 1,414',30,BLU)+t(60,200,'F′(x) = f(x)',32,CH)+t(420,200,'∀ε > 0 ∃δ > 0',28,PNK)
    it+=t(60,300,'ξ ∈ (a, b): f′(ξ) = (f(b) − f(a))/(b − a)',24,BLU)
    it+=axes(560,410,200,90)+curve(560,410,190,1,lambda x:15+60*math.exp(-x*x),-2,2,YEL)
    it+=t(80,400,'π  ∞  ∂  ∇  Δ',36,CH,0,False)
    return board(it,seed=3)
def canal(W=720,H=330):
    import html
    x0,xs,ys,y0=W/2,W/16,55,H-55
    g=lambda x:abs(x)*math.exp(1-abs(x)/2)
    pts=' '.join(f'{x0+xs*x:.1f},{y0-ys*g(x):.1f}' for x in [ -7+14*i/280 for i in range(281)])
    top=y0-ys*2
    water=' '.join(f'{x0+xs*x:.1f},{y0-ys*g(x):.1f}' for x in [-2+4*i/100 for i in range(101)])
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial"><rect width="{W}" height="{H}" rx="14" fill="#f7f9fc"/>'
    s+=f'<polygon points="{water} {x0+xs*2:.1f},{top:.1f} {x0-xs*2:.1f},{top:.1f}" fill="#7fb3e0" opacity="0.8"/>'
    s+=f'<polyline points="{pts}" fill="none" stroke="#2e6b3a" stroke-width="3.5"/>'
    s+=f'<g stroke="#263238" stroke-width="1.8"><line x1="20" y1="{y0}" x2="{W-20}" y2="{y0}"/><line x1="{x0}" y1="{y0+25}" x2="{x0}" y2="25"/></g>'
    s+=f'<polygon points="{W-20},{y0} {W-32},{y0-6} {W-32},{y0+6}" fill="#263238"/><polygon points="{x0},25 {x0-6},37 {x0+6},37" fill="#263238"/>'
    for v,l in ((-7,'−7'),(7,'7')): s+=f'<line x1="{x0+xs*v}" y1="{y0-6}" x2="{x0+xs*v}" y2="{y0+6}" stroke="#263238" stroke-width="1.8"/><text x="{x0+xs*v}" y="{y0+26}" text-anchor="middle" font-size="18" fill="#263238">{l}</text>'
    s+=f'<text x="{x0-14}" y="{y0+24}" font-size="18" fill="#263238">O</text><text x="{W-28}" y="{y0+26}" font-size="20" font-style="italic" fill="#263238">x</text><text x="{x0+10}" y="34" font-size="20" font-style="italic" fill="#263238">y</text>'
    s+=f'<text x="{x0-xs*4.6}" y="{y0-ys*1.55}" font-size="22" font-style="italic" fill="#2e6b3a">g</text></svg>'
    return s
if __name__=='__main__':
    out=sys.argv[1];P=figs.render({'board1':b1(),'board2':b2(),'board3':b3(),'canal':canal()},out);print(P)
