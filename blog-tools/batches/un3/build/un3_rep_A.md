# un3 group A: posts 0–24

Summary: KEEP un3#0, #1, #2, #3, #4, #6, #8, #10, #11, #13, #14, #15, #17, #18, #19, #20, #22, #23, #24. DELETE un3#9, #16 (duplicates) and un3#5, #7, #12, #21 (dead or past).

## DUP un3#9 8725898248259959421 4678533604567584708
KEEP live post 4678533604567584708, DELETE un3#9 8725898248259959421: the two PDFs are the same file (md5 53c026dd6c0794a2d4f87788f642d94b). The live post is embedded, has labels and a short title; a description goes into it by un3_live_A.md.

## DUP un3#16 5639444185701991922 4656356889421423007
KEEP live post 4656356889421423007, DELETE un3#16 5639444185701991922: both only link to the Integral Calculator of Wolfram|Alpha (same address); the live post has a Greek text.

No other duplicates start in #0–#24 (searched all5.json by title, link, formula and wording). Near subjects with their own angle, kept: #8 and 1743916723087462844 (second volume of Yaglom); #13 and 2928295487608507718 (biography without the worked equation); #18 and 3143356389795797018 (school-book proof of the criterion); #24 and 4922616488592755861 / 3317839354921287947 (the printed Byrne edition); #15 and 2723266056824182311 (areas of the flag). The two kept live posts answer 200 and 200 (curl) and are not marked DELETE in the un1/un2 reports.

## DEADLINK 5
https://www.isinj.com/mt-usamo/Functional%20Equations%20-%20Marko%20Radovanovic.pdf : HTTP 404 (link script and my curl). The post is only this link.

## DEADLINK 7
https://www.isinj.com/mt-usamo/Geometric%20Inequalities%20-%20Bottema,%20et.%20al.%20(1968).pdf : HTTP 404 (link script and my curl). The post is only this link and a picture of the contents page.

## DEADLINK 12
http://www.chesslive.de/ : 503 «connection timeout» in the link script, in three later tries by curl and by WebFetch; https does not answer. The post is only this link and two screenshots.

## DEADLINK 21
πέρασε: announcement of an online lecture on Monday 17 May 2021 with a WebEx link; there is only a short abstract and no recording or text of the lecture.

## 0 — Gardner Wheels
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<p style="text-align: justify;">Το <i>Wheels, Life and Other Mathematical Amusements</i> του Martin Gardner εκδόθηκε από τον οίκο W. H. Freeman (Νέα Υόρκη, 1983). Είναι συλλογή κειμένων ψυχαγωγικών μαθηματικών, στα αγγλικά, με 22 κεφάλαια.</p>
<p style="text-align: justify;">Ανάμεσά τους: οι τροχοί, η διοφαντική ανάλυση και το τελευταίο θεώρημα του Fermat, τα μη μεταβατικά ζάρια, οι γεωμετρικές πλάνες, η συνδυαστική του διπλώματος χαρτιού, οι παραλλαγές της τρίλιζας, το Nim και το Hackenbush, τα «χαριτωμένα» γραφήματα του Golomb, σκακιστικά προβλήματα και το πρόβλημα 3x + 1. Τα τρία τελευταία κεφάλαια αφορούν το Παιχνίδι της Ζωής (Game of Life).</p>
<p style="text-align: center;">Κάντε κλικ στην εικόνα για να ανοίξει το αρχείο (PDF, στα αγγλικά).</p>
```
Evidence: PDF gardner10.pdf (271 pages, HTTP 200): title page «W. H. Freeman and Company New York», «Copyright 1983»; contents 1 Wheels … 5 Nontransitive Dice, 6 Geometrical Fallacies, 7 The Combinatorics of Paper Folding, 9 Ticktacktoe Games, 14 Nim and Hackenbush, 15 Golomb's Graceful Graphs, 17 Chess Tasks, 18 Slither, 3X+1, 20–22 The Game of Life I–III.

OLD:
```
alt="ΒΙΒΛΙΟ: Wheels, Life and Other Mathematical Amusements, Martin Gardner (pdf)"
```
NEW:
```
alt="Μαύρο εξώφυλλο με πορτοκαλί τίτλο Wheels, Life and Other Mathematical Amusements και κόκκινη ατμομηχανή"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 0: Wheels, Life and Other Mathematical Amusements: Βιβλίο του Martin Gardner (1983)

## 1 — Gardner Last Recreations
OLD:
```
<div style="text-align: left;"><span style="background-color: #ffe599; color: #333333; font-family: &quot;Trebuchet MS&quot;, Trebuchet, sans-serif; font-size: 15.84px; text-align: justify;">Κάντε κλικ στην εικόνα.</span></div>
```
NEW:
```
<p style="text-align: justify;">Το <i>The Last Recreations: Hydras, Eggs, and Other Mathematical Mystifications</i> (Copernicus / Springer-Verlag, Νέα Υόρκη, 1997) είναι η δέκατη πέμπτη και τελευταία συλλογή από τη στήλη Mathematical Games, που έγραφε ο Martin Gardner στο περιοδικό Scientific American. Τα κείμενα έχουν διορθωθεί και συμπληρωθεί με νεότερα στοιχεία και βιβλιογραφία.</p>
<p style="text-align: justify;">Τα 23 κεφάλαια έχουν θέματα όπως ο δισδιάστατος κόσμος Planiverse, τα μαθηματικά του αυγού, η τοπολογία των κόμβων, οι σποραδικές ομάδες, η γεωμετρία του ταξί, η αρχή του περιστερώνα, οι μη ευκλείδειες γεωμετρίες, τα μαθηματικά των ψηφοφοριών και τα ελάχιστα δέντρα Steiner.</p>
<p style="text-align: center;">Κάντε κλικ στην εικόνα για να ανοίξει το αρχείο (PDF, στα αγγλικά).</p>
```
Evidence: PDF gardner15.pdf (392 pages, HTTP 200): «Copernicus, an imprint of Springer-Verlag New York», «1997»; Preface «This is the fifteenth and final collection»; contents 1 The Wonders of a Planiverse … 23 Trivalent Graphs, Snarks, and Boojums.

