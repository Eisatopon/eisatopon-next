"""md2: Μαθηματικοί διαγωνισμοί 7/2025–9/2025."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={7: 'Νεκρό περιεχόμενο: η βάση εξεταστικών της Bath είναι μόνο για φοιτητές/προσωπικό· όλοι οι σύνδεσμοι ανοίγουν την ίδια σελίδα εισόδου, η «ανά έτος με λύσεις» δομή δεν υπάρχει (κατάλοιπο ChatGPT)', 9: 'Διπλότυπο της md2#8 (ίδιο πρόβλημα σημείων πλέγματος· κομμένος τίτλος)', 35: 'Χωρίς μαθηματικό περιεχόμενο: μετάφραση σελίδας-αστείου του AoPS wiki για ιδιώτη ανήλικο μαθητή'}
DRAFT={19: 'ARML: 3 από τους 4 συνδέσμους του αρχείου 1973–2024 δεν έχουν διεύθυνση (επικόλληση από ChatGPT), οπότε το υποσχόμενο αρχείο λείπει'}
DELS=dict(SKIP)
EXTDEL={'3039242134869442606': 'md1#23 Χειρότερο διπλότυπο της md2#1 (Náboj: η md1#23 έχει μόνο 2019–2026 με γενικό σύνδεσμο στο archive· η md2#1 έχει άμεσους συνδέσμους για 2005–2026)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md2_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md2_img.json')).items()}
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
TITLE={0: 'Ισόπλευρο τρίγωνο, συμμετρία και μετατόπιση κατά 9: βρείτε την περίμετρο', 1: 'International Mathematical Competition Náboj Math: Όλα τα Αρχεία Προβλημάτων & Λύσεων (2005–2026)', 2: 'Αφαίρεση αλάτων με ξίδι: πόσο νερό χρειάζεται αν έχουμε διάλυμα 40% αντί για 10%;', 3: 'Πρώτο δεκαδικό ψηφίο του (√2+√3) υψωμένου στη 10^9', 4: 'Μεταφορική Ικανότητα Πλοίου Εμπορευμάτων στην Επιστροφή', 5: 'Ισότητα αθροισμάτων δυνάμεων του 2', 6: 'Μετρώντας τα 1 στα Δυαδικά: Από το 0 έως το 63 και πιο πέρα', 8: 'Ευθεία και σημεία πλέγματος: ποια είναι η μέγιστη τιμή του a;', 10: 'Διάμεσος αθροίσματος 49 διαδοχικών ακεραίων', 11: 'Berkeley Math Tournament (BMT) & Berkeley mini Math Tournament (BmMT)', 12: 'Μια ένδειξη μπρος–πίσω: ποια είναι τα ψηφία;', 13: 'Η ακολουθία «αφαίρεσης μέγιστου τετραγώνου»', 14: 'Πράξεις ♢ – ♡ και λογάριθμοι', 15: 'Κύκλοι Επαφής Τόρου με Σφαίρα — Αναλυτική Λύση & GeoGebra', 16: 'Επαναλαμβανόμενη αντικατάσταση υγρού σε καλοριφέρ', 17: 'Putnam Exam 1999 Problem A1 – Math Contest Challenge', 18: 'Επαναλαμβανόμενα δεκαδικά και σχέσεις ψηφίων', 20: 'Το Παιδί μου Είναι Χαρισματικό στα Μαθηματικά… Τι Κάνουμε Τώρα; 🧩✨', 21: 'Αριθμός διαφορετικών διαδρομών σε καρτεσιανό πλέγμα', 22: 'Υπόλοιπα διαίρεσης και σύνθετοι διαιρέτες 🔢', 23: 'Διακρίσεις για την Κύπρο στον Διεθνή Μαθηματικό Διαγωνισμό VIMC 2025 🏅', 24: 'Το Κυνήγι της Τίγρης: Μια Πρόκληση Πιθανοτήτων από τον Παγκόσμιο Διαγωνισμό Μαθηματικών Alibaba', 25: 'Πρόβλημα Βοδιών και Αγελάδων', 26: 'Putnam Exam 1996 Problem B2 – Math Contest Challenge', 27: 'Ο Χρυσός Λόγος και μια Απρόσμενη Ταυτότητα', 28: 'Χρωματισμένοι κύκλοι μέσα σε κύκλο', 29: 'Διπλώσεις ταινίας 1024×1', 30: 'Ακολουθίες τύπου K σε πλέγμα 8 × 8 – Θέμα εξετάσεων Πεκίνου 2025', 31: 'Putnam Exam 1994 Problem B3 – Math Contest Challenge', 32: 'Μοίρασμα καραμελών σε παιδιά', 33: 'IMB 2025 – International Math Bowl | Παγκόσμιος Διαδικτυακός Μαθηματικός Διαγωνισμός', 34: 'Η Ακολουθία που Διαιρεί τον Εαυτό της', 36: 'Ρολόι που χάνει χρόνο – Υπολογισμός διόρθωσης', 37: 'Μήλα και Αχλάδια σε Δύο Οπωρώνες', 38: 'Τετραπλή ρίζα μιγαδικού αριθμού', 39: '🏀 Το Μυστήριο με τις Μπάλες του Καταστήματος Παιχνιδιών 🎯', 40: 'Ένας Τριψήφιος με Ιδιαίτερη Ιδιότητα', 41: 'Υπολογισμός Όγκου με Περιστροφή Τριγωνικής Περιοχής', 42: 'Μαθηματικός Διαγωνισμός του Πανεπιστημίου του Χιούστον – Θέματα προηγούμενων ετών (2006–2026)', 43: '32nd International Mathematics Competition (IMC) 2025 – ΤΑ ΘΕΜΑΤΑ και οι Ελληνικές Επιτυχίες', 44: 'Putnam Exam 1989 Problem A3 – Math Contest Challenge', 45: 'Ύψος Βάζου ανάμεσα σε Ράφια', 46: 'Θέματα του Διαγωνισμού Μαθηματικών του Πανεπιστημίου του Maryland (1997–2026)', 47: 'Περίμετρος Ορθογωνίου και Έλλειψη με Εστιακά Σημεία στις Κορυφές', 48: 'Πρόβλημα 21 – AMC 8 του 2025', 49: 'Η Συμφωνία των 34 Μιγαδικών Ριζών'}
D={0: 'Ισόπλευρο τρίγωνο ABC πάνω στον άξονα x, συμμετρία ως προς τον y και μετατόπιση κατά 9: από την κοινή περιοχή πλευράς 1 βρίσκουμε την περίμετρο.', 1: 'Σύνδεσμοι προς τα επίσημα αρχεία προβλημάτων και λύσεων του διεθνούς ομαδικού διαγωνισμού Náboj Math, ένας για κάθε έτος από το 2005.', 2: 'Μείγμα αφαλάτωσης για μηχανή καφέ: πόσα μέρη νερού χρειάζονται με διάλυμα ξιδιού 40% για να πετύχουμε τη συγκέντρωση της συνταγής με ξίδι 10%;', 3: 'Ποιο είναι το πρώτο ψηφίο μετά την υποδιαστολή του αριθμού (√2+√3) υψωμένου στη δύναμη 10^9; Ένα κλασικό πρόβλημα με συζυγείς ριζικές παραστάσεις.', 4: 'Πλοίο μεταφέρει αιθανόλη, πετρέλαιο και υδράργυρο με όρια χωρητικότητας· από τα 85 τόνους του πρώτου ταξιδιού βρίσκουμε το φορτίο της επιστροφής.', 5: 'Να αποδειχθεί ότι αν 2^a+2^b=2^c+2^d για φυσικούς αριθμούς a, b, c, d, τότε a+b=c+d, με χρήση της μοναδικότητας της δυαδικής γραφής.', 6: 'Πόσοι άσσοι χρειάζονται για να γραφούν σε δυαδική μορφή όλοι οι ακέραιοι από 0 έως 63 και, γενικά, από 0 έως 2^n−1;', 8: 'Η ευθεία y=mx+2 δεν περνά από σημείο πλέγματος με 0<x≤100 για κάθε m με 1/2<m<a: ποια είναι η μέγιστη τιμή του a; Πρόβλημα πολλαπλής επιλογής.', 9: 'Η ευθεία y=mx+2 δεν περνά από σημείο πλέγματος με 0<x≤100 για όλα τα m με 1/2<m<a: ποια είναι η μέγιστη δυνατή τιμή του a;', 10: 'Το άθροισμα 49 διαδοχικών ακεραίων είναι 7^5. Ποια είναι η διάμεσός τους; Σύντομο πρόβλημα πολλαπλής επιλογής με δυνάμεις του 7.', 11: 'Σύνδεσμοι προς τα αρχεία του Berkeley Math Tournament (BMT) και του BmMT από το 2012, με προβλήματα και λύσεις σε PDF για όλους τους γύρους.', 12: 'Ο μετρητής μιλίων δείχνει abc στην αρχή και cba στο τέλος ενός ταξιδιού με 55 μίλια/ώρα· βρίσκουμε τα ψηφία και την τιμή του 2a²+b²+c².', 13: 'Ακολουθία που αφαιρεί κάθε φορά το μεγαλύτερο τέλειο τετράγωνο: ποιο είναι το ψηφίο των μονάδων του μικρότερου n που δίνει ακολουθία 8 αριθμών;', 14: 'Πρόβλημα του AMC 12A 2019 με τις πράξεις ♢ και ♡ που ορίζονται με λογαρίθμους βάσης 7 και ζητά τον log₇(a₂₀₁₉) στρογγυλοποιημένο.', 15: 'Τόρος με ακτίνες 6 και 3 εφάπτεται εσωτερικά και εξωτερικά σε σφαίρα ακτίνας 11: η διαφορά των ακτίνων των κύκλων επαφής, με λύση και αρχείο GeoGebra.', 16: 'Από καλοριφέρ 16 λίτρων με νερό αφαιρούνται τέσσερις φορές 4 λίτρα και αντικαθίστανται με αντιψυκτικό: τι μέρος του τελικού μείγματος είναι νερό;', 17: 'Πρόβλημα A1 του διαγωνισμού Putnam 1999: υπάρχουν πολυώνυμα f, g, h ώστε το |f(x)|−|g(x)|+h(x) να δίνει μια συγκεκριμένη κατά τμήματα συνάρτηση;', 18: 'Περιοδικός δεκαδικός αριθμός D με μη επαναλαμβανόμενα ψηφία P και περίοδο Q: ποια από τις πέντε προτεινόμενες σχέσεις είναι λανθασμένη;', 19: 'Γνωριμία με τον διαγωνισμό ARML των ΗΠΑ, τους γύρους του (Team, Power, Individual, Relay) και συλλογές παλαιών θεμάτων ARML και NYSML.', 20: 'Πέντε πρακτικές συμβουλές για γονείς μαθηματικά χαρισματικών παιδιών: ενθάρρυνση, διαγωνισμοί της ΕΜΕ, συνεργασία με το σχολείο, ισορροπία και τεχνολογία.', 21: 'Σωματίδιο κινείται από το (0,0) στο (5,5) με βήματα δεξιά, πάνω ή διαγώνια, χωρίς στροφές ορθής γωνίας: πόσες είναι οι διαφορετικές διαδρομές;', 22: 'Ο P διαιρείται με τον D με πηλίκο Q και υπόλοιπο R, και ο Q με τον D′: ποιο είναι το υπόλοιπο της διαίρεσης του P με τον DD′;', 23: 'Η κυπριακή αποστολή στον διαγωνισμό VIMC 2025 στο Βιετνάμ κατέκτησε αργυρό και χάλκινα μετάλλια, επαίνους και αργυρό στον ομαδικό διαγωνισμό.', 24: 'Πρόβλημα πιθανοτήτων από τον προκριματικό γύρο του Alibaba 2022: πόσα κουτιά γάλακτος χρειάζονται κατά μέσο όρο για να συλλεχθεί η φράση 虎虎生威;', 25: 'Με 1000 δολάρια αγοράζονται βόδια προς 25 και αγελάδες προς 26 δολάρια: πόσες λύσεις έχει η εξίσωση 25s + 26c = 1000 σε θετικούς ακεραίους;', 26: 'Putnam 1996 B2: να αποδειχθεί ότι το γινόμενο 1·3·5···(2n−1) βρίσκεται ανάμεσα σε δύο εκθετικές παραστάσεις με βάση (2n∓1)/e.', 27: 'Ένα τμήμα χωρίζεται κατά τη χρυσή τομή με λόγο R· να υπολογιστεί μια παράσταση με εκθέτες του R, με πέντε επιλογές.', 28: 'Μέσα σε μεγάλο κύκλο υπάρχουν μικρότεροι λευκοί και σκιασμένοι κύκλοι σε τετραγωνισμένο πλέγμα: ποιο κλάσμα του κύκλου είναι σκιασμένο;', 29: 'Ταινία 1024×1 διπλώνεται δέκα φορές από δεξιά προς τα αριστερά: πόσα τετράγωνα βρίσκονται κάτω από το αρχικό 942ο; Θέμα AIME 2004.', 30: 'Ακολουθίες σημείων στο πλέγμα 8×8 με βήματα (3,4) ή (4,3): τρία ερωτήματα από τις εξετάσεις του Πεκίνου του 2025.', 31: 'Putnam 1994 B3: για ποιους πραγματικούς k κάθε θετική συνάρτηση με f′(x) > f(x) ξεπερνά τελικά την e^{kx};', 32: 'Με πόσους τρόπους μοιράζονται k καραμέλες σε n παιδιά, όταν κάθε παιδί παίρνει το πολύ δύο; Άθροισμα τιμών f(2006,k), από το CMO 2006.', 33: 'Το International Math Bowl: δωρεάν διαδικτυακός ομαδικός διαγωνισμός με ανοιχτό γύρο 25 ερωτήσεων και τελικό buzzer για τις 32 καλύτερες ομάδες.', 34: 'Ακολουθία με a₁ = 2, a₂ = 3 και aₙ = aₙ₋₁/aₙ₋₂: ποια είναι η τιμή του a₂₀₀₆; Πρόβλημα πολλαπλής επιλογής.', 35: 'Η ιστορία πίσω από το σχολικό αστείο «Wam Sang», που προέκυψε από την αντιστροφή των αρχικών ενός μαθητή σε πρόβλημα διαγωνισμού.', 36: 'Ένα ρολόι χάνει 2½ λεπτά την ημέρα: πόση διόρθωση χρειάζεται όταν δείχνει 9 π.μ. στις 21 Μαρτίου, αν ρυθμίστηκε στις 15 Μαρτίου;', 37: 'Δύο οπωρώνες με 65% και 45% μηλιές, και 53% συνολικά: τι ποσοστό των δέντρων βρίσκεται στον πρώτο οπωρώνα;', 38: 'Η τετραπλή τετραγωνική ρίζα του (−1 − √3 i)/2 γράφεται στη μορφή (√a + √b + i√c − i√d)/e: να βρεθεί το 2a + b + 2c + d + e.', 39: 'Δέκα κουτιά με ίσο αριθμό μπαλών, πωλήσεις x, 2x, …, 10x και 370 μπάλες που απέμειναν: πόσες μπάλες είχε αρχικά κάθε κουτί;', 40: 'Να βρεθεί ο τριψήφιος abc για τον οποίο ο διψήφιος ac είναι ίσος με το 12% του abc.', 41: 'Η τριγωνική περιοχή |8 − x| + y ≤ 10, 3y − x ≥ 15 περιστρέφεται γύρω από την ευθεία 3y − x = 15: ο όγκος του στερεού, με λύση του Κ. Δόρτσιου.', 42: 'Σύνδεσμοι στα θέματα και στα αποτελέσματα του Μαθηματικού Διαγωνισμού του Πανεπιστημίου του Χιούστον, ανά έτος από το 2006.', 43: 'Τα αποτελέσματα των Ελλήνων φοιτητών στον 32ο IMC 2025 (Βουλγαρία) ανά πανεπιστήμιο και τα δέκα προβλήματα του διαγωνισμού στα ελληνικά.', 44: 'Putnam 1989 A3: να αποδειχθεί ότι κάθε ρίζα της εξίσωσης 11z¹⁰ + 10iz⁹ + 10iz − 11 = 0 έχει μέτρο 1.', 45: 'Δύο ράφια σε ύψη √20 + √5 και √45 + √80: ποιο από τα πέντε δοσμένα μήκη μπορεί να είναι το ύψος του βάζου ανάμεσά τους;', 46: 'Ο Διαγωνισμός Μαθηματικών του Πανεπιστημίου του Maryland για μαθητές λυκείου: δομή σε δύο μέρη, βαθμολόγηση, διακρίσεις και αρχείο θεμάτων.', 47: 'Ορθογώνιο με εμβαδόν 2006 και έλλειψη με εμβαδόν 2006π που περνά από τα A, C με εστίες τα B, D: πόση είναι η περίμετρος; Θέμα AMC 12 του 2006.', 48: 'AMC 8 2025, πρόβλημα 21: οι τάξεις 1–7 τοποθετούνται σε συνδεδεμένα pods ώστε γειτονικές τάξεις να διαφέρουν τουλάχιστον κατά 2· βρείτε το C + E + F.', 49: 'Οι 34 ρίζες του (1 + x + ⋯ + x¹⁷)² − x¹⁷ σε πολική μορφή: να βρεθεί το άθροισμα των πέντε μικρότερων ορισμάτων a₁, …, a₅.'}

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
        c,_nt=re.subn(r'(<table\b.*?</table>)',r'<div style="overflow-x:auto;word-break:normal;overflow-wrap:normal;">\1</div>',c,flags=re.S)
    _m1=re.search(r'<img\b[^>]*>',c)
    if _m1 and 'fetchpriority' not in _m1.group(0):
        _t=re.sub(r'\s+loading="[^"]*"','',_m1.group(0));_t=_t[:4]+' loading="eager" fetchpriority="high"'+_t[4:]
        c=c[:_m1.start()]+_t+c[_m1.end():]
    if k==1: c=c.replace('2005–2025','2005–2026')
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
