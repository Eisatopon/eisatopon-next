# relbuild.py <all.json> <related2 παλιό> <έξοδος> [dims.json]: ξαναφτιάχνει τα «Σχετικά άρθρα». Μόνο ζωντανές αναρτήσεις ΜΕ μικρογραφία, σημερινοί τίτλοι, 8 ανά ανάρτηση.
import json,re,sys,os,glob,html,unicodedata,datetime
from urllib.parse import urlparse
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
A=json.load(open(sys.argv[1]));OLD=sys.argv[2];OUT=sys.argv[3];os.makedirs(OUT,exist_ok=True)
P=[dict(p=urlparse(a['u']).path,t=re.sub(r'\s+',' ',a['t']).strip(),th=a['th'],l=a['l'],c=a['c']) for a in A];P=[x for x in P if x['p'] and x['t']];ix={x['p']:i for i,x in enumerate(P)}
B='https://blogger.googleusercontent.com/img/'
def tok(u):
    if not u or u.startswith('data:') or not u.startswith('http'):return ''
    u=u.replace('http://','https://')
    if u.startswith(B):
        v=u[len(B):]
        w=re.sub(r'([/=])(?:s|w)\d{1,4}(?:-[a-z]+\d*)*(?=/|$)',r'\1~',v,count=1)
        return w
    return u
for x in P:x['k']=tok(x['th'])
if len(sys.argv)>4: # dims.json: έξω οι νεκρές και οι πολύ μικρές εικόνες (το θέμα κρύβει κάτω από 110×64)
    DM=json.load(open(sys.argv[4]))
    for x in P:
        d=DM.get(x['k'])
        if x['k'] and d is not None and (d[0]<110 or d[1]<64):x['k']=''
def txt(x):
    c=re.sub(r'<(script|style).*?</\1>','',x['c'],flags=re.S);c=c.split('Ρώτα το AI')[0];c=re.sub(r'\$[^$]{0,400}\$|\\\(.*?\\\)|\\\[.*?\\\]',' ',c,flags=re.S)
    c=html.unescape(re.sub('<[^>]+>',' ',c));s=(x['t']+' ')*4+' '.join(l+' ' for l in x['l'])*2+c[:2500]
    s=''.join(ch for ch in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(ch));return s.replace('ς','σ')
stop='και το τα τη την τον του των οι ο η να που με σε για από απο στο στη στην στον στα στισ τισ τουσ ειναι ενα ενασ μια μιασ αν ωστε οτι τι ποσο ποια ποιο ποιοσ πωσ δεν θα εχει κατι αυτο αυτη ή σασ μασ υποδειξη απαντηση θελεισ δεσ τοτε εχουν καθε'.split()
V=TfidfVectorizer(token_pattern=r'[^\W\d_]{3,}',stop_words=stop,min_df=2,max_df=.15,sublinear_tf=True,dtype=np.float32);X=V.fit_transform([txt(x) for x in P])
C=np.array([i for i,x in enumerate(P) if x['k']]);XC=X[C].T.tocsr();print('αναρτήσεις',len(P),'με μικρογραφία',len(C),X.shape,flush=True)
old={}
for f in glob.glob(OLD+'/[0-9]*.json'):old.update(json.load(open(f)))
spirit=np.array(['Πνευματικοί Λόγοι' in x['l'] for x in P])
R={};keep=fill=0
for s in range(0,len(P),800):
    M=(X[s:s+800]@XC).toarray()
    for r in range(M.shape[0]):
        i=s+r;me=P[i]['p'];sel=[];T={P[i]['t']}
        def add(j):
            q=P[j]
            if j==i or not q['k'] or q['t'] in T or spirit[j]!=spirit[i]:return False
            T.add(q['t']);sel.append(j);return True
        for it in old.get(me,[]):
            j=ix.get(urlparse(it[1]).path)
            if j is not None and len(sel)<8 and add(j):keep+=1
        if len(sel)<8:
            row=M[r];top=np.argpartition(-row,40)[:40];top=top[np.argsort(-row[top])]
            for t in top:
                if len(sel)>=8 or row[t]<.06:break
                if int(C[t]) not in sel and add(int(C[t])):fill+=1
        R[me]=[[P[j]['t'],P[j]['p'],P[j]['k']] for j in sel]
def h(s):
    v=0x811c9dc5
    for b in s.encode():v=((v^b)*0x01000193)&0xffffffff
    return v
S=[{} for _ in range(4096)]
for p,l in R.items():
    if l:S[h(p)%4096][p]=l
for k,d in enumerate(S):json.dump(d,open(f'{OUT}/{k:04d}.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(dict(buckets=4096,count=sum(map(len,S)),k=8,built=str(datetime.date.today()),thumbs=True),open(OUT+'/meta.json','w'))
n=[len(l) for l in R.values()];print('κρατήθηκαν',keep,'νέες',fill,'πλήθος καρτών:',{k:n.count(k) for k in range(9)})
