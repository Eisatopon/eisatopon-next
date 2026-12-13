"""e3: Εξισώσεις 11/2023–7/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={12:'Οι 64 εικόνες τύπων (quicklatex) φορτώνονται από το blogs.sch.gr που δίνει 403 — το κείμενο χωρίς αυτές δεν στέκει',
 40:'Εμπορικό βιβλίο (Andreescu–Andrica–Cucurezeanu, «An Introduction to Diophantine Equations», Birkhäuser) σε PDF τρίτου ιστότοπου, που επιπλέον δίνει 404',
 49:'Εμπορικό βιβλίο (H. Wu, «Rational Numbers to Linear Equations», AMS) σε σύνδεσμο box.com που δίνει 404'}
DRAFT={}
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
def ADDT(txt,tex):
    def f(c):
        d='\n<div style="text-align: justify;">'+txt+'</div>\n<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\['+tex+'\\]</div>\n'
        i=c.rfind('</article>')
        return c[:i].rstrip()+d+c[i:] if i>=0 else c.rstrip()+d
    return f
ST={}
FULL={}
NSP=lambda c:re.sub(r'(<[a-z][^<>]*?) +(/?)>',r'\1\2>',c)
DSTRIP=lambda c:NSP(re.sub(r' ?data-(end|start|section-id)="[^"]*"','',c))
def _g(m):
    s=m.group(1).replace('χ','x').replace('ψ','y')
    if not re.search('[α-ωΑ-Ωά-ώ]',s): return '$'+s+'$'
    s=re.sub(r'(?<![\\A-Za-z])(cos|sin|tan|cot|ln|log)(?![A-Za-z])',r'\\\1',s)
    s=re.sub(r'(?<![\\A-Za-z{])R(?![A-Za-z])',r'\\mathbb{R}',s)
    s=re.sub(r'(?<!\{)(ημ|συν|εφ|σφ)',r'\\mathrm{\1}\\,',s)
    return '\\('+s+'\\)'
DD2=lambda c:re.sub(r'\$([^$]*)\$',_g,re.sub(r'\$\$(.+?)\$\$',r'\\[\1\\]',c,flags=re.S))
def FIX(L):
    def f(c):
        for o,n in L:
            o=NSP(o);n=NSP(n);assert o in c,o[:70]; c=c.replace(o,n)
        return c
    return f
FIMG={}
exec(open('/tmp/claude-0/s/031302909318/scratchpad/_khtml.py').read())
def INS(tex,txt=None):
    def f(c):
        i=c.find('<img');assert i>=0
        j=c.find('</div>',i);assert j>=0;j+=6
        d=('\n<div style="text-align: justify;">'+txt+'</div>' if txt else '')+'\n<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\['+tex+'\\]</div>\n'
        return c[:j]+d+c[j:]
    return f
TY={42:[('\\big(ν+ \\dfrac{1}{ν} \\big)^ν','\\big(1+ \\dfrac{1}{ν} \\big)^ν')],41:[('<a href="http://www.tanea.gr/kosmos/article/?aid=4640491">tanea.gr</a>','tanea.gr')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
A='Να λυθεί η εξίσωση'
PRE={0:ADDT(A,'\\frac{8^x-15625}{4^x+25\\cdot 2^x+625}=2023'),
 2:ADD('n^{n^{n+1}}=3,\\qquad n\\in\\mathbb{R}'),
 3:ADD('n!+n=n^n'),
 4:ADD('x^{x^7}=196'),
 6:ADD('x^x+x^{-x}=2'),
 9:INS('x^x=x'),
 11:ADDT('Να λυθεί η εξίσωση, όπου το αριστερό μέλος έχει 2024 προσθετέους','x!+x!!+x!!!+\\cdots+x\\underbrace{!!\\cdots!}_{2024}=2024x'),
 16:ADDT('Να βρεθεί ο θετικός αριθμός \\(x\\) για τον οποίο','x+x^x=6'),
 17:ADD('(n+1)^3+(n+2)^3+(n+3)^3=(n+4)^3'),
 22:ADDT(A,'\\tan\\frac{3\\pi}{x}+4\\sin\\frac{2\\pi}{x}=\\sqrt{x}'),
 23:ADDT(A+' (Berkeley Math Tournament 2023)','(4x+8)^4-(8x-4)^4=(4+8x+4x)^4'),
 24:INS('2^{3^{4^x}}=256'),
 25:ADDT(A+', όπου \\(x\\ge 0\\),','\\pi^x=x^e+1'),
 26:INS('\\left[\\frac{x}{2}\\right]+\\left[\\frac{x}{3}\\right]=17,\\qquad x\\in\\mathbb{Z}'),
 27:ADDT(A,'\\sqrt[3]{\\frac{2\\sqrt{x}}{9}}=\\sqrt[6]{2\\sqrt{\\frac{64}{81}}}'),
 28:INS('\\sqrt{\\tfrac12+\\tfrac12\\sqrt{\\tfrac12+\\tfrac12\\sqrt{\\tfrac12+\\tfrac12\\sqrt{\\tfrac12+\\tfrac12\\cos x}}}}=\\cos\\frac{\\pi}{32}',A),
 29:INS('(\\sin x)^{\\ln x}=(\\cos x)^{\\ln x}'),
 31:ADD('\\frac{8}{\\{x\\}}=\\frac{9}{x}+\\frac{10}{[x]}'),
 32:ADDT(A,'81^{\\sin^2 x}+81^{\\cos^2 x}=30'),
 34:ADDT('Αν ισχύει η παρακάτω ισότητα, να βρεθεί το \\(a\\).','3^{(a^2-10a+25)!}=729^4'),
 35:ADDT(A,'7^{x!-x^3}=\\frac{1}{7^{x(x!+1)}}'),
 37:ADDT('Αν ισχύει η παρακάτω ισότητα, να βρεθεί το \\(x\\).','\\frac{(6!)!}{(3!)!}=x!'),
 38:ADDT('Αν ισχύει η παρακάτω ισότητα, να βρεθεί το \\(x\\).','\\frac{1}{98!}+\\frac{1}{99!}=\\frac{x}{100!}'),
 39:ADD('x^{y^x}=y^{x^y}'),
 44:INS('x^{x^{x^{\\cdots}}}=2'),
 45:ADDT(A,'\\frac{\\log_2 x}{x^4-10x^2+26}=\\frac{5-x^2}{\\log_2^2 x+1}'),
 48:ADDT(A,'2010-\\sqrt[3]{6+\\sqrt[3]{6+\\sqrt[3]{2016-x}}}=x')}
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
TITLE={0: '🧮 Άλγεβρα: (8ˣ − 15625)/(4ˣ + 25·2ˣ + 625) = 2023', 1: '🧮 Άλγεβρα: x = 3, 3 και 3', 2: '🧮 Άλγεβρα: n^(n^(n+1)) = 3, πόσο είναι το n;', 3: '🔢 Θεωρία Αριθμών: n! + n = nⁿ στους ακεραίους', 4: '🧮 Άλγεβρα: η υπερεκθετική εξίσωση x^(x⁷) = 196', 5: '🧮 Ο τύπος του Euler: e^(iπ) + 1 = 0', 6: '🧮 Άλγεβρα: xˣ + x⁻ˣ = 2', 7: 'Ψηφιακό Σχολείο ‖ Γ΄ Γυμνασίου: Η εξίσωση αx + βy = γ', 8: 'Η εξίσωση Euler–Lagrange (Euler-Lagrange equation)', 9: '🧮 Άλγεβρα: xˣ=x', 10: '🧮 Άλγεβρα: x + x/2 + ⋯ + x/1024 = 1 + 2 + ⋯ + 1024', 11: '🧮 Άλγεβρα: x! + x!! + ⋯ με 2024 προσθετέους = 2024x', 13: '🧮 Άλγεβρα: 3333⁴ˣ + 3333²ˣ = 11112222', 14: '17 εξισώσεις που άλλαξαν τον κόσμο (17 Equations that Changed the World)', 15: '🧮 Άλγεβρα: μια πολύπλοκη άρρητη εξίσωση', 16: '🧮 Άλγεβρα: x + xˣ = 6, βρείτε το x', 17: '🔢 Θεωρία Αριθμών: (n+1)³ + (n+2)³ + (n+3)³ = (n+4)³', 18: '🔢 Θεωρία Αριθμών: ακέραιες λύσεις της x³ + 1 = y²', 19: 'Η «εξίσωση του Θεού»: η ταυτότητα του Euler (βίντεο)', 20: '🔢 Θεωρία Αριθμών: η εξίσωση του Pell (σημειώσεις PDF)', 21: 'Μελέτη και επίλυση της εξίσωσης x^(1/x) = a (βίντεο)', 22: '🧮 Τριγωνομετρία: tan(3π/x) + 4sin(2π/x) = √x', 23: '🧮 Άλγεβρα: εκθετική από το Berkeley Math Tournament 2023', 24: '🧮 Άλγεβρα: η υπερεκθετική 2^(3^(4ˣ)) = 256', 25: '🧮 Άλγεβρα: πολύ δύσκολη εκθετική, πˣ = xᵉ + 1', 26: '🧮 Ακέραιο μέρος: [x/2] + [x/3] = 17', 27: '🧮 Άλγεβρα: μια εξίσωση με ρίζες, ∛(2√x/9) = ⁶√(2√(64/81))', 28: '🧮 Τριγωνομετρία: αρρητοτριγωνομετρική εξίσωση με συν(π/32)', 29: '🧮 Άλγεβρα: (sinx)^(lnx) = (cosx)^(lnx)', 30: 'Η εξίσωση της αγάπης: η καρδιά 17x² − 16|x|y + 17y² = 225', 31: '🧮 Άλγεβρα: 8/{x} = 9/x + 10/[x], με ακέραιο και κλασματικό μέρος', 32: '🧮 Τριγωνομετρία: 81^(sin²x) + 81^(cos²x) = 30', 33: 'Οι πιο διάσημες εξισώσεις όλων των εποχών', 34: '🧮 Άλγεβρα: παραγοντική εξίσωση 3^((a² − 10a + 25)!) = 729⁴', 35: '🧮 Άλγεβρα: εκθετικοπαραγοντική εξίσωση 7^(x! − x³) = 1/7^(x(x! + 1))', 36: 'Διαφορικές εξισώσεις: γραμμικές εξισώσεις (βίντεο)', 37: '🧮 Άλγεβρα: παραγοντική εξίσωση (6!)!/(3!)! = x!', 38: '🧮 Άλγεβρα: παραγοντική εξίσωση 1/98! + 1/99! = x/100!', 39: '🧮 Άλγεβρα: η υπερεκθετική x^(yˣ) = y^(xʸ)', 41: 'Ανάμεσα σε νότες και… εξισώσεις', 42: 'Φανταστικά εκθετικά και η πιο όμορφη εξίσωση στον κόσμο', 43: 'Οι εξισώσεις του Maxwell στον τοίχο του Πανεπιστημίου της Βαρσοβίας', 44: '🧮 Άλγεβρα: ο άπειρος πύργος x^x^x^… = 2', 45: '🧮 Άλγεβρα: λογαριθμική εξίσωση με log₂x', 46: 'Η εξίσωση της τροχιάς (Orbit Equation)', 47: 'Η εξίσωση της καρδιάς', 48: '🧮 Άλγεβρα: άρρητη εξίσωση με εμφωλευμένες κυβικές ρίζες'}
D={0: 'Να λυθεί η εξίσωση (8ˣ − 15625)/(4ˣ + 25·2ˣ + 625) = 2023. Μια εκθετική εξίσωση που απλοποιείται με παραγοντοποίηση.', 1: 'Δασκάλα: «Λύστε την εξίσωση x + x + x = 9». Μαθητής: «x = 3, 3 και 3». Ένα μαθηματικό ανέκδοτο για τις εξισώσεις.', 2: 'Να βρεθεί ο πραγματικός αριθμός n για τον οποίο ισχύει η υπερεκθετική εξίσωση n^(n^(n+1)) = 3.', 3: 'Να λυθεί στο σύνολο των ακεραίων αριθμών η εξίσωση n! + n = nⁿ. Έχει πολλές λύσεις;', 4: 'Να λυθεί η υπερεκθετική εξίσωση x^(x⁷) = 196, όπου ο άγνωστος εμφανίζεται και στη βάση και στον εκθέτη.', 5: 'Η πιο όμορφη εξίσωση των μαθηματικών, e^(iπ) + 1 = 0, συνδυάζει τις πέντε σημαντικότερες σταθερές 0, 1, i, π και e.', 6: 'Να λυθεί η εξίσωση xˣ + x⁻ˣ = 2, όπου ο άγνωστος εμφανίζεται ως βάση και ως εκθέτης.', 7: 'Μάθημα του Ψηφιακού Σχολείου για τη Γ΄ Γυμνασίου: η γραμμική εξίσωση αx + βy = γ, με βίντεο και σχετικά μαθήματα.', 8: 'Η εξίσωση Euler–Lagrange της αναλυτικής μηχανικής: πώς προκύπτουν οι εξισώσεις κίνησης από τη Λαγκρανζιανή L ενός συστήματος.', 9: 'Να λυθεί η εξίσωση xˣ = x. Μια απλή εκθετική εξίσωση με ενδιαφέρουσες περιπτώσεις για τη βάση.', 10: 'Να λυθεί η εξίσωση x + x/2 + x/4 + ⋯ + x/1024 = 1 + 2 + 4 + ⋯ + 1024, με δύο γεωμετρικές προόδους.', 11: 'Να λυθεί η εξίσωση x! + x!! + ⋯ = 2024x, όπου το αριστερό μέλος έχει 2024 προσθετέους με όλο και περισσότερα θαυμαστικά.', 13: 'Να λυθεί η εξίσωση 3333⁴ˣ + 3333²ˣ = 11112222. Μια εκθετική εξίσωση που ανάγεται σε δευτεροβάθμια.', 14: 'Δεκαεπτά εξισώσεις που άλλαξαν τον κόσμο, από το Πυθαγόρειο θεώρημα και τους λογαρίθμους έως τη θεωρία χάους.', 15: 'Να λυθεί η άρρητη εξίσωση 7/(√(x² − 10x + 26) + √(x² − 10x + 29) + √(x² − 10x + 41)) = x⁴ − 9x³ + 16x² + 15x + 26.', 16: 'Να βρεθεί ο θετικός αριθμός x για τον οποίο ισχύει x + xˣ = 6.', 17: 'Να βρεθούν όλοι οι φυσικοί αριθμοί n με (n + 1)³ + (n + 2)³ + (n + 3)³ = (n + 4)³. Με οπτική απόδειξη ότι 3³ + 4³ + 5³ = 6³.', 18: 'Να λυθεί στους ακεραίους η εξίσωση x³ + 1 = y². Βρείτε τουλάχιστον τρεις διαφορετικές λύσεις.', 19: 'Η ταυτότητα του Euler e^(iπ) + 1 = 0, που αποκαλείται και «εξίσωση του Θεού», σε ένα βίντεο.', 20: 'Η εξίσωση του Pell x² − 2y² = 1 και η θεωρία της, σε σημειώσεις PDF του Πανεπιστημίου του Auckland.', 21: 'Ο Νίκος Ιωσηφίδης μελετά και λύνει την εξίσωση x^(1/x) = a σε ένα βίντεο της σειράς «Maths for everyone».', 22: 'Να λυθεί η εξίσωση tan(3π/x) + 4sin(2π/x) = √x. Μια εξίσωση που συνδυάζει τριγωνομετρία και ρίζα.', 23: 'Να λυθεί η εξίσωση (4x + 8)⁴ − (8x − 4)⁴ = (4 + 8x + 4x)⁴, από το Berkeley Math Tournament 2023.', 24: 'Να λυθεί η υπερεκθετική εξίσωση 2^(3^(4ˣ)) = 256. Με τη λύση: x = log₄(log₃8).', 25: 'Να λυθεί η εξίσωση πˣ = xᵉ + 1 για μη αρνητικό x. Μια δύσκολη εκθετική εξίσωση με τις σταθερές π και e.', 26: 'Να λυθεί στους ακεραίους η εξίσωση [x/2] + [x/3] = 17 με το ακέραιο μέρος. Κάντε κλικ στην εικόνα για τη λύση.', 27: 'Να λυθεί η εξίσωση ∛(2√x/9) = ⁶√(2√(64/81)). Μια άσκηση με ρίζες διαφορετικής τάξης.', 28: 'Να λυθεί η αρρητοτριγωνομετρική εξίσωση με τέσσερα εμφωλευμένα ριζικά και συν x που ισούται με συν(π/32). Από τον «Ευκλείδη Β΄», με λύση.', 29: 'Να λυθεί η εξίσωση (sin x)^(ln x) = (cos x)^(ln x). Ίδιος εκθέτης, διαφορετικές βάσεις.', 30: 'Η καμπύλη 17x² − 16|x|y + 17y² = 225 σχηματίζει μια καρδιά: η «εξίσωση της αγάπης» και το γράφημά της.', 31: 'Να λυθεί η εξίσωση 8/{x} = 9/x + 10/[x], όπου [x] το ακέραιο και {x} το κλασματικό μέρος του x.', 32: 'Να λυθεί η τριγωνομετρική εξίσωση 81^(sin²x) + 81^(cos²x) = 30, μια ολυμπιαδική πρόκληση.', 33: 'Οι πιο διάσημες εξισώσεις όλων των εποχών: E = mc², Πυθαγόρειο θεώρημα, ταυτότητα του Euler, Heisenberg, Schrödinger, Maxwell και άλλες.', 34: 'Αν 3^((a² − 10a + 25)!) = 729⁴, να βρεθεί το a. Μια εξίσωση με παραγοντικό στον εκθέτη.', 35: 'Να λυθεί η εξίσωση 7^(x! − x³) = 1/7^(x(x! + 1)), που συνδυάζει δυνάμεις και παραγοντικά.', 36: 'Βίντεο για τις γραμμικές διαφορικές εξισώσεις: πώς λύνονται και τι σημαίνουν.', 37: 'Αν (6!)!/(3!)! = x!, να βρεθεί το x. Μια σύντομη άσκηση με παραγοντικά.', 38: 'Αν 1/98! + 1/99! = x/100!, να βρεθεί το x. Μια σύντομη άσκηση με παραγοντικά.', 39: 'Να λυθεί η υπερεκθετική εξίσωση x^(yˣ) = y^(xʸ), με δύο αγνώστους σε βάσεις και εκθέτες.', 41: 'Τι σχέση έχει η μουσική με τα μαθηματικά; Βοηθά πράγματι η μουσική στην εκμάθηση των μαθηματικών; Ένα άρθρο για νότες και εξισώσεις.', 42: 'Πώς υπολογίζεται το αⁱ ή ακόμη και το iⁱ; Φανταστικά εκθετικά, ο τύπος του Euler και η πιο όμορφη εξίσωση στον κόσμο.', 43: 'Οι εξισώσεις του Maxwell χαραγμένες στον εξωτερικό τοίχο κτιρίου του Πανεπιστημίου της Βαρσοβίας στην Πολωνία.', 44: 'Να λυθεί η εξίσωση x^x^x^… = 2, με άπειρο πύργο δυνάμεων. Ποια τιμή του x δίνει πύργο ίσο με 2;', 45: 'Να λυθεί η λογαριθμική εξίσωση log₂x/(x⁴ − 10x² + 26) = (5 − x²)/(log₂²x + 1).', 46: 'Η εξίσωση της τροχιάς r = (ℓ²/m²μ)·1/(1 + e·cos θ) για την κίνηση δύο σωμάτων, και τι σημαίνει κάθε όρος.', 47: 'Εξισώσεις που σχεδιάζουν καρδιές: η επιφάνεια (2x² + y² + z² − 1)³ − x²z³/10 − y²z³ = 0 και μια καρδιά σε WolframAlpha.', 48: 'Να λυθεί η άρρητη εξίσωση 2010 − ∛(6 + ∛(6 + ∛(2016 − x))) = x, με τρεις εμφωλευμένες κυβικές ρίζες.'}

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
