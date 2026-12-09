"""Ελαφριά μορφοποίηση: τίτλος, meta περιγραφή, alt, καθάρισμα κειμένου. Χωρίς λύση/υπόδειξη."""
import re,html
WRAP='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
OK_HOSTS=('eisatopon','drive.google.com','sites.google.com','portify.gr','blogger.googleusercontent','bp.blogspot','chatgpt.com','chat.openai.com','claude.ai')
TRUSTED=('wikipedia.org','batmath.it','nsta.org','ratherthanpaper.com','walter-fendt.de','fr-sin.gr','sangaku-journal.com','tuwien.ac.at','thomasjohnbaird.wordpress.com','dgrozev.wordpress.com','azimpremjiuniversity.edu.in','theoremoftheday.org','awesomemath.org','gensu.co.jp','ssmrmh.ro','josmfs.net','mysch.gr','ubc.ca','cimat.mx','wikimedia.org','wolfram.com','ams.org','maa.org','cms.math.ca','arxiv.org','jstor.org','mathematica.gr','hms.gr',
 'imo-official.org','amnh.org','nasa.gov','sciencedirect.com','nih.gov','quantamagazine.org','cut-the-knot.org','artofproblemsolving.com',
 'oeis.org','st-andrews.ac.uk','nature.com','springer.com','britannica.com','geogebra.org','futilitycloset.com','visitmath.eu','ukmt.org.uk',
 'plus.maths.org','nrich.maths.org','maths.org','scientificamerican.com','newscientist.com','theguardian.com','nytimes.com','bbc.co.uk','bbc.com',
 'youtube.com','youtu.be','ted.com','numberphile.com','cambridge.org','oup.com','wiley.com','tandfonline.com','sciencemag.org','science.org',
 'cmi.ac.in','claymath.org','mathunion.org','simonsfoundation.org','ias.edu','ekt.gr','uoa.gr','auth.gr','ntua.gr','uoc.gr','upatras.gr','minedu.gov.gr','iep.edu.gr',
 'sch.gr','archive.org','gutenberg.org','khanacademy.org','brilliant.org','desmos.com','mathsisfun.com','mathigon.org','smithsonianmag.com','phys.org','sciencedaily.com','eso.org','esa.int',
 'igo-official.com','franknielsen.github.io','zoom.us','forth.gr','doi.org','squaring.net','smb.museum','ietf.org','matematiksel.org','digitalschool.gov.gr','mathpages.com','graemewilkin.github.io','tungsteno.io','jans.com','sciencenotes.org','smorescience.com','komal.hu','proofwiki.org','ctanujit.org','bayernport.com','parmenides52.blogspot.com','mathwithbaddrawings.com','uq.edu.au','spring-of-mathematics.tumblr.com','dynamicmathematicslearning.com','digitash.com','thalesandfriends.org','walser-h-m.ch','app.box.com','blog.zacharyabel.com','www.math.mun.ca','www.euclideanspace.com','oefe.keystone.gr','mathafou.free.fr','cgm.cs.mcgill.ca','ecx.images-amazon.com','www.drking.org.uk','mathworld.wolfram.com','nrich.maths.org','dropbox.com','users.sch.gr','omathimatikos.gr','gogeometry.com','commonmaths.weebly.com','web.archive.org','archive.org','video.twimg.com','myria.math.aegean.gr','latex.artofproblemsolving.com','keimenaantikeimena.blogspot.com','web.evanchen.cc','uoa.gr','nikkei-science.com','scribd.com','askisopolis.gr','usu.ac.id','irmo.ie','drive.google.com','docs.google.com','bakouros.gr','univie.ac.at','ias.ac.in','malinc.se','lecturesbureau.gr','archimedes-lab.org','schools.patakis.gr','steiner-circumellipse.jimdofree.com','isinj.com','issuu.com','zuj.edu.jo','3blue1brown.com','ijgeometry.com','aalto.fi','deepmind.google','mi.sanu.ac.rs','obaricentrodamente.com')
def trusted(u):
    h=u.split('/')[2].lower().split(':')[0]
    return any(h==t or h.endswith('.'+t) for t in TRUSTED) or h.endswith(('.edu','.gov','.ac.uk','.edu.gr'))
def _clean_html(h):
    def unlink(m):
        u,t=m.group(1),m.group(2)
        if any(o in u for o in OK_HOSTS): return m.group(0)
        if trusted(u):
            a=re.sub(r'\s(target|rel)="[^"]*"','',m.group(0).split('>',1)[0])
            return a+' target="_blank" rel="nofollow noopener">'+t+'</a>'
        host=re.sub(r'^www\.','',u.split('/')[2])
        if '<img' in t and ('twimg' in host or re.search(r'\.(jpe?g|png|gif|webp)(\?|$)',u,re.I)): return t
        if '<img' in t: return t+'<br/><span style="font-size:14px;">Πηγή: '+host+'</span>'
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
    h=re.sub(r'\s*\[citation:\s*\d+(?:\s*,\s*\d+)*\]','',h)
    h=re.sub(r'[ \t]{2,}',' ',h)
    return h
def _katex(h):
    if 'class="katex' not in h: return h
    from bs4 import BeautifulSoup
    soup=BeautifulSoup(h,'html.parser')
    for k in soup.select('span.katex'):
        a=k.find('annotation',attrs={'encoding':'application/x-tex'})
        if a: k.replace_with('\\('+a.get_text()+'\\)')
    for k in soup.select('span.katex-mathml'):
        a=k.find('annotation',attrs={'encoding':'application/x-tex'})
        if not a: continue
        m=k.find('math'); disp=m is not None and m.get('display')=='block'
        k.replace_with(('\\[' if disp else '\\(')+a.get_text()+('\\]' if disp else '\\)'))
    return str(soup)
def clean(c):
    c=_katex(c)
    c=re.sub(r'<img[^>]*abs(?:-\d+)?\.twimg\.com/emoji[^>]*>',lambda m:(re.search(r'alt="([^"]*)"',m.group(0)) or [None,''])[1],c)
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
        ext=[h for h in re.findall(r'<a\b[^>]*href="(https?://[^"]+)"',c) if not any(o in h for o in OK_HOSTS) and not trusted(h)],nbsp=c.count('&nbsp;'),blog='blog' in re.sub(r'(src|href)="[^"]*"|<!--.*?-->','',c,flags=re.S).lower())
