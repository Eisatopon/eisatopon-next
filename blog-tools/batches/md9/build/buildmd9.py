"""md9: Μαθηματικοί διαγωνισμοί 6/2023–10/2023."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={1: 'Διπλότυπο της md5#2 (ίδιο πρόβλημα λέξη προς λέξη)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md9_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md9_img.json')).items()}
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
TITLE={0: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 20ο ΤΕΣΤ', 2: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 16ο ΤΕΣΤ', 3: 'Νέα διάκριση για το ΕΚΠΑ με δύο χρυσά μετάλλια στα Μαθηματικά', 4: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 15ο ΤΕΣΤ', 5: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 14ο ΤΕΣΤ', 6: 'Problems of KöMaL Contest from Year 2003/2004', 7: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 13ο ΤΕΣΤ', 8: '🏅 Διαγωνισμοί: Ποιο σημείο ισαπέχει από τα K και L; Η αρχή των αξόνων', 9: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 12ο ΤΕΣΤ', 10: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 11ο ΤΕΣΤ', 11: 'Problems of KöMaL Contest from Year 2001/2002', 12: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 10ο ΤΕΣΤ', 13: 'Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 9ο ΤΕΣΤ', 14: 'Problems of KöMaL Contest from Year 2000/2001', 15: 'Μισή μαύρη, μισή λευκή σοκολάτα', 16: 'Απόσταση παραλλήλων', 17: '🏅 Διαγωνισμοί: Πρωτοετείς', 18: 'Ευθεία αναδίπλωσης', 19: 'Problems of KöMaL Contest from Year 2019/2020', 20: 'Ταχύτητα αυτοκινήτου', 21: '🏅 Διαγωνισμοί: Συνημίτονο γωνίας', 22: '🏅 Διαγωνισμοί: Εμβαδόν μπλε επιφάνειας σε διαδοχικά εγγεγραμμένα τετράγωνα και κύκλους', 23: '🏅 Διαγωνισμοί: Ηλιοβασίλεμα', 24: '🏅 Μήκος ψαριού: ουρά, κεφάλι και σώμα', 25: 'Πότε γεννήθηκε ο Κωνσταντίνος Καραθεοδωρή;', 26: 'Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι)', 27: 'Journal MATHEMATICS COMPETITIONS (Vol. 34)', 28: '🧮 Άλγεβρα: Τιμή παράστασης', 29: 'Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι)', 30: 'Problems of KöMaL Contest from Year 2020/2021', 31: '🏅 Θέματα εισαγωγικών εξετάσεων στην Τριτοβάθμια εκπαίδευση στην Τουρκία (2021)', 32: '🏅 Διαγωνισμοί: 180 ευθείες', 33: 'Θέματα και απαντήσεις των Εθνικών Εξετάσεων Διαγνωστικού Χαρακτήρα 2022 («ελληνική PISA»)', 34: 'Εξάγωνο από ευθείες', 35: 'Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι)', 36: 'Problems of KöMaL Contest from Year 1999/2000', 37: '🏅 Διαγωνισμοί: Δύο περιστροφές', 38: '🏅 Διαγωνισμοί: Βέλος στο τρίγωνο', 39: '🏅 Διαγωνισμοί: Άθροισμα μηκών τμημάτων με κλίση ±1 σε πλέγμα σημείων', 40: '🏅 Ραδιενεργό υλικό: Τα ραδιενεργά υλικά διασπώνται με ρυθμό ανάλογο με την ποσότητα που υπάρχει', 41: 'Δύο αργυρά και δύο χάλκινα μετάλλια στη Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO 2023)', 42: 'Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι)', 43: '🏅 Διαγωνισμοί: Πόση μπογιά χρειάζεται το αυτοκίνητο, αν η μινιατούρα 1:20 θέλει 1 ουγγιά;', 44: '🏅 Διαγωνισμοί: Τρεις παραβολές που τέμνονται ανά δύο σε ένα μόνο σημείο', 45: 'Ακέραιο ισόγωνο εξάγωνο', 46: 'Problems of KöMaL Contest from Year 1998/99', 47: 'Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι)', 48: 'Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί)', 49: 'Problems of KöMaL Contest from Year 1997/98'}
D={0: 'Το 20ό τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: παιχνίδι με πιόνι σε πίνακα n×n, αναπαραστάσεις ακεραίων, ημικύκλιο και ακρότατα ριζών.', 1: 'Υπάρχουν ρητοί x, y, z, t ώστε το 1+√2 να γράφεται ως άθροισμα των τετραγώνων (x+y√2)² και (z+t√2)²;', 2: 'Το 16ο τεστ για τον «Αρχιμήδη» των μικρών: ανισότητες δυνάμεων, ομάδες εργασίας μαθητών, τέλεια τετράγωνα της μορφής 1−5ⁿ+5²ⁿ⁺¹ και γεωμετρία.', 3: 'Δύο φοιτητές του Μαθηματικού του ΕΚΠΑ, ο Γιώργος Γεωργελές και ο Δημήτρης Εμμανουήλ, κέρδισαν χρυσά μετάλλια στον διεθνή διαγωνισμό IMC 2023 στη Βουλγαρία.', 4: 'Το 15ο τεστ για τον «Αρχιμήδη» των μικρών: χειραψίες γειτόνων σε αίθουσα, γεωμετρία με γωνία 45°, εξίσωση με απόλυτη τιμή και τουρνουά σκακιού.', 5: 'Το 14ο τεστ για τον «Αρχιμήδη» των μικρών: ορθογώνια τρίγωνα με εμβαδόν ίσο με την περίμετρο, περίκεντρο, ευγενείς και ψεύτες, ακρότατα του x+y.', 6: 'Σύνδεσμοι στα μηνιαία προβλήματα Μαθηματικών και Φυσικής του ουγγρικού περιοδικού KöMaL για τη σχολική χρονιά 2003/2004 (Σεπτέμβριος–Μάιος).', 7: 'Το 13ο τεστ για τον «Αρχιμήδη» των μικρών: πλήθος ψηφίων του 2016^2017, τετράγωνο εγγεγραμμένο σε κύκλο, συμμετρικό σύστημα και αθροίσματα συνόλων.', 8: 'Σε τετραγωνισμένο χαρτί δίνονται σημεία· ποιο από τα A, B, C, D, E πρέπει να είναι αρχή των αξόνων ώστε τα K και L να ισαπέχουν από αυτήν;', 9: 'Το 12ο τεστ για τον «Αρχιμήδη» των μικρών: σταθερή παράσταση με ρίζες, τριάδες πρώτων, τραπέζιο με κάθετες διαγωνίους και «καλά» σύνολα τεσσάρων στοιχείων.', 10: 'Το 11ο τεστ για τον «Αρχιμήδη» των μικρών: τέλεια τετράγωνα με a+b+c<100, ίσες χορδές σε κύκλο, μέγιστο του x+y+z και αριθμοί στον πίνακα.', 11: 'Σύνδεσμοι στα μηνιαία προβλήματα Μαθηματικών και Φυσικής του ουγγρικού περιοδικού KöMaL για τη σχολική χρονιά 2001/2002 (Σεπτέμβριος–Μάιος).', 12: 'Το 10ο τεστ για τον «Αρχιμήδη» των μικρών: παιχνίδι με τέλεια τετράγωνα, διχοτόμος και περίκεντρο, κυκλική ανισότητα με xyz=1 και άλματα βατράχου.', 13: 'Το 9ο τεστ για τον «Αρχιμήδη» των μικρών: ισοσκελές τρίγωνο από διχοτόμο, ελάχιστη θετική τιμή του 3a²−ab²−2b−4, ανισότητα και σειρές βόλων.', 14: 'Σύνδεσμοι στα μηνιαία προβλήματα Μαθηματικών και Φυσικής του ουγγρικού περιοδικού KöMaL για τη σχολική χρονιά 2000/2001 (Σεπτέμβριος–Μάιος).', 15: 'Πρόβλημα πιθανοτήτων του CHMMC 2020-2021: τυχαίες τομές κόβουν πλάκα μισή μαύρη και μισή λευκή σοκολάτα σε πέντε τραπεζοειδή κομμάτια.', 16: 'Δύο παράλληλες ευθείες τέμνουν τους άξονες με τομές που απέχουν 20 και 21· ποια επιλογή είναι πλησιέστερη στην απόσταση των ευθειών;', 17: 'Οι τέσσερις τάξεις ενός σχολείου είναι σε αναλογίες 5:4, 7:8 και 9:7 και έχουν 2158 μαθητές· πόσοι είναι οι πρωτοετείς;', 18: 'Διπλώνουμε χαρτί με σύστημα αξόνων ώστε το (−5, 3) να πέσει πάνω στο (4, −3)· σε ποιο σημείο η πτυχή τέμνει τον άξονα y;', 19: 'Σύνδεσμοι στα μηνιαία προβλήματα Μαθηματικών και Φυσικής του ουγγρικού περιοδικού KöMaL για τη σχολική χρονιά 2019/2020 (Σεπτέμβριος–Μάιος).', 20: 'Οι τροχοί ενός αυτοκινήτου φαίνονται ακίνητοι σε βίντεο 12 καρέ ανά δευτερόλεπτο· ποια είναι μια πιθανή ταχύτητα του αυτοκινήτου;', 21: 'Τα ισόπλευρα τρίγωνα ΑΒΓ και ΑΒΔ βρίσκονται σε κάθετα επίπεδα· υπολογίστε το συνημίτονο της γωνίας ΓΑΔ.', 22: 'Σε τετράγωνο εγγράφεται κύκλος, σε αυτόν τετράγωνο και ούτω καθεξής· να βρεθεί το εμβαδόν της μπλε επιφάνειας του σχήματος.', 23: 'Από δύο φωτογραφίες του ήλιου που δύει πάνω από τη θάλασσα, με ύψη 3,9 cm και 0,3 cm, ζητείται το μήκος της χορδής (εισαγωγικές εξετάσεις Τουρκίας 2021).', 24: 'Ένα ψάρι έχει ουρά όσο το κεφάλι συν το ένα τέταρτο του σώματος και κεφάλι 4 εκατοστά· πόσο είναι όλο το μήκος του;', 25: 'Γρίφος από διαγωνισμό του παραρτήματος Ροδόπης της ΕΜΕ: από ιδιότητες διαιρετότητας βρίσκουμε πόσα χρόνια έζησε και πότε γεννήθηκε ο Καραθεοδωρή.', 26: 'Το 12ο τεστ εξάσκησης (μεγάλοι) για τους διαγωνισμούς της ΕΜΕ: συναρτησιακή εξίσωση, φορτηγά με καρπούζια, η εξίσωση 2^m=7n²+1 και γεωμετρία με τον έγκυκλο.', 27: 'Σύνδεσμος για το τεύχος Vol. 34 (No 1, 2021) του περιοδικού Mathematics Competitions της World Federation of National Mathematics Competitions.', 28: 'Πρόβλημα από τον διαγωνισμό Caltech Harvey Mudd 2018: η τιμή του γινομένου (a³−1)…(e³−1) για τις ρίζες του πολυωνύμου 2x⁵−3x³+2x−7.', 29: 'Το 11ο τεστ εξάσκησης (μεγάλοι) της ΕΜΕ: συναρτησιακή εξίσωση, διαγωνισμός τοξοβολίας, 13 ακέραια βάρη και γεωμετρία σε τρίγωνο με AB>AC.', 30: 'Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για κάθε μήνα της σχολικής χρονιάς 2020/2021 (Σεπτέμβριος–Μάιος).', 31: 'Τα θέματα των εισαγωγικών εξετάσεων ΑΥΤ/YKS 2021 της ÖSYM για την τριτοβάθμια εκπαίδευση στην Τουρκία, σε αρχείο PDF για προβολή και λήψη.', 32: '180 ευθείες από την αρχή των αξόνων ανά 1° τέμνουν την ευθεία y=−x+100· ζητείται το άθροισμα των τετμημένων των σημείων τομής.', 33: 'Θέματα και απαντήσεις Μαθηματικών των Εθνικών Εξετάσεων Διαγνωστικού Χαρακτήρα 2022 για μαθητές της ΣΤ΄ Δημοτικού και της Γ΄ Γυμνασίου.', 34: 'Οι έξι πλευρές ενός εξαγώνου ορίζουν γραμμικές συναρτήσεις f_k· ζητείται η τιμή στο 1 του αθροίσματός τους f = f_1+…+f_6.', 35: 'Το 9ο τεστ εξάσκησης (μεγάλοι) της ΕΜΕ: διαιρετότητες και τρίγωνα, ακολουθίες πρώτων, εγγράψιμο τετράπλευρο και γνωριμίες 300 μαθητών.', 36: 'Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για κάθε μήνα της σχολικής χρονιάς 1999/2000 (Σεπτέμβριος–Μάιος).', 37: 'Το χωρίο κάτω από την παραβολή y=Lx(2−x) περιστρέφεται γύρω από δύο άξονες· για ποιες τιμές του L τα δύο στερεά έχουν ίσους όγκους;', 38: 'Βέλος ρίχνεται μέσα στο τρίγωνο με κορυφές (0,0), (0,4), (5,0)· ποια η πιθανότητα η τετμημένη του σημείου να είναι μικρότερη από την τεταγμένη;', 39: 'Σε πλέγμα σημείων 9×8 ζητείται το άθροισμα των μηκών όλων των ευθύγραμμων τμημάτων με κλίση 1 ή −1 που ενώνουν δύο σημεία του.', 40: 'Ραδιενεργή ουσία από 50 σε 40 γραμμάρια σε δύο χρόνια· πόση θα έχει απομείνει τέσσερα χρόνια αργότερα; Πρόβλημα πολλαπλής επιλογής.', 41: 'Η ελληνική ομάδα στη JBMO 2023 κέρδισε δύο αργυρά και δύο χάλκινα μετάλλια· ονόματα, βαθμοί, cutoffs και συγχαρητήρια και στην Κύπρο.', 42: 'Το 7ο τεστ εξάσκησης (μεγάλοι) της ΕΜΕ: ανισότητες σε [1/2,2], πρώτοι με 2p²−3p−1 κύβο, ισοσκελές τρίγωνο και «καλά» τετράγωνα σκακιέρας.', 43: 'Μινιατούρα αυτοκινήτου σε κλίμακα 1/20 βάφεται με 1 ουγγιά μπογιάς· πόση μπογιά χρειάζεται το κανονικό αυτοκίνητο; Πρόβλημα πολλαπλής επιλογής.', 44: 'Αν τρεις παραβολές με a₁>a₂>a₃ τέμνονται ανά δύο σε ακριβώς ένα σημείο, να αποδειχθεί ότι και οι τρεις περνούν από κοινό σημείο.', 45: 'Πόσα ισόγωνα εξάγωνα με ακέραιες πλευρές, όλες τις γωνίες 120° και καμία πλευρά μεγαλύτερη από 6 υπάρχουν; Δίνονται δύο παραδείγματα.', 46: 'Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για κάθε μήνα της σχολικής χρονιάς 1998/99 (Σεπτέμβριος–Μάιος).', 47: 'Το 2ο τεστ εξάσκησης (μεγάλοι) της ΕΜΕ: (m+1)!+(n+1)!=m²n², ομοκυκλικά σημεία, πλήθος καλεσμένων σε δεξίωση και 1-1 συναρτήσεις στους ακεραίους.', 48: 'Το 5ο τεστ εξάσκησης (μικροί) της ΕΜΕ: σύστημα τριών αγνώστων, συνευθειακά σημεία σε κύκλους, θέσεις επιβατών σε αεροπλάνο και μεταθέσεις.', 49: 'Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για κάθε μήνα της σχολικής χρονιάς 1997/98 (Σεπτέμβριος–Μάιος).'}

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
