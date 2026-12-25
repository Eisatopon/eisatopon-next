# th7 group B — posts 16–31

## 16 — van der Waerden (permanent)
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(A\) ένας \(n\times n\) διπλά στοχαστικός πίνακας: τα στοιχεία του είναι μη αρνητικά και κάθε γραμμή και κάθε στήλη έχει άθροισμα 1. Τότε\[\operatorname{per}(A)\ge\frac{n!}{n^n}\]και η ισότητα ισχύει μόνο όταν όλα τα στοιχεία του είναι ίσα με \(\frac1n\).</div><div style="text-align: justify;">Η περμανέντα \(\operatorname{per}(A)\) είναι το άθροισμα όλων των γινομένων που παίρνουμε διαλέγοντας ένα στοιχείο από κάθε γραμμή και κάθε στήλη. Μοιάζει με την ορίζουσα, αλλά χωρίς τα αρνητικά πρόσημα.</div><div style="text-align: justify;">Στην εικόνα τρεις υπολογιστές \(C_1,C_2,C_3\) ενός αεροπλάνου δίνουν τρεις εξόδους \(O_1,O_2,O_3\) και αποφασίζει η πλειοψηφία. Οι πίνακες δίνουν τις σχετικές πιθανότητες βλάβης. Αν κάθε υπολογιστής κάνει ένα λάθος, το σύστημα είναι ασφαλές όταν τα λάθη πέφτουν σε διαφορετικές εξόδους. Η πιθανότητα γι’ αυτό είναι η περμανέντα:\[\begin{aligned}\text{Σύστημα 1:}\quad&\tfrac{185}{576}\approx0{,}321\\\text{Σύστημα 2:}\quad&\tfrac{137}{576}\approx0{,}238\end{aligned}\]Το ελάχιστο για \(n=3\) είναι \(\frac{3!}{3^3}=\frac29\approx0{,}222\), άρα το δεύτερο σύστημα είναι κοντά στο χειρότερο δυνατό.</div><div style="text-align: justify;">Ο van der Waerden έθεσε το ερώτημα το 1926. Οι αποδείξεις των Egorychev και Falikman δημοσιεύτηκαν γύρω στο 1980–1981.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/VDW/TotDVDW.pdf: «If A is an n × n, doubly-stochastic matrix then its permanent satisfies … per(A) ≥ n!/n^n, and equality is attained uniquely by the matrix all of whose entries are 1/n»; «Its value is 185/576 ≈ 0.32 … System 2 … approx. 0.24». Computed with fractions from the picture: all row and column sums 1; per = 185/576 = 0.32118 and 137/576 = 0.23785; 3!/27 = 0.2222. Dates: PDF «independently … Egorychev and … Falikman, in 1980 and 1981»; Wikipedia raw «Permanent (mathematics)»: «In 1926, Van der Waerden conjectured», «in 1981 by G. P. Egorychev and D. I. Falikman».

OLD:
```
alt="THEOREM OF THE DAY: van der Waerden’s Conjecture"
```
NEW:
```
alt="Επιβατικό αεροπλάνο και δύο πίνακες 3×3 με πιθανότητες βλάβης, στους οποίους είναι διαγραμμένο ένα κελί σε κάθε γραμμή"
```
Evidence: image th7i/16_00.jpg viewed; the title in the alt text is replaced by a description.

## 17 — Dilworth
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Σε κάθε πεπερασμένο μερικά διατεταγμένο σύνολο, το μέγεθος της μεγαλύτερης αντιαλυσίδας ισούται με το ελάχιστο πλήθος αλυσίδων που χρειάζονται για να καλυφθούν όλα τα στοιχεία.</div><div style="text-align: justify;"><i>Αλυσίδα</i> είναι ένα σύνολο στοιχείων που συγκρίνονται όλα μεταξύ τους ανά δύο. <i>Αντιαλυσίδα</i> είναι ένα σύνολο στο οποίο δεν συγκρίνονται κανένα δύο διαφορετικά στοιχεία.</div><div style="text-align: justify;">Στα διαγράμματα Hasse της εικόνας η διάταξη είναι η σχέση «διαιρεί»: οι γραμμές ανεβαίνουν από έναν αριθμό στα πολλαπλάσιά του. Αριστερά βρίσκονται οι διαιρέτες του 24. Η μεγαλύτερη αντιαλυσίδα έχει 2 στοιχεία, π.χ. \(\{2,3\}\), και αρκούν δύο αλυσίδες:\[\{1,2,4,8,24\},\qquad\{3,6,12\}.\]</div><div style="text-align: justify;">Δεξιά υπάρχουν 13 αριθμοί. Η \(\{8,10,12,15\}\) είναι αντιαλυσίδα με 4 στοιχεία και οι αριθμοί καλύπτονται από τέσσερις αλυσίδες:\[\begin{gathered}\{5,15\},\quad\{1,10,30,60\},\\\{3,6,12\},\quad\{2,4,8,24\}.\end{gathered}\]Άρα το 4 είναι ταυτόχρονα το μέγιστο και το ελάχιστο.</div><div style="text-align: justify;">Ο Robert Dilworth δημοσίευσε το θεώρημα το 1950.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Dilworth/TotDDilworth.pdf: «In a finite partial order, the size of a maximum antichain is equal to the minimum number of chains needed to cover all elements»; «{8, 10, 12, 15} is a maximum antichain of size 4; and { {5, 15}, {1, 10, 30, 60}, {3, 6, 12}, {2, 4, 8, 24} } is a set of 4 chains»; «Robert Dilworth’s 1950 theorem». Computed over all subsets: maximum antichain 2 for the divisors of 24, 4 for {1,2,3,4,5,6,8,10,12,15,24,30,60}; the four chains cover the 13 numbers. The 10 and 20 lines of the two diagrams agree with the computed covering relations. (20 is not in the right diagram, so it is not called «divisors of 60».)

OLD:
```
alt="THEOREM OF THE DAY: Dilworth’s Theorem"
```
NEW:
```
alt="Δύο διαγράμματα Hasse με τη σχέση «διαιρεί»: αριστερά οι διαιρέτες του 24, δεξιά δεκατρείς αριθμοί από το 1 έως το 60"
```
Evidence: image th7i/17_00.jpg viewed; the title in the alt text is replaced by a description.

