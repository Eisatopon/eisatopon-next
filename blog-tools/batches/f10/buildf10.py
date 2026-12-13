"""f10: Συναρτήσεις 8/2011–6/2012. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={7:'Οι τέσσερις εικόνες-απαντήσεις (A–Δ) φορτώνονται από το aplusclick.com που δεν απαντά — χωρίς αυτές η ερώτηση δεν έχει νόημα',
 8:'Κύριος σύνδεσμος (box.com, το PDF «Πραγματικές συναρτήσεις: χρήσιμες επισημάνσεις») δίνει 403/Cloudflare — δεν επαληθεύεται',
 19:'Όλοι οι σύνδεσμοι PDF του math-cy.com δίνουν 403 — δεν επαληθεύονται'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'4280975427290867866':'f3#25 νεότερο διπλότυπο (2025-05-14) της f10#11 (2012-04-22): ίδια άσκηση f(x)=f(2x)=f(1−x) ⇒ f περιοδική'}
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
def IMGTEX(L):
    def f(c):
        it=iter(range(len(L)))
        def r(m):
            i=next(it)
            if L[i] is None: return m.group(0)
            return '<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\['+L[i]+'\\]</div>'
        n=re.sub(r'<a [^>]*>\s*<img[^>]*>\s*</a>|<img[^>]*>',r,c)
        assert next(it,None) is None,len(L)
        return n
    return f
P11=('<div style="text-align: justify;">Έστω συνάρτηση \\(f:\\mathbb{R}\\to\\mathbb{R}\\), για την οποία ισχύει</div>\n'
 '<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\[f(x)=f(2x)=f(1-x)\\]</div>\n'
 '<div style="text-align: justify;">για κάθε \\(x\\in\\mathbb{R}\\). Να αποδειχθεί ότι η \\(f\\) είναι περιοδική.</div>\n'
 '<div style="text-align: right;">Polish Mathematical Olympiad 2002, Problem 1</div>\n')
TY={
 3:[('$f:Ζ^+\\to{Z^+}$','$f:\\mathbb{Z}^+\\to\\mathbb{Z}^+$')],
 5:[('$f : Z^+$$\\rightarrow$$Z^+$','$f : \\mathbb{Z}^+\\rightarrow\\mathbb{Z}^+$'),('+......+','+\\cdots+')],
 6:[('$f : Z^+$$\\rightarrow$$Z^+$','$f : \\mathbb{Z}^+\\rightarrow\\mathbb{Z}^+$'),('1 + 1f(1) + 2f(2) + . . . + nf(n)','1 + f(1) + 2f(2) + \\cdots + nf(n)')],
 9:[('$ f : R → R&nbsp;$','$ f : \\mathbb{R} \\to \\mathbb{R}$'),('για κάθε x, y.','για κάθε \\(x, y\\in\\mathbb{R}\\).')],
 10:[('$ f : N^* → N^*$','$ f : \\mathbb{N}^* \\to \\mathbb{N}^*$'),('για κάθε n.','για κάθε \\(n\\in\\mathbb{N}^*\\).')],
 11:[(re.compile(r'(<article[^>]*>\n)'),'\\1'+P11)],
 12:[('Αrgentina','Argentina')],
 15:[('Nα βρεθούν οι συναρτήσεις f: R → R,','Nα βρεθούν οι συναρτήσεις \\(f:\\mathbb{R}\\to\\mathbb{R}\\),'),(re.compile(r'(?:&nbsp; ?)+\(</span>.*?<sup[^>]*>2</sup><span[^>]*>\)</span>',re.S),'\\[(x-y)f(x+y)-(x+y)f(x-y)=4xy(x^2-y^2)\\]</span>'),('για όλους του πραγματικούς αριθμούς x, y','για όλους τους πραγματικούς αριθμούς \\(x, y\\)')],
 16:[(re.compile(r'Δίνεται συνάρτηση f&nbsp;:<span style="background-color: #ffe599;">.*?,&nbsp;με f\(1\) =</span> 1 και',re.S),'Δίνεται συνάρτηση \\(f:\\mathbb{Z}^+\\to\\mathbb{Z}^+\\), με \\(f(1)=1\\) και'),('ώστε f (n) = 1.000.000.','ώστε \\(f(n)=1.000.000\\).'),('ώστε f (n) = 2.000.000.','ώστε \\(f(n)=2.000.000\\).')],
 17:[('συναρτήσεις f : R → R,','συναρτήσεις \\(f:\\mathbb{R}\\to\\mathbb{R}\\),'),('[f(x) + f(y)][f(u) + f(v)] =&nbsp;f(xu − yv) + f(xv + yu)&nbsp;','\\[[f(x)+f(y)][f(u)+f(v)]=f(xu-yv)+f(xv+yu)\\]'),('για κάθε x, y, u, v.','για κάθε \\(x, y, u, v\\in\\mathbb{R}\\).')],
 18:[('συναρτήσεις f : R → R,','συναρτήσεις \\(f:\\mathbb{R}\\to\\mathbb{R}\\),'),('f(x+y)+f(y+z)+f(z+x) ≥ 3f(x+2y+3z)','\\[f(x+y)+f(y+z)+f(z+x)\\ge 3f(x+2y+3z)\\]'),('για κάθε x, y, z.','για κάθε \\(x, y, z\\in\\mathbb{R}\\).')],
 21:[('f(x)f(y) = f(x + y) + xy&nbsp;','\\[f(x)f(y)=f(x+y)+xy\\]'),('αριθμούς&nbsp;x και y.','αριθμούς \\(x\\) και \\(y\\).')],
 23:[('το κόβουμε κάθετα και το το ξεδιπλώνουμε','το κόβουμε κάθετα και το ξεδιπλώνουμε'),('παρακάνω','παρακάτω')],
 25:[('Να βρεθεί η τιμή (f(f(...(f(2011))...)))^2011, το f επαναλαμβάνεται 2010 φορές.','Να βρεθεί η τιμή \\((f(f(\\cdots f(2011)\\cdots)))^{2011}\\), όπου η \\(f\\) επαναλαμβάνεται 2010 φορές.')],
}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(DD2(DSTRIP(c)))) if f else (lambda c:DD2(DSTRIP(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={9:IMGTEX(['f(y+f(x))=f(x)f(y)+f(f(x))+f(y)-xy',None]),
 10:IMGTEX(['f(n+1)>\\frac{f(n)+f(f(n))}{2}',None]),
 16:IMGTEX(['f(n)=\\begin{cases}f(n-1)+n, & \\text{αν } f(n-1)\\le n\\\\ f(n-1)-n, & \\text{αν } f(n-1)>n\\end{cases}',None]),
 25:IMGTEX(['f(x)=\\frac{1}{\\sqrt[2011]{1-x^{2011}}}'])}
PRE={k:_comp(PRE.get(k)) for k in range(26)}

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
TITLE={0: '📈 Ανάλυση: σε έναν τέλειο κόσμο', 1: '📈 Ανάλυση: y = sun(x)', 2: '🧮 Άλγεβρα: η γραφική παράσταση της y = sin 6x + 2', 3: '📈 Ανάλυση: γνησίως αύξουσα f με f(f(n)) = 3n, πόσο είναι το f(955);', 4: '📈 Ανάλυση: συντεταγμένες σημείων πάνω σε γράφημα', 5: '📈 Ανάλυση: τηλεσκοπικό άθροισμα 1/(f(k)f(k+1)) στους θετικούς ακέραιους', 6: '📈 Ανάλυση: f(n + 1) = 1 + f(1) + 2f(2) + ⋯ + nf(n)', 9: '📈 Ανάλυση: f(y + f(x)) = f(x)f(y) + f(f(x)) + f(y) − xy', 10: '📈 Ανάλυση: f(n + 1) > (f(n) + f(f(n)))/2 στους φυσικούς', 11: '📈 Ανάλυση: f(x) = f(2x) = f(1 − x) ⇒ η f είναι περιοδική', 12: '📈 Ανάλυση: f(x + xy + f(y)) = (f(x) + 1/2)(f(y) + 1/2)', 13: '📈 Ανάλυση: f(xy) ≤ (f(x) + f(y))/2', 14: '🧮 Οι γραφικές παραστάσεις των έξι τριγωνομετρικών συναρτήσεων', 15: '📈 Ανάλυση: (x − y)f(x + y) − (x + y)f(x − y) = 4xy(x² − y²)', 16: '📈 Ανάλυση: συνάρτηση θετικών ακεραίων που ανεβαίνει και κατεβαίνει', 17: '📈 Ανάλυση: [f(x) + f(y)][f(u) + f(v)] = f(xu − yv) + f(xv + yu)', 18: '📈 Ανάλυση: f(x+y) + f(y+z) + f(z+x) ≥ 3f(x+2y+3z)', 20: '📈 Ανάλυση: σχεδιάζοντας με το GeoGebra', 21: '📈 Ανάλυση: f(x)f(y) = f(x + y) + xy', 22: 'Η ζήτα του Riemann στο μιγαδικό επίπεδο: τι δείχνει η καμπύλη;', 23: '📈 Ανάλυση: κομμένος κύλινδρος και η γραμμή στην κορυφή του χαρτιού', 24: 'Τα Θεμέλια των Μαθηματικών (σημειώσεις ΜΕΜ 103)', 25: '📈 Ανάλυση: 2010 επαναλήψεις της f(x) = 1/(1 − x²⁰¹¹)^(1/2011)'}
D={0: 'Σε έναν τέλειο κόσμο κάθε συνάρτηση θα ήταν συνεχής: το όριο της f(x) όταν x → c θα ήταν πάντα ίσο με f(c). Μαθηματικό χιούμορ.', 1: 'Η «συνάρτηση ήλιος»: μια σειρά από φωτογραφίες του ήλιου πάνω από τη θάλασσα σχηματίζει τη γραφική παράσταση της y = sun(x). Μαθηματικό χιούμορ.', 2: 'Ένα κινούμενο σχέδιο με τη γραφική παράσταση της y = sin 6x + 2 στο διάστημα [−π, π]: περίοδος π/3 και τιμές από 1 έως 3.', 3: 'Η f: ℤ⁺ → ℤ⁺ είναι γνησίως αύξουσα και ικανοποιεί f(f(n)) = 3n για κάθε θετικό ακέραιο n. Να βρεθεί η τιμή f(955).', 4: 'Ποιες είναι οι συντεταγμένες των σημείων A έως H πάνω στο γράφημα; Ποια είναι η τιμή του y όταν x = −12 και όταν x = 16;', 5: 'Βρείτε όλες τις f: ℤ⁺ → ℤ⁺ με f(1) = 1 και 1/(f(1)f(2)) + … + 1/(f(n)f(n+1)) = f(n)/(f(n) + 1) για κάθε θετικό ακέραιο n.', 6: 'Βρείτε όλες τις f: ℤ⁺ → ℤ⁺ με f(2) = 2 και f(n + 1) = 1 + f(1) + 2f(2) + ⋯ + nf(n) για κάθε θετικό ακέραιο n.', 9: 'Βρείτε όλες τις συναρτήσεις f: ℝ → ℝ με f(y + f(x)) = f(x)f(y) + f(f(x)) + f(y) − xy για κάθε πραγματικό x, y.', 10: 'Βρείτε όλες τις συναρτήσεις f: ℕ* → ℕ* με f(n + 1) > (f(n) + f(f(n)))/2 για κάθε θετικό ακέραιο n.', 11: 'Αν f: ℝ → ℝ με f(x) = f(2x) = f(1 − x) για κάθε x, αποδείξτε ότι η f είναι περιοδική. Πολωνική Ολυμπιάδα 2002, Πρόβλημα 1.', 12: 'Βρείτε όλες τις f: ℝ → ℝ με f(x + xy + f(y)) = (f(x) + 1/2)(f(y) + 1/2) για κάθε x, y. Αργεντινή TST 2010.', 13: 'Βρείτε όλες τις συναρτήσεις f: ℝ → ℝ με f(xy) ≤ ½[f(x) + f(y)] για κάθε πραγματικό x, y. Διαγωνισμός Niels Henrik Abel 2011.', 14: 'Οι γραφικές παραστάσεις των sin, cos, tan, cot, sec και csc σε ένα κοινό σύστημα αξόνων, για σύγκριση περιόδων, ριζών και ασυμπτώτων.', 15: 'Βρείτε όλες τις f: ℝ → ℝ με (x − y)f(x + y) − (x + y)f(x − y) = 4xy(x² − y²) για κάθε πραγματικό x, y. Πολωνική Ολυμπιάδα.', 16: 'Με f(1) = 1, f(n) = f(n−1) + n αν f(n−1) ≤ n, αλλιώς f(n−1) − n. Βρείτε το μικρότερο n με f(n) = 1.000.000 και με f(n) = 2.000.000.', 17: 'Βρείτε όλες τις f: ℝ → ℝ με [f(x) + f(y)][f(u) + f(v)] = f(xu − yv) + f(xv + yu) για κάθε x, y, u, v. IMO 2002, Πρόβλημα 5.', 18: 'Βρείτε όλες τις συναρτήσεις f: ℝ → ℝ με f(x + y) + f(y + z) + f(z + x) ≥ 3f(x + 2y + 3z) για κάθε πραγματικό x, y, z.', 20: 'Ομπρέλα, γυαλιά, ψάρι, πιόνι σκακιού και βάτραχος σχεδιασμένα με γραφικές παραστάσεις συναρτήσεων στο GeoGebra.', 21: 'Βρείτε όλες τις συναρτήσεις f: ℝ → ℝ που ικανοποιούν την ισότητα f(x)f(y) = f(x + y) + xy για κάθε πραγματικό x και y.', 22: 'Η καμπύλη των τιμών ζ(1/2 + it) στο μιγαδικό επίπεδο: πραγματικό και φανταστικό μέρος και τα μηδενικά πάνω στην κρίσιμη ευθεία.', 23: 'Κόβουμε χάρτινο κύλινδρο διαμέτρου 1 υπό γωνία 45° και τον ξεδιπλώνουμε. Ποια συνάρτηση περιγράφει η γραμμή στην κορυφή του χαρτιού;', 24: 'Οι σημειώσεις του μαθήματος ΜΕΜ 103 «Θεμέλια των Μαθηματικών» του Τμήματος Μαθηματικών του Πανεπιστημίου Κρήτης, σε αρχείο PDF.', 25: 'Για f(x) = 1/(1 − x²⁰¹¹)^(1/2011) να βρεθεί η τιμή (f(f(⋯f(2011)⋯)))²⁰¹¹, με την f να επαναλαμβάνεται 2010 φορές. Τουρνουά MIT–Harvard.'}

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
