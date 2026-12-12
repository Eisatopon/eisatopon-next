"""o1: Ολοκληρώματα 2026 (1–50). Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={2:'DUP νεότερο αντίγραφο του #3 (Όγκος σφαίρας με τριπλό ολοκλήρωμα, 2026-10-26)',
 19:'DUP νεότερο του 5958651675836645124 (2023-11-04 «∫ Ολοκλήρωμα: 22/7 > π», ίδιο πρόβλημα Putnam με λύση)',
 46:'DUP νεότερο του 6669187826155159415 (2026-01-29 «Ποιο είναι το PIN;», ίδιο viral ολοκλήρωμα)'}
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
def GEN(c):
    c=re.sub(r'<!--(?!more-->).*?-->\n?','',c,flags=re.S)
    c=re.sub(r'<script\b[^>]*>.*?</script>\s*','',c,flags=re.S)
    c=re.sub(r'\s*:?contentReference\[oaicite:\d+\]\{index=\d+\}','',c)
    if '<article' not in c: c=WRAP(c)
    return c
P18=['(0)','(1)','(1,2,3,4,5,\\ldots)','(1,5,9,13,\\ldots)','(1/\\pi)','(1/\\sqrt n)','(2/\\pi)','(2a,a,2a,a,2a,\\ldots)','(4n+1)','(a)','(a=1)','(e^{-x^2})','(n)','(z=-1)']
def PAR18(c):
    parts=re.split(r'(\\\[.*?\\\]|<[^>]+>)',c,flags=re.S);n=0
    for i in range(0,len(parts),2):
        for s in P18:
            t=parts[i]
            parts[i]=re.sub(r'(?<!\\)'+re.escape(s),lambda m:'\\('+s[1:-1]+'\\)',t)
            n+=parts[i]!=t
    assert n>=10,n
    return ''.join(parts)
ST={}
FULL={}
PRE={18:PAR18,29:lambda c:c.rstrip()+'\n</div>\n'}
FIMG={}
TY={15:[('\\sqrt{e^{\\int_0^1 f(x)}dx}}\\]','\\sqrt{e^{\\int_0^1 f(x)\\,dx}}}\\]')],
 23:[(' — επαληθεύσαμε αριθμητικά, και το αποτέλεσμα είναι πράγματι ακριβώς π.',', ώστε το αποτέλεσμα να είναι ακριβώς \\(\\pi\\).')],
 27:[('Ήδη ο <strong>Euler</strong> γνώριζε, ήδη από το 1781, ότι:','Ήδη από το 1781 ο <strong>Euler</strong> γνώριζε ότι:'),
     ('\\pi/2 - 4{,}6\\times10^{-11}','\\pi/2 - 2{,}31\\times10^{-11}'),
     ('στο δέκατο τρίτο ολοκλήρωμα','στο όγδοο ολοκλήρωμα (αυτό με τον παράγοντα \\( \\text{sinc}(x/15) \\))')],
 31:[('Και οι δύο ταυτότητες προκύπτουν άμεσα από τον γνωστό τύπο:\nΚαι οι δύο ταυτότητες','Και οι δύο ταυτότητες'),
     ('\\qquad 0 < a < b','\\qquad 0 &lt; a &lt; b'),
     ('ανασυνθέτουν ακριβώς τους παράγοντες του \\( \\phi \\).\n','ανασυνθέτουν ακριβώς τους παράγοντες του \\( \\varphi \\).\n</p>\n</div>\n')],
 36:[('🌙 Το «Όνειρο του Πρωτοετούς»</div>','🌙 Το «Όνειρο του Δευτεροετούς»</div>')],
 45:[(re.compile(r'\\\[\s*i\\pi = \\ln\(-1\)\s*\\\]'),'Επειδή \\(\\dfrac{1+i}{i}=1-i\\) και \\(\\dfrac{1-i}{-i}=1+i\\), η αγκύλη ισούται με \\(\\ln\\dfrac{1-i}{1+i}=\\ln(-i)\\), οπότε η σχέση γίνεται \\(\\dfrac{\\pi}{4}=\\dfrac{i}{2}\\ln(-i)\\), δηλαδή \\(\\ln(-i)=-\\dfrac{i\\pi}{2}\\), οπότε \\[-i=e^{-i\\pi/2}\\] και, υψώνοντας στο τετράγωνο, \\[-1=e^{-i\\pi}=e^{i\\pi}.\\]')]}
GL=[('Nα ','Να '),('Toυ ','Του '),('Tου ','Του '),('Tων ','Των '),('Tα ','Τα '),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),('′′',"''"),('′',"'"),
    ('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/'),('http://eisatopon.blogspot.gr/','https://www.eisatopon.gr/')]
def _comp(f):
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c)))))))) if f else (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(c)))))))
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
TITLE={0: '📐 Το στερεό του Steinmetz: Η τομή δύο κυλίνδρων και η εκπληκτική γεωμετρία της', 1: '📐 Θεώρημα του Mamikon: Υπολογισμός Εμβαδών Χωρίς Ολοκληρώματα', 3: '🔵 Όγκος Σφαίρας με Τριπλό Ολοκλήρωμα: Πώς Προκύπτει το V=4πr³/3', 4: '∫ Borwein Integrals: Όταν ένα Τέλειο Μαθηματικό Μοτίβο Σπάει Ξαφνικά', 5: '∫ Το τελευταίο πρόβλημα Calculus του HMMT 2002 — Μια λύση χωρίς να βρούμε ποτέ τη συνάρτηση', 6: '🔢 Πολυώνυμα και ολοκλήρωμα — Ποιο είναι το υπόλοιπο της διαίρεσης;', 7: '🥚 Το μαθηματικό αυγό — Μπορείτε να βρείτε τον όγκο του;', 8: '🌊 Ποιο είναι το εμβαδόν ανάμεσα σε δύο ημιτονοειδείς καμπύλες;', 9: '∫ Το Όνειρο του Δευτεροετή – Sophomore’s Dream', 10: '♠ Ένα Ολοκλήρωμα με τη Συνάρτηση Digamma – Πρόβλημα από το Romanian Mathematical Magazine', 11: '🧩 Ένα «Τρομακτικό» Ολοκλήρωμα που Κρύβει Κάτι Πολύ Απλό', 12: '⚛️ Ο Feynman και το Άθροισμα Όλων των Δυνατών Διαδρομών', 13: '🧮 Ένα Ολοκλήρωμα που Λύνεται Χωρίς Υπολογισμούς', 14: '📐 Η Παράξενη «Επανανακάλυψη» του Κανόνα των Τραπεζίων', 15: '🧮 Πρόβλημα με άπειρη σειρά και ολοκλήρωμα: Βρείτε την τιμή της παράστασης', 16: '🍊 Αλλαγή μεταβλητής με... μανταρίνια: Γιατί το όνομα της μεταβλητής δεν έχει σημασία', 17: '📯 Το Κέρας του Γαβριήλ: Γεμίζει με Χρώμα, αλλά Δεν... Βάφεται!', 18: '🎭 Δύο απολαύσεις του Ramanujan – Μια σειρά για το 2/π και ένα συνεχές κλάσμα', 20: '📊 Απόδειξη ανισότητας για ολοκλήρωμα εκθετικής συνάρτησης με πολυωνυμικό παράγοντα', 21: '📊 Η κατανομή Cauchy — Το παράδειγμα που «σπάει» τον κανόνα', 22: '📊 Τρεις Καμπύλες, Τρεις Εντελώς Διαφορετικές «Ουρές»', 23: '🌊 Το Ολοκλήρωμα Dirichlet: Ταλάντωση με Πεπερασμένο Αποτέλεσμα', 24: '📜 Ένα μαθηματικό limerick: Όταν τα Μαθηματικά γίνονται ποίηση!', 25: '📉 Πώς ένα Άπειρο Ολοκλήρωμα «Μαζεύεται» σε έναν Λογάριθμο', 26: '✨ Ένα «Όμορφο» Ολοκλήρωμα: Όταν το π Συναντά το e', 27: '🎭 Τα Ολοκληρώματα Borwein: Ένα Μοτίβο που "Σπάει" Ξαφνικά!', 28: '🔄 Γιατί ο Κύκλος πάνω στο Ολοκλήρωμα Αλλάζει τα Πάντα;', 29: '∫ Δύσκολο πρόβλημα από το Βιετνάμ – Βρείτε το f(6)', 30: '🔵 Το Εμβαδόν μιας Περιοχής με Κύκλο και Δύο Εκθετικές Καμπύλες!', 31: '♾️ Πώς ο αριθμός π Συναντά τον Χρυσό Λόγο φ σε Ένα Ολοκλήρωμα!', 32: '🔔 Γιατί η Γκαουσιανή Καμπύλη Κρύβει το √π!', 33: '🌌 Στο Παράλληλο Σύμπαν των Μαθηματικών, Αυτός ο Τύπος Είναι Σωστός!', 34: '∫ Απόδειξε την ανισότητα – Ένα ολοκλήρωμα με συνάρτηση συμμετρίας', 35: '∫ Τρία ολοκληρώματα, τρεις κομψές απαντήσεις με το π', 36: '🌙 Το «Όνειρο του Δευτεροετούς» – Το διάσημο ολοκλήρωμα ∫₀¹ xˣ dx', 37: '📐 Το εμβαδόν ανάμεσα σε δύο καμπύλες – Από τον Λογισμό στην Οικονομία', 38: '∭ Ένα τριπλό ολοκλήρωμα – Υπολόγισέ το με αλλαγή μεταβλητής', 39: '∫ Ελάχιστο ολοκληρώματος με παράμετρο – Προχωρημένο πρόβλημα Ανάλυσης', 40: '∫ Η παγίδα της διαφορικής μορφής d(cosθ) σε ένα ολοκλήρωμα και πώς λύνεται', 41: '🗼 Μπορείτε να λύσετε αυτό το «τρομακτικό» ολοκλήρωμα με τον πύργο εκθετικών;', 42: '∫ Ανισότητα ολοκληρωμάτων με μονοτονία – Ωραίο πρόβλημα Ανάλυσης', 43: '∫ Ανισότητα ολοκληρώματος με κοίλη συνάρτηση – Ένα δυνατό πρόβλημα Ανάλυσης', 44: '∫ Απόδειξη ότι ένα γενικευμένο ολοκλήρωμα απειρίζεται – Πρόβλημα Ανάλυσης', 45: '∫ Η Ταυτότητα του Euler – Από Ολοκληρώματα στο e^(iπ) = −1', 47: '📈 Γιατί η παράγωγος του sin είναι cos; Η εξήγηση μέσω του μοναδιαίου κύκλου', 48: '🔢 Διπλό παραγοντικό (n!!) – Ορισμός, τύποι και σχέση με ολοκληρώματα', 49: '∫ Ένα κομψό ολοκλήρωμα στο ℝ με συνημίτονο: ∫cos x/(x²+1)² dx'}
D={0: 'Η τομή δύο κάθετων κυλίνδρων ακτίνας r έχει όγκο 16r³/3 και επιφάνεια 16r², χωρίς π. Υπολογισμός με ολοκλήρωμα, απόδειξη με Cavalieri και το tricylinder.', 1: 'Το Θεώρημα του Mamikon δείχνει πώς υπολογίζουμε εμβαδά μεταφέροντας εφαπτόμενα τμήματα. Δύο γεωμετρικές εικόνες εξηγούν τον Οπτικό Λογισμό.', 3: 'Πώς προκύπτει ο τύπος V=4πr³/3 από ένα τριπλό ολοκλήρωμα; Από τις καρτεσιανές στις σφαιρικές συντεταγμένες, βήμα προς βήμα.', 4: 'Τα Borwein integrals δίνουν επανειλημμένα π/2 και μετά ξαφνικά όχι. Ένα εντυπωσιακό μάθημα για το γιατί δεν πρέπει να εμπιστευόμαστε ένα μοτίβο χωρίς απόδειξη.', 5: 'Στο HMMT 2002 δόθηκε η σχέση f(2x)=3f(x) και ∫₀¹f(x)dx=1. Μπορείτε να βρείτε το ∫₁²f(x)dx χωρίς να προσδιορίσετε τη f;', 6: 'Οι συντελεστές των άρτιων όρων ενός πολυωνύμου έχουν άθροισμα 12 και δίνεται ένα ολοκλήρωμα με P′. Μπορείτε να βρείτε το ζητούμενο υπόλοιπο;', 7: 'Η καμπύλη 4x²=y(1−y)(2−y)² περιστρέφεται γύρω από τον άξονα y και σχηματίζει ένα αυγό. Ποιος είναι ο όγκος του;', 8: 'Οι καμπύλες y=sin x και y=-sin x περικλείουν δύο ίσες περιοχές από 0 έως 2π. Μπορείς να υπολογίσεις το συνολικό κίτρινο εμβαδόν;', 9: 'Μια εκπληκτική ταυτότητα συνδέει το ολοκλήρωμα της x^(-x) στο [0,1] με την άπειρη σειρά Σ 1/n^n. Μια κομψή εφαρμογή ανάλυσης και δυναμοσειρών.', 10: 'Ένα ενδιαφέρον πρόβλημα ολοκληρωτικού λογισμού από το Romanian Mathematical Magazine με τη συνάρτηση digamma. Μπορείτε να υπολογίσετε το ολοκλήρωμα;', 11: 'Ένα ολοκλήρωμα με μιγαδικούς αριθμούς και τον τύπο του Euler φαίνεται δύσκολο, αλλά η ολοκληρωτέα συνάρτηση απλοποιείται εντυπωσιακά.', 12: 'Η διατύπωση του Feynman για τα ολοκληρώματα διαδρομής: στην κβαντική μηχανική κάθε δυνατή τροχιά συνεισφέρει στο πλάτος πιθανότητας.', 13: 'Υπολογίστε ένα ορισμένο ολοκλήρωμα με συμμετρικά όρια. Η συμμετρία της συνάρτησης κάνει τη λύση πολύ απλούστερη απ’ όσο φαίνεται.', 14: 'Το 1994 μια ερευνήτρια δημοσίευσε ως μαθηματικό μοντέλο μια μέθοδο που ήταν ήδη γνωστή επί αιώνες: τον κανόνα των τραπεζίων.', 15: 'Δίνεται συνάρτηση μέσω άπειρης σειράς στο διάστημα −1≤x≤1. Να υπολογιστεί μια παράσταση που περιλαμβάνει ολοκλήρωμα και εκθετική συνάρτηση.', 16: 'Μπορούμε να κάνουμε αλλαγή μεταβλητής σε ένα ολοκλήρωμα χρησιμοποιώντας αντί για t ακόμη και... ένα μανταρίνι; Ένα χιουμοριστικό μάθημα συμβολισμού.', 17: 'Το Κέρας του Γαβριήλ έχει όγκο ακριβώς π αλλά άπειρη επιφάνεια. Ένα εντυπωσιακό μαθηματικό παράδοξο που γεννιέται από το άπειρο.', 18: 'Μια παράξενη σειρά ισούται με 2/π και ένα συνεχές κλάσμα υπολογίζει το ολοκλήρωμα του Gauss. Δύο εντυπωσιακές ταυτότητες του Ramanujan.', 20: 'Να αποδειχθεί ότι το ολοκλήρωμα της (x³+x)e^(−x²) από 0 έως √(√7−1) δεν ξεπερνά το ln 2. Πρόβλημα του Adrian Andreescu με αντικατάσταση t = x².', 21: 'Η κατανομή Cauchy με πυκνότητα 1/[π(1+x²)] είναι γνήσια κατανομή πιθανότητας, όμως η μέση τιμή και η διακύμανσή της δεν ορίζονται. Γιατί συμβαίνει αυτό;', 22: 'Οι κατανομές Gauss, Laplace και Cauchy μοιάζουν κοντά στο κέντρο, αλλά συμπεριφέρονται εντελώς διαφορετικά στις ουρές τους — με βαθιές συνέπειες.', 23: 'Το ολοκλήρωμα του sin(x)/x από το -∞ έως το +∞ ισούται ακριβώς με π, παρόλο που η καμπύλη ταλαντώνεται άπειρες φορές γύρω από τον άξονα.', 24: 'Το πιο διάσημο μαθηματικό limerick: ∫₁^∛3 z² dz × cos(3π/9) = ln(∛e). Μια εξίσωση που διαβάζεται σαν ποίημα 5 στίχων και αποδεικνύεται σε 2 γραμμές!', 25: 'Το ολοκλήρωμα του Frullani μετατρέπει μια άπειρη διαφορά συναρτήσεων σε έναν απλό λογάριθμο. Ιστορία, απόδειξη-ιδέα και εφαρμογές σε Fourier/Laplace.', 26: 'Το ολοκλήρωμα του cos(x)/(1+x²) από -∞ έως +∞ ισούται ακριβώς με π/e. Δείτε πώς αποδεικνύεται με μιγαδική ανάλυση και πού εμφανίζεται στη φύση.', 27: 'Μια σειρά ολοκληρωμάτων παραμένει ακριβώς ίση με π/2 για πολλούς όρους — μέχρι που ξαφνικά, απροειδοποίητα, σταματά.', 28: 'Ένα, δύο, τρία σύμβολα ολοκλήρωσης, με ή χωρίς κύκλο, κωδικοποιούν τη γεωμετρία καμπυλών, επιφανειών και όγκων.', 29: 'Δίνονται f(4)=1/4, f(8)=1/2 και ∫₄⁸ [f′(x)]²/[f(x)]⁴ dx = 1. Να βρεθεί το f(6). Πρόβλημα πολλαπλής επιλογής από το Βιετνάμ με ολοκληρώματα.', 30: 'Βρείτε το εμβαδόν μιας περιοχής στο πρώτο τεταρτημόριο, φραγμένης από κύκλο και δύο εκθετικές καμπύλες.', 31: 'Δύο ολοκληρώματα συνδέουν το π με τον χρυσό λόγο φ μέσα από μια κομψή μαθηματική ταυτότητα.', 32: 'Πώς το ολοκλήρωμα της συνάρτησης e^(-x²) καταλήγει ακριβώς στο √π, χάρη σε ένα κόλπο του Poisson με πολικές συντεταγμένες.', 33: 'Τι θα συνέβαινε αν το ολοκλήρωμα του γινομένου ήταν ίσο με το γινόμενο των ολοκληρωμάτων; Ένα χιουμοριστικό αλλά διδακτικό ταξίδι σε ένα παράλληλο μαθηματικό σύμπαν.', 34: 'Αν f(x)+f(-x)=1/a, απόδειξε ότι το ολοκλήρωμα της (x⁴+1)f(x)/(x⁶+1) στο [-a,a] είναι μικρότερο από 1+a²/3.', 35: 'Το ολοκλήρωμα Gauss, το Lorentzian και το sinc: τρία γενικευμένα ολοκληρώματα σε όλη την ευθεία που καταλήγουν σε κομψές μορφές με το π.', 36: 'Το ολοκλήρωμα της x^x από 0 έως 1 υπολογίζεται με σειρά Maclaurin και ισούται με 1 − 1/2² + 1/3³ − …: το «Sophomore’s Dream» του Johann Bernoulli.', 37: 'Πώς υπολογίζεις το εμβαδόν ανάμεσα σε δύο καμπύλες με ορισμένο ολοκλήρωμα, ως προς x ή ως προς y, και πώς χρησιμοποιείται στην Οικονομία για το πλεόνασμα.', 38: 'Ένα κομψό τριπλό ολοκλήρωμα πάνω στο χωρίο x+y+z≥1, x,y,z≥0. Λύσε το με αλλαγή μεταβλητής u=x+y+z.', 39: 'Για ποιες τιμές του a > 1 το ολοκλήρωμα της (1/x)·ln((x−1)/32) από a έως a² γίνεται ελάχιστο; Παραγώγιση ολοκληρώματος με μεταβλητά άκρα.', 40: 'Πώς υπολογίζεται το ∫ sinθ d(cosθ); Ένα φαινομενικά απλό ολοκλήρωμα όπου η διαφορική μορφή d(cosθ) κρύβει μια παγίδα για τον λύτη.', 41: 'Ένα ορισμένο ολοκλήρωμα από 0 έως 1 με γινόμενο πύργων εκθετικών του e. Μπορείτε να βρείτε την κομψή αντικατάσταση που το λύνει σε λίγες γραμμές;', 42: 'Για συνεχή, θετική και γνησίως φθίνουσα f στο [0,1], απόδειξη ανισότητας μεταξύ λόγων ολοκληρωμάτων με χρήση της ανισότητας Chebyshev.', 43: 'Αν η f έχει f″(x) ≤ 0 για κάθε x, να αποδειχθεί ότι ∫₀¹ f(t²) dt ≤ f(1/3). Πρόβλημα Ανάλυσης με κοίλες συναρτήσεις και την ανισότητα Jensen.', 44: 'Αν f(x) ≤ x² log x και f′(x) > 0 στο (1,+∞), να αποδειχθεί ότι το ολοκλήρωμα της 1/f′(x) από 1 έως +∞ απειρίζεται. Πρόβλημα διαγωνιστικού επιπέδου.', 45: 'Αναλυτική απόδειξη της ταυτότητας του Euler με ολοκληρώματα και μιγαδικούς λογαρίθμους.', 47: 'Γιατί (sinθ)′ = cosθ και (cosθ)′ = −sinθ; Γεωμετρική εξήγηση των παραγώγων και των ολοκληρωμάτων του ημιτόνου και του συνημιτόνου στον μοναδιαίο κύκλο.', 48: 'Το διπλό παραγοντικό n!!: ορισμός για άρτιους και περιττούς, παραδείγματα, σχέση με το n! και ο ρόλος του στο ολοκλήρωμα ∫₀^(π/2) sinⁿx dx και στη συνδυαστική.', 49: 'Υπολογισμός του ολοκληρώματος της cos x/(x²+1)² σε όλη την πραγματική ευθεία με μιγαδική ανάλυση. Το αποτέλεσμα είναι εκπληκτικά απλό: π/e.'}

BLK=re.compile(r'<div[^>]*>\s*(?:<a [^>]*>)?\s*<img[^>]*>\s*(?:</a>)?\s*</div>')
UMI={cp:chr(ord('a')+cp-0x1D44E) for cp in range(0x1D44E,0x1D468)}|{0x1D455:'h'}|{cp:chr(ord('A')+cp-0x1D434) for cp in range(0x1D434,0x1D44E)}|{0x1D6ED:'M',0x1D6E2:'A'}|{cp:chr(ord('0')+cp-0x1D7CE) for cp in range(0x1D7CE,0x1D7D8)}|{cp:chr(ord('a')+cp-0x1D482) for cp in range(0x1D482,0x1D49C)}|{cp:chr(ord('A')+cp-0x1D468) for cp in range(0x1D468,0x1D482)}|{cp:chr(ord('a')+cp-0x1D41A) for cp in range(0x1D41A,0x1D434)}
out={};SZ={}
for k,p in enumerate(ids):
    if k in SKIP: continue
    j=json.load(open(p+'.json'));c=j['content']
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
