# th4 group A — posts 0–16

## 0 — IBIS
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Έστω $G$ μια ομάδα μεταθέσεων ενός πεπερασμένου συνόλου $\Omega$. <b>Βάση</b> της $G$ λέγεται μια ακολουθία σημείων του $\Omega$, τέτοια ώστε μόνο η ταυτοτική μετάθεση να τα αφήνει όλα σταθερά. Η βάση είναι <b>μη πλεονάζουσα</b> (irredundant) αν κάθε σημείο της μετακινείται από κάποιο στοιχείο της $G$ που αφήνει σταθερά όλα τα προηγούμενα.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Τα παρακάτω είναι ισοδύναμα:<br/>1. όλες οι μη πλεονάζουσες βάσεις της $G$ έχουν το ίδιο πλήθος σημείων·<br/>2. κάθε αναδιάταξη μιας μη πλεονάζουσας βάσης είναι πάλι μη πλεονάζουσα βάση·<br/>3. οι μη πλεονάζουσες βάσεις της $G$ είναι οι βάσεις ενός μητροειδούς (matroid).</div><div style="text-align: justify;">Στην εικόνα, η $G$ αποτελείται από τις 16 συμμετρίες ενός μη κανονικού οκταέδρου. Μια βάση είναι η $a,b,c$. Γενικά, κάθε μη πλεονάζουσα βάση παίρνει ένα σημείο από καθένα από τα ζεύγη $\{a,f\}$, $\{b,e\}$, $\{c,d\}$, με οποιαδήποτε σειρά, άρα έχει πάντα τρία σημεία.</div><div style="text-align: justify;">Το θεώρημα το απέδειξαν ο Peter Cameron και ο Dima Fon-Der-Flaass το 1995. Οι ομάδες με αυτές τις ιδιότητες λέγονται IBIS, από το «Irredundant Bases of Invariant Size».</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/IBIS/TotDIBIS.pdf: «all irredundant bases of G have the same size; … preserved by re-ordering; … form the bases of a matroid», «Peter Cameron and Dima Fon-Der-Flaass … in 1995». th4A_calc.py: |G|=16; 48 ordered irredundant bases, all of size 3, underlying sets abc abd ace ade fbc(bcf) bdf cef def = one point from each of {a,f},{b,e},{c,d}; the second group H of the PDF (order 8) has sizes {2,3}.

OLD:
```
alt="THEOREM OF THE DAY: The Cameron–Fon-Der-Flaass IBIS Theorem"
```
NEW:
```
alt="Οκτάεδρο με κορυφές a, b, c, d, e, f και τρεις γεννήτορες της ομάδας των συμμετριών του"
```
Evidence: image th4i/00_00.jpg viewed; Greek description instead of the title.

## DUP 1
DELETE 1 (2037252385485081880), KEEP th2 #23 (7864833077722915388): same sheet, already revised (decided in the brief).

## 2 — Ημικανονικές πλακοστρώσεις
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Καλύπτουμε το επίπεδο με κανονικά πολύγωνα που εφαρμόζουν πλευρά με πλευρά, έτσι ώστε γύρω από κάθε κορυφή να υπάρχουν τα ίδια πολύγωνα με την ίδια κυκλική σειρά (ή την ανάποδη). Υπάρχουν ακριβώς 11 τέτοιοι τύποι.</div><div style="text-align: justify;">Τρεις είναι κανονικοί, με ένα μόνο είδος πολυγώνου:\[3^6,\quad 4^4,\quad 6^3.\]Οκτώ είναι ημικανονικοί (Αρχιμήδειοι), με δύο ή τρία είδη:\[\begin{aligned}&3^4.6,\quad 3^3.4^2,\quad 3^2.4.3.4,\\&3.6.3.6,\quad 3.4.6.4,\\&3.12^2,\quad 4.8^2,\quad 4.6.12.\end{aligned}\]</div><div style="text-align: justify;">Ο συμβολισμός δίνει, με τη σειρά, το πλήθος των πλευρών των πολυγώνων γύρω από μια κορυφή. Στην εικόνα, η κορυφή 9 έχει ένα τετράγωνο και δύο οκτάγωνα, δηλαδή $4.8^2$, και οι γωνίες δίνουν $90^\circ+135^\circ+135^\circ=360^\circ$. Οι κορυφές 4, 5, 7 και 10 είναι των τύπων $3^2.4.3.4$, $3.12^2$, $3.4.6.4$ και $4.6.12$. Το σχέδιο ενώνει διαφορετικούς τύπους κορυφής· δεν είναι κομμάτι μιας ημικανονικής πλακόστρωσης.</div><div style="text-align: justify;">Την ταξινόμηση έκανε ο Johannes Kepler στο <i>Harmonices Mundi</i> (1619).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/SRTiling/TotDSRtilings.pdf: «There are eight semiregular tilings and three regular tilings» (1*) 3^6 … (11*) 6^3; Kepler 1619. Second source: Wikipedia «Euclidean tilings by convex regular polygons»: «there are eight additional tilings possible, known as Archimedean, uniform or semiregular» and the two mirror forms of 3^4.6. Every type has angle sum 360° (computed, 17 solutions in all, the 11 types are among them). Vertices of the picture read from the image and the PDF legend.

OLD:
```
alt="THEOREM OF THE DAY: The Classification of Semiregular Tilings"
```
NEW:
```
alt="Δωδεκάγωνα, οκτάγωνα, εξάγωνα, τετράγωνα και τρίγωνα που συναντώνται σε αριθμημένες κορυφές"
```
Evidence: image th4i/02_00.jpg viewed; Greek description instead of the title.

