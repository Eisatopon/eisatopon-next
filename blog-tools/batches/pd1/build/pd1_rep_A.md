# pd1 group A: posts 0–16

## 3 — χαμένο τετράγωνο
OLD:
```
Η ταυτότητα του Cassini εξηγεί γιατί εμφανίζεται ακριβώς μία μονάδα διαφοράς:
```
NEW:
```
Το ορθογώνιο \(13\times5\) έχει εμβαδόν \(65\), μία μονάδα περισσότερη από το διπλάσιο των τεσσάρων κομματιών (\(2\cdot32=64=8^2\)). Αυτή η διαφορά είναι ειδική περίπτωση της ταυτότητας του Cassini:
```
Evidence: Computation: 5·13=65, 2·32=64=8². The post gave 5·13−8²=1 without saying what 8² has to do with this triangle (pieces 12+5+7+8=32, outlines 32 and 33, sum 65).


## 4 — 64 = 65
OLD:
```
Το απόλυτο εμβαδόν του κενού παραμένει ίσο με 1, ενώ το συνολικό εμβαδόν αυξάνεται.
```
NEW:
```
Σε αυτά τα παραδείγματα το εμβαδόν του κενού παραμένει ίσο με 1, ενώ το συνολικό εμβαδόν αυξάνεται. (Στις ενδιάμεσες τριάδες, όπως \(8\cdot21-13^2=-1\), τα κομμάτια αλληλεπικαλύπτονται αντί να αφήνουν κενό.)
```
Evidence: Python: 13·34−21²=1, 34·89−55²=1, 89·233−144²=1, 8·21−13²=−1; «απόλυτο» was only explained by the sign (−1)^n.


## 5 — Κέρας του Γαβριήλ
OLD:
```
από την καμπύλη \(y=\frac{1}{x}\), για \(x\geq1\), γύρω από τον άξονα \(x\). Το γλυπτό
```
NEW:
```
από την καμπύλη y = 1/x, για x ≥ 1, γύρω από τον άξονα x. Το γλυπτό
```
Evidence: Raw LaTeX inside an alt attribute.

OLD:
```
το νέο στερεό θα έχει πεπερασμένο ή άπειρο όγκο; Και τι θα συμβαίνει με το εμβαδόν της επιφάνειάς του;</p>
```
NEW:
```
το νέο στερεό θα έχει πεπερασμένο ή άπειρο όγκο; Και τι θα συμβαίνει με το εμβαδόν της επιφάνειάς του;</p>
<p style="color: #263238; font-family: Arial, sans-serif; font-size: 17px;"><strong>Απάντηση:</strong> Και τα δύο είναι πεπερασμένα. Ο όγκος είναι \(\pi\int_1^{+\infty}\frac{dx}{x^4}=\frac{\pi}{3}\). Για το εμβαδόν, επειδή \(|y'|=\frac{2}{x^3}\leq2\), έχουμε \(E\leq2\pi\sqrt5\int_1^{+\infty}\frac{dx}{x^2}=2\pi\sqrt5\).</p>
```
Evidence: The question had no answer. mpmath: V=1.0471975511965977462 = π/3; E=7.612151856493244308 < 2π√5 = 14.049629462081452786.


