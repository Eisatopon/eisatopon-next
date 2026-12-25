# th7 group C — posts 32–47 (without the deleted 37, 45)

## 32 — Κεντρικό οριακό θεώρημα (βίντεο)
OLD:
```
</iframe></div></div></div>
```
NEW:
```
</iframe></div></div></div><div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(X_1,X_2,\ldots\) ανεξάρτητες και ισόνομες τυχαίες μεταβλητές με μέση τιμή \(\mu\) και πεπερασμένη θετική διασπορά \(\sigma^2\), και έστω \(\overline{X}_n\) ο μέσος όρος των \(n\) πρώτων. Τότε, όταν \(n\to\infty\), η κατανομή του\[\frac{\overline{X}_n-\mu}{\sigma/\sqrt n}\]συγκλίνει στην τυπική κανονική κατανομή \(N(0,1)\).</div><div style="text-align: justify;">Το σημαντικό είναι ότι οι ίδιες οι \(X_i\) δεν χρειάζεται να ακολουθούν κανονική κατανομή.</div><div style="text-align: justify;">Παράδειγμα: ένα δίκαιο ζάρι έχει \(\mu=3{,}5\) και \(\sigma^2=\frac{35}{12}\), και όλες οι ενδείξεις του είναι ισοπίθανες. Ο μέσος όρος 30 ρίψεων όμως ακολουθεί κατά προσέγγιση κανονική κατανομή με μέση τιμή 3,5 και τυπική απόκλιση \(\sqrt{\frac{35}{12\cdot30}}\approx0{,}312\). Η πιθανότητα να βρεθεί από 3 έως και 4 είναι περίπου 90%.</div><div style="text-align: justify;">Το βίντεο (στα αγγλικά) είναι από το κανάλι Dr Nic’s Maths and Stats και εξηγεί τι λέει το θεώρημα και γιατί ισχύει.</div>
```
Evidence: YouTube oembed _YOr_yYPytM (alive): title «The Central Limit Theorem - understanding what it is and why it works», author «Dr Nic's Maths and Stats». Wikipedia raw «Central limit theorem»: «The scaled sum of a sequence of i.i.d. random variables with finite positive variance converges in distribution to the normal distribution». Computed: variance 35/12=2.916667, sqrt(35/12/30)=0.311805; exact distribution of the sum of 30 dice: P(3<=mean<=4)=0.902490.

## 33 — Γενικευμένη ανισότητα Hlawka
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(x_1,\ldots,x_n\) διανύσματα σε χώρο με εσωτερικό γινόμενο (π.χ. στον \(\mathbb{R}^m\)), με \(n\ge3\). Ονομάζουμε \(d_k\) το άθροισμα των μέτρων όλων των αθροισμάτων \(k\) διανυσμάτων:\[d_k=\sum_{|X|=k}\Bigl\|\sum_{i\in X}x_i\Bigr\|.\]Τότε\[d_2+\cdots+d_{n-1}\le(2^{n-2}-1)(d_1+d_n).\]</div><div style="text-align: justify;">Για \(n=3\) προκύπτει η ανισότητα του Hlawka:\[\begin{aligned}&\|x+y\|+\|x+z\|+\|y+z\|\\&\quad\le\|x\|+\|y\|+\|z\|+\|x+y+z\|.\end{aligned}\]</div><div style="text-align: justify;">Αριστερά στην εικόνα είναι τα διανύσματα \((-2,3)\), \((3,6)\), \((5,1)\). Οι διακεκομμένες γραμμές είναι τα αθροίσματα ανά δύο, με συνολικό μήκος \(d_2\approx24{,}69\). Το κόκκινο τετράπλευρο έχει περίμετρο \(d_1+d_3\approx27{,}07\), που είναι πράγματι μεγαλύτερη.</div><div style="text-align: justify;">Δεξιά προστίθεται το \((7,-2)\). Οι πράσινοι κύκλοι είναι τα αθροίσματα ανά δύο και οι κίτρινοι ανά τρία. Εδώ \(d_2+d_3\approx100{,}90\), ενώ το τριπλάσιο της περιμέτρου του κόκκινου πενταγώνου είναι \(3(d_1+d_4)\approx113{,}87\).</div><div style="text-align: justify;">Την ανισότητα των τριών διανυσμάτων δημοσίευσε το 1942 ο Hans Hornich, που την απέδωσε στον Edmund Hlawka. Τη γενίκευση απέδειξαν ο Dragomir Djoković και, ανεξάρτητα, οι Dorothy και Malcolm Smiley.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Hlawka/TotDHlawka.pdf: «for n ≥ 3, d2 + . . . + dn−1 ≤ (2^(n−2) − 1)(d1 + dn)»; «In 1942 … Hans Hornich published an inequality … attributed by Hornich to Edmund Hlawka. The generalisation given here is due to Dragomir Djoković and, independently, to Dorothy Manning Smiley and Malcolm Finley Smiley». Computed with the points read off the picture: 3 vectors d1=15.4128, d2=24.6855, d3=11.6619, d1+d3=27.0747; 4 vectors d2+d3=100.8980, 3(d1+d4)=113.8717; pair sums (1,9),(3,4),(5,1),(8,7),(10,4),(12,-1) and triple sums (6,10),(8,7),(10,2),(15,5) are exactly the circles. 20000 random tests n=3..6: ratio never above 1.

OLD:
```
alt="THEOREM OF THE DAY: A Generalised Hlawka Inequality"
```
NEW:
```
alt="Δύο διαγράμματα διανυσμάτων με τα αθροίσματά τους: ένα κόκκινο τετράπλευρο αριστερά και ένα κόκκινο πεντάγωνο δεξιά"
```
Evidence: image th7i/33_00.jpg viewed; the title in the alt text is replaced by a description.

