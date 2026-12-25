# th5 group A — posts 0–16

## 0 — Άπειροι πρώτοι (Ευκλείδης)

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Οι πρώτοι αριθμοί είναι άπειροι σε πλήθος.</div><div style="text-align: justify;">Πρώτος λέγεται ένας ακέραιος μεγαλύτερος του 1 που διαιρείται μόνο με το 1 και τον εαυτό του. Η εικόνα το δείχνει με εμβαδά: ένας ακέραιος μεγαλύτερος του 1 είναι πρώτος όταν δεν είναι εμβαδόν ορθογωνίου με ακέραιες πλευρές μεγαλύτερες του 1. Τα \(8=4\cdot2\), \(9=3\cdot3\) και \(10=5\cdot2\) γίνονται τέτοια ορθογώνια, ενώ το 7 και το 11 μόνο στήλη.</div><div style="text-align: justify;"><b>Η ιδέα της απόδειξης.</b> Έστω ότι οι πρώτοι ήταν μόνο οι \(p_1,p_2,\ldots,p_N\). Ο αριθμός\[q=p_1p_2\cdots p_N+1\]αφήνει υπόλοιπο 1 όταν διαιρεθεί με καθέναν από αυτούς. Έχει όμως κάποιον πρώτο διαιρέτη, άρα υπάρχει πρώτος έξω από τον κατάλογο: άτοπο.</div><div style="text-align: justify;">Προσοχή: ο ίδιος ο \(q\) δεν είναι πάντα πρώτος. Για παράδειγμα,\[\begin{aligned}2\cdot3\cdot5\cdot7\cdot11\cdot13+1&=30031\\&=59\cdot509.\end{aligned}\]</div><div style="text-align: justify;">Το θεώρημα είναι η Πρόταση 20 στο Βιβλίο ΙΧ των «Στοιχείων» του Ευκλείδη.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/Euclid/TotDEuclid.pdf: «There are infinitely many prime numbers. Primes are integers greater than 1 which are not areas of rectangles whose sides are both integers greater than 1»; «1 + 30030 is not prime, being the product of the two prime numbers 59 and 509»; «appears as Proposition 20 in Book IX». sympy: factorint(30031) = {59:1, 509:1}.

OLD:
```
alt="THEOREM OF THE DAY: Euclid’s Infinity of Primes"
```
NEW:
```
alt="Οι αριθμοί 7 έως 11 ως ορθογώνια από κίτρινα τετράγωνα: το 7 και το 11 σχηματίζουν μόνο στήλη, άρα είναι πρώτοι"
```
Evidence: image th5i/00_00.jpg viewed; the title in the alt text is replaced by a description.

## 1 — Strassen

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Δύο πίνακες \(2\times2\) πολλαπλασιάζονται με 7 πολλαπλασιασμούς αντί για 8. Εφαρμόζοντας το τέχνασμα αναδρομικά σε τετράγωνα μπλοκ, δύο πίνακες \(n\times n\) με \(n=2^k\) χρειάζονται \(7^k=n^{\log_27}\approx n^{2{,}807}\) πολλαπλασιασμούς αντί για \(n^3\).</div><div style="text-align: justify;">Η εικόνα δείχνει ποια στοιχεία των \(A\) και \(B\) προστίθενται σε κάθε γινόμενο. Εκεί όπου ένα πράσινο (21) και ένα μπλε (11), ή ένα κόκκινο (22) και ένα κίτρινο (12), είναι διαδοχικά πάνω στη γραμμή, παίρνουμε διαφορά:\[\begin{aligned}L_1&=(a_{12}-a_{22})(b_{21}+b_{22})\\L_2&=(a_{21}-a_{11})(b_{11}+b_{12})\\L_3&=(a_{11}+a_{12})\,b_{22}\\L_4&=a_{11}(b_{12}-b_{22})\\L_5&=(a_{21}+a_{22})\,b_{11}\\L_6&=a_{22}(b_{21}-b_{11})\\L_7&=(a_{11}+a_{22})(b_{11}+b_{22})\end{aligned}\]</div><div style="text-align: justify;">Τα στοιχεία του γινομένου \(C=AB\) είναι τότε\[\begin{aligned}c_{11}&=L_1-L_3+L_6+L_7\\c_{12}&=L_3+L_4\\c_{21}&=L_5+L_6\\c_{22}&=L_2+L_4-L_5+L_7\end{aligned}\]</div><div style="text-align: justify;">Ο Volker Strassen δημοσίευσε τη μέθοδο το 1969. Από τότε ο εκθέτης μειώθηκε πολλές φορές: το 2024 είχε φτάσει στο 2,371339. Τον Οκτώβριο του 2026 ανακοινώθηκε απόδειξη ότι αρκεί κάθε εκθέτης μεγαλύτερος του \(\frac94=2{,}25\), και τον Νοέμβριο ότι δεν γίνεται καλύτερα. Ο έλεγχος των αποδείξεων συνεχίζεται.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/Strassen/TotDStrassen.pdf: «Two n × n matrices can be multiplied in fewer than n3 (multiplication) steps»; L1, L6, L7 and AB = (L1−L3+L6+L7, L3+L4; L5+L6, L2+L4−L5+L7), rules for colours. sympy: with the seven products above the difference to A·B expands to the zero matrix; log2 7 = 2.8073549. Wikipedia raw «Computational complexity of matrix multiplication»: «1969 || 2.8074 || Strassen», «2024 || 2.371339», «In October 2026, OpenAI posted a preprint and Lean proof claiming ω ≤ 9/4 over the complex numbers, and other researchers soon extended that upper bound to all fields … In November 2026 … matching lower bound ω ≥ 9/4 … As of December 2026, mathematicians are still checking the formal statements and neither paper has been peer-reviewed». MathWorld https://mathworld.wolfram.com/MatrixMultiplicationExponent.html: «omega_F<=9/4 … holds over every field» (Dogan et al., arXiv 2611.09716). ω is an infimum, hence «κάθε εκθέτης μεγαλύτερος του 9/4».

OLD:
```
alt="THEOREM OF THE DAY: Strassen’s Matrix Theorem (a Theorem Under Construction!)"
```
NEW:
```
alt="Οι πίνακες A και B με χρωματιστά στοιχεία και επτά αριθμημένες γραμμές που δείχνουν τα επτά γινόμενα του Strassen"
```
Evidence: image th5i/01_00.jpg viewed; the title in the alt text is replaced by a description.

## 2 — Chicken McNugget

OLD:
```
The <b><span style="color: #990000;">Chicken McNugget Theorem</span></b> (or <b><span style="color: #741b47;">Postage Stamp Problem</span></b> or <b><span style="color: #2b00fe;">Frobenius Coin Problem</span></b>) states that for any two relatively prime positive integers $m,n$, the greatest integer that cannot be written in the form $am + bn$ for nonnegative integers $a, b$ is $mn-m-n$.&nbsp;
```
NEW:
```
<b>Θεώρημα</b> (<b><span style="color: #990000;">Chicken McNugget Theorem</span></b>, γνωστό και ως <b><span style="color: #741b47;">πρόβλημα των γραμματοσήμων</span></b> ή <b><span style="color: #2b00fe;">πρόβλημα των νομισμάτων του Frobenius</span></b>). Αν οι ακέραιοι $m,n\gt1$ είναι πρώτοι μεταξύ τους, τότε ο μεγαλύτερος ακέραιος που δεν γράφεται στη μορφή $am+bn$ με μη αρνητικούς ακεραίους $a,b$ είναι ο $mn-m-n$.
```
Evidence: translation of the English statement; Wikipedia raw «Coin problem»: «explicit formula … where the greatest common divisor of these two numbers is 1: xy−x−y». Python: for all coprime 2 ≤ m,n < 20 the largest non-representable number is mn−m−n.

