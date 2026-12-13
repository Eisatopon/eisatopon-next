SKIP={9:'Νεότερο διπλότυπο (2013-07-24) της f9#42 (2012-11-06): ίδια άσκηση f(x)=(x−1)/(x+1), f(2x) συναρτήσει της f(x)'}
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
WEI=('<div style="text-align: justify;">Η <a href="https://en.wikipedia.org/wiki/Weierstrass_function_(nowhere-differentiable_function)">συνάρτηση Weierstrass</a> παρουσιάστηκε από τον Weierstrass στην Πρωσική Ακαδημία Επιστημών στις 18 Ιουλίου 1872: είναι συνεχής σε όλο το \\(\\mathbb{R}\\) αλλά δεν είναι παραγωγίσιμη σε κανένα σημείο. Ορίζεται ως</div>\n'
 '<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\[f(x)=\\sum_{n=0}^{\\infty}\\beta^{n}\\cos(\\alpha^{n}\\pi x),\\]</div>\n'
 '<div style="text-align: justify;">όπου \\(0\\lt\\beta\\lt 1\\), \\(\\alpha\\) θετικός περιττός ακέραιος και \\(\\alpha\\beta>1+\\frac{3}{2}\\pi\\).</div>\n')
TY={
 4:[('το $(-\\frac{π}{2}, -\\frac{π}{2})$','το $(-\\frac{π}{2}, \\frac{π}{2})$'),('στο $π2$','στο $\\frac{π}{2}$'),('παράσταση της συντάσσουμε','παράσταση της $f$ συντάσσουμε')],
 31:[(re.compile(r'<span style="background-color: #38761d; color: #ffe599; text-align: justify;">Διασκεδαστικά Μαθηματ</span>.*?eisatopon\.blogspot\.com(?:(?!</div>).)*',re.S),'')],
 14:[('$ f(f(f(4)))=9 $ και $ f(f(f(4)))=9 $','$ f(f(0))=0 $ και $ f(f(f(4)))=9 $')],
 41:[(re.compile(r'<a href="http://en\.wikipedia\.org/wiki/Weierstrass_function">The Weierstrass Function - July 1871</a><br />\s*<div style="text-align: center;">\s*<img[^>]*recchi\.jpg[^>]*/><br />\s*<!--more--></div>'),WEI+'<!--more-->')],
 13:[('$ f:Q\\rightarrow Q$','$ f:\\mathbb{Q}\\rightarrow \\mathbb{Q}$'),('t\\in Q$','t\\in \\mathbb{Q}$')],
 18:[('R^+\\rightarrow R^+ $','\\mathbb{R}^+\\rightarrow \\mathbb{R}^+ $'),('z\\in R^+ $','z\\in \\mathbb{R}^+ $')],
 40:[('\\rightarrow{R}$','\\rightarrow\\mathbb{R}$'),('y\\in{R}$','y\\in\\mathbb{R}$')],
 47:[('\\rightarrow{R}$','\\rightarrow\\mathbb{R}$'),('x\\in{R}$','x\\in\\mathbb{R}$')],
 43:[(('x\\in{R}$','x\\in\\mathbb{R}$')),('f(3) +       + f(2012)$','f(3) + \\cdots + f(2012)$')],
 44:[('η τιμή F(101).<br />','η τιμή $F(101)$.<br />')],
 45:[('$f(x) + f(y) = 0$','$f(x) + f(y) \\neq 0$')],
}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(DD2(DSTRIP(c)))) if f else (lambda c:DD2(DSTRIP(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={4:UNW('photodentro.edu.gr'),5:UNW('artofproblemsolving.com/')}
PRE={k:_comp(PRE.get(k)) for k in range(50)}