## 34 — Χρυσός κανόνας του Fermi
OLD:
```
<div class="separator" style="clear: both;"><a href="https://en.wikipedia.org/wiki/Fermi%27s_golden_rule">Fermi's golden rule</a></div>
```
NEW:
```
<div style="text-align: justify;">Ο χρυσός κανόνας του Fermi (Fermi’s golden rule) είναι τύπος της κβαντικής μηχανικής. Δίνει τον ρυθμό μετάβασης, δηλαδή την πιθανότητα ανά μονάδα χρόνου, από μια αρχική ιδιοκατάσταση \(i\) σε ένα συνεχές τελικών καταστάσεων \(f\), όταν στο σύστημα επιδρά μια ασθενής διαταραχή \(H'\):\[\Gamma_{i\to f}=\frac{2\pi}{\hbar}\,\bigl|\langle f|H'|i\rangle\bigr|^2\,\rho(E_f).\]</div><div style="text-align: justify;">Εδώ \(\hbar\) είναι η ανηγμένη σταθερά του Planck, \(\langle f|H'|i\rangle\) το στοιχείο πίνακα της διαταραχής ανάμεσα στις δύο καταστάσεις και \(\rho(E_f)\) η πυκνότητα των καταστάσεων στην ενέργεια \(E_f\) των τελικών καταστάσεων.</div><div style="text-align: justify;">Ο ρυθμός εξαρτάται από το τετράγωνο του στοιχείου πίνακα: αν αυτό διπλασιαστεί, ο ρυθμός τετραπλασιάζεται. Αν είναι μηδέν, η μετάβαση δεν γίνεται σε αυτή την προσέγγιση (πρώτης τάξης).</div><div style="text-align: justify;">Ο κανόνας έχει το όνομα του Enrico Fermi, αλλά πρώτος βρήκε τον τύπο ο Paul Dirac. Περισσότερα: <a href="https://en.wikipedia.org/wiki/Fermi%27s_golden_rule">Fermi’s golden rule (Wikipedia, στα αγγλικά)</a>.</div>
```
Evidence: Wikipedia raw «Fermi's golden rule»: «Although the rule is named after Enrico Fermi, the first to obtain the formula was Paul Dirac»; the formula with <f|H'|i> and rho(E_f) agrees with the picture. The caption was inside a <div class="separator">, now in separate divs.

OLD:
```
alt="Fermi's golden rule"
```
NEW:
```
alt="Ο τύπος του χρυσού κανόνα του Fermi για τον ρυθμό μετάβασης, με την εξήγηση των συμβόλων στα αγγλικά"
```
Evidence: image th7i/34_00.jpg viewed; the title in the alt text is replaced by a description.

## 35 — Κανόνας του L’Hospital
OLD:
```
Κάντε κλικ στην εικόνα.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(a\in\mathbb{R}\) και συναρτήσεις \(f,g\) παραγωγίσιμες σε ένα ανοικτό διάστημα γύρω από το \(a\), εκτός ίσως από το ίδιο το \(a\), με \(g'(x)\ne0\) εκεί. Υποθέτουμε ότι, όταν \(x\to a\), είτε \(f(x)\to0\) και \(g(x)\to0\), είτε \(|f(x)|\to\infty\) και \(|g(x)|\to\infty\). Αν υπάρχει το όριο του \(\frac{f'(x)}{g'(x)}\) (πεπερασμένο ή άπειρο), τότε\[\lim_{x\to a}\frac{f(x)}{g(x)}=\lim_{x\to a}\frac{f'(x)}{g'(x)}.\]</div><div style="text-align: justify;">Ο κανόνας ισχύει και για πλευρικά όρια. Η εικόνα δείχνει τέσσερις γραφικές παραστάσεις με όριο στο 0:</div><div style="text-align: justify;">Κόκκινη, μορφή \(\frac00\):\[\lim_{x\to0}\frac{\sin x}{x}=\lim_{x\to0}\frac{\cos x}{1}=1.\]Η κίτρινη είναι το \(\cos x\).</div><div style="text-align: justify;">Μπλε, μορφή \(\frac{\infty}{\infty}\) αφού γράψουμε \(x\ln x=\frac{\ln x}{1/x}\):\[\begin{aligned}\lim_{x\to0^+}x\ln x&=\lim_{x\to0^+}\frac{1/x}{-1/x^2}\\&=\lim_{x\to0^+}(-x)=0.\end{aligned}\]</div><div style="text-align: justify;">Πράσινη: \(x^x=e^{x\ln x}\to e^0=1\) όταν \(x\to0^+\).</div><div style="text-align: justify;">Στους άξονες της εικόνας \(\tau=2\pi\). Προσοχή: το πρώτο παράδειγμα δεν είναι απόδειξη του ορίου, γιατί η παράγωγος του \(\sin x\) βρίσκεται με τη βοήθεια αυτού ακριβώς του ορίου.</div><div style="text-align: justify;">Τον κανόνα τον βρήκε ο Johann Bernoulli. Τον δημοσίευσε ο Guillaume de l’Hospital στο βιβλίο του το 1696.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/LHospital/TotDLHospital.pdf: hypotheses («differentiable except possibly at x = a, with g′(x) being nowhere zero … lim f = lim g = 0 or |lim f| = |lim g| = ∞ … provided this limit exists»), the examples sin x/x, x ln x, x^x and the remark on circularity. Wikipedia raw «L'Hôpital's rule»: «published it in his 1696 textbook after learning it from his tutor, the Swiss mathematician Johann Bernoulli». sympy limits: 1, 0, 1.

OLD:
```
alt="THEOREM OF THE DAY: L’ Hospital’s Rule"
```
NEW:
```
alt="Οι γραφικές παραστάσεις των cos x, (sin x)/x, x ln x και x στη x, μαζί με τον τύπο του κανόνα του L’Hospital"
```
Evidence: image th7i/35_00.jpg viewed; the title in the alt text is replaced by a description.

## 36 — Νόμοι του De Morgan
OLD:
```
Κάντε κλικ στην εικόνα.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε δύο στοιχεία \(x,y\) μιας άλγεβρας Boole, με πράξεις \(+,\times\) και συμπλήρωμα \({}'\), ισχύουν\[(x+y)'=x'\times y',\qquad (x\times y)'=x'+y'.\]</div><div style="text-align: justify;">Στα σύνολα οι ίδιοι νόμοι γράφονται\[(x\cup y)'=x'\cap y',\qquad (x\cap y)'=x'\cup y',\]και στη λογική\[\begin{aligned}\neg(x\vee y)&=\neg x\wedge\neg y,\\ \neg(x\wedge y)&=\neg x\vee\neg y.\end{aligned}\]</div><div style="text-align: justify;">Η εικόνα δείχνει τον πρώτο νόμο με δύο τρόπους. Επάνω, το γραμμοσκιασμένο μέρος είναι το \((x\cup y)'\), δηλαδή ό,τι βρίσκεται έξω και από τους δύο κύκλους. Κάτω, ένα λογικό κύκλωμα δίνει το \(\neg(x\vee y)\): μια πύλη OR και μετά μια πύλη NOT.</div><div style="text-align: justify;">Παράδειγμα στο \(\{1,2,\ldots,10\}\): έστω \(x\) οι άρτιοι και \(y\) τα πολλαπλάσια του 3. Τότε\[\begin{aligned}(x\cup y)'&=\{1,5,7\},\\ x'\cap y'&=\{1,3,5,7,9\}\\&\quad\cap\{1,2,4,5,7,8,10\}\\&=\{1,5,7\}.\end{aligned}\]</div><div style="text-align: justify;">Οι νόμοι έχουν το όνομα του Augustus De Morgan (1806–1871), πρώτου προέδρου της Μαθηματικής Εταιρείας του Λονδίνου.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/DeMorgan/TotDDeMorgan.pdf: «(x + y)′ = x′ × y′, and (x × y)′ = x′ + y′»; «set-theoretic, logic circuit and truth table guises»; «Augustus De Morgan (1806–1871) … London Mathematical Society, whose first president he was». Wikipedia raw «De Morgan's laws»: same laws. Computed: both sides {1,5,7}.

OLD:
```
alt="THEOREM OF THE DAY: De Morgan’s Laws"
```
NEW:
```
alt="Διάγραμμα Venn με γραμμοσκιασμένο το συμπλήρωμα της ένωσης δύο συνόλων και λογικό κύκλωμα με πύλες OR και NOT"
```
Evidence: image th7i/36_00.jpg viewed; the title in the alt text is replaced by a description.

## 38 — Κανόνας του Sarrus
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Κανόνας.</b> Η ορίζουσα ενός πίνακα \(3\times3\) είναι το άθροισμα τριών «κατηφορικών» διαγώνιων γινομένων μείον το άθροισμα τριών «ανηφορικών»:\[\begin{aligned}\det A&=a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}\\&\quad-a_{13}a_{22}a_{31}-a_{11}a_{23}a_{32}-a_{12}a_{21}a_{33}.\end{aligned}\]Συνήθως ξαναγράφουμε τις δύο πρώτες στήλες δίπλα στον πίνακα, για να φαίνονται οι διαγώνιοι. Το σχήμα αυτό δεν επεκτείνεται σε μεγαλύτερους πίνακες.</div><div style="text-align: justify;">Δεξιά στην εικόνα ο κανόνας διαβάζεται γεωμετρικά, στο προβολικό επίπεδο τάξης 3. Τα σημεία είναι τα 9 στοιχεία του πίνακα και τέσσερα ακόμη, με τιμές \(R=0\), \(C=0\), \(P=+1\), \(M=-1\). Σε καθεμία από τις 13 ευθείες πολλαπλασιάζουμε τις τιμές των τεσσάρων σημείων της και προσθέτουμε τα γινόμενα. Οι γραμμές και οι στήλες δίνουν 0, οι ευθείες από το \(P\) τα θετικά γινόμενα και οι ευθείες από το \(M\) τα αρνητικά.</div><div style="text-align: justify;">Αριστερά, ένας πίνακας μετατρέπει το μικρό μωβ τετράεδρο στο μεγάλο κόκκινο. Ο όγκος πολλαπλασιάζεται επί την απόλυτη τιμή της ορίζουσας:\[\begin{vmatrix}1&2&4\\2&1&0\\3&-1&2\end{vmatrix}=-26,\]γιατί \((2+0-8)-(12+0+8)=-26\), άρα ο όγκος γίνεται 26 φορές μεγαλύτερος.</div><div style="text-align: justify;">Ο κανόνας έχει το όνομα του Pierre Frédéric Sarrus (1798–1861), που δίδαξε στο Πανεπιστήμιο του Στρασβούργου.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Sarrus/TotDSarrus.pdf: «the line at infinity consist of points R, C, P and M, assigned the values 0, 0, +1 and −1»; det A = sum over lines of the products; red tetrahedron (0,0,0),(1,2,4),(2,1,0),(3,−1,2), «volume is 26 × 1/6 … determinant −26»; «Pierre Frédéric Sarrus (1798–1861) taught for thirty years at the University of Strasbourg». sympy: sum over the 13 lines minus det A = 0 identically; det = -26, products 2,0,-8 and 12,0,8. Wikipedia raw «Rule of Sarrus»: same expansion; no similar scheme for larger matrices.

