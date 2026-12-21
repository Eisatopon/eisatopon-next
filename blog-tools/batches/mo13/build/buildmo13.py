"""mo13: Μαθηματικές Ολυμπιάδες 1/2011–9/2011."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={6: 'Νεκρός κύριος σύνδεσμος: το αρχείο Drive απαιτεί σύνδεση (401)', 27: 'Νεκροί κύριοι σύνδεσμοι: και τα δύο έγγραφα Scribd δίνουν 404', 34: 'Λείπει το κύριο περιεχόμενο: η ανάρτηση αναγγέλλει αρχείο αλλά δεν έχει αρχείο, σύνδεσμο ή ενσωμάτωση', 35: 'Λείπει το κύριο περιεχόμενο: κανένα αρχείο, σύνδεσμος ή ενσωμάτωση', 36: 'Λείπει το κύριο περιεχόμενο: το άρθρο αναγγέλλεται αλλά δεν υπάρχει', 8: 'Διπλότυπο της mo7 2627344906261709981 (ίδια λίστα προτεινόντων IMO 1963)', 9: 'Διπλότυπο της mo7 2627344906261709981 (ίδια λίστα προτεινόντων IMO 1961)', 12: 'Χειρότερο διπλότυπο της a48 1937414709115240613 (567 Nice and Hard Inequalities· εικόνα stock με υδατογραφήματα)', 13: 'Χειρότερο διπλότυπο της mo3 4432537958219223977 (Baltic Way· η mo3 έχει όλα τα αρχεία και περισσότερα έτη)', 15: 'Χειρότερο διπλότυπο της mo3 4667463804676832321 (Εσθονία· η mo3 περιέχει όλα τα αρχεία)', 18: 'Χειρότερο διπλότυπο της mo4 7263504344023431740 (VMO· η mo4 είναι υπερσύνολο με λύσεις)', 19: 'Χειρότερο διπλότυπο της mo5 2374231878935784230 (Βουλγαρία 1960–2008· 8 νεκροί σύνδεσμοι στη #19)', 21: 'Χειρότερο διπλότυπο της mo3 1243086792976079589 (APMO· η #21 είναι στέλεχος χωρίς λειτουργικό περιεχόμενο)', 30: 'Χειρότερο διπλότυπο της mo5 8746020390200819392 (Mathematical Olympiad Treasures· η mo5 έχει PDF 2ης έκδοσης)', 32: 'Χειρότερο διπλότυπο της mo3 8835390304256023489 (USSR Olympiad Problem Book· η mo3 έχει όλο το βιβλίο)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo13_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo13_img.json')).items()}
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
TITLE={0: '6η Βαλκανική Μαθηματική Ολυμπιάδα 1989', 1: '5η Βαλκανική Μαθηματική Ολυμπιάδα 1988', 2: '4η Βαλκανική Μαθηματική Ολυμπιάδα 1987', 3: '3η Βαλκανική Μαθηματική Ολυμπιάδα 1986', 4: '2η Βαλκανική Μαθηματική Ολυμπιάδα 1985', 5: '1η Βαλκανική Μαθηματική Ολυμπιάδα 1984', 7: 'Challenging Problems in Algebra: βιβλίο ασκήσεων', 10: '100 σπουδαία προβλήματα στοιχειωδών μαθηματικών: η ιστορία και η λύση τους', 11: 'Problems and Solutions in Mathematics: θέματα διδακτορικών εξετάσεων επάρκειας', 14: 'Σημειώσεις για τις ανισότητες για την προετοιμασία σε Μαθηματικές Ολυμπιάδες', 16: 'Η τελετή βράβευσης της Διεθνούς Μαθηματικής Ολυμπιάδας 2011', 17: 'Διεθνής Μαθηματική Ολυμπιάδα 2011: στιγμιότυπα σε βίντεο', 20: 'Η Ελλάδα στη Διεθνή Μαθηματική Ολυμπιάδα (1975–2010): αποτελέσματα', 22: '📚 Βιβλίο: Complex numbers from A to ...Z', 23: '📚 USA and International Mathematical Olympiads 2003', 24: '📚 Βιβλίο: Mathematical Olympiad challenges', 25: '📚 Βιβλίο: ARML-NYSML contests 1989-1994', 26: '📚 International Mathematical Olympiad 1991-2004', 28: "📚 Problem-Solving Strategies (Arthur Engel's book)", 29: '📚 Combinatorics: a problem oriented approach', 31: '📚 102 combinatorial problems from the training of the USA IMO team', 33: '🏅 Διαγωνισμοί: Η Εθνική μας ομάδα Μαθηματικών για την IMO 2011', 37: '🏅 Εθνική ομάδα Μαθηματικών(μεγάλων) 2011', 38: '🏅 Εθνική ομάδα Μαθηματικών(μικρών) 2011', 39: 'Τέσσερα Ολυμπιακά Προβλήματα με Πολυώνυμα (Μέρος Α΄)', 40: '🏅 IMO 2006 - Οι λύσεις των προβλημάτων', 41: '🏅 Διαγωνισμοί: 3 Χρυσά μετάλλια σε IMO', 42: '🏅 Τέρενς Τάο - το παιδί θαύμα: Γεννήθηκε το 1975 στην Αυστραλία', 43: '🏅 Διαγωνισμοί: 40η IMO 1999', 44: '🏅 Διαγωνισμοί: 39η IMO 1998', 45: '🏅 Διαγωνισμοί: 38η IMO 1997', 46: '🏅 Διαγωνισμοί: 37η IMO 1996', 47: '🏅 Διαγωνισμοί: 36η IMO 1995', 48: '🏅 Διαγωνισμοί: 35η IMO 1994', 49: '🏅 Διαγωνισμοί: 34η IMO 1993'}
D={0: 'Αποτελέσματα της ελληνικής ομάδας στην 6η Βαλκανική Μαθηματική Ολυμπιάδα του 1989 στο Σπλιτ, με σύνδεσμο για τα θέματα και τις λύσεις τους.', 1: 'Αποτελέσματα της ελληνικής ομάδας στην 5η Βαλκανική Μαθηματική Ολυμπιάδα του 1988 στη Λευκωσία, με σύνδεσμο για τα θέματα και τις λύσεις.', 2: 'Αποτελέσματα της ελληνικής ομάδας στην 4η Βαλκανική Μαθηματική Ολυμπιάδα του 1987 στην Αθήνα, με σύνδεσμο για τα θέματα και τις λύσεις.', 3: 'Αποτελέσματα της ελληνικής ομάδας στην 3η Βαλκανική Μαθηματική Ολυμπιάδα του 1986 στο Βουκουρέστι, με σύνδεσμο για θέματα και λύσεις.', 4: 'Αποτελέσματα της ελληνικής ομάδας στη 2η Βαλκανική Μαθηματική Ολυμπιάδα του 1985 στη Σόφια, με σύνδεσμο για τα θέματα και τις λύσεις.', 5: 'Αποτελέσματα της ελληνικής ομάδας στην 1η Βαλκανική Μαθηματική Ολυμπιάδα του 1984 στην Αθήνα, με σύνδεσμο για τα θέματα και τις λύσεις.', 6: 'Σύνδεσμος για το βιβλίο Mathematical Miniatures, μια συλλογή μικρών και κομψών μαθηματικών προβλημάτων και ιδεών.', 7: 'Σύνδεσμος για το βιβλίο Challenging Problems in Algebra των Posamentier και Salkind, με απαιτητικά προβλήματα άλγεβρας.', 8: 'Οι χώρες και οι εισηγητές των έξι προβλημάτων της Διεθνούς Μαθηματικής Ολυμπιάδας του 1963 στην Πολωνία, με συνδέσμους.', 9: 'Οι χώρες και οι εισηγητές των έξι προβλημάτων της Διεθνούς Μαθηματικής Ολυμπιάδας του 1961 στην Ουγγαρία, με συνδέσμους.', 10: 'Το κλασικό βιβλίο του Dörrie με 100 σπουδαία προβλήματα στοιχειωδών μαθηματικών, την ιστορία και τη λύση τους.', 11: 'Το βιβλίο Problems and Solutions in Mathematics με λυμένα θέματα από εξετάσεις επάρκειας διδακτορικών σπουδών στις ΗΠΑ.', 12: 'Σύνδεσμος για μια συλλογή 567 ανισοτήτων, κατάλληλη για εξάσκηση σε απαιτητικά προβλήματα μαθηματικών διαγωνισμών.', 13: 'Θέματα και λύσεις του ομαδικού μαθηματικού διαγωνισμού Baltic Way από το 1990 έως το 2010, σε αρχεία PDF ανά έτος.', 14: 'Σημειώσεις για τις ανισότητες, βασισμένες στην προετοιμασία της γερμανικής ομάδας για τη Διεθνή Μαθηματική Ολυμπιάδα του 1979.', 15: 'Αρχεία με προβλήματα της Μαθηματικής Ολυμπιάδας της Εσθονίας και των διαγωνισμών επιλογής της εθνικής της ομάδας για την IMO.', 16: 'Φωτογραφίες από την τελετή βράβευσης της Διεθνούς Μαθηματικής Ολυμπιάδας 2011, όπου βραβεύτηκαν και οι Έλληνες μαθητές.', 17: 'Τέσσερα βίντεο με στιγμιότυπα από τη Διεθνή Μαθηματική Ολυμπιάδα του 2011 στο Άμστερνταμ και την ατμόσφαιρα του διαγωνισμού.', 18: 'Θέματα της Μαθηματικής Ολυμπιάδας του Βιετνάμ από το 1980 έως το 2009 και των διαγωνισμών επιλογής της ομάδας, σε PDF ανά έτος.', 19: 'Αρχείο θεμάτων της Βουλγαρικής Μαθηματικής Ολυμπιάδας από το 1960 έως το 2008, με PDF του τρίτου και του τέταρτου γύρου.', 20: 'Πίνακας με τα αποτελέσματα της ελληνικής ομάδας στη Διεθνή Μαθηματική Ολυμπιάδα από το 1975 έως το 2010, ανά πρόβλημα και μετάλλια.', 21: 'Σύνδεσμος για το επίσημο αρχείο θεμάτων της Ασιατικής και Ειρηνικής Μαθηματικής Ολυμπιάδας (APMO) για τα έτη 1989 έως 2009.', 22: 'Το βιβλίο Complex Numbers from A to ...Z των Titu Andreescu και Dorin Andrica, σε ενσωματωμένη προεπισκόπηση Google Books.', 23: 'Το βιβλίο USA and International Mathematical Olympiads 2003 των Andreescu και Feng (MAA), σε προεπισκόπηση Google Books.', 24: 'Το βιβλίο Mathematical Olympiad Challenges των Titu Andreescu και Răzvan Gelca, σε ενσωματωμένη προεπισκόπηση Google Books.', 25: 'Προεπισκόπηση του βιβλίου ARML-NYSML Contests 1989-1994 των Lawrence Zimmerman και Gilbert Kessler με τα θέματα των αμερικανικών διαγωνισμών.', 26: 'Προεπισκόπηση του βιβλίου του István Reiman με τα προβλήματα των Διεθνών Μαθηματικών Ολυμπιάδων από το 1991 έως το 2004.', 27: 'Οι σημειώσεις Lecture Notes on Mathematical Olympiad Courses για το Junior Section, σε δύο τόμους, για προετοιμασία σε μαθηματικούς διαγωνισμούς.', 28: 'Το κλασικό βιβλίο Problem-Solving Strategies, ένα βιβλίο που πρέπει να έχουν όλα τα παιδιά που ασχολούνται με μαθηματικούς διαγωνισμούς.', 29: 'Προεπισκόπηση του βιβλίου Combinatorics: A Problem Oriented Approach του Daniel A. Marcus, με προβλήματα συνδυαστικής για εξάσκηση.', 30: 'Προεπισκόπηση του βιβλίου Mathematical Olympiad Treasures των Titu Andreescu και Bogdan Enescu για μαθηματικές ολυμπιάδες.', 31: 'Προεπισκόπηση του βιβλίου 102 Combinatorial Problems των Titu Andreescu και Zuming Feng από την προετοιμασία της ομάδας των ΗΠΑ για την IMO.', 32: 'Προεπισκόπηση του βιβλίου The USSR Olympiad Problem Book των Shklarsky, Chentzov και Yaglom με επιλεγμένα προβλήματα στοιχειωδών μαθηματικών.', 33: 'Η τελική κατάταξη της ΕΜΕ για την επιλογή της ελληνικής ομάδας στη Διεθνή Μαθηματική Ολυμπιάδα 2011, με τις βαθμολογίες των μαθητών.', 34: 'Αρχείο με τα shortlisted προβλήματα των Διεθνών Μαθηματικών Ολυμπιάδων 1970–2005, με τη χώρα που πρότεινε κάθε πρόβλημα.', 35: 'Αρχείο με όλα τα προβλήματα της Βρετανικής Μαθηματικής Ολυμπιάδας (1η και 2η φάση) από το 1993 έως το 2011, για εξάσκηση.', 36: 'Άρθρο του Μπάμπη Στεργίου για τις ανισότητες, γραμμένο για μαθητές Γυμνασίου, που κρίθηκε πολύ δύσκολο για τον «Ευκλείδη».', 37: 'Η εθνική ομάδα των μεγάλων για τη Βαλκανική Μαθηματική Ολυμπιάδα 2011 στο Ιάσιο της Ρουμανίας, με τους αναπληρωματικούς.', 38: 'Η εθνική ομάδα των μικρών για τη Βαλκανική Μαθηματική Ολυμπιάδα Νέων 2011 στη Λάρνακα της Κύπρου, με την αναπληρωματική ομάδα.', 39: 'Τέσσερα ολυμπιακά προβλήματα με πολυωνυμικές συναρτησιακές εξισώσεις, ανάμεσά τους το δεύτερο πρόβλημα της IMO 2004.', 40: 'Δύο βίντεο με τις λύσεις των προβλημάτων της Διεθνούς Μαθηματικής Ολυμπιάδας 2006, ένα για κάθε ημέρα του διαγωνισμού.', 41: 'Λίστα με τους μαθητές που έχουν κερδίσει τουλάχιστον τρία χρυσά μετάλλια σε Διεθνή Μαθηματική Ολυμπιάδα, με τη χώρα και τα έτη.', 42: 'Η πορεία του Terence Tao από τα μετάλλια της IMO σε ηλικία 10–13 ετών μέχρι το διδακτορικό στο Princeton και το βραβείο Fields.', 43: 'Τα αποτελέσματα της 40ής Διεθνούς Μαθηματικής Ολυμπιάδας 1999 στη Ρουμανία, με τις βαθμολογίες και τα μετάλλια της ελληνικής ομάδας.', 44: 'Τα αποτελέσματα της 39ης Διεθνούς Μαθηματικής Ολυμπιάδας 1998 στην Ταϊπέι, με τις βαθμολογίες και τα μετάλλια της ελληνικής ομάδας.', 45: 'Τα αποτελέσματα της 38ης Διεθνούς Μαθηματικής Ολυμπιάδας 1997 στην Αργεντινή, με τις βαθμολογίες και τις διακρίσεις της ελληνικής ομάδας.', 46: 'Τα αποτελέσματα της 37ης Διεθνούς Μαθηματικής Ολυμπιάδας 1996 στη Βομβάη, με τις βαθμολογίες και τα μετάλλια της ελληνικής ομάδας.', 47: 'Τα αποτελέσματα της 36ης Διεθνούς Μαθηματικής Ολυμπιάδας 1995 στο Τορόντο, με τις βαθμολογίες και τις διακρίσεις της ελληνικής ομάδας.', 48: 'Τα αποτελέσματα της 35ης Διεθνούς Μαθηματικής Ολυμπιάδας 1994 στο Χονγκ Κονγκ, με τις βαθμολογίες της ελληνικής ομάδας.', 49: 'Τα αποτελέσματα της 34ης Διεθνούς Μαθηματικής Ολυμπιάδας 1993 στην Κωνσταντινούπολη, με τις κορυφαίες χώρες και τις βαθμολογίες τους.'}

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
    if k==17:
        c,_nv=re.subn(r'<div style="position:relative;padding-top:56.25%;height:0">(<div style="margin:18px auto;max-width:760px;"><iframe[^>]*></iframe></div>)</div>',r'\1',c);print('k17 wrappers',_nv)
        assert 'padding-top:56.25%' not in c
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
