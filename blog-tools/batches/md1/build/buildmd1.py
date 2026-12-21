"""md1: Μαθηματικοί διαγωνισμοί 9/2025–12/2026."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={2: 'Διπλότυπο της md1#5 (ίδιο κείμενο· η md1#5 έχει alt και εικόνα 1080×1080 αντί 708×708)'}
DRAFT={45: 'Ο τύπος του λόφου μέσα στην εικόνα είναι λάθος (x και z ανάποδα· σωστό z=(a²−x²)/(2a), |x|≤a κατά το STEP III 1988 Q4) — χρειάζεται νέα εικόνα'}
DELS=dict(SKIP)
EXTDEL={'1038097660813594294': 'mo4#42 Χειρότερο διπλότυπο της md1#30 (η md1#30 έχει όλα τα 92 PDF της mo4#42 και 32 ακόμη για 2024–2025)', '5679988469071244799': 'b306#10 Διπλότυπο της md1#18 (ίδιο κείμενο· η md1#18 είναι παλαιότερη και έχει τον σωστό όρο «πρωταρχική»· οι ετικέτες Γρίφοι, Συνδυαστική μεταφέρονται στην md1#18)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md1_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md1_img.json')).items()}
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
TITLE={0: '📐 Το γοτθικό παράθυρο – Υπολογίστε την ακτίνα του κύκλου', 1: '📖 Πρόβλημα της Εβδομάδας — Τι ποσοστό της σελίδας καταλαμβάνουν τα περιθώρια;', 3: '📝 Η Υπατία 2026 – Θέματα Μαθηματικού Διαγωνισμού Α΄ Γυμνασίου', 4: '📝 Μικρός Θαλής 2026 – Τα Θέματα του Μαθηματικού Διαγωνισμού για την Α΄ Γυμνασίου', 5: '🚌 Πρόβλημα της Εβδομάδας — Τι ποσοστό των μαθητών πηγαίνει με λεωφορείο;', 6: '🧮 Το αντιπαράδειγμα που κατέρριψε μια εικασία του Euler — και έγινε πρόβλημα AIME 23 χρόνια αργότερα', 7: '🧠 Το Grok 3 «έλυσε» το δυσκολότερο πρόβλημα του Putnam 2024 σε 8 λεπτά; Μοτίβο και απόδειξη', 8: '📚 Contests in Higher Mathematics: Hungary 1949–1961 — In Memoriam Miklós Schweitzer', 9: 'Problem of the Week: Κολύμπι, Ποδήλατο και ένα Έξυπνο Πρόβλημα Κλασμάτων', 10: 'Μια Εντυπωσιακή Ταυτότητα σε Κάθε Σύστημα Αρίθμησης με Βάση n ≥ 9', 11: '📐 Alberta High School Math Competition - Past Problems and Solutions (2006-2026)', 12: '🏆 HMMT — Ο Διαγωνισμός Μαθηματικών Harvard-MIT', 13: '🔺 Ψηλά και Χαμηλά Τρίγωνα: Μια Ταξινόμηση με Ακέραιες Πλευρές!', 14: 'Τα Τρία Αδέλφια και οι Ηλικίες τους – Ένα Πρόβλημα Αριθμητικής Λογικής', 15: 'UKMT Senior Kangaroo Past Papers 2015-2025 με Λύσεις PDF', 16: '🌐 Random Math Wiki: Ένας Θησαυρός με Προβλήματα από τους Μαθηματικούς Διαγωνισμούς AMC, AHSME, AIME!', 17: '🏆 Μαθηματικοί Διαγωνισμοί: Ευκαιρία ή Παγίδα; Ένας Πλήρης Οδηγός', 18: '👨\u200d👩\u200d👧\u200d👦 Τέσσερις Οικογένειες, Ίδια Αθροίσματα Ηλικιών -- Ένα Πρόβλημα Θεωρίας Αριθμών', 19: '🔮 Το μαγικό κλάσμα: Έβαλε 2025 όρους στο καπέλο και έβγαλε…', 20: 'Το Μήκος της Κουπαστής -- Ένα Πρόβλημα Γεωμετρίας με Σκάλα', 21: 'Πόσα Μικρά Τρίγωνα Περιέχει ένα Εξάγωνο σε Τριγωνικό Πλέγμα;', 22: 'Θέματα Εξετάσεων Προτύπων Σχολείων 2026: Γυμνάσια & Λύκεια (ΔΕΠΠΣ)', 23: 'Náboj Math: Όλα τα Θέματα & Λύσεις (2005–2026) – Διεθνής Διαγωνισμός Μαθηματικών', 24: 'Θέματα Μαθηματικών για τα Πρότυπα Γυμνάσια και Λύκεια (2014–2025)', 25: 'Επιτυχόντες Διαγωνισμού «ΕΥΚΛΕΙΔΗΣ» 2025–2026 | Ελληνική Μαθηματική Εταιρεία', 26: '🏆 Πρόγραμμα βραβεύσεων – 7ος Διαγωνισμός Μαθηματικών Ικανοτήτων «ΠΥΘΑΓΟΡΑΣ» 2026', 27: '17ος Ημαθιώτικος Μαθηματικός Διαγωνισμός «Κ. Καραθεοδωρή» 2026 – Θέματα και Λύσεις (Α΄ Γυμνασίου)', 28: 'Διαγωνισμός «Θαλής» 2025–2026: Ανακοινώθηκαν οι επιτυχόντες', 29: 'The Kangaroo Strategy Series #1 – Choose Wisely', 30: 'South African Mathematics Olympiad Past Papers (Grades 1–12) – EisatoponAI', 31: 'Grocery Percent Puzzle – Who Paid More for Flour and Sugar?', 32: 'Kangaroo Puzzle Logic — Boys vs Girls Class Riddle Explanation', 33: 'Romanian Master of Mathematics – UK participation and PDF archive', 34: '🏅 International Kangaroo Mathematics Competition - Global Participation 2022 - 2025', 35: 'How AI Helps Students Train for Math Competitions', 36: 'Integer Sets Defined by Quadratic Forms: Closure Under Squares and Products', 37: 'Trig Sequence Puzzle: Cosine–Sine Iteration and the First Term Above 0.99', 38: 'Pebbles and Tides – Steady-State Fraction on the Deep End of the Beach', 39: 'Infinite Series with Powers of 2 – Find Its Repeating Decimal Expansion', 40: '🦘 Η Ιστοσελίδα του Μαθηματικού Διαγωνισμού «Κανγκουρώ» στη Γερμανία (mathe-kaenguru.de)', 41: '86ος Διαγωνισμός «Ο Θαλής» (7/11/2025) – Τα θέματα Γυμνασίου και Λυκείου', 42: '86ος «Θαλής»: Την Παρασκευή 7 Νοεμβρίου 2025 η πρώτη φάση του Πανελλήνιου Διαγωνισμού της ΕΜΕ', 43: 'Μια απλή αλλά έξυπνη άσκηση για να δοκιμάσετε την αλγεβρική σας σκέψη', 44: 'Αλγεβρικό σύστημα: ab+cd = ac+bd = ad+bc = 25, a+b+c+d = 15', 46: '🏅 Βράβευση μαθητών στους διαγωνισμούς «Ο Μικρός Θαλής», «Θαλής» και «Ευκλείδης» 2024–2025', 47: 'Καγκουρό Ελβετίας (Kangourou Suisse): τι είναι και πού θα βρείτε τα παλιά θέματα', 48: 'Kaenguru Schweiz: Εξερεύνησε το Αρχείο των Διαγωνισμών', 49: 'Ακολουθία με άθροισμα ψηφίων + 1'}
D={0: 'Γοτθικό παράθυρο με τόξα κέντρων A και B: υπολογίστε την ακτίνα του κύκλου που εφάπτεται σε τέσσερα τόξα, όταν AB = 160 cm.', 1: 'Πρόβλημα της εβδομάδας: σελίδα 30 × 40 cm με περιθώριο 2 cm σε κάθε πλευρά. Τι ποσοστό της σελίδας καταλαμβάνει το περιθώριο;', 2: 'Πρόβλημα της εβδομάδας: 48% κορίτσια, 52% αγόρια· το 25% των κοριτσιών και το 50% των αγοριών πάνε με λεωφορείο. Τι ποσοστό όλων;', 3: 'Τα θέματα της 18ης «Υπατίας» 2026 για την Α΄ Γυμνασίου (ΕΜΕ Ημαθίας, 6 Νοεμβρίου 2026), με PDF και ενδεικτικές λύσεις.', 4: 'Τα θέματα του «Μικρού Θαλή» 2026 για την Α΄ Γυμνασίου (ΕΜΕ Κεντρικής Μακεδονίας, 6 Νοεμβρίου 2026), με PDF και ενδεικτικές λύσεις.', 5: 'Πρόβλημα της εβδομάδας από το Junior Mathematical Challenge 2000: ποιο ποσοστό όλων των μαθητών ενός σχολείου πηγαίνει με λεωφορείο;', 6: 'Το 1966 οι Lander και Parkin κατέρριψαν την εικασία του Euler με το 27⁵+84⁵+110⁵+133⁵=144⁵, που έγινε το Problem 9 του AIME 1989.', 7: 'Το Grok 3 φέρεται να «έλυσε» το Putnam 2024 A6 σε 8 λεπτά· βρήκε όμως μόνο το σωστό μοτίβο, χωρίς γενική απόδειξη.', 8: 'Το βιβλίο Contests in Higher Mathematics: Hungary 1949–1961 με τα προβλήματα του διαγωνισμού Miklós Schweitzer (Akadémiai Kiadó, 1968).', 9: 'Πρόβλημα της εβδομάδας: 1/3 των παιδιών κολυμπούν, 2/3 κάνουν ποδήλατο, 1/7 και τα δύο, λιγότερα από 40. Πόσα δεν κάνουν τίποτα;', 10: 'Αποδείξτε ότι √(123456787654321/1234321) = 10001 ισχύει σε κάθε σύστημα αρίθμησης με βάση n ≥ 9.', 11: 'Ο διαγωνισμός μαθηματικών λυκείου της Αλμπέρτα (από το 1957): δύο μέρη, αρχείο θεμάτων και λύσεων και επίσημοι σύνδεσμοι.', 12: 'Το HMMT, ο φοιτητικός διαγωνισμός Harvard–MIT από το 1998, με τουρνουά Νοεμβρίου και Φεβρουαρίου και αρχείο προβλημάτων.', 13: 'Ψηλά και χαμηλά τρίγωνα με ακέραιες πλευρές: βρείτε όσα έχουν πλευρά 6 cm και όσα με πλευρά 4 cm είναι και τα δύο.', 14: 'Τρία αδέλφια με ηλικίες κάτω από 16 που συνδέονται με τρεις σχέσεις: προσδιορίστε τις ηλικίες τους.', 15: 'Πίνακας με τα θέματα και τις λύσεις του Senior Kangaroo της UKMT από το 2015 έως το 2025, σε PDF.', 16: 'Το Random Math Wiki: δωρεάν υλικό και παλιά θέματα για AMC 8/10/12, AHSME και AIME σε μία οργανωμένη ιστοσελίδα.', 17: 'Μαθηματικοί διαγωνισμοί, ευκαιρία ή παγίδα: πλεονεκτήματα, κίνδυνοι όπως η εξουθένωση, συμβουλές για μαθητές, γονείς και εκπαιδευτικούς.', 18: 'Τέσσερις οικογένειες με ίδιο άθροισμα ηλικιών, τετραγώνων και κύβων: υπάρχουν άπειρες πρωταρχικές ή μη συμμετρικές λύσεις;', 19: 'Γράψτε ως ανάγωγο κλάσμα το άθροισμα 2025 κλασμάτων με γινόμενα διαδοχικών αριθμών από το 2025 και το 5399 προς τα κάτω.', 20: 'Σκάλα με πατήματα 18 cm και ρίχτια 10 cm: πόσο μήκος έχει η ευθεία κουπαστή ανάμεσα στα δύο σημεία του σχήματος;', 21: 'Εξάγωνο σε τριγωνικό πλέγμα με πλευρές a έως f: βρείτε τύπο για το πλήθος των μικρών τριγώνων· το παράδειγμα έχει 35.', 22: 'Τα επίσημα θέματα και οι απαντήσεις των εξετάσεων 2026 για τα Πρότυπα Γυμνάσια και Λύκεια, από τη ΔΕΠΠΣ, σε PDF.', 23: 'Αρχείο του Náboj Math με τις ημερομηνίες 2019–2026 και σύνδεσμο προς όλα τα προβλήματα και τις λύσεις από το 2005.', 24: 'Σύνδεσμος προς τα θέματα Μαθηματικών 2014–2025 για τα Πρότυπα Γυμνάσια και Λύκεια και γιατί βοηθά η μελέτη τους.', 25: 'Η ΕΜΕ ανακοίνωσε τους επιτυχόντες του διαγωνισμού «Ευκλείδης» 2025–2026, του δεύτερου σταδίου για την Εθνική Μαθηματική Ολυμπιάδα.', 26: 'Η ΕΜΕ ανακοινώνει το πρόγραμμα των τελετών βράβευσης του 7ου Διαγωνισμού Μαθηματικών Ικανοτήτων «ΠΥΘΑΓΟΡΑΣ» 2026, ανά εξεταστικό κέντρο.', 27: 'Θέματα και λύσεις της Α΄ Γυμνασίου από τον 17ο Ημαθιώτικο Μαθητικό Διαγωνισμό «Κ. Καραθεοδωρή» 2026, σε αρχεία PDF.', 28: 'Ανακοινώθηκαν τα ονόματα των επιτυχόντων του διαγωνισμού «Θαλής» 2025–2026 της Ελληνικής Μαθηματικής Εταιρείας, με σύνδεσμο στο hms.gr.', 29: 'Πρόκληση διαχείρισης χρόνου τύπου Kangaroo: τέσσερα προβλήματα 2–8 πόντων σε 6 λεπτά, με ερωτήσεις στρατηγικής, σε ελληνικά και αγγλικά.', 30: 'Συλλογή θεμάτων και απαντήσεων των Μαθηματικών Ολυμπιάδων της Νότιας Αφρικής, από Grade 1 έως Grade 12, για τα έτη 2017–2025.', 31: 'Γρίφος με ποσοστά: τρεις αγοραστές αλευριού και ζάχαρης· πόσο περισσότερο πλήρωσε η Κυριακή από τον Αβραάμ; Με πλήρη λύση στα ελληνικά και αγγλικά.', 32: 'Λογικό παζλ Kangaroo: τα αγόρια που έλυσαν ισούνται με τα κορίτσια που δεν έλυσαν· ποιοι είναι περισσότεροι, οι λύτες ή τα κορίτσια;', 33: 'Ο διαγωνισμός Romanian Master of Mathematics, η συμμετοχή του Ηνωμένου Βασιλείου από το 2008 και αρχείο PDF με θέματα και αναφορές.', 34: 'Πίνακας με τις συμμετοχές ανά χώρα στον διεθνή διαγωνισμό Καγκουρό για τα έτη 2022–2025, με πηγή το mathe-kaenguru.de.', 35: 'Πώς η τεχνητή νοημοσύνη βοηθά στην προετοιμασία για μαθηματικούς διαγωνισμούς: εξατομικευμένες ασκήσεις, ανάλυση λαθών και προσομοιώσεις.', 36: 'Δύο προβλήματα απόδειξης για σύνολα ακεραίων της μορφής a²+ab+b² και a²+4ab+b²: κλειστότητα ως προς τα τετράγωνα και τα γινόμενα.', 37: 'Ακολουθία με x₁ = 1, x₂ₖ = cos(xₖ), x₂ₖ₊₁ = sin(xₖ): ποιος είναι ο μικρότερος δείκτης n > 1 με xₙ > 0,99;', 38: 'Βότσαλα που μετακινούνται με την παλίρροια και την άμπωτη: ποιο είναι το σταθερό κλάσμα στο βαθύ τμήμα αμέσως μετά από μια παλίρροια;', 39: 'Το άπειρο άθροισμα 2/101 + 4/10001 + 8/100000001 + … και η γραφή του ως περιοδικού δεκαδικού αριθμού.', 40: 'Παρουσίαση της ιστοσελίδας του διαγωνισμού Känguru der Mathematik στη Γερμανία: επίπεδα, μορφή, παλιά θέματα και βραβεία.', 41: 'Τα θέματα Γυμνασίου και Λυκείου του 86ου Πανελλήνιου Μαθητικού Διαγωνισμού στα Μαθηματικά «Ο Θαλής» της 7ης Νοεμβρίου 2025.', 42: 'Η ΕΜΕ προκηρύσσει τον 86ο διαγωνισμό «Ο Θαλής» για την Παρασκευή 7 Νοεμβρίου 2025, πρώτη φάση της επιλογής για τις διεθνείς Ολυμπιάδες.', 43: 'Αν x = ∛10 + ∛6, να δειχθεί ότι x³ − 3x∛60 = 16 και από αυτό, χωρίς αριθμομηχανή, ότι x < 4.', 44: 'Να βρεθούν όλες οι πραγματικές λύσεις του συστήματος ab+cd = ac+bd = ad+bc = 25 με a+b+c+d = 15.', 45: 'Πρόβλημα βελτιστοποίησης από το STEP: ο βασιλιάς θέλει τον συντομότερο δρόμο πάνω από έναν παραβολικό λόφο ανάμεσα στις δύο κατοικίες του.', 46: 'Τελετή βράβευσης στα Λουτρά Λαγκαδά, 19 Οκτωβρίου 2025, για τους διακριθέντες στους διαγωνισμούς «Μικρός Θαλής», «Θαλής» και «Ευκλείδης».', 47: 'Ο διαγωνισμός Καγκουρό στην Ελβετία: πότε γίνεται, κατηγορίες και διάρκεια, στόχοι και πού θα βρείτε τα θέματα προηγούμενων ετών.', 48: 'Το Kaenguru Schweiz και το αρχείο του με παλιά θέματα (Aufgaben-Archiv) στα γερμανικά, για εξάσκηση και διασκέδαση.', 49: 'Ακολουθία με a₁ = 49 και aₙ = (άθροισμα ψηφίων του aₙ₋₁ + 1)²: ποια είναι η τιμή του a₂₀₁₉; Θέμα Kangourou 2019.'}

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
