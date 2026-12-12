"""c41: Μαθηματικά κατεύθυνσης Γ Λυκείου 3–6/2013. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={19:'νεότερο διπλότυπο: ίδια άσκηση (Italy TST 1995, f(x+24) ≤ f(x)+24, f(x+77) ≥ f(x)+77) με την 2013/02/40.html',
 27:'νεκρό κύριο περιεχόμενο: το αρχείο λύσεων στο Dropbox δεν υπάρχει (404)',
 30:'νεκρό κύριο περιεχόμενο: βιβλίο Flash στο Dropbox (404)',
 40:'κενή ανάρτηση: το υλικό (20+20 θέματα) δεν υπάρχει πια, μένει μόνο σύνδεσμος σε ανάρτηση που δεν υπάρχει (404)',
 42:'νεκρό κύριο περιεχόμενο: και τα δύο αρχεία στο Dropbox δεν υπάρχουν (404)',
 43:'νεκρό κύριο περιεχόμενο: και τα 4 αρχεία στο Dropbox δεν υπάρχουν (404)'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'6434609561513920257':'νεότερο διπλότυπο της 2013/04/online.html (c41#35): το ίδιο εργαλείο της Wolfram για ολοκληρώματα'}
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
    c=re.sub(r' style="background-color: #ffe599;[^"]*"','',c)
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
L9=["D:\\left|\\int_0^1 x f(x)\\,dx\\right|\\le\\frac{1}{6}\\max_{x\\in[0,1]}|f'(x)|"]
L10=["D:\\left|\\int_0^1 x^2 f(x)\\,dx\\right|\\le\\frac{1}{6}\\max_{x\\in[0,1]}|f(x)|"]
ST={0:P0('Πράξεις με συνεχείς συναρτήσεις: το θεώρημα και παραδείγματα.'),
 1:P0('Η παράγωγος της συνάρτησης ολοκλήρωμα, $\\frac{d}{dx}\\int_a^x f(t)\\,dt=f(x)$, σε μια εικόνα.'),
 2:P0('Για κυρτή $f$ με $f(0)=0$: $\\int_0^x f(t)dt\\le\\frac{x^2}{2}f\'(x)$.'),
 3:P0('Υπάρχει $f:\\mathbb{Z}\\to\\mathbb{Z}$ με $f(f(x))+f(x)+x=0$;'),
 4:P0('Μια συλλογή 678 χειρόγραφων λυμένων ασκήσεων στα ολοκληρώματα, σε αρχείο PDF.'),
 5:P0('Αν $\\int_{-1}^1x^2f(x)dx=0$, τότε $\\int_{-1}^1f^2\\ge\\frac98\\left(\\int_{-1}^1f\\right)^2$.'),
 6:P0('Αν $\\int_a^b f=0$, υπάρχει $c$ με $f\'(c)\\int_c^b g+g\'(c)\\int_c^b f=2f(c)g(c)$.'),
 7:P0('Το θεώρημα μέσης τιμής του Διαφορικού Λογισμού και η γεωμετρική του ερμηνεία.'),
 8:P0('Αν η $f$ είναι μονότονη και η $F(x)=\\int_0^x f$ παραγωγίσιμη, τότε η $f$ είναι συνεχής.'),
 9:P0('Αν $f(1)=0$, τότε $\\left|\\int_0^1xf(x)dx\\right|\\le\\frac16\\max|f\'|$.'),
 10:P0('Αν $\\int_0^1xf(x)dx=0$, τότε $\\left|\\int_0^1x^2f(x)dx\\right|\\le\\frac16\\max|f|$.'),
 11:P0('Σχόλιο για τα θέματα των Πανελλαδικών 2013 στα Μαθηματικά Κατεύθυνσης.'),
 12:P0('Η συζήτηση για τα θέματα των Πανελλαδικών 2013 στο mathematica.gr, με λύσεις και σχόλια.'),
 13:P0('Τα θέματα και οι λύσεις των Πανελλαδικών 2013 στα Μαθηματικά Κατεύθυνσης, σε βίντεο.'),
 14:P0('Το ερώτημα Β3 των Πανελλαδικών 2013 σε βιβλίο Γυμνασίου του 1976.'),
 15:P0('Να βρεθεί η ελάχιστη τιμή της $f(x)=2^x-4^x+6^x-8^x-9^x+12^x$.'),
 16:P0('Μια δύσκολη εκθετική εξίσωση με πολυώνυμο τετάρτου βαθμού.'),
 17:P0('Μιγαδικοί πάνω στον μοναδιαίο κύκλο με ακέραια αθροίσματα δυνάμεων.'),
 18:P0('Χιούμορ: τα «θέματα» που «διέρρευσαν» πριν από τις Πανελλαδικές 2013.'),
 20:P0('Βρείτε το λάθος στον παρακάτω «υπολογισμό» του $\\int\\tan x\\,dx$ με παραγοντική ολοκλήρωση.'),
 21:P0('Βρείτε το λάθος στον παρακάτω «υπολογισμό» ενός ορισμένου ολοκληρώματος της $\\tan x$.'),
 22:P0('Βρείτε το λάθος στην «απόδειξη» ότι η παράγωγος του $x^2$ είναι $x$, δηλαδή ότι $2=1$.'),
 23:P0('Να υπολογιστεί το $\\lim_{x\\to 0}\\left(\\frac{\\arcsin x}{x}\\right)^{\\frac{1}{x^2}}$.'),
 24:P0('Ο τύπος της ολοκλήρωσης κατά παράγοντες και η γεωμετρική του ερμηνεία.'),
 25:P0('Από $\\int_0^1 ff\'=0$ και $\\int_0^1 f^2f\'=18$ να βρεθεί το $\\int_0^1 f^4f\'$ (HMMT 2005).'),
 26:P0('Αν $f(x-1)+f(x+1)\\ge x+f(x)$, πόση είναι η ελάχιστη τιμή του $\\int_1^{2005}f$; (HMMT 2005)'),
 28:P0('Μια συλλογή 150 επαναληπτικών θεμάτων στα Μαθηματικά Κατεύθυνσης, σε αρχείο PDF.'),
 29:P0('Μιγαδικοί στον μοναδιαίο κύκλο που σχηματίζουν οξυγώνιο τρίγωνο: είναι ισόπλευρο.'),
 31:P0('Θέματα προσομοίωσης Μαθηματικών 2013 με τις λύσεις τους.'),
 32:P0('Οι συνεχείς $f$ με $\\left(a^2+ab+b^2\\right)\\int_a^bf=3\\int_a^bx^2f$ (Ρουμανία 2013).'),
 33:P0('Δύο θέματα για παραγωγίσιμες και κυρτές συναρτήσεις (Ρουμανία 2013).'),
 34:P0('Για $0\\lt a\\lt b$: $\\frac{1}{b-a}\\int_a^b\\left(\\ln\\frac{b}{x}\\right)^2dx\\lt 2$.'),
 35:P0('Ένα εργαλείο για τον υπολογισμό ολοκληρωμάτων online, από τη Wolfram.'),
 36:P0('Αν $f\\left(\\frac12\\right)=0$, τότε $\\int_0^1 f\'^2\\ge 12\\left(\\int_0^1 f\\right)^2$ (Ρουμανία 2008).'),
 37:P0('Η άσκηση του μήνα (Απρίλιος 2013): ένα πλήρες 4ο θέμα.'),
 38:P0('Χιούμορ: η «απόδειξη» ότι η παράγωγος του $x^2$ είναι $x$. Πού είναι το λάθος;'),
 39:P0('Να υπολογιστεί το $\\int_0^1\\frac{x^2+x+1}{x^4+x^3+x^2+x+1}dx$.'),
 41:P0('Αν $f\\ge 0$, $f\'\\le 0$, $f\'\'\\le f$ και $f(0)=1$, τότε $f\'(0)\\ge-\\sqrt2$.'),
 44:P0('Δύο χωρία ανάμεσα στις $\\frac{1}{x^3+1}$ και $\\frac{x}{x^3+1}$ έχουν ίσα εμβαδά.'),
 45:P0('Η $e^x$ που ισούται με την παράγωγό της.'),
 46:P0('Ελάχιστες και μέγιστες τιμές ολοκληρωμάτων με παράμετρο (Ιαπωνία 2006).'),
 47:P0('Η $\\sin\\frac{1}{x}$ δεν έχει όριο στο $0$: ταλαντώνεται πάρα πολύ.'),
 48:P0('Ένα ολοκλήρωμα από μια διαφορική σχέση της $f$.'),
 49:P0('Για ποιο $k$ το $\\int_0^\\pi f(x)dx$ γίνεται ελάχιστο, αν $f(x)=1+k\\int f(t)\\sin(x-t)dt$;')}
FULL={}
PRE={9:SUBI(L9),10:SUBI(L10),
 4:UNW('pavtryfon/category'),
 31:UNW('dropbox.com/s/dmoly4heyuxfxh8'),
 37:UNW('dl.dropbox.com/u/77659381'),
 7:RX(r'\n<div class="separator" style="clear: both; text-align: left;">\nΚάντε κλικ <a href="http://www\.enallax\.com[^"]*">εδώ</a>\.</div>',''),
 35:RX(r'Κάντε κλικ <a href="http://integrals\.wolfram\.com/index\.jsp">εδώ</a>\.',r'Κάντε κλικ <a href="https://www.wolframalpha.com/calculators/integral-calculator">εδώ</a>. Ο παλιός Wolfram Mathematica Online Integrator λειτουργεί πλέον ως Integral Calculator του Wolfram|Alpha.')}
FIMG={}
TY={10:[('Let $f : [a, b] → R$','Έστω $f : [0, 1] → R$')],
 41:[('στο διάστημα $(0,1)$','στο διάστημα $[0,+\\infty)$')],
 25:[('συνεχής συνάρτηση. Αν','συνάρτηση με συνεχή παράγωγο. Αν')],
 26:[('η ελάχιστη του ολοκληρώματος','η ελάχιστη τιμή του ολοκληρώματος')],
 49:[('$f(x) συνεχής','$f(x)$ συνεχής')],
 2:[('κυρτή συνάρτηση, με $f(0) = 0$','παραγωγίσιμη και κυρτή συνάρτηση, με $f(0) = 0$')],
 23:[('sin^{-1}x','\\arcsin x')],
 47:[('sin (','\\sin (')]}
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
TITLE={0:'📈 Ανάλυση: Πράξεις με συνεχείς συναρτήσεις',
1:'∫ Παράγωγος της συνάρτησης ολοκλήρωμα',
2:'∫ Ολοκλήρωμα: f κυρτή',
3:'📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 57',
4:'∫ Συλλογή 678 λυμένων ασκήσεων στα ολοκληρώματα (PDF)',
5:'∫ Ολοκλήρωμα: f: [−1, 1] → ℝ',
6:'∫ Ολοκλήρωμα: ∫(a→b) f(x)dx = 0',
7:'📈 Θεώρημα μέσης τιμής διαφορικού λογισμού (ΘΜΤ)',
8:'∫ Ολοκλήρωμα: f και F',
9:'∫ Ολοκλήρωμα: f(1) = 0',
10:'∫ Ολοκλήρωμα: f : [0, 1] → ℝ',
11:'📰 Πανελλαδικές 2013: σχόλιο για τα θέματα των Μαθηματικών Κατεύθυνσης',
12:'📰 Πανελλαδικές 2013: η συζήτηση για τα θέματα στο mathematica.gr',
13:'🎥 Πανελλαδικές 2013: θέματα και λύσεις στα Μαθηματικά Κατεύθυνσης',
14:'📈 Πανελλαδικές 2013: το ερώτημα Β3 σε βιβλίο του 1976',
15:'📈 Ανάλυση: fₘᵢₙ',
16:'🧮 Άλγεβρα: Δύσκολη εξίσωση',
17:'📈 Ανάλυση: z₁, z₂, z₃',
18:'😄 Τα «θέματα» που «διέρρευσαν» πριν από τις Πανελλαδικές 2013',
20:'∫ Ολοκλήρωμα: Βρείτε το λάθος (ΙV)',
21:'∫ Ολοκλήρωμα: Βρείτε το λάθος (ΙΙ)',
22:'📈 Ανάλυση: Βρείτε το λάθος (Ι)',
23:'📈 Ανάλυση: Δύσκολος De L΄ Hospital',
24:'∫ Ολοκλήρωση κατά παράγοντες',
25:'∫ Ολοκλήρωμα: f : ℝ → ℝ',
26:'∫ ∫(1→2005)f(x) dx',
28:'📚 150 επαναληπτικά θέματα στα Μαθηματικά Κατεύθυνσης (PDF)',
29:'📈 Ανάλυση: Ισόπλευρο Τρίγωνο',
31:'📝 Θέματα προσομοίωσης Μαθηματικών 2013 (Δωδεκάνησα)',
32:'📈 Ανάλυση: f:ℝ→ℝ',
33:'📈 Ανάλυση: Παραγωγίσιμη και κυρτή',
34:'∫ Ολοκλήρωμα: 0 < a < b',
35:'∫ Ολοκλήρωμα: Υπολογίστε ολοκληρώματα online',
36:'∫ Ολοκλήρωμα: f: [0,1]→ℝ',
37:'📈 Ανάλυση: Η Άσκηση του Μήνα - Απρίλιος 2013',
38:'📈 Ανάλυση: d/dx(x²) =?',
39:'∫ Ορισμένο ολοκλήρωμα (43)',
41:"📈 Ανάλυση: f'(0) ≥ −√2",
44:'📈 Ανάλυση: Νεότερη ισεμβαδικότητα',
45:'📈 Ανάλυση: y = eˣ',
46:'∫ Ολοκλήρωμα: 4 και 1',
47:'📈 Μια συνάρτηση που ταλαντώνεται πάρα πολύ για να έχει όριο',
48:'∫ Ολοκλήρωμα: ∫(0→1)',
49:'∫ Ολοκλήρωμα: ∫(0→π)f(x)dx'}
D={0:'Αν οι f, g είναι συνεχείς στο x₀, συνεχείς είναι και οι f + g, cf, fg, f/g, |f| και η ν-οστή ρίζα της f, με παραδείγματα.',
1:'Η παράγωγος της συνάρτησης ολοκλήρωμα: η παράγωγος του ∫ₐˣ f(t)dt ισούται με f(x), σε μια εικόνα.',
2:'Αν η f: [0, 1) → ℝ είναι παραγωγίσιμη και κυρτή με f(0) = 0, τότε ∫₀ˣ f(t)dt ≤ (x²/2)f′(x).',
3:'Υπάρχει συνάρτηση f: ℤ → ℤ τέτοια ώστε f(f(x)) + f(x) + x = 0 για κάθε ακέραιο x;',
4:'Μια συλλογή 678 χειρόγραφων λυμένων ασκήσεων στα ολοκληρώματα της Γ΄ Λυκείου, κυρίως από παλιά βιβλία.',
5:'Αν η f είναι συνεχής στο [−1, 1] και ∫x²f(x)dx = 0, τότε ∫f² ≥ (9/8)(∫f)². Η σταθερά 9/8 είναι η καλύτερη.',
6:'Αν f, g παραγωγίσιμες στο [a, b] και ∫ₐᵇ f = 0, υπάρχει c με f′(c)∫_c^b g + g′(c)∫_c^b f = 2f(c)g(c).',
7:'Το θεώρημα μέσης τιμής (Lagrange) του Διαφορικού Λογισμού και η γεωμετρική του ερμηνεία, σε μια εικόνα.',
8:'Αν η f είναι μονότονη και η F(x) = ∫₀ˣ f(t)dt είναι παραγωγίσιμη, να αποδειχθεί ότι η f είναι συνεχής.',
9:'Αν η f είναι παραγωγίσιμη στο [0, 1] με f(1) = 0, τότε |∫₀¹ x f(x)dx| ≤ (1/6) max|f′(x)|.',
10:'Αν η f είναι συνεχής στο [0, 1] με ∫₀¹ x f(x)dx = 0, τότε |∫₀¹ x² f(x)dx| ≤ (1/6) max|f(x)|.',
11:'Σχόλιο για τα θέματα των Πανελλαδικών 2013 στα Μαθηματικά Κατεύθυνσης και τη δυσκολία του ερωτήματος Β3.',
12:'Η συζήτηση στο mathematica.gr για τα θέματα των Πανελλαδικών 2013, με λύσεις και σχόλια για τη δυσκολία τους.',
13:'Βίντεο με τα θέματα και τις λύσεις των Πανελλαδικών 2013 στα Μαθηματικά Κατεύθυνσης.',
14:'Το ερώτημα Β3 των Πανελλαδικών 2013 στα Μαθηματικά Κατεύθυνσης, όπως εμφανίζεται σε βιβλίο Γυμνασίου του 1976.',
15:'Να βρεθεί η ελάχιστη τιμή της συνάρτησης f(x) = 2ˣ − 4ˣ + 6ˣ − 8ˣ − 9ˣ + 12ˣ (Titu Andreescu).',
16:'Να λυθεί η εξίσωση 2ˣ + 2⁻ˣ + 3ˣ + 3⁻ˣ + (2/3)ˣ + (2/3)⁻ˣ = 9x⁴ − 7x² + 6 (Mihaly Bencze).',
17:'Αν |z₁| = |z₂| = |z₃| = 1 και τα z₁ᵏ + z₂ᵏ + z₃ᵏ είναι ακέραιοι για k = 1, 2, 3, τότε z₁¹² = z₂¹² = z₃¹².',
18:'Μια χιουμοριστική παρωδία θεμάτων Πανελλαδικών (2013): Fermat, σχετικότητα και η κότα με το αβγό.',
20:'Με παραγοντική ολοκλήρωση του ∫εφx dx καταλήγουμε στο 0 = −1. Πού βρίσκεται το λάθος;',
21:'Με παραγοντική ολοκλήρωση ενός ορισμένου ολοκληρώματος της εφx καταλήγουμε στο 0 = −1. Πού είναι το λάθος;',
22:'Γράφοντας το x² ως άθροισμα x φορές του x, «αποδεικνύουμε» ότι 2 = 1. Πού βρίσκεται το λάθος;',
23:'Να υπολογιστεί το όριο στο 0 της (τοξημx/x)^(1/x²). Ένα δύσκολο όριο με τον κανόνα De l’Hospital.',
24:'Ο τύπος της ολοκλήρωσης κατά παράγοντες για ορισμένα ολοκληρώματα και η γεωμετρική του ερμηνεία με εμβαδά.',
25:'Αν ∫₀¹ f(x)f′(x)dx = 0 και ∫₀¹ f(x)²f′(x)dx = 18, πόσο είναι το ∫₀¹ f(x)⁴f′(x)dx; (HMMT 2005)',
26:'Αν η f είναι συνεχής με f(x − 1) + f(x + 1) ≥ x + f(x), να βρεθεί η ελάχιστη τιμή του ∫₁²⁰⁰⁵ f(x)dx.',
28:'Μια συλλογή 150 επαναληπτικών ασκήσεων στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε αρχείο PDF.',
29:'Αν τα z₁, z₂, z₃ είναι στον μοναδιαίο κύκλο και ικανοποιούν μια σχέση, το οξυγώνιο τρίγωνό τους είναι ισόπλευρο.',
31:'Θέματα προσομοίωσης Μαθηματικών 2013 για τη Γ΄ Λυκείου, με το πρόγραμμα δημοσίευσης και τις λύσεις.',
32:'Να βρεθούν οι συνεχείς f με (a² + ab + b²)∫ₐᵇ f = 3∫ₐᵇ x²f για κάθε a, b (Ρουμανία 2013).',
33:'Για παραγωγίσιμη κυρτή f ≥ 0 με f(x) ≤ x ισχύει f′(x) ≤ 1· και οι f με f′(x)f(f(x)) = x (Ρουμανία 2013).',
34:'Αν 0 < a < b, να αποδειχθεί ότι η μέση τιμή της (ln(b/x))² στο [a, b] είναι μικρότερη από 2.',
35:'Το online εργαλείο της Wolfram για τον υπολογισμό ολοκληρωμάτων, σήμερα ως Integral Calculator του Wolfram|Alpha.',
36:'Αν η f′ είναι συνεχής στο [0, 1] και f(1/2) = 0, τότε ∫₀¹ (f′)² ≥ 12(∫₀¹ f)² (Ρουμανία 2008).',
37:'Η άσκηση του μήνα (Απρίλιος 2013): συνεχής f με f(ℝ) = (0, +∞), μονοτονία, όρια και ολοκληρώματα.',
38:'Μια χιουμοριστική «απόδειξη» ότι η παράγωγος του x² είναι x. Πού βρίσκεται το λάθος;',
39:'Να υπολογιστεί το ολοκλήρωμα από 0 έως 1 της (x² + x + 1)/(x⁴ + x³ + x² + x + 1).',
41:'Αν f(0) = 1, f ≥ 0, f′ ≤ 0 και f″ ≤ f για κάθε x ≥ 0, να αποδειχθεί ότι f′(0) ≥ −√2 (ISI 2011).',
44:'Τα δύο χωρία ανάμεσα στις καμπύλες 1/(x³ + 1) και x/(x³ + 1) από 1/2 έως 2 έχουν ίσα εμβαδά.',
45:'Η συνάρτηση y = eˣ ισούται με την παράγωγό της: ένα απόφθεγμα του Francois le Lionnais.',
46:'Ελάχιστες και μέγιστες τιμές ολοκληρωμάτων που εξαρτώνται από μια παράμετρο (Ιαπωνία 2006).',
47:'Η y = ημ(1/x) δεν έχει όριο όταν το x τείνει στο 0 από οποιαδήποτε πλευρά: οι τιμές της ταλαντώνονται.',
48:'Αν f = −f″ − (4x − 2)f′ με f(0) = a και f(1) = b, να υπολογιστεί το ∫₀¹ f(x)(x² − x)dx.',
49:'Αν f(x) = 1 + k∫f(t)ημ(x − t)dt, για ποια τιμή του k γίνεται ελάχιστο το ∫₀^π f(x)dx;'}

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
        if '#cc0000' in c[:800] and BLK.search(c):
            m=BLK.search(c);i=m.start();c=c[:i]+ST[k]+c[i:]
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
