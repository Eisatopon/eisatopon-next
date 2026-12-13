"""f5: Συναρτήσεις 5–9/2024. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={9:'DUP νεότερο (2024-08-10) του #15 (2024-08-05): το ερώτημα 1 του #15 αυτούσιο (f=x²−4, g=x²+4, h=x+5)',
 20:'DUP νεότερο (2024-07-22) του #45 (2024-05-28): ίδια άσκηση [f(x+2)]^x = f(x)·x, f(2)=2³⁵·3¹⁸⁴, f(10)=?',
 42:'DUP νεότερο (2024-06-13) του #45 (2024-05-28): ίδια άσκηση [f(x+2)]^x = f(x)·x, f(10)=?',
 31:'DUP νεότερο (2024-07-11) του #41 (2024-06-21): ίδια άσκηση f(x√2), g(x√3), f(1)+g(1)=?',
 21:'DUP νεότερο (2024-07-17) του #48 (2024-05-11): ίδια εικόνα South African NMO 2013 P4, x²g(x)=f(g(x))',
 26:'DUP νεότερο (2024-07-16) του #46 (2024-05-21): ίδια άσκηση JEE f(x)=4ˣ/(4ˣ+2), άθροισμα f(k/40)'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'138211430797039562':'f3#38 νεότερο διπλότυπο (2025-03-25) της f5#47 (2024-05-13): ίδια άσκηση Αυστρίας–Πολωνίας 1994 f(x+19)≤f(x)+19, f(x+94)≥f(x)+94'}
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
    return '\\('+s+'\\)'
DD2=lambda c:re.sub(r'\$([^$]*)\$',_g,re.sub(r'\$\$(.+?)\$\$',r'\\[\1\\]',c,flags=re.S))
def FIX(L):
    def f(c):
        for o,n in L:
            o=NSP(o);n=NSP(n);assert o in c,o[:70]; c=c.replace(o,n)
        return c
    return f
TD='<td style="border:1px solid #b0bec5;padding:6px 10px;">'
TH='<th style="border:1px solid #b0bec5;padding:6px 10px;background:#eceff1;">'
ROWS=[('\\(\\sin x\\)','\\(\\mathbb{R}\\)','\\([-1,\\,1]\\)'),('\\(\\cos x\\)','\\(\\mathbb{R}\\)','\\([-1,\\,1]\\)'),
 ('\\(\\tan x\\)','\\(\\mathbb{R}\\setminus\\{\\tfrac{(2n+1)\\pi}{2},\\ n\\in\\mathbb{Z}\\}\\)','\\(\\mathbb{R}\\)'),('\\(\\cot x\\)','\\(\\mathbb{R}\\setminus\\{n\\pi,\\ n\\in\\mathbb{Z}\\}\\)','\\(\\mathbb{R}\\)'),
 ('\\(\\sec x=\\dfrac{1}{\\cos x}\\)','\\(\\mathbb{R}\\setminus\\{\\tfrac{(2n+1)\\pi}{2},\\ n\\in\\mathbb{Z}\\}\\)','\\((-\\infty,-1]\\cup[1,+\\infty)\\)'),('\\(\\csc x=\\dfrac{1}{\\sin x}\\)','\\(\\mathbb{R}\\setminus\\{n\\pi,\\ n\\in\\mathbb{Z}\\}\\)','\\((-\\infty,-1]\\cup[1,+\\infty)\\)')]
T11=('<p style="text-align: justify;">Πεδίο ορισμού και σύνολο τιμών των έξι τριγωνομετρικών συναρτήσεων:</p>\n<div style="overflow-x:auto;"><table style="border-collapse:collapse;margin:0 auto;">'
 +'<tr>'+TH+'Συνάρτηση</th>'+TH+'Πεδίο ορισμού</th>'+TH+'Σύνολο τιμών</th></tr>'
 +''.join('<tr>'+TD+a+'</td>'+TD+b+'</td>'+TD+c+'</td></tr>' for a,b,c in ROWS)+'</table></div>\n'
 +'<p style="text-align: justify;">Προσοχή: τα σύνολα τιμών του ημιτόνου και του συνημιτόνου είναι κλειστά διαστήματα, αφού οι τιμές \\(\\pm 1\\) λαμβάνονται (π.χ. \\(\\sin\\tfrac{\\pi}{2}=1\\)). Η συνεφαπτομένη, όπως και η εφαπτομένη, παίρνει κάθε πραγματική τιμή.</p>')
def F11(c):
    m=re.match(r'\s*<article[^>]*>\n?',c);assert m
    return m.group(0)+T11+'\n</article>\n'
P40='''<p style="text-align: justify;">Το «όνειρο του δευτεροετούς» (Sophomore's dream) είναι το ζεύγος των ταυτοτήτων</p>
<div style="text-align:center;overflow-x:auto;">\\[\\int_0^1 x^{-x}\\,dx=\\sum_{n=1}^{\\infty} n^{-n},\\qquad \\int_0^1 x^{x}\\,dx=\\sum_{n=1}^{\\infty}(-1)^{n+1}n^{-n},\\]</div>
<p style="text-align: justify;">που αποδίδονται στον <b><span style="color: #990000;">Johann Bernoulli</span></b> (1697). Οι αριθμητικές τιμές των δύο σταθερών είναι περίπου \\(1{,}291285997\\ldots\\) και \\(0{,}7834305107\\ldots\\) αντίστοιχα. Το όνομα οφείλεται στο ότι μοιάζουν με το λάθος «ο εκθέτης βγαίνει έξω από το άθροισμα» — κι όμως ισχύουν!</p>
\\1
<p style="text-align: justify;"><a href="https://en.wikipedia.org/wiki/Sophomore%27s_dream">Διαβάστε περισσότερα (Wikipedia) »</a></p>'''
def F40(c):
    m=re.search(r'<div class="separator".*?</div>',c,re.S);assert m
    a=re.match(r'\s*<article[^>]*>\n?',c).group(0)
    return a+P40.replace('\\1',m.group(0))+'\n</article>\n'
def F7(c):
    m=re.search(r'<div style="text-align: center;"><a href="https://blogger[^"]*"[^>]*><img[^>]*/></a></div>|<div style="text-align: center;"><img[^>]*/></div>',c);assert m,'img7'
    a=re.match(r'\s*<article[^>]*>\n?',c).group(0)
    return a+m.group(0)+'''
<p style="text-align: justify;">Οι συναρτησιακές εξισώσεις είναι δημοφιλές θέμα στη Διεθνή Μαθηματική Ολυμπιάδα (IMO) και σε άλλους εθνικούς και διεθνείς διαγωνισμούς. Οι σημειώσεις «The Quest for Functions — Functional Equations for the Beginners» του Paul Vaderlind (Stockholm University, 2005) παρουσιάζουν βασικές τεχνικές επίλυσης για συναρτήσεις \\(f:\\mathbb{N}\\to\\mathbb{N}\\), \\(f:\\mathbb{Q}\\to\\mathbb{Q}\\) και \\(f:\\mathbb{R}\\to\\mathbb{R}\\), μια συλλογή προβλημάτων με λύσεις και τη λίστα των συναρτησιακών εξισώσεων που έχουν τεθεί στην IMO.</p>
<p style="text-align: justify;">📄 <a href="https://www.isinj.com/mt-usamo/The%20quest%20for%20functions.%20Functional%20equations%20for%20the%20beginners%20-%20Vaderlind%20P.%20(2005).pdf">Άνοιγμα των σημειώσεων (PDF, στα αγγλικά)</a></p>
</article>
'''

import urllib.parse as _up
def F17(c):
    def r(m):
        src=m.group(1);q=re.search(r'latex=([^&]+)',src)
        tex=_up.unquote_plus(q.group(1).replace('&amp;','&')).strip()
        return ('\\('+tex+'\\)') if '&amp;s=0' in src or '&s=0' in src else ('\\['+tex+'\\]')
    c,n=re.subn(r'<img[^>]*src="(https://s0\.wp\.com/latex\.php\?latex=[^"]+)"[^>]*/?>',r,c);assert n==3,n
    return c
PRE={17:F17,11:F11,40:F40,7:F7,
 13:FIX([('<a href="https://mathworld.wolfram.com/TauFunction.html">Ramanujan\'s tau function</a>','Η συνάρτηση \\(\\tau(n)\\) μετράει το πλήθος των θετικών διαιρετών του \\(n\\) (συμβολίζεται και \\(d(n)\\)· π.χ. \\(\\tau(12)=6\\)). Δείτε τη <a href="https://mathworld.wolfram.com/DivisorFunction.html">συνάρτηση διαιρετών</a> στο MathWorld. Δεν πρέπει να συγχέεται με τη συνάρτηση τ του Ramanujan.')]),
 16:FIX([('<a href="https://www.youtube.com/watch?v=XDnksOa3GMk">Euler’s Totient Function (Phi Function)</a>','<p style="text-align: justify;">Η συνάρτηση \\(\\varphi(n)\\) του Euler μετράει τους θετικούς ακεραίους που δεν ξεπερνούν το \\(n\\) και είναι πρώτοι προς αυτό (π.χ. \\(\\varphi(10)=4\\)). Βίντεο: <a href="https://www.youtube.com/watch?v=XDnksOa3GMk">Euler’s Totient Function (Phi Function)</a>.</p>')]),
 36:FIX([('<a href="https://t5k.org/glossary/page.php?sort=SigmaFunction">Sigma Function</a>','Η συνάρτηση \\(\\sigma(n)\\) είναι το άθροισμα των θετικών διαιρετών του \\(n\\) (π.χ. \\(\\sigma(12)=1+2+3+4+6+12=28\\)). Δείτε τη <a href="https://t5k.org/glossary/page.php?sort=SigmaFunction">συνάρτηση σ</a> στο λεξικό των Prime Pages.')]),
 25:FIX([('ικανοποιούν την ισότητα \\</div><div style="text-align: center;">$f(x^2+y^2+2f(xy))=f(x+y)^2.$</div>','ικανοποιούν την ισότητα</div><div style="text-align: center;">\\(f(x^2+y^2+2f(xy))=f(x+y)^2\\)</div>')]),
 37:FIX([('$D_f =&nbsp;\\big\\{-1,1\\big\\}&nbsp;$','$D_f = \\mathbb{R}\\setminus\\{-1,1\\}$'),('$D_f =&nbsp;\\big\\{-1\\big\\}&nbsp;$','$D_f = \\mathbb{R}\\setminus\\{-1\\}$, που είναι λάθος')]),
 39:FIX([('με $x∈[-1,1]$ είναι σταθερό.','με \\(x\\in[-1,1]\\), είναι ίσο με \\(\\displaystyle\\int_{-1}^{1}2\\sqrt{1-x^2}\\,dx=\\pi\\), όσο και το εμβαδόν του μοναδιαίου κύκλου.')])}
FIMG={}
TY={}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(DD2(DSTRIP(c)))) if f else (lambda c:DD2(DSTRIP(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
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
TITLE={0: 'Πώς ορίζεται η σύνθεση δύο συναρτήσεων;', 1: '📈 Ανάλυση: αν f(x)g(x) = 0 για κάθε x, είναι μία από τις δύο μηδενική;', 2: '📈 Ανάλυση: η μέγιστη τιμή του ab όταν |ax + b| ≤ 1 στο [0, 1]', 3: 'Οκτώ συναρτησιακές εξισώσεις για εξάσκηση', 4: 'Συνέχεια συνάρτησης σε σημείο', 5: '📈 Ανάλυση: το σύμβολο f(x) και ο Euler', 6: '📈 Ανάλυση: υπάρχει συνάρτηση f: ℝ → ℝ με f(f(x)) = −x;', 7: 'Σημειώσεις για συναρτησιακές εξισώσεις: «The Quest for Functions»', 8: '📈 Μαθηματικά κατεύθυνσης Γ΄ Λυκείου: συνεχής συνάρτηση με μόνο ρητές τιμές', 10: '📈 Ανάλυση: αν 2f(x) + 3f(−x) = 15 − 4x, βρείτε την f(x)', 11: 'Πεδίο ορισμού και σύνολο τιμών τριγωνομετρικών συναρτήσεων', 12: '📈 Ανάλυση: ποια συνάρτηση έχει πεδίο ορισμού (−∞, 0] και σύνολο τιμών [0, ∞);', 13: '📈 Ανάλυση: η συνάρτηση τ(n), το πλήθος των διαιρετών', 14: '📈 Ανάλυση: η μέγιστη τιμή του n με f(1) | f(2) | … | f(n) για κυβικό f', 15: 'Συνδυασμός συναρτήσεων: ρίζες και ασύμπτωτες', 16: '📈 Ανάλυση: η συνάρτηση φ του Euler', 17: 'Η συνάρτηση Lambert W και ένα θέμα Β των Πανελλαδικών', 18: '📈 Δεύτερη συνάρτηση: βρείτε τον τύπο από τη γραφική παράσταση', 19: '📈 Ανάλυση: βρείτε όλες τις f: ℝ → ℝ με f(f(x)) + x f(x) = 1', 22: '🌀 Συνάρτηση Lambert W: η αντίστροφη της w ↦ weʷ', 23: 'Ο ορισμός του Weierstrass για τη συνάρτηση Γάμμα (βίντεο)', 24: '25 προβλήματα συναρτησιακών εξισώσεων με λύσεις', 25: 'IMO 2004 Shortlist: f(x² + y² + 2f(xy)) = f(x + y)²', 27: 'Σύστημα συναρτησιακών εξισώσεων: f(x) + 2g(1 − x) = x², f(1 − x) − g(x) = x²', 28: 'Κορεατικές εισαγωγικές εξετάσεις CSAT 2020: συναρτήσεις με ένα κοινό σημείο', 29: 'Κορεατικές εισαγωγικές εξετάσεις CSAT 2022: συνάρτηση με ομαδοποίηση', 30: '📈 Τρίτη συνάρτηση: βρείτε τον τύπο από τη γραφική παράσταση', 32: 'Ο ορισμός της συνάρτησης Γάμμα ως γινόμενο του Euler (βίντεο)', 33: '📈 Ανάλυση: Malaysia APMO TST 2024, Πρόβλημα 3', 34: '📈 Ανάλυση: βρείτε την f αν f(x − f(y)) = 1 − x − y', 35: '📈 Ανάλυση: η συνάρτηση Γάμμα σε μια εικόνα', 36: '📈 Ανάλυση: η συνάρτηση σ(n), το άθροισμα των διαιρετών', 37: 'Να απλοποιήσω πρώτα; Πεδίο ορισμού πριν από τον μετασχηματισμό του τύπου', 38: '📈 Ανάλυση: f(99)f′(99) για συνεχές κλάσμα (HMMT 1999)', 39: 'Τικ τακ η καρδιά χτυπά: ένα εμβαδόν ίσο με π', 40: "📈 Ανάλυση: το «όνειρο του δευτεροετούς» (Sophomore's dream)", 41: '📈 Ανάλυση: πόσο είναι το f(1) + g(1);', 43: 'Τέσσερα προβλήματα συναρτησιακών εξισώσεων', 44: 'Σύστημα ανισοτήτων από γραφικές παραστάσεις', 45: '📈 Ανάλυση: αν [f(x + 2)]ˣ = f(x)·x και f(2) = 2³⁵·3¹⁸⁴, πόσο είναι το f(10);', 46: '📈 Ανάλυση: άθροισμα τιμών της f(x) = 4ˣ/(4ˣ + 2) (JEE Advanced 2020)', 47: '📈 Ανάλυση: από τις ανισότητες με 19 και 94 στο f(x + 1) = f(x) + 1', 48: '📈 Ανάλυση: πολυώνυμα f, g με x²g(x) = f(g(x))', 49: '📈 Ανάλυση: πόσο είναι το g(f(5));'}
D={0: 'Ο ορισμός της σύνθεσης g∘f δύο συναρτήσεων f και g, το πεδίο ορισμού της και πότε ορίζεται, με σχήμα που δείχνει πώς η g∘f απεικονίζει ένα υποσύνολο του Α.', 1: 'Όχι αναγκαστικά: δύο κλαδικές συναρτήσεις, καθεμιά μηδενική σε άλλο διάστημα, έχουν γινόμενο μηδέν χωρίς να είναι καμία μηδενική.', 2: 'Για f(x) = ax + b με |f(x)| ≤ 1 για κάθε x ∈ [0, 1], να βρεθεί η μέγιστη τιμή του γινομένου ab.', 3: 'Οκτώ προβλήματα συναρτησιακών εξισώσεων διαφόρων τύπων, για συναρτήσεις στους θετικούς πραγματικούς, στους ακέραιους και στους πραγματικούς.', 4: 'Ο ορισμός της συνέχειας σε σημείο, lim f(x) = f(a) καθώς x → a, και τρία παραδείγματα ασυνέχειας: όριο που δεν υπάρχει, f(a) που δεν ορίζεται, όριο ≠ f(a).', 5: 'Ο Leonhard Euler καθιέρωσε τον συμβολισμό f(x) για τις συναρτήσεις και τον ενσωμάτωσε συστηματικά στον απειροστικό λογισμό.', 6: 'Υπάρχει συνάρτηση f: ℝ → ℝ τέτοια ώστε f(f(x)) = −x για κάθε πραγματικό x; Ένα κλασικό ερώτημα ύπαρξης.', 7: 'Σημειώσεις για αρχάριους στις συναρτησιακές εξισώσεις: τεχνικές για f: ℕ → ℕ, ℚ → ℚ, ℝ → ℝ, συλλογή προβλημάτων με λύσεις και οι εξισώσεις της IMO (PDF).', 8: 'Αν η f είναι συνεχής στο [a, b] και το f(x) είναι πάντα ρητός αριθμός, τι μπορούμε να πούμε για την f; Εφαρμογή του θεωρήματος ενδιάμεσων τιμών.', 10: 'Η f ικανοποιεί 2f(x) + 3f(−x) = 15 − 4x για κάθε πραγματικό x. Με την αντικατάσταση x → −x βρείτε τον τύπο της f.', 11: 'Πίνακας με το πεδίο ορισμού και το σύνολο τιμών των sin, cos, tan, cot, sec και csc: π.χ. το sin x παίρνει τιμές στο [−1, 1] και το cot x σε όλο το ℝ.', 12: 'Ποια από τις √x, −√x, √(−x), −√(−x) έχει πεδίο ορισμού το (−∞, 0] και σύνολο τιμών το [0, ∞); Ερώτηση πολλαπλής επιλογής.', 13: 'Η συνάρτηση τ(n) μετράει το πλήθος των θετικών διαιρετών του n, π.χ. τ(12) = 6. Δεν πρέπει να συγχέεται με τη συνάρτηση τ του Ramanujan.', 14: 'Για κυβικό πολυώνυμο f με ακέραιους συντελεστές, αν f(1) | f(2), f(2) | f(3), …, f(n − 1) | f(n), ποια είναι η μέγιστη τιμή του n;', 15: 'Με f(x) = x² − 4, g(x) = x² + 4 και h(x) = x + 5, ποιοι συνδυασμοί δίνουν συνάρτηση με δύο ρίζες και οριζόντια ασύμπτωτη y = 1 ή κατακόρυφη x = −5;', 16: 'Η φ(n) του Euler μετράει τους θετικούς ακεραίους μέχρι το n που είναι πρώτοι προς αυτό, π.χ. φ(10) = 4. Με βίντεο για την ιδέα της.', 17: 'Πώς η συνάρτηση Lambert W, η λύση της W(z)e^W(z) = z, εμφανίζεται πίσω από ένα θέμα Β των Πανελλαδικών εξετάσεων, με τη γραφική της παράσταση.', 18: 'Η μπλε γραφική παράσταση είναι της f(x) = (x + 1)(x − 1)(x − 2). Ποιος είναι ο τύπος της συνάρτησης με την κόκκινη διακεκομμένη γραφική παράσταση;', 19: 'Να βρεθούν όλες οι συναρτήσεις f: ℝ → ℝ που ικανοποιούν την f(f(x)) + x f(x) = 1 για κάθε πραγματικό x.', 22: 'Η Lambert W ορίζεται ως η αντίστροφη της w ↦ weʷ: η εξίσωση xeˣ = a λύνεται ως x = W(a). Οι κλάδοι Wₖ στο μιγαδικό επίπεδο και οι εφαρμογές της.', 23: 'Βίντεο για τον ορισμό της συνάρτησης Γάμμα ως άπειρου γινομένου κατά Weierstrass.', 24: 'Συλλογή 25 προβλημάτων συναρτησιακών εξισώσεων με λύσεις, για συναρτήσεις στους ρητούς, στους πραγματικούς και στους φυσικούς αριθμούς.', 25: 'Να βρεθούν όλες οι συναρτήσεις f: ℝ → ℝ που ικανοποιούν την ισότητα f(x² + y² + 2f(xy)) = f(x + y)². Πρόβλημα από τη βραχεία λίστα της IMO 2004.', 27: 'Οι f, g ικανοποιούν f(x) + 2g(1 − x) = x² και f(1 − x) − g(x) = x². Ποια είναι η f(x); Πολλαπλής επιλογής από ανισότητες διαγωνισμών.', 28: 'Οι y = t³ ln(x − t) και y = 2e^(x − a) με a = f(t) τέμνονται σε ακριβώς ένα σημείο. Πρόβλημα 30 των κορεατικών εισαγωγικών εξετάσεων CSAT 2020.', 29: 'Μια συνάρτηση ορίζεται μέσω κυβικής σχέσης για το f(x). Πόσο είναι το f(−4/3) + f(0) + f(1/2); Πρόβλημα ομαδοποίησης από τις κορεατικές εξετάσεις CSAT 2022.', 30: 'Η μπλε είναι η f(x) = (x + 1)(x − 1)(x − 2) και η κόκκινη η f(2x). Ποιος είναι ο τύπος της πράσινης διακεκομμένης γραφικής παράστασης;', 32: 'Βίντεο για τον ορισμό της συνάρτησης Γάμμα μέσω του άπειρου γινομένου του Euler.', 33: 'Να βρεθούν όλες οι f: ℤ → ℤ με f(x − f(y)) = f(f(y)) + f(x − 2y). Πρόβλημα 3 του Malaysia APMO TST 2024 για την ένα-προς-ένα ιδιότητα.', 34: 'Να βρεθεί η f: ℝ → ℝ που ικανοποιεί f(x − f(y)) = 1 − x − y για κάθε x, y ∈ ℝ. Πρόβλημα από τον Εθνικό Διαγωνισμό Σλοβενίας.', 35: 'Συνοπτικός πίνακας για τη συνάρτηση Γάμμα: ο ορισμός με ολοκλήρωμα, Γ(n + 1) = n!, Γ(p + 1) = pΓ(p) και Γ(1/2) = √π.', 36: 'Η σ(n) είναι το άθροισμα των θετικών διαιρετών του n, π.χ. σ(12) = 1 + 2 + 3 + 4 + 6 + 12 = 28.', 37: 'Το πεδίο ορισμού βρίσκεται πριν απλοποιήσουμε τον τύπο: για f(x) = (x − 1)/(x² − 1) είναι ℝ∖{−1, 1}, ενώ από το 1/(x + 1) θα βρίσκαμε λάθος ℝ∖{−1}.', 38: 'Για f(x) = x + 1/(2x + 1/(2x + ⋯)) να βρεθεί το γινόμενο f(99)f′(99). Πρόβλημα από το Harvard-MIT Mathematics Tournament 1999.', 39: 'Η «καρδιά» ανάμεσα στις f(x) = |x| − √(1 − x²) και g(x) = |x| + √(1 − x²) για x ∈ [−1, 1] έχει εμβαδόν π, όσο ο μοναδιαίος κύκλος.', 40: 'Οι ταυτότητες ∫₀¹ x⁻ˣ dx = Σ n⁻ⁿ ≈ 1,2913 και ∫₀¹ xˣ dx = Σ (−1)ⁿ⁺¹ n⁻ⁿ ≈ 0,7834, που αποδίδονται στον Johann Bernoulli (1697).', 41: 'Δίνονται f(x√2) = (a − 1)x² + b, g(x√3) = (a + 1)x² + c, f(0) = g(0) = 10 και f(√6) = g(√6). Πόσο είναι το f(1) + g(1); Πολλαπλής επιλογής.', 43: 'Τέσσερα απαιτητικά προβλήματα, όπως f(xf(y)) + f(y²⁰²³f(x)) = xy + xy²⁰²³ στους θετικούς και f(x + 1) = f(x) + 1 με πολυωνυμική συνθήκη.', 44: 'Από τις γραφικές παραστάσεις των f, g, h στο [−2, 2] βρείτε το σύνολο λύσεων του συστήματος f(x) − g(x) > 0, g(x) − h(x) < 0. Πολλαπλής επιλογής.', 45: 'Η f ικανοποιεί [f(x + 2)]ˣ = f(x)·x και f(2) = 2³⁵·3¹⁸⁴. Υπολογίστε την τιμή f(10) βήμα βήμα.', 46: 'Για f(x) = 4ˣ/(4ˣ + 2) υπολογίστε το f(1/40) + f(2/40) + ⋯ + f(39/40) − f(1/2). Υπόδειξη: f(x) + f(1 − x) = 1.', 47: 'Αν f(x + 19) ≤ f(x) + 19 και f(x + 94) ≥ f(x) + 94 για κάθε x ∈ ℝ, να αποδειχθεί ότι f(x + 1) = f(x) + 1. Διαγωνισμός Αυστρίας–Πολωνίας 1994.', 48: 'Να βρεθούν όλα τα ζεύγη πολυωνύμων f και g με πραγματικούς συντελεστές ώστε x²g(x) = f(g(x)). Εθνική Ολυμπιάδα Νότιας Αφρικής 2013, Πρόβλημα 4.', 49: 'Για f(x) = ax + b και g(x) = x² − x ισχύουν g(f(2)) = 2, g(f(3)) = 0 και g(f(4)) = 6. Να βρεθεί η τιμή g(f(5)).'}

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
