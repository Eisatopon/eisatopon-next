"""o2: Ολοκληρώματα 7/2025–1/2026. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={4:'DUP νεότερο (2026-01-20) του #7 6189177684900984354 (2025-12-06): ίδιο κουίζ «ονόμασε τα 3 θεωρήματα του διανυσματικού λογισμού», με σκουπίδι «aaaaaaaaaaa» στην αρχή'}
DRAFT={10:'«Γενίκευση της μεθόδου των δίσκων»: η ακτίνα δίνεται ως |ax+bf(x)+c|/√(a²+b²) για άξονα ax+by=c (λάθος πρόσημο), το «λάθος» dh είναι στην πραγματικότητα σωστό όταν ο άξονας περνά από την αρχή, και ο «σωστός» τύπος κελυφών με πάχος ds είναι ασαφής/λανθασμένος· θέλει πλήρη αναγραφή'}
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
ST={}
FULL={}
PRE={29:ADD('\\int\\Big(\\sin x\\,\\sin(\\sin x)\\,\\sin(\\cos x)+\\cos x\\,\\cos(\\sin x)\\,\\cos(\\cos x)\\Big)\\,dx'),
 32:ADD('\\int\\frac{\\cos^4 x-1}{\\sin^8 x}\\,dx'),
 36:ADD('\\int_0^{2\\pi}\\left|\\sin x+\\frac12\\right|\\,dx'),
 41:ADD('\\int_0^{1/2025}\\left(\\sum_{k=1}^{\\infty}\\frac{(2025x)^k e^{-2025x}}{k!}\\right)dx'),
 49:ADD('\\int\\sqrt[3/1]{x\\sqrt[4/2]{x\\sqrt[5/3]{x\\sqrt[6/4]{x\\cdots}}}}\\,dx')}
FIMG={}
TY={7:[('ένα <strong>ολόγραμμα</strong> (γραμμικό ή επιφανειακό ολοκλήρωμα)','ένα <strong>επικαμπύλιο ή επιεπιφάνειο ολοκλήρωμα</strong>'),('κυκλοθετικό ολοκλήρωμα με στροβιλισμό','επικαμπύλιο ολοκλήρωμα σε κλειστή καμπύλη με τον στροβιλισμό')],
 12:[('\\text{f²(x) }dx','f^2(x)\\,dx')],
 14:[('\\frac{t^{x-1}}{(1+t)^{x+y}}\\)','\\frac{t^{x-1}}{(1+t)^{x+y}}\\,dt\\)')],
 18:[('{R}^{2}','\\mathbb{R}^{2}')],
 19:[('τότε κάθε φέτα έχει <strong data-end="334" data-start="321">ίσο μήκος</strong> κρούστας (αν πρόκειται για δισδιάστατη τομή) ή <strong data-end="396" data-start="382">ίσο εμβαδό</strong> κρούστας (αν θεωρήσουμε τρισδιάστατη φέτα).','τότε κάθε φέτα έχει <strong>ίσο εμβαδόν</strong> κρούστας (σε μια επίπεδη τομή, όμως, τα μήκη κρούστας δεν είναι ίσα).')],
 20:[('του μαθηματικού ανάλυσης','της μαθηματικής ανάλυσης'),
     ('για το οποίο έχουμε \\(f(0) = 0\\)&nbsp;και \\(f(\\infty) = 0\\)&nbsp;(λόγω της μέσης τιμής).<br data-end="1699" data-start="1696" />\nΗ ταυτότητα του Frullani δίνει:</p><p>\n\\[I=(f(0)-f(\\infty ))\\cdot \\ln (\\frac{b}{a})=0\\]','για το οποίο \\(f(0) = 0\\), αλλά το όριο \\(f(\\infty)\\) <strong>δεν υπάρχει</strong>, οπότε ο τύπος του Frullani δεν εφαρμόζεται άμεσα. Χρησιμοποιούμε όμως το ολοκλήρωμα Dirichlet \\(\\int_0^{\\infty}\\frac{\\sin(kx)}{x}\\,dx=\\frac{\\pi}{2}\\) για κάθε \\(k&gt;0\\):</p><p>\n\\[I=\\frac{\\pi}{2}-\\frac{\\pi}{2}=0\\qquad(a,b&gt;0).\\]')],
 27:[('είναι <strong data-end="580" data-start="561">γνησίως αύξουσα</strong>, άρα η παράγωγός της είναι θετική, και επομένως η \\(G(x)\\)&nbsp;είναι','είναι συνεχής και <strong>γνησίως αύξουσα</strong>· επειδή \\(G\'(x)=\\varphi^{-1}(x)\\), η παράγωγος της \\(G\\) είναι γνησίως αύξουσα, και επομένως η \\(G(x)\\)&nbsp;είναι')],
 31:[('Αυτό οδηγεί σε σχετικούς υπολογισμούς (όπως με αντικατάσταση \\(u = x + \\tfrac{1}{4}\\)) για την τελική απάντηση.','Με την αντικατάσταση \\(u = x + \\tfrac{1}{4}\\) βρίσκουμε \\[S=2\\pi\\cdot\\frac{2}{3}\\Big[\\big(x+\\tfrac14\\big)^{3/2}\\Big]_1^4=\\frac{\\pi}{6}\\big(17\\sqrt{17}-5\\sqrt5\\big)\\approx 30{,}85.\\]')],
 34:[('$y = sec(x)$ και $y = tan(x)$, για $0 ≤ x &lt; π$','\\(y = \\sec x\\) και \\(y = \\tan x\\), για \\(0 \\le x &lt; \\pi\\)')],
 37:[('Είναι ένα <strong>εσωτερικό ολοκλήρωμα</strong>','Είναι ένα <strong>γενικευμένο ολοκλήρωμα</strong>')],
 38:[('\\int_{1/101}^{\\pi}','\\int_{1/101}^{1/11}')],
 44:[('f:[0,1]→R ','\\(f:[0,1]\\to\\mathbb{R}\\) ')],
 49:[('ολοκήρωμα','ολοκλήρωμα')]}
GL=[('Nα ','Να '),('Toυ ','Του '),('Tου ','Του '),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),
    ('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/'),('http://eisatopon.blogspot.gr/','https://www.eisatopon.gr/')]
def _comp(f):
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
TITLE={0: '∫ Η ανατομία του ολοκληρώματος: Τι σημαίνει κάθε σύμβολο στο ∫ f(x) dx', 1: '📊 Μέση τιμή συνάρτησης από το γράφημά της (με ολοκλήρωμα)', 2: '⚡ Η ολοκληρωτική μορφή του νόμου του Coulomb για συνεχείς κατανομές φορτίου', 3: '🌊 Δύο εξισώσεις που άλλαξαν τον κόσμο: Μήκος κύματος de Broglie και ολοκλήρωμα Gauss', 5: '∮ Ο ολοκληρωτικός τύπος του Cauchy με απλά λόγια (και παραδείγματα)', 6: '∫ Μια ανισότητα για θετικές περιοδικές συναρτήσεις με ολοκλήρωμα', 7: '🧭 Τρία θεμελιώδη θεωρήματα του διανυσματικού λογισμού – Μπορείτε να τα ονομάσετε;', 8: '😄 «Στάθμευσα από το a μέχρι το b. Αν βρείτε το f(x), φωνάξτε μου»', 9: '∫ Εμβαδόν χωρίου ανάμεσα σε παραβολή και ευθεία – Ελάχιστη τιμή με ολοκλήρωση', 11: '🌀 Το ολοκλήρωμα με φανταστικό εκθέτη ∫xⁱ dx: Μια σπειροειδής έκπληξη', 12: '∫ Η δυαδική ανάπτυξη και το ολοκλήρωμα της f²(x) – Πρόβλημα Putnam', 13: '😄 Όταν τα Μαθηματικά συναντούν το χιούμορ: Τα πιο ευρηματικά μαθηματικά λογοπαίγνια', 14: '∫ Τα ολοκληρώματα του Euler: Οι συναρτήσεις Βήτα και Γάμμα', 15: '🗺️ Το Βιετνάμ: Η χώρα που μοιάζει με ολοκλήρωμα', 16: '∫ Ανισότητα Kullback–Leibler (Pinsker) για συναρτήσεις με ολοκλήρωμα', 17: '🌐 Πώς τα τριπλά ολοκληρώματα «χτίζουν» μια σφαίρα', 18: '🔁 Μια εκπληκτική γεωμετρική τεχνική για τον υπολογισμό ολοκληρωμάτων', 19: '🍞 Σφαιρικές ζώνες και η ίση κατανομή κρούστας σε ένα στρογγυλό ψωμί', 20: '∫ Το ολοκλήρωμα του Frullani: Μια κομψή ταυτότητα για γενικευμένα ολοκληρώματα', 21: '📘 Ολοκλήρωση κατά παράγοντες – Ιστορία, ερμηνείες, παραδείγματα και η μέθοδος Tanzalin', 22: '∫ Εμβαδόν περιοχής ανάμεσα σε καμπύλη και στον άξονα y', 23: '∫ Ανισότητα ολοκληρωμάτων εμπνευσμένη από την Cauchy–Schwarz', 24: '🧩 Ένα εντυπωσιακό διπλό ολοκλήρωμα και το μυστήριο του π²/6', 25: '📏 Μήκος τόξου καμπύλης: Από το στοιχειώδες μήκος στο ολοκλήρωμα', 26: '∫ Ανισότητα με ολοκληρώματα της e^(−t²)', 27: '∫ Μια εναλλακτική απόδειξη της ανισότητας του Young', 28: '🏆 Putnam 1995, Πρόβλημα A2: Πότε συγκλίνει το ολοκλήρωμα;', 29: '🐝 Πρόκληση ολοκληρώματος από το MIT Integration Bee 2025', 30: '😄 Όταν τα Μαθηματικά συναντούν τη Φαρμακευτική: ∫ aspiri dn', 31: '∫ Εμβαδόν επιφάνειας στερεού εκ περιστροφής – Τύποι και παράδειγμα', 32: '∫ Ολοκλήρωμα με δυνάμεις τριγωνομετρικών συναρτήσεων: ∫(cos⁴x − 1)/sin⁸x dx', 33: '🐝 Πρόκληση ολοκλήρωσης από το MIT Integration Bee 2025: ∫x(1/2 + ln x)ln(ln x) dx', 34: '∫ Το εμβαδόν ανάμεσα στις γραφικές παραστάσεις των sec x και tan x', 35: '∫ Υπολογισμός ορισμένου ολοκληρώματος με ασυνήθιστα άκρα', 36: '∫ Το ολοκλήρωμα της |sin x + 1/2| από 0 έως 2π', 37: '∫ Πώς το ολοκλήρωμα του Dirichlet μας οδηγεί στο π/2', 38: '🏆 Putnam 1993, Πρόβλημα A5: Ένα άθροισμα ολοκληρωμάτων που είναι ρητός αριθμός', 39: '∫ Το ολοκλήρωμα που δεν είναι αυτό που φαίνεται...', 40: '🏆 Putnam 1991, Πρόβλημα A5: Μέγιστη τιμή ολοκληρώματος', 41: '🐝 MIT Integration Bee 2025: Ολοκλήρωμα με άπειρη σειρά Poisson', 42: '🏆 Putnam 1990, Πρόβλημα B1: Συναρτήσεις που ικανοποιούν ολοκληρωτική εξίσωση', 43: '🏆 Putnam 1987, Πρόβλημα B1: Ένα συμμετρικό ολοκλήρωμα με λογαρίθμους', 44: '∫ Ανισότητα ολοκληρωμάτων με περιορισμό στην παράγωγο', 45: '✨ Ο χρυσός αριθμός φ και ένα όμορφο γενικευμένο ολοκλήρωμα', 46: '🏆 Putnam 1985, Πρόβλημα B5: Ένα ολοκλήρωμα που ανάγεται στο ολοκλήρωμα Gauss', 47: '∫ Ελάχιστη τιμή του ∫ f log f με περιορισμούς (εντροπία)', 48: '🖼️ Γεωμετρική απόδειξη (χωρίς λόγια) μιας ανισότητας ολοκληρωμάτων για το 1/x', 49: '🐝 MIT Integration Bee 2025: Ολοκλήρωμα με εμφωλευμένα ριζικά'}
D={0: 'Τι σημαίνει κάθε σύμβολο στο ∫ₐᵇ f(x) dx: το σύμβολο ολοκλήρωσης, τα άκρα a και b, η ολοκληρωτέα συνάρτηση και το dx. Δίγλωσση ανάρτηση (ελληνικά–αγγλικά).', 1: 'Η f είναι συνεχής στο [−4, 4] και το γράφημά της αποτελείται από πέντε ευθύγραμμα τμήματα. Να βρεθεί η μέση τιμή της με τη βοήθεια του ολοκληρώματος.', 2: 'Πώς ο νόμος του Coulomb γενικεύεται για συνεχείς κατανομές φορτίου μέσω ολοκληρωμάτων, και πώς προκύπτουν από αυτόν ο νόμος του Gauss και η εξίσωση Poisson.', 3: 'Το μήκος κύματος de Broglie λ = h/(mv) και το ολοκλήρωμα Gauss ∫e^(−x²)dx = √π: δύο εξισώσεις που συνδέουν την Κβαντομηχανική, την Ανάλυση και τις πιθανότητες.', 5: 'Ο ολοκληρωτικός τύπος του Cauchy f(a) = (1/2πi)∮ f(z)/(z − a) dz: τι λέει, γιατί είναι τόσο σημαντικός στη μιγαδική ανάλυση και ένα απλό παράδειγμα.', 6: 'Αν η f είναι θετική, συνεχής και περιοδική με περίοδο 1, να αποδειχθεί ότι το ολοκλήρωμα της f(x)/f(x + 1/2) από 0 έως 1 είναι τουλάχιστον 1.', 7: 'Τρία ολοκληρωτικά θεωρήματα του διανυσματικού λογισμού σε μία εικόνα: μπορείτε να αναγνωρίσετε τα θεωρήματα Green, Stokes και Gauss (απόκλισης);', 8: 'Ένα μαθηματικό αστείο για το ορισμένο ολοκλήρωμα: «Στάθμευσα από το a μέχρι το b. Αν βρείτε το f(x), φωνάξτε μου».', 9: 'Η ευθεία y = mx τέμνει την παραβολή y = x² + x − 5 σε δύο σημεία. Για ποια τιμή του m το εμβαδόν του χωρίου που σχηματίζουν γίνεται ελάχιστο;', 11: 'Τι σημαίνει το ∫xⁱ dx με φανταστικό εκθέτη; Με τον τύπο του Euler το xⁱ κινείται στον μοναδιαίο κύκλο και η παράγουσά του διαγράφει μια σπείρα.', 12: 'Η f(x) είναι το άθροισμα των πρώτων 1999 ψηφίων της δυαδικής ανάπτυξης του x στο [0,1). Να υπολογιστεί το ολοκλήρωμα της f²(x) από 0 έως 1.', 13: 'Ολοκληρώματα ως λογοπαίγνια: από το ∫ d(cabin)/cabin = log cabin + c = houseboat μέχρι το «the integral of cosh is a cinch». Μαθηματικό χιούμορ.', 14: 'Τα δύο ολοκληρώματα του Euler: η συνάρτηση Βήτα και η συνάρτηση Γάμμα, η σχέση τους, ιδιότητες, ειδικές τιμές, παραδείγματα υπολογισμού και εφαρμογές.', 15: 'Ο χάρτης του Βιετνάμ μοιάζει εκπληκτικά με το σύμβολο του ολοκληρώματος ∫. Μια διασκεδαστική σύμπτωση γεωγραφίας και Μαθηματικών.', 16: 'Αν f: [0,1] → (0,∞) με ∫₀¹ f = 1, να αποδειχθεί ότι (∫₀¹|f − 1|)² ≤ 2∫₀¹ f log f. Μια μορφή της ανισότητας Pinsker για την απόκλιση Kullback–Leibler.', 17: 'Πώς ο τύπος V = 4πr³/3 προκύπτει από τριπλό ολοκλήρωμα σε σφαιρικές συντεταγμένες, με το στοιχειώδες όγκου r² sinφ dr dθ dφ.', 18: 'Ολοκληρώματα της μορφής ∫g(x²)dx μετατρέπονται σε διπλά ολοκληρώματα και λύνονται με πολικές συντεταγμένες. Εφαρμογή στο ολοκλήρωμα Gauss.', 19: 'Γιατί φέτες ίσου πάχους από ένα σφαιρικό ψωμί έχουν ίδιο εμβαδόν κρούστας: η επιφάνεια σφαιρικής ζώνης ύψους h είναι 2πRh, ανεξάρτητα από τη θέση της.', 20: 'Το ολοκλήρωμα του Frullani ∫₀^∞ (f(ax) − f(bx))/x dx = (f(0) − f(∞)) ln(b/a): προϋποθέσεις, εφαρμογή στην e^(−x) και ιστορία του.', 21: 'Ολοκλήρωση κατά παράγοντες: ο τύπος, η συμβολή του Euler, μια γεωμετρική ερμηνεία και η μέθοδος Tanzalin με πίνακα, με το παράδειγμα ∫x³eˣ dx.', 22: 'Πώς υπολογίζουμε το εμβαδόν ανάμεσα σε μια καμπύλη x = f(y) και τον άξονα y με ολοκλήρωση ως προς y. Παράδειγμα με την x = y² για 0 ≤ y ≤ 2.', 23: 'Για συνεχή f στο [a,b], να αποδειχθεί ότι (∫f)⁴ ≤ (b − a)² ∫eˣf² · ∫f²/eˣ. Ανισότητα ολοκληρωμάτων με δύο εφαρμογές της Cauchy–Schwarz.', 24: 'Το διπλό ολοκλήρωμα της 1/(1 − xy) στο [0,1]² ισούται με π²/6. Μπορείτε να το δείξετε μέσω της σειράς Σ1/n² και να βρείτε την ρητή παραλλαγή του;', 25: 'Μήκος τόξου καμπύλης σε καρτεσιανή, παραμετρική και πολική μορφή, με λυμένο παράδειγμα για την y = x²/2 στο [0,2] και ασκήσεις εξάσκησης.', 26: 'Για a, b, c > 0, να αποδειχθεί ανισότητα με ολοκληρώματα της e^(−t²) με άνω όριο π/2·√(3(a² + b² + c²)). Πρόβλημα των Sitaru και Bencze.', 27: 'Η ανισότητα του Young F(a) + G(b) ≥ ab για γνησίως αύξουσα φ και την αντίστροφή της, με σύντομη απόδειξη μέσω της κυρτότητας της G.', 28: 'Για ποια ζεύγη θετικών (a,b) συγκλίνει το ολοκλήρωμα από b έως ∞ της √(√(x+a) − √x) − √(√x − √(x−b)); Το πρόβλημα A2 του Putnam 1995.', 29: 'Να υπολογιστεί το ∫(sin x sin(sin x) sin(cos x) + cos x cos(sin x) cos(cos x)) dx, ένα ολοκλήρωμα από τον κανονικό γύρο του MIT Integration Bee 2025.', 30: 'Ένα ευφυές μαθηματικό λογοπαίγνιο: το ολοκλήρωμα της λέξης «aspiri» ως προς n δίνει aspirin + C.', 31: 'Πώς υπολογίζεται το εμβαδόν επιφάνειας στερεού εκ περιστροφής γύρω από τον άξονα x ή y, με λυμένο παράδειγμα για την y = √x από 1 έως 4.', 32: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫(cos⁴x − 1)/sin⁸x dx. Μια πρόκληση με δυνάμεις τριγωνομετρικών συναρτήσεων.', 33: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫x(1/2 + ln x)ln(ln x) dx. Μια πρόκληση ολοκλήρωσης από το MIT Integration Bee 2025.', 34: 'Βρείτε το εμβαδόν της περιοχής ανάμεσα στις γραφικές παραστάσεις των y = sec x και y = tan x, για 0 ≤ x < π.', 35: 'Να υπολογιστεί το ∫cos(x − 1/x) dx από α έως β, όπου α, β = (√(36 + π²) ∓ π)/6. Τα άκρα κρύβουν μια συμμετρία που λύνει το πρόβλημα.', 36: 'Να υπολογιστεί το ολοκλήρωμα της |sin x + 1/2| από 0 έως 2π. Ολοκλήρωμα με απόλυτη τιμή από το MIT Integration Bee 2025.', 37: 'Απόδειξη ότι ∫₀^∞ sin x/x dx = π/2 με τον μετασχηματισμό Laplace, η υπό συνθήκη σύγκλισή του και η γενίκευση ∫₀^∞ sin(ax)/x dx = (π/2)·sgn(a).', 38: 'Να αποδειχθεί ότι το άθροισμα τριών ολοκληρωμάτων της ((x² − x)/(x³ − 3x + 1))² σε κατάλληλα διαστήματα είναι ρητός αριθμός. Putnam 1993, A5.', 39: 'Να υπολογιστεί το ολοκλήρωμα από 0 έως 1 της sin²(πx²/2)/√(1 − x²). Ένα ολοκλήρωμα που δεν είναι τόσο δύσκολο όσο φαίνεται.', 40: 'Να βρεθεί η μέγιστη τιμή του ∫₀ʸ √(x⁴ + (y − y²)²) dx για 0 ≤ y ≤ 1. Το πρόβλημα A5 του διαγωνισμού Putnam 1991.', 41: 'Να υπολογιστεί το ολοκλήρωμα από 0 έως 1/2025 της σειράς Σ(2025x)ᵏe^(−2025x)/k!, k ≥ 1. Ολοκλήρωμα από το MIT Integration Bee 2025.', 42: 'Να βρεθούν όλες οι συνεχώς παραγωγίσιμες f με f(x)² = 1990 + ∫₀ˣ (f(t)² + f′(t)²) dt για κάθε x. Το πρόβλημα B1 του Putnam 1990.', 43: 'Να υπολογιστεί το ∫₂⁴ √ln(9 − x)/(√ln(9 − x) + √ln(x + 3)) dx. Ένα κλασικό συμμετρικό ολοκλήρωμα, το πρόβλημα B1 του Putnam 1987.', 44: 'Αν f(0) = 0 και 0 < f′(x) ≤ 1 στο [0,1], να αποδειχθεί ότι (∫₀¹ f(x) dx)² ≥ ∫₀¹ f(x)³ dx. Ένα κλασικό πρόβλημα ανισοτήτων ολοκληρωμάτων.', 45: 'Να υπολογιστεί το ∫₀^∞ dx/(1 + x^φ)^φ, όπου φ = (1 + √5)/2 είναι ο χρυσός αριθμός. Ένα ολοκλήρωμα με εκπληκτικά απλή απάντηση.', 46: 'Να υπολογιστεί το ∫₀^∞ t^(−1/2) e^(−1985(t + 1/t)) dt, με δεδομένο το ολοκλήρωμα Gauss. Το πρόβλημα B5 του διαγωνισμού Putnam 1985.', 47: 'Να βρεθεί η ελάχιστη τιμή του ∫f log f για μη αρνητικές f με ∫f = 1 και ∫x²f = 1. Ένα πρόβλημα ελαχιστοποίησης εντροπίας με περιορισμούς.', 48: 'Απόδειξη χωρίς λόγια, με ορθογώνια κάτω από την y = 1/x, ότι (b − a)/b < ∫ₐᵇ dx/x < (b − a)/a για 0 < a < b.', 49: 'Να υπολογιστεί ένα ολοκλήρωμα με άπειρα εμφωλευμένα ριζικά της μορφής ∛(x√(x…)). Μια πρόκληση από το MIT Integration Bee 2025.'}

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
