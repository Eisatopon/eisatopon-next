"""post2.py <batch>: μετά το χτίσιμο: αφαιρεί το παλιό banner blogspot, κείμενο μέσα σε separator, γραμμή clarku, https στις εικόνες· δείχνει τίτλους με emoji/μακρείς."""
import json,sys,re;sys.path[:0]=['session-tools','.'];from sepfix0 import bad,fix
b=sys.argv[1];f=f'batches/{b}/new-content.json';N=json.load(open(f));o=open(f'batches/{b}/ids.txt').read().split()
def endspan(c,i):
    d=0
    for m in re.finditer(r'<span\b|</span>',c[i:]):
        d+=1 if m.group(0)!='</span>' else -1
        if d==0: return i+m.end()
def debanner(c):
    n=0
    while True:
        m=re.search(r'<span style="[^"]*background-color: #38761d[^"]*">(?:&nbsp;|\s|<[^>]+>)*Διασκεδαστικά Μαθηματ',c)
        if not m: return c,n
        i=m.start();j=endspan(c,i)
        while True:
            q=re.match(r'\s*<span style="[^"]*background-color: (?:#38761d|red)',c[j:])
            if not q: break
            j=endspan(c,j+c[j:].index('<span'))
        t=re.sub(r'&nbsp;|\s','',re.sub('<[^>]+>','',c[i:j]));assert t in('ΔιασκεδαστικάΜαθηματικάwww.eisatopon.blogspot.com',),t
        c=c[:i]+c[j:];n+=1
for i,p in N.items():
  k=o.index(i);c=p['content']
  c,n=debanner(c)
  if n: print(k,'banner -',n,end='; ')
  if 'eisatopon.blogspot.com' in re.sub('<[^>]+>','',c): print(k,'BANNER LEFT')
  c=re.sub(r'<img[^>]*clarku\.edu/[^>]*>','',c)
  c=re.sub(r'(<img[^>]*src=")http://((?:physicsgg\.files\.wordpress|www\.futilitycloset|www\.pedagonet|www\.zompist|t2\.gstatic|photos3\.fotosearch)\.com)',r'\1https://\2',c)
  x=bad(c)
  if x: print(k,'sep',[(y[2],y[3]) for y in x]);c=fix(c)
  p['content']=c
  if re.search(r'[\U0001F000-\U0001FFFF]',p['title']) or len(p['title'])>95: print(k,'TITLE',len(p['title']),p['title'])
  for u in re.findall(r'<img[^>]*src="(http://[^"]+)',c): print(k,'HTTPIMG',u)
print()
json.dump(N,open(f,'w'),ensure_ascii=False,indent=1)
