"""an1: Μαθηματικά κατεύθυνσης Β Λυκείου 2018–4/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={}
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
_SOL41='''<p>Ένα κρεμασμένο καλώδιο σχηματίζει <strong>καμπύλη αλυσίδας</strong> (catenary). Παίρνουμε το χαμηλότερο σημείο στο \\(x=0\\) και τους στύλους στα \\(x=\\pm b\\), οπότε η καμπύλη έχει τη μορφή</p>
<p>\\[y=a\\cosh\\left(\\frac{x}{a}\\right)+c.\\]</p>
<p>Οι κορυφές των στύλων βρίσκονται \\(50-10=40\\) m πάνω από το χαμηλότερο σημείο, και κάθε μισό του καλωδίου έχει μήκος \\(40\\) m:</p>
<p>\\[a\\cosh\\left(\\frac{b}{a}\\right)-a=40,\\qquad \\int_0^b\\cosh\\left(\\frac{x}{a}\\right)dx=a\\sinh\\left(\\frac{b}{a}\\right)=40.\\]</p>
<p>Από την ταυτότητα \\(\\cosh^2u-\\sinh^2u=1\\) προκύπτει</p>
<p>\\[(40+a)^2-40^2=a^2\;\\Longrightarrow\;80a=0\;\\Longrightarrow\;a=0.\\]</p>
<p>Δεν υπάρχει λοιπόν γνήσια καμπύλη αλυσίδας με αυτά τα δεδομένα. Πράγματι, για κάθε άνοιγμα \\(b>0\\) ισχύει \\(\\cosh u-1\\lt\\sinh u\\) (αφού \\(\\cosh u-\\sinh u=e^{-u}\\lt 1\\)), δηλαδή το βέλος του καλωδίου είναι πάντα <em>μικρότερο</em> από το μισό του μήκος. Εδώ το βέλος (40 m) είναι ίσο με το μισό μήκος (40 m), άρα κάθε μισό του καλωδίου κρέμεται κατακόρυφα.</p>
<p>Επομένως <strong>η απόσταση των δύο στύλων είναι 0 m</strong>: οι στύλοι βρίσκονται ο ένας δίπλα στον άλλο και το καλώδιο κατεβαίνει 40 m και ξανανεβαίνει, φτάνοντας στα 10 m από το έδαφος.</p>
<p>Μια συνηθισμένη λανθασμένη λύση θέτει \\(a=10\\), επειδή το χαμηλότερο σημείο απέχει 10 m από το έδαφος, και βρίσκει περίπου 41,9 m. Τότε όμως οι κορυφές των στύλων θα ήταν μόνο \\(10\\sqrt{17}-10\\approx31{,}2\\) m πάνω από το χαμηλότερο σημείο και όχι 40 m, οπότε τα δεδομένα δεν ικανοποιούνται.</p>
<p>Το πρόβλημα είναι ενδιαφέρον ακριβώς γι' αυτό: δείχνει ότι πριν από τους υπολογισμούς πρέπει να ελέγχουμε αν τα δεδομένα είναι συμβατά με το μοντέλο.</p>
</article>'''
TY={27:[(re.compile(r'\Z'),'\n</div>\n')],
 17:[(re.compile(r'\Z'),'\n</div>\n'),('2,61239','2,61243'),('2,54868','2,54870'),('2,52763','2,52760')],
 43:[('<strong>Υπολογίστε</strong> ∮_C \\frac{dz}{z(z-2)(z+1)i} όπου C είναι ο κύκλος |z| = 3','<strong>Υπολογίστε</strong> \\(\\displaystyle\\oint_C \\frac{dz}{z(z-2)(z+1)i}\\), όπου \\(C\\) είναι ο κύκλος \\(|z|=3\\)'),('Άρα ∮ = 2πi × 0 = <strong>0</strong>','Άρα \\(\\displaystyle\\oint_C \\frac{dz}{z(z-2)(z+1)i}=2\\pi i\\cdot 0=0\\)')],
 20:[('📚 Ένα δικηγόρος που προτίμησε τα μαθηματικά','📚 Ένας νομικός που προτίμησε τα μαθηματικά')],
 26:[('η «επιτάχυνση» του πληθωρισμού είχε αρχίσει να μειώνεται.','η «επιτάχυνση» του πληθωρισμού ήταν αρνητική.')],
 41:[(re.compile(r'<p data-end="472" data-start="360">.*</article>',re.S),_SOL41)],
 42:[('Όταν μια συνάρτηση πλησιάζει μια τιμή από δύο διαφορετικές πλευρές, τα αποτελέσματα μπορεί να είναι διαφορετικά:','Στην εικόνα και οι δύο «πλησιάζουν» την ίδια τιμή \\(\\tfrac12\\), ο ένας από κάτω και ο άλλος από πάνω:'),
     ('lim<sub>x→1/2<sup>-</sup></sub> x  &nbsp;&nbsp; και &nbsp;&nbsp;  lim<sub>x→1/2<sup>+</sup></sub> x\n</p>','\\(\\displaystyle\\lim_{x\\to 1/2^-}x=\\lim_{x\\to 1/2^+}x=\\frac12\\)\n</p>\n\n<p>\nΣε άλλες συναρτήσεις όμως, όταν πλησιάζουμε μια τιμή από τις δύο πλευρές, τα πλευρικά όρια μπορεί να είναι διαφορετικά.\n</p>')],
 47:[('Και τότε το άπειρο αυτό κλάσμα καταλήγει στην εξής κλειστή μορφή:','Τότε \\(R(e^{-2\\pi})=\\sqrt{\\frac{5+\\sqrt{5}}{2}}-\\frac{\\sqrt{5}+1}{2}\\). Ισοδύναμα, χωρίς τον παράγοντα \\(q^{1/5}=e^{-2\\pi/5}\\), το ίδιο το συνεχές κλάσμα δίνει την κλειστή μορφή:'),
     ('\\[\n\\left[\n\\sqrt{\\frac{5+\\sqrt{5}}{2}}','\\[\n\\cfrac{1}{1+\\cfrac{e^{-2\\pi}}{1+\\cfrac{e^{-4\\pi}}{1+\\dots}}}=\\left[\n\\sqrt{\\frac{5+\\sqrt{5}}{2}}')],
 49:[('\\approx 3\\,000 \\cdot 2{,}079 \\\\\n&\\approx 6\\,237','\\approx 3\\,000 \\cdot 2{,}0794 \\\\\n&\\approx 6\\,238')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    f=(lambda c,f=f:re.sub(r'(\\mathrm\{(?:ημ|συν|εφ|σφ)\})\\,(\^)',r'\1\2',f(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={}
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
TITLE={0: '📐 Οι αριθμοί eⁱ και πⁱ: δύο διάσημες σταθερές συναντώνται στον μοναδιαίο κύκλο', 1: '📜 Η ιστορία του Απειροστικού Λογισμού: Από την αρχαιότητα στη σύγχρονη Μαθηματική Ανάλυση', 2: '📐 Ο τύπος του Viète: Ο αριθμός π μέσα από ένα άπειρο γινόμενο ριζών', 3: '🔢 Συμβολικός Λογισμός: Όταν οι εκθέτες και οι δείκτες ακολουθούν τους ίδιους κανόνες', 4: '📜 17ος Αιώνας: Η Μεγάλη Επανάσταση στα Μαθηματικά – Από τους Λογαρίθμους στον Απειροστικό Λογισμό', 5: '📐 Η Επανάσταση του Διαφορικού Λογισμού στο Cambridge: Νεύτων εναντίον Leibniz', 6: '📐 Θεώρημα Schwarz: Γιατί η Σειρά Παραγώγισης Δεν Αλλάζει τις Μικτές Μερικές Παραγώγους;', 7: 'Κανόνας του Τριπλού Γινομένου: Γιατί το Γινόμενο Τριών Μερικών Παραγώγων Ισούται με −1;', 8: '📈 Ακολουθίες και όρια: Τι σημαίνει πραγματικά ότι ένας αριθμός «πλησιάζει» έναν άλλο;', 9: '📈 Η n-οστή παράγωγος — Από το 1/x στο sin x', 10: '🔢 Με πόσους τρόπους γράφεται το 100 ως άθροισμα θετικών ακεραίων;', 11: '🔢 Ο Τελεστής Πεπερασμένων Διαφορών — Το διακριτό ανάλογο της παραγώγου', 12: '🎂 Bernard Bolzano — Γεννήθηκε σαν σήμερα ένας πρωτοπόρος της αυστηρής Μαθηματικής Ανάλυσης', 13: '📐 Δύο Κώνοι και μία Σφαίρα: Πρόβλημα Μεγιστοποίησης και Ελαχιστοποίησης με Παραγώγους', 14: '✍️ Τέσσερις Τρόποι να Γράψουμε μια Παράγωγο – Και η Ιστορία τους', 15: '🧮 Μια Άπειρη Ένθετη Ρίζα και η Παράγωγός της', 16: 'Γιατί δεν «Απλοποιούμε» τα d στη Παράγωγο; Ένα Κλασικό Μαθηματικό Λάθος', 17: '✨ Ένα Πανέμορφο Όριο που Ενώνει τα e, π και n!', 18: '🔄 Ο Jacobian - Πώς Μετράμε την «Παραμόρφωση» του Χώρου', 19: '🧦 Το Τρίγωνο του Leibniz: Γιατί η «Γάμπα» Αθροίζει στο 1/2', 20: '🎂 Brook Taylor: Ο Άνθρωπος Πίσω από τη Σειρά Taylor', 21: '🧮 Ο Τανυστικός Λογισμός: Νόμοι που Δεν Εξαρτώνται από τις Ετικέτες μας', 22: '🚗 Γιατί ένα Αυτοκίνητο Μπορεί να Παρκάρει Πλάγια, Χωρίς να Κινείται Ποτέ Πλάγια', 23: '🔭 Παράγωγος κατά Κατεύθυνση: Άπειρες Κλίσεις σε Ένα Σημείο!', 24: '🌪️ Θεώρημα του Green: Από το Εμβαδόν στο Περίγραμμα', 25: '🌊 Στα 17 Της Διέψευσε μια 40χρονη Εικασία: Hannah Cairo', 26: '📉 Όταν ο Nixon Χρησιμοποίησε τον Απειροστικό Λογισμό στην Πολιτική', 27: '🪨 Όταν ένα χαλίκι έγινε ο Λογισμός: Η ιστορία της λέξης Calculus', 28: '♾️Ο Λογισμός σε Μία Ιδέα: Το Μάθημα του David Jerison στο MIT', 29: '📐 Από τον Αρχιμήδη στον Newton -- Η Μακρά Πορεία προς τον Λογισμό', 30: '🌀Οι Επιφάνειες Στρίβουν, Άρα και τα Πλαίσιά τους Πρέπει να Στρίβουν', 31: '📈 Πώς «Καρφώνεται» η Κλίση μιας Καμπύλης σε Ένα Σημείο', 32: 'Ορισμός Παραγώγου vs Κανόνας Δύναμης: Το πιο αληθινό Meme', 33: '📘 ΔΩΡΕΑΝ Μαθηματικό Βιβλίο από το MIT OpenCourseWare – 705 σελίδες Calculus του Gilbert Strang', 34: '🎋 Το Ραβδί που Δεν Τελειώνει Ποτέ - Η έννοια του ορίου, 2.300 χρόνια πριν τον απειροστικό λογισμό', 35: 'Ο Μετασχηματισμός Laplace — Πώς ο Πολλαπλασιασμός Αντικαθιστά την Παραγώγιση', 36: '📘 Calculus for the Practical Man - Πώς μάθαιναν ανώτερα μαθηματικά μόνοι τους, πριν από έναν αιώνα', 37: 'Ο Richard Feynman Έμαθε Μόνος του Απειροστικό Λογισμό στην ηλικία των 15 ετών !', 38: 'Πολυώνυμα Chebyshev – Αναδρομές, ρίζες και εφαρμογές', 39: 'Απόδειξη ότι lim(sin x / x) = 1 – Η Κλασική Γεωμετρική Προσέγγιση', 40: 'Παράγωγος και Ολοκλήρωμα με Χιούμορ: Από το Γάλα στο Τυρί και στην Αγελάδα', 41: 'Πόσο απέχουν οι δύο στύλοι; Μια ενδιαφέρουσα άσκηση με καμπύλη αλυσίδας', 42: 'Αισιόδοξος vs Απαισιόδοξος: Ένα Ποτήρι που Εξηγεί τα Πλευρικά Όρια', 43: 'Το Θεώρημα Υπολοίπων του Cauchy: Πώς Λειτουργεί & Γιατί Είναι Τόσο Ισχυρό', 44: 'Η ε–δ Διατύπωση του Ορίου: Γιατί Κλαίμε Όλοι;', 45: 'Ποιο Είναι Μεγαλύτερο: pi στην e ή e στην pi; Μια Όμορφη Μαθηματική Σύγκριση', 46: 'Στοιχείο Όγκου σε Σφαιρικές Συντεταγμένες – Τι είναι το dV = r² sin(θ) dr dθ dφ', 47: 'Ramanujan και το συνεχές κλάσμα Rogers–Ramanujan: μια ταυτότητα με e, π και τη χρυσή τομή', 48: "📈 Άσκηση Ανάλυσης με Άπειρο Συνεχές Κλάσμα | Υπολόγισε f(99)f'(99)", 49: '🚀 Από το dy/dx στη Σελήνη: Τι κάνει πραγματικά η παράγωγος σε έναν πύραυλο;'}
D={0: 'Οι αριθμοί e^i και π^i βρίσκονται πάνω στον μοναδιαίο κύκλο: ίδιο μέτρο 1, ορίσματα 1 rad και ln π rad. Υπολογισμοί και γεωμετρική σύγκριση.', 1: 'Χρονολόγιο του Απειροστικού Λογισμού από τον Δημόκριτο και τον Εύδοξο μέχρι τον Weierstrass, τον Robinson και την απόδειξη της εικασίας Bieberbach.', 2: 'Ο τύπος του Viète (1593) γράφει το 2/π ως άπειρο γινόμενο εμφωλευμένων ριζών. Αναδρομική μορφή, σύντομη απόδειξη και γεωμετρική προέλευση.', 3: 'Ο Συμβολικός Λογισμός (Umbral Calculus): τα κατιόντα παραγοντικά υπακούουν στον κανόνα Δ(x)ₙ = n(x)ₙ₋₁, όπως οι δυνάμεις στην παράγωγο.', 4: 'Ο 17ος αιώνας κατά τον Howard Eves: λογάριθμοι, αναλυτική γεωμετρία, προβολική γεωμετρία, πιθανότητες και ο Απειροστικός Λογισμός.', 5: 'Πώς η Analytical Society των Babbage, Herschel και Peacock (1812) έφερε τον συμβολισμό του Leibniz στο Cambridge, απέναντι στις τελείες του Νεύτωνα.', 6: 'Το θεώρημα Schwarz (Clairaut): αν οι μερικές παράγωγοι δεύτερης τάξης είναι συνεχείς, οι μικτές παράγωγοι είναι ίσες. Με παράδειγμα.', 7: 'Ο κανόνας του τριπλού γινομένου: για τρεις μεταβλητές που συνδέονται με ομαλή σχέση, το γινόμενο των τριών μερικών παραγώγων είναι −1.', 8: 'Τι σημαίνει ότι μια ακολουθία έχει όριο: η απόσταση από το L γίνεται όσο μικρή θέλουμε. Παραδείγματα 1/n, 1 − 1/n και μια ακολουθία χωρίς όριο.', 9: 'Η n-οστή παράγωγος της 1/x είναι (−1)ⁿ n!/xⁿ⁺¹ και της sin x είναι sin(x + nπ/2). Δύο προκλήσεις με υποδείξεις για επαγωγή.', 10: 'Με πόσους τρόπους γράφεται το 100 ως άθροισμα θετικών ακεραίων; p(100) = 190.569.292 και η ασυμπτωτική φόρμουλα Hardy–Ramanujan.', 11: 'Ο τελεστής πεπερασμένων διαφορών ως διακριτό ανάλογο της παραγώγου: διαφορές ανώτερης τάξης, πολυώνυμα, το παράδειγμα x⁴ και αθροίσματα δυνάμεων.', 12: 'Ο Bernard Bolzano (1781–1848), πρωτοπόρος της αυστηρής Μαθηματικής Ανάλυσης: το έργο του του 1817, το άπειρο και η αναγνώριση μετά τον θάνατό του.', 13: 'Πρόκληση βελτιστοποίησης με παραγώγους: ο κώνος μέγιστου όγκου εγγεγραμμένος σε σφαίρα ακτίνας 1 m και ο ελάχιστος περιγεγραμμένος.', 14: 'Τέσσερις συμβολισμοί της παραγώγου, dy/dx, f′(x), Df και ẋ, και η ιστορία τους από τον Leibniz, τον Lagrange, τον Arbogast και τον Newton.', 15: 'Η συνάρτηση f ορίζεται από μια άπειρη ένθετη ρίζα που εναλλάσσει x και 0. Αν f(a) = 4, να βρεθεί η τιμή της παραγώγου f′(a).', 16: 'Γιατί η «απλοποίηση» των d στο d/dx(1/x) είναι λάθος, παρότι το αποτέλεσμα −1/x² είναι σωστό, και ο σωστός υπολογισμός με τον κανόνα της δύναμης.', 17: 'Το όριο του eⁿ n!/(nⁿ√n) είναι √(2π). Απόδειξη από τον τύπο του Stirling, αριθμητικός πίνακας σύγκλισης και η ιστορία de Moivre – Stirling.', 18: 'Ο πίνακας Jacobian και η ορίζουσά του μετρούν πώς ένας μετασχηματισμός παραμορφώνει εμβαδά και όγκους. Από τον Cauchy και τον Jacobi στον Sylvester.', 19: 'Στο τρίγωνο του Leibniz η τρίτη διαγώνιος 1/3, 1/12, 1/30, … έχει άθροισμα 1/2. Απόδειξη με τηλεσκοπικό άθροισμα.', 20: 'Ο Brook Taylor (1685–1731): σπουδές, το Methodus Incrementorum του 1715, η σειρά Taylor, η προοπτική και η αναγνώριση από τον Lagrange το 1772.', 21: 'Ο τανυστικός λογισμός των Ricci-Curbastro και Levi-Civita, πώς έφτασε στον Einstein και στη Γενική Σχετικότητα, και οι σημερινές εφαρμογές του.', 22: 'Η αγκύλη Lie δύο διανυσματικών πεδίων και οι μη ολονομικοί περιορισμοί: γιατί ένα αυτοκίνητο παρκάρει πλάγια χωρίς να κινείται ποτέ πλάγια.', 23: 'Η παράγωγος κατά κατεύθυνση D_u f = ∇f · u. Άσκηση με την f(x, y) = x²y + 3xy² − 2x + y στο P(1, 2) και η πρόκληση της σέλας x² − y².', 24: 'Το θεώρημα του Green συνδέει το επικαμπύλιο ολοκλήρωμα πάνω στο σύνορο με το διπλό ολοκλήρωμα στο εσωτερικό. Ασκήσεις με κύκλο, έλλειψη και δακτύλιο.', 25: 'Η Hannah Cairo, σε ηλικία 17 ετών, διέψευσε την εικασία Mizohata–Takeuchi της αρμονικής ανάλυσης με ένα fractal αντιπαράδειγμα.', 26: 'Ο Nixon είπε ότι ο ρυθμός αύξησης του πληθωρισμού μειωνόταν. Τι σημαίνει αυτό στη γλώσσα των παραγώγων: πρώτη και δεύτερη μεταβολή.', 27: 'Η λατινική λέξη calculus σήμαινε «χαλίκι»: από τις πέτρες του άβακα στο calculare και στον Απειροστικό Λογισμό και άλλους «λογισμούς».', 28: 'Ο Λογισμός δεν είναι 50 τύποι αλλά μία ιδέα: η κλίση της τέμνουσας καθώς το διάστημα συρρικνώνεται. Η πρώτη διάλεξη του David Jerison στο MIT.', 29: 'Από τη μέθοδο της εξάντλησης του Αρχιμήδη στην αναλυτική γεωμετρία του 1637 και στο θεμελιώδες θεώρημα του Λογισμού των Newton και Leibniz.', 30: 'Σε μια καμπυλωμένη επιφάνεια οι εφαπτόμενοι άξονες e₁, e₂ προκύπτουν από μερικές παραγώγους του διανύσματος θέσης και αλλάζουν από σημείο σε σημείο.', 31: 'Πώς ορίζεται η κλίση μιας καμπύλης σε ένα σημείο: η τέμνουσα από τα P και Q γίνεται εφαπτομένη όταν h → 0, και το όριο είναι η παράγωγος.', 32: 'Ένα χιουμοριστικό meme: ο δύσκολος ορισμός της παραγώγου με όριο απέναντι στον εύκολο κανόνα της δύναμης. Εσείς με ποιον είστε;', 33: 'Το δωρεάν βιβλίο Calculus του Gilbert Strang από το MIT OpenCourseWare, 705 σελίδες: περιεχόμενα και σύνδεσμος για κατέβασμα.', 34: 'Το ραβδί του Zhuangzi που κόβεται στο μισό κάθε μέρα και δεν τελειώνει ποτέ: η έννοια του ορίου (1/2)ⁿ → 0 και το παράδοξο της διχοτομίας του Ζήνωνα.', 35: 'Ο μετασχηματισμός Laplace μετατρέπει την παραγώγιση και την ολοκλήρωση σε πολλαπλασιασμό και διαίρεση. Ορισμός και εφαρμογές σε κυκλώματα και έλεγχο.', 36: 'Το βιβλίο Calculus for the Practical Man του J. E. Thompson: πώς μάθαιναν Απειροστικό Λογισμό μόνοι τους πριν από έναν αιώνα. Δωρεάν στο Internet Archive.', 37: 'Ο Richard Feynman έμαθε μόνος του Απειροστικό Λογισμό ως μαθητής λυκείου, από το βιβλίο Calculus for the Practical Man, κρατώντας προσεκτικές σημειώσεις.', 38: 'Τα πολυώνυμα Chebyshev: αναδρομή Tₙ₊₁ = 2xTₙ − Tₙ₋₁, ταυτότητα Tₙ(cos θ) = cos nθ, ρίζες, γεννήτρια συνάρτηση και η ιδιότητα ελάχιστου μεγίστου.', 39: 'Η κλασική γεωμετρική απόδειξη του ορίου sin x / x → 1 όταν x → 0, με σύγκριση εμβαδών δύο τριγώνων και ενός κυκλικού τομέα.', 40: 'Παράγωγος και ολοκλήρωμα με χιούμορ: η παράγωγος του γάλακτος είναι τυρί, το ολοκλήρωμά του αγελάδα. Δύο αντίστροφες διαδικασίες.', 41: 'Καλώδιο 80 m κρέμεται ανάμεσα σε στύλους 50 m και το χαμηλότερο σημείο του απέχει 10 m από το έδαφος. Η καμπύλη αλυσίδας δίνει απόσταση στύλων 0.', 42: 'Ο απαισιόδοξος και ο αισιόδοξος ως πλευρικά όρια στο 1/2: αριστερό και δεξί όριο, και πότε υπάρχει το όριο μιας συνάρτησης.', 43: 'Το θεώρημα υπολοίπων του Cauchy: ολοκλήρωμα σε κλειστή καμπύλη ίσο με 2πi επί το άθροισμα των υπολοίπων. Τύποι υπολογισμού και παράδειγμα.', 44: 'Η ε–δ διατύπωση του ορίου εξηγημένη απλά, ως παιχνίδι πρόκλησης ανάμεσα στο ε και το δ, με το παράδειγμα του ορίου του 3x στο 2.', 45: 'Ποιο είναι μεγαλύτερο, το π^e ή το e^π; Σύγκριση με λογαρίθμους και η εξήγηση μέσω του μεγίστου της ln x / x στο x = e.', 46: 'Γιατί το στοιχείο όγκου σε σφαιρικές συντεταγμένες είναι dV = r² sin θ dr dθ dφ, και πώς δίνει τον όγκο της σφαίρας 4πR³/3.', 47: 'Το συνεχές κλάσμα Rogers–Ramanujan στο q = e^(−2π) δίνει μια κλειστή μορφή με √5, τη χρυσή τομή και το e^(2π/5).', 48: 'Δίνεται f(x) = x + 1/(2x + 1/(2x + …)), ένα άπειρο συνεχές κλάσμα. Να υπολογιστεί το γινόμενο f(99) f′(99).', 49: 'Η παράγωγος στον πύραυλο: η εξίσωση του Tsiolkovsky Δv = vₑ ln(m₀/m_f), η ταχύτητα διαφυγής και ένα αριθμητικό παράδειγμα.'}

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
