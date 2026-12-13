"""an4: Μαθηματικά κατεύθυνσης Β Λυκείου 2018–4/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={5:'Ο σύνδεσμος Download (worldscientific.com) δίνει 403, δεν επαληθεύεται',
 13:'Το βίντεο στο casa.uh.edu δίνει 404',19:'Το PDF στο eclass.uop.gr οδηγεί σε σελίδα σύνδεσης (soft 404)',
 31:'Το PDF του OpenStax στο cloudfront δίνει 403, δεν επαληθεύεται',32:'Και τα 3 PDF του OpenStax στο cloudfront δίνουν 403, δεν επαληθεύονται',
 34:'Το PDF του Zakon στο saylor.org δίνει soft 404',40:'Το PDF Analysis I (Tao) στο free.fr δίνει 404'}
DRAFT={}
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
exec(open('/tmp/claude-0/s/031302909318/scratchpad/_khtml.py').read())
TY={3:[('(following lectures given to him by Leibniz)','(based largely on the lessons given to him by Johann Bernoulli in 1691–92)'),
       ('This book introduced the concepts of limits, derivatives, and integrals, as well as the notation for differentiation and integration.','The book presented Leibniz’s differential calculus; the integral calculus was not included.')],
 35:[('<li>συνεχής στο $[a, b]$,&nbsp;</li>\n<li>παραγωγίσιμη στο $(a, b)$ και</li>','<li>παραγωγίσιμη στο $[a, b]$ και</li>'),
     ("$f'(ξ)=\\dfrac{f(b) - f(a)}{b - a}$.","$f'(ξ)=\\dfrac{f(ξ) - f(a)}{ξ - a}$,</div>\n<div style=\"text-align: justify;\">δηλαδή η εφαπτομένη της $C_f$ στο $(ξ, f(ξ))$ διέρχεται από το σημείο $(a, f(a))$.")],
 16:[('<a href="http://pi.math.cornell.edu/~rand/randdocs/classics/history_fractional_calculus.pdf">A brief history and exposition of the fundamental theory of fractional calculus</a>','A brief history and exposition of the fundamental theory of fractional calculus (B. Ross)')],
 39:[('<a href="http://www.planetadelibros.com/antonio-j-duran-autor-000024992.html">Αντόνιο Χοσέ Ντουράν</a>','Αντόνιο Χοσέ Ντουράν')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    f=(lambda c,f=f:re.sub(r'(\\mathrm\{(?:ημ|συν|εφ|σφ)\})\\,(\^)',r'\1\2',f(c)))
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
TITLE={0: '📈 Ανάλυση: Αναπόδεικτο λήμμα', 1: '(ε, δ) "epsilon delta" definitions of limits', 2: "Implicit differentiation, what's going on here?", 3: 'The first ever calculus textbook: «Analyse des Infiniment Petits» (1696)', 4: 'What does the second derivative actually do in math and physics?', 6: 'Radical Equation To Evaluation The Limit', 7: 'Triple product rule', 8: 'Gottfried Wilhelm Leibniz: One of the founders of Calculus', 9: 'Η μέθοδος Euler, μια προσέγγιση του τύπου', 10: '📈 Ανάλυση: Ωραίο όριο', 11: '📈 Ανάλυση: Οριακή τιμή', 12: 'Lecture Notes in Real Analysis (pdf)', 14: 'Fundamental Theorem of Calculus', 15: 'Pre-Calculus, Calculus and Beyond (pdf)', 16: 'Πώς υπολογίζεται η «μισή» παράγωγος της συνάρτησης f(x)=x', 17: 'Ιστορική εξέλιξη του Απειροστικού Λογισμού', 18: 'Georgia State University Dunwoody Campus: Calculus I Workbook', 20: 'Calculus: Early Transcendentals (pdf)', 21: 'Η αντιπαραγώγιση ως κλάση ισοδυναμίας', 22: 'CALCULUS, Volume II: Multi Variable Calculus and Linear Algebra', 23: 'CALCULUS, Volume I: One-Variable Calculus, with an Introduction to Linear Algebra', 24: 'Practice Makes Perfect Calculus (pdf)', 25: 'Calculus: theory, examples, exercises (pdf)', 26: 'Απειροστικός Λογισμός 1 (σημειώσεις, pdf)', 27: '📈 Ανάλυση: Παράγωγος !!!', 28: 'An Approach to CALCULUS', 29: 'Ισημερινό πρόβλημα', 30: 'Ποια είναι η μισή παράγωγος μιας συνάρτησης;', 33: 'Λάθη στους ορισμούς και τα θεωρήματα της Ανάλυσης (8η Μαθηματική Εβδομάδα 2016)', 35: 'Θεώρημα Flett (Flett’s theorem)', 36: 'Ένα όριο και ένα ολοκλήρωμα', 37: '"Γιατί Απειροστικός;"', 38: 'Διαφορικός και Ολοκληρωτικός Λογισμός (2η ανανεωμένη και επαυξημένη έκδοση)', 39: 'Η αισθητική δύναμη της "Εισαγωγής" του Όϋλερ', 41: '📈 Οριακή παραξενιά: οι ζιγκ-ζαγκ διαδρομές στο ισόπλευρο τρίγωνο', 42: '📈 Ανάλυση: Το Αξίωµα τής Πληρότητας', 43: 'Παράδοξο του Απειροστικού Λογισμού: Το χωνί που δεν μπορεί να βαφεί!', 44: '📈 Newton Leibniz and Usain Bolt: Γιατί μελετάμε διαφορικό λογισμό', 45: '📈 Διάλεξη για την Ανάλυση στο Λύκειο', 46: '📈 Ανάλυση: Διαφορικές Εξισώσεις Bernoulli', 47: '📈 Η ενσάρκωση της Ανάλυσης', 48: 'ΒΙΒΛΙΟ: Απειροστικός Λογισμός Ι (pdf)', 49: 'Απειροστικός Λογισμός: σημειώσεις Πανεπιστημίου Κρήτης'}
D={0: 'Οι f, g είναι συνεχείς στο [a, b] με ίσες τιμές στα άκρα και f″ > 0, g″ > 0. Μια άσκηση από το mathematica.gr για τη σύγκριση των f και g.', 1: 'Οι ορισμοί ε–δ για τα όρια, από το μάθημα του 3Blue1Brown, με σύνδεσμο προς το πλήρες μάθημα.', 2: 'Πεπλεγμένη παραγώγιση: τι πραγματικά συμβαίνει; Το μάθημα του 3Blue1Brown, με σύνδεσμο προς το πλήρες μάθημα.', 3: 'Το πρώτο εγχειρίδιο Λογισμού, το Analyse des Infiniment Petits του l’Hôpital (1696), βασισμένο στα μαθήματα του Johann Bernoulli.', 4: 'Βίντεο: τι κάνει στην πράξη η δεύτερη παράγωγος στα μαθηματικά και στη φυσική;', 6: 'Βίντεο: πώς υπολογίζουμε βήμα προς βήμα ένα όριο που περιέχει ριζικά (radical equation).', 7: 'Ο κανόνας του τριπλού γινομένου για τρεις μεταβλητές που συνδέονται με μια σχέση, σε εικόνα.', 8: 'Ο Gottfried Wilhelm Leibniz, ένας από τους θεμελιωτές του Απειροστικού Λογισμού, σε μια εικόνα.', 9: 'Η μέθοδος Euler για την αριθμητική επίλυση διαφορικών εξισώσεων: η γεωμετρική ερμηνεία της σε δύο βίντεο.', 10: 'Ένα ωραίο όριο προς υπολογισμό, σε εικόνα. Άσκηση Ανάλυσης για εξάσκηση στα όρια συναρτήσεων.', 11: 'Να υπολογιστεί μια οριακή τιμή, σε εικόνα. Άσκηση Ανάλυσης για εξάσκηση στα όρια.', 12: 'Σημειώσεις Πραγματικής Ανάλυσης (Lecture Notes in Real Analysis) σε αρχείο PDF στο Scribd.', 14: 'Το Θεμελιώδες Θεώρημα του Απειροστικού Λογισμού σε μια εικόνα.', 15: 'Το βιβλίο Pre-Calculus, Calculus and Beyond σε αρχείο PDF, με σύνδεσμο για άνοιγμα σε νέα καρτέλα.', 16: 'Πώς υπολογίζεται η «μισή» παράγωγος της f(x) = x με τη συνάρτηση Γάμμα, και ο Abel και το πρόβλημα του ταυτοχρόνου.', 17: 'Ιστορική εξέλιξη του Απειροστικού Λογισμού: εργασία από το Τμήμα Μαθηματικών του Πανεπιστημίου Αθηνών (2017), σε PDF.', 18: 'Calculus I Workbook του Georgia State University (Dunwoody Campus), σε αρχείο PDF.', 20: 'Το βιβλίο Calculus: Early Transcendentals του James Stewart σε αρχείο PDF.', 21: 'Γιατί στο αόριστο ολοκλήρωμα προστίθεται πάντα μια σταθερά; Η αντιπαραγώγιση ως κλάση ισοδυναμίας.', 22: 'Ο δεύτερος τόμος του Calculus του Tom Apostol: Λογισμός πολλών μεταβλητών, γραμμική άλγεβρα, διαφορικές εξισώσεις και πιθανότητες, σε PDF.', 23: 'Ο πρώτος τόμος του Calculus του Tom Apostol: Λογισμός μιας μεταβλητής με εισαγωγή στη γραμμική άλγεβρα, σε PDF.', 24: 'Το βιβλίο Practice Makes Perfect: Calculus σε αρχείο PDF, με ασκήσεις εξάσκησης στον Απειροστικό Λογισμό.', 25: 'Calculus: theory, examples, exercises σε PDF, από τις ακολουθίες και τα όρια μέχρι τα διπλά ολοκληρώματα και τις διαφορικές εξισώσεις.', 26: 'Οι σημειώσεις Απειροστικός Λογισμός 1 του Σωτήρη Κ. Ντούγια σε αρχείο PDF.', 27: 'Να βρεθεί η παράγωγος μιας συνάρτησης που δίνεται σε εικόνα. Άσκηση παραγώγισης.', 28: 'An Approach to Calculus του themathpage: μαθήματα για όρια, συνέχεια, παραγώγους, κανόνες παραγώγισης και ακρότατα.', 29: 'Ένας ιμάντας γύρω από τον ισημερινό μακραίνει κατά 1 m και τεντώνεται από ένα σημείο. Πόσο ψηλά φτάνει; Με λύση των Κ. Δόρτσιου και Χ. Μωυσιάδη.', 30: 'Ποια είναι η μισή παράγωγος μιας συνάρτησης; Μια εισαγωγή στον κλασματικό λογισμό σε αρχείο PDF.', 33: 'Η εισήγηση του Νίκου Ιωσηφίδη στην 8η Μαθηματική Εβδομάδα (2016) για λάθη στους ορισμούς και στα θεωρήματα της Ανάλυσης, σε βίντεο.', 35: 'Το θεώρημα του Flett: αν f′(a) = f′(b), υπάρχει ξ με f′(ξ) = (f(ξ) − f(a))/(ξ − a). Διατύπωση και γεωμετρική ερμηνεία.', 36: 'Να υπολογιστούν το όριο του xy/√(x² + y²) όταν (x, y) → (0, 0) και ένα διπλό ολοκλήρωμα της 5e^(x²).', 37: 'Η εισήγηση του καθηγητή Μιχάλη Λάμπρου του Πανεπιστημίου Κρήτης με τίτλο «Γιατί Απειροστικός;», σε βίντεο.', 38: 'Ο Διαφορικός και Ολοκληρωτικός Λογισμός του Michael Spivak στην ελληνική έκδοση των Πανεπιστημιακών Εκδόσεων Κρήτης.', 39: 'Η αισθητική δύναμη της «Εισαγωγής στην Ανάλυση των Απειροστών» του Euler, μέσα από ένα κείμενο του Antonio J. Durán.', 41: 'Οι ζιγκ-ζαγκ διαδρομές στο ισόπλευρο τρίγωνο έχουν πάντα διπλάσιο μήκος από την AC, αλλά «τείνουν» στην AC. Πού είναι το λάθος;', 42: 'Το αξίωμα της πληρότητας των πραγματικών αριθμών: άνω και κάτω φραγμένα σύνολα, φράγματα και παραδείγματα.', 43: 'Το χωνί του Gabriel: η περιστροφή της y = 1/x για x ≥ 1 δίνει όγκο π αλλά άπειρη επιφάνεια. Πώς εξηγείται το παράδοξο;', 44: 'Newton, Leibniz και Usain Bolt: ένα βίντεο για το γιατί μελετάμε τον διαφορικό λογισμό.', 45: 'Μια διάλεξη για τη διδασκαλία της Ανάλυσης στο Λύκειο, σε εικόνα.', 46: 'Οι διαφορικές εξισώσεις Bernoulli y′ + a(x)y = b(x)yʳ και η αντικατάσταση z = y^(1−r) που τις κάνει γραμμικές.', 47: 'Ο Euler, η «ενσάρκωση της Ανάλυσης» κατά τον Arago, που υπολόγιζε όπως αναπνέουν οι άνθρωποι και όπως πετούν οι αετοί.', 48: 'Οι σημειώσεις Απειροστικός Λογισμός Ι σε αρχείο PDF, από το ιστολόγιο mathbooksgr.', 49: 'Σημειώσεις στον Απειροστικό Λογισμό του Μ. Παπαδημητράκη, Τμήμα Μαθηματικών του Πανεπιστημίου Κρήτης (2006).'}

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
