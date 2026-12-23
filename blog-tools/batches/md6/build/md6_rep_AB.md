# md6 report — group AB (posts 0–24)

Scripts and outputs: /tmp/claude-0/s/436192197584/scratchpad/md6AB_solve.py (all problems), md6AB_p15.py, md6AB_sq.py / md6AB_sq2.py (post 23 figure), md6AB_status.txt (link check), md6AB_smtpdf/, md6AB_hmmt/, md6AB_tot/ (downloaded official PDFs).

## 0 — Γλυκιές καραμέλες: typo in a name
OLD:
```
ο Αλέξανδρος και ο Εμμανούλ
```
NEW:
```
ο Αλέξανδρος και ο Εμμανουήλ
```
Evidence: the same name is written «Εμμανουήλ» everywhere else in the post. Problem re-solved (md6AB_solve.py): `P0 12 5 10 20`, so Αλέξανδρος 12, Εμμανουήλ 5, Κάρολος 10, Νικόδημος 20 (sum 47). The solution is unique and the statement is consistent.

## 0 — typo «Νικόδημοςς»
OLD:
```
Ο Νικόδημοςς έλαβε
```
NEW:
```
Ο Νικόδημος έλαβε
```
Evidence: a doubled final «ς» (typo).

## 12 — Putnam archive: the footnote the table points to is missing
OLD:
```
<td colspan="3">unofficial (see footnote)</td>
```
NEW:
```
<td colspan="3">unofficial: ο διαγωνισμός του «2020» αναβλήθηκε λόγω COVID-19 για τις 20 Φεβρουαρίου 2021 και έγινε ανεπίσημα, χωρίς βραβεία και επίσημα αποτελέσματα</td>
```
Evidence: the source page https://kskedlaya.org/putnam-archive/ says: "Footnote: the "2020" competition was postponed to February 20, 2021 due to the COVID-19 pandemic, then held in an unofficial mode with no prizes or official results." The post copies the table but not the footnote. All 225 kskedlaya links return 200 (pdf/tex/html). The source now also has 2024 and 2025, which are missing from the post (optional to add).

## 15 — Latin «T» in «Tο»
OLD:
```
Tο σύνολο $ G$
```
NEW:
```
Το σύνολο $ G$
```
Evidence: the automated Latin-in-Greek scan flagged «Tο» (Latin T + Greek ο).

## 15 — wrong statement: the problem asks for squares of side AT LEAST 6
OLD:
```
Πόσα τετράγωνα πλευράς $ 6$ έχουν τις κορυφές τους στο σύνολο $ G$?
```
NEW:
```
Πόσα τετράγωνα με πλευρά τουλάχιστον $ 6$ έχουν τις κορυφές τους στο σύνολο $ G$;
```
Evidence: official statement (2009 AMC 12B Problem 25, via live.poshenloh.com/past-contests/amc12/2009B/problem/25): "How many squares of side at least 6 have their four vertices in G?" with choices 125, 150, 175, 200, 225. Computation md6AB_p15.py: side ≥ 6 → `225` (the official answer, E). Side exactly 6 → only 1 square (md6AB_solve.py `P15 1`), so the post's version is a different, trivial problem. The Greek question mark «;» also replaces the Latin «?».

## 15 — source line
OLD:
```
AMC 12/AHSME 2009 </b>
```
NEW:
```
AMC 12B 2009, Πρόβλημα 25 </b>
```
Evidence: same source as above (2009 AMC 12B, Problem 25).

## 18 — typo «του αριθμούς»
OLD:
```
Να βρεθεί το υπόλοιπο της διαίρεσης του αριθμούς</div>
```
NEW:
```
Να βρεθεί το υπόλοιπο της διαίρεσης του αριθμού</div>
```
Evidence: grammar (genitive singular). Statement checked against the official HMMT February 2024 Guts solutions (hmmt-archive.s3.amazonaws.com/tournaments/2024/feb/guts/solutions.pdf): "15. [9] Let a ⋆ b = ab − 2. Compute the remainder when (((579 ⋆ 569) ⋆ 559) ⋆ · · · ⋆ 19) ⋆ 9 is divided by 100. … Answer: 29". Computation: `P18 29`.

