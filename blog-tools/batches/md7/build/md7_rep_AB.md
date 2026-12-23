# md7 report — group AB (posts 0–24)

Computations: /tmp/claude-0/s/436192197584/scratchpad/md7AB_solve.py (all problems), md7AB_komal.py (all KöMaL links). Every OLD below verified with content.count(OLD)==1.

## 2 — Διαγωνισμός μαθηματικών EISATOPON (wording: «των λύσεων»)
OLD:
```
ακριβώς το 14% των λύσεων ήταν επιτυχόντες στον πρώτο γύρο, ακριβώς το 25% των λύσεων του δεύτερου γύρου προκρίθηκαν στον τρίτο γύρο και ακριβώς το 8% των λύσεων του τρίτου γύρου κέρδισαν.
```
NEW:
```
ακριβώς το 14% των διαγωνιζομένων ήταν επιτυχόντες στον πρώτο γύρο, ακριβώς το 25% των διαγωνιζομένων του δεύτερου γύρου προκρίθηκαν στον τρίτο γύρο και ακριβώς το 8% των διαγωνιζομένων του τρίτου γύρου κέρδισαν.
```
Evidence: «των λύσεων» does not make sense. The question itself says «αριθμός διαγωνιζόμενων», and the same puzzle in b163/2355671834284423368 says «το $14\%$ των μαθητών ήταν επιτυχόντες στον πρώτο γύρο». Python: the smallest N with 0.14N, 0.25·0.14N and 0.08·0.25·0.14N all integers is N=5000 (700 → 175 → 14 winners). The post is a DUP anyway (see below), so this edit applies only if it is kept.

## 5 — Μονοπάτι μυρμηγκιού (name of the ant)
OLD:
```
Ο Trump, το μυρμήγκι ακολουθεί
```
NEW:
```
Η Ελεονώρα, το μυρμήγκι, ακολουθεί
```
Evidence: official paper https://exetermathclub.com/papers/emcc24all.pdf (EMC2, January 27, 2024, Speed Test #6): "6. Eleanor the ant takes a path from (0, 0) to (20, 24), traveling either one unit right or one unit up each second. ... If the sum of all the x-coordinates she records is 271, compute the sum of all the y-coordinates." and "Solution. The answer is 719." Python: the 45 points have x+y = 0..44, total 990, so the y-sum is 990−271 = 719. A 271 x-sum is possible: the range is 210..710. The source «Exeter Math Club Competition 2024» is correct.

## 18 — Πρωινή βόλτα (missing «με», contest name)
OLD:
```
περπάτησε $(s+2)$ km/h
```
NEW:
```
περπάτησε με $(s+2)$ km/h
```
Evidence: grammar. The first day reads «περπάτησε με $s$ km/h».

OLD:
```
AIME 2024</span>
```
NEW:
```
AIME I 2024, Πρόβλημα 1</span>
```
Evidence: WebSearch found 2024 AIME I Problem 1 (live.poshenloh.com/past-contests/aime/2024I/problem/1; HuggingFace aime_2024 datasets): "Every morning Aya goes for a 9-kilometer-long walk and stops at a coffee shop afterwards ... s+2 ... 2 hours and 24 minutes ... answer 204". The AoPS wiki returned 403 to curl/WebFetch. Sympy: s=5/2, t=24, so at s+1/2 the walk takes 9/3·60+24 = 204 minutes. The statement matches the original. (Optional cosmetic fix: there is a double space in «της γειτονιάς της.  Μια».)

## RELINK 3
https://www.komal.hu/feladat?a=honap&amp;h=20212&amp;t=fiz&amp;l=en -> https://www.komal.hu/feladat?a=honap&amp;h=202112&amp;t=fiz&amp;l=en

## RELINK 19
https://www.komal.hu/feladat?a=honap&amp;h=20182&amp;t=fiz&amp;l=en -> https://www.komal.hu/feladat?a=honap&amp;h=201812&amp;t=fiz&amp;l=en

## RELINK 21
https://www.komal.hu/feladat?a=honap&amp;h=20172&amp;t=fiz&amp;l=en -> https://www.komal.hu/feladat?a=honap&amp;h=201712&amp;t=fiz&amp;l=en

