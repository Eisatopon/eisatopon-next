# th3 group C — posts 34–49

## 34 — Θεώρημα Cotes
OLD:
```
Το γινομένο των αποστάσεων από $N$ ισοκατανεμημένα σημεία σε ένα μοναδιαίο κύκλο από ένα σημείο $M$ που βρίσκεται στον άξονα $x$, σε απόσταση $x$ από το κέντρο του κύκλου $O$ και σε μια ευθεία που περνά από το πρώτο σημείο $A_0$, πάνω στον κύκλο είναι ίσο με $1 – x^N$.
```
NEW:
```
Τα σημεία $A_0, A_1, \ldots, A_{N-1}$ χωρίζουν κύκλο κέντρου $O$ και ακτίνας $1$ σε $N$ ίσα τόξα. Αν το σημείο $M$ βρίσκεται πάνω στην ακτίνα $OA_0$ και $OM=x$, με $0\le x\le 1$, τότε το γινόμενο των αποστάσεων του $M$ από όλα τα σημεία είναι\[MA_0\cdot MA_1\cdots MA_{N-1}=1-x^N.\]Για παράδειγμα, για $N=4$ και $x=\frac12$ το γινόμενο είναι $\frac{15}{16}$. Αν το $M$ βρίσκεται στην προέκταση της $OA_0$, έξω από τον κύκλο, το γινόμενο είναι $x^N-1$.</div><div style="text-align: justify;">Με μιγαδικούς αριθμούς το θεώρημα προκύπτει από την παραγοντοποίηση $x^N-1=\prod_{k=0}^{N-1}(x-\omega^k)$, όπου $\omega=e^{2\pi i/N}$: οι αποστάσεις είναι τα μέτρα των παραγόντων. Στο σχήμα είναι $N=12$.
```
Evidence: computed product of |x-w^k|: N=5,x=2/3 -> 0.86831275720164609053 = 1-x^5; N=12,x=1.5 -> 128.746337890625 = x^12-1; N=4,x=1/2 -> 15/16. Old text: typo «γινομένο», en-dash inside math, M not restricted to the inside of the circle (1-x^N is negative outside). Picture: A_0..A_11, so N=12.

