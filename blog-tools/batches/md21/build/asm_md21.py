import re,json
B='/home/user/eisatopon-next/blog-tools/batches/md21/'
ids=open(B+'ids.txt').read().split()
D={};IMG={};TT={}
for f in ['md21_rep_AB.md','md21_rep_CD.md']:
    s=open(f).read()+'\n## END\n'
    d=re.search(r'^## DESC\n(.*?)(?=^## )',s,re.S|re.M).group(1)
    for k,t in re.findall(r'^- (\d+): (.+)$',d,re.M): D[int(k)]=t.strip()
    g=(re.search(r'^## IMG2TEX\n(.*?)(?=^## )',s,re.S|re.M) or re.search('(?!)|','')).group(1) if re.search(r'^## IMG2TEX\n',s,re.M) else ''
    for k,t in re.findall(r'^- (\d+): (.+)$',g,re.M): IMG[int(k)]=t.strip()
    for k,t in re.findall(r'^## TITLE (\d+): (.+)$',s,re.M): TT[int(k)]=t.strip()
SKIP={9: '(ήδη διαγραμμένη με εντολή χρήστη)', 10: 'Διπλότυπο της 5273076041505124500 (c33)', 12: 'Νεκροί σύνδεσμοι: 14/14 (emelak.gr)', 20: 'Διπλότυπο της 4142124145521326669 (ta14)', 23: 'Διπλότυπο της 2523243453070057792 (sy3)', 14: 'Νεκροί σύνδεσμοι: 28/28 (cemc.uwaterloo.ca, Euclid)', 15: 'Νεκροί σύνδεσμοι: 18/18 (cemc.uwaterloo.ca, Hypatia)', 16: 'Νεκροί σύνδεσμοι: 18/18 (cemc.uwaterloo.ca, Galois)', 17: 'Νεκροί σύνδεσμοι: 18/18 (cemc.uwaterloo.ca, Fryer)', 18: 'Νεκροί σύνδεσμοι: 30/30 (cemc.uwaterloo.ca, Cayley)', 19: 'Νεκροί σύνδεσμοι: 49/49 (cemc.uwaterloo.ca, Gauss)'}
DRAFTS={25: 'Ο κρυπτάριθμος έχει δύο λύσεις (T+E+N = 7 ή 14)· δεν βρέθηκε πηγή με επιπλέον συνθήκη'}
TITLE={}
IMG_DROP=()
import re as _re
for _f in ('md21_rep_AB.md','md21_rep_CD.md'):
    _s=open(_f).read()+'\n## END\n'
    for _m in _re.finditer(r'^## IMG (\d+)[^\n]*\n(.*?)(?=^## )',_s,_re.S|_re.M):
        _b=_re.search(r'```[^\n]*\n(.*?)\n```',_m.group(2),_re.S)
        if _b: IMG[int(_m.group(1))]=_re.sub(r'\s*\n\s*',' ',_b.group(1).strip())

for _k in IMG_DROP: IMG.pop(_k,None)
for k,p in enumerate(ids):
    if k in SKIP or k in DRAFTS: continue
    t=json.load(open(B+p+'.json'))['title'].strip()
    m=None and re.match(r'XXNOMATCH Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών \(κάτω των 15,5 ετών\) - (\d+ο ΤΕΣΤ)$',t)
    if m: t='Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - '+m.group(1)
    t=TT.get(k,t); t=re.sub(r'\s+',' ',t)
    assert len(t)<=100 and not re.match(r'^\W*[a-zA-Z]\b',t),(k,t)
    TITLE[k]=t
    assert k in D and 60<=len(D[k])<=180,(k,len(D.get(k,'')))
T=json.load(open('md21_ty.json'))
json.dump(T,open('md21_ty.json','w'),ensure_ascii=False,indent=0)
json.dump({str(k):v for k,v in IMG.items()},open('md21_img.json','w'),ensure_ascii=False,indent=0)
open('_tmd21.py','w').write('TITLE='+repr(TITLE)+'\nD='+repr(D)+'\n')
EXT={}
_X={}
EXT=_X
open('_dmd21a.py','w').write('SKIP='+repr(SKIP)+'\nDRAFT='+repr(DRAFTS)+'\nDELS=dict(SKIP)\nEXTDEL='+repr(EXT)+'\nSKIP.update(DRAFT)\n')
print(len(TITLE),len(D),sorted(IMG),[(k,TITLE[k]) for k in TT if k in TITLE])
