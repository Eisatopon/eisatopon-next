# th6 group B — posts 17–33

## 17 — Lindemann–Weierstrass
OLD:
```
<div style="text-align: justify;"><b>Theorem</b></div><div style="text-align: justify;">If $α_1, . . . , α_n, n ≥ 1$, are algebraic numbers which are linearly independent over $Q$, then $e^{α_1}, . . . , e^{α_n}$ are algebraically independent; that is, any rational polynomial $P(z_1, . . . ,z_n)$, having algebraic coefficients, for which $P(e^{α_1}, . . . , e^{α_n}) = 0$, must be identically zero.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(\alpha_1,\ldots,\alpha_n\), με \(n\ge 1\), αλγεβρικοί αριθμοί, γραμμικά ανεξάρτητοι πάνω από το \(\mathbb{Q}\). Τότε οι αριθμοί \(e^{\alpha_1},\ldots,e^{\alpha_n}\) είναι αλγεβρικά ανεξάρτητοι: αν ένα πολυώνυμο \(P(z_1,\ldots,z_n)\) με αλγεβρικούς συντελεστές ικανοποιεί την\[P(e^{\alpha_1},\ldots,e^{\alpha_n})=0,\]τότε το \(P\) είναι ταυτοτικά μηδέν.</div>
```
Evidence: PDF https://www.theoremoftheday.org/Algebra/Transcendence/TotDTranscendence.pdf: «If α1, . . . , αn, n ≥ 1, are algebraic numbers which are linearly independent over Q, then e^α1, . . . , e^αn are algebraically independent; that is, any rational polynomial P … having algebraic coefficients, for which P(…) = 0, must be identically zero.» Same statement in Wikipedia raw wikitext «Lindemann–Weierstrass theorem».

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Μια συνέπεια: αν ο \(\alpha\ne 0\) είναι αλγεβρικός, τότε ο \(\cos\alpha\) είναι υπερβατικός. Άρα και η μοναδική πραγματική λύση της εξίσωσης \(\cos x=x\), ο αριθμός\[D\approx 0{,}7390851332,\]είναι υπερβατικός: αν ήταν αλγεβρικός, ο \(\cos D=D\) θα έπρεπε να είναι υπερβατικός.</div><div style="text-align: justify;">Η εικόνα δείχνει ότι ο \(D\) λειτουργεί σαν μαγνήτης. Ξεκινάμε από τα 100 ζεύγη \(\left(x,\,1-\frac{x}{100}\right)\), για \(x=1,2,\ldots,100\), και παίρνουμε ξανά και ξανά το συνημίτονο και των δύο αριθμών. Οι έγχρωμες διαδρομές καταλήγουν όλες στο ίδιο σημείο, το \((D,D)\).</div><div style="text-align: justify;">Ο Ferdinand von Lindemann απέδειξε το 1882 ότι ο π είναι υπερβατικός και ο Karl Weierstrass απέδειξε το γενικότερο θεώρημα το 1885.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF as above: «when nonzero α is algebraic, cos(α) is not»; «the unique real number solution D to the equation cos(x) = x is also transcendental»; «D (≈ 0.7390851332)»; «iterating the cosine for each of the pair of numbers (x, 1 − x/100) for x = 1, . . . , 100»; «Lindemann proved in 1882 … proved by Karl Weierstrass in 1885». Computed: root of cos x = x is 0.73908513321516…; after 60 iterations all 100 pairs are within 5·10⁻¹¹ of (D,D).

OLD:
```
alt="THEOREM OF THE DAY: The Lindemann-Weierstrass Theorem"
```
NEW:
```
alt="Πολύχρωμες τεθλασμένες γραμμές που συγκλίνουν όλες στο ίδιο σημείο, από διαδοχικές εφαρμογές του συνημιτόνου"
```
Evidence: image th6i/17_00.jpg viewed; the English title in the alt text is replaced by a description.

## 18 — Τετραγωνική αντιστροφή
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Έστω \(p\) περιττός πρώτος και \(a\) ακέραιος που δεν διαιρείται με τον \(p\). Το σύμβολο του Legendre \(\left(\frac{a}{p}\right)\) ισούται με \(1\), αν η \(x^2\equiv a\pmod p\) έχει ακέραια λύση, και με \(-1\), αν δεν έχει.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Για δύο διαφορετικούς περιττούς πρώτους \(p,q\) ισχύει\[\left(\frac pq\right)=\left(\frac qp\right),\]εκτός αν \(p\equiv q\equiv 3\pmod 4\), οπότε\[\left(\frac pq\right)=-\left(\frac qp\right).\]</div><div style="text-align: justify;">Η εικόνα δείχνει μέρος του υπολογισμού του \(\left(\frac{12007}{49499}\right)\). Σε κάθε βήμα αντιστρέφουμε το σύμβολο ή αντικαθιστούμε τον επάνω αριθμό με το υπόλοιπό του, π.χ. \(12007=8\cdot 1471+239\). Τα πρόσημα που φαίνονται είναι τα συνολικά ως εκείνο το βήμα. Στο τέλος μένει\[-\left(\frac 23\right)=-(-1)=+1,\]άρα η \(x^2\equiv 12007\pmod{49499}\) έχει λύσεις. Είναι οι \(x\equiv 16419\) και \(x\equiv 33080\).</div><div style="text-align: justify;">Ο Legendre διατύπωσε πλήρως τον νόμο το 1785, χωρίς σωστή απόδειξη. Την πρώτη σωστή απόδειξη έδωσε ο Gauss το 1796.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/QuadraticReciprocity/TotDReciprocity.pdf: definition and two cases (p ≡ 1 or q ≡ 1; p ≡ q ≡ 3 mod 4); «x2 ≡ 12007 (mod 49499) is solved by x = 16419 and x = 33080»; «Legendre … in 1785 and deserves credit for its first full statement … He gave an incorrect proof»; «Gauss, giving the first correct proof in 1796». Computed: 16419² mod 49499 = 33080² mod 49499 = 12007; 12007 = 8·1471+239, 1471 = 6·239+37, 239 = 6·37+17, 37 = 2·17+3, 17 = 5·3+2; all signs of the picture correct; law checked for all odd primes < 200. Wikipedia raw wikitext «Quadratic reciprocity»: diary entry of 8 April 1796.

OLD:
```
alt="THEOREM OF THE DAY: Gauss’s Law of Quadratic Reciprocity"
```
NEW:
```
alt="Διαδοχικές αντιστροφές συμβόλων Legendre που καταλήγουν στο +1, δίπλα σε προσωπογραφία του Gauss"
```
Evidence: image th6i/18_00.jpg viewed; the English title in the alt text is replaced by a description.

