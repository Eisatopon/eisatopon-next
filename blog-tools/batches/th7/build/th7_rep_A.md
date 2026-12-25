# th7 group A — posts 0–15

## 0 — Τέλεια γραφήματα
OLD:
```
<div style="text-align: justify;">Click <a href="https://www.theoremoftheday.org/CombinatorialTheory/SPGT/TotDSPGT.pdf">here</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Ορισμός.</b> Ένα γράφημα \(G\) λέγεται τέλειο όταν, σε κάθε επαγόμενο υπογράφημά του \(H\), ο χρωματικός αριθμός \(\chi(H)\) είναι ίσος με το μέγεθος \(\omega(H)\) της μεγαλύτερης κλίκας (του μεγαλύτερου συνόλου κορυφών που ενώνονται όλες μεταξύ τους).</div><div style="text-align: justify;"><b>Θεώρημα.</b> Ένα πεπερασμένο γράφημα \(G\) είναι τέλειο αν και μόνο αν ούτε το \(G\) ούτε το συμπλήρωμά του \(\overline G\) περιέχει ως επαγόμενο υπογράφημα κύκλο περιττού μήκους \(\ge5\).</div><div style="text-align: justify;">Για παράδειγμα, ο κύκλος \(C_5\) δεν είναι τέλειος: \(\omega(C_5)=2\), ενώ \(\chi(C_5)=3\).</div><div style="text-align: justify;">Στην εικόνα, έξι σταθμοί τρένων είναι οι κορυφές και οι γραμμές που τους συνδέουν είναι οι ακμές. Οι πράσινες ελλείψεις δείχνουν τις πέντε μέγιστες κλίκες: \(\{1,2,3\}\), \(\{4,5,6\}\), \(\{1,4\}\), \(\{2,5\}\) και \(\{3,6\}\). Το γράφημα είναι τέλειο, με \(\chi=\omega=3\).</div><div style="text-align: justify;">Την εικασία διατύπωσε ο Claude Berge στις αρχές της δεκαετίας του 1960. Την απόδειξη ανακοίνωσαν το 2002 οι Chudnovsky, Robertson, Seymour και Thomas.</div><div style="text-align: justify;">Το θεώρημα παρουσιάζεται στη σελίδα <a href="https://www.theoremoftheday.org/CombinatorialTheory/SPGT/TotDSPGT.pdf">Theorem of the Day (PDF, στα αγγλικά)</a>.</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/SPGT/TotDSPGT.pdf: «A graph G is perfect if and only if neither G nor its complement contains an induced odd circuit of length ≥ 5»; definition of perfect graph as given there; «conjecture … from 1960». Wikipedia raw «Strong perfect graph theorem»: «conjectured by Claude Berge in 1961», proof 2002 (published Annals 2006), Chudnovsky, Robertson, Seymour, Thomas; hence «αρχές της δεκαετίας του 1960». Computed (networkx/brute force on all induced subgraphs): the graph of the picture is perfect, maximal cliques 14, 25, 36, 123, 456, ω=3; C5: ω=2, χ=3.

OLD:
```
alt="THEOREM OF THE DAY: The Strong Perfect Graph Theorem"
```
NEW:
```
alt="Σταθμοί τρένων με γραμμές ανάμεσά τους και το αντίστοιχο γράφημα με έξι κορυφές και πέντε κλίκες σε πράσινες ελλείψεις"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 1 — Borsuk–Ulam
OLD:
```
<div style="text-align: justify;">Κάντε κλικ <a href="https://www.theoremoftheday.org/Topology/BorsukUlam/TotDBorsukUlam.pdf">εδώ</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(f:S^n\to\mathbb R^n\) συνεχής απεικόνιση της \(n\)-διάστατης σφαίρας. Τότε υπάρχει σημείο \(x\in S^n\) με\[f(x)=f(-x),\]δηλαδή δύο αντιδιαμετρικά σημεία που απεικονίζονται στο ίδιο σημείο του \(\mathbb R^n\).</div><div style="text-align: justify;">Για \(n=2\) η σφαίρα είναι η επιφάνεια της Γης και η \(f\) δίνει δύο μεγέθη που μεταβάλλονται συνεχώς, όπως η θερμοκρασία και η υγρασία. Κάθε στιγμή υπάρχουν λοιπόν δύο αντίποδες όπου και τα δύο μεγέθη έχουν τις ίδιες τιμές.</div><div style="text-align: justify;">Το κίτρινο βέλος της εικόνας δείχνει περιοχή κοντά στην Punta Arenas της Χιλής. Οι αντίποδες της πόλης βρίσκονται στη Σιβηρία, περίπου 180 km από το Ουλάν Ουντέ. Εκεί η πρόγνωση του πίνακα για τις 29 Αυγούστου 2008 ήταν 6 έως 19 °C, ενώ στην Punta Arenas ήταν −3 έως 1 °C (στοιχεία του PDF). Το θεώρημα δεν λέει ότι κάθε ζεύγος αντιπόδων έχει ίδιο καιρό: εξασφαλίζει ότι υπάρχει ένα τέτοιο ζεύγος, χωρίς να λέει ποιο.</div><div style="text-align: justify;">Η πρώτη απόδειξη δημοσιεύτηκε από τον Karol Borsuk το 1933. Ο ίδιος απέδωσε τη διατύπωση στον Stanisław Ulam.</div><div style="text-align: justify;">Το θεώρημα παρουσιάζεται στη σελίδα <a href="https://www.theoremoftheday.org/Topology/BorsukUlam/TotDBorsukUlam.pdf">Theorem of the Day (PDF, στα αγγλικά)</a>.</div>
```
Evidence: PDF https://www.theoremoftheday.org/Topology/BorsukUlam/TotDBorsukUlam.pdf: «Let f : S^n → R^n be a continuous map. Then some pair of antipodal points on S^n is mapped by f to the same point»; tables: Ulan Ude 29 Aug 6/19, Punta Arenas 29 Aug −3/1 °C. Wikipedia raw «Borsuk–Ulam theorem»: «The first proof was given by Karol Borsuk (1933), where the formulation of the problem was attributed to Stanisław Ulam». Computed with the coordinates of Wikipedia (53°9′45″S 70°54′29″W; 51°50′N 107°36′E): the antipode of Punta Arenas is 179 km from Ulan-Ude.

