"""e1: Εξισώσεις 2025–2026. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={3:'Νεότερο διπλότυπο (2026-11-02) της e1#4 (2026-10-27): ίδιο κείμενο για την εξίσωση του πυραύλου (Tsiolkovsky)',
 17:'Νεότερο διπλότυπο (2026-09-04) της a14#5 (2025-06-26): ίδια άσκηση x/y = ((x²−y²)^(y/x)+1)/((x²−y²)^(y/x)−1)'}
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
def HB(c):
    c=re.sub(r'</?(?:html|body)\b[^>]*>|</?head>|<meta[^>]*>|<title>.*?</title>|<!DOCTYPE[^>]*>','',c,flags=re.S|re.I)
    return c
def S28(c):
    c=HB(c);n=re.sub(r"@import url\('https://fonts\.googleapis\.com[^']*'\);\s*",'',c);assert n!=c;return n
def S30(c):
    c=HB(c)
    c=re.sub(r'<link[^>]*katex[^>]*>\s*|<script[^>]*katex[^>]*>\s*</script>\s*|<script>\s*document\.addEventListener\("DOMContentLoaded".*?</script>\s*','',c,flags=re.S)
    def st(m):
        t=m.group(1)
        t=re.sub(r'(?m)^(\s*)body\s*\{',r'\1.cm30 {',t)
        t=re.sub(r'(?m)^(\s*)(h1|h2|h3|ul|li|strong|em|\.[\w-]+)\s*\{',lambda m:m.group(1)+('.cm30 '+m.group(2) if not m.group(2).startswith('.cm30') else m.group(2))+' {',t)
        return '<style>'+t+'</style>\n<div class="cm30">'
    n=re.sub(r'<style>(.*?)</style>',st,c,count=1,flags=re.S);assert n!=c
    return n.replace('katex-display','eqbox').rstrip()+'\n</div>\n'
P47=('<div style="text-align: justify;">Να λυθεί στο σύνολο των πραγματικών αριθμών η εξίσωση</div>\n'
 '<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\[e^{x^2-1}=x.\\]</div>\n')
TY={
 5:[(re.compile(r' ?:chatgpt-content-reference\{index="\d+"\}'),'')],
 13:[('https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/blms.12780','https://doi.org/10.1112/blms.12780')],
 16:[(re.compile(r'\s*\Z'),'\n</div>\n')],
 44:[('Να λυθεί η εξίσωση $$','Πόσες λύσεις έχει η εξίσωση $$'),('σο διάστημα&nbsp; $[0,\\pi].$','στο διάστημα $[0,\\pi]$;')],
 47:[('<a href="https://medium.com/@muhammadzainsarwar">',''),(re.compile(r'(alt="[^"]*"/>)</a></div>'),'\\1</div>\n'+P47)],
}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(DD2(DSTRIP(c)))) if f else (lambda c:DD2(DSTRIP(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
G=RX(r'<a [^>]*href="https://www\.google\.com/search[^"]*"[^>]*>(.*?)</a>',r'\1')
PRE={28:S28,30:S30,33:G,35:G,36:G,38:G,43:G,46:G,45:FIX([('\\[2x=\\mathrm{4x}-8\\]','\\[2x=4x-8\\]')])}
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
TITLE={0: '⚖️ Μαθηματικά το 2036: Πώς θα διδάσκονται οι εξισώσεις με την Τεχνητή Νοημοσύνη;', 1: '⚛️ Einstein 1905: Η Διάσημη Εξίσωση που Δεν Υπήρχε στο Πρωτότυπο Άρθρο!', 2: '🔢 Θεώρημα Tijdeman: Μόνο Πεπερασμένες Λύσεις στην Εξίσωση y^m=x^n+1', 4: '🚀 Η Εξίσωση του Πυραύλου: Πώς ο Λογάριθμος Καθορίζει την Ταχύτητα ενός Πυραύλου', 5: '🔢 Όταν ένα δισεκατομμύριο έλεγχοι δεν αρκούν: Η εξίσωση 313(x³+y³)=z³', 6: '🔢 Το πρόβλημα 1597: Μπορεί το √(1597x²+1) να είναι ακέραιος;', 7: '🔢 Διοφαντική εξίσωση με κλάσματα — Βρείτε τους θετικούς ακεραίους m και n', 8: '🔢 Παραγοντικά και τέλεια τετράγωνα — Βρείτε τους θετικούς ακεραίους x και y', 9: '🔢 Η εξίσωση του Pell — Μια απλή εξίσωση με άπειρες ακέραιες λύσεις', 10: '👽 Η εξίσωση του Drake — Πόσοι εξωγήινοι πολιτισμοί μπορεί να υπάρχουν στον Γαλαξία;', 11: '🔢 Ποια είναι η μεγαλύτερη δυνατή τιμή του a+b;', 12: '⚛️ Η εξίσωση του Schrödinger — Από την κβαντική θεωρία στη σύγχρονη τεχνολογία', 13: '🌊 Η Εικασία για την Εξίσωση του Euler – Μπορεί ένα Ρευστό να Σχηματίσει Οποιονδήποτε Κόμπο;', 14: '🔢 Μπορείτε να Λύσετε την Εξίσωση 2ˣ = x³² ;', 15: '⚡ Maxwell: Οι Εξισώσεις που Αποκάλυψαν ότι το Φως Είναι Κύμα', 16: '🔢 Η Εξίσωση Ramanujan–Nagell: Πέντε Λύσεις και Καμία Άλλη', 18: '🧮 Η Εξίσωση που Ξεχώριζε τον Μαθηματικό – Η Πρόκληση του Brahmagupta', 19: '📚 Εξισώσεις Α΄ Γυμνασίου: σχέδιο μαθήματος, φύλλο εργασίας, παρουσίαση, τεστ και λύσεις', 20: '🦋 Το Χάος Έχει Σχήμα Πεταλούδας: Ο Ελκυστής του Lorenz!', 21: 'Οι Εξισώσεις Navier–Stokes: Από τη Μηχανική των Ρευστών στη Formula 1', 22: 'Το Παράδοξο των Τριών Σφαιρών και το Τελευταίο Θεώρημα του Fermat', 23: 'Evolution Equations – Οι Εξισώσεις που Περιγράφουν Πώς Αλλάζει ο Κόσμος', 24: 'Η Εξίσωση Schrödinger και οι Εξισώσεις Πεδίου Einstein – Τα Θεμέλια της Σύγχρονης Φυσικής', 25: 'Οι 3 Εξισώσεις που Άλλαξαν τον Κόσμο: Dirac, Heisenberg και Schrödinger', 26: 'Η ιστορία Tartaglia–Cardano: η κυβική εξίσωση που γέννησε τους μιγαδικούς', 27: 'Λύσε την Εξίσωση P/5 + P = 18 | Σύντομη Άσκηση Άλγεβρας', 28: 'Σχέδιο Μαθήματος Νέας Εποχής: Εξίσωση 1ου Βαθμού & Κριτικός Έλεγχος της AI', 29: 'Η εξίσωση του Schrödinger με χιούμορ – Τι δεν καταλαβαίνεις;', 30: 'Ιστορία των Μαθηματικών: Η Εφεύρεση των Μιγαδικών Αριθμών', 31: 'Πλήθος μη αρνητικών ακέραιων λύσεων της x₁ + x₂ + x₃ + x₄ + 5x₅ = 15', 32: 'Λογάριθμοι και ακέραιοι: βρείτε το x από B₆ + B₇ = Bₓ', 33: 'Η Αληθινή Ιστορία της Λύσης των Κυβικών Εξισώσεων', 34: 'Η Εξίσωση Navier–Stokes: Το Άλυτο Μυστήριο των Ρευστών', 35: 'Η Εξίσωση του Pell: Από την Ινδία του Brahmagupta στη Θεωρία των Συνεχών Κλασμάτων', 36: 'Μόνο το 5% απάντησε σωστά σε αυτή την ερώτηση του Χάρβαρντ', 37: 'Εξίσωση με Θετικούς Ακέραιους: Όλες οι Λύσεις του x² + xy − y = 1993 — Βήμα προς Βήμα Ανάλυση', 38: '🧮 Η Ιστορία των Κυβικών Εξισώσεων: Από τη Βαβυλώνα έως τον Cardano και την Αναγέννηση', 39: '🌌 Reality Explained: Η Εξίσωση που Περιγράφει το Σύμπαν', 40: 'Το Πρόβλημα των Νομισμάτων και ο Αριθμός του Frobenius – Από τα 5 και 8 ευρώ στη Θεωρία Αριθμών', 41: 'Όταν το «Αδύνατο» Γίνεται Πραγματικότητα: Λύνοντας την εξίσωση sin(z)=2 στο Μιγαδικό Επίπεδο', 42: 'Οι Εξισώσεις Πεδίου του Einstein: Η Γλώσσα της Βαρύτητας και του Χωροχρόνου', 43: 'Η Εξίσωση του Pell: Ένα Αρχαίο Μαθηματικό Μυστήριο', 44: 'Πόσες λύσεις έχει η sin((π/2)cos x) = cos((π/2)sin x) στο [0, π];', 45: '🧮 Άλγεβρα στο πιάτο: Ούτε στη σούπα δε γλιτώνουμε από τα μαθηματικά!', 46: '👽 Η Εξίσωση του Drake — Μπορούμε να Υπολογίσουμε Πόσοι Εξωγήινοι Υπάρχουν;', 47: 'Εξίσωση Εισαγωγής στο Harvard – Ποιος θα τη Λύσει;', 48: 'Ταυτότητες ή Εξισώσεις;', 49: 'Η Εξίσωση Ramanujan–Nagell'}
D={0: 'Ένα υποθετικό σενάριο για το 2036: πώς μπορεί να διδάσκονται οι εξισώσεις στο σχολείο με τη βοήθεια της Τεχνητής Νοημοσύνης.', 1: 'Το E = mc² δεν εμφανίζεται με αυτή τη μορφή στο άρθρο του Einstein του 1905. Τι έγραψε πραγματικά και πώς έφτασε στη διάσημη εξίσωση;', 2: 'Μπορούν δύο τέλειες δυνάμεις να διαφέρουν κατά 1; Το θεώρημα Tijdeman δείχνει ότι η y^m = x^n + 1 έχει μόνο πεπερασμένες λύσεις.', 4: 'Η εξίσωση του πυραύλου του Tsiolkovsky Δv = vₑ ln(m₀/m_f): γιατί ο λογάριθμος κάνει τα επιπλέον καύσιμα όλο και λιγότερο αποδοτικά.', 5: 'Η εξίσωση 313(x³ + y³) = z³ έχει θετικές ακέραιες λύσεις, αλλά οι μικρότερες είναι τεράστιες: γιατί οι υπολογιστικοί έλεγχοι δεν αρκούν.', 6: 'Υπάρχει θετικός ακέραιος x ώστε το √(1597x² + 1) να είναι ακέραιος; Το ερώτημα οδηγεί στην εξίσωση Pell y² − 1597x² = 1.', 7: 'Βρείτε όλους τους θετικούς ακεραίους m, n με 1/m + 1/n − 1/(mn²) = 3/4. Με υπόδειξη και πλήρη λύση μέσω διαιρετότητας.', 8: 'Βρείτε όλους τους θετικούς ακεραίους x, y με 6(x! + 3) = y² + 5, δηλαδή y² = 6x! + 13. Με υπόδειξη για έλεγχο υπολοίπων.', 9: 'Η εξίσωση του Pell x² − dy² = 1: μια απλή διοφαντική εξίσωση με άπειρες ακέραιες λύσεις, η ιστορία της και πώς παράγονται οι λύσεις της.', 10: 'Η εξίσωση του Drake (1961): οι παράγοντες που καθορίζουν πόσοι επικοινωνούντες εξωγήινοι πολιτισμοί μπορεί να υπάρχουν στον Γαλαξία.', 11: 'Οι a, b είναι ακέραιοι μικρότεροι του 500 με 15a − 13b = 1. Ποια είναι η μεγαλύτερη δυνατή τιμή του a + b; Με υπόδειξη.', 12: 'Η εξίσωση του Schrödinger περιγράφει την εξέλιξη της κυματοσυνάρτησης και βρίσκεται πίσω από τρανζίστορ, λέιζερ και σύγχρονη τεχνολογία.', 13: 'Μπορεί μια γραμμή ροής ενός ιδανικού ρευστού να σχηματίσει οποιονδήποτε κόμπο; Η εικασία για τις εξισώσεις Euler και η απόδειξή της.', 14: 'Να λυθεί στους πραγματικούς η εξίσωση 2ˣ = x³². Πόσες πραγματικές λύσεις έχει και μπορούν να βρεθούν χωρίς αριθμητική προσέγγιση;', 15: 'Οι εξισώσεις του Maxwell προβλέπουν ηλεκτρομαγνητικά κύματα που διαδίδονται με την ταχύτητα του φωτός: το φως είναι κύμα.', 16: 'Η εξίσωση Ramanujan–Nagell 2ⁿ − 7 = x² έχει ακριβώς πέντε λύσεις, για n = 3, 4, 5, 7 και 15. Η ιστορία και η απόδειξη.', 18: '«Όποιος λύσει την x² − 92y² = 1 μέσα σε έναν χρόνο είναι μαθηματικός»: η πρόκληση του Brahmagupta και η εξίσωση του Pell.', 19: 'Πλήρες πακέτο για τις εξισώσεις στην Α΄ Γυμνασίου: σχέδιο μαθήματος, φύλλο εργασίας, παρουσίαση, τεστ αξιολόγησης και λύσεις.', 20: 'Τρεις απλές διαφορικές εξισώσεις δίνουν τον ελκυστή του Lorenz: χαοτική συμπεριφορά με σχήμα πεταλούδας.', 21: 'Οι εξισώσεις Navier–Stokes περιγράφουν την κίνηση των ρευστών, όπως η ροή του αέρα γύρω από ένα μονοθέσιο της Formula 1.', 22: 'Ένα γεωμετρικό παζλ με τρεις σφαίρες που καταλήγει στην 150³ = 144³ + 73³ και στο Τελευταίο Θεώρημα του Fermat.', 23: 'Οι εξισώσεις εξέλιξης περιγράφουν πώς αλλάζει ένα σύστημα με τον χρόνο: από τη διάδοση της θερμότητας έως τα κύματα και τη ροή των ρευστών.', 24: 'Η εξίσωση Schrödinger και οι εξισώσεις πεδίου του Einstein: οι δύο θεμελιώδεις εξισώσεις της κβαντικής μηχανικής και της γενικής σχετικότητας.', 25: 'Οι εξισώσεις των Dirac, Heisenberg και Schrödinger που άλλαξαν τη Φυσική και τον τρόπο που κατανοούμε τον μικρόκοσμο.', 26: 'Η διαμάχη Tartaglia–Cardano για τον τύπο της κυβικής εξίσωσης και πώς η «άχρηστη» φόρμουλα οδήγησε στους μιγαδικούς αριθμούς.', 27: 'Λύσε την εξίσωση P/5 + P = 18: μια σύντομη άσκηση άλγεβρας με κλάσματα για όλες τις ηλικίες. Μπορείς να βρεις την τιμή του P;', 28: 'Σχέδιο μαθήματος για την εξίσωση 1ου βαθμού στην Α΄ Γυμνασίου, με κριτικό έλεγχο των απαντήσεων της Τεχνητής Νοημοσύνης.', 29: '«What part of … don’t you understand?» Η εξίσωση του Schrödinger με χιούμορ, και τι σημαίνει πραγματικά κάθε όρος της.', 30: 'Πώς οι κυβικές εξισώσεις και ο τύπος του Cardano ανάγκασαν τους μαθηματικούς να δεχτούν τους μιγαδικούς αριθμούς, με τον Bombelli.', 31: 'Πόσες μη αρνητικές ακέραιες λύσεις έχει η x₁ + x₂ + x₃ + x₄ + 5x₅ = 15; Άσκηση συνδυαστικής στα ελληνικά και στα αγγλικά.', 32: 'Αν Aₙ = 1 + 3 + ⋯ + (2n − 1) και Bₙ = log A₁ + ⋯ + log Aₙ, βρείτε το x με B₆ + B₇ = Bₓ. Πολλαπλής επιλογής, με λύση.', 33: 'Η αληθινή ιστορία της λύσης των κυβικών εξισώσεων: del Ferro, Tartaglia, Cardano και Ferrari στην Ιταλία της Αναγέννησης.', 34: 'Η εξίσωση Navier–Stokes και το βραβείο ενός εκατομμυρίου δολαρίων: γιατί η ύπαρξη ομαλών λύσεων παραμένει άλυτο πρόβλημα.', 35: 'Η εξίσωση του Pell x² − dy² = 1 από τον Brahmagupta και τον Bhaskara έως τη θεωρία των συνεχών κλασμάτων.', 36: 'Πόσο κάνει (−1)^√π; Μια «ερώτηση του Χάρβαρντ» που οδηγεί στους μιγαδικούς αριθμούς και στον τύπο του Euler.', 37: 'Βρείτε όλες τις θετικές ακέραιες λύσεις της x² + xy − y = 1993 με παραγοντοποίηση: (x − 1)(x + y + 1) = 1992.', 38: 'Η ιστορία των κυβικών εξισώσεων από τις πλάκες της Βαβυλώνας και τον al-Khwarizmi έως τον Cardano και την Αναγέννηση.', 39: 'Η εξίσωση πεδίου του Einstein G_μν + Λg_μν = κT_μν: πώς συνδέει τη γεωμετρία του χωροχρόνου με την ύλη και την ενέργεια.', 40: 'Το πρόβλημα των νομισμάτων: με κέρματα 5 και 8 ευρώ ποιο είναι το μεγαλύτερο ποσό που δεν σχηματίζεται; Ο αριθμός του Frobenius.', 41: 'Η εξίσωση sin z = 2 δεν έχει πραγματικές λύσεις, αλλά στους μιγαδικούς έχει άπειρες. Πώς τις βρίσκουμε βήμα προς βήμα.', 42: 'Οι εξισώσεις πεδίου του Einstein R_μν − ½Rg_μν + Λg_μν = (8πG/c⁴)T_μν: η γλώσσα της βαρύτητας και του χωροχρόνου.', 43: 'Η εξίσωση του Pell x² − Dy² = 1: ένα αρχαίο μαθηματικό μυστήριο με σύγχρονες εφαρμογές, ακόμη και στην κρυπτογραφία.', 44: 'Πόσες λύσεις έχει η εξίσωση sin((π/2)cos x) = cos((π/2)sin x) στο διάστημα [0, π]; Πολλαπλής επιλογής από 0 έως 4.', 45: 'Ούτε στη σούπα δε γλιτώνουμε από τα μαθηματικά: το κουτάλι γράφει 2x = 4x − 8. Μπορείτε να βρείτε το x;', 46: 'Μπορούμε να υπολογίσουμε πόσοι εξωγήινοι πολιτισμοί υπάρχουν; Η εξίσωση του Drake και οι αβεβαιότητες των παραγόντων της.', 47: 'Μια εξίσωση «εισαγωγής στο Harvard»: να λυθεί η e^(x² − 1) = x. Πόσες πραγματικές λύσεις έχει;', 48: 'Για έξι τριγωνομετρικές σχέσεις σε τρίγωνο ABC αποφασίστε αν είναι ταυτότητα, που ισχύει για κάθε τρίγωνο, ή εξίσωση.', 49: 'Η εξίσωση Ramanujan–Nagell 2ⁿ − 7 = x²: οι μόνες φυσικές λύσεις είναι για n = 3, 4, 5, 7 και 15.'}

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
