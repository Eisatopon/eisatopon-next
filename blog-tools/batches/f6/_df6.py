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