## RELINK 22
https://www.komal.hu/feladat?a=honap&amp;h=20162&amp;t=fiz&amp;l=en -> https://www.komal.hu/feladat?a=honap&amp;h=201612&amp;t=fiz&amp;l=en

## RELINK 23
https://www.komal.hu/feladat?a=honap&amp;h=20152&amp;t=fiz&amp;l=en -> https://www.komal.hu/feladat?a=honap&amp;h=201512&amp;t=fiz&amp;l=en

## RELINK 24
https://www.komal.hu/feladat?a=honap&amp;h=20142&amp;t=fiz&amp;l=en -> https://www.komal.hu/feladat?a=honap&amp;h=201412&amp;t=fiz&amp;l=en

Evidence (KöMaL, all six posts): every post has the same typo in its December «Problems in Physics» link, h=YYYY2 instead of h=YYYY12. The bad URL returns 200 but is an empty shell page (12488 bytes, 0 problem links). Each NEW URL gives 200 text/html with the heading "Problems in Physics, December <year>" and 12–16 problem links. md7AB_komal.py checked all other links (18–19 per post). All return 200 with problems listed, and every post links to the correct school year (Sep YYYY – May YYYY+1). #21 also has a correct "Problems in Informatics" link for March 2018.

## RELINK 16
http://www.hms.gr/sites/default/files/subsites/competitions/2024/DIORGANOSH_6TH%20PYTAGORA_%202024.pdf -> https://hms.gr/6%ce%bf%cf%82-%ce%b4%ce%b9%ce%b1%ce%b3%cf%89%ce%bd%ce%b9%cf%83%ce%bc%cf%8c%cf%82-%ce%bc%ce%b1%ce%b8%ce%b7%ce%bc%ce%b1%cf%84%ce%b9%ce%ba%cf%8e%ce%bd-%ce%b9%ce%ba%ce%b1%ce%bd%ce%bf%cf%84%ce%ae%cf%84/

