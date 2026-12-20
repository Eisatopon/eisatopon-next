"""mo8: Μαθηματικές Ολυμπιάδες 5/2017–1/2023."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={1: 'Νεκρός κύριος σύνδεσμος: και τα 4 αρχεία Google Drive (Hungarian Problem Book 1–4) δίνουν 404', 30: 'Χειρότερο διπλότυπο της mo8#10 (υποσύνολο: όλοι οι 46 σύνδεσμοι υπάρχουν στη #10, που καλύπτει 2005–2021)', 28: 'Χειρότερο διπλότυπο της lt1 2862353438103503270 (ίδια τεύχη 499–510 Mathematics and Youth· η lt1 είναι καθαρή έκδοση)', 43: 'Χειρότερο διπλότυπο της mo7#41 (IMO 1995 Shortlist): επινοημένες/ψευδείς εκφωνήσεις, η mo7#41 έχει το πραγματικό αρχείο'}
DRAFT={12: 'Αντιγραμμένο άρθρο (byjus) για το INMO 2022 με αντιφάσεις και ανακρίβειες', 41: 'Ψευδο-shortlist IMO 1996: κανένα πρόβλημα δεν ανήκει στο πραγματικό shortlist, ψευδείς εκφωνήσεις, νεκροί σύνδεσμοι', 38: 'Αντιγραφή παλιάς φόρμας λήψης του imo-official: τα κουμπιά λήψης δεν λειτουργούν, κανένα πρόβλημα στην ανάρτηση'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo8_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo8_img.json')).items()}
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
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*\$|\s*\\rightarrow|\s*,|\s*\)|\s*\.)', r'\\mathbb{R}',s)
        s=re.sub(r'(?<!\\mathbb )(?<=[:\s(])R(?=\s*→)', r'\\mathbb{R}',s)
        if s=='$R$': s='$\\mathbb{R}$'
        return s
    return re.sub(r'\$[^$<]{1,300}\$',fx,c)
TITLE={0: 'Olympiad Number Theory Through Challenging Problems (pdf)', 2: 'XXV Μεσογειακός Μαθηματικός Διαγωνισμός 2022 - ΘΕΜΑΤΑ και ΛΥΣΕΙΣ', 3: '📚 Βιβλίο: Olympiad books', 4: 'Greece National Mathematical Olympiad «Archimedes» 1995 - 2022 (pdf)', 5: 'Ο 31ψήφιος αριθμός', 6: 'Books on Elementary Mathematics', 7: 'Η Κύπρος με πέντε Εύφημες Μνείες στην 63η Διεθνή Μαθηματική Ολυμπιάδα – IMO 2022', 8: 'Η Ελλάδα κατέκτησε την δεύτερη θέση στην 39η Βαλκανική Μαθηματική Ολυμπιάδα (Κύπρος 2022)', 9: 'Mathematics and Youth Magazine Problems 2022 (Issues 540 - 545)', 10: 'Κυπριακή Μαθηματική Εταιρεία: Διαγωνισμοί επιλογής IMO, BMO, EGMO, MYMC (θέματα, λύσεις 2005-2021)', 11: 'International Olympiad of Metropolises all 2016 - 21 with solutions (pdf)', 13: 'IMO 2021: The opening and closing ceremony', 14: '🏅 Top 20 Countries by International Mathematical Olympiad IMO Gold Medals | Years 1959 - 2020', 15: 'IMO 2020: The opening ceremony', 16: '37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ', 17: '50th IMO - 50 Years of International Mathematical Olympiads (pdf)', 18: '🏆 144 Προβλήματα Μαθηματικών Ολυμπιάδων – Mathematics and Youth (Issues 511–522)', 19: 'Archive of Problems since 1992 with Solutions (Estonian and Russian)', 20: 'Η 14η Μαθηματική Ολυμπιάδα Νοτιοανατολικής Ευρώπης (SEEMOUS 2020) για πρώτη φορά στη Θεσσαλονίκη', 21: 'IMO 1999 Shortlisted Problems with Solutions', 22: 'The 35th Balkan Mathematical Olympiad 2018: Shortlisted Problems with Solutions', 23: '60η IMO 2019: 1 ασημένιο, 2 χάλκινα και 3 εύφημες μνείες κατέκτησε η ομάδα μας', 24: '60η Διεθνής Μαθηματική Ολυμπιάδα (IMO 2019) - ΤΑ ΘΕΜΑΤΑ', 25: 'Training problems for mathematical contests', 26: 'Artofproblemsolving.com: 2019 Math Contests', 27: 'Artofproblemsolving.com: 2018 Math Contests', 29: '36η Εθνική Μαθηματική Ολυμπιάδα "Ο Αρχιμήδης" - ΤΑ ΘΕΜΑΤΑ', 31: 'Διαγαλαξιακή αυτοκρατορία', 32: 'IMO 1998 Shortlisted Problems with Solutions', 33: 'Poland in Mathematical Olympiads', 34: 'IMO 1997 Shortlisted Problems with Solutions', 35: '🏅 Διαγωνισμοί: Τρία προβλήματα', 36: '59th International Mathematical Olympiad 2018 - ΤΑ ΠΡΟΒΛΗΜΑΤΑ', 37: 'Φλαμανδική Ολυμπιάδα Μαθηματικών', 39: '35η Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ', 40: 'Thoughts behind the Solution (e-book/pdf)', 42: '35η Εθνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» 2018 - ΘΕΜΑΤΑ ΚΑΙ ΛΥΣΕΙΣ', 44: 'International Mathematical Olympiad 2017: Η καλύτερη επίδοση όλων των εποχών για την ομάδα μας!', 45: 'International Mathematical Olympiad 2017 - ΤΑ ΘΕΜΑΤΑ', 46: '21st Junior Balkan Mathematical Olympiad 2017 - ΤΑ ΕΠΙΣΗΜΑ ΑΠΟΤΕΛΕΣΜΑΤΑ', 47: '21st Junior Balkan Mathematical Olympiad 2017 - Problems and solutions', 48: '21st Junior Balkan Mathematical Olympiad 2017', 49: '34η Βαλκανική Μαθηματική Ολυμπιάδα 2017 - Εξαιρετικές επιδόσεις από την ομάδα μας'}
D={0: 'Το βιβλίο Olympiad Number Theory Through Challenging Problems σε αρχείο pdf, για προετοιμασία στη Θεωρία Αριθμών των Μαθηματικών Ολυμπιάδων.', 1: 'Σύνδεσμοι για τα τέσσερα βιβλία Hungarian Problem Book με τα προβλήματα των ουγγρικών μαθηματικών διαγωνισμών από το 1898 έως το 1963.', 2: 'Τα θέματα και οι λύσεις του XXV Μεσογειακού Μαθηματικού Διαγωνισμού 2022 σε αρχείο pdf, για όσους προετοιμάζονται για Ολυμπιάδες.', 3: 'Κατάλογος βιβλίων για Μαθηματικές Ολυμπιάδες ανά θεματική ενότητα (Άλγεβρα, Θεωρία Αριθμών, Γεωμετρία, Συνδυαστική), από το AoPS.', 4: 'Συλλογή θεμάτων της Ελληνικής Μαθηματικής Ολυμπιάδας «Αρχιμήδης» από το 1995 έως το 2022 σε ενιαίο αρχείο pdf.', 5: 'Από τον 31ψήφιο αριθμό 123…1920 σβήνουμε 24 ψηφία ώστε να μείνει ο μεγαλύτερος δυνατός αριθμός. Πρόβλημα από την Ολυμπιάδα της Ονδούρας 2022.', 6: 'Αναλυτικός κατάλογος βιβλίων και συλλογών προβλημάτων για Μαθηματικές Ολυμπιάδες και τον Putnam, με εκδότες, ISBN και σύντομα σχόλια.', 7: 'Η Κύπρος κατέλαβε την 67η θέση και πήρε πέντε εύφημες μνείες στην 63η Διεθνή Μαθηματική Ολυμπιάδα (IMO 2022) στο Όσλο.', 8: 'Ανάρτηση για τη δεύτερη θέση της Ελλάδας στην 39η Βαλκανική Μαθηματική Ολυμπιάδα, που έγινε στην Κύπρο το 2022.', 9: 'Προβλήματα από τα τεύχη 540–545 του περιοδικού Mathematics and Youth (2022), στα αγγλικά, χωρίς λύσεις.', 10: 'Θέματα και λύσεις των διαγωνισμών επιλογής της Κυπριακής Μαθηματικής Εταιρείας για IMO, BMO, EGMO και MYMC από το 2005 έως το 2021.', 11: 'Τα προβλήματα της International Olympiad of Metropolises από το 2016 έως το 2021, με λύσεις, σε αρχείο pdf.', 12: 'Πληροφορίες στα αγγλικά για την Indian National Mathematical Olympiad (INMO) 2022: προϋποθέσεις συμμετοχής, μορφή, ύλη και αποτελέσματα.', 13: 'Βίντεο από την τελετή έναρξης και την τελετή λήξης της Διεθνούς Μαθηματικής Ολυμπιάδας IMO 2021.', 14: 'Βίντεο με τις 20 χώρες που έχουν κερδίσει τα περισσότερα χρυσά μετάλλια στη Διεθνή Μαθηματική Ολυμπιάδα από το 1959 έως το 2020.', 15: 'Βίντεο από την τελετή έναρξης της Διεθνούς Μαθηματικής Ολυμπιάδας IMO 2020.', 16: 'Τα τέσσερα θέματα της 37ης Βαλκανικής Μαθηματικής Ολυμπιάδας 2020 στα ελληνικά: γεωμετρία, συναρτησιακή εξίσωση, παιχνίδι με νομίσματα και ακολουθία διαιρετών.', 17: 'Το βιβλίο «50th IMO - 50 Years of International Mathematical Olympiads» σε αρχείο pdf, προσβάσιμο με κλικ στην εικόνα.', 18: '144 προβλήματα από τα τεύχη 511–522 του περιοδικού Mathematics and Youth, στα αγγλικά, για προετοιμασία σε διαγωνισμούς.', 19: 'Σύνδεσμος προς το αρχείο προβλημάτων των μαθηματικών διαγωνισμών της Εσθονίας από το 1992, με λύσεις στα εσθονικά και στα ρωσικά.', 20: 'Το Τμήμα Μαθηματικών του ΑΠΘ διοργανώνει τον Μάρτιο του 2020 τη 14η SEEMOUS, για πρώτη φορά στη Θεσσαλονίκη. Στην ανάρτηση: πρόγραμμα και συμμετοχές.', 21: 'Επιλεγμένα προβλήματα της Shortlist της IMO 1999 (Άλγεβρα, Συνδυαστική, Γεωμετρία, Θεωρία Αριθμών), με συνδέσμους προς τις λύσεις.', 22: 'Τα προβλήματα της Shortlist της 35ης Βαλκανικής Μαθηματικής Ολυμπιάδας 2018, με λύσεις, σε αρχείο pdf.', 23: 'Η ελληνική ομάδα πήρε 1 αργυρό, 2 χάλκινα και 3 εύφημες μνείες στην 60ή Διεθνή Μαθηματική Ολυμπιάδα IMO 2019, με πίνακα αποτελεσμάτων.', 24: 'Τα θέματα της 60ής Διεθνούς Μαθηματικής Ολυμπιάδας (IMO 2019) σε αρχείο pdf.', 25: 'Σύνδεσμοι στα PDF με τις εκφωνήσεις «Training problems for mathematical contests» του περιοδικού Recreații Matematice, τεύχη 2005–2018.', 26: 'Σύνδεσμος (μέσω εικόνας) στη συλλογή του AoPS με τους μαθηματικούς διαγωνισμούς του 2019 από όλο τον κόσμο.', 27: 'Σύνδεσμος (μέσω εικόνας) στη συλλογή του AoPS με τους μαθηματικούς διαγωνισμούς του 2018 από όλο τον κόσμο.', 28: 'Τα προβλήματα των τευχών 499–510 (2019) του βιετναμέζικου περιοδικού Mathematics and Youth, στα αγγλικά και χωρίς λύσεις.', 29: 'Τα θέματα μικρών και μεγάλων της 36ης Εθνικής Μαθηματικής Ολυμπιάδας «Ο Αρχιμήδης» (2019), με σύνδεσμο για τις λύσεις.', 30: 'Θέματα και λύσεις των διαγωνισμών επιλογής της Κυπριακής Μαθηματικής Εταιρείας για IMO, BMO, EGMO και MYMC, 2005–2018, σε PDF.', 31: 'Πρόβλημα της Ολυμπιάδας Αγίας Πετρούπολης: 10^2015 πλανήτες, 2015 εταιρείες· πόσες μπορούν να κλείσουν ώστε το δίκτυο να μείνει συνεκτικό;', 32: 'Τα προκριθέντα προβλήματα (shortlist) της IMO 1998 σε άλγεβρα, συνδυαστική, γεωμετρία και θεωρία αριθμών, με συνδέσμους σε λύσεις.', 33: 'Σύνδεσμος σε σελίδα με πληροφορίες και θέματα των ολυμπιάδων μαθηματικών στις οποίες συμμετέχουν οι Πολωνοί μαθητές.', 34: 'Τα προκριθέντα προβλήματα (shortlist) της IMO 1997, αριθμημένα, με κουμπιά «S» που οδηγούν στις λύσεις του αρχείου Kalva.', 35: 'Τρία προβλήματα διαγωνισμών: πολυωνυμική εξίσωση P(P(x)), αριθμός με 6 διαιρέτες άθροισμα 3500, και γωνία σε κυρτό τετράπλευρο.', 36: 'Τα έξι προβλήματα της 59ης Διεθνούς Μαθηματικής Ολυμπιάδας (IMO 2018) στα ελληνικά, χωρισμένα σε 1η και 2η ημέρα.', 37: 'Σύνδεσμος (μέσω εικόνας) στα θέματα της Φλαμανδικής Ολυμπιάδας Μαθηματικών (VWO), ανά έτος και γύρο.', 38: 'Πίνακας με τα έτη της IMO 1959–2017, τις γλώσσες των θεμάτων και συνδέσμους στα shortlist 2006–2016 του imo-official.org.', 39: 'Τα τέσσερα θέματα της 35ης Βαλκανικής Μαθηματικής Ολυμπιάδας (BMO 2018) στα ελληνικά, με σύνδεσμο για τις λύσεις.', 40: 'Παρουσίαση του αγγλόγλωσσου e-book «Thoughts behind the Solution» του Νίκου Αθανασίου για τη σκέψη πριν από τη λύση προβλημάτων.', 41: 'Προβλήματα που παρουσιάζονται ως shortlist της IMO 1996 (άλγεβρα, συνδυαστική, γεωμετρία, θεωρία αριθμών), με συνδέσμους λύσεων.', 42: 'Τα θέματα μικρών και μεγάλων της 35ης Εθνικής Μαθηματικής Ολυμπιάδας «Αρχιμήδης» 2018, με σύνδεσμο στις επίσημες λύσεις.', 43: 'Προβλήματα που παρουσιάζονται ως shortlist της IMO 1995 (άλγεβρα, συνδυαστική, γεωμετρία, θεωρία αριθμών), με συνδέσμους λύσεων.', 44: 'Η ελληνική ομάδα στην IMO 2017 (Βραζιλία): 12η θέση στις 111 χώρες, ένα χρυσό, τέσσερα αργυρά και ένα χάλκινο, με τις βαθμολογίες.', 45: 'Τα θέματα της Διεθνούς Μαθηματικής Ολυμπιάδας 2017 στα ελληνικά, σε αρχείο PDF ενσωματωμένο στη σελίδα.', 46: 'Τα επίσημα αποτελέσματα της 21ης Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων 2017· η ελληνική ομάδα κέρδισε πέντε χάλκινα μετάλλια.', 47: 'Τα προβλήματα και οι λύσεις της 21ης Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων (JBMO 2017) στα αγγλικά, σε αρχείο PDF.', 48: 'Σύνδεσμος (μέσω εικόνας) στην ιστοσελίδα της διοργάνωσης της 21ης Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων (JBMO 2017).', 49: 'Οι βαθμολογίες της ελληνικής ομάδας στη 34η Βαλκανική Μαθηματική Ολυμπιάδα 2017: ένα χρυσό με 40/40, δύο αργυρά, δύο χάλκινα.'}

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
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