## 6 — σοκολάτα
OLD:
```
Μπορείτε να εντοπίσετε το μυστικό της αναδιάταξης;</p>
```
NEW:
```
Μπορείτε να εντοπίσετε το μυστικό της αναδιάταξης;</p>
<h3>Η εξήγηση</h3>
<p>Η πλάκα έχει \(5\times5=25\) κομμάτια. Αν αφαιρέσουμε ένα, μένει σοκολάτα για 24. Με πραγματικά κομμάτια, λοιπόν, η νέα πλάκα θα είχε ύψος \(\frac{24}{5}=4{,}8\) σειρές αντί για 5: θα ήταν χαμηλότερη κατά το ένα πέμπτο μιας σειράς, δηλαδή κατά 4%.</p>
<p>Το κινούμενο σχέδιο κρύβει αυτή τη διαφορά. Όσο τα δύο λοξά κομμένα κομμάτια μετακινούνται, ψηλώνουν λίγο κατά μήκος της τομής. Στην παρακάτω χρωματισμένη εκδοχή, η σοκολάτα που προστίθεται φαίνεται ως καφέ λωρίδα κατά μήκος της λοξής τομής, και το εμβαδόν της είναι όσο ένα κομμάτι.</p>
<div style="text-align: center;"><img alt="Το ίδιο κινούμενο σχέδιο με χρωματισμένα κομμάτια: μια λοξή καφέ λωρίδα εμφανίζεται κατά μήκος της τομής" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjpTmC2QCBMi6226KJHsntCByUGSAyvudo6mQNU4wpUhGctiIrNUm6Whip7AbtbhFsAaHVA-SoIBAsr2LkHDWmM8HvUn-946zx7hBUMgkYi8uvQJT-kdiL7vYO7br5854l_MybggZ1-qFfx_qf1_HyLJDMTSTlC1QV8_eyDYXN4D1OE5XGD98m-LIRWDWIk/s1600/nieskonczona%20czekolada.gif" style="height: auto; max-width: 100%;" /></div>
```
Evidence: No explanation in the post. All 29 frames of the GIF measured (pixel count of brown): the total brown area is 277371 px in frame 6 and 288261 px in frame 18, i.e. +10890 ≈ one cell (11079 px); the lone 3-column piece grows from 63099 px (frame 6) to 68625 px (frame 11); the final bar has exactly the same outline as the first (rows 294–954). 24/5=4.8, 1−24/25=1/25=4%. The coloured GIF (29 frames viewed) is the second image of pd5#17 (222810120717604919); it lives on blogger.googleusercontent.com.


## 7 — πατάτα
OLD:
```
η συνολική μάζα μεταβάλλεται κατά το ίδιο ποσοστό.</p>
```
NEW:
```
η συνολική μάζα μεταβάλλεται κατά το ίδιο ποσοστό.</p>
<h2>Η λύση</h2>
<p>Στην αρχή η στερεή ύλη είναι το 1% των 100 κιλών, δηλαδή 1 κιλό, και αυτή δεν αλλάζει. Στο τέλος αποτελεί το 2% του νέου βάρους \(B\), άρα</p>
<p style="text-align: center;">\[0{,}02\cdot B=1\quad\Rightarrow\quad B=50.\]</p>
<p>Οι πατάτες ζυγίζουν τώρα <strong>50 κιλά</strong>: έφυγαν 50 κιλά νερό. Για να διπλασιαστεί το ποσοστό της στερεής ύλης, από 1% σε 2%, πρέπει το συνολικό βάρος να πέσει στο μισό.</p>
```
Evidence: The post gave no answer. Python: 1/(2/100)=50. Wikipedia «Potato paradox» gives the same result (50).


## 8 — ακτογραμμή
OLD:
```
της διαφοράς Αλάσκας–Καναδά του 1903.--&gt;"
```
NEW:
```
της διαφοράς Αλάσκας–Καναδά του 1903."
```
Evidence: Residue «--&gt;» of an HTML comment in the alt attribute.

