SKIP={20:'Νεότερο διπλότυπο (2025-02-24) της g33#43 (2024-11-04): ίδια «γεωμετρική επίλυση» της x²−6x−55=0, ίδιο κείμενο',
 25:'Νεότερο διπλότυπο (2025-02-08) της e2#45 (2024-08-14): ίδιος σύνδεσμος στη Wikipedia για την εξίσωση Schrödinger',
 48:'Κύριο περιεχόμενο: PDF στο dp.univr.it που δεν απαντά (timeout) — δεν επαληθεύεται'}
DRAFT={33:'Το κείμενο γράφει sin(109x)=0,1 ενώ η εικόνα sin(199x)=0.1· η ανάρτηση δεν δίνει απάντηση — δεν διορθώνεται με βεβαιότητα',
 49:'Η «λύση» x=∛3 είναι λάθος: για x=∛3 ο άπειρος πύργος συγκλίνει στο 2,478… (υπολογισμός), όχι στο 3· η εξίσωση δεν έχει λύση — θέλει ξαναγράψιμο'}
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
def KHTML(c):
    out=[];i=0
    while True:
        j=c.find('<span aria-hidden="true" class="katex-html">',i)
        if j<0: out.append(c[i:]);break
        out.append(c[i:j]);d=0;k=j
        for m in re.finditer(r'<span\b|</span>',c[j:]):
            d+=1 if m.group(0)=='<span' else -1
            if d==0: k=j+m.end();break
        i=k
    return ''.join(out)
X6=('<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\[\\begin{aligned}x&=13\\,004\\,986\\,088\\,790\\,772\\,250\\,309\\,504\\,643\\,908\\,671\\,520\\,836\\,229\\,100\\\\ y&=519\\,711\\,527\\,755\\,463\\,096\\,224\\,266\\,385\\,375\\,638\\,449\\,943\\,026\\,746\\,249\\end{aligned}\\]</div>')
TY={
 22:[('συντεταγμένες και $q$ οι αντίστοιχες ταχύτητες','συντεταγμένες και $\\dot{q}$ οι αντίστοιχες ταχύτητες')],
 2:[('ανθρώπινος&nbsp;<span style="text-align: left;">ανθρώπινος νους','<span style="text-align: left;">ανθρώπινος νους')],
 1:[('γωνστός','γνωστός'),('το ίδος','το είδος')],
 4:[(', το οποίο μοιράστηκε με τον Βέρνερ Χάιζενμπεργκ, έναν από τους θεμελιωτές της κβαντικής θεωρίας.',', το οποίο μοιράστηκε με τον Paul Dirac. Ο Βέρνερ Χάιζενμπεργκ, ένας από τους θεμελιωτές της κβαντικής θεωρίας, είχε τιμηθεί με το Νόμπελ Φυσικής του 1932.')],
 37:[('$cos^2(x)=0$','$\\cos(x^2)=0$')],
 43:[('n$, έχει τέσσερις ακριβώς πραγματικές ρίζες.<span>','n$, έχει δύο ακριβώς πραγματικές ρίζες.<span>'),('[0,+\\propto)','[0,+\\infty)')],
}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={1:FIX([('\\(c = -6, οπότε\\)','\\(c = -6\\), οπότε')]),6:CH(RX(r'\\\[x = 1\{,\}405\{,\}845.*?277\{,\}761\\\]',lambda m:X6),FIX([('με πάνω από 18 ψηφία!','με 47 ψηφία!')])),
 8:ADDT('Βρείτε όλα τα ζεύγη θετικών ακεραίων \\((x,y)\\), με \\(x\\neq y\\), που ικανοποιούν την εξίσωση','x^y=y^x'),
 13:ADDT('Αν \\(A=b^c\\), \\(B=c^a\\) και \\(C=a^b\\), να λυθεί στους θετικούς ακεραίους η εξίσωση','a^A=b^B=c^C=1990^{1990}\\,abc'),
 14:ADDT('Οι \\(x, y\\) είναι θετικοί ακέραιοι και ισχύει η παρακάτω σχέση. Να βρεθεί το ζεύγος \\((x,y)\\).','x^y-y^x=x+y'),
 15:ADD('x^y-y^x=17'),
 16:ADDT('Να λυθεί η εξίσωση','x^x=2^{2048}'),
 17:ADDT('Να λυθεί η εξίσωση','2^x+x=5'),
 19:ADDT('Να βρεθούν οι θετικοί ακέραιοι \\(a, b, c\\) για τους οποίους','2^a+5^b=7^c'),
 21:ADD('m^n=n^m'),
 23:ADDT('Να βρεθούν οι ακέραιοι \\(a, b, c, d\\) για τους οποίους','\\sqrt[3]{a^2+b^2+c^2}+\\sqrt{a+b+c}=d'),
 24:ADDT('Αν \\(A=2012\\sqrt{1+2013\\sqrt{1+2014\\cdot 2016}}\\), να λυθεί η εξίσωση','\\sqrt{1+2\\sqrt{1+3\\sqrt{1+4\\sqrt{1+\\cdots+A}}}}=x'),
 26:RX(r'<a [^>]*href="https://x\.com/i/grok[^"]*"[^>]*>(.*?)</a>',r'\1'),
 27:RX(r'<a [^>]*href="https://x\.com/naderi_yeganeh"[^>]*>(.*?)</a>',r'\1'),
 28:ADDT('Να λυθεί η εξίσωση','\\sqrt{\\frac{5\\sqrt{2}+7}{x+1}}+4x=3\\sqrt{2}-1'),
 29:ADD('2^{\\frac{4x-3}{x-3}}+2^{\\frac{5x-6}{x-3}}=24'),
 30:ADD('(-5)^x=5'),
 31:ADD('4^k=k'),
 32:ADDT('Ποια είναι η τιμή του \\(\\sqrt{2}^{\\sqrt{2}^{\\sqrt{2}^{\\cdots}}}\\), αν η διαδικασία συνεχίζεται επ’ άπειρον; Αν η τιμή είναι \\(x\\), τότε \\(\\sqrt{2}^{\\,x}=x\\), δηλαδή','x^2=2^x'),
 35:ADD('\\frac{x-1}{x+1}=1'),
 36:ADD('\\ln\\left(\\frac{\\ln\\left(\\frac{\\ln\\left(\\frac{1}{x-1}\\right)}{x-1}\\right)}{x-1}\\right)=1'),
 38:ADDT('Να λυθεί η εξίσωση','x\\cdot 2^{x^2}=2^{2x+1}'),
 40:ADDT('Να λυθεί η εξίσωση, όπου \\(n\\in\\mathbb{Z}^+\\),','(16x^{4n}+1)(y^{4n}+1)(z^{4n}+1)=32x^{2n}y^{2n}z^{2n}'),
 42:ADDT('Να λυθεί η εξίσωση','\\left|x\\left(\\ln^3(i\\cdot e)-1\\right)\\right|=1'),
 44:ADD('\\pi^x=x^e+1'),
 47:ADD('2^x+x^2+2\\sqrt{x}+|2x|=44'),
}
PRE={k:_comp(PRE.get(k)) for k in range(50)}
