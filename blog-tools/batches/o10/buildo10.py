"""o10: Ολοκληρώματα 2012–1/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={24:'ΒΙΒΛΙΟ «3,000 Solved Problems in Calculus» (Schaum): ο μόνος σύνδεσμος, PDF στο mim.ac.mw, δεν υπάρχει πια (το domain δεν απαντά) και ήταν πειρατικό αντίγραφο',
 31:'Εισήγηση Κ. Αθανασιάδη (Heaviside/πινακοειδής ολοκλήρωση): το αρχείο στο Drive είναι 404',
 35:'Διπλωματική Α. Παντερή: το PDF στο math.uoc.gr δεν υπάρχει πια (404 και στη νέα διεύθυνση)',
 49:'«Ολοκληρώματα Darboux και Riemann»: οι σημειώσεις στο users.auth.gr καταργήθηκαν (ανακατεύθυνση στην ανακοίνωση κατάργησης)'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'485523453593638274':'o5#13 (2024-09-09) νεότερο του o10#8 (2023-12-28): ∫₀^∞ dx/(1 + x^φ)^φ = 1',
 '7740001266598287217':'o8#24 Wirtinger (2024-03-20) νεότερο του o10#20 (2023-01-05, ίδια εικόνα)',
 '4429466710721798071':'o3#48 (2025-03-12) νεότερο του o10#22 (2022-05-31): ποιο ολοκλήρωμα είναι μεγαλύτερο, x²⁰¹⁵ ή x²⁰¹⁶',
 '1920425616732061135':'o9#4 (2024-02-19) νεότερο του o10#29 (2016-08-05): ελάχιστη τιμή ∫(f′)²/∫f²',
 '4465584725454399948':'o9#13 Εικοσιδωδεκάεδρον (2024-02-10) νεότερο του o10#27 (2019-11-28, ίδιο τεύχος 21)',
 '7350683282736828095':'o9#19 Japan inequality (2024-02-06) νεότερο του o10#36 (2013-06-29)',
 '471086209240730188':'o1#13 (2026-09-14) νεότερο του o10#46 (2013-01-22): ∫ (sin x/(1 + x⁴) + 1) dx από −4π√2 έως 4π√2',
 '8832229147107971885':'o1#15 (2026-09-13) νεότερο του o10#47 (2013-01-22, Harvard/MIT 1998): √(e^∫f)',
 '6669187826155159415':'2026/01 «Ποιο είναι το PIN;» (ετικέτα Χιούμορ) νεότερο του o10#9 (2023-11-30, ίδιο viral ολοκλήρωμα)'}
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
A=ADD
PRE={0:A('\\int\\frac{(1+x)^2}{x(1+x^2)}\\,dx'),1:A('\\int\\frac{x+2019}{(x-2000)^3}\\,dx'),2:A('\\int(x^2+2)\\sin(x^3+6x+7)\\cos(x^3+6x+7)\\,dx'),
 3:A('\\int(x+\\cos 2x)(x^2+\\sin 2x)^3\\,dx'),4:A('\\int\\frac{(\\sqrt x+\\sqrt2)^5}{\\sqrt x}\\,dx'),8:A('\\int_0^{\\infty}\\frac{dx}{(1+x^{\\varphi})^{\\varphi}}=1'),
 9:A('\\int_0^1\\frac{3x^3-x^2+2x-4}{\\sqrt{x^2-3x+2}}\\,dx'),11:A('I=\\int_0^1\\left(x^{7/6}+4x^{2/3}\\right)^{-3/4}dx'),
 45:A('\\int_{-2}^{2}\\int_{-\\sqrt{4-x^2}}^{\\sqrt{4-x^2}}(2x-y)\\,dy\\,dx')}
FIMG={}
TY={37:[('b) Υπάρχει $ a\\in\\left[\\frac{\\pi }{4},\\frac{\\pi }{2}\\right] $, τέτοιο ώστε<br />\n<div>\n$ \\int_{0}^{\\frac{\\pi }{2}}{\\left( f\\left( x\\right)-f\\left(\\frac{\\pi }{4}\\right)\\right)}\\left(\\sin x-\\cos x\\right)dx\\ge 0$.',
         'b) Υπάρχει $ a\\in\\left[\\frac{\\pi }{4},\\frac{\\pi }{2}\\right] $, τέτοιο ώστε<br />\n<div>\n$ \\int_{0}^{a} f(x)\\sin x\\,dx=\\int_{0}^{a} f(x)\\cos x\\,dx$.')],
 25:[('<br /><p>\nΚάντε κλικ στην εικόνα.\n','<p>Κάντε κλικ στην εικόνα.</p>\n')],
 42:[('\\cos^{1004}x\\text{d}x\\cdot$','\\cos^{1004}x\\text{d}x$')],
 48:[('Έστω ${x} = x − ⌊x⌋$','Έστω $\\{x\\} = x - \\lfloor x\\rfloor$')],
 18:[(re.compile(r'<a href="https://en1gm4th5\.wordpress\.com/around-pi-2/">(.*?)</a>'),'\\1')]}
GL=[('Nα ','Να '),('To ολ','Το ολ'),('Kάντε','Κάντε'),('Eλάχιστη','Ελάχιστη'),('Toυ ','Του '),('Tου ','Του '),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),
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
TITLE={0: '∫ Το ολοκλήρωμα ∫ (1 + x)²/(x(1 + x²)) dx', 1: '∫ Το ολοκλήρωμα ∫ (x + 2019)/(x − 2000)³ dx', 2: '∫ Το ολοκλήρωμα ∫ (x² + 2) sin(x³ + 6x + 7) cos(x³ + 6x + 7) dx', 3: '∫ Το ολοκλήρωμα ∫ (x + cos 2x)(x² + sin 2x)³ dx', 4: '∫ Το ολοκλήρωμα ∫ (√x + √2)⁵/√x dx', 5: '∫ Έντεκα ορισμένα ολοκληρώματα για εξάσκηση', 6: '∫ Ένα ολοκλήρωμα με λογάριθμο στον εκθέτη: ∫ x^(log_(x²+x+1) x³) dx', 7: '🌀 Όγκος στερεού εκ περιστροφής ανάμεσα στις y = x και y = √x', 8: '∫ Να αποδειχθεί ότι ∫₀^∞ dx/(1 + x^φ)^φ = 1', 9: '😄 Ποιο είναι το PIN; Το viral ολοκλήρωμα του ATM', 10: '∫ Ολοκλήρωμα τριγωνομετρικής συνάρτησης με sin 7x και cos 7x', 11: '∫ Το ολοκλήρωμα ∫₀¹ (x^(7/6) + 4x^(2/3))^(−3/4) dx', 12: '∫ Ολοκλήρωμα: 22/7 > π', 13: '∫ Να αποδειχθεί ότι ∫₁³ (3 − x)⁷(x − 1)⁷ dx = (7!)²·2¹⁵/15!', 14: '📄 Όγκοι με ολοκλήρωση (PDF)', 15: '🎬 Πώς γεννήθηκε το σύμβολο ∫ στις 29 Οκτωβρίου 1675 (βίντεο)', 16: '🌹 Εμβαδόν ανάμεσα στο ρόδο r = 2sin 2θ και τον κύκλο r = 1', 17: '🧮 Αριθμομηχανή προσέγγισης ολοκληρωμάτων (mathsisfun)', 18: '∫ Ο ορισμός του αριθμού π από τον Karl Weierstrass', 19: '📄 Το ολοκλήρωμα Riemann (PDF)', 20: '∫ Η ανισότητα του Wirtinger', 21: '📚 Exercises and Problems in Calculus (J. M. Erdman, PDF)', 22: '∫ Σύγκριση: ποιο ολοκλήρωμα είναι μεγαλύτερο;', 23: '∫ Ολοκλήρωμα: logloglog', 25: '🧮 Υπολογισμός ολοκληρωμάτων online, με βήματα και γραφήματα', 26: '∫ Ο κανόνας του Simpson', 27: '📘 Περιοδικό «Εικοσιδωδεκάεδρον» τ. 21: Ανισότητες με ολοκληρώματα', 28: '🧮 Αθροίσματα Riemann και ορισμένο ολοκλήρωμα με το GeoGebra', 29: '∫ Ελάχιστη τιμή του λόγου ∫(f′)²/∫f² με f(0) = f(1) = 0', 30: '∫ Αόριστο ολοκλήρωμα του Titu Andreescu', 32: '∫ Το ολοκλήρωμα ∫₀^(π/2) dx/(1 + tan^√2 x)', 33: '∫ Απόδειξη της ανισότητας αριθμητικού–γεωμετρικού μέσου με ολοκλήρωμα', 34: '∫ Ολοκλήρωμα: Μηδέν = Ένα; Βρείτε το λάθος', 36: '∫ Ολοκλήρωμα: 2006/2005', 37: '🏅 Ρουμανία 2013: ολοκλήρωμα με γνησίως αύξουσα συνάρτηση', 38: '∫ Ελάχιστη τιμή του ∫₀¹ (√(1 − x) − ax − b)² dx', 39: '🌀 Όγκος στερεού εκ περιστροφής (ΙΙ)', 40: '∭ Θεώρημα Fubini για τριπλά ολοκληρώματα: αλλαγή σειράς', 41: '∬ Θεώρημα Fubini (I)', 42: '🏅 Ολυμπιακά ολοκληρώματα (ΙΙ): Μολδαβία 2008', 43: '🏅 Ρουμανία 2010: παραγωγίσιμη f στο [0,1] με f(0) = f(1) και ∫f = 0', 44: '🌀 Όγκος στερεού εκ περιστροφής (Ι): ανάμεσα στις y = x² και y = x³', 45: '∬ Ένα διπλό ολοκλήρωμα σε κυκλικό δίσκο', 46: '🏅 Harvard–MIT Calculus (2): f″ = 0 και ένα συμμετρικό ολοκλήρωμα', 47: '🏅 Harvard–MIT Calculus (1): άπειρη σειρά και ολοκλήρωμα', 48: '∫ Ολοκλήρωμα του κλασματικού μέρους: ∫₀¹ {1/x}² dx'}
D={0: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ (1 + x)²/(x(1 + x²)) dx, αναπτύσσοντας τον αριθμητή και διασπώντας το κλάσμα.', 1: 'Υπολογισμός του ∫ (x + 2019)/(x − 2000)³ dx με την αντικατάσταση u = x − 2000. Λυμένο βήμα βήμα.', 2: 'Υπολογισμός του ∫ (x² + 2) sin(x³ + 6x + 7) cos(x³ + 6x + 7) dx με την αντικατάσταση u = sin(x³ + 6x + 7).', 3: 'Υπολογισμός του ∫ (x + cos 2x)(x² + sin 2x)³ dx με την αντικατάσταση u = x² + sin 2x. Λυμένο βήμα βήμα.', 4: 'Υπολογισμός του ∫ (√x + √2)⁵/√x dx με την αντικατάσταση u = √x + √2. Το αποτέλεσμα είναι (√x + √2)⁶/3 + C.', 5: 'Έντεκα ορισμένα ολοκληρώματα για εξάσκηση: sin x/x, e^(−x²) sin(e^(x²))/x, ln(sin x)/sin x και άλλα γενικευμένα ολοκληρώματα.', 6: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ x^(log_(x² + x + 1) x³) dx, με τις ιδιότητες των λογαρίθμων.', 7: 'Ο όγκος του στερεού που σχηματίζεται περιστρέφοντας την περιοχή ανάμεσα στις y = x και y = √x γύρω από τον άξονα y, με λύση και αρχείο GeoGebra.', 8: 'Όπου φ ο χρυσός αριθμός, να αποδειχθεί ότι ∫₀^∞ dx/(1 + x^φ)^φ = 1. Η ιδιότητα φ² = φ + 1 είναι το κλειδί.', 9: 'Το viral σημείωμα: «πάρε την κάρτα μου, PIN: ∫₀¹ (3x³ − x² + 2x − 4)/√(x² − 3x + 2) dx». Μπορείτε να βρείτε το PIN;', 10: 'Δίνεται η f(x) = sin 3x/((cos 7x + cos x)² + (sin 7x + sin x)²). Ο παρονομαστής απλοποιείται με τριγωνομετρικούς τύπους.', 11: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ (x^(7/6) + 4x^(2/3))^(−3/4) dx, βγάζοντας κοινό παράγοντα και με κατάλληλη αντικατάσταση.', 12: 'Η απόδειξη του Putnam 1968 ότι 22/7 > π: το ∫₀¹ x⁴(1 − x)⁴/(1 + x²) dx είναι θετικό και ισούται με 22/7 − π.', 13: 'Να αποδειχθεί ότι ∫₁³ (3 − x)⁷(x − 1)⁷ dx = (7!)²·2¹⁵/15!, με αλλαγή μεταβλητής και τη συνάρτηση βήτα.', 14: 'Σημειώσεις του RIT για τον υπολογισμό όγκων με ολοκληρώματα: μέθοδοι των δίσκων, των δακτυλίων και των κυλινδρικών κελυφών.', 15: 'Βίντεο για τη γέννηση του συμβόλου ∫: ο Leibniz το χρησιμοποίησε πρώτη φορά στις 29 Οκτωβρίου 1675, ως επιμηκυσμένο S (summa).', 16: 'Να υπολογιστεί το εμβαδόν της περιοχής του ρόδου r = 2sin 2θ που βρίσκεται έξω από τον κύκλο r = 1, με λύση και αρχείο GeoGebra.', 17: 'Διαδραστικό εργαλείο για την προσέγγιση του εμβαδού κάτω από καμπύλη με αθροίσματα Riemann, τραπέζια και τη μέθοδο Simpson.', 18: 'Ο Karl Weierstrass όρισε το 1841 τον αριθμό π ως ολοκλήρωμα: π = ∫₋₁¹ dx/√(1 − x²), το μισό μήκος του μοναδιαίου κύκλου.', 19: 'Σημειώσεις για το ολοκλήρωμα Riemann: πώς ο υπολογισμός εμβαδών οδηγεί στον ορισμό του ολοκληρώματος με αθροίσματα, σε αρχείο PDF.', 20: 'Η ανισότητα του Wirtinger για περιοδικές συναρτήσεις με συνεχή παράγωγο: το ∫|f − c|² φράσσεται από σταθερά επί ∫|f′|², όπου c η μέση τιμή.', 21: 'Το ελεύθερα διαθέσιμο βιβλίο ασκήσεων «Exercises and Problems in Calculus» του John M. Erdman (Portland State University).', 22: 'Ποιο είναι μεγαλύτερο: ∫₀^∞ dx/((1 + x²)(1 + x²⁰¹⁵)) ή ∫₀^∞ dx/((1 + x²)(1 + x²⁰¹⁶)); Η αντικατάσταση x → 1/x δίνει την απάντηση.', 23: 'Να υπολογιστεί το γενικευμένο ολοκλήρωμα από e^(eᵉ) έως ∞ της 1/(x log x log log x (log log log x)^(4/3)). Συγκλίνει;', 25: 'Το Integral Calculator: διαδικτυακό εργαλείο που υπολογίζει αόριστα και ορισμένα ολοκληρώματα δείχνοντας βήμα βήμα τη λύση.', 26: 'Ο κανόνας του Simpson για την αριθμητική ολοκλήρωση: προσέγγιση της συνάρτησης με παραβολές. Πήρε το όνομά του από τον Thomas Simpson.', 27: 'Άρθρο για ανισότητες με ολοκληρώματα από το τεύχος 21 του περιοδικού «Εικοσιδωδεκάεδρον» του mathematica.gr, σε αρχείο PDF.', 28: 'Διαδραστική εφαρμογή GeoGebra: δώστε συνάρτηση και άκρα και δείτε πώς τα αθροίσματα Riemann προσεγγίζουν το ορισμένο ολοκλήρωμα.', 29: 'Για f δύο φορές παραγωγίσιμη στο [0,1] με f(0) = f(1) = 0, να βρεθεί η ελάχιστη τιμή της παράστασης ∫₀¹(f′)²/∫₀¹ f².', 30: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ (5x² − x − 4)/(x⁵ + x⁴ + 1) dx, πρόβλημα του Titu Andreescu (University of Texas).', 32: 'Να υπολογιστεί το ολοκλήρωμα ∫₀^(π/2) dx/(1 + (tan x)^√2) με την αντικατάσταση x → π/2 − x. Το αποτέλεσμα είναι π/4.', 33: 'Απόδειξη της ανισότητας A.M. ≥ G.M. με ολοκλήρωμα: από το 0 ≤ ∫ₓᴳ (1/t − 1/G) dt προκύπτει η ανισότητα για n θετικούς αριθμούς.', 34: 'Με ολοκλήρωση κατά παράγοντες φαίνεται ότι ∫ dx/x = 1 + ∫ dx/x, άρα 0 = 1. Πού είναι το λάθος; Η σταθερά ολοκλήρωσης.', 36: 'Να αποδειχθεί ότι Σ (n ≥ 0) ∫₀¹ x⁴⁰¹¹(1 − x²⁰⁰⁶)^((n − 1)/2006) dx < 2006/2005. Από το «Today’s Calculation of Integral».', 37: 'Αν f γνησίως αύξουσα στο [0, π/2], να αποδειχθεί ότι ∫(f(x) − f(π/4))(sin x − cos x) dx ≥ 0 και μια συνέπεια. Ρουμανία 2013.', 38: 'Να βρεθούν τα a, b ώστε το ∫₀¹ (√(1 − x) − ax − b)² dx να γίνεται ελάχιστο. Πρόβλημα από το Japan «Calculation of Integral» 2005.', 39: 'Να βρεθεί ο όγκος ενός στερεού εκ περιστροφής που φαίνεται στο σχήμα, με τη μέθοδο των δίσκων ή των κελυφών.', 40: 'Το θεώρημα Fubini για τριπλά ολοκληρώματα σε ορθογώνιο παραλληλεπίπεδο: οι έξι δυνατές σειρές ολοκλήρωσης δίνουν το ίδιο αποτέλεσμα.', 41: 'Το θεώρημα Fubini: για συνεχή f στο ορθογώνιο [a,b]×[c,d], το διπλό ολοκλήρωμα υπολογίζεται με επαναλαμβανόμενα ολοκληρώματα σε οποιαδήποτε σειρά.', 42: 'Να υπολογιστούν το γινόμενο ∫cos¹⁰⁰³x dx · ∫cos¹⁰⁰⁴x dx στο [0, π/2] και το ∫₀^(π/4) (sin⁶2x + cos⁶2x) ln(1 + tan x) dx.', 43: 'Αν f(0) = f(1), ∫₀¹ f = 0 και f′(x) ≠ 1, να αποδειχθεί ότι η f(x) − x είναι γνησίως αύξουσα και ότι |Σ f(k/n)| < 1/2.', 44: 'Να βρεθεί ο όγκος του στερεού που σχηματίζεται από την περιστροφή της περιοχής ανάμεσα στις y = x² και y = x³.', 45: 'Να υπολογιστεί το διπλό ολοκλήρωμα της 2x − y στον δίσκο x² + y² ≤ 4. Η συμμετρία του δίσκου κάνει τον υπολογισμό στιγμιαίο.', 46: 'Δύο θέματα του Harvard–MIT 1999: βρείτε f με f″ = 0, f(0) = 19, f(1) = 99, και υπολογίστε το ∫ (sin x/(1 + x⁴) + 1) dx από −4π√2 έως 4π√2.', 47: 'Αν f(x) = 1 + x/2 + x²/4 + x³/8 + ⋯, να βρεθεί το √(e^(∫₀¹ f(x) dx)). Πρόβλημα του Harvard–MIT Math Tournament 1998.', 48: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ {1/x}² dx, όπου {x} = x − ⌊x⌋ το κλασματικό μέρος. Η απάντηση περιέχει τη σταθερά του Euler και το π.'}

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
