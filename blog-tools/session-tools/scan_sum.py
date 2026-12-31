import json,os,collections,re
from urllib.parse import urlsplit
S=os.environ['S']+'/scan/'
H=lambda u:urlsplit(u).netloc
for k in('imgs','links'):
    U=json.load(open(S+k+'.json'));R={}
    for l in open(S+k+'_res.jsonl'):
        d=json.loads(l);R[d['u']]=d
    C=collections.Counter();bad=collections.defaultdict(list)
    for u,d in R.items():
        m=d['m'].split(' ');code=m[0];ct=m[1] if len(m)>1 else ''
        s='ok'
        if not code: s='badurl'
        elif code in('404','410'): s='dead'
        elif code=='000': s='noconn%d'%d['rc']
        elif code in('401','403','429','406'): s='blocked'+code
        elif code[0]=='5': s='5xx'
        elif k=='imgs' and 'html' in ct: s='html'
        elif k=='links' and re.search(r'\.(pdf|docx?|djvu|zip|ps)$',urlsplit(u).path,re.I) and 'html' in ct: s='pdf>html'
        elif k=='links' and re.search(r'not found|404|δεν βρέθηκε|for sale|domain',d['t'],re.I): s='soft404'
        C[s]+=1
        if s!='ok': bad[s].append(u)
    print('##',k,len(U),dict(C))
    for s,L in bad.items(): print(' ',s,'posts',len({i for u in L for i in U[u]}),collections.Counter(map(H,L)).most_common(9))
    json.dump(bad,open(S+k+'_bad.json','w'))
