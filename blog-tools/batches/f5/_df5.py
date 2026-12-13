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
