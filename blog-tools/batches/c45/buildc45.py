"""c45: Μαθηματικά κατεύθυνσης Γ Λυκείου 5–9/2012. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={1:'νεκρό κύριο περιεχόμενο: και τα 8 PDF στο netsuccess.gr δεν υπάρχουν (404)',
 18:'νεκρό κύριο περιεχόμενο: το PDF των επαναληπτικών θεμάτων στο Dropbox δεν υπάρχει (404)',
 27:'νεκρό κύριο περιεχόμενο: το διαγώνισμα στο Dropbox δεν υπάρχει (404)',
 28:'νεκρό κύριο περιεχόμενο: το τυπολόγιο στο Dropbox δεν υπάρχει (404)',
 29:'νεκρό κύριο περιεχόμενο: το PDF για τους γεωμετρικούς τόπους στο Dropbox δεν υπάρχει (404)',
 39:'νεκρό κύριο περιεχόμενο: το PDF για τις συναρτήσεις Möbius στο Dropbox δεν υπάρχει (404)',
 41:'νεκρό κύριο περιεχόμενο: το PDF με τις 180 ασκήσεις στο 4lyk-kardits δεν υπάρχει (404)',
 46:'νεκρό κύριο περιεχόμενο: η παρουσίαση στο SlideShare δεν υπάρχει (404)',
 49:'νεκρό κύριο περιεχόμενο: ο ιστότοπος jpsihogios.gr δεν υπάρχει πια (όλα τα αρχεία) και το megaupload έχει κλείσει'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'2210877561667582183':'νεότερο διπλότυπο (c44#23, «f = g») της 2012/05/blog-post_4643.html (c45#47): η ίδια άσκηση (Ρουμανία 1997)',
 '8978591538065831566':'νεότερο διπλότυπο (c41#20, «Βρείτε το λάθος (ΙV)») της 2012/09/0-1.html (c45#9): το ίδιο «0 = −1» με ∫tan x dx',
 '4843501710781752965':'νεότερο διπλότυπο της 2012/07/rolle.html (c45#34): το θεώρημα Rolle και η γεωμετρική του ερμηνεία',
 '5546846908317435226':'νεότερο διπλότυπο της 2012/07/blog-post_2167.html (c45#33): το θεώρημα μέσης τιμής και η γεωμετρική του ερμηνεία'}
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
ST={0:P0('Η απόδειξη του θεωρήματος Rolle, σε μια εικόνα.'),
 2:P0('Η απόδειξη του θεωρήματος μέσης τιμής του διαφορικού λογισμού, σε μια εικόνα.'),
 3:P0('Το 3ο θέμα των επαναληπτικών Πανελλαδικών εξετάσεων 2005 στα Μαθηματικά κατεύθυνσης.'),
 4:P0('Επτά προτεινόμενα επαναληπτικά διαγωνίσματα στα Μαθηματικά, σε αρχεία PDF.'),
 5:P0('Οι ασκήσεις της Α΄ ομάδας του σχολικού βιβλίου στον ρυθμό μεταβολής.'),
 6:P0('Ο ρυθμός μεταβολής: ορισμός και παραδείγματα από το σχολικό βιβλίο.'),
 7:P0('Ο υπολογισμός του $\\int 2^x\\,dx$ βήμα προς βήμα.'),
 8:P0('Πλήρης μελέτη και γραφική παράσταση της $f(x)=x^4-4x^3+11$.'),
 9:P0('Ένας «υπολογισμός» με παραγοντική ολοκλήρωση που καταλήγει στο $0=-1$. Πού είναι το λάθος;'),
 10:P0('Τα βήματα για τη μελέτη και τη χάραξη της γραφικής παράστασης μιας συνάρτησης.'),
 11:P0('Κύκλος και μεσοκάθετος στο μιγαδικό επίπεδο: οι εξισώσεις $|z-z_0|=ρ$ και $|z-z_1|=|z-z_2|$.'),
 12:P0('Διαφορικές εξισώσεις: ορισμός, τάξη, λύσεις και ειδικές μορφές πρώτης τάξης.'),
 13:P0('Ιστορικό σημείωμα για τις έννοιες της συνάρτησης, του ορίου και της συνέχειας.'),
 14:P0('Γιατί στους μιγαδικούς αριθμούς δεν ορίζεται διάταξη.'),
 15:P0('Πώς γεννήθηκαν οι μιγαδικοί αριθμοί: οι εξισώσεις τρίτου βαθμού και ο τύπος Cardano.'),
 16:P0('Γινόμενο και πηλίκο μιγαδικών σε τριγωνομετρική μορφή και το θεώρημα De Moivre.'),
 17:P0('Γενικές ασκήσεις της Γ΄ ομάδας του σχολικού βιβλίου στις παραγώγους.'),
 19:P0('Η υπερβολή στο μιγαδικό επίπεδο: $\\left||z-z_1|-|z-z_2|\\right|=2α$.'),
 20:P0('Η έλλειψη στο μιγαδικό επίπεδο: $|z-z_1|+|z-z_2|=2α$.'),
 21:P0('Ισόπλευρο, ισοσκελές και ορθογώνιο τρίγωνο με κορυφές τις εικόνες μιγαδικών.'),
 22:P0('Όταν $z\\overline{z}=ρ$: η αντικατάσταση $\\overline{z}=\\frac{ρ}{z}$.'),
 23:P0('Η ισότητα $z^ν+\\overline{z}^ν=2\\mathrm{Re}(z^ν)$.'),
 24:P0('Άθροισμα και γινόμενο των μιγαδικών ριζών μιας δευτεροβάθμιας εξίσωσης.'),
 25:P0('Η ανισότητα $\\cos x\\le\\frac{\\sin x}{x}\\le\\frac{1}{\\cos x}$ και το όριο $\\lim_{x\\to0}\\frac{\\sin x}{x}=1$.'),
 26:P0('Η γεωμετρική παράσταση των μιγαδικών αριθμών στο μιγαδικό επίπεδο.'),
 30:P0('Το όρισμα και το πρωτεύον όρισμα ενός μιγαδικού αριθμού.'),
 31:P0('Το θεώρημα για την κυρτότητα μέσω της δεύτερης παραγώγου, με παραδείγματα.'),
 32:P0('Ο ορισμός της κυρτής και της κοίλης συνάρτησης.'),
 33:P0('Το θεώρημα μέσης τιμής του διαφορικού λογισμού, με γεωμετρική ερμηνεία και παράδειγμα.'),
 34:P0('Το θεώρημα Rolle, με γεωμετρική ερμηνεία και παράδειγμα.'),
 35:P0('Αρχική συνάρτηση ή παράγουσα: ορισμός, θεώρημα και παραδείγματα.'),
 36:P0('Είναι οι αριθμοί $e^{\\pi}$ και $\\pi^{e}$ ίσοι; Όχι, αλλά είναι πολύ κοντά.'),
 37:P0('Οι περιττές συναρτήσεις: ορισμός, πεδίο ορισμού και ιδιότητες.'),
 38:P0('Μια εργασία για την παράγωγο της αντίστροφης συνάρτησης.'),
 40:P0('Να υπολογιστεί το ολοκλήρωμα $\\int\\frac{dx}{x^4+1}$.'),
 42:P0('Τα θέματα και οι απαντήσεις των επαναληπτικών Πανελλαδικών 2012 σε όλα τα μαθήματα.'),
 43:P0('Το ιστορικό σχολικό βιβλίο «Ανάλυση Γ΄ Λυκείου» του ΟΕΔΒ (1992).'),
 44:P0('Αν $\\int_0^xf=\\int_0^{ax}f+\\int_0^{bx}f$ με $a+b&lt;1$, τότε $f=0$ (Ρουμανία 1998).'),
 45:P0('Αν $f(2)+f(5)&lt;7&lt;f(3)+f(4)$, υπάρχουν $u,v$ με $u+v=7$ και $f(u)+f(v)=7$ (Ρουμανία 1997).'),
 47:P0('Αν $f(g^{-1}(x))+g(f^{-1}(x))=2x$ και $f(ξ)=g(ξ)$, τότε $f=g$ (Ρουμανία 1997).'),
 48:P0('Από $xf(x)\\ge\\int_0^xf$ και μια συνθήκη συμμετρίας προκύπτει ότι η $f$ είναι σταθερή.')}
FULL={7:lambda c:'<div style="text-align: center;">$\\displaystyle\\int 2^x\\,dx=\\int\\left(e^{\\ln 2}\\right)^x dx=\\int e^{x\\ln 2}\\,dx$</div>\n<div style="text-align: justify;">Θέτουμε $u=x\\ln 2$, οπότε $du=\\ln 2\\,dx$, και αντικαθιστούμε:</div>\n<div style="text-align: center;">$\\displaystyle\\int e^{x\\ln 2}\\,dx=\\int e^{u}\\frac{du}{\\ln 2}=\\frac{1}{\\ln 2}\\int e^{u}\\,du=\\frac{1}{\\ln 2}e^{u}+c$</div>\n<div style="text-align: justify;">Αντικαθιστούμε πάλι:</div>\n<div style="text-align: center;">$\\displaystyle\\int 2^x\\,dx=\\frac{1}{\\ln 2}e^{x\\ln 2}+c=\\frac{1}{\\ln 2}\\left(e^{\\ln 2}\\right)^x+c=\\frac{2^x}{\\ln 2}+c$.</div>',
 9:lambda c:'<div style="text-align: justify;">Έχουμε</div>\n<div style="text-align: center;">$\\displaystyle\\int\\tan x\\,dx=\\int\\frac{\\sin x}{\\cos x}\\,dx=\\int\\frac{1}{\\cos x}\\cdot\\sin x\\,dx$.</div>\n<div style="text-align: justify;">Με ολοκλήρωση κατά παράγοντες, με $u=\\frac{1}{\\cos x}$ και $v=-\\cos x$ (οπότε $u\'=\\frac{\\sin x}{\\cos^2 x}$ και $v\'=\\sin x$), παίρνουμε</div>\n<div style="text-align: center;">$\\displaystyle\\int\\tan x\\,dx=\\frac{1}{\\cos x}\\cdot(-\\cos x)-\\int(-\\cos x)\\frac{\\sin x}{\\cos^2 x}\\,dx=-1+\\int\\tan x\\,dx$</div>\n<div style="text-align: justify;">και με διαγραφή του $\\int\\tan x\\,dx$ από τα δύο μέλη έχουμε</div>\n<div style="text-align: center;">$0=-1$!</div>\n<div style="text-align: justify;">Πού βρίσκεται το λάθος;</div>'}
PRE={42:RX(r'http://www\.kelafas\.gr/themata\.html\?filename=([^"]+)',r'https://www.kelafas.gr/images/stories/Panellinies/\1'),
 40:RX(r'<div style="text-align: left;">Δείτε τη λύση&nbsp;<a href="https://dl\.dropbox\.com/u/77659381/problem\.pdf" target="_blank">εδώ</a>\.</div>',''),
 36:RX(r'(<span style="font-size: large;">\$e\^ π ≅ π\^e\$</span></div>)',r'\1<div style="text-align: justify;">Οι δύο αριθμοί είναι κοντά αλλά δεν είναι ίσοι: $e^{\\pi}\\approx 23{,}14$ και $\\pi^{e}\\approx 22{,}46$, άρα $e^{\\pi}&gt;\\pi^{e}$.</div>')}
FIMG={40:{0:'<div style="text-align: center;">$\\displaystyle\\int\\frac{dx}{x^4+1}$</div>'},
 6:{0:'<div style="text-align: center;">$\\displaystyle\\lim_{t\\to t_0}\\frac{S(t)-S(t_0)}{t-t_0}=S\'(t_0)$.</div>'},
 16:{0:'<div style="text-align: center;">$z^ν=ρ^ν[συν(νθ)+iημ(νθ)]$.</div>'}}
TY={ 45:[('$a, b, c, d<span style="text-align: justify;">\\inR$</span>','$a, b, c, d\\in\\mathbb{R}$'),('$u, v<span style="text-align: justify;">\\in$R</span>','$u, v\\in\\mathbb{R}$')],
 11:[('τμήματος $KΛ$','τμήματος $AB$')],
 14:[('$₵$','$\\mathbb{C}$'),('από το $N$ στο $Z$','από το $\\mathbb{N}$ στο $\\mathbb{Z}$'),('από το $Z$ στο $Q$ και από το $Q$ στο $R$','από το $\\mathbb{Z}$ στο $\\mathbb{Q}$ και από το $\\mathbb{Q}$ στο $\\mathbb{R}$'),('από το $R$ στο','από το $\\mathbb{R}$ στο'),('ισχύουν στο $R$','ισχύουν στο $\\mathbb{R}$')],
 15:[('(\\frac{p}{3})^2$','(\\frac{p}{3})^3$')],
 16:[('{συνθ^2_2+iημθ^2_2}','{συν^2θ_2+ημ^2θ_2}')],
 17:[('εισφορά $30004 δρχ.','εισφορά $3000$ δρχ.'),('Αν είναι παραγωγίσιμες συναρτήσεις','Αν $f, g$ είναι παραγωγίσιμες συναρτήσεις'),('για κάθε $x_0ϵ R$','για κάθε $x\\in\\mathbb{R}$')],
 20:[('$\\mid{z-z_1}\\mid$ +&nbsp;$\\mid{z-z_1}\\mid$ = $2α$','$\\mid{z-z_1}\\mid$ +&nbsp;$\\mid{z-z_2}\\mid$ = $2α$')],
 22:[('$ρ\\in{R^*}$','$ρ&gt;0$')],
 24:[('της εξίσωσης $az^2+βz+γ=0$, στο σύνολο $C$ των μιγαδικών αριθμών,','της εξίσωσης $αz^2+βz+γ=0$ με $α,β,γ\\in\\mathbb{R}$, $α\\neq0$ και διακρίνουσα $Δ&lt;0$ (οπότε $z_2=\\overline{z_1}$),')],
 25:[('$\\frac{1}{cosx}\\leq\\frac{sinx}{x}\\leq{cosx}$ &nbsp;','$\\cos x\\leq\\frac{\\sin x}{x}\\leq\\frac{1}{\\cos x}$, για $0&lt;|x|&lt;\\frac{\\pi}{2}$ &nbsp;'),('\\lim_{x \\to 0}\\frac{sinx}{x}=1','\\lim_{x \\to 0}\\frac{\\sin x}{x}=1')],
 33:[('$f΄(ξ) =','$f\'(ξ) =')],
 36:[('Μια μαθηματική σύμπτωση?','Μια μαθηματική σύμπτωση;')],
 37:[('τότε ανήκει και το διάστημα $(-6,2]$','τότε ανήκει και το διάστημα $(-6,-2]$'),('ως προε τον','ως προς τον')],
 44:[('ισχύει:$$\\int\\limits_0^{x}f(t)dt$=$\\int\\limits_0^{ax}f(t)dt$+$\\int\\limits_0^{bx}f(t)dt$$','ισχύει $\\displaystyle\\int_0^{x}f(t)dt=\\int_0^{ax}f(t)dt+\\int_0^{bx}f(t)dt$ για κάθε $x\\geq0$,')]}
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
TITLE={0: '📈 Ανάλυση: Απόδειξη Θεωρήματος Rolle', 2: '📈 Ανάλυση: Απόδειξη του Θεωρήματος Μέσης Τιμής', 3: '📝 Επαναληπτικές Πανελλαδικές 2005: το 3ο θέμα στα Μαθηματικά κατεύθυνσης', 4: '📝 Μαθηματικά κατεύθυνσης Γ΄ Λυκείου: Επαναληπτικά διαγωνίσματα', 5: '📈 Ασκήσεις στον Ρυθμό Μεταβολής: ΑΣΚΗΣΕΙΣ Α΄ ΟΜΑΔΑΣ 1', 6: '📈 Ανάλυση: Ρυθμός μεταβολής', 7: '∫ Ολοκλήρωμα: ∫2ˣdx', 8: '📈 Ανάλυση: Μελέτη συνάρτησης', 9: '∫ Ολοκλήρωμα: 0 = −1; Βρείτε το λάθος', 10: '📈 Ανάλυση: Μελέτη της συνάρτησης', 11: '📈 Μιγαδικοί αριθμοί: Παρατηρήσεις - Σχόλια - Μεθοδολογίες (8)', 12: '📈 Ανάλυση: Διαφορικές εξισώσεις', 13: '📈 Συναρτήσεις - Όρια - Συνέχεια: Ιστορικό σημείωμα', 14: '📈 Μιγαδικοί αριθμοί: Παρατηρήσεις - Σχόλια - Μεθοδολογίες (7)', 15: '📈 Ανάλυση: Μιγαδικοί αριθμοί', 16: '📈 Τριγωνομετρική μορφή γινομένου και πηλίκου μιγαδικών', 17: '📈 Γενικές ασκήσεις στις Παραγώγους: ΓΕΝΙΚΕΣ ΑΣΚΗΣΕΙΣ Γ΄ ΟΜΑΔΑΣ 1', 19: '📐 Μιγαδικοί αριθμοί: Παρατηρήσεις - Σχόλια - Μεθοδολογίες (6)', 20: '📐 Μιγαδικοί αριθμοί: Παρατηρήσεις - Σχόλια - Μεθοδολογίες (5)', 21: '📐 Μιγαδικοί αριθμοί: Παρατηρήσεις - Σχόλια - Μεθοδολογίες (4)', 22: '📈 Μιγαδικοί αριθμοί: Παρατηρήσεις - Σχόλια - Μεθοδολογίες (3)', 23: '📈 Μιγαδικοί αριθμοί: Παρατηρήσεις - Σχόλια - Μεθοδολογίες (2)', 24: '📈 Μιγαδικοί αριθμοί: Παρατηρήσεις - Σχόλια - Μεθοδολογίες (1)', 25: '📈 cos x ≤ sin x/x ≤ 1/cos x και το όριο sin x/x', 26: '📈 Ανάλυση: Γεωμετρική Παράσταση Μιγαδικών', 30: '📈 Ανάλυση: Όρισμα Μιγαδικού αριθμού', 31: '📈 Κυρτότητα συνάρτησης', 32: '📈 Κοίλα - κυρτά συνάρτησης', 33: '📈 Θεώρημα Μέσης Τιμής Διαφορικού Λογισμού (Θ.Μ.Τ.)', 34: '📈 Ανάλυση: Θεώρημα Rolle', 35: '∫ Αρχική συνάρτηση ή παράγουσα', 36: '📈 Μια μαθηματική σύμπτωση; Οι αριθμοί e^π και πᵉ', 37: '📈 Ανάλυση: Περιττές συναρτήσεις', 38: '📈 Ανάλυση: Παράγωγος Αντίστροφης Συνάρτησης', 40: '∫ Ολοκλήρωμα ρητής συνάρτησης', 42: '📈 Επαναληπτικές Πανελλαδικές εξετάσεις 2012', 43: '📚 Ανάλυση Γ΄ Λυκείου - ΟΕΒΔ 1992 : Ιστορικό βιβλίο', 44: '∫ Ολοκλήρωμα: Μηδενική συνάρτηση', 45: '📈 Ανάλυση: Υπαρξιακή', 47: '📈 Ανάλυση: Ίσες συναρτήσεις', 48: '∫ Ολοκλήρωμα: Σταθερή συνάρτηση'}
D={0: 'Η απόδειξη του θεωρήματος Rolle με τη βοήθεια του θεωρήματος μέγιστης και ελάχιστης τιμής, σε μια εικόνα.', 2: 'Η απόδειξη του θεωρήματος μέσης τιμής του διαφορικού λογισμού με τη βοήθεια του θεωρήματος Rolle, σε μια εικόνα.', 3: 'Το 3ο θέμα των επαναληπτικών Πανελλαδικών 2005: f′(x) ≠ 0, συνάρτηση 1-1, εξίσωση με την αντίστροφη και κάθετη εφαπτομένη.', 4: 'Επτά προτεινόμενα επαναληπτικά διαγωνίσματα στα Μαθηματικά της Γ΄ Λυκείου (έξι κατεύθυνσης και ένα Γενικής Παιδείας), σε αρχεία PDF.', 5: 'Οι ασκήσεις της Α΄ ομάδας του σχολικού βιβλίου στον ρυθμό μεταβολής: μπάλα χιονιού, μπαλόνι, κέρδος, πλοία και άλλα.', 6: 'Ο ρυθμός μεταβολής ενός μεγέθους ως προς ένα άλλο: ορισμός, ταχύτητα, επιτάχυνση και οριακό κόστος, από το σχολικό βιβλίο.', 7: 'Ο υπολογισμός του ολοκληρώματος ∫2ˣ dx βήμα προς βήμα, γράφοντας 2ˣ = e^(x ln 2) και με αντικατάσταση u = x ln 2.', 8: 'Πλήρης μελέτη της f(x) = x⁴ − 4x³ + 11: μονοτονία, ακρότατα, κυρτότητα, σημεία καμπής, όρια και γραφική παράσταση.', 9: 'Με παραγοντική ολοκλήρωση του ∫tan x dx καταλήγουμε στο «0 = −1». Πού βρίσκεται το λάθος;', 10: 'Τα πέντε βήματα για τη μελέτη μιας συνάρτησης: πεδίο ορισμού, συνέχεια, παράγωγοι, συμπεριφορά στα άκρα και πίνακας μεταβολών.', 11: 'Η εξίσωση |z − z₀| = ρ παριστάνει κύκλο και η |z − z₁| = |z − z₂| τη μεσοκάθετο του τμήματος με άκρα τις εικόνες των z₁, z₂.', 12: 'Διαφορικές εξισώσεις: ορισμός, τάξη, λύση και γενική λύση, και ειδικές μορφές διαφορικών εξισώσεων πρώτης τάξης.', 13: 'Ιστορικό σημείωμα από το σχολικό βιβλίο για τις έννοιες της συνάρτησης, του ορίου και της συνέχειας, από τον Πτολεμαίο ως σήμερα.', 14: 'Κατά την επέκταση από το ℝ στο ℂ οι πράξεις και οι ιδιότητές τους διατηρούνται, όμως η διάταξη δεν μεταφέρεται.', 15: 'Η γέννηση των μιγαδικών αριθμών: οι εξισώσεις τρίτου βαθμού x³ = px + q, ο τύπος των del Ferro – Tartaglia – Cardano και η «διακρίνουσα».', 16: 'Το γινόμενο και το πηλίκο δύο μιγαδικών σε τριγωνομετρική μορφή και το θεώρημα De Moivre zᵛ = ρᵛ[συν(νθ) + iημ(νθ)].', 17: 'Γενικές ασκήσεις της Γ΄ ομάδας του σχολικού βιβλίου στις παραγώγους: κοινή εφαπτομένη, σχετική θέση, μέγιστο εμβαδόν και άλλα.', 19: 'Τα σημεία M(z) με ||z − z₁| − |z − z₂|| = 2α γράφουν υπερβολή με εστίες τις εικόνες των z₁, z₂.', 20: 'Τα σημεία M(z) με |z − z₁| + |z − z₂| = 2α γράφουν έλλειψη με εστίες τις εικόνες των z₁, z₂.', 21: 'Πότε το τρίγωνο με κορυφές τις εικόνες των z₁, z₂, z₃ είναι ισόπλευρο, ισοσκελές ή ορθογώνιο, με τη βοήθεια των μέτρων.', 22: 'Όταν σε μια άσκηση δίνεται z·z̄ = w·w̄ = ρ, κάνουμε συνήθως την αντικατάσταση z̄ = ρ/z και w̄ = ρ/w.', 23: 'Η ισότητα z + z̄ = 2Re(z) και η γενίκευσή της zᵛ + z̄ᵛ = 2Re(zᵛ) για τους μιγαδικούς αριθμούς.', 24: 'Άθροισμα και γινόμενο των συζυγών μιγαδικών ριζών μιας δευτεροβάθμιας εξίσωσης με πραγματικούς συντελεστές και Δ < 0.', 25: 'Η ανισότητα cos x ≤ sin x/x ≤ 1/cos x για 0 < |x| < π/2 και, με το κριτήριο παρεμβολής, το όριο sin x/x → 1 όταν x → 0.', 26: 'Η γεωμετρική παράσταση των μιγαδικών: εικόνα μιγαδικού, μιγαδικό επίπεδο, πραγματικός και φανταστικός άξονας, διανυσματική ακτίνα.', 30: 'Το όρισμα ενός μη μηδενικού μιγαδικού αριθμού και το πρωτεύον όρισμα Arg(z) στο [0, 2π).', 31: 'Αν f″ > 0 στο εσωτερικό του Δ, η f είναι κυρτή στο Δ (και κοίλη αν f″ < 0). Παραδείγματα x³ και x⁴: το αντίστροφο δεν ισχύει.', 32: 'Ο ορισμός της κυρτής και της κοίλης συνάρτησης σε ένα διάστημα μέσω της μονοτονίας της f′, με εποπτική ερμηνεία.', 33: 'Το θεώρημα μέσης τιμής: διατύπωση, γεωμετρική ερμηνεία και παράδειγμα με την f(x) = √x στο [0, 4].', 34: 'Το θεώρημα Rolle: διατύπωση, γεωμετρική ερμηνεία και παράδειγμα με την f(x) = x² − 4x + 5 στο [1, 3].', 35: 'Αρχική συνάρτηση ή παράγουσα μιας συνάρτησης σε διάστημα: ορισμός, το θεώρημα για όλες τις παράγουσες και παραδείγματα.', 36: 'Είναι οι αριθμοί e^π και πᵉ ίσοι; Όχι: e^π ≈ 23,14 και πᵉ ≈ 22,46, άρα e^π > πᵉ, αν και είναι πολύ κοντά.', 37: 'Οι περιττές συναρτήσεις: ορισμός, συμμετρικό πεδίο ορισμού, συνέχεια, παραγωγισιμότητα, μονοτονία και γραφική παράσταση.', 38: 'Μια εργασία για την παράγωγο της αντίστροφης συνάρτησης, από το περιοδικό «Εκπαιδευτικοί Προβληματισμοί».', 40: 'Να υπολογιστεί το αόριστο ολοκλήρωμα της ρητής συνάρτησης 1/(x⁴ + 1).', 42: 'Τα θέματα και οι απαντήσεις των επαναληπτικών Πανελλαδικών εξετάσεων 2012 σε όλα τα μαθήματα, σε αρχεία PDF.', 43: 'Το ιστορικό σχολικό βιβλίο «Μαθηματικά Γ΄ Λυκείου – Ανάλυση» του ΟΕΔΒ (1992), που διδασκόταν στην πρώτη δέσμη.', 44: 'Αν a + b < 1 και η f είναι γνησίως αύξουσα με ∫₀ˣ f = ∫₀^(ax) f + ∫₀^(bx) f, να αποδειχθεί ότι f = 0 (Ρουμανία 1998).', 45: 'Για f(x) = ax³ + bx² + cx + d με f(2) + f(5) < 7 < f(3) + f(4), υπάρχουν u, v με u + v = 7 και f(u) + f(v) = 7.', 47: 'Αν οι f, g: ℝ → ℝ είναι συνεχείς, 1-1 και επί με f(g⁻¹(x)) + g(f⁻¹(x)) = 2x και f(ξ) = g(ξ), τότε f = g (Ρουμανία 1997).', 48: 'Αν xf(x) ≥ ∫₀ˣ f(t)dt, να μελετηθεί η μονοτονία της g(x) = (1/x)∫₀ˣ f(t)dt και να αποδειχθεί ότι η f είναι σταθερή.'}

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
