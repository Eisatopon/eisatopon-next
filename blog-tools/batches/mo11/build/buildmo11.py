"""mo11: Μαθηματικές Ολυμπιάδες 5/2012–2/2013."""
import json as _jj;_LM=_jj.load(open("/tmp/claude-0/s/436192197584/scratchpad/mo11_lmap.json"))
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={0: 'Νεκρός κύριος σύνδεσμος: το PDF στο Dropbox δίνει 404, δεν βρέθηκε αντίγραφο', 13: 'Νεκροί κύριοι σύνδεσμοι: η ενότητα wiki-math του cut-the-knot αφαιρέθηκε (125 σύνδεσμοι 404)', 14: 'Νεκρός κύριος σύνδεσμος: το PDF του JBMO Shortlist 2010 στο Dropbox δίνει 404', 39: 'Νεκροί κύριοι σύνδεσμοι: και οι 22 σύνδεσμοι studiestoday.com δίνουν 404', 5: 'Διπλότυπο της a55#34 (ίδιο ακριβώς κείμενο «Ανισότητες»)'}
DRAFT={38: 'Ο «επίσημος» πίνακας αποτελεσμάτων JBMO 2012 δεν είναι του 2012 (SCG, λάθος μετάλλια Ελλάδας/Σερβίας έναντι ΕΜΕ και σχολικών πηγών)· δεν βρέθηκε σωστός πίνακας'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo11_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo11_img.json')).items()}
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
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*\$|\s*\\rightarrow|\s*,|\s*\)|\s*\.)', r'\\mathbb{R}',s)
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*→)', r'\\mathbb{R}',s)
        if s=='$R$': s='$\\mathbb{R}$'
        return s
    return re.sub(r'\$[^$<]{1,300}\$',fx,c)
