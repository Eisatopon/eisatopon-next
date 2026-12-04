import math
def run(N):
    pos=0;boost=False;n=1;diffs=[]
    while n<=N:
        c=n**3
        if c<=pos: n+=1;continue
        if boost:
            newp=pos+7
            if newp==c: return ('caught',c)
            boost = newp>c; pos=newp; continue
        if (c-pos)%6==0: return ('caught',c)
        diffs.append((n,(pos-n)%6))
        pos=pos+6*math.ceil((c-pos)/6); boost=True
    return ('ok',diffs[-5:],set(d for k,d in diffs if k>10))
print(run(5000))
