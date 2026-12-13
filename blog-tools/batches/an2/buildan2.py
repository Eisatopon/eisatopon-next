"""an2: Μαθηματικά κατεύθυνσης Β Λυκείου 2018–4/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={39:'Απόσπασμα εξωτερικού άρθρου (abakcus.com): το «Continue reading» δίνει 404, το κύριο περιεχόμενο (τα 7 εργαλεία) λείπει'}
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
TY={5:[('\\frac{-1}{(1-\\sin t)^3}','\\frac{1}{(1-\\sin t)^2}'),('$-1/(1-\\sin t)^3$','$1/(1-\\sin t)^2$')],
 6:[('ανακλημένων','εκλιπουσών')],
 10:[('σίγμα EEG','σήμα EEG'),('Η <strong data-end="1968" data-start="1955">θερμότητα</strong> διαδίδεται σαν κύμα.','Η διάδοση της <strong>θερμότητας</strong> περιγράφεται με σειρές ημιτόνων και συνημιτόνων — εκεί τις επινόησε ο Fourier.')],
 11:[('ο «τάξη»','η «τάξη»')],
 13:[('\\textit{Arithmetica Infinitorum}','<i>Arithmetica Infinitorum</i>'),('\\begin{align*}','\\[\\begin{align*}'),('\\end{align*}','\\end{align*}\\]')],
 17:[('3 όροι:','2 όροι:'),('4 όροι:','3 όροι:'),(re.compile(r'<li data-end="\d+" data-start="\d+">\s*<p[^>]*>Είναι θεμέλιο της <strong[^>]*>ανάλυσης Fourier</strong>\.</p>\s*</li>\s*'),'')],
 26:[('έδωσε το όνομά του στον <strong','έδωσε το όνομά του στο <strong')]}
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
TITLE={0: 'Ορθογώνιες Τροχιές (Orthogonal Trajectories): Γεωμετρική και Διαφορική Ερμηνεία', 1: 'Soap Film Between Two Rings – Shape and Stability Limit', 2: 'Taylor Series Explained: School-Level Introduction with Examples', 3: 'Sum of Areas of Rectangles under an Exponential Curve', 4: 'Engineers Are Truly Awesome: A Classic Calculus Meme', 5: 'Second Derivative of Parametric Equations — Quick Guide + Examples', 6: 'Ghosts of Departed Quantities: The Early Criticism and Foundations of Calculus', 7: '📈 Η Ιστορική Εισαγωγή των Συμβόλων dx και dy από τον Leibniz (1675)', 8: '✍️ Οι Σημειογραφίες του Λογισμού: Newton vs. Leibniz vs. Lagrange', 9: '🧠 Ποια είναι η διαφορά ανάμεσα στον Λογισμό και την Πραγματική Ανάλυση;', 10: 'Γιατί οι Μετασχηματισμοί Φουριέ Είναι Τόσο Εντυπωσιακοί; Η Ομορφιά των Κυμάτων και της Ανάλυσης', 11: 'Η Μισή Παράγωγος: Μύθος ή Μαθηματική Πραγματικότητα;', 12: 'Όταν το Όνειρο γίνεται Όριο — Μαθηματική Ψυχανάλυση', 13: 'Ο John Wallis και ο Κρυμμένος Κανόνας των Απειροστών: Από την Παρατήρηση στη Μαθηματική Απόδειξη', 14: 'Τι Είναι το Παραγοντικό του d/dx; Εισαγωγή στις Συναρτήσεις Τελεστών', 15: 'Λογισμός και Μάρκετινγκ: Πώς οι Παράγωγοι και τα Ολοκληρώματα Μετατρέπουν τα Δεδομένα σε Στρατηγική', 16: 'Παράγωγος κλασματικής τάξης π του x^π', 17: 'Η Σειρά Maclaurin της Ημιτονοειδούς Συνάρτησης', 18: 'Ο Απειροστικός Λογισμός (Calculus): Η Μαθηματική Γλώσσα της Αλλαγής και της Κίνησης', 19: 'ΒΙΒΛΙΟ: S. Thompson, M. Gardner -Calculus Made Easy (pdf)', 20: 'Όταν τα Όρια δεν «Συνεργάζονται»: Ένα Παράδειγμα Μη-Αντιμεταθετικότητας 🔄📏', 21: 'Fractional Calculus: Ο Κλασματικός Λογισμός και οι Σύγχρονες Εφαρμογές του', 22: 'Newton vs. Leibniz: Γεωμετρία της Κίνησης ⚔️ Άλγεβρα της Αλλαγής', 23: '📜 Το Θεμελιώδες Θεώρημα του Λογισμού και η Ιστορική Παρέμβαση του Λάιμπνιτς (1686)', 24: 'Ο Μετασχηματισμός Laplace – Η Μαθηματική Κληρονομιά του Laplace', 25: '🧮 Lagrange: Ο Νεαρός Μαθηματικός που Οργάνωσε τις n-οστές Παραγώγους', 26: 'Karl Weierstrass (1815–1897): Ο Πατέρας της Σύγχρονης Ανάλυσης', 27: 'Ακροβατώντας στο Όριο', 28: 'Πρόβλημα από τις εξετάσεις στο Πανεπιστήμιο του Cambridge, το 1890', 29: 'Απόδειξη ανίσωσης με παραγώγους και μέγιστα', 30: '📘 Θεώρημα Πεπλεγμένης Συνάρτησης (ΘΠΣ)', 31: 'Ο Κανόνας της Αλυσίδας για Συναρτήσεις Πολλών Μεταβλητών', 32: 'The Beauty and Power of Calculus', 33: 'Προσέγγιση Στίρλινγκ για το Παραγοντικό', 34: '🧨 Απόδειξη ότι  y = 0 (ή Πώς να Μη Χρησιμοποιείτε τον Κανόνα της Αλυσίδας)', 35: 'Calculus proof of Euler’s Identity', 36: '🎓 Η Ιστορία του Λογισμού: Μια Μαθηματική Περιπέτεια σε Επεισόδια', 37: 'Κανόνας του Leibniz για την n-οστή παράγωγο γινομένου', 38: 'Η Ιστορία του Συμβολισμού της Παραγώγου', 40: '📘 Το Βιβλίο με το Οποίο ο Richard Feynman Έμαθε Μόνος του Απειροστικό Λογισμό', 41: "Derivation of Euler's Formula", 42: 'Harvard\'s "Real Analysis" by Curtis T. McMullen (Fields Medalist, 1998)', 43: 'ΒΙΒΛΙΟ: "Elementary Calculus" by Michael Corral (pdf)', 44: 'Isaac Newton: Ο Νους που Όρισε το Άπειρο', 45: 'Απόδειξη ταυτότητας Euler χωρίς τριγωνομετρία', 46: 'Υπολογισμός ορίου με Taylor', 47: 'Η Λεπτή Γραμμή μεταξύ 1 και Αοριστίας', 48: 'Ο Λογισμός: Η Γλώσσα της Αλλαγής και της Εξήγησης του Σύμπαντος', 49: '10η παράγωγος συνάρτησης'}
D={0: 'Ορθογώνια τροχιά είναι μια καμπύλη που τέμνει κάθετα κάθε μέλος μιας οικογένειας καμπυλών. Η κλίση y′ αντικαθίσταται με −1/y′.', 1: 'Σαπουνόφουσκα ανάμεσα σε δύο ίδιους δακτυλίους ακτίνας r σε απόσταση 2ℓ: ποιο είναι το σχήμα της και ποιος ο μέγιστος λόγος ℓ/r για σταθερή φούσκα;', 2: 'Εισαγωγή σε σχολικό επίπεδο στη σειρά Taylor: προσέγγιση συνάρτησης με πολυώνυμο από τις παραγώγους σε ένα σημείο, με το παράδειγμα του e^x.', 3: 'Άπειρα ορθογώνια πλάτους 1 κάτω από την καμπύλη y = k^(−x). Από το εμβαδόν του 3ου πορτοκαλί, να βρεθεί το άθροισμα των εμβαδών των 10 πρώτων.', 4: 'Ένα κλασικό meme: ένα «κομψό» αλλά λανθασμένο βήμα στον υπολογισμό μιας παραγώγου που καταλήγει στο σωστό αποτέλεσμα για λάθος λόγους.', 5: 'Πρώτη και δεύτερη παράγωγος παραμετρικών εξισώσεων, με το παράδειγμα x = t + cos t, y = sin t, όπου d²y/dx² = 1/(1 − sin t)².', 6: 'Η κριτική του επισκόπου Berkeley στον πρώιμο Λογισμό, τα «φαντάσματα εκλιπουσών ποσοτήτων», και η θεμελίωση μέσω του ορίου τον 19ο αιώνα.', 7: 'Τα σύμβολα dx, dy και dy/dx εισήχθησαν από τον Leibniz και εμφανίζονται για πρώτη φορά σε χειρόγραφό του της 11ης Νοεμβρίου 1675.', 8: 'Οι τρεις σημειογραφίες της παραγώγου: οι τελείες του Newton, τα διαφορικά του Leibniz και οι τόνοι του Lagrange, με τη χρήση και τη φιλοσοφία τους.', 9: 'Ποια είναι η διαφορά ανάμεσα στον Λογισμό και την Πραγματική Ανάλυση; Ο Λογισμός απαντά στο «πώς το κάνω», η Ανάλυση στο «γιατί δουλεύει».', 10: 'Γιατί ο μετασχηματισμός Fourier είναι τόσο εντυπωσιακός: κάθε σήμα ως άθροισμα ημιτονοειδών κυμάτων, αλλαγή βάσης και εφαρμογές από τον ήχο ως την MRI.', 11: 'Η μισή παράγωγος: οι ορισμοί Riemann–Liouville και Caputo, ο τύπος για τη δύναμη x^m και το αποτέλεσμα d^(1/2)x/dx^(1/2) = 2√x/√π.', 12: 'Ένα χιουμοριστικό σκίτσο: αν οι μαθηματικοί πήγαιναν σε ψυχαναλυτή, τα όνειρά τους θα ξεκινούσαν με «για κάθε ε > 0 υπάρχει δ > 0…».', 13: 'Ο κανόνας του John Wallis στο Arithmetica Infinitorum (1656): (0² + 1² + … + n²)/(n²(n + 1)) = 1/3 + 1/(6n), και μια σύγχρονη απόδειξη.', 14: 'Τι σημαίνει το παραγοντικό του τελεστή d/dx; Εισαγωγή στις συναρτήσεις τελεστών, με το παράδειγμα e^(d/dx) f(x) = f(x + 1).', 15: 'Πώς οι παράγωγοι, τα ολοκληρώματα και η βελτιστοποίηση βοηθούν στο μάρκετινγκ, με απλά αριθμητικά παραδείγματα επισκεψιμότητας και κόστους.', 16: 'Η κλασματική παράγωγος τάξης π της συνάρτησης x^π με τον ορισμό Riemann–Liouville ισούται με Γ(π + 1).', 17: 'Η σειρά Maclaurin της sin x = x − x³/3! + x⁵/5! − …: παράγωγοι στο 0, πολυωνυμικές προσεγγίσεις και η σημασία τους.', 18: 'Εισαγωγή στον Απειροστικό Λογισμό: όρια, παράγωγοι, ολοκληρώματα, βασικοί κανόνες παραγώγισης και εφαρμογές όπως μήκος καμπύλης και όγκος.', 19: 'Το κλασικό βιβλίο Calculus Made Easy των S. Thompson και M. Gardner, σε αρχείο PDF.', 20: 'Όταν η σειρά των ορίων αλλάζει το αποτέλεσμα: για το n/(m + n) τα διαδοχικά όρια ως προς m και n δίνουν 0 ή 1 ανάλογα με τη σειρά.', 21: 'Ο κλασματικός λογισμός: από την ερώτηση του l’Hôpital στον Leibniz το 1695 για την παράγωγο τάξης 1/2 στις σύγχρονες εφαρμογές του.', 22: 'Newton και Leibniz: δύο διαφορετικά οράματα για τον Λογισμό, η γεωμετρία της κίνησης απέναντι στην άλγεβρα των συμβόλων.', 23: 'Το 1686 ο Leibniz δημοσιεύει στο Acta Eruditorum τις ιδέες του για το Θεμελιώδες Θεώρημα του Λογισμού και καθιερώνει το σύμβολο ∫.', 24: 'Ο μετασχηματισμός Laplace ως μαθηματική κληρονομιά του Pierre Simon Laplace: ορισμός και γιατί απλοποιεί τις διαφορικές εξισώσεις.', 25: 'Ο τύπος για την n-οστή παράγωγο γινομένου δύο συναρτήσεων και το πρώτο μαθηματικό έργο του 18χρονου Lagrange το 1754.', 26: 'Ο Karl Weierstrass (1815–1897), πατέρας της σύγχρονης Ανάλυσης: σπουδές, καθηγητής στο Βερολίνο και η αυστηροποίηση της ανάλυσης.', 27: 'Να υπολογιστεί το όριο του αθροίσματος Σ √(n² − k²)/n² για k από 1 έως n, όταν n → ∞.', 28: 'Ένα πρόβλημα Λογισμού από τις εξετάσεις του Πανεπιστημίου του Cambridge το 1890, σε εικόνα.', 29: 'Αν f: ℝ → ℝ είναι παραγωγίσιμη με μέγιστο |f(x)| = M, να αποδειχθεί ότι ∫(|f′(x)|² + |f(x)|²)dx ≥ 2M² σε όλο το ℝ.', 30: 'Το Θεώρημα Πεπλεγμένης Συνάρτησης σε δύο μεταβλητές: προϋποθέσεις, ύπαρξη και μοναδικότητα της y = y(x) και ο τύπος της παραγώγου της.', 31: 'Ο κανόνας της αλυσίδας για συναρτήσεις πολλών μεταβλητών με ένα χρωματιστό διάγραμμα διαδρομών από το x στο f μέσω των g₁ και g₂.', 32: 'Η ομορφιά και η δύναμη του Απειροστικού Λογισμού σε μια εικόνα.', 33: 'Το όριο του eⁿ n!/(nⁿ√n) είναι √(2π): σύντομη εξήγηση μέσω του τύπου του Stirling για το παραγοντικό.', 34: 'Μια ψευδο-απόδειξη ότι y = 0 με λανθασμένη χρήση του κανόνα της αλυσίδας σε αλλαγή μεταβλητών. Πού βρίσκεται το λάθος;', 35: 'Απόδειξη της ταυτότητας του Euler με εργαλεία του Απειροστικού Λογισμού, σε εικόνα.', 36: 'Η ιστορία του Λογισμού σε επεισόδια: ο Αρχιμήδης, η μέθοδος της εξάντλησης και το εμβαδόν κάτω από την παραβολή y = 1 − x², ίσο με 4/3.', 37: 'Ο κανόνας του Leibniz για την n-οστή παράγωγο γινομένου δύο συναρτήσεων, με διωνυμικούς συντελεστές και το παράδειγμα για n = 2.', 38: 'Η ιστορία του συμβολισμού της παραγώγου: το df/dx του Leibniz (1675) και το f′(x) του Lagrange περίπου 95 χρόνια αργότερα.', 40: 'Το βιβλίο Calculus for the Practical Man του J. E. Thompson, με το οποίο ο Richard Feynman έμαθε μόνος του Απειροστικό Λογισμό ως έφηβος.', 41: 'Μια απόδειξη του τύπου του Euler e^(iθ) = cos θ + i sin θ, σε εικόνα.', 42: 'Οι σημειώσεις Real Analysis του Curtis T. McMullen από το Harvard, κάτοχου του μεταλλίου Fields το 1998.', 43: 'Το βιβλίο Elementary Calculus του Michael Corral, σε αρχείο PDF.', 44: 'Ο Isaac Newton: τα χρόνια της πανώλης 1665–1666, τα Principia του 1687 και η έννοια του ορίου στο έργο του.', 45: 'Απόδειξη της ταυτότητας του Euler χωρίς τριγωνομετρία, σε εικόνα.', 46: 'Υπολογισμός ενός ορίου με τη βοήθεια αναπτυγμάτων Taylor, σε εικόνα.', 47: 'Η λεπτή γραμμή ανάμεσα στο 1 και την απροσδιοριστία: η αλήθεια πίσω από τις μηδενικές δυνάμεις, σε εικόνα.', 48: 'Ο Λογισμός ως γλώσσα της αλλαγής: από τον Αρχιμήδη και τους Newton, Leibniz στη σημερινή περιγραφή του σύμπαντος.', 49: 'Ποια είναι η 10η παράγωγος της συνάρτησης f(x) = 2^x · e^x; Μια σύντομη άσκηση παραγώγισης.'}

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
