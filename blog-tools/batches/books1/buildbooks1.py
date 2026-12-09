"""Επαναφορά αναρτήσεων βιβλίων από το πρόχειρο: SEO τίτλος, περιγραφή, alt, εισαγωγή, κουμπί PDF."""
import json,re,sys,html,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'../..')
import light
cur=json.load(open('/tmp/claude-0/s/774706723005/scratchpad/books/cur.json'))
W=light.WRAP
def btn(u,t='📥 Άνοιγμα του PDF'):
    return (f'<div style="text-align:center;margin:20px 0;"><a href="{u}" target="_blank" rel="nofollow noopener" '
            'style="display:inline-block;background:#1565c0;color:#ffffff;padding:12px 28px;border-radius:8px;font-weight:bold;text-decoration:none;font-size:17px;">'
            f'{t}</a></div>')
def imgs(c):
    out=[]
    for m in re.finditer(r'<img[^>]*>',c):
        i=m.group(0);s=re.search(r'src="([^"]+)"',i).group(1);st=re.search(r'style="([^"]*)"',i)
        out.append((s,st.group(1) if st else 'display:block;margin-left:auto;margin-right:auto;height:auto;width:360px;max-width:100%;'))
    return out
def img(s,st,alt,link):
    return f'<div style="text-align:center;margin:16px 0;"><a href="{link}" target="_blank" rel="nofollow noopener"><img alt="{html.escape(alt,quote=True)}" src="{s}" style="{st}" border="0"/></a></div>'
def src(name,u=None):
    return f'<p style="font-size:14px;color:#607d8b;">Πηγή: '+(f'<a href="{u}" target="_blank" rel="nofollow noopener">{name}</a>' if u else name)+'</p>'
P=lambda t:f'<p>{t}</p>'
S={}
def add(pid,title,desc,intro,pdfs,alts,source=None):
    c=cur[pid]['content'];im=imgs(c)
    body=''.join(P(x) for x in intro)
    for k,(s,st) in enumerate(im):
        body+=img(s,st,alts[k],pdfs[min(k,len(pdfs)-1)][1])
    body+=''.join(btn(u,t) for t,u in pdfs)
    if source: body+=src(*source)
    content=W+'\n'+body+'\n</article>'
    content=light.build(content,title,desc)
    S[pid]={'title':title,'content':content}

DRV='https://drive.google.com/file/d/'
add('8260448343163055042','📚 Γεωμετρία των Κωνικών: Βιβλίο για έλλειψη, υπερβολή και παραβολή (PDF)',
 'Βιβλίο για τη Γεωμετρία των Κωνικών τομών: έλλειψη, υπερβολή και παραβολή, με ορισμούς, ιδιότητες και ασκήσεις. Δωρεάν σε PDF.',
 ['Οι κωνικές τομές, δηλαδή η <b>έλλειψη</b>, η <b>υπερβολή</b> και η <b>παραβολή</b>, μελετώνται από την εποχή του Απολλώνιου του Περγαίου. Το βιβλίο αυτό τις παρουσιάζει με γεωμετρικό τρόπο, με ορισμούς, βασικές ιδιότητες και ασκήσεις.',
  'Είναι χρήσιμο για μαθητές Λυκείου, φοιτητές και όσους αγαπούν την κλασική Γεωμετρία.'],
 [('📥 Άνοιγμα του PDF',DRV+'1ei4n62z4H0YlBHQiRpQcpGRh0cL5-abR/view')],
 ['Εξώφυλλο του βιβλίου Γεωμετρία των Κωνικών σε μορφή PDF'],
 ('ομάδα «Για την αγάπη των μαθηματικών»',None))
add('9086821905281560640','📚 Ι. Πανάκης: 2500 Προβλήματα Γεωμετρικών Τόπων σε δύο τόμους (PDF)',
 'Το κλασικό βιβλίο του Ιωάννου Φ. Πανάκη με 2500 προβλήματα γεωμετρικών τόπων και τις λύσεις τους, σε δύο τόμους PDF.',
 ['Ένα υπέροχο κλασικό βιβλίο σε δύο τόμους, με <b>2500 προβλήματα γεωμετρικών τόπων</b>. Ξεκινά από τον ορισμό του γεωμετρικού τόπου και τα πιο απλά παραδείγματα και προχωρά σε βάθος, σε δυσκολότερες ασκήσεις με αναλυτικές απαντήσεις.',
  'Απευθυνόταν σε μαθητές Λυκείου και σε όσους προετοιμάζονταν για την εισαγωγή τους στις Ανώτατες Σχολές.'],
 [('📥 Τόμος Α΄ (PDF)',DRV+'0B9uh0VymSVrpRDc0WV9DNk9oRU0/view'),('📥 Τόμος Β΄ (PDF)',DRV+'0B9uh0VymSVrpUEFiOW1pU2FORXc/view')],
 ['Εξώφυλλο του πρώτου τόμου: Ι. Πανάκης, 2500 Προβλήματα Γεωμετρικών Τόπων','Εξώφυλλο του δεύτερου τόμου: Ι. Πανάκης, 2500 Προβλήματα Γεωμετρικών Τόπων'],
 ('για τους ρομαντικούς της γεωμετρίας','https://parmenides52.blogspot.com/'))
