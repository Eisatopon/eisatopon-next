import json,sys
sys.path.insert(0,'../..');import bl
n=json.load(open('new-content.json'));ids=open('ids.txt').read().split();sk=json.load(open('skip.json'));urls=[]
for p,v in n.items(): urls.append(bl.patch(p,v)['url'])
L=json.load(open('../../review/drafted.json'))
for k,why in sk.items():
    p=ids[int(k)];d=bl.get(p)
    if d.get('status')!='LIVE': continue
    bl.revert(p);L.append(['c7#'+k+' ('+why+')',p,d['title'],'DRAFT'])
json.dump(L,open('../../review/drafted.json','w'),ensure_ascii=False,indent=1)
json.dump(urls,open('urls.json','w'),indent=0);print(len(urls))
EX=[('8115463890759680036', 'c5#31 (διπλότυπο του c7#24, ίδιο θέμα study4exams· κρατήθηκε η c7#24 με τη σχετική εικόνα Calculus)')]
for p,why in EX:
    d=bl.get(p)
    if d.get('status')=='LIVE': bl.revert(p);L.append([why,p,d['title'],'DRAFT']);print('draft',why)
json.dump(L,open('../../review/drafted.json','w'),ensure_ascii=False,indent=1)
