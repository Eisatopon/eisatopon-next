"""c43: Μαθηματικά κατεύθυνσης Γ Λυκείου 12/2012–2/2013. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={21:'νεκρό κύριο περιεχόμενο: το PDF «Ανισώσεις» στο blogs.sch.gr/smichailog δεν υπάρχει (404)',
 35:'νεκρό κύριο περιεχόμενο: το αρχείο Word στο Dropbox δεν υπάρχει (404)',
 44:'νεκρό κύριο περιεχόμενο: το τρίωρο διαγώνισμα στο Dropbox δεν υπάρχει (404)'}
DRAFT={7:'ελλιπής εκφώνηση: «Να βρεθεί το εμβαδόν της χρωματισμένης επιφάνειας» μόνο με σχήμα, χωρίς εξισώσεις των καμπυλών ή κλίμακα',
 49:'λάθος/ελλιπής εκφώνηση: η σχέση f(x+2) − 3f(x+1) + 2f(x) = 0 με f(1) = 4, f(2) = 6 δεν καθορίζει το f′(0) (π.χ. f(x) = 2 + 2ˣ + ημ(2πx) δίνει f′(0) = ln2 + 2π αντί για ln2)'}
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
ST={0:P0('Δύο ορισμένα ολοκληρώματα: ένα τριγωνομετρικό με ρίζα και το $\\int_0^1x^{2005}e^{-x^2}dx$.'),
 1:P0('Τέσσερα ολοκληρώματα, ανάμεσά τους το $\\int_0^{\\pi/2}\\frac{\\sin 2005x}{\\sin x}dx$.'),
 2:P0('Το $\\int_0^1e^{x+e^x+e^{e^x}+e^{e^{e^x}}}dx$ και ένα ολοκλήρωμα με υπερβολικές συναρτήσεις.'),
 3:P0('Δύο ορισμένα ολοκληρώματα: το $\\int_0^{\\pi/4}\\frac{x\\cos 5x}{\\cos x}dx$ και ένα με απόλυτη τιμή.'),
 4:P0('Ένα ολοκλήρωμα με τέσσερις «φωλιασμένους» λογαρίθμους.'),
 5:P0('Διπλή ανισότητα για το $\\int_{\\pi/6}^{\\pi/4}\\ln(1+\\cos 2x)dx$.'),
 6:P0('Αν $f^{2006}(x)=\\int_0^xf(t)dt+1$, πόσο είναι το $f^{2005}(2006)$;'),
 8:P0('Το θεώρημα για τη συνάρτηση $F(x)=\\int_a^xf(t)dt$, με εποπτική εξήγηση και παραδείγματα.'),
 9:P0('Το γενικευμένο θεώρημα μέσης τιμής (θεώρημα Cauchy).'),
 10:P0('Ένα παράδοξο τύπου Ζήνωνα: θα φτάσει ποτέ το αυτοκίνητο στον προορισμό του;'),
 11:P0('Η ανισότητα Young $a^{1-t}b^t\\le(1-t)a+tb$ με υπόδειξη για την απόδειξη.'),
 12:P0('Ένα τραγούδι για το θεμελιώδες θεώρημα του ολοκληρωτικού λογισμού, σε βίντεο.'),
 13:P0('Οι $f:\\mathbb{R}\\to\\mathbb{R}$ με $f(xy+f(x))=xf(y)+f(x)$ (Italy TST 2007).'),
 14:P0('Οι $f:\\mathbb{Z}\\to\\mathbb{Z}$ με $f(m-n+f(n))=f(m)+f(n)$ (Italy TST 2006).'),
 15:P0('Μια συναρτησιακή εξίσωση στους φυσικούς αριθμούς με δυνάμεις του 2 (Italy TST 2004).'),
 16:P0('Οι $f:\\mathbb{R}\\to\\mathbb{R}$ με $f(f(x)+y)=2x+f(f(y)-x)$ (Italy TST 2003).'),
 17:P0('Από $f(x+24)\\le f(x)+24$ και $f(x+77)\\ge f(x)+77$ προκύπτει $f(x+1)=f(x)+1$ (Italy TST 1995).'),
 18:P0('Οι $f:[0,1]\\to\\mathbb{R}$ με $|x-y|^2\\le|f(x)-f(y)|\\le|x-y|$.'),
 19:P0('Πόσες ρίζες έχει η εξίσωση $\\int_0^{\\pi/2}e^x\\cos(x+a)dx=0$ στο $[0,2\\pi)$;'),
 20:P0('Δύο ολυμπιακά ολοκληρώματα από τη Ρουμανία (2012).'),
 22:P0('Μια απόδειξη χωρίς λόγια για την παράγωγο του ημιτόνου.'),
 23:P0('Αν τα ολοκληρώματα $\\int_0^1f(\\sin(x+a))dx$ ή $\\int_0^1f(\\sin nx)dx$ μηδενίζονται, τότε $f=0$.'),
 24:P0('Να αποδειχθεί ότι $\\int_0^1\\frac{4x^3(1+x^{8024})}{(1+x^4)^{2008}}dx=\\frac{1}{2007}$.'),
 25:P0('Η άσκηση του μήνα (Φεβρουάριος 2013): ένα πλήρες 4ο θέμα με κυρτότητα και λογαρίθμους.'),
 26:P0('Οι $f:\\mathbb{R}\\to\\mathbb{R}$ με $f(x^2+y+f(y))=2y+f^2(x)$ (Βουλγαρία 2003).'),
 27:P0('Οι $f:\\mathbb{R}^+\\to\\mathbb{R}^+$ με $f(x+y)-f(x-y)=4\\sqrt{f(x)f(y)}$ (Βουλγαρία 2006).'),
 28:P0('Πότε ισχύει ο «λανθασμένος» κανόνας $(fg)\'=f\'g\'$;'),
 29:P0('Αν $f(f(x))=x^2-x+1$, πόσο είναι το $f(0)$; (Baltic Way 2011)'),
 30:P0('Αν $\\lim_{x\\to+\\infty}(f(x)+f\'(x))=0$, τότε $\\lim_{x\\to+\\infty}f(x)=0$.'),
 31:P0('Ποιος αριθμός είναι μεγαλύτερος, ο $e^{\\pi}$ ή ο $\\pi^{e}$;'),
 32:P0('Οι συνεχείς $f$ με $f(3x-2)\\le f(x)\\le f(2x-1)$ (Tuymaada 2002).'),
 33:P0('Το όριο του $\\int_0^\\pi\\frac{\\sin x}{1+\\cos^2nx}dx$ όταν $n\\to\\infty$ (Schweitzer 1949).'),
 34:P0('Μια συναρτησιακή εξίσωση με $f(0)=0$ και $f(1)=2013$ (Βιετνάμ 2013).'),
 36:P0('Σχεδίαση γραφικής παράστασης με τη βοήθεια των παραγώγων, σε βίντεο (στα αγγλικά).'),
 37:P0('Αν $f(x^2+x+3)+2f(x^2-3x+5)=6x^2-10x+17$, πόσο είναι το $f(2009)$;'),
 38:P0('Οι $f$ με $f\\left(\\frac{x-3}{x+1}\\right)+f\\left(\\frac{3+x}{1-x}\\right)=x$ (Κόσοβο 2011).'),
 39:P0('Άθροισμα και γινόμενο άρτιων και περιττών συναρτήσεων.'),
 40:P0('Οι $f:\\mathbb{Q}^+\\to\\mathbb{R}$ με $f(x)+f(y)+2xyf(xy)=\\frac{f(xy)}{f(x+y)}$ (Γερμανία 2006).'),
 41:P0('Να βρεθεί το όριο $\\lim_{x\\to0^+}\\left(x^x-\\sin^xx\\right)$.'),
 42:P0('Το ολοκλήρωμα $\\int_a^b\\frac{x^p}{\\sqrt{(x-a)(b-x)}}dx$.'),
 43:P0('Η εξίσωση $f(f(\\cdots f(x)\\cdots))=0$ με $f(x)=x^2+2007x+1$ έχει πραγματική λύση (Βραζιλία 2007).'),
 45:PDFI('«Τα 13 βήματα στο Διαφορικό Λογισμό»: μαθήματα, ερωτήσεις θεωρίας και 176 ασκήσεις'),
 46:P0('Η άσκηση του μήνα (Ιανουάριος 2013): ένα πλήρες 4ο θέμα με ολοκληρωτική εξίσωση.'),
 47:P0('Τέσσερα αόριστα ολοκληρώματα, ανάμεσά τους τα $\\int\\frac{dx}{x^4+1}$ και $\\int\\sqrt{\\tan\\theta}\\,d\\theta$.'),
 48:P0('Διαγωνίσματα και φυλλάδια ασκήσεων για τις τρεις τάξεις του Λυκείου, σε αρχεία PDF.')}
FULL={}
PRE={25:RX(r'<div>\n<div style="color: #333333;[^"]*">\n<span style="background-color: #134f5c; color: white;">&nbsp;Το 4ο Θέμα.*?Χατζόπουλου</span></span></div>\n</div>\n',''),
 46:RX(r'<div>\n<div>\n<div style="color: #333333;[^"]*">\n<span style="background-color: #134f5c; color: white;">&nbsp;Το 4ο Θέμα.*?για να δείτε τη λύση\.</div>\n</div>\n',''),
 47:RX(r'Κάντε κλικ <a href="https://dl\.dropbox\.com/u/77659381/[^"]*Integrate\.pdf">εδώ</a>\.<br />\n',''),
 31:RX(r'(<div dir="ltr" style="text-align: left;" trbidi="on">\n)',r'\1<div style="text-align: justify;">Χωρίς υπολογιστή, να αποδειχθεί ότι $e^{\\pi}&gt;\\pi^{e}$.</div>\n'),
 45:RX(r'https://www\.box\.com/shared/b5z5lfb400pks81qoo23','https://app.box.com/s/b5z5lfb400pks81qoo23'),
 36:RX(r'http://www\.khanacademy\.org/embed_video\?v=zC_dTaEY2AY','https://www.youtube.com/embed/zC_dTaEY2AY'),
 42:RX(r'<span style="background-color: #38761d;[^"]*">Διασκεδαστικά Μαθηματ</span>.*?<span style="color: white;">&nbsp;</span></span>(?=</div>)',''),
 12:RX(r'http://www\.youtube\.com/watch\?v=4n6aB4aasyg','https://www.youtube.com/watch?v=4n6aB4aasyg')}
FIMG={}
TY={2:[('\\cos^2 h x','\\cosh^2 x')],
 8:[('\\int_x^{x+1}f(t)dt','\\int_x^{x+h}f(t)dt'),('= Eμβαδόν','= Εμβαδόν'),('$(\\int_0^xlntdt)\'=lnx$','$(\\int_0^x\\ln t\\,dt)\'=\\ln x$, $x&gt;0$'),('ημ^{2}tdt)\'=ημ^2{x}','ημ^{2}t\\,dt)\'=ημ^2{x}'),('F\'(x)=lim_{h','F\'(x)=\\lim_{h'),('$(\\int_0^{x^3}lntdt)\'=(lnx^3)\\cdot(x^3)\'=(3lnx)3x^2=9x^2lnx$','$(\\int_0^{x^3}\\ln t\\,dt)\'=(\\ln x^3)\\cdot(x^3)\'=(3\\ln x)3x^2=9x^2\\ln x$')],
 10:[('$\\frac{d}{v}$','$\\frac{d}{υ}$'),('είναι d km','είναι $d$ km')],
 11:[('Να αποδειχθεί ότι<br />','Αν $a,b&gt;0$ και $0&lt;t&lt;1$, να αποδειχθεί ότι<br />'),('$y = x^t+ tx + t$','$g(x) = x^t-tx+t-1$')],
 13:[('$x,y\\mathbb{R}$','$x,y\\in\\mathbb{R}$')],
 23:[('συνάρτηση&nbsp;$F: [-1,1]\\rightarrow\\mathbb{R}$','συνάρτηση&nbsp;$f: [-1,1]\\rightarrow\\mathbb{R}$'),('{f (\\ sin (x + a))}','{f (\\sin (x + α))}'),('τότε $F(x) = 0$','τότε $f(x) = 0$')],
 24:[('{(1+x^4)^{2008}}=\\frac','{(1+x^4)^{2008}}dx=\\frac')],
 30:[('\\lim_{x\\to \\infty}(f(x)+f\'(x))=0\\Rightarrow\\displaystyle\\lim_{x\\to \\infty}(f(x)=0','\\lim_{x\\to +\\infty}(f(x)+f\'(x))=0\\Rightarrow\\displaystyle\\lim_{x\\to +\\infty}f(x)=0')],
 40:[('$f: Q^{+}\\rightarrow\\mathbb{R}$','$f: \\mathbb{Q}^{+}\\rightarrow\\mathbb{R}$'),('Q^{+}$','\\mathbb{Q}^{+}$')],
 41:[('\\lim_{x\\to 0}({{x}^{x}}','\\lim_{x\\to 0^+}({{x}^{x}}')],
 42:[('\\mathrm dx$</span>.','\\mathrm dx$</span>, όπου $a&lt;b$ και $p$ φυσικός αριθμός.')],
 47:[('\\sqrt {tanθ}dθ','\\sqrt {\\tan θ}\\,dθ'),('\\sqrt {cotθ}dθ','\\sqrt {\\cot θ}\\,dθ')]}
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
TITLE={0: '∫ Ορισμένο ολοκλήρωμα (9-10)', 1: '∫ Ορισμένο ολοκλήρωμα (11-12-13-14)', 2: '∫ Ορισμένο ολοκλήρωμα (7-8)', 3: '∫ Ορισμένο ολοκλήρωμα (5-6)', 4: '∫ Ορισμένο ολοκλήρωμα (4)', 5: '∫ Ολοκλήρωμα: Διπλή ανισότητα (Ι)', 6: '∫ Ολοκλήρωμα: (f(2006))²⁰⁰⁵', 8: '∫ Συνάρτηση ολοκλήρωμα', 9: '📈 Ανάλυση: Το γενικευμένο θεώρημα μέσης τιμής', 10: '📈 Ανάλυση: Θα φτάσει;', 11: '🧮 Ανισότητα Young', 12: '🎵 Το τραγούδι του θεμελιώδους θεωρήματος του ολοκληρωτικού λογισμού', 13: '📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 44', 14: '📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 43', 15: '📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 42', 16: '📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 41', 17: '📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 40', 18: '📈 Ανάλυση: f(x)=;', 19: '∫ Ολοκλήρωμα: Πλήθος ριζών', 20: '∫ Ολοκλήρωμα: Ολυμπιακά ολοκληρώματα (Ι)', 22: '📈 Ανάλυση: (sin x)′ = cos x χωρίς λόγια', 23: '∫ Ολοκλήρωμα: f: [−1, 1] → ℝ', 24: '∫ Ορισμένο ολοκλήρωμα (3)', 25: '📈 Ανάλυση: Η Άσκηση του Μήνα - Φεβρουάριος 2013', 26: '📈 Ανάλυση: f: ℝ → ℝ', 27: '📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 35', 28: '📈 Ανάλυση: (f·g)′ = f′·g′', 29: '📈 Ανάλυση: f(0)=;', 30: '📈 Ανάλυση: lim f(x) = 0', 31: '📈 Ανάλυση: e^π>πᵉ', 32: '📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 34', 33: '📈 Ανάλυση: Όριο - 3', 34: '📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 33', 36: '🎥 Σχεδίαση γραφικής παράστασης με παραγώγους (βίντεο)', 37: '📈 Ανάλυση: f(2009)', 38: '📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 31', 39: '📈 Πράξεις με άρτιες και περιττές συναρτήσεις', 40: '📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 30', 41: '📈 Ανάλυση: Όριο', 42: '∫ Ορισμένο ολοκλήρωμα (2)', 43: '📈 Ανάλυση: Μία τουλάχιστον', 45: '📚 «Τα 13 βήματα στο Διαφορικό Λογισμό» - Γ΄ Λυκείου (PDF)', 46: '📈 Ανάλυση: Η Άσκηση του Μήνα - Ιανουάριος 2013', 47: '∫ Ολοκλήρωμα: Αόριστα ολοκληρώματα', 48: '📈 Ανάλυση: Διαγωνίσματα και φυλλάδια ασκήσεων'}
D={0: 'Να υπολογιστούν τα ολοκληρώματα ∫ dx/(sin x √(1 − cos x)) από π/2 έως 2π/3 και ∫₀¹ x²⁰⁰⁵e^(−x²) dx.', 1: 'Τέσσερα ολοκληρώματα: ∫₀ᵃ √(2ax − x²) dx, ένα όριο ολοκληρώματος, ∫₀^(π/2) cos²⁰⁰⁴x cos 2004x dx και ∫₀^(π/2) sin 2005x/sin x dx.', 2: 'Να υπολογιστούν τα ∫₀¹ e^(x + eˣ + e^(eˣ) + e^(e^(eˣ))) dx και ∫ dx/(cosh²x √(1 − 2a tanh x + a²)) από −ln 2 έως 0.', 3: 'Να υπολογιστούν τα ολοκληρώματα ∫₀^(π/4) x cos 5x/cos x dx και ∫ |x − a − π| sin(x/2) dx από −π + a έως 3π + a.', 4: 'Να υπολογιστεί το ∫ dx/(x ln x · ln(ln x) · ln(ln(ln x))) από e^(e^e) έως e^(e^(e^e)).', 5: 'Να αποδειχθεί ότι (π − 6 + 2√3)/12 ≤ ∫ ln(1 + cos 2x) dx ≤ (2 − √3)/4, με ολοκλήρωση από π/6 έως π/4.', 6: 'Αν f(x) > 0 για x ≥ 0 και (f(x))²⁰⁰⁶ = ∫₀ˣ f(t)dt + 1, να βρεθεί η τιμή (f(2006))²⁰⁰⁵.', 8: 'Αν η f είναι συνεχής στο Δ και α ∈ Δ, η F(x) = ∫ₐˣ f(t)dt είναι παράγουσα της f. Εποπτική εξήγηση και παραδείγματα.', 9: 'Το γενικευμένο θεώρημα μέσης τιμής (Cauchy): υπάρχει ξ ∈ (α, β) με (f(β) − f(α))/(g(β) − g(α)) = f′(ξ)/g′(ξ).', 10: 'Ένα αυτοκίνητο καλύπτει κάθε φορά τη μισή από την απόσταση που απομένει. Θα φτάσει ποτέ; Ένα παράδοξο τύπου Ζήνωνα.', 11: 'Αν a, b > 0 και 0 < t < 1, να αποδειχθεί η ανισότητα Young a¹⁻ᵗbᵗ ≤ (1 − t)a + tb, με υπόδειξη για την απόδειξη.', 12: 'Ένα τραγούδι στο YouTube για το θεμελιώδες θεώρημα του ολοκληρωτικού λογισμού.', 13: 'Να βρεθούν όλες οι f: ℝ → ℝ για τις οποίες f(xy + f(x)) = xf(y) + f(x) για κάθε x, y ∈ ℝ (Italy TST 2007).', 14: 'Να βρεθούν όλες οι f: ℤ → ℤ για τις οποίες f(m − n + f(n)) = f(m) + f(n) για όλους τους ακεραίους m, n (Italy TST 2006).', 15: 'Να βρεθούν οι f: ℕ → ℕ με (2ᵐ + 1)f(n)f(2ᵐn) = 2ᵐf(n)² + f(2ᵐn)² + (2ᵐ − 1)²n για κάθε m, n (Italy TST 2004).', 16: 'Να βρεθούν όλες οι f: ℝ → ℝ για τις οποίες f(f(x) + y) = 2x + f(f(y) − x) για κάθε x, y ∈ ℝ (Italy TST 2003).', 17: 'Αν f(x + 24) ≤ f(x) + 24 και f(x + 77) ≥ f(x) + 77 για κάθε x ∈ ℝ, να αποδειχθεί ότι f(x + 1) = f(x) + 1 (Italy TST 1995).', 18: 'Να βρεθούν όλες οι f: [0, 1] → ℝ με |x − y|² ≤ |f(x) − f(y)| ≤ |x − y| για κάθε x, y ∈ [0, 1] (Ρουμανία 2011).', 19: 'Να βρεθεί το πλήθος των ριζών της εξίσωσης ∫₀^(π/2) eˣ cos(x + a) dx = 0, όπου 0 ≤ a < 2π.', 20: 'Ένα όριο ολοκληρώματος ρητής συνάρτησης και η ανισότητα |∫₀¹ f(t)dt| < 1/4 όταν f(0) = f(1) = 0 και |f′| ≤ 1.', 22: 'Μια απόδειξη χωρίς λόγια ότι η παράγωγος του ημιτόνου είναι το συνημίτονο, με τον μοναδιαίο κύκλο.', 23: 'Αν η f: [−1, 1] → ℝ είναι συνεχής και ∫₀¹ f(sin(x + α))dx = 0 για κάθε α, τότε f = 0. Ανάλογα με ∫₀¹ f(sin nx)dx.', 24: 'Να αποδειχθεί ότι ∫₀¹ 4x³(1 + (x⁴)²⁰⁰⁶)/(1 + x⁴)²⁰⁰⁸ dx = 1/2007.', 25: 'Η άσκηση του μήνα (Φεβρουάριος 2013): f·f″ > (f′)² > 0, f(x) + f(−x) = f(x)f(−x), κυρτότητα, ανισότητες και εξισώσεις.', 26: 'Να βρεθούν όλες οι f: ℝ → ℝ με f(x² + y + f(y)) = 2y + [f(x)]² (Bulgaria TST 2003).', 27: 'Αν f: ℝ⁺ → ℝ⁺ με f(x + y) − f(x − y) = 4√(f(x)f(y)) για x > y > 0, να αποδειχθεί ότι f(2x) = 4f(x) και να βρεθούν όλες οι f.', 28: 'Για f(x) = e^(−x²), να βρεθεί μη μηδενική g και διάστημα γύρω από το 0 όπου ισχύει ο λανθασμένος κανόνας (f·g)′ = f′·g′.', 29: 'Αν f: ℝ → ℝ και f(f(x)) = x² − x + 1 για κάθε πραγματικό x, να βρεθεί το f(0) (Baltic Way 2011).', 30: 'Αν η f: ℝ → ℝ είναι παραγωγίσιμη και lim(f(x) + f′(x)) = 0 όταν x → +∞, να αποδειχθεί ότι lim f(x) = 0.', 31: 'Ποιος αριθμός είναι μεγαλύτερος, ο e^π ή ο πᵉ; Να αποδειχθεί χωρίς υπολογιστή ότι e^π > πᵉ.', 32: 'Να βρεθούν όλες οι συνεχείς στο ℝ συναρτήσεις με f(3x − 2) ≤ f(x) ≤ f(2x − 1) για κάθε πραγματικό x (Tuymaada 2002).', 33: 'Να βρεθεί το όριο του ∫₀^π sin x/(1 + cos²nx) dx όταν n → ∞ (διαγωνισμός Miklós Schweitzer 1949).', 34: 'Να βρεθούν οι f: ℝ → ℝ με f(0) = 0, f(1) = 2013 και (x − y)(f(f²(x)) − f(f²(y))) = (f(x) − f(y))(f²(x) − f²(y)).', 36: 'Βίντεο (στα αγγλικά) για τη σχεδίαση της γραφικής παράστασης μιας συνάρτησης με τη βοήθεια της πρώτης και της δεύτερης παραγώγου.', 37: 'Αν f(x² + x + 3) + 2f(x² − 3x + 5) = 6x² − 10x + 17 για κάθε x, να βρεθεί το f(2009) (Κιργιζία 2009).', 38: 'Να βρεθούν όλες οι f: ℝ → ℝ με f((x − 3)/(x + 1)) + f((3 + x)/(1 − x)) = x για κάθε x ≠ ±1 (Κόσοβο 2011).', 39: 'Πότε το άθροισμα και το γινόμενο άρτιων και περιττών συναρτήσεων είναι άρτια ή περιττή συνάρτηση, με γραφικές παραστάσεις.', 40: 'Να βρεθούν όλες οι f: ℚ⁺ → ℝ με f(x) + f(y) + 2xyf(xy) = f(xy)/f(x + y) για κάθε x, y ∈ ℚ⁺ (Γερμανία 2006).', 41: 'Να βρεθεί το όριο της παράστασης xˣ − (sin x)ˣ όταν το x τείνει στο 0 από θετικές τιμές.', 42: 'Να υπολογιστεί το ολοκλήρωμα ∫ₐᵇ xᵖ/√((x − a)(b − x)) dx, όπου a < b και p φυσικός αριθμός.', 43: 'Για f(x) = x² + 2007x + 1, η εξίσωση f(f(…f(x)…)) = 0 με n εφαρμογές της f έχει πραγματική λύση (Βραζιλία 2007).', 45: '«Τα 13 βήματα στο Διαφορικό Λογισμό» για τη Γ΄ Λυκείου: 13 μαθήματα, 34 ερωτήσεις θεωρίας, 176 άλυτες ασκήσεις και κατηγορίες ασκήσεων.', 46: 'Η άσκηση του μήνα (Ιανουάριος 2013): ολοκληρωτική εξίσωση με λύση f(x) = x⁴ − 4x + 2, ελάχιστο, ανισότητα και όριο.', 47: 'Να υπολογιστούν τα αόριστα ολοκληρώματα ∫ dx/(x³ + 1), ∫ dx/(x⁴ + 1), ∫ √(tan θ) dθ και ∫ √(cot θ) dθ.', 48: 'Διαγωνίσματα και φυλλάδια ασκήσεων για την Α΄, τη Β΄ και τη Γ΄ Λυκείου, μεταξύ άλλων στα όρια και τη συνέχεια.'}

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
