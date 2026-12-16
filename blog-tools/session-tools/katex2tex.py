import re,html
from xml.etree import ElementTree as ET
OPS={'∫':'\\int ','∑':'\\sum ','∏':'\\prod ','−':'-','≤':'\\le ','≥':'\\ge ','≠':'\\ne ','∞':'\\infty ','→':'\\to ','⋅':'\\cdot ','·':'\\cdot ','×':'\\times ','∈':'\\in ','±':'\\pm ','≈':'\\approx ','∮':'\\oint ','∂':'\\partial ','∇':'\\nabla ','…':'\\ldots ','⋯':'\\cdots ','′':"'",'∣':'|','⇒':'\\Rightarrow ','⟹':'\\Longrightarrow ','⇔':'\\Leftrightarrow ','∘':'\\circ ','‹':'\\lt ','›':'\\gt ','⌊':'\\lfloor ','⌋':'\\rfloor ','∬':'\\iint ','∭':'\\iiint ','⊂':'\\subset ','∪':'\\cup ','∩':'\\cap ','≡':'\\equiv ','∼':'\\sim ','∀':'\\forall ','∃':'\\exists ','ℝ':'\\mathbb{R}','ℕ':'\\mathbb{N}','ℤ':'\\mathbb{Z}','ℂ':'\\mathbb{C}','ℚ':'\\mathbb{Q}'}
GR={'α':'\\alpha ','β':'\\beta ','γ':'\\gamma ','δ':'\\delta ','ε':'\\varepsilon ','ζ':'\\zeta ','η':'\\eta ','θ':'\\theta ','ι':'\\iota ','κ':'\\kappa ','λ':'\\lambda ','μ':'\\mu ','ν':'\\nu ','ξ':'\\xi ','π':'\\pi ','ρ':'\\rho ','σ':'\\sigma ','τ':'\\tau ','φ':'\\varphi ','ϕ':'\\phi ','χ':'\\chi ','ψ':'\\psi ','ω':'\\omega ','Γ':'\\Gamma ','Δ':'\\Delta ','Θ':'\\Theta ','Λ':'\\Lambda ','Π':'\\Pi ','Σ':'\\Sigma ','Φ':'\\Phi ','Ψ':'\\Psi ','Ω':'\\Omega '}
FN={'sin','cos','tan','cot','sec','csc','ln','log','exp','lim','max','min','sinh','cosh','tanh','arctan','arcsin','arccos','det','sup','inf'}
def tx(s):
    return ''.join(GR.get(ch,OPS.get(ch,ch)) for ch in s)
def g(e):
    return '{'+cv(e)+'}'
def cv(e):
    t=e.tag.split('}')[-1];ch=list(e);txt=(e.text or '').strip()
    if t in('math','semantics','mrow','mstyle','mpadded','mphantom','menclose'):
        return ''.join(cv(c) for c in ch if c.tag.split('}')[-1]!='annotation')
    if t=='mi':
        if txt in FN: return '\\'+txt+' '
        if len(txt)>1: return '\\mathrm{'+txt+'}'
        return tx(txt)
    if t=='mn': return txt
    if t=='mo': return tx(txt)
    if t=='mtext':
        s=(e.text or '')
        return ' ' if not s.strip() else '\\text{'+s+'}'
    if t=='mspace': return '\\,'
    if t=='msup': return g(ch[0])+'^'+g(ch[1])
    if t=='msub': return g(ch[0])+'_'+g(ch[1])
    if t=='msubsup': return g(ch[0])+'_'+g(ch[1])+'^'+g(ch[2])
    if t=='munderover': return g(ch[0])+'_'+g(ch[1])+'^'+g(ch[2])
    if t=='munder': return g(ch[0])+'_'+g(ch[1])
    if t=='mover':
        a=cv(ch[1]).strip()
        if a in('ˉ','‾','¯','―'): return '\\overline'+g(ch[0])
        if a in('^','ˆ'): return '\\hat'+g(ch[0])
        if a in('→','\\to'): return '\\vec'+g(ch[0])
        if a in('˙','.'): return '\\dot'+g(ch[0])
        return '\\overset'+g(ch[1])+g(ch[0])
    if t=='mfrac':
        return '\\frac'+g(ch[0])+g(ch[1])
    if t=='msqrt': return '\\sqrt{'+''.join(cv(c) for c in ch)+'}'
    if t=='mroot': return '\\sqrt['+cv(ch[1])+']'+g(ch[0])
    if t=='mtable':
        return '\\begin{array}{l}'+'\\\\'.join('&'.join(cv(td) for td in tr) for tr in ch)+'\\end{array}'
    if t in('mtr','mtd'): return ''.join(cv(c) for c in ch)
    if t=='annotation': return ''
    raise ValueError('tag '+t)
def mathml2tex(m):
    m=re.sub(r'\sxmlns="[^"]*"','',m)
    m=m.replace('&lt;','‹').replace('&gt;','›');m=html.unescape(m).replace('&','&amp;')
    e=ET.fromstring(m)
    return re.sub(r'\s+',' ',cv(e)).strip()
def span_end(c,i):
    d=0;p=i
    for m in re.compile(r'<span\b[^>]*>|</span>').finditer(c,i):
        d+=1 if m.group(0)!='</span>' else -1
        if d==0: return m.end()
    raise ValueError
def convert(c,log=None):
    out=[];i=0
    while True:
        m=re.compile(r'<span class="katex(?:-display)?">').search(c,i)
        if not m: out.append(c[i:]);break
        j=span_end(c,m.start());blk=c[m.start():j]
        disp='katex-display' in m.group(0) or 'display="block"' in blk
        if '<math' not in blk:
            out.append(c[i:m.start()]);out.append(blk[len(m.group(0)):-7]);i=j;continue
        a=re.search(r'<annotation encoding="application/x-tex">(.*?)</annotation>',blk,flags=re.S)
        if a: tex=html.unescape(a.group(1)).strip()
        else:
            mm=re.search(r'<math\b.*?</math>',blk,flags=re.S)
            tex=mathml2tex(mm.group(0))
        tex=tex.replace('<','\\lt ').replace('>','\\gt ').replace('\u200b','').replace('\u2061','').replace('\u00a0',' ')
        tex=re.sub(r'\\text\{\s*[\u2061-\u2064]?\s*\}','',tex)
        tex=re.sub(r'\s+',' ',tex).replace('_{R}','_{\\mathbb{R}}')
        rep='\\['+tex+'\\]' if disp else '\\('+tex+'\\)'
        if log is not None: log.append(rep)
        out.append(c[i:m.start()]);out.append(rep);i=j
    return ''.join(out)
