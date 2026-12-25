import sys,json,re
sys.path.insert(0,'.');import bl
f='batches/nu9/new-content.json';N=json.load(open(f));i=open('batches/nu9/ids.txt').read().split()[35];c=bl.get(i)['content']
k=c.index('lecturesbureau.gr/1/wp-content');print(c[k-500:k+400])
n=re.sub(r'<div class="separator"[^>]*>\s*(<a [^>]*>)?\s*<img[^>]*lecturesbureau\.gr/1/wp-content[^>]*>\s*(</a>)?\s*</div>|<img[^>]*lecturesbureau\.gr/1/wp-content[^>]*>','',c,count=1);print(len(c)-len(n))
bl.patch(i,{'content':n});N[i]['content']=n;json.dump(N,open(f,'w'),ensure_ascii=False,indent=1)
