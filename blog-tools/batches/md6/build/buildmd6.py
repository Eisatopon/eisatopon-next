"""md6: Μαθηματικοί διαγωνισμοί 3/2024–7/2024."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={13: 'Διπλότυπο της md6#1 (ίδια εικόνα Tournament of the Towns 2005)', 11: 'Μόνο banner εγγραφής του IMC 2024· η md5#38 έχει τα θέματα και τις λύσεις του 2024', 22: 'Νεκρό περιεχόμενο: το μοναδικό αρχείο Drive (Kangaroo 2021) δίνει 401/σελίδα σύνδεσης', 48: 'Διπλότυπο της md3#5 (Alberta AHSMC, ίδιο περιεχόμενο)', 49: 'Διπλότυπο της md3#36 (University of North Alabama, ίδιο περιεχόμενο)', 36: 'Διπλότυπο της sy5 «Bundeswettbewerb Mathematik 1972, Problem 2»', 37: 'Διπλότυπο της a58 «Άλγεβρα: ARML 1997»'}
DRAFT={29: 'Βιβλίο για τις εξετάσεις αγγλικών IELTS (όχι μαθηματικά) με πλήρες αντίγραφο βιβλίου με πνευματικά δικαιώματα στο Drive — απόφαση ιδιοκτήτη'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md6_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md6_img.json')).items()}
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
TITLE={0: '🏅 Διαγωνισμοί: Τέσσερα παιδιά μοιράζονται 47 καραμέλες', 1: 'Tournament of the Towns, 2005 (Junior Level)', 2: 'Πρόβλημα της εβδομάδας: Πολύγωνο με αμβλείες ακέραιες γωνίες – πόσες πλευρές το πολύ;', 3: '🏅 Simon Marais Undergraduate Mathematics Competition - PROBLEMS and SOLUTIONS 2017 - 2023', 4: 'Πρόβλημα της εβδομάδας: Φυτά αξίας 120 λιρών – πόσα τριφίδια αγοράστηκαν;', 5: 'Vojtěch Jarník International Mathematical Competition: Problems from previous years (1991 - 2022)', 6: 'Concurso Canguro Matemático (Perú) | Exámenes anteriores', 7: 'Πρόβλημα της εβδομάδας: Μαγικό τετράγωνο με τους αριθμούς 7 έως 15', 8: 'Concurso Canguru de Matemática | Provas Anteriores', 9: 'Virginia Tech Regional Mathematics Contest - Past Exams (1979 - 2022)', 10: '🏅 Διαγωνισμοί: Ομάδες βαρών', 12: 'The William Lowell Putnam Mathematics Competition - Archive', 14: 'Πρόβλημα της εβδομάδας: Μέση ταχύτητα σε διαδρομή μετ’ επιστροφής', 15: 'AMC 12B 2009: Τετράγωνα πλευράς τουλάχιστον 6 με κορυφές στο σύνολο G', 16: 'Πρόβλημα της εβδομάδας: Ψηφιακό ρολόι με έξι διαφορετικά ψηφία', 17: 'ΙΣΤΟΣΕΛΙΔΑ: Canadian Open Mathematics Challenge (COMC)', 18: 'Πράξη a ⋆ b = ab − 2: υπόλοιπο διαίρεσης με το 100 (HMMT 2024)', 19: 'Stanford Math Tournament - PAST TESTS', 20: '🏅 Διαγωνισμοί: 2023 φοίνικες σε τρία χρώματα (SMT 2023)', 21: '🏅 Διαγωνισμοί: Διάταξη των 4^900, 9^600, 13^500, 17^450', 23: 'Τι ποσοστό του τετραγώνου είναι κόκκινο;', 24: '32nd International Kangaroo Mathematics Contest 2022 (All Grades - Problems with Answer Key)', 25: 'The HKUST UG Math Competition, for talented students with a mathematical mind', 26: 'Αποτελέσματα 18ου διαγωνισμού «Παιχνίδι και Μαθηματικά» (5-4-2024) - Όλα τα ονόματα', 27: '33rd International Kangaroo Mathematics Contest 2023 (All Grades - Problems with Answer Key)', 28: 'ΒΙΒΛΙΟ: A Primer For Mathematics Competitions (pdf)', 30: 'Κατάστημα παιχνιδιών', 31: '🏅 Hypatia 2010: Εμβαδόν τριγώνου σε τετράγωνο με ισόπλευρο τρίγωνο', 32: 'Caltech Harvey Mudd Math Competition (CHMMC), Fall 2019: Σειρά συνημιτόνων', 33: 'Caltech Harvey Mudd Math Competition (CHMMC) - Αρχείο προβλημάτων (2010 - 2022)', 34: 'Τετραψήφιοι αριθμοί', 35: 'Μαθηματικός διαγωνισμός «Μαθηματικά για μικρούς σκακιστές» (2016 - 2019) - ΘΕΜΑΤΑ ΚΑΙ ΛΥΣΕΙΣ', 38: '🏅 SMT 2020: Λογαριθμική και εκθετική εξίσωση με το 2020, να βρεθεί το άθροισμα', 39: 'Pink Kangaroo Competitions - Questions and Solutions (2015 - 2023)', 40: '🏅 Διαγωνισμοί: Ποιος είναι μεγαλύτερος, ο 999! ή ο 500^999;', 41: '🏅 Καναδική Ολυμπιάδα 1986: Πόσα αγωνίσματα είχε το Mathlon;', 42: '18ος Μαθητικός Διαγωνισμός «Παιχνίδι και Μαθηματικά» Ε.Μ.Ε. 2024 - Τα θέματα και οι λύσεις τους', 43: 'Discussion on two small problems in Additional Math (Mock Exam, 2009)', 44: 'Άθροισμα ακέραιων μερών με τη συνάρτηση 2033·25^x/(25^x+5)', 45: 'Πρόβλημα της εβδομάδας: Πόσες δηλώσεις είναι αληθείς; (JMC 2005)', 46: '🏅 Διαγωνισμοί: Η μεγαλύτερη μπάλα παγωτού σε χωνάκι', 47: '🧮 Άλγεβρα: Ο 1209ος όρος ακολουθίας υπολοίπων διαίρεσης με το 4'}
D={0: 'Τέσσερα παιδιά μοιράζονται 47 καραμέλες με τρεις σχέσεις «7 λιγότερες». Πόσες καραμέλες πήρε το καθένα;', 1: 'Πρόβλημα 5 του Tournament of the Towns 2005 (Junior A): συσκευάζονται πάντα τουβλάκια με μειωμένη διάσταση σε μικρότερο κουτί;', 2: 'Πρόβλημα της εβδομάδας από το Intermediate Mathematical Challenge 2003: μέγιστος αριθμός πλευρών πολυγώνου με αμβλείες ακέραιες γωνίες.', 3: 'Θέματα και λύσεις του φοιτητικού διαγωνισμού Simon Marais από το 2017 έως το 2023, σε αρχεία PDF από τον επίσημο ιστότοπο.', 4: 'Πρόβλημα της εβδομάδας από το IMC 2000: 20 φυτά τριών ειδών κοστίζουν συνολικά £120. Πόσα τριφίδια αγοράστηκαν;', 5: 'Σύνδεσμος προς τα θέματα προηγούμενων ετών του Διεθνούς Μαθηματικού Διαγωνισμού Vojtěch Jarník (1991–2022) για φοιτητές.', 6: 'Σύνδεσμος για λήψη των θεμάτων προηγούμενων διοργανώσεων του διαγωνισμού Canguro Matemático (κείμενο στα ισπανικά).', 7: 'Πρόβλημα της εβδομάδας από το Junior Mathematical Challenge 2006: μαγικό τετράγωνο με τους αριθμούς 7 έως 15 και άγνωστο n.', 8: 'Σύνδεσμος προς τα θέματα προηγούμενων ετών του βραζιλιάνικου διαγωνισμού Canguru de Matemática (Provas Anteriores).', 9: 'Σύνδεσμος προς τα παλιά θέματα και τις λύσεις του Virginia Tech Regional Mathematics Contest, που έγινε από το 1979 έως το 2022.', 10: 'Δώδεκα βάρη από 1 έως 12 κιλά χωρίζονται σε τρεις τετράδες με αθροίσματα 41 και 26. Ποιο βάρος είναι μαζί με τα 9 κιλά;', 11: 'Ανακοίνωση με σύνδεσμο για τον 31ο Διεθνή Μαθηματικό Διαγωνισμό Φοιτητών IMC 2024 στο Μπλαγκόεβγκραντ της Βουλγαρίας.', 12: 'Πίνακας με θέματα, λύσεις, νικητές και βαθμολογίες του διαγωνισμού Putnam από το 1985 έως το 2023 σε TeX, PDF και HTML.', 13: 'Πρόβλημα 5 του Tournament of the Towns 2005 (Junior A-Level) για τη συσκευασία τουβλάκιων σε κουτί μικρότερου όγκου.', 14: 'Πρόβλημα της εβδομάδας από το Senior Mathematical Challenge 2000: μέση ταχύτητα για διαδρομή με 30 και επιστροφή με 40 mph.', 15: 'Πρόβλημα από το AMC 12 του 2009: πόσα τετράγωνα έχουν και τις τέσσερις κορυφές τους σε ένα σύνολο ακέραιων σημείων G;', 16: 'Πρόβλημα της εβδομάδας από το IMC 2002: πόσες φορές από τις 10:00:00 ως τις 11:00:00 δείχνει το ρολόι έξι διαφορετικά ψηφία;', 17: 'Σύνδεσμος προς την ιστοσελίδα του Canadian Open Mathematics Challenge (COMC) της Καναδικής Μαθηματικής Εταιρείας.', 18: 'Πρόβλημα από το HMMT 2024: με την πράξη a ⋆ b = ab − 2 ζητείται το υπόλοιπο ενός μεγάλου επαναλαμβανόμενου γινομένου με το 100.', 19: 'Σύνδεσμος προς τα θέματα και τις λύσεις προηγούμενων ετών του Stanford Math Tournament, με τα τεστ του 2023 ως παράδειγμα.', 20: 'Κατά μήκος μιας λεωφόρου υπάρχουν 2023 φοίνικες σε τρία χρώματα με R³ + 2B + G = 12345. Ζητείται ο αριθμός R των κόκκινων.', 21: 'Να διαταχθούν από τον μικρότερο στον μεγαλύτερο οι αριθμοί 4^900, 9^600, 13^500 και 17^450.', 22: 'Αρχείο με τα θέματα όλων των τάξεων και τις απαντήσεις του 31ου Διεθνούς Μαθηματικού Διαγωνισμού Καγκουρό 2021.', 23: 'Ένα τετράγωνο χωρίζεται σε μικρότερα τετράγωνα, κόκκινα και λευκά. Τι ποσοστό της επιφάνειάς του είναι χρωματισμένο;', 24: 'Αρχείο με τα θέματα όλων των τάξεων και τις απαντήσεις του 32ου Διεθνούς Μαθηματικού Διαγωνισμού Καγκουρό 2022.', 25: 'Ο προπτυχιακός μαθηματικός διαγωνισμός του HKUST, με Junior και Senior γραπτά τεστ, και σύνδεσμος για τα θέματα προηγούμενων ετών.', 26: 'Σύνδεσμος προς τα αποτελέσματα και τα ονόματα των επιτυχόντων του 18ου διαγωνισμού «Παιχνίδι και Μαθηματικά» της ΕΜΕ (5-4-2024).', 27: 'Τα θέματα όλων των τάξεων του 33ου Διεθνούς Μαθηματικού Διαγωνισμού Kangaroo 2023 μαζί με τις απαντήσεις τους, σε ένα αρχείο pdf.', 28: 'Το βιβλίο «A Primer For Mathematics Competitions» σε μορφή pdf, μια εισαγωγή στις τεχνικές επίλυσης προβλημάτων μαθηματικών διαγωνισμών.', 29: 'Το βιβλίο Cambridge Practice Tests for IELTS 1 σε μορφή pdf, με τεστ εξάσκησης για τις εξετάσεις αγγλικής γλώσσας IELTS.', 30: 'Σε ένα κατάστημα το ένα τέταρτο των παιχνιδιών είναι βάρκες και τα υπόλοιπα αυτοκίνητα· από τα ποσοστά των κόκκινων βρείτε πόσα είναι όλα.', 31: 'Τετράγωνο πλευράς 4 και ισόπλευρο τρίγωνο ABE: οι AC και BE τέμνονται στο P. Να βρεθεί το εμβαδόν του τριγώνου APE (Hypatia 2010).', 32: 'Πρόβλημα του CHMMC Fall 2019: αν η σειρά των cos(nθ)/3^n ισούται με 1, να υπολογιστεί το cos θ.', 33: 'Σύνδεσμοι προς τα θέματα του διαγωνισμού Caltech Harvey Mudd Math Competition (CHMMC) από το 2010 έως το 2022.', 34: 'Βρείτε όλους τους τετραψήφιους αριθμούς abcd για τους οποίους ο αριθμός ισούται με 20 φορές το ab συν 16 φορές το cd.', 35: 'Θέματα και λύσεις του διαγωνισμού «Μαθηματικά για μικρούς σκακιστές» 2016–2019 για όλες τις τάξεις του Δημοτικού.', 36: 'n ίσα σουβέρ σε κλειστή αλυσίδα και ένα ακόμη κυλά γύρω τους· πόσες περιστροφές κάνει μέχρι να επιστρέψει (Bundeswettbewerb 1972).', 37: 'Πρόβλημα ARML 1997: γράψτε την κυβική ρίζα του ∛2 − 1 ως άθροισμα τριών κυβικών ριζών ρητών αριθμών a, b, c.', 38: 'Πρόβλημα SMT 2020: ο a λύνει τη log₂₀₂₀ a = 202020 − a και ο b την 2020^b = 202020 − b· να βρεθεί το a + b.', 39: 'Σύνδεσμοι προς τα θέματα και τις λύσεις του διαγωνισμού Pink Kangaroo της UKMT για τα έτη 2015 έως 2023.', 40: 'Ένα κλασικό πρόβλημα σύγκρισης μεγάλων αριθμών: ποιος είναι μεγαλύτερος, το παραγοντικό 999! ή η δύναμη 500^999;', 41: 'Οι A, B, Γ αγωνίζονται σε Mathlon με 22, 9 και 9 πόντους· πόσα ήταν τα αγωνίσματα και ποιος ήρθε δεύτερος στο ύψος;', 42: 'Θέματα και ενδεικτικές λύσεις για την Ε΄ και ΣΤ΄ Δημοτικού του 18ου διαγωνισμού «Παιχνίδι και Μαθηματικά» της ΕΜΕ (2024).', 43: 'Αρχείο pdf με συζήτηση δύο μικρών προβλημάτων από διαγώνισμα προσομοίωσης Additional Mathematics του 2009.', 44: 'Για f(x)=2033·25^x/(25^x+5), να υπολογιστεί το άθροισμα των ακέραιων μερών [[f(k/2021)]/19] για k από 1 έως 2020.', 45: 'Πρόβλημα της εβδομάδας από το Junior Mathematical Challenge 2005: πόσες από τέσσερις δηλώσεις για τον εαυτό τους είναι αληθείς;', 46: 'Χωνάκι παγωτού ακτίνας 5 και ύψους 10: βρείτε την ακτίνα της μεγαλύτερης σφαιρικής μπάλας με τουλάχιστον τη μισή μέσα στον κώνο.', 47: 'Η ακολουθία 3, 3, 2, 1, … έχει κάθε όρο ίσο με το υπόλοιπο του αθροίσματος των δύο προηγούμενων διά 4· βρείτε τον 1209ο όρο.', 48: 'Θέματα και λύσεις των δύο φάσεων του μαθηματικού διαγωνισμού λυκείου του University of Alberta, από το 2006/07 έως το 2022/23.', 49: 'Γραπτά θέματα Geometry, Algebra II και Comprehensive του μαθηματικού διαγωνισμού του University of North Alabama, 2014–2024.'}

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