OLD:
```
A consequence of the theorem is that there are exactly $\dfrac{(m - 1)(n - 1)}{2}$ positive integers which cannot be expressed in the form $am + bn$. The proof is based on the fact that in each pair of the form $(k, mn-m-n-k)$, exactly one element is expressible.
```
NEW:
```
Οι θετικοί ακέραιοι που δεν γράφονται έτσι είναι ακριβώς $\dfrac{(m-1)(n-1)}{2}$. Η απόδειξη στηρίζεται στο ότι, για κάθε ακέραιο $k$, από τους δύο αριθμούς $k$ και $mn-m-n-k$ γράφεται στη ζητούμενη μορφή ακριβώς ο ένας.</div><div style="text-align: justify;"><b>Παράδειγμα.</b> Με γραμματόσημα των $5$ και $8$ λεπτών το μεγαλύτερο ποσό που δεν σχηματίζεται είναι $5\cdot8-5-8=27$ λεπτά. Συνολικά δεν σχηματίζονται $\dfrac{4\cdot7}{2}=14$ ποσά: τα $1,2,3,4,6,7,9,11,12,14,17,19,22,27$.</div><div style="text-align: justify;">Το όνομα έρχεται από τις κοτομπουκιές McNuggets, που πωλούνταν σε κουτιά των $6$, $9$ και $20$. Με αυτά τα τρία μεγέθη ο μεγαλύτερος αριθμός που δεν σχηματίζεται είναι ο $43$. Για τρία ή περισσότερα μεγέθη δεν υπάρχει αντίστοιχος απλός τύπος.
```
Evidence: Python: non-representable numbers for {5,8} = [1,2,3,4,6,7,9,11,12,14,17,19,22,27] (14 numbers); for all coprime 2 ≤ m,n < 20 the count is (m−1)(n−1)/2; the pair property checked for (5,8), (3,7), (4,9) and −200 ≤ k < 200; for {6,9,20} the largest is 43. Wikipedia raw «Coin problem»: «Thus the largest non–McNugget number is 43», «If the number of coin denominations is three or more, no explicit formula is known».

OLD:
```
Read more »
```
NEW:
```
Διαβάστε περισσότερα στο Art of Problem Solving (στα αγγλικά)
```
Evidence: link text translated; the page answers 403 to curl (bot block of artofproblemsolving.com), not dead.

OLD:
```
alt="Chicken McNugget Theorem"
```
NEW:
```
alt="Πέντε κοτομπουκιές η μία πάνω στην άλλη, δίπλα σε μπολ με κέτσαπ"
```
Evidence: image th5i/02_00.jpg viewed; the title in the alt text is replaced by a description.

## 3 — Rao–Blackwell

OLD:
```
</iframe></div></div>
```
NEW:
```
</iframe></div></div><div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(\delta(X)\) ένας εκτιμητής της παραμέτρου \(\theta\) με πεπερασμένη διασπορά και \(T(X)\) ένα επαρκές στατιστικό για τη \(\theta\). Ο νέος εκτιμητής\[\delta_1(X)=E\big[\delta(X)\mid T(X)\big]\]έχει μέσο τετραγωνικό σφάλμα που δεν ξεπερνά εκείνο του αρχικού:\[E\big[(\delta_1-\theta)^2\big]\le E\big[(\delta-\theta)^2\big].\]</div><div style="text-align: justify;">Επαρκές λέγεται ένα στατιστικό όταν, αν γνωρίζουμε την τιμή του, η κατανομή των δεδομένων δεν εξαρτάται πια από τη \(\theta\). Γι’ αυτό ο \(\delta_1\) υπολογίζεται μόνο από τα δεδομένα.</div><div style="text-align: justify;"><b>Παράδειγμα.</b> Ρίχνουμε 10 φορές ένα νόμισμα με άγνωστη πιθανότητα \(p\) για κορώνα και γράφουμε \(X_i=1\) για κορώνα, \(X_i=0\) για γράμματα. Ένας πρόχειρος εκτιμητής της \(p\) είναι μόνο η πρώτη ρίψη, \(\delta=X_1\), με διασπορά \(p(1-p)\). Το πλήθος \(T\) των κορωνών είναι επαρκές, και\[E[X_1\mid T]=\frac{T}{10}.\]Η διασπορά πέφτει στο \(\frac{p(1-p)}{10}\). Για \(p=\frac12\) γίνεται 0,025 αντί για 0,25.</div><div style="text-align: justify;">Το θεώρημα έχει τα ονόματα των C. R. Rao και David Blackwell. Το βίντεο έχει αγγλικό τίτλο «Rao-Blackwell Theorem».</div>
```
Evidence: https://www.youtube.com/oembed for Q6WtWXJYuro: alive, title «Rao-Blackwell Theorem». Wikipedia raw «Rao–Blackwell theorem»: «The mean squared error of the Rao–Blackwell estimator does not exceed that of the original estimator», definition of sufficient statistic, «named after C.R. Rao and David Blackwell». Enumeration of all 2^10 outcomes at p = 1/2: Var X1 = 0.25, Var(T/10) = 0.025, E[X1 | T=t] = t/10 for t = 0,…,10 (independent of p, because all sequences with the same T are equally likely).

## 4 — Gödel, διαγωνιοποίηση

OLD:
```
</iframe></div></div>
```
NEW:
```
</iframe></div></div><div style="text-align: justify;"><b>Πρώτο θεώρημα μη πληρότητας.</b> Έστω \(F\) ένα συνεπές τυπικό σύστημα, με αξιώματα που παράγονται από αλγόριθμο, μέσα στο οποίο γίνεται ένα στοιχειώδες μέρος της αριθμητικής. Τότε υπάρχει πρόταση στη γλώσσα του \(F\) που ούτε αποδεικνύεται ούτε διαψεύδεται στο \(F\).</div><div style="text-align: justify;">Ο τίτλος του βίντεο (στα αγγλικά) αναφέρεται στην απόδειξη με διαγωνιοποίηση. Τα βασικά βήματα είναι τα εξής.</div><div style="text-align: justify;">1. Κάθε τύπος \(\varphi\) παίρνει έναν κωδικό αριθμό \(\ulcorner\varphi\urcorner\). Έτσι η φράση «υπάρχει απόδειξη του τύπου με κωδικό \(x\)» γράφεται ως αριθμητικός τύπος \(\mathrm{Prov}(x)\).</div><div style="text-align: justify;">2. Το διαγώνιο λήμμα δίνει πρόταση \(G\) που μιλά για τον εαυτό της:\[F\vdash G\leftrightarrow\neg\,\mathrm{Prov}(\ulcorner G\urcorner).\]Με λόγια, η \(G\) λέει «δεν αποδεικνύομαι στο \(F\)».</div><div style="text-align: justify;">3. Αν το \(F\) απέδειχνε την \(G\), θα απέδειχνε και την \(\mathrm{Prov}(\ulcorner G\urcorner)\), δηλαδή την \(\neg G\), και δεν θα ήταν συνεπές.</div><div style="text-align: justify;">Για να μην αποδεικνύεται ούτε η \(\neg G\), ο Gödel (1931) χρησιμοποίησε μια ισχυρότερη υπόθεση, την ω-συνέπεια. Ο J. Barkley Rosser έδειξε το 1936, με άλλη πρόταση, ότι αρκεί η συνέπεια.</div>
```
Evidence: https://www.youtube.com/oembed for PpSxqde0af4: alive, title «Godel's 1st Incompleteness Theorem - Proof by Diagonalization» (Stable Sort). Wikipedia raw «Gödel's incompleteness theorems»: «Any consistent formal system F within which a certain amount of elementary arithmetic can be carried out is incomplete; i.e. there are statements of the language of F which can neither be proved nor disproved in F», «"formal system" includes the assumption that the system is effectively generated», «first appeared as "Theorem VI" in Gödel's 1931 paper … improved shortly thereafter by Rosser (1936)», «to show that p is not provable only requires the assumption that the system is consistent. The stronger assumption of ω-consistency is required to show that the negation of p is not provable». Raw «Diagonal lemma»: «T ⊢ φ ↔ ψ(⌜φ⌝)».

