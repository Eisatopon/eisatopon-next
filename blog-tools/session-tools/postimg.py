"""postimg.py <batch>: h1→h2 και μεγέθη για τις ενσωματωμένες (data:) εικόνες 1200×720· τυπώνει ύποπτα υπόλοιπα"""
import json,re,sys
b=sys.argv[1];p=f'batches/{b}/new-content.json';N=json.load(open(p));o=open(f'batches/{b}/ids.txt').read().split()
def f(m):
    t=re.sub(r'\s(data-original-)?(width|height)="[^"]*"','',m.group(0));t=re.sub(r'\sstyle="[^"]*"','',t)
    return t.replace('<img','<img data-original-width="1200" data-original-height="720" width="760" style="display:block;margin:0 auto;height:auto;max-width:100%"',1)
for i,v in N.items():
    c=re.sub(r'(</?)h1\b',r'\1h2',v['content']);c=re.sub(r'<img[^>]*src="data:[^>]*>',f,c);v['content']=c
    t=re.sub(r'data:image[^"]+','',c)
    q=re.findall(r'.{25}(?:contentReference|oaicite|dropbox|κλικ στην|Click on|SEO |Alt Text).{25}',t)
    if q or len(v['title'])>95 or re.match('[A-Za-z]',v['title']): print(o.index(i),v['title'][:80],q[:3])
json.dump(N,open(p,'w'),ensure_ascii=False)
