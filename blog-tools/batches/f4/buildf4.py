"""f4: Συναρτήσεις 9/2024–2/2025. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={0:'DUP νεότερο (2025-02-28) του #16 (2024-12-06): ίδια εικόνα «χέρι» με f(x)=eˣ, y=x, f(x)=ln x, χωρίς κείμενο',
 9:'DUP νεότερο (2025-01-27) του #48 (2024-09-05): ίδιοι τύποι sinh, cosh, tanh σε εικόνα'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'1700213112832524491':'f3#16 νεότερο διπλότυπο (2025-06-19) της f4#36 (2024-10-03): ίδια άσκηση f(x)·f(f(x))=1, f(1000)=999, f(891)=?',
 '4702822632665696770':'f3#48 νεότερο διπλότυπο (2025-03-09) της f4#20 (2024-11-21): ίδια εικόνα x = t + cos(nt)/t, y = t + sin(nt)/t (καμπύλη που τέμνει την ασύμπτωτη άπειρες φορές)'}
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
M45='''<div>\\[\\mu(n)=\\begin{cases}1, &amp; \\text{αν } n=1,\\\\ 0, &amp; \\text{αν } p^2\\mid n \\text{ για κάποιον πρώτο } p,\\\\ (-1)^k, &amp; \\text{αν } n=p_1\\cdots p_k \\text{ με διαφορετικούς πρώτους } p_1&lt;\\dots&lt;p_k.\\end{cases}\\]</div>'''
def F45(c):
    c,n=re.subn(r'<div>μ\(n\)=\\begin\{cases\}.*?\\end\{cases\}</div>',lambda m:M45,c,flags=re.S);assert n==1
    for o,nn in [('$µ(2) = (−1)1 = −1$','\\(\\mu(2)=(-1)^1=-1\\)'),('$µ(4) = µ(22 ) = 0$','\\(\\mu(4)=\\mu(2^2)=0\\)'),('$µ(6) = µ(2 · 3) = (−1)2 = 1$','\\(\\mu(6)=\\mu(2\\cdot 3)=(-1)^2=1\\)'),
                 ('$µ(20) = µ(22 · 5) = 0$','\\(\\mu(20)=\\mu(2^2\\cdot 5)=0\\)'),('$µ(30) = µ(2 · 3 · 5) = (−1)3 = −1$','\\(\\mu(30)=\\mu(2\\cdot 3\\cdot 5)=(-1)^3=-1\\)'),('$µ(1) = 1$','\\(\\mu(1)=1\\)'),('$µ$','\\(\\mu\\)')]:
        assert o in c,o; c=c.replace(o,nn)
    return c
DUR='Διάρκεια: περίπου 65 λεπτά (άθροισμα των φάσεων: 10 + 15 + 10 + 20 + 5 + 5)'
PRE={2:FIX([('<strong>Διάρκεια: 1 διδακτική ώρα ⏳</strong>','<strong>'+DUR+' ⏳</strong>'),
   ('"Αν η ταχύτητα ενός αυτοκινήτου είναι \\(y=3x\\), ποια είναι η απόσταση όταν \\(x=5\\)&nbsp;ώρες;"','"Αν η απόσταση \\(y\\) (σε km) που διανύει ένας πεζός σε \\(x\\) ώρες είναι \\(y=3x\\), ποια είναι η απόσταση όταν \\(x=5\\)&nbsp;ώρες;"'),
   ('\\(\\mathrm{y,}\\)&nbsp;','\\(y\\),&nbsp;'),('\\(x=-5, ποια είναι η τιμή του y\\);','\\(x=-5\\), ποια είναι η τιμή του \\(y\\);')]),
 5:FIX([('<strong>Διάρκεια:</strong> 1 διδακτική ώρα<br/>','<strong>Διάρκεια:</strong> '+DUR[10:]+'<br/>')]),
 10:FIX([('See <a href="https://www.geogebra.org/m/jpwuxqtw">here</a> the Geogebra file.','Το ημίτονο και το συνημίτονο ως προβολές της κίνησης ενός σημείου πάνω στον μοναδιαίο κύκλο. Δείτε <a href="https://www.geogebra.org/m/jpwuxqtw">εδώ</a> το αρχείο GeoGebra.')]),
 20:FIX([('Πηγή: <a href="https://bit.ly/2Iprrjc">bit.ly</a>','Πηγή: <a href="https://commons.wikimedia.org/wiki/File:Asymptote02_vectorial.svg">Wikimedia Commons</a>')]),
 25:FIX([('αναπράσταση','αναπαράσταση')]),
 28:FIX([('<a href="https://x.com/LukeSelfwalker"></a><a href="https://x.com/LukeSelfwalker">@LukeSelfwalker</a>','Πηγή: @LukeSelfwalker')]),
 30:RX(r'<div class="separator" style="clear: both; text-align: left;">Click <a href="(https://www\.google\.com/search\?[^"]*)">here</a>\.</div>',r'<p style="text-align: justify;">Η «συνάρτηση-λουλούδι»: \\(z=100-\\dfrac{3}{\\sqrt{x^2+y^2}}+\\sin\\sqrt{x^2+y^2}+\\dfrac{\\sqrt{200-(x^2+y^2)+10\\sin x+10\\sin y}}{1000}\\), για \\(-15\\le x,y\\le 15\\) και \\(90\\le z\\le 101\\). Γράφημα μέσω <a href="\1">αναζήτησης Google</a>.</p>'),
 35:FIX([('<ul><li>Identify characteristic of odd and even root functions.</li><li>Determine the properties of transformed root function.</li></ul>','<ul><li>Χαρακτηριστικά των ριζικών συναρτήσεων άρτιας και περιττής τάξης.</li><li>Ιδιότητες των μετασχηματισμένων ριζικών συναρτήσεων.</li></ul>'),('Click on the image.','Κάντε κλικ στην εικόνα για το πλήρες κείμενο (Lumen Learning).')]),
 45:F45,
 14:CH(RX(r'<div class="separator"[^>]*><a [^>]*><img[^>]*ssstwitter\.com_1733485970167\.gif[^>]*/></a></div>',''),FIX([('Κάντε κλικ <a href="https://www.geogebra.org/m/k6udz2vy">εδώ</a>, για να δείτε το αρχείο Geogebra.','Δραστηριότητα GeoGebra για το πεδίο ορισμού και το σύνολο τιμών μιας συνάρτησης από τη γραφική της παράσταση. Κάντε κλικ <a href="https://www.geogebra.org/m/k6udz2vy">εδώ</a>, για να δείτε το αρχείο GeoGebra.')]))}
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
TITLE={1: 'Εφαπτομένη παραβολής y = ax² σε δεδομένο σημείο', 2: '📚 Σχέδιο μαθήματος: η συνάρτηση y = ax', 3: 'Η συνάρτηση Weierstrass: συνεχής παντού, πουθενά παραγωγίσιμη', 4: 'Αν f(5 − x) = (f(x) − x²)/2, πόσο είναι το f(4);', 5: '📚 Σχέδιο μαθήματος: η έννοια της συνάρτησης', 6: '📈 Αθλητισμός και μαθηματικά: ο κόσμος των συναρτήσεων [3]', 7: 'Η 75η παράγωγος της y = sin 2x', 8: 'Συνάρτηση: πεδίο ορισμού, σύνολο τιμών και σύνολο αφίξεως', 10: 'Ημίτονο και συνημίτονο από τον μοναδιαίο κύκλο σε 3D', 11: '📈 Ανάλυση: αν 2f(x) + f(2 − x) = x², πόσο είναι το f(4);', 12: '📈 Ανάλυση: οι καμπύλες y = xⁿ και y = ⁿ√x στο [0, 1]', 13: 'Πόσες λύσεις έχει η f(f(f(x))) = 0 για τεθλασμένη γραμμή;', 14: '📈 Πεδίο ορισμού και σύνολο τιμών συνάρτησης (I)', 15: '📈 Ανάλυση: αν f(xy) = f(x) + f(y), f(10) = 14, f(40) = 20, πόσο είναι το f(500);', 16: 'Οι συναρτήσεις του χεριού σας: eˣ, ln x και y = x', 17: '📈 Ανάλυση: αν f(x) = ax⁷ + bx³ + cx − 4 και f(−7) = 3, πόσο είναι το f(7);', 18: '📈 Ανάλυση: συναρτησιακή ανισότητα με τιμές στο (0, 2011]', 19: '📈 Ανάλυση: η ελάχιστη τιμή τετραγωνικής συνάρτησης με παραμέτρους', 20: 'Άπειρα σημεία τομής καμπύλης με την ασύμπτωτή της', 21: 'Η συνάρτηση μ του Möbius: «το μ που ξέρω»', 22: 'Ένας γρίφος: τι είναι μια «τέτοια» συνάρτηση;', 23: '📈 Ανάλυση: βρείτε όλες τις f με f(x² + f(y)) = 4y + ½f²(x)', 24: '📈 Ανάλυση: αν f(x) + f(1/(1 − x)) = 12x, πόσο είναι το f(3);', 25: '📈 Ανάλυση: η συνάρτηση δέλτα του Dirac', 26: '📈 Ανάλυση: αν f(x² − 4x + 1) = (f(x) − 5x + 5)(x² − 4x), πόσο είναι το f(5);', 27: 'Οι γραφικές παραστάσεις των τριγωνομετρικών συναρτήσεων', 28: 'Η ταυτοτική συνάρτηση f(z) = z: ό,τι δίνεις παίρνεις', 29: 'Η συνάρτηση δέλτα του Dirac: ορισμός και ιδιότητες', 30: '📈 Ανάλυση: η «συνάρτηση-λουλούδι» σε τρεις διαστάσεις', 31: '📈 Ανάλυση: αν f(3) = 2, f(5) = 3 και f(xy) = f(x) + f(y), πόσο είναι το f(2025);', 32: 'Πώς μοιάζει μια μιγαδική συνάρτηση; (βίντεο)', 33: '📈 Ανάλυση: βρείτε f: ℝ⁺ → ℝ⁺ με f(x)f(yf(x)) = f(y + f(x))', 34: '📈 Πόσο είναι το f(√(2012 − √2011));', 35: 'Ριζικές συναρτήσεις και οι μετασχηματισμοί τους', 36: '📈 Ανάλυση: αν f(x)·f(f(x)) = 1 και f(1000) = 999, πόσο είναι το f(891);', 37: 'Βρείτε όλες τις f: ℝ⁺ → ℝ με f((x + y)/2016) = (f(x) + f(y))/2015', 38: 'Η συνάρτηση Ackermann: πόσο είναι το f(2, 2);', 39: 'Οι γραφικές παραστάσεις των √x, ∛x και ˣ√x', 40: 'Αν f⁻¹(x) = f(x), είναι αναγκαστικά f(x) = x;', 41: 'Υδροθερμική συνάρτηση (IMO 2024, Πρόβλημα 6)', 42: '📈 Ανάλυση: απόδειξη ότι M² + m² ≥ 2 για f(x) = cos(2002x) + k cos(x + α)', 43: 'Οπτικοποίηση μιγαδικών συναρτήσεων (βίντεο)', 44: 'Πεδίο ορισμού της αντίστροφης συνάρτησης: πώς το βρίσκουμε σωστά', 45: 'Η αριθμοθεωρητική συνάρτηση Möbius', 46: '📈 Ανάλυση: αν f(x + y) = f(x) + f(y) + xy και f(4) = 10, πόσο είναι το f(2001);', 47: 'Πώς ορίζεται η αντίστροφη μιας συνάρτησης;', 48: 'Υπερβολικές συναρτήσεις: sinh, cosh και tanh', 49: 'Βρίσκεται πάντα ο τύπος της αντίστροφης συνάρτησης;'}
D={1: 'Για να φέρουμε την εφαπτομένη της παραβολής y = ax² στο σημείο P, αρκεί να πάρουμε το μέσο M του ON, όπου N η προβολή του P στον άξονα x, και να το ενώσουμε με το P.', 2: 'Σχέδιο μαθήματος Γυμνασίου για την y = ax: ο ρόλος του συντελεστή a στην κλίση, πειράματα με GeoGebra, προβλήματα εφαρμογής και ανακεφαλαίωση.', 3: 'Πώς η συνάρτηση W(x) = Σ aⁿ cos(bⁿπx) με 0 < a < 1, b περιττό και ab > 1 + 3π/2 ανέτρεψε την πεποίθηση ότι οι συνεχείς συναρτήσεις είναι παραγωγίσιμες.', 4: 'Η f ικανοποιεί f(5 − x) = (f(x) − x²)/2 για κάθε x. Να βρεθεί η τιμή f(4) με δύο κατάλληλες αντικαταστάσεις.', 5: 'Σχέδιο μαθήματος Γυμνασίου: η συνάρτηση ως αντιστοίχιση, αναπαράσταση με πίνακες, γραφήματα και τύπους, και πραγματικά προβλήματα όπως η τιμή μιας πίτσας.', 6: 'Οι στάσεις μιας αθλήτριας της ενόργανης μοιάζουν με γραφικές παραστάσεις συναρτήσεων: y = −x², y = cot x, y = x² και y = |x|.', 7: 'Να βρεθεί η 75η παράγωγος της συνάρτησης y = sin 2x. Υπόδειξη: οι παράγωγοι επαναλαμβάνονται με περίοδο 4.', 8: 'Τι είναι πεδίο ορισμού, σύνολο τιμών (range) και σύνολο αφίξεως (codomain), με το παράδειγμα της f(x) = 24/(5 − x), x ≠ 5.', 10: 'Κινούμενο σχήμα: το ημίτονο και το συνημίτονο ως προβολές της κίνησης ενός σημείου πάνω στον μοναδιαίο κύκλο, με αρχείο GeoGebra.', 11: 'Η f ικανοποιεί 2f(x) + f(2 − x) = x² για κάθε x. Με την αντικατάσταση x → 2 − x βρίσκουμε f(4) = 28/3. Λύση σε εικόνα.', 12: 'Οι γραφικές παραστάσεις των y = xⁿ και y = ⁿ√x στο [0, 1] για διάφορα n, συμμετρικές ως προς τη διχοτόμο y = x: ένα «γραφικό κρεμμύδι».', 13: 'Η γραφική παράσταση της f αποτελείται από τρία ευθύγραμμα τμήματα, όπως στο σχήμα. Πόσες λύσεις έχει η εξίσωση f(f(f(x))) = 0;', 14: 'Δραστηριότητα GeoGebra για το πεδίο ορισμού και το σύνολο τιμών μιας συνάρτησης από τη γραφική της παράσταση.', 15: 'Στους φυσικούς αριθμούς η f ικανοποιεί f(xy) = f(x) + f(y). Αν f(10) = 14 και f(40) = 20, να βρεθεί η τιμή f(500).', 16: 'Μια φωτογραφία της παλάμης όπου οι γραμμές του χεριού μοιάζουν με τις γραφικές παραστάσεις των f(x) = eˣ, f(x) = ln x και y = x.', 17: 'Δίνεται f(x) = ax⁷ + bx³ + cx − 4 με f(−7) = 3. Να βρεθεί το f(7), χρησιμοποιώντας ότι το ax⁷ + bx³ + cx είναι περιττή συνάρτηση.', 18: 'Η f: ℝ → (0, 2011] ικανοποιεί f(x) ≤ 2011(2 − 2011 f(y)) για x > y. Να βρεθεί η f. Άσκηση συναρτησιακών σχέσεων.', 19: 'Ποια είναι η ελάχιστη τιμή της y = 2x² − 12ax − 16bx + 18a² + 48ab + 2a + 32b² − 3b καθώς μεταβάλλεται το x;', 20: 'Η καμπύλη x = t + cos(nt)/t, y = t + sin(nt)/t τέμνει την ασύμπτωτή της y = x άπειρες φορές: μια καμπύλη μπορεί να «διασχίζει» την ασύμπτωτη.', 21: 'Ένα μαθηματικό αστείο με το γράμμα μ: η αριθμοθεωρητική συνάρτηση Möbius και το λογότυπο του μετρό.', 22: 'Η cos x + sin x είναι «τέτοια», η cos x + sin(πx) όχι, η cos²x + sin²x είναι, η cos(x²) + sin(x²) όχι, η x sin x είναι. Τι σημαίνει «τέτοια»;', 23: 'Να βρεθούν όλες οι συναρτήσεις f: ℝ → ℝ ώστε f(x² + f(y)) = 4y + ½ f²(x) για όλα τα x, y ∈ ℝ.', 24: 'Η f ικανοποιεί f(x) + f(1/(1 − x)) = 12x. Με τις κυκλικές αντικαταστάσεις x → 1/(1 − x) → (x − 1)/x βρείτε την τιμή f(3).', 25: 'Η κρουστική συνάρτηση ή συνάρτηση δέλτα του Dirac: μια γενικευμένη συνάρτηση που περιγράφει στιγμιαία κρούση, με ∫ δ(x) dx = 1.', 26: 'Η f: ℝ → ℝ ικανοποιεί f(x² − 4x + 1) = (f(x) − 5x + 5)(x² − 4x) για κάθε x. Να βρεθεί η τιμή f(5).', 27: 'Πίνακας με τις γραφικές παραστάσεις των έξι τριγωνομετρικών συναρτήσεων: sin, cos, tan, csc, sec και cot.', 28: 'Κινούμενο σχήμα στο Desmos για την ταυτοτική μιγαδική συνάρτηση f(z) = z: κάθε σημείο του μιγαδικού επιπέδου απεικονίζεται στον εαυτό του.', 29: 'Η δ(x) είναι +∞ στο 0, μηδέν αλλού, με ∫ δ(x) dx = 1 και ∫ δ(t − a) f(t) dt = f(a): μια παράξενη αλλά πολύ χρήσιμη γενικευμένη συνάρτηση.', 30: 'Η επιφάνεια z = 100 − 3/√(x² + y²) + sin√(x² + y²) + √(200 − (x² + y²) + 10 sin x + 10 sin y)/1000 μοιάζει με λουλούδι.', 31: 'Η f ικανοποιεί f(xy) = f(x) + f(y), f(3) = 2 και f(5) = 3. Αναλύοντας το 2025 σε γινόμενο πρώτων, να βρεθεί η τιμή f(2025).', 32: 'Βίντεο για την οπτικοποίηση μιγαδικών συναρτήσεων: πώς απεικονίζουμε μια συνάρτηση από το μιγαδικό επίπεδο στο μιγαδικό επίπεδο.', 33: 'Να βρεθούν όλες οι συναρτήσεις f: ℝ⁺ → ℝ⁺ που ικανοποιούν την f(x)f(yf(x)) = f(y + f(x)) για κάθε x, y > 0.', 34: 'Δίνεται f(1 + √2/x) = ((1 + 2011)x² + 2√2 x + 2)/x² για x ≠ 0. Να βρεθεί η τιμή f(√(2012 − √2011)).', 35: 'Γραφικές παραστάσεις των √x, ⁴√x, ⁶√x: χαρακτηριστικά των ριζικών συναρτήσεων άρτιας και περιττής τάξης και ιδιότητες των μετασχηματισμών τους.', 36: 'Η f είναι συνεχής με f(1000) = 999 και f(x)·f(f(x)) = 1 για κάθε πραγματικό x. Να βρεθεί η τιμή f(891).', 37: 'Να βρεθούν όλες οι συναρτήσεις f: ℝ⁺ → ℝ που ικανοποιούν f((x + y)/2016) = (f(x) + f(y))/2015 για κάθε x, y > 0.', 38: 'Η συνάρτηση Ackermann ορίζεται με f(0, n) = n + 1, f(k, 0) = f(k − 1, 1) και f(k + 1, n + 1) = f(k, f(k + 1, n)). Υπολογίστε το f(2, 2).', 39: 'Οι καμπύλες y = √x, y = ∛x και y = ˣ√x στο ίδιο σύστημα αξόνων, με τα σημεία τομής τους.', 40: 'Όχι: η f(x) = 1/x, x ≠ 0, ταυτίζεται με την αντίστροφή της χωρίς να είναι η ταυτοτική. Ερώτηση και απάντηση για τις αντίστροφες συναρτήσεις.', 41: 'Μια f: ℚ → ℚ είναι υδροθερμική αν για κάθε x, y ισχύει f(x + f(y)) = f(x) + y ή f(f(x) + y) = x + f(y). Πόσες τιμές μπορεί να πάρει το f(r) + f(−r);', 42: 'Αν M και m είναι η μέγιστη και η ελάχιστη τιμή της f(x) = cos(2002x) + k cos(x + α), να αποδειχθεί ότι M² + m² ≥ 2.', 43: 'Βίντεο για το πώς οπτικοποιούμε συναρτήσεις με μιγαδικές τιμές, με χρώματα και επιφάνειες στο μιγαδικό επίπεδο.', 44: 'Είναι λάθος να βρούμε το πεδίο ορισμού της f⁻¹ από τον τύπο της; Οι περιορισμοί προκύπτουν από την επίλυση της y = f(x) και από το πεδίο ορισμού της f.', 45: 'Ελεύθεροι τετραγώνου αριθμοί και ο ορισμός της συνάρτησης Möbius μ(n), με παραδείγματα: μ(1) = 1, μ(2) = −1, μ(4) = 0, μ(6) = 1, μ(30) = −1.', 46: 'Η f ικανοποιεί f(x + y) = f(x) + f(y) + xy για κάθε x, y και f(4) = 10. Να βρεθεί η τιμή f(2001).', 47: 'Ο ορισμός της αντίστροφης συνάρτησης f⁻¹ για 1-1 συνάρτηση f: A → ℝ, το πεδίο ορισμού και το σύνολο τιμών της και οι σχέσεις f⁻¹(f(x)) = x και f(f⁻¹(y)) = y.', 48: 'Οι ορισμοί των υπερβολικών συναρτήσεων sinh x = (eˣ − e⁻ˣ)/2, cosh x = (eˣ + e⁻ˣ)/2 και tanh x = sinh x / cosh x, με τις γραφικές τους παραστάσεις.', 49: 'Όχι πάντα: η f(x) = 3x⁵ + 2x³ + 6x + 5 και η f(x) = xeˣ, x > 0, αντιστρέφονται, αλλά ο τύπος της αντίστροφης δεν βρίσκεται αλγεβρικά.'}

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
