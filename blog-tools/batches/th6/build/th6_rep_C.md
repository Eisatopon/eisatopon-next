# th6 group C — posts 34–49

## 34 — Τάφροι του Gauss
OLD:
```
<div>Click <a href="https://www.theoremoftheday.org/NumberTheory/GordonMoat/TotDGordonMoat.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Το πρόβλημα.</b> Ακέραιοι του Gauss λέγονται οι μιγαδικοί \(a+bi\) με \(a,b\) ακεραίους. Πρώτοι λέγονται όσοι αναλύονται μόνο τετριμμένα, με παράγοντα \(\pm1\) ή \(\pm i\) (τα \(\pm1,\pm i\) δεν μετρούν ως πρώτοι). Ο 5 δεν είναι πρώτος, αφού \(5=(1+2i)(1-2i)\). Μπορούμε να πάμε από το 0 ως το άπειρο πατώντας μόνο σε πρώτους του Gauss, με βήματα που δεν ξεπερνούν ένα σταθερό μήκος \(D\);</div><div style="text-align: justify;"><b>Θεώρημα.</b> Κάθε ευθεία που περνά από δύο διαφορετικούς ακεραίους του Gauss περιέχει ακεραίους του Gauss οσοδήποτε μακριά από κάθε πρώτο του Gauss. Άρα σε ευθεία γραμμή ο περίπατος είναι αδύνατος (Gethner, Wagon και Wick, 1998).</div><div style="text-align: justify;">Οι πράσινες κουκκίδες της εικόνας είναι οι πρώτοι του Gauss. Η διακεκομμένη κόκκινη γραμμή δείχνει μια «τάφρο» πλάτους μεγαλύτερου από 2, και λόγω συμμετρίας αρκεί να τη βρούμε σε γωνία 45°. Με βήματα μήκους ως 2 δεν φτάνουμε πιο μακριά από τον \(42+17i\) και τους συμμετρικούς του.</div><div style="text-align: justify;">Το ερώτημα έθεσε ο Basil Gordon το 1962. Υπολογισμοί του Tsuchimura (2005) έδειξαν ότι ούτε βήματα ως 6 αρκούν. Τον Σεπτέμβριο του 2026 η OpenAI δημοσίευσε απόδειξη, ελεγμένη στο σύστημα Lean, ότι η απάντηση είναι αρνητική για κάθε \(D\).</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/NumberTheory/GordonMoat/TotDGordonMoat.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/GordonMoat/TotDGordonMoat.pdf: statement; «Still unsolved, Basil Gordon's 1962 question» (out of date). MathWorld https://mathworld.wolfram.com/GaussianMoatProblem.html: «OpenAI (2026) gave a Lean-formalized proof that the answer is negative … Independent checks of the formal proof cover both the uniform bound and the nonexistence of an infinite walk». Paper «Bounded-Step Walks on Gaussian Primes», OpenAI, September 26, 2026 (github.com/openai/math): «We prove the Gaussian moat conjecture: no infinite walk through distinct Gaussian primes can have bounded steps»; «Tsuchimura obtained a finite bound on the distance reachable with steps of length at most 6 from the origin». Wikipedia raw «Gaussian moat»: posed 1962 by Gordon, Tsuchimura 2005. Computed: steps <= 2 from 0 reach 720 primes, farthest 42+17i (distance 45.31).

OLD:
```
alt="THEOREM OF THE DAY: A Theorem Under Construction A Theorem about Gaussian Moats (a Theorem under Construction!)"
```
NEW:
```
alt="Οι πρώτοι του Gauss ως πράσινες κουκκίδες στο μιγαδικό επίπεδο και μια διακεκομμένη γραμμή που δείχνει τάφρο πλάτους πάνω από 2"
```
Evidence: image th6i/34_00.jpg viewed; the title in the alt text is replaced by a description.

## 35 — Wolstenholme
OLD:
```
Click on image.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν ο \(p\ge5\) είναι πρώτος αριθμός, τότε\[\binom{2p-1}{p-1}\equiv1\pmod{p^3}.\]</div><div style="text-align: justify;">Για παράδειγμα, για \(p=5\) είναι \(\binom94=126=1+5^3\), και για \(p=7\) είναι \(\binom{13}{6}=1716=1+5\cdot7^3\). Για \(p=3\) δεν ισχύει: \(\binom52=10\), που αφήνει υπόλοιπο 10 και όχι 1 με το \(27\).</div><div style="text-align: justify;">Η εικόνα δείχνει το τρίγωνο του Pascal. Τα ροζ πλαίσια ξεκινούν από τις γραμμές των πρώτων \(p=3,5,7\) και κατεβαίνουν ως τους αριθμούς \(\binom{2p-1}{p-1}\), δηλαδή τους 10, 126 και 1716.</div><div style="text-align: justify;">Ο Charles Babbage απέδειξε το 1819 την ασθενέστερη ισοτιμία με μέτρο \(p^2\), και ο Joseph Wolstenholme το 1862 αυτή με μέτρο \(p^3\). Με μέτρο \(p^4\) η ισοτιμία ισχύει σπάνια: οι μόνοι γνωστοί τέτοιοι πρώτοι είναι οι 16843 και 2124679.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/Wolstenholme/TotDWolstenholme.pdf: «If p ≥ 5 is prime, then C(2p−1,p−1) ≡ 1 mod p^3»; Babbage 1819, Wolstenholme 1862; 16843 and 2124679. Wikipedia raw «Wolstenholme's theorem»: «The only known Wolstenholme primes so far are 16843 and 2124679 … any other must be greater than 10^11». Computed: C(9,4)−1 = 125·1, C(13,6)−1 = 343·5, C(5,2)=10 (mod 27: 10), residue 0 for p = 5,…,19. Rows of the triangle in the picture checked.

OLD:
```
alt="THEOREM OF THE DAY: Wolstenholme’s Theorem"
```
NEW:
```
alt="Το τρίγωνο του Pascal με ροζ πλαίσια στις γραμμές των πρώτων αριθμών, που καταλήγουν στους 10, 126 και 1716"
```
Evidence: image th6i/35_00.jpg viewed; the title in the alt text is replaced by a description.

