import json
ids=open('ids.txt').read().split();N=json.load(open('new-content.json'));p=ids[30];c=N[p]['content']
R=[('M={(x,y)|x\\in A, y\\in A}','M=\\{(x,y)\\mid x\\in A,\\ y\\in A\\}'),('|=4 ή|','|=4\\ \\text{ ή }\\ |')]
for o,n in R:
    assert c.count(o)==1,(o,c.count(o)); c=c.replace(o,n)
N[p]['content']=c;json.dump(N,open('new-content.json','w'),ensure_ascii=False,indent=1);print('ok')
