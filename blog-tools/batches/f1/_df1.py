SKIP={47:'DUP νεότερο (2025-12-16) του #49 (2025-12-03): ίδιο δίγλωσσο κείμενο «Επανάληψη Γραμμικής Συνάρτησης F(x)=ax+b»'}
DRAFT={36:'Math Marathon #4: λάθος απαντήσεις (P(x²+1)=P(x)²+1 έχει και τη λύση x²+1· Πρόβλημα 6 με y=0 εκτός πεδίου ℝ⁺· Πρόβλημα 5 ελλιπές) και σημειώσεις «διόρθωσης» μέσα στο κείμενο',
 37:'Math Marathon #2: η «πλήρης λύση» D\'Alembert δεν στέκει (η f(a)=cos c δεν καθορίζει τη λύση — π.χ. cos(5πx/3) έχει επίσης f(1)=1/2, άρα το Challenge δεν έχει μοναδική λύση)· ημιτελής μέθοδος παραγώγων· σημείωση «διόρθωσης» στο κείμενο'}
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
def R21(c):
    L=[('( pi )','\\(\\pi\\)'),('( \x0barphi )','\\(\\varphi\\)'),('(3(\\ln\\varphi)^2)','\\(3(\\ln\\varphi)^2\\)'),('(3\\ln(\\varphi^2)=6\\ln\\varphi)','\\(3\\ln(\\varphi^2)=6\\ln\\varphi\\)'),
       ('(0{,}95024)','\\(0{,}95024\\)'),('(k=0,1,2,3,\\ldots)','\\(k=0,1,2,3,\\ldots\\)'),('( (-1)^k )','\\((-1)^k\\)'),('( (2k+1)!=(2k+1)(2k)! )','\\((2k+1)!=(2k+1)(2k)!\\)'),
       ('(t=(1+v)/2)','\\(t=(1+v)/2\\)'),('(u=2\\sinh y)','\\(u=2\\sinh y\\)'),('(1/\\sinh y)','\\(1/\\sinh y\\)'),('(\\operatorname{arsinh}(1/2)=\\ln\\varphi)','\\(\\operatorname{arsinh}(1/2)=\\ln\\varphi\\)'),
       ('μεταβλητή (x)','μεταβλητή \\(x\\)'),('(n)-οστός','\\(n\\)-οστός'),('(x=m)','\\(x=m\\)'),('(m-m=0)','\\(m-m=0\\)'),('(x=3)','\\(x=3\\)'),('( (a)_n=a(a+1)\\cdots(a+n-1) )','\\((a)_n=a(a+1)\\cdots(a+n-1)\\)'),
       ('(\\operatorname{Re}(x)&gt;\\tfrac12)','\\(\\operatorname{Re}(x)&gt;\\tfrac12\\)'),('(\\Gamma(x+1)=x\\Gamma(x))','\\(\\Gamma(x+1)=x\\Gamma(x)\\)'),('(\\Gamma(2x)=(2x-1)\\Gamma(2x-1))','\\(\\Gamma(2x)=(2x-1)\\Gamma(2x-1)\\)')]
    for o,n in L:
        assert o in c,o; c=c.replace(o,n)
    assert '\x0b' not in c and '( pi )' not in c
    return c
