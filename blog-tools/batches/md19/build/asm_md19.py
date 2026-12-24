import re,json
B='/home/user/eisatopon-next/blog-tools/batches/md19/'
ids=open(B+'ids.txt').read().split()
D={};IMG={};TT={}
for f in ['md19_rep_AB.md','md19_rep_CD.md']:
    s=open(f).read()+'\n## END\n'
    d=re.search(r'^## DESC\n(.*?)(?=^## )',s,re.S|re.M).group(1)
    for k,t in re.findall(r'^- (\d+): (.+)$',d,re.M): D[int(k)]=t.strip()
    g=(re.search(r'^## IMG2TEX\n(.*?)(?=^## )',s,re.S|re.M) or re.search('(?!)|','')).group(1) if re.search(r'^## IMG2TEX\n',s,re.M) else ''
    for k,t in re.findall(r'^- (\d+): (.+)$',g,re.M): IMG[int(k)]=t.strip()
    for k,t in re.findall(r'^## TITLE (\d+): (.+)$',s,re.M): TT[int(k)]=t.strip()
SKIP={1: 'Νεκροί σύνδεσμοι: 2/2 (hms.gr)', 2: 'Διπλότυπο της 2477980981487697003 (md18#0), με λάθος έτη στον τίτλο', 23: 'Διπλότυπο της 3457340392842054654 (a54#44)', 31: 'Διπλότυπο της 457880224151489685 (md17#3)', 32: 'Νεκροί σύνδεσμοι: 2/2 (operedidixe.gr)', 47: 'Νεκροί σύνδεσμοι: 8/8 (math.tamu.edu)'}
DRAFTS={0: 'Λίστα ονομάτων μαθητών Πέλλας χωρίς πηγή', 37: 'Κομμένη εκφώνηση: το ερώτημα i) λέει μόνο «το λόγο»· δεν βρέθηκαν τα θέματα του 2000'}
TITLE={}
import re as _re
for _f in ('md19_rep_AB.md','md19_rep_CD.md'):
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
T=json.load(open('md19_ty.json'))
json.dump(T,open('md19_ty.json','w'),ensure_ascii=False,indent=0)
json.dump({str(k):v for k,v in IMG.items()},open('md19_img.json','w'),ensure_ascii=False,indent=0)
open('_tmd19.py','w').write('TITLE='+repr(TITLE)+'\nD='+repr(D)+'\n')
EXT={}
_X={}
EXT=_X
open('_dmd19a.py','w').write('SKIP='+repr(SKIP)+'\nDRAFT='+repr(DRAFTS)+'\nDELS=dict(SKIP)\nEXTDEL='+repr(EXT)+'\nSKIP.update(DRAFT)\n')
print(len(TITLE),len(D),sorted(IMG),[(k,TITLE[k]) for k in TT if k in TITLE])
