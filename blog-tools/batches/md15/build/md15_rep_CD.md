# md15 report, group CD (posts 25–49)

Computations: /tmp/claude-0/s/436192197584/scratchpad/md15CD_math.py, md15CD_m2.py, md15CD_chk.py (OLD uniqueness: all count==1).

## 45 — 2009 AMC: όνομα διαγωνισμού/αριθμός προβλήματος
OLD:
```
2009 AMC</span>
```
NEW:
```
2009 AMC 10A, Πρόβλημα 5</span>
```
Evidence: live.poshenloh.com/zh/past-contests/amc10/2009A/problem/5 (curl, JSON-LD): "name":"Problem 5","text":"111,111,111 的平方的各位数字之和是多少？" … "acceptedAnswer":{"text":"(E) 81"}. Python: 111111111**2 = 12345678987654321, digit sum 81 (md15CD_math.py). AoPS wiki returns 403 / error 1007 to curl.

## 47 — Λατινικό I και κολλημένη λέξη στην πηγή
OLD:
```
IΖ΄  Κυπριακή Μαθηματική Ολυμπιάδα2016
```
NEW:
```
ΙΖ΄ Κυπριακή Μαθηματική Ολυμπιάδα 2016
```
Evidence: the first char of «IΖ΄» is a Latin I (U+0049). In NEW it is Greek Ι (U+0399, checked with python). Math: the image shows 12 | 15 / 8 | shaded. Shaded = 15·8/12 = 10. With integer sides 4,5 × 3,2 we get 12, 15, 8, 10, so the data are consistent. Answer 10.

## 44 — μεταβλητή γραμμένη ως ελληνικό χ
OLD:
```
όπου χ πραγματικός αριθμός.
```
NEW:
```
όπου \(x\) πραγματικός αριθμός για τον οποίο ορίζονται όλες οι τριγωνομετρικές συναρτήσεις.
```
Evidence: the formula uses \(x\), but the text uses Greek «χ». The function is undefined at multiples of π/2. Numeric minimum (md15CD_math.py, 2·10⁶ points): 1.828427124747681, and \(2\sqrt2-1\) = 1.8284271247461903, so the answer is \(2\sqrt2-1\). The post gives no answer.

## 48 — λάθος όνομα διαγωνισμού (και στον τίτλο)
OLD:
```
θα καλέσει σε νέο διαγωνισμό (Β΄φάση), όσους μαθητές Ε και ΣΤ Δημοτικού έχουν διακριθεί στο διαγωνισμό «Μικρός Ευκλείδης» στις 4 Μαρτίου 2016.
```
NEW:
```
διοργανώνει τον διαγωνισμό «ο Μικρός Ευκλείδης 2016» (Β΄ φάση) για τους μαθητές της Ε΄ και ΣΤ΄ τάξης του Δημοτικού που συγκέντρωσαν την υψηλότερη βαθμολογία στον διαγωνισμό της 4ης Μαρτίου 2016.
```
Evidence: the post's own Box file (app.box.com/s/0x6hk3nvqils69jdogsxmdku23lxulcc, downloaded as a 200 application/pdf, pdftotext) says: "ΘΕΜΑ: «Διαγωνισμός στα Μαθηματικά «ο Μικρός Ευκλείδης 2016» για τους μαθητές Ε και ΣΤ τάξης των Δημοτικών Σχολείων» … διοργανώνει διαγωνισμό στα Μαθηματικά το Σάββατο 4 Ιουνίου 2016 … που συγκέντρωσαν την υψηλότερη βαθμολογία στον διαγωνισμό της 4ης Μαρτίου 2016" and "ΕΞΕΤΑΣΤΙΚΑ ΚΕΝΤΡΑ 4-6-2016". So «Μικρός Ευκλείδης» is the June contest, not the March one, and the title's «Παιχνίδι και Μαθηματικά» is wrong (see TITLE 48). The Box link works.

