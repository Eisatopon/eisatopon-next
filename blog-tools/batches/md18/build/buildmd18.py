"""md18: Μαθηματικοί διαγωνισμοί 12/2012–5/2013."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={2: 'Νεκροί σύνδεσμοι: 3/3 αρχεία hms.gr (προκριματικοί 2013)', 16: 'Νεκρός μοναδικός σύνδεσμος (hms-volos.gr), χωρίς άλλο περιεχόμενο', 19: 'Νεκροί σύνδεσμοι: 7/7 αρχεία 1lyk-dramas.dra.sch.gr', 23: 'Διπλότυπο της 2401805525856231164 (md5)', 24: 'Διπλότυπο της 7167496177052114859 (sy8)', 38: 'Νεκροί σύνδεσμοι: 6/6 (cms.org.cy)'}
DRAFT={18: 'Λάθος εκφώνηση: τα Α και Β είναι το ίδιο σημείο και δεν λέει τι ελαχιστοποιείται· δεν βρέθηκε πηγή', 26: 'Ληγμένη ανακοίνωση 2013, 2/2 νεκροί σύνδεσμοι· έχει κανονικό κείμενο, αποφασίζει ο χρήστης', 39: 'Νεκρός μοναδικός σύνδεσμος (cms.org.cy)· πιθανό αντίγραφο στο web.archive.org που δεν ελέγχθηκε'}
DELS=dict(SKIP)
EXTDEL={'6836829383413567667': 'Διπλότυπο της 4774926593940482341 (md18#33, πλήρης με 4 θέματα· αυτή έχει 2)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md18_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md18_img.json')).items()}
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
TITLE={0: '📚 International Mathematics Tournament of Towns: 1997-2002 (Book 5)', 1: '🏅 University of Wisconsin - Talent search contest', 3: '🏅 ΔΙΑΓΩΝΙΣΜΟΣΔΙΑΓΩΝΙΣΜΟΣ...: Ποιο γράμμα βρίσκεται στη 2011η θέση;', 4: "🏅 Διακριθέντες Τοπικού διαγωνισμού Στ' Δημοτικού 2012-2013 (Χανιά)", 5: '🏅 Δενδροφύτευση: Ένα μικρό πάρκο έχει ορθογώνιο σχήμα με διαστάσεις 20 m και 12 m', 6: '🏅 Σύστημα σχημάτων: Ποιον αριθμό αντιπροσωπεύει ο πράσινος σταυρός;', 7: '🏅 Βρείτε τον κανόνα του πίνακα και το άθροισμα Α + Β', 8: '🏅 Ελληνική Μαθηματική Εταιρεία - Τελική κατάταξη για τις Εθνικές μας ομάδες', 9: '🏅 Αριθμοί με κενά: Ποιος αριθμός βρίσκεται στη 2011η θέση;', 10: '🧩 Κρυπτάριθμος: PURPLE + COMET + MEET = ZZZZZZ', 11: '🏅 7η Μαθηματική Ολυμπιάδα για Φοιτητές Πανεπιστημίων της Νοτιοανατολικής Ευρώπης (SEEMOUS 2013)', 12: '🏅 IB Mathematics Higher Level Sample Questions', 13: '🏅 Βίντεο από την 7η SEEMOUS (Αθήνα, 21-25 Μαρτίου 2013)', 14: '🏅 Δέκα θετικοί ακέραιοι στη σειρά: Ποιος είναι ο πέμπτος αριθμός;', 15: '🏅 Οκτάκτινο αστέρι: Ποιο είναι το εμβαδόν της πράσινης επιφάνειας;', 17: '🏅 GRE Mathematics Test - Practice Book', 20: '🏅 Βράβευση μαθητών για το διαγωνισμό "Ευκλείδης" 2013', 21: '🏅 Διαγράψτε 20 ψηφία από τον αριθμό 123...99100 για τον μεγαλύτερο δυνατό αριθμό', 22: '🏅 Μαθηματικός Διαγωνισμός "Καραθεοδωρή" 2013 (Α΄ Γυμνασίου) - Τα ονόματα των επιτυχόντων', 25: '🏅 Διαγωνισμοί: Αλλαγή ΦΠΑ στην τιμή ενός iPad και χρυσά δαχτυλίδια', 27: '🏅 Διαγωνισμοί: Εκδρομή στη Λευκωσία', 28: '🏅 Διαγωνισμοί: Ανισότητα για έξι θετικούς ακεραίους με άθροισμα S', 29: '🏅 Διαγωνισμοί: Γειτονικοί αριθμοί', 30: '🧮 Άλγεβρα: Ο όρος a₅₁₃ μιας αναδρομικής ακολουθίας', 31: '🏅 Διαγωνισμοί: Πότε 21 αριθμοί είναι όλοι θετικοί', 32: '🏅 Διαγωνισμοί: Μια παράσταση με √5 που είναι πάντα ακέραιος', 33: "Β' Λυκείου: Πανελλήνιος Μαθηματικός Διαγωνισμός 1986", 34: '🏅 Γινόμενο ψηφίων: Αν προσθέσουμε τα ψηφία ενός επταψήφιου αριθμού παίρνουμε άθροισμα 6', 35: '🏅 Διαγωνισμοί: Πόσες μπλε μπάλες υπάρχουν στο καλάθι;', 36: '🏅 Καρότσια: Έξω από ένα πολυκατάστημα υπάρχουν δύο σειρές καρότσια σφικτά δεμένα μεταξύ τους', 37: '🏅 Διαγωνισμοί: Πλήθος κωδικών με μαύρες και άσπρες λωρίδες', 40: 'Ελάχιστη τιμή αθροίσματος αποστάσεων σε ορθογώνιο τρίγωνο', 41: '🏅 Διαγωνισμοί: Ποιος αριθμός δεν μπαίνει στις πλευρές του πενταγώνου;', 42: '🏅 Διαγωνισμοί: 100 δρομείς και οι λανθασμένες απαντήσεις τους', 43: '🏅 Διαγωνισμοί: Τα μήκη δύο τραίνων που συναντιούνται', 44: '🏅 Αλυσίδα: Ένας χρυσοχόος έχει 12 κομμάτια αλυσίδας με δύο ενώσεις', 45: '🏅 Καν, Γκα και Ρου: Με ποια σειρά τερμάτισαν στη μαραθώνια κούρσα;', 46: '🏅 Διαγωνισμοί: Ο Δάνος και η Μαίρη στρίβουν νόμισμα', 47: '🏅 Τρεις φίλοι έχουν συνολικά 178 ευρώ: πόσα έχει ο καθένας;', 48: '🏅 Τι ώρα είναι; Τα τέσσερα λανθασμένα ρολόγια του Βασίλη', 49: '🏅 Διαγωνισμοί: Ο Αδάμος και ο Μιχάλης'}
D={0: 'Το πέμπτο βιβλίο της σειράς International Mathematics Tournament of Towns, με τα θέματα του διαγωνισμού των ετών 1997-2002.', 1: 'Τα θέματα του μαθηματικού διαγωνισμού Talent Search του Πανεπιστημίου του Wisconsin από το 1994 έως το 2012.', 3: 'Η λέξη ΔΙΑΓΩΝΙΣΜΟΣ γράφεται ξανά και ξανά χωρίς κενά. Ποιο γράμμα βρίσκεται στη 2011η θέση; Από κυπριακό διαγωνισμό Δημοτικού.', 4: 'Οι μαθητές που διακρίθηκαν στον τοπικό μαθηματικό διαγωνισμό της Στ΄ Δημοτικού στα Χανιά το σχολικό έτος 2012-2013.', 5: 'Πόσα δεντράκια θα φυτευτούν περιμετρικά σε ορθογώνιο πάρκο 20 επί 12 μέτρων, αν απέχουν 1 μέτρο; Κυπριακή Μαθηματική Ολυμπιάδα 2013.', 6: 'Τρίγωνα, τετράγωνα και σταυροί σε δύο ισότητες: ποιον αριθμό αντιπροσωπεύει ο σταυρός; Κυπριακή Μαθηματική Ολυμπιάδα 2013.', 7: 'Οι αριθμοί γράφονται σε έναν πίνακα με συγκεκριμένο κανόνα. Ποιο είναι το άθροισμα Α + Β; Κυπριακή Μαθηματική Ολυμπιάδα 2013.', 8: 'Η τελική κατάταξη της ΕΜΕ για τις ελληνικές ομάδες στην 30ή Βαλκανική Μαθηματική Ολυμπιάδα και στη 17η Βαλκανική Νέων του 2013.', 9: 'Ο Μιχάλης γράφει τρεις αριθμούς και αφήνει πίσω έναν, μετά δύο, μετά τρεις και συνεχίζει έτσι. Ποιος αριθμός είναι στη 2011η θέση;', 10: 'Ένας κρυπτάριθμος από τον διαγωνισμό Purple Comet 2008: PURPLE + COMET + MEET = ZZZZZZ. Ποιος αριθμός αντιστοιχεί στη λέξη MEET;', 11: 'Το δελτίο τύπου της ΕΜΕ για τα 4 χρυσά, 5 αργυρά και 17 χάλκινα μετάλλια των Ελλήνων φοιτητών στη μαθηματική ολυμπιάδα SEEMOUS 2013.', 12: 'Δείγματα ερωτήσεων στα Μαθηματικά Higher Level του International Baccalaureate (IB), σε έγγραφο διαθέσιμο στο Scribd.', 13: 'Βίντεο από την 7η μαθηματική ολυμπιάδα φοιτητών SEEMOUS, που έγινε στην Αθήνα από τις 21 έως τις 25 Μαρτίου 2013.', 14: 'Δέκα θετικοί ακέραιοι σε σειρά, με άθροισμα 20 για κάθε τρεις διαδοχικούς. Αν ο πρώτος είναι 2 και ο ένατος 8, ποιος είναι ο πέμπτος;', 15: 'Σε ένα οκτάκτινο αστέρι κάθε γκρι τετράγωνο έχει εμβαδόν 1. Να βρεθεί το εμβαδόν της πράσινης επιφάνειας.', 17: 'Το βιβλίο εξάσκησης της ETS για το GRE Mathematics Test, με ένα πλήρες τεστ και συμβουλές για την εξέταση.', 20: 'Οι μαθητές που βραβεύτηκαν στον 73ο Πανελλήνιο Μαθητικό Διαγωνισμό στα Μαθηματικά «Ο Ευκλείδης» το 2013, από Γυμνάσια και Λύκεια.', 21: 'Ποια 20 ψηφία πρέπει να διαγραφούν από τον αριθμό 123456789101112...99100, ώστε να μείνει ο μεγαλύτερος δυνατός αριθμός;', 22: 'Οι επιτυχόντες του Ημαθιώτικου Μαθηματικού Διαγωνισμού «Καραθεοδωρή» 2013 για μαθητές της Α΄ Γυμνασίου, από τέσσερις νομούς.', 25: 'Δύο προβλήματα Σκυταλοδρομίας 2013 για το Γυμνάσιο: η νέα τιμή ενός iPad μετά την αλλαγή του ΦΠΑ και το πλήθος δαχτυλιδιών από 1000 γραμμάρια χρυσού.', 27: 'Πρόβλημα συνόλων από τον Επαρχιακό Διαγωνισμό της ΚΥ.Μ.Ε. 2012: πόσα από τα 80 παιδιά μιας εκδρομής στη Λευκωσία δεν πήγαν σε κανένα αξιοθέατο;', 28: 'Να αποδειχθεί μια ανισότητα για έξι θετικούς ακεραίους, καθένας τουλάχιστον 2, με άθροισμα S, και να βρεθεί πότε ισχύει η ισότητα.', 29: 'Αριθμοί γραμμένοι σε κύκλο, που συνδέονται με τους γειτονικούς τους: δύο ερωτήματα για το άθροισμά τους από το Berkeley Math Circle 2003.', 30: 'Μια ακολουθία ορίζεται αναδρομικά με τετραγωνική ρίζα και πρώτο όρο το 1. Ζητείται ο όρος με δείκτη 513, από το Online Math Open 2013.', 31: 'Σε 21 αριθμούς, το άθροισμα οποιωνδήποτε 10 είναι μικρότερο από το άθροισμα των υπόλοιπων 11. Τότε όλοι οι αριθμοί είναι θετικοί.', 32: 'Να αποδειχθεί ότι μια παράσταση με δυνάμεις των 1+√5 και 1-√5 είναι ακέραιος για κάθε φυσικό αριθμό n. Berkeley Math Circle 1998.', 33: 'Τα τέσσερα θέματα της Β΄ Λυκείου στον Πανελλήνιο Μαθηματικό Διαγωνισμό 1986: γεωμετρία, περιγεγραμμένο πεντάγωνο, σύστημα και εξίσωση.', 34: 'Τα ψηφία ενός επταψήφιου αριθμού έχουν άθροισμα 6. Ποιο είναι το γινόμενό τους; Πρόβλημα από τον διαγωνισμό Καγκουρό 2012.', 35: 'Σε ένα καλάθι υπάρχουν μπλε, πράσινες και κόκκινες μπάλες. Από όσα ξέρουμε για κάθε επιλογή πέντε μπαλών, βρείτε πόσες είναι οι μπλε.', 36: 'Δύο σειρές με 10 και 20 καρότσια έχουν μήκος 2,9 και 4,9 μέτρα. Πόσο είναι το μήκος ενός καροτσιού; Πρόβλημα Καγκουρό 2010.', 37: 'Πόσοι διαφορετικοί κωδικοί προϊόντων συνολικού πλάτους 12 σχηματίζονται με εναλλασσόμενες μαύρες και άσπρες λωρίδες πλάτους 1 ή 2;', 39: 'Τα θέματα και οι λύσεις του Παγκύπριου Διαγωνισμού Μαθηματικών για την Ε΄ και ΣΤ΄ Δημοτικού, που έγινε στις 8 Δεκεμβρίου 2012.', 40: 'Δύο σημεία κινούνται στις κάθετες πλευρές ορθογώνιου τριγώνου. Ζητείται η ελάχιστη τιμή ενός αθροίσματος αποστάσεων ως προς τις πλευρές a και b.', 41: 'Στις πλευρές ενός πενταγώνου γράφονται φυσικοί αριθμοί με συνθήκες για τους κοινούς διαιρέτες τους. Ποιος αριθμός δεν μπορεί να εμφανιστεί;', 42: 'Εκατό δρομείς δηλώνουν τη θέση τους και οι απαντήσεις έχουν άθροισμα 4000. Ποιο είναι το ελάχιστο πλήθος λανθασμένων απαντήσεων;', 43: 'Δύο τραίνα περνούν ένα σημείο σε 8 και 12 δευτερόλεπτα και διασταυρώνονται σε 9. Τι συμπεραίνουμε για τα μήκη τους; Καγκουρό 2012.', 44: 'Ένας χρυσοχόος θέλει να ενώσει 12 κομμάτια αλυσίδας σε μία μεγάλη. Ποιος είναι ο μικρότερος αριθμός ενώσεων που πρέπει να ανοίξει;', 45: 'Ο Καν, ο Γκα και ο Ρου τρέχουν σε μαραθώνιο και τέσσερις θεατές κάνουν σωστές προβλέψεις. Βρείτε με ποια σειρά τερμάτισαν οι αθλητές.', 46: 'Ο Δάνος και η Μαίρη παίζουν 30 φορές κορώνα ή κεφαλή με έπαθλο γλυκά και καταλήγουν όπως ξεκίνησαν. Πόσες φορές κέρδισε ο Δάνος;', 47: 'Τρεις φίλοι έχουν μαζί 178 ευρώ και δύο υποθετικές ανταλλαγές εξισώνουν τα ποσά τους. Πόσα χρήματα έχει καθένας; Διαγωνισμός «Υπατία» 2012.', 48: 'Τέσσερα ρολόγια κάνουν λάθος κατά 2, 3, 4 και 5 λεπτά, μπροστά ή πίσω. Από τις ενδείξεις τους βρείτε ποια είναι η ακριβής ώρα.', 49: 'Ο Αδάμος και ο Μιχάλης ανεβαίνουν διαδοχικά στο ίδιο τραπέζι και συγκρίνουν τα ύψη τους. Πόσο ψηλό είναι το τραπέζι; Καγκουρό 2012.'}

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
