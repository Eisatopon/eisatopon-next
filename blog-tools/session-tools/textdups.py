# textdups.py: ζεύγη αναρτήσεων με σχεδόν ίδιο κείμενο (TF-IDF σε λέξεις και δίγραμμα)
import json,re,html,os,time,numpy as np,scipy.sparse as sp
from collections import Counter
t0=time.time();A='/tmp/claude-0/s/436192197584/scratchpad/audit/';B='/home/user/eisatopon-next/blog-tools/removed-posts'
R={p['id']:p for p in json.load(open(A+'rev.json'))}
for f in('geo','gri'):R.update({k:v for k,v in json.load(open(A+f+'/live.json')).items() if v.get('content')})
gone={f[:-5].replace('reverted-','') for f in os.listdir(B)}
def tx(p):
    c=re.sub(r'<(script|style|annotation|button|details)\b.*?</\1>|<!--.*?-->','',p['content'][:60000] if 'base64' not in p['content'] else re.sub(r'base64,[^"]*','',p['content']),flags=re.S)
    c=re.sub(r'(?:🤖|Ρώτα το AI|✍️ Έλεγξε).*','',re.sub('<[^>]+>',' ',c),flags=re.S);return html.unescape(c).lower()
I=[];r=[];c=[];v=[];V={}
for i,p in R.items():
    if i in gone or 'Πνευματικοί Λόγοι' in p.get('labels',[]):continue
    w=re.findall(r'\w+',tx(p))
    if len(w)<12: continue
    w=w[:600];C=Counter(w+[a+' '+b for a,b in zip(w,w[1:])]);k=len(I);I.append(i)
    for g,n in C.items():r.append(k);c.append(V.setdefault(g,len(V)));v.append(1+np.log(n))
M=sp.csr_matrix((np.array(v,np.float32),(r,c)),shape=(len(I),len(V)));df=np.bincount(M.indices,minlength=len(V))
M=M@sp.diags(np.where((df>1)&(df<1500),np.log(len(I)/np.maximum(df,1)),0).astype(np.float32));M=sp.diags(1/np.maximum(np.sqrt(M.multiply(M).sum(1).A1 if hasattr(M.multiply(M).sum(1),'A1') else np.asarray(M.multiply(M).sum(1)).ravel()),1e-6))@M;M=M.tocsr();M.eliminate_zeros();print(M.shape,M.nnz,round(time.time()-t0))
O=[];T=M.T.tocsr()
for s in range(0,len(I),1000):
    S=(M[s:s+1000]@T).tocoo();m=S.data>.6
    O+=[(round(float(x),3),I[s+a],I[b]) for a,b,x in zip(S.row[m],S.col[m],S.data[m]) if s+a<b]
O.sort(reverse=True);json.dump(O,open(A+'textdups.json','w'));print(len(I),len(O),[sum(o[0]>t for o in O) for t in(.95,.9,.8,.7)],round(time.time()-t0))
