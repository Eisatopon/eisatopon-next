# dupdel.py <dup αρχείο> <όνομα> : ελέγχει ότι κάθε κρατημένη είναι ζωντανή, γράφει *_dels.json, τυπώνει ids
import sys,os,json,bl
from concurrent.futures import ThreadPoolExecutor as E
S=os.environ['S'];D=dict(l.rstrip('\n').split('\t')[:2] for l in open(f'{S}/{sys.argv[1]}') if l.strip());D={a:b.strip() for a,b in D.items()}
def s(i):
    try:return i,bl.get(i)['status']
    except Exception as e:return i,str(e)[:20]
st=dict(E(6).map(s,set(D)|set(D.values())));bad=[(a,b) for a,b in D.items() if st[b]!='LIVE' or b in D];go=[a for a,b in D.items() if (a,b) not in bad and st[a]=='LIVE']
print('πρόβλημα',bad,file=sys.stderr);json.dump(go,open(f'batches/misc/{sys.argv[2]}_dels.json','w'));print(' '.join(go))
