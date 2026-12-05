import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import block
from aifix import fix
ids=open('br1/ids.txt').read().split()
SRC={k:re.findall(r'<img[^>]*src="([^"]+)"',json.load(open(f'br1/{pid}.json'))['content']) for k,pid in enumerate(ids)}
P=lambda t:f'<p style="margin:0 0 10px;text-align:left;">{t}</p>'
Q=lambda t:P(f'<b>{t}</b>')
EQ=lambda t:f'<div class="eis-eq-center" style="margin:6px 0;">$${t}$$</div>'
def IMG(n,w,alt,j=0):
    return f'<div style="text-align:center;margin:8px 0 10px;"><img src="{SRC[n][j]}" alt="{alt}" style="width:{w}px;max-width:100%;height:auto;border-radius:8px;" border="0"/></div>'
S={}
S={}
PROOF=set()
PROOF=set()
S[0]=('Το ατελείωτο μοτίβο των τριγώνων: Πόσο είναι το σκιασμένο εμβαδόν;','Γρίφοι',
 'Ένα ισόπλευρο τρίγωνο εμβαδού 1 χωρίζεται σε τέσσερα ίσα τρίγωνα και ένα σκιάζεται. Το ίδιο επαναλαμβάνεται στο επόμενο τρίγωνο επ’ άπειρον. Πόσο είναι το σκιασμένο εμβαδόν;',
 P('Ένα ισόπλευρο τρίγωνο έχει εμβαδόν $1$. Το χωρίζουμε σε τέσσερα ίσα ισόπλευρα τρίγωνα και σκιάζουμε το ένα. Στη συνέχεια κάνουμε το ίδιο σε ένα από τα μη σκιασμένα μικρότερα τρίγωνα, όπως στο σχήμα, και συνεχίζουμε επ’ άπειρον.')+IMG(0,380,'Ισόπλευρο τρίγωνο με όλο και μικρότερα σκιασμένα τρίγωνα')+
 Q('Πόσο είναι το συνολικό εμβαδόν όλων των σκιασμένων τριγώνων;'),
 '','Σε κάθε βήμα, από τα τέσσερα τρίγωνα ένα σκιάζεται, ένα συνεχίζει, και δύο μένουν λευκά. Μπορείτε να το λύσετε και χωρίς σειρά: συγκρίνετε το σκιασμένο με το λευκό εμβαδόν.',
 dict(answer_html='$\\frac13$: $\\frac14+\\frac1{16}+\\cdots=\\frac13$. Ή χωρίς σειρά: σε κάθε βήμα για κάθε σκιασμένο τρίγωνο μένουν δύο ίσα λευκά, άρα σκιασμένο είναι το $\\frac13$.',kind='γρίφο'))
S[1]=('Κύλινδρος, σφαίρα και κώνος: Πόσο κάνουν και τα τρία μαζί;','Γρίφοι',
 'Κύλινδρος + σφαίρα + 2 κώνοι = 22, 2 σφαίρες + κώνος + κύλινδρος = 20, κώνος + σφαίρα + 2 κύλινδροι = 18. Πόσο κάνουν ένας κύλινδρος, μία σφαίρα και ένας κώνος μαζί;',
 P('Κάθε στερεό αντιστοιχεί σε έναν σταθερό αριθμό. Ισχύουν:')+
 P('• κύλινδρος + σφαίρα + κώνος + κώνος $=22$<br/>• σφαίρα + κώνος + σφαίρα + κύλινδρος $=20$<br/>• κώνος + σφαίρα + κύλινδρος + κύλινδρος $=18$')+IMG(1,420,'Οι τρεις ισότητες με κυλίνδρους, σφαίρες και κώνους')+
 Q('Πόσο κάνει κύλινδρος + σφαίρα + κώνος;'),
 '','Δεν χρειάζεται να βρείτε κάθε στερεό χωριστά. Τι παίρνετε αν προσθέσετε και τις τρεις ισότητες;',
 dict(answers=['15'],kind='γρίφο'))
S={k:v for k,v in S.items() if v}
out={}
for n,(title,cat,desc,h,txt,hint,kw) in S.items():
    kind=kw.pop('kind','γρίφο')
    assert len(desc)<=180,(n,len(desc))
    assert 'blog' not in re.sub(r'src="[^"]*"','',title+desc+h).lower()
    _lab=json.load(open(f'br1/{ids[n]}.json')).get('labels',[])
    if cat not in _lab: cat=([l for l in _lab if l!='Γρίφοι'] or ['Γρίφοι'])[0]
    body=block(cat,h,txt or 'x',hint,kind=kind,**kw)
    content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+body+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'+('<!--proof-only-->' if n in PROOF else '')
    content,ch=fix(content); assert ch,n
    out[ids[n]]=dict(title=title,content=content)
json.dump(out,open('br1/new-content.json','w'),ensure_ascii=False)
print(len(out),[k for k in range(len(ids)) if k not in S])
