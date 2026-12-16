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