## 36 — Cayley
OLD:
```
<div>Click <a href="https://www.theoremoftheday.org/GroupTheory/Cayley/TotDCayley.pdf">here</a>. </div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Κάθε πεπερασμένη ομάδα \(G\) με \(n\) στοιχεία είναι ισόμορφη με υποομάδα της συμμετρικής ομάδας \(S_n\), δηλαδή της ομάδας όλων των μεταθέσεων \(n\) αντικειμένων.</div><div style="text-align: justify;">Η ιδέα: αν πολλαπλασιάσουμε όλα τα στοιχεία της \(G\) από αριστερά με ένα σταθερό \(g\), τα στοιχεία απλώς αλλάζουν θέσεις. Έτσι κάθε \(g\) δίνει μια μετάθεση, και διαφορετικά \(g\) δίνουν διαφορετικές μεταθέσεις.</div><div style="text-align: justify;">Η εικόνα δείχνει το γράφημα Cayley της ομάδας των 8 συμμετριών του τετραγώνου, που γράφεται εδώ \(D_8\). Οι κορυφές είναι οι τέσσερις στροφές και οι τέσσερις ανακλάσεις. Το μπλε βέλος είναι στροφή κατά 90° και σχηματίζει δύο κύκλους με 4 κορυφές. Το κόκκινο είναι η ανάκλαση που ανταλλάσσει αριστερά και δεξιά, και σχηματίζει τέσσερα ζευγάρια. Στην εικόνα \(\tau=2\pi\), άρα \(\tau/4\) σημαίνει 90°.</div><div style="text-align: justify;">Ο Arthur Cayley δημοσίευσε το θεώρημα το 1854.</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/GroupTheory/Cayley/TotDCayley.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/Cayley/TotDCayley.pdf: «A finite group of order n is isomorphic to a subgroup of the symmetric group on n points»; «rotation by a quarter-turn permutes D8 in two 4-cycles; the West–East flip in four 2-cycles»; «published the theorem in 1854». Wikipedia raw «Cayley's theorem»: the map g -> l_g is an injective homomorphism. Corner labels of the 8 squares in the picture followed along all blue and red arrows: consistent.

OLD:
```
alt="THEOREM OF THE DAY: Cayley’s Theorem"
```
NEW:
```
alt="Γράφημα Cayley των οκτώ συμμετριών του τετραγώνου: μπλε βέλη για τη στροφή 90° και κόκκινα για την ανάκλαση"
```
Evidence: image th6i/36_00.jpg viewed; the title in the alt text is replaced by a description.

## 37 — MacWilliams
OLD:
```
<div style="text-align: justify;">Click <a href="https://www.theoremoftheday.org/InformationTheory/MacWilliams/TotDMacWilliams.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(C\) γραμμικός κώδικας μήκους \(n\) πάνω από το σώμα με \(q\) στοιχεία και \(C^\perp\) ο δυϊκός του, δηλαδή οι λέξεις που έχουν εσωτερικό γινόμενο 0 με κάθε λέξη του \(C\). Βάρος μιας λέξης είναι το πλήθος των μη μηδενικών ψηφίων της. Αν \(A_w\) είναι το πλήθος των λέξεων του \(C\) με βάρος \(w\) και\[W_C(x,y)=\sum_{w=0}^{n}A_w\,x^wy^{n-w},\]τότε\[W_{C^\perp}(x,y)=\frac1{|C|}\,W_C\bigl(y-x,\;y+(q-1)x\bigr).\]</div><div style="text-align: justify;">Η εικόνα δείχνει λέξεις του \(C^\perp\) σε ένα παράδειγμα με \(q=3\), \(n=5\). Ο \(C\) έχει 9 λέξεις και παράγεται από τις 10110 και 01202, με\[W_C=y^5+4x^3y^2+2x^4y+2x^5.\]Ο τύπος δίνει\[W_{C^\perp}=y^5+4x^2y^3+8x^3y^2+12x^4y+2x^5,\]άρα ο \(C^\perp\) έχει \(1+4+8+12+2=27\) λέξεις. Το βρίσκουμε χωρίς να τις γράψουμε.</div><div style="text-align: justify;">Η ταυτότητα βρίσκεται στη διδακτορική διατριβή της Jessie MacWilliams στο Harvard, στις αρχές της δεκαετίας του 1960.</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/InformationTheory/MacWilliams/TotDMacWilliams.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/InformationTheory/MacWilliams/TotDMacWilliams.pdf: statement; W(C)=y^5+4x^3y^2+2x^4y+2x^5, W(C⊥)=y^5+4x^2y^3+8x^3y^2+12x^4y+2x^5; «In 1961, Jessie MacWilliams took leave … to complete (in one year!) a PhD at Harvard … appeared in her dissertation». Computed by enumeration of all 243 words: |C|=9, |C⊥|=27, both enumerators and the identity confirmed; weights of f+g, f+h, f+2g+h, 2f+2g+2h in the picture 4, 4, 5, 4 correct. Wikipedia raw «Enumerator polynomial»: case q=2, W(C⊥;x,y) = W(C;y−x,y+x)/|C|.

OLD:
```
alt="THEOREM OF THE DAY: MacWilliams’ Identity"
```
NEW:
```
alt="Πίνακας με λέξεις του δυϊκού κώδικα μήκους 5 με ψηφία 0, 1, 2 και τα βάρη τους"
```
Evidence: image th6i/37_00.jpg viewed; the title in the alt text is replaced by a description.

