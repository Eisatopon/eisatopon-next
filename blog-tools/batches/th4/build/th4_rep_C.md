# th4 group C — posts 34–49

## 34 — Ρητοί αριθμοί
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Οι θετικοί ρητοί αριθμοί είναι αριθμήσιμοι: υπάρχει αντιστοιχία ένα προς ένα ανάμεσα στους θετικούς ακεραίους και στους θετικούς ρητούς.</div><div style="text-align: justify;">Η εικόνα δείχνει έναν τρόπο να τους απαριθμήσουμε χωρίς επαναλήψεις. Ξεκινάμε από το \(\frac11\) και κάθε κλάσμα \(\frac ab\) γεννά δύο νέα:\[\frac ab\;\longrightarrow\;\frac{a}{a+b},\qquad\frac{a+b}{b}.\]Κάθε θετικός ρητός εμφανίζεται ακριβώς μία φορά, και μάλιστα ως ανάγωγο κλάσμα. Διαβάζοντας το δέντρο επίπεδο προς επίπεδο παίρνουμε τη σειρά\[\tfrac11,\ \tfrac12,\ \tfrac21,\ \tfrac13,\ \tfrac32,\ \tfrac23,\ \tfrac31,\ \ldots\]</div><div style="text-align: justify;">Στο σχήμα το κλάσμα \(\frac ab\) είναι το σημείο με οριζόντια συντεταγμένη \(b\) και κατακόρυφη \(a\). Φαίνονται τα επίπεδα 0 έως 6, δηλαδή \(1+2+4+\cdots+64=127\) κλάσματα.</div><div style="text-align: justify;">Ο Cantor διατύπωσε το αποτέλεσμα στην αλληλογραφία του με τον Dedekind στις αρχές της δεκαετίας του 1870. Το δέντρο ονομάζεται σήμερα δέντρο των Calkin–Wilf, από εργασία τους του 2000.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/CountableQ/TotDCantorQ.pdf: «There is a one-to-one correspondence between the set of positive integers and the set of positive rational numbers»; «Branching out from 1/1 we build a tree using the rule given in the top right corner. The tree will include every fraction exactly once in its lowest form … up to level 6»; «Cantor asserted this result in correspondence with Richard Dedekind in the early 1870s». Computed: levels 0-6 give 127 different fractions, all in lowest terms, largest number 21 (as in the picture). Name of the tree and year 2000: Wikipedia raw «Calkin–Wilf tree» (children a/(a+b) and (a+b)/b; «who considered it in a 2000 paper»).

OLD:
```
alt="THEOREM OF THE DAY: Countability of the Rationals"
```
NEW:
```
alt="Σημεία πλέγματος ενωμένα με κόκκινες γραμμές: τα πρώτα επίπεδα του δέντρου που περιέχει όλους τους θετικούς ρητούς"
```
Evidence: image th4i/34_00.jpg viewed; the title in the alt text is replaced by a description.