## 18 — Euclid–Euler
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Ένας άρτιος θετικός ακέραιος είναι τέλειος, δηλαδή ίσος με το άθροισμα των γνήσιων διαιρετών του, αν και μόνο αν έχει τη μορφή\[2^{n-1}(2^n-1),\]όπου ο \(2^n-1\) είναι πρώτος.</div><div style="text-align: justify;">Για \(n=2,3,5,7,13\) παίρνουμε τους 6, 28, 496, 8128 και 33550336. Η εικόνα δείχνει μερικές ιδιότητές τους:</div><div style="text-align: justify;">• Οι αντίστροφοι των διαιρετών, εκτός από το 1, έχουν άθροισμα 1:\[\begin{gathered}\tfrac12+\tfrac13+\tfrac16=1,\\\tfrac12+\tfrac14+\tfrac17+\tfrac1{14}+\tfrac1{28}=1.\end{gathered}\]</div><div style="text-align: justify;">• Είναι τρίγωνοι αριθμοί: \(6=1+2+3\) και \(28=1+2+\cdots+7\).</div><div style="text-align: justify;">• Μετά το 6, είναι αθροίσματα κύβων διαδοχικών περιττών: \(28=1^3+3^3\), \(496=1^3+3^3+5^3+7^3\).</div><div style="text-align: justify;">• Μετά το 6, αν προσθέτουμε ξανά και ξανά τα ψηφία, φτάνουμε στο 1: \(33550336\to28\to10\to1\).</div><div style="text-align: justify;">Ο Ευκλείδης απέδειξε τη μία κατεύθυνση στα Στοιχεία (βιβλίο IX, πρόταση 36) και ο Euler την άλλη. Δεν είναι γνωστό αν οι τέλειοι αριθμοί είναι άπειροι ούτε αν υπάρχει περιττός τέλειος αριθμός.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/EuclidEuler/TotDEuclidEuler.pdf: «An even positive integer is a perfect number … if and only if it has the form 2^(n−1)(2^n − 1), for some n such that 2^n − 1 is prime»; «digital root … equal to 1, which is also the sum of the reciprocals of their non-trivial divisors; they are triangular numbers»; «(Prop. 36) to Book IX of Euclid’s Elements. Leonhard Euler supplied the proof that these are the only even perfect numbers». Computed with sympy: n = 2, 3, 5, 7, 13 give 6, 28, 496, 8128, 33550336, each equal to the sum of its proper divisors, reciprocals of the divisors > 1 sum to 1; 1+27 = 28; 1+27+125+343 = 496; digit sum of 33550336 = 28. The number 6 is an exception for the cubes and the digital root. Open questions: Wikipedia raw «Perfect number»: «It is not known whether there are any odd perfect numbers, nor whether infinitely many perfect numbers exist»; a WebSearch for 2026 found only unreviewed preprints.

OLD:
```
alt="THEOREM OF THE DAY: The Euclid-Euler Theorem"
```
NEW:
```
alt="Μπαλόνια και καρδιές με τους τέλειους αριθμούς 6, 28, 496 και 33550336, αθροίσματα αντιστρόφων διαιρετών και μπάλες σε τρίγωνα"
```
Evidence: image th7i/18_00.jpg viewed; the title in the alt text is replaced by a description.

## 19 — Gauss (απόκλιση)
OLD:
```
alt="The Gauss Theorem"/></a></div>
```
NEW:
```
alt="Διατύπωση του θεωρήματος του Gauss στα αγγλικά, ο τύπος του και προσωπογραφία του Gauss"/></a></div><div style="text-align: justify;"><b>Θεώρημα (Gauss ή της απόκλισης).</b> Έστω \(V\) ένα συμπαγές στερεό με τμηματικά λείο σύνορο την κλειστή επιφάνεια \(S\), και \(\vec A\) διανυσματικό πεδίο με συνεχείς μερικές παραγώγους σε ανοιχτό σύνολο που περιέχει το \(V\). Τότε\[\iiint_V\nabla\cdot\vec A\;dV=\oint_S\vec A\cdot d\vec S,\]όπου το κάθετο διάνυσμα της \(S\) δείχνει προς τα έξω.</div><div style="text-align: justify;">Η εικόνα το εξηγεί με όρους φυσικής: το συνολικό αποτέλεσμα των πηγών και των καταβοθρών ενός διανυσματικού μεγέθους μέσα σε έναν όγκο, δηλαδή το ολοκλήρωμα της απόκλισής του, ισούται με την καθαρή ροή του μεγέθους μέσα από το σύνορο του όγκου. Γι’ αυτό το θεώρημα συνδέεται με τους νόμους διατήρησης.</div><div style="text-align: justify;"><b>Παράδειγμα.</b> Στον κύβο \([0,1]^3\) παίρνουμε \(\vec A=(x^2,0,0)\). Η απόκλιση είναι \(2x\), άρα\[\iiint_V2x\,dV=\int_0^1 2x\,dx=1.\]Ροή υπάρχει μόνο από την έδρα \(x=1\), όπου \(\vec A=(1,0,0)\): είναι \(1\cdot1=1\), όσο και το τριπλό ολοκλήρωμα.</div><div style="text-align: justify;">Ο Gauss απέδειξε ειδικές περιπτώσεις το 1813. Την πρώτη απόδειξη της γενικής μορφής έδωσε ο Mikhail Ostrogradsky το 1826.</div>
```
Evidence: Image th7i/19_00.jpg: «total sources and sinks of a vectorial quantity, or the integral volume of its divergence, is equal to the net flux of this vectorial quantity across the volume boundary» and the formula. Hypotheses: Wikipedia raw «Divergence theorem»: «compact and has a piecewise smooth boundary S … continuously differentiable vector field defined on a neighborhood of V». History: ibid. «Gauss … in 1813, when he proved special cases of the divergence theorem», «Mikhail Ostrogradsky, who gave the first proof of the general theorem, in 1826». Example computed by hand and trivially checked: both sides 1 (on the face x=0 the field is 0, on the other four faces it is tangent).

## 20 — Cayley
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Το πλήθος των δέντρων με \(n\ge1\) αριθμημένες κορυφές είναι\[n^{\,n-2}.\]</div><div style="text-align: justify;">Δέντρο είναι ένα συνεκτικό γράφημα χωρίς κύκλους. Δύο αριθμημένα δέντρα θεωρούνται διαφορετικά όταν δεν έχουν ακριβώς τις ίδιες ακμές. Με 3 κορυφές, για παράδειγμα, υπάρχουν \(3^1=3\) δέντρα: ένα για κάθε επιλογή της μεσαίας κορυφής.</div><div style="text-align: justify;">Η εικόνα δείχνει την περίπτωση \(n=7\). Αριστερά είναι το πλήρες γράφημα \(K_7\) και μέσα του δύο δέντρα με 6 ακμές το καθένα, ένα κόκκινο και ένα μπλε. Δεξιά τα βλέπουμε χωριστά: έχουν το ίδιο σχήμα, αλλά διαφορετικές ακμές, γι’ αυτό μετριούνται ως δύο.</div><div style="text-align: justify;">Το σχήμα αυτό έχει 4 συμμετρίες (εναλλάσσουμε τα δύο φύλλα ή τα δύο μακριά σκέλη), άρα αριθμείται με \(\frac{7!}{4}=1260\) τρόπους. Αν προσθέσουμε τις αριθμήσεις για όλα τα σχήματα δέντρων με 7 κορυφές, βρίσκουμε\[7^5=16807.\]</div><div style="text-align: justify;">Ο Arthur Cayley δημοσίευσε τον τύπο το 1889. Τον γνώριζαν ήδη ο Sylvester και ο Borchardt.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Cayley/TotDCayleyFormula.pdf: «The number of labelled trees on n vertices, n ≥ 1, is n^(n−2)»; «The two trees shown on the left are distinct subgraphs of K7 although they are isomorphic»; «a grand total of 7^5 = 16807»; «published this formula in 1889 … already known to Sylvester and Borchardt». Computed: determinant of the reduced Laplacian of K7 = 16807 = 7^5 (matrix-tree theorem); 7!/4 = 1260. Red edges 04, 03, 06, 01, 65, 12 and blue edges 54, 50, 52, 51, 23, 16 read off the picture agree in the two drawings.