AW='https://www.awesomemath.org/wp-pdf-files/math-reflections/mr-2023-03/'
add('7498698987814296787','📐 Newton’s Quadrilateral Theorem: Το θεώρημα του Νεύτωνα για τετράπλευρα (PDF)',
 'Άρθρο από το περιοδικό Mathematical Reflections για το θεώρημα του Νεύτωνα στα περιγράψιμα τετράπλευρα και την ευθεία Newton. Σε PDF.',
 ['Σε κάθε <b>περιγράψιμο τετράπλευρο</b>, το κέντρο του εγγεγραμμένου κύκλου βρίσκεται πάνω στην ευθεία που ενώνει τα μέσα των διαγωνίων, την <b>ευθεία Newton</b>.',
  'Το άρθρο, από το περιοδικό <i>Mathematical Reflections</i> (τεύχος 3, 2023), παρουσιάζει το θεώρημα, αποδείξεις και εφαρμογές του σε προβλήματα ολυμπιάδων.'],
 [('📥 Άνοιγμα του PDF',AW+'mr_3_2023_newtons_quadrilateral_theorem.pdf')],
 ['Newton’s Quadrilateral Theorem: πρώτη σελίδα του άρθρου στο Mathematical Reflections'],
 ('Mathematical Reflections, AwesomeMath',None))
IS='https://www.isinj.com/mt-usamo/'
add('5099202285240621','📚 Challenging Problems in Geometry: Posamentier & Salkind (PDF)',
 'Το κλασικό βιβλίο των Alfred S. Posamentier και Charles T. Salkind με απαιτητικά προβλήματα Γεωμετρίας και πλήρεις λύσεις. Σε PDF.',
 ['Το <i>Challenging Problems in Geometry</i> των <b>Alfred S. Posamentier</b> και <b>Charles T. Salkind</b> (Dover) είναι μια κλασική συλλογή απαιτητικών προβλημάτων Ευκλείδειας Γεωμετρίας.',
  'Τα προβλήματα είναι οργανωμένα ανά θεματική ενότητα και συνοδεύονται από αναλυτικές λύσεις. Ιδανικό για προετοιμασία σε μαθηματικούς διαγωνισμούς.'],
 [('📥 Άνοιγμα του PDF',IS+'Challenging%20Problems%20In%20Geometry%20Alfred%20Posamentier.pdf')],
 ['Εξώφυλλο του βιβλίου Challenging Problems in Geometry των Posamentier και Salkind'])
add('7195266159371673536','📚 Problem-Solving and Selected Topics in Euclidean Geometry: Louridas & Rassias (PDF)',
 'Το βιβλίο των Σωτήρη Λουρίδα και Μιχαήλ Ρασσιά για την επίλυση προβλημάτων Ευκλείδειας Γεωμετρίας στο πνεύμα των Ολυμπιάδων. PDF.',
 ['Το βιβλίο <i>Problem-Solving and Selected Topics in Euclidean Geometry: In the Spirit of the Mathematical Olympiads</i> (Springer, 2013) γράφτηκε από τους Έλληνες μαθηματικούς <b>Σωτήρη Λουρίδα</b> και <b>Μιχαήλ Θ. Ρασσιά</b>.',
  'Παρουσιάζει βασικά θεωρήματα και μεθόδους επίλυσης γεωμετρικών προβλημάτων, με πολλά λυμένα προβλήματα από μαθηματικούς διαγωνισμούς.'],
 [('📥 Άνοιγμα του PDF',IS+'Problem-Solving%20and%20Selected%20Topics%20in%20Euclidean%20Geometry%20In%20the%20Spirit%20of%20the%20Mathematical%20Olympiads%20-%20Louridas,%20Rassias%20(2013).pdf')],
 ['Εξώφυλλο του βιβλίου Problem-Solving and Selected Topics in Euclidean Geometry των Louridas και Rassias'])