## 38 — Wedderburn–Artin
OLD:
```
<div style="text-align: justify;">Click <a href="https://www.theoremoftheday.org/Algebra/Wedderburn/TotDWedderburn.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Κάθε ημιαπλή άλγεβρα \(A\) πεπερασμένης διάστασης πάνω από ένα σώμα είναι ισόμορφη με ευθύ γινόμενο αλγεβρών πινάκων πάνω από άλγεβρες με διαίρεση:\[A\cong M_{n_1}(D_1)\times\cdots\times M_{n_r}(D_r).\]Άλγεβρα με διαίρεση είναι εκείνη όπου κάθε μη μηδενικό στοιχείο έχει αντίστροφο.</div><div style="text-align: justify;">Η εικόνα δίνει ένα μικρό παράδειγμα πάνω από τους μιγαδικούς, με τέσσερα σύμβολα \(x_{11},x_{12},x_{21},x_{22}\). Οι κανόνες, που στην εικόνα φαίνονται κομμένοι, είναι τρεις: \(x_{ij}^2=x_{ij}\), τα σύμβολα αντιμετατίθενται, και δύο διαφορετικά σύμβολα της ίδιας γραμμής ή στήλης έχουν γινόμενο 0. Το γινόμενο της εικόνας βγαίνει\[\begin{aligned}&(x_{11}-2x_{12}x_{21})(x_{22}-x_{12}-x_{11}x_{22})\\&\qquad=2x_{12}x_{21}.\end{aligned}\]</div><div style="text-align: justify;">Η άλγεβρα αυτή έχει διάσταση 6 και, κατά το θεώρημα, είναι ισόμορφη με την \(\mathbb C^6\), δηλαδή με έξι πίνακες \(1\times1\).</div><div style="text-align: justify;">Το θεώρημα είναι του Joseph Wedderburn (1907). Ο Emil Artin το επέκτεινε αργότερα σε δακτυλίους.</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/Algebra/Wedderburn/TotDWedderburn.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/Algebra/Wedderburn/TotDWedderburn.pdf: statement; the three rules (idempotent, commutative, x_ij·x_kl=0 if i=k or j=l but not both), the product = 2x12x21, dimension 6, C^6; «this 1907 theorem of Joseph Wedderburn … Emil Artin was later to extend this description into the domain of ring theory». Wikipedia raw «Wedderburn–Artin theorem»: version for finite-dimensional semisimple k-algebras. Computed with the rules: product = 2·x12·x21; the six elements e1,…,e6 of the PDF are orthogonal idempotents with sum the unit. The picture is a crop (rules and right side of the example cut off), so they are given in the text.

OLD:
```
alt="THEOREM OF THE DAY: The Wedderburn-Artin Theorem"
```
NEW:
```
alt="Πίνακας 2×2 με τα σύμβολα x₁₁, x₁₂, x₂₁, x₂₂ που παράγουν μια ημιαπλή άλγεβρα και ένα γινόμενο στοιχείων της"
```
Evidence: image th6i/38_00.jpg viewed; the title in the alt text is replaced by a description.

## 39 — Κάλπη του Bertrand
OLD:
```
<div style="text-align: justify;">Click <a href="extension://bfdogplmndidlpjfhoijckpakkdjkkil/pdf/viewer.html?file=https%3A%2F%2Fwww.theoremoftheday.org%2FStatistics%2FBallot%2FTotDBertrandsBallot.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Σε μια εκλογή ο υποψήφιος \(a\) παίρνει \(m\) ψήφους και ο \(b\) παίρνει \(n\), με \(m\gt kn\) για κάποιον θετικό ακέραιο \(k\). Οι ψήφοι καταμετρούνται σε τυχαία σειρά. Η πιθανότητα να έχει ο \(a\), από την πρώτη ψήφο ως την τελευταία, πάντα περισσότερες από \(k\) φορές τις ψήφους του \(b\) είναι\[\frac{m-kn}{m+n}.\]</div><div style="text-align: justify;">Παράδειγμα με \(k=1\), \(m=3\), \(n=2\): από τις 10 δυνατές σειρές μόνο οι \(aaabb\) και \(aabab\) κρατούν τον \(a\) πάντα μπροστά. Η πιθανότητα είναι \(\frac{2}{10}=\frac{3-2}{3+2}\).</div><div style="text-align: justify;">Η εικόνα εξηγεί τον αριθμητή με το λήμμα του κύκλου. Αν βάλουμε τις ψήφους σε κύκλο, υπάρχουν ακριβώς \(m-kn\) σημεία εκκίνησης από τα οποία, σε μια πλήρη στροφή, ο \(a\) προηγείται πάντα όπως θέλουμε. Στο σχήμα είναι \(m=14\), \(n=4\), \(k=3\), άρα τα σημεία αυτά είναι \(14-12=2\).</div><div style="text-align: justify;">Για \(k=1\) το αποτέλεσμα είχε δημοσιεύσει ο Whitworth το 1878, αλλά πήρε το όνομα του Joseph Bertrand, που το βρήκε ξανά το 1887. Το λήμμα του κύκλου είναι των Dvoretzky και Motzkin (1947).</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/Statistics/Ballot/TotDBertrandsBallot.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: The old link is a browser-extension address (extension://…) and opens nothing; the real PDF https://www.theoremoftheday.org/Statistics/Ballot/TotDBertrandsBallot.pdf opens through WebFetch. PDF: statement (m − kn)/(m + n); picture k=3, «m − kn = 14 − 3 × 4 = 2»; Bertrand 1887; Dvoretzky and Motzkin 1947. Wikipedia raw «Bertrand's ballot theorem»: «first published by W. A. Whitworth in 1878 … rediscovered it in 1887». Computed by enumeration: (m,n,k)=(3,2,1): 2 of 10; (3,1,2): 1 of 4; (5,2,2): 3 of 21; (7,2,3): 4 of 36; (6,3,1): 28 of 84, all equal to the formula. Cycle of the picture a^6 b a^2 b a^2 b a^4 b: exactly 2 good starting points for k=3.

OLD:
```
alt="THEOREM OF THE DAY: Bertrand’s Ballot Theorem"
```
NEW:
```
alt="Ψήφοι a και b γύρω από έναν κύκλο, με χρωματιστές ζώνες που απαλείφουν τρία a για κάθε b, και το λήμμα του κύκλου"
```
Evidence: image th6i/39_00.jpg viewed; the title in the alt text is replaced by a description.

