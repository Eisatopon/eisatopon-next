"""usage (from batches/<b>): dropimg.py <index>:<regex of src> …  Remove dead decorative images; if none is left, insert one from userimgs."""
import json,re,sys
sys.path.insert(0,'../..');import userimg,light
N=json.load(open('new-content.json'));o=open('ids.txt').read().split()
for a in sys.argv[1:]:
    k,rx=a.split(':',1);p=o[int(k)];c=N[p]['content']
    c,m=re.subn(r'(?:<a [^>]*>\s*)?<img[^>]*src="[^"]*'+rx+r'[^>]*>(?:\s*</a>)?','',c);assert m,a
    if '<img' not in c:
        ub,un=userimg.pick();ub=re.sub(r'\s+loading="[^"]*"','',ub).replace('<img','<img loading="eager" fetchpriority="high"',1)
        m0=re.match(r'\s*<article[^>]*>\n?',c);c=c[:m0.end()]+ub+c[m0.end():]
    N[p]['content']=c;print(k,'removed',m,'left',c.count('<img'),light.audit(c)['weakalt'])
json.dump(N,open('new-content.json','w'),ensure_ascii=False,indent=1)
