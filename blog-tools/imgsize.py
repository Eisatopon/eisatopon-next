"""imgsize.py: καθαρές εικόνες (αρχικό αρχείο /s1600/) και πλάτος ανάλογο του κειμένου.
Όρια: κείμενο <300 χαρ. → 450px, <1000 → 600px, αλλιώς 800px· ποτέ πάνω από το αρχικό πλάτος."""
import re,html,io,urllib.request
from PIL import Image
_W={}
NB=re.compile(r'(<(?:p|div)\b[^>]*>)\s*(?:&nbsp;\s*)+(?=(?:<a\b[^>]*>\s*)?<img\b[^>]*display:\s*block)')
def textlen(c):
    t=re.sub(r'<span class="katex-mathml">.*?</span>','',c,flags=re.S)
    t=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',t,flags=re.S|re.I);t=re.sub(r'<!--.*?-->',' ',t,flags=re.S)
    t=re.sub(r'<div class="eis-meta"[^>]*></div>','',t)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t));return len(re.sub(r'\s+',' ',t).strip())
def cap(n): return 450 if n<300 else 600 if n<1000 else 800
def realw(u):
    if u not in _W:
        try:
            im=Image.open(io.BytesIO(urllib.request.urlopen(u,timeout=40).read()));_W[u]=im.size[0]
        except Exception: _W[u]=None
    return _W[u]
def fix(c):
    cp=cap(textlen(c));log=[]
    def one(m):
        tag=m.group(0)
        sm=re.search(r'src="(https://(?:blogger\.googleusercontent\.com|\d\.bp\.blogspot\.com)[^"]+)"',tag)
        if not sm or 'inline-block' in tag: return tag
        u=sm.group(1);nu=re.sub(r'/(?:s\d{1,3}|s1[0-5]\d\d|w\d+-h\d+[^/]*)/','/s1600/',u)
        ow=re.search(r'data-original-width="(\d+)"',tag)
        w0=realw(nu)
        if w0 is None or w0<60: return tag
        w=min(w0,cp)
        tag=tag.replace(u,nu)
        tag=re.sub(r'\s(?:width|height)="\d+"','',tag)
        st=re.search(r'style="([^"]*)"',tag)
        if st:
            s=st.group(1)
            s=re.sub(r'(^|;)\s*width:\s*[^;]*','',s);s=re.sub(r'(^|;)\s*height:\s*[^;]*','',s);s=re.sub(r'(^|;)\s*max-width:\s*[^;]*','',s)
            s=s.strip(';').strip()
            s=(s+';' if s else '')+f'height:auto;width:{w}px;max-width:100%;'
            tag=tag.replace(st.group(0),f'style="{s}"',1)
        else:
            tag=tag.replace('<img',f'<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:{w}px;max-width:100%;"',1)
        log.append((w0,w));return tag
    c=re.sub(r'<img\b[^>]*>',one,c)
    c=NB.sub(r'\1',c)
    return c,cp,log

EMPTY=re.compile(r'<(div|p|span|b)\b[^>]*>(?:\s|&nbsp;|<br\s*/?>)*</\1>')
def leadclean(c):
    """Αφαιρεί κενά στοιχεία (<div><br/></div>, <p>&nbsp;</p> κ.λπ.) πριν από το πρώτο πραγματικό περιεχόμενο."""
    m=re.search(r'<img\b|<iframe\b|[^\s<>&;]{2,}(?![^<]*>)',re.sub(r'<article[^>]*>','',c,1))
    # όριο: θέση πρώτου περιεχομένου στο αρχικό
    lim=None
    for mm in re.finditer(r'<img\b|<iframe\b|>([^<]*[^\s<&;][^<]*)<',c):
        if mm.group(0).startswith('<'): lim=mm.start();break
        t=re.sub(r'&nbsp;|\s','',mm.group(1) or '')
        if t: lim=mm.start();break
    if lim is None: return c
    head,tail=c[:lim],c[lim:]
    prev=None
    while prev!=head:
        prev=head;head=EMPTY.sub('',head)
    head=re.sub(r'(<article[^>]*>)\s*(?:<br\s*/?>\s*)+',r'\1',head)
    return head+tail
