"""mo12: Μαθηματικές Ολυμπιάδες 9/2011–5/2012."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={10: 'Νεκρός κύριος σύνδεσμος: ο διακομιστής upc.es δεν υπάρχει πλέον, δεν βρέθηκε άλλο αντίγραφο', 24: 'Νεκρός κύριος σύνδεσμος: το αρχείο Drive απαιτεί σύνδεση (εμπορικό βιβλίο)', 25: 'Νεκρός κύριος σύνδεσμος: τα αρχεία Drive απαιτούν σύνδεση (401)', 26: 'Νεκρός κύριος σύνδεσμος: τα αρχεία Drive απαιτούν σύνδεση (401)', 9: 'Χειρότερο διπλότυπο της mo12#21 (ίδια ανισότητα)', 5: 'Χειρότερο διπλότυπο της mo12#4 (αποτελέσματα BMO 2012· η #4 έχει τον πλήρη επίσημο πίνακα)', 15: 'Χειρότερο διπλότυπο της mo2#36 (ίδιο βιβλίο Australian MO 1979–1995· η mo2#36 έχει ενσωματωμένο προβολέα)'}
DRAFT={22: 'Mathematics and Youth 403–414: υπόλειμμα επεξεργασίας AI με 7 σημειώσεις, κενό τεύχος 406, ψευδές πρόβλημα 403.4, επανάληψη 407.6 = 411.7', 35: 'SAMO: οι 163 σύνδεσμοι samf.ac.za δεν επαληθεύονται (Cloudflare 403)· η επίσημη σελίδα φαίνεται να απαιτεί εγγραφή', 37: 'Η εικόνα αποτελεσμάτων γράφει «Ψαράκο» αντί «Ψαρράκος» (επίσημο PDF ΕΜΕ)· η εικόνα δεν διορθώνεται', 42: 'Η εικόνα αποτελεσμάτων γράφει «Καϊμάς» αντί «Κουϊμάς» (επίσημο PDF ΕΜΕ)· η εικόνα δεν διορθώνεται', 49: 'Η εικόνα αποτελεσμάτων παραλείπει την εύφημη μνεία της Βλάμου (Wikipedia)· η εικόνα δεν διορθώνεται'}
DELS=dict(SKIP)
EXTDEL={'4023962553156744408': 'a15#19 Χειρότερο διπλότυπο της mo12#18 (A Nice Identity: μόνο η πρώτη στήλη του άρθρου· η #18 έχει όλο το άρθρο και την πηγή)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo12_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo12_img.json')).items()}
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
TITLE={0: '🏅 Ο 17χρονος Έλληνας "Αϊνστάιν" θα πάει στο Γέιλ για σπουδές', 1: '🏅 Τελική Βαθμολογία - κατάταξη για τη Διεθνή Μαθηματική Ολυμπιάδα 2012', 2: '2nd Mediterranean Mathematical Competition 1999', 3: '🧮 Ανισότητες - 96η', 4: '🏅 Επίσημα αποτελέσματα της 29ης Βαλκανικής Μαθηματικής Ολυμπιάδας 2012', 6: '🧮 Άλγεβρα: Ελάχιστος φυσικός', 7: '🧮 Ανισότητα: Geometric Inequalities Marathon', 8: '🏅 IMO 1995: Φωτογραφίες από τη Διεθνή Μαθηματική Ολυμπιάδα', 11: '🏅 Πολύχρωμες μπάλες: Σε ένα κουτί έχουμε 2000 άσπρες μπάλες', 12: '📚 Μαθηματικοί Διαγωνισμοί στη Βουλγαρία', 13: 'Mathematics and Youth Magazine Problems 2008 (Issues 367–378)', 14: '📚 Five Hundred Mathematical Challenges', 16: '📚 IMO ShortListed Problems 1959 - 2009', 17: '🏅 Προβλήματα Διεθνών Μαθηματικών Ολυμπιάδων (IMO) 1959–2000', 18: '🧮 Ανισότητα: A Nice Identity', 19: '🧮 Άλγεβρα: Αγγλικό σύστημα', 20: '🏅 13η Κυπριακή Μαθηματική Ολυμπιάδα 2012', 21: 'Ολυμπιακή ανισότητα με abc=1: γινόμενο αθροισμάτων', 23: '🏅 Mathematical Olympiad Summer Program - 2007', 27: 'Λευκορωσική Μαθηματική Ολυμπιάδα 2004: Διοφαντική εξίσωση', 28: 'Βρετανική Μαθηματική Ολυμπιάδα 2010: Μια κυκλική ανισότητα', 29: '🏅 Ιρλανδική Μαθηματική Ολυμπιάδα 1993: Πρόβλημα 1', 30: '📚 Ολυμπιάδες Μαθηματικών από όλο τον κόσμο 1998 - 1999', 31: '📚 Ολυμπιάδες Μαθηματικών από όλο τον κόσμο 1999 - 2000', 32: '📚 Ολυμπιάδες Μαθηματικών από όλο τον κόσμο 2000 - 2001', 33: 'Hard Problems: Ντοκιμαντέρ για την ομάδα των ΗΠΑ στη Διεθνή Μαθηματική Ολυμπιάδα 2006', 34: '🏅 Διαγωνισμοί: NYSML - ARML Contests, 1983-1988', 36: '3η Βαλκανική Μαθηματική Ολυμπιάδα Νέων 1999', 38: '18η Βαλκανική Μαθηματική Ολυμπιάδα 2001', 39: '17η Βαλκανική Μαθηματική Ολυμπιάδα 2000', 40: '16η Βαλκανική Μαθηματική Ολυμπιάδα 1999', 41: '15η Βαλκανική Μαθηματική Ολυμπιάδα 1998', 43: '13η Βαλκανική Μαθηματική Ολυμπιάδα 1996', 44: '12η Βαλκανική Μαθηματική Ολυμπιάδα 1995', 45: '11η Βαλκανική Μαθηματική Ολυμπιάδα 1994', 46: '10η Βαλκανική Μαθηματική Ολυμπιάδα 1993', 47: '9η Βαλκανική Μαθηματική Ολυμπιάδα 1992', 48: '8η Βαλκανική Μαθηματική Ολυμπιάδα 1991'}
D={0: 'Συνέντευξη του Αλέξανδρου Μουσάτοβ, χρυσού στη 29η Βαλκανική Μαθηματική Ολυμπιάδα 2012, για τις σπουδές του στο Γέιλ και την ελληνική αποστολή.', 1: 'Οι βαθμολογίες της ελληνικής και της αναπληρωματικής ομάδας στη Βαλκανική 2012 και η τελική κατάταξη για τη Διεθνή Μαθηματική Ολυμπιάδα 2012.', 2: 'Τα προβλήματα του 2ου Μεσογειακού Μαθηματικού Διαγωνισμού του 1999 σε αρχείο PDF, για ανάγνωση στη σελίδα ή σε νέα καρτέλα.', 3: 'Ανισότητα με εκθετικά αθροίσματα για θετικούς a, b, c με άθροισμα 1, που συγκρίνεται με τον κύβο του αθροίσματος κυβικών ριζών.', 4: 'Ο πλήρης επίσημος πίνακας αποτελεσμάτων της 29ης Βαλκανικής Μαθηματικής Ολυμπιάδας 2012, με βαθμούς ανά πρόβλημα και μετάλλια.', 5: 'Οι βαθμοί και τα μετάλλια των Ελλήνων μαθητών στη 29η Βαλκανική Μαθηματική Ολυμπιάδα 2012 στην Αττάλεια, μαζί με τις βάσεις των μεταλλίων.', 6: 'Ποια είναι η ελάχιστη τιμή του φυσικού a, ώστε το τριώνυμο με ακέραιους συντελεστές να έχει δύο διαφορετικές ρίζες στο (0,1);', 7: 'Σύνδεσμος για το αρχείο «Geometric Inequalities Marathon – The First 100 Problems and Solutions» με γεωμετρικές ανισότητες και λύσεις.', 8: 'Συλλογή φωτογραφιών από τη Διεθνή Μαθηματική Ολυμπιάδα του 1995, από το IMO95 Picture Gallery.', 9: 'Ανισότητα για θετικούς πραγματικούς με γινόμενο 1: το γινόμενο των ανά δύο αθροισμάτων είναι τουλάχιστον 4(α+β+γ−1).', 10: 'Σύνδεσμος για συλλογή προτεινόμενων προβλημάτων για Μαθηματικές Ολυμπιάδες.', 11: 'Πρόβλημα αναλλοίωτου από διαγωνισμό της Βουλγαρίας: 2000 άσπρες μπάλες, κανόνες αντικατάστασης χρωμάτων και ποιες μπάλες μπορούν να μείνουν.', 12: 'Σύνδεσμος για τα προβλήματα των Μαθηματικών Διαγωνισμών της Βουλγαρίας από το 1995 ως το 2001.', 13: 'Οι εκφωνήσεις των προβλημάτων του περιοδικού Mathematics and Youth του 2008 (τεύχη 367–378) στα αγγλικά, χωρίς λύσεις.', 14: 'Σύνδεσμος για το βιβλίο «Five Hundred Mathematical Challenges» των Barbeau, Klamkin και Moser, με 500 προβλήματα.', 15: 'Σύνδεσμος για το βιβλίο «Australian Mathematical Olympiads 1979–1995» με τα θέματα των αυστραλιανών ολυμπιάδων.', 16: 'Σύνδεσμος για συλλογή με τα προτεινόμενα προβλήματα (Shortlist) των Διεθνών Μαθηματικών Ολυμπιάδων από το 1959 ως το 2009.', 17: 'Πίνακας με συνδέσμους στα προβλήματα κάθε Διεθνούς Μαθηματικής Ολυμπιάδας από την 1η (1959) ως την 41η (2000).', 18: 'Το άρθρο «A Nice Identity» του Mathematical Excalibur: μια ταυτότητα για το (a+b)(b+c)(c+a) και πέντε ολυμπιακές ανισότητες που αποδεικνύονται με αυτήν.', 19: 'Σύστημα τριών εξισώσεων με γινόμενα, (x+1)yz=12, (y+1)zx=4, (z+1)xy=4, από τον 1ο γύρο της Βρετανικής Μαθηματικής Ολυμπιάδας.', 20: 'Ανακοίνωση της 13ης Κυπριακής Μαθηματικής Ολυμπιάδας (29 Απριλίου 2012) με τους όρους συμμετοχής και τις προθεσμίες δηλώσεων.', 21: 'Ολυμπιακή ανισότητα από το MOSP 2001 για θετικούς a, b, c με abc=1: (a+b)(b+c)(c+a) ≥ 4(a+b+c−1).', 22: 'Εκφωνήσεις προβλημάτων του περιοδικού Mathematics and Youth από τα τεύχη 403–414, στα αγγλικά και χωρίς λύσεις.', 23: 'Σύνδεσμος για τα θέματα του θερινού προγράμματος προετοιμασίας Mathematical Olympiad Summer Program (MOSP) του 2007.', 24: 'Το βιβλίο «Bulgarian Mathematical Competitions 2003–2006» με θέματα βουλγαρικών διαγωνισμών και κριτηρίων επιλογής.', 25: 'Σύνδεσμος για το βιβλίο «Problem Primer for the Olympiad» των C. R. Pranesachar, B. J. Venkatachala και C. S. Yogananda.', 26: 'Σύνδεσμος για την ανάγνωση του βιβλίου «Gazeta Matematica – A Bridge Over Three Centuries» για το ιστορικό ρουμανικό μαθηματικό περιοδικό.', 27: 'Πρόβλημα από τη Λευκορωσική Μαθηματική Ολυμπιάδα 2004: να βρεθούν όλα τα ζεύγη ακεραίων που ικανοποιούν μια πολυωνυμική διοφαντική εξίσωση.', 28: 'Το 4ο πρόβλημα του 2ου γύρου της Βρετανικής Μαθηματικής Ολυμπιάδας 2009–2010: μια κυκλική ανισότητα τριών θετικών μεταβλητών, με ιδέα για τη λύση.', 29: 'Πρόβλημα της Ιρλανδικής Μαθηματικής Ολυμπιάδας 1993: δύο κυβικές εξισώσεις για τους πραγματικούς x, y και ζητείται το άθροισμα x + y.', 30: 'Σύνδεσμος για το βιβλίο (djvu) με θέματα μαθηματικών ολυμπιάδων από όλο τον κόσμο για την περίοδο 1998–1999.', 31: 'Σύνδεσμος για το βιβλίο με θέματα μαθηματικών ολυμπιάδων από όλο τον κόσμο για την περίοδο 1999–2000.', 32: 'Σύνδεσμος για το βιβλίο με θέματα μαθηματικών ολυμπιάδων από όλο τον κόσμο για την περίοδο 2000–2001.', 33: 'Απόσπασμα από ντοκιμαντέρ για τους ταλαντούχους μαθητές που εκπροσώπησαν τις ΗΠΑ στη Διεθνή Μαθηματική Ολυμπιάδα του 2006.', 34: 'Σύνδεσμος για το βιβλίο με τα θέματα των αμερικανικών διαγωνισμών NYSML και ARML των ετών 1983 έως 1988.', 35: 'Πίνακας με συνδέσμους για τα θέματα και τις λύσεις της Μαθηματικής Ολυμπιάδας Νότιας Αφρικής (SAMO), Junior και Senior, 1997–2011.', 36: 'Τα μετάλλια της ελληνικής ομάδας στην 3η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (Φιλιππούπολη, 1999) και σύνδεσμος για θέματα και λύσεις.', 37: 'Τα μετάλλια της ελληνικής ομάδας στη 2η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (Αθήνα, 1998) και σύνδεσμος για θέματα και λύσεις.', 38: 'Τα αποτελέσματα της ελληνικής ομάδας στη 18η Βαλκανική Μαθηματική Ολυμπιάδα (Βελιγράδι, 2001) και σύνδεσμος για θέματα και λύσεις.', 39: 'Τα αποτελέσματα της ελληνικής ομάδας στη 17η Βαλκανική Μαθηματική Ολυμπιάδα (Κισινάου, 2000) και σύνδεσμος για θέματα και λύσεις.', 40: 'Η 16η Βαλκανική Μαθηματική Ολυμπιάδα έγινε στην Οχρίδα το 1999 χωρίς ελληνική συμμετοχή· σύνδεσμος για τα θέματα και τις λύσεις.', 41: 'Τα αποτελέσματα της ελληνικής ομάδας στη 15η Βαλκανική Μαθηματική Ολυμπιάδα (Λευκωσία, 1998) και σύνδεσμος για θέματα και λύσεις.', 42: 'Τα αποτελέσματα της ελληνικής ομάδας στη 14η Βαλκανική Μαθηματική Ολυμπιάδα (Καλαμπάκα, 1997) και σύνδεσμος για θέματα και λύσεις.', 43: 'Τα αποτελέσματα της ελληνικής ομάδας στη 13η Βαλκανική Μαθηματική Ολυμπιάδα (Μπακάου, 1996) και σύνδεσμος για θέματα και λύσεις.', 44: 'Τα αποτελέσματα της ελληνικής ομάδας στη 12η Βαλκανική Μαθηματική Ολυμπιάδα (Φιλιππούπολη, 1995) και σύνδεσμος για θέματα και λύσεις.', 45: 'Τα αποτελέσματα της ελληνικής ομάδας στην 11η Βαλκανική Μαθηματική Ολυμπιάδα (Νόβισαντ, 1994) και σύνδεσμος για θέματα και λύσεις.', 46: 'Τα αποτελέσματα της ελληνικής ομάδας στη 10η Βαλκανική Μαθηματική Ολυμπιάδα (Λευκωσία, 1993) και σύνδεσμος για θέματα και λύσεις.', 47: 'Τα αποτελέσματα των δύο ελληνικών ομάδων στην 9η Βαλκανική Μαθηματική Ολυμπιάδα (Αθήνα, 1992) και σύνδεσμος για θέματα και λύσεις.', 48: 'Τα αποτελέσματα της ελληνικής ομάδας στην 8η Βαλκανική Μαθηματική Ολυμπιάδα (Κωνστάντζα, 1991) και σύνδεσμος για θέματα και λύσεις.', 49: 'Τα αποτελέσματα της ελληνικής ομάδας στην 7η Βαλκανική Μαθηματική Ολυμπιάδα (Σόφια, 1990) και σύνδεσμος για θέματα και λύσεις.'}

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
        _n0=len(re.findall(r'telemath\.gr/mathematical_competitions/international_mathematical_olympiads/subjects/imo_exercises\.php\?year=\d{4}',c));assert _n0==41,_n0
        c=re.sub(r'https?://www\.telemath\.gr/mathematical_competitions/international_mathematical_olympiads/subjects/imo_exercises\.php\?year=(\d{4})',r'https://www.imo-official.org/assets/documents/problems/\1/\1_eng.pdf',c)
        _gc=c.count('\u0399\u039c\u039f');c=c.replace('\u0399\u039c\u039f','IMO');print('k17 IMO fixed',_gc)
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
