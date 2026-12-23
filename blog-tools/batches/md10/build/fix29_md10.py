import json
ids=open('ids.txt').read().split();N=json.load(open('new-content.json'));p=ids[29];c=N[p]['content']
o='\\[συν^2 χ - ημ^2 χ + ημχ = \\dfrac{Μ}{888}\\]';n='\\[\\mathrm{συν}^2 x-\\mathrm{ημ}^2 x+\\mathrm{ημ}\\,x=\\dfrac{Μ}{888}\\]'
assert c.count(o)==1,c.count(o);N[p]['content']=c.replace(o,n);json.dump(N,open('new-content.json','w'),ensure_ascii=False,indent=1);print('ok')
