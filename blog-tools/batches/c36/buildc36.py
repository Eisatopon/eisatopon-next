"""c36: Μαθηματικά κατεύθυνσης Γ Λυκείου 12/2015–5/2016. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={3:'νεκρό περιεχόμενο: όλα τα αρχεία ήταν στο mathp.gr (το domain δεν υπάρχει πια) και στο hms.gr (404)· ξεπερασμένες προτάσεις επανάληψης 2016',
 7:'νεκρό κύριο περιεχόμενο: το PDF του διαγωνίσματος στο cutemaths.files.wordpress.com δεν υπάρχει (404)',
 10:'νεότερο διπλότυπο: τα ίδια 10 PDF του study4exams με την 2014/05/study4exams_22.html (που έχει και τις λύσεις των 5ου–6ου)',
 11:'νεκρό κύριο περιεχόμενο: τα θέματα της Τράπεζας ΕΜΕ 2016 στο hms.gr 404',
 21:'νεκρό κύριο περιεχόμενο: το αρχείο στο Google Drive είναι πλέον ιδιωτικό (401)',
 23:'ξεπερασμένη ανακοίνωση έκδοσης βιβλίου (2016) χωρίς υλικό',
 42:'νεκρό κύριο περιεχόμενο: το αρχείο στο Google Drive δεν υπάρχει (404)'}
DRAFT={6:'λάθος εκφώνηση: για f(x) = x^0,1 το ∫(f·f⁻¹)² = 1/21,2 < 1/12· άγνωστη η αρχική μορφή'}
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
H14=('<div style="text-align: justify;">\nΤα διαγωνίσματα σε αρχεία PDF:</div>\n<ul>\n'
 +''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}ο Επαναληπτικό διαγώνισμα (με λύσεις)</a></li>\n' for n,u in [
 (1,'http://www.askisopolis.gr/upload/1_5862%CE%BF%CE%BB%CE%B1%201%202016%20%20%CE%BB%CF%8D%CF%83%CE%B5%CE%B9%CF%82.pdf'),
 (2,'http://www.askisopolis.gr/upload/1_3426%CE%BF%CE%BB%CE%B1%202%202016%20%CE%BB%CF%8D%CF%83%CE%B5%CE%B9%CF%82.pdf'),
 (3,'http://www.askisopolis.gr/upload/1_5739%CE%BF%CE%BB%CE%B1%203%202016%20%CE%BB%CF%8D%CF%83%CE%B5%CE%B9%CF%82.pdf'),
 (4,'http://www.askisopolis.gr/upload/1_6954%CE%BF%CE%BB%CE%B1%204%202016%20%CE%BB%CF%8D%CF%83%CE%B5%CE%B9%CF%82.pdf'),
 (5,'http://askisopolis.gr/upload/1_9959%CE%BF%CE%BB%CE%B1%205%202016%20%CE%BB%CF%8D%CF%83%CE%B5%CE%B9%CF%82.pdf')])
 +'</ul>\n<div style="text-align: left;">\nΠηγή: <a href="http://askisopolis.gr/">askisopolis.gr</a></div>\n')
def P14(c):
    import json as _j
    U=[re.search(r'<a href="([^"]+)"',b).group(1) for b in c.split('<table')[1:]]
    assert len(U)==5
    return ART+'\n<div dir="ltr" style="text-align: left;" trbidi="on">\n'+H14+'</div>\n</article>\n'
GIAN=lambda c:re.sub(r'<a href="http://1lyk-giann\.pel\.sch\.gr/website/"[^>]*>(.*?)</a>',r'\1',c,flags=re.S)
def P39(c):
    n=re.sub(r' Εδώ μπορείτε να δείτε ενδεικτικές λύσεις των 20 επαναληπτικών θεμάτων:</div>\n</div>\n<div style="text-align: center;">\n<span style="font-size: large;"><a href="https://drive\.google\.com/file/d/0B-qiDkac1FJqZzNCN3dEQXhSZlk[^"]*">Λύσεις Θεμάτων 1-10</a>&nbsp;</span><br />\n<span style="font-size: large;"><a href="https://drive\.google\.com/file/d/0B-qiDkac1FJqb1EyUHp6NEplVGs[^"]*">Λύσεις Θεμάτων 11-20</a></span></div>','</div>\n</div>',c)
    assert n!=c; return n
def P22(c):
    o='\n<a href="http://mathp.gr/wp-content/uploads/2016/03/panelladikes_prosanatolismou_1_2016_G.pdf"></a></div>\n<a href="http://mathp.gr/">Πηγή</a></div>'
    assert o in c; return c.replace(o,'</div>\n</div>')
ST={0:P0('100 + 1 λυμένες επαναληπτικές ασκήσεις για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε αρχείο PDF 164 σελίδων.'),
 1:P0('Δύο διαγωνίσματα προσομοίωσης (2016) για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, με τις λύσεις τους.'),
 2:P0('Το θεώρημα για την κυρτότητα μέσω της δεύτερης παραγώγου, με την απόδειξη από τον «Ευκλείδη Β΄».'),
 4:PDFI('Διαγώνισμα προσομοίωσης (2016) στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου'),
 5:P0('Το διαγώνισμα προσομοίωσης 2016 της Περιφέρειας Βορείου Αιγαίου, με θέματα και ενδεικτικές απαντήσεις.'),
 8:P0('Αν $f(x)+f\'(x)\\to 0$ στο $+\\infty$, τότε και $f(x)\\to 0$, $f\'(x)\\to 0$.'),
 9:P0('Αν $f(x)\\to 0$ στο $+\\infty$, τείνει υποχρεωτικά και η $f\'$ στο $0$; Σωστό ή Λάθος;'),
 12:P0('Σημειώσεις με θεωρία, παραδείγματα, ασκήσεις, επαναλήψεις και διαγωνίσματα για τα Μαθηματικά Κατεύθυνσης και Γενικής Παιδείας (2015–16).'),
 13:PDFI('Επαναληπτικό διαγώνισμα (2016) στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, με τις λύσεις'),
 14:P0('Πέντε επαναληπτικά διαγωνίσματα σε όλη την ύλη για το 2016, με τις λύσεις τους.'),
 15:P0('Τρία διαγωνίσματα στον Διαφορικό Λογισμό (2016) για τη Γ΄ Λυκείου.'),
 16:P0('Αν $\\int_x^1 f(t)dt\\ge\\frac{1-x^2}{2}$ για κάθε $x$, τότε $\\int_0^1 f^2(t)dt\\ge\\frac13$ (IMC 1995).'),
 17:P0('Δύο επαναληπτικά διαγωνίσματα (2016) σε όλη την ύλη, με τις λύσεις τους, σε αρχεία PDF.'),
 18:P0('Αν $f(0)=2$, $f\'(0)=-2$, $f(1)=1$, υπάρχει $\\xi$ με $f(\\xi)f\'(\\xi)+f\'\'(\\xi)=0$ (IMC 1998).'),
 19:P0('Υπάρχει συνάρτηση $f:\\mathbb{R}\\to\\mathbb{R}$ με $f\'=f^{-1}$;'),
 20:P0('Από τις τιμές $f(1)=1$, $f(2)\\gt 2$, $f(3)\\lt 3$, $f(4)=4$ σε μια ρίζα της $f\'\'$, με τη λύση.'),
 22:PDFI('Το 1ο διαγώνισμα προσομοίωσης (2016) για τις Πανελλαδικές στα Μαθηματικά Κατεύθυνσης'),
 24:P0('Ένα online εργαλείο για τον υπολογισμό παραγώγων, από το Wolfram|Alpha.'),
 25:P0('Λάθη και παρανοήσεις: τι κοινό έχουν η εξίσωση $\\sqrt{x}=x-2$ και η ανίσωση $a^x\\ge x+1$;'),
 26:P0('161 ασκήσεις στο θεώρημα Bolzano από όλη την ύλη, σε αρχείο PDF 65 σελίδων.'),
 27:P0('Η άσκηση της εβδομάδας της 15ης Φεβρουαρίου 2016.'),
 28:P0('Οι ασκήσεις της ημέρας του lisari για τον Ιανουάριο 2016, σε παρουσίαση.'),
 29:P0('Φυλλάδιο ασκήσεων στις συνέπειες του θεωρήματος μέσης τιμής.'),
 30:P0('Η άσκηση της εβδομάδας της 1ης Φεβρουαρίου 2016.'),
 31:P0('Αν $f:[0,1]\\to\\left[-\\frac13,\\frac23\\right]$ είναι επί με $\\int_0^1 f=0$, τότε $\\int_0^1 f^3\\le\\frac19$.'),
 32:P0('Η άσκηση της εβδομάδας της 25ης Ιανουαρίου 2016.'),
 33:P0('Μια ανισότητα με ολοκλήρωμα γινομένου εκθετικών συναρτήσεων.'),
 34:P0('Η σύνθεση $f\\circ g$ και η αντίστροφη $f^{-1}$ σε δύο εικόνες.'),
 35:P0('Η άσκηση της εβδομάδας της 18ης Ιανουαρίου 2016.'),
 36:P0('Διαγώνισμα έως και τον ρυθμό μεταβολής για τη Γ΄ Λυκείου.'),
 37:P0('Διαγώνισμα προσομοίωσης (2016) στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε παρουσίαση.'),
 38:P0('Από τη γραφική παράσταση της $g$ να συγκριθούν οι $g\'(-2)$, $g\'(0)$, $g\'(2)$.'),
 39:P0('20 επαναληπτικά θέματα (τεύχος 3ο, 2014–2015) για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου.'),
 40:PDFI('Τρίωρο επαναληπτικό διαγώνισμα (2015) στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου'),
 41:PDFI('Η άσκηση της εβδομάδας της 28ης Δεκεμβρίου 2015'),
 43:P0('Να υπολογιστεί το αόριστο ολοκλήρωμα $\\int\\frac{dx}{x^9-x}$.'),
 44:P0('20 λυμένες ασκήσεις για επανάληψη στις παραγώγους.'),
 45:PDFI('Η άσκηση της εβδομάδας της 14ης Δεκεμβρίου 2015'),
 46:P0('Αν η $f$ έχει πέντε ρίζες, η $f+6f\'+12f\'\'+8f\'\'\'$ έχει τουλάχιστον δύο (Putnam 2015 B1).'),
 47:P0('Διαγώνισμα στα όρια για τη Γ΄ Λυκείου, σε παρουσίαση.'),
 48:P0('Εισαγωγικά στοιχεία Διαφορικού Λογισμού: εισήγηση στο 2ο Συνέδριο Διδακτικής της ΟΕΦΕ (Ιωάννινα, 2014).'),
 49:PDFI('Η άσκηση της εβδομάδας της 7ης Δεκεμβρίου 2015')}
FULL={}
PRE={14:P14,39:P39,22:P22,27:GIAN,30:GIAN,32:GIAN,35:GIAN,41:GIAN,45:GIAN,49:GIAN,
 33:SUBI(['D:\\frac{1}{3}\\int_0^1\\left(2^x+5^x+7^x\\right)\\left(9^x+7^x+1\\right)dx\\lt\\frac{1}{\\ln 2}+\\frac{34}{\\ln 35}+\\frac{62}{\\ln 63}']),
 20:lambda c:re.sub(r'<a href="https://www\.facebook\.com/[^"]*"[^>]*>(.*?)</a>',r'\1',c,flags=re.S)}
FIMG={}
TY={2:[('για κάθε $χ\\inΔ$','για κάθε $x\\in Δ$')],
 9:[('\\mapsto R','\\to \\mathbb{R}')],
 20:[('Έστω συνάρτηση f δύο φορές παραγωγίσιμη στο R,','Έστω συνάρτηση $f$ δύο φορές παραγωγίσιμη στο $\\mathbb{R}$,')],
 25:[('$x\\in{R}$','$x\\in\\mathbb{R}$')]}
GL=[('Nα ','Να '),('Toυ ','Του '),('Tου ','Του '),('Tων ','Των '),('Tα ','Τα '),('Kάντε','Κάντε'),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),('′′′',"'''"),('′′',"''"),('′',"'"),('◦','\\circ '),
    ('\\Re','\\mathbb{R}'),('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/'),('http://eisatopon.blogspot.gr/','https://www.eisatopon.gr/'),('\\mathbb R','\\mathbb{R}')]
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
TITLE={0:'📚 100 + 1 λυμένες επαναληπτικές ασκήσεις Γ΄ Λυκείου (PDF)',
1:'📝 Δύο διαγωνίσματα προσομοίωσης 2016 με λύσεις',
2:'📈 Κυρτότητα συνάρτησης: το θεώρημα με την f″ και η απόδειξή του',
4:'📝 Διαγώνισμα προσομοίωσης 2016 στα Μαθηματικά Κατεύθυνσης (PDF)',
5:'📝 Διαγώνισμα προσομοίωσης Βορείου Αιγαίου 2016 με απαντήσεις',
8:'📈 Αν f + f′ → 0 στο άπειρο, τότε f → 0 και f′ → 0',
9:'📈 Αν f → 0 στο +∞, τότε f′ → 0; Σωστό ή Λάθος',
12:'📚 Σημειώσεις Μαθηματικών Γ΄ Λυκείου από το study4exams (PDF)',
13:'📝 Επαναληπτικό διαγώνισμα 2016 με λύσεις (PDF)',
14:'📝 Πέντε επαναληπτικά διαγωνίσματα 2016 με λύσεις',
15:'📝 Τρία διαγωνίσματα Διαφορικού Λογισμού (2016)',
16:'∫ Αν ∫ₓ¹ f ≥ (1 − x²)/2, τότε ∫₀¹ f² ≥ 1/3 (IMC 1995)',
17:'📝 Δύο επαναληπτικά διαγωνίσματα 2016 με λύσεις (PDF)',
18:'📈 Υπάρχει ξ με f(ξ)f′(ξ) + f″(ξ) = 0 (IMC 1998)',
19:'📈 Υπάρχει f: ℝ → ℝ με f′ = f⁻¹;',
20:'📈 Από f(1) = 1, f(2) > 2, f(3) < 3, f(4) = 4 σε ρίζα της f″',
22:'📝 1ο διαγώνισμα προσομοίωσης Πανελλαδικών 2016 (PDF)',
24:'📈 Online υπολογισμός παραγώγων (Wolfram|Alpha)',
25:'📈 Λάθη και παρανοήσεις: αναγκαίες αλλά όχι ικανές συνθήκες',
26:'📚 161 ασκήσεις στο θεώρημα Bolzano από όλη την ύλη (PDF)',
27:'📈 Η άσκηση της εβδομάδας (15 – 2 – 2016)',
28:'📈 Οι ασκήσεις της ημέρας του lisari: Ιανουάριος 2016',
29:'📄 Ασκήσεις στις συνέπειες του θεωρήματος μέσης τιμής (PDF)',
30:'📈 Η άσκηση της εβδομάδας (1 – 2 – 2016)',
31:'∫ Αν η f είναι επί του [−1/3, 2/3] και ∫f = 0, τότε ∫f³ ≤ 1/9',
32:'📈 Η άσκηση της εβδομάδας (25 – 1 – 2016)',
33:'∫ Ανισότητα με ολοκλήρωμα εκθετικών: < 1/ln2 + 34/ln35 + 62/ln63',
34:'📈 Σύνθεση f∘g και αντίστροφη f⁻¹ με εικόνες',
35:'📈 Η άσκηση της εβδομάδας (18 – 1 – 2016)',
36:'📝 Διαγώνισμα έως και τον ρυθμό μεταβολής (PDF)',
37:'📝 Διαγώνισμα προσομοίωσης 2016 στα Μαθηματικά Κατεύθυνσης',
38:'📈 Από τη γραφική παράσταση της g: σύγκριση παραγώγων',
39:'📝 20 επαναληπτικά θέματα, τεύχος 3ο',
40:'📝 Τρίωρο επαναληπτικό διαγώνισμα (2015) (PDF)',
41:'📈 Η άσκηση της εβδομάδας (28 – 12 – 2015)',
43:'∫ Αόριστο ολοκλήρωμα: ∫ dx / (x⁹ − x)',
44:'📝 20 λυμένες ασκήσεις για επανάληψη στις παραγώγους (PDF)',
45:'📈 Η άσκηση της εβδομάδας (14 – 12 – 2015)',
46:'📈 Αν η f έχει 5 ρίζες, η f + 6f′ + 12f″ + 8f‴ έχει 2 (Putnam 2015)',
47:'📝 Διαγώνισμα στα όρια',
48:'📄 Εισαγωγικά στοιχεία Διαφορικού Λογισμού (εισήγηση ΟΕΦΕ 2014)',
49:'📈 Η άσκηση της εβδομάδας (7 – 12 – 2015)'}
D={0:'100 + 1 λυμένες επαναληπτικές ασκήσεις για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου (2016), σε PDF 164 σελίδων.',
1:'Δύο διαγωνίσματα προσομοίωσης (2016) για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, με εκφωνήσεις και απαντήσεις.',
2:'Αν η f είναι δύο φορές παραγωγίσιμη στο Δ: κυρτή αν και μόνο αν f″ ≥ 0, με την απόδειξη από τον «Ευκλείδη Β΄».',
4:'Διαγώνισμα προσομοίωσης (2016) για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε αρχείο PDF τριών σελίδων.',
5:'Το διαγώνισμα προσομοίωσης 2016 της Περιφέρειας Βορείου Αιγαίου, με θέματα και ενδεικτικές απαντήσεις σε PDF.',
8:'Αν το όριο της f(x) + f′(x) στο +∞ είναι 0, να αποδειχθεί ότι και τα όρια των f(x) και f′(x) είναι 0.',
9:'Αν f παραγωγίσιμη με συνεχή παράγωγο και f(x) → 0 στο +∞, είναι υποχρεωτικά f′(x) → 0; Σωστό ή Λάθος;',
12:'Σημειώσεις με θεωρία, παραδείγματα, ασκήσεις και διαγωνίσματα για τα Μαθηματικά Κατεύθυνσης και Γενικής Παιδείας.',
13:'Επαναληπτικό διαγώνισμα σε όλη την ύλη (2016) για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, με λύσεις, σε PDF.',
14:'Πέντε επαναληπτικά διαγωνίσματα σε όλη την ύλη των Μαθηματικών Κατεύθυνσης (2016), με τις λύσεις τους.',
15:'Τρία διαγωνίσματα στον Διαφορικό Λογισμό (2016) για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε PDF και Word.',
16:'Αν η f είναι συνεχής και ∫ₓ¹ f(t)dt ≥ (1 − x²)/2 για κάθε x, να αποδειχθεί ότι ∫₀¹ f²(t)dt ≥ 1/3 (IMC 1995).',
17:'Δύο επαναληπτικά διαγωνίσματα (2016) σε όλη την ύλη των Μαθηματικών Κατεύθυνσης, με λύσεις, σε αρχεία PDF.',
18:'Αν f(0) = 2, f′(0) = −2 και f(1) = 1, υπάρχει ξ ∈ (0, 1) με f(ξ)f′(ξ) + f″(ξ) = 0 (IMC 1998).',
19:'Υπάρχει συνάρτηση f: ℝ → ℝ της οποίας η παράγωγος να είναι η αντίστροφή της, δηλαδή f′ = f⁻¹;',
20:'Αν f(1) = 1, f(2) > 2, f(3) < 3 και f(4) = 4, υπάρχει ξ ∈ (1, 4) με f″(ξ) = 0. Με χειρόγραφη λύση.',
22:'Το 1ο διαγώνισμα προσομοίωσης (2016) για τις Πανελλαδικές στα Μαθηματικά Κατεύθυνσης, σε αρχείο PDF.',
24:'Το online εργαλείο του Wolfram|Alpha για τον υπολογισμό παραγώγων, με τα βήματα της λύσης.',
25:'Τι κοινό έχουν η εξίσωση √x = x − 2 και η ανίσωση aˣ ≥ x + 1; Αναγκαίες αλλά όχι ικανές συνθήκες.',
26:'161 ασκήσεις στο θεώρημα Bolzano από όλη την ύλη των Μαθηματικών Κατεύθυνσης, σε PDF 65 σελίδων.',
27:'Η άσκηση της εβδομάδας για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου (15 Φεβρουαρίου 2016), σε έγγραφο Google.',
28:'Οι ασκήσεις της ημέρας του lisari για τον Ιανουάριο 2016, για τα Μαθηματικά Κατεύθυνσης, σε παρουσίαση.',
29:'Φυλλάδιο με σειρά ασκήσεων στις συνέπειες του θεωρήματος μέσης τιμής, για τη Γ΄ Λυκείου, σε αρχείο PDF.',
30:'Η άσκηση της εβδομάδας για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου (1 Φεβρουαρίου 2016), σε έγγραφο Google.',
31:'Αν η συνεχής f: [0, 1] → [−1/3, 2/3] είναι επί και ∫₀¹ f = 0, να αποδειχθεί ότι ∫₀¹ f³ ≤ 1/9.',
32:'Η άσκηση της εβδομάδας για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου (25 Ιανουαρίου 2016), σε έγγραφο Google.',
33:'Να αποδειχθεί ότι (1/3)∫₀¹ (2ˣ + 5ˣ + 7ˣ)(9ˣ + 7ˣ + 1)dx < 1/ln2 + 34/ln35 + 62/ln63.',
34:'Η σύνθεση συναρτήσεων f∘g και η αντίστροφη συνάρτηση f⁻¹ σε δύο εικόνες με «μηχανές» συναρτήσεων.',
35:'Η άσκηση της εβδομάδας για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου (18 Ιανουαρίου 2016), σε αρχείο PDF.',
36:'Διαγώνισμα για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, με ύλη έως και τον ρυθμό μεταβολής, σε αρχείο PDF.',
37:'Διαγώνισμα προσομοίωσης (2016) για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε παρουσίαση.',
38:'Από τη γραφική παράσταση της y = g(x) να βρεθεί ποια σχέση ανάμεσα στις g′(−2), g′(0), g′(2) είναι σωστή.',
39:'Είκοσι επαναληπτικά θέματα (τεύχος 3ο, 2014–2015) για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου.',
40:'Τρίωρο επαναληπτικό διαγώνισμα προσομοίωσης (2015) για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε PDF.',
41:'Η άσκηση της εβδομάδας για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου (28 Δεκεμβρίου 2015), σε αρχείο PDF.',
43:'Να υπολογιστεί το αόριστο ολοκλήρωμα της 1/(x⁹ − x). Μια άσκηση με ανάλυση σε απλά κλάσματα.',
44:'Είκοσι λυμένες ασκήσεις για επανάληψη στις παραγώγους, για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε PDF.',
45:'Η άσκηση της εβδομάδας για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου (14 Δεκεμβρίου 2015), σε αρχείο PDF.',
46:'Αν η f έχει τουλάχιστον πέντε ρίζες, η f + 6f′ + 12f″ + 8f‴ έχει τουλάχιστον δύο (Putnam 2015 B1).',
47:'Διαγώνισμα στα όρια για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε παρουσίαση.',
48:'Εισαγωγικά στοιχεία Διαφορικού Λογισμού: εισήγηση στο 2ο Συνέδριο Διδακτικής της ΟΕΦΕ (Ιωάννινα, 2014).',
49:'Η άσκηση της εβδομάδας για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου (7 Δεκεμβρίου 2015), σε αρχείο PDF.'}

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