## 5 — Συνέλιξη

OLD:
```
Click <a href="https://www.theoremoftheday.org/Analysis/Convolution/TotDConvolution.pdf">here</a>.
```
NEW:
```
<b>Θεώρημα.</b> Έστω \(a=(a_0,\ldots,a_n)\) και \(b=(b_0,\ldots,b_n)\) διανύσματα μιγαδικών αριθμών. Η συνέλιξή τους \(a\star b=(c_0,\ldots,c_{2n})\) ορίζεται από τη σχέση\[c_i=\sum_{j=0}^{n}a_j\,b_{i-j},\]όπου \(b_k=0\) αν \(k\lt0\) ή \(k\gt n\). Συμπληρώνουμε τα \(a,b\) με \(n\) μηδενικά, ώστε να έχουν μήκος \(2n+1\). Τότε\[a\star b=F^{-1}\big(F(a)\bullet F(b)\big),\]όπου \(F\) είναι ο διακριτός μετασχηματισμός Fourier διάστασης \(2n+1\) και \(\bullet\) ο πολλαπλασιασμός στοιχείο προς στοιχείο.</div><div style="text-align: justify;">Με άλλα λόγια, η συνέλιξη δίνει τους συντελεστές του γινομένου δύο πολυωνύμων. Η εικόνα το δείχνει με επτά ακέραιες τιμές του \(x\) αντί για ρίζες της μονάδας. Για \(x=-3,-2,\ldots,3\) έχουμε:</div><div style="text-align: justify;">κόκκινο, \(-4-x+2x^2\): 17, 6, −1, −4, −3, 2, 11</div><div style="text-align: justify;">μπλε, \(1-x+x^2+x^3\): −14, −1, 2, 1, 2, 11, 34</div><div style="text-align: justify;">γινόμενα: −238, −6, −2, −4, −6, 22, 374</div><div style="text-align: justify;">Το μοναδικό πολυώνυμο βαθμού το πολύ 6 που περνά από τα επτά τελευταία σημεία (μαύρη καμπύλη) είναι το γινόμενο των δύο:\[y=-4+3x-x^2-7x^3+x^4+2x^5.\]</div><div style="text-align: justify;">Με τον γρήγορο μετασχηματισμό Fourier (FFT) η συνέλιξη διανυσμάτων μήκους \(N\) υπολογίζεται σε χρόνο \(O(N\log N)\) αντί για \(O(N^2)\).</div><div style="text-align: justify;"><a href="https://www.theoremoftheday.org/Analysis/Convolution/TotDConvolution.pdf">Η σελίδα του Theorem of the Day (PDF, στα αγγλικά)</a>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Convolution/TotDConvolution.pdf: statement with c_i = Σ_j a_j b_(i−j); «evaluate … at 2n + 1 = 7 integers … a : −4 − x + 2x2 and b : 1 − x + x2 + x3»; «FFT achieves convolution … in time O(N log N) instead of O(N2)»; «we first need to append n zeros to extend to length 2n + 1». sympy: values at −3…3 are 17,6,−1,−4,−3,2,11 / −14,−1,2,1,2,11,34 / −238,−6,−2,−4,−6,22,374; interpolation gives 2x^5+x^4−7x^3−x^2+3x−4; the 7-point DFT computation gives −4,3,−1,−7,1,2,0. All numbers of the picture are right.

OLD:
```
alt="THEOREM OF THE DAY: The Convolution Theorem"
```
NEW:
```
alt="Γραφικές παραστάσεις δύο πολυωνύμων και του γινομένου τους, με πίνακα των τιμών τους σε επτά σημεία"
```
Evidence: image th5i/05_00.jpg viewed; the title in the alt text is replaced by a description.

## 6 — Το 2π άρρητος

OLD:
```
Click on the image.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Το μήκος του κύκλου με ακτίνα 1, δηλαδή ο αριθμός \(2\pi\), είναι άρρητος: δεν γράφεται ως λόγος δύο ακεραίων.</div><div style="text-align: justify;">Το φύλλο συμβολίζει το μήκος αυτό με \(\tau=2\pi\). Γύρω από τον κύκλο της εικόνας είναι γραμμένα τα πρώτα 100 ψηφία του, από το\[2\pi=6{,}283185307179586\ldots\]ως το …4135 και το επόμενο ψηφίο, 9. Η ακτίνα είναι σχεδιασμένη σε γωνία 1 ακτινίου, περίπου \(57{,}3^\circ\).</div><div style="text-align: justify;"><b>Γιατί είναι άρρητος.</b> Ο Johann Heinrich Lambert απέδειξε τη δεκαετία του 1760 ότι, αν ο \(x\ne0\) είναι ρητός, τότε η \(\tan x\) είναι άρρητη. Χρησιμοποίησε το συνεχές κλάσμα\[\tan x=\cfrac{x}{1-\cfrac{x^2}{3-\cfrac{x^2}{5-\cdots}}}\]Όμως \(\tan\frac{\pi}{4}=1\), που είναι ρητός. Άρα ο \(\frac{\pi}{4}\) δεν μπορεί να είναι ρητός, οπότε ούτε ο \(2\pi=8\cdot\frac{\pi}{4}\).</div><div style="text-align: justify;">Μια σύντομη απόδειξη μίας σελίδας δημοσίευσε ο Ivan Niven το 1947.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/TauIrrational/TotDTauIrrational.pdf: «The circumference, τ, of the unit circle is not rational»; «angle of 1 radian (≈ 57.3°)»; Lambert's step tan(τ/8) = 1 and the continued fraction x/(1−x²/(3−x²/(5−…))); «Lambert first announced his result in 1766»; «1-page irrationality proof was published by Ivan Niven in 1947». Wikipedia raw «Pi»: Lambert «in 1768»; hence «τη δεκαετία του 1760». mpmath/sympy: the 100 digits 6283185…684234135 of the picture agree with 2π, the next digit is 9; 180/π = 57.2958.

OLD:
```
alt="THEOREM OF THE DAY: Irrationality of Circumference of Unit Circle"
```
NEW:
```
alt="Κύκλος με ακτίνα 1 και γύρω του γραμμένα τα πρώτα ψηφία του 2π: 6,28318…"
```
Evidence: image th5i/06_00.jpg viewed; the title in the alt text is replaced by a description.

