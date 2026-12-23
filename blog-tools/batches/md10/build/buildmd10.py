"""md10: Μαθηματικοί διαγωνισμοί 3/2023–6/2023."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={16: 'Διπλότυπο της b74 «Πράξη «μπακλαβάς»: Πόσο κάνει η παράσταση;» (ίδιο πρόβλημα)', 27: 'Διπλότυπο της ta10#38 «Θεωρία Αριθμών: Πρώτο δεκαδικό» (ίδια εκφώνηση)', 42: 'Διπλότυπο της mo3 «Baltic Way Mathematical Contests» (περιέχει ήδη τα PDF του Baltic Way 2022)'}
DRAFT={9: 'Το κείμενο λέει 8 τμήματα από το A (απάντηση 135) ενώ το σχήμα (πρωτότυπο AoPS) δείχνει 9 (θα έδινε 165)', 45: 'ΕΜΕ Κέρκυρας: 4 από τα 5 αρχεία Drive (2018–2021) δίνουν 401· ανοίγει μόνο το 2022 — να μείνει μόνο για το 2022 ή να διαγραφεί'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md10_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md10_img.json')).items()}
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
TITLE={0: 'Άπειροι εφαπτόμενοι κύκλοι', 1: 'KöMaL Problems in Mathematics, September 2022', 2: '🏅 Διαγωνισμοί: Πιθανότητα να χτυπήσει το βέλος τη μπλε περιοχή στόχου 6×6', 3: 'Πλακίδια σε στάδια', 4: 'Αντιστάσεις ηλεκτρικές', 5: 'Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 4ο ΤΕΣΤ Εξάσκησης (μικροί)', 6: 'Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 3ο ΤΕΣΤ Εξάσκησης (μικροί)', 7: 'Κανονικό δεκάγωνο P₁P₂…P₁₀ και γινόμενο μιγαδικών (UNCO 2007)', 8: 'Κυπριακή Μαθηματική εταιρεία: ΜΑΘΗΜΑΤΙΚΗ ΣΚΥΤΑΛΟΔΡΟΜΙΑ (2007 - 2023) - ΘΕΜΑΤΑ και ΛΥΣΕΙΣ', 10: '🏅 Διαγωνισμοί: Ελάχιστη τιμή του AP+PB για σημείο P ευθείας', 11: 'Προετοιμασία για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών): 2ο ΤΕΣΤ Εξάσκησης', 12: 'Προετοιμασία για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών): 1ο ΤΕΣΤ Εξάσκησης', 13: 'American Regions Math League & Power & Local Contests 2009–2014 [pdf]', 14: 'Άθροισμα 1/(1−r²) στις ρίζες της x³ − 2022x² + 2022x + 2022 (BMT 2022)', 15: '🧮 Άλγεβρα: Πολυώνυμο 6ου βαθμού και η διαφορά f(15) − f(−3)', 17: '🏅 Διαγωνισμοί: Εναλλασσόμενες διχοτομήσεις γωνίας 60° (HMMT 1999)', 18: 'Διαγωνισμός Μαθηματικών «ο Μικρός Ευκλείδης 2023» για μαθητές Ε΄ και ΣΤ΄ Δημοτικού', 19: 'Εγγεγραμμένη παραβολή', 20: 'International Mathematics Competition for University Students (IMC) 1994–2022: Θέματα και λύσεις', 21: '🏅 Διαγωνισμοί: Απλοποίηση ριζικής παράστασης με (x⁴−1)/(2x²)', 22: '🏅 Μονοπάτι σύντομο: Μια μύγα και ένα μυρμήγκι βρίσκονται σε μια κορυφή ενός μοναδιαίου κύβου', 23: "Τροφή επ' αόριστον", 24: '🏅 Υλικά πίτσας: Ο Γιάννης διατηρεί ένα επιτυχημένο κατάστημα πίτσας', 25: '🏅 Επί ευθείας: Ο Πέτρος κυνηγά τον Χάρη', 26: '🏅 Διαγωνισμοί: Περιβόλι', 28: '🏅 Διαγωνισμοί: Κινητά τηλέφωνα', 29: '🧮 Άλγεβρα: Μέγιστος ακέραιος M ώστε η συν²x − ημ²x + ημx = M/888 να έχει λύση', 30: 'Australian Mathematics Competition (AMC): Ερωτήσεις εξάσκησης με λύσεις, Set 1 (pdf)', 31: '🏅 Διαγωνισμοί: Τετραγωνική συνάρτηση με f(1)=2, f(2)=3, f(3)=1 (AMC 2008)', 32: '🏅 Διαγωνισμοί: Βρείτε τα ψηφία a, b, c, d στην ισότητα a^bb = bccbdc', 33: '🏅 Διαγωνισμοί: Μελέτη με γυαλιά', 34: 'ΜΑΘΗΜΑΤΙΚΟΙ ΔΙΑΓΩΝΙΣΜΟΙ ΚΑΙ ΟΛΥΜΠΙΑΔΕΣ - Μαθήματα Μαθηματικού Εμπλουτισμού 2023 (Ιρλανδία)', 35: 'Πολυωνυμικός βαθμός: Αν f(x²+x+1) = f(x)g(x), ο βαθμός του f είναι άρτιος', 36: 'Μετροταινίας σημάδια', 37: '🏅 Διαγωνισμοί: Ισογώνια εξάγωνα', 38: '🏅 Βοσκότοπος: Εμβαδόν πενταγωνικού βοσκότοπου με τριγωνική λιμνούλα', 39: '🏅 Διαγωνισμοί: Διαφορετικοί ΦΠΑ', 40: 'Τηλεφωνικό καλώδιο', 41: '🏅 Διαγωνισμοί: Τρία χωριά και η συντομότερη απευθείας διαδρομή (Kangaroo 2021)', 43: 'Αμερικανική σημαία', 44: '🧮 Άλγεβρα: Τιμή παράστασης από τιμές πολυωνύμου τέταρτου βαθμού', 46: 'Διαγωνισμός Μαθηματικών ικανοτήτων «ΠΥΘΑΓΟΡΑΣ» για μαθητές Α΄, Β΄, Γ΄ ΓΥΜΝΑΣΙΟΥ 2021 (pdf)', 47: '🏅 Διαγωνισμοί: Δυναμοπαράσταση', 48: 'Παράρτημα ΕΜΕ Δωδεκανήσου: Θέματα και λύσεις του διαγωνισμού «Ίππαρχος» 2023, Α΄ Γυμνασίου', 49: 'Διαγωνισμός Μαθηματικών ικανοτήτων «ΠΥΘΑΓΟΡΑΣ» για μαθητές Β΄, Γ΄, Δ΄, Ε΄, ΣΤ΄ ΔΗΜΟΤΙΚΟΥ 2021 (pdf)'}
D={0: 'Κύκλος εγγεγραμμένος σε ισόπλευρο τρίγωνο πλευράς 2 και άπειρη αλυσίδα εφαπτόμενων κύκλων: βρείτε το συνολικό εμβαδόν τους.', 1: 'Τα προβλήματα μαθηματικών του περιοδικού KöMaL για τον Σεπτέμβριο του 2022 σε αρχείο pdf.', 2: 'Βέλος σε τετραγωνισμένο στόχο 6×6: ποια είναι η πιθανότητα να χτυπήσει τη μπλε περιοχή του σχήματος;', 3: 'Μοτίβο πλακιδίων ανά στάδιο: πόσα πλακίδια έχει το στάδιο 15 και ποιο πρώτο στάδιο δίνει πολλαπλάσιο του 2013;', 4: 'Η αντίσταση σύρματος είναι ανάλογη του μήκους και αντιστρόφως ανάλογη του τετραγώνου της διαμέτρου: βρείτε τη νέα αντίσταση.', 5: 'Τέσσερα θέματα εξάσκησης για τους διαγωνισμούς της ΕΜΕ (μικροί): διοφαντική εξίσωση, ανισότητες, πίνακας 3×3, εγγράψιμο τετράπλευρο.', 6: 'Τέσσερα θέματα εξάσκησης για τους διαγωνισμούς της ΕΜΕ (μικροί): ανισότητα, πρώτοι με 30 διαιρέτες, ορθόκεντρο, διαιρέσεις στον πίνακα.', 7: 'Κανονικό δεκάγωνο με P₁(2,0) και P₆(8,0): υπολογίστε το γινόμενο των μιγαδικών αριθμών που αντιστοιχούν στις κορυφές του.', 8: 'Θέματα και λύσεις της Μαθηματικής Σκυταλοδρομίας της Κυπριακής Μαθηματικής Εταιρείας από το 2007 έως το 2023.', 9: 'Ευθύγραμμα τμήματα από την κορυφή A προς τη βάση BC: μετρήστε όλα τα τρίγωνα και γενικεύστε για n τμήματα.', 10: 'Τα σημεία A και B απέχουν 5 και 9 από ευθεία και 12 μεταξύ τους: βρείτε την ελάχιστη τιμή του AP+PB.', 11: 'Δεύτερο τεστ προετοιμασίας για τον «Αρχιμήδη» των μικρών με τέσσερα θέματα άλγεβρας, θεωρίας αριθμών, γεωμετρίας και συνδυαστικής.', 12: 'Πρώτο τεστ προετοιμασίας για τον «Αρχιμήδη» των μικρών: μέτρηση μαθητών, ομοκυκλικά σημεία, διαιρετότητα και ελάχιστη σταθερά.', 13: 'Βιβλίο σε pdf με τα θέματα του American Regions Math League και των διαγωνισμών Power και Local από το 2009 έως το 2014.', 14: 'Για τις ρίζες r, s, t της x³ − 2022x² + 2022x + 2022 υπολογίστε το άθροισμα των 1/(1−r²).', 15: 'Πολυώνυμο 6ου βαθμού με γνωστές διαφορές f(n+6) − f(n) για n=1,…,5: υπολογίστε τη διαφορά f(15) − f(−3).', 16: 'Ορίζεται η πράξη a♢b = 12a − 10b και ζητείται η τιμή της παράστασης ((((20♢22)♢22)♢22)♢22).', 17: 'Διαδοχικές διχοτομήσεις γωνίας 60°, εναλλάξ πάνω και κάτω, οδηγούν σε οριακή ευθεία: βρείτε τη μικρότερη γωνία.', 18: 'Η ΕΜΕ Κεντρικής Μακεδονίας διοργανώνει τον διαγωνισμό «ο Μικρός Ευκλείδης 2023» για μαθητές Ε΄ και ΣΤ΄ Δημοτικού.', 19: 'Παραβολή εφάπτεται στις πλευρές AC και BC ισόπλευρου τριγώνου πλευράς 1 στα A και B: βρείτε το εμβαδόν μέχρι την AB.', 20: 'Σύνδεσμοι προς τα θέματα και τις λύσεις του διεθνούς φοιτητικού διαγωνισμού IMC για κάθε χρονιά από το 1994 έως το 2022.', 21: 'Απλοποίηση μιας ριζικής παράστασης με το (χ⁴−1)/(2χ²) και επιλογή της σωστής από πέντε απαντήσεις.', 22: 'Μύγα και μυρμήγκι πάνε στην απέναντι κορυφή μοναδιαίου κύβου: πόσο μικρότερη είναι η διαδρομή της μύγας;', 23: "Πουλί τρώει x κιλά μήλα κάθε μέρα και η τροφή αυξάνεται 10% τη νύχτα: ποιο είναι το μέγιστο x επ' αόριστον;", 24: 'Με δεδομένες ποσότητες ζύμης, τυριού, σάλτσας και επικαλύψεων, πόσες πίτσες το πολύ μπορεί να φτιάξει ο Γιάννης;', 25: 'Ο Χάρης τρέχει πάνω στην ευθεία y = 2x + 5 και ο Πέτρος τον φτάνει στο (17, 39). Πόσα δευτερόλεπτα αργότερα ξεκίνησε ο Πέτρος;', 26: 'Πρόβλημα από το Stanford Math Tournament 2013: ο ελάχιστος χώρος για 10 μηλιές, βερικοκιές και δαμασκηνιές με διαφορετικές απαιτήσεις.', 27: 'Ποιο είναι το πρώτο ψηφίο μετά την υποδιαστολή στο άθροισμα 1,002019 + 2,002019 + … + 100,002019;', 28: 'Μια επιχείρηση πουλά p κινητά, δύο από αυτά στη μισή τιμή κόστους, και κερδίζει 1800 ευρώ. Ποια είναι η μικρότερη τιμή του m;', 29: 'Ποιος είναι ο μεγαλύτερος θετικός ακέραιος M για τον οποίο η τριγωνομετρική εξίσωση συν²x − ημ²x + ημx = M/888 έχει λύση;', 30: 'Σύνδεσμοι σε pdf με ερωτήσεις εξάσκησης και λύσεις του Australian Mathematics Competition για όλες τις κατηγορίες, από το Δημοτικό ως το Λύκειο.', 31: 'Μια τετραγωνική συνάρτηση f με f(1)=2, f(2)=3 και f(3)=1 (toggle συνάρτηση). Βρείτε τον σταθερό όρο c· πρόβλημα από το AMC Senior 2008.', 32: 'Βρείτε τα ψηφία a, b, c, d για τα οποία ο αριθμός a υψωμένος στο διψήφιο bb δίνει τον εξαψήφιο bccbdc (Paul Erdős Math Challenge 2021).', 33: 'Ένας φοιτητής με γυαλιά μπαίνει ή βγαίνει από τη βιβλιοθήκη και το κλάσμα γίνεται 1/4 ή 1/5. Πόσοι φοιτητές ήταν στη βιβλιοθήκη;', 34: 'Σημειώσεις των μαθημάτων Μαθηματικού Εμπλουτισμού 2023 του University College Dublin: αριθμοθεωρία, διοφαντικές εξισώσεις, γεωμετρία, ανισότητες, περιστερώνας.', 35: 'Αν τα πολυώνυμα f, g ικανοποιούν f(x²+x+1) = f(x)g(x) για κάθε πραγματικό x, να αποδείξετε ότι ο βαθμός του f είναι άρτιος.', 36: 'Πόσα κοντά σημάδια (τέταρτα της ίντσας) υπάρχουν σε μια μετροταινία από την 1η ως την 7η ίντσα και από την 11η ως την 413η;', 37: 'Πόσα διαφορετικά ακέραια ισογώνια εξάγωνα, με όλες τις γωνίες 120° και πλευρές το πολύ 6, υπάρχουν;', 38: 'Ένας πενταγωνικός βοσκότοπος σε τετραγωνισμένο χαρτί με τριγωνική λιμνούλα. Πόσο εμβαδόν μένει για τις αγελάδες;', 39: 'Το ίδιο βιβλίο με φόρο 15% στη μία πόλη και με διαδοχικούς φόρους 8% και 5% στην άλλη. Πόσο πλήρωσε ο Φρίξος;', 40: 'Σε ένα καλώδιο με κόμπους A, B, C, το AB κάνει δύο στροφές γύρω από έναν κορμό. Πόσες στροφές κάνει το κομμάτι BC;', 41: 'Τρία χωριά, οι παρακάμψεις τους και η πιο κοντινή απευθείας διαδρομή: ένα πρόβλημα πολλαπλής επιλογής από το Kangaroo 2021.', 42: 'Τα θέματα του διεθνούς μαθηματικού διαγωνισμού Baltic Way 2022 (Tromsø, Νορβηγία) σε αρχείο pdf, στα αγγλικά.', 43: 'Η αμερικανική σημαία έχει 13 ρίγες και ένα μπλε ορθογώνιο με 50 αστέρια. Ποιο μέρος της επιφάνειάς της καλύπτουν οι λευκές ρίγες;', 44: 'Για το πολυώνυμο p(x) = x⁴ + ax³ + bx² + cx + d με γνωστά p(1), p(2), p(3), βρείτε την τιμή μιας παράστασης με τα p(9) και p(−5).', 45: 'Θέματα και λύσεις του Τοπικού Διαγωνισμού Μαθηματικών «Κώστας Ζερβός» του Παραρτήματος Κέρκυρας της ΕΜΕ, από το 2018 ως το 2022.', 46: 'Τα θέματα και οι λύσεις του διαγωνισμού μαθηματικών ικανοτήτων «Πυθαγόρας» 2021 της ΕΜΕ για την Α΄, Β΄ και Γ΄ Γυμνασίου, σε pdf.', 47: 'Αν το γινόμενο δυνάμεων αθροισμάτων τετραγώνων ισούται με 5 στη n, ποια είναι η τιμή του n;', 48: 'Θέματα και λύσεις του τελικού διαγωνισμού «Ίππαρχος» 2023 της ΕΜΕ Δωδεκανήσου για την Α΄ Γυμνασίου (18 Φεβρουαρίου 2023).', 49: 'Τα θέματα και οι λύσεις του διαγωνισμού μαθηματικών ικανοτήτων «Πυθαγόρας» 2021 της ΕΜΕ για τις τάξεις Β΄ έως ΣΤ΄ Δημοτικού, σε pdf.'}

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
