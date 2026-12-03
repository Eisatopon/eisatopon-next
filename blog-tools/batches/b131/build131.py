import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import block
ids=open('b131/ids.txt').read().split()
SRC={}
for k,pid in enumerate(ids):
    c=json.load(open(f'b131/{pid}.json'))['content']
    SRC[k+1]=re.findall(r'<img[^>]*src="([^"]+)"',c)
P=lambda t:f'<p style="margin:0 0 10px;text-align:left;">{t}</p>'
Q=lambda t:P(f'<b>{t}</b>')
EQ=lambda t:f'<div class="eis-eq-center" style="margin:6px 0;">$${t}$$</div>'
def IMG(n,w,alt,j=0):
    return f'<div style="text-align:center;margin:8px 0 10px;"><img src="{SRC[n][j]}" alt="{alt}" style="width:{w}px;max-width:100%;height:auto;border-radius:8px;" border="0"/></div>'
FIG='\n\nΣχήμα: {}\n(Αν δεν βλέπεις το σχήμα, ζήτησέ μου να το ανεβάσω.)'
S={}
# n: (title, cat, desc, html, txt, hint, kw)
N0=0
SRC={k+N0-1:v for k,v in SRC.items()}
def IMG(n,w,alt,j=0):
    return f'<div style="text-align:center;margin:8px 0 10px;"><img src="{SRC[n][j]}" alt="{alt}" style="width:{w}px;max-width:100%;height:auto;border-radius:8px;" border="0"/></div>'
S={}
PRE=lambda t:f'<div style="text-align:center;margin:8px 0 12px;"><pre style="display:inline-block;text-align:right;font-family:Consolas,monospace;font-size:18px;line-height:1.5;background:#f5f7f8;border-radius:8px;padding:10px 18px;margin:0;">{t}</pre></div>'
def LIST(d):
    return P('<br>'.join(f'${e}={t}$' for t,e in d))
def ADD(rows,res):
    w=max(len(r) for r in rows+[res])+2
    return PRE('\n'.join((('+ ' if i==len(rows)-1 else '  ')+r.rjust(w-2)) for i,r in enumerate(rows))+'\n'+'─'*(w+1)+'\n  '+res.rjust(w-2))
INTRO=P('Κάθε γράμμα αντιστοιχεί σε ένα ψηφίο: διαφορετικά γράμματα σε διαφορετικά ψηφία, και κανένας αριθμός δεν αρχίζει από $0$.')
def GT(rows,rs,cs):
    f=lambda v:'.' if v is None else str(v)
    lines=[' '.join(f(v).rjust(2) for v in r)+'  │ '+str(s).rjust(2) for r,s in zip(rows,rs)]
    return PRE('\n'.join(lines)+'\n'+'─'*16+'\n'+' '.join(str(c).rjust(2) for c in cs))
_=None
def SUMS(k,n,A,B,solA,solB):
    def txt(g):
        rows,rs,cs,anti,main=g
        return GT(rows,rs,cs)+P(f'Διαγώνιοι: από πάνω αριστερά προς κάτω δεξιά άθροισμα ${main}$, από πάνω δεξιά προς κάτω αριστερά ${anti}$.')
    S[k]=(f'Αθροίσματα {n}: Συμπλήρωσε δύο πλέγματα 4×4 με ψηφία','Γρίφοι',
     'Συμπλήρωσε με ψηφία 0–9 τα κενά δύο πλεγμάτων 4×4, ώστε γραμμές, στήλες και διαγώνιοι να έχουν τα δοσμένα αθροίσματα.',
     P('Συμπλήρωσε τα κενά (τελείες) με ψηφία από $0$ έως $9$, ώστε κάθε γραμμή να έχει το άθροισμα που γράφεται δεξιά, κάθε στήλη το άθροισμα από κάτω, και οι δύο διαγώνιοι τα αθροίσματα που δίνονται.')+P('<b>Πλέγμα 1</b>')+txt(A)+P('<b>Πλέγμα 2</b>')+txt(B),
     'Ξεκίνα από γραμμές ή στήλες με ένα μόνο κενό.','Όταν συμπληρώσεις ένα κενό, ξαναέλεγξε τις γραμμές/στήλες/διαγώνιους που το περιέχουν.',
     dict(answer_html='<b>Πλέγμα 1</b>'+PRE('\n'.join(' '.join(map(str,r)) for r in solA))+'<b>Πλέγμα 2</b>'+PRE('\n'.join(' '.join(map(str,r)) for r in solB))+P('Και τα δύο πλέγματα έχουν μοναδική λύση με ψηφία $0$–$9$ (επιβεβαιώθηκε με πρόγραμμα).'),kind='πρόβλημα'))