OLD:
```
alt="THEOREM OF THE DAY: Cayley’s Formula"
```
NEW:
```
alt="Το πλήρες γράφημα με κορυφές 0 έως 6 και δύο δέντρα του, ένα κόκκινο και ένα μπλε, σχεδιασμένα και χωριστά"
```
Evidence: image th7i/20_00.jpg viewed; the title in the alt text is replaced by a description.

## 21 — Archimedean 4-polytopes
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;">Τα (κυρτά) αρχιμήδεια πολύτοπα στις 4 διαστάσεις έχουν για «έδρες» πλατωνικά και αρχιμήδεια στερεά, πρίσματα ή αντιπρίσματα, και οι συμμετρίες τους μεταφέρουν κάθε κορυφή σε οποιαδήποτε άλλη.</div><div style="text-align: justify;"><b>Θεώρημα (ταξινόμηση).</b> Τα πολύτοπα αυτά είναι:</div><div style="text-align: justify;">1. όσα προκύπτουν με την κατασκευή των Boole Stott και Wythoff (σε αυτά ανήκουν και τα έξι κανονικά),</div><div style="text-align: justify;">2. τα πρισματικά πολύτοπα,</div><div style="text-align: justify;">3. τα καρτεσιανά γινόμενα δύο κανονικών πολυγώνων,</div><div style="text-align: justify;">4. το «πεπλατυσμένο» 24-κύτταρο (snub 24-cell) του Thorold Gosset (1900),</div><div style="text-align: justify;">5. το μεγάλο αντίπρισμα (Grand Antiprism) των Conway και Guy (1965).</div><div style="text-align: justify;">Η εικόνα δείχνει ένα από τα κανονικά, το 24-κύτταρο. Αποτελείται από 24 οκτάεδρα και έχει 24 κορυφές, με έξι οκτάεδρα σε καθεμία. Εδώ έχουν «ξεδιπλωθεί» τέσσερα από αυτά στον τρισδιάστατο χώρο και οι διακεκομμένες γραμμές δείχνουν ποια σημεία κολλούν στις 4 διαστάσεις. Αν κόψουμε το 24-κύτταρο με έναν κατάλληλο τρισδιάστατο χώρο, οι τομές των οκταέδρων σχηματίζουν το κόλουρο οκτάεδρο που φαίνεται κάτω δεξιά.</div><div style="text-align: justify;">Την ταξινόμηση ολοκλήρωσαν οι John Conway και Michael Guy τη δεκαετία του 1960 με τη βοήθεια υπολογιστή.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/4Polytopes/TotD4Polytopes.pdf: the five classes, «Thorold Gosset’s snub-24-cell (1900)», «the Grand Antiprism (Conway–Guy, 1965)»; «consist of copies of prisms and Archimedean solids meeting at vertices in identical configurations (… the symmetry group of the polytope acts transitively on its vertices)»; «24 octahedra with six meeting at each of its 24 vertices»; «completed by J.H. Conway and Michael Guy in the 1960s using computer search». Wikipedia raw «Uniform 4-polytope»: «64 convex uniform 4-polytopes, including the 6 regular convex 4-polytopes, and excluding the infinite sets of the duoprisms and the antiprismatic prisms»; «The complete list of convex forms was finally enumerated by Conway and Guy … established by computer analysis». Computed with coordinates (permutations of (±1,±1,0,0)): 24 vertices, 96 edges, 24 octahedral cells (6 vertices each), 6 cells at every vertex; the section midway between a cell and the centre has 24 vertices, the permutations of (0, ±1/2, ±1) = truncated octahedron.

OLD:
```
alt="THEOREM OF THE DAY: The Classification of Archimedean 4-Polytopes"
```
NEW:
```
alt="Τέσσερα γαλάζια και πράσινα οκτάεδρα από το ανάπτυγμα του 24-κυττάρου και μια τομή του, το κόλουρο οκτάεδρο"
```
Evidence: image th7i/21_00.jpg viewed; the title in the alt text is replaced by a description.

## 22 — Sendov
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Εικασία του Sendov.</b> Έστω \(f(z)\) πολυώνυμο βαθμού \(n\ge2\) με όλες τις ρίζες του στον κλειστό μοναδιαίο δίσκο \(|z|\le1\). Τότε για κάθε ρίζα \(z_0\) του \(f\), ο κλειστός δίσκος με κέντρο \(z_0\) και ακτίνα 1 περιέχει τουλάχιστον μία ρίζα της παραγώγου \(f'(z)\).</div><div style="text-align: justify;">Τα οκτώ χρωματιστά σημεία της εικόνας είναι οι ρίζες του\[f(z)=z^8-\frac{17}{72}z^4+\frac{81}{256},\]όλες σε απόσταση \(\frac{\sqrt3}2\approx0{,}866\) από το 0. Τα επτά μαύρα σημεία δείχνουν μια υποθετική θέση για τις ρίζες της παραγώγου, μαζεμένες δεξιά. Η εικασία λέει ότι αυτό αποκλείεται, γιατί κανένα τους δεν βρίσκεται στους δίσκους των δύο πιο αριστερών ριζών. Πράγματι,\[f'(z)=8z^3\left(z^4-\frac{17}{144}\right),\]με τριπλή ρίζα στο 0, που απέχει λιγότερο από 1 από κάθε ρίζα του \(f\).</div><div style="text-align: justify;">Η εικασία διατυπώθηκε το 1959. Αποδείχθηκε για \(n\le8\) (Brown και Xiang, 1999) και για αρκετά μεγάλα \(n\) (Tao, 2020). Τον Αύγουστο του 2026 ο Lech Mazur δημοσίευσε απόδειξη για κάθε \(n\ge2\), που παρήχθη με τεχνητή νοημοσύνη και ελέγχθηκε στο σύστημα Lean. Ο Terence Tao παρουσίασε έπειτα μια απλουστευμένη μορφή της.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Sendov/TotDSendov.pdf: statement; «f ′(z) has three zeros at the origin, lying within unit distance of all the zeros of f(z) (the other four zeros are the fourth roots of 17/144)»; «all of our suggested critical points lie outside the unit circles centered at the two leftmost zeros». Computed with sympy from the zeros ±a±bi, ±b±ai, a = √6/3, b = √3/6: f = z^8 − 17z^4/72 + 81/256, f ′ = z^3(144z^4 − 17)/18 = 8z^3(z^4 − 17/144), |zeros| = 0.8660. Status: Wikipedia raw «Sendov's conjecture»: «first proposed by Blagovest Sendov in 1959», «Brown and Xiang proved the conjecture for n < 9 in 1999», «On 5 August 2026, a proof of Sendov's conjecture generated using OpenAI's GPT-5.6 Pro was posted by Lech Mazur. Terence Tao subsequently published an exposition verifying and simplifying the argument»; https://terrytao.wordpress.com/2026/08/12/a-digestion-of-the-proof-of-sendovs-conjecture/ (WebFetch summary): Mazur resolved the conjecture for all n ≥ 2, proof verified in Lean. Tao arXiv 2012.04125 (2020).