OLD:
```
alt="THEOREM OF THE DAY: The Rule of Sarrus"
```
NEW:
```
alt="Αριστερά δύο τετράεδρα στον χώρο, δεξιά τα στοιχεία πίνακα 3×3 ενωμένα με γραμμές που καταλήγουν σε τέσσερα κίτρινα σημεία"
```
Evidence: image th7i/38_00.jpg viewed; the title in the alt text is replaced by a description.

## 39 — Χρωματισμός δρόμων
OLD:
```
In graph theory the road coloring theorem, known previously as the road coloring conjecture, deals with synchronized instructions. The issue involves whether by using such instructions, one can reach or locate an object or destination from any other point within a network (which might be a representation of city streets or a maze).&nbsp;
```
NEW:
```
Σε μια πόλη με μονόδρομους, από κάθε διασταύρωση φεύγουν ακριβώς \(k\) δρόμοι. Μπορούμε να βάψουμε τους δρόμους με \(k\) χρώματα ώστε μία και μόνη λίστα οδηγιών, π.χ. «μπλε, κόκκινο, κόκκινο…», να οδηγεί στο ίδιο σημείο απ’ όπου κι αν ξεκινήσουμε; Αυτό εξετάζει το θεώρημα του χρωματισμού δρόμων (road coloring theorem).
```
Evidence: Wikipedia raw «Road coloring theorem»: the coloring labels the outgoing edges of each vertex with 1..k and one word w brings all paths to v.