OLD:
```
alt="THEOREM OF THE DAY: The Borsuk-Ulam Theorem"
```
NEW:
```
alt="Χάρτες της κεντρικής Ασίας και της νότιας Χιλής με βέλος κοντά στην Punta Arenas και πίνακας πρόγνωσης καιρού"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 2 — Διακριτός μετασχηματισμός Fourier
OLD:
```
<div class="separator" style="clear: both; text-align: left;"><a href="https://en.wikipedia.org/wiki/Discrete_Fourier_transform" rel="nofollow">Discrete Fourier Transform (DFT)</a></div>
```
NEW:
```
<div style="text-align: justify;"><b>Ορισμός.</b> Ο διακριτός μετασχηματισμός Fourier (DFT) μιας πεπερασμένης ακολουθίας \(x(0),x(1),\ldots,x(N-1)\) είναι η ακολουθία\[X(\omega_k)=\sum_{n=0}^{N-1}x(n)\,e^{-\frac{2\pi i}{N}kn},\]με \(k=0,1,\ldots,N-1\) και \(\omega_k=\frac{2\pi k}{N}\).</div><div style="text-align: justify;">Η \(X\) λέγεται φάσμα της \(x\). Ο αριθμός \(X(\omega_k)\) είναι γενικά μιγαδικός και δείχνει πόσο και με ποια φάση συμμετέχει στην \(x\) η συχνότητα \(\omega_k\).</div><div style="text-align: justify;">Από το φάσμα βρίσκουμε ξανά την αρχική ακολουθία με τον αντίστροφο μετασχηματισμό:\[x(n)=\frac1N\sum_{k=0}^{N-1}X(\omega_k)\,e^{\frac{2\pi i}{N}kn}.\]</div><div style="text-align: justify;"><b>Παράδειγμα.</b> Για \(N=4\) και \(x=(1,2,3,4)\) είναι \(e^{-\frac{2\pi i}{4}}=-i\), οπότε\[\begin{aligned}X(\omega_0)&=1+2+3+4=10,\\X(\omega_1)&=1-2i-3+4i=-2+2i,\\X(\omega_2)&=1-2+3-4=-2,\\X(\omega_3)&=1+2i-3-4i=-2-2i.\end{aligned}\]</div><div style="text-align: justify;">Περισσότερα στη <a href="https://en.wikipedia.org/wiki/Discrete_Fourier_transform" rel="nofollow">Wikipedia (στα αγγλικά)</a>.</div>
```
Evidence: the definition is the one of the picture; inverse with factor 1/N: Wikipedia raw «Discrete Fourier transform» («The inverse transform is given by … 1/N»). numpy: fft([1,2,3,4]) = [10, −2+2i, −2, −2−2i], ifft returns [1,2,3,4]. The caption stood inside a separator div; it is moved to normal divs.

OLD:
```
alt="Discrete Fourier Transform (DFT)"
```
NEW:
```
alt="Ο τύπος ορισμού του διακριτού μετασχηματισμού Fourier: άθροισμα των x(n) επί εκθετικούς παράγοντες, για k από 0 έως N−1"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 3 — Dixon / Netto
OLD:
```
<div style="text-align: justify;">Κάντε κλικ <a href="https://www.theoremoftheday.org/GroupTheory/Netto/TotDNetto.pdf">εδώ</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Διαλέγουμε τυχαία και ανεξάρτητα δύο μεταθέσεις του \(\{1,2,\ldots,n\}\). Η πιθανότητα να παράγουν τη συμμετρική ομάδα \(S_n\) ή την εναλλάσσουσα ομάδα \(A_n\) τείνει στο 1 όταν \(n\to\infty\).</div><div style="text-align: justify;">Η \(S_n\) περιέχει και τις \(n!\) μεταθέσεις και η \(A_n\) τις \(\frac{n!}{2}\) άρτιες. Οι δύο μεταθέσεις είναι και οι δύο άρτιες με πιθανότητα \(\frac14\), άρα στο όριο παράγουν την \(A_n\) με πιθανότητα \(\frac14\) και την \(S_n\) με πιθανότητα \(\frac34\).</div><div style="text-align: justify;">Οι πίνακες της εικόνας δείχνουν όλα τα ζεύγη για \(n=3\) και \(n=4\). Κόκκινα είναι όσα παράγουν την \(A_n\), μπλε όσα παράγουν την \(S_n\) και κίτρινα όσα αφήνουν ακίνητο ένα κοινό σημείο. Τα άσπρα είναι όλα τα υπόλοιπα.</div><div style="text-align: justify;">Για \(n=3\): 8 κόκκινα, 18 μπλε, 10 κίτρινα, άρα ποσοστό \(\frac{26}{36}\approx72\%\).</div><div style="text-align: justify;">Για \(n=4\): 96 κόκκινα, 216 μπλε, 123 κίτρινα, 141 άσπρα, άρα ποσοστό \(\frac{312}{576}\approx54\%\).</div><div style="text-align: justify;">Την εικασία έκανε ο Eugen Netto το 1882 και την απέδειξε ο John D. Dixon το 1969. Το 1989 ο László Babai έδειξε, με την ταξινόμηση των πεπερασμένων απλών ομάδων, ότι η πιθανότητα είναι \(1-\frac1n+O\left(\frac1{n^2}\right)\).</div><div style="text-align: justify;">Το θεώρημα παρουσιάζεται στη σελίδα <a href="https://www.theoremoftheday.org/GroupTheory/Netto/TotDNetto.pdf">Theorem of the Day (PDF, στα αγγλικά)</a>.</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/Netto/TotDNetto.pdf: «Two random permutations of {1, . . . , n} generate either the symmetric group S_n or the alternating group A_n with probability tending to 1»; Netto 1882, Dixon 1969, Babai 1989 «1 − 1/n + O(1/n²)». Second source arXiv 1611.02501: «Dixon (1969) proved that p(S_n) approaches 1 … conjectured p(S_n)=1−1/n+o(1/n). This conjecture was verified by Babai (1989), using the Classification of Finite Simple Groups». Brute force over all pairs: n=3: A3 8, S3 18, common fixed point 10, rest 0 (of 36); n=4: A4 96, S4 216, yellow 123, white 141 (of 576). The colours of the 24×24 table in the image were counted by pixel sampling: red 96, blue 216, yellow 123, white 141 – identical.

OLD:
```
alt="THEOREM OF THE DAY: Netto’s Conjecture (Dixon’s Theorem)"
```
NEW:
```
alt="Δύο χρωματιστοί πίνακες με όλα τα ζεύγη μεταθέσεων των ομάδων S₃ και S₄ σε κόκκινο, μπλε, κίτρινο και άσπρο"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 4 — Brun
OLD:
```
<div style="text-align: justify;">Κάντε κλικ <a href="https://www.theoremoftheday.org/NumberTheory/Brun/TotDBrun.pdf">εδώ</a>.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Το άθροισμα των αντιστρόφων των δίδυμων πρώτων, δηλαδή των πρώτων που διαφέρουν κατά 2, είναι πεπερασμένο:\[\begin{aligned}B_2={}&\left(\tfrac13+\tfrac15\right)+\left(\tfrac15+\tfrac17\right)\\&+\left(\tfrac1{11}+\tfrac1{13}\right)+\cdots\end{aligned}\]</div><div style="text-align: justify;">Αντίθετα, το άθροισμα των αντιστρόφων όλων των πρώτων απειρίζεται, όπως έδειξε ο Euler. Το θεώρημα δεν απαντά αν τα ζεύγη δίδυμων πρώτων είναι άπειρα. Αν το άθροισμα απειριζόταν, θα ήταν σίγουρα άπειρα.</div><div style="text-align: justify;">Η εικόνα δείχνει τα δύο αθροίσματα για τους πρώτους 10.000 πρώτους αριθμούς (ο οριζόντιος άξονας μετρά το πλήθος των πρώτων). Η μαύρη καμπύλη, των δίδυμων, φτάνει περίπου στο 1,67 με 1.270 ζεύγη, από το \((3,5)\) έως το \((104681,104683)\). Η μπλε, όλων των περιττών πρώτων, φτάνει περίπου στο 2,21 και συνεχίζει να ανεβαίνει χωρίς όριο.</div><div style="text-align: justify;">Η κόκκινη διακεκομμένη γραμμή είναι η σταθερά του Brun, \(B_2\approx1{,}90216058\). Η τιμή αυτή είναι εκτίμηση των Sebah και Demichel (2002) από τους δίδυμους πρώτους έως το \(10^{16}\). Αποδεδειγμένα ισχύει \(1{,}83\lt B_2\lt2{,}347\).</div><div style="text-align: justify;">Το θεώρημα απέδειξε ο Νορβηγός Viggo Brun το 1919.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/Brun/TotDBrun.pdf: statement, «first 10^4 primes», «the final pair included is 104681,104683», Sebah 1.90216 05831 04, paper of 1919, Euler. (The PDF counts 1/5 once in the title; «it is more common today to begin the sum 1/3 + 1/5 + 1/5 + 1/7», which is the version of the constant 1.902….) Computed over the first 10000 primes (last 104729): 1270 pairs, sum 1.6736968799 with 5 twice; sum of reciprocals of the odd primes 2.2092582488 (2.709 with the 2, so the blue curve starts from 3). Wikipedia raw «Brun's theorem»: «2002 1.902160583104 … Sebah and Demichel … based on extrapolation from the sum 1.830484424658»; «Crandall and Pomerance have shown unconditionally that B2 < 2.347».

OLD:
```
alt="THEOREM OF THE DAY: Brun's Theorem"
```
NEW:
```
alt="Γραφική παράσταση των μερικών αθροισμάτων των αντιστρόφων των πρώτων (μπλε) και των δίδυμων πρώτων (μαύρη) με τη σταθερά του Brun"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 5 — Κύκλοι του Descartes
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν τέσσερις κύκλοι εφάπτονται ανά δύο σε έξι διαφορετικά σημεία και έχουν καμπυλότητες \(b_1,b_2,b_3,b_4\), τότε\[\begin{aligned}&b_1^2+b_2^2+b_3^2+b_4^2\\&\quad=\tfrac12(b_1+b_2+b_3+b_4)^2.\end{aligned}\]</div><div style="text-align: justify;">Καμπυλότητα είναι το αντίστροφο της ακτίνας, \(b=\frac1r\). Έχει αρνητικό πρόσημο όταν ο κύκλος περιέχει τους άλλους τρεις, και η ευθεία λογίζεται κύκλος με \(b=0\). Στην εικόνα υπάρχουν και οι τρεις περιπτώσεις:</div><div style="text-align: justify;">Θέση A, τέσσερις κύκλοι που εφάπτονται εξωτερικά, π.χ. με \(b=4,12,13,61\):\[16+144+169+3721=4050=\tfrac12\cdot90^2.\]</div><div style="text-align: justify;">Θέση B, τρεις κύκλοι μέσα σε έναν άλλο, π.χ. με \(b=-7,12,17,24\):\[49+144+289+576=1058=\tfrac12\cdot46^2.\]</div><div style="text-align: justify;">Θέση C, δύο ίσοι κύκλοι ανάμεσα σε δύο παράλληλες ευθείες, π.χ. με \(b=0,0,1,1\):\[0+0+1+1=2=\tfrac12\cdot2^2.\]</div><div style="text-align: justify;">Ο Descartes περιέγραψε τη σχέση το 1643 σε επιστολές του προς την πριγκίπισσα Ελισάβετ της Βοημίας. Το 1936 ο Frederick Soddy την έκανε ποίημα, το «The Kiss Precise», στο περιοδικό Nature. Στίχοι του φαίνονται μέσα στους μεγάλους κύκλους της εικόνας.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/DescartesCircle/TotDDescartesCircle.pdf: statement; A «radii 1/4, 1/12, 1/13 and 1/61 … 4050», B «−1/7 … 1/12, 1/17 and 1/24 … 1058», C with zero bends; Soddy, Nature 137, 1936. Computed: 90²=8100=2·4050; 46²=2116=2·1058; (0,0,1,1): 4=2·2. Wikipedia raw «Descartes's theorem»: «Descartes discussed the tangent circle problem briefly in 1643, in two letters to Princess Elisabeth of the Palatinate» (= Elisabeth of Bohemia); Soddy «published it in Nature». Six different points: excludes four circles tangent at one point, for which the relation fails (e.g. b=1,2,3,4: 30 ≠ 50).

