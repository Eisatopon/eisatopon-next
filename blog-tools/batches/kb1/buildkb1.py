"""kb1: Μαθηματικά κατεύθυνσης Β Λυκείου 5/2024–10/2026. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={22:'Νεότερο διπλότυπο (2025-05-05) της kb1#39 (2024-09-07): ίδια άσκηση (παραβολή εφαπτόμενη στις y=2x+3, y=x+2, y=−x+6, μέγιστο εγγεγραμμένο ορθογώνιο)',
 32:'Κύριος σύνδεσμος askisopolis.gr → σελίδα «server-security-challenge» αντί για το αρχείο — δεν επαληθεύεται',
 36:'Κύριος σύνδεσμος bakouros.gr (PDF τεστ) → soft 404 — δεν επαληθεύεται',
 29:'Νεότερο διπλότυπο (2025-02-20) της kb1#30 (2025-01-08): ίδιο PDF «ΕΥΘΕΙΑ-ΕΝΔΟΣΧΟΛΙΚΕΣ-ΣΗΜΕΙΩΣΕΙΣ» (bakouros)· ο σύνδεσμος της #29 επιστρέφει HTML',
 45:'Κύριος σύνδεσμος schools.patakis.gr → 403 — δεν επαληθεύεται'}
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
def HB(c):
    return re.sub(r'</?(?:html|body)\b[^>]*>|</?head>|<meta[^>]*>(?:</meta>)?|<title>.*?</title>|<!DOCTYPE[^>]*>','',c,flags=re.S|re.I)
def S26(c):
    c=HB(c)
    def st(m):
        t=re.sub(r'(?m)^(\s*)(\.[\w-]+)\s*\{',r'\1.cm26 \2 {',m.group(1))
        return '<style>'+t+'</style>\n<div class="cm26">'
    n=re.sub(r'<style>(.*?)</style>',st,c,count=1,flags=re.S);assert n!=c
    i=n.rfind('Από το σχολικό βιβλίο');assert i>0
    return n[:i].rstrip()+'\n</div>\n<div style="text-align: justify;">'+n[i:].rstrip()+'</div>\n'
def P4(c):
    m=re.search(r'<div class="separator".*?<img[^>]*>.*?</div>|<img[^>]*>',c,re.S);assert m
    D='<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\[%s\\]</div>'
    J='<div style="text-align: justify;">%s</div>'
    return '\n'.join([J%'Δίνεται η εξίσωση',D%'10x^2-6xy+4x+y^2=621,',J%'της οποίας η καμπύλη είναι έλλειψη (φαίνεται στο σχήμα). Να βρείτε όλα τα διατεταγμένα ζεύγη μη αρνητικών ακεραίων \\((x,y)\\) που την ικανοποιούν.',m.group(0),
      J%'<em>Υπόδειξη:</em> Με συμπλήρωση τετραγώνων η εξίσωση γράφεται',D%'(x+2)^2+(y-3x)^2=625=25^2.',J%'Αναζητήστε λοιπόν τους τρόπους να γραφτεί το \\(625\\) ως άθροισμα δύο τετραγώνων.'])
TY={12:[('Γγια ποια','Για ποια')],24:[('εξίσωση τους ύψους','εξίσωση του ύψους')],31:[('$y = x 2 – ax–a$','$y = x^2 – ax–a$'),(re.compile(r'\$R\$'),'${R}$')],17:[('$c(O, R)$','$c(O,R)$')],37:[('Να βρθει','Να βρεθεί')],48:[('συντεγμένες','συντεταγμένες')],39:[('Να βρεθεί η το μέγιστο','Να βρεθεί το μέγιστο')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    f=(lambda c,f=f:re.sub(r'(\\mathrm\{(?:ημ|συν|εφ|σφ)\})\\,(\^)',r'\1\2',f(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={4:P4,26:S26,
 9:RX(r'<a [^>]*href="https://www\.google\.com/search[^"]*"[^>]*>(.*?)</a>',r'\1'),
 27:CH(RX(r'<a href="https://pbs\.twimg\.com/[^"]*">(.*?)</a>',r'\1'),RX(r'<a href="https://x\.com/kazakov_yu">(.*?)</a>',r'\1')),
 13:ADD('\\lim_{x\\to\\infty}\\left(\\frac{x}{x^2+1^2}+\\frac{x}{x^2+2^2}+\\frac{x}{x^2+3^2}+\\cdots\\right)=\\frac{\\pi}{2}')}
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
TITLE={0: '🟡 Η Μεγαλύτερη Έλλειψη που Χωρά σε ένα Ημικύκλιο — Ποια Είναι η Εκκεντρότητά της;', 1: 'Η Μοναδική Ευθεία που Εφάπτεται Δύο Φορές σε Πολυωνυμική Καμπύλη', 2: 'Σχέδιο μαθήματος Β΄ Λυκείου: η ευθεία στο επίπεδο', 3: 'Τύποι Τριγώνου: Νόμος Ημιτόνου, Νόμος του Συνημιτόνου (Al-Kashi) και ο Τύπος του Ήρωνα', 4: 'Ποια σημεία (x, y) βρίσκονται πάνω στην έλλειψη;', 5: 'Όταν η παραβολή αρχίζει να… γλιστρά — Βρείτε το σημείο C!', 6: 'Παραβολή και εμβαδά τριγώνων — υπολογίστε το εμβαδό του ΔDBC', 7: 'Διανυσματικό Άθροισμα σε Ορθογώνιο Τρίγωνο', 8: 'Τρίγωνο σε Παραβολή με Δοσμένο Εμβαδόν', 9: 'Οι τομές του κώνου (Conic Sections)', 10: 'Όταν το τετράγωνο αγγίζει τον κύκλο', 11: 'Πώς Υπολογίζουμε το Εμβαδόν μιας Έλλειψης;', 12: 'Μέγιστο Εμβαδόν Ορθογωνίου', 13: 'Υπολογισμός Ορίου Απειροσειράς', 14: 'Απόσταση Σημείου από την Αρχή με Κλίμακα', 15: 'Συστήματα Εξισώσεων Ελλείψεων: Υπολογισμός Σημείου Σύγκρουσης Οχημάτων', 16: 'Υπολογισμός Απόστασης Μπαλονιού με Βάση Δύο Ευθείες και Κλίσεις', 17: 'Θεωρήματα Hamilton και Euler με διανύσματα', 18: 'Το Θεώρημα Καραθεοδωρή', 19: 'Περιγραφή Ελλείψεων και των Εξισώσεών τους', 20: 'Ενιαία τελική γραπτή εξέταση 2025: Μαθηματικά Β΄ Λυκείου κατεύθυνσης (Κύπρος)', 21: 'Βελτιστοποιώντας ένα σουτ στο ποδόσφαιρο', 23: 'Κλίση Παράλληλης Ευθείας Βιβλίου', 24: '🏅 Διαγωνισμοί: το ύψος τριγώνου από τις εξισώσεις των πλευρών του', 25: 'Κωνικές τομές και εκκεντρότητα', 26: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: οκτώ ασκήσεις στον κύκλο', 27: '📘 Τεταγμένη σημείου: να βρεθεί το m', 28: 'Συντεταγμένες Σημείου Τομής', 30: 'Μαθηματικά Προσανατολισμού Β΄ Λυκείου: μεθοδολογία και ασκήσεις στην ευθεία', 31: 'Οι συντεταγμένες του Τ', 33: 'Ευθεία και παραβολή', 34: 'Συντεταγμένα αθροίσματα', 35: 'Μαθηματικά κατεύθυνσης Β΄ Λυκείου: διαγώνισμα στα διανύσματα (1ο κεφάλαιο)', 37: 'Άθροισμα τεταγμένων', 38: '📘 Φωτεινή ακτίνα', 39: 'Οριοθέτηση ορθογωνίου', 40: '📘 Τέσσερις ευθείες', 41: 'Εσωτερικό γινόμενο διανυσμάτων', 42: '📘 Κάθετες ευθείες: γιατί λ₁·λ₂ = −1', 43: '📘 Πράσινο τρίγωνο: η εφαπτομένη της y = 1/x² στο P(1, 1)', 44: 'Εστίες μιας έλλειψης', 46: '📘 Έξι διανύσματα: πότε το ABCD είναι παραλληλόγραμμο', 47: 'Παραβολές και εγγράψιμο', 48: '📘 Σημείο τομής δύο ευθύγραμμων τμημάτων', 49: 'Συμμετρικές ευθείες'}
D={0: 'Από όλες τις ελλείψεις που εγγράφονται σε ημικύκλιο με τον μεγάλο άξονα παράλληλο στη διάμετρο, ποια εκκεντρότητα έχει εκείνη με το μέγιστο εμβαδόν;', 1: 'Για f(x) = x⁴ + 2x³ − 11x² υπάρχει ακριβώς μία ευθεία που εφάπτεται στη γραφική παράσταση σε δύο διαφορετικά σημεία. Να βρεθεί η εξίσωσή της.', 2: 'Σχέδιο μαθήματος 45 λεπτών για τη Β΄ Λυκείου: μορφές της εξίσωσης ευθείας, κλίση, παράλληλες και κάθετες ευθείες, με φύλλο εργασίας.', 3: 'Με την ορίζουσα διανυσμάτων αποδεικνύονται ο νόμος των ημιτόνων, ο νόμος του συνημιτόνου (Al-Kashi) και ο τύπος του Ήρωνα για το εμβαδόν τριγώνου.', 4: 'Να βρεθούν όλα τα ζεύγη μη αρνητικών ακεραίων (x, y) πάνω στην έλλειψη 10x² − 6xy + 4x + y² = 621, που γράφεται (x + 2)² + (y − 3x)² = 625.', 5: 'Η παραβολή y = 4 − x² μετατοπίζεται ώστε η κορυφή της να κινείται πάνω στην ευθεία y = x + 4. Να βρεθούν οι συντεταγμένες του νέου σημείου τομής C.', 6: 'Μια παραβολή περνά από τα B(0, 5), C(5, 0) και A(r, 0), και το εμβαδόν του ABC είναι 5. Να βρεθεί το εμβαδόν του τριγώνου DBC, όπου D η κορυφή της.', 7: 'Σε ορθογώνιο ισοσκελές τρίγωνο με BA = BC = √2, η υποτείνουσα χωρίζεται σε 2025 ίσα τμήματα. Να βρεθεί το μέτρο του αθροίσματος των διανυσμάτων BPₖ.', 8: 'Οι κορυφές του τριγώνου ABC βρίσκονται στην παραβολή y = x², με το A στην αρχή και τη βάση BC οριζόντια. Αν το εμβαδόν είναι 64, πόσο είναι το BC;', 9: 'Κύκλος, έλλειψη, υπερβολή και παραβολή ως τομές διπλού κώνου με επίπεδο: οι εξισώσεις τους και πού τις συναντάμε στη φύση και στην τεχνολογία.', 10: 'Ένα τετράγωνο εφάπτεται εξωτερικά στον κύκλο x² + y² = 1 και έχει δύο κορυφές στον κύκλο x² + y² = 4. Πόσο είναι η πλευρά του; AMC 2012.', 11: 'Τι είναι η έλλειψη, πώς προκύπτει ως κωνική τομή, ο ορισμός της με τις εστίες και ο τύπος E = π·a·b για το εμβαδόν της.', 12: 'Ένα ορθογώνιο KLMN έχει δύο κορυφές στον άξονα x και δύο στην παραβολή y = 4 − x². Για ποια τιμή του a το εμβαδόν του είναι μέγιστο;', 13: 'Να αποδειχθεί ότι το όριο του αθροίσματος x/(x² + 1²) + x/(x² + 2²) + x/(x² + 3²) + ⋯ καθώς x → ∞ είναι π/2.', 14: 'Η βάση ενός μπανγκαλόου είναι στα A(−4, 0) και B(6, 0), σε απόσταση 30 m. Πόσα μέτρα απέχει από την αρχή των αξόνων ένα κιόσκι στο Γ(9, 3);', 15: 'Δύο αυτοκινητάκια κινούνται σε τροχιές με σχήμα έλλειψης και κύκλου. Λύνοντας το σύστημα των εξισώσεών τους βρίσκουμε πού μπορεί να συγκρουστούν.', 16: 'Ένα μπαλόνι ανεβαίνει πάνω στην ευθεία 3x − 4y = 0 και κατεβαίνει πάνω στην x + 2y + k = 0. Υπολογισμός αποστάσεων με τις κλίσεις των δύο ευθειών.', 17: 'Με διανύσματα αποδεικνύεται ότι OH = OA + OB + OΓ (Hamilton) και ότι το ορθόκεντρο, το βαρύκεντρο και το περίκεντρο είναι συνευθειακά (ευθεία Euler).', 18: 'Για σημείο O στο εσωτερικό τριγώνου ισχύει E_A·OA + E_B·OB + E_Γ·OΓ = 0 (διανύσματα). Το θεώρημα του Καραθεοδωρή και εφαρμογές του.', 19: 'Οι εξισώσεις της έλλειψης με κέντρο την αρχή ή το (h, k) και μεγάλο άξονα οριζόντιο ή κατακόρυφο, με τέσσερα σχήματα.', 20: 'Τα θέματα της ενιαίας τελικής γραπτής εξέτασης 2025 στα Μαθηματικά κατεύθυνσης της Β΄ Λυκείου στην Κύπρο, σε αρχείο PDF.', 21: 'Τα δοκάρια του τέρματος είναι στα A(4, 0) και B(−4, 0). Υπολογισμός της γωνίας σουτ ∠AQB από το Q(−5, −10) και βελτιστοποίησή της για μεταβλητό σημείο.', 23: 'Τα βιβλία σχηματίζουν γωνία 150° με το ράφι. Ποια είναι η κλίση της ευθείας d που είναι παράλληλη στην πλευρά AB του βιβλίου; Πολλαπλής επιλογής.', 24: 'Οι πλευρές ενός τριγώνου έχουν εξισώσεις 3411x + 5191y − 11417 = 0, 4435x + 7239y − 10393 = 0 και 7574x − 3787y + 15451 = 0. Να βρεθεί το ύψος προς την τρίτη.', 25: 'Οι κωνικές τομές και η εκκεντρότητά τους σε ένα σχήμα: κύκλος (e = 0), έλλειψη (0 < e < 1), παραβολή (e = 1) και υπερβολή (e > 1).', 26: 'Οκτώ ασκήσεις στον κύκλο για τη Β΄ Λυκείου: εξίσωση κύκλου, εφαπτόμενες, χορδές και δύναμη σημείου. Από το σχολικό βιβλίο της Κύπρου.', 27: 'Από το σχήμα με την παραβολή f(x) = x² και τους κύκλους, να βρεθεί η τιμή του m.', 28: 'Από το γράφημα δύο ευθειών, A και B, να βρεθούν οι συντεταγμένες του σημείου τομής τους.', 30: 'Μεθοδολογία και ασκήσεις για την εξίσωση της ευθείας στα Μαθηματικά Προσανατολισμού της Β΄ Λυκείου, σε αρχείο PDF.', 31: 'Η παραβολή y = x² − ax − a τέμνει τους άξονες στα P, Q, R. Ο κύκλος από τα P, Q, R τέμνει ξανά τον άξονα Ox στο T. Να βρεθούν οι συντεταγμένες του T.', 33: 'Η ευθεία y = mx + k εφάπτεται της y = ax² + bx + c στο (p, q). Αν m = 8a² + 4ab + 12ac + b, να βρεθεί το p συναρτήσει των a, b, c.', 34: 'Να βρεθεί η κλίση της ευθείας που διέρχεται από δύο σημεία με συντεταγμένες αθροίσματα γεωμετρικών προόδων.', 35: 'Διαγώνισμα στο 1ο κεφάλαιο, τα διανύσματα, των Μαθηματικών κατεύθυνσης της Β΄ Λυκείου, σε αρχείο PDF.', 37: 'Οι ευθείες y = x, y = ax και y = bx + c σχηματίζουν ισόπλευρο τρίγωνο εμβαδού 1. Να βρεθεί το άθροισμα των τεταγμένων των κορυφών του.', 38: 'Μια ακτίνα κατά μήκος της y = 5x + 40 ανακλάται σε καθρέφτη πάνω στην y = 10x. Να βρεθεί η εξίσωση της ανακλώμενης ακτίνας.', 39: 'Μια παραβολή με κατακόρυφο άξονα εφάπτεται στις y = 2x + 3, y = x + 2 και y = −x + 6. Να βρεθεί το μέγιστο εμβαδόν εγγεγραμμένου ορθογωνίου.', 40: 'Οι ευθείες y = ax + 1 και y = 2ax + 3 τέμνονται στο A, και οι y = 3ax + 6, y = 4ax + 10 στο B. Αν AB = √629/5, να βρεθεί ο θετικός ακέραιος a.', 41: 'Ο ορισμός του εσωτερικού γινομένου δύο διανυσμάτων, α·β = |α|·|β|·συνφ, με σχήμα για τη γεωμετρική του ερμηνεία.', 42: 'Οι κάθετες ευθείες έχουν κλίσεις με γινόμενο −1. Ένα κινούμενο σχήμα δείχνει γιατί ισχύει η σχέση λ₁·λ₂ = −1.', 43: 'Να βρεθεί το εμβαδόν του τριγώνου που σχηματίζεται από τους άξονες και την εφαπτομένη της y = 1/x² στο σημείο P(1, 1).', 44: 'Ένα κινούμενο σχήμα για τις εστίες μιας έλλειψης και τη σχέση της με τον κύκλο που έχει διάμετρο τον μεγάλο άξονά της.', 46: 'Σε κυρτό τετράπλευρο ABCD με διαγώνιες που τέμνονται στο O ισχύει AB + AD + AO = BC + DC + OC (διανύσματα). Να αποδειχθεί ότι είναι παραλληλόγραμμο.', 47: 'Αν δύο παραβολές με άξονες παράλληλους στους άξονες συντεταγμένων τέμνονται σε τέσσερα σημεία, αυτά ανήκουν σε κύκλο. Ένα αριθμητικό παράδειγμα.', 48: 'Πώς βρίσκουμε τις συντεταγμένες του σημείου τομής δύο ευθύγραμμων τμημάτων όταν γνωρίζουμε τις συντεταγμένες των άκρων τους.', 49: 'Αν η ευθεία y = mx + b είναι συμμετρική της x − 3y + 11 = 0 ως προς τον άξονα x, να βρεθεί το άθροισμα m + b. Πολλαπλής επιλογής.'}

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