## 18 — the expression is plain text, outside math
OLD:
```
<div style="text-align: center;">(((579 ⋆ 569) ⋆ 559) ⋆ · · · ⋆ 19) ⋆ 9</div>
```
NEW:
```
<div style="text-align: center;">$(((579 \star 569) \star 559) \star \cdots \star 19) \star 9$</div>
```
Evidence: formatting only. The post uses $…$ for its other math (`$a ⋆ b = ab − 2$`).

## 18 — alt text contains a $ delimiter
OLD:
```
alt="Πράξη $a ⋆ b = ab − 2$"
```
NEW:
```
alt="Πράξη a ⋆ b = ab − 2"
```
Evidence: a $ inside an HTML attribute is shown literally.

## 20 — Greek phrasing and missing source
OLD:
```
είτε κόκκινοι, πράσινοι ή μπλε
```
NEW:
```
είτε κόκκινοι είτε πράσινοι είτε μπλε
```
Evidence: style only (correct «είτε … είτε … είτε»). The statement matches the official SMT 2023 Team round (stanfordmathtournament.org/pdfs/smt2023/team-solutions.pdf): "2. Along Stanford's University Avenue are 2023 palm trees which are either red, green, or blue. … R3 + 2B + G = 12345, compute R. Answer: 21". Computation: `P20 21 1082 920` (R=21, B=1082, G=920).

## 20 — add the source
OLD:
```
<div style="text-align: justify;">υπολογίστε το $R$.</div>
```
NEW:
```
<div style="text-align: justify;">υπολογίστε το $R$.</div><div style="text-align: right;"><b>Stanford Math Tournament 2023 (Team, Πρόβλημα 2)</b></div>
```
Evidence: the team-solutions.pdf quoted above.

## 21 — Latin «N» in «Nα»
OLD:
```
Nα τοποθετηθούν
```
NEW:
```
Να τοποθετηθούν
```
Evidence: the Latin-in-Greek scan flagged «Nα». Problem checked: `P21 ['4^900', '17^450', '13^500', '9^600']`, i.e. \(4^{900}<17^{450}<13^{500}<9^{600}\). No answer is given in the post.

## 23 — the question does not say which colour
OLD:
```
Τι ποσοστό του τετραγώνου είναι χρωματισμένο;<div
```
NEW:
```
Τι ποσοστό του τετραγώνου είναι χρωματισμένο με κόκκινο;<div
```
Evidence: clarity only. Solved from the figure (md6AB_sq2.py): 5×5 grid; outer ring 8 red unit cells; inner 3×3 split into four 1.5×1.5 blocks, two fully red and two checkered with two red 0.75×0.75 squares each. Red area = 59/4 of 25 → `59 %`. The exact model agrees with the image pixels 98.4%, and the raw red pixel share is 60.0% (grid lines excluded). Answer: 59%.

## UNVERIFIED
- 10 (weights 1–12 kg, groups of 41 and 26): no source found (web search on the wording failed). Computation gives a unique group with 9: {4, 6, 7, 9} → answer (Γ) 7 κιλά. The statement is self-consistent; no change.
- 2, 4, 7, 14, 16 (UKMT "Problem of the week" images): official UKMT papers not fetched. Answers computed only: 2 → 360 sides (all exterior angles 1°); 4 → 1 triffid (9 ivy, 10 nightshade, 1 triffid); 7 → n = 8 (unique magic square); 14 → 240/7 = 34 2/7 mph; 16 → 360 times.
- 5 VJIMC: https://vjimc.osu.cz/ fails TLS verification ("SSL certificate problem: unable to get local issuer certificate"). openssl shows the server sends the wrong intermediate: the leaf is issued by "GEANT TLS RSA 1", but the chain sent is "GEANT OV RSA CA 4 → USERTrust" (Verify return code 21). This is a server-side misconfiguration; the host is up (http:// answers 301 → https). I did not disable TLS, so the page content is not verified. Keep the link.

