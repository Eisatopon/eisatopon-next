"""Ελαφριά μορφοποίηση: τίτλος, meta περιγραφή, alt, καθάρισμα κειμένου. Χωρίς λύση/υπόδειξη."""
import re,html
WRAP='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
OK_HOSTS=('eisatopon','blogger.googleusercontent','bp.blogspot','chatgpt.com','claude.ai')
def _clean_html(h):
    def unlink(m):
        u,t=m.group(1),m.group(2)
        if any(o in u for o in OK_HOSTS): return m.group(0)
        host=re.sub(r'^www\.','',u.split('/')[2])
        if re.sub(r'<[^>]+>|\s','',t).lower() in ('πηγή','πηγη','εδώ','εδω','link','here','σύνδεσμος',''): return 'Πηγή: '+host
        return t
    h=re.sub(r'<a\b[^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>',unlink,h,flags=re.S)
    h=re.sub(r'\s(dir="ltr"|trbidi="on"|imageanchor="1")','',h)
    h=re.sub(r'&nbsp;(?=\s*(<|$))','',h); h=h.replace('&nbsp;',' ')
    h=re.sub(r'<div style="text-align:\s*justify;?">','<div style="text-align:left;">',h)
    h=re.sub(r'<span style="text-align:\s*center;?">\s*</span>','',h)
    for _ in range(3):
        h=re.sub(r'<(div|span|p)(\s[^>]*)?>\s*(<br\s*/?>)?\s*</\1>','',h)
    h=re.sub(r'(<br\s*/?>\s*){3,}','<br/><br/>',h)
    h=re.sub(r'[ \t]{2,}',' ',h)
    return h
def clean(c):
    c=re.sub(r'<div class="eis-meta"[^>]*></div>','',c)
    parts=re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<iframe\b.*?</iframe>)',c,flags=re.S|re.I)
    return ''.join(p if i%2 else _clean_html(p) for i,p in enumerate(parts)).strip()
def set_alts(c,alts):
    """alts: dict index->κείμενο· τα υπόλοιπα μένουν."""
    k=[-1]
    def f(m):
        k[0]+=1;tag=m.group(0)
        if k[0] in alts:
            a=html.escape(alts[k[0]],quote=True)
            tag=re.sub(r'\salt="[^"]*"','',tag); tag=tag.replace('<img','<img alt="%s"'%a,1)
        return tag
    return re.sub(r'<img\b[^>]*>',f,c)
def build(content,title,desc,alts=None):
    assert 10<len(title)<=110,(title,len(title)); assert 60<len(desc)<=180,(len(desc),desc)
    assert 'blog' not in (title+desc).lower()
    c=clean(content)
    if alts: c=set_alts(c,alts)
    if not c.startswith('<article'): c=WRAP+'\n'+c+'\n</article>'
    return c+'\n'+f'<div class="eis-meta" data-desc="{html.escape(desc,quote=True)}" style="display:none"></div>'
def audit(c):
    imgs=re.findall(r'<img[^>]*>',c)
    return dict(weakalt=[i for i,t in enumerate(imgs) if not re.search(r'alt="[^"]{25,}"',t)],
        ext=[h for h in re.findall(r'href="(https?://[^"]+)"',c) if not any(o in h for o in OK_HOSTS)],nbsp=c.count('&nbsp;'),blog='blog' in re.sub(r'(src|href)="[^"]*"','',c).lower())
