"""c39: Μαθηματικά κατεύθυνσης Γ Λυκείου 1–11/2014. Κατά c-checklist."""
import json,re,html,sys
sys.path.insert(0,'../..');sys.path.insert(0,'../retro');import light,imgsize
from afix import afix
ids=open('ids.txt').read().split()
P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle {t}$</div>'
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
SKIP={9:'νεκρό κύριο περιεχόμενο: το ηλεκτρονικό βιβλίο ήταν αρχείο Flash στο Dropbox (404)',
 10:'νεκρό κύριο περιεχόμενο: η παρουσίαση στο SlideShare δεν υπάρχει (404)',
 12:'νεκρό κύριο περιεχόμενο: η παρουσίαση στο SlideShare δεν υπάρχει (404)',
 15:'νεκρό κύριο περιεχόμενο: τα θέματα 2014 στο SlideShare δεν υπάρχουν (404)',
 17:'νεκρό κύριο περιεχόμενο: και τα 36 αρχεία ήταν στο moschonas.gr, που δεν υπάρχει πια',
 20:'νεκρό κύριο περιεχόμενο: η παρουσίαση στο SlideShare δεν υπάρχει (404)',
 27:'νεκρό κύριο περιεχόμενο: τα θέματα της Τράπεζας ΕΜΕ 2014 στο hms.gr 404',
 38:'ξεπερασμένη ανακοίνωση έκδοσης βιβλίου (2014) χωρίς υλικό'}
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
    c=re.sub(r' style="background-color: #ffe599;[^"]*"','',c)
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
L28=['f','\\Delta','D:f(\\alpha)+f(\\beta)\\ge 2f\\left(\\frac{\\alpha+\\beta}{2}\\right)','\\alpha,\\beta\\in\\Delta','D:f(x)=\\frac{2-x^2}{x+1},\\ x\\gt -1','f','\\alpha\\gt\\frac{1}{e},\\ \\beta\\gt\\frac{1}{e}','D:\\frac{2-\\ln^2\\alpha}{\\ln\\alpha+1}+\\frac{2-\\ln^2\\beta}{\\ln\\beta+1}\\ge 2\\cdot\\frac{2-\\ln^2\\sqrt{\\alpha\\beta}}{\\ln\\sqrt{\\alpha\\beta}+1}']
L31=['f:(0,+\\infty)\\to\\mathbb{R}','D:f(x)=2x^4+3\\ln x+2','f','f','D:\\lambda^4=\\frac{3}{2}\\ln\\frac{1}{\\lambda}-1','\\lambda\\gt 0','f','D:I=\\int_0^4 f^{-1}(t)\\,dt']
L32=['f','D:f(x)=3\\ln\\left(x\\cdot e^{1-x}\\right)+2,\\ x\\gt 0','f','f','D:3f(x)+2011=0','C_f',"x'x",'x=1','x=2']
L33=['f:\\mathbb{R}^*\\to\\mathbb{R}','(-\\infty,0)','(0,+\\infty)','D:F(x)=\\int_2^x f(t)\\,dt+\\int_2^{2010-x}f(t)\\,dt','g','D:g(x)=\\int_2^x f(t)\\,dt','D:F(x)=\\int_2^x f(t)\\,dt+\\int_2^{2010-x}f(t)\\,dt','F','D:F(x)\\ge 2\\int_2^{1005}f(t)\\,dt','x\\in(0,2010)']
L34=['f,g','D:f(x)=-2+\\frac{2}{x}','g(x)=3\\ln x','x\\in(0,+\\infty)','h','h(x)=f(x)-g(x)','f','g','x=1','x=\\lambda','\\lambda\\gt 0','D:\\lim_{\\lambda\\to+\\infty}E(\\lambda)','D:\\lim_{\\lambda\\to 0^+}E(\\lambda)']
L35=['f','D:f(x)=\\frac{2\\ln x}{x}+\\lambda x+3,\\ x\\gt 0','\\lambda\\in\\mathbb{R}','C_f','A(1,f(1))','(\\varepsilon)','\\varepsilon: y=3x','\\lambda','f','C_f','+\\infty','C_f','C_f','+\\infty','x=1','x=e']
L36=['f','D:f(x)=\\frac{e}{x}+\\ln x+1,\\ x\\gt 0','f','f','\\xi\\in(1,4)','D:f(\\xi)=3^{\\xi-1}','C_f',"x'x",'x=1','x=e^2']
L37=['f:\\mathbb{R}\\to\\mathbb{R}','f(x)=3e^{2x}-3','g:\\mathbb{R}\\to\\mathbb{R}','D:f(x)\\ge 3\\int_0^2 x\\,g(2x+t)\\,dt','x\\in\\mathbb{R}','D:\\int_0^2 g(t)\\,dt=2','x_0\\in(0,2)','D:\\int_0^{x_0}g(t)\\,dt=1','D:F(x)=x\\int_0^x g(t)\\,dt-x',"D:F'(x)=\\int_0^x g(t)\\,dt+x\\,g(x)-1",'D:x\\,g(x)-1+\\int_0^x g(t)\\,dt=0','(0,x_0)']
L43=['f','\\left[\\frac{1}{2},3\\right]','\\left(\\frac{1}{2},3\\right)','f\\left(\\frac{1}{2}\\right)=2','f(3)=12','\\xi\\in\\left(\\frac{1}{2},3\\right)','C_f','A(\\xi,f(\\xi))','y=4x+2','\\gamma\\in\\left(\\frac{1}{2},3\\right)','C_f','B(\\gamma,f(\\gamma))','O(0,0)']
L44=['D:f(x)=x^2\\cdot e^x','f',"D:f'(x+1)\\gt f(x+1)-f(x)",'x\\gt 0']
L45=['D:f(x)=x+\\ln\\left(x^2+1\\right)','f','\\mathbb{R}','D:x-4=\\ln 17-\\ln\\left(x^2+1\\right)','D:x^3-x^2\\gt\\ln\\frac{x^4+1}{x^6+1}']
L46=['D:f(x)=\\left(x^2+1\\right)\\cdot\\ln x','x\\gt 0','D:2x\\cdot\\ln x+\\frac{1}{x}\\gt 0','x\\gt 0','f','f(x)=0','x_0\\in\\left(\\frac{1}{e},1\\right)','A(x_0,f(x_0))','C_f','C_f']
L48=['D:f(x)=x^{\\frac{1}{2x}},\\ x\\gt 0','f','D:\\sqrt[12]{6}\\lt\\sqrt[10]{5}\\lt\\sqrt[6]{3}']
L49=['D:f(x)=e^x-\\ln(x+1)-1','f','f(x)=0','\\alpha,\\beta\\in\\mathbb{R}','2\\alpha+\\beta\\gt 0','\\alpha+2\\beta-1\\gt 0','D:e^{2\\alpha+\\beta-1}-\\ln(2\\alpha+\\beta)+e^{\\alpha+2\\beta-2}-\\ln(\\alpha+2\\beta-1)\\le 2','\\alpha,\\beta']
L22=['D:z=5+3\\cdot\\frac{1+i\\cdot t}{1-i\\cdot t},\\ t\\in\\mathbb{R}','X','z_1=1+2i','z_2=3+4i','z=x+yi,\\ x,y\\in\\mathbb{R}','D:\\overline{z}=z\\Leftrightarrow z\\in\\mathbb{R}','\\frac{z-z_1}{z-z_2}\\in\\mathbb{R}','z_1,z_2\\in\\mathbb{C}','z\\neq z_2','w=t\\cdot z_1+(1-t)\\cdot z_2','\\mathbb{R}','1+w+w^2=0',
 'w\\neq 1','w^3=1','w^{3\\rho}+w^{3\\rho+1}+w^{3\\rho+2}=0','w^9+w^8+w^{-2}=0','(1+w)^5=-w','\\left(3+3w+5w^2\\right)^{12}=4096','X',
 'D:z=(\\lambda+1)+(3\\lambda+2)i,\\ \\lambda\\in\\mathbb{R}','|w-4-i|=2','|z-w|','D:\\cos^2\\alpha\\cdot z^2-2\\cos\\alpha\\cdot z+\\left(1+\\sin^2\\alpha\\right)=0','\\alpha\\in\\left(-\\frac{\\pi}{2},\\frac{\\pi}{2}\\right)','\\alpha\\in\\left(-\\frac{\\pi}{2},\\frac{\\pi}{2}\\right)',
 'z_1,z_2','z_2\\neq 0','z_1+i\\cdot z_2','z_1-i\\cdot z_2','z_1+\\sqrt{3}\\cdot z_2','|z_2|=2','D:\\mathrm{Re}\\left(z-\\frac{4}{\\overline{z}}\\right)=-7\\,\\mathrm{Re}(z)','D:\\mathrm{Im}\\left(z-\\frac{4}{\\overline{z}}\\right)=-2\\,\\mathrm{Im}(z)',
 '|z+1-i|=2','|w-4-3i|=1','|z|','|w|','|z-w|','X','z\\in\\mathbb{C}','D:|\\mathrm{Im}(z)-1|=|z+i|','z,w\\in\\mathbb{C}','|z-1|=|z-2i|','|w-2|=|w-4i|','|z-w|','D:|z-4-3i|=3',"x'x",'z_1','D:|z_1-(1+3i)|^2+|z_1-(7+3i)|^2=36','D:|z-(8+3i)|','z','X',
 'z=\\alpha+\\beta i','\\alpha,\\beta\\in\\mathbb{R}','w=2\\overline{z}+iz-3','\\mathrm{Re}(w)=2\\alpha-\\beta-3','\\mathrm{Im}(w)=\\alpha-2\\beta','y=2x+1','y=x+1','y=-x-6',
 'D:|1+z\\cdot\\overline{w}|^2-|z+w|^2=\\left(1-|z|^2\\right)\\left(1-|w|^2\\right)','|z|\\lt 1','|w|\\gt 1','D:|1+z\\cdot\\overline{w}|\\lt|z+w|','z,w\\in\\mathbb{C}','z\\cdot\\overline{w}+\\overline{z}\\cdot w\\le|z|^2+|w|^2','\\frac{1}{2}\\left(z\\cdot\\overline{w}+\\overline{z}\\cdot w\\right)\\le|z|\\,|w|']