## DEAD 22
Kangaroo 2021: the post's only content is the Drive file https://drive.google.com/file/d/15afndERNsFs2eEn1q4_NsW_exyvO3WD_/view. It returns 401 and the /view HTML is the "Sign in to your Google Account … sign in to access this content" page, so the file is restricted and the main content is gone. If the owner can make the file public again, the post can stay. Compare 24 (2022): that file is public ("int_kang_2022.pdf - Google Drive", 200).

## DUP 1 13
Both are the same single image (CMtT7BGUAAA2sC5.jpeg: ToT 2005 Spring Junior A-level Problem 5 on an "IMO Places #3 – Denmark" graphic) with no other text. 13 has no alt and an extra nested wrapper div. KEEP 1, DELETE 13.

## DUP 11 md5#38
11 is only a banner "REGISTER NOW … 31st IMC 2024" linking to the imc-math.org.uk home page, which now shows IMC 2027. md5#38 (2613422320737876665, "International Mathematics Competition for University Students 2024 - Problems and Solutions") has the actual 2024 problems and solutions. KEEP md5#38, DELETE 11.

Checked and NOT duplicates: 23 vs g40#47 ("Yellow : (CDEF)", a different figure and a yellow-region question; only the question wording is similar); 23 vs g5/g48 (different figures); 6 (Peru) vs md5 Canguro (Argentina, oma.org.ar); 22/24 vs md4 "COMPENDIUM KANGAROO 2003–2023" (a different Drive file); 12 vs other Putnam posts (no other post links the kskedlaya archive table).