OLD:
```
Roger Cotes, Άγγλος μαθηματικός του 18ου αιώνα</a>
```
NEW:
```
Roger Cotes (1682–1716), Άγγλος μαθηματικός</a>
```
Evidence: MacTutor page of the link: «Roger Cotes (1682 - 1716)», born 10 July 1682; he died at 33, so «του 18ου αιώνα» alone is imprecise.

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Δείτε <a href="https://mae.ufl.edu/~uhk/COTES%20THEOREM.pdf">εδώ</a> την απόδειξη του θεωρήματος.</div>
```
NEW:
```
<div style="text-align: justify;">Δείτε <a href="https://mae.ufl.edu/~uhk/COTES%20THEOREM.pdf">εδώ</a> μια παρουσίαση του θεωρήματος με παραδείγματα και εφαρμογές (PDF, στα αγγλικά).</div>
```
Evidence: PDF fetched (200): it evaluates N=3,4,5,6 and says «From these results one can generalize to state that», i.e. not a complete proof. Text taken out of the separator div.

OLD:
```
alt="Θεώρημα Cotes"
```
NEW:
```
alt="Δώδεκα ισαπέχοντα σημεία A₀ έως A₁₁ σε κύκλο κέντρου O, ενωμένα με σημείο M της ακτίνας OA₀"
```
Evidence: image th3i/34_00.jpg viewed; the title in the alt text is replaced by a description.

## 35 — Euler sine product
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε μιγαδικό αριθμό $z$ ισχύει\[\sin z=z\prod_{n=1}^{\infty}\left(1-\frac{z^2}{\pi^2n^2}\right).\]Οι παράγοντες μηδενίζονται ακριβώς εκεί όπου μηδενίζεται το ημίτονο: στα μη μηδενικά ακέραια πολλαπλάσια του $\pi$.</div><div style="text-align: justify;">Για $z=\frac{\pi}{2}$ παίρνουμε το γινόμενο του Wallis:\[\frac{2}{\pi}=\prod_{n=1}^{\infty}\left(1-\frac{1}{4n^2}\right).\]</div><div style="text-align: justify;">Η εικόνα δείχνει μια ιδιότητα της $f(x)=\cot(\pi x)$ στην οποία στηρίζεται η απόδειξη. Μια περίοδος χωρίζεται σε 8 ίσα μέρη, κάθε κομμάτι απλώνεται στο διάστημα $(0,1)$ (πράσινες καμπύλες) και ο μέσος όρος τους δίνει πάλι την αρχική συνάρτηση:\[\frac18\sum_{k=0}^{7}f\!\left(\frac{x+k}{8}\right)=f(x).\]</div><div style="text-align: justify;">Ο τύπος εμφανίζεται στην εργασία του Euler με αριθμό E41 στον κατάλογο Eneström.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/EulerSine/TotDEulerSine.pdf: «For any complex number z, sin z = z(1 − z²/((τ/2)²1²))(1 − z²/((τ/2)²2²))…», τ/2=π; «Euler’s sine product first appears in §16 of his E41»; the picture: f(x)=cot(τx/2), eight stretched pieces average to f. Computed: 20000 factors at z=1 give 0.8414752477, sin 1 = 0.8414709848; also z=1+2i; average of cot(π(x+k)/8) at x=0.3 = 0.726542528005360885895 = cot(0.3π); z=π/2 gives 2/π=0.636619772.

OLD:
```
alt="THEOREM OF THE DAY: Euler’s Product Formula for Sine"
```
NEW:
```
alt="Γραφική παράσταση της συνεφαπτομένης με οκτώ απλωμένα κομμάτια της (πράσινες καμπύλες) στο διάστημα από 0 έως 1"
```
Evidence: image th3i/35_00.jpg viewed; the title in the alt text is replaced by a description.

## 36 — Kuratowski
OLD:
```
<a href="https://en.wikipedia.org/wiki/Kuratowski%27s_theorem">Kuratowski's Theorem</a>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Ένα πεπερασμένο γράφημα είναι επίπεδο, δηλαδή σχεδιάζεται στο επίπεδο χωρίς να τέμνονται οι ακμές του, αν και μόνο αν δεν περιέχει υπογράφημα που είναι υποδιαίρεση του $K_5$ ή του $K_{3,3}$.</div><div style="text-align: justify;">Το $K_5$ (αριστερά στην εικόνα) έχει 5 κορυφές, ενωμένες όλες μεταξύ τους με 10 ακμές. Το $K_{3,3}$ (δεξιά) έχει δύο τριάδες κορυφών και 9 ακμές: κάθε κορυφή της μιας τριάδας ενώνεται με όλες της άλλης. Υποδιαίρεση ενός γραφήματος προκύπτει όταν βάλουμε νέες κορυφές πάνω στις ακμές του.</div><div style="text-align: justify;">Τα δύο αυτά γραφήματα δεν είναι επίπεδα· αν όμως αφαιρέσουμε έστω και μία ακμή τους, γίνονται.</div><div style="text-align: justify;">Ο Kazimierz Kuratowski δημοσίευσε το θεώρημα το 1930. Περισσότερα: <a href="https://en.wikipedia.org/wiki/Kuratowski%27s_theorem">Kuratowski's theorem</a> (Wikipedia, στα αγγλικά).</div>
```
Evidence: Wikipedia raw «Kuratowski's theorem»: «a finite graph is planar if and only if it does not contain a subgraph that is a subdivision of K_5 … nor of K_{3,3}»; «published his theorem in 1930». Same statement in the picture. networkx check_planarity: K5 False, K3,3 False, K5 minus an edge True, K3,3 minus an edge True; 10 and 9 edges.

OLD:
```
alt="Kuratowski's Theorem"
```
NEW:
```
alt="Η διατύπωση του θεωρήματος του Kuratowski στα αγγλικά και τα γραφήματα K₅ και K₃,₃"
```
Evidence: image th3i/36_00.jpg viewed; the title in the alt text is replaced by a description.

## 37 — Transversal matroid
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω $E$ πεπερασμένο σύνολο και $A_1,\ldots,A_t$ υποσύνολά του. Ένα υποσύνολο $X$ του $E$ λέγεται μερικό εγκάρσιο (partial transversal) αν κάθε στοιχείο του μπορεί να αντιστοιχιστεί σε διαφορετικό $A_i$ στο οποίο ανήκει. Τα μερικά εγκάρσια σύνολα είναι τα ανεξάρτητα σύνολα ενός μητροειδούς (matroid).</div><div style="text-align: justify;">Αυτό σημαίνει ότι το κενό σύνολο και κάθε υποσύνολο μερικού εγκάρσιου είναι μερικά εγκάρσια και ότι, αν ένα από δύο τέτοια σύνολα έχει λιγότερα στοιχεία, συμπληρώνεται με κάποιο στοιχείο του άλλου. Έτσι η άπληστη επιλογή («παίρνω πάντα το φθηνότερο που επιτρέπεται») δίνει μέγιστο εγκάρσιο σύνολο με το ελάχιστο κόστος.</div><div style="text-align: justify;">Στην εικόνα έξι προβλήματα ανατίθενται σε επτά εργολάβους· οι γραμμές δείχνουν ποιος μπορεί να αναλάβει τι και τα € το κόστος του. Αν διαλέγουμε εργολάβους με σειρά κόστους, ελέγχοντας ότι μένουν ανεξάρτητοι, καταλήγουμε στους 1, 2, 3, 4, 5, 6 με συνολικό κόστος 14 €, το μικρότερο δυνατό.</div><div style="text-align: justify;">Το απέδειξαν στα μέσα της δεκαετίας του 1960 οι Jack Edmonds και Delbert Ray Fulkerson και, ανεξάρτητα, οι Leon Mirsky και Hazel Perfect.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Transversal/TotDTransversal.pdf: statement; «proved in the mid-1960s by Jack Edmonds and Delbert Ray Fulkerson … independently … by Leon Mirksy and Hazel Perfect». Computed with the incidences of the picture (R:1,3; P:1,2,4,6; Y:2,5; H:1,3,4; B:1; N:2,4,5,6,7; costs 1,2,2,4,2,3,3): matroid axioms hold (120 independent sets); {1,2,3,5} is independent; complete assignments cost 14 (four of them) or 15 (two); greedy choice of workers gives {1,2,3,4,5,6}, cost 14.

OLD:
```
alt="THEOREM OF THE DAY: The Transversal Matroid Theorem"
```
NEW:
```
alt="Έξι μαθηματικά προβλήματα ενωμένα με γραμμές με επτά αριθμημένα κράνη εργολάβων, με το κόστος του καθενός σε ευρώ"
```
Evidence: image th3i/37_00.jpg viewed; the title in the alt text is replaced by a description.

## 38 — Contraction mapping
OLD:
```
<b>Theorem</b>
```
NEW:
```
<b>Θεώρημα</b>
```
Evidence: translation of the English heading.

OLD:
```
Let M be a nonempty complete metric space and let f be a contraction mapping of M to itself.
```
NEW:
```
Έστω $M$ ένας μη κενός πλήρης μετρικός χώρος με μετρική $d$ και $f:M\to M$ μια συστολή, δηλαδή υπάρχει σταθερά $C$ με $0\le C\lt 1$ ώστε\[d(f(x),f(y))\le C\,d(x,y)\]για όλα τα $x,y\in M$.
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/ContractionMapping/TotDContraction.pdf: same statement; the picture gives the definition «Contraction = ∃ C in [0,1) s.t. for any 2 points x and y, d(f(x),f(y)) ≤ C.d(x,y)».

OLD:
```
Then f has precisely one fixed point, i.e. there is a unique point x ∈ M
such that f(x) = x.
```
NEW:
```
Τότε η $f$ έχει ακριβώς ένα σταθερό σημείο: υπάρχει μοναδικό $x\in M$ με $f(x)=x$.
```
Evidence: PDF: «Then f has precisely one fixed point, i.e. there is a unique point x ∈ M such that f(x) = x».

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Η εικόνα συνοψίζει την απόδειξη: ξεκινάμε από οποιοδήποτε σημείο $Y_0$ και εφαρμόζουμε ξανά και ξανά την $f$, οπότε $Y_{n+1}=f(Y_n)$. Η ακολουθία είναι Cauchy, άρα συγκλίνει, και το όριό της είναι το σταθερό σημείο.</div><div style="text-align: justify;">Παράδειγμα: στο $[0,1]$ η $f(x)=\cos x$ (σε ακτίνια) είναι συστολή, με $C=\sin 1\approx 0{,}8415$. Αν πατάμε συνεχώς το πλήκτρο $\cos$ στην αριθμομηχανή, πλησιάζουμε τη μοναδική λύση της $\cos x=x$, που είναι περίπου $0{,}739085$.</div><div style="text-align: justify;">Το θεώρημα οφείλεται στον Πολωνό μαθηματικό Stefan Banach (1922).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF: «due to the Polish mathematician Stefan Banach in 1922»; the proof builds Y_n=f^n(Y_0). Computed: |sin|≤sin 1=0.8415<1 on [0,1], cos maps [0,1] into [0.5403,1]; iteration of cos converges to 0.739085133215160641655.

OLD:
```
alt="THEOREM OF THE DAY: The Contraction Mapping Theorem"
```
NEW:
```
alt="Σημειώσεις και σκίτσα με την απόδειξη του θεωρήματος: ορισμός της συστολής, πληρότητα και ακολουθία διαδοχικών εικόνων"
```
Evidence: image th3i/38_00.jpg viewed; the title in the alt text is replaced by a description.