assert len(L22)==67
S4E='http://www.study4exams.gr/math_k/pdf/MK_ED/MK_ED%d_%s.pdf'
F16=lambda c:('<div dir="ltr" style="text-align: left;" trbidi="on">\n<div style="text-align: justify;">\nΤα διαγωνίσματα του study4exams σε αρχεία PDF:</div>\n<ul>\n'
 +''.join(f'<li>{n}ο Διαγώνισμα ({u}): <a href="{S4E%(n,"EKF")}" target="_blank" rel="noopener">Θέματα</a> · <a href="{S4E%(n,"LYS")}" target="_blank" rel="noopener">Ενδεικτικές απαντήσεις</a></li>\n' for n,u in [(1,'Κεφάλαιο 1, 2'),(2,'Κεφάλαια 1, 2, 3'),(3,'Κεφάλαια 1, 2, 3'),(4,"εφ' όλης της ύλης"),(5,"εφ' όλης της ύλης"),(6,"εφ' όλης της ύλης")])
 +'</ul>\n<div style="text-align: left;">\nΠηγή: <a href="http://www.study4exams.gr/">study4exams.gr</a></div>\n</div>')
def C16(c):
    assert len(re.findall(r'MK_ED\d_(?:EKF|LYS)\.pdf',c))==12; return F16(c)