def CRC(k,title,rows,res,ans,hint2):
    S[k]=(title+': '+' + '.join(rows)+f' = {res}','Γρίφοι',
     f'Κρυπτάριθμος με χρώματα: {" + ".join(rows)} = {res}. Κάθε γράμμα είναι διαφορετικό ψηφίο. Βρες το άθροισμα.',
     INTRO+ADD(rows,res)+Q(f'Ποιος είναι ο αριθμός {res};'),
     'Ξεκίνα από το πρώτο ψηφίο του αθροίσματος.',hint2,dict(answers=[ans],kind='πρόβλημα'))
CRC(0,'9 – Προσθέτω χρώματα',['GRAY','ORANGE','YELLOW'],'MAROON','598227','Δύο εξαψήφιοι και ένας τετραψήφιος δίνουν εξαψήφιο: M $\\ge$ O$+$Y.')
CRC(4,'10 – Προσθέτω χρώματα',['CYAN','GREEN','YELLOW'],'ORANGE','901654','Το ORANGE είναι εξαψήφιο, άρα O $=$ Y ή Y$+1$.')
CRC(6,'11 – Προσθέτω χρώματα',['GREEN','MAROON','PINK'],'ORANGE','408127','Το ORANGE είναι εξαψήφιο, άρα O $=$ M ή M$+1$.')
CRC(9,'12 – Προσθέτω χρώματα',['BROWN','MAROON','ORANGE'],'MAGENTA','1056740','Δύο εξαψήφιοι και ένας πενταψήφιος δίνουν επταψήφιο, άρα M $=1$.')
CRC(12,'Ο γρίφος των χρωμάτων',['BROWN','GRAY','MAROON'],'ORANGE','738910','Το ORANGE είναι εξαψήφιο, άρα O $=$ M ή M$+1$.')
CRC(15,'14 – Προσθέτω χρώματα',['GREEN','MAROON','PURPLE'],'ORANGE','698041','Δύο εξαψήφιοι και ένας πενταψήφιος δίνουν εξαψήφιο: O $\\ge$ M$+$P.')
CRC(17,'16 – Προσθέτω χρώματα',['GOLD','ORANGE','RED'],'YELLOW','801174','Το YELLOW είναι εξαψήφιο, άρα Y $=$ O ή O$+1$.')
CRC(18,'Ο γρίφος των χρωμάτων: 10 κρυμμένα ψηφία',['GREEN','IVORY','MAROON'],'ORANGE','854396','Το ORANGE είναι εξαψήφιο, άρα O $=$ M ή M$+1$.')
SUMS(5,8,([[3,_,_,2],[9,_,6,_],[_,_,0,5],[2,_,3,_]],[18,30,22,16],[22,26,18,20],19,13),([[_,5,1,_],[_,_,8,_],[_,6,_,7],[5,_,0,2]],[13,21,18,14],[9,26,14,17],23,18),
 [[3,4,9,2],[9,6,6,9],[8,9,0,5],[2,7,3,4]],[[3,5,1,4],[1,8,8,4],[0,6,5,7],[5,7,0,2]])
S[1]=('Οι 100 πετεινοί: 100 πουλερικά με 100 νομίσματα (Sun Tsu Suan Ching)','Γρίφοι',
 'Πετεινός 5 νομίσματα, κότα 3, τρία κοτόπουλα 1 νόμισμα. Πόσα από το καθένα αγοράζουμε, ώστε να είναι 100 πουλερικά με 100 νομίσματα;',
 P('Ένα δημοφιλές πρόβλημα του $6$ου αιώνα, από το βιβλίο «Κλασική Αριθμητική» του Κινέζου μαθηματικού Sun Tsu Suan Ching:')+P('«Ένας πετεινός αξίζει $5$ νομίσματα, μια κότα $3$ νομίσματα και τρία κοτόπουλα μαζί $1$ νόμισμα. Πόσους πετεινούς, κότες και κοτόπουλα, $100$ συνολικά, μπορεί κάποιος να αγοράσει με $100$ νομίσματα;» (Όλα τα πλήθη είναι θετικοί ακέραιοι.)')+EQ('5x+3y+\\tfrac13z=100,\\qquad x+y+z=100')+Q('Βρες όλες τις λύσεις $(x,y,z)$.'),
 'Πολλαπλασίασε την πρώτη εξίσωση επί $3$ και αφαίρεσε τη δεύτερη.','Προκύπτει $14x+8y=200$, δηλαδή $7x+4y=100$. Το $x$ πρέπει να είναι πολλαπλάσιο του $4$.',
 dict(answer_html='Υπάρχουν <b>τρεις</b> λύσεις (επιβεβαιώθηκαν με πρόγραμμα):<br>• $4$ πετεινοί, $18$ κότες, $78$ κοτόπουλα,<br>• $8$ πετεινοί, $11$ κότες, $81$ κοτόπουλα,<br>• $12$ πετεινοί, $4$ κότες, $84$ κοτόπουλα.',kind='πρόβλημα'))
