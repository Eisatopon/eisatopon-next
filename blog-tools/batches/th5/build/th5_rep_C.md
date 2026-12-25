# th5 group C — posts 34–49

## 34 — Binet
OLD:
```
<div style="text-align: justify;">Click on  the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(\varphi=\frac{1+\sqrt5}{2}\approx1{,}618\) η χρυσή τομή και \(F_0=0,\ F_1=1,\ F_k=F_{k-1}+F_{k-2}\) για \(k\ge2\) η ακολουθία Fibonacci. Τότε για κάθε \(n\ge0\) ισχύει\[F_n=\frac{1}{\sqrt5}\left(\varphi^n-(-\varphi)^{-n}\right).\]</div><div style="text-align: justify;">Ο δεύτερος όρος μικραίνει γρήγορα, οπότε ο \(F_n\) είναι ο πλησιέστερος ακέραιος στον \(\frac{\varphi^n}{\sqrt5}\). Για παράδειγμα \(\frac{\varphi^{10}}{\sqrt5}\approx55{,}004\) και \(F_{10}=55\).</div><div style="text-align: justify;">Στην εικόνα δέκα τετράγωνα με πλευρές 1, 1, 2, 3, 5, 8, 13, 21, 34 και 55 σχηματίζουν ορθογώνιο \(55\times89\). Ο λόγος κάθε πλευράς προς την προηγούμενη τείνει στο \(\varphi\).</div><div style="text-align: justify;">Επειδή ένα μίλι είναι περίπου 1,609 χιλιόμετρα, κοντά στο \(\varphi\), οι αριθμοί Fibonacci μετατρέπουν πρόχειρα τα μίλια: τα \(72=55+13+3+1\) μίλια είναι περίπου \(89+21+5+2=117\) χιλιόμετρα (ακριβέστερα 115,9).</div><div style="text-align: justify;">Ο Binet δημοσίευσε τον τύπο το 1843, αλλά τον γνώριζαν ήδη από τον 18ο αιώνα ο Daniel Bernoulli, ο Euler και ο de Moivre.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/Binet/TotDBinet.pdf: «F_n = (1/√5)(φ^n − (−φ)^(−n))» for n ≥ 0, F0=0, F1=1; «The first 10 nonzero terms … spiral of adjoining squares»; «ratio … tends to φ»; «M = 1 + 3 + 13 + 55 … gives 2 + 5 + 21 + 89 = 117km (the actual figure is nearer to 116)»; «published by … Binet in 1843 but was known, in the 18th century, to Daniel Bernoulli, Leonhard Euler and Abraham de Moivre». Computed: formula gives 0,1,1,2,3,5,8,13,21,34,55 for n=0..10; φ^10/√5 = 55.0036361232; 72·1.609344 = 115.87.

OLD:
```
alt="THEOREM OF THE DAY: Binet’s Formula"
```
NEW:
```
alt="Σπείρα τετραγώνων με πλευρές τους αριθμούς Fibonacci, από το 1 έως το 55"
```
Evidence: image th5i/34_00.jpg viewed; the title in the alt text is replaced by a description.

## 35 — Bailey
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Ορισμοί.</b> Λατινικό τετράγωνο τάξης \(n\) είναι ένας πίνακας \(n\times n\) με \(n\) σύμβολα, όπου κάθε σύμβολο εμφανίζεται μία φορά σε κάθε γραμμή και σε κάθε στήλη. Λέγεται σχεδόν πλήρες (quasi-complete) αν δύο οποιαδήποτε σύμβολα είναι γειτονικά ακριβώς δύο φορές οριζόντια και ακριβώς δύο φορές κατακόρυφα.</div><div style="text-align: justify;">Μια διάταξη \((a_1,\ldots,a_n)\) όλων των στοιχείων μιας πεπερασμένης ομάδας \(G\) λέγεται terrace αν στα διαδοχικά «πηλίκα» \(a_i^{-1}a_{i+1}\) κάθε ζεύγος \(\{x,x^{-1}\}\) με \(x\ne x^{-1}\) εμφανίζεται δύο φορές και κάθε \(x\ne1\) με \(x=x^{-1}\) μία φορά.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(a\) και \(b\) δύο διατάξεις των στοιχείων της \(G\). Ο πίνακας με στοιχεία \(a_ib_j\) είναι σχεδόν πλήρες λατινικό τετράγωνο αν και μόνο αν οι \(a^{-1}=(a_1^{-1},\ldots,a_n^{-1})\) και \(b\) είναι terraces της \(G\).</div><div style="text-align: justify;">Το χρωματιστό τετράγωνο \(8\times8\) της εικόνας είναι σχεδόν πλήρες: καθένα από τα 28 ζεύγη χρωμάτων γειτονεύει δύο φορές οριζόντια και δύο κατακόρυφα. Τα χρώματα παριστάνουν τις οκτώ συμμετρίες του τετραγώνου· δεξιά φαίνονται δύο παραδείγματα σύνθεσης συμμετριών.</div><div style="text-align: justify;">Τέτοιοι πίνακες χρησιμοποιούνται στον σχεδιασμό πειραμάτων, π.χ. με ψεκασμούς σε γειτονικά αγροτεμάχια. Η Rosemary A. Bailey δημοσίευσε το αποτέλεσμα το 1984.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Statistics/Bailey/TotDBailey.pdf: «the Cayley table L(a, b) is a quasi-complete Latin square if and only if a^−1 and b are terraces for G»; «R.A. Bailey, in a classic 1984 paper». Exact definition of terrace: Ollis survey DS10v3 (combinatorics.org DS10), 2-sequencing: «if h ≠ h^−1 then |{i : d_i ∈ {h, h^−1}}| = 2» (the PDF's «represented twice» is loose for elements with h² = 1) and Theorem 27. Brute force over all orderings of Z4, Z5, Z6, S3: rows quasi-complete ⇔ terrace, no exception. Colours of the picture read by script: Latin square 8×8, each of the 28 pairs of colours adjacent exactly 2 times horizontally and 2 times vertically; 40 ordered pairs occur once and 8 twice, so it is not complete.

OLD:
```
alt="THEOREM OF THE DAY: Bailey’s Theorem on Latin Squares"
```
NEW:
```
alt="Λατινικό τετράγωνο 8×8 με οκτώ χρώματα και δύο παραδείγματα πολλαπλασιασμού στη διεδρική ομάδα του τετραγώνου"
```
Evidence: image th5i/35_00.jpg viewed; the title in the alt text is replaced by a description.

## 36 — Mersenne
OLD:
```
αν και ο 2 p − 1 είναι πρώτος.
```
NEW:
```
αν και ο $2^p-1$ είναι πρώτος. Συνήθως «πρώτος του Mersenne» λέγεται ο ίδιος ο αριθμός $2^p-1$· εδώ δίνουμε το όνομα στον εκθέτη $p$.
```
Evidence: Broken formula (lost exponent). Usual definition, OEIS A000043: «primes p such that 2^p - 1 is prime. Then 2^p - 1 is called a Mersenne prime» (https://oeis.org/A000043).

OLD:
```
Μετά από την προηγούμενη συζήτηση είναι σαφές ότι ο πρώτος $p$
```
NEW:
```
Από τα θεωρήματα του Ευκλείδη και του Euler για τους άρτιους τέλειους αριθμούς προκύπτει ότι ο πρώτος $p$
```
Evidence: There is no «previous discussion» in the post. Wikipedia raw «Mersenne prime»: «Euclid proved that if 2^p − 1 is prime, then 2^(p − 1)(2^p − 1) is a perfect number. In the 18th century, Leonhard Euler proved that, conversely, all even perfect numbers have this form».

OLD:
```
Επομένως, το τελευταίο ερώτημα διατυπώνεται ισοδύναμα ως εξής:
```
NEW:
```
Επομένως, το ερώτημα αν υπάρχουν άπειροι άρτιοι τέλειοι αριθμοί διατυπώνεται ισοδύναμα ως εξής:
```
Evidence: No «last question» exists in the post; the equivalence is the one-to-one correspondence stated just before.

OLD:
```
Μέχρι σήμερα έχουν βρεθεί όλοι οι Mersenne πρώτοι μέχρι και τον πρώτο 30402457. Δηλαδή, έχει βρεθεί ποιοί από τους πρώτους μέχρι τον συγκεκριμένο πρώτο είναι Mersenne-πρώτοι και ποιοί δεν είναι Mersenne-πρώτοι.
```
NEW:
```
Το ερώτημα παραμένει ανοιχτό· εικάζεται ότι η απάντηση είναι ναι. Μέχρι σήμερα (Δεκέμβριος 2026) έχουν ελεγχθεί και επαληθευτεί όλοι οι πρώτοι εκθέτες μέχρι και τον $82589933$. Δηλαδή, γνωρίζουμε ποιοι από αυτούς είναι Mersenne-πρώτοι και ποιοι δεν είναι.
```
Evidence: https://www.mersenne.org/report_milestones/ (25/12/2026): «All exponents below 84 535 393 have been tested and verified». mersenne.org news 2026-Sep-04: «M(82589933) is the 51st Mersenne Prime». MathWorld MersennePrime: «It has been conjectured that there exist an infinite number of Mersenne primes». OEIS A000043: «believed (but unproved) that this sequence is infinite».

OLD:
```
Το πλήθος των Mersenne-πρώτων μέχρι και τον $30402457$ είναι σαράντα τρία. Μετά από αυτόν τον πρώτο είναι γνωστοί άλλοι πέντε Mersenne-πρώτοι, οι
```
NEW:
```
Το πλήθος των Mersenne-πρώτων μέχρι και τον $82589933$ είναι πενήντα ένα. Οι εννέα μεγαλύτεροι γνωστοί Mersenne-πρώτοι είναι οι
```
Evidence: Count in the OEIS A000043 list by script: 82589933 is term 51. With 136279841 (GIMPS, Oct 2024) 52 are known: https://www.mersenne.org/primes/ «52 * 2^136279841−1, 41 024 320 digits, 2024 Oct 12, Luke Durant». Web search 25/12/2026: no confirmed 53rd.

OLD:
```
$32582657, 37156667, 42643801, 43112609, 57885161$.
```
NEW:
```
$32582657,\ 37156667,\ 42643801,$<br />$43112609,\ 57885161,\ 74207281,$<br />$77232917,\ 82589933,\ 136279841$.
```
Evidence: Same list (OEIS A000043, mersenne.org/primes); three short lines fit a 390 px screen.

OLD:
```
Δηλαδή, γνωρίζουμε συνολικά σαράντα οκτώ Mersenne-πρώτους.
```
NEW:
```
Δηλαδή, γνωρίζουμε συνολικά πενήντα δύο Mersenne-πρώτους. Ο τελευταίος βρέθηκε τον Οκτώβριο του 2024 από το πρόγραμμα GIMPS και ο $2^{136279841}-1$, με 41.024.320 ψηφία, είναι ο μεγαλύτερος πρώτος που γνωρίζουμε.
```
Evidence: Wikipedia raw «Largest known prime number»: «as of December 2026 is 2^136,279,841 − 1, a number that has 41,024,320 digits … found on October 12, 2024». Digits recomputed: 41024320.

OLD:
```
απέδειξε το $1867$ ότι ο πρώτος $67$
```
NEW:
```
απέδειξε το $1876$ ότι ο πρώτος $67$
```
Evidence: Wikipedia raw «Mersenne prime»: «Lucas had shown another error in Mersenne's list in 1876 by demonstrating that M67 was composite without finding a factor». Haworth, Mersenne Numbers (1987): «67 … 1876 … Lucas».

OLD:
```
μετά από πολλά χρόνια πράξεων.
```
NEW:
```
αφιερώνοντας, όπως είπε ο ίδιος, τις Κυριακές τριών χρόνων.
```
Evidence: Wikipedia raw «Mersenne prime»: «He later said that the result had taken him "three years of Sundays" to find». Product 193707721·761838257287 = 2^67−1 = 147573952589676412927 checked.

OLD:
```
Tέλος, τo $1984$, μετά από $32$ ώρες εργασίας ενός supercomputer, βρέθηκε συγκεκριμένη παραγοντοποίηση του $2^{251} − 1$.
```
NEW:
```
Τέλος, το $1984$, μετά από $32$ ώρες εργασίας ενός υπερυπολογιστή Cray στα εργαστήρια Sandia, βρέθηκε η πλήρης παραγοντοποίηση του $2^{251} − 1$, που έχει πέντε πρώτους παράγοντες.
```
Evidence: Latin letters in «Tέλος, τo». Haworth 1987 (centaur.reading.ac.uk/4571): «cracked … M251 in 1984»; Web search result: «The number was factored in February of this year at Sandia on a Cray computer in 32 hours, a world record». Factors checked by script: 503·54217·178230287214063289511·61676882198695257501367·12070396178249893039969681 = 2^251−1, all prime (503 and 54217 are the two small ones).

OLD:
```
alt="Υπάρχουν άπειροι Mersenne-πρώτοι;"
```
NEW:
```
alt="Ο Marin Mersenne και ο τύπος 2^p − 1"
```
Evidence: image th5i/36_00.jpg viewed; the title in the alt text is replaced by a description.

## 37 — Erdős–Wilson
OLD:
```
Click on the image.
```
NEW:
```
<div style="text-align: justify;">Σε έναν σωστό χρωματισμό ακμών, ακμές με κοινή κορυφή έχουν διαφορετικά χρώματα. Αν \(\Delta\) είναι ο μέγιστος βαθμός του γραφήματος, χρειάζονται τουλάχιστον \(\Delta\) χρώματα, και ο Vizing απέδειξε το 1964 ότι για απλά γραφήματα αρκούν πάντα \(\Delta+1\).</div><div style="text-align: justify;"><b>Θεώρημα.</b> Σχεδόν όλα τα γραφήματα χρωματίζονται στις ακμές με \(\Delta\) χρώματα: το ποσοστό τους ανάμεσα στα γραφήματα με \(n\) κορυφές τείνει στο 1 όταν \(n\to\infty\).</div><div style="text-align: justify;">Η εικόνα δείχνει, σωστά χρωματισμένα, τα 21 συνεκτικά γραφήματα με πέντε κορυφές. Μαύρες είναι οι κορυφές μέγιστου βαθμού. Μόνο τέσσερα από τα 21 χρειάζονται \(\Delta+1\) χρώματα, ανάμεσά τους το πεντάγωνο (3 χρώματα) και το πλήρες γράφημα \(K_5\) (5 χρώματα).</div><div style="text-align: justify;">Ένα γράφημα που χρειάζεται \(\Delta+1\) χρώματα έχει τουλάχιστον τρεις κορυφές μέγιστου βαθμού. Οι Erdős και Wilson έδειξαν ότι σχεδόν όλα τα γραφήματα έχουν μόνο μία, και από εκεί προκύπτει το θεώρημα, που δημοσιεύτηκε το 1977.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/ErdosWilson/TotDErdosWilson.pdf: «Almost all graphs have edge-chromatic number equal to their maximum degree»; Vizing 1964; class two graphs have at least three vertices of maximum degree; «All the twenty-one connected graphs on five vertices are shown». Wikipedia raw «Vizing's theorem»: «Erdős & Wilson (1977) showed that almost all graphs are of class one … p(n) approaches one». Computed with networkx: 21 connected graphs on 5 vertices, 10 with a single vertex of maximum degree, exactly 4 of class two (degrees 22222, 23333, 33444, 44444); among the 143 connected graphs with ≤ 6 vertices 8 are of class two, as in the PDF.

