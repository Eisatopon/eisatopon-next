"""o8: Ολοκληρώματα 2–4/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={19:'DUP νεότερο (2024-03-27) του #34 (2024-03-11): ίδια εικόνα ∫ (2 + 1/√x)⁴/(x√x) dx',
 26:'DUP νεότερο (2024-03-19) του #31 (2024-03-13): ίδια εικόνα ∫ (eˣ + 2e²ˣ + 3e³ˣ)/(4e⁴ˣ) dx',
 28:'DUP νεότερο (2024-03-18) του #33 (2024-03-12): ίδια εικόνα ∫ (1/(x² + x) + 1/(x + 1)) dx'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'5035440228956802086':'o7#17 «Wirtinger\'s Inequality» (2024-05-16) νεότερο του o8#24 (2024-03-20, ίδια εικόνα)',
 '7425060586853533172':'o4#14 «Όγκος σφαίρας V=4α³π/3» (2025-01-21) νεότερο του o8#27 (2024-03-18, ίδια εικόνα)',
 '9032148995061259400':'o6#29 (2024-06-25) νεότερο του o8#11 (ίδια εικόνα ∫ dx/(√x(2013 + √x)⁵))'}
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
PRE={2:A('\\int_1^{\\sqrt[3]{3}}z^2\\,dz\\times\\cos\\frac{3\\pi}{9}=\\ln\\sqrt[3]{e}'),4:A('\\int_0^2\\min(1,x^2)\\,dx'),5:A('\\int e^{\\sqrt[4]{x}}\\,dx'),
 7:A('\\int_0^{18}\\lim_{n\\to\\infty}\\left(1+x^{1/n}\\right)^{1+x^{1/n}}dx'),8:A('\\int_0^{169}\\frac{\\pi\\sin(\\pi\\sqrt x)}{\\sqrt x}\\,dx'),
 10:A('I=\\int_1^e\\frac{(\\ln x-1)^2-3}{(\\ln x+2)^2}\\,dx'),11:A('\\int\\frac{dx}{\\sqrt x\\,(2013+\\sqrt x)^5}'),12:A('\\int\\frac{x+1}{(x^2+2x+2013)^5}\\,dx'),
 15:A('\\int_0^1\\frac{x^{10}-1}{\\ln x}\\,dx'),20:A('\\int\\frac{x+2}{e^{3x}}\\,dx'),21:A('\\int\\frac{2x-1}{\\sqrt{x+3}}\\,dx'),22:A('\\int\\frac{x}{\\cos^2(x^2+3)}\\,dx'),
 23:A('\\int\\frac{x\\ln(x^2+1)}{x^2+1}\\,dx'),25:A('\\int\\frac{e^{2x}}{e^{4x}+4e^{2x}+4}\\,dx'),27:A('V=\\int_{-a}^{a}(a^2-x^2)\\pi\\,dx=\\frac{4a^3\\pi}{3}'),
 29:A('\\int\\sqrt{\\frac{x}{\\sqrt{\\frac{x}{\\sqrt{\\frac{x}{\\sqrt{\\cdots}}}}}}}\\,dx'),30:A('\\int_0^1 e^{x+e^x+e^{e^x}}\\,dx'),
 31:A('\\int\\frac{e^x+2e^{2x}+3e^{3x}}{4e^{4x}}\\,dx'),32:A('\\int_0^{\\infty}\\ln\\left(\\frac{1+a\\sin^2x}{1+b\\sin^2x}\\right)\\frac{\\cos^2x}{x^2}\\,dx'),
 33:A('\\int\\left(\\frac{1}{x^2+x}+\\frac{1}{x+1}\\right)dx'),34:A('\\int\\frac{1}{x\\sqrt x}\\left(2+\\frac{1}{\\sqrt x}\\right)^4dx'),35:A('\\int\\frac{\\sqrt{5-\\sqrt x}}{\\sqrt x}\\,dx'),
 37:A('I=\\int_{-3}^{5}\\sqrt{|x|^3}\\,dx'),38:A('\\int(1-\\sqrt x)^{99}\\,dx'),39:A('\\int e^x\\sec(e^x)\\tan(e^x)\\,dx'),40:A('\\int\\frac{1}{x\\sqrt x}\\left(1+\\frac{1}{\\sqrt x}\\right)^7dx'),
 41:A('\\int_0^1\\!\\!\\int_0^1\\frac{x^2+y^2}{(1-xy)\\sqrt{1-x^2y^2}}\\,dy\\,dx=\\frac{\\pi+2}{2}'),42:A('\\int x^e\\cdot e^{\\pi}\\cdot x^{\\pi}\\,dx'),
 44:A('\\sum_{n=0}^{\\infty}\\int_0^1 x^{4011}\\left(1-x^{2006}\\right)^{\\frac{n-1}{2005}}dx\\lt\\frac{2006}{2005}'),46:A('\\int_0^1 x^n e^{-\\lfloor\\ln x\\rfloor}\\,dx'),
 47:A('\\int_0^{\\infty}\\left\\lfloor\\log_b\\left\\lfloor\\frac{\\lceil x\\rceil}{x}\\right\\rfloor\\right\\rfloor dx'),
 48:A('\\frac{\\pi^2}{2^2}=\\int_0^{\\infty}\\!\\!\\int_0^{\\infty}\\frac{dy\\,dx}{(x+1)(y+1)(x+y)},\\quad\\frac{\\pi^2}{2^3}=\\int_0^{\\infty}\\!\\!\\int_0^{\\infty}\\frac{dy\\,dx}{(x+1)(y+1)(x+y)(xy+1)}'),
 49:A('\\int_0^1\\lfloor-\\ln x\\rfloor\\,dx')}
FIMG={}
TY={14:[('4x^+4x','4x^2+4x')],43:[('{ln(x-x^2}','{ln(x-x^2)}')],3:[('υπολογιsτεί','υπολογιστεί')],10:[('υπολογιατεί','υπολογιστεί')]}
GL=[('Nα ','Να '),('To ολ','Το ολ'),('Kάντε','Κάντε'),('Toυ ','Του '),('Tου ','Του '),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),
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
TITLE={0: '∫ Το ολοκλήρωμα ∫₀^2π sin(2015x + sin x) dx', 1: '∫ Από το ∫ f² ≤ x³/3 στο ∫ f ≤ x²/2', 2: '📜 Το μαθηματικό limerick: ∫₁^∛3 z² dz · cos(3π/9) = ln ∛e', 3: '∫ Το ολοκλήρωμα ∫ e^(−ix²) dx', 4: '∫ Το ολοκλήρωμα ∫₀² min(1, x²) dx', 5: '∫ Το ολοκλήρωμα ∫ e^(⁴√x) dx', 6: '🧮 Επαναλαμβανόμενα διπλά ολοκληρώματα στο GeoGebra', 7: '∫ Ένα ολοκλήρωμα με όριο: ∫₀¹⁸ lim (1 + x^(1/n))^(1 + x^(1/n)) dx', 8: '∫ Το ολοκλήρωμα ∫₀¹⁶⁹ π sin(π√x)/√x dx', 9: '∫ Το ολοκλήρωμα ∫₀¹ x√x ln x/(x² − x + 1) dx', 10: '∫ Το ολοκλήρωμα ∫₁ᵉ ((ln x − 1)² − 3)/(ln x + 2)² dx', 11: '∫ Το ολοκλήρωμα ∫ dx/(√x(2013 + √x)⁵)', 12: '∫ Το ολοκλήρωμα ∫ (x + 1)/(x² + 2x + 2013)⁵ dx', 13: '∫ Το ολοκλήρωμα ∫₀⁴ ((x − 2)⁵ + (x − 2)⁶ + (x − 2)⁷) dx', 14: '∫ Το ολοκλήρωμα ∫ (3x² + 2)/(x⁶ + 4x⁴ + 2x³ + 4x² + 4x + 1) dx', 15: '∫ Αυτό το ολοκλήρωμα είναι λίγο δύσκολο: ∫₀¹ (x¹⁰ − 1)/ln x dx', 16: '∫ Ολοκλήρωμα πεπλεγμένης καμπύλης: (y − x)(y + x)² = 1', 17: '∫ Το ολοκλήρωμα ∫₁⁴ dx/(√x(3 + ⁴√x))', 18: '∫ Το ολοκλήρωμα ∫₀⁴ (sin x + cos x)⁶ dx', 20: '∫ Το ολοκλήρωμα ∫ (x + 2)/e³ˣ dx', 21: '∫ Το ολοκλήρωμα ∫ (2x − 1)/√(x + 3) dx', 22: '∫ Το ολοκλήρωμα ∫ x/cos²(x² + 3) dx', 23: '∫ Το ολοκλήρωμα ∫ x ln(x² + 1)/(x² + 1) dx', 24: '∫ Η ανισότητα του Wirtinger', 25: '∫ Το ολοκλήρωμα ∫ e²ˣ/(e⁴ˣ + 4e²ˣ + 4) dx', 27: '🌐 Όγκος σφαίρας V = 4πa³/3 με ολοκλήρωμα', 29: '∫ Ένα ολοκλήρωμα με άπειρη εμφωλευμένη ρίζα: ∫ √(x/√(x/√(x/⋯))) dx', 30: '∫ BMT 2022: ∫₀¹ e^(x + eˣ + e^(eˣ)) dx', 31: '∫ Το ολοκλήρωμα ∫ (eˣ + 2e²ˣ + 3e³ˣ)/(4e⁴ˣ) dx', 32: '∫ Ο τύπος του Lobachevsky για ολοκληρώματα (βίντεο)', 33: '∫ Το ολοκλήρωμα ∫ (1/(x² + x) + 1/(x + 1)) dx', 34: '∫ Το ολοκλήρωμα ∫ (2 + 1/√x)⁴/(x√x) dx', 35: '∫ Το ολοκλήρωμα ∫ √(5 − √x)/√x dx', 36: '😄 Μην ξεχνάτε το +C στα αόριστα ολοκληρώματα!', 37: '∫ Το ολοκλήρωμα ∫₋₃⁵ √|x|³ dx', 38: '∫ Το ολοκλήρωμα ∫ (1 − √x)⁹⁹ dx', 39: '∫ Το ολοκλήρωμα ∫ eˣ sec(eˣ) tan(eˣ) dx', 40: '∫ Το ολοκλήρωμα ∫ (1 + 1/√x)⁷/(x√x) dx', 41: '∬ Περίεργα διπλά ολοκληρώματα με arcsin(xy)', 42: '∫ Το ολοκλήρωμα ∫ xᵉ · e^π · x^π dx', 43: '∫ Το ολοκλήρωμα ∫₀¹ ln(1 − x)/ln(x − x²) dx', 44: '∫ Μια ανισότητα με άπειρη σειρά ολοκληρωμάτων', 45: '∫ Αν ∫₀¹ x² dx + ∫₀² x² dx + ⋯ + ∫₀ⁿ x² dx = 432, πόσο είναι το n;', 46: '∫ Ένα ολοκλήρωμα με ακέραιο μέρος: ∫₀¹ xⁿ e^(−⌊ln x⌋) dx', 47: '∫ Ένα ολοκλήρωμα με ακέραια μέρη και λογάριθμο βάσης b', 48: '∬ Ένα όμορφο μοτίβο διπλών ολοκληρωμάτων που δίνουν π²/2ⁿ', 49: '∫ Το ολοκλήρωμα ∫₀¹ ⌊−ln x⌋ dx'}
D={0: 'Να υπολογιστεί το ολοκλήρωμα ∫₀^2π sin(2015x + sin x) dx. Η αντικατάσταση x → 2π − x δείχνει ότι ισούται με 0.', 1: 'Αν f συνεχής στο [0, +∞) με ∫₀ˣ f²(t) dt ≤ x³/3 για κάθε x ≥ 0, να αποδειχθεί ότι ∫₀ˣ f(t) dt ≤ x²/2.', 2: 'Το διάσημο μαθηματικό limerick ∫₁^∛3 z² dz × cos(3π/9) = ln ∛e: μια ισότητα που διαβάζεται σαν ποίημα και ισχύει, αφού και τα δύο μέλη ισούνται με 1/3.', 3: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ e^(−ix²) dx. Δεν έχει στοιχειώδη παράγουσα· εκφράζεται με τη συνάρτηση σφάλματος erf.', 4: 'Να υπολογιστεί το ολοκλήρωμα ∫₀² min(1, x²) dx, χωρίζοντας το διάστημα στο σημείο x = 1. Το αποτέλεσμα είναι 4/3.', 5: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ e^(⁴√x) dx με την αντικατάσταση t = ⁴√x και διαδοχική ολοκλήρωση κατά παράγοντες.', 6: 'Διαδραστική εφαρμογή GeoGebra για τα επαναλαμβανόμενα διπλά ολοκληρώματα: ο όγκος κάτω από μια επιφάνεια με διαδοχικές ολοκληρώσεις.', 7: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹⁸ lim(n → ∞) (1 + x^(1/n))^(1 + x^(1/n)) dx. Πρώτα βρείτε το όριο για κάθε x.', 8: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹⁶⁹ π sin(π√x)/√x dx με την αντικατάσταση u = π√x.', 9: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ x√x ln x/(x² − x + 1) dx, ένα ολοκλήρωμα με λογάριθμο και τριώνυμο.', 10: 'Να υπολογιστεί το ολοκλήρωμα ∫₁ᵉ ((ln x − 1)² − 3)/(ln x + 2)² dx. Αναζητήστε παράγουσα της μορφής x·g(ln x).', 11: 'Υπολογισμός του ∫ dx/(√x(2013 + √x)⁵) με την αντικατάσταση u = 2013 + √x. Λυμένο βήμα βήμα.', 12: 'Υπολογισμός του ∫ (x + 1)/(x² + 2x + 2013)⁵ dx με την αντικατάσταση u = x² + 2x + 2013. Λυμένο βήμα βήμα.', 13: 'Να υπολογιστεί το ολοκλήρωμα ∫₀⁴ ((x − 2)⁵ + (x − 2)⁶ + (x − 2)⁷) dx. Οι περιττές δυνάμεις μηδενίζονται λόγω συμμετρίας.', 14: 'Να υπολογιστεί το ∫ (3x² + 2)/(x⁶ + 4x⁴ + 2x³ + 4x² + 4x + 1) dx. Ο παρονομαστής είναι (x³ + 2x + 1)².', 15: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ (x¹⁰ − 1)/ln x dx με το τέχνασμα του Feynman. Το αποτέλεσμα είναι ln 11.', 16: 'Αν (y − x)(y + x)² = 1, να υπολογιστεί το ∫₀^∞ (y − x) dx, όπου y = y(x) ορίζεται πεπλεγμένα από την εξίσωση.', 17: 'Να υπολογιστεί το ολοκλήρωμα ∫₁⁴ dx/(√x(3 + ⁴√x)) με την αντικατάσταση t = ⁴√x.', 18: 'Να υπολογιστεί το ολοκλήρωμα ∫₀⁴ (sin x + cos x)⁶ dx, γράφοντας (sin x + cos x)² = 1 + sin 2x.', 20: 'Υπολογισμός του ∫ (x + 2)/e³ˣ dx με ολοκλήρωση κατά παράγοντες. Λυμένο βήμα βήμα.', 21: 'Υπολογισμός του ∫ (2x − 1)/√(x + 3) dx με την αντικατάσταση u = x + 3. Λυμένο βήμα βήμα.', 22: 'Υπολογισμός του ∫ x/cos²(x² + 3) dx με την αντικατάσταση u = x² + 3. Το αποτέλεσμα είναι ½ tan(x² + 3) + C.', 23: 'Υπολογισμός του ∫ x ln(x² + 1)/(x² + 1) dx με την αντικατάσταση u = ln(x² + 1). Το αποτέλεσμα είναι ¼ ln²(x² + 1) + C.', 24: 'Η ανισότητα του Wirtinger για περιοδικές συναρτήσεις με συνεχή παράγωγο: το ∫|f − c|² φράσσεται από σταθερά επί ∫|f′|², όπου c η μέση τιμή.', 25: 'Υπολογισμός του ∫ e²ˣ/(e⁴ˣ + 4e²ˣ + 4) dx: ο παρονομαστής είναι (e²ˣ + 2)² και η αντικατάσταση u = e²ˣ + 2 το λύνει.', 27: 'Ο όγκος σφαίρας ακτίνας a ως άθροισμα κυκλικών δίσκων: V = ∫₋ₐᵃ π(a² − x²) dx = 4πa³/3.', 29: 'Να υπολογιστεί το αόριστο ολοκλήρωμα της √(x/√(x/√(x/⋯))). Πρώτα βρείτε σε τι ισούται η άπειρη ρίζα.', 30: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ e^(x + eˣ + e^(eˣ)) dx, από το Calculus Test του Berkeley Math Tournament 2022.', 31: 'Υπολογισμός του ∫ (eˣ + 2e²ˣ + 3e³ˣ)/(4e⁴ˣ) dx, διασπώντας το κλάσμα σε τρεις εκθετικούς όρους.', 32: 'Ο ολοκληρωτικός τύπος του Lobachevsky και ένα ολοκλήρωμα με ln((1 + a sin²x)/(1 + b sin²x)) cos²x/x², σε βίντεο.', 33: 'Υπολογισμός του ∫ (1/(x² + x) + 1/(x + 1)) dx: το άθροισμα απλοποιείται σε 1/x και το αποτέλεσμα είναι ln|x| + C.', 34: 'Υπολογισμός του ∫ (2 + 1/√x)⁴/(x√x) dx με την αντικατάσταση u = 2 + 1/√x. Λυμένο βήμα βήμα.', 35: 'Υπολογισμός του ∫ √(5 − √x)/√x dx με την αντικατάσταση u = 5 − √x. Λυμένο βήμα βήμα.', 36: 'Ένα μαθηματικό αστείο με μια γνωστή συμβουλή: στα αόριστα ολοκληρώματα μην ξεχνάτε ποτέ τη σταθερά ολοκλήρωσης C.', 37: 'Να υπολογιστεί το ολοκλήρωμα ∫₋₃⁵ √|x|³ dx, χωρίζοντας το διάστημα στο 0 λόγω της απόλυτης τιμής.', 38: 'Υπολογισμός του ∫ (1 − √x)⁹⁹ dx με την αντικατάσταση u = 1 − √x, x = (u − 1)². Λυμένο βήμα βήμα.', 39: 'Υπολογισμός του ∫ eˣ sec(eˣ) tan(eˣ) dx με την αντικατάσταση u = eˣ. Το αποτέλεσμα είναι sec(eˣ) + C.', 40: 'Υπολογισμός του ∫ (1 + 1/√x)⁷/(x√x) dx με την αντικατάσταση u = 1 + 1/√x. Λυμένο βήμα βήμα.', 41: 'Τρία διπλά ολοκληρώματα στο [0,1]² με τιμές (π + 2)/2, (π² + 8)/8 και (π² − 8)/8. Ολοκληρώματα με τόξο ημιτόνου.', 42: 'Υπολογισμός του ∫ xᵉ · e^π · x^π dx: η σταθερά e^π βγαίνει έξω και μένει το ∫ x^(π + e) dx.', 43: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ ln(1 − x)/ln(x − x²) dx. Με την αντικατάσταση t = 1 − x βρίσκουμε ότι ισούται με 1/2.', 44: 'Να αποδειχθεί ότι Σ (n ≥ 0) ∫₀¹ x⁴⁰¹¹(1 − x²⁰⁰⁶)^((n − 1)/2005) dx < 2006/2005.', 45: 'Αν το άθροισμα των ολοκληρωμάτων ∫₀ᵏ x² dx για k = 1, …, n ισούται με 432, να βρεθεί το n. Το άθροισμα είναι (n(n + 1)/2)²/3.', 46: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ xⁿ e^(−⌊ln x⌋) dx, όπου ⌊x⌋ το ακέραιο μέρος του x.', 47: 'Να υπολογιστεί το ολοκλήρωμα ∫₀^∞ ⌊log_b⌊⌈x⌉/x⌋⌋ dx, όπου b ακέραιος μεγαλύτερος από 1.', 48: 'Διπλά ολοκληρώματα στο [0, ∞)² που ισούνται με π²/4, π²/8 και π²/32. Ένα όμορφο μοτίβο.', 49: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ ⌊−ln x⌋ dx, όπου ⌊x⌋ το ακέραιο μέρος. Οδηγεί σε μια γεωμετρική σειρά.'}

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
