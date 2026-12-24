import re,json
B='/home/user/eisatopon-next/blog-tools/batches/md16/'
ids=open(B+'ids.txt').read().split()
D={};IMG={};TT={}
for f in ['md16_rep_AB.md','md16_rep_CD.md']:
    s=open(f).read()+'\n## END\n'
    d=re.search(r'^## DESC\n(.*?)(?=^## )',s,re.S|re.M).group(1)
    for k,t in re.findall(r'^- (\d+): (.+)$',d,re.M): D[int(k)]=t.strip()
    g=(re.search(r'^## IMG2TEX\n(.*?)(?=^## )',s,re.S|re.M) or re.search('(?!)|','')).group(1) if re.search(r'^## IMG2TEX\n',s,re.M) else ''
    for k,t in re.findall(r'^- (\d+): (.+)$',g,re.M): IMG[int(k)]=t.strip()
    for k,t in re.findall(r'^## TITLE (\d+): (.+)$',s,re.M): TT[int(k)]=t.strip()
SKIP={2: 'Νεκροί σύνδεσμοι: 13/31 δεν ανοίγουν, κατάλογος ιστοσελίδων Καγκουρό (έγκριση χρήστη «οκ»)', 4: 'Νεκροί σύνδεσμοι: 6/6 αρχεία cms.org.cy ανοίγουν την αρχική', 5: 'Νεκροί σύνδεσμοι: 7/9 (mediafire)', 6: 'Διπλότυπο της mo3#38 (Baltic Way)', 7: 'Διπλότυπο της mo3#31 (Estonian Math Competitions)· 16/33 νεκροί', 8: 'Χειρότερο διπλότυπο της 7803187988001510150 (15/55 αρχεία κλειδωμένα· το 2015 και το Ε΄ 2011 μεταφέρθηκαν εκεί· έγκριση χρήστη «οκ»)', 11: 'Νεκροί σύνδεσμοι: 5/5 (maths.cam.ac.uk)', 12: 'Νεκροί σύνδεσμοι: 6/6 (hms.gr)', 15: 'Νεκροί σύνδεσμοι: 9/9 (Drive)', 24: 'Νεκροί σύνδεσμοι: 12/16 (hms.gr)', 31: 'Νεκροί σύνδεσμοι: 6/8 (pe03.gr)', 41: 'Νεκροί σύνδεσμοι: 8/8 (kangaroo.math.ca)', 44: 'Νεκροί σύνδεσμοι: 11/11 (rice.edu)'}
DRAFTS={30:'Πίνακας με ονοματεπώνυμα 156 μαθητών Δημοτικού χωρίς πηγή',34:'Οι εκθέτες διαβάζονται με δύο τρόπους (m=8 και 3 ή m=11 και 40)· δεν βρέθηκε πηγή'}
TITLE={}
import re as _re
for _f in ('md16_rep_AB.md','md16_rep_CD.md'):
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
T=json.load(open('md16_ty.json'))
json.dump(T,open('md16_ty.json','w'),ensure_ascii=False,indent=0)
json.dump({str(k):v for k,v in IMG.items()},open('md16_img.json','w'),ensure_ascii=False,indent=0)
open('_tmd16.py','w').write('TITLE='+repr(TITLE)+'\nD='+repr(D)+'\n')
EXT={}
_X={}
EXT=_X
open('_dmd16a.py','w').write('SKIP='+repr(SKIP)+'\nDRAFT='+repr(DRAFTS)+'\nDELS=dict(SKIP)\nEXTDEL='+repr(EXT)+'\nSKIP.update(DRAFT)\n')
print(len(TITLE),len(D),sorted(IMG),[(k,TITLE[k]) for k in TT if k in TITLE])
