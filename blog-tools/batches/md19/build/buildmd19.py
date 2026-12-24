"""md19: Μαθηματικοί διαγωνισμοί 6/2012–12/2012."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={1: 'Νεκροί σύνδεσμοι: 2/2 (hms.gr)', 2: 'Διπλότυπο της 2477980981487697003 (md18#0), με λάθος έτη στον τίτλο', 23: 'Διπλότυπο της 3457340392842054654 (a54#44)', 31: 'Διπλότυπο της 457880224151489685 (md17#3)', 32: 'Νεκροί σύνδεσμοι: 2/2 (operedidixe.gr)', 47: 'Νεκροί σύνδεσμοι: 8/8 (math.tamu.edu)'}
DRAFT={0: 'Λίστα ονομάτων μαθητών Πέλλας χωρίς πηγή', 37: 'Κομμένη εκφώνηση: το ερώτημα i) λέει μόνο «το λόγο»· δεν βρέθηκαν τα θέματα του 2000'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md19_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md19_img.json')).items()}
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
TITLE={3: '🏅 Κύβος 3x3x3: Πόσους μικρούς κύβους τέμνει το επίπεδο;', 4: '🏅 Είκοσι αριθμοί σε πίνακα 4x5 με κοινό διαιρέτη ανά δύο γειτονικούς', 5: '🏅 Μαθήματα προετοιμασίας για τη Μαθηματική Ολυμπιάδα SEEMOUS 2013', 6: '🏅 Η μικρότερη θετική ακέραια τιμή του κλάσματος KANGAROO/GAME', 7: '🏅 Formula 1: Με ποια σειρά τερμάτισαν οι τρεις οδηγοί;', 8: '🏅 Τέσσερα ταξίδια στη Σικελία: Ποιο ποσοστό πήγε σε όλα;', 9: 'Μέσοι βαθμοί στη Σλοβακία: πόσα είναι τα αγόρια και τα κορίτσια;', 10: '🏅 Δύο ηλικίες: δύναμη του 5 και δύναμη του 2', 11: '📐 Μέρος του όλου: Τι μέρος του τετραγώνου αντιπροσωπεύει η γραμμοσκιασμένη επιφάνεια;', 12: '🧮 Άλγεβρα: Βαθμός πολυωνύμου', 13: '🏅 Ακέραιες συντεταγμένες: Πόσα σημεία περιέχει το ευθύγραμμο τμήμα;', 14: '🏅 Ποιος από τους αριθμούς α, β, γ, δ είναι ο μεγαλύτερος;', 15: '🧮 Πολυώνυμο με ακέραιους συντελεστές χωρίς ρητή ρίζα (Putnam 1952)', 16: '🏅 Πέντε αριθμοί με μέσο όρο 18: Ποιος είναι ο νέος μέσος όρος;', 17: '🏅 Λόγοι ευθύγραμμων τμημάτων: Ποιος είναι ο λόγος ΑΓ προς ΓΔ;', 18: '🏅 Τετραψήφιος αριθμός μείον το άθροισμα των τετραγώνων των ψηφίων του', 19: '🧮 Γινόμενο πέντε συνημιτόνων ίσο με 1/32: Για ποιες τιμές του n;', 20: '🏅 Ημέρες της εβδομάδας και δίσεκτα έτη: Δύο προβλήματα', 21: '🏅 Δέκα τενίστες: Ίσα αθροίσματα τετραγώνων νικών και ηττών', 22: '🏅 63⁹ ή 33¹¹: Ποιος αριθμός είναι μεγαλύτερος;', 24: '🏅 Ελάχιστο του μέγιστου αθροίσματος τριών διαδοχικών από επτά αριθμούς', 25: '🏅 Διαγωνισμοί: Η 2011η μικρότερη λύση μιας τριγωνομετρικής εξίσωσης με λογαρίθμους', 26: '🧮 Άλγεβρα: Πολυώνυμο 4ου βαθμού με μέγιστο 3 – Πόσο είναι το P(5);', 27: '🏅 Διαγωνισμοί: Ο μικρότερος πρώτος αριθμός Tribonacci πάνω από το 100', 28: '🏅 Διαγωνισμοί: Τριψήφιος 5ab γραμμένος 99 φορές και πολλαπλάσιο του 91', 29: '🏅 Εξεταστικά κέντρα Μαθηματικού Διαγωνισμού "Θαλή" (Σάββατο 20-10-2012)', 30: '🔢 Θεωρία Αριθμών: Ακέραιες λύσεις της εξίσωσης x⁶ + 3x³ + 1 = y⁴', 33: '🏅 Διαγωνισμοί: Σφαίρα με εμβαδόν και όγκο τετραψήφια πολλαπλάσια του π', 34: '🏅 Διαγωνισμοί: Πόσα στυλό μπορεί να αγοράσει η Μάρθα με 31 €;', 35: '🏅 Διαγωνισμοί: Ποιο από τα δύο συνεχή κλάσματα είναι μεγαλύτερο;', 36: '🏅 Διαγωνισμοί: Το τετράγωνο του αθροίσματος των ψηφίων (AIME 1988)', 38: '📐 Ευκλείδης 1999, Γ΄ Γυμνασίου: Λόγος εμβαδών δύο τετραγώνων', 39: '🏅 Επίπεδο με 2 χρώματα: Δύο ομόχρωμα σημεία σε απόσταση 1', 40: '🏅 Διαγωνισμοί: Ισόπλευρο τρίγωνο και τετράγωνο με ίσες περιμέτρους', 41: '🧮 Άλγεβρα: Άθροισμα τιμών πολυωνύμου στις ρίζες μιας εξίσωσης (AIME II 2003)', 42: '🧮 Άλγεβρα: Κοινοί όροι δύο ακολουθιών τύπου Fibonacci', 43: '🏅 Διαγωνισμοί: Ποιον από τους επτά αριθμούς δεν χρησιμοποίησε ο Γιάννης;', 44: '🏅 Διαγωνισμοί: Χωρισμός των αριθμών 1 έως 12 σε ομάδες', 45: '🏅 Διαγωνισμοί: 36 καγκουρό με 3 χρώματα', 46: '🏅 Διαγωνισμοί: Ποταμός και παραπόταμοι – Τι κλάσμα του νερού φτάνει στο Β;', 48: '🏅 Άθροισμα τετραγώνων: Γινόμενο που γράφεται στη μορφή X² + Y²', 49: '🧮 Ανισότητες - 97η: Δύο ανισότητες με a² + b² + c² = 1'}
D={3: 'Ένα επίπεδο κάθετο στη διαγώνιο κύβου 3x3x3 περνά από το κέντρο του. Πόσους από τους 27 μικρούς κύβους τέμνει;', 4: 'Είκοσι διαφορετικοί θετικοί ακέραιοι σε πίνακα 4x5, με κοινό διαιρέτη κάθε δύο γειτονικών: ποια είναι η μικρότερη τιμή του μεγαλύτερου;', 5: 'Πρόγραμμα των μαθημάτων προετοιμασίας της ΕΜΕ για τη φοιτητική Μαθηματική Ολυμπιάδα SEEMOUS 2013, με ημερομηνίες και ομιλητές.', 6: 'Ποια είναι η μικρότερη θετική ακέραια τιμή του κλάσματος KANGAROO/GAME, όταν κάθε γράμμα αντιστοιχεί σε διαφορετικό μη μηδενικό ψηφίο;', 7: 'Τρεις οδηγοί της Formula 1 προσπερνούν ο ένας τον άλλον 9, 10 και 11 φορές. Με ποια σειρά τερμάτισαν; Πρόβλημα Καγκουρό 2011.', 8: 'Τέσσερα προαιρετικά ταξίδια στη Σικελία, με συμμετοχή 80% το καθένα: ποιο είναι το μικρότερο ποσοστό τουριστών που πήγαν και στα τέσσερα;', 9: 'Ο μέσος βαθμός της τάξης είναι 4, των αγοριών 3,6 και των κοριτσιών 4,2. Ποια είναι η σχέση του πλήθους αγοριών και κοριτσιών;', 10: 'Δύο διψήφιες ηλικίες, η μία δύναμη του 5 και η άλλη δύναμη του 2, με περιττό άθροισμα ψηφίων. Ποιο είναι το γινόμενο των ψηφίων τους;', 11: 'Τι μέρος του τετραγώνου καταλαμβάνει η γραμμοσκιασμένη επιφάνεια του σχήματος; Ένα πρόβλημα γεωμετρίας με εμβαδά.', 12: 'Μια μη σταθερή πολυωνυμική συνάρτηση παίρνει την τιμή 2012 για x = -4, -2, 1 και 3. Ποιος είναι ο μικρότερος δυνατός βαθμός της;', 13: 'Πόσα άλλα σημεία με ακέραιες συντεταγμένες περιέχει το ευθύγραμμο τμήμα με άκρα τα σημεία Α(3, 17) και Β(48, 281);', 14: 'Αν α - 1 = β + 2 = γ - 3 = δ + 4, ποιος από τους αριθμούς α, β, γ, δ είναι ο μεγαλύτερος;', 15: 'Πολυώνυμο με ακέραιους συντελεστές έχει περιττούς τους αριθμούς aₙ, a₀ και f(1). Να αποδειχθεί ότι δεν έχει ρητή ρίζα (Putnam 1952).', 16: 'Ο μέσος όρος πέντε αριθμών είναι 18. Ποιος γίνεται ο μέσος όρος, αν τους αυξήσουμε κατά 1, 2, 3, 4 και 5 αντίστοιχα;', 17: 'Δίνονται οι λόγοι ΑΒ:ΒΓ = 1:3 και ΒΓ:ΓΔ = 5:8 διαδοχικών ευθύγραμμων τμημάτων. Ποιος είναι ο λόγος ΑΓ:ΓΔ;', 18: 'Από τετραψήφιο αριθμό αφαιρούμε το άθροισμα των τετραγώνων των ψηφίων του. Ποια είναι η μεγαλύτερη και ποια η μικρότερη τιμή της διαφοράς;', 19: 'Να βρεθεί το άθροισμα των θετικών ακεραίων n για τους οποίους ένα γινόμενο πέντε συνημιτόνων ισούται με 1/32. Math Prize for Girls 2012.', 20: 'Δύο προβλήματα με ημέρες της εβδομάδας και δίσεκτα έτη, από τη Μαθηματική Σκυταλοδρομία της Κύπρου του 2011.', 21: 'Δέκα τενίστες παίζουν όλοι με όλους. Να αποδειχθεί ότι τα τετράγωνα των νικών και των ηττών τους έχουν το ίδιο άθροισμα.', 22: 'Ποιος από τους αριθμούς 63⁹ και 33¹¹ είναι μεγαλύτερος; Ένα πρόβλημα σύγκρισης δυνάμεων.', 24: 'Επτά μη αρνητικοί αριθμοί έχουν άθροισμα 1. Ποιο είναι το ελάχιστο του μεγαλύτερου από τα αθροίσματα τριών διαδοχικών;', 25: 'Ζητείται ο 2011ος μικρότερος αριθμός x > 1 που ικανοποιεί μια τριγωνομετρική εξίσωση με λογαρίθμους.', 26: 'Πολυώνυμο 4ου βαθμού μηδενίζεται στο 1 και έχει μέγιστη τιμή 3 στα x = 2 και x = 3. Ζητείται η τιμή P(5).', 27: 'Από τον αναδρομικό ορισμό των αριθμών Tribonacci ζητείται ο μικρότερος που ξεπερνά το 100 και είναι πρώτος.', 28: 'Ο τριψήφιος αριθμός 5ab γράφεται 99 φορές στη σειρά και προκύπτει πολλαπλάσιο του 91. Ποιος είναι ο αριθμός;', 29: 'Κατάλογος των εξεταστικών κέντρων του μαθηματικού διαγωνισμού «Θαλής» της 20ής Οκτωβρίου 2012, ανά νομό, με τα τηλέφωνά τους.', 30: 'Να βρεθούν όλα τα ζεύγη ακεραίων (x, y) που ικανοποιούν τη διοφαντική εξίσωση x⁶ + 3x³ + 1 = y⁴.', 33: 'Το εμβαδόν και ο όγκος μιας σφαίρας είναι τετραψήφια πολλαπλάσια του π. Ζητείται η ακτίνα της σφαίρας.', 34: 'Η Μάρθα ξοδεύει 31 € σε στυλό των 2, 3 και 4 €, με τουλάχιστον ένα από κάθε είδος. Πόσα το πολύ μπορεί να αγοράσει;', 35: 'Δύο συνεχή κλάσματα, το ένα έως το 2007 και το άλλο έως το 2006: ποιο από τα δύο είναι μεγαλύτερο;', 36: 'Η συνάρτηση f δίνει το τετράγωνο του αθροίσματος των ψηφίων ενός αριθμού. Ζητείται η 1988η επανάληψή της στο 11 (AIME 1988).', 37: 'Θέμα του διαγωνισμού «Θαλής» 2000 για τη Γ΄ Γυμνασίου με παράλληλες ευθείες, ισόπλευρο τρίγωνο και εμβαδόν τραπεζίου.', 38: 'Θέμα του διαγωνισμού «Ευκλείδης» 1999 για τη Γ΄ Γυμνασίου: ο λόγος των εμβαδών δύο τετραγώνων μέσα σε ένα τρίτο τετράγωνο.', 39: 'Τα σημεία του επιπέδου χρωματίζονται με 2 χρώματα. Να αποδειχθεί ότι δύο ομόχρωμα σημεία απέχουν απόσταση 1.', 40: 'Ένα ισόπλευρο τρίγωνο και ένα τετράγωνο έχουν ίσες περιμέτρους. Έχουν άραγε και ίσα εμβαδά;', 41: 'Ζητείται το άθροισμα των τιμών ενός πολυωνύμου 6ου βαθμού στις τέσσερις ρίζες μιας εξίσωσης (AIME II 2003).', 42: 'Δύο ακολουθίες έχουν τον ίδιο αναδρομικό τύπο αλλά διαφορετικούς αρχικούς όρους. Πόσοι ακέραιοι ανήκουν και στις δύο;', 43: 'Έξι από επτά ακέραιους αριθμούς μοιράζονται σε δύο ομάδες με ίσα αθροίσματα. Ποιος αριθμός έμεινε εκτός;', 44: 'Οι αριθμοί από το 1 έως το 12 χωρίζονται σε ομάδες χωρίς ζεύγη με άθροισμα πολλαπλάσιο του 3. Ποιο είναι το ελάχιστο πλήθος ομάδων;', 45: 'Ο Μιχάλης ζωγράφισε 36 καγκουρό με 3 χρώματα. Σε πόσα από αυτά χρησιμοποίησε μόνο ένα χρώμα;', 46: 'Ένα ποτάμι χωρίζεται σε παραπόταμους που ξανασυναντιούνται. Ζητείται το κλάσμα του αρχικού νερού που ρέει στο σημείο Β.', 48: 'Να αποδειχθεί ότι ένα γινόμενο αθροισμάτων τετραγώνων διαδοχικών ακεραίων γράφεται ως άθροισμα δύο τετραγώνων.', 49: 'Για θετικούς a, b, c με άθροισμα τετραγώνων ίσο με 1 ζητείται η απόδειξη δύο ανισοτήτων με τους αντίστροφούς τους.'}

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