TITLE={1: '🏅 Διαγωνισμοί: Σφαιρίδια', 2: '🧮 Άλγεβρα: Τριγωνομετρική εξίσωση', 3: '🏅 Turkey Junior Mathematical Olympiad (1996 - 2009)', 4: '🏅 Διαγωνισμοί: Υπάρχει;', 6: '🏅 Τρίκαλα: Βράβευση των Ολυμπιονικών μαθητών Παν. Λώλα και Κων. Τσίνα από τον Δήμο και την Ε.Μ.Ε.', 7: '🏅 Αριστεία στην ελληνική εκπαίδευση: Ημερίδα στο Χαροκόπειο Πανεπιστήμιο (8/12/2012)', 8: '🧮 Άλγεβρα: Σταθερά πολυώνυμα', 9: '📐 Γεωμετρική ανισότητα - 11', 10: '🧮 Ανισότητα: Αν - ισότητα', 11: '🏅 Θέματα Διαγωνισμών Επιλογής Ομάδας IMC', 12: '🏅 Διαγωνισμοί: 1378', 15: '🏅 Διαγωνισμοί: Bay Area Mathematical Olympiad', 16: '🧮 Ανισότητες - 134η', 17: '🧮 Τριγωνομετρική ανισότητα', 18: '🧮 Άλγεβρα: Θετικοί ακέραιοι', 19: '🏅 Διεθνείς Μαθηματικές Ολυμπιάδες (1975 - 2012): Αποτελέσματα των Εθνικών μας ομάδων', 20: 'Στο Μαξίμου οι αριστούχοι της 53ης Μαθηματικής Ολυμπιάδας', 21: '🏅 Συνάντηση του πρωθυπουργού με τους Ολυμπιονίκες μας', 22: '🧮 Άλγεβρα: Εύρεση πολυωνύμου - 3', 23: '🏅 Διαγωνισμοί: Κανονικό 72-γωνο', 24: '🏅 Συγχαρητήριο τηλεγράφημα του Προέδρου της Δημοκρατίας', 25: '🔢 Θεωρία Αριθμών: Ακέραια μέρη', 26: '🧮 Ανισότητες - 109η', 27: 'Χρυσός Παγκόσμιος Ολυμπιονίκης ο Παναγιώτης Λώλας και Χάλκινος ο Κωνσταντίνος Τσίνας', 28: '🧮 Άλγεβρα: P(x²-1)', 29: '🏅 Διαγωνισμοί: f(10) ή g(10).', 30: '🏅 Έξι (6) μετάλλια των Ελλήνων μαθητών στη 16η Βαλκανική Μαθηματική Ολυμπιάδα Νέων', 31: '🧮 Ανισότητες - 98η', 32: '🏅 IMO 2012 - Επίσημα αποτελέσματα: Συγχαρητήρια σε όλα τα παιδιά', 33: '🏅 IMO 2012: Partial results (Ανανεωμένο): Έχει προχωρήσει η βαθμολόγηση για την Εθνική μας ομάδα', 34: '🏅 210ος = ? Επί ενός κύκλου τοποθετούμε 268 αριθμούς', 35: '🧮 Άλγεβρα: Πολυώνυμα μιας μεταβλητής', 36: 'Canadian IMO Summer Training Camp 2008', 37: '📚 International Mathematical Olympiads 1986-1999', 40: '🏅 USA Mathematical Talent Search (USAMTS) – Problems and Solutions', 41: '🧮 Άλγεβρα: Δύο συστήματα', 42: '📐 Belarus Mathematical Olympiad 2004 - Pr.7', 43: '🏅 53rd International Mathematical Olympiad 2012', 44: '🧮 Canadian Mathematical Olympiad 1996 - Problem 2', 45: '🏅 Junior Balkan Mathematical Olympiad (1997 - 2011)', 46: '🏅 Διαγωνισμοί: Φυσικοί αριθμοί', 47: '🧮 Άλγεβρα: Μικρότερος συντελεστής', 48: '🏅 25-29 Ιουνίου 2012: 16η Βαλκανιάδα Μαθηματικών, στη Βέροια', 49: '🏅 Τα θέματα της 13ης Κυπριακής Μαθηματικής Ολυμπιάδας 2012'}
D={0: 'Διάλεξη του Σιλουανού Μπραζιτίκου, χάλκινου ολυμπιονίκη της 49ης IMO, στο Βαρβάκειο Λύκειο με θέμα «Υποδειγματικές λύσεις τεσσάρων μαθηματικών προβλημάτων».', 1: 'Πόσα σφαιρίδια ακτίνας 1/2 χωρούν το πολύ σε κουτί διαστάσεων 10×10×1; Ένα κλασικό πρόβλημα διαγωνισμών για πυκνή διάταξη σφαιρών.', 2: 'Τριγωνομετρική εξίσωση με παράμετρο m από το IMO Longlist 1966: ένα κλάσμα με ημίτονα και συνημίτονα που πρέπει να μηδενίζεται.', 3: 'Σύνδεσμοι προς τα θέματα της Τουρκικής Μαθηματικής Ολυμπιάδας Νέων (Turkey JNMO) για τα έτη 1996 έως 2009, από το artofproblemsolving.', 4: 'Υπάρχει ακέραιος N ώστε (√1997 − √1996)^1998 = √N − √(N−1); Πρόβλημα από τον διμερή διαγωνισμό Ουγγαρίας–Ισραήλ του 1997.', 5: 'Ανισότητα με θετικούς a, b, c και ab+bc+ca=1, με κυβικούς όρους και κάτω φράγμα (a+b+c)³/18, από την Εθνική Ολυμπιάδα του Ουζμπεκιστάν.', 6: 'Ο Δήμος Τρικκαίων και το παράρτημα της Ε.Μ.Ε. Τρικάλων βράβευσαν τους ολυμπιονίκες Π. Λώλα και Κ. Τσίνα· ομιλία του Θ. Μπόλη για «παράξενα» Μαθηματικά.', 7: 'Πρόγραμμα της ημερίδας του Χαροκοπείου Πανεπιστημίου (8/12/2012) για την αριστεία, με αφηγήσεις μαθητών και φοιτητών με διακρίσεις σε Ολυμπιάδες.', 8: 'Αν P(Q(x)) + P(R(x)) είναι σταθερό, να αποδειχθεί ότι το P είναι σταθερό ή το Q + R είναι σταθερό. Πρόβλημα από τη Zhautykov Olympiad 2012.', 9: 'Για τις πλευρές x, y, z τριγώνου να αποδειχθεί ότι |x²(y−z) + y²(z−x) + z²(x−y)| < xyz. Πρόβλημα από την Ολυμπιάδα της Ινδίας 2001.', 10: 'Αν x⁵ − x³ + x = a, να αποδειχθεί ότι x⁶ ≥ 2a − 1. Μια ανισότητα πολυωνύμων από την Ολυμπιάδα της Ινδίας του 1994.', 11: 'Σύνδεσμοι προς τα θέματα των διαγωνισμών επιλογής της ελληνικής ομάδας για τον φοιτητικό διαγωνισμό IMC (2010–2012), από το eclass του ΕΚΠΑ.', 12: 'Να βρεθούν όλοι οι φυσικοί m που γράφονται ως 1/a₁ + 2/a₂ + … + 1378/a₁₃₇₈ με φυσικούς a_i. Πρόβλημα της Ιρανικής Ολυμπιάδας 1999.', 13: 'Ευρετήριο προβλημάτων από Μαθηματικές Ολυμπιάδες πολλών χωρών και τον διαγωνισμό Putnam, με συνδέσμους προς λύσεις στο wiki του cut-the-knot.', 14: 'Σύνδεσμος προς τα προτεινόμενα προβλήματα (shortlist) της Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων 2010 σε αρχείο PDF.', 15: 'Θέματα και λύσεις της Bay Area Mathematical Olympiad (BAMO) από το 1999 έως το 2012, με τα BAMO-8/12 και τους βραβευθέντες.', 16: 'Για θετικούς a, b, c με abc = 1 να αποδειχθεί ότι Σ√(9+16a²) ≥ 3 + 4(a+b+c). Ανισότητα από τη Middle European Mathematical Olympiad 2012.', 17: 'Αν x + y + z = 0, να αποδειχθεί ότι |cos x| + |cos y| + |cos z| ≥ 1. Τριγωνομετρική ανισότητα από το Romanian TST 1988.', 18: 'Σε τρίγωνο οι εφαπτόμενες των γωνιών είναι θετικοί ακέραιοι· να βρεθούν οι γωνίες. Πρόβλημα από την 34η Ισπανική Μαθηματική Ολυμπιάδα (1998).', 19: 'Αναλυτικά αποτελέσματα των ελληνικών ομάδων στις Διεθνείς Μαθηματικές Ολυμπιάδες 1975–2012: κατάταξη, βαθμοί ανά πρόβλημα και μετάλλια κάθε μαθητή.', 20: 'Ο πρωθυπουργός Α. Σαμαράς υποδέχτηκε στο Μαξίμου τους ολυμπιονίκες της 53ης IMO· οι δηλώσεις του και του προέδρου της ΕΜΕ Γ. Καλογερόπουλου.', 21: 'Ανακοίνωση: ο πρωθυπουργός Α. Σαμαράς δέχεται στο Μέγαρο Μαξίμου τους Έλληνες μαθητές που διακρίθηκαν στην 53η IMO της Αργεντινής.', 22: 'Να βρεθούν όλα τα πολυώνυμα P με xP(y/x) + yP(x/y) = x + y για όλα τα μη μηδενικά x, y. Από τη Rioplatense Olympiad 2004.', 23: 'Κανονικό 72-γωνο: εξωτερική γωνία, κεντρική γωνία, γωνία του πολυγώνου και πλήθος διαγωνίων. Θέμα της 6ης Ελληνικής Μαθηματικής Ολυμπιάδας (1989).', 24: 'Το συγχαρητήριο τηλεγράφημα του Προέδρου της Δημοκρατίας Κ. Παπούλια προς την ελληνική αποστολή στην 53η Διεθνή Μαθηματική Ολυμπιάδα (Αργεντινή 2012).', 25: 'Πρόβλημα από την 13η Καναδική Μαθηματική Ολυμπιάδα 1981: να αποδειχθεί ότι η εξίσωση με ακέραια μέρη [x]+[2x]+…+[32x]=12345 δεν έχει λύση.', 26: 'Ανισότητα από τη Βραζιλιάνικη Ολυμπιάδα 2001: για θετικούς a, b, c να αποδειχθεί ότι (a+b)(a+c) ≥ 2√(abc(a+b+c)).', 27: 'Ο Τρικαλινός Παναγιώτης Λώλας κέρδισε χρυσό και ο Κωνσταντίνος Τσίνας χάλκινο μετάλλιο στη 53η Διεθνή Μαθηματική Ολυμπιάδα 2012 στην Αργεντινή.', 28: 'Σουηδική Ολυμπιάδα 2000: αν P(x²+1) = 6x⁴ − x² + 5, να βρεθεί το πολυώνυμο P(x²−1).', 29: 'Πρόβλημα της Αυστροπολωνικής Ολυμπιάδας 1989 που συγκρίνει δύο πύργους δυνάμεων με βάσεις 2 και 3: ποιος είναι μεγαλύτερος, ο f(10) ή ο g(10);', 30: 'Δελτίο τύπου της ΕΜΕ: και οι έξι Έλληνες μαθητές πήραν μετάλλιο (2 αργυρά, 4 χάλκινα) στη 16η Βαλκανική Μαθηματική Ολυμπιάδα Νέων στη Βέροια.', 31: 'Ανισότητα με θετικούς a, b, c και a+b+c=3: να αποδειχθεί ότι το κυκλικό άθροισμα a²(b+1)/(a+b+ab) είναι τουλάχιστον 2.', 32: 'Τα επίσημα αποτελέσματα της ελληνικής ομάδας στην IMO 2012: ένα χρυσό, ένα αργυρό, τρία χάλκινα μετάλλια και μία εύφημη μνεία.', 33: 'Μερικά αποτελέσματα της IMO 2012 όσο γινόταν η βαθμολόγηση, με φωτογραφίες των πινάκων βαθμολογίας όλων των χωρών.', 34: 'Σουηδική Ολυμπιάδα 2002: 268 αριθμοί σε κύκλο, κάθε 20 διαδοχικοί έχουν άθροισμα 72· δίνονται τρεις από αυτούς και ζητείται ο 210ός.', 35: 'Να βρεθούν όλα τα πολυώνυμα P με P(x²−y²) = P(x+y)·P(x−y) για όλους τους πραγματικούς x, y.', 36: 'Σύνδεσμοι για το υλικό του θερινού προπονητικού καμπ της Καναδικής ομάδας IMO 2008, που βασίστηκε στη Shortlist της IMO 2007.', 37: 'Σύνδεσμος για το βιβλίο του Marcin Kuczma «International Mathematical Olympiads 1986–1999» (MAA Problem Books).', 38: 'Πίνακες βαθμολογίας ανά χώρα και ανά μαθητή που παρουσιάζονται ως επίσημα αποτελέσματα της Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων 2012.', 39: 'Κατάλογος συνδέσμων προς θέματα ινδικών Μαθηματικών Ολυμπιάδων των ετών 1989 έως 2010.', 40: 'Αρχείο με τα προβλήματα και τις λύσεις όλων των γύρων του αμερικανικού διαγωνισμού USAMTS, από το 10ο έως το 23ο έτος.', 41: 'Δύο συστήματα: ένα με εκθετικές εξισώσεις σε ακεραίους και ένα κυκλικό σύστημα με πέμπτες δυνάμεις από το Baltic Way 1993.', 42: 'Λευκορωσία 2004: τα ύψη ενός τριγώνου είναι ίσα με τις πλευρές ενός όμοιού του· ποια είναι η μέγιστη τιμή του λόγου ομοιότητας;', 43: 'Σύνδεσμος για την επίσημη σελίδα της 53ης Διεθνούς Μαθηματικής Ολυμπιάδας 2012 στο Mar del Plata της Αργεντινής.', 44: 'Καναδική Ολυμπιάδα 1996: να λυθεί στους πραγματικούς το κυκλικό σύστημα 4x²/(1+4x²)=y, 4y²/(1+4y²)=z, 4z²/(1+4z²)=x.', 45: 'Σύνδεσμοι για τα θέματα της Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων κάθε χρονιάς από το 1997 έως το 2011.', 46: 'Γιουγκοσλαβικός διαγωνισμός 1982: αν (a+b)²+a = (c+d)²+c για φυσικούς αριθμούς, να αποδειχθεί ότι a=c και b=d.', 47: 'Θέμα πολλαπλής επιλογής από την Κυπριακή Ολυμπιάδα 2012 για τον μικρότερο θετικό συντελεστή πολυωνύμου με ρίζες √3/2 και √2/3.', 48: 'Ανακοίνωση της ΕΜΕ Ημαθίας ότι αναλαμβάνει τη 16η Βαλκανική Μαθηματική Ολυμπιάδα Νέων στη Βέροια, 25–29 Ιουνίου 2012.', 49: 'Τα θέματα της 13ης Κυπριακής Μαθηματικής Ολυμπιάδας 2012 για όλες τις τάξεις από το Δημοτικό έως το Λύκειο, μαζί με τις απαντήσεις.'}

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
    if str(k) in _LM:
        for _o,_n in _LM[str(k)]:
            _pat=re.compile(r'<a\b[^>]*href="'+re.escape(_o)+r'"[^>]*>(.*?)</a>',re.S)
            assert _pat.search(c) or ('href="'+_o+'"') in c,(k,_o[:70])
            if _n is None: c=_pat.sub(lambda m:m.group(1),c)
            else: c=c.replace('href="'+_o+'"','href="'+_n+'"')
        assert not any(('href="'+_o+'"') in c for _o,_n in _LM[str(k)]),k
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
