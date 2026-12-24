import re,json
B='/home/user/eisatopon-next/blog-tools/batches/md15/'
ids=open(B+'ids.txt').read().split()
D={};IMG={};TT={}
for f in ['md15_rep_AB.md','md15_rep_CD.md']:
    s=open(f).read()+'\n## END\n'
    d=re.search(r'^## DESC\n(.*?)(?=^## )',s,re.S|re.M).group(1)
    for k,t in re.findall(r'^- (\d+): (.+)$',d,re.M): D[int(k)]=t.strip()
    g=(re.search(r'^## IMG2TEX\n(.*?)(?=^## )',s,re.S|re.M) or re.search('(?!)|','')).group(1) if re.search(r'^## IMG2TEX\n',s,re.M) else ''
    for k,t in re.findall(r'^- (\d+): (.+)$',g,re.M): IMG[int(k)]=t.strip()
    for k,t in re.findall(r'^## TITLE (\d+): (.+)$',s,re.M): TT[int(k)]=t.strip()
SKIP={6: 'Νεκρό περιεχόμενο: 5/5 σύνδεσμοι επιτυχόντων Θαλή 2016–17 δίνουν 404', 9: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 10: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 11: 'Νεκρό περιεχόμενο: 20/20 σύνδεσμοι του OMO δίνουν 404', 12: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 13: 'Νεκρό περιεχόμενο: 24/24 αρχεία του cms.org.cy δίνουν 403 (η αρχική λειτουργεί)', 14: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 22: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 23: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 24: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 26: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 27: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 28: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 29: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 32: 'Νεκρό περιεχόμενο: 6/6 σύνδεσμοι του pe03.gr δίνουν 404', 49: 'Νεκρό περιεχόμενο: 102 σύνδεσμοι του colorado.edu δίνουν 404'}
DRAFTS={30:'Αντιφατική ημερομηνία («Πέμπτη 8 Νοεμβρίου 2016» ήταν Τρίτη)· δεν βρέθηκε πηγή για το σωστό',7:'Λίστα ονομάτων ανηλίκων (Πέλλα, Θαλής 2016–17) χωρίς πηγή· δεν επαληθεύεται',35:'Λίστα ονομάτων ανηλίκων χωρίς πηγή, με κομμένη τελευταία γραμμή· δεν επαληθεύεται'}
TITLE={}
import re as _re
for _f in ('md15_rep_AB.md','md15_rep_CD.md'):
    _s=open(_f).read()+'\n## END\n'
    for _m in _re.finditer(r'^## IMG (\d+)[^\n]*\n(.*?)(?=^## )',_s,_re.S|_re.M):
        _b=_re.search(r'```[^\n]*\n(.*?)\n```',_m.group(2),_re.S)
        if _b: IMG[int(_m.group(1))]=_re.sub(r'\s*\n\s*',' ',_b.group(1).strip())
for _k in list(IMG): IMG.pop(_k,None)
TT[17]='ΕΜΕ Μαγνησίας: 6ος Μαθηματικός διαγωνισμός «ΘΑΛΗΣ για την Α΄ ΓΥΜΝΑΣΙΟΥ» 2016 - ΤΑ ΘΕΜΑΤΑ'
TT[19]='ΕΜΕ Ηρακλείου: 5ος Μαθηματικός διαγωνισμός «Ο ΕΠΙΜΕΝΙΔΗΣ» 2016 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ'
D[43]='Άσκηση άλγεβρας: παραγοντοποίηση της παράστασης (x+y)⁷ − (x⁷+y⁷), με δύο μεταβλητές.'
for k,p in enumerate(ids):
    if k in SKIP or k in DRAFTS: continue
    t=json.load(open(B+p+'.json'))['title'].strip()
    m=None and re.match(r'XXNOMATCH Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών \(κάτω των 15,5 ετών\) - (\d+ο ΤΕΣΤ)$',t)
    if m: t='Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - '+m.group(1)
    t=TT.get(k,t); t=re.sub(r'\s+',' ',t)
    assert len(t)<=100 and not re.match(r'^\W*[a-zA-Z]\b',t),(k,t)
    TITLE[k]=t
    assert k in D and 60<=len(D[k])<=180,(k,len(D.get(k,'')))
T=json.load(open('md15_ty.json'))
json.dump(T,open('md15_ty.json','w'),ensure_ascii=False,indent=0)
json.dump({str(k):v for k,v in IMG.items()},open('md15_img.json','w'),ensure_ascii=False,indent=0)
open('_tmd15.py','w').write('TITLE='+repr(TITLE)+'\nD='+repr(D)+'\n')
EXT={}
_X={'6327318017368532505': 'a49 Χειρότερο διπλότυπο της md15#0 (AMC 12 2000 #12· από την a49 έχει χαθεί η παράσταση)', '2328409692264866481': 'ta11 Διπλότυπο της md15#45 (AMC 10A 2009 #5· η md15#45 είναι στα ελληνικά)'}
EXT=_X
open('_dmd15a.py','w').write('SKIP='+repr(SKIP)+'\nDRAFT='+repr(DRAFTS)+'\nDELS=dict(SKIP)\nEXTDEL='+repr(EXT)+'\nSKIP.update(DRAFT)\n')
print(len(TITLE),len(D),sorted(IMG),[(k,TITLE[k]) for k in TT if k in TITLE])
