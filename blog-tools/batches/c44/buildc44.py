"""c44: Μαθηματικά κατεύθυνσης Γ Λυκείου 9–12/2012. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={0:'νεκρό κύριο περιεχόμενο: τα PDF στο 4lykeio.gr ανακατευθύνουν στην αρχική σελίδα του νέου ιστότοπου του σχολείου (soft-404)',
 2:'νεότερο διπλότυπο της 2011/07/blog-post_28 «Πώς αποδεικνύουμε ότι μια συνάρτηση είναι φραγμένη;» (ίδιοι τρεις τρόποι)',
 4:'παρωχημένη ανακοίνωση (λύσεις της «Άσκησης του μήνα» από το lisari) με νεκρούς συνδέσμους λύσεων στο Dropbox',
 8:'νεκρό κύριο περιεχόμενο: η σελίδα διαγωνισμάτων του thetiko.gr δεν υπάρχει (404)',
 19:'νεκρό κύριο περιεχόμενο: και τα 19 αρχεία στο 5lyk-petroup.att.sch.gr δεν υπάρχουν (404)',
 20:'παρωχημένη ανακοίνωση: «Το eisatopon δημιουργεί τη στήλη Η άσκηση του μήνα» (οι ίδιες οι ασκήσεις παραμένουν)',
 46:'νεκρό κύριο περιεχόμενο: 4 από τα 5 τεστ (Dropbox και παλιά ανάρτηση) δεν υπάρχουν (404)'}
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
ST={1:P0('Η άσκηση του μήνα (Δεκέμβριος 2012): ένα πλήρες 4ο θέμα με τη συνάρτηση $\\ln x$.'),
 3:P0('Σύγκριση δύο γινομένων ολοκληρωμάτων και η ανισότητα Cauchy–Schwarz για ολοκληρώματα.'),
 5:P0('Αν κάθε τροχιά $x, f(x), f(f(x)),\\dots$ περνά από το 1, τότε $f(1)=1$.'),
 6:P0('Το ολοκλήρωμα $\\int_0^1\\frac{x^k-1}{\\ln x}dx$.'),
 7:P0('Η συνάρτηση $f(x)=\\int_0^1\\frac{\\ln(1-2t\\cos x+t^2)}{t}dt$.'),
 9:P0('Ένα όριο ολοκληρώματος με λογάριθμο και ημίτονο.'),
 10:P0('Οι συνεχείς $f$ με $\\int_t^{t^3}f(x)dx=2\\int_1^tf(x)dx$ για κάθε $t>0$.'),
 11:P0('Να βρεθεί η παράγωγος της $f(x)=\\ln(\\ln(\\sin x))$. Προσοχή στο πεδίο ορισμού!'),
 12:P0('Αν $f(0)=f(1)=0$, υπάρχει $y$ με $|f\'(y)|=4\\int_0^1|f(x)|dx$ (Σουηδία 1987).'),
 13:P0('Χιούμορ: «Never drink and derive».'),
 14:P0('Το calculus-help.com: βοήθεια στον απειροστικό λογισμό (στα αγγλικά).'),
 15:P0('Η άσκηση του μήνα (Νοέμβριος 2012): ένα πλήρες 4ο θέμα με τη συνάρτηση $f(x)=x^2$.'),
 16:P0('Μια ανισότητα για το πραγματικό μέρος της τετραγωνικής ρίζας αθροίσματος τετραγώνων (Putnam 1979).'),
 17:P0('Αν $|f|\\le 1$ και $f^2(0)+f\'^2(0)=4$, υπάρχει $x_0$ με $f(x_0)+f\'\'(x_0)=0$ (Putnam 1976).'),
 18:P0('Τρία όρια στο 0: υπάρχουν και πόσο είναι;'),
 21:P0('Αν $f\'(x)\\le f\'\\left(x+\\frac1n\\right)$ για κάθε $n$, τότε η $f\'$ είναι συνεχής (Ρουμανία 1998).'),
 22:P0('Μια ανισότητα για το $\\int_{-1}^1f^2(x)dx$ (Ρουμανία 1997).'),
 23:P0('Αν $f(g^{-1}(x))+g(f^{-1}(x))=2x$ και $f(x_0)=g(x_0)$, τότε $f=g$ (Ρουμανία 1997).'),
 24:P0('Ένα όριο με $n$ «φωλιασμένα» ριζικά.'),
 25:P0('Εύρεση του εμβαδού και της περιμέτρου κύκλου με τη χρήση ορίων.'),
 26:P0('Ένα ορισμένο ολοκλήρωμα με ρητή συνάρτηση και λογάριθμο.'),
 27:P0('Το ολοκλήρωμα $\\int_0^{2\\pi}e^{-\\sin x}\\cos(\\cos x)dx$.'),
 28:P0('Μια ταυτότητα με τα ολοκληρώματα της $e^{-x^n}$ και της αντίστροφής της.'),
 29:P0('Να αποδειχθεί ότι $\\int_0^2\\left(\\sqrt{x^3+1}+\\sqrt[3]{x^2+2x}\\right)dx=6$.'),
 30:P0('Ένα τριγωνομετρικό ολοκλήρωμα με λογαρίθμους και ρίζα.'),
 31:P0('Ένα ορισμένο ολοκλήρωμα με $e^x$ και $\\sqrt{1-x^2}$.'),
 32:P0('Το ολοκλήρωμα $\\int_{-3}^{-2}\\frac{dx}{(x+4)^4+(x+2)^4+14}$.'),
 33:P0('Να βρεθεί η $f$ με $f(0)=-1$ από μια παράγωγο με τέσσερις σύνθετες τριγωνομετρικές συναρτήσεις.'),
 34:P0('Αν $-1\\le f\\le1$ και $\\int_0^1f=0$, πόση είναι η μέγιστη τιμή του $\\int_0^1f^3$;'),
 35:P0('Μιγαδικοί με $3z_1^2-2z_1z_2+2z_2^2=0$: το εμβαδόν του τριγώνου $P_1OP_2$.'),
 37:P0('Όλα τα θέματα των Πανελλαδικών 2000–2012 στα Μαθηματικά, σε αρχεία Word.'),
 38:P0('Η παράγωγος της $x^{x^x}$, σε βίντεο (στα αγγλικά).'),
 39:P0('Αν $\\int_0^1f=2\\int_{1/4}^{3/4}f$, τότε η $f\'\'$ μηδενίζεται κάπου στο $(0,1)$.'),
 40:P0('Το ολοκλήρωμα $\\int_0^1\\frac{\\ln(x+1)}{x}dx$.'),
 41:P0('Ένα ολοκλήρωμα που υπολογίζεται ως παράγωγος του $f(x)\\left(g(x)+\\frac{1}{g(x)}\\right)$.'),
 42:P0('Ένα αόριστο ολοκλήρωμα με ρητή συνάρτηση και $\\sqrt{1-x^2}$.'),
 43:P0('Αν $z^7=1$ και $z\\ne1$, πόσο είναι το $z^{100}+z^{-100}+z^{300}+z^{-300}+z^{500}+z^{-500}$;'),
 44:P0('Συγκεντρωμένο διδακτικό υλικό για τους μιγαδικούς αριθμούς από το lisari.'),
 45:PDFI('Οι ασκήσεις του Ν. Σ. Μαυρογιάννη για τα Μαθηματικά κατεύθυνσης της Γ΄ Λυκείου'),
 47:P0('Τα βασικά τριγωνομετρικά όρια και η γραφική παράσταση της $\\frac{\\sin x}{x}$.'),
 48:P0('Άθροισμα, διαφορά, γινόμενο και πηλίκο συναρτήσεων και τα πεδία ορισμού τους.'),
 49:P0('Πότε δύο συναρτήσεις είναι ίσες, και ισότητα σε ένα υποσύνολο του πεδίου ορισμού.')}
FULL={}
PRE={1:RX(r'<div>\n<div style="color: #333333;[^"]*">\n<span style="background-color: #134f5c; color: white;">&nbsp;Το 4ο Θέμα.*?Χατζόπουλου</a>[^<]*(?:</span>)*</div>\n</div>\n',''),
 15:RX(r'<div>\n<span style="background-color: #134f5c;"><span style="color: white;">&nbsp;Το 4ο Θέμα.*?Χατζόπουλου</a>\.</div>\n</div>\n',''),
 25:RX(r'https://www\.box\.com/s/zfw2d0a3xqx4i3c8o0l9','https://app.box.com/s/zfw2d0a3xqx4i3c8o0l9'),
 38:RX(r'http://www\.youtube\.com/watch\?v=N5kkwVoAtkc','https://www.youtube.com/watch?v=N5kkwVoAtkc')}
FIMG={47:{1:'<div style="text-align: center;">$\\displaystyle\\lim_{x\\to0}\\frac{\\sin x}{x}=1,\\qquad \\lim_{x\\to\\pm\\infty}\\frac{\\sin x}{x}=0,\\qquad \\lim_{x\\to0}\\frac{\\sin mx}{nx}=\\frac{m}{n}\\ (n\\neq0)$</div>'},
 48:{0:'<table style="border-collapse:collapse;margin:10px auto;"><tr><th style="border:1px solid #cfd8dc;padding:6px 12px;background:#fbe3cf;">Τύπος</th><th style="border:1px solid #cfd8dc;padding:6px 12px;background:#fbe3cf;">Πεδίο ορισμού</th></tr><tr><td style="border:1px solid #cfd8dc;padding:6px 12px;">$(f+g)(x)=f(x)+g(x)$</td><td style="border:1px solid #cfd8dc;padding:6px 12px;text-align:center;">$A\\cap B$</td></tr><tr><td style="border:1px solid #cfd8dc;padding:6px 12px;">$(f-g)(x)=f(x)-g(x)$</td><td style="border:1px solid #cfd8dc;padding:6px 12px;text-align:center;">$A\\cap B$</td></tr><tr><td style="border:1px solid #cfd8dc;padding:6px 12px;">$(f\\cdot g)(x)=f(x)\\cdot g(x)$</td><td style="border:1px solid #cfd8dc;padding:6px 12px;text-align:center;">$A\\cap B$</td></tr><tr><td style="border:1px solid #cfd8dc;padding:6px 12px;">$\\left(\\frac{f}{g}\\right)(x)=\\frac{f(x)}{g(x)}$</td><td style="border:1px solid #cfd8dc;padding:6px 12px;text-align:center;">$\\{x\\in A\\cap B: g(x)\\neq0\\}$</td></tr></table>'}}
TY={9:[('\\log\\left(','\\ln\\left(')],
 21:[('n\\in{N^*}','n\\in\\mathbb{N}^*')],
 48:[('n\\in{N^*}','n\\in\\mathbb{N}^*')],
 5:[('Αν κάποιοι όροι της ακολουθίας&nbsp;','Αν για κάθε $x\\in\\mathbb{R}$ κάποιος όρος της ακολουθίας&nbsp;'),('είναι ίσοι με','είναι ίσος με')],
 6:[('\\frac{x^k-1}{\\log x}dx$</span>.','\\frac{x^k-1}{\\ln x}dx$</span>, όπου $k&gt;-1$.')],
 7:[('\\log (1- 2t','\\ln (1- 2t')],
 11:[('$f(x)=ln(ln(sinx))$','$f(x)=\\ln(\\ln(\\sin x))$')],
 12:[('4 ∫_0^{1}|f(x)|dx','4 \\int_0^{1}|f(x)|dx')],
 16:[('$|Re[ (z_1^2','$|\\mathrm{Re}[ (z_1^2'),('|Re(z_','|\\mathrm{Re}(z_')],
 17:[('[-1, 1$]','[-1, 1]$')],
 18:[('Να υπολογιστούν τα όρια:','Να εξεταστεί αν υπάρχουν τα παρακάτω όρια και, όπου υπάρχουν, να υπολογιστούν:')],
 22:[('συνάρτηση $f:[0,1]\\rightarrow\\mathbb{R}$','συνάρτηση $f:[-1,1]\\rightarrow\\mathbb{R}$')],
 24:[('-4}{x-4} $</span></div>','-4}{x-4} $</span></div>\n<div style="text-align: justify;">όπου ο αριθμητής περιέχει $n$ τετραγωνικές ρίζες.</div>')],
 26:[('+4}ln\\frac','+4}\\ln\\frac')],
 27:[('e^{-sinx}cos(cosx)dx','e^{-\\sin x}\\cos(\\cos x)dx')],
 28:[('\\sqrt[n]{ln\\frac','\\sqrt[n]{\\ln\\frac')],
 33:[('$sin(sin(sin(sin(x))))\\cdot{cos(sin(sin(x)))}\\cdot{cos(sin(x))}\\cdot{cos(x)}$','$\\sin(\\sin(\\sin(\\sin x)))\\cdot\\cos(\\sin(\\sin x))\\cdot\\cos(\\sin x)\\cdot\\cos x$')],
 35:[('Αν $Re(','Αν $\\mathrm{Re}(')],
 39:[('Let f be a twice diﬀerentiable function on $R$ with $f\'\'$&nbsp;continuous&nbsp;on interval $[0, 1]$ such that','Έστω $f$ δύο φορές παραγωγίσιμη συνάρτηση στο $\\mathbb{R}$, με $f\'\'$ συνεχή στο διάστημα $[0, 1]$, τέτοια ώστε'),('\\int_1^0f(x)dx','\\int_0^1f(x)dx')],
 40:[('\\frac{ln(x+1)}{x}','\\frac{\\ln(x+1)}{x}')],
 41:[('με $g (x) = 0$ για κάθε','με $g (x) \\neq 0$ για κάθε'),('{g^2(χ)}dx','{g^2(x)}dx')],
 49:[('{D_{f}}\\cap{D_{f}}','{D_{f}}\\cap{D_{g}}')],
 1:[('$f(x) =lnx$','$f(x) =\\ln x$'),('$x\\in\\mathbb{R}_{+}^{*}-\\{1\\}$','$x\\in(0,1)\\cup(1,+\\infty)$')]}
GL=[('Nα ','Να '),('Toυ ','Του '),('Tου ','Του '),('Tων ','Των '),('Tα ','Τα '),('Kάντε','Κάντε'),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),('′′′',"'''"),('′′',"''"),('′',"'"),('◦','\\circ '),
    ('\\Re','\\mathbb{R}'),('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/'),('http://eisatopon.blogspot.gr/','https://www.eisatopon.gr/'),('\\mathbb R','\\mathbb{R}'),('\\rightarrow{R}','\\rightarrow\\mathbb{R}'),('\\in{R}','\\in\\mathbb{R}'),('\\mathbf{R}','\\mathbb{R}'),('Kι όμως','Κι όμως')]
def _comp(f):
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(f(c))))))) if f else (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(c))))))
PRE={k:_comp(PRE.get(k)) for k in range(50)}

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
TITLE={1: '📈 Ανάλυση: Η Άσκηση του Μήνα - Δεκέμβριος 2012', 3: '∫ Ολοκλήρωμα: ∫(0→t)', 5: '📈 Ανάλυση: f(x), f(f(x)), f(f(f(x))),...', 6: '∫ Ορισμένο ολοκλήρωμα (1)', 7: '∫ Ολοκλήρωμα: f(x)=?', 9: '∫ Ολοκλήρωμα και όριο', 10: '∫ Ολοκλήρωμα: Συνεχείς συναρτήσεις', 11: "📈 Ανάλυση: f'(x)=?", 12: '∫ Ολοκλήρωμα: f παραγωγίσιμη', 13: '😄 Never drink and derive', 14: '📈 Calculus-help: βοήθεια στον απειροστικό λογισμό', 15: '📈 Ανάλυση: Η Άσκηση του Μήνα - Νοέμβριος 2012', 16: '📈 Μιγαδικοί: Re(zᵢ) (Putnam 1979)', 17: '📈 Ανάλυση: Υπάρχει', 18: '📈 Ανάλυση: Όρια', 21: '📈 Ανάλυση: Ν.δ.ο. η f′ είναι συνεχής', 22: '∫ Ολοκλήρωμα: Ολοκληρώματα & Ανισότητες - 1', 23: '📈 Ανάλυση: f=g', 24: '📈 Ανάλυση: Όριο με φωλιασμένα ριζικά', 25: '📐 Εμβαδόν και περίμετρος κύκλου με τη χρήση ορίων', 26: '∫ Ορισμένο ολοκλήρωμα (7)', 27: '∫ Ορισμένο ολοκλήρωμα (6)', 28: '∫ Ορισμένο ολοκλήρωμα (5)', 29: '∫ Ορισμένο ολοκλήρωμα (4)', 30: '∫ Ορισμένο ολοκλήρωμα (3)', 31: '∫ Ορισμένο ολοκλήρωμα (2)', 32: '∫ Ορισμένο ολοκλήρωμα (1)', 33: '📈 Ανάλυση: f(x)=;', 34: '∫ Ολοκλήρωμα: max', 35: '📈 Μιγαδικοί: Εμβαδόν τριγώνου P₁OP₂', 36: '📚 Μαθηματικά κατεύθυνσης Γ΄ Λυκείου: Λύσεις των ασκήσεων του σχολικού βιβλίου (PDF)', 37: '📝 Όλα τα θέματα των Πανελλαδικών 2000–2012 στα Μαθηματικά (Word)', 38: '🎥 Ανάλυση: Η παράγωγος της x^(xˣ)', 39: '∫ Ολοκλήρωμα: Ύπαρξη', 40: '∫ Ολοκλήρωμα: ln(x+1)/x', 41: '∫ Ορισμένο ολοκλήρωμα: f(g + 1/g)', 42: '∫ Αόριστο ολοκλήρωμα', 43: '📈 Μιγαδικοί: Τιμή παράστασης με ρίζες της μονάδας', 44: '📚 Τα άπαντα των μιγαδικών αριθμών - Ένα διδακτικό υλικό', 45: '📚 Ασκήσεις στα Μαθηματικά κατεύθυνσης Γ΄ Λυκείου (Ν. Σ. Μαυρογιάννης, PDF)', 47: '📈 Ανάλυση: Τριγωνομετρικά όρια (Ι)', 48: '📈 Πράξεις με συναρτήσεις: Σημαντικές Παρατηρήσεις', 49: '📈 Ισότητα Συναρτήσεων: Σημαντικές παρατηρήσεις'}
D={1: 'Η άσκηση του μήνα (Δεκέμβριος 2012): από ένα όριο προκύπτει f(x) = ln x, ανισότητες για το (1 + 1/x)ˣ, ln x > 1 − 1/x και εφαπτομένη με εμβαδόν 1.', 3: 'Ποιο είναι μεγαλύτερο: (∫₀ᵗ x^(a+b) dx)² ή ∫₀ᵗ x^(2a) dx · ∫₀ᵗ x^(2b) dx; Και η απόδειξη της ανισότητας Cauchy–Schwarz για ολοκληρώματα.', 5: 'Αν η f: ℝ → ℝ είναι συνεχής και για κάθε x κάποιος όρος της ακολουθίας f(x), f(f(x)), … ισούται με 1, να αποδειχθεί ότι f(1) = 1.', 6: 'Να υπολογιστεί το ολοκλήρωμα ∫₀¹ (xᵏ − 1)/ln x dx, όπου k > −1.', 7: 'Να υπολογιστεί η συνάρτηση f(x) = ∫₀¹ ln(1 − 2t cos x + t²)/t dt.', 9: 'Να υπολογιστεί το όριο του ∫₀^(2ε) ln(|sin t − ε|/sin ε) dt/sin t όταν ε → 0.', 10: 'Να βρεθούν όλες οι συνεχείς f: (0, ∞) → (0, ∞) με ∫ₜ^(t³) f(x) dx = 2∫₁ᵗ f(x) dx για κάθε t > 0.', 11: 'Να βρεθεί η παράγωγος της f(x) = ln(ln(sin x)). Προσοχή: ποιο είναι το πεδίο ορισμού της;', 12: 'Αν η f είναι παραγωγίσιμη στο [0, 1] με f(0) = f(1) = 0, υπάρχει y ∈ [0, 1] με |f′(y)| = 4∫₀¹ |f(x)| dx (Σουηδία 1987).', 13: 'Χιουμοριστική εικόνα με λογοπαίγνιο: «Never drink and derive» (Μην πίνετε και παραγωγίζετε).', 14: 'Το calculus-help.com: ιστότοπος με βοήθεια, παραδείγματα και ασκήσεις στον απειροστικό λογισμό (στα αγγλικά).', 15: 'Η άσκηση του μήνα (Νοέμβριος 2012): από διπλή ανισότητα προκύπτει f(x) = x², ορθογώνιο τρίγωνο, εφαπτομένες, εμβαδόν και όριο.', 16: 'Για μιγαδικούς z₁, …, zₙ να αποδειχθεί ότι |Re √(z₁² + … + zₙ²)| ≤ |Re z₁| + … + |Re zₙ| (Putnam 1979).', 17: 'Αν η f: ℝ → [−1, 1] είναι δύο φορές παραγωγίσιμη με f(0)² + f′(0)² = 4, υπάρχει x₀ με f(x₀) + f″(x₀) = 0 (Putnam 1976).', 18: 'Τρία όρια στο 0, ανάμεσά τους τα lim 2 sin x/(x² sin(1/x)) και lim (1 − cos(1 − cos(1 − cos x)))/xᵃ: υπάρχουν και πόσο είναι;', 21: 'Αν η f: ℝ → ℝ είναι παραγωγίσιμη και f′(x) ≤ f′(x + 1/n) για κάθε x και n ∈ ℕ*, να αποδειχθεί ότι η f′ είναι συνεχής (Ρουμανία 1998).', 22: 'Για συνεχή f: [−1, 1] → ℝ να αποδειχθεί ότι ∫f² ≥ ½(∫f)² + (3/2)(∫xf)² στο [−1, 1]. Πότε ισχύει η ισότητα; (Ρουμανία 1997)', 23: 'Αν f, g: ℝ → ℝ συνεχείς, 1-1 και επί με f(g⁻¹(x)) + g(f⁻¹(x)) = 2x και f(x₀) = g(x₀) για κάποιο x₀, τότε f = g (Ρουμανία 1997).', 24: 'Να υπολογιστεί το όριο όταν x → 4 του (√(12 + √(12 + … + √(12 + x))) − 4)/(x − 4), όπου ο αριθμητής έχει n ριζικά.', 25: 'Πώς βρίσκουμε το εμβαδόν και την περίμετρο του κύκλου με τη χρήση ορίων εγγεγραμμένων κανονικών πολυγώνων.', 26: 'Να υπολογιστεί το ∫ (x² + 2)/(x⁴ − 3x² + 4) · ln((x² + x − 2)/x) dx από √2 έως 2.', 27: 'Να υπολογιστεί το ορισμένο ολοκλήρωμα ∫₀^(2π) e^(−sin x) cos(cos x) dx.', 28: 'Να αποδειχθεί ότι ∫₀¹ e^(−xⁿ) dx + ∫₁^(1/e) ⁿ√(ln(1/x)) dx = 1/e για κάθε n ≥ 2.', 29: 'Να αποδειχθεί ότι ∫₀² (√(x³ + 1) + ∛(x² + 2x)) dx = 6, χωρίς να υπολογιστεί καμία παράγουσα.', 30: 'Να υπολογιστεί ένα ορισμένο ολοκλήρωμα στο [0, π/4] με sin θ, cos 2θ, λογαρίθμους και τετραγωνική ρίζα.', 31: 'Να υπολογιστεί το ∫ eˣ(2 − x²)/((1 − x)√(1 − x²)) dx από −1 έως 1/2.', 32: 'Να υπολογιστεί το ορισμένο ολοκλήρωμα ∫ dx/((x + 4)⁴ + (x + 2)⁴ + 14) από −3 έως −2.', 33: 'Αν f(0) = −1 και f′(x) = sin(sin(sin(sin x))) · cos(sin(sin x)) · cos(sin x) · cos x, να βρεθεί η συνάρτηση f.', 34: 'Αν −1 ≤ f(x) ≤ 1 και ∫₀¹ f(x) dx = 0, να βρεθεί η μέγιστη τιμή του ολοκληρώματος ∫₀¹ f³(x) dx.', 35: 'Αν 3z₁² − 2z₁z₂ + 2z₂² = 0 και Re((z₁ − 2)/(z₁ + 2)) = 0, να βρεθεί το εμβαδόν του τριγώνου P₁OP₂.', 36: 'Οι λύσεις των ασκήσεων του σχολικού βιβλίου των Μαθηματικών κατεύθυνσης της Γ΄ Λυκείου, σε αρχείο PDF.', 37: 'Όλα τα θέματα των Πανελλαδικών εξετάσεων 2000–2012 στα Μαθηματικά κατεύθυνσης και Γενικής Παιδείας, σε αρχεία Word.', 38: 'Πώς βρίσκουμε την παράγωγο της y = x^(xˣ) με λογαρίθμιση: ένα βίντεο στο YouTube (στα αγγλικά).', 39: 'Αν η f είναι δύο φορές παραγωγίσιμη με ∫₀¹ f = 2∫ f από 1/4 έως 3/4, να αποδειχθεί ότι f″(x₀) = 0 για κάποιο x₀ ∈ (0, 1).', 40: 'Να υπολογιστεί το ορισμένο ολοκλήρωμα ∫₀¹ ln(x + 1)/x dx (πρόταση του Brian Bradie).', 41: 'Αν f(0) = 0, g(0) = π, f(1) = 1004, g(1) = 1 και g ≠ 0, να υπολογιστεί ένα ολοκλήρωμα που είναι η παράγωγος του f(g + 1/g).', 42: 'Να υπολογιστεί το ∫ (√(1 − x²) − x)/(x³ − x² − x + 1 − √(1 − x²) + x√(1 − x²)) dx.', 43: 'Αν z⁷ = 1 και z ≠ 1, να υπολογιστεί η τιμή της παράστασης z¹⁰⁰ + 1/z¹⁰⁰ + z³⁰⁰ + 1/z³⁰⁰ + z⁵⁰⁰ + 1/z⁵⁰⁰.', 44: 'Το lisari συγκέντρωσε σε μία σελίδα σχεδόν όλο το διαθέσιμο υλικό για τους μιγαδικούς αριθμούς, για καθηγητές και μαθητές.', 45: 'Οι ασκήσεις του Ν. Σ. Μαυρογιάννη για τα Μαθηματικά θετικής και τεχνολογικής κατεύθυνσης της Γ΄ Λυκείου, σε αρχείο PDF.', 47: 'Τα βασικά τριγωνομετρικά όρια lim sin x/x = 1 στο 0, lim sin x/x = 0 στο ±∞ και lim sin mx/(nx) = m/n, με τη γραφική παράσταση.', 48: 'Άθροισμα, διαφορά, γινόμενο και πηλίκο συναρτήσεων, τα πεδία ορισμού τους και σημαντικές παρατηρήσεις.', 49: 'Πότε δύο συναρτήσεις είναι ίσες, και η διαφορά ανάμεσα στην ισότητα σε ένα υποσύνολο και την ισότητα στο πεδίο ορισμού.'}

BLK=re.compile(r'<div[^>]*>\s*(?:<a [^>]*>)?\s*<img[^>]*>\s*(?:</a>)?\s*</div>')
UMI={cp:chr(ord('a')+cp-0x1D44E) for cp in range(0x1D44E,0x1D468)}|{0x1D455:'h'}|{cp:chr(ord('A')+cp-0x1D434) for cp in range(0x1D434,0x1D44E)}|{0x1D6ED:'M',0x1D6E2:'A'}|{cp:chr(ord('0')+cp-0x1D7CE) for cp in range(0x1D7CE,0x1D7D8)}|{cp:chr(ord('a')+cp-0x1D482) for cp in range(0x1D482,0x1D49C)}|{cp:chr(ord('A')+cp-0x1D468) for cp in range(0x1D468,0x1D482)}|{cp:chr(ord('a')+cp-0x1D41A) for cp in range(0x1D41A,0x1D434)}
out={};SZ={}
for k,p in enumerate(ids):
    if k in SKIP: continue
    j=json.load(open(p+'.json'));c=j['content']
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
