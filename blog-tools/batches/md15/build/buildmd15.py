"""md15: Μαθηματικοί διαγωνισμοί 5/2016–2/2017."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={6: 'Νεκρό περιεχόμενο: 5/5 σύνδεσμοι επιτυχόντων Θαλή 2016–17 δίνουν 404', 9: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 10: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 11: 'Νεκρό περιεχόμενο: 20/20 σύνδεσμοι του OMO δίνουν 404', 12: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 13: 'Νεκρό περιεχόμενο: 24/24 αρχεία του cms.org.cy δίνουν 403 (η αρχική λειτουργεί)', 14: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 22: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 23: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 24: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 26: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 27: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 28: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 29: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι του Kangaroo (ikmc.kangaroo.org.pk) δίνουν σφάλμα 522', 32: 'Νεκρό περιεχόμενο: 6/6 σύνδεσμοι του pe03.gr δίνουν 404', 49: 'Νεκρό περιεχόμενο: 102 σύνδεσμοι του colorado.edu δίνουν 404'}
DRAFT={30: 'Αντιφατική ημερομηνία («Πέμπτη 8 Νοεμβρίου 2016» ήταν Τρίτη)· δεν βρέθηκε πηγή για το σωστό', 7: 'Λίστα ονομάτων ανηλίκων (Πέλλα, Θαλής 2016–17) χωρίς πηγή· δεν επαληθεύεται', 35: 'Λίστα ονομάτων ανηλίκων χωρίς πηγή, με κομμένη τελευταία γραμμή· δεν επαληθεύεται'}
DELS=dict(SKIP)
EXTDEL={'6327318017368532505': 'a49 Χειρότερο διπλότυπο της md15#0 (AMC 12 2000 #12· από την a49 έχει χαθεί η παράσταση)', '2328409692264866481': 'ta11 Διπλότυπο της md15#45 (AMC 10A 2009 #5· η md15#45 είναι στα ελληνικά)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md15_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md15_img.json')).items()}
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
TITLE={0: '🏅 Problem of the Week: 2000 AMC 12, Problem 12', 1: '🏅 Σταθερό άθροισμα: Οι αριθμοί 1 έως 10 σε τέσσερις κύκλους', 2: '🏅 Problem of the Week: 2001 AMC 8, Problem 23', 3: 'Ε.Μ.Ε. Παράρτημα Ημαθίας: 9ος Μαθηματικός Διαγωνισμός «ΚΑΡΑΘΕΟΔΩΡΗ» 2017 - ΤΑ ΘΕΜΑΤΑ', 4: '77ος Μαθηματικός Διαγωνισμός «ΕΥΚΛΕΙΔΗΣ» 2017 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ', 5: '🏅 Εξεταστικά κέντρα Διαγωνισμού Ευκλείδη, Σάββατο 28-1-2017', 8: '🏅 Κυπριακή Μαθηματική Εταιρεία: Μαθηματικοί Διαγωνισμοί 2016 - 2017', 15: 'Ε.Μ.Ε. Παράρτημα Ν. Βοιωτίας: 6ος Μαθηματικός διαγωνισμός «ΕΥΑΓΓΕΛΟΣ ΣΤΑΜΑΤΗΣ Ι» 2016 - ΤΑ ΘΕΜΑΤΑ', 16: 'Ε.Μ.Ε. Παράρτημα Ροδόπης: 7ος Μαθηματικός διαγωνισμός «ΚΑΡΑΘΕΟΔΩΡΗ» 2016 - ΤΑ ΘΕΜΑΤΑ', 17: 'ΕΜΕ Μαγνησίας: 6ος Μαθηματικός διαγωνισμός «ΘΑΛΗΣ για την Α΄ ΓΥΜΝΑΣΙΟΥ» 2016 - ΤΑ ΘΕΜΑΤΑ', 18: 'Ε.Μ.Ε. Παράρτημα Δωδεκανήσου: 7ος Μαθηματικός διαγωνισμός «ΕΥΔΗΜΟΣ» 2016 - ΤΑ ΘΕΜΑΤΑ', 19: 'ΕΜΕ Ηρακλείου: 5ος Μαθηματικός διαγωνισμός «Ο ΕΠΙΜΕΝΙΔΗΣ» 2016 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ', 20: '77ος Πανελλήνιος Μαθηματικός Διαγωνισμός «Ο Θαλής» 2016 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ', 21: 'Ε.Μ.Ε. Παράρτημα Ημαθίας: 9ος Μαθηματικός διαγωνισμός «ΥΠΑΤΙΑ» 2016 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ', 25: 'Ακέραιος του οποίου η τετραγωνική ρίζα έχει δεκαδικά ψηφία 414213462', 31: 'Β΄ Γυμνασίου - Θέματα «Θαλή» και «Ευκλείδη»', 33: 'Προετοιμάζομαι για τον μαθηματικό διαγωνισμό «ΘΑΛΗΣ» της Α΄ Λυκείου', 34: '🏅 Γράμματα ψηφία: Στις παρακάτω ισότητες κάποιοι αριθμοί έχουν αντικατασταθεί με γράμματα', 36: 'Ε΄ Δημοτικού - Θέματα Μαθηματικών Διαγωνισμών', 37: 'Στ΄ Δημοτικού - Θέματα Μαθηματικών Διαγωνισμών', 38: '📚 The First Five Years: προβλήματα του διαγωνισμού Mandelbrot 1990-1995', 39: '🏅 Διαγωνισμοί: γινόμενα της μορφής 4n⁴+1 – να βρεθεί το 113A/61', 40: '🏅 Διαγωνισμοί: πρόσημα + και − ώστε το άθροισμα 13 αριθμών να είναι 1', 41: '🏅 Διαγωνισμοί: υπολογισμός του 999999·222222 + 33333·333334', 42: '🧮 Άλγεβρα: f(0)+f(8)=?', 43: '🏅 Διαγωνισμοί: παραγοντοποίηση του (x+y)⁷ − (x⁷+y⁷)', 44: '🏅 Διαγωνισμοί: ελάχιστη τιμή του |sin x + cos x + tan x + cot x + sec x + csc x|', 45: '🏅 Διαγωνισμοί: άθροισμα ψηφίων του 111111111² (AMC 10A 2009)', 46: 'Ισορροπημένοι αριθμοί', 47: '📐 Ακέραια εμβαδά: Το πιο κάτω ορθογώνιο είναι χωρισμένο σε τέσσερα μικρότερα ορθογώνια', 48: 'Εξεταστικά κέντρα του διαγωνισμού «ο Μικρός Ευκλείδης 2016» (Β΄ φάση, 4-6-2016)'}
D={0: 'Πρόβλημα 12 του AMC 12 του 2000: μη αρνητικοί ακέραιοι A, M, C με άθροισμα 12 και η μέγιστη τιμή της παράστασης AMC+AM+MC+CA.', 1: 'Οι αριθμοί 1 έως 10 μπαίνουν στις δέκα περιοχές τεσσάρων κύκλων ώστε κάθε κύκλος να έχει το ίδιο άθροισμα· ποιο είναι το μέγιστο;', 2: 'Πρόβλημα 23 του AMC 8 του 2001: πόσα μη ίσα τρίγωνα σχηματίζονται από τις κορυφές και τα μέσα των πλευρών ισόπλευρου τριγώνου.', 3: 'Τα θέματα του 9ου Μαθηματικού Διαγωνισμού «Καραθεοδωρή» 2017 του παραρτήματος Ημαθίας της Ελληνικής Μαθηματικής Εταιρείας.', 4: 'Τα θέματα και οι λύσεις του 77ου Πανελλήνιου Μαθητικού Διαγωνισμού στα Μαθηματικά «Ευκλείδης» που έγινε στις 28 Ιανουαρίου 2017.', 5: 'Τα εξεταστικά κέντρα της Αττικής για τον διαγωνισμό «Ευκλείδης» της Ελληνικής Μαθηματικής Εταιρείας, Σάββατο 28 Ιανουαρίου 2017.', 6: 'Σύνδεσμοι με τους καταλόγους επιτυχόντων του διαγωνισμού «Θαλής» 2016-2017 για κάθε τάξη, από τη Β΄ Γυμνασίου ως τη Γ΄ Λυκείου.', 7: 'Οι μαθητές του νομού Πέλλας που πέτυχαν στον Πανελλήνιο Μαθηματικό Διαγωνισμό «Θαλής» 2016-2017, ανά τάξη και σχολείο.', 8: 'Σύνδεσμοι με τα θέματα των διαγωνισμών της Κυπριακής Μαθηματικής Εταιρείας 2016-2017: επαρχιακοί, παγκύπριοι και επιλογής για IMO, BMO, JBMO.', 9: 'Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2015 για όλες τις τάξεις, μαζί με τις απαντήσεις.', 10: 'Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2014 για όλες τις τάξεις, μαζί με τις απαντήσεις.', 11: 'Θέματα και λύσεις του διαδικτυακού διαγωνισμού Online Math Open (OMO) από το 2012 έως το φθινόπωρο του 2016.', 12: 'Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2013 για όλες τις τάξεις, μαζί με τις απαντήσεις.', 13: 'Θέματα και λύσεις των επαρχιακών διαγωνισμών 2016 της Κυπριακής Μαθηματικής Εταιρείας, από την Ε΄ Δημοτικού ως τη Γ΄ Λυκείου.', 14: 'Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2012 για όλες τις τάξεις, μαζί με τις απαντήσεις.', 15: 'Τα θέματα του 6ου Μαθηματικού Διαγωνισμού «Ευάγγελος Σταμάτης Ι» 2016 του παραρτήματος Βοιωτίας της Ελληνικής Μαθηματικής Εταιρείας.', 16: 'Τα θέματα του 7ου Μαθηματικού Διαγωνισμού «Καραθεοδωρή» 2016 του παραρτήματος Ροδόπης της Ελληνικής Μαθηματικής Εταιρείας.', 17: 'Τα θέματα του 6ου τοπικού διαγωνισμού «Θαλής για την Α΄ Γυμνασίου» 2016 του παραρτήματος Μαγνησίας της Ελληνικής Μαθηματικής Εταιρείας.', 18: 'Τα θέματα του 7ου Μαθηματικού Διαγωνισμού «Εύδημος» 2016 του παραρτήματος Δωδεκανήσου της Ελληνικής Μαθηματικής Εταιρείας.', 19: 'Θέματα και λύσεις του 5ου Μαθηματικού Διαγωνισμού «Ο Επιμενίδης» 2016 του παραρτήματος Ηρακλείου της Ελληνικής Μαθηματικής Εταιρείας.', 20: 'Τα θέματα του 77ου Πανελλήνιου Διαγωνισμού «Θαλής» της 12ης Νοεμβρίου 2016, με λύσεις από το mathematica.gr και τις επίσημες της ΕΜΕ.', 21: 'Θέματα και απαντήσεις του 9ου Μαθηματικού Διαγωνισμού «Υπατία» 2016 του παραρτήματος Ημαθίας της Ελληνικής Μαθηματικής Εταιρείας.', 22: 'Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2011 από την 3η ως τη 12η τάξη, μαζί με τις απαντήσεις.', 23: 'Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2010 από την 3η ως τη 12η τάξη, μαζί με τις απαντήσεις.', 24: 'Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2009 από την 3η ως τη 12η τάξη, μαζί με τις απαντήσεις.', 25: 'Άσκηση της ημέρας: να βρεθεί ακέραιος του οποίου η τετραγωνική ρίζα έχει αμέσως μετά την υποδιαστολή τα ψηφία 414213462.', 26: 'Θέματα και απαντήσεις του διαγωνισμού Kangaroo (IKMC) 2008 για όλες τις τάξεις, από την 3η έως την 12η.', 27: 'Θέματα και απαντήσεις του διαγωνισμού Kangaroo (IKMC) 2007 για όλες τις τάξεις, από την 3η έως την 12η.', 28: 'Θέματα και απαντήσεις του διαγωνισμού Kangaroo (IKMC) 2006 για όλες τις τάξεις, από την 3η έως την 12η.', 29: 'Θέματα και απαντήσεις του διαγωνισμού Kangaroo (IKMC) 2005 για όλες τις τάξεις, από την 3η έως την 12η.', 30: 'Η ΕΜΕ Ημαθίας οργανώνει δωρεάν μαθήματα προετοιμασίας για τους διαγωνισμούς «Υπατία» και «Θαλής» της 12ης Νοεμβρίου 2016.', 31: 'Συλλογή θεμάτων των διαγωνισμών «Θαλής» και «Ευκλείδης» για τη Β΄ Γυμνασίου, σε επιμέλεια Μπάμπη Στεργίου.', 32: 'Ανακοίνωση του 77ου διαγωνισμού «Θαλής» (12-11-2016) με συνδέσμους σε θέματα και λύσεις των ετών 2006-2015.', 33: 'Υλικό προετοιμασίας για τον διαγωνισμό «Θαλής» της Α΄ Λυκείου, σε επιμέλεια Μπάμπη Στεργίου.', 34: 'Κρυπτάριθμος: σε πέντε ισότητες τα ψηφία έχουν αντικατασταθεί με γράμματα· να βρεθεί το ψηφίο κάθε γράμματος.', 35: 'Κατάλογος μαθητών του Ν. Πέλλας στον 10ο διαγωνισμό «Παιχνίδι και Μαθηματικά» (4-3-2016), με τμήμα και σχολείο.', 36: 'Θέματα μαθηματικών διαγωνισμών για μαθητές της Ε΄ Δημοτικού, σε αρχείο PDF.', 37: 'Θέματα μαθηματικών διαγωνισμών για μαθητές της ΣΤ΄ Δημοτικού, σε αρχείο PDF.', 38: 'Το βιβλίο του S. Vandervelde με τα προβλήματα των πέντε πρώτων ετών του διαγωνισμού Mandelbrot (1990-1995).', 39: 'Να υπολογιστεί το 113A/61, όπου A είναι πηλίκο γινομένων της μορφής 4n⁴+1 για n = 1 έως 7.', 40: 'Με πόσους τρόπους μπαίνουν πρόσημα + και − μπροστά σε 13 δοσμένους αριθμούς ώστε το άθροισμά τους να είναι 1;', 41: 'Να υπολογιστεί γρήγορα η παράσταση 999999·222222 + 33333·333334.', 42: 'Πολυώνυμο 7ου βαθμού παίρνει τις τιμές 2, 5, 10, …, 50 για x = 1 έως 7· να βρεθεί το f(0)+f(8).', 43: 'Άσκηση άλγεβρας: παραγοντοποίηση της παράστασης (x+y)⁷ − (x⁷+y⁷), με δύο μεταβλητές.', 44: 'Να βρεθεί η ελάχιστη τιμή της απόλυτης τιμής του αθροίσματος των έξι τριγωνομετρικών συναρτήσεων του x.', 45: 'Πρόβλημα από το AMC 2009: ποιο είναι το άθροισμα των ψηφίων του αριθμού 111111111²;', 46: 'Ισορροπημένος λέγεται ακέραιος με τόσα ψηφία όσοι οι διαφορετικοί πρώτοι παράγοντές του· να δειχθεί ότι είναι πεπερασμένοι.', 47: 'Ορθογώνιο χωρίζεται σε τέσσερα ορθογώνια με εμβαδά 12, 15 και 8· να βρεθεί το εμβαδόν του σκιασμένου (Κύπρος 2016).', 48: 'Εξεταστικά κέντρα της Β΄ φάσης του διαγωνισμού της ΕΜΕ Κεντρικής Μακεδονίας για την Ε΄ και ΣΤ΄ Δημοτικού, 4 Ιουνίου 2016.', 49: 'Αρχείο διαγωνισμάτων και λύσεων του μαθήματος APPM 1350 του University of Colorado Boulder, 2010-2016.'}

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