OLD:
```
alt="MARTIN GARDNER: The Last Recreations: Hydras, Eggs, and Other Mathematical Mystifications (pdf)"
```
NEW:
```
alt="Εξώφυλλο του The Last Recreations του Martin Gardner με μωσαϊκό από χρωματιστά οκτάγωνα και τετράγωνα"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 1: The Last Recreations: Η τελευταία συλλογή του Martin Gardner από το Scientific American

## 2 — Gardner Carnival
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<p style="text-align: justify;">Το <i>Mathematical Carnival</i> του Martin Gardner κυκλοφόρησε πρώτη φορά το 1975 (Knopf). Εδώ είναι η αναθεωρημένη έκδοση της Mathematical Association of America (1989), με πρόλογο του John Horton Conway και εκτενές επίμετρο με νεότερα στοιχεία.</p>
<p style="text-align: justify;">Τα 19 κεφάλαια προέρχονται από τη στήλη του συγγραφέα στο Scientific American: το παιχνίδι Sprouts, γρίφοι με νομίσματα, οι άπειροι αριθμοί άλεφ, οι υπερκύβοι, τα μαγικά αστέρια, οι ταχυλογιστές, η τέχνη του M. C. Escher, το ανακάτεμα της τράπουλας, οι τυχαίοι αριθμοί, το τρίγωνο του Pascal, η υπερέλλειψη του Piet Hein και η τριχοτόμηση γωνίας. Πολλά κεφάλαια έχουν ασκήσεις με απαντήσεις.</p>
<p style="text-align: center;">Κάντε κλικ στην εικόνα για να ανοίξει το αρχείο (PDF, στα αγγλικά).</p>
```
Evidence: PDF gardner06.pdf (311 pages, HTTP 200): «The Mathematical Association of America, Washington, D.C. 1989», «updated and revised from the 1975 edition published by Alfred A. Knopf», foreword by John Horton Conway; contents 1 Sprouts … 9 The Red-Faced Cube, 10 Card Shuffles, 11 Mrs. Perkins' Quilt … 18 Piet Hein's Superellipse, 19 How to Trisect an Angle.

OLD:
```
alt="MARTIN GARDNER: Mathematical Carnival (pdf)"
```
NEW:
```
alt="Πορτοκαλί εξώφυλλο του Mathematical Carnival του Martin Gardner: ένας ταχυδακτυλουργός πετάγεται από ένα κουτί με γεωμετρικά σχήματα"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 2: Mathematical Carnival του Martin Gardner: Sprouts, υπερκύβοι, Escher (PDF, στα αγγλικά)

## 3 — Kac–Ulam
OLD:
```
Click <a href="https://archive.org/details/mathematicslogic0000mark">here</a>.
```
NEW:
```
Το <i>Mathematics and Logic</i> γράφτηκε από τους Mark Kac και Stanislaw M. Ulam και πρωτοκυκλοφόρησε το 1968. Μετά την εισαγωγή έχει τέσσερα κεφάλαια: Παραδείγματα· Θέματα, τάσεις και συνθέσεις· Σχέσεις με άλλους κλάδους· Σύνοψη και προοπτικές. Στα παραδείγματα υπάρχουν το άπειρο πλήθος των πρώτων αριθμών, η αρρητότητα του $\sqrt{2}$, το επιχείρημα του Cantor για τους υπερβατικούς αριθμούς, το λήμμα του Sperner, οι πιθανότητες, οι ομάδες και η ειδική θεωρία της σχετικότητας.</div><div style="text-align: justify;"><br/>Το Internet Archive <a href="https://archive.org/details/mathematicslogic0000mark">διαθέτει την έκδοση του 1969</a> (New American Library, στα αγγλικά) μόνο για ηλεκτρονικό δανεισμό, με δωρεάν λογαριασμό. Η εικόνα δείχνει το εξώφυλλο της επανέκδοσης των εκδόσεων Dover.
```
Evidence: archive.org metadata: creator «mark kac and stanislaw m. ulam», publisher «the new american library», date 1969, access-restricted-item true, collection inlibrary (lending only, no PDF). Contents: https://www.cut-the-knot.org/books/kac/content.shtml . First published 1968: Journal of Symbolic Logic review (Praeger, 1968; reprint Mentor 1969).

OLD:
```
alt="ΒΙΒΛΙΟ: Mathematics and Logic (pdf)"
```
NEW:
```
alt="Εξώφυλλο του Mathematics and Logic των Mark Kac και Stanislaw M. Ulam με χρωματιστές ζώνες και ημικύκλια που τέμνονται"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 3: Mathematics and Logic των Mark Kac και Stanislaw Ulam: Τι περιέχει το βιβλίο

## 4 — Bloch
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<p style="text-align: justify;">Το <i>Proofs and Fundamentals: A First Course in Abstract Mathematics</i> του Ethan D. Bloch (Bard College) είναι πανεπιστημιακό εγχειρίδιο για το πέρασμα από τα υπολογιστικά μαθήματα στις αυστηρές αποδείξεις.</p>
<p style="text-align: justify;">Το πρώτο μέρος αφορά τη λογική και τις μεθόδους απόδειξης: ευθεία απόδειξη, αντιθετοαντιστροφή, εις άτοπον απαγωγή. Το δεύτερο έχει σύνολα, συναρτήσεις, σχέσεις, πεπερασμένα και άπειρα σύνολα και μαθηματική επαγωγή. Το τρίτο έχει επιλεγμένα θέματα (ομάδες, διατάξεις, συνδυαστική) και την κατασκευή των αριθμητικών συστημάτων. Στο τέλος υπάρχουν υποδείξεις για ασκήσεις.</p>
<p style="text-align: justify;">Το αρχείο είναι η πρώτη έκδοση (Birkhäuser, Βοστώνη, 2000)· το εξώφυλλο της εικόνας είναι από νεότερη έκδοση του οίκου Springer.</p>
<p style="text-align: center;">Κάντε κλικ στην εικόνα για να ανοίξει το αρχείο (PDF, στα αγγλικά).</p>
```
Evidence: PDF Bloch20001.pdf (444 pages, HTTP 200): «Birkhäuser Boston», ISBN 0-8176-4111-4, 2000; contents Part I Proofs (1 Informal Logic, 2 Strategies for Proofs), Part II Fundamentals (3 Sets, 4 Functions, 5 Relations, 6 Infinite and Finite Sets), Part III Extras (7 Selected Topics, 8 Number Systems, 9 Explorations), Hints for Selected Exercises. Picture: Springer cover, series Undergraduate Texts in Mathematics.

OLD:
```
alt="ΒΙΒΛΙΟ: Proofs and Fundamentals - A First Course in Abstract Mathematics (pdf)"
```
NEW:
```
alt="Εξώφυλλο του Proofs and Fundamentals του Ethan D. Bloch, σειρά Undergraduate Texts in Mathematics, Springer"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 4: Εισαγωγή στις μαθηματικές αποδείξεις: Το Proofs and Fundamentals του Ethan Bloch (PDF)

## 6 — Combinatorics and Reasoning
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<p style="text-align: justify;">Ο τόμος <i>Combinatorics and Reasoning: Representing, Justifying and Building Isomorphisms</i> έχει επιμελήτριες και επιμελητή τους Carolyn A. Maher, Arthur B. Powell και Elizabeth B. Uptegrove (Springer, 2010, σειρά Mathematics Education Library, τόμος 47).</p>
<p style="text-align: justify;">Παρουσιάζει μια μακροχρόνια έρευνα που παρακολούθησε την ίδια ομάδα μαθητών από την πρώτη δημοτικού ως το λύκειο και μετά, καθώς έλυναν προβλήματα συνδυαστικής, όπως οι πύργοι από κύβους και οι συνδυασμοί υλικών στην πίτσα. Το βιβλίο εξετάζει πώς τα παιδιά αιτιολογούν, γενικεύουν και φτάνουν στην απόδειξη. Έχει 17 κεφάλαια και παράρτημα με τα προβλήματα. Απευθύνεται σε εκπαιδευτικούς και ερευνητές της διδακτικής των μαθηματικών.</p>
<p style="text-align: center;">Κάντε κλικ στην εικόνα για να ανοίξει το αρχείο (PDF, στα αγγλικά).</p>
```
Evidence: Drive PDF (244 pages, HTTP 200): title page and copyright page «Springer Science+Business Media, LLC 2010», «Mathematics Education Library VOLUME 47»; Preface «a cohort group of learners from first grade though high school and beyond»; contents chapters 1–17, Appendix A Combinatorics Problems.

OLD:
```
alt="ΒΙΒΛΙΟ: Combinatorics and Reasoning (pdf)"
```
NEW:
```
alt="Κόκκινο εξώφυλλο του Combinatorics and Reasoning, σειρά Mathematics Education Library, Springer"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 6: Πώς μαθαίνουν τα παιδιά συνδυαστική και απόδειξη: Το βιβλίο Combinatorics and Reasoning