OLD:
```
In the real world, this phenomenon would be as if you called a friend to ask for directions to his house, and he gave you a set of directions that worked no matter where you started from. This theorem also has implications in symbolic dynamics.
```
NEW:
```
<b>Θεώρημα.</b> Έστω πεπερασμένο κατευθυνόμενο γράφημα που είναι ισχυρά συνεκτικό (από κάθε κορυφή φτάνουμε σε κάθε άλλη) και απεριοδικό (ο μέγιστος κοινός διαιρέτης των μηκών των κύκλων του είναι 1). Αν από κάθε κορυφή φεύγουν ακριβώς \(k\) ακμές, τότε οι ακμές χρωματίζονται με \(k\) χρώματα, ώστε από κάθε κορυφή να φεύγει μία ακμή από κάθε χρώμα και να υπάρχει ακολουθία χρωμάτων που οδηγεί όλες τις κορυφές στην ίδια κορυφή.</div><div style="text-align: justify;">Στο γράφημα της εικόνας (8 κορυφές, \(k=2\)) η διαδρομή «μπλε, κόκκινο, κόκκινο» τρεις φορές στη σειρά καταλήγει πάντα στην κίτρινη κορυφή. Η διαδρομή «μπλε, μπλε, κόκκινο» τρεις φορές καταλήγει πάντα στην πράσινη.
```
Evidence: Wikipedia raw: «Every finite strongly connected aperiodic graph of uniform out-degree has a synchronizing coloring»; «blue-red-red—blue-red-red—blue-red-red … yellow vertex»; «blue-blue-red … green». Computed on the 16 edges read off the picture: (BRR)^3 sends all 8 vertices to yellow, (BBR)^3 all to green, after two repetitions still two different vertices; graph strongly connected and aperiodic (networkx).

OLD:
```
The theorem was first conjectured by Roy Adler and Benjamin Weiss.&nbsp;It was proved by Avraham Trahtman.
```
NEW:
```
Την εικασία διατύπωσαν οι Roy Adler και Benjamin Weiss το 1970. Την απέδειξε ο Avraham Trahtman· η απόδειξή του δημοσιεύτηκε το 2009. Το θεώρημα έχει εφαρμογές και στη συμβολική δυναμική.
```
Evidence: Wikipedia raw: Adler–Weiss 1970, «proved by Avraham Trahtman in 2009» (Israel J. Math. 172, 2009; arXiv 0709.0099); «also has implications in symbolic dynamics».

OLD:
```
Read more »
```
NEW:
```
Περισσότερα: Road coloring theorem (Wikipedia, στα αγγλικά)
```
Evidence: English link text replaced; link unchanged.

OLD:
```
alt="Road coloring theorem"
```
NEW:
```
alt="Κατευθυνόμενο γράφημα με οκτώ κορυφές, μία κίτρινη και μία πράσινη, και ακμές χρωματισμένες κόκκινες και μπλε"
```
Evidence: image th7i/39_00.jpg viewed; the title in the alt text is replaced by a description.

## 40 — Τύπος της δευτεροβάθμιας
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω μιγαδικοί αριθμοί \(a,b,c\) με \(a\ne0\). Η εξίσωση \(ax^2+2bx+c=0\) έχει λύσεις, που μπορεί να συμπίπτουν, τις\[x=\frac{-b\pm\sqrt{b^2-ac}}{a}.\]</div><div style="text-align: justify;">Ο τύπος της εικόνας δεν είναι λάθος: διαφέρει από τον σχολικό επειδή ο συντελεστής του \(x\) γράφεται \(2b\). Για την εξίσωση \(ax^2+\beta x+c=0\) βάζουμε \(b=\frac{\beta}{2}\) και παίρνουμε τον γνωστό τύπο\[x=\frac{-\beta\pm\sqrt{\beta^2-4ac}}{2a}.\]</div><div style="text-align: justify;">Η παραβολή της εικόνας λύνει ένα πρακτικό πρόβλημα. Θέλουμε κορνίζα πλάτους \(x\) cm για έναν πίνακα \(70\times100\) cm, από φύλλο ξύλου \(100\times150\) cm. Το εμβαδόν της κορνίζας είναι \(4x^2+340x\), άρα πρέπει\[4x^2+340x-15000\le0.\]Με \(a=4\), \(b=170\), \(c=-15000\) βρίσκουμε\[x=\frac{-170\pm\sqrt{88900}}{4},\]δηλαδή \(x\approx32{,}04\) ή \(x\approx-117{,}04\). Το πλάτος δεν μπορεί λοιπόν να ξεπεράσει τα 32,04 cm. Στην κορνίζα που φαίνεται κάτω δεξιά το ξύλο κόπηκε σε λωρίδες των 30 cm.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Quadratic/TotDQuadratic.pdf: «The quadratic equation ax2 + 2bx + c = 0, with complex values of a, b and c, is solved by …»; «picture 70cm × 100cm … 100cm × 150cm sheet of walnut … 4x2 + 340x − 15000 ≤ 0 … ≈32.04 … strips of width 30cm». Computed: 170^2+4*15000=88900, roots 32.040258 and -117.040258; frame area 2*100x+2*70x+4x^2.

OLD:
```
alt="THEOREM OF THE DAY: The Quadratic Formula"
```
NEW:
```
alt="Ο τύπος λύσεων της δευτεροβάθμιας εξίσωσης, μια παραβολή με σκιασμένο το μέρος κάτω από τον άξονα και μια ξύλινη κορνίζα"
```
Evidence: image th7i/40_00.jpg viewed; the title in the alt text is replaced by a description.

## 41 — Θεώρημα ισοδυναμίας του Bose
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω ακέραιος \(n\ge2\). Υπάρχει πεπερασμένο προβολικό επίπεδο τάξης \(n\) αν και μόνο αν υπάρχει πλήρες σύνολο \(n-1\) ανά δύο ορθογώνιων λατινικών τετραγώνων τάξης \(n\).</div><div style="text-align: justify;">Λατινικό τετράγωνο είναι ένας πίνακας \(n\times n\) με \(n\) σύμβολα, καθένα από μία φορά σε κάθε γραμμή και στήλη. Δύο τέτοια τετράγωνα είναι ορθογώνια αν, όταν τα βάλουμε το ένα πάνω στο άλλο, κάθε ζεύγος συμβόλων εμφανίζεται ακριβώς μία φορά.</div><div style="text-align: justify;">Προβολικό επίπεδο τάξης \(n\) είναι ένα σύστημα \(n^2+n+1\) σημείων και άλλων τόσων ευθειών, με \(n+1\) σημεία σε κάθε ευθεία. Από δύο σημεία περνά ακριβώς μία ευθεία και δύο ευθείες έχουν ακριβώς ένα κοινό σημείο.</div><div style="text-align: justify;">Η εικόνα δείχνει την περίπτωση \(n=3\): 13 σημεία, που είναι οι 13 αξίες της τράπουλας, και 13 ευθείες με 4 σημεία η καθεμία. Οι γραμμές του τετραγώνου με τα χαρτιά 2 έως 10 συναντιούνται στο J και οι στήλες στο Q. Οι ευθείες προς τα K και A προκύπτουν από δύο ορθογώνια λατινικά τετράγωνα, π.χ. οι 2, 7, 9, K και 2, 6, 10, A. Η τελευταία ευθεία είναι η J, Q, K, A.</div><div style="text-align: justify;">Ο Raj Chandra Bose κατασκεύασε το 1938 πλήρη σύνολα τέτοιων τετραγώνων από πεπερασμένα σώματα. Την κατασκευή είχε βρει ήδη το 1896 ο Eliakim Moore.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/MOLS/TotDMOLSsmall.pdf: statement; «n2 + n + 1 lines each having n + 1 points … every pair of lines meets at exactly one point; every pair of points is joined by exactly one line»; «Raj Chandra Bose who, in 1938, constructed complete sets of MOLS for all finite fields … already discovered … by Eliakim Moore in 1896». Computed from the two Latin squares of the PDF: 13 lines, all 78 pairs of values in exactly one line, any two lines share exactly one value, the 9 superimposed pairs are different.

