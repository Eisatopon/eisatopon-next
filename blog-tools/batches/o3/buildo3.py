"""o3: Ολοκληρώματα 3–7/2025. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={10:'Ελλιπής εκφώνηση («βαθμού 12» αντί για «το άθροισμα των συντελεστών των όρων άρτιου βαθμού είναι 12»· χωρίς αυτό δεν λύνεται)· η σωστή εκδοχή του ίδιου προβλήματος υπάρχει στην 2026/10/blog-post_171',
 20:'DUP νεότερο (2025-05-28) του #26 (2025-05-16): ίδιο ολοκλήρωμα MIT Integration Bee 2025 ∫₀¹ x²⁰²⁴(1 − x²⁰²⁵)²⁰²⁵ dx',
 37:'Ανεπιβεβαίωτος κύριος σύνδεσμος: PDF στο artofproblemsolving.com πίσω από Cloudflare (403, και στον browser)',
 41:'Ανεπιβεβαίωτος κύριος σύνδεσμος: PDF στο artofproblemsolving.com πίσω από Cloudflare (403, και στον browser)'}
DRAFT={40:'Το «ολοκλήρωμα» ∫ (e^(−x³)(sin x + cos x + tan x))^π / ln(1 + √(1 − x³)) dx στο ℝ δεν ορίζεται (√(1 − x³) για x > 1, πόλοι της tan, μη ακέραιη δύναμη αρνητικών)· αστείο χωρίς νόημα, παρουσιάζεται ως άσκηση'}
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
PRE={0:ADD('S=\\int_0^1\\Big(2^x-(1-x^2)\\Big)\\,dx'),2:ADD('\\int_{\\int_0^1 2x\\,dx}^{\\int_0^1 x^2\\,dx}(x+1)\\,dx'),5:ADD('\\int_0^{1.5}\\lfloor x^2\\rfloor\\,dx'),
 7:ADD('\\int_0^{\\infty}\\frac{\\sin^4 x}{x^2}\\,dx'),9:ADD('\\int_{-\\infty}^{\\infty}\\frac{\\cos x}{1+x^2}\\,dx=\\frac{\\pi}{e}'),
 14:ADD('\\int_0^1 x\\sqrt{x\\sqrt[3]{x\\sqrt[4]{x\\cdots}}}\\,dx'),15:ADD('\\int_0^1 2025x^3\\sqrt{2+x^2}\\,dx'),
 16:ADD('\\int_0^{\\pi}\\frac{dx}{\\sqrt{3-\\cos x}}=\\frac{\\Gamma^2(1/4)}{4\\sqrt{\\pi}}'),17:ADD('\\int_0^{\\pi/2}\\ln\\left(\\frac{9}{16}+\\cos^2x\\right)dx=0'),
 18:ADD('\\int_{-\\infty}^{+\\infty}\\frac{dx}{(1+x^2)\\sqrt{4+3x^2}}=\\frac{\\pi}{3}'),23:ADD('\\int_a^{2a}\\frac{e^x}{x}\\,dx=\\int_a^{2a}\\frac{e^x}{x^2}\\,dx'),
 25:ADD('\\int 3^{\\sqrt{2x+1}}\\,dx'),26:ADD('\\int_0^1 x^{2024}\\left(1-x^{2025}\\right)^{2025}dx'),27:ADD('\\int_0^{\\pi/4}\\cos(\\ln\\tan x)\\,dx'),
 31:ADD('\\int_0^{\\pi/2}\\cos^{31416}x\\,dx'),32:ADD('\\int_0^1\\frac{x^9}{\\sqrt{1-x^4}}\\,dx'),36:ADD('\\int_{-\\infty}^{\\infty}e^{-x^2}\\,dx=\\sqrt{\\pi}'),
 43:ADD('\\Omega=\\int_0^1\\frac{\\ln(1+x)}{(x+1)(x^2+1)}\\,dx'),44:ADD('\\int_0^{2\\pi}\\sqrt{1-\\cos^2x}\\,dx'),
 35:ADD('\\int_0^1\\!\\!\\int_0^1\\frac{dx\\,dy}{(1-xy)(1+x)(1+y)}=\\ln 2')}
FIMG={}
P6=('<h3>Απόδειξη</h3>\n<p>Η συνάρτηση \\(\\ln\\big(x+\\sqrt{x^2+1}\\big)\\) είναι παράγουσα της \\(\\dfrac{1}{\\sqrt{x^2+1}}\\), αφού</p>\n'
 '\\[\\Big(\\ln\\big(x+\\sqrt{x^2+1}\\big)\\Big)\'=\\frac{1+\\frac{x}{\\sqrt{x^2+1}}}{x+\\sqrt{x^2+1}}=\\frac{1}{\\sqrt{x^2+1}}.\\]\n'
 '<p>Επομένως</p>\n\\[\\int_0^{1/2}\\frac{dx}{\\sqrt{x^2+1}}=\\Big[\\ln\\big(x+\\sqrt{x^2+1}\\big)\\Big]_0^{1/2}=\\ln\\Big(\\frac12+\\sqrt{\\frac54}\\Big)-\\ln 1=\\ln\\frac{1+\\sqrt5}{2}=\\ln\\varphi.\\]\n'
 '<p>Άρα \\(\\ln\\varphi=\\displaystyle\\int_0^{1/2}\\frac{dx}{\\sqrt{x^2+1}}\\approx 0{,}4812\\). (Προσοχή: χωρίς τη ρίζα, \\(\\int_0^{1/2}\\frac{dx}{x^2+1}=\\arctan\\frac12\\approx0{,}4636\\), που <b>δεν</b> ισούται με \\(\\ln\\varphi\\).)</p>')
P19=('<div style="text-align: justify;">Θέτουμε \\(\\cos x=e^{-u}\\), οπότε \\(\\sin x\\,dx=e^{-u}\\,du\\), \\(\\ln(\\cos x)=-u\\), \\(\\sin^2x=1-e^{-2u}\\) και, όταν το \\(x\\) πηγαίνει από \\(0\\) έως \\(\\frac{\\pi}{2}\\), το \\(u\\) πηγαίνει από \\(0\\) έως \\(+\\infty\\). Έτσι</div>\n'
 '<div style="text-align:center;overflow-x:auto;">\\[I=\\int_0^{\\pi/2}\\frac{\\sin^2x\\cdot\\sin x}{\\ln(\\cos x)}\\,dx=\\int_0^{\\infty}\\frac{1-e^{-2u}}{-u}\\,e^{-u}\\,du=\\int_0^{\\infty}\\frac{e^{-3u}-e^{-u}}{u}\\,du=-\\ln 3,\\]</div>\n'
 '<div style="text-align: justify;">όπου στο τελευταίο βήμα χρησιμοποιήσαμε το ολοκλήρωμα του Frullani \\(\\int_0^{\\infty}\\frac{e^{-au}-e^{-bu}}{u}\\,du=\\ln\\frac{b}{a}\\) με \\(a=3,\\ b=1\\).</div>')
TY={21:[('αύξουσε}','αύξουσες}'),('"μαζί\'\'','«μαζί»'),('"αντιστέκονται\'\'','«αντιστέκονται»'),(re.compile(r'\$\\textbf\{([^}$]*)\}\$'),'<b>\\1</b>')],28:[(re.compile(r'\$\\textbf\{([^}$]*)\}\$'),'<b>\\1</b>')],
 3:[('\\lt span\\gt \\lt !--more--\\gt \\lt /span\\gt ','')],
 6:[(re.compile(r'<h3 data-end="552".*?που συμφωνεί με τη γνωστή τιμή της \\\(\\varphi\\\)\.</p>',re.S),P6)],
 19:[(re.compile(r'<div style="text-align: justify;">Έχουμε διαδοχικά:</div>.*?<div style="text-align: right;">@Frullani</div>',re.S),'<div style="text-align:center;overflow-x:auto;">\\[I=\\int_0^{\\pi/2}\\frac{\\sin^3x}{\\ln(\\cos x)}\\,dx\\]</div>\n'+P19)],
 22:[('Να αποδειχθεί ότι: $$','Να αποδειχθεί ότι, για \\(0&lt;t&lt;\\pi\\): $$')]}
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
TITLE={0: '∫ Εμβαδόν χωρίου ανάμεσα στις y = 2ˣ και y = 1 − x²', 1: '🌀 Οπτικοποιώντας το ολοκλήρωμα Dirichlet ∫₀^∞ sin x/x dx = π/2', 2: '∫ Ένα ολοκλήρωμα με άκρα που είναι κι αυτά ολοκληρώματα', 3: '∑ Μερικά αθροίσματα και ολοκλήρωμα Riemann – Εισαγωγή στη Μαθηματική Ανάλυση', 4: '🔔 Το ολοκλήρωμα Gauss και η σχέση του με την κανονική κατανομή', 5: '∫ Ολοκλήρωμα με ασυνέχειες: ∫₀^1,5 ⌊x²⌋ dx', 6: '✨ Ο λογάριθμος της χρυσής τομής ως ολοκλήρωμα: ln φ = ∫₀^½ dx/√(x²+1)', 7: '∫ Το ολοκλήρωμα ∫₀^∞ sin⁴x/x² dx', 8: '😄 Σύστημα με emoji και ένα ολοκλήρωμα με emoji', 9: '∫ Ένα όμορφο ολοκλήρωμα: ∫ cos x/(1 + x²) dx = π/e', 11: '∫ Πρόβλημα με ολοκληρώματα ως προς διαφορικά d(x²/2 ∓ x)', 12: '∫ Πρόβλημα με ολοκληρώματα σύνθετης συνάρτησης: Να βρεθεί το ∫₀¹ f(5x − 1) dx', 13: '∫ Ολοκληρώματα και πολυώνυμο – Πρόβλημα με παραμέτρους m, n', 14: '∫ Ένα περίεργο ολοκλήρωμα με άπειρα εμφωλευμένα ριζικά', 15: '∫ Το ολοκλήρωμα ∫₀¹ 2025x³√(2 + x²) dx', 16: '∫ Το ολοκλήρωμα ∫₀^π dx/√(3 − cos x) και η συνάρτηση Γάμμα', 17: '∫ Ένα ολοκλήρωμα με λογάριθμο που ισούται με μηδέν', 18: '∫ Ένα γενικευμένο ολοκλήρωμα που ισούται με π/3', 19: '∫ Μια φανταστική αλλαγή μεταβλητής: ∫₀^(π/2) sin³x/ln(cos x) dx', 21: '∫ Όταν το μαζί είναι μεγαλύτερο: Η ανισότητα του Chebyshev για ολοκληρώματα', 22: '∫ Ένα ολοκλήρωμα με (ln x)² και τριγωνομετρική παράμετρο', 23: '🎓 Βρες το a: Ένα ερώτημα από τις εισαγωγικές εξετάσεις του Cambridge', 24: '∫ Απόδειξη ανισότητας ολοκληρωμάτων με ln(1 + x²)', 25: '∫ Το αόριστο ολοκλήρωμα ∫ 3^√(2x + 1) dx', 26: '🐝 MIT Integration Bee 2025: ∫₀¹ x²⁰²⁴(1 − x²⁰²⁵)²⁰²⁵ dx', 27: '∫ Ολοκλήρωμα της συνάρτησης cos(ln tan x)', 28: '❓ Πώς υπολογίζουμε ολοκληρώματα με ασύμπτωτη μέσα στο διάστημα ολοκλήρωσης;', 29: '∭ Ένα τριπλό ολοκλήρωμα στον μοναδιαίο κύβο', 30: '∫ Εμβαδόν χωρίου ανάμεσα σε δύο αρχιμήδειες σπείρες', 31: '∫ Ολοκλήρωμα μεγάλης δύναμης: ∫₀^(π/2) cos³¹⁴¹⁶x dx', 32: '∫ Το ολοκλήρωμα ∫₀¹ x⁹/√(1 − x⁴) dx', 33: '∫ Ολοκλήρωμα με συμμετρία: Πόσο είναι το 27I²;', 34: '∫ Ένα ολοκλήρωμα με άπειρο συνεχές κλάσμα', 35: '∬ Ένα διπλό ολοκλήρωμα που ισούται με ln 2', 36: '🔔 Το ολοκλήρωμα Gauss: ∫ e^(−x²) dx = √π', 38: '🧮 Διαδραστική εφαρμογή GeoGebra: Το θεώρημα του Fubini', 39: '📘 Συλλογή ολοκληρωμάτων «Today’s Calculation of Integral» 2005 (PDF)', 42: '∫ Ανισότητα για τη «διασπορά» μιας πυκνότητας στο [0,1]', 43: '∫ Ένα ολοκλήρωμα από το Romanian Mathematical Magazine: ∫₀¹ ln(1 + x)/((x + 1)(x² + 1)) dx', 44: '∫ Το ολοκλήρωμα ∫₀^2π √(1 − cos²x) dx', 45: '∫ Τα ολοκληρώματα Borwein', 46: '∫ Ολοκλήρωμα με αντίστροφες συναρτήσεις: log_a(x + √(x² + 1)) και (aˣ − a⁻ˣ)/2', 47: '∮ Ο ολοκληρωτικός τύπος του Cauchy', 48: '∫ Ποιο ολοκλήρωμα είναι μεγαλύτερο; ∫₀^∞ dx/((1 + x²)(1 + x²⁰¹⁵)) ή με x²⁰¹⁶', 49: '∫ Το ολοκλήρωμα ∫₋₁¹ (1 + x²⁰¹⁶)/(1 + 2016ˣ) dx'}
D={0: 'Να βρεθεί το εμβαδόν του χωρίου ανάμεσα στις καμπύλες y = 2ˣ και y = 1 − x² για 0 ≤ x ≤ 1, με τη βοήθεια του ορισμένου ολοκληρώματος.', 1: 'Το ολοκλήρωμα Dirichlet ∫₀^∞ sin x/x dx = π/2 σε κινούμενη εικόνα: πώς μια καμπύλη με άπειρες ταλαντώσεις έχει πεπερασμένο προσημασμένο εμβαδόν.', 2: 'Να υπολογιστεί το ολοκλήρωμα της x + 1 με κάτω άκρο το ∫₀¹ 2x dx και άνω άκρο το ∫₀¹ x² dx. Ένα σύντομο αλλά παραπλανητικό ερώτημα.', 3: 'Ακολουθίες, μερικά αθροίσματα και σύγκλιση σειρών, και πώς η ίδια ιδέα του ορίου αθροισμάτων οδηγεί στο ολοκλήρωμα Riemann.', 4: 'Το ολοκλήρωμα Gauss ∫e^(−x²)dx = √π: πού εμφανίζεται, πώς υπολογίζεται με πολικές συντεταγμένες και η σχέση του με την κανονική κατανομή.', 5: 'Υπολογισμός του ∫₀^1,5 ⌊x²⌋ dx με διάσπαση στα σημεία όπου η συνάρτηση ακέραιο μέρος έχει ασυνέχεια. Το αποτέλεσμα είναι 2 − √2.', 6: 'Απόδειξη ότι ln φ = ∫₀^½ dx/√(x² + 1), όπου φ η χρυσή τομή, με την παράγουσα ln(x + √(x² + 1)).', 7: 'Υπολογισμός του γενικευμένου ολοκληρώματος ∫₀^∞ sin⁴x/x² dx, που αναγάγεται σε ∫₀^(π/2) sin²x dx και ισούται με π/4.', 8: 'Ένα σύστημα εξισώσεων με emoji (μπουκάλια, μπέργκερ, μπίρες) και στη συνέχεια ένα γενικευμένο ολοκλήρωμα γραμμένο με emoji. Πόσο κάνει;', 9: 'Το ολοκλήρωμα της cos x/(1 + x²) σε όλη την πραγματική ευθεία ισούται με π/e. Μια όμορφη ταυτότητα που αποδεικνύεται με μιγαδική ανάλυση.', 11: 'Να υπολογιστεί η διαφορά δύο ολοκληρωμάτων από 1024 έως 1096 ως προς τα διαφορικά d(x²/2 − x) και d(x²/2 + x). Ερώτηση πολλαπλής επιλογής.', 12: 'Αν ∫ f(2 − 3x) dx + ∫ f(3x + 1) dx = 1/4 στο [1/6, 1], να υπολογιστεί το ∫₀¹ f(5x − 1) dx. Ερώτηση πολλαπλής επιλογής με αλλαγή μεταβλητής.', 13: 'Από δύο σχέσεις με ολοκληρώματα σταθερών προκύπτουν οι m και n. Να υπολογιστεί στη συνέχεια ένα ολοκλήρωμα πολυωνύμου. Ερώτηση πολλαπλής επιλογής.', 14: 'Να υπολογιστεί το ∫₀¹ x√(x∛(x⁴√(x⋯))) dx. Ο εκθέτης γίνεται άθροισμα της σειράς Σ1/n! και το αποτέλεσμα συνδέεται με τον αριθμό e.', 15: 'Να υπολογιστεί το ορισμένο ολοκλήρωμα ∫₀¹ 2025x³√(2 + x²) dx με κατάλληλη αντικατάσταση.', 16: 'Το ολοκλήρωμα ∫₀^π dx/√(3 − cos x) ισούται με Γ²(1/4)/(4√π). Μια ταυτότητα που συνδέει ένα τριγωνομετρικό ολοκλήρωμα με τη συνάρτηση Γάμμα.', 17: 'Γιατί ∫₀^(π/2) ln(9/16 + cos²x) dx = 0; Ένα λογαριθμικό ολοκλήρωμα με αναπάντεχα απλή τιμή.', 18: 'Το ολοκλήρωμα της 1/((1 + x²)√(4 + 3x²)) σε όλη την πραγματική ευθεία ισούται με π/3. Μπορείτε να το αποδείξετε;', 19: 'Υπολογισμός του ∫₀^(π/2) sin³x/ln(cos x) dx με την αντικατάσταση cos x = e^(−u) και το ολοκλήρωμα του Frullani. Το αποτέλεσμα είναι −ln 3.', 21: 'Η ανισότητα του Chebyshev για ολοκληρώματα: για ομοιότροπα μονότονες f, g ο μέσος όρος του γινομένου ξεπερνά το γινόμενο των μέσων όρων. Με παράδειγμα.', 22: 'Να αποδειχθεί ότι ∫₀¹ (ln x)² dx/(1 + 2x cos t + x²) = t(π² − t²)/(6 sin t) για 0 < t < π.', 23: 'Βρείτε το a ώστε το ολοκλήρωμα της eˣ/x από a έως 2a να ισούται με το ολοκλήρωμα της eˣ/x² στο ίδιο διάστημα. Ερώτημα από τις εξετάσεις του Cambridge.', 24: 'Να αποδειχθεί ότι ∫₀¹ ln(1 + x²)/(1 + x²) dx < ∫₀¹ x ln(1 + x²)/(1 + x²) dx + 1/3. Μια ανισότητα ολοκληρωμάτων.', 25: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ 3^√(2x + 1) dx με την αντικατάσταση t = √(2x + 1) και ολοκλήρωση κατά παράγοντες.', 26: 'Να υπολογιστεί το ∫₀¹ x²⁰²⁴(1 − x²⁰²⁵)²⁰²⁵ dx, ένα ολοκλήρωμα από τα προκριματικά του MIT Integration Bee 2025.', 27: 'Υπολογισμός του ∫₀^(π/4) cos(ln tan x) dx με τις αντικαταστάσεις tan x → x και x → 1/x, που οδηγούν σε συμμετρικό ολοκλήρωμα στο (0, ∞).', 28: 'Γενικευμένα ολοκληρώματα δεύτερου είδους: τι κάνουμε όταν η συνάρτηση έχει κατακόρυφη ασύμπτωτη σε άκρο ή μέσα στο διάστημα ολοκλήρωσης.', 29: 'Να υπολογιστεί ένα τριπλό ολοκλήρωμα στον μοναδιαίο κύβο με αριθμητή x⁴y³z² και παρονομαστή (x+y+z)(x²+y²+z²) − (x³+y³+z³).', 30: 'Να βρεθεί το εμβαδόν του χωρίου που περικλείεται από τμήματα δύο αρχιμήδειων σπειρών με δοσμένες παραμετρικές εξισώσεις.', 31: 'Να υπολογιστεί το ∫₀^(π/2) cos³¹⁴¹⁶x dx. Ένα ολοκλήρωμα Wallis με τεράστιο εκθέτη.', 32: 'Να υπολογιστεί το ορισμένο ολοκλήρωμα ∫₀¹ x⁹/√(1 − x⁴) dx με κατάλληλη αντικατάσταση.', 33: 'Αν I = (2/π)∫ dx/((1 + e^(sin x))(2 − cos 2x)) από −π/4 έως π/4, πόσο είναι το 27I²; Η συμμετρία απλοποιεί τον υπολογισμό.', 34: 'Να υπολογιστεί ένα ολοκλήρωμα όπου η ολοκληρωτέα συνάρτηση είναι ένα άπειρο συνεχές κλάσμα με x. Πρώτα βρείτε σε τι ισούται το κλάσμα.', 35: 'Το διπλό ολοκλήρωμα της 1/((1 − xy)(1 + x)(1 + y)) στο [0,1]² ισούται με ln 2. Η απόδειξη με αλλαγή μεταβλητής και μερικά κλάσματα.', 36: 'Το ολοκλήρωμα Gauss ∫₋∞^∞ e^(−x²) dx = √π, το εμβαδόν κάτω από την καμπύλη της κανονικής κατανομής.', 38: 'Διαδραστική εφαρμογή GeoGebra για το θεώρημα του Fubini: η αλλαγή της σειράς ολοκλήρωσης σε ένα διπλό ολοκλήρωμα.', 39: 'Η συλλογή «Today’s Calculation of Integral» του 2005 σε αρχείο PDF: ολοκληρώματα για εξάσκηση από ιαπωνικές εξετάσεις.', 42: 'Αν f ≥ 0 στο [0,1] με ∫₀¹ f = 1, να αποδειχθεί ότι ∫₀¹ (x − ∫₀¹ u f(u) du)² f(x) dx ≤ 1/4.', 43: 'Να υπολογιστεί το Ω = ∫₀¹ ln(1 + x)/((x + 1)(x² + 1)) dx, πρόβλημα του Vasile Mircea Popa από το Romanian Mathematical Magazine.', 44: 'Να υπολογιστεί το ∫₀^2π √(1 − cos²x) dx. Προσοχή: √(sin²x) = |sin x|, όχι sin x.', 45: 'Τα ολοκληρώματα Borwein: γινόμενα sin(x/k)/(x/k) που δίνουν π για πολλούς όρους, μέχρι που το μοτίβο σπάει.', 46: 'Να υπολογιστεί το άθροισμα δύο ολοκληρωμάτων, της log_a(x + √(x² + 1)) και της (aˣ − a⁻ˣ)/2, εκμεταλλευόμενοι ότι είναι αντίστροφες συναρτήσεις.', 47: 'Ο ολοκληρωτικός τύπος του Cauchy: η τιμή μιας αναλυτικής συνάρτησης σε εσωτερικό σημείο καθορίζεται πλήρως από τις τιμές της στο σύνορο.', 48: 'Ποιο ολοκλήρωμα είναι μεγαλύτερο, ∫₀^∞ dx/((1 + x²)(1 + x²⁰¹⁵)) ή ∫₀^∞ dx/((1 + x²)(1 + x²⁰¹⁶)); Η αντικατάσταση x → 1/x δίνει την απάντηση.', 49: 'Να υπολογιστεί το ∫₋₁¹ (1 + x²⁰¹⁶)/(1 + 2016ˣ) dx. Η αντικατάσταση x → −x και η συμμετρία λύνουν το πρόβλημα.'}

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
