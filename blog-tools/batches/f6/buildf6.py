"""f6: Συναρτήσεις 12/2023–5/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={17:'DUP νεότερο (2024-03-17) του #26 (2024-03-01): ίδια άσκηση f(f(n)/n²⁰²⁰) = n²⁰²¹ στο ℤ⁺'}
DRAFT={49:'Μόνο f(1)=5 και f(f(1))=177 χωρίς τη μορφή της f — το f(10) δεν προσδιορίζεται (π.χ. για γραμμική θα ήταν 392, αλλά η εκφώνηση δεν το λέει)',
 35:'f(f(x))+f(x)=f²(x), f μη σταθερή: η f(x)=x²−x δίνει f(3)=6, αλλά και η f με f(0)=0, f(x)=2 αλλιώς (μη σταθερή) ικανοποιεί τη σχέση με f(3)=2 — το f(3) δεν προσδιορίζεται',
 46:'f: ℝ⁻ → ℝ⁻ αλλά a, b, c μη αρνητικοί και ζητείται f(2019) — το 2019 δεν ανήκει στο πεδίο ορισμού· αντιφατική εκφώνηση, δεν διορθώνεται με βεβαιότητα',
 47:'x·f(x) + x·f(1/x) = x + 1 δίνει f(x)+f(1/x) = 1 + 1/x, ενώ με x → 1/x βγαίνει f(x)+f(1/x) = 1 + x· για x = 2: 3/2 = 3, άτοπο — δεν υπάρχει τέτοια συνάρτηση, η εκφώνηση είναι λάθος'}
DELS=dict(SKIP)
EXTDEL={'4173109420277790793':'f5#48 νεότερο διπλότυπο (2024-05-11) της f6#48 (2024-01-08): ίδια εικόνα South African NMO 2013 P4, x²g(x)=f(g(x))',
 '5716084752817435795':'f4#48 νεότερο διπλότυπο (2024-09-05) της f6#16 (2024-03-18): ίδιοι τύποι sinh, cosh, tanh σε εικόνα',
 '3062850466222777305':'f2#23 νεότερο διπλότυπο (2025-09-05) της f6#39 (2024-01-22): ίδια άσκηση f(x)=x²+12x+30, f⁵(x)=0'}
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
    return '\\('+s+'\\)'
DD2=lambda c:re.sub(r'\$([^$]*)\$',_g,re.sub(r'\$\$(.+?)\$\$',r'\\[\1\\]',c,flags=re.S))
def FIX(L):
    def f(c):
        for o,n in L:
            o=NSP(o);n=NSP(n);assert o in c,o[:70]; c=c.replace(o,n)
        return c
    return f
F30=FIX([('που καλούνται σύνολο ορισμού και σύνολο τιμών, κατά την οποία κάθε ένα στοιχείο του πεδίου ορισμού αντιστοιχίζεται σε ένα και μόνο στοιχείο του πεδίου τιμών. Αν είναι μια συνάρτηση από ένα σύνολο  σε ένα σύνολο, γράφουμε.',
          'που καλούνται σύνολο ορισμού και σύνολο αφίξεως, κατά την οποία κάθε στοιχείο του συνόλου ορισμού αντιστοιχίζεται σε ένα και μόνο στοιχείο του συνόλου αφίξεως. Αν \\(f\\) είναι μια συνάρτηση από ένα σύνολο \\(X\\) σε ένα σύνολο \\(Y\\), γράφουμε \\(f:X\\to Y\\).'),
  ('<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="https://www.lecturesbureau.gr/1/wp-content/uploads/2019/11/post-1985.jpg" alt="Τι είναι συνάρτηση;"/></div>',''),
  ('Ιστορικά η έννοια της συνάρτησης εισήχθη στα μαθηματικά από τον θεμελιωτή του διαφορικού και ολοκληρωτικού λογισμού Γερμανό μαθηματικό Γκότφριντ Βίλχελμ Λάιμπνιτς το 1694.',
   'Ιστορικά, ο όρος «συνάρτηση» (function) εμφανίζεται για πρώτη φορά σε κείμενο του Γερμανού μαθηματικού Γκότφριντ Βίλχελμ Λάιμπνιτς, θεμελιωτή του διαφορικού και ολοκληρωτικού λογισμού, το 1673 (πηγή: <a href="https://mathshistory.st-andrews.ac.uk/HistTopics/Functions/">MacTutor, The function concept</a>).'),
  ('<div style="text-align: justify;">Μια συνάρτηση που τον συνδέει με οποιοδήποτε από τα τέσσερα χρωματιστά διαμορφώνει το χρώμα του.</div>',''),
  ('ενώ το σύνολο των επιτρεπόμενων εξόδων ονομάζεται σύνολο τιμών.','ενώ το σύνολο των επιτρεπόμενων εξόδων ονομάζεται σύνολο αφίξεως· οι τιμές που πράγματι λαμβάνει η συνάρτηση αποτελούν το σύνολο τιμών της.'),
  ('και το συνόλου τιμών αποτελείται από τα πέντε χρώματα.','και το σύνολο αφίξεως αποτελείται από τα πέντε χρώματα, ενώ το σύνολο τιμών είναι μόνο τα τρία χρώματα που εμφανίζονται (κόκκινο, κίτρινο, πράσινο).'),
  ('και το σύνολο τιμών είναι το σύνολο των ακεραίων','και το σύνολο αφίξεως είναι το σύνολο των ακεραίων'),
  ('το σύνολο των φυσικών αριθμών ως σύνολο τιμών.','το σύνολο των φυσικών αριθμών ως σύνολο αφίξεως.'),
  ('<div style="text-align: justify;">Ο όρος εύρος μερικές φορές χρησιμοποιείται είτε για το σύνολο τιμών είτε για το σύνολο όλων των πραγματικών τιμών που έχει μια συνάρτηση. Για να αποφευχθεί η ασάφεια αυτό το άρθρο αποφεύγει τη χρήση του όρου.</div>',''),
  ('<div style="text-align: justify;">Για περισσότερες λεπτομέρειες σχετικά με αυτό το θέμα, δείτε το συμβολισμό συναρτήσεων.</div>',''),
  ('σύνολο ορισμού το \\(Χ\\) και σύνολο τιμών το $Y$','σύνολο ορισμού το \\(X\\) και σύνολο αφίξεως το \\(Y\\)'),
  ('$f:X –&gt; Y$','\\(f:X\\to Y\\)'),
  ('τα στοιχεία του Χ ονομάζονται όρισμα μιας συνάρτησης της $f$. Για κάθε όρισμα \\(Χ\\), το αντίστοιχο μοναδικό $y$ του συνόλου τιμών ονομάζεται η συνάρτηση τιμή στο \\(Χ\\)',
   'τα στοιχεία του \\(X\\) ονομάζονται ορίσματα της \\(f\\). Για κάθε όρισμα \\(x\\), το αντίστοιχο μοναδικό \\(y\\) του \\(Y\\) ονομάζεται τιμή της συνάρτησης στο \\(x\\)'),
  ('στο \\(Χ\\).</div>','στο \\(X\\).</div>'),('το \\(Χ\\) στο \\(Υ\\)','το \\(X\\) στο \\(Y\\)'),('έστω \\(Χ\\) το σύνολο','έστω \\(X\\) το σύνολο'),('στοιχείο στο \\(Υ\\)','στοιχείο στο \\(Y\\)'),('έστω Υ το σύνολο','έστω \\(Y\\) το σύνολο')])
def F30b(c):
    c,n=re.subn(r'<div style="text-align: center;"><a href="https://www\.lecturesbureau\.gr[^"]*"><img[^>]*/></a></div>','',c);assert n==1
    return F30(c)
L19=['f(x)=\\left||x|-\\tfrac12\\right|','g(x)=\\left||x|-\\tfrac14\\right|',None,'D:y=4g(f(\\sin(2\\pi x)))','D:x=4g(f(\\cos(3\\pi y)))']
P2='''<p style="text-align: justify;">Το <strong>πρόβλημα της ορειβασίας</strong> (mountain climbing problem) ζητά τις συνθήκες που πρέπει να ικανοποιούν δύο συναρτήσεις οι οποίες σχηματίζουν τις δύο πλαγιές ενός (δισδιάστατου) βουνού, ώστε δύο ορειβάτες να ξεκινούν από τη βάση στις δύο αντίθετες πλευρές και, συντονίζοντας τις κινήσεις τους, να φτάνουν στην κορυφή βρισκόμενοι <strong>πάντα στο ίδιο ύψος</strong>.</p>
<p style="text-align: justify;"><a href="https://en.wikipedia.org/wiki/Mountain_climbing_problem">Mountain climbing problem (Wikipedia)</a></p>'''
def F2(c):
    c,n=re.subn(r'<div style="text-align: justify;">In mathematics, the mountain climbing problem.*?</div><div style="text-align: justify;"><a href="https://en\.wikipedia\.org/wiki/Mountain_climbing_problem">Mountain climbing problem</a></div>',lambda m:P2,c,flags=re.S);assert n==1
    return c
PRE={30:F30b,19:SUBI(L19),2:F2,
 18:FIX([('$y=x^2−6x 11$','$y=x^2-6x+11$'),('$180∘$','$180^\\circ$'),('<a href="https://eisatopon.blogspot.com/2012/03/blog-post_3582.html">κ. Κώστα Δόρτσιου</a>','κ. Κώστα Δόρτσιου')]),
 23:FIX([('$[0, 2⇡]$','$[0, 2\\pi]$'),('$y = sin x + sin 2x + sin 3x$?','$y = sin x + sin 2x + sin 3x$;')])}
FIMG={}
TY={}
GL=[]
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
TITLE={0: '📈 Ανάλυση: συναρτησιακή σχέση με f(1/a) + f(1/b) − f(1/a + 1/b)', 1: '📈 Ανάλυση: αν f(x) = ax⁷ + bx³ + 2 και f(11) = 5, πόσο είναι το f(−11);', 2: 'Το πρόβλημα της ορειβασίας (mountain climbing problem)', 3: '📈 Ανάλυση: η καμπύλη ενός κρεμασμένου καλωδίου', 4: '📈 Ανάλυση: συναρτησιακή εξίσωση f(x)f(yf(x) − 1) = f(x²y) − f(x)', 5: '📈 Διεθνής Μαθηματική Ολυμπιάδα 2015, Πρόβλημα 5', 6: '📈 Ανάλυση: συναρτησιακή εξίσωση με x²⁰²⁴ f(1/x²⁰²³)', 7: '📈 Ανάλυση: f(xy) = f(x)f(3/y) + f(y)f(3/x) με f(1) = 1/2', 8: '📈 Ανάλυση: IMO 2019, Πρόβλημα 1', 9: 'Ο όρος «συνάρτηση»: Leibniz και Johann Bernoulli', 10: '🧮 Άλγεβρα: τετραπλή σύνθεση f(f(f(f(x)))) = 65539', 11: '🧮 Άλγεβρα: μπορεί η f(g(h(x))) = 0 να έχει ρίζες 1, 2, …, 8;', 12: '📈 Ανάλυση: βρείτε f: ℝ⁺ → ℝ⁺ με f(f(x)) = y f(y f(x))', 13: 'Η βηματική συνάρτηση του Heaviside', 14: '🧮 Άλγεβρα: υπάρχει ακέραιος m με f(m) = f(2000)f(2001);', 15: '📈 Ανάλυση: συναρτησιακή σχέση f(f(x) + y f(x²)) = x + x² f(y) στο ℤ', 16: 'Υπερβολικές συναρτήσεις: sinh, cosh, tanh', 18: '📈 Ανάλυση: η καμπύλη y = x² − 6x + 11 μετά από στροφή 180°', 19: '📈 Ανάλυση: πόσα σημεία τομής έχουν οι καμπύλες του AIME 2024;', 20: '📈 Δεκαπέντε παραβολές: βρείτε τους τύπους τους', 21: '📈 Ανάλυση: πόσο ζυγίζει ένα φύλλο χαρτιού;', 22: '📈 Ανάλυση: η συνάρτηση Digamma', 23: 'Το άθροισμα y = sin x + sin 2x + sin 3x: ποιο είναι το γράφημα;', 24: 'Το σύνολο ορισμού της συνάρτησης F(x) = xˣ', 25: 'Η συνάρτηση του Weierstrass: παντού συνεχής, πουθενά παραγωγίσιμη', 26: 'Συναρτήσεις στο ℤ⁺ με f(f(n)/n²⁰²⁰) = n²⁰²¹', 27: 'Αναζητείται τεταγμένη: σημείο M από τις y = x² και y = f(x)', 28: '📈 Ανάλυση: το drone και ο μέσος ρυθμός μεταβολής', 29: 'Περιττή συνάρτηση: συμμετρία ως προς την αρχή', 30: 'Τι είναι συνάρτηση;', 31: 'Συνημίτονο και ημίτονο από τμήματα στον μοναδιαίο κύκλο', 32: 'Όλες οι τριγωνομετρικές συναρτήσεις από τον μοναδιαίο κύκλο', 33: '📈 Ανάλυση: ο πίνακας Jacobi (Jacobian matrix)', 34: 'Η συνάρτηση y = ⌊t⌋, το ακέραιο μέρος', 36: 'Υπέροχο γράφημα της συνάρτησης f(x) = x sin(1/x)', 37: 'Η συνάρτηση y = sin(1/x)', 38: 'Πρόσθεση δύο συναρτήσεων γραφικά', 39: '🧮 Άλγεβρα: πέντε συνθέσεις, f(f(f(f(f(x))))) = 0 για f(x) = x² + 12x + 30', 40: 'Γραφήματα και περίοδοι των τριγωνομετρικών συναρτήσεων', 41: 'Όμορφες συμμετρίες: οι καμπύλες y = xⁿ και y = ⁿ√x', 42: 'Θετικά και αρνητικά μέρη του γραφήματος μιας συνάρτησης', 43: '📈 Ανάλυση: αν f(2ˣ) + x f(2⁻ˣ) = 1, πόσο είναι το f(2);', 44: '📈 Ανάλυση: η συνάρτηση sinc', 45: 'Mathematical Excalibur: γεννήτριες συναρτήσεις', 48: '🧮 Πολυώνυμα f, g με x²g(x) = f(g(x)) (Νότια Αφρική 2013)'}
D={0: 'Βρείτε όλες τις f: ℝ⁺ → ℝ⁺ με f(1/a) + f(1/b) − f(1/a + 1/b) = 1/(f(a) + f(b) + f(a + b)) για όλα τα θετικά a, b.', 1: 'Δίνεται f(x) = ax⁷ + bx³ + 2 με f(11) = 5. Να βρεθεί το f(−11), χρησιμοποιώντας ότι το ax⁷ + bx³ είναι περιττή συνάρτηση.', 2: 'Πότε δύο ορειβάτες, ξεκινώντας από τις δύο πλαγιές ενός βουνού, μπορούν να φτάσουν στην κορυφή μένοντας πάντα στο ίδιο ύψος; Το πρόβλημα της ορειβασίας.', 3: 'Να βρεθεί η εξίσωση της καμπύλης που σχηματίζει ένα καλώδιο κρεμασμένο ανάμεσα σε δύο σημεία στο ίδιο ύψος: η αλυσοειδής καμπύλη.', 4: 'Να βρεθούν όλες οι συναρτήσεις f: ℝ → ℝ για τις οποίες ισχύει f(x) f(y f(x) − 1) = f(x²y) − f(x) για κάθε x, y ∈ ℝ.', 5: 'Να βρεθούν όλες οι f: ℝ → ℝ με f(x + f(x + y)) + f(xy) = x + f(x + y) + y f(x) για όλους τους πραγματικούς x, y. IMO 2015, Πρόβλημα 5.', 6: 'Βρείτε όλες τις f: (0, +∞) → ℝ με f(x + y) = x²⁰²⁴ f(1/x²⁰²³) + y²⁰²⁴ f(1/y²⁰²³) για κάθε x, y > 0.', 7: 'Βρείτε όλες τις f: ℝ⁺ → ℝ με f(1) = 1/2 και f(xy) = f(x) f(3/y) + f(y) f(3/x) για κάθε θετικό x, y.', 8: 'Να βρεθούν όλες οι συναρτήσεις f: ℤ → ℤ με f(2a) + 2f(b) = f(f(a + b)) για όλους τους ακέραιους a, b. IMO 2019, Πρόβλημα 1.', 9: 'Η ιδέα της συνάρτησης εμφανίζεται σε επιστολή του Leibniz το 1673· αργότερα ο Johann Bernoulli υιοθέτησε τον όρο για εκφράσεις μιας μεταβλητής.', 10: 'Για f(x) = x² − 6x + 12 να λυθεί η εξίσωση f(f(f(f(x)))) = 65539. Υπόδειξη: f(x) = (x − 3)² + 3.', 11: 'Για τριώνυμα f, g, h, είναι δυνατόν η εξίσωση f(g(h(x))) = 0 να έχει ρίζες τους αριθμούς 1, 2, 3, 4, 5, 6, 7 και 8;', 12: 'Μαθηματική πρόκληση: να βρεθεί η συνάρτηση f: ℝ⁺ → ℝ⁺ που ικανοποιεί την f(f(x)) = y f(y f(x)).', 13: 'Η συνάρτηση Heaviside H(x): μηδέν για αρνητικά x και ένα για μη αρνητικά, στη συνεχή και τη διακριτή μορφή της, με τη γραφική παράσταση.', 14: 'Για f(x) = (x + a)(x + b) με ακέραιους a, b, να αποδειχθεί ότι υπάρχει ακέραιος m τέτοιος ώστε f(m) = f(2000)f(2001).', 15: 'Να βρεθούν όλες οι f: ℤ → ℤ για τις οποίες ισχύει f(f(x) + y f(x²)) = x + x² f(y) για όλους τους ακεραίους x, y.', 16: 'Οι ορισμοί sinh x = (eˣ − e⁻ˣ)/2, cosh x = (eˣ + e⁻ˣ)/2 και tanh x = sinh x / cosh x, σε ισοδύναμες μορφές και με τις γραφικές παραστάσεις τους.', 18: 'Η καμπύλη y = x² − 6x + 11 περιστρέφεται κατά 180° γύρω από την αρχή των αξόνων. Ποια είναι η εξίσωση της νέας καμπύλης; Με αρχείο GeoGebra.', 19: 'Με f(x) = ||x| − 1/2| και g(x) = ||x| − 1/4|, πόσα κοινά σημεία έχουν οι y = 4g(f(sin 2πx)) και x = 4g(f(cos 3πy)); AIME 2024.', 20: 'Η εικόνα δείχνει τα γραφήματα δεκαπέντε συναρτήσεων, ανάμεσά τους οι y = x² και y = −(x − 4)². Βρείτε τους τύπους των υπόλοιπων.', 21: 'Το γράφημα δείχνει πώς το βάρος ενός γράμματος, μαζί με τον φάκελο, μεταβάλλεται με το πλήθος των φύλλων. Ποιο είναι το βάρος ενός φύλλου;', 22: 'Η συνάρτηση Digamma ψ(z) είναι η λογαριθμική παράγωγος της συνάρτησης Γάμμα: ψ(z) = Γ′(z)/Γ(z), με ψ(z + 1) = (d/dz) ln z!.', 23: 'Από τις γραφικές παραστάσεις των y = sin x, sin 2x και sin 3x στο [0, 2π], ποιο είναι το γράφημα του αθροίσματός τους; Πολλαπλής επιλογής.', 24: 'Πότε ορίζεται η xˣ στους πραγματικούς: για x > 0 και για τους αρνητικούς ακεραίους, άρα σύνολο ορισμού το (0, +∞) ∪ {−1, −2, −3, …}.', 25: 'Γράφημα της συνάρτησης f(x) = Σ sin(πk²x)/(πk²), που είναι παντού συνεχής αλλά μη παραγωγίσιμη σε άπειρα σημεία.', 26: 'Να βρεθούν όλες οι συναρτήσεις f: ℤ⁺ → ℤ⁺ για τις οποίες ισχύει f(f(n)/n²⁰²⁰) = n²⁰²¹ για κάθε θετικό ακέραιο n.', 27: 'Από τις γραφικές παραστάσεις των y = x² και y = f(x), αν η τετμημένη του N είναι a, ποια είναι η τεταγμένη του σημείου M; Πολλαπλής επιλογής.', 28: 'Μεταξύ 3ου και 18ου δευτερολέπτου το drone ανέβηκε κατά μέσο όρο 24 μέτρα. Ποια μαθηματική έκφραση το περιγράφει; Από διαγωνισμό στην Τουρκία.', 29: 'Η γραφική παράσταση μιας περιττής συνάρτησης, f(−x) = −f(x), είναι συμμετρική ως προς την αρχή των αξόνων.', 30: 'Ορισμός της συνάρτησης ως αντιστοίχισης από σύνολο ορισμού σε σύνολο αφίξεως, η διαφορά από το σύνολο τιμών, παραδείγματα και ο συμβολισμός f: X → Y.', 31: 'Οπτικοποίηση και κινούμενη εφαρμογή: πώς οι γραφικές παραστάσεις του συνημιτόνου και του ημιτόνου γεννιούνται από τμήματα του μοναδιαίου κύκλου.', 32: 'Οπτικοποίηση των sin, cos, tan, cot, sec και csc ως μήκη τμημάτων πάνω στον μοναδιαίο κύκλο και των γραφικών παραστάσεών τους.', 33: 'Ο πίνακας Jacobi μιας συνάρτησης f: ℝⁿ → ℝᵐ με πρώτες μερικές παραγώγους: J = [∂fᵢ/∂xⱼ], ο πίνακας των μερικών παραγώγων των συνιστωσών.', 34: 'Η γραφική παράσταση της συνάρτησης μεγίστου ακεραίου y = ⌊t⌋ βρίσκεται ανάμεσα στις ευθείες y = t − 1 και y = t.', 36: 'Η γραφική παράσταση της f(x) = x sin(1/x) ταλαντεύεται όλο και πιο γρήγορα κοντά στο μηδέν, εγκλωβισμένη ανάμεσα στις y = |x| και y = −|x|.', 37: 'Η y = sin(1/x) δεν έχει ούτε δεξί ούτε αριστερό όριο καθώς το x τείνει στο μηδέν: ταλαντεύεται άπειρες φορές ανάμεσα στο −1 και το 1.', 38: 'Πώς σχεδιάζουμε την y = (f + g)(x) από τις γραφικές παραστάσεις των f και g: σε κάθε x προσθέτουμε τα ύψη f(a) και g(a).', 39: 'Για f(x) = x² + 12x + 30 βρείτε όλους τους πραγματικούς x με f(f(f(f(f(x))))) = 0. Υπόδειξη: f(x) = (x + 6)² − 6.', 40: 'Οι γραφικές παραστάσεις των sin, cos, tan, csc, sec και cot με τις περιόδους τους: 2π για τις sin, cos, csc, sec και π για τις tan, cot.', 41: 'Οι γραφικές παραστάσεις των y = xⁿ και y = ⁿ√x στο [0, 1] για διάφορα n: συμμετρικές ως προς τη διχοτόμο y = x.', 42: 'Πού η γραφική παράσταση μιας συνάρτησης βρίσκεται πάνω από τον άξονα x (θετικές τιμές) και πού κάτω από αυτόν (αρνητικές τιμές).', 43: 'Η f ικανοποιεί f(2ˣ) + x f(2⁻ˣ) = 1 για κάθε x. Να βρεθεί η τιμή f(2). Μαθηματική Ολυμπιάδα Νότιας Αφρικής 2008.', 44: 'Η sinc(x) = sin x / x και η κανονικοποιημένη sinc(πx) = sin(πx)/(πx), με ολοκληρώματα π και 1 αντίστοιχα στο ℝ, και οι γραφικές τους παραστάσεις.', 45: 'Άρθρο του περιοδικού Mathematical Excalibur για τις γεννήτριες συναρτήσεις στη συνδυαστική, με παραδείγματα και λύσεις.', 48: 'Να βρεθούν όλα τα ζεύγη πολυωνύμων f και g με πραγματικούς συντελεστές ώστε x²g(x) = f(g(x)). Εθνική Ολυμπιάδα Νότιας Αφρικής 2013, Πρόβλημα 4.'}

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
