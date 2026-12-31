# divfix.py <b> : συμπληρώνει </div> που λείπουν στο τέλος του άρθρου
import json,sys
b=sys.argv[1];f=f'batches/{b}/new-content.json';N=json.load(open(f));n=0
for i,p in N.items():
    c=p['content'];k=c.count('<div')-c.count('</div>')
    if k>0:
        j=c.rfind('</article>');j=len(c) if j<0 else j;p['content']=c[:j]+'</div>'*k+'\n'+c[j:];n+=1;print('div +',k,i)
if n:json.dump(N,open(f,'w'),ensure_ascii=False,indent=1)