FULL={16:C16}
ST={0:P0('Επαναληπτικό διαγώνισμα στους μιγαδικούς και τις συναρτήσεις για τη Γ΄ Λυκείου, σε αρχείο PDF.'),
 1:PDFI('Μια συλλογή 50 ασκήσεων στον Διαφορικό Λογισμό'),
 2:P0('Θέματα εξετάσεων και επαναληπτικά θέματα στα Μαθηματικά Κατεύθυνσης, συγκεντρωμένα από διάφορες πηγές.'),
 3:P0('Διαγώνισμα 1ου τετραμήνου στους μιγαδικούς αριθμούς, σε παρουσίαση.'),
 4:P0('Βίντεο (TEDx, στα αγγλικά): σε τι χρησιμεύουν οι παράγωγοι και τα ολοκληρώματα;'),
 5:P0('Εξειδικευμένα θέματα στις σχέσεις των μέτρων μιγαδικών αριθμών, σε παρουσίαση.'),
 6:P0('Υπάρχει συνεχής μη σταθερή συνάρτηση με τοπικό ελάχιστο σε κάθε πραγματικό αριθμό;'),
 7:P0('Η έννοια της συνάρτησης: πεδίο ορισμού, σύνολο τιμών και γραφική παράσταση.'),
 8:P0('Ο γεωμετρικός τόπος των $z$ με $\\left|\\frac{z^2+9}{z}\\right|=6$: δύο κύκλοι, με τη λύση.'),
 11:P0('Τα θέματα και οι λύσεις των Πανελλαδικών 2014 στα Μαθηματικά.'),
 13:P0('Επαναληπτικές ασκήσεις στους μιγαδικούς αριθμούς, σε παρουσίαση.'),
 14:P0('Πέντε διαγωνίσματα στα Μαθηματικά Κατεύθυνσης, με τις απαντήσεις τους, σε αρχεία PDF.'),
 16:P0('Έξι διαγωνίσματα με θέματα και ενδεικτικές απαντήσεις.'),
 18:P0('Τα κριτήρια αξιολόγησης του Κέντρου Εκπαιδευτικής Έρευνας για όλες τις τάξεις του Λυκείου, σε word και pdf.'),
 19:P0('Φυλλάδιο με επαναληπτικά θέματα στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου.'),
 21:P0('Διαγωνίσματα προσομοίωσης 2014 στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου.'),
 22:P0('Δώδεκα επαναληπτικές ασκήσεις στους μιγαδικούς αριθμούς.'),
 23:P0('20 επαναληπτικά θέματα (τεύχος 2) με τις λύσεις τους.'),
 24:P0('Προτεινόμενα θέματα στους μιγαδικούς, τα όρια, τον Διαφορικό και τον Ολοκληρωτικό Λογισμό, σε παρουσιάσεις.'),
 25:P0('Επιλεγμένες ασκήσεις με λύσεις για τις τελικές επαναλήψεις, σε παρουσιάσεις.'),
 26:P0('Φυλλάδιο συνδυαστικών επαναληπτικών ασκήσεων αυξημένης δυσκολίας, σε αρχείο PDF.'),
 28:P0('Κυρτή συνάρτηση και η ανισότητα $f(\\alpha)+f(\\beta)\\ge 2f\\left(\\frac{\\alpha+\\beta}{2}\\right)$.'),
 29:P0('Το διαγώνισμα προσομοίωσης 2014 της Περιφέρειας Βορείου Αιγαίου, με τις λύσεις του.'),
 30:P0('Βίντεο: η γραφική παράσταση της $x\\sin\\frac{1}{x}$ κοντά στο $0$ και το όριό της.'),
 31:P0('Η $f(x)=2x^4+3\\ln x+2$: μονοτονία, σύνολο τιμών, μια εξίσωση και ένα ολοκλήρωμα της $f^{-1}$.'),
 32:P0('Η $f(x)=3\\ln\\left(x e^{1-x}\\right)+2$: μονοτονία, σύνολο τιμών, πλήθος λύσεων και εμβαδόν.'),
 33:P0('Συνάρτηση που ορίζεται από ολοκληρώματα: πεδίο ορισμού, μονοτονία και ανισότητα.'),
 34:P0('Οι $f(x)=-2+\\frac{2}{x}$ και $g(x)=3\\ln x$: πρόσημο της διαφοράς, εμβαδόν και όρια.'),
 35:P0('Η $f(x)=\\frac{2\\ln x}{x}+\\lambda x+3$: παράμετρος, μονοτονία, πλάγια ασύμπτωτη και εμβαδόν.'),
 36:P0('Η $f(x)=\\frac{e}{x}+\\ln x+1$: ακρότατα, ασύμπτωτες, ύπαρξη ρίζας και εμβαδόν.'),
 37:P0('Από μια ανισότητα με ολοκλήρωμα: τιμή ολοκληρώματος, Bolzano και Rolle.'),
 39:P0('Ακρότατα και φράγματα στα μέτρα μιγαδικών: ένα άρθρο για τις συνηθισμένες ελλιπείς λύσεις.'),
 40:P0('Επαναληπτικό διαγώνισμα (Φεβρουάριος 2014) στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου.'),
 41:P0('Ένα ολοκλήρωμα με $(x+a)^{x+a}$ και $(x+b)^{x+b}$ που απλοποιείται σε διαφορά δύο όρων.'),
 42:P0('Η $f(x)=\\int_0^x\\frac{dt}{1+t^2}$: τιμές, ένα ολοκλήρωμα και η σταθερή $f(x)+f\\left(\\frac1x\\right)$.'),
 43:P0('Θεώρημα μέσης τιμής και Rolle για εφαπτομένες με δοσμένη κλίση ή που διέρχονται από την αρχή.'),
 44:P0('Η $f(x)=x^2e^x$: κυρτότητα και μια ανισότητα με το θεώρημα μέσης τιμής.'),
 45:P0('Η $f(x)=x+\\ln\\left(x^2+1\\right)$: μονοτονία, εξίσωση και ανίσωση.'),
 46:P0('Η $f(x)=\\left(x^2+1\\right)\\ln x$: μονοτονία, σημείο καμπής και ασύμπτωτες.'),
 47:P0('Από την $f(xy+1)=f(x)f(y)-f(y)-x+2$ να βρεθεί το $10f(2006)+f(0)$.'),
 48:P0('Η $f(x)=x^{\\frac{1}{2x}}$ και μια σύγκριση ριζών.'),
 49:P0('Η $f(x)=e^x-\\ln(x+1)-1$: μονοτονία, σύνολο τιμών και εύρεση δύο αριθμών από μια ανισότητα.')}
