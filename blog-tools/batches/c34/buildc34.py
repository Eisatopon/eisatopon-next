"""c34: Μαθηματικά κατεύθυνσης Γ Λυκείου 8–11/2016. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={11:'νεότερο διπλότυπο: ίδιο θέμα Δ (study4exams) με την 2013/12/2-8.html',
 16:'νεότερο διπλότυπο: ίδιο θέμα Δ (study4exams) με την 2013/11/2-3.html',
 20:'νεότερο διπλότυπο: ίδιο θέμα Δ (study4exams) με την 2013/12/2-9.html',
 21:'νεότερο διπλότυπο: ίδιο θέμα Δ (study4exams) με την 2013/11/2-1.html',
 40:'νεκρός σύνδεσμος: η εφαρμογή Android δεν υπάρχει πια στο Google Play (404)',
48:'νεκρός σύνδεσμος: η λίστα βρίσκεται σε ιστολόγιο που έγινε ιδιωτικό (ζητά σύνδεση Google)',
 46:'νεκρό κύριο περιεχόμενο: το αρχείο στο Google Drive δεν υπάρχει (404)'}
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
L9=['f:\\mathbb{R}\\to\\mathbb{R}','D:f^2(x)=x^2+x+1','x\\in\\mathbb{R}','D:\\lim_{x\\to 0}\\frac{1+f(x)}{x}=-\\frac{1}{2}','f',"x'x",'f','D:f(x)=-\\sqrt{x^2+x+1},\\ x\\in\\mathbb{R}','D:\\lim_{x\\to -\\infty}\\left(x-f(x)\\right)','D:g(x)=x-f(x)','(-\\infty,0)',None]
L12=['\\mathbb{R}','f','g','f(x)\\neq 0','x\\in\\mathbb{R}','A(2,-1)','\\rho_1=-1','\\rho_2=5','g(x)=0','f','\\mathbb{R}','g(x)\\lt 0','x\\in(-1,5)','D:\\lim_{x\\to -\\infty}\\frac{f(3)\\cdot x^4+2x^2+1}{g(2)\\cdot x^3+5}=-\\infty']
GGB=('<div style="overflow-x:auto;margin:10px 0;"><div id="ggb-mvt-zve9" style="margin:0 auto;width:551px;"></div></div>'
 '<script src="https://www.geogebra.org/apps/deployggb.js"></script>'
 '<script>(function(){var a=new GGBApplet({filename:"https://www.geogebra.org/resource/Zve9XKHe/ordhcFLQCVUvUrfs/material-Zve9XKHe.ggb",width:551,height:481,showToolBar:false,showMenuBar:false,showAlgebraInput:false,showResetIcon:false,enableShiftDragZoom:true},true);'
 'if(document.readyState==="complete"){a.inject("ggb-mvt-zve9");}else{window.addEventListener("load",function(){a.inject("ggb-mvt-zve9");});}})();</script>')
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
ST={0:P0('Αν η $f\'$ παίρνει στο $\\xi$ τη μικρότερη ή τη μεγαλύτερη τιμή της, είναι το $\\xi$ σημείο καμπής; Μια άσκηση και μια σημείωση για τον ορισμό.'),
 1:P0('Μια χρήσιμη ιδιότητα ολοκληρωμάτων: $\\int_0^\\pi f(\\sin x)\\,dx=\\frac{2}{\\pi}\\int_0^\\pi xf(\\sin x)\\,dx$.'),
 2:P0('Θέμα με τις $g\\circ g$ και την «1-1» $f$: αντιστρεψιμότητα της $g$ και εξισώσεις.'),
 3:P0('Αν $f\\cdot f\'\'\\ge 0$ και η $f\\cdot f\'$ μηδενίζεται σε δύο σημεία, η $f$ είναι σταθερή ανάμεσά τους.'),
 4:P0('Αν $f\'(x)\\neq 0$ στο εσωτερικό ενός διαστήματος, είναι η $f$ «1-1»; Σωστό ή Λάθος;'),
 5:P0('Το θεώρημα του Darboux: η παράγωγος έχει την ιδιότητα ενδιάμεσων τιμών, χωρίς να απαιτείται συνέχεια.'),
 6:PDFI('Το θεώρημα μέσης τιμής του Διαφορικού Λογισμού (από τη Wikipedia)'),
 7:P0('Μια τριγωνομετρική ανισότητα με ρίζες στο $\\left(0,\\frac{\\pi}{2}\\right)$.'),
 8:PDFI('Διαγώνισμα στο κεφάλαιο της Ανάλυσης μέχρι την αντίστροφη συνάρτηση (2016)'),
 9:P0('Συνεχής $f$ με $f^2(x)=x^2+x+1$: τύπος, όριο στο $-\\infty$ και ρίζα.'),
 10:P0('Συναρτησιακή σχέση $f(f(x))+2f(x)=4-x$: «1-1», σταθερό σημείο, εξίσωση και όρια.'),
 12:P0('Συνεχείς $f$, $g$ με κοινό σημείο και διαδοχικές ρίζες: πρόσημο και όριο.'),
 13:PDFI('Το 2ο διαγώνισμα του ψηφιακού σχολείου για τα Μαθηματικά Προσανατολισμού'),
 14:P0('Κλαδική συνεχής συνάρτηση: παράμετρος, όρια στο $\\pm\\infty$ και ασύμπτωτη.'),
 15:PDFI('Σύνθεση συναρτήσεων, αντίστροφες συναρτήσεις, συναρτησιακές σχέσεις και πεπλεγμένες συναρτήσεις'),
 17:PDFI('Το 1ο διαγώνισμα του study4exams (Οκτώβριος 2016)'),
 18:PDFI('Διαγώνισμα στα όρια και στις συναρτήσεις (2016)'),
 19:P0('Το θεώρημα μέσης τιμής χωρίς λόγια, σε διαδραστική εφαρμογή GeoGebra. Σύρετε τον ολισθητή «Slide Me!»· μπορείτε να αλλάξετε και τον τύπο της $f$.'),
 22:PDFI('Χρήσιμο υλικό για τη βαθύτερη κατανόηση του σχολικού βιβλίου των Μαθηματικών Προσανατολισμού'),
 23:PDFI('Επαναληπτικό διαγώνισμα στα όρια (2016)'),
 24:P0('Από το όριο της $\\frac{f(x)}{x-3}$ και μια ανισότητα να βρεθούν όρια της $g$.'),
 25:P0('Η $f(x)=e^x+x-1$: μονοτονία, ανίσωση, εξίσωση και όρια με παραμέτρους.'),
 26:P0('Ρητή συνάρτηση, όρια λόγων, μια εκθετική–λογαριθμική εξίσωση και ένα όριο.'),
 27:P0('Κλαδική συνάρτηση: παράμετροι από το όριο, αντίστροφη και όριο με την $f^{-1}$.'),
 28:PDFI('Μια ιδιαίτερη άσκηση από το περιοδικό «Απολλώνιος» (τ. 5)'),
 29:P0('Η $f$ με $f(x)+f^3(x)=2e^x$: πρόσημο, μονοτονία και ανισώσεις.'),
 30:PDFI('Το 5ο επαναληπτικό διαγώνισμα 2016–2017'),
 31:P0('Η $f(x)=x^3+x+2$ και η αντίστροφή της: εξισώσεις, ανισώσεις και κοινά σημεία.'),
 32:P0('Αν $f(x)=6x+7$ και $g(x)=7x+6$, να λυθεί μια εξίσωση με αντίστροφες και συνθέσεις (Berkeley Math Tournament 2012).'),
 33:PDFI('Διαγώνισμα στα όρια με τις λύσεις του (2016)'),
 34:PDFI('Το 4ο επαναληπτικό διαγώνισμα 2016–2017 στις συναρτήσεις, τα όρια και τη συνέχεια'),
 35:PDFI('Εξισώσεις: μέθοδοι, σχόλια και εφαρμογές για τη Γ΄ Λυκείου'),
 36:P0('Σημειώσεις με τα πρώτα έξι μαθήματα των Μαθηματικών Προσανατολισμού, μέχρι τη σύνθεση συναρτήσεων, σε αρχείο PDF.'),
 37:PDFI('Το 3ο επαναληπτικό διαγώνισμα 2016–2017'),
 38:PDFI('Το 2ο επαναληπτικό διαγώνισμα 2016–2017'),
 39:P0('Το 1ο επαναληπτικό διαγώνισμα 2016–2017 με τις λύσεις του, σε παρουσίαση.'),
 41:PDFI('Τα θέματα των εξετάσεων ομογενών 2016 στα Μαθηματικά Προσανατολισμού'),
 42:P0('Αν $\\lim_{x\\to\\infty}\\frac{f\'(x)}{x}=2$, ισχύει ότι $\\lim_{x\\to\\infty}\\frac{f(x)}{x^2}=1$; Σωστό ή Λάθος;'),
 43:PDFI('Βιβλίο για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου, 1ο μέρος, μέχρι και την εφαπτομένη καμπύλης'),
 44:P0('Ένα όριο της μορφής $\\infty^0$ με εκθετικές συναρτήσεις: για $a>b>0$ ισχύει $\\lim_{x\\to\\infty}(a^x-b^x)^{\\frac{a+b}{x}}=a^{a+b}$.'),
 45:PDFI('Η απόδειξη του κανόνα De l’Hospital, στα αγγλικά'),
 47:PDFI('Ασκήσεις πολλαπλής επιλογής στα ολοκληρώματα από τον «Ευκλείδη Β΄» (τ. 80)'),
 49:P0('Αν $\\frac{f(x)}{x}\\to\\infty$, ισχύει ότι $f(x)-x\\to\\infty$; Σωστό ή Λάθος;')}
FULL={}
PRE={9:SUBI(L9),12:SUBI(L12),
 19:lambda c:re.sub(r'<iframe[^>]*Zve9XKHe[^>]*>\s*</iframe>',GGB,c),
 23:lambda c:re.sub(r'href="http://blogs\.sch\.gr/iokaragi/2016/10/14/[^"]*"','href="https://blogs.sch.gr/iokaragi/"',c),
 36:lambda c:re.sub(r'href="http://blogs\.sch\.gr/iokaragi/2016/10/01/[^"]*"','href="https://blogs.sch.gr/iokaragi/"',c),
 0:lambda c:re.sub(r'(αποδείξτε ότι ο \$ξ\$(?:\s|&nbsp;|<br\s*/?>)*είναι σημείο(?:\s|&nbsp;)+καμπής της \$f\(x\)\$\.)',r'\1 <i>(Εδώ «σημείο καμπής» εννοείται με την ευρύτερη έννοια: εκατέρωθεν του $ξ$ η γραφική παράσταση βρίσκεται από τη μία πλευρά κάτω και από την άλλη πάνω από την εφαπτομένη στο $ξ$ (ή πάνω της). Με τον ορισμό του σχολικού βιβλίου, μέσω αλλαγής κυρτότητας, το συμπέρασμα δεν ισχύει γενικά· π.χ. για γραμμική $f$.)</i>',c,count=1) if re.search(r'καμπής της \$f\(x\)\$\.',c) else 1/0}
FIMG={}
TY={0:[('στο $(a, b$) είτε','στο $(a, b)$ είτε')],10:[('συνεχής στο $R$','συνεχής στο $\\mathbb{R}$')],24:[('τα όρια:.','τα όρια:')],2:[('$(gog)(x) = a.g(x)','$(g\\circ g)(x) = a\\cdot g(x)'),('$=g[f{({2^{x + 2}} + x + 3)^3} + {4.2^x} + x + 3]]$','$=g[f[{({2^{x + 2}} + x + 3)^3} + {4\\cdot 2^x} + x + 3]]$')],
29:[('στο $<span style="text-align: center;">R</span>$','στο $\\mathbb{R}$'),('i.                     Να','i. Να'),('\\[g(x) = f(2 - 3x) - f(3 + 2x)$,&nbsp;x \\in \\mathbb{R}\\]','\\[g(x) = f(2 - 3x) - f(3 + 2x),\\ x \\in \\mathbb{R}\\]')]}
GL=[('Nα ','Να '),('Toυ ','Του '),('Tου ','Του '),('Tων ','Των '),('Tα ','Τα '),('Kάντε','Κάντε'),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),('′′′',"'''"),('′′',"''"),('′',"'"),('◦','\\circ '),
    ('ℎ','h'),('𝛼','α'),('𝛽','β'),('𝛾','γ'),('݂',''),('Eξετάσεις','Εξετάσεις'),('Kατεύθυνσης','Κατεύθυνσης'),('\\Re','\\mathbb{R}'),('Eισήγηση','Εισήγηση'),('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/'),('http://eisatopon.blogspot.gr/','https://www.eisatopon.gr/'),('Mάνεση','Μάνεση'),('\\mathbb R','\\mathbb{R}')]
def _comp(f):
    return (lambda c:SEPFIX(BANNER(CLEAN(f(c))))) if f else (lambda c:SEPFIX(BANNER(CLEAN(c))))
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
TITLE={0:'📈 Αν η f′ παίρνει ακρότατο στο ξ, είναι το ξ σημείο καμπής;',
1:'∫ Ορισμένο ολοκλήρωμα: ∫₀^π f(ημx)dx = (2/π)∫₀^π x f(ημx)dx',
2:'📈 Συναρτησιακή σχέση με g∘g και «1-1» f: εξισώσεις',
3:'📈 Αν f·f″ ≥ 0, η f είναι σταθερή ανάμεσα σε δύο ρίζες της f·f′',
4:'📈 Αν f′(x) ≠ 0 στο εσωτερικό ενός διαστήματος, είναι η f «1-1»;',
5:'📈 Το θεώρημα του Darboux για την παράγωγο',
6:'📄 Το θεώρημα μέσης τιμής του Διαφορικού Λογισμού (PDF)',
7:'📈 Αν 0 < x < π/2, τότε ημ√x < √ημx',
8:'📝 Διαγώνισμα Ανάλυσης μέχρι την αντίστροφη συνάρτηση (PDF)',
9:'📈 Συνεχής f με f²(x) = x² + x + 1: τύπος, όριο και ρίζα',
10:'📈 Συναρτησιακή σχέση f(f(x)) + 2f(x) = 4 − x',
12:'📈 Συνεχείς f, g με δύο διαδοχικές ρίζες της g: πρόσημο και όριο',
13:'📝 2ο διαγώνισμα του ψηφιακού σχολείου στα Μαθηματικά Προσανατολισμού (PDF)',
14:'📈 Κλαδική συνεχής συνάρτηση: παράμετρος, όρια και πλάγια ασύμπτωτη',
15:'📄 Σύνθεση, αντίστροφες, συναρτησιακές σχέσεις και πεπλεγμένες συναρτήσεις (PDF)',
17:'📝 1ο διαγώνισμα του study4exams, Οκτώβριος 2016 (PDF)',
18:'📝 Διαγώνισμα στα όρια και στις συναρτήσεις (PDF)',
19:'📈 Το θεώρημα μέσης τιμής χωρίς λόγια: εφαρμογή GeoGebra',
22:'📄 Υλικό για τη βαθύτερη κατανόηση του σχολικού βιβλίου Γ΄ Λυκείου (PDF)',
23:'📝 Επαναληπτικό διαγώνισμα στα όρια (PDF)',
24:'📈 Όρια της g από το όριο της f(x)/(x − 3) και μια ανισότητα',
25:'📈 Η f(x) = eˣ + x − 1: μονοτονία, ανίσωση, εξίσωση και όρια',
26:'📈 Ρητή συνάρτηση: παράμετροι από όρια, εξίσωση και όριο',
27:'📈 Κλαδική συνάρτηση: παράμετροι, αντίστροφη και όριο με την f⁻¹',
28:'📄 Μια ιδιαίτερη άσκηση από τον «Απολλώνιο» (PDF)',
29:'📈 Η f με f(x) + f³(x) = 2eˣ: πρόσημο, μονοτονία, ανισώσεις',
30:'📝 5ο επαναληπτικό διαγώνισμα 2016–2017 (PDF)',
31:'📈 Η f(x) = x³ + x + 2 και η αντίστροφή της',
32:'📈 Αν g⁻¹(f⁻¹(g(f(a)))) = 1, πόσο είναι το a;',
33:'📝 Διαγώνισμα στα όρια με λύσεις (PDF)',
34:'📝 4ο επαναληπτικό διαγώνισμα 2016–2017: συναρτήσεις, όρια, συνέχεια (PDF)',
35:'📄 Εξισώσεις: μέθοδοι, σχόλια και εφαρμογές (PDF)',
36:'📄 Μαθηματικά Προσανατολισμού: σημειώσεις με έξι μαθήματα (PDF)',
37:'📝 3ο επαναληπτικό διαγώνισμα 2016–2017 (PDF)',
38:'📝 2ο επαναληπτικό διαγώνισμα 2016–2017 (PDF)',
39:'📝 1ο επαναληπτικό διαγώνισμα 2016–2017 με λύσεις',
41:'📝 Θέματα ομογενών 2016 στα Μαθηματικά Προσανατολισμού (PDF)',
42:'📈 Αν f′(x)/x → 2, ισχύει f(x)/x² → 1; Σωστό ή Λάθος',
43:'📚 Μαθηματικά Προσανατολισμού Γ΄ Λυκείου: βιβλίο, 1ο μέρος (PDF)',
44:'📈 Όριο: (aˣ − bˣ)^((a+b)/x) → a^(a+b) για a > b > 0',
45:'📄 Η απόδειξη του κανόνα De l’Hospital (PDF, στα αγγλικά)',
47:'📄 Ασκήσεις πολλαπλής επιλογής στα ολοκληρώματα (PDF)',
49:'📈 Αν f(x)/x → ∞, ισχύει f(x) − x → ∞; Σωστό ή Λάθος'}
D={0:'Αν η f′ παίρνει στο ξ τη μικρότερη ή τη μεγαλύτερη τιμή της στο (a, b), να αποδειχθεί ότι το ξ είναι σημείο καμπής.',
1:'Να αποδειχθεί ότι το ολοκλήρωμα της f(ημx) από 0 έως π ισούται με (2/π) επί το ολοκλήρωμα της x·f(ημx).',
2:'Αν (g∘g)(x) = a·g(x) + βf(x³ + 2015) με f «1-1», να δειχθεί ότι η g είναι «1-1» και να λυθούν δύο εξισώσεις.',
3:'Αν f(x)f″(x) ≥ 0 στο (a, b) και η f(x)f′(x) = 0 έχει δύο λύσεις, η f είναι σταθερή ανάμεσά τους.',
4:'Αν η f είναι συνεχής σε διάστημα Δ και f′(x) ≠ 0 σε κάθε εσωτερικό σημείο του, είναι η f «1-1»; Σωστό ή Λάθος;',
5:'Το θεώρημα του Darboux: αν το c είναι ανάμεσα στις f′(a) και f′(b), υπάρχει ξ στο (a, b) με f′(ξ) = c.',
6:'Το θεώρημα μέσης τιμής (ΘΜΤ) του Διαφορικού Λογισμού, με βάση το λήμμα της Wikipedia, σε αρχείο PDF.',
7:'Να αποδειχθεί ότι για 0 < x < π/2 ισχύει η ανισότητα ημ√x < √ημx.',
8:'Διαγώνισμα στο κεφάλαιο της Ανάλυσης, μέχρι την αντίστροφη συνάρτηση, για τη Γ΄ Λυκείου, σε αρχείο PDF.',
9:'Συνεχής f: ℝ → ℝ με f²(x) = x² + x + 1: η Cf δεν τέμνει τον x′x, ο τύπος της f, ένα όριο και μια ρίζα.',
10:'Αν f(f(x)) + 2f(x) = 4 − x και f(0) = 2, η f είναι «1-1»· σταθερό σημείο, εξίσωση και όρια στο ±∞.',
12:'Συνεχείς f, g με f(x) ≠ 0, κοινό σημείο A(2, −1) και διαδοχικές ρίζες −1 και 5 της g: πρόσημα και ένα όριο.',
13:'Το 2ο διαγώνισμα του ψηφιακού σχολείου για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου, σε αρχείο PDF.',
14:'Κλαδική συνεχής συνάρτηση με ημ(x² + 3x − 4): η παράμετρος a, όρια στο ±∞, η πλάγια ασύμπτωτη και ένα όριο.',
15:'Σύνθεση συναρτήσεων, αντίστροφες συναρτήσεις, συναρτησιακές σχέσεις και πεπλεγμένες συναρτήσεις, σε PDF.',
17:'Το 1ο διαγώνισμα του study4exams (Οκτώβριος 2016) για τα Μαθηματικά Προσανατολισμού, σε αρχείο PDF.',
18:'Διαγώνισμα στα όρια και στις συναρτήσεις για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου, σε αρχείο PDF.',
19:'Το θεώρημα μέσης τιμής χωρίς λόγια, σε διαδραστική εφαρμογή GeoGebra: σύρετε τον ολισθητή και δείτε την εφαπτομένη.',
22:'Χρήσιμο υλικό για καθηγητές, για τη βαθύτερη κατανόηση του σχολικού βιβλίου Γ΄ Λυκείου, σε αρχείο PDF.',
23:'Επαναληπτικό διαγώνισμα στα όρια για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου, σε αρχείο PDF.',
24:'Αν το όριο της f(x)/(x − 3) στο 3 είναι 2 και |g(x) − 3| ≤ |f(x)|, να βρεθούν τέσσερα όρια στο 3.',
25:'Η f(x) = eˣ + x − 1: μονοτονία, μια ανίσωση, η εξίσωση eˣ = 1 − x και όρια με παραμέτρους.',
26:'Ρητή συνάρτηση f: παράμετροι α, β από όρια λόγων, μια εκθετική–λογαριθμική εξίσωση και ένα όριο.',
27:'Κλαδική συνάρτηση: οι α, β από την ύπαρξη ορίου στο 1, η αντίστροφη f⁻¹ και ένα όριο με την f⁻¹.',
28:'Μια ιδιαίτερη άσκηση Ανάλυσης από το περιοδικό «Απολλώνιος» (τεύχος 5), σε αρχείο PDF.',
29:'Η f με f(x) + f³(x) = 2eˣ: η Cf πάνω από τον x′x, μονοτονία, η ανίσωση ln f(x) > 0 και η g.',
30:'Το 5ο επαναληπτικό διαγώνισμα 2016–2017 για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου, σε αρχείο PDF.',
31:'Η f(x) = x³ + x + 2: αντιστρέφεται, τιμές της f⁻¹, εξισώσεις, κοινά σημεία, ανισώσεις και μονοτονία.',
32:'Αν f(x) = 6x + 7, g(x) = 7x + 6 και g⁻¹(f⁻¹(g(f(a)))) = 1, να βρεθεί το a (Berkeley Math Tournament 2012).',
33:'Διαγώνισμα στα όρια για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου, με τις λύσεις του, σε αρχείο PDF.',
34:'Το 4ο επαναληπτικό διαγώνισμα 2016–2017 στις συναρτήσεις, τα όρια και τη συνέχεια, σε αρχείο PDF.',
35:'Εξισώσεις στην Ανάλυση της Γ΄ Λυκείου: μέθοδοι, σχόλια και εφαρμογές, σε αρχείο PDF.',
36:'Σημειώσεις με τα πρώτα έξι μαθήματα των Μαθηματικών Προσανατολισμού, μέχρι τη σύνθεση συναρτήσεων, σε PDF.',
37:'Το 3ο επαναληπτικό διαγώνισμα 2016–2017 για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου, σε αρχείο PDF.',
38:'Το 2ο επαναληπτικό διαγώνισμα 2016–2017 για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου, σε αρχείο PDF.',
39:'Το 1ο επαναληπτικό διαγώνισμα 2016–2017 για τα Μαθηματικά Προσανατολισμού, με τις λύσεις του, σε παρουσίαση.',
41:'Τα θέματα των εξετάσεων ομογενών 2016 στα Μαθηματικά Προσανατολισμού Θετικών Σπουδών, σε αρχείο PDF.',
42:'Αν το όριο της f′(x)/x στο +∞ είναι 2, είναι τότε 1 το όριο της f(x)/x²; Σωστό ή Λάθος;',
43:'Βιβλίο για τα Μαθηματικά Προσανατολισμού Γ΄ Λυκείου, 1ο μέρος, μέχρι και την εφαπτομένη καμπύλης, σε PDF.',
44:'Να αποδειχθεί ότι για a > b > 0 το όριο της (aˣ − bˣ)^((a+b)/x) στο +∞ ισούται με a^(a+b).',
45:'Η απόδειξη του κανόνα De l’Hospital για τα όρια, σε αρχείο PDF στα αγγλικά.',
47:'Ασκήσεις πολλαπλής επιλογής στα ολοκληρώματα από τον «Ευκλείδη Β΄» (τεύχος 80), σε αρχείο PDF.',
49:'Αν το όριο της f(x)/x στο +∞ είναι +∞, είναι τότε +∞ και το όριο της f(x) − x; Σωστό ή Λάθος;'}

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
