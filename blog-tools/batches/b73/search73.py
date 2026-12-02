# expressions from multiset of digit strings with + - * / ^ and concatenation, sqrt(9), (sqrt9)!
from fractions import Fraction as F
import itertools,math,sys
def leaves(tok):
    v=F(int(tok));out={v:tok}
    if tok=='9': out[F(3)]='√9'; out[F(6)]='(√9)!'
    if tok in('3',): pass
    if tok=='4': out[F(24)]='4!'
    if tok=='5': out[F(120)]='5!'
    if tok=='7': pass
    if tok.startswith('.'): pass
    return out
def combine(A,B):
    R={}
    for a,ea in A.items():
        for b,eb in B.items():
            for v,e in [(a+b,f'({ea}+{eb})'),(a-b,f'({ea}−{eb})'),(a*b,f'({ea}·{eb})')]+([(a/b,f'{ea}/{eb}')] if b else [])+([(a**int(b),f'{ea}^{eb}')] if b.denominator==1 and 0<=b<=6 and abs(a)<100 else []):
                if abs(v)<1e6 and v not in R: R[v]=e
    return R
def splits(seq):
    # seq tuple of digits (ordered); produce all partitions into concatenated tokens preserving order
    n=len(seq)
    for cuts in itertools.product([0,1],repeat=n-1):
        toks=[];cur=seq[0]
        for c,d in zip(cuts,seq[1:]):
            if c: toks.append(cur);cur=d
            else: cur+=d
        toks.append(cur);yield toks
from functools import lru_cache
def exprs(toks):
    toks=tuple(toks)
    @lru_cache(None)
    def E(i,j):
        if j-i==1:
            return leaves(toks[i])
        R={}
        for k in range(i+1,j):
            for v,e in combine(E(i,k),E(k,j)).items():
                R.setdefault(v,e)
        return R
    return E(0,len(toks))
def run(digits,targets):
    found={}
    for perm in set(itertools.permutations(digits)):
        for toks in splits(perm):
            R=exprs(toks)
            for t in targets:
                if t not in found and F(t) in R: found[t]=R[F(t)]
    return found
if __name__=='__main__':
    print('7777',run('7777',[100]))
    print('9999',run('9999',[100]))
    f=run('1299',range(81,101))
    for t in range(100,80,-1): print(t,f.get(t))