## 39 — Alternating series
OLD:
```
<div style="text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω φθίνουσα ακολουθία θετικών αριθμών $a_1\ge a_2\ge a_3\ge\cdots\gt 0$. Η εναλλασσόμενη σειρά\[a_1-a_2+a_3-a_4+\cdots\]συγκλίνει αν και μόνο αν $a_n\to 0$.</div><div style="text-align: justify;">Το κλασικό παράδειγμα είναι η αρμονική σειρά: με όλα τα πρόσημα θετικά αποκλίνει, ενώ με εναλλασσόμενα πρόσημα συγκλίνει:\[1-\frac12+\frac13-\frac14+\cdots=\ln 2.\]</div><div style="text-align: justify;">Η εικόνα δείχνει γιατί η αρμονική σειρά αποκλίνει. Τα τετράγωνα έχουν πλευρές $\frac{1}{\sqrt n}$, άρα εμβαδά $1,\frac12,\frac13,\ldots$, και στοιβάζονται γύρω από την υπερβολή $y=\frac1x$, της οποίας το εμβαδόν με τους άξονες είναι άπειρο. Το κίτρινο τετράγωνο κάτω δεξιά είναι το έκτο, το πρώτο που χωρά σε «γωνία» ανάμεσα στα προηγούμενα.</div><div style="text-align: justify;">Το κριτήριο οφείλεται στον Gottfried Wilhelm Leibniz.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/AltSeries/TotDAltSeries.pdf: statement, «1 − 1/2 + 1/3 − 1/4 + … = ln 2», squares of side 1/√n, first corner at n=6. Computed: alternating sum = 0.693147180559945 = ln 2; S10 = 0.64563492; corner side 1−1/√3=0.42265 is < 1/√5=0.44721 and > 1/√6=0.40825. Wikipedia raw «Alternating series test»: «The test was devised by Gottfried Leibniz».

OLD:
```
alt="THEOREM OF THE DAY: The Alternating Series Test"
```
NEW:
```
alt="Τετράγωνα με εμβαδά 1, 1/2, 1/3 κ.λπ. στοιβαγμένα κατά μήκος των αξόνων, κοντά στην υπερβολή y = 1/x"
```
Evidence: image th3i/39_00.jpg viewed; the title in the alt text is replaced by a description.

## 40 — Catalecticant
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω, με μιγαδικούς συντελεστές και $r\le n$, τα ομογενή πολυώνυμα\[\begin{aligned}f(x,y)&=\sum_{i=0}^{n}\binom{n}{i}a_i\,x^{n-i}y^i,\\ h(x,y)&=\sum_{j=0}^{r}c_j\,x^{r-j}y^j,\end{aligned}\]και έστω ότι το $h$ αναλύεται σε $r$ γραμμικούς παράγοντες $-\beta_kx+\alpha_ky$, ανά δύο μη ανάλογους. Τότε το $f$ γράφεται ως\[f(x,y)=\sum_{k=1}^{r}\lambda_k(\alpha_kx+\beta_ky)^n\]αν και μόνο αν\[\sum_{j=0}^{r}a_{i+j}c_j=0,\qquad i=0,1,\ldots,n-r.\]Οι συντελεστές αυτού του συστήματος σχηματίζουν πίνακα με στοιχεία $a_{i+j}$.</div><div style="text-align: justify;">Παράδειγμα: για το $f=x^4+6x^2y^2+y^4$ είναι $(a_0,\ldots,a_4)=(1,0,1,0,1)$. Με $r=2$ λύση είναι η $(c_0,c_1,c_2)=(1,0,-1)$, δηλαδή $h=x^2-y^2=(x-y)(x+y)$, και πράγματι\[f=\tfrac12(x+y)^4+\tfrac12(x-y)^4.\]</div><div style="text-align: justify;">Για $n=2r$ ο πίνακας είναι τετραγωνικός και η ορίζουσά του λέγεται catalecticant του $f$. Η εικόνα αφορά το\[8(x-y)^4+(x-2y)^4-(2x-3y)^4:\]ο όγκος του παραλληλεπιπέδου είναι η απόλυτη τιμή της ορίζουσας, ίση με 8. Αφού δεν είναι μηδέν, δύο τέταρτες δυνάμεις δεν αρκούν. Ο Sylvester εισήγαγε την ορίζουσα αυτή το 1851.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Algebra/Catalecticant/TotDCatalecticant.pdf (rendered and read): statement and matrix equation; «Sylvester who introduced the catalecticant for this purpose in 1851»; left picture is λ=8 for λ(x−y)⁴+(x−2y)⁴−(2x−3y)⁴. sympy: matrix [[-7,14,-24],[14,-24,38],[-24,38,-57]], det = −λ, so |det| = 8; ((x+y)⁴+(x−y)⁴)/2 = x⁴+6x²y²+y⁴, a=(1,0,1,0,1); matrix·(1,0,−1)=0.

OLD:
```
alt="THEOREM OF THE DAY:"
```
NEW:
```
alt="Παραλληλεπίπεδο σε τρισδιάστατους άξονες, με την επιγραφή Sylvester’s Catalecticant"
```
Evidence: image th3i/40_00.jpg viewed; the title in the alt text is replaced by a description.

## 41 — Suman Vaze
OLD:
```
είναι καλλιτέχνης και δάσκαλος, από το Σχολείο King George V στο Χονγκ Κονγκ , που ζωγραφίζει πίνακες με μαθηματικό περιεχόμενο.
```
NEW:
```
είναι ζωγράφος και καθηγήτρια μαθηματικών στο σχολείο King George V του Χονγκ Κονγκ, που ζωγραφίζει πίνακες με μαθηματικό περιεχόμενο.
```
Evidence: https://gallery.bridgesmathart.org/exhibitions/bridges-2026-exhibition-of-mathematical-art/suman-vaze: «Teacher of Mathematics, King George V School, ESF, Hong Kong»; 2010 page: «Artist, Maths teacher». Chalkdust uses «she/her».

OLD:
```
Οι πίνακές του ανήκουν στο κίνημα του αφηρημένου εξπρεσιονισμού και, εκτός από την ομορφιά και το χρώμα, περιέχουν ορισμένες μαθηματικές έννοιες όπως θεωρήματα ή κατασκευές μοτίβων.
```
NEW:
```
Οι πίνακές της έχουν επιρροές από τον αφηρημένο εξπρεσιονισμό του Rothko και, εκτός από το χρώμα, περιέχουν μαθηματικές έννοιες, όπως θεωρήματα, κατασκευές και μοτίβα.
```
Evidence: https://chalkdustmagazine.com/regulars/on-the-cover/fermat-point-by-suman-vaze: «Inspired by the abstract expressionism of Rothko … she fully embodies …» — inspired by, not a member of the movement; gender «του» → «της».

OLD:
```
Έτσι, μπορούμε να θαυμάσουμε τον πίνακα Monge's Theorem.
```
NEW:
```
Ο πρώτος πίνακας δείχνει το θεώρημα του Monge: αν τρεις κύκλοι με διαφορετικές ακτίνες βρίσκονται ο ένας έξω από τον άλλο, οι κοινές εξωτερικές εφαπτόμενες κάθε ζεύγους τέμνονται σε ένα σημείο και τα τρία αυτά σημεία βρίσκονται σε μία ευθεία. Στον πίνακα η ευθεία χωρίζει το μπλε από το πράσινο φόντο.
```
Evidence: Wikipedia raw «Monge's theorem»: «for any three circles in a plane, none of which is completely inside one of the others, the intersection points of each of the three pairs of external tangent lines are collinear». Measured circles of the picture (212,320,r36), (316,181,r17), (353,495,r78) give external centres (409,57), (91,170), (306,93), which are the crossing points seen on the border line blue/green.

OLD:
```
Και τους πίνακες:
```
NEW:
```
Ακολουθούν δύο ακόμη πίνακές της:
```
Evidence: fits the new preceding sentence.

OLD:
```
<b>Pascal's Theorem  &amp;  The Pascal Line</b></div>
```
NEW:
```
<b>Pascal's Theorem &amp; The Pascal Line</b></div><div style="text-align: justify;">Θεώρημα του Pascal: αν ένα εξάγωνο είναι εγγεγραμμένο σε κωνική τομή, τα τρία σημεία όπου τέμνονται οι απέναντι πλευρές του (ή οι προεκτάσεις τους) βρίσκονται σε μία ευθεία, την ευθεία του Pascal. Στον πίνακα το εξάγωνο είναι τεθλασμένο, με πλευρές που διασταυρώνονται.</div>
```
Evidence: Site of the artist, page Theorems & Constructions: «if a hexagon is inscribed in a conic then the three points in which the opposite sides meet are collinear. The line is The Pascal Line. The above work shows The Pascal Line in a zig-zag inscribed hexagon.»

OLD:
```
<b>Fermat Point</b></div>
```
NEW:
```
<b>Fermat Point</b></div><div style="text-align: justify;">Σημείο Fermat: το σημείο με το μικρότερο άθροισμα αποστάσεων από τις τρεις κορυφές ενός τριγώνου. Αν όλες οι γωνίες είναι μικρότερες από 120°, το βρίσκουμε σχηματίζοντας ισόπλευρο τρίγωνο έξω από κάθε πλευρά: οι τρεις περιγεγραμμένοι κύκλοι και τα τρία τμήματα που ενώνουν κάθε νέα κορυφή με την απέναντι κορυφή του αρχικού τριγώνου περνούν από αυτό. Τα τρία τμήματα είναι ίσα μεταξύ τους.</div>
```
Evidence: Chalkdust: «Add an equilateral triangle to each side … the intersection of these lines gives the Fermat point. Not only do these lines all have the same length, but the circumscribed circles of the three equilateral triangles will also intersect at the Fermat point»; Wikipedia: condition «no angle of the triangle exceeds 120°». Pixel lengths of the three segments in the picture: 325, 327, 325.

OLD:
```
alt="Monge, Pascal and Fermat Theorems Art"
```
NEW:
```
alt="Πίνακας της Suman Vaze για το θεώρημα του Monge: τρεις πράσινοι κύκλοι και οι κοινές εφαπτόμενές τους"
```
Evidence: pictures viewed.

OLD:
```
alt="Monge, Pascal and Fermat Theorems Art - Εικόνα 2"
```
NEW:
```
alt="Πίνακας της Suman Vaze για το θεώρημα του Pascal: τεθλασμένο εξάγωνο εγγεγραμμένο σε κύκλο"
```
Evidence: pictures viewed.

OLD:
```
alt="Monge, Pascal and Fermat Theorems Art - Εικόνα 3"
```
NEW:
```
alt="Πίνακας της Suman Vaze για το σημείο Fermat: τρίγωνο, τρία ισόπλευρα τρίγωνα και οι περιγεγραμμένοι κύκλοι τους"
```
Evidence: pictures viewed.

## 42 — Green
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω $C$ μια απλή κλειστή, κατά τμήματα λεία καμπύλη του επιπέδου με φορά αντίθετη από τους δείκτες του ρολογιού και $D$ το χωρίο που περικλείει. Αν οι $P(x,y)$ και $Q(x,y)$ έχουν συνεχείς μερικές παραγώγους σε ανοικτό σύνολο που περιέχει το $D$ και τη $C$, τότε\[\begin{aligned}&\oint_C P\,dx+Q\,dy\\ &\quad=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)dA.\end{aligned}\]</div><div style="text-align: justify;">Στην εικόνα είναι $P=(x-y)^2$, $Q=x+y$ και $C$ (κόκκινη) το πάνω μισό του κύκλου ακτίνας 1 με κέντρο την αρχή, μαζί με τη διάμετρό του πάνω στον άξονα $x$. Εδώ\[\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}=1+2(x-y)\]και τα δύο ολοκληρώματα δίνουν την ίδια τιμή:\[\frac{\pi}{2}-\frac43\approx 0{,}2375.\]</div><div style="text-align: justify;">Το θεώρημα έχει το όνομα του George Green, που διατύπωσε παρόμοιο αποτέλεσμα σε εργασία του 1828.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/MathPhysics/Green/TotDGreen.pdf: statement and the example, value τ/4 − 4/3; hypotheses completed from Wikipedia raw «Green's theorem»: «positively oriented, piecewise smooth, simple closed curve»; «who stated a similar result in an 1828 paper». sympy: line integral = double integral = π/2 − 4/3 = 0.237462993461563.

OLD:
```
alt="THEOREM OF THE DAY: Green’s Theorem"
```
NEW:
```
alt="Οι επιφάνειες P = (x−y)² και Q = x+y πάνω από το επίπεδο και η κόκκινη ημικυκλική καμπύλη με τη διάμετρό της"
```
Evidence: image th3i/42_00.jpg viewed; the title in the alt text is replaced by a description.

## 43 — Moreau
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έχουμε $n$ μπάλες, από τις οποίες $n_i\ge 0$ έχουν το χρώμα $i$, για $i=1,\ldots,t$. Αν δύο κυκλικές διατάξεις θεωρούνται ίδιες όταν η μία προκύπτει από την άλλη με στροφή, το πλήθος των διαφορετικών κυκλικών διατάξεων (περιδεραίων) είναι\[\frac1n\sum_{d\mid D}\varphi(d)\,M_d,\]όπου\[M_d=\frac{(n/d)!}{(n_1/d)!\cdots(n_t/d)!},\] $D$ ο μέγιστος κοινός διαιρέτης των $n_1,\ldots,n_t$ και $\varphi$ η συνάρτηση του Euler.</div><div style="text-align: justify;">Για 4 κόκκινες και 2 μπλε μπάλες είναι $D=2$ και βρίσκουμε $\frac16(15+3)=3$ περιδέραια.</div><div style="text-align: justify;">Στην εικόνα οι δύο σειρές έχουν 24 μπάλες η καθεμία: 12 κόκκινες, 8 μπλε και 4 κίτρινες. Ως σειρές είναι διαφορετικές, αλλά στον κύκλο δίνουν το ίδιο περιδέραιο. Με αυτές τις μπάλες σχηματίζονται 1.338.557.220 σειρές και\[\begin{aligned}&\tfrac{1}{24}(1338557220+13860+2\cdot 60)\\ &\quad=55773800\end{aligned}\]περιδέραια.</div><div style="text-align: justify;">Ο Charles Moreau δημοσίευσε τον τύπο το 1872.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/PerfectCircle/TotDPerfectNecklace.pdf: statement, 24 balls 12/8/4, D=4, «Charles Moreau’s formula, published in 1872». Computed: 24!/(12!8!4!) = 1338557220; (1338557220+13860+2·60)/24 = 55773800; brute force 4 red+2 blue: 15 linear, 3 circular (also 6 further cases agree). Pixels of the picture: both lines have 12 red, 8 blue, 4 yellow, the second is a rotation of the first, the circle reads the first line.

OLD:
```
alt="THEOREM OF THE DAY: Moreau’s Necklace Formula"
```
NEW:
```
alt="Ο τύπος του Moreau, δύο σειρές από 24 χρωματιστές μπάλες και το περιδέραιο που σχηματίζουν σε κύκλο"
```
Evidence: image th3i/43_00.jpg viewed; the title in the alt text is replaced by a description.

## 44 — Anderson, Cameron, Preece
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω πρώτος $n=6m+1$, με $m\gt 1$, και $\alpha,\beta$ οι ρίζες της $x^2+3x+3=0$ modulo $n$. Η ομάδα $U_n$ των αντιστρέψιμων στοιχείων modulo $n$ γράφεται ως ευθύ γινόμενο\[U_n=\langle x\rangle_a\times\langle x+k\rangle_b\times\langle x+2k\rangle_c,\]με τάξεις $\{a,b,c\}=\{2,3,m\}$, αν και μόνο αν $m\equiv 1$ ή $5\pmod 6$ και, για κατάλληλη ονομασία των ριζών, ισχύει ένα από τα εξής:</div><div style="text-align: justify;">1. $\operatorname{ord}(\alpha)=m$· τότε $x=-\alpha-2$ και $k=\alpha+1$.</div><div style="text-align: justify;">2. $\operatorname{ord}(\alpha/2)=m$· τότε $x=\alpha+1$ και $k=-\alpha/2-1$.</div><div style="text-align: justify;">3. $\operatorname{ord}(\alpha)=n-1$ και $\operatorname{ord}(\beta)=\frac{n-1}{2}$· τότε $x=2\alpha+3$ και $k=-\alpha-2$.</div><div style="text-align: justify;">Οι γεννήτορες $x$, $x+k$, $x+2k$ είναι δηλαδή σε αριθμητική πρόοδο. Παράδειγμα: για $n=43$ είναι $m=7$ και $\alpha=35$, με τάξη $7$. Άρα $x=6$, $k=36$ και\[U_{43}=\langle 6\rangle_3\times\langle 42\rangle_2\times\langle 35\rangle_7.\]</div><div style="text-align: justify;">Η εικόνα είναι ο πίνακας πολλαπλασιασμού της $U_{43}$, με ένα χρώμα για κάθε στοιχείο. Το θέμα μελέτησε ο Donald Preece μαζί με τον Ian Anderson και τον Peter Cameron.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/ZnUnits/TotDZnUnits.pdf: statement and example n=43; «Preece collaborated with Ian Anderson (2011) and Peter Cameron (2013)». Brute force over all 69 primes n=6m+1, 1<m<140: decomposition exists exactly under the stated conditions, 0 mismatches, and the given x, k work. n=43: roots 5 and 35, ord(35)=7, x=6, k=36, orders of 6, 42, 35 are 3, 2, 7.

OLD:
```
alt="THEOREM OF THE DAY: A Theorem of Anderson, Cameron and Preece on Groups of Units"
```
NEW:
```
alt="Πολύχρωμος πίνακας πολλαπλασιασμού της ομάδας των αντιστρέψιμων στοιχείων modulo 43"
```
Evidence: image th3i/44_00.jpg viewed; the title in the alt text is replaced by a description.

## 45 — Kemeny
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω αλυσίδα Markov με πεπερασμένο πλήθος καταστάσεων και μοναδική στάσιμη κατανομή. Αν διαλέξουμε τυχαία μια κατάσταση-στόχο $t$ σύμφωνα με αυτή την κατανομή, ο αναμενόμενος αριθμός βημάτων για να φτάσουμε στην $t$ ξεκινώντας από μια κατάσταση $s$ είναι μια σταθερά $K$, που εξαρτάται από την αλυσίδα αλλά όχι από την $s$. (Αν $t=s$, μετράμε $0$ βήματα.)</div><div style="text-align: justify;">Στην εικόνα οι καταστάσεις είναι οι αριθμοί $0,1,\ldots,7$. Σε κάθε βήμα ρίχνουμε ένα δίκαιο νόμισμα και από τον $i$ πηγαίνουμε στον $2i$, αν έρθει γράμματα (T), ή στον $2i+1$, αν έρθει κορώνα (H), modulo $8$. Η στάσιμη κατανομή δίνει πιθανότητα $\frac18$ σε κάθε αριθμό και η σταθερά είναι $K=7$: όποιος κι αν είναι ο αρχικός αριθμός, χρειάζονται κατά μέσο όρο 7 βήματα ως τον τυχαίο στόχο.</div><div style="text-align: justify;">Ο John G. Kemeny παρουσίασε τη σταθερά στο βιβλίο Finite Markov Chains (1960), που έγραψε με τον J. Laurie Snell.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Statistics/Kemeny/TotDKemeny.pdf: statement, game, «the answer is exactly K = 7», «John G. Kemeny … Finite Markov Chains, 1960» (with J. Laurie Snell). Exact computation (sympy) for the 8-state chain i → 2i or 2i+1 mod 8: stationary distribution 1/8 each, sum π_t·E_s[time to t] = 7 for all eight starting states (time 0 when t=s); the arrows of the picture are exactly i→2i (T), i→2i+1 (H) mod 8.

OLD:
```
alt="THEOREM OF THE DAY: Kemeny’s Constant"
```
NEW:
```
alt="Γράφημα με οκτώ καταστάσεις, από 0 έως 7, και βέλη H και T για τις ρίψεις του νομίσματος, με δύο σκίτσα παικτών από πάνω"
```
Evidence: image th3i/45_00.jpg viewed; the title in the alt text is replaced by a description.

## 46 — Cauchy–Frobenius
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω πεπερασμένη ομάδα $G$ μεταθέσεων ενός πεπερασμένου συνόλου $\Omega$ και $\operatorname{fix}(g)$ το πλήθος των στοιχείων του $\Omega$ που η $g\in G$ αφήνει ακίνητα. Τότε το πλήθος των τροχιών της $G$ στο $\Omega$ είναι\[\frac{1}{|G|}\sum_{g\in G}\operatorname{fix}(g).\]</div><div style="text-align: justify;">Παράδειγμα, όπως στην εικόνα: πόσοι είναι οι χρωματισμοί των έξι ακμών ενός κανονικού τετραέδρου με κόκκινο και μπλε, αν δύο χρωματισμοί που συμπίπτουν με στροφή θεωρούνται ίδιοι; Από τις 12 στροφές η ταυτοτική αφήνει ακίνητους $2^6$ χρωματισμούς, οι 3 στροφές κατά 180° γύρω από άξονα που ενώνει τα μέσα δύο απέναντι ακμών από $2^4$ και οι 8 στροφές γύρω από άξονα κορυφής–έδρας (δεξιά στην εικόνα) από $2^2$. Άρα το πλήθος είναι\[\frac{64+3\cdot 16+8\cdot 4}{12}=12.\]</div><div style="text-align: justify;">Το λήμμα αποδίδεται συχνά στον William Burnside, που το περιέλαβε στο βιβλίο του το 1897. Ο ίδιος παρέπεμπε στον Frobenius (1887), ενώ ο τύπος ήταν γνωστός στον Cauchy από το 1845.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα γαλλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/OrbitCounting/TotDOCLFR.pdf (in French): statement; (3×2⁴+1×2⁶+8×2²)/12 = 12; «son livre célèbre de 1897 … la formule peut être retracée jusqu’à Cauchy en 1845». Wikipedia raw «Burnside's lemma»: «attributing it to Frobenius 1887 … known to Cauchy in 1845». Brute force on the 64 colourings under the 12 rotations: fixed points 8×4, 3×16, 1×64, sum 144, 144/12 = 12 orbits, 12 found by listing.

OLD:
```
alt="THEOREM OF THE DAY: Le Lemme de Cauchy–Frobenius"
```
NEW:
```
alt="Δύο τετράεδρα με χρωματιστές ακμές, άξονας στροφής από κορυφή προς έδρα και ο τύπος του λήμματος"
```
Evidence: image th3i/46_00.jpg viewed; the title in the alt text is replaced by a description.

## 47 — Willans
OLD:
```
https://blogger.goohttps://www.theoremoftheday.org/NumberTheory/Willans/TotDWillans.pdfgleusercontent.com/img/b/R29vZ2xl/AVvXsEj6aw6Yb_IKVrc6rardBWlNBeQlD7YHIOyXfND-78A7eWqDYax7bkB5WjShI6Zvrc0fXzryQksiiKMyChBoPwqRNl3sFR_RLOb1guHwZs7A0geUmmUuXYs9-tUPAVLZirEeoeiQLV1uPold-O0WlUcLHVpNLO6hD5wU1zOzbBXYHTuNQvSH_KQ0dXZ_7wPT/s444/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png
```
NEW:
```
https://www.theoremoftheday.org/NumberTheory/Willans/TotDWillans.pdf
```
Evidence: the address had been pasted inside the picture address; WebFetch of the repaired link returned the PDF «Willans’ Formula» (178 KB).

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Το πλήθος $\pi(n)$ των πρώτων αριθμών που δεν ξεπερνούν τον θετικό ακέραιο $n$ είναι\[\begin{aligned}\pi(n)&=-1+\sum_{k=1}^{n}\left\lfloor\cos^2\theta_k\right\rfloor,\\ \theta_k&=\pi\,\frac{(k-1)!+1}{k},\end{aligned}\]όπου $\lfloor x\rfloor$ ο μεγαλύτερος ακέραιος που δεν ξεπερνά τον $x$.</div><div style="text-align: justify;">Ο τύπος στηρίζεται στο θεώρημα του Wilson: για $k\gt 1$, ο $k$ διαιρεί τον $(k-1)!+1$ αν και μόνο αν είναι πρώτος. Έτσι κάθε πρώτος δίνει στο άθροισμα 1 και κάθε σύνθετος 0. Το $-1$ διορθώνει τον όρο $k=1$, που δίνει κι αυτός 1. Για $n=20$ προκύπτει $\pi(20)=8$.</div><div style="text-align: justify;">Η εικόνα αφορά μια παραλλαγή με ημίτονα, όπου στον αριθμό $n$ αντιστοιχεί η γωνία\[\frac{(n-1)!+1}{4n}\,\tau,\qquad \tau=2\pi.\]Οι πρώτοι πέφτουν στο πάνω ή στο κάτω άκρο του κύκλου, ενώ οι σύνθετοι, εκτός από τους 4 και 8, μαζεύονται κοντά στο σημείο $(1,0)$.</div><div style="text-align: justify;">Ο C. P. Willans δημοσίευσε τον τύπο το 1964. Δεν βοηθά στην κατανόηση της κατανομής των πρώτων, αφού είναι άλλη γραφή του θεωρήματος του Wilson.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/Willans/TotDWillans.pdf: «π(n) = ⌊½(n−1+Σ_{k=1}^{n−1} cos((k!−k)τ/(2(k+1))))⌋», original «π(n) = −1+Σ⌊cos²((1+(k−1)!)τ/2k)⌋», «published in 1964 by C.P. Willans», «does not contribute to our understanding of the distribution of the primes». Computed with τ=2π: the adapted formula equals primepi(n) for all n≤2000 (n=20: 8.36997821611 → 8), the original for n<200. Angles (1+(n−1)!)τ/4n of the picture recomputed: 1/4 for 2,3,5,13,17,29; 3/4 for 7,11,19,23; 7/16, 1/24, 17/32 for 4, 6, 8.

OLD:
```
alt="THEOREM OF THE DAY: Willans’ Formula"
```
NEW:
```
alt="Κύκλος με γωνίες για κάθε n: οι πρώτοι αριθμοί στα δύο άκρα του κατακόρυφου άξονα, οι σύνθετοι κυρίως κοντά στο (1, 0)"
```
Evidence: image th3i/47_00.jpg viewed; the title in the alt text is replaced by a description.

## 48 — Normal subgroups
OLD:
```
<div class="separator" style="clear: both; text-align: left;"><a href="https://en.wikipedia.org/wiki/Normal_subgroup">Normal Subgroups</a></div>
```
NEW:
```
<div style="text-align: justify;"><b>Ορισμός.</b> Μια υποομάδα $H$ μιας ομάδας $G$ λέγεται κανονική (normal subgroup) αν για κάθε $g\in G$ ισχύει\[gHg^{-1}=H,\]δηλαδή για κάθε $h\in H$ και κάθε $g\in G$ το στοιχείο $ghg^{-1}$ ανήκει στην $H$. Ισοδύναμα, τα αριστερά και τα δεξιά σύμπλοκα συμπίπτουν: $gH=Hg$ για κάθε $g\in G$. Τότε, και μόνο τότε, τα σύμπλοκα σχηματίζουν ομάδα με πράξη $(aH)(bH)=abH$, την ομάδα-πηλίκο $G/H$.</div><div style="text-align: justify;">Παράδειγμα: στην ομάδα $S_3$ των μεταθέσεων τριών στοιχείων, η υποομάδα $\{e,(1\,2\,3),(1\,3\,2)\}$ είναι κανονική. Η $\{e,(1\,2)\}$ δεν είναι, γιατί\[(1\,3)(1\,2)(1\,3)^{-1}=(2\,3).\]Σε αβελιανή ομάδα κάθε υποομάδα είναι κανονική.</div><div style="text-align: justify;">Στην εικόνα εικονίζεται ο Évariste Galois, ο πρώτος που κατάλαβε τη σημασία των κανονικών υποομάδων. Περισσότερα: <a href="https://en.wikipedia.org/wiki/Normal_subgroup">Normal subgroup</a> (Wikipedia, στα αγγλικά).</div>
```
Evidence: Wikipedia raw «Normal subgroup»: «Évariste Galois was the first to realize the importance of the existence of normal subgroups». Computed in S3: A3 stable under all six conjugations, {e,(12)} not: conjugation by (13) gives {e,(23)}. Text taken out of the separator div.

OLD:
```
alt="Normal Subgroups"
```
NEW:
```
alt="Η σχέση gHg⁻¹ = H και πορτρέτο του Évariste Galois"
```
Evidence: image th3i/48_00.jpg viewed; the title in the alt text is replaced by a description.

## 49 — Intersecting permutations
OLD:
```
<div class="separator" style="clear: both; text-align: left;"><span style="background-color: #fce8b2; color: #262626; font-family: Ubuntu; font-size: 16.83px; text-align: justify;">Click on the image.</span></div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω $n\ge 2$ και $\mathcal A$ μια οικογένεια μεταθέσεων του συνόλου $\{1,2,\ldots,n\}$ με την ιδιότητα: για κάθε δύο $f,g\in\mathcal A$ υπάρχει $x$ με $f(x)=g(x)$. Τότε\[|\mathcal A|\le (n-1)!\]Η ισότητα ισχύει μόνο όταν, για κάποια σταθερά $x$ και $y$, η $\mathcal A$ αποτελείται από όλες τις μεταθέσεις $f$ με $f(x)=y$.</div><div style="text-align: justify;">Η εικόνα είναι το ανάπτυγμα ενός κύβου που δείχνει την περίπτωση $n=4$. Σε κάθε έδρα, κάθε χρώμα εμφανίζεται μία φορά σε κάθε γραμμή και στήλη, άρα ορίζει μια μετάθεση. Οι 6 έδρες με τα 4 χρώματα δίνουν και τις 24 μεταθέσεις της $S_4$. Τα τετράγωνα κάθε χρώματος έχουν ίδια θέση στην πρώτη γραμμή όλων των εδρών, οπότε οι 6 μεταθέσεις του σχηματίζουν μέγιστη οικογένεια: $(4-1)!=6$.</div><div style="text-align: justify;">Το άνω φράγμα απέδειξαν οι Michel Deza και Péter Frankl το 1977. Την περίπτωση της ισότητας απέδειξαν οι Peter Cameron και Cheng Yeaw Ku (2003) και, ανεξάρτητα, οι Benoit Larose και Claudia Malvenuto (2004).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/IntersectingPerms/TotDIntersecting.pdf: statement; «upper bound was proved by … Deza and … Frankl in 1977 … condition for equality … Cameron and … Ku, 2003 and, independently, … Larose and … Malvenuto, 2004». Computed: largest intersecting families for n=2,3,4 have 1, 2, 6 members, there are 2, 9, 16 of them, all of the form f(x)=y. Pixels of the picture: the 6 faces × 4 colours give 24 different permutations; each colour has the same place in the first row on all six faces.