add('6632169132549036814','📚 College Geometry: Altshiller-Court, η σύγχρονη Γεωμετρία τριγώνου και κύκλου (PDF)',
 'Το κλασικό βιβλίο του Nathan Altshiller-Court για τη σύγχρονη Γεωμετρία του τριγώνου και του κύκλου (College Geometry). Σε PDF.',
 ['Το <i>College Geometry: An Introduction to the Modern Geometry of the Triangle and the Circle</i> του <b>Nathan Altshiller-Court</b> είναι από τα πιο γνωστά βιβλία για τη Γεωμετρία του τριγώνου.',
  'Καλύπτει αξιοσημείωτα σημεία και κύκλους του τριγώνου, τον κύκλο των εννέα σημείων, την αρμονική διαίρεση, την αντιστροφή και πολλά άλλα, με ασκήσεις σε κάθε κεφάλαιο.'],
 [('📥 Άνοιγμα του PDF',IS+'An%20Introduction%20to%20the%20Modern%20Geometry%20of%20the%20Triangle%20and%20the%20Circle%20-%20Altshiller-Court%20N.%20College%20Geometry%20(Dover%202007).pdf')],
 ['Εξώφυλλο του βιβλίου College Geometry του Nathan Altshiller-Court'])
add('4829595225668512862','📚 Geometric Inequalities: Το βιβλίο του N. Kazarinoff για γεωμετρικές ανισότητες (PDF)',
 'Το βιβλίο Geometric Inequalities του Nicholas Kazarinoff (New Mathematical Library) για ανισότητες και ακρότατα στη Γεωμετρία. PDF.',
 ['Το <i>Geometric Inequalities</i> του <b>Nicholas D. Kazarinoff</b> είναι ο 4ος τόμος της σειράς <i>New Mathematical Library</i>.',
  'Εξετάζει γεωμετρικές ανισότητες και προβλήματα μεγίστου και ελαχίστου: την ανισότητα αριθμητικού και γεωμετρικού μέσου, το ισοπεριμετρικό πρόβλημα, την αρχή της ανάκλασης και άλλα.'],
 [('📥 Άνοιγμα του PDF',IS+'Geometric%20Inequalities%20(NML%2004)%20-%20Kazarinoff.pdf')],
 ['Εξώφυλλο του βιβλίου Geometric Inequalities του Nicholas Kazarinoff'])
add('2168488201446232205','📐 A Triangle Ratio Theorem: Θεώρημα λόγων στο τρίγωνο και γενίκευση σε ανώτερες διαστάσεις (PDF)',
 'Άρθρο του Mathematical Reflections για ένα θεώρημα λόγων στο τρίγωνο και τη γενίκευσή του σε ανώτερες διαστάσεις. Σε PDF.',
 ['Ένα θεώρημα για <b>λόγους τμημάτων στο τρίγωνο</b> και η γενίκευσή του σε <b>ανώτερες διαστάσεις</b>.',
  'Το άρθρο δημοσιεύτηκε στο περιοδικό <i>Mathematical Reflections</i> (τεύχος 3, 2023).'],
 [('📥 Άνοιγμα του PDF',AW+'mr_3_2023_triangle_ratio_theorem.pdf')],
 ['A Triangle Ratio Theorem: πρώτη σελίδα του άρθρου στο Mathematical Reflections'],
 ('Mathematical Reflections, AwesomeMath',None))
add('6246757367533935754','📚 Problems and Solutions in Euclidean Geometry: Aref & Wernick (PDF)',
 'Το κλασικό βιβλίο των M. N. Aref και W. Wernick με προβλήματα Ευκλείδειας Γεωμετρίας και τις λύσεις τους (Dover). Σε PDF.',
 ['Το <i>Problems and Solutions in Euclidean Geometry</i> των <b>M. N. Aref</b> και <b>William Wernick</b> (Dover, 1968) είναι μια πλούσια συλλογή προβλημάτων επίπεδης και στερεομετρικής Γεωμετρίας.',
  'Κάθε κεφάλαιο ξεκινά με τα βασικά θεωρήματα και ακολουθούν λυμένα προβλήματα και ασκήσεις για εξάσκηση.'],
 [('📥 Άνοιγμα του PDF',IS+'Problems%20and%20Solutions%20in%20Euclidean%20Geometry%20-%20Aref,%20Wernick%20(Dover,%201968).pdf')],
 ['Εξώφυλλο του βιβλίου Problems and Solutions in Euclidean Geometry των Aref και Wernick'])
