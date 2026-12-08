import json,sys,re
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools');import bl
mode=sys.argv[1]
E_={}
def ed(pid,pairs): E_.setdefault(pid,[]).extend(pairs)
# 0 sphere cap draft formula
ed('4002373516075777307',[(re.compile(r'<div style="margin: 23px 0px; overflow-x: auto; text-align: center;">\s*\\\[\s*r\^2=\(R-h\)\^2_\{\\vphantom\{\|\}\}\\!\\!\\!\\!\\!\\!\s*\\quad\\text\{\(όχι\)\}\s*\\\]\s*</div>\s*'),'')])
# 8 Oppenheim equality condition + 12 alt
ed('6395761373446691224',[('\\frac{x}{\\sin2A}\n=\n\\frac{y}{\\sin2B}\n=\n\\frac{z}{\\sin2C}','\\frac{x}{\\cot A}\n=\n\\frac{y}{\\cot B}\n=\n\\frac{z}{\\cot C}'),
 (re.compile(r'alt="&lt;!--SEO TITLE.*?"'),'alt="Τρίγωνο ABC με πλευρές a, b, c και γωνίες A, B, C για την ανισότητα του Oppenheim"')])
# 17 alt AI garbage
ed('9044571940477852381',[(re.compile(r'alt="δεν μπορώ να συνεχίσω[^"]*"'),'alt="Οπτική απόδειξη του τύπου για το εμβαδόν του κύκλου με ομόκεντρους δακτυλίους"')])
# 36
ed('5464607722257501567',[('γεωμετρικό σχήμα ."','γεωμετρικό σχήμα."')])
# 78/79 Pharaoh
ed('4335664701131474511',[('\\( m = 5, \\quad n = 2, \\quad k = 1, \\quad p = 2 \\)','\\( m = 18, \\quad n = 7, \\quad k = 3, \\quad p = 2 \\)'),
 ('\\( a = 21, \\quad b = 20, \\quad c = 29 \\)','\\( a = 825, \\quad b = 756, \\quad c = 1119 \\)'),
 ('Δηλαδή: \\( 20 \\times 21 \\times 29 \\), με \\( 29^2 = 20^2 + 21^2 \\).','Δηλαδή: \\( 756 \\times 825 \\times 1119 \\), με \\( 1119^2 = 756^2 + 825^2 \\).'),
 ('<p>Αυτό ταιριάζει με το παράδειγμα της εικόνας!</p>','<p>Πράγματι, \\( 756 \\cdot 825 \\cdot 1119 = 697.920.300 = 2 \\cdot 348.960.150 \\): δύο ιερείς, με 348.960.150 πέτρες ο καθένας.</p>')])
# 81/82 billiards
NEW2='''<h3 style="color: #166534; margin-top: 0px;">✅ Τι γνωρίζουμε σήμερα</h3>

<p>Το πρόβλημα παραμένει <strong>ανοιχτό</strong>: κανείς δεν έχει αποδείξει ακόμη ότι κάθε πολύγωνο έχει περιοδική τροχιά μπιλιάρδου. Έχουν όμως αποδειχθεί σημαντικές ειδικές περιπτώσεις:</p>
<ul>
 <li><strong>Οξυγώνια τρίγωνα:</strong> η τροχιά του Fagnano, που ενώνει τα ίχνη των τριών υψών, είναι περιοδική (18ος αιώνας).</li>
 <li><strong>Πολύγωνα με ρητές γωνίες:</strong> ο <strong>Howard Masur</strong> απέδειξε το 1986 ότι έχουν πάντα περιοδικές τροχιές.</li>
 <li><strong>Τρίγωνα με όλες τις γωνίες έως 100°:</strong> ο <strong>Richard Schwartz</strong> απέδειξε το 2009 ότι έχουν περιοδικές τροχιές.</li>
</ul>
<p>Για τα γενικά αμβλυγώνια τρίγωνα, και πολύ περισσότερο για τα γενικά πολύγωνα, το ερώτημα μένει αναπάντητο.</p>
</div>

<!--SECTION 3 - Η ΣΗΜΑΣΙΑ (μπλε-σκούρο μπάρα)-->
<div style="background-color: #eff6ff; border-left: 5px solid rgb(30, 64, 175); border-radius: 8px; margin: 24px 0px; padding: 18px 22px;">
<h3 style="color: #1e40af; margin-top: 0px;">🌌 Γιατί έχει σημασία</h3>

<p>Το ερώτημα συνδέει τη γεωμετρία με τη <strong>θεωρία των δυναμικών συστημάτων</strong>, τη <strong>γεωδαισιακή ροή</strong> σε επιφάνειες και τη θεωρία των χώρων <strong>Teichmüller</strong>. Το ότι ένα πρόβλημα τόσο απλό στη διατύπωση παραμένει άλυτο δείχνει πόσο βαθιά μπορεί να κρύβεται η τάξη ακόμα και σε φαινομενικά χαοτικά συστήματα.</p>

<p><em>— Η ομάδα του eisatopon.gr</em></p>
</div>'''
ed('4315798551734647501',[(re.compile(r'<h3 style="color: #166534; margin-top: 0px;">✅ Η λύση του Giovanni Forni</h3>.*?<p><em>— Η ομάδα του eisatopon\.gr</em></p>\s*</div>',re.S),NEW2),
 ('η ύπαρξη τέτοιων τροχιών ήταν γνωστή ήδη από τον 19ο αιώνα. Όμως για <strong>άρρητες γωνίες</strong> — δηλαδή γωνίες που δεν είναι ρητά πολλαπλάσια του π — το πρόβλημα παρέμενε ανοιχτό.','η ύπαρξη τέτοιων τροχιών αποδείχθηκε από τον Howard Masur το 1986. Όμως για <strong>άρρητες γωνίες</strong> — δηλαδή γωνίες που δεν είναι ρητά πολλαπλάσια του π — το πρόβλημα παραμένει ανοιχτό.')])