OLD:
```
alt="THEOREM OF THE DAY: The Bose Equivalence Theorem in Design Theory"
```
NEW:
```
alt="Το προβολικό επίπεδο τάξης 3 με τις 13 αξίες της τράπουλας ως σημεία, ενωμένες με γραμμές"
```
Evidence: image th7i/41_00.jpg viewed; the title in the alt text is replaced by a description.

## 42 — Τέσσερα χρώματα: χάρτης των ΗΠΑ
OLD:
```
First posed in 1852, the four color theorem states that no more than four colors are needed to color the regions of a map so that no two adjacent regions share the same color. It was the first major theorem to be proved using a computer in 1976.&nbsp;
```
NEW:
```
<b>Θεώρημα των τεσσάρων χρωμάτων.</b> Οι περιοχές κάθε επίπεδου χάρτη, όπου κάθε περιοχή είναι ένα ενιαίο κομμάτι, χρωματίζονται με το πολύ τέσσερα χρώματα ώστε δύο γειτονικές περιοχές να μην έχουν ποτέ το ίδιο. Γειτονικές λέγονται όσες έχουν κοινό τμήμα συνόρου και όχι μόνο κοινό σημείο.
```
Evidence: Picture text: «Given any separation of a plane into contiguous regions … no more than four colors … (those sharing a common boundary segment, not just a point)»; Wikipedia raw «Four color theorem»: «Adjacent means that two regions share a common boundary of non-zero length».

OLD:
```
The theorem was first proposed in 1852 by Francis Guthrie and later formalized by mathematicians including Augustus De Morgan and Arthur Cayley.&nbsp;
```
NEW:
```
Στην εικόνα οι 48 συνεχόμενες πολιτείες των ΗΠΑ έχουν χρωματιστεί με τέσσερα χρώματα. Με τρία δεν γίνεται: η Νεβάδα περιβάλλεται από πέντε πολιτείες (Όρεγκον, Άινταχο, Γιούτα, Αριζόνα, Καλιφόρνια), που καθεμία συνορεύει με την επόμενη. Ένας κύκλος με πέντε περιοχές θέλει ήδη τρία χρώματα και η Νεβάδα, που τις αγγίζει όλες, χρειάζεται τέταρτο.
```
Evidence: Computed: 48 states, 105 borders; the colours read off the picture (12 blue, 13 red, 12 green, 11 tan) give no border with equal colours; the neighbours of Nevada form a 5-cycle and brute force finds no 3-colouring of these six states.

OLD:
```
It was finally proved in 1976 by Kenneth Appel and Wolfgang Haken using a computer-assisted proof, which was controversial at the time because it relied heavily on extensive computer calculations that were not feasibly verifiable by hand.&nbsp;
```
NEW:
```
Το ερώτημα έθεσε ο Francis Guthrie το 1852 και έγινε γνωστό μέσα από τον Augustus De Morgan. Το 1879 το δημοσίευσε και ο Arthur Cayley. Την απόδειξη έδωσαν το 1976 οι Kenneth Appel και Wolfgang Haken.
```
Evidence: Wikipedia raw: De Morgan's letter of 1852 about «a student of mine [Guthrie]»; «Another early published reference by Cayley (1879)»; Appel and Haken «announced, on June 21, 1976 … that they had proved the theorem».

OLD:
```
This was the first major theorem to be proved using a computer.
```
NEW:
```
Ήταν το πρώτο μεγάλο θεώρημα που αποδείχτηκε με εκτεταμένη χρήση υπολογιστή. Τότε προκάλεσε συζητήσεις, γιατί ο έλεγχος όλων των περιπτώσεων δεν μπορούσε πρακτικά να γίνει με το χέρι.
```
Evidence: The same sentence stood twice in the post; Wikipedia raw: «it was the first major theorem to be proved with extensive computer assistance».

OLD:
```
<a href="https://twitter.com/PhysInHistory">@PhysInHistory</a>
```
NEW:
```
Πηγή εικόνας: <a href="https://twitter.com/PhysInHistory">@PhysInHistory</a>
```
Evidence: The picture is signed «Physics in History».

OLD:
```
alt="The Four Color Theorem"
```
NEW:
```
alt="Χάρτης των ΗΠΑ με τις πολιτείες χρωματισμένες με τέσσερα χρώματα, ώστε γειτονικές πολιτείες να έχουν διαφορετικό χρώμα"
```
Evidence: image th7i/42_00.jpg viewed; the title in the alt text is replaced by a description.

