"""f7: Συναρτήσεις 5–12/2023. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={5:'Εμπορικό βιβλίο (Christopher G. Small, «Functional Equations and How to Solve Them», Springer) σε τρίτο ιστότοπο — και ο σύνδεσμος δίνει 404',
 14:'Εμπορικό βιβλίο (D. Leigh-Lancaster, «Functional Equations», MathsWorks for Teachers, ACER 2006) — PDF σε τρίτο ιστότοπο χωρίς άδεια',
 13:'Κύριος σύνδεσμος PDF (awesomemath.org, Mathematical Reflections 4/2023) δίνει 403 — δεν επαληθεύεται',
 23:'Κύριος σύνδεσμος PDF (awesomemath.org, Mathematical Reflections 1/2023) δίνει 403 — δεν επαληθεύεται',
 39:'Κύριος σύνδεσμος PDF (awesomemath.org, Mathematical Reflections 2/2021) δίνει 403 — δεν επαληθεύεται',
 35:'Το PDF «Functional Equations Toolbox» στο Google Drive δίνει 404 (νεκρό κύριο περιεχόμενο)',
 24:'Τα δύο ενσωματωμένα GeoGebra (q5jnf2ha, mkszajx7) δεν είναι δημόσια πια (embed 410, σελίδα 404) — νεκρό κύριο περιεχόμενο'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'41270016449334967':'f5#7 νεότερο διπλότυπο (2024-08-14) της f7#20 (2023-11-08): ίδιες σημειώσεις Vaderlind «The Quest for Functions» (PDF)',
 '7555622946851078812':'f6#16 νεότερο διπλότυπο (2024-03-18) της f7#30 (2023-10-09): ίδια εικόνα sinh, cosh, tanh',
 '8261958331477360342':'f4#37 νεότερο διπλότυπο (2024-10-03) της f7#6 (2023-12-07): ίδια άσκηση f((x+y)/2016) = (f(x)+f(y))/2015',
 '4564781814647453629':'f6#23 νεότερο διπλότυπο (2024-03-04) της f7#42 (2023-08-03): ίδια ερώτηση για το γράφημα του sin x + sin 2x + sin 3x',
 '7022043605863606877':'f5#49 νεότερο διπλότυπο (2024-05-09) της f7#41 (2023-08-07): ίδια άσκηση f=ax+b, g=x²−x, g(f(5))'}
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
LRU=json.load(open('/tmp/claude-0/s/031302909318/scratchpad/lr7/urls.json'))
LRT=['f:\\mathbb{R}\\to\\mathbb{R}','D:f(x^{10})=x^{11}','x','D:f(x)+f(1-x)=x','D:f(x)-f(1-x)=x','f:\\mathbb{R}\\to\\mathbb{R}','D:f(x+y)+f(x-y)=x+y','x,y',
 'D:f(2x+1)+2f(3-x)=m(m^2+n^2)x-n^3','D:f(1)+2f(2)+3f(3)=n(m^2-n^2)','m,n','m\\neq n','D:f^2(x^2)+f(2^x)+1=0','f,g:\\mathbb{R}\\to\\mathbb{R}','D:f(x)g(y)=x+y+1','x,y\\in\\mathbb{R}',
 'f:\\mathbb{R}\\setminus\\{0,1\\}\\to\\mathbb{R}','D:f(x)\\,f\\!\\left(\\frac{1}{1-x}\\right)=x','x\\neq 0','x\\neq 1','D:|f(x)-f(y)|=1','x\\neq y','D:f(x^2)\\ge f^2(x)+\\frac14','x\\in\\mathbb{R}','D:f(g(x))=x^2','D:g(f(x))=2x','D:f(2^x)+f(3^x)=1']
assert len(LRT)==len(LRU)==27
def FLR(c):
    def r(m):
        t=LRT[LRU.index(m.group(1))]
        return '\\(\\displaystyle '+t[2:]+'\\)' if t.startswith('D:') else '\\('+t+'\\)'
    c,n=re.subn(r'<img[^>]*src="(https://www\.mathematica\.gr/forum/ext/geomar/texintegr/latexrender/pictures/[0-9a-f]+\.png)"[^>]*/?>',r,c);assert n>0
    assert 'latexrender' not in c
    return c
P0='''<p style="text-align: justify;">Έστω \\(f\\) μια κυρτή πραγματική συνάρτηση, \\(x_1,\\dots,x_n\\) σημεία του πεδίου ορισμού της και \\(a_1,\\dots,a_n&gt;0\\). Τότε ισχύει η <strong>ανισότητα του Jensen</strong>:</p>'''
P20='''<p style="text-align: justify;">Οι συναρτησιακές εξισώσεις είναι δημοφιλές θέμα στη Διεθνή Μαθηματική Ολυμπιάδα (IMO) και σε άλλους εθνικούς και διεθνείς διαγωνισμούς. Οι σημειώσεις «The Quest for Functions — Functional Equations for the Beginners» του Paul Vaderlind (Stockholm University, 2005) παρουσιάζουν βασικές τεχνικές επίλυσης για συναρτήσεις \\(f:\\mathbb{N}\\to\\mathbb{N}\\), \\(f:\\mathbb{Q}\\to\\mathbb{Q}\\) και \\(f:\\mathbb{R}\\to\\mathbb{R}\\), μια συλλογή προβλημάτων με λύσεις και τη λίστα των συναρτησιακών εξισώσεων που έχουν τεθεί στην IMO.</p>
<p style="text-align: justify;">📄 Κάντε κλικ στην εικόνα για να ανοίξετε τις σημειώσεις (PDF, στα αγγλικά).</p>'''
PRE={28:FLR,21:FLR,8:FLR,
 0:FIX([('<div style="text-align: justify;">Let f be a real convex function, $x_i \\in dom(f)$ and $a &gt; 0$, $x_i \\in {1,...,n}$. Then</div>',P0),
        ('Jensen for $n = 2$ is the classical inequality between the graph of a convex function and a secant line.','Για \\(n=2\\) η ανισότητα Jensen εκφράζει τη γνωστή ιδιότητα ότι η γραφική παράσταση μιας κυρτής συνάρτησης βρίσκεται κάτω από τη χορδή που ενώνει δύο σημεία της.')]),
 7:FIX([('<div style="text-align: center;">$g(x)≥0$ και $h(x)&gt;0$.</div>','<div style="text-align: center;">$\\dfrac{g(x)}{h(x)}\\ge 0$ και $h(x)\\neq 0$.</div>')]),
 20:FIX([('<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>',P20),('alt="ΒΙΒΛΙΟ: The Quest for Functions (Tutorial - Beginner) by Vaderlind (pdf)"','alt="Εξώφυλλο των σημειώσεων The Quest for Functions (Stockholm University, 2005)"')])}
FIMG={}
TY={1:[('1-log4','1-\\log 4')],45:[('Έστω $f(x)4 η γραμμική','Έστω $f(x)$ η γραμμική')],
 37:[('g(x^2) )=(x^2)^4','g(x^2)=(x^2)^4'),('$f(g(f(x)) = f(x^8)','$f(g(f(x))) = f(x^8)')],
 31:[('όπου πραγματικός αριθμός.','όπου $k$ πραγματικός αριθμός.')],
 43:[('τυχούσαςε μιγαδικής','τυχούσας μιγαδικής')]}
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
TITLE={0: 'Η ανισότητα του Jensen για κυρτές συναρτήσεις', 1: '🧮 Άλγεβρα: f(1/(1 − log 4)) = m/n, πόσο είναι το m + n;', 2: 'Συναρτήσεις ℤ → ℤ με f²(a) + f²(b) + f²(c) = 2f(a)f(b) + … όταν a + b + c = 0', 3: '📈 Ανάλυση: εναλλασσόμενο άθροισμα τιμών τριωνύμου με f(1) = 8, f(8) = 1', 4: '📈 Ανάλυση: f(x) + 2f(y) = 3f((x + 2y)/3), f(2) = 1, f(5) = 7, πόσο είναι το f(2022);', 6: '📈 Ανάλυση: f((x + y)/2016) = (f(x) + f(y))/2015 στους θετικούς', 7: 'Πώς βρίσκουμε το πεδίο ορισμού μιας συνάρτησης;', 8: '📈 Ανάλυση: μη το ψάχνεις γιατί δεν υπάρχει [3]', 9: '📈 Ανάλυση: ποια σχέση συνδέει τις f και g από το γράφημα;', 10: '📈 Συναρτησιακές σχέσεις: ασκήσεις 71–72', 11: '🧮 Άλγεβρα: από τη γραφική της logₐ(x + b) στο f(2/3)', 12: '📈 Ανάλυση: f(xy) = f((x² + y²)/2) + (x − y)²', 15: 'Η εξίσωση 3ˣ + x = 30 με τη συνάρτηση Lambert W', 16: '📈 Ανάλυση: συναρτησιακή σχέση f(f(x) − f(y)) = f(f(x)) − 2x²f(y) + f(y²)', 17: 'Συναρτησιακές εξισώσεις: 17 κεφάλαια και 199 προβλήματα με λύσεις (pdf)', 18: 'Putnam 2008 A1: από f(x, y) + f(y, z) + f(z, x) = 0 στο g(x) − g(y)', 19: '📈 Ανάλυση: συναρτησιακή σχέση f(x + y)f(x − y) = (f(x) + f(y))² − 4x²f(y)', 20: 'Σημειώσεις για συναρτησιακές εξισώσεις: «The Quest for Functions»', 21: '📈 Ανάλυση: μη το ψάχνεις γιατί δεν υπάρχει [2]', 22: 'Ρητά και άρρητα σημεία: υπάρχει τέτοια μη γραμμική συνάρτηση;', 25: '🧮 Άλγεβρα: ο 23ος όρος της ακολουθίας f(0), f(f(0)), …', 26: '📈 Ανάλυση: συναρτησιακή σχέση f(x² + y²) = f(x²) + f(y²) + 2f(x)f(y)', 27: '📈 Ανάλυση: συναρτησιακή σχέση f(2f(x)) = f(x − f(y)) + f(x) + y', 28: 'Μη το ψάχνεις γιατί δεν υπάρχει: ασκήσεις μη ύπαρξης συνάρτησης', 29: 'Η έννοια της συνάρτησης (βίντεο)', 30: 'Υπερβολικές συναρτήσεις: sinh, cosh και tanh', 31: '📈 Ανάλυση: αν f(x) = 2ᵏˣ + 9 και f(3) : f(6) = 1 : 3, πόσο είναι το f(9) − f(3);', 32: '📈 Ανάλυση: γινόμενο g(r₁)⋯g(r₅) για τις ρίζες της x⁵ + 3x² + 27', 33: '📈 Ανάλυση: πόσο είναι το h(2√2) αν x − h(y) = h(h(y)) + xh(y) + h(x) − 1;', 34: 'Η έννοια της πραγματικής συνάρτησης (βίντεο)', 36: '📈 Ανάλυση: ελάχιστη τιμή της 2023/(a + 5 sin x + 12 cos x)', 37: 'Εναλλακτικές συνθέσεις των f(x) = x² και g(x) = x⁴', 38: '📈 Ανάλυση: η τιμή f(4) αν |½x² + ax + b| ≤ (x − 1)²', 40: '📈 Ανάλυση: αν f(x) = ax + b με f(f(0)) = 0 και f(f(f(4))) = 9, πόσο είναι το f⁴(10);', 41: '📈 Ανάλυση: πόσο είναι το g(f(5));', 42: 'Παράσταση αθροίσματος: το γράφημα της sin x + sin 2x + sin 3x', 43: 'Ποια είναι η μισή παράγωγος μιας συνάρτησης; Εισαγωγή στον κλασματικό λογισμό', 44: 'Εσθονική συναρτησιακή: f(f(x)) = f(x) + 1994x', 45: '📈 Ανάλυση: f(f(f(3/4))) = p/q για γραμμική συνάρτηση από το γράφημα', 46: '📈 Ανάλυση: πόσο είναι το g(2) για g(x) = h(h(h(h(x) + 2)));', 47: '📈 Ανάλυση: xyf(x)(f(y) − f(yf(x))) = 1, πόσο είναι το f(1/2022);', 48: '📈 Ανάλυση: άθροισμα τιμών της f(x) = 1/(3ˣ + √3)', 49: 'Συνάρτηση στο ℤ⁺ με f(mn) = n f(m) + m f(n)'}
D={0: 'Για κυρτή f και θετικά βάρη aᵢ: f(Σaᵢxᵢ/Σaᵢ) ≤ Σaᵢf(xᵢ)/Σaᵢ. Για n = 2 είναι η ιδιότητα της χορδής πάνω από τη γραφική παράσταση.', 1: 'Για f(x) = 4ˣ/25ˣ⁺¹ + 5ˣ/2ˣ⁺¹, αν f(1/(1 − log 4)) = m/n με m, n πρώτους μεταξύ τους, να βρεθεί το άθροισμα m + n.', 2: 'Βρείτε όλες τις f: ℤ → ℤ ώστε, για a + b + c = 0, f²(a) + f²(b) + f²(c) = 2f(a)f(b) + 2f(b)f(c) + 2f(c)f(a).', 3: 'Η f είναι δευτεροβάθμια με f(1) = 8 και f(8) = 1. Να βρεθεί η τιμή της παράστασης f(0) − f(1) + f(2) − ⋯ + f(8) − f(9).', 4: 'Η f ικανοποιεί f(x) + 2f(y) = 3f((x + 2y)/3) για κάθε x, y, με f(2) = 1 και f(5) = 7. Να βρεθεί η τιμή f(2022).', 6: 'Να βρεθούν όλες οι συναρτήσεις f: ℝ⁺ → ℝ που ικανοποιούν τη σχέση f((x + y)/2016) = (f(x) + f(y))/2015 για κάθε x, y ∈ ℝ⁺.', 7: 'Οι βασικοί κανόνες: παρονομαστής ≠ 0, υπόρριζο ≥ 0, για √(g/h) πρέπει g/h ≥ 0 και h ≠ 0, για ln g πρέπει g > 0. Με επτά περιπτώσεις.', 8: 'Τρεις ασκήσεις μη ύπαρξης: 1-1 f με f(x²) ≥ f²(x) + 1/4, f, g με f(g(x)) = x² και g(f(x)) = 2x, 1-1 f με f(2ˣ) + f(3ˣ) = 1.', 9: 'Από τα διαγράμματα δύο συναρτήσεων f και g, ποια σχέση τις συνδέει, π.χ. g(x − 2) = −f(x) ή g(x) = f(x + 2); Πολλαπλής επιλογής.', 10: 'Δύο συναρτησιακές εξισώσεις: f(x + f(x)f(y)) = f(x) + x f(y) και f(x) + f(y) − f(x + y) = xy για κάθε x, y ∈ ℝ.', 11: 'Από τη γραφική παράσταση της f(x) = logₐ(x + b) βρείτε τα a, b και υπολογίστε την τιμή f(2/3). Πολλαπλής επιλογής.', 12: 'Να βρεθούν οι συναρτήσεις f: ℝ → ℝ για τις οποίες ισχύει f(xy) = f((x² + y²)/2) + (x − y)² για κάθε x, y.', 15: 'Πώς λύνεται η εξίσωση 3ˣ + x = 30 με τη βοήθεια της συνάρτησης Lambert W, βήμα βήμα, σε θέμα μαθηματικής ολυμπιάδας.', 16: 'Να βρεθούν όλες οι f: ℝ → ℝ για τις οποίες ισχύει f(f(x) − f(y)) = f(f(x)) − 2x² f(y) + f(y²) για κάθε x, y ∈ ℝ.', 17: 'Ηλεκτρονική έκδοση 2007 με 17 κεφάλαια τεχνικών για συναρτησιακές εξισώσεις και 199 προβλήματα με λύσεις, σε μορφή PDF.', 18: 'Αν f: ℝ² → ℝ με f(x, y) + f(y, z) + f(z, x) = 0 για όλα τα x, y, z, δείξτε ότι υπάρχει g: ℝ → ℝ με f(x, y) = g(x) − g(y).', 19: 'Να βρεθούν όλες οι f: ℝ → ℝ για τις οποίες ισχύει f(x + y)f(x − y) = (f(x) + f(y))² − 4x² f(y) για κάθε x, y ∈ ℝ.', 20: 'Σημειώσεις για αρχάριους στις συναρτησιακές εξισώσεις (Stockholm University, 2005): τεχνικές για ℕ, ℚ και ℝ, προβλήματα με λύσεις και οι εξισώσεις της IMO.', 21: 'Τέσσερις ασκήσεις μη ύπαρξης, όπως f²(x²) + f(2ˣ) + 1 = 0, f(x)g(y) = x + y + 1 και |f(x) − f(y)| = 1 για κάθε x ≠ y.', 22: 'Υπάρχει μη γραμμική, παντού παραγωγίσιμη συνάρτηση που παίρνει ρητές τιμές στα ρητά σημεία και άρρητες τιμές στα άρρητα;', 25: 'Για f(x) = (2x − 1)/(x + 4), να βρεθεί ο 23ος όρος της ακολουθίας f(0), f(f(0)), f(f(f(0))), …', 26: 'Να βρεθούν όλες οι f: ℝ → ℝ για τις οποίες ισχύει f(x² + y²) = f(x²) + f(y²) + 2f(x)f(y) για κάθε x, y ∈ ℝ.', 27: 'Να βρεθούν όλες οι f: ℝ → ℝ για τις οποίες ισχύει f(2f(x)) = f(x − f(y)) + f(x) + y για κάθε x, y ∈ ℝ.', 28: 'Τέσσερις ασκήσεις μη ύπαρξης, όπως f(x¹⁰) = x¹¹, f(x) + f(1 − x) = x και f(x + y) + f(x − y) = x + y για κάθε x, y.', 29: 'Βίντεο που εξηγεί την έννοια της συνάρτησης: αντιστοίχιση κάθε στοιχείου του πεδίου ορισμού σε ένα μόνο στοιχείο.', 30: 'Οι ορισμοί sinh x = (eˣ − e⁻ˣ)/2, cosh x = (eˣ + e⁻ˣ)/2 και tanh x = sinh x / cosh x, σε ισοδύναμες μορφές, με τις γραφικές τους παραστάσεις.', 31: 'Για f(x) = 2ᵏˣ + 9, όπου k πραγματικός, ισχύει f(3) : f(6) = 1 : 3. Να βρεθεί η διαφορά f(9) − f(3).', 32: 'Η f(x) = x⁵ + 3x² + 27 έχει ρίζες r₁, …, r₅. Για g(x) = x² − 3, να βρεθεί το γινόμενο g(r₁)g(r₂)g(r₃)g(r₄)g(r₅).', 33: 'Η h: ℝ → ℝ ικανοποιεί x − h(y) = h(h(y)) + x h(y) + h(x) − 1 για κάθε x, y. Να βρεθεί η τιμή h(2√2).', 34: 'Βίντεο για την πραγματική συνάρτηση: πεδίο ορισμού, σύνολο τιμών και γραφική παράσταση.', 36: 'Αν a > 17 και η ελάχιστη τιμή της f(x) = 2023/(a + 5 sin x + 12 cos x) είναι 7, να βρεθεί η τιμή του a.', 37: 'Συνθέτουμε εναλλάξ τις f(x) = x² και g(x) = x⁴. Μετά από 50 εφαρμογές της f και 49 της g, το αποτέλεσμα είναι xⁿ. Πόσο είναι το n;', 38: 'Για f(x) = ½x² + ax + b με |f(x)| ≤ (x − 1)² για κάθε x, να βρεθεί η τιμή f(4).', 40: 'Για f(x) = ax + b με ακέραιους a, b ισχύουν f(f(0)) = 0 και f(f(f(4))) = 9. Να υπολογιστεί η τιμή f(f(f(f(10)))).', 41: 'Για f(x) = ax + b και g(x) = x² − x ισχύουν g(f(2)) = 2, g(f(3)) = 0 και g(f(4)) = 6. Να βρεθεί η τιμή g(f(5)).', 42: 'Από τις γραφικές παραστάσεις των y = sin x, sin 2x και sin 3x, ποιο είναι το γράφημα του αθροίσματός τους; Πολλαπλής επιλογής.', 43: 'Παραγώγιση και ολοκλήρωση πραγματικής και μιγαδικής τάξης, με παραδείγματα και τη λύση μιας ολοκληρωτικής εξίσωσης Volterra. Από τη Μαθηματική Επιθεώρηση.', 44: 'Για f με f(f(x)) = f(x) + 1994x: δείξτε ότι f(x) = 0 μόνο για x = 0 και βρείτε μια τέτοια συνάρτηση. Διαγωνισμός Εσθονίας 1994.', 45: 'Η f είναι γραμμική κατά τμήματα, όπως στο γράφημα. Αν f(f(f(3/4))) = p/q με p, q πρώτους μεταξύ τους, πόσο είναι το p + q;', 46: 'Για h(x) = ((1/x)/(x + 1))/(x + 3) και g(x) = h(h(h(h(x) + 2))), να βρεθεί η τιμή g(2).', 47: 'Η f: ℝ⁺ → ℝ⁺ ικανοποιεί xy f(x)(f(y) − f(y f(x))) = 1 για κάθε θετικό x, y. Να βρεθεί η τιμή f(1/2022).', 48: 'Για f(x) = 1/(3ˣ + √3) να υπολογιστεί η παράσταση √3 [f(−5) + f(−4) + ⋯ + f(6)]. Υπόδειξη: f(x) + f(1 − x).', 49: 'Με f(1) = 0, f(p) = 1 για πρώτους p και f(mn) = n f(m) + m f(n), βρείτε το f(2021) και το f(n) για n = 2²·3³·7⁷.'}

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
