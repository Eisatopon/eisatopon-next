"""c42: Μαθηματικά κατεύθυνσης Γ Λυκείου 2–3/2013. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={}
DRAFT={44:'ελλιπής εκφώνηση: «Να βρεθεί το εμβαδόν της χρωματισμένης επιφάνειας» μόνο με σχήμα, χωρίς εξισώσεις των καμπυλών ή κλίμακα· δεν μπορεί να συμπληρωθεί με βεβαιότητα'}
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
    c=re.sub(r' style="background-color: #ffe599;[^"]*"','',c)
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
ST={0:P0('Για ποια $p,q$ με $px+q\\ge\\ln x$ στο $[a,b]$ γίνεται ελάχιστο το $\\int_a^b(px+q-\\ln x)dx$;'),
 1:P0('Αν $f(0)=0$ και $|f\'(x)|\\le\\frac{1}{1+x}$, τότε $\\int_0^{e-1}f^2(x)dx\\le e-2$.'),
 2:P0('Ένα γενικευμένο ολοκλήρωμα ρητής συνάρτησης και μια ανισότητα με τη συνθήκη $abc=\\frac{1}{16}$.'),
 3:P0('Να βρεθεί η παραγωγίσιμη $f$ που ικανοποιεί μια ολοκληρωτική εξίσωση με εφαπτομένες.'),
 4:P0('Η άσκηση του μήνα (Μάρτιος 2013): ένα πλήρες 4ο θέμα με ολοκλήρωμα, απόσταση και εμβαδόν.'),
 5:P0('Η συνάρτηση $f(x)=\\int_0^x\\frac{dt}{\\sqrt{1-t^2}}$ και η ταυτότητα $f(x)+f(\\sqrt{1-x^2})=\\frac{\\pi}{2}$.'),
 6:P0('Για γνησίως αύξουσα $f$ με $f(0)=0$: $\\int_0^1 ff\'\\ge\\frac12\\left(\\int_0^1 f\\right)^2$.'),
 7:P0('Ο αυστηρός ορισμός του ορίου συνάρτησης με $\\varepsilon$ και $\\delta$.'),
 8:P0('Γινόμενο τεσσάρων από τις $x$, $\\sin x$, $\\cos x$: ποιο δίνει το ελάχιστο ολοκλήρωμα στο $\\left[0,\\frac{\\pi}{2}\\right]$;'),
 9:P0('Δύο ορισμένα ολοκληρώματα: μια ρητή παράσταση με ρίζα και το $\\int_0^\\pi\\frac{\\cos nx}{2-\\cos x}dx$.'),
 10:P0('Δύο ορισμένα ολοκληρώματα: $\\int_0^{\\pi/4}\\frac{dx}{1+\\sin x}$ και ένα με ρίζα στον παρονομαστή.'),
 11:P0('Σύγκριση δύο συναρτήσεων που ορίζονται με ολοκληρώματα με $\\sin\\theta$ και $\\cos\\theta$.'),
 12:P0('Ένα ορισμένο ολοκλήρωμα με λογάριθμο και ημίτονο και ένα αόριστο ολοκλήρωμα ρητής συνάρτησης.'),
 13:P0('Μια διπλή ανισότητα για το $\\int_{a-x}^{a+x}\\frac{dt}{t}$ και η εκτίμηση $0{,}68&lt;\\ln 2&lt;0{,}71$.'),
 14:P0('Διπλή ανισότητα για το $\\int_0^{\\pi/3}\\ln(\\cos x)dx$.'),
 15:P0('Το πρόσημο του $\\int_{1/2}^2\\frac{\\ln t}{1+t^n}dt$ για τις διάφορες τιμές του $n$.'),
 16:P0('Τα ολοκληρώματα $\\int\\frac{dx}{x^2+2ax+b}$ και $\\int\\frac{dx}{(x^2+2ax+b)^2}$ όταν $a^2\\ge b$.'),
 17:P0('Διπλή ανισότητα για το $\\int_0^{\\pi/2}\\sqrt{1-\\sin^3x}\\,dx$.'),
 18:P0('Να βρεθεί το $a$ ώστε $\\int_0^a\\frac{dx}{e^x+4e^{-x}+5}=\\ln\\sqrt[3]{2}$.'),
 19:P0('Ένα ολοκλήρωμα στο $[0,\\pi]$ με αθροίσματα ημιτόνων και συνημιτόνων.'),
 20:P0('Για $n>2$: $\\frac12&lt;\\int_0^{1/2}\\frac{dx}{\\sqrt{1-x^n}}&lt;\\frac{\\pi}{6}$.'),
 21:P0('Δύο ορισμένα ολοκληρώματα, το ένα με το $(\\cos x+x\\sin x)^2$ στον παρονομαστή.'),
 22:P0('Δύο ορισμένα ολοκληρώματα: το $\\int_0^{\\pi/3}\\frac{dx}{\\cos^7x}$ και ένα με $\\cos^{2006}x\\sin 2008x$.'),
 23:P0('Για πολυώνυμο 2ου βαθμού με $f\'(2)=1$ να υπολογιστεί το $\\int_{2-\\pi}^{2+\\pi}f(x)\\sin\\left(\\frac x2-1\\right)dx$.'),
 24:P0('Το $\\int_0^\\pi\\sin(\\pi\\cos x)dx$ και το $\\int\\frac{dx}{x^{2008}(1-x)}$.'),
 25:P0('Δύο ορισμένα τριγωνομετρικά ολοκληρώματα, το ένα με παράμετρο $a>0$.'),
 26:P0('Δύο ορισμένα ολοκληρώματα: με $e^x\\sin^4x$ και με δυνάμεις του $\\ln x$.'),
 27:P0('Για ποιες τιμές του $\\alpha$ ισχύει $\\int_0^\\pi (f\'(x))^2dx\\ge f\\left(\\frac{\\pi}{2}\\right)$;'),
 28:P0('Για ποιο $x\\ge 0$ γίνεται ελάχιστο το $\\int_0^x2^t(2^t-3)(x-t)dt$;'),
 29:P0('Τέσσερα όρια που περιέχουν ολοκληρώματα.'),
 30:P0('Μια ταυτότητα για το $\\int_1^2(\\ln x)^ndx$ με άθροισμα δυνάμεων του $\\ln 2$.'),
 31:P0('Συνέχεια στο 0 μιας συνάρτησης που ορίζεται με ολοκλήρωμα.'),
 32:P0('Ένα ορισμένο ολοκλήρωμα με τη συνάρτηση $f(x)=\\frac{a-x}{1-ax}$.'),
 33:P0('Πέντε ολοκληρώματα με παραμέτρους: να βρεθεί η ελάχιστη τιμή του καθενός.'),
 34:P0('Ολοκλήρωμα της $f$ και της αντίστροφής της για $f(x)=\\frac{e^x}{e^x+1}$.'),
 35:P0('Πέντε ορισμένα ολοκληρώματα με ρίζες, τριγωνομετρικές συναρτήσεις και παράμετρο.'),
 36:P0('Να βρεθούν οι τιμές του $a$ που ικανοποιούν μια εξίσωση με τριγωνομετρικά ολοκληρώματα.'),
 37:P0('Ένα ολοκλήρωμα με επαναλαμβανόμενους λογαρίθμους στο $\\left[e^e,e^{e+1}\\right]$.'),
 38:P0('Το άθροισμα $\\int_0^1e^{\\sqrt{e^x}}dx+2\\int_e^{e^{\\sqrt e}}\\ln(\\ln x)dx$.'),
 39:P0('Να βρεθεί η συνεχής $f$ και ο αριθμός $a$ από μια ολοκληρωτική εξίσωση.'),
 40:P0('Τέσσερα ορισμένα ολοκληρώματα με τριγωνομετρικές και ρητές συναρτήσεις.'),
 41:P0('Ένα κλάσμα ολοκληρωμάτων με ρίζες $\\sqrt{1002^2-x^2}$ και $\\sqrt{1003^2-x^2}$.'),
 42:P0('Το $\\int_0^\\pi e^{-x}\\sin x\\,dx$ και το όριο του $\\int_0^{n\\pi}e^{-x}|\\sin x|dx$.'),
 43:P0('Να βρεθεί η $f$ με $f(x)+\\int_{-\\pi/2}^{\\pi/2}\\sin(x-y)f(y)dy=x+1$.'),
 45:P0('Ελάχιστη και μέγιστη τιμή του $\\int_{x-a}^{x+a}\\sqrt{4a^2-t^2}\\,dt$ για $|x|\\le a$.'),
 46:P0('Για $f(x)=x^4+|x|$ να βρεθεί ο λόγος $\\frac{I_1}{I_2}$ δύο τριγωνομετρικών ολοκληρωμάτων.'),
 47:P0('Για $f(x)=\\sqrt{(1-x^2)^3}$: $\\int_{-1}^1f(x)dx\\le\\max|f\'(x)|$.'),
 48:P0('Ένα ολοκλήρωμα με «φωλιασμένους» λογαρίθμους στο $\\left[e^2,e^3\\right]$.'),
 49:P0('Το $\\int_{-1}^0\\sqrt{\\frac{1+x}{1-x}}dx$ και ένα ολοκλήρωμα γινομένου 2006 συνημιτόνων.')}
FULL={}
PRE={4:RX(r'<div dir="ltr" style="background-color: #ffe599;" trbidi="on">\n<div>\n.*?Σίσκα\.</span></span></div>\n</div>\n</div>\n</div>\n','')}
FIMG={}
TY={5:[('\\sqrt{1-t^2}}\\ dt $','\\sqrt{1-t^2}} $')],
 7:[('⇒ 0&lt;\\mid{f(x)-L}','⇒ \\mid{f(x)-L}')],
 9:[('όπου $\\in{N}$','όπου $n\\in\\mathbb{N}$')],
 15:[('n\\in{N^*}','n\\in\\mathbb{N}^*')],
 26:[('n\\in{N^*}','n\\in\\mathbb{N}^*')],
 23:[('συνάρτηση&nbsp;2ου βαθμού, τέτοια ώστε&nbsp;$f$ $ f\'(2)=1 $','συνάρτηση $f$ 2ου βαθμού, τέτοια ώστε $f\'(2)=1$')],
 28:[('Να βρεθεί η ελάχιστη τιμή του $ x\\geq 0$','Να βρεθεί η τιμή του $ x\\geq 0$')],
 30:[('\nΝα αποδειχθεί ότι<br />','\nΓια κάθε $n\\in\\mathbb{N}^*$, να αποδειχθεί ότι<br />')],
 36:[('βρεθεί ο αριθμός $a$, ώστε να ισχύει','βρεθούν οι πραγματικοί αριθμοί $a$, για τους οποίους ισχύει')],
 13:[('0,68','0{,}68'),('0,71','0{,}71')],
 8:[('$x, sinx, cosx$.','$x$, $\\sin x$, $\\cos x$.')],
 37:[('\\frac{1}{ln x\\cdot\\ln (ln x)}+ln (ln (ln x))','\\frac{1}{\\ln x\\cdot\\ln (\\ln x)}+\\ln (\\ln (\\ln x))')],
 38:[('}}ln (ln x)dx','}}\\ln (\\ln x)dx')],
 48:[('\\frac{ln x\\cdot\\ln (xln x)\\cdot\\ln(xln (xln x))+ln x+1}{ln x\\cdot\\ln (xln x)}','\\frac{\\ln x\\cdot\\ln (x\\ln x)\\cdot\\ln(x\\ln (x\\ln x))+\\ln x+1}{\\ln x\\cdot\\ln (x\\ln x)}')]}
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
TITLE={0: '∫ Ολοκλήρωμα: p,q=?', 1: '∫ Ολοκλήρωμα: ∫(0→e-1)', 2: '∫ Ολοκλήρωμα: a,b,c', 3: '∫ Ολοκλήρωμα: Εύρεση f', 4: '📈 Ανάλυση: Η Άσκηση του Μήνα - Μάρτιος 2013', 5: '∫ Ολοκλήρωμα: Εύρεση και απόδειξη', 6: '∫ Ολοκλήρωμα: f ↗', 7: '📈 Ανάλυση: Αυστηρός ορισμός του ορίου', 8: '∫ Ολοκλήρωμα: Γινόμενο τεσσάρων', 9: '∫ Ορισμένο ολοκλήρωμα (39-40)', 10: '∫ Ορισμένο ολοκλήρωμα (41-42)', 11: '∫ Ολοκλήρωμα: Σύγκριση', 12: '∫ Ορισμένο ολοκλήρωμα (37-38)', 13: '∫ Ολοκλήρωμα: Διπλή ανισότητα (V)', 14: '∫ Ολοκλήρωμα: Διπλή ανισότητα (ΙV)', 15: '∫ Ολοκλήρωμα: Πρόσημο ολοκληρώματος', 16: '∫ Ολοκλήρωμα: I και J', 17: '∫ Ολοκλήρωμα: Διπλή ανισότητα (ΙΙΙ)', 18: '∫ Ολοκλήρωμα: Εύρεση a', 19: '∫ Ολοκλήρωμα: ∫(0→π)', 20: '∫ Ολοκλήρωμα: Διπλή ανισότητα (ΙΙ)', 21: '∫ Ορισμένο ολοκλήρωμα (35-36)', 22: '∫ Ορισμένο ολοκλήρωμα (33-34)', 23: '∫ Ολοκλήρωμα: 2ου βαθμού', 24: '∫ Ορισμένο ολοκλήρωμα (31-32)', 25: '∫ Ορισμένο ολοκλήρωμα (27-28)', 26: '∫ Ορισμένο ολοκλήρωμα (29-30)', 27: '∫ Ολοκλήρωμα: Παράμετρος α και ανισότητα', 28: '∫ Ολοκλήρωμα: Πότε γίνεται ελάχιστο;', 29: '∫ Ολοκλήρωμα: Όρια', 30: '∫ Ολοκλήρωμα: Ταυτότητα με (ln x)ⁿ', 31: '∫ Ολοκλήρωμα: Συνεχής στο 0', 32: '∫ Ολοκλήρωμα: ∫(0→a)', 33: '∫ Ολοκλήρωμα: Πέντε ελάχιστες τιμές', 34: '∫ Ολοκλήρωμα: Απόδειξη', 35: '∫ Ορισμένο ολοκλήρωμα (22-23-24-25-26)', 36: '∫ Ολοκλήρωμα: a=?', 37: '∫ Ολοκλήρωμα: ln - μανία (ΙΙ)', 38: '∫ Ολοκλήρωμα: Άθροισμα ολοκληρωμάτων', 39: '∫ Ολοκλήρωμα: f(x)=? και α=?', 40: '∫ Ορισμένο ολοκλήρωμα (18-19-20-21)', 41: '∫ Ορισμένο ολοκλήρωμα (17)', 42: '∫ Ολοκλήρωμα: lim(n→∞)', 43: '∫ Ολοκλήρωμα: Εύρεση συνάρτησης', 45: '∫ Ολοκλήρωμα: Min - Max', 46: '∫ Ολοκλήρωμα: I₁/I₂=?', 47: '∫ Ολοκλήρωμα: Maximum', 48: '∫ Ολοκλήρωμα: ln - μανία (Ι)', 49: '∫ Ορισμένο ολοκλήρωμα (15-16)'}
D={0: 'Αν px + q ≥ ln x στο [a, b], για ποιες τιμές των p, q γίνεται ελάχιστο το ∫ₐᵇ(px + q − ln x)dx και ποια είναι η ελάχιστη τιμή;', 1: 'Αν f(0) = 0 και |f′(x)| ≤ 1/(1 + x) για x ≥ 0, να αποδειχθεί ότι ∫₀^(e−1) f²(x)dx ≤ e − 2.', 2: 'Αν a, b, c > 0 με abc = 1/16, να αποδειχθεί ότι ∫₀^∞ x²/((x² + a²)(x² + b²)(x² + c²))dx ≤ π.', 3: 'Να βρεθεί παραγωγίσιμη f με f(x) = −∫₀ˣ f(t)tan t dt + ∫₀ˣ tan(t − x)dt για |x| < π/2.', 4: 'Η άσκηση του μήνα (Μάρτιος 2013): συναρτησιακή σχέση με ολοκλήρωμα, ελάχιστη απόσταση, εμβαδόν και ανισότητα.', 5: 'Για f(x) = ∫₀ˣ dt/√(1 − t²), 0 < x < 1, να βρεθούν η παράγωγος της f(√(1 − x²)) και η τιμή f(1/√2) και να αποδειχθεί ότι f(x) + f(√(1 − x²)) = π/2.', 6: 'Αν η f είναι παραγωγίσιμη, γνησίως αύξουσα και f(0) = 0, να αποδειχθεί ότι ∫₀¹ f(x)f′(x)dx ≥ ½(∫₀¹ f(x)dx)².', 7: 'Ο αυστηρός ορισμός του ορίου: lim f(x) = L όταν x → x₀, αν για κάθε ε > 0 υπάρχει δ > 0 ώστε 0 < |x − x₀| < δ ⇒ |f(x) − L| < ε.', 8: 'Η f είναι γινόμενο τεσσάρων από τις x, sin x, cos x. Να βρεθεί η ελάχιστη τιμή του ∫₀^(π/2) f(x)dx.', 9: 'Να υπολογιστούν τα ολοκληρώματα ∫₀¹ x dx/(x² + x + 1)^(3/2) και ∫₀^π cos nx/(2 − cos x) dx, n ∈ ℕ.', 10: 'Να υπολογιστούν τα ολοκληρώματα ∫₀^(π/4) dx/(1 + sin x) και ∫_(4/3)^2 dx/(x²√(x − 1)).', 11: 'Να συγκριθούν οι f(θ) = ∫₀¹(x + sin θ)²dx και g(θ) = ∫₀¹(x + cos θ)²dx για 0 ≤ θ ≤ 2π.', 12: 'Να υπολογιστούν τα ολοκληρώματα ∫₁^π (x³ ln x − 6/x) sin x dx και ∫ x³/((x − 1)³(x − 2)) dx.', 13: 'Να αποδειχθεί ότι 2x/a < ∫_(a−x)^(a+x) dt/t < x(1/(a + x) + 1/(a − x)) για 0 < x < a και ότι 0,68 < ln 2 < 0,71.', 14: 'Να αποδειχθεί ότι −(π/3)ln 2 + π³/81 < ∫₀^(π/3) ln(cos x)dx < −π³/162.', 15: 'Για τις διάφορες τιμές του n ∈ ℕ*, να βρεθεί το πρόσημο του ολοκληρώματος ∫_(1/2)^2 ln t/(1 + tⁿ) dt.', 16: 'Αν a² ≥ b, να βρεθούν τα ολοκληρώματα I = ∫ dx/(x² + 2ax + b) και J = ∫ dx/(x² + 2ax + b)².', 17: 'Να αποδειχθεί ότι 1 ≤ ∫₀^(π/2) √(1 − sin³x) dx ≤ ½[√2 + ln(1 + √2)].', 18: 'Να βρεθεί ο πραγματικός αριθμός a, ώστε να ισχύει ∫₀ᵃ dx/(eˣ + 4e⁻ˣ + 5) = ln ∛2.', 19: 'Αν A(x) = cos x + cos 2x + cos 3x και B(x) = sin x + sin 2x + sin 3x, να υπολογιστεί το ∫₀^π √(A²(x) + B²(x)) dx.', 20: 'Για n > 2, να αποδειχθεί ότι 1/2 < ∫₀^(1/2) dx/√(1 − xⁿ) < π/6.', 21: 'Να υπολογιστούν τα ολοκληρώματα ∫₀^(π/2) x²/(cos x + x sin x)² dx και ∫₂⁶ ln((−1 + √(1 + 4x))/2) dx.', 22: 'Να υπολογιστούν τα ∫₀^(π/3) dx/cos⁷x και 1/∫₀^(π/2) cos²⁰⁰⁶x · sin 2008x dx.', 23: 'Αν η f είναι πολυωνυμική 2ου βαθμού με f′(2) = 1, να υπολογιστεί το ∫_(2−π)^(2+π) f(x) sin(x/2 − 1) dx.', 24: 'Να υπολογιστούν τα ολοκληρώματα ∫₀^π sin(π cos x) dx και ∫ dx/(x²⁰⁰⁸(1 − x)).', 25: 'Να υπολογιστούν τα ∫₀^π sin x/√(1 − 2a cos x + a²) dx, a > 0, και ∫₀^(π/2) (1 − sin 2x)/(1 + sin 2x)² dx.', 26: 'Να υπολογιστούν τα ολοκληρώματα ∫₀^(nπ) eˣ sin⁴x dx, n ∈ ℕ*, και ∫ₑ^(e²) ((ln x)⁷ − 7!)/(ln x)⁸ dx.', 27: 'Για f(x) = αx sin x + x + π/2 να βρεθούν οι τιμές του α ∈ ℝ για τις οποίες ∫₀^π (f′(x))² dx ≥ f(π/2).', 28: 'Να βρεθεί η τιμή του x ≥ 0 για την οποία το ολοκλήρωμα ∫₀ˣ 2ᵗ(2ᵗ − 3)(x − t) dt παίρνει την ελάχιστη τιμή του.', 29: 'Τέσσερα όρια με ολοκληρώματα, όπως το lim n²∫ (2005 sin x + 2006 cos x)|x| dx στο [−1/n, 1/n] και το lim (1/T)∫₀ᵀ(sin x + sin ax)² dx.', 30: 'Για κάθε n ∈ ℕ*, να αποδειχθεί ότι ((−1)ⁿ/n!)∫₁²(ln x)ⁿdx = 2Σ(−ln 2)ᵏ/k! + 1, με k από 1 έως n.', 31: 'Να αποδειχθεί ότι η συνάρτηση f(x) = ∫₋₁¹ (1 − |t|) cos(xt) dt είναι συνεχής στο x₀ = 0.', 32: 'Αν f(x) = (a − x)/(1 − ax) με −1 < x < 1 και 0 < a < 1, να υπολογιστεί το ∫₀ᵃ (1 − f⁶(x))/(1 − x²) dx.', 33: 'Να βρεθεί η ελάχιστη τιμή πέντε ολοκληρωμάτων με παραμέτρους, όπως τα ∫₀^(π/2)|cos x − a| sin x dx και ∫₋₁¹ √|t − x| dt.', 34: 'Για f(x) = eˣ/(eˣ + 1), να αποδειχθεί ότι ∫ₐᵇ f(x)dx + ∫_(f(a))^(f(b)) f⁻¹(x)dx = bf(b) − af(a).', 35: 'Πέντε ορισμένα ολοκληρώματα, όπως τα ∫₋₁¹ √(1 − x²)/(a − x) dx με a > 1 και ∫₀^π (cos 4x − cos 4α)/(cos x − cos α) dx.', 36: 'Να βρεθούν οι αριθμοί a για τους οποίους ∫₀^(π/2)(sin x + a cos x)³dx − (4a/(π − 2))∫₀^(π/2) x cos x dx = 2.', 37: 'Να υπολογιστεί το ολοκλήρωμα ∫ {1/(ln x · ln(ln x)) + ln(ln(ln x))} dx από e^e έως e^(e+1).', 38: 'Να υπολογιστεί το άθροισμα ∫₀¹ e^√(eˣ) dx + 2∫ₑ^(e^√e) ln(ln x) dx.', 39: 'Να βρεθεί η συνεχής συνάρτηση f και ο αριθμός a, ώστε ∫₀ˣ f(t)dt = eˣ − ae²ˣ∫₀¹ f(t)e⁻ᵗdt.', 40: 'Τέσσερα ορισμένα ολοκληρώματα, όπως τα ∫₀^(2π) sin 8x |sin(x − θ)| dx και ∫₀¹ ((1 − x²)/(1 + x²)) dx/√(1 + x⁴).', 41: 'Να υπολογιστεί ένα κλάσμα ολοκληρωμάτων με τις ρίζες √(1002² − x²) και √(1003² − x²) και παρονομαστή το ∫₀¹ √(1 − x²) dx.', 42: 'Να υπολογιστεί το ∫₀^π e⁻ˣ sin x dx και να βρεθεί το όριο του ∫₀^(nπ) e⁻ˣ |sin x| dx όταν n → ∞.', 43: 'Να βρεθεί συνάρτηση f στο [−π/2, π/2] τέτοια ώστε f(x) + ∫ sin(x − y) f(y) dy = x + 1, με ολοκλήρωση από −π/2 έως π/2.', 45: 'Αν a > 0 και |x| ≤ a, να βρεθεί η ελάχιστη και η μέγιστη τιμή του ολοκληρώματος ∫_(x−a)^(x+a) √(4a² − t²) dt.', 46: 'Για f(x) = x⁴ + |x|, I₁ = ∫₀^π f(cos x)dx και I₂ = ∫₀^(π/2) f(sin x)dx, να βρεθεί ο λόγος I₁/I₂.', 47: 'Για f(x) = √((1 − x²)³), αν M είναι η μέγιστη τιμή της |f′(x)| στο (−1, 1), να αποδειχθεί ότι ∫₋₁¹ f(x)dx ≤ M.', 48: 'Να υπολογιστεί ένα ολοκλήρωμα με «φωλιασμένους» λογαρίθμους, ln x, ln(x ln x) και ln(x ln(x ln x)), από e² έως e³.', 49: 'Να υπολογιστούν τα ∫₋₁⁰ √((1 + x)/(1 − x)) dx και το ολοκλήρωμα του cos 2x · cos 2²x ⋯ cos 2²⁰⁰⁶x από −π έως π.'}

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
        if '#cc0000' in c[:800] and BLK.search(c):
            m=BLK.search(c);i=m.start();c=c[:i]+ST[k]+c[i:]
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
