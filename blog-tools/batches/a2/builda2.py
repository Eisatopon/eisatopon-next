"""a2: πρόσφατες αναρτήσεις Άλγεβρας (9–10/2026). Ελάχιστη παρέμβαση: περιγραφή eis-meta, alt. Το περιεχόμενο και οι τίτλοι μένουν."""
import json,re,html,sys
sys.path.insert(0,'../..');import light
ids=open('ids.txt').read().split()
SKIP={17:'σπασμένο το κεντρικό gif (404) της «απόδειξης χωρίς λόγια» – Candido'}
D={2:'Μια χρήσιμη τεχνική για ανισότητες θετικών αριθμών με γινόμενο 1: αλλαγή μεταβλητών με λόγους θετικών αριθμών και ένα χαρακτηριστικό παράδειγμα.',
27:'Η κομψή ανισότητα του Popoviciu για τρία σημεία μιας κυρτής συνάρτησης: μια λιγότερο γνωστή αλλά ισχυρή συγγενής της ανισότητας Jensen.',
32:'Να βρείτε την ακριβή τιμή ενός γινομένου με ρίζες μεγάλου δείκτη, 4010 και 2005, χωρίς αριθμομηχανή. Ένα όμορφο πρόβλημα με ριζικά.'}
DEAD=[]
out={}
for k,p in enumerate(ids):
    if k in SKIP: continue
    j=json.load(open(p+'.json'));c=j['content']
    if k in D: desc=D[k]
    else:
        m=re.search(r'META DESCRIPTION:\s*(.*?)-->',c,re.S);desc=re.sub(r'\s+',' ',m.group(1)).strip()
    if len(desc)>180: desc=desc[:desc.rfind(' ',0,177)].rstrip(',;:')+'…'
    assert 60<=len(desc)<=180,(k,len(desc),desc)
    assert 'blog' not in desc.lower()
    for u in DEAD:
        c=re.sub(r'<a [^>]*href="'+re.escape(u)+r'[^"]*"[^>]*>(.*?)</a>',r'\1',c,flags=re.S)
    c=re.sub(r'<div class="eis-meta"[^>]*></div>','',c)
    au=light.audit(c)
    if au['weakalt']:
        imgs=re.findall(r'<img\b[^>]*>',c)
        fx={i:((re.search(r'alt="([^"]*)"',imgs[i]) or [0,''])[1].strip(' ▪-') or 'Εικόνα')+' – '+re.sub(r'^\W+','',j['title'])[:80] for i in au['weakalt']}
        c=light.set_alts(c,fx)
    c=c.rstrip()+'\n'+f'<div class="eis-meta" data-desc="{html.escape(desc,quote=True)}" style="display:none"></div>'
    assert not light.audit(c)['weakalt'],k
    out[p]={'content':c}
json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
