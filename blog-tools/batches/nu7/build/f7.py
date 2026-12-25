import sys,json,re
sys.path.insert(0,'.');import bl
f='batches/nu7/new-content.json';N=json.load(open(f));o=open('batches/nu7/ids.txt').read().split()
i=o[7];c=bl.get(i)['content'];assert c==N[i]['content']
m=re.search(r'\$\$\\begin\{aligned\}.*?\\end\{aligned\}\$\$',c,re.S);print(m.group(0))
A=[0,3,5,6,9,10,12,15];B=[1,2,4,7,8,11,13,14];L=[]
for e in (1,2,3):
    s=sum(x**e for x in A);assert s==sum(x**e for x in B)
    g=lambda T:'+'.join(f'{x}'+(f'^{e}' if e>1 else '') for x in T)
    L+=[f'&{g(A)}',f'&\\quad={g(B)}='+(f'{s:,}'.replace(',','{.}'))]
a=m.group(0).replace('&amp;','&')
n='$$\\begin{aligned}'+'\\\\ '.join(L).replace('&','&amp;' if '&amp;' in m.group(0) else '&')+'\\end{aligned}$$';print(n)
c=c.replace(m.group(0),n);bl.patch(i,{'content':c});N[i]['content']=c;json.dump(N,open(f,'w'),ensure_ascii=False,indent=1)