OLD:
```
alt="THEOREM OF THE DAY: An Erdos-Ko-Rado Theorem on Intersecting Permutations"
```
NEW:
```
alt="Ανάπτυγμα κύβου με έδρες 4×4 σε τέσσερα χρώματα, με την επιγραφή The Group S₄"
```
Evidence: image th3i/49_00.jpg viewed; the title in the alt text is replaced by a description.

## DUP 37 th7#37
KEEP #37 (6415967926220830151) / DELETE th7 #37 (3582562234034200490): Transversal Matroid, same Theorem of the Day sheet, same PDF link and practically the same picture (viewed); the older post has only «Κάντε κλικ στην εικόνα.» and nothing of its own. Both are live (200).

## DUP 42 th7#45
KEEP #42 (4043517427307732140) / DELETE th7 #45 (8906476998317285956): Green, same Theorem of the Day sheet, same PDF link and practically the same picture (viewed); the older post has only «Κάντε κλικ στην εικόνα.» and nothing of its own. Both are live (200).

## DUP 43 th7#48
KEEP #43 (2490300233975088775) / DELETE th7 #48 (1704095689039701206): Moreau, same Theorem of the Day sheet, same PDF link and practically the same picture (viewed); the older post has only «Κάντε κλικ στην εικόνα.» and nothing of its own. Both are live (200).

