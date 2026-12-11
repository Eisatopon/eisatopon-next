import json,sys
sys.path.insert(0,'../..');import bl
n=json.load(open('new-content.json'));ids=open('ids.txt').read().split();sk=json.load(open('skip.json'));urls=[]
for p,v in n.items(): urls.append(bl.patch(p,v)['url'])
L=json.load(open('../../review/drafted.json'))
for k,why in sk.items():
    p=ids[int(k)];d=bl.get(p)
    if d.get('status')!='LIVE': continue
    bl.revert(p);L.append(['c2#'+k+' ('+why+')',p,d['title'],'DRAFT'])
json.dump(L,open('../../review/drafted.json','w'),ensure_ascii=False,indent=1)
json.dump(urls,open('urls.json','w'),indent=0);print(len(urls))
p='7882161540347410446';d=bl.get(p)
if d.get('status')=='LIVE':
    bl.revert(p);L.append(['c1#36 (διπλότυπο του παλαιότερου c2#12)',p,d['title'],'DRAFT'])
    json.dump(L,open('../../review/drafted.json','w'),ensure_ascii=False,indent=1)
print(bl.get(p)['status'])
