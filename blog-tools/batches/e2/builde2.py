"""e2: Εξισώσεις 2024–2025. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={20:'Νεότερο διπλότυπο (2025-02-24) της g33#43 (2024-11-04): ίδια «γεωμετρική επίλυση» της x²−6x−55=0, ίδιο κείμενο',
 25:'Νεότερο διπλότυπο (2025-02-08) της e2#45 (2024-08-14): ίδιος σύνδεσμος στη Wikipedia για την εξίσωση Schrödinger',
 48:'Κύριο περιεχόμενο: PDF στο dp.univr.it που δεν απαντά (timeout) — δεν επαληθεύεται'}
DRAFT={33:'Το κείμενο γράφει sin(109x)=0,1 ενώ η εικόνα sin(199x)=0.1· η ανάρτηση δεν δίνει απάντηση — δεν διορθώνεται με βεβαιότητα',
 49:'Η «λύση» x=∛3 είναι λάθος: για x=∛3 ο άπειρος πύργος συγκλίνει στο 2,478… (υπολογισμός), όχι στο 3· η εξίσωση δεν έχει λύση — θέλει ξαναγράψιμο'}
DELS=dict(SKIP)
EXTDEL={}
SKIP.update(DRAFT)
LATK=()
def latfix(c): return c
VID={}
PDFI=lambda t:P0(t+', σε αρχείο PDF.')
def SUBI(L):
    def f(c):
        it=iter(range(len(L)))
        def r(m):
            i=next(it)
            if L[i] is None: return m.group(0)
            if L[i]=='X': return ''
            if L[i].startswith('D:'): return '$\\displaystyle '+L[i][2:]+'$'
            return '$'+L[i]+'$'
        n=re.sub(r'<a [^>]*>\s*<img[^>]*>\s*</a>|<img[^>]*>',r,c)
        assert next(it,None) is None
        return n
    return f
def CLEAN(c):
    c=re.sub(r'<i style="background-color: #ffe599[^"]*">(Από το (?:αρχείο|περιοδικό).*?)(?:</i>)?(?=</div>)',r'<i>\1</i>',c,flags=re.S)
    c=re.sub(r' style="background-color: #ffe599;([^"]*)"',lambda m:(lambda a:' style="text-align: %s;"'%a.group(1) if a else '')(re.search(r'text-align:\s*(\w+)',m.group(1))),c)
    c=re.sub(r'<div class="separator"[^>]*>\s*</div>\n?','',c)
    c=re.sub(r'\$[^$<]{1,400}\$',lambda m:re.sub(r'([∈→:]\s*)R(?![a-zA-Z{])',r'\1\\mathbb{R}',m.group(0)),c)
    c=re.sub(r'(?<=[>\s])H (?=\$)','Η ',c)
    return c
def BANNER(c):
    return re.sub(r'<div(?: style="text-align: (?:left|justify);")?>\s*<span style="background-color: #38761d;[^"]*">&nbsp;Διασκεδαστικά Μαθηματ</span>.*?\.eisatopon\.blogspot\.com[^<]*</span></div>\n?','',c,flags=re.S)
def SEPFIX(c):
    def f(m):
        inner=m.group(2)
        return m.group(0) if ('<img' in inner or '<iframe' in inner) else '<div'+m.group(1)+'>'+inner+'</div>'
    return re.sub(r'<div class="separator"((?: style="[^"]*")?)>((?:(?!<div|</div>).)*)</div>',f,c,flags=re.S)
def SEPFIX(c):
    def f(m):
        inner=m.group(2)
        return m.group(0) if ('<img' in inner or '<iframe' in inner) else '<div'+m.group(1)+'>'+inner+'</div>'
    return re.sub(r'<div class="separator"((?: style="[^"]*")?)>((?:(?!<div|</div>).)*)</div>',f,c,flags=re.S)
def BANNER2(c):
    return re.sub(r'(?:<br\s*/?>\s*)?<span[^>]*background-color: #38761d;[^>]*>&nbsp;Διασκεδαστικά Μαθηματ</span>.*?\.eisatopon\.blogspot\.com[^<]*</span>','',c,flags=re.S)
def UNW(*subs):
    def f(c):
        for s in subs:
            n=re.sub(r'<a href="[^"]*'+re.escape(s)+r'[^"]*"[^>]*>(.*?)</a>',r'\1',c,flags=re.S)
            assert n!=c,s; c=n
        return c
    return f
def BANNER3(c):
    return re.sub(r'<div style="text-align: (?:left|justify);">\s*<span[^>]*#38761d[^>]*>(?:&nbsp;|\s)*Διασκεδαστικά Μαθηματ(?:(?!<div|</div>).)*?eisatopon\.blogspot\.com(?:(?!<div|</div>).)*</div>\n?','',c,flags=re.S)
def RX(pat,rep,flags=re.S):
    def f(c):
        n=re.sub(pat,rep,c,flags=flags); assert n!=c,pat[:40]; return n
    return f
def CH(*fs):
    def g(c):
        for f in fs: c=f(c)
        return c
    return g
def DRV(c):
    c=re.sub(r'https://docs\.google\.com/(?:viewer\?a=v&amp;pid=explorer&amp;chrome=true&amp;srcid=|leaf\?id=)(0B[\w-]+)[^"]*',r'https://drive.google.com/file/d/\1/view',c)
    return re.sub(r'(https://docs\.google\.com/document/d/[\w-]+)/edit\?hl=en(?:&amp;pli=1)?#',r'\1/edit',c)
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
def WRAP(c):
    assert '<article' not in c
    return ART+'\n'+c.strip()+'\n</article>\n'
import sys as _s;_s.path.insert(0,'/tmp/claude-0/s/031302909318/scratchpad');from katex2tex import convert as KX
def GEN(c):
    c=re.sub(r'<!--(?!more-->).*?-->\n?','',c,flags=re.S)
    c=re.sub(r'<script\b[^>]*>(?:(?!</script>).)*?(?:MathJax|mathjax)(?:(?!</script>).)*?</script>\s*','',c,flags=re.S)
    c=re.sub(r'<script\b[^>]*\bsrc="[^"]*"[^>]*>\s*</script>\s*','',c)
    c=re.sub(r'\s*:?contentReference\[oaicite:\d+\]\{index=\d+\}','',c)
    if '<article' not in c: c=WRAP(c)
    return c
def ADD(tex):
    def f(c):
        d='\n<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\['+tex+'\\]</div>\n'
        i=c.rfind('</article>')
        return c[:i].rstrip()+d+c[i:] if i>=0 else c.rstrip()+d
    return f
def ADDT(txt,tex):
    def f(c):
        d='\n<div style="text-align: justify;">'+txt+'</div>\n<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\['+tex+'\\]</div>\n'
        i=c.rfind('</article>')
        return c[:i].rstrip()+d+c[i:] if i>=0 else c.rstrip()+d
    return f
ST={}
FULL={}
NSP=lambda c:re.sub(r'(<[a-z][^<>]*?) +(/?)>',r'\1\2>',c)
DSTRIP=lambda c:NSP(re.sub(r' ?data-(end|start|section-id)="[^"]*"','',c))
def _g(m):
    s=m.group(1).replace('χ','x').replace('ψ','y')
    if not re.search('[α-ωΑ-Ωά-ώ]',s): return '$'+s+'$'
    s=re.sub(r'(?<![\\A-Za-z])(cos|sin|tan|cot|ln|log)(?![A-Za-z])',r'\\\1',s)
    s=re.sub(r'(?<![\\A-Za-z{])R(?![A-Za-z])',r'\\mathbb{R}',s)
    s=re.sub(r'(?<!\{)(ημ|συν|εφ|σφ)',r'\\mathrm{\1}\\,',s)
    return '\\('+s+'\\)'
DD2=lambda c:re.sub(r'\$([^$]*)\$',_g,re.sub(r'\$\$(.+?)\$\$',r'\\[\1\\]',c,flags=re.S))
def FIX(L):
    def f(c):
        for o,n in L:
            o=NSP(o);n=NSP(n);assert o in c,o[:70]; c=c.replace(o,n)
        return c
    return f
FIMG={}
def KHTML(c):
    out=[];i=0
    while True:
        j=c.find('<span aria-hidden="true" class="katex-html">',i)
        if j<0: out.append(c[i:]);break
        out.append(c[i:j]);d=0;k=j
        for m in re.finditer(r'<span\b|</span>',c[j:]):
            d+=1 if m.group(0)=='<span' else -1
            if d==0: k=j+m.end();break
        i=k
    return ''.join(out)
X6=('<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\[\\begin{aligned}x&=13\\,004\\,986\\,088\\,790\\,772\\,250\\,309\\,504\\,643\\,908\\,671\\,520\\,836\\,229\\,100\\\\ y&=519\\,711\\,527\\,755\\,463\\,096\\,224\\,266\\,385\\,375\\,638\\,449\\,943\\,026\\,746\\,249\\end{aligned}\\]</div>')
TY={
 22:[('συντεταγμένες και $q$ οι αντίστοιχες ταχύτητες','συντεταγμένες και $\\dot{q}$ οι αντίστοιχες ταχύτητες')],
 2:[('ανθρώπινος&nbsp;<span style="text-align: left;">ανθρώπινος νους','<span style="text-align: left;">ανθρώπινος νους')],
 1:[('γωνστός','γνωστός'),('το ίδος','το είδος')],
 4:[(', το οποίο μοιράστηκε με τον Βέρνερ Χάιζενμπεργκ, έναν από τους θεμελιωτές της κβαντικής θεωρίας.',', το οποίο μοιράστηκε με τον Paul Dirac. Ο Βέρνερ Χάιζενμπεργκ, ένας από τους θεμελιωτές της κβαντικής θεωρίας, είχε τιμηθεί με το Νόμπελ Φυσικής του 1932.')],
 37:[('$cos^2(x)=0$','$\\cos(x^2)=0$')],
 43:[('n$, έχει τέσσερις ακριβώς πραγματικές ρίζες.<span>','n$, έχει δύο ακριβώς πραγματικές ρίζες.<span>'),('[0,+\\propto)','[0,+\\infty)')],
}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={1:FIX([('\\(c = -6, οπότε\\)','\\(c = -6\\), οπότε')]),6:CH(RX(r'\\\[x = 1\{,\}405\{,\}845.*?277\{,\}761\\\]',lambda m:X6),FIX([('με πάνω από 18 ψηφία!','με 47 ψηφία!')])),
 8:ADDT('Βρείτε όλα τα ζεύγη θετικών ακεραίων \\((x,y)\\), με \\(x\\neq y\\), που ικανοποιούν την εξίσωση','x^y=y^x'),
 13:ADDT('Αν \\(A=b^c\\), \\(B=c^a\\) και \\(C=a^b\\), να λυθεί στους θετικούς ακεραίους η εξίσωση','a^A=b^B=c^C=1990^{1990}\\,abc'),
 14:ADDT('Οι \\(x, y\\) είναι θετικοί ακέραιοι και ισχύει η παρακάτω σχέση. Να βρεθεί το ζεύγος \\((x,y)\\).','x^y-y^x=x+y'),
 15:ADD('x^y-y^x=17'),
 16:ADDT('Να λυθεί η εξίσωση','x^x=2^{2048}'),
 17:ADDT('Να λυθεί η εξίσωση','2^x+x=5'),
 19:ADDT('Να βρεθούν οι θετικοί ακέραιοι \\(a, b, c\\) για τους οποίους','2^a+5^b=7^c'),
 21:ADD('m^n=n^m'),
 23:ADDT('Να βρεθούν οι ακέραιοι \\(a, b, c, d\\) για τους οποίους','\\sqrt[3]{a^2+b^2+c^2}+\\sqrt{a+b+c}=d'),
 24:ADDT('Αν \\(A=2012\\sqrt{1+2013\\sqrt{1+2014\\cdot 2016}}\\), να λυθεί η εξίσωση','\\sqrt{1+2\\sqrt{1+3\\sqrt{1+4\\sqrt{1+\\cdots+A}}}}=x'),
 26:RX(r'<a [^>]*href="https://x\.com/i/grok[^"]*"[^>]*>(.*?)</a>',r'\1'),
 27:RX(r'<a [^>]*href="https://x\.com/naderi_yeganeh"[^>]*>(.*?)</a>',r'\1'),
 28:ADDT('Να λυθεί η εξίσωση','\\sqrt{\\frac{5\\sqrt{2}+7}{x+1}}+4x=3\\sqrt{2}-1'),
 29:ADD('2^{\\frac{4x-3}{x-3}}+2^{\\frac{5x-6}{x-3}}=24'),
 30:ADD('(-5)^x=5'),
 31:ADD('4^k=k'),
 32:ADDT('Ποια είναι η τιμή του \\(\\sqrt{2}^{\\sqrt{2}^{\\sqrt{2}^{\\cdots}}}\\), αν η διαδικασία συνεχίζεται επ’ άπειρον; Αν η τιμή είναι \\(x\\), τότε \\(\\sqrt{2}^{\\,x}=x\\), δηλαδή','x^2=2^x'),
 35:ADD('\\frac{x-1}{x+1}=1'),
 36:ADD('\\ln\\left(\\frac{\\ln\\left(\\frac{\\ln\\left(\\frac{1}{x-1}\\right)}{x-1}\\right)}{x-1}\\right)=1'),
 38:ADDT('Να λυθεί η εξίσωση','x\\cdot 2^{x^2}=2^{2x+1}'),
 40:ADDT('Να λυθεί η εξίσωση, όπου \\(n\\in\\mathbb{Z}^+\\),','(16x^{4n}+1)(y^{4n}+1)(z^{4n}+1)=32x^{2n}y^{2n}z^{2n}'),
 42:ADDT('Να λυθεί η εξίσωση','\\left|x\\left(\\ln^3(i\\cdot e)-1\\right)\\right|=1'),
 44:ADD('\\pi^x=x^e+1'),
 47:ADD('2^x+x^2+2\\sqrt{x}+|2x|=44'),
}
PRE={k:_comp(PRE.get(k)) for k in range(50)}

def mathfix(c):
    def fx(m):
        s=m.group(0)
        s=s.replace('&nbsp;',' ')
        s=re.sub(r'(?<!mathrm\{)(?<![\\A-Za-wyz])(στεμ|τεμ|ημ|συν|εφ|σφ)(\^\{?-?[0-9]+\}?)?\s*',lambda m:'\\mathrm{'+m.group(1)+'}'+(m.group(2) or '')+'\\,',s)
        s=s.replace('χ','x').replace('ψ','y').replace('+οο','+\\infty')
        s=s.replace('—','-').replace('–','-');s=re.sub(r'(?<!\\)ln\s*','\\\\ln ',s);s=re.sub(r'(?<!\\)cos\s*','\\\\cos ',s);s=re.sub(r'(?<!\\)sin\s*','\\\\sin ',s);s=re.sub(r'(?<!\\)log_',r'\\log_',s);s=re.sub(r'(?<!\\)log(?!_)\s*','\\\\ln ',s)
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*\$|\s*\\rightarrow|\s*,|\s*\)|\s*\.)', r'\\mathbb{R}',s)
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*→)', r'\\mathbb{R}',s)
        if s=='$R$': s='$\\mathbb{R}$'
        return s
    return re.sub(r'\$[^$<]{1,300}\$',fx,c)
TITLE={0: 'Εξίσωση χωρίς λύση', 1: 'Ποιος Έλυσε Πρώτος την Εξίσωση Δευτέρου Βαθμού;', 2: 'Η εξίσωση πεδίου του Αϊνστάιν σε τοίχο στο Λέιντεν', 3: 'Η Εξίσωση von Foerster και το... άπειρο του ανθρώπινου πληθυσμού το 2026', 4: 'Η Εξίσωση του Σρέντινγκερ και η Επανάσταση στην Κβαντομηχανική', 5: 'Εξίσωση με Άπειρες Θετικές Ρητές Λύσεις!', 6: 'Μια δύσκολη εξίσωση Pell: πότε το √(1597x² + 1) είναι ακέραιος;', 7: 'Πέντε φυσικοί αριθμοί με ίσο άθροισμα και γινόμενο', 8: '🧠 Εξίσωση Δύναμης: Πότε xʸ = yˣ χωρίς να είναι x = y;', 9: '🔹 Όταν η Αγάπη Γίνεται Εξίσωση: Το Μαθηματικό Μοντέλο του Ρωμαίου και της Ιουλιέτας', 10: '✅ Από τους Αριθμούς στο Άγνωστο: Η Πρώτη Συνάντηση με το x', 11: 'Οκτώ Διοφαντικές εξισώσεις', 12: 'Η Μέθοδος του Picard για την Επίλυση Εξισώσεων', 13: '🔢 Θεωρία Αριθμών: aᴬ = bᴮ = cᶜ = 1990¹⁹⁹⁰·abc', 14: '🔢 Θεωρία Αριθμών: xʸ − yˣ = x + y στους θετικούς ακεραίους', 15: '🔢 Θεωρία Αριθμών: θετικές ακέραιες λύσεις της xʸ − yˣ = 17', 16: '🧮 Άλγεβρα: μια προκλητική εξίσωση, xˣ = 2²⁰⁴⁸', 17: '«Ερώτηση εισαγωγικών του Χάρβαρντ»: να λυθεί η 2ˣ + x = 5', 18: 'Η εξίσωση των γεωδαισιακών (Geodesic Equation)', 19: '🔢 Θεωρία Αριθμών: 2ᵃ + 5ᵇ = 7ᶜ στους θετικούς ακεραίους', 21: '🧮 Άλγεβρα: η mⁿ = nᵐ χωρίς λογαρίθμους', 22: 'Η Μαθηματική Ομορφιά της Φύσης: Euler–Lagrange και Ελάχιστες Επιφάνειες', 23: '🔢 Θεωρία Αριθμών: ακέραιοι με ∛(a² + b² + c²) + √(a + b + c) = d', 24: '🧮 Άλγεβρα: σύνθεση διαδοχικών ριζών', 26: 'Η Σύνδεση των Θεμελιωδών Σταθερών: Εξίσωση του Euler', 27: 'Ντόνατς με ... μαθηματικές εξισώσεις', 28: '🧮 Άλγεβρα: √((5√2 + 7)/(x + 1)) + 4x = 3√2 − 1', 29: '🧮 Άλγεβρα: εκθετική εξίσωση με ακέραιες λύσεις', 30: '🧮 Άλγεβρα: (-5)ˣ=5', 31: '🧮 Άλγεβρα: 4ᵏ=k', 32: 'Ο πύργος της Πίζας: η απρόσμενη ρίζα της x² = 2ˣ', 34: 'Μια εξίσωση που ούτε η Τεχνητή Νοημοσύνη δεν μπορεί να λύσει αλγεβρικά!', 35: '🧮 Άλγεβρα: Μοναδιαίο κλάσμα', 36: '🧮 Άλγεβρα: LNοκρατία', 37: '🧮 cos x ή cos x²: ποια εξίσωση έχει περισσότερες λύσεις;', 38: 'Εκθετική στο κάδρο', 39: 'Συνενώσεις αριθμών', 40: '🧮 Άλγεβρα: (x,y,z)=?', 41: 'Οι εξισώσεις Navier–Stokes: πώς εξάγονται (βίντεο)', 42: 'Φανταστική εξίσωση', 43: '🧮 Άλγεβρα: Επτά εξισώσεις', 44: 'Υπερβατικές καταστάσεις', 45: 'Η εξίσωση του Schrödinger (σύνδεσμος στη Wikipedia)', 46: 'Δύο εξισώσεις με ακέραιους', 47: "Εξίσωση με απ' όλα"}
D={0: 'Ποια από τις πέντε εξισώσεις δεν έχει λύση; (x + 7)² = 0, |−3x| + 5 = 0, √(−x) − 2 = 0, √x − 8 = 0 ή |−3x| − 4 = 0. Πολλαπλής επιλογής.', 1: 'Ο τύπος των ριζών της ax² + bx + c = 0, η διακρίνουσα, ένα λυμένο παράδειγμα και ο Ινδός μαθηματικός Sridhar Acharya που τον κατέγραψε από τους πρώτους.', 2: 'Η εξίσωση πεδίου του Αϊνστάιν ζωγραφισμένη σε τοίχο στο Λέιντεν της Ολλανδίας, στο πλαίσιο του καλλιτεχνικού έργου «Muurformules».', 3: 'Το 1960 ο Heinz von Foerster δημοσίευσε στο Science μια εξίσωση που προέβλεπε άπειρο ανθρώπινο πληθυσμό στις 13 Νοεμβρίου 2026.', 4: 'Η εξίσωση του Schrödinger για την κυματοσυνάρτηση, η σημασία των όρων της και το Νόμπελ Φυσικής του 1933, που μοιράστηκε με τον Paul Dirac.', 5: 'Να αποδείξετε ότι η εξίσωση pᵖ = qᵠ έχει άπειρες θετικές ρητές λύσεις (p, q) με p ≠ q.', 6: 'Είναι ποτέ ακέραιος ο √(1597x² + 1); Η εξίσωση Pell y² − 1597x² = 1 έχει λύση, αλλά η ελάχιστη έχει x με 47 ψηφία.', 7: 'Βρείτε όλους τους συνδυασμούς πέντε φυσικών αριθμών p, q, r, s, t των οποίων το άθροισμα ισούται με το γινόμενό τους.', 8: 'Βρείτε όλα τα ζεύγη θετικών ακεραίων (x, y) με x ≠ y που ικανοποιούν την εξίσωση xʸ = yˣ.', 9: 'Το μαθηματικό μοντέλο του Steven Strogatz για τη σχέση του Ρωμαίου και της Ιουλιέτας: ένα δυναμικό σύστημα διαφορικών εξισώσεων για τα συναισθήματα.', 10: 'Πώς κάνουμε τη μετάβαση από τους αριθμούς στο άγνωστο x: παραδείγματα και συμβουλές για την πρώτη επαφή των μαθητών με τις εξισώσεις.', 11: 'Οκτώ διοφαντικές εξισώσεις για λύση, από την 5x + 3y = 8z − 2 και την 2ˣ = 3 + 13y έως την x²y² + x²y + xy² + xy = xyz − 1.', 12: 'Η μέθοδος του Picard: γράφουμε την f(x) = 0 ως x = g(x) και βρίσκουμε τη λύση με διαδοχικές προσεγγίσεις.', 13: 'Αν A = bᶜ, B = cᵃ και C = aᵇ, να λυθεί στους θετικούς ακεραίους η εξίσωση aᴬ = bᴮ = cᶜ = 1990¹⁹⁹⁰·abc.', 14: 'Οι x, y είναι θετικοί ακέραιοι με xʸ − yˣ = x + y. Να βρεθεί το ζεύγος (x, y).', 15: 'Να βρεθούν όλα τα ζεύγη θετικών ακεραίων αριθμών (x, y) που ικανοποιούν την εξίσωση xʸ − yˣ = 17.', 16: 'Να λυθεί η εξίσωση xˣ = 2²⁰⁴⁸. Μια σύντομη αλλά προκλητική εκθετική εξίσωση.', 17: 'Μια ερώτηση που παρουσιάζεται ως «η πιο δύσκολη των εισαγωγικών του Χάρβαρντ»: να λυθεί η εξίσωση 2ˣ + x = 5.', 18: 'Η εξίσωση των γεωδαισιακών της γενικής σχετικότητας, με σύνδεσμο στις σημειώσεις General Relativity (Crowell) του LibreTexts.', 19: 'Να βρεθούν όλες οι τριάδες θετικών ακεραίων (a, b, c) που ικανοποιούν την εκθετική διοφαντική εξίσωση 2ᵃ + 5ᵇ = 7ᶜ.', 21: 'Να λυθεί η εξίσωση mⁿ = nᵐ ως προς m και n, χωρίς τη χρήση λογαρίθμων. Μια κλασική εκθετική εξίσωση.', 22: 'Η εξίσωση Euler–Lagrange του λογισμού των μεταβολών και οι ελάχιστες επιφάνειες στη φύση.', 23: 'Να βρεθούν οι ακέραιοι a, b, c, d για τους οποίους ισχύει ∛(a² + b² + c²) + √(a + b + c) = d.', 24: 'Αν A = 2012√(1 + 2013√(1 + 2014·2016)), να λυθεί η εξίσωση √(1 + 2√(1 + 3√(1 + 4√(1 + ⋯ + A)))) = x.', 26: 'Η εξίσωση του Euler e^(iπ) + 1 = 0 συνδέει τις πέντε θεμελιώδεις σταθερές 0, 1, π, e και i. Τι σημαίνει κάθε μία.', 27: 'Ο Hamid Naderi Yeganeh ζωγράφισε ντόνατς μόνο με μαθηματικές εξισώσεις: η εικόνα και οι τύποι που την παράγουν.', 28: 'Να λυθεί η εξίσωση √((5√2 + 7)/(x + 1)) + 4x = 3√2 − 1. Άσκηση από συλλογή αλγεβρικών εξισώσεων για διαγωνισμούς.', 29: 'Να υπολογίσετε τις ακέραιες λύσεις της εκθετικής εξίσωσης 2^((4x − 3)/(x − 3)) + 2^((5x − 6)/(x − 3)) = 24.', 30: 'Να λυθεί η εξίσωση (−5)ˣ = 5. Μια σύντομη εκθετική εξίσωση με αρνητική βάση.', 31: 'Να λυθεί η εξίσωση 4ᵏ = k. Μια σύντομη εκθετική εξίσωση: έχει πραγματική λύση;', 32: 'Ποια είναι η τιμή του √2^√2^√2^…; Η αναζήτηση οδηγεί στην εξίσωση x² = 2ˣ και στη μία απρόσμενη αρνητική ρίζα της.', 34: 'Να λυθεί η εξίσωση 3ˣ + x = 30. Η λύση x = 3 βρίσκεται με δοκιμές τιμών, αφού η εξίσωση δεν λύνεται αλγεβρικά.', 35: 'Να λυθεί η εξίσωση (x − 1)/(x + 1) = 1. Μια απλή κλασματική εξίσωση: έχει λύση;', 36: 'Να λυθεί η εξίσωση με τρεις εμφωλευμένους λογαρίθμους ln(ln(ln(1/(x − 1))/(x − 1))/(x − 1)) = 1.', 37: 'Ποια από τις δύο εξισώσεις έχει περισσότερες λύσεις, η cos x = 0 ή η cos(x²) = 0; Με τις γραφικές παραστάσεις των δύο συναρτήσεων.', 38: 'Να λυθεί η εκθετική εξίσωση x·2^(x²) = 2^(2x + 1). Μια εξίσωση με τον άγνωστο και στη βάση και στον εκθέτη.', 39: 'Λύστε την A/BC + D/EF + G/HI = 1, όπου τα ψηφία 1 έως 9 χρησιμοποιούνται μία φορά και τα BC, EF, HI είναι διψήφιοι αριθμοί.', 40: 'Να λυθεί η εξίσωση (16x^(4n) + 1)(y^(4n) + 1)(z^(4n) + 1) = 32x^(2n)y^(2n)z^(2n), όπου n θετικός ακέραιος.', 41: 'Οι εξισώσεις Navier–Stokes έχουν ιστορία 200 χρόνων. Ένα βίντεο περιγράφει πώς εξάγονται οι εξισώσεις της κίνησης των ρευστών.', 42: 'Να λυθεί η εξίσωση |x(ln³(i·e) − 1)| = 1, όπου i η φανταστική μονάδα.', 43: 'Επτά ασκήσεις για το πλήθος ριζών εξισώσεων, όπως οι x² + 2mx + e^(m²) = 0, e^x = (x + 1)² και tan x = x.', 44: 'Να λυθεί η υπερβατική εξίσωση πˣ = xᵉ + 1, όπου εμφανίζονται και οι δύο σταθερές π και e.', 45: 'Η εξίσωση του Schrödinger: σύνδεσμος στο άρθρο της αγγλικής Wikipedia για τη θεμελιώδη εξίσωση της κβαντομηχανικής.', 46: 'Δύο διοφαντικές εξισώσεις: 3x² + 6y² + 2z² + 3y²z² − 18x = 6 και y³ − 2(x − 4)y² + (x² − 9x − 1)y + 3x² + x = 0.', 47: 'Να λυθεί η εξίσωση 2ˣ + x² + 2√x + |2x| = 44, που έχει δύναμη, τετράγωνο, ρίζα και απόλυτη τιμή.'}

BLK=re.compile(r'<div[^>]*>\s*(?:<a [^>]*>)?\s*<img[^>]*>\s*(?:</a>)?\s*</div>')
UMI={cp:chr(ord('a')+cp-0x1D44E) for cp in range(0x1D44E,0x1D468)}|{0x1D455:'h'}|{cp:chr(ord('A')+cp-0x1D434) for cp in range(0x1D434,0x1D44E)}|{0x1D6ED:'M',0x1D6E2:'A'}|{cp:chr(ord('0')+cp-0x1D7CE) for cp in range(0x1D7CE,0x1D7D8)}|{cp:chr(ord('a')+cp-0x1D482) for cp in range(0x1D482,0x1D49C)}|{cp:chr(ord('A')+cp-0x1D468) for cp in range(0x1D468,0x1D482)}|{cp:chr(ord('a')+cp-0x1D41A) for cp in range(0x1D41A,0x1D434)}
out={};SZ={}
for k,p in enumerate(ids):
    if k in SKIP: continue
    j=json.load(open(p+'.json'));c=KX(j['content'])
    for o,n in GL: c=c.replace(o,n)
    for o,n in TY.get(k,[]):
        if isinstance(o,str): assert o in c,(k,o);c=c.replace(o,n)
        else: assert o.search(c),(k,o.pattern[:60]);c=o.sub(lambda m,n=n:n.replace('\\1',m.group(1) if m.lastindex else ''),c)
    if k in PRE: c=PRE[k](c)
    if k in LATK: c=latfix(c)
    if k in FIMG:
        bl=BLK.findall(c)
        for i,n in sorted(FIMG[k].items(),reverse=True): c=c.replace(bl[i],n,1)
    c=re.sub(r'(src="https://blogger\.googleusercontent\.com/img/a/[^"=]+)=w\d+-h\d+"',r'\1=s1600"',c)
    c=re.sub(r'(src="https://blogger\.googleusercontent\.com/img/a/[^"=]+)=s\d+"',r'\1=s1600"',c)
    c=c.translate(UMI)
    if k in FULL:
        art=re.match(r'<article[^>]*>',c).group(0)
        c=art+'\n'+FULL[k](c)+'\n</article>'
    c=mathfix(c)
    c=re.sub(r'<div class="separator" style="clear: both; text-align: (justify|left);">',r'<div style="text-align: \1;">',c)
    if k in VID:
        en,gr=VID[k];assert en in c,k;c=re.sub(r'(<div[^>]*>)(?:<span[^>]*>)?'+re.escape(en)+r'(?:</span>)?</div>',lambda m:P0(gr),c)
        assert gr in c,k
    if k in ST:
        _m=BLK.search(c)
        if '#cc0000' in c[:800] and _m and len(re.sub(r'<[^>]+>|&nbsp;|\s','',c[:_m.start()]))<80:
            i=_m.start();c=c[:i]+ST[k]+c[i:]
        else: c=re.sub(r'(<article[^>]*>\n?)',lambda m:m.group(1)+ST[k],c,count=1)
    desc=D[k];assert 60<=len(desc)<=180,(k,len(desc));assert 'blog' not in desc.lower()
    c=re.sub(r'<div class="eis-meta"[^>]*></div>','',c);c=c.replace('µ','μ')
    c=re.sub(r'(href="https://www\.facebook\.com/[^"?]*)\?[^"]*"',r'\1"',c)
    c=re.sub(r'(href="[^"]*?)[?&]fbclid=[^"]*"',r'\1"',c)
    au=light.audit(c)
    if au['weakalt']: c=light.set_alts(c,{i:(desc if len(desc)<=150 else desc[:desc.rfind(' ',0,150)].rstrip(',;:')) for i in au['weakalt']})
    c=re.sub(r'alt="[^"]*\$[^"]*"',lambda m:'alt="'+html.escape(desc[:150],quote=True)+'"',c)
    c=re.sub(r'alt="[^"Α-Ωα-ωά-ώ]{12,}"',lambda m:'alt="'+html.escape(desc[:150],quote=True)+'"',c)
    c=c.rstrip()+'\n'+f'<div class="eis-meta" data-desc="{html.escape(desc,quote=True)}" style="display:none"></div>'
    assert not light.audit(c)['weakalt'],k
    c=re.sub(r'(<div[^>]*>)(?:\s|&nbsp;|<br\s*/?>)+(<div style="(?:text-align:center;margin:18px 0 0;|margin:18px auto;max-width:760px;)"><iframe)',r'\1\2',c)
    c=re.sub(r'<div class="separator" style="([^"]*)">(\s*<div style="(?:text-align:center;margin:18px 0 0;|margin:18px auto;max-width:760px;)"><iframe)',r'<div style="\1">\2',c)
    c=re.sub(r'<p style="text-align:center;margin:18px 0 28px;">(<a href="[^"]+" rel="noopener" target="_blank" style="[^"]*">📄 Άνοιγμα του αρχείου σε νέα καρτέλα</a>)</p>',r'<div style="text-align:center !important;margin:18px 0 28px;">\1</div>',c)
    c=c.replace('<div style="text-align:center !important;margin:18px 0 28px;">','<div style="text-align:center !important;margin:8px 0 4px;">').replace('style="border:1px solid #cfd8dc;border-radius:10px;max-width:100%;"','style="border:1px solid #cfd8dc;border-radius:10px;max-width:100%;display:block;margin:0 auto;"')
    c=re.sub(r'&amp;fbclid=[^"]*"','"',c)
    c=re.sub(r'(📄 Άνοιγμα του αρχείου σε νέα καρτέλα</a></div>)(<span><!--more--></span>|<!--more-->)?(?:\s|&nbsp;|<br\s*/?>)+(?=<)',lambda m:m.group(1)+(m.group(2) or '')+'\n',c)
    c=re.sub(r'(📄 Άνοιγμα του αρχείου σε νέα καρτέλα</a></div>(?:\s*</div>)*\s*<div[^>]*>)(?:&nbsp;|\s)+',r'\1',c)
    c,cp,lg=imgsize.fix(c);SZ[k]=(cp,lg);c=imgsize.leadclean(c);c=afix(c)
    if '<img' not in c:
        import userimg;ub,un=userimg.pick();m0=re.match(r'\s*<article[^>]*>\n?',c);c=c[:m0.end()]+ub+c[m0.end():]
    t=TITLE.get(k,j['title'].strip());assert len(t)<=100,(k,len(t));assert not re.match(r'^\W*[a-zA-Z]\b',t),(k,t)
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
