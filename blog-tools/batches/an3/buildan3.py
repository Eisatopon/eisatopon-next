"""an3: Μαθηματικά κατεύθυνσης Β Λυκείου 2018–4/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={0:'Η εικόνα της εκφώνησης (pbs.twimg.com) δίνει 404· μένει μόνο λογότυπο',
 1:'Νεότερο διπλότυπο (2025-01) της #40 (2024-05): ίδιο PDF Advanced Calculus (Loomis–Sternberg, Harvard)',
 39:'Νεότερο διπλότυπο (2024-06) της #40 (2024-05): ίδιο PDF Advanced Calculus (Loomis–Sternberg, Harvard)',
 4:'Λίστα συνδέσμων του calculus.org με 25 νεκρούς συνδέσμους (404/DNS/522)',
 13:'Το PDF στο ams.org δίνει 403, δεν επαληθεύεται',
 16:'Νεότερο διπλότυπο (2024-09-25) της #23 (2024-09-16): ίδιο βίντεο YouTube GtpgXZbd1Ak',
 26:'Νεότερο διπλότυπο (2024-08) της c13 «Μηδενοδυνάμεις: (0⁰+0⁰)/(0⁰·0⁰)» (2024-02): ίδια άσκηση',
 35:'Νεότερο διπλότυπο (2024-07) της c13 «Μηδενοδυνάμεις: (0⁰+0⁰)/(0⁰·0⁰)» (2024-02): ίδια άσκηση',
 28:'Το PDF Analysis I (Tao) στο lms.umb.sk δίνει 403, δεν επαληθεύεται',
 29:'Απόσπασμα με «Read more» προς tripod.com που δίνει 502· λείπει το κύριο περιεχόμενο',
 44:'Το βίντεο στο casa.uh.edu δίνει 404'}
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
TY={}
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
TITLE={2: 'Η Τρίτη Παράγωγος στην Υπηρεσία της Πολιτικής', 3: 'ΒΙΒΛΙΟ: Real Mathematical Analysis (pdf)', 5: 'Calculus & Precalculus, Metodología Problem Solving', 6: 'Παράγωγοι και ολοκληρώματα του ημιτόνου και του συνημιτόνου στον μοναδιαίο κύκλο (GeoGebra)', 7: 'ΒΙΒΛΙΟ: The History of the Calculus (pdf)', 8: 'Ο τύπος του Στίρλινγκ', 9: '📈 Ανάλυση: Το όριο (2 ⁿ√x − 1)ⁿ για x ≥ 1', 10: '📈 Ανάλυση: Yankee Stadium', 11: 'Runge–Kutta Method', 12: 'The hardest concept in Calculus?', 14: "Simpson's Rule & Numerical Integration", 15: "Calculus Lesson | Simpson's Rule", 17: "📈 Ανάλυση: α=? και y'=?", 18: 'ΒΙΒΛΙΟ: Elementary Calculus (pdf)', 19: 'Houston Math Prep: Finding Area Using Double Integrals (Rectangular & General Regions)', 20: 'Houston Math Prep: Triple Integrals in Spherical Coordinates', 21: 'Houston Math Prep: Double Integrals in Polar Coordinates', 22: 'Houston Math Prep: Finding Volume with Double Integrals (Rectangular Coordinates)', 23: 'Houston Math Prep: Iterated Integrals (Introduction to Multiple Integrals)', 24: '📈 Ανάλυση: a × b × c × d=?', 25: 'Ένα από τα χειρόγραφα σημειωματάρια του Feynman για τον λογισμό', 27: 'Οι μεγάλοι δάσκαλοι της σύγχρονης ανάλυσης', 30: '📈 Ανάλυση: Όριο με σειρές', 31: 'ΒΙΒΛΙΟ: Problemes d΄ analyse II - Continuite et derivabilite (pdf)', 32: 'ΒΙΒΛΙΟ: The Calculus Gallery: Masterpieces From Newton To Lebesgue', 33: 'Taylor Series - Approximation and Remainder Estimation', 34: 'Τα Μαθηματικά στην καθημερινότητα | 5. Λογισμός (Calculus)', 36: 'ΒΙΒΛΙΟ: Vector Calculus (pdf)', 37: '📈 Ανάλυση: Super Limit', 38: 'Deriving the Arc Length Formula in Calculus', 40: 'Harvard University: ADVANCED CALCULUS (Revised Edition)', 41: 'Μια σύντομη ιστορία του διανυσματικού λογισμού (A brief history of vector calculus)', 42: '📈 Ανάλυση: Παράγωγος αριθμός', 43: 'Άπειρο στο τετράγωνο', 45: 'The other way to visualize derivatives', 46: 'Gaussian quadrature', 47: '📈 Ανάλυση: Θεώρημα Taylor', 48: 'Limits and the definition of derivatives', 49: '📈 Ανάλυση: Το όριο (n!/nⁿ)^(1/n)'}
D={2: 'Το φθινόπωρο του 1972 ο Νίξον δήλωσε ότι ο ρυθμός αύξησης του πληθωρισμού μειωνόταν: μια πολιτική χρήση της τρίτης παραγώγου.', 3: 'Το βιβλίο Real Mathematical Analysis σε αρχείο PDF, με σύνδεσμο για άνοιγμα σε νέα καρτέλα.', 5: 'Calculus & Precalculus: Metodología Problem Solving, ένα αρχείο PDF με μεθοδολογία επίλυσης προβλημάτων Λογισμού.', 6: 'Μια εφαρμογή GeoGebra δείχνει γιατί οι παράγωγοι και τα ολοκληρώματα του ημιτόνου και του συνημιτόνου «ζουν» στον μοναδιαίο κύκλο.', 7: 'Το βιβλίο The History of the Calculus and Its Conceptual Development του Carl Boyer, ελεύθερα διαθέσιμο στο Internet Archive.', 8: 'Ο τύπος του Stirling n! ~ √(2πn)(n/e)ⁿ προσεγγίζει τα παραγοντικά μεγάλων αριθμών. Πήρε το όνομά του από τον James Stirling (1692–1770).', 9: 'Να βρεθεί το όριο της ακολουθίας (2·ⁿ√x − 1)ⁿ όταν n → ∞, για x ≥ 1. Άσκηση ορίου σε εικόνα.', 10: 'Ο φράχτης του Yankee Stadium έχει ύψος 7 ft σε απόσταση 408 ft. Παραμετρικές εξισώσεις της τροχιάς της μπάλας και η ελάχιστη γωνία για home run.', 11: 'Οι μέθοδοι Runge–Kutta για την αριθμητική επίλυση διαφορικών εξισώσεων, σε μια εικόνα με σύνδεσμο στη Wikipedia.', 12: 'Βίντεο: ποια είναι η πιο δύσκολη έννοια του Απειροστικού Λογισμού;', 14: 'Βίντεο για τον κανόνα του Simpson και την αριθμητική ολοκλήρωση.', 15: 'Βίντεο-μάθημα Λογισμού για τον κανόνα του Simpson στον προσεγγιστικό υπολογισμό ορισμένων ολοκληρωμάτων.', 17: 'Αν a = √2^√2^√2^… και y = x^x^x^…, να βρεθούν i) η τιμή του a και ii) η παράγωγος y′.', 18: 'Το βιβλίο Elementary Calculus του Michael Corral σε αρχείο PDF, ελεύθερα διαθέσιμο.', 19: 'Βίντεο του Houston Math Prep: υπολογισμός εμβαδού με διπλά ολοκληρώματα σε ορθογώνιες και γενικές περιοχές.', 20: 'Βίντεο του Houston Math Prep: τριπλά ολοκληρώματα σε σφαιρικές συντεταγμένες.', 21: 'Βίντεο του Houston Math Prep: διπλά ολοκληρώματα σε πολικές συντεταγμένες.', 22: 'Βίντεο του Houston Math Prep: υπολογισμός όγκου με διπλά ολοκληρώματα σε ορθογώνιες συντεταγμένες.', 23: 'Βίντεο του Houston Math Prep: επαναλαμβανόμενα ολοκληρώματα, μια εισαγωγή στα πολλαπλά ολοκληρώματα.', 24: 'Για το πολυώνυμο f(x) = ax³ + bx² + cx + d με ακέραιους συντελεστές ισχύει μια διαφορική σχέση. Να βρεθεί το γινόμενο a·b·c·d.', 25: 'Μια σελίδα από τα χειρόγραφα σημειωματάρια του Richard Feynman για τον Λογισμό και μια σπάνια οικογενειακή φωτογραφία του.', 27: 'Lagrange, Laplace και Gauss: οι μεγάλοι δάσκαλοι της σύγχρονης ανάλυσης και το τόσο διαφορετικό ύφος τους, κατά τον W. W. Rouse Ball.', 30: 'Να υπολογιστεί το όριο του sin x(1 − cos x)/(x³ cos x) όταν x → 0 με τη βοήθεια των σειρών Taylor.', 31: 'Το βιβλίο Problèmes d’analyse II: Continuité et dérivabilité, με λυμένα προβλήματα συνέχειας και παραγωγισιμότητας, σε PDF.', 32: 'Το βιβλίο The Calculus Gallery: Masterpieces from Newton to Lebesgue του William Dunham, στο Internet Archive.', 33: 'Προσέγγιση του ln 1,5 με το πολυώνυμο Taylor τρίτου βαθμού της ln x γύρω από το 1 και εκτίμηση του σφάλματος. Με λύση σε PDF.', 34: 'Τα Μαθηματικά στην καθημερινότητα, μέρος 5: πώς ο Λογισμός βοηθά στην ιατρική, μοντελοποιώντας τη ροή του αίματος και τους καρδιακούς παλμούς.', 36: 'Το βιβλίο Vector Calculus του Michael Corral σε αρχείο PDF, ελεύθερα διαθέσιμο.', 37: 'Ένα «υπερ-όριο» με επαναλαμβανόμενες δυνάμεις παραγοντικών: το όριο του (x!^x!^… − x^x^…)/(2^x! − x^x) όταν x → 2.', 38: 'Βίντεο: πώς προκύπτει ο τύπος του μήκους καμπύλης στον Απειροστικό Λογισμό.', 40: 'Το βιβλίο Advanced Calculus των Lynn Loomis και Shlomo Sternberg (αναθεωρημένη έκδοση), ελεύθερα διαθέσιμο από το Harvard.', 41: 'Μια σύντομη ιστορία του διανυσματικού λογισμού σε εικόνα, από το sequentialmath.', 42: 'Να βρεθεί η 2022η παράγωγος της eˣ sin x στο x = 0. Θέμα από το Berkeley Math Tournament.', 43: 'Ένας μαθητής ρωτά τον καθηγητή του αν ισχύει ∞² > ∞. Τι απαντάμε;', 45: 'Ο άλλος τρόπος να οπτικοποιήσουμε τις παραγώγους, από το μάθημα του 3Blue1Brown για τις παραγώγους ως μετασχηματισμούς.', 46: 'Ο κανόνας ολοκλήρωσης Gauss με n σημεία είναι ακριβής για πολυώνυμα βαθμού έως 2n − 1. Η σύγχρονη διατύπωση οφείλεται στον Jacobi (1826).', 47: 'Το θεώρημα Taylor: προσέγγιση μιας ομαλής συνάρτησης κοντά σε ένα σημείο a με πολυώνυμο που φτιάχνεται από τις παραγώγους της.', 48: 'Τα όρια και ο ορισμός της παραγώγου, από το μάθημα του 3Blue1Brown.', 49: 'Να υπολογιστεί το όριο της ακολουθίας (n!/nⁿ)^(1/n) όταν n → +∞. Άσκηση ορίου σε εικόνα.'}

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
