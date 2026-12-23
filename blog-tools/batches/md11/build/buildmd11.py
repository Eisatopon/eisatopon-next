"""md11: Μαθηματικοί διαγωνισμοί 11/2022–3/2023."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={3: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι AMC 2020 (intereseducation.com) δίνουν 404· η AMT δεν διαθέτει δωρεάν τα παλιά θέματα', 13: 'Νεκρό περιεχόμενο: όλοι οι σύνδεσμοι AMC 2018 (intereseducation.com) δίνουν 404', 10: 'Διπλότυπο της md10#30 (AMC 2019· οι σύνδεσμοι της #10 δίνουν 404)', 23: 'Νεκρό περιεχόμενο: οι 5 σύνδεσμοι επιτυχόντων Θαλή 2022–23 (hms.gr/?q=node/1900–1904) ανακατευθύνονται στην αρχική', 24: 'Διπλότυπο της md11#23 με τους ίδιους νεκρούς συνδέσμους (επιτυχόντες Θαλή 2022–23)', 18: 'Διπλότυπο της md11#8 (μόνο η αφίσα του 5ου Πυθαγόρα· η #8 έχει αφίσα + πρόγραμμα)', 35: 'Διπλότυπο της md10#13 (ίδιο αρχείο Drive ARML)', 37: 'Διπλότυπο της md3#30 (Berkeley Math Circle)', 40: 'Διπλότυπο της md6#19 (Stanford Math Tournament)', 49: 'Διπλότυπο της md6#12 (αρχείο Putnam)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md11_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/md11_img.json')).items()}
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
        if s=='$R$' and not re.search(r'(υπολογ|βρ[εείήο]|βρεθ|τιμή του|τιμή της|find|compute)[^$]{0,25}$',m.string[max(0,m.start()-40):m.start()]) and re.search(r'(στο|στον|του|το|σε όλο το|on|over|in|σύνολο|υποσύνολο του|από το|πραγματικών αριθμών|τιμές του)(\s|&nbsp;|<span>)*$',m.string[max(0,m.start()-40):m.start()]): s='$\\mathbb{R}$'
        return s
    return re.sub(r'\$[^$<]{1,300}\$',fx,c)
TITLE={0: '🏅 Διαγωνισμοί: Σημεία τομής πλευρών και διαγωνίων κυρτού δεκαγώνου', 1: 'Hong Kong Mathematics Kangaroo Contest: Past Problems & Answers (2019 - 2022)', 2: 'Past Test Papers - Kangaroo Math Questions and Solutions (2009 - 2022)', 4: 'SEEMOUS 2023: Διάκριση για το Τμήμα Μαθηματικών του Ε.Κ.Π.Α.', 5: 'Canadian Math Challengers Society Exam Archive 2005 - 2019 (pdf)', 6: 'ΒΙΒΛΙΟ: Μαθηματικοί Διαγωνισμοί για Μαθητές Γυμνασίου (pdf)', 7: 'Τιμή αριθμητικής παράστασης', 8: '5ος Διαγωνισμός Μαθηματικών Ικανοτήτων «ΠΥΘΑΓΟΡΑΣ», Σάββατο 11-3-2023 (ηλεκτρονικά)', 9: '🏅 Διαγωνισμοί: 4000 υποψήφιοι', 11: '📐 Ίχνος σαλιγκαριού: ένα σαλιγκάρι ξεκινά από την αρχή των αξόνων', 12: '🏅 Δοκιμασία εισαγωγής μαθητών στα ΠΡΟΤΥΠΑ ΠΕΙΡΑΜΑΤΙΚΑ ΓΥΜΝΑΣΙΑ (2013)', 14: '🏅 Κόκκινο ορθογώνιο: Η ακτίνα των κύκλων είναι 4 cm', 15: 'Τέσσερις καρδούλες', 16: 'Σχολιασμός επιλεγμένων θεμάτων από τον διαγωνισμό «ΠΥΘΑΓΟΡΑΣ»', 17: '🏅 Εργάτες, widgets και whoosits (AIME 2007 II, Πρόβλημα 4)', 19: '🧮 Άλγεβρα: Τιμή p(10)', 20: '🏅 Γωνία θέασης: Ο Άγγελος βλέπει μια ταινία στον κινηματογράφο', 21: '🏅 Άθροισμα 365: Στην παρακάτω λίστα, κάθε θετικός ακέραιος εμφανίζεται επτά φορές ακριβώς', 22: '🏅 Δύο σχήματα από τα ίδια πέντε κομμάτια: Διαφορά περιμέτρων (Kangaroo 2012)', 25: '🏅 Διαγωνισμοί: Τεστ 20 προβλημάτων με συνολικά 13 βαθμούς', 26: '🏅 Διαγωνισμοί: Ορθογώνια στις κορυφές και μήκος της χοντρής γραμμής', 27: 'Ε.Μ.Ε. Παράρτημα Μαγνησίας: 12ος Διαγωνισμός «Ο Ευκλείδης για την Α΄» 2023 - Θέματα και λύσεις', 28: '🧮 Άλγεβρα: Τρία πολυώνυμα', 29: 'Αριθμός 2581953764', 30: '🏅 Διαγωνισμοί: Η λέξη BENJAMIN ως αριθμός διαιρετός με το 3', 31: '🏅 Στόχος: Ο Μάριος παίρνει έναν κύκλο - στόχο και τον χωρίζει στη μέση', 32: 'Εξαντλημένος Γιάννης', 33: 'Κανονικό 13 - γωνο', 34: 'Παράρτημα Κεντρικής Μακεδονίας ΕΜΕ - Μαθήματα προετοιμασίας για τους Μαθηματικούς Διαγωνισμούς', 36: 'Αντίστροφες συντεταγμένες', 38: 'Columbus State University Mathematics Tournament - Previous Math Contests (1993 - 2022)', 39: '🏅 Διαγωνισμοί: Ο μικρότερος αριθμός σχημάτων που επέλεξε η Ιουλιανή', 41: 'Κοχλίας του Pascal: ποια ευθεία είναι ο άξονας y΄y;', 42: '🏅 Διαγωνισμοί: Δύο αυτοκίνητα', 43: '🏅 Ακέραιος αριθμός: Η παράσταση παρακάτω είναι ένας ακέραιος αριθμός', 44: '🏅 Διαγωνισμοί: Τελευταίο ψηφίο', 45: '🏅 Διαγωνισμοί: Στοίβες ποτηριών', 46: 'Καγκουρό και μερικά κοάλα', 47: 'Γκαράζ: πόσα οχήματα πρέπει να μετακινηθούν για να βγει το μαύρο αυτοκίνητο;', 48: 'ΙΣΤΟΣΕΛΙΔΑ: International Tournament of Young Mathematicians (ITYM)'}
D={0: 'Πόσα σημεία τομής έχουν έξω από ένα κυρτό δεκάγωνο οι προεκτάσεις όλων των πλευρών και διαγωνίων του, αν καμία δεν είναι παράλληλη με άλλη;', 1: 'Θέματα και απαντήσεις του Hong Kong Mathematics Kangaroo Contest 2019–2022 για όλα τα επίπεδα, από Pre-Ecolier έως Student, σε αρχεία pdf.', 2: 'Πίνακας με τα θέματα και τις απαντήσεις του διαγωνισμού Kangaroo 2009–2022 για όλες τις κατηγορίες, από Felix έως Student, σε αρχεία pdf.', 3: 'Τα θέματα του Australian Mathematics Competition (AMC) 2020 για όλες τις κατηγορίες, από Middle Primary έως Senior, σε αρχεία pdf.', 4: 'Η τετραμελής ομάδα του Τμήματος Μαθηματικών του ΕΚΠΑ κέρδισε τρία αργυρά μετάλλια στον φοιτητικό διαγωνισμό SEEMOUS 2023 στη Struga.', 5: 'Το αρχείο θεμάτων της Canadian Math Challengers Society για τα έτη 2005–2019, με ερωτήσεις και απαντήσεις, σε ένα αρχείο pdf.', 6: 'Βιβλίο σε μορφή pdf με προβλήματα μαθηματικών διαγωνισμών για μαθητές Γυμνασίου (Juniors), διαθέσιμο με ένα κλικ στην εικόνα.', 7: 'Υπολογισμός αριθμητικής παράστασης με μεγάλους αριθμούς από τον Παγκύπριο Διαγωνισμό της Κυπριακής Μαθηματικής Εταιρείας, Δεκέμβριος 2022, Γ΄ Γυμνασίου.', 8: 'Το πρόγραμμα και οι ώρες εξέτασης ανά τάξη του 5ου Διαγωνισμού Μαθηματικών Ικανοτήτων «ΠΥΘΑΓΟΡΑΣ» της ΕΜΕ, το Σάββατο 11 Μαρτίου 2023.', 9: 'Σε εξέταση με 4000 υποψηφίους, από τους οποίους 2200 αγόρια, πέρασε το 45,5% των αγοριών. Πόσα αγόρια πέρασαν;', 10: 'Τα θέματα του Australian Mathematics Competition (AMC) 2019 για όλες τις κατηγορίες, από Middle Primary έως Senior, σε αρχεία pdf.', 11: 'Ένα σαλιγκάρι κινείται σε τμήματα μήκους √10 με ακέραιες μετατοπίσεις. Ποιο είναι το μικρότερο εμβαδόν πολυγώνου που σχηματίζει το ίχνος του;', 12: 'Τα θέματα και οι λύσεις μαθηματικών της δοκιμασίας εισαγωγής μαθητών στα Πρότυπα Πειραματικά Γυμνάσια του 2013, σε αρχείο pdf.', 13: 'Θέματα και λύσεις του Australian Mathematics Competition (AMC) 2018 για όλες τις κατηγορίες, από Middle Primary έως Senior, σε pdf.', 14: 'Μέσα σε κόκκινο ορθογώνιο υπάρχουν δύο κύκλοι ακτίνας 4 cm και ένα γκρι ορθογώνιο. Να βρεθεί το εμβαδόν του κόκκινου ορθογωνίου.', 15: 'Τέσσερις επικαλυπτόμενες καρδούλες έχουν εμβαδά 1, 4, 9 και 16 cm². Πόσο είναι το συνολικό εμβαδόν της πορτοκαλί και της κίτρινης επιφάνειας;', 16: 'Σχολιασμός επιλεγμένων θεμάτων του διαγωνισμού «ΠΥΘΑΓΟΡΑΣ» της ΕΜΕ, με εναλλακτικούς τρόπους λύσης, σε αρχείο pdf.', 17: 'Εργάτες παράγουν widgets και whoosits με σταθερό χρόνο παραγωγής. Από τα δεδομένα τριών περιπτώσεων να βρεθεί το m (AIME 2007 II).', 18: 'Η αφίσα του 5ου Πρωτότυπου Διαγωνισμού Μαθηματικών Ικανοτήτων «Πυθαγόρας» της ΕΜΕ, για μαθητές Δημοτικού και Γυμνασίου, στις 11 Μαρτίου 2023.', 19: 'Πολυώνυμο p(x) με ακέραιους συντελεστές, q(x)=p(x)/(x(1−x)) με q(x)=q(1/(1−x)), p(2)=−7 και p(3)=−11. Να βρεθεί το p(10).', 20: 'Οθόνη ύψους 5 m απέχει 1,5 m από το δάπεδο. Σε ποια απόσταση πρέπει να καθίσει ο Άγγελος για μέγιστη κατακόρυφη γωνία θέασης;', 21: 'Σε λίστα όπου κάθε θετικός ακέραιος εμφανίζεται επτά φορές, επτά διαδοχικοί όροι έχουν άθροισμα 365. Ποιος είναι ο μεσαίος όρος;', 22: 'Δύο σχήματα φτιάχνονται από ένα ορθογώνιο 5×10 cm και τέταρτα δύο κύκλων. Πόση είναι η διαφορά των περιμέτρων τους; (Kangaroo 2012)', 23: 'Σύνδεσμοι στα ονόματα των επιτυχόντων του διαγωνισμού «Θαλής» 2022-2023 της Ελληνικής Μαθηματικής Εταιρείας, από Β΄ Γυμνασίου έως Γ΄ Λυκείου.', 24: 'Σύνδεσμοι στα ονόματα των επιτυχόντων του διαγωνισμού «Θαλής» 2022-2023 της ΕΜΕ, ανά τάξη από Β΄ Γυμνασίου έως Γ΄ Λυκείου.', 25: 'Πρόβλημα διαγωνισμού: σε τεστ 20 προβλημάτων με +8 για σωστή και −5 για λάθος λύση, ένας μαθητής πήρε 13 βαθμούς· πόσα προσπάθησε;', 26: 'Πρόβλημα Kangaroo 2016: ορθογώνιο περιμέτρου 30 cm και τρία ορθογώνια με κέντρα στις κορυφές του· βρείτε το μήκος της χοντρής γραμμής.', 27: 'Τα θέματα και οι ενδεικτικές λύσεις του 12ου διαγωνισμού «Ο Ευκλείδης για την Α΄» της ΕΜΕ Μαγνησίας για μαθητές Α΄ Γυμνασίου (2023).', 28: 'Πρόβλημα άλγεβρας: βρείτε τρία πολυώνυμα με γινόμενο (1+x+…+x⁵)³, ίσες τιμές στο 1 και αύξοντες βαθμούς.', 29: 'Πρόβλημα Kangaroo 2016: κόβοντας τη λωρίδα με τον αριθμό 2581953764 σε τρία κομμάτια, ποιο είναι το μικρότερο δυνατό άθροισμα;', 30: 'Πρόβλημα Kangaroo 2016: τα γράμματα της λέξης BENJAMIN είναι ψηφία από 1 έως 7 και ο αριθμός είναι περιττός και διαιρετός με το 3· ποιο είναι το N;', 31: 'Πρόβλημα πιθανοτήτων: ένας κυκλικός στόχος χωρίζεται σε μισά, τρίτα και πέμπτα· ποια η πιθανότητα το βελάκι να πέσει σε γκρι περιοχή;', 32: 'Πρόβλημα Kangaroo 2020: ο Γιάννης έτρεξε 9941 μέτρα και 5456 εκατοστά· πόσα εκατοστά του έλειψαν για τα 10 χιλιόμετρα;', 33: 'Πρόβλημα Kangaroo 2013: πόσα τρίγωνα με κορυφές σε κανονικό 13-γωνο περιέχουν το κέντρο του περιγεγραμμένου κύκλου;', 34: 'Το Παράρτημα Κεντρικής Μακεδονίας της ΕΜΕ ανακοινώνει διαδικτυακά μαθήματα προετοιμασίας για διαγωνισμούς, Φεβρουάριο και Μάρτιο 2023.', 35: 'Το βιβλίο της ARML με τα θέματα και τις λύσεις των διαγωνισμών ARML, Power και Local της περιόδου 2009–2014 σε αρχείο pdf.', 36: 'Πρόβλημα Kangaroo: σε ποιο σχήμα μετασχηματίζεται ένα τετράγωνο όταν κάθε σημείο του (x, y) πηγαίνει στο (1/x, 1/y), με σχόλια του Κ. Δόρτσιου.', 37: 'Σύνδεσμοι στο αρχείο του Berkeley Math Circle με φυλλάδια μαθημάτων και μηνιαίους διαγωνισμούς από το 1998 έως το 2022.', 38: 'Αρχείο με τα θέματα και τις λύσεις του μαθηματικού τουρνουά του Columbus State University από το 1993 έως το 2022.', 39: 'Πρόβλημα Math Kangaroo 2022: ποιος είναι ο ελάχιστος αριθμός σχημάτων ώστε να υπάρχουν 2 χρωματιστά, 2 μεγάλα και 2 στρογγυλά;', 40: 'Σύνδεσμοι στα θέματα και τις λύσεις του Stanford Math Tournament για τα έτη 2011–2022, ανά κατηγορία και γύρο.', 41: 'Πρόβλημα Känguru 2015: ποια ευθεία είναι ο άξονας y΄y στο γράφημα ενός κοχλία του Pascal, με ιστορικό σημείωμα του Κ. Δόρτσιου.', 42: 'Πρόβλημα HMMT: δύο αυτοκίνητα σε απόσταση 4 μιλίων κινούνται αντίθετα, το ένα με διπλάσια ταχύτητα· πού συναντιούνται;', 43: 'Πρόβλημα με άπειρα εμφωλευμένα ριζικά: η παράσταση με τα 20 και 16 είναι ακέραιος αριθμός· ποιος είναι;', 44: 'Πρόβλημα Kangaroo 2022: σε άθροισμα δύο τετραγώνων ίσο με 7133029 κάποια ψηφία έχουν σβηστεί· ποιο είναι το τελευταίο ψηφίο του πρώτου αριθμού;', 45: 'Πρόβλημα Kangaroo 2022: από τα ύψη στοιβών 8 και 2 ποτηριών, πόσα ποτήρια χωρούν το πολύ σε ράφι ύψους 36 cm;', 46: 'Πρόβλημα Kangaroo 2022: 2022 καγκουρό και μερικά κοάλα ζουν σε επτά πάρκα· βρείτε πόσα κοάλα υπάρχουν συνολικά.', 47: 'Πρόβλημα Kangaroo 2022: ποιος είναι ο ελάχιστος αριθμός οχημάτων που πρέπει να μετακινηθούν για να βγει το μαύρο αυτοκίνητο από το γκαράζ;', 48: 'Σύνδεσμος στην ιστοσελίδα του International Tournament of Young Mathematicians (ITYM), ενός διεθνούς ομαδικού μαθηματικού τουρνουά.', 49: 'Αρχείο με τα θέματα, τις λύσεις και τους νικητές του διαγωνισμού Putnam από το 1985 έως το 2021, με συνδέσμους σε TeX, PDF και HTML.'}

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
    out[p]={'content':c,'title':t}
json.dump(SZ,open('sizes.json','w'));json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
missing=[k for k in range(len(ids)) if k not in SKIP and k not in TITLE];print('no title',missing)
