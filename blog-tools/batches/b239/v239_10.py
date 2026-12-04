from fractions import Fraction as F
import sys
N=int(sys.argv[1])
def shares(pts):
    # pts list of positions (ints mod N), returns share of each (fraction of N)
    order=sorted(range(len(pts)),key=lambda i:pts[i]); sh=[F(0)]*len(pts)
    for k in range(len(order)):
        i=order[k]; j=order[(k+1)%len(order)]
        g=(pts[j]-pts[i])%N or (N if len(pts)==1 else 0)
        sh[i]+=F(g,2); sh[j]+=F(g,2)
    return sh
def D_exp(pts):
    # D at middle of largest gap; expected shares of existing firms (random tie)
    order=sorted(pts); gaps=[]
    for k in range(len(order)):
        a=order[k]; b=order[(k+1)%len(order)]; g=(b-a)%N; gaps.append((g,a))
    m=max(g for g,_ in gaps); opts=[a+F(g,2) for g,a in gaps if g==m]
    tot=[F(0)]*len(pts)
    for o in opts:
        s=shares(list(pts)+[o]); tot=[t+s[i] for i,t in enumerate(tot)]
    return [t/len(opts) for t in tot]
def C_exp(x):
    best=None;opt=[]
    for y in range(N):
        if y in (0,x): continue
        v=D_exp([0,x,y])[2]
        if best is None or v>best: best=v;opt=[y]
        elif v==best: opt.append(y)
    bvals=[D_exp([0,x,y])[1] for y in opt]
    return sum(bvals)/len(bvals), best, opt
res=[]
for x in range(1,N//2+1):
    b,c,opt=C_exp(x); res.append((b,x,c,opt[:4]))
res.sort(reverse=True)
for r in res[:6]: print(float(r[0]/N),r[1]/N,float(r[2]/N),[o/N for o in r[3]])
