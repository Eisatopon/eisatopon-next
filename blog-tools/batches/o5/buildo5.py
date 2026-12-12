"""o5: Ολοκληρώματα 7–10/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={21:'DUP νεότερο (2024-08-31) του #25 (2024-08-27): ίδια εικόνα ∫₁² sec√x tan√x/√x dx με λύση',
 33:'DUP νεότερο (2024-08-17) του #45 (2024-08-01): ∫₀¹ ln⁴x/(1 + x²) dx = 5π⁵/64',
 41:'DUP νεότερο (2024-08-06) του #45 (2024-08-01): ∫₀¹ ln⁴x/(1 + x²) dx = 5π⁵/64'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'523124235900457229':'o4#34 (2024-11-12) νεότερο του o5#45: ∫₀¹ ln⁴x/(1 + x²) dx = 5π⁵/64',
 '812442224255831732':'o4#11 «Ο πύργος της ολοκλήρωσης» (2025-01-22) νεότερο του o5#18 (2024-09-04): ίδιος πύργος ∫₁ 2x dx',
 '2850565031230158953':'o2#45 «Ο χρυσός αριθμός φ και ένα όμορφο γενικευμένο ολοκλήρωμα» (2025-08-01) νεότερο του o5#13 (2024-09-09): ∫₀^∞ dx/(1 + x^φ)^φ'}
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
PRE={0:A('\\int\\frac{x}{e^{x^2}}\\,dx'),1:A('\\int_0^1\\cos\\left(\\ln\\frac{x}{2-x}\\right)dx'),
 4:A('\\int u\\,\\frac{dv}{dx}\\,dx=uv-\\int v\\,\\frac{du}{dx}\\,dx'),5:A('\\int_0^{+\\infty}\\left(1+t^a\\right)^{-b}\\,dt=1'),
 7:A('\\int\\sec^7x\\,\\tan x\\,dx'),9:ADDT('Το ολοκλήρωμα \\(\\displaystyle\\int_0^{\\pi/2}\\frac{x}{\\tan x}\\,dx\\) γράφεται στη μορφή \\(a^b\\pi\\ln c\\), όπου \\(a,b,c\\) ακέραιοι με το \\(c\\) όσο το δυνατόν μικρότερο. Να υπολογιστεί το \\(a+b+c\\).','\\int_0^{\\pi/2}\\frac{x}{\\tan x}\\,dx=a^b\\,\\pi\\ln c'),
 10:A('\\int\\frac{dx}{x^2\\sqrt{1-x^2}}'),12:A('\\int_0^9\\sqrt[9]{x^2\\sqrt{x^5}}\\,dx'),13:A('\\int_0^{\\infty}\\frac{dx}{\\left(1+x^{\\varphi}\\right)^{\\varphi}}=1'),
 14:ADDT('Ποιο είναι μεγαλύτερο;','\\int_0^1 x^x\\,dx\\qquad\\text{ή}\\qquad\\int_0^1\\!\\!\\int_0^1 (xy)^{xy}\\,dx\\,dy'),
 15:ADDT('Η σωστή μορφή της ισότητας είναι η παρακάτω (στην εικόνα ο συντελεστής \\(\\frac34\\) πρέπει να είναι \\(\\frac43\\), αφού \\(\\int_0^{\\infty}\\left(\\frac{\\sin x}{x}\\right)^3dx=\\frac{3\\pi}{8}\\) και \\(\\int_0^{\\infty}\\left(\\frac{\\sin x}{x}\\right)^4dx=\\frac{\\pi}{3}\\)):','\\int_0^{\\infty}\\frac{\\sin x}{x}\\,dx=\\int_0^{\\infty}\\left(\\frac{\\sin x}{x}\\right)^2dx=\\frac43\\int_0^{\\infty}\\left(\\frac{\\sin x}{x}\\right)^3dx=\\frac32\\int_0^{\\infty}\\left(\\frac{\\sin x}{x}\\right)^4dx=\\frac{\\pi}{2}'),
 16:A('\\int_0^1 x^{-x}\\,dx'),17:A('\\int_0^1\\frac{x}{\\sqrt{4x^2+1}}\\,dx'),18:A('\\int_1^{\\int_1^{\\int_1^{\\cdots}2x\\,dx}2x\\,dx}2x\\,dx'),
 19:A('\\int\\frac{dx}{x^2+2x+10}'),20:A('\\int\\frac{(1+\\sqrt3)^x}{(1+\\sqrt3)^x+(2+\\sqrt3)^x}\\,dx'),22:A('\\int_{1/2}^{\\sqrt3/2}\\frac{dx}{x^2\\sqrt{1-x^2}}'),
 23:A('\\int_0^{\\ln\\sqrt3}\\frac{dx}{e^x+\\frac{1}{e^x}}'),24:A('\\int_0^1\\sqrt{x^3}\\sqrt{x^5}\\sqrt{x^7}\\sqrt{x^9}\\sqrt{x^{11}}\\,dx'),
 25:A('\\int_1^2\\frac{\\sec\\sqrt x\\,\\tan\\sqrt x}{\\sqrt x}\\,dx'),26:A('I=\\int_0^{\\pi/2}\\frac{\\sin 25x}{\\sin x}\\,dx'),
 28:A('\\int\\frac{x+4}{x^2+4}\\,dx'),29:A('\\int\\frac{\\tan^{-1}x}{x^2}\\,dx'),30:A('\\int\\frac{x^2-x+1}{x^4+x^2}\\,dx'),
 31:A('\\int_1^{\\int_1^{\\int_1^{\\cdots}x\\,dx}x\\,dx}x\\,dx'),32:A('x+\\frac1x+2\\int_{\\pi/2}^{\\pi/7}\\sin x\\,dx=0\\ \\Longrightarrow\\ x^{2023}+\\frac{1}{x^{2023}}=\\,?'),
 34:A('\\int_0^1\\ln\\Gamma(x)\\,dx=\\frac12\\ln(2\\pi)'),35:A('\\int_0^{\\ln 4}\\!\\!\\int_0^{\\sqrt{(\\ln 4)^2-y^2}}e^{\\sqrt{x^2+y^2}}\\,dx\\,dy'),
 36:ADDT('Έστω \\(f\\) συνεχής συνάρτηση στο \\([0,1]\\) τέτοια ώστε \\(\\displaystyle\\int_x^1 f(t)\\,dt\\ge\\frac{1-x^2}{2}\\) για κάθε \\(x\\in[0,1]\\). Να αποδειχθεί ότι','\\int_0^1 f^2(t)\\,dt\\ge\\frac13'),
 37:A('\\int_0^1\\frac{x\\tanh^{-1}x}{3+x^2}\\,dx=\\frac{\\pi^2}{72}'),38:A('\\int_{\\sqrt1}^{\\sqrt4}\\int_{\\sqrt4}^{\\sqrt9}\\int_{\\sqrt1}^{\\sqrt4}x^3\\,dx\\,dx\\,dx'),
 40:A('\\int_{\\sqrt[3]{\\log 3}}^{\\sqrt[3]{\\log 4}}\\frac{x^2\\sin x^3}{\\sin x^3+\\sin(\\log 12-x^3)}\\,dx'),42:A('\\int_0^{\\infty}\\frac{e^{-x^2}\\sin(x^2)}{x^2}\\,dx'),
 43:A('\\int\\frac{(4x^4-6x-9)\\,e^{2x+\\frac{3}{x}}}{x^4}\\,dx'),44:A('\\int_0^{\\infty}\\frac{x^{\\pi/5-1}}{1+x^{2\\pi}}\\,dx=\\varphi'),
 45:A('\\int_0^1\\frac{\\ln^4x}{1+x^2}\\,dx=\\frac{5\\pi^5}{64}'),46:A('I=\\int_0^1\\frac{\\ln\\left(\\ln\\frac1x\\right)}{x+1}\\,dx'),
 47:A('\\int_0^4\\!\\int_0^{\\sqrt z}\\!\\int_0^{\\sqrt y}x^3y\\,dx\\,dy\\,dz'),48:A('\\int_0^1\\frac{2^{\\ln x}}{x+x\\,2^{\\ln x}}\\,dx'),
 49:A('\\int_0^{\\infty}\\frac{\\{x\\}^{[x]}}{[x]+1}\\,dx,\\qquad \\{x\\}=\\text{κλασματικό μέρος},\\ [x]=\\text{ακέραιο μέρος}')}
FIMG={}
TY={18:[('υπολογιατεί','υπολογιστεί')],38:[('υπολογιατεί','υπολογιστεί')],46:[('υπολογιαστεί','υπολογιστεί')],43:[('ολοκληρωμα:','ολοκλήρωμα:')]}
GL=[('Nα ','Να '),('να υπολογιστεί','Να υπολογιστεί'),('Kάντε','Κάντε'),('Toυ ','Του '),('Tου ','Του '),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),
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
TITLE={0: '∫ Το ολοκλήρωμα ∫ x/e^(x²) dx', 1: '∫ Το ολοκλήρωμα ∫₀¹ cos(ln(x/(2 − x))) dx', 2: '🎬 Μαραθώνιος Ολοκληρωτικού Λογισμού: ζωντανή μετάδοση 10 ωρών (βίντεο)', 3: '∫ Ένα γενικευμένο ολοκλήρωμα με τον όρο (1 + x)/(eˣ − 1)', 4: '📄 Theorem of the Day: Η ολοκλήρωση κατά παράγοντες (PDF)', 5: '🏅 Ρουμανία 2019 (Ολυμπιάδα νομού), πρόβλημα 4: ∫₀^∞ (1 + tᵃ)^(−b) dt = 1', 6: '🌊 Ολοκλήρωμα Fourier και τρισδιάστατο κύμα Gauss', 7: '∫ Το ολοκλήρωμα ∫ sec⁷x tan x dx', 8: '🎬 Το «Όνειρο του Δευτεροετούς» (Sophomore’s Dream) σε βίντεο', 9: '∫ Ένα ενδιαφέρον ολοκλήρωμα: ∫₀^(π/2) x/tan x dx = aᵇ π ln c', 10: '∫ Το ολοκλήρωμα ∫ dx/(x²√(1 − x²))', 11: '⚡ Οι εξισώσεις του Maxwell στον τοίχο της Πανεπιστημιακής Βιβλιοθήκης της Βαρσοβίας', 12: '∫ Το ολοκλήρωμα ∫₀⁹ ⁹√(x²√x⁵) dx', 13: '∫ Να αποδειχθεί ότι ∫₀^∞ dx/(1 + x^φ)^φ = 1', 14: '∫ Ποιο είναι μεγαλύτερο: ∫₀¹ xˣ dx ή ∬ (xy)^(xy) dx dy;', 15: '🎓 Cambridge Tripos 1884: ολοκληρώματα των δυνάμεων του sin x/x', 16: '🏆 Putnam: το ολοκλήρωμα ∫₀¹ x^(−x) dx', 17: '∫ Το ολοκλήρωμα ∫₀¹ x/√(4x² + 1) dx', 18: '∫ Ο πύργος της ολοκλήρωσης: ∫₁^(∫₁^(⋯) 2x dx) 2x dx', 19: '∫ Το ολοκλήρωμα ∫ dx/(x² + 2x + 10)', 20: '∫ Ένα ολοκλήρωμα με (1 + √3)ˣ και (2 + √3)ˣ', 22: '∫ Το ολοκλήρωμα ∫ από 1/2 έως √3/2 του dx/(x²√(1 − x²))', 23: '∫ Το ολοκλήρωμα ∫₀^(ln√3) dx/(eˣ + e⁻ˣ)', 24: '∫ Το ολοκλήρωμα ∫₀¹ √x³√x⁵√x⁷√x⁹√x¹¹ dx', 25: '∫ Το ολοκλήρωμα ∫₁² sec√x tan√x/√x dx', 26: '∫ Το ολοκλήρωμα ∫₀^(π/2) sin 25x/sin x dx', 27: '∫ Ένα ολοκλήρωμα με ρίζες και την αντικατάσταση u = x√x + 7', 28: '∫ Το ολοκλήρωμα ∫ (x + 4)/(x² + 4) dx', 29: '∫ Το ολοκλήρωμα ∫ arctan x/x² dx', 30: '∫ Το ολοκλήρωμα ∫ (x² − x + 1)/(x⁴ + x²) dx με μια ιδιαίτερη αντιμετώπιση', 31: '∫ Ένας πύργος ολοκληρωμάτων: ∫₁^(∫₁^(⋯) x dx) x dx', 32: '∫ Αν x + 1/x + 2∫ sin x dx = 0, πόσο είναι το x²⁰²³ + 1/x²⁰²³;', 34: '∫ Να αποδειχθεί ότι ∫₀¹ ln Γ(x) dx = ½ ln(2π)', 35: '∬ Ένα διπλό ολοκλήρωμα με e^√(x² + y²)', 36: '🏅 IMC 1995, Πρόβλημα 2: ∫₀¹ f² ≥ 1/3', 37: '∫ Να αποδειχθεί ότι ∫₀¹ x artanh x/(3 + x²) dx = π²/72', 38: '∫ Ένα τριπλό ολοκλήρωμα του x³ με ριζικά άκρα', 39: '📐 Η γεωμετρική ερμηνεία του ορισμένου ολοκληρώματος', 40: '∫ Ένα συμμετρικό ολοκλήρωμα με sin x³ και λογαρίθμους', 42: '∫ Ένα ολοκλήρωμα «του Feynman»: ∫₀^∞ e^(−x²) sin(x²)/x² dx', 43: '∫ Το ολοκλήρωμα ∫ (4x⁴ − 6x − 9)e^(2x + 3/x)/x⁴ dx', 44: '∫ Να αποδειχθεί ότι ∫₀^∞ x^(π/5 − 1)/(1 + x^(2π)) dx = φ', 45: '∫ Να αποδειχθεί ότι ∫₀¹ ln⁴x/(1 + x²) dx = 5π⁵/64', 46: '∫ Το ολοκλήρωμα ∫₀¹ ln(ln(1/x))/(x + 1) dx', 47: '∭ Ένα τριπλό ολοκλήρωμα: ∫₀⁴∫₀^√z∫₀^√y x³y dx dy dz', 48: '∫ Το ολοκλήρωμα ∫₀¹ 2^(ln x)/(x + x·2^(ln x)) dx', 49: '∫ Ένα ολοκλήρωμα με κλασματικό και ακέραιο μέρος: ∫₀^∞ {x}^[x]/([x] + 1) dx'}
D={0: 'Υπολογισμός του αόριστου ολοκληρώματος ∫ x/e^(x²) dx = ∫ x e^(−x²) dx με την αντικατάσταση u = −x². Λυμένο βήμα βήμα.', 1: 'Να υπολογιστεί το ορισμένο ολοκλήρωμα ∫₀¹ cos(ln(x/(2 − x))) dx με κατάλληλη αντικατάσταση.', 2: 'Βίντεο δέκα ωρών με λυμένα ολοκληρώματα: ένας μαραθώνιος ασκήσεων Ολοκληρωτικού Λογισμού για όσους θέλουν πολλή εξάσκηση.', 3: 'Να υπολογιστεί το γενικευμένο ολοκλήρωμα από 0 έως ∞ της εικόνας, που περιέχει πολυωνυμικούς όρους και τον όρο (1 + x)/(eˣ − 1).', 4: 'Η ολοκλήρωση κατά παράγοντες ∫u dv = uv − ∫v du με γεωμετρική ερμηνεία, όπως την παρουσιάζει το Theorem of the Day σε αρχείο PDF.', 5: 'Έστω a > 1. Να βρεθεί η τιμή του b για την οποία ∫₀^∞ (1 + tᵃ)^(−b) dt = 1. Πρόβλημα 4 της Ρουμανικής Ολυμπιάδας νομού 2019.', 6: 'Το ολοκλήρωμα Fourier σε ένα κινούμενο γράφημα τρισδιάστατου κύματος Gauss, με παραπομπές σε πανεπιστημιακές σημειώσεις.', 7: 'Υπολογισμός του αόριστου ολοκληρώματος ∫ sec⁷x tan x dx με την αντικατάσταση u = sec x. Λυμένο βήμα βήμα.', 8: 'Βίντεο για το Sophomore’s Dream: γιατί ∫₀¹ x^(−x) dx = Σ 1/nⁿ, μια από τις πιο απρόσμενες ταυτότητες της Ανάλυσης.', 9: 'Το ∫₀^(π/2) x/tan x dx γράφεται στη μορφή aᵇπ ln c με ακέραιους a, b, c. Να βρεθεί το a + b + c.', 10: 'Υπολογισμός του αόριστου ολοκληρώματος ∫ dx/(x²√(1 − x²)) με την τριγωνομετρική αντικατάσταση x = sin θ.', 11: 'Οι τέσσερις εξισώσεις του Maxwell χαραγμένες στην πρόσοψη της Βιβλιοθήκης του Πανεπιστημίου της Βαρσοβίας, σε ολοκληρωτική μορφή.', 12: 'Υπολογισμός του ∫₀⁹ ⁹√(x²√x⁵) dx: η ρίζα απλοποιείται σε x^(1/2) και το ολοκλήρωμα γίνεται στοιχειώδες.', 13: 'Όπου φ ο χρυσός αριθμός, να αποδειχθεί ότι ∫₀^∞ dx/(1 + x^φ)^φ = 1. Η ιδιότητα φ² = φ + 1 είναι το κλειδί.', 14: 'Σύγκριση του ∫₀¹ xˣ dx με το διπλό ολοκλήρωμα της (xy)^(xy) στο [0,1]². Ποιο από τα δύο είναι μεγαλύτερο;', 15: 'Ερώτηση του Tripos 1884: τα ολοκληρώματα των (sin x/x)ⁿ για n = 1, 2, 3, 4 από 0 έως ∞ συνδέονται με απλούς συντελεστές (4/3 και 3/2).', 16: 'Να υπολογιστεί το ∫₀¹ x^(−x) dx ως άθροισμα σειράς. Το «Όνειρο του Δευτεροετούς» σε πρόβλημα του διαγωνισμού Putnam.', 17: 'Υπολογισμός του ∫₀¹ x/√(4x² + 1) dx με την αντικατάσταση u = 4x² + 1. Λυμένο βήμα βήμα.', 18: 'Ένας «πύργος» ολοκληρωμάτων όπου το άνω άκρο του ∫₁ 2x dx είναι το ίδιο ολοκλήρωμα, επ’ άπειρον. Σε ποια τιμή καταλήγει;', 19: 'Υπολογισμός του ∫ dx/(x² + 2x + 10) με συμπλήρωση τετραγώνου και την αντικατάσταση u = x + 1.', 20: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ (1 + √3)ˣ/((1 + √3)ˣ + (2 + √3)ˣ) dx.', 22: 'Υπολογισμός του ορισμένου ολοκληρώματος από 1/2 έως √3/2 της 1/(x²√(1 − x²)) με την αντικατάσταση x = sin θ.', 23: 'Υπολογισμός του ∫₀^(ln√3) dx/(eˣ + 1/eˣ) πολλαπλασιάζοντας με eˣ και με την αντικατάσταση u = eˣ.', 24: 'Υπολογισμός του ∫₀¹ √x³ √x⁵ √x⁷ √x⁹ √x¹¹ dx: το γινόμενο γίνεται x^(35/2) και το αποτέλεσμα είναι 2/37.', 25: 'Υπολογισμός του ∫₁² sec√x tan√x/√x dx με την αντικατάσταση u = √x. Το αποτέλεσμα είναι 2(sec√2 − sec 1).', 26: 'Να υπολογιστεί το ∫₀^(π/2) sin 25x/sin x dx, γράφοντας το πηλίκο ως άθροισμα συνημιτόνων.', 27: 'Υπολογισμός ενός αόριστου ολοκληρώματος με εμφωλευμένες ρίζες, με την αντικατάσταση u = x√x + 7. Λυμένο βήμα βήμα.', 28: 'Υπολογισμός του ∫ (x + 4)/(x² + 4) dx με διάσπαση σε δύο κλάσματα: (1/2)ln(x² + 4) + 2 arctan(x/2) + C.', 29: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ arctan x/x² dx με ολοκλήρωση κατά παράγοντες και μερικά κλάσματα.', 30: 'Μια ιδιαίτερη αντιμετώπιση του ∫ (x² − x + 1)/(x⁴ + x²) dx, διαιρώντας αριθμητή και παρονομαστή με x⁴.', 31: 'Ένας «πύργος» ολοκληρωμάτων όπου το άνω άκρο του ∫₁ x dx είναι το ίδιο ολοκλήρωμα, επ’ άπειρον. Σε τι συγκλίνει;', 32: 'Αν x + 1/x + 2∫ από π/2 έως π/7 του sin x dx = 0, να βρεθεί το x²⁰²³ + 1/x²⁰²³. Ολοκλήρωμα, μιγαδικοί και τριγωνομετρία.', 34: 'Το ολοκλήρωμα του Raabe: να αποδειχθεί ότι ∫₀¹ ln Γ(x) dx = ½ ln(2π), με τον τύπο ανάκλασης της συνάρτησης Γάμμα.', 35: 'Να υπολογιστεί ένα διπλό ολοκλήρωμα της e^√(x² + y²) σε τεταρτοκύκλιο ακτίνας ln 4, με πολικές συντεταγμένες.', 36: 'Αν f συνεχής στο [0,1] με ∫ₓ¹ f(t) dt ≥ (1 − x²)/2 για κάθε x, να αποδειχθεί ότι ∫₀¹ f² ≥ 1/3. Πρόβλημα του διαγωνισμού IMC 1995.', 37: 'Να αποδειχθεί ότι ∫₀¹ x tanh⁻¹x/(3 + x²) dx = π²/72. Ένα ολοκλήρωμα με την αντίστροφη υπερβολική εφαπτομένη.', 38: 'Να υπολογιστεί το επαναλαμβανόμενο ολοκλήρωμα της x³ με άκρα √1, √4 και √9. Μια άσκηση προσοχής στη σειρά ολοκλήρωσης.', 39: 'Το ορισμένο ολοκλήρωμα ως εμβαδόν κάτω από καμπύλη, με τα παραδείγματα της σταθερής συνάρτησης και της y = x.', 40: 'Να υπολογιστεί ένα ολοκλήρωμα της x² sin x³/(sin x³ + sin(log 12 − x³)) από ∛log 3 έως ∛log 4, με τη συμμετρία των άκρων.', 42: 'Να υπολογιστεί το γενικευμένο ολοκλήρωμα ∫₀^∞ e^(−x²) sin(x²)/x² dx, με το τέχνασμα του Feynman (παραγώγιση ως προς παράμετρο).', 43: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ (4x⁴ − 6x − 9)e^(2x + 3/x)/x⁴ dx, αναζητώντας παράγουσα της μορφής P(x)e^(2x + 3/x).', 44: 'Να αποδειχθεί ότι ∫₀^∞ x^(π/5 − 1)/(1 + x^(2π)) dx = φ, ο χρυσός αριθμός. Ένα ολοκλήρωμα που συνδέει το π και το φ.', 45: 'Να αποδειχθεί ότι ∫₀¹ ln⁴x/(1 + x²) dx = 5π⁵/64, με ανάπτυξη σε σειρά και τη συνάρτηση βήτα του Dirichlet.', 46: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ ln(ln(1/x))/(x + 1) dx, με την αντικατάσταση x = e^(−t) και ανάπτυξη σε σειρά.', 47: 'Να υπολογιστεί το τριπλό ολοκλήρωμα ∫₀⁴∫₀^√z∫₀^√y x³y dx dy dz, ολοκληρώνοντας διαδοχικά ως προς x, y και z.', 48: 'Να υπολογιστεί το ∫₀¹ 2^(ln x)/(x + x·2^(ln x)) dx με την αντικατάσταση u = 2^(ln x).', 49: 'Να υπολογιστεί το ∫₀^∞ {x}^[x]/([x] + 1) dx, όπου {x} το κλασματικό και [x] το ακέραιο μέρος του x.'}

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