## RELINK 6
https://ebinaria.com/competencias/canguro-matematico/ -> https://canmatperu.com/pruebas-anteriores
(The old ebinaria URL is 404; ebinaria.com/olimpiadas now only has a calendar. canmatperu.com is «Canguro Matemático Perú». /pruebas-anteriores is a route in its app bundle labelled "Pruebas anteriores", and the page returns 200 text/html. The site's exam list is 2013–2026. Sample file https://canmatperu.com/examenes/2023/nivel3.pdf → 200 application/pdf.) The post title says 2011–2023, which no longer matches (see TITLE 6).

## RELINK 8
https://concurso.cangurudematematicabrasil.com.br/provas-anteriores -> https://www.cangurudematematicabrasil.com.br/pt-br/o-concurso/provas-anteriores
(Old host: 502 on retry. New page: 200 text/html, «Provas anteriores … Consulte as provas e gabaritos das edições anteriores», years 2021–2026. Downloads require filling a form.)

## RELINK 19
https://www.stanfordmathtournament.com/past-tests/2023 -> https://www.stanfordmathtournament.org/past-tests/SMT/2023
(The site moved to .org. The new page returns 200 and lists "SMT 2023 Tests Team / Algebra / Calculus / Discrete / Geometry / General / Guts / Power Problems Solutions". Sample PDF /pdfs/smt2023/team-problems.pdf → 200 application/pdf.)

## TITLE 0: 🏅 Διαγωνισμοί: Τέσσερα παιδιά μοιράζονται 47 καραμέλες
## TITLE 2: Πρόβλημα της εβδομάδας: Πολύγωνο με αμβλείες ακέραιες γωνίες – πόσες πλευρές το πολύ;
## TITLE 4: Πρόβλημα της εβδομάδας: Φυτά αξίας 120 λιρών – πόσα τριφίδια αγοράστηκαν;
## TITLE 6: Concurso Canguro Matemático (Perú) | Exámenes anteriores
## TITLE 7: Πρόβλημα της εβδομάδας: Μαγικό τετράγωνο με τους αριθμούς 7 έως 15
## TITLE 14: Πρόβλημα της εβδομάδας: Μέση ταχύτητα σε διαδρομή μετ’ επιστροφής
## TITLE 15: AMC 12B 2009: Τετράγωνα πλευράς τουλάχιστον 6 με κορυφές στο σύνολο G
## TITLE 16: Πρόβλημα της εβδομάδας: Ψηφιακό ρολόι με έξι διαφορετικά ψηφία
## TITLE 18: Πράξη a ⋆ b = ab − 2: υπόλοιπο διαίρεσης με το 100 (HMMT 2024)
## TITLE 20: 🏅 Διαγωνισμοί: 2023 φοίνικες σε τρία χρώματα (SMT 2023)
## TITLE 21: 🏅 Διαγωνισμοί: Διάταξη των 4^900, 9^600, 13^500, 17^450
## TITLE 23: Τι ποσοστό του τετραγώνου είναι κόκκινο;

## IMG 1
```
Μέσα σε ένα ορθογώνιο κουτί τριών διαστάσεων υπάρχουν μερικά ορθογώνια παραλληλεπίπεδα τουβλάκια, όχι απαραίτητα ίδια μεταξύ τους. Σε κάθε τουβλάκι μειώνεται μία από τις διαστάσεις του. Είναι πάντα δυνατόν να τοποθετηθούν αυτά τα τουβλάκια σε ένα ορθογώνιο κουτί μικρότερου όγκου, με τις έδρες των τουβλάκιων παράλληλες προς τις έδρες του κουτιού;
(Tournament of the Towns, Junior A-Level, Spring 2005, Πρόβλημα 5)
```
Answer: Όχι. Αντιπαράδειγμα στο κουτί \(10000\times1000\times100\) με τουβλάκια \(10000\times1000\times20\), \(10000\times800\times80\), \(10000\times200\times80\), τα οποία μειώνονται σε \(10000\times999\times20\), \(10000\times800\times79\), \(9999\times200\times80\).
(Statement and counterexample checked against the official math.toronto.edu/oz/turgor/archives/TT2005S_JAproblems.pdf and TT2005S_JAsolutions.pdf: "5. In a rectangular box are a number of rectangular blocks, not necessarily identical to one another. Each block has one of its dimensions reduced. Is it always possible to pack these blocks in a smaller rectangular box…" / "Let the box be 10000×1000×100, the first block 10000×1000 … Hence no smaller box can hold the three reduced blocks." The first block's third dimension, 20, follows from 100 = 80 + 20 in the solution text. The image matches, except that it adds "of a smaller volume".)

## IMG 2
```
Κάθε εσωτερική γωνία ενός πολυγώνου είναι αμβλεία και ισούται με ακέραιο αριθμό μοιρών. Ποιος είναι ο μεγαλύτερος δυνατός αριθμός πλευρών του πολυγώνου;
(Intermediate Mathematical Challenge, 2003)
```
Answer: \(360\) (κάθε εξωτερική γωνία είναι ακέραια και \(\ge 1^\circ\), με άθροισμα \(360^\circ\). Άρα \(n\le 360\), με ισότητα όταν όλες οι εσωτερικές γωνίες είναι \(179^\circ\))

## IMG 4
```
Η Τζάσμιν ξόδεψε ακριβώς £120 σε φυτά: θανατηφόρο στρύχνο (deadly nightshade), δηλητηριώδη κισσό (poisoned ivy) και τριφίδια (triffids). Κάθε φυτό κισσού κοστίζει £2, κάθε στρύχνο £9 και κάθε τριφίδιο £12. Η Τζάσμιν αγόρασε είκοσι φυτά, τουλάχιστον ένα από κάθε είδος. Πόσα τριφίδια αγόρασε;
(Intermediate Mathematical Challenge, 2000)
```
Answer: \(1\) (\(9\) κισσοί, \(10\) στρύχνα, \(1\) τριφίδιο: \(9\cdot2+10\cdot9+12=120\))

## IMG 7
```
Στο μαγικό τετράγωνο \(3\times3\) του σχήματος χρησιμοποιούνται όλοι οι ακέραιοι από το \(7\) έως το \(15\). Κάθε γραμμή, κάθε στήλη και οι δύο κύριες διαγώνιοι έχουν το ίδιο άθροισμα. Στη μεσαία γραμμή, δεξιά, βρίσκεται το \(7\) και στην κάτω δεξιά γωνία το \(14\). Ποιος αριθμός αντικαθιστά το \(n\) (πάνω αριστερή γωνία);
(Junior Mathematical Challenge, 2006)
```
Answer: \(n=8\)

## IMG 13
```
Μέσα σε ένα ορθογώνιο κουτί τριών διαστάσεων υπάρχουν μερικά ορθογώνια παραλληλεπίπεδα τουβλάκια, όχι απαραίτητα ίδια μεταξύ τους. Σε κάθε τουβλάκι μειώνεται μία από τις διαστάσεις του. Είναι πάντα δυνατόν να τοποθετηθούν αυτά τα τουβλάκια σε ένα ορθογώνιο κουτί μικρότερου όγκου, με τις έδρες των τουβλάκιων παράλληλες προς τις έδρες του κουτιού;
(Tournament of the Towns, Junior A-Level, Spring 2005, Πρόβλημα 5)
```
Answer: Όχι (only needed if 13 is kept instead of being deleted as a duplicate of 1).

## IMG 14
```
Ένα φορτηγάκι ταξιδεύει από το Newcastle στο South Shields με μέση ταχύτητα \(30\) μίλια την ώρα και επιστρέφει από την ίδια διαδρομή με μέση ταχύτητα \(40\) μίλια την ώρα. Ποια ήταν η μέση ταχύτητα για ολόκληρη τη διαδρομή;
(Senior Mathematical Challenge, 2000)
```
Answer: \(\frac{2\cdot30\cdot40}{30+40}=\frac{240}{7}=34\frac{2}{7}\) μίλια την ώρα

## IMG 16
```
Ένα ψηφιακό ρολόι δείχνει τις ώρες με δύο ψηφία, τα λεπτά με δύο ψηφία και τα δευτερόλεπτα με δύο ψηφία, π.χ. \(10:23:42\). Πόσες φορές μεταξύ \(10:00:00\) και \(11:00:00\) του ίδιου πρωινού είναι και τα έξι ψηφία διαφορετικά μεταξύ τους;
(Intermediate Mathematical Challenge, 2002)
```
Answer: \(360\)

## DESC
- 0: Τέσσερα παιδιά μοιράζονται 47 καραμέλες με τρεις σχέσεις «7 λιγότερες». Πόσες καραμέλες πήρε το καθένα;
- 1: Πρόβλημα 5 του Tournament of the Towns 2005 (Junior A): συσκευάζονται πάντα τουβλάκια με μειωμένη διάσταση σε μικρότερο κουτί;
- 2: Πρόβλημα της εβδομάδας από το Intermediate Mathematical Challenge 2003: μέγιστος αριθμός πλευρών πολυγώνου με αμβλείες ακέραιες γωνίες.
- 3: Θέματα και λύσεις του φοιτητικού διαγωνισμού Simon Marais από το 2017 έως το 2023, σε αρχεία PDF από τον επίσημο ιστότοπο.
- 4: Πρόβλημα της εβδομάδας από το IMC 2000: 20 φυτά τριών ειδών κοστίζουν συνολικά £120. Πόσα τριφίδια αγοράστηκαν;
- 5: Σύνδεσμος προς τα θέματα προηγούμενων ετών του Διεθνούς Μαθηματικού Διαγωνισμού Vojtěch Jarník (1991–2022) για φοιτητές.
- 6: Σύνδεσμος για λήψη των θεμάτων προηγούμενων διοργανώσεων του διαγωνισμού Canguro Matemático (κείμενο στα ισπανικά).
- 7: Πρόβλημα της εβδομάδας από το Junior Mathematical Challenge 2006: μαγικό τετράγωνο με τους αριθμούς 7 έως 15 και άγνωστο n.
- 8: Σύνδεσμος προς τα θέματα προηγούμενων ετών του βραζιλιάνικου διαγωνισμού Canguru de Matemática (Provas Anteriores).
- 9: Σύνδεσμος προς τα παλιά θέματα και τις λύσεις του Virginia Tech Regional Mathematics Contest, που έγινε από το 1979 έως το 2022.
- 10: Δώδεκα βάρη από 1 έως 12 κιλά χωρίζονται σε τρεις τετράδες με αθροίσματα 41 και 26. Ποιο βάρος είναι μαζί με τα 9 κιλά;
- 11: Ανακοίνωση με σύνδεσμο για τον 31ο Διεθνή Μαθηματικό Διαγωνισμό Φοιτητών IMC 2024 στο Μπλαγκόεβγκραντ της Βουλγαρίας.
- 12: Πίνακας με θέματα, λύσεις, νικητές και βαθμολογίες του διαγωνισμού Putnam από το 1985 έως το 2023 σε TeX, PDF και HTML.
- 13: Πρόβλημα 5 του Tournament of the Towns 2005 (Junior A-Level) για τη συσκευασία τουβλάκιων σε κουτί μικρότερου όγκου.
- 14: Πρόβλημα της εβδομάδας από το Senior Mathematical Challenge 2000: μέση ταχύτητα για διαδρομή με 30 και επιστροφή με 40 mph.
- 15: Πρόβλημα από το AMC 12 του 2009: πόσα τετράγωνα έχουν και τις τέσσερις κορυφές τους σε ένα σύνολο ακέραιων σημείων G;
- 16: Πρόβλημα της εβδομάδας από το IMC 2002: πόσες φορές από τις 10:00:00 ως τις 11:00:00 δείχνει το ρολόι έξι διαφορετικά ψηφία;
- 17: Σύνδεσμος προς την ιστοσελίδα του Canadian Open Mathematics Challenge (COMC) της Καναδικής Μαθηματικής Εταιρείας.
- 18: Πρόβλημα από το HMMT 2024: με την πράξη a ⋆ b = ab − 2 ζητείται το υπόλοιπο ενός μεγάλου επαναλαμβανόμενου γινομένου με το 100.
- 19: Σύνδεσμος προς τα θέματα και τις λύσεις προηγούμενων ετών του Stanford Math Tournament, με τα τεστ του 2023 ως παράδειγμα.
- 20: Κατά μήκος μιας λεωφόρου υπάρχουν 2023 φοίνικες σε τρία χρώματα με R³ + 2B + G = 12345. Ζητείται ο αριθμός R των κόκκινων.
- 21: Να διαταχθούν από τον μικρότερο στον μεγαλύτερο οι αριθμοί 4^900, 9^600, 13^500 και 17^450.
- 22: Αρχείο με τα θέματα όλων των τάξεων και τις απαντήσεις του 31ου Διεθνούς Μαθηματικού Διαγωνισμού Καγκουρό 2021.
- 23: Ένα τετράγωνο χωρίζεται σε μικρότερα τετράγωνα, κόκκινα και λευκά. Τι ποσοστό της επιφάνειάς του είναι χρωματισμένο;
- 24: Αρχείο με τα θέματα όλων των τάξεων και τις απαντήσεις του 32ου Διεθνούς Μαθηματικού Διαγωνισμού Καγκουρό 2022.

## Other notes
- Link check (md6AB_status.txt): 3: 23 simonmarais PDFs, all 200 application/pdf. 9: math.vt.edu VTRMC page 200, with exams 1979–2022 listed (its own text says "(1987 - 2022)", like the post). 12: 225 kskedlaya links, all 200. 17: cms.math.ca 200. 24: Drive 200, public. 11: imc-math.org.uk 200 (now IMC 2027).
- 6: the post's text and title are in Spanish (as is 8, Portuguese site); just noting.
- Images checked: 00 (decorative candy jar), 01/13 (ToT problem), 02/04/07/14/16 (UKMT problems, IMG given), 03_* (logo and PDF icons), 05/06/08/09/11/12/17/19/22/24 (logos/banners), 10 (scales with 41 and 26, matching the text), 15 (lattice of G, matching the text), 18/20/21 (decorative stock photos), 23 (the problem figure, solved above: 59%).
- No AI artifacts, raw LaTeX or broken HTML found in 0–24. No author names in titles.
