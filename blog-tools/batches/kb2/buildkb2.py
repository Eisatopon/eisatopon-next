"""kb2: Μαθηματικά κατεύθυνσης Β Λυκείου 2018–4/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={18:'Τα 17 PDF της Τράπεζας Θεμάτων στο schools.patakis.gr δίνουν 403 — δεν επαληθεύονται'}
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
import sys as _s;_s.path.insert(0,'/tmp/claude-0/s/031302909318/scratchpad');from katex2tex import convert as KX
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
exec(open('/tmp/claude-0/s/031302909318/scratchpad/_khtml.py').read())
TY={24:[('(Β) 2$&nbsp;','(Β) $2$&nbsp;')],31:[(re.compile(r'\$R\$'),'${R}$')],5:[('Να βρεθεί οι ακτίνες','Να βρεθούν οι ακτίνες')],46:[(re.compile(r'\$ε_1\$ και \$ε_1\$'),'$ε_1$ και $ε_2$')],28:[('από ον μικρό','από τον μικρό')],43:[('Τα σημαεία','Τα σημεία')],
 29:[('<a href="http://eisatopon.blogspot.com/2012/03/blog-post_3582.html">κ. Κώστας Δόρτσιος</a>','κ. Κώστας Δόρτσιος')],
 42:[('<a href="https://docs.google.com/document/d/1oZhKlVFlhK74y3DyVLdgKUFKkhaCA_i5MA-JLhy8iDo/edit">Εδώ</a> το αρχείο σε word.','')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    f=(lambda c,f=f:re.sub(r'(\\mathrm\{(?:ημ|συν|εφ|σφ)\})\\,(\^)',r'\1\2',f(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={43:SUBI(["A, A'",'x^2+y^2=1',"A, A'",'S(3,0)',None,'K'])}
PRE={k:_comp(PRE.get(k)) for k in range(50)}

def mathfix(c):
    def fx(m):
        s=m.group(0)
        s=s.replace('&nbsp;',' ')
        s=re.sub(r'(?<!mathrm\{)(?<![\\A-Za-wyz])(στεμ|τεμ|ημ|συν|εφ|σφ)(\^\{?-?[0-9]+\}?)?\s*',lambda m:'\\mathrm{'+m.group(1)+'}'+(m.group(2) or '')+'\\,',s)
        s=s.replace('χ','x').replace('ψ','y').replace('+οο','+\\infty')
        s=s.replace('—','-').replace('–','-');s=re.sub(r'(?<!\\)ln\s*','\\\\ln ',s);s=re.sub(r'(?<!\\)cos\s*','\\\\cos ',s);s=re.sub(r'(?<!\\)sin\s*','\\\\sin ',s);s=re.sub(r'(?<!\\)log_',r'\\log_',s);s=re.sub(r'(?<!\\)log(?!_)\s*','\\\\ln ',s)
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*\$|\s*\\rightarrow|\s*,|\s*\)|\s*\.)', r'\\mathbb{R}',s)
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*→)', r'\\mathbb{R}',s)
        if s=='$R$': s='$\\mathbb{R}$'
        return s
    return re.sub(r'\$[^$<]{1,300}\$',fx,c)
TITLE={0: 'Αποστάσεις στο τετράγωνο', 1: '📘 Μέσο του ΑΒ', 2: '📘 Να υπολογιστεί η τιμή της (a − 4)(b − 3)', 3: '📘 Συμμετρικό σημείου ως προς ευθεία: b + c = ;', 4: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: Γραπτή δοκιμασία στον Κύκλο', 5: '📘 Κεντρικό τρίγωνο', 6: 'Ελάχιστη περίμετρος', 7: '📘 Ελάχιστο τόξο', 8: 'Επικάλυψη παραβολών', 9: '📘 Τεταγμένη σημείου C με AC = CB και OC = 10', 10: '📘 Μεσοευθεία', 11: '📘 Να βρεθούν οι συντεταγμένες (α, β) του σημείου A', 12: 'Κωνικές τομές: όλες οι κωνικές από τομές ενός κώνου', 13: 'Μέγιστο εμβαδόν τριγώνου με κορυφές πάνω σε παραβολή', 14: 'Διαδρομή P → A → C → B → P', 15: 'Κλίση ευθείας: τι σημαίνει; (βίντεο)', 16: '📘 Διχοτόμος γωνίας', 17: 'Πώς να αναγνωρίσετε την κωνική τομή', 19: 'Συντεταγμένες σημείου', 20: '📘 Θέματα εξετάσεων Β΄ Λυκείου στα Μαθηματικά κατεύθυνσης από όλα τα σχολεία της Κύπρου (2014)', 21: 'Ποιος είναι εντός;', 22: 'Τετράπλευρο PQRS με κάθετες διαγώνιες: εξισώσεις ευθειών', 23: '📘 Κλίση ευθείας', 24: '📘 Τεταγμένη του σημείου A από το εμβαδόν του PAOB', 25: '📘 Θετική κλίση', 26: '📘 Η περίμετρος του τριγώνου ABC είναι μεγαλύτερη από 10', 27: '🏅 Διαγωνισμοί: Ομοκυκλικά σημεία', 28: 'Έλλειψη και τρίγωνο', 29: '📘 Μήκος καμπύλης', 30: '📘 Τρία πρόβατα', 31: 'Ημικύκλια και ευθείες', 32: "Κλίνατε επ' αριστερά", 33: 'Εύρεση των εστιών των κωνικών τομών από το περίγραμμά τους', 34: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: Τρίωρο διαγώνισμα στις Ευθείες', 35: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: 33 Ασκήσεις στις Ευθείες', 36: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: Διαγώνισμα στις Ευθείες με τις απαντήσεις', 37: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: Διαγώνισμα στις Ευθείες', 38: 'Πώς να φτιάξετε μια παραβολή', 39: 'Συντελεστής διεύθυνσης ευθείας', 40: 'Εξίσωση εφαπτομένης', 41: 'Κωνικές τομές: ιστορικό σημείωμα', 42: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: Η Τράπεζα Θεμάτων ανά παράγραφο', 43: '📐 Ημιγνωστό κέντρο: κύκλος από αντιδιαμετρικά σημεία και το S(3, 0)', 44: 'ΒΙΒΛΙΟ: Μαθηματικά Προσανατολισμού Β΄ Λυκείου (pdf)', 45: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: Επαναληπτικό διαγώνισμα στα Διανύσματα', 46: 'Παράλληλες ευθείες', 47: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: δωρεάν βοήθημα σε PDF', 48: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: διαγώνισμα στις ευθείες (Καλαμαριά)', 49: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: Διαγώνισμα στα Διανύσματα'}
D={0: 'Για τα σημεία A(−5, −1), B(−1, 0), C(1, 2), D(1, 3), ποια είναι η ελάχιστη τιμή του PA² + PB² + PC² + PD²; Πολλαπλής επιλογής.', 1: 'Τα A, B βρίσκονται στην παραβολή y = 4x² + 7x − 1 και η αρχή O είναι το μέσο του AB. Να βρεθεί το μήκος του τμήματος AB.', 2: 'Η ευθεία του σχήματος διέρχεται από τα σημεία (4, 3), (a, 0) και (0, b). Να υπολογιστεί η τιμή της παράστασης (a − 4)(b − 3).', 3: 'Το συμμετρικό του A(10, −4) ως προς την ευθεία x + by + c = 0 είναι το A′(−2, 20). Να βρεθεί το b + c. Πολλαπλής επιλογής.', 4: 'Γραπτή δοκιμασία στον κύκλο για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου: κέντρο και ακτίνα, σχετική θέση κύκλων, εφαπτόμενες.', 5: 'Να βρεθούν οι ακτίνες του περιγεγραμμένου και του εγγεγραμμένου κύκλου του τριγώνου του σχήματος.', 6: 'Η κάθετη στην εφαπτομένη της y = x² σε σημείο P οριοθετεί μαζί με την παραβολή μια περιοχή. Για ποιο P η περίμετρός της είναι ελάχιστη;', 7: 'Η κάθετη στην εφαπτομένη της y = x² στο σημείο P τέμνει ξανά την παραβολή στο Q. Για ποιο P το μήκος του τόξου PQ είναι ελάχιστο;', 8: 'Για ποιες τιμές του a οι παραβολές y = x² + a και x = y² + a εφάπτονται; Για τη μία τιμή να βρεθεί το εμβαδόν της κοινής περιοχής.', 9: 'Στο διάγραμμα ισχύει AC = CB, OC = 10 και B(12, 10). Να βρεθεί η τεταγμένη του σημείου C.', 10: 'Να βρεθεί η εξίσωση της ευθείας που διέρχεται από την αρχή των αξόνων και χωρίζει το ορθογώνιο EFGH σε δύο ισεμβαδικά τετράπλευρα.', 11: 'Η ευθεία OA και η υπερβολή x² − y² = 1 ορίζουν χωρίο με εμβαδόν ln 7. Να βρεθούν οι συντεταγμένες (α, β) του σημείου A.', 12: 'Πώς προκύπτουν ο κύκλος, η έλλειψη, η παραβολή και η υπερβολή όταν ένα επίπεδο τέμνει έναν κώνο, σε μια εφαρμογή GeoGebra.', 13: 'Για δύο σημεία A, B μιας παραβολής, το τρίγωνο ABC μέγιστου εμβαδού έχει το C εκεί όπου η εφαπτομένη είναι παράλληλη στην AB. Με λύση σε PDF.', 14: 'Να βρεθεί το μήκος της διαδρομής P → A → C → B → P γύρω από τον κύκλο (x − 6)² + (y − 8)² = 25 από το P(12, 16) και οι συντεταγμένες των A, B.', 15: 'Βίντεο για την κλίση μιας ευθείας: τι σημαίνει γεωμετρικά ο συντελεστής διεύθυνσης και πώς υπολογίζεται.', 16: 'Η ευθεία y = kx είναι η διχοτόμος της γωνίας που σχηματίζουν οι ευθείες y = x και y = 3x. Να βρεθεί η τιμή του k.', 17: 'Πώς αναγνωρίζουμε από τη γενική εξίσωση Ax² + Bxy + Γy² + Δx + Εy + Ζ = 0 αν η κωνική τομή είναι έλλειψη, παραβολή ή υπερβολή.', 19: 'Η παραβολή y = x² − bx + c τέμνει τους άξονες στα A, B, C και ο κύκλος από τα A, B, C διέρχεται από το D. Να βρεθούν οι συντεταγμένες του D.', 20: 'Τα θέματα εξετάσεων 2013–2014 της Β΄ Λυκείου στα Μαθηματικά κατεύθυνσης από όλα τα σχολεία της Κύπρου, σε αρχεία PDF.', 21: 'Ο κύκλος ΑΒΓ έχει διάμετρο AB με A(−1, 8) και B(5, 0). Εξίσωση του κύκλου, συντεταγμένες του Γ, εφαπτομένη στο Γ και σχετική θέση με άλλον κύκλο.', 22: 'Το PQRS έχει κορυφές P(−4, 5), Q(−1, −4), R(4, 1) και κάθετες διαγώνιες που τέμνονται στο μέσο T της QS. Εξισώσεις ευθειών και γωνία κλίσης.', 23: 'Το ορθογώνιο ΑΒΓΔ έχει κορυφές (1, 5), (7, 9) και (9, 6). Ποια είναι η κλίση της ευθείας από την αρχή που το χωρίζει σε δύο ισεμβαδικά μέρη;', 24: 'Το P(10, 10) και το B απέχει από την αρχή διπλάσια απόσταση από το A. Αν το εμβαδόν του PAOB είναι 30, να βρεθεί η τεταγμένη του A.', 25: 'Ένα τετράγωνο έχει πλευρές με κλίσεις 1/4 και −4. Ποια είναι η κλίση της διαγωνίου του με θετική κλίση; Πολλαπλής επιλογής.', 26: 'Τα A, B βρίσκονται στους θετικούς ημιάξονες x και y και το Γ είναι το (3, 4). Να αποδειχθεί ότι η περίμετρος του τριγώνου ABC είναι μεγαλύτερη από 10.', 27: 'Οι ευθείες 2x + y = 4 και x + 4y = 8 ανακλώνται στους άξονες. Να αποδειχθεί ότι τα τέσσερα σημεία τομής είναι ομοκυκλικά.', 28: 'Σε έλλειψη με μεγάλο άξονα διπλάσιο από τον μικρό εγγράφεται ισόπλευρο τρίγωνο με κέντρο το κέντρο της και κορυφή Γ στο ανώτατο σημείο της.', 29: 'Να βρεθεί το μήκος της καμπύλης y = (2/3)(x − 1)^(3/2) για 1 ≤ x ≤ 4. Πολλαπλής επιλογής, με λύση σε PDF.', 30: 'Ένας κτηνοτρόφος δένει τα πρόβατά του σε κοντάρια στα A, B, Γ ώστε να βόσκουν σε κυκλικές περιοχές. Πρόβλημα με κύκλους στο επίπεδο.', 31: 'Δύο ημικύκλια S₋ και S₊ και ο γεωμετρικός τόπος των σημείων τομής των ευθειών Ax + By = 1 και Cx + Dy = 1 με (A, B) ∈ S₋, (C, D) ∈ S₊.', 32: 'Το τρίγωνο OPQ με O(0, 0), P(0, 2), Q(3, 0) στρέφεται γύρω από την αρχή κατά γωνία θ. Να βρεθούν οι συντεταγμένες του P′ συναρτήσει του θ.', 33: 'Πώς βρίσκουμε γεωμετρικά τις εστίες μιας έλλειψης, μιας παραβολής και μιας υπερβολής από το περίγραμμά τους, σε αρχείο PDF.', 34: 'Τρίωρο διαγώνισμα στις ευθείες για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, σε αρχείο PDF.', 35: '33 ασκήσεις στις ευθείες για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, σε αρχείο PDF.', 36: 'Διαγώνισμα στις ευθείες με τις απαντήσεις του, για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, σε αρχείο PDF.', 37: 'Διαγώνισμα στις ευθείες για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, σε αρχείο PDF.', 38: 'Πώς σχεδιάζεται βήμα προς βήμα μια παραβολή, σε ένα κινούμενο σχήμα από το mathwarehouse.com.', 39: 'Ο συντελεστής διεύθυνσης μιας ευθείας: τι σημαίνει λ > 0, λ < 0, λ = 0 και πότε δεν ορίζεται, με σχήματα.', 40: 'Από το σχήμα με τους δύο κύκλους να βρεθεί η εξίσωση της κοινής εφαπτομένης τους.', 41: 'Ιστορικό σημείωμα για τις κωνικές τομές: πώς μελέτησαν οι αρχαίοι Έλληνες μαθηματικοί την έλλειψη, την παραβολή και την υπερβολή.', 42: 'Τα θέματα της Τράπεζας Θεμάτων στα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, ταξινομημένα ανά παράγραφο, σε αρχείο PDF.', 43: 'Τα A, A′ είναι αντιδιαμετρικά σημεία του κύκλου x² + y² = 1. Ένας άλλος κύκλος διέρχεται από τα A, A′ και το S(3, 0). Να βρεθεί η τετμημένη του κέντρου του.', 44: 'Βιβλίο με θεωρία και ασκήσεις για τα Μαθηματικά Προσανατολισμού της Β΄ Λυκείου, σε αρχείο PDF.', 45: 'Επαναληπτικό διαγώνισμα στα διανύσματα για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, σε αρχείο PDF.', 46: 'Η x² + y² − 2xy − 5x + 5y + 6 = 0 παριστάνει δύο παράλληλες ευθείες. Γωνία με τον άξονα, εμβαδόν τετραγώνου και μεσοπαράλληλη. Από τον «Ευκλείδη Β΄».', 47: 'Βοήθημα για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, που ο εκδότης προσφέρει δωρεάν σε μαθητές και καθηγητές, σε αρχείο PDF.', 48: 'Διαγώνισμα στις ευθείες για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, από λύκειο της Καλαμαριάς, σε αρχείο PDF.', 49: 'Διαγώνισμα στα διανύσματα για τα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου, σε αρχείο PDF.'}

BLK=re.compile(r'<div[^>]*>\s*(?:<a [^>]*>)?\s*<img[^>]*>\s*(?:</a>)?\s*</div>')
UMI={cp:chr(ord('a')+cp-0x1D44E) for cp in range(0x1D44E,0x1D468)}|{0x1D455:'h'}|{cp:chr(ord('A')+cp-0x1D434) for cp in range(0x1D434,0x1D44E)}|{0x1D6ED:'M',0x1D6E2:'A'}|{cp:chr(ord('0')+cp-0x1D7CE) for cp in range(0x1D7CE,0x1D7D8)}|{cp:chr(ord('a')+cp-0x1D482) for cp in range(0x1D482,0x1D49C)}|{cp:chr(ord('A')+cp-0x1D468) for cp in range(0x1D468,0x1D482)}|{cp:chr(ord('a')+cp-0x1D41A) for cp in range(0x1D41A,0x1D434)}
out={};SZ={}
for k,p in enumerate(ids):
    if k in SKIP: continue
    j=json.load(open(p+'.json'));c=KX(j['content'])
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
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