## DUP 3 ta7
KEEP 31905299543196587 (batch ta7, https://www.eisatopon.gr/2024/03/theorem-of-day-wilsons-theorem.html, answers 200) / DELETE 3 (5775453852519625291): the same PDF TotDWilson.pdf; the older post has a larger picture of the same sheet and already the Greek statement (ta7/new-content.json). Post 3 has only «Click on the image.». The edits below are a fallback, if the owner prefers to keep 3.

## 3 — Wilson (χρήσιμο μόνο αν δεν διαγραφεί)
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Ένας ακέραιος $n\gt 1$ είναι πρώτος αν και μόνο αν το $(n-1)!$ αφήνει υπόλοιπο $n-1$ στη διαίρεση με το $n$, δηλαδή\[(n-1)!\equiv -1 \pmod n.\]</div><div style="text-align: justify;">Για $n=7$ έχουμε $6!=720=7\cdot 102+6$, δηλαδή υπόλοιπο 6. Για $n=6$ έχουμε $5!=120$, που διαιρείται με το 6, άρα ο 6 δεν είναι πρώτος.</div><div style="text-align: justify;"><b>Το λήμμα της εικόνας.</b> Αν $S$ είναι πεπερασμένο σύνολο, $p$ πρώτος και η $f:S\to S$ εφαρμοσμένη $p$ φορές δίνει πάντα $f^p(x)=x$, τότε το πλήθος των σταθερών σημείων της $f$ αφήνει στη διαίρεση με το $p$ το ίδιο υπόλοιπο με το $|S|$. Εδώ $S$ είναι οι $(p-1)!$ κυκλικές διατάξεις των αριθμών $0,1,\ldots,p-1$ και η $f$ προσθέτει 1 (modulo $p$) σε κάθε αριθμό. Σταθερές μένουν ακριβώς $p-1$ διατάξεις.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/Wilson/TotDWilson.pdf (statement and lemma). Computed: 6!=720=7*102+6; condition holds for n<60 exactly at the primes; |S|=720, f^7=id, exactly 6 fixed cycles for p=7.

OLD:
```
alt="THEOREM OF THE DAY: Wilson’s Theorem"
```
NEW:
```
alt="Κυκλική διάταξη των αριθμών 0 έως 6 και η διαίρεση 720 διά 7 με υπόλοιπο 6"
```
Evidence: image th4i/03_00.jpg viewed; Greek description instead of the title.

## 4 — Ρητός τύπος του Riemann
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Έστω $\pi(x)$ το πλήθος των πρώτων που δεν ξεπερνούν το $x$. Όταν το $x$ είναι πρώτος, παίρνουμε τη μέση τιμή $\pi_0(x)=\pi(x)-\frac12$· αλλιώς $\pi_0(x)=\pi(x)$. Ορίζουμε\[\Pi_0(x)=\sum_{k\ge 1}\frac1k\,\pi_0\!\left(x^{1/k}\right).\]</div><div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε $x\gt 1$\[\begin{aligned}\Pi_0(x)={}&\operatorname{li}(x)-\sum_{\rho}\operatorname{li}(x^{\rho})-\log 2\\&+\int_x^{\infty}\frac{dt}{t(t^2-1)\log t},\end{aligned}\]όπου το $\rho$ διατρέχει τις μη τετριμμένες ρίζες της συνάρτησης ζήτα κατά αύξουσα $|\operatorname{Im}\rho|$. Ο όρος $\operatorname{li}(x^\rho)$ σημαίνει $\operatorname{Ei}(\rho\log x)$. Το πλήθος των πρώτων προκύπτει με αντιστροφή Möbius:\[\pi_0(x)=\sum_{k\ge 1}\frac{\mu(k)}{k}\,\Pi_0\!\left(x^{1/k}\right).\]</div><div style="text-align: justify;"><b>Προσοχή στην εικόνα.</b> Ο σύντομος τύπος της γράφεται συνήθως με μείον, $\pi(x)=R(x)-\sum_\rho R(x^{\rho})$, και όχι με συν. Επιπλέον είναι μόνο τυπικός: προδημοσίευση του Harald Grobner (2026) δείχνει ότι η σειρά $\sum_\rho R(x^\rho)$ αποκλίνει. Η συνάρτηση\[R(x)=1+\sum_{n=1}^{\infty}\frac{(\log x)^n}{n\,n!\,\zeta(n+1)}\]είναι όμως πολύ καλή προσέγγιση: $R(541)\approx 100{,}70$, ενώ $\pi(541)=100$.</div><div style="text-align: justify;">Στο σχήμα, οι κόκκινες κουκκίδες είναι οι 100 πρώτοι αριθμοί ως το 541 πάνω σε λογαριθμική σπείρα, όπου κάθε ακέραιος αντιστοιχεί σε στροφή ενός ακτινίου. Ο τύπος προέρχεται από την εργασία του Riemann του 1859.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/RiemannExact/TotDRiemannExact.pdf prints «π(x) = R(x) + Σ R(x^ρ)»: wrong sign and only formal. Wikipedia «Prime-counting function»: «Π0(x) = li(x) − Σρ li(x^ρ) − log 2 + ∫…, valid for x > 1», «formally interchanging … leads to the commonly quoted expression R(x) − Σρ R(x^ρ) − …». arXiv 2609.02713v2 (Grobner, 2 Sep 2026), abstract: «limsup |ΣR_T(x)| = ∞ and Σρ R(x^ρ) diverges». Computed with 300 pairs of zeros (th4A_pi0.py): x=100.5 exact Π=28.5333, with minus 28.4763, with plus 30.6067; Möbius gives π(100.5)≈24.943 (25); with the R form and 60 pairs, x=24.5 (π=9): minus 8.919, plus 8.569. R(541)=100.698964…, π(541)=100. Spiral, 100 primes, 1 radian per integer, 1859: PDF; angles of 2,3,5,7,11,13,17 agree with the image.

OLD:
```
alt="THEOREM OF THE DAY: The Riemann Explicit Formula"
```
NEW:
```
alt="Πρώτοι αριθμοί ως κόκκινες κουκκίδες σε λογαριθμική σπείρα, με σημειωμένους τους 2, 3, 5, 7, 11, 13, 17"
```
Evidence: image th4i/04_00.jpg viewed; Greek description instead of the title.

## 5 — Διωνυμικό θεώρημα
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε θετικό ακέραιο $n$ και για όλους τους πραγματικούς $x$, $y$ ισχύει\[(x+y)^n=\sum_{k=0}^{n}\binom{n}{k}x^{n-k}y^k,\]όπου\[\binom nk=\frac{n!}{k!\,(n-k)!}\]είναι το πλήθος των τρόπων να διαλέξουμε $k$ από $n$ αντικείμενα.</div><div style="text-align: justify;">Αν γράψουμε $\binom nk=\frac{n(n-1)\cdots(n-k+1)}{k!}$, ο συντελεστής ορίζεται και για $n$ που δεν είναι ακέραιος. Αυτό δείχνει το διάγραμμα: στον κατακόρυφο άξονα είναι το $n$ και για κάθε $k$ μια καμπύλη δίνει την τιμή του $\binom nk$, με αντίθετο πρόσημο όσο $n\lt 2k$. Οι γαλάζιοι κύκλοι δείχνουν τη γραμμή $n=7$ του τριγώνου του Pascal: στο απόσπασμα φαίνονται οι τιμές 21, 7, 1 αριστερά και 1, 7 δεξιά.</div><div style="text-align: justify;">Για μη ακέραιο εκθέτη το άθροισμα γίνεται άπειρη σειρά, που συγκλίνει όταν $|y/x|\lt 1$. Έτσι\[\sqrt5=(4+1)^{1/2}=2+\frac14-\frac1{64}+\frac1{512}-\cdots\]Η γενίκευση αυτή αποδίδεται συνήθως στον Isaac Newton.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/Binomial/TotDBinomial.pdf: statement; «with its sign reversed on reaching n = 2k»; «The values of the triangle for n = 7 have been circled»; «when |y/x| < 1 … (4+1)^(1/2)»; «usually credited to Isaac Newton». Computed: C(7,k)=1,7,21,35,35,21,7,1; circles in the image at −21,−7,−1,1,7; terms of the series 2, 1/4, −1/64, 1/512, partial sum 2.236328 (√5=2.236068).

OLD:
```
alt="THEOREM OF THE DAY: The Binomial Theorem"
```
NEW:
```
alt="Ο διωνυμικός τύπος και καμπύλες των διωνυμικών συντελεστών, με σημειωμένη τη γραμμή n = 7"
```
Evidence: image th4i/05_00.jpg viewed; Greek description instead of the title.

## 6 — Μικρά κενά μεταξύ πρώτων
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε πρώτο $p$ έστω $p_{\text{next}}$ ο αμέσως επόμενος πρώτος. Τότε\[\liminf_{p\to\infty}\frac{p_{\text{next}}-p}{\log p}=0,\]όπου $\log$ είναι ο φυσικός λογάριθμος.</div><div style="text-align: justify;">Κοντά στο $p$ η μέση απόσταση διαδοχικών πρώτων είναι περίπου $\log p$. Το θεώρημα λέει ότι, για κάθε $\varepsilon\gt 0$, άπειρες φορές ο επόμενος πρώτος απέχει λιγότερο από $\varepsilon\log p$. Το απέδειξαν το 2005 οι Dan Goldston, János Pintz και Cem Yıldırım.</div><div style="text-align: justify;">Στην εικόνα, το αριστερό μισό της «θάλασσας» δείχνει το πηλίκο $\frac{p_{\text{next}}-p}{\log p}$ για τους 10.000 μικρότερους πρώτους αριθμούς (το δεξί είναι ο καθρέφτης του). Η χαμηλότερη γραμμή αντιστοιχεί στους δίδυμους πρώτους, με απόσταση 2.</div><div style="text-align: justify;">Ο Yitang Zhang και ο James Maynard το 2013 έδειξαν κάτι ισχυρότερο: κάποια σταθερή απόσταση εμφανίζεται άπειρες φορές. Το 2014 το πρόγραμμα Polymath8 κατέβασε το φράγμα στο 246. Από τον Αύγουστο του 2026 έχουν ανακοινωθεί μικρότερα φράγματα (240 και κάτω), που ο έλεγχός τους συνεχίζεται. Η εικασία των δίδυμων πρώτων παραμένει ανοιχτή.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/SmallGaps/TotDSmallGaps.pdf: statement, «first 10000 primes (the plot is reversed to complete the right-hand side)», «This 2005 breakthrough of Dan Goldston, János Pintz and Cem Yıldırım», «Zhang, then Maynard» (November 2013). MathWorld «Bounded Gaps Between Primes» (updated 22 Dec 2026): H_1<=246 (Polymath 2014b); 2026 reports 240 (Stadlmann, arXiv 2608.31126) down to 156; «Independent verification of the complete proofs of these smaller bounds has not been reported»; none proves the twin prime conjecture. Wikipedia «Prime gap»: «none of those claims has been peer-reviewed, leaving the established bound at 246». Computed for the first 10000 primes: minimum ratio 0.1730 at 104681, 104683 (twin pair).

OLD:
```
alt="THEOREM OF THE DAY: The Small Prime Gaps Theorem"
```
NEW:
```
alt="Διάγραμμα των κενών μεταξύ διαδοχικών πρώτων, σχεδιασμένο σαν θάλασσα με ένα πλοίο"
```
Evidence: image th4i/06_00.jpg viewed; Greek description instead of the title.

## 7 — Catalan–Mihăilescu
OLD:
```
Let $x, y, p, q$ be positive integers satisfying $x^ p
−
y^ q
= 1$.
Then $x
=
q
=
3$ and $y
=
p
=
2$. 
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Αν οι $x$, $y$ είναι θετικοί ακέραιοι, οι εκθέτες $p$, $q$ είναι ακέραιοι μεγαλύτεροι του 1 και\[x^p-y^q=1,\]τότε $x=q=3$ και $y=p=2$. Με άλλα λόγια, η μόνη λύση είναι $3^2-2^3=9-8=1$.</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/Catalan/TotDCatalan.pdf says only «positive integers», which is false for exponent 1 (e.g. 3^1−2^1=1). Wikipedia «Catalan’s conjecture»: the only solution «for a, b > 1, x, y > 0 is x = 3, a = 2, y = 2, b = 3». Broken minus signs/line breaks inside the formula removed.

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Στην εικόνα, οκτώ κύβοι και ένας ακόμη θυμίζουν τη σχέση $8+1=9$. Δίπλα υπάρχουν «παρ’ ολίγον» λύσεις: διαφορές δυνάμεων ως το 10, με βάσεις ως το 100 και πρώτους εκθέτες. Από τον κατάλογο λείπει η $3^2-2^2=5$. Στα ίδια όρια η διαφορά 6 δεν εμφανίζεται ποτέ.</div><div style="text-align: justify;">Ο Eugène Catalan διατύπωσε την εικασία το 1844. Την απέδειξε ο Preda Mihăilescu το 2002 και η απόδειξη δημοσιεύτηκε το 2004.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: Computed (all x,y in 2..100, prime exponents ≤ 97, difference 1..10): 1: 3²−2³; 2: 3³−5²; 3: 2⁷−5³; 4: 2³−2², 6²−2⁵, 5³−11²; 5: 3²−2² and 2⁵−3³; 7: 4²−3², 2⁵−5², 2⁷−11²; 8: 4²−2³; 9: 5²−4², 6²−3³, 15²−6³; 10: 13³−3⁷. All lines of the image are right, only 3²−2²=5 is missing. PDF: «1844 conjecture of Eugène Catalan». Wikipedia: «proven by Preda Mihăilescu in April 2002. The proof was published in the Journal für die reine und angewandte Mathematik, 2004».

OLD:
```
alt="THEOREM OF THE DAY: Catalan’s Conjecture (Mihailescu’s Theorem)"
```
NEW:
```
alt="Οκτώ κύβοι και ένας κόκκινος, δίπλα σε κατάλογο δυνάμεων που διαφέρουν το πολύ κατά 10"
```
Evidence: image th4i/07_00.jpg viewed; Greek description instead of the title.

## 8 — Λήμμα του Woodall
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Από τους κύκλους μέγιστου μήκους ενός γραφήματος $G$ διαλέγουμε έναν, τον $C=(v_0,\ldots,v_{t-1},v_0)$, που η διαγραφή των κορυφών του αφήνει όσο γίνεται λιγότερες συνεκτικές συνιστώσες. Υποθέτουμε ότι μία συνιστώσα είναι μια μοναδική κορυφή $v$.</div><div style="text-align: justify;">Με $N(S)$ συμβολίζουμε το σύνολο των κορυφών που ενώνονται με κάποια κορυφή του $S$. Ξεκινάμε με $Y_0=\varnothing$ και για $i=1,2,\ldots$ ορίζουμε (οι δείκτες των $v_j$ modulo $t$)\[\begin{aligned}X_i&=N(Y_{i-1}\cup\{v\}),\\Y_i&=\{v_j\in C: v_{j-1},v_{j+1}\in X_i\}.\end{aligned}\]</div><div style="text-align: justify;"><b>Λήμμα.</b> Για όλα τα $i,j\ge 1$, το $X_i$ είναι υποσύνολο του $C$, δεν έχει κοινά στοιχεία με το $Y_j$ και δεν περιέχει δύο διαδοχικές κορυφές του κύκλου.</div><div style="text-align: justify;">Το ένθετο δείχνει την πιο απλή περίπτωση: η $v$ ενώνεται με τις διαδοχικές $v_1$, $v_2$, άρα ο κύκλος μεγαλώνει περνώντας από τη $v$. Στο μεγάλο γράφημα η $v$ (έξω από το απόσπασμα) ενώνεται με τις $v_4$, $v_6$. Εκεί το $X_4$ περιέχει τις διαδοχικές $v_2$, $v_3$, άρα ο κύκλος των 12 κορυφών δεν είναι μέγιστος. Πράγματι, υπάρχει κύκλος και με τις 13:\[\begin{aligned}&v_0,v_1,v_2,v_3,v_9,v_8,v_7,\\&v_6,v,v_4,v_5,v_{10},v_{11},v_0.\end{aligned}\]</div><div style="text-align: justify;">Το λήμμα το επινόησε ο Douglas Woodall το 1973, για να δώσει μια ικανή συνθήκη ώστε ένα γράφημα να έχει κύκλο Hamilton.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/HoppingLemma/TotDHoppingLemma.pdf (statement; «In 1973, Douglas Woodall proved that if b(G) ≥ 3/2 then G is Hamiltonian, inventing his Lemma for the purpose»). th4A_hop.py on the graph of the PDF: X1={4,6}, X2={0,4,6,10}, X3={0,2,4,6,8,10}, X4 contains 2,3,8,9; search finds the Hamiltonian cycle written here. Text taken out of the separator div.

OLD:
```
alt="THEOREM OF THE DAY: Woodall’s Hopping Lemma"
```
NEW:
```
alt="Γράφημα με κορυφές v₀ έως v₁₁ σε κύκλο και ένθετο μικρό κύκλο με επιπλέον κορυφή v"
```
Evidence: image th4i/08_00.jpg viewed; Greek description instead of the title.

## 9 — Gödel, σύντομη εξήγηση
OLD:
```
In the early 20th century, the mathematician <a
```
NEW:
```
Στις αρχές του 20ού αιώνα ο μαθηματικός <a
```
Evidence: English text translated into Greek.

OLD:
```
 had a dream. He was hoping that all of mathematics could be grounded on a small, elegant collection of self-evident truths, or axioms. Using the rules of logical inference, one should then be able to derive any true mathematical statement directly from these axioms.
```
NEW:
```
 είχε ένα όνειρο. Ήλπιζε ότι όλα τα μαθηματικά θα μπορούσαν να στηριχθούν σε μια μικρή, κομψή συλλογή αυτονόητων αληθειών, των αξιωμάτων. Με τους κανόνες της λογικής θα μπορούσε τότε κανείς να αποδείξει κάθε αληθή μαθηματική πρόταση απευθείας από αυτά τα αξιώματα.
```
Evidence: translation of the same sentences (the opening of the plus.maths.org article). The link to Hilbert answers 200.

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div><div style="text-align: justify;">Το 1931 ο Kurt Gödel έδειξε ότι αυτό δεν γίνεται. Έστω ένα συνεπές τυπικό σύστημα (χωρίς αντιφάσεις), που περιέχει τη στοιχειώδη αριθμητική και του οποίου τα αξιώματα μπορούν να απαριθμηθούν με αλγόριθμο.<br/><b>1ο θεώρημα:</b> υπάρχουν αληθείς προτάσεις για τους φυσικούς αριθμούς που δεν αποδεικνύονται μέσα στο σύστημα.<br/><b>2ο θεώρημα:</b> το σύστημα δεν μπορεί να αποδείξει τη δική του συνέπεια.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει το σύντομο άρθρο του περιοδικού Plus (στα αγγλικά).</div>
</article>
```
Evidence: Wikipedia «Gödel’s incompleteness theorems»: «published by Kurt Gödel in 1931»; «no consistent system of axioms whose theorems can be listed by an effective procedure … is capable of proving all truths about the arithmetic of natural numbers … The second incompleteness theorem … shows that no such system can demonstrate its own consistency». The plus.maths.org link answers 200 (redirects to /mats-minute-godels-incompleteness-theorems), its article states both theorems.

OLD:
```
alt="Maths in a minute: Gödel's incompleteness theorems"
```
NEW:
```
alt="Φωτογραφία του Kurt Gödel και σύνδεσμος προς το άρθρο του Plus για τα θεωρήματα μη πληρότητας"
```
Evidence: image th4i/09_00.jpg viewed; Greek description instead of the title.

## 10 — Τέσσερα χρώματα
OLD:
```
Στα μαθηματικά το Θεώρημα των τεσσάρων χρωμάτων, ή το Θεώρημα των χαρτών των τεσσάρων χρωμάτων δηλώνει ότι, δεδομένου του διαχωρισμού ενός επιπέδου σε γειτονικές περιοχές, παράγοντας έτσι ένα χάρτη, δεν απαιτούνται περισσότερα από τέσσερα χρώματα για να χρωματιστούν οι περιοχές του χάρτη, έτσι ώστε να μην υπάρχουν δύο γειτονικές περιοχές με τα ίδια χρώματα.
```
NEW:
```
Το θεώρημα των τεσσάρων χρωμάτων λέει ότι οι περιοχές κάθε χάρτη στο επίπεδο μπορούν να χρωματιστούν με τέσσερα το πολύ χρώματα, έτσι ώστε δύο γειτονικές περιοχές να έχουν πάντα διαφορετικό χρώμα. Κάθε περιοχή πρέπει να είναι ενιαία, δηλαδή να μην αποτελείται από χωριστά κομμάτια.
```
Evidence: clumsy machine translation («διαχωρισμού … σε γειτονικές περιοχές, παράγοντας έτσι ένα χάρτη»). Wikipedia «Four color theorem»: no more than four colors are required for the regions of any map (contiguous regions), adjacent regions with different colors.

OLD:
```
Δύο περιοχές ονομάζονται γειτονικές αν έχουν ένα κοινό σύνορο, χωρίς να σχηματίζουν κορυφή, καθώς οι κορυφές αποτελούν σημεία που είναι κοινά για τρεις ή περισσότερες περιοχές.
```
NEW:
```
Δύο περιοχές ονομάζονται γειτονικές αν έχουν κοινό σύνορο με μήκος. Αν αγγίζονται μόνο σε ένα σημείο, δεν θεωρούνται γειτονικές. Στην εικόνα οι περιοχές έχουν χρωματιστεί με πράσινο, κίτρινο, μπλε και πορτοκαλί.
```
Evidence: the old wording is garbled. Image checked by script (th4A_4c.py) and by eye on enlarged crops: same-coloured regions meet only at crossing points of the lines.

OLD:
```
>Διαβάστε περισσότερα »</a></div>
```
NEW:
```
>Περισσότερα στη Βικιπαίδεια</a></div><div style="text-align: justify;">Την απόδειξη ανακοίνωσαν το 1976 οι Kenneth Appel και Wolfgang Haken. Στηρίχτηκε σε υπολογιστή, που έλεγξε μία προς μία πάνω από χίλιες περιπτώσεις. Το 2005 η απόδειξη επαληθεύτηκε με το λογισμικό Coq.</div>
```
Evidence: Wikipedia «Four color theorem»: «announced, on June 21, 1976»; «1,834 reducible configurations (later reduced to 1,482) which had to be checked one by one by computer»; «In 2005, Benjamin Werner and Georges Gonthier formalized a proof of the theorem inside the Coq proof assistant».

OLD:
```
alt="Το θεώρημα των τεσσάρων χρωμάτων"
```
NEW:
```
alt="Αφηρημένος χάρτης με καμπύλες και πολύγωνα χρωματισμένος με τέσσερα χρώματα"
```
Evidence: image th4i/10_00.jpg viewed; Greek description instead of the title.

## 11 — Gödel, δεύτερο θεώρημα
OLD:
```
<span style="color: #990000;">Theorem</span>
```
NEW:
```
<span style="color: #990000;">Θεώρημα</span>
```
Evidence: translation

OLD:
```
Let $T$ be a recursively enumerable axiomatisation of number
theory. Then the consistency of $T$ cannot be proved as a theorem of $T$, i.e. “no falsehood can be derived
from the axioms of $T$” cannot be derived from the axioms of $T$.
```
NEW:
```
Έστω $T$ μια <b>συνεπής</b> θεωρία που περιέχει την αριθμητική Peano και της οποίας τα αξιώματα μπορούν να απαριθμηθούν με αλγόριθμο. Τότε η συνέπεια της $T$ δεν αποδεικνύεται μέσα στην $T$: η πρόταση «από τα αξιώματα της $T$ δεν προκύπτει αντίφαση» δεν είναι θεώρημα της $T$.
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/Godel2/TotDGodel2.pdf has the same English statement without the hypothesis that T is consistent; without it the statement is false: Wikipedia «Gödel’s incompleteness theorems»: «inconsistent theories prove everything, including their consistency».

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Η εικόνα αφορά μια συνέπεια, το θεώρημα των Paris και Harrington (1977). Εξωγήινοι θέλουν να στέλνουν κωδικές λέξεις από συχνότητες χωρίς να ξεχωρίζουν από τον θόρυβο που ακούει το SETI. Για αυτό πρέπει όλες οι λέξεις τους να έχουν το ίδιο «χρώμα», και μια τέτοια επιλογή συχνοτήτων την εξασφαλίζει το θεώρημα του Ramsey.</div><div style="text-align: justify;">Οι Paris και Harrington ζήτησαν κάτι παραπάνω: το μονόχρωμο σύνολο να έχει τουλάχιστον τόσα στοιχεία όσο είναι το μικρότερο στοιχείο του. Και αυτό είναι αληθές, αλλά συνεπάγεται τη συνέπεια της αριθμητικής Peano. Άρα, από το δεύτερο θεώρημα του Gödel, δεν αποδεικνύεται μέσα σε αυτήν (αν βέβαια είναι συνεπής).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: The picture belongs to this sheet: PDF: «Imagine that aliens want to avoid the attentions of SETI …», «Paris and Harrington demonstrated that the truth of their subtle variation implied the consistency of Peano arithmetic. Therefore, by Gödel’s Second Incompleteness Theorem, their result … cannot be proved from those of Peano arithmetic», 1977. Wikipedia «Paris–Harrington theorem»: «the number of elements of Y is at least the smallest element of Y». Text taken out of the separator div.

OLD:
```
alt="THEOREM OF THE DAY: Godel’s Second Incompleteness Theorem"
```
NEW:
```
alt="Κωδικές λέξεις από συχνότητες, ιπτάμενος δίσκος και ραδιοτηλεσκόπιο του SETI που ακούει μόνο θόρυβο"
```
Evidence: image th4i/11_00.jpg viewed; Greek description instead of the title.

## 12 — Sylow
OLD:
```
<u>Theorem</u>
```
NEW:
```
<u>Θεώρημα</u>
```
Evidence: translation

OLD:
```
Let $G$ be a finite group of order pnm where $p$ is a prime not dividing $m$.&nbsp;
```
NEW:
```
Έστω $G$ πεπερασμένη ομάδα με $p^n m$ στοιχεία, όπου $p$ πρώτος, $n\ge 1$ και ο $p$ δεν διαιρεί τον $m$.
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/Sylow/TotDSylow.pdf: order p^n m (the exponent was lost: «pnm»).

OLD:
```
<div style="text-align: justify;">Then&nbsp;</div>
```
NEW:
```
<div style="text-align: justify;">Τότε:</div>
```
Evidence: translation

OLD:
```
1. $G$ has subgroups of order $p^n$. Any subgroup of this order, termed a $p$-Sylow (pronounced, for anglophones, roughly as in ‘Seal of approval’) subgroup, is conjugate to any other;&nbsp;
```
NEW:
```
1. Η $G$ έχει υποομάδες με $p^n$ στοιχεία. Λέγονται $p$-υποομάδες Sylow και είναι όλες συζυγείς μεταξύ τους.
```
Evidence: PDF: «any subgroup of this order, termed a p-Sylow subgroup, is conjugate to any other». The English pronunciation hint has no use in Greek.

OLD:
```
2. any subgroup of $G$ of p-power order is contained in a $p$-Sylow subgroup;&nbsp;
```
NEW:
```
2. Κάθε υποομάδα της $G$ που το πλήθος των στοιχείων της είναι δύναμη του $p$ περιέχεται σε μια $p$-υποομάδα Sylow.
```
Evidence: PDF, part 2.

OLD:
```
3. the number of $p$-Sylow subgroups divides m, and is $1$ more than a multiple of $p$.&nbsp;
```
NEW:
```
3. Το πλήθος των $p$-υποομάδων Sylow διαιρεί τον $m$ και αφήνει υπόλοιπο $1$ στη διαίρεση με το $p$.
```
Evidence: PDF, part 3; Wikipedia «Sylow theorems»: n_p divides m, n_p ≡ 1 (mod p).

OLD:
```
<div style="text-align: center;"><i><span style="color: #990000;">Click on the image.</span></i></div>
```
NEW:
```
<div style="text-align: justify;">Η εικόνα δείχνει τις 10 πρώτες (αριθμημένες 0 έως 9) από τις $24=2^3\cdot 3$ μεταθέσεις τεσσάρων αντικειμένων, ως σειρές χτυπήματος τεσσάρων καμπανών. Οι στήλες 0 έως 7 αποτελούν μια 2-υποομάδα Sylow, με 8 στοιχεία. Συνολικά η ομάδα αυτή έχει 3 τέτοιες υποομάδες και 4 υποομάδες Sylow με 3 στοιχεία.</div><div style="text-align: justify;">Τα θεωρήματα δημοσίευσε ο Νορβηγός μαθηματικός Ludwig Sylow το 1872.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: th4A_calc.py: the cycle notations of the ten columns agree with the bells (map: bell → position); columns 0–7 generate a group of order 8, i.e. they are a subgroup; it has 3 conjugates in S4, the 3-element subgroup has 4. Wikipedia «Sylow theorems»: «first proposed and proven by Ludwig Sylow in 1872, and published in Mathematische Annalen», «Norwegian mathematician».

OLD:
```
alt="THEOREM OF THE DAY: Sylow’s Theorems"
```
NEW:
```
alt="Δέκα στήλες με τέσσερις χρωματιστές καμπάνες και κάτω από καθεμία η αντίστοιχη μετάθεση"
```
Evidence: image th4i/12_00.jpg viewed; Greek description instead of the title.

## 13 — Τριγωνικό πρίσμα
OLD:
```
<span style="color: #990000;">Theorem</span>
```
NEW:
```
<span style="color: #990000;">Θεώρημα</span>
```
Evidence: translation

OLD:
```
Any prism with a triangular base is divisible into three triangular-based pyramids of equal volume.
```
NEW:
```
Κάθε πρίσμα με τριγωνική βάση χωρίζεται σε τρεις τριγωνικές πυραμίδες με ίσους όγκους.
```
Evidence: translation of the PDF statement

OLD:
```
<div style="text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Στην εικόνα φαίνεται η αρχή της απόδειξης. Από το πρίσμα (αριστερά) κόβουμε την πυραμίδα που έχει βάση την επάνω έδρα και κορυφή μια κορυφή της κάτω έδρας. Το στερεό που μένει (δεξιά) χωρίζεται σε δύο ακόμη πυραμίδες, με ένα επίπεδο που περνά από την ίδια κορυφή και από μια διαγώνιο της απέναντι παράπλευρης έδρας.</div><div style="text-align: justify;">Οι δύο αυτές έχουν ίσους όγκους, γιατί έχουν ίσες βάσεις (τα δύο μισά της έδρας) και την ίδια κορυφή. Μία από αυτές έχει βάση την κάτω έδρα του πρίσματος και το ίδιο ύψος με την πρώτη, άρα είναι ίση σε όγκο και με εκείνη. Έτσι προκύπτει ότι ο όγκος μιας τριγωνικής πυραμίδας είναι\[V=\frac13\,E_{\beta}\,h,\]όπου $E_{\beta}$ το εμβαδόν της βάσης και $h$ το ύψος.</div><div style="text-align: justify;">Η πρόταση είναι η 7η του 12ου βιβλίου των <i>Στοιχείων</i> του Ευκλείδη.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/EuclidsPrism/TotDEuclidsPrism.pdf: the same argument; «This result appears as Proposition 7 in the penultimate book of Euclid’s Elements», corollary one third. Determinant check on base (0,0),(4,1),(1,3), height 5: volumes 55/6, 55/6, 55/6. The image stops before the last cut (third solid = the remaining 2/3).

OLD:
```
alt="THEOREM OF THE DAY: Euclid’s Triangular Prism"
```
NEW:
```
alt="Τριγωνικό πρίσμα από το οποίο αποσπάται μια πυραμίδα και το στερεό που απομένει"
```
Evidence: image th4i/13_00.jpg viewed; Greek description instead of the title.

## 14 — Goodstein
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Γράφουμε έναν θετικό ακέραιο σε <b>κληρονομική βάση</b> $k$: πρώτα ως άθροισμα δυνάμεων του $k$, έπειτα με τον ίδιο τρόπο τους εκθέτες, τους εκθέτες των εκθετών κ.ο.κ. Για παράδειγμα, $35=2^{2^2+1}+2+1$ στη βάση 2.</div><div style="text-align: justify;">Η ακολουθία Goodstein του $M$ ξεκινά από τον $M$ με $k=2$. Σε κάθε βήμα γράφουμε τον αριθμό σε κληρονομική βάση $k$, αντικαθιστούμε κάθε $k$ με $k+1$, αφαιρούμε 1 και συνεχίζουμε με τη βάση $k+1$. Σταματάμε αν βρούμε 0.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε θετικό ακέραιο $M$, η ακολουθία Goodstein φτάνει στο 0 ύστερα από πεπερασμένο πλήθος βημάτων.</div><div style="text-align: justify;">Ο πίνακας της εικόνας δείχνει την περίπτωση $M=3$, που τελειώνει σε πέντε βήματα: $3,3,3,2,1,0$. Για $M=4$ η αρχή είναι $4,26,41,60,83,\ldots$ και το 0 εμφανίζεται μόλις η βάση γίνει $3\cdot 2^{402653211}-1$, αριθμός με 121.210.695 ψηφία.</div><div style="text-align: justify;">Ο Reuben Goodstein απέδειξε το θεώρημα το 1944. Το 1982 οι Laurence Kirby και Jeff Paris έδειξαν ότι δεν αποδεικνύεται μέσα στην αριθμητική Peano, αν και διατυπώνεται σε αυτήν.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/LogicAndComputerScience/Goodstein/TotDGoodstein.pdf (algorithm, M=3 «terminates after 5 iterations», 1944). Computed: M=3 → 3,3,3,2,1,0; every row of the image recomputed, correct; M=4 → 4,26,41,60,83,109,…; structure B→2B+1 followed to base 3071 and in closed form (N=402653183, final base (N+1)·2^(N+1)−1 = 3·2^402653211−1); digits 121210695. Wikipedia «Goodstein’s theorem»: «reaching 0 when the base reaches 3·2^402653211 − 1»; «proved by Reuben Goodstein in 1944 … Laurence Kirby and Jeff Paris showed in 1982».

OLD:
```
alt="THEOREM OF THE DAY: Goodstein’s Theorem"
```
NEW:
```
alt="Πίνακας με τα πέντε βήματα της ακολουθίας Goodstein για τον αριθμό 3, από τη βάση 2 ως τη βάση 6"
```
Evidence: image th4i/14_00.jpg viewed; Greek description instead of the title.

## 15 — Ollerenshaw–Brée
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Τοποθετούμε τους αριθμούς $0,1,\ldots,n^2-1$ σε πίνακα $n\times n$, με $n$ πολλαπλάσιο του 4. Το τετράγωνο λέγεται <b>τελειότατο</b> (most-perfect) αν: (α) δύο κελιά σε απόσταση $n/2$ πάνω στην ίδια διαγώνιο έχουν πάντα άθροισμα $n^2-1$· (β) κάθε τετράγωνο $2\times 2$ γειτονικών κελιών έχει άθροισμα $2(n^2-1)$. Οι απέναντι πλευρές του πίνακα θεωρούνται ενωμένες.</div><div style="text-align: justify;"><b>Θεώρημα.</b> Έστω $n=p_1^{s_1}\cdots p_r^{s_r}$ η ανάλυση του $n$ σε πρώτους, με $p_1=2$, $s_1\ge 2$, και $\tau(n)$ το πλήθος των διαιρετών του. Αν δεν μετράμε χωριστά τις στροφές και τις ανακλάσεις, το πλήθος των τελειότατων τετραγώνων είναι\[N(n)=M(n)\sum_{v=0}^{\tau(n)}W(v)\bigl[W(v)+W(v+1)\bigr],\]όπου\[M(n)=2^{n-2}\left(\tfrac n2\right)!^{\,2},\]\[W(v)=\sum_{i=0}^{v}(-1)^{v+i}\binom{v+1}{i+1}\prod_{j=1}^{r}\binom{s_j+i}{i}.\]</div><div style="text-align: justify;">Ο τύπος δίνει $N(4)=48$, $N(8)=368\,640$ και $N(12)=22\,295\,347\,200$. Στην εικόνα το μεγάλο τετράγωνο $8\times 8$ είναι τελειότατο: κάθε γραμμή, στήλη και διαγώνιος έχει άθροισμα 252. Τα μικρά δείχνουν βήματα της κατασκευής ενός τελειότατου τετραγώνου $4\times 4$ (πάνω δεξιά).</div><div style="text-align: justify;">Τον τύπο βρήκαν η Kathleen Ollerenshaw και ο David Brée.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/MostPerfect/TotDMostPerfect.pdf (definition and formula). th4A_calc.py: formula gives 48, 368640, 22295347200; exhaustive search for n=4 gives 384 squares = 48·8; the 8×8 and the upper right 4×4 of the image satisfy (a), (b) with wrap-around, sums 252 and 30 on all rows, columns and broken diagonals. Wikipedia «Most-perfect magic square»: Ollerenshaw and Brée «give a method of construction and enumeration of all most-perfect magic squares».

OLD:
```
alt="THEOREM OF THE DAY: The Ollerenshaw–Bree Formula"
```
NEW:
```
alt="Τελειότατο μαγικό τετράγωνο 8×8 με τους αριθμούς 0 έως 63 και τρία τετράγωνα 4×4 με βήματα κατασκευής"
```
Evidence: image th4i/15_00.jpg viewed; Greek description instead of the title.

## 16 — Τριμερές θεώρημα Turán
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Ένα γράφημα είναι τριμερές αν οι κορυφές του χωρίζονται σε τρία σύνολα $A$, $B$, $C$, ώστε καμία ακμή να μην ενώνει κορυφές του ίδιου συνόλου. <b>Πυκνότητα</b> μεταξύ δύο συνόλων είναι το πλήθος των ακμών τους προς το μέγιστο δυνατό, π.χ.\[d(A,B)=\frac{\text{ακμές μεταξύ }A\text{ και }B}{|A|\cdot|B|}.\]</div><div style="text-align: justify;"><b>Θεώρημα.</b> Έστω $\gamma=d(A,B)$, $\alpha=d(B,C)$, $\beta=d(A,C)$ και $\varphi=\frac{1+\sqrt5}{2}$ ο λόγος της χρυσής τομής. Αν\[\alpha,\ \beta,\ \gamma\ \gt\ \frac1\varphi\approx 0{,}618,\]τότε το γράφημα περιέχει τρίγωνο.</div><div style="text-align: justify;">Γενικότερα, τρίγωνο υπάρχει πάντα όταν $\alpha\beta+\gamma\gt 1$, $\beta\gamma+\alpha\gt 1$ και $\gamma\alpha+\beta\gt 1$. Για ίσες πυκνότητες το όριο δίνεται από την $x^2+x=1$, με θετική ρίζα $x=\frac1\varphi$.</div><div style="text-align: justify;">Το γράφημα της εικόνας δεν έχει τρίγωνο. Εκεί $\alpha=\frac14$, $\beta=\frac13$, $\gamma=\frac{11}{12}$ και $\alpha\beta+\gamma=1$, οπότε η πρώτη συνθήκη μόλις αποτυγχάνει.</div><div style="text-align: justify;">Το αποτέλεσμα δημοσίευσαν το 2006 οι Adrian Bondy, Jian Shen, Stéphan Thomassé και Carsten Thomassen.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/TripartiteTuran/TotDTripartiteTuran.pdf (statement, condition (1), names, 2006). Second source hal-lirmm.ccsd.cnrs.fr/lirmm-00140328 (Combinatorica 26, 2006, 121–131; Bondy, Shen, Thomassé, Thomassen): a finite tripartite graph with all edge densities greater than the golden ratio (there the positive root of x²+x=1) has a triangle, best possible. Computed: 1/4·1/3+11/12=1; picture parts 3, 4, 6 vertices, A–B edges 3+8=11 of 12.

OLD:
```
alt="THEOREM OF THE DAY: A Tripartite Turán Theorem"
```
NEW:
```
alt="Τριμερές γράφημα χωρίς τρίγωνα με μέρη A, B, C και πυκνότητες ακμών α, β, γ"
```
Evidence: image th4i/16_00.jpg viewed; Greek description instead of the title.

## TITLE 0: Θεώρημα IBIS: Πότε οι βάσεις μιας ομάδας μεταθέσεων έχουν όλες ίδιο μέγεθος
## TITLE 1: Μικρό θεώρημα του Fermat: Το υπόλοιπο του aᵖ⁻¹ στη διαίρεση με πρώτο p
## TITLE 2: Ημικανονικές πλακοστρώσεις: Πόσες υπάρχουν και με ποια κανονικά πολύγωνα
## TITLE 3: Θεώρημα του Wilson: Πότε το (n−1)! αφήνει υπόλοιπο n−1 στη διαίρεση με το n
## TITLE 4: Ρητός τύπος του Riemann: Το πλήθος των πρώτων αριθμών από τις ρίζες της ζήτα
## TITLE 5: Διωνυμικό θεώρημα: Το ανάπτυγμα του (x + y)ⁿ και οι συντελεστές για μη ακέραιο n
## TITLE 6: Μικρά κενά μεταξύ πρώτων αριθμών: Το θεώρημα Goldston–Pintz–Yıldırım
## TITLE 7: Εικασία του Catalan (θεώρημα Mihăilescu): 8 και 9, διαδοχικές τέλειες δυνάμεις
## TITLE 8: Λήμμα του Woodall (Hopping Lemma): Πότε ένας κύκλος γραφήματος δεν είναι μέγιστος
## TITLE 9: Θεωρήματα μη πληρότητας του Gödel σε ένα λεπτό: Το όνειρο του Hilbert
## TITLE 10: Θεώρημα των τεσσάρων χρωμάτων: Πότε δύο περιοχές ενός χάρτη είναι γειτονικές
## TITLE 11: Δεύτερο θεώρημα μη πληρότητας του Gödel και το θεώρημα Paris–Harrington
## TITLE 12: Θεωρήματα Sylow: Υποομάδες με pⁿ στοιχεία και οι τέσσερις καμπάνες
## TITLE 13: Τριγωνικό πρίσμα: Χωρισμός σε τρεις πυραμίδες ίσου όγκου (Στοιχεία XII.7)
## TITLE 14: Θεώρημα του Goodstein: Οι ακολουθίες για τους αριθμούς 3 και 4 βήμα προς βήμα
## TITLE 15: Τύπος Ollerenshaw–Brée: Πόσα τελειότατα μαγικά τετράγωνα n × n υπάρχουν;
## TITLE 16: Τρίγωνα σε τριμερή γραφήματα: Ένα θεώρημα τύπου Turán με τη χρυσή τομή

## UNVERIFIED
- none.

## IMG 4: the formula printed on top has «+ ΣR(x^ρ)»; it should be «− ΣR(x^ρ)» (or be cropped away). The picture can stay: the text warns the reader.
## IMG 7: the list of near misses lacks 3² − 2² = 5. The picture can stay: the text says so.

## NOTES
- All 14 PDFs (0, 2–8, 11–16) and the plus.maths.org article of 9 opened with WebFetch, one at a time; no dead link. 1 was not fetched (duplicate).
- 4: the picture itself prints the formula with the wrong sign, «π(x) = R(x) + ΣR(x^ρ)» (it is the same in today's PDF); the correct formal version has a minus, and even that series diverges according to arXiv 2609.02713. The new text states the proved formula for Π₀(x) and warns about the picture. The PDF also says that R(541) is 100 «to the nearest integer»; it is 100.699 (nearest integer 101): not repeated.
- 7: the picture is not complete: 3²−2²=5 is missing. All printed lines are right. The heading «x^p − y^q ≤ 10» leaves out the difference 1 on purpose (the theorem itself).
- 11: the SETI picture does belong to this sheet (Paris–Harrington as an application). The PDF's «35 years after» (1931 to 1977 is 46 years) is not repeated.
- 15: the PDF dates the book 1988; Wikipedia (ISBN 0-905091-06-X) 1998: no year written in the post.
- 16: the brief had «Thomassé» twice; the HAL record and the PDF have Carsten Thomassen as fourth author.
- 13: the picture shows only the first cut; the text says so.
- 5: no duplicate. th9 #20 (1639003881776223896) is only a picture of (a+b)^n for n ≤ 4; keep both.
- 9 / 11: other Gödel posts (th1, th2, th3 #6/#7/#26, th5 2764585366110229704 = first theorem, th9 540484395091344289 = second theorem from the Greek Wikipedia) are different treatments: keep.
- 10: th2 (4843467517311469019, graph version, TOTD sheet) and th9 7365157489315285420 (history) are different: keep.
- 14: th2 6423108028293928705 is a long article with the proof; 14 has its own sheet and table: keep both.
- 6: the 2026 bounds change almost weekly (MathWorld table through 15 Dec 2026: 240 … 156), therefore only «240 και κάτω» and «ο έλεγχός τους συνεχίζεται».


## DESC
- 0: Η διατύπωση του θεωρήματος IBIS για τις βάσεις μιας ομάδας μεταθέσεων, με παράδειγμα τις 16 συμμετρίες ενός οκταέδρου.
- 1: Το μικρό θεώρημα του Fermat, με εικόνα και σύνδεσμο προς τη σελίδα του Theorem of the Day.
- 2: Οι τρεις κανονικές και οι οκτώ ημικανονικές πλακοστρώσεις του επιπέδου με κανονικά πολύγωνα και ο συμβολισμός τους.
- 3: Το θεώρημα του Wilson για τους πρώτους αριθμούς, με το παράδειγμα 6! διά 7 και το συνδυαστικό λήμμα της απόδειξης.
- 4: Ο ρητός τύπος του Riemann για το πλήθος των πρώτων αριθμών, με το σωστό πρόσημο, και η προσέγγιση με τη συνάρτηση R(x).
- 5: Το διωνυμικό θεώρημα, οι διωνυμικοί συντελεστές ως καμπύλες για πραγματικό n και ο υπολογισμός της √5 με σειρά.
- 6: Το θεώρημα των Goldston, Pintz και Yıldırım για τα μικρά κενά μεταξύ πρώτων και τα φράγματα που ακολούθησαν.
- 7: Η εικασία του Catalan, που απέδειξε ο Mihăilescu, και δυνάμεις ακεραίων που διαφέρουν το πολύ κατά 10.
- 8: Η διατύπωση του λήμματος του Woodall για τους μέγιστους κύκλους ενός γραφήματος, με παράδειγμα 13 κορυφών.
- 9: Το όνειρο του Hilbert για τα θεμέλια των μαθηματικών και τι έδειξαν τα δύο θεωρήματα μη πληρότητας του Gödel.
- 10: Τι λέει το θεώρημα των τεσσάρων χρωμάτων, ποιες περιοχές θεωρούνται γειτονικές και πώς αποδείχτηκε με υπολογιστή.
- 11: Το δεύτερο θεώρημα μη πληρότητας του Gödel και γιατί το θεώρημα Paris–Harrington δεν αποδεικνύεται στην αριθμητική Peano.
- 12: Τα τρία θεωρήματα Sylow για τις υποομάδες μιας πεπερασμένης ομάδας, με παράδειγμα τις 24 μεταθέσεις τεσσάρων αντικειμένων.
- 13: Πώς ένα τριγωνικό πρίσμα χωρίζεται σε τρεις πυραμίδες ίσου όγκου και πώς προκύπτει ο όγκος της πυραμίδας.
- 14: Ο ορισμός της ακολουθίας Goodstein, το θεώρημα ότι φτάνει πάντα στο 0 και τι συμβαίνει για τους αριθμούς 3 και 4.
- 15: Ο τύπος των Ollerenshaw και Brée για το πλήθος των τελειότατων μαγικών τετραγώνων, με παράδειγμα τάξης 8.
- 16: Ποιες πυκνότητες ακμών αναγκάζουν ένα τριμερές γράφημα να έχει τρίγωνο και πώς εμφανίζεται η χρυσή τομή.