OLD:
```
alt="THEOREM OF THE DAY: A Theorem of Erdos and Wilson on Edge Colouring"
```
NEW:
```
alt="Τα 21 συνεκτικά γραφήματα με πέντε κορυφές σε σπείρα, με σωστά χρωματισμένες ακμές"
```
Evidence: image th5i/37_00.jpg viewed; the title in the alt text is replaced by a description.

## 38 — Sokal
OLD:
```
Click on the image.
```
NEW:
```
<div style="text-align: justify;">Το χρωματικό πολυώνυμο \(P(G,z)\) ενός γραφήματος \(G\) δίνει, για κάθε φυσικό \(z=k\), με πόσους τρόπους χρωματίζονται οι κορυφές με το πολύ \(k\) χρώματα ώστε γειτονικές κορυφές να έχουν διαφορετικό χρώμα.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Οι ρίζες των χρωματικών πολυωνύμων όλων των γραφημάτων αποτελούν πυκνό υποσύνολο του μιγαδικού επιπέδου: κάθε κύκλος, όσο μικρός κι αν είναι, περικλείει τέτοια ρίζα.</div><div style="text-align: justify;">Για τον κύκλο με 4 κορυφές, το \(\Theta_{(2,2)}\) της εικόνας, είναι\[P(z)=z^4-4z^3+6z^2-3z,\]με ρίζες \(0,\ 1\) και \(\frac32\pm\frac{\sqrt3}{2}i\). Είναι \(P(3)=18\). Δεξιά στην εικόνα απαριθμούνται οι 6 χρωματισμοί που αρχίζουν με κόκκινο αριστερά (ο τελευταίος είναι κομμένος)· με τα τρία χρώματα γίνονται \(6\cdot3=18\).</div><div style="text-align: justify;">Στο φόντο φαίνονται ρίζες για τα γραφήματα \(\Theta_{(r,s)}\), που αποτελούνται από \(s\) διαδρομές μήκους \(r\) με κοινά άκρα. Αυτά μόνα τους αρκούν για όλο το επίπεδο, με πιθανή εξαίρεση τον δίσκο \(|z-1|\lt1\). Το θεώρημα απέδειξε ο Alan Sokal το 2000.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/MathPhysics/Sokal/TotDSokal.pdf: «The roots of chromatic polynomials of graphs, taken together, are dense in the whole complex plane (… except for a unit disc around z = 1, it is enough to take … Θ(r,s), which consist of s paths of length r joining two end vertices)»; «The background image is a plot of the zeros of P(Θ(i,20−i), z) for i = 2,…,12»; «proof … in 2000 by Alan Sokal». arXiv cond-mat/0012369 (2000/12/19): «dense in the whole complex plane with the possible exception of the disc |q−1| < 1». Computed with sympy: P(Θ(2,2)) = z⁴−4z³+6z²−3z, zeros 0, 1, 3/2 ± i√3/2, P(3) = 18.

OLD:
```
alt="THEOREM OF THE DAY: Sokal’s Theorem on Chromatic Roots"
```
NEW:
```
alt="Ρίζες χρωματικών πολυωνύμων στο μιγαδικό επίπεδο και οι χρωματισμοί ενός κύκλου με 4 κορυφές"
```
Evidence: image th5i/38_00.jpg viewed; the title in the alt text is replaced by a description.

## 39 — Lagrange interpolation
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(n\ge2\) σημεία \((x_1,y_1),\ldots,(x_n,y_n)\) με διαφορετικές ανά δύο τετμημένες. Υπάρχει ακριβώς ένα πολυώνυμο \(p\) βαθμού το πολύ \(n-1\) που η γραφική του παράσταση περνά από όλα:\[p(x)=\sum_{i=1}^{n}y_i\prod_{j\ne i}\frac{x-x_j}{x_i-x_j}.\]</div><div style="text-align: justify;">Ο τύπος λειτουργεί επειδή το γινόμενο με δείκτη \(i\) είναι 1 στο \(x_i\) και 0 στα υπόλοιπα \(x_j\).</div><div style="text-align: justify;">Στην εικόνα τα σημεία είναι \((-4,4),\ (-2,1),\) \((0,3),\ (1,0),\) \((4,-1)\) και η μαύρη καμπύλη έχει εξίσωση\[\begin{aligned}y=\;&\tfrac{29}{320}x^4+\tfrac{59}{960}x^3\\&-\tfrac{247}{160}x^2-\tfrac{193}{120}x+3.\end{aligned}\]</div><div style="text-align: justify;">Η κίτρινη καμπύλη είναι ένα από τα γινόμενα του τύπου, αυτό για το σημείο \((0,3)\):\[\frac{(x+4)(x+2)(x-1)(x-4)}{32}.\]Γίνεται 1 στο 0 και μηδενίζεται στα \(-4,-2,1,4\).</div><div style="text-align: justify;">Τον τύπο έδωσε ο Edward Waring το 1779 και ανεξάρτητα ο Lagrange το 1795.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Lagrange/TotDLagrange.pdf: formula p(x) = Σ y_i Π (x−x_j)/(x_i−x_j); curve «y = 29/320 x⁴ + 59/960 x³ − 247/160 x² − 193/120 x + 3»; «Edward Waring extracted this formula in 1779 … Independently, Lagrange did likewise in 1795». Sympy: the interpolating polynomial of the 5 points is 29x⁴/320 + 59x³/960 − 247x²/160 − 193x/120 + 3, values 4, 1, 3, 0, −1 at −4, −2, 0, 1, 4; minimum −6.74 at x ≈ 2.92 as in the picture. The PDF says «degree n−1»; exact is «at most n−1» (three collinear points). Upper curve: zeros −4, −2, 1, 4, value 1 at 0, minimum −2.21 at 2.87 = (x+4)(x+2)(x−1)(x−4)/32.

OLD:
```
alt="THEOREM OF THE DAY: The Lagrange Interpolation Formula"
```
NEW:
```
alt="Πολυώνυμο τετάρτου βαθμού που περνά από πέντε σημεία και, πάνω, ένα από τα πολυώνυμα βάσης του Lagrange"
```
Evidence: image th5i/39_00.jpg viewed; the title in the alt text is replaced by a description.

## 40 — Νικόμαχος
OLD:
```
του $n$ου <span>
```
NEW:
```
του $n$-οστού <span>
```
Evidence: Glued suffix after the formula.

OLD:
```
θεώρημα του Νικομάχου.</a></div>
```
NEW:
```
θεώρημα του Νικομάχου.</a></div><div style="text-align: justify;">\[\begin{aligned}1^3+2^3+\cdots+n^3&=(1+2+\cdots+n)^2\\&=\left(\frac{n(n+1)}{2}\right)^2\end{aligned}\]</div><div style="text-align: justify;">Στην εικόνα κάθε κύβος με ακμή $k$ κόβεται σε $k$ πλάκες $k\times k$ πάχους 1. Οι πλάκες των πέντε κύβων στρώνουν ακριβώς ένα τετράγωνο με πλευρά $1+2+3+4+5=15$. Στους κύβους με άρτιο $k$ η μία πλάκα κόβεται στη μέση.</div><div style="text-align: justify;">Πράγματι, $1+8+27+64+125=225=15^2$.</div>
```
Evidence: Wikipedia raw «Squared triangular number»: «1³+2³+…+n³ = (1+2+…+n)²»; «The nth coloured region shows n squares of dimension n by n (the rectangle is 1 evenly divided square)». Computed: 1+8+27+64+125 = 225 = 15². In the picture the plates of 2³ and 4³ include two halves.

OLD:
```
alt="Το θεώρημα του Νικομάχου"
```
NEW:
```
alt="Πέντε κύβοι με ακμές 1 έως 5 κομμένοι σε πλάκες που στρώνουν τετράγωνο με πλευρά 15"
```
Evidence: image th5i/40_00.jpg viewed; the title in the alt text is replaced by a description.

## 41 — Polygonal numbers
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Οι \(s\)-γωνικοί αριθμοί, με \(s\ge3\), μετρούν κουκκίδες σε κανονικά \(s\)-γωνα που μεγαλώνουν. Δίνονται από τον τύπο\[P(k)=\frac{(s-2)(k^2-k)}{2}+k,\qquad k\ge0.\]Για \(s=3\) είναι οι τριγωνικοί 0, 1, 3, 6, 10, …, για \(s=4\) οι τετράγωνοι και για \(s=5\) οι πενταγωνικοί 0, 1, 5, 12, 22, 35, 51, 70, …</div><div style="text-align: justify;"><b>Θεώρημα.</b> Κάθε φυσικός αριθμός είναι άθροισμα \(s\) το πλήθος \(s\)-γωνικών αριθμών (επιτρέπεται και το 0). Δηλαδή αρκούν τρεις τριγωνικοί, τέσσερις τετράγωνοι, πέντε πενταγωνικοί και ούτω καθεξής.</div><div style="text-align: justify;">Παράδειγμα με πενταγωνικούς:\[375=247+70+35+22+1.\]Λιγότεροι από πέντε δεν αρκούν πάντα: \(9=5+1+1+1+1\).</div><div style="text-align: justify;">Η εικόνα δείχνει την κατασκευή των πενταγωνικών αριθμών: γύρω από το πεντάγωνο προστίθενται στρώσεις κουκκίδων. Οι αριθμοί 3, 4 και 5 λένε πόσες κουκκίδες μπαίνουν ανάμεσα στις διακεκομμένες ακτίνες στις επόμενες στρώσεις.</div><div style="text-align: justify;">Το θεώρημα διατύπωσε ο Fermat το 1638, χωρίς απόδειξη. Ο Lagrange απέδειξε την περίπτωση των τετραγώνων το 1770, ο Gauss των τριγωνικών το 1796 και ο Cauchy τη γενική στις αρχές του 19ου αιώνα.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/Eureka/TotDEureka.pdf: «For any integer m > 1, every nonnegative integer n is a sum of m + 2 polygonal numbers of order m + 2» (m = 1 belongs too: «The first case, m = 1, gives the triangular numbers»), P_m(k) = (m/2)(k²−k)+k, k ≥ 0; «375 is the sum 247 + 70 + 35 + 22 + 1 of five pentagonal numbers»; Fermat 1638, Lagrange 1770, Gauss 1796, Cauchy. Computed: pentagonal numbers 0,1,5,12,22,35,51,70; statement true for m = 1..8 and all n ≤ 3000; 9 needs five pentagonal numbers. Wikipedia raw «Fermat polygonal number theorem» gives Cauchy 1813, the PDF 1815, so no exact year is written. Picture: gnomons with 4 + 3j points, j = 1..5: 1+4+7+10+13+16+19 = 70.

OLD:
```
alt="THEOREM OF THE DAY: The Polygonal Number Theorem"
```
NEW:
```
alt="Κατασκευή των πενταγωνικών αριθμών με διαδοχικές στρώσεις κουκκίδων γύρω από ένα πεντάγωνο"
```
Evidence: image th5i/41_00.jpg viewed; the title in the alt text is replaced by a description.

## 42 — Gödel I
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(T\) μια συνεπής θεωρία που περιέχει τη στοιχειώδη αριθμητική και της οποίας τα αξιώματα μπορούν να απαριθμηθούν με αλγόριθμο. Τότε υπάρχει πρόταση στη γλώσσα της \(T\) που ούτε αποδεικνύεται ούτε διαψεύδεται μέσα στην \(T\).</div><div style="text-align: justify;">Επομένως, κάποια αληθής πρόταση για τους φυσικούς αριθμούς δεν έχει απόδειξη στην \(T\), όποια αξιώματα κι αν διαλέξουμε με αυτούς τους όρους.</div><div style="text-align: justify;">Οι κίτρινες λωρίδες της εικόνας είναι τύποι της αριθμητικής· η κάτω είναι μια μορφή της εικασίας του Goldbach. Ο Gödel αντιστοίχισε σε κάθε τύπο και σε κάθε απόδειξη έναν φυσικό αριθμό, και εκεί οδηγούν οι γραμμές στην πλήρη σελίδα.</div><div style="text-align: justify;">Η ροζ λωρίδα \(\forall x\,\neg P(x,y)\) είναι το κλειδί. Αν \(P(x,y)\) σημαίνει «ο \(x\) είναι αριθμός απόδειξης της πρότασης με αριθμό \(y\)», ο τύπος λέει ότι η πρόταση \(y\) δεν αποδεικνύεται. Ο Gödel κατασκεύασε έτσι μια πρόταση που δηλώνει για τον εαυτό της ότι δεν έχει απόδειξη. Αν η \(T\) είναι συνεπής, η πρόταση αυτή πράγματι δεν αποδεικνύεται, άρα είναι αληθής.</div><div style="text-align: justify;">Το θεώρημα δημοσιεύτηκε το 1931. Η διατύπωση που απαιτεί μόνο συνέπεια οφείλεται σε βελτίωση του J. Barkley Rosser (1936).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/Godel/TotDGodel.pdf: «There is no consistent and complete, recursively enumerable axiomatisation of number theory»; pink strip G(y): «for all x, P(x, y) is false», P(x,y) true iff x is the Gödel number of a proof of statement number y; Gödel number 3^84·5^34…23^35·29^66; announced 1931. Stanford Encyclopedia of Philosophy (goedel-incompleteness): «Accommodating an improvement due to J. Barkley Rosser in 1936 … Any consistent formal system F within which a certain amount of elementary arithmetic can be carried out is incomplete; i.e., there are statements of the language of F which can neither be proved nor disproved in F»; «if F is consistent, then G_F is not provable in F». Bottom strip of the picture: every x = 2k, k > 1, is a sum p + q of numbers that are not products (a form of the Goldbach conjecture).

OLD:
```
alt="THEOREM OF THE DAY: Godel’s First Incompleteness Theorem"
```
NEW:
```
alt="Λωρίδες με τύπους της αριθμητικής· η ροζ λωρίδα γράφει ότι για κάθε x δεν ισχύει P(x, y)"
```
Evidence: image th5i/42_00.jpg viewed; the title in the alt text is replaced by a description.

## 43 — Karp
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Κάλυψη κορυφών ενός γραφήματος είναι ένα σύνολο κορυφών που περιέχει τουλάχιστον ένα άκρο κάθε ακμής.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Το πρόβλημα «δίνεται γράφημα \(G\) και θετικός ακέραιος \(K\)· έχει το \(G\) κάλυψη με το πολύ \(K\) κορυφές;» είναι NP-πλήρες.</div><div style="text-align: justify;">Η εικόνα δείχνει πώς ανάγεται σε αυτό το πρόβλημα 3-SAT, που ήταν ήδη γνωστό ως NP-πλήρες (Cook, 1971). Εκεί ζητάμε τιμές αλήθειας ώστε κάθε τριάδα να περιέχει κάτι αληθές. Κάθε μεταβλητή \(x_i\) δίνει μια ακμή \(x_i\)–\(x_i^\prime\) (\(x_i^\prime\) είναι η άρνηση), κάθε τριάδα ένα τρίγωνο, και κάθε κορυφή τριγώνου ενώνεται με το αντίστοιχο γράμμα.</div><div style="text-align: justify;">Με 4 μεταβλητές και 4 τριάδες, κάλυψη με \(K=4+2\cdot4=12\) κορυφές υπάρχει ακριβώς όταν οι τριάδες ικανοποιούνται όλες μαζί. Η επιλογή της εικόνας (\(x_1,x_2,x_4\) αληθείς, \(x_3\) ψευδής) αφήνει ανικανοποίητη την τριάδα \((x_2^\prime,x_3,x_4^\prime)\): το κόκκινο τρίγωνο χρειάζεται και τις τρεις κορυφές του, άρα σύνολο 13. Με \(x_1\) ψευδή και \(x_3\) αληθή αρκούν 12.</div><div style="text-align: justify;">Ο Richard Karp το απέδειξε το 1972 μαζί με την NP-πληρότητα άλλων είκοσι προβλημάτων.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/VCNPC/TotDVCNPC.pdf: «Vertex Cover is NP-Complete»; problem definition; triangle for each clause, edge for each pair x_i, x_i′, 12 linking edges; «The target K value in our example is K = 12»; 3-SAT NP-complete (Cook, 1971); «A classic 1972 theorem of Richard Karp asserts the NP-completeness of Vertex Cover and no fewer than twenty other decision problems». Brute force on the graph of the picture: 20 vertices, 28 edges, minimum cover 12; with x1, x2, x3′, x4 as the chosen literal vertices the minimum is 13; x1 = F, x3 = T satisfies the four clauses for any x2, x4, and x1 = T, x2 = T, x3 = F, x4 = T does not (clause x2′, x3, x4′).

OLD:
```
alt="THEOREM OF THE DAY: Karp’s Theorem (Detail)"
```
NEW:
```
alt="Γράφημα με 20 κορυφές που μετατρέπει ένα πρόβλημα 3-SAT σε πρόβλημα κάλυψης κορυφών"
```
Evidence: image th5i/43_00.jpg viewed; the title in the alt text is replaced by a description.

## 44 — First isomorphism theorem
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(f:G\to H\) ομομορφισμός ομάδων με πυρήνα \(\ker f\) και εικόνα \(\operatorname{Im}f\). Τότε ο πυρήνας είναι κανονική υποομάδα της \(G\) και\[G/\ker f\;\cong\;\operatorname{Im}f.\]Ο ισομορφισμός στέλνει το σύμπλοκο \(g\ker f\) στο \(f(g)\).</div><div style="text-align: justify;">Το παράδειγμα της εικόνας είναι η πολλαπλασιαστική ομάδα \(\mathbb C^*\) των μη μηδενικών μιγαδικών αριθμών, με την απεικόνιση \(P\) που στέλνει τον αριθμό με μέτρο \(r\) και όρισμα \(\theta\) στο \(r^2\). Για παράδειγμα, κάθε αριθμός με μέτρο 1,5 πηγαίνει στο 2,25. Η \(P\) είναι ομομορφισμός, επειδή \((rs)^2=r^2s^2\).</div><div style="text-align: justify;">Ο πυρήνας αποτελείται από τους αριθμούς που πηγαίνουν στο 1, δηλαδή είναι ο μοναδιαίος κύκλος. Τα σύμπλοκά του είναι οι ομόκεντροι κύκλοι, σαν τους κυματισμούς δεξιά στην εικόνα. Το θεώρημα λέει ότι οι κύκλοι αυτοί πολλαπλασιάζονται όπως οι θετικοί πραγματικοί αριθμοί:\[\mathbb C^*/\ker P\;\cong\;\mathbb R_{\gt0}.\]</div><div style="text-align: justify;">Τα θεωρήματα ισομορφισμών διατύπωσε σε γενική μορφή η Emmy Noether το 1927.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/FirstIsomorphism/TotDIsomorphism1.pdf: «Let G and H be groups and f : G → H a homomorphism … Then G/ker(f) and Im(f) are isomorphic groups»; example P(r, θ) = r² on C*, kernel = unit circle, cosets = circles of radius r; «first identified by Emmy Noether». Wikipedia raw «Isomorphism theorems»: kernel is a normal subgroup; «formulated in some generality for homomorphisms of modules by Emmy Noether … 1927». Check: 1.5² = 2.25 (picture), |zw|² = |z|²|w|².

OLD:
```
alt="THEOREM OF THE DAY: The First Isomorphism Theorem"
```
NEW:
```
alt="Η απεικόνιση που στέλνει κάθε μιγαδικό αριθμό στο τετράγωνο του μέτρου του και οι ομόκεντροι κύκλοι ως σύμπλοκα"
```
Evidence: image th5i/44_00.jpg viewed; the title in the alt text is replaced by a description.

## 45 — zeta(2n)
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε θετικό ακέραιο \(n\) ισχύει\[\zeta(2n)=\sum_{k=1}^{\infty}\frac{1}{k^{2n}}=\frac{(-1)^{n+1}B_{2n}(2\pi)^{2n}}{2\,(2n)!},\]όπου \(B_{2n}\) είναι ο αριθμός Bernoulli με δείκτη \(2n\).</div><div style="text-align: justify;">Με \(B_2=\frac16,\) \(B_4=-\frac1{30},\) \(B_6=\frac1{42}\) παίρνουμε\[\zeta(2)=\frac{\pi^2}{6},\quad\zeta(4)=\frac{\pi^4}{90},\quad\zeta(6)=\frac{\pi^6}{945}.\]</div><div style="text-align: justify;">Το δέντρο της εικόνας (S. C. Woon, 1997) υπολογίζει τους αριθμούς Bernoulli. Κάθε κόμβος έχει δύο παιδιά: στο αριστερό αλλάζει το πρόσημο και το πρώτο παραγοντικό \(a!\) γίνεται \((a+1)!\), ενώ στο δεξί μπαίνει στον παρονομαστή ένας επιπλέον παράγοντας \(2!\). Ο \(B_m\) είναι το άθροισμα του επιπέδου \(m\) επί \(m!\), με τη ρίζα στο επίπεδο 1. Για παράδειγμα\[B_2=2!\left(-\frac1{3!}+\frac1{2!\,2!}\right)=\frac16.\]</div><div style="text-align: justify;">Ο Euler βρήκε την τιμή του \(\zeta(2)\) το 1734 και μέσα σε πέντε χρόνια την επέκτεινε σε όλους τους άρτιους εκθέτες.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/EvenZeta/TotDEvenZeta.pdf: «ζ(2n) = (−1)^(n+1) B_2n τ^(2n) / (2(2n)!)» (τ = 2π); «Max Woon (1997)» tree: «the left child reverses the sign and increases the left-most factorial argument by 1; the right child preserves sign and prefixes … a 2!. Now B_n, n ≥ 1, may be calculated as n! × the sum of the vertices in the n-th level … root is level 1»; «Within five years of his 1734 solution to the Basel Problem Euler had extended it to all even integer powers». Computed: tree gives B1..B8 = 1/2, 1/6, 0, −1/30, 0, 1/42, 0, −1/30 (sympy agrees); formula gives π²/6, π⁴/90, π⁶/945.

OLD:
```
alt="THEOREM OF THE DAY: Euler’s Even Zeta Formula"
```
NEW:
```
alt="Δυαδικό δέντρο με ρίζα 1/2! από το οποίο υπολογίζονται οι αριθμοί Bernoulli"
```
Evidence: image th5i/45_00.jpg viewed; the title in the alt text is replaced by a description.

## 46 — Cantor–Bernstein–Schröder
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν υπάρχουν συναρτήσεις ένα προς ένα \(f:A\to B\) και \(g:B\to A\), τότε υπάρχει και συνάρτηση \(A\to B\) που είναι ένα προς ένα και επί. Με άλλα λόγια, αν \(|A|\le|B|\) και \(|B|\le|A|\), τότε \(|A|=|B|\).</div><div style="text-align: justify;"><b>Ιδέα της απόδειξης.</b> Για κάθε \(X\subseteq A\) θέτουμε\[F(X)=A\setminus g\big(B\setminus f(X)\big)\]και παίρνουμε την τομή \(A_0\) των συνόλων \(A,\ F(A),\ F(F(A)),\ldots\) Τότε \(F(A_0)=A_0\), και η ζητούμενη συνάρτηση είναι η \(f\) στο \(A_0\) και η \(g^{-1}\) στο \(A\setminus A_0\).</div><div style="text-align: justify;">Στην εικόνα είναι \(A=B=\mathbb R\), \(f(x)=e^{-x}\) και \(g(y)=y\). Τα διαδοχικά σύνολα είναι \((0,\infty)\), \((0,1)\), \((e^{-1},1)\), \((e^{-1},e^{-e^{-1}})\) και ούτω καθεξής. Στενεύουν γύρω από ένα μόνο σημείο, τη λύση \(x\approx0{,}567\) της εξίσωσης \(e^{-x}=x\).</div><div style="text-align: justify;">Προσοχή: στο σχήμα 4 η επάνω ένδειξη του άξονα έχει χάσει ένα πρόσημο. Το σωστό είναι \(e^{-e^{-1}}\approx0{,}692\).</div><div style="text-align: justify;">Ο Cantor διατύπωσε το θεώρημα το 1887 χωρίς απόδειξη. Ο Dedekind το απέδειξε την ίδια χρονιά αλλά δεν το δημοσίευσε, και η απόδειξη του Felix Bernstein δημοσιεύτηκε το 1898.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/CBS/TotDCBS.pdf: statement; f(x) = e^−x, g(y) = y; F(X) = A∖g(B∖f(X)); A0 = A∩F(A)∩F²(A)∩… ; f0 = f on A0, g^−1 on A∖A0; «A0 is a single point … Omega constant, Ω ≈ 0.57». Computed: Ω = 0.567143290409784, F(A) = (0,∞), F²(A) = (0,1), F³(A) = (e^−1,1), F⁴(A) = (e^−1, e^(−e^−1)) = (0.3679, 0.6922). Wikipedia raw «Schröder–Bernstein theorem»: 1887 «Cantor publishes the theorem, however without proof», 1887 Dedekind proves it unpublished, 1897 Bernstein «presents his proof», 1898 published; Schröder's proof «shown to be faulty».

OLD:
```
alt="THEOREM OF THE DAY: The Cantor–Bernstein–Schroder Theorem"
```
NEW:
```
alt="Οι γραφικές παραστάσεις των συναρτήσεων f(x) = e^(−x) και g(y) = y και τα διαδοχικά βήματα της απόδειξης"
```
Evidence: image th5i/46_00.jpg viewed; the title in the alt text is replaced by a description.

## 47 — Prime number theorem
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(\pi(x)\) το πλήθος των πρώτων αριθμών που δεν ξεπερνούν τον \(x\). Τότε\[\lim_{x\to\infty}\frac{\pi(x)}{x/\log x}=1,\]όπου \(\log\) είναι ο φυσικός λογάριθμος. Γράφουμε \(\pi(x)\sim\frac{x}{\log x}\).</div><div style="text-align: justify;">Στην εικόνα η μαύρη γραμμή είναι η \(\pi(x)\) και η κόκκινη η \(\frac{x}{\log x}\), για \(x\) έως 2500. Στο άκρο είναι \(\pi(2500)=367\), ενώ \(\frac{2500}{\log2500}\approx319{,}5\): ο λόγος τους είναι περίπου 1,15.</div><div style="text-align: justify;">Το θεώρημα δεν λέει ότι οι δύο γραμμές πλησιάζουν μεταξύ τους. Η διαφορά τους μεγαλώνει, αλλά ο λόγος τους τείνει στο 1, και μάλιστα αργά: για \(x=10^6\) έχουμε \(\pi(x)=78498\) και λόγο περίπου 1,08.</div><div style="text-align: justify;">Το πλαίσιο της εικόνας σημειώνει ένα τμήμα που μεγεθύνεται στην πλήρη σελίδα, όπου φαίνεται ότι η μαύρη γραμμή ανεβαίνει με σκαλοπάτια, ένα για κάθε πρώτο.</div><div style="text-align: justify;">Το θεώρημα εικάστηκε τη δεκαετία του 1790 από τον Legendre και, ανεξάρτητα, από τον Gauss. Το απέδειξαν το 1896, ανεξάρτητα, ο Hadamard και ο de la Vallée Poussin.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/PrimeNumber/TotDPrimeNumber.pdf: «The number of primes not exceeding x is asymptotic to x/log x»; «π(1500) ln(1500)/1500 is 1.17 while … π(2500) ln(2500)/2500 is 1.15»; «as the x values get larger the black and red lines grow further apart but the ratio … closer to 1»; conjectured in the 1790s by Legendre and Gauss. Computed: π(2500) = 367, 2500/ln 2500 = 319.53, ratio 1.1486; π(10⁶) = 78498, 10⁶/ln 10⁶ = 72382.4, ratio 1.0845. Wikipedia raw «Prime number theorem»: Hadamard and de la Vallée Poussin «appeared in the same year (1896)».

OLD:
```
alt="THEOREM OF THE DAY: The Prime Number Theorem"
```
NEW:
```
alt="Οι γραφικές παραστάσεις του π(x) και του x/log(x) για x έως 2500"
```
Evidence: image th5i/47_00.jpg viewed; the title in the alt text is replaced by a description.

## 48 — Power of a point
OLD:
```
<u>Theorem</u>
```
NEW:
```
<u>Θεώρημα</u>
```
Evidence: translation

OLD:
```
the Euclidean plane, let $C$ be a circle of radius $r$. Let $P$ be a point whose distance from the centre of $C$ is s, and define the power of $P$ relative to $C$ to be the constant&nbsp;
```
NEW:
```
Στο ευκλείδειο επίπεδο δίνεται κύκλος $C$ με ακτίνα $r$ και σημείο $P$ σε απόσταση $s$ από το κέντρο του. Ονομάζουμε δύναμη του $P$ ως προς τον $C$ (σε απόλυτη τιμή) τον αριθμό
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/PointPower/TotDPointPower.pdf: «define the power of P relative to C to be the constant h = |s² − r²|. Then for any line through P intersecting C, h is equal to the product of the distances from P to its points of intersection with C»; the first word «In» was missing in the English text. Without absolute value the power is s² − r² (Wikipedia «Power of a point»).

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><span style="text-align: left;"><i>Click on the image.</i></span></div>for any line through $P$ intersecting $C$, h is equal to the product of the distances from $P$ to its points of intersection with $C$.
```
NEW:
```
Τότε, για κάθε ευθεία που περνά από το $P$ και τέμνει τον $C$, το γινόμενο των αποστάσεων του $P$ από τα δύο σημεία τομής είναι ίσο με $h$.</div><div style="text-align: justify;">Αν το $P$ είναι μέσα στον κύκλο, παίρνουμε το θεώρημα των τεμνόμενων χορδών: για δύο χορδές $WX$ και $YZ$ που περνούν από το $P$ ισχύει $WP\cdot PX=YP\cdot PZ$. Αν $r=5$ και $s=3$, τότε $h=16$: στη διάμετρο που περνά από το $P$ έχουμε $2\cdot8$, και στην κάθετη σε αυτήν χορδή $4\cdot4$.</div><div style="text-align: justify;">Αν το $P$ είναι έξω από τον κύκλο, το εφαπτόμενο τμήμα από το $P$ έχει μήκος $\sqrt h$.</div><div style="text-align: justify;">Στην εικόνα δύο κοντάρια βρίσκονται πάνω σε χορδές που τέμνονται στο $P$. Κάθε σημαία έχει μήκος το ένα τμήμα της χορδής και πλάτος το άλλο, οπότε οι δύο σημαίες έχουν ίσα εμβαδά. Η μία είναι της Ευρωπαϊκής Ένωσης και η άλλη της φανταστικής χώρας Erewhon.</div><div style="text-align: justify;">Ο Louis Gaultier διατύπωσε την ιδέα το 1813, ενώ ο όρος «δύναμη σημείου» εμφανίζεται στον Jakob Steiner το 1826. Οι τεμνόμενες χορδές είναι η πρόταση 35 και η εφαπτομένη η πρόταση 36 του τρίτου βιβλίου των Στοιχείων του Ευκλείδη.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/PointPower/TotDPointPower.pdf: «define the power of P relative to C to be the constant h = |s² − r²|. Then for any line through P intersecting C, h is equal to the product of the distances from P to its points of intersection with C»; intersecting chords, tangent √h, «flags, intersecting at P and having widths PX and PZ … have the same area», Gaultier 1813, Steiner 1826, Euclid III.35 and III.36. Computed: (5−3)(5+3) = 16, half-chord √(25−9) = 4.

