SKIP={}
DRAFT={8:'USAMO 2018 P2: η εκφώνηση υπάρχει μόνο σε εικόνα και είναι ελλιπής («f : R₊ –», λείπει το σύνολο τιμών)· η πηγή (AoPS) δεν ανοίγει (403), οπότε δεν συμπληρώνεται από μνήμης. Η εικόνα δείχνει και πορτρέτο προσώπου.',
 43:'f¹(x)=(x−1)²: f(2)=1, f(1)=0, f(0)=1, … άρα |f⁷(2)| = 1, που δεν υπάρχει στις επιλογές 6, 8, 12, 18, 24 — λάθος εκφώνηση ή επιλογές'}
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
def FIX(L):
    def f(c):
        for o,n in L:
            o=NSP(o);n=NSP(n);assert o in c,o[:70]; c=c.replace(o,n)
        return c
    return f
GS=RX(r'<a data-preview="" href="https://www\.google\.com/search\?[^"]*" target="_blank">(.*?)</a>',r'\1')
P37=[('<h3 >📏 <strong >Όταν ο Μπερνούλι Όρισε τη Συνάρτηση (1698)</strong></h3>','<h3 >📏 <strong >Πώς γεννήθηκε η λέξη «συνάρτηση»: Leibniz και Johann Bernoulli</strong></h3>'),
 ('alt="📏 Όταν ο Μπερνούλι Όρισε τη Συνάρτηση (1698)"','alt="Πορτρέτο μαθηματικού της οικογένειας Bernoulli"'),
 ('📜 Το <strong >1698</strong>, ο <strong >Johann Bernoulli</strong> κάνει κάτι που σήμερα θεωρούμε αυτονόητο, αλλά τότε ήταν επαναστατικό:','📜 Το <strong >1698</strong>, ο <strong >Johann Bernoulli</strong>, σε εργασία του για τα ισοπεριμετρικά προβλήματα, γράφει για «συναρτήσεις των τεταγμένων»:'),
 ('Ορίζει με σαφήνεια τον όρο <strong >«συνάρτηση»</strong> – μια σχέση μεταξύ μεταβλητών, όπου κάθε τιμή της ανεξάρτητης μεταβλητής αντιστοιχεί σε μία μόνο τιμή της εξαρτημένης.','Ο Leibniz του απαντά ότι χαίρεται που χρησιμοποιεί τον όρο <strong >«συνάρτηση»</strong> με τη δική του έννοια. Ήδη το 1694, σε επιστολή προς τον Leibniz, ο Bernoulli είχε περιγράψει τη συνάρτηση ως «ποσότητα σχηματισμένη με κάποιον τρόπο από απροσδιόριστες και σταθερές ποσότητες».'),
 ('Ήταν ο <strong >Gottfried Wilhelm Leibniz</strong>, μερικά χρόνια νωρίτερα, που χρησιμοποίησε για πρώτη φορά τη λέξη <strong >«function»</strong> (στα Λατινικά <em >functio</em>) για να περιγράψει διάφορα μεγέθη που εξαρτώνται από άλλη μεταβλητή.','Ήταν ο <strong >Gottfried Wilhelm Leibniz</strong>, το 1673, που χρησιμοποίησε πρώτος τη λέξη <strong >«function»</strong> (στα Λατινικά <em >functio</em>) — αρχικά με τη συνηθισμένη, μη μαθηματική σημασία, για γραμμές που «επιτελούν κάποια λειτουργία» σε ένα σχήμα.'),
 ('Αλλά ήταν ο <strong >Johann Bernoulli</strong> που έδωσε τον πρώτο <strong >σαφή ορισμό</strong> και την καθιέρωσε ως θεμελιώδη μαθηματική έννοια.','Η σημερινή ιδέα —κάθε τιμή της ανεξάρτητης μεταβλητής αντιστοιχεί σε μία μόνο τιμή— ήρθε πολύ αργότερα: ο Euler το 1755 έδωσε έναν πραγματικά σύγχρονο ορισμό.'),
 ('Η απλή αυτή έκφραση δεν υπήρχε πριν από το τέλος του 17ου αιώνα — και σήμερα αποτελεί','Η ιδέα αυτή σήμερα αποτελεί'),
 ('Περισσότερα για αυτή την ιστορική στιγμή μπορείτε να βρείτε στο <a class="cursor-pointer" rel="noopener" target="_new">MathDL (Mathematical Digital Library)</a>, καθώς και σε έργα που καταγράφουν την ιστορία του λογισμού.','J. J. O\'Connor, E. F. Robertson, <a href="https://mathshistory.st-andrews.ac.uk/HistTopics/Functions/" rel="noopener" target="_blank">The function concept</a>, MacTutor History of Mathematics (2005).'),
 ('<h3 >🧠 Πριν από αυτό;<span><!--more--></span></h3>','<h3 >🧠 Πριν από αυτό;</h3>')]

def SPANS(c,cls):
    out=[];i=0
    while True:
        i=c.find('<span class="%s"'%cls,i)
        if i<0: break
        d=0;j=i
        for m in re.finditer(r'<span\b|</span>',c[i:]):
            d+=1 if m.group(0)!='</span>' else -1
            if d==0: j=i+m.end();break
        out.append(c[i:j]);i=j
    return out
MI47=['\\zeta(s)','s=\\tfrac12+it','t','\\operatorname{Re}(s)=\\tfrac12','\\zeta(\\tfrac12+it)','t','t','\\zeta(\\tfrac12+it)','(x,y)','x=\\operatorname{Re}(\\zeta(\\tfrac12+it))','y=\\operatorname{Im}(\\zeta(\\tfrac12+it))','t','\\zeta(\\tfrac12+it)=0','\\operatorname{Re}(s)=\\tfrac12','\\zeta(s)','s']
def F47(c):
    S=SPANS(c,'math-inline');assert len(S)==len(MI47),len(S)
    for sp,t in zip(S,MI47): c=c.replace(sp,'\\('+t+'\\)',1)
    return c