## 19 — Christmas stocking (μόνο αν τελικά κρατηθεί, βλ. DUP)
OLD:
```
</div>
</article>
```
NEW:
```
</div>
<div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε ακέραιο \(n\ge 0\) και κάθε θετικό ακέραιο \(k\) ισχύει\[\sum_{i=0}^{k-1}\binom{n+i}{i}=\binom{n+k}{k-1}.\]</div><div style="text-align: justify;">Για \(n=2\) και \(k=5\) το άθροισμα είναι \(1+3+6+10+15=35=\binom74\). Στο τρίγωνο του Pascal οι προσθετέοι βρίσκονται σε μια διαγώνιο και το άθροισμα ένα βήμα πιο κάτω, στην άλλη κατεύθυνση. Το σχήμα θυμίζει χριστουγεννιάτικη κάλτσα ή μπαστούνι του χόκεϊ, και από εκεί βγήκαν τα δύο ονόματα της ταυτότητας.</div></article>
```
Evidence: image: Σ_{i=0}^{k−1} C(n+i,i) = C(k+n,k−1), n ≥ 0, k ≥ 1. Computed: true for all n < 12, k < 12; n=2, k=5: [1,3,6,10,15], sum 35 = C(7,4). Names: Wikipedia raw wikitext «Hockey-stick identity»: «hockey-stick identity, Christmas stocking identity … The name stems from the graphical representation of the identity on Pascal's triangle».

OLD:
```
alt="Christmas Stocking Theorem"
```
NEW:
```
alt="Η ταυτότητα της χριστουγεννιάτικης κάλτσας για διωνυμικούς συντελεστές, πάνω σε χριστουγεννιάτικο φόντο"
```
Evidence: image th6i/19_00.jpg viewed; the English title in the alt text is replaced by a description.

