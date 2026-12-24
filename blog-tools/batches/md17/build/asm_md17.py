import re,json
B='/home/user/eisatopon-next/blog-tools/batches/md17/'
ids=open(B+'ids.txt').read().split()
D={};IMG={};TT={}
for f in ['md17_rep_AB.md','md17_rep_CD.md']:
    s=open(f).read()+'\n## END\n'
    d=re.search(r'^## DESC\n(.*?)(?=^## )',s,re.S|re.M).group(1)
    for k,t in re.findall(r'^- (\d+): (.+)$',d,re.M): D[int(k)]=t.strip()
    g=(re.search(r'^## IMG2TEX\n(.*?)(?=^## )',s,re.S|re.M) or re.search('(?!)|','')).group(1) if re.search(r'^## IMG2TEX\n',s,re.M) else ''
    for k,t in re.findall(r'^- (\d+): (.+)$',g,re.M): IMG[int(k)]=t.strip()
    for k,t in re.findall(r'^## TITLE (\d+): (.+)$',s,re.M): TT[int(k)]=t.strip()
SKIP={8: 'Νεκροί σύνδεσμοι: 2/2 (Drive 404, η πηγή ανοίγει άσχετη εταιρεία)', 9: 'Νεκροί σύνδεσμοι: 2/2 (Drive 404, η πηγή ανοίγει άσχετη εταιρεία)', 15: 'Νεκροί σύνδεσμοι: 5/5 (hms.gr)', 23: 'Νεκρός μοναδικός σύνδεσμος (mediafire) και διπλότυπο της 8866234931407757598 (md4)', 30: 'Νεκροί σύνδεσμοι: 5/5 (hms.gr)', 35: 'Νεκροί σύνδεσμοι: 5/5 (hms.gr)', 37: 'Νεκροί σύνδεσμοι: 16/16 (cms.org.cy)', 45: 'Νεκροί σύνδεσμοι: 28/28 (cemc.uwaterloo.ca)', 48: 'Νεκροί σύνδεσμοι: όλοι (northwestern.edu)'}
DRAFTS={5: 'Ληγμένη ανακοίνωση του 2015· η ημερομηνία και η ώρα δεν επιβεβαιώθηκαν από πηγή'}
TITLE={}
import re as _re
for _f in ('md17_rep_AB.md','md17_rep_CD.md'):
    _s=open(_f).read()+'\n## END\n'
    for _m in _re.finditer(r'^## IMG (\d+)[^\n]*\n(.*?)(?=^## )',_s,_re.S|_re.M):
        _b=_re.search(r'```[^\n]*\n(.*?)\n```',_m.group(2),_re.S)
        if _b: IMG[int(_m.group(1))]=_re.sub(r'\s*\n\s*',' ',_b.group(1).strip())
for _k in list(IMG): IMG.pop(_k,None)
for k,p in enumerate(ids):
    if k in SKIP or k in DRAFTS: continue
    t=json.load(open(B+p+'.json'))['title'].strip()
    m=None and re.match(r'XXNOMATCH Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών \(κάτω των 15,5 ετών\) - (\d+ο ΤΕΣΤ)$',t)
    if m: t='Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - '+m.group(1)
    t=TT.get(k,t); t=re.sub(r'\s+',' ',t)
    assert len(t)<=100 and not re.match(r'^\W*[a-zA-Z]\b',t),(k,t)
    TITLE[k]=t
    assert k in D and 60<=len(D[k])<=180,(k,len(D.get(k,'')))
T=json.load(open('md17_ty.json'))
json.dump(T,open('md17_ty.json','w'),ensure_ascii=False,indent=0)
json.dump({str(k):v for k,v in IMG.items()},open('md17_img.json','w'),ensure_ascii=False,indent=0)
open('_tmd17.py','w').write('TITLE='+repr(TITLE)+'\nD='+repr(D)+'\n')
EXT={}
_X={}
EXT=_X
open('_dmd17a.py','w').write('SKIP='+repr(SKIP)+'\nDRAFT='+repr(DRAFTS)+'\nDELS=dict(SKIP)\nEXTDEL='+repr(EXT)+'\nSKIP.update(DRAFT)\n')
print(len(TITLE),len(D),sorted(IMG),[(k,TITLE[k]) for k in TT if k in TITLE])