OLD:
```
alt="THEOREM OF THE DAY: Sendov’s Conjecture (a Theorem Under Construction!)"
```
NEW:
```
alt="Οκτώ χρωματιστές ρίζες μέσα στον μοναδιαίο κύκλο, ο δίσκος ακτίνας 1 γύρω από καθεμία και επτά μαύρα σημεία με ερωτηματικό"
```
Evidence: image th7i/22_00.jpg viewed; the title in the alt text is replaced by a description.

## 23 — Sperner
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Λήμμα.</b> Χωρίζουμε ένα τρίγωνο σε μικρότερα τρίγωνα (τριγωνοποίηση) και βάφουμε κάθε κορυφή κόκκινη (R), πράσινη (G) ή μπλε (B). Οι τρεις κορυφές του μεγάλου τριγώνου έχουν διαφορετικά χρώματα και σε καμία πλευρά του δεν εμφανίζονται και τα τρία. Αν \(T_C\) είναι το πλήθος των μικρών τριγώνων με κορυφές R, G, B κατά τη φορά των δεικτών του ρολογιού και \(T_A\) το πλήθος εκείνων με την αντίθετη φορά, τότε\[|T_C-T_A|=1.\]</div><div style="text-align: justify;">Άρα το συνολικό πλήθος των τρίχρωμων τριγώνων είναι περιττό, οπότε υπάρχει πάντα τουλάχιστον ένα.</div><div style="text-align: justify;">Το σχήμα της εικόνας έχει 21 μικρά τρίγωνα. Τρίχρωμα είναι τα τρία κίτρινα (\(T_C=3\)) και τα δύο μωβ (\(T_A=2\)), και η διαφορά είναι 1.</div><div style="text-align: justify;">Οι διακεκομμένες γραμμές δείχνουν γιατί το πλήθος είναι περιττό. Κάθε μία περνά από μια ακμή R–B και ενώνει τις δύο περιοχές στις πλευρές της. Περιττό πλήθος τέτοιων γραμμών έχουν μόνο τα τρίχρωμα τρίγωνα και η εξωτερική περιοχή. Σε κάθε γράφημα όμως οι κορυφές περιττού βαθμού είναι άρτιες σε πλήθος.</div><div style="text-align: justify;">Το λήμμα είναι του Emanuel Sperner (1928). Η γενίκευσή του σε περισσότερες διαστάσεις είναι ισοδύναμη με το θεώρημα σταθερού σημείου του Brouwer.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Topology/Sperner/TotDSperner.pdf: statement with «no edge of the main triangle contains all three colours», «|TC − TA| = 1», «you can check that TC = 3 and TA = 2», «The only dual vertices having odd degree … are the outside vertex and those inside small red-green-blue triangles», «Emanuel Sperner (1928) … equivalent to the … Brouwer fixed point theorem». Computed from the 17 vertices and 21 triangles read off the picture: clockwise R-G-B 3 (the yellow ones), anticlockwise 2 (the magenta ones); Euler count 2·17 − 11 − 2 = 21.

OLD:
```
alt="THEOREM OF THE DAY: Sperner’s Lemma"
```
NEW:
```
alt="Τριγωνοποιημένο τρίγωνο με κορυφές R, G, B, τρία κίτρινα και δύο μωβ τρίχρωμα τρίγωνα και διακεκομμένες δυϊκές ακμές"
```
Evidence: image th7i/23_00.jpg viewed; the title in the alt text is replaced by a description.

## 24 — Bregman
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(A\) ένας \(n\times n\) πίνακας με στοιχεία 0 και 1, που έχει \(r_i\ge1\) μονάδες στη γραμμή \(i\). Τότε\[\operatorname{per}(A)\le\prod_{i=1}^{n}(r_i!)^{1/r_i}.\]</div><div style="text-align: justify;">Για έναν τέτοιο πίνακα η περμανέντα \(\operatorname{per}(A)\) μετρά με πόσους τρόπους διαλέγουμε από μία μονάδα σε κάθε γραμμή και κάθε στήλη.</div><div style="text-align: justify;">Στην εικόνα τρέχουν έξι άλογα. Χωρίς πληροφορίες υπάρχουν \(6!=720\) δυνατές σειρές τερματισμού. Οι προβλέψεις τις περιορίζουν: τα GR και YL μπορούν να πάρουν τις θέσεις 1–3, το PP τις 2–5, το TG τις 3–6, το RS τις 4–6 και το BO οποιαδήποτε. Το γράφημα δείχνει αυτές τις δυνατότητες και οι κόκκινες γραμμές μία επιτρεπτή σειρά.</div><div style="text-align: justify;">Οι επιτρεπτές σειρές είναι τώρα μόνο \(\operatorname{per}(A)=56\). Το φράγμα του θεωρήματος, με \(r_i=3,3,4,4,3,6\), δίνει\[(3!)^{3/3}\cdot(4!)^{2/4}\cdot(6!)^{1/6}\approx88.\]</div><div style="text-align: justify;">Την ανισότητα διατύπωσε ως εικασία ο Henryk Minc το 1963 και την απέδειξε ο Lev Bregman το 1973.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Bregman/TotDBregman.pdf: «Let A be an n × n (0, 1)-matrix, with non-zero row sums r_i … per(A) ≤ ∏ (r_i!)^(1/r_i)»; «there are 56 in total»; «with value almost exactly 88 for our example». Computed from the form in the picture (rows {1,2,3}, {1,2,3}, {2,3,4,5}, {3,4,5,6}, {4,5,6}, {1..6}): permanent 56, bound 87.99925. Dates: Wikipedia raw «Permanent (mathematics)»: «conjectured by H. Minc in 1963 and proved by L. M. Brégman in 1973».

OLD:
```
alt="THEOREM OF THE DAY: Bregman’s Theorem"
```
NEW:
```
alt="Ιπποδρομία με έξι άλογα, προβλέψεις για το καθένα και διμερές γράφημα που ενώνει τα άλογα με τις δυνατές θέσεις τους"
```
Evidence: image th7i/24_00.jpg viewed; the title in the alt text is replaced by a description.

## 25 — McIver–Neumann
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν \(G\) είναι ομάδα μεταθέσεων ενός συνόλου με \(n\) στοιχεία και \(n\ne3\), τότε η \(G\) παράγεται από\[\left\lfloor\frac n2\right\rfloor\]στοιχεία της.</div><div style="text-align: justify;">Το \(n=3\) εξαιρείται, γιατί η \(S_3\) χρειάζεται 2 γεννήτορες, ενώ \(\lfloor3/2\rfloor=1\). Το φράγμα δεν βελτιώνεται γενικά: για \(n=8\) οι μεταθέσεις \((1\,2)\), \((3\,4)\), \((5\,6)\), \((7\,8)\) παράγουν ομάδα με 16 στοιχεία, που δεν παράγεται από λιγότερα από 4.</div><div style="text-align: justify;">Η εικόνα δείχνει τα πρώτα βήματα του αλγορίθμου Schreier–Sims, ο οποίος περιγράφει την ομάδα που παράγουν δοσμένες μεταθέσεις. Εδώ ξεκινά από τις \((1\,2)(3\,4)\) και \((1\,2\,3\,5)\). Μια μετάθεση που αφήνει σταθερά τα \(1,\dots,i-1\) και στέλνει το \(i\) στο \(j\) μπαίνει στη γραμμή \(i\) και στη στήλη \(j\). Έτσι η \((2\,4\,3\,5)\) μπαίνει στη θέση \((2,4)\) και η \((1\,4\,5\,2)\) στη θέση \((1,4)\). Η ομάδα που προκύπτει στο τέλος έχει 20 στοιχεία.</div><div style="text-align: justify;">Οι Annabelle McIver και Peter M. Neumann απέδειξαν το θεώρημα το 1987. Η απόδειξη στηρίζεται στην ταξινόμηση των πεπερασμένων απλών ομάδων.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/Halfn/TotDHalfn.pdf: «Let Ω be a set of order n, n ≠ 3, and let G be a permutation group acting on Ω. Then G may be generated by ⌊n/2⌋ elements»; the worked example S = {(1 2)(3 4), (1 2 3 5)}, «5×4×1×1×1 = 20»; «Annabelle McIver and Peter M. Neumann’s 1987 theorem … rests on the Classification of the Finite Simple Groups». Computed with sympy: order of the group generated by the two permutations 20; (1 2 3 5)·(1 2)(3 4) = (2 4 3 5) and (1 2)(3 4)·(2 4 3 5) = (1 4 5 2) (products from left to right); the group of the four transpositions has order 16, is commutative with x² = 1, so k elements generate at most 2^k elements and 4 are needed.

