"""md16: Μαθηματικοί διαγωνισμοί 7/2015–5/2016."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={2: 'Νεκροί σύνδεσμοι: 13/31 δεν ανοίγουν, κατάλογος ιστοσελίδων Καγκουρό (έγκριση χρήστη «οκ»)', 4: 'Νεκροί σύνδεσμοι: 6/6 αρχεία cms.org.cy ανοίγουν την αρχική', 5: 'Νεκροί σύνδεσμοι: 7/9 (mediafire)', 6: 'Διπλότυπο της mo3#38 (Baltic Way)', 7: 'Διπλότυπο της mo3#31 (Estonian Math Competitions)· 16/33 νεκροί', 8: 'Χειρότερο διπλότυπο της 7803187988001510150 (15/55 αρχεία κλειδωμένα· το 2015 και το Ε΄ 2011 μεταφέρθηκαν εκεί· έγκριση χρήστη «οκ»)', 11: 'Νεκροί σύνδεσμοι: 5/5 (maths.cam.ac.uk)', 12: 'Νεκροί σύνδεσμοι: 6/6 (hms.gr)', 15: 'Νεκροί σύνδεσμοι: 9/9 (Drive)', 24: 'Νεκροί σύνδεσμοι: 12/16 (hms.gr)', 31: 'Νεκροί σύνδεσμοι: 6/8 (pe03.gr)', 41: 'Νεκροί σύνδεσμοι: 8/8 (kangaroo.math.ca)', 44: 'Νεκροί σύνδεσμοι: 11/11 (rice.edu)'}
DRAFT={30: 'Πίνακας με ονοματεπώνυμα 156 μαθητών Δημοτικού χωρίς πηγή', 34: 'Οι εκθέτες διαβάζονται με δύο τρόπους (m=8 και 3 ή m=11 και 40)· δεν βρέθηκε πηγή'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md16_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md16_img.json')).items()}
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
        if s=='$R$' and not re.search(r'(υπολογ|βρ[εείήο]|βρεθ|τιμή του|τιμή της|find|compute)[^$]{0,25}$',m.string[max(0,m.start()-40):m.start()]) and re.search(r'(στο|στον|του|το|σε όλο το|on|over|in|σύνολο|υποσύνολο του|από το|πραγματικών αριθμών|τιμές του)(\s|&nbsp;|<span>)*$',m.string[max(0,m.start()-40):m.start()]): s='$\\mathbb{R}$'
        return s
    return re.sub(r'\$[^$<]{1,300}\$',fx,c)
TITLE={0: 'IMC 2005: Προτεινόμενα προβλήματα (longlist) του διεθνούς φοιτητικού διαγωνισμού', 1: '🏅 Θέματα και λύσεις του διαγωνισμού «Μικρός Ευκλείδης» (Β΄ φάση, 14-5-2016)', 3: '🏅 Το τελευταίο ψηφίο της ακολουθίας 123456789123… με άθροισμα ψηφίων 460', 9: 'Διαγωνισμός ΕΜΕ «Παιχνίδι και Μαθηματικά» 2016 - Τα θέματα και οι λύσεις τους', 10: '10ος Διαγωνισμός «Παιχνίδι και Μαθηματικά» για μαθητές Δημοτικού (4 Μαρτίου 2016)', 13: '🏅 Τρία ίσα κλάσματα: Ποιες είναι οι πιθανές τιμές του k;', 14: '🏅 Ο μέγιστος αριθμός με τετράγωνα αθροίσματα τεσσάρων διαδοχικών ψηφίων', 16: '🏅 Πόσα ακόμα προβλήματα έπρεπε να λύσει η Μαρία για να περάσει την εξέταση;', 17: '🏅 Ο μικρότερος θετικός ακέραιος για τον οποίο ένα κλάσμα ξεπερνά το 4,99', 18: '🏅 Τέσσερα αδέλφια μοιράζονται 137 χρυσά νομίσματα', 19: '76ος Πανελλήνιος Μαθητικός Διαγωνισμός «Ο ΕΥΚΛΕΙΔΗΣ» 2016 - Τα θέματα και οι λύσεις', 20: '🏅 Ποιος αριθμός είναι μεγαλύτερος: 2015^2016 ή 2016^2015;', 21: '🏅 Ωραία τρίγωνα: ακέραιες πλευρές και εμβαδόν ίσο με την περίμετρο', 22: '8ο Μαθηματικό Καλοκαιρινό Σχολείο ΕΜΕ (Λεπτοκαρυά 2014) - Σημειώσεις Β΄ Γυμνασίου', 23: 'Mathschallenge.net: Προβλήματα τεσσάρων αστέρων (4 Star Problems) με λύσεις', 25: '🏅 Διαγωνισμοί: Διαφορά δύο αθροισμάτων με γινόμενα διαδοχικών αριθμών', 26: 'Ε. Μ. Ε Παράρτημα Βοιωτίας - 5ος Μαθηματικός Διαγωνισμός "Ευάγγελος Σταμάτης" Α΄ Γυμνασίου 2015', 27: '🏅 Φεστιβάλ χορού: Ένα Γυμνάσιο θα διοργανώσει φεστιβάλ χορού στα πλαίσια λειτουργίας των ομίλων', 28: "Ε. Μ. Ε. Παράρτημα Ηρακλείου - 4ος Μαθηματικός Διαγωνισμός «Ο ΕΠΙΜΕΝΙΔΗΣ» Α' Γυμνασίου 2015", 29: '76ος Πανελλήνιος Μαθηματικός Διαγωνισμός «ΘΑΛΗΣ» 2015 - Τα ΘΕΜΑΤΑ και οι ΛΥΣΕΙΣ', 32: '🏅 Σύνολο 70€: Ο Νίκος και η Σοφία πήγαν σε ένα εστιατόριο', 33: '2015 Imisli Inequality Contest (P.1)', 35: '🏅 Διαγωνισμοί: Δύο κανονικά πολύγωνα με κοινή πλευρά', 36: 'Πανελλήνιος Διαγωνισμός στα Μαθηματικά "Παιχνίδι και Μαθηματικά" (μικρός ΕΥΚΛΕΙΔΗΣ)', 37: "🏅 Θέματα Θαλή Α' Λυκείου ανά ενότητα 1990 - 2014", 38: 'Δωρεάν μαθήματα από το παράρτημα της Ε.Μ.Ε. Φθιώτιδας για τον διαγωνισμό «Θαλής» 2015', 39: '🏅 Τεμνόμενοι κύκλοι: Σχεδιάζουμε τέσσερις διαφορετικούς κύκλους σε ένα επίπεδο', 40: 'Ημερομηνίες διεξαγωγής των διαγωνισμών της Ελληνικής Μαθηματικής Εταιρείας (2015 - 16)', 42: '🏅 Διαγωνισμοί: Τέσσερις μαθητές αγοράζουν βιβλία Μαθηματικών', 43: 'United Kingdom Mathematics Trust - Junior Kangaroo Mathematical Challenge 2015', 45: '🏅 Διαγωνισμοί: Άθροισμα των ψηφίων ενός αριθμού με 2002 ψηφία', 46: 'Τα μαθηματικά στον διεθνή διαγωνισμό PISA', 47: '🏅 Διαγωνισμοί: Άθροισμα τεσσάρων δυνάμεων του 2 και γινόμενο των εκθετών', 48: '🏅 Διαγωνισμοί: Τετράπλευρο με μέσα πλευρών που σχηματίζουν τετράγωνο', 49: 'Τα θέματα των μαθηματικών για την εισαγωγή στα Πρότυπα Γυμνάσια 2015'}
D={0: 'Το αρχείο με τα προτεινόμενα προβλήματα (longlist) του διεθνούς μαθηματικού διαγωνισμού για φοιτητές IMC 2005.', 1: 'Τα θέματα και οι λύσεις για την Ε΄ και τη ΣΤ΄ τάξη από τη Β΄ φάση του διαγωνισμού «Μικρός Ευκλείδης» της 14ης Μαΐου 2016.', 3: 'Μια ακολουθία επαναλαμβάνει τα ψηφία από το 1 έως το 9 μέχρι το άθροισμά τους να γίνει 460. Ποιο είναι το τελευταίο ψηφίο της;', 9: 'Τα θέματα και οι λύσεις του διαγωνισμού της ΕΜΕ «Παιχνίδι και Μαθηματικά» 2016 για την Ε΄ και τη ΣΤ΄ Δημοτικού.', 10: 'Ο 10ος διαγωνισμός «Παιχνίδι και Μαθηματικά» για την Ε΄ και τη ΣΤ΄ Δημοτικού, με θέματα και λύσεις παρελθόντων ετών.', 13: 'Τρία κλάσματα με τους αριθμούς a, b, c είναι όλα ίσα με k. Να βρεθούν οι πιθανές τιμές του k, από το Senior Kangaroo 2015.', 14: 'Ποιος είναι ο μέγιστος ακέραιος με κάθε ψηφίο το πολύ δύο φορές και κάθε τέσσερα διαδοχικά ψηφία με άθροισμα τέλειο τετράγωνο;', 16: 'Η Μαρία έλυσε το 70% της Αριθμητικής και το 40% της Γεωμετρίας. Πόσα ακόμα προβλήματα χρειαζόταν για να περάσει με 60%;', 17: 'Ένα πρόβλημα από τον διαγωνισμό HMMT 2013: ο μικρότερος θετικός ακέραιος για τον οποίο ένα κλάσμα με δυνάμεις του 5 και του 2 ξεπερνά το 4,99.', 18: 'Τέσσερα αδέλφια μοιράζονται 137 χρυσά νομίσματα και το μερίδιο καθενός είναι πολλαπλάσιο του μεριδίου του επόμενου μικρότερου αδελφού.', 19: 'Τα θέματα και οι λύσεις του 76ου πανελλήνιου μαθητικού διαγωνισμού «Ο Ευκλείδης» της Ελληνικής Μαθηματικής Εταιρείας.', 20: 'Να συγκριθούν δύο τεράστιες δυνάμεις με εναλλαγή βάσης και εκθέτη: το 2015 στη 2016η και το 2016 στη 2015η δύναμη.', 21: 'Ωραίο λέγεται ένα τρίγωνο με ακέραιες πλευρές και εμβαδόν ίσο με την περίμετρό του. Υπάρχουν ορθογώνια ή ισοσκελή ωραία τρίγωνα;', 22: 'Σημειώσεις για μαθητές της Β΄ Γυμνασίου από το 8ο Μαθηματικό Καλοκαιρινό Σχολείο του 2014, για τους μαθηματικούς διαγωνισμούς.', 23: 'Η συλλογή προβλημάτων τεσσάρων αστέρων (4 Star Problems) του Mathschallenge.net σε ένα αρχείο PDF.', 25: 'Πρόβλημα από τον διαγωνισμό AIME 2015: δίνονται δύο αθροίσματα με γινόμενα διαδοχικών αριθμών και ζητείται η διαφορά τους.', 26: 'Τα θέματα του 5ου Μαθηματικού Διαγωνισμού «Ευάγγελος Σταμάτης» 2015 για την Α΄ Γυμνασίου, από το Παράρτημα Βοιωτίας της ΕΜΕ.', 27: 'Πρόβλημα από διαγωνισμό της Κυπριακής Μαθηματικής Εταιρείας 2015: πόσα είναι τα αγόρια και τα κορίτσια ενός Γυμνασίου που οργανώνει φεστιβάλ χορού;', 28: 'Τα θέματα και ενδεικτικές λύσεις του 4ου Μαθηματικού Διαγωνισμού «Ο Επιμενίδης» 2015 για την Α΄ Γυμνασίου, από το Παράρτημα Ηρακλείου της ΕΜΕ.', 29: 'Τα θέματα και οι λύσεις του 76ου Πανελλήνιου Μαθηματικού Διαγωνισμού «Θαλής» 2015 σε αρχείο, με ξεχωριστό αρχείο μόνο για τα θέματα.', 32: 'Ο Νίκος και η Σοφία άφησαν διαφορετικό ποσοστό φιλοδωρήματος και πλήρωσαν συνολικά 70 ευρώ. Πόσο κόστισε η παραγγελία της Σοφίας;', 33: 'Μια ανισότητα με κλάσματα και τετραγωνική ρίζα για τρεις θετικούς πραγματικούς αριθμούς: ζητείται η απόδειξη και η περίπτωση της ισότητας.', 34: 'Δύο ασκήσεις με διαδοχικές δυνάμεις του 2 και του 4, στις οποίες ζητείται να βρεθεί ο άγνωστος αριθμός στον εκθέτη.', 35: 'Ένα κανονικό 15-γωνο και ένα κανονικό n-γωνο έχουν κοινή πλευρά: ζητείται το πλήθος των πλευρών του δεύτερου, από το Καγκουρό Καναδά 2014.', 36: 'Θέματα και ενδεικτικές απαντήσεις του διαγωνισμού «Παιχνίδι και Μαθηματικά» για την Ε΄ και τη ΣΤ΄ Δημοτικού, από το 2007 έως το 2015.', 37: 'Συλλογή με τα θέματα του διαγωνισμού «Θαλής» για την Α΄ Λυκείου από το 1990 έως το 2014, ταξινομημένα ανά ενότητα.', 38: 'Το πρόγραμμα των δωρεάν μαθημάτων του παραρτήματος της ΕΜΕ Φθιώτιδας για την προετοιμασία των μαθητών στον διαγωνισμό «Θαλής» 2015.', 39: 'Πρόβλημα από τον διαγωνισμό AMC 10B του 2002: σε πόσα το πολύ σημεία μπορούν να τέμνονται τέσσερις διαφορετικοί κύκλοι του επιπέδου;', 40: 'Οι ημερομηνίες των διαγωνισμών Θαλής, Ευκλείδης και Αρχιμήδης της Ελληνικής Μαθηματικής Εταιρείας για τη σχολική χρονιά 2015-16.', 42: 'Τέσσερις μαθητές αγοράζουν από τρία βιβλία και ανά δύο έχουν ένα μόνο κοινό: ζητείται ο μέγιστος και ο ελάχιστος αριθμός διαφορετικών βιβλίων.', 43: 'Τα θέματα του διαγωνισμού Junior Kangaroo 2015 του United Kingdom Mathematics Trust σε αρχείο, με σύνδεσμο για τις λύσεις.', 45: 'Μια άσκηση με μεγάλες δυνάμεις του 10: ζητείται να βρεθεί το άθροισμα των ψηφίων ενός πολύ μεγάλου αριθμού.', 46: 'Αρχείο του Γιώργου Ρίζου για τα μαθηματικά στον διεθνή διαγωνισμό PISA, διαθέσιμο για ανάγνωση μέσα από την ανάρτηση.', 47: 'Το άθροισμα τεσσάρων δυνάμεων του 2 με ακέραιους εκθέτες είναι 24,375 και ζητείται το γινόμενο των τεσσάρων εκθετών.', 48: 'Τα μέσα των πλευρών ενός τετραπλεύρου σχηματίζουν τετράγωνο: ζητείται το άθροισμα των συντεταγμένων της τέταρτης κορυφής του.', 49: 'Τα θέματα των Μαθηματικών για την εισαγωγή στα Πρότυπα Γυμνάσια το 2015, με απαντήσεις και επισημάνσεις για τη διόρθωση των γραπτών.'}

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
