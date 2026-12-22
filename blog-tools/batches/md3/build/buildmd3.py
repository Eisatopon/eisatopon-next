"""md3: Μαθηματικοί διαγωνισμοί 3/2025–7/2025."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={1: 'Διπλότυπο της a16 «Περιοδικότητα ή Χάος;» (ίδια εκφώνηση AIME 2001 II Π3· η #1 προσθέτει μόνο άσχετη εικόνα)', 16: 'Διπλότυπο της b233 «Γάλα για βούτυρο» (ίδιο πρόβλημα με άλλα ονόματα φαρμών· η b233 έχει υπόδειξη και απάντηση)'}
DRAFT={22: 'Η εικόνα γράφει «Γιάννηι» αντί «Γιάννης»· επίσης οι συνθήκες ικανοποιούνται μόνο με βαθμούς μισής μονάδας — χρειάζεται νέα εικόνα/έλεγχος'}
DELS=dict(SKIP)
EXTDEL={'337110920341698099': 'md1#11 Χειρότερο διπλότυπο της md3#5 (Alberta AHSMC: η md1#11 έχει μόνο 2 γενικούς συνδέσμους· η md3#5 έχει κανονισμό και 72 άμεσους συνδέσμους + τον επίσημο)'}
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
import sys as _s;_s.path.insert(0,'/tmp/claude-0/s/436192197584/scratchpad');from katex2tex import convert as KX
PREKX={}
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
exec(open('/tmp/claude-0/s/436192197584/scratchpad/_khtml.py').read())
import json as _j
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md3_ty.json')).items()}
TY={}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    f=(lambda c,f=f:re.sub(r'(\\mathrm\{(?:ημ|συν|εφ|σφ)\})\\,(\^)',r'\1\2',f(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={}
PRE={k:_comp(PRE.get(k)) for k in range(50)}


def _mkpre(L):
    def f(c,L=L):
        for o,n in L:
            assert c.count(o)==1,o[:60]; c=c.replace(o,n)
        return c
    return f
for _k,_L in _PRE.items(): PREKX[_k]=_mkpre(_L)

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md3_img.json')).items()}
def _mkimg(st):
    def f(c,st=st):
        m=re.search(r'<img[^>]*>(?:\s*</a>)?\s*</div>',c) or re.search(r'<img[^>]*>(?:\s*</a>)?',c)
        assert m
        return c[:m.end()]+'\n<p style="text-align:center;">'+st+'</p>\n'+c[m.end():]
    return f
for _k,_s in _IMG.items():
    _f5=_mkimg(_s); _g5=PREKX.get(_k)
    PREKX[_k]=(lambda c,_f=_f5,_h=_g5: _f(_h(c) if _h else c))

def mathfix(c):
    def fx(m):
        s=m.group(0)
        s=s.replace('&nbsp;',' ')
        s=re.sub(r'(?<!mathrm\{)(?<![\\A-Za-wyz])(στεμ|τεμ|ημ|συν|εφ|σφ)(\^\{?-?[0-9]+\}?)?\s*',lambda m:'\\mathrm{'+m.group(1)+'}'+(m.group(2) or '')+'\\,',s)
        s=s.replace('χ','x').replace('ψ','y').replace('+οο','+\\infty')
        s=s.replace('—','-').replace('–','-');s=re.sub(r'(?<!\\)ln\s*','\\\\ln ',s);s=re.sub(r'(?<!\\)cos\s*','\\\\cos ',s);s=re.sub(r'(?<!\\)sin\s*','\\\\sin ',s);s=re.sub(r'(?<!\\)log_',r'\\log_',s);s=re.sub(r'(?<!\\)log(?!_)\s*','\\\\ln ',s)
        s=re.sub(r'(?<!\\mathbb )(?:(?<=\\in )|(?<=\\in)|(?<=∈)|(?<=∈ )|(?<=: )|(?<=:)|(?<=\\rightarrow )|(?<=\\rightarrow)|(?<=→)|(?<=→ ))R(?=\s*\$|\s*\\rightarrow|\s*,|\s*\)|\s*\.)', r'\\mathbb{R}',s)
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*→)', r'\\mathbb{R}',s)
        if s=='$R$' and re.search(r'(στο|στον|του|το|σε όλο το|on|over|in|σύνολο|υποσύνολο του|από το|πραγματικών αριθμών|τιμές του)(\s|&nbsp;|<span>)*$',m.string[max(0,m.start()-40):m.start()]): s='$\\mathbb{R}$'
        return s
    return re.sub(r'\$[^$<]{1,300}\$',fx,c)
TITLE={0: 'Simon’s Favorite Factoring Trick (SFFT)', 2: 'Ποιο Πολυώνυμο Ικανοποιεί αυτή τη Σχέση Συμμετρίας;', 3: '🟥🔷⬜ Η Σημαία της Ειρήνης: Ποια Σχέση Ισχύει;', 4: '📐 Μια Πρόκληση Γεωμετρίας από το UK Mathematics Trust (2022)', 5: 'Alberta High School Mathematics Competition (AHSMC): Θέματα και λύσεις (2006–2024)', 6: 'Υπάρχει τρίγωνο με πλευρές που ικανοποιούν αυτό το σύστημα εξισώσεων;', 7: 'Αναλογία Τιμών Πινάκων σε Πινακοθήκη – Ένα Έξυπνο Μαθηματικό Παζλ', 8: 'Υπολογισμός της σταθεράς c για συγκεκριμένο εμβαδόν', 9: 'Ανάκλαση Παραβολής γύρω από Ευθεία', 10: 'Αναζητώντας τον Τετραψήφιο Αριθμό με Ισοδύναμες Αθροίσεις Ψηφίων', 11: 'Υπολογισμός Υπολοίπου 2001ου Όρου Ακολουθίας', 12: 'Τα Αποτελέσματα του 7ου Μαθηματικού Διαγωνισμού «ΠΥΘΑΓΟΡΑΣ» 2024-2025 - ΟΛΑ ΤΑ ΟΝΟΜΑΤΑ', 13: '🎣 Ο Λούτσος, τα Ψάρια του και τα Κλάσματα του Βάρους', 14: 'Μια Υγρή Αναμέτρηση: Πέστροφα εναντίον Κυπρίνου', 15: 'Πόσα ντόνατς και πόσες βάφλες πωλούνται από Δευτέρα έως Παρασκευή;', 17: 'Τουλίπες με Χρώματα: Πόσες δεν είναι κόκκινες ή κίτρινες;', 18: 'Πόσες χάντρες χρειάζονται για ένα περιδέραιο;', 19: 'Singapore Math Challenge (SMC) Past Year Papers', 20: 'The University of Texas at Dallas: Qualifying Exam Archive', 21: '🏅 Sixth Term Examination Paper (STEP) - Past Papers 1998 - 2024', 23: 'Δύναμη και Υπόλοιπο: Ένα Πολλαπλάσιο του 15', 24: 'Σύνολο Εικόνων Συνάρτησης Απόστασης σε Κανονικό Εξάγωνο', 25: 'Άθροισμα Άπειρης Σειράς', 26: 'Κλάσματα με άθροισμα 3980', 27: 'Τρεις γωνίες, μία εξίσωση και ένα άθροισμα που πρέπει να βρεθεί', 28: 'Πρόβλημα Καγκουρό 2017 - Υπολογισμός Λεωφορείων', 29: 'Αναζητώντας θετικούς ακεραίους κάτω από 100.000', 30: '🏅 Berkeley Math Circle (BMC) Archives 1998 - 2025', 31: 'Ιππότες σε σύγκρουση', 32: 'Problem of the Week: What is the perimeter?', 33: 'Άδεια και Γεμάτα Τετράγωνα σε Ένα Τραπεζομάντηλο', 34: 'Μια Άσκηση με Μετατροπές και Άγνωστες Μεταβλητές', 35: 'American Mathematics Competition - AMC 8 Math Club 2008 -2009 (pdf)', 36: "🏅 University of North Alabama: Previous Years' Written Exams 2014 - 2025", 37: 'Το Μυστικό των Βαθμών: Ένα Παιχνίδι Μέσων Όρων', 38: '19ος Μαθητικός Διαγωνισμός «Παιχνίδι και Μαθηματικά» 2025 - ΘΕΜΑΤΑ ΚΑΙ ΛΥΣΕΙΣ', 39: 'Bhaskaracharya Mathematics Talent Search Competition - Study Material', 40: 'Δύο ωραίες ασκήσεις για διαγωνισμούς', 41: 'Ο Διαγωνισμός Κανγκουρό: Ένας Μαθηματικός Διαγωνισμός που Κέρδισε τον Κόσμο', 42: 'Ψηφιακοί υπολογισμοί', 43: '📚 Cambridge International AS & A Level Compendium: 2023–2024', 44: 'Από το AMC στην IMO: Η Αμερικανική Μαθηματική Οδύσσεια', 45: 'The Math Kangaroo Competition: A Fun Challenge for Math Enthusiasts', 46: 'Υπολογισμός Αθροίσματος', 47: '19ος Μαθητικός Διαγωνισμός «Παιχνίδι και Μαθηματικά» - Αναλυτικές οδηγίες', 48: 'Universidad Carlos III de Madrid: Exámenes de Matemáticas II (2018 -2024)', 49: 'Mathematics IGCSE Edexcel – Πλήρης Συλλογή Θεμάτων & Απαντήσεων'}
D={0: 'Το τέχνασμα SFFT: προσθέτουμε σταθερό όρο ώστε η xy+jx+ky=a να γίνει γινόμενο, με λυμένο παράδειγμα την xy+9x+9y=86.', 1: 'Αναδρομική ακολουθία τέταρτης τάξης με x₁=211, x₂=375, x₃=420, x₄=523: ζητείται το άθροισμα x₅₃₁+x₇₅₃+x₉₇₅.', 2: 'Βρείτε όλα τα πολυώνυμα P(x) για τα οποία P(x)P(1/x)=P(x)+P(1/x) για κάθε μη μηδενικό πραγματικό x.', 3: 'Πρόβλημα AMC 2002 για μια σημαία με μπλε τρίγωνα, λευκά τετράγωνα και κόκκινο τετράγωνο: ποια σχέση ισχύει ανάμεσα στα εμβαδά;', 4: 'Πρόβλημα από το UK Senior Mathematical Challenge 2022: κανονικό εξάγωνο εμβαδού 216 cm² και το εμβαδόν του εσωτερικού ροζ εξαγώνου.', 5: 'Ο διαγωνισμός A.H.S.M.C. της Αλμπέρτα: δομή των δύο γύρων και σύνδεσμοι σε θέματα και λύσεις από το 2006/07 έως το 2023/24.', 6: 'Υπάρχει τρίγωνο με πλευρές a, b, c που ικανοποιούν τα συστήματα με a+b+c=6, a²+b²+c²=13 και a³+b³+c³=28 ή 30;', 7: 'Η τιμή της κορνίζας είναι ανάλογη της τιμής του πίνακα: πώς αλλάζει ο λόγος τιμών 9 προς 1 όταν ανταλλάσσονται οι κορνίζες;', 8: 'Βρείτε την τιμή του c ώστε η περιοχή ανάμεσα στο γράφημα της y=|x−1|+|x+1| και στην ευθεία y=c να έχει εμβαδόν 30.', 9: 'Η παραβολή y=x² ανακλάται ως προς την ευθεία y=x+2: ποια από τις πέντε επιλογές είναι η εξίσωση της ανακλώμενης καμπύλης;', 10: 'Βρείτε τον τετραψήφιο αριθμό του οποίου τα ψηφία ικανοποιούν τρεις σχέσεις ανάμεσα σε αθροίσματα ψηφίων.', 11: 'Η ακολουθία 3, 15, 24, 48, … των πολλαπλασίων του 3 που είναι κατά 1 μικρότερα από τέλειο τετράγωνο: υπόλοιπο του 2001ου όρου με το 1000.', 12: 'Σύνδεσμος με τα ονόματα των μαθητών που διακρίθηκαν στον 7ο Μαθηματικό Διαγωνισμό «ΠΥΘΑΓΟΡΑΣ» 2024-2025 της ΕΜΕ.', 13: 'Ο ψαράς πουλά τα τρία βαρύτερα ψάρια (−35% βάρος) και δίνει τα τρία ελαφρύτερα (−5/13): πόσα ψάρια είχε πιάσει;', 14: 'Πέστροφα και κυπρίνος κολυμπούν αντίθετα και συναντώνται στα 8 m και στα 5 m: ποιος τερματίζει πρώτος και πόσο μακριά είναι η πισίνα;', 15: 'Η Ασημίνα αγοράζει βάφλες και ντόνατς με σταθερό εβδομαδιαίο πρόγραμμα: έχοντας αγοράσει 30 βάφλες, πόσα ντόνατς έχει αγοράσει;', 16: 'Τρεις φάρμες με παραγωγές γάλακτος 1:2:4 στέλνουν μέρος του γάλακτος για βούτυρο, συνολικά 90%: τι μέρος έστειλαν οι Νηρηίδες;', 17: 'Δύο παιδιά φυτεύουν 70 τουλίπες, με κόκκινες τα 5/9 της μιας και κίτρινες τα 2/17 του άλλου: πόσες δεν είναι ούτε κόκκινες ούτε κίτρινες;', 18: 'Χάντρες A, B, C σε ομάδες που μεγαλώνουν κατά μία: πόσες χάντρες χρειάζονται για περιδέραιο μήκους τουλάχιστον 50 cm;', 19: 'Σύνδεσμος στα θέματα προηγούμενων ετών του Singapore Math Challenge (SMC), πρώην SINGA Math (Singapore Math Competition).', 20: 'Αρχείο με τα Qualifying Exams στα Μαθηματικά και τη Στατιστική του University of Texas at Dallas, από το 2007 έως το 2025.', 21: 'Σύνδεσμος σε βάση δεδομένων με τα θέματα STEP (Sixth Term Examination Paper) από το 1998 έως το 2024, με λύσεις.', 22: 'Βαθμοί τριών μαθητών με δεδομένα ΕΚΠ, πρώτους αριθμούς και διαφορές: σε ποιο διάστημα βρίσκεται το άθροισμά τους;', 23: 'Ο ακέραιος A αφήνει υπόλοιπο 2 στη διαίρεση με το 15: ποιος είναι ο μικρότερος αριθμός που πρέπει να προστεθεί στο A³⁷⁵+5;', 24: 'Πόσες διαφορετικές τιμές παίρνει η απόσταση ανάμεσα σε δύο κορυφές ενός κανονικού εξαγώνου; Ερώτηση πολλαπλής επιλογής.', 25: 'Πρόβλημα: να βρεθεί το άθροισμα της άπειρης σειράς 2/(4−1) + 4/(16−1) + 16/(256−1) + … με εκθέτες δυνάμεις του 2.', 26: 'Πόσα από τα κλάσματα 1/3979, 2/3978, …, 3979/1 είναι γνήσια και μη αναγώγιμα; Ερώτηση πολλαπλής επιλογής με πέντε απαντήσεις.', 27: 'Οι ρίζες μιας κυβικής εξίσωσης με συντελεστή tan(π/12) είναι εφαπτομένες τριών γωνιών· ζητείται η τιμή του 12(α+β+θ)/π.', 28: 'Πρόβλημα Καγκουρό: λεωφορεία φεύγουν κάθε 3 λεπτά και κάνουν 60 λεπτά, ένα αυτοκίνητο κάνει 35· πόσα λεωφορεία προσπερνά;', 29: 'Πόσα ζεύγη θετικών ακεραίων a, b ≤ 100000 ικανοποιούν την εξίσωση (a³−b)/(a³+b) = (b²−a²)/(b²+a²);', 30: 'Σύνδεσμοι στο αρχείο του Berkeley Math Circle: φυλλάδια συναντήσεων από το 1998 και μηνιαίοι διαγωνισμοί ανά σχολικό έτος.', 31: 'Σε σκακιέρα 8×8 τοποθετούνται ίπποι ώστε σε κάθε εξάδα δύο να αλληλοεπιτίθενται· ποιος είναι ο μέγιστος αριθμός ίππων;', 32: 'Πρόβλημα από το Senior Mathematical Challenge 1997: τετράγωνο χωρισμένο σε εννέα ορθογώνια, ζητείται η περίμετρος του κάτω αριστερά.', 33: 'Τραπεζομάντηλο με τετράγωνα μοτίβα κρέμεται τριγωνικά· τα πλαϊνά 21 είναι χρωματιστά, πόσα είναι τα άδεια τετράγωνα;', 34: 'Άσκηση με αλυσίδες μετατροπών (x, y) → x^y → y^x → 2x+3y· από τα δεδομένα ζητείται το άθροισμα a+b+c.', 35: 'Ενσωματωμένο PDF με το υλικό «AMC 8 Math Club 2008–2009» του American Mathematics Competition, με κουμπί για άνοιγμα σε νέα καρτέλα.', 36: 'Γραπτά θέματα του διαγωνισμού του University of North Alabama σε Geometry, Algebra II και Comprehensive από το 2014 έως το 2025, με απαντήσεις.', 37: 'Μια μαθήτρια έχει γράψει τρία διαγωνίσματα· από τρεις πιθανούς μέσους όρους μετά το τέταρτο ζητούνται οι τρεις πρώτοι βαθμοί.', 38: 'Θέματα και λύσεις του 19ου διαγωνισμού «Παιχνίδι και Μαθηματικά» της ΕΜΕ (4 Απριλίου 2025) για την Ε΄ και τη ΣΤ΄ Δημοτικού.', 39: 'Θέματα, λύσεις και ασκήσεις αναφοράς του διαγωνισμού Bhaskaracharya Mathematics Talent Search (BMTSC) από το 2015 έως το 2024-25.', 40: 'Δύο ασκήσεις για διαγωνισμούς: σύστημα με abc=8 για πραγματικές τριάδες και ταυτότητα με κλάσματα όταν a+b+c=0.', 41: 'Η ιστορία του διαγωνισμού Καγκουρό από την Αυστραλία και τη Γαλλία ως τον διεθνή θεσμό Kangourou Sans Frontières και τη συμμετοχή της Ελλάδας.', 42: 'Γρίφος σε εικόνα: να βρεθούν τα ψηφία ώστε ο εξαψήφιος abcdef προς τον αντεστραμμένο fedcba να ισούται με 9m/(9m+1).', 43: 'Συλλογές θεμάτων Cambridge International AS & A Level Mathematics από το toomates, για μελέτη και εξάσκηση.', 44: 'Η διαδρομή των μαθηματικών διαγωνισμών των ΗΠΑ: AMC 8/10/12, AIME, USAMO και MOP έως την ομάδα της Διεθνούς Μαθηματικής Ολυμπιάδας.', 45: 'Σύνδεσμος στο άρθρο «The Math Kangaroo Competition», που εξηγεί τον διαγωνισμό με δείγματα θεμάτων και στατιστικά στοιχεία.', 46: 'Πρόβλημα HMMT 2025: f(0)=0 και f(m)=f(⌊m/2⌋)+⌈m/2⌉²· ζητείται το άθροισμα των f(k)/(k(k+1)) για k=1 έως 31.', 47: 'Οδηγίες, προκήρυξη, αιγίδα ΥΠΑΙΘΑ και δήλωση γονικής συναίνεσης για τον 19ο διαγωνισμό «Παιχνίδι και Μαθηματικά» της 4ης Απριλίου 2025.', 48: 'Σύνδεσμος στη σελίδα του Universidad Carlos III de Madrid με εξετάσεις Matemáticas II (EvAU) από το 2018 και μετά.', 49: 'Τι είναι το Pearson Edexcel IGCSE, με τρεις συλλογές θεμάτων και λύσεων: IGCSE Mathematics A, Mathematics B και Further Pure Mathematics.'}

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
    if '<table' in c:
        c,_nt=re.subn(r'(<table\b.*?</table>)',r'<div style="overflow-x:auto;word-break:normal;overflow-wrap:normal;">\1</div>',c,flags=re.S)
    _m1=re.search(r'<img\b[^>]*>',c)
    if _m1 and 'fetchpriority' not in _m1.group(0):
        _t=re.sub(r'\s+loading="[^"]*"','',_m1.group(0));_t=_t[:4]+' loading="eager" fetchpriority="high"'+_t[4:]
        c=c[:_m1.start()]+_t+c[_m1.end():]
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
