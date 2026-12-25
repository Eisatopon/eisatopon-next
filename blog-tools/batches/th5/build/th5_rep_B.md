# th5 group B — posts 17–33

## 17 — Euler, αναδιατάξεις
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα (Euler).</b> Από όλες τις μεταθέσεις \(n\) αντικειμένων, το ποσοστό εκείνων που δεν αφήνουν κανένα αντικείμενο στη θέση του τείνει, όταν \(n\to\infty\), στο \[\frac1e\approx0{,}3679.\]</div><div style="text-align: justify;">Το 1708 ο Pierre de Montmort ρώτησε με πόσους τρόπους μπορούν να επιστραφούν τα καπέλα \(n\) καλεσμένων ώστε κανείς να μην πάρει το δικό του. Το πλήθος είναι\[d_n=n!\left(1-\frac1{1!}+\frac1{2!}-\cdots+\frac{(-1)^n}{n!}\right)\]και, για \(n\ge1\), ισούται με τον ακέραιο που είναι πλησιέστερος στο \(\frac{n!}{e}\). Για τα πέντε πρόσωπα της εικόνας είναι \(d_5=44\) από τους \(5!=120\) τρόπους, δηλαδή ποσοστό περίπου \(0{,}367\).</div><div style="text-align: justify;"><b>Θεώρημα (Rényi, 1959).</b> Οι μαύρες κουκκίδες με τις καμπύλες σχηματίζουν ένα <b>δάσος</b>, δηλαδή γράφημα χωρίς κύκλους. Από όλα τα δάση με \(n\) αριθμημένες κορυφές, το ποσοστό των συνεκτικών (των δέντρων) τείνει στο \(\frac1{\sqrt e}\approx0{,}6065\).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/Derangements/TotDDerangements.pdf: «Among the permutations of n objects, the proportion of those which move every object is asymptotic to 1/e»; «Among the forests on n labelled vertices, the proportion of those which are connected is asymptotic to 1/√e»; «In 1708 … de Montmort asked how many ways the hats of his guests could be returned»; «d_n is the nearest integer to n!/e»; «Rényi proved Cayley’s conjecture in 1959». Wikipedia raw «Derangement»: nearest integer for n > 0. Computed: enumeration d_5 = 44, d_7 = 1854, 44/120 = 0.3667, 1/e = 0.367879, 1/√e = 0.606531; trees/forests for n = 100: 0.5917, n = 200: 0.5990 (increasing towards 0.6065).

OLD:
```
alt="THEOREM OF THE DAY: A Theorem of Leonhard Euler..."
```
NEW:
```
alt="Πέντε σκίτσα προσώπων με διαφορετικά καπέλα και, γύρω τους, μαύρες κουκκίδες ενωμένες με καμπύλες"
```
Evidence: image th5i/17_00.jpg viewed; the English title in the alt text is replaced by a description.

## 18 — Μικρό θεώρημα του Fermat
OLD:
```
</p>
</article>
```
NEW:
```
</p>
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν ο \(p\) είναι πρώτος αριθμός, τότε για κάθε ακέραιο \(a\) ο αριθμός \(a^p-a\) διαιρείται με τον \(p\).</div><div style="text-align: justify;">Για παράδειγμα, \(2^7-2=126=7\cdot18\) και \(3^5-3=240=5\cdot48\). Αν ο \(a\) δεν διαιρείται με τον \(p\), απλοποιούμε με τον \(a\) και παίρνουμε τη γνωστή μορφή \(a^{p-1}\equiv1\pmod p\).</div><div style="text-align: justify;">Το αντίστροφο δεν ισχύει: ο \(341=11\cdot31\) διαιρεί τον \(2^{341}-2\), αλλά δεν είναι πρώτος.</div>
</article>
```
Evidence: Fallback, only if the post is kept (see DUP 18). Statement: the picture itself and Wikipedia raw «Fermat's little theorem». Computed: 2^7−2 = 126 = 7·18; 3^5−3 = 240 = 5·48; 2^341 mod 341 = 2; 341 = 11·31.