OLD:
```
alt="THEOREM OF THE DAY: The Descartes Circle Theorem"
```
NEW:
```
alt="Εφαπτόμενοι κύκλοι και χρωματιστές σφαίρες, με τις διατάξεις A, B, C και στίχους του ποιήματος «The Kiss Precise» του Soddy"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 6 — Μέση ταχύτητα
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Σε ένα χρονικό διάστημα, ένα σώμα που κινείται με σταθερή επιτάχυνση διανύει την ίδια απόσταση με ένα σώμα που κινείται ομαλά, με την ταχύτητα που έχει το πρώτο στο μέσο του χρονικού διαστήματος.</div><div style="text-align: justify;">Αν \(v_0\) και \(v_T\) είναι η αρχική και η τελική ταχύτητα και \(T\) η διάρκεια, τότε\[s=\frac{v_0+v_T}{2}\cdot T.\]</div><div style="text-align: justify;">Στην εικόνα ο λαγός ξεκινά από την ηρεμία με επιτάχυνση \(2\ \text{m/s}^2\) (μαύρη καμπύλη, \(d=t^2\)). Στα 20 δευτερόλεπτα διανύει \(20^2=400\) μέτρα και φτάνει στο Oriel College της Οξφόρδης. Στο μέσο του χρόνου, για \(t=10\), η ταχύτητά του είναι \(2t=20\ \text{m/s}\): αυτή είναι η κλίση της κόκκινης εφαπτομένης. Η μπλε ευθεία \(d=20t\) είναι παράλληλη στην εφαπτομένη και δίνει επίσης \(20\cdot20=400\) μέτρα.</div><div style="text-align: justify;">Το θεώρημα διατυπώθηκε τον 14ο αιώνα από τους «Υπολογιστές της Οξφόρδης» στο Merton College και το απέδειξε γεωμετρικά ο Nicole Oresme. Συνδέεται στενά με τον νόμο της ελεύθερης πτώσης, που αποδίδεται συνήθως στον Γαλιλαίο.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/MertonCollege/TotDMCT.pdf: statement; «constant acceleration of 2 ms−2, from Merton College, 400 metres … to Oriel College»; tangent slope (200−0)/(15−5)=20. Computed: 20²=400=20·20; d'(10)=20. Wikipedia raw «Mean speed theorem»: «discovered in the 14th century by the Oxford Calculators of Merton College, and was proved by Nicole Oresme»; s=½(v0+vf)t; «Galileo, who is generally credited with it».

OLD:
```
alt="THEOREM OF THE DAY: Uniform acceleration distance"
```
NEW:
```
alt="Διάγραμμα απόστασης–χρόνου με την καμπύλη d = t², την εφαπτομένη της στο t = 10, την ευθεία d = 20t και το Oriel College"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 7 — Moufang–Lagrange
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν \(M\) είναι πεπερασμένος βρόχος Moufang, τότε το πλήθος των στοιχείων κάθε υποβρόχου του διαιρεί το πλήθος των στοιχείων του \(M\).</div><div style="text-align: justify;">Βρόχος (loop) είναι ένα σύνολο με πράξη που έχει ουδέτερο στοιχείο και πίνακα όπου κάθε στοιχείο εμφανίζεται μία φορά σε κάθε γραμμή και κάθε στήλη. Η πράξη δεν χρειάζεται να είναι προσεταιριστική. Ο βρόχος λέγεται Moufang αν για όλα τα \(x,y,z\)\[x\big(y(xz)\big)=\big((xy)x\big)z.\]</div><div style="text-align: justify;">Ο μπροστινός πίνακας της εικόνας είναι βρόχος με 5 στοιχεία και ουδέτερο το \(K\), αλλά όχι Moufang. Δεν είναι προσεταιριστικός:\[\begin{aligned}(E*D)*L&=W*L=E,\\E*(D*L)&=E*W=L.\end{aligned}\]Επειδή \(E*E=K\), το \(\{K,E\}\) είναι υποβρόχος με 2 στοιχεία, και το 2 δεν διαιρεί το 5. Άρα η υπόθεση Moufang χρειάζεται.</div><div style="text-align: justify;">Ο πίσω πίνακας, με 12 στοιχεία, αφορά τον μικρότερο βρόχο Moufang που δεν είναι ομάδα. Προκύπτει από την \(S_3\) και ένα νέο στοιχείο \(u\), με τους κανόνες\[\begin{gathered}g(hu)=(hg)u,\quad(gu)h=(gh^{-1})u,\\{}(gu)(hu)=h^{-1}g.\end{gathered}\]Οι υποβρόχοι του έχουν 1, 2, 3, 4, 6 ή 12 στοιχεία: όλοι διαιρέτες του 12. (Στο πάνω δεξιά τμήμα του πίνακα της εικόνας οι παράγοντες \(g,h\) έχουν μπει με αντίστροφη σειρά.)</div><div style="text-align: justify;">Το ερώτημα έμεινε ανοιχτό για δεκαετίες. Το απάντησαν γύρω στο 2003 οι Grishkov και Zavarnitsine και, ανεξάρτητα, οι Gagola και Hall.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/Loops/TotDLoops.pdf: statement, definition, identity, «(E∗D)∗L = W∗L = E , L = E∗W = E∗(D∗L)», «smallest Moufang loop that is non-associative», history. Wikipedia raw «Moufang loop»: «g(hu) = (hg)u, (gu)h = (gh^-1)u, (gu)(hu) = h^-1 g»; «The smallest nonassociative Moufang loop is M(S3,2) which has order 12»; «open question for many years … finally resolved by Grishkov and Zavarnitsine, and independently by Gagola III and Hall, in 2003». Computed: 5×5 table is a Latin square, not Moufang, {K,x} is a subloop for each x. M(S3,2) with the rules above: 0 failures of the Moufang identity, 756 non-associative triples, subloop orders 1,2,3,4,6,12. The 12×12 table of the sheet, typed literally, FAILS the Moufang identity (666 triples): its upper right block is (gh)u instead of (hg)u; with that block transposed: 0 failures. Visible in the post: row a ends with «w x».