## 8 — Yaglom I
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ <a href="https://www.ams.org/books/nml/008/nml008-endmatter.pdf">εδώ</a>.</div>
```
NEW:
```
<p style="text-align: justify;">Το <i>Geometric Transformations I</i> του I. M. Yaglom είναι ο όγδοος τόμος της σειράς Anneli Lax New Mathematical Library. Τη μετάφραση από τα ρωσικά στα αγγλικά έκανε ο Allen Shields και η πρώτη αγγλική έκδοση είναι του 1962. Ο τόμος αφορά τις ισομετρίες του επιπέδου: παράλληλες μεταφορές, στροφές και ανακλάσεις. Οι ομοιότητες είναι το θέμα του δεύτερου τόμου.</p>
<p style="text-align: justify;">Ο <a href="https://www.ams.org/books/nml/008/nml008-endmatter.pdf">σύνδεσμος της American Mathematical Society</a> ανοίγει μόνο το αρχείο με τις τελικές σελίδες (endmatter) και όχι ολόκληρο το βιβλίο.</p>

```
Evidence: Cover in the picture: «AMS/MAA Anneli Lax New Mathematical Library Vol 8, Translated from the Russian by Allen Shields». Cambridge Core, translator's preface (https://www.cambridge.org/core/books/abs/geometric-transformations-i/translators-preface/76BAD2BB9362988572E9F61B44F61110, by WebSearch): «distance-preserving transformations (translations, rotations, reflections)», part II similarities, print publication 1962. The file name and the AMS search entry say «endmatter».

OLD:
```
alt="ΒΙΒΛΙΟ: Geometric Transformations I - I. M. Yaglom"
```
NEW:
```
alt="Μπλε εξώφυλλο του Geometric Transformations I του I. M. Yaglom: τετράγωνα στις πλευρές ενός τετραπλεύρου"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 8: Ισομετρίες του επιπέδου: Το Geometric Transformations I του I. M. Yaglom

## 10 — Sangaku article
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<p style="text-align: justify;">Το άρθρο του μαθηματικού Γιάννη Απλακίδη (Βέροια) δημοσιεύτηκε στο 4ο τεύχος του περιοδικού «Απολλώνιος» και έχει 7 σελίδες. Τα Sangaku («μαθηματικές πινακίδες») ήταν ξύλινες πινακίδες με χρωματιστά γεωμετρικά προβλήματα, που κρεμούσαν σε ιαπωνικούς ναούς την περίοδο Έντο (1603–1867). Συνήθως έγραφαν μόνο το αποτέλεσμα, χωρίς τη λύση.</p>
<p style="text-align: justify;">Το άρθρο γνωρίζει στον αναγνώστη τον Hidetoshi Fukagawa, που συγκέντρωσε τέτοια προβλήματα και εξέδωσε το 1989, μαζί με τον Daniel Pedoe, συλλογή στα αγγλικά. Ακολουθούν προβλήματα της ενότητας «Ένας ή δύο κύκλοι και τετράγωνα»· στα περισσότερα δίνεται μόνο η απάντηση.</p>
<p style="text-align: center;">Κάντε κλικ στην εικόνα για να ανοίξει το άρθρο (PDF).</p>
```
Evidence: Drive PDF sangaku.pdf (7 pages, HTTP 200, page heads «ΑΠΟΛΛΩΝΙΟΣ τ. 4ο»): period 1603–1867, «Μαθηματική πινακίδα», «Το 1989 μαζί με τον Daniel Pedoe», section «Ένας ή δύο κύκλοι και τετράγωνα». Answers of 3.1.1–3.1.4 and 3.1.7 recomputed (3a/5, 39a/320, a/16, 2a/(3+√5+√8), (√3−1)a/4, 0.178203a), all right.

OLD:
```
alt="SAN-GAKU Πολύχρωμα Γεωμετρικά Προβλήματα από την Ιαπωνία"
```
NEW:
```
alt="Ιαπωνική ξύλινη πινακίδα Sangaku με κύκλους μέσα σε τρίγωνο, δίπλα στον τίτλο του άρθρου"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 10: Sangaku: Γεωμετρικά προβλήματα από ιαπωνικούς ναούς, άρθρο του περιοδικού «Απολλώνιος»

## 11 — OMO system
OLD:
```
<div style="text-align: left;">
<span style="background-color: #38761d; color: #ffe599; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 18px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;&nbsp;www.eisatopon.blogspot.com &nbsp;</span><span style="background-color: red; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: white;">&nbsp;&nbsp;</span><span style="color: white;">&nbsp;</span></span></div>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Λύνουμε το σύστημα ως προς $x$, απαλείφοντας το $z$. Πολλαπλασιάζουμε τη δεύτερη εξίσωση με $1110$, την πρώτη με $101$ και αφαιρούμε: $$9991x=43417360-1009009y.$$</p>
<p style="text-align: justify;">Επειδή $43417360=9991\cdot 4345+6465$ και $1009009=9991\cdot 101-82$, ο αριθμός $6465+82y$ διαιρείται με το $9991$.</p>
<p style="text-align: justify;">Για $y=43$ είναι $6465+82\cdot 43=9991$. Οι αριθμοί $82$ και $9991$ δεν έχουν κοινό διαιρέτη εκτός από το $1$, οπότε η επόμενη δυνατή τιμή του $y$ είναι $43+9991\gt 100$. Άρα $y=43$.</p>
<p style="text-align: justify;">Τότε $9991x=29973$, δηλαδή $x=3$, και από τη δεύτερη εξίσωση $101z=44556-327-42613=1616$, δηλαδή $z=16$.</p>
<p style="text-align: justify;">Το ζητούμενο άθροισμα είναι $3000+4300+16=7316$.</p>
</details>

```
Evidence: Blog banner with the old address removed, answer added. python (un3A_calc.py): brute force over 1..100 gives only (3, 43, 16), sum 7316; 109·1110 − 101·1099 = 9991; 43417360 = 9991·4345 + 6465; 9991·101 − 82 = 1009009; gcd(82, 9991) = 1; 43417360 − 1009009·43 = 29973 = 3·9991.

OLD:
```
τέτοιοι ώστε</div>
```
NEW:
```
τέτοιοι ώστε:</div>
```
Evidence: Punctuation.

## TITLE 11: Σύστημα δύο εξισώσεων με τρεις ακέραιους αγνώστους (Online Math Open 2013)