## DUP 45 th7#49
KEEP #45 (1170048889413890466) / DELETE th7 #49 (6177209471738165720): Kemeny, same Theorem of the Day sheet, same PDF link and practically the same picture (viewed); the older post has only «Κάντε κλικ στην εικόνα.» and nothing of its own. Both are live (200).

## TITLE 34: Θεώρημα του Cotes: Γινόμενο αποστάσεων από N ισαπέχοντα σημεία ενός κύκλου
## TITLE 35: Το γινόμενο του Euler για το ημίτονο: Το sin z ως άπειρο γινόμενο
## TITLE 36: Θεώρημα του Kuratowski: Πότε ένα γράφημα είναι επίπεδο (K₅ και K₃,₃)
## TITLE 37: Θεώρημα του εγκάρσιου μητροειδούς: Άπληστη ανάθεση εργασιών με ελάχιστο κόστος
## TITLE 38: Θεώρημα σταθερού σημείου του Banach: Κάθε συστολή έχει ένα μόνο σταθερό σημείο
## TITLE 39: Κριτήριο του Leibniz: Πότε συγκλίνει μια εναλλασσόμενη σειρά
## TITLE 40: Θεώρημα του Sylvester (catalecticant): Πολυώνυμα ως αθροίσματα n-οστών δυνάμεων
## TITLE 41: Θεωρήματα του Monge και του Pascal και σημείο Fermat σε πίνακες της Suman Vaze
## TITLE 42: Θεώρημα του Green: Πώς ένα επικαμπύλιο ολοκλήρωμα γίνεται διπλό, με παράδειγμα
## TITLE 43: Τύπος του Moreau: Πόσα περιδέραια γίνονται με χάντρες δοσμένων χρωμάτων;
## TITLE 44: Θεώρημα Anderson–Cameron–Preece: Η ομάδα μονάδων modulo n ως ευθύ γινόμενο
## TITLE 45: Σταθερά του Kemeny: Αναμενόμενα βήματα ως έναν τυχαίο στόχο σε αλυσίδα Markov
## TITLE 46: Λήμμα Cauchy–Frobenius (Burnside): Πόσοι χρωματισμοί ακμών έχει ένα τετράεδρο;
## TITLE 47: Τύπος του Willans: Το πλήθος π(n) των πρώτων αριθμών με συνημίτονα
## TITLE 48: Κανονικές υποομάδες: Τι σημαίνει gHg⁻¹ = H, με παράδειγμα στην S₃
## TITLE 49: Θεώρημα τύπου Erdős–Ko–Rado για μεταθέσεις που συμφωνούν ανά δύο σε κάποιο σημείο

