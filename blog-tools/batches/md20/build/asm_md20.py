import re,json
B='/home/user/eisatopon-next/blog-tools/batches/md20/'
ids=open(B+'ids.txt').read().split()
D={};IMG={};TT={}
for f in ['md20_rep_AB.md','md20_rep_CD.md']:
    s=open(f).read()+'\n## END\n'
    d=re.search(r'^## DESC\n(.*?)(?=^## )',s,re.S|re.M).group(1)
    for k,t in re.findall(r'^- (\d+): (.+)$',d,re.M): D[int(k)]=t.strip()
    g=(re.search(r'^## IMG2TEX\n(.*?)(?=^## )',s,re.S|re.M) or re.search('(?!)|','')).group(1) if re.search(r'^## IMG2TEX\n',s,re.M) else ''
    for k,t in re.findall(r'^- (\d+): (.+)$',g,re.M): IMG[int(k)]=t.strip()
    for k,t in re.findall(r'^## TITLE (\d+): (.+)$',s,re.M): TT[int(k)]=t.strip()
SKIP={5: 'Νεκροί σύνδεσμοι: 5/5 (hms.gr)', 6: 'Νεκροί σύνδεσμοι: 211/211 (amc.maa.org → γενική σελίδα maa.org)', 12: 'Νεκροί σύνδεσμοι: 214/219 (goo.gl → dl.dropbox.com 404)', 14: 'Διπλότυπο της 3776901277789042430 (a53)', 15: 'Νεκροί σύνδεσμοι: 15/15 (mathchan.gr)', 17: 'Νεκροί σύνδεσμοι: 34/34 (purplecomet.org ανοίγει την αρχική)', 22: 'Νεκροί σύνδεσμοι: 8/8 (kangaroo.edu.pk)', 27: 'Νεκροί σύνδεσμοι: 2/2 (cms.org.cy)', 32: 'Νεκρός μοναδικός σύνδεσμος: φόρμα αίτησης 2012 (hms.gr)', 39: 'Διπλότυπο της 3272642696839007000 (a61)', 41: 'Διπλότυπο της 5005803143299492816 (g111)', 45: 'Διπλότυπο της 1511728655245446994 (a40)'}
DRAFTS={13: 'Ονόματα μαθητών χωρίς πηγή· η επικεφαλίδα γράφει Ημαθία, το κείμενο Καβάλα', 29: 'Μόνο εικόνες στα αγγλικά· η δεύτερη έχει λάθος συνθήκη ισότητας (λάθος και στο πρωτότυπο Pi in the Sky 2)'}
TITLE={}
IMG_DROP=(39,)
import re as _re
for _f in ('md20_rep_AB.md','md20_rep_CD.md'):
    _s=open(_f).read()+'\n## END\n'
    for _m in _re.finditer(r'^## IMG (\d+)[^\n]*\n(.*?)(?=^## )',_s,_re.S|_re.M):
        _b=_re.search(r'```[^\n]*\n(.*?)\n```',_m.group(2),_re.S)
        if _b: IMG[int(_m.group(1))]=_re.sub(r'\s*\n\s*',' ',_b.group(1).strip())

TT[18]='🏅 Τελική κατάταξη για τη Βαλκανική Μαθηματική Ολυμπιάδα και τη Βαλκανική Νέων 2012'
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
T=json.load(open('md20_ty.json'))
json.dump(T,open('md20_ty.json','w'),ensure_ascii=False,indent=0)
json.dump({str(k):v for k,v in IMG.items()},open('md20_img.json','w'),ensure_ascii=False,indent=0)
open('_tmd20.py','w').write('TITLE='+repr(TITLE)+'\nD='+repr(D)+'\n')
EXT={}
_X={}
EXT=_X
open('_dmd20a.py','w').write('SKIP='+repr(SKIP)+'\nDRAFT='+repr(DRAFTS)+'\nDELS=dict(SKIP)\nEXTDEL='+repr(EXT)+'\nSKIP.update(DRAFT)\n')
print(len(TITLE),len(D),sorted(IMG),[(k,TITLE[k]) for k in TT if k in TITLE])