## 20 — Τρίτο θεώρημα ισομορφισμών
OLD:
```
Click on the image.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(K\) και \(N\) κανονικές υποομάδες μιας ομάδας \(G\), με \(K\subseteq N\). Τότε η \(K\) είναι κανονική υποομάδα της \(N\) και\[(G/K)\,/\,(N/K)\;\cong\;G/N.\]Ο ισομορφισμός στέλνει το σύμπλοκο \(gK\cdot(N/K)\) στο \(gN\).</div><div style="text-align: justify;">Στο παράδειγμα η \(G\) είναι η ομάδα Frobenius \(F_{20}\): οι 20 απεικονίσεις \(x\mapsto ax+b\pmod 5\) με \(a=1,\ldots,4\) και \(b=0,\ldots,4\). Η εικόνα δείχνει τις δέκα από αυτές, με \(a=1\) αριστερά και \(a=2\) δεξιά, με ένα χρώμα για κάθε \(b\).</div><div style="text-align: justify;">Η \(K\) αποτελείται από τις 5 απεικονίσεις με \(a=1\) και η \(N\) από τις 10 με \(a=1\) ή \(a=4\). Η \(G/K\) έχει \(20/5=4\) στοιχεία και η \(N/K\) έχει \(10/5=2\). Άρα το πρώτο μέλος έχει \(4/2=2\) στοιχεία, όσα και η \(G/N\), αφού \(20/10=2\).</div><div style="text-align: justify;">Στη γενικότερη μορφή του το θεώρημα οφείλεται στην Emmy Noether (1927).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/ThirdIsomorphism/TotDIsomorphism3.pdf: «Suppose that K and N are normal subgroups of group G and that K is a subgroup of N. Then K is normal in N, and there is an isomorphism from (G/K)/(N/K) to G/N defined by gK · (N/K) ↦ gN»; F20, N = {a = 1, 4}, K = {a = 1}; «due in its most general form to Emmy Noether in 1927». Computed: both N (10 maps) and K (5 maps) are closed and normal in F20; indices 2 and 4. Wikipedia raw wikitext «Isomorphism theorems»: Noether, Mathematische Annalen 1927.

OLD:
```
alt="THEOREM OF THE DAY: The Third Isomorphism Theorem"
```
NEW:
```
alt="Δύο διαγράμματα με έγχρωμες ευθείες: οι απεικονίσεις x+b και 2x+b modulo 5 για b από 0 έως 4"
```
Evidence: image th6i/20_00.jpg viewed; the English title in the alt text is replaced by a description.

## 21 — Αρχιμήδης, σφαίρα και κύλινδρος
OLD:
```
<div style="text-align: justify;">Click on image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(S\) η μοναδιαία σφαίρα \(x^2+y^2+z^2=1\) και \(S\,'\) ο κύλινδρος \(x^2+y^2=1\) που την περιβάλλει. Η απεικόνιση\[f(x,y,z)=\left(\frac{x}{\sqrt{x^2+y^2}},\ \frac{y}{\sqrt{x^2+y^2}},\ z\right)\]στέλνει κάθε σημείο της σφαίρας, εκτός από τους δύο πόλους \((0,0,\pm1)\), οριζόντια στο πλησιέστερο σημείο του κυλίνδρου με το ίδιο ύψος. Η \(f\) διατηρεί τα εμβαδά και είναι αμφιδιαφόριση, δηλαδή διαφορίσιμη με διαφορίσιμη αντίστροφη, στο τμήμα του κυλίνδρου με \(|z|\lt 1\).</div><div style="text-align: justify;">Αριστερά στην εικόνα ένα μικρό κομμάτι της σφαίρας προβάλλεται στον κύλινδρο. Δεξιά φαίνονται οι συντεταγμένες του σημείου \(P\): το γεωγραφικό πλάτος \(\theta\) και το γεωγραφικό μήκος \(\varphi\).</div><div style="text-align: justify;">Ολόκληρη η σφαίρα έχει έτσι εμβαδόν όσο ο κύλινδρος ύψους 2:\[2\pi\cdot 2=4\pi.\]Επίσης, μια ζώνη της σφαίρας με ύψος \(h\) έχει εμβαδόν \(2\pi h\), σε όποιο ύψος κι αν βρίσκεται.</div><div style="text-align: justify;">Τα αποτελέσματα του Αρχιμήδη για την επιφάνεια της σφαίρας χρονολογούνται γύρω στο 225 π.Χ.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Archimedes/TotDArchimedes.pdf: map f from S \ {(0,0,1),(0,0,−1)}, «Then f is an equiareal diffeomorphism»; «area is equal to height × cylinder circumference = 2τ (τ = 2π)»; «θ measures latitude; ϕ measures longitude»; «c. 225BC». Computed with sympy: EG − F² = cos²θ for both surfaces, so areas are preserved. (The image of f is the part |z| < 1 of the cylinder; the sheet writes the whole S′.) Wikipedia raw wikitext «On the Sphere and Cylinder»: «c. 225 BCE».

OLD:
```
alt="THEOREM OF THE DAY: Archimedes’ Equiareal Map Theorem"
```
NEW:
```
alt="Σφαίρα μέσα σε κύλινδρο: ένα κομμάτι της προβάλλεται οριζόντια στον κύλινδρο· δεξιά οι γωνίες θ και φ ενός σημείου"
```
Evidence: image th6i/21_00.jpg viewed; the English title in the alt text is replaced by a description.

## 22 — Παραβολή και κύκλος του Lambert
OLD:
```
<div style="text-align: justify;">Το θεώρημα της παραβολής του Lambert: ο περιγεγραμμένος κύκλος ενός τριγώνου που σχηματίζεται από τρεις εφαπτόμενες σε μια παραβολή διέρχεται από την εστία της.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα (Lambert).</b> Αν τρεις εφαπτόμενες μιας παραβολής σχηματίζουν τρίγωνο, ο περιγεγραμμένος κύκλος του τριγώνου διέρχεται από την εστία της παραβολής.</div><div style="text-align: justify;">Στην κινούμενη εικόνα η παραβολή είναι μπλε, οι τρεις εφαπτόμενες πράσινες και ο περιγεγραμμένος κύκλος κίτρινος. Όσο κι αν μετακινούνται τα σημεία επαφής, ο κύκλος περνά πάντα από το μπλε σημείο, την εστία.</div><div style="text-align: justify;"><b>Γιατί ισχύει.</b> Παίρνουμε την παραβολή \(y=\frac{x^2}{4}\), με εστία \(F(0,1)\). Η εφαπτομένη στο σημείο με \(x=2a\) είναι η \(y=ax-a^2\), και το ίχνος της καθέτου από το \(F\) σε αυτήν είναι το \((a,0)\). Άρα τα ίχνη των καθέτων από το \(F\) στις τρεις πλευρές του τριγώνου βρίσκονται όλα στην ευθεία \(y=0\). Από το αντίστροφο του θεωρήματος του Simson, το \(F\) ανήκει στον περιγεγραμμένο κύκλο.</div>
```
Evidence: Wikipedia raw wikitext «Parabola», section «Lambert's theorem»: «Let three tangents to a parabola form a triangle. Then Lambert's theorem states that the focus of the parabola lies on the circumcircle of the triangle.» Computed with sympy: for y = x²/4 the tangents at x = 2a, 2b meet at (a+b, ab); the 4×4 concyclicity determinant of the three vertices and (0,1) is identically 0. Foot (a,0): (0,1)−(a,0) is perpendicular to (1,a). GIF: 199 frames, 9 sampled evenly, the circle passes through the focus in all.

OLD:
```
alt="Παραβολή του Lambert"
```
NEW:
```
alt="Μπλε παραβολή με τρεις πράσινες εφαπτόμενες· ο κίτρινος περιγεγραμμένος κύκλος του τριγώνου τους περνά από την εστία"
```
Evidence: image viewed.

## 23 — Haken
OLD:
```
<div style="text-align: justify;">Click on image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Υπάρχει αλγόριθμος που αποφασίζει, για κάθε κόμβο που δίνεται με ένα διάγραμμά του, αν είναι ισοδύναμος με τον τετριμμένο κόμβο, δηλαδή αν ξεμπλέκεται σε έναν απλό κλειστό βρόχο χωρίς να κόψουμε το νήμα.</div><div style="text-align: justify;">Η εικόνα δείχνει τμήμα ενός κόμβου του Morwen Thistlethwaite. Στην πραγματικότητα ξεμπλέκεται, αλλά αυτό δύσκολα φαίνεται με το μάτι. Οι κινήσεις Reidemeister μπορούν να τον απλοποιήσουν, όμως στην πορεία οι διασταυρώσεις μπορεί να αυξηθούν πολύ πριν αρχίσουν να λιγοστεύουν. Δεν είναι λοιπόν προφανές πότε πρέπει να σταματήσουμε την προσπάθεια.</div><div style="text-align: justify;">Όπως γράφει η εικόνα, ο Hellmuth Kneser επινόησε τη θεωρία των κανονικών επιφανειών τη δεκαετία του 1920. Ο Wolfgang Haken έδειξε το 1961 ότι η θεωρία αυτή δίνει αλγόριθμο και για τον τετριμμένο κόμβο. Η εργασία του είχε 130 σελίδες. Αργότερα βρέθηκαν και άλλοι αλγόριθμοι, μεταξύ άλλων από την Joan Birman και τον Michael Hirsch.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Topology/Haken/TotDHaken.pdf: «It is decidable whether a given knot, represented by a knot diagram, is equivalent to the unknot»; «a knot devised by Morwen Thistlethwaite»; Reidemeister moves «may greatly increase the number of crossings before reducing this number to zero»; «Wolfgang Haken showed in 1961 …»; «Haken’s paper was 130 pages long»; Birman and Hirsch. Wikipedia raw wikitext «Unknotting problem»: «Haken originally used this algorithm to show that unknotting is decidable»; paper dated 1961.

OLD:
```
alt="THEOREM OF THE DAY: Haken’s Unknot Theorem"
```
NEW:
```
alt="Τμήμα μπλεγμένου κόμβου από μωβ σωλήνα, με αγγλικό κείμενο για την εργασία του Haken ανάμεσα στις καμπύλες"
```
Evidence: image th6i/23_00.jpg viewed; the English title in the alt text is replaced by a description.

## 24 — Entscheidungsproblem
OLD:
```
https://x.com/StA_Maths_Stats/status/1805515123047403988/photo/1
```
NEW:
```
https://www.theoremoftheday.org/LogicAndComputerScience/Entscheidungsproblem/TotDEntscheidungsproblem.pdf
```
Evidence: The link led to a tweet on x.com. The list page https://www.theoremoftheday.org/Theorems.html links the sheet LogicAndComputerScience/Entscheidungsproblem/TotDEntscheidungsproblem.pdf; fetched, it opens (PDF, 136 KB) and its title is «The Insolvability of the Entscheidungsproblem».

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Κανένα συνεπές σύστημα αξιωμάτων \(S\) που περιλαμβάνει την αριθμητική δεν επιδέχεται αλγόριθμο ο οποίος να αποφασίζει, για κάθε πρόταση του \(S\), αν αποδεικνύεται από τα αξιώματα.</div><div style="text-align: justify;">Η εικόνα δείχνει το επιχείρημα. Ας υποθέσουμε ότι μια μηχανή \(H\) αποφασίζει πάντα αν μια άλλη σταματά: \(H(i,j)=1\), αν η μηχανή με αριθμό \(i\) σταματά με είσοδο \(j\), και \(H(i,j)=0\), αν όχι.</div><div style="text-align: justify;">Κλείνουμε την \(H\) μέσα σε μια μεγαλύτερη μηχανή με αριθμό \(m\). Αυτή δίνει την είσοδό της \(x\) και στις δύο θέσεις της \(H\). Αν το αποτέλεσμα είναι 1 (βέλος Y), ξαναρχίζει από την αρχή και δεν σταματά ποτέ. Αν είναι 0 (βέλος N), σταματά.</div><div style="text-align: justify;">Με είσοδο τον δικό της αριθμό \(m\), η μηχανή σταματά ακριβώς όταν η \(H\) λέει ότι δεν σταματά. Άτοπο, άρα τέτοια \(H\) δεν υπάρχει. Επειδή ερωτήσεις τερματισμού μεταφράζονται σε προτάσεις του \(S\), δεν υπάρχει ούτε ο ζητούμενος αλγόριθμος.</div><div style="text-align: justify;">Το πρόβλημα έθεσαν οι David Hilbert και Wilhelm Ackermann το 1928. Αρνητική απάντηση έδωσαν το 1936, ανεξάρτητα, ο Alonzo Church και ο Alan Turing.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF (address above): «No adequate axiomatisation S of mathematics can provide an algorithm which tests statements in S for provability from the axioms of S»; «S is adequate if it captures arithmetic»; description of H, S and the loop; «posed by David Hilbert and Wilhelm Ackermann in 1928. In 1936, independently, Alonzo Church and Alan Turing gave negative solutions». «Συνεπές» is added because an inconsistent system proves everything and is trivially decidable; Wikipedia raw wikitext «Robinson arithmetic»: the fragment Q is «essentially undecidable» (no consistent decidable extension). Dates also in Wikipedia raw wikitext «Entscheidungsproblem».

OLD:
```
alt="THEOREM OF THE DAY: The Insolvability of the Entscheidungsproblem"
```
NEW:
```
alt="Μηχανή H μέσα σε μεγαλύτερη μηχανή m: αν η έξοδος είναι 1 η είσοδος ξαναγυρίζει στην αρχή, αλλιώς η μηχανή σταματά"
```
Evidence: image th6i/24_00.jpg viewed; the English title in the alt text is replaced by a description.

## 25 — Ramsey
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε ζεύγος θετικών ακεραίων \(s,t\) υπάρχει αριθμός \(R(s,t)\) τέτοιος ώστε κάθε γράφημα με τουλάχιστον \(R(s,t)\) κορυφές να περιέχει \(s\) κορυφές που ανά δύο δεν συνδέονται ή \(t\) κορυφές που ανά δύο συνδέονται. Μάλιστα\[R(s+1,t+1)\le\binom{s+t}{s}.\]</div><div style="text-align: justify;">Για παράδειγμα \(R(3,3)=6\): σε κάθε παρέα έξι ατόμων υπάρχουν τρία που γνωρίζονται όλα μεταξύ τους ή τρία που είναι όλα άγνωστα μεταξύ τους. Με πέντε άτομα αυτό δεν ισχύει πάντα.</div><div style="text-align: justify;">Είναι γνωστό και ότι \(R(4,4)=18\), αλλά για το \(R(5,5)\) ξέρουμε μόνο ότι\[43\le R(5,5)\le 46.\]Στην εικόνα το συννεφάκι λέει ότι ο υπολογισμός ίσως μόλις που γίνεται, αν ενώσουν τις δυνάμεις τους όλα τα «μη τετριμμένα όντα» της Γης. Σύμφωνα με τις σημειώσεις δίπλα, «μη τετριμμένο ον» σημαίνει μαθηματικός.</div><div style="text-align: justify;">Το θεώρημα του Frank Plumpton Ramsey δημοσιεύτηκε το 1930, τη χρονιά που πέθανε, σε ηλικία 26 ετών. Η μορφή που δίνουμε εδώ οφείλεται στους Paul Erdős και George Szekeres.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Ramsey/TotDRamsey.pdf: statement with R(s+1,t+1) ≤ C(s+t,s); «for n =1, 2, 3, 4, the values of R(n) are 1, 2, 6 and 18»; «43 ≤ R(5) ≤ 46»; «died … at the age of 26»; «published in 1930, the year of his death»; «due to Paul Erdős and George Szekeres». Computed: every 2-colouring of K6 has a one-coloured triangle, K5 has a colouring without one; bound C(4,2) = 6. Bounds of R(5,5): Wikipedia raw wikitext «Ramsey's theorem» (43 Exoo 1989, 46 Angeltveit–McKay 2024) and https://arxiv.org/abs/2409.15709 «R(5,5) ≤ 46»; a search in December 2026 found nothing newer.

OLD:
```
alt="THEOREM OF THE DAY: Ramsey’s Theorem"
```
NEW:
```
alt="Μαθηματικός μπροστά σε πίνακα με συννεφάκι σκέψης και δίπλα σημειώσεις με τους ορισμούς των αριθμών Ramsey"
```
Evidence: image th6i/25_00.jpg viewed; the English title in the alt text is replaced by a description.

## 26 — McMullin
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(p(x)\) πολυώνυμο τετάρτου βαθμού, που η γραφική του παράσταση έχει δύο διαφορετικά σημεία καμπής, τα \(A\) και \(B\). Η ευθεία \(AB\) τέμνει την καμπύλη σε άλλα δύο σημεία, τα \(P\) και \(Q\). Αν οι τετμημένες των \(P,A,B,Q\) είναι \(p\lt a\lt b\lt q\), τότε\[p=\varphi a-\frac{b}{\varphi},\qquad q=\varphi b-\frac{a}{\varphi},\]όπου \(\varphi=\frac{1+\sqrt5}{2}\) είναι ο χρυσός λόγος.</div><div style="text-align: justify;">Επομένως \(a-p=q-b\) και\[\frac{b-a}{a-p}=\frac{b-a}{q-b}=\varphi.\]</div><div style="text-align: justify;">Η μπλε καμπύλη κάτω στην εικόνα είναι η\[y=x^4+66x^3-2904x^2+x+1.\]Έχει σημεία καμπής στα \(a=-44\) και \(b=11\), και η πράσινη ευθεία την ξανατέμνει στα \(p\approx-77{,}99\) και \(q\approx 44{,}99\). Οι αποστάσεις είναι περίπου 34, 55 και 34. Οι 34 και 55 είναι διαδοχικοί αριθμοί Fibonacci, όπως και οι πλευρές των τετραγώνων του σχήματος.</div><div style="text-align: justify;">Την ιδιότητα ανακάλυψε το 2004 ο Lin McMullin, καθηγητής λυκείου στις ΗΠΑ.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/McMullin/TotDMcMullin.pdf: statement; «y = x4 +66x3 −2904x2 +x+1: it has points of inflection at x = −44 and x = 11, and the straight line joining them intersects the curve again at x ≈ −78»; «discovered in 2004 by US high school teacher Lin McMullin». Computed: p″ = 0 at −44 and 11; other intersections −77.991869 and 44.991869, equal to φa − b/φ and φb − a/φ; for the general quartic with p″ = 12k(x−a)(x−b) both formulas are verified symbolically (difference 0).

OLD:
```
alt="THEOREM OF THE DAY: Lin McMullin’s Theorem"
```
NEW:
```
alt="Καμπύλη τετάρτου βαθμού με ευθεία από τα δύο σημεία καμπής της και τετράγωνα με πλευρές 55, 34, 21, 13, 8, 5"
```
Evidence: image th6i/26_00.jpg viewed; the English title in the alt text is replaced by a description.

## 27 — Melody Chan
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(n\) θετικός ακέραιος και \(F\) σώμα, άπειρο ή πεπερασμένο με περισσότερα από \(n+1\) στοιχεία. Τότε μπορούμε να χρωματίσουμε τα διανύσματα του \(F^n\) πράσινα ή μπλε έτσι ώστε, για κάθε αντιστρέψιμο \(n\times n\) πίνακα \(B\) με στοιχεία από το \(F\), εκτός από τον μοναδιαίο, να υπάρχει πράσινο διάνυσμα \(v\) με \(Bv\) μπλε.</div><div style="text-align: justify;">Η εικόνα το παρουσιάζει σαν κουλοχέρη με \(n=4\) σύμβολα. Τα σύμβολα γίνονται αριθμοί modulo 7 και μπαίνουν σε τέσσερις εξισώσεις, δηλαδή σε έναν πίνακα \(B\). Εδώ οι τιμές \((w,x,y,z)=(1,2,3,4)\) δίνουν τα αθροίσματα 28, 42, 21, 20, δηλαδή \((0,0,0,6)\) modulo 7.</div><div style="text-align: justify;">Τα μπλε διανύσματα είναι αυτά που κερδίζουν. Μπορούν να επιλεγούν μόλις δέκα, και το θεώρημα εγγυάται ότι κάποιο πράσινο διάνυσμα καταλήγει σε μπλε, όποιες κι αν είναι οι (αντιστρέψιμες) εξισώσεις.</div><div style="text-align: justify;">Η Melody Chan απέδειξε το θεώρημα το 2004, ως προπτυχιακή φοιτήτρια στο Yale.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/MChan/TotDMChan.pdf: «Let n be a positive integer, and F a field, either infinite or finite with |F| > n + 1 …»; list of ten Blue vectors ending with (0,0,0,6) (jackpot); «proved this theorem in 2004 while still an undergraduate student at Yale University». Computed: B·(1,2,3,4) = (28,42,21,20) ≡ (0,0,0,6) mod 7, det B ≡ 1 mod 7 (invertible); for n = 2, F = GF(5) such a colouring exists (blue (0,1),(0,2),(1,0)), for n = 2, GF(3) none exists, so |F| > n+1 is needed there. Paper: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v13i1r70 (2006).

OLD:
```
alt="THEOREM OF THE DAY: A Theorem of Melody Chan on Group Actions"
```
NEW:
```
alt="Κουλοχέρης με τέσσερα σύμβολα που αντιστοιχούν στους αριθμούς 1, 2, 3, 4 και τέσσερις εξισώσεις modulo 7"
```
Evidence: image th6i/27_00.jpg viewed; the English title in the alt text is replaced by a description.

## 28 — Πρώτα μεταξύ τους πολυώνυμα
OLD:
```
<div>Click on image. <br /></div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Παίρνουμε όλες τις \(m\)-άδες (\(m\ge2\)) πολυωνύμων βαθμού \(n\ge1\) με μεγιστοβάθμιο συντελεστή 1 και συντελεστές από το πεπερασμένο σώμα \(GF(q)\) με \(q\) στοιχεία. Το ποσοστό των \(m\)-άδων που έχουν κοινό παράγοντα θετικού βαθμού είναι ακριβώς\[\frac{1}{q^{\,m-1}},\]όποιος κι αν είναι ο βαθμός \(n\).</div><div style="text-align: justify;">Για \(q=m=2\) το ποσοστό είναι \(\frac12\). Ο πίνακας της εικόνας το δείχνει για \(n=2\): από τα 16 ζεύγη τα 8 είναι πρώτα μεταξύ τους (κόκκινα) και τα 8 όχι (κίτρινα). Για \(n=3\) τα ζεύγη είναι 32 και 32.</div><div style="text-align: justify;">Επάνω φαίνεται μια τριάδα με \(q=2\), \(m=3\), \(n=8\). Στο \(GF(2)\), όπου \(1+1=0\), ισχύει\[x^8+1=(x+1)^8,\]\[x^8+x^7+x^2+1=(x^7+x+1)(x+1),\]άρα ο μέγιστος κοινός διαιρέτης της τριάδας είναι \(x+1\). Τέτοιες τριάδες, με κοινό παράγοντα, είναι ακριβώς το \(\frac14\) του συνόλου.</div><div style="text-align: justify;">Το αποτέλεσμα προκύπτει από εργασία των Corteel, Savage, Wilf και Zeilberger (1998). Μια κατασκευαστική απόδειξη έδωσαν οι Benjamin και Bennett το 2007.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Coprimality/TotDCoprimality.pdf: «Among the m-tuples of monic polynomials of degree n over GF(q) … the proportion whose entries all share a non-trivial common factor is 1/q^(m−1)»; «precisely one quarter of such triples»; Corteel, Savage, Wilf, Zeilberger 1998; Benjamin and Bennett 2007. Computed over GF(2): coprime pairs 8/16, 32/64, 128/256, 512/1024 for n = 2,3,4,5; triples with common factor 2/8, 16/64, 128/512 for n = 1,2,3; both factorisations and gcd x+1 confirmed; the red/yellow table cell by cell equals the computed one.

OLD:
```
alt="THEOREM OF THE DAY: The Polynomial Coprimality Theorem"
```
NEW:
```
alt="Μέγιστος κοινός διαιρέτης τριών πολυωνύμων με αποτέλεσμα x+1 και πίνακας με 8 κόκκινα και 8 κίτρινα κελιά"
```
Evidence: image th6i/28_00.jpg viewed; the English title in the alt text is replaced by a description.

## 29 — Morley
OLD:
```
<div style="text-align: justify;">Click on image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Σε κάθε τρίγωνο, τα τρία σημεία όπου τέμνονται οι γειτονικές τριχοτόμοι των γωνιών του είναι κορυφές ισόπλευρου τριγώνου.</div><div style="text-align: justify;">Στην εικόνα οι τριχοτόμοι του τριγώνου \(ABC\) είναι μπλε και τα τρία σημεία τομής σημειώνονται με κόκκινο. Με πράσινο φαίνονται οι διχοτόμοι και ο εγγεγραμμένος κύκλος.</div><div style="text-align: justify;">Η πλευρά του ισόπλευρου τριγώνου υπολογίζεται από τις γωνίες και την ακτίνα \(R\) του περιγεγραμμένου κύκλου του \(ABC\):\[8R\,\sin\frac{A}{3}\,\sin\frac{B}{3}\,\sin\frac{C}{3}.\]Για το τρίγωνο με κορυφές \((0,0)\), \((1,5)\), \((6,0)\), για παράδειγμα, και οι τρεις αποστάσεις βγαίνουν περίπου \(1{,}0617\), όσο δίνει και ο τύπος.</div><div style="text-align: justify;">Το θεώρημα ανακάλυψε ο Frank Morley το 1899, πάνω από δύο χιλιάδες χρόνια μετά τον Ευκλείδη.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Morley/TotDMorley.pdf: «In any triangle the three points of intersection of adjacent trisectors of its angles form an equilateral triangle»; blue trisectors, green bisectors and incircle; «post-date Euclid by over two thousand years». The PDF calls R in 8R sin sin sin the INRADIUS: wrong. Wikipedia raw wikitext «Morley's trisector theorem»: a′ = 8R sin⅓A sin⅓B sin⅓C «where R is the circumradius of the original triangle»; «discovered in 1899 by … Frank Morley». Computed for (0,0),(1,5),(6,0): sides 1.0616993714869882, …871, …880; 8R sin sin sin with circumradius 1.0616993714869876, with inradius 0.486. Same check with the triangle of the picture: equal sides, circumradius formula exact.

OLD:
```
alt="THEOREM OF THE DAY: Morley’s Miracle"
```
NEW:
```
alt="Τρίγωνο ABC με μπλε τριχοτόμους, πράσινες διχοτόμους και εγγεγραμμένο κύκλο· τρία κόκκινα σημάδια στις τομές"
```
Evidence: image th6i/29_00.jpg viewed; the English title in the alt text is replaced by a description.

## 30 — Greibach
OLD:
```
<div style="text-align: justify;">Click on image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Κάθε γλώσσα χωρίς συμφραζόμενα που δεν περιέχει την κενή λέξη παράγεται από μια γραμματική χωρίς συμφραζόμενα σε κανονική μορφή Greibach. Αυτό σημαίνει ότι κάθε κανόνας της έχει τη μορφή\[V\to t\,\alpha,\]όπου \(t\) είναι τερματικό σύμβολο και \(\alpha\) μια (ίσως κενή) ακολουθία μη τερματικών συμβόλων.</div><div style="text-align: justify;">Στην εικόνα η παράσταση \(x*(x+(x*x+x))\) αναλύεται με δύο γραμματικές, τις \(G_1\) (μπλε δέντρο) και \(G_2\) (κόκκινο δέντρο). Παράγουν την ίδια γλώσσα, αλλά μόνο η \(G_2\) είναι σε κανονική μορφή Greibach: το δεξί μέλος κάθε κανόνα της αρχίζει με ένα από τα σύμβολα \(+\), \(*\), (, ), \(x\).</div><div style="text-align: justify;">Κάθε κανόνας της \(G_2\) προσθέτει ακριβώς ένα τερματικό σύμβολο. Άρα μια λέξη με \(n\) σύμβολα παράγεται σε \(n\) ακριβώς βήματα. Η παράσταση της εικόνας έχει 13 σύμβολα, επομένως χρειάζεται 13 κανόνες.</div><div style="text-align: justify;">Η Sheila Greibach απέδειξε το θεώρημα το 1962 και το δημοσίευσε το 1965.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/Greibach/TotDGreibach.pdf: statement; «Grammar G2 generates exactly the same language but is in Greibach Normal Form»; «a word … which consists of n terminal symbols will necessarily be generated by exactly n rules … a total of 13»; «Sheila Greibach proved her normal form theorem in 1962». Computed: exhaustive leftmost derivation of the expression with the nine rules of the picture: 13 symbols, two derivations, 13 rules each. Wikipedia raw wikitext «Greibach normal form»: Journal of the ACM, January 1965, pp. 42–52.

OLD:
```
alt="THEOREM OF THE DAY: The Greibach Normal Form Theorem"
```
NEW:
```
alt="Δύο συντακτικά δέντρα για την παράσταση x*(x+(x*x+x)) και οι εννέα κανόνες της γραμματικής G2"
```
Evidence: image th6i/30_00.jpg viewed; the English title in the alt text is replaced by a description.

## 31 — Wagner
OLD:
```
<div>Click on image. </div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Ένα πεπερασμένο γράφημα είναι επίπεδο, δηλαδή σχεδιάζεται στο επίπεδο χωρίς διασταυρώσεις ακμών, αν και μόνο αν δεν περιέχει ως ελάσσον (minor) ούτε το \(K_5\) ούτε το \(K_{3,3}\).</div><div style="text-align: justify;">Ένα γράφημα \(H\) είναι ελάσσον του \(G\), αν προκύπτει από το \(G\) με διαγραφές κορυφών και ακμών και με συστολές ακμών. Συστολή σημαίνει ότι η ακμή συρρικνώνεται, ώσπου τα δύο άκρα της να γίνουν μία κορυφή.</div><div style="text-align: justify;">Η εικόνα δείχνει το γράφημα του Petersen, με 10 κορυφές και 15 ακμές. Αριστερά, αν συστείλουμε τις πέντε διακεκομμένες ακμές, μένει το \(K_5\). Δεξιά έχουν διαγραφεί δύο ακμές και η συστολή των τεσσάρων διακεκομμένων δίνει το \(K_{3,3}\). Άρα το γράφημα του Petersen δεν είναι επίπεδο.</div><div style="text-align: justify;">Ο Klaus Wagner δημοσίευσε το θεώρημα το 1937, επτά χρόνια μετά το ανάλογο θεώρημα του Kuratowski.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Wagner/TotDWagner.pdf: «A graph G is planar if and only if it contains neither K5 nor K3,3 as a graph minor»; «appeared in 1937, seven years after Kuratowski’s». Computed (networkx): contracting the 5 spokes of the Petersen graph gives K5; without the outer bottom edge and the horizontal inner edge (both absent in the right-hand drawing) contracting the 4 dotted spokes gives K3,3; the graph is not planar. The PDF speaks of «a single edge deletion», but 15 − 4 − 9 = 2 edges are missing in the picture. Wikipedia raw wikitext «Wagner's theorem»: finite graphs, minors by deletion and contraction, 1937.

OLD:
```
alt="THEOREM OF THE DAY: Wagner’s Theorem"
```
NEW:
```
alt="Το γράφημα του Petersen δύο φορές: με συστολή των διακεκομμένων ακμών προκύπτει αριστερά το K5 και δεξιά το K3,3"
```
Evidence: image th6i/31_00.jpg viewed; the English title in the alt text is replaced by a description.

## 32 — Ρίψη νομίσματος
OLD:
```
Click on image.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Ένα νόμισμα ρίχνεται με μια όψη του προς τα πάνω. Έστω \(\psi\) η γωνία ανάμεσα στην κάθετη \(\vec N\) στο νόμισμα και στο διάνυσμα \(\vec M\) της στροφορμής του. Κρατάμε τη \(\psi\) σταθερή και αφήνουμε την αρχική γωνιακή ταχύτητα και τον χρόνο πτήσης, που είναι τυχαία μεγέθη με ομαλή κατανομή και συμπαγή φορέα, να μεγαλώνουν απεριόριστα. Τότε η πιθανότητα να πέσει το νόμισμα με την ίδια όψη προς τα πάνω τείνει στην\[p(\psi)=\frac12+\frac1\pi\arcsin(\cot^2\psi),\]αν \(45^\circ\lt\psi\lt135^\circ\). Για τις υπόλοιπες γωνίες από \(0^\circ\) έως \(180^\circ\) είναι \(p(\psi)=1\).</div><div style="text-align: justify;">Στην εικόνα ο τύπος είναι γραμμένος με \(\tau=2\pi\). Για \(\psi=90^\circ\) δίνει \(\frac12\), για \(\psi=60^\circ\) περίπου \(0{,}608\). Σε καμία γωνία η πιθανότητα δεν πέφτει κάτω από \(\frac12\).</div><div style="text-align: justify;">Οι Persi Diaconis, Susan Holmes και Richard Montgomery δημοσίευσαν την ανάλυση το 2007. Για τις συνηθισμένες ρίψεις εκτίμησαν την πιθανότητα περίπου σε 0,51. Σε μεταγενέστερο πείραμα με 350.757 ρίψεις το νόμισμα έπεσε στην αρχική όψη με συχνότητα 0,508.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/MathPhysics/Cointossing/TotDCoinTossing.pdf: p(ψ) = 1/2 + (2/τ) sin⁻¹(cot²ψ) if τ/8 < ψ < 3τ/8 (τ = 2π), 1 if 0 < ψ < τ/8 or 3τ/8 < ψ < τ/2; «(ω, t) as a smooth, compactly supported random variable»; published 2007. Computed: p(90°) = 0.5, p(60°) = 0.6081734479693928, p → 1 at 45°. Paper https://www.stat.berkeley.edu/~aldous/157/Papers/diaconis_coinbias.pdf: «For natural flips, the chance of coming up as started is about .51.» https://arxiv.org/abs/2310.04153: «350,757 coin flips … Pr(same side) = 0.508».

OLD:
```
alt="THEOREM OF THE DAY: The Diaconis–Holmes–Montgomery Coin Tossing Theorem"
```
NEW:
```
alt="Νόμισμα πριν και μετά τη ρίψη, με τα διανύσματα N και M, τη γωνία ψ και τον τύπο της πιθανότητας p(ψ)"
```
Evidence: image th6i/32_00.jpg viewed; the English title in the alt text is replaced by a description.

## 33 — Tijdeman (μόνο αν τελικά κρατηθεί, βλ. DUP)
OLD:
```
<div><a href="https://en.wikipedia.org/wiki/Tijdeman%27s_theorem"> Tijdeman's Theorem</a><p style="text-align: left;"></p></div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Η εξίσωση\[y^m=x^n+1\]έχει πεπερασμένο πλήθος λύσεων στους θετικούς ακεραίους \(x,y,m,n\) με \(m,n\gt1\). Με άλλα λόγια, μόνο πεπερασμένα ζεύγη τέλειων δυνάμεων διαφέρουν κατά 1.</div><div style="text-align: justify;">Η εικόνα επιτρέπει οποιουσδήποτε ακεραίους \(x,y\), αλλά τότε πρέπει να εξαιρεθούν οι τετριμμένες λύσεις με \(xy=0\): για \(x=0\), \(y=1\) η ισότητα ισχύει για όλους τους εκθέτες.</div><div style="text-align: justify;">Το θεώρημα απέδειξε ο Robert Tijdeman το 1976. Το 2002 ο Preda Mihăilescu απέδειξε την εικασία του Catalan, ότι η μοναδική λύση είναι η \(3^2=2^3+1\).</div><div style="text-align: justify;"><a href="https://en.wikipedia.org/wiki/Tijdeman%27s_theorem">Το θεώρημα του Tijdeman στη Wikipedia (στα αγγλικά)</a></div>
```
Evidence: Wikipedia raw wikitext «Tijdeman's theorem»: «the set of solutions in integers x, y, n, m of … y^m = x^n + 1, for exponents n and m greater than one, is finite … proven by Dutch number theorist Robert Tijdeman in 1976». Direct check: 1^m = 0^n + 1 for all m, n > 1, so with x, y ∈ ℤ the literal statement of the picture fails. Wikipedia raw wikitext «Catalan's conjecture»: proven in 2002 by Preda Mihăilescu.

OLD:
```
alt="Tijdeman's Theorem"
```
NEW:
```
alt="Το θεώρημα του Tijdeman στα αγγλικά: η εξίσωση y^m = x^n + 1 με n, m > 1 έχει πεπερασμένο πλήθος λύσεων"
```
Evidence: image th6i/33_00.jpg viewed; the English title in the alt text is replaced by a description.

## DUP 21 6085336532568357176
KEEP 21 (104704346515669445) / DELETE th9 #1 (6085336532568357176). Same picture and same PDF link in both, neither has comments or text of its own; #21 is newer and gets the Greek statement here. The older copy has the sharper picture (721x393 against 440x238). If you want it, change the src of #21 to https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjWwwg0DwT0eKx7rYZ8Qomv8k9NYMm81gZunM40ZEPWtj6pOQCHvCuLizCV6g2au-MGhOain8iBI843YTBzMbT-3IU99CY1JO1Y7s4i9Q2kfWRLkdMNPxoDJILe90oEiFovIr6n9lpXY0QzhmPBJgaLFSYTcc53shqowQIpgc_tGxPhYl8DJPfJmmeLnQ/s1600/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202023-01-15%20200700.jpg (same content, checked).

## DUP 19 7226669945160976858
KEEP 7226669945160976858 (batch sy2, live, «The Christmas Stocking Theorem – A Festive Combinatorics Identity», 29/12/2025) / DELETE 19 (2653397177814284196). Same picture (IMO Idea #150); the kept post also has the statement in Greek and English; #19 is the picture alone, no comments. The same picture alone is also in th8 7498983710057045724 (raw, no text, no comments) and sy7 4714731531038870274 (picture plus MathWorld link): the same decision applies. If #19 is deleted, ignore its edits above. If you prefer to keep it, the edits make it self-contained.

## DUP 33 2669326500892333566
KEEP 2669326500892333566 (batch e1, live, «Θεώρημα Tijdeman: Μόνο Πεπερασμένες Λύσεις…», 4/11/2026) / DELETE 33 (1690446515984243183). #33 is a picture with the statement plus a Wikipedia link, no comments; e1 has the statement, history and the relation to Catalan/Mihăilescu. There is also ta3 7144474803554794358. If #33 is deleted, ignore its edits above.

## TITLE 17: Θεώρημα Lindemann–Weierstrass: Γιατί η λύση της συν x = x είναι υπερβατικός αριθμός
## TITLE 18: Νόμος τετραγωνικής αντιστροφής του Gauss: Έχει λύση η x² ≡ 12007 (mod 49499);
## TITLE 19: Ταυτότητα της χριστουγεννιάτικης κάλτσας: Άθροισμα σε διαγώνιο του τριγώνου Pascal
## TITLE 20: Τρίτο θεώρημα ισομορφισμών ομάδων: (G/K)/(N/K) ≅ G/N με παράδειγμα την F₂₀
## TITLE 21: Αρχιμήδης: Η προβολή της σφαίρας στον κύλινδρο διατηρεί τα εμβαδά
## TITLE 22: Θεώρημα του Lambert: Ο κύκλος τριών εφαπτομένων παραβολής περνά από την εστία
## TITLE 23: Θεώρημα του Haken: Υπάρχει αλγόριθμος που βρίσκει αν ένας κόμβος λύνεται
## TITLE 24: Entscheidungsproblem: Γιατί δεν υπάρχει αλγόριθμος που να αποφασίζει τι αποδεικνύεται
## TITLE 25: Θεώρημα Ramsey: Τι είναι ο R(s,t) και τι ξέρουμε για τον R(5,5)
## TITLE 26: Θεώρημα McMullin: Ο χρυσός λόγος στα σημεία καμπής πολυωνύμου τετάρτου βαθμού
## TITLE 27: Θεώρημα Melody Chan: Χρωματισμός διανυσμάτων που αλλάζει με κάθε αντιστρέψιμο πίνακα
## TITLE 28: Πόσο συχνά έχουν κοινό παράγοντα πολυώνυμα πάνω από πεπερασμένο σώμα;
## TITLE 29: Θεώρημα Morley: Οι τριχοτόμοι κάθε τριγώνου σχηματίζουν ισόπλευρο τρίγωνο
## TITLE 30: Κανονική μορφή Greibach: Γραμματικές όπου κάθε κανόνας αρχίζει με τερματικό σύμβολο
## TITLE 31: Θεώρημα Wagner: Ένα γράφημα είναι επίπεδο αν δεν κρύβει το K₅ ή το K₃,₃
## TITLE 32: Ρίψη νομίσματος: Πιο πιθανό να πέσει με την όψη που είχε στην αρχή;
## TITLE 33: Θεώρημα Tijdeman: Πεπερασμένα ζεύγη τέλειων δυνάμεων διαφέρουν κατά 1

## UNVERIFIED
Nothing left open.

## NOTES
- #17 / th1 4826101424972250283 (Lindemann–Weierstrass), #18, #20 / th5 2792473446066290169 (first isomorphism theorem), #25 / sy2 7892678029620823310, #29 / g9 7610037377249042654 and other Morley posts, #32 / pr2 6129194079546142537 (coin): same subject, different content (own TOTD sheet and picture) → keep both.
- #24: the picture link went to x.com; it is replaced by the right PDF.
- #27: the abstract of the paper says «at least n+1 elements», the sheet «|F| > n+1». By exhaustive computation the claim fails for n = 2, |F| = 3, so the sheet's condition is used.
- #29: the PDF calls R the inradius; it is the circumradius (computed, Wikipedia). The picture has no formula, so nothing is wrong in the post itself.
- #31: the PDF says one edge is deleted for K3,3; the picture has two missing edges, and two are needed.
- #32: the picture is cropped, the conditions of the two cases are missing there; they are in the text.
- #33: as written in the picture (x, y any integers) the statement fails because of x = 0, y = 1; explained in the text. The kept post e1 writes x, y ∈ ℕ: it should say positive integers.
- #22: animated GIF, 199 frames; 9 evenly spaced ones were viewed.
- Fetching: three TOTD PDFs (Entscheidungsproblem, Ramsey, McMullin) were requested in the same step, against the one-at-a-time rule; all opened, the rest were fetched one by one. No dead links; all PDF links of #17, #18, #20, #21, #23, #25–#32 open.

## DESC
- 17: Η διατύπωση του θεωρήματος Lindemann–Weierstrass και μια συνέπειά του: η λύση D ≈ 0,739 της εξίσωσης συν x = x είναι υπερβατικός αριθμός.
- 18: Ο νόμος της τετραγωνικής αντιστροφής με τα σύμβολα Legendre και ένας υπολογισμός που δείχνει αν η x² ≡ 12007 (mod 49499) έχει λύση.
- 19: Η ταυτότητα της χριστουγεννιάτικης κάλτσας (ή του μπαστουνιού του χόκεϊ) για το άθροισμα διωνυμικών συντελεστών σε μια διαγώνιο.
- 20: Το τρίτο θεώρημα ισομορφισμών ομάδων, (G/K)/(N/K) ≅ G/N, και ένα παράδειγμα με τις 20 απεικονίσεις ax+b modulo 5.
- 21: Το θεώρημα του Αρχιμήδη: η οριζόντια προβολή της σφαίρας στον περιγεγραμμένο κύλινδρο διατηρεί τα εμβαδά, άρα η μοναδιαία σφαίρα έχει εμβαδόν 4π.
- 22: Το θεώρημα του Lambert για την παραβολή: ο περιγεγραμμένος κύκλος του τριγώνου τριών εφαπτομένων περνά από την εστία, με σύντομη απόδειξη.
- 23: Το θεώρημα του Haken (1961): υπάρχει αλγόριθμος που αποφασίζει αν ένας κόμβος είναι ισοδύναμος με τον τετριμμένο κόμβο.
- 24: Γιατί δεν υπάρχει αλγόριθμος που να αποφασίζει ποιες προτάσεις αποδεικνύονται: το Entscheidungsproblem και το επιχείρημα του τερματισμού.
- 25: Το θεώρημα του Ramsey για κλίκες και ανεξάρτητα σύνολα κορυφών, με R(3,3) = 6, R(4,4) = 18 και τα φράγματα 43 ≤ R(5,5) ≤ 46.
- 26: Το θεώρημα του Lin McMullin: η ευθεία από τα δύο σημεία καμπής ενός πολυωνύμου τετάρτου βαθμού κρύβει τον χρυσό λόγο.
- 27: Το θεώρημα της Melody Chan για τον χρωματισμό των διανυσμάτων του Fⁿ με δύο χρώματα, με παράδειγμα έναν κουλοχέρη modulo 7.
- 28: Ποιο ποσοστό των m-άδων πολυωνύμων πάνω από το σώμα με q στοιχεία έχει κοινό παράγοντα, με παράδειγμα και πίνακα για q = 2.
- 29: Το θεώρημα του Morley για τις τριχοτόμους των γωνιών ενός τριγώνου και ο τύπος για την πλευρά του ισόπλευρου τριγώνου που σχηματίζεται.
- 30: Το θεώρημα της κανονικής μορφής Greibach για γραμματικές χωρίς συμφραζόμενα, με παράδειγμα μια αλγεβρική παράσταση 13 συμβόλων.
- 31: Το θεώρημα του Wagner για τα επίπεδα γραφήματα και τα απαγορευμένα ελάσσονα K₅ και K₃,₃, με παράδειγμα το γράφημα του Petersen.
- 32: Το θεώρημα των Diaconis, Holmes και Montgomery: η πιθανότητα να πέσει ένα νόμισμα στην όψη από την οποία ξεκίνησε, ως συνάρτηση μιας γωνίας.
- 33: Το θεώρημα του Tijdeman (1976): η εξίσωση yᵐ = xⁿ + 1 με εκθέτες μεγαλύτερους του 1 έχει πεπερασμένο πλήθος λύσεων στους θετικούς ακεραίους.
