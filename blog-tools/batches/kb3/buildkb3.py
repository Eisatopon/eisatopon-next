"""kb3: Μαθηματικά κατεύθυνσης Β Λυκείου 2018–4/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={0:'Το αρχείο Drive δίνει 404',
 1:'Νεότερο διπλότυπο (2018) της #6 (2016): το ίδιο άρθρο του Γ. Τασσόπουλου «Μία ενδιαφέρουσα ιδιότητα της έλλειψης» (Ευκλείδης Β΄ τ. 99)',
 4:'Όλοι οι σύνδεσμοι askisopolis οδηγούν σε server-security-challenge (soft 404)',
 11:'Νεότερο διπλότυπο (2016) της #22 (2015): ίδιο PDF Στάμου (258 σελ., ίδιο μέγεθος και ημερομηνία δημιουργίας)',
 14:'Το αρχείο Drive δίνει 401 (ιδιωτικό)',15:'Η ενσωμάτωση slideshare δίνει 404, κενή ανάρτηση',
 16:'Ο σύνδεσμος askisopolis δίνει soft 404 (server-security-challenge)',18:'Το mathp.gr δεν υπάρχει πια (DNS)',
 21:'Το αρχείο Drive δίνει 404',27:'Και τα δύο αρχεία nikolaoskatsipis.gr δίνουν 404',28:'Το αρχείο Dropbox δίνει 404',
 31:'Η ενσωμάτωση slideshare δίνει 404, κενή ανάρτηση',39:'Το αρχείο Dropbox δίνει 404',40:'Και τα 6 αρχεία mathscy δίνουν 404',
 41:'Κενό κύριο περιεχόμενο· μόνο «Πηγή» και δύο νεκροί εσωτερικοί σύνδεσμοι',
 43:'Η εκφώνηση εξαρτάται από σχήμα του mathematica.gr που δεν φορτώνει (Cloudflare)',
 44:'Ο ιστότοπος dimplak.php0h.com δεν υπάρχει πια (dns-error)',
 46:'Λίστα συνδέσμων 2012 με τους μισούς και πλέον νεκρούς (404/403/DNS)'}
DRAFT={}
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
_SOL35=r'''\end{align*}\]</div>
<div style="text-align: left;">
Θέτουμε $u=\dfrac{x^2+5x+4}{x^2-3x+7}-1=\dfrac{8x-3}{x^2-3x+7}$, οπότε $u\to 0$ όταν $x\to+\infty$ και</div>
<div style="text-align: center;">
\[x\,\ln\left(\frac{x^2+5x+4}{x^2-3x+7}\right)=x\,u\cdot\frac{\ln(1+u)}{u}.\]</div>
<div style="text-align: left;">
Είναι $\displaystyle\lim_{x\to+\infty}x\,u=\lim_{x\to+\infty}\frac{8x^2-3x}{x^2-3x+7}=8$ και $\displaystyle\lim_{u\to 0}\frac{\ln(1+u)}{u}=1$. Άρα</div>
<div style="text-align: center;">
\[\lim_{x\to+\infty}\left(\frac{x^2+5x+4}{x^2-3x+7}\right)^{x}=e^{8}.\]</div>'''
TY={2:[('<a href="http://www.askisopolis.gr/">Πηγή</a>','Πηγή: askisopolis.gr')],
 7:[('<a href="http://www.askisiologio.gr/">Πηγή</a>','Πηγή: askisiologio.gr')],8:[('<a href="http://www.askisiologio.gr/">Πηγή</a>','Πηγή: askisiologio.gr')],
 13:[('θετκού','θετικού'),('στο σημείο $E$','στο σημείο $S$')],
 32:[(re.compile(r'<img[^>]*mathematica\.gr/forum/download[^>]*>'),'')],47:[(re.compile(r'<img[^>]*mathematica\.gr/forum/download[^>]*>'),''),('κορυφές A,B,C','κορυφές $A,B,C$')],
 49:[(re.compile(r'<img[^>]*mathematica\.gr/forum/download[^>]*>'),''),('$A$ και B$','$A$ και $B$'),('τέμνονται στο S σχηματίζοντας','τέμνονται στο $S$ σχηματίζοντας')],
 34:[('μη συγγραμικά','μη συγγραμμικά'),('2) αν $u\\perp v$ τοτε','2) αν $\\vec{u}\\perp\\vec{v}$, τότε'),
     ('|\\vec{x}| \\leq |\\vec{u|}+\\displaystyle{\\frac{\\vec{u}}{|\\vec{u}-\\vec{v}|}}\\\\ \\\\ ','')],
 35:[(re.compile(r'\\end\{align\*\}\\\]\.\.\.\.\.</div>\s*<div style="text-align: left;">\s*Η συνέχεια της λύσης <a href="http://mathimatikoi\.org/index\.php/limit-of-function">εδώ</a>\.</div>'),_SOL35),('x\\,\\log\\left','x\\,\\ln\\left')],
 48:[('από τα δύο σταθερά σημεία','από δύο σταθερά σημεία')],
 }
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    f=(lambda c,f=f:re.sub(r'(\\mathrm\{(?:ημ|συν|εφ|σφ)\})\\,(\^)',r'\1\2',f(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={}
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
TITLE={2: 'Βοηθητικό βιβλίο Μαθηματικών Β΄ Λυκείου (Άλγεβρα + Προσανατολισμού) του 14ου Λυκείου Περιστερίου', 3: '150 Θέματα Εξετάσεων στα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου', 5: '🏅 Διαγωνισμοί: Γινόμενο mb', 6: 'Μία ενδιαφέρουσα ιδιότητα της έλλειψης', 7: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: Τέσσερα διαγωνίσματα στην ευθεία', 8: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: Τέσσερα διαγωνίσματα στα διανύσματα', 9: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: Διανύσματα', 10: 'Μαθηματικά προσανατολισμού Β΄ Λυκείου: Συλλογή ασκήσεων', 12: 'Ένα ωραίο θέμα στις ευθείες: η οικογένεια (x − y + 1) + λ(x + y − 3) = 0', 13: '📘 Ακρότητες: ελάχιστο εμβαδόν τριγώνου OST', 17: 'Ωραίο θέμα στο εσωτερικό γινόμενο και στην προβολή διανύσματος', 19: 'Διανύσματα στο επίπεδο και εφαρμογές (εισήγηση ΟΕΦΕ 2014)', 20: 'Πώς κατασκευάζουμε μια έλλειψη', 22: 'Σημειώσεις στα Μαθηματικά κατεύθυνσης Β΄ Λυκείου: θεωρία, λυμένες και άλυτες ασκήσεις', 23: '📘 Μέγιστη απόσταση ευθείας μιας οικογένειας από την αρχή των αξόνων', 24: '📐 Γεωμετρικός τόπος του μέσου χορδής κύκλου', 25: 'Επανάληψη στα Μαθηματικά κατεύθυνσης Β΄ Λυκείου', 26: 'Όλα τα θέματα πανελλαδικών εξετάσεων στα Μαθηματικά μέχρι το 2014', 29: 'Μαθηματικά προσανατολισμού Β΄ Λυκείου: Οι λύσεις της Τράπεζας Θεμάτων (Διανύσματα - Ευθείες)', 30: 'Κύκλοι εφαπτόμενοι σε ευθεία', 32: 'Υπερβολικές ιδιότητες', 33: '34 λυμένες ασκήσεις στα διανύσματα', 34: '📘 Καθετότητα διανυσμάτων και ύψος ορθογωνίου τριγώνου', 35: '📘 Όριο συνάρτησης της μορφής 1^∞', 36: '📘 Κλίση της ευθείας y = f(2x + 1)', 37: '🏅 Διαγωνισμοί: μέγιστος κύκλος ανάμεσα σε δύο παραβολές', 38: '📘 Κλίση της ευθείας AB με διαδοχικές ορθές γωνίες', 42: '📘 Ελάχιστη τιμή του (ΟΓ) + (ΟΔ)', 45: '📘 Συντελεστές διεύθυνσης', 47: 'Παραβολή και σύστημα', 48: '📐 Γεωμετρικός τόπος: η έλλειψη', 49: 'Παραβολική συνευθειακότητα'}
D={2: 'Το βοηθητικό βιβλίο του 14ου Λυκείου Περιστερίου για την Άλγεβρα και τα Μαθηματικά προσανατολισμού της Β΄ Λυκείου, σε αρχείο PDF.', 3: 'Συλλογή με 150 θέματα εξετάσεων στα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, για επανάληψη πριν από τις εξετάσεις, σε αρχείο PDF.', 5: 'Από τη γραφική παράσταση της ευθείας y = mx + b να βρεθεί σε ποιο διάστημα ανήκει το γινόμενο mb. Θέμα του AMC 2004.', 6: 'Γεωμετρική κατασκευή της δεύτερης εφαπτομένης έλλειψης από σημείο μιας οριζόντιας ή κατακόρυφης εφαπτομένης της. Από τον «Ευκλείδη Β΄» τ. 99.', 7: 'Τέσσερα διαγωνίσματα στην εξίσωση ευθείας για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, σε αρχείο PDF.', 8: 'Τέσσερα διαγωνίσματα στα διανύσματα για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, σε αρχείο PDF.', 9: 'Υλικό στο κεφάλαιο των διανυσμάτων για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, του Γιώργου Αποστόλου, σε αρχείο PDF.', 10: 'Συλλογή ασκήσεων για τα Μαθηματικά προσανατολισμού της Β΄ Λυκείου του Μίλτου Παπαγρηγοράκη, σε αρχείο PDF.', 12: 'Η εξίσωση (x − y + 1) + λ(x + y − 3) = 0 παριστάνει ευθεία για κάθε λ. Σταθερό σημείο, γωνία ευθειών και εφαπτομένη κύκλου.', 13: 'Η ευθεία από τα T(t, 0) και P(4, 1) τέμνει την y = x στο S. Επιτρεπτές τιμές του t, (OST) = 8 και ελάχιστο εμβαδόν.', 17: 'Ασκήσεις στο εσωτερικό γινόμενο και στην προβολή διανύσματος: καθετότητα, εύρεση του x από διανυσματική εξίσωση και ίσες προβολές.', 19: 'Εισήγηση του Χρήστου Μπαϊκούση για τα διανύσματα στο επίπεδο και τις εφαρμογές τους, στο 2ο Σεμινάριο Διδακτικής της ΟΕΦΕ (2014).', 20: 'Πώς σχεδιάζουμε στην πράξη μια έλλειψη με ένα σχοινί μήκους 2α στερεωμένο στις εστίες της και ένα μολύβι.', 22: 'Σημειώσεις του Γιάννη Στάμου στα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου με θεωρία, λυμένα παραδείγματα και ασκήσεις, σε αρχείο PDF.', 23: 'Από όλες τις ευθείες (α + 2)x + (1 − 2α)y + 3α − 4 = 0 να βρεθεί αυτή που απέχει περισσότερο από την αρχή των αξόνων.', 24: 'Τα B, Γ είναι στον κύκλο x² + y² = 25 και τα Γ, A(2, 0) και το μέσο M της ΒΓ είναι συνευθειακά. Ο γεωμετρικός τόπος του M.', 25: 'Επαναληπτικό υλικό στα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου του Βασίλη Αυγερινού, σε αρχείο PDF.', 26: 'Όλα τα θέματα των πανελλαδικών εξετάσεων στα Μαθηματικά μέχρι το 2014 για γενικό λύκειο, ΕΠΑΛ και ομογενείς, οργανωμένα ανά κατηγορία.', 29: 'Οι λύσεις των θεμάτων της Τράπεζας Θεμάτων στα Μαθηματικά θετικού προσανατολισμού της Β΄ Λυκείου (διανύσματα, ευθείες), σε PDF.', 30: 'Κύκλοι που διέρχονται από τα κοινά σημεία δύο κύκλων και εφάπτονται της ευθείας 3x + y − 3 = 0, χωρίς να βρεθούν τα κοινά σημεία.', 32: 'Για σημείο S της υπερβολής x²/a² − y²/b² = 1 και την ευθεία x = a²/c, να δειχθεί ότι ο λόγος ST/SE είναι σταθερός.', 33: '34 λυμένες ασκήσεις στα διανύσματα για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, του Τάκη Τσακαλάκου.', 34: 'Για μη συγγραμμικά u, v υπάρχει μοναδικό a ώστε x = u + a(v − u) κάθετο στο u − v. Αν u ⊥ v, σχέσεις για το |x|.', 35: 'Να βρεθεί το όριο του ((x² + 5x + 4)/(x² − 3x + 7))^x όταν x → +∞, με πλήρη λύση μέσω λογαρίθμου.', 36: 'Η γραφική παράσταση της y = f(x) είναι ευθεία με κλίση 3. Να βρεθεί η κλίση της ευθείας y = f(2x + 1).', 37: 'Ποια είναι η μέγιστη ακτίνα κύκλου με κέντρο O μέσα στην περιοχή ανάμεσα στις παραβολές y = 1 − x² και y = x² − 1;', 38: 'Στο σχήμα οι γωνίες ΑΒΓ, ΒΓΔ, ΓΔΕ είναι ορθές και ΑΕ = 2ΑΓ. Αν A(1, 0), να βρεθεί η κλίση της ευθείας AB.', 42: 'Ευθεία από το A(α, α) τέμνει τους θετικούς ημιάξονες στα Γ και Δ. Να βρεθεί η ελάχιστη τιμή του (ΟΓ) + (ΟΔ).', 45: 'Σε ρόμβο με κλίσεις πλευρών m₁, m₂, να δειχθεί ότι οι κλίσεις των διαγωνίων είναι a/(b ± √(a² + b²)), a = m₁ + m₂, b = 1 − m₁m₂.', 47: 'Τρίγωνο ABC με A(0, 4) και βάση BC μήκους 4 στον Ox. Παραβολή από τα A, B, C ώστε τα ABC και OCK να είναι ισεμβαδικά.', 48: 'Ο ορισμός της έλλειψης ως γεωμετρικού τόπου: το άθροισμα των αποστάσεων κάθε σημείου της από δύο σταθερά σημεία είναι σταθερό.', 49: 'Σε παραβολή με εστία E οι εφαπτόμενες στα A, B τέμνονται στο S. Να δειχθεί ότι τα E, T, A είναι συνευθειακά.'}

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
