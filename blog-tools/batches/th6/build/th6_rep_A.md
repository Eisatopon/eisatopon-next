# th6 group A — posts 0–16

## 0 — Δεύτερο θεώρημα ισομορφισμών
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(G\) ομάδα, \(H\) υποομάδα της \(G\) και \(K\) κανονική υποομάδα της \(G\). Τότε το \(HK\) είναι ομάδα με κανονική υποομάδα την \(K\), η \(H\cap K\) είναι κανονική υποομάδα της \(H\) και ισχύει\[H/(H\cap K)\cong HK/K.\]Ο ισομορφισμός στέλνει το σύμπλοκο \(h(H\cap K)\) στο \(hK\).</div><div style="text-align: justify;">Η εικόνα δείχνει το γράφημα Cayley της ομάδας Frobenius \(F_{20}\), που έχει 20 στοιχεία και είναι υποομάδα της \(S_5\). Παίρνουμε \(G=S_5\), \(H=F_{20}\) και \(K=A_5\), δηλαδή τις 60 άρτιες μεταθέσεις πέντε στοιχείων.</div><div style="text-align: justify;">Εδώ \(HK=S_5\), οπότε το πηλίκο \(HK/K\) έχει \(120/60=2\) στοιχεία. Η \(H\cap K\) αποτελείται από τις 10 άρτιες μεταθέσεις της \(F_{20}\): στην εικόνα είναι οι κορυφές \((m,n)\) με \(m\) άρτιο. Άρα και το \(H/(H\cap K)\) έχει \(20/10=2\) στοιχεία, όπως λέει το θεώρημα.</div><div style="text-align: justify;">Στη γενική του μορφή το θεώρημα οφείλεται στην Emmy Noether (1927).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/SecondIsomorphism/TotDIsomorphism2.pdf: «Suppose H is a subgroup of group G and K is a normal subgroup of G. Then HK is a group having K as a normal subgroup, H ∩ K is a normal subgroup of H, and there is an isomorphism from H/(H ∩ K) to HK/K defined by h(H ∩ K) ↦ hK»; «H ∩ K is the ‘identity’ coset consisting of all vertices (m, n), m even»; «due in its most general form to Emmy Noether in 1927». Computed (th6A_c.py): the 20 maps i→2^m i+n mod 5 are different permutations; the even ones are exactly those with m=0,2 (10 of them); 120/60=2, 20/10=2.

OLD:
```
alt="THEOREM OF THE DAY: The Second Isomorphism Theorem"
```
NEW:
```
alt="Γράφημα Cayley της ομάδας Frobenius F₂₀: είκοσι κορυφές (m, n) σε πέντε μπλε κύκλους, ενωμένους με κόκκινα βέλη"
```
Evidence: image th6i/00_00.jpg viewed; the title in the alt text is replaced by a description.

## 1 — Ταυτότητα Euler
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν \(i^2=-1\), τότε\[e^{i\pi}=-1.\]Η εικόνα γράφει την ίδια σχέση με τη σταθερά \(\tau=2\pi\), δηλαδή \(e^{i\tau/2}=-1\).</div><div style="text-align: justify;">Προκύπτει από τον τύπο του Euler \(e^{i\theta}=\cos\theta+i\sin\theta\) για \(\theta=\pi\). Υψώνοντας στο τετράγωνο παίρνουμε \(e^{2\pi i}=1\).</div><div style="text-align: justify;">Το διάγραμμα ελέγχει αριθμητικά αυτή τη δεύτερη ισότητα με τη σειρά\[e^{2\pi i}=1+2\pi i+\frac{(2\pi i)^2}{2!}+\cdots\]Οι μαύρες τελείες είναι το πραγματικό μέρος των μερικών αθροισμάτων: \(1\), \(-18{,}74\), \(46{,}20\), \(-39{,}26\), \(20{,}99,\ldots\) και πλησιάζουν το 1.</div><div style="text-align: justify;">Οι κόκκινες τελείες πλησιάζουν το 0. Η λεζάντα τις περιγράφει ως φανταστικό μέρος των μερικών αθροισμάτων, αλλά οι τιμές τους (\(6{,}28\), \(-41{,}34\), \(81{,}61,\ldots\)) είναι οι ίδιοι οι φανταστικοί όροι της σειράς. Τα αντίστοιχα μερικά αθροίσματα είναι \(6{,}28\), \(-35{,}06\), \(46{,}55,\ldots\) και τείνουν επίσης στο 0.</div><div style="text-align: justify;">Τον γενικό τύπο δημοσίευσε ο Leonhard Euler το 1748, στο έργο του Introductio.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/EulerIdentity/TotDEulerIdentity.pdf: «e^{iτ/2} = −1», τ = 6.2831853…, «f(n), for n even (resp. odd) is the real (resp. imaginary) part of the partial sum», «Leonhard Euler’s 1748 Introductio presents the general circle identity e^{iθ} = cos θ + i sin θ». Computed (th6A_c.py): partial sums real n=0,2,4,6,8: 1, -18.74, 46.2, -39.26, 20.99; imaginary n=1,3,5: 6.28, -35.06, 46.55, n=21: 0.0. Computed (th6A_v.py): single terms n=1,3,5,7,9: 6.28, -41.34, 81.61, -76.71, 42.06. Read from the picture axis: red points about 6, -41, 82, -77, 42 = the terms, not the partial sums; black points about 1, -19, 46, -39, 21 = the partial sums.

OLD:
```
alt="THEOREM OF THE DAY: Euler’s Identity"
```
NEW:
```
alt="Διάγραμμα με μια μαύρη και μια κόκκινη καμπύλη που ταλαντώνονται και σταθεροποιούνται στο 1 και στο 0, δίπλα στον τύπο e^(iτ/2) = −1"
```
Evidence: image th6i/01_00.jpg viewed; the title in the alt text is replaced by a description.

## 2 — Lucas–Lehmer
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(p\) περιττός πρώτος και \(M_p=2^p-1\). Ορίζουμε την ακολουθία\[S_1=4,\qquad S_{i+1}=S_i^2-2,\]δηλαδή \(4,\ 14,\ 194,\ 37634,\ldots\) Ο \(M_p\) είναι πρώτος αν και μόνο αν διαιρεί τον \(S_{p-1}\).</div><div style="text-align: justify;">Για \(p=5\) έχουμε \(M_5=31\) και \(S_4=37634=31\cdot1214\), άρα ο 31 είναι πρώτος. Για \(p=11\) ο \(S_{10}\) αφήνει υπόλοιπο 1736 όταν διαιρεθεί με τον \(M_{11}=2047\), άρα ο 2047 είναι σύνθετος: \(2047=23\cdot89\). Στην πράξη κρατάμε σε κάθε βήμα μόνο το υπόλοιπο της διαίρεσης με τον \(M_p\).</div><div style="text-align: justify;">Στην εικόνα βλέπουμε τον Édouard Lucas (αριστερά) και τον Derrick H. Lehmer (δεξιά), που έδωσε το 1930 την πρώτη πλήρη απόδειξη. Οι ετικέτες δείχνουν εκθέτες \(p\) και ποιος τους μελέτησε. Οι 67 και 257 είναι δύο λάθη του Mersenne (1644): οι \(M_{67}\) και \(M_{257}\) είναι σύνθετοι.</div><div style="text-align: justify;">Το κόκκινο σήμα για πρώτο αριθμό με 24,9 εκατομμύρια ψηφία αφορά τον \(M_{82589933}\) (2018). Από τον Οκτώβριο του 2024 ο μεγαλύτερος γνωστός πρώτος είναι ο\[2^{136279841}-1,\]με 41.024.320 ψηφία (στοιχεία Δεκεμβρίου 2026).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/LucasLehmer/TotDLucas.pdf: «M_p = 2^p − 1, for p an odd prime, is itself prime if and only if it divides S_{p−1} … S1 = 4, S2 = 14, …, S_{i+1} = S_i² − 2»; «This drop never occurs for M67 and M257 — they were asserted by Mersenne to be prime, but erroneously»; «first proved rigorously in 1930 by Derrick H. Lehmer (above right)». Computed: 37634 mod 31 = 0, 37634/31 = 1214; S_10 mod 2047 = 1736; 23·89 = 2047; test True for p=5,7,61,89,107,127,521, False for 11,67,257; digits of 2^82589933−1: 24862048, of 2^136279841−1: 41024320. https://www.mersenne.org/primes/ (page time 2026-12-25): the list ends with «52* 2^136,279,841−1, 41,024,320, 2024 Oct 12, Luke Durant»; same page: M17, M19 Cataldi 1588; M31 Euler 1772; M61 Pervushin 1883; M89 Powers 1911; M107 Powers 1914; M521 Robinson 1952 = the labels of the picture.