OLD:
```
src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiKhIOTinFsIUTHyWwR8OVNN9xHSGRLX89rwoLwIHT1VgGON_LBD3NH5NHkLX_EvEx5BSy3xzrDpcjhdq55dRvdNAdleFapa4ToONplW7dGsCpuqVFAry13CV2zeJUSWM1iVW_UOAiHl8Ir5YUhUl6iD8_f8CQMPwep4NOTptATalB05umgwpemHCXcrNtN/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png"
```
NEW:
```
src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhr3w7fax1DKZJLEvNaYJbA01QettyHyla3BXd8OWwFA9vkgbmXINBlWwGekH5UZ1fGtjy6OTCS_Zg81iVt_EypmUIkhGscOQq0FRuoFyMq6_zYLWxCD3blYfEF490gNz2_w4NZnliWW3Z5n25qAfLvrXkrq3R-cpiOwGq8W2BlrJYTuhXSCX2OVY5sXB2d/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png"
```
Evidence: Image of the duplicate post 180421927119306244 (same sheet, 460×292): there the circle and the letter P are visible; in the present file the circle is almost invisible and P is cut. Both files viewed.

OLD:
```
data-original-height="284"
```
NEW:
```
data-original-height="292"
```
Evidence: size of the new image file: 460×292

OLD:
```
alt="THEOREM OF THE DAY: The Power of a Point Theorem"
```
NEW:
```
alt="Δύο σημαίες με κοντάρια πάνω σε χορδές ενός κύκλου που τέμνονται στο σημείο P"
```
Evidence: image th5i/48_00.jpg viewed; the title in the alt text is replaced by a description.