OLD:
```
alt="THEOREM OF THE DAY: The Lagrange Property for Moufang Loops"
```
NEW:
```
alt="Χρωματιστός πίνακας πράξης ενός βρόχου με πέντε στοιχεία, μπροστά από τον πίνακα ενός βρόχου με δώδεκα στοιχεία"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 8 — Fermat σε 2 λεπτά
OLD:
```
</iframe></div></div>
```
NEW:
```
</iframe></div></div><div style="text-align: justify;"><b>Τελευταίο Θεώρημα του Fermat.</b> Για ακέραιο \(n\ge3\) δεν υπάρχουν θετικοί ακέραιοι \(x,y,z\) με\[x^n+y^n=z^n.\]</div><div style="text-align: justify;">Η πλήρης απόδειξη ολοκληρώθηκε από τον Andrew Wiles στη δεκαετία του 1990 και είναι πολύ δύσκολη. Το βίντεο του καναλιού MetaMaths (στα αγγλικά) δείχνει ότι, αν προσθέσουμε στη διατύπωση μια μικρή επιπλέον συνθήκη, η απόδειξη γίνεται σχεδόν τετριμμένη. Αυτό σημαίνει το «almost» (σχεδόν) του τίτλου του: δεν αποδεικνύεται το ίδιο το θεώρημα.</div><div style="text-align: justify;">Ένα δικό μας παράδειγμα τέτοιας συνθήκης, όχι απαραίτητα εκείνης του βίντεο, είναι η \(n\ge z\). Έστω ότι \(x^n+y^n=z^n\) με \(x\le y\). Τότε \(z\ge y+1\) και \(n\ge z\gt x\), οπότε\[\begin{aligned}z^n-y^n&\ge(y+1)^n-y^n\\&\gt n\,y^{n-1}\gt x\cdot x^{n-1}=x^n.\end{aligned}\]Αυτό αντιβαίνει στην ισότητα \(z^n-y^n=x^n\).</div>
```
Evidence: the post had only the video. YouTube oembed: «Proving Fermat' s Last Theorem (almost) in just 2 minutes !», channel MetaMaths (alive); description: «If you add a small extra condition to the statement of Fermat's Last Theorem, it becomes almost trivial!» – the condition itself is not named there, so the example is marked as our own. Example proof: (y+1)^n ≥ y^n + n y^(n−1) + 1 for n≥2 (binomial theorem); brute force z≤13, z≤n≤19: no solution.

## 9 — Friedlander–Iwaniec
OLD:
```
<a href="https://www.theoremoftheday.org/NumberTheory/FI/TotDFI.pdf">null</a>Κάντε κλικ στην εικόνα.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Υπάρχουν άπειροι πρώτοι αριθμοί της μορφής \(m^2+n^4\), όπου \(m,n\) θετικοί ακέραιοι.</div><div style="text-align: justify;">Για παράδειγμα, \(17=1^2+2^4\) και \(97=4^2+3^4\). Η δυσκολία είναι ότι οι αριθμοί αυτής της μορφής είναι πολύ αραιοί: έως το \(X\) υπάρχουν μόνο της τάξης του \(X^{3/4}\).</div><div style="text-align: justify;">Το διάγραμμα της εικόνας κατατάσσει τους πρώτους κάτω από το \(10^4\) ανάλογα με το αν γράφονται σε τέσσερις μορφές (με \(m,n\ge1\)):</div><div style="text-align: justify;">\(m^2+n^2\) (κίτρινο): 610 πρώτοι</div><div style="text-align: justify;">\(m^2+n^4\) (γαλάζιο): 121 πρώτοι</div><div style="text-align: justify;">\(m^3+2n^3\) (κόκκινο): 52 πρώτοι</div><div style="text-align: justify;">\(n^2+1\) (πράσινο): 19 πρώτοι</div><div style="text-align: justify;">Μόνο ο 17 ανήκει και στις τέσσερις:\[\begin{aligned}17&=1^2+4^2=1^2+2^4\\&=1^3+2\cdot2^3=4^2+1.\end{aligned}\]</div><div style="text-align: justify;">Οι John Friedlander και Henryk Iwaniec απέδειξαν το θεώρημα το 1997. Ο Heath-Brown έδειξε έπειτα ότι και η μορφή \(m^3+2n^3\) δίνει άπειρους πρώτους. Για τη μορφή \(n^2+1\) το ερώτημα παραμένει ανοιχτό (2026).</div><div style="text-align: justify;">Το θεώρημα παρουσιάζεται στη σελίδα <a href="https://www.theoremoftheday.org/NumberTheory/FI/TotDFI.pdf">Theorem of the Day (PDF, στα αγγλικά)</a>.</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/FI/TotDFI.pdf: «There are infinitely many prime numbers of the form m² + n⁴, for positive integers m and n»; «Venn diagram of primes less than 10^4 … Only 17 is represented by all four»; «inspiring Heath-Brown's proof that there are infinitely many primes which are sums of three cubes» (x³+2y³). Recomputed (primes < 10000, m,n≥1): m²+n² 610, m²+n⁴ 121, m³+2n³ 52, n²+1 19; regions: 466, 98, 23, 24, {277, 857, 2017, 8369}, the 19 green primes listed are exactly right. Wikipedia raw «Friedlander–Iwaniec theorem»: «roughly of the order X^(3/4)», «proved in 1997»; Wikipedia raw «Landau's problems»: «As of 2026, all four problems are unresolved» (n²+1 is the fourth). The link had the text «null».

