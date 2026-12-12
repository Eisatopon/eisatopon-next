"""o9: Ολοκληρώματα 1–2/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={29:'DUP νεότερο (2024-01-29) του #31 (2024-01-26): ∫ (1 − √x)⁹⁹ dx',
 44:'DUP νεότερο (2024-01-15) του #47 (2024-01-11): ∫ (x^(e−1) + e^(x−1))/(xᵉ + eˣ) dx',
 35:'DUP νεότερο (2024-01-22) του #46 (2024-01-12): ∫ (x² + 2x)/(x + 1)⁵ dx',
 41:'DUP νεότερο (2024-01-17) του 5958651675836645124 (2023-11-04 «∫ Ολοκλήρωμα: 22/7 > π», ίδια απόδειξη Putnam)'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'1377179920098126726':'o8#38 (2024-03-06) νεότερο του o9#31: ∫ (1 − √x)⁹⁹ dx',
 '1355986066453967720':'o6#28 (2024-06-26) νεότερο του o9#3: ∫ sec√x tan√x/√x dx',
 '1089995111004019426':'o3#6 «Ο λογάριθμος της χρυσής τομής» (2025-06-20) νεότερο του o9#7 (2024-02-16, ίδια εικόνα· η σωστή απόδειξη μεταφέρθηκε στο o9#7)',
 '2266905231153968032':'o6#5 (2024-07-21) νεότερο του o9#8: ∫ dx/(1 + cos⁴x)',
 '7923252381829923043':'o7#24 (2024-05-12) νεότερο του o9#22: ∫₀²⁰²⁴ x²⁰²⁴ log₂₀₂₄ x dx',
 '8075129058537325797':'o7#33 (2024-04-30) νεότερο του o9#23: ∫ e²ˣ/(1 − eˣ)²⁰²⁴ dx',
 '8274289306536098679':'o7#26 (2024-05-10) νεότερο του o9#26: ∫₀¹ log(1 + x² + ⋯ + x⁹)/x dx',
 '7718262366436534559':'o7#25 (2024-05-11) νεότερο του o9#27: ∫₀¹ (1 − ²⁰²⁴√x)²⁰²⁴ dx',
 '6005268218894700844':'o8#44 (2024-02-29) νεότερο του o9#19: ανισότητα Japan Σ∫ x⁴⁰¹¹(1 − x²⁰⁰⁶)^((n−1)/2005) < 2006/2005',
 '8058189365868109497':'o7#5 (2024-05-27) νεότερο του o9#30 (2024-01-26): ίδια απόδειξη του ολοκληρώματος Gauss με πολικές'}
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
P6=('<h3>Απόδειξη</h3>\n<p>Η συνάρτηση \\(\\ln\\big(x+\\sqrt{x^2+1}\\big)\\) είναι παράγουσα της \\(\\dfrac{1}{\\sqrt{x^2+1}}\\), αφού</p>\n'
 '\\[\\Big(\\ln\\big(x+\\sqrt{x^2+1}\\big)\\Big)\'=\\frac{1+\\frac{x}{\\sqrt{x^2+1}}}{x+\\sqrt{x^2+1}}=\\frac{1}{\\sqrt{x^2+1}}.\\]\n'
 '<p>Επομένως</p>\n\\[\\int_0^{1/2}\\frac{dx}{\\sqrt{x^2+1}}=\\Big[\\ln\\big(x+\\sqrt{x^2+1}\\big)\\Big]_0^{1/2}=\\ln\\Big(\\frac12+\\sqrt{\\frac54}\\Big)-\\ln 1=\\ln\\frac{1+\\sqrt5}{2}=\\ln\\varphi.\\]\n'
 '<p>Άρα \\(\\ln\\varphi=\\displaystyle\\int_0^{1/2}\\frac{dx}{\\sqrt{x^2+1}}\\approx 0{,}4812\\). (Προσοχή: χωρίς τη ρίζα, \\(\\int_0^{1/2}\\frac{dx}{x^2+1}=\\arctan\\frac12\\approx0{,}4636\\), που <b>δεν</b> ισούται με \\(\\ln\\varphi\\).)</p>')
ST={}
FULL={}
A=ADD
def P7(c):
    i=c.rfind('</article>');d='\n<div style="text-align: justify;">'+P6+'</div>\n'
    return c[:i].rstrip()+d+c[i:] if i>=0 else c.rstrip()+d
PRE={0:A('\\int_0^1\\!\\!\\int_0^1\\left\\lfloor\\ln(x^2+y^2)\\right\\rfloor dy\\,dx,\\qquad \\int_0^1\\!\\!\\int_0^1\\!\\!\\int_0^1\\left\\lfloor\\ln(x^2+y^2+z^2)\\right\\rfloor dz\\,dy\\,dx'),
 1:A('\\int_0^a\\frac{\\ln(1+ax)}{1+x^2}\\,dx'),2:A('\\int\\frac{x^2+\\sec x}{x^2\\sec x}\\,dx'),3:A('\\int\\frac{\\sec\\sqrt x\\,\\tan\\sqrt x}{\\sqrt x}\\,dx'),
 4:A('\\min\\ \\frac{\\int_0^1[f\'(x)]^2dx}{\\int_0^1[f(x)]^2dx}'),7:P7,8:A('\\int_0^{\\pi/2}\\frac{dx}{1+\\cos^4x}=\\frac{\\sqrt{1+\\sqrt2}}{4}\\,\\pi'),
 10:A('\\lim_{x\\to0}\\frac{48}{x^4}\\int_0^x\\frac{t^3\\,dt}{t^6+1}'),14:A('I=\\int\\frac{dx}{\\sqrt2+\\sin x-\\cos x}'),
 15:A('\\int_0^{?}\\frac{|x-1|+|x-3|+|x-5|+|x-7|}{|x-1|+2|x-3|+2|x-5|+2|x-7|+|x-9|}\\,dx') if False else None,
 17:A('\\int_{-1}^{1}\\frac1x\\sqrt{\\frac{1+x}{1-x}}\\,\\ln\\left(\\frac{2x^2+2x+1}{2x^2-2x+1}\\right)dx'),18:A('\\int_{-4}^{4}f(x)\\,dx=7,\\ f\\ \\text{άρτια και συνεχής}\\ \\Longrightarrow\\ \\int_0^2 x f(x^2)\\,dx=\\,?'),
 22:A('\\int_0^{2024}x^{2024}\\log_{2024}x\\,dx'),23:A('\\int\\frac{e^{2x}}{(1-e^x)^{2024}}\\,dx'),31:A('\\int(1-\\sqrt x)^{99}\\,dx'),
 34:A('\\int\\frac{x-\\sin 2x}{x^2+\\cos 2x}\\,dx'),38:A('\\int\\frac{\\tan^2x}{\\sec^2x-\\tan^2x-\\sin^2x}\\,dx'),
 39:A('f(x)+\\int_0^x f(t)\\sqrt{1-\\ln^2\\big(f(t)\\big)}\\,dt=e\\quad\\Longrightarrow\\quad\\left(6\\ln f\\left(\\frac{\\pi}{6}\\right)\\right)^2=\\,?'),
 42:A('f(x)=-f\'\'(x)-(4x-2)f\'(x),\\qquad f(0)=a,\\ f(1)=b'),43:A('\\int_{-\\pi}^{\\pi}\\big|\\pi-|x|\\big|\\,dx'),45:A('\\int_0^{1}\\frac{x^4}{(1+x^4)^4}\\ln\\left(\\ln\\frac1x\\right)dx'),
 46:A('\\int\\frac{x^2+2x}{(x+1)^5}\\,dx'),47:A('\\int\\frac{x^{e-1}+e^{x-1}}{x^e+e^x}\\,dx'),48:A('\\int\\frac{\\ln\\ln x\\cdot\\ln x}{x}\\,dx'),49:A('\\int\\sqrt{x+x^2\\sqrt x}\\,dx')}
PRE={k:v for k,v in PRE.items() if v}
FIMG={}
TY={6:[('ÐPOR','\\angle POR'),('ÐQOR','\\angle QOR'),('A = sector POQ + DPOR - DQOS','A = sector POQ + △POR − △QOS'),('B = sector POQ + DQOT - DPOU','B = sector POQ + △QOT − △POU'),('$A + B = a + b = s$','$A + B = b - a = s$')],
 21:[('$\\dfrac{\\int_{- \\infty}^{+ \\infty}χ^{102}e^{1-χ^4}}{\\int_{- \\infty}^{+ \\infty}χ^{98}e^{1-χ^4}}dχ$','$\\dfrac{\\int_{-\\infty}^{+\\infty}x^{102}e^{1-x^4}\\,dx}{\\int_{-\\infty}^{+\\infty}x^{98}e^{1-x^4}\\,dx}$')],
 13:[('href="www.mathematica.gr "','href="https://www.mathematica.gr/"')]}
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
TITLE={0: '∬ Διπλό και τριπλό ολοκλήρωμα με το ακέραιο μέρος του ln(x² + y²)', 1: '∫ Το ολοκλήρωμα ∫₀ᵃ ln(1 + ax)/(1 + x²) dx', 2: '∫ Το ολοκλήρωμα ∫ (x² + sec x)/(x² sec x) dx', 3: '∫ Το ολοκλήρωμα ∫ sec√x tan√x/√x dx', 4: '∫ Ελάχιστη τιμή του λόγου ∫(f′)²/∫f² με f(0) = f(1) = 0', 5: '📄 Τεχνικές ολοκλήρωσης (PDF)', 6: '◔ Μια έκπληξη με εμβαδά και μήκος τόξου στον μοναδιαίο κύκλο', 7: '✨ Ο λογάριθμος της χρυσής τομής ως ολοκλήρωμα: ln φ = ∫₀^½ dx/√(x² + 1)', 8: '∫ Να αποδειχθεί ότι ∫₀^(π/2) dx/(1 + cos⁴x) = π√(1 + √2)/4', 9: '📐 Ένας απλός τρόπος να δείξουμε τον τύπο του εμβαδού σε παραμετρική μορφή', 10: '∫ Όριο με ολοκλήρωμα: lim (48/x⁴)∫₀ˣ t³/(t⁶ + 1) dt', 11: '∫ Ολοκλήρωμα με sin^(3/2) και cos^(3/2): ερώτηση πολλαπλής επιλογής', 12: '∫ Ένα τριγωνομετρικό ολοκλήρωμα με δυνάμεις του sin θ', 13: '📘 Περιοδικό «Εικοσιδωδεκάεδρον»: Ανισότητες με ολοκληρώματα', 14: '∫ Το ολοκλήρωμα ∫ dx/(√2 + sin x − cos x)', 15: '∫ Ένα ολοκλήρωμα με αθροίσματα απόλυτων τιμών', 16: '∫ Ο τύπος τετραγωνισμού του Cavalieri: ∫₀ᵃ xⁿ dx = aⁿ⁺¹/(n + 1)', 17: '∫ Ένα ολοκλήρωμα με √((1 + x)/(1 − x)) και λογάριθμο', 18: '∫ Αν ∫₋₄⁴ f = 7 με f άρτια, πόσο είναι το ∫₀² x f(x²) dx;', 19: '∫ Μια ανισότητα με άπειρη σειρά ολοκληρωμάτων (Japan)', 20: '📋 Μερικοί βασικοί τύποι ολοκλήρωσης', 21: '∫ Λόγος δύο ολοκληρωμάτων με x¹⁰² και x⁹⁸', 22: '∫ Το ολοκλήρωμα ∫₀²⁰²⁴ x²⁰²⁴ log₂₀₂₄x dx', 23: '∫ Το ολοκλήρωμα ∫ e²ˣ/(1 − eˣ)²⁰²⁴ dx', 24: '📋 54 αόριστα ολοκληρώματα για εξάσκηση', 25: '∫ Υπολογισμός των ∫ dx/(x³ + 1), ∫ dx/(x⁴ + 1) και ∫ √tan x dx', 26: '∫ Το ολοκλήρωμα ∫₀¹ log(1 + x² + x³ + ⋯ + x⁹)/x dx', 27: '∫ Το ολοκλήρωμα ∫₀¹ (1 − ²⁰²⁴√x)²⁰²⁴ dx', 28: '🍩 Ο όγκος του τόρου με τη μέθοδο των κυλινδρικών κελυφών', 30: '🔔 Το ολοκλήρωμα Gauss με πολικές συντεταγμένες', 31: '∫ Το ολοκλήρωμα ∫ (1 − √x)⁹⁹ dx', 32: '∫ Πρόβλημα με δύο ολοκληρώματα: να βρεθεί το a', 33: '∫ Ολοκλήρωμα συνάρτησης πολλαπλού τύπου: ∫₋₁³ f(2x) dx', 34: '∫ Το ολοκλήρωμα ∫ (x − sin 2x)/(x² + cos 2x) dx', 36: '∫ Ένα «τρομακτικό» ολοκλήρωμα με άθροισμα, παράγωγο και όριο', 37: '∫ Εμβαδόν χωρίου ανάμεσα σε κύκλους', 38: '∫ Το ολοκλήρωμα ∫ tan²x/(sec²x − tan²x − sin²x) dx', 39: '∫ Ολοκληρωτική εξίσωση: να βρεθεί το (6 ln f(π/6))²', 40: '∫ Ελάχιστη τιμή του ∫₀^π |sin x − ax| dx', 42: '∫ Ολοκλήρωμα με διαφορική εξίσωση: ∫₀¹ f(x)(x² − x) dx', 43: '∫ Το ολοκλήρωμα ∫₋π^π |π − |x|| dx', 45: '∫ Ένα ολοκλήρωμα με ln(ln(1/x))', 46: '∫ Το ολοκλήρωμα ∫ (x² + 2x)/(x + 1)⁵ dx', 47: '∫ Το ολοκλήρωμα ∫ (x^(e−1) + e^(x−1))/(xᵉ + eˣ) dx', 48: '∫ Το ολοκλήρωμα ∫ ln(ln x)·ln x/x dx', 49: '∫ Το ολοκλήρωμα ∫ √(x + x²√x) dx'}
D={0: 'Να υπολογιστεί το διπλό ολοκλήρωμα του ⌊ln(x² + y²)⌋ στο [0,1]², και στη συνέχεια το αντίστοιχο τριπλό με ⌊ln(x² + y² + z²)⌋.', 1: 'Να υπολογιστεί το ολοκλήρωμα ∫₀ᵃ ln(1 + ax)/(1 + x²) dx, γενίκευση του Putnam 2005 A5, με την αντικατάσταση x = tan θ.', 2: 'Υπολογισμός του ∫ (x² + sec x)/(x² sec x) dx, διασπώντας το κλάσμα σε 1/sec x + 1/x². Λυμένο βήμα βήμα.', 3: 'Υπολογισμός του ∫ sec√x tan√x/√x dx με την αντικατάσταση u = √x. Το αποτέλεσμα είναι 2 sec√x + C.', 4: 'Για f δύο φορές παραγωγίσιμη στο [0,1] με f(0) = f(1) = 0, όχι ταυτοτικά μηδέν, να βρεθεί η ελάχιστη τιμή του ∫₀¹(f′)²/∫₀¹ f².', 5: 'Το κεφάλαιο «Techniques of Integration» από το ελεύθερο βιβλίο Calculus του Whitman College, σε αρχείο PDF.', 6: 'Στο πρώτο τεταρτημόριο του μοναδιαίου κύκλου, τα εμβαδά κάτω και αριστερά από ένα τόξο s έχουν άθροισμα ίσο με το μήκος του τόξου.', 7: 'Απόδειξη ότι ln φ = ∫₀^½ dx/√(x² + 1), όπου φ η χρυσή τομή, με την παράγουσα ln(x + √(x² + 1)).', 8: 'Να αποδειχθεί ότι ∫₀^(π/2) dx/(1 + cos⁴x) = π√(1 + √2)/4, με την αντικατάσταση t = tan x.', 9: 'Ο τύπος S = ½∫(x dy/dt − y dx/dt) dt για το εμβαδόν που περικλείει μια παραμετρική καμπύλη, με μια απλή γεωμετρική εξήγηση.', 10: 'Να υπολογιστεί το όριο lim(x → 0) (48/x⁴) ∫₀ˣ t³/(t⁶ + 1) dt, με τον κανόνα de l’Hospital και το θεμελιώδες θεώρημα.', 11: 'Ένα αόριστο ολοκλήρωμα με (sin^(3/2)x + cos^(3/2)x)/√(sin³x cos³x sin(x − θ)) που γράφεται σε μορφή με A και B. Πόσο είναι το AB;', 12: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ενός σύνθετου κλάσματος με sin θ, sin 2θ, δυνάμεις του sin θ και ρίζα στον παρονομαστή.', 13: 'Άρθρο για ανισότητες με ολοκληρώματα από το περιοδικό «Εικοσιδωδεκάεδρον» του mathematica.gr, τεύχος 21, σε αρχείο PDF.', 14: 'Υπολογισμός του ∫ dx/(√2 + sin x − cos x): το sin x − cos x γράφεται ως √2 sin(x − π/4) και ο παρονομαστής γίνεται 2√2 cos².', 15: 'Να υπολογιστεί το ορισμένο ολοκλήρωμα ενός κλάσματος με αθροίσματα απόλυτων τιμών |x − 1|, |x − 3|, |x − 5|, |x − 7| και |x − 9|.', 16: 'Ο τύπος του Cavalieri ∫₀ᵃ xⁿ dx = aⁿ⁺¹/(n + 1) για n ≥ 0 και η αόριστη μορφή του ∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C, n ≠ −1.', 17: 'Να υπολογιστεί το ολοκλήρωμα ∫₋₁¹ (1/x)√((1 + x)/(1 − x)) ln((2x² + 2x + 1)/(2x² − 2x + 1)) dx.', 18: 'Αν η f είναι άρτια και συνεχής με ∫₋₄⁴ f(x) dx = 7, να υπολογιστεί το ∫₀² x f(x²) dx. Το αποτέλεσμα είναι 7/4.', 19: 'Να αποδειχθεί ότι Σ (n ≥ 0) ∫₀¹ x⁴⁰¹¹(1 − x²⁰⁰⁶)^((n − 1)/2005) dx < 2006/2005. Από το «Today’s Calculation of Integral».', 20: 'Βασικοί τύποι αόριστων ολοκληρωμάτων για γραμμικά ορίσματα ax + b: δυνάμεις, 1/(ax + b), εκθετικές και τριγωνομετρικές συναρτήσεις.', 21: 'Να υπολογιστεί το λόγο ∫ x¹⁰²e^(1 − x⁴) dx/∫ x⁹⁸e^(1 − x⁴) dx σε όλη την ευθεία, με ολοκλήρωση κατά παράγοντες. Το αποτέλεσμα είναι 99/4.', 22: 'Να υπολογιστεί το ολοκλήρωμα ∫₀²⁰²⁴ x²⁰²⁴ log₂₀₂₄ x dx με ολοκλήρωση κατά παράγοντες.', 23: 'Να υπολογιστεί το αόριστο ολοκλήρωμα ∫ e²ˣ/(1 − eˣ)²⁰²⁴ dx με την αντικατάσταση u = 1 − eˣ.', 24: 'Συλλογή 54 ολοκληρωμάτων για εξάσκηση, κυρίως με αντίστροφες τριγωνομετρικές και λογαριθμικές συναρτήσεις.', 25: 'Αναλυτικός υπολογισμός των ολοκληρωμάτων ∫ dx/(x³ + 1), ∫ dx/(x⁴ + 1) και ∫ √tan x dx με μερικά κλάσματα, σε αρχείο PDF.', 26: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ log(1 + x² + x³ + x⁴ + x⁵ + x⁶ + x⁷ + x⁹)/x dx, παραγοντοποιώντας το πολυώνυμο.', 27: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ (1 − x^(1/2024))²⁰²⁴ dx, που ανάγεται σε συνάρτηση βήτα.', 28: 'Πώς υπολογίζεται ο όγκος του τόρου ως στερεού εκ περιστροφής με τη μέθοδο των κυλινδρικών κελυφών. Το αποτέλεσμα είναι 2π²Ra².', 30: 'Απόδειξη ότι ∫₋∞^∞ e^(−x²) dx = √π: το διπλό ολοκλήρωμα της e^(−(x² + y²)) σε πολικές συντεταγμένες ισούται με π.', 31: 'Υπολογισμός του ∫ (1 − √x)⁹⁹ dx με την αντικατάσταση u = 1 − √x, x = (u − 1)². Λυμένο βήμα βήμα.', 32: 'Αν ∫ από a έως 2b του 2x dx = 3 και ∫₀⁴ (2b + a) dx = 8, να υπολογιστεί ο αριθμός a. Ένα σύστημα με ολοκληρώματα.', 33: 'Αν f(x) = x² για x < 2 και f(x) = x για x ≥ 2, να υπολογιστεί το ∫₋₁³ f(2x) dx με την αντικατάσταση u = 2x.', 34: 'Υπολογισμός του ∫ (x − sin 2x)/(x² + cos 2x) dx: ο αριθμητής είναι το μισό της παραγώγου του παρονομαστή.', 36: 'Να υπολογιστεί το ολοκλήρωμα μιας παράστασης με σειρά, παράγωγο και όριο, που απλοποιείται εντυπωσιακά όταν καταλάβουμε τι σημαίνει.', 37: 'Να υπολογιστεί το εμβαδόν S ενός χωρίου ανάμεσα σε δύο κύκλους με κέντρο την αρχή των αξόνων και ευθείες, όπως φαίνεται στο σχήμα.', 38: 'Υπολογισμός του ∫ tan²x/(sec²x − tan²x − sin²x) dx με τις ταυτότητες sec²x − tan²x = 1 και 1 − sin²x = cos²x.', 39: 'Αν f(x) + ∫₀ˣ f(t)√(1 − ln²f(t)) dt = e στο [0, π/2], να βρεθεί το (6 ln f(π/6))². Η απάντηση είναι 27.', 40: 'Για 0 < a < 1, να βρεθεί η τιμή του a για την οποία ελαχιστοποιείται το ολοκλήρωμα ∫₀^π |sin x − ax| dx.', 42: 'Αν f(x) = −f″(x) − (4x − 2)f′(x) με f(0) = a, f(1) = b, να υπολογιστεί το ∫₀¹ f(x)(x² − x) dx.', 43: 'Να υπολογιστεί το ολοκλήρωμα ∫₋π^π |π − |x|| dx. Η γραφική παράσταση είναι τρίγωνο και το αποτέλεσμα π².', 45: 'Να υπολογιστεί το ολοκλήρωμα των x⁴ ln(ln(1/x))/(1 + x⁴)⁴, ένα δύσκολο ολοκλήρωμα με διπλό λογάριθμο.', 46: 'Υπολογισμός του ∫ (x² + 2x)/(x + 1)⁵ dx, γράφοντας x² + 2x = (x + 1)² − 1. Λυμένο βήμα βήμα.', 47: 'Υπολογισμός του ∫ (x^(e−1) + e^(x−1))/(xᵉ + eˣ) dx: ο αριθμητής είναι η παράγωγος του παρονομαστή διά e.', 48: 'Υπολογισμός του ∫ ln(ln x)·ln x/x dx με την αντικατάσταση u = ln x και ολοκλήρωση κατά παράγοντες.', 49: 'Υπολογισμός του ∫ √(x + x²√x) dx, γράφοντάς το ως √x·√(1 + x√x) και με την αντικατάσταση u = 1 + x√x.'}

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
