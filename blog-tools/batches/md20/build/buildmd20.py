"""md20: Μαθηματικοί διαγωνισμοί 12/2011–6/2012."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={5: 'Νεκροί σύνδεσμοι: 5/5 (hms.gr)', 6: 'Νεκροί σύνδεσμοι: 211/211 (amc.maa.org → γενική σελίδα maa.org)', 12: 'Νεκροί σύνδεσμοι: 214/219 (goo.gl → dl.dropbox.com 404)', 14: 'Διπλότυπο της 3776901277789042430 (a53)', 15: 'Νεκροί σύνδεσμοι: 15/15 (mathchan.gr)', 17: 'Νεκροί σύνδεσμοι: 34/34 (purplecomet.org ανοίγει την αρχική)', 22: 'Νεκροί σύνδεσμοι: 8/8 (kangaroo.edu.pk)', 27: 'Νεκροί σύνδεσμοι: 2/2 (cms.org.cy)', 32: 'Νεκρός μοναδικός σύνδεσμος: φόρμα αίτησης 2012 (hms.gr)', 39: 'Διπλότυπο της 3272642696839007000 (a61)', 41: 'Διπλότυπο της 5005803143299492816 (g111)', 45: 'Διπλότυπο της 1511728655245446994 (a40)'}
DRAFT={13: 'Ονόματα μαθητών χωρίς πηγή· η επικεφαλίδα γράφει Ημαθία, το κείμενο Καβάλα', 29: 'Μόνο εικόνες στα αγγλικά· η δεύτερη έχει λάθος συνθήκη ισότητας (λάθος και στο πρωτότυπο Pi in the Sky 2)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md20_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md20_img.json')).items()}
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
TITLE={0: '🏅 Τριάδες θετικών ακεραίων με ακέραιο άθροισμα τριών ριζών του 2006', 1: '🏅 Εξίσωση με παραγοντικά: a! b! = a! + b! + c!', 2: '🧮 Τριώνυμα με ακέραιους συντελεστές: Ρ(α) = β και Ρ(β) = α', 3: '🏅 Απλοποίηση του κλάσματος 2121212121210/1121212121211', 4: '🧮 Παράσταση με τις ρίζες τριτοβάθμιας εξίσωσης (Harvard-MIT 2006)', 7: '🏅 Δεξαμενή φυσικού αερίου με δύο παροχές: Σε πόσες μέρες θα γεμίσει;', 8: '🏅 Αυτοκίνητο αντίκα: Ποια ήταν η αξία του το έτος 2010;', 9: '🏅 Κεκλιμένο ενυδρείο: Πόσα λίτρα νερό χωράει;', 10: '🏅 1ο Βραβείο στο Διαγωνισμό "Μαθηματικής και Λογικής Σκέψης" ACALC 2012', 11: '🏅 Τέσσερις αριθμοί με επτά αθροίσματα τέλεια τετράγωνα', 16: '🧮 Ανισότητα με γινόμενο τριών αθροισμάτων τετραγώνων', 18: '🏅 Τελική κατάταξη για τη Βαλκανική Μαθηματική Ολυμπιάδα και τη Βαλκανική Νέων 2012', 19: '🏅 Τρία χωριά σε ισόπλευρο τρίγωνο: Πού πρέπει να χτιστεί το σχολείο;', 20: '🏅 Παγκόσμιο ρεκόρ στα 100 μέτρα: Με πόσα χιλιόμετρα την ώρα έτρεχε;', 21: '🧮 Πολυώνυμο με P(x) = P(0) + P(1)x + P(2)x²: Να βρεθεί το P(3)', 23: '🏅 Ποια γραφική παράσταση αντιστοιχεί στην εξίσωση με απόλυτες τιμές;', 24: '🏅 Εκπαιδευτικό συνέδριο: Κατανομή 250 συνέδρων σε πέντε ομοσπονδίες', 25: '🏅 Αποτελέσματα της ελληνικής ομάδας στον SEEMOUS 2012', 26: '🏅 Πόσοι μαθητές και μαθήτριες έχει το σχολείο; Πρόβλημα με λόγους', 28: '📚 Βιβλίο: A friendly Mathematics Competition', 30: '🏅 Ποιος από τους πέντε αριθμούς είναι πρώτος;', 31: 'Λάστιχο για πότισμα', 33: '🧮 Ο μεγαλύτερος όρος υπακολουθίας της 11, 32, 54, 78, 106, 142, 194, …', 34: '🏅 Καταδίωξη μοτοσικλετιστή: σε πόση ώρα θα τον φτάσει ο αστυνομικός;', 35: '🏅 Επίδοση μαθητών σε μαθηματικούς διαγωνισμούς (ΙΙ)', 36: '🏅 Επίδοση μαθητών σε μαθηματικούς διαγωνισμούς (Ι)', 37: '🧮 Ανισότητα με a + b + c = 1: (1 + a)(1 + b)(1 + c) ≥ 8(1 − a)(1 − b)(1 − c)', 38: '🧮 Σύστημα τριών εξισώσεων με παράμετρο (RMO 1992, Ινδία)', 40: 'Γρίφος με καθρέφτη: μπορείτε να δείτε τα παπούτσια σας;', 42: '🔢 Άθροισμα Τετραγώνων από το 1 έως το 100: Πόσο Κάνει 1² + 2² + … + 100²;', 43: 'Άθροισμα κύβων από το 1 έως το 100', 44: 'Μαραθώνιος: γίνεται μέση ταχύτητα 16 km/h μετά από πρώτο μισό με 8 km/h;', 46: 'Τελευταία δέκα ψηφία του 1¹ + 2² + ⋯ + 1000¹⁰⁰⁰', 47: '🏅 Η γωνία του υαλοκαθαριστήρα (Καγκουρό 2011)', 48: '🏅 Εξάγωνα με ίσα αθροίσματα στα άκρα: ποιος αριθμός είναι στη θέση x; (Καγκουρό 2011)', 49: '🏅 Γινόμενο άπειρων εμφωλευμένων ριζών με το 56'}
D={0: 'Για ποιες τριάδες θετικών ακεραίων x, y, z είναι ακέραιος ο αριθμός √(2006/(x+y)) + √(2006/(y+z)) + √(2006/(z+x));', 1: 'Να βρεθούν όλες οι τριάδες των μη αρνητικών ακεραίων a, b, c που ικανοποιούν την ισότητα a! b! = a! + b! + c!.', 2: 'Να βρεθούν τα πολυώνυμα Ρ(x) = αx² + βx + γ με ακέραιους συντελεστές, για τα οποία ισχύει Ρ(α) = β και Ρ(β) = α, με α διαφορετικό του β.', 3: 'Μια άσκηση για το Γυμνάσιο: να απλοποιηθεί το κλάσμα με αριθμητή 2121212121210 και παρονομαστή 1121212121211.', 4: 'Αν a, b, c είναι οι ρίζες της x³ - 9x² + 11x - 1 = 0 και s = √a + √b + √c, να βρεθεί η τιμή της παράστασης s⁴ - 18s² - 8s.', 7: 'Δύο παροχές γεμίζουν μαζί μια δεξαμενή φυσικού αερίου σε 12 μέρες. Σε πόσες θα γεμίσει, αν η μία κλείσει μετά από 2 μέρες;', 8: 'Η τιμή ενός αυτοκινήτου μειώνεται 10% τον χρόνο από το 1970 ως το 1990 και μετά αυξάνεται 10%. Ποια ήταν η αξία του το 2010;', 9: 'Πόσα λίτρα νερό περιέχει το ενυδρείο του σχήματος, όταν είναι γεμάτο; Ένα πρόβλημα με εικόνα για το Δημοτικό.', 10: 'Τρεις μαθητές κατέκτησαν την πρώτη θέση στον Διαγωνισμό Μαθηματικής και Λογικής Σκέψης ACALC 2012, στο Κολλέγιο Ανατόλια.', 11: 'Να βρεθούν τέσσερις θετικοί ακέραιοι, ώστε το άθροισμά τους και τα αθροίσματά τους ανά δύο να είναι όλα τέλεια τετράγωνα.', 13: 'Εκδήλωση βράβευσης των μαθητών του νομού Καβάλας που διακρίθηκαν στους διαγωνισμούς της ΕΜΕ, την 1η Απριλίου 2012.', 14: 'Αν για τους ακέραιους a, b, c ισχύουν a² + 2bc = 1 και b² + 2ca = 2012, ποιες είναι οι πιθανές τιμές της παράστασης c² + 2ab;', 16: 'Να αποδειχθεί ότι (a² + x²)(b² + y²)(c² + z²) ≥ (ayz + bzx + cxy - xyz)² για μη αρνητικούς αριθμούς. Πρόβλημα του Titu Andreescu.', 18: 'Η τελική κατάταξη της ΕΜΕ για τις ελληνικές ομάδες στη Βαλκανική Μαθηματική Ολυμπιάδα και στη Βαλκανική Ολυμπιάδα Νέων του 2012.', 19: 'Τρία χωριά με 100, 200 και 300 μαθητές βρίσκονται στις κορυφές ισόπλευρου τριγώνου. Πού συμφέρει να χτιστεί το σχολείο;', 20: 'Ο Usain Bolt έτρεξε τα 100 μέτρα σε 9,58 δευτερόλεπτα. Με πόσα χιλιόμετρα την ώρα έτρεχε;', 21: 'Για πολυώνυμο P ισχύει P(x) = P(0) + P(1)x + P(2)x² και P(-1) = 1. Να βρεθεί η τιμή P(3). Από τον διαγωνισμό Harvard-MIT.', 23: 'Ποια από τις πέντε γραφικές παραστάσεις αντιστοιχεί στην εξίσωση (x - |x|)² + (y - |y|)² = 4; Πρόβλημα Καγκουρό 2010.', 24: 'Πέντε ομοσπονδίες στέλνουν 250 συνέδρους, ανάλογα με τον αριθμό των μελών τους. Πόσους θα στείλει η καθεμία;', 25: 'Οι οκτώ φοιτητές της ελληνικής ομάδας στον μαθηματικό διαγωνισμό SEEMOUS 2012 στη Βουλγαρία, με τις βαθμολογίες και τα μετάλλιά τους.', 26: 'Από τον λόγο μαθητών προς μαθήτριες πριν και μετά τις απουσίες, βρείτε πόσοι μαθητές και μαθήτριες φοιτούν στο σχολείο. Πρόβλημα από την Κύπρο.', 28: 'Το βιβλίο A Friendly Mathematics Competition, με υπότιτλο 35 Years of Teamwork in Indiana, διαθέσιμο για ανάγνωση μέσω συνδέσμου.', 29: 'Η ανισότητα αναδιάταξης για τριάδες πραγματικών αριθμών, με απόδειξη, λυμένα παραδείγματα και προτεινόμενα προβλήματα, στα αγγλικά.', 30: 'Μόνο ένας από τους αριθμούς 999.991, 999.973, 999.983, 1.000.001 και 7.999.973 είναι πρώτος. Μπορείτε να βρείτε ποιος;', 31: 'Ο πωλητής μπέρδεψε τα μέτρα με τα εκατοστά του λάστιχου. Από όσο περίσσεψε, βρείτε το πραγματικό μήκος. Πρόβλημα διαγωνισμού από την Κύπρο.', 33: 'Δίνεται η ακολουθία 11, 32, 54, 78, 106, … και ζητείται ο μεγαλύτερος όρος υπακολουθίας με όρους μικρότερους από το άθροισμα των δύο προηγούμενων.', 34: 'Μοτοσικλετιστής τρέχει με 80 km/h και ο αστυνομικός ξεκινά τρία λεπτά αργότερα με 100 km/h. Πότε και πού θα τον φτάσει;', 35: 'Εργασία για την επίδοση μαθητών Ε΄ και Στ΄ Δημοτικού του νομού Κοζάνης στον διαγωνισμό «Μαθηματικά της Φύσης και της Ζωής».', 36: 'Εργασία για την επίδοση μαθητών Ε΄ και Στ΄ Δημοτικού Φλώρινας και Καστοριάς στον διαγωνισμό «Μαθηματικά της Φύσης και της Ζωής» το 2009.', 37: 'Αν a, b, c είναι θετικοί αριθμοί με άθροισμα 1, να αποδειχθεί ότι (1 + a)(1 + b)(1 + c) ≥ 8(1 − a)(1 − b)(1 − c).', 38: 'Ένα σύστημα τριών εξισώσεων με αγνώστους x, y, z, που ζητείται να λυθεί συναρτήσει της παραμέτρου Α. Θέμα του διαγωνισμού RMO 1992.', 39: 'Δίνονται δύο αθροίσματα κλασμάτων Α και Β με παρονομαστές γινόμενα ακεραίων έως το 2012 και ζητείται το πηλίκο Α/Β.', 40: 'Ο καθρέφτης αρχίζει 1 μέτρο πάνω από το δάπεδο και το μάτι σας είναι στο 1,5 μέτρο. Από ποια απόσταση θα δείτε τα παπούτσια σας;', 41: 'Σε ισοσκελές τρίγωνο ABC με BD = 2DC και ∠BPD = ∠BAC, να αποδειχθεί ότι η γωνία BAC είναι διπλάσια της DPC.', 42: 'Πόσο είναι το άθροισμα των τετραγώνων από το 1 έως το 100; Υπολογισμός με τον κλειστό τύπο, με υπόδειξη και αναλυτική λύση.', 43: 'Πόσο κάνει το άθροισμα των κύβων των ακεραίων από το 1 έως το 100; Βρείτε το χωρίς να προσθέσετε τους 100 όρους έναν προς έναν.', 44: 'Μαραθωνοδρόμος τρέχει τη μισή διαδρομή με 8 km/h. Μπορεί να πετύχει μέση ταχύτητα 16 km/h σε ολόκληρο τον μαραθώνιο;', 45: 'Υπάρχει πολυώνυμο με ακέραιους συντελεστές για το οποίο f(7) = 11 και f(11) = 13; Εξετάστε αν οι δύο συνθήκες συμβιβάζονται.', 46: 'Ποια είναι τα τελευταία δέκα ψηφία του αθροίσματος 1¹ + 2² + 3³ + … + 1000¹⁰⁰⁰; Υπόδειξη και απάντηση με υπόλοιπα ως προς το 10¹⁰.', 47: 'Ο καθαριστήρας και ο μοχλός σύνδεσης έχουν ίσο μήκος και σχηματίζουν γωνία α. Να βρεθεί η γωνία β του σχήματος. Θέμα Καγκουρό 2011.', 48: 'Σε κάθε κουκκίδα του σχήματος μπαίνει αριθμός ώστε όλα τα ευθύγραμμα τμήματα να έχουν ίσο άθροισμα άκρων. Ποιος αριθμός είναι στη θέση x;', 49: 'Να υπολογιστεί το γινόμενο δύο παραστάσεων με άπειρες εμφωλευμένες ρίζες του 56, η μία με πρόσθεση και η άλλη με αφαίρεση.'}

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