OLD:
```
alt="THEOREM OF THE DAY: The Friedlander–Iwaniec Theorem"
```
NEW:
```
alt="Διάγραμμα Venn των πρώτων αριθμών κάτω από το 10000 που γράφονται ως m²+n², m²+n⁴, m³+2n³ και n²+1"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 10 — Cauchy–Kovalevskaya
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα</b> (γραμμική μορφή). Έστω \(k,n\ge1\), \(y=(y_1,\ldots,y_n)\) και σταθερές \(a\), \(b=(b_1,\ldots,b_n)\), \(c_{i,j}\). Έστω ακόμη ακέραιες συναρτήσεις \(f^{(0)},\ldots,f^{(k-1)}\) στο \(\mathbb C^n\) και \(h\) στο \(\mathbb C^{n+1}\), δηλαδή μιγαδικά παραγωγίσιμες παντού. Τότε η εξίσωση\[\begin{aligned}\frac{\partial^kU}{\partial x^k}={}&ax+b\cdot y+h(x,y)\\&+\sum_{\substack{0\le i\lt k\\ i+|j|\le k}}c_{i,j}\,\frac{\partial^{\,i+|j|}U}{\partial x^i\,\partial y^j}\end{aligned}\]με αρχικές συνθήκες\[\left.\frac{\partial^iU}{\partial x^i}\right|_{x=0}=f^{(i)}(y),\quad 0\le i\le k-1,\]έχει λύση \(U(x,y)\) που είναι επίσης ακέραια συνάρτηση.</div><div style="text-align: justify;">Εδώ \(j=(j_1,\ldots,j_n)\) είναι πολυδείκτης και \(|j|=j_1+\cdots+j_n\).</div><div style="text-align: justify;">Απλό παράδειγμα: η \(\frac{\partial U}{\partial x}=\frac{\partial U}{\partial y}\) με \(U(0,y)=e^y\) έχει λύση την \(U=e^{x+y}\).</div><div style="text-align: justify;">Η εικόνα δείχνει μια εξίσωση τρίτης τάξης (\(k=3\)) και τις επιφάνειες δύο αρχικών συνθηκών, \(\frac{\partial U}{\partial x}=1+y+y^2\) και \(\frac{\partial^2U}{\partial x^2}=e^y\) για \(x=0\). Το PDF προσθέτει την \(U(0,y)=0\) και δίνει ως λύση την\[U=(1+y+y^2)x+\tfrac12x^2e^y+x^3\sin^2y.\]Η αντικατάσταση δείχνει όμως ότι αυτή ικανοποιεί την τυπωμένη εξίσωση μόνο αν ο όρος \(\frac{\partial^3U}{\partial x^2\partial y}\) πάρει πρόσημο μείον και προστεθεί στο δεξί μέλος ο όρος \(2xy\).</div><div style="text-align: justify;">Ο Cauchy απέδειξε μια ειδική περίπτωση το 1842 και η Σοφία Κοβαλέφσκαγια το γενικό αποτέλεσμα το 1874. Αυτό καλύπτει και μη γραμμικές εξισώσεις με αναλυτικά δεδομένα, αλλά εξασφαλίζει λύση μόνο τοπικά.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/CauchyKovalevskaya/TotDCauchyKovalevskaya.pdf: statement as translated («has an entire solution for U»); example with U|x=0 = 0 and U = (1+y+y²)x + ½x²e^y + x³ sin² y. sympy: initial conditions of U are right, but with the printed equation the two sides differ (e.g. −14.348 at (1,1)); with −U_xxy the difference is exactly 2xy; with −U_xxy and +2xy it is 0 at all test points. Wikipedia raw «Cauchy–Kovalevskaya theorem»: «main local existence and uniqueness theorem for analytic PDEs … A special case was proven by Cauchy (1842), and the full result by Kovalevskaya (1874)».

OLD:
```
alt="THEOREM OF THE DAY: The Cauchy-Kovalevskaya Theorem"
```
NEW:
```
alt="Μια μερική διαφορική εξίσωση τρίτης τάξης και οι επιφάνειες δύο αρχικών συνθηκών της"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 11 — Μηδενική γνώση
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(x\lt y\) θετικοί ακέραιοι πρώτοι μεταξύ τους. Υπάρχει πρωτόκολλο με το οποίο ένας παντογνώστης απαντά αν ο \(y\) είναι μη τετραγωνικό υπόλοιπο \(\bmod x\), χωρίς να αποκαλύπτει τίποτε άλλο που δεν υπολογίζεται σε πολυωνυμικό χρόνο από τα \(x\) και \(y\).</div><div style="text-align: justify;">Ο \(y\) είναι μη τετραγωνικό υπόλοιπο όταν καμία τιμή \(z\) δεν δίνει \(z^2\equiv y\pmod x\).</div><div style="text-align: justify;"><b>Η ιδέα.</b> Ο Victor (ελεγκτής) διαλέγει κρυφά έναν τυχαίο \(r\), πρώτο προς τον \(x\), και στρίβει ένα νόμισμα. Στέλνει στην Peggy, που τα γνωρίζει όλα, τον \(w=r^2\) αν έρθει κορώνα ή τον \(w=r^2y\) αν έρθει γράμματα, και τη ρωτά τι έφερε το νόμισμα. Αν ο \(y\) είναι μη τετραγωνικό υπόλοιπο, η Peggy απαντά πάντα σωστά, γιατί ο \(w\) είναι τετραγωνικό υπόλοιπο μόνο στην κορώνα. Αν δεν είναι, μπορεί μόνο να μαντέψει, με πιθανότητα \(\frac12\). Σε 20 γύρους θα πετύχαινε σε όλους με πιθανότητα\[\frac1{2^{20}}=\frac1{1048576}.\]</div><div style="text-align: justify;">Για απλότητα, η εικόνα χρησιμοποιεί τετράγωνα ακεραίων αντί για τετραγωνικά υπόλοιπα, με \(y=6\) και \(r=2\): άρα \(w=4\) (H, κορώνα) ή \(w=24\) (T, γράμματα). Τα ζεύγη \((r_1,r_2)\) του πίνακα είναι πρόσθετος έλεγχος: ο Victor δείχνει ότι τηρεί το πρωτόκολλο, χωρίς να φανερώνει ποιο \(w\) έστειλε.</div><div style="text-align: justify;">Τις αποδείξεις μηδενικής γνώσης εισήγαγαν οι Goldwasser, Micali και Rackoff το 1985.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/ZeroKnowledge/TotDZeroKnowledge.pdf: statement, Basic Idea, Small Print, «1/2^20 ≈ 1 in a million», «To simplify notation …». Wikipedia raw «Zero-knowledge proof»: «first conceived in 1985 by Goldwasser, Micali, and Rackoff». Computed: all rows of the table in the image: r1², 6·r2² = (4,294), (25,96), (1,150), (9,24), (16,6); r1·4/2 and r2·24/2 = 4/84, 6/24, 8/12: all right; 2^20 = 1048576.

