import json,sys
sys.path.insert(0,'../..');import bl
n=json.load(open('new-content.json'));ids=open('ids.txt').read().split();sk=json.load(open('skip.json'));urls=[]
for p,v in n.items(): urls.append(bl.patch(p,v)['url'])
L=json.load(open('../../review/drafted.json'))
for k,why in sk.items():
    p=ids[int(k)];d=bl.get(p)
    if d.get('status')!='LIVE': continue
    bl.revert(p);L.append(['c4#'+k+' ('+why+')',p,d['title'],'DRAFT'])
json.dump(L,open('../../review/drafted.json','w'),ensure_ascii=False,indent=1)
json.dump(urls,open('urls.json','w'),indent=0);print(len(urls))
EX=[('190505200728585629', 'c1#20 (διπλότυπο του παλαιότερου c4#21)'), ('4884773788594406520', 'c1#32 (διπλότυπο του παλαιότερου c4#23)'), ('8314667697470883111', 'c1#33 (διπλότυπο του παλαιότερου c4#19)'), ('2742538978527616704', 'c1#34 (διπλότυπο του παλαιότερου c4#26)'), ('2596270689055498852', 'c1#35 (διπλότυπο του παλαιότερου c4#28)'), ('7747909123083944025', 'c3#5 (διπλότυπο του παλαιότερου c4#32)'), ('5166968890847557126', 'c3#25 (διπλότυπο του παλαιότερου c4#38 (ίδιο θέμα: Νίξον και τρίτη παράγωγος))')]
for p,why in EX:
    d=bl.get(p)
    if d.get('status')=='LIVE': bl.revert(p);L.append([why,p,d['title'],'DRAFT']);print('draft',why)
json.dump(L,open('../../review/drafted.json','w'),ensure_ascii=False,indent=1)
