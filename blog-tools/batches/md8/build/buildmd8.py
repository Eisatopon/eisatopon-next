"""md8: Μαθηματικοί διαγωνισμοί 10/2023–12/2023."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={0: 'Διπλότυπο της b188 «Προβλήματα τριών τύπων: Πόσους βαθμούς πήρε ο Πέτρος;» (η b188 έχει υπόδειξη και απάντηση)', 7: 'Διπλότυπο της md5#42 (USAMTS, ίδιο περιεχόμενο)', 24: 'Διπλότυπο της md6#12 (αρχείο Putnam· η md6#12 είναι πληρέστερη, έχει και το 2023)', 37: 'Νεκρός κύριος σύνδεσμος: η προκήρυξη του 84ου Θαλή (παλιά διεύθυνση hms.gr) δίνει 404 και δεν βρέθηκε στο νέο hms.gr'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md8_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md8_img.json')).items()}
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
TITLE={1: 'Άθροισμα συντεταγμένων', 2: '🏅 Διαγωνισμοί: Ίσοι λόγοι με μεικτούς αριθμούς', 3: 'Problems of KöMaL Contest from Year 2009/2010', 4: 'Ο ένας ποσοστό του άλλου', 5: 'Math Majors of America Tournament for High Schools (MMATHS): Θέματα 2014 - 2021 (pdf)', 6: 'Problems of KöMaL Contest from Year 2008/2009', 8: '🏅 Διαγωνισμοί: Μέγιστη διαφορά δύο μέσων όρων', 9: '🏅 Επιβάτες τρένου: Κάθε επιβάτης στο τρένο έχει ένα εισιτήριο', 10: 'RAMANUJAN MATHEMATICS CLUB: Old Question Papers', 11: '🏅 Austrian–Polish Mathematical Competition: All Problems with Solutions 1978 - 2006', 12: '🏅 Διαγωνισμοί: Πίνακας 8×8 με τους αριθμούς 6 και 7', 13: '🏅 Πανελλήνιος Μαθηματικός Διαγωνισμός "Θαλής" Β\' Λυκείου - Θέματα περιόδου 2006 - 2017', 14: 'Δημοσιογράφος σχολιάζει ένα ραβδόγραμμα ...', 15: 'Πρόγραμμα Βράβευσης 5ου Διαγωνισμού Μαθηματικών Ικανοτήτων «ΠΥΘΑΓΟΡΑΣ», 9 και 10 Δεκεμβρίου 2023', 16: '🏅 Διαγωνισμοί: Ημερομηνίες του 2023 σε αύξουσα σειρά (HMMT 2023)', 17: 'Math Kangaroo in India - Sample Papers', 18: 'Διαδοχικά μεσάνυχτα', 19: '🧮 Άλγεβρα: Πλήθος ριζών', 20: '🏅 Κυπριακή Μαθηματική Εταιρεία: Θέματα και Λύσεις Επαρχιακών Διαγωνισμών 2023-2024', 21: '12ος Διαγωνισμός European Mathematical Cup 2023', 22: 'ΕΜΕ Κέρκυρας: 6ος Διαγωνισμός Μαθηματικών Α΄ Γυμνασίου «Κώστας Ζερβός» (2023–24)', 23: '🏅 Tournament of Towns in Toronto, archive of problems 2001–2015', 25: '🏅 Μέση αξία: Ο Captain Black Jack έχει μια τσάντα με χρυσά και ασημένια νομίσματα', 26: 'Πανελλήνιος Διαγωνισμός Μαθηματικών Ικανοτήτων ΠΥΘΑΓΟΡΑΣ - Υλικό προετοιμασίας', 27: 'ΕΜΕ Παράρτημα ΔΩΔΕΚΑΝΗΣΟΥ: 14ος Διαγωνισμός Μαθηματικών Α΄ Γυμνασίου «ΕΥΔΗΜΟΣ» [2023 - 24]', 28: 'ΕΜΕ Παράρτημα Χανίων: 11ος Διαγωνισμός Μαθηματικών Α΄ Γυμνασίου «ΣΤΑΜΑΤΗΣ ΜΠΑΤΣΗΣ» [2023 - 24]', 29: 'ΕΜΕ Παράρτημα Ημαθίας: 15ος Ημαθιώτικος Διαγωνισμός Μαθηματικών Α΄ Γυμνασίου «ΥΠΑΤΙΑ» [2023 - 24]', 30: 'ΕΜΕ Βοιωτίας: 13ος Διαγωνισμός Μαθηματικών Α΄ Γυμνασίου «ΕΥΑΓΓΕΛΟΣ ΣΤΑΜΑΤΗΣ Ι» [2023 - 24]', 31: '84ος Πανελλήνιος Μαθηματικός Διαγωνισμός «ΘΑΛΗΣ» (2023-2024) - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ', 32: '🏅 Διαγωνισμοί: Με πόσους τρόπους επιλέγουμε 3 βιβλία Χημείας και 2 Φυσικής;', 33: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ', 34: 'ΕΜΕ Παράρτημα Σερρών: 84ος Διαγωνισμός «ΘΑΛΗΣ» και 5ος Διαγωνισμός «ΔΙΟΦΑΝΤΟΣ» (4/11/2023)', 35: 'Το πρωί για τη δουλειά: πότε θα φτάσει ο Μιχάλης τον Πέτρο;', 36: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 30ό ΤΕΣΤ', 38: '🧮 Άλγεβρα: Άθροισμα ψηφίων της λύσης λογαριθμικής εξίσωσης με ριζικά', 39: 'Σύστημα άρρητων εξισώσεων με δύο αγνώστους', 40: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ', 41: "Challenging Mathematical Problems: 1000 Solved Problems for Bachelor's Entrances", 42: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ', 43: 'Προβλήματα για μαθητές του Δημοτικού. Προετοιμασία για τον μαθηματικό διαγωνισμό «Πυθαγόρας»', 44: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ', 45: 'ΕΜΕ: 415 θέματα από τους διαγωνισμούς των παραρτημάτων για την Α΄ Γυμνασίου (με λύσεις)', 46: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ', 47: 'Problems of KöMaL Contest from Year 2005/2006', 48: 'Problems of KöMaL Contest from Year 2004/2005', 49: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ'}
D={0: 'Πρόβλημα με 25 ερωτήσεις των 2, 3 και 5 πόντων και μέγιστη βαθμολογία 84: πόσους βαθμούς πήρε ο Πέτρος;', 1: 'Τετράγωνο ABCD με κορυφές στον άξονα y και την C πάνω στην ευθεία y = x/3· αν a + b = 15, βρείτε το άθροισμα των συντεταγμένων του D.', 2: 'Βρείτε τον αριθμό A ώστε ο λόγος του 3 2/3 προς το 22 να ισούται με τον λόγο του 7 5/6 προς το A.', 3: 'Σύνδεσμοι στα προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για κάθε μήνα του σχολικού έτους 2009/2010.', 4: 'Ο a είναι το 62,5% του b, ο b το 64% του c και ο c το 125% του d: τι ποσοστό του a είναι ο d;', 5: 'Θέματα και λύσεις του αμερικανικού διαγωνισμού MMATHS για τα έτη 2014–2021, ανά γύρο (Individual, Mathathon, Mixer, Tiebreaker).', 6: 'Σύνδεσμοι στα προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για κάθε μήνα του σχολικού έτους 2008/2009.', 7: 'Αρχείο του αμερικανικού διαγωνισμού USAMTS 1998–2023 με προβλήματα, λύσεις και κριτήρια βαθμολόγησης για κάθε γύρο.', 8: 'Δύο αριθμοί από 4 έως 100: ποια είναι η μέγιστη διαφορά ανάμεσα στον μέσο όρο των x, y και τον μέσο όρο των x, y, y;', 9: 'Εισιτήρια τρένου με διαδοχικούς εξαψήφιους αριθμούς, όπου όσα τελειώνουν σε 23 είναι το 1/108 του συνόλου: ποιος είναι ο μέγιστος αριθμός επιβατών;', 10: 'Σύνδεσμος στα παλιά θέματα του διαγωνισμού του Ramanujan Mathematics Club στην Ινδία.', 11: 'Σύνδεσμος στη συλλογή του AoPS με όλα τα προβλήματα του αυστρο-πολωνικού μαθηματικού διαγωνισμού, 1978–2006.', 12: 'Μπορεί ένας πίνακας 8×8 με 6 και 7 να έχει κάθε άθροισμα γραμμής διαιρετό με το 5 και κάθε άθροισμα στήλης διαιρετό με το 7;', 13: 'Τα θέματα του Πανελλήνιου Διαγωνισμού «Θαλής» της ΕΜΕ για τη Β΄ Λυκείου, από το 2006 έως το 2017, σε ένα αρχείο pdf.', 14: 'Ερώτηση PISA: ερμήνευσε σωστά ο δημοσιογράφος ένα ραβδόγραμμα ληστειών του 1998 και του 1999 με κομμένο κατακόρυφο άξονα;', 15: 'Το πρόγραμμα βράβευσης του 5ου Διαγωνισμού Μαθηματικών Ικανοτήτων «ΠΥΘΑΓΟΡΑΣ» της ΕΜΕ, στις 9 και 10 Δεκεμβρίου 2023.', 16: 'Πρόβλημα του HMMT 2023: πόσες ημερομηνίες του 2023 σε μορφή MM/DD/YY έχουν τους τρεις αριθμούς σε αύξουσα σειρά;', 17: 'Δείγματα θεμάτων του Math Kangaroo στην Ινδία για όλες τις τάξεις, από την 1η έως τη 12η, σε αρχεία pdf.', 18: 'Ρολόι με ωροδείκτη, λεπτοδείκτη και δευτερολεπτοδείκτη: πόσες φορές μέσα σε ένα 24ωρο σχηματίζουν δύο ίσες γωνίες;', 19: 'Να βρεθεί το πλήθος των ριζών της εξίσωσης log με βάση 5π/2 του x ίσον cos x.', 20: 'Θέματα και λύσεις των Επαρχιακών Διαγωνισμών 2023-2024 της Κυπριακής Μαθηματικής Εταιρείας, από την Ε΄ Δημοτικού έως τη Γ΄ Λυκείου.', 21: 'Πληροφορίες και δήλωση συμμετοχής για τον 12ο European Mathematical Cup του Δεκεμβρίου 2023, για Juniors και Seniors.', 22: 'Τα θέματα του 6ου διαγωνισμού «Κώστας Ζερβός» του Παραρτήματος Κέρκυρας της ΕΜΕ για την Α΄ Γυμνασίου (4 Νοεμβρίου 2023).', 23: 'Αρχείο προβλημάτων και λύσεων του Tournament of Towns στο Τορόντο (Junior/Senior, O-Level/A-Level), 2001–2015.', 24: 'Αρχείο του διαγωνισμού Putnam με προβλήματα, λύσεις, νικητές και βαθμολογίες για τα έτη 1980–2022.', 25: 'Πρόβλημα μέσης αξίας: χρυσά νομίσματα των 50 € και ασημένια των 12 € με μέση αξία 30 €. Ποιος είναι ο ελάχιστος αριθμός νομισμάτων;', 26: 'Υλικό προετοιμασίας για τον διαγωνισμό «Πυθαγόρας»: θεωρία, θέματα προηγούμενων ετών και ερωτήσεις με αυτόματη βαθμολόγηση ανά τάξη.', 27: 'Όλα τα θέματα του 14ου Διαγωνισμού Μαθηματικών Α΄ Γυμνασίου «Ο Εύδημος» του παραρτήματος Δωδεκανήσου της ΕΜΕ (4 Νοεμβρίου 2023).', 28: 'Τα θέματα του 11ου Τοπικού Διαγωνισμού Μαθηματικών Α΄ Γυμνασίου «Σταμάτης Μπάτσης» του παραρτήματος Χανίων της ΕΜΕ (2023), σε PDF.', 29: 'Τα θέματα του 15ου Ημαθιώτικου Διαγωνισμού Μαθηματικών Α΄ Γυμνασίου «Υπατία» του παραρτήματος Ημαθίας της ΕΜΕ (2023), σε PDF.', 30: 'Τα θέματα του 13ου Βοιωτικού Διαγωνισμού Μαθηματικών Α΄ Γυμνασίου «Ευάγγελος Σταμάτης Ι» της ΕΜΕ Βοιωτίας (2023), σε PDF.', 31: 'Τα θέματα του 84ου Πανελλήνιου Μαθηματικού Διαγωνισμού «Θαλής» (4 Νοεμβρίου 2023) σε PDF, με σύνδεσμο για τις λύσεις.', 32: 'Συνδυαστική: με πόσους τρόπους διαλέγουμε 3 από 7 βιβλία Χημείας και 2 από 5 βιβλία Φυσικής;', 33: 'Το 31ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: διαφορές ακεραίων, αναδιάταξη, λέσχη διαβάσματος και γεωμετρία ορθογωνίου τριγώνου.', 34: 'Η ΕΜΕ Σερρών ανακοινώνει τον 84ο «Θαλή» και τον 5ο τοπικό διαγωνισμό «Διόφαντος» για την Α΄ Γυμνασίου, Σάββατο 4 Νοεμβρίου 2023.', 35: 'Ο Πέτρος οδηγεί με 20 km/h και ο Μιχάλης ξεκινά 3 ώρες μετά με ταχύτητες 15, 18, 21, … km/h. Πότε θα τον φτάσει;', 36: 'Το 30ό τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: διοφαντική εξίσωση, συνευθειακά σημεία, εξίσωση με ρίζα και πίνακας 8×8.', 38: 'Λογαριθμική εξίσωση με εμφωλευμένα ριζικά: βρείτε τον x και το άθροισμα των ψηφίων του, με έξι επιλογές απάντησης.', 39: 'Να λυθεί ένα σύστημα δύο άρρητων εξισώσεων με αγνώστους x και y, που περιέχουν τις ρίζες των 3x και 7y.', 40: 'Το 27ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: ανισότητα, γνωριμίες σε πάρτι, μέγιστος περιττός διαιρέτης και ορθογώνιο τρίγωνο.', 41: 'Το βιβλίο «Challenging Mathematical Problems» με 1000 λυμένα προβλήματα για εισαγωγικές εξετάσεις, σε PDF· κάντε κλικ στην εικόνα.', 42: 'Τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: σβησμένος αριθμός, ελάχιστο του |36^k−5^m|, τετράγωνα και ακολουθίες ±1.', 43: 'Επίλυση προβλημάτων στο Δημοτικό: φυλλάδιο σε PDF για την προετοιμασία των μαθητών για τον διαγωνισμό «Πυθαγόρας».', 44: 'Τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: ευθείες που τέμνονται, χρωματισμός πίνακα, χρώματα ακεραίων και διαιρετότητα.', 45: 'Συλλογή 415 θεμάτων από τους διαγωνισμούς των παραρτημάτων της ΕΜΕ για την Α΄ Γυμνασίου, με τις λύσεις τους, σε PDF.', 46: 'Το 24ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: ρητοί αριθμοί, μέσο τόξου, ανισότητα αθροισμάτων και 51 ακέραιοι σε ευθεία.', 47: 'Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του διαγωνισμού του KöMaL για τη χρονιά 2005/2006, μήνα προς μήνα.', 48: 'Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του διαγωνισμού του KöMaL για τη χρονιά 2004/2005, μήνα προς μήνα.', 49: 'Το 22ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: εξίσωση με παράμετρο, χρωματισμός ακεραίων, μπάλες σε κουτιά και γεωμετρία.'}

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