## 7 — Ταυτότητα Sophie Germain

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Ταυτότητα.</b> Για όλους τους αριθμούς \(x,y\) ισχύει\[\begin{aligned}x^4+4y^4&=(x^2+2xy+2y^2)\\&\quad\cdot(x^2-2xy+2y^2).\end{aligned}\]</div><div style="text-align: justify;">Αποδεικνύεται με διαφορά τετραγώνων: \(x^4+4y^4=(x^2+2y^2)^2-(2xy)^2\).</div><div style="text-align: justify;">Η εικόνα δείχνει δύο αποσπάσματα από χειρόγραφά της. Στο πρώτο γράφει ότι κανένας αριθμός της μορφής \(p^4+4\) εκτός από τον 5 δεν είναι πρώτος, γιατί γράφεται με περισσότερους από έναν τρόπους ως άθροισμα δύο τετραγώνων:\[p^4+4=(p^2)^2+2^2=(p^2-2)^2+(2p)^2.\]Για \(p=3\), για παράδειγμα, \(85=9^2+2^2=7^2+6^2=5\cdot17\). Στο δεύτερο σημειώνει ότι\[\begin{aligned}p^4+q^4&=(p^2-q^2)^2+2(pq)^2\\&=(p^2+q^2)^2-2(pq)^2.\end{aligned}\]</div><div style="text-align: justify;">Την ταυτότητα την απέδωσε στη Germain ο L. E. Dickson, αλλά στα χειρόγραφα αυτά δεν διατυπώνεται ρητά. Ο Euler είχε δώσει την ειδική περίπτωση του \(1+4x^4\) σε επιστολή του προς τον Goldbach το 1742.</div><div style="text-align: justify;">Η λεζάντα της εικόνας γράφει 1778–1835, αλλά η Sophie Germain έζησε από το 1776 έως το 1831.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/GermainId/TotDGermainIdentity.pdf: the identity; transcription «Aucun nombre de la forme p4 + 4 excepté 5 n’est un nombre premier, car p4 + 4 = (p2 − 2)2 + 4p2 …» and «En général p4 + q4 = (p2 − q2)2 + 2(pq)2 = (p2 + q2)2 − 2(pq)2»; «Germain does not (here) assert her Identity»; «the attribution … is by L.E. Dickson»; «a letter from Euler to Goldbach in 1742 … gives only the special case 1 + 4x4». sympy: all identities expand to 0; 3^4+4 = 85 = 5·17 = 81+4 = 49+36. Life dates: MacTutor https://mathshistory.st-andrews.ac.uk/Biographies/Germain/ «Born 1 April 1776 … Died 27 June 1831 Paris»; the caption of the picture reads «Sophie Germain (1778–1835)».

OLD:
```
alt="THEOREM OF THE DAY: Sophie Germain’s Identity"
```
NEW:
```
alt="Δύο χειρόγραφα της Sophie Germain για τους αριθμούς p⁴ + 4 και p⁴ + q⁴, και το πορτρέτο της"
```
Evidence: image th5i/07_00.jpg viewed; the title in the alt text is replaced by a description.

## 8 — Νόμος των μεγάλων αριθμών (Poisson)

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα (Poisson).</b> Σε μια ακολουθία ανεξάρτητων δοκιμών το ενδεχόμενο \(A\) συμβαίνει στην \(i\)-οστή δοκιμή με πιθανότητα \(p_i\). Έστω\[P_n=\frac{p_1+p_2+\cdots+p_n}{n}\]ο μέσος όρος των πρώτων \(n\) πιθανοτήτων και \(R_n\) η σχετική συχνότητα του \(A\) στις πρώτες \(n\) δοκιμές. Τότε για κάθε \(\varepsilon\gt0\)\[P\big(|R_n-P_n|\lt\varepsilon\big)\to1\quad\text{όταν }n\to\infty.\]</div><div style="text-align: justify;">Αν όλες οι πιθανότητες είναι ίσες με \(p\), παίρνουμε το θεώρημα του Jacob Bernoulli (1713): η σχετική συχνότητα πλησιάζει την \(p\). Για ένα δίκαιο νόμισμα η πιθανότητα το ποσοστό των κορωνών να απέχει από το \(\frac12\) λιγότερο από 0,01 είναι περίπου 0,080 για 100 ρίψεις, 0,452 για 1000 και 0,953 για 10000.</div><div style="text-align: justify;">Στην εικόνα κάθε πείραμα έχει δοκιμές με διαφορετικές πιθανότητες. Οι γραμμές δείχνουν τη διαφορά \(|R_n-P_n|\) για \(n=100\) (κόκκινη), 1000 (κίτρινη) και 10000 (μαύρη). Η μαύρη μένει σχεδόν πάντα κάτω από το όριο \(\varepsilon=0{,}01\).</div><div style="text-align: justify;">Ο Siméon-Denis Poisson δημοσίευσε το αποτέλεσμα το 1837 και χρησιμοποίησε πρώτος την ονομασία «νόμος των μεγάλων αριθμών».</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Statistics/LargeNumbers/TotDLargeNumbers.pdf: statement; «|Rn − Pn| … exceeded … in 80% of the experiments for n = 100, in about 44% … for n = 1000 and in just 2% … for n = 10000»; «due to Siméon-Denis Poisson in 1837 who … was the first to use the phrase ‘law of large numbers’». Wikipedia raw «Law of large numbers»: first proved by Jacob Bernoulli, Ars Conjectandi 1713; Poisson 1837 «la loi des grands nombres». Exact binomial sums, P(|R_n − 1/2| < 0.01): 0.0795892 (n=100), 0.4520273 (n=1000), 0.9534145 (n=10000).

OLD:
```
alt="THEOREM OF THE DAY: The Law of Large Numbers"
```
NEW:
```
alt="Γράφημα της διαφοράς συχνότητας και μέσης πιθανότητας για 100, 1000 και 10000 δοκιμές, με όριο 0,01"
```
Evidence: image th5i/08_00.jpg viewed; the title in the alt text is replaced by a description.

## 10 — Ore