## UNVERIFIED
(none)

## NOTES
- No DRAFT, no DEADLINK. All 12 theoremoftheday.org PDFs of the posts (35, 37–40, 42–47, 49) were opened with WebFetch and read; links of #34, #36, #41, #48 answer.
- #40: the inscription in the picture has the typo «THEROM» and red/blue text added by hand; not essential, the title of the post was empty.
- #37: «Swinnterton-Dyer» is misspelt in the picture (also in the PDF). The PDF calls the six the «remaining» Millennium Problems; I wrote neutrally «έξι προβλήματα», because of the 2026 announcements. The PDF misspells Mirsky as «Mirksy»; corrected.
- #38: the picture is a cut-out of the sheet; its last line stops at «is due to the Polish mathematician Stefan». The text now completes it.
- #46: the picture shows «Ω = 1/|G| Σ fix(g)» because the words «nombre d’orbites de G sur» were cut off: Ω is the set, not the number of orbits. The text states the formula correctly. The PDF is in French, so the link sentence says «στα γαλλικά».
- #47: in the picture «τ/24, n =» is cut (n = 6). The picture uses the sine variant, explained in the text.
- Overlaps in the whole blog, all live and with other content, keep both: #42 / 6126045866182559133 (2026/08/green.html, intuitive explanation); #47 / 2398031724503178297 (2025/10/willans-n.html, formula for the n-th prime) and 4911907754699825007 (2024/11/an-exact-formula-for-primes-willans.html, no text); #41 / the posts on the Fermat point.
- #36 overlaps with 6445668004140137218 (2025/05/kuratowski.html), a Greek text with the same theorem but no example of removing an edge, date or name of discovery; its statement is worded loosely («ισομορφικός με υπογράφο του K₅ … μετά από ακολουθία κατασκευών τύπου διαμέρισης ακμών»). With the new text #36 is the more exact one. Owner may prefer to keep only one; I do not report a DUP.
- Layout: all formulas rendered with MathJax 3 at 390 px width.
- #44 statement checked by brute force; the labels α, β must be allowed in either order (added «για κατάλληλη ονομασία των ριζών»).
- #36, #41, #48 picture links open the picture itself; unchanged.
- Same subject, different content, keep both: #41 / th1 #31 (Monge) and th9 #0 (Pascal hexagram); #42 / th5 #16 (sheet of three theorems) and th8 #15 (video on Green); #46 / th2 #11, #20 (Pólya); #49 / th4 #43 (the set version of Erdős–Ko–Rado); #35 / th3 #28 (product for sinh).