# 83-86 Archimedes
ed('845343455545793074',[('<ul> <li>\\( OC = OD \\) (ακτίνες του κύκλου) ⇒ το τρίγωνο \\( OCD \\) είναι <strong>ισοσκελές</strong>.</li> <li>\\( CD = OC \\) (από την κατασκευή) ⇒ το τρίγωνο \\( OCD \\) είναι στην πραγματικότητα <strong>ισόπλευρο</strong>.</li> </ul><p>Αλλά \\( CD = OC = OD \\), άρα το τρίγωνο \\( OCD \\) είναι <strong>ισόπλευρο</strong>.</p>',
  '<ul> <li>\\( CD = OC \\) (από την κατασκευή, ίσο με την ακτίνα) ⇒ το τρίγωνο \\( OCD \\) είναι <strong>ισοσκελές</strong>, με \\( \\angle CDO = \\angle COD \\).</li> <li>\\( OC = OB \\) (ακτίνες του κύκλου) ⇒ το τρίγωνο \\( OCB \\) είναι <strong>ισοσκελές</strong>.</li> </ul>'),
 ('<li>Από το τρίγωνο \\( OBD \\) (με \\( B, C, D \\) ευθυγραμμισμένα), η γωνία \\( \\angle AOB \\) (που είναι η αρχική γωνία) ισούται με \\( \\angle OBD = \\angle OBC + \\angle CBD = 2 \\angle COD + \\angle COD = 3 \\angle COD \\).</li>',
  '<li>Τα \\( A, O, D \\) είναι συνευθειακά, άρα η αρχική γωνία \\( \\angle AOB \\) είναι εξωτερική γωνία του τριγώνου \\( OBD \\) και ισούται με \\( \\angle OBD + \\angle ODB = 2 \\angle COD + \\angle COD = 3 \\angle COD \\).</li>'),
 ('η γωνία \\( \\angle DOC \\) (ή \\( \\angle AOC \\)) είναι','η γωνία \\( \\angle DOC \\) είναι')])
