"""kb4: Μαθηματικά κατεύθυνσης Β Λυκείου 2018–4/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={4:'Το βιβλίο στο Dropbox (dl.dropbox.com/u/…) δίνει 404',5:'Το βιβλίο Σίσκα - Φακόπουλου στο Dropbox δίνει 404',
 7:'Η σελίδα διαγωνισμάτων thetiko.gr δίνει 404',24:'Το βιβλίο (book.swf) στο Dropbox δίνει 404',
 27:'Το φυλλάδιο στο box.com δίνει 403',43:'Ο σύνδεσμος desertskypress.com δίνει 409, δεν επαληθεύεται'}
DRAFT={32:'Η εκφώνηση δεν δίνει την κλίση/εξίσωση της προσπίπτουσας ακτίνας (ε) ούτε στο σχήμα· το πρόβλημα δεν λύνεται ως έχει',
 41:'Η «απάντηση» ½√(3/7) για τον λόγο a:b είναι < 1 ενώ a ο μεγάλος άξονας· οι συνθήκες του σχήματος δεν επαρκούν για επαλήθευση',
 42:'Η «απάντηση» (√17 − 1):8 για τον λόγο a:b είναι < 1 (το σχήμα ρωτά b/a)· οι συνθήκες του σχήματος δεν επαρκούν για επαλήθευση'}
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
_IMG=re.compile(r'(?:<a [^>]*>\s*)?<img[^>]*(?:mathematica\.gr/forum/download|encrypted-tbn1\.google\.com)[^>]*>(?:\s*</a>)?')
TY={17:[('$(3,0), (5,0), (7,0) και (13,0)$','$(3,0)$, $(5,0)$, $(7,0)$ και $(13,0)$')],
 20:[('$Μ_2(x)$','$Μ_2(y)$'),('$Μ_1$&nbsp;και&nbsp;$Μ_1$','$Μ_1$&nbsp;και&nbsp;$Μ_2$')],
 21:[('ακεραίους $v$','ακεραίους $ν$')],
 1:[('μεγενθυμένων','μεγεθυμένων')],2:[('\\frac{γ^6}{128}','\\frac{γ^8}{128}')],
 6:[('$x\\geq{0}$','$x>0$'),('Πως μπορούμε','Πώς μπορούμε')],
 8:[(', όπου το ουδέτερο στοιχείο της πρόσθεσης δεν είναι το 0 αλλά ένας άλλος αριθμός.','.')],
 10:[(_IMG,'')],35:[(_IMG,'')],
 26:[('Η λύση της άσκησης: <a href="https://dl.dropbox.com/u/77659381/AIME%202001.pdf">Φραγκάκης Νίκος</a>',
      'Απάντηση: Οι πλευρές από την κορυφή $(0,1)$ σχηματίζουν γωνία $30^\\circ$ με τον άξονα $y′y$, άρα ανήκουν στις ευθείες $y=1\\mp\\sqrt{3}\\,x$. Από $x^2+4(1-\\sqrt{3}\\,x)^2=4$ προκύπτει $13x^2=8\\sqrt{3}\\,x$, δηλαδή $x=\\frac{8\\sqrt{3}}{13}$. Η πλευρά είναι $2x=\\frac{16\\sqrt{3}}{13}=\\sqrt{\\frac{768}{169}}$, οπότε $m+n=768+169=937$.')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    f=(lambda c,f=f:re.sub(r'(\\mathrm\{(?:ημ|συν|εφ|σφ)\})\\,(\^)',r'\1\2',f(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={9:SUBI([None,'D:\\overrightarrow{OM}=\\frac{\\overrightarrow{OA}+\\overrightarrow{OB}}{2}']),
 12:SUBI([None,'D:\\frac{x^2}{α^2}+\\frac{y^2}{β^2}=1,\\quad β=\\sqrt{α^2-γ^2}','D:\\frac{x^2}{β^2}+\\frac{y^2}{α^2}=1,\\quad β=\\sqrt{α^2-γ^2}']),
 15:SUBI(['D:d(M_0,ε)=\\frac{|Ax_0+By_0+Γ|}{\\sqrt{A^2+B^2}}','D:d(M_0,ε)=\\frac{|4\\cdot(-1)+3\\cdot 2+8|}{\\sqrt{4^2+3^2}}=\\frac{10}{5}=2']),
 28:SUBI(['D:\\overrightarrow{GA}+\\overrightarrow{GB}+\\overrightarrow{GΓ}=\\vec{0}',None])}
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
TITLE={0: '📘 Γραμμές και σημεία', 1: '📘 Συντεταγμένες των κέντρων μεγεθυμένων πολυγώνων', 2: '📘 Εφαρμογές του εσωτερικού γινομένου: ακρότατα, σύστημα, ανισότητες', 3: '📘 Κωνικές τομές', 6: '🏅 Διαγωνισμοί: Χωρίς σύστημα αξόνων', 8: '🔢 Θεωρία Αριθμών: Ισοϋπόλοιποι αριθμοί', 9: '📘 Διανυσματική Ακτίνα Μέσου Τμήματος', 10: '📐 Ιδιότητα παραβολής και κύκλου με κέντρο την εστία', 11: '📐 Οι παρονομαστές στην εξίσωση της υπερβολής', 12: '📐 Οι παρονομαστές στην εξίσωση της έλλειψης', 13: '📘 Μοναδιαίο εμβαδόν', 14: '📘 Διανύσματα', 15: '📘 Απόσταση Σημείου από Ευθεία', 16: '📘 Απόσταση μεταξύ δύο ευθειών', 17: '🏅 Διαγωνισμοί: Κέντρο τετραγώνου', 18: '📘 Δίκλαδη', 19: '📘 Συντεταγμένες Διανύσματος', 20: '📘 Καρτεσιανό Επίπεδο', 21: '▪ Ανισότητα Bernoulli', 22: '🏅 Διαγωνισμοί: Σχέσεις γωνιών', 23: '📘 Άξονας συμμετρίας: η εξίσωση της ευθείας', 25: '📐 Εμβαδόν ισοσκελούς τριγώνου ΟΑΒ', 26: '🏅 Διαγωνισμοί: AIME 2001, Πρόβλημα 5', 28: '📘 Βαρύκεντρο τριγώνου', 29: 'Νέες συντεταγμένες', 30: '📘 Β΄ Λυκείου: Ασκήσεις στα Μαθηματικά κατεύθυνσης', 31: '📐 Γίνεται δύο ελλείψεις να έχουν ακριβώς τρία κοινά σημεία;', 33: '📐 Η έλλειψη ως τομή κώνου ή κυλίνδρου με επίπεδο', 34: '📐 Μήκος έλλειψης με άξονες 8 και 6: μεγαλύτερο από 22', 35: '📐 Ένας άλλος ορισμός των κωνικών τομών', 36: '📐 Γη - Σελήνη: ελλειπτικές τροχιές', 37: '📘 Εφαπτόμενες ελλείψεις μέσα σε κύκλο', 38: '📘 Εξωτερικό γινόμενο διανυσμάτων', 39: '📘 Νόμος των συνημιτόνων με διανύσματα', 40: '📘 Γωνία κλίσης', 44: 'Σημείο τομής δύο ευθειών: τύπος και ειδικές περιπτώσεις', 45: '📘 Κλίσεις', 46: '📐 Γεωμετρικός τόπος κέντρων κύκλων εφαπτόμενων σε κύκλο και στον άξονα x′x', 47: 'Εμβαδόν πράσινης περιοχής σε κύκλο ακτίνας 4', 48: 'Διανυσματικός λογισμός και Ευκλείδεια γεωμετρία', 49: 'Εκκεντρότητα κωνικής τομής'}
D={0: 'Από το σχήμα να βρεθούν οι εξισώσεις δύο παραβολών και δύο ευθειών και οι συντεταγμένες των σημείων τομής τους (r, s) και (u, v).', 1: 'Στο τετραγωνισμένο χαρτί δύο πολύγωνα έχουν μεγεθυνθεί. Να βρεθούν οι συντεταγμένες των κέντρων των μεγεθύνσεων.', 2: 'Ασκήσεις με το εσωτερικό γινόμενο: ακρότατα της √x + 4√(1 − x/2), ένα μη γραμμικό σύστημα και ανισότητες για α + β ≥ γ ≥ 0.', 3: 'Ο κύκλος, η παραβολή, η υπερβολή και η έλλειψη ως τομές ενός κώνου με επίπεδο, σε εικόνες.', 6: 'Στο χαρτί υπάρχει μόνο η γραφική παράσταση της y = 1/x, x > 0, χωρίς άξονες. Πώς τους σχεδιάζουμε με κανόνα και διαβήτη;', 8: 'Τι είναι οι ισοϋπόλοιποι αριθμοί (modulo m): ορισμός, το παράδειγμα του ρολογιού, ιστορικό σημείωμα και εφαρμογές.', 9: 'Η διανυσματική ακτίνα του μέσου M ενός τμήματος AB: απόδειξη ότι OM = (OA + OB)/2 για κάθε σημείο αναφοράς O.', 10: 'Κύκλος με κέντρο την εστία μιας παραβολής την τέμνει στο C. Εφαπτομένη και κάθετη στο C περνούν από τα σημεία τομής κύκλου και άξονα.', 11: 'Πώς καταλαβαίνουμε από την εξίσωση μιας υπερβολής σε ποιον άξονα βρίσκονται οι εστίες της και ποιος παρονομαστής είναι το α².', 12: 'Στην εξίσωση της έλλειψης ο μεγαλύτερος παρονομαστής είναι το α² και η θέση του δείχνει σε ποιον άξονα βρίσκονται οι εστίες.', 13: 'Κάθε τρίγωνο με κορυφές στην παραβολή y = x² και τετμημένες a, a + 1, a + 2 έχει εμβαδόν 1. Να αποδειχθεί.', 14: 'Ορθογώνιο με πλευρές τα διανύσματα α και β: να εκφραστούν τα υπόλοιπα διανύσματα του σχήματος ως συνάρτηση των α και β.', 15: 'Ο τύπος της απόστασης σημείου M₀(x₀, y₀) από την ευθεία Ax + By + Γ = 0, με ένα αριθμητικό παράδειγμα.', 16: 'Απόδειξη ότι η απόσταση των παράλληλων ευθειών y = λx + β₁ και y = λx + β₂ είναι |β₁ − β₂|/√(1 + λ²).', 17: 'Τετράγωνο PQRS στο 1ο τεταρτημόριο με τα (3, 0), (5, 0), (7, 0), (13, 0) στις πλευρές του. Άθροισμα συντεταγμένων του κέντρου. AMC 12B 2012.', 18: 'Η εξίσωση xy + 2x − y = 3 ορίζει καμπύλη με δύο κλάδους. Να βρεθεί η ελάχιστη απόσταση μεταξύ των δύο κλάδων.', 19: 'Οι συντεταγμένες ενός διανύσματος στο επίπεδο: προβολές στους άξονες και γραφή a = x i + y j.', 20: 'Το ορθοκανονικό σύστημα συντεταγμένων στο επίπεδο: άξονες, μοναδιαία διανύσματα i, j και συντεταγμένες σημείου.', 21: 'Απόδειξη με μαθηματική επαγωγή της ανισότητας Bernoulli (1 + α)^ν > 1 + να για ν ≥ 2, α ≠ 0, α > −1.', 22: 'Για τα σημεία A(0, 1), B(0, 0), C(1, 0), D(2, 0), E(3, 0), F(3, 1) να αποδειχθεί ότι FBE + FCE = FDE. Canadian MO 1974.', 23: 'Ποια είναι η εξίσωση της ευθείας που είναι άξονας συμμετρίας του πενταγώνου του σχήματος στο καρτεσιανό επίπεδο;', 25: 'Στο σχήμα το τρίγωνο ΟΑΒ είναι ισοσκελές και τα A, B ανήκουν στην ευθεία 2x + 3y − 13 = 0. Να βρεθεί το εμβαδόν του.', 26: 'Ισόπλευρο τρίγωνο εγγεγραμμένο στην έλλειψη x² + 4y² = 4 με κορυφή (0, 1) και ύψος στον y′y. Πλευρά √(m/n), m + n = 937.', 28: 'Ένα σημείο G είναι το βαρύκεντρο του τριγώνου ΑΒΓ αν και μόνο αν GA + GB + GΓ = 0 (διανύσματα). Με απόδειξη.', 29: 'Το τρίγωνο AOB στρέφεται γύρω από το B ώστε η πλευρά OA να περάσει από το S(6, 7/2). Νέες συντεταγμένες των O′, A′.', 30: 'Ασκήσεις του Χαράλαμπου Αθανασιάδη στα Μαθηματικά κατεύθυνσης Β΄ Λυκείου: διανύσματα, ευθεία, κύκλος, κωνικές, επανάληψη, τυπολόγιο.', 31: 'Είναι δυνατόν δύο ελλείψεις να έχουν ακριβώς τρία κοινά σημεία; Μια ερώτηση για τη σχετική θέση δύο ελλείψεων στο επίπεδο.', 33: 'Η έλλειψη προκύπτει ως τομή ενός κώνου με ένα επίπεδο αλλά και ως τομή ενός κυλίνδρου με ένα επίπεδο, σε εικόνες.', 34: 'Ο μεγάλος άξονας μιας έλλειψης είναι 8 και ο μικρός 6. Να αποδειχθεί ότι το μήκος της είναι μεγαλύτερο από 22. Άσκηση του Steinhaus.', 35: 'Ο ενιαίος ορισμός των κωνικών τομών με εστία, διευθετούσα και εκκεντρότητα ε: έλλειψη αν ε < 1, παραβολή αν ε = 1, υπερβολή αν ε > 1.', 36: 'Η Σελήνη κινείται γύρω από τη Γη σε ελλειπτική τροχιά, με περίγειο και απόγειο. Γι’ αυτό το φαινόμενο μέγεθός της αλλάζει.', 37: 'Δύο εφαπτόμενες ελλείψεις με άξονες 2 και 1. Να βρεθεί η ακτίνα του μικρότερου κύκλου που περικλείει και τις δύο.', 38: 'Ο ορισμός του εξωτερικού γινομένου a × b δύο διανυσμάτων του χώρου: μέτρο, διεύθυνση και φορά.', 39: 'Απόδειξη του νόμου των συνημιτόνων α² = β² + γ² − 2βγ συνA με τη βοήθεια των διανυσμάτων και του εσωτερικού γινομένου.', 40: 'Τι είναι η γωνία κλίσης (γωνία ανύψωσης): η γωνία μιας ευθείας όρασης με την οριζόντια, πάντα μικρότερη από 90°.', 44: 'Πώς βρίσκουμε το σημείο τομής των ευθειών y = mx + c και y = nx + d, και τι γίνεται όταν m = n.', 45: 'Οι κλίσεις m₁, m₂, m₃ των πλευρών ισοπλεύρου τριγώνου. Να βρεθεί η μέγιστη τιμή της παράστασης m₁m₂ + m₂m₃ + m₃m₁.', 46: 'Ο γεωμετρικός τόπος των κέντρων των κύκλων που εφάπτονται στον κύκλο με κέντρο C(4, 8) και ακτίνα 5 και στον άξονα x′x.', 47: 'Ο κύκλος x² + y² = 16 και τα σημεία A(4, 0), B(0, 2), C(0, 4), D(2, 0). Να βρεθεί το εμβαδόν της πράσινης περιοχής του σχήματος.', 48: 'Μία άσκηση σε ορθογώνιο με AB = 2BΓ λυμένη με τρεις τρόπους: με διανύσματα, με συντεταγμένες και με Ευκλείδεια Γεωμετρία.', 49: 'Η εκκεντρότητα των κωνικών τομών: τι μετράει, οι τιμές της για κύκλο, έλλειψη, παραβολή και υπερβολή, και οι τροχιές των ουρανίων σωμάτων.'}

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