## 43 — Θεώρημα του Kőnig
OLD:
```
In a bipartite graph the cardinality of a minimum cover is equal to the cardinality of a maximum matching.
```
NEW:
```
<b>Θεώρημα.</b> Σε κάθε πεπερασμένο διμερές γράφημα το πλήθος των κορυφών ενός ελάχιστου καλύμματος είναι ίσο με το πλήθος των ακμών ενός μέγιστου ταιριάσματος.
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/KonigMatching/TotDKonigMatching.pdf, the same sentence; Wikipedia raw «Kőnig's theorem (graph theory)»: «in any bipartite graph, the minimum vertex cover set and the maximum matching set have in fact the same size».

OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;">Διμερές λέγεται το γράφημα που οι κορυφές του βάφονται με δύο χρώματα χωρίς να ενώνει καμία ακμή κορυφές του ίδιου χρώματος. Κάλυμμα είναι ένα σύνολο κορυφών που περιέχει τουλάχιστον ένα άκρο κάθε ακμής. Ταίριασμα είναι ένα σύνολο ακμών χωρίς κοινά άκρα.</div><div style="text-align: justify;">Η εικόνα δείχνει μια πινακοθήκη: οι διάδρομοι είναι οι ακμές, και οι οκτώ πύργοι μαζί με τις δύο εισόδους είναι οι κορυφές. Πόσες κάμερες χρειάζονται στις κορυφές για να φυλάγονται όλοι οι διάδρομοι; Αυτό είναι πρόβλημα ελάχιστου καλύμματος και η απάντηση είναι πέντε.</div><div style="text-align: justify;">Το γράφημα της πινακοθήκης έχει τρίγωνα, άρα δεν είναι διμερές. Έχει και ταίριασμα με πέντε ακμές, αλλά αυτό δεν το εγγυάται το θεώρημα. Χωρίς την υπόθεση «διμερές» η ισότητα μπορεί να χαλάσει: ένα απλό τρίγωνο έχει μέγιστο ταίριασμα με 1 ακμή και ελάχιστο κάλυμμα με 2 κορυφές.</div><div style="text-align: justify;">Το θεώρημα απέδειξε ο Ούγγρος μαθηματικός Dénes Kőnig το 1931.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: Same PDF: art gallery with corridors, graph with vertices a–j and 14 edges, «The graph on the far left is not bipartite», minimum cover {c, e, g, h, i}; «Dénes Kőnig’s 1931 ‘minimax’ theorem». Computed: minimum cover 5, maximum matching 5 (ac, be, dg, fi, hj), graph not bipartite.

OLD:
```
alt="THEOREM OF THE DAY: Konig’s Bipartite Matching Theorem"
```
NEW:
```
alt="Κτίριο με γαλάζιους διαδρόμους που συναντιούνται σε οκτώ κόκκινους πύργους, με δύο εισόδους και μια ουγγρική σημαία"
```
Evidence: image th7i/43_00.jpg viewed; the title in the alt text is replaced by a description.

## 44 — Θεώρημα Robertson–Seymour
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Σε κάθε άπειρη ακολουθία πεπερασμένων γραφημάτων \(G_1,G_2,G_3,\ldots\) υπάρχουν δείκτες \(i\lt j\) ώστε το \(G_i\) να είναι ελάσσον (minor) του \(G_j\).</div><div style="text-align: justify;">Ελάσσον ενός γραφήματος είναι ό,τι προκύπτει αν διαγράψουμε κορυφές ή ακμές και συστείλουμε ακμές, δηλαδή ενώσουμε τα άκρα τους σε μία κορυφή.</div><div style="text-align: justify;">Συνέπεια: κάθε ιδιότητα που κληρονομείται στα ελάσσονα περιγράφεται με πεπερασμένο πλήθος απαγορευμένων γραφημάτων. Για την επιπεδότητα, για παράδειγμα, αυτά είναι τα \(K_5\) και \(K_{3,3}\).</div><div style="text-align: justify;">Η εικόνα δείχνει τρία γραφήματα μιας άπειρης ακολουθίας: 3, 4 και πολλές μαύρες κορυφές σε κύκλο, με κάθε δύο διαδοχικές να ενώνονται με δύο δρόμους μέσα από πράσινες κορυφές. Το πρώτο είναι ελάσσον του δεύτερου, γιατί αρκεί να συστείλουμε δύο διαδοχικές μαύρες κορυφές και τους δρόμους ανάμεσά τους σε μία. Αν όμως επιτρέπαμε μόνο διαγραφές και αντικατάσταση δρόμων με ακμές (τοπολογικά ελάσσονα), κανένα γράφημα της ακολουθίας δεν θα προέκυπτε από άλλο και το θεώρημα δεν θα ίσχυε.</div><div style="text-align: justify;">Οι Neil Robertson και Paul Seymour το απέδειξαν σε μια σειρά είκοσι εργασιών, από το 1983 έως το 2004.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Robertson-Seymour/TotDRobertsonSeymour.pdf: «well-quasi-ordered by graph minors … any infinite sequence x0, x1, … contains some pair»; «The infinite sequence shown here is well-quasi-ordered by graph minors but not by topological minors»; «for planarity, K5 and K3,3». Wikipedia raw «Robertson–Seymour theorem»: «proved it in a series of twenty papers spanning over 500 pages from 1983 to 2004».

OLD:
```
alt="THEOREM OF THE DAY: The Robertson–Seymour Graph Minors Theorem"
```
NEW:
```
alt="Τρία γραφήματα σε σχήμα κύκλου: διαδοχικές μαύρες κορυφές ενώνονται με δύο δρόμους μέσα από πράσινες κορυφές"
```
Evidence: image th7i/44_00.jpg viewed; the title in the alt text is replaced by a description.

## 46 — Θεώρημα Robin–Lagarias
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(\sigma(n)\) το άθροισμα των θετικών διαιρετών του \(n\) και \(H_n=1+\frac12+\cdots+\frac1n\) ο \(n\)-οστός αρμονικός αριθμός. Η υπόθεση Riemann είναι ισοδύναμη με την πρόταση ότι για κάθε \(n\ge1\)\[\sigma(n)\le H_n+e^{H_n}\ln H_n.\]</div><div style="text-align: justify;">Παράδειγμα με \(n=6\): \(\sigma(6)=1+2+3+6=12\) και \(H_6=2{,}45\). Το δεξί μέλος είναι \(2{,}45+e^{2{,}45}\ln 2{,}45\approx12{,}83\), άρα η ανισότητα ισχύει. Η εικόνα γράφει 12,88 επειδή στρογγυλοποιεί τους παράγοντες πριν από τον πολλαπλασιασμό. Για \(n=1\) τα δύο μέλη είναι ίσα με 1.</div><div style="text-align: justify;">Η υπόθεση Riemann λέει ότι όλα τα μη τετριμμένα μηδενικά της συνάρτησης \(\zeta\) έχουν πραγματικό μέρος \(\frac12\). Στην εικόνα, δίπλα στον Bernhard Riemann, οι κόκκινες σφαίρες είναι τιμές της \(\zeta\), από \(\zeta(0)=-\frac12\) έως \(\zeta(10)\approx1{,}001\).</div><div style="text-align: justify;">Το 1984 ο Guy Robin έδειξε μια παρόμοια ισοδυναμία, για \(n\gt5040\). Το 2002 ο Jeffrey Lagarias της έδωσε την παραπάνω στοιχειώδη μορφή.</div><div style="text-align: justify;">Τον Νοέμβριο του 2026 ο Levent Alpöge ανακοίνωσε απόδειξη της υπόθεσης Riemann, που έγινε με τη βοήθεια τεχνητής νοημοσύνης και πέρασε τον έλεγχο του συστήματος Lean. Η αξιολόγησή της από τη μαθηματική κοινότητα συνεχίζεται.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/RobinLagarias/TotDRobinLagarias.pdf: statement; «In 1984 Guy Robin … for all n > 7!, σ(n) < e^γ n log log n»; «in 2002 Jeffrey Lagarias». Computed: exp(2.45)=11.588347, ln 2.45=0.896088, right side 12.834179 (the 12.88 of the picture comes from 11.59×0.90); for 2<=n<=10^6 the smallest difference is 0.317169 at n=2, equality at n=1; ζ(10)=1.000995. 7!=5040. Status: MathWorld «Riemann Hypothesis»: «Levent Alpöge (2026a) proved the Riemann hypothesis working with Anthropic's Claude and released the proof in Lean on November 20, 2026. Lean's kernel and independently implemented proof checkers accepted the formal proof»; Clay «prize evaluation continues to consider correctness and broad mathematical acceptance».

OLD:
```
alt="THEOREM OF THE DAY: The Robin–Lagarias Theorem"
```
NEW:
```
alt="Πορτρέτο του Bernhard Riemann μπροστά σε γραφική παράσταση τιμών της συνάρτησης ζήτα και το παράδειγμα με n = 6"
```
Evidence: image th7i/46_00.jpg viewed; the title in the alt text is replaced by a description.

## 47 — Εικασία 1-2-3
OLD:
```
<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα (πρώην εικασία 1-2-3).</b> Σε κάθε πεπερασμένο συνεκτικό γράφημα με τουλάχιστον τρεις κορυφές μπορούμε να βάλουμε σε κάθε ακμή έναν από τους αριθμούς 1, 2, 3, ώστε δύο γειτονικές κορυφές να έχουν πάντα διαφορετικό άθροισμα των αριθμών στις ακμές τους.</div><div style="text-align: justify;">Αντί για αριθμούς μπορούμε να σκεφτούμε ότι κάθε ακμή γίνεται απλή, διπλή ή τριπλή. Τότε το άθροισμα είναι ο βαθμός της κορυφής, δηλαδή το πλήθος των ακμών που καταλήγουν σε αυτήν.</div><div style="text-align: justify;">Στο αριστερό γράφημα της εικόνας οι γειτονικές κορυφές έχουν ήδη διαφορετικούς βαθμούς, άρα αρκεί παντού το 1. Στο γράφημα του Petersen, δεξιά, όλες οι κορυφές έχουν βαθμό 3, οπότε το 1 δεν φτάνει. Φτάνουν όμως τα 1 και 2: αρκεί να διπλασιάσουμε έξι κατάλληλες ακμές.</div><div style="text-align: justify;">Ο αριθμός 3 δεν μπορεί να μικρύνει. Σε ένα τρίγωνο με ακμές 1 ή 2, δύο ακμές θα έχουν τον ίδιο αριθμό και τα δύο μη κοινά άκρα τους θα έχουν ίσα αθροίσματα. Με 1, 2, 3 τα αθροίσματα είναι 3, 4, 5.</div><div style="text-align: justify;">Την εικασία διατύπωσαν το 2004 οι Karoński, Łuczak και Thomason. Την απέδειξε ο Ralph Keusch και η εργασία του δημοσιεύτηκε το 2024 στο Journal of Combinatorial Theory, Series B.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/DegreeColourable/TotDDegreeColourable.pdf: statement and «This conjecture was resolved in 2024 by Ralph Keusch». arXiv 2303.02611 abstract: «for every graph without isolated edge, the edges can be assigned weights from {1,2,3} so that no two neighbors receive the same sum of incident edge weights. This solves a conjecture of Karoński, Luczak, and Thomason from 2004»; Journal of Combinatorial Theory, Series B 166, May 2024. Computed: brute force on the Petersen graph: 6 doubled edges are enough and fewer are not (the PDF text says five, but the degrees in its drawing add up to 42 = 30+2·6); cycles of length 3..10 need 3 except lengths 4 and 8, which need 2; triangle 1,2,3 gives sums 3,4,5.