OLD:
```
alt="THEOREM OF THE DAY: The McIver–Neumann Halfn Bound"
```
NEW:
```
alt="Τρεις διαδοχικοί πίνακες 5×5 που γεμίζουν με μεταθέσεις κατά την εκτέλεση του αλγορίθμου Schreier–Sims"
```
Evidence: image th7i/25_00.jpg viewed; the title in the alt text is replaced by a description.

## 26 — Skolem–Noether
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(R\) και \(S\) άλγεβρες πεπερασμένης διάστασης πάνω από το ίδιο σώμα \(K\), με την \(R\) απλή και την \(S\) κεντρική και απλή. Αν \(f,g:R\to S\) είναι ομομορφισμοί, τότε υπάρχει αντιστρέψιμο \(s\in S\) ώστε\[g(r)=s^{-1}f(r)\,s\quad\text{για κάθε }r\in R.\]</div><div style="text-align: justify;">Οι άλγεβρες είναι προσεταιριστικές με μονάδα. <i>Απλή</i> σημαίνει ότι δεν έχει άλλα αμφίπλευρα ιδεώδη εκτός από το 0 και τον εαυτό της. <i>Κεντρική</i> σημαίνει ότι με όλα τα στοιχεία μετατίθενται μόνο τα πολλαπλάσια της μονάδας. Συνέπεια: κάθε αυτομορφισμός της άλγεβρας \(M_n(K)\) των \(n\times n\) πινάκων έχει τη μορφή \(x\mapsto s^{-1}xs\).</div><div style="text-align: justify;">Η εικόνα δείχνει την \(M_2(\mathbb F_2)\): τους 16 πίνακες \(2\times2\) με στοιχεία 0 και 1 (πράξεις modulo 2), με ονόματα 0–9 και A–F, και τον πίνακα πολλαπλασιασμού τους. Αντιστρέψιμοι είναι μόνο οι 1 έως 6, και οι αυτομορφισμοί είναι ακριβώς 6.</div><div style="text-align: justify;"><b>Παράδειγμα.</b> Οι 0, 1, 2, 3 αποτελούν σώμα με 4 στοιχεία, που έχει αυτομορφισμό ο οποίος εναλλάσσει τους 2 και 3. Αυτός γίνεται με συζυγία: \(4^{-1}\cdot2\cdot4=3\).</div><div style="text-align: justify;">Ο Thoralf Skolem δημοσίευσε το θεώρημα το 1927 και η Emmy Noether το ανακάλυψε ξανά το 1933.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Algebra/SkolemNoether/TotDSkolem.pdf: «Let R, S be finite dimensional algebras, R simple and S central simple. If f, g : R → S are homomorphisms then there is an element s ∈ S such that, for all r ∈ R, g(r) = s^−1 f(r)s»; «Only the matrices numbered 1 to 6 … are invertible … only 6 are automorphisms»; «first published in 1927 by Thoralf Skolem … Emmy Noether rediscovered it in 1933». Wikipedia raw «Skolem–Noether theorem»: same statement, «there exists a unit b in B». Computed: all 225 products of the table in the picture are correct; exactly 6 algebra automorphisms (search over all images of the basis), equal to the 6 inner ones; {0,1,2,3} is closed under + and ·; 4·2·4 = 3 and 4·4 = 1.

OLD:
```
alt="THEOREM OF THE DAY: The Skolem–Noether Theorem"
```
NEW:
```
alt="Ο πίνακας πολλαπλασιασμού των 15 μη μηδενικών πινάκων 2×2 με στοιχεία 0 και 1, και δίπλα οι 16 πίνακες με τα σύμβολα 0 έως F"
```
Evidence: image th7i/26_00.jpg viewed; the title in the alt text is replaced by a description.

## 27 — Albert–Brauer–Hasse–Noether
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Κάθε μη μεταθετική διαιρετική άλγεβρα πεπερασμένης διάστασης πάνω από ένα σώμα αριθμών \(K\), με κέντρο το \(K\), είναι κυκλική άλγεβρα.</div><div style="text-align: justify;">Σώμα αριθμών είναι μια πεπερασμένη επέκταση του \(\mathbb Q\). Σε μια διαιρετική άλγεβρα κάθε μη μηδενικό στοιχείο έχει αντίστροφο. Μια κυκλική άλγεβρα φτιάχνεται από μια επέκταση \(L/K\) βαθμού \(n\) με κυκλική ομάδα Galois, που παράγεται από τον \(\sigma\), και ένα νέο σύμβολο \(u\) με τους κανόνες\[\begin{gathered}u^n=q\in K,\quad q\ne0,\\ux=\sigma(x)u\quad(x\in L).\end{gathered}\]</div><div style="text-align: justify;">Η εικόνα αφορά το παράδειγμα του Dickson (1914). Με \(\omega=e^{2\pi i/7}\) (στο σχήμα \(\tau=2\pi\)), τα βέλη δείχνουν την απεικόνιση \(\theta:\omega\mapsto\omega^3\). Ο αριθμός \(\alpha=\omega+\omega^6\) είναι ρίζα της \(x^3+x^2-2x-1=0\) και ο \(\sigma=\theta^2\) μεταθέτει κυκλικά τις τρεις ρίζες της:\[\begin{aligned}\alpha&\approx1{,}247\\\sigma(\alpha)=\alpha^2-2&\approx-0{,}445\\\sigma^2(\alpha)=1-\alpha-\alpha^2&\approx-1{,}802\end{aligned}\]Στο σχήμα το \(\alpha\) είναι τοποθετημένο κατά λάθος κοντά στο 1,8. Με \(u^3=2\) και \(u\alpha=(\alpha^2-2)u\) προκύπτει διαιρετική άλγεβρα διάστασης 9 πάνω από το \(\mathbb Q\).</div><div style="text-align: justify;">Το θεώρημα ανακοίνωσαν οι Brauer, Hasse και Noether το 1931. Λίγο αργότερα κατέληξε σε αυτό και ο A. Adrian Albert.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Algebra/Main/TotDMainTheorem.pdf: «Every finite-dimensional noncommutative division algebra over a number field is a cyclic algebra»; «with σ = θ^2 … α = ω + ω^6 … solving x^3 + x^2 − 2x − 1 = 0»; «u^3 = q … uα = (α^2 − 2)u»; «9-dimensional algebra over Q»; «announced this result in 1931 with the American A. Adrian Albert close behind». Wikipedia raw «Albert–Brauer–Hasse–Noether theorem»: «every central simple algebra over an algebraic number field is cyclic». Computed: 2cos(2π/7) = 1.246980, 2cos(4π/7) = −0.445042 = α²−2, 2cos(6π/7) = −1.801938 = 1−α−α²; in the picture the point α is drawn at x ≈ 1.83 (pixel 822 of the axis 658 = 1.0, 855 = 2.0). q = 2: x³+x²−2x−1 has no root mod 2, so 2 is inert, the 2-adic valuation of every norm is a multiple of 3, 2 and 4 are not norms and the algebra of prime degree 3 is a division algebra.

