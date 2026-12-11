"""Εικόνα χρήστη (μία από τις 8) στην κορυφή ζωντανών αναρτήσεων c-δεσμών χωρίς καμία εικόνα (αίτημα χρήστη 11 Δεκ)."""
import sys,json,re,io,base64,os
sys.path.insert(0,'../..');import bl
from PIL import Image
SRC='/tmp/claude-0/-home-user-eisatopon-next/d5289e13-2de4-535b-9313-c251351c8b42/images/'
IM=[('4.jpg','Πράσινος πίνακας γεμάτος μαθηματικούς τύπους και σχήματα'),
    ('7.jpg','Καθηγήτρια μπροστά σε πράσινο πίνακα με μαθηματικούς τύπους'),
    ('8.webp','Καθηγητής γράφει τύπους με αθροίσματα σε μαυροπίνακα'),
    ('9.jpg','Χέρι γράφει με κιμωλία ολοκλήρωμα και τριγωνομετρικές συναρτήσεις στον πίνακα'),
    ('10.jpg','Ολοκλήρωμα γραμμένο με κιμωλία σε μαυροπίνακα'),
    ('11.jpg','Εμβαδά χωρίων και ολοκληρώματα σχεδιασμένα σε μαυροπίνακα'),
    ('12.jpg','Μολύβι πάνω σε σελίδα με υπολογισμούς αθροισμάτων'),
    ('13.jpg','Διαφορικός και ολοκληρωτικός λογισμός: γραφικές παραστάσεις ολοκληρώματος και παραγώγου')]
def blk(i):
    f,alt=IM[i%8];im=Image.open(SRC+f).convert('RGB')
    if im.width>900: im=im.resize((900,round(im.height*900/im.width)))
    b=io.BytesIO();im.save(b,'JPEG',quality=78,optimize=True)
    d=base64.b64encode(b.getvalue()).decode()
    return (f'<div style="text-align:center;margin:0 0 10px;"><img src="data:image/jpeg;base64,{d}" alt="{alt}" '
            f'style="display:block;margin:0 auto;width:600px;max-width:100%;height:auto;" width="{im.width}" height="{im.height}"/></div>\n'),f
cand=json.load(open('/tmp/claude-0/s/031302909318/scratchpad/noimg.json'))
bk=json.load(open('backup.json')) if os.path.exists('backup.json') else {}
log=json.load(open('log.json')) if os.path.exists('log.json') else {}
n=len(log)
for d,pid,_ in cand:
    if pid in log: continue
    try: j=bl.get(pid)
    except RuntimeError as e:
        if '404' in str(e): log[pid]={'batch':d,'skip':'deleted'};continue
        raise
    c=j['content']
    if j.get('status')!='LIVE' or '<img' in c: log[pid]={'batch':d,'skip':j.get('status') if j.get('status')!='LIVE' else 'has img'};continue
    m=re.match(r'\s*<article[^>]*>\n?',c)
    if not m: log[pid]={'batch':d,'skip':'no article'};continue
    bk[pid]={'title':j['title'],'content':c};json.dump(bk,open('backup.json','w'),ensure_ascii=False)
    b,f=blk(n);n+=1
    r=bl.patch(pid,{'content':c[:m.end()]+b+c[m.end():]})
    log[pid]={'batch':d,'img':f,'title':r['title'],'url':r['url']}
    json.dump(log,open('log.json','w'),ensure_ascii=False,indent=1)
print(sum(1 for v in log.values() if 'img' in v),'added;',{k:v for k,v in log.items() if 'skip' in v})
