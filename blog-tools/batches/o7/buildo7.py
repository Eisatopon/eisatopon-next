"""o7: Ολοκληρώματα 4–6/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={}
DRAFT={4:'Η ολοκληρωτέα √(1 − √x)/√x δεν ορίζεται στο (1, 9] (1 − √x < 0)· και η «σωστή» επιλογή β) ∫₋₂⁰ 2√u du έχει ρίζα αρνητικού· λάθος εκφώνηση (πιθανότατα από μετάφραση άσκησης)',
 45:'Η υπόθεση ∫ₓ^2014 f ≥ (1 + x²)/2 είναι αδύνατη (για x = 2014 δίνει 0 ≥ (1 + 2014²)/2)· κακή προσαρμογή του IMC 1995 P2 — δεν διορθώνεται με βεβαιότητα'}
DELS=dict(SKIP)
EXTDEL={'1008123476609353475':'o4#13 «ΒΙΒΛΙΟ: Handbook of Integral Equations» (2025-01-22) νεότερο του o7#22 (2024-05-13, ίδια ανάρτηση)',
 '598591934438958596':'o4#33 «MIT 2023: ∫ ln(x/π)/(ln x)^(ln(πe)) dx» (2024-11-13) νεότερο του o7#13 (2024-05-20, ίδιο πρόβλημα)'}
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
PRE={0:A('V=\\pi\\int_a^b f(x)^2\\,dx=\\pi\\int_a^b\\big(4\\cos(0.13x)\\big)^2dx'),6:A('\\int_{-9}^{9}\\sin\\left(\\sqrt[3]{x}\\right)dx'),
 7:A('\\int_{-2}^{2}\\Big(\\big(((x^2-2)^2-2)^2-2\\big)^2-2\\Big)\\,dx'),8:A('\\int_0^{\\pi/6}\\log\\left(\\sqrt3+\\tan x\\right)dx'),
 9:A('\\int_{-1}^{1}\\left|\\,\\left|\\,\\left|\\,|x|-\\frac23\\right|-\\frac{2}{3^2}\\right|-\\frac{2}{3^3}\\right|-\\cdots\\right|\\,dx'),
 11:A('\\int_{1/2}^{2}\\log\\left(\\frac{\\log\\left(x+\\frac1x\\right)}{\\log\\left(x^2-x+\\frac{17}{4}\\right)}\\right)dx'),
 12:A('\\int\\frac{\\sin x}{2e^x+\\cos x+\\sin x}\\,dx'),13:A('\\int\\frac{\\ln(x/\\pi)}{(\\ln x)^{\\ln(\\pi e)}}\\,dx'),16:A('\\int\\frac{dx}{\\sqrt{ax+b}}=\\frac{2\\sqrt{ax+b}}{a}+C'),
 18:A('\\int_0^1 e^{x+e^x+e^{e^x}+e^{e^{e^x}}}\\,dx'),19:A('\\lim_{n\\to\\infty}\\left(\\int_0^1\\sum_{k=1}^{n}\\frac{(kx)^4}{n^5}\\,dx\\right)'),
 20:A('\\int_0^{\\pi/4}\\frac{1+2e^{-\\pi x}+2e^{-4\\pi x}+2e^{-9\\pi x}+\\cdots}{1+2e^{-\\pi/x}+2e^{-4\\pi/x}+2e^{-9\\pi/x}+\\cdots}\\,dx=\\sqrt{\\pi}'),
 23:A('\\int\\frac{\\sin x}{1+\\sin x}\\cdot\\frac{\\cos x}{1+\\cos x}\\,dx'),24:A('\\int_0^{2024}x^{2024}\\log_{2024}x\\,dx'),25:A('\\int_0^1\\left(1-\\sqrt[2024]{x}\\right)^{2024}dx'),
 26:A('\\int_0^1\\frac{\\log(1+x^2+x^3+x^4+x^5+x^6+x^7+x^9)}{x}\\,dx'),
 27:A('\\int\\begin{vmatrix}x&1&0&0&0\\\\1&x&1&0&0\\\\0&1&x&1&0\\\\0&0&1&x&1\\\\0&0&0&1&x\\end{vmatrix}dx'),
 28:A('\\int\\frac{1+x}{x^2e^x+x}\\,dx'),29:A('\\int_0^1\\frac{\\log x\\,\\big(\\log(1-x)\\big)^2}{x}\\,dx'),30:A('\\int_0^{\\infty}\\frac{dx}{(x+1)\\left(\\log^2x+\\pi^2\\right)}'),
 32:A('\\int_{-x}^{x}e^{-\\pi^2}\\,d\\pi=\\sqrt{\\infty}'),33:A('\\int\\frac{e^{2x}}{(1-e^x)^{2024}}\\,dx'),
 34:A('\\int_0^1 e^{e^{e^{\\cdots^{e^x}}}}\\cdot\\ldots\\cdot e^{e^{e^x}}\\cdot e^{e^x}\\cdot e^x\\,dx'),35:A('\\int\\log x\\left(\\left(\\frac{x}{e}\\right)^x+\\left(\\frac{e}{x}\\right)^x\\right)dx'),
 37:A('\\int_0^1\\frac{e^x}{1+x}\\,dx'),38:A('I=\\int_0^{\\pi}\\frac{x\\sin x}{1+\\cos^2x}\\,dx'),
 39:A('\\int_0^1\\frac{x^4\\ln^2x\\,\\ln^2(1-x)\\,\\ln^2(1+x)}{(1+x^2)^4}\\,dx'),41:A('\\int_{-\\infty}^{\\infty}\\frac{dx}{x^4+x^3+x^2+x+1}=\\frac{\\sqrt{10+2\\sqrt5}}{5}\\,\\pi'),
 42:A('\\int_{\\pi/12}^{\\pi/11}\\frac{\\frac{\\sqrt{\\sin x}}{\\sqrt{\\sin x}+\\sqrt{\\cos x}}}{\\frac{\\sqrt{\\sin x}+\\sqrt{\\cos x}+\\sqrt{\\tan x}}{\\sqrt{\\sin x}+\\sqrt{\\cos x}+\\sqrt{\\tan x}+\\sqrt{\\cot x}}}\\,dx'),
 43:A('\\int_0^{\\pi}\\frac{x^2}{(1+\\sin x)^2}\\,dx'),48:A('\\int_{e^e}^{e^{e^e}}\\frac{dx}{x\\ln x\\,\\ln(\\ln x)}')}
FIMG={}
TY={3:[('υπολογιατεί','υπολογιστεί'),('ολπκλήρωμα','ολοκλήρωμα')],29:[('υπολογιατεί','υπολογιστεί')],34:[('υπολογιατεί','υπολογιστεί')],46:[('υπολογιατεί','υπολογιστεί')],
 32:[('Guassain','Gaussian')],
 14:[('\\DeclareMathOperator{\\sech}{sech}\\sech','\\operatorname{sech}'),('\\DeclareMathOperator{\\csch}{csch}\\csch','\\operatorname{csch}'),
     ('\\int \\frac{\\sin(x^2)}{x} dx =  \\text{S}(x) + C','\\int \\frac{\\sin(x^2)}{x} dx = \\frac12\\text{Si}(x^2) + C'),
     ('\\int \\frac{\\cos(x^2)}{x} dx =  \\text{C}(x) + C','\\int \\frac{\\cos(x^2)}{x} dx = \\frac12\\text{Ci}(x^2) + C')]}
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
TITLE={0: '🧮 Όγκος στερεού εκ περιστροφής με ολοκλήρωμα (GeoGebra)', 1: '∫ Το ολοκλήρωμα ∫₀² (|sin πx| + |cos πx|) dx', 2: '∫ Το ολοκλήρωμα ∫₁ᵉ log(x²⁰²⁴)/x dx', 3: '∫ ASMT 2016: ολοκλήρωμα συνάρτησης και της αντίστροφής της', 5: '🔔 Απόδειξη ότι ∫₋∞^∞ e^(−x²) dx = √π', 6: '🐝 MIT Integration Bee 2014: ∫₋₉⁹ sin(∛x) dx', 7: '∫ Ένα ολοκλήρωμα με εμφωλευμένα τετράγωνα: ∫₋₂² ((((x² − 2)² − 2)² − 2)² − 2) dx', 8: '∫ Το ολοκλήρωμα ∫₀^(π/6) log(√3 + tan x) dx', 9: '∫ Ένα ολοκλήρωμα με άπειρες εμφωλευμένες απόλυτες τιμές', 10: '🐝 MIT Integration Bee 2024: τα θέματα του προκριματικού (PDF)', 11: '∫ Το ολοκλήρωμα ∫ από 1/2 έως 2 του log(log(x + 1/x)/log(x² − x + 17/4)) dx', 12: '🐝 MIT 2023: ∫ sin x/(2eˣ + cos x + sin x) dx', 13: '🐝 MIT 2023: ∫ ln(x/π)/(ln x)^(ln(πe)) dx', 14: '📋 Τυπολόγιο ολοκληρωμάτων: βασικά, υπερβολικά και ειδικές συναρτήσεις', 15: '∫ Το ολοκλήρωμα ∫ 2/⁴√(x⁻¹ − x^(1/4)) dx', 16: '∫ Να αποδειχθεί ότι ∫ dx/√(ax + b) = 2√(ax + b)/a + C', 17: '∫ Η ανισότητα του Wirtinger για περιοδικές συναρτήσεις', 18: '∫ Το ολοκλήρωμα ∫₀¹ e^(x + eˣ + e^(eˣ) + e^(e^(eˣ))) dx', 19: '∫ Όριο ολοκληρώματος με άθροισμα: lim ∫₀¹ Σ (kx)⁴/n⁵ dx', 20: '∫ Ένα ολοκλήρωμα με συναρτήσεις θήτα που ισούται με √π', 21: '📚 Βιβλίο: Differential and Integral Equations (PDF)', 22: '📚 Βιβλίο: Handbook of Integral Equations (PDF)', 23: '∫ Το ολοκλήρωμα ∫ (sin x/(1 + sin x))·(cos x/(1 + cos x)) dx', 24: '∫ Το ολοκλήρωμα ∫₀²⁰²⁴ x²⁰²⁴ log₂₀₂₄x dx', 25: '∫ Το ολοκλήρωμα ∫₀¹ (1 − ²⁰²⁴√x)²⁰²⁴ dx', 26: '∫ Ένα ολοκλήρωμα με λογάριθμο πολυωνύμου: ∫₀¹ log(1 + x² + ⋯ + x⁹)/x dx', 27: '∫ Το ολοκλήρωμα μιας ορίζουσας 5 × 5', 28: '∫ Το ολοκλήρωμα ∫ (1 + x)/(x²eˣ + x) dx', 29: '∫ Το ολοκλήρωμα ∫₀¹ log x (log(1 − x))²/x dx', 30: '∫ Το ολοκλήρωμα ∫₀^∞ dx/((x + 1)(log²x + π²))', 31: '📄 Αριθμητική ολοκλήρωση με τις μεθόδους του τραπεζίου και του Simpson (PDF)', 32: '😄 Μαθηματικό αστείο: ∫ e^(−π²) dπ = √∞', 33: '∫ Το ολοκλήρωμα ∫ e²ˣ/(1 − eˣ)²⁰²⁴ dx', 34: '∫ Ένα ολοκλήρωμα με πύργους εκθετικών του e', 35: '∫ Το ολοκλήρωμα ∫ log x ((x/e)ˣ + (e/x)ˣ) dx', 36: '∫ Το ολοκλήρωμα ∫ x^(ln(√π e))/π^(ln √x) dx', 37: '∫ Το ολοκλήρωμα ∫₀¹ eˣ/(1 + x) dx', 38: '∫ Το ολοκλήρωμα ∫₀^π x sin x/(1 + cos²x) dx', 39: '∫ Ένα δύσκολο ολοκλήρωμα με τρεις λογαρίθμους στο τετράγωνο', 40: '🧮 Διπλά ολοκληρώματα στο GeoGebra', 41: '🐝 MIT Integration Bee 2024, τελικός, πρόβλημα 3', 42: '∫ Ένα ολοκλήρωμα με √sin x, √cos x, √tan x και √cot x', 43: '∫ Ένα «απλό» ολοκλήρωμα; ∫₀^π x²/(1 + sin x)² dx', 44: '🐝 CHMMC 2023: θέματα του προκριματικού του Integration Bee', 46: '∫ Το ολοκλήρωμα ∫ sin(√(4 − 2^(x+2)))/√(1 − 2ˣ) · 2ˣ/cos(√(1 − 2ˣ)) dx', 47: '🎬 Οι ερευνητές νόμιζαν ότι ήταν bug: τα ολοκληρώματα Borwein (βίντεο)', 48: '∫ Το ολοκλήρωμα ∫ dx/(x ln x ln(ln x)) από eᵉ έως e^(eᵉ)', 49: '📐 Τα αθροίσματα Riemann'}
D={0: 'Διαδραστική εφαρμογή GeoGebra: όγκος στερεού εκ περιστροφής V = π∫f(x)² dx, με παράδειγμα την f(x) = 4cos(0,13x).', 1: 'Να υπολογιστεί το ολοκλήρωμα ∫₀² (|sin πx| + |cos πx|) dx, εκμεταλλευόμενοι την περιοδικότητα των απόλυτων τιμών.', 2: 'Να υπολογιστεί το ολοκλήρωμα ∫₁ᵉ log(x²⁰²⁴)/x dx. Με log(x²⁰²⁴) = 2024 ln x και u = ln x, το αποτέλεσμα είναι 1012.', 3: 'Για f(x) = x^(2 ln x) στο [1, ∞), να υπολογιστεί το ∫₁^√e (f(x) + f⁻¹(x)) dx. Πρόβλημα από το ASMT 2016 (Calculus).', 5: 'Απόδειξη του ολοκληρώματος Gauss ∫₋∞^∞ e^(−x²) dx = √π, υψώνοντας στο τετράγωνο και περνώντας σε πολικές συντεταγμένες.', 6: 'Να υπολογιστεί το ολοκλήρωμα ∫₋₉⁹ sin(∛x) dx από το MIT Integration Bee 2014. Η συνάρτηση είναι περιττή.', 7: 'Να υπολογιστεί το ολοκλήρωμα ∫₋₂² ((((x² − 2)² − 2)² − 2)² − 2) dx. Η αντικατάσταση x = 2cos θ αποκαλύπτει πολυώνυμα Chebyshev.', 8: 'Να υπολογιστεί το ολοκλήρωμα ∫₀^(π/6) log(√3 + tan x) dx με την αντικατάσταση x → π/6 − x.', 9: 'Να υπολογιστεί το ολοκλήρωμα ∫₋₁¹ ||||x| − 2/3| − 2/3²| − 2/3³| − ⋯| dx, με άπειρες εμφωλευμένες απόλυτες τιμές.', 10: 'Τα θέματα του προκριματικού γύρου του MIT Integration Bee 2024 σε αρχείο PDF, από τη σελίδα του MIT.', 11: 'Να υπολογιστεί το ολοκλήρωμα από 1/2 έως 2 του log(log(x + 1/x)/log(x² − x + 17/4)) dx. Η συμμετρία x → 1/x βοηθά.', 12: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ sin x/(2eˣ + cos x + sin x) dx, από το MIT Integration Bee 2023.', 13: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ ln(x/π)/(ln x)^(ln(πe)) dx, από το MIT Integration Bee 2023.', 14: 'Τυπολόγιο αόριστων ολοκληρωμάτων: τριγωνομετρικές, υπερβολικές και ειδικές συναρτήσεις (erf, Ei, Si, Ci), Γάμμα, Βήτα και αναγωγικοί τύποι.', 15: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ 2/⁴√(x⁻¹ − x^(1/4)) dx με κατάλληλη αντικατάσταση.', 16: 'Να αποδειχθεί ο τύπος ∫ dx/√(ax + b) = 2√(ax + b)/a + C, με την αντικατάσταση u = ax + b.', 17: 'Η ανισότητα του Wirtinger: για περιοδική f με συνεχή παράγωγο, το ολοκλήρωμα του |f − c|² φράσσεται από το ολοκλήρωμα του |f′|².', 18: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ e^(x + eˣ + e^(eˣ) + e^(e^(eˣ))) dx. Η ολοκληρωτέα είναι παράγωγος μιας σύνθετης εκθετικής.', 19: 'Να υπολογιστεί το όριο lim(n → ∞) ∫₀¹ Σ (kx)⁴/n⁵ dx (k = 1 έως n), συνδυάζοντας ολοκλήρωμα και άθροισμα Riemann.', 20: 'Να αποδειχθεί ότι το ολοκλήρωμα από 0 έως π/4 του λόγου δύο σειρών θήτα ισούται με √π, με τη συναρτησιακή εξίσωση θ(1/x) = √x θ(x).', 21: 'Το βιβλίο Differential and Integral Equations του Peter J. Collins (Oxford), για διαφορικές και ολοκληρωτικές εξισώσεις, σε αρχείο PDF.', 22: 'Το Handbook of Integral Equations των Polyanin και Manzhirov: εγχειρίδιο με λύσεις χιλιάδων ολοκληρωτικών εξισώσεων, σε αρχείο PDF.', 23: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ sin x cos x/((1 + sin x)(1 + cos x)) dx με κατάλληλο μετασχηματισμό.', 24: 'Να υπολογιστεί το ολοκλήρωμα ∫₀²⁰²⁴ x²⁰²⁴ log₂₀₂₄ x dx με ολοκλήρωση κατά παράγοντες.', 25: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ (1 − x^(1/2024))²⁰²⁴ dx, που ανάγεται σε συνάρτηση βήτα.', 26: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ log(1 + x² + x³ + x⁴ + x⁵ + x⁶ + x⁷ + x⁹)/x dx, παραγοντοποιώντας το πολυώνυμο.', 27: 'Να υπολογιστεί το αόριστο ολοκλήρωμα μιας τριδιαγώνιας ορίζουσας 5 × 5 με το x στη διαγώνιο και 1 δίπλα της.', 28: 'Υπολογισμός του αόριστου ολοκληρώματος ∫ (1 + x)/(x²eˣ + x) dx με διάσπαση του κλάσματος. Λυμένο βήμα βήμα.', 29: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ log x (log(1 − x))²/x dx, που οδηγεί σε τιμές της συνάρτησης ζήτα.', 30: 'Να υπολογιστεί το γενικευμένο ολοκλήρωμα ∫₀^∞ dx/((x + 1)(log²x + π²)). Ένα κλασικό ολοκλήρωμα με απλή απάντηση.', 31: 'Σημειώσεις για την αριθμητική ολοκλήρωση με τις μεθόδους του τραπεζίου και του Simpson, σε αρχείο PDF του ΕΜΠ.', 32: 'Ένα αστείο με το ολοκλήρωμα Gauss: αν αλλάξεις ρόλους στο x και στο π, το ∫ e^(−x²) dx = √π γίνεται ∫ e^(−π²) dπ = √∞.', 33: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ e²ˣ/(1 − eˣ)²⁰²⁴ dx με την αντικατάσταση u = 1 − eˣ.', 34: 'Να υπολογιστεί το ολοκλήρωμα από 0 έως 1 του γινομένου των πύργων εκθετικών e^(e^(⋯)), που είναι παράγωγος του μεγαλύτερου πύργου.', 35: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ log x ((x/e)ˣ + (e/x)ˣ) dx. Η παράγωγος του (x/e)ˣ είναι το κλειδί.', 36: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ x^(ln(√π e))/π^(ln √x) dx. Με τις ιδιότητες των δυνάμεων η ολοκληρωτέα γίνεται απλώς x.', 37: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ eˣ/(1 + x) dx. Δεν υπάρχει στοιχειώδης παράγουσα· η λύση εκφράζεται με το εκθετικό ολοκλήρωμα Ei.', 38: 'Να υπολογιστεί το κλασικό ολοκλήρωμα ∫₀^π x sin x/(1 + cos²x) dx με την αντικατάσταση x → π − x. Το αποτέλεσμα είναι π²/4.', 39: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ x⁴ ln²x ln²(1 − x) ln²(1 + x)/(1 + x²)⁴ dx. Μια πραγματική πρόκληση.', 40: 'Διαδραστική εφαρμογή GeoGebra για τα διπλά ολοκληρώματα: ο όγκος κάτω από μια επιφάνεια ως όριο αθροισμάτων ορθογώνιων πρισμάτων.', 41: 'Το πρόβλημα 3 του τελικού του MIT Integration Bee 2024: ∫₋∞^∞ dx/(x⁴ + x³ + x² + x + 1) = π√(10 + 2√5)/5.', 42: 'Να υπολογιστεί το ολοκλήρωμα από π/12 έως π/11 ενός σύνθετου κλάσματος με τις ρίζες των sin x, cos x, tan x και cot x.', 43: 'Να υπολογιστεί το ολοκλήρωμα ∫₀^π x²/(1 + sin x)² dx. Φαίνεται απλό, αλλά χρειάζεται προσοχή.', 44: 'Τα ολοκληρώματα του προκριματικού γύρου του Integration Bee του διαγωνισμού Caltech Harvey Mudd (CHMMC) 2023.', 46: 'Υπολογισμός ενός σύνθετου ολοκληρώματος με 2ˣ, ρίζες και τριγωνομετρικές συναρτήσεις, με την αντικατάσταση u = √(1 − 2ˣ). Λυμένο.', 47: 'Βίντεο για τα ολοκληρώματα Borwein: ένα μοτίβο που δίνει π/2 για επτά όρους και μετά σπάει, τόσο λίγο που οι ερευνητές το πέρασαν για σφάλμα.', 48: 'Να υπολογιστεί το ολοκλήρωμα της 1/(x ln x ln(ln x)) από eᵉ έως e^(eᵉ). Η παράγουσα είναι ln(ln(ln x)) και το αποτέλεσμα 1.', 49: 'Τα αθροίσματα Riemann: προσέγγιση του ορισμένου ολοκληρώματος με ορθογώνια, και πώς το όριό τους δίνει το εμβαδόν κάτω από την καμπύλη.'}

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
