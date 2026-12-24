"""md14: Μαθηματικοί διαγωνισμοί 2/2017–1/2018."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={0: 'Νεκρό περιεχόμενο: ανακοίνωση ηλεκτρονικής αίτησης για τον 12ο «Παιχνίδι και Μαθηματικά» (2018)· ο σύνδεσμος hms.gr node/1265 ανοίγει την αρχική', 1: 'Νεκρό περιεχόμενο: το αρχείο Drive (ΕΜΕ Ημαθίας «Κ. Καραθεοδωρή») δίνει 401 και δεν βρέθηκε αντικατάσταση', 6: 'Νεκρό περιεχόμενο: οι σύνδεσμοι επιτυχόντων Θαλή 2017–18 (hms.gr node) ανοίγουν την αρχική', 10: 'Διπλότυπο της md10#43 «Αμερικανική σημαία» (ήδη διορθωμένη)', 11: 'Διπλότυπο της md13#26 «Καγκουρό: Μαθηματικά για όλους, τόμος 6»', 48: 'Νεκρό περιεχόμενο: και οι 5 σύνδεσμοι αποτελεσμάτων Ευκλείδη 2017 δίνουν 404', 49: 'Διπλότυπο της a50 «Άλγεβρα: Α²=?» (ίδιο πρόβλημα AIME 1991 #7· υπάρχει και στην a16)'}
DRAFT={5: 'Λίστα ονομάτων ανηλίκων (Πέλλα, Θαλής 2017–18) χωρίς πηγή· οι επίσημες λίστες ΕΜΕ έχουν χαθεί, οπότε δεν επαληθεύεται'}
DELS=dict(SKIP)
EXTDEL={'8517877315044379465': 'lt1 «AIME Problems 2017 Problem 12» Χειρότερο διπλότυπο της md14#31 (αγγλικά, τα μαθηματικά σε εικόνες· η md14#31 είναι ελληνική και διορθωμένη)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md14_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md14_img.json')).items()}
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
TITLE={2: '78ος Πανελλήνιος Μαθηματικός Διαγωνισμός «Ευκλείδης» 2018 - Τα θέματα', 3: '6ος Βοιωτικός Μαθητικός Διαγωνισμός στα Μαθηματικά «ΕΥΑΓΓΕΛΟΣ ΣΤΑΜΑΤΗΣ ΙΙ» (20 Ιανουαρίου 2018)', 4: 'Κατάταξη των σχολείων με βάση τους διακριθέντες του 78ου διαγωνισμού «Θαλής» της ΕΜΕ', 7: 'Πανρωσική Ολυμπιάδα Μαθηματικών 2017-2018 - Θέματα της 7ης τάξης για την δεύτερη φάση', 8: 'SEEMOUS 2018 (27/2-4/3/2018) - Μαθήματα προετοιμασίας', 9: 'Μεθοδολογία επίλυσης προβλημάτων: Αρχή του Περιστερώνα ή Αρχή Dirichlet', 12: 'Ε.Μ.Ε. Παράρτημα Δωδεκανήσου: 8ος Μαθηματικός Διαγωνισμός «Εύδημος» 2017 (Α΄ Γυμνασίου)', 13: "Επαρχιακός Διαγωνισμός Μαθηματικών Β' Γυμνασίου 2017 (Κύπρος)", 14: "Επαρχιακός Διαγωνισμός Μαθηματικών Α' Γυμνασίου 2017 (Κύπρος)", 15: 'Τρεις διαδρομές με ημικύκλια από το Α στο Β: ποια είναι η συντομότερη;', 16: 'Ε.Μ.Ε. Παράρτημα Μαγνησίας: 7ος Τοπικός Διαγωνισμός «Ο Θαλής για την Α΄» 2017 (Α΄ Γυμνασίου)', 17: 'Ε.Μ.Ε. Παράρτημα Ηρακλείου: 6ος Μαθηματικός Διαγωνισμός «Ο Επιμενίδης» 2017 (Α΄ Γυμνασίου)', 18: 'Ε.Μ.Ε. Παράρτημα Ροδόπης: 8ος Μαθηματικός Διαγωνισμός «Καραθεοδωρή» 2017 (Α΄ Γυμνασίου)', 19: 'Διαγωνισμός χορού: πόσοι είναι οι μαθητές και πόσα τα ζευγάρια;', 20: 'Ε.Μ.Ε. Παράρτημα Κεντρικής Μακεδονίας: Θέματα ΘΑΛΗ Α΄ Γυμνασίου 2017', 21: 'Ε.Μ.Ε. Ηλείας: 2ος Διαγωνισμός Μαθηματικών «Δημήτρης Ζούνης» 2017 (Α΄ Γυμνασίου)', 22: 'Ε.Μ.Ε. Κέρκυρας: Θέματα και απαντήσεις 1ου Διαγωνισμού «Κώστας Ζερβός» 2017 (Α΄ Γυμνασίου)', 23: 'Ε.Μ.Ε. Παράρτημα Σερρών: 2ος Μαθηματικός Διαγωνισμός «Διόφαντος» 2017 (Α΄ Γυμνασίου)', 24: '7ος Βοιωτικός Μαθητικός Διαγωνισμός στα Μαθηματικά «ΕΥΑΓΓΕΛΟΣ ΣΤΑΜΑΤΗΣ Ι» - ΤΑ ΘΕΜΑΤΑ', 25: '78ος Μαθηματικός Διαγωνισμός «Ο Θαλής» - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ', 26: 'Math Kangaroo 2012 in USA (όλα τα επίπεδα)', 27: '🏅 Ποιο κλάσμα είναι μεγαλύτερο; Σύγκριση δύο κλασμάτων με τεράστιους αριθμούς', 28: '🏅 28 νομίσματα σε τρίγωνο: πόση είναι η μάζα των 18 νομισμάτων της περιμέτρου;', 29: 'Math Kangaroo 2013 in USA (όλα τα επίπεδα)', 30: '🏅 Διαγωνισμοί: Εξαψήφιος 1ABCDE', 31: 'Ακολουθία εσωτερικά εφαπτόμενων κύκλων: AIME II 2017, Πρόβλημα 12', 32: 'Περίμετρος τριγώνου με πλευρές 13, x, y και xy = 105 (Senior Kangaroo 2016)', 33: 'International Mathematics Tournament of Towns - Book 1', 34: '🏅 Ψηφοφορία για δήμαρχο: πόσες ψήφους έλαβε ο Γιάννης;', 35: 'Ο κορυφαίος «Μικρός Ευκλείδης» μιας οικογένειας 25 παιδιών', 36: '🏅 Problem of the Week: 2007 AMC 8, Problem 20', 37: '🏅 Problem of the Week: 2002 AMC 12A, Problem 17', 38: '🏅 Problem of the Week: 2013 AMC 8, Problem 7', 39: '«Παιχνίδι και Μαθηματικά» ΕΜΕ Ημαθίας 2017 (Ε΄ και ΣΤ΄ Δημοτικού) - Θέματα και λύσεις', 40: '🏅 Problem of the Week: 2002 AMC 10B, Problem 18', 41: '🏅 Problem of the Week: 2006 AMC 10A, Problem 14 (κρεμασμένοι κρίκοι)', 42: '🏅 Problem of the Week: 2012 AMC 8, Problem 22', 43: '🏅 Συναρτησιακή σχέση: αν f(x²−313x)=(x−155)(x−156)(x−157)(x−158), να βρεθεί το f(x−155²)', 44: '11ος Μαθητικός Διαγωνισμός "Παιχνίδι και Μαθηματικά" (10-3-2017) - ΤΑ ΘΕΜΑΤΑ', 45: '🏅 Problem of the Week: 2000 AMC 12, Problem 18', 46: 'Αποτελέσματα διαγωνισμού Αρχιμήδη 2017', 47: '🏅 Problem of the Week: 2001 AMC 10, Problem 20'}
D={0: 'Ανακοίνωση για την ηλεκτρονική αίτηση συμμετοχής σχολείων στον 12ο μαθητικό διαγωνισμό «Παιχνίδι και Μαθηματικά» της 9ης Μαρτίου 2018.', 1: 'Τα θέματα του μαθηματικού διαγωνισμού «Κ. Καραθεοδωρή» 2018 για την Α΄ Γυμνασίου από το παράρτημα Ημαθίας της ΕΜΕ.', 2: 'Τα θέματα του 78ου Πανελλήνιου Μαθηματικού Διαγωνισμού «Ευκλείδης» της ΕΜΕ (20 Ιανουαρίου 2018) σε αρχείο PDF.', 3: 'Τα θέματα του 6ου Βοιωτικού Μαθητικού Διαγωνισμού στα Μαθηματικά «Ευάγγελος Σταμάτης ΙΙ» της 20ής Ιανουαρίου 2018.', 4: 'Κατάταξη των σχολείων με βάση τον αριθμό των μαθητών τους που πέρασαν από τον «Θαλή» 2017-18 στην επόμενη φάση.', 5: 'Τα ονόματα των μαθητών του νομού Πέλλας που διακρίθηκαν στον 78ο Πανελλήνιο Μαθηματικό Διαγωνισμό «Θαλής» 2017-2018.', 6: 'Σύνδεσμοι προς τους επιτυχόντες του διαγωνισμού «Θαλής» 2017-2018 της ΕΜΕ ανά τάξη, από τη Β΄ Γυμνασίου έως τη Γ΄ Λυκείου.', 7: 'Τα πέντε θέματα της 7ης τάξης της δεύτερης φάσης της Πανρωσικής Ολυμπιάδας Μαθηματικών 2017-2018, σε ελληνική μετάφραση.', 8: 'Πρόγραμμα μαθημάτων προετοιμασίας στην ΕΜΕ για φοιτητές που θα πάρουν μέρος στον διαγωνισμό SEEMOUS 2018 στη Ρουμανία.', 9: 'Άρθρο του περιοδικού Ευκλείδης Α΄ για την Αρχή του Περιστερώνα (Αρχή Dirichlet) ως μέθοδο επίλυσης προβλημάτων.', 10: 'Πρόβλημα με την αμερικανική σημαία των 13 λωρίδων: ποιο κλάσμα της επιφάνειάς της είναι κόκκινο; Τέσσερις επιλογές απάντησης.', 11: 'Ο έκτος τόμος της σειράς «Καγκουρό: Μαθηματικά για όλους» σε αρχείο PDF για προετοιμασία στους μαθηματικούς διαγωνισμούς.', 12: 'Τα θέματα του 8ου Μαθηματικού Διαγωνισμού «Εύδημος» 2017 για την Α΄ Γυμνασίου από το παράρτημα Δωδεκανήσου της ΕΜΕ.', 13: 'Τα τέσσερα προβλήματα του Επαρχιακού Διαγωνισμού Μαθηματικών Β΄ Γυμνασίου 2017 της Κύπρου: εμβαδόν, χυμός, πλακάκια, άθροισμα.', 14: 'Τα τέσσερα προβλήματα του Επαρχιακού Διαγωνισμού Μαθηματικών Α΄ Γυμνασίου 2017 της Κύπρου, με άθροισμα κλασμάτων και τετράγωνο.', 15: 'Τρεις διαδρομές από το Α στο Β αποτελούνται από ημικύκλια. Ποια από αυτές είναι η συντομότερη;', 16: 'Τα θέματα του διαγωνισμού μαθηματικών για την Α΄ Γυμνασίου του Νοεμβρίου 2017 σε αρχείο PDF.', 17: 'Τα θέματα του 6ου Μαθηματικού Διαγωνισμού «Ο Επιμενίδης» 2017 για την Α΄ Γυμνασίου από το παράρτημα Ηρακλείου της ΕΜΕ.', 18: 'Τα θέματα του 8ου Μαθηματικού Διαγωνισμού «Καραθεοδωρή» 2017 για μαθητές της Α΄ Γυμνασίου σε αρχείο PDF.', 19: 'Σε διαγωνισμό χορού συμμετέχουν τα 2/5 των αγοριών και τα 6/17 των κοριτσιών ενός σχολείου. Πόσοι είναι οι μαθητές και τα ζευγάρια;', 20: 'Τα θέματα του διαγωνισμού «Θαλής» για την Α΄ Γυμνασίου 2017 του παραρτήματος Κεντρικής Μακεδονίας της ΕΜΕ, με τις απαντήσεις.', 21: 'Τα θέματα του 2ου Διαγωνισμού Μαθηματικών «Δημήτρης Ζούνης» 2017 για την Α΄ Γυμνασίου, με σύνδεσμο για τις απαντήσεις.', 22: 'Τα θέματα και οι απαντήσεις του 1ου Μαθηματικού Διαγωνισμού «Κώστας Ζερβός» 2017 για μαθητές της Α΄ Γυμνασίου.', 23: 'Τα θέματα του 2ου Μαθηματικού Διαγωνισμού «Διόφαντος» 2017 για μαθητές της Α΄ Γυμνασίου σε αρχείο PDF.', 24: 'Τα θέματα του 7ου Βοιωτικού Μαθητικού Διαγωνισμού στα Μαθηματικά «Ευάγγελος Σταμάτης Ι» για την Α΄ Γυμνασίου.', 25: 'Τα θέματα και οι λύσεις του 78ου Πανελλήνιου Μαθητικού Διαγωνισμού «Ο Θαλής» της ΕΜΕ (11 Νοεμβρίου 2017), σε αρχείο PDF.', 26: 'Τα θέματα όλων των επιπέδων του διαγωνισμού Math Kangaroo 2012 στις ΗΠΑ (15 Μαρτίου 2012), σε ένα αρχείο PDF.', 27: 'Ποιο από τα δύο κλάσματα, με αριθμητές και παρονομαστές της τάξης του 10^11 και του 10^22, είναι το μεγαλύτερο;', 28: '28 όμοια νομίσματα σε τρίγωνο· κάθε τριάδα νομισμάτων που εφάπτονται ανά δύο ζυγίζει 10 g. Πόσο ζυγίζουν τα 18 της περιμέτρου;', 29: 'Τα θέματα όλων των επιπέδων του διαγωνισμού Math Kangaroo 2013 στις ΗΠΑ (21 Μαρτίου 2013), σε ένα αρχείο PDF.', 30: 'Αν ο εξαψήφιος 1ABCDE επί 3 δίνει ABCDE1, πόσο είναι το άθροισμα A+B+C+D+E; Πρόβλημα πολλαπλής επιλογής.', 31: 'Κύκλοι με ακτίνες r^n, εσωτερικά εφαπτόμενοι, που στρέφονται κατά 90°: η απόσταση του κοινού σημείου B για r = 11/60 (AIME II 2017).', 32: 'Οι πλευρές ενός τριγώνου είναι οι ακέραιοι 13, x, y με xy = 105. Πόση είναι η περίμετρός του; (UKMT Senior Kangaroo 2016)', 33: 'Το βιβλίο International Mathematics Tournament of Towns 1980–1984 (Book 1) σε PDF· ανοίγει με κλικ στο εξώφυλλο.', 34: 'Εκλογή δημάρχου με 90% συμμετοχή, 128 άκυρα και διαφορά 248 ψήφων. Ο Γιάννης πήρε το 49% του εκλογικού σώματος· πόσες ψήφους πήρε;', 35: 'Αναδημοσίευση άρθρου της Καθημερινής για τον 12χρονο Μανώλη από το Χαμόγελο του Παιδιού, που πήρε 100% στον «Μικρό Ευκλείδη».', 36: 'Problem of the Week, 2007 AMC 8 #20: οι Unicorns είχαν 45% νίκες, κέρδισαν 6 και έχασαν 2. Πόσους αγώνες έπαιξαν συνολικά;', 37: 'Problem of the Week, 2002 AMC 12A #17: το μικρότερο άθροισμα συνόλου πρώτων αριθμών που χρησιμοποιούν μία φορά καθένα από τα ψηφία 1–9.', 38: 'Problem of the Week, 2013 AMC 8 #7: ο Trey μετρά 6 βαγόνια σε 10 δευτερόλεπτα και το τρένο περνά σε 2:45. Πόσα βαγόνια έχει περίπου;', 39: 'Θέματα και λύσεις για την Ε΄ και την ΣΤ΄ Δημοτικού, από διαγωνισμό του Παραρτήματος Ημαθίας της ΕΜΕ (Μάιος 2017), σε PDF.', 40: 'Problem of the Week, 2002 AMC 10B #18: ποιος είναι ο μέγιστος αριθμός σημείων τομής τεσσάρων διαφορετικών κύκλων στο επίπεδο;', 41: 'Problem of the Week, 2006 AMC 10A #14: κρίκοι πάχους 1 cm με εξωτερικές διαμέτρους 20 ως 3 cm κρέμονται αλυσίδα. Πόσο είναι το συνολικό μήκος;', 42: 'Problem of the Week, 2012 AMC 8 #22: σύνολο 9 διαφορετικών ακεραίων που περιέχει τους 2, 3, 4, 6, 9, 14. Πόσες τιμές μπορεί να πάρει η διάμεσος;', 43: 'Αν f(x²−313x) = (x−155)(x−156)(x−157)(x−158), να βρεθεί η παράσταση f(x−155²).', 44: 'Τα θέματα του 11ου Μαθητικού Διαγωνισμού «Παιχνίδι και Μαθηματικά» της ΕΜΕ (10-3-2017) για την Ε΄ και την ΣΤ΄ Δημοτικού.', 45: 'Problem of the Week, 2000 AMC 12 #18: η 300ή μέρα του έτους N και η 200ή του N+1 είναι Τρίτη. Ποια μέρα ήταν η 100ή του N−1;', 46: 'Οι μαθητές Γυμνασίου και Λυκείου που βραβεύτηκαν στην 34η Εθνική Μαθηματική Ολυμπιάδα «Ο Αρχιμήδης» (4 Μαρτίου 2017).', 47: 'Problem of the Week, 2001 AMC 10 #20: κανονικό οκτάγωνο από τετράγωνο πλευράς 2000 με κομμένες γωνίες. Πόση είναι η πλευρά του;', 48: 'Links στα αποτελέσματα του 77ου «Ευκλείδη» 2017 ανά τάξη και ανακοίνωση της ΕΜΕ για την 34η Ολυμπιάδα «Ο Αρχιμήδης».', 49: '1991 AIME #7: να βρεθεί το A², όπου A το άθροισμα των απόλυτων τιμών των ριζών εξίσωσης με συνεχές κλάσμα των √19 και 91.'}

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