# 117 Gromov alt
ed('8574720746700176155',[('alt="ikhail Gromov','alt="Mikhail Gromov')])
# 130 phi
ed('3381803843322503399',[('<mi>ϕ</mi><mo>=</mo><mfrac><mrow><mi>A</mi><mi>B</mi></mrow><mrow><mi>C</mi><mi>B</mi></mrow></mfrac>','<mi>ϕ</mi><mo>=</mo><mfrac><mrow><mi>A</mi><mi>B</mi></mrow><mrow><mi>A</mi><mi>C</mi></mrow></mfrac>')])
# 179 tournament
ed('7100600132548278087',[('ο \\(A\\)\xa0να έχει νικήσει τον \\(B\\), ο \\(B\\)\xa0τον \\(C\\), ο \\(C\\)\xa0τον \\(D\\), και ο \\(D\\)\xa0τον \\(A\\).','ο \\(A\\)\xa0να έχει νικήσει τους \\(B\\), \\(C\\)\xa0και \\(D\\), ο \\(B\\)\xa0τους \\(C\\)\xa0και \\(D\\), και ο \\(C\\)\xa0τον \\(D\\).')])
# 188 dodecahedron edge (MathML)
ed('6900084640698378165',[('<mi>a</mi><mo>=</mo><mi>R</mi><mo>⋅</mo><msqrt><mfrac><mrow><mn>10</mn><mo>−</mo>','<mi>a</mi><mo>=</mo><mi>R</mi><mo>⋅</mo><msqrt><mfrac><mrow><mn>6</mn><mo>−</mo>')])
# 192
ed('1774549899268124181',[('<mi>C</mi><mi>B</mi><mi mathvariant="normal">.A</mi>','<mi>C</mi><mi>B</mi><mi mathvariant="normal">.</mi>')])
# 196 horizon formula
ed('2091242444696057181',[('<mo stretchy="false">)</mo><mi mathvariant="normal">/</mi><mn>1000</mn></mrow></msqrt>','<mo stretchy="false">)</mo></mrow></msqrt>')])
# 212 Stewart
ed('538940256580235801',[('<mo>+</mo><mi>a</mi><msup><mi>y</mi><mn>2</mn></msup><mo>+</mo><mi>a</mi><mi>m</mi><mi>n</mi><mo separator="true">,</mo>','<mo>+</mo><mi>a</mi><msup><mi>y</mi><mn>2</mn></msup><mo separator="true">,</mo>')])
# 222 Euclid quote
ed('253610128094327339',[('«Κύκλος ἐστὶν ἐπίπεδον σχήμα ὑπὸ μιᾶς γραμμῆς περιεχόμενον, \nτῇ αὐτῇ ἀπὸ σημείου ἔχουσα πάσας τὰς εὐθείας \nἐπὶ τὸ ἐκτὸς τεταμένας ἴσας.»','«Κύκλος ἐστὶ σχῆμα ἐπίπεδον ὑπὸ μιᾶς γραμμῆς περιεχόμενον, \nπρὸς ἣν ἀφ᾽ ἑνὸς σημείου τῶν ἐντὸς τοῦ σχήματος κειμένων \nπᾶσαι αἱ προσπίπτουσαι εὐθεῖαι ἴσαι ἀλλήλαις εἰσίν.»'),
 ('έτσι ώστε όλες οι ευθείες που φέρονται από ένα σημείο του \nπρος τη γραμμή να είναι ίσες.','έτσι ώστε όλα τα ευθύγραμμα τμήματα που φέρονται από ένα σημείο \nτου εσωτερικού του προς τη γραμμή να είναι ίσα μεταξύ τους.')])
# 239
ed('6664682151636389295',[('καθέτος','κάθετος')])
# Gauss 18
ed('6602555836580317437',[(re.compile(r'(σε ηλικία μόλις <strong[^>]*>)19 ετών'),r'\g<1>18 ετών'),('Στα 19 του χρόνια','Στα 18 του χρόνια'),('στα 19 του,','στα 18 του,')])
ed('7563590435664811502',[(re.compile(r'(σε ηλικία μόλις <strong[^>]*>)19 ετών'),r'\g<1>18 ετών'),('Το Θαύμα του Gauss στα 19 του Χρόνια','Το Θαύμα του Gauss στα 18 του Χρόνια'),('στα 19 του, ο Gauss','στα 18 του, ο Gauss')])
TITLES={'7563590435664811502':('Το κανονικό 17-γωνο: Η κατασκευή του Gauss στα 19 του χρόνια','Το κανονικό 17-γωνο: Η κατασκευή του Gauss στα 18 του χρόνια')}
rep={}
for pid,pairs in E_.items():
    j=bl.get(pid);c=j['content'];t=j['title']
    for a,b in pairs:
        if isinstance(a,str):
            n=c.count(a)
            if n==0: rep[(pid,a[:40])]='NOTFOUND';continue
            c=c.replace(a,b)
        else:
            c,n=a.subn(b,c)
            if n==0: rep[(pid,a.pattern[:40])]='NOTFOUND';continue
    body={'content':c}
    if pid in TITLES and t==TITLES[pid][0]: body['title']=TITLES[pid][1]
    if c!=j['content'] or 'title' in body:
        if mode=='go': print(bl.patch(pid,body)['url'])
        else: print('would patch',pid)
print(rep)