## 13 — al-Khwarizmi
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<p style="text-align: justify;">Ο Πέρσης μαθηματικός αλ-Χουαρίζμι (περ. 780 – περ. 850) έζησε στη Βαγδάτη. Στο βιβλίο του για το αλ-τζαμπρ και την αλ-μουκάμπαλα, γραμμένο γύρω στο 820, λύνει την εξίσωση $x^2+10x=39$ με λόγια και με σχήμα. Τη μέθοδο αυτή δείχνει η εικόνα.</p>
<ol>
<li>Σχεδιάζουμε τετράγωνο με πλευρά $x$. Το εμβαδόν του είναι $x^2$.</li>
<li>Σε κάθε πλευρά του κολλάμε ένα ορθογώνιο με διαστάσεις $x$ και $\frac{5}{2}$. Τα τέσσερα ορθογώνια έχουν μαζί εμβαδόν $10x$, οπότε όλο το σχήμα έχει εμβαδόν $x^2+10x=39$.</li>
<li>Συμπληρώνουμε τις τέσσερις γωνίες με τετράγωνα εμβαδού $\frac{25}{4}$. Προσθέτουμε συνολικά $25$.</li>
<li>Το μεγάλο τετράγωνο έχει πλευρά $x+5$ και εμβαδόν $39+25=64$. Άρα $x+5=8$ και $x=3$.</li>
</ol>
<p style="text-align: justify;">Η εξίσωση έχει και τη ρίζα $x=-13$. Ο αλ-Χουαρίζμι δεν τη δίνει, γιατί το $x$ είναι μήκος πλευράς.</p>
<p style="text-align: justify;">Το αγγλικό κείμενο στο κάτω μέρος της εικόνας είναι από τον πρόλογο του βιβλίου. Εκεί γράφει ότι η αγάπη του ηγεμόνα για την επιστήμη τον ενθάρρυνε να συντάξει ένα σύντομο έργο, περιορισμένο σε όσα είναι πιο εύκολα και πιο χρήσιμα στην αριθμητική.</p>
<p style="text-align: center;">Κάντε κλικ στην εικόνα για το λήμμα «Αλ Χουαρίζμι» της Βικιπαίδειας.</p>
```
Evidence: https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/ : «a square and 10 roots are equal to 39 units … leaving 3»; «adding four rectangles each of breadth 10/4 and length x … four little squares each of area 25/4 … 25 + 39 = 64». en.wikipedia raw «Al-Khwarizmi»: birth c. 780, death c. 850, Al-Jabr «approximately 820 CE», encouraged by the caliph al-Ma'mun. python: 39 + 25 = 64, √64 = 8; (−13)² − 130 = 39.

OLD:
```
alt="Μοχάμεντ ιμπν Μουσά αλ-Χουαρίζμι"
```
NEW:
```
alt="Αφίσα για τον αλ-Χουαρίζμι: η εξίσωση x² + 10x = 39 με ένα τετράγωνο, τέσσερα ορθογώνια και τέσσερα μικρά τετράγωνα στις γωνίες"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 13: Πώς έλυσε ο αλ-Χουαρίζμι με σχήμα την εξίσωση x² + 10x = 39

## 14 — Factoring Lemma
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Kάντε κλικ στην εικόνα.</div>
```
NEW:
```
<p style="text-align: justify;">Το άρθρο <i>A Factoring Lemma</i> των Iurie Boreico και Roman Teleuca (περιοδικό Mathematical Reflections, τεύχος 6, 2007, 6 σελίδες, στα αγγλικά) παρουσιάζει ένα απλό λήμμα με πολλές εφαρμογές σε προβλήματα διαγωνισμών.</p>
<p style="text-align: justify;"><b>Λήμμα.</b> Αν $a,b,c,d$ είναι θετικοί ακέραιοι με $ab=cd$, τότε υπάρχουν θετικοί ακέραιοι $m,n,p,q$ με $\gcd(n,p)=1$ και $$a=mn,\quad b=pq,\quad c=mp,\quad d=nq.$$</p>
<p style="text-align: justify;"><b>Εφαρμογή.</b> Αν $ab=cd$, ο αριθμός $a+b+c+d$ είναι σύνθετος, γιατί $$a+b+c+d=(m+q)(n+p)$$ και κάθε παράγοντας είναι τουλάχιστον $2$. Για παράδειγμα, $4\cdot 9=6\cdot 6$ και $4+9+6+6=25=5\cdot 5$.</p>
<p style="text-align: justify;">Το άρθρο συνεχίζει με πυθαγόρειες τριάδες, διοφαντικές εξισώσεις, αθροίσματα δύο τετραγώνων και πέντε ασκήσεις χωρίς λύσεις.</p>
<p style="text-align: center;">Κάντε κλικ στην εικόνα για να ανοίξει το αρχείο (PDF, στα αγγλικά).</p>
```
Evidence: Drive PDF (6 pages, HTTP 200, footer «Mathematical Reflections 6 (2007)»): Lemma 1, Problems 1–5, exercises 6–10. The PDF prints the factorisation as (m+n)(p+q), a misprint: mn + pq + mp + nq = (m+q)(n+p). python (un3A_calc.py): 3751 quadruples with a, b, c < 25 checked, «bad 0» for the lemma and for (m+q)(n+p).

OLD:
```
alt="Iurie Boreico, Roman Teleuca - A Factoring Lemma (pdf)"
```
NEW:
```
alt="Η πρώτη σελίδα του άρθρου A Factoring Lemma των Iurie Boreico και Roman Teleuca"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 14: Αν ab = cd, το a + b + c + d είναι σύνθετος: Ένα λήμμα παραγοντοποίησης (PDF)

## 15 — US flag calculator
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<p style="text-align: justify;">Ο υπολογιστής του ιστοτόπου Omni Calculator (στα αγγλικά) βρίσκει όλες τις διαστάσεις της αμερικανικής σημαίας όταν δώσουμε μία από αυτές. Χρησιμοποιεί τις επίσημες αναλογίες. Αν το ύψος της σημαίας είναι $1$, τότε:</p>
<ul>
<li>το μήκος είναι $1{,}9$·</li>
<li>κάθε μία από τις $13$ λωρίδες έχει πλάτος $\frac{1}{13}\approx 0{,}0769$·</li>
<li>το μπλε ορθογώνιο έχει ύψος $\frac{7}{13}\approx 0{,}5385$ (επτά λωρίδες) και μήκος $\frac{2}{5}\cdot 1{,}9=0{,}76$·</li>
<li>κάθε αστέρι έχει διάμετρο $\frac{4}{5}\cdot\frac{1}{13}\approx 0{,}0615$.</li>
</ul>
<p style="text-align: justify;">Παράδειγμα: μια σημαία με ύψος $130$ cm έχει μήκος $247$ cm, λωρίδες των $10$ cm, μπλε ορθογώνιο $70\times 98{,}8$ cm και αστέρια με διάμετρο $8$ cm.</p>
<p style="text-align: center;">Κάντε κλικ στην εικόνα για να ανοίξει ο υπολογιστής.</p>
```
Evidence: https://www.omnicalculator.com/other/flag (200): «B = 1.9; C = 0.5385 (A × 7/13); D = 0.76 (2/5 of B); G = 0.0616 (4/5 of the stripe width H); H = 0.0769 (1/13)». Same A–C in en.wikipedia raw «Flag of the United States». python: 7/13 = 0.538462, 0.8/13 = 0.0615385 (the official table prints 0.0616); 130·1.9 = 247, 130·0.76 = 98.8.

OLD:
```
alt="Flag Calculator | USA"
```
NEW:
```
alt="Η σημαία των ΗΠΑ με 13 κόκκινες και λευκές λωρίδες και 50 αστέρια σε μπλε ορθογώνιο"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 15: Διαστάσεις της αμερικανικής σημαίας: Οι επίσημες αναλογίες και ένας υπολογιστής