OLD:
```
alt="Fermat’s Little Theorem"
```
NEW:
```
alt="Κάρτα με το μικρό θεώρημα του Fermat: για κάθε ακέραιο a και πρώτο p, ο αριθμός aᵖ − a διαιρείται με τον p"
```
Evidence: image th5i/18_00.jpg viewed: «For any integer a and prime number p, aᵖ − a is divisible by p» (IMO Idea #83, IMO 2016 Hong Kong).

## DUP 18 9106918323738898145
KEEP 9106918323738898145 (batch ta1, https://www.eisatopon.gr/2026/09/fermat_0124266439.html, live) / DELETE #18 (2193446681143056684). #18 is only a picture of one English sentence («aᵖ − a is divisible by p»), no text, no link, 0 comments. The kept post has the same statement in Greek, the second form and a worked example. If the picture is to stay, use the edits under «## 18», which give it a text.

## 19 — Stirling
OLD:
```
Click on the image.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Όταν το \(n\) μεγαλώνει, το παραγοντικό προσεγγίζεται από τον τύπο\[n!\sim\sqrt{2\pi n}\,\left(\frac ne\right)^n,\]δηλαδή ο λόγος των δύο πλευρών τείνει στο 1. Στην εικόνα το \(2\pi\) γράφεται \(\tau\).</div><div style="text-align: justify;">Για \(n=12\) είναι \(12!=479001600\), ενώ ο τύπος δίνει περίπου \(475687486\): ο λόγος είναι \(1{,}007\).</div><div style="text-align: justify;">Το τρίγωνο της εικόνας είναι το τρίγωνο του Pascal για \(n=0\) έως \(12\), με τους διωνυμικούς συντελεστές \(\frac{n!}{k!\,(n-k)!}\) υπολογισμένους με τον τύπο του Stirling και στρογγυλεμένους. Γι’ αυτό στο κέντρο της τελευταίας σειράς γράφει 943 αντί για το σωστό \(\binom{12}{6}=924\). Στα πλαίσια βρίσκονται οι κεντρικοί συντελεστές, για τους οποίους\[\binom{n}{n/2}\sim\frac{2^{n+1}}{\sqrt{2\pi n}}\qquad(n\text{ άρτιος}).\]</div><div style="text-align: justify;">Μια πρώτη μορφή του τύπου βρήκε ο Abraham de Moivre· ο James Stirling έδειξε το 1730 ότι η σταθερά είναι \(\sqrt{2\pi}\).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/Stirling/TotDStirling.pdf: «n! ≈ √(τn) n^n e^−n, where τ = 2π»; «Pascal’s triangle n = 0…12. Using Stirling’s approximation (& rounding)»; central coefficients «∼ 2^(n+1)/√(τn)». Computed: all 13 rows of the picture reproduced exactly (last row 1, 13, 69, 227, 507, 809, 943, …); 12! = 479001600, approximation 475687486.47, ratio 1.006967; C(12,6) = 924, approximation 943.429. Wikipedia raw «Stirling's approximation»: «first discovered by Abraham de Moivre in 1721 … Stirling's contribution in 1730 consisted of showing that the constant is precisely √(2π)».

OLD:
```
alt="THEOREM OF THE DAY: Stirling’s Approximation"
```
NEW:
```
alt="Ο τύπος του Stirling και, από κάτω, το τρίγωνο του Pascal υπολογισμένο κατά προσέγγιση με αυτόν"
```
Evidence: image th5i/19_00.jpg viewed; the English title in the alt text is replaced by a description.

## 20 — Max-flow min-cut
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω κατευθυνόμενο δίκτυο με πηγή \(s\), προορισμό \(t\) και μη αρνητική χωρητικότητα σε κάθε ακμή. Η μέγιστη τιμή μιας ροής από το \(s\) στο \(t\) είναι ίση με την ελάχιστη χωρητικότητα μιας τομής, δηλαδή ενός συνόλου ακμών που, αν αφαιρεθούν, κόβουν κάθε δρόμο από το \(s\) στο \(t\).</div><div style="text-align: justify;">Η ροή σε κάθε ακμή δεν ξεπερνά τη χωρητικότητά της και σε κάθε ενδιάμεσο κόμβο μπαίνει όση ροή βγαίνει. Στην εικόνα κάθε ακμή έχει ετικέτα «χωρητικότητα (ροή)».</div><div style="text-align: justify;">Η αρχική ροή είναι \(1+6+2=9\). Στην κόκκινη διαδρομή \(s,a,f,d,b,g,j,h,i,k,t\) αυξάνουμε κατά 1 τη ροή στις ακμές που διανύουμε κατά τη φορά τους και τη μειώνουμε κατά 1 στις υπόλοιπες. Έτσι η ροή γίνεται 10. Περισσότερο δεν γίνεται, γιατί η τομή με ακμές \(fg, fj, sb, ci\) έχει χωρητικότητα\[1+1+6+2=10.\]</div><div style="text-align: justify;">Το θεώρημα δημοσίευσαν το 1956, ανεξάρτητα, οι Ford και Fulkerson και οι Elias, Feinstein και Shannon. Η μέθοδος της εικόνας είναι ο αλγόριθμος Ford–Fulkerson.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/OR/MaxFlowMinCut/TotDMaxFlowMinCut.pdf: «the maximum value of an st-flow is equal to the minimum value of an st-cut»; «flow value is augmented from 9 to 10 using the Ford-Fulkerson Algorithm»; «published independently in 1956 by: L.R. Ford Jr and D.R. Fulkerson; and by P. Elias, A. Feinstein and C.E. Shannon». Computed with the 21 edges read off the picture: flow conserved at all 11 inner nodes and within capacity before (value 9) and after augmentation (value 10); minimum over all 2^11 cuts = 10, attained by {s,a,c,f}, i.e. the edges sb, ci, fg, fj.

OLD:
```
alt="THEOREM OF THE DAY: The Max-Flow Min-Cut Theorem"
```
NEW:
```
alt="Δίκτυο από το s στο t με χωρητικότητες και ροές στις ακμές και μια κόκκινη διαδρομή που αυξάνει τη ροή κατά 1"
```
Evidence: image th5i/20_00.jpg viewed; the English title in the alt text is replaced by a description.

## 21 — Ore
OLD:
```
Ore's theorem is a result in graph theory proved in 1960 by Norwegian mathematician Øystein Ore. It gives a sufficient condition for a graph to be Hamiltonian, essentially stating that a graph with sufficiently many edges must contain a Hamilton cycle.
```
NEW:
```
<b>Θεώρημα.</b> Έστω απλό γράφημα με \(n\ge3\) κορυφές. Αν για κάθε δύο διαφορετικές μη γειτονικές κορυφές \(u,v\) ισχύει\[\deg u+\deg v\ge n,\]τότε το γράφημα έχει <b>κύκλο Hamilton</b>, δηλαδή κλειστή διαδρομή που περνά από κάθε κορυφή ακριβώς μία φορά.
```
Evidence: Wikipedia raw «Ore's theorem»: «Let G be a (finite and simple) graph with n ≥ 3 vertices … if deg v + deg w ≥ n for every pair of distinct non-adjacent vertices v and w of G then G is Hamiltonian».

OLD:
```
Specifically, the theorem considers the sum of the degrees of pairs of non-adjacent vertices: if every such pair has a sum that at least equals the total number of vertices in the graph, then the graph is Hamiltonian.
```
NEW:
```
Το γράφημα της εικόνας έχει \(n=7\) κορυφές. Οι δύο εσωτερικές κορυφές στη μέση έχουν βαθμό 3 και οι άλλες πέντε βαθμό 4. Οι δύο κορυφές βαθμού 3 είναι γειτονικές, άρα σε κάθε ζεύγος μη γειτονικών κορυφών το άθροισμα είναι τουλάχιστον \(3+4=7\) και το θεώρημα εφαρμόζεται. Ένας κύκλος Hamilton φαίνεται με τις χοντρές μαύρες γραμμές.
```
Evidence: Edges read off the picture (13 edges): degrees 4,4,4,4,4,3,3; the 8 non-adjacent pairs have sums 7,7,7,8,7,8,7,7, all ≥ 7. Wikipedia caption of the same picture: «these two vertices are adjacent, and all other pairs of vertices have total degree at least seven».

OLD:
```
Read more »
```
NEW:
```
Η συνθήκη είναι ικανή αλλά όχι αναγκαία: ο κύκλος με 5 κορυφές έχει προφανώς κύκλο Hamilton, ενώ κάθε κορυφή του έχει βαθμό 2 και \(2+2\lt5\). Το θεώρημα απέδειξε ο Νορβηγός μαθηματικός Øystein Ore το 1960.
```
Evidence: «Read more »» has no link. Wikipedia raw: «proved in 1960 by Norwegian mathematician Øystein Ore». The 5-cycle: all degrees 2, 2+2 = 4 < 5.

OLD:
```
alt="Ore's theorem"
```
NEW:
```
alt="Γράφημα με 7 κορυφές· οι χοντρές μαύρες ακμές σχηματίζουν έναν κύκλο Hamilton"
```
Evidence: image th5i/21_00.jpg viewed.

## 22 — Κανόνας του Pascal
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για θετικούς ακεραίους \(n,k\) ισχύει\[\binom{n+1}{k}=\binom nk+\binom n{k-1},\]όπου \(\binom nk=0\) όταν \(k\gt n\).</div><div style="text-align: justify;">Η εικόνα έχει μια αλγεβρική απόδειξη με παραγοντικά. Υπάρχει και συνδυαστική: διαλέγουμε \(k\) από \(n+1\) αντικείμενα. Αν δεν πάρουμε το τελευταίο, μένει να διαλέξουμε \(k\) από τα πρώτα \(n\)· αν το πάρουμε, μένουν \(k-1\) από τα πρώτα \(n\).</div><div style="text-align: justify;">Στην εικόνα οι σειρές του τριγώνου είναι στοιχισμένες αριστερά, για \(n=0\) έως \(10\). Τα αθροίσματα κατά μήκος των βελών είναι οι αριθμοί Fibonacci\[1,1,2,3,5,8,13,21,34,55,89.\]Για παράδειγμα, \(1+4+3=8\) και \(1+5+6+1=13\).</div><div style="text-align: justify;">Το τρίγωνο ήταν γνωστό στον Κινέζο μαθηματικό Jia Xian περίπου έξι αιώνες πριν από τον Blaise Pascal.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/Pascal/TotDPascal.pdf: statement «For any positive integers n and k»; combinatorial proof «will either exclude the last object, in which case all k must be chosen from the first n; or it will include it, leaving k − 1»; «this triangle and rule were known to the Chinese scholar Jia Xian, six hundred years before Blaise Pascal»; Fibonacci «series of diagonal sums». Computed: sums of C(n−k,k) for n = 0…10 are 1,1,2,3,5,8,13,21,34,55,89; n=5: 1+4+3, n=6: 1+5+6+1; all rows 0–10 of the picture correct; the algebraic proof in the picture checked line by line.

OLD:
```
alt="THEOREM OF THE DAY: Pascal’s Rule"
```
NEW:
```
alt="Το τρίγωνο του Pascal στοιχισμένο αριστερά, με βέλη προς τους αριθμούς Fibonacci και την αλγεβρική απόδειξη του κανόνα"
```
Evidence: image th5i/22_00.jpg viewed; the English title in the alt text is replaced by a description.

## 23 — Sylvester
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(Q(x_1,\ldots,x_n)\) τετραγωνική μορφή με πραγματικούς συντελεστές. Υπάρχει αντιστρέψιμος γραμμικός μετασχηματισμός σε νέες μεταβλητές \(y_1,\ldots,y_n\), ώστε\[Q=b_1y_1^2+\cdots+b_ny_n^2,\quad b_i\in\{0,1,-1\}.\]Το πλήθος των συντελεστών 1, των −1 και των 0 είναι το ίδιο για κάθε τέτοιο μετασχηματισμό. Άρα δεν αλλάζουν ούτε ο βαθμός \(\sum|b_i|\) ούτε η υπογραφή \(\sum b_i\) της μορφής.</div><div style="text-align: justify;">Στην εικόνα ο συμμετρικός πίνακας \(A\) αντιστοιχεί στη μορφή\[\begin{aligned}Q={}&3x_1^2+10x_2^2-5x_3^2\\&+12x_1x_2-6x_1x_3-4x_2x_3.\end{aligned}\]Με \(y_1=\sqrt3\,(x_1+2x_2-x_3)\), \(y_2=\sqrt2\,(x_2-2x_3)\) και \(y_3=x_3\) γίνεται\[Q=y_1^2-y_2^2.\]Ο βαθμός είναι \(1+1+0=2\) και η υπογραφή \(1-1+0=0\).</div><div style="text-align: justify;">Το ίδιο δείχνουν οι ιδιοτιμές του \(A\), που είναι 14, −6 και 0: μία θετική, μία αρνητική και μία μηδενική.</div><div style="text-align: justify;">Ο James Joseph Sylvester δημοσίευσε απόδειξη το 1852 και έδωσε στον νόμο το όνομα «νόμος της αδράνειας».</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Algebra/Sylvester/TotDSylvester.pdf: statement, «rank(Q) = Σ|b_i| and signature(Q) = Σ b_i are uniquely determined»; «published a new proof of this reduction of quadratic forms in 1852 … to give the name of the Law of Inertia for Quadratic Forms». Sympy with A = [[3,6,−3],[6,10,−2],[−3,−2,−5]] and T of the picture: (T⁻¹)ᵀAT⁻¹ = diag(1,−1,0); xᵀAx = 3x1²+12x1x2−6x1x3+10x2²−4x2x3−5x3²; y1²−y2²−Q = 0; eigenvalues 14, −6, 0; det T = √6 ≠ 0.

OLD:
```
alt="THEOREM OF THE DAY: Sylvester’s Law of Inertia"
```
NEW:
```
alt="Συμμετρικός πίνακας 3 × 3, ο μετασχηματισμός T και ο διαγώνιος πίνακας με στοιχεία 1, −1, 0 που προκύπτει"
```
Evidence: image th5i/23_00.jpg viewed; the English title in the alt text is replaced by a description.

## 24 — Machin
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Ισχύει\[\frac{\pi}{4}=4\arctan\frac15-\arctan\frac1{239}.\]Στην εικόνα το αριστερό μέλος γράφεται \(\frac{\tau}{8}\), με \(\tau=2\pi\), και το \(\tan^{-1}\) σημαίνει τόξο εφαπτομένης.</div><div style="text-align: justify;">Για τον υπολογισμό του \(\pi\) χρησιμοποιούμε τη σειρά\[\arctan x=x-\frac{x^3}3+\frac{x^5}5-\frac{x^7}7+\cdots\]που για μικρό \(x\) συγκλίνει γρήγορα. Με τέσσερις μόνο όρους σε κάθε τόξο βρίσκουμε \(\pi\approx3{,}1415918\).</div><div style="text-align: justify;">Οι λοξές λωρίδες της εικόνας είναι κομμάτια από το σχήμα του φύλλου για έναν συγγενικό τύπο με αριθμούς Fibonacci (\(F_1=F_2=1\)):\[\frac{\pi}4=\sum_{k=1}^{\infty}\arctan\frac1{F_{2k+1}},\]δηλαδή \(\arctan\frac12+\arctan\frac15+\arctan\frac1{13}+\cdots\). Οι γωνίες στενών ορθογώνιων τριγώνων προστίθενται και πλησιάζουν τις \(45^\circ\).</div><div style="text-align: justify;">Τον τύπο του John Machin δημοσίευσε ο William Jones το 1706, μαζί με 100 δεκαδικά ψηφία του π.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/Machin/TotDMachin.pdf: both formulas; «a sequence of right triangles of base F_2k+1 and vertical side 1 … we get closer and closer to a 45° angle»; «publicised by William Jones in his 1706 Synopsis palmariorum matheseos». The picture is a crop of the title and of two pieces of that figure (compared with the rendered PDF). Computed (30 digits): 4·arctan(1/5) − arctan(1/239) − π/4 = 0; four terms each give 3.141591772…; the Fibonacci sum with 20 terms is 0.78539815966 (π/4 = 0.78539816340). Wikipedia raw «Machin-like formula»: «In 1706, William Jones published a contribution from John Machin of the first 100 decimal digits».

OLD:
```
alt="THEOREM OF THE DAY: Machin’s Formula"
```
NEW:
```
alt="Ο τύπος του Machin και, από κάτω, δύο κομμάτια σχήματος με στενές κίτρινες και κόκκινες λωρίδες υπό γωνία περίπου 45°"
```
Evidence: image th5i/24_00.jpg viewed; the English title in the alt text is replaced by a description.

## 25 — Lucas
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω πρώτος \(p\) και ακέραιοι \(a\ge b\ge0\), γραμμένοι στη βάση \(p\) με ψηφία \(a_s,\ldots,a_1,a_0\) και \(b_s,\ldots,b_1,b_0\) (συμπληρώνουμε μηδενικά μπροστά, αν χρειάζεται). Τότε\[\binom ab\equiv\binom{a_s}{b_s}\cdots\binom{a_1}{b_1}\binom{a_0}{b_0}\pmod p,\]όπου ένας παράγοντας είναι 0 όταν \(b_i\gt a_i\).</div><div style="text-align: justify;">Παράδειγμα με \(p=11\), \(a=2528646\) και \(b=675471\). Στη βάση 11 τα ψηφία του \(a\) είναι \(1,4,7,7,8,9,10\) και του \(b\) είναι \(0,4,2,1,5,4,5\). Άρα\[\begin{aligned}\binom{2528646}{675471}&\equiv\binom{10}5\binom94\binom85\binom71\\&\quad\cdot\binom72\binom44\binom10\\&=252\cdot126\cdot56\cdot7\cdot21\cdot1\cdot1\\&\equiv2\pmod{11}.\end{aligned}\]</div><div style="text-align: justify;">Οι κίτρινες κυψέλες στο τρίγωνο του Pascal της εικόνας είναι ακριβώς οι αριθμοί 252, 126, 56, 7, 21 και 1 που χρειάστηκαν. Ο ίδιος ο διωνυμικός συντελεστής έχει περίπου 637 χιλιάδες ψηφία.</div><div style="text-align: justify;">Το θεώρημα δημοσίευσε ο Édouard Lucas το 1878.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://theoremoftheday.org/Binomial/Lucas/TotDLucas.pdf: statement and the same example «a = 2528646 and b = 675471 … = 252 × 126 × 56 × 7 × 21 × 1 (mod 11) … = 2»; «His 1878 theorem». Computed: digits a = [1,4,7,7,8,9,10], b = [4,2,1,5,4,5]; product 261382464 ≡ 2 (mod 11); independent direct computation of the binomial mod 11 with factorials: 2; log10 of the binomial = 637357.66, i.e. about 637 thousand digits. All 13 rows of the triangle in the picture are right (row 12 up to 924). Zero convention for b_i > a_i: Wikipedia raw «Lucas's theorem».

OLD:
```
alt="THEOREM OF THE DAY: Lucas’ Theorem"
```
NEW:
```
alt="Το τρίγωνο του Pascal με εξάγωνα, σειρές 0 έως 12, με σημειωμένους τους αριθμούς 1, 7, 21, 56, 126 και 252"
```
Evidence: image th5i/25_00.jpg viewed; the English title in the alt text is replaced by a description.

## DUP 26
DELETE #26 (2139610968696636174). KEEP th1 #46 (8602953183356139259, https://www.eisatopon.gr/2026/01/lame.html): same Theorem of the Day sheet, already revised (decided in the brief; checked: the KEEP post is live and states the bound «πενταπλάσιο του πλήθους των ψηφίων»).

## 27 — Piff–Welsh
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Έστω οικογένεια υποσυνόλων ενός πεπερασμένου συνόλου \(E\). Ένα υποσύνολο του \(E\) λέγεται <b>μερικό εγκάρσιο</b> αν τα στοιχεία του μπορούν να «διαλέξουν» διαφορετικά σύνολα της οικογένειας, το καθένα ένα σύνολο που το περιέχει. Τα μερικά εγκάρσια είναι τα ανεξάρτητα σύνολα ενός <b>εγκάρσιου μητροειδούς</b>.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Αν \(M\) είναι εγκάρσιο μητροειδές και \(F\) ένα σώμα, τότε το \(M\) παριστάνεται πάνω από κάποια πεπερασμένη επέκταση του \(F\): σε κάθε στοιχείο αντιστοιχεί ένα διάνυσμα, έτσι ώστε ανεξάρτητα σύνολα να είναι ακριβώς εκείνα με γραμμικώς ανεξάρτητα διανύσματα. Ειδικότερα, το \(M\) παριστάνεται πάνω από σώματα κάθε χαρακτηριστικής.</div><div style="text-align: justify;">Στην εικόνα τα σύνολα είναι \(A=\{a,c,d,e\}\), \(B=\{a,b,d,e\}\), \(C=\{b,c\}\). Το \(\{b,c,d\}\) είναι εγκάρσιο, ενώ το \(\{a,d,e\}\) όχι, γιατί κανένα στοιχείο του δεν ανήκει στο \(C\).</div><div style="text-align: justify;">Κάτω, για τα \(a,b,c,d\), τα διανύσματα\[\begin{aligned}a&=(1,1,0),& b&=(0,1,1),\\ c&=(1,0,1),& d&=(1,2,0)\end{aligned}\]δίνουν μια παράσταση πάνω από τους ρητούς. Αν βάζαμε απλώς \(d=(1,1,0)\), τα \(a,d\) θα είχαν ίδιο διάνυσμα, αν και το \(\{a,d\}\) είναι μερικό εγκάρσιο.</div><div style="text-align: justify;">Το θεώρημα απέδειξαν ο Dominic Welsh και ο διδακτορικός φοιτητής του Michael Piff το 1970.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/PiffWelsh/TotDPiffWelsh.pdf: «If M is a transversal matroid and F is a field then M is representable over some finite extension of F. In particular, M is representable over fields of any characteristic»; definition of partial transversals; «{a, d} is a partial transversal but the incidence vectors of a and d are linearly dependent»; «proved by Dominic Welsh and his DPhil student Michael Piff in 1970». Computed: determinants of the table abd: 1, −1; acd: 1, −1; bcd: 1, 1 (as in the picture); with d = (1,2,0) all 14 non-empty subsets of size ≤ 3 of {a,b,c,d} are partial transversals and have independent vectors (3×3 determinants 2, −1, −1, 3); {b,c,d} transversal, {a,d,e} not.

OLD:
```
alt="THEOREM OF THE DAY: The Piff-Welsh Theorem"
```
NEW:
```
alt="Τρία υποσύνολα του {a, b, c, d, e}, ένα εγκάρσιο σύνολο και πίνακας με διανύσματα και ορίζουσες για την παράστασή τους"
```
Evidence: image th5i/27_00.jpg viewed; the English title in the alt text is replaced by a description.

## 28 — Ταξινόμηση επιφανειών
OLD:
```
Στην Ευκλείδεια Γεωμετρία τα σχήματα μπορούν να υφίστανται μετασχηματισμούς και να θεωρούνται ισοδύναμα ή αλλιώς όμοια.&nbsp;
```
NEW:
```
Στην Ευκλείδεια Γεωμετρία δύο σχήματα λέγονται όμοια όταν το ένα προκύπτει από το άλλο με μετατόπιση, στροφή, ανάκλαση και μεγέθυνση ή σμίκρυνση.
```
Evidence: Wording: «ισοδύναμα ή αλλιώς όμοια» is wrong terminology (ισοδύναμα σχήματα = equal area in Greek school geometry); definition of similarity as in Wikipedia «Similarity (geometry)».

OLD:
```
Αντίθετα, η τοπολογία μας δίνει μια πιο χαλαρή ιδέα για την ισοδυναμία στα σχήματα. Πρόκειται να ασχοληθούμε με συμπαγείς επιφάνειες (με και χωρίς σύνορο) που έχουν επίπεδα πολυγωνικά μοντέλα, γνωστές και ως δισδιάστατες πολλαπλότητες.&nbsp;
```
NEW:
```
Η τοπολογία έχει πιο χαλαρή έννοια ισοδυναμίας: δύο επιφάνειες θεωρούνται ίδιες (ομοιομορφικές) όταν υπάρχει ανάμεσά τους αντιστοιχία ένα προς ένα και επί, συνεχής και προς τις δύο κατευθύνσεις.
```
Evidence: The post announced («Πρόκειται να ασχοληθούμε») something it never gave. Definition: the linked thesis (NTUA, K. Efthymiou, 2018), ch. 3: «δυο επιφάνειες είναι ομοιομορφικές αν υπάρχει 1-1, συνεχής και επί απεικόνιση με συνεχή αντίστροφη».

OLD:
```
είναι ο κλάδος των μαθηματικών που ασχολείται με εκείνες τις ιδιότητες των αντικειμένων που δεν επηρεάζονται όταν υφίστανται συνεχείς παραμορφώσεις.</div>
```
NEW:
```
είναι ο κλάδος των μαθηματικών που ασχολείται με εκείνες τις ιδιότητες των αντικειμένων που δεν επηρεάζονται όταν υφίστανται συνεχείς παραμορφώσεις, χωρίς σκισίματα και κολλήματα.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Κάθε συνεκτική, συμπαγής επιφάνεια χωρίς σύνορο είναι ομοιομορφική με ακριβώς μία από τις παρακάτω:<br/>1. τη σφαίρα·<br/>2. το συνεκτικό άθροισμα \(g\ge1\) τόρων, δηλαδή σφαίρα με \(g\) «χερούλια»·<br/>3. το συνεκτικό άθροισμα \(k\ge1\) προβολικών επιπέδων.</div><div style="text-align: justify;">Οι δύο πρώτες περιπτώσεις είναι οι προσανατολίσιμες επιφάνειες και η τρίτη οι μη προσανατολίσιμες. Η χαρακτηριστική Euler \(\chi=V-E+F\) είναι \(2-2g\) για \(g\) τόρους (\(g=0\) για τη σφαίρα) και \(2-k\) για \(k\) προβολικά επίπεδα. Ο προσανατολισμός και η \(\chi\) αρκούν λοιπόν για να αναγνωρίσουμε την επιφάνεια. Για παράδειγμα, ο τόρος και η φιάλη του Klein έχουν και οι δύο \(\chi=0\), αλλά μόνο ο τόρος είναι προσανατολίσιμος.</div><div style="text-align: justify;">Αν η επιφάνεια έχει σύνορο, χρειάζεται επιπλέον το πλήθος των συνιστωσών του συνόρου. Ο κύλινδρος στην αρχή της εικόνας έχει δύο και η λωρίδα του Möbius μία. Η κινούμενη εικόνα δείχνει ακόμη επιφάνεια με τρία χερούλια (\(g=3\)), τη φιάλη του Klein από ένα τετράγωνο και τον διπλό τόρο.</div>
```
Evidence: The post is titled «Το θεώρημα της ταξινόμησης» but did not state it. Wikipedia raw «Surface (topology)»: «any connected closed surface is homeomorphic to some member of one of these three families: the sphere, the connected sum of g tori for g ≥ 1, the connected sum of k real projective planes for k ≥ 1»; Euler characteristic «2 − 2g» and «2 − k»; «Euler characteristic and orientability completely classify closed surfaces»; with boundary: «classified by the orientability and Euler characteristic of the corresponding closed surface and the number of boundary components». Same statement in the linked thesis (Θεώρημα 2.4 and the remark at the end of ch. 3). GIF: 120 frames, 16 sampled across its length: cylinder and Möbius band, surface with «g=3», Klein bottle from a square, double torus Σ₂.

OLD:
```
Διαβάστε περισσότερα »
```
NEW:
```
Διαβάστε περισσότερα στη διπλωματική εργασία του Κωνσταντίνου Ευθυμίου, Ε.Μ.Π., 2018 (PDF, 43 σελίδες)
```
Evidence: Link alive (HTTP 200, application/pdf, 1.8 MB); title page: «ΤΑΞΙΝΟΜΗΣΗ ΣΥΜΠΑΓΩΝ ΕΠΙΦΑΝΕΙΩΝ ΜΕ ΒΑΣΗ ΤΗΝ ΑΠΟΔΕΙΞΗ ΤΟΥ CONWAY & ΧΡΩΜΑΤΙΣΜΟΙ ΧΑΡΤΩΝ, Διπλωματική Εργασία, ΚΩΝΣΤΑΝΤΙΝΟΣ ΕΥΘΥΜΙΟΥ, Σεπτέμβριος 2018»; pdfinfo: 43 pages.

OLD:
```
alt="Το θεώρημα της ταξινόμησης των επιφανειών"
```
NEW:
```
alt="Κινούμενη εικόνα: κύλινδρος και λωρίδα του Möbius, επιφάνεια με τρία χερούλια, φιάλη του Klein και διπλός τόρος"
```
Evidence: GIF frames viewed.

## 29 — Game of Life
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Το Παιχνίδι της Ζωής (Game of Life) του Conway μπορεί να προσομοιώσει οποιαδήποτε μηχανή Turing.</div><div style="text-align: justify;">Το παιχνίδι εξελίσσεται σε άπειρο τετραγωνικό πλέγμα. Σε κάθε βήμα, για όλα τα κελιά ταυτόχρονα:<br/>1. ένα ζωντανό κελί επιζεί αν έχει 2 ή 3 ζωντανούς γείτονες (από τους 8), αλλιώς πεθαίνει·<br/>2. ένα νεκρό κελί ζωντανεύει αν έχει ακριβώς 3 ζωντανούς γείτονες, αλλιώς μένει νεκρό.</div><div style="text-align: justify;">Στο ένθετο της εικόνας φαίνεται ένα βήμα. Τα τέσσερα κυκλωμένα κελιά έχουν, από αριστερά, 3, 1, 0 και 3 ζωντανούς γείτονες: το πρώτο επιζεί, το δεύτερο μένει νεκρό, το τρίτο πεθαίνει και το τέταρτο ζωντανεύει.</div><div style="text-align: justify;">Επάνω βλέπουμε ένα «κανόνι» (glider gun) στην αρχή και ύστερα από 90 βήματα. Κάθε 30 βήματα εκπέμπει ένα «ανεμόπτερο» (glider), μικρό σχήμα που κινείται διαγώνια· ένα από αυτά είναι το κίτρινο. Το μαύρο κελί λειτουργεί ως διακόπτης: χωρίς αυτό δεν βγαίνει κανένα ανεμόπτερο. Με συνδυασμούς τέτοιων κανονιών φτιάχνονται οι λογικές πύλες AND, OR και NOT.</div><div style="text-align: justify;">Ο John Horton Conway παρουσίασε το παιχνίδι το 1970 και δημοσίευσε απόδειξη του θεωρήματος το 1982. Το πρώτο κανόνι βρήκε ο Bill Gosper το 1970.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/Life/TotDLife.pdf: statement, rules, the four circled cells, «if it is absent no gliders emerge: the gun is ‘off’», «The gun oscillates with period 30», «introduced the Game of Life in 1970 and published a proof of Turing-completeness in 1982», «Bill Gosper, 1970». Simulated: the circled cells have 3, 1, 0, 3 live neighbours; one step of the inset gives exactly the second drawing; the 49-cell pattern extracted from the sheet gives 47, 52, 57 cells after 30, 60, 90 steps (one more 5-cell glider every 30 steps, three gliders at step 90) and, without the black cell, 49 cells every time and no glider.

OLD:
```
alt="THEOREM OF THE DAY: Turing-completeness of Conway’s Game of Life"
```
NEW:
```
alt="Κόκκινα κελιά σε πλέγματα του Παιχνιδιού της Ζωής: ένα κανόνι ανεμόπτερων πριν και μετά από 90 βήματα και, στο ένθετο, ένα βήμα"
```
Evidence: image th5i/29_00.jpg viewed; the English title in the alt text is replaced by a description.

## 30 — Lieb
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Σε τετραγωνικό πλέγμα \(n\times n\), τυλιγμένο πάνω σε τόρο, βάζουμε βέλος σε κάθε ακμή ώστε σε κάθε κορυφή να μπαίνουν δύο βέλη και να βγαίνουν δύο (προσανατολισμός Euler). Αν \(f_n\) είναι το πλήθος των τρόπων, τότε\[\lim_{n\to\infty}f_n^{1/n^2}=\left(\frac43\right)^{3/2}=\frac{8\sqrt3}9\approx1{,}5396.\]</div><div style="text-align: justify;">Κάτω αριστερά στην εικόνα είναι ένας τέτοιος προσανατολισμός για \(n=3\): ό,τι βγαίνει από μια άκρη του πλέγματος μπαίνει από την απέναντι. Πάνω αριστερά και στον τόρο φαίνεται πώς κλείνουν οι γραμμές. Οι τρόποι είναι \(f_3=148\) και \(f_6=16448400\).</div><div style="text-align: justify;">Πρόκειται για μοντέλο του πάγου σε δύο διαστάσεις. Οι κορυφές είναι άτομα οξυγόνου και κάθε βέλος που μπαίνει δείχνει ένα κοντινό υδρογόνο: δύο για κάθε οξυγόνο, όπως στο νερό. Δεξιά στην εικόνα είναι μόρια νερού μέσα σε νανοσωλήνα άνθρακα.</div><div style="text-align: justify;">Το αποτέλεσμα βρήκε ο μαθηματικός φυσικός Elliott Lieb το 1967.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/MathPhysics/Lieb/TotDLieb.pdf (rendered): «For the graph of the n × n toroidal lattice, let f_n denote the number of Eulerian orientations. Then lim f_n^(1/n²) = 8√3/9»; «an inward pointing arrow indicates a close hydrogen»; «Elliott Lieb, in 1967»; «water molecules … confined in a carbon nanotube». Computed: 8√3/9 = (4/3)^1.5 = 1.5396007178; transfer matrix f_n = 18, 148, 2970, 143224, 16448400 for n = 2…6, with f_n^(1/n²) = 2.060, 1.742, 1.648, 1.608, 1.587 (decreasing towards the limit); OEIS A054759 «%S A054759 4,18,148,2970,143224,16448400,4484823396,2901094068042, %N A054759 Number of Eulerian orientations of the n X n square lattice (with wrap-around), i.e., number of arrow configurations on n X n grid that satisfy the square ice rule.». The 3×3 orientation of the picture: 2 in, 2 out at all nine vertices, and the arrows on opposite borders agree.

OLD:
```
alt="THEOREM OF THE DAY: Lieb’s Square Ice Theorem"
```
NEW:
```
alt="Προσανατολισμός Euler σε πλέγμα 3 × 3 και πάνω σε τόρο· δεξιά, μόρια νερού μέσα σε νανοσωλήνα άνθρακα"
```
Evidence: image th5i/30_00.jpg viewed; the English title in the alt text is replaced by a description.

## 31 — Kuratowski 14
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω ένα υποσύνολο ενός τοπολογικού χώρου. Αν εφαρμόζουμε σε αυτό, όσες φορές και με όποια σειρά θέλουμε, το συμπλήρωμα \(C\) και την κλειστή θήκη \(K\), προκύπτουν το πολύ 14 διαφορετικά σύνολα (μαζί με το αρχικό).</div><div style="text-align: justify;">Η εικόνα ξεκινά από το σύνολο 1 της πραγματικής ευθείας\[(-\infty,1)\cup(1,2)\cup\bigl(\mathbb Q\cap(2,4)\bigr)\cup\{5\}.\]Με κόκκινο είναι οι ρητοί ανάμεσα στο 2 και στο 4. Εναλλάξ \(K\) και \(C\) δίνουν τα σύνολα 2 έως 7:\[\begin{aligned}&(-\infty,4]\cup\{5\},\quad(4,5)\cup(5,\infty),\\&[4,\infty),\quad(-\infty,4),\\&(-\infty,4],\quad(4,\infty).\end{aligned}\]Η κλειστή θήκη του συνόλου 7 είναι πάλι το σύνολο 4. Αν αρχίσουμε από το συμπλήρωμα του συνόλου 1, βρίσκουμε άλλα 7, άρα το 14 πραγματικά επιτυγχάνεται.</div><div style="text-align: justify;">Ο λόγος είναι ότι \(CC\) δεν αλλάζει τίποτα, \(KK=K\) και \(KCKCKCK=KCK\).</div><div style="text-align: justify;">Το θεώρημα απέδειξε ο Kazimierz Kuratowski στη διδακτορική διατριβή του (1920) και το δημοσίευσε το 1922.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Topology/Kuratowski14/TotDKuratowski14.pdf: statement «the number of different sets that may be produced is at most 14»; «(−∞, 1) ∪ (1, 2) ∪ Q(2, 4) ∪ {5}»; rules for CC, KK, KCKCKCK; «applying K to set 7 will take us back to set 4»; «proved by Kazimierz Kuratowski in his doctoral dissertation (1920)». Wikipedia raw «Kuratowski's closure-complement problem»: «first published by Kazimierz Kuratowski in 1922». Computed on the ten pieces of the line: exactly 14 different sets from the starting set; sets 2–7 as listed (and as drawn); K(set 7) = set 4.

OLD:
```
alt="THEOREM OF THE DAY: Kuratowski’s 14-Set Theorem"
```
NEW:
```
alt="Επτά αριθμημένα σύνολα στην πραγματική ευθεία, το καθένα από το προηγούμενο με κλειστή θήκη K ή συμπλήρωμα C"
```
Evidence: image th5i/31_00.jpg viewed; the English title in the alt text is replaced by a description.

## 32 — Shoelace
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω απλό πολύγωνο του επιπέδου με κορυφές \((x_0,y_0),\ldots,(x_{n-1},y_{n-1})\), γραμμένες με φορά αντίθετη των δεικτών του ρολογιού. Το εμβαδόν του είναι\[K=\frac12\sum_{i=0}^{n-1}\left(x_iy_{i+1}-x_{i+1}y_i\right),\]όπου μετά την τελευταία κορυφή ξαναπαίρνουμε την πρώτη: \((x_n,y_n)=(x_0,y_0)\).</div><div style="text-align: justify;">Για το πεντάγωνο της εικόνας ξεκινάμε από το κόκκινο βέλος: \((2,1),(5,0),(6,4),(4,2),(1,3)\). Οι πέντε διαφορές είναι\[\begin{aligned}2\cdot0-5\cdot1&=-5\\5\cdot4-6\cdot0&=20\\6\cdot2-4\cdot4&=-4\\4\cdot3-1\cdot2&=10\\1\cdot1-2\cdot3&=-5\end{aligned}\]με άθροισμα 16, άρα το εμβαδόν είναι 8.</div><div style="text-align: justify;">Έλεγχος με το θεώρημα του Pick: το πολύγωνο έχει 6 σημεία του πλέγματος στο εσωτερικό του και 6 στο σύνορο, άρα \(6+\frac62-1=8\).</div><div style="text-align: justify;">Τον τύπο περιέγραψε ο Albrecht Meister το 1769 και συνδέεται με το όνομα του Gauss. Σήμερα τον βλέπουμε και ως ειδική περίπτωση του θεωρήματος του Green.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Shoelace/TotDShoelace.pdf: statement (counterclockwise order), the same polygon «= 8», Pick «6 + 6/2 − 1 = 8», «may be attributed to Gauss (who, however, credited Albrecht Meister …)», «an application of Green’s Theorem». Wikipedia raw «Shoelace formula»: «described by Albrecht Ludwig Friedrich Meister (1724–1788) in 1769». Computed: products (0,5),(20,0),(12,16),(12,2),(1,6), half of 45 − 29 = 16 is 8; B = 6 by gcds, I = 6.

OLD:
```
alt="THEOREM OF THE DAY: The Shoelace Formula"
```
NEW:
```
alt="Μη κυρτό πεντάγωνο σε πλέγμα με τις συντεταγμένες των κορυφών του και, από κάτω, το ίδιο χωρισμένο σε τρίγωνα"
```
Evidence: image th5i/32_00.jpg viewed; the English title in the alt text is replaced by a description.

## 33 — Girard
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Σφαιρικό τρίγωνο σε σφαίρα ακτίνας \(r\), με πλευρές τόξα μέγιστων κύκλων και γωνίες \(A,B,C\) σε ακτίνια, έχει εμβαδόν\[T=r^2\,(A+B+C-\pi).\]Άρα οι γωνίες του έχουν πάντα άθροισμα μεγαλύτερο από \(\pi\), δηλαδή από \(180^\circ\).</div><div style="text-align: justify;">Παράδειγμα: τρεις μέγιστοι κύκλοι κάθετοι ανά δύο χωρίζουν τη σφαίρα σε 8 ίσα τρίγωνα με τρεις ορθές γωνίες. Το καθένα έχει εμβαδόν \(r^2\left(\frac{3\pi}2-\pi\right)=\frac{\pi r^2}2\), όσο το ένα όγδοο του \(4\pi r^2\).</div><div style="text-align: justify;">Η εικόνα δείχνει την απόδειξη. Δύο μέγιστοι κύκλοι που σχηματίζουν γωνία \(\theta\) ορίζουν έναν «μηνίσκο» με εμβαδόν \(2r^2\theta\), και απέναντί του έναν ίσο. Σε κάθε σφαίρα το κόκκινο τρίγωνο \(ABC\) συμπληρώνεται σε μηνίσκο με ένα άλλο τρίγωνο (πράσινο, κίτρινο ή μπλε). Τα τρία ζεύγη καλύπτουν όλη τη σφαίρα, αλλά μετρούν το \(ABC\) και το αντιδιαμετρικό του από τρεις φορές:\[4r^2(A+B+C)=4\pi r^2+4T.\]</div><div style="text-align: justify;">Ο Albert Girard βρήκε το θεώρημα το 1626· είχε προηγηθεί, αδημοσίευτο, ο Thomas Harriot το 1603.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Girard/TotDGirard.pdf: «T = r²(A + B + C − τ/2)», τ = 2π; «area of lune with lunar angle θ = 2r²θ»; «2L_A + 2L_B + 2L_C = 2r²τ + 4T» (= 4πr² + 4T); «appears in unpublished writings of Thomas Harriot, 1603. It was discovered independently in 1626 by Albert Girard». Wikipedia raw «Spherical trigonometry»: Girard's theorem, Harriot 1603 not published. Check: 8·(πr²/2) = 4πr²; the last formula solved for T gives r²(A+B+C−π).

OLD:
```
alt="THEOREM OF THE DAY: Girard’s Theorem"
```
NEW:
```
alt="Τρεις σφαίρες με το σφαιρικό τρίγωνο ABC κόκκινο και, σε καθεμία, ένα διαφορετικό τρίγωνο που το συμπληρώνει σε μηνίσκο"
```
Evidence: image th5i/33_00.jpg viewed; the English title in the alt text is replaced by a description.

## TITLE 17: Αναδιατάξεις χωρίς σταθερό σημείο: Γιατί η πιθανότητα τείνει στο 1/e
## TITLE 18: Μικρό θεώρημα του Fermat: Ο αριθμός aᵖ − a διαιρείται με τον πρώτο p
## TITLE 19: Τύπος του Stirling: Πόσο κοντά φτάνει στο n! η προσέγγιση √(2πn)·(n/e)ⁿ
## TITLE 20: Μέγιστη ροή και ελάχιστη τομή (Max-Flow Min-Cut): Πόσα χωράει ένα δίκτυο
## TITLE 21: Θεώρημα του Ore: Πότε ένα γράφημα έχει κύκλο Hamilton, με παράδειγμα 7 κορυφών
## TITLE 22: Κανόνας του Pascal: Απόδειξη και οι αριθμοί Fibonacci στις διαγωνίους του τριγώνου
## TITLE 23: Νόμος αδράνειας του Sylvester: Τι δεν αλλάζει σε μια τετραγωνική μορφή
## TITLE 24: Τύπος του Machin: Το π με δύο τόξα εφαπτομένης, 1/5 και 1/239
## TITLE 25: Θεώρημα του Lucas: Υπόλοιπο διωνυμικού συντελεστή με πρώτο p από τα ψηφία
## TITLE 26: Θεώρημα του Lamé: Πόσα βήματα χρειάζεται το πολύ ο αλγόριθμος του Ευκλείδη
## TITLE 27: Θεώρημα Piff–Welsh: Εγκάρσια μητροειδή που παριστάνονται με διανύσματα
## TITLE 28: Θεώρημα ταξινόμησης των επιφανειών: Σφαίρα, τόροι και προβολικά επίπεδα
## TITLE 29: Παιχνίδι της Ζωής του Conway: Μπορεί να προσομοιώσει κάθε μηχανή Turing
## TITLE 30: Θεώρημα του Lieb για τον τετραγωνικό πάγο: Η σταθερά 8√3/9 και τα βέλη σε πλέγμα
## TITLE 31: Θεώρημα των 14 συνόλων του Kuratowski: Κλειστή θήκη και συμπλήρωμα
## TITLE 32: Τύπος των κορδονιών: Εμβαδόν πενταγώνου με κορυφές (2,1), (5,0), (6,4), (4,2), (1,3)
## TITLE 33: Θεώρημα του Girard: Το εμβαδόν σφαιρικού τριγώνου από τις γωνίες του

## UNVERIFIED
None.

## NOTES
- #10/#21 Ore: keep both. #21 has its own picture, a 7-vertex graph that satisfies the condition (checked pair by pair); #10 is the Theorem of the Day sheet.
- #17: the sheet is «A Theorem of Leonhard Euler… and one of Alfréd Rényi»; the picture belongs to both theorems. The crop cuts off one vertex at the top edge, so the PDF count (29 vertices, 5 trees) is not repeated in the text. The digits of e in the picture (2.71828182845904523536…) are right.
- #22: today's PDF gives the algebraic proof in another notation; the post's picture has an older, correct version with factorials. The crop also contains cut-off lines of English text at its right edge (cosmetic).
- #24: also about Machin: 2309074645024300716 (pi2) and 2766023823018248128 (pi3), different content; keep all. The raw file of the pi2 post says that Machin himself published in 1706; the sources say William Jones published it (I did not check whether the live version was corrected since).
- #29: the arrow «102» in the picture is not explained in the post. On an unbounded grid my simulation does not settle 102 steps after the second drawing (it settles after 198) and ends in a different pattern from the one drawn. The PDF's sentence about it is therefore doubtful and was left out. It does not affect the theorem.
- #31: 2084439715170086131 (th3) is the other Kuratowski theorem (planar graphs); no duplicate.
- #32: 3093005963739817080 and 6721198414186615844 treat the same formula with other examples; keep all.
- #20, #27, #33 and the others: no other post uses the same sheet (searched the PDF names in all batches).
- All 13 PDFs needed (17, 19, 20, 22–25, 27, 29–33) opened through WebFetch; none dead. #26 was not fetched (deleted post).

## DESC
- 17: Το ποσοστό των μεταθέσεων που μετακινούν όλα τα αντικείμενα τείνει στο 1/e: το πρόβλημα με τα καπέλα του Montmort και ένα παρόμοιο θεώρημα του Rényi.
- 18: Η γενική μορφή του μικρού θεωρήματος του Fermat για κάθε ακέραιο a, με παραδείγματα και με το αντιπαράδειγμα 341 για το αντίστροφο.
- 19: Η ασυμπτωτική προσέγγιση του n! και ένα τρίγωνο του Pascal υπολογισμένο με αυτήν: το 924 της σειράς n = 12 γίνεται 943.
- 20: Η μέγιστη ροή ενός δικτύου ισούται με τη χωρητικότητα της ελάχιστης τομής του: παράδειγμα όπου η ροή αυξάνεται από 9 σε 10 με τον αλγόριθμο Ford–Fulkerson.
- 21: Αν κάθε δύο μη γειτονικές κορυφές έχουν άθροισμα βαθμών τουλάχιστον n, το γράφημα έχει κύκλο Hamilton: έλεγχος σε γράφημα με 7 κορυφές.
- 22: Γιατί κάθε αριθμός στο τρίγωνο του Pascal είναι άθροισμα δύο της προηγούμενης σειράς και πώς τα διαγώνια αθροίσματα δίνουν τους αριθμούς Fibonacci.
- 23: Κάθε πραγματική τετραγωνική μορφή γράφεται ως άθροισμα και διαφορά τετραγώνων, με αμετάβλητο πλήθος προσήμων: παράδειγμα με πίνακα 3 × 3.
- 24: Ο τύπος π/4 = 4 arctan(1/5) − arctan(1/239), πόσο γρήγορα δίνει ψηφία του π και ένας συγγενικός τύπος με αριθμούς Fibonacci.
- 25: Πώς βρίσκουμε το υπόλοιπο ενός τεράστιου διωνυμικού συντελεστή με διαιρέτη πρώτο p από τα ψηφία στη βάση p: παράδειγμα με p = 11.
- 26: Ο αλγόριθμος του Ευκλείδη χρειάζεται το πολύ πέντε φορές όσα είναι τα ψηφία του μικρότερου αριθμού (θεώρημα του Lamé, 1844).
- 27: Κάθε εγκάρσιο μητροειδές παριστάνεται με διανύσματα πάνω από κάποια πεπερασμένη επέκταση οποιουδήποτε σώματος: παράδειγμα με τρία σύνολα.
- 28: Κάθε κλειστή συνεκτική επιφάνεια είναι σφαίρα, άθροισμα τόρων ή άθροισμα προβολικών επιπέδων: τη διακρίνουν ο προσανατολισμός και η χαρακτηριστική Euler.
- 29: Οι δύο κανόνες του Παιχνιδιού της Ζωής, το «κανόνι» που εκπέμπει ανεμόπτερα και γιατί με αυτά κατασκευάζεται ολόκληρος υπολογιστής.
- 30: Με πόσους τρόπους μπαίνουν βέλη σε ένα πλέγμα πάνω σε τόρο, δύο να μπαίνουν και δύο να βγαίνουν σε κάθε κορυφή: η σταθερά του Lieb.
- 31: Παίρνοντας ξανά και ξανά κλειστή θήκη και συμπλήρωμα ενός συνόλου βρίσκουμε το πολύ 14 διαφορετικά σύνολα: παράδειγμα στην πραγματική ευθεία.
- 32: Ο τύπος που δίνει το εμβαδόν κάθε απλού πολυγώνου από τις συντεταγμένες των κορυφών του, με ένα μη κυρτό πεντάγωνο και έλεγχο με το θεώρημα του Pick.
- 33: Σε σφαίρα ακτίνας r το εμβαδόν ενός σφαιρικού τριγώνου είναι r²(A + B + C − π): απόδειξη με τρία ζεύγη σφαιρικών «μηνίσκων».