PRE={22:SUBI(L22),28:SUBI(L28),32:SUBI(L32),33:SUBI(L33),35:SUBI(L35),36:SUBI(L36),37:SUBI(L37),43:SUBI(L43),44:SUBI(L44),45:SUBI(L45),46:SUBI(L46),48:SUBI(L48),49:SUBI(L49),
 31:CH(SUBI(L31),RX(r'έχει μοναδική λύση για κάθε (\$\\lambda\\gt 0\$)',r'έχει μοναδική λύση \1')),
 34:CH(SUBI(L34),RX(r'όπου (\$\\lambda\\gt 0\$)\.',r'όπου \1. Έστω $E(\\lambda)$ το εμβαδόν αυτό.')),
 2:CH(UNW('dimoshopoulos.gr'),RX(r'<div style="text-align: justify;">\nΕ\.Μ\.Ε\. Τράπεζα Θεμάτων Γ Λυκείου 2014</div>.*?hms\.gr</a></div>\n<div style="text-align: center;">\n________\._________</div>\n','')),
 14:UNW('globalsch-autosch/iware'),
 18:RX(r' , <a href="https://drive\.google\.com/file/d/0B9uh0VymSVrpTy03QnJFTnQtMlU[^"]*">pdf \(2001\)</a>',''),
 41:RX(r'Έστω \$a,b\$ θετικοί αριθμοί\. Να υπολογιστεί το ολοκλήρωμα',r'Έστω $a,b$ πραγματικοί αριθμοί μεγαλύτεροι του $1$. Να υπολογιστεί το ολοκλήρωμα')}
