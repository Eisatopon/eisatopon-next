import json,re,html,os,unicodedata,sys
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.cluster.hierarchy import linkage,leaves_list
S='/tmp/claude-0/s/436192197584/scratchpad/';L=json.load(open(S+'q/un.json'))
N=[p for p in L if 'eis-meta' not in p['content'] and 'Πνευματικοί Λόγοι' not in p['labels']]
print(len(L),len(N),'ΠΛ',sum('Πνευματικοί Λόγοι' in p['labels'] for p in L))
t=lambda c:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<(style|script)\b.*?</\1>|<!--.*?-->',' ',c,flags=re.S)))).strip()
na=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
D=[na((p['title']+' ')*6+' '.join(l for l in p['labels'] if l!='Μαθηματικά')*3+' '+t(p['content'])[:2500]) for p in N]
X=TfidfVectorizer(token_pattern=r'[a-zα-ω]{4,}',max_df=.15,min_df=2,sublinear_tf=True).fit_transform(D).toarray()
import numpy as np;X=np.hstack([X,np.full((X.shape[0],1),1e-3)])
o=leaves_list(linkage(X,'average',metric='cosine',optimal_ordering=False));N=[N[i] for i in o];n=len(N);B=10;ix=[]
for b in range(B):
    P=N[b*n//B:(b+1)*n//B];d=f'batches/un{b+1}';os.makedirs(d,exist_ok=True);open(d+'/ids.txt','w').write('\n'.join(p['id'] for p in P)+'\n')
    for i,p in enumerate(P):
        json.dump(p,open(f"{d}/{p['id']}.json",'w'),ensure_ascii=False);ix.append(f"un{b+1}#{i} {p['id']} {p['published'][:10]} {p['title']} [{len(t(p['content']))}] {{{', '.join(l for l in p['labels'] if l!='Μαθηματικά')}}}")
    print(b+1,len(P),sum(len(t(p['content'])) for p in P)//1000,'k',Counter(l for p in P for l in p['labels']).most_common(6)[1:])
ix+=['live-done '+p['id']+' '+p['title'] for p in L if 'eis-meta' in p['content']]
open(S+'un_index.txt','w').write('\n'.join(ix)+'\n');print(Counter(p['published'][:4] for p in N))
