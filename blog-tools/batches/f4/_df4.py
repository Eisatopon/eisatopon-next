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