OLD:
```
alt="THEOREM OF THE DAY: Quadratic Nonresidue is Zero-Knowledge Provable"
```
NEW:
```
alt="Πίνακας με τα βήματα του πρωτοκόλλου: οι κρυφές επιλογές του Victor, οι ρίψεις των νομισμάτων και οι αριθμοί που δημοσιοποιεί"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 12 — Τοπικά μέγιστα
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Ορισμός.</b> Έστω \(\pi=(\pi_1,\ldots,\pi_n)\) μια μετάθεση του \(\{1,\ldots,n\}\) και \(k\ge2\). Τα \(k\)-τοπικά μέγιστα είναι οι διαφορετικές τιμές που παίρνει το μέγιστο \(k\) διαδοχικών όρων, καθώς ένα «παράθυρο» μήκους \(k\) διατρέχει τη μετάθεση.</div><div style="text-align: justify;"><b>Θεώρημα</b> (Austin, Fagen, Lehrer και Penney, 1957). Έστω \(f_k(n,m)\) το πλήθος των μεταθέσεων με ακριβώς \(m\) \(k\)-τοπικά μέγιστα και\[v(x,y)=\sum_{n,m\ge0}f_k(n,m)\,\frac{x^n}{n!}\,y^m.\]Τότε \(v(0,y)=1\) και\[\begin{aligned}\frac{\partial v}{\partial x}={}&y\,v^2+(1-y)\\&\cdot\big(1+2x+\cdots+(k-1)x^{k-2}\big).\end{aligned}\]Η πιθανότητα να υπάρχουν \(m\) τοπικά μέγιστα είναι \(\frac{f_k(n,m)}{n!}\).</div><div style="text-align: justify;">Για \(n\ge k\), το μέσο πλήθος τους είναι \(\frac{2n-k+1}{k+1}\).</div><div style="text-align: justify;">Η εικόνα δείχνει διατάξεις οκτώ καμπανών, με το πλήθος των 3-τοπικών μεγίστων τους σε κόκκινο. Στη γραμμή μέσα στο γαλάζιο πλαίσιο, 1 5 2 3 7 4 6 8, τα διαδοχικά μέγιστα είναι 5, 5, 7, 7, 7, 8, άρα υπάρχουν τρία: 5, 7 και 8.</div><div style="text-align: justify;">Από τις \(8!=40320\) μεταθέσεις, ακριβώς τρία 3-τοπικά μέγιστα έχουν οι 18816, δηλαδή ποσοστό περίπου 46,7%. Το μέσο πλήθος είναι \(\frac{14}{4}=3{,}5\).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Statistics/PermLocalMax/TotDPermLocalMax.pdf: definition, PDE (1), mean (2n−k+1)/(k+1), «published in 1957 by T.L. Austin, R.E. Fagen, T.A. Lehrer and W. F. Penney» (Wikipedia raw «Tom Lehrer»: Annals of Mathematical Statistics 28, 786–790, September 1957). Brute force: PDE and mean verified for k=2..5, n≤7. For n=8, k=3 both the enumeration of all 40320 permutations and the PDE give 2016, 18816, 16992, 2304, 192 for m=2..6 (18816/40320 = 0.4667). The PDF prints 2016, 18624, 17376, 2112, 192, which is a slip, so our numbers differ from the PDF on purpose. All 23 rows visible in the image were recomputed: red numbers right.

OLD:
```
alt="THEOREM OF THE DAY: Distribution of local maxima in random samples"
```
NEW:
```
alt="Διαδοχικές διατάξεις οκτώ καμπανών με το πλήθος των 3-τοπικών μεγίστων κάθε σειράς σε κόκκινο"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 13 — Delsarte–Goethals–Seidel
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;">Ο αριθμός επαφής \(\kappa(n)\) είναι το μέγιστο πλήθος ίσων σφαιρών του \(\mathbb R^n\) που αγγίζουν ταυτόχρονα μια ίση κεντρική σφαίρα, χωρίς να επικαλύπτονται.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(n\ge3\) και\[f(t)=\sum_{k=0}^{d}c_k\,G_k^{(n)}(t),\qquad c_k\ge0,\]όπου \(G_k^{(n)}\) τα πολυώνυμα Gegenbauer με \(G_k^{(n)}(1)=1\). Αν για κάποιο \(C\gt0\) ισχύουν</div><div style="text-align: justify;">(i) \(f(t)\le-C\) για κάθε \(t\in\left[-1,\frac12\right]\) και</div><div style="text-align: justify;">(ii) \(f(1)\le1-C\),</div><div style="text-align: justify;">τότε \(\kappa(n)\le\frac1C\).</div><div style="text-align: justify;">Για \(n=3\) τα πολυώνυμα είναι τα γνωστά πολυώνυμα Legendre. Η μέθοδος δίνει \(\kappa(3)\le13\) και όχι 12. Στον χώρο με \(n=8\) όμως δίνει το ακριβές φράγμα \(\kappa(8)\le240\), με πολυώνυμο που προκύπτει από το\[(t+1)\left(t+\tfrac12\right)^2t^2\left(t-\tfrac12\right).\]</div><div style="text-align: justify;">Η εικόνα θυμίζει τη συζήτηση του Newton με τον David Gregory το 1694: γύρω από μια μπάλα χωρούν 12 ή μήπως και 13η; Ότι δεν χωρά 13η, δηλαδή \(\kappa(3)=12\), το απέδειξαν οι Schütte και van der Waerden το 1953.</div><div style="text-align: justify;">Το θεώρημα δημοσιεύτηκε το 1977. Είναι γνωστό επίσης ότι \(\kappa(4)=24\) (Musin, 2003), \(\kappa(8)=240\) και \(\kappa(24)=196560\).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Delsarte/TotDDelsarte.pdf: statement (i), (ii), «κ(n) ≤ 1/C», Legendre for n=3, «C ≈ 0.075, giving κ(3) < 13.33. In fact, no summation achieves 1/C < 13», 1977, Musin 2003, exact in dimensions 8 and 24. Checked: Σ f(x_i·x_j) ≥ 0 gives N(1−C) − N(N−1)C ≥ 0, i.e. N ≤ 1/C. Computed (sympy): for n=8 the Gegenbauer coefficients of (t+1)(t+1/2)²t²(t−1/2) are 3/320, 3/40, 15/64, 39/80, 399/640, 9/16, 33/128 (all positive), g(1)/c0 = 240, so f=(g−c0)/g(1) has C=1/240. Linear programme for n=3: bound 13.286 (degree 5), 13.158 (degree 14), hence 13. Wikipedia raw «Kissing number»: 12, 24 (Musin 2003), 240, 196560.

