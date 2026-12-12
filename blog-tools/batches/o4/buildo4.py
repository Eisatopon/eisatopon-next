"""o4: Ολοκληρώματα 10/2024–3/2025. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={4:'DUP νεότερο (2025-02-21) του #29 (2024-11-20): ίδιο ολοκλήρωμα min(sin x, cos x)/max(e^sin x, e^cos x) στο [0,2π]',
 41:'DUP νεότερο (2024-10-29) του #42 (2024-10-26): ίδιο ολοκλήρωμα ∫₀^∞ √x ln x/(1 + x²) dx',
 35:'ΒΙΒΛΙΟ «A Garden of Integrals» (AMS 2007): ο μόνος σύνδεσμος, PDF σε softbank.iust.ac.ir, δεν απαντά (502) και είναι πιθανότατα πειρατικό αντίγραφο'}
DRAFT={15:'Η εκφώνηση περιέχει x·ln(x·ln(1/√(x+1))), όπου το όρισμα του εξωτερικού λογαρίθμου είναι αρνητικό για 0 < x < 1 (μάλλον λάθος μεταγραφή του προβλήματος)· το ολοκλήρωμα δεν ορίζεται όπως γράφεται'}
DELS=dict(SKIP)
EXTDEL={'5377118247111703567':'o3#14 «Ένα περίεργο ολοκλήρωμα» (2025-06-09) = νεότερο αντίγραφο του o4#10 (2025-01-24, ίδια εικόνα ∫₀¹ x√(x∛(x⋯)) dx)'}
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
A=ADD
PRE={0:A('I_1=\\int_0^1\\frac{\\tan^{-1}x}{x}\\ln(1-x)\\,dx,\\qquad I_2=\\int_0^1\\frac{\\tan^{-1}x}{x}\\ln(1+x)\\,dx'),
 1:A('\\int\\frac{d(x^2+1)}{x}'),2:A('R=\\{(x,y):0\\le x\\le 9,\\ \\sqrt{x}\\le y\\le 3\\},\\qquad \\text{Εμβαδόν}=\\iint_R dy\\,dx'),
 3:A('\\int_{-4}^{4}\\sqrt{|x|^3}\\,dx'),5:A('I(x)=\\int_2^{x^2}\\frac{dt}{1+\\sqrt t}\\ (x>0),\\qquad I\'(5)=\\,?'),
 6:A('\\int_0^{10}\\sqrt{1-\\cos \\pi x}\\,dx'),8:A('V=\\pi\\int_1^{\\infty}\\frac{dx}{x^2}=\\pi,\\qquad A=2\\pi\\int_1^{\\infty}\\frac1x\\sqrt{1+\\frac{1}{x^4}}\\,dx=\\infty'),
 9:A('\\int_0^1\\frac{-5x^2+5x+4}{x^5+x+1}\\,dx'),10:A('\\int_0^1 x\\sqrt{x\\sqrt[3]{x\\sqrt[4]{x\\cdots}}}\\,dx'),
 11:A('\\int_1^{\\int_1^{\\int_1^{\\cdots}2x\\,dx}2x\\,dx}2x\\,dx'),12:A('\\int_0^{\\pi/4}\\frac{1+x\\cos x\\,(4+2\\sin 2x+x\\cos 2x)}{\\cos x\\sqrt{2+\\sin 2x}}\\,dx'),
 14:A('V=\\int_{-a}^{a}\\pi(a^2-x^2)\\,dx=\\frac{4\\pi a^3}{3}'),18:A('\\int_1^4\\frac{6}{\\sqrt x\\,(1+\\sqrt x)^3}\\,dx'),20:A('\\int_0^1\\frac{(1-x)(1-x^2)(1-x^3)}{(1+x^2)\\ln x}\\,dx=\\ln\\left(\\frac{18\\pi^2}{5\\varpi^4}\\right)'),
 21:A('\\int_0^1\\ln x^{x^x}\\,dx'),24:A('\\int_1^{\\infty}\\frac{e^x+xe^x}{x^2e^{2x}-1}\\,dx'),25:A('\\int_0^1\\ln x\\,\\sin(\\ln x)\\,dx'),
 28:A('\\int_1^{\\infty}\\frac{x-\\lfloor x\\rfloor}{x^4}\\,dx'),29:A('\\int_0^{2\\pi}\\frac{\\min(\\sin x,\\cos x)}{\\max(e^{\\sin x},e^{\\cos x})}\\,dx'),
 30:A('\\int_{-\\infty}^{\\infty}\\frac{2020^{-|x|}}{1+5^{\\sin^{-1}(\\sin^5 x)}}\\,dx'),31:A('\\int_0^{\\pi/2}\\frac{1+\\cos 2x}{3+\\cos 4x}\\,dx=\\frac{\\pi}{4\\sqrt2}'),
 32:A('\\int_0^{\\infty}x^{n-1}e^{-x}\\,dx'),33:A('\\int\\frac{\\ln(x/\\pi)}{(\\ln x)^{\\ln(\\pi e)}}\\,dx'),34:A('\\int_0^1\\frac{\\ln^4 x}{1+x^2}\\,dx=\\frac{5\\pi^5}{64}'),
 36:A('\\int_0^{\\pi/2}\\ln\\big(9\\cos^2x+\\sin^2x\\big)\\,dx'),37:A('\\int_0^{2\\pi}\\frac{x}{\\varphi+\\sin^2x}\\,dx=\\frac{2\\pi^2}{\\varphi\\sqrt{\\varphi}}'),
 38:A('\\int\\frac{x^2+x}{(e^x+x+1)^2}\\,dx'),39:A('\\int_0^1(1-x^5)^{11}\\,dx'),40:A('\\int_0^{\\pi/2}\\sin^2x\\,\\ln\\tan x\\,dx'),
 42:A('\\int_0^{\\infty}\\frac{\\sqrt x\\,\\ln x}{1+x^2}\\,dx'),43:A('\\int_0^{\\pi/2}\\sqrt[3]{\\sin^8x\\cos^4x}\\,dx'),44:A('\\int_0^{\\infty}x\\cos x\\,\\ln x\\,e^{-x}\\,dx'),
 45:A('\\int\\frac{\\ln(x+1)-\\ln x}{x(x+1)}\\,dx'),46:A('\\int_0^1\\frac{\\sin^2(\\ln x)}{\\ln x}\\,dx'),47:A('\\int\\frac{(\\ln x)^8+1}{x}\\,dx'),
 48:A('\\int\\frac{x}{x^4+6x^2+9}\\,dx')}
FIMG={}
TY={2:[(re.compile(r'<a href="https://x\.com/CalculusCanvas"[^>]*>(.*?)</a>',re.S),'\\1')],
 16:[('Find a closed form:','Να βρεθεί κλειστή μορφή για το'),('Proposed by Ankush','Πρόταση: Ankush'),
     ('Solution by Ose Favour - Nigeria</span></b> \\[','Λύση: Ose Favour - Nigeria</span></b><br />Με την αντικατάσταση \\(t=x^a\\), οπότε \\(\\frac{dx}{x}=\\frac{dt}{a\\,t}\\), το εσωτερικό ολοκλήρωμα γίνεται \\(\\frac{1}{a}J\\), όπου \\(J=\\int_0^1\\frac{\\arcsin t\\,\\arccos t}{t}\\,dt\\). Άρα \\(\\Omega=J\\int_1^{e^{\\pi}}\\frac{da}{a}=\\pi J\\). Υπολογίζουμε το \\(J\\): \\['),
     ('\\Omega = \\int_{0}^{1} \\frac{\\arccos(x)','J = \\int_{0}^{1} \\frac{\\arccos(x)'),('\\, dx \\cong','\\, dx ='),
     ('= \\frac{7}{8} \\zeta(3). \\]','= \\frac{7}{8} \\zeta(3). \\] Επομένως \\(\\Omega=\\pi J=\\dfrac{7\\pi}{8}\\zeta(3)\\approx 3{,}304\\).')],
 26:[('http://ebooks.edu.gr/','https://ebooks.edu.gr/')],
 39:[('υπολογιατεί','υπολογιστεί')],
 23:[(re.compile(r'<div class="separator"[^>]*>\s*<a [^>]*moz4Ecq30BjPA9oM[^>]*>\s*<img[^>]*>\s*</a>\s*</div>',re.S),'')]}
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
TITLE={0: '∫ Δύο ολοκληρώματα με arctan και λογαρίθμους: I₁ και I₂', 1: '∫ Το ολοκλήρωμα ∫ d(x² + 1)/x – Ερώτηση πολλαπλής επιλογής', 2: '∬ Εμβαδόν χωρίου με διπλό ολοκλήρωμα: η περιοχή ανάμεσα στην y = √x και την y = 3', 3: '∫ Το ολοκλήρωμα ∫₋₄⁴ √|x|³ dx', 5: '∫ Παράγωγος ολοκληρώματος με μεταβλητό άκρο: Να βρεθεί το I′(5)', 6: '∫ Το ολοκλήρωμα ∫₀¹⁰ √(1 − cos πx) dx', 7: '∫ Ολοκλήρωμα που θέλει κόλπο: ∫(√(−x² + 8x − 7) + 3) dx', 8: '📯 Το κέρας του Γαβριήλ: πεπερασμένος όγκος, άπειρη επιφάνεια', 9: '∫ Το ολοκλήρωμα ∫₀¹ (−5x² + 5x + 4)/(x⁵ + x + 1) dx', 10: '∫ Το ολοκλήρωμα των άπειρων ριζών: ∫₀¹ x√(x∛(x⋯)) dx', 11: '∫ Ο πύργος της ολοκλήρωσης: ένα ολοκλήρωμα με άκρο ολοκλήρωμα, επ’ άπειρον', 12: '∫ Ένα «ρομαντικό» ολοκλήρωμα με το φεγγάρι', 13: '📚 Βιβλίο: Handbook of Integral Equations (PDF)', 14: '🌐 Όγκος σφαίρας V = 4πa³/3 με ολοκλήρωμα', 16: '∫ Ένα διπλό ολοκλήρωμα με arcsin και arccos από το Romanian Mathematical Magazine', 17: '∫ Τα ολοκληρώματα Borwein και η συνάρτηση sinc', 18: '∫ Το ολοκλήρωμα ∫₁⁴ 6/(√x(1 + √x)³) dx', 19: '🧮 Αθροίσματα Riemann και ολοκλήρωμα σε GeoGebra', 20: '∫ Μια κλειστή μορφή με τη λημνισκατική σταθερά ϖ (Romanian Mathematical Magazine)', 21: '∫ Το ολοκλήρωμα ∫₀¹ ln(x^(xˣ)) dx', 22: '∫ Ελάχιστη τιμή της f(x) = ∫₀¹ |t − x| t dt', 23: '🌐 Όγκος σφαίρας με μοναδιαίους κυλίνδρους (GeoGebra)', 24: '🐝 MIT Integration Bee, πρόβλημα 19: ∫₁^∞ (eˣ + xeˣ)/(x²e²ˣ − 1) dx', 25: '∫ Berkeley 2020: ∫₀¹ ln x · sin(ln x) dx', 26: '📐 Ορισμός του εμβαδού επίπεδου χωρίου με αθροίσματα Riemann', 27: '🧮 Διπλά ολοκληρώματα για τον υπολογισμό όγκου (GeoGebra)', 28: '∫ Το ολοκλήρωμα ∫₁^∞ (x − ⌊x⌋)/x⁴ dx', 29: '∫ Berkeley 2020: ∫₀^2π min(sin x, cos x)/max(e^sin x, e^cos x) dx', 30: '∫ Berkeley 2020: ∫₋∞^∞ 2020^(−|x|)/(1 + 5^(arcsin(sin⁵x))) dx', 31: '∫ Να αποδειχθεί ότι ∫₀^(π/2) (1 + cos 2x)/(3 + cos 4x) dx = π/(4√2)', 32: '∫ Το ολοκλήρωμα ∫₀^∞ xⁿ⁻¹e⁻ˣ dx και η συνάρτηση Γάμμα', 33: '∫ MIT 2023: ∫ ln(x/π)/(ln x)^(ln(πe)) dx', 34: '∫ Να αποδειχθεί ότι ∫₀¹ ln⁴x/(1 + x²) dx = 5π⁵/64', 36: '∫ Το ολοκλήρωμα ∫₀^(π/2) ln(9cos²x + sin²x) dx', 37: '∫ Ένα ολοκλήρωμα με τον χρυσό αριθμό: ∫₀^2π x/(φ + sin²x) dx', 38: '∫ Το ολοκλήρωμα ∫ (x² + x)/(eˣ + x + 1)² dx', 39: '∫ Το ολοκλήρωμα ∫₀¹ (1 − x⁵)¹¹ dx', 40: '∫ Το ολοκλήρωμα ∫₀^(π/2) sin²x ln(tan x) dx', 42: '∫ Το ολοκλήρωμα ∫₀^∞ √x ln x/(1 + x²) dx', 43: '∫ Το ολοκλήρωμα ∫₀^(π/2) ∛(sin⁸x cos⁴x) dx', 44: '∫ Το ολοκλήρωμα ∫₀^∞ x cos x ln x e⁻ˣ dx', 45: '∫ Το ολοκλήρωμα ∫ (ln(x + 1) − ln x)/(x(x + 1)) dx', 46: '∫ Το ολοκλήρωμα ∫₀¹ sin²(ln x)/ln x dx', 47: '∫ Το ολοκλήρωμα ∫ ((ln x)⁸ + 1)/x dx', 48: '∫ Το ολοκλήρωμα ∫ x/(x⁴ + 6x² + 9) dx', 49: '🎬 Πώς βρίσκουμε τον όγκο οποιουδήποτε σχήματος με Λογισμό (βίντεο)'}
D={0: 'Να υπολογιστούν τα ολοκληρώματα I₁ = ∫₀¹ (arctan x/x) ln(1 − x) dx και I₂ = ∫₀¹ (arctan x/x) ln(1 + x) dx.', 1: 'Να βρεθεί το αόριστο ολοκλήρωμα ∫ d(x² + 1)/x. Ερώτηση πολλαπλής επιλογής που ελέγχει την κατανόηση του διαφορικού d(x² + 1).', 2: 'Υπολογισμός του εμβαδού του χωρίου R = {0 ≤ x ≤ 9, √x ≤ y ≤ 3} με διπλό ολοκλήρωμα και αλλαγή της σειράς ολοκλήρωσης.', 3: 'Να υπολογιστεί το ολοκλήρωμα ∫₋₄⁴ √|x|³ dx, εκμεταλλευόμενοι ότι η ολοκληρωτέα συνάρτηση είναι άρτια.', 5: 'Αν I(x) = ∫₂^(x²) dt/(1 + √t) για x > 0, να βρεθεί το I′(5) με το θεμελιώδες θεώρημα του Ολοκληρωτικού Λογισμού και τον κανόνα της αλυσίδας.', 6: 'Υπολογισμός του ∫₀¹⁰ √(1 − cos πx) dx με τον τύπο 1 − cos 2θ = 2sin²θ. Προσοχή στην απόλυτη τιμή |sin(πx/2)|.', 7: 'Να υπολογιστεί ένα ολοκλήρωμα της √(−x² + 8x − 7) + 3, πρώτα μόνο με γνώσεις Β΄ Λυκείου (εμβαδόν κυκλικού τμήματος) και μετά με αλλαγή μεταβλητής.', 8: 'Το κέρας του Γαβριήλ, που σχηματίζεται από την y = 1/x για x ≥ 1, έχει όγκο π αλλά άπειρη επιφάνεια. Το παράδοξο με ολοκληρώματα.', 9: 'Να υπολογιστεί το ορισμένο ολοκλήρωμα ∫₀¹ (−5x² + 5x + 4)/(x⁵ + x + 1) dx. Το κλειδί είναι η παραγοντοποίηση του x⁵ + x + 1.', 10: 'Υπολογισμός του ∫₀¹ x√(x∛(x⁴√(x⋯))) dx: ο εκθέτης είναι το άθροισμα Σ1/n! = e − 1, άρα το ολοκλήρωμα ισούται με 1/e.', 11: 'Ένας «πύργος» ολοκληρωμάτων: το άνω άκρο του ∫₁ 2x dx είναι το ίδιο ολοκλήρωμα, επ’ άπειρον. Σε ποια τιμή καταλήγει;', 12: 'Να υπολογιστεί το ∫₀^(π/4) (1 + x cos x(4 + 2 sin 2x + x cos 2x))/(cos x √(2 + sin 2x)) dx. Ένα ολοκλήρωμα με «ρομαντική» εικόνα.', 13: 'Το Handbook of Integral Equations των Polyanin και Manzhirov: εγχειρίδιο με λύσεις χιλιάδων ολοκληρωτικών εξισώσεων, σε αρχείο PDF.', 14: 'Ο όγκος σφαίρας ακτίνας a ως άθροισμα κυκλικών δίσκων: V = ∫₋ₐᵃ π(a² − x²) dx = 4πa³/3.', 16: 'Κλειστή μορφή για ένα διπλό ολοκλήρωμα με arcsin(xᵃ)arccos(xᵃ)/x. Με την αντικατάσταση t = xᵃ προκύπτει Ω = 7πζ(3)/8.', 17: 'Τα ολοκληρώματα Borwein: γινόμενα της συνάρτησης sinc(x) = sin x/x που δίνουν την ίδια τιμή για πολλούς όρους, μέχρι που το μοτίβο σπάει.', 18: 'Υπολογισμός του ∫₁⁴ 6/(√x(1 + √x)³) dx με την αντικατάσταση u = 1 + √x. Το αποτέλεσμα είναι 5/6.', 19: 'Διαδραστική εφαρμογή GeoGebra: αθροίσματα Riemann για μια συνάρτηση και πώς προσεγγίζουν το ορισμένο ολοκλήρωμα καθώς πυκνώνει η διαμέριση.', 20: 'Να αποδειχθεί ότι ∫₀¹ (1 − x)(1 − x²)(1 − x³)/((1 + x²) ln x) dx = ln(18π²/(5ϖ⁴)), όπου ϖ η λημνισκατική σταθερά.', 21: 'Να υπολογιστεί το ∫₀¹ ln(x^(xˣ)) dx = ∫₀¹ xˣ ln x dx. Ένα ολοκλήρωμα που συνδέεται με το «Όνειρο του Δευτεροετούς» (Sophomore’s Dream).', 22: 'Δίνεται η f(x) = ∫₀¹ |t − x| t dt, x ∈ ℝ. Να γίνει η γραφική της παράσταση και να βρεθεί η ελάχιστη τιμή της.', 23: 'Διαδραστική εφαρμογή GeoGebra: προσέγγιση του όγκου σφαίρας με κυλίνδρους, ως εισαγωγή στον υπολογισμό όγκου με ολοκλήρωμα.', 24: 'Να υπολογιστεί το γενικευμένο ολοκλήρωμα ∫₁^∞ (eˣ + xeˣ)/(x²e²ˣ − 1) dx, πρόβλημα 19 του κανονικού γύρου του MIT Integration Bee.', 25: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ ln x · sin(ln x) dx, από το Berkeley Integration Bee 2020.', 26: 'Πώς ορίζεται το εμβαδόν του χωρίου κάτω από τη γραφική παράσταση συνεχούς f ≥ 0 στο [α, β] ως όριο αθροισμάτων Riemann.', 27: 'Διαδραστική εφαρμογή GeoGebra: υπολογισμός όγκου κάτω από την επιφάνεια f(x, y) = cos x + sin y + 3 με διπλό ολοκλήρωμα.', 28: 'Να υπολογιστεί το γενικευμένο ολοκλήρωμα ∫₁^∞ (x − ⌊x⌋)/x⁴ dx, όπου ⌊x⌋ το ακέραιο μέρος. Πρόβλημα πανεπιστημιακού επιπέδου.', 29: 'Να υπολογιστεί το ∫₀^2π min(sin x, cos x)/max(e^sin x, e^cos x) dx, από το Berkeley Integration Bee 2020.', 30: 'Να υπολογιστεί το ∫₋∞^∞ 2020^(−|x|)/(1 + 5^(arcsin(sin⁵x))) dx, από το Berkeley Integration Bee 2020. Η συμμετρία x → −x είναι το κλειδί.', 31: 'Να αποδειχθεί ότι ∫₀^(π/2) (1 + cos 2x)/(3 + cos 4x) dx = π/(4√2). Ένα τριγωνομετρικό ορισμένο ολοκλήρωμα.', 32: 'Να υπολογιστεί το ∫₀^∞ xⁿ⁻¹e⁻ˣ dx για φυσικό n. Είναι ο ορισμός της συνάρτησης Γάμμα και ισούται με (n − 1)!.', 33: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ ln(x/π)/(ln x)^(ln(πe)) dx, από το MIT Integration Bee 2023.', 34: 'Να αποδειχθεί ότι ∫₀¹ ln⁴x/(1 + x²) dx = 5π⁵/64. Ένα ολοκλήρωμα που συνδέεται με τη συνάρτηση βήτα του Dirichlet.', 36: 'Να υπολογιστεί το ∫₀^(π/2) ln(9cos²x + sin²x) dx. Ένα κλασικό λογαριθμικό ολοκλήρωμα με απάντηση π ln 2.', 37: 'Να αποδειχθεί ότι ∫₀^2π x/(φ + sin²x) dx = 2π²/(φ√φ), όπου φ ο χρυσός αριθμός.', 38: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ (x² + x)/(eˣ + x + 1)² dx με κατάλληλο μετασχηματισμό του κλάσματος.', 39: 'Να υπολογιστεί το ορισμένο ολοκλήρωμα ∫₀¹ (1 − x⁵)¹¹ dx, που ανάγεται σε συνάρτηση βήτα.', 40: 'Να υπολογιστεί το ∫₀^(π/2) sin²x ln(tan x) dx. Η συμμετρία x → π/2 − x απλοποιεί σημαντικά τον υπολογισμό.', 42: 'Να υπολογιστεί το γενικευμένο ολοκλήρωμα ∫₀^∞ √x ln x/(1 + x²) dx.', 43: 'Να υπολογιστεί το ∫₀^(π/2) ∛(sin⁸x cos⁴x) dx με τη βοήθεια της συνάρτησης βήτα.', 44: 'Να υπολογιστεί το γενικευμένο ολοκλήρωμα ∫₀^∞ x cos x ln x e⁻ˣ dx.', 45: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ (ln(x + 1) − ln x)/(x(x + 1)) dx με την αντικατάσταση u = ln((x + 1)/x).', 46: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ sin²(ln x)/ln x dx, με αντικατάσταση και το ολοκλήρωμα του Frullani.', 47: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ ((ln x)⁸ + 1)/x dx με την αντικατάσταση u = ln x.', 48: 'Υπολογισμός του αόριστου ολοκληρώματος ∫ x/(x⁴ + 6x² + 9) dx με την αντικατάσταση u = x² + 3.', 49: 'Βίντεο: πώς ο Ολοκληρωτικός Λογισμός υπολογίζει τον όγκο οποιουδήποτε στερεού με τη μέθοδο των εγκάρσιων τομών.'}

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
