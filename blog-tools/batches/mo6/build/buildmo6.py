"""mo6: Μαθηματικές Ολυμπιάδες 7/2023–1/2024."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={14: 'Νεκρός κύριος σύνδεσμος: και τα 14 αρχεία Google Drive (Canada Winter Camp 2008) δίνουν 404', 43: 'Το μόνο περιεχόμενο είναι ενσωματωμένο αρχείο Google Drive που είναι ιδιωτικό (401, απαιτεί σύνδεση)', 21: 'Χειρότερο διπλότυπο της mo6#12 (ίδια λίστα συνδέσμων Bangladesh MO 2004–2023, χωρίς κάτι επιπλέον)', 26: 'Χειρότερο διπλότυπο της mo6#22 (ίδιο κείμενο του επίσημου ιστότοπου IMO 2024· η #22 έχει και προθεσμίες/πρόγραμμα)', 40: 'Χειρότερο διπλότυπο της mo3#27 (λίστα EGMO· η mo3#27 είναι πληρέστερη, η #40 έχει νεκρούς συνδέσμους)', 32: 'Χειρότερο διπλότυπο της mo1#7 (ίδιο Irish Mathematical Olympiad Compendium· η mo1#7 έχει πλήρη περιγραφή)'}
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
_PRE={int(k):[tuple(x) for x in v] for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo6_ty.json')).items()}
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

_IMG={int(k):v for k,v in _j.load(open('/tmp/claude-0/s/436192197584/scratchpad/mo6_img.json')).items()}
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
TITLE={0: 'Από την Ολλανδική Μαθηματική Ολυμπιάδα Εφήβων 2008', 1: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ', 2: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ', 3: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ', 4: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ', 5: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ', 6: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ', 7: 'Canada IMO Training: 2022 Winter Camp', 8: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ', 9: 'Mathematical Excalibur: Olympiad Corner | Canadian Mathematical Olympiad 2015', 10: 'Mathematical Olympiads 1997-1998: Problems and Solutions from Around the World', 11: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ', 12: '🏅 Bangladesh Mathematical Olympiad: Past Papers from Years 2004 - 2023', 13: 'Cono Sur Mathematical Olympiad: All Problems with Solutions 1989 - 2023', 15: '🏅 Iberoamerican Math Olympiad (IbMO): All Problems with Solutions 1985 - 2023', 16: 'XTX MARKETS ANNOUNCES $10 MILLION FUND TO GO BEYOND CHATGPT IN MATH', 17: '🏅 Baltic Way Mathematical Contests: All Problems with Solutions 1990 - 2023', 18: 'Olympiade Francophone de Mathématiques: ALL PROBLEMS 2020 - 2023 (one pdf)', 19: 'Asian Pacific Mathematical Olympiad: ALL PROBLEMS 1989 - 2023 (one pdf)', 20: 'UK Mathematical Olympiad for Girls - PAST PAPERS (2011 - 2023)', 22: '65th International Mathematical Olympiad (IMO 2024) - Everything you need to know', 23: 'Switzerland Mathematical Olympiad - OLD EXAMS (1997 - 2023)', 24: 'Want to find out more about IMO2024?', 25: 'Indian National Mathematics Olympiad with Solved Papers of RMO & INMO 2016-2019 (pdf)', 27: 'Mathematical Excalibur (pdf)', 28: 'Czech - Polish - Slovak Mathematical Match: ALL PROBLEMS 1995 - 2023 (one pdf)', 29: 'Chinese Mathematics Competitions and Olympiads 1993 - 2001 (pdf)', 30: 'Hong Kong National Mathematical Olympiad - Team Selection Test', 31: 'ΒΙΒΛΙΟ: The IMO Compendium (1959 – 2004)', 33: 'Linear Approximation Implies Unique Solution (pdf)', 34: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ', 35: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ', 36: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ', 37: 'ΒΙΒΛΙΟ: 103 Trigonometry Problems – From the Training of the USA IMO Team (pdf)', 38: 'Austrian Mathematical Olympiad (ÖMO): Problems and Solutions (2014 - 2023)', 39: 'Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ', 41: 'Ζιγκ ζαγκ σε ημικύκλιο', 42: 'The Creation of Mathematical Olympiad Problems (pdf)', 44: 'Στο Ηνωμένο Βασίλειο η 65η Διεθνής Μαθηματική Ολυμπιάδα 2024', 45: 'Τα θέματα της 64ης Διεθνούς Ολυμπιάδας Μαθηματικών 2023 σε pdf', 46: 'Ο Χρυσός Ολυμπιονίκης της 64ης Διεθνούς Μαθηματικής Ολυμπιάδας (2023) γράφει τις εντυπώσεις του', 47: 'Math Olympiads in Poland - Archive of Problem Sets', 48: 'ΒΙΒΛΙΟ: 360 Problems for Mathematical Contests (pdf)', 49: 'Math Olympiad training handouts'}
D={0: 'Πρόβλημα από την Ολλανδική Μαθηματική Ολυμπιάδα Εφήβων 2008: εξάγωνο με όλες τις γωνίες ίσες, γνωστές τέσσερις διαδοχικές πλευρές και ζητούμενη την περίμετρο.', 1: 'Το 46ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με σύστημα εξισώσεων, αθροίσματα ακεραίων, σκακιέρα 29×29 και εγγράψιμο τετράπλευρο.', 2: 'Το 44ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με μεταθέσεις, ρητούς αριθμούς, ανισότητα μερικών αθροισμάτων και γλώσσες συνέδρων.', 3: 'Το 43ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με άθροισμα γινομένων κλασμάτων, παραλληλόγραμμο σε τετράγωνο, τόξα κύκλου και εκθετική εξίσωση.', 4: 'Το 42ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με έγκεντρο τριγώνου, σύνολα διαφορών, βάρδιες γιατρού και ανισότητα με a+b+c=3.', 5: 'Το 41ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με παράσταση με ρίζες, σταθερά σημεία μεταθέσεων, ανισότητα ριζών και συνευθειακά σημεία.', 6: 'Το 40ό τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με καθετότητα σε ισοσκελές τρίγωνο, μοτίβα αλήθειας και ψέματος, τέλεια τετράγωνα και ανισότητα.', 7: 'Φυλλάδια, Buffet Contest και Mock Olympiad από το χειμερινό camp 2022 της Καναδικής ομάδας για τη Διεθνή Μαθηματική Ολυμπιάδα.', 8: 'Το 38ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με διοφαντική εξίσωση, τριψήφιους αριθμούς, ζεύγη υποσυνόλων, εξάγωνο και ανισότητα.', 9: 'Τα πέντε προβλήματα της Καναδικής Μαθηματικής Ολυμπιάδας 2015, όπως δημοσιεύτηκαν στη στήλη Olympiad Corner του περιοδικού Mathematical Excalibur.', 10: 'Το βιβλίο Mathematical Olympiads 1997-1998 με λύσεις προβλημάτων από 34 εθνικούς και περιφερειακούς διαγωνισμούς και επιλεγμένα προβλήματα του 1998.', 11: 'Το 36ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με τιμή παράστασης, καθετότητα σε τρίγωνο, τριάδες με πρώτο αριθμό και συμμετρική διαφορά συνόλων.', 12: 'Σύνδεσμοι προς τα θέματα της Μαθηματικής Ολυμπιάδας του Μπαγκλαντές (BdMO) για κάθε έτος από το 2004 έως το 2023.', 13: 'Σύνδεσμος προς τη συλλογή του AoPS με όλα τα προβλήματα και τις λύσεις της Μαθηματικής Ολυμπιάδας Cono Sur από το 1989 έως το 2023.', 14: 'Φυλλάδια, Buffet Contest και Mock Olympiad του χειμερινού camp 2008 της Καναδικής ομάδας για τη Διεθνή Μαθηματική Ολυμπιάδα.', 15: 'Σύνδεσμος προς τη συλλογή του AoPS με όλα τα προβλήματα και τις λύσεις της Ιβηροαμερικανικής Μαθηματικής Ολυμπιάδας από το 1985 έως το 2023.', 16: 'Η XTX Markets ανακοινώνει ταμείο 10 εκατ. δολαρίων (AI-MO Prize) για μοντέλο τεχνητής νοημοσύνης με επίδοση χρυσού μεταλλίου στη Διεθνή Ολυμπιάδα.', 17: 'Σύνδεσμος προς τη συλλογή του AoPS με όλα τα προβλήματα και τις λύσεις του διαγωνισμού Baltic Way από το 1990 έως το 2023.', 18: 'Ένα αρχείο pdf με όλα τα προβλήματα της Γαλλόφωνης Μαθηματικής Ολυμπιάδας (Olympiade Francophone de Mathématiques) από το 2020 έως το 2023.', 19: 'Ένα αρχείο pdf με όλα τα προβλήματα της Μαθηματικής Ολυμπιάδας Ασίας-Ειρηνικού (APMO) από το 1989 έως το 2023.', 20: 'Θέματα και λύσεις της Βρετανικής Μαθηματικής Ολυμπιάδας Κοριτσιών (UK Mathematical Olympiad for Girls) για τα έτη 2011 έως 2023.', 21: 'Σύνδεσμοι προς τα παλαιά θέματα της Μαθηματικής Ολυμπιάδας του Μπαγκλαντές (BdMO), ένα έτος ανά γραμμή, από το 2004 έως το 2023.', 22: 'Πληροφορίες για την 65η Διεθνή Μαθηματική Ολυμπιάδα (IMO 2024) στο Μπαθ: χώρος, προθεσμίες, διαδικασία του διαγωνισμού και πρόγραμμα.', 23: 'Θέματα και λύσεις της Ελβετικής Μαθηματικής Ολυμπιάδας ανά γύρο (προκριματικός, τελικός, επιλογή) από το 1997 έως το 2023.', 24: 'Ανάρτηση της IMO 2024 στο X με βίντεο για την 65η Διεθνή Μαθηματική Ολυμπιάδα, που επιστρέφει στο Ηνωμένο Βασίλειο το 2024.', 25: 'Σύνδεσμος προς το βιβλίο Indian National Mathematics Olympiad με λυμένα θέματα των διαγωνισμών RMO και INMO των ετών 2016–2019 σε μορφή pdf.', 26: 'Παρουσίαση της επίσημης ιστοσελίδας της 65ης Διεθνούς Μαθηματικής Ολυμπιάδας (IMO 2024), με έδρα των διαγωνιζομένων το Πανεπιστήμιο του Bath.', 27: 'Πλήρης κατάλογος με συνδέσμους σε όλα τα τεύχη του περιοδικού Mathematical Excalibur του HKUST, από τον τόμο 1 έως τον τόμο 22.', 28: 'Ενσωματωμένο pdf με όλα τα προβλήματα του διαγωνισμού Czech-Polish-Slovak Mathematical Match από το 1995 έως το 2023.', 29: 'Σύνδεσμος προς το βιβλίο Chinese Mathematics Competitions and Olympiads 1993–2001 με θέματα κινεζικών μαθηματικών διαγωνισμών και Ολυμπιάδων.', 30: 'Σύνδεσμος προς τη συλλογή του AoPS με θέματα των διαγωνισμών του Χονγκ Κονγκ, ανάμεσά τους η Εθνική Ολυμπιάδα και τα Team Selection Tests.', 31: 'Σύνδεσμος προς το βιβλίο The IMO Compendium με τα προτεινόμενα προβλήματα των Διεθνών Μαθηματικών Ολυμπιάδων των ετών 1959–2004.', 32: 'Σύνδεσμος προς το pdf The Irish Mathematical Olympiads Compendium του Mark Dukes με τα θέματα της Ιρλανδικής Μαθηματικής Ολυμπιάδας από το 1988.', 33: 'Σύνδεσμος προς το άρθρο Linear Approximation Implies Unique Solution των Titu Andreescu και Marian Tetiva σε μορφή pdf.', 34: 'Το 33ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: εξίσωση με απόλυτες τιμές, σύστημα σε ακεραίους, επιλογή αριθμών χωρίς πρώτες διαφορές και γεωμετρία.', 35: 'Το 28ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: ποσοστό ευστοχίας 80%, εξίσωση με ΜΚΔ και ΕΚΠ, σύστημα στο ℝ και γεωμετρία σε κύκλο.', 36: 'Το 23ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: μη ακέραιοι αριθμοί, χρωματισμός του επιπέδου, γωνία τριγώνου και ανισότητα δύο μεταβλητών.', 37: 'Σύνδεσμος προς το βιβλίο 103 Trigonometry Problems, με προβλήματα τριγωνομετρίας από την προετοιμασία της ομάδας των ΗΠΑ για την IMO.', 38: 'Σύνδεσμοι προς τα θέματα και τις λύσεις της Αυστριακής Μαθηματικής Ολυμπιάδας για τις φάσεις του διαγωνισμού, από το 2014 έως το 2023.', 39: 'Το 6ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: ανισότητα με εννέα αριθμούς, τέλεια τετράγωνα, χρωματισμοί πίνακα 4×4 και γεωμετρία.', 40: 'Κατάλογος των διοργανώσεων της Ευρωπαϊκής Μαθηματικής Ολυμπιάδας Κοριτσιών (EGMO) από το 2012 έως το 2025, με πόλεις και ιστοσελίδες.', 41: 'Πρόβλημα από τη Μεξικανική Μαθηματική Ολυμπιάδα 2021: μια γραμμή ζιγκ ζαγκ σε ημικύκλιο αγγίζει την περιφέρεια 4 φορές· ζητείται η γωνία α.', 42: 'Σύνδεσμος προς το άρθρο του Arthur Engel The Creation of Mathematical Olympiad Problems, για το πώς δημιουργούνται τα προβλήματα των Ολυμπιάδων.', 43: 'Ενσωματωμένο αρχείο με τα προβλήματα του τεύχους 4 του 2023 του Mathematical Reflections, σε επίπεδα Junior, Senior, Undergraduate και Olympiad.', 44: 'Η 65η Διεθνής Μαθηματική Ολυμπιάδα του 2024 μεταφέρθηκε από την Ουκρανία στο Ηνωμένο Βασίλειο, που έχει ήδη φιλοξενήσει τον διαγωνισμό τρεις φορές.', 45: 'Ενσωματωμένο αρχείο pdf με τα θέματα της 64ης Διεθνούς Μαθηματικής Ολυμπιάδας του 2023.', 46: 'Ο χρυσός Ολυμπιονίκης Γιώργος Τζαχρήστας περιγράφει την εμπειρία του από την 64η Διεθνή Μαθηματική Ολυμπιάδα στην Τσίμπα της Ιαπωνίας το 2023.', 47: 'Αρχείο με τα θέματα των τριών γύρων της Πολωνικής Μαθηματικής Ολυμπιάδας από την 44η (1992/93) έως την 50ή (1998/99), σε αρχεία GIF και PDF.', 48: 'Σύνδεσμος προς το βιβλίο 360 Problems for Mathematical Contests των Titu Andreescu και Dorin Andrica σε μορφή pdf.', 49: 'Οι σημειώσεις του Yufei Zhao για την προετοιμασία Ολυμπιάδων σε άλγεβρα, συνδυαστική, γεωμετρία και θεωρία αριθμών, μαζί με προτάσεις βιβλίων.'}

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