## DEAD 26
Kangaroo Past Papers 2008. 18/18 links (6 files × VIEW/DOWNLOAD/download.php) point to ikmc.kangaroo.org.pk. curl: http gives 301 to https, which gives 522. kangaroo.org.pk and www.kangaroo.org.pk also give 522. Per the owner's rule (2 or more dead links) I made no replacement search. Info only: before the rule arrived, the Wayback availability API showed snapshots for all 6 PDFs of 2008 (e.g. web.archive.org/web/20160222004957/http://ikmc.kangaroo.org.pk:80/images/downloads/1204_Ecolier2008_E.pdf).

## DEAD 27
Kangaroo Past Papers 2007. 18/18 links go to ikmc.kangaroo.org.pk (522, origin down). Rule: 2 or more dead links, so no search.

## DEAD 28
Kangaroo Past Papers 2006. 18/18 links go to ikmc.kangaroo.org.pk (522). No search.

## DEAD 29
Kangaroo Past Papers 2005. 18/18 links go to ikmc.kangaroo.org.pk (522). No search.

## DEAD 32
The 6 content links (pe03.gr/ab3/16-17/01/eme-thalis-…-2006-2015.htm) all return 404, so 6/6 are dead. The home page www.pe03.gr returns 200, so this is not a bot block. Without the links, what remains is one sentence announcing the 77th «Θαλής» on 12-11-2016 (a past date) and a decorative image of Thales. Same-type Thales archives exist in md8 (1581709802863900542) and md13 (8054841585402124075).

## DEAD 49
Colorado APPM 1350 archive: 104 links to colorado.edu/amath/sites/default/files/attached-files/…, about 102 of them 404 (per the brief). Under the rule this is DEAD and I made no search. Side note: the "Summer 2014" row links its Exam 1/Sol to the summer2015 files (a copy-paste error).

## DRAFT 35
This is a list of about 150 student names (Ν. Πέλλας, «Παιχνίδι και Μαθηματικά» 4-3-2016). It has no source and no heading saying what the list is (winners? participants?). The last table row is truncated ("ΨΑΡΙΚΟΓΛΟΥ ΜΑΡΙΑ" with no class/school/county cells). There is an obvious typo, «ΤΟΥΒΛΑΤΖΗΣ ΕΛΕΥΕΘΕΡΙΟΣ», which I did not fix because I had no source. Search: WebSearch «"Παιχνίδι και Μαθηματικά" 2016 Πέλλας αποτελέσματα "ΑΒΡΑΜΙΔΟΥ ΜΑΡΙΑ"» found only the 2016 papers and solutions (hms.gr, patakis.gr), no list of names. The main content cannot be verified, and it holds names of minors.

## DUP 45 ta11/2328409692264866481
Both posts are 2009 AMC 10A Problem 5 (digit sum of 111111111²). ta11 is «🔢 Problem of the Week: 2009 AMC 10A, Problem 5» and gives the statement in English only, plus an image. #45 gives the statement in Greek. KEEP 45 (after the source fix above), DELETE ta11/2328409692264866481. The owner may prefer the reverse, since ta11 already has the official title.

## UNVERIFIED
- #30: «μέχρι την Πέμπτη 8 Νοεμβρίου 2016». Python gives 8-11-2016 = Tuesday, so either the weekday or the date is wrong. The source emeimathias.gr returns an anti-bot page («One moment, please...», even with cookies), and the Wayback API returned 429, so I could not check it. The other dates are consistent: Σάβ. 12/11, Σάβ. 15/10 & 5/11, Κυρ. 23/10 & 6/11. The plain-text URL hms.gr/competitions/home?q=node/614 now redirects to hms.gr/?q=node%2F614 (generic). This is an old announcement either way.
- #34: the source «Contest of KöMaL 2015» is not checked. Brute force (md15CD_m2.py) gives a unique solution: A=2, B=3, C=4, D=5, E=6, F=7, G=8, H=9 (1·8+1=9, 12·8+2=98, …, 12345·8+5=98765).
- #47: the numbering «ΙΖ΄ (17η) Κυπριακή Μαθηματική Ολυμπιάδα 2016» is not checked against cms.org.cy (the brief notes cms.org.cy gives 403).

