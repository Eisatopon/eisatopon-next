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
