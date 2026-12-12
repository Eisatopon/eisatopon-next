"""c35: Μαθηματικά κατεύθυνσης Γ Λυκείου 5–8/2016. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={32:'νεότερο διπλότυπο: ίδια εκφώνηση (Japan 2007, ∫f·f′ ≥ ½(∫f)²) με την 2013/03/fnearrow.html',
 38:'ξεπερασμένη πρόσκληση: στατιστική έρευνα βαθμολόγησης Πανελλαδικών 2016, όλα τα αρχεία στο Google Drive 404',
 47:'νεκρό κύριο περιεχόμενο: και οι πέντε συλλογές ασκήσεων ήταν στο Dropbox (404)'}
DRAFT={6:'ελλιπής εκφώνηση: η f δεν δίνεται και το όριο εξαρτάται από αυτήν (άγνωστη αρχική μορφή)',19:'ελλιπής εκφώνηση: η f″ + f′ + f² = x² έχει άπειρες λύσεις χωρίς αρχικές συνθήκες, καμία πολυωνυμική (άγνωστη αρχική μορφή)'}
DELS=dict(SKIP)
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
H45=('<div style="text-align: justify;">\n<b>ΘΕΜΑ</b><br />\nΈστω $f:[0,+\\infty)\\to\\mathbb{R}$ μια συνεχής συνάρτηση η οποία για κάθε $x\\ge 0$ ικανοποιεί την ισότητα</div>\n'
 '<div style="text-align: center;">\n$e^{-x}\\left(2f(x)+e^{-x}\\right)=x-f^2(x)\\qquad (1)$</div>\n'
 '<div style="text-align: justify;">\nκαι επιπλέον ισχύει $e^2f(2)+1\\gt 0$.<br />\n'
 '<b>α.</b> Να αποδείξετε ότι η συνάρτηση $\\varphi:[0,+\\infty)\\to\\mathbb{R}$, με $\\varphi(x)=f(x)+e^{-x}$, διατηρεί σταθερό πρόσημο στο διάστημα $(0,+\\infty)$ και ότι $f(x)=\\sqrt{x}-e^{-x}$ για κάθε $x\\ge 0$.<br />\n'
 '<b>β.</b> Να μελετήσετε τη συνάρτηση $f$ ως προς τη μονοτονία και να αποδείξετε ότι:<br />\n'
 '&nbsp;&nbsp;i. $f(13)\\gt\\dfrac{6f(7)+7f(6)}{13}$<br />\n'
 '&nbsp;&nbsp;ii. η εξίσωση $f(x)=0$ έχει μοναδική ρίζα στο διάστημα $(0,1)$.<br />\n'
 '<b>γ.</b> Έστω $g:\\mathbb{R}\\to\\mathbb{R}$ και $h:[0,+\\infty)\\to\\mathbb{R}$ δύο συναρτήσεις ώστε για κάθε $x\\ge 0$ να ισχύει $g(h(x))=2f(x)+h(x)$. Να αποδείξετε ότι:<br />\n'
 '&nbsp;&nbsp;i. η συνάρτηση $h$ αντιστρέφεται.<br />\n'
 '&nbsp;&nbsp;ii. η γραφική παράσταση της $g$ έχει κοινό σημείο με την ευθεία $y=x$.</div>\n'
 '<div style="text-align: left;">\n<i>(Στο πρωτότυπο η $h$ δινόταν ορισμένη στο $\\mathbb{R}$· επειδή η σχέση ισχύει μόνο για $x\\ge 0$, για να στέκει το γ.i η $h$ ορίζεται εδώ στο $[0,+\\infty)$.)</i></div>\n')
def P45(c):
    n=re.sub(r'(<div class="separator" style="clear: both; text-align: center;">\s*<a [^>]*><img[^>]*></a></div>)',lambda m:H45,c,count=1)
    assert n!=c; return n
H39=('<div style="text-align: justify;">\nΣτο παρακάτω σχήμα έχουμε τρία ημικύκλια με διαμέτρους πάνω στην ίδια ευθεία (τα δύο μικρά εφάπτονται και η διάμετρος του μεγάλου είναι το άθροισμα των διαμέτρων τους) και μία έλλειψη: ο μεγάλος άξονάς της είναι η διάμετρος του δεξιού μικρού ημικυκλίου και ο μικρός ημιάξονάς της ισούται με την ακτίνα του αριστερού (διακεκομμένη γραμμή).</div>')
def P39(c):
    o='<div style="text-align: justify;">\nΣτο παρακάτω σχήμα έχουμε τρία ημικύκλια και μία έλλειψη.</div>'
    assert o in c; return c.replace(o,H39)
def P36(c):
    m=re.search(r'Είναι δυνατόν η συ-<br />\s*(<div class="separator".*?</div>)\s*νάρτηση',c,re.S); assert m
    c=c.replace(m.group(0),'Είναι δυνατόν η συνάρτηση')
    return c.replace('<div style="text-align: justify;">\nΈστω δύο συναρτήσεις',m.group(1)+'\n<div style="text-align: justify;">\nΈστω δύο συναρτήσεις',1)
ST={0:PDFI('Βιβλίο για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου (2016): συναρτήσεις, όρια, συνέχεια, 262 σελίδες'),
 1:P0('Είναι το πεδίο ορισμού μιας συνάρτησης με εμφωλευμένες ρίζες, ημίτονο και συνημίτονο όλο το $\\mathbb{R}$; Σωστό ή Λάθος;'),
 2:P0('Αν $f+f\'+f\'\'+f\'\'\'+f\'\'\'\'\\to 0$ στο $+\\infty$, τείνει υποχρεωτικά και η $f$ στο $0$; Σωστό ή Λάθος;'),
 3:P0('Ένα αόριστο ολοκλήρωμα με την $x^x$: $\\int x^x\\ln(xe)\\,dx$.'),
 4:P0('Ένα ορισμένο ολοκλήρωμα με εκθετικές συναρτήσεις κάτω από ρίζα.'),
 5:P0('Ένα όριο στο $+\\infty$ με εκθετική, δύναμη και $\\cos^4 x$.'),
 7:P0('Συνεχής $f$ με $f(x)=f(x^2)$ για κάθε $x$: είναι σταθερή.'),
 8:P0('Μια ανισότητα τύπου Hardy: $\\int_0^a\\left(\\frac{f(x)}{2x}\\right)^2dx\\le\\int_0^a(f\'(x))^2dx$ όταν $f(0)=0$.'),
 9:P0('Μια ανισότητα με ολοκληρώματα για θετική, γνησίως φθίνουσα συνάρτηση.'),
 10:P0('Να αποδειχθεί ότι $\\int\\frac{dx}{x(\\ln x)^{7/8}}=8(\\ln x)^{1/8}+c$.'),
 11:PDFI('Συλλογή 888 ταξινομημένων ασκήσεων για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου (2016–2017), σε τρία μέρη'),
 12:P0('Αν $f(x)+f\'(x)\\to 0$ στο $+\\infty$, τείνουν στο $0$ και οι $f$, $f\'$; Σωστό ή Λάθος;'),
 13:P0('Ένα ορισμένο ολοκλήρωμα με το $2016^x$ στον παρονομαστή.'),
 14:P0('Η ανισότητα Cauchy–Schwarz για ολοκληρώματα: $\\left(\\int_0^x f\\right)^2\\le x\\int_0^x f^2$.'),
 15:P0('Αν $f$, $g$ γνησίως αύξουσες στο $[-1,1]$ και η $f$ περιττή, τότε $\\int_{-1}^1 f(x)g(x)\\,dx\\ge 0$.'),
 16:P0('Αν $[f\'(x)]^2+f(x)f\'\'(x)\\ge 1$, τότε $\\int_0^1f^2(x)\\,dx\\ge f^2\\left(\\frac12\\right)+\\frac{1}{12}$.'),
 17:P0('Μια ανισότητα με ολοκληρώματα δυνάμεων $\\frac{1}{2015}$ για γνησίως αύξουσα συνάρτηση.'),
 18:P0('Για κυρτή $f$ με $f(0)=0$ ισχύει $\\int_0^1 f\\ge 4\\int_0^{1/2}f$.'),
 20:P0('Ένα «ψευδοελλειπτικό» ολοκλήρωμα που υπολογίζεται με στοιχειώδεις συναρτήσεις.'),
 21:P0('Να βρεθούν όλες οι συναρτήσεις για τις οποίες $\\left(\\int\\frac{dx}{f(x)}\\right)\\left(\\int f(x)dx\\right)=c$.'),
 22:P0('Συναρτησιακή εξίσωση στο $\\mathbb{R}^{+}$: $f(f(f(x)f(y)))=f(x)f(y^2)$.'),
 23:P0('Από τον τύπο της $f^{-1}(x+2)$ να λυθεί η εξίσωση $f\\left(\\frac{1}{x-4}\\right)=1$.'),
 24:P0('Ένα ορισμένο ολοκλήρωμα με $\\sqrt{\\ln x}$ και το αόριστο $\\int\\ln(10x+10x^2)dx$.'),
 25:PDFI('Κοινά σημεία των γραφικών παραστάσεων μιας συνάρτησης και της αντίστροφής της (από τον «Ευκλείδη Β΄»)'),
 26:P0('Από το σημείο της γραφικής παράστασης όπου $f\'(x_0)=0$ διέρχονται τρεις εφαπτόμενες.'),
 27:P0('Απόδειξη χωρίς λόγια: $\\int_a^b f(x)dx+\\int_c^d f^{-1}(y)dy=bd-ac$.'),
 28:P0('Συνεχής συνάρτηση = γράφημα «με μια μονοκονδυλιά»; Είναι αληθής η πρόταση;'),
 29:P0('Αν το γράφημα μιας συνάρτησης έχει μόνο μεμονωμένα σημεία, είναι ασυνεχής παντού; Είναι αληθής η πρόταση;'),
 30:P0('Σε διάστημα μήκους $4$ υπάρχει σημείο με $f\'(x)-(f(x))^2\\lt 1$.'),
 31:P0('Αν $f(f(x))=x$ και $f(0)=1$, να υπολογιστεί το $\\int_0^1(x-f(x))^{2016}dx$.'),
 33:P0('Ένα εργαλείο για τον υπολογισμό ολοκληρωμάτων online, από τη Wolfram.'),
 34:P0('Να λυθεί η εξίσωση $f(f(f(f(x))))=x$ για μια κλαδική γραμμική συνάρτηση.'),
 35:PDFI('Ασκήσεις στις συναρτήσεις για τη Γ΄ Λυκείου'),
 36:P0('Είναι δυνατόν η $f\\circ g$ να είναι γνησίως φθίνουσα και η $g\\circ f$ γνησίως αύξουσα;'),
 37:P0('Ηλεκτρονικό βιβλίο με 501 επαναληπτικά θέματα στα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου, με εκφωνήσεις και λύσεις σε PDF.'),
 39:P0('Άρβηλος και έλλειψη: δύο ίσα εμβαδά.'),
 40:PDFI('Τα θέματα των επαναληπτικών Πανελλαδικών Εξετάσεων 2016 στα Μαθηματικά Προσανατολισμού'),
 41:P0('Άρθρο γνώμης για τις αποδεκτές λύσεις στις Πανελλαδικές Εξετάσεις 2016 και τα θεωρήματα εκτός σχολικού βιβλίου.'),
 42:P0('Αν $f(a)=f(b)=0$ με $0\\lt a\\lt b$, τότε $\\int_a^b[f\'(x)]^2dx\\ge\\frac{1}{4b^2}\\int_a^b[f(x)]^2dx$.'),
 43:P0('Δύο ερωτήματα ύπαρξης συναρτήσεων από το περιοδικό «Εικοσιδωδεκάεδρον».'),
 44:P0('Σχολιασμός των θεμάτων των Πανελλαδικών Εξετάσεων 2016 στα Μαθηματικά Κατεύθυνσης.'),
 45:P0('Ιδέες για το Θέμα Β από τον «Ευκλείδη Β΄» (τ. 90): μια συνάρτηση από μια σχέση και σύνθεση.'),
 46:P0('Πιθανό θέμα από τον «Ευκλείδη Β΄» (τ. 87): δύο συναρτήσεις από τις σχέσεις των παραγώγων τους.'),
 48:PDFI('Τα επαναληπτικά θέματα ΟΕΦΕ 2016 στα Μαθηματικά Προσανατολισμού Οικονομίας, με τις απαντήσεις'),
 49:PDFI('Οδηγός επανάληψης 2016 για όλη την ύλη των Μαθηματικών Γ΄ Λυκείου')}
FULL={}
PRE={43:lambda c:(lambda n:n if n!=c else 1/0)(re.sub(r'<div style="text-align: justify;">\s*<span[^>]*#38761d[^>]*>Διασκεδαστικά Μαθηματ</span>(?:(?!<div|</div>).)*</div>\n?','',c,flags=re.S)),45:P45,39:P39,36:P36,
 34:SUBI(['D:f(x)=\\begin{cases}2x, & x\\lt \\frac{1}{2}\\\\ 2x-1, & x\\ge \\frac{1}{2}\\end{cases}']),
 26:lambda c:re.sub(r'<a href="http://www\.operedidixe\.gr/">([^<]*)</a>',r'\1',c),
 33:lambda c:c.replace('href="http://integrals.wolfram.com/index.jsp"','href="https://www.wolframalpha.com/calculators/integral-calculator"').replace('Kάντε κλικ στην εικόνα.</div>','Kάντε κλικ στην εικόνα. Ο παλιός Wolfram Mathematica Online Integrator λειτουργεί πλέον ως Integral Calculator του Wolfram|Alpha.</div>')}
FIMG={}
TY={1:[('είναι το $R$.','είναι το $\\mathbb{R}$.')],
 7:[('Έστω συνάρτηση $f:\\mathbb{R} \\to \\mathbb{R}$ για την οποία','Έστω συνεχής συνάρτηση $f:\\mathbb{R} \\to \\mathbb{R}$ για την οποία')],
 9:[('\\mapsto','\\to ')],
 13:[('\\[\\int_1^{-1}\\dfrac{1+x^{2016}}{1+2016^{x}}\\]','\\[\\int_1^{-1}\\dfrac{1+x^{2016}}{1+2016^{x}}\\,dx\\]')],
 14:[('Για κάθε $x&gt;0$, να αποδειχθεί ότι','Αν η $f$ είναι συνεχής στο $[0,+\\infty)$, για κάθε $x&gt;0$ να αποδειχθεί ότι'),('\\[\\displaystyle\\left (\\int_{0}^{x)}f(x)dx \\right )^2\\leq x\\int_{0}^{x}f^2(x)dx\\]','\\[\\left(\\int_{0}^{x}f(t)\\,dt\\right)^2\\leq x\\int_{0}^{x}f^2(t)\\,dt\\]')],
 17:[('γνησίως αύξουσα συνάρτηση.&nbsp;','παραγωγίσιμη και γνησίως αύξουσα.')],
 20:[('$\\int \\dfrac{x}{\\sqrt{x^4+10x^2-96x-71}}$.','$\\displaystyle\\int \\dfrac{x}{\\sqrt{x^4+10x^2-96x-71}}\\,dx$.')],
 26:[('$f: R \\rightarrow{R}$','$f: \\mathbb{R} \\rightarrow \\mathbb{R}$'),('$m\\in{R}$','$m\\in\\mathbb{R}$')],
 30:[('διάστημα $[α, b]$','διάστημα $[a, b]$'),('ένα σημείο χ στο','ένα σημείο $x$ στο')],
 42:[('Έστω $f$ παραγωγίσιμη συνάρτηση στο $(a, b)$','Έστω $f$ συνάρτηση με συνεχή παράγωγο στο $[a, b]$')]}
GL=[('Nα ','Να '),('Toυ ','Του '),('Tου ','Του '),('Tων ','Των '),('Tα ','Τα '),('Kάντε','Κάντε'),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),('′′′',"'''"),('′′',"''"),('′',"'"),('◦','\\circ '),
    ('Κάντε κλικ εικόνα.','Κάντε κλικ στην εικόνα.'),('\\Re','\\mathbb{R}'),('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/'),('http://eisatopon.blogspot.gr/','https://www.eisatopon.gr/'),('\\mathbb R','\\mathbb{R}'),('Μarcel','Marcel')]
def _comp(f):
    return (lambda c:SEPFIX(BANNER2(BANNER(CLEAN(f(c)))))) if f else (lambda c:SEPFIX(BANNER2(BANNER(CLEAN(c)))))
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
TITLE={0:'📚 Βιβλίο: Συναρτήσεις, όρια, συνέχεια για τη Γ΄ Λυκείου (PDF)',
1:'📈 Πεδίο ορισμού όλο το ℝ; Σωστό ή Λάθος',
2:'📈 Αν f + f′ + f″ + f‴ + f⁗ → 0, τότε f → 0; Σωστό ή Λάθος',
3:'∫ Αόριστο ολοκλήρωμα: ∫ xˣ ln(xe) dx',
4:'∫ Ένα δύσκολο ορισμένο ολοκλήρωμα από 0 έως ln2',
5:'📈 Όριο κλάσματος με (1 + x)^(x/(1+x)) cos⁴x / eˣ',
7:'📈 Αν f(x) = f(x²) και η f είναι συνεχής, η f είναι σταθερή',
8:'∫ Ανισότητα: ∫(f(x)/2x)² dx ≤ ∫(f′(x))² dx',
9:'∫ Ανισότητα με ολοκληρώματα για γνησίως φθίνουσα f',
10:'∫ Αόριστο: ∫ dx / (x(ln x)^(7/8)) = 8(ln x)^(1/8) + c',
11:'📚 Συλλογή 888 ασκήσεων στα Μαθηματικά Προσανατολισμού (PDF)',
12:'📈 Αν f + f′ → 0, τότε f → 0 και f′ → 0; Σωστό ή Λάθος',
13:'∫ Ορισμένο ολοκλήρωμα με το 2016ˣ στον παρονομαστή',
14:'∫ Ανισότητα: (∫₀ˣ f)² ≤ x ∫₀ˣ f²',
15:'∫ Αν f, g αύξουσες και f περιττή, τότε ∫₋₁¹ f g ≥ 0',
16:'∫ Αν f′² + f f″ ≥ 1, τότε ∫₀¹ f² ≥ f²(1/2) + 1/12',
17:'∫ Ανισότητα με δυνάμεις 1/2015 για γνησίως αύξουσα f',
18:'∫ Κυρτή f με f(0) = 0: ∫₀¹ f ≥ 4∫₀^(1/2) f',
20:'∫ Ενδιαφέρον ολοκλήρωμα: ∫ x / √(x⁴ + 10x² − 96x − 71) dx',
21:'∫ Ποιες f ικανοποιούν (∫ dx/f)(∫ f dx) = c;',
22:'📈 Συναρτησιακή εξίσωση f(f(f(x)f(y))) = f(x)f(y²)',
23:'📈 Αντίστροφη: από την f⁻¹(x + 2) στη λύση της f(1/(x − 4)) = 1',
24:'∫ Ένα ορισμένο και ένα αόριστο ολοκλήρωμα',
25:'📄 Κοινά σημεία των γραφικών παραστάσεων f και f⁻¹ (PDF)',
26:'📈 Τρεις εφαπτόμενες από ένα σημείο της γραφικής παράστασης',
27:'∫ Απόδειξη χωρίς λόγια: ∫f + ∫f⁻¹ = bd − ac',
28:'📈 Συνεχής = σχεδιάζεται με μια μονοκονδυλιά; Είναι αληθές;',
29:'📈 Γράφημα από μεμονωμένα σημεία: ασυνεχής παντού; Είναι αληθές;',
30:'📈 Εκτίμηση της παραγώγου: f′(x) − f²(x) < 1',
31:'∫ Αν f(f(x)) = x και f(0) = 1, πόσο κάνει ∫₀¹ (x − f(x))²⁰¹⁶ dx;',
33:'∫ Υπολογισμός ολοκληρωμάτων online με τη Wolfram',
34:'📈 Να λυθεί η εξίσωση f(f(f(f(x)))) = x',
35:'📄 Ασκήσεις στις συναρτήσεις (PDF)',
36:'📈 Μπορεί η f∘g να είναι φθίνουσα και η g∘f αύξουσα;',
37:'📚 501 επαναληπτικά θέματα στα Μαθηματικά Προσανατολισμού (PDF)',
39:'📐 Άρβηλος και έλλειψη: ίσα εμβαδά',
40:'📝 Επαναληπτικές Πανελλαδικές 2016: Μαθηματικά Προσανατολισμού (PDF)',
41:'📰 Πανελλαδικές 2016: αποδεκτές λύσεις και θεωρήματα εκτός βιβλίου',
42:'∫ Αν f(a) = f(b) = 0, τότε ∫ f′² ≥ (1/4b²) ∫ f²',
43:'📈 Υπαρξιακά ερωτήματα για συναρτήσεις',
44:'📰 Πανελλαδικές 2016: σχολιασμός των θεμάτων στα Μαθηματικά',
45:'📈 Ιδέες για το Θέμα Β: f από την (f + e⁻ˣ)² = x',
46:'📈 Θέμα: f, g από τις f′g = 1 + 1/x και g′f = ln x',
48:'📝 Επαναληπτικά θέματα ΟΕΦΕ 2016 με απαντήσεις (PDF)',
49:'📚 Οδηγός επανάληψης 2016 για όλη την ύλη (PDF)'}
D={0:'Βιβλίο 262 σελίδων για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου: συναρτήσεις, όρια και συνέχεια, σε αρχείο PDF.',
1:'Το πεδίο ορισμού της f(x) = √(ημ log((x²+e)/(x²+1)) + √(συν log((x²+e)/(x²+1)))) είναι το ℝ; Σωστό ή Λάθος;',
2:'Αν το όριο του αθροίσματος f + f′ + f″ + f‴ + f⁗ στο +∞ είναι 0, είναι υποχρεωτικά 0 και το όριο της f;',
3:'Να βρεθεί το αόριστο ολοκλήρωμα ∫ xˣ ln(xe) dx. Μια άσκηση με την παράγωγο της xˣ.',
4:'Να υπολογιστεί το ολοκλήρωμα από 0 έως ln2 της √(e^(2x) − 2 + e^(−2x)) / (eˣ + e^(−x)).',
5:'Να υπολογιστεί το όριο στο +∞ του (1 + x)^(x/(1+x)) · cos⁴x / eˣ.',
7:'Αν η f: ℝ → ℝ είναι συνεχής και f(x) = f(x²) για κάθε x, να αποδειχθεί ότι η f είναι σταθερή.',
8:'Αν η f είναι παραγωγίσιμη στο [0, a] με f(0) = 0, να αποδειχθεί ότι ∫(f(x)/2x)² dx ≤ ∫(f′(x))² dx.',
9:'Για συνεχή, γνησίως φθίνουσα f: [0, 1] → (0, +∞) να αποδειχθεί μια ανισότητα με λόγους ολοκληρωμάτων.',
10:'Να αποδειχθεί ότι το αόριστο ολοκλήρωμα της 1/(x(ln x)^(7/8)) ισούται με 8(ln x)^(1/8) + c.',
11:'Συλλογή 888 ταξινομημένων ασκήσεων για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου (2016–2017), σε τρία PDF.',
12:'Αν το όριο της f(x) + f′(x) στο +∞ είναι 0, είναι 0 και τα όρια των f(x) και f′(x); Σωστό ή Λάθος;',
13:'Να υπολογιστεί το ολοκλήρωμα από 1 έως −1 της (1 + x²⁰¹⁶)/(1 + 2016ˣ). Μια άσκηση με συμμετρία.',
14:'Αν η f είναι συνεχής, για κάθε x > 0 να αποδειχθεί ότι (∫₀ˣ f(t)dt)² ≤ x ∫₀ˣ f²(t)dt.',
15:'Αν f, g: [−1, 1] → ℝ γνησίως αύξουσες και η f περιττή, να αποδειχθεί ότι ∫₋₁¹ f(x)g(x)dx ≥ 0.',
16:'Αν [f′(x)]² + f(x)f″(x) ≥ 1 στο [0, 1], να αποδειχθεί ότι ∫₀¹ f²(x)dx ≥ f²(1/2) + 1/12.',
17:'Για παραγωγίσιμη, γνησίως αύξουσα f: [−1, 1] → [0, +∞) μια ανισότητα με ολοκληρώματα δυνάμεων 1/2015.',
18:'Αν η f: [0, 1] → ℝ είναι κυρτή με f(0) = 0, να αποδειχθεί ότι ∫₀¹ f(x)dx ≥ 4∫₀^(1/2) f(x)dx.',
20:'Να βρεθεί το ολοκλήρωμα ∫ x / √(x⁴ + 10x² − 96x − 71) dx, που υπολογίζεται με στοιχειώδεις συναρτήσεις.',
21:'Να βρεθούν όλες οι συναρτήσεις f για τις οποίες το γινόμενο (∫ dx/f(x))(∫ f(x)dx) είναι σταθερό.',
22:'Να βρεθούν όλες οι f: ℝ⁺ → ℝ⁺ με f(f(f(x)f(y))) = f(x)f(y²) για κάθε x, y > 0.',
23:'Αν f⁻¹(x + 2) = (3x − 2)/(2x + 3), να λυθεί η εξίσωση f(1/(x − 4)) = 1.',
24:'Να υπολογιστούν ένα ορισμένο ολοκλήρωμα από 1 έως e με √(ln x) και το αόριστο ∫ ln(10x + 10x²) dx.',
25:'Κοινά σημεία των γραφικών παραστάσεων μιας συνάρτησης και της αντίστροφής της, από τον «Ευκλείδη Β΄», σε PDF.',
26:'Για f(x) = x⁴ − (9/2)x³ + 6x² + m, από το σημείο με f′(x₀) = 0 διέρχονται τρεις εφαπτόμενες της Cf.',
27:'Ποια πρόταση του Ολοκληρωτικού Λογισμού αποδεικνύει το σχήμα; Το ∫f + ∫f⁻¹ = bd − ac χωρίς λόγια.',
28:'Μια συνάρτηση είναι συνεχής όταν το γράφημά της σχεδιάζεται με μια μονοκονδυλιά. Είναι αληθής η πρόταση;',
29:'Αν το γράφημα μιας συνάρτησης έχει μόνο μεμονωμένα σημεία, είναι ασυνεχής σε κάθε σημείο; Είναι αληθής;',
30:'Αν η f είναι παραγωγίσιμη σε διάστημα μήκους 4, υπάρχει εσωτερικό σημείο x με f′(x) − (f(x))² < 1.',
31:'Αν f(f(x)) = x στο [0, 1] και f(0) = 1, να υπολογιστεί το ∫₀¹ (x − f(x))²⁰¹⁶ dx (ISI 2016).',
33:'Το online εργαλείο της Wolfram για τον υπολογισμό ολοκληρωμάτων, σήμερα ως Integral Calculator του Wolfram|Alpha.',
34:'Για την κλαδική f(x) = 2x αν x < 1/2 και 2x − 1 αν x ≥ 1/2, να λυθεί η εξίσωση f(f(f(f(x)))) = x.',
35:'Ασκήσεις στις συναρτήσεις για τη Γ΄ Λυκείου, ξεκινώντας από τα πεδία ορισμού, σε αρχείο PDF 17 σελίδων.',
36:'Για f, g: ℝ → ℝ, είναι δυνατόν η f(g(x)) να είναι γνησίως φθίνουσα και η g(f(x)) γνησίως αύξουσα;',
37:'Ηλεκτρονικό βιβλίο με 501 επαναληπτικά θέματα στα Μαθηματικά Προσανατολισμού, με εκφωνήσεις και λύσεις.',
39:'Τρία ημικύκλια (άρβηλος) και μια έλλειψη: να αποδειχθεί ότι το μπλε εμβαδόν ισούται με το εμβαδόν της έλλειψης.',
40:'Τα θέματα των επαναληπτικών Πανελλαδικών Εξετάσεων 2016 στα Μαθηματικά Προσανατολισμού, σε αρχείο PDF.',
41:'Άρθρο γνώμης για τις αποδεκτές λύσεις στις Πανελλαδικές 2016 και τη χρήση θεωρημάτων εκτός σχολικού βιβλίου.',
42:'Αν η f έχει συνεχή παράγωγο στο [a, b] με 0 < a < b και f(a) = f(b) = 0, τότε ∫ f′² ≥ (1/4b²) ∫ f².',
43:'Υπάρχει 1-1 f με f(x²) − f²(x) ≥ 1/4; Υπάρχει θετική f με f′ = f∘f; Από το «Εικοσιδωδεκάεδρον».',
44:'Σχολιασμός της δυσκολίας των θεμάτων Α–Δ των Πανελλαδικών Εξετάσεων 2016 στα Μαθηματικά Κατεύθυνσης.',
45:'Θέμα από τον «Ευκλείδη Β΄»: η f από τη σχέση e⁻ˣ(2f(x) + e⁻ˣ) = x − f²(x), μονοτονία και σύνθεση.',
46:'Θέμα από τον «Ευκλείδη Β΄»: f, g με f′g = 1 + 1/x και g′f = ln x, μονοτονία, ανισότητα και εξίσωση.',
48:'Τα επαναληπτικά θέματα ΟΕΦΕ 2016 στα Μαθηματικά Προσανατολισμού Οικονομίας, με τις απαντήσεις, σε PDF.',
49:'Οδηγός επανάληψης 2016 για όλη την ύλη των Μαθηματικών Γ΄ Λυκείου, με εκφωνήσεις, σε αρχείο PDF.'}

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
