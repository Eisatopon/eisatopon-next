"""c47: Μαθηματικά κατεύθυνσης Γ Λυκείου 1–9/2011. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={0:'νεκρό κύριο περιεχόμενο: τα δύο PDF με τα θέματα της ΕΜΕ (2008) στο hms.gr δεν υπάρχουν (404)',
 1:'νεκρό κύριο περιεχόμενο: τα τρία PDF με τα θέματα της ΕΜΕ (2006) στο hms.gr δεν υπάρχουν (404)',
 2:'νεκρό κύριο περιεχόμενο: το αρχείο της άσκησης στο Google Drive δεν υπάρχει (404)',
 13:'κενή ανάρτηση: το αρχείο «Μεθοδευμένα θέματα στα ολοκληρώματα» δεν υπάρχει, μένουν μόνο νεκροί σύνδεσμοι (blogspot 404, mathjazz.gr ανύπαρκτο)'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'7312055149737336275':'νεότερο διπλότυπο της 2011/01/blog-post_07.html (c47#21): η ίδια διάλεξη MIT 18.01 (ryLdyDrBfvI)'}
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
ST={3:P0('Δύο ερωτήσεις για το θεώρημα ενδιάμεσων τιμών και μια παγίδα.'),
 4:P0('Σύντομο βίντεο για την παράγωγο της $\\ln x$, που ισούται με $\\frac1x$ για $x&gt;0$.'),
 5:P0('Ένα επαναληπτικό θέμα με $f\'(x)=\\frac{2}{1+e^{f(x)}}$ και δεκαέξι ερωτήματα.'),
 6:P0('Αντιστοιχίστε τις γραφικές παραστάσεις στις $f$, $g$, $f\\circ g$ και $g\\circ f$.'),
 7:P0('Να βρεθεί το $\\lim_{x\\to0}\\frac{g(x)}{f(x)}$ από τις γραφικές παραστάσεις των $f$ και $g$.'),
 8:P0('Τι είναι η διαφορική εξίσωση: ορισμός, κατηγορίες και εφαρμογές.'),
 9:P0('Τρεις τρόποι για να αποδείξουμε ότι μια συνάρτηση είναι φραγμένη.'),
 11:P0('Το σύνολο $\\mathbb{C}$ των μιγαδικών αριθμών: πώς και γιατί επεκτείνουμε το $\\mathbb{R}$.'),
 12:P0('Ο σχολιασμός της ΕΜΕ για τα θέματα των Μαθηματικών κατεύθυνσης στις Πανελλαδικές 2011.'),
 14:P0('Τα θέματα του μαθηματικού διαγωνισμού «Βασίλης Ξανθόπουλος» (2006–2010) για όλες τις τάξεις του Λυκείου.'),
 15:P0('Οι $f:\\mathbb{N}\\to\\mathbb{N}\\cup\\{0\\}$ με $f(nm)=f(n)+f(m)$ και δύο ακόμη συνθήκες (Αυστρία 2008).'),
 16:P0('Οι $f:\\mathbb{R}\\to\\mathbb{R}$ με $f(f(x)^2+f(y))=xf(x)+y$ (Αυστρία 2001).'),
 17:P0('Οι $f:\\mathbb{R}\\to\\mathbb{R}$ με $f(x+f(y+z))+f(f(x+y)+z)=2y$ (Αυστρία 2000).'),
 18:P0('Οι εισηγήσεις της ημερίδας της ΕΜΕ στη Βέροια (20/2/2011) για τα Μαθηματικά κατεύθυνσης.'),
 19:PDFI('50 επαναληπτικά θέματα στα Μαθηματικά κατεύθυνσης από το mathematica.gr'),
 20:P0('Οι εισηγήσεις της ημερίδας της ΕΜΕ Βέροιας (18/4/2010) για τα Μαθηματικά κατεύθυνσης.'),
 21:P0('Η δεύτερη διάλεξη του μαθήματος 18.01 του MIT: όρια, συνέχεια και ορισμός της παραγώγου.')}
FULL={}
PRE={14:CH(DRV,UNW('1lyk-dramas.dra.sch.gr/xanthopoulos/2009/mathimA09','1lyk-dramas.dra.sch.gr/xanthopoulos/2009/mathimB09','1lyk-dramas.dra.sch.gr/xanthopoulos/2009/mathimG09','1lyk-dramas.dra.sch.gr/xanthopoulos/2008/mathA2008'),RX(r'<span class="Apple-style-span" style="font-family: inherit;">Για περισσότερα θέματα του διαγωνισμού κάντε κλικ στον παρακάτω σύνδεσμο:</span></div><div style="text-align: left;"><span class="Apple-style-span" style="font-family: inherit;"></span><a href="http://1lyk-dramas\.dra\.sch\.gr/xanthopoulos/index\.htm">http://1lyk-dramas\.dra\.sch\.gr</a>','')),
 18:DRV,19:DRV,20:DRV}
FIMG={7:{2:'<div style="text-align: center;">$\\displaystyle\\lim_{x\\to0}\\frac{g(x)}{f(x)}$</div>'}}
TY={3:[('f(χ)','$f(x)$'),('χο','$x_0$'),('[α,β]','$[α,β]$'),('f(α)=2003','$f(α)=2003$'),('f(β)=2008','$f(β)=2008$'),('(α,β)','$(α,β)$'),('f($x_0$)=2004','$f(x_0)=2004$'),('f($x_0$)=2010','$f(x_0)=2010$'),('[2003,2008]','$[2003,2008]$'),('σύνολο τιμών}.','σύνολο τιμών).'),('η $f(x)$ γνησίως μονότονη','η $f(x)$ είναι γνησίως μονότονη')],
 9:[('Αποδεικνύουμε ότι η συνάρτηση έχει σε κάθε σημείο του πεδίου ορισμού της πεπερασμένα πλευρικά όρια και αν το Π.Ο της είναι μη φραγμένο π.χ προς το συν άπειρο αποδεικνύουμε ότι το όριο της στο συν άπειρο είναι πεπερασμένο.','Αποδεικνύουμε ότι η συνάρτηση έχει σε κάθε σημείο του πεδίου ορισμού της πεπερασμένα πλευρικά όρια και, επιπλέον, πεπερασμένα όρια στα άκρα του πεδίου ορισμού που δεν ανήκουν σε αυτό (π.χ. στο $0^+$ αν το Π.Ο. είναι το $(0,1]$, ή στο $+\\infty$ αν το Π.Ο. είναι μη φραγμένο προς τα δεξιά). Χωρίς αυτόν τον έλεγχο ο τρόπος δεν αρκεί: η $f(x)=\\frac{1}{x}$ στο $(0,1]$ έχει πεπερασμένα όρια σε κάθε σημείο του πεδίου ορισμού της, αλλά δεν είναι φραγμένη.'),('Πως αποδεικνύουμε','Πώς αποδεικνύουμε'),('φραγμένη στο πεδίο ορισμού της?','φραγμένη στο πεδίο ορισμού της;')]}
GL=[('Nα ','Να '),('Toυ ','Του '),('Tου ','Του '),('Tων ','Των '),('Tα ','Τα '),('Kάντε','Κάντε'),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),('′′′',"'''"),('′′',"''"),('′',"'"),('◦','\\circ '),
    ('\\Re','\\mathbb{R}'),('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/'),('http://eisatopon.blogspot.gr/','https://www.eisatopon.gr/'),('\\mathbb R','\\mathbb{R}'),('\\rightarrow{R}','\\rightarrow\\mathbb{R}'),('\\in{R}','\\in\\mathbb{R}'),('\\mathbf{R}','\\mathbb{R}'),('Kι όμως','Κι όμως')]
def _comp(f):
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(f(c))))))) if f else (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(c))))))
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
TITLE={3: '📈 Θεώρημα ενδιάμεσων τιμών (Θ.Ε.Τ.): μια παγίδα', 4: '🎥 Παράγωγος του ln x: βίντεο για τον τύπο 1/x', 5: '📈 Επαναληπτικό θέμα Μαθηματικών Γ΄ Λυκείου', 6: '📈 Σύνθεση συναρτήσεων: αντιστοιχίστε τύπους και γραφήματα', 7: '📈 Όριο πηλίκου από γραφικές παραστάσεις συναρτήσεων', 8: '📈 Τι είναι η διαφορική εξίσωση; Ορισμός και εφαρμογές', 9: '📈 Πώς αποδεικνύουμε ότι μια συνάρτηση είναι φραγμένη;', 10: '∫ Γιατί ισχύει ln(ab) = ln(a) + ln(b); Απόδειξη με ολοκληρώματα', 11: '📈 Μιγαδικοί: Το σύνολο ℂ των μιγαδικών αριθμών', 12: '📰 Σχολιασμός της ΕΜΕ για τα θέματα των Μαθηματικών κατεύθυνσης (2011)', 14: '📝 Διαγωνισμός «Βασίλης Ξανθόπουλος»: θέματα 2006–2010', 15: '📈 Ανάλυση: Συναρτησιακές σχέσεις- Άσκηση 6', 16: '📈 Ανάλυση: Συναρτησιακές σχέσεις- Άσκηση 5', 17: '📈 Ανάλυση: Συναρτησιακές σχέσεις- Άσκηση 4', 18: '📚 Οι εισηγήσεις της ημερίδας της ΕΜΕ στη Βέροια (20/2/2011)', 19: '📚 50 επαναληπτικά θέματα στα Μαθηματικά κατεύθυνσης (PDF)', 20: '📚 Οι εισηγήσεις της ημερίδας της ΕΜΕ Βέροιας (18/4/2010)', 21: '🎥 MIT 18.01, διάλεξη 2: όρια, συνέχεια και ορισμός της παραγώγου (στα αγγλικά)'}
D={3: 'Αν η f είναι συνεχής στο [α, β] με f(α) = 2003 και f(β) = 2008, παίρνει σίγουρα την τιμή 2004; Και αποκλείεται να πάρει την τιμή 2010;', 4: 'Σύντομο βίντεο στο YouTube για την παράγωγο της συνάρτησης ln x, που ισούται με 1/x για κάθε x > 0.', 5: 'Επαναληπτικό θέμα με f′(x) = 2/(1 + e^f(x)) και f′(0) = 1: μονοτονία, κυρτότητα, ασύμπτωτες, ανισότητες και ένα ολοκλήρωμα.', 6: 'Δίνονται οι f(x) = 1/(1 + x²) και g(x) = sin x. Ποια γραφική παράσταση αντιστοιχεί στις f, g, f∘g και g∘f;', 7: 'Από τις γραφικές παραστάσεις δύο συναρτήσεων f και g να βρεθεί το όριο του πηλίκου g(x)/f(x) όταν x → 0.', 8: 'Τι είναι η διαφορική εξίσωση: ορισμός, συνήθεις και μερικές διαφορικές εξισώσεις, τάξη και εφαρμογές στις επιστήμες.', 9: 'Τρεις τρόποι για να αποδείξουμε ότι μια συνάρτηση είναι φραγμένη: ο ορισμός, τα πεπερασμένα όρια και η συνέχεια (θεώρημα Weierstrass).', 10: 'Από τον ορισμό ln x = ∫₁ˣ dt/t και με την αντικατάσταση t = au αποδεικνύεται ότι ln(ab) = ln a + ln b για a, b > 0.', 11: 'Γιατί και πώς επεκτείνουμε το σύνολο ℝ στο σύνολο ℂ των μιγαδικών αριθμών, ώστε η εξίσωση x² = −1 να έχει λύση.', 12: 'Ο σχολιασμός της Ελληνικής Μαθηματικής Εταιρείας για τα θέματα των Μαθηματικών κατεύθυνσης στις Πανελλαδικές 2011.', 14: 'Τα θέματα του μαθηματικού διαγωνισμού «Βασίλης Ξανθόπουλος» του Συλλόγου Θετικών Επιστημόνων Δράμας για τις τρεις τάξεις του Λυκείου.', 15: 'Να βρεθούν οι f: ℕ → ℕ ∪ {0} με f(nm) = f(n) + f(m), f(2008) = 0 και f(n) = 0 όταν n ≡ 39 (mod 2008) (Αυστρία 2008).', 16: 'Να βρεθούν όλες οι συναρτήσεις f: ℝ → ℝ με f(f(x)² + f(y)) = xf(x) + y για κάθε x, y (Αυστρία 2001).', 17: 'Να βρεθούν όλες οι συναρτήσεις f: ℝ → ℝ με f(x + f(y + z)) + f(f(x + y) + z) = 2y για κάθε x, y, z (Αυστρία 2000).', 18: 'Οι εισηγήσεις της ημερίδας της ΕΜΕ στη Βέροια (20/2/2011): θεώρημα Rolle, «συνεπάγεται» και «ισοδύναμα», ιδιάζουσες περιπτώσεις.', 19: '50 επαναληπτικά θέματα στα Μαθηματικά κατεύθυνσης της Γ΄ Λυκείου από τον ιστότοπο mathematica.gr, σε αρχείο PDF.', 20: 'Οι εισηγήσεις της ημερίδας της ΕΜΕ Βέροιας (18/4/2010) για τα Μαθηματικά κατεύθυνσης της Γ΄ Λυκείου, σε αρχεία PDF.', 21: 'Η δεύτερη διάλεξη του μαθήματος 18.01 (Single Variable Calculus) του MIT: όρια, συνέχεια και ορισμός της παραγώγου, στα αγγλικά.'}

BLK=re.compile(r'<div[^>]*>\s*(?:<a [^>]*>)?\s*<img[^>]*>\s*(?:</a>)?\s*</div>')
UMI={cp:chr(ord('a')+cp-0x1D44E) for cp in range(0x1D44E,0x1D468)}|{0x1D455:'h'}|{cp:chr(ord('A')+cp-0x1D434) for cp in range(0x1D434,0x1D44E)}|{0x1D6ED:'M',0x1D6E2:'A'}|{cp:chr(ord('0')+cp-0x1D7CE) for cp in range(0x1D7CE,0x1D7D8)}|{cp:chr(ord('a')+cp-0x1D482) for cp in range(0x1D482,0x1D49C)}|{cp:chr(ord('A')+cp-0x1D468) for cp in range(0x1D468,0x1D482)}|{cp:chr(ord('a')+cp-0x1D41A) for cp in range(0x1D41A,0x1D434)}
out={};SZ={}
for k,p in enumerate(ids):
    if k in SKIP: continue
    j=json.load(open(p+'.json'));c=j['content']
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