OLD:
```
alt="THEOREM OF THE DAY: The Albert–Brauer–Hasse–Noether Main Theorem"
```
NEW:
```
alt="Οι έβδομες ρίζες της μονάδας σε κύκλο, με βέλη που δείχνουν τη δράση ω → ω³, και τρία κόκκινα σημεία στον πραγματικό άξονα"
```
Evidence: image th7i/27_00.jpg viewed; the title in the alt text is replaced by a description.

## 28 — Jordan lemma
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Λήμμα.</b> Έστω \(a>0\) και \(C_R\) το ημικύκλιο \(z=Re^{i\theta}\), \(0\le\theta\le\pi\). Αν η \(g\) είναι συνεχής στο \(C_R\) για όλα τα μεγάλα \(R\) και\[M_R=\max_{0\le\theta\le\pi}\left|g(Re^{i\theta})\right|\xrightarrow[R\to\infty]{}0,\]τότε\[\int_{C_R}e^{iaz}g(z)\,dz\xrightarrow[R\to\infty]{}0.\]</div><div style="text-align: justify;"><b>Απόδειξη.</b> Πάνω στο \(C_R\) είναι \(|e^{iaz}|=e^{-aR\sin\theta}\), άρα\[\begin{gathered}\left|\int_{C_R}e^{iaz}g(z)\,dz\right|\\\le 2M_RR\int_0^{\pi/2}e^{-aR\sin\theta}\,d\theta.\end{gathered}\]Για \(0\le\theta\le\frac\pi2\) ισχύει \(\sin\theta\ge\frac{2\theta}{\pi}\), οπότε το δεύτερο μέλος είναι το πολύ\[2M_RR\int_0^{\pi/2}e^{-2aR\theta/\pi}\,d\theta\le\frac{\pi}{a}M_R\to0.\]</div><div style="text-align: justify;"><b>Εφαρμογή.</b> Για \(g(z)=\frac1{z^2+1}\) και \(a=1\), το λήμμα και το ολοκληρωτικό υπόλοιπο στο \(z=i\) δίνουν\[\int_{-\infty}^{\infty}\frac{\cos x}{x^2+1}\,dx=\frac{\pi}{e}\approx1{,}156.\]</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει βίντεο για το λήμμα (YouTube, στα αγγλικά).</div>
```
Evidence: Wikipedia raw «Jordan's lemma»: bound «|∫_{C_R} f(z) dz| ≤ (π/a) M_R» for f = e^{iaz} g(z), a > 0, g continuous on the contour; limit 0 when M_R → 0. Computed: 2R∫0^{π/2} e^{−2aRθ/π}dθ = (π/a)(1−e^{−aR}) ≤ π/a; numerically for g = 1/(z²+1), a = 1: |integral| = 0.30134, 0.069462, 0.007249, 0.0042911 for R = 2, 5, 10, 20, below π/(R²−1); mpmath: ∫cos x/(x²+1) = 1.15572734979 = π/e. Video alive: YouTube oembed gives «Complex Analysis: Jordan's Lemma», author qncubed3.

OLD:
```
alt="Jordan's Lemma (Proof)"
```
NEW:
```
alt="Το λήμμα του Jordan: το ολοκλήρωμα στο ημικύκλιο ακτίνας R του άνω ημιεπιπέδου τείνει στο 0"
```
Evidence: image th7i/28_00.jpg viewed; the title in the alt text is replaced by a description.

## 29 — Khinchin
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Υπάρχει σταθερά \(K\) ώστε, για σχεδόν κάθε πραγματικό αριθμό \(x\) με συνεχές κλάσμα \([a_0;a_1,a_2,\dots]\), να ισχύει\[\lim_{n\to\infty}\sqrt[n]{a_1a_2\cdots a_n}=K\approx2{,}6854520010.\]«Σχεδόν κάθε» σημαίνει ότι οι εξαιρέσεις αποτελούν σύνολο μέτρου μηδέν.</div><div style="text-align: justify;">Η σταθερά δίνεται από το γινόμενο\[K=\prod_{r=1}^{\infty}\left(1+\frac1{r(r+2)}\right)^{\log_2 r}.\]</div><div style="text-align: justify;">Η «μηχανή» της εικόνας βρίσκει τους όρους \(a_n\): κρατά το ακέραιο μέρος \([x]\), αντιστρέφει ό,τι περισσεύει και ξαναρχίζει. Σταματά όταν δεν περισσεύει τίποτα. Για το \(\pi\) δίνει \([3;7,15,1,292,\dots]\).</div><div style="text-align: justify;">Στις εξαιρέσεις ανήκουν οι ρητοί, οι τετραγωνικές ρίζες όπως το \(\sqrt2\), ο χρυσός λόγος και ο αριθμός \(e\). Για το \(\pi\) ο γεωμετρικός μέσος των πρώτων 10.000 όρων μετά το \(a_0\) είναι περίπου 2,663, κοντά στο \(K\), αλλά δεν είναι γνωστή απόδειξη ότι το όριο είναι το \(K\).</div><div style="text-align: justify;">Ο Aleksandr Khinchin απέδειξε το θεώρημα το 1935.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/KhinchinCF/TotDKhinchin.pdf: «There is a constant K such that, for almost all real numbers x … the geometric means of the sets {a1, …, an} converge to K»; «Khinchin’s 1935 theorem»; «the rational numbers, for example, is excluded, as are surds, the golden ratio and the natural logarithm base e»; «K ≈ 2.6854520010»; for τ «still no proof is known». Wikipedia raw «Khinchin's constant»: product formula; «it has not been proven for any real number not specifically constructed for the purpose», π only empirically (a WebSearch for 2026 found nothing newer). Computed with mpmath: K = 2.68545200106530644530971483548; π = [3; 7, 15, 1, 292, …], geometric mean 2.683147 (100 terms), 2.662699 (1000), 2.663196 (10000); for e 2.9426 (100), 6.2699 (1000).

OLD:
```
alt="THEOREM OF THE DAY: Khinchin’s Continued Fraction Theorem"
```
NEW:
```
alt="Μηχανή που παράγει συνεχές κλάσμα: κρατά το ακέραιο μέρος του x και επιστρέφει στην είσοδο τον αντίστροφο του υπολοίπου"
```
Evidence: image th7i/29_00.jpg viewed; the title in the alt text is replaced by a description.

## 30 — Minkowski
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(B\) ένας \(n\times n\) πίνακας με πραγματικά στοιχεία και γραμμικά ανεξάρτητες στήλες, και\[L(B)=\{Bx:\ x\in\mathbb Z^n\}\]το πλέγμα που ορίζουν. Αν το \(S\subseteq\mathbb R^n\) είναι κυρτό, συμμετρικό ως προς το 0 (μαζί με το \(x\) περιέχει και το \(-x\)) και έχει όγκο μεγαλύτερο από\[2^n\,|\det(B)|,\]τότε περιέχει ένα μη μηδενικό σημείο του πλέγματος.</div><div style="text-align: justify;">Το πλέγμα της εικόνας παράγεται από τα διανύσματα \((1,1)\) και \((2,0)\). Αποτελείται από τα σημεία \((x,y)\) με ακέραιες συντεταγμένες και άρτιο άθροισμα \(x+y\). Εδώ \(|\det(B)|=2\), όσο το εμβαδόν του κόκκινου παραλληλογράμμου, άρα το θεώρημα ζητά εμβαδόν μεγαλύτερο από \(2^2\cdot2=8\). Το χωρίο \(S\) του σχήματος δεν πληροί καμία υπόθεση: δεν είναι κυρτό ούτε συμμετρικό, και το εμβαδόν του είναι κάτω από 3.</div><div style="text-align: justify;">Εφαρμόζεται όμως το θεώρημα του Blichfeldt (1914), από το οποίο αποδεικνύεται αυτό του Minkowski: αν ο όγκος του \(S\) ξεπερνά το \(|\det(B)|\), υπάρχουν δύο διαφορετικά σημεία του \(S\) που η διαφορά τους ανήκει στο πλέγμα. Η κάτω εικόνα δείχνει την ιδέα: κόβουμε το \(S\) κατά μήκος του πλέγματος και μεταφέρουμε τα κομμάτια, με μετατοπίσεις του πλέγματος, στο ίδιο παραλληλόγραμμο. Αφού δεν χωρούν, δύο επικαλύπτονται.</div><div style="text-align: justify;">Το θεώρημα του Minkowski είναι του 1889 και αποτελεί τη βάση της «γεωμετρίας των αριθμών».</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Minkowski/TotDMinkowski.pdf: statement; «all points (x, y) where x and y are integers summing to an even number … (1, 1) and (2, 0) … this volume is given as 2»; «the volume of S (≈ 2.8) fails to exceed 2² × det(B) = 8»; Blichfeldt’s theorem; «Minkowski’s 1889 theorem … Blichfeldt’s theorem dates from 1914». Wikipedia raw «Minkowski's theorem»: «volume … strictly greater than 2^n d(L)», «proved by Hermann Minkowski in 1889». Checked: |det((1,1),(2,0))| = 2; area of S from the outline read off the picture ≈ 2.5 (PDF 2.8), i.e. more than 2 and less than 3.

OLD:
```
alt="THEOREM OF THE DAY: Minkowski’s Convex Body Theorem"
```
NEW:
```
alt="Πλέγμα από παραλληλόγραμμα με ένα μη κυρτό χωρίο S και, από κάτω, το ίδιο χωρίο κομμένο σε πέντε χρωματιστά κομμάτια"
```
Evidence: image th7i/30_00.jpg viewed; the title in the alt text is replaced by a description.

## 31 — Nevanlinna
OLD:
```
Κάντε κλικ στην εικόνα.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(f\) και \(g\) δύο μη σταθερές μερόμορφες συναρτήσεις στο \(\mathbb C\). Αν για πέντε διαφορετικές τιμές \(a\) (επιτρέπεται και η \(a=\infty\)) οι εξισώσεις \(f(z)=a\) και \(g(z)=a\) έχουν ακριβώς τις ίδιες λύσεις, χωρίς να μετρά η πολλαπλότητα, τότε \(f=g\).</div><div style="text-align: justify;">Λέμε τότε ότι οι δύο συναρτήσεις <i>μοιράζονται</i> την τιμή \(a\). Οι τέσσερις τιμές δεν αρκούν: οι \(e^z\) και \(e^{-z}\) μοιράζονται τις\[0,\quad1,\quad-1,\quad\infty\]χωρίς να είναι ίσες. Τις τιμές 0 και \(\infty\) δεν τις παίρνει καμία από τις δύο.</div><div style="text-align: justify;">Αριστερά στην εικόνα είναι οι γραφικές παραστάσεις των \(e^x\) και \(e^{-x}\) στους πραγματικούς, μετατοπισμένες κατά 0, 1 και 2 προς τα κάτω. Οι δύο μεσαίες καμπύλες (\(a=1\)) μηδενίζονται στο ίδιο σημείο, \(x=0\), ενώ οι δύο κάτω (\(a=2\)) σε διαφορετικά, \(x=\ln2\) και \(x=-\ln2\).</div><div style="text-align: justify;">Στους πραγματικούς οι \(e^x\) και \(e^{-x}\) μοιράζονται και κάθε αρνητική τιμή, αφού δεν την παίρνουν ποτέ. Στους μιγαδικούς αυτό αλλάζει, όπως δείχνουν δεξιά οι επιφάνειες των πραγματικών μερών για \(a=-2\). Για \(z=\ln2+i\pi\) είναι\[e^z=-2,\qquad e^{-z}=-\tfrac12,\]άρα η τιμή \(-2\) δεν είναι κοινή.</div><div style="text-align: justify;">Το αποτέλεσμα είναι του Φινλανδού μαθηματικού Rolf Nevanlinna (1926).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Nevanlinna5/TotDNevanlinna5.pdf: «If f and g are meromorphic functions of one complex variable and f and g have the same inverse images (ignoring multiplicities) on five distinct values then they are identically equal»; «e^z and e^−z share four values: 0, 1, −1 and, in a technical sense, ∞. So the ‘five’ … cannot be reduced to a ‘four’»; «This 1926 result of the Finnish mathematician Rolf Nevanlinna». The PDF omits the hypothesis «non-constant», which is needed (the constants 1 and 2 have the same, empty, inverse images on 3, 4, 5, 6, 7): arXiv 2308.16520, abstract: «two non-constant meromorphic functions on C are identical if they share five distinct values ignoring multiplicities in the extended plane». Computed: exp(ln2+iπ) = −2, exp(−(ln2+iπ)) = −0.5; e^z = ±1 and e^−z = ±1 have the same solutions (z = 2πik, z = πi+2πik).

