"""mo14: Μαθηματικές Ολυμπιάδες 2010–1/2011 (σειρά IMO 1959–1992)."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={21: 'Διπλότυπο της mo14#22 (ίδιο κείμενο για την 11η IMO 1969)'}
DRAFT={19: 'IMO 1972: οι βαθμολογίες ανά πρόβλημα της Ρουμανίας και της Πολωνίας δεν δίνουν τα επίσημα σύνολα· το imo-official δεν έχει στοιχεία ανά πρόβλημα, οπότε τα λάθος κελιά δεν εντοπίζονται', 20: 'IMO 1971: ο πίνακας «βαθμολογία σε κάθε πρόβλημα» είναι αντίγραφο του πίνακα συνόλων, με λάθη (Πολωνία 119 όχι 118, Ρουμανία 5η όχι 6η)'}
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
import sys as _s;_s.path.insert(0,'/tmp/claude-0/s/436192197584/scratchpad');from katex2tex import convert as KX
PREKX={}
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
exec(open('/tmp/claude-0/s/436192197584/scratchpad/_khtml.py').read())
import json as _j
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo14_ty.json')).items()}
TY={}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(KHTML(DD2(DSTRIP(c))))) if f else (lambda c:KHTML(DD2(DSTRIP(c))))
    f=(lambda c,f=f:re.sub(r'(\\mathrm\{(?:ημ|συν|εφ|σφ)\})\\,(\^)',r'\1\2',f(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={}
PRE={k:_comp(PRE.get(k)) for k in range(50)}


def _mkpre(L):
    def f(c,L=L):
        for o,n in L:
            assert c.count(o)==1,o[:60]; c=c.replace(o,n)
        return c
    return f
for _k,_L in _PRE.items(): PREKX[_k]=_mkpre(_L)

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo14_img.json')).items()}
def _mkimg(st):
    def f(c,st=st):
        m=re.search(r'<img[^>]*>(?:\s*</a>)?\s*</div>',c) or re.search(r'<img[^>]*>(?:\s*</a>)?',c)
        assert m
        return c[:m.end()]+'\n<p style="text-align:center;">'+st+'</p>\n'+c[m.end():]
    return f
for _k,_s in _IMG.items():
    _f5=_mkimg(_s); _g5=PREKX.get(_k)
    PREKX[_k]=(lambda c,_f=_f5,_h=_g5: _f(_h(c) if _h else c))

def mathfix(c):
    def fx(m):
        s=m.group(0)
        s=s.replace('&nbsp;',' ')
        s=re.sub(r'(?<!mathrm\{)(?<![\\A-Za-wyz])(στεμ|τεμ|ημ|συν|εφ|σφ)(\^\{?-?[0-9]+\}?)?\s*',lambda m:'\\mathrm{'+m.group(1)+'}'+(m.group(2) or '')+'\\,',s)
        s=s.replace('χ','x').replace('ψ','y').replace('+οο','+\\infty')
        s=s.replace('—','-').replace('–','-');s=re.sub(r'(?<!\\)ln\s*','\\\\ln ',s);s=re.sub(r'(?<!\\)cos\s*','\\\\cos ',s);s=re.sub(r'(?<!\\)sin\s*','\\\\sin ',s);s=re.sub(r'(?<!\\)log_',r'\\log_',s);s=re.sub(r'(?<!\\)log(?!_)\s*','\\\\ln ',s)
        s=re.sub(r'(?<!\\mathbb )(?:(?<=\\in )|(?<=\\in)|(?<=∈)|(?<=∈ )|(?<=: )|(?<=:)|(?<=\\rightarrow )|(?<=\\rightarrow)|(?<=→)|(?<=→ ))R(?=\s*\$|\s*\\rightarrow|\s*,|\s*\)|\s*\.)', r'\\mathbb{R}',s)
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*→)', r'\\mathbb{R}',s)
        if s=='$R$' and re.search(r'(στο|στον|του|το|σε όλο το|on|over|in|σύνολο|υποσύνολο του|από το|πραγματικών αριθμών|τιμές του)(\s|&nbsp;|<span>)*$',m.string[max(0,m.start()-40):m.start()]): s='$\\mathbb{R}$'
        return s
    return re.sub(r'\$[^$<]{1,300}\$',fx,c)
TITLE={0: '🏅 Διαγωνισμοί: 33η IMO 1992', 1: '🏅 Διαγωνισμοί: 32η IMO 1991', 2: '🏅 Διαγωνισμοί: 31η IMO 1990', 3: '🏅 Διαγωνισμοί: 30η IMO 1989', 4: '🏅 Διαγωνισμοί: 29η IMO 1988', 5: '🏅 Διαγωνισμοί: 28η IMO 1987', 6: '🏅 Διαγωνισμοί: 27η IMO 1986', 7: '🏅 Διαγωνισμοί: 26η IMO 1985', 8: '🏅 Διαγωνισμοί: 25η IMO 1984', 9: '🇬🇷 24η Διεθνής Μαθηματική Ολυμπιάδα 1983 στο Παρίσι — Η ελληνική συμμετοχή και τα αποτελέσματα', 10: '🏅 Διαγωνισμοί: 23η IMO 1982', 11: '🏅 Διαγωνισμοί: 22η IMO 1981', 12: '21η Διεθνής Μαθηματική Ολυμπιάδα 1979', 13: '20η Διεθνής Μαθηματική Ολυμπιάδα 1978', 14: '19η Διεθνής Μαθηματική Ολυμπιάδα 1977', 15: '🏅 18η Διεθνής Μαθηματική Ολυμπιάδα 1976 — Αποτελέσματα, μετάλλια και ελληνική συμμετοχή', 16: '17η Διεθνής Μαθηματική Ολυμπιάδα 1975', 17: '16η Διεθνής Μαθηματική Ολυμπιάδα 1974', 18: '15η Διεθνής Μαθηματική Ολυμπιάδα 1973', 22: '11η Διεθνής Μαθηματική Ολυμπιάδα 1969', 23: '10η Διεθνής Μαθηματική Ολυμπιάδα 1968', 24: '9η Διεθνής Μαθηματική Ολυμπιάδα 1967', 25: '8η Διεθνής Μαθηματική Ολυμπιάδα 1966', 26: '7η Διεθνής Μαθηματική Ολυμπιάδα 1965', 27: '6η Διεθνής Μαθηματική Ολυμπιάδα 1964', 28: '5η Διεθνής Μαθηματική Ολυμπιάδα 1963', 29: '4η Διεθνής Μαθηματική Ολυμπιάδα 1962', 30: '3η Διεθνής Μαθηματική Ολυμπιάδα 1961', 31: '2η Διεθνής Μαθηματική Ολυμπιάδα 1960', 32: '1η Διεθνής Μαθηματική Ολυμπιάδα 1959', 33: '🏅 Τρεις φορές 42/42: Ο Ρουμάνος Ciprian Manolescu (24 – 12 - 1978) κατέχει ένα μοναδικό ρεκόρ', 34: 'Romanian Mathematical Competitions (RMC) 2006: προβλήματα και λύσεις'}
D={0: 'Η 33η IMO 1992 στη Μόσχα: γενικά στοιχεία, μετάλλια, βαθμολογίες των κορυφαίων χωρών και αναλυτικά αποτελέσματα της ελληνικής ομάδας.', 1: 'Η 32η IMO 1991 στη Σιγκτούνα της Σουηδίας: στοιχεία, όρια μεταλλίων, οι 10 πρώτες χώρες και οι επιδόσεις των Ελλήνων μαθητών.', 2: 'Η 31η IMO 1990 στο Πεκίνο: όρια μεταλλίων, κατάταξη των 10 πρώτων χωρών και η βαθμολογία κάθε μέλους της ελληνικής ομάδας.', 3: 'Η 30η IMO 1989 στο Μπραουνσβάιχ: η ελληνική ομάδα με ένα αργυρό και τρία χάλκινα μετάλλια, 20ή θέση και αναλυτικοί πίνακες.', 4: 'Η 29η IMO 1988 στην Καμπέρα: γενικά στοιχεία, νέες χώρες, οι 10 πρώτες ομάδες και η βαθμολογία των Ελλήνων ανά πρόβλημα.', 5: 'Η 28η IMO 1987 στην Αβάνα: τέσσερα χάλκινα μετάλλια για την Ελλάδα, όρια μεταλλίων και βαθμολογίες των κορυφαίων χωρών.', 6: 'Η 27η IMO 1986 στη Βαρσοβία: όρια μεταλλίων, οι 10 πρώτες χώρες και αναλυτικά αποτελέσματα της ελληνικής ομάδας με δύο χάλκινα.', 7: 'Η 26η IMO 1985 στη Φινλανδία: ένα αργυρό και ένα χάλκινο για την Ελλάδα, κατάταξη χωρών και βαθμολογίες ανά πρόβλημα.', 8: 'Η 25η IMO 1984 στην Πράγα: γενικά στοιχεία, οι 10 πρώτες χώρες και η ελληνική ομάδα με το αργυρό μετάλλιο του Α. Μελά.', 9: 'Η 24η IMO 1983 στο Παρίσι: όρια μεταλλίων, μετάλλια των 10 πρώτων χωρών και η 17η θέση της Ελλάδας με τρία χάλκινα.', 10: 'Η 23η IMO 1982 στη Βουδαπέστη με ομάδες τεσσάρων μαθητών: όρια μεταλλίων, κορυφαίες χώρες και η επίδοση της Ελλάδας.', 11: 'Η 22η IMO 1981 στην Ουάσινγκτον: στοιχεία της διοργάνωσης, οι 10 πρώτες ομάδες και η βαθμολογία της Ελλάδας ανά πρόβλημα.', 12: 'Η 21η Διεθνής Μαθηματική Ολυμπιάδα 1979 στο Λονδίνο: όρια μεταλλίων, οι 10 πρώτες χώρες και η επίδοση της Ελλάδας.', 13: 'Η 20ή Διεθνής Μαθηματική Ολυμπιάδα 1978 στο Βουκουρέστι, χωρίς ελληνική συμμετοχή: όρια μεταλλίων και οι 8 πρώτες χώρες.', 14: 'Η 19η Διεθνής Μαθηματική Ολυμπιάδα 1977 στο Βελιγράδι, χωρίς ελληνική συμμετοχή: όρια μεταλλίων και κατάταξη χωρών.', 15: 'Η 18η Διεθνής Μαθηματική Ολυμπιάδα 1976 στο Λιντς της Αυστρίας: μετάλλια, βαθμολογίες χωρών και η 17η θέση της Ελλάδας.', 16: 'Η 17η Διεθνής Μαθηματική Ολυμπιάδα 1975 στο Μπουργκάς, η πρώτη ελληνική συμμετοχή: όρια μεταλλίων και βαθμολογίες ομάδων.', 17: 'Η 16η Διεθνής Μαθηματική Ολυμπιάδα του 1974 στο Erfurt: 18 χώρες, 140 μαθητές, όρια μεταλλίων και βαθμολογίες των 8 πρώτων ομάδων.', 18: 'Η 15η Διεθνής Μαθηματική Ολυμπιάδα του 1973 στη Μόσχα: 16 χώρες, 125 μαθητές, όρια μεταλλίων και η κατάταξη των 8 πρώτων χωρών.', 19: 'Η 14η Διεθνής Μαθηματική Ολυμπιάδα του 1972 στο Τορούν: 14 χώρες, 107 μαθητές, μετάλλια, κατάταξη και βαθμολογία ανά πρόβλημα.', 20: 'Η 13η Διεθνής Μαθηματική Ολυμπιάδα του 1971 στη Ζιλίνα: 15 χώρες, 115 μαθητές, πρώτη συμμετοχή της Κούβας και κατάταξη χωρών.', 21: 'Η 11η Διεθνής Μαθηματική Ολυμπιάδα του 1969 στο Βουκουρέστι: 14 χώρες, 112 μαθητές, όρια μεταλλίων και κατάταξη των 8 πρώτων.', 22: 'Η 11η Διεθνής Μαθηματική Ολυμπιάδα του 1969 στο Βουκουρέστι: 14 χώρες, 112 μαθητές, όρια μεταλλίων και κατάταξη των 8 πρώτων.', 23: 'Η 10η Διεθνής Μαθηματική Ολυμπιάδα του 1968 στη Μόσχα: 12 χώρες, 96 μαθητές, 22 χρυσά μετάλλια και κατάταξη των 8 πρώτων χωρών.', 24: 'Η 9η Διεθνής Μαθηματική Ολυμπιάδα του 1967 στο Cetinje: 13 χώρες, 99 μαθητές, πρώτη συμμετοχή Αγγλίας, Γαλλίας, Ιταλίας, Σουηδίας.', 25: 'Η 8η Διεθνής Μαθηματική Ολυμπιάδα του 1966 στη Σόφια: 9 χώρες, 72 μαθητές, όρια μεταλλίων και η κατάταξη των 8 πρώτων χωρών.', 26: 'Η 7η Διεθνής Μαθηματική Ολυμπιάδα του 1965 στο Βερολίνο: 10 χώρες, 80 μαθητές, μετάλλια, κατάταξη και βαθμολογία ανά πρόβλημα.', 27: 'Η 6η Διεθνής Μαθηματική Ολυμπιάδα του 1964 στη Μόσχα: 9 χώρες, 72 μαθητές, πρώτη συμμετοχή της Μογγολίας και κατάταξη χωρών.', 28: 'Η 5η Διεθνής Μαθηματική Ολυμπιάδα του 1963 στο Wrocław: 8 χώρες, 64 μαθητές, πρώτη συμμετοχή της Γιουγκοσλαβίας και κατάταξη.', 29: 'Η 4η Διεθνής Μαθηματική Ολυμπιάδα του 1962 στο České Budějovice: 7 χώρες, 56 μαθητές, επτά προβλήματα, μετάλλια και κατάταξη.', 30: 'Η 3η Διεθνής Μαθηματική Ολυμπιάδα του 1961 στο Veszprém της Ουγγαρίας: 6 χώρες, 48 μαθητές, μετάλλια και όρια βαθμολογίας.', 31: 'Η 2η Διεθνής Μαθηματική Ολυμπιάδα του 1960 στη Sinaia της Ρουμανίας: 5 χώρες, 39 μαθητές, μετάλλια και κατάταξη των χωρών.', 32: 'Η 1η Διεθνής Μαθηματική Ολυμπιάδα του 1959 στο Braşov της Ρουμανίας: 7 χώρες, 52 μαθητές, μετάλλια και η τελική κατάταξη.', 33: 'Ο Ρουμάνος Ciprian Manolescu είναι ο μόνος με τρία τέλεια γραπτά 42/42 στην IMO, το 1995, το 1996 και το 1997.', 34: 'Σύνδεσμος προς το PDF του βιβλίου Romanian Mathematical Competitions (RMC) 2006 με προβλήματα και λύσεις ρουμανικών διαγωνισμών.'}

BLK=re.compile(r'<div[^>]*>\s*(?:<a [^>]*>)?\s*<img[^>]*>\s*(?:</a>)?\s*</div>')
UMI={cp:chr(ord('a')+cp-0x1D44E) for cp in range(0x1D44E,0x1D468)}|{0x1D455:'h'}|{cp:chr(ord('A')+cp-0x1D434) for cp in range(0x1D434,0x1D44E)}|{0x1D6ED:'M',0x1D6E2:'A'}|{cp:chr(ord('0')+cp-0x1D7CE) for cp in range(0x1D7CE,0x1D7D8)}|{cp:chr(ord('a')+cp-0x1D482) for cp in range(0x1D482,0x1D49C)}|{cp:chr(ord('A')+cp-0x1D468) for cp in range(0x1D468,0x1D482)}|{cp:chr(ord('a')+cp-0x1D41A) for cp in range(0x1D41A,0x1D434)}
out={};SZ={}
for k,p in enumerate(ids):
    if k in SKIP: continue
    j=json.load(open(p+'.json'));c=KX(PREKX.get(k,lambda x:x)(j['content']))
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
    if '<table' in c:
        c,_nt=re.subn(r'(<table\b.*?</table>)',r'<div style="overflow-x:auto;word-break:normal;overflow-wrap:normal;white-space:nowrap;">\1</div>',c,flags=re.S)
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
