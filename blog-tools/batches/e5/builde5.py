"""e5: Εξισώσεις 2011–2012. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={3:'Εμπορικό βιβλίο (E. J. Barbeau, «Pell\'s Equation», Springer) σε αρχείο Google Docs χωρίς άδεια',
 8:'Κύριο περιεχόμενο: PDF στο karydis.ionio.gr — ο ιστότοπος δίνει 503 — δεν επαληθεύεται',
 12:'Η ανάρτηση αναγγέλλει την εισήγηση «Περί εξισώσεων» αλλά δεν περιέχει ούτε συνδέει το κείμενό της — κενό περιεχόμενο',
 17:'Κύριος σύνδεσμος (freewebs.com, equation solver): η υπηρεσία Webs.com έχει κλείσει',
 18:'Οι πέντε εργασίες σε Google Docs/Drive ζητούν σύνδεση (401) — δεν είναι προσβάσιμες'}
DRAFT={}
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
exec(open('/tmp/claude-0/s/031302909318/scratchpad/_khtml.py').read())
exec(open('/tmp/claude-0/s/031302909318/scratchpad/_imgtex.py').read())
TY={9:[(re.compile(r'<img[^>]*src="http://www\.mathematica\.gr/forum/download/file\.php\?id=22428"[^>]*/?>'),'')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    f=(lambda c,f=f:re.sub(r'(\\mathrm\{(?:ημ|συν|εφ|σφ)\})\\,(\^)',r'\1\2',f(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
H='\\frac{1}{\\frac1x+\\frac12}'
PRE={10:IMGTEX(['\\frac{1}{\\dfrac{1}{'+H+'+'+H+'}+\\dfrac{1}{'+H+'+'+H+'}}=\\frac{x}{36}',None]),
 11:IMGTEX(['\\left(\\sqrt{x}\\right)^{\\sqrt[3]{x}}=\\left(\\sqrt[3]{x}\\right)^{\\sqrt{x}}',None]),
 13:IMGTEX(['ax^2+bx+c=0','x=\\frac{-b+\\sqrt{b^2-4ac}}{2a}\\quad\\text{και}\\quad x=\\frac{-b-\\sqrt{b^2-4ac}}{2a}',
  '\\begin{aligned}\\frac{-b+\\sqrt{b^2-4ac}}{2a}&=\\frac{-b+\\sqrt{b^2-4ac}}{2a}\\cdot\\frac{-b-\\sqrt{b^2-4ac}}{-b-\\sqrt{b^2-4ac}}\\\\&=\\frac{b^2-(b^2-4ac)}{2a\\left(-b-\\sqrt{b^2-4ac}\\right)}\\\\&=\\frac{4ac}{2a\\left(-b-\\sqrt{b^2-4ac}\\right)}\\\\&=\\frac{2c}{-b-\\sqrt{b^2-4ac}}\\end{aligned}'])}
PRE={k:_comp(PRE.get(k)) for k in range(20)}

def mathfix(c):
    def fx(m):
        s=m.group(0)
        s=s.replace('&nbsp;',' ')
        s=re.sub(r'(?<!mathrm\{)(?<![\\A-Za-wyz])(στεμ|τεμ|ημ|συν|εφ|σφ)(\^\{?-?[0-9]+\}?)?\s*',lambda m:'\\mathrm{'+m.group(1)+'}'+(m.group(2) or '')+'\\,',s)
        s=s.replace('χ','x').replace('ψ','y').replace('+οο','+\\infty')
        s=s.replace('—','-').replace('–','-');s=re.sub(r'(?<!\\)ln\s*','\\\\ln ',s);s=re.sub(r'(?<!\\)cos\s*','\\\\cos ',s);s=re.sub(r'(?<!\\)sin\s*','\\\\sin ',s);s=re.sub(r'(?<!\\)log_',r'\\log_',s);s=re.sub(r'(?<!\\)log(?!_)\s*','\\\\ln ',s)
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*\$|\s*\\rightarrow|\s*,|\s*\)|\s*\.)', r'\\mathbb{R}',s)
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*→)', r'\\mathbb{R}',s)
        if s=='$R$': s='$\\mathbb{R}$'
        return s
    return re.sub(r'\$[^$<]{1,300}\$',fx,c)
TITLE={0: '🔢 Θεωρία Αριθμών: pⁿ = qᵐ ± 1 με πρώτους p, q (Putnam 1976)', 1: '🔢 Θεωρία Αριθμών: η m² + 3mn − 2n² = 122 δεν έχει ακέραιες λύσεις', 2: '🔢 Νέο παγκόσμιο ρεκόρ στη θεωρία αριθμών: η έκτη λύση της τ(p) ≡ 0 (mod p)', 4: '🧮 Β΄ Γυμνασίου: εξισώσεις α΄ βαθμού, οι ασκήσεις του σχολικού βιβλίου', 5: '🧮 Άλγεβρα: η x⁵ − px − 1 = 0 με δύο ακέραιες ρίζες (Ισπανία)', 6: '🧮 Άλγεβρα: πόσες πραγματικές ρίζες έχει η 2x⁸ + 18x⁶ − 64x³ + 81 = 0;', 7: '🧮 Άλγεβρα: 1/x² + 1/(4 − √3x)² = 1 (Αρμενία 1999)', 9: '🧮 Άρρητες εξισώσεις: ποιος είναι ο σωστός τρόπος επίλυσής τους;', 10: '🧮 Άλγεβρα: μια πολυσύνθετη εξίσωση με κλάσματα (Purple Comet 2005)', 11: '🧮 Άλγεβρα: η ριζική εξίσωση (√x)^∛x = (∛x)^√x', 13: '🧮 Άλγεβρα: δύο μορφές για τις ρίζες του τριωνύμου', 14: 'Ημίτονο και συνημίτονο τέσσερις φορές: μια εξίσωση', 15: 'Ρίζες πολυωνύμων τέταρτου και έκτου βαθμού', 16: 'Παραμετρική καμπύλη x = sin(2t), y = cos(3t)', 19: 'Διοφαντική εξίσωση ax + by = μκδ(a, b) (βίντεο)'}
D={0: 'Να βρεθούν οι λύσεις της εξίσωσης pⁿ = qᵐ ± 1, όπου p, q πρώτοι αριθμοί και m, n ≥ 2. Από τον 37ο διαγωνισμό Putnam (1976).', 1: 'Να αποδειχθεί ότι η εξίσωση m² + 3mn − 2n² = 122 δεν έχει ακέραιες λύσεις. Από τον 14ο διαγωνισμό Putnam (1954).', 2: 'Το 2010 οι Νίκος Λυγερός και Olivier Rozier βρήκαν την έκτη γνωστή λύση της ισοδυναμίας τ(p) ≡ 0 (mod p) για τη συνάρτηση τ του Ramanujan.', 4: 'Οι ασκήσεις του σχολικού βιβλίου της Β΄ Γυμνασίου στις εξισώσεις α΄ βαθμού: έλεγχος λύσης, κλασματικές εξισώσεις και προβλήματα.', 5: 'Να βρεθεί ο p ώστε η x⁵ − px − 1 = 0 να έχει δύο ακέραιες ρίζες που είναι ρίζες και της x² − ax + b = 0. Ισπανική Ολυμπιάδα.', 6: 'Πόσες πραγματικές ρίζες έχει η εξίσωση 2x⁸ + 18x⁶ − 64x³ + 81 = 0; Από τον 59ο Πανελλήνιο Διαγωνισμό «Ο Θαλής» (1998).', 7: 'Να λυθεί η εξίσωση 1/x² + 1/(4 − √3x)² = 1. Από τον διαγωνισμό επιλογής της Αρμενίας για την IMO 1999.', 9: 'Βάζουμε όλους τους περιορισμούς και προχωράμε με ισοδυναμίες ή λύνουμε με συνεπαγωγές και κάνουμε επαλήθευση; Με αποσπάσματα από κλασικά βιβλία.', 10: 'Να λυθεί η εξίσωση με εμφωλευμένα κλάσματα των 1/x + 1/2, που ισούται με x/36. Από το USA Purple Comet 2005.', 11: 'Να λυθεί η εξίσωση (√x)^(∛x) = (∛x)^(√x), όπου οι ρίζες εμφανίζονται και στη βάση και στον εκθέτη.', 13: 'Οι ρίζες της ax² + bx + c = 0 με τον γνωστό τύπο και μια ισοδύναμη μορφή, 2c/(−b ∓ √(b² − 4ac)), με ρητοποίηση.', 14: 'Να λυθεί η εξίσωση cos(cos(cos(cos x))) = sin(sin(sin(sin x))). Ρωσική Ολυμπιάδα 1994, με υπόδειξη και απάντηση.', 15: 'Αν α, β, γ, δ είναι οι ρίζες της x⁴ − x³ + x + 1 = 0, να αποδειχθεί ότι το 1/α + 1/β είναι ρίζα της x⁶ + 3x⁵ + 3x⁴ + x³ − 5x² − 5x − 2 = 0.', 16: 'Η παραμετρική καμπύλη x = sin(2t), y = cos(3t): δύο περιοδικές συντεταγμένες με διαφορετικές συχνότητες δίνουν μια κλειστή καμπύλη.', 19: 'Βίντεο για τη γραμμική διοφαντική εξίσωση ax + by = μκδ(a, b) και τις ακέραιες λύσεις της, από τη Θεωρία Αριθμών.'}

BLK=re.compile(r'<div[^>]*>\s*(?:<a [^>]*>)?\s*<img[^>]*>\s*(?:</a>)?\s*</div>')
UMI={cp:chr(ord('a')+cp-0x1D44E) for cp in range(0x1D44E,0x1D468)}|{0x1D455:'h'}|{cp:chr(ord('A')+cp-0x1D434) for cp in range(0x1D434,0x1D44E)}|{0x1D6ED:'M',0x1D6E2:'A'}|{cp:chr(ord('0')+cp-0x1D7CE) for cp in range(0x1D7CE,0x1D7D8)}|{cp:chr(ord('a')+cp-0x1D482) for cp in range(0x1D482,0x1D49C)}|{cp:chr(ord('A')+cp-0x1D468) for cp in range(0x1D468,0x1D482)}|{cp:chr(ord('a')+cp-0x1D41A) for cp in range(0x1D41A,0x1D434)}
out={};SZ={}
for k,p in enumerate(ids):
    if k in SKIP: continue
    j=json.load(open(p+'.json'));c=KX(j['content'])
    for o,n in GL: c=c.replace(o,n)
    for o,n in TY.get(k,[]):
        if isinstance(o,str): assert o in c,(k,o);c=c.replace(o,n)
        else: assert o.search(c),(k,o.pattern[:60]);c=o.sub(lambda m,n=n:n.replace('\\1',m.group(1) if m.lastindex else ''),c)
    if k in PRE: c=PRE[k](c)
    if k in LATK: c=latfix(c)
    if k in FIMG:
        bl=BLK.findall(c)
        for i,n in sorted(FIMG[k].items(),reverse=True): c=c.replace(bl[i],n,1)
    c=re.sub(r'(src="https://blogger\.googleusercontent\.com/img/a/[^"=]+)=w\d+-h\d+"',r'\1=s1600"',c)
    c=re.sub(r'(src="https://blogger\.googleusercontent\.com/img/a/[^"=]+)=s\d+"',r'\1=s1600"',c)
    c=c.translate(UMI)
    if k in FULL:
        art=re.match(r'<article[^>]*>',c).group(0)
        c=art+'\n'+FULL[k](c)+'\n</article>'
    c=mathfix(c)
    c=re.sub(r'<div class="separator" style="clear: both; text-align: (justify|left);">',r'<div style="text-align: \1;">',c)
    if k in VID:
        en,gr=VID[k];assert en in c,k;c=re.sub(r'(<div[^>]*>)(?:<span[^>]*>)?'+re.escape(en)+r'(?:</span>)?</div>',lambda m:P0(gr),c)
        assert gr in c,k
    if k in ST:
        _m=BLK.search(c)
        if '#cc0000' in c[:800] and _m and len(re.sub(r'<[^>]+>|&nbsp;|\s','',c[:_m.start()]))<80:
            i=_m.start();c=c[:i]+ST[k]+c[i:]
        else: c=re.sub(r'(<article[^>]*>\n?)',lambda m:m.group(1)+ST[k],c,count=1)
    desc=D[k];assert 60<=len(desc)<=180,(k,len(desc));assert 'blog' not in desc.lower()
    c=re.sub(r'<div class="eis-meta"[^>]*></div>','',c);c=c.replace('µ','μ')
    c=re.sub(r'(href="https://www\.facebook\.com/[^"?]*)\?[^"]*"',r'\1"',c)
    c=re.sub(r'(href="[^"]*?)[?&]fbclid=[^"]*"',r'\1"',c)
    au=light.audit(c)
    if au['weakalt']: c=light.set_alts(c,{i:(desc if len(desc)<=150 else desc[:desc.rfind(' ',0,150)].rstrip(',;:')) for i in au['weakalt']})
    c=re.sub(r'alt="[^"]*\$[^"]*"',lambda m:'alt="'+html.escape(desc[:150],quote=True)+'"',c)
    c=re.sub(r'alt="[^"Α-Ωα-ωά-ώ]{12,}"',lambda m:'alt="'+html.escape(desc[:150],quote=True)+'"',c)
    c=c.rstrip()+'\n'+f'<div class="eis-meta" data-desc="{html.escape(desc,quote=True)}" style="display:none"></div>'
    assert not light.audit(c)['weakalt'],k
    c=re.sub(r'(<div[^>]*>)(?:\s|&nbsp;|<br\s*/?>)+(<div style="(?:text-align:center;margin:18px 0 0;|margin:18px auto;max-width:760px;)"><iframe)',r'\1\2',c)
    c=re.sub(r'<div class="separator" style="([^"]*)">(\s*<div style="(?:text-align:center;margin:18px 0 0;|margin:18px auto;max-width:760px;)"><iframe)',r'<div style="\1">\2',c)
    c=re.sub(r'<p style="text-align:center;margin:18px 0 28px;">(<a href="[^"]+" rel="noopener" target="_blank" style="[^"]*">📄 Άνοιγμα του αρχείου σε νέα καρτέλα</a>)</p>',r'<div style="text-align:center !important;margin:18px 0 28px;">\1</div>',c)
    c=c.replace('<div style="text-align:center !important;margin:18px 0 28px;">','<div style="text-align:center !important;margin:8px 0 4px;">').replace('style="border:1px solid #cfd8dc;border-radius:10px;max-width:100%;"','style="border:1px solid #cfd8dc;border-radius:10px;max-width:100%;display:block;margin:0 auto;"')
    c=re.sub(r'&amp;fbclid=[^"]*"','"',c)
    c=re.sub(r'(📄 Άνοιγμα του αρχείου σε νέα καρτέλα</a></div>)(<span><!--more--></span>|<!--more-->)?(?:\s|&nbsp;|<br\s*/?>)+(?=<)',lambda m:m.group(1)+(m.group(2) or '')+'\n',c)
    c=re.sub(r'(📄 Άνοιγμα του αρχείου σε νέα καρτέλα</a></div>(?:\s*</div>)*\s*<div[^>]*>)(?:&nbsp;|\s)+',r'\1',c)
    c,cp,lg=imgsize.fix(c);SZ[k]=(cp,lg);c=imgsize.leadclean(c);c=afix(c)
    if '<img' not in c:
        import userimg;ub,un=userimg.pick();m0=re.match(r'\s*<article[^>]*>\n?',c);c=c[:m0.end()]+ub+c[m0.end():]
    t=TITLE.get(k,j['title'].strip());assert len(t)<=100,(k,len(t));assert not re.match(r'^\W*[a-zA-Z]\b',t),(k,t)
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
