import json,re,urllib.request,concurrent.futures as cf
ids=open('ids.txt').read().split();L={}
for k,p in enumerate(ids):
  c=json.load(open(p+'.json'))['content']
  for u in re.findall(r'(?:href|src)="([^"]+)"',c):
    u=u.replace('&amp;','&')
    if u.startswith('//'):u='https:'+u
    if 'googleusercontent' in u or 'bp.blogspot' in u or u.startswith('data:') or not u.startswith('http'):continue
    L.setdefault(u,set()).add(k)
def chk(u):
  try:
    r=urllib.request.urlopen(urllib.request.Request(__import__('html').unescape(u),headers={'User-Agent':'eisatopon-image-research/1.0'}),timeout=25);b=r.read(300000).decode('utf8','ignore')
    bad='drive.google' in u and ('Δεν υπάρχει' in b or 'does not exist' in b or 'Sorry, the file' in b)
    if 'dropbox.com' in u and '<title>Dropbox - Error' in b: return 404,'DROPBOX-ERRORPAGE'
    if re.search(r'\.(pdf|docx?|pptx?|xlsx?|zip|rar)(\?|$)',u.lower()) and 'html' in (r.headers.get('content-type') or '') and 'dropbox' not in u and 'drive.google' not in u and 'box.com' not in u: return 404,'SOFT404-HTML:'+r.geturl()[:60]
    return r.status,('DRIVE404' if bad else '')
  except Exception as e: return getattr(e,'code',str(e)[:50]),''
with cf.ThreadPoolExecutor(12) as ex:
  for u,(s,f) in zip(L,ex.map(chk,L)):
    if s!=200 or f: print(sorted(L[u]),s,f,u[:130])
print('checked',len(L))