## 17 — party hat
OLD:
```
Ένα σχήμα με τέσσερις ίσες πλευρές, τέσσερις ορθές γωνίες— το αποκαλούμε τετράγωνο. Θα μπορούσε να είναι ένα καπέλο για πάρτι!
```
NEW:
```
Ένα σχήμα με τέσσερις ίσες πλευρές και τέσσερις ορθές γωνίες το λέμε τετράγωνο. Αν όμως δεν πούμε ότι οι πλευρές είναι ευθύγραμμα τμήματα, θα μπορούσε να είναι και ένα καπέλο για πάρτι!
```
Evidence: Wording; the definition of the square needs straight sides, which is the point of the picture (two sides are arcs).

OLD:
```
href="https://archimedes-lab.org/page/2/"
```
NEW:
```
href="https://archimedes-lab.org/"
```
Evidence: The address /page/2/ is a moving page of the site's blog; today it shows posts of August–September 2026 and not this figure (fetched, no match for the figure). Home page of the credited site instead.

OLD:
```
<div style="text-align: justify;">Παρεμπιπτόντως, να βρεθεί η γωνία $α$ του σχήματος;</div><p></p>
```
NEW:
```
<p style="text-align: justify;">Το σχήμα αποτελείται από δύο ευθύγραμμα τμήματα μήκους $R-r$, ένα τόξο κύκλου ακτίνας $R$ και ένα τόξο του ομόκεντρου κύκλου ακτίνας $r$. Οι τέσσερις πλευρές έχουν ίσο μήκος. Στις δύο επάνω κορυφές η ορθή γωνία βρίσκεται έξω από το σχήμα. Πόση είναι η γωνία $\alpha$;</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Μετράμε τη γωνία σε ακτίνια. Το μεγάλο τόξο έχει μήκος $\alpha R$ και το μικρό $(2\pi-\alpha)r$. Άρα $$\alpha R=R-r=(2\pi-\alpha)r.$$</p>
<p style="text-align: justify;">Θέτουμε $x=\dfrac{r}{R}$. Η πρώτη ισότητα δίνει $\alpha=1-x$ και η δεύτερη γίνεται $1-x=(2\pi-1+x)x$, δηλαδή $$x^2+2\pi x-1=0.$$</p>
<p style="text-align: justify;">Η θετική ρίζα είναι $x=\sqrt{\pi^2+1}-\pi\approx 0{,}1553$. Επομένως $$\alpha=1+\pi-\sqrt{\pi^2+1}\approx 0{,}8447,$$ δηλαδή περίπου $48{,}4^\circ$.</p>
</details>

```
Evidence: python (un3A_calc.py): r/R = 0.15531565588582192, α = 0.84468434411417808 rad = 48.396847938518502°; check αR = R − r = (2π − α)r = 0.844684344114. In the picture the small squares of the two upper vertices are drawn outside the red figure.

OLD:
```
alt="Η σημασία των ορισμών"
```
NEW:
```
alt="Κόκκινο σχήμα σαν καπέλο με τέσσερις ίσες πλευρές και δίπλα η κατασκευή του με δύο ομόκεντρους κύκλους ακτίνων R και r και γωνία α"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 17: Τέσσερις ίσες πλευρές και τέσσερις ορθές γωνίες χωρίς να είναι τετράγωνο

## 18 — Euclid I.4
OLD:
```
— Ευκλείδης, Στοιχεία, Βιβλίο Ι, Πρόταση 4
```
NEW:
```
— Ευκλείδης, <i>Στοιχεία</i>, Βιβλίο Ι, Πρόταση 4 (σε ελεύθερη απόδοση)
```
Evidence: The sentence shortens the text of Euclid; full text: http://aleph0.clarku.edu/~djoyce/elements/bookI/propI4.html

OLD:
```
 Η πρώτη μεγάλη απόδειξη ισότητας τριγώνων
```
NEW:
```
 Το πρώτο κριτήριο ισότητας τριγώνων στα Στοιχεία