def F41(c):
    for t in ['<html lang="el">','<head>','</head>','<body>','</body>','</html>']:
        assert t in c,t; c=c.replace(t,'')
    c=re.sub(r'<meta[^>]*>\s*</meta>\s*','',c)
    def scope(m):
        css=m.group(1)
        css=re.sub(r'\n\s*body\s*\{[^}]*\}','',css)
        css=css.replace('padding: 40px;','padding: 16px;')
        css=re.sub(r'(^|\})(\s*)([^{}@]+?)(\s*\{)',lambda r:r.group(1)+r.group(2)+', '.join('.fe-m1 '+s.strip() for s in r.group(3).split(','))+r.group(4),css)
        return '<style>'+css+'</style>'
    c,n=re.subn(r'<style>(.*?)</style>',scope,c,flags=re.S);assert n==1
    i=c.find('</style>')+len('</style>')
    c=c[:i]+'\n<div class="fe-m1">'+c[i:].rstrip()+'\n</div>\n'
    c=re.sub(r'\*\*([^*<]+)\*\*',r'<strong>\1</strong>',c);assert '**' not in c
    L=[('Έλεγχος: \\(f(0) = 1\\) ή \\(f(0) = -1\\) ή \\(f \\equiv 0\\).','Από \\(x=y=0\\) βρίσκουμε \\(f(0)=f(0)^2\\), άρα \\(f(0)=0\\) ή \\(f(0)=1\\)· με \\(f(0)=0\\) και \\(y=0\\) προκύπτει \\(f\\equiv 0\\).'),
       ('            Η πλήρης απόδειξη έρχεται στο <strong>Part 2</strong>! 🔥\n',''),
       (' - sneak preview για Part 2!)',')')]
    for o,n in L:
        assert o in c,o; c=c.replace(o,n)
    c,n=re.subn(r'✅ 7 αναλυτικά παραδείγματα','✅ 6 αναλυτικά παραδείγματα',c);assert n==2
    c,n=re.subn(r'<strong>Υπο-βήμα 2b: Για ρητούς εκθέτες</strong><br />.*?(?=<strong>Υπο-βήμα 2c)',
        lambda m:'<strong>Υπο-βήμα 2b: Η \\(f\\) είναι θετική</strong><br />\n            Αν \\(f(x_0)=0\\) για κάποιο \\(x_0&gt;0\\), τότε \\(f(x)=f(x_0)f(x/x_0)=0\\) για κάθε \\(x\\), οπότε \\(f(1)=0\\) — άτοπο. Άρα \\(f(x)\\neq 0\\) και \\(f(x)=f(\\sqrt{x})^2&gt;0\\), οπότε ορίζεται ο λογάριθμος.<br /><br />\n            \n            ',c,flags=re.S);assert n==1
    c,n=re.subn(r'\s*<div style="background: #fff; border-radius: 10px; border: 3px solid #2196F3; margin-top: 20px; padding: 20px;">\s*<strong>📅 Επόμενο Part:</strong>.*?</div>','',c,flags=re.S);assert n==1
    c,n=re.subn(r'\s*<p style="color: #7f8c8d; font-size: 1.1em; margin-top: 30px; text-align: center;">\s*Μείνετε συντονισμένοι.*?</p>','',c,flags=re.S);assert n==1
    return c
P28=[('<p>Πώς μπορούμε να υπολογίσουμε το <strong>εμβαδόν κάτω από το ημίτονο</strong> (δηλαδή, το εμβαδόν ανάμεσα στη γραφική παράσταση της συνάρτησης \\( \\sin x \\) και τον άξονα \\( x \\)); Ο συνηθισμένος τρόπος είναι η χρήση του <strong>ολοκληρώματος</strong>. Αλλά υπάρχει ένας <strong>κομψός γεωμετρικός τρόπος</strong> — χωρίς ούτε έναν υπολογισμό!</p>',
      '<p>Θεωρούμε το ορθογώνιο \\( [-\\pi/2, \\pi/2] \\times [-1, 1] \\) και τη γραφική παράσταση της \\( \\sin x \\) μέσα σε αυτό. Πόσο είναι το <strong>εμβαδόν του τμήματος του ορθογωνίου που βρίσκεται κάτω από την καμπύλη</strong> (η πράσινη περιοχή της εικόνας); Ο συνηθισμένος τρόπος είναι η χρήση του <strong>ολοκληρώματος</strong>. Αλλά υπάρχει ένας <strong>κομψός γεωμετρικός τρόπος</strong> — χωρίς ούτε έναν υπολογισμό!</p>'),
     ('<strong>χρωματίζουμε</strong> την περιοχή κάτω από αυτήν στο διάστημα \\( [-\\pi/2, \\pi/2] \\).','<strong>χρωματίζουμε</strong> το τμήμα του ορθογωνίου \\( [-\\pi/2, \\pi/2] \\times [-1, 1] \\) που βρίσκεται κάτω από την καμπύλη.'),
     ('το εμβαδόν κάτω από το ημίτονο είναι:</p>','το εμβαδόν της χρωματισμένης περιοχής είναι:</p>'),
     ('<p>Το ίδιο επιχείρημα λειτουργεί για <strong>οποιαδήποτε περιττή συνάρτηση</strong> \\( f(x) \\) (δηλαδή, \\( f(-x) = -f(x) \\)). Η συμμετρία επιτρέπει τον υπολογισμό του εμβαδού κάτω από την καμπύλη χωρίς ολοκλήρωση.</p>',
      '<p>Το ίδιο επιχείρημα λειτουργεί για <strong>οποιαδήποτε περιττή συνάρτηση</strong> \\( f \\) (δηλαδή, \\( f(-x) = -f(x) \\)) με \\( |f(x)| \\le M \\) στο \\( [-a, a] \\): το τμήμα του ορθογωνίου \\( [-a, a] \\times [-M, M] \\) κάτω από την καμπύλη έχει εμβαδόν \\( 2aM \\), δηλαδή το μισό του ορθογωνίου.</p>\n<p><strong>Επαλήθευση με ολοκλήρωμα:</strong> \\( \\displaystyle\\int_{-\\pi/2}^{\\pi/2} (\\sin x + 1)\\,dx = 0 + \\pi = \\pi \\). Προσοχή: το εμβαδόν ανάμεσα στην καμπύλη και τον άξονα \\( x \\) σε μία «καμάρα» είναι διαφορετικό, \\( \\displaystyle\\int_0^{\\pi} \\sin x\\,dx = 2 \\).</p>'),
     ('Η ιδέα του υπολογισμού του εμβαδού κάτω από το ημίτονο <strong>χωρίς ολοκληρώματα</strong>','Η ιδέα του υπολογισμού ενός εμβαδού που ορίζει το ημίτονο <strong>χωρίς ολοκληρώματα</strong>')]