OLD:
```
alt="THEOREM OF THE DAY: Nevanlinna’s Five-Value Theorem"
```
NEW:
```
alt="Γραφικές παραστάσεις των e^x και e^(−x), μετατοπισμένων κατά 1 και 2, και επιφάνειες των πραγματικών μερών των e^z+2 και e^(−z)+2"
```
Evidence: image th7i/31_00.jpg viewed; the title in the alt text is replaced by a description.

## TITLE 16: Εικασία van der Waerden: Η ελάχιστη περμανέντα διπλά στοχαστικού πίνακα είναι n!/nⁿ
## TITLE 17: Θεώρημα Dilworth: Μέγιστη αντιαλυσίδα και ελάχιστο πλήθος αλυσίδων σε μερική διάταξη
## TITLE 18: Άρτιοι τέλειοι αριθμοί: Το θεώρημα Ευκλείδη–Euler και οι ιδιότητες των 6, 28, 496
## TITLE 19: Θεώρημα Gauss (της απόκλισης): Η ροή από μια κλειστή επιφάνεια ως τριπλό ολοκλήρωμα
## TITLE 20: Τύπος του Cayley: Πόσα δέντρα υπάρχουν με n αριθμημένες κορυφές;
## TITLE 21: Αρχιμήδεια πολύτοπα στις 4 διαστάσεις: Η ταξινόμησή τους και το 24-κύτταρο
## TITLE 22: Εικασία του Sendov: Κοντά σε κάθε ρίζα πολυωνύμου υπάρχει και ρίζα της παραγώγου
## TITLE 23: Λήμμα Sperner με φορά: Δεξιόστροφα και αριστερόστροφα τρίχρωμα τρίγωνα διαφέρουν κατά 1
## TITLE 24: Θεώρημα Bregman: Ένα άνω φράγμα για την περμανέντα πίνακα με 0 και 1
## TITLE 25: Θεώρημα McIver–Neumann: Ομάδες μεταθέσεων n στοιχείων με το πολύ n/2 γεννήτορες
## TITLE 26: Θεώρημα Skolem–Noether: Κάθε αυτομορφισμός της άλγεβρας πινάκων Mₙ(K) είναι συζυγία
## TITLE 27: Θεώρημα Albert–Brauer–Hasse–Noether: Κυκλικές άλγεβρες πάνω από σώματα αριθμών
## TITLE 28: Λήμμα του Jordan: Πότε μηδενίζεται το ολοκλήρωμα στο μεγάλο ημικύκλιο (απόδειξη)
## TITLE 29: Θεώρημα Khinchin για τα συνεχή κλάσματα: Η κοινή σταθερά σχεδόν όλων των αριθμών
## TITLE 30: Θεώρημα Minkowski: Συμμετρικό κυρτό σώμα με μεγάλο όγκο περιέχει σημείο του πλέγματος
## TITLE 31: Θεώρημα Nevanlinna: Δύο μερόμορφες συναρτήσεις με πέντε κοινές τιμές ταυτίζονται

