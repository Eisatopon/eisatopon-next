import re,html
MAP={'E[X]':'E[X]','xk\u200b':'x_k','x':'x','fY\u200b(x)':'f_Y(x)','P(X=xk\u200b)':'P(X=x_k)','∑':'\\sum','∫':'\\int',
     'H':'H','E':'E','H→E':'H\\to E','P(H∣E)':'P(H\\mid E)','P(E∣H)':'P(E\\mid H)','P(H)':'P(H)','P(E)':'P(E)'}
def _bal(c,s):
    d=0
    for t in re.finditer(r'<(/?)span\b[^>]*>',c[s:]):
        d+= -1 if t.group(1) else 1
        if d==0: return s+t.end()
    raise ValueError('unbalanced')
def _txt(seg): return html.unescape(re.sub(r'<[^>]+>','',seg)).strip()
def fixfrag(c):
    out=[];i=0
    pat=re.compile(r'<span class="(katex|math-inline)">|<b>(?=<span class="strut")')
    while True:
        m=pat.search(c,i)
        if not m: out.append(c[i:]);break
        s=m.start()
        if m.group(0)=='<b>':
            e=c.index('</b>',s);seg=c[s+3:e];t=_txt(seg)
            out.append(c[i:s]+'<b>\\('+MAP[t]+'\\)</b>');i=e+4;continue
        e=_bal(c,s);seg=c[s:e]
        if 'katex-mathml' in seg: out.append(c[i:e]);i=e;continue
        t=_txt(seg);out.append(c[i:s]+'\\('+MAP[t]+'\\)');i=e
    return ''.join(out)
