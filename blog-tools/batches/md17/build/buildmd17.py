"""md17: Μαθηματικοί διαγωνισμοί 6/2013–6/2015."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={8: 'Νεκροί σύνδεσμοι: 2/2 (Drive 404, η πηγή ανοίγει άσχετη εταιρεία)', 9: 'Νεκροί σύνδεσμοι: 2/2 (Drive 404, η πηγή ανοίγει άσχετη εταιρεία)', 15: 'Νεκροί σύνδεσμοι: 5/5 (hms.gr)', 23: 'Νεκρός μοναδικός σύνδεσμος (mediafire) και διπλότυπο της 8866234931407757598 (md4)', 30: 'Νεκροί σύνδεσμοι: 5/5 (hms.gr)', 35: 'Νεκροί σύνδεσμοι: 5/5 (hms.gr)', 37: 'Νεκροί σύνδεσμοι: 16/16 (cms.org.cy)', 45: 'Νεκροί σύνδεσμοι: 28/28 (cemc.uwaterloo.ca)', 48: 'Νεκροί σύνδεσμοι: όλοι (northwestern.edu)'}
DRAFT={5: 'Ληγμένη ανακοίνωση του 2015· η ημερομηνία και η ώρα δεν επιβεβαιώθηκαν από πηγή'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md17_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md17_img.json')).items()}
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
TITLE={0: 'Μαθηματικός διαγωνισμός «Ευκλείδης»: Θέματα προηγούμενων ετών (1993-2012)', 1: '🏅 Κάρτες και sms: Πόσες κάρτες στάλθηκαν σε μια τάξη 24 μαθητών;', 2: '🏅 Πόσες σοκολάτες υπήρχαν αρχικά στο σακούλι;', 3: '🏅 Υπολογισμός παράστασης με πολυώνυμο τριών μεταβλητών (Stanford 2010)', 4: 'Τα θέματα του διαγωνισμού SEEMOUS 2015', 6: '🏅 Η μέγιστη τιμή παράστασης με τρεις μη αρνητικούς ακεραίους με άθροισμα 10', 7: '🏅 Τρίτη και 13: Υπάρχει σε κάθε έτος;', 10: '75ος Πανελλήνιος Μαθητικός Διαγωνισμός «Ο ΕΥΚΛΕΙΔΗΣ» 2015 - Τα θέματα και οι λύσεις', 11: 'The Contest Problem Book VI: Τα θέματα των διαγωνισμών AHSME 1989-1994', 12: '🏅 Πόσα πόδια έχει το κόκκινο χταπόδι;', 13: 'Οι γέφυρες του ποταμού Adige', 14: '🏅 Τρία νησιά και 20 γέφυρες: Πόσες διαφορετικές διαδρομές υπάρχουν;', 16: '🏅 Ποια είναι η περίμετρος του ορθογωνίου;', 17: 'Φωτογραφίες από τους Μαθηματικούς διαγωνισμούς "ΘΑΛΗΣ" και "Η ΥΠΑΤΙΑ" στη Βέροια', 18: '75ος Πανελλήνιος Μαθητικός Διαγωνισμός «Ο ΘΑΛΗΣ» 2014 - Τα θέματα και οι λύσεις', 19: '🏅 Δύο ποδηλάτες σε απόσταση 344 χιλιομέτρων: Ποιες είναι οι ταχύτητές τους;', 20: 'Εφαπτόμενες κύκλου και δύο κάθετες ευθείες: Να δειχθεί ότι AT ⊥ PO', 21: '🏅 Το μικρότερο μήκος για το κορδόνι ενός αθλητικού παπουτσιού (AIME 2014)', 22: '🏅 Ο πιο κοντινός στο 1000 ακέραιος με δύο συνθήκες διαιρετότητας', 24: 'Χρυσό σε φοιτητές του Πανεπιστημίου Πατρών στην 8η Μαθηματική Ολυμπιάδα SEEMOUS 2014', 25: '🏅 Διαγωνισμοί: Οκταψήφιοι αριθμοί με διαφορετικά ψηφία, πολλαπλάσια του 9', 26: '🏅 Διαγωνισμοί: Πολύγωνα με γωνίες θ, 2θ, 3θ, ..., Νθ', 27: '🧮 Ανισότητες - 321η', 28: 'Αποτελέσματα διαγωνισμού Αρχιμήδη 2014', 29: '🏅 Διαγωνισμοί: Γινόμενα γραμμών και στηλών σε σκακιέρα 2007×2007', 31: '🏅 Διαγωνισμοί: Μέγιστος αριθμός κύκλων σε κυκλικό δακτύλιο', 32: 'Ο κ. Μάριος ο μαθηματικός', 33: 'Ο αρχιμάγειρας και οι δύο βοηθοί', 34: 'Μαθήματα προετοιμασίας για μαθηματική ολυμπιάδα SEEMOUS 2014', 36: '🏅 Διαγωνισμοί: Ψηφιακό ρολόι - Πόσες φορές την ημέρα ώρες και λεπτά δίνουν τα δευτερόλεπτα;', 38: '🏅 Ουρανοξύστης με 1000 ορόφους και 5 ανελκυστήρες', 39: 'Μαθηματικοί Διαγωνισμοί 2: Ασκήσεις – Συνοπτική θεωρία', 40: '74ος Πανελλήνιος Μαθηματικός Διαγωνισμός "ΘΑΛΗΣ" (2013 - 2014) - Τα θέματα και οι λύσεις τους', 41: 'Το eisatopon εύχεται σε όλους τους μαθητές καλή επιτυχία αύριο στον «Θαλή»!', 42: '700 ασκήσεις για Μαθηματικούς διαγωνισμούς (επιπέδου Γυμνασίου)', 43: '🏅 7th SEEMOUS, Athens 21 - 25 March 2013 - Στιγμιότυπα', 44: "🏅 Ελληνική Μαθηματική Εταιρεία - Βράβευση μαθητών Δημοτικών σχολείων Β' Αθήνας (2013)", 46: '🏅 Η σημαία: Μία σημαία χωρίζεται σε τρεις ίσες λωρίδες και κάθε λωρίδα χωρίζεται σε ίσα μέρη', 47: '🏅 Διαγωνισμοί: Απλοποίηση παράστασης με διπλά ριζικά', 49: '🏅 Κρουαζιέρες: Πότε θα ξανασυναντηθούν τα τέσσερα πλοία στο λιμάνι της Λεμεσού;'}
D={0: 'Θέματα του διαγωνισμού «Ευκλείδης» της Ελληνικής Μαθηματικής Εταιρείας από παλαιότερα έτη, για όλες τις τάξεις από τη Β΄ Γυμνασίου έως τη Γ΄ Λυκείου.', 1: 'Σε μια τάξη 24 μαθητών οι 10 έχουν κινητό και στέλνουν sms ή κάρτες το Πάσχα. Πόσες κάρτες στάλθηκαν; Από την Κυπριακή Μαθηματική Ολυμπιάδα 2015.', 2: 'Παίρνουμε κάθε φορά τις μισές σοκολάτες και ακόμη μισή, τέσσερις φορές, και μένει μία. Πόσες σοκολάτες υπήρχαν αρχικά στο σακούλι;', 3: 'Ένα πρόβλημα από το Stanford Mathematics Tournament 2010: υπολογισμός κλάσματος με τιμές ενός πολυωνύμου τριών μεταβλητών στα 2009, 2010 και 2011.', 4: 'Τα τέσσερα θέματα της μαθηματικής ολυμπιάδας φοιτητών SEEMOUS 2015 στα ελληνικά: ανισότητα με ολοκλήρωμα, εξίσωση, πίνακες και σύγκλιση σειράς.', 5: 'Η ανακοίνωση για τον Πανελλήνιο Μαθηματικό Διαγωνισμό «Καγκουρό 2015»: η ημερομηνία, η ώρα και η διάρκεια της εξέτασης.', 6: 'Τρεις μη αρνητικοί ακέραιοι έχουν άθροισμα 10. Ποια είναι η μέγιστη τιμή του γινομένου τους συν τα γινόμενά τους ανά δύο;', 7: 'Να αποδειχθεί ότι κάθε έτος έχει μία Τρίτη και 13. Ένα θέμα για τη Β΄ Γυμνασίου από τον Παγκύπριο Μαθηματικό Διαγωνισμό 2015.', 10: 'Τα θέματα και οι ενδεικτικές λύσεις του 75ου πανελλήνιου μαθητικού διαγωνισμού «Ο Ευκλείδης» της 17ης Ιανουαρίου 2015.', 11: 'Το βιβλίο The Contest Problem Book VI της Μαθηματικής Ένωσης της Αμερικής, με τα θέματα των διαγωνισμών AHSME των ετών 1989-1994.', 12: 'Τα χταπόδια με 7 πόδια λένε ψέματα, ενώ όσα έχουν 6 ή 8 λένε την αλήθεια. Από τις δηλώσεις τεσσάρων χταποδιών, πόσα πόδια έχει το κόκκινο;', 13: 'Η Ζωή περνά τις ξακουστές γέφυρες του ποταμού Adige στη Βερόνα και επιστρέφει στον σταθμό. Πόσες φορές μπορεί να διέσχισε το ποτάμι;', 14: 'Τρία νησιά συνδέονται με δύο γέφυρες. Αν η Άντρεα ξεκινήσει από το Α και διασχίσει συνολικά 20 γέφυρες, πόσες διαδρομές είναι δυνατές;', 16: 'Δύο αδέλφια προσθέτουν τρεις πλευρές του ίδιου ορθογωνίου και βρίσκουν 88 cm και 80 cm. Ποια είναι η περίμετρος του ορθογωνίου;', 17: 'Φωτογραφίες από τη διεξαγωγή των μαθηματικών διαγωνισμών «Θαλής» και «Η Υπατία» στη Βέροια τον Νοέμβριο του 2014.', 18: 'Τα θέματα και οι λύσεις του 75ου πανελλήνιου μαθητικού διαγωνισμού «Ο Θαλής», που έγινε το Σάββατο 1 Νοεμβρίου 2014.', 19: 'Δύο ποδηλάτες που απέχουν 344 χιλιόμετρα κινούνται ο ένας προς τον άλλο και συναντιούνται σε 4 ώρες. Να βρεθούν οι ταχύτητές τους.', 20: 'Άσκηση γεωμετρίας με εφαπτόμενες κύκλου σε τρία σημεία του και τις τομές τους: να αποδειχθεί ότι δύο ευθείες είναι κάθετες.', 21: 'Ένα κορδόνι περνά σταυρωτά από τις 8 τρύπες ενός αθλητικού παπουτσιού. Ποιο είναι το μικρότερο δυνατό μήκος του; Πρόβλημα από τον AIME 2014.', 22: 'Ποιος ακέραιος πιο κοντά στο 1000 διαιρείται με το 13, ενώ αν του προσθέσουμε 5 διαιρείται με το 17;', 24: 'Ένα χρυσό, δύο αργυρά και δύο χάλκινα μετάλλια για τους φοιτητές του Μαθηματικού Πατρών στον διαγωνισμό SEEMOUS 2014 στο Ιάσιο.', 25: 'Πρόβλημα από το Καγκουρό 2009: πόσοι οκταψήφιοι με διαφορετικά, μη μηδενικά ψηφία είναι πολλαπλάσια του 9 σε σχέση με το σύνολό τους;', 26: 'Πρόβλημα από το Καγκουρό 2009: για πόσες τιμές του Ν υπάρχει Ν-γωνο με γωνίες θ, 2θ, 3θ, ..., Νθ, όλες μικρότερες από 180°;', 27: 'Δύο ανισότητες για θετικούς αριθμούς a, b, c με abc ≥ 1, από το Μαθηματικό Φεστιβάλ του Κιέβου 2007.', 28: 'Οι μαθητές Γυμνασίου και Λυκείου που διακρίθηκαν στην 31η Εθνική Μαθηματική Ολυμπιάδα «Ο Αρχιμήδης», στις 22 Φεβρουαρίου 2014.', 29: 'Σκακιέρα 2007×2007 με αριθμούς 1 ή -1: να αποδειχθεί ότι το άθροισμα των γινομένων γραμμών και στηλών δεν είναι μηδέν. Αρχιμήδης 2007.', 31: 'Πόσοι το πολύ κύκλοι ακτίνας r χωρούν, χωρίς επικαλύψεις, σε κυκλικό δακτύλιο με ακτίνες R και R-2r, όταν R=11r; Αρχιμήδης 2007.', 32: 'Βρείτε τις ηλικίες των τριών παιδιών του κυρίου Μάριου από τα κεράκια στις τούρτες και έναν τέλειο κύβο. Μαθηματική Σκυταλοδρομία 2014.', 33: 'Με δύο κλεψύδρες, των 9 και των 13 λεπτών, πώς μετράμε ακριβώς 35 και 17 λεπτά; Πρόβλημα από τη Μαθηματική Σκυταλοδρομία 2014.', 34: 'Πρόγραμμα μαθημάτων προετοιμασίας της ΕΜΕ για τη φοιτητική μαθηματική ολυμπιάδα SEEMOUS 2014, 5-9 Μαρτίου στη Ρουμανία.', 36: 'Ένα ψηφιακό ρολόι δείχνει ώρες, λεπτά και δευτερόλεπτα: πόσες φορές την ημέρα ισχύει h + m = s; Πρόβλημα από τον HMMT 2013.', 38: 'Ουρανοξύστης με 1000 ορόφους και 5 ανελκυστήρες: σε ποιους ορόφους φθάνουν οι 4 από αυτούς; Κυπριακός Επαρχιακός Διαγωνισμός 2013.', 39: 'Παρουσίαση του βιβλίου «Μαθηματικοί Διαγωνισμοί 2» για μαθητές που προετοιμάζονται για διαγωνισμούς, με απόσπασμα από τον πρόλογο.', 40: 'Τα θέματα και οι λύσεις του 74ου Πανελλήνιου Μαθητικού Διαγωνισμού στα Μαθηματικά «Ο Θαλής» 2013 - 2014.', 41: 'Ευχές στους μαθητές για τον 74ο Πανελλήνιο Μαθητικό Διαγωνισμό «Ο Θαλής», που διεξάγεται το Σάββατο 19 Οκτωβρίου 2013.', 42: 'Συλλογή 700 ασκήσεων σε επτά τεύχη για μαθητές Γυμνασίου που κάνουν τα πρώτα βήματά τους στους μαθηματικούς διαγωνισμούς.', 43: 'Βίντεο με στιγμιότυπα από την 7η φοιτητική μαθηματική ολυμπιάδα SEEMOUS, που έγινε στην Αθήνα τον Μάρτιο του 2013.', 44: "Βίντεο από τη βράβευση μαθητών Δημοτικού της Β' Αθήνας στον διαγωνισμό «Παιχνίδι και Μαθηματικά» της ΕΜΕ, στις 8 Ιουνίου 2013.", 46: 'Μία σημαία χωρίζεται σε τρεις ίσες λωρίδες και κάθε λωρίδα σε ίσα μέρη. Τι μέρος της σημαίας αποτελούν τα λευκά μέρη;', 47: 'Να απλοποιηθεί ένα άθροισμα τριών διπλών ριζικών με √5, √7 και √35. Πρόβλημα από την IBM Research (2000).', 49: 'Τέσσερα κρουαζιερόπλοια ξεκινούν μαζί από τη Λεμεσό, με κρουαζιέρες 3, 5, 6 και 10 ημερών. Σε πόσες μέρες θα ξανασυναντηθούν;'}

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