FIMG={}
TY={8:[('- 36 = 0$</span>','+ \\dfrac{81}{z\\bar z} - 36 = 0$</span>'),('κα λίγο ανορθόδοξα ό Φώτης ,','και λίγο ανορθόδοξα, ο Φώτης,')],
 46:[('ως τη μονοτονία','ως προς τη μονοτονία')],
 6:[('$f:R\\rightarrow{R}$','$f:\\mathbb{R}\\to\\mathbb{R}$')],
 47:[('$f: R\\rightarrow{R}$','$f:\\mathbb{R}\\to\\mathbb{R}$'),('$x,y\\in{R}$','$x,y\\in\\mathbb{R}$')],
 42:[('$χ&gt;0$','$x&gt;0$')]}
GL=[('Nα ','Να '),('Toυ ','Του '),('Tου ','Του '),('Tων ','Των '),('Tα ','Τα '),('Kάντε','Κάντε'),('Aν ','Αν '),('Aπό','Από'),('Mε ','Με '),('΄Εστω','Έστω'),('∆','Δ'),('µ','μ'),('′′′',"'''"),('′′',"''"),('′',"'"),('◦','\\circ '),
    ('\\Re','\\mathbb{R}'),('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/'),('http://eisatopon.blogspot.gr/','https://www.eisatopon.gr/'),('\\mathbb R','\\mathbb{R}'),('Aπαντήσεις','Απαντήσεις'),('Eπαναληπτικές','Επαναληπτικές')]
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
TITLE={0:'📝 Επαναληπτικό διαγώνισμα: μιγαδικοί και συναρτήσεις (PDF)',
1:'📄 Συλλογή 50 ασκήσεων στον Διαφορικό Λογισμό (PDF)',
2:'📚 Μαθηματικά Γ΄ Λυκείου: τράπεζα θεμάτων και επαναληπτικά θέματα',
3:'📝 Διαγώνισμα 1ου τετραμήνου στους μιγαδικούς αριθμούς',
4:'🎥 Σε τι χρησιμεύουν οι παράγωγοι και τα ολοκληρώματα (TEDx)',
5:'📄 Εξειδικευμένα θέματα στις σχέσεις μέτρων μιγαδικών',
6:'📈 Συνεχής, μη σταθερή, με τοπικό ελάχιστο παντού; Υπάρχει;',
7:'📈 Η έννοια της συνάρτησης: πεδίο ορισμού και σύνολο τιμών',
8:'📈 Γεωμετρικός τόπος: |(z² + 9)/z| = 6, με λύση',
11:'📝 Πανελλαδικές 2014: θέματα και λύσεις στα Μαθηματικά',
13:'📝 Επαναληπτικές ασκήσεις στους μιγαδικούς αριθμούς',
14:'📝 Πέντε διαγωνίσματα με απαντήσεις (PDF)',
16:'📝 Έξι διαγωνίσματα του study4exams με απαντήσεις (PDF)',
18:'📚 Κριτήρια αξιολόγησης ΚΕΕ για το Λύκειο σε word και pdf',
19:'📝 Επαναληπτικά θέματα στα Μαθηματικά Κατεύθυνσης',
21:'📝 Διαγωνίσματα προσομοίωσης 2014 στα Μαθηματικά Κατεύθυνσης',
22:'📈 12 επαναληπτικές ασκήσεις στους μιγαδικούς αριθμούς',
23:'📝 20 επαναληπτικά θέματα, τεύχος 2, με λύσεις',
24:'📝 Προτεινόμενα θέματα για όλη την ύλη',
25:'📝 Επιλεγμένες ασκήσεις με λύσεις για τις τελικές επαναλήψεις',
26:'📄 Συνδυαστικές επαναληπτικές ασκήσεις αυξημένης δυσκολίας (PDF)',
28:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 14: κυρτότητα και ανισότητα',
29:'📝 Διαγώνισμα προσομοίωσης Βορείου Αιγαίου 2014 με λύσεις',
30:'📈 Ανάλυση: το όριο της x·ημ(1/x) σε βίντεο',
31:'📈 Επαναληπτικά θέματα (Κεφ. 4ο), άσκηση 7: f(x) = 2x⁴ + 3ln x + 2',
32:'📈 Επαναληπτικά θέματα (Κεφ. 4ο), άσκηση 6: f(x) = 3ln(x·e^(1−x)) + 2',
33:'📈 Επαναληπτικά θέματα (Κεφ. 4ο), άσκηση 5: F(x) = ∫₂ˣ f + ∫₂^(2010−x) f',
34:'📈 Επαναληπτικά θέματα (Κεφ. 4ο), άσκηση 4: εμβαδόν και όρια',
35:'📈 Επαναληπτικά θέματα (Κεφ. 4ο), άσκηση 3: f(x) = 2ln x/x + λx + 3',
36:'📈 Επαναληπτικά θέματα (Κεφ. 4ο), άσκηση 2: f(x) = e/x + ln x + 1',
37:'📈 Επαναληπτικά θέματα (Κεφ. 4ο), άσκηση 1: ανισότητα με ολοκλήρωμα',
39:'📄 Ακρότατα και φράγματα στα μέτρα μιγαδικών (PDF)',
40:'📝 Επαναληπτικό διαγώνισμα Φεβρουαρίου 2014',
41:'∫ Ολοκλήρωμα: Japan Integral (2)',
42:'∫ Ολοκλήρωμα: Japan Integral (1)',
43:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 13: ΘΜΤ και Rolle',
44:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 12: f(x) = x²eˣ',
45:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 11: f(x) = x + ln(x² + 1)',
46:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 10: f(x) = (x² + 1)ln x',
47:'📈 Συναρτησιακές σχέσεις - Άσκηση 64',
48:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 9: f(x) = x^(1/(2x))',
49:'📈 Επαναληπτικά θέματα (Κεφ. 3ο), άσκηση 8: f(x) = eˣ − ln(x + 1) − 1'}
D={0:'Επαναληπτικό διαγώνισμα στους μιγαδικούς αριθμούς και τις συναρτήσεις για τη Γ΄ Λυκείου, σε αρχείο PDF.',
1:'Μια συλλογή 50 ασκήσεων στον Διαφορικό Λογισμό για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε αρχείο PDF.',
2:'Τράπεζα θεμάτων, ασκήσεις εφ’ όλης της ύλης και επαναληπτικά θέματα για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου.',
3:'Διαγώνισμα 1ου τετραμήνου στους μιγαδικούς αριθμούς για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε παρουσίαση.',
4:'Ομιλία TEDx (στα αγγλικά) για το πού χρησιμοποιούνται οι παράγωγοι και τα ολοκληρώματα στην πράξη.',
5:'Εξειδικευμένα θέματα στις σχέσεις των μέτρων μιγαδικών: λυμένες ασκήσεις, γενικεύσεις και θέματα εξετάσεων.',
6:'Υπάρχει συνεχής, μη σταθερή f: ℝ → ℝ που να έχει τοπικό ελάχιστο σε κάθε πραγματικό αριθμό;',
7:'Η έννοια της συνάρτησης: ορισμός, πεδίο ορισμού, σύνολο τιμών και η γραφική τους ερμηνεία ως προβολές.',
8:'Να βρεθεί ο γεωμετρικός τόπος των z με |(z² + 9)/z| = 6. Είναι δύο κύκλοι· με αναλυτική λύση.',
11:'Τα θέματα και οι λύσεις των Πανελλαδικών Εξετάσεων 2014 στα Μαθηματικά, Ημερήσια, Εσπερινά και ΕΠΑ.Λ.',
13:'Επαναληπτικές ασκήσεις στους μιγαδικούς αριθμούς για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, σε παρουσίαση.',
14:'Πέντε διαγωνίσματα στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, με τις απαντήσεις τους, σε αρχεία PDF.',
16:'Έξι διαγωνίσματα του study4exams στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, με θέματα και ενδεικτικές απαντήσεις.',
18:'Τα κριτήρια αξιολόγησης του Κέντρου Εκπαιδευτικής Έρευνας για Α΄, Β΄ και Γ΄ Λυκείου, σε word και pdf.',
19:'Φυλλάδιο με επαναληπτικά θέματα στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, με σύνδεσμο για περισσότερα.',
21:'Διαγωνίσματα προσομοίωσης 2014 στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, από το lisari.',
22:'Δώδεκα επαναληπτικές ασκήσεις στους μιγαδικούς αριθμούς: γεωμετρικοί τόποι, μέτρα, ρίζες της μονάδας.',
23:'Είκοσι επαναληπτικά θέματα (τεύχος 2) για τα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου, με τις λύσεις τους.',
24:'Προτεινόμενα θέματα στους μιγαδικούς, τα όρια, τον Διαφορικό και τον Ολοκληρωτικό Λογισμό, σε παρουσιάσεις.',
25:'Επιλεγμένες ασκήσεις με λύσεις στους μιγαδικούς, τα όρια, τις παραγώγους και τα ολοκληρώματα, σε παρουσιάσεις.',
26:'Φυλλάδιο με συνδυαστικές επαναληπτικές ασκήσεις αυξημένης δυσκολίας σε όλη την ύλη, σε αρχείο PDF.',
28:'Αν η f είναι κυρτή, f(α) + f(β) ≥ 2f((α + β)/2). Εφαρμογή στην f(x) = (2 − x²)/(x + 1) για α, β > 1/e.',
29:'Το διαγώνισμα προσομοίωσης 2014 της Περιφέρειας Βορείου Αιγαίου στα Μαθηματικά, με τις λύσεις του.',
30:'Βίντεο με τη γραφική παράσταση της x·ημ(1/x) κοντά στο 0, που δείχνει γιατί το όριό της είναι 0.',
31:'Η f(x) = 2x⁴ + 3ln x + 2: μονοτονία, σύνολο τιμών, μια εξίσωση με μοναδική λύση και ∫₀⁴ f⁻¹(t)dt.',
32:'Η f(x) = 3ln(x·e^(1−x)) + 2: μονοτονία, σύνολο τιμών, πλήθος λύσεων της 3f(x) + 2011 = 0 και εμβαδόν.',
33:'Για f γνησίως αύξουσα στα (−∞, 0) και (0, +∞): πεδίο ορισμού, μονοτονία και ελάχιστο της F(x).',
34:'Για f(x) = −2 + 2/x και g(x) = 3ln x: πρόσημο της f − g, εμβαδόν E(λ) και τα όριά του.',
35:'Η f(x) = 2ln x/x + λx + 3: η τιμή του λ από την εφαπτομένη, μονοτονία, πλάγια ασύμπτωτη και εμβαδόν.',
36:'Η f(x) = e/x + ln x + 1: μονοτονία, ακρότατα, ασύμπτωτες, ύπαρξη ξ με f(ξ) = 3^(ξ−1) και εμβαδόν.',
37:'Αν 3e^(2x) − 3 ≥ 3∫₀² x g(2x + t)dt, τότε ∫₀² g = 2, και με Bolzano και Rolle μια εξίσωση έχει λύση.',
39:'Ακρότατα και φράγματα στα μέτρα μιγαδικών: άρθρο για τις συνηθισμένες ελλιπείς ή λάθος λύσεις, σε PDF.',
40:'Επαναληπτικό διαγώνισμα (Φεβρουάριος 2014) στα Μαθηματικά Κατεύθυνσης Γ΄ Λυκείου.',
41:'Για a, b > 1 να υπολογιστεί ένα ολοκλήρωμα από 0 έως 1 με (x + a)^(x + a) και (x + b)^(x + b).',
42:'Η f(x) = ∫₀ˣ dt/(1 + t²): η τιμή f(√3), το ∫₀^√3 x f(x)dx και η σταθερή f(x) + f(1/x) για x > 0.',
43:'Αν f(1/2) = 2 και f(3) = 12, υπάρχουν εφαπτομένες παράλληλη στην y = 4x + 2 και μία που περνά από το O.',
44:'Η f(x) = x²eˣ: κυρτότητα και η ανισότητα f′(x + 1) > f(x + 1) − f(x) για x > 0.',
45:'Η f(x) = x + ln(x² + 1) είναι γνησίως αύξουσα· μια εξίσωση και μια ανίσωση με τη μονοτονία της.',
46:'Η f(x) = (x² + 1)ln x: μια ανισότητα, μονοτονία, μοναδικό σημείο καμπής στο (1/e, 1) και ασύμπτωτες.',
47:'Αν f(xy + 1) = f(x)f(y) − f(y) − x + 2 για κάθε x, y, να βρεθεί το 10f(2006) + f(0) (Singapore 2006).',
48:'Η f(x) = x^(1/(2x)): μονοτονία και σύγκριση των ριζών ¹²√6, ¹⁰√5 και ⁶√3.',
49:'Η f(x) = eˣ − ln(x + 1) − 1: μονοτονία, σύνολο τιμών, μια εξίσωση και εύρεση των α, β από μια ανισότητα.'}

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
        if '#cc0000' in c[:800] and BLK.search(c):
            m=BLK.search(c);i=m.start();c=c[:i]+ST[k]+c[i:]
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