OLD:
```
alt="THEOREM OF THE DAY: The Delsarte-Goethals-Seidel Theorem"
```
NEW:
```
alt="Γκρίζες σφαίρες γύρω από μια κόκκινη και μια πράσινη με ερωτηματικά, για το ερώτημα των Newton και Gregory"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 14 — Jensen
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(f\) κυρτή πραγματική συνάρτηση σε ένα διάστημα, \(x_1,\ldots,x_n\) σημεία του διαστήματος και \(a_1,\ldots,a_n\) θετικοί αριθμοί με άθροισμα 1. Τότε\[f\left(\sum_{i=1}^na_ix_i\right)\le\sum_{i=1}^na_if(x_i).\]Αν η \(f\) είναι κοίλη, η ανισότητα αντιστρέφεται. Αν είναι γνησίως κυρτή ή γνησίως κοίλη, η ισότητα ισχύει μόνο όταν όλα τα \(x_i\) είναι ίσα.</div><div style="text-align: justify;">Η κόκκινη καμπύλη της εικόνας είναι κυρτή: δείχνει την ολική επιφάνεια ενός κυλινδρικού κουτιού με όγκο \(350\ \text{cm}^3\) ως συνάρτηση της ακτίνας \(r\) (σε cm):\[A(r)=2\pi r^2+\frac{700}{r}.\]Για παράδειγμα, με \(r=3\) και \(r=5\) και βάρη \(\frac12,\frac12\):\[A(4)\approx275{,}5\le\frac{A(3)+A(5)}2\approx293{,}5.\]</div><div style="text-align: justify;">Η διακεκομμένη καμπύλη είναι λογαριθμική, άρα κοίλη. Από την \(\log x\) με ίσα βάρη προκύπτει η ανισότητα αριθμητικού και γεωμετρικού μέσου\[\sqrt[n]{x_1x_2\cdots x_n}\le\frac{x_1+x_2+\cdots+x_n}{n}.\]Με αυτήν βρίσκουμε ότι το κουτί έχει τη μικρότερη επιφάνεια όταν το ύψος είναι ίσο με τη διάμετρο: \(r\approx3{,}82\) cm και \(A\approx275\ \text{cm}^2\).</div><div style="text-align: justify;">Ο Δανός Johan Jensen δημοσίευσε την ανισότητα το 1906.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Jensen/TotDJensen.pdf: statement, equality case, «A = τr(r + h) … V = 350 cm³ (τ = 2π)», «h = 2r … radius is about 3.82 cm giving A ≈ 275 cm²», 1906. Computed: A(3)=289.8820, A(5)=297.0796, mean 293.4808, A(4)=275.5310; minimum at r=3.819115, h=7.638230=2r, A=274.932812. Wikipedia raw «Jensen's inequality»: «Danish mathematician Johan Jensen … proved by Jensen in 1906».

OLD:
```
alt="THEOREM OF THE DAY: Jensen’s Inequality"
```
NEW:
```
alt="Δύο κονσέρβες σούπας, μια ψηλή και μια κοντή, πάνω στην κυρτή καμπύλη της επιφάνειάς τους ως προς την ακτίνα"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## 15 — Cavalieri
OLD:
```
<i>Bonaventura Fransesco Cavalieri (1598-1647) was a disciple of Galileo. The most influential of his books, Geometria Indivisibilibus Continuorum Nova quadam ratione promota, has ben completed in 1629 and published in 1635. The following excerpt, known as Cavalieri's theorem or <a href="https://www.cut-the-knot.org/WhatIs/Infinity/Indivisibles.shtml">Cavalieri's principle</a>, is taken from Book VII, Theorem 1, Proposition 1.</i>
```
NEW:
```
Ο Bonaventura Cavalieri (1598–1647) ήταν Ιταλός μαθηματικός, επηρεασμένος από τον Γαλιλαίο. Το πιο γνωστό βιβλίο του, <i>Geometria indivisibilibus continuorum nova quadam ratione promota</i>, γράφτηκε στα τέλη της δεκαετίας του 1620 και εκδόθηκε το 1635. Από αυτό (Βιβλίο VII, Θεώρημα 1, Πρόταση 1) προέρχεται η πρόταση που είναι γνωστή ως <a href="https://www.cut-the-knot.org/WhatIs/Infinity/Indivisibles.shtml">αρχή του Cavalieri</a>.
```
Evidence: cut-the-knot (https://www.cut-the-knot.org/Curriculum/Calculus/Cavalieri.shtml), from which the English text was copied: «completed in 1629 and published in 1635 … Book VII, Theorem 1, Proposition 1». Wikipedia raw «Bonaventura Cavalieri»: 1598 – 30 November 1647; «This was written in 1627, but was not published until 1635» (sources differ 1627/1629, hence «τέλη της δεκαετίας του 1620»); «Galileo exerted a strong influence on Cavalieri». English typos «Fransesco», «ben» vanish. Both cut-the-knot links: HTTP 200.

OLD:
```
<b><span style="color: #990000;">The Theorem&nbsp;</span></b>
```
NEW:
```
<b><span style="color: #990000;">Το θεώρημα</span></b>
```
Evidence: translation of the heading.

OLD:
```
If between the same parallels any two plane figures are constructed, and if in them, any straight lines being drawn equidistant from the parallels, the included portions of any one of these lines are equal, the plane figures are also equal to one another; and if between the same parallel planes any solid figures are constructed, and if in them, any planes being drawn equidistant from the parallel planes, the included plane figures out of any one of the planes so drawn are equal, the solid figures are likewise equal to one another.
```
NEW:
```
<b>Επίπεδα σχήματα.</b> Δύο επίπεδα σχήματα βρίσκονται ανάμεσα στις ίδιες παράλληλες ευθείες. Αν κάθε ευθεία παράλληλη προς αυτές τέμνει τα δύο σχήματα σε τμήματα ίσου μήκους, τότε τα σχήματα έχουν ίσα εμβαδά.</div><div style="text-align: justify;"><b>Στερεά.</b> Δύο στερεά βρίσκονται ανάμεσα στα ίδια παράλληλα επίπεδα. Αν κάθε επίπεδο παράλληλο προς αυτά τέμνει τα δύο στερεά σε σχήματα ίσου εμβαδού, τότε τα στερεά έχουν ίσους όγκους.</div><div style="text-align: justify;">Με σημερινούς όρους, αν \(\ell(t)\) είναι το μήκος της τομής ενός επίπεδου σχήματος σε ύψος \(t\), το εμβαδόν του είναι\[E=\int_0^h\ell(t)\,dt.\]Ίσες τομές σε κάθε ύψος δίνουν το ίδιο ολοκλήρωμα.</div><div style="text-align: justify;">Στην εικόνα, οι ίδιες 20 λωρίδες είναι αριστερά μετατοπισμένες και δεξιά στοιβαγμένες σε ορθογώνιο. Σε κάθε ύψος οι δύο τομές έχουν το ίδιο μήκος, άρα τα δύο σχήματα έχουν το ίδιο εμβαδόν.
```
Evidence: translation of the statement of cut-the-knot (Book VII, Theorem 1, Proposition 1); same content in Wikipedia raw «Cavalieri's principle» (2- and 3-dimensional case). Image viewed: 20 strips of equal size on each side (y=23…321, step 15 px).

OLD:
```
>Read more »</a>
```
NEW:
```
>Περισσότερα στο Cut the Knot (στα αγγλικά)</a>
```
Evidence: link alive (200); Greek text.

OLD:
```
alt="Cavalieri's Principle"
```
NEW:
```
alt="Είκοσι ίσες χρωματιστές λωρίδες, αριστερά μετατοπισμένες και δεξιά στοιβαγμένες σε ορθογώνιο"
```
Evidence: the image file of the post was viewed; the English title in the alt text is replaced by a description.

## DUP 2 th8#3
KEEP 2 (3128075540544870477) / DELETE th8 #3 (6057313200298748986). It is the same picture (mean pixel difference 0.28 of 255); the th8 post has nothing but the picture, #2 is newer and gets the full text here.

## DUP 14 th8#19
KEEP 14 (5136372551144660160) / DELETE th8 #19 (5264767403116401808). Same TOTD sheet, practically the same picture (only the background differs), same PDF. #14 is newer (14/5/2024 against 26/1/2024) and its picture already links to the PDF; the only extra of the th8 post is the English statement plus one sentence on convexity, both covered by the Greek text above. Suggestion: add the label «Ανισότητες» to #14.

## TITLE 0: Τέλεια γραφήματα: Το ισχυρό θεώρημα και οι περιττοί κύκλοι που απαγορεύονται
## TITLE 1: Θεώρημα Borsuk–Ulam: Αντίποδες με ίδια τιμή σε κάθε συνεχή απεικόνιση Sⁿ → ℝⁿ
## TITLE 2: Διακριτός μετασχηματισμός Fourier (DFT): Ο τύπος και ένα παράδειγμα με 4 τιμές
## TITLE 3: Θεώρημα του Dixon: Πότε δύο τυχαίες μεταθέσεις παράγουν την Sₙ ή την Aₙ
## TITLE 4: Θεώρημα του Brun: Συγκλίνει το άθροισμα των αντιστρόφων των δίδυμων πρώτων
## TITLE 5: Θεώρημα κύκλων του Descartes: Οι καμπυλότητες τεσσάρων εφαπτόμενων κύκλων
## TITLE 6: Θεώρημα της μέσης ταχύτητας (Merton): Σταθερή επιτάχυνση και ομαλή κίνηση
## TITLE 7: Βρόχοι Moufang: Το θεώρημα του Lagrange χωρίς προσεταιριστική ιδιότητα
## TITLE 8: Τελευταίο Θεώρημα του Fermat: Εύκολη απόδειξη με μια επιπλέον συνθήκη (βίντεο)
## TITLE 9: Θεώρημα Friedlander–Iwaniec: Άπειροι πρώτοι αριθμοί της μορφής m² + n⁴
## TITLE 10: Θεώρημα Cauchy–Kovalevskaya: Ύπαρξη λύσης σε μερικές διαφορικές εξισώσεις
## TITLE 11: Απόδειξη μηδενικής γνώσης: Το πρωτόκολλο για τα μη τετραγωνικά υπόλοιπα
## TITLE 12: Τοπικά μέγιστα σε τυχαίες μεταθέσεις: Η κατανομή τους και οι οκτώ καμπάνες
## TITLE 13: Θεώρημα Delsarte–Goethals–Seidel: Άνω φράγμα για τον αριθμό επαφής σφαιρών
## TITLE 14: Ανισότητα του Jensen: Διατύπωση και το κουτί με τη μικρότερη επιφάνεια
## TITLE 15: Αρχή του Cavalieri: Ίσες τομές σε κάθε ύψος δίνουν ίσα εμβαδά και ίσους όγκους

## UNVERIFIED
- #8: the exact «small extra condition» of the video could not be found (title, channel and description via YouTube, WebSearch); the text says so and gives an example of our own with proof.

## NOTES
- All 13 PDFs opened with WebFetch, no dead links. Video #8 alive. cut-the-knot links 200.
- Errors found in the TOTD sheets themselves (our text avoids or explains them): #7 upper right block of the 12×12 table is (gh)u instead of (hg)u, so the printed table is not a Moufang loop (666 failing triples; 0 after transposing the block); #10 the printed solution does not satisfy the printed equation (needs −U_xxy and an extra 2xy); #12 the PDF prints 18624, 17376, 2112 for m=3,4,5, the right values are 18816, 16992, 2304 (enumeration of 8! permutations and the PDE).
- #1: the picture is a crop, the name Ulan-Ude is not visible in it; the forecast table belongs to Ulan-Ude, not to Kazakhstan (full PDF seen). Same subject as th2 #9 (3956628689397708358, popular article) and th8 #46 (107437735432283688, long article): different content, keep.
- #4: same subject as 5257321649782963707 (Brun and Barbra Streisand): different content, keep both.
- #5: same subject as 5641593945406869234 and 2484188339833559881 (the latter: two English lines plus a link): different content, keep; the TOTD sheet with its own picture appears once.
- #7: th8 #17 (4599404414740236204, Moufang's Theorem) is another theorem.
- #15: other Cavalieri posts (4316581991432597760, 5607956028381204950, 5196440961156906356) treat the sphere/history; keep.
- #0, #1, #3, #9: the picture links to its own enlarged file, so the PDF gets a text link instead of the sentence «Πατώντας στην εικόνα…».

## DESC
- 0: Ένα γράφημα είναι τέλειο ακριβώς όταν ούτε αυτό ούτε το συμπλήρωμά του έχει επαγόμενο περιττό κύκλο μήκους τουλάχιστον 5.
- 1: Κάθε συνεχής απεικόνιση της σφαίρας Sⁿ στον ℝⁿ δίνει ίδια τιμή σε δύο αντιδιαμετρικά σημεία, με παράδειγμα τον καιρό σε αντίποδες.
- 2: Ο ορισμός του διακριτού μετασχηματισμού Fourier, ο αντίστροφός του και ο υπολογισμός του για την ακολουθία 1, 2, 3, 4.
- 3: Δύο τυχαίες μεταθέσεις παράγουν τη συμμετρική ή την εναλλάσσουσα ομάδα με πιθανότητα που τείνει στο 1. Τι συμβαίνει για n = 3 και 4.
- 4: Το άθροισμα των αντιστρόφων των δίδυμων πρώτων είναι πεπερασμένο, ενώ όλων των πρώτων απειρίζεται. Η σταθερά του Brun.
- 5: Η σχέση που συνδέει τις καμπυλότητες τεσσάρων κύκλων που εφάπτονται ανά δύο, με τρία αριθμητικά παραδείγματα.
- 6: Ένα σώμα με σταθερή επιτάχυνση διανύει όση απόσταση ένα άλλο που κινείται ομαλά με την ταχύτητα του πρώτου στο μέσο του χρόνου.
- 7: Σε κάθε πεπερασμένο βρόχο Moufang η τάξη κάθε υποβρόχου διαιρεί την τάξη του βρόχου, αν και η πράξη δεν είναι πάντα προσεταιριστική.
- 8: Βίντεο για το Τελευταίο Θεώρημα του Fermat: με μια μικρή επιπλέον συνθήκη η απόδειξη γίνεται πολύ απλή. Ένα παράδειγμα με n ≥ z.
- 9: Υπάρχουν άπειροι πρώτοι της μορφής m² + n⁴. Ένα διάγραμμα Venn με τους πρώτους κάτω από το 10.000 σε τέσσερις μορφές.
- 10: Μια μορφή του θεωρήματος Cauchy–Kovalevskaya για γραμμικές μερικές διαφορικές εξισώσεις, με παράδειγμα εξίσωσης τρίτης τάξης.
- 11: Πώς πείθει κάποιος ότι ένας αριθμός είναι μη τετραγωνικό υπόλοιπο χωρίς να αποκαλύψει τίποτε άλλο: το πρωτόκολλο Victor και Peggy.
- 12: Πόσες φορές αλλάζει το μέγιστο σε ένα κινούμενο παράθυρο μιας τυχαίας μετάθεσης; Η κατανομή, ο μέσος όρος και παράδειγμα με 8 καμπάνες.
- 13: Ένα άνω φράγμα για το πόσες ίσες σφαίρες αγγίζουν μια κεντρική, με πολυώνυμα Gegenbauer, και το ερώτημα των Newton και Gregory.
- 14: Η ανισότητα του Jensen για κυρτές συναρτήσεις και η εφαρμογή της στο κυλινδρικό κουτί με όγκο 350 cm³ και ελάχιστη επιφάνεια.
- 15: Αν δύο σχήματα έχουν ίσες τομές σε κάθε ύψος, έχουν ίσα εμβαδά ή ίσους όγκους. Η πρόταση από το βιβλίο του Cavalieri του 1635.
