"""c46: Μαθηματικά κατεύθυνσης Γ Λυκείου 9/2011–5/2012. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={5:'νεκρό κύριο περιεχόμενο: τα τρία PDF με τα θέματα της ΕΜΕ στο hms.gr δεν υπάρχουν (404)',
 7:'νεκρό κύριο περιεχόμενο: ο ιστότοπος mathpi.pblogs.gr δεν υπάρχει πια (όλα τα διαγωνίσματα)',
 19:'ανεπιβεβαίωτο κύριο περιεχόμενο: όλα τα PDF στο math-cy.com επιστρέφουν 403 (και στον browser)',
 20:'ανεπιβεβαίωτο κύριο περιεχόμενο: όλα τα PDF στο math-cy.com επιστρέφουν 403 (και στον browser)',
 33:'νεκρό κύριο περιεχόμενο: μόνο ένα παλιό βίντεο του Blogger (BLOG_video) που δεν προβάλλεται πια',
 45:'νεκρό κύριο περιεχόμενο: το κουίζ στο 5lyk-nikaias.att.sch.gr δεν υπάρχει (404)'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'8049941982277213199':'νεότερο διπλότυπο (c45#25, «cos x ≤ sin x/x ≤ 1/cos x») της 2012/02/blog-post_3786.html (c46#28): ίδια ανισότητα και ίδιο γράφημα'}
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
ST={0:P0('Ερωτήσεις «Σωστό ή Λάθος» για την ύπαρξη και το πεδίο ορισμού της παραγώγου και τη σχέση της με τη συνέχεια.'),
 1:P0('Οι δωρεάν σημειώσεις του Paul Dawkins (Lamar University) στα μαθηματικά, στα αγγλικά.'),
 2:PDFI('Σημειώσεις στον διαφορικό λογισμό των Δ. Αργυράκη και Γ. Θ. Κουτσανδρέα'),
 3:P0('Για τρεις φορές παραγωγίσιμη $f$: μια ταυτότητα με τιμές της $f$ και την $f\'\'\'(ξ)$.'),
 4:P0('Οι εκδόσεις του ΚΕΕ για τα Μαθηματικά της Γ΄ Λυκείου, σε αρχεία PDF.'),
 6:PDFI('Το θεώρημα Rolle από το βιβλίο του Π. Μωραΐτη «Μαθηματικά Κατεύθυνσης»'),
 8:P0('Η σύνθεση συναρτήσεων σε ένα σχήμα.'),
 9:P0('Το 4ο θέμα των επαναληπτικών Πανελλαδικών 2007, το μοναδικό ως τότε από τους μιγαδικούς.'),
 10:PDFI('Επαναληπτικά θέματα στα Μαθηματικά κατεύθυνσης της Γ΄ Λυκείου (2012)'),
 11:PDFI('Μια συλλογή ασκήσεων στα Μαθηματικά κατεύθυνσης της Γ΄ Λυκείου'),
 12:P0('Η γεωμετρική σημασία της δεύτερης παραγώγου: κυρτότητα και σημεία καμπής.'),
 13:P0('Ο ορισμός της συνέχειας με $ε$ και $δ$.'),
 14:P0('Αν $a=\\cos a$, πόση είναι η παράγωγος της οκταπλής σύνθεσης του συνημιτόνου στο $a$;'),
 15:P0('Τα θέματα των επαναληπτικών Πανελλαδικών 2003–2011 στα Μαθηματικά, σε αρχεία PDF.'),
 16:P0('Το θεώρημα Bolzano σε μια εικόνα.'),
 17:PDFI('Προτεινόμενα θέματα 2012 στα Μαθηματικά κατεύθυνσης'),
 18:P0('Να βρεθεί το όριο $\\lim_{n\\to\\infty}\\sum_{k=1}^{n}\\frac{1}{\\sqrt{n^2+k^2}}$ (Putnam 1941).'),
 21:P0('Τέσσερα δοχεία γεμίζουν με νερό: πότε το ύψος του νερού είναι συνεχής και πότε παραγωγίσιμη συνάρτηση;'),
 22:P0('Είναι η $f(x)=x^2\\sin\\frac1x$ ($f(0)=0$) παραγωγίσιμη στο 0; Οι κανόνες δίνουν $f\'(x)=2x\\sin\\frac1x-\\cos\\frac1x$, που δεν ορίζεται στο 0. Τι συμβαίνει;'),
 23:PDFI('Ερωτήσεις «Σωστό ή Λάθος» σε όλη την ύλη της Γ΄ Λυκείου, με τις απαντήσεις'),
 24:P0('Πώς τοποθετούμε το πανί ενός ιστιοφόρου για τη μέγιστη εκμετάλλευση του ανέμου.'),
 25:P0('Η εφαπτομένη καμπύλης: παραδείγματα που ξεπερνούν την εικόνα της εφαπτομένης του κύκλου.'),
 26:P0('Θεωρία και ασκήσεις στα Μαθηματικά κατεύθυνσης του Άρη Νικολαΐδη, σε αρχεία PDF και Word.'),
 27:P0('Διαγωνίσματα στα Μαθηματικά κατεύθυνσης του Άρη Νικολαΐδη, με απαντήσεις.'),
 28:P0('Το όριο $\\lim_{x\\to0}\\frac{\\sin x}{x}=1$ και η ανισότητα $\\cos x\\le\\frac{\\sin x}{x}\\le\\frac{1}{\\cos x}$.'),
 29:P0('Ένα συνηθισμένο λάθος στην παράγωγο συναρτήσεων της μορφής $[φ(x)]^{g(x)}$.'),
 30:P0('Δώδεκα θέματα προετοιμασίας για τις Πανελλαδικές εξετάσεις.'),
 31:P0('Η απόδειξη του κριτηρίου παρεμβολής.'),
 32:P0('Η απόδειξη ότι δεν υπάρχει το $\\lim_{x\\to0}\\sin\\frac1x$.'),
 34:P0('Μια συναρτησιακή εξίσωση τριών μεταβλητών.'),
 35:P0('Η πρόσθεση μιγαδικού ως παράλληλη μεταφορά στο μιγαδικό επίπεδο.'),
 36:P0('Πολλαπλασιασμός μιγαδικού με δυνάμεις του $i$ και με πραγματικούς αριθμούς, γεωμετρικά.'),
 37:P0('Θέματα προσομοίωσης Πανελλαδικών (2010) στις συναρτήσεις, τα όρια και τη συνέχεια.'),
 39:P0('Το θέμα Γ των επαναληπτικών Πανελλαδικών 2011: ρυθμός μεταβολής, εφαπτομένη και εμβαδόν.'),
 41:P0('Ποιο πολυώνυμο είναι παλινδρομικό μαζί με την παράγωγό του;'),
 42:P0('Ολοκλήρωση συνάρτησης πολλαπλού τύπου και αντίστροφης συνάρτησης, με παραδείγματα.'),
 43:P0('Η απροσδιόριστη μορφή $\\infty\\cdot0$: το όριο μπορεί να είναι 0, $+\\infty$ ή πραγματικός αριθμός.'),
 44:P0('Τρία προβλήματα ελαχίστου που λύνονται γεωμετρικά, χωρίς παραγώγους.'),
 46:PDFI('Τρεις απλές ασκήσεις κοσμολογίας με τη Φυσική και τα Μαθηματικά της Γ΄ Λυκείου'),
 47:P0('Ποιος είναι ο μεγαλύτερος από τους αριθμούς $1,\\sqrt2,\\sqrt[3]3,\\dots,\\sqrt[n]n,\\dots$;'),
 48:P0('Αν υπάρχει η $f\'(ξ)$, η $f$ είναι συνεχής στο $ξ$· το αντίστροφο δεν ισχύει.'),
 49:P0('Πού τέμνονται οι γραφικές παραστάσεις μιας συνάρτησης και της αντίστροφής της;')}
FULL={}
PRE={30:RX(r'http://eisatopon\.blogspot\.com/','https://www.eisatopon.gr/'),
 1:CH(RX(r'http://tutorial\.math\.lamar\.edu/download\.aspx','https://tutorial.math.lamar.edu/'),RX(r'http://tutorial\.math\.lamar\.edu/pdf/(Alg|CalcI|CalcII|CalcIII)/\1_Complete\.pdf',r'https://tutorial.math.lamar.edu/Classes/\1/\1.aspx'),UNW('pdf/LinAlg/LinAlg_Complete.pdf')),
 2:RX(r'<div class="separator" style="clear: both; text-align: left;">Δείτε επίσης:</div>.*?</h3></div>',''),
 26:RX(r'<a _hospital\.doc\'="" href="http://users\.sch\.gr/orani/askiseis/askiseis/analysi_c/de_l">','<a href="http://users.sch.gr/orani/askiseis/askiseis/analysi_c/de_l\'_hospital.doc">'),
 **{k:RX(r'https?://(?:www\.)?box\.com/(?:s|shared)/([a-z0-9]+)',r'https://app.box.com/s/\1') for k in (2,6,10,11,15,17,23)}}
PRE[2]=CH(RX(r'<div class="separator" style="clear: both; text-align: left;">Δείτε επίσης:</div>.*?</h3></div>',''),RX(r'https?://(?:www\.)?box\.com/(?:s|shared)/([a-z0-9]+)',r'https://app.box.com/s/\1'))
FIMG={3:{0:'<div style="text-align: center;">$\\displaystyle f\\left(\\tfrac{a+2b}{3}\\right)+f\\left(\\tfrac{b+2c}{3}\\right)+f\\left(\\tfrac{c+2a}{3}\\right)-f\\left(\\tfrac{2a+b}{3}\\right)-f\\left(\\tfrac{2b+c}{3}\\right)-f\\left(\\tfrac{2c+a}{3}\\right)=\\frac{1}{27}(a-b)(b-c)(c-a)f\'\'\'(ξ)$</div>'},
 18:{0:'<div style="text-align: center;">$\\displaystyle\\lim_{n\\to\\infty}\\left(\\frac{1}{\\sqrt{n^2+1^2}}+\\frac{1}{\\sqrt{n^2+2^2}}+\\frac{1}{\\sqrt{n^2+3^2}}+\\dots+\\frac{1}{\\sqrt{n^2+n^2}}\\right)$</div>'},
 25:{1:'<div style="text-align: center;">$g(x)=\\begin{cases}x^2, &amp; x\\le0\\\\ 0, &amp; x&gt;0\\end{cases}$</div>'},
 28:{0:'<div style="text-align: center;">$\\displaystyle\\lim_{x\\to0}\\frac{\\sin x}{x}=1$</div>',1:'<div style="text-align: center;">$\\displaystyle\\cos x\\le\\frac{\\sin x}{x}\\le\\frac{1}{\\cos x},\\quad 0&lt;|x|&lt;\\frac{\\pi}{2}$</div>'},
 43:{0:'<div style="text-align: center;">$\\displaystyle\\lim_{x\\to+\\infty}\\left(x\\cdot e^{-x}\\right)=0$</div>\n<div style="text-align: justify;">και</div>\n<div style="text-align: center;">$\\displaystyle\\lim_{x\\to+\\infty}\\left(e^{x}\\cdot\\frac{1}{x+\\ln x}\\right)=+\\infty$</div>\n<div style="text-align: justify;">ενώ</div>\n<div style="text-align: center;">$\\displaystyle\\lim_{x\\to1}\\left[(1-x)\\cdot εφ\\frac{\\pi x}{2}\\right]=\\frac{2}{\\pi}$.</div>'},
 47:{0:'<div style="text-align: center;">$1,\\ \\sqrt{2},\\ \\sqrt[3]{3},\\ \\sqrt[4]{4},\\ \\sqrt[5]{5},\\ \\dots,\\ \\sqrt[n]{n},\\ \\dots$</div>'}}
TY={14:[('f(x) = cos(cos(cos(cos(cos(cos(cos(cos x))))))).&nbsp;','$f(x) = \\cos(\\cos(\\cos(\\cos(\\cos(\\cos(\\cos(\\cos x)))))))$.'),('<b>a = cosa</b>','$a = \\cos a$'),('τιμή f΄(a), συναρτήσει του a.','τιμή $f\'(a)$, συναρτήσει του $a$.')],
 16:[('<b>f(a)f(b)&lt;0</b>','$f(α)f(β)&lt;0$'),('μία συνάρτηση είναι','μία συνάρτηση $f$ είναι'),('στο στο ανοικτό διάστημα (a, b)','στο ανοικτό διάστημα $(α, β)$'),('<b> f(x) = 0</b>',' $f(x) = 0$'),('διάστημα [α, β]','διάστημα $[α, β]$')],
 34:[('<b>f(f(x)+f(y)+f(z)) = f(f(x)−f(y)) + f(2xy+f(z)) + 2f(xz−yz)</b>','<div style="text-align: center;">$f(f(x)+f(y)+f(z)) = f(f(x)-f(y)) + f(2xy+f(z)) + 2f(xz-yz)$</div>'),('για κάθε x, y, z ∊ R.','για κάθε $x, y, z \\in \\mathbb{R}$.')]}
GL=[('Nα ','Να '),('Toυ ','Του '),('Tου ','Του '),('Tων ','Των '),('Tα ','Τα '),('Kάντε','Κάντε'),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),('′′′',"'''"),('′′',"''"),('′',"'"),('◦','\\circ '),
    ('\\Re','\\mathbb{R}'),('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/'),('http://eisatopon.blogspot.gr/','https://www.eisatopon.gr/'),('\\mathbb R','\\mathbb{R}'),('\\rightarrow{R}','\\rightarrow\\mathbb{R}'),('\\in{R}','\\in\\mathbb{R}'),('\\mathbf{R}','\\mathbb{R}'),('Kι όμως','Κι όμως')]
def _comp(f):
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(f(c))))))) if f else (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(c))))))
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
TITLE={0: '📈 Παράγωγος συνάρτησης: Ερωτήσεις Σωστό - Λάθος', 1: '📚 Δωρεάν σημειώσεις μαθηματικών στα αγγλικά (Paul Dawkins)', 2: '📚 Διαφορικός Λογισμός: σημειώσεις των Δ. Αργυράκη - Γ. Θ. Κουτσανδρέα (PDF)', 3: '📈 Ανάλυση: Τρεις φορές παραγωγίσιμη', 4: '📚 Εκδόσεις ΚΕΕ για τη Γ΄ Λυκείου (Ι)', 6: '📚 Θεώρημα Rolle: από το βιβλίο του Π. Μωραΐτη (PDF)', 8: '📈 Ανάλυση: Σύνθεση συναρτήσεων', 9: '📈 Ανάλυση: Μιγαδικοί αριθμοί: 4ο Θέμα', 10: '📈 Γ΄ Λυκείου: Επαναληπτικά θέματα στα Μαθηματικά κατεύθυνσης - 2012', 11: '📈 Γ΄ Λυκείου: Μία συλλογή ασκήσεων στα Μαθηματικά κατεύθυνσης', 12: '📈 Η Γεωμετρική σημασία της δεύτερης παραγώγου', 13: '📈 Εψιλοντικός ορισμός συνέχειας συνάρτησης', 14: '📈 Ανάλυση: Cos - σύνθεση', 15: "📈 Γ' Λυκείου - Επαναληπτικές εξετάσεις στα Μαθηματικά", 16: '📈 Ανάλυση: Θεώρημα Bolzano', 17: '📈 Μαθηματικά κατεύθυνσης Γ΄ Λυκείου: Προτεινόμενα θέματα 2012', 18: '📈 Ανάλυση: Όριο - 1', 21: '📈 Συνεχής και παραγωγίσιμη: τέσσερα δοχεία νερού', 22: '📈 Ανάλυση: Παραγωγίσιμη ή όχι; (x² sin(1/x))', 23: '📈 Μαθηματικά κατεύθυνσης Γ΄ Λυκείου: Ερωτήσεις Σωστό - Λάθος', 24: '📈 Ανάλυση: Για ..... ιστιοπλόους της Γ Λυκείου', 25: '📈 Ανάλυση: Εφαπτομένη καμπύλης (ΙV)', 26: '📚 Μαθηματικά κατεύθυνσης Γ΄ Λυκείου: Θεωρία και ασκήσεις (Άρης Νικολαΐδης)', 27: '📈 Γ Λυκείου: Διαγωνίσματα στα Μαθηματικά κατεύθυνσης', 28: '📈 Ανάλυση: Τριγωνομετρικά όρια (Ι)', 29: '📈 Παράγωγος: Κι όμως… δεν είναι έτσι! (περιοδικό «Ευκλείδης»)', 30: '📝 Μαθηματικά κατεύθυνσης Γ΄ Λυκείου: Προετοιμάζομαι για τις Πανελλαδικές', 31: '📈 Ανάλυση: Κριτήριο παρεμβολής - Απόδειξη', 32: '📈 Ανάλυση: Δεν υπάρχει το όριο', 34: '📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 14', 35: '📈 Ανάλυση: Παράλληλη μεταφορά', 36: '📈 Εικόνες μιγαδικών: Πολλαπλασιασμός ενός μιγαδικού z με δυνάμεις του i', 37: '📝 Προσομοίωση Πανελλαδικών εξετάσεων (2010)', 38: '📈 Γινόμενο μιγαδικών: μέτρα και ορίσματα στο επίπεδο', 39: '📈 Ρυθμός μεταβολής: Θέμα Γ επαναληπτικών Πανελλαδικών 2011', 40: '📈 Συναρτησιακή εξίσωση τεσσάρων μεταβλητών: βρείτε τη f', 41: '🧮 Άλγεβρα: Παλινδρομικά πολυώνυμα', 42: '∫ Ολοκλήρωση συνάρτησης πολλαπλού τύπου και αντίστροφης συνάρτησης', 43: '📈 Η απροσδιόριστη μορφή ∞·0 στα όρια', 44: '📈 Ερωτήσεις κρίσης - Κρυμμένα λάθη (ΙΙ)', 46: '📚 Τρεις ασκήσεις κοσμολογίας (PDF)', 47: '📈 Ποιος είναι ο μεγαλύτερος αριθμός;', 48: '📈 Παραγωγισιμότητα και συνέχεια', 49: '📈 Σημεία τομής συνάρτησης και αντίστροφης'}
D={0: 'Ερωτήσεις «Σωστό ή Λάθος» για την ύπαρξη και το πεδίο ορισμού της παραγώγου και για τη σχέση παραγωγισιμότητας και συνέχειας.', 1: 'Οι δωρεάν σημειώσεις του Paul Dawkins (Lamar University) σε άλγεβρα και απειροστικό λογισμό, στα αγγλικά, με συμβουλές μελέτης.', 2: 'Σημειώσεις στον διαφορικό λογισμό για τη Γ΄ Λυκείου των Δ. Αργυράκη και Γ. Θ. Κουτσανδρέα, σε αρχείο PDF.', 3: 'Αν η f είναι τρεις φορές παραγωγίσιμη, υπάρχει ξ ώστε μια παράσταση με τιμές της f να ισούται με (1/27)(a − b)(b − c)(c − a)f‴(ξ).', 4: 'Οι εκδόσεις του Κέντρου Εκπαιδευτικής Έρευνας (ΚΕΕ) για τα Μαθηματικά Γενικής Παιδείας και κατεύθυνσης της Γ΄ Λυκείου.', 6: 'Το θεώρημα Rolle και οι εφαρμογές του, από το βιβλίο του Π. Μωραΐτη «Μαθηματικά Κατεύθυνσης», σε αρχείο PDF.', 8: 'Η σύνθεση δύο συναρτήσεων f: A → B και g: B → C σε ένα παραστατικό σχήμα με βέλη.', 9: 'Το 4ο θέμα των επαναληπτικών Πανελλαδικών 2007 από τους μιγαδικούς: z₂ − z₁ = 1, γεωμετρικός τόπος και μια ταυτότητα με δυνάμεις.', 10: 'Λυμένα επαναληπτικά θέματα στα Μαθηματικά κατεύθυνσης της Γ΄ Λυκείου (2012), των Ι. Μήταλα και Α. Δρούγα, σε αρχείο PDF.', 11: 'Μια συλλογή ασκήσεων στα Μαθηματικά κατεύθυνσης της Γ΄ Λυκείου από ομάδα εργασίας του mathematica.gr, σε αρχείο PDF.', 12: 'Η γεωμετρική σημασία της δεύτερης παραγώγου: θέση της καμπύλης ως προς την εφαπτομένη, κυρτότητα και σημεία καμπής.', 13: 'Ο ορισμός της συνέχειας μιας συνάρτησης στο x₀ με όρια και ο ισοδύναμος εψιλοντικός ορισμός με ε και δ, σε μια εικόνα.', 14: 'Αν a = cos a, να βρεθεί η παράγωγος στο a της f(x) = cos(cos(…cos x…)) με οκτώ συνημίτονα (HMMT 2004).', 15: 'Όλα τα θέματα των επαναληπτικών Πανελλαδικών 2003–2011 στα Μαθηματικά κατεύθυνσης και Γενικής Παιδείας, σε αρχεία PDF.', 16: 'Το θεώρημα Bolzano: αν η f είναι συνεχής στο [α, β] και f(α)f(β) < 0, η εξίσωση f(x) = 0 έχει ρίζα στο (α, β).', 17: 'Προτεινόμενα θέματα 2012 στα Μαθηματικά κατεύθυνσης της Γ΄ Λυκείου, σε αρχείο PDF.', 18: 'Να βρεθεί το όριο του αθροίσματος 1/√(n² + 1²) + 1/√(n² + 2²) + … + 1/√(n² + n²) όταν n → ∞ (Putnam 1941).', 21: 'Τέσσερα δοχεία ύψους 10 cm γεμίζουν με νερό με σταθερό ρυθμό. Ποια συνάρτηση ύψους είναι συνεχής και ποια παραγωγίσιμη;', 22: 'Είναι η f(x) = x² sin(1/x), f(0) = 0 παραγωγίσιμη στο 0, αφού οι κανόνες παραγώγισης δίνουν έκφραση που δεν ορίζεται στο 0;', 23: 'Ερωτήσεις «Σωστό ή Λάθος» σε όλη την ύλη των Μαθηματικών κατεύθυνσης της Γ΄ Λυκείου (Β. Παπαδάκης), με τις απαντήσεις.', 24: 'Πώς πρέπει να τοποθετηθεί το πανί ενός ιστιοφόρου ώστε να εκμεταλλευτούμε στο μέγιστο την ενέργεια του ανέμου;', 25: 'Η εφαπτομένη καμπύλης: παραδείγματα, όπως η y = x³ στο O, που δείχνουν ότι η εφαπτομένη μπορεί να διαπερνά την καμπύλη.', 26: 'Σημειώσεις θεωρίας και ασκήσεις του Άρη Νικολαΐδη για τα Μαθηματικά κατεύθυνσης: μιγαδικοί, όρια, παράγωγοι, ολοκληρώματα.', 27: 'Διαγωνίσματα του Άρη Νικολαΐδη στα Μαθηματικά κατεύθυνσης της Γ΄ Λυκείου: μιγαδικοί, όρια, συνέχεια και θεωρία, με απαντήσεις.', 28: 'Το όριο sin x/x → 1 όταν x → 0 και η ανισότητα cos x ≤ sin x/x ≤ 1/cos x, με τη γραφική παράσταση των τριών συναρτήσεων.', 29: 'Ένα λάθος που επαναλαμβάνεται στα βιβλία για την παράγωγο της f(x) = [φ(x)]^g(x), από το περιοδικό «Ευκλείδης».', 30: 'Δώδεκα θέματα προετοιμασίας για τις Πανελλαδικές εξετάσεις στα Μαθηματικά κατεύθυνσης της Γ΄ Λυκείου.', 31: 'Η απόδειξη του κριτηρίου παρεμβολής: αν f ≤ h ≤ g κοντά στο x₀ και lim f = lim g = a, τότε lim h = a.', 32: 'Η απόδειξη ότι δεν υπάρχει το όριο της sin(1/x) όταν x → 0, με δύο ακολουθίες που τείνουν στο 0.', 34: 'Να βρεθούν όλες οι πραγματικές συναρτήσεις f με f(f(x) + f(y) + f(z)) = f(f(x) − f(y)) + f(2xy + f(z)) + 2f(xz − yz).', 35: 'Η πρόσθεση ενός μιγαδικού z με πραγματικό ή φανταστικό αριθμό ως παράλληλη μεταφορά στο μιγαδικό επίπεδο.', 36: 'Γεωμετρικά: ο πολλαπλασιασμός ενός μιγαδικού z με τις δυνάμεις του i είναι στροφή, και τα πραγματικά πολλαπλάσιά του.', 37: 'Θέματα προσομοίωσης των Πανελλαδικών στα Μαθηματικά κατεύθυνσης (2010) στις συναρτήσεις, τα όρια και τη συνέχεια.', 38: 'Στο μιγαδικό επίπεδο, στον πολλαπλασιασμό πολλαπλασιάζουμε τα μέτρα και προσθέτουμε τα ορίσματα: zw = rs(cos(θ + φ) + i sin(θ + φ)).', 39: 'Το θέμα Γ των επαναληπτικών Πανελλαδικών 2011: κινητό στην y = √x, οπτική επαφή, ρυθμός μεταβολής και εμβαδόν.', 40: 'Να βρεθούν οι f: (0, ∞) → (0, ∞) με (f(w)² + f(x)²)/(f(y²) + f(z²)) = (w² + x²)/(y² + z²) όταν wx = yz, με λύση.', 41: 'Ένα πολυώνυμο λέγεται παλινδρομικό αν οι συντελεστές του είναι συμμετρικοί. Ποιο πολυώνυμο είναι παλινδρομικό μαζί με την παράγωγό του;', 42: 'Ολοκλήρωση συνάρτησης πολλαπλού τύπου με τον τύπο του Chasles και ολοκλήρωση αντίστροφης συνάρτησης, με παραδείγματα.', 43: 'Η απροσδιόριστη μορφή ∞·0 μπορεί να δώσει 0, +∞ ή πραγματικό αριθμό: τρία παραδείγματα ορίων.', 44: 'Τρία προβλήματα ελαχίστου, σε ημικύκλιο, ευθεία και γωνία, που λύνονται γεωμετρικά χωρίς παραγώγους.', 46: 'Τρεις απλές ασκήσεις κοσμολογίας που λύνονται με τη Φυσική και τα Μαθηματικά της Γ΄ Λυκείου, σε αρχείο PDF.', 47: 'Χωρίς υπολογιστή, να βρεθεί ο μεγαλύτερος από τους αριθμούς 1, √2, ∛3, ∜4, …, ⁿ√n, … (απάντηση: ο ∛3).', 48: 'Αν υπάρχει η f′(ξ), τότε η f είναι συνεχής στο ξ. Το αντίστροφο δεν ισχύει: η |x| και η συνάρτηση Weierstrass.', 49: 'Πού βρίσκονται τα κοινά σημεία της γραφικής παράστασης μιας συνάρτησης και της αντίστροφής της; Όχι πάντα πάνω στην y = x.'}

BLK=re.compile(r'<div[^>]*>\s*(?:<a [^>]*>)?\s*<img[^>]*>\s*(?:</a>)?\s*</div>')
UMI={cp:chr(ord('a')+cp-0x1D44E) for cp in range(0x1D44E,0x1D468)}|{0x1D455:'h'}|{cp:chr(ord('A')+cp-0x1D434) for cp in range(0x1D434,0x1D44E)}|{0x1D6ED:'M',0x1D6E2:'A'}|{cp:chr(ord('0')+cp-0x1D7CE) for cp in range(0x1D7CE,0x1D7D8)}|{cp:chr(ord('a')+cp-0x1D482) for cp in range(0x1D482,0x1D49C)}|{cp:chr(ord('A')+cp-0x1D468) for cp in range(0x1D468,0x1D482)}|{cp:chr(ord('a')+cp-0x1D41A) for cp in range(0x1D41A,0x1D434)}
out={};SZ={}
for k,p in enumerate(ids):
    if k in SKIP: continue
    j=json.load(open(p+'.json'));c=j['content']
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
