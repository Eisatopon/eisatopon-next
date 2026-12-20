"""mo9: Μαθηματικές Ολυμπιάδες 2/2015–5/2017."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={17: 'Νεκρός κύριος σύνδεσμος: και οι 43 σύνδεσμοι isinj.com δίνουν 404 (κυρίως πειρατικά αντίγραφα εμπορικών βιβλίων)', 26: 'Νεκρός κύριος σύνδεσμος: το έγγραφο docplayer δεν υπάρχει και δεν υπάρχει αντίγραφο στο Wayback', 27: 'Νεκρός κύριος σύνδεσμος: και τα δύο PDF του hms.gr δίνουν 404, δεν βρέθηκε αντίγραφο', 18: 'Διπλότυπο της mo7#31 (ίδιο IMO 2007 Shortlist)', 19: 'Χειρότερο διπλότυπο της mo4#3 (APMO: η mo4#3 είναι πλήρες υπερσύνολο από τον επίσημο ιστότοπο)', 21: 'Χειρότερο διπλότυπο της mo4#3 / mo6#19 (ίδιο αρχείο apmo2016_prb.pdf)', 28: 'Χειρότερο διπλότυπο της mo9#39 (ίδιο πρόβλημα «Διαδρομές», αλλοιωμένο κείμενο εκφώνησης)', 37: 'Χειρότερο διπλότυπο της a47 6228792815562947344 (ίδια ανάρτηση-εικόνα)'}
DRAFT={3: 'Επινοημένο «IMO Shortlist»: κανένα πρόβλημα δεν ανήκει στο πραγματικό shortlist (kalva), ψευδείς εκφωνήσεις με αντιπαραδείγματα, νεκροί σύνδεσμοι λύσεων', 5: 'Επινοημένο «IMO Shortlist»: κανένα πρόβλημα δεν ανήκει στο πραγματικό shortlist (kalva), ψευδείς εκφωνήσεις με αντιπαραδείγματα, νεκροί σύνδεσμοι λύσεων', 6: 'Επινοημένο «IMO Shortlist»: κανένα πρόβλημα δεν ανήκει στο πραγματικό shortlist (kalva), ψευδείς εκφωνήσεις με αντιπαραδείγματα, νεκροί σύνδεσμοι λύσεων', 7: 'Επινοημένο «IMO Shortlist»: κανένα πρόβλημα δεν ανήκει στο πραγματικό shortlist (kalva), ψευδείς εκφωνήσεις με αντιπαραδείγματα, νεκροί σύνδεσμοι λύσεων', 10: 'Επινοημένο «IMO Shortlist»: κανένα πρόβλημα δεν ανήκει στο πραγματικό shortlist (kalva), ψευδείς εκφωνήσεις με αντιπαραδείγματα, νεκροί σύνδεσμοι λύσεων', 24: 'Επινοημένο «IMO Shortlist»: κανένα πρόβλημα δεν ανήκει στο πραγματικό shortlist (kalva), ψευδείς εκφωνήσεις με αντιπαραδείγματα, νεκροί σύνδεσμοι λύσεων', 32: 'Επινοημένο «IMO Shortlist»: κανένα πρόβλημα δεν ανήκει στο πραγματικό shortlist (kalva), ψευδείς εκφωνήσεις με αντιπαραδείγματα, νεκροί σύνδεσμοι λύσεων', 33: 'Επινοημένο «IMO Shortlist»: κανένα πρόβλημα δεν ανήκει στο πραγματικό shortlist (kalva), ψευδείς εκφωνήσεις με αντιπαραδείγματα, νεκροί σύνδεσμοι λύσεων', 35: 'Επινοημένο «IMO Shortlist»: κανένα πρόβλημα δεν ανήκει στο πραγματικό shortlist (kalva), ψευδείς εκφωνήσεις με αντιπαραδείγματα, νεκροί σύνδεσμοι λύσεων', 45: 'Επινοημένο «IMO Shortlist»: κανένα πρόβλημα δεν ανήκει στο πραγματικό shortlist (kalva), ψευδείς εκφωνήσεις με αντιπαραδείγματα, νεκροί σύνδεσμοι λύσεων', 13: 'Το πρόβλημα «Πέντε χωριά» δεν έχει μοναδική λύση όπως διατυπώνεται (2 ή 1140 λύσεις)· λείπει συνθήκη, το πρωτότυπο δεν βρέθηκε'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo9_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo9_img.json')).items()}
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
TITLE={0: '34η Βαλκανική Μαθηματική Ολυμπιάδα 2017 - ΤΑ ΘΕΜΑΤΑ', 1: 'Αποτελέσματα επιλογής μαθητών για την 34η BMO και την 21η JBMO 2017', 2: '34η Ελληνική Μαθηματική Ολυμπιάδα «Ο Αρχιμήδης» 2017 - ΤΑ ΘΕΜΑΤΑ', 4: 'Finnish Olympic Training in Mathematics', 8: '16ος Μεσογειακός Μαθηματικός Διαγωνισμός 2013 - Θέματα και Λύσεις', 9: '📚 International Mathematical Olympiads 1959 - 1977', 11: '«Ενδιαφέρουσες» τετράδες', 12: 'Μαθηματική Ολυμπιάδα Αγίας Πετρούπολης 2015 (9η τάξη)', 14: 'Νέα μέθοδος: ρίζες πολυωνύμων και ανισότητα ΑΜ-ΓΜ σε προβλήματα Ολυμπιάδων', 15: 'International Mathematical Olympiad 2016 - Τα θέματα της 1ης και 2ης ημέρας', 16: 'Ένα Χρυσό, ένα Ασημένιο και τρία Χάλκινα Μετάλλια στην 20η Βαλκανική Μαθηματική Ολυμπιάδα Νέων 2016', 20: 'List of Junior Balkan Mathematical Olympiad (1997 - 2015)', 22: '📚 Hungarian Problem Book III 1929 - 1943', 23: '33rd Balkan Mathematical Olympiad 2016 - Επίσημα αποτελέσματα', 25: 'Ελληνική Μαθηματική Εταιρεία - Θέματα μαθηματικών διαγωνισμών', 29: '33η Ελληνική Μαθηματική Ολυμπιάδα «Αρχιμήδης» 2016 - Τα ονόματα των επιτυχόντων', 30: '33η Ελληνική Μαθηματική Ολυμπιάδα "Αρχιμήδης" 2016 - ΤΑ ΘΕΜΑΤΑ', 31: '1st Mediterranean Mathematical Competition 1998', 34: 'Προτεινόμενα βιβλία για Μαθηματικές Ολυμπιάδες και άλλους Μαθηματικούς διαγωνισμούς', 36: '🏅 Θέματα Κυπριακής Μαθηματικής Ολυμπιάδας 2000 - 2005', 38: 'Spain Mathematical Olympiad 2015', 39: '🏅 Διαγωνισμοί: Διαδρομές', 40: '32η Βαλκανική Μαθηματική Ολυμπιάδα 2015 - Αφιέρωμα', 41: 'International Mathematical Olympiad - Hall of fame: HELLAS', 42: '19η Βαλκανική Μαθηματική Ολυμπιάδα Νέων 2015', 43: 'Θα απουσιάσει για πρώτη φορά η Ελλάδα από τη Διεθνή Μαθηματική Ολυμπιάδα;', 44: '🏅 Διαγωνισμοί: IMO Shortlists 2001 - 2013', 46: 'Μπανγκόκ - Γιοχάνεσμπουργκ - Νέα Υόρκη', 47: '32η Εθνική Μαθηματική Ολυμπιάδα «Ο ΑΡΧΙΜΗΔΗΣ» 2015 - Θέματα και λύσεις μεγάλων και μικρών τάξεων', 48: '32η Εθνική Μαθηματική Ολυμπιάδα «Ο ΑΡΧΙΜΗΔΗΣ» 2015 - Αποτελέσματα διαγωνισμού', 49: 'Junior Balkan Mathematical Olympiad ShortLists 2012'}
D={0: 'Τα θέματα της 34ης Βαλκανικής Μαθηματικής Ολυμπιάδας 2017 στα ελληνικά, σε αρχείο pdf που μπορείτε να διαβάσετε ή να ανοίξετε σε νέα καρτέλα.', 1: 'Τα αποτελέσματα επιλογής των μαθητών της ελληνικής ομάδας για την 34η BMO και την 21η JBMO του 2017, σε αρχείο pdf.', 2: 'Οι εκφωνήσεις της 34ης Ελληνικής Μαθηματικής Ολυμπιάδας «Ο Αρχιμήδης» 2017 σε pdf, με σύνδεσμο προς τις επίσημες λύσεις.', 3: 'Ανάρτηση που παρουσιάζεται ως shortlist της IMO 1994, με προβλήματα άλγεβρας, συνδυαστικής, γεωμετρίας και θεωρίας αριθμών.', 4: 'Οι αγγλικές μεταφράσεις των φινλανδικών προπονητικών φυλλαδίων 2012–2014 και θέματα του εθνικού διαγωνισμού λυκείων της Φινλανδίας (FHSMC).', 5: 'Ανάρτηση που παρουσιάζεται ως shortlist της IMO 1993, με προβλήματα άλγεβρας, συνδυαστικής, γεωμετρίας και θεωρίας αριθμών.', 6: 'Ανάρτηση που παρουσιάζεται ως shortlist της IMO 1992, με προβλήματα άλγεβρας, συνδυαστικής, γεωμετρίας και θεωρίας αριθμών.', 7: 'Ανάρτηση που παρουσιάζεται ως shortlist της IMO 1991, με προβλήματα άλγεβρας, συνδυαστικής, γεωμετρίας και θεωρίας αριθμών.', 8: 'Θέματα και λύσεις του 16ου Μεσογειακού Μαθηματικού Διαγωνισμού 2013 από το περιοδικό Ευκλείδης Β΄ (τεύχος 70), σε αρχείο pdf.', 9: 'Τα προβλήματα των Διεθνών Μαθηματικών Ολυμπιάδων από το 1959 έως το 1977 συγκεντρωμένα σε ένα αρχείο pdf.', 10: 'Ανάρτηση που παρουσιάζεται ως shortlist της IMO 1990, με προβλήματα άλγεβρας, συνδυαστικής, γεωμετρίας και θεωρίας αριθμών.', 11: 'Πρόβλημα της 11ης Μεσογειακής Ολυμπιάδας 2008: τετράδες θετικών ακεραίων με τα a², b², c², d²+1 σε αύξουσα αριθμητική πρόοδο.', 12: 'Τα επτά προβλήματα της Μαθηματικής Ολυμπιάδας της Αγίας Πετρούπολης 2015 για την 9η τάξη, σε ελληνική μετάφραση.', 13: 'Πρόβλημα από τον Προκριματικό Διαγωνισμό του 2008 για 80 εκδρομείς, πέντε χωριά και τις υποχρεωτικές επισκέψεις ανάμεσά τους.', 14: 'Άρθρο για τη χρήση των ριζών πολυωνύμων και της ανισότητας αριθμητικού-γεωμετρικού μέσου στη λύση προβλημάτων Ολυμπιάδων.', 15: 'Τα θέματα της 1ης και της 2ης ημέρας της 57ης Διεθνούς Μαθηματικής Ολυμπιάδας (IMO 2016, Χονγκ Κονγκ), σε αρχείο pdf.', 16: 'Ένα χρυσό, ένα αργυρό και τρία χάλκινα μετάλλια για την ελληνική ομάδα στην 20ή JBMO 2016 στη Σλάτινα της Ρουμανίας.', 17: 'Λίστα βιβλίων προετοιμασίας για Ολυμπιάδες: γεωμετρία, ανισότητες, συναρτησιακές εξισώσεις, συνδυαστική και θεωρία αριθμών.', 18: 'Τα προβλήματα του shortlist της 48ης Διεθνούς Μαθηματικής Ολυμπιάδας (IMO 2007) με τις λύσεις τους, σε αρχείο pdf.', 19: 'Σύνδεσμοι στα θέματα της Ασιατικής-Ειρηνικού Μαθηματικής Ολυμπιάδας (APMO) από το 1989 έως το 2016 και στις λύσεις 2005–2015.', 20: 'Κατάλογος των Βαλκανικών Μαθηματικών Ολυμπιάδων Νέων (JBMO) από το 1997 έως το 2015, με πόλη, χώρα και ημερομηνίες.', 21: 'Τα θέματα της Ασιατικής-Ειρηνικού Μαθηματικής Ολυμπιάδας (APMO) 2016 σε αρχείο pdf που ανοίγει σε νέα καρτέλα.', 22: 'Το βιβλίο Hungarian Problem Book III με τα προβλήματα των ουγγρικών διαγωνισμών από το 1929 έως το 1943.', 23: 'Τα επίσημα αποτελέσματα της 33ης Βαλκανικής Μαθηματικής Ολυμπιάδας 2016: βαθμολογίες ανά πρόβλημα των πρώτων και μετάλλια.', 24: 'Ανάρτηση που παρουσιάζεται ως shortlist της IMO 1989, με προβλήματα άλγεβρας, συνδυαστικής, γεωμετρίας και θεωρίας αριθμών.', 25: 'Συλλογή συνδέσμων με θέματα και λύσεις διαγωνισμών της ΕΜΕ (Θαλής, Ευκλείδης, Αρχιμήδης, Δημοτικό) από το 1933 έως το 2016.', 26: 'Τα θέματα της XXXIII Βραζιλιάνικης Μαθηματικής Ολυμπιάδας του 2011 σε ενσωματωμένο έγγραφο.', 27: 'Αποτελέσματα της επιλογής μαθητών της ΕΜΕ για τη Βαλκανική Μαθηματική Ολυμπιάδα και τη Βαλκανική Ολυμπιάδα Νέων του 2016.', 28: 'Πόσες διαδρομές οδηγούν από το Α₁ στα σημεία Β, Γ, Δ, Ε ενός ισοσκελούς τραπεζίου από ισόπλευρα τρίγωνα; Θέμα του Αρχιμήδη 2012.', 29: 'Ο πλήρης κατάλογος των βραβευθέντων μαθητών Γυμνασίου και Λυκείου στην 33η Ελληνική Μαθηματική Ολυμπιάδα «Αρχιμήδης» 2016.', 30: 'Τα θέματα των μεγάλων και των μικρών τάξεων της 33ης Ελληνικής Μαθηματικής Ολυμπιάδας «Αρχιμήδης» του 2016.', 31: 'Τρία προβλήματα του 1ου Μεσογειακού Μαθηματικού Διαγωνισμού 1998: ανισότητα σε τετράγωνο, διαιρετότητα πολυωνύμων και διχοτόμος.', 32: '(DRAFT — ψεύτικο περιεχόμενο, χωρίς περιγραφή)', 33: '(DRAFT — ψεύτικο περιεχόμενο, χωρίς περιγραφή)', 34: 'Μεγάλη λίστα προτεινόμενων βιβλίων για Ολυμπιάδες: συλλογές IMO, άλλοι διαγωνισμοί, άλγεβρα, γεωμετρία, θεωρία αριθμών, συνδυαστική.', 35: '(DRAFT — ψεύτικο περιεχόμενο, χωρίς περιγραφή)', 36: 'Θέματα της Κυπριακής Μαθηματικής Ολυμπιάδας 2000–2005 για Δ΄, Ε΄, Στ΄ Δημοτικού και Λύκειο, μαζί με τις απαντήσεις.', 37: 'Αν a, b, c θετικοί με a+b+c=3, να αποδειχθεί ανισότητα με κυβικές ρίζες και να βρεθεί η ισότητα (Μεξικό 2014, Πρόβλημα 5).', 38: 'Τα θέματα της Μαθηματικής Ολυμπιάδας της Ισπανίας του 2015 σε αρχείο PDF.', 39: 'Πόσες διαδρομές οδηγούν από το Α₁ στα σημεία Β, Γ, Δ, Ε ενός ισοσκελούς τραπεζίου από ισόπλευρα τρίγωνα; Θέμα του Αρχιμήδη 2012.', 40: 'Αφιέρωμα της ΕΜΕ στην 32η Βαλκανική Μαθηματική Ολυμπιάδα που έγινε στην Αθήνα τον Μάιο του 2015, με φωτογραφία της ομάδας.', 41: 'Όλοι οι Έλληνες μαθητές με μετάλλια ή εύφημες μνείες στη Διεθνή Μαθηματική Ολυμπιάδα, με το πλήθος των διακρίσεών τους.', 42: 'Τα θέματα και οι διακρίσεις της ελληνικής ομάδας στη 19η Βαλκανική Μαθηματική Ολυμπιάδα Νέων 2015: δύο χρυσά και δύο χάλκινα.', 43: 'Επιστολή της ΕΜΕ του Μαΐου 2015 για τη μη κάλυψη από το Υπουργείο των εξόδων της ελληνικής ομάδας στη Διεθνή Ολυμπιάδα.', 44: 'Σύνδεσμοι σε PDF με τα Shortlisted προβλήματα της Διεθνούς Μαθηματικής Ολυμπιάδας για τα έτη 2001 έως 2013.', 45: '(DRAFT — ψεύτικο περιεχόμενο, χωρίς περιγραφή)', 46: 'Πρόβλημα με πτήσεις και ζώνες ώρας: τι ώρα φτάνουμε στη Μπανγκόκ ξεκινώντας από το Γιοχάνεσμπουργκ μέσω Νέας Υόρκης;', 47: 'Τα θέματα και οι λύσεις των μεγάλων και των μικρών τάξεων της 32ης Ελληνικής Μαθηματικής Ολυμπιάδας «Αρχιμήδης» 2015.', 48: 'Το δελτίο τύπου της ΕΜΕ με τα αποτελέσματα της 32ης Ελληνικής Μαθηματικής Ολυμπιάδας «Ο Αρχιμήδης» 2015.', 49: 'Τα προτεινόμενα προβλήματα (Shortlist) της Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων του 2012 σε αρχείο PDF.'}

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
    if k==41:
        c=re.sub(r'https?://(?:www\.)?imo-official\.org/participant_r\.aspx\?id=(\d+)',r'https://www.imo-official.org/results/contestant/\1/',c)
        c=re.sub(r'https?://(?:www\.)?imo-official\.org/country_team_r\.aspx\?code=HEL','https://www.imo-official.org/results/team/country/HEL/',c)
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