S[7]=('Ανάλυση κλάσματος: Το 3/179 ως άθροισμα αντιστρόφων περιττών','Γρίφοι',
 'Κάθε κλάσμα με περιττό παρονομαστή γράφεται ως άθροισμα αντιστρόφων διαφορετικών περιττών ακεραίων. Βρες μια τέτοια γραφή για το 3/179.',
 P('Κάθε κλάσμα με περιττό παρονομαστή μπορεί να γραφτεί ως άθροισμα αντιστρόφων διαφορετικών περιττών ακεραίων. Για παράδειγμα:')+EQ('\\frac{35}{179}=\\frac17+\\frac1{19}+\\frac1{23807}')+Q('Βρείτε μια τέτοια γραφή για το κλάσμα $\\frac3{179}$.'),
 'Ξεκίνα με τον μικρότερο περιττό $a$ για τον οποίο $\\frac1a\\lt\\frac3{179}$.','Δοκίμασε $a=63$: $\\frac3{179}-\\frac1{63}=\\frac{10}{11277}$.',
 dict(answer_html='Μία λύση με τρεις όρους:'+EQ('\\frac3{179}=\\frac1{63}+\\frac1{1611}+\\frac1{3759}')+P('Υπάρχουν και άλλες, π.χ. $\\frac1{63}+\\frac1{1253}+\\frac1{11277}$ και $\\frac1{61}+\\frac1{2745}+\\frac1{491355}$. Όλες ελέγχθηκαν με ακριβή αριθμητική κλασμάτων.'),kind='πρόβλημα'))
S[11]=('Αθροίσματα = γινόμενα: Πέντε αριθμοί με ίσο άθροισμα και γινόμενο','Γρίφοι',
 '2+2 = 2×2, 1+2+3 = 1×2×3, 1+1+2+4 = 1×1×2×4. Υπάρχουν πέντε θετικοί ακέραιοι με άθροισμα ίσο με το γινόμενό τους;',
 P('Σε κάποια αθροίσματα, αν αλλάξουμε το $+$ σε $\\times$, το αποτέλεσμα μένει ίδιο:')+EQ('2+2=2\\times2,\\quad 1+2+3=1\\times2\\times3,\\quad 1+1+2+4=1\\times1\\times2\\times4')+Q('Υπάρχει κάτι ανάλογο με πέντε θετικούς ακέραιους προσθετέους; Βρες όλες τις λύσεις.')+P('<i>[Γρίφοι της Μόσχας, 52]</i>'),
 'Οι περισσότεροι προσθετέοι πρέπει να είναι $1$, αλλιώς το γινόμενο ξεπερνά το άθροισμα.','Δοκίμασε τρεις άσους και δύο αριθμούς $a,b$: $3+a+b=ab$.',
 dict(answer_html='Ναι, υπάρχουν <b>τρεις</b> λύσεις (πλήρης αναζήτηση με πρόγραμμα):'+EQ('1+1+1+2+5=1\\cdot1\\cdot1\\cdot2\\cdot5=10')+EQ('1+1+1+3+3=1\\cdot1\\cdot1\\cdot3\\cdot3=9')+EQ('1+1+2+2+2=1\\cdot1\\cdot2\\cdot2\\cdot2=8'),kind='πρόβλημα'))
S[14]=('Γρίφος eisatopon: Μια συνάρτηση με τρεις κανόνες','Γρίφοι',
 'Μια συνάρτηση δύο μεταβλητών ικανοποιεί τρεις απλούς κανόνες. Πόσο κάνει eisatopon(12, 5);',
 P('Για τη συνάρτηση eisatopon ισχύουν:')+P('i) $\\text{eisatopon}(a+1,b)=\\text{eisatopon}(a,b)+b+1$<br>ii) $\\text{eisatopon}(a,0)=a$<br>iii) $\\text{eisatopon}(a,b)=\\text{eisatopon}(b,a)$')+Q('Πόσο είναι το $\\text{eisatopon}(12,5)$;'),
 'Βρες πρώτα το $\\text{eisatopon}(0,b)$ από τους κανόνες ii και iii.','$\\text{eisatopon}(0,5)=5$ και κάθε βήμα στο $a$ προσθέτει $6$.',
 dict(answers=['77'],kind='πρόβλημα'))
out={}
for n,(title,cat,desc,h,txt,hint,kw) in S.items():
    kind=kw.pop('kind','γρίφο')
    assert len(desc)<=180,(n,len(desc))
    body=block(cat,h,txt,hint,kind=kind,**kw)
    content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+body+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'
    out[ids[n-N0]]=dict(title=title,content=content)
json.dump(out,open('b131/new.json','w'),ensure_ascii=False)
print(len(out))
