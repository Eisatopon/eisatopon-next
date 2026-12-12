"""c40: Μαθηματικά κατεύθυνσης Γ Λυκείου 6/2013–1/2014. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={14:'νεκρό κύριο περιεχόμενο: και τα 28 αρχεία διαγωνισμάτων στο sygchrono-edu.gr 404',
 24:'νεκρό κύριο περιεχόμενο: το αρχείο στο Dropbox δεν υπάρχει (404)',
 34:'νεότερο διπλότυπο: το θεώρημα και η απόδειξη για τις παράγουσες περιέχονται ολόκληρα στην 2012/07/blog-post_8530.html'}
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
L0=['D:f(x)=\\left(x^2+4x+3\\right)\\cdot e^x','f','f','C_f','C_f','C_f','A(0,f(0))','D:\\left(x^2+4x+3\\right)\\cdot e^x\\ge 7x+3','x\\ge -4+\\sqrt{3}']
L1=['D:3^x+2^x=5^x','f:\\mathbb{R}\\to\\mathbb{R}',"D:f'(x)=-2f(x)",'x\\in\\mathbb{R}','D:g(x)=e^{2x}\\cdot f(x)','\\mathbb{R}','f','f(0)=1','h,\\varphi','\\mathbb{R}',"D:h'(x)+2h(x)=\\varphi'(x)+2\\varphi(x)",'x\\in\\mathbb{R}','h(0)=\\varphi(0)','h=\\varphi']
L2=['D:z=e^x+\\left(1+xe^x\\right)\\cdot i,\\ x\\in\\mathbb{R}','D:\\mathrm{Re}(z)\\le\\mathrm{Im}(z)','x\\in\\mathbb{R}','z','y=x','D:|z-\\overline{z}|']
L3=['D:f(x)=\\frac{e^{\\lambda x}}{x+1},\\ x\\gt -1','\\lambda\\gt 0','f','\\lambda']
L4=['f','f','\\left(-\\frac{\\pi}{2},\\frac{\\pi}{2}\\right)','f(0)=2',"D:f'(x)\\cdot\\cos x=f(x)\\left(\\sin x+\\cos x\\right)",'x\\in\\left(-\\frac{\\pi}{2},\\frac{\\pi}{2}\\right)']
L6=['D:\\ln x+\\frac{1}{x}\\ge 1','x\\gt 0','D:g(x)=\\ln x+\\frac{2}{x}-\\frac{1}{x^2}','\\left(\\frac{1}{e},1\\right)','D:f(x)=e^x\\cdot\\ln x','f']
L7=['f','\\mathbb{R}',"f'(x)\\lt x^2",'x\\in\\mathbb{R}','g(x)=3f(x)-x^3','\\mathbb{R}','f(2)-f(1)\\lt 3','\\xi\\in(1,2)',"D:f'(\\xi)\\lt 3"]
L10=['f','D:f(x)=\\frac{x^3\\cdot 2^x+3\\cdot 2^x-4}{2^x}','f','D:\\lim_{x\\to-\\infty}f(x)','D:\\lim_{x\\to+\\infty}f(x)','D:f(x)=\\kappa','\\mathbb{R}','\\kappa\\in\\mathbb{R}']
L11=['f:\\mathbb{R}\\to\\mathbb{R}','D:\\kappa\\sin^2x=x^2f(x)+\\sqrt{1+\\sin^2x}-\\lambda','x\\in\\mathbb{R}','A\\left(0,\\frac{1}{2}\\right)','\\kappa','\\lambda','\\kappa=1','\\lambda=1','f','D:\\lim_{x\\to 0}\\frac{f(x)}{\\cos x}']
L12=['f','D:f(x)=\\begin{cases}\\dfrac{\\sqrt{x}-1}{x^2-1}+|z+3i|, & \\text{αν } x\\lt 1\\\\[2mm] \\dfrac{1}{4}\\cdot\\dfrac{\\sin(x-1)}{x-1}+|z-1+4i|, & \\text{αν } x\\gt 1\\end{cases}','D:\\lim_{x\\to 1}f(x)','z','\\alpha\\in(0,1)','D:4e^{\\alpha+1}=15\\alpha|z|+1']
L13=['f:\\mathbb{R}\\to\\mathbb{R}','D:z=1+f(2)i','D:|z+9i|=3|z+i|','|z|=3','f^2(2)=8','x_0\\in(0,2)','D:3x_0f^2(x_0)+9=8^{x_0}']
L15=['f','D:f(x)=-2|z|+\\sqrt{2x-3|z|},\\ z\\in\\mathbb{C}','f','f','f','f^{-1}','y=x','z_1','z_2','D:7|z_1-z_2|\\le 2']
L16=['f','D:f(x)=3\\ln 2x+e^{3x}+4x-2','f','D:\\lim_{x\\to 0}f(x)','D:\\lim_{x\\to+\\infty}f(x)','D:f(x)=e^{\\frac{3}{2}}','D:3\\ln 4\\mu-3\\ln\\left(2\\mu^2+2\\right)-4\\left(\\mu^2+1\\right)=e^{3\\left(\\mu^2+1\\right)}-e^{6\\mu}-8\\mu']
L17=['f','D:f(x)=-2x^5-|z|x^3+2|z|^5,\\ x\\in\\mathbb{R},\\ z\\in\\mathbb{C}^*','f','f','D:f(x)=0','(0,|z|)','D:\\lim_{x\\to 0}\\frac{-f(x)+2|z|^5}{\\sin^3x}=1','z']
L18=['f:\\mathbb{R}\\to\\mathbb{R}','D:|3\\sin x-2xf(x)|\\le\\frac{1}{2}x^2','x\\in\\mathbb{R}','D:4f(x)+3f(x+1)=2x^2-2013','x\\in\\mathbb{R}','D:\\lim_{x\\to 0}f(x)','f(1)','f','g(x)=x-1','x_0\\in(0,1)']
ST={0:P0('Η $f(x)=\\left(x^2+4x+3\\right)e^x$: ακρότατα, κυρτότητα, ασύμπτωτες, εφαπτομένη και μια ανισότητα.'),
 1:P0('Η εξίσωση $3^x+2^x=5^x$ και η διαφορική σχέση $f\'=-2f$.'),
 2:P0('Ο μιγαδικός $z=e^x+\\left(1+xe^x\\right)i$: μια ανισότητα, μια ευθεία και ένα σύνολο τιμών.'),
 3:P0('Η $f(x)=\\frac{e^{\\lambda x}}{x+1}$: ελάχιστο και η τιμή του $\\lambda$ που το μεγιστοποιεί.'),
 4:P0('Ο τύπος της $f$ από τη σχέση $f\'(x)\\cos x=f(x)(\\sin x+\\cos x)$ με $f(0)=2$.'),
 5:P0('Μέθοδος: πώς αποδεικνύουμε ότι μια εξίσωση έχει μία, δύο ή περισσότερες ρίζες σε ένα διάστημα.'),
 6:P0('Η $f(x)=e^x\\ln x$: μονοτονία, σύνολο τιμών, κυρτότητα και σημείο καμπής.'),
 7:P0('Αν $f\'(x)\\lt x^2$, τότε η $3f(x)-x^3$ είναι γνησίως φθίνουσα.'),
 8:P0('Το γινόμενο δύο περιττών συναρτήσεων είναι άρτια συνάρτηση: η απόδειξη σε βίντεο.'),
 9:P0('Μια ανισότητα με ολοκληρώματα για συνεχή κυρτή συνάρτηση στο $[0,1]$ (Κίεβο, 2004).'),
 10:P0('Η $f(x)=x^3+3-4\\cdot 2^{-x}$: μονοτονία, όρια και μοναδική ρίζα της $f(x)=\\kappa$.'),
 11:P0('Από μια σχέση με $\\sin^2x$: οι παράμετροι $\\kappa$, $\\lambda$, ο τύπος της $f$ και ένα όριο.'),
 12:P0('Κλαδική συνάρτηση με μέτρα μιγαδικών: γεωμετρικός τόπος και ύπαρξη ρίζας.'),
 13:P0('Συνδυαστικό θέμα: μιγαδικός $z=1+f(2)i$ και ύπαρξη ρίζας με Bolzano.'),
 15:P0('Η $f(x)=-2|z|+\\sqrt{2x-3|z|}$: αντιστροφή και γεωμετρικός τόπος του $z$.'),
 16:P0('Η $f(x)=3\\ln 2x+e^{3x}+4x-2$: μονοτονία, όρια, εξίσωση και εύρεση παραμέτρου.'),
 17:P0('Η $f(x)=-2x^5-|z|x^3+2|z|^5$: μονοτονία, ρίζα και καμπύλη του μιγαδικού $z$.'),
 18:P0('Από $|3\\sin x-2xf(x)|\\le\\frac{x^2}{2}$ και μια συναρτησιακή σχέση: όριο, τιμή και Bolzano.'),
 19:P0('Πού πρέπει να είναι η ευθεία $y=k$ ώστε οι δύο πράσινες επιφάνειες να έχουν ίσα εμβαδά;'),
 20:P0('Ένα αόριστο ολοκλήρωμα με $\\sqrt{x+\\ln x}$.'),
 21:P0('Εμβαδόν επίπεδου χωρίου (§3.7): θεωρία και ασκήσεις.'),
 22:P0('Ποια είναι η μέγιστη τιμή της $x^{\\frac{1}{x}}$; Το πρόβλημα του Steiner.'),
 23:P0('Η παράσταση $x^2+y^2$ δεν παραγοντοποιείται στο $\\mathbb{R}$· στο $\\mathbb{C}$ όμως ναι.'),
 25:P0('Μεγάλες στιγμές των Μαθηματικών: η έννοια της παραγώγου και η εφαπτομένη καμπύλης.'),
 26:P0('Να υπολογιστεί το $\\int_2^4\\frac{\\sqrt{\\ln(9-x)}}{\\sqrt{\\ln(9-x)}+\\sqrt{\\ln(3+x)}}dx$.'),
 27:P0('Διαγώνισμα στους μιγαδικούς αριθμούς.'),
 28:P0('Μπορεί η γραφική παράσταση μιας συνάρτησης να τέμνει την οριζόντια ασύμπτωτή της; Ναι: τέσσερα παραδείγματα.'),
 29:P0('Θέμα από τον διαγωνισμό στη μνήμη Β. Ξανθόπουλου (Μάρτιος 2008).'),
 30:P0('Βιντεομάθημα: εισαγωγή στους γεωμετρικούς τόπους των μιγαδικών αριθμών.'),
 31:P0('Σε κύκλο κέντρου $O$ και ακτίνας $2$, αν $\\angle ABC=30^\\circ$, ποιος μιγαδικός είναι το $A$;'),
 32:P0('Διαγώνισμα στους μιγαδικούς αριθμούς.'),
 33:P0('Όταν οι δύο συναρτήσεις του κριτηρίου παρεμβολής έχουν διαφορετικά όρια, δεν συμπεραίνουμε ότι δεν υπάρχει όριο.'),
 35:P0('Πού χρειάζεται η αρχική συνάρτηση: προβλήματα που απαιτούν πορεία αντίστροφη της παραγώγισης.'),
 36:P0('Το θεώρημα μέσης τιμής του Ολοκληρωτικού Λογισμού, με την απόδειξη.'),
 37:P0('Μια συναρτησιακή ανισότητα στο $\\mathbb{Q}$ (Ουζμπεκιστάν, 2013).'),
 38:P0('Δύο συναρτησιακές εξισώσεις από τον ομοσπονδιακό διαγωνισμό της Αυστρίας (2000, 2001).'),
 39:P0('Ιστορικό σημείωμα: πώς οι Newton και Leibniz έκαναν την παραγώγιση εφαρμογή κανόνων.'),
 40:P0('Δύο ακολουθίες από συναρτησιακές σχέσεις (KöMaL 2013): να βρεθεί το $f(2013)$.'),
 41:P0('Μια συνεχής συνάρτηση διατηρεί πρόσημο ανάμεσα σε δύο διαδοχικές ρίζες της.'),
 42:P0('Να βρεθούν οι $f$ με $f(x)f(y)+f(x+y)=xy$ (Παναφρικανική Ολυμπιάδα 2013).'),
 43:P0('Η τριγωνομετρική (πολική) μορφή ενός μιγαδικού αριθμού.'),
 44:P0('Το κριτήριο της δεύτερης παραγώγου για τα τοπικά ακρότατα, διαισθητικά.'),
 45:P0('Πρόβλημα ακροτάτων με GeoGebra: εισήγηση στο 7ο Πανελλήνιο Συνέδριο για τις ΤΠΕ (2013).'),
 46:P0('Να βρεθούν οι συνεχείς $f$ με $a^3+6\\int_a^b xf(x^3)dx\\ge b^3+3\\int_a^b f^2(x^3)dx$.'),
 47:P0('Ένα ολοκλήρωμα με $f$, $g$ και τις παραγώγους τους, που είναι η παράγωγος του $f\\left(g+\\frac{1}{g}\\right)$.'),
 48:P0('Μια ανισότητα για τις ρίζες της μονάδας: $z^n=1$, $z\\neq 1$.'),
 49:P0('Από την $f(n+1)=n(-1)^{n+1}-2f(n)$ και $f(1)=f(2013)$, να βρεθεί το άθροισμα $f(1)+\\dots+f(2012)$.')}
FULL={}
PRE={0:SUBI(L0),1:SUBI(L1),2:SUBI(L2),3:SUBI(L3),4:SUBI(L4),6:SUBI(L6),7:SUBI(L7),10:SUBI(L10),11:SUBI(L11),12:SUBI(L12),13:SUBI(L13),15:SUBI(L15),16:SUBI(L16),17:SUBI(L17),18:SUBI(L18),
 35:RX(r'<span style="text-align: center;">\'</span>&nbsp;',"'"),20:UNW('mathimatikoi.org'),49:UNW('operedidixe.gr'),
 25:RX(r'<div style="text-align: center;">\n<img [^>]*src="http://www\.bbc\.co\.uk/[^"]*"[^>]*/></div>\n',''),
 30:RX(r'\n<div style="text-align: left;">\nΔείτε επίσης:&nbsp;</div>\n<a href="[^"]*2013/11/bolzano_6\.html">.*?Διαφορικός Λογισμός - Αναλυτική θεωρία και μεθοδολογία ασκήσεων</a></div>','</div>')}
FIMG={}
TY={35:[('ϵ','\\in'),('$c \\in R$','$c \\in \\mathbb{R}$'),('στο $R$','στο $\\mathbb{R}$')],26:[('\\sqrt{ln(','\\sqrt{\\ln(')],36:[('f(t)dt)','f(t)dt'),('ϵ','\\in')],22:[('του της συνάρτησης','της συνάρτησης')],
 23:[('$R$','$\\mathbb{R}$'),('$x,y\\in{R}$','$x,y\\in\\mathbb{R}$'),('$C$','$\\mathbb{C}$')],
 49:[('$f:N^*\\rightarrow{R}$','$f:\\mathbb{N}^*\\rightarrow\\mathbb{R}$'),('$n\\in{N^*}$','$n\\in\\mathbb{N}^*$')]}
GL=[('Nα ','Να '),('Toυ ','Του '),('Tου ','Του '),('Tων ','Των '),('Tα ','Τα '),('Kάντε','Κάντε'),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),('′′′',"'''"),('′′',"''"),('′',"'"),('◦','\\circ '),
    ('\\Re','\\mathbb{R}'),('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/'),('http://eisatopon.blogspot.gr/','https://www.eisatopon.gr/'),('\\mathbb R','\\mathbb{R}')]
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
TITLE={0:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 7: f(x) = (x² + 4x + 3)eˣ',
1:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 6: 3ˣ + 2ˣ = 5ˣ και f′ = −2f',
2:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 5: z = eˣ + (1 + xeˣ)i',
3:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 4: f(x) = e^(λx)/(x + 1)',
4:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 3: f′(x)συνx = f(x)(ημx + συνx)',
5:'📈 Πώς αποδεικνύουμε ότι η f(x) = 0 έχει μία ή περισσότερες ρίζες',
6:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 2: f(x) = eˣ ln x',
7:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 1: f′(x) < x²',
8:'🎥 Το γινόμενο δύο περιττών συναρτήσεων είναι άρτια συνάρτηση',
9:'∫ Συνεχής και κυρτή f στο [0, 1]: μια ανισότητα ολοκληρωμάτων',
10:'📈 Επαναληπτικά θέματα (Κεφ. 2ο), άσκηση 9: f(x) = x³ + 3 − 4·2⁻ˣ',
11:'📈 Επαναληπτικά θέματα (Κεφ. 2ο), άσκηση 8: κημ²x = x²f(x) + √(1 + ημ²x) − λ',
12:'📈 Επαναληπτικά θέματα (Κεφ. 2ο), άσκηση 6: κλαδική συνάρτηση και μιγαδικοί',
13:'📈 Επαναληπτικά θέματα (Κεφ. 2ο), άσκηση 5: z = 1 + f(2)i',
15:'📈 Επαναληπτικά θέματα (Κεφ. 2ο), άσκηση 4: f(x) = −2|z| + √(2x − 3|z|)',
16:'📈 Επαναληπτικά θέματα (Κεφ. 2ο), άσκηση 3: f(x) = 3ln2x + e³ˣ + 4x − 2',
17:'📈 Επαναληπτικά θέματα (Κεφ. 2ο), άσκηση 2: f(x) = −2x⁵ − |z|x³ + 2|z|⁵',
18:'📈 Επαναληπτικά θέματα (Κεφ. 2ο), άσκηση 1: |3ημx − 2xf(x)| ≤ x²/2',
19:'∫ Ισοδύναμες πράσινες επιφάνειες κάτω από την y = 5x − 7x³',
20:'∫ Αόριστο ολοκλήρωμα με √(x + ln x)',
21:'📄 Εμβαδόν επίπεδου χωρίου (§3.7): θεωρία και ασκήσεις',
22:'📈 Το πρόβλημα του Steiner: μέγιστη τιμή της x^(1/x)',
23:'📈 Κι όμως παραγοντοποιείται: x² + y² στο ℂ',
25:'📈 Μεγάλες στιγμές των Μαθηματικών: η έννοια της παραγώγου',
26:'∫ Ορισμένο ολοκλήρωμα από 2 έως 4 με √ln(9 − x) και √ln(3 + x)',
27:'📝 Διαγώνισμα στους μιγαδικούς αριθμούς (2013)',
28:'📈 Συναρτήσεις που τέμνουν τις οριζόντιες ασύμπτωτές τους',
29:'📈 Διαγωνισμός στη μνήμη Β. Ξανθόπουλου (Μάρτιος 2008)',
30:'🎥 Μιγαδικοί αριθμοί: γεωμετρικοί τόποι (μέρος 1ο)',
31:'📈 Μιγαδικός σε κύκλο ακτίνας 2 με ∠ABC = 30°: A(z) = ?',
32:'📝 1ο επαναληπτικό διαγώνισμα στους μιγαδικούς αριθμούς (2013–2014)',
33:'📈 Προσοχή στο κριτήριο παρεμβολής',
35:'∫ Ολοκλήρωμα: Αρχική συνάρτηση (I)',
36:'∫ Θεώρημα Μέσης Τιμής του Ολοκληρωτικού Λογισμού',
37:'📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 63',
38:'📈 Συναρτησιακές σχέσεις - Ασκήσεις 61 - 62',
39:'📈 Ιστορικό σημείωμα - Κανόνες παραγώγισης',
40:'📈 Συναρτησιακές σχέσεις - Ασκήσεις 59 - 60',
41:'📈 Ανάλυση: Διατηρεί πρόσημο',
42:'📈 Ανάλυση: Συναρτησιακές σχέσεις - Άσκηση 58',
43:'📈 Ανάλυση: Τριγωνομετρική Μορφή Μιγαδικού',
44:'📈 Ανάλυση: Το Κριτήριο της Δεύτερης Παραγώγου',
45:'📈 Μέγιστα και ελάχιστα συνάρτησης με GeoGebra: σενάριο διδασκαλίας',
46:'∫ Ολοκλήρωμα: f : ℝ → ℝ',
47:'∫ Ολοκλήρωμα: f, g, f′, g′',
48:'📈 Ανάλυση: Ανισότητα στο ℂ',
49:'📈 Ανάλυση: f(1) = f(2013)'}
D={0:'Η f(x) = (x² + 4x + 3)eˣ: μονοτονία, ολικό ακρότατο, κυρτότητα, ασύμπτωτες, εφαπτομένη στο 0 και μια ανισότητα.',
1:'Η εξίσωση 3ˣ + 2ˣ = 5ˣ και η f με f′ = −2f: η e^(2x)f(x) είναι σταθερή, ο τύπος της f και μια μοναδικότητα.',
2:'Ο μιγαδικός z = eˣ + (1 + xeˣ)i: Re(z) ≤ Im(z), η εικόνα του στην y = x και το σύνολο τιμών του |z − z̄|.',
3:'Η f(x) = e^(λx)/(x + 1), x > −1, έχει ελάχιστο· για ποια τιμή του λ > 0 το ελάχιστο γίνεται μέγιστο;',
4:'Αν f′(x)συνx = f(x)(ημx + συνx) στο (−π/2, π/2) και f(0) = 2, να βρεθεί ο τύπος της f.',
5:'Μέθοδος με το θεώρημα Bolzano και το σύνολο τιμών για να δείξουμε ότι η f(x) = 0 έχει μία, δύο ή περισσότερες ρίζες.',
6:'Η ανισότητα ln x + 1/x ≥ 1, μια μοναδική ρίζα, και η f(x) = eˣ ln x: μονοτονία, σύνολο τιμών, σημείο καμπής.',
7:'Αν f′(x) < x² για κάθε x, η g(x) = 3f(x) − x³ είναι γνησίως φθίνουσα, f(2) − f(1) < 3 και f′(ξ) < 3.',
8:'Η απόδειξη ότι το γινόμενο δύο περιττών συναρτήσεων είναι άρτια συνάρτηση, σε σύντομο βίντεο.',
9:'Για συνεχή κυρτή f στο [0, 1]: (2/5)∫₀¹ f + (2/3)∫₀^(3/5) f ≥ ∫₀^(4/5) f (Κίεβο, 2004).',
10:'Η f(x) = (x³·2ˣ + 3·2ˣ − 4)/2ˣ: γνησίως αύξουσα, όρια στο ±∞ και μία ακριβώς ρίζα της f(x) = κ.',
11:'Από κημ²x = x²f(x) + √(1 + ημ²x) − λ και f(0) = 1/2 βρίσκουμε κ, λ, τον τύπο της f και ένα όριο.',
12:'Κλαδική συνάρτηση με |z + 3i| και |z − 1 + 4i|: γεωμετρικός τόπος του z, ελάχιστη απόσταση και Bolzano.',
13:'Αν z = 1 + f(2)i και |z + 9i| = 3|z + i|, τότε |z| = 3, f²(2) = 8 και μια εξίσωση έχει ρίζα στο (0, 2).',
15:'Η f(x) = −2|z| + √(2x − 3|z|): πεδίο ορισμού, αντιστροφή, γεωμετρικός τόπος του z και 7|z₁ − z₂| ≤ 2.',
16:'Η f(x) = 3ln2x + e³ˣ + 4x − 2: μονοτονία, όρια, η εξίσωση f(x) = e^(3/2) και ο θετικός αριθμός μ.',
17:'Η f(x) = −2x⁵ − |z|x³ + 2|z|⁵: μονοτονία, σύνολο τιμών, ρίζα στο (0, |z|) και η καμπύλη του z.',
18:'Από |3ημx − 2xf(x)| ≤ x²/2 και 4f(x) + 3f(x + 1) = 2x² − 2013: όριο στο 0, το f(1) και Bolzano.',
19:'Για την y = 5x − 7x³ στο 1ο τεταρτημόριο, να βρεθεί το k ώστε οι δύο πράσινες επιφάνειες να έχουν ίσα εμβαδά.',
20:'Να υπολογιστεί ένα αόριστο ολοκλήρωμα με √(x + ln x) στον αριθμητή και τον παρονομαστή.',
21:'Το εμβαδόν επίπεδου χωρίου (§3.7): σημαντικές παρατηρήσεις, θεωρία και ασκήσεις για τη Γ΄ Λυκείου.',
22:'Ποια είναι η μέγιστη τιμή της συνάρτησης f(x) = x^(1/x); Η απάντηση είναι e^(1/e), με τη γραφική παράσταση.',
23:'Η παράσταση x² + y² δεν παραγοντοποιείται στο ℝ, αλλά στο ℂ γράφεται (x + iy)(x − iy).',
25:'Από τον Αρχιμήδη στους Newton και Leibniz: η ιστορία της παραγώγου και του ορισμού της εφαπτομένης καμπύλης.',
26:'Να υπολογιστεί το ολοκλήρωμα από 2 έως 4 της √ln(9 − x)/(√ln(9 − x) + √ln(3 + x)) (UI Freshman 2012).',
27:'Διαγώνισμα στους μιγαδικούς αριθμούς για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε αρχείο τριών σελίδων.',
28:'Μπορεί η γραφική παράσταση μιας συνάρτησης να τέμνει την οριζόντια ασύμπτωτή της; Ναι, με τέσσερα παραδείγματα.',
29:'Θέμα από τον διαγωνισμό στη μνήμη Β. Ξανθόπουλου (2008): εφαπτομένη, μονοτονία και θεώρημα μέσης τιμής.',
30:'Βιντεομάθημα: εισαγωγή στη γεωμετρία των μιγαδικών αριθμών και στην έννοια του γεωμετρικού τόπου.',
31:'Σε κύκλο με κέντρο O και ακτίνα 2 στο μιγαδικό επίπεδο, αν ∠ABC = 30°, να βρεθεί ο μιγαδικός A(z).',
32:'Το 1ο επαναληπτικό διαγώνισμα στους μιγαδικούς αριθμούς (2013–2014) για τα Μαθηματικά Κατεύθυνσης.',
33:'Όταν οι συναρτήσεις του κριτηρίου παρεμβολής έχουν διαφορετικά όρια, δεν λέμε ότι η f δεν έχει όριο.',
35:'Η αρχική συνάρτηση (παράγουσα): τα προβλήματα που απαιτούν πορεία αντίστροφη της παραγώγισης.',
36:'Το θεώρημα μέσης τιμής του Ολοκληρωτικού Λογισμού, με την απόδειξη και τη γεωμετρική ερμηνεία της μέσης τιμής.',
37:'Να βρεθούν οι f: ℚ → ℚ που ικανοποιούν μια συναρτησιακή ανισότητα με τέσσερις μεταβλητές (Ουζμπεκιστάν 2013).',
38:'Δύο συναρτησιακές εξισώσεις από τον ομοσπονδιακό διαγωνισμό της Αυστρίας (2000 και 2001).',
39:'Πώς οι Newton και Leibniz μετέτρεψαν την παραγώγιση σε εφαρμογή κανόνων με το διαφορικό dx.',
40:'Δύο συναρτησιακές σχέσεις από τον διαγωνισμό KöMaL 2013: να υπολογιστεί σε καθεμία το f(2013).',
41:'Μια συνεχής συνάρτηση διατηρεί πρόσημο σε καθένα από τα διαστήματα που ορίζουν οι διαδοχικές ρίζες της.',
42:'Να βρεθούν όλες οι συναρτήσεις f: ℝ → ℝ με f(x)f(y) + f(x + y) = xy (Παναφρικανική Ολυμπιάδα 2013).',
43:'Η τριγωνομετρική ή πολική μορφή ενός μη μηδενικού μιγαδικού: z = ρ(συνθ + iημθ).',
44:'Το κριτήριο της δεύτερης παραγώγου για τοπικό μέγιστο και ελάχιστο, εξηγημένο διαισθητικά με παραβολές.',
45:'Σενάριο διδασκαλίας για ένα πρόβλημα ακροτάτων με GeoGebra: εισήγηση, αρχείο GeoGebra και παρουσίαση.',
46:'Να βρεθούν όλες οι συνεχείς f: ℝ → ℝ με a³ + 6∫xf(x³)dx ≥ b³ + 3∫f²(x³)dx για κάθε a < b.',
47:'Να βρεθεί η τιμή ενός ολοκληρώματος με f, g, f′ και g′ στο [0, 1], αν f(0) = 0, g(0) = π, f(1) = 1004, g(1) = 1.',
48:'Αν z ≠ 1 είναι ρίζα της zⁿ = 1, να αποδειχθεί μια ανισότητα για το |(n − 2)z² − 2(n − 1)z + n|.',
49:'Αν f(n + 1) = n(−1)^(n + 1) − 2f(n) και f(1) = f(2013), να βρεθεί το άθροισμα f(1) + … + f(2012).'}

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