```
Evidence: Overstatement; Joyce: «This is the first of the congruence propositions for triangles».

OLD:
```
<strong data-end="872" data-start="847">δύο τρίγωνα είναι ίσα</strong>: όταν έχουν δύο πλευρές ίσες και τη μεταξύ τους γωνία ίση.
```
NEW:
```
<strong data-end="872" data-start="847">δύο τρίγωνα είναι ίσα</strong>: όταν έχουν δύο πλευρές ίσες μία προς μία και τις γωνίες που περιέχονται σε αυτές ίσες. Η εικόνα είναι από την έγχρωμη έκδοση του Oliver Byrne (1847), όπου τα χρώματα παίρνουν τη θέση των γραμμάτων.
```
Evidence: Joyce I.4: «two sides equal to two sides respectively». Picture: page «BOOK I. PROP. IV. THEOR.» with coloured triangles; edition of 1847: kept post 4922616488592755861 and c82.net («Oliver Byrne's celebrated 1847 work»).

OLD:
```
<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>A</mi><mi>B</mi><mo>=</mo><mi>D</mi><mi>E</mi></mrow><annotation encoding="application/x-tex">AB = DE</annotation></semantics></math></span><br /></span>
```
NEW:
```
$AB=DE$
```
Evidence: Copied chat markup (KaTeX/MathML) replaced by the normal math delimiters; same formula.

OLD:
```
<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>A</mi><mi>C</mi><mo>=</mo><mi>D</mi><mi>F</mi></mrow><annotation encoding="application/x-tex">AC = DF</annotation></semantics></math></span><br /></span>
```
NEW:
```
$AC=DF$
```
Evidence: Copied chat markup (KaTeX/MathML) replaced by the normal math delimiters; same formula.

OLD:
```
<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">∠</mi><mi>B</mi><mi>A</mi><mi>C</mi><mo>=</mo><mi mathvariant="normal">∠</mi><mi>E</mi><mi>D</mi><mi>F</mi></mrow><annotation encoding="application/x-tex">\angle BAC = \angle EDF</annotation></semantics></math></span><br /></span>
```
NEW:
```
$\angle BAC=\angle EDF$
```
Evidence: Copied chat markup (KaTeX/MathML) replaced by the normal math delimiters; same formula.

OLD:
```
<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>B</mi><mi>C</mi><mo>=</mo><mi>E</mi><mi>F</mi></mrow><annotation encoding="application/x-tex">BC = EF</annotation></semantics></math></span><br /></span>
```
NEW:
```
$BC=EF$
```
Evidence: Copied chat markup (KaTeX/MathML) replaced by the normal math delimiters; same formula.

OLD:
```
με τις ίσες πλευρές και γωνίες να συμπίπτουν.
```
NEW:
```
ώστε το $A$ να πέσει στο $D$ και η $AB$ πάνω στη $DE$. Αφού $AB=DE$, το $B$ συμπίπτει με το $E$.
```
Evidence: The step assumed what had to be proved. Joyce I.4: «if the point A is placed on the point D and the straight line AB on DE, then the point B also coincides with E, because AB equals DE».

OLD:
```
Βλέπουμε ότι τα δύο τρίγωνα <strong data-end="1339" data-start="1318">συμπίπτουν πλήρως</strong> (δε δημιουργείται χώρος μεταξύ των πλευρών).
```
NEW:
```
Οι γωνίες $BAC$ και $EDF$ είναι ίσες, άρα η $AC$ πέφτει πάνω στη $DF$. Αφού $AC=DF$, το $C$ συμπίπτει με το $F$. Τότε και η $BC$ συμπίπτει με την $EF$, γιατί δύο ευθείες δεν περικλείουν χώρο.
```
Evidence: Joyce I.4: «the straight line AC also coincides with DF, because the angle BAC equals the angle EDF. Hence the point C also coincides with the point F». Picture (Byrne): «or two straight lines will enclose a space, which is impossible».

OLD:
```
Άρα όλα τα αντίστοιχα στοιχεία τους είναι ίσα.
```
NEW:
```
Άρα τα τρίγωνα <strong>συμπίπτουν πλήρως</strong> και όλα τα αντίστοιχα στοιχεία τους είναι ίσα.
```
Evidence: Continuation of the previous edit.

OLD:
```
<strong data-end="1636" data-start="1598">κριτήριο πλευρά-γωνία-πλευρά (ΠΓΠ)</strong>.</p>
```
NEW:
```
<strong data-end="1636" data-start="1598">κριτήριο πλευρά-γωνία-πλευρά (ΠΓΠ)</strong>.</p>
<p style="text-align: justify;">Η μέθοδος της υπέρθεσης, δηλαδή η τοποθέτηση του ενός σχήματος πάνω στο άλλο, δεν στηρίζεται σε κάποιο αίτημα του Ευκλείδη. Γι’ αυτό ο Hilbert, στα <i>Θεμέλια της Γεωμετρίας</i>, παίρνει μέρος της πρότασης ως αξίωμα.</p>
```
Evidence: Joyce I.4: «there are no postulates to allow any conclusions based on superposition»; «Hilbert in his Foundations of Geometry takes as given that under the hypotheses of this proposition that the remaining angles equal the remaining angles. Then, Hilbert proves that the base equals the base».

OLD:
```
alt="✧ Η Πρόταση 4 του Ευκλείδη: Όταν δύο τρίγωνα είναι ίσα"
```
NEW:
```
alt="Σελίδα από τον Ευκλείδη του Oliver Byrne: η Πρόταση 4 του πρώτου βιβλίου με δύο ίσα χρωματιστά τρίγωνα"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 18: Στοιχεία του Ευκλείδη, Πρόταση I.4: Το κριτήριο ισότητας τριγώνων ΠΓΠ

## 19 — equal angles
OLD:
```
οι γωνίες $BAC$, $CBD$ και επίσης οι γωνίες $ACD$, $ADB$ είναι ίσες.&nbsp;
```
NEW:
```
οι γωνίες $BAC$ και $CBD$ είναι ίσες μεταξύ τους. Επίσης οι γωνίες $ACD$ και $ADB$ είναι ίσες μεταξύ τους.
```
Evidence: The old wording could be read as four equal angles; the picture marks two pairs in two colours.

OLD:
```
Να αποδειχθεί ότι οι γωνίες $ABC$,$ADC$ είναι ίσες.</div>
```
NEW:
```
Να αποδειχθεί ότι οι γωνίες $ABC$ και $ADC$ είναι ίσες.</div>
<details><summary>Απόδειξη</summary>
<p style="text-align: justify;">Έστω $O$ το σημείο τομής των διαγωνίων.</p>
<p style="text-align: justify;">Τα τρίγωνα $CBO$ και $CAB$ έχουν κοινή τη γωνία στο $C$ και $\angle CBO=\angle CAB$. Άρα και οι τρίτες γωνίες τους είναι ίσες: $\angle BOC=\angle ABC$.</p>
<p style="text-align: justify;">Τα τρίγωνα $ADO$ και $ACD$ έχουν κοινή τη γωνία στο $A$ και $\angle ADO=\angle ACD$. Άρα $\angle AOD=\angle ADC$.</p>
<p style="text-align: justify;">Οι γωνίες $BOC$ και $AOD$ είναι κατακορυφήν, άρα ίσες. Επομένως $\angle ABC=\angle ADC$.</p>
</details>

```
Evidence: python (un3A_calc.py): 4 random quadrilaterals with both conditions solved numerically: ABC = ADC (108.455582, 85.046325, 58.557287, 83.800646 degrees).

OLD:
```
alt="Ίσες και ίσες"
```
NEW:
```
alt="Κυρτό τετράπλευρο ABCD με τις διαγώνιές του: κόκκινες οι γωνίες BAC και CBD, μπλε οι ACD και ADB"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 19: Τετράπλευρο με ∠BAC = ∠CBD και ∠ACD = ∠ADB: Αποδείξτε ότι ∠ABC = ∠ADC

## 20 — orthocentre 68°
OLD:
```
$68◦$
```
NEW:
```
$68^\circ$
```
Evidence: Raw degree sign inside math.

OLD:
```
το ίχνος του ύψους στην πλευρά $LM$.&nbsp;
```
NEW:
```
το ίχνος του ύψους $KP$ στην πλευρά $LM$.
```
Evidence: Names the altitude, as in the picture.

OLD:
```
Να συγκριθούν οι γωνίες $MKL$ και $LMK$.</div>
```
NEW:
```
Να συγκριθούν οι γωνίες $MKL$ και $LMK$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $Q$ το ίχνος του ύψους από το $M$. Στο ορθογώνιο τρίγωνο $MQL$ είναι $\angle QML=90^\circ-68^\circ=22^\circ$.</p>
<p style="text-align: justify;">Στο ορθογώνιο τρίγωνο $VPM$ είναι λοιπόν $\angle PVM=90^\circ-22^\circ=68^\circ$. Η διχοτόμος της σχηματίζει με τη $VM$ γωνία $34^\circ$.</p>
<p style="text-align: justify;">Η διχοτόμος είναι παράλληλη στην $KM$, άρα $\angle KMV=34^\circ$ (εντός εναλλάξ). Τότε $\angle LMK=34^\circ+22^\circ=56^\circ$ και $\angle MKL=180^\circ-68^\circ-56^\circ=56^\circ$.</p>
<p style="text-align: justify;">Οι δύο γωνίες είναι ίσες, οπότε το τρίγωνο είναι ισοσκελές με $KL=LM$.</p>
</details>

