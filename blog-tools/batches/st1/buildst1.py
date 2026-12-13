"""st1: Μαθηματικά κατεύθυνσης Β Λυκείου 2018–4/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={29:'Ο κεντρικός ισχυρισμός («ο Euler κατέγραψε για πρώτη φορά τον τύπο του όγκου της σφαίρας», «282 χρόνια») είναι παραπλανητικός: ο τύπος οφείλεται στον Αρχιμήδη· το «282 χρόνια» προέρχεται από viral tweet χωρίς πηγή'}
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
TY={24:[(re.compile(r'\Z'),'\n</div>\n')],
 20:[('κοντά στην πύλη Αχραντίνα','κοντά στην Ακραγαντίνη πύλη (porta Agrigentina)')],
 22:[('(το άθροισμα των γωνιών σε ακτίνια, διαιρεμένο με 2)','(το άθροισμα των τριών πλευρών-τόξων \\( a, b, c \\) σε ακτίνια, διαιρεμένο με 2)'),
     ('Χρησιμοποιώντας τη μέση ακτίνα της Γης','Χρησιμοποιώντας την ισημερινή ακτίνα της Γης')],
 32:[('ένα πιο γενικό και <strong data-end="3279" data-start="3264">ακόμη άλυτο</strong> ερώτημα','ένα πιο γενικό ερώτημα, που έμεινε <strong>ανοιχτό μέχρι το 2025</strong>'),
     ('Το ερώτημα αυτό παραμένει ανοιχτό στην τοπολογία, αποκαλύπτοντας πόσο ανεξερεύνητος παραμένει ο κόσμος της χωρικής βελτιστοποίησης.','Η απάντηση είναι αρνητική: το 2025 οι Jakob Steininger και Sergey Yurkevich κατασκεύασαν ένα κυρτό πολύεδρο με 90 κορυφές, το <strong>Noperthedron</strong>, και απέδειξαν ότι δεν μπορεί να περάσει μέσα από αντίγραφο του εαυτού του (arXiv:2508.18475).')],
 33:[('Ανήκει στην οικογένεια των <strong data-end="472" data-start="449">Καταλανικών στερεών</strong>, τα οποία είναι τα δυϊκά των αρχιμηδείων στερεών. Συγκεκριμένα, το ρομβικό εννεακονταέδρο είναι το <strong data-end="640" data-start="572">δυϊκό στερεό του ικόσαεδρου με τριγωνικές και πενταγωνικές όψεις</strong>.','Είναι ένα <strong>ζωνοέδρο</strong> (zonohedron), κατασκευασμένο από τις 10 διαμέτρους του δωδεκαέδρου, με επιφανειακή ομοιότητα με το ρομβικό τριακονταέδρο.'),
     ('Η τιμή αυτή είναι εντυπωσιακά υψηλή, συγκρίσιμη με εκείνη των <strong data-end="1616" data-start="1590">κανονικών δεκαεξάεδρων</strong> (κύβων), γεγονός που δείχνει την αποδοτικότητα της μορφής του.','Η τιμή αυτή είναι πόρισμα της εικασίας του Kepler, και η βέλτιστη διάταξη επιτυγχάνεται σε πλέγμα Bravais (de Graaf κ.ά., 2011).')],
 37:[('κληθεί στο μέγιστο','γείρει στο μέγιστο')]}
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
TITLE={0: '🔺 Το Πολύεδρο του Császár: 7 Κορυφές και Ούτε Μία Διαγώνιος!', 1: '🔵 Το Εξάσφαιρο του Soddy – Γιατί Έξι Σφαίρες Σχηματίζουν Πάντα Ένα Κλειστό Δαχτυλίδι;', 2: '💧 Γεωμετρικός Γρίφος: Πόσο Νερό Περιέχει ο Κεκλιμένος Κύλινδρος;', 3: '🔷 Ο Τύπος του Euler: Τι Συνδέει τις Κορυφές, τις Ακμές και τις Έδρες Κάθε Κυρτού Πολυέδρου;', 4: '📐 Δύο Ίδια Φύλλα Χαρτιού, Δύο Κύλινδροι: Ποιος Έχει Μεγαλύτερο Όγκο;', 5: '🧊 Γεωμετρία στον χώρο: Ένα ενυδρείο από 5 κύβους και η τιμή της cotβ', 6: '🔺 Το θεώρημα του De Gua: Το Πυθαγόρειο θεώρημα σε ένα τετράεδρο', 7: '🔵 Soddy’s Hexlet — Έξι σφαίρες σε μια εντυπωσιακή αλυσίδα εφαπτομένων', 8: '🧊 Γεωμετρία στον κύβο — Ποιο είναι το μέτρο της γωνίας LMN;', 9: '🍞 Το παράδοξο της σφαιρικής φραντζόλας — Γιατί κάθε φέτα έχει την ίδια κόρα;', 10: '🔵 Ελλειψοειδές και Επίπεδο — Ποια Είναι η Ελάχιστη Απόσταση;', 11: '🔷 Ένας Πλάγιος Κώνος από μια Κωνική Τομή — Ποιος Είναι ο Όγκος του;', 12: '♾️ Η Καμπύλη του Viviani — Όταν μια σφαίρα και ένας κύλινδρος δημιουργούν ένα «8»', 13: '🧊 Το Τέλειο Ορθογώνιο Παραλληλεπίπεδο — Ένα απλό πρόβλημα που παραμένει άλυτο', 14: '🔺Δύο σφαίρες και ένα κανονικό τετράεδρο — Τρεις εντυπωσιακοί λόγοι', 15: '🔺Το πολύεδρο του Steffen: Ένα πολύεδρο που λυγίζει χωρίς να αλλάζουν οι έδρες του', 16: '🍦Σφαίρες Dandelin: Πώς Γεννιούνται οι Εστίες μιας Έλλειψης μέσα σε έναν Κώνο', 17: '🌐 Στερεογραφική Προβολή – Από τους Χάρτες στη Σφαίρα του Riemann', 18: 'Γεωμετρία στον Χώρο – 📐 Μια Ισότητα Εμβαδών σε Κυρτό Πολύεδρο', 19: '🔷 Η Τέλεια Οικογένεια - Πώς τα Πλατωνικά Στερεά Παράγουν το Ένα το Άλλο', 20: '🏛️ Ο Τάφος του Αρχιμήδη — Μια Ιστορία Ανακάλυψης', 21: '📐 Cube Route: η γωνία ανάμεσα στις κίτρινες γραμμές', 22: 'Το Σφαιρικό Τρίγωνο Μαδρίτης-Μόσχα-Καλκούτα - Μια Γεωγραφική Άσκηση Σφαιρικής Γεωμετρίας', 23: '📦 Γιατί ο Όγκος ενός Κύβου είναι α³; Η Απόδειξη Βήμα-Βήμα', 24: '⚽ Το Κομμένο Εικοσάεδρο: Από τη Μπάλα Ποδοσφαίρου στο Buckyball!', 25: '🔺 Κανονικό Τετράεδρο πάνω σε Παραβολοειδές: Ένα Πρόβλημα Γεωμετρίας στο Χώρο', 26: 'Ένα Κρυμμένο Τετράγωνο Μέσα σε Κύβο', 27: 'Ακτίνα περιγεγραμμένης σφαίρας τρισορθογώνιου τετραέδρου', 28: 'Μπορεί ένα επίπεδο σχήμα να κρύβει έναν τρισδιάστατο κόσμο;', 30: 'Ο Τύπος του Euler για τα Πολυέδρα: Τι κρύβει ο κύβος;', 31: 'Στερεό από ανάπτυγμα σε τετραγωνισμένο χαρτί – Υπολογισμός όγκου σε cm³', 32: 'Το μέγιστο ορθογώνιο μέσα σε έναν κύβο – Αναλογία, γωνίες και το πρόβλημα του Πρίγκιπα Ρούπερτ', 33: 'Το ρομβικό εννεακονταέδρο και η βέλτιστη πυκνότητα πλήρωσης', 34: 'Η Χρυσή Τομή και η Μεγάλη Πυραμίδα της Γκίζας', 35: 'Solid Angle (Στερεά Γωνία): Ορισμός, Τύποι και Παράδειγμα Ήλιος–Σελήνη', 36: 'Ποιος είναι ο όγκος ενός τόρου (torus);', 37: 'Νερό σε δύο κυλινδρικά ποτήρια', 38: 'Ποια έδρα είναι απέναντι από το αστέρι στο δωδεκάεδρο', 39: 'Ποιος Είναι ο Όγκος Ενός Κώνου ή Πυραμίδας;', 40: 'Έχει η Σφαίρα Ανάπτυγμα;', 41: 'Όγκος Ορθού Κυλίνδρου που Περιέχει τις Κορυφές Κύβου', 42: 'Ελάχιστη απόσταση δύο κύκλων σε κανονικό οκτάεδρο', 43: 'Όγκος Στερεού από Τρεις Όμοιους Κυλινδρικούς Σωλήνες', 44: 'Μήκος Νήματος Τυλιγμένου Τρεις Φορές γύρω από Κύλινδρο', 45: 'Μήκος ακμής κύβου τυλιγμένου με ταινία', 46: 'Μεγάλο τετράεδρο από τέσσερα ίσα περιβάλλοντα τετραέδρα', 47: 'Όγκος κοινής περιοχής δύο ορθών κυκλικών κώνων', 48: 'Ύψος ορθογώνιου κιβωτίου με σφαίρες', 49: 'Σφαίρα σε κόλουρο κώνο'}
D={0: 'Το πολύεδρο του Császár (1949) έχει 7 κορυφές, 21 ακμές, 14 έδρες και καμία διαγώνιο: κάθε κορυφή συνδέεται με όλες. Η επιφάνειά του είναι τόρος.', 1: 'Το εξάσφαιρο του Soddy: έξι σφαίρες εφαπτόμενες σε τρεις αρχικές κλείνουν πάντα δαχτυλίδι. Αντιστροφή, καμπυλότητες και ιστορία από τα sangaku.', 2: 'Ένας κυλινδρικός περιέκτης με νερό γέρνει όπως στο σχήμα. Από τις ενδείξεις 0 cm και 6 cm να υπολογιστεί ο όγκος του νερού.', 3: 'Ο τύπος του Euler V − E + F = 2 για κυρτά πολύεδρα: ο κύβος, τα πέντε πλατωνικά στερεά, λίγη ιστορία και μια μικρή πρόκληση.', 4: 'Δύο ίδια φύλλα 8,5 × 11 ιντσών τυλίγονται σε κοντό-πλατύ και ψηλό-στενό κύλινδρο. Έχουν τον ίδιο όγκο ή ο ένας χωρά περισσότερο;', 5: 'Ενυδρείο από 5 μοναδιαίους κύβους με ρωγμές ελάχιστου συνολικού μήκους στην επιφάνεια. Να υπολογιστεί η cot β της γωνίας KLM.', 6: 'Το θεώρημα του De Gua, το Πυθαγόρειο σε τρισορθογώνιο τετράεδρο: το τετράγωνο του εμβαδού της απέναντι έδρας ισούται με το άθροισμα των άλλων τριών.', 7: 'Αλυσίδες Soddy: να αποδειχθεί ότι υπάρχουν άπειρες αλυσίδες έξι σφαιρών εφαπτόμενων σε τρεις αρχικές και καμία με n ≠ 6.', 8: 'Τα L, M, N είναι μέσα ακμών ενός κύβου. Ποιο είναι το μέτρο της γωνίας LMN; Με υπόδειξη μέσω συντεταγμένων και εσωτερικού γινομένου.', 9: 'Γιατί κάθε φέτα ίσου πάχους μιας σφαίρας έχει την ίδια επιφάνεια κόρας: η σφαιρική ζώνη πάχους h έχει εμβαδόν 2πRh.', 10: 'Ποια είναι η ελάχιστη απόσταση ανάμεσα στο ελλειψοειδές x²/9 + y²/81 + z²/36 = 1 και στο επίπεδο 2x − 2y + z = 45;', 11: 'Το επίπεδο 3y + 4z = 35 τέμνει την κωνική επιφάνεια x² + y² = z² σε έλλειψη. Ποιος είναι ο όγκος του πλάγιου κώνου που σχηματίζεται;', 12: 'Η καμπύλη του Viviani, τομή σφαίρας και κυλίνδρου: κύκλος, παραβολή και «8» στις τρεις προβολές της, με παραμετρική περιγραφή.', 13: 'Το τέλειο ορθογώνιο παραλληλεπίπεδο: ακμές, διαγώνιοι εδρών και χωρική διαγώνιος ακέραιες. Το Euler brick 44, 117, 240 και ένα ανοικτό πρόβλημα.', 14: 'Σε κανονικό τετράεδρο εγγράφεται και περιγράφεται σφαίρα. Ποιοι είναι οι λόγοι των ακτίνων, των εμβαδών και των όγκων τους;', 15: 'Το πολύεδρο του Steffen λυγίζει χωρίς να αλλάζουν οι έδρες του: 9 κορυφές, 21 ακμές, 14 έδρες, το θεώρημα των φυσούνων και το ρεκόρ του 2024.', 16: 'Οι σφαίρες Dandelin: πώς οι εστίες της έλλειψης προκύπτουν ως σημεία επαφής δύο σφαιρών με το επίπεδο που τέμνει τον κώνο.', 17: 'Η στερεογραφική προβολή από τη σφαίρα στο επίπεδο, το σημείο στο άπειρο και η σφαίρα του Riemann. Γιατί διατηρεί τις γωνίες και τους κύκλους.', 18: 'Σε κυρτό πολύεδρο με ορθές τριεδρικές γωνίες στις κορυφές A και G, να αποδειχθεί μια ισότητα αθροισμάτων τετραγώνων εμβαδών εδρών.', 19: 'Δυικά πλατωνικά στερεά: κύβος–οκτάεδρο, δωδεκάεδρο–εικοσάεδρο και το αυτοδυικό τετράεδρο. Ποιο γεμίζει περισσότερο την περιγεγραμμένη σφαίρα;', 20: 'Ο Αρχιμήδης ζήτησε σφαίρα μέσα σε κύλινδρο στον τάφο του. Ο Κικέρων τον ανακάλυψε το 75 π.Χ. κοντά στην Ακραγαντίνη πύλη των Συρακουσών.', 21: 'Σε έναν κύβο δύο κίτρινες γραμμές είναι διαγώνιοι δύο εδρών. Ποια γωνία σχηματίζουν; Η απάντηση είναι 60° με ένα κομψό τέχνασμα.', 22: 'Το εμβαδόν του σφαιρικού τριγώνου Μαδρίτη–Μόσχα–Καλκούτα με τον τύπο του L’Huilier, και η πρόκληση: είναι η Τασκένδη μέσα στο τρίγωνο;', 23: 'Γιατί ο όγκος του κύβου είναι α³: μια διαισθητική απόδειξη με μοναδιαίους κύβους και μια αυστηρή με τομές και ολοκλήρωμα.', 24: 'Το κομμένο εικοσάεδρο με 32 έδρες: από τη μπάλα ποδοσφαίρου Telstar στο μόριο C60, το buckyball, και το Νόμπελ Χημείας 1996.', 25: 'Υπάρχουν ισόπλευρα τρίγωνα πάνω στην παραβολή y = x². Υπάρχει κανονικό τετράεδρο με κορυφές πάνω στο παραβολοειδές z = x² + y²;', 26: 'Σημεία P, Q, R, S πάνω σε τέσσερις ακμές κύβου: να αποδειχθεί ότι μπορούν να επιλεγούν ώστε το PQRS να είναι τετράγωνο.', 27: 'Τρισορθογώνιο τετράεδρο OABC με OA = a, OB = b, OC = c. Η ακτίνα της περιγεγραμμένης σφαίρας είναι R = ½√(a² + b² + c²).', 28: 'Μπορεί ένα επίπεδο σχήμα να κρύβει έναν τρισδιάστατο κόσμο; Ένα κείμενο του Κώστα Δόρτσιου με διαδραστική κατασκευή στο GeoGebra.', 30: 'Ο τύπος του Euler V − E + F = 2 για τα πολύεδρα, επαληθευμένος στον κύβο ενός animation: 8 κορυφές, 12 ακμές, 6 έδρες.', 31: 'Ανάπτυγμα στερεού σε τετραγωνισμένο χαρτί πλευράς 3 cm, με ένα ισόπλευρο τρίγωνο. Να βρεθεί ο όγκος του στερεού σε cm³.', 32: 'Το μεγαλύτερο ορθογώνιο δεδομένης αναλογίας που χωρά σε κύβο, το πρόβλημα του Πρίγκιπα Ρούπερτ και το Noperthedron του 2025.', 33: 'Το ρομβικό εννεακονταέδρο, ένα ζωνοέδρο με 90 ρομβικές έδρες, και η βέλτιστη πυκνότητα πλήρωσής του 16 − 34/√5 ≈ 0,7947.', 34: 'Η χρυσή πυραμίδα με αναλογία μισής βάσης, ύψους και αποστήματος 1 : √φ : φ, και πόσο κοντά της είναι η Μεγάλη Πυραμίδα της Γκίζας.', 35: 'Η στερεά γωνία: ορισμός, μονάδα steradian, τύπος για κυκλικό κώνο Ω = 2π(1 − cos θ) και το παράδειγμα του Ήλιου και της Σελήνης.', 36: 'Ο όγκος του τόρου: V = 2π²Rr² με τις ακτίνες R και r, ή V = (π²/4)(a + b)(b − a)² με την εσωτερική και την εξωτερική ακτίνα.', 37: 'Δύο ίδια κυλινδρικά ποτήρια με βάση 12π cm² έχουν την ίδια ποσότητα νερού και την ίδια στάθμη, το ένα όρθιο και το άλλο γερμένο. Πόσο νερό έχουν;', 38: 'Αν το ανάπτυγμα του σχήματος διπλωθεί σε δωδεκάεδρο, ποια έδρα θα βρεθεί ακριβώς απέναντι από την έδρα με το αστέρι;', 39: 'Ο όγκος κώνου και πυραμίδας είναι το 1/3 του εμβαδού βάσης επί το ύψος. Μια γεωμετρική απόδειξη με τρεις πυραμίδες που σχηματίζουν κύβο.', 40: 'Έχει η σφαίρα ανάπτυγμα; Γιατί η καμπύλη επιφάνειά της δεν απλώνεται στο επίπεδο χωρίς παραμόρφωση, όπως η φλούδα ενός πορτοκαλιού.', 41: 'Ορθός κύλινδρος με κέντρα βάσεων δύο αντιδιαμετρικές κορυφές X, Y μοναδιαίου κύβου περιέχει στην επιφάνειά του όλες τις κορυφές. Ποιος είναι ο όγκος του;', 42: 'Σε κανονικό οκτάεδρο ακμής 2 δίνονται οι εγγεγραμμένοι κύκλοι δύο εδρών. Ποια είναι η ελάχιστη απόσταση ανάμεσα στους δύο κύκλους;', 43: 'Να υπολογιστεί ο όγκος του στερεού από τρεις όμοια κομμένους κυλινδρικούς σωλήνες, με δεδομένες πλευρές εσωτερικού και εξωτερικού ισόπλευρου τριγώνου.', 44: 'Κύλινδρος ύψους 18 cm και περιμέτρου βάσης 8 cm. Ένα νήμα τυλίγεται σφιχτά τρεις φορές από κάτω ως πάνω. Πόσο είναι το μήκος του;', 45: 'Κυβικό πακέτο τυλιγμένο με ταινία: το εμβαδόν των κίτρινων περιοχών είναι το μισό της ακάλυπτης επιφάνειας. Να βρεθεί η ακμή του κύβου.', 46: 'Κανονικό τετράεδρο πλευράς 1 περιβάλλεται από τέσσερα ίσα τετράεδρα. Οι τέσσερις ελεύθερες κορυφές τους σχηματίζουν μεγαλύτερο τετράεδρο. Πλευρά;', 47: 'Δύο ορθοί κυκλικοί κώνοι ύψους h με ακτίνες R και r, ο ένας ανεστραμμένος. Τύπος για τον όγκο της κοινής τους περιοχής.', 48: 'Ορθογώνιο κιβώτιο περιέχει μία σφαίρα ακτίνας 2 και τέσσερις σφαίρες ακτίνας 1, όλες εφαπτόμενες. Να βρεθεί το ύψος του κιβωτίου.', 49: 'Σφαίρα εγγεγραμμένη σε κόλουρο κώνο με όγκο διπλάσιο της σφαίρας. Αν R και r οι ακτίνες των βάσεων, να βρεθεί ο λόγος R/r.'}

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