## 40 — Germain
OLD:
```
<div style="text-align: justify;">Click <a href="https://www.theoremoftheday.org/NumberTheory/Germain/TotDGermain.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(p\) περιττός πρώτος για τον οποίο και ο \(2p+1\) είναι πρώτος. Αν κανένας από τους ακεραίους \(x,y,z\) δεν διαιρείται με τον \(p\), τότε\[x^p+y^p\neq z^p.\]Άρα, για τέτοιον εκθέτη \(p\), σε κάθε αντιπαράδειγμα στο Τελευταίο Θεώρημα του Fermat ένας από τους \(x,y,z\) θα ήταν πολλαπλάσιο του \(p\).</div><div style="text-align: justify;">Κάτω από το 100 οι πρώτοι αυτοί είναι οι 3, 5, 11, 23, 29, 41, 53, 83 και 89. Για το 5, για παράδειγμα, ο \(2\cdot5+1=11\) είναι πρώτος, και κάθε πέμπτη δύναμη αφήνει με το 11 υπόλοιπο 0, 1 ή 10.</div><div style="text-align: justify;">Η εικόνα δείχνει τι ήταν γνωστό το 1820 για τους εκθέτες ως το 100. Πράσινοι είναι οι 1, 2, 3 και 4, που είχαν ξεκαθαριστεί. Τα κόκκινα ερωτηματικά είναι οι πρώτοι από το 5 και πάνω. Αρκεί να λυθούν αυτοί, γιατί κάθε εκθέτης μεγαλύτερος του 2 διαιρείται με το 4 ή με περιττό πρώτο.</div><div style="text-align: justify;">Η Sophie Germain (1776–1831) βρήκε στις αρχές της δεκαετίας του 1820 ένα γενικότερο κριτήριο, που καλύπτει την περίπτωση αυτή για όλους τους περιττούς πρώτους κάτω από το 100.</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/NumberTheory/Germain/TotDGermain.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/Germain/TotDGermain.pdf: statement; «the state of play regarding FLT in 1820: integer solutions … had been ruled out only for n = 3 and 4»; «In the early 1820s Sophie Germain…»; «her full theorem is even more powerful … she turned all the red squares amber»; 1776–1831. Wikipedia raw «Sophie Germain's theorem»: «Germain identified such an auxiliary prime q for every prime less than 100». Computed: odd p < 100 with 2p+1 prime: 3, 5, 11, 23, 29, 41, 53, 83, 89; fifth powers mod 11: {0, 1, 10}; the red cells of the picture are exactly the primes 5,…,97.

OLD:
```
alt="THEOREM OF THE DAY: Germain’s Theorem"
```
NEW:
```
alt="Πίνακας των αριθμών 1 έως 100: πράσινοι οι 1 έως 4 και κόκκινα ερωτηματικά στις θέσεις των πρώτων από το 5 και πάνω"
```
Evidence: image th6i/40_00.jpg viewed; the title in the alt text is replaced by a description.

## 41 — Tverberg
OLD:
```
<div style="text-align: justify;">Click <a href="https://www.theoremoftheday.org/GeometryAndTrigonometry/Tverberg/TotDTverberg.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(r\) θετικός ακέραιος. Κάθε σύνολο με τουλάχιστον\[(d+1)(r-1)+1\]σημεία του \(d\)-διάστατου χώρου χωρίζεται σε \(r\) ξένα μεταξύ τους υποσύνολα, των οποίων οι κυρτές θήκες έχουν κοινό σημείο. Κυρτή θήκη ενός συνόλου σημείων είναι το μικρότερο κυρτό σύνολο που τα περιέχει: για τρία μη συνευθειακά σημεία είναι ένα τρίγωνο.</div><div style="text-align: justify;">Στην εικόνα είναι \(d=3\) και \(r=3\), οπότε χρειάζονται \(4\cdot2+1=9\) σημεία, τα \(a,b,\ldots,i\). Χωρίζονται σε τρεις τριάδες: το κόκκινο τρίγωνο \(adh\), το πράσινο \(bcf\) και το γαλάζιο \(egi\). Και τα τρία περνούν από το σημείο \(\left(\frac12,\frac32,\frac12\right)\).</div><div style="text-align: justify;">Το πλήθος 9 δεν μικραίνει: αν βγάλουμε το \(i\), τα οκτώ σημεία που μένουν δεν χωρίζονται με τέτοιον τρόπο.</div><div style="text-align: justify;">Το θεώρημα δημοσίευσε ο Νορβηγός Helge Tverberg το 1966. Η περίπτωση \(r=2\) είναι το θεώρημα του Radon (1921).</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/GeometryAndTrigonometry/Tverberg/TotDTverberg.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Tverberg/TotDTverberg.pdf: statement; d=r=3 needs 9 points; «a set of 8 points which cannot be partitioned»; point (1/2, 3/2, 1/2); 1966, Radon 1921. Wikipedia raw «Tverberg's theorem»: (d+1)(r−1)+1 points. Computed by linear programming with the coordinates of the picture: adh, bcf, egi meet at (0.5, 1.5, 0.5); none of the partitions of a,…,h into 3 parts has a common point. (The PDF writes (3−1)(3+1)+1 = 9.)

OLD:
```
alt="THEOREM OF THE DAY: The Tverberg Partition Theorem"
```
NEW:
```
alt="Εννέα σημεία στον χώρο χωρισμένα σε τρία τρίγωνα, κόκκινο, πράσινο και γαλάζιο, που έχουν ένα κοινό σημείο"
```
Evidence: image th6i/41_00.jpg viewed; the title in the alt text is replaced by a description.

## 42 — Cantor, δυναμοσύνολο
OLD:
```
<div style="text-align: justify;">Click <a href="https://www.theoremoftheday.org/LogicAndComputerScience/Cantor/TotDCantor.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε σύνολο \(X\) δεν υπάρχει αντιστοιχία ένα προς ένα ανάμεσα στο \(X\) και στο δυναμοσύνολό του \(2^X\), δηλαδή στο σύνολο όλων των υποσυνόλων του. Το δυναμοσύνολο έχει αυστηρά μεγαλύτερο πληθάριθμο.</div><div style="text-align: justify;">Η εικόνα δείχνει την απόδειξη ως ιστορία. Τα στοιχεία του \(X\) είναι άνθρωποι και τα υποσύνολά του είναι κοινότητες. Έστω ότι κάθε άνθρωπος αντιστοιχεί σε μία κοινότητα, και κάθε κοινότητα σε έναν άνθρωπο. Λέμε φρουρό (Guard) όποιον ανήκει στην κοινότητά του και κατάσκοπο (Spy) όποιον δεν ανήκει. Στην εικόνα ο κίτρινος και ο κόκκινος βρίσκονται μέσα στον κύκλο τους, ενώ ο πράσινος λείπει από τον δικό του.</div><div style="text-align: justify;">Όλοι οι κατάσκοποι μαζί αποτελούν μια κοινότητα. Σε ποιον αντιστοιχεί; Αν σε κατάσκοπο, τότε αυτός ανήκει στην κοινότητά του, άρα είναι φρουρός. Αν σε φρουρό, τότε αυτός ανήκει στους κατασκόπους. Και τα δύο είναι άτοπα.</div><div style="text-align: justify;">Ο Georg Cantor δημοσίευσε το θεώρημα το 1891.</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/LogicAndComputerScience/Cantor/TotDCantor.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/Cantor/TotDCantor.pdf: statement and the guard/spy proof; «This 1891 theorem». Wikipedia raw «Cantor's theorem»: «Cantor gave essentially this proof in a paper published in 1891». Picture: yellow figure in the first circle, red figure in the second, no green figure in the third: agrees with the captions Guard, Guard, Spy.

OLD:
```
alt="THEOREM OF THE DAY: Cantor’s Theorem"
```
NEW:
```
alt="Δύο φρουροί και ένας κατάσκοπος πάνω από τις κοινότητές τους: οι φρουροί ανήκουν στη δική τους, ο κατάσκοπος όχι"
```
Evidence: image th6i/42_00.jpg viewed; the title in the alt text is replaced by a description.

## 43 — Frieze
OLD:
```
<div style="text-align: justify;">Click <a href="https://www.theoremoftheday.org/OR/Frieze/TotDFrieze.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Στο πλήρες γράφημα με \(n\) κορυφές κάθε ζεύγος κορυφών ενώνεται με ακμή. Δίνουμε σε κάθε ακμή ένα βάρος, τυχαία, ομοιόμορφα και ανεξάρτητα από τις άλλες, στο διάστημα \([0,1]\). Τότε το αναμενόμενο συνολικό βάρος του ελάχιστου συνδετικού δέντρου τείνει, όταν \(n\to\infty\), στον αριθμό\[\zeta(3)=1+\frac1{2^3}+\frac1{3^3}+\cdots\approx1{,}20206.\]</div><div style="text-align: justify;">Ελάχιστο συνδετικό δέντρο είναι το σύνολο ακμών με το μικρότερο δυνατό άθροισμα βαρών που ενώνει όλες τις κορυφές. Έχει \(n-1\) ακμές, κι όμως το αναμενόμενο βάρος του δεν μεγαλώνει απεριόριστα.</div><div style="text-align: justify;">Η εικόνα δείχνει ένα τυχαίο παράδειγμα με \(n=10\): οι 9 κόκκινες ακμές είναι το ελάχιστο δέντρο, με βάρος \(w=1{,}491\). Σε προσομοίωση με 20.000 τέτοια γραφήματα ο μέσος όρος βγήκε περίπου 1,11, και με \(n=300\) περίπου 1,20.</div><div style="text-align: justify;">Το θεώρημα απέδειξε ο Alan Frieze το 1985.</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/OR/Frieze/TotDFrieze.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/OR/Frieze/TotDFrieze.pdf: statement, ζ(3) ≈ 1.20206, w = 1.491 for the n = 10 example, «discovered by Alan Frieze in 1985». Wikipedia raw «Random minimum spanning tree»: limit ζ(3)/D with D = 1 for the uniform distribution; Frieze 1985. Computed: ζ(3)=1.20205690315959; simulation means 1.1121 (n=10, 20000 graphs) and 1.1992 (n=300, 200 graphs).