OLD:
```
alt="THEOREM OF THE DAY: The Lucas-Lehmer Test"
```
NEW:
```
alt="Οι Édouard Lucas και Derrick Lehmer, με ετικέτες για εκθέτες πρώτων αριθμών Mersenne και τις χρονιές τους"
```
Evidence: image th6i/02_00.jpg viewed; the title in the alt text is replaced by a description.

## 3 — Green–Tao
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε θετικό ακέραιο \(k\) υπάρχουν άπειρες αριθμητικές πρόοδοι μήκους \(k\) που όλοι οι όροι τους είναι πρώτοι αριθμοί.</div><div style="text-align: justify;">Στο πλέγμα \(6\times6\) της εικόνας οι αριθμοί κάθε στήλης διαφέρουν κατά 6. Έτσι φαίνονται οι πρόοδοι \(7,\ 13,\ 19\) και \(5,\ 11,\ 17,\ 23,\ 29\).</div><div style="text-align: justify;">Στο φόντο υπάρχει ένα μεγαλύτερο πλέγμα, \(210\times210\). Το κόκκινο βέλος δείχνει 10 διαδοχικούς πρώτους με 93 ψηφία, που ο καθένας απέχει 210 από τον προηγούμενο. Τους βρήκε το 1998 ο Manfred Toplic, σε ένα πρόγραμμα με περίπου εκατό συμμετέχοντες.</div><div style="text-align: justify;">Οι Ben Green και Terence Tao ανακοίνωσαν την απόδειξη το 2004. Το θεώρημα δεν λέει ότι οι πρώτοι της προόδου είναι διαδοχικοί. Η μακρύτερη πρόοδος πρώτων που έχει βρεθεί με συγκεκριμένους αριθμούς έχει 27 όρους (στοιχεία Δεκεμβρίου 2026).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/PrimeSequences/TotDPrimeSequences.pdf: «For any positive integer k there exist infinitely many arithmetic progressions of length k consisting of prime numbers»; «The 210×210 grid … shows the record-breaking sequence of 10 consecutive primes in arithmetic progression, discovered in March 1998 by Manfred Toplic, who was part of a one hundred-strong team»; «announced in 2004, does not assert that arbitrarily long progressions of consecutive primes must exist». Computed (sympy): the PDF number has 93 digits, is prime, and the next 9 primes follow at gaps 210,…,210. Wikipedia raw «Primes in arithmetic progression»: the table «Largest known AP-k as of 2026-12» (retrieved 2026-12-13) ends at k=27; I tested its AP-27 (4361612620+174505864n)·23#+184607939: 27 primes for n=0..26, not prime for n=27.

OLD:
```
alt="THEOREM OF THE DAY: The Green–Tao Theorem on Primes in Arithmetic Progression"
```
NEW:
```
alt="Πλέγμα με τους αριθμούς 1 έως 36 όπου σημειώνονται οι πρώτοι 7, 13, 19 και 5, 11, 17, 23, 29, με φόντο ένα μεγαλύτερο πλέγμα πρώτων"
```
Evidence: image th6i/03_00.jpg viewed; the title in the alt text is replaced by a description.

## 4 — Απόσταση περιστροφής
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για \(n\ge11\), κάθε δυαδικό δέντρο με \(n\) κορυφές μετατρέπεται σε οποιοδήποτε άλλο δυαδικό δέντρο με \(n\) κορυφές με το πολύ\[2n-6\]περιστροφές. Το φράγμα δεν βελτιώνεται: για κάθε \(n\ge11\) υπάρχουν δύο δέντρα που χρειάζονται ακριβώς τόσες.</div><div style="text-align: justify;">Η περιστροφή (κάτω αριστερά) ανεβάζει μια κορυφή \(x\) στη θέση του γονέα της \(y\) και μεταφέρει ένα υποδέντρο από τη μία στην άλλη.</div><div style="text-align: justify;">Κάθε δέντρο με \(n\) κορυφές αντιστοιχεί σε έναν τριγωνισμό πολυγώνου με \(n+2\) πλευρές, και κάθε περιστροφή σε αλλαγή μιας διαγωνίου. Στην εικόνα είναι \(n=4\): βλέπουμε τους 14 τριγωνισμούς του εξαγώνου και έξι από τα 14 δέντρα. Από το δέντρο \(B\) φτάνουμε στο \(F\) με 4 περιστροφές, που είναι και η μέγιστη απόσταση για \(n=4\).</div><div style="text-align: justify;">Οι Daniel Sleator, Robert Tarjan και William Thurston απέδειξαν το φράγμα το 1988 και έδειξαν ότι είναι το καλύτερο δυνατό για αρκετά μεγάλα \(n\). Ο Lionel Pournin το απέδειξε το 2012 για κάθε \(n\ge11\).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/RotationDist/TotDRotationDistance.pdf: «Any binary tree on n vertices, n ≥ 11, may be transformed into any other using at most 2n − 6 rotations; and this bound is tight for sufficiently large n»; «Six of the 14 distinct binary trees on four vertices are shown»; «In 1988 Daniel Sleator, Robert Tarjan and William Thurston»; «Lionel Pournin proved in 2012 that this famous 1988 bound is in fact achieved for all n ≥ 11». Wikipedia raw «Rotation distance»: «at most 2n − 6 for all n ≥ 11, and some pairs of trees have exactly this distance». Computed by breadth-first search: maximum distance for n=1..8 is 0,1,2,4,5,7,9,11 (= table of the PDF); 14 trees for n=4; distance B–F = 4.

OLD:
```
alt="THEOREM OF THE DAY: The Rotation Distance Bound"
```
NEW:
```
alt="Οι 14 τριγωνισμοί του εξαγώνου ενωμένοι σε γράφημα, γύρω τους έξι δυαδικά δέντρα A έως F και τέσσερα οκτάεδρα"
```
Evidence: image th6i/04_00.jpg viewed; the title in the alt text is replaced by a description.