def F35(c):
    c=c.replace('<span class="katex" style="text-align: left;">','<span class="katex">');c=KX(c);assert 'katex' not in c;return c
PRE={42:CH(RX(r'\$\$(.+?)\$\$',r'\\[\1\\]'),FIX([('ττης','της')])),35:F35,5:FIX([('\\(D_{f} = (0; \\infty)\\)','\\(D_{f} = (0, +\\infty)\\)'),('\\(D_{f} = (2; \\infty)\\)','\\(D_{f} = (2, +\\infty)\\)'),('\\(D_{f} = (-2; \\infty)\\)','\\(D_{f} = (-2, +\\infty)\\)'),('\\(ZW_{f} = \\langle 0; \\infty )\\)','\\(f(D_f) = [0, +\\infty)\\)')]),
 14:FIX([('\\[(\\frac{1}{2})!=\\sqrt{\\pi }\\]','\\[(-\\tfrac{1}{2})!=\\Gamma(\\tfrac{1}{2})=\\sqrt{\\pi },\\qquad (\\tfrac{1}{2})!=\\Gamma(\\tfrac{3}{2})=\\tfrac{1}{2}\\sqrt{\\pi }\\]'),('<p>Άρα:</p>','<p>Επειδή \\(x!=\\Gamma(x+1)\\), έχουμε:</p>')]),
 28:FIX([('Η απόδειξη βασίζεται στο ότι οι ρητοί αριθμοί είναι <strong>κλειστοί</strong> και <strong>αριθμήσιμοι</strong>, κάτι που δεν αφήνει περιθώρια για άλλες λύσεις.','Η απόδειξη βασίζεται στη σχέση \\(f(nx)=nf(x)\\) για ακέραιο \\(n\\) (προκύπτει από την εξίσωση με επαγωγή), από την οποία \\(f(m/n)=\\tfrac{m}{n}f(1)\\): άρα \\(a=f(1)\\).'),
   ('\\[f(x)=ax,\\,a\\in Q\\]','\\[f(x)=ax,\\,a\\in \\mathbb{Q}\\]')]),
 29:FIX([('<strong>2. Στην Ομάδα των Μιγαδικών με Μέτρο 1</strong>','<strong>2. Στην ομάδα των n-οστών ριζών της μονάδας</strong>'),
   ('Στη δομή \\(S = \\{ z \\in \\mathbb{C} : |z| = 1 \\}\\), δηλαδή στο <strong>μοναδιαίο κύκλο</strong>, η απεικόνιση:','Στη δομή \\(S = \\{ z \\in \\mathbb{C} : z^n = 1 \\}\\), δηλαδή στις <strong>n-οστές ρίζες της μονάδας</strong> (n σημεία πάνω στον μοναδιαίο κύκλο), με πράξη τον πολλαπλασιασμό, η απεικόνιση:'),
   ('είναι αυτομορφισμός. Στην περίπτωση αυτή, η απεικόνιση «στρέφει» τα σημεία πάνω στον κύκλο.','είναι αυτομορφισμός: διατηρεί το γινόμενο, \\((zw)^k=z^kw^k\\), και μεταθέτει τις n ρίζες μεταξύ τους.'),
   ('δεν «χαλάσουν»','δεν «χαλάνε»')]),
 33:RX(r'\n<p><strong>Λεζάντα εικόνας \(πρότεινε στη σελίδα σου\):</strong>.*?</p>\n<p><strong>Alt-text \(προσβασιμότητα\):</strong>.*?</p>',''),
 37:CH(GS,FIX(P37)),
 39:FIX([('Μέσα στην περιοχή που ορίζεται από την παραβολή και τον άξονα x (ή γενικότερα','Στο εσωτερικό της παραβολής (στην περιοχή \\(y\\ge x^2\\)')]),
 40:RX(r'(<article[^>]*>\n)',r'\1<p style="text-align: justify;margin:0 0 6px;">Η συνάρτηση \\(f\\) ικανοποιεί \\(f(x+y)=f(x)+f(y)+xy\\) για κάθε \\(x,y\\) και \\(f(4)=10\\). Να βρεθεί το \\(f(2023)\\).</p>\n',flags=0),
 45:FIX([('Ο μάλθους','Ο Μάλθους')]),
 46:FIX([('📍 Σε μια από τις χρονιές, δόθηκε η παρακάτω ερώτηση μαθηματικών.&nbsp;Ήταν τόσο δύσκολη, που <strong>κανένας υποψήφιος δεν την απάντησε σωστά</strong>!','📍 Το παρακάτω πρόβλημα κυκλοφορεί ως θέμα του Gaokao και θεωρείται ιδιαίτερα δύσκολο.')]),
 47:CH(F47,FIX([('Στην εικόνα βλέπουμε είναι μια','Στην εικόνα βλέπουμε μια'),('θα περνούσε από την αρχή','περνά από την αρχή')]))}
FIMG={}
TY={}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
NSP=lambda c:re.sub(r'(<[a-z][^<>]*?) +(/?)>',r'\1\2>',c)
DSTRIP=lambda c:NSP(re.sub(r' ?data-(end|start|section-id)="[^"]*"','',c))
def _comp(f):
    f=(lambda c,f=f:f(DSTRIP(c))) if f else DSTRIP
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c)))))))) if f else (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(c)))))))
PRE={k:_comp(PRE.get(k)) for k in range(50)}