OLD:
```
alt="THEOREM OF THE DAY: Frieze’s Theorem on Expected Minimum Tree Length"
```
NEW:
```
alt="Πλήρες γράφημα με 10 κορυφές και τυχαία βάρη: με κόκκινο οι ακμές του ελάχιστου συνδετικού δέντρου, w = 1.491"
```
Evidence: image th6i/43_00.jpg viewed; the title in the alt text is replaced by a description.

## 44 — Θεώρημα της φιλίας
OLD:
```
<div style="text-align: justify;">Click <a href="https://www.theoremoftheday.org/CombinatorialTheory/Friendship/TotDFriendship.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν σε ένα πεπερασμένο γράφημα κάθε δύο διαφορετικές κορυφές έχουν ακριβώς έναν κοινό γείτονα, τότε κάποια κορυφή ενώνεται με όλες τις άλλες.</div><div style="text-align: justify;">Με λόγια: αν σε μια παρέα κάθε δύο άτομα έχουν ακριβώς έναν κοινό φίλο, κάποιος είναι φίλος με όλους. Τα γραφήματα αυτά είναι τρίγωνα με μία κοινή κορυφή, σαν ανεμόμυλοι.</div><div style="text-align: justify;">Για άπειρα γραφήματα το θεώρημα δεν ισχύει, και αυτό δείχνει η εικόνα. Ξεκινάμε από ένα πεντάγωνο. Σε κάθε βήμα, για κάθε ζεύγος κορυφών χωρίς κοινό γείτονα, προσθέτουμε μια νέα κορυφή ενωμένη με τις δύο. Τα γραφήματα έχουν διαδοχικά 5, 10, 20 και 100 κορυφές· στο κέντρο της εικόνας είναι αυτό με τις 100. Αν συνεχίσουμε επ’ άπειρον, κάθε δύο κορυφές αποκτούν ακριβώς έναν κοινό γείτονα, αλλά καμία δεν ενώνεται με όλες.</div><div style="text-align: justify;">Το θεώρημα απέδειξαν οι Paul Erdős, Alfréd Rényi και Vera Sós το 1966.</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/CombinatorialTheory/Friendship/TotDFriendship.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Friendship/TotDFriendship.pdf: statement; windmill graphs; construction from C5, «100 for G3 while for G4 the number is 3695»; proved 1966. Computed: the construction gives 5, 10, 20, 100, 3695 vertices and never two common neighbours; exhaustive check of all graphs with 3 to 6 vertices: only n = 3 (1 graph) and n = 5 (15 labelled graphs) satisfy the hypothesis, all with a universal vertex. Also cited in the post th9 305456294336337009 (Canadian Mathematical Bulletin).

OLD:
```
alt="THEOREM OF THE DAY: The Friendship Theorem"
```
NEW:
```
alt="Στο κέντρο ένα γράφημα με 100 κορυφές που χτίστηκε από ένα πεντάγωνο· γύρω του τρίγωνα και μικρότερα γραφήματα"
```
Evidence: image th6i/44_00.jpg viewed; the title in the alt text is replaced by a description.

## 45 — Σφαιρικός νόμος συνημιτόνων
OLD:
```
<div style="text-align: justify;">Click <a href="https://www.theoremoftheday.org/GeometryAndTrigonometry/SphericalCos/TotDSphericalCos.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω σφαιρικό τρίγωνο στη μοναδιαία σφαίρα, δηλαδή τρίγωνο με πλευρές τόξα μέγιστων κύκλων. Αν οι πλευρές του έχουν μήκη \(a,b,c\) (σε ακτίνια) και \(C\) είναι η γωνία ανάμεσα στις \(a\) και \(b\), τότε\[\cos c=\cos a\cos b+\sin a\sin b\cos C.\]</div><div style="text-align: justify;">Το μήκος κάθε πλευράς ισούται με την επίκεντρη γωνία της, γι’ αυτό έχει νόημα το συνημίτονό του. Στο αριστερό σχήμα οι γωνίες αυτές είναι οι \(\alpha,\beta,\gamma\). Όταν \(C=90^\circ\), μένει το σφαιρικό Πυθαγόρειο θεώρημα \(\cos c=\cos a\cos b\).</div><div style="text-align: justify;">Δεξιά, το \(B\) είναι η Βοστώνη, το \(A\) η Αντίς Αμπέμπα και το \(C\) ο Βόρειος Πόλος. Από τα γεωγραφικά πλάτη και μήκη βρίσκουμε \(a\approx47{,}68^\circ\), \(b\approx80{,}95^\circ\) και \(C\approx109{,}78^\circ\). Ο τύπος δίνει \(c\approx98{,}1^\circ\), δηλαδή απόσταση περίπου 10.900 km.</div><div style="text-align: justify;">Ως γενική μέθοδος για σφαιρικά τρίγωνα εμφανίζεται στο έργο του Regiomontanus τον 15ο αιώνα.</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/GeometryAndTrigonometry/SphericalCos/TotDSphericalCos.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/SphericalCos/TotDSphericalCos.pdf: statement; Boston 42°19′N 71°05′W, Addis Ababa 9°03′N 38°42′E, North Pole C; «about 98° … about 10900km»; «perhaps first explicit in the fifteenth century writings of Regiomontanus». Wikipedia raw «Spherical law of cosines»: «appeared as an independent trigonometrical identity for solving spherical triangles in … Regiomontanus's De triangulis omnimodis»; earlier astronomers used equivalent equations but «none of them treated it as a general method». Computed: a=47.6833, b=80.95, C=109.7833, c=98.1208°, ×60×1.852 = 10903 km; the formula checked on 3 random triangles (difference < 1e-15).

