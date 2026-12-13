"""f3: Συναρτήσεις 2–7/2025. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={}
DRAFT={12:'Η μόνη συνεχής λύση των f(x+y)=f(x)+f(y), f(xy)=f(x)f(y)+f(−x)f(−y) (εκτός της f≡0) είναι f(x)=x/2 (c=2c²), που δίνει f(1999)=999,5 ≠ 1000 — η εκφώνηση δεν έχει λύση, πιθανό λάθος δεδομένο'}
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
DD2=lambda c:re.sub(r'\$([^$]*)\$',lambda m:('\\('+m.group(1)+'\\)') if re.search('[α-ωΑ-Ωά-ώ]',m.group(1)) else m.group(0),re.sub(r'\$\$(.+?)\$\$',r'\\[\1\\]',c,flags=re.S))
def FIX(L):
    def f(c):
        for o,n in L:
            o=NSP(o);n=NSP(n);assert o in c,o[:70]; c=c.replace(o,n)
        return c
    return f
P9='''<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
\\1
<p style="text-align: justify;">Ο <strong>λ-λογισμός</strong> (λ-calculus) είναι, στην ουσία του, ένας απλός συμβολισμός για τις συναρτήσεις και την εφαρμογή τους. Οι βασικές ιδέες είναι δύο: η <strong>εφαρμογή</strong> μιας συνάρτησης σε ένα όρισμα και ο σχηματισμός συναρτήσεων με <strong>αφαίρεση</strong> (abstraction).</p>
<p style="text-align: justify;">Η σύνταξή του είναι πολύ λιτή, και οι συναρτήσεις και τα ορίσματα έχουν την ίδια θέση. Έτσι προκύπτει μια θεώρηση των συναρτήσεων ως <strong>κανόνων υπολογισμού</strong>, σε αντίθεση με τη θεώρησή τους ως συνόλων διατεταγμένων ζευγών. Παρά τη λιτή σύνταξη, ο λ-λογισμός έχει εφαρμογές στη λογική, στη φιλοσοφία, στη γλωσσολογία και στην επιστήμη των υπολογιστών.</p>
<p style="text-align: justify;">Πηγή: Stanford Encyclopedia of Philosophy, <a href="https://plato.stanford.edu/entries/lambda-calculus/">The Lambda Calculus</a>.</p>
<p style="text-align: justify;">Δείτε επίσης:</p>
<ul><li><a href="https://personal.utdallas.edu/~gupta/courses/apl/lambda.pdf">A Tutorial Introduction to the Lambda Calculus</a></li><li><a href="https://achimjungbham.github.io/pub/papers/lambda-calculus.pdf">A short introduction to the Lambda Calculus</a></li></ul>
</article>
'''
def F9(c):
    m=re.search(r'<div class="separator".*?</div>',c,re.S);assert m
    img=m.group(0).replace('alt="Introduction to the Lambda Calculus"','alt="Λογότυπο λ-λογισμού (lambda calculus)"')
    return P9.replace('\\1',img)
def F42(c):
    i=c.find('<div class="css-175oi2r');assert i>0
    c=c[:i]+'\n</article>\n'
    c=c.replace('<div style="text-align: right;"><a href="https://x.com/CalculusCanvas">@Calculus Canvas</a></div>','<p style="text-align: justify;">Η εικόνα συγκεντρώνει βασικές ιδιότητες της συνάρτησης Γάμμα: τον ορισμό \\(\\Gamma(n)=\\int_0^\\infty e^{-x}x^{n-1}\\,dx\\) για \\(n&gt;0\\), τις σχέσεις \\(\\Gamma(1)=1\\) και \\(\\Gamma(n+1)=n\\Gamma(n)=n!\\), καθώς και ισοδύναμες ολοκληρωτικές μορφές.</p>\n<div style="text-align: right;">Πηγή εικόνας: @CalculusCanvas</div>')
    assert 'x.com' not in c and 'css-' not in c
    return c
PRE={9:F9,42:F42,
 14:FIX([('$cos\u2061(x+T)=cos\u2061(x)$','$\\cos(\\sqrt{x+T})=\\cos(\\sqrt{x})$'),
   ('Άτοπο! Η εξίσωση αυτή δηλώνει ότι το 2 είναι ρητός αριθμός και ταυτόχρονα τέλειο τετράγωνο — πράγμα που δεν ισχύει, αφού το 2 <strong>δεν είναι τέλειο τετράγωνο</strong>.','Άτοπο! Η σχέση αυτή δίνει \\(\\sqrt{2}=m/n\\), δηλαδή ότι ο \\(\\sqrt{2}\\) είναι ρητός — πράγμα που δεν ισχύει, αφού ο \\(\\sqrt{2}\\) <strong>είναι άρρητος</strong>.')]),
 29:FIX([('είναι επίσης προσθετική.</div>','είναι επίσης προσθετική — και μάλιστα <strong>απολύτως προσθετική</strong>, αφού οι εκθέτες των πρώτων παραγόντων του \\(ab\\) είναι τα αθροίσματα των εκθετών των \\(a\\) και \\(b\\) (π.χ. \\(\\Omega(54)=4=\\Omega(6)+\\Omega(9)\\)).</div>'),
   ('Ωστόσο, καμία από τις δύο δεν είναι απολύτως προσθετική.','Αντίθετα, η \\(\\omega(n)\\) δεν είναι απολύτως προσθετική (βλ. το παράδειγμα παρακάτω).')]),
 30:FIX([('βρίσκεται κάτω από την τέμνουσα των στα σημεία αυτά.','βρίσκεται κάτω από τη χορδή που ενώνει τα σημεία αυτά (ή πάνω της).')]),
 49:FIX([('Διάρκεια: 1 διδακτική ώρα ⏳','Διάρκεια: περίπου 65 λεπτά (άθροισμα των φάσεων: 10 + 15 + 10 + 20 + 5 + 5) ⏳')])}
FIMG={}
TY={}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(DD2(DSTRIP(c)))) if f else (lambda c:DD2(DSTRIP(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c)))))))) 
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
TITLE={0: 'Συναρτήσεις ℚ → ℚ με f(x) + f(y) = (f(x + 2y) + f(2x − y))/5', 1: 'Αλλαγή μονάδας μέτρησης: από τη γραφική της 1/x στη γραφική της 2/x', 2: 'Η συνάρτηση «ψάρι»: f(x) = sin x · cos(201x)', 3: 'Τρεις συναρτησιακές προκλήσεις', 4: 'Μέγιστη τιμή αθροίσματος τεσσάρων ρητών παραστάσεων', 5: 'Όταν τα μαθηματικά χαμογελούν: ∫ arcsin(sin x) dx', 6: 'Επαναληπτική σύνθεση: υπολογίστε το f₂₀₀₁(2002) για f₁(x) = (2x + 7)/(x + 3)', 7: 'Η συνάρτηση του αλιγάτορα: περιοδικότητα με το ημίτονο', 8: 'Υπάρχουν ρητές συναρτήσεις με f(x)³ + g(x)³ = x;', 9: 'Εισαγωγή στον λ-λογισμό (lambda calculus)', 10: 'Πλήρης οδηγός για τους μετασχηματισμούς γραφικών παραστάσεων', 11: 'Συνάρτηση f(x, y, z) με μετατόπιση και ομογένεια: πόσο είναι το f(2000, 2001, 2002);', 13: 'Η συνάρτηση Batman', 14: '❓ Είναι η συνάρτηση y = cos(√x) περιοδική;', 15: 'Συναρτησιακή εξίσωση f(x) + f(1/(1 − x)) = 2(1 − 2x)/(x(1 − x))', 16: '📈 Αν f(x)·f(f(x)) = 1 και f(1000) = 999, πόσο είναι το f(891);', 17: 'Συνάρτηση που μεγαλώνει ταχύτερα από κάθε πολυώνυμο αλλά πιο αργά από κάθε εκθετική', 18: '🔄 Από δυαδικό σε δεκαδικό: μια ασυνήθιστη συνάρτηση και το ολοκλήρωμά της', 19: '📈 Μαθηματικά κατεύθυνσης Γ΄ Λυκείου: πεδίο ορισμού με ρίζες', 20: '📈 Μαθηματικά κατεύθυνσης Γ΄ Λυκείου: η f από τη σύνθεση f(g(x))', 21: 'Σύνθεση συναρτήσεων fₙ(x) = √(x² − 2012x + n + 1006) και αντίστροφες', 22: 'Τηλεσκοπικό άθροισμα: 1/f(1) + … + 1/f(24) για f(x) = √(2x + 1 + 2√(x² + x))', 23: "Συνέχεια της παραγώγου από την ανισότητα f'(x) ≤ f'(x + 1/n)", 24: 'Για όσους δυσκολεύονται με τις τριγωνομετρικές συναρτήσεις', 25: 'Η περιοδική συνάρτηση που υπακούει σε τρεις εντολές: f(x) = f(2x) = f(1 − x)', 26: 'Συνεχείς συναρτήσεις με (1 − x²) f(2x/(1 + x²)) = (1 + x²) f(x)', 27: 'Αλληλεξάρτηση τριγωνομετρικών συναρτήσεων: πίνακας μετατροπών', 28: 'Υπερπροσθετικές και υποπροσθετικές συναρτήσεις', 29: 'Όταν το γινόμενο γίνεται άθροισμα: προσθετικές συναρτήσεις στη θεωρία αριθμών', 30: 'Κυρτές συναρτήσεις και κυρτά σύνολα', 31: 'Πότε μηδενίζεται η g(x) = f(x) − √(f(x)²) για f(x) = x³ + x² − 4x − 4;', 32: 'Η γραφική παράσταση της συνάρτησης Γάμμα', 33: 'Συναρτησιακή εξίσωση f(x)f(yf(x)) = f(x + y) με f(1) = 1/2025', 34: 'Ποιο είναι το σωστό γράφημα της sin²x + sin⁴x + sin⁶x + …;', 35: 'Η συνάρτηση του Weierstrass: το «τέρας» που άλλαξε τα μαθηματικά', 36: 'Ελάχιστη τιμή πολυεπίπεδης ρητής συνάρτησης', 37: 'Αναδρομική συνάρτηση f(x, y): υπολογίστε τα f(2, 2) και f(3, 3)', 38: 'Από f(x + 19) ≤ f(x) + 19 και f(x + 94) ≥ f(x) + 94 στο f(x + 1) = f(x) + 1', 39: '📈 Ανάλυση: αν f(x − f(x)) = x και f(5) = 1, πόσο είναι το f(−1);', 40: 'Πολυώνυμο πέμπτου βαθμού με f(x) + 1 διαιρετό με (x − 1)³', 41: '📈 Ανάλυση: η 2017η παράγωγος της (x² + 1)/(x³ − x)', 42: 'Η συνάρτηση Γάμμα και οι βασικές της ιδιότητες', 43: '📈 Σύνθεση συναρτήσεων: από f(g(x)) = 4x − 5 και g(f(x)) = 2x + 7 στο f(11)', 44: 'Γνησίως φθίνουσες συναρτήσεις με f(xf(y)) = yf(x)', 45: '📚 Σενάριο μαθήματος: η μονοτονία συνάρτησης με βάση τον ορισμό', 46: 'Άρτιες και περιττές τριγωνομετρικές συναρτήσεις: arcsin(sin x) και arccos(cos x)', 47: '📈 Ανάλυση: μετασχηματισμοί γραφικών παραστάσεων', 48: 'Μια καμπύλη που τέμνει την ασύμπτωτή της άπειρες φορές!', 49: '📚 Σχέδιο μαθήματος: συναρτήσεις της μορφής y = ax + b'}
D={0: 'Να βρεθούν όλες οι f: ℚ → ℚ με f(x) + f(y) = (f(x + 2y) + f(2x − y))/5 για όλους τους ρητούς x, y. Συναρτησιακή εξίσωση για λύτες.', 1: 'Η γραφική παράσταση της f(x) = 1/x έχει ίδια μονάδα στους δύο άξονες. Πώς αλλάζουμε τη μονάδα ώστε η ίδια καμπύλη να παριστάνει τη g(x) = 2/x;', 2: 'Η f(x) = sin(x)cos(201x) για 0 < x < 3,5 μοιάζει με ψάρι: το sin x δίνει το σώμα και το cos(201x) τα λέπια. Και ένα μικρό κουίζ για παραλλαγές.', 3: 'Τρία προβλήματα: g(xy) = f(x, g(y)) με συνεχείς συναρτήσεις, f(x, y) στους θετικούς ακεραίους με τρεις ιδιότητες, και f(x)f(y) = f((x + y)/2)².', 4: 'Για θετικούς a, b, c, d βρείτε τη μέγιστη τιμή της f(x) = (a + bx)/(b + cx) + (b + cx)/(c + dx) + (c + dx)/(d + ax) + (d + ax)/(a + bx), x ≥ 0.', 5: 'Το ολοκλήρωμα ∫ arcsin(sin x) dx = x·arcsin(sin x) − ½x²√(cos²x)·sec x και η γραφική του παράσταση, που μοιάζει με χαμόγελο.', 6: 'Για f₁(x) = (2x + 7)/(x + 3) και fₙ₊₁ = f₁ ∘ fₙ, υπολογίστε την τιμή f₂₀₀₁(2002). Πρόβλημα σύνθεσης ομογραφικής συνάρτησης.', 7: 'Η f(x) = 10/(50 sin(π(2x − 5)/10) + 51) «ανοιγοκλείνει» σαν στόμα αλιγάτορα: τιμές από 10/101 έως 10 και περίοδος T = 10.', 8: 'Υπάρχουν ρητές συναρτήσεις f και g τέτοιες ώστε (f(x))³ + (g(x))³ = x; Ένα πρόβλημα ύπαρξης για λύτες.', 9: 'Ο λ-λογισμός ως απλός συμβολισμός για συναρτήσεις και εφαρμογή: αφαίρεση, συναρτήσεις ως κανόνες υπολογισμού και εφαρμογές στη λογική και στην πληροφορική.', 10: 'Πίνακας με όλους τους βασικούς μετασχηματισμούς: οριζόντιες και κατακόρυφες μετατοπίσεις και ανακλάσεις ως προς τους άξονες και την αρχή, με τους τύπους τους.', 11: 'Η f(x, y, z) ικανοποιεί f(x + t, y + t, z + t) = t + f(x, y, z), f(tx, ty, tz) = t·f(x, y, z) και είναι συμμετρική. Βρείτε το f(2000, 2001, 2002).', 13: 'Η «συνάρτηση Batman»: συνδυασμός εξισώσεων με απόλυτες τιμές και ρίζες που σχεδιάζει το σήμα του Batman στο καρτεσιανό επίπεδο.', 14: 'Απόδειξη με απαγωγή σε άτοπο ότι η y = cos(√x) δεν είναι περιοδική: από x = 0 και x = T προκύπτει ότι ο √2 θα ήταν ρητός.', 15: 'Να βρεθούν όλες οι f: ℝ∖{0, 1} → ℝ με f(x) + f(1/(1 − x)) = 2(1 − 2x)/(x(1 − x)). Ωραίο πρόβλημα κυκλικής αντικατάστασης.', 16: 'Η f: ℝ → ℝ είναι συνεχής με f(x)·f(f(x)) = 1 για κάθε x και f(1000) = 999. Ποια είναι η τιμή της f(891);', 17: 'Η f(n) = n^(log n) αυξάνεται ταχύτερα από κάθε πολυώνυμο nᵏ αλλά πιο αργά από κάθε εκθετική: υπερπολυωνυμική και υποεκθετική συμπεριφορά.', 18: 'Η f γράφει τον x ∈ [0, 1] στο δυαδικό σύστημα και διαβάζει τα ψηφία ως δεκαδικό, π.χ. f(1/3) = 1/99. Πόσο είναι το ∫₀¹ f(x) dx; (UIUC 2014)', 19: 'Να βρεθεί το πεδίο ορισμού της συνάρτησης f(x) = √((x² + 3x)/(2 − √(2 − x))). Άσκηση για τη Γ΄ Λυκείου.', 20: 'Από τον κλαδικό τύπο της f(g(x)) με g(x) = 2x − 3 βρίσκουμε την f και κρίνουμε τέσσερις προτάσεις για αρτιότητα, αντιστροφή, μονοτονία και τιμές.', 21: 'Για ακέραιο n, fₙ(x) = √(x² − 2012x + n + 1006). Βρείτε όλους τους θετικούς ακέραιους a με fₐ(f₂₀₁₂(x)) = x για κάθε x ≥ 2012.', 22: 'Για f(x) = √(2x + 1 + 2√(x² + x)) υπολογίστε το άθροισμα 1/f(1) + 1/f(2) + ⋯ + 1/f(24). Υπόδειξη: γράψτε την f ως άθροισμα ριζών.', 23: 'Αν f: ℝ → ℝ παραγωγίσιμη και f′(x) ≤ f′(x + 1/n) για κάθε x και κάθε θετικό ακέραιο n, να αποδειχθεί ότι η f′ είναι συνεχής.', 24: 'Ένα κινούμενο σχήμα με τον τριγωνομετρικό κύκλο που δείχνει πώς γεννιούνται οι γραφικές παραστάσεις του ημιτόνου και του συνημιτόνου.', 25: 'Να αποδειχθεί ότι κάθε f: ℝ → ℝ με f(x) = f(2x) = f(1 − x) για κάθε x είναι περιοδική. Μαθηματική Ολυμπιάδα Πολωνίας 2002.', 26: 'Με g(x) = 2x/(1 + x²), βρείτε όλες τις συνεχείς f: (−1, 1) → ℝ με (1 − x²) f(g(x)) = (1 + x²) f(x) για κάθε x ∈ (−1, 1).', 27: 'Πίνακας που εκφράζει κάθε τριγωνομετρική συνάρτηση (sin, cos, tan, cot, sec, csc) συναρτήσει καθεμιάς από τις άλλες.', 28: 'Οι ορισμοί: υπερπροσθετική όταν g(x + y) ≥ g(x) + g(y) και υποπροσθετική όταν f(x + y) ≤ f(x) + f(y) για κάθε x, y.', 29: 'Προσθετικές και απολύτως προσθετικές αριθμητικές συναρτήσεις: η ω(n) είναι μόνο προσθετική, η Ω(n) και ο log n είναι απολύτως προσθετικές. Παραδείγματα.', 30: 'Ο ορισμός της κυρτής συνάρτησης με τη χορδή, η συνθήκη f″ ≥ 0, οι εφαπτομένες κάτω από τη γραφική παράσταση και ο ορισμός του κυρτού συνόλου.', 31: 'Για f(x) = x³ + x² − 4x − 4 και g(x) = f(x) − √((f(x))²), σε ποιο διάστημα ισχύει g(x) = 0 για όλα τα x; Πολλαπλής επιλογής.', 32: 'Η συνάρτηση Γάμμα, το ολοκλήρωμα δεύτερου είδους του Euler, γενικεύει το παραγοντικό. Η γραφική της παράσταση με τους πόλους στους μη θετικούς ακεραίους.', 33: 'Η f: ℝ⁺ → ℝ⁺ ικανοποιεί f(1) = 1/2025 και f(x)f(yf(x)) = f(x + y). Υπολογίστε το f(2026). Πρόβλημα πολλαπλής επιλογής.', 34: 'Ποια από τις πέντε γραφικές παραστάσεις αντιστοιχεί στην άπειρη σειρά y = sin²x + sin⁴x + sin⁶x + ⋯; Ερώτηση πολλαπλής επιλογής.', 35: 'Η συνάρτηση του Weierstrass είναι συνεχής παντού αλλά πουθενά παραγωγίσιμη: η ιστορία της, οι αντιδράσεις της εποχής και η σχέση της με τα φράκταλ.', 36: 'Βρείτε την ελάχιστη τιμή της f(x) = x + a/x + b/(x + a/x) + c/(…) για x > 0, όταν (a, b, c) = (4, 16, 64) και (4, 36, 64), και πώς εξαρτάται από το b.', 37: 'Η f(x, y) ορίζεται με f(0, y) = y + 1, f(x + 1, 0) = f(x, 1), f(x + 1, y + 1) = f(x, f(x + 1, y)). Υπολογίστε τα f(2, 2) και f(3, 3).', 38: 'Αν f(x + 19) ≤ f(x) + 19 και f(x + 94) ≥ f(x) + 94 για κάθε x, να αποδειχθεί ότι f(x + 1) = f(x) + 1. Διαγωνισμός Αυστρίας–Πολωνίας 1994.', 39: 'Η f ικανοποιεί f(x − f(x)) = x για κάθε x και f(5) = 1. Υπολογίστε την τιμή f(−1) με δύο έξυπνες αντικαταστάσεις.', 40: 'Να βρεθεί πολυώνυμο f πέμπτου βαθμού ώστε το f(x) + 1 να διαιρείται με (x − 1)³ και το f(x) − 1 με (x + 1)³. Υπόδειξη: η f′ έχει παράγοντα (x² − 1)².', 41: 'Να βρεθεί η 2017η παράγωγος της f(x) = (x² + 1)/(x³ − x). Υπόδειξη: αναλύστε σε απλά κλάσματα.', 42: 'Συνοπτικός πίνακας ιδιοτήτων της συνάρτησης Γάμμα: ο ορισμός με ολοκλήρωμα, Γ(1) = 1, Γ(n + 1) = nΓ(n) = n! και ισοδύναμες ολοκληρωτικές μορφές.', 43: 'Δίνονται (f∘g)(x) = 4x − 5, (g∘f)(x) = 2x + 7 και f(2) = 5. Να βρεθεί η τιμή f(11).', 44: 'Να βρεθούν όλες οι γνησίως φθίνουσες f: ℝ⁺ → ℝ⁺ που ικανοποιούν τη συναρτησιακή εξίσωση f(xf(y)) = yf(x) για κάθε x, y > 0.', 45: 'Σενάριο μαθήματος 50 λεπτών: εισαγωγή με τη σκάλα, παραδείγματα 2x + 1 και x², ομαδική εργασία με x³, −2x + 3, |x|, sin x και συμπεράσματα.', 46: 'Για f(x) = arcsin(sin x), g(x) = arccos(cos x) και h(x) = f(x + k) + g(x + k): για ποιο k είναι η h άρτια; Μπορεί να είναι περιττή;', 47: 'Πίνακας με τις μετατοπίσεις g(x) = f(x) ± a και g(x) = f(x ∓ a), με δύο παραδείγματα για καθεμιά και την κατεύθυνση της μετακίνησης.', 48: 'Η παραμετρική καμπύλη x = t + cos(nt)/t, y = t + sin(nt)/t τυλίγεται γύρω από την ασύμπτωτη y = x και την τέμνει άπειρες φορές.', 49: 'Σχέδιο μαθήματος Γυμνασίου για τη γραμμική συνάρτηση y = ax + b: κλίση και σταθερός όρος, γραφικές παραστάσεις, προβλήματα και συζήτηση.'}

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