def FIX(L):
    def f(c):
        for o,n in L:
            assert o in c,o[:60]; c=c.replace(o,n)
        return c
    return f
ALT45=('alt="Dorin Marghidanu\'s Functional Equation"','alt="Εκφώνηση: να βρεθούν οι συναρτήσεις f με f(1)=1 και f(x+y)=a^y f(x)+b^x f(y)"')
ALT45b=('alt="Dorin Marghidanu\'s Functional Equation - Εικόνα 2"','alt="Λύση: αντικαταστάσεις 1−x και επίλυση συστήματος, f(x)=(a^x−b^x)/(a−b)"')
PRE={5:UNW('vplevris.medium.com'),20:UNW('www.science.org'),21:R21,
 22:FIX([('\\text{sinc}(\\pi x) dx = \\frac{1}{\\pi} \\)','\\text{sinc}(\\pi x) dx = 1 \\)')]),
 26:FIX([('την αρρητότητα της συνάρτησης ζήτα σε <strong>περιττούς ακέραιους μεγαλύτερους του 1</strong>.','την αρρητότητα του \\( \\zeta(3) \\) — το πρώτο βήμα στο ερώτημα της αρρητότητας της ζήτα σε <strong>περιττούς ακέραιους μεγαλύτερους του 1</strong>.')]),
 28:FIX(P28),
 33:FIX([('για \\( \\text{Re}\\,x &gt; 0, \\ \\text{Re}\\,y &gt; 0 \\)','για \\( \\text{Re}\\,x &gt; 0, \\ \\text{Re}\\,y &gt; 0 \\) (η μορφή με παραγοντικά για θετικούς ακεραίους \\( x, y \\))')]),
 39:RX(r'<div style="align-items: center; background: linear-gradient\(135deg, rgb\(30, 27, 75\).*?Ανακάλυψε το Portify →</a>\s*</div>\s*</div>\s*',''),
 41:F41,
 42:RX(r'<a data-preview="" href="https://www\.google\.com/search\?[^"]*" target="_blank">(.*?)</a>',r'\1'),
 43:FIX([('Δώσε τουλάχιστον δύο διαφορετικές λύσεις.','Λύσε το με δύο διαφορετικούς τρόπους.')]),
 45:CH(FIX([ALT45,ALT45b]),RX(r'(<article[^>]*>\n)',r'\1<p style="text-align: justify;margin:0 0 6px;">Να βρεθούν όλες οι συναρτήσεις \\(f:\\mathbb{R}\\to\\mathbb{R}\\) με \\(f(1)=1\\) και \\(f(x+y)=a^y f(x)+b^x f(y)\\) για κάθε \\(x,y\\in\\mathbb{R}\\), όπου \\(a,b\\) δοσμένοι θετικοί και διαφορετικοί αριθμοί. Ακολουθεί η εκφώνηση και η λύση· η απάντηση είναι \\(f(x)=\\dfrac{a^x-b^x}{a-b}\\).</p>\n',flags=0)),
 46:CH(RX(r'<div class="separator"[^>]*>\s*<a [^>]*>\s*<img alt="Carmichael[^>]*>\s*</a>\s*</div>\s*',''),FIX([('Συνήθως <b>λ(n) ≤ φ(n)</b>, με αυστηρή ανισότητα για πολλά n.','Πάντοτε <b>λ(n) ≤ φ(n)</b> (αφού λ(n) ∣ φ(n)), με αυστηρή ανισότητα για πολλά n.'),('Usually <b>λ(n) ≤ φ(n)</b>, with strict inequality for many integer','Always <b>λ(n) ≤ φ(n)</b> (since λ(n) | φ(n)), with strict inequality for many integer')]))}
FIMG={}
TY={21:[(re.compile(r'\s*\Z'),'\n</div>\n')],43:[('\n  <hr style="margin-top: 30px;" />\n  <p style="font-style: italic; text-align: center;">🔁 Συνέχισε στο επόμενο φύλλο εργασίας: <strong>1.4 – Επίλυση προβλημάτων με τη χρήση εξισώσεων</strong></p>','')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c)))))))) if f else (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(c)))))))
PRE={k:_comp(PRE.get(k)) for k in range(50)}