Evidence: the old PDF returns 404 (it redirects to https://hms.gr/sites/... → 404). The PDF is not on the new site. Searching hms.gr/wp-json/wp/v2/media for "DIORGANOSH" returned nothing, and "PYTAGORA"/"PYTHAGORA" returned only 2019–2023 and 2025–2026 files. Guessed wp-content/uploads/2023/07–2024/03 paths all returned 404. Wayback returned 429 (rate limited). The NEW URL is ΕΜΕ's own announcement page for this contest: 200 text/html, title «6ος Διαγωνισμός Μαθηματικών Ικανοτήτων ΠΥΘΑΓΟΡΑΣ. Σάββατο 9-3-2024 (Ηλεκτρονικά) Πληροφορίες, Εξεταστικά κέντρα». Its text matches the post: «Ο διαγωνισμός θα πραγματοποιηθεί όπως και το 2023, ηλεκτρονικά, εξ αποστάσεως», «Β΄ τάξη Δημοτικού έως και την Γ΄ Γυμνασίου», «8 Μαρτίου 2024». That page itself still links to the dead PDF. Python: 9/3/2024 = Saturday. The other link in the post, https://pythagoras.hms.gr/hms_view/kentra.php, returns 200. The poster image's footer URL http://www.hms.gr/pythagoras/index.html returns 404, but it is inside the image and needs no action.

## IMG 0
```
Senior Mathematical Challenge, 1999

Νωρίτερα φέτος, ο Λευκός Λαγός μου είπε: «Προχθές η Αλίκη ήταν ακόμη δεκατριών ετών, αλλά τα δέκατα έκτα γενέθλιά της θα είναι του χρόνου.»

Ποια μέρα του χρόνου έχει γενέθλια η Αλίκη;
```
Answer: Στις 31 Δεκεμβρίου (ο Λαγός μίλησε την 1η Ιανουαρίου: στις 30/12 ήταν 13, στις 31/12 έγινε 14, φέτος θα γίνει 15 και του χρόνου 16). Python brute force over every statement date and birthday gives the single solution ((1,1),(12,31)).

## IMG 6
```
Junior Mathematical Challenge, 2004

Η γιαγιά παίρνει την εβδομαδιαία σύνταξή της την Πέμπτη και ξοδεύει το ένα τρίτο της την ίδια μέρα. Την Παρασκευή ξοδεύει το ένα τέταρτο από όσα της απέμειναν.

Τι κλάσμα της αρχικής σύνταξης της μένει για τη μεγάλη της έξοδο το Σάββατο;
```
Answer: \(\frac{1}{2}\) (python: \(1-\frac13-\frac14\cdot\frac23=\frac12\)).

## IMG 13
```
Senior Mathematical Challenge, 1998

Σε μια τάξη τριάντα μαθητών, οι είκοσι δύο είναι δεξιόχειρες και υπάρχουν δεκατέσσερα κορίτσια.

Ποιος είναι ο μικρότερος δυνατός αριθμός κοριτσιών που είναι δεξιόχειρες;
```
Answer: \(6\) (\(22+14-30=6\)).

## IMG 17
```
Έστω τα σύνολα
\[A=\{x\in\mathbb{N}: x=3k+2,\ k\in\mathbb{N},\ k\le 668\}\]
\[B=\{x\in\mathbb{N}: x=5k+1,\ k\in\mathbb{N},\ k\le 668\}\]
\[C=\{x\in\mathbb{N}: x\in A \text{ και } x\in B\}\]
Πόσα στοιχεία έχει το σύνολο \(C\);
```
Answer: \(134\) (C contains the numbers \(x\equiv 11 \pmod{15}\) from 11 to 2006. Python gives 134 whether \(\mathbb{N}\) starts at 0 or at 1.) Note: the image has Greek «και» inside its math. The transcription moves it into \text{} only because of the strict IMG format. If math must contain no Greek text at all, split the line as «\(x\in A\) και \(x\in B\)».

## IMG 20
```
Να βρεθεί ο θετικός ακέραιος \(n\) για τον οποίο
\[\left\lfloor \sqrt{2}+\sqrt[3]{\frac{3}{2}}+\dots+\sqrt[n+1]{\frac{n+1}{n}} \right\rfloor = 2024,\]
όπου \(\lfloor\cdot\rfloor\) είναι το ακέραιο μέρος.
```
Answer: \(n=2024\). mpmath, 30 digits: the sum for n=2024 is 2024.87004…, for n=2023 it is 2023.87004…. Scanning n=1..2099 gives the single solution 2024. Each term exceeds 1, and the total excess stays below 1. (The image shows only the equation, so the words «Να βρεθεί…» are an assumed question.)

## DUP 2 b163/2355671834284423368
md7#2 «Διαγωνισμός μαθηματικών EISATOPON» is the same puzzle (three rounds, 14% / 25% / 8%, smallest number of contestants and winners) as b163 post 2355671834284423368 «Μαθηματικός διαγωνισμός». The b163 post has already been reviewed and rewritten (new-content.json: «Μαθηματικός διαγωνισμός: Ο μικρότερος αριθμός διαγωνιζομένων», with a hint and an answer checker). md7#2 also has garbled wording («των λύσεων»). It presents the puzzle as a real «διαγωνισμός μαθηματικών EISATOPON» with a coloured logo, which is misleading because no such contest exists.
KEEP b163/2355671834284423368, DELETE md7#2.

## UNVERIFIED
- 7, 9, 12 «Διαγωνισμός Καγκουρό 2019, Γ ΓΥΜΝΑΣΙΟΥ» and 11 «Καγκουρό 2019, Γ ΛΥΚΕΙΟΥ»: I could not confirm the year or level. WebSearch for the pulley problem found nothing, and I found no official Kangaroo 2019 paper online. The mathematics is self-consistent and was solved from the figures:
  - 7: exact L-tromino tiling count of the 12-cell floor = 2 (Β). The program also confirms the post's example: the 3×2 rectangle has 2 tilings.
  - 9: the 8 cubes and 12 pipes form a cube graph, which is bipartite. After 1000 moves the reachable set is {A, Λ and two unlabeled cubes}, so the answer is only Λ (Ε).
  - 11: P down 24 → middle pulley up 12 → lower pulley (Q) up 6 cm (Δ).
  - 12: hidden digits 12[2][0]1 + [4][5]744 + 29338 = 87283, so the digits are 0,2,4,5 (Β). Python found a unique solution.
- 0, 6, 13: the UKMT years (SMC 1999, JMC 2004, SMC 1998) are printed in the images and were not checked against UKMT papers. The answers were computed.
- 1 (17 consecutive integers summing to 2023 → smallest 111), 4 (25%), 8 (5:4, Δ), 10 (Άρης and Θησέας, Α), 15 (xy=0 → two intersecting lines, Α) give no contest source. All were solved with python (see md7AB_solve.py). The images in 1, 4, 5, 8, 10, 15 and 18 are decorative. The 15 image is a Taylor-polynomial sketch of sin x and has nothing to do with the question.

## TITLE 0: Problem of the Week: Τα γενέθλια της Αλίκης και ο Λευκός Λαγός
## TITLE 1: 17 διαδοχικοί θετικοί ακέραιοι με άθροισμα 2023: Ποιος είναι ο μικρότερος;
## TITLE 4: «Χτίζω, χτίζεις, χτίζει»: Τι ποσοστό των επισκεπτών άρεσε το πρώτο μέρος;
## TITLE 6: Problem of the Week: Η σύνταξη της γιαγιάς και η μεγάλη έξοδος του Σαββάτου
## TITLE 7: 🏅 Καγκουρό 2019: Με πόσους τρόπους στρώνεται το πάτωμα με πλακάκια σχήματος L;
## TITLE 8: 🏅 Δύο κεριά που καίγονται σε 6 και 8 ώρες: Ποιος είναι ο λόγος των αρχικών υψών;
## TITLE 9: 🏅 Καγκουρό 2019: Πού μπορεί να βρεθεί το μυρμήγκι μετά από 1000 μετακινήσεις;
## TITLE 11: 🏅 Καγκουρό 2019: Τρεις τροχαλίες – πόσο ανεβαίνει το άκρο Q;
## TITLE 13: Problem of the Week: Πόσα κορίτσια τουλάχιστον είναι δεξιόχειρες;
## TITLE 15: 🏅 Διαγωνισμοί: Ποια είναι η γραφική παράσταση της (x+y)² = x² + xy + y²;
## TITLE 17: 🏅 Διαγωνισμοί: Πόσοι αριθμοί είναι ταυτόχρονα της μορφής 3k+2 και 5k+1;
## TITLE 18: 🏅 AIME 2024: Η πρωινή βόλτα της Άννας και ο χρόνος στο καφέ
## TITLE 20: Προετοιμασία για Ολυμπιάδα: Ακέραιο μέρος αθροίσματος ριζών ίσο με 2024

## DESC
- 0: Πρόβλημα της εβδομάδας από το Senior Mathematical Challenge 1999: ποια μέρα έχει γενέθλια η Αλίκη, σύμφωνα με τα λόγια του Λευκού Λαγού;
- 1: Ο Βενέτης γράφει 17 διαδοχικούς θετικούς ακέραιους με άθροισμα 2023. Ζητείται ο μικρότερος από αυτούς.
- 2: Διαγωνισμός τριών γύρων με ποσοστά επιτυχίας 14%, 25% και 8%: ποιος είναι ο ελάχιστος αριθμός διαγωνιζομένων και πόσοι νικητές;
- 3: Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2021/2022 (Σεπτέμβριος–Μάιος).
- 4: Από ερωτηματολόγιο σε έκθεση δύο τμημάτων, με γνωστά ποσοστά προτιμήσεων, βρίσκουμε τι ποσοστό των επισκεπτών άρεσε το πρώτο μέρος.
- 5: Μυρμήγκι πηγαίνει από το (0,0) στο (20,24) με βήματα δεξιά ή πάνω. Αν οι τετμημένες έχουν άθροισμα 271, ποιο είναι το άθροισμα των τεταγμένων;
- 6: Πρόβλημα της εβδομάδας από το Junior Mathematical Challenge 2004: τι μέρος της σύνταξης μένει στη γιαγιά για το Σάββατο;
- 7: Πρόβλημα Καγκουρό: με πόσους διαφορετικούς τρόπους καλύπτεται ένα πάτωμα με πλακάκια σχήματος L;
- 8: Δύο κεριά λιώνουν σε 6 και 8 ώρες και μετά από 3 ώρες έχουν ίδιο ύψος. Ζητείται ο λόγος των αρχικών υψών τους.
- 9: Μυρμήγκι κινείται μέσα από σωλήνες ανάμεσα σε 8 κύβους. Σε ποιον κύβο μπορεί να βρίσκεται μετά από 1000 μετακινήσεις;
- 10: Γρίφος λογικής με τον Άρη, τον Ηρακλή και τον Θησέα: ποιος φοράει χλαμύδα σήμερα, αφού ο Ηρακλής δεν φοράει;
- 11: Σύστημα τριών τροχαλιών με κατακόρυφα σχοινιά: αν τραβήξουμε το άκρο P 24 cm προς τα κάτω, πόσο ανεβαίνει το άκρο Q;
- 12: Τρεις πενταψήφιοι αριθμοί σε επικαλυπτόμενα χαρτιά έχουν άθροισμα 87283. Ποια είναι τα τέσσερα σκεπασμένα ψηφία;
- 13: Πρόβλημα της εβδομάδας από το Senior Mathematical Challenge 1998: ελάχιστος αριθμός δεξιόχειρων κοριτσιών σε τάξη 30 μαθητών.
- 14: Φυλλάδιο του Παραρτήματος Αχαΐας της ΕΜΕ με την ύλη της Α΄ Γυμνασίου, για την προετοιμασία των μαθητών της Β΄ Γυμνασίου στον «Θαλή».
- 15: Ερώτηση πολλαπλής επιλογής: ποια είναι η σωστή περιγραφή της γραφικής παράστασης της εξίσωσης (x+y)² = x² + xy + y²;
- 16: Ανακοίνωση για τον 6ο Διαγωνισμό Μαθηματικών Ικανοτήτων «ΠΥΘΑΓΟΡΑΣ» της ΕΜΕ, Σάββατο 9-3-2024, για μαθητές Β΄ Δημοτικού έως Γ΄ Γυμνασίου.
- 17: Δίνονται δύο σύνολα αριθμών της μορφής 3k+2 και 5k+1 με k ≤ 668. Πόσα στοιχεία έχει η τομή τους;
- 18: Πρόβλημα από το AIME 2024: η Άννα περπατά 9 km με δύο ταχύτητες. Πόσο θα κρατήσει η βόλτα με ταχύτητα s+1/2;
- 19: Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2018/2019 (Σεπτέμβριος–Μάιος).
- 20: Άσκηση προετοιμασίας για Ολυμπιάδα: για ποιο n το ακέραιο μέρος του αθροίσματος ριζών √2 + ∛(3/2) + … ισούται με 2024;
- 21: Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών, Φυσικής και Πληροφορικής του περιοδικού KöMaL για τη σχολική χρονιά 2017/2018.
- 22: Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2016/2017 (Σεπτέμβριος–Μάιος).
- 23: Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2015/2016 (Σεπτέμβριος–Μάιος).
- 24: Σύνδεσμοι προς τα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2014/2015 (Σεπτέμβριος–Μάιος).

## Notes
- 14: The title «Β΄ Γυμνασίου» and the body «ύλη της Α΄ Γυμνασίου» are consistent. The linked emepatras.gr PDF returns 200 application/pdf (35 pages) and starts «Διαγωνισμός "Ο ΘΑΛΗΣ" για τους μαθητές της Β Γυμνασίου … η εξεταστέα ύλη είναι κυρίως η ύλη της Α΄ Γυμνασίου». The post's text is copied from this PDF.
- KöMaL posts 3, 19, 21–24: no duplicates in this batch or in other batches (grep for "KöMaL Contest from Year" / komal.hu "a=honap" outside md7 found nothing). Each year appears once.
- No AI artifacts, broken LaTeX or Latin letters mixed into Greek words were found in 0–24 (regex scan). No author names in titles.
- Duplicate greps on the key numbers and phrases of every problem post (2023/17, (20,24)/271, χλαμύδα, 87283, μελισσοκόμος, 668, Aya/9 χιλιόμετρα, Granny, Πυθαγόρας 2024, emepatras) found only the #2/b163 duplicate.
