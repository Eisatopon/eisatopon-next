"""f9: Συναρτήσεις 7/2012–8/2015. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={9:'Νεότερο διπλότυπο (2013-07-24) της f9#42 (2012-11-06): ίδια άσκηση f(x)=(x−1)/(x+1), f(2x) συναρτήσει της f(x)'}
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
WEI=('<div style="text-align: justify;">Η <a href="https://en.wikipedia.org/wiki/Weierstrass_function_(nowhere-differentiable_function)">συνάρτηση Weierstrass</a> παρουσιάστηκε από τον Weierstrass στην Πρωσική Ακαδημία Επιστημών στις 18 Ιουλίου 1872: είναι συνεχής σε όλο το \\(\\mathbb{R}\\) αλλά δεν είναι παραγωγίσιμη σε κανένα σημείο. Ορίζεται ως</div>\n'
 '<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\[f(x)=\\sum_{n=0}^{\\infty}\\beta^{n}\\cos(\\alpha^{n}\\pi x),\\]</div>\n'
 '<div style="text-align: justify;">όπου \\(0\\lt\\beta\\lt 1\\), \\(\\alpha\\) θετικός περιττός ακέραιος και \\(\\alpha\\beta>1+\\frac{3}{2}\\pi\\).</div>\n')
TY={
 4:[('το $(-\\frac{π}{2}, -\\frac{π}{2})$','το $(-\\frac{π}{2}, \\frac{π}{2})$'),('στο $π2$','στο $\\frac{π}{2}$'),('παράσταση της συντάσσουμε','παράσταση της $f$ συντάσσουμε')],
 31:[(re.compile(r'<span style="background-color: #38761d; color: #ffe599; text-align: justify;">Διασκεδαστικά Μαθηματ</span>.*?eisatopon\.blogspot\.com(?:(?!</div>).)*',re.S),'')],
 14:[('$ f(f(f(4)))=9 $ και $ f(f(f(4)))=9 $','$ f(f(0))=0 $ και $ f(f(f(4)))=9 $')],
 41:[(re.compile(r'<a href="http://en\.wikipedia\.org/wiki/Weierstrass_function">The Weierstrass Function - July 1871</a><br />\s*<div style="text-align: center;">\s*<img[^>]*recchi\.jpg[^>]*/><br />\s*<!--more--></div>'),WEI+'<!--more-->')],
 13:[('$ f:Q\\rightarrow Q$','$ f:\\mathbb{Q}\\rightarrow \\mathbb{Q}$'),('t\\in Q$','t\\in \\mathbb{Q}$')],
 18:[('R^+\\rightarrow R^+ $','\\mathbb{R}^+\\rightarrow \\mathbb{R}^+ $'),('z\\in R^+ $','z\\in \\mathbb{R}^+ $')],
 40:[('\\rightarrow{R}$','\\rightarrow\\mathbb{R}$'),('y\\in{R}$','y\\in\\mathbb{R}$')],
 47:[('\\rightarrow{R}$','\\rightarrow\\mathbb{R}$'),('x\\in{R}$','x\\in\\mathbb{R}$')],
 43:[(('x\\in{R}$','x\\in\\mathbb{R}$')),('f(3) +       + f(2012)$','f(3) + \\cdots + f(2012)$')],
 44:[('η τιμή F(101).<br />','η τιμή $F(101)$.<br />')],
 45:[('$f(x) + f(y) = 0$','$f(x) + f(y) \\neq 0$')],
}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(DD2(DSTRIP(c)))) if f else (lambda c:DD2(DSTRIP(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={4:UNW('photodentro.edu.gr'),5:UNW('artofproblemsolving.com/')}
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
TITLE={0: '📈 Ανάλυση: πόσες συναρτήσεις ικανοποιούν f(f(f(x))) = f(f(x));', 1: '📈 Ανάλυση: ευθεία με f(2015) = 2015 — πόσο είναι το f(0);', 2: 'Πώς αποδεικνύουμε ότι υπάρχει ή δεν υπάρχει συνάρτηση', 3: '📈 Ανάλυση: υπάρχει συνάρτηση από το ℝ με σύνολο τιμών το ℝ*;', 4: '📈 Ανάλυση: μελέτη της συνάρτησης f(x) = εφx', 5: '📈 Ανάλυση: η συναρτησιακή εξίσωση του Hosszú', 6: 'Ιστοσελίδα: Function Grapher and Calculator', 7: '📈 Ανάλυση: πλήθος συναρτήσεων με περιττό άθροισμα τιμών', 8: '📈 Ανάλυση: επτά συνθέσεις της f(x) = x/(x − 1)', 10: '🔢 Θεωρία Αριθμών: f(x + 1/x) = x⁶ + 1/x⁶, πόσο είναι το f(3);', 11: '🔢 Θεωρία Αριθμών: η αντίστροφη της f(x) = x³ + 3x + 1', 12: '📈 Ανάλυση: f(29 + x) = f(29 − x) με τρεις ρίζες', 13: '📈 Ανάλυση: συναρτησιακή ανισότητα στους ρητούς (Ουζμπεκιστάν 2013)', 14: '📈 Ανάλυση: αλλεπάλληλες συνθέσεις της f(x) = ax + b', 15: '📈 Ανάλυση: σύστημα συναρτησιακών σχέσεων, πόσο είναι το f(2013);', 16: '📈 Ανάλυση: f(x + f(y)) − f(x) = (x + f(y))⁴ − x⁴', 17: '📈 Ανάλυση: f(x + 24) ≤ f(x) + 24 και f(x + 77) ≥ f(x) + 77', 18: '📈 Ανάλυση: συναρτησιακή εξίσωση με ρίζες (Μογγολία 2008)', 19: '📈 Ανάλυση: μη αρνητική f με ab + bc + cd = 0 (Κορέα 2013)', 20: '📈 Ανάλυση: f(f(x)² + f(y)) = x·f(x) + y', 21: '📈 Ανάλυση: f(x·f(y)/2) + f(y·f(x)/2) = 4xy', 22: '📈 Ανάλυση: ρίψη εφοδίων από αεροσκάφος', 23: '📈 Ανάλυση: ένα μαγικό κόλπο με αριθμούς', 24: '📈 Ανάλυση: το κριτήριο της κατακόρυφης ευθείας', 25: '📈 Ανάλυση: γραφική παράσταση και γράφημα', 26: '📈 Ανάλυση: f(x/(x+1)) = f(x)/(x+1) και f(1/x) = f(x)/x³', 27: '📈 Ανάλυση: σχεδόν προσθετική συνάρτηση (Τουρκία 2000)', 28: '📈 Ανάλυση: f(x + y/x) = f(x) + f(y/x) + 2y στους θετικούς ρητούς', 29: '📈 Ανάλυση: η συνάρτηση Super Mario', 30: '📈 Ανάλυση: δύο συναρτησιακές εξισώσεις στους φυσικούς (Ρουμανία 2011)', 31: '📈 Ανάλυση: f(x) + 2f((x + 2001/2)/(x − 1)) = 4014 − x', 32: '📈 Ανάλυση: ο κόσμος των συναρτήσεων', 33: '📈 Ανάλυση: f(x³) + f(y³) με κύβους και τετράγωνα (Αλβανία 2012)', 34: '📈 Ανάλυση: δεν υπάρχει f με f(x + y) = f(x) + f(y) + 1/2012', 35: '📈 Ανάλυση: ελάχιστη τιμή αθροίσματος τεσσάρων ριζών', 36: '📈 Ανάλυση: f(y·f(x+y) + f(x)) = 4x + 2y·f(x+y) (EGMO 2012)', 37: '📈 Ανάλυση: πού εμφανίζεται πρώτη φορά ο όρος «συνάρτηση»', 38: '📈 Ανάλυση: επί συναρτήσεις με 2x·f(f(x)) = f(x)(x + f(f(x)))', 39: '📈 Ανάλυση: f(2f(x)) = x + 1998 στους φυσικούς', 40: '📈 Ανάλυση: f(f(x) + y) = f(x² − y) + 4f(x)y', 41: '📈 Ανάλυση: η συνάρτηση Weierstrass', 42: '📈 Ανάλυση: η f(2x) συναρτήσει της f(x)', 43: '📈 Ανάλυση: άθροισμα 2012 προσθετέων με f(x+1) = (1+f(x))/(1−f(x))', 44: '📈 Ανάλυση: συνεχής F με F(x)·F(F(x)) = 1, πόσο είναι το F(101);', 45: '📈 Ανάλυση: συναρτησιακή εξίσωση με κλάσματα (Berkeley 1999)', 46: '📈 Ανάλυση: μονοτονία και ακρότατα συνάρτησης', 47: '📈 Ανάλυση: συνεχείς f με f(x) = f(x² + 1/4)', 48: '📈 Ανάλυση: περιοδική συνάρτηση', 49: '📈 Ανάλυση: f(3) = g(3) για αντίστροφες συναρτήσεις στο (2, 4)'}
D={0: 'Πόσες συναρτήσεις f από το {1,2,3,4,5} στο {1,2,3,4,5} ικανοποιούν f(f(f(x))) = f(f(x)) για κάθε x; Από διαγωνισμό του Πανεπιστημίου Stanford.', 1: 'Η γραφική παράσταση της f είναι ευθεία με f(2012) ≤ f(2013), f(2014) ≥ f(2015) και f(2015) = 2015. Ποια σχέση για το f(0) ισχύει; Κυπριακή Ολυμπιάδα 2015.', 2: 'Εισήγηση στην 7η Διεθνή Μαθηματική Εβδομάδα (2015): πώς αποδεικνύουμε ότι υπάρχει ή δεν υπάρχει συνάρτηση με δοσμένες ιδιότητες, σε αρχείο PDF.', 3: 'Υπάρχει συνεχής ή 1–1 συνάρτηση με πεδίο ορισμού το ℝ και σύνολο τιμών το ℝ*; Δώστε παράδειγμα ή τεκμηριώστε γιατί δεν υπάρχει.', 4: 'Μονοτονία, ασύμπτωτες, πίνακας τιμών, γραφική παράσταση και συμμετρία της f(x) = εφx στο διάστημα (−π/2, π/2) με τον τριγωνομετρικό κύκλο.', 5: 'Βρείτε όλες τις συναρτήσεις f: ℝ → ℝ με f(x + y − xy) + f(xy) = f(x) + f(y) για κάθε πραγματικό x, y (εξίσωση του Hosszú).', 6: 'Online εργαλείο του Math is Fun για τη σχεδίαση γραφικών παραστάσεων συναρτήσεων και τον υπολογισμό τιμών τους.', 7: 'Πόσες συναρτήσεις f: {1, 2, …, ν} → {1995, 1996} έχουν περιττό άθροισμα f(1) + f(2) + … + f(ν); Ολυμπιάδα «Ο Αρχιμήδης» 1996–1997.', 8: 'Για f(x) = x/(x − 1) υπολογίστε την τιμή της επτά φορές σύνθεσης f(f(f(f(f(f(f(3 + √3))))))).', 10: 'Αν f(x + x⁻¹) = x⁶ + x⁻⁶ για κάθε x ≠ 0, να βρεθεί η τιμή f(3).', 11: 'Η αντίστροφη της f(x) = x³ + 3x + 1 γράφεται με κυβικές ρίζες που περιέχουν τα a, b, c. Να βρεθεί το άθροισμα a + 10b + 100c.', 12: 'Αν f(29 + x) = f(29 − x) για κάθε x και η f έχει ακριβώς τρεις πραγματικές ρίζες a, b, c, βρείτε το a + b + c. Singapore Math Olympiad 2002.', 13: 'Βρείτε όλες τις f: ℚ → ℚ με f(x+y) + f(y+z) + f(z+t) + f(t+x) + f(x+z) + f(y+t) ≥ 6f(x − 3y + 5z + 7t). Ολυμπιάδα Ουζμπεκιστάν 2013.', 14: 'Για ακέραιους a, b η f(x) = ax + b έχει f(f(0)) = 0 και f(f(f(4))) = 9. Να βρεθεί το f(f(f(f(10)))). Purple Comet 2012.', 15: 'Αν f(2x+1) + g(3−x) = x και f((3x+5)/(x+1)) + 2g((2x+1)/(x+1)) = x/(x+1) για κάθε x ≠ −1, βρείτε το f(2013). Τουρκία 2013.', 16: 'Βρείτε όλες τις συναρτήσεις f: ℝ → ℝ με f(x + f(y)) − f(x) = (x + f(y))⁴ − x⁴ για κάθε x, y. Czech-Polish-Slovak Match 2012.', 17: 'Αν f(x + 24) ≤ f(x) + 24 και f(x + 77) ≥ f(x) + 77 για κάθε x, αποδείξτε ότι f(x + 1) = f(x) + 1. Ιταλία TST 1995.', 18: 'Βρείτε όλες τις f: ℝ⁺ → ℝ⁺ με f(x+y−z) + f(2√(xz)) + f(2√(yz)) = f(x+y+z) όταν x + y ≥ z. Μογγολία TST 2008.', 19: 'Βρείτε όλες τις f ≥ 0 με f(a−b) + f(c−d) = f(a) + f(b+c) + f(d) όταν ab + bc + cd = 0. Ολυμπιάδα Κορέας 2013.', 20: 'Βρείτε όλες τις συναρτήσεις f: ℝ → ℝ με f(f(x)² + f(y)) = x·f(x) + y για κάθε x, y. Αυστρία 2001.', 21: 'Βρείτε όλες τις συναρτήσεις f: ℝ → ℝ με f(x·f(y)/2) + f(y·f(x)/2) = 4xy για κάθε πραγματικό x, y.', 22: 'Το φορτίο πέφτει με x = 35t, y = −4,9t² + 160. Βρείτε καρτεσιανή εξίσωση της τροχιάς και αν θα πέσει μέσα σε ξέφωτο μήκους 220 m.', 23: 'Διάλεξε αριθμό, πρόσθεσε 5, διπλασίασε, αφαίρεσε 6, διαίρεσε με 2, αφαίρεσε 2. Γιατί το κόλπο βρίσκει πάντα τον αρχικό αριθμό;', 24: 'Αν κάθε κατακόρυφη ευθεία τέμνει μια καμπύλη σε ένα το πολύ σημείο, η καμπύλη είναι γραφική παράσταση συνάρτησης. Εξηγήστε γιατί.', 25: 'Ποια είναι η διαφορά ανάμεσα στο γράφημα, σύνολο των ζευγών (x, f(x)), και στη γραφική παράσταση μιας συνάρτησης;', 26: 'Βρείτε όλες τις f: ℚ⁺ → ℚ⁺ με f(x/(x+1)) = f(x)/(x+1) και f(1/x) = f(x)/x³ για κάθε θετικό ρητό x. Τουρκία TST 2011.', 27: 'Αν |f(x+y) − f(x) − f(y)| ≤ 1, αποδείξτε ότι υπάρχει προσθετική g με |f(x) − g(x)| ≤ 1 για κάθε x. Τουρκία TST 2000.', 28: 'Βρείτε όλες τις f: ℚ⁺ → ℚ⁺ με f(x + y/x) = f(x) + f(y/x) + 2y για κάθε θετικό ρητό x, y. Τουρκία TST 1993.', 29: 'Μια συνάρτηση πολλαπλού τύπου h(x) στο [0, 9] που περιγράφει το άλμα του Mario: ευθύγραμμα τμήματα και τόξα παραβολών.', 30: 'Βρείτε όλες τις f με f(n) + f(n+1) + f(f(n)) = 3n + 1 και όλες τις f με 3f(f(f(n))) + 2f(f(n)) + f(n) = 6n. Ρουμανία 2011.', 31: 'Αν f(x) + 2f((x + 2001/2)/(x − 1)) = 4014 − x, να βρεθεί η τιμή f(2004). Costa Rica 2006.', 32: 'Ένα σκίτσο με λούνα παρκ από γραφικές παραστάσεις: −ln x, cos x, κύλινδρος, πολικός τροχός, υπερβολές, arccos x και η ευθεία x = 1.', 33: 'Βρείτε όλες τις f: ℝ → ℝ με f(x³) + f(y³) = (x + y)f(x²) + f(y²) − f(xy). Εθνική Ολυμπιάδα Αλβανίας 2012.', 34: 'Αποδείξτε ότι δεν υπάρχει f: ℝ⁺ → ℝ⁺ με f(x + y) = f(x) + f(y) + 1/2012 για κάθε θετικό x, y. Ινδονησία 2012.', 35: 'Βρείτε την ελάχιστη τιμή της f(x) = √(15 − 12cos x) + √(4 − 2√3 sin x) + √(7 − 4√3 sin x) + √(10 − 4√3 sin x − 6cos x). IMO Longlist 1990.', 36: 'Βρείτε όλες τις f: ℝ → ℝ με f(y·f(x+y) + f(x)) = 4x + 2y·f(x+y) για κάθε x, y. Ευρωπαϊκή Ολυμπιάδα Κοριτσιών 2012.', 37: 'Ο όρος «συνάρτηση» εμφανίζεται πρώτη φορά στα χειρόγραφα του Leibniz τον Αύγουστο του 1673 (Methodus tangentium inversa).', 38: 'Βρείτε όλες τις επί συναρτήσεις f: (0, +∞) → (0, +∞) με 2x·f(f(x)) = f(x)·(x + f(f(x))). Ολυμπιάδα Βραζιλίας 2012.', 39: 'Βρείτε όλες τις συναρτήσεις f: ℕ → ℕ με f(2f(x)) = x + 1998 για κάθε φυσικό x. Ολυμπιάδα Βραζιλίας 1998.', 40: 'Βρείτε όλες τις συναρτήσεις f: ℝ → ℝ με f(f(x) + y) = f(x² − y) + 4f(x)y για κάθε x, y. Czech-Slovak Match 1997.', 41: 'Η συνάρτηση Weierstrass (1872): συνεχής παντού αλλά πουθενά παραγωγίσιμη. Ο ορισμός της ως σειρά συνημιτόνων και γραφήματα.', 42: 'Αν f(x) = (x − 1)/(x + 1), να εκφράσετε τη συνάρτηση f(2x) συναρτήσει της f(x).', 43: 'Αν f(x + 1) = (1 + f(x))/(1 − f(x)) και f(1) = 2, να υπολογισθεί το άθροισμα f(1) + f(2) + … + f(2012).', 44: 'Η F είναι συνεχής στο ℝ με F(1000) = 999 και F(x)·F(F(x)) = 1 για κάθε x. Να βρεθεί η τιμή F(101).', 45: 'Βρείτε όλες τις f: ℝ → ℝ με f(x) + f(y) ≠ 0 και [f(x) − f(x−y)]/[f(x) + f(x+y)] + [f(x) − f(x+y)]/[f(x) + f(x−y)] = 0. Berkeley Math Circle 1999.', 46: 'Οι ορισμοί: γνησίως αύξουσα και γνησίως φθίνουσα συνάρτηση σε διάστημα, ολικό μέγιστο και ολικό ελάχιστο συνάρτησης.', 47: 'Βρείτε όλες τις συνεχείς συναρτήσεις f: ℝ → ℝ με f(x) = f(x² + 1/4) για κάθε x. Βουλγαρική Ολυμπιάδα 1997.', 48: 'Ο ορισμός της περιοδικής συνάρτησης και της περιόδου της, με τις περιόδους των συναρτήσεων ημίτονο, συνημίτονο και εφαπτομένη.', 49: 'Αν f, g: (2, 4) → (2, 4) με f(g(x)) = g(f(x)) = x και f(x)g(x) = x, αποδείξτε ότι f(3) = g(3). Baltic Way 1993.'}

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