## NOTES (no change needed, math verified)
- #25: the statement is consistent. The smallest integer is 1944229177 (√ = 44093.414213462762…), from md15CD_m2.py. The digits 414213462 differ from √2 = 1.414213**5**62…, but the problem as stated is valid and has a solution.
- #39: A = 2501/113, so 113A/61 = 41 (md15CD_math.py, Fraction).
- #40: 26 sign choices give sum 1 (sympy, all 2¹³ choices).
- #41: 999999·222222 + 33333·333334 = 233332800000.
- #42: f(0)+f(8) = 66 for every 7th-degree f with these values. Checked as f = x²+1+c∏(x−i) for c = 1, 2, 5, giving 66 each time.
- #43: sympy factor gives 7xy(x+y)(x²+xy+y²)².
- #46: true statement. Primorial(d) has more than d digits for d ≥ 11 (primorial(11) = 200560490130, 12 digits, and each further step multiplies by a prime above 10), so there are only finitely many balanced numbers.
- #31, #33, #36, #37: Drive /view returns 200 for all four: «0000-Στεργίου-ΘΑΛΗΣ Β%27 ΓΥΜΝΑΣΙΟΥ.pdf», «merged_document.pdf», «dim_e_them_diagwn_Papagrigorakis_2016.pdf», «dim_st_them_exet_Papagrigorakis_2016.pdf». Source links mathematica.gr and users.sch.gr/mipapagr return 200. No DUP found: the Drive ids appear in no other batch.
- #38: the PDF (mathtrielhighschool.files.wordpress.com → 200 application/pdf, 16.9 MB) is the Mandelbrot book on a third-party blog. Copyright is a question for the owner. No duplicate post of the book (md13/g17/g79/gx1 only mention Mandelbrot).
- Images: 25_00 (√x icon), 26–29 (kangaroo logo ×16), 30_00 (ΕΜΕ Ημαθίας banner), 32_00 (Thales slide), 34_00 / 46_00 (emoji), 38_00 (fractal cover), 48_00 (artwork), 49_00 (CU logo) are all decorative. 47_00 is the problem figure (12, 15, 8, shaded), so no IMG section was needed. No AI artifacts or raw LaTeX found.
- #39–#45: the old «Διασκεδαστικά Μαθηματικά www.eisatopon.blogspot.com» banner is boilerplate. Removal is optional.

## TITLE 25: Ακέραιος του οποίου η τετραγωνική ρίζα έχει δεκαδικά ψηφία 414213462
## TITLE 38: 📚 The First Five Years: προβλήματα του διαγωνισμού Mandelbrot 1990-1995
## TITLE 39: 🏅 Διαγωνισμοί: γινόμενα της μορφής 4n⁴+1 – να βρεθεί το 113A/61
## TITLE 40: 🏅 Διαγωνισμοί: πρόσημα + και − ώστε το άθροισμα 13 αριθμών να είναι 1
## TITLE 41: 🏅 Διαγωνισμοί: υπολογισμός του 999999·222222 + 33333·333334
## TITLE 43: 🏅 Διαγωνισμοί: παραγοντοποίηση του (x+y)⁷ − (x⁷+y⁷)
## TITLE 44: 🏅 Διαγωνισμοί: ελάχιστη τιμή του |sin x + cos x + tan x + cot x + sec x + csc x|
## TITLE 45: 🏅 Διαγωνισμοί: άθροισμα ψηφίων του 111111111² (AMC 10A 2009)
## TITLE 48: Εξεταστικά κέντρα του διαγωνισμού «ο Μικρός Ευκλείδης 2016» (Β΄ φάση, 4-6-2016)

