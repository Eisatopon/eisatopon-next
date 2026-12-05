import json,re,math,html
from fractions import Fraction as F
def dfact(n,k):
    n=int(n); r=1
    while n>0: r*=n; n-=k
    return r
class P:
    def __init__(s,t):
        t=t.replace('\\left','').replace('\\right','').replace('\\,','').replace('\\!','')
        t=re.sub(r'\s+','',t); s.t=t; s.i=0; s.fours=0
    def peek(s,x): return s.t.startswith(x,s.i)
    def eat(s,x):
        if s.peek(x): s.i+=len(x); return True
        return False
    def expr(s):
        v=s.term()
        while True:
            if s.eat('+'): v=v+s.term()
            elif s.eat('-'): v=v-s.term()
            else: return v
    def term(s):
        v=s.unary()
        while True:
            if s.eat('\\cdot') or s.eat('\\times'): v=v*s.unary()
            elif s.eat('/') or s.eat('\\div'): v=v/s.unary()
            elif s.i<len(s.t) and (s.t[s.i].isdigit() or s.t[s.i] in '(\\{') and not s.peek('\\right') and not s.peek('\\rfloor'): v=v*s.unary()
            else: return v
    def unary(s):
        if s.eat('-'): return -s.unary()
        return s.power()
    def power(s):
        b=s.postfix()
        if s.eat('^'):
            if s.peek('{'): s.eat('{'); e=s.expr(); assert s.eat('}')
            else: e=s.postfix()
            b=pw(b,e)
            b=s.post(b)
        return b
    def post(s,v):
        while True:
            if s.eat('!!!'): v=F(dfact(v,3))
            elif s.eat('!!'): v=F(dfact(v,2))
            elif s.eat('!'): v=F(math.factorial(int(v)))
            else: return v
    def postfix(s): return s.post(s.atom())
    def atom(s):
        t=s.t
        if s.eat('('): v=s.expr(); assert s.eat(')'),t[s.i:]; return v
        if s.eat('{'): v=s.expr(); assert s.eat('}'),t[s.i:]; return v
        if s.eat('\\dfrac') or s.eat('\\frac'):
            if s.peek('{'): s.eat('{'); a=s.expr(); assert s.eat('}')
            else: a=s.digit()
            if s.peek('{'): s.eat('{'); b=s.expr(); assert s.eat('}')
            else: b=s.digit()
            return a/b
        if s.eat('\\sqrt'):
            if s.peek('{'): s.eat('{'); a=s.expr(); assert s.eat('}')
            else: a=s.digit()
            r=math.isqrt(int(a)) if a.denominator==1 else None
            if r is not None and r*r==a: return F(r)
            return F(math.sqrt(a))
        if s.eat('\\lfloor'): v=s.expr(); assert s.eat('\\rfloor'),t[s.i:]; return F(math.floor(v))
        m=re.match(r'\d+',t[s.i:])
        assert m,('bad',t[s.i:])
        s.i+=len(m.group()); s.fours+=m.group().count('4'); assert set(m.group())<= {'4'},m.group()
        return F(int(m.group()))
    def digit(s):
        d=s.t[s.i]; s.i+=1; assert d=='4'; s.fours+=1; return F(4)
def pw(b,e):
    if e.denominator==1: return b**int(e)
    return F(float(b)**float(e))
def check(pid):
    c=html.unescape(json.load(open(pid+'.json'))['content'])
    rows=re.findall(r'(\d+)&=(.*?)(?:\\\\|\\end\{aligned\})',c,re.S)
    bad=[]
    for n,e in rows:
        try:
            p=P(e); v=p.expr(); assert p.i==len(p.t),('rest',p.t[p.i:])
            ok=abs(float(v)-int(n))<1e-9 and p.fours==4
            if not ok: bad.append((n,e.strip()[:80],float(v),p.fours))
        except Exception as ex: bad.append((n,e.strip()[:80],'ERR',str(ex)[:60]))
    return rows,bad
if __name__=='__main__':
    for pid in ['4224381713902706624','5097321633342497070']:
        rows,bad=check(pid); print(pid,len(rows),'bad',len(bad))
        for b in bad: print(' ',b)
