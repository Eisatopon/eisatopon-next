SKIP={12:'Οι 64 εικόνες τύπων (quicklatex) φορτώνονται από το blogs.sch.gr που δίνει 403 — το κείμενο χωρίς αυτές δεν στέκει',
 40:'Εμπορικό βιβλίο (Andreescu–Andrica–Cucurezeanu, «An Introduction to Diophantine Equations», Birkhäuser) σε PDF τρίτου ιστότοπου, που επιπλέον δίνει 404',
 49:'Εμπορικό βιβλίο (H. Wu, «Rational Numbers to Linear Equations», AMS) σε σύνδεσμο box.com που δίνει 404'}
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
def INS(tex,txt=None):
    def f(c):
        i=c.find('<img');assert i>=0
        j=c.find('</div>',i);assert j>=0;j+=6
        d=('\n<div style="text-align: justify;">'+txt+'</div>' if txt else '')+'\n<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\['+tex+'\\]</div>\n'
        return c[:j]+d+c[j:]
    return f
TY={42:[('\\big(ν+ \\dfrac{1}{ν} \\big)^ν','\\big(1+ \\dfrac{1}{ν} \\big)^ν')],41:[('<a href="http://www.tanea.gr/kosmos/article/?aid=4640491">tanea.gr</a>','tanea.gr')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
A='Να λυθεί η εξίσωση'
PRE={0:ADDT(A,'\\frac{8^x-15625}{4^x+25\\cdot 2^x+625}=2023'),
 2:ADD('n^{n^{n+1}}=3,\\qquad n\\in\\mathbb{R}'),
 3:ADD('n!+n=n^n'),
 4:ADD('x^{x^7}=196'),
 6:ADD('x^x+x^{-x}=2'),
 9:INS('x^x=x'),
 11:ADDT('Να λυθεί η εξίσωση, όπου το αριστερό μέλος έχει 2024 προσθετέους','x!+x!!+x!!!+\\cdots+x\\underbrace{!!\\cdots!}_{2024}=2024x'),
 16:ADDT('Να βρεθεί ο θετικός αριθμός \\(x\\) για τον οποίο','x+x^x=6'),
 17:ADD('(n+1)^3+(n+2)^3+(n+3)^3=(n+4)^3'),
 22:ADDT(A,'\\tan\\frac{3\\pi}{x}+4\\sin\\frac{2\\pi}{x}=\\sqrt{x}'),
 23:ADDT(A+' (Berkeley Math Tournament 2023)','(4x+8)^4-(8x-4)^4=(4+8x+4x)^4'),
 24:INS('2^{3^{4^x}}=256'),
 25:ADDT(A+', όπου \\(x\\ge 0\\),','\\pi^x=x^e+1'),
 26:INS('\\left[\\frac{x}{2}\\right]+\\left[\\frac{x}{3}\\right]=17,\\qquad x\\in\\mathbb{Z}'),
 27:ADDT(A,'\\sqrt[3]{\\frac{2\\sqrt{x}}{9}}=\\sqrt[6]{2\\sqrt{\\frac{64}{81}}}'),
 28:INS('\\sqrt{\\tfrac12+\\tfrac12\\sqrt{\\tfrac12+\\tfrac12\\sqrt{\\tfrac12+\\tfrac12\\sqrt{\\tfrac12+\\tfrac12\\cos x}}}}=\\cos\\frac{\\pi}{32}',A),
 29:INS('(\\sin x)^{\\ln x}=(\\cos x)^{\\ln x}'),
 31:ADD('\\frac{8}{\\{x\\}}=\\frac{9}{x}+\\frac{10}{[x]}'),
 32:ADDT(A,'81^{\\sin^2 x}+81^{\\cos^2 x}=30'),
 34:ADDT('Αν ισχύει η παρακάτω ισότητα, να βρεθεί το \\(a\\).','3^{(a^2-10a+25)!}=729^4'),
 35:ADDT(A,'7^{x!-x^3}=\\frac{1}{7^{x(x!+1)}}'),
 37:ADDT('Αν ισχύει η παρακάτω ισότητα, να βρεθεί το \\(x\\).','\\frac{(6!)!}{(3!)!}=x!'),
 38:ADDT('Αν ισχύει η παρακάτω ισότητα, να βρεθεί το \\(x\\).','\\frac{1}{98!}+\\frac{1}{99!}=\\frac{x}{100!}'),
 39:ADD('x^{y^x}=y^{x^y}'),
 44:INS('x^{x^{x^{\\cdots}}}=2'),
 45:ADDT(A,'\\frac{\\log_2 x}{x^4-10x^2+26}=\\frac{5-x^2}{\\log_2^2 x+1}'),
 48:ADDT(A,'2010-\\sqrt[3]{6+\\sqrt[3]{6+\\sqrt[3]{2016-x}}}=x')}
PRE={k:_comp(PRE.get(k)) for k in range(50)}