## DESC
- 25: Άσκηση της ημέρας: να βρεθεί ακέραιος του οποίου η τετραγωνική ρίζα έχει αμέσως μετά την υποδιαστολή τα ψηφία 414213462.
- 26: Θέματα και απαντήσεις του διαγωνισμού Kangaroo (IKMC) 2008 για όλες τις τάξεις, από την 3η έως την 12η.
- 27: Θέματα και απαντήσεις του διαγωνισμού Kangaroo (IKMC) 2007 για όλες τις τάξεις, από την 3η έως την 12η.
- 28: Θέματα και απαντήσεις του διαγωνισμού Kangaroo (IKMC) 2006 για όλες τις τάξεις, από την 3η έως την 12η.
- 29: Θέματα και απαντήσεις του διαγωνισμού Kangaroo (IKMC) 2005 για όλες τις τάξεις, από την 3η έως την 12η.
- 30: Η ΕΜΕ Ημαθίας οργανώνει δωρεάν μαθήματα προετοιμασίας για τους διαγωνισμούς «Υπατία» και «Θαλής» της 12ης Νοεμβρίου 2016.
- 31: Συλλογή θεμάτων των διαγωνισμών «Θαλής» και «Ευκλείδης» για τη Β΄ Γυμνασίου, σε επιμέλεια Μπάμπη Στεργίου.
- 32: Ανακοίνωση του 77ου διαγωνισμού «Θαλής» (12-11-2016) με συνδέσμους σε θέματα και λύσεις των ετών 2006-2015.
- 33: Υλικό προετοιμασίας για τον διαγωνισμό «Θαλής» της Α΄ Λυκείου, σε επιμέλεια Μπάμπη Στεργίου.
- 34: Κρυπτάριθμος: σε πέντε ισότητες τα ψηφία έχουν αντικατασταθεί με γράμματα· να βρεθεί το ψηφίο κάθε γράμματος.
- 35: Κατάλογος μαθητών του Ν. Πέλλας στον 10ο διαγωνισμό «Παιχνίδι και Μαθηματικά» (4-3-2016), με τμήμα και σχολείο.
- 36: Θέματα μαθηματικών διαγωνισμών για μαθητές της Ε΄ Δημοτικού, σε αρχείο PDF.
- 37: Θέματα μαθηματικών διαγωνισμών για μαθητές της ΣΤ΄ Δημοτικού, σε αρχείο PDF.
- 38: Το βιβλίο του S. Vandervelde με τα προβλήματα των πέντε πρώτων ετών του διαγωνισμού Mandelbrot (1990-1995).
- 39: Να υπολογιστεί το 113A/61, όπου A είναι πηλίκο γινομένων της μορφής 4n⁴+1 για n = 1 έως 7.
- 40: Με πόσους τρόπους μπαίνουν πρόσημα + και − μπροστά σε 13 δοσμένους αριθμούς ώστε το άθροισμά τους να είναι 1;
- 41: Να υπολογιστεί γρήγορα η παράσταση 999999·222222 + 33333·333334.
- 42: Πολυώνυμο 7ου βαθμού παίρνει τις τιμές 2, 5, 10, …, 50 για x = 1 έως 7· να βρεθεί το f(0)+f(8).
- 43: Να παραγοντοποιηθεί η παράσταση (x+y)⁷ − (x⁷+y⁷).
- 44: Να βρεθεί η ελάχιστη τιμή της απόλυτης τιμής του αθροίσματος των έξι τριγωνομετρικών συναρτήσεων του x.
- 45: Πρόβλημα από το AMC 2009: ποιο είναι το άθροισμα των ψηφίων του αριθμού 111111111²;
- 46: Ισορροπημένος λέγεται ακέραιος με τόσα ψηφία όσοι οι διαφορετικοί πρώτοι παράγοντές του· να δειχθεί ότι είναι πεπερασμένοι.
- 47: Ορθογώνιο χωρίζεται σε τέσσερα ορθογώνια με εμβαδά 12, 15 και 8· να βρεθεί το εμβαδόν του σκιασμένου (Κύπρος 2016).
- 48: Εξεταστικά κέντρα της Β΄ φάσης του διαγωνισμού της ΕΜΕ Κεντρικής Μακεδονίας για την Ε΄ και ΣΤ΄ Δημοτικού, 4 Ιουνίου 2016.
- 49: Αρχείο διαγωνισμάτων και λύσεων του μαθήματος APPM 1350 του University of Colorado Boulder, 2010-2016.
