import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import block
from aifix import fix
ids=open('b330/ids.txt').read().split()
SRC={k:re.findall(r'<img[^>]*src="([^"]+)"',json.load(open(f'b330/{pid}.json'))['content']) for k,pid in enumerate(ids)}
P=lambda t:f'<p style="margin:0 0 10px;text-align:left;">{t}</p>'
Q=lambda t:P(f'<b>{t}</b>')
EQ=lambda t:f'<div class="eis-eq-center" style="margin:6px 0;">$${t}$$</div>'
def IMG(n,w,alt,j=0):
    return f'<div style="text-align:center;margin:8px 0 10px;"><img src="{SRC[n][j]}" alt="{alt}" style="width:{w}px;max-width:100%;height:auto;border-radius:8px;" border="0"/></div>'
S={}
S={}
PROOF=set()
PROOF=set()
S[7]=('Οι δώδεκα μέρες των Χριστουγέννων: Πόσα δώρα προσφέρονται συνολικά;','Γρίφοι',
 'Στο τραγούδι «The Twelve Days of Christmas» την n-οστή μέρα δίνονται 1 + 2 + … + n δώρα. Πόσα δώρα δίνονται συνολικά και στις 12 μέρες;',
 P('Στο αγγλικό χριστουγεννιάτικο τραγούδι «The Twelve Days of Christmas» την πρώτη μέρα δίνεται ένα δώρο. Τη δεύτερη επαναλαμβάνεται το πρώτο και προστίθενται δύο ακόμη, την τρίτη προστίθενται άλλα τρία, και ούτω καθεξής. Έτσι την $n$-οστή μέρα δίνονται $1+2+\\cdots+n$ δώρα: $1, 3, 6, 10, \\ldots$')+IMG(7,420,'Χριστουγεννιάτικο δέντρο με τα δώρα των δώδεκα ημερών')+
 Q('Πόσα δώρα δίνονται συνολικά και στις $12$ μέρες;'),
 '','Αθροίστε τους τριγωνικούς αριθμούς $T_1+T_2+\\cdots+T_{12}$. Το άθροισμα των $n$ πρώτων τριγωνικών είναι ο τετραεδρικός αριθμός $\\frac{n(n+1)(n+2)}{6}$.',
 dict(answer_html='$\\frac{12\\cdot13\\cdot14}{6}=364$ δώρα: μόλις ένα λιγότερο από τις μέρες ενός έτους.',kind='γρίφο'))
S={k:v for k,v in S.items() if v}
out={}
for n,(title,cat,desc,h,txt,hint,kw) in S.items():
    kind=kw.pop('kind','γρίφο')
    assert len(desc)<=180,(n,len(desc))
    assert 'blog' not in re.sub(r'src="[^"]*"','',title+desc+h).lower()
    _lab=json.load(open(f'b330/{ids[n]}.json')).get('labels',[])
    if cat not in _lab: cat=([l for l in _lab if l!='Γρίφοι'] or ['Γρίφοι'])[0]
    body=block(cat,h,txt or 'x',hint,kind=kind,**kw)
    content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+body+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'+('<!--proof-only-->' if n in PROOF else '')
    content,ch=fix(content); assert ch,n
    out[ids[n]]=dict(title=title,content=content)
json.dump(out,open('b330/new-content.json','w'),ensure_ascii=False)
print(len(out),[k for k in range(len(ids)) if k not in S])
