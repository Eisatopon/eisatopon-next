"""f2: Συναρτήσεις 7–12/2025. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={}
DRAFT={8:'USAMO 2018 P2: η εκφώνηση υπάρχει μόνο σε εικόνα και είναι ελλιπής («f : R₊ –», λείπει το σύνολο τιμών)· η πηγή (AoPS) δεν ανοίγει (403), οπότε δεν συμπληρώνεται από μνήμης. Η εικόνα δείχνει και πορτρέτο προσώπου.',
 43:'f¹(x)=(x−1)²: f(2)=1, f(1)=0, f(0)=1, … άρα |f⁷(2)| = 1, που δεν υπάρχει στις επιλογές 6, 8, 12, 18, 24 — λάθος εκφώνηση ή επιλογές'}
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
def FIX(L):
    def f(c):
        for o,n in L:
            o=NSP(o);n=NSP(n);assert o in c,o[:70]; c=c.replace(o,n)
        return c
    return f
GS=RX(r'<a data-preview="" href="https://www\.google\.com/search\?[^"]*" target="_blank">(.*?)</a>',r'\1')
P37=[('<h3 >📏 <strong >Όταν ο Μπερνούλι Όρισε τη Συνάρτηση (1698)</strong></h3>','<h3 >📏 <strong >Πώς γεννήθηκε η λέξη «συνάρτηση»: Leibniz και Johann Bernoulli</strong></h3>'),
 ('alt="📏 Όταν ο Μπερνούλι Όρισε τη Συνάρτηση (1698)"','alt="Πορτρέτο μαθηματικού της οικογένειας Bernoulli"'),
 ('📜 Το <strong >1698</strong>, ο <strong >Johann Bernoulli</strong> κάνει κάτι που σήμερα θεωρούμε αυτονόητο, αλλά τότε ήταν επαναστατικό:','📜 Το <strong >1698</strong>, ο <strong >Johann Bernoulli</strong>, σε εργασία του για τα ισοπεριμετρικά προβλήματα, γράφει για «συναρτήσεις των τεταγμένων»:'),
 ('Ορίζει με σαφήνεια τον όρο <strong >«συνάρτηση»</strong> – μια σχέση μεταξύ μεταβλητών, όπου κάθε τιμή της ανεξάρτητης μεταβλητής αντιστοιχεί σε μία μόνο τιμή της εξαρτημένης.','Ο Leibniz του απαντά ότι χαίρεται που χρησιμοποιεί τον όρο <strong >«συνάρτηση»</strong> με τη δική του έννοια. Ήδη το 1694, σε επιστολή προς τον Leibniz, ο Bernoulli είχε περιγράψει τη συνάρτηση ως «ποσότητα σχηματισμένη με κάποιον τρόπο από απροσδιόριστες και σταθερές ποσότητες».'),
 ('Ήταν ο <strong >Gottfried Wilhelm Leibniz</strong>, μερικά χρόνια νωρίτερα, που χρησιμοποίησε για πρώτη φορά τη λέξη <strong >«function»</strong> (στα Λατινικά <em >functio</em>) για να περιγράψει διάφορα μεγέθη που εξαρτώνται από άλλη μεταβλητή.','Ήταν ο <strong >Gottfried Wilhelm Leibniz</strong>, το 1673, που χρησιμοποίησε πρώτος τη λέξη <strong >«function»</strong> (στα Λατινικά <em >functio</em>) — αρχικά με τη συνηθισμένη, μη μαθηματική σημασία, για γραμμές που «επιτελούν κάποια λειτουργία» σε ένα σχήμα.'),
 ('Αλλά ήταν ο <strong >Johann Bernoulli</strong> που έδωσε τον πρώτο <strong >σαφή ορισμό</strong> και την καθιέρωσε ως θεμελιώδη μαθηματική έννοια.','Η σημερινή ιδέα —κάθε τιμή της ανεξάρτητης μεταβλητής αντιστοιχεί σε μία μόνο τιμή— ήρθε πολύ αργότερα: ο Euler το 1755 έδωσε έναν πραγματικά σύγχρονο ορισμό.'),
 ('Η απλή αυτή έκφραση δεν υπήρχε πριν από το τέλος του 17ου αιώνα — και σήμερα αποτελεί','Η ιδέα αυτή σήμερα αποτελεί'),
 ('Περισσότερα για αυτή την ιστορική στιγμή μπορείτε να βρείτε στο <a class="cursor-pointer" rel="noopener" target="_new">MathDL (Mathematical Digital Library)</a>, καθώς και σε έργα που καταγράφουν την ιστορία του λογισμού.','J. J. O\'Connor, E. F. Robertson, <a href="https://mathshistory.st-andrews.ac.uk/HistTopics/Functions/" rel="noopener" target="_blank">The function concept</a>, MacTutor History of Mathematics (2005).'),
 ('<h3 >🧠 Πριν από αυτό;<span><!--more--></span></h3>','<h3 >🧠 Πριν από αυτό;</h3>')]

def SPANS(c,cls):
    out=[];i=0
    while True:
        i=c.find('<span class="%s"'%cls,i)
        if i<0: break
        d=0;j=i
        for m in re.finditer(r'<span\b|</span>',c[i:]):
            d+=1 if m.group(0)!='</span>' else -1
            if d==0: j=i+m.end();break
        out.append(c[i:j]);i=j
    return out
MI47=['\\zeta(s)','s=\\tfrac12+it','t','\\operatorname{Re}(s)=\\tfrac12','\\zeta(\\tfrac12+it)','t','t','\\zeta(\\tfrac12+it)','(x,y)','x=\\operatorname{Re}(\\zeta(\\tfrac12+it))','y=\\operatorname{Im}(\\zeta(\\tfrac12+it))','t','\\zeta(\\tfrac12+it)=0','\\operatorname{Re}(s)=\\tfrac12','\\zeta(s)','s']
def F47(c):
    S=SPANS(c,'math-inline');assert len(S)==len(MI47),len(S)
    for sp,t in zip(S,MI47): c=c.replace(sp,'\\('+t+'\\)',1)
    return c
def F35(c):
    c=c.replace('<span class="katex" style="text-align: left;">','<span class="katex">');c=KX(c);assert 'katex' not in c;return c
PRE={42:CH(RX(r'\$\$(.+?)\$\$',r'\\[\1\\]'),FIX([('ττης','της')])),35:F35,5:FIX([('\\(D_{f} = (0; \\infty)\\)','\\(D_{f} = (0, +\\infty)\\)'),('\\(D_{f} = (2; \\infty)\\)','\\(D_{f} = (2, +\\infty)\\)'),('\\(D_{f} = (-2; \\infty)\\)','\\(D_{f} = (-2, +\\infty)\\)'),('\\(ZW_{f} = \\langle 0; \\infty )\\)','\\(f(D_f) = [0, +\\infty)\\)')]),
 14:FIX([('\\[(\\frac{1}{2})!=\\sqrt{\\pi }\\]','\\[(-\\tfrac{1}{2})!=\\Gamma(\\tfrac{1}{2})=\\sqrt{\\pi },\\qquad (\\tfrac{1}{2})!=\\Gamma(\\tfrac{3}{2})=\\tfrac{1}{2}\\sqrt{\\pi }\\]'),('<p>Άρα:</p>','<p>Επειδή \\(x!=\\Gamma(x+1)\\), έχουμε:</p>')]),
 28:FIX([('Η απόδειξη βασίζεται στο ότι οι ρητοί αριθμοί είναι <strong>κλειστοί</strong> και <strong>αριθμήσιμοι</strong>, κάτι που δεν αφήνει περιθώρια για άλλες λύσεις.','Η απόδειξη βασίζεται στη σχέση \\(f(nx)=nf(x)\\) για ακέραιο \\(n\\) (προκύπτει από την εξίσωση με επαγωγή), από την οποία \\(f(m/n)=\\tfrac{m}{n}f(1)\\): άρα \\(a=f(1)\\).'),
   ('\\[f(x)=ax,\\,a\\in Q\\]','\\[f(x)=ax,\\,a\\in \\mathbb{Q}\\]')]),
 29:FIX([('<strong>2. Στην Ομάδα των Μιγαδικών με Μέτρο 1</strong>','<strong>2. Στην ομάδα των n-οστών ριζών της μονάδας</strong>'),
   ('Στη δομή \\(S = \\{ z \\in \\mathbb{C} : |z| = 1 \\}\\), δηλαδή στο <strong>μοναδιαίο κύκλο</strong>, η απεικόνιση:','Στη δομή \\(S = \\{ z \\in \\mathbb{C} : z^n = 1 \\}\\), δηλαδή στις <strong>n-οστές ρίζες της μονάδας</strong> (n σημεία πάνω στον μοναδιαίο κύκλο), με πράξη τον πολλαπλασιασμό, η απεικόνιση:'),
   ('είναι αυτομορφισμός. Στην περίπτωση αυτή, η απεικόνιση «στρέφει» τα σημεία πάνω στον κύκλο.','είναι αυτομορφισμός: διατηρεί το γινόμενο, \\((zw)^k=z^kw^k\\), και μεταθέτει τις n ρίζες μεταξύ τους.'),
   ('δεν «χαλάσουν»','δεν «χαλάνε»')]),
 33:RX(r'\n<p><strong>Λεζάντα εικόνας \(πρότεινε στη σελίδα σου\):</strong>.*?</p>\n<p><strong>Alt-text \(προσβασιμότητα\):</strong>.*?</p>',''),
 37:CH(GS,FIX(P37)),
 39:FIX([('Μέσα στην περιοχή που ορίζεται από την παραβολή και τον άξονα x (ή γενικότερα','Στο εσωτερικό της παραβολής (στην περιοχή \\(y\\ge x^2\\)')]),
 40:RX(r'(<article[^>]*>\n)',r'\1<p style="text-align: justify;margin:0 0 6px;">Η συνάρτηση \\(f\\) ικανοποιεί \\(f(x+y)=f(x)+f(y)+xy\\) για κάθε \\(x,y\\) και \\(f(4)=10\\). Να βρεθεί το \\(f(2023)\\).</p>\n',flags=0),
 45:FIX([('Ο μάλθους','Ο Μάλθους')]),
 46:FIX([('📍 Σε μια από τις χρονιές, δόθηκε η παρακάτω ερώτηση μαθηματικών.&nbsp;Ήταν τόσο δύσκολη, που <strong>κανένας υποψήφιος δεν την απάντησε σωστά</strong>!','📍 Το παρακάτω πρόβλημα κυκλοφορεί ως θέμα του Gaokao και θεωρείται ιδιαίτερα δύσκολο.')]),
 47:CH(F47,FIX([('Στην εικόνα βλέπουμε είναι μια','Στην εικόνα βλέπουμε μια'),('θα περνούσε από την αρχή','περνά από την αρχή')]))}
FIMG={}
TY={}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
NSP=lambda c:re.sub(r'(<[a-z][^<>]*?) +(/?)>',r'\1\2>',c)
DSTRIP=lambda c:NSP(re.sub(r' ?data-(end|start|section-id)="[^"]*"','',c))
def _comp(f):
    f=(lambda c,f=f:f(DSTRIP(c))) if f else DSTRIP
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c)))))))) if f else (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(c)))))))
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
TITLE={0: 'Συνεχής συνάρτηση με f(x + y) = f(x)f(y): ποια είναι η γενική μορφή;', 1: 'Τραπέζιο μέγιστου εμβαδού ανάμεσα στις f(x) = 2√(x + 7) και g(x) = −√(x + 7)', 2: 'Πολυώνυμο με περιττές τιμές σε άρτιο και περιττό: γιατί δεν έχει ακέραια ρίζα', 3: 'Πόσες συναρτήσεις f: {1,…,5} → {1,…,10} με f(1) < f(2) ≤ f(3) < f(4) ≤ f(5);', 4: 'Γιατί οι μαθητές μπερδεύονται με τις συναρτήσεις;', 5: 'Μετασχηματισμοί του γραφήματος της λογαριθμικής συνάρτησης', 6: 'Συνάρτηση Möbius τάξης 6: βρείτε p, q, r, s ώστε h⁶(x) = x', 7: 'Μέσες τιμές και συναρτησιακές εξισώσεις: δύο κλασικά προβλήματα', 9: 'Σύνθεση τετραγωνικών: αν f(x) = x δεν έχει ρίζες, ούτε η f(f(x)) = x', 10: 'Υπεραθροιστική συνάρτηση στο [0, 1]: απόδειξη ότι f(x) ≤ 2x', 11: 'Επαναλαμβανόμενη σύνθεση της f(x) = 2x + 1: ο τύπος της f⁽ⁿ⁾(x)', 12: 'Επτά συναρτησιακές εξισώσεις για εξάσκηση', 13: 'Κινέζικο ολυμπιακό πρόβλημα: f(x + 5) ≥ f(x) + 5, f(x + 1) ≤ f(x) + 1, βρείτε το g(2002)', 14: 'Η συνάρτηση Γάμμα: παραγοντικά μη ακέραιων αριθμών', 15: 'Παραβολές με ψηφία για συντελεστές: ποιες προτάσεις είναι σωστές;', 16: 'Η εφαπτομένη της γωνίας KOL για σημεία της υπερβολής y = 1/x', 17: 'Η συνάρτηση συνημιτόνου σαν… αιώρα!', 18: 'Καθημερινά μαθηματικά: πόσο πλήρωσα το ταξί;', 19: 'Μέγιστος αριθμός διαφορετικών τιμών για f(x) = f(137 − x) = f(2202 − x) = f(3028 − x)', 20: 'Συναρτησιακή ανισότητα στο ℝ⁺ με f(1/x) και x²f(x)', 21: 'Συνάρτηση στους ακεραίους με f(4a) + 4f(b) = f(f(f(a + b))): πόσο είναι το |f(2025)|;', 22: 'Διαδοχικές ανακλάσεις στο επίπεδο: πού πηγαίνει το (3, 8);', 23: 'Πεντάκις σύνθεση: λύστε την f(f(f(f(f(x))))) = 0 για f(x) = x² + 12x + 30', 24: 'Πολυωνυμικές συναρτήσεις: τα 10 πράγματα που πρέπει να ξέρεις (βίντεο)', 25: 'Οι καμπύλες y = xⁿ και y = ⁿ√x: τα στρώματα ενός «κοσμικού κρεμμυδιού»', 26: '📈 Μαθηματικά κατεύθυνσης Γ΄ Λυκείου: πόσο είναι το f(1);', 27: 'Συνάρτηση με f(x + y) = x + f(y) και f(0) = 2: πόσο είναι το f(1998);', 28: 'Η εξίσωση του Cauchy και οι λύσεις της', 29: 'Αυτομορφισμοί: η γλώσσα των συμμετριών στα μαθηματικά', 30: 'Σύνθεση λογαρίθμου με ρητή συνάρτηση: f((3x + x³)/(1 + 3x²))', 31: 'Σταθερές συναρτήσεις: όλα όσα πρέπει να ξέρετε', 32: 'Πλήθος λύσεων της f(f(f(x))) = f(x) για f(x) = −2 sin(πx)', 33: 'Κυματοσυνάρτηση: ο «φορέας» της κβαντικής πληροφορίας', 34: 'Μονότονη πολλαπλασιαστική συνάρτηση με f(2) = 2: απόδειξη ότι f(n) = n', 35: 'Συναρτήσεις ℤ → ℤ με 2023 f(f(x)) + 2022x² = 2022 f(x) + 2023 f(x)² + 1', 36: 'Κυκλικές συναρτήσεις: λύση της 3f(x) − 4f(1/x) = x²', 37: 'Πώς γεννήθηκε η λέξη «συνάρτηση»: Leibniz και Johann Bernoulli', 38: 'Putnam 1992 A1: η f(n) = 1 − n είναι η μοναδική λύση', 39: 'Τετράγωνα εγγεγραμμένα στην παραβολή y = x²', 40: 'Συναρτησιακή εξίσωση f(x + y) = f(x) + f(y) + xy με f(4) = 10: βρείτε το f(2023)', 41: '📈 Μαθηματικά κατεύθυνσης Γ΄ Λυκείου: βρείτε το m από τη γραφική παράσταση', 42: 'Η ελάχιστη τιμή της √(|x − 1| + |x − 2| + … + |x − 2017|)', 44: 'Υπάρχει αύξουσα f: ℕ → ℕ με f(f(x)) = f(x) + x + k;', 45: 'Το αμφιλεγόμενο μαθηματικό δώρο της λογιστικής συνάρτησης', 46: '🧠 Ανισότητα 1 < f(x) < 2 με τρεις τετραγωνικές ρίζες', 47: 'Οπτικοποίηση της συνάρτησης ζήτα του Riemann στην κρίσιμη ευθεία', 48: 'Ελάχιστος βαθμός πολυωνύμου με σύνολο τιμών f∘f ίσο με το f∘f∘f', 49: 'Πολική συνάρτηση με τριπλή συμμετρία: z = e^(−r²)(sin(6πr) − r cos 3θ)'}
D={0: 'Η f είναι συνεχής, με f(0) > 0 και f(x + y) = f(x)f(y) για κάθε x, y. Βρείτε τη γενική μορφή της f. Δίγλωσση άσκηση με υπόδειξη.', 1: 'Τραπέζια με κορυφές στις γραφικές παραστάσεις των f(x) = 2√(x + 7) και g(x) = −√(x + 7) στο [−7, 2]: φράγμα P(y) για το εμβαδόν και το μέγιστο τραπέζιο.', 2: 'Αν f έχει ακέραιους συντελεστές και f(a), f(b) είναι περιττοί για περιττό a και άρτιο b, να αποδειχθεί ότι η f(x) = 0 δεν έχει ακέραια ρίζα.', 3: 'Πρόβλημα συνδυαστικής: πόσες συναρτήσεις από το {1, 2, 3, 4, 5} στο {1, …, 10} ικανοποιούν f(1) < f(2) ≤ f(3) < f(4) ≤ f(5); Δίγλωσση ανάρτηση.', 4: 'Τι είναι πραγματικά μια συνάρτηση, τα συχνότερα μπερδέματα των μαθητών (τύπος ή σχέση, μεταβλητές, εξίσωση, γραφήματα) και πώς να διδάξουμε την έννοια.', 5: 'Πώς μετατοπίζεται η y = logₐx κατά διάνυσμα [p, q]: πεδίο ορισμού, κάθετη ασύμπτωτη, η |log₃(x − 2)| και άσκηση με γράφημα της log₂(x − p).', 6: 'Η g(x) = 1/(1 − x) έχει g³(x) = x. Να βρεθούν p, q, r, s ώστε η h(x) = (px + q)/(rx + s) να έχει h⁶(x) = x και hᵏ(x) ≠ x για k = 1, …, 5.', 7: 'Βρείτε τις f με f((x + y)/2) = (f(x) + f(y))/2 (αριθμητικός μέσος) και τις f με f((x + y)/2) = 2f(x)f(y)/(f(x) + f(y)) (αρμονικός μέσος).', 9: 'Για f(x) = ax² + bx + c: αν η εξίσωση f(x) = x δεν έχει πραγματικές ρίζες, να αποδειχθεί ότι ούτε η f(f(x)) = x έχει πραγματικές ρίζες.', 10: 'Αν f ≥ 0 στο [0, 1], f(1) = 1 και f(x + y) ≥ f(x) + f(y), να αποδειχθεί ότι f(x) ≤ 2x για κάθε x ∈ [0, 1].', 11: 'Υπολογίζουμε f(f(x)) = 4x + 3, f(f(f(x))) = 8x + 7 και αποδεικνύουμε με επαγωγή ότι f⁽ⁿ⁾(x) = 2ⁿx + 2ⁿ − 1.', 12: 'Επτά προβλήματα συναρτησιακών εξισώσεων με αντικαταστάσεις όπως x → 1/x και x → 1 − x: βρείτε τις συναρτήσεις που ικανοποιούν κάθε σχέση.', 13: 'Η f έχει f(1) = 1, f(x + 5) ≥ f(x) + 5 και f(x + 1) ≤ f(x) + 1. Με g(x) = f(x) + 1 − x, να υπολογιστεί το g(2002).', 14: 'Ο ορισμός Γ(x) = ∫₀^∞ tˣ⁻¹e⁻ᵗ dt, η σχέση Γ(n) = (n − 1)!, οι τιμές Γ(1/2) = √π, Γ(3/2) = √π/2 και εφαρμογές της συνάρτησης Γάμμα.', 15: 'Συναρτήσεις f(x) = ax² + bx + c με ψηφία a < b < c: πόσες γραμμικές, πότε τέμνουν τον άξονα x, πότε εφάπτονται. Πρόβλημα πολλαπλής επιλογής.', 16: 'Τα σημεία K και L βρίσκονται στη γραφική παράσταση της f(x) = 1/x όπως στο σχήμα. Να υπολογιστεί η εφαπτομένη της γωνίας KOL. Πολλαπλής επιλογής.', 17: 'Ένα σκίτσο όπου η καμπύλη x = cos y γίνεται αιώρα: ένας παιγνιώδης τρόπος να συνδέσουμε τις τριγωνομετρικές συναρτήσεις με την καθημερινότητα.', 18: 'Το κόστος ταξιδιού ως συνάρτηση C(x) = 3 + 0,5x: πόσο κοστίζουν 15 km, και δύο σενάρια για εξάσκηση με ταξί και delivery.', 19: 'Αν f(x) = f(137 − x) = f(2202 − x) = f(3028 − x), πόσες το πολύ διαφορετικές τιμές μπορούν να εμφανιστούν στη λίστα f(1), f(2), …, f(2022);', 20: 'Βρείτε όλες τις f: ℝ⁺ → ℝ⁺ με f(1/x) ≥ 1 − √(f(x)f(1/x))/x ≥ x²f(x) για κάθε θετικό x.', 21: 'Η f: ℤ → ℤ ικανοποιεί f(4a) + 4f(b) = f(f(f(a + b))) και f(1) ≠ 0. Να βρεθεί το |f(2025)|. Πρόβλημα πολλαπλής επιλογής.', 22: 'Οι f, g είναι ανακλάσεις ως προς τις ευθείες x + y = 1 και x + y = 0. Αν h = (g∘f)¹⁰ και h(3, 8) = (a, b), πόσο είναι το a + b;', 23: 'Για f(x) = x² + 12x + 30 βρείτε όλους τους πραγματικούς x με f(f(f(f(f(x))))) = 0. Υπόδειξη: συμπληρώστε το τετράγωνο.', 24: 'Βίντεο-οδηγός μελέτης για πολυωνυμικές συναρτήσεις: δομή, συμπεριφορά στο άπειρο, ρίζες, πολλαπλότητα και γραφικές παραστάσεις.', 25: 'Οι γραφικές παραστάσεις των y = xⁿ και y = ⁿ√x για διάφορα n στο [0, 1]: συμμετρία ως προς την y = x και τα κοινά σημεία (0, 0) και (1, 1).', 26: 'Η f ικανοποιεί x⁻¹f(−x) + f(x⁻¹) = x για κάθε x ≠ 0. Να υπολογιστεί η τιμή f(1). Πρόβλημα πολλαπλής επιλογής.', 27: 'Η f: ℝ → ℝ ικανοποιεί f(x + y) = x + f(y) για κάθε x, y και f(0) = 2. Να βρεθεί το f(1998). Πρόβλημα πολλαπλής επιλογής.', 28: 'Η εξίσωση f(x + y) = f(x) + f(y): γραμμικές λύσεις στους ρητούς, μη γραμμικές λύσεις στους πραγματικούς μέσω βάσης Hamel και πότε η λύση είναι f(x) = ax.', 29: 'Τι είναι αυτομορφισμός μιας δομής, παραδείγματα στο (ℝ, +), στις n-οστές ρίζες της μονάδας και σε διανυσματικούς χώρους, και η ομάδα Aut(S).', 30: 'Για f(x) = log((1 + x)/(1 − x)), −1 < x < 1, να εκφραστεί το f((3x + x³)/(1 + 3x²)) συναρτήσει της f(x). Πολλαπλής επιλογής.', 31: 'Τι είναι σταθερή συνάρτηση, παραδείγματα όπως f(x) = 4 και g(x) = log₃₄ e^(π − 1/2), και πότε μια σταθερή συνάρτηση έχει ρίζες.', 32: 'Για f(x) = −2 sin(πx), πόσες τιμές του x στο [−2, 2] ικανοποιούν την εξίσωση f(f(f(x))) = f(x); Πρόβλημα για λύτες.', 33: 'Η κυματοσυνάρτηση ψ: κανόνας Born για τις πιθανότητες, εξέλιξη με την εξίσωση Schrödinger, ο ρόλος της φάσης, παράδειγμα σπιν 1/2 και συνηθισμένες παρεξηγήσεις.', 34: 'Αν f: ℕ → ℤ είναι γνησίως αύξουσα, πολλαπλασιαστική (f(mn) = f(m)f(n)) και f(2) = 2, να αποδειχθεί ότι f(n) = n. Πρόβλημα Canadian MO 1969.', 35: 'Να βρεθούν όλες οι f: ℤ → ℤ που ικανοποιούν 2023 f(f(x)) + 2022x² = 2022 f(x) + 2023 [f(x)]² + 1 για κάθε ακέραιο x.', 36: 'Συναρτήσεις με fⁿ(x) = x, όπως η 1/x, και πώς βοηθούν: λύνουμε την 3f(x) − 4f(1/x) = x² και βρίσκουμε f(x) = −3x²/7 − 4/(7x²).', 37: 'Ο Leibniz χρησιμοποίησε τη λέξη function το 1673, ο Johann Bernoulli έγραψε το 1698 για «συναρτήσεις των τεταγμένων», ο Euler έδωσε σύγχρονο ορισμό το 1755.', 38: 'Να αποδειχθεί ότι η f(n) = 1 − n είναι η μοναδική f: ℤ → ℤ με f(f(n)) = n, f(f(n + 2) + 2) = n και f(0) = 1.', 39: 'Τα τετράγωνα |x| + |y − a²| = a έχουν δύο κορυφές πάνω στην y = x². Κέντρο, κορυφές, πλευρά a√2, εμβαδόν και ρυθμός μεταβολής του εμβαδού.', 40: 'Η f ικανοποιεί f(x + y) = f(x) + f(y) + xy για κάθε x, y και f(4) = 10. Να βρεθεί η τιμή f(2023).', 41: 'Για τη συνάρτηση y = (mx + 6)(x + 1)²(x − 1), της οποίας δίνεται το γράφημα, ποια είναι η τιμή του m; Πρόβλημα πολλαπλής επιλογής.', 42: 'Σε ποιο διάστημα βρίσκεται η ελάχιστη τιμή της f(x) = √(|x − 1| + |x − 2| + ⋯ + |x − 2017|); Πρόβλημα πολλαπλής επιλογής.', 44: 'Για θετικό ακέραιο k, υπάρχει αύξουσα συνάρτηση f: ℕ → ℕ που ικανοποιεί f(f(x)) = f(x) + x + k για κάθε x ∈ ℕ; Πρόβλημα για λύτες.', 45: 'Από τον Μάλθους στον Verhulst: η λογιστική συνάρτηση P(t) = K/(1 + Ae^(−rt)), η χωρητικότητα K και οι σημερινές εφαρμογές της σε επιδημίες και οικονομία.', 46: 'Για a > 0 και x > 0, να αποδειχθεί ότι 1 < 1/√(1 + x) + 1/√(1 + a) + √(ax/(ax + 8)) < 2. Πρόβλημα που κυκλοφορεί ως θέμα του Gaokao.', 47: 'Η καμπύλη των τιμών ζ(1/2 + it) στο μιγαδικό επίπεδο καθώς αυξάνεται το t: πότε περνά από την αρχή των αξόνων και η σχέση με την Υπόθεση Riemann.', 48: 'Ποιος είναι ο ελάχιστος βαθμός πολυωνύμου f, αν το σύνολο τιμών της f∘f διαφέρει από εκείνο της f αλλά συμπίπτει με εκείνο της f∘f∘f;', 49: 'Η επιφάνεια z = e^(−r²)(sin(6πr) − r cos 3θ): απόσβεση, δακτύλιοι από το sin(6πr), τρία πέταλα από το cos 3θ και η μορφή σε καρτεσιανές συντεταγμένες.'}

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
