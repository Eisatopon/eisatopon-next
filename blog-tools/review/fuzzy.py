import json,re,html
R='/tmp/claude-0/s/897822146710/scratchpad/review/'
def textmap(h):
    # returns list of (char, start, end) of visible text (incl. alt attrs), whitespace collapsed
    out=[];i=0;n=len(h)
    def push(ch,s,e):
        if ch.isspace() or ch in '​':
            if out and out[-1][0]==' ': return
            ch=' '
        out.append((ch,s,e))
    while i<n:
        if h[i]=='<':
            j=h.find('>',i)
            if j<0: break
            tag=h[i:j+1]
            if re.match(r'<(script|style)\b',tag,re.I):
                k=re.search(r'</(script|style)>',h[j:],re.I); i=j+(k.end() if k else 1); continue
            m=re.search(r'\balt="([^"]*)"',tag)
            if m:
                a0=i+m.start(1)
                for t,(c) in enumerate(m.group(1)): push(c,a0+t,a0+t+1)
            if not re.match(r'</?(b|strong|i|em|span|a|sub|sup|u|font|code)\b',tag,re.I): push(' ',i,j+1)
            i=j+1;continue
        if h[i]=='&':
            m=re.match(r'&(#\d+|#x[0-9a-f]+|\w+);',h[i:],re.I)
            if m:
                push(html.unescape(m.group(0)),i,i+m.end());i+=m.end();continue
        push(h[i],i,i+1);i+=1
    return out
def norm(q):
    q=q.replace('​','');return re.sub(r'\s+',' ',q).strip()
def find(h,q):
    tm=textmap(h);s=''.join(c for c,_,_ in tm);q=norm(q)
    k=s.find(q)
    if k<0 or s.find(q,k+1)>=0: return None
    a=tm[k][1];b=tm[k+len(q)-1][2]
    return a,b
def minimal(h,q,f):
    tm=textmap(h);s=''.join(c for c,_,_ in tm);q=norm(q);f=norm(f)
    k=s.find(q)
    if k<0 or s.find(q,k+1)>=0: return None
    p=0
    while p<min(len(q),len(f)) and q[p]==f[p]: p+=1
    t=0
    while t<min(len(q),len(f))-p and q[len(q)-1-t]==f[len(f)-1-t]: t+=1
    mid_f=f[p:len(f)-t]
    if len(q)-t>p:
        a=tm[k+p][1]; b=tm[k+len(q)-t-1][2]
    else:
        a=b=tm[k+p][1] if k+p<len(tm) else tm[-1][2]
    seg=h[a:b]
    if '<' in seg: return None
    return h[:a]+mid_f+h[b:]
