import json,re,html,sys
A=json.load(open('label_now.json'));ids=open(sys.argv[1]).read().split()
byid={p['id']:p for p in A}
def keys(c):
  K=set()
  for d in re.findall(r'(?:drive\.google\.com/(?:file/d/|open\?id=|uc\?(?:export=\w+&(?:amp;)?)?id=)|docs\.google\.com/\w+/d/)([\w-]{20,})',c): K.add('D:'+d)
  for d in re.findall(r'(?:youtube\.com/embed/|youtu\.be/|watch\?v=)([\w-]{11})',c): K.add('Y:'+d)
  for d in re.findall(r'slideshare\.net/slideshow/embed_code/key/(\w+)',c): K.add('S:'+d)
  for u in re.findall(r'<img[^>]+src="([^"]+)"',c):
    if u.startswith('data:'):continue
    m=re.search(r'/(AVvXsE[\w-]{30,}|[\w-]{60,})',u);f=u.split('/')[-1]
    K.add('I:'+(m.group(1)[:50] if m else f))
  return K
BOIL=['Άνοιγμα του αρχείου σε νέα καρτέλα','Μπορείτε να διαβάσετε το αρχείο εδώ ή να το ανοίξετε σε νέα καρτέλα με το κουμπί που βρίσκεται κάτω από αυτό']
def txt(c):
  c=re.sub(r'(Δείτε (?:παρακάτω|και) τα? προηγούμεν.*)','',c,flags=re.S)
  t=html.unescape(re.sub(r'<[^>]+>',' ',c))
  for b in BOIL:t=t.replace(b,' ')
  return re.sub(r'\s+',' ',t).lower()
def sh(t,n=7):
  w=re.findall(r'[\wα-ωά-ώ]+',t);return {' '.join(w[i:i+n]) for i in range(len(w)-n+1)}
idx={}
for p in A:
  for k in keys(p['content']): idx.setdefault(k,set()).add(p['id'])
S={p['id']:sh(txt(p['content'])) for p in A}
for k,pid in enumerate(ids):
  if pid not in byid: print(k,'NOT LIVE');continue
  p=byid[pid];hit={}
  for key in keys(p['content']):
    s=idx.get(key,set())
    if key.startswith('I:') and len(s)>3: continue
    for o in s:
      if o!=pid: hit.setdefault(o,set()).add(key[:28])
  a=S[pid]
  if len(a)>=12:
    for o,b in S.items():
      if o!=pid and len(b)>=12:
        j=len(a&b)/min(len(a),len(b))
        if j>0.35: hit.setdefault(o,set()).add(f'TXT{j:.2f}/{len(a)}/{len(b)}')
  for o,why in hit.items():
    q=byid[o];print(k,p['published'][:10],'<->',q['published'][:10],q['title'][:60],q['url'],sorted(why)[:3])
