import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import block
from aifix import fix
ids=open('br2/ids.txt').read().split()
SRC={k:re.findall(r'<img[^>]*src="([^"]+)"',json.load(open(f'br2/{pid}.json'))['content']) for k,pid in enumerate(ids)}
P=lambda t:f'<p style="margin:0 0 10px;text-align:left;">{t}</p>'
Q=lambda t:P(f'<b>{t}</b>')
EQ=lambda t:f'<div class="eis-eq-center" style="margin:6px 0;">$${t}$$</div>'
def IMG(n,w,alt,j=0):
    return f'<div style="text-align:center;margin:8px 0 10px;"><img src="{SRC[n][j]}" alt="{alt}" style="width:{w}px;max-width:100%;height:auto;border-radius:8px;" border="0"/></div>'
S={}
S={}
PROOF=set()
PROOF=set()
OPT=lambda a,b,c,d:P(f'<b>Α.</b> {a} &nbsp;&nbsp; <b>Β.</b> {b} &nbsp;&nbsp; <b>Γ.</b> {c} &nbsp;&nbsp; <b>Δ.</b> {d}')
S[0]=('Εκατομμυριούχος #1: Ο Αϊνστάιν σκέφτεται… Πόσο κάνει 2³ + 3² × 2;','Γρίφοι',
 'Στο φανταστικό μας τηλεπαιχνίδι ο Άλμπερτ Αϊνστάιν πρέπει να υπολογίσει την παράσταση 2³ + 3² × 2. Ποια από τις τέσσερις απαντήσεις είναι η σωστή;',
 P('Στο φανταστικό μας τηλεπαιχνίδι «Μαθηματικός Εκατομμυριούχος», ο Άλμπερτ Αϊνστάιν κάθεται στη θέση του παίκτη και σκέφτεται. Μία ερώτηση, τέσσερις επιλογές, μία σωστή απάντηση.')+IMG(0,420,'Ο Αϊνστάιν στο τηλεπαιχνίδι με την ερώτηση 2³ + 3² × 2')+
 Q('Πόσο κάνει $2^3+3^2\\times2$;')+OPT('$34$','$26$','$50$','$100$'),
 '','Πρώτα οι δυνάμεις, μετά ο πολλαπλασιασμός, στο τέλος η πρόσθεση.',
 dict(answer_html='Β ($26$): $8+9\\times2=8+18=26$. Η παγίδα είναι το Α ($34$), αν προσθέσεις πρώτα: $(8+9)\\times2$.',kind='γρίφο'))
S[1]=('Εκατομμυριούχος #2: Ο Τσάπλιν σκέφτεται… Πόσο κάνει (3⁰ + 3⁰ + 3⁰)³ / 3;','Γρίφοι',
 'Ο Τσάρλι Τσάπλιν είναι αυτή τη φορά στη θέση του παίκτη και πρέπει να υπολογίσει την παράσταση (3⁰ + 3⁰ + 3⁰)³ / 3. Ποια από τις τέσσερις απαντήσεις είναι η σωστή;',
 P('Στο φανταστικό μας τηλεπαιχνίδι «Μαθηματικός Εκατομμυριούχος», αυτή τη φορά ο Τσάρλι Τσάπλιν είναι στη θέση του παίκτη. Μία ερώτηση, τέσσερις επιλογές.')+IMG(1,420,'Ο Τσάπλιν στο τηλεπαιχνίδι με την ερώτηση')+
 Q('Πόσο κάνει $\\dfrac{(3^0+3^0+3^0)^3}{3}$;')+OPT('$1$','$3$','$9$','$27$'),
 '','Πόσο κάνει ένας μη μηδενικός αριθμός υψωμένος στη δύναμη $0$;',
 dict(answer_html='Γ ($9$): $3^0=1$, άρα $\\frac{(1+1+1)^3}{3}=\\frac{27}{3}=9$. Η παγίδα είναι το Δ ($27$), αν ξεχάσεις τη διαίρεση.',kind='γρίφο'))
S={k:v for k,v in S.items() if v}
out={}
for n,(title,cat,desc,h,txt,hint,kw) in S.items():
    kind=kw.pop('kind','γρίφο')
    assert len(desc)<=180,(n,len(desc))
    assert 'blog' not in re.sub(r'src="[^"]*"','',title+desc+h).lower()
    _lab=json.load(open(f'br2/{ids[n]}.json')).get('labels',[])
    if cat not in _lab: cat=([l for l in _lab if l!='Γρίφοι'] or ['Γρίφοι'])[0]
    body=block(cat,h,txt or 'x',hint,kind=kind,**kw)
    content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+body+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'+('<!--proof-only-->' if n in PROOF else '')
    content,ch=fix(content); assert ch,n
    out[ids[n]]=dict(title=title,content=content)
json.dump(out,open('br2/new-content.json','w'),ensure_ascii=False)
print(len(out),[k for k in range(len(ids)) if k not in S])