## DESC
- 34: Το γινόμενο των αποστάσεων ενός σημείου ακτίνας από N ισαπέχοντα σημεία μοναδιαίου κύκλου είναι 1 − xᴺ.
- 35: Το ημίτονο γράφεται ως άπειρο γινόμενο, με ειδική περίπτωση το γινόμενο του Wallis και μια ιδιότητα της συνεφαπτομένης.
- 36: Ένα πεπερασμένο γράφημα είναι επίπεδο αν και μόνο αν δεν περιέχει υποδιαίρεση του K₅ ή του K₃,₃.
- 37: Τα μερικά εγκάρσια σύνολα σχηματίζουν μητροειδές, οπότε η άπληστη επιλογή δίνει ανάθεση εργασιών με ελάχιστο κόστος.
- 38: Σε μη κενό πλήρη μετρικό χώρο κάθε συστολή έχει ακριβώς ένα σταθερό σημείο, με παράδειγμα την εξίσωση cos x = x.
- 39: Μια εναλλασσόμενη σειρά με όρους που φθίνουν κατ’ απόλυτη τιμή συγκλίνει αν και μόνο αν οι όροι τείνουν στο 0.
- 40: Το κριτήριο του Sylvester για το πότε ένα ομογενές πολυώνυμο δύο μεταβλητών είναι άθροισμα δυνάμεων γραμμικών παραγόντων.
- 41: Τρεις πίνακες της Suman Vaze για το θεώρημα του Monge, το θεώρημα του Pascal και το σημείο Fermat, με τις διατυπώσεις τους.
- 42: Διατύπωση του θεωρήματος του Green και παράδειγμα σε ημικύκλιο, όπου τα δύο ολοκληρώματα δίνουν την ίδια τιμή.
- 43: Ο τύπος του Moreau μετρά τις κυκλικές διατάξεις από μπάλες δοσμένων χρωμάτων, με παράδειγμα 24 μπάλες σε τρία χρώματα.
- 44: Πότε η ομάδα μονάδων modulo πρώτου n = 6m + 1 είναι γινόμενο τριών κυκλικών ομάδων με γεννήτορες σε αριθμητική πρόοδο.
- 45: Σε αλυσίδα Markov ο αναμενόμενος αριθμός βημάτων ως έναν τυχαίο στόχο δεν εξαρτάται από την αρχική κατάσταση.
- 46: Το λήμμα Cauchy–Frobenius μετρά τροχιές και εφαρμόζεται στους χρωματισμούς των ακμών ενός τετραέδρου με δύο χρώματα.
- 47: Ο τύπος του Willans υπολογίζει το πλήθος των πρώτων ως τον n με συνημίτονα και στηρίζεται στο θεώρημα του Wilson.
- 48: Ορισμός της κανονικής υποομάδας, ισοδύναμη συνθήκη με σύμπλοκα και ένα παράδειγμα με ένα αντιπαράδειγμα στην S₃.
- 49: Οικογένεια μεταθέσεων που ανά δύο συμφωνούν σε κάποιο σημείο έχει το πολύ (n−1)! μέλη· παράδειγμα με την S₄.