OLD:
```
alt="THEOREM OF THE DAY: The 1-2-3 Conjecture"
```
NEW:
```
alt="Ένα γράφημα με εννέα κορυφές και το γράφημα του Petersen, με τον βαθμό γραμμένο σε κάθε κορυφή"
```
Evidence: image th7i/47_00.jpg viewed; the title in the alt text is replaced by a description.

## DUP 35 2346003412335251250
KEEP 35 (2447251797017083036, https://www.eisatopon.gr/2024/04/theorem-of-day-lhospitals-rule.html) / DELETE 2346003412335251250 (https://www.eisatopon.gr/2025/01/theorem-of-day-lhospitals-rule.html).
Reason: same sheet, same PDF link. The 2025 post has only a crop of the same graph (without the colour legend) and one line of text. The picture of 35 includes the legend and 35 gets the complete statement, examples and history here. The labels «Ανάλυση» and «Μαθηματικά κατεύθυνσης Γ Λυκείου» of the deleted post can be added to 35.

## DUP 47 5723823658670894735
KEEP 47 (617930192475465815, https://www.eisatopon.gr/2024/04/theorem-of-day-1-2-3-conjecture.html) / DELETE 5723823658670894735 = th8 #14 (https://www.eisatopon.gr/2024/02/theorem-of-day-1-2-3-conjecture.html).
Reason: same sheet, same PDF link, same two graphs. The picture of 47 is larger and has the captions. The only extra of the older post is an English note by the author of the site about Keusch and JCT-B; that information is in the new text of 47. The label «Γράφοι» of the deleted post can be added to 47.

## TITLE 32: Κεντρικό οριακό θεώρημα: Τι λέει και γιατί ισχύει (βίντεο στα αγγλικά)
## TITLE 33: Ανισότητα Hlawka για μέτρα αθροισμάτων διανυσμάτων και η γενίκευσή της
## TITLE 34: Χρυσός κανόνας του Fermi: Ο τύπος για τον ρυθμό μετάβασης στην κβαντική φυσική
## TITLE 35: Κανόνας του L’Hospital για 0/0 και ∞/∞: Τα όρια των (sin x)/x, x ln x και xˣ στο 0
## TITLE 36: Νόμοι του De Morgan με διάγραμμα Venn, λογικό κύκλωμα και παράδειγμα
## TITLE 38: Κανόνας του Sarrus για ορίζουσες 3×3 και το προβολικό επίπεδο τάξης 3
## TITLE 39: Θεώρημα χρωματισμού δρόμων: Οι ίδιες οδηγίες οδηγούν στον ίδιο προορισμό από παντού
## TITLE 40: Τύπος της δευτεροβάθμιας για την ax² + 2bx + c = 0 και το πρόβλημα της κορνίζας
## TITLE 41: Θεώρημα του Bose: Ορθογώνια λατινικά τετράγωνα και προβολικά επίπεδα
## TITLE 42: Θεώρημα των τεσσάρων χρωμάτων στον χάρτη των ΗΠΑ: Γιατί δεν αρκούν τρία
## TITLE 43: Θεώρημα του Kőnig για διμερή γραφήματα: Ελάχιστο κάλυμμα και μέγιστο ταίριασμα
## TITLE 44: Θεώρημα Robertson–Seymour για τα ελάσσονα γραφήματα: Τι λέει και τι συνεπάγεται
## TITLE 46: Θεώρημα Robin–Lagarias: Η υπόθεση Riemann ως ανισότητα για το άθροισμα διαιρετών
## TITLE 47: Εικασία 1-2-3 στα γραφήματα: Αριθμοί στις ακμές και διαφορετικά αθροίσματα

## UNVERIFIED
None.

## NOTES
- 32: video alive (YouTube oembed). Only the title and channel are used, nothing about the details of the video. 2392008336366862350 (whole article on the central limit theorem) is different content: keep both.
- 36: other De Morgan posts exist (244014205848193749, 2606903042274850556, 3214202210128974917, 6497388360079545139); this one is the TOTD sheet with its own picture: keep.
- 38: two newer posts on Sarrus (6234589179872247953, 6574471220018169267) teach the method; this one adds the projective plane: keep.
- 42: same theorem as 1678340798095692908 (long article), 570955173677406708, 6382973997688131395, 1321039637232178282 and 6132805406571839739 (states west of the Mississippi, batch b325). Kept because of its own map; the new text is about this map (why Nevada forces a fourth colour). In the map Michigan has two separate parts, both red; the theorem itself is about connected regions and the text says so. No wrong colour in the map (48 states, 105 borders checked).
- 43: the picture shows a graph that is NOT bipartite; the text says so.
- 46: the picture writes ≈ 12.88, the correct value is 12.834; explained in the text, picture stays.
- 47: the PDF says that five doubled edges are enough for the Petersen graph; its own drawing has six and brute force confirms that six is the minimum. The text says six.
- 40: the PDF credits the formula to Bhaskara (12th century); not used in the text, because the history of the formula is longer than that.
- All ten TOTD PDFs of the group opened with WebFetch; no dead link.

## DESC
- 32: Η διατύπωση του κεντρικού οριακού θεωρήματος, ένα παράδειγμα με τον μέσο όρο 30 ρίψεων ζαριού και ένα βίντεο στα αγγλικά.
- 33: Η ανισότητα του Hlawka για τρία διανύσματα, η γενίκευσή της για n διανύσματα και αριθμητικός έλεγχος στα σχήματα της εικόνας.
- 34: Ο τύπος του χρυσού κανόνα του Fermi για τον ρυθμό μετάβασης ανάμεσα σε κβαντικές καταστάσεις και η σημασία κάθε συμβόλου.
- 35: Η πλήρης διατύπωση του κανόνα του L’Hospital για τις μορφές 0/0 και ∞/∞, με παραδείγματα τα όρια των (sin x)/x, x ln x και xˣ στο 0.
- 36: Οι νόμοι του De Morgan στην άλγεβρα Boole, στα σύνολα και στη λογική, με διάγραμμα Venn, λογικό κύκλωμα και παράδειγμα με αριθμούς.
- 38: Ο κανόνας του Sarrus για την ορίζουσα πίνακα 3×3, η ερμηνεία του με τις 13 ευθείες ενός προβολικού επιπέδου και ένα παράδειγμα με όγκους.
- 39: Πότε μπορούμε να βάψουμε τους μονόδρομους ώστε οι ίδιες οδηγίες να οδηγούν πάντα στο ίδιο σημείο: το θεώρημα και ένα παράδειγμα με 8 κορυφές.
- 40: Ο τύπος λύσεων της ax² + 2bx + c = 0, η σχέση του με τον σχολικό τύπο και το πρόβλημα του πλάτους μιας ξύλινης κορνίζας.
- 41: Προβολικό επίπεδο τάξης n υπάρχει αν και μόνο αν υπάρχουν n−1 ανά δύο ορθογώνια λατινικά τετράγωνα· το παράδειγμα n = 3 με τραπουλόχαρτα.
- 42: Το θεώρημα των τεσσάρων χρωμάτων σε έναν χάρτη των ΗΠΑ, γιατί η Νεβάδα κάνει αναγκαίο το τέταρτο χρώμα και πότε αποδείχτηκε.
- 43: Σε κάθε διμερές γράφημα το ελάχιστο κάλυμμα και το μέγιστο ταίριασμα έχουν ίσο πλήθος· παράδειγμα με κάμερες στους διαδρόμους πινακοθήκης.
- 44: Σε κάθε άπειρη ακολουθία πεπερασμένων γραφημάτων κάποιο είναι ελάσσον ενός επόμενου: η διατύπωση, η κύρια συνέπεια και ένα παράδειγμα.
- 46: Η υπόθεση Riemann είναι ισοδύναμη με μια ανισότητα για το άθροισμα των διαιρετών και τους αρμονικούς αριθμούς· έλεγχος για n = 6.
- 47: Κάθε συνεκτικό γράφημα με τουλάχιστον τρεις κορυφές δέχεται αριθμούς 1, 2, 3 στις ακμές ώστε οι γειτονικές κορυφές να έχουν άλλο άθροισμα.
