"""md13: Μαθηματικοί διαγωνισμοί 1/2018–4/2020."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={3: 'Διπλότυπο της md8#45 «ΕΜΕ: 415 θέματα» (ίδιο αρχείο)', 8: 'Νεκρό περιεχόμενο: λίστα συνδέσμων αμερικανικών διαγωνισμών, οι περισσότεροι από τους 63 νεκροί ή άσχετοι', 15: 'Νεκρό περιεχόμενο: και τα 8 αρχεία Drive (Χανιά «Σταμάτης Μπάτσης») και η σελίδα schooleasymaths δίνουν 404', 16: 'Νεκρό περιεχόμενο: και τα 11 αρχεία Drive (Ημαθία «Κ. Καραθεοδωρή») δίνουν 404', 20: 'Διπλότυπο της md3#30 (Berkeley Math Circle)', 21: 'Διπλότυπο της b76 «Απονομή βραβείων: Πόσοι μαθητές βραβεύτηκαν;» (έχει πηγή, υπόδειξη, απάντηση 30)', 28: 'Νεκρό περιεχόμενο: οι σύνδεσμοι επιτυχόντων Ευκλείδη 2019 (hms.gr node) ανοίγουν την αρχική', 29: 'Νεκρό περιεχόμενο: η αίτηση συμμετοχής στο Καγκουρό 2019 έχει κλείσει', 31: 'Νεκρό περιεχόμενο: οι σύνδεσμοι επιτυχόντων Θαλή 2018–19 (hms.gr node) ανοίγουν την αρχική', 39: 'Διπλότυπο της md13#33 (ανακοίνωση ΠΥΘΑΓΟΡΑΣ· η #33 είναι πληρέστερη)', 42: 'Διπλότυπο της b118 (ίδιοι αριθμοί· η b118 έχει υπόδειξη και απάντηση)', 46: 'Διπλότυπο της md6#12 (αρχείο Putnam έως 2023)', 48: 'Νεκρό περιεχόμενο: και οι 5 σελίδες επιτυχόντων Ευκλείδη 2017–18 στο hms.gr δίνουν 404', 49: 'Διπλότυπο της a50 «Άλγεβρα: M²=?» (ίδιο πρόβλημα)'}
DRAFT={7: 'Λίστα επιτυχόντων Θαλή 2019 Πέλλας: το «Γ ΓΥΜΝΑΣΙΟΥ» εμφανίζεται δύο φορές, 47 ονόματα ενώ ο τίτλος λέει 46, χωρίς πηγή'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md13_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md13_img.json')).items()}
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
TITLE={0: 'American Invitational Mathematics Examination (AIME) Problems 2020', 1: 'Αποτελέσματα διαγωνισμού Αρχιμήδη 2020', 2: 'Άλγεβρα Α΄ Λυκείου: Παγκύπριος Διαγωνισμός Μαθηματικών 2018', 4: '9ος Βοιωτικός Μαθητικός Διαγωνισμός στα Μαθηματικά «ΕΥΑΓΓΕΛΟΣ ΣΤΑΜΑΤΗΣ ΙΙ» 2020', 5: '12ος Ημαθιώτικος Μαθητικός Διαγωνισμός στα Μαθηματικά «Κ. ΚΑΡΑΘΕΟΔΩΡΗ» 2020', 6: '80ος Πανελλήνιος Διαγωνισμός στα Μαθηματικά "Ο ΕΥΚΛΕΙΔΗΣ" 2020 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΑΠΑΝΤΗΣΕΙΣ', 9: '4ος Μαθητικός Διαγωνισμός στα Μαθηματικά «Διόφαντος» 2019 (ΕΜΕ Σερρών)', 10: '12ος Ημαθιώτικος Μαθητικός Διαγωνισμός στα Μαθηματικά «Η ΥΠΑΤΙΑ» 2019', 11: '80ός Πανελλήνιος Διαγωνισμός στα Μαθηματικά «Ο ΘΑΛΗΣ» 2019 - ΤΑ ΘΕΜΑΤΑ', 12: '🏅 Στροφή 180°: Πόσοι αριθμοί από το 0 έως το 2019 μένουν ίδιοι;', 13: '🏅 Ελληνική Μαθηματική Εταιρεία: Θέματα & Λύσεις Αρχιμήδη (Μικρές τάξεις) 2014 - 2019', 14: '🏅 Ελληνική Μαθηματική Εταιρεία: Θέματα & Λύσεις Αρχιμήδη (Μεγάλες τάξεις) 2014 - 2019', 17: 'Μαθηματικός διαγωνισμός Πυθαγόρας 2020', 18: '8ος Μαθηματικός Διαγωνισμός «Ο ΕΠΙΜΕΝΙΔΗΣ» 2019', 19: 'Μαθηματικός Διαγωνισμός «Θ. Βαρόπουλος» για την Α΄ Γυμνασίου - ΘΕΜΑΤΑ ΚΑΙ ΛΥΣΕΙΣ (2016 - 2019)', 22: 'ΣΤ΄ Δημοτικού: 381 Προβλήματα Μαθηματικών Διαγωνισμών', 23: 'Θέματα και Λύσεις του 13ου Μαθητικού Διαγωνισμού "Παιχνίδι και Μαθηματικά" (01-3-2019)', 24: 'Μαθηματική Ολυμπιάδα Μόσχας 2019 (9η τάξη) - Πρόβλημα 3ο', 25: 'Μαθηματική Ολυμπιάδα Μόσχας 2019 (9η τάξη)', 26: 'ΒΙΒΛΙΟ: Καγκουρό: Μαθηματικά για όλους, τόμος 6', 27: '🏅 Μέγιστη τιμή παράστασης με πέντε διαφορετικούς θετικούς ακεραίους με άθροισμα 100', 30: '79ος Πανελλήνιος Μαθηματικός Διαγωνισμός «ΕΥΚΛΕΙΔΗΣ» - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ', 32: 'Β΄ Λυκείου: Παγκύπριος Διαγωνισμός Μαθηματικών 2018', 33: 'ΠΥΘΑΓΟΡΑΣ: Ο νέος Διαγωνισμός Μαθηματικών της ΕΜΕ (έναρξη 2019)', 34: '🏅 AIME II 2018: Με πόσες ακολουθίες αλμάτων πάει ο βάτραχος από το (0,0) στο (4,4);', 35: '🏅 Πανελλήνιος Μαθηματικός Διαγωνισμός "Θαλής" Β\' Γυμνασίου - Θέματα περιόδου 2006 - 2017', 36: '11ος Ημαθιώτικος Μαθητικός Διαγωνισμός στα Μαθηματικά «Η ΥΠΑΤΙΑ»', 37: '8ος Βοιωτικός Μαθητικός Διαγωνισμός στα Μαθηματικά «ΕΥΑΓΓΕΛΟΣ ΣΤΑΜΑΤΗΣ Ι»', 38: '79ος Πανελλήνιος Μαθητικός Διαγωνισμός «Ο Θαλής» - ΤΑ ΘΕΜΑΤΑ', 40: 'Προετοιμασία για τους διαγωνισμούς της ΕΜΕ: Ενδεικτικά θέματα Β΄ και Γ΄ Γυμνασίου - ΔΙΑΓΩΝΙΣΜΑ 2ο', 41: 'Προετοιμασία για τους διαγωνισμούς της ΕΜΕ: Ενδεικτικά θέματα Β΄ και Γ΄ Γυμνασίου - ΔΙΑΓΩΝΙΣΜΑ 1ο', 43: '🏅 Α΄ ΓΥΜΝΑΣΙΟΥ: ΔΙΑΓΩΝΙΣΜΟΣ ΣΤΑ ΜΑΘΗΜΑΤΙΚΑ “Σταμάτης Μπάτσης” - Τα θέματα των ετών 2013 - 2018', 44: '🏅 Άθροισμα ψηφίων του γινομένου 11·101·111·110011', 45: 'Μαθηματικός διαγωνισμός «Καγκουρό» (Κύπρος): Θέματα και απαντήσεις των ετών 2012 - 2017', 47: 'Θέματα και Λύσεις 12ου Μαθητικού Διαγωνισμού «Παιχνίδι και Μαθηματικά» (9-3-2018)'}
D={0: 'Τα προβλήματα του αμερικανικού διαγωνισμού AIME 2020 σε αρχείο PDF, για μελέτη και εξάσκηση μαθητών που προετοιμάζονται για διαγωνισμούς.', 1: 'Τα ονόματα των μαθητών Γυμνασίου και Λυκείου που βραβεύτηκαν στην 37η Εθνική Μαθηματική Ολυμπιάδα «Ο Αρχιμήδης» του Φεβρουαρίου 2020.', 2: 'Τέσσερα προβλήματα Άλγεβρας και Γεωμετρίας για την Α΄ Λυκείου από τον Παγκύπριο Διαγωνισμό Μαθηματικών 2018: ταυτότητα, εξίσωση, διοφαντική και ρόμβος.', 3: 'Συλλογή 415 θεμάτων με λύσεις από τους διαγωνισμούς των παραρτημάτων της ΕΜΕ για την Α΄ Γυμνασίου, σε ένα αρχείο περίπου 270 σελίδων.', 4: 'Τα θέματα του 9ου Βοιωτικού Μαθητικού Διαγωνισμού στα Μαθηματικά «Ευάγγελος Σταμάτης ΙΙ» του Ιανουαρίου 2020, σε αρχείο PDF.', 5: 'Τα θέματα του 12ου Ημαθιώτικου Μαθητικού Διαγωνισμού στα Μαθηματικά «Κ. Καραθεοδωρή» 2020 για την Α΄ Γυμνασίου, σε αρχείο PDF.', 6: 'Τα θέματα και οι απαντήσεις του 80ού Πανελλήνιου Διαγωνισμού Μαθηματικών «Ο Ευκλείδης» της 18ης Ιανουαρίου 2020, σε αρχεία PDF.', 7: 'Κατάλογος των μαθητών Γυμνασίων και Λυκείων του Νομού Πέλλας που διακρίθηκαν στον μαθηματικό διαγωνισμό «Θαλής» του 2019.', 8: 'Κατάλογος συνδέσμων με μαθηματικούς διαγωνισμούς στις ΗΠΑ, από τους εθνικούς AMC, AIME και USAMO μέχρι τοπικά τουρνουά πολιτειών και πανεπιστημίων.', 9: 'Τα θέματα του 4ου Μαθητικού Διαγωνισμού στα Μαθηματικά «Διόφαντος» της ΕΜΕ Σερρών, του Νοεμβρίου 2019, σε αρχείο PDF.', 10: 'Τα θέματα του 12ου Ημαθιώτικου Μαθητικού Διαγωνισμού στα Μαθηματικά «Η Υπατία» για την Α΄ Γυμνασίου, του Νοεμβρίου 2019.', 11: 'Τα θέματα του 80ού Πανελλήνιου Μαθητικού Διαγωνισμού στα Μαθηματικά «Ο Θαλής» της ΕΜΕ, του Νοεμβρίου 2019, σε αρχείο PDF.', 12: 'Με ψηφία γραμμένα όπως σε ψηφιακή οθόνη, πόσοι αριθμοί από το 0 έως το 2019 μένουν ίδιοι όταν τους στρέψουμε κατά 180°;', 13: 'Συγκεντρωμένα θέματα και λύσεις του διαγωνισμού «Αρχιμήδης» της ΕΜΕ για τις μικρές τάξεις, από το 2014 έως το 2019, σε ένα αρχείο.', 14: 'Συγκεντρωμένα θέματα και λύσεις του διαγωνισμού «Αρχιμήδης» της ΕΜΕ για τις μεγάλες τάξεις, από το 2014 έως το 2019, σε ένα αρχείο.', 15: 'Τα θέματα του μαθηματικού διαγωνισμού Χανίων «Σταμάτης Μπάτσης» για μαθητές Α΄ Γυμνασίου, από το 2013 έως το 2019, ανά έτος.', 16: 'Τα θέματα του μαθηματικού διαγωνισμού Ημαθίας «Κ. Καραθεοδωρή» για μαθητές Α΄ Γυμνασίου, από το 2009 έως το 2019, ανά έτος.', 17: 'Παρουσίαση του νέου διαγωνισμού μαθηματικών ικανοτήτων «Πυθαγόρας» 2020 της ΕΜΕ για μαθητές Δημοτικού και Γυμνασίου, με στοιχεία επικοινωνίας.', 18: 'Τα θέματα του 8ου Μαθηματικού Διαγωνισμού «Ο Επιμενίδης» της ΕΜΕ Ηρακλείου για την Α΄ Γυμνασίου, του Οκτωβρίου 2019, σε αρχείο PDF.', 19: 'Θέματα και λύσεις του διαγωνισμού «Θ. Βαρόπουλος» της ΕΜΕ Αιτωλοακαρνανίας για μαθητές Α΄ Γυμνασίου, από το 2016 έως το 2019.', 20: 'Τα προβλήματα των μηνιαίων διαγωνισμών (Monthly Contests) του Berkeley Math Circle για τη σχολική χρονιά 2017–2018, σε αρχείο PDF.', 21: 'Σε Ολυμπιάδα 100 μαθητές έλυσαν τέσσερα προβλήματα, κανείς και τα τέσσερα· πόσοι έλυσαν και το τρίτο και το τέταρτο και βραβεύτηκαν;', 22: 'Συλλογή 381 προβλημάτων από μαθηματικούς διαγωνισμούς για μαθητές της ΣΤ΄ Δημοτικού, σε αρχείο PDF για εξάσκηση και προετοιμασία.', 23: 'Θέματα και λύσεις του 13ου Μαθητικού Διαγωνισμού «Παιχνίδι και Μαθηματικά» της ΕΜΕ για την Ε΄ και τη ΣΤ΄ Δημοτικού, 1 Μαρτίου 2019.', 24: 'Σε οξυγώνιο τρίγωνο δύο κορυφές απέχουν εξίσου από τις ακτίνες προς τις άλλες: πρόβλημα 3 της Ολυμπιάδας Μόσχας 2019 (9η τάξη) με λύση.', 25: 'Τα έξι προβλήματα της 9ης τάξης της Μαθηματικής Ολυμπιάδας Μόσχας 2019, από θεωρία αριθμών, γεωμετρία και συνδυαστική.', 26: 'Το βιβλίο «Καγκουρό: Μαθηματικά για όλους», τόμος 6, των Μ. Λάμπρου και Ν.Κ. Σπανουδάκη, σε αρχείο PDF για ανάγνωση.', 27: 'Πέντε διαφορετικοί θετικοί ακέραιοι έχουν άθροισμα 100· ζητείται η μέγιστη τιμή μιας κλασματικής παράστασης με αυτούς.', 28: 'Σύνδεσμος προς τα ονόματα των επιτυχόντων του Μαθηματικού Διαγωνισμού «Ευκλείδης» 2019 ανά τάξη.', 29: 'Πληροφορίες για τον διεθνή διαγωνισμό Καγκουρό και αίτηση συμμετοχής για τη διεξαγωγή του 2019 στα Γιαννιτσά.', 30: 'Τα θέματα του 79ου Πανελλήνιου Μαθηματικού Διαγωνισμού «Ευκλείδης» (2019) σε PDF, με σύνδεσμο προς τις λύσεις.', 31: 'Σύνδεσμοι προς τα ονόματα των επιτυχόντων του διαγωνισμού «Θαλής» 2018-2019, από τη Β΄ Γυμνασίου ως τη Γ΄ Λυκείου.', 32: 'Τέσσερα προβλήματα του Παγκύπριου Διαγωνισμού Μαθηματικών 2018 για τη Β΄ Λυκείου: διοφαντική εξίσωση, συναρτησιακή, ρόμβος, ακολουθία.', 33: 'Η ανακοίνωση της ΕΜΕ για τον νέο διαγωνισμό «Πυθαγόρας» (9/2/2019): στόχοι, εγγραφές, θέματα, βράβευση και ενδεικτικά θέματα.', 34: 'Ένας βάτραχος ξεκινά από το (0,0) με άλματα 1 ή 2 μονάδων δεξιά ή πάνω· πόσες ακολουθίες αλμάτων τον φέρνουν στο (4,4);', 35: 'Συλλογή με τα θέματα του διαγωνισμού «Θαλής» της ΕΜΕ για τη Β΄ Γυμνασίου από το 2006 έως το 2017, σε αρχείο PDF.', 36: 'Τα θέματα του 11ου Ημαθιώτικου Μαθητικού Διαγωνισμού στα Μαθηματικά «Η Υπατία» (2018) σε αρχείο PDF.', 37: 'Τα θέματα του 8ου Βοιωτικού Μαθητικού Διαγωνισμού στα Μαθηματικά «Ευάγγελος Σταμάτης Ι» (2018) σε αρχείο PDF.', 38: 'Τα θέματα του 79ου Πανελλήνιου Μαθητικού Διαγωνισμού «Ο Θαλής» της 10ης Νοεμβρίου 2018 σε αρχείο PDF.', 39: 'Η ΕΜΕ ανακοινώνει τον νέο διαγωνισμό «Πυθαγόρας» για Δημοτικό και Γυμνάσιο, με ενδεικτικά θέματα για όλες τις τάξεις.', 40: 'Δεύτερο διαγώνισμα προετοιμασίας για τους διαγωνισμούς της ΕΜΕ με ενδεικτικά θέματα για τη Β΄ και τη Γ΄ Γυμνασίου.', 41: 'Πρώτο διαγώνισμα προετοιμασίας για τους διαγωνισμούς της ΕΜΕ με ενδεικτικά θέματα για τη Β΄ και τη Γ΄ Γυμνασίου.', 42: 'Ζητείται η τιμή της διαφοράς 2011·20122012·201320132013 − 2013·20112011·201220122012, πρόβλημα του HMMT 2011.', 43: 'Τα θέματα του Μαθηματικού Διαγωνισμού «Σταμάτης Μπάτσης» για την Α΄ Γυμνασίου των ετών 2013 έως 2018 σε ένα PDF.', 44: 'Ζητείται το άθροισμα των ψηφίων του γινομένου 11·101·111·110011, πρόβλημα από το Harvard-MIT Math Tournament 2018.', 45: 'Τα θέματα και οι σωστές απαντήσεις του διαγωνισμού μαθηματικών Καγκουρό της Κύπρου ανά επίπεδο και έτος.', 46: 'Αρχείο του διαγωνισμού Putnam με θέματα, λύσεις, νικητές και βαθμολογίες από το 1985 έως το 2017.', 47: 'Θέματα και λύσεις του 12ου διαγωνισμού «Παιχνίδι και Μαθηματικά» της ΕΜΕ (9/3/2018) για την Ε΄ και ΣΤ΄ Δημοτικού.', 48: 'Σύνδεσμοι προς τα ονόματα των επιτυχόντων του διαγωνισμού «Ευκλείδης» 2017-2018 ανά τάξη.', 49: 'Δίνεται το γινόμενο M = 4/5 · 6/7 · … · 9998/9999· ποια από τις πέντε σχέσεις για το M² είναι σωστή;'}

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
