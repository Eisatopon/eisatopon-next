"""md5: Μαθηματικοί διαγωνισμοί 7/2024–10/2024."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={31: 'Διπλότυπο της b38 «Κυκλικές τροχιές: Πόσες φορές διασταυρώνονται τα τρένα;»', 41: 'Διπλότυπο της b290 «Ποιος είναι μεγαλύτερος: το 8888 στη 9999 ή το 9999 στη 8888»', 32: 'Νεκρό περιεχόμενο: και οι 39 σύνδεσμοι του St. Cloud State δίνουν 404· η επίσημη σελίδα γράφει «Contest exams are available upon request»'}
DRAFT={8: 'Η εξίσωση x^(y^z)+y^(z^x)+z^(x^y)=1994^1994·xyz δεν έχει πηγή ούτε απάντηση και δεν επιλύθηκε υπολογιστικά', 17: 'Η εικόνα γράφει 0 ≤ a ≤ 1, ενώ το επίσημο Putnam 2018 B1 έχει 0 ≤ a ≤ 2 (με a ≤ 1 το πρόβλημα είναι αδύνατο) — χρειάζεται νέα εικόνα', 28: 'Το (β) είναι κακώς τεθειμένο (ο λόγος είναι ακέραιος μόνο για 111)· δεν βρέθηκε πηγή', 43: 'Η εικόνα δεν δίνει πλήρη εκφώνηση και ο συμβολισμός είναι αλλοιωμένος· δεν βρέθηκε το επίσημο CSAT 2008 Q13', 46: 'Η ακολουθία δεν ορίζεται πουθενά και η εικόνα έχει λάθος (a_{n+1} δύο φορές)'}
DELS=dict(SKIP)
EXTDEL={'5481613285806729931': 'e2 Διπλότυπο της md5#5 (η εξίσωση m^n=n^m στους θετικούς ακεραίους)', '4109375634805417058': 'a25 Διπλότυπο της md5#47 (√4444488889)', '8110302649742037644': 'mo11 Χειρότερο διπλότυπο της md5#42 (USAMTS: η mo11 έχει έτη 10–22, η md5#42 έτη 10–34)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md5_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md5_img.json')).items()}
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
TITLE={0: '🧮 Άλγεβρα: lim(n→∞) bₙ=?', 1: 'Le Kangourou des Mathématiques', 2: '🏅 Διαγωνισμοί: Είναι το 1+√2 άθροισμα δύο τετραγώνων της μορφής (x+y√2)²;', 3: 'Grade 7 & 8 - Basic IQ Mathematics (234 video)', 4: 'Πίτσα και φέτες πορτοκαλιού: Πόσο ζυγίζει η πίτσα; (AMC 12A 2023)', 5: 'Η εξίσωση m^n = n^m στους θετικούς ακεραίους', 6: 'University of North Georgia (UNG) Math Tournament 2004–2023: Θέματα και λύσεις', 7: 'Putnam 2016 A1: Ο μικρότερος j ώστε η p^(j)(k) να διαιρείται με το 2016', 9: 'Ισορροπημένο και έκκεντρο σύνολο σημείων (IMO 2015)', 10: 'Αναδιάταξη σχημάτων', 11: 'Συγκλίνει ή αποκλίνει;', 12: 'Παντρεμένοι και ανύπαντροι', 13: '🧮 Άλγεβρα: tan²x+2tan²y=?', 14: '🏅 Διαγωνισμοί: Ρυθμός εργασίας', 15: 'Πύραυλοι εν κινήσει', 16: 'Θεατρική παράσταση', 18: 'Παγκόσμιο ρεκόρ το 2050', 19: 'Championnat de France des Jeux Mathématiques et Logiques: Les archives de tous les championnats', 20: 'Auckland Mathematical Association (AMA) | Mathex Contest - Questions and Answers (2007 - 2023)', 21: '🏅 Διαγωνισμοί: (1+2007⁴+2008⁴)/(1+2007²+2008²) χωρίς αριθμομηχανή', 22: 'Πιθανότητα διαφοράς', 23: '🏅 Προσφορά εργασίας: Σε έναν μαθητή προσφέρονται δύο διαφορετικές δουλειές μετά το σχολείο', 24: '🏅 Διαγωνισμοί: √STARS =SAT', 25: 'Δύο γεωμετρικές πρόοδοι', 26: 'ΕΚΠΑ: Τέσσερις φοιτητές του Τμήματος Μαθηματικών απέσπασαν υψηλές διακρίσεις σε διεθνή διαγωνισμό', 27: 'UNM-PNM Statewide High School Mathematics Contest 2003-2024 | Problems and Solutions', 29: 'Τελευταίο ψηφίο ενός αθροίσματος πύργων δυνάμεων', 30: 'Δεκαψήφιοι αριθμοί', 33: 'Εταιρεία υποκαμίσων', 34: '🏅 Διαγωνισμοί: Άθροισμα M + N', 35: '🏅 Διαγωνισμοί: Άθροισμα ψηφίων του 10²⁰²³ − 20 × 23', 36: '🏅 Διαγωνισμοί: 2021 ακέραιοι με γινόμενο το διπλάσιο του αθροίσματός τους', 37: '🏅 Διαγωνισμοί: Άθροισμα γινομένων αντίστοιχων ψηφίων δύο αριθμών 2024 ψηφίων', 38: 'International Mathematics Competition for University Students 2024 - Problems and Solutions', 39: 'Δέκα ομόκεντροι κύκλοι', 40: 'Snow College Math Contest - Previous Tests (2003 - 2024)', 42: 'USA Mathematical Talent Search (USAMTS) - Past Problems', 44: 'CEMC University of Waterloo - Past Contests and Solutions (1998 - 2024)', 45: 'University of South Carolina: Θέματα μαθηματικών διαγωνισμών Λυκείου (2013–2023)', 47: '🏅 Διαγωνισμοί: √4444488889=?', 48: 'UK Maths Trust: Junior, Intermediate and Senior Competitions', 49: '🏅 Canguro Matemático - Problemas años anteriores 2017 - 2024'}
D={0: 'Ακολουθία με a₁=1 και a_{n+1}=1/(a₁+…+a_n)−√2: ζητείται το όριο του αθροίσματος b_n=a₁+…+a_n.', 1: 'Ανακοίνωση του γαλλικού διαγωνισμού Kangourou des Mathématiques με συνδέσμους για τα αποτελέσματα και τα θέματα του 2024.', 2: 'Υπάρχουν ρητοί x, y, z, t ώστε το 1+√2 να γράφεται ως (x+y√2)²+(z+t√2)²; Ένα πρόβλημα ύπαρξης από διαγωνισμό.', 3: 'Λίστα YouTube με βίντεο «Grade 7 & 8 – Basic IQ Mathematics» με μαθηματικά προβλήματα λογικής για μαθητές.', 4: 'Πρόβλημα 2 του AMC 12A 2023: από τη σύγκριση βαρών με πίτσα και φέτες πορτοκαλιού βρίσκουμε το βάρος μιας πίτσας.', 5: 'Να λυθεί στους θετικούς ακεραίους η εκθετική εξίσωση m^n = n^m, ένα κλασικό πρόβλημα διαγωνισμών.', 6: 'Αρχείο με θέματα και λύσεις του Math Tournament του University of North Georgia (2004–2023), σε μορφή PDF.', 7: 'Putnam 2016 A1: ο μικρότερος j ώστε η j-οστή παράγωγος κάθε ακέραιου πολυωνύμου σε ακέραιο να διαιρείται με το 2016.', 8: 'Να βρεθούν φυσικοί x, y, z που ικανοποιούν την εκθετική εξίσωση x^(y^z)+y^(z^x)+z^(x^y)=1994^1994·xyz.', 9: 'Ισορροπημένα και έκκεντρα πεπερασμένα σύνολα σημείων του επιπέδου: ύπαρξη για κάθε n και για ποια n ισχύουν και τα δύο.', 10: 'OTIS Mock AIME 2024: ισόπλευρο τρίγωνο κόβεται σε έξι κομμάτια που σχηματίζουν τρίγωνο με εξαγωνική οπή· βρείτε το x.', 11: 'Putnam 1942: συγκλίνει ή αποκλίνει η σειρά Σ n!·k^n/(n+1)^n για k=19/7; Μια λεπτή εφαρμογή του κριτηρίου λόγου.', 12: 'Τα 2/5 των ανδρών είναι παντρεμένοι με τα 3/4 των γυναικών: πόσοι άνδρες και πόσες γυναίκες ζουν στο συγκρότημα;', 13: 'Αν 2sinx·siny+3cosy+6cosx·siny=7, να υπολογιστεί το άθροισμα tan²x+2tan²y.', 14: 'Ομάδα επεξεργάζεται 1250 αντικείμενα σε 10 ώρες και δέχεται 165 επιπλέον: κατά τι ποσοστό πρέπει να αυξήσει τον ρυθμό;', 15: 'Τέσσερις πύραυλοι στις κορυφές τετραγώνου κυνηγούν ο ένας τον άλλο: πότε συναντώνται; Και για τρίγωνο και εξάγωνο.', 16: 'Δύο γεμάτες παραστάσεις με διαφορετικό ποσοστό παιδιών και κοινούς θεατές: πόσες θέσεις έχει το θέατρο;', 17: 'Putnam 2018 B1: για ποια διανύσματα v το σύνολο P χωρίς το v διαμερίζεται σε δύο ισοπληθή σύνολα με ίσο άθροισμα;', 18: 'Με γραμμική προέκταση δύο παγκόσμιων ρεκόρ μαραθωνίου (1988, 2018) εκτιμάται ο χρόνος του ρεκόρ το 2050.', 19: 'Σύνδεσμος προς τα αρχεία του Championnat des Jeux Mathématiques et Logiques της FFJM με θέματα και λύσεις.', 20: 'Φάκελος Google Drive με θέματα και απαντήσεις του διαγωνισμού Mathex της Auckland Mathematical Association (2007–2023).', 21: 'Υπολογισμός χωρίς αριθμομηχανή του κλάσματος (1⁴+2007⁴+2008⁴)/(1²+2007²+2008²) με μια έξυπνη ταυτότητα.', 22: 'Δύο αριθμοί επιλέγονται τυχαία από το (0,1): ποια η πιθανότητα η διαφορά τους να είναι το πολύ 1/2;', 23: 'Σταθερή αμοιβή 10 την ώρα ή 100 την πρώτη ώρα με υποδιπλασιασμό: για πόσες ώρες συμφέρει η δεύτερη δουλειά;', 24: 'Κρυπτάριθμος √STARS = SAT: να βρεθούν τα διαφορετικά ψηφία A, R, S, T από το 1 έως το 9.', 25: 'Δύο γεωμετρικές πρόοδοι με κοινούς όρους x και y: να υπολογιστεί το πηλίκο b₃a₁⁸/(a₂⁸b₁).', 26: 'Τέσσερις φοιτητές του Μαθηματικού του ΕΚΠΑ κέρδισαν τρία πρώτα βραβεία και ένα δεύτερο στον 31ο διεθνή φοιτητικό διαγωνισμό IMC 2024 στη Βουλγαρία.', 27: 'Θέματα και λύσεις των δύο γύρων του UNM-PNM Statewide High School Mathematics Contest του Νέου Μεξικού από το 2004 έως το 2024.', 28: 'Αν γράψουμε το 1 στο τέλος ενός πενταψήφιου αριθμού, παίρνουμε το τριπλάσιο από ό,τι αν το γράψουμε στην αρχή. Ποιος είναι ο αριθμός;', 29: 'Να βρεθεί το τελευταίο ψηφίο του αθροίσματος 1^(2^(3^4)) + 2^(3^(4^1)) + 3^(4^(1^2)) + 4^(1^(2^3)).', 30: 'Πόσοι δεκαψήφιοι αριθμοί με διαφορετικά ψηφία έχουν τα συμμετρικά ζεύγη ψηφίων τους με άθροισμα 9;', 31: 'Δύο τρένα κινούνται αντίθετα σε ομόκεντρους κύκλους ακτίνας 12 και 10 km. Πόσες φορές συναντιούνται μέσα σε 4 ώρες;', 32: 'Αρχείο θεμάτων του St. Cloud State Mathematics Contest για τις τάξεις 7–12, από το 2009 έως το 2024.', 33: 'Πωλήσεις πουκαμίσων με μείωση 15% και αύξηση 15%: πόσα πρέπει να πουληθούν το 2024 για αύξηση 30% σε σχέση με το 2021;', 34: 'Να βρεθεί το M + N, αν 4⁴·21²¹·M^M·N^N = 3³·7⁷·14¹⁴·18¹⁸ με M, N ακέραιους.', 35: 'Να βρεθεί το άθροισμα των ψηφίων του αριθμού 10²⁰²³ − 20 × 23.', 36: 'Το γινόμενο 2021 θετικών ακεραίων ισούται με το διπλάσιο του αθροίσματός τους. Ποια είναι η μεγαλύτερη δυνατή τιμή ενός από αυτούς;', 37: 'Μια πράξη ♣ αθροίζει τα γινόμενα των αντίστοιχων ψηφίων δύο αριθμών. Να υπολογιστεί για τους 2024ψήφιους 123123… και 12341234…', 38: 'Τα δέκα προβλήματα και οι λύσεις του διεθνούς φοιτητικού διαγωνισμού IMC 2024, με συγχαρητήρια στους βραβευμένους φοιτητές του ΕΚΠΑ.', 39: 'Σε δέκα ομόκεντρους κύκλους με τους αριθμούς 1 έως 100 μπαίνουν 50 πρόσημα «πλην». Να δειχθεί ότι το άθροισμα είναι μηδέν.', 40: 'Θέματα και λύσεις του Snow College Math Contest για Senior και Junior Division, από το 2003 έως το 2024.', 41: 'Ποιος αριθμός είναι μεγαλύτερος, ο 8888⁹⁹⁹⁹ ή ο 9999⁸⁸⁸⁸; Μια κλασική σύγκριση τεράστιων δυνάμεων.', 42: 'Προβλήματα, λύσεις και κριτήρια βαθμολόγησης του USA Mathematical Talent Search (USAMTS) από το Year 10 έως το Year 34.', 43: 'Πρόβλημα 13 των κορεατικών εξετάσεων CSAT 2008: σημεία πάνω στην παραβολή y = x² και το όριο του lₙ/n.', 44: 'Θέματα, λύσεις και αποτελέσματα των διαγωνισμών Gauss, Pascal, Cayley, Fermat, Fryer, Galois, Hypatia, Euclid και CTMC του CEMC Waterloo.', 45: 'Θέματα των High School Math Contests του University of South Carolina, από τον 27ο (2013) έως τον 36ο διαγωνισμό (2023).', 46: 'Πρόβλημα 23 των κορεατικών εξετάσεων CSAT 2009: άθροισμα σειράς γινομένων όρων μιας ακολουθίας σε μορφή p/q.', 47: 'Να υπολογιστεί η τετραγωνική ρίζα του αριθμού 4444488889 χωρίς αριθμομηχανή.', 48: 'Σύνδεσμοι προς τους διαγωνισμούς Junior, Intermediate και Senior του UK Mathematics Trust (UKMT).', 49: 'Σύνδεσμος προς τα προβλήματα παλαιότερων ετών του Canguro Matemático της Αργεντινής, από το 2017 έως το 2024.'}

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
