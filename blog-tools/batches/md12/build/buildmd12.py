"""md12: Μαθηματικοί διαγωνισμοί 4/2020–11/2022."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={9: 'Διπλότυπο της b221 «Ρεάλ Μαδρίτης – Μάντσεστερ Γιουνάιτεντ: Βρείτε το σκορ»', 19: 'Διπλότυπο της md8#23 (Tournament of Towns Toronto, ήδη καθαρισμένη)', 20: 'Διπλότυπο της b84 «Πέντε σπίτια / Σχολικό λεωφορείο»', 24: 'Διπλότυπο της g76 «Δυνατές τιμές του εμβαδού ενός ορθογωνίου R» (ίδιο πρόβλημα AMC)', 25: 'Διπλότυπο της md11#46 «Καγκουρό και μερικά κοάλα» (Kangaroo 2022 Cadet Q24, ήδη διορθωμένη)', 33: 'Διπλότυπο της g8 «Ημικύκλιο και διαδοχικές γωνίες 1°, 2°, 3°, …» (ίδιο πρόβλημα KöMaL)', 36: 'Νεκρό περιεχόμενο: λίστα συνδέσμων όπου 47 από τους 76 είναι νεκροί ή ανακατευθύνονται αλλού', 37: 'Διπλότυπο της md12#26 (ίδιο πρόβλημα Columbus State 2021· ο σύνδεσμος λύσεων μεταφέρθηκε στην #26)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md12_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md12_img.json')).items()}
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
TITLE={0: '🏅 Διαγωνισμοί: Ρομπότ σε αριθμογραμμή, 1 μπρος, 2 πίσω, 3 μπρος… (UK SMC 2011)', 1: '🏅 Κυπριακή Μαθηματική Εταιρεία: Επαρχιακός Διαγωνισμός Α΄, Β΄ και Γ΄ Γυμνασίου (2022)', 2: '🏅 Κυπριακή Μαθηματική Εταιρεία: Επαρχιακός Διαγωνισμός Ε΄ και ΣΤ΄ Δημοτικού (2022)', 3: '🏅 AIME 2022 II, Πρόβλημα 12: Ελάχιστο άθροισμα για δύο ελλείψεις με κοινό σημείο', 4: 'Θέματα και λύσεις του διαγωνισμού «Εύδημος» του παραρτήματος Δωδεκανήσου της ΕΜΕ (2022)', 5: '🏅 Πληθωρισμός και επιτόκιο: Ποια από τις δύο περιπτώσεις είναι πιο ευνοϊκή;', 6: 'ΕΜΕ Μαγνησίας: Θέματα και λύσεις του 12ου Τοπικού Διαγωνισμού Α΄ Γυμνασίου «ΘΑΛΗΣ 2022»', 7: 'Ε.Μ.Ε. Παράρτημα Κεντρικής Μακεδονίας: Θέματα και λύσεις «Μικρού Θαλή» 2022', 8: '83ος Πανελλήνιος Μαθηματικός Διαγωνισμός «Θαλής» για το 2022-2023 - ΤΑ ΘΕΜΑΤΑ', 10: '🏅 Kangaroo 2022: Ο μικρότερος δυνατός αριθμός θέσεων στο γήπεδο', 11: '🏅 Kangaroo 2012: Άθροισμα τετμημένων τομής 2012 παράλληλων ευθειών με την παραβολή', 12: '🏅 Διαγωνισμοί: Ψηφιακό ρολόι γυρισμένο ανάποδα, τι έδειχνε μιάμιση ώρα μετά;', 13: '🏅 83ος Πανελλήνιος Μαθητικός Διαγωνισμός στα Μαθηματικά «Ο ΘΑΛΗΣ», για το σχολικό έτος 2022-2023', 14: '🏅 Ποδηλάτης σε ημικύκλια: Πόσες ώρες για ένα μίλι αυτοκινητόδρομου;', 15: '🏅 Διαγωνισμοί: Ντεκαφεϊνέ καφές, πόση καφεΐνη είχε αρχικά το φλιτζάνι;', 16: '🏅 Διαγωνισμοί: Να βρεθεί ο αριθμός N από μια εξίσωση με a⁴ + b⁴', 17: 'University of Illinois: Math Contest Problems Archive', 18: '🏅 Διαγωνισμοί: Άπειρο γινόμενο με ημίτονα και συνημίτονα', 21: '🏅 Διαγωνισμοί: Πλήθος πραγματικών ριζών της f(f(χ)) = 0 για f(χ) = χ³ − 3χ + 1', 22: '🏅 Τα θέματα των εξετάσεων για τα Πρότυπα Γυμνάσια και Λύκεια (2022)', 23: '🏅 Διαγωνισμοί: Έξι διαδοχικοί άρτιοι, σχέση αθροισμάτων x και y', 26: 'Ευθεία από την αρχή των αξόνων χωρίζει τρίγωνο σε ισεμβαδικά μέρη (Columbus State 2021)', 27: 'Άθροισμα f(1)+…+f(2022) και f(1)+f(1/2)+…+f(1/2022) για f(x)=x²/(1+x²)', 28: 'Διαφορετικά στριφογυρίσματα', 29: 'Περίμετρος τριγώνου', 30: 'Δευτέρου βαθμού πολυώνυμο', 31: 'Διαφορετικές λύσεις', 32: '🏅 Διαγωνισμοί: 10.000 κύκλοι', 34: 'ΒΙΒΛΙΟ: Μαθη ...μαγικά για διαγωνισμούς', 35: 'Math Kangaroo Competition Levels 7 - 8, Problems with Solutions (playlist)', 38: 'Τουβλάκια με αριθμούς: πόσες διαφορετικές ακολουθίες 9 αριθμών; (Rice 2005)', 39: 'Problem of the Week - Just Sum Numbers', 40: '82ος Πανελλήνιος Μαθητικός Διαγωνισμός «Ο ΘΑΛΗΣ» (5 Νοεμβρίου 2021) - ΤΑ ΘΕΜΑΤΑ', 41: 'Το άθροισμα S των λύσεων της x^(2^√2) = √2^(2^x) (AMC 12B 2021)', 42: 'Δύο αδέλφια σαρώνουν στους μαθηματικούς διαγωνισμούς!', 43: '81ος Πανελλήνιος Διαγωνισμός στα Μαθηματικά "Ο ΘΑΛΗΣ" - ΤΑ ΘΕΜΑΤΑ', 44: '🏅 USA Contests: AIME Problems 1983 - 2020', 45: '🏅 Μαθηματικός Διαγωνισμός Ε.Μ.Ε. παραρτήματος Θεσσαλονίκης (1987)', 46: '🏅 Διαγωνισμοί: Σύγκριση πύργων', 47: 'Η τιμή P(1) για το P(x)=x³+x²−r²x−2020 με ρίζες r, s, t (HMMT 2020)', 48: 'United Kingdom Mathematics Trust: Grey Kangaroo 2019', 49: 'Πανρωσική Μαθηματική Ολυμπιάδα 2018/19 (11η τάξη)'}
D={0: 'Ρομπότ σε αριθμογραμμή κάνει 1 βήμα μπρος, 2 πίσω, 3 μπρος κ.ο.κ.· σε ποιον αριθμό βρίσκεται μετά από 2011 βήματα; (UK SMC 2011)', 1: 'Τα θέματα του Επαρχιακού Διαγωνισμού Α΄, Β΄ και Γ΄ Γυμνασίου 2022 της Κυπριακής Μαθηματικής Εταιρείας σε αρχείο PDF.', 2: 'Τα θέματα του Επαρχιακού Διαγωνισμού Ε΄ και ΣΤ΄ Δημοτικού 2022 της Κυπριακής Μαθηματικής Εταιρείας σε αρχείο PDF.', 3: 'Δύο ελλείψεις με παραμέτρους a > 4 και b > 1 έχουν κοινό σημείο· ζητείται η ελάχιστη τιμή του a + b (AIME 2022 II, Πρόβλημα 12).', 4: 'Θέματα και προτεινόμενες λύσεις του 13ου διαγωνισμού «Εύδημος» 2022 του Παραρτήματος Δωδεκανήσου της ΕΜΕ, σε αρχεία PDF.', 5: 'Τι συμφέρει περισσότερο: τόκος 20% με πληθωρισμό 15% ή τόκος 12% με πληθωρισμό 7%; Ένα πρόβλημα για την πραγματική απόδοση.', 6: 'Θέματα και λύσεις του 12ου τοπικού διαγωνισμού «Θαλής 2022» για την Α΄ Γυμνασίου του Παραρτήματος Μαγνησίας της ΕΜΕ, σε PDF.', 7: 'Θέματα και λύσεις του διαγωνισμού «Μικρός Θαλής» 2022 του Παραρτήματος Κεντρικής Μακεδονίας της ΕΜΕ, σε αρχείο PDF.', 8: 'Τα θέματα του 83ου Πανελλήνιου Μαθητικού Διαγωνισμού «Θαλής» της ΕΜΕ για το σχολικό έτος 2022-2023, σε αρχείο PDF.', 9: 'Από πέντε προβλέψεις για τον αγώνα Ρεάλ Μαδρίτης - Μάντσεστερ Γιουνάιτεντ βγήκαν σωστές ακριβώς τρεις· ποιο ήταν το σκορ; (Kangaroo 2018)', 10: 'Σε στάδιο με ορθογώνια διάταξη θέσεων κάθε σειρά έχει 11 και κάθε στήλη 14 οπαδούς, και μένουν 17 κενές θέσεις· πόσες είναι οι λιγότερες θέσεις;', 11: '2012 ευθείες παράλληλες στην y = x τέμνουν την παραβολή y = x²· πόσο είναι το άθροισμα των τετμημένων των σημείων τομής; (Kangaroo 2012)', 12: 'Ένα ψηφιακό ρολόι γυρισμένο ανάποδα έδειχνε 20:50· τι έδειξε μιάμιση ώρα αργότερα; Πρόβλημα με πέντε επιλογές.', 13: 'Η εγκύκλιος για τον 83ο Πανελλήνιο Μαθητικό Διαγωνισμό «Ο ΘΑΛΗΣ» της Παρασκευής 11 Νοεμβρίου 2022: συμμετοχή, διεξαγωγή και αποστολή γραπτών.', 14: 'Ποδηλάτης διασχίζει σε ημικύκλια έναν αυτοκινητόδρομο μήκους ενός μιλίου και πλάτους 40 ποδιών με 5 μίλια την ώρα· πόσες ώρες χρειάζεται;', 15: 'Από ντεκαφεϊνέ καφέ αφαιρέθηκε το 99,9% της καφεΐνης και έμειναν 0,1 mg· πόση καφεΐνη είχε αρχικά το φλιτζάνι;', 16: 'Οι θετικοί ακέραιοι a, b ικανοποιούν τη σχέση a⁴ + b⁴ = 1 + ab(1 + 2 + … + (a + b)) και ζητείται ο αριθμός N = ½ab(a⁴ + b⁴).', 17: 'Αρχείο του University of Illinois με προβλήματα, λύσεις και αναλύσεις από πάνω από τριάντα τοπικούς μαθηματικούς διαγωνισμούς.', 18: 'Να υπολογιστεί ένα άπειρο γινόμενο με όρους ημ(χ/2ᵏ)·συν(χ/2ᵏ⁺¹) υψωμένους σε δυνάμεις 1/2ᵏ⁺¹, για 0 ≤ χ ≤ 2π.', 19: 'Αρχείο με τα θέματα και τις λύσεις του Tournament of Towns στο Τορόντο, Junior και Senior, O-Level και A-Level, 2001–2016.', 20: 'Σε πέντε σπίτια ενός δρόμου μένουν 2, 3, 4, 5 και 6 παιδιά· πού να σταματά το λεωφορείο ώστε να περπατούν συνολικά το λιγότερο;', 21: 'Για τη συνάρτηση f(χ) = χ³ − 3χ + 1 ζητείται το πλήθος των πραγματικών ριζών της εξίσωσης f(f(χ)) = 0.', 22: 'Σύνδεσμοι στα θέματα της δοκιμασίας δεξιοτήτων 2022 για την εισαγωγή στα Πρότυπα Γυμνάσια και Πρότυπα Λύκεια.', 23: 'Σε σύνολο έξι διαδοχικών άρτιων ακεραίων, ποια σχέση συνδέει το άθροισμα x των τριών μικρότερων με το άθροισμα y των τριών μεγαλύτερων;', 24: 'Ορθογώνιο 1×3, τετράγωνο πλευράς 1 και ορθογώνιο R εγγράφονται σε τετράγωνο· ζητείται το άθροισμα των δυνατών εμβαδών του R (AMC 2021).', 25: 'Πρόβλημα Kangaroo 2022: 2022 καγκουρό και μερικά κοάλα σε επτά πάρκα· πόσα κοάλα υπάρχουν συνολικά;', 26: 'Ευθεία από την αρχή των αξόνων χωρίζει το τρίγωνο ABC σε δύο ισεμβαδικά μέρη· η κλίση της είναι ρίζα της x² − x − α = 0, βρείτε το α.', 27: 'Για f(x) = x²/(1+x²) υπολογίστε το A + B, όπου A = f(1)+…+f(2022) και B = f(1)+f(1/2)+…+f(1/2022).', 28: 'Δύο εφαπτόμενοι κύκλοι γυρίζουν αντίθετα με 2 και 6 στροφές το λεπτό· πόσες φορές σε μία ώρα οι κουκκίδες απέχουν 4 cm;', 29: 'Πρόβλημα Καγκουρό 2021: ένα τρίγωνο χωρίζεται σε μικρότερα με γνωστές περιμέτρους· βρείτε την περίμετρο του μεγάλου τριγώνου.', 30: 'Παγκύπριος διαγωνισμός 2021: πολυώνυμο δευτέρου βαθμού f με ρίζα το 2, ώστε η f(f(x)) να έχει μοναδική πραγματική ρίζα το 5.', 31: 'Καγκουρό 2021 (επίπεδο 11–12): από το γράφημα της f στο [−5,5] βρείτε πόσες λύσεις έχει η εξίσωση f(f(x)) = 0.', 32: 'Πόσοι επιπλέον κύκλοι διαμέτρου 1 χωρούν σε τετράγωνο 100×100 με εξαγωνική αντί για τετραγωνική διάταξη; (Cayley 2021)', 33: 'Πρόβλημα KöMaL 2021: διαδοχικές χορδές ζιγκ-ζαγκ σε ημικύκλιο διαμέτρου 1 με γωνίες 1°, 2°, …, 9°· βρείτε το μήκος A₉A₁₀.', 34: 'Βιβλίο του Θανάση Δρούγα για διαγωνισμούς: συνδυαστική απαρίθμηση και γεωμετρία, παίγνια, αναλλοίωτες και χρωματισμοί (Γ Γυμνασίου–Α Λυκείου).', 35: 'Λίστα βίντεο με λυμένα προβλήματα του διαγωνισμού Math Kangaroo για τα επίπεδα 7–8.', 36: 'Συλλογή συνδέσμων σε ιστότοπους με μαθηματικά προβλήματα, γρίφους, ολυμπιάδες και άλυτα προβλήματα.', 37: 'Columbus State 2021: ευθεία από την αρχή των αξόνων χωρίζει το τρίγωνο ABC στη μέση· βρείτε το α, με λύση του Κώστα Δόρτσιου.', 38: 'Εννέα τουβλάκια με αριθμούς τοποθετούνται ένα ένα σε σχηματισμό· πόσες διαφορετικές ακολουθίες 9 αριθμών μπορεί να διαβαστούν; (Rice 2005)', 39: 'Ακολουθία με t₁ = x, t₂ = y και tₙ = 1 + tₙ₋₁ − tₙ₋₂· βρείτε το άθροισμα των πρώτων 2021 όρων συναρτήσει των x, y.', 40: 'Τα θέματα Γυμνασίου και Λυκείου του 82ου Πανελλήνιου Μαθητικού Διαγωνισμού «Ο Θαλής» της ΕΜΕ, 5 Νοεμβρίου 2021.', 41: 'Πρόβλημα AMC 12 2021: το άθροισμα S των θετικών λύσεων της x^(2^√2) = √2^(2^x) και σε ποιο διάστημα ανήκει.', 42: 'Τα αδέλφια Γιάννης και Γιώργος Τζαχρήστας από τα Ιωάννινα διακρίθηκαν το 2021 στη SEEMOUS και στην IMO.', 43: 'Τα θέματα Γυμνασίου και Λυκείου του 81ου Πανελλήνιου Μαθητικού Διαγωνισμού «Ο Θαλής» της ΕΜΕ (6 Νοεμβρίου 2020).', 44: 'Σύνδεσμος στη συλλογή του Art of Problem Solving με όλα τα θέματα του αμερικανικού διαγωνισμού AIME από το 1983 έως το 2020.', 45: 'Τα θέματα του μαθηματικού διαγωνισμού του παραρτήματος Θεσσαλονίκης της ΕΜΕ του 1987, από το περιοδικό «Διάσταση».', 46: 'Ποιος αριθμός είναι μεγαλύτερος: ο πύργος δυνάμεων με πέντε τεσσάρια ή ο πύργος με τέσσερα πεντάρια;', 47: 'Το πολυώνυμο P(x) = x³ + x² − r²x − 2020 έχει ρίζες r, s, t· βρείτε την τιμή P(1). (HMMT 2020)', 48: 'Τα θέματα του βρετανικού διαγωνισμού UKMT Grey Kangaroo 2019 (21 Μαρτίου 2019), με σύνδεσμο στις επίσημες λύσεις.', 49: 'Πέντε προβλήματα της 11ης τάξης από την Πανρωσική Μαθηματική Ολυμπιάδα 2018/19: ευγενείς και ψεύτες, τριώνυμα, πίνακας, ακολουθία, τετράεδρο.'}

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
