"""md7: Μαθηματικοί διαγωνισμοί 12/2023–3/2024."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={2: 'Διπλότυπο της b163 «Ο μικρότερος αριθμός διαγωνιζομένων» (ίδιος γρίφος· η b163 έχει υπόδειξη και απάντηση· η md7#2 τον παρουσιάζει ως ανύπαρκτο διαγωνισμό «EISATOPON»)', 26: 'Νεκρό περιεχόμενο: και τα 19 αρχεία Google Drive του περιοδικού In The World Of Mathematics δίνουν 404', 46: 'Νεκρό περιεχόμενο: το μοναδικό βίντεο YouTube (διάλεξη) είναι πλέον ιδιωτικό', 31: 'Διπλότυπο της md1 «Romanian Master of Mathematics – UK participation and PDF archive»', 41: 'Διπλότυπο της mo3 «Baltic Way Mathematical Contests | Problems with Solutions»'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md7_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md7_img.json')).items()}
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
TITLE={0: 'Problem of the Week: Τα γενέθλια της Αλίκης και ο Λευκός Λαγός', 1: '17 διαδοχικοί θετικοί ακέραιοι με άθροισμα 2023: Ποιος είναι ο μικρότερος;', 3: 'Problems of KöMaL Contest from Year 2021/2022', 4: '«Χτίζω, χτίζεις, χτίζει»: Τι ποσοστό των επισκεπτών άρεσε το πρώτο μέρος;', 5: 'Μονοπάτι μυρμηγκιού', 6: 'Problem of the Week: Η σύνταξη της γιαγιάς και η μεγάλη έξοδος του Σαββάτου', 7: '🏅 Καγκουρό 2019: Με πόσους τρόπους στρώνεται το πάτωμα με πλακάκια σχήματος L;', 8: '🏅 Πηλίκο υψών: δύο κυλινδρικά κεριά διαφορετικού ύψους και διαφορετικού πάχους', 9: '🏅 Καγκουρό 2019: Πού μπορεί να βρεθεί το μυρμήγκι μετά από 1000 μετακινήσεις;', 10: 'Ο Άρης, ο Ηρακλής και ο Θησέας', 11: '🏅 Καγκουρό 2019: Τρεις τροχαλίες – πόσο ανεβαίνει το άκρο Q;', 12: '🏅 Τρεις πενταψήφιοι: Έχουμε τρία κομμάτια χαρτί', 13: 'Problem of the Week: Πόσα κορίτσια τουλάχιστον είναι δεξιόχειρες;', 14: 'Ύλη προετοιμασίας μαθητών Β΄ Γυμνασίου για τους διαγωνισμούς της ΕΜΕ', 15: '🏅 Διαγωνισμοί: Ποια είναι η γραφική παράσταση της (x+y)² = x² + xy + y²;', 16: '🏅 6ος Διαγωνισμός Μαθηματικών Ικανοτήτων ΠΥΘΑΓΟΡΑΣ, Σάββατο 9-3-2024', 17: '🏅 Διαγωνισμοί: Πόσοι αριθμοί είναι ταυτόχρονα της μορφής 3k+2 και 5k+1;', 18: '🏅 AIME 2024: Η πρωινή βόλτα της Άννας και ο χρόνος στο καφέ', 19: 'Problems of KöMaL Contest from Year 2018/2019', 20: 'Προετοιμασία για Ολυμπιάδα: Ακέραιο μέρος αθροίσματος ριζών ίσο με 2024', 21: 'Problems of KöMaL Contest from Year 2017/2018', 22: 'Problems of KöMaL Contest from Year 2016/2017', 23: 'Problems of KöMaL Contest from Year 2015/2016', 24: 'Problems of KöMaL Contest from Year 2014/2015', 25: 'Problems of KöMaL Contest from Year 2013/2014', 27: 'UKMT Πρόβλημα της εβδομάδας 55: Το κουνέλι στο κινητό μαντρί', 28: 'Επιτυχόντες του Μαθηματικού Διαγωνισμού «Ευκλείδης» 2024 - ΟΛΑ ΤΑ ΟΝΟΜΑΤΑ', 29: 'Ο μικρότερος αριθμός με ψηφία 0 και 1 που διαιρείται με το 1·2·3·4·5·6', 30: '🏅 Διαγωνισμοί: Διψήφιοι αριθμοί και άθροισμα ψηφίων', 32: 'Ελληνική Μαθηματική Εταιρεία: Θέματα και Λύσεις του μαθηματικού διαγωνισμού «Ευκλείδης» 2023 - 2024', 33: 'Problems of KöMaL Contest from Year 2012/2013', 34: '🧮 Άλγεβρα: Σύστημα με τέλεια τετράγωνα στους ακεραίους', 35: 'Problems of KöMaL Contest from Year 2010/2011', 36: '🏅 Διαγωνισμοί: 2017 μήλα και μέσα βάρη', 37: 'Mathematical Reflections - Issue 3 [2023]: Junior Problems', 38: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ', 39: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ', 40: 'Problems of the Miklós Schweitzer Memorial Competition (1987 - 2023)', 42: '🏅 Διαγωνισμοί: Αριθμοί Mathgov', 43: '🏅 Διαγωνισμοί: Εναλλασσόμενο άθροισμα τιμών μιας συνάρτησης ψηφίων', 44: 'Nordic Mathematical Contest (NMC) - PROBLEMS AND SOLUTIONS (1987–2011)', 45: '🏅 Βάζο με καραμέλες: Ένα βάζο περιέχει κόκκινες, μπλε και κίτρινες καραμέλες', 47: '🏅 Κυπριακή Μαθηματική Εταιρεία: Θέματα και λύσεις Παγκύπριων Διαγωνισμών 2023-2024', 48: 'Κυπριακή Μαθηματική Εταιρεία: «Μαθηματική Σκυταλοδρομία 2024» για Γυμνάσια', 49: '🏅 Caltech Harvey Mudd Math Competition (CHMMC): Past Years Problems 2010 - 2022'}
D={0: 'Πρόβλημα της εβδομάδας από το Senior Mathematical Challenge 1999: ποια μέρα έχει γενέθλια η Αλίκη, σύμφωνα με τα λόγια του Λευκού Λαγού;', 1: 'Ο Βενέτης γράφει 17 διαδοχικούς θετικούς ακέραιους με άθροισμα 2023. Ζητείται ο μικρότερος από αυτούς.', 2: 'Διαγωνισμός τριών γύρων με ποσοστά επιτυχίας 14%, 25% και 8%: ποιος είναι ο ελάχιστος αριθμός διαγωνιζομένων και πόσοι νικητές;', 3: 'Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2021/2022 (Σεπτέμβριος–Μάιος).', 4: 'Από ερωτηματολόγιο σε έκθεση δύο τμημάτων, με γνωστά ποσοστά προτιμήσεων, βρίσκουμε τι ποσοστό των επισκεπτών άρεσε το πρώτο μέρος.', 5: 'Μυρμήγκι πηγαίνει από το (0,0) στο (20,24) με βήματα δεξιά ή πάνω. Αν οι τετμημένες έχουν άθροισμα 271, ποιο είναι το άθροισμα των τεταγμένων;', 6: 'Πρόβλημα της εβδομάδας από το Junior Mathematical Challenge 2004: τι μέρος της σύνταξης μένει στη γιαγιά για το Σάββατο;', 7: 'Πρόβλημα Καγκουρό: με πόσους διαφορετικούς τρόπους καλύπτεται ένα πάτωμα με πλακάκια σχήματος L;', 8: 'Δύο κεριά λιώνουν σε 6 και 8 ώρες και μετά από 3 ώρες έχουν ίδιο ύψος. Ζητείται ο λόγος των αρχικών υψών τους.', 9: 'Μυρμήγκι κινείται μέσα από σωλήνες ανάμεσα σε 8 κύβους. Σε ποιον κύβο μπορεί να βρίσκεται μετά από 1000 μετακινήσεις;', 10: 'Γρίφος λογικής με τον Άρη, τον Ηρακλή και τον Θησέα: ποιος φοράει χλαμύδα σήμερα, αφού ο Ηρακλής δεν φοράει;', 11: 'Σύστημα τριών τροχαλιών με κατακόρυφα σχοινιά: αν τραβήξουμε το άκρο P 24 cm προς τα κάτω, πόσο ανεβαίνει το άκρο Q;', 12: 'Τρεις πενταψήφιοι αριθμοί σε επικαλυπτόμενα χαρτιά έχουν άθροισμα 87283. Ποια είναι τα τέσσερα σκεπασμένα ψηφία;', 13: 'Πρόβλημα της εβδομάδας από το Senior Mathematical Challenge 1998: ελάχιστος αριθμός δεξιόχειρων κοριτσιών σε τάξη 30 μαθητών.', 14: 'Φυλλάδιο του Παραρτήματος Αχαΐας της ΕΜΕ με την ύλη της Α΄ Γυμνασίου, για την προετοιμασία των μαθητών της Β΄ Γυμνασίου στον «Θαλή».', 15: 'Ερώτηση πολλαπλής επιλογής: ποια είναι η σωστή περιγραφή της γραφικής παράστασης της εξίσωσης (x+y)² = x² + xy + y²;', 16: 'Ανακοίνωση για τον 6ο Διαγωνισμό Μαθηματικών Ικανοτήτων «ΠΥΘΑΓΟΡΑΣ» της ΕΜΕ, Σάββατο 9-3-2024, για μαθητές Β΄ Δημοτικού έως Γ΄ Γυμνασίου.', 17: 'Δίνονται δύο σύνολα αριθμών της μορφής 3k+2 και 5k+1 με k ≤ 668. Πόσα στοιχεία έχει η τομή τους;', 18: 'Πρόβλημα από το AIME 2024: η Άννα περπατά 9 km με δύο ταχύτητες. Πόσο θα κρατήσει η βόλτα με ταχύτητα s+1/2;', 19: 'Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2018/2019 (Σεπτέμβριος–Μάιος).', 20: 'Άσκηση προετοιμασίας για Ολυμπιάδα: για ποιο n το ακέραιο μέρος του αθροίσματος ριζών √2 + ∛(3/2) + … ισούται με 2024;', 21: 'Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών, Φυσικής και Πληροφορικής του περιοδικού KöMaL για τη σχολική χρονιά 2017/2018.', 22: 'Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2016/2017 (Σεπτέμβριος–Μάιος).', 23: 'Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2015/2016 (Σεπτέμβριος–Μάιος).', 24: 'Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2014/2015 (Σεπτέμβριος–Μάιος).', 25: 'Σύνδεσμοι στα μηνιαία προβλήματα Μαθηματικών, Φυσικής και Πληροφορικής του περιοδικού KöMaL για τη σχολική χρονιά 2013/2014.', 26: 'Σύνδεσμοι για λήψη των προβλημάτων του περιοδικού In The World Of Mathematics, τόμοι 2001–2016, και συλλογών σε PDF.', 27: 'Πρόβλημα της εβδομάδας 55 της UKMT: ένα κουνέλι σε μετακινούμενο μαντρί 3×2 μέτρων· πόσο γρασίδι μπορεί να φάει;', 28: 'Σύνδεσμοι στους πίνακες επιτυχόντων του μαθηματικού διαγωνισμού «Ευκλείδης» 2024 της ΕΜΕ, από Β΄ Γυμνασίου έως Γ΄ Λυκείου.', 29: 'Βρείτε τον μικρότερο αριθμό με ψηφία μόνο 0 και 1 που διαιρείται με το γινόμενο των έξι μικρότερων θετικών ακεραίων.', 30: 'Βρείτε όλους τους διψήφιους αριθμούς που, διαιρούμενοι με το άθροισμα των ψηφίων τους, δίνουν το ένα τρίτο αυτού του αθροίσματος.', 31: 'Αρχείο θεμάτων του διεθνούς διαγωνισμού Romanian Master of Mathematics από το 2008 έως το 2024, μέσω της σελίδας της UKMT.', 32: 'Τα θέματα και οι ενδεικτικές λύσεις του 84ου Πανελλήνιου Μαθητικού Διαγωνισμού «Ο Ευκλείδης» της ΕΜΕ (20 Ιανουαρίου 2024).', 33: 'Σύνδεσμοι στα μηνιαία προβλήματα Μαθηματικών, Φυσικής και Πληροφορικής του περιοδικού KöMaL για τη σχολική χρονιά 2012/2013.', 34: 'Να λυθεί στους ακεραίους το σύστημα 3a⁴+2b³=c² και 3a⁶+b⁵=d², όπου και τα δύο αθροίσματα πρέπει να είναι τέλεια τετράγωνα.', 35: 'Σύνδεσμοι στα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2010/2011.', 36: 'Αγρότης μάζεψε 2017 μήλα με μέσο βάρος 100 g· από τα μέσα βάρη των βαρύτερων και ελαφρύτερων βρείτε πόσα ζυγίζουν ακριβώς 100 g.', 37: 'Η στήλη προβλημάτων του τεύχους 3 του 2023 του περιοδικού Mathematical Reflections, μαζί με τις λύσεις του προηγούμενου τεύχους.', 38: 'Το 39ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: εκθετική εξίσωση, παραλληλόγραμμο, διαιρέτες και ψηφία δεκαεξαψήφιου αριθμού.', 39: 'Το 37ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: πρώτοι και τέλεια τετράγωνα, διαμέριση συνόλου, ακρότατα παράστασης.', 40: 'Αρχείο με τα προβλήματα του πανεπιστημιακού διαγωνισμού Miklós Schweitzer της Ουγγαρίας από το 1987 έως το 2023.', 41: 'Σύνδεσμος στην επίσημη σελίδα με τα θέματα και τις λύσεις όλων των διαγωνισμών Baltic Way και στο φόρουμ του AoPS.', 42: 'Ένα τέλειο τετράγωνο N λέγεται αριθμός Mathgov αν N=(b−a)(c−a)(c−b)=ab+ac+bc για κάποια a<b<c· ποιος είναι ο μικρότερος;', 43: 'Η F στέλνει τον abcd στον a⁴+b³+c²+d· υπολογίστε το εναλλασσόμενο άθροισμα F(2024)−F(2023)+…−F(2001).', 44: 'Τα προβλήματα και οι λύσεις του Nordic Mathematical Contest από το 1987 έως το 2011, σε ένα PDF, και η επίσημη σελίδα.', 45: 'Ένα βάζο έχει 14% περισσότερες κίτρινες και 14% λιγότερες κόκκινες καραμέλες από τις μπλε· τι ποσοστό είναι κίτρινες;', 46: 'Βίντεο διάλεξης με θέμα «Strategies and Tactics» για στρατηγικές και τακτικές επίλυσης προβλημάτων μαθηματικών διαγωνισμών.', 47: 'Θέματα και λύσεις των Παγκύπριων Μαθηματικών Διαγωνισμών 2023-2024 της Κυπριακής Μαθηματικής Εταιρείας, από Δημοτικό έως Λύκειο.', 48: 'Η ΚΥΜΕ ανακοινώνει τη «Μαθηματική Σκυταλοδρομία 2024» για ομάδες Γυμνασίων, στις 31 Ιανουαρίου 2024, με αίτηση ως τις 19 Ιανουαρίου.', 49: 'Θέματα και λύσεις του Caltech Harvey Mudd Math Competition 2021-22 και σύνδεσμος στο αρχείο προηγούμενων ετών από το 2010.'}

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