OLD:
```
alt="THEOREM OF THE DAY: The Spherical Law of Cosines"
```
NEW:
```
alt="Σφαιρικό τρίγωνο με πλευρές a, b, c και επίκεντρες γωνίες α, β, γ, και υδρόγειος με τρίγωνο Βοστώνης, Αντίς Αμπέμπα και Βόρειου Πόλου"
```
Evidence: image th6i/45_00.jpg viewed; the title in the alt text is replaced by a description.

## 46 — Διαγώνιο επιχείρημα
OLD:
```
<div style="text-align: justify;">Click <a href="https://www.theoremoftheday.org/LogicAndComputerScience/CantorUncountable/TotDCantorU.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Το σύνολο των άπειρων ακολουθιών με όρους 0 και 1 είναι υπεραριθμήσιμο: δεν υπάρχει λίστα \(S_1,S_2,S_3,\ldots\) που να τις περιέχει όλες.</div><div style="text-align: justify;"><b>Απόδειξη.</b> Έστω μια τέτοια λίστα. Φτιάχνουμε νέα ακολουθία \(S\) αλλάζοντας τους όρους της διαγωνίου: ο \(i\)-οστός όρος της \(S\) είναι 1 αν ο \(i\)-οστός όρος της \(S_i\) είναι 0, και 0 αν είναι 1. Η \(S\) διαφέρει από κάθε \(S_i\) στην \(i\)-οστή θέση, άρα δεν βρίσκεται στη λίστα.</div><div style="text-align: justify;">Στην εικόνα, αριστερά, η κόκκινη διαγώνιος είναι 0, 0, 1, 1, 0, 0, 0. Δεξιά έχουν αλλάξει οι όροι της, και με μπλε διαβάζουμε την αρχή της \(S\): 1, 1, 0, 0, 1, 1, 1. Οι έξι πρώτοι όροι της συμφωνούν με την \(S_7\), αλλά ο έβδομος διαφέρει, όπως πρέπει.</div><div style="text-align: justify;">Από εδώ προκύπτει ότι και οι πραγματικοί αριθμοί είναι υπεραριθμήσιμοι. Ο Georg Cantor το ανακάλυψε το 1873, με άλλη μέθοδο. Τη διαγώνια απόδειξη δημοσίευσε το 1891.</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/LogicAndComputerScience/CantorUncountable/TotDCantorU.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/CantorUncountable/TotDCantorU.pdf: statement, proof, «looks at first like S7 on the left … But the comparison fails at the 7th element»; «1873 saw Georg Cantor's landmark discovery». Wikipedia raw «Cantor's diagonal argument»: «Georg Cantor published this proof in 1891»; «Cantor's theorem»: «he had earlier proved the uncountability of the reals by other methods». Digits read from the enlarged picture: diagonal 0011000, S = 1100111, S7 = 1100110.

OLD:
```
alt="THEOREM OF THE DAY: Cantor’s Uncountability Theorem"
```
NEW:
```
alt="Λίστα ακολουθιών με 0 και 1: με κόκκινο η διαγώνιος και με μπλε η διαγώνιος με αλλαγμένους όρους"
```
Evidence: image th6i/46_00.jpg viewed; the title in the alt text is replaced by a description.

## 47 — Liouville (μιγαδική ανάλυση)
OLD:
```
In complex analysis, Liouville's Theorem states that a bounded holomorphic function on the entire complex plane must be constant. It is named after Joseph Liouville. Picard's Little Theorem is a stronger result.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν μια συνάρτηση \(f\) είναι ολόμορφη σε όλο το μιγαδικό επίπεδο και φραγμένη, δηλαδή \(|f(z)|\le M\) για κάθε \(z\in\mathbb C\), τότε είναι σταθερή.</div><div style="text-align: justify;"><b>Ιδέα της απόδειξης.</b> Η δεύτερη γραμμή της εικόνας είναι η εκτίμηση του Cauchy. Αν \(M_R\) είναι η μέγιστη τιμή του \(|f|\) στον κύκλο με κέντρο \(z_0\) και ακτίνα \(R\), τότε\[|f'(z_0)|\le\frac{M_R}{R}\le\frac MR\quad\text{για κάθε }R\gt0.\]Όταν \(R\to\infty\), το δεξιό μέλος τείνει στο 0. Άρα \(f'(z_0)=0\) για κάθε \(z_0\), και η \(f\) είναι σταθερή.</div><div style="text-align: justify;">Στην πρώτη γραμμή της εικόνας το \(z_0\) πρέπει να διαβαστεί \(z\).</div><div style="text-align: justify;">Παράδειγμα: η \(\sin z\) είναι ολόμορφη παντού και δεν είναι σταθερή, άρα δεν είναι φραγμένη στο \(\mathbb C\). Πράγματι, \(|\sin(iy)|=|\sinh y|\to\infty\) όταν \(y\to\infty\).</div><div style="text-align: justify;">Το θεώρημα φέρει το όνομα του Joseph Liouville, αλλά το απέδειξε πρώτος ο Cauchy το 1844. Ισχυρότερο είναι το μικρό θεώρημα του Picard: αν μια συνάρτηση ολόμορφη σε όλο το \(\mathbb C\) παραλείπει δύο ή περισσότερες τιμές, είναι σταθερή.</div>
```
Evidence: Wikipedia raw «Liouville's theorem (complex analysis)»: «named after Joseph Liouville, although the theorem was first proven by Cauchy in 1844»; «Picard's little theorem, which says that every entire function whose image omits two or more complex numbers must be constant»; proof with |f′(z0)| ≤ M/ρ, ρ → ∞. sin(iy) = i·sinh y. The picture (th6i/47_00.jpg) writes «|f(z0)| ≤ M for all z ∈ C» and does not define M_R.

OLD:
```
<div class="separator" style="clear: both; text-align: left;"><a href="https://artofproblemsolving.com/wiki/index.php/Liouville%27s_Theorem_(complex_analysis)#:~:text=In%20complex%20analysis%2C%20Liouville's%20Theorem,is%20named%20after%20Joseph%20Liouville.">Read more »</a></div>
```
NEW:
```
<div style="text-align: justify;"><a href="https://artofproblemsolving.com/wiki/index.php/Liouville%27s_Theorem_(complex_analysis)">Το θεώρημα του Liouville στο wiki του Art of Problem Solving (στα αγγλικά)</a></div>
```
Evidence: English residue «Read more »» and text inside a separator div; same address without the text fragment. The site answers 403 to scripts (curl and WebFetch), i.e. a bot block, not a dead link.

OLD:
```
alt="Liouville's Theorem (Complex Analysis)"
```
NEW:
```
alt="Το θεώρημα του Liouville: φραγμένη συνάρτηση και η εκτίμηση του Cauchy για την παράγωγο"
```
Evidence: image th6i/47_00.jpg viewed; the title in the alt text is replaced by a description.

## 49 — Heath
OLD:
```
Click <a href="https://www.theoremoftheday.org/Topology/Heath/TotDHeath.pdf">here</a>.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(G\) και \(H\) συνεκτικά πεπερασμένα γραφήματα με \(e_G,e_H\) ακμές και \(v_G,v_H\) κορυφές, και \(k\ge2\) ακέραιος. Βλέπουμε κάθε γράφημα ως σχήμα, με όλα τα σημεία των ακμών του. Υπάρχει συνάρτηση από το \(G\) επί του \(H\), με πεπερασμένες ασυνέχειες, ώστε κάθε σημείο του \(H\) να είναι εικόνα ακριβώς \(k\) σημείων του \(G\), αν και μόνο αν\[\begin{aligned}e_G-v_G&\le k(e_H-v_H),&&\text{όταν }k\gt2,\\e_G-v_G&=2(e_H-v_H),&&\text{όταν }k=2.\end{aligned}\]</div><div style="text-align: justify;">Στη δεξιά πλευρά της εικόνας το \(G\) έχει 6 ακμές και 4 κορυφές, και το \(H\) 5 ακμές και 4 κορυφές. Αφού \(6-4=2(5-4)\), υπάρχει τέτοια συνάρτηση με \(k=2\). Το σχήμα τη δίνει με τρεις ασυνέχειες, στα λευκά σημεία.</div><div style="text-align: justify;">Αριστερά, ένα ευθύγραμμο τμήμα \(ab\) (\(1-2=-1\)) απεικονίζεται σε ένα τρίγωνο \(wxy\) (\(3-3=0\)). Επειδή \(-1\lt0\), για \(k=2\) δεν γίνεται, αλλά για \(k=3\) γίνεται, και μάλιστα συνεχώς: το τμήμα διπλώνει πάνω στον εαυτό του άπειρες φορές, με διπλώσεις που μικραίνουν.</div><div style="text-align: justify;">Το θεώρημα απέδειξε η Jo Heath το 1988.</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/Topology/Heath/TotDHeath.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a></div>
```
Evidence: PDF https://www.theoremoftheday.org/Topology/Heath/TotDHeath.pdf: statement e_G − v_G ≤ k(e_H − v_H) «with equality being required to hold in the case k = 2», both examples, «three discontinuities (represented by unfilled vertices)», «due to Jo Heath, 1988». Second source: Jo Heath, «Exactly k-to-1 maps», arXiv math/9810129: «there is a k-to-1 function from G onto H with finitely many discontinuities: 1. iff m ≤ kn, if k > 2, and 2. iff m = 2n, if k = 2» (m, n = edges minus vertices). k ≥ 2 is needed, since for k = 1 the inequality alone is not enough; the paper works with continua (connected spaces). Computed: 6−4 = 2·(5−4); 1−2 = −1 < 0.

OLD:
```
alt="THEOREM OF THE DAY: Heath’s Finitely Discontinuous Function Theorem"
```
NEW:
```
alt="Δύο γραφήματα με τέσσερις κορυφές, με 6 και 5 ακμές, και σχήματα συναρτήσεων 2 προς 1 και 3 προς 1 μεταξύ γραφημάτων"
```
Evidence: image th6i/49_00.jpg viewed; the title in the alt text is replaced by a description.

## DUP 48 5663895421729855987
KEEP th5 5663895421729855987 («Θεώρημα των πρώτων αριθμών: Το πλήθος π(x) των πρώτων σε σύγκριση με το x/log x», https://www.eisatopon.gr/2024/07/theorem-of-day-prime-number-theorem.html, live) / DELETE #48 (445195037513875504, https://www.eisatopon.gr/2024/05/prime-number-theorem.html). Reason: #48 is one picture («IMO Idea #53 – Prime Number Theorem: When x is large, the number of primes not exceeding x is ~ x/ln x») without any text, link or comment (replies: 0). The kept post has the same statement in Greek, a graph, numerical values and the history. Nothing to move. The statement in the picture is correct. No edits written for #48.

## TITLE 34: Πρώτοι του Gauss: Φτάνουμε ως το άπειρο με βήματα φραγμένου μήκους;
## TITLE 35: Θεώρημα Wolstenholme στο τρίγωνο του Pascal: C(2p−1, p−1) ≡ 1 (mod p³)
## TITLE 36: Θεώρημα Cayley: Κάθε πεπερασμένη ομάδα είναι ομάδα μεταθέσεων
## TITLE 37: Ταυτότητα MacWilliams: Τα βάρη του δυϊκού κώδικα από τα βάρη του αρχικού
## TITLE 38: Θεώρημα Wedderburn–Artin: Οι ημιαπλές άλγεβρες ως γινόμενα αλγεβρών πινάκων
## TITLE 39: Θεώρημα της κάλπης του Bertrand: Πιθανότητα ο νικητής να προηγείται συνεχώς
## TITLE 40: Θεώρημα της Sophie Germain για το Τελευταίο Θεώρημα του Fermat όταν ο 2p + 1 είναι πρώτος
## TITLE 41: Θεώρημα Tverberg στον χώρο: Εννέα σημεία σε τρία τρίγωνα με κοινό σημείο
## TITLE 42: Θεώρημα Cantor για το δυναμοσύνολο: Απόδειξη με φρουρούς και κατασκόπους
## TITLE 43: Θεώρημα Frieze: Το ελάχιστο συνδετικό δέντρο με τυχαία βάρη και ο αριθμός ζ(3)
## TITLE 44: Θεώρημα της φιλίας και γιατί δεν ισχύει σε άπειρα γραφήματα
## TITLE 45: Σφαιρικός νόμος των συνημιτόνων: Απόσταση δύο πόλεων πάνω στη Γη
## TITLE 46: Διαγώνιο επιχείρημα του Cantor: Οι ακολουθίες με 0 και 1 είναι υπεραριθμήσιμες
## TITLE 47: Θεώρημα Liouville: Ολόμορφη και φραγμένη συνάρτηση στο ℂ είναι σταθερή
## TITLE 48: Θεώρημα των πρώτων αριθμών: Πόσοι πρώτοι δεν ξεπερνούν τον x (IMO 2016)
## TITLE 49: Θεώρημα της Heath: Πότε υπάρχει συνάρτηση k προς 1 ανάμεσα σε δύο γραφήματα

## UNVERIFIED
None for the statements. The AoPS wiki page linked in #47 could not be opened from here (403 for curl and WebFetch), so its content was not read; the text of #47 rests on Wikipedia.

## NOTES
- #34: the PDF of the site still says «Still unsolved»; that is out of date (OpenAI, 26 Sep 2026; accepted by MathWorld, page last updated 22 Dec 2026). The Greek text says so.
- #39: the old link was extension://…, dead for every reader; replaced by the real PDF address.
- #38: the picture is a crop that cuts the three rules and the right side of the example; the text gives them. The picture itself has no error.
- #43: the table in the PDF (not in our picture) has the misprint 0.10 for n = 5.
- #47: picture, first line: «|f(z0)| ≤ M for all z ∈ C» should have z; M_R is not defined in the picture. Explained in the text, the picture may stay.
- #34, #36–#46: the picture links to its own enlarged copy, not to the PDF; #49 has no link on the picture. Therefore the sentence «Πατώντας στην εικόνα…» would be false there, and a text link «Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)» is used (as in th5 group A). Only #35 has the PDF on the picture.
- Same subject, different content, keep both: #35 and ta2 2587450980628166043, ta1 1007082942038738447, ta1 5542780353505951128 (Wolstenholme); #40 and th2 4841016484481955497 (Germain primes); #41 and g9 8740949862690878626 (Tverberg: heptagon in the plane; here nine points in space); #42 and th1 5833119003259659839 (Cantor, power set; here guards and spies); #44 and th9 305456294336337009 (friendship theorem with video; here the infinite counterexample); #42 and #46 are different theorems.
- For batch th8: 9164523642686685275 («Prime Number Theorem», 3/2024) is also a bare picture on the same subject: check it against th5 5663895421729855987.
- All 13 PDFs were opened with WebFetch, once each. Two of them (Cayley, MacWilliams) were requested in the same step by mistake; all the others one at a time. The site answered normally.

## DESC
- 34: Το πρόβλημα της τάφρου για τους πρώτους του Gauss: διατύπωση, τι δείχνει η εικόνα για βήματα ως 2 και η απόδειξη του 2026.
- 35: Για κάθε πρώτο p ≥ 5 ο συντελεστής C(2p−1, p−1) αφήνει υπόλοιπο 1 με το p³· παραδείγματα για p = 5 και p = 7.
- 36: Κάθε ομάδα με n στοιχεία είναι ισόμορφη με υποομάδα της Sₙ· παράδειγμα οι οκτώ συμμετρίες του τετραγώνου και το γράφημα Cayley.
- 37: Η ταυτότητα MacWilliams συνδέει τα βάρη ενός γραμμικού κώδικα με τα βάρη του δυϊκού του· παράδειγμα με 9 και 27 λέξεις.
- 38: Κάθε ημιαπλή άλγεβρα πεπερασμένης διάστασης είναι γινόμενο αλγεβρών πινάκων· παράδειγμα μια άλγεβρα διάστασης 6 πάνω από το ℂ.
- 39: Η πιθανότητα να προηγείται πάντα ο νικητής στην καταμέτρηση είναι (m − kn)/(m + n), με παράδειγμα και το λήμμα του κύκλου.
- 40: Αν p και 2p + 1 είναι πρώτοι και ο p δεν διαιρεί κανέναν από τους x, y, z, τότε xᵖ + yᵖ ≠ zᵖ· τι ήταν γνωστό το 1820.
- 41: Κάθε (d+1)(r−1)+1 σημεία χωρίζονται σε r σύνολα με κυρτές θήκες που τέμνονται· παράδειγμα με εννέα σημεία και τρία τρίγωνα.
- 42: Κανένα σύνολο δεν είναι ισοπληθές με το δυναμοσύνολό του: η απόδειξη του Cantor ως ιστορία με φρουρούς και κατασκόπους.
- 43: Με τυχαία βάρη στο [0, 1] το αναμενόμενο βάρος του ελάχιστου συνδετικού δέντρου του πλήρους γραφήματος τείνει στο ζ(3).
- 44: Αν κάθε δύο κορυφές έχουν ακριβώς έναν κοινό γείτονα, μία ενώνεται με όλες· η εικόνα δείχνει γιατί αυτό δεν ισχύει στα άπειρα γραφήματα.
- 45: Ο νόμος των συνημιτόνων για σφαιρικά τρίγωνα και ο υπολογισμός της απόστασης Βοστώνης – Αντίς Αμπέμπα, περίπου 10.900 km.
- 46: Γιατί καμία λίστα δεν περιέχει όλες τις άπειρες ακολουθίες με 0 και 1: η διαγώνια απόδειξη του Cantor με παράδειγμα.
- 47: Κάθε φραγμένη συνάρτηση που είναι ολόμορφη σε όλο το μιγαδικό επίπεδο είναι σταθερή· η απόδειξη με την εκτίμηση του Cauchy.
- 48: Εικόνα από τη σειρά IMO Idea (IMO 2016): για μεγάλα x το πλήθος των πρώτων που δεν ξεπερνούν τον x είναι περίπου x/ln x.
- 49: Πότε υπάρχει συνάρτηση k προς 1 με πεπερασμένες ασυνέχειες από ένα γράφημα σε άλλο: κριτήριο με ακμές μείον κορυφές.
