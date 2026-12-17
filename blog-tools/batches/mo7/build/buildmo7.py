"""mo7: Μαθηματικές Ολυμπιάδες 2/2023–7/2023."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={6: 'Το μόνο περιεχόμενο είναι αρχείο Google Drive που είναι ιδιωτικό (401, απαιτεί σύνδεση)', 48: 'Νεκρός κύριος σύνδεσμος: το PDF του βιβλίου (salvemini.na.it) δίνει 404', 17: 'Χειρότερο διπλότυπο της mo7#45 (ίδιο αρχείο IMO 2017 Shortlist· η #45 έχει ενσωματωμένο PDF)'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'784740465018213505': 'mo6#31 Χειρότερο διπλότυπο της mo7#36 (ίδιο PDF The IMO Compendium· η mo7#36 έχει σωστό υπότιτλο και ελληνική λεζάντα)', '6475604297665352072': 'mo6#45 Χειρότερο διπλότυπο της mo7#3 (μόνο το PDF των θεμάτων IMO 2023· η mo7#3 έχει πλήρες κείμενο)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo7_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo7_img.json')).items()}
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
TITLE={0: 'Η Υποδοχή της Εθνικής μας ομάδας Μαθηματικών (φωτογραφίες)', 1: 'Canada IMO Training: 2023 Winter Camp', 2: 'Θρίαμβος στην IMO 2023: η Ελλάδα 6η στην Ευρωπαϊκή Ένωση με ένα χρυσό, ένα αργυρό και τρία χάλκινα', 3: 'International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ', 4: '🏅 Singapore Mathematical Olympiad 2010, Problem 3', 5: '27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - ΤΑ ΘΕΜΑΤΑ', 7: 'International Mathematical Olympiad 1969: Longlists Problems (pdf)', 8: '3 αργυρά και 3 χάλκινα μετάλλια για την ομάδα μας στη Βαλκανική Μαθηματική Ολυμπιάδα 2023', 9: '40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ', 10: 'Shortlisted problems for the Junior Balkan Mathematics Olympiad 2016', 11: 'ΘΕΜΑΤΑ ΚΑΙ ΛΥΣΕΙΣ της 24ης ΚΥΠΡΙΑΚΗΣ ΜΑΘΗΜΑΤΙΚΗΣ ΟΛΥΜΠΙΑΔΑΣ 2023', 12: 'International Mathematical Olympiad 1967: Longlists Problems (pdf)', 13: 'IMO 2019: Shortlisted Problems with solutions (pdf)', 14: 'International Mathematical Olympiad: τα προβλήματα και οι προτείνοντες ανά έτος (1959 - 2022)', 15: 'International Mathematical Olympiad 1966: Longlists Problems (pdf)', 16: 'IMO 2018: Shortlisted Problems with solutions (pdf)', 18: 'IMO 2016: Shortlisted Problems with solutions (pdf)', 19: 'International Mathematical Olympiad (IMO): Χώρες, ημερομηνίες και αναφορές αρχηγών (1967 - 2025)', 20: 'Welcome to the European Girls’ Mathematical Olympiad EGMO 2023 in Portorož, Slovenia!', 21: 'IMO 2015: Shortlisted Problems with solutions (pdf)', 22: 'IMO 2014: Shortlisted Problems with solutions (pdf)', 23: 'IMO 2013: Shortlisted Problems with solutions (pdf)', 24: 'European Girls Mathematical Olympiad (EGMO) 2023 - Portoroz, Slovenia - ΤΑ ΘΕΜΑΤΑ', 25: 'IMO 2012: Shortlisted Problems with solutions (pdf)', 26: 'IMO 2011: Shortlisted Problems with solutions (pdf)', 27: 'IMO 2010: Shortlisted Problems with solutions (pdf)', 28: '1988 IMO Question Six - Solving the Hardest Problem on the Hardest Test', 29: 'IMO 2009: Shortlisted Problems with solutions (pdf)', 30: 'IMO 2008: Shortlisted Problems with solutions (pdf)', 31: 'IMO 2007: Shortlisted Problems with solutions (pdf)', 32: 'IMO 2006: Shortlisted Problems with solutions (pdf)', 33: 'IMO 2005: Shortlisted Problems with solutions (pdf)', 34: 'Αποτελέσματα επιλογής για την 40η Βαλκανική Μαθηματική Ολυμπιάδα (BMO 2023) και την 27η JBMO 2023', 35: '🏆 144 Μαθηματικά Προβλήματα – Mathematics and Youth (Issues 475–486)', 36: 'The IMO Compendium: Problems Suggested for the International Mathematical Olympiads (1959–2004)', 37: '🏅 Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [6]', 38: 'IMO 2001: Shortlisted Problems with solutions (pdf)', 39: '🏅 Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5]', 40: 'Math Olympiads for Elementary and Middle Schools (MOEMS) - Problem of the Week (9/19/22)', 41: 'IMO 1995: Shortlisted Problems with solutions (pdf)', 42: 'ΑΠΟΤΕΛΕΣΜΑΤΑ - ΘΕΜΑΤΑ & ΛΥΣΕΙΣ 40ης ΕΘΝΙΚΗΣ ΜΑΘΗΜΑΤΙΚΗΣ ΟΛΥΜΠΙΑΔΑΣ «Ο ΑΡΧΙΜΗΔΗΣ» 18/2/2023', 43: 'Math Olympiads for Elementary and Middle Schools (MOEMS) - Problem of the Week (9/12/22)', 44: '🏅 Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2]', 45: 'IMO 2017: Shortlisted Problems with solutions (pdf)', 46: 'The Irish Mathematical Olympiad (IrMO): Notes and Problem Sets - Inequalities', 47: 'Collected Irish Mathematical Olympiad (IrMO) Problems 1988 - 2014 (pdf)', 49: 'ΙΣΤΟΣΕΛΙΔΑ: 64th International Mathematical Olympiad (July 2-13, 2023)'}
D={0: 'Η υποδοχή της ελληνικής ομάδας της 64ης IMO στο αεροδρόμιο, με πίνακα διακρίσεων: ένα χρυσό, ένα αργυρό, τρία χάλκινα μετάλλια και μία εύφημη μνεία.', 1: 'Σημειώσεις και διαγωνίσματα προσομοίωσης από το χειμερινό καμπ προετοιμασίας της καναδικής ομάδας για την IMO 2023, σε αρχεία pdf.', 2: 'Οι επιδόσεις της Ελλάδας στη Διεθνή Μαθηματική Ολυμπιάδα 2023 στην Ιαπωνία: ένα χρυσό, ένα αργυρό, τρία χάλκινα μετάλλια και μία εύφημη μνεία.', 3: 'Τα έξι προβλήματα της 64ης Διεθνούς Μαθηματικής Ολυμπιάδας (IMO 2023, Ιαπωνία) σε ελληνική μετάφραση, με σύνδεσμο στο επίσημο pdf.', 4: 'Πρόβλημα 3 της Μαθηματικής Ολυμπιάδας της Σιγκαπούρης 2010: πρώτοι αριθμοί σε αριθμητική πρόοδο 15 όρων και διαφορά μεγαλύτερη από 30000.', 5: 'Τα τέσσερα θέματα της 27ης Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων (JBMO 2023) στα ελληνικά: θεωρία αριθμών, ανισότητα, παιχνίδι και γεωμετρία.', 6: 'Τα προτεινόμενα προβλήματα (longlist) της Διεθνούς Μαθηματικής Ολυμπιάδας του 1979 σε αρχείο pdf.', 7: 'Τα προτεινόμενα προβλήματα (longlist) της Διεθνούς Μαθηματικής Ολυμπιάδας του 1969 σε αρχείο pdf, με πηγή το AoPS.', 8: 'Τα αναλυτικά αποτελέσματα της 40ής Βαλκανικής Μαθηματικής Ολυμπιάδας 2023, όπου η ελληνική ομάδα κέρδισε τρία αργυρά και τρία χάλκινα μετάλλια.', 9: 'Τα τέσσερα θέματα της 40ής Βαλκανικής Μαθηματικής Ολυμπιάδας 2023 στα ελληνικά, με τη χώρα που πρότεινε κάθε πρόβλημα.', 10: 'Τα προκριθέντα προβλήματα (shortlist) της Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων 2016 σε pdf, με σύνδεσμο από την εικόνα.', 11: 'Θέματα και λύσεις της 24ης Κυπριακής Μαθηματικής Ολυμπιάδας 2023 για όλες τις τάξεις, από τη Γ΄ Δημοτικού έως τη Γ΄ Λυκείου, σε pdf.', 12: 'Τα προτεινόμενα προβλήματα (longlist) της Διεθνούς Μαθηματικής Ολυμπιάδας του 1967 σε αρχείο pdf, με πηγή το AoPS.', 13: 'Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2019 μαζί με τις λύσεις τους, σε αρχείο pdf.', 14: 'Κατάλογος των προβλημάτων της IMO από το 1959 έως το 2022, με τον προτείνοντα και τη χώρα κάθε προβλήματος και συνδέσμους στο AoPS.', 15: 'Τα προτεινόμενα προβλήματα (longlist) της Διεθνούς Μαθηματικής Ολυμπιάδας του 1966 σε αρχείο pdf, με πηγή το AoPS.', 16: 'Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2018 μαζί με τις λύσεις τους, σε αρχείο pdf.', 17: 'Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2017 με λύσεις, σε pdf που ανοίγει από την εικόνα.', 18: 'Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2016 με λύσεις, σε pdf που ανοίγει από την εικόνα.', 19: 'Πίνακας των Διεθνών Μαθηματικών Ολυμπιάδων από το 1967 με χώρα, ημερομηνίες και συνδέσμους στις αναφορές του αρχηγού της βρετανικής ομάδας.', 20: 'Βίντεο καλωσορίσματος για την Ευρωπαϊκή Μαθηματική Ολυμπιάδα Κοριτσιών (EGMO) 2023 στο Πορτορόζ της Σλοβενίας.', 21: 'Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2015 μαζί με τις λύσεις τους, σε αρχείο pdf.', 22: 'Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2014 μαζί με τις λύσεις τους, σε αρχείο pdf.', 23: 'Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2013 μαζί με τις λύσεις τους, σε αρχείο pdf.', 24: 'Τα θέματα της EGMO 2023 (Πορτορόζ, Σλοβενία) στα ελληνικά, σε αρχεία pdf για την πρώτη και τη δεύτερη ημέρα του διαγωνισμού.', 25: 'Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2012 και τις λύσεις τους, σε αρχείο pdf.', 26: 'Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2011 και τις λύσεις τους, σε αρχείο pdf.', 27: 'Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2010 και τις λύσεις τους, σε αρχείο pdf.', 28: 'Απόσπασμα άρθρου που λύνει το περίφημο Πρόβλημα 6 της IMO 1988 μόνο με άλγεβρα λυκείου, με σύνδεσμο προς το πλήρες κείμενο.', 29: 'Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2009 και τις λύσεις τους, σε αρχείο pdf.', 30: 'Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2008 και τις λύσεις τους, σε αρχείο pdf.', 31: 'Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2007 και τις λύσεις τους, σε αρχείο pdf.', 32: 'Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2006 και τις λύσεις τους, σε αρχείο pdf.', 33: 'Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2005 και τις λύσεις τους, σε αρχείο pdf.', 34: 'Τα αποτελέσματα επιλογής των μαθητών της Ελλάδας για τη Βαλκανική Μαθηματική Ολυμπιάδα 2023 και τη Βαλκανική Ολυμπιάδα Νέων 2023, σε pdf.', 35: 'Συλλογή 144 προβλημάτων από τα τεύχη 475–486 του περιοδικού Mathematics and Youth, σε Άλγεβρα, Γεωμετρία, Θεωρία Αριθμών, Ανάλυση και Συνδυαστική.', 36: 'Σύνδεσμος προς το βιβλίο The IMO Compendium με τα προτεινόμενα προβλήματα των Διεθνών Μαθηματικών Ολυμπιάδων 1959–2004.', 37: 'Έκτο τεστ εξάσκησης για τον «Αρχιμήδη», με τέσσερα θέματα: ανισότητες, κάλυψη τετραγώνου, εξάγωνο και υποσύνολα με άθροισμα πολλαπλάσιο του 2017.', 38: 'Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2001 και τις λύσεις τους, σε αρχείο pdf.', 39: 'Πέμπτο τεστ εξάσκησης για τον «Αρχιμήδη», με σύστημα εξισώσεων, γεωμετρική ανισότητα, μεταθέσεις και πρόβλημα αθροισμάτων σε σύνολο ακεραίων.', 40: 'Πρόβλημα της εβδομάδας του MOEMS: σε ποια στήλη εμφανίζεται ο αριθμός 1000 όταν οι φυσικοί γράφονται σε επτά στήλες.', 41: 'Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 1995 και τις λύσεις τους, σε σαρωμένο αρχείο pdf.', 42: 'Αποτελέσματα, θέματα και λύσεις της 40ής Εθνικής Μαθηματικής Ολυμπιάδας «Ο Αρχιμήδης» (18/2/2023) για Γυμνάσιο και Λύκειο, σε pdf.', 43: 'Πρόβλημα της εβδομάδας του MOEMS: πόσα από τα κυβάκια ενός βαμμένου κύβου 4×4×4 δεν έχουν καθόλου μπογιά.', 44: 'Δεύτερο τεστ εξάσκησης για τον «Αρχιμήδη», με αλγεβρική παράσταση, ισόπλευρο τρίγωνο, ανισότητα και την εξίσωση x³+3367=2ⁿ.', 45: 'Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2017 και τις λύσεις τους, σε αρχείο pdf.', 46: 'Σημειώσεις της Ιρλανδικής Μαθηματικής Ολυμπιάδας για ανισότητες: τριγωνομετρικές ταυτότητες, γεωμετρικές και αλγεβρικές ανισότητες.', 47: 'Συλλογή με τα προβλήματα της Ιρλανδικής Μαθηματικής Ολυμπιάδας (IrMO) από το 1988 έως το 2014, σε αρχείο pdf.', 48: 'Σύνδεσμος προς το βιβλίο Problem-Solving Strategies με στρατηγικές επίλυσης προβλημάτων για μαθηματικούς διαγωνισμούς, σε pdf.', 49: 'Σύνδεσμος προς την επίσημη ιστοσελίδα της 64ης Διεθνούς Μαθηματικής Ολυμπιάδας, που έγινε στις 2–13 Ιουλίου 2023.'}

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
