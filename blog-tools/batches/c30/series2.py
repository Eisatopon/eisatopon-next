def SERIES2(c):
    m=re.search(r'Δείτε παρακάτω (?:τα|το) προηγούμεν[αο] θέμα(?:τα)?:',c);assert m
    st=m.start()
    while True:
        h=c[:st].rstrip()
        if h.endswith('>'):
            o=h.rfind('<')
            if h[o:o+5]=='<!--m' or re.match(r'<(?:(?:div|span|b|i|p|font)\b[^>]*|br\s*/?)>$',h[o:]): st=o;continue
        break
    tail=c[st:];end=tail.find('</article>');tail2=tail[:end]
    links=[]
    for u,inner in re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>',tail2,re.S):
        t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',inner))).strip()
        if not t or 'blogger.com/null' in u: continue
        u=re.sub(r'^https?://eisatopon\.blogspot\.com','https://www.eisatopon.gr',u).split('#')[0]
        assert u.startswith('https://www.eisatopon.gr/'),u
        links.append(f'<a href="{u}">{re.sub(r"(\d)o\b",r"\1ο",t)}</a>')
    rest=re.sub(r'<a href="[^"]+"[^>]*>.*?</a>','',tail2,flags=re.S);rest=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',rest))).strip()
    assert rest==m.group(0),rest[:200]
    head=c[:st];opn=len(re.findall(r'<div\b',head));cls=len(re.findall(r'</div>',head))
    one=len(links)==1
    box=('<div style="background:#fff8e1;border-radius:8px;padding:10px 14px;margin:16px 0 0;">'
         '<p style="margin:0 0 6px;color:#cc0000;font-weight:700;">'+('Δείτε και το προηγούμενο θέμα της σειράς:' if one else 'Δείτε και τα προηγούμενα θέματα της σειράς:')+'</p>'
         '<p style="margin:0;line-height:2;">'+' · '.join(links)+'</p></div>')
    return head.rstrip()+'</div>'*max(0,opn-cls)+'\n'+box+'\n</article>'+tail[end+len('</article>'):]
