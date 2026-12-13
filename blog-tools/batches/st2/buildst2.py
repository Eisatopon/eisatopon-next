"""st2: Μαθηματικά κατεύθυνσης Β Λυκείου 2018–4/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={21:'Σύντομη ανάρτηση για τον tesseract, υποσύνολο της πληρέστερης st2#11 (ίδιο θέμα, ίδια στοιχεία)',
 39:'Σύντομη ανάρτηση για τη στερεά γωνία, υποσύνολο της πληρέστερης st1#35 (ίδιος τύπος, ίδιο παράδειγμα Ήλιου–Σελήνης)',
 48:'Ζητά να «βρεθούν» ακέραιες ακμές με όλες τις διαγωνίους ακέραιες, δηλαδή το τέλειο ορθογώνιο παραλληλεπίπεδο, που είναι ανοικτό πρόβλημα· το θέμα παρουσιάζεται σωστά στη st1#13'}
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
_OPT9=r'<div style="text-align: center;">\[(A)\ \frac{\sqrt{6}}{2}\qquad (B)\ \frac{5}{4}\qquad (C)\ \sqrt{2}\qquad (D)\ \frac{5}{8}\qquad (E)\ \frac{3}{4}\]</div>'+'\n'
PREKX={9:lambda c:re.sub(r'<span class="katex-display">.*?</math>\s*',lambda m:_OPT9,c,flags=re.S)}
TY={4:[('Δείε εδώ','Δείτε εδώ')],7:[('του τύπου του Ηροδότου για τρίγωνα','του τύπου του Ήρωνα για τρίγωνα')],
 8:[('Να βρεθεί τον όγκο','Να βρεθεί ο όγκος')],
 16:[('Αν ο λόγος του όγκου του κώνου προς τον όγκο του πρίσματος είναι $\\frac{m}{n}$ για θετικούς και σχετικά πρώτους ακέραιους m και n','Αν ο λόγος του όγκου του κώνου προς τον όγκο του πρίσματος γράφεται στη μορφή $\\frac{m\\pi}{n}$ με θετικούς και σχετικά πρώτους ακέραιους m και n')],
 22:[('είναι τα τετράγωνα ABCD, ABFE, CDHG, ADHE και EFGH','είναι τα τετράπλευρα ABCD, ABFE, CDHG, ADHE, BCGF και EFGH'),('του τετραγώνου XYZW','του τετραπλεύρου XYZW')],
 23:[('Αυτά τα αντίθετα ζεύγη <strong data-end="1067" data-start="1053">συμπίπτουν</strong> μεταξύ τους','Οι ευθείες που ενώνουν τα σημεία κάθε αντίθετου ζεύγους <strong>συντρέχουν</strong>')],
 24:[('κάθε κορυφή ενώνει ένα τρίγωνο και δύο τετράγωνα','σε κάθε κορυφή συναντώνται ένα τρίγωνο και τρία τετράγωνα')],
 26:[('έδραά','έδρα')],
 45:[('Σε αντίθεση με τα κανονικά αντίπρισματα, όπου οι βάσεις συνδέονται με παραλληλόγραμμα','Σε αντίθεση με τα πρίσματα, όπου οι βάσεις συνδέονται με παραλληλόγραμμα')],
 18:[(re.compile(r'<a href="https://www\.eisatopon\.gr/2012/03/blog-post_3582\.html">([^<]*)</a>'),'\\1')],
 44:[(re.compile(r'<a href="https://www\.eisatopon\.gr/2012/03/blog-post_3582\.html">([^<]*)</a>'),'\\1')]}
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
TITLE={0: 'Όγκος και επιφάνεια του υπερ-ελλειψοειδούς', 1: 'Τομή τεσσάρων κώνων σε τετράγωνο πλευράς 1', 2: '🔷 Το “Noperthedron” — Το πρώτο κυρτό πολυεδρικό στερεό που δεν είναι Rupert!', 3: 'Λόγος ακτίνων σε κόλουρο κώνο με εγγεγραμμένη σφαίρα', 4: 'Τρεις πλίνθοι κι ένας χάρακας 🧱📏', 5: 'Κύλινδρος — Ορισμός, ιδιότητες, εμβαδόν και όγκος', 6: 'Λόγος όγκου οκταέδρου και κύβου', 7: 'Ο Τύπος του Cayley–Menger: Ο Όγκος Ενός Τετραέδρου', 8: 'Όγκος Τετραέδρου από Δοσμένες Έδρες', 9: 'Τετραπλευρική τομή κύβου από επίπεδο', 10: 'Ο Τύπος του Euler για Πολύεδρα: Παράδειγμα και Εφαρμογή σε Πρόβλημα AIME', 11: 'Από το Τετράγωνο στον Υπερκύβο – Το Μαθηματικό Ταξίδι προς το Tesseract', 12: 'Το Χωνάκι Παγωτού: Αναλογία Ύψους και Ακτίνας', 13: 'Επιφάνεια Κύβου και Κανονικού Τετραέδρου', 14: '🔹 Λωρίδα σε Κυλινδρικό Σιλό – Υπολογισμός Εμβαδού', 15: '🔹 Κορυφές Πυραμίδας σε Σφαίρα', 16: 'Ο Κώνος μέσα στο Πρίσμα – Ποιος είναι ο λόγος των όγκων;', 17: 'Το θεώρημα της πυραμίδας που θα λάτρευε ο Πυθαγόρας!', 18: 'Περιστροφή Επιπέδου γύρω από Ευθεία: Ποια Γωνία Αρκεί για να Αλλάξει η Κλίση;', 19: '🔷 Πόσος Είναι ο Όγκος του Κύβου Μέσα στο Τετράεδρο;', 20: 'Όταν τα Πεντάγωνα Γίνονται Τρισδιάστατα… Ποια Γωνία Απομένει;', 22: 'Ισότητα Εμβαδών σε Πολυεδρική Επιφάνεια', 23: '🔵 Εφαπτόμενες Σφαίρες και Το Απρόσμενο Θεώρημα του Soddy', 24: '🔷 Το Στερεό με το Παράξενο Όνομα: Μικρό Ρομβοκουβοκταέδρο!', 25: 'Τα Πλατωνικά Στερεά: Η Ομορφιά της Τέλειας Συμμετρίας', 26: '🧊 Το τετράεδρο που πέφτει πάντα στην ίδια έδρα', 27: 'Conical & Cylindrical Arithmetic', 28: 'Πώς Υπολογίζεται ο Όγκος Κώνου – Επεξηγηματικό GIF', 29: 'Γεωμετρία στο Διάστημα: Υπολογισμός Απόστασης από Σημείο σε Επίπεδο', 30: 'Υπολογισμός λόγου όγκων σε κεκλιμένο κύλινδρο', 31: '🔍 Ποιο είναι το μήκος της διαγωνίου σε υπερκύβο 4 διαστάσεων;', 32: 'Αναλογία Όγκων Κυλίνδρου, Κώνου και Σφαίρας - Αρχή του Καβαλιέρι', 33: '🚰 Γεμίζοντας μια Πισίνα με Κυλινδρικά Βαρέλια: Πόσα Χρειάζονται;', 34: '🔷 Ο 6-διάστατος Υπερκύβος (Hexeract)', 35: '🔄 Περιστροφή και Όγκος: Τι Στερεό Δημιουργείται;', 36: 'Διαγώνια Πρίσματα σε Κύβο: Βρείτε τον Όγκο', 37: '⚽ Η Γεωμετρία μιας Ποδοσφαιρικής Μπάλας: Πεντάγωνα, Εξάγωνα και Πλευρές', 38: 'Υπολογισμός του Όγκου Τετραέδρου με Κορυφές Αριθμούς Fibonacci', 40: 'Αναπτύγματα στερεών σχημάτων', 41: 'Ορθογώνιο Παραλληλεπίπεδο και Κολλητική Ταινία', 42: 'Η Μεγάλη Πυραμίδα της Γκίζας', 43: 'Όταν η Σφαίρα Φέρνει Συμμετρία σε ένα Τετράεδρο!', 44: 'Ελάχιστη Απόσταση σε Κυλινδρική Επιφάνεια', 45: 'Πενταγραμμικό Αντίπρισμα: Μια Ματιά στον Αστεροειδή Κόσμο των Πολυέδρων', 46: 'Μαθηματικό Πρόβλημα με Καρπούζι: Υπολογισμός Επιφάνειας μετά από Κοπή', 47: 'Εμβαδόν επιφάνειας σφαίρας', 49: 'Ο Πάπυρος της Μόσχας και ο Όγκος της Κόλουρης Πυραμίδας'}
D={0: 'Να υπολογιστούν ο όγκος και η ολική επιφάνεια της περιοχής του ℝ³ που ορίζεται από την επιφάνεια x^(2/3) + y^(2/3) + z^(2/3) = 1.', 1: 'Στις κορυφές τετραγώνου πλευράς 1 τοποθετούνται τέσσερις ορθοί κώνοι με άξονα τη διαγώνιο. Να βρεθεί ο όγκος της κοινής τους τομής.', 2: 'Το Noperthedron των Steininger και Yurkevich (2025), με 90 κορυφές: το πρώτο κυρτό πολύεδρο που αποδείχθηκε ότι δεν έχει την ιδιότητα Rupert.', 3: 'Σφαίρα εγγεγραμμένη σε κόλουρο κώνο, με όγκο κόλουρου διπλάσιο από της σφαίρας. Ποιος είναι ο λόγος R/r των ακτίνων των βάσεων;', 4: 'Με τρεις ίδιους πλίνθους και έναν χάρακα, πώς μετράμε τη χωρική διαγώνιο ενός πλίνθου χωρίς καμία αριθμητική πράξη;', 5: 'Ο κύλινδρος: ορισμός, ορθός και κεκλιμένος κύλινδρος, πλευρική και ολική επιφάνεια 2πrh και 2πr² + 2πrh, όγκος πr²h.', 6: 'Ενώνουμε τα κέντρα των εδρών ενός κύβου και σχηματίζεται κανονικό οκτάεδρο. Ποιος είναι ο λόγος του όγκου του προς τον όγκο του κύβου;', 7: 'Ο τύπος Cayley–Menger δίνει τον όγκο τετραέδρου μόνο από τα μήκη των έξι ακμών του, μέσω μιας ορίζουσας 5 × 5.', 8: 'Τετράεδρο με AB = 3 cm, εμβαδά εδρών ABC = 15 cm² και ABD = 12 cm² και γωνία 30° ανάμεσά τους. Να βρεθεί ο όγκος του.', 9: 'Επίπεδο από δύο απέναντι κορυφές μοναδιαίου κύβου και τα μέσα δύο απέναντι ακμών τον τέμνει σε τετράπλευρο. Ποιο είναι το εμβαδόν του;', 10: 'Ο τύπος του Euler V − E + F = 2 και το πρόβλημα AIME 1988 #10: πόσα τμήματα ανάμεσα σε κορυφές ενός πολυέδρου βρίσκονται στο εσωτερικό του; (840)', 11: 'Ο tesseract, ο υπερκύβος των τεσσάρων διαστάσεων: πώς προκύπτει από σημείο, τμήμα, τετράγωνο και κύβο, με 8 κύβους, 24 έδρες, 32 ακμές, 16 κορυφές.', 12: 'Χωνάκι παγωτού: σφαίρα και κώνος με ίδια διάμετρο. Το λιωμένο παγωτό (75% του όγκου) γεμίζει τον κώνο. Ποιος είναι ο λόγος ύψους προς ακτίνα;', 13: 'Τέσσερις κορυφές κύβου σχηματίζουν κανονικό τετράεδρο. Ποιος είναι ο λόγος της επιφάνειας του κύβου προς την επιφάνεια του τετραέδρου;', 14: 'Κόκκινη λωρίδα πλάτους 3 ποδιών κάνει δύο στροφές γύρω από κυλινδρικό σιλό διαμέτρου 30 και ύψους 80 ποδιών. Ποιο είναι το εμβαδόν της;', 15: 'Ορθή τετραγωνική πυραμίδα με όγκο 54 και βάση πλευράς 6 έχει όλες τις κορυφές πάνω σε σφαίρα. Να βρεθεί η ακτίνα της σφαίρας.', 16: 'Ορθός κώνος εγγεγραμμένος σε ορθό πρίσμα με τετράγωνη βάση. Ποιος είναι ο λόγος του όγκου του κώνου προς τον όγκο του πρίσματος;', 17: 'Το θεώρημα του De Gua σε βίντεο: τρία ορθογώνια τρίγωνα με εμβαδά A, B, C σχηματίζουν πυραμίδα με βάση εμβαδού D και A² + B² + C² = D².', 18: 'Ευθεία σχηματίζει γωνία 40° με επίπεδο. Πόσο πρέπει να στραφεί γύρω της ένα επίπεδο που την περιέχει για να σχηματίσει γωνία 45°;', 19: 'Κύβος εγγεγραμμένος σε κανονικό τετράεδρο ακμής 1, με δύο κορυφές του κύβου σε κάθε έδρα. Να βρεθεί ο όγκος του κύβου.', 20: 'Ένα ισόπλευρο πεντάγωνο στον τρισδιάστατο χώρο έχει τέσσερις ορθές γωνίες. Ποια μπορεί να είναι η πέμπτη γωνία του;', 22: 'Κυρτό πολύεδρο με έδρες τετράπλευρα και ορθές τριεδρικές γωνίες στις κορυφές A και G: μια ισότητα αθροισμάτων τετραγώνων εμβαδών εδρών.', 23: 'Εφαπτόμενες σφαίρες: τα σημεία επαφής τεσσάρων σφαιρών, το εξάσφαιρο του Soddy, ένα sangaku με 30 σφαίρες και επεκτάσεις.', 24: 'Το μικρό ρομβοκυβοκτάεδρο, ένα αρχιμήδειο στερεό με 18 τετράγωνα και 8 ισόπλευρα τρίγωνα, όπου σε κάθε κορυφή συναντώνται ένα τρίγωνο και τρία τετράγωνα.', 25: 'Τα πέντε πλατωνικά στερεά: γιατί είναι μόνο πέντε, οι έδρες, οι κορυφές και οι ακμές τους, και λίγα λόγια για το καθένα.', 26: 'Ένα μονοσταθές τετράεδρο από ανομοιόμορφο υλικό που πέφτει πάντα στην ίδια έδρα: η ομάδα του Gábor Domokos επιβεβαίωσε μια εικασία του Conway.', 27: 'Αριθμητική με κώνους και κυλίνδρους: ένας κύλινδρος γεμίζει 3 κωνικά ποτήρια, 6 μισογεμάτα ή 24 γεμάτα ως το μισό ύψος.', 28: 'Πώς υπολογίζεται ο όγκος του κώνου: ένα επεξηγηματικό κινούμενο σχήμα σε βίντεο.', 29: 'Η απόσταση του σημείου (a, b, c) από το επίπεδο Ax + By + Cz + D = 0 με την ανισότητα Cauchy–Schwarz: |Aa + Bb + Cc + D|/√(A² + B² + C²).', 30: 'Κύλινδρος γεμάτος νερό γέρνει και χύνεται νερό. Αν 3|AB| = 2|BC|, ποιος είναι ο λόγος του νερού που χύθηκε προς το νερό που έμεινε;', 31: 'Ένας υπερκύβος 4 διαστάσεων έχει πλευρά 3,5 cm. Πόσο είναι το μήκος της κύριας διαγωνίου του;', 32: 'Κύλινδρος, κώνος και σφαίρα με ίσες ακτίνες κάτω από μια οριζόντια ράβδο. Σε ποια αναλογία είναι οι όγκοι τους; Η αρχή του Cavalieri.', 33: 'Πισίνα π × 2 × 3 μέτρων γεμίζει με κυλινδρικά βαρέλια ύψους και διαμέτρου 1 μέτρου. Πόσα βαρέλια χρειάζονται τουλάχιστον;', 34: 'Ο υπερκύβος των έξι διαστάσεων (hexeract): 64 κορυφές, 192 ακμές, 240 τετράγωνα, 160 κύβοι, 60 tesseracts και 12 πεντακύβοι.', 35: 'Χρωματισμένο σχήμα σε πλέγμα τετραγώνων εμβαδού 2 cm² περιστρέφεται γύρω από μια γραμμή. Ποιος είναι ο όγκος του στερεού που δημιουργείται;', 36: 'Κύβος ακμής 6 cm με την πάνω και την κάτω έδρα χωρισμένες σε 9 τετράγωνα. Δύο ορθογώνια πρίσματα μέσα του: να βρεθεί ο όγκος τους.', 37: 'Η γεωμετρία της μπάλας ποδοσφαίρου: 12 κανονικά πεντάγωνα περιβαλλόμενα από εξάγωνα. Πόσα εξάγωνα και πόσες ακμές έχει;', 38: 'Να βρεθεί ο όγκος του τετραέδρου με κορυφές (Fₙ, Fₙ₊₁, Fₙ₊₂), …, (Fₙ₊₉, Fₙ₊₁₀, Fₙ₊₁₁), όπου Fₙ οι αριθμοί Fibonacci.', 40: 'Αναπτύγματα στερεών σε κινούμενο σχήμα: πώς ένα ανάπτυγμα από χαρτί διπλώνεται και σχηματίζει ορθογώνιο παραλληλεπίπεδο.', 41: 'Κουτί με τετράγωνη βάση κλείνει με δύο ταινίες πλάτους 1, συνολικού εμβαδού 25. Αν η επιφάνεια του κουτιού είναι 182, ποιος είναι ο όγκος του;', 42: 'Η Μεγάλη Πυραμίδα της Γκίζας με ύψος 483 πόδια και βάση 756 πόδια, από λίθους 7 × 7 × 14 ποδιών των 70 τόνων. Πόσοι τόνοι πέτρας χρησιμοποιήθηκαν;', 43: 'Σε τετράεδρο με εγγεγραμμένη σφαίρα, οι ενώσεις των σημείων επαφής με τις κορυφές δημιουργούν 12 τρίγωνα με εντυπωσιακές ισότητες γωνιών.', 44: 'Μυρμήγκι στην πλευρική επιφάνεια κυλίνδρου ακτίνας 4 cm και ύψους 16π cm πάει από την κάτω στην άνω βάση. Ποια είναι η ελάχιστη διαδρομή;', 45: 'Το πενταγραμμικό αντίπρισμα: μη κυρτό πολύεδρο με δύο πεντάγραμμα και 10 ισόπλευρα τρίγωνα, με V − E + F = 10 − 20 + 12 = 2.', 46: 'Σφαιρικό καρπούζι ακτίνας 12 cm κόβεται σε 5 ίσα κομμάτια. Ποιο είναι το συνολικό εμβαδόν επιφάνειας των κομματιών σε π cm²;', 47: 'Το εμβαδόν της επιφάνειας της σφαίρας 4πr² σε ένα κινούμενο σχήμα που ξεκινά από ένα φύλλο χαρτί.', 49: 'Ο Πάπυρος της Μόσχας υπολογίζει τον όγκο κόλουρης πυραμίδας ύψους 6 με πλευρές βάσεων 4 και 2 σε 56: ο τύπος V = h(a² + ab + b²)/3.'}

BLK=re.compile(r'<div[^>]*>\s*(?:<a [^>]*>)?\s*<img[^>]*>\s*(?:</a>)?\s*</div>')
UMI={cp:chr(ord('a')+cp-0x1D44E) for cp in range(0x1D44E,0x1D468)}|{0x1D455:'h'}|{cp:chr(ord('A')+cp-0x1D434) for cp in range(0x1D434,0x1D44E)}|{0x1D6ED:'M',0x1D6E2:'A'}|{cp:chr(ord('0')+cp-0x1D7CE) for cp in range(0x1D7CE,0x1D7D8)}|{cp:chr(ord('a')+cp-0x1D482) for cp in range(0x1D482,0x1D49C)}|{cp:chr(ord('A')+cp-0x1D468) for cp in range(0x1D468,0x1D482)}|{cp:chr(ord('a')+cp-0x1D41A) for cp in range(0x1D41A,0x1D434)}
out={};SZ={}
for k,p in enumerate(ids):
    if k in SKIP: continue
    j=json.load(open(p+'.json'));c=KX(PREKX.get(k,lambda x:x)(j['content']))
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
