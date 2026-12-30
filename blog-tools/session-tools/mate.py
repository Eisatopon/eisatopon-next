"""mate.py "<FEN>" <n>: όλα τα κλειδιά για ματ σε n (πλήρης αναζήτηση) και οι άμυνες. mate.py --sf "<FEN>": Stockfish (5 s, 3 γραμμές)."""
import sys,chess,chess.engine,functools
def can(b,n):   # ο παίκτης που έχει σειρά κάνει ματ σε ≤ n;
    k=(b.epd(),n)
    if k in C:return C[k]
    r=False
    M=sorted(b.legal_moves,key=lambda m:(not b.gives_check(m)))
    for m in M:
        if n==1 and not b.gives_check(m):break
        b.push(m);x=key(b,n);b.pop()
        if x:r=True;break
    C[k]=r;return r
def key(b,n):   # μόλις παίχτηκε το κλειδί: ο αντίπαλος χάνει σε n;
    if b.is_checkmate():return True
    if n<=1 or b.is_stalemate() or b.is_insufficient_material():return False
    if not any(True for _ in b.legal_moves):return False
    for d in b.legal_moves:
        b.push(d);x=can(b,n-1);b.pop()
        if not x:return False
    return True
C={}
if __name__=='__main__':
    if sys.argv[1]=='--sf':
        b=chess.Board(sys.argv[2]);e=chess.engine.SimpleEngine.popen_uci('/usr/games/stockfish')
        for i in e.analyse(b,chess.engine.Limit(time=5),multipv=3):print(i['score'].white(),b.variation_san(i['pv'][:14]))
        e.quit();sys.exit()
    b=chess.Board(sys.argv[1]);n=int(sys.argv[2]);print(b.unicode(borders=False));s=b.status()
    print('θέση:',s if s else 'κανονική');K=[]
    for m in list(b.legal_moves):
        san=b.san(m);b.push(m);x=key(b,n);b.pop()
        if x:K.append(m);print('ΚΛΕΙΔΙ',san)
    print('συντομότερο ματ:',next((j for j in range(1,n+1) if can(b,j)),None),'| κλειδιά:',len(K))
    for m in K[:2]:
        b.push(m);print('μετά από',m)
        for d in list(b.legal_moves) if n>1 else []:
            ds=b.san(d);b.push(d);A=[]
            for w in list(b.legal_moves):
                ws=b.san(w);b.push(w)
                if key(b,n-1):A.append(ws)
                b.pop()
            b.pop();print('  ',ds,'→',', '.join(A))
        b.pop()