OLD:
```
Η ίδια δυσκολία εμφανίστηκε με εντυπωσιακό τρόπο στη
```
NEW:
```
Μια συγγενική δυσκολία εμφανίστηκε στη
```
Evidence: The Alaska dispute was about where a line parallel to the coast runs, not about its measured length (https://en.wikipedia.org/wiki/Alaska_boundary_dispute; award «issued on 20 October 1903»).


## 9 — Tristram Shandy
OLD:
```
Το παράδοξο συνδέεται με τον Bertrand Russell και χρησιμοποιείται ως κλασικό παράδειγμα των ιδιομορφιών της άπειρης απαρίθμησης.
```
NEW:
```
Ο Tristram Shandy είναι ο ήρωας του ομώνυμου μυθιστορήματος του Laurence Sterne: χρειάστηκε δύο χρόνια για να γράψει την ιστορία των δύο πρώτων ημερών της ζωής του. Ο Russell διατύπωσε το παράδοξο στο βιβλίο <em>The Principles of Mathematics</em> (1903), §340.
```
Evidence: Russell, Principles, https://people.umass.edu/klement/pom/pom.html : «Tristram Shandy, as we know, took two years writing the history of the first two days of his life … if he had lived for ever, and not wearied of his task … no part of his biography would have remained unwritten … may be called for convenience the Tristram Shandy». §340 «The paradox of Tristram Shandy» in the contents (fair-use.org). Sterne: Wikipedia «Paradoxes of set theory».


## 10 — 0,999…
OLD:
```
Με αυτή μπορούμε να υπολογίσουμε ακόμη και τη συνολική απόσταση που θα διανύσει η μπάλα
μετά από άπειρες θεωρητικά αναπηδήσεις.
</p>
```
NEW:
```
Με αυτή μπορούμε να υπολογίσουμε ακόμη και τη συνολική απόσταση που θα διανύσει η μπάλα
μετά από άπειρες θεωρητικά αναπηδήσεις. Μετά την πρώτη πτώση, κάθε ύψος διανύεται δύο φορές, μία προς τα πάνω και μία προς τα κάτω:
</p>
<div style="text-align:center;">
\[
h+2\cdot\frac{0{,}6h}{1-0{,}6}=h+3h=4h.
\]
</div>
```
Evidence: Post announced the distance but did not give it. Python: 1+2·(3/5)/(1−3/5)=4.


## 11 — Yablo
OLD:
```
Το παράδοξο του Yablo προτάθηκε ως ένα εντυπωσιακό παράδειγμα ότι
```
NEW:
```
Ο φιλόσοφος Stephen Yablo δημοσίευσε το παράδοξο το 1985 και το παρουσίασε ξανά το 1993, σε σύντομο άρθρο με τίτλο <em>Paradox Without Self-Reference</em> («Παράδοξο χωρίς αυτοαναφορά»). Το πρότεινε ως παράδειγμα ότι
```
Evidence: The post never said who Yablo is. https://en.wikipedia.org/wiki/Yablo%27s_paradox : «published by Stephen Yablo in 1985 … Truth and Reflection … Paradox Without Self-Reference, Analysis 53 (4), 1993, 251–252».

OLD:
```
ένα πιο έμμεσο είδος αυτοαναφοράς;</strong></p>
```
NEW:
```
ένα πιο έμμεσο είδος αυτοαναφοράς;</strong> Ο Yablo υποστηρίζει ότι το παράδοξο δεν είναι κυκλικό, ενώ ο Graham Priest το αμφισβήτησε το 1997.</p>
```
Evidence: Same page: «Yablo claims that his paradox is "not in any way circular". However, Graham Priest disputes this» (Analysis 57, 1997).


## 12 — σπείρα του Ulam
OLD:
```
με τους διαδοχικούς ακεραίους, εμφανίζεται μια ιδιαίτερα εντυπωσιακή
διαγώνιος:
```
NEW:
```
με τους διαδοχικούς ακεραίους, εμφανίζεται μια ιδιαίτερα εντυπωσιακή
διαγώνιος. Πάνω της βρίσκονται, εναλλάξ από τη μία και από την άλλη μεριά του κέντρου, οι αριθμοί:
```
Evidence: Computed spiral with 41 at the centre: 41(0,0), 43(1,1), 47(−1,−1), 53(2,2), 61(−2,−2), 71(3,3), 83(−3,−3), 97(4,4): the listed order is not the order along the diagonal. https://en.wikipedia.org/wiki/Ulam_spiral : «starting from 1523 southwest of the origin, decreasing to 41 at the origin, and increasing to 1601 northeast».


## 13 — Russell
OLD:
```
που απαιτείται για να
ανήκει κάποιος στο \(R\).
```
NEW:
```
που απαιτείται για να
ανήκει ένα σύνολο στο \(R\).
```
Evidence: Wording: members of R are sets, not persons.


## 14 — σύμπαν χωρίς παρατηρητή
OLD:
```
Μια πρόσφατη προσέγγιση προτείνει κάτι ακόμη πιο παράξενο:
```
NEW:
```
Μια προσέγγιση που παρουσίασαν στις αρχές του 2025 οι Daniel Harlow, Mykhaylo Usatyuk και Ying Zhao, από το MIT, προτείνει κάτι ακόμη πιο παράξενο:
```
Evidence: Quanta article (fetched): «She and two colleagues — Daniel Harlow and Mykhaylo Usatyuk … When you consider a classical observer inside a closed universe, all the complexity of the world returns, Zhao and her collaborators showed. The MIT team’s paper came out at the beginning of 2025».


## 15 — βέλος του Ζήνωνα
OLD:
```
στάθηκε στην ίδια δυσκολία: δεν αρκεί να πούμε ότι το βέλος είναι σε διαφορετικό σημείο σε διαφορετικές στιγμές. Παραμένει το παράξενο ερώτημα του πώς προκύπτει η κίνηση από μια συλλογή στιγμών, σε καθεμία από τις οποίες το σώμα απλώς <em>βρίσκεται κάπου</em>.
```
NEW:
```
πρότεινε μια απάντηση. Δέχεται ότι μέσα σε μία στιγμή δεν υπάρχει κίνηση, αλλά αυτό δεν είναι πρόβλημα: κίνηση σημαίνει απλώς ότι το σώμα <em>βρίσκεται</em> σε διαφορετικές θέσεις σε διαφορετικές στιγμές και σε ενδιάμεσες θέσεις στις ενδιάμεσες στιγμές. Το λάθος θα ήταν να συμπεράνουμε ότι, επειδή δεν αλλάζει τίποτα μέσα στη στιγμή, το βέλος έχει την ίδια θέση σε όλες τις στιγμές.
```
Evidence: The post attributed to Russell the opposite of his view. Russell, Principles (https://people.umass.edu/klement/pom/pom.html): «Motion is the occupation, by one entity, of a continuous series of places at a continuous series of times»; «The only point where Zeno probably erred was in inferring … that, because there is no change, therefore the world must be in the same state at one time as at another». https://en.wikipedia.org/wiki/Zeno%27s_paradoxes : «at-at theory of motion … all that is required for motion is that the arrow be at one point at one time, at another point another time».


## DUP 5 pd2#10
KEEP pd1#5 (858090376405535225) / DELETE pd2#10 (5900324299146803007). Same integrals, much shorter; its «δεν μπορεί να βαφτεί» without the caveat about thickness. No comments.

## DUP 5 pd3#9
KEEP pd1#5 (858090376405535225) / DELETE pd3#9 (2830299505843851019). Same volume and area computation, nothing of its own, only «≈1» instead of a proof for the area. No comments.

## DUP 5 pd3#29
KEEP pd1#5 (858090376405535225) / DELETE pd3#29 (5777041810513490693). Same content, and one wrong sentence («ο όγκος … εκθετικά μικρότερος»: the slices shrink like 1/x², not exponentially). No comments.

## DUP 5 pd4#14
KEEP pd1#5 (858090376405535225) / DELETE pd4#14 (617634611831026525). Two-sentence definition and a picture with the same integrals. No comments.

## DUP 5 pd5#2
KEEP pd1#5 (858090376405535225) / DELETE pd5#2 (2813711001088274232). A bare English picture with the same integrals (in it A = 2π∫dx/x is written as an equality, which is wrong: A is larger). No comments.

## DUP 5 pd4#12
KEEP pd1#5 (858090376405535225) / DELETE pd4#12 (1583322625433043581). English text images with exactly the same calculation. No comments.

## DUP 6 pd5#17
KEEP pd1#6 (3407044362983365636) / DELETE pd5#17 (222810120717604919). The same 5×5 chocolate GIF in low resolution with a short, clumsy explanation; its coloured GIF is taken over in the edit of #6. If the deletion of the post were to remove the image from Google's servers, re-upload it first. No comments.

## DUP 6 pd5#47
KEEP pd1#6 (3407044362983365636) / DELETE pd5#47 (4461509255267193244). The same GIF (hot-linked from tumblr) with one question and no answer. No comments.

## DUP 7 pd4#28
KEEP pd1#7 (8387228223772250581) / DELETE pd4#28 (5608232420340159481). Same potatoes, 100 kg, 99% → 98%, states 50 kg without explaining it. No comments.

## DUP 11 pd3#4
KEEP pd1#11 (1596747286311034692) / DELETE pd3#4 (7198822399608980304). Same content, shorter, and its argument for the second case is muddled («και η δεύτερη ψευδής»); the name and the year 1993 are now in #11. No comments.

## DUP 11 pd3#35
KEEP pd1#11 (1596747286311034692) / DELETE pd3#35 (5390255130687105754). Same content in a few lines. No comments.

## DUP 13 pd2#38
KEEP pd1#13 (7925380618637554547) / DELETE pd2#38 (6761593655257402768). Same argument, shorter and with logical slips («C∈C δεν ισχύει … παρόλο που πληροί το κριτήριο»). No comments.

## DUP 13 pd3#48
KEEP pd1#13 (7925380618637554547) / DELETE pd3#48 (937728752344866276). Same argument in words only, links to x.com/i/grok, title «συντριβή του ανθρώπινου νου». No comments.

## DUP 13 pd4#17
KEEP pd1#13 (7925380618637554547) / DELETE pd4#17 (1013392213768732401). A bare English picture with the barber sentence, which #13 contains. No comments.

## DUP 13 pd3#10
KEEP pd1#13 (7925380618637554547) / DELETE pd3#10 (4659429343504062551). Barber + the set of all sets + ZF: everything is in #13. No comments.

## DUP pd4#18 pd5#1
KEEP pd5#1 (1662899029412459942) / DELETE pd4#18 (9113697970361354398). The same English blackboard picture (geometric series proof of 0.999… = 1) twice; pd5#1 has the complete version. The proof itself is also the main content of pd1#10 (9135802222996647863), so pd5#1 can go too if bare pictures are not wanted.

## IMG 4: 04_00.jpg (hero picture)
The pieces do not form the 64 = 65 dissection: they have stair-shaped edges, the squares are not 8×8 and 13×5, and the pieces of the two figures are not congruent. The two diagrams below (04_01, 04_02) are correct: use 04_01 as the first picture, or draw a new one: square 8×8 cut at height 3 into two right triangles 8×3 and two trapezoids with parallel sides 3 and 5 and height 5, next to the rectangle 13×5.

## IMG 9: 09_00.jpg
The fourth card says «1769 — ημέρα 4 = έτος 5». It must be «ημέρα 4 = έτος 4». The other three cards are right (1766 = 1, 1767 = 2, 1768 = 3).

## IMG 11: 11_00.jpg
Wrong indices: S₃ says «For all k > 4» (right: k > 3), S₄ says «k > 5» (right: k > 4), S₅ has no statement of its own (right: k > 5), S₆ «k > 6» is right. Also garbage lines «never to S1, S2, S3, S3» and «never to S1, S2, S». Show S₁: k > 1, S₂: k > 2, S₃: k > 3, S₄: k > 4, S₅: k > 5, …

## IMG 12: 12_00.jpg
Not an Ulam spiral. The highlighted points are not the primes: some highlighted points are horizontal neighbours far from the centre, although neighbours in the spiral have different parity and only 2 and 3 are neighbouring primes; almost all lines run in one direction only; the drawn path is a set of nested, partly open rectangles. Replace with a computed spiral (1 in the centre, primes coloured, e.g. 101×101), and optionally a small numbered one (7×7).

## IMG 8: 08_00.jpg (secondary)
(a) The small graph shows L(ε) against ε as a straight line with «κλίση = 1−D»: this holds only on logarithmic axes (log L against log ε), which are not labelled so. (b) The map legend «Russian claim (1824) / British claim (1826) / U.S. claim (1867)» has a line around the whole of Alaska; the dispute was about the Panhandle strip (Wikipedia «Alaska boundary dispute»). The formula L(ε) ≈ Cε^{1−D} is right.

## IMG 10: 10_00.jpg (secondary)
The bouncing ball is labelled 1; 0,9; 0,9²; 0,9³ but the drawn heights fall much faster, and the text uses 60%. The bar 0,9 | 0,09 | 0,009 is not to scale (0,9 takes about 67% of the length). Labels 1; 0,6; 0,6²; 0,6³ would match the text.

## TITLE 0: Παράδοξο του Ellsberg: Γιατί προτιμάμε τις γνωστές πιθανότητες από τις άγνωστες;
## TITLE 1: Πώς μοιράζονται 59 διαμάντια σε 1/2, 1/4, 1/6, 1/20 και 1/60; Το δανεικό διαμάντι
## TITLE 2: Παράδοξο της Αλαμπάμα: Περισσότερες έδρες στη Βουλή, μία λιγότερη για την πολιτεία
## TITLE 3: Παράδοξο του Curry: Πού χάνεται το ένα τετράγωνο στο τρίγωνο 13×5;
## TITLE 4: Πώς μια σκακιέρα 8×8 γίνεται ορθογώνιο 5×13; Το παράδοξο 64 = 65 και οι Fibonacci
## TITLE 5: Κέρας του Γαβριήλ: Γιατί έχει πεπερασμένο όγκο αλλά άπειρη επιφάνεια;
## TITLE 6: Η σοκολάτα 5×5 που δεν τελειώνει: Από πού βγαίνει το επιπλέον κομμάτι;
## TITLE 7: Παράδοξο της πατάτας: 100 κιλά με 99% νερό, πόσο ζυγίζουν όταν γίνει 98%;
## TITLE 8: Παράδοξο της ακτογραμμής: Γιατί το μήκος μιας ακτής εξαρτάται από τον χάρακα
## TITLE 9: Παράδοξο του Tristram Shandy: Ένας χρόνος γράψιμο για κάθε ημέρα της ζωής του
## TITLE 10: Γιατί 0,999… = 1; Η απάντηση με το άθροισμα μιας γεωμετρικής σειράς
## TITLE 11: Παράδοξο του Yablo: Άπειρες προτάσεις που λένε «όλες οι επόμενες είναι ψευδείς»
## TITLE 12: Σπείρα του Ulam: Γιατί οι πρώτοι αριθμοί σχηματίζουν διαγώνιες γραμμές;
## TITLE 13: Παράδοξο του Russell: Το σύνολο των συνόλων που δεν περιέχουν τον εαυτό τους
## TITLE 14: Κβαντική κοσμολογία: Γιατί ένα κλειστό σύμπαν χωρίς παρατηρητή έχει μία μόνο κατάσταση;
## TITLE 15: Παράδοξο του βέλους του Ζήνωνα: Αν κάθε στιγμή είναι ακίνητο, πότε κινείται;
## TITLE 16: Γιατί ένα σφιχτό βραστό αυγό σηκώνεται όρθιο όταν περιστρέφεται γρήγορα;

## UNVERIFIED
- #1: the source of the story (59 diamonds, uncle George, Buffy, Egbert …) was not found; the arithmetic is right. The post names no source. (Wikipedia «17-animal inheritance puzzle» read, no such version.)
- #0: Wapner, «Unexpected Expectations» (2012) cited as a source: the book was not opened. The Ellsberg reference (QJE 75(4), 643–669, 1961) agrees with Wikipedia.

## NOTES
- #0: no error. Interactive <style>/<script> widget works on its own ids: do not strip it. The inequality argument (p < 1/2 and p > 1/2) is right. Wikipedia adds that Keynes published a version in 1921.
- #1: all products, 59/60, lcm = 60, 30/59 and the bar widths (50.847, 25.424, 16.949, 5.085, 1.695 %) recomputed: right. The picture shows one woman and four men as heirs, the text has two nieces (secondary).
- #2: 1880, Seaton, 299/300, 8/7 and the table (4.286, 4.286, 1.429; 4.714, 4.714, 1.571) confirmed (Wikipedia «Apportionment paradox»). No edit.
- #3: Missing_Square_Animation.gif has 33 frames and Missing_square_edit.gif 16; both animate and are correct. 1953/Curry/Gardner/16th century and Matsuyama confirmed (Wikipedia «Missing square puzzle»).
- #4: 1868 Schlömilch, 1879 Schlegel, Carroll, Loyd confirmed (Wikipedia «Chessboard paradox»).
- #7: the same problem with 100 kg potatoes is also in b52 (4417365026000660553, 4 comments, with hint and answer) and b187 (2752576556774677001, «Αρειανές πατάτες», no comments). #7 has its own explanation now, so I keep it; b187 has the same problem and the same hint as b52 and could be deleted.
- #8: 987 / 1214 km, D = 1.25 and D = 1.00 for a straight-looking frontier, «a characteristic of a frontier» confirmed (Wikipedia; text of Mandelbrot 1967). Another post on the subject, g17 (7601176856044239917), has a different text: keep both.
- #12: 1963, Stein, Wells, Los Alamos (MANIAC II), 40 primes for n = 0…39, 1681 = 41² confirmed. Still open today: MathWorld «Bouniakowsky Conjecture» (updated Dec 2026): «No polynomial with integer coefficients and degree greater than 1 is known to take infinitely many prime values». No edit needed.
- #13: keep also pd1#31 (history: Cantor, Frege 1902), pd1#49 (biography), pd3#7 (own examples ℤ, ∅, B = {B}), pd6#15 (2 comments). pd2#30 and pd3#43 are close to #13, but they add ZFC/Hilbert/Gödel; their sentences on Gödel are wrong as they stand (pd2#30: «κάθε συνεπές μαθηματικό σύστημα έχει … προτάσεις που δεν μπορούν να αποδειχθούν»; pd3#43: «αναγκαίες αναποτελεσματικότητες») and must be corrected by their group, or the posts deleted.
- #5 cluster, keep: pd2#39 (wedding cake, π³/6), pd5#41 (own dimensional remark), pd5#32 (K. Dortsios file, GeoGebra), pd3#38 (GeoGebra), pd3#34 (paper), pd4#19 (Spanish video, Mates Mike, alive), th2#47 (own theorem).
- #3/#4 cluster, keep: pd4#43 (Hooper), pd5#14 (4 missing squares), pd4#46 (joke), pd5#31 (own text, comment). pd5#48 is a bare French applet screenshot of 64 = 65; g88 (1626867424613059661) is a one-line 64 = 65 with a comment: keep.
- #15: the only post devoted to the arrow; the others treat Achilles, dichotomy, stadium or all of them.
- #16: Moffatt (Cambridge) and Shimomura (Keio, Yokohama), Nature 416, 385–386 (2002) confirmed (OpenAlex record of doi 10.1038/416385a: «Department of Physics, Keio University, Hiyoshi, Yokohama»; cam.ac.uk). Video ojCBjsCIGPQ alive («Spinning Egg», channel Lumsmore). No edit.
- #5, #7: the Wikimedia images GabrielHorn.png and Potatoes-5799 answered 429 (rate limit) to the script; the first redirects to an existing file. Not dead links.
- Emoji in <h3> headings inside the text (#8, #10–#16) were left.

## DESC
- 0: Το πείραμα του Ellsberg με δύο δοχεία από 100 μπάλες δείχνει ότι προτιμάμε τις γνωστές πιθανότητες, με τρόπο που καμία μοναδική πιθανότητα p δεν εξηγεί.
- 1: Πέντε κληρονόμοι μοιράζονται 59 διαμάντια αφού δανειστούν ένα εξηκοστό· το άθροισμα των κλασμάτων, 59/60, εξηγεί πού βρίσκεται η πλάνη.
- 2: Μετά την απογραφή του 1880 η Αλαμπάμα θα έπαιρνε 8 έδρες σε Βουλή 299 εδρών αλλά 7 σε Βουλή 300. Η μέθοδος Hamilton και ένα αριθμητικό παράδειγμα.
- 3: Τα ίδια τέσσερα κομμάτια σχηματίζουν δύο «τρίγωνα» 13×5, το ένα με κενό τετράγωνο. Η εξήγηση με τις κλίσεις 3/8 και 2/5 και τους αριθμούς Fibonacci.
- 4: Τέσσερα κομμάτια ενός τετραγώνου 8×8 φαίνεται να γεμίζουν ορθογώνιο 5×13. Το κρυμμένο παραλληλόγραμμο, η ταυτότητα του Cassini και η ιστορία του γρίφου.
- 5: Η περιστροφή της y = 1/x για x ≥ 1 δίνει στερεό με όγκο π και άπειρη επιφάνεια. Οι υπολογισμοί με ολοκληρώματα και το ζήτημα της μπογιάς.
- 6: Ένα κινούμενο σχέδιο κόβει και ξανασυνθέτει πλάκα σοκολάτας και περισσεύει πάντα ένα κομμάτι. Πού κρύβεται η σοκολάτα που προστίθεται.
- 7: Πατάτες 100 κιλών έχουν 99% νερό και μετά την εξάτμιση 98%. Πόσο ζυγίζουν τώρα; Το γνωστό πρόβλημα ποσοστών με τη λύση του.
- 8: Όσο μικρότερος ο χάρακας, τόσο μεγαλύτερο το μήκος μιας ακτής: οι μετρήσεις του Richardson, ο εκθέτης D και η φρακταλική διάσταση του Mandelbrot.
- 9: Αν κάποιος χρειάζεται έναν χρόνο για να περιγράψει μία ημέρα και ζει για πάντα, μένει κάποια ημέρα άγραφη; Το παράδοξο που διατύπωσε ο Bertrand Russell.
- 10: Τι είναι η γεωμετρική σειρά, πότε συγκλίνει και γιατί το 0,999… ισούται ακριβώς με 1, με παραδείγματα από μια μπάλα που αναπηδά και μια ποσότητα που μειώνεται.
- 11: Άπειρες προτάσεις, καθεμία λέει ότι όλες οι επόμενες είναι ψευδείς. Γιατί δεν μπορούν να πάρουν τιμές αλήθειας χωρίς αντίφαση, ενώ καμία δεν μιλά για τον εαυτό της.
- 12: Γράφουμε τους ακεραίους σε τετράγωνη σπείρα και οι πρώτοι πυκνώνουν σε διαγωνίους. Η σχέση με τα τετραγωνικά πολυώνυμα και το n² + n + 41 του Euler.
- 13: Το σύνολο R όλων των συνόλων που δεν περιέχουν τον εαυτό τους οδηγεί σε αντίφαση, είτε ανήκει στον εαυτό του είτε όχι. Η αναλογία με τον κουρέα.
- 14: Υπολογισμοί για κλειστά σύμπαντα δίνουν χώρο Hilbert μίας διάστασης. Μια πρόταση του 2025 επαναφέρει την πολυπλοκότητα βάζοντας μέσα έναν παρατηρητή.
- 15: Σε κάθε στιγμή το βέλος καταλαμβάνει μία μόνο θέση· πότε λοιπόν κινείται; Η απάντηση του Russell και η στιγμιαία ταχύτητα ως όριο.
- 16: Ένα σφιχτό αυγό που περιστρέφεται γρήγορα σηκώνεται όρθιο. Η εξήγηση των Moffatt και Shimomura (2002) με την τριβή και γιατί δεν συμβαίνει στο ωμό.
