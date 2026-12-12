"""o6: Ολοκληρώματα 6–7/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={32:'DUP νεότερο (2024-06-19) του #33 (2024-06-18): ίδιο ∫√(4 + (x² − 1/x²)²) dx με λύση'}
DRAFT={11:'Korean CSAT 2022 Q30: η εικόνα δίνει μόνο ∫₁² f = 5/4 και ∫₁⁸ x f′(x) dx = q/p χωρίς τις υπόλοιπες υποθέσεις του προβλήματος· δεν λύνεται όπως παρουσιάζεται'}
DELS=dict(SKIP)
EXTDEL={'8723116179818941031':'o5#45 (2024-08-01) νεότερο του o6#12 (2024-07-15): ∫₀¹ ln⁴x/(1 + x²) dx = 5π⁵/64',
 '4430229336897404508':'o3#17 (2025-06-02) νεότερο του o6#7 (2024-07-19): ∫₀^(π/2) ln(9/16 + cos²x) dx = 0',
 '7319862438379183626':'o3#2 (2025-07-09) νεότερο του o6#2 (2024-07-24): ίδια εικόνα ∫ με άκρα ολοκληρώματα'}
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
PRE={0:A('\\int\\sqrt[3]{1+x^3}\\,dx'),1:A('\\int_0^{\\infty}\\frac{x\\ln\\left(1-\\frac{1}{\\cosh x}\\right)}{\\cosh x}\\,dx=-2\\beta(2)\\ln 2'),
 2:A('\\int_{\\int_0^1 2x\\,dx}^{\\int_0^1 x^2\\,dx}(x+1)\\,dx'),3:A('\\int_0^{\\infty}\\frac{e^{-kx}\\sin x}{1+x^2}\\,dx=\\int_0^{\\infty}\\frac{\\sin x}{1+(x+k)^2}\\,dx'),
 4:A('\\int_0^1\\frac{x}{\\tanh^{-1}x}\\,dx=\\frac{7\\zeta(3)}{\\pi^2}'),5:A('\\int_0^{\\pi/2}\\frac{dx}{1+\\cos^4x}=\\frac{\\sqrt{1+\\sqrt2}}{4}\\,\\pi'),
 6:A('\\int_0^{\\pi/2}\\frac{\\ln\\cos x}{x^2+\\ln^2\\cos x}\\,dx=\\frac{\\pi}{2}\\left(1-\\frac{1}{\\ln 2}\\right)'),7:A('\\int_0^{\\pi/2}\\ln\\left(\\frac{9}{16}+\\cos^2x\\right)dx=0'),
 8:A('\\int_0^1\\frac{\\ln(x+1)}{x^2+1}\\,dx'),9:A('\\int\\frac{\\sqrt{x^2+2x+2}}{x^2+2x+1}\\,dx'),10:A('\\int_0^2\\frac{dx}{\\sqrt{1+x^3}}=\\frac{\\Gamma\\left(\\frac13\\right)^3}{2^{4/3}\\sqrt3\\,\\pi}'),
 12:A('\\int_0^1\\frac{\\ln^4x}{1+x^2}\\,dx=\\frac{5\\pi^5}{64}'),13:A('\\int_0^{\\pi/2}\\sin x\\sqrt{1+3\\cos x}\\,dx'),14:A('\\int_0^{\\pi/7}\\frac{\\sin 7x}{2-\\cos 7x}\\,dx'),
 15:A('\\int_0^1(x-2)(x-1)(x+1)(x+2)\\,dx'),16:A('\\int_0^1(x+1)(x^4-x^3+x^2-x+1)\\,dx'),17:A('\\int_0^{(\\ln 6)/6}e^x\\cdot e^{2x}\\cdot e^{3x}\\,dx'),
 18:A('\\int_2^{\\infty}\\frac{\\lfloor x\\rfloor x^2}{x^6-1}\\,dx'),19:A('\\int_0^1\\frac{x^{2021}-1}{\\log x}\\,dx'),20:A('\\int_0^1\\left(1-\\sqrt x\\right)^{6361}dx=\\frac{1}{20240703}'),
 21:A('\\int_0^{\\infty}\\frac{f(ax)-f(bx)}{x}\\,dx=\\big(f(\\infty)-f(0)\\big)\\ln\\frac{a}{b}'),22:A('\\int_{-1}^{1}\\frac{x}{\\sqrt{1-x^2}}\\ln\\left(\\frac{1+x}{1+\\sqrt{1-x^2}}\\right)dx=\\pi'),
 23:A('\\int\\frac{dx}{x\\sin^2(\\ln x)}'),24:A('\\int\\frac{e^x}{e^{2x}+2e^x+1}\\,dx'),26:A('\\int\\frac{(x+1)^3+(x+2)^3}{(x+1)^3(x+2)^3}\\,dx'),
 27:A('\\int\\frac{\\sqrt[3]{x}}{x\\sqrt[3]{33+\\sqrt[3]{x}}}\\,dx'),28:A('\\int\\frac{\\sec\\sqrt x\\,\\tan\\sqrt x}{\\sqrt x}\\,dx'),29:A('\\int\\frac{dx}{\\sqrt x\\,(2013+\\sqrt x)^5}'),
 30:A('\\int_{2\\sqrt{ac}}^{2\\sqrt{2ac}}\\frac{-b+\\sqrt{b^2-4ac}}{2a}\\,db'),31:A('\\int\\frac{\\sin 2x}{(1+\\cos 4x)^2}\\,dx'),33:A('\\int\\sqrt{4+\\left(x^2-\\frac{1}{x^2}\\right)^2}\\,dx'),
 34:A('\\int\\frac{x}{x^3+3x^2+3x+1}\\,dx'),37:A('\\int_2^3\\frac{x+5}{(4-x)^4}\\,dx'),38:A('\\int\\frac{x}{\\sqrt{7x^2+7}}\\,dx'),
 39:A('I=\\int_{\\ln(\\ln 2)}^{\\ln[2\\ln(e+1)]}e^{x+e^x}\\,dx'),40:A('\\int\\frac{dx}{\\sqrt x\\,(2012+\\sqrt x)^5}'),41:A('\\int\\frac{x+1}{(x^2+2x+2012)^9}\\,dx')}
FIMG={}
TY={20:[(re.compile(r'<a href="https://www\.eisatopon\.gr/2012/03/blog-post_3582\.html"[^>]*>(.*?)</a>',re.S),'\\1')]}
GL=[('Nα ','Να '),('Kάντε','Κάντε'),('Toυ ','Του '),('Tου ','Του '),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),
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
TITLE={0: '∫ Το ολοκλήρωμα ∫ ∛(1 + x³) dx', 1: '∫ Ολοκλήρωμα με cosh x και η σταθερά του Catalan', 2: '∫ Ένα ολοκλήρωμα με άκρα που είναι κι αυτά ολοκληρώματα', 3: '∫ Μια ισότητα δύο γενικευμένων ολοκληρωμάτων με sin x', 4: '∫ Να αποδειχθεί ότι ∫₀¹ x/artanh x dx = 7ζ(3)/π²', 5: '∫ Να αποδειχθεί ότι ∫₀^(π/2) dx/(1 + cos⁴x) = π√(1 + √2)/4', 6: '∫ Να αποδειχθεί ότι ∫₀^(π/2) ln cos x/(x² + ln²cos x) dx = (π/2)(1 − 1/ln 2)', 7: '∫ Να αποδειχθεί ότι ∫₀^(π/2) ln(9/16 + cos²x) dx = 0', 8: '🏆 Putnam 2005 A5: ∫₀¹ ln(x + 1)/(x² + 1) dx', 9: '∫ Το ολοκλήρωμα ∫ √(x² + 2x + 2)/(x² + 2x + 1) dx', 10: '∫ Ένα ολοκλήρωμα με Γ(1/3): ∫₀² dx/√(1 + x³)', 12: '∫ Να αποδειχθεί ότι ∫₀¹ ln⁴x/(1 + x²) dx = 5π⁵/64', 13: '∫ Το ολοκλήρωμα ∫₀^(π/2) sin x √(1 + 3cos x) dx', 14: '∫ Το ολοκλήρωμα ∫₀^(π/7) sin 7x/(2 − cos 7x) dx', 15: '∫ Το ολοκλήρωμα ∫₀¹ (x − 2)(x − 1)(x + 1)(x + 2) dx', 16: '∫ Το ολοκλήρωμα ∫₀¹ (x + 1)(x⁴ − x³ + x² − x + 1) dx', 17: '∫ Το ολοκλήρωμα ∫₀^(ln 6/6) eˣ·e²ˣ·e³ˣ dx', 18: '🐝 MIT Integration Bee 2024 (τελικός): ∫₂^∞ ⌊x⌋x²/(x⁶ − 1) dx', 19: '∫ Το ολοκλήρωμα ∫₀¹ (x²⁰²¹ − 1)/log x dx', 20: '∫ Το ολοκλήρωμα της 3/7/2024: ∫₀¹ (1 − √x)⁶³⁶¹ dx = 1/20240703', 21: '∫ Το ολοκλήρωμα του Frullani', 22: '∫ Να αποδειχθεί ότι ∫₋₁¹ x/√(1 − x²) · ln((1 + x)/(1 + √(1 − x²))) dx = π', 23: '∫ Το ολοκλήρωμα ∫ dx/(x sin²(ln x))', 24: '∫ Το ολοκλήρωμα ∫ eˣ/(e²ˣ + 2eˣ + 1) dx', 25: '❓ Εμβαδόν χωρίου: αρκεί το ∫ₐᵝ f(x) dx;', 26: '∫ Το ολοκλήρωμα ∫ ((x + 1)³ + (x + 2)³)/((x + 1)³(x + 2)³) dx', 27: '∫ Το ολοκλήρωμα ∫ ∛x/(x∛(33 + ∛x)) dx', 28: '∫ Το ολοκλήρωμα ∫ sec√x tan√x/√x dx', 29: '∫ Το ολοκλήρωμα ∫ dx/(√x(2013 + √x)⁵)', 30: '∫ Ολοκλήρωμα του τύπου της δευτεροβάθμιας ως προς b', 31: '∫ Το ολοκλήρωμα ∫ sin 2x/(1 + cos 4x)² dx', 33: '∫ Το ολοκλήρωμα ∫ √(4 + (x² − 1/x²)²) dx', 34: '∫ Το ολοκλήρωμα ∫ x/(x³ + 3x² + 3x + 1) dx', 35: '🎬 Οπτικοποίηση μιγαδικών ολοκληρωμάτων (βίντεο)', 36: '🎲 Ο νόμος των μεγάλων αριθμών και η ολοκλήρωση Monte Carlo', 37: '∫ Το ολοκλήρωμα ∫₂³ (x + 5)/(4 − x)⁴ dx', 38: '∫ Το ολοκλήρωμα ∫ x/√(7x² + 7) dx', 39: '∫ Το ολοκλήρωμα ∫ e^(x + eˣ) dx με λογαριθμικά άκρα', 40: '∫ Το ολοκλήρωμα ∫ dx/(√x(2012 + √x)⁵)', 41: '∫ Το ολοκλήρωμα ∫ (x + 1)/(x² + 2x + 2012)⁹ dx', 42: '∫ Ένα ολοκλήρωμα με arcsec: ∫₁^∞ (sec⁻¹(x²) − sec⁻¹(√x))/(x log x) dx', 43: '∫ Το ολοκλήρωμα ∫₁^∞ ⌊x²⌋/x⁵ dx', 44: '∫ Το ολοκλήρωμα ∫₋₁¹ ∛x log(1 + eˣ) dx', 45: '∫ Το ολοκλήρωμα ∫₀¹ (1 − x)/(x^(5/2) + x^(3/2) + x^(1/2)) dx', 46: '∫ Ένα ολοκλήρωμα με έξι εμφωλευμένες τριγωνομετρικές συναρτήσεις', 47: '∫ Το ολοκλήρωμα ∫₁² √(1 − 1/x)/(x² − 1) dx', 48: '∫ Εμβαδά χωρίων και πρόσημα ολοκληρωμάτων: ποιες σχέσεις είναι σωστές;', 49: '∫ Το ολοκλήρωμα ∫₁ᵉ (2x² + 1)/(x³ + x log x) dx'}
D={0: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ ∛(1 + x³) dx. Ένα ολοκλήρωμα που φαίνεται απλό αλλά δεν έχει στοιχειώδη παράγουσα.', 1: 'Να αποδειχθεί ότι ∫₀^∞ x ln(1 − 1/cosh x)/cosh x dx = −2β(2) ln 2, όπου β(2) η σταθερά του Catalan.', 2: 'Να υπολογιστεί το ολοκλήρωμα της x + 1 με κάτω άκρο το ∫₀¹ 2x dx και άνω άκρο το ∫₀¹ x² dx. Ένα σύντομο αλλά παραπλανητικό ερώτημα.', 3: 'Να αποδειχθεί ότι ∫₀^∞ e^(−kx) sin x/(1 + x²) dx = ∫₀^∞ sin x/(1 + (x + k)²) dx. Ισχύει για κάθε k ≥ 0.', 4: 'Να αποδειχθεί ότι ∫₀¹ x/tanh⁻¹x dx = 7ζ(3)/π². Ένα ολοκλήρωμα που συνδέει την υπερβολική εφαπτομένη με τη ζ(3).', 5: 'Να αποδειχθεί ότι ∫₀^(π/2) dx/(1 + cos⁴x) = π√(1 + √2)/4, με την αντικατάσταση t = tan x.', 6: 'Να αποδειχθεί ότι ∫₀^(π/2) ln cos x/(x² + ln²cos x) dx = (π/2)(1 − 1/ln 2). Ένα δύσκολο ολοκλήρωμα με μιγαδική ανάλυση.', 7: 'Γιατί ∫₀^(π/2) ln(9/16 + cos²x) dx = 0; Ένα λογαριθμικό ολοκλήρωμα με αναπάντεχα απλή τιμή.', 8: 'Το πρόβλημα A5 του Putnam 2005: να υπολογιστεί το ∫₀¹ ln(x + 1)/(x² + 1) dx. Η αντικατάσταση x = tan θ δίνει (π/8) ln 2.', 9: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ √(x² + 2x + 2)/(x² + 2x + 1) dx με την αντικατάσταση u = x + 1.', 10: 'Να αποδειχθεί ότι ∫₀² dx/√(1 + x³) = Γ(1/3)³/(2^(4/3)√3 π). Ένα ελλειπτικό ολοκλήρωμα με κλειστή μορφή.', 12: 'Να αποδειχθεί ότι ∫₀¹ ln⁴x/(1 + x²) dx = 5π⁵/64, με ανάπτυξη σε σειρά και τη συνάρτηση βήτα του Dirichlet.', 13: 'Υπολογισμός του ∫₀^(π/2) sin x √(1 + 3cos x) dx με την αντικατάσταση u = 1 + 3cos x. Λυμένο βήμα βήμα.', 14: 'Υπολογισμός του ∫₀^(π/7) sin 7x/(2 − cos 7x) dx με την αντικατάσταση u = 2 − cos 7x. Το αποτέλεσμα είναι (ln 3)/7.', 15: 'Υπολογισμός του ∫₀¹ (x − 2)(x − 1)(x + 1)(x + 2) dx, ομαδοποιώντας τους παράγοντες σε (x² − 4)(x² − 1).', 16: 'Υπολογισμός του ∫₀¹ (x + 1)(x⁴ − x³ + x² − x + 1) dx: το γινόμενο είναι x⁵ + 1 και το αποτέλεσμα 7/6.', 17: 'Υπολογισμός του ∫₀^(ln 6/6) eˣ e²ˣ e³ˣ dx: το γινόμενο γίνεται e⁶ˣ και το ολοκλήρωμα στοιχειώδες.', 18: 'Να υπολογιστεί το γενικευμένο ολοκλήρωμα ∫₂^∞ ⌊x⌋x²/(x⁶ − 1) dx, από τον τελικό του MIT Integration Bee 2024.', 19: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ (x²⁰²¹ − 1)/log x dx με το τέχνασμα του Feynman. Το αποτέλεσμα είναι ln 2022.', 20: 'Γιατί ∫₀¹ (1 − √x)⁶³⁶¹ dx = 1/20240703; Με την αντικατάσταση t = 1 − √x το ολοκλήρωμα ισούται με 2/(6362·6363).', 21: 'Το ολοκλήρωμα του Frullani ∫₀^∞ (f(ax) − f(bx))/x dx = (f(∞) − f(0)) ln(a/b), για f με όριο στο άπειρο. Με σημειώσεις σε PDF.', 22: 'Να αποδειχθεί ότι ∫₋₁¹ (x/√(1 − x²)) ln((1 + x)/(1 + √(1 − x²))) dx = π. Ένα ολοκλήρωμα με λογάριθμο και συμμετρία.', 23: 'Υπολογισμός του ∫ dx/(x sin²(ln x)) με την αντικατάσταση u = ln x. Το αποτέλεσμα είναι −cot(ln x) + C.', 24: 'Υπολογισμός του ∫ eˣ/(e²ˣ + 2eˣ + 1) dx: ο παρονομαστής είναι (eˣ + 1)² και η αντικατάσταση u = eˣ + 1 το λύνει.', 25: 'Ερώτηση σωστού–λάθους: το εμβαδόν του χωρίου ανάμεσα στη γραφική παράσταση της f, τον άξονα x και τις x = α, x = β είναι ∫|f(x)|dx.', 26: 'Υπολογισμός του ∫ ((x + 1)³ + (x + 2)³)/((x + 1)³(x + 2)³) dx με διάσπαση του κλάσματος σε δύο απλά κλάσματα.', 27: 'Υπολογισμός του ∫ ∛x/(x ∛(33 + ∛x)) dx με την αντικατάσταση u = 33 + ∛x. Λυμένο βήμα βήμα.', 28: 'Υπολογισμός του ∫ sec√x tan√x/√x dx με την αντικατάσταση u = √x. Το αποτέλεσμα είναι 2 sec√x + C.', 29: 'Υπολογισμός του ∫ dx/(√x(2013 + √x)⁵) με την αντικατάσταση u = 2013 + √x. Λυμένο βήμα βήμα.', 30: 'Να υπολογιστεί το ολοκλήρωμα της ρίζας (−b + √(b² − 4ac))/(2a) ως προς b, από 2√(ac) έως 2√(2ac).', 31: 'Υπολογισμός του ∫ sin 2x/(1 + cos 4x)² dx με τον τύπο 1 + cos 4x = 2cos²2x και την αντικατάσταση u = cos 2x.', 33: 'Υπολογισμός του ∫ √(4 + (x² − 1/x²)²) dx: η υπόρριζη ποσότητα είναι τέλειο τετράγωνο, (x² + 1/x²)².', 34: 'Υπολογισμός του ∫ x/(x³ + 3x² + 3x + 1) dx: ο παρονομαστής είναι (x + 1)³ και η αντικατάσταση u = x + 1 το λύνει.', 35: 'Βίντεο που οπτικοποιεί τα επικαμπύλια ολοκληρώματα στο μιγαδικό επίπεδο και εξηγεί γεωμετρικά τι υπολογίζουν.', 36: 'Ο νόμος των μεγάλων αριθμών και η ολοκλήρωση Monte Carlo: εκτίμηση του όγκου της μοναδιαίας σφαίρας με τυχαία σημεία.', 37: 'Υπολογισμός του ∫₂³ (x + 5)/(4 − x)⁴ dx με την αντικατάσταση u = 4 − x. Λυμένο βήμα βήμα.', 38: 'Υπολογισμός του ∫ x/√(7x² + 7) dx με την αντικατάσταση u = 7x² + 7. Λυμένο βήμα βήμα.', 39: 'Να υπολογιστεί το ολοκλήρωμα της e^(x + eˣ) από ln(ln 2) έως ln[2 ln(e + 1)], με την αντικατάσταση u = eˣ.', 40: 'Υπολογισμός του ∫ dx/(√x(2012 + √x)⁵) με την αντικατάσταση u = 2012 + √x. Λυμένο βήμα βήμα.', 41: 'Υπολογισμός του ∫ (x + 1)/(x² + 2x + 2012)⁹ dx με την αντικατάσταση u = x² + 2x + 2012.', 42: 'Να υπολογιστεί το γενικευμένο ολοκλήρωμα ∫₁^∞ (sec⁻¹(x²) − sec⁻¹(√x))/(x log x) dx. Ένα ολοκλήρωμα τύπου Frullani.', 43: 'Να υπολογιστεί το γενικευμένο ολοκλήρωμα ∫₁^∞ ⌊x²⌋/x⁵ dx, όπου ⌊·⌋ το ακέραιο μέρος.', 44: 'Να υπολογιστεί το ολοκλήρωμα ∫₋₁¹ ∛x log(1 + eˣ) dx. Η αντικατάσταση x → −x αποκαλύπτει μια χρήσιμη συμμετρία.', 45: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ (1 − x)/(x^(5/2) + x^(3/2) + x^(1/2)) dx με την αντικατάσταση x = t².', 46: 'Να υπολογιστεί το ολοκλήρωμα ∫₁² cos(arcsin(tan(arccos(sin(arctan x))))) dx. Η συνάρτηση απλοποιείται σε √(1 − 1/x²).', 47: 'Να υπολογιστεί το ολοκλήρωμα ∫₁² √(1 − 1/x)/(x² − 1) dx με κατάλληλη αντικατάσταση.', 48: 'Από τα εμβαδά τριών χωρίων ανάμεσα στις f και g, ποιες από τρεις σχέσεις με ∫(f − g) είναι σωστές; Ερώτηση πολλαπλής επιλογής.', 49: 'Να υπολογιστεί το ολοκλήρωμα ∫₁ᵉ (2x² + 1)/(x³ + x log x) dx. Ο αριθμητής σχετίζεται με την παράγωγο του παρονομαστή.'}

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
