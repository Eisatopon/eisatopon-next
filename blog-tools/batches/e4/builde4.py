"""e4: Εξισώσεις 2012–11/2023. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={4:'Κύριο περιεχόμενο: PDF στο awesomemath.org που δίνει 403 — δεν επαληθεύεται',
 38:'Κύριο περιεχόμενο: αρχείο στο operedidixe.gr, το οποίο δεν υπάρχει πια (το όνομα του ιστότοπου δεν επιλύεται) — δεν επαληθεύεται',
 47:'Νεότερο διπλότυπο (2013-02-22) της a57#43 (2013-01-08): ίδια άσκηση Uzbekistan 2005, ½(x+y)(y+z)(x+z)+(x+y+z)³=1−xyz'}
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
TY={0:[('$$\\dfrac{2}{3}χημχ = 1$$','$$\\dfrac{2}{3}x\\,\\mathrm{ημ}\\,x = 1$$'),('στο διάστημα $- π$ και $π$ είναι:','στο διάστημα $[-\\pi,\\pi]$ είναι:')],15:[('εξίσωοη','εξίσωση')],7:[('$ημ (ημχ +συνχ)= συνχ (συνχ- ημχ)$','$ημ (ημχ +συνχ)= συν (συνχ- ημχ)$')],
 34:[('<a href="https://www.encyclopediaofmath.org/">Πηγή</a>','Πηγή: Encyclopedia of Mathematics, «Cardano formula»')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    f=(lambda c,f=f:re.sub(r'(\\mathrm\{(?:ημ|συν|εφ|σφ)\})\\,(\^)',r'\1\2',f(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
def INSB(tex,txt):
    def f(c):
        i=c.find('<img');j=c.rfind('<div',0,i);assert j>=0
        d='<div style="text-align: justify;">'+txt+'</div>\n<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\['+tex+'\\]</div>\n'
        return c[:j]+d+c[j:]
    return f
PRE={11:ADD('x^{x^{x^5}}=5'),
 18:ADD('x^{y^x}=y^{x^y}'),
 21:ADD('\\frac{x-\\sqrt{x+1}}{x+\\sqrt{x+1}}=\\frac{11}{5}'),
 23:ADD('\\frac{\\sqrt{100!\\sqrt{100!\\sqrt{100!\\sqrt{100!}}}}}{\\sqrt{99!\\sqrt{99!\\sqrt{99!\\sqrt{99!}}}}}=\\sqrt[16]{10^x}'),
 25:INSB('\\frac{4(x-1821)^2+3(y-1453)}{6(x-1821)}=\\frac{3y-4362}{y-1453}','Να λυθεί η εξίσωση, όπου \\(x>1821\\) και \\(y>1453\\):'),
 29:ADD('x^{x^x}=\\left(\\frac{1}{2}\\right)^{\\sqrt{2}}')}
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
TITLE={0: '🧮 Τριγωνομετρία: πόσες ρίζες έχει η (2/3)x·ημx = 1 στο [−π, π];', 1: 'Διαφορικές εξισώσεις: εξισώσεις χωριζόμενων μεταβλητών (βίντεο)', 2: '17 εξισώσεις που άλλαξαν τον κόσμο: ο πίνακας', 3: 'Η κυματική εξίσωση (Wave Equation)', 5: '🔢 Θεωρία Αριθμών: 2ˣ + 3ʸ = z² στους μη αρνητικούς ακεραίους', 6: '🧮 Τριγωνομετρικοεκθετική εξίσωση: 2συν²(x³ + x) = 2ˣ + 2⁻ˣ', 7: '🧮 Τριγωνομετρία: η μεγαλύτερη τιμή του ημx είναι π/k, πόσο είναι το k;', 8: '🔢 Θεωρία Αριθμών: έχει λύση η a² + b⁷ + c¹³ + d¹⁴ = e¹⁵;', 9: 'Το πρόβλημα του Brahmagupta: x² − 92y² = 1', 10: 'Η εξίσωση του Schrödinger (TDSE)', 11: '🧮 Άλγεβρα: πολυδύναμη εξίσωση x^(x^(x⁵)) = 5', 12: '🧮 Λογαριθμική εξίσωση με δύο ακέραιες λύσεις', 13: 'Εξισώσεις που άλλαξαν τον κόσμο: η κανονική κατανομή του Gauss', 14: 'Διαφορικές εξισώσεις: η εξίσωση Bernoulli (βίντεο)', 15: '🧮 Άλγεβρα: η «επίφοβη» εξίσωση 10 − 9(9 − 8(8 − ⋯(2 − x)⋯)) = x', 16: '🧮 Άλγεβρα: άθροισμα ριζών της (3ˣ − 27)² + (3ˣ − 625)² = (3ˣ + 5ˣ − 652)²', 17: 'Η εξίσωση Euler–Bernoulli για την κάμψη δοκών', 18: '🔢 Θεωρία Αριθμών: ακέραιες λύσεις της x^(yˣ) = y^(xʸ)', 19: '🧮 Δεκαεπτά εκθετικές και λογαριθμικές εξισώσεις', 20: '🧮 Άλγεβρα: η παράμετρος a στην x³ − 4x² − 11x + a = 0', 21: '🧮 Άλγεβρα: η άρρητη (x − √(x + 1))/(x + √(x + 1)) = 11/5', 22: '🧮 Άλγεβρα: πλήθος λύσεων της x²⁰²³ + x²²³ + ⋯ + x = 2023', 23: '🧮 Άλγεβρα: πολυπαραγοντική εξίσωση με 100! και 99!', 24: '🔢 Θεωρία Αριθμών: 16x²y²(x² + 1)(y² − 1) + 4(x⁴ + y⁴ + x² − y²) = 2023² − 1', 25: '🧮 Ιστορική εξίσωση με τις χρονιές 1821 και 1453', 26: '🧮 Άλγεβρα: √(x − 1801) + √(y − 1860) = 2 − 1/√(x − 1801)', 27: '🧮 Άλγεβρα: μια γραμμική εξίσωση με 2022 κλάσματα (KöMaL)', 28: 'Μαθηματικά Β΄ Γυμνασίου: διαγώνισμα στις εξισώσεις (2021)', 29: '🧮 Άλγεβρα: η υψηλή εξίσωση x^(x^x) = (1/2)^√2', 30: '🧮 Άλγεβρα: τιμές του n ώστε η x² + nx + 3 − 2n = 0 να έχει μία ρίζα', 31: '🧮 Λογαριθμική εξίσωση: log(1 − 2ˣ + 5ˣ − 20ˣ + 50ˣ) = 2x', 32: 'Μαθηματικά Β΄ Γυμνασίου: διαγώνισμα στις εξισώσεις (2018)', 33: 'Πέντε δύσκολες άρρητες εξισώσεις με λύσεις', 34: 'Ο τύπος του Cardano για την κυβική εξίσωση', 36: '🧮 Άλγεβρα: 2 + 1/(x + 1/(y + 1/5)) = 478/221', 37: '🧮 Τριγωνομετρία: cos(cos(cos(cos x))) = sin(sin(sin(sin x)))', 39: '🧮 Πόσες λύσεις έχει η sin x = log₁₀x;', 40: '🧮 Άλγεβρα: τετράγωνα και κύβοι, (x² + 100)² = (x³ − 100)³', 41: '🧮 Λογαριθμική εξίσωση: (x − 2)^(log₃2) + (x + 1)^(log₃2) = x', 42: '🎲 Πιθανότητες: πότε η x² − √a·x + b = 0 έχει πραγματικές ρίζες;', 43: '🧮 Άλγεβρα: 5x² − 5px + 66p − 1 = 0 με δύο θετικές ακέραιες ρίζες', 44: '🧮 Άλγεβρα: γινόμενο και άθροισμα ριζών δύο εξισώσεων', 45: '🧮 1ο Λύκειο Πετρούπολης: σημειώσεις Μαθηματικών (PDF)', 46: '🧮 Τριγωνομετρία: εφ²2x + 2εφ2x·εφ3x = 1 (Talent Search)', 48: '🧮 Άλγεβρα: πόσες λύσεις έχει η x = (√2)ˣ;', 35: 'Εξισώσεις που ανάγονται σε πολυωνυμικές (για δυνατούς λύτες)', 49: '🧮 Άλγεβρα: εξίσωση 12ου βαθμού (Μόσχα 1991)'}
D={0: 'Πόσες ρίζες έχει η εξίσωση (2/3)x·ημx = 1 στο διάστημα [−π, π]; Πολλαπλής επιλογής: 1, 2, 3 ή 4.', 1: 'Βίντεο για τις διαφορικές εξισώσεις χωριζόμενων μεταβλητών: πώς χωρίζουμε τις μεταβλητές και ολοκληρώνουμε.', 2: 'Ένας πίνακας με τις 17 εξισώσεις που άλλαξαν τον κόσμο, από το Πυθαγόρειο θεώρημα έως την εξίσωση Black–Scholes.', 3: 'Η κυματική εξίσωση ∂²u/∂t² = c²∇²u και οι κυματομορφές του διαπασών, του πιάνου, του βιολιού και του καταρράκτη.', 5: 'Βρείτε όλες τις μη αρνητικές ακέραιες λύσεις x, y, z της εξίσωσης 2ˣ + 3ʸ = z².', 6: 'Δείξτε ότι υπάρχει ακριβώς μία τιμή του x που ικανοποιεί την εξίσωση 2συν²(x³ + x) = 2ˣ + 2⁻ˣ.', 7: 'Αν ημ(ημx + συνx) = συν(συνx − ημx) και η μεγαλύτερη τιμή του ημx είναι π/k, ποια είναι η τιμή του k; Πολλαπλής επιλογής.', 8: 'Έχει η εξίσωση a² + b⁷ + c¹³ + d¹⁴ = e¹⁵ λύση στο σύνολο των θετικών ακεραίων;', 9: 'Το πρόβλημα που έθεσε ο Brahmagupta το 628 μ.Χ.: να λυθεί σε ακέραιους η εξίσωση του Pell x² − 92y² = 1.', 10: 'Η χρονοεξαρτημένη εξίσωση του Schrödinger iħ ∂|ψ(t)⟩/∂t = Ĥ|ψ(t)⟩ της κβαντομηχανικής.', 11: 'Να λυθεί η πολυδύναμη εξίσωση x^(x^(x⁵)) = 5, όπου ο άγνωστος εμφανίζεται σε τρία επίπεδα δυνάμεων.', 12: 'Να λυθεί η λογαριθμική εξίσωση 2log_(18(x−1)²(x−7))(x² − 4x + 3) + log_(x² − 4x + 3)(18(x−1)²(x−7)) = 3 και να βρεθούν δύο ακέραιες λύσεις.', 13: 'Η κανονική κατανομή του Gauss (1809): ο τύπος της και γιατί τα σφάλματα των μετρήσεων ακολουθούν συχνά αυτήν την κατανομή.', 14: 'Βίντεο για τη διαφορική εξίσωση Bernoulli και τη μέθοδο επίλυσής της με αλλαγή μεταβλητής.', 15: 'Να λυθεί η εξίσωση 10 − 9(9 − 8(8 − 7(7 − ⋯ − 2(2 − x)⋯))) = x. Από το περιοδικό Quantum.', 16: 'Να βρεθεί το άθροισμα των ριζών της εξίσωσης (3ˣ − 27)² + (3ˣ − 625)² = (3ˣ + 5ˣ − 652)².', 17: 'Η εξίσωση Euler–Bernoulli d²/dx²(EI·d²w/dx²) = q για την κάμψη δοκού: βέλος κάμψης, μέτρο ελαστικότητας και ροπή αδράνειας.', 18: 'Να βρεθούν οι ακέραιες λύσεις της υπερεκθετικής εξίσωσης x^(yˣ) = y^(xʸ).', 19: 'Δεκαεπτά εκθετικές και λογαριθμικές εξισώσεις για εξάσκηση, όπως 15 = 12 + 5e^(10w − 7) και ln x + ln(x − 2) = 3.', 20: 'Η x³ − 4x² − 11x + a = 0 έχει ρίζες x₁, x₂, x₃ με x₁ = x₂ + x₃. Να βρεθεί το a. Πολλαπλής επιλογής.', 21: 'Να βρεθεί η τιμή του x για την οποία ισχύει (x − √(x + 1))/(x + √(x + 1)) = 11/5.', 22: 'Να βρεθεί το πλήθος των πραγματικών λύσεων της εξίσωσης x²⁰²³ + x²²³ + x²⁰³ + x²³ + x³ + x = 2023.', 23: 'Να βρεθεί ο x από την εξίσωση με εμφωλευμένες ρίζες των 100! και 99!, που ισούται με την 16η ρίζα του 10ˣ.', 24: 'Να λυθεί στους ακεραίους η εξίσωση 16x²y²(x² + 1)(y² − 1) + 4(x⁴ + y⁴ + x² − y²) = 2023² − 1.', 25: 'Μια εξίσωση με τις ιστορικές χρονιές 1821 και 1453, με χειρόγραφη λύση που καταλήγει στα x = 1822,5 και y = 1456.', 26: 'Να λυθεί η εξίσωση √(x − 1801) + √(y − 1860) = 2 − 1/√(x − 1801). Από τα προβλήματα του KöMaL, 2022.', 27: 'Να λυθεί η εξίσωση x − 2021 − (x − 2020)/2 + (x − 2019)/3 − ⋯ + (x − 1)/2021 − x/2022 = 0. Από το περιοδικό KöMaL.', 28: 'Διαγώνισμα στις εξισώσεις για τη Β΄ Γυμνασίου, σε αρχείο PDF.', 29: 'Να λυθεί η εξίσωση x^(x^x) = (1/2)^√2, με τον άγνωστο σε τρία επίπεδα δυνάμεων.', 30: 'Να βρεθεί το άθροισμα όλων των τιμών του n για τις οποίες η x² + nx + 3 − 2n = 0 έχει ακριβώς μία ρίζα. Πολλαπλής επιλογής.', 31: 'Να λυθεί η λογαριθμική εξίσωση log(1 − 2ˣ + 5ˣ − 20ˣ + 50ˣ) = 2x.', 32: 'Διαγώνισμα στις εξισώσεις για τη Β΄ Γυμνασίου, σε αρχείο PDF.', 33: 'Πέντε δύσκολες άρρητες εξισώσεις, λυμένες βήμα προς βήμα με αντικαταστάσεις και περιορισμούς.', 34: 'Ο τύπος του Cardano για τις ρίζες της κυβικής x³ + px + q = 0, η διακρίνουσα και η «μη αναγώγιμη» περίπτωση.', 36: 'Να λυθεί η εξίσωση 2 + 1/(x + 1/(y + 1/5)) = 478/221, με συνεχές κλάσμα.', 37: 'Να λυθεί η εξίσωση cos(cos(cos(cos x))) = sin(sin(sin(sin x))).', 39: 'Πόσες λύσεις έχει η εξίσωση sin x = log₁₀x; Μια εξίσωση που συνδυάζει τριγωνομετρική και λογαριθμική συνάρτηση.', 40: 'Να βρεθούν οι πραγματικές λύσεις της εξίσωσης (x² + 100)² = (x³ − 100)³.', 41: 'Να λυθεί η εξίσωση (x − 2)^(log₃2) + (x + 1)^(log₃2) = x, όπου ο εκθέτης είναι ο λογάριθμος του 2 με βάση 3.', 42: 'Οι a, b επιλέγονται τυχαία από το (0, 1). Ποια είναι η πιθανότητα η x² − √a·x + b = 0 να έχει πραγματικές ρίζες;', 43: 'Η εξίσωση 5x² − 5px + (66p − 1) = 0, με ακέραιο p, έχει δύο θετικές ακέραιες ρίζες. Να βρεθεί το p.', 44: 'Το γινόμενο των ριζών της (x² + 90x + 2027)/3 = √(x² + 90x + 2055) και το άθροισμα των ριζών μιας ρητής εξίσωσης.', 45: 'Σημειώσεις Μαθηματικών του 1ου Λυκείου Πετρούπολης για την Α΄, Β΄ και Γ΄ Λυκείου: ανισώσεις, εξισώσεις, τύποι Vieta, ευθεία.', 46: 'Να λυθεί η τριγωνομετρική εξίσωση εφ²2x + 2εφ2x·εφ3x = 1. Από το International Mathematical Talent Search.', 48: 'Να λυθεί η εξίσωση x = (√2)ˣ, όπου ο άγνωστος είναι και βάση και εκθέτης. Πόσες λύσεις έχει;', 35: 'Εξισώσεις που ανάγονται σε πολυωνυμικές, με ασκήσεις για δυνατούς λύτες, σε αρχείο PDF.', 49: 'Να λυθεί η εξίσωση (1 + x + x²)(1 + x + ⋯ + x¹⁰) = (1 + x + ⋯ + x⁶)². Ολυμπιάδα Μόσχας 1991.'}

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