## UNVERIFIED
None.

## NOTES
- All 14 TOTD PDFs of this group were fetched once with WebFetch and are alive; the YouTube video of #28 is alive (oembed). No dead links, no drafts, no duplicates.
- #27: in the picture (and in today's PDF) the point α is drawn at about 1.83 instead of 2cos(2π/7) = 1.247; the text says so. The rest of the picture is right.
- #31: the hypothesis «non-constant», missing in the PDF, was added.
- #22: status as of December 2026: AI-generated proof by L. Mazur (5 Aug 2026), checked in Lean, digested by T. Tao (12 Aug 2026). The text says exactly this. Further 2026 preprints exist.
- #18: other posts on the same theorem: 3382395432972371472 (th2 #44, longer article) and 7358902837114760853 (bare list of perfect numbers); different content, keep all.
- #19: same theorem as part 3 of 4724562669096533938 (th5 #16, Green–Stokes–Gauss), different picture and example, keep both.
- #20: 2519812946080998688 is a longer article on Cayley's formula; the TOTD sheet has its own picture, keep both.
- #23: 7012459880032073114 (th1 #5) and 5180436213859426872, 952290161970579395 treat Sperner's lemma; this sheet gives the oriented version |T_C − T_A| = 1, keep.
- #30: 2179484032709274626, 9144248257221352541, 5911682726547785611 treat Minkowski's theorem; this sheet has its own picture (Blichfeldt), keep.
- #16 is about permanents, th9 post 6518855237538379944 is a video on van der Waerden's (other) theorem: not a duplicate.

## DESC
- 16: Το θεώρημα για την ελάχιστη περμανέντα των διπλά στοχαστικών πινάκων, με παράδειγμα δύο συστήματα τριών υπολογιστών αεροπλάνου.
- 17: Το θεώρημα του Dilworth για αλυσίδες και αντιαλυσίδες, με παράδειγμα δύο διαγράμματα Hasse διαιρετών.
- 18: Πότε ένας άρτιος αριθμός είναι τέλειος και ποιες ιδιότητες των τέλειων αριθμών δείχνει η εικόνα: αντίστροφοι διαιρετών, κύβοι, άθροισμα ψηφίων.
- 19: Το θεώρημα της απόκλισης του Gauss στα ελληνικά, με τις υποθέσεις του, τη φυσική του σημασία και έλεγχο σε έναν μοναδιαίο κύβο.
- 20: Ο τύπος του Cayley για το πλήθος των αριθμημένων δέντρων, με παράδειγμα δύο δέντρα μέσα στο πλήρες γράφημα με 7 κορυφές.
- 21: Ποια είναι τα αρχιμήδεια πολύτοπα στις τέσσερις διαστάσεις και πώς το 24-κύτταρο έχει τομή ένα κόλουρο οκτάεδρο.
- 22: Τι λέει η εικασία του Sendov για τις ρίζες ενός πολυωνύμου και της παραγώγου του, τι δείχνει η εικόνα και σε ποιο σημείο βρίσκεται η απόδειξη.
- 23: Η ισχυρή μορφή του λήμματος του Sperner, που μετρά τα τρίχρωμα τρίγωνα και με τη φορά τους, και έλεγχος στο σχήμα της εικόνας.
- 24: Το άνω φράγμα του Bregman για την περμανέντα πίνακα με στοιχεία 0 και 1, με εφαρμογή στις δυνατές κατατάξεις έξι αλόγων.
- 25: Πόσοι γεννήτορες αρκούν για μια ομάδα μεταθέσεων n στοιχείων, γιατί εξαιρείται το n = 3 και τι δείχνουν οι πίνακες της εικόνας.
- 26: Το θεώρημα Skolem–Noether για ομομορφισμούς κεντρικών απλών αλγεβρών, με έλεγχο στους 16 πίνακες 2×2 με στοιχεία 0 και 1.
- 27: Κάθε διαιρετική άλγεβρα πάνω από σώμα αριθμών είναι κυκλική: τι σημαίνει αυτό και το παράδειγμα του Dickson με τις έβδομες ρίζες της μονάδας.
- 28: Το λήμμα του Jordan για ολοκληρώματα σε ημικύκλιο του μιγαδικού επιπέδου, με σύντομη απόδειξη και ένα γνωστό παράδειγμα.
- 29: Ο γεωμετρικός μέσος των όρων του συνεχούς κλάσματος σχεδόν κάθε πραγματικού αριθμού και η σταθερά του Khinchin, με αριθμητικό έλεγχο για το π και το e.
- 30: Το θεώρημα του Minkowski για κυρτά σώματα και πλέγματα, με το πλέγμα της εικόνας και τη βασική ιδέα της απόδειξης (Blichfeldt).
- 31: Το θεώρημα των πέντε τιμών του Nevanlinna και γιατί οι συναρτήσεις e^z και e^(−z) δείχνουν ότι τέσσερις τιμές δεν αρκούν.
