"""f8: Συναρτήσεις 2016–4/2023. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={19:'Εμπορικό βιβλίο (Christopher G. Small, «Functional Equations and How to Solve Them», Springer) σε PDF τρίτου ιστότοπου',
 46:'Οι σύνδεσμοι PDF του askisopolis.gr επιστρέφουν σελίδα «server-security-challenge» αντί για το αρχείο — δεν επαληθεύονται',
 49:'Κύριος σύνδεσμος (numberempire.com, inverse function calculator) δίνει 403 — δεν επαληθεύεται',
 16:'Η μοναδική εικόνα (παραβολή) φορτώνεται από το aplusclick.org που δεν απαντά — χωρίς αυτήν η ερώτηση δεν έχει νόημα'}
DRAFT={2:'Το ερώτημα ii «με βάση το γράφημα να λυθεί |x−2|+3|x−4|>0» ισχύει για κάθε x· από το γράφημα (g=−3|x−4|+9) η σωστή ανίσωση είναι |x−2|+3|x−4| >10 ή <10 — δεν διορθώνεται με βεβαιότητα'}
DELS=dict(SKIP)
EXTDEL={'1915674223373187793':'f7#42 νεότερο διπλότυπο (2023-08-03) της f8#3 (2023-04-07): ίδια ερώτηση για το γράφημα του sin x + sin 2x + sin 3x',
 '6797815154566457137':'f6#5 νεότερο διπλότυπο (2024-04-17) της f8#11 (2022-12-31): ίδια εικόνα IMO 2015 Πρόβλημα 5'}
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
TY={17:[(re.compile(r'</div>\s*</article>\s*\Z'),'</div></div>\n</article>\n')],25:[('$$f(χ)=','$$f(x)=')],48:[('ϕ','φ'),('ϑ','θ'),('ϱ','ρ'),('ϐ','β'),('δισσεκατομύρια','δισεκατομμύρια'),('τετριμένες','τετριμμένες'),('$<span style="text-align: center;">\\dfrac{1}{2}$</span>','\\(\\dfrac{1}{2}\\)')],1:[('να λυθεί η εξίσωση:','να λυθεί η ανίσωση:')],
 18:[('}) + \\dfrac{f(3)}{f(2)}) + ..... + \\dfrac{f(2021)}{f(2020)})$','} + \\dfrac{f(3)}{f(2)} + \\cdots + \\dfrac{f(2021)}{f(2020)}$')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(DD2(DSTRIP(c)))) if f else (lambda c:DD2(DSTRIP(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={}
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
TITLE={0: '📈 Ανάλυση: ο σταθερός όρος της (−3x + 2/x)⁵', 1: '📈 Άλγεβρα Β΄ Λυκείου: ωραία θέματα με διαγράμματα [1]', 3: '🧮 Άλγεβρα: το γράφημα της y = sin x + sin 2x + sin 3x', 4: '📈 Ανάλυση: ο τύπος της συνάρτησης για τις λέξεις που απομένουν', 5: 'Ιστοσελίδα: NIST Digital Library of Mathematical Functions', 6: '🧮 Άλγεβρα: άθροισμα των 2²⁰¹⁰ λύσεων της f∘…∘f(x) = 2', 7: 'Ιστοσελίδα: The Mathematical Functions Site', 8: 'Τέσσερις γραφικές παραστάσεις από την f(x) = 2ˣ − 2', 9: '📐 Γραφικές παραστάσεις συναρτήσεων και μη [26]', 10: 'Γραμμικές συναρτήσεις με f(x) + g(x) = 2 και f(f(x)) = g(g(x))', 11: '📈 Διεθνής Μαθηματική Ολυμπιάδα 2015, Πρόβλημα 5', 12: '📈 Ανάλυση: γραμμική σύνθεση με f(f(f(1))) = 29 και f(f(f(0))) = 2', 13: '📈 Ανάλυση: ποια ισότητα δεν μπορεί να ισχύει για f(x) = −(1/x + h)²/a − k;', 14: '📈 Ανάλυση: αν aˣ + a⁻ˣ στο 2/3 είναι 1 + 2√2, πόσο είναι στο 3/2;', 15: '📈 Ανάλυση: αν f(2,5) = m, πόσο είναι το f(2m);', 17: '📈 Ανάλυση: πόσα πεδία ορισμού κάνουν την x² − 2x «επί»;', 18: '📈 Ανάλυση: άθροισμα f(k + 1)/f(k) για f(x + y) = f(x)f(y), f(1) = 2', 20: '📈 Ανάλυση: πεδίο ορισμού της ημ(ln(√(4 − x²)/(1 − x)))', 21: '📈 Ανάλυση: πεδίο ορισμού και σύνολο τιμών συνάρτησης ως συνόλου ζευγών', 22: 'Χρήση ιδιοτήτων συνάρτησης στην επίλυση εξίσωσης ή ανίσωσης (pdf)', 23: 'Μαθηματικές λιχουδιές με πυρήνα την εκθετική συνάρτηση (pdf)', 24: 'Εύρεση συναρτήσεων με f(x + 1) = f(x) + 1 και f(x²) = f(x)²', 25: 'Ελάχιστη τιμή της √(x² + a²) + √((x − b)² + c²) χωρίς παραγώγους', 26: 'Ας μιλήσουμε για τη σύνθεση των συναρτήσεων (pdf)', 27: 'Η συνάρτηση f(x) = συν√x δεν είναι περιοδική', 28: '📈 Ανάλυση: f′(6) για f(x) = √(x + √(x + √(x + ⋯)))', 29: '📈 Ανάλυση: η γραφική παράσταση της (a − x)(b − x)² με a < b', 30: 'Γραφικές παραστάσεις βασικών συναρτήσεων (pdf)', 31: '📈 Ανάλυση: συναρτησιακή (1 + y f(x))(1 − y f(x + y)) = 1', 32: 'Η διακρίνουσα ως… ρυθμιστής: σημεία τομής παραβολής με τον άξονα x', 33: 'Διδακτικά σενάρια: «Εκθετική συνάρτηση» (pdf)', 34: 'Ψηφιακά διδακτικά σενάρια: οι τριγωνομετρικές συναρτήσεις', 35: 'Ψηφιακά διδακτικά σενάρια: ημ, συν και εφ ως συναρτήσεις', 36: 'Συναρτησιακές εξισώσεις και ομάδες (pdf)', 37: '33 συναρτησιακές εξισώσεις (pdf)', 38: '📈 Ανάλυση: f(x) + f(1/(1 − x)) = (2x − 1)² + f(1 − 1/x), πόσο είναι το f(3);', 39: '40 συναρτησιακές εξισώσεις (pdf)', 40: '📈 Ανάλυση: υπάρχει f ≠ f′ με f = f‴;', 41: 'Τριγωνομετρικό πλεκτό: ποιες συναρτήσεις αναγνωρίζετε;', 42: 'Η πρώτη γνωριμία με την έννοια της συνάρτησης (pdf)', 43: 'Κομπιουτεράκι για την εύρεση του πεδίου ορισμού συνάρτησης', 44: 'Τριγωνομετρικές συναρτήσεις: κινούμενο σχήμα στον μοναδιαίο κύκλο', 45: 'Απόδειξη ότι η συνάρτηση popcorn είναι ολοκληρώσιμη', 47: '📈 Ανάλυση: υπάρχει f > 0 με f′(x) = f(f(x));', 48: 'Η κατανομή των πρώτων αριθμών και η Υπόθεση του Riemann'}
D={0: 'Να βρεθεί ο σταθερός όρος της συνάρτησης g(x) = (−3x + 2/x)⁵, με το διωνυμικό ανάπτυγμα.', 1: 'Από το γράφημα των f(x) = |x + a| + b και g(x) = −|x + 2| + 1 βρείτε τα a, b και λύστε γραφικά την ανίσωση |x + 3| + |x + 2| ≤ 5.', 3: 'Από τις γραφικές παραστάσεις των y = sin x, sin 2x και sin 3x στο [0, 2π], ποια είναι η γραφική παράσταση του αθροίσματός τους; Πολλαπλής επιλογής.', 4: 'Η Μαρία πληκτρολογεί 36 λέξεις το λεπτό και μετά από 12 λεπτά της μένουν 648 λέξεις. Γράψτε τον τύπο της f(t) για τις λέξεις που απομένουν.', 5: 'Η ψηφιακή βιβλιοθήκη μαθηματικών συναρτήσεων (DLMF) του NIST: τύποι, γραφήματα και ιδιότητες των ειδικών συναρτήσεων.', 6: 'Για f(x) = −x² + 10x − 20 βρείτε το άθροισμα όλων των 2²⁰¹⁰ λύσεων της εξίσωσης f(f(…f(x)…)) = 2, με τη σύνθεση 2010 φορές.', 7: 'Η ιστοσελίδα της Wolfram με τύπους, ταυτότητες και γραφήματα για χιλιάδες μαθηματικές συναρτήσεις.', 8: 'Για f(x) = 2ˣ − 2 σχεδιάστε τις y = f(x), y = |f(x)|, y = f(|x|) και y = f⁻¹(x) και σημειώστε τις ασύμπτωτές τους.', 9: 'Σχεδιάστε γραφικές παραστάσεις όπως y = −2x + 7, |x + 4|, √x − 5, tan(x + π/3), sec x + 2 και μετατοπισμένες παραβολές.', 10: 'Δύο γραμμικές f, g ικανοποιούν f(x) + g(x) = 2, f(f(x)) = g(g(x)) και f(0) = 2022. Να βρεθεί το f(1). Διαγωνισμός MIT–Harvard 2022.', 11: 'Να βρεθούν όλες οι f: ℝ → ℝ με f(x + f(x + y)) + f(xy) = x + f(x + y) + y f(x) για όλους τους πραγματικούς x, y. IMO 2015, Πρόβλημα 5.', 12: 'Για f(x) = ax + b ισχύουν f(f(f(1))) = 29 και f(f(f(0))) = 2. Να βρεθεί το a. Πρόβλημα από το Math Kangaroo 2014.', 13: 'Για f(x) = −(1/a)(1/x + h)² − k με a, k θετικούς, ποια από τις ισότητες f(0) = 1, f(1) = −5, f(−1) = 5, f(−h) = −h δεν μπορεί να ισχύει;', 14: 'Για f(x) = aˣ + 1/aˣ με a > 0 ισχύει f(2/3) = 1 + 2√2. Να βρεθεί η τιμή f(3/2).', 15: 'Από τη γραφική παράσταση της f στο διάγραμμα: αν f(2,5) = m, να βρεθεί η τιμή f(2m).', 17: 'Η f: A → {−1, 0, 1, …, 10} με f(x) = x² − 2x είναι «επί» και όχι αντιστρέψιμη. Πόσα είναι τα πιθανά πεδία ορισμού A; Παγκύπριος διαγωνισμός 2021.', 18: 'Η f ικανοποιεί f(x + y) = f(x)f(y) και f(1) = 2. Υπολογίστε το f(2)/f(1) + f(3)/f(2) + ⋯ + f(2021)/f(2020). Kangourou 2021.', 20: 'Ποιο είναι το πεδίο ορισμού της συνάρτησης f(x) = ημ(ln(√(4 − x²)/(1 − x))); Πολλαπλής επιλογής.', 21: 'Να βρεθεί το πεδίο ορισμού και το σύνολο τιμών της συνάρτησης f = {(1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (10, 10)}.', 22: 'Άρθρο του περιοδικού «Ευκλείδης Β΄» για τη χρήση των ιδιοτήτων μιας συνάρτησης στην επίλυση εξισώσεων και ανισώσεων.', 23: 'Άρθρο από το περιοδικό «Μελέτη» με ενδιαφέρουσες ασκήσεις και ιδέες που έχουν στο κέντρο τους την εκθετική συνάρτηση.', 24: 'Να βρεθούν όλες οι συναρτήσεις f: ℝ → ℝ για τις οποίες ισχύουν f(x + 1) = f(x) + 1 και f(x²) = (f(x))².', 25: 'Να βρεθεί η ελάχιστη τιμή της f(x) = √(x² + a²) + √((x − b)² + c²) για θετικά a, b, c, χωρίς παραγώγους, με γεωμετρική ερμηνεία.', 26: 'Εισήγηση στο 36ο Συνέδριο Μαθηματικής Παιδείας (Λάρισα, 2019) για τη σύνθεση συναρτήσεων και τη διδασκαλία της.', 27: 'Η f(x) = συν√x δεν είναι περιοδική, όπως φαίνεται και στο διάγραμμα. Μπορείτε να το αποδείξετε;', 28: 'Για τη συνάρτηση f(x) = √(x + √(x + √(x + ⋯))) να βρεθεί η τιμή της παραγώγου f′(6).', 29: 'Για f(x) = (a − x)(b − x)² με a < b, ποια από τις πέντε γραφικές παραστάσεις είναι η σωστή; Kangaroo 2013, Μαλαισία.', 30: 'Συλλογή με τις γραφικές παραστάσεις των βασικών συναρτήσεων σε ένα αρχείο PDF, για γρήγορη αναφορά στο μάθημα.', 31: 'Να βρεθούν όλες οι f: ℝ⁺ → ℝ⁺ για τις οποίες ισχύει (1 + y f(x))(1 − y f(x + y)) = 1 για κάθε x, y ∈ ℝ⁺.', 32: 'Το πλήθος των σημείων τομής της f(x) = ax² + bx + c με τον άξονα x, δηλαδή των λύσεων της ax² + bx + c = 0, ανάλογα με το πρόσημο της διακρίνουσας.', 33: 'Διδακτικό σενάριο για την εκθετική συνάρτηση, με δραστηριότητες για τους μαθητές.', 34: 'Σενάριο διερευνητικής μάθησης για τις γραφικές παραστάσεις των τριγωνομετρικών συναρτήσεων και τη μεταβολή της f(x) = ρ ημ(ωx).', 35: 'Σενάριο για τη διδασκαλία των y = ημx, y = συνx, y = εφx: από τους τριγωνομετρικούς αριθμούς στο ορθογώνιο τρίγωνο στις συναρτήσεις.', 36: 'Κείμενο για τη σύνδεση των συναρτησιακών εξισώσεων με τη θεωρία ομάδων, σε μορφή PDF.', 37: 'Συλλογή 33 συναρτησιακών εξισώσεων για εξάσκηση, σε μορφή PDF.', 38: 'Η f ικανοποιεί f(x) + f(1/(1 − x)) = (2x − 1)² + f(1 − 1/x) για x ≠ 0, 1. Να υπολογιστεί η τιμή f(3).', 39: 'Συλλογή 40 συναρτησιακών εξισώσεων για εξάσκηση, σε μορφή PDF.', 40: 'Υπάρχει συνάρτηση f με f ≠ f′ αλλά f = f‴; Ένα ερώτημα για διαφορικές εξισώσεις με τρίτη παράγωγο.', 41: 'Ένα «πλεκτό» από γραφικές παραστάσεις τριγωνομετρικών συναρτήσεων: ποιες αναγνωρίζετε; Με την απάντηση και δυναμικό σχήμα GeoGebra.', 42: 'Άρθρο από το περιοδικό «Μαθηματική Έκφραση» (ΕΜΕ Τρικάλων, τ. 2) για την πρώτη επαφή των μαθητών με την έννοια της συνάρτησης.', 43: 'Ηλεκτρονικό εργαλείο (Symbolab) που βρίσκει το πεδίο ορισμού μιας συνάρτησης βήμα βήμα.', 44: 'Κινούμενο σχήμα που δείχνει πώς ημίτονο, συνημίτονο και εφαπτομένη προκύπτουν από ένα σημείο που κινείται στον μοναδιαίο κύκλο.', 45: 'Η συνάρτηση popcorn (Thomae) είναι ολοκληρώσιμη κατά Riemann παρά τις άπειρες ασυνέχειές της: μια απόδειξη σε εικόνα.', 47: 'Υπάρχει συνάρτηση f: ℝ → ℝ με συνεχή παράγωγο, f(x) > 0 και f′(x) = f(f(x)) για κάθε x; Πρόβλημα από τον διαγωνισμό IMC 2002.', 48: 'Η Υπόθεση Riemann (1859) για τα μηδενικά της συνάρτησης ζήτα και η σύνδεσή της με την κατανομή των πρώτων αριθμών.'}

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