add('3719293250050295094','📚 Α. Κούρκουλος: Η Γεωμετρία του Υποψηφίου Ανωτάτων Σχολών (PDF)',
 'Το παλιό βιβλίο του Α. Κούρκουλου «Η Γεωμετρία του Υποψηφίου Ανωτάτων Σχολών», σκαναρισμένο σε PDF, με θεωρία και ασκήσεις.',
 ['Ένα παλιό ελληνικό βοήθημα Γεωμετρίας, γραμμένο από τον <b>Α. Κούρκουλο</b> για τους υποψηφίους των Ανωτάτων Σχολών.',
  'Περιέχει θεωρία και πολλές ασκήσεις επίπεδης Γεωμετρίας, στο ύφος των εισαγωγικών εξετάσεων της εποχής.'],
 [('📥 Άνοιγμα του PDF',DRV+'1SRjrHdeVMj126o4-XCY1UHpFjD3K3GgH/view')],
 ['Εξώφυλλο του βιβλίου του Α. Κούρκουλου, Η Γεωμετρία του Υποψηφίου Ανωτάτων Σχολών'],
 ('για τους ρομαντικούς της γεωμετρίας','https://parmenides52.blogspot.com/'))
add('6458010741090670087','📚 Ιωάννης Ιωαννίδης: Γεωμετρία Ι, Ευθύγραμμα Σχήματα (PDF)',
 'Το παλιό βιβλίο Γεωμετρίας του Ιωάννη Ιωαννίδη για τα ευθύγραμμα σχήματα, σκαναρισμένο σε PDF, με θεωρία και ασκήσεις.',
 ['Το πρώτο μέρος της Γεωμετρίας του <b>Ιωάννη Ιωαννίδη</b>, αφιερωμένο στα <b>ευθύγραμμα σχήματα</b>: τρίγωνα, παράλληλες, τετράπλευρα και πολύγωνα.',
  'Ένα κλασικό ελληνικό βιβλίο με αυστηρή θεωρία και πολλές ασκήσεις.'],
 [('📥 Άνοιγμα του PDF',DRV+'0B9uh0VymSVrpSUJLM1RoZ1psdGM/view')],
 ['Εξώφυλλο του βιβλίου του Ιωάννη Ιωαννίδη, Γεωμετρία Ι, Ευθύγραμμα Σχήματα'],
 ('για τους ρομαντικούς της γεωμετρίας','https://parmenides52.blogspot.com/'))
add('2845293391645933903','📚 Ιωάννης Ιωαννίδης: Επίπεδος Γεωμετρία Ι, έκδοση 1970 (PDF)',
 'Η «Επίπεδος Γεωμετρία Ι» του Ιωάννη Ιωαννίδη, έκδοση 1970, σκαναρισμένη σε PDF: κλασική θεωρία και ασκήσεις επίπεδης Γεωμετρίας.',
 ['Η <b>Επίπεδος Γεωμετρία Ι</b> του <b>Ιωάννη Ιωαννίδη</b>, στην έκδοση του 1970.',
  'Ένα κλασικό ελληνικό βιβλίο επίπεδης Γεωμετρίας, με αυστηρή θεωρία και πλήθος ασκήσεων, που διάβασαν γενιές μαθητών.'],
 [('📥 Άνοιγμα του PDF',DRV+'0B9uh0VymSVrpS2JEZmxwNnE5cGc/view')],
 ['Εξώφυλλο του βιβλίου του Ιωάννη Ιωαννίδη, Επίπεδος Γεωμετρία Ι (1970)'],
 ('για τους ρομαντικούς της γεωμετρίας','https://parmenides52.blogspot.com/'))
add('6930209487280774460','📚 Ιωάννης Ιωαννίδης: Γεωμετρικοί Τόποι και Κατασκευαί (PDF)',
 'Το βιβλίο του Ιωάννη Ιωαννίδη για γεωμετρικούς τόπους και γεωμετρικές κατασκευές, σκαναρισμένο σε PDF, με θεωρία και ασκήσεις.',
 ['Το βιβλίο του <b>Ιωάννη Ιωαννίδη</b> για τους <b>γεωμετρικούς τόπους</b> και τις <b>γεωμετρικές κατασκευές</b> με κανόνα και διαβήτη.',
  'Περιέχει τη μέθοδο ανάλυσης, κατασκευής, απόδειξης και διερεύνησης, με πολλά λυμένα παραδείγματα και ασκήσεις.'],
 [('📥 Άνοιγμα του PDF',DRV+'0B9uh0VymSVrpaDJvRmNyeFBFRGM/view')],
 ['Εξώφυλλο του βιβλίου του Ιωάννη Ιωαννίδη, Γεωμετρικοί Τόποι και Κατασκευαί'],
 ('για τους ρομαντικούς της γεωμετρίας','https://parmenides52.blogspot.com/'))
for p,v in S.items():
    a=light.audit(v['content']);assert not a['weakalt'] and not a['ext'] and not a['blog'],(p,a)
json.dump(S,open('new-content.json','w'),ensure_ascii=False,indent=1)
open('ids.txt','w').write('\n'.join(S)+'\n')
print(len(S))