```
Evidence: python (un3A_calc.py): for L = 68° the angle PVM is 68° and its bisector has direction 56° for every K; it is parallel to KM only for K = 56°, and then M = 56°.

OLD:
```
alt="Μήπως είναι ίσες;"
```
NEW:
```
alt="Οξυγώνιο τρίγωνο KLM με τα ύψη MQ, KP, LR, το ορθόκεντρο V και μια ευθεία από το V παράλληλη στην KM"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 20: Ορθόκεντρο και διχοτόμος παράλληλη σε πλευρά: Συγκρίνετε δύο γωνίες του τριγώνου

## 22 — wheel in triangle
OLD:
```
και&nbsp; κυλίεται στο εσωτερικό του τριγώνου με διαστάσεις $30$ cm, $40$ cm και $50$ cm, μέχρι να επιστρέψει στην αφετηρία του.
```
NEW:
```
και κυλίεται στο εσωτερικό του ορθογωνίου τριγώνου με πλευρές $30$ cm, $40$ cm και $50$ cm. Εφάπτεται συνεχώς στις πλευρές και κάνει έναν πλήρη γύρο, μέχρι να επιστρέψει στην αφετηρία του.
```
Evidence: The statement needs that the wheel always touches the sides; 30² + 40² = 50².

OLD:
```
Να βρεθεί η απόσταση που θα διανύσει το κέντρο του;</span></span></div>
```
NEW:
```
Πόση απόσταση θα διανύσει το κέντρο του;</span></span></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Το κέντρο απέχει πάντα $2$ cm από την πλευρά στην οποία κυλίεται ο τροχός. Διαγράφει λοιπόν ένα μικρότερο τρίγωνο με πλευρές παράλληλες στις αρχικές. Τα δύο τρίγωνα είναι όμοια και έχουν κοινό έγκεντρο.</p>
<p style="text-align: justify;">Η ακτίνα του εγγεγραμμένου κύκλου του αρχικού τριγώνου είναι $\dfrac{30+40-50}{2}=10$ cm. Του μικρού είναι $10-2=8$ cm, άρα ο λόγος ομοιότητας είναι $\dfrac{8}{10}$.</p>
<p style="text-align: justify;">Η απόσταση είναι $\dfrac{8}{10}(30+40+50)=96$ cm.</p>
</details>

```
Evidence: python (un3A_calc.py): centre triangle (6, 2), (38, 2), (38, 26), perimeter 96.0. Same value from the ratio (10 − 2)/10 · 120.

OLD:
```
alt="Κεντρική πορεία"
```
NEW:
```
alt="Ορθογώνιο τρίγωνο με πλευρές 30, 40 και 50 cm και ένας μικρός τροχός που κυλίεται στην πλευρά των 40 cm"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 22: Τροχός κυλίεται μέσα σε τρίγωνο 30-40-50: Πόση απόσταση διανύει το κέντρο του;

## 23 — Byerly figure
OLD:
```
<div style="text-align: justify;">Σχήμα από το βιβλίο Αναλυτική Θεωρία των Σειρών του Φουριέ και των Σφαιρικών, Κυλινδρικών και Ελλειψοειδών Αρμονικών, με Εφαρμογές σε Προβλήματα Μαθηματικής Φυσικής (1893).</div>
```
NEW:
```
<p style="text-align: justify;">Το σχήμα είναι από το βιβλίο του William Elwood Byerly <i>An Elementary Treatise on Fourier’s Series and Spherical, Cylindrical, and Ellipsoidal Harmonics, with Applications to Problems in Mathematical Physics</i> (1893), δηλαδή «Στοιχειώδης πραγματεία για τις σειρές Fourier και τις σφαιρικές, κυλινδρικές και ελλειψοειδείς αρμονικές, με εφαρμογές σε προβλήματα μαθηματικής φυσικής».</p>

```
Evidence: Title and author: https://www.gutenberg.org/ebooks/29779 ; year: en.wikipedia raw «William Elwood Byerly»: «An Elementary Treatise on Fourier's Series (1893)». The post said «Αναλυτική Θεωρία» and gave no author.

OLD:
```
/></a></div>
```
NEW:
```
/></a></div>
<p style="text-align: justify;">Δείχνει, για $0\le\theta\le\pi$, τις οκτώ καμπύλες $$y=P_0(\cos\theta),\ \ldots,\ y=P_7(\cos\theta),$$ όπου $P_n$ είναι τα πολυώνυμα Legendre. Για παράδειγμα:</p>
<div>$$\begin{aligned}P_0(x)&amp;=1,\\ P_1(x)&amp;=x,\\ P_2(x)&amp;=\tfrac{1}{2}(3x^2-1).\end{aligned}$$</div>
<p style="text-align: justify;">Όλες ξεκινούν από το $1$ για $\theta=0$. Για $\theta=\pi$ οι καμπύλες με άρτιο δείκτη καταλήγουν στο $1$ και οι άλλες στο $-1$. Στο μέσο, $\theta=\frac{\pi}{2}$, όσες έχουν περιττό δείκτη περνούν από το $0$.</p>

```
Evidence: Caption in the picture: «The curves y = P₀(cos θ), y = P₁(cos θ), … y = P₇(cos θ). (v. page 184.)», «Zonal harmonic curves». mpmath: P_n(0) for n = 0…7 = 1, 0, −0.5, 0, 0.375, 0, −0.3125, 0; P_n(−1) = 1, −1, 1, −1, …, as drawn.

OLD:
```
alt="Πριν από την εποχή των υπολογιστών"
```
NEW:
```
alt="Λευκές καμπύλες σε μπλε φόντο: οι P₀(cos θ) ως P₇(cos θ) από το 0 ως το π, στη σελίδα 185 του βιβλίου"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 23: Τα πολυώνυμα Legendre σχεδιασμένα πριν από τους υπολογιστές: Σχήμα του Byerly (1893)