OLD:
```
Click on the image.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(G\) απλό γράφημα με \(n\ge3\) κορυφές. Αν για κάθε ζεύγος μη γειτονικών κορυφών \(u,v\) ισχύει\[\deg(u)+\deg(v)\ge n,\]τότε το \(G\) έχει κύκλο Hamilton, δηλαδή κλειστή διαδρομή που περνά από κάθε κορυφή ακριβώς μία φορά.</div><div style="text-align: justify;">Στο γράφημα πάνω δεξιά είναι \(n=9\). Οι κορυφές 1, 2, 3 έχουν βαθμό 4 και οι υπόλοιπες βαθμό 5. Οι 1, 2, 3 συνδέονται όλες μεταξύ τους, άρα δύο μη γειτονικές κορυφές έχουν άθροισμα βαθμών τουλάχιστον \(4+5=9\) και το θεώρημα εφαρμόζεται.</div><div style="text-align: justify;">Τα δύο κυκλικά σχήματα δείχνουν την ιδέα της απόδειξης του J. A. Bondy. Οι ακμές του \(G\) είναι μπλε και όσες λείπουν κόκκινες. Ξεκινάμε από έναν οποιονδήποτε κύκλο και σε κάθε βήμα ανταλλάσσουμε δύο ακμές του, ώστε να λιγοστεύουν οι κόκκινες. Στο κάτω σχήμα ο εξωτερικός κύκλος έχει γίνει ολόκληρος μπλε 4–2–3–1–5–6–7–8–9–4.</div><div style="text-align: justify;">Ο Øystein Ore δημοσίευσε το θεώρημα το 1960. Γενικεύει το θεώρημα του Gabriel Dirac (1952), που ζητά κάθε βαθμός να είναι τουλάχιστον \(\frac n2\). Εδώ εκείνο δεν εφαρμόζεται, γιατί \(4\lt\frac92\).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Ore/TotDOre.pdf: statement; «n = 9 vertices, with vertices 1, 2 and 3 having degree … 4 while all other vertices have degree 5»; Bondy's proof; «published this classic result in a 1-page note in 1960, generalising a 1952 theorem of Gabriel Dirac … this stronger hypothesis fails for our example graph». Wikipedia raw «Ore's theorem»: same condition, 1960. The hypothesis «connected» of the PDF follows from the degree condition and is left out. Python with the 21 edges read off the picture: degrees 4,4,4,5,5,5,5,5,5; smallest degree sum of non-adjacent vertices 9; all nine edges of the cycle 4-2-3-1-5-6-7-8-9-4 belong to G.

OLD:
```
alt="THEOREM OF THE DAY: Ore’s Theorem in Graph Theory"
```
NEW:
```
alt="Γράφημα με εννέα κορυφές και δύο κυκλικά σχέδιά του με μπλε και κόκκινες ακμές, που οδηγούν σε κύκλο Hamilton"
```
Evidence: image th5i/10_00.jpg viewed; the title in the alt text is replaced by a description.

## 11 — Minimax

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Σε κάθε πεπερασμένο παιχνίδι δύο παικτών μηδενικού αθροίσματος, με πίνακα πληρωμών \(A\), ισχύει\[\max_{p}\min_{q}\;p^{T}Aq=\min_{q}\max_{p}\;p^{T}Aq,\]όπου τα \(p,q\) είναι μικτές στρατηγικές, δηλαδή κατανομές πιθανοτήτων στις επιλογές κάθε παίκτη. Η κοινή τιμή λέγεται τιμή του παιχνιδιού, και κάθε παίκτης έχει μικτή στρατηγική που την εξασφαλίζει.</div><div style="text-align: justify;">Στο παιχνίδι της εικόνας η Alice και ο Bob διαλέγουν ένα χρώμα. Η τιμή του κόκκινου είναι 8 ευρώ και του μπλε 5. Αν συμπέσουν, ο Bob πληρώνει στην Alice και τα δύο ποσά, 13 ευρώ. Αν όχι, η Alice του πληρώνει το διπλάσιο του δικού της χρώματος, 16 ή 10 ευρώ:\[A=\begin{pmatrix}13&-16\\-10&13\end{pmatrix}.\]</div><div style="text-align: justify;">Το καλύτερο για την Alice είναι να διαλέγει κόκκινο με πιθανότητα \(\frac{23}{52}\) και μπλε με \(\frac{29}{52}\). Τότε, ό,τι κι αν κάνει ο Bob, κερδίζει κατά μέσο όρο\[\tfrac{23}{52}\cdot13-\tfrac{29}{52}\cdot10=\tfrac{9}{52}\approx0{,}17\text{ ευρώ}\]σε κάθε γύρο. Ο Bob, διαλέγοντας κόκκινο με πιθανότητα \(\frac{29}{52}\), δεν χάνει κατά μέσο όρο περισσότερο από αυτό.</div><div style="text-align: justify;">Ο John von Neumann δημοσίευσε το θεώρημα το 1928.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/OR/VonNeumann/TotDVonNeumann.pdf: statement; matrix (r+b, −2r; −2b, r+b), p = ((r+3b)/4(r+b), (3r+b)/4(r+b)), value (r − b)²/4(r + b); «appears in a classic 1928 paper». With r = 8, b = 5 (picture: €8, €5, matrix 13, −16, −10, 13) sympy gives p·A = (9/52, 9/52) for p = (23/52, 29/52) and A·q = (9/52, 9/52) for q = (29/52, 23/52); 9/52 = 0.17308.

OLD:
```
alt="THEOREM OF THE DAY: Von Neumann’s Minimax Theorem"
```
NEW:
```
alt="Οι κανόνες του παιχνιδιού της Alice και του Bob με κόκκινη και μπλε κάρτα και ο πίνακας πληρωμών 13, −16, −10, 13"
```
Evidence: image th5i/11_00.jpg viewed; the title in the alt text is replaced by a description.

## 12 — RSK

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Υπάρχει αντιστοιχία ένα προς ένα ανάμεσα:</div><div style="text-align: justify;">α) στους πίνακες \(m\times n\) με μη αρνητικά ακέραια στοιχεία που έχουν άθροισμα \(N\), και</div><div style="text-align: justify;">β) στα διατεταγμένα ζεύγη ημικανονικών πινάκων Young ίδιου σχήματος με \(N\) κελιά, όπου ο πρώτος έχει στοιχεία από το 1 έως το \(m\) και ο δεύτερος από το 1 έως το \(n\).</div><div style="text-align: justify;">Ένας πίνακας Young έχει γραμμές στοιχισμένες αριστερά, με μήκη που δεν αυξάνονται προς τα κάτω. Λέγεται ημικανονικός όταν οι αριθμοί δεν μειώνονται κατά μήκος κάθε γραμμής και αυξάνονται γνησίως σε κάθε στήλη.</div><div style="text-align: justify;"><b>Μικρός έλεγχος.</b> Για \(m=n=N=2\) οι πίνακες είναι \(\binom52=10\). Οι ημικανονικοί πίνακες με στοιχεία 1 και 2 είναι τρεις με σχήμα μιας γραμμής και ένας με σχήμα μιας στήλης, άρα τα ζεύγη είναι \(3^2+1^2=10\).</div><div style="text-align: justify;">Η εικόνα δείχνει βήματα του αλγορίθμου για ένα ζεύγος με 13 κελιά. Σε κάθε βήμα αφαιρείται ένα κελί από κάθε πίνακα και προκύπτει ένα ζεύγος αριθμών (πράσινο, κόκκινο). Το ζεύγος 6, 2 στο πρώτο βήμα σημαίνει ότι αυξάνεται κατά 1 το στοιχείο στη γραμμή 6 και στη στήλη 2.</div><div style="text-align: justify;">Τον κανόνα βρήκε ο Gilbert de Beauregard Robinson το 1938 και ξανά ο Craig Schensted το 1961. Τη γενική μορφή έδωσε ο Donald Knuth το 1970.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/RSK/TotDRSK.pdf: statement (with «largest entries m and n»; the exact bijection needs entries at most m and n, because a row or column of the matrix may be zero: Wikipedia raw «Robinson–Schensted–Knuth correspondence», weights of the tableaux = row and column sums); «a pair of such tableaux, on 13 cells, is converted to a matrix whose entries sum to 13»; Robinson 1938, Schensted 1961, Knuth 1970. Python implementation of the reverse algorithm on the yellow pair of the picture: (6,2),(6,2),(5,3),(5,3),(5,3),(4,8),(4,7),(3,4),(3,2),(2,5),(2,1),(2,1),(1,2), agreeing with the steps visible in the crop (6 2, 4 8, 4 7, 3 4, 3 2, 2 5); for m=n=N=2: 10 matrices, 3²+1² = 10 pairs, 10 different images.

OLD:
```
alt="THEOREM OF THE DAY: The Robinson–Schensted–Knuth Correspondence"
```
NEW:
```
alt="Ζεύγη πινάκων Young που μικραίνουν βήμα βήμα, με ένα πράσινο και ένα κόκκινο κελί σε κάθε βήμα"
```
Evidence: image th5i/12_00.jpg viewed; the title in the alt text is replaced by a description.

## 13 — Lagrange

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν \(G\) είναι πεπερασμένη ομάδα και \(H\) υποομάδα της, τότε η τάξη της \(H\) (το πλήθος των στοιχείων της) διαιρεί την τάξη της \(G\).</div><div style="text-align: justify;"><b>Παράδειγμα.</b> Οι συμμετρίες του τετραγώνου αποτελούν ομάδα \(G\) με 8 στοιχεία: τέσσερις στροφές (\(0^\circ,90^\circ,180^\circ,270^\circ\)) και τέσσερις ανακλάσεις. Οι στροφές αποτελούν υποομάδα \(H\) με 4 στοιχεία, και το 4 διαιρεί το 8.</div><div style="text-align: justify;">Η εικόνα δείχνει τις τέσσερις ανακλάσεις και πού πηγαίνουν οι κορυφές \(a,b,c,d\), καθώς και αντίγραφα του πορτρέτου του Lagrange στραμμένα και ανακλασμένα. Το \(\tau=2\pi\) είναι ο συμβολισμός του φύλλου για τον πλήρη κύκλο.</div><div style="text-align: justify;"><b>Η ιδέα της απόδειξης.</b> Αν πολλαπλασιάσουμε όλα τα στοιχεία της \(H\) με μια ανάκλαση, παίρνουμε ακριβώς τις τέσσερις ανακλάσεις. Γενικά, τα σύνολα \(Hg\) (σύμπλοκα) έχουν όλα \(|H|\) στοιχεία, και δύο από αυτά είτε ταυτίζονται είτε δεν έχουν κοινό στοιχείο. Άρα χωρίζουν την \(G\) σε ισοπληθή μέρη.</div><div style="text-align: justify;">Το αντίστροφο δεν ισχύει: η ομάδα \(A_4\) των άρτιων μεταθέσεων τεσσάρων αντικειμένων έχει 12 στοιχεία, αλλά καμία υποομάδα με 6.</div><div style="text-align: justify;">Ο Joseph-Louis Lagrange δημοσίευσε το 1771 μια ειδική περίπτωση, για μεταθέσεις των ριζών πολυωνύμων. Η γενική μορφή ήρθε τον επόμενο αιώνα.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/Lagrange/TotDLagrange.pdf: statement; dihedral group of order 8, H the four rotations, cosets «(a) have |H| elements; and (b) are identical or disjoint»; «In 1771 … published, without proof, a special case of this theorem relating to permutations of polynomial roots. It took 100 years to arrive at its general form». Wikipedia raw «Lagrange's theorem (group theory)»: 1771; Cauchy 1844, Jordan 1861. (The PDF gives 1812 for Cauchy; the sources disagree, so no later date is written.) sympy: the subgroups of A4 generated by up to three elements have orders 1, 2, 3, 4, 12 (every subgroup of A4 is of this kind), none of order 6.

OLD:
```
alt="THEOREM OF THE DAY: Lagrange’s Theorem"
```
NEW:
```
alt="Οι τέσσερις ανακλάσεις του τετραγώνου και πορτρέτα του Lagrange στραμμένα και ανακλασμένα"
```
Evidence: image th5i/13_00.jpg viewed; the title in the alt text is replaced by a description.

## 14 — Shapley–Folkman–Starr

OLD:
```
<div class="separator" style="clear: both; text-align: left;"><a href="https://en.wikipedia.org/wiki/Shapley%E2%80%93Folkman_lemma">Shapley-Folkman-Starr theorem</a></div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(A\) μη κενό συμπαγές σύνολο στον \(\mathbb R^d\). Παίρνουμε τον μέσο όρο \(n\) αντιγράφων του κατά Minkowski, δηλαδή όλα τα σημεία\[\frac{a_1+a_2+\cdots+a_n}{n},\quad a_i\in A.\]Η απόσταση Hausdorff αυτού του συνόλου από την κυρτή θήκη \(\mathrm{Conv}(A)\) είναι το πολύ\[\frac{\sqrt d}{n}\,R,\]όπου \(R\) η ακτίνα της μικρότερης μπάλας που περιέχει το \(A\). Άρα τείνει στο 0 όταν \(n\to\infty\).</div><div style="text-align: justify;">Με απλά λόγια, όσα περισσότερα αντίγραφα προσθέτουμε, τόσο πιο κυρτό γίνεται το αποτέλεσμα. Η εικόνα το δείχνει με τον χάρτη της Γαλλίας: καθώς μεγαλώνει το \(n\), οι κόλποι και οι προεξοχές σβήνουν.</div><div style="text-align: justify;"><b>Παράδειγμα στην ευθεία.</b> Για \(A=\{0,1\}\) ο μέσος όρος \(n\) αντιγράφων είναι το σύνολο \(\{0,\frac1n,\frac2n,\ldots,1\}\) και η κυρτή θήκη το διάστημα \([0,1]\). Το πιο απομακρυσμένο σημείο του διαστήματος απέχει \(\frac1{2n}\), όσο ακριβώς και το φράγμα, αφού \(d=1\) και \(R=\frac12\).</div><div style="text-align: justify;">Το λήμμα των Lloyd Shapley και Jon Folkman πρωτοδημοσιεύτηκε το 1969 σε εργασία του οικονομολόγου Ross Starr, που μελετούσε την ισορροπία αγορών με μη κυρτές προτιμήσεις.</div><div style="text-align: justify;"><a href="https://en.wikipedia.org/wiki/Shapley%E2%80%93Folkman_lemma">Περισσότερα στη Wikipedia (στα αγγλικά)</a></div>
```
Evidence: image: d_H((A+…+A)/n, Conv(A)) = O(√d/n), A compact. Wikipedia raw «Shapley–Folkman lemma»: Shapley–Folkman theorem «d_H(Q, conv Q)² ≤ Σ_max D (rad Q_n)²»; for n equal summands this is ≤ d·R², and division by n gives √d·R/n, exactly the formula of the picture; example {0,1}: «only 1/4, which is half the distance 1/2» (n = 2, i.e. 1/(2n)); «was first published by the economist Ross M. Starr, who was investigating the existence of economic equilibria», Starr 1969; non-convex preferences.

OLD:
```
alt="Shapley-Folkman-Starr theorem"
```
NEW:
```
alt="Οι ορισμοί της απόστασης Hausdorff, του αθροίσματος Minkowski και της κυρτής θήκης, και ο χάρτης της Γαλλίας που γίνεται όλο και πιο κυρτός"
```
Evidence: image th5i/14_00.jpg viewed; the title in the alt text is replaced by a description.

## 15 — Schur, πραγματικές ρίζες

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(f(x)=a_0+a_1x+\cdots+a_mx^m\) και \(g(x)=b_0+b_1x+\cdots+b_nx^n\) πολυώνυμα με πραγματικούς συντελεστές. Υποθέτουμε ότι έχουν μόνο πραγματικές ρίζες και ότι όλες οι ρίζες του \(g\) έχουν το ίδιο πρόσημο. Τότε και το πολυώνυμο\[f(x)\odot g(x)=\sum_{k=0}^{\min(m,n)}k!\,a_kb_k\,x^k\]έχει μόνο πραγματικές ρίζες. Αν επιπλέον \(a_0b_0\ne0\), οι ρίζες αυτές είναι διαφορετικές μεταξύ τους.</div><div style="text-align: justify;">Στην εικόνα η μπλε καμπύλη είναι η\[\begin{aligned}f(x)&=24+62x+15x^2\\&\quad-28x^3-3x^4+2x^5,\end{aligned}\]με ρίζες \(-3,\,-1,\,-\frac12,\,2,\,4\), και η κόκκινη η\[\begin{aligned}g(x)&=43-173x+221x^2\\&\quad-107x^3+17x^4,\end{aligned}\]που έχει τέσσερις θετικές ρίζες. Το αποτέλεσμα είναι\[\begin{aligned}f\odot g&=1032-10726x+6630x^2\\&\quad+17976x^3-1224x^4,\end{aligned}\]με ρίζες περίπου \(-0{,}976\), \(0{,}105\), \(0{,}549\) και \(15{,}009\), όλες πραγματικές.</div><div style="text-align: justify;">Η συνθήκη για το πρόσημο χρειάζεται. Αν μετατοπίσουμε το \(g\) αριστερά κατά \(\frac23\) (πράσινη καμπύλη), μία ρίζα του γίνεται αρνητική. Τότε το \(f(x)\odot g(x+\frac23)\) έχει δύο πραγματικές ρίζες και δύο μιγαδικές.</div><div style="text-align: justify;">Ο Issai Schur απέδειξε το θεώρημα το 1914.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/SchurRealZeros/TotDSchurRealZeros.pdf: statement; the three polynomials; «If g is shifted left by the transformation x → x + 2/3 then … the theorem need not apply»; «Issai Schur’s 1914 result». sympy: f = (x−4)(x−2)(x+1)(x+3)(2x+1); zeros of g 0.478, 0.936, 1.890, 2.990; f⊙g = 1032 − 10726x + 6630x² + 17976x³ − 1224x⁴ with zeros −0.975781, 0.104946, 0.548583, 15.008527; zeros of g(x+2/3) −0.189, 0.270, 1.223, 2.323; zeros of f⊙g(x+2/3) 0.147434, 8.612330, −0.147856 ± 0.126795i.

OLD:
```
alt="THEOREM OF THE DAY: A Theorem of Schur on Real-Rootedness"
```
NEW:
```
alt="Οι γραφικές παραστάσεις των f(x), g(x) και g(x + 2/3) και από κάτω οι τύποι των f, g και f⊙g"
```
Evidence: image th5i/15_00.jpg viewed; the title in the alt text is replaced by a description.

## 16 — Green, Stokes, απόκλιση

OLD:
```
<div style="text-align: left;"><a href="https://en.wikipedia.org/wiki/Green%27s_theorem">Green's Theorem</a></div>
```
NEW:
```
<div style="text-align: justify;">Τα τρία θεωρήματα έχουν κοινή ιδέα: το ολοκλήρωμα στο σύνορο ενός χωρίου ισούται με το ολοκλήρωμα κάποιας παραγώγου στο εσωτερικό του. Οι συναρτήσεις και τα πεδία έχουν συνεχείς μερικές παραγώγους σε ανοιχτό σύνολο που περιέχει το χωρίο.</div><div style="text-align: justify;"><b>1. <a href="https://en.wikipedia.org/wiki/Green%27s_theorem">Θεώρημα του Green</a>.</b> Αν \(R\) είναι το χωρίο του επιπέδου που περικλείει η απλή κλειστή, τμηματικά λεία καμπύλη \(C\), με θετική φορά (αντίθετη των δεικτών του ρολογιού), τότε\[\begin{aligned}\iint_R\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)dx\,dy&\\=\oint_C P\,dx+Q\,dy.&\end{aligned}\]</div>
```
Evidence: Wikipedia raw «Green's theorem»: «Let C be a positively oriented, piecewise smooth, simple closed curve in a plane, and let R be the region bounded by C. If P and Q are functions of (x, y) defined on an open region containing R and have continuous partial derivatives there». Same formula as in the picture.

OLD:
```
<div style="text-align: justify;"><a href="https://en.wikipedia.org/wiki/Stokes%27_theorem">Stoke's Theorem</a></div>
```
NEW:
```
<div style="text-align: justify;"><b>2. <a href="https://en.wikipedia.org/wiki/Stokes%27_theorem">Θεώρημα του Stokes</a>.</b> Αν \(S\) είναι προσανατολισμένη, τμηματικά λεία επιφάνεια με σύνορο την κλειστή καμπύλη \(C\), που διατρέχεται σύμφωνα με τον κανόνα του δεξιού χεριού, τότε\[\oint_C\vec F\cdot d\vec r=\iint_S(\nabla\times\vec F)\cdot d\vec S.\]</div>
```
Evidence: Wikipedia raw «Stokes' theorem»: «relates the behavior of a vector field along the edge of a surface to the behavior of its curl on the surface itself»; «The positive direction around the boundary and the positive normal direction are related by the right-hand rule». The English name is «Stokes' theorem» (George Stokes), not «Stoke's».

OLD:
```
<div style="text-align: justify;"><a href="https://en.wikipedia.org/wiki/Divergence_theorem">Divergence's Theorem</a></div>
```
NEW:
```
<div style="text-align: justify;"><b>3. <a href="https://en.wikipedia.org/wiki/Divergence_theorem">Θεώρημα της απόκλισης (Gauss)</a>.</b> Αν \(G\) είναι συμπαγές στερεό με τμηματικά λείο σύνορο την κλειστή επιφάνεια \(S\), με το κάθετο διάνυσμα προς τα έξω, τότε\[\iint_S\vec F\cdot d\vec S=\iiint_G(\nabla\cdot\vec F)\,dV.\]</div><div style="text-align: justify;"><b>Δύο γρήγοροι έλεγχοι.</b> Για \(P=-y\), \(Q=x\) στον μοναδιαίο δίσκο, και τα δύο μέλη του τύπου του Green είναι \(2\pi\). Για \(\vec F=(x,y,z)\) στη μοναδιαία μπάλα η απόκλιση είναι 3, οπότε και τα δύο μέλη του τρίτου τύπου είναι \(4\pi\).</div><div style="text-align: justify;">Στην εικόνα τα ονόματα «Stoke's» και «Divergence's» είναι γραμμένα λάθος. Στα αγγλικά λέγονται Stokes’ theorem και divergence theorem.</div>
```
Evidence: Wikipedia raw «Divergence theorem»: «V … compact and has a piecewise smooth boundary S … F is a continuously differentiable vector field defined on a neighborhood of V». sympy: line integral of (−y, x) round the unit circle 2π, double integral of 2 over the disc 2π; triple integral of 3 over the unit ball 4π, flux = surface area 4π.

OLD:
```
alt="Green's, Stoke's & Divergence's Theorems"
```
NEW:
```
alt="Οι τύποι των θεωρημάτων του Green, του Stokes και της απόκλισης, ο ένας κάτω από τον άλλον"
```
Evidence: image th5i/16_00.jpg viewed; the three formulas are right, two English names are misspelt.

## TITLE 0: Γιατί οι πρώτοι αριθμοί είναι άπειροι: Το θεώρημα του Ευκλείδη και η απόδειξή του
## TITLE 1: Αλγόριθμος του Strassen: Πολλαπλασιασμός πινάκων 2×2 με 7 πολλαπλασιασμούς αντί για 8
## TITLE 2: Θεώρημα McNugget: Ο μεγαλύτερος αριθμός που δεν γράφεται ως am + bn είναι ο mn − m − n
## TITLE 3: Θεώρημα Rao–Blackwell: Πώς βελτιώνεται ένας εκτιμητής με ένα επαρκές στατιστικό
## TITLE 4: Πρώτο θεώρημα μη πληρότητας του Gödel: Η απόδειξη με διαγωνιοποίηση (βίντεο)
## TITLE 5: Θεώρημα της συνέλιξης: Γινόμενο πολυωνύμων με τον διακριτό μετασχηματισμό Fourier
## TITLE 6: Το μήκος του μοναδιαίου κύκλου είναι άρρητο: Γιατί το 2π δεν γράφεται ως κλάσμα
## TITLE 7: Ταυτότητα της Sophie Germain: Η παραγοντοποίηση του x⁴ + 4y⁴ και τα χειρόγραφά της
## TITLE 8: Νόμος των μεγάλων αριθμών: Η συχνότητα πλησιάζει τη μέση πιθανότητα (Poisson, 1837)
## TITLE 9: Θεώρημα ολικής πιθανότητας: Ποιος κερδίζει στο τένις από το 40–40;
## TITLE 10: Θεώρημα του Ore: Πότε ένα γράφημα έχει κύκλο Hamilton, με παράδειγμα 9 κορυφών
## TITLE 11: Θεώρημα minimax του von Neumann: Η τιμή ενός παιχνιδιού μηδενικού αθροίσματος
## TITLE 12: Αντιστοιχία Robinson–Schensted–Knuth: Από πίνακες ακεραίων σε ζεύγη πινάκων Young
## TITLE 13: Θεώρημα του Lagrange στις ομάδες: Η τάξη κάθε υποομάδας διαιρεί την τάξη της ομάδας
## TITLE 14: Θεώρημα Shapley–Folkman–Starr: Τα αθροίσματα πολλών συνόλων γίνονται σχεδόν κυρτά
## TITLE 15: Θεώρημα του Schur: Πότε ο συνδυασμός δύο πολυωνύμων έχει μόνο πραγματικές ρίζες
## TITLE 16: Θεωρήματα Green, Stokes και απόκλισης (Gauss): Οι τρεις τύποι και οι υποθέσεις τους

## DUP 9 pr1
KEEP 1689417294585735482 (batch pr1, https://www.eisatopon.gr/2026/11/4040.html, live 200) / DELETE #9 = 4505715795401907933 (2024). Neither has reader comments. The newer post states the same theorem with its hypotheses, treats the same Federer–Nadal example with the full derivation v = p² + 2pqv, the same result p²/(p² + q²), the example p = 0,60 → 69,23% (recomputed: 0.36/0.52 = 0.692307…) and links to the same PDF. #9 is only the picture with «Click here». Nothing has to move. No edits were written for #9.

## NOTES
- #2 vs 311886601569380412 (b316), 2760490349157050294 (b235), 9140523824567805612 (b253): those are quizzes about 6, 9, 20 only; #2 has the theorem for two numbers and the count (m−1)(n−1)/2. Keep all.
- #4: the same subject as th1 #1/#4 and others, but this is the only post with this video. Keep.
- #6 vs 3108976099700050198 (Lambert and Lindemann, history) and 2684671490625307123: own picture and PDF. Keep.
- #7 vs 4046957976916642124 (th1 #47, a⁴ + 4) and 892670627619533622 (a4, factorisation): #7 has the manuscripts. Keep. Its picture gives wrong life dates of Sophie Germain (1778–1835); the text now says so. No new image is needed.
- #8 vs 3186473464294691815 (pr3) and 8837231961989902201 (pr4): those are about means and the gambler’s fallacy; #8 is Poisson’s version with unequal probabilities. Keep.
- #10 vs #21 (3925114144650564008): different pictures. The graph of #21 has 7 vertices with degrees 4,4,4,4,4,3,3; the two vertices of degree 3 are adjacent, so every non-adjacent pair has sum at least 7 and Ore’s condition holds. Keep both only if #21 gets a Greek text about its own picture; otherwise keep #10.
- #16 vs 6189177684900984354 and 794796618902696155 (o2): those are «name the theorem» quizzes without the hypotheses. Keep. The three formulas in the picture are right; the names «Stoke’s» and «Divergence’s» in it are misspelt (said in the text).
- #1: the exponent sentence is time-dependent (state of 25/12/2026).
- #5: the picture links to its own large version, so the PDF has a separate text link.
- All TOTD PDFs of the group opened with WebFetch; no dead links. artofproblemsolving.com answers 403 to curl (bot block).

## DESC
- 0: Η απόδειξη του Ευκλείδη ότι οι πρώτοι αριθμοί είναι άπειροι, και γιατί το 2·3·5·7·11·13 + 1 = 30031 δεν είναι πρώτος.
- 1: Τα επτά γινόμενα του Strassen για τον πολλαπλασιασμό πινάκων 2×2 και η εξέλιξη του εκθέτη από το 2,807 έως τις ανακοινώσεις του 2026.
- 2: Αν m και n είναι πρώτοι μεταξύ τους, ο μεγαλύτερος αριθμός που δεν γράφεται ως am + bn είναι ο mn − m − n, με παράδειγμα τα 5 και 8.
- 3: Το θεώρημα Rao–Blackwell με διατύπωση, βίντεο και παράδειγμα: από μία ρίψη νομίσματος στον μέσο όρο δέκα ρίψεων.
- 4: Βίντεο και σύντομη εξήγηση της απόδειξης του πρώτου θεωρήματος μη πληρότητας του Gödel με την πρόταση που μιλά για τον εαυτό της.
- 5: Η συνέλιξη δύο διανυσμάτων και ο μετασχηματισμός Fourier, με παράδειγμα το γινόμενο δύο πολυωνύμων από τις τιμές τους σε επτά σημεία.
- 6: Το 2π, το μήκος του κύκλου με ακτίνα 1, είναι άρρητος αριθμός: το επιχείρημα του Lambert με την εφαπτομένη του π/4.
- 7: Η ταυτότητα x⁴ + 4y⁴ = (x² + 2xy + 2y²)(x² − 2xy + 2y²) και δύο αποσπάσματα από τα χειρόγραφα της Sophie Germain.
- 8: Ο νόμος των μεγάλων αριθμών στη μορφή του Poisson και ένα πείραμα με 100, 1000 και 10000 δοκιμές.
- 9: Με το θεώρημα ολικής πιθανότητας υπολογίζεται η πιθανότητα να κερδίσει ένας παίκτης του τένις το γκέιμ από το 40–40.
- 10: Αν δύο μη γειτονικές κορυφές έχουν πάντα άθροισμα βαθμών τουλάχιστον n, το γράφημα έχει κύκλο Hamilton: παράδειγμα με 9 κορυφές.
- 11: Το θεώρημα minimax του von Neumann σε ένα παιχνίδι με δύο χρώματα: οι βέλτιστες μικτές στρατηγικές και η τιμή του παιχνιδιού.
- 12: Η αντιστοιχία ένα προς ένα ανάμεσα σε πίνακες μη αρνητικών ακεραίων και ζεύγη ημικανονικών πινάκων Young, με παραδείγματα.
- 13: Η τάξη μιας υποομάδας διαιρεί την τάξη της πεπερασμένης ομάδας: παράδειγμα με τις οκτώ συμμετρίες του τετραγώνου.
- 14: Ο μέσος όρος πολλών αντιγράφων ενός συνόλου πλησιάζει την κυρτή του θήκη: διατύπωση, φράγμα και παράδειγμα με το σύνολο {0, 1}.
- 15: Ένα θεώρημα του Schur (1914) για πολυώνυμα με μόνο πραγματικές ρίζες, με αριθμητικό παράδειγμα και με μια περίπτωση που δεν εφαρμόζεται.
- 16: Τα θεωρήματα του Green, του Stokes και της απόκλισης με τις υποθέσεις τους και δύο γρήγορους ελέγχους στον μοναδιαίο κύκλο και στη μπάλα.