## 5 — Noether
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω ένα σύστημα σωματιδίων της κλασικής μηχανικής με Λαγκρανζιανή \(L\). Αν η \(L\) έχει μια συμμετρία, δηλαδή δεν μεταβάλλεται όταν αλλάζει συνεχώς κάποια παράμετρος \(s\) (\(\partial L/\partial s=0\)), τότε υπάρχει ένα αντίστοιχο μέγεθος \(C\) του συστήματος που διατηρείται:\[\frac{dC}{dt}=0.\]</div><div style="text-align: justify;">Στο παράδειγμα της εικόνας τρεις μάζες \(m_1,m_2,m_3\) κινούνται πάνω σε μια ευθεία και συνδέονται με δύο ελατήρια χωρίς μάζα, με σταθερές \(k_{12}\) και \(k_{23}\). Είναι \(L=T-V\), όπου \(T\) η κινητική ενέργεια που γράφει η εικόνα και, με \(x_i\) τις μετατοπίσεις από τη θέση ισορροπίας,\[V=\tfrac12k_{12}(x_2-x_1)^2+\tfrac12k_{23}(x_3-x_2)^2.\]</div><div style="text-align: justify;">Η \(L\) δεν εξαρτάται άμεσα από τον χρόνο, άρα διατηρείται η ολική ενέργεια \(T+V\). Επίσης δεν αλλάζει αν μετακινήσουμε και τις τρεις μάζες κατά την ίδια απόσταση, άρα διατηρείται η ορμή \(m_1\dot x_1+m_2\dot x_2+m_3\dot x_3\).</div><div style="text-align: justify;">Η Emmy Noether απέδειξε το θεώρημα λίγο μετά την άφιξή της στο Πανεπιστήμιο του Göttingen, το 1915.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/MathPhysics/Noether/TotDNoether.pdf: «Suppose a system of particles in classical mechanics exhibits some symmetry, i.e. its Lagrangian, L, is invariant under changes to some variable s, so that ∂L/∂s = 0. Then there is some associated property C of the system which is conserved: dC/dt = 0»; «one-dimensional system of massless springs … k_ij being the spring coefficients»; «time invariance ↔ conservation of energy»; «proved shortly after she took up a post (unofficial and unpaid) at Göttingen University in 1915». Computed (sympy, th6A_v.py): with this V and the equations of motion, d/dt(T+V) = 0 and d/dt(m1x1'+m2x2'+m3x3') = 0.

OLD:
```
alt="THEOREM OF THE DAY: Noether’s Symmetry Theorem"
```
NEW:
```
alt="Τρεις κύβοι με μάζες m₁, m₂, m₃ ενωμένοι με δύο ελατήρια και ο τύπος της κινητικής τους ενέργειας"
```
Evidence: image th6i/05_00.jpg viewed; the title in the alt text is replaced by a description.

## 6 — Benford
OLD:
```
<div style="text-align: justify;">Click  on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Νόμος του Benford.</b> Σε πολλές συλλογές αριθμών το πρώτο σημαντικό ψηφίο δεν είναι ομοιόμορφα κατανεμημένο. Η πιθανότητα να είναι ίσο με \(d\), όπου \(d=1,2,\ldots,9\), είναι\[P(d)=\log_{10}\left(1+\frac1d\right).\]</div><div style="text-align: justify;">Για τα ψηφία από το 1 έως το 9 βγαίνουν περίπου 30,1%, 17,6%, 12,5%, 9,7%, 7,9%, 6,7%, 5,8%, 5,1% και 4,6%.</div><div style="text-align: justify;">Το ραβδόγραμμα της εικόνας μετρά τα πρώτα ψηφία των ποσών που πληρώθηκαν από έναν τραπεζικό λογαριασμό μέσα σε έναν χρόνο. Το 1 εμφανίζεται πρώτο περίπου 150 φορές, πολύ συχνότερα από κάθε άλλο ψηφίο.</div><div style="text-align: justify;">Ο νόμος δεν ισχύει για κάθε συλλογή αριθμών. Εμφανίζεται, για παράδειγμα, όταν αναμειγνύονται δεδομένα από πολλές διαφορετικές κατανομές, όπως έδειξε ο Theodore Hill τη δεκαετία του 1990. Χρησιμοποιείται και για τον εντοπισμό πλαστών στοιχείων.</div><div style="text-align: justify;">Τον παρατήρησε ο Simon Newcomb το 1881 και τον έλεγξε με πολλά δεδομένα ο Frank Benford το 1938.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Statistics/Benford/TotDBenford.pdf: «P(1st significant digit of x = d) = log10(1 + 1/d)»; «The graph shows the number of times each digit from 1 to 9 appears as the first significant digit in the ‘Paid out’ column of a year’s worth of bank statements»; «the law does not hold for all collections of numbers»; «observed by S. Newcomb in 1881 and confirmed empirically by F. Benford in 1938 … explanation … by Theodore Hill in 1996». Wikipedia raw «Benford's law»: «In 1995, Ted Hill proved the result about mixed distributions» (hence «δεκαετία του 1990»); 1881 and 1938 confirmed. Computed: 30.1, 17.6, 12.5, 9.7, 7.9, 6.7, 5.8, 5.1, 4.6 (sum of probabilities 1.0). First bar of the picture reads about 153.

OLD:
```
alt="THEOREM OF THE DAY: Benford’s Law"
```
NEW:
```
alt="Απόσπασμα κινήσεων τραπεζικού λογαριασμού και ραβδόγραμμα με τη συχνότητα των πρώτων ψηφίων 1 έως 9"
```
Evidence: image th6i/06_00.jpg viewed; the title in the alt text is replaced by a description.

## 7 — Σύνολα χωρίς αθροίσματα
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Ένα μη κενό υποσύνολο \(S\) μιας ομάδας λέγεται <i>χωρίς αθροίσματα</i> (sum-free) αν το γινόμενο \(ab\) δεν ανήκει στο \(S\) για κανένα ζεύγος στοιχείων \(a,b\in S\), ούτε για \(a=b\). Λέγεται <i>μέγιστο</i> αν δεν μπορεί να μεγαλώσει χωρίς να χάσει την ιδιότητα.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(S\) ένα μέγιστο σύνολο χωρίς αθροίσματα σε μια ομάδα \(G\) και \(H\) η υποομάδα που παράγει. Αν κανένα γνήσιο υποσύνολο του \(S\) δεν παράγει την \(H\), τότε\[|S|\le2.\]</div><div style="text-align: justify;">Η εικόνα δείχνει στροφές του κανονικού τετραέδρου με κορυφές \(p,q,r,s\): μισή στροφή γύρω από άξονα που ενώνει τα μέσα δύο απέναντι ακμών (αριστερά) και στροφή κατά 120° γύρω από άξονα που περνά από μια κορυφή και την απέναντι έδρα (δεξιά). Οι στροφές είναι συνολικά 12.</div><div style="text-align: justify;">Παράδειγμα: το \(S=\{(p\,r\,s),\ (p\,q)(r\,s),\ (p\,s)(q\,r)\}\) είναι μέγιστο χωρίς αθροίσματα και παράγει και τις 12 στροφές. Έχει τρία στοιχεία, άρα κάποιο περισσεύει: αρκούν τα \((p\,r\,s)\) και \((p\,q)(r\,s)\).</div><div style="text-align: justify;">Το αποτέλεσμα δημοσίευσαν οι Michael Giudici και Sarah Hart το 2009.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/SumFree/TotDSumFree.pdf: «unless |S| ≤ 2, S cannot be both maximally sum-free and minimal with respect to generating H»; example S = {(p r s), (p q)(r s), (p s)(q r)}, «this whole group may be generated by the set {(p r s), (p q)(r s)}». Second source, abstract of Giudici–Hart, https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1r59 : «Let G be a group and S a non-empty subset of G. If ab ∉ S for any a, b ∈ S, then S is called sum-free. We show that if S is maximal by inclusion and no proper subset generates ⟨S⟩ then |S| ≤ 2» (published 2009-05-11). Computed (th6A_a4.py): 12 rotations (3 of order 2, 8 of order 3, identity); S is sum-free, maximal, generates 12 elements, the two named elements also generate 12; among all 50 maximal sum-free sets of the group none is a minimal generating set (all have 3 or 4 elements).

OLD:
```
alt="THEOREM OF THE DAY: A Theorem on Maximal Sum-Free Sets in Groups"
```
NEW:
```
alt="Δύο τετράεδρα με άξονες στροφής και ένα διάγραμμα με το σύνολο S μέσα στην υποομάδα H της ομάδας G"
```
Evidence: image th6i/07_00.jpg viewed; the title in the alt text is replaced by a description.

## 8 — Cauchy
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν ένας πρώτος αριθμός \(p\) διαιρεί την τάξη μιας πεπερασμένης ομάδας \(G\), τότε η \(G\) έχει στοιχείο τάξης \(p\), δηλαδή στοιχείο \(x\ne1\) με \(x^p=1\).</div><div style="text-align: justify;">Η δεξιά πλευρά της εικόνας δίνει την απόδειξη του James McKay (1959). Παίρνουμε όλες τις διατεταγμένες \(p\)-άδες στοιχείων με\[g_1g_2\cdots g_p=1.\]Τα πρώτα \(p-1\) στοιχεία επιλέγονται ελεύθερα και το τελευταίο καθορίζεται, οπότε οι \(p\)-άδες είναι \(n^{p-1}\), όπου \(n\) η τάξη της ομάδας.</div><div style="text-align: justify;">Αν στρέψουμε κυκλικά μια τέτοια \(p\)-άδα, το γινόμενο μένει 1. Επειδή ο \(p\) είναι πρώτος, όσες δεν έχουν όλα τα στοιχεία ίσα χωρίζονται σε κλάσεις με \(p\) στοιχεία η καθεμία. Άρα και το πλήθος των λύσεων της \(x^p=1\) είναι πολλαπλάσιο του \(p\). Αφού το \(x=1\) είναι λύση, υπάρχουν και άλλες.</div><div style="text-align: justify;">Αριστερά φαίνονται τρεις στήλες του πίνακα μιας ομάδας με 10 στοιχεία, της διεδρικής. Σε αυτήν η \(x^2=1\) έχει 6 λύσεις και η \(x^5=1\) έχει 5.</div><div style="text-align: justify;">Ο Augustin-Louis Cauchy απέδειξε το θεώρημα το 1845.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/Cauchy/TotDCauchy.pdf: statement; «|X_p| = n^{p−1}», «the number of solutions of x^p = 1 must in fact be a positive multiple of p»; «dihedral group D10»; «seminal 1845 ‘Mémoire …’. The proof given above is due to James H. McKay, 1959». Wikipedia raw «Cauchy's theorem (group theory)»: same statement, references Cauchy 1845, McKay 1959. Computed (th6A_v.py): the columns t and r of the picture are involutions and tr has order 5 (dihedral group of order 10); in that group x²=1 has 6 solutions and x⁵=1 has 5.

OLD:
```
alt="THEOREM OF THE DAY: Cauchy’s Theorem in Group Theory"
```
NEW:
```
alt="Τμήμα πίνακα ομάδας με δέκα στοιχεία και κύκλος με τα στοιχεία g₁, g₂, …, g_p που έχουν γινόμενο 1"
```
Evidence: image th6i/08_00.jpg viewed; the title in the alt text is replaced by a description.

## 9 — Θεώρημα γάμου
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα του γάμου (Hall).</b> Καθεμία από \(n\) γυναίκες δηλώνει ποιους από \(n\) άνδρες δέχεται για σύζυγο, και κάθε άνδρας δέχεται όποια πρόταση του γίνει. Μπορούν να παντρευτούν όλες, με διαφορετικούς άνδρες, αν και μόνο αν για κάθε ομάδα \(X\) γυναικών οι άνδρες που αρέσουν σε τουλάχιστον μία από αυτές είναι τουλάχιστον \(|X|\).</div><div style="text-align: justify;"><b>Θεώρημα Frobenius–Kőnig.</b> Σε έναν πίνακα \(n\times n\) με στοιχεία 0 και 1 μπορούμε να διαλέξουμε \(n\) μονάδες, μία σε κάθε γραμμή και κάθε στήλη, αν και μόνο αν δεν υπάρχει υποπίνακας \(r\times s\) με μηδενικά και \(r+s\gt n\).</div><div style="text-align: justify;">Στην εικόνα είναι \(n=7\) και τα δύο θεωρήματα περιγράφουν τα ίδια δεδομένα. Στις πέντε γυναίκες a, c, e, f, g αρέσουν μόνο τέσσερις άνδρες, οι α, γ, ζ, η. Άρα δεν γίνεται να παντρευτούν όλες.</div><div style="text-align: justify;">Στον πίνακα το ίδιο εμπόδιο είναι ο κόκκινος υποπίνακας \(5\times3\) με μηδενικά: \(5+3=8\gt7\). Οι κυκλωμένες μονάδες δείχνουν ότι έξι γάμοι γίνονται.</div><div style="text-align: justify;">Ο Philip Hall δημοσίευσε το θεώρημά του το 1935. Τα ισοδύναμα αποτελέσματα των Dénes Kőnig (1916) και Georg Frobenius (1917) είναι παλαιότερα.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Marriage/TotDMarriage.pdf: both statements; «a 5 × 3 submatrix spoils things»; «by Philip Hall in 1935, and by Georg Frobenius (1917) and Dénes Kőnig (1916)». Computed from the hearts of the picture: the only groups of women that like fewer men than their number are {a,c,e,f,g} (4 men: α, γ, ζ, η) and that group together with b (5 men for 6 women); the 0-1 matrix of the picture agrees with the hearts row by row; the six circled ones a–η, b–δ, c–γ, d–ε, e–α, f–ζ are in different rows and columns. (The sixth man is labelled with ζ in the larger copy of the picture, blog post 2811130841947345345.)

OLD:
```
alt="THEOREM OF THE DAY: The Marriage Theorem"
```
NEW:
```
alt="Πίνακας με καρδιές για 7 γυναίκες και 7 άνδρες και δίπλα ο ίδιος πίνακας με 0 και 1, με κόκκινα τα μηδενικά που εμποδίζουν τους γάμους"
```
Evidence: image th6i/09_00.jpg viewed; the title in the alt text is replaced by a description.

## 10 — Ορθογώνια διαγώνια λατινικά τετράγωνα
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Σε ένα <i>διαγώνιο λατινικό τετράγωνο</i> τάξης \(n\) κάθε γραμμή, κάθε στήλη και οι δύο κύριες διαγώνιοι περιέχουν από μία φορά τους αριθμούς \(0,1,\ldots,n-1\). Δύο τέτοια τετράγωνα λέγονται <i>ορθογώνια</i> αν, όταν τα βάλουμε το ένα πάνω στο άλλο, προκύπτουν και τα \(n^2\) διαφορετικά ζεύγη αριθμών.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε θετικό ακέραιο \(n\) εκτός από τους 2, 3 και 6 υπάρχει ζεύγος ορθογώνιων διαγώνιων λατινικών τετραγώνων τάξης \(n\).</div><div style="text-align: justify;">Τα τέσσερα τετράγωνα της εικόνας είναι διαγώνια λατινικά τετράγωνα τάξης 10. Ελέγξαμε όλα τα ζεύγη: το d είναι ορθογώνιο με το a και με το b, ενώ τα υπόλοιπα τέσσερα ζεύγη δεν είναι ορθογώνια.</div><div style="text-align: justify;">Από δύο ορθογώνια τετράγωνα \(A\) και \(B\) προκύπτει μαγικό τετράγωνο, το \(A+nB\). Για παράδειγμα, το \(a+10d\) περιέχει από μία φορά τους αριθμούς \(0\) έως \(99\) και έχει μαγικό άθροισμα\[\frac{n(n^2-1)}{2}=\frac{10\cdot99}{2}=495.\]</div><div style="text-align: justify;">Η τάξη 10 ήταν η τελευταία που έμενε ανοιχτή. Την έκλεισε το 1992 μια ομάδα στην οποία συμμετείχε ο E. T. Parker.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/DDOLS/TotDDDOLS.pdf: «There exists, for every positive integer n ≠ 2, 3 or 6, a pair of orthogonal diagonal latin squares of order n»; «A + nB would make a magic square … n(n² − 1)/2»; «Parker was one of the team who, in 1992, discovered the order 10 orthogonal diagonal squares above, 10 being the last order for which existence of such pairs remained conjectural». Computed after transcribing the picture: all four squares are latin with both diagonals complete; different pairs ab 60, ac 63, ad 100, bc 61, bd 100, cd 58; a+10d has the numbers 0–99 once and all rows, columns and diagonals 495. (The PDF has a fifth square e, missing from this crop; it pairs with c: 100.)

OLD:
```
alt="THEOREM OF THE DAY: The Existence Theorem for Orthogonal Diagonal Latin Square s"
```
NEW:
```
alt="Τέσσερα έγχρωμα διαγώνια λατινικά τετράγωνα 10×10 με τις ενδείξεις a, b, c, d"
```
Evidence: image th6i/10_00.jpg viewed; the title in the alt text is replaced by a description.

## 11 — Sophomore’s dream
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Ισχύει\[\int_0^1\frac{1}{x^x}\,dx=\sum_{n=1}^{\infty}\frac{1}{n^n}.\]</div><div style="text-align: justify;">Η μπλε περιοχή της εικόνας είναι το εμβαδόν κάτω από την καμπύλη \(y=x^{-x}\) από το 0 έως το 1. Η σειρά συγκλίνει πολύ γρήγορα: οι τέσσερις πρώτοι όροι δίνουν \(1{,}29094\ldots\), ενώ η τιμή είναι \(1{,}29128599706\ldots\)</div><div style="text-align: justify;">Την ταυτότητα βρήκε ο Johann Bernoulli το 1697. Το όνομα «όνειρο του δευτεροετούς» (sophomore’s dream) είναι λογοπαίγνιο με το «όνειρο του πρωτοετούς», τη λανθασμένη εν γένει σχέση \((x+y)^n=x^n+y^n\).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Sophomore/TotDSophomore.pdf: the identity; «≈ 1.29128599706266354041»; «due (1697) to the Swiss mathematician Johann Bernoulli»; ‘freshman’s dream’. Computed (mpmath): integral and sum 1.2912859970626635404; four terms 1.290943287.

OLD:
```
alt="THEOREM OF THE DAY: The Sophomore’s Dream"
```
NEW:
```
alt="Η καμπύλη y = x^(−x) με μπλε το εμβαδόν από 0 έως 1 και ο τύπος του ολοκληρώματος μέσα σε ένα σύννεφο"
```
Evidence: image th6i/11_00.jpg viewed; the title in the alt text is replaced by a description.

## 12 — Bézout
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν \(a,b\) είναι θετικοί ακέραιοι με μέγιστο κοινό διαιρέτη \(d\), τότε υπάρχουν ακέραιοι \(u,v\) τέτοιοι ώστε\[au+bv=d.\]Τους βρίσκουμε ακολουθώντας ανάποδα τα βήματα του αλγορίθμου του Ευκλείδη.</div><div style="text-align: justify;">Για παράδειγμα, \(109\cdot(-3)+41\cdot8=1\). Άρα ο 8 είναι ο αντίστροφος του 41 modulo 109.</div><div style="text-align: justify;">Αυτό χρειάζεται στην κρυπτογράφηση ElGamal της εικόνας. Η Angela έχει μυστικό κλειδί \(K=99\) και δημοσιεύει τους αριθμούς \(p=109\), \(r=6\) και \(y=6^{99}\bmod109=68\). Ο Barack θέλει να στείλει το μήνυμα \(m=66\). Με δικό του μυστικό αριθμό \(L=55\) υπολογίζει\[\begin{aligned}s&=6^{55}\bmod109=103,\\ x&=68^{55}\bmod109=41,\\ c&=66\cdot41=2706\end{aligned}\]και στέλνει τα \(s\) και \(c\).</div><div style="text-align: justify;">Η Angela βρίσκει το ίδιο \(x\) ως \(103^{99}\bmod109=41\). Μετά πολλαπλασιάζει το \(c\) με τον αντίστροφο του 41: \(2706\cdot8\) αφήνει υπόλοιπο 66 όταν διαιρεθεί με το 109, δηλαδή το μήνυμα.</div><div style="text-align: justify;">Την ταυτότητα είχε διατυπώσει ο Bachet de Méziriac το 1624. Ο Bézout τη γενίκευσε σε πολυώνυμα.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/BezoutId/TotDBezoutId.pdf: «Let a and b be positive integers with greatest common divisor equal to d. Then there are integers u and v such that au + bv = d»; «a = 109 and b = 41 … u = −3 and v = 8»; «public key (p, r, y) based on a private key K»; «explicitly stated by Claude-Gaspard Bachet de Méziriac in 1624 … publication, in 1767, of its generalisation to polynomials». Computed: 109·(−3)+41·8 = 1; 6^99 mod 109 = 68; 6^55 mod 109 = 103; 68^55 mod 109 = 41; 66·41 = 2706; 103^99 mod 109 = 41; 2706·8 mod 109 = 66.

OLD:
```
alt="THEOREM OF THE DAY: Bezout’s Identity"
```
NEW:
```
alt="Η Angela Merkel και ο Barack Obama στα δύο άκρα και ανάμεσά τους οι υπολογισμοί της κρυπτογράφησης ElGamal"
```
Evidence: image th6i/12_00.jpg viewed; the title in the alt text is replaced by a description.

## 13 — Happy Ending
OLD:
```
<div style="text-align: justify;"><b>Theorem</b></div><div style="text-align: justify;">Among any five points in general position in the plane there are four which form the vertices of a convex quadrilateral.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Ανάμεσα σε οποιαδήποτε πέντε σημεία του επιπέδου σε γενική θέση (διαφορετικά μεταξύ τους και χωρίς τρία στην ίδια ευθεία) υπάρχουν τέσσερα που είναι κορυφές ενός κυρτού τετραπλεύρου.</div>
```
Evidence: English statement of the PDF (link below) translated; «no two points should coincide …, and no three should lie on a line».

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Απόδειξη.</b> Αν τα πέντε σημεία τα περικλείει κυρτό τετράπλευρο ή πεντάγωνο με κορυφές από τα ίδια τα σημεία, τελειώσαμε. Μένει η περίπτωση της εικόνας: τα τρία πράσινα σημεία σχηματίζουν τρίγωνο και τα άλλα δύο βρίσκονται μέσα του.</div><div style="text-align: justify;">Φέρνουμε την ευθεία των δύο εσωτερικών σημείων (διακεκομμένη). Αφήνει δύο από τις κορυφές του τριγώνου προς την ίδια πλευρά της. Αυτές και τα δύο εσωτερικά σημεία σχηματίζουν κυρτό τετράπλευρο.</div><div style="text-align: justify;">Τέσσερα σημεία δεν αρκούν: τρεις κορυφές τριγώνου και ένα εσωτερικό σημείο δεν δίνουν κυρτό τετράπλευρο. Η διακεκομμένη περνά και από ένα κόκκινο σημείο, οπότε τα δέκα σημεία της εικόνας δεν είναι όλα σε γενική θέση.</div><div style="text-align: justify;">Το πρόβλημα έθεσε η Esther Klein το 1933. Για κυρτό πεντάγωνο χρειάζονται 9 σημεία και για εξάγωνο 17. Οι Paul Erdős και George Szekeres είκασαν ότι για κυρτό \(n\)-γωνο χρειάζονται \(2^{n-2}+1\). Για \(n\ge7\) η εικασία παραμένει ανοιχτή (Δεκέμβριος 2026).</div><div style="text-align: justify;">Το όνομα «Happy Ending» το έδωσε ο Erdős, επειδή η Klein και ο Szekeres παντρεύτηκαν το 1937.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/EstherKlein/TotDEstherKlein.pdf: «When it is a triangle, as above, the line joining the two internal points … two of the triangle points are located on one side of the line»; «In the collection of 10 points … the dotted line shows that only 9 may be selected in general position»; «Esther Klein presented this result, in 1933»; «proved for n = 5 by Endre Makai and Paul Turán, and for n = 6 by Szekeres and Lindsay Peters in 2006, but is open for n > 6»; «given its name by Erdős to celebrate the happy marriage, in 1937, of Klein and Szekeres». 2^{n−2}+1 gives 9 for n=5 and 17 for n=6. Still open: Wikipedia raw «Happy ending problem» (December 2026) «It remains unproven, but less precise bounds are known»; a web search found only a new upper bound (arXiv 2611.29344, November 2026), no proof.

OLD:
```
alt="THEOREM OF THE DAY: The Happy Ending Problem"
```
NEW:
```
alt="Πέντε πράσινα σημεία, τρία ως κορυφές τριγώνου και δύο μέσα του, με διακεκομμένη ευθεία από τα δύο εσωτερικά και κόκκινα σημεία γύρω"
```
Evidence: image th6i/13_00.jpg viewed; the title in the alt text is replaced by a description.

## 14 — Παιχνίδι του ψεύτη
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Η Carole διαλέγει έναν αριθμό από τους \(0,1,\ldots,n\). Ο Paul κάνει το πολύ \(q\) ερωτήσεις της μορφής «ανήκει ο αριθμός στο σύνολο \(X\);» και η Carole απαντά «ναι» ή «όχι», αλλά έχει δικαίωμα να πει μέχρι \(k\) ψέματα. Έστω \(U_k(q)\) το μεγαλύτερο \(n\) για το οποίο ο Paul βρίσκει σίγουρα τον αριθμό.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Για σταθερό \(k\) και \(q\to\infty\) ισχύει\[U_k(q)\sim\frac{2^q}{\binom qk}.\]Στο παιχνίδι του «μισού ψεύτη», όπου τα ψέματα επιτρέπεται να είναι μόνο ψευδή «ναι», το δεξί μέλος πολλαπλασιάζεται επί \(2^k\).</div><div style="text-align: justify;">Η εικόνα δείχνει 7 ερωτήσεις που αρκούν για τους αριθμούς \(0\) έως \(15\) όταν επιτρέπεται ένα ψέμα. Στηρίζονται στο επίπεδο Fano, το σχήμα με τα επτά σημεία. Οι σωστές απαντήσεις για δύο διαφορετικούς αριθμούς διαφέρουν πάντα σε τουλάχιστον τρεις ερωτήσεις, οπότε ένα ψέμα δεν αρκεί για να τους μπερδέψει.</div><div style="text-align: justify;">Με τις απαντήσεις της εικόνας (όχι, ναι, ναι, ναι, όχι, ναι, όχι) ο αριθμός είναι ο 5 και ψέμα ήταν η τρίτη απάντηση.</div><div style="text-align: justify;">Το παιχνίδι το επινόησε ο Rényi το 1961 και το έκανε γνωστό ο Ulam. Τον τύπο βρήκε ο Joel Spencer το 1992 και την παραλλαγή του μισού ψεύτη μελέτησε αργότερα μαζί με την Ioana Dumitriu.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/InformationTheory/Liar/TotDLiar.pdf: «Carole picks a value x ∈ {0, …, n}; Paul wins if he identifies x by asking no more than q Yes-No questions … U_k(q) ∼ 2^q (q choose k)^{−1} as q → ∞, while for the Half-Liar game this must be multiplied by 2^k»; «her lies may only be Yes’s»; «first devised by Rényi in 1961 and popularised by Ulam in the 70s. Joel Spencer gave the complete asymptotic solution in 1992 and, with Ioana Dumitriu, found the … Half Liar version 10 years later». Second source: slides of J. Spencer (cs.nyu.edu/spencer/talks/cocoon03liarslides.pdf, via search): B_K(Q) ~ 2^Q/(Q choose K), A_K(Q) ~ 2^K·B_K(Q). Computed: the 16 answer patterns of the 7 questions have minimum distance 3; the answers N,Y,Y,Y,N,Y,N are within one lie only of x = 5, lie in question 3 (the first question, partly hidden in the crop, is «Is the number eight or above?» in the PDF).

OLD:
```
alt="THEOREM OF THE DAY: The Asymptotic (Half) Liar Formula"
```
NEW:
```
alt="Αρχαία αγγεία με δύο μορφές που παίζουν το παιχνίδι των ερωτήσεων, και το επίπεδο Fano με επτά σημεία"
```
Evidence: image th6i/14_00.jpg viewed; the title in the alt text is replaced by a description.

## 15 — DPRM
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Ένα σύνολο ακεραίων λέγεται <i>αναδρομικά απαριθμήσιμο</i> αν υπάρχει αλγόριθμος, που ίσως δεν τερματίζει ποτέ, ο οποίος παράγει ακριβώς τα στοιχεία του. Λέγεται <i>διοφαντικό</i> αν υπάρχει πολυωνυμική εξίσωση με ακέραιους συντελεστές\[E(d,x_1,\ldots,x_t)=0\]που έχει ακέραιες λύσεις \(x_1,\ldots,x_t\) ακριβώς όταν το \(d\) ανήκει στο σύνολο.</div><div style="text-align: justify;"><b>Θεώρημα DPRM.</b> Κάθε αναδρομικά απαριθμήσιμο σύνολο είναι διοφαντικό.</div><div style="text-align: justify;">Η εικόνα δείχνει ένα παράδειγμα. Η εξίσωση του Pell\[x^2-d(y+1)^2=1\]έχει λύση με μη αρνητικούς ακέραιους \(x,y\) ακριβώς όταν ο θετικός ακέραιος \(d\) δεν είναι τέλειο τετράγωνο. Για \(d=2\) μια λύση είναι \(x=3,\ y=1\), για \(d=3\) η \(x=7,\ y=3\) και για \(d=5\) η \(x=9,\ y=3\). Για \(d=1,4,9\) δεν υπάρχει καμία.</div><div style="text-align: justify;">Από το θεώρημα προκύπτει αρνητική απάντηση στο 10ο πρόβλημα του Hilbert: δεν υπάρχει γενικός αλγόριθμος που να αποφασίζει αν μια διοφαντική εξίσωση έχει λύση.</div><div style="text-align: justify;">Τα αρχικά σημαίνουν Davis, Putnam, Robinson και Matiyasevich. Ο τελευταίος ολοκλήρωσε την απόδειξη το 1970.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/DPRM/TotDDPRM.pdf: «Every recursively enumerable set is Diophantine»; definitions; «The famous Pell equation, for example, shows that the set of non-square integers is Diophantine»; «Martin Davis, Hilary Putnam, and Julia Robinson … and Yuri Matiyasevich who, as a PhD student in 1970». Second source: Wikipedia raw «Diophantine set»: «Hilbert's tenth problem asks for a general algorithm … Matiyasevich's result implies that no such algorithm exists»; the definition works over the integers or the natural numbers. Computed: 9−2·4=1, 49−3·16=1, 81−5·16=1; search d=1..10: solutions for 2,3,5,6,7,8,10, none for the squares 1,4,9 (x²−(ky+k)²=1 is impossible for y≥0). The solution for d=3 in the picture is right but not the smallest (x=2, y=0).

OLD:
```
alt="THEOREM OF THE DAY: The DPRM Theorem"
```
NEW:
```
alt="Οι αριθμοί 1 έως 10 ως ορθογώνια από τετραγωνάκια με διαγραμμένα τα τέλεια τετράγωνα 1, 4, 9, και η εξίσωση του Pell"
```
Evidence: image th6i/15_00.jpg viewed; the title in the alt text is replaced by a description.

## 16 — Jackson
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Σε ένα συνεκτικό γράφημα που κάθε κορυφή του έχει βαθμό 4, ένα κύκλωμα Euler (κλειστή διαδρομή που διασχίζει κάθε ακμή ακριβώς μία φορά) περνά δύο φορές από κάθε κορυφή. Έτσι χωρίζει τις τέσσερις ακμές της σε δύο ζεύγη. Αυτός ο χωρισμός λέγεται διμετάβαση (bitransition). Δύο κυκλώματα Euler είναι <i>συμβατά</i> αν σε κάθε κορυφή δίνουν διαφορετική διμετάβαση.</div><div style="text-align: justify;"><b>Θεώρημα (Jackson, 1991).</b> Ένα συνεκτικό 4-κανονικό γράφημα έχει τρία ανά δύο συμβατά κυκλώματα Euler αν και μόνο αν για κάθε σύνολο \(B\) διμεταβάσεων, το πολύ μία σε κάθε κορυφή, ισχύει\[3(\omega_B-1)\le2|B|,\]όπου \(\omega_B\) το πλήθος των συνεκτικών κομματιών στα οποία χωρίζεται το γράφημα όταν κόψουμε στα δύο τις κορυφές του σύμφωνα με το \(B\).</div><div style="text-align: justify;">Το γράφημα της εικόνας έχει 10 κορυφές και 20 ακμές. Τα (a) και (b), με κόκκινο και μπλε, είναι συμβατά κυκλώματα Euler. Οι διμεταβάσεις που απομένουν, στο (c), δεν δίνουν ένα κύκλωμα αλλά δύο: ένα εξωτερικό με 14 ακμές και ένα εσωτερικό με 6. Το (d) το διορθώνει με μια αλλαγή στην κορυφή που είναι μέσα στον διάστικτο κύκλο, και έτσι προκύπτουν τρία συμβατά κυκλώματα.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Compatible/TotDCompatible.pdf: «A connected 4-regular graph G admits three pairwise compatible Euler tours if and only if, for any set B of bitransitions, the number of components ω_B induced by splitting each vertex on B satisfies 3(ω_B − 1) ≤ 2|B|»; «the bitransitions at (c) split the graph into two separate cycles, an outer one on 14 edges and an inner one on 6 … repaired at (d) where the circled vertex has exchanged bipartitions between (a) and (c)»; «Bill Jackson’s 1991 theorem». Computed (th6A_c.py): brute force on 35 random connected 4-regular multigraphs with 3–5 vertices: condition and existence agree in all (31 yes, 4 no); the graph of the picture (10 vertices, 20 edges) has three pairwise compatible Euler tours.

OLD:
```
alt="THEOREM OF THE DAY: Jackson’s Theorem on Compatible Euler Tours"
```
NEW:
```
alt="Το ίδιο γράφημα τέσσερις φορές: κόκκινη, μπλε και πράσινη διαδρομή στα (a), (b), (c) και οι μεταβάσεις τους στο (d)"
```
Evidence: image th6i/16_00.jpg viewed; the title in the alt text is replaced by a description.

## TITLE 0: Δεύτερο θεώρημα ισομορφισμών ομάδων: H/(H∩K) ≅ HK/K και η ομάδα Frobenius F₂₀
## TITLE 1: Ταυτότητα του Euler e^(iπ) = −1: Έλεγχος με τα μερικά αθροίσματα της σειράς
## TITLE 2: Κριτήριο Lucas–Lehmer: Πώς ελέγχουμε αν ένας αριθμός Mersenne είναι πρώτος
## TITLE 3: Θεώρημα Green–Tao: Αριθμητικές πρόοδοι πρώτων αριθμών με οσοδήποτε μεγάλο μήκος
## TITLE 4: Απόσταση περιστροφής δυαδικών δέντρων: Το φράγμα 2n − 6 και οι τριγωνισμοί πολυγώνων
## TITLE 5: Θεώρημα συμμετρίας της Noether: Τι διατηρείται σε τρεις μάζες με δύο ελατήρια
## TITLE 6: Νόμος του Benford: Πόσο συχνό είναι κάθε πρώτο ψηφίο στις κινήσεις ενός λογαριασμού
## TITLE 7: Σύνολα χωρίς αθροίσματα (sum-free) σε ομάδες: Θεώρημα των Giudici και Hart
## TITLE 8: Θεώρημα Cauchy για ομάδες: Στοιχείο τάξης p όταν ο πρώτος p διαιρεί την τάξη
## TITLE 9: Θεώρημα του γάμου (Hall) και θεώρημα Frobenius–Kőnig: Παράδειγμα με πίνακα 7×7
## TITLE 10: Ορθογώνια διαγώνια λατινικά τετράγωνα: Για ποια n υπάρχουν, με παράδειγμα 10×10
## TITLE 11: Όνειρο του δευτεροετούς (sophomore’s dream): Το ολοκλήρωμα της x^(−x) και η σειρά 1/nⁿ
## TITLE 12: Ταυτότητα Bézout au + bv = ΜΚΔ(a, b): Παράδειγμα με την κρυπτογράφηση ElGamal
## TITLE 13: Θεώρημα της Esther Klein: Πέντε σημεία και ένα κυρτό τετράπλευρο, με απόδειξη
## TITLE 14: Παιχνίδι του ψεύτη: Πόσους αριθμούς ξεχωρίζουν q ερωτήσεις με το πολύ k ψέματα
## TITLE 15: Θεώρημα DPRM: Διοφαντικές εξισώσεις, αλγόριθμοι και το 10ο πρόβλημα του Hilbert
## TITLE 16: Θεώρημα Jackson: Πότε ένα 4-κανονικό γράφημα έχει τρία συμβατά κυκλώματα Euler

## DUP 11 3389635464939927841
KEEP 3389635464939927841 (batch o1, https://www.eisatopon.gr/2026/09/sophomores-dream.html, live) / DELETE #11 (8806412569704586924). Same Theorem of the Day sheet and same PDF link; the newer post has the identity, the idea of the proof, the value and the twin integral, and a larger crop of the same picture. #11 has one small picture and no text, no comments. Only the credit is worth moving to the kept post, if wanted: «Την ταυτότητα βρήκε ο Johann Bernoulli το 1697» (source: the PDF). The edits for #11 above are only a fallback in case it is kept.

## UNVERIFIED
(none)

## NOTES
- All 17 PDFs of theoremoftheday.org opened with WebFetch; no dead link.
- Same subject, KEEP BOTH (the newer posts of 9/2026 show the same picture but have no PDF link; ours, after the edits, analyses the numbers of the picture): #9 and 2811130841947345345 (Hall: general discussion, small example 3×3); #10 and 3637633088358737017 (definitions; asks as a challenge which of the squares a–e are orthogonal. #10 gives the part of the answer for a–d; the full answer is ad, bd, ce, computed); #13 and 4193547410016012479 (asks for a proof as a challenge; #13 gives it), 4597495002081050863; #14 and 7309608079327294698 (same picture, a question with answer box: how many numbers with 7 questions and one lie; #14 mentions the numbers 0 to 15). If the owner prefers one post per picture, #13 is the closest to a duplicate.
- Also same subject, different content: #1 / 2203623852897884645, 4172816014031072816, 8317695257462698319; #2 / 3863476540031487624, 1718332542184395199; #5 / 7674021849326218271 (th1), 3387026572874254574; #6 / 1358617540081188835 (a short text without formula); #12 / 294530065872111042.
- #1 error inside the picture (also in today's PDF): the caption says that the red points are imaginary parts of the partial sums, but the plotted values 6, −41, 82, −77, 42 are the single terms (2π)^n/n! with signs; the partial sums are 6.28, −35.06, 46.55, −30.16, 11.90. The black points are correct partial sums. The conclusion of the picture is not affected; the new text says it in one sentence.
- #2 the picture is an older edition («24.9-million digit»); today's PDF says 41-million. The text explains it. Pervushin's label (61, 1883) is cut off by the crop. Dates agree with mersenne.org.
- #6 personal data: the crop shows only dates (Dec 2004) and shop names of the sheet's author; no name, account number or amounts. No action needed.
- #8 «idempotent» in the PDF (for t² = e) is a slip for involution; not repeated in the Greek text.
- #14 in the crop the Fano plane covers part of the first two questions. The answer is unique also with the full text of the PDF.
- #15 the picture's solution for d = 3 (x = 7, y = 3) is correct but not the smallest (x = 2, y = 0).

## DESC
- 0: Η διατύπωση του δεύτερου θεωρήματος ισομορφισμών και εφαρμογή του στην ομάδα Frobenius με 20 στοιχεία μέσα στη συμμετρική ομάδα S₅.
- 1: Η ταυτότητα του Euler και ένα διάγραμμα που δείχνει πώς συγκλίνει στο 1 η σειρά για το e^(2πi), με τις πρώτες τιμές της.
- 2: Το κριτήριο που ελέγχει αν ο 2^p − 1 είναι πρώτος, με παραδείγματα για p = 5 και p = 11 και τον μεγαλύτερο γνωστό πρώτο.
- 3: Υπάρχουν πρόοδοι πρώτων με όσους όρους θέλουμε: η διατύπωση του θεωρήματος, παραδείγματα σε πλέγμα και τα σημερινά ρεκόρ.
- 4: Πόσες περιστροφές χρειάζονται για να μετατρέψουμε ένα δυαδικό δέντρο σε άλλο, και η σχέση με τους τριγωνισμούς ενός πολυγώνου.
- 5: Κάθε συμμετρία της Λαγκρανζιανής αντιστοιχεί σε ένα μέγεθος που διατηρείται: παράδειγμα με μάζες, ελατήρια, ενέργεια και ορμή.
- 6: Ο τύπος του Benford για το πρώτο ψηφίο, οι πιθανότητες για τα ψηφία 1 έως 9 και ένα παράδειγμα από τραπεζικές κινήσεις ενός έτους.
- 7: Τι είναι ένα μέγιστο σύνολο χωρίς αθροίσματα σε ομάδα και πότε παράγει μια υποομάδα οικονομικά, με παράδειγμα από το τετράεδρο.
- 8: Το θεώρημα του Cauchy για τις πεπερασμένες ομάδες και η σύντομη απόδειξη του McKay με κυκλικές μεταθέσεις μιας p-άδας.
- 9: Πότε μπορούν να παντρευτούν όλοι σύμφωνα με τις προτιμήσεις τους: το θεώρημα του Hall και η μορφή του με πίνακες από 0 και 1.
- 10: Για ποιες τάξεις υπάρχουν ορθογώνια διαγώνια λατινικά τετράγωνα και πώς δίνουν ένα μαγικό τετράγωνο 10×10 με άθροισμα 495.
- 11: Το ολοκλήρωμα της x^(−x) από 0 έως 1 ισούται με το άθροισμα των 1/nⁿ: η ταυτότητα του Johann Bernoulli και η αριθμητική τιμή της.
- 12: Η ταυτότητα του Bézout και η χρήση της στην αποκρυπτογράφηση ενός μηνύματος ElGamal, με όλους τους υπολογισμούς modulo 109.
- 13: Ανάμεσα σε πέντε σημεία σε γενική θέση υπάρχουν τέσσερα που σχηματίζουν κυρτό τετράπλευρο: απόδειξη και ιστορία του ονόματος.
- 14: Πώς βρίσκουμε έναν αριθμό με ερωτήσεις ναι ή όχι όταν επιτρέπονται ψέματα: ο ασυμπτωτικός τύπος και στρατηγική με 7 ερωτήσεις.
- 15: Κάθε αναδρομικά απαριθμήσιμο σύνολο είναι διοφαντικό: τι σημαίνει το θεώρημα, με παράδειγμα την εξίσωση του Pell.
- 16: Η συνθήκη του Jackson για τρία ανά δύο συμβατά κυκλώματα Euler σε γράφημα με όλες τις κορυφές βαθμού 4, με παράδειγμα.