## 35 — De Moivre
OLD:
```
Click on the image.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε γωνία \(\theta\) και κάθε θετικό ακέραιο \(n\) ισχύει\[(\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta.\]Ο τύπος ισχύει και για αρνητικούς ακέραιους εκθέτες.</div><div style="text-align: justify;">Με τον τύπο αυτό βρίσκουμε τις \(n\)-οστές ρίζες ενός αριθμού. Για παράδειγμα, οι κυβικές ρίζες του 1 είναι οι αριθμοί \(\cos\theta+i\sin\theta\) με \(\theta=0,\ \frac{2\pi}{3},\ \frac{4\pi}{3}\), δηλαδή\[1,\qquad -\frac12+\frac{\sqrt3}{2}i,\qquad -\frac12-\frac{\sqrt3}{2}i.\]</div><div style="text-align: justify;">Στο φύλλο εργασίας της εικόνας τα πράσινα σημεία είναι οι τρεις κυβικές ρίζες του 1, τα κόκκινα οι πέντε πέμπτες ρίζες του \(\pi\) (ακτίνα \(\sqrt[5]{\pi}\approx 1{,}257\)) και τα μπλε οι επτά έβδομες ρίζες του 10 (ακτίνα \(\sqrt[7]{10}\approx 1{,}389\)). Σε κάθε κύκλο οι ρίζες ισαπέχουν: η μία προκύπτει από την άλλη με στροφή κατά \(\frac{2\pi}{n}\).</div><div style="text-align: justify;">Ο Abraham de Moivre βρήκε μια μορφή του τύπου το 1707 και έδωσε τη συνηθισμένη το 1722.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/DeMoivre/TotDDeMoivre.pdf: statement for positive integer n; «three real numbers are plotted: 1, (τ/2)^(1/5) ≈ 1.257 and 10^(1/7) ≈ 1.389 … But there are complex n-th roots too»; «discovered a version of his formula in 1707 and proposed the more usual version in 1722». Wikipedia raw «De Moivre's formula»: «for any real number x and integer n». Computed: π^(1/5)=1.25727, 10^(1/7)=1.3895, cos(2π/7)=0.62349 (ROOT7 in the picture 0.6235).

OLD:
```
alt="THEOREM OF THE DAY: De Moivre’s Theorem"
```
NEW:
```
alt="Φύλλο εργασίας με τρεις ομόκεντρους κύκλους: οι κυβικές ρίζες του 1, οι πέμπτες ρίζες του π και οι έβδομες ρίζες του 10"
```
Evidence: image th4i/35_00.jpg viewed; the title in the alt text is replaced by a description.

## 36 — Pick
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω απλό πολύγωνο (χωρίς τρύπες και χωρίς πλευρές που τέμνονται) με όλες τις κορυφές του σε σημεία τετραγωνικού πλέγματος πλευράς 1. Αν \(I\) είναι το πλήθος των σημείων του πλέγματος στο εσωτερικό του και \(B\) το πλήθος όσων βρίσκονται στο σύνορό του, τότε το εμβαδόν του είναι\[K=I+\frac B2-1.\]</div><div style="text-align: justify;">Το σταυρωτό πολύγωνο της εικόνας έχει εμβαδόν 8, αλλά είναι στραμμένο και δεν έχει όλες τις κορυφές του στο πλέγμα, οπότε ο τύπος δεν εφαρμόζεται. Μπορούμε όμως να το κλείσουμε ανάμεσα σε δύο πολύγωνα του πλέγματος:</div><div style="text-align: justify;">Αριστερά, το εσωτερικό πολύγωνο έχει \(I=1\), \(B=6\) και εμβαδόν \(1+\frac62-1=3\).</div><div style="text-align: justify;">Δεξιά, το εξωτερικό πολύγωνο έχει \(I=8\), \(B=10\) και εμβαδόν \(8+\frac{10}2-1=12\).</div><div style="text-align: justify;">Ο μέσος όρος \(\frac{3+12}{2}=7{,}5\) είναι μια καλή εκτίμηση του πραγματικού εμβαδού.</div><div style="text-align: justify;">Το θεώρημα δημοσίευσε ο Αυστριακός μαθηματικός Georg Alexander Pick το 1899.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Pick/TotDPick.pdf: statement K = I + B/2 − 1; «the inside polygon has area 1 + 6/2 − 1 = 3; on the right the outside polygon has area 8 + 10/2 − 1 = 12 … the mean … (3 + 12)/2 = 7.5»; «K = 2 + 14/2 − 1 = 8»; «published this elegant theorem in 1899». Recomputed from the vertices read off the picture: inner polygon area 3, B=6, I=1; outer polygon area 12, B=10, I=8 (shoelace formula). Wikipedia raw «Pick's theorem»: 1899. Popularisation date not used (PDF 1969, Wikipedia 1950).

OLD:
```
alt="THEOREM OF THE DAY: Pick’s Theorem"
```
NEW:
```
alt="Στραμμένο πολύγωνο σε πλέγμα σημείων, με ένα μικρότερο πολύγωνο μέσα του και ένα μεγαλύτερο γύρω του"
```
Evidence: image th4i/36_00.jpg viewed; the title in the alt text is replaced by a description.

## 37 — Brahmagupta
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν ένα κυρτό τετράπλευρο με πλευρές \(a,b,c,d\) είναι εγγεγραμμένο σε κύκλο και \(s=\frac{a+b+c+d}{2}\) είναι η ημιπερίμετρός του, τότε το εμβαδόν του είναι\[K=\sqrt{(s-a)(s-b)(s-c)(s-d)}.\]</div><div style="text-align: justify;">Παράδειγμα: το ισοσκελές τραπέζιο με βάσεις 2 και 8 και σκέλη 5 εγγράφεται σε κύκλο. Έχει \(s=10\), άρα \(K=\sqrt{8\cdot5\cdot2\cdot5}=20\). Το ίδιο βρίσκουμε με το ύψος του, που είναι 4: \(\frac{2+8}{2}\cdot4=20\).</div><div style="text-align: justify;">Η εικόνα συνδέει τον τύπο με εκείνον του Ήρωνα. Επάνω βλέπουμε ένα τρίγωνο με πλευρές \(A,B,C\) και τον περιγεγραμμένο κύκλο του. Κάτω, ένα δεύτερο τρίγωνο με κοινή πλευρά τη \(C\) το συμπληρώνει σε εγγεγραμμένο τετράπλευρο. Όταν το \(P\) πλησιάζει το \(Q\), τότε \(d\to0\) και \(c\to C\), οπότε μένει ο τύπος του Ήρωνα\[K=\sqrt{s(s-A)(s-B)(s-C)}.\]</div><div style="text-align: justify;">Ο τύπος βρίσκεται στο έργο Brahmasphutasiddhanta του Ινδού μαθηματικού Brahmagupta (628 μ.Χ.).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Brahmagupta/TotDBrahmagupta.pdf: statement; «take two non-overlapping circumscribed triangles sharing a common edge (C in the picture); the result is a cyclic quadrilateral»; «If point P is allowed to approach point Q then d becomes zero and c becomes C, recovering Heron»; «Brahmasphutasiddhanta (628 AD)». Wikipedia raw «Brahmagupta's formula»: same formula. Computed: sides 2,5,8,5 -> s=10, K=20.0 = area of the isosceles trapezium (2+8)/2·4 (height sqrt(25-9)=4).

OLD:
```
alt="THEOREM OF THE DAY: Brahmagupta’s Formula"
```
NEW:
```
alt="Τρίγωνο με τον περιγεγραμμένο κύκλο του και, από κάτω, το ίδιο τρίγωνο ως μέρος εγγεγραμμένου τετραπλεύρου"
```
Evidence: image th4i/37_00.jpg viewed; the title in the alt text is replaced by a description.

## 38 — Αναδιάταξη Riemann
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω σειρά πραγματικών αριθμών που συγκλίνει υπό συνθήκη, δηλαδή συγκλίνει αλλά όχι απολύτως. Τότε για κάθε πραγματικό αριθμό \(c\) μπορούμε να αναδιατάξουμε τους όρους της ώστε το νέο άθροισμα να είναι \(c\).</div><div style="text-align: justify;">Στο πάνω μέρος της εικόνας (A) βλέπουμε τη σειρά του Leibniz\[1-\frac13+\frac15-\frac17+\cdots=\frac{\pi}{4}\approx0{,}785\]και τρεις αναδιατάξεις της. Με δύο θετικούς όρους για κάθε αρνητικό το άθροισμα γίνεται \(\frac{\pi}{4}+\frac{\ln2}{4}\approx0{,}959\). Με έναν θετικό και δύο αρνητικούς γίνεται \(\frac{\pi}{4}-\frac{\ln2}{4}\approx0{,}612\), και με έναν θετικό και τρεις αρνητικούς \(\frac{\pi}{4}-\frac{\ln3}{4}\approx0{,}511\).</div><div style="text-align: justify;">Το κάτω μέρος (D) δείχνει την ιδέα της απόδειξης με στόχο τον αριθμό του Liouville \(0{,}110001\ldots\): προσθέτουμε έναν θετικό όρο και μετά όσους αρνητικούς χρειάζονται για να πέσουμε κάτω από τον στόχο, ξανά και ξανά. Οι όροι τείνουν στο 0, άρα οι αποκλίσεις μικραίνουν.</div><div style="text-align: justify;">Το θεώρημα βρίσκεται στη διατριβή επί υφηγεσία του Riemann (1854).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Rearrangement/TotDRearrangement.pdf: statement; A «Partial sums of rearrangements of Leibniz», C «Rearranging Leibniz to give Liouville», D «Zooming in … n ≥ 400»; «Riemann’s 1854 habilitation thesis». Computed (300000 blocks): 2 positive+1 negative 0.958685 = π/4+(ln 2)/4; 1+1 0.785398; 1+2 0.612111 = π/4−(ln 2)/4; 1+3 0.510745 = π/4−(ln 3)/4, all as in the picture. Greedy rearrangement towards 0.110001…: blocks 12, 15, 14, 15, … negative terms, peaks after n=410 (0.11922), 426, 442, 458 as in panel D.

OLD:
```
alt="THEOREM OF THE DAY: The Riemann Rearrangement Theorem"
```
NEW:
```
alt="Γραφικές παραστάσεις μερικών αθροισμάτων τεσσάρων διατάξεων της σειράς του Leibniz και μεγέθυνση μιας αναδιάταξης κοντά στο 0,110"
```
Evidence: image th4i/38_00.jpg viewed; the title in the alt text is replaced by a description.

## 39 — Singmaster
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για ακέραιο \(k\gt1\) έστω \(N(k)\) το πλήθος των εμφανίσεων του \(k\) στο τρίγωνο του Pascal. Τότε \(N(k)=O(\log k)\), δηλαδή υπάρχει σταθερά \(C\) ώστε \(N(k)\le C\log k\) για κάθε \(k\gt1\).</div><div style="text-align: justify;">Το 3003 εμφανίζεται οκτώ φορές, γιατί\[\begin{aligned}3003&=\binom{3003}{1}=\binom{78}{2}\\&=\binom{15}{5}=\binom{14}{6}\end{aligned}\]και κάθε τιμή υπάρχει και στη συμμετρική της θέση. Είναι ο μόνος γνωστός αριθμός με οκτώ εμφανίσεις.</div><div style="text-align: justify;">Η εικόνα είναι τμήμα της σελίδας: κάθε κίτρινο τρίγωνο περιέχει τους πρώτους επτά αριθμούς μιας γραμμής του τριγώνου του Pascal, π.χ. 1, 16, 120, 560, 1820, 4368, 8008 για τη γραμμή 16 (η αρίθμηση αρχίζει από το 0).</div><div style="text-align: justify;">Ο David Singmaster απέδειξε το φράγμα το 1971 και διατύπωσε την εικασία ότι το \(N(k)\) δεν ξεπερνά ποτέ κάποια σταθερά. Η εικασία παραμένει ανοιχτή. Το καλύτερο γνωστό φράγμα χωρίς πρόσθετες υποθέσεις είναι του Daniel Kane (2007):\[N(k)=O\!\left(\frac{\log k\cdot\log\log\log k}{(\log\log k)^3}\right).\]</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/Singmaster/TotDSingmaster.pdf: «For integer k > 1, let N(k) denote the multiplicity of k as a binomial coefficient … N(k) = O(log k)»; «1971: Singmaster proves»; «2007: Kane increases his denominator to (log log k)^3». Wikipedia raw «Singmaster's conjecture»: the best known unconditional bound O((log a)(log log log a)/(log log a)^3), Kane 2007; «3003 … the only number known to appear eight times»; conjecture tagged unsolved; a web search (12/2026) found no proof. Computed: C(n,r)=3003 for (3003,1),(78,2),(15,5),(14,6) and the symmetric ones; columns 16, 27, 35, 45 of the picture recomputed.

OLD:
```
alt="THEOREM OF THE DAY: Singmaster’s Binomial Multiplicity Bound (A Theorem under Construction!)"
```
NEW:
```
alt="Κίτρινα τρίγωνα με τους πρώτους επτά διωνυμικούς συντελεστές διαδοχικών γραμμών του τριγώνου του Pascal"
```
Evidence: image th4i/39_00.jpg viewed; the title in the alt text is replaced by a description.

## 40 — Viète
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν \(a_1=\sqrt2\) και \(a_{n+1}=\sqrt{2+a_n}\), τότε\[\frac2\pi=\frac{a_1}{2}\cdot\frac{a_2}{2}\cdot\frac{a_3}{2}\cdots\]δηλαδή\[\begin{aligned}\frac2\pi={}&\frac{\sqrt2}{2}\cdot\frac{\sqrt{2+\sqrt2}}{2}\\&\cdot\frac{\sqrt{2+\sqrt{2+\sqrt2}}}{2}\cdots\end{aligned}\]</div><div style="text-align: justify;">Τρεις παράγοντες δίνουν \(\pi\approx3{,}1214\) και δέκα παράγοντες \(\pi\approx3{,}1415914\).</div><div style="text-align: justify;">Η εικόνα δείχνει πώς κατασκευάζονται οι διαδοχικές ρίζες με κανόνα και διαβήτη. Σε ένα τμήμα μήκους 2 προσθέτουμε μοναδιαίο τμήμα και με διάμετρο το άθροισμα γράφουμε ημικύκλιο. Η κάθετος στο σημείο όπου ενώνονται τα δύο τμήματα έχει μήκος \(\sqrt{2\cdot1}=\sqrt2\). Επαναλαμβάνουμε με τμήμα μήκους \(2+\sqrt2\) και παίρνουμε \(\sqrt{2+\sqrt2}\), και ούτω καθεξής. Το \(\tau\) της εικόνας είναι το \(2\pi\).</div><div style="text-align: justify;">Ο François Viète (1540–1603) δημοσίευσε τον τύπο το 1593.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Viete/TotDViete.pdf: 4/τ = (√2/2)(√(2+√2)/2)… with a_{i+1}=√(2+a_i); «append to a length of 2 a unit length … Make the total length the diameter of a circle and erect … a perpendicular. This is seen to have length √2»; «published his formula, apparently the earliest known infinite product approximation of a number, in 1593». Wikipedia raw «Viète's formula»: 2/π = same product; 1593. Computed: 2/(product of 3 factors)=3.12144515226, of 10 factors 3.14159142151.

OLD:
```
alt="THEOREM OF THE DAY: Viete’s Formula"
```
NEW:
```
alt="Ημικύκλια με τα οποία κατασκευάζονται διαδοχικά οι ρίζες √2, √(2+√2) και √(2+√(2+√2))"
```
Evidence: image th4i/40_00.jpg viewed; the title in the alt text is replaced by a description.

## 41 — Kasteleyn
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω συνεκτικό επίπεδο γράφημα \(G\), σχεδιασμένο στο επίπεδο χωρίς διασταυρώσεις ακμών. Τότε:</div><div style="text-align: justify;">1. Μπορούμε να προσανατολίσουμε τις ακμές ώστε κάθε φραγμένη έδρα να έχει στο σύνορό της περιττό πλήθος ακμών με τη φορά των δεικτών του ρολογιού.</div><div style="text-align: justify;">2. Έστω \(A\) ο πίνακας με στοιχείο \(1\) στη θέση \((i,j)\) και \(-1\) στη θέση \((j,i)\) για κάθε ακμή με φορά από το \(i\) στο \(j\), και \(0\) αλλού. Τότε το πλήθος των τέλειων ταιριασμάτων του \(G\) είναι \(\sqrt{\det A}\).</div><div style="text-align: justify;">Τέλειο ταίριασμα είναι ένα σύνολο ακμών χωρίς κοινά άκρα που καλύπτει όλες τις κορυφές.</div><div style="text-align: justify;">Δεξιά στην εικόνα κατασκευάζεται βήμα βήμα ένας τέτοιος προσανατολισμός για γράφημα με 6 κορυφές. Η ορίζουσα του πίνακά του είναι 16, άρα υπάρχουν \(\sqrt{16}=4\) τέλεια ταιριάσματα. Τα τρία φαίνονται αριστερά με κόκκινο· το τέταρτο αποτελείται από τις ακμές 1–5, 2–3 και 4–6.</div><div style="text-align: justify;">Ο Pieter Willem Kasteleyn δημοσίευσε το γενικό θεώρημα το 1967. Για ορθογώνια πλέγματα το αποτέλεσμα είχε βρεθεί το 1961 από τον ίδιο και, ανεξάρτητα, από τους Temperley και Fisher.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/MathPhysics/Kasteleyn/TotDKasteleyn.pdf: both parts of the statement; «The graph top right … has four perfect matchings»; «The determinant … has value 16»; «Kasteleyn and, independently, HNV Temperley and Michael Fisher showed in 1961 … his celebrated 1967 theorem for arbitrary planar graphs». Computed with the orientation of the last drawing (5→1,1→3,1→2,2→3,3→4,5→4,6→4,6→5,6→2): det=16; matchings {15,23,46},{15,34,26},{13,45,26},{12,34,56}; clockwise edges of the inner faces 1,1,3,1. The crop shows three of the four matchings; {15,23,46} is cut off. Bounded faces and connected graph: the outer face has no fixed sense of «clockwise».

OLD:
```
alt="THEOREM OF THE DAY: Kasteleyn’s Theorem"
```
NEW:
```
alt="Επίπεδο γράφημα με έξι κορυφές, τα βήματα προσανατολισμού των ακμών του και τρία τέλεια ταιριάσματα με κόκκινο"
```
Evidence: image th4i/41_00.jpg viewed; the title in the alt text is replaced by a description.

## 42 — Bruck–Ryser–Chowla
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Πεπερασμένο προβολικό επίπεδο τάξης \(n\ge2\) είναι μια διάταξη από \(n^2+n+1\) σημεία και άλλες τόσες ευθείες, όπου κάθε ευθεία έχει \(n+1\) σημεία, από κάθε σημείο περνούν \(n+1\) ευθείες, δύο σημεία ορίζουν ακριβώς μία ευθεία και δύο ευθείες τέμνονται σε ακριβώς ένα σημείο.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Αν υπάρχει προβολικό επίπεδο τάξης \(n\) και \(n\equiv1\) ή \(2\pmod4\), τότε \(n=x^2+y^2\) για κάποιους ακεραίους \(x,y\).</div><div style="text-align: justify;">Έτσι αποκλείονται οι τάξεις 6, 14, 21, 22 και άπειρες άλλες. Η τάξη \(10=1^2+3^2\) δεν αποκλείεται από το θεώρημα· το 1989 όμως αποδείχθηκε με υπολογιστή (Lam, Thiel, Swiercz) ότι ούτε τέτοιο επίπεδο υπάρχει. Για την τάξη 12 το ερώτημα παραμένει ανοιχτό.</div><div style="text-align: justify;">Στην εικόνα βλέπουμε τα επίπεδα τάξης 2 (το επίπεδο του Fano, με 7 σημεία και 7 ευθείες) και τάξης 3 (13 σημεία και 13 ευθείες).</div><div style="text-align: justify;">Το θεώρημα δημοσίευσαν οι Bruck και Ryser το 1949, και σε γενικότερη μορφή οι Chowla και Ryser το 1950.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/BruckRyserChowla/TotDBRC.pdf: «If a projective plane of order n exists, with n ≡ 1 or 2 (mod 4) then n = x² + y² for some integers x and y»; axioms with n²+n+1 points and lines; «eliminates … 6, 14, 21, 22»; «Bruck and Ryser in 1949 and, in more general form, by Ryser and Chowla in 1950»; «In 1989 Lam, McCay, Swiercz and Thiel …: there is no projective plane of order 10». Wikipedia raw «Projective plane»: «whether there exists a finite projective plane of order N = 12 is still open»; web search 12/2026: no accepted resolution. Computed: orders ≤ 30 excluded: 6, 14, 21, 22, 30. Points counted in the picture: 7 and 13.

OLD:
```
alt="THEOREM OF THE DAY: The Bruck-Ryser-Chowla Theorem"
```
NEW:
```
alt="Τα προβολικά επίπεδα τάξης 2, με 7 σημεία, και τάξης 3, με 13 σημεία"
```
Evidence: image th4i/42_00.jpg viewed; the title in the alt text is replaced by a description.

## 43 — Erdős–Ko–Rado
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(n\ge2k\). Αν σε μια οικογένεια διαφορετικών υποσυνόλων του \(\{1,2,\ldots,n\}\), που έχουν όλα \(k\) στοιχεία, κάθε δύο σύνολα έχουν κοινό στοιχείο, τότε η οικογένεια έχει το πολύ\[\binom{n-1}{k-1}\]μέλη.</div><div style="text-align: justify;">Το φράγμα επιτυγχάνεται: παίρνουμε όλα τα υποσύνολα που περιέχουν ένα σταθερό στοιχείο. Για \(n=8\) και \(k=4\) το μέγιστο είναι \(\binom73=35\).</div><div style="text-align: justify;">Η εικόνα δείχνει την ιδέα της απόδειξης του Katona (1972). Γράφουμε τους αριθμούς 1 έως 8 κυκλικά με κάποια σειρά και κοιτάζουμε τις οκτώ τετράδες διαδοχικών αριθμών, που αναγράφονται στο κέντρο. Το πολύ 4 από αυτές μπορούν να έχουν ανά δύο κοινό στοιχείο. Εξετάζοντας όλες τις κυκλικές διατάξεις προκύπτει το φράγμα. Τα κόκκινα τόξα δείχνουν τις τετράδες 1, 3, 6, 7 και 3, 4, 5, 6. (Στην τελευταία γραμμή του πίνακα το σωστό είναι 1 2 3 7.)</div><div style="text-align: justify;">Οι Paul Erdős, Chao Ko και Richard Rado απέδειξαν το θεώρημα το 1938 και το δημοσίευσαν το 1961.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/EKR/TotDEKR.pdf: statement for n ≥ 2k; «n = 8 and k = 4. Following the ingenious 1972 proof by Gyula O.H. Katona»; bound reached by the sets containing a fixed element. Wikipedia raw «Erdős–Ko–Rado theorem»: «proved the theorem in 1938, but did not publish it until 1961». Computed: C(7,3)=35. The clockwise order in the picture is 1,7,3,6,4,5,8,2; its eight arcs are 1367, 3467, 3456, 4568, 2458, 1258, 1278, 1237: the last line of the picture (and of the PDF) «1 2 3 8» is wrong.

OLD:
```
alt="THEOREM OF THE DAY: The Erdos–Ko–Rado Theorem"
```
NEW:
```
alt="Οι αριθμοί 1 έως 8 γύρω από κύκλο, οι τετράδες διαδοχικών αριθμών στο κέντρο και δύο κόκκινα τόξα"
```
Evidence: image th4i/43_00.jpg viewed; the title in the alt text is replaced by a description.

## 44 — Ισοτιμίες Ramanujan
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(p(n)\) το πλήθος των διαμερίσεων του \(n\), δηλαδή των τρόπων να γραφτεί ως άθροισμα θετικών ακεραίων, ανεξάρτητα από τη σειρά των όρων. Για κάθε ακέραιο \(t\ge0\) ισχύει\[\begin{aligned}p(5t+4)&\equiv0\pmod5,\\ p(7t+5)&\equiv0\pmod7,\\ p(11t+6)&\equiv0\pmod{11}.\end{aligned}\]</div><div style="text-align: justify;">Παραδείγματα: \(p(4)=5\), \(p(5)=7\), \(p(6)=11\) και \(p(17)=297=11\cdot27\). Οι πέντε διαμερίσεις του 4 είναι οι \(4\), \(3+1\), \(2+2\), \(2+1+1\) και \(1+1+1+1\).</div><div style="text-align: justify;">Στην εικόνα οι γραμμές δείχνουν το υπόλοιπο του \(p(n)\) με το 5 (κόκκινη), το 7 (μπλε) και το 11 (πράσινη). Η κόκκινη, για παράδειγμα, μηδενίζεται σίγουρα στα \(n=4, 9, 14, 19,\ldots\), αλλά και σε άλλα σημεία, όπως στο \(n=7\). Οι φωτογραφίες είναι του Ramanujan και του Littlewood, στον οποίο αποδίδεται η φράση: «Κάθε θετικός ακέραιος είναι προσωπικός φίλος του Ramanujan».</div><div style="text-align: justify;">Ο Ramanujan δημοσίευσε το 1919 αποδείξεις για το 5 και το 7. Την απόδειξη για το 11 επιμελήθηκε ο Hardy από χειρόγραφό του, μετά τον θάνατό του το 1920.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/Ramanujan/TotDRamanujan.pdf: the three congruences; «Ramanujan published proofs of the congruences for 5 and 7 in 1919. His proof for mod 11 remained unpublished at the time of his death in 1920 and was written up by G.H. Hardy». Computed: congruences true for t<300; p(4)=5, p(5)=7, p(6)=11, p(17)=297=11·27; the residues p(n) mod 5, 7, 11 for n ≤ 45 coincide with the red, blue and green curve. Quote: Wikipedia raw «Srinivasa Ramanujan»: «Hardy quoted Littlewood as saying, "Every positive integer was one of [Ramanujan's] personal friends."» (Hardy 1921, p. lvii).

OLD:
```
alt="THEOREM OF THE DAY: The Ramanujan Partition Congruences"
```
NEW:
```
alt="Φωτογραφίες του Ramanujan και του Littlewood πάνω από γράφημα με τα υπόλοιπα του p(n) modulo 5, 7 και 11"
```
Evidence: image th4i/44_00.jpg viewed; the title in the alt text is replaced by a description.

## 45 — Sharkovsky
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Διατάσσουμε τους θετικούς ακεραίους ως εξής: πρώτα οι περιττοί από το 3 και πάνω, ύστερα τα διπλάσιά τους, τα τετραπλάσιά τους κ.ο.κ., και στο τέλος οι δυνάμεις του 2 με φθίνουσα σειρά:\[\begin{gathered}3,\,5,\,7,\ldots,\ 2\cdot3,\,2\cdot5,\,2\cdot7,\ldots,\\ 4\cdot3,\,4\cdot5,\,4\cdot7,\ldots,\ \ldots,\ 8,\,4,\,2,\,1.\end{gathered}\]</div><div style="text-align: justify;"><b>Θεώρημα.</b> Έστω συνεχής συνάρτηση \(f:\mathbb R\to\mathbb R\) που έχει σημείο περιόδου \(m\): μετά από \(m\) εφαρμογές της \(f\), και όχι νωρίτερα, το σημείο επιστρέφει στη θέση του. Τότε η \(f\) έχει σημείο περιόδου \(n\) για κάθε \(n\) που ακολουθεί το \(m\) στην παραπάνω διάταξη. Ειδικότερα, αν έχει σημείο περιόδου 3, έχει σημεία όλων των περιόδων.</div><div style="text-align: justify;">Η εικόνα αφορά την \(f(x)=rx(1-x)\) και δείχνει πού καταλήγουν οι επαναλήψεις \(f^m(x_0)\) για κάθε \(r\) από 0 έως 4: στο 0, σε έναν μη μηδενικό αριθμό, σε κύκλο δύο σημείων και ύστερα σε πιο σύνθετες συμπεριφορές. Στη στενή λωρίδα γύρω από το \(r=3{,}83\) εμφανίζεται κύκλος τριών σημείων· για \(r=3{,}835\) είναι περίπου ο \(0{,}152\to0{,}495\to0{,}959\). Εκεί υπάρχουν κύκλοι κάθε μήκους, αλλά είναι ασταθείς και δεν φαίνονται στο διάγραμμα.</div><div style="text-align: justify;">Το θεώρημα δημοσίευσε ο Ουκρανός μαθηματικός Oleksandr Sharkovsky το 1964.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Sharkovsky/TotDSharkovsky.pdf: ordering and statement for continuous f: R→R; «Suddenly, around r = 3.83, a window of order opens»; «O.M. Sharkovsky’s 1964 theorem». The PDF writes «f^m(x) = f(x)», a slip for f^m(x)=x; correct definition with least period: Wikipedia raw «Sharkovskii's theorem» («has least period m if, in addition, f^(k)(x)≠x for all 0<k<m»), which also gives 1964 and the remark that the other cycles «are not stable and therefore not visible». Computed iteration of rx(1−x): r=0.8→0; r=2→0.5; r=3.2→{0.51304, 0.79946}; r=3.835→{0.15207, 0.49451, 0.95863}.

OLD:
```
alt="THEOREM OF THE DAY: Sharkovsky’s Theorem"
```
NEW:
```
alt="Διάγραμμα διακλάδωσης της λογιστικής απεικόνισης rx(1−x) για r από 0 έως 4"
```
Evidence: image th4i/45_00.jpg viewed; the title in the alt text is replaced by a description.

## 46 — Taylor
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(f\) πραγματική συνάρτηση, \(n+1\) φορές παραγωγίσιμη σε ένα ανοιχτό διάστημα γύρω από το \(c\). Για κάθε \(x\ne c\) του διαστήματος υπάρχει \(\theta\) ανάμεσα στο \(x\) και στο \(c\) ώστε\[\begin{aligned}f(x)={}&f(c)+f'(c)(x-c)\\&+f''(c)\frac{(x-c)^2}{2!}+\cdots\\&+f^{(n)}(c)\frac{(x-c)^n}{n!}\\&+f^{(n+1)}(\theta)\frac{(x-c)^{n+1}}{(n+1)!}.\end{aligned}\]</div><div style="text-align: justify;">Ο τελευταίος όρος είναι το υπόλοιπο στη μορφή του Lagrange. Αν τείνει στο 0 όταν \(n\to\infty\), η \(f(x)\) ισούται με το άθροισμα της σειράς Taylor της.</div><div style="text-align: justify;">Η γραφική παράσταση δείχνει ότι αυτό δεν συμβαίνει πάντα. Είναι η συνάρτηση του Cauchy \(f(x)=e^{-1/x^2}\) με \(f(0)=0\). Όλες οι παράγωγοί της στο 0 είναι μηδέν, άρα η σειρά Maclaurin της είναι η μηδενική, ενώ \(f(x)\gt0\) για \(x\ne0\). Το θεώρημα όμως εξακολουθεί να ισχύει: για \(c=0\), \(n=2\) και \(x=\frac12\) το υπόλοιπο δίνει ακριβώς την τιμή \(e^{-4}\) όταν \(\theta\approx0{,}2715\).</div><div style="text-align: justify;">Ο Brook Taylor δημοσίευσε το θεώρημά του το 1715.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Taylor/TotDTaylor.pdf: statement; plotted f(x)=e^(−1/x²), f(0)=0, «every derivative of this function at x = 0 exists and is zero»; n=2, x=1/2: θ ≈ 0.2715442934149; Taylor 1715, remainder «due to Lagrange in the early 1800s». Computed: f(0.6)=0.0621765, f(0.5)=0.0183156 (as in the plot); solving f'''(θ)/6·(1/2)³=e^(−4) gives the single root θ=0.27154429341494665 in (0.01, 0.5). Wikipedia raw «Taylor's theorem»: Taylor 1715; Lagrange form with ξ between a and x.

OLD:
```
alt="THEOREM OF THE DAY: Taylor’s Theorem"
```
NEW:
```
alt="Ο τύπος του Taylor με το υπόλοιπο και η γραφική παράσταση της e^(−1/x²) από −0,6 έως 0,6"
```
Evidence: image th4i/46_00.jpg viewed; the title in the alt text is replaced by a description.

## 47 — Κινεζικό θεώρημα υπολοίπων
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(n_1,n_2,\ldots,n_r\) θετικοί ακέραιοι, ανά δύο πρώτοι μεταξύ τους, και \(y_1,y_2,\ldots,y_r\) οποιοιδήποτε ακέραιοι. Τότε το σύστημα\[x\equiv y_i\pmod{n_i},\qquad i=1,\ldots,r,\]έχει λύση, και η λύση είναι μοναδική modulo \(N=n_1n_2\cdots n_r\).</div><div style="text-align: justify;">Στην εικόνα ένα πλήθος στρατιωτών χωρίζεται σε τετράδες και περισσεύουν 3. Δεξιά φαίνεται η αρχή του χωρισμού των ίδιων στρατιωτών σε πεντάδες, όπου περισσεύουν 4 (το σχέδιο είναι κομμένο). Άρα \(x\equiv3\pmod4\) και \(x\equiv4\pmod5\), δηλαδή \(x\equiv19\pmod{20}\): οι δυνατές τιμές είναι 19, 39, 59, 79 και ούτω καθεξής. Οι 14 τετράδες και οι 3 μόνοι στρατιώτες δείχνουν ότι είναι 59.</div><div style="text-align: justify;">Το παλαιότερο γνωστό πρόβλημα αυτού του είδους βρίσκεται στο κινεζικό βιβλίο του Sunzi (3ος–5ος αιώνας μ.Χ.): ένας αριθμός αφήνει υπόλοιπα 2, 3 και 2 όταν διαιρεθεί με 3, 5 και 7. Η μικρότερη λύση είναι το 23.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/ChineseRemainder/TotDCRT.pdf: statement (positive, pairwise coprime moduli); «Divided into 4s: remainder 3; Divided into 5s: remainder 4», 79 ≡ 59 (mod 20), «59 must be right»; «dates back at least as early as the 3rd century … Mathematical Manual of Sun Zi». Wikipedia raw «Chinese remainder theorem»: «3rd to 5th century CE»; Sunzi’s example only, 23+105k. Computed: x≡3 (4), x≡4 (5) → 19, 39, 59, 79 (mod 20). Groups counted in the picture: 14 groups of four + 3 soldiers = 59.

OLD:
```
alt="THEOREM OF THE DAY: The Chinese Remainder Theorem"
```
NEW:
```
alt="Στρατιώτες χωρισμένοι σε τετράδες, με τρεις που περισσεύουν, και δεξιά η αρχή του χωρισμού σε πεντάδες"
```
Evidence: image th4i/47_00.jpg viewed; the title in the alt text is replaced by a description.

## 48 — Crank
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Διαμέριση ενός ακεραίου \(n\) είναι η γραφή του ως άθροισμα θετικών ακεραίων. Έστω διαμέριση \(\pi\), \(\lambda\) ο μεγαλύτερος όρος της, \(M\) το πλήθος των όρων που είναι ίσοι με 1 και \(N\) το πλήθος των όρων που είναι μεγαλύτεροι από \(M\). Ορίζουμε\[\operatorname{crank}(\pi)=\begin{cases}\lambda,&M=0,\\N-M,&M\gt0.\end{cases}\]</div><div style="text-align: justify;"><b>Θεώρημα.</b> Αν \(n\equiv6\pmod{11}\), τότε κάθε υπόλοιπο modulo 11 εμφανίζεται ίδιο πλήθος φορών ανάμεσα στους δείκτες crank των διαμερίσεων του \(n\).</div><div style="text-align: justify;">Έτσι οι διαμερίσεις χωρίζονται σε 11 ισοπληθείς κλάσεις, και αυτό εξηγεί γιατί το πλήθος τους \(p(n)\) διαιρείται με το 11. Ο ίδιος δείκτης εξηγεί και τις ισοτιμίες \(p(5t+4)\equiv0\pmod5\) και \(p(7t+5)\equiv0\pmod7\).</div><div style="text-align: justify;">Μικρό παράδειγμα: οι διαμερίσεις \(4\), \(3+1\), \(2+2\), \(2+1+1\), \(1+1+1+1\) έχουν crank \(4, 0, 2, -2, -4\), δηλαδή υπόλοιπα \(4, 0, 2, 3, 1\) με το 5.</div><div style="text-align: justify;">Ο πίνακας της εικόνας αφορά τις 297 διαμερίσεις του 17: κάθε υπόλοιπο από 0 έως 10 εμφανίζεται 27 φορές. Στην εικόνα φαίνεται μόνο μέρος του πίνακα, 220 από τα 297 τετράγωνα.</div><div style="text-align: justify;">Την ύπαρξη ενός τέτοιου δείκτη είχε εικάσει ο Freeman Dyson το 1944· τον ορισμό βρήκαν οι George Andrews και Frank Garvan το 1988.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/Crank/TotDCrank.pdf: definition and statement; «9 occurs a total of 27 times in the table, as does each other residue mod 11»; also mod 5 and 7. Computed: crank residues equidistributed for n=4 (mod 5), 5 (mod 7), 6, 17 (27 each), 28 (338 each) (mod 11); the 297 cells of the PDF table: 27 of each residue. The crop shows the last 20 of 27 columns, 220 cells. Wikipedia raw «Crank of a partition»: Dyson «hypothesised its existence in a 1944 paper», «In 1988, George E. Andrews and Frank Garvan discovered a definition».

OLD:
```
alt="THEOREM OF THE DAY: The Andrews–Garvan–Dyson Crank"
```
NEW:
```
alt="Χρωματιστός πίνακας με τα υπόλοιπα modulo 11 του δείκτη crank για διαμερίσεις του 17"
```
Evidence: image th4i/48_00.jpg viewed; the title in the alt text is replaced by a description.

## 49 — Πλατωνικά στερεά
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Υπάρχουν ακριβώς πέντε κανονικά κυρτά πολύεδρα: το τετράεδρο, ο κύβος, το οκτάεδρο, το δωδεκάεδρο και το εικοσάεδρο.</div><div style="text-align: justify;">Κανονικό λέγεται ένα κυρτό πολύεδρο όταν όλες οι έδρες του είναι ίσα κανονικά πολύγωνα και σε κάθε κορυφή συναντιέται το ίδιο πλήθος εδρών.</div><div style="text-align: justify;">Γιατί δεν υπάρχει έκτο; Σε κάθε κορυφή συναντιούνται τουλάχιστον τρεις έδρες και οι γωνίες τους έχουν άθροισμα μικρότερο από \(360^\circ\). Άρα οι έδρες είναι 3, 4 ή 5 ισόπλευρα τρίγωνα (\(60^\circ\) το καθένα), 3 τετράγωνα (\(90^\circ\)) ή 3 κανονικά πεντάγωνα (\(108^\circ\)). Τρία κανονικά εξάγωνα δίνουν ήδη \(3\cdot120^\circ=360^\circ\). Κάθε μία από τις πέντε περιπτώσεις δίνει ένα στερεό.</div><div style="text-align: justify;">Στην εικόνα βλέπουμε το τετράεδρο (πράσινο), τον κύβο (κόκκινο), το οκτάεδρο (κίτρινο), το εικοσάεδρο (μοβ) και το δωδεκάεδρο (γαλάζιο).</div><div style="text-align: justify;">Η πρώτη απόδειξη αποδίδεται, πιθανότατα, στον Θεαίτητο τον Αθηναίο (περ. 417–369 π.Χ.). Ο Ευκλείδης αφιερώνει στα πέντε στερεά το 13ο και τελευταίο βιβλίο των Στοιχείων.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Platonic/TotDPlatonic.pdf: «There are precisely five regular convex polyhedra»; «Theaetetus of Athens (c. 417-c. 369 BC) gave what is probably the first proof»; «their theory occupies the whole of the final, thirteenth book». Wikipedia raw «Platonic solid»: «may have been responsible for the first known proof that no other convex regular polyhedra exist»; Euclid Book XIII, Prop. 18. Computed: q·(180−360/p) < 360 with p,q ≥ 3 gives exactly (3,3),(4,3),(3,4),(5,3),(3,5); 6·60=4·90=360, 4·108=432, 3·120=360.

OLD:
```
alt="THEOREM OF THE DAY: Theaetetus’ Theorem on the Platonic Solids"
```
NEW:
```
alt="Τα πέντε πλατωνικά στερεά: τετράεδρο, κύβος, οκτάεδρο, εικοσάεδρο και δωδεκάεδρο"
```
Evidence: image th4i/49_00.jpg viewed; the title in the alt text is replaced by a description.

## TITLE 34: Οι θετικοί ρητοί αριθμοί είναι αριθμήσιμοι: Απαρίθμηση με το δέντρο Calkin–Wilf
## TITLE 35: Θεώρημα de Moivre: (cos θ + i sin θ)ⁿ = cos nθ + i sin nθ και οι n-οστές ρίζες
## TITLE 36: Θεώρημα του Pick: Εκτίμηση εμβαδού όταν το πολύγωνο δεν έχει κορυφές στο πλέγμα
## TITLE 37: Τύπος του Brahmagupta: Εμβαδόν εγγεγραμμένου τετραπλεύρου από τις πλευρές του
## TITLE 38: Θεώρημα αναδιάταξης του Riemann: Η ίδια σειρά με όποιο άθροισμα θέλουμε
## TITLE 39: Φράγμα του Singmaster: Πόσες φορές εμφανίζεται ένας αριθμός στο τρίγωνο του Pascal;
## TITLE 40: Τύπος του Viète: Το 2/π ως άπειρο γινόμενο με διαδοχικές ρίζες του 2
## TITLE 41: Θεώρημα του Kasteleyn: Πλήθος τέλειων ταιριασμάτων επίπεδου γραφήματος με ορίζουσα
## TITLE 42: Θεώρημα Bruck–Ryser–Chowla: Πότε αποκλείεται ένα προβολικό επίπεδο τάξης n
## TITLE 43: Θεώρημα Erdős–Ko–Rado: Πόσα υποσύνολα με k στοιχεία τέμνονται όλα ανά δύο;
## TITLE 44: Ισοτιμίες του Ramanujan για τις διαμερίσεις ακεραίων με μέτρο 5, 7 και 11
## TITLE 45: Θεώρημα του Sharkovsky: Αν υπάρχει σημείο περιόδου 3, υπάρχουν όλες οι περίοδοι
## TITLE 46: Θεώρημα Taylor με υπόλοιπο Lagrange και το παράδειγμα της e^(−1/x²)
## TITLE 47: Κινεζικό θεώρημα υπολοίπων: Στρατιώτες σε τετράδες και πεντάδες, πόσοι είναι;
## TITLE 48: Ο δείκτης crank των διαμερίσεων: 11 ισοπληθείς κλάσεις (Andrews, Garvan, Dyson)
## TITLE 49: Τα πέντε πλατωνικά στερεά: Γιατί δεν υπάρχει έκτο κανονικό κυρτό πολύεδρο

## IMG 43: Last line of the table in the centre of the disc reads «1 2 3 8»; for the cyclic order shown (1,7,3,6,4,5,8,2) the last arc 2,1,7,3 gives 1 2 3 7. Same slip in today's PDF. Not essential: the new text of the post states the correct line, keep the picture.

## UNVERIFIED
(none)

## NOTES
- No DRAFT, no DEADLINK, no DUP. All 16 PDFs opened with WebFetch (one at a time) and were read.
- Math delimiters: the posts had no formulas; the new texts use \( \) and \[ \] (as in th1).
- #36: same theorem as th1 #23, th2 #29, th8 #27/#33/#35, but this sheet has its own example (a rotated polygon squeezed between two lattice polygons): keep.
- #43 / th3 #49 (permutation version of Erdős–Ko–Rado): different theorems, keep both. #44 and #48 belong together (crank explains the congruences), different content.
- #46 / eisatopon 2024/04/taylor.html, #40 / label «Αριθμός π», #47 / 2024/05/blog-post_177.html: same subject, own sheet, keep.
- #34: the PDF says the tree goes back to Stern (1858) and Brocot (1860); the rule in the picture is that of the Calkin–Wilf tree (Wikipedia), so I named that one and left Stern/Brocot out.
- #39: crop of the sheet, cut at the right edge («Proof of O(log k)»); in the PDF the last step has the misprint «2 + 2 log k = O(k)» (should be O(log k)), not visible in the crop. The picture's heading mentions blue triangles, which are not in the crop.
- #41: the crop shows three of the four perfect matchings; the text gives the fourth.
- #42: the PDF says «John McCay»; the post names only Lam, Thiel and Swiercz. The status of order 12 was checked in Wikipedia and by web search on 25/12/2026 (an unreviewed preprint arXiv 1707.02208 claims non-existence; still listed as open).
- #45: the PDF defines period by «f^m(x) = f(x)» (misprint); the post has the correct definition.
- #47: the right part of the picture (division in fives) is cut; the text says so.

## DESC
- 34: Οι θετικοί ρητοί αντιστοιχίζονται ένας προς έναν με τους θετικούς ακεραίους, με απαρίθμηση από το δέντρο των Calkin–Wilf.
- 35: Διατύπωση του θεωρήματος de Moivre και εφαρμογή στις κυβικές ρίζες του 1, στις πέμπτες του π και στις έβδομες του 10.
- 36: Ο τύπος K = I + B/2 − 1 για πολύγωνα πλέγματος και εκτίμηση του εμβαδού ενός στραμμένου πολυγώνου με δύο άλλα.
- 37: Ο τύπος για το εμβαδόν εγγεγραμμένου τετραπλεύρου, ένα αριθμητικό παράδειγμα και η σχέση του με τον τύπο του Ήρωνα.
- 38: Μια σειρά που συγκλίνει υπό συνθήκη αναδιατάσσεται ώστε να δώσει όποιο άθροισμα θέλουμε· παράδειγμα η σειρά του Leibniz.
- 39: Κάθε ακέραιος k > 1 εμφανίζεται στο τρίγωνο του Pascal το πολύ C·log k φορές· το 3003 εμφανίζεται οκτώ.
- 40: Το 2/π ως άπειρο γινόμενο με φωλιασμένες τετραγωνικές ρίζες του 2 και η κατασκευή τους με κανόνα και διαβήτη.
- 41: Το πλήθος των τέλειων ταιριασμάτων επίπεδου γραφήματος είναι η ρίζα μιας ορίζουσας· παράδειγμα γράφημα με 6 κορυφές.
- 42: Αν υπάρχει προβολικό επίπεδο τάξης n ≡ 1 ή 2 (mod 4), το n είναι άθροισμα δύο τετραγώνων· έτσι αποκλείονται οι τάξεις 6 και 14.
- 43: Το μέγιστο πλήθος υποσυνόλων με k στοιχεία που τέμνονται ανά δύο και η ιδέα της κυκλικής απόδειξης του Katona.
- 44: Το πλήθος p(n) των διαμερίσεων διαιρείται με 5, 7 ή 11 όταν το n ανήκει σε ορισμένες αριθμητικές προόδους.
- 45: Η διάταξη του Sharkovsky δείχνει ποιες περιόδους συνεπάγεται η περίοδος m μιας συνεχούς συνάρτησης, με παράδειγμα την rx(1−x).
- 46: Ο τύπος του Taylor με υπόλοιπο Lagrange και μια συνάρτηση με μηδενική σειρά Maclaurin που δεν είναι η μηδενική.
- 47: Σύστημα ισοτιμιών με μέτρα πρώτα μεταξύ τους έχει μοναδική λύση modulo το γινόμενό τους· παράδειγμα με στρατιώτες.
- 48: Ο δείκτης crank χωρίζει τις διαμερίσεις του n ≡ 6 (mod 11) σε 11 ισοπληθείς κλάσεις, π.χ. τις 297 διαμερίσεις του 17.
- 49: Υπάρχουν ακριβώς πέντε κανονικά κυρτά πολύεδρα και η εξήγηση βρίσκεται στο άθροισμα των γωνιών σε κάθε κορυφή.
