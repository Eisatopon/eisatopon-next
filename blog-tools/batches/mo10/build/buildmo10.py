"""mo10: Μαθηματικές Ολυμπιάδες 2/2013–1/2015."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={7: 'Νεκρός κύριος σύνδεσμος: hms.gr/node/833 δίνει 404 (τελική κατάταξη BMO 2014), δεν βρέθηκε νέα θέση', 10: 'Χειρότερο διπλότυπο της mo10#34 (ίδια λίστα βιβλίων imomath· η mo10#34 είναι ήδη διορθωμένη)', 16: 'Διπλότυπο της mo7#32 (ίδιο PDF IMO 2006 Shortlist, ίδιο md5)', 17: 'Διπλότυπο της mo7#31 (IMO 2007 Shortlist, ίδιο περιεχόμενο)', 18: 'Διπλότυπο της mo7#29 (ίδιο PDF IMO 2009 Shortlist, ίδιο md5)', 19: 'Διπλότυπο της mo7#30 (ίδιο PDF IMO 2008 Shortlist, ίδιο md5)', 20: 'Διπλότυπο της mo7#27 (ίδιο PDF IMO 2010 Shortlist, ίδιο md5)', 21: 'Διπλότυπο της mo7#26 (ίδιο PDF IMO 2011 Shortlist, ίδιο md5)', 24: 'Χειρότερο διπλότυπο της mo3#6 (ιστοσελίδα imo-official σε iframe· η mo3#6 έχει περιγραφή και σύνδεσμο)', 28: 'Νεκρό κύριο περιεχόμενο: slideshare 404, χωρίς Wayback', 33: 'Νεκροί κύριοι σύνδεσμοι: όλα τα αρχεία αποτελεσμάτων στο cms.org.cy δίνουν σελίδα σφάλματος', 35: 'Νεκροί κύριοι σύνδεσμοι: όλα τα αρχεία θεμάτων/λύσεων στο cms.org.cy δίνουν σελίδα σφάλματος', 36: 'Νεκρός κύριος σύνδεσμος: bmo2013.eu δεν υπάρχει (DNS)', 38: 'Νεκροί κύριοι σύνδεσμοι: seemous.eu είναι πλέον άσχετο site', 39: 'Νεκρός κύριος σύνδεσμος (seemous.eu άσχετο site)· και χειρότερο διπλότυπο της mo10#38', 47: 'Νεκροί κύριοι σύνδεσμοι (docstoc κλειστό)· χειρότερο διπλότυπο της mo7#14', 48: 'Νεκρός κύριος σύνδεσμος (Dropbox 404, χωρίς Wayback)· η mo1#7 έχει το Irish Compendium'}
DRAFT={1: 'Επινοημένο «IMO 1981 Shortlist»: δεν αντιστοιχεί στο πραγματικό kalva sh81, ψευδείς εκφωνήσεις (G1, A2, C1, C3) με αντιπαραδείγματα, 9 νεκροί σύνδεσμοι'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo10_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo10_img.json')).items()}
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
TITLE={0: '🏅 Διαγωνισμοί: Πόσο Ιανουαρίου;', 2: 'Διαδρομές ταξιδιού', 3: '🏅 Ορθογώνια: Να βρεθεί ο αριθμός των ορθογωνίων που περιέχουν το χρωματισμένο ορθογώνιο', 4: '🏅 Διαγωνισμοί: Μπορούν;', 5: 'Δύο (2) Χρυσά και τρία (3) Χάλκινα μετάλλια στην 31η Βαλκανική Μαθηματική Ολυμπιάδα', 6: 'Θέματα και Λύσεις προκριματικών διαγωνισμών 2014', 8: '55th International Mathematical Olympiad 2014 - Cape Town, South Africa', 9: 'Bangladesh Mathematical Olympiad', 11: 'Inequalities proposed in “Crux Mathematicorum”', 12: '🏅 14 νομίσματα: Στο δικαστήριο παρουσίασαν 14 νομίσματα ως αποδεικτικά στοιχεία', 13: '🏅 Χωρίς επικάλυψη: Δίνονται μερικά τετράγωνα, των οποίων το άθροισμα των εμβαδών είναι ίσο με 1', 14: '🏅 Τρία δοχεία: Σε τρία δοχεία έβαλαν νερό, ακέραιο αριθμό λίτρων στο καθένα', 15: '🏅 Κοινοβούλιο: Κάθε μέλος κάποιου κοινοβουλίου έχει το πολύ τρεις εχθρούς', 22: '🏅 Διαγωνισμοί: z,v,w∈ℝ', 23: '🏅 Διαγωνισμοί: Εμβαδόν χωρίου', 25: '🏅 Πέντε μετάλλια των Ελλήνων μαθητών στην 30η Βαλκανική Μαθηματική Ολυμπιάδα 2013', 26: '🏅 Νέα μεγάλη επιτυχία των Ελλήνων μαθητών στη 17η Βαλκανική Μαθηματική Ολυμπιάδα Νέων 2013', 27: '🏅 54η Διεθνής Μαθηματική Ολυμπιάδα (IMO) 2013', 29: '🏅 30th Balkan Mathematical Olympiad (BMO2013) - Τα θέματα', 30: '🏅 17th Junior Balkan Mathematical Olympiad 2013 - Τα μετάλλια της Εθνικής μας ομάδας', 31: '🏅 Nederlandse Wiskunde Olympiade: Αρχείο θεμάτων Ολλανδικών Μαθηματικών Ολυμπιάδων', 32: '🏅 Διαγωνισμοί: Α·2007', 34: '🏆 Mathematics and Youth – Προβλήματα Μαθηματικών Ολυμπιάδων (Issues 427–438)', 37: '🏅 Έξι μετάλλια για το Πανεπιστήμιο Πατρών στην 7η Μαθηματική Ολυμπιάδα', 40: '🏅 Ροδίτες κέρδισαν δύο αργυρά μετάλλια σε μαθηματικούς διαγωνισμούς', 41: '🏅 Δύο χρυσά και ένα ασημένιο στον «30ο Αρχιμήδη»', 42: 'Χάρης Τσαμπασίδης: από το Λιτόχωρο στις μαθηματικές διακρίσεις', 43: '🏅 Διαγωνισμοί: Μικρός μαθητής, μεγάλες διακρίσεις', 44: '🏅 Αποτελέσματα του μαθηματικού διαγωνισμού "Αρχιμήδης" 2013', 45: '🏅 Αύριο η 30η Μαθηματική Ολυμπιάδα "Ο Αρχιμήδης"', 46: '🏅 Διαγωνισμοί: Π(n=1→1996)', 49: '🧮 Άλγεβρα: 12ος'}
D={0: 'Πρόβλημα ημερολογίου από τον NIMO 2015: από τις ημέρες της εβδομάδας δύο ετών βρίσκουμε ποια μέρα του Ιανουαρίου πέφτει η τέταρτη Κυριακή.', 1: 'Ανάρτηση με υποτιθέμενα προβλήματα του IMO Shortlist 1981 σε άλγεβρα, συνδυαστική, γεωμετρία και θεωρία αριθμών, με συνδέσμους λύσεων.', 2: 'Πρόβλημα της 11ης Πανενωσιακής Ολυμπιάδας (Τάλλιν 1977): η διαδρομή με το ελάχιστο κόστος σε κάθε βήμα δεν κοστίζει περισσότερο από εκείνη με το μέγιστο.', 3: 'Πρόβλημα από τον διαγωνισμό SMO 1998: πόσα ορθογώνια ενός τετραγωνισμένου πλέγματος περιέχουν το χρωματισμένο τετράγωνο;', 4: 'Πρόβλημα της Ρωσικής Ολυμπιάδας 1999: πατέρας με μοτοσικλέτα και δύο γιοι πεζοί μπορούν να διανύσουν 33 km σε 3 ώρες;', 5: 'Δελτίο Τύπου της ΕΜΕ: δύο χρυσά, τρία χάλκινα μετάλλια και μία εύφημη μνεία για την Ελλάδα στην 31η Βαλκανική Μαθηματική Ολυμπιάδα (Πλέβεν 2014).', 6: 'Σύνδεσμοι προς τα θέματα και τις λύσεις των προκριματικών διαγωνισμών μικρών και μεγάλων 2014 της Ελληνικής Μαθηματικής Εταιρείας.', 7: 'Σύνδεσμος προς την τελική βαθμολογία του «Αρχιμήδη» και του προκριματικού 2014 για τις ομάδες της ΒΜΟ και της ΒΜΟ Νέων.', 8: 'Η 55η Διεθνής Μαθηματική Ολυμπιάδα (IMO 2014) στο Κέιπ Τάουν της Νότιας Αφρικής: σύνδεσμος προς την ιστοσελίδα της διοργάνωσης.', 9: 'Σύνδεσμος προς την ιστοσελίδα των Μαθηματικών Ολυμπιάδων του Μπαγκλαντές, που συμμετέχει στη Διεθνή Μαθηματική Ολυμπιάδα από το 2005.', 10: 'Λίστα προτεινόμενων αγγλόγλωσσων βιβλίων για Μαθηματικές Ολυμπιάδες, ανά θεματική ενότητα, από το imomath.', 11: 'Σύνδεσμος προς τη συλλογή ανισοτήτων που προτάθηκαν στο περιοδικό «Crux Mathematicorum».', 12: 'Πρόβλημα ζυγίσεων της 7ης Πανενωσιακής Ολυμπιάδας (Κισινιόφ 1973): με τρεις ζυγίσεις ο ειδικός αποδεικνύει ποια από τα 14 νομίσματα είναι κάλπικα.', 13: 'Πρόβλημα της 6ης Πανενωσιακής Ολυμπιάδας: τετράγωνα συνολικού εμβαδού 1 χωρούν χωρίς επικάλυψη σε τετράγωνο εμβαδού 2.', 14: 'Πρόβλημα της 5ης Πανενωσιακής Ολυμπιάδας (Ρίγα 1971): με διαδοχικές μεταγγίσεις νερού μπορούμε να αδειάσουμε ένα από τρία δοχεία;', 15: 'Πρόβλημα της 13ης Πανενωσιακής Ολυμπιάδας (Τιφλίδα 1979): κοινοβούλιο όπου κάθε μέλος έχει το πολύ τρεις εχθρούς χωρίζεται σε δύο σώματα.', 16: 'Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 47ης Διεθνούς Μαθηματικής Ολυμπιάδας 2006.', 17: 'Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 48ης Διεθνούς Μαθηματικής Ολυμπιάδας 2007.', 18: 'Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 50ής Διεθνούς Μαθηματικής Ολυμπιάδας 2009.', 19: 'Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 49ης Διεθνούς Μαθηματικής Ολυμπιάδας 2008.', 20: 'Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 51ης Διεθνούς Μαθηματικής Ολυμπιάδας 2010.', 21: 'Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 52ης Διεθνούς Μαθηματικής Ολυμπιάδας 2011.', 22: 'Πρόβλημα από τα Romanian TST: αν οι μιγαδικοί z, v, w ικανοποιούν ένα κυκλικό σύστημα τριών εξισώσεων, τότε είναι πραγματικοί.', 23: 'Πρόβλημα της Ισπανικής Ολυμπιάδας 1988: γραφική παράσταση μιας συνάρτησης με ρίζες και εμβαδόν χωρίου χωρίς χρήση ολοκληρωμάτων.', 24: 'Παρουσίαση της επίσημης ιστοσελίδας των Διεθνών Μαθηματικών Ολυμπιάδων (IMO), www.imo-official.org.', 25: 'Δελτίο Τύπου της ΕΜΕ για τα πέντε μετάλλια (ένα χρυσό, ένα αργυρό, τρία χάλκινα) της ελληνικής ομάδας στην 30η Βαλκανική Μαθηματική Ολυμπιάδα 2013 στην Κύπρο.', 26: 'Δελτίο Τύπου της ΕΜΕ: δύο αργυρά, δύο χάλκινα και μία εύφημη μνεία για την ελληνική ομάδα στη 17η Βαλκανική Μαθηματική Ολυμπιάδα Νέων 2013 στην Αττάλεια.', 27: 'Αφίσα της 54ης Διεθνούς Μαθηματικής Ολυμπιάδας (IMO 2013) στην Κολομβία, με σύνδεσμο για την ιστοσελίδα της διοργάνωσης.', 28: 'Τα μετάλλια της 30ης Βαλκανικής Μαθηματικής Ολυμπιάδας (BMO 2013) στην Κύπρο, σε ενσωματωμένο έγγραφο.', 29: 'Οι συμμετέχουσες χώρες, σύνδεσμος για τα θέματα και επτά παραλειπόμενα της 30ης Βαλκανικής Μαθηματικής Ολυμπιάδας (Κύπρος, 30/6/2013).', 30: 'Αναλυτικός πίνακας βαθμολογιών ανά πρόβλημα των έξι Ελλήνων μαθητών στη 17η Βαλκανιάδα Νέων 2013: δύο αργυρά, δύο χάλκινα, μία εύφημη μνεία.', 31: 'Σύνδεσμος στο αρχείο θεμάτων της Ολλανδικής Μαθηματικής Ολυμπιάδας (Nederlandse Wiskunde Olympiade).', 32: 'Πρόβλημα: να βρεθεί το άθροισμα των ψηφίων του γινομένου A·2007, όπου ο A αποτελείται από 2007 μονάδες (Singapore MO 2007).', 33: 'Σύνδεσμοι στα αποτελέσματα της 14ης Κυπριακής Μαθηματικής Ολυμπιάδας 2013, ανά τάξη από Γ΄ Δημοτικού έως Γ΄ Λυκείου.', 34: 'Συλλογή προβλημάτων από τα τεύχη 427–438 του βιετναμέζικου περιοδικού Mathematics and Youth, στα αγγλικά και χωρίς λύσεις.', 35: 'Σύνδεσμοι στα θέματα και τις απαντήσεις της 14ης Κυπριακής Μαθηματικής Ολυμπιάδας 2013, ανά ομάδα τάξεων.', 36: 'Σύνδεσμος στην ιστοσελίδα της 30ής Βαλκανικής Μαθηματικής Ολυμπιάδας, που θα γινόταν στην Κύπρο από 28 Ιουνίου έως 3 Ιουλίου 2013.', 37: 'Ένα χρυσό και πέντε χάλκινα μετάλλια για φοιτητές του Μαθηματικού Πατρών στη 7η SEEMOUS 2013 στην Αθήνα· ο Σπ. Κακαρούμπας πρώτος.', 38: 'Σύνδεσμοι στα θέματα, τις λύσεις και τα αποτελέσματα της 7ης SEEMOUS 2013 (Ολυμπιάδα Μαθηματικών για φοιτητές της ΝΑ Ευρώπης).', 39: 'Σύνδεσμος στη σελίδα της 7ης Μαθηματικής Ολυμπιάδας φοιτητών Νοτιοανατολικής Ευρώπης (SEEMOUS 2013), στην Αθήνα.', 40: 'Ροδίτες μαθητές κέρδισαν αργυρά μετάλλια στους διαγωνισμούς «Ευκλείδης» και «Αρχιμήδης» 2013 της ΕΜΕ· άρθρο από το proodos.net.', 41: 'Δύο χρυσά (Π. Λώλας, Κ. Τσίνας) και ένα αργυρό (Ν. Αναγνώστου) για μαθητές από τα Τρίκαλα στον 30ό «Αρχιμήδη» 2013.', 42: 'Τηλεοπτικό πορτρέτο του Χάρη Τσαμπασίδη από το Λιτόχωρο, καταγεγραμμένο το 2013 λίγο πριν τις σπουδές του στο Κέμπριτζ.', 43: 'Ο Δημήτρης Μελάς, μαθητής ΣΤ΄ Δημοτικού, πήρε 1ο βραβείο στον «Ευκλείδη» Γ΄ Γυμνασίου και αργυρό μετάλλιο στον «Αρχιμήδη» μικρών.', 44: 'Η πλήρης λίστα βραβευθέντων μαθητών Γυμνασίου και Λυκείου στην 30ή Εθνική Μαθηματική Ολυμπιάδα «Ο Αρχιμήδης» (23/2/2013).', 45: 'Ανακοίνωση: η 30ή Εθνική Μαθηματική Ολυμπιάδα «Ο Αρχιμήδης» διεξάγεται το Σάββατο 23/2/2013 στο Νέο Χημείο, με τελετή βράβευσης την Κυριακή.', 46: 'Πρόβλημα από το Turkey TST 1996: στο ανάπτυγμα του γινομένου των παραγόντων (1+nx^(3^n)), n=1..1996, να βρεθεί ο συντελεστής a_1996.', 47: 'Λίστα συνδέσμων στα προβλήματα όλων των Διεθνών Μαθηματικών Ολυμπιάδων από το 1959 έως το 2008.', 48: 'Σύνδεσμος σε αρχείο με τα προβλήματα της Ιρλανδικής Μαθηματικής Ολυμπιάδας από το 1988 έως το 2012.', 49: 'Πρόβλημα (Malaysia 2010): σε ακολουθία με 1, 2 και κάθε επόμενο όρο ίσο με το άθροισμα των προηγούμενων, να βρεθεί ο 12ος όρος.'}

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