## 24 — Byrne's Euclid online
OLD:
```
<div class="separator" style="clear: both; text-align: left;">
Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<p style="text-align: justify;">Ο Nicholas Rougeux παρουσίασε τον Δεκέμβριο του 2018 μια ψηφιακή, διαδραστική μορφή του βιβλίου του Oliver Byrne (1847) με τα έξι πρώτα βιβλία των <i>Στοιχείων</i> του Ευκλείδη. Ο Byrne είχε αντικαταστήσει τα γράμματα των σχημάτων με χρώματα.</p>
<p style="text-align: justify;">Στον ιστότοπο (στα αγγλικά) τα σχήματα έχουν σχεδιαστεί ξανά. Όταν πατάμε σε ένα χρωματιστό στοιχείο μέσα στην απόδειξη, φαίνεται το αντίστοιχο μέρος του σχήματος. Υπάρχουν επίσης σύνδεσμοι από κάθε πρόταση προς τις προηγούμενες που χρησιμοποιεί.</p>
<p style="text-align: center;">Κάντε κλικ στην εικόνα για να ανοίξει ο ιστότοπος.</p>
```
Evidence: WebSearch on c82.net/euclid («Oliver Byrne's celebrated 1847 work … interactive diagrams, cross references, and posters designed by Nicholas Rougeux»), aperiodical.com December 2018 (links between propositions), flowingdata 18 Dec 2018. c82.net itself answers 403 to scripts (Cloudflare «Just a moment»), a bot block, not a dead link.

OLD:
```
alt="Τα Στοιχεία του Ευκλείδη στην ψηφιακή εποχή"
```
NEW:
```
alt="Οθόνη, φορητός υπολογιστής, ταμπλέτα και κινητό με σελίδες από τα έγχρωμα Στοιχεία του Ευκλείδη"
```
Evidence: The picture was viewed; the old alt text repeated the title.

## TITLE 24: Τα Στοιχεία του Ευκλείδη με χρώματα: Η διαδραστική έκδοση του Nicholas Rougeux

## LABELS
- 0: Βιβλία | Puzzles
- 1: Βιβλία | Puzzles
- 2: Βιβλία | Puzzles
- 3: Βιβλία | Μαθηματικά
- 4: Βιβλία | Απόδειξη | Λογική
- 6: Βιβλία | Συνδυαστική | Εκπαίδευση
- 8: Βιβλία | Γεωμετρία
- 10: Sangaku | Γεωμετρία
- 11: Συστήματα | Θεωρία Αριθμών | Μαθηματικοί διαγωνισμοί
- 13: Άλγεβρα | Εξισώσεις | Ιστορικά στοιχεία
- 14: Θεωρία Αριθμών | Διοφαντικές εξισώσεις | Μαθηματικές Ολυμπιάδες
- 15: Μαθηματικά στην Καθημερινότητα | Ιστοσελίδες
- 17: Γεωμετρία | Κύκλος
- 18: Στοιχεία Ευκλείδη | Γεωμετρία | Τρίγωνα
- 19: Γεωμετρία
- 20: Γεωμετρία | Τρίγωνα
- 22: Γεωμετρία | Τρίγωνα | Κύκλος
- 23: Πολυώνυμα | Ανάλυση
- 24: Στοιχεία Ευκλείδη | Ιστοσελίδες

## IMG 13: keep
The poster gives «c. 847» for the death of al-Khwarizmi; the usual date is c. 850 (used in the text). The equation, the figures and the result are right.

## UNVERIFIED
- 8: ams.org blocks scripts (403), so the PDF itself was not opened; that it holds only the end pages is taken from its name and the search entry «nml008 endmatter».
- 24: c82.net blocks scripts (403, also WebFetch); the description comes from search results about the site.
- 17: the original page of the figure on archimedes-lab.org was not found (WebSearch «four equal sides, four right angles, party hat»).

## NOTES
- Owner's decision, copyright: #0, #1 and #2 link to scanned complete books of Martin Gardner in a directory named «copycrime»; the books carry «All rights reserved». #4 (Bloch, Birkhäuser) and #6 (Springer) also link to complete copies that are not on a publisher's page. I left the links and described the books; to be safe, remove the links and keep the text and cover.
- 14: the PDF prints (m + n)(p + q) in the alternative solution of Problem 1; the right factorisation is (m + q)(n + p). The post has the right one.
- 3: the file is not a free PDF, only a loan of the Internet Archive, so «(pdf)» is out of the title.
- 19 and 22 have pictures with transparent background (black or green in the converted copies); on the white page they are readable.

## DESC
- 0: Συλλογή ψυχαγωγικών μαθηματικών του Martin Gardner σε 22 κεφάλαια, από τα μη μεταβατικά ζάρια ως το Παιχνίδι της Ζωής.
- 1: Η δέκατη πέμπτη και τελευταία συλλογή του Martin Gardner από τη στήλη του στο Scientific American, με 23 κεφάλαια (1997).
- 2: Το Mathematical Carnival του Martin Gardner στην έκδοση του 1989, με πρόλογο του John Conway και 19 κεφάλαια ψυχαγωγικών μαθηματικών.
- 3: Το βιβλίο των Mark Kac και Stanislaw Ulam για τη φύση των μαθηματικών, με τα περιεχόμενά του και σύνδεσμο για δανεισμό στο Internet Archive.
- 4: Πανεπιστημιακό εγχειρίδιο του Ethan Bloch για λογική, μεθόδους απόδειξης, σύνολα, συναρτήσεις, σχέσεις και μαθηματική επαγωγή.
- 6: Μακροχρόνια έρευνα για το πώς μαθητές λύνουν προβλήματα συνδυαστικής, αιτιολογούν και φτάνουν στην απόδειξη (Springer, 2010).
- 8: Το βιβλίο του Yaglom για τις ισομετρίες του επιπέδου: παράλληλες μεταφορές, στροφές και ανακλάσεις, σε αγγλική μετάφραση του Allen Shields.
- 10: Άρθρο του Γιάννη Απλακίδη για τα Sangaku, τις ξύλινες πινακίδες με γεωμετρικά προβλήματα που κρεμούσαν σε ναούς της Ιαπωνίας.
- 11: Τρεις θετικοί ακέραιοι ως το 100 ικανοποιούν δύο γραμμικές εξισώσεις. Πόσο είναι το 1000x + 100y + z; Με αναλυτική λύση.
- 13: Η γεωμετρική λύση της εξίσωσης x² + 10x = 39 από τον αλ-Χουαρίζμι: ένα τετράγωνο, τέσσερα ορθογώνια και συμπλήρωση των γωνιών.
- 14: Το λήμμα για τους θετικούς ακεραίους με ab = cd και μια εφαρμογή του, από το άρθρο των Iurie Boreico και Roman Teleuca.
- 15: Οι επίσημες αναλογίες της σημαίας των ΗΠΑ για μήκος, λωρίδες, μπλε ορθογώνιο και αστέρια, με παράδειγμα και σύνδεσμο για υπολογιστή.
- 17: Ένα σχήμα με τέσσερις ίσες πλευρές και τέσσερις ορθές γωνίες που δεν είναι τετράγωνο, και ο υπολογισμός της γωνίας του.
- 18: Η Πρόταση 4 του πρώτου βιβλίου των Στοιχείων: εκφώνηση, απόδειξη με υπέρθεση και η σελίδα της στην έγχρωμη έκδοση του Byrne.
- 19: Κυρτό τετράπλευρο με δύο ζεύγη ίσων γωνιών ανάμεσα σε πλευρές και διαγώνιες: απόδειξη ότι δύο απέναντι γωνίες του είναι ίσες.
- 20: Σε οξυγώνιο τρίγωνο με γωνία 68° η διχοτόμος μιας γωνίας στο ορθόκεντρο είναι παράλληλη σε πλευρά. Σύγκριση των άλλων δύο γωνιών.
- 22: Τροχός διαμέτρου 4 cm κυλίεται στο εσωτερικό ορθογωνίου τριγώνου με πλευρές 30, 40 και 50 cm. Ποια διαδρομή κάνει το κέντρο του;
- 23: Οι καμπύλες των πολυωνύμων Legendre P₀ ως P₇ σε σχήμα από το βιβλίο του W. E. Byerly για τις σειρές Fourier (1893).
- 24: Η διαδραστική ψηφιακή μορφή των έξι πρώτων βιβλίων του Ευκλείδη με χρώματα, βασισμένη στην έκδοση του Oliver Byrne (1847).
