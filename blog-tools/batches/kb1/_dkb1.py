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
