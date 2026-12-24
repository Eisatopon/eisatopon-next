import re,json
B='/home/user/eisatopon-next/blog-tools/batches/md18/'
ids=open(B+'ids.txt').read().split()
D={};IMG={};TT={}
for f in ['md18_rep_AB.md','md18_rep_CD.md']:
    s=open(f).read()+'\n## END\n'
    d=re.search(r'^## DESC\n(.*?)(?=^## )',s,re.S|re.M).group(1)
    for k,t in re.findall(r'^- (\d+): (.+)$',d,re.M): D[int(k)]=t.strip()
    g=(re.search(r'^## IMG2TEX\n(.*?)(?=^## )',s,re.S|re.M) or re.search('(?!)|','')).group(1) if re.search(r'^## IMG2TEX\n',s,re.M) else ''
    for k,t in re.findall(r'^- (\d+): (.+)$',g,re.M): IMG[int(k)]=t.strip()
    for k,t in re.findall(r'^## TITLE (\d+): (.+)$',s,re.M): TT[int(k)]=t.strip()
SKIP={2: 'Νεκροί σύνδεσμοι: 3/3 αρχεία hms.gr (προκριματικοί 2013)', 16: 'Νεκρός μοναδικός σύνδεσμος (hms-volos.gr), χωρίς άλλο περιεχόμενο', 19: 'Νεκροί σύνδεσμοι: 7/7 αρχεία 1lyk-dramas.dra.sch.gr', 23: 'Διπλότυπο της 2401805525856231164 (md5)', 24: 'Διπλότυπο της 7167496177052114859 (sy8)', 38: 'Νεκροί σύνδεσμοι: 6/6 (cms.org.cy)'}
DRAFTS={18: 'Λάθος εκφώνηση: τα Α και Β είναι το ίδιο σημείο και δεν λέει τι ελαχιστοποιείται· δεν βρέθηκε πηγή', 26: 'Ληγμένη ανακοίνωση 2013, 2/2 νεκροί σύνδεσμοι· έχει κανονικό κείμενο, αποφασίζει ο χρήστης', 39: 'Νεκρός μοναδικός σύνδεσμος (cms.org.cy)· πιθανό αντίγραφο στο web.archive.org που δεν ελέγχθηκε'}
TITLE={}
import re as _re
for _f in ('md18_rep_AB.md','md18_rep_CD.md'):
    _s=open(_f).read()+'\n## END\n'
    for _m in _re.finditer(r'^## IMG (\d+)[^\n]*\n(.*?)(?=^## )',_s,_re.S|_re.M):
        _b=_re.search(r'```[^\n]*\n(.*?)\n```',_m.group(2),_re.S)
        if _b: IMG[int(_m.group(1))]=_re.sub(r'\s*\n\s*',' ',_b.group(1).strip())

for k,p in enumerate(ids):
    if k in SKIP or k in DRAFTS: continue
    t=json.load(open(B+p+'.json'))['title'].strip()
    m=None and re.match(r'XXNOMATCH Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών \(κάτω των 15,5 ετών\) - (\d+ο ΤΕΣΤ)$',t)
    if m: t='Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - '+m.group(1)
    t=TT.get(k,t); t=re.sub(r'\s+',' ',t)
    assert len(t)<=100 and not re.match(r'^\W*[a-zA-Z]\b',t),(k,t)
    TITLE[k]=t
    assert k in D and 60<=len(D[k])<=180,(k,len(D.get(k,'')))
T=json.load(open('md18_ty.json'))
json.dump(T,open('md18_ty.json','w'),ensure_ascii=False,indent=0)
json.dump({str(k):v for k,v in IMG.items()},open('md18_img.json','w'),ensure_ascii=False,indent=0)
open('_tmd18.py','w').write('TITLE='+repr(TITLE)+'\nD='+repr(D)+'\n')
EXT={}
_X={'6836829383413567667':'Διπλότυπο της 4774926593940482341 (md18#33, πλήρης με 4 θέματα· αυτή έχει 2)'}
EXT=_X
open('_dmd18a.py','w').write('SKIP='+repr(SKIP)+'\nDRAFT='+repr(DRAFTS)+'\nDELS=dict(SKIP)\nEXTDEL='+repr(EXT)+'\nSKIP.update(DRAFT)\n')
print(len(TITLE),len(D),sorted(IMG),[(k,TITLE[k]) for k in TT if k in TITLE])
