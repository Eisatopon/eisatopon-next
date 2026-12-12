"""f1: Συναρτήσεις 12/2025–11/2026. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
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
TITLE={0: '📈 Γρίφος με γραφικές παραστάσεις: πόσο είναι το a + b + c;', 1: '🎵 Θεώρημα Plancherel: γιατί η ενέργεια διατηρείται στον μετασχηματισμό Fourier', 2: '📐 Ανισότητα του Jensen: κυρτή συνάρτηση και μέση τιμή', 3: '🍔 Το burger των συναρτήσεων: η σύνθεση f(f(x) + f(x) + f(x))', 4: '🔁 Τηλεσκοπικό άθροισμα και περιοδική συνάρτηση: πρόβλημα IMOSL 1996', 5: '🍿 Συνάρτηση Thomae (popcorn): συνεχής στους άρρητους, ασυνεχής στους ρητούς', 6: '🔁 Συναρτήσεις σε αλυσίδα: πόσο είναι το (f − 2g + h)(4);', 7: '📐 Σειρές Taylor: πώς προσεγγίζουμε συναρτήσεις με πολυώνυμα', 8: '∑ Ο τύπος του Euler για τη συνάρτηση ζήτα στους άρτιους ακεραίους', 9: '🔢 Σύνθεση συναρτήσεων: πόσο είναι το f(f(2/x)) για f(x) = 1 − 1/x;', 10: '🔢 Συναρτησιακές εξισώσεις: από μια απλή αντικατάσταση στην εξίσωση Cauchy', 11: '🔢 Από τα μηδενικά της ζήτα στην κβαντική φυσική', 12: '📈 Η εκθετική y = eˣ: όταν η κλίση είναι ίση με το ύψος', 13: '💃 Όταν οι συναρτήσεις χορεύουν: μετασχηματισμοί γραφικών παραστάσεων', 14: '∞ Το άπειρο γινόμενο του Euler για το ημίτονο', 15: '🤯 Υπάρχει το 5,5!; Από το παραγοντικό στη συνάρτηση Γάμμα', 16: '📎 Η αντίστροφη συνάρτηση… ενός συρραπτικού!', 17: '📈 Θεώρημα ακροτάτων του Weierstrass: μέγιστο και ελάχιστο συνεχούς συνάρτησης', 18: '🔢 Η ελάχιστη τιμή της |1001 + 1000x + 999x² + … + x¹⁰⁰⁰|', 19: '🔢 Συνεχείς λύσεις της f((x + y)/(1 + xy)) = f(x)f(y)/|1 + xy|', 20: '🌊 Η απόδειξη της Υπόθεσης Riemann που δεν ήταν απόδειξη', 21: '🌟 Ramanujan: μια ταυτότητα που ενώνει το π, τον λογάριθμο και τη χρυσή τομή', 22: '📡 Η συνάρτηση sinc: από τα μαθηματικά στην ψηφιακή τεχνολογία', 23: "🧮 Συναρτησιακή εξίσωση με f(0) = 0 και f'(0) = 3: πόσο είναι το f(π/12);", 24: '📊 Η συνάρτηση του Thomae: συνεχής στα άρρητα, ασυνεχής στα ρητά', 25: '🎨 Κυκλικές συντεταγμένες: όταν οι συναρτήσεις γίνονται τέχνη', 26: 'Η σταθερά του Apéry: η απόδειξη ότι το ζ(3) είναι άρρητος', 27: 'Η συνάρτηση φ του Euler: η καρδιά της κρυπτογραφίας RSA', 28: 'Ένα εμβαδόν με το ημίτονο χωρίς ολοκλήρωμα: συμμετρία και περιστροφή', 29: 'Συνάρτηση σφάλματος, σπείρα του Cornu και κανονική κατανομή', 30: '🔢 Πολλαπλασιαστική γνησίως αύξουσα f: η ελάχιστη τιμή του f(2) = a', 31: '☢️ Το ραδόνιο της πολυκατοικίας: εκθετικές συναρτήσεις και ημιζωή', 32: '🔵 Το Πρόβλημα της Βασιλείας: η σειρά που κρύβει το π²', 33: '🔢 Η συνάρτηση Beta: η «ξαδέρφη» της συνάρτησης Γάμμα', 34: '🔢 Δύο προβλήματα από τον διαγωνισμό AIME I 2026', 35: '📐 Ο πίνακας Hesse: πώς μετράμε την καμπυλότητα μιας συνάρτησης', 38: '🧠 Πόσοι θετικοί ακέραιοι x διαιρούν το f(f(f(x))) για f(x) = x² + 3;', 39: 'Οι συναρτήσεις σε μία εικόνα: οπτικοποίηση με χιούμορ', 40: 'Η συνάρτηση ακέραιου μέρους: το πιο απλό «σκαλοπάτι» στα μαθηματικά', 41: 'Συναρτησιακές εξισώσεις, μέρος 1: Cauchy, Jensen, λογαριθμική και εκθετική', 42: 'Το χειροποίητο γράφημα της μιγαδικής συνάρτησης Γάμμα (1909)', 43: 'Μαθηματικά Β΄ Γυμνασίου: φύλλο εργασίας «Επίλυση τύπων»', 44: 'Συναρτησιακή εξίσωση στο ℤ: απόδειξη ότι f(n) = 1 − n', 45: 'Συναρτησιακή εξίσωση f(x + y) = a^y f(x) + b^x f(y) με f(1) = 1', 46: 'Η συνάρτηση Carmichael λ(n): ορισμός, ιδιότητες και παράδειγμα', 48: 'Συνάρτηση Collatz: πόσοι αριθμοί φτάνουν στο 1 σε ακριβώς 7 βήματα;', 49: 'Επανάληψη της γραμμικής συνάρτησης F(x) = ax + b'}
D={0: 'Από τις γραφικές παραστάσεις των K, L και της |K − L| σε τέσσερα σημεία βρείτε το άθροισμα a + b + c. Γρίφος πολλαπλής επιλογής με συναρτήσεις.', 1: 'Το θεώρημα Plancherel: η L²-νόρμα μιας συνάρτησης ισούται με τη νόρμα του μετασχηματισμού Fourier της. Τι σημαίνει για την ενέργεια ενός σήματος.', 2: 'Η ανισότητα Jensen f(E[X]) ≤ E[f(X)] για κυρτή f: γεωμετρική ερμηνεία, απλό παράδειγμα με f(x) = x² και η σύνδεση με τη διασπορά.', 3: 'Ένα μαθηματικό αστείο με burgers: η σύνθεση f(f(x) + f(x) + f(x)) = f(3f(x)) και γιατί γενικά f(3f(x)) ≠ 3f(f(x)).', 4: 'Αν |f(x)| < 1 και f(x + 1/6) + f(x + 1/7) = f(x) + f(x + 13/42), τότε η f είναι περιοδική. Λύση με βοηθητικές συναρτήσεις και τηλεσκοπικό άθροισμα.', 5: 'Η συνάρτηση Thomae: ορισμός, γιατί είναι ασυνεχής σε κάθε ρητό και συνεχής σε κάθε άρρητο, και γιατί το ολοκλήρωμά της στο [0, 1] είναι μηδέν.', 6: 'Από το διάγραμμα f(a) = 2a, g(2a) = a, h(a) = a² + 1. Βρείτε τους τύπους των συναρτήσεων και υπολογίστε το (f − 2g + h)(4). Πολλαπλής επιλογής.', 7: 'Από την εφαπτομένη στα πολυώνυμα Taylor: πώς κάθε παράγωγος βελτιώνει την προσέγγιση, το παράδειγμα του sin x και γιατί η σειρά είναι τοπική περιγραφή.', 8: 'Ο τύπος του Euler ζ(2n) = (−1)ⁿ⁺¹ B₂ₙ (2π)²ⁿ / (2(2n)!) με τους αριθμούς Bernoulli. Παραδείγματα: ζ(2) = π²/6, ζ(4) = π⁴/90, ζ(6) = π⁶/945.', 9: 'Δίνεται f(x) = 1 − 1/x. Υπολογίστε και απλοποιήστε την παράσταση f(f(2/x)), βήμα βήμα, με την υπόδειξη της ανάρτησης.', 10: 'Εισαγωγή στις συναρτησιακές εξισώσεις: η αντικατάσταση x → 1 − x στην x²f(x) + f(1 − x) = 2x − x⁴ και τα πρώτα βήματα στην εξίσωση Cauchy.', 11: 'Οι αποστάσεις των μηδενικών της ζήτα του Riemann ακολουθούν τη στατιστική των ιδιοτιμών τυχαίων πινάκων GUE, που εμφανίζεται και στο κβαντικό χάος.', 12: 'Επειδή (eˣ)′ = eˣ, η κλίση της εφαπτομένης σε κάθε σημείο ισούται με την τεταγμένη του. Μια γεωμετρική ερώτηση με ορθογώνιο τρίγωνο πλευρών a και 1.', 13: 'Μετατοπίσεις, επιμηκύνσεις, συστολές και ανακλάσεις: πώς οι παράμετροι της y = a·f(b(x − h)) + k αλλάζουν μια γραφική παράσταση.', 14: 'Η ταυτότητα sin(πx)/(πx) = ∏(1 − x²/n²): οι ρίζες γίνονται παράγοντες, και η σύγκριση συντελεστών δίνει το άθροισμα 1 + 1/4 + 1/9 + … = π²/6.', 15: 'Γιατί το (−2)! δεν ορίζεται, πώς η Γάμμα επεκτείνει το παραγοντικό και ο υπολογισμός 5,5! = Γ(13/2) = 10395√π/64 ≈ 287,885.', 16: 'Ένα μαθηματικό λογοπαίγνιο: αν το συρραπτικό είναι η f, ο αποσυρραπτήρας είναι η f⁻¹. Η ιδέα της αντίστροφης συνάρτησης με μια εικόνα.', 17: 'Κάθε συνεχής f στο [a, b] παίρνει μέγιστη και ελάχιστη τιμή. Ο ρόλος της συμπάγειας του κλειστού διαστήματος και η γενίκευση σε συμπαγείς χώρους.', 18: 'Να βρεθεί η ελάχιστη τιμή της συνάρτησης f(x) = |1001 + 1000x + 999x² + ⋯ + 2x⁹⁹⁹ + x¹⁰⁰⁰| στο ℝ. Πρόβλημα για λύτες.', 19: 'Να βρεθούν όλες οι συνεχείς f: ℝ → ℝ με f((x + y)/(1 + xy)) = f(x)f(y)/|1 + xy| όταν 1 + xy ≠ 0. Συναρτησιακή εξίσωση για λύτες.', 20: 'Ο Michael Atiyah ανακοίνωσε το 2018 απόδειξη της Υπόθεσης Riemann. Τι λέει η υπόθεση, πού βρισκόταν το κενό και γιατί η κοινότητα δεν τη δέχτηκε.', 21: 'Η σειρά Σ(−1)ᵏ(k!)²/((2k)!(2k+1)²) = π²/6 − 3(ln φ)², με σκιαγράφηση απόδειξης, και η ταυτότητα x/(2x − 1) μέσω υπεργεωμετρικής συνάρτησης.', 22: 'Η sinc και η κανονικοποιημένη εκδοχή της, τα ολοκληρώματα π και 1, και ο ρόλος της στα φίλτρα, στη δειγματοληψία και στο φαινόμενο Gibbs.', 23: 'Η f ικανοποιεί f(x + y) = (f(x) + f(y))/(1 − f(x)f(y)) με f(0) = 0 και f′(0) = 3. Υπολογίστε την ακριβή τιμή του f(π/12).', 24: 'Ορισμός και ιδιότητες της συνάρτησης Thomae: συνέχεια στους άρρητους, ασυνέχεια στους ρητούς, ολοκλήρωμα Riemann μηδέν και σύγκριση με τη Dirichlet.', 25: 'Οι κυκλικές συντεταγμένες μετατρέπουν συναρτήσεις όπως η Γάμμα, η x⁵ και η tan x σε καλλιτεχνικά σχέδια. Η τεχνική και η προέλευσή της από άρθρο του 1979.', 26: 'Η σταθερά του Apéry ζ(3) = Σ 1/n³ ≈ 1,2020569 και η απόδειξη της αρρητότητάς της το 1978. Τι παραμένει άγνωστο για τα ζ(5), ζ(7).', 27: 'Η συνάρτηση φ(n) μετράει τους αριθμούς έως n που είναι πρώτοι προς το n. Ο τύπος με τους πρώτους παράγοντες, το φ(10) = 4 και ο ρόλος της στο RSA.', 28: 'Με μια περιστροφή 180° γύρω από την αρχή, το τμήμα του ορθογωνίου [−π/2, π/2] × [−1, 1] κάτω από το ημίτονο αποδεικνύεται ότι έχει εμβαδόν π.', 29: 'Τι αναφέρει το DLMF (§7.20) για τη συνάρτηση σφάλματος: ασυμπτωτικές προσεγγίσεις, η σπείρα του Cornu από τα ολοκληρώματα Fresnel και η κανονική κατανομή.', 30: 'Η f: ℕ → ℕ είναι γνησίως αύξουσα με f(mn) = f(m)f(n) και f(2) = a > 2. Να βρεθεί η ελάχιστη δυνατή τιμή του a. Πρόβλημα για λύτες.', 31: 'Το ραδόνιο ως αφορμή για μαθηματικά: γεωμετρική πρόοδος ανά όροφο, εκθετική διάσπαση με ημιζωή 3,8 ημερών, μέση τιμή μετρήσεων και τα όρια των μοντέλων.', 32: 'Πώς ο Euler απέδειξε ότι 1 + 1/4 + 1/9 + … = π²/6, συγκρίνοντας τη σειρά Taylor του sin x/x με το γινόμενο των παραγόντων των ριζών του.', 33: 'Ο ορισμός της συνάρτησης Beta ως ολοκλήρωμα, η σχέση B(x, y) = Γ(x)Γ(y)/Γ(x + y) και γιατί είναι εργαλείο για δύσκολα ολοκληρώματα.', 34: 'Πρόβλημα 6: γινόμενο των ριζών της ²⁰√(x^(log₂₀₂₆ x)) = 26x. Πρόβλημα 7: πλήθος μεταθέσεων π του {1, …, 6} με π⁶(a) = a.', 35: 'Ο πίνακας των δεύτερων μερικών παραγώγων, πώς χαρακτηρίζει τα κρίσιμα σημεία (ελάχιστο, μέγιστο, σαγματικό) και η χρήση του στα νευρωνικά δίκτυα.', 38: 'Δίνεται f(x) = x² + 3. Πόσοι θετικοί ακέραιοι x υπάρχουν ώστε το x να διαιρεί το f(f(f(x))); Πρόβλημα θεωρίας αριθμών για λύτες.', 39: 'Ένα ανθρωπάκι παίρνει το σχήμα της γραφικής παράστασης βασικών συναρτήσεων, από την y = x και την y = eˣ ως τις τριγωνομετρικές και την y = 1/x.', 40: 'Η f(x) = [x] δίνει τον μεγαλύτερο ακέραιο που δεν ξεπερνά το x. Παραδείγματα όπως [−2,3] = −3 και γιατί η γραφική της παράσταση μοιάζει με σκάλα.', 41: 'Οι κλασικές συναρτησιακές εξισώσεις Cauchy (προσθετική, πολλαπλασιαστική), Jensen, λογαριθμική και εκθετική, με αναλυτικές λύσεις και στρατηγικές αντικατάστασης.', 42: 'Ένα χειροποίητο γράφημα της επιφάνειας |Γ(z)| από το βιβλίο των Jahnke και Emde: η υπομονή των μαθηματικών πριν από τους υπολογιστές. Δίγλωσση ανάρτηση.', 43: 'Φύλλο εργασίας Β΄ Γυμνασίου: απομόνωση μεταβλητής σε τύπους όπως A = πr² και V = lwh, υπολογισμός τιμών, πίνακας για y = 5x + 3 και πρόκληση.', 44: 'Αν f: ℤ → ℤ με f(f(n)) = n, f(f(n + 2) + 2) = n και f(0) = 1, να αποδειχθεί ότι f(n) = 1 − n. Δίγλωσση άσκηση για αυτοαντίστροφες συναρτήσεις.', 45: 'Να βρεθούν οι f: ℝ → ℝ με f(1) = 1 και f(x + y) = a^y f(x) + b^x f(y). Με δύο αντικαταστάσεις βρίσκουμε f(x) = (a^x − b^x)/(a − b).', 46: 'Η λ(n) είναι ο εκθέτης της ομάδας (ℤ/nℤ)×. Υπολογισμός με τον τύπο για δυνάμεις πρώτων και παράδειγμα: 2009²⁰⁰⁹ ≡ 489 (mod 1000). Δίγλωσση ανάρτηση.', 48: 'Με f(n) = n/2 για άρτιο και 3n + 1 για περιττό n, πόσοι θετικοί ακέραιοι ικανοποιούν f⁷(n) = 1; Πρόβλημα πολλαπλής επιλογής. Δίγλωσση ανάρτηση.', 49: 'Υπολογίστε τα F(F(b)), F(F(F(b))) για F(x) = ax + b και βρείτε τον γενικό τύπο του Aₙ μετά από n επαναλήψεις. Δίγλωσση άσκηση.'}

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