## 49 — Fisher
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Ισορροπημένος μη πλήρης σχεδιασμός σε μπλοκ με παραμέτρους \((v,b,r,k,\lambda)\) λέγεται μια συλλογή από \(b\) μπλοκ, δηλαδή υποσύνολα με \(k\) στοιχεία το καθένα, από \(v\) αντικείμενα (\(2\le k\lt v\)), όπου κάθε αντικείμενο ανήκει σε ακριβώς \(r\) μπλοκ και κάθε ζεύγος αντικειμένων σε ακριβώς \(\lambda\).</div><div style="text-align: justify;"><b>Θεώρημα.</b> Σε κάθε τέτοιον σχεδιασμό τα μπλοκ είναι τουλάχιστον όσα τα αντικείμενα: \(b\ge v\).</div><div style="text-align: justify;">Στην εικόνα είναι \(v=10,\) \(b=15,\) \(r=6,\) \(k=4,\) \(\lambda=2\). Οι γραμμές του αριστερού πίνακα \(A\) είναι τα μπλοκ B0–B14 και οι στήλες τα αντικείμενα T0–T9· το 1 σημαίνει ότι το αντικείμενο ανήκει στο μπλοκ. Δεξιά βλέπουμε το γινόμενο \(A^{\mathsf T}A\): έχει 6 στη διαγώνιο και 2 παντού αλλού. Το κυκλωμένο 2 λέει ότι τα T1 και T5 συνυπάρχουν σε δύο μπλοκ.</div><div style="text-align: justify;">Εδώ κρύβεται η απόδειξη. Η ορίζουσα του γινομένου είναι\[\big(r+(v-1)\lambda\big)(r-\lambda)^{v-1}\ne0,\]γιατί \(r\gt\lambda\). Άρα ο \(A\) έχει τάξη \(v\), και η τάξη ενός πίνακα δεν ξεπερνά το πλήθος \(b\) των γραμμών του.</div><div style="text-align: justify;">Την ανισότητα έδωσε ο Ronald Fisher το 1940· η παραπάνω απόδειξη είναι του Raj Chandra Bose (1949).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Statistics/Fisher/TotDFisher.pdf: «If a balanced incomplete block design is specified with parameters (v, b, r, k, λ) then v ≤ b», conditions 1 and 2, bk = rv, λ(v−1) = r(k−1), det = (r+(v−1)λ)(r−λ)^(v−1), «dates from 1940 … proof is due to Raj Chandra Bose (1949)». The 15×10 matrix of the picture typed in and checked: row sums 4, column sums 6, AᵀA = 6 on the diagonal and 2 elsewhere, det = 6291456 = 24·4⁹, rank 10. Same statement in Wikipedia raw «Fisher's inequality».

