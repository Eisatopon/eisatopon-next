"""md4: Μαθηματικοί διαγωνισμοί 10/2024–3/2025."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={5: 'Διπλότυπο της md1#12 (HMMT: η #5 είναι μόνο εικόνα της σελίδας του αρχείου με «Click on the image»· η md1#12 είναι πλήρες ελληνικό άρθρο με τον ίδιο σύνδεσμο)', 13: 'Διπλότυπο της md2#44 (Putnam 1989 A3: η #13 είναι μόνο εικόνα, η md2#44 έχει πλήρες ελληνικό κείμενο)', 19: 'Νεκρός κύριος σύνδεσμος: η λίστα επιτυχόντων του 85ου Θαλή (hms.gr/?q=node/2113) ανακατευθύνεται στη νέα αρχική του hms.gr· δεν βρέθηκε τρέχουσα επίσημη σελίδα', 48: 'Διπλότυπο της a42 «Σύγκριση αριθμών [2]» (ίδιο πρόβλημα 2^3100 ή 3^2100· η #48 είναι μόνο εικόνα)'}
DRAFT={1: 'Η ερώτηση όπως είναι γραμμένη είναι κενή (κάθε πρώτος παράγοντας του πηλίκου είναι κοινός)· δεν βρέθηκε πηγή για τη σωστή εκφώνηση', 8: 'Η εικόνα και ο τίτλος γράφουν HMMT 2004, ενώ το πρόβλημα είναι HMMT Νοέμβριος 2024, General Round, Π8 (απάντηση 285) — χρειάζεται νέα εικόνα', 27: 'Το κείμενο λέει ότι η βρύση Β αδειάζει το πάνω μισό (8 m) ενώ το σχήμα δείχνει τα πάνω δύο τρίτα· οι δύο αναγνώσεις δίνουν 45 h ή 70 h (και οι δύο στις επιλογές)· δεν βρέθηκε πηγή', 33: 'Η εικόνα-banner γράφει «82ος» ενώ ο διαγωνισμός είναι ο 83ος Θαλής (2022) — χρειάζεται νέα εικόνα', 34: 'Η εικόνα-banner γράφει «82ος» ενώ ο διαγωνισμός είναι ο 83ος Θαλής (2022) — χρειάζεται νέα εικόνα'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md4_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md4_img.json')).items()}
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
TITLE={0: 'Εύρεση του 2016ου ψηφίου άρρητης έκφρασης', 2: 'Άθροισμα Αντιστρόφων Ακεραίων με Ψηφία 1 και 2: Φράγματα και Υπολογισμοί', 3: 'Επαναληπτική Διαδικασία με Αριθμητικό Μετασχηματισμό', 4: 'Το ημερήσιο διάβασμα του Γιάννη', 6: 'Όριο με επαναλαμβανόμενα ολοκληρώματα του ln x (Putnam 2008 B2)', 7: 'Αμερικανικοί διαγωνισμοί: AMC 8/10/12, AHSME, AIME, USAMO, USAJMO, Putnam – Θέματα και λύσεις', 9: 'Esame di Stato Ιταλίας: Θέματα Μαθηματικών Liceo Scientifico 1999–2024 (PDF)', 10: 'Ένθετες ρίζες ίσες με a·cos(π/b): βρείτε τους θετικούς ακεραίους a, b', 11: 'Τριγωνομετρική ανισότητα σε τρίγωνο: sinA/tanB + sinB/tanC + sinC/tanA ≥ 3/2', 12: 'Ελληνική Μαθηματική Εταιρεία: 7ος Διαγωνισμός Μαθηματικών Ικανοτήτων «ΠΥΘΑΓΟΡΑΣ» 2025', 14: 'Ο Διαγωνισμός William Lowell Putnam: Η Πιο Απαιτητική Μαθηματική Δοκιμασία', 15: 'Μάθηση Αριθμών μέσω Χρωμάτων σε Παιδικό Σταθμό', 16: 'THE CONTEST PROBLEM BOOK: Problems from the Annual School Contests of the MAA (pdf)', 17: '16ος Ημαθιώτικος Μαθητικός Διαγωνισμός «Κ. Καραθεοδωρή» 2025: Θέματα και λύσεις Α΄ Γυμνασίου', 18: '85ος Πανελλήνιος Μαθητικός Διαγωνισμός στα Μαθηματικά «Ο Ευκλείδης» 2025: Θέματα και λύσεις', 20: '📚 The Contest Problem Book VIII - American Mathematics Competitions (AMC 10) 2000–2007', 21: 'Τριγωνομετρική ανισότητα σε τρίγωνο με εφαπτομένες μισών γωνιών (≥ 9/2)', 22: 'Ακέραιες λύσεις της εξίσωσης a² + ab + b² = a²b²', 23: 'Φυσικοί αριθμοί x, y με x⁵ = y⁵ + 10y³ + 20y + 1', 24: 'Επαρχιακός διαγωνισμός Μαθηματικών Κύπρου 2024-25: Θέματα και λύσεις Α΄, Β΄ και Γ΄ Γυμνασίου', 25: 'Αθλητικά παπούτσια', 26: '🏅 Διαγωνισμοί: Κρυπτάριθμος 8·FLYFLY = BUGBUG (AMC 8 2024)', 28: '📚 The Contest Problem Book IX - American Mathematics Competitions (AMC 12) 2001 - 2007', 29: '🏅 COMPENDIUM AMC 8: Προβλήματα με λύσεις (AoPS) 1985–2024', 30: 'COMPENDIUM KANGAROO | Math Kangaroo Competition 2003 - 2023', 31: '🏅 Διαγωνισμοί: 200 αυγά σε καλάθια με διαφορετικό πλήθος αυγών', 32: 'Θέματα τοπικών μαθηματικών διαγωνισμών της ΕΜΕ για την Α΄ Γυμνασίου (2011–2018)', 35: '🏅 Διαγωνισμοί: Ημερομηνίες με τέσσερα ψηφία που εμφανίζονται δύο φορές', 36: '14ος Βοιωτικός Μαθητικός Διαγωνισμός στα Μαθηματικά «Ευάγγελος Σταμάτης Ι» 2024 – Α΄ Γυμνασίου', 37: '16ος Ημαθιώτικος Μαθητικός Διαγωνισμός στα Μαθηματικά «Η ΥΠΑΤΙΑ» 2024', 38: 'Προκήρυξη 85ου Πανελλήνιου Μαθητικού Διαγωνισμού στα Μαθηματικά «Ο ΘΑΛΗΣ» 2024', 39: '🏅 Διαγωνισμοί: Πυθαγόρεια γωνία', 40: '🏅 Διαγωνισμοί: Ποιος είναι μεγαλύτερος, 2012^(9^(9^a)) ή 2013^(a^(a^9));', 41: '🏅 Διαγωνισμοί: Μετοχή που ανεβαίνει ή πέφτει κατά n% – ίδια τιμή δύο φορές;', 42: '🏅 Διαγωνισμοί: Απόσταση σημείων', 43: '🏅 Διαγωνισμοί: Τριάδες θετικών ακεραίων με δοσμένα ΕΚΠ', 44: '🏅 Διαγωνισμοί: Τελευταίο ψηφίο του 1⁵ + 2⁵ + … + 2011⁵', 45: '🏅 Διαγωνισμοί: Ακέραιες λύσεις της εξίσωσης x² + y = y²⁰²³', 46: 'Σημεία της έλλειψης', 47: 'Δύο ταυτότητες με διωνυμικούς συντελεστές στους θετικούς ακεραίους', 49: 'Βασικά μαθηματικά τεστ IQ για Β΄ και Γ΄ Λυκείου (λίστα 23 βίντεο)'}
D={0: 'Ζητείται το 2016ό δεκαδικό ψηφίο του αριθμού (45 + √2017)^2016, ένα κλασικό πρόβλημα με συζυγείς άρρητους.', 1: 'Για σχετικά πρώτους θετικούς ακεραίους a, b ζητούνται οι κοινοί πρώτοι παράγοντες εκφράσεων με το a^2017 + b^2017.', 2: 'Άθροισμα αντιστρόφων των αριθμών με ψηφία μόνο 1 ή 2: πλήθος n-ψήφιων στοιχείων, απόδειξη ότι S ≤ 3 και φράγματα.', 3: 'Μηχανή που προσθέτει 3 στους περιττούς και 5 στους άρτιους: ποια έξοδος προκύπτει από το 15 μετά από 53 χρήσεις;', 4: 'Πρόβλημα μέσων όρων σελίδων από τον διαγωνισμό «Ευκλείδης» 2020 Β΄ Λυκείου: πόσες σελίδες είχε το βιβλίο του Γιάννη;', 5: 'Σύνδεσμος προς το επίσημο αρχείο προβλημάτων, λύσεων και αποτελεσμάτων του Harvard-MIT Mathematics Tournament.', 6: 'Πρόβλημα Putnam: επαναλαμβανόμενα ολοκληρώματα του ln x και υπολογισμός του ορίου n!F_n(1)/ln n.', 7: 'Σύνδεσμος προς τη συλλογή του AoPS με θέματα και λύσεις των αμερικανικών διαγωνισμών AMC, AIME, USAMO και άλλων.', 8: 'Άθροισμα των τιμών μιας συνάρτησης με εμφωλευμένες απόλυτες τιμές για x από 1 έως 55, από το HMMT.', 9: 'Συλλογή σε PDF με τα θέματα Μαθηματικών των ιταλικών εξετάσεων Esame di Stato του Liceo Scientifico, 1999–2024.', 10: 'Ένθετη τετραγωνική ρίζα γράφεται στη μορφή a·cos(π/b): ζητούνται οι θετικοί ακέραιοι a και b.', 11: 'Να αποδειχθεί ότι σε τρίγωνο χωρίς ορθή γωνία ισχύει sinA/tanB + sinB/tanC + sinC/tanA ≥ 3/2.', 12: 'Αφίσα του 7ου Διαγωνισμού Μαθηματικών Ικανοτήτων «Πυθαγόρας» της ΕΜΕ, το Σάββατο 15 Μαρτίου 2025.', 13: 'Πρόβλημα Putnam 1989: αν 11z^10 + 10iz^9 + 10iz = 11, να αποδειχθεί ότι ο μιγαδικός z έχει μέτρο 1.', 14: 'Παρουσίαση του διαγωνισμού Putnam: ιστορία, διεξαγωγή, δώδεκα προβλήματα των 10 μονάδων και βαθμολογία ομάδων.', 15: 'Τοίχος με μπλε και πράσινα τμήματα από 1 έως 14: ποια σχέση συνδέει το άθροισμα A των μπλε με το B των πράσινων;', 16: 'Το βιβλίο The Contest Problem Book του MAA σε PDF, με προβλήματα και λύσεις από τους ετήσιους σχολικούς διαγωνισμούς.', 17: 'Θέματα και λύσεις της Α΄ Γυμνασίου από τον 16ο Ημαθιώτικο Μαθητικό Διαγωνισμό «Κ. Καραθεοδωρή» 2025 σε αρχείο PDF.', 18: 'Τα θέματα του 85ου Πανελλήνιου διαγωνισμού «Ευκλείδης» 2025 σε PDF και σύνδεσμος προς τις λύσεις στο mathematica.gr.', 19: 'Ανακοίνωση των επιτυχόντων του 85ου Πανελλήνιου Μαθητικού Διαγωνισμού «Ο Θαλής» της 8ης Νοεμβρίου 2024.', 20: 'Το βιβλίο The Contest Problem Book VIII του MAA με τα θέματα και τις λύσεις του AMC 10 της περιόδου 2000–2007.', 21: 'Να αποδειχθεί ότι σε κάθε τρίγωνο το άθροισμα sinA/tan(B/2) + sinB/tan(C/2) + sinC/tan(A/2) είναι τουλάχιστον 9/2.', 22: 'Ζητούνται όλα τα ζεύγη ακεραίων (a, b) που ικανοποιούν την εξίσωση a² + ab + b² = a²b².', 23: 'Ζητούνται οι φυσικοί αριθμοί x, y που ικανοποιούν την εξίσωση x⁵ = y⁵ + 10y³ + 20y + 1.', 24: 'Θέματα και λύσεις του επαρχιακού διαγωνισμού Μαθηματικών Α΄, Β΄ και Γ΄ Γυμνασίου της Κύπρου, Νοέμβριος 2024.', 25: 'Πρόβλημα AMC 8 2024: 15 ζευγάρια αθλητικά παπούτσια, κόκκινα και λευκά, ψηλά και χαμηλά· ποιο είναι το ελάχιστο κλάσμα κόκκινων ψηλών;', 26: 'Πρόβλημα AMC 8 2024 με γράμματα-ψηφία: αν 8·FLYFLY = BUGBUG με το μεγαλύτερο FLYFLY, πόσο είναι το άθροισμα FLY + BUG;', 27: 'Πρόβλημα με δύο βρύσες: η Α γεμίζει την πισίνα σε 30 ώρες, η Β αδειάζει το πάνω μέρος της· σε πόσες ώρες γεμίζει όταν ανοίξουν μαζί;', 28: 'Το βιβλίο The Contest Problem Book IX της MAA με τα θέματα του AMC 12 από το 2001 έως το 2007, σε αρχείο PDF.', 29: 'Συλλογή σε PDF με όλα τα προβλήματα του διαγωνισμού AMC 8 από το 1985 έως το 2024 μαζί με τις λύσεις τους από το AoPS.', 30: 'Συλλογή σε PDF με θέματα του διεθνούς διαγωνισμού Math Kangaroo από το 2003 έως το 2023, με σύνδεσμο για άνοιγμα σε νέα καρτέλα.', 31: 'Θέμα Θαλή Β΄ Γυμνασίου: μοιράζουμε 200 αυγά σε καλάθια με διαφορετικό πλήθος αυγών το καθένα· πόσα καλάθια το πολύ;', 32: 'Συλλογή σε PDF με θέματα τοπικών μαθηματικών διαγωνισμών της ΕΜΕ για την Α΄ Γυμνασίου από το 2011 έως το 2018.', 33: 'Τα τρία θέματα του συμπληρωματικού διαγωνισμού «Θαλής» 2022 της Α΄ Λυκείου για Χίο και Καστοριά: εξίσωση, τραπέζιο και ακέραιο κλάσμα.', 34: 'Τα τρία θέματα του συμπληρωματικού διαγωνισμού «Θαλής» 2022 της Β΄ Λυκείου για Χίο και Καστοριά: παράσταση, ισοσκελές τρίγωνο, κλάσμα.', 35: 'Μετά την 30/11/2023 βρείτε τις δύο επόμενες ημερομηνίες όπου τέσσερα ψηφία εμφανίζονται ακριβώς δύο φορές, και τι ημέρα είναι.', 36: 'Τα θέματα του Βοιωτικού Μαθητικού Διαγωνισμού στα Μαθηματικά «Ευάγγελος Σταμάτης Ι» 2024 για την Α΄ Γυμνασίου, σε αρχείο PDF.', 37: 'Τα θέματα του 16ου Ημαθιώτικου Μαθητικού Διαγωνισμού «Η Υπατία» 2024 για την Α΄ Γυμνασίου, με σύνδεσμο προς τις λύσεις.', 38: 'Η προκήρυξη της ΕΜΕ για τον 85ο Πανελλήνιο Μαθητικό Διαγωνισμό στα Μαθηματικά «Ο Θαλής» 2024, σε αρχείο PDF.', 39: 'Πρόβλημα για ορθογώνια τρίγωνα με ακέραιες πλευρές και τη γωνία των διαμέσων προς τις κάθετες πλευρές· ζητείται το F(45000, 10^10).', 40: 'Με a = 123456789, ποιος αριθμός είναι μεγαλύτερος: το 2012 υψωμένο στο 9^(9^a) ή το 2013 υψωμένο στο a^(a^9);', 41: 'Η τιμή μιας μετοχής κάθε μέρα αυξάνεται ή μειώνεται κατά n%. Μπορεί για κάποιο ακέραιο n να πάρει την ίδια τιμή δύο φορές;', 42: 'Κανονικό εξάγωνο πλευράς 2 μέσα σε παραβολή, με κορυφές στον άξονα x και στην παραβολή· βρείτε την απόσταση των σημείων τομής με τον άξονα.', 43: 'Βρείτε τις τριάδες θετικών ακεραίων (a, b, c) με ΕΚΠ(a, b) = 1000, ΕΚΠ(b, c) = 2000 και ΕΚΠ(a, c) = 2000.', 44: 'Βρείτε το τελευταίο ψηφίο του αθροίσματος A = 1^5 + 2^5 + 3^5 + … + 2011^5.', 45: 'Λύστε στο σύνολο των ακεραίων την εξίσωση x^2 + y = y^2023, δηλαδή βρείτε όλα τα ακέραια ζεύγη (x, y).', 46: 'Βρείτε όλα τα ζεύγη μη αρνητικών ακεραίων (x, y) που ικανοποιούν την εξίσωση της έλλειψης 10x² − 6xy + 4x + y² = 621.', 47: 'Αποδείξτε δύο ταυτότητες με εναλλασσόμενα αθροίσματα διωνυμικών συντελεστών για κάθε θετικό ακέραιο n.', 48: 'Σύγκριση δύο τεράστιων δυνάμεων: ποιος αριθμός είναι μεγαλύτερος, το 2^3100 ή το 3^2100;', 49: 'Λίστα με 23 βίντεο στο YouTube με βασικά μαθηματικά τεστ IQ για μαθητές Β΄ και Γ΄ Λυκείου (Grade 11 & 12).'}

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