OLD:
```
alt="THEOREM OF THE DAY: Fisher’s Inequality"
```
NEW:
```
alt="Πίνακας 0 και 1 με 15 μπλοκ και 10 αντικείμενα και το γινόμενό του με τον ανάστροφο: 6 στη διαγώνιο, 2 αλλού"
```
Evidence: image th5i/49_00.jpg viewed; the title in the alt text is replaced by a description.

## DUP 48 180421927119306244
KEEP 48 (376510691903252773) / DELETE 180421927119306244 (https://www.eisatopon.gr/2024/02/the-theorem-of-day-power-of-point.html, batch g58). Same sheet, same English sentence, both 0 comments. After the edits #48 is Greek, complete, with example and history; the older one is only the English statement. The only better thing there is the picture (circle and letter P visible), and it moves to #48 with the src edit above. The label «Γεωμετρία» of the old post should be added to #48. If the image must not be shared between posts, re-upload it first.

## TITLE 34: Τύπος του Binet: Ο n-οστός αριθμός Fibonacci με δυνάμεις της χρυσής τομής φ
## TITLE 35: Θεώρημα της Bailey: Πότε ο πίνακας μιας ομάδας δίνει σχεδόν πλήρες λατινικό τετράγωνο
## TITLE 36: Υπάρχουν άπειροι πρώτοι του Mersenne; Οι 52 γνωστοί και οι άρτιοι τέλειοι αριθμοί
## TITLE 37: Θεώρημα Erdős–Wilson: Πόσα χρώματα χρειάζονται οι ακμές σχεδόν όλων των γραφημάτων
## TITLE 38: Θεώρημα του Sokal: Οι ρίζες των χρωματικών πολυωνύμων είναι πυκνές στους μιγαδικούς
## TITLE 39: Τύπος παρεμβολής του Lagrange: Το πολυώνυμο που περνά από 5 δοσμένα σημεία
## TITLE 40: Θεώρημα του Νικομάχου χωρίς λόγια: Πέντε κύβοι που στρώνουν ένα τετράγωνο 15 × 15
## TITLE 41: Θεώρημα πολυγωνικών αριθμών: 3 τριγωνικοί, 4 τετράγωνοι, 5 πενταγωνικοί αρκούν πάντα
## TITLE 42: Πρώτο θεώρημα μη πληρότητας του Gödel: Η πρόταση που δηλώνει ότι δεν αποδεικνύεται
## TITLE 43: Θεώρημα του Karp: Γιατί η κάλυψη κορυφών ενός γραφήματος είναι NP-πλήρες πρόβλημα
## TITLE 44: Πρώτο θεώρημα ισομορφισμών ομάδων: G/ker f ≅ Im f με παράδειγμα τους μιγαδικούς
## TITLE 45: Τύπος του Euler για το ζ(2n) και οι αριθμοί Bernoulli από ένα δυαδικό δέντρο
## TITLE 46: Θεώρημα Cantor–Bernstein–Schröder: Αν |A| ≤ |B| και |B| ≤ |A|, τότε |A| = |B|
## TITLE 47: Θεώρημα των πρώτων αριθμών: Το πλήθος π(x) των πρώτων σε σύγκριση με το x/log x
## TITLE 48: Δύναμη σημείου ως προς κύκλο: Το σταθερό γινόμενο |s² − r²| και οι τεμνόμενες χορδές
## TITLE 49: Ανισότητα του Fisher: Σε έναν ισορροπημένο σχεδιασμό τα μπλοκ είναι b ≥ v

## IMG 46: In panel 4 the upper label of the y axis is «e^(e^−1)» (= 1.4447); it must be e^(−e^−1) = 0.6922, as the scale of the axis shows. Not essential: the new text states the correct value, keep the picture.

## UNVERIFIED
- #36, «32 ώρες» for 2^251−1: the figure was found only as a quotation in a web search result («factored in February of this year at Sandia on a Cray computer in 32 hours, a world record»); I could not open the page itself (AMS Notices gives 403). The year 1984 and Sandia/Cray are confirmed by Haworth (1987). It was already in the post, so it stays.

## NOTES
- No DRAFT, no DEADLINK. All 14 PDFs opened with WebFetch, one at a time, and were read (#36 and #40 have no PDF).
- #36: corrected 1867 → 1876 (Lucas), 48 → 52 known, verified range 30402457 → 82589933. Different content from nu9 (7160321174971096779, 3863476540031487624), nu11, nu12, ta5: keep. A Zenodo preprint claims a 53rd and 54th Mersenne prime; GIMPS lists 52, so it is not mentioned.
- #40: same theorem as th3 4966308386255304036 (examples, biography) and ta1 3190860130869382116 (another diagram); this one has its own picture (cubes cut into plates): keep.
- #42: th4 #9 is the sheet of the second incompleteness theorem (TotDGodel2), different sheet: keep. The PDF says «some false statement»; the post has the precise form (Rosser).
- #39: th5 #13 and ta5 268912864990748192 also link to a file called TotDLagrange.pdf, but in other folders (other theorems).
- #45: general formula for all even exponents; post 2290607735966288025 treats only ζ(2): keep. The PDF names «Max Woon»; the post writes S. C. Woon.
- #45: the sheet uses τ = 2π in the formula, but the crop shows no τ, so τ is not mentioned.
- #35: the PDF's definition of terrace is loose for elements of order 2; the post has the exact one. The PDF calls Bailey's conjecture on terraces open; the post does not mention it (a 2025 preprint, arXiv 2511.19285, claims it for large groups).
- #41: year of Cauchy's proof differs between sources (1813 / 1815), so the post says «αρχές του 19ου αιώνα».
- #38: crop with a screenshot remnant («hot») at the lower left and the last colouring cut; harmless.
- #44, #47: the crops leave out parts of the sheet; the text describes only what is visible or says so.

## DESC
- 34: Ο τύπος που δίνει τον n-οστό αριθμό Fibonacci με τη χρυσή τομή και πώς μετατρέπουμε πρόχειρα μίλια σε χιλιόμετρα.
- 35: Ο πίνακας μιας ομάδας είναι σχεδόν πλήρες λατινικό τετράγωνο ακριβώς όταν οι διατάξεις των στοιχείων της είναι terraces.
- 36: Οι εκθέτες p για τους οποίους ο 2^p − 1 είναι πρώτος, η σχέση τους με τους άρτιους τέλειους αριθμούς και οι 52 γνωστοί σήμερα.
- 37: Σχεδόν όλα τα γραφήματα χρωματίζονται στις ακμές με τόσα χρώματα όσος ο μέγιστος βαθμός τους· τα 21 συνεκτικά με 5 κορυφές.
- 38: Οι ρίζες των χρωματικών πολυωνύμων βρίσκονται παντού στο μιγαδικό επίπεδο· παράδειγμα ο κύκλος με 4 κορυφές και 18 χρωματισμούς.
- 39: Ο τύπος για το μοναδικό πολυώνυμο που περνά από n σημεία, με παράδειγμα τεταρτοβάθμιο πολυώνυμο για πέντε σημεία.
- 40: Το άθροισμα των πρώτων n κύβων είναι το τετράγωνο του n-οστού τριγωνικού αριθμού· απόδειξη χωρίς λόγια με πλάκες κύβων.
- 41: Κάθε φυσικός αριθμός γράφεται ως άθροισμα s το πλήθος s-γωνικών αριθμών· παράδειγμα το 375 με πέντε πενταγωνικούς.
- 42: Κάθε συνεπής θεωρία με αρκετή αριθμητική και απαριθμήσιμα αξιώματα έχει προτάσεις που ούτε αποδεικνύονται ούτε διαψεύδονται.
- 43: Πώς ένα πρόβλημα 3-SAT με τέσσερις τριάδες μετατρέπεται σε κάλυψη κορυφών με 12 κορυφές σε ένα γράφημα με 20.
- 44: Το πηλίκο μιας ομάδας με τον πυρήνα ενός ομομορφισμού είναι ισόμορφο με την εικόνα του· παράδειγμα οι ομόκεντροι κύκλοι.
- 45: Ο τύπος για τα ζ(2), ζ(4), ζ(6), … με αριθμούς Bernoulli και το δέντρο του Woon που τους υπολογίζει.
- 46: Δύο συναρτήσεις ένα προς ένα, από το A στο B και αντίστροφα, δίνουν μία που είναι και επί· παράδειγμα με την e^(−x).
- 47: Ο λόγος του π(x) προς το x/log x τείνει στο 1· τιμές για x = 2500 και x = 10⁶ και ποιοι το απέδειξαν.
- 48: Για κάθε ευθεία από το P το γινόμενο των αποστάσεων από τα σημεία τομής με τον κύκλο είναι το ίδιο· παράδειγμα με δύο σημαίες.
- 49: Σε κάθε ισορροπημένο μη πλήρη σχεδιασμό τα μπλοκ είναι τουλάχιστον όσα τα αντικείμενα· παράδειγμα με 10 αντικείμενα και 15 μπλοκ.
