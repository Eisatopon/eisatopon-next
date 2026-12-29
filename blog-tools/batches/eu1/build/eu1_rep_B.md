# eu1 group B: posts 0,1,2,3,4,7,9,11,12,13,15,16,18,21,23,26,27,31,34,36

## 0 — Διάλεξη Raymond Flood
OLD:
```
Μια σειρά από διαλέξεις που εξετάζουν την προσωπικότητα και μερικές από τις εργασίες ορισμένων διάσημων μαθηματικών.
```
NEW:
```
Διάλεξη του καθηγητή Raymond Flood στο Gresham College για τον Leonhard Euler (στα αγγλικά, 53 λεπτά, ανέβηκε στο YouTube τον Νοέμβριο του 2014). Ανήκει σε σειρά διαλέξεων για τη ζωή και το έργο διάσημων μαθηματικών. Κεντρικό θέμα της είναι ο τύπος \(e^{ix}=\cos x+i\sin x\), που συνδέει την εκθετική συνάρτηση με τις τριγωνομετρικές. Για \(x=\pi\) δίνει \(e^{i\pi}=-1\), αφού \(\cos\pi=-1\) και \(\sin\pi=0\).
```
Evidence: YouTube oembed: title «Euler's Exponentials - Professor Raymond Flood», author «Gresham College»; watch page: «Nov 24, 2014», length 53:08, description «A thorough examination of the life and work of … Leonhard Euler … e ix = cosx + i sinx: a relation connecting the exponential and trigonometric functions». Series: statement of the post itself.

## 1 — 3Blue1Brown, e
OLD:
```
alt="What's so special about Euler's number e?"
```
NEW:
```
alt="Η γραφική παράσταση της εκθετικής συνάρτησης και η ισότητα e = 2.71828… με την ερώτηση «What is this?»"
```
Evidence: Image 01_00 viewed; English alt.

OLD:
```
<div class="separator" style="clear: both; text-align: left;"><a href="https://www.3blue1brown.com/lessons/eulers-number">What's so special about Euler's number e?</a></div>
```
NEW:
```
<p>Τι το ιδιαίτερο έχει ο αριθμός \(e=2{,}71828\ldots\); Η απάντηση φαίνεται από την παράγωγο μιας εκθετικής συνάρτησης. Για το \(2^t\) έχουμε</p>
<div>\[\frac{2^{t+h}-2^t}{h}=2^t\cdot\frac{2^h-1}{h}.\]</div>
<p>Ο δεύτερος παράγοντας δεν εξαρτάται από το \(t\). Όταν το \(h\) τείνει στο \(0\), πλησιάζει τον αριθμό \(\ln2\approx0{,}6931\). Άρα η παράγωγος του \(2^t\) είναι ανάλογη με το ίδιο το \(2^t\). Με βάση το \(3\) η σταθερά γίνεται \(\ln3\approx1{,}0986\). Ο \(e\) είναι η βάση για την οποία η σταθερά ισούται ακριβώς με \(1\), οπότε</p>
<div>\[\frac{d}{dt}e^t=e^t.\]</div>
<p>Αυτή την ιδέα αναπτύσσει το μάθημα του Grant Sanderson (3Blue1Brown, 2017), με κείμενο και βίντεο στα αγγλικά: <a href="https://www.3blue1brown.com/lessons/eulers-number">What’s so special about Euler’s number e?</a></p>
```
Evidence: Page alive (200): «What is the derivative of a^x? Why is e^x its own derivative? This video shows how to think about the rule for differentiating exponential functions. May 2, 2017 Lesson by Grant Sanderson»; it develops 2^{t+dt}-2^t over dt in the same way. eu1B_calc.py: ln 2 = 0.6931471806, ln 3 = 1.098612289.

## 2 — Από τον Euler στα γλωσσικά μοντέλα
OLD:
```
<h2 style="color: #315b7d; font-size: 24px;"><div class="separator"
```
NEW:
```
<div class="separator"
```
Evidence: Markup: the picture block stood inside the h2; the heading is reopened after it.

OLD:
```
alt="Μαθηματική απεικόνιση της σχέσης του Euler \(e^{i\theta}=\cos\theta+i\sin\theta\), με περιστροφή στον μοναδιαίο κύκλο και τη σύνδεσή της με τα ημιτονοειδή κύματα του ημιτόνου και του συνημιτόνου."
```
NEW:
```
alt="Μαυροπίνακας με τον τύπο e^(iθ) = cos θ + i sin θ, τον μοναδιαίο κύκλο και τις καμπύλες του συνημιτόνου και του ημιτόνου"
```
Evidence: Raw LaTeX in alt; image 02_00 viewed.

OLD:
```
🌀 Από τον Euler στα Σύγχρονα AI — Όταν η εκθετική γίνεται περιστροφή
```
NEW:
```
<h2 style="color: #315b7d; font-size: 24px;">Όταν η εκθετική γίνεται περιστροφή
```
Evidence: Second half of the markup repair.

OLD:
```
Όταν όμως ο εκθέτης γίνει καθαρά φανταστικός, \(i\theta\), τότε
```
NEW:
```
Όταν όμως ο εκθέτης γίνει καθαρά φανταστικός, \(i\theta\) με \(\theta\) πραγματικό, τότε
```
Evidence: |e^{iθ}|=e^{-Im θ}, equal to 1 only for real θ.

OLD:
```
<strong>Ο μιγαδικός πολλαπλασιασμός μετατρέπεται σε περιστροφή.</strong>
```
NEW:
```
<strong>Ο πολλαπλασιασμός με \(e^{i\theta}\) είναι περιστροφή κατά γωνία \(\theta\) γύρω από την αρχή.</strong>
```
Evidence: Precision: multiplication by a general complex number also scales by its modulus; only factors of modulus 1 are pure rotations.

OLD:
```
περιστρέφονται κατά γωνίες που εξαρτώνται από τη θέση ενός token.
```
NEW:
```
περιστρέφονται κατά γωνίες που εξαρτώνται από τη θέση ενός token, δηλαδή μιας λέξης ή ενός κομματιού λέξης. Η μέθοδος παρουσιάστηκε το 2021 στην εργασία «RoFormer: Enhanced Transformer with Rotary Position Embedding».
```
Evidence: https://export.arxiv.org/abs/2104.09864: title as quoted, citation_date 2021/04/20, «the proposed RoPE encodes the absolute position with a rotation matrix».

OLD:
```
\text{Euler}
\;\longrightarrow\;
e^{i\theta}
\;\longrightarrow\;
\text{περιστροφή}
\;\longrightarrow\;
\sin,\cos
\;\longrightarrow\;
\text{Fourier}
\;\longrightarrow\;
\text{σύγχρονες εφαρμογές}
```
NEW:
```
\begin{gathered}
\text{Euler}\;\longrightarrow\;e^{i\theta}\;\longrightarrow\;\text{περιστροφή}\\
\longrightarrow\;\sin,\cos\;\longrightarrow\;\text{Fourier}\\
\longrightarrow\;\text{σύγχρονες εφαρμογές}
\end{gathered}
```
Evidence: Layout 7d: one line of about 600 px does not fit a phone. 1748 confirmed: Wikipedia «Euler's formula»: «The formula was first published in 1748 in his foundational work Introductio in analysin infinitorum».

## 3 — Χριστουγεννιάτικο δέντρο i = e^(iπ/2)
OLD:
```
Σε αυτή την ευρηματική απεικόνιση, η εξίσωση μετατρέπεται σε 
```
NEW:
```
Στην εικόνα η ισότητα \(i=e^{i\pi/2}\) μετατρέπεται σε 
```
Evidence: Image 03_00 viewed: it states i = e^{iπ/2} (small, left) and builds the tree from it; e^{iπ}+1=0 is not in the image.

OLD:
```
αντιπροσωπεύει το σημείο όπου η φαντασία συναντά τη μαθηματική ακρίβεια. Κάθε επίπεδο σχηματίζεται από τη σταδιακή επανάληψη του 
```
NEW:
```
έχει τον εκθέτη \(\frac{i\pi}{2}\). Κάθε επόμενο επίπεδο σχηματίζεται όταν το \(i\) του εκθέτη αντικατασταθεί από το ίσο του 
```
Evidence: Structure of the image: iπ/2 at the top, below it repeated «e … π / 2».

OLD:
```
, συμβολίζοντας τη <strong data-end="713" data-start="692">σπειροειδή κίνηση</strong> των μιγαδικών αριθμών γύρω από τον κύκλο του <strong data-end="781" data-start="759">μιγαδικού επιπέδου</strong>. Οι πολύχρωμες μπάλες δίνουν ζωή στους όρους της εξίσωσης — μια γιορτή για το μάτι και το μυαλό.
```
NEW:
```
:</p>
<div>\[i=e^{\frac{\pi}{2}i}=e^{\frac{\pi}{2}e^{\frac{\pi}{2}i}}=e^{\frac{\pi}{2}e^{\frac{\pi}{2}e^{\frac{\pi}{2}i}}}=\cdots\]</div>
<p>Σε κάθε βήμα η ισότητα είναι ακριβής, επειδή \(e^{i\pi/2}=\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}=i\).
```
Evidence: No spiral motion is involved: each replacement is the exact identity i=e^{iπ/2} (eu1B_calc.py: exp(iπ/2) = 1.0j).

OLD:
```
Η εξίσωση του Euler ενώνει πέντε από τις θεμελιώδεις σταθερές των μαθηματικών:&nbsp;το 
```
NEW:
```
Αν υψώσουμε την \(i=e^{i\pi/2}\) στο τετράγωνο, παίρνουμε \(-1=e^{i\pi}\), δηλαδή την ταυτότητα του Euler \(e^{i\pi}+1=0\). Σε αυτήν εμφανίζονται πέντε βασικές σταθερές των μαθηματικών:&nbsp;το 
```
Evidence: The five constants belong to e^{iπ}+1=0, which the post never wrote; it follows by squaring.

OLD:
```
· ένας δεσμός που οι μαθηματικοί θεωρούν σύμβολο καθαρής αρμονίας.
```
NEW:
```
.
```
Evidence: Unsupported statement about what mathematicians think.

OLD:
```
 — αποδεικνύοντας πως ακόμα και οι πιο αφηρημένες έννοιες μπορούν να μεταμορφωθούν σε 
```
NEW:
```
 και μια ισότητα γίνεται 
```
Evidence: Overstatement («αποδεικνύοντας»).

## 4 — Κόσκινο του Euler (βίντεο)
OLD:
```
<div style="text-align: center;"><div style="margin:18px auto;
```
NEW:
```
<p>Στο κόσκινο του Ερατοσθένη ένας σύνθετος αριθμός μπορεί να διαγραφεί πολλές φορές, μία για κάθε πρώτο διαιρέτη του. Στην παραλλαγή που λέγεται κόσκινο του Euler κάθε σύνθετος διαγράφεται ακριβώς μία φορά.</p>
<p>Ο τύπος του Legendre μετρά πόσοι αριθμοί απομένουν, άρα και πόσοι πρώτοι \(\pi(x)\) υπάρχουν μέχρι το \(x\). Αν \(P\) είναι το γινόμενο των πρώτων μέχρι το \(\sqrt{x}\) και \(\mu\) η συνάρτηση Möbius, τότε</p>
<div>\[\pi(x)-\pi(\sqrt{x})+1=\sum_{d\mid P}\mu(d)\left\lfloor\frac{x}{d}\right\rfloor.\]</div>
<p>Για \(x=30\) οι πρώτοι μέχρι το \(\sqrt{30}\) είναι οι \(2,3,5\) και το δεξί μέλος δίνει</p>
<div>\[\begin{aligned}&amp;30-(15+10+6)\\&amp;+(5+3+2)-1=8.\end{aligned}\]</div>
<p>Άρα \(\pi(30)=8+3-1=10\). Πράγματι, οι πρώτοι είναι οι \(2,3,5,7,11,13,17,19,23,29\).</p>
<p>Στο βίντεο του καναλιού psychedelickoala (στα αγγλικά, 35 λεπτά, 2023) ο τύπος προκύπτει από το κόσκινο του Euler.</p>
<div style="text-align: center;"><div style="margin:18px auto;
```
Evidence: YouTube oembed: «Legendre's formula, Euler's sieve», psychedelickoala; page: Feb 22, 2023, 35:31, «In this video I use it to derive a (very inefficient) exact formula for the number of primes below a given bound. Chapter 1- Euler's sieve … Chapter 2- Legendre's formula». Wikipedia «Sieve of Eratosthenes»: «a version of the sieve of Eratosthenes in which each composite number is eliminated exactly once». MathWorld «Legendre's Formula»: «counts the number of positive integers less than or equal to a real number x which are not divisible by any of the first a primes». Computed: x=30 → 30−31+10−1=8, 8+3−1=10=π(30); x=100 → 22, 25=π(100).

## 7 — Τύπος του Euler και ομάδες (βίντεο)
OLD:
```
<div style="text-align: center;"><div style="margin:18px auto;
```
NEW:
```
<p>Γιατί το \(e^{i\theta}\) είναι περιστροφή; Η θεωρία ομάδων δίνει μια διαισθητική απάντηση. Κάθε αριθμός μπορεί να ιδωθεί με δύο τρόπους:</p>
<ul>
<li>ως μετατόπιση του επιπέδου, και τότε η διαδοχή δύο μετατοπίσεων αντιστοιχεί στην πρόσθεση,</li>
<li>ως τέντωμα ή περιστροφή του επιπέδου (για μη μηδενικούς αριθμούς), και τότε η διαδοχή αντιστοιχεί στον πολλαπλασιασμό.</li>
</ul>
<p>Η εκθετική συνάρτηση μετατρέπει την πρόσθεση σε πολλαπλασιασμό: \(e^{z+w}=e^z e^w\). Έτσι οι οριζόντιες μετατοπίσεις γίνονται τεντώματα και οι κατακόρυφες γίνονται περιστροφές. Κατακόρυφη μετατόπιση κατά \(\pi\) γίνεται περιστροφή \(180^\circ\), που στέλνει το \(1\) στο \(-1\):</p>
<div>\[e^{i\pi}=-1.\]</div>
<p>Αυτό δεν είναι αυστηρή απόδειξη αλλά τρόπος να καταλάβουμε τον τύπο. Το βίντεο είναι του 3Blue1Brown (στα αγγλικά, 22 λεπτά, 2017).</p>
<div style="text-align: center;"><div style="margin:18px auto;
```
Evidence: YouTube oembed: «Euler's formula with introductory group theory», 3Blue1Brown; page: Mar 3, 2017, 22:11, «Intuition for e^(πi) = -1, using the main ideas from group theory». Lesson text https://www.3blue1brown.com/lessons/eulers-formula-via-group-theory/ (200): «additive group of complex numbers», sliding actions, «multiplicative group», stretching; «The idea we'll be exploring isn't even a proof, it is really just an intuition».

## 9 — Ιστορία του e
OLD:
```
alt="Colorful poster Euler's Number e, large formula e equals limit (1+1/n)^n, definition and approximate value 2.71828, accurate portrait of Leonhard Euler old with white wig.  Ελληνικά: Πολύχρωμο poster Αριθμός e του Euler, μεγάλος τύπος ορίου, ορισμός και τιμή 2.71828, σωστό πορτρέτο του Leonhard Euler ηλικιωμένου με άσπρη περούκα."
```
NEW:
```
alt="Αφίσα στα αγγλικά με τον αριθμό e ως όριο του (1 + 1/n)^n, την τιμή 2.71828… και πορτρέτο του Leonhard Euler"
```
Evidence: Bilingual prompt-like alt; image 09_00 viewed.

OLD:
```
Ο <strong>Jacob Bernoulli</strong> συνάντησε πρώτος
```
NEW:
```
Ήδη το 1618, σε παράρτημα έργου του John Napier για τους λογαρίθμους, δημοσιεύτηκε πίνακας με λογαρίθμους που σήμερα θα λέγαμε ότι έχουν βάση το e. Ο ίδιος ο αριθμός όμως δεν αναφερόταν εκεί.</p><p>Ο <strong>Jacob Bernoulli</strong> συνάντησε πρώτος
```
Evidence: Wikipedia «e (mathematical constant)»: «The first calculations entailing this constant were published in 1618 in the table of an appendix of a work on logarithms by John Napier. However, this did not contain the constant itself, but simply a list of natural logarithms». (The one historical point that post 26 had.) Recomputed: (1+1/n)^n for n=1,2,4,12 = 2; 2.25; 2.4414; 2.6130: correct.

OLD:
```
Ήταν η πρώτη φορά που ένας αριθμός οριζόταν μέσα από μια οριακή διαδικασία — αν και ο ίδιος
```
NEW:
```
Αν το δεχτούμε ως ορισμό του e, ήταν η πρώτη φορά που ένας αριθμός οριζόταν μέσα από μια οριακή διαδικασία. Ο ίδιος πάντως
```
Evidence: MacTutor https://mathshistory.st-andrews.ac.uk/HistTopics/e/: «if we accept this as a definition of e, it is the first time that a number was defined by a limiting process. He certainly did not recognise any connection between his work and that on logarithms».

OLD:
```
Η πρώτη γνωστή δημόσια εμφάνιση του συμβόλου έγινε σε επιστολή
```
NEW:
```
Το σύμβολο υπάρχει και σε επιστολή
```
Evidence: A private letter is not a public appearance, and it is not the first known one (the text itself dates the first use to 1727–28). Wikipedia: «started to use the letter e for the constant in 1727 or 1728, in an unpublished paper on explosive forces in cannons, and in a letter to Christian Goldbach on 25 November 1731».

## 11 — Προσέγγιση του e με τα ψηφία 1–9
OLD:
```
alt="Η εντυπωσιακή μαθηματική προσέγγιση \(e\approx(1+9^{-4^{7\times6}})^{3^{2^{85}}}\) προβάλλεται με ευδιάκριτη πολύχρωμη μαθηματική γραφή σε σύγχρονο ψηφιακό πίνακα. Εικόνα 16:9 με το λογότυπο e / eisatopon.gr κάτω δεξιά."
```
NEW:
```
alt="Λευκός πίνακας με την προσέγγιση e ≈ (1 + 9^(−4^(7×6)))^(3^(2^85))"
```
Evidence: Raw LaTeX and image prompt («Εικόνα 16:9 με το λογότυπο») in alt; image 11_00 viewed, formula correct.

OLD:
```
Με μια πρώτη ματιά δύσκολα μπορεί κανείς
```
NEW:
```
Η παράσταση χρησιμοποιεί κάθε ψηφίο από το 1 έως το 9 ακριβώς μία φορά. Τη βρήκε ο R. Sabey το 2004.
</p>

<p>
Με μια πρώτη ματιά δύσκολα μπορεί κανείς
```
Evidence: MathWorld «e Approximations»: «a zeroless pandigital approximation that is correct to 18457734525360901453873570 decimal digits … was found by R. Sabey in 2004 (Friedman 2004)». Digits used: 1,9,4,7,6,3,2,8,5.

OLD:
```
είναι ασύλληπτα μεγάλο, η τιμή της παράστασης βρίσκεται εξαιρετικά κοντά στο \(e\).
```
NEW:
```
είναι τεράστιο, η τιμή της παράστασης βρίσκεται πολύ κοντά στο \(e\). Η διαφορά είναι περίπου \(\dfrac{e}{2n}\), οπότε συμφωνούν περίπου τα πρώτα \(1{,}8\cdot10^{25}\) ψηφία.
```
Evidence: (1+1/n)^n = e(1−1/(2n)+…); eu1B_calc.py (60 digits): −log10(e/(2n)) = 18457734525360901453873569.695, i.e. about 1.8·10^25 digits, in agreement with MathWorld. 4^42=2^84 and 2·4^42=2^85 checked.

## 12 — Ιστορία του i
OLD:
```
δεν εμφανίστηκαν αρχικά από την προσπάθεια
```
NEW:
```
δεν επιβλήθηκαν από την προσπάθεια
```
Evidence: The first occurrence in print IS a quadratic problem: Wikipedia «Ars Magna (Cardano book)»: «contains the first occurrence of complex numbers (chapter XXXVII). The problem … find two numbers whose sum is equal to 10 and whose product is equal to 40».

OLD:
```
μεθόδους για τη γενική επίλυση κυβικών και τεταρτοβάθμιων εξισώσεων.
```
NEW:
```
μεθόδους για την επίλυση κυβικών και τεταρτοβάθμιων εξισώσεων. Τις είχαν βρει κυρίως ο Scipione del Ferro, ο Niccolò Tartaglia και ο Lodovico Ferrari.
```
Evidence: MacTutor «Quadratic, cubic and quartic equations»: «Dal Ferro is credited with solving cubic equations algebraically»; «After Tartaglia had shown Cardan how to solve cubics, Cardan encouraged his own student, Lodovico Ferrari, to examine quartic equations. Ferrari managed to solve the quartic … Cardan published all 20 cases of quartic equations in Ars Magna».

OLD:
```
\sqrt[3]{-\frac q2+
\sqrt{\left(\frac q2\right)^2+
\left(\frac p3\right)^3}}
+
\sqrt[3]{-\frac q2-
\sqrt{\left(\frac q2\right)^2+
\left(\frac p3\right)^3}}.
\]
```
NEW:
```
\begin{aligned}[t]
&amp;\sqrt[3]{-\frac q2+\sqrt{\left(\frac q2\right)^2+\left(\frac p3\right)^3}}\\
&amp;+\sqrt[3]{-\frac q2-\sqrt{\left(\frac q2\right)^2+\left(\frac p3\right)^3}}.
\end{aligned}
\]
```
Evidence: Layout 7d: too wide for a phone in one line. Formula unchanged; checked for p=−15, q=−4: (q/2)²+(p/3)³ = 4−125 = −121.

OLD:
```
Ωστόσο, η μέθοδος του Cardano οδηγεί
```
NEW:
```
Οι άλλες δύο ρίζες, \(-2+\sqrt3\) και \(-2-\sqrt3\), είναι επίσης πραγματικές.
</p>

<p>
Ωστόσο, η μέθοδος του Cardano οδηγεί
```
Evidence: sympy solve(x³−15x−4) = [4, −2−√3, −2+√3]; shows that this is the case «three real roots».

OLD:
```
<h3 style="font-size: 20px; margin: 24px 0px 12px;">1572: Ο Bombelli
```
NEW:
```
<p>
Ο ίδιος ο Cardano υπολόγισε με τέτοιες ρίζες σε ένα δευτεροβάθμιο πρόβλημα: δύο αριθμοί με άθροισμα \(10\) και γινόμενο \(40\). Βρήκε τους \(5+\sqrt{-15}\) και \(5-\sqrt{-15}\) και σχολίασε ότι το αποτέλεσμα είναι όσο λεπτό, τόσο και άχρηστο.
</p>

<h3 style="font-size: 20px; margin: 24px 0px 12px;">1572: Ο Bombelli
```
Evidence: Wikipedia «Ars Magna (Cardano book)»: «The answer is 5 + √−15 and 5 − √−15 … as subtle as it is useless … It is a common misconception that Cardano introduced complex numbers in solving cubic equations … Cardano never applies his formula in those cases». sympy: (5+√−15)(5−√−15)=40. MacTutor (Quadratic, cubic and quartic equations) gives the same comment.

OLD:
```
<strong>Leonhard Euler</strong> καθιέρωσε τη χρήση του συμβόλου
```
NEW:
```
<strong>Leonhard Euler</strong> εισήγαγε το σύμβολο
```
Evidence: Wikipedia «Leonhard Euler»: «He also introduced … the letter i to denote the imaginary unit». Only the introduction is supported. Bombelli's (2±√−1)³ = 2±11√−1 checked by sympy; L'Algebra 1572 confirmed.

## 13 — Συνεχές κλάσμα του e
OLD:
```
ήδη με 20 «ορόφους» εμφωλευμένων κλασμάτων, η τιμή ταυτίζεται με το \(e=2{,}718281828459\ldots\) με ακρίβεια μηχανής (διαφορά μικρότερη από \(10^{-15}\)).</p>
```
NEW:
```
ήδη με 20 «ορόφους» εμφωλευμένων κλασμάτων η τιμή διαφέρει από το \(e=2{,}718281828459\ldots\) περίπου κατά \(3\cdot10^{-22}\).</p>
<details style="margin-top: 16px;"><summary style="cursor: pointer; font-weight: 700;">Απόδειξη</summary>
<p>Αν σταματήσουμε το κλάσμα στους παρονομαστές \(1,2,\ldots,n\), παίρνουμε το κλάσμα \(p_n/q_n\). Για \(n\ge2\) οι αριθμητές και οι παρονομαστές ικανοποιούν την ίδια αναδρομή:</p>
<div>\[X_n=nX_{n-1}+(n-1)X_{n-2},\]</div>
<p>με \(p_0=2,\ p_1=3\) και \(q_0=q_1=1\). Έστω \(D_m\) το πλήθος των μεταθέσεων \(m\) αντικειμένων στις οποίες κανένα δεν μένει στη θέση του. Ισχύει \(D_m=(m-1)(D_{m-1}+D_{m-2})\). Με αντικατάσταση στην αναδρομή επαληθεύουμε ότι</p>
<div>\[p_n=(n+2)\,n!,\qquad q_n=\frac{D_{n+2}}{n+1}.\]</div>
<p>Για το \(p_n\) το δεξί μέλος είναι \(n(n+1)(n-1)!+(n-1)\,n\,(n-2)!\), δηλαδή \((n+1)\,n!+n!=(n+2)\,n!\). Για το \(q_n\): \(D_{n+1}+D_n=\dfrac{D_{n+2}}{n+1}\). Επομένως</p>
<div>\[\frac{p_n}{q_n}=\frac{(n+2)!}{D_{n+2}}\longrightarrow e,\]</div>
<p>επειδή \(\dfrac{D_m}{m!}=\displaystyle\sum_{k=0}^{m}\frac{(-1)^k}{k!}\longrightarrow\frac1e\). Τα πρώτα κλάσματα είναι \(2,\ 3,\ \frac83,\ \frac{30}{11},\ \frac{144}{53}\).</p>
</details>
```
Evidence: The post says «Να αποδειχθεί» but gave no proof. eu1B_calc.py: 20 levels differ from e by 2.74e-22; recurrence and closed forms p_n=(n+2)·n!, q_n=D_{n+2}/(n+1) verified for n=0…19; p = 2,3,8,30,144,840; q = 1,1,3,11,53,309.

OLD:
```
📜 Μια «όμορφη, μη τυπική» ταυτότητα του Euler
```
NEW:
```
📜 Ένα «μη απλό» συνεχές κλάσμα
```
Evidence: No source attributes this particular form to Euler: MathWorld gives only «(Wall 1948, p. 348)».

OLD:
```
αυτή η συγκεκριμένη μορφή αναφέρεται ως «μια όμορφη μη τυπική συνεχής κλασματική παράσταση για το e» (πηγή:
```
NEW:
```
πρόκειται για «ένα όμορφο μη απλό συνεχές κλάσμα» για το e (πηγή:
```
Evidence: https://mathworld.wolfram.com/eContinuedFraction.html: «A beautiful non-simple continued fraction for e … (Wall 1948, p. 348)». «Non-simple» is the technical term (numerators other than 1), not «μη τυπική».

OLD:
```
Διαφέρει από την πιο γνωστή, «απλή» συνεχή κλασματική παράσταση του Euler,
```
NEW:
```
Διαφέρει από το πιο γνωστό, «απλό» συνεχές κλάσμα του Euler,
```
Evidence: Terminology. MacTutor: Euler «gave the continued fraction expansion of e».

OLD:
```
οι αριθμητές αυξάνονται σταθερά (\(1,2,3,4,5,\ldots\)), δίνοντας μια εναλλακτική, εξίσου κομψή αναπαράσταση του ίδιου αριθμού.
```
NEW:
```
οι αριθμητές είναι \(1,1,2,3,4,\ldots\) και οι παρονομαστές \(1,2,3,4,5,\ldots\).
```
Evidence: Numerators in the formula (text and image 13_00): 1, 1, 2, 3, 4, …; not 1,2,3,4,5.

OLD:
```
Και οι δύο μορφές ανάγονται τελικά στη γενική μέθοδο του <b>Euler</b> για τη μετατροπή απειροσειρών σε συνεχή κλάσματα, μια τεχνική που ανέπτυξε συστηματικά στο έργο του <b><em>Introductio in Analysin Infinitorum</em> (1748)</b>.
```
NEW:
```
Από το απλό συνεχές κλάσμα ο <b>Euler</b> έδειξε το 1737 ότι ο \(e\) είναι άρρητος: το απλό συνεχές κλάσμα κάθε ρητού αριθμού τελειώνει, ενώ αυτό του \(e\) συνεχίζεται επ’ άπειρον.
```
Evidence: The old claim has no source (the simple expansion does not come from the series-to-fraction conversion). Wikipedia «Proof that e is irrational»: «Euler wrote the first proof of the fact that e is irrational in 1737 … Since this continued fraction is infinite and every rational number has a terminating continued fraction, e is irrational».

## 16 — cos²θ + sin²θ = 1 με τον τύπο του Euler
OLD:
```
Ο συζυγής του είναι:
```
NEW:
```
Για πραγματικό \(\theta\), ο συζυγής του είναι:
```
Evidence: For non-real θ the conjugate of e^{iθ} is not e^{−iθ}.

OLD:
```
\( e^{i\theta} \cdot e^{-i\theta} =
(\cos\theta + i\sin\theta)(\cos\theta - i\sin\theta) \)
```
NEW:
```
\( \begin{aligned} &amp;e^{i\theta} \cdot e^{-i\theta} \\ &amp;=(\cos\theta + i\sin\theta)(\cos\theta - i\sin\theta) \end{aligned} \)
```
Evidence: Layout 7d (22 px font): the line is wider than a phone. Algebra rechecked: (c+is)(c−is)=c²+s².

## 18 — Τύπος του Euler με παραγώγους
OLD:
```
alt="Euler’s Formula: A Complete Guide"
```
NEW:
```
alt="Μοναδιαίος κύκλος στο μιγαδικό επίπεδο με το σημείο e^(iφ) = cos φ + i sin φ"
```
Evidence: English alt; image 18_00 viewed.

OLD:
```
In the world of complex numbers, as we integrate trigonometric expressions, we will likely encounter the so-called Euler’s formula.
```
NEW:
```
Ο τύπος του Euler συνδέει την εκθετική συνάρτηση με το συνημίτονο και το ημίτονο. Για κάθε πραγματικό \(\varphi\) ισχύει \(e^{i\varphi}=\cos\varphi+i\sin\varphi\).
```
Evidence: English text → Greek, with the formula of the image.

OLD:
```
Named after the legendary mathematician Leonhard Euler, this powerful equation deserves a closer examination — in order for us to use it to its full potential.
```
NEW:
```
<strong>Απόδειξη με παραγώγους.</strong> Θέτουμε \(g(\varphi)=e^{-i\varphi}(\cos\varphi+i\sin\varphi)\). Τότε
```
Evidence: Greek text with a short proof (derivative; different from the Taylor proof live in 2025/05 and from the determinant of post 34).

OLD:
```
We will take a look at how Euler’s formula allows us to express complex numbers as exponentials, and explore the different ways it can be established with relative ease.
```
NEW:
```
\[\begin{aligned}g'(\varphi)={}&amp;-ie^{-i\varphi}(\cos\varphi+i\sin\varphi)\\&amp;+e^{-i\varphi}(-\sin\varphi+i\cos\varphi)=0.\end{aligned}\]
```
Evidence: sympy: d/dx[e^{−ix}(cos x+i sin x)] simplifies to 0. Mathvault, «Derivation 2: Calculus», uses the same idea with the quotient of the two functions.

OLD:
```
In addition, we will also consider its several applications such as the particular case of Euler’s identity, the exponential form of complex numbers, alternate definitions of key functions, and alternate proofs of de Moivre’s theorem and trigonometric additive identities.
```
NEW:
```
Άρα η \(g\) είναι σταθερή. Επειδή \(g(0)=1\), έχουμε \(g(\varphi)=1\) για κάθε \(\varphi\), δηλαδή \(\cos\varphi+i\sin\varphi=e^{i\varphi}\).</div><div style="text-align: justify;">Ο οδηγός του Math Vault (στα αγγλικά) δίνει τρεις αποδείξεις: με δυναμοσειρές, με παραγώγους και με πολικές συντεταγμένες. Ακολουθούν εφαρμογές, όπως η ταυτότητα του Euler, το θεώρημα του de Moivre και οι τύποι για το ημίτονο και το συνημίτονο αθροίσματος.
```
Evidence: https://mathvault.ca/euler-formula/ (200), table of contents: «Derivation 1: Power Series, Derivation 2: Calculus, Derivation 3: Polar Coordinates, Applications, Euler’s Identity, Complex Numbers in Exponential Form …»; de Moivre and additive identities from the original text.

OLD:
```
Read more »
```
NEW:
```
Euler’s Formula: A Complete Guide (Math Vault)
```
Evidence: English «Read more» → title of the target.

## 21 — Απόδειξη του Fourier ότι ο e είναι άρρητος
OLD:
```
alt="Η Ευφυής Απόδειξη του Fourier ότι ο αριθμός e είναι Άρρητος"
```
NEW:
```
alt="Μαυροπίνακας με ένα μεγάλο κόκκινο e στο κέντρο και βέλη που δείχνουν προς αυτό"
```
Evidence: Image 21_00 viewed: only a decorative e; it contains no proof (the scribbles are not formulas).

OLD:
```
>ά irrάτιο</strong>
```
NEW:
```
>άρρητος αριθμός</strong>
```
Evidence: Garbled word (Latin letters).

OLD:
```
Το <em data-end="1141" data-start="1138">e</em> προκύπτει ως η μοναδική μη τετριμμένη λύση της απλής διαφορικής εξίσωσης:
```
NEW:
```
Η συνάρτηση \(y=e^x\) ικανοποιεί την απλή διαφορική εξίσωση:
```
Evidence: The statement was false: every y=Ce^x solves y′=y, so there is no «unique non-trivial solution».

OLD:
```
Η λύση είναι:
```
NEW:
```
Όλες οι λύσεις είναι της μορφής \(y=Ce^x\). Με την αρχική συνθήκη \(y(0)=1\) μένει μόνο μία:
```
Evidence: (Ce^x)′=Ce^x for every C; y(0)=1 gives C=1.

OLD:
```
Αυτή συνδέει τα τρία σημαντικότερα μαθηματικά σύμβολα: 
```
NEW:
```
Αυτή συνδέει τρεις από τους σημαντικότερους αριθμούς των μαθηματικών: 
```
Evidence: Overstatement; they are numbers, not symbols.

OLD:
```
Ο Fourier χρησιμοποίησε την τεχνική της 
```
NEW:
```
Πρώτος απέδειξε ότι ο \(e\) είναι άρρητος ο Euler, το 1737, με συνεχή κλάσματα. Η απόδειξη του Fourier είναι πιο σύντομη και τη δημοσίευσε ο Janot de Stainville σε βιβλίο του το 1815. Χρησιμοποιεί την τεχνική της 
```
Evidence: Wikipedia «Proof that e is irrational»: «Euler wrote the first proof … in 1737»; «The most well-known proof is Joseph Fourier's proof by contradiction» with reference de Stainville, Mélanges d'Analyse Algébrique et de Géométrie, 1815, pp. 340–341.

OLD:
```
<mi>b​</mi>
```
NEW:
```
<mi>b</mi>
```
Evidence: Invisible zero-width character inside the formula.

OLD:
```
Ο Fourier πολλαπλασιάζει και χειρίζεται τους όρους της σειράς με τρόπο ώστε να προκύπτει ένας <strong data-end="2138" data-start="2085">ακέραιος αριθμός που είναι αυστηρά μεταξύ 0 και 1</strong>.
```
NEW:
```
Πολλαπλασιάζουμε με \(b!\) τη διαφορά του \(e\) από το άθροισμα των όρων μέχρι το \(n=b\):
\[x=b!\left(e-\sum_{n=0}^{b}\frac1{n!}\right).\]
Αν \(e=a/b\), τότε ο \(x\) είναι <strong>ακέραιος</strong>, γιατί
\[x=a\,(b-1)!-\sum_{n=0}^{b}\frac{b!}{n!}\]
και κάθε κλάσμα \(b!/n!\) με \(n\le b\) είναι ακέραιος. Από τη σειρά του \(e\) όμως παίρνουμε
\[x=\frac1{b+1}+\frac1{(b+1)(b+2)}+\cdots,\]
άρα \(x>0\) και
\[x\lt\frac1{b+1}+\frac1{(b+1)^2}+\cdots=\frac1b\le1.\]
Ο \(x\) θα ήταν λοιπόν ακέραιος αυστηρά μεταξύ \(0\) και \(1\).
```
Evidence: The key step was missing («χειρίζεται τους όρους με τρόπο ώστε»). Same argument as in Wikipedia «Proof that e is irrational», section Fourier's proof. Numerically b!(e−S_b) = 0.71828, 0.43656, 0.30969, 0.19382 for b=1,2,3,5, always below 1/b.

OLD:
```
<b>ά</b><strong data-end="2305" data-start="2286">ρρητος αριθμός</strong>
```
NEW:
```
<strong>άρρητος αριθμός</strong>
```
Evidence: Word split over two tags.

## 23 — Ο τύπος του Euler σε κίνηση
OLD:
```
alt="Οπτικοποίηση του τύπου του Euler: $e^{iθ} = cosθ + isinθ$"
```
NEW:
```
alt="Κίνηση του σημείου e^(iθ) στον μοναδιαίο κύκλο με τις καμπύλες του πραγματικού και του φανταστικού μέρους"
```
Evidence: Raw LaTeX in alt; GIF viewed (147 frames, sampled over the whole length).

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<p>Το σημείο \(z=e^{i\theta}\) κινείται πάνω στον μοναδιαίο κύκλο του μιγαδικού επιπέδου, καθώς η γωνία \(\theta\) μεγαλώνει από \(0\) έως \(2\pi\). Κάτω από τον κύκλο σχεδιάζονται ταυτόχρονα δύο καμπύλες:</p>
<ul>
<li>με κόκκινο το πραγματικό μέρος, \(\mathrm{Re}(z)=\cos\theta\),</li>
<li>με πράσινο το φανταστικό μέρος, \(\mathrm{Im}(z)=\sin\theta\).</li>
</ul>
<p>Αυτό ακριβώς λέει ο τύπος του Euler:</p>
<div>\[e^{i\theta}=\cos\theta+i\sin\theta.\]</div>
<p>Για παράδειγμα, για \(\theta=\frac{\pi}{3}\) (\(60^\circ\)) το σημείο είναι το \(\frac12+\frac{\sqrt3}{2}i\). Για \(\theta=\pi\) βρίσκεται στο \(-1\), και όταν συμπληρωθεί ο κύκλος επιστρέφει στο \(1\).</p>
</article>
```
Evidence: Bare picture. Checked on 12 frames: at θ=0 the red curve starts at 1 and the green at 0; at a quarter turn red is 0 and green 1; at the end red is 1, green 0; the last frames write e^{iθ}=cos(θ)+i sin(θ). sympy: e^{iπ/3} = 1/2+√3 i/2.

## 31 — Ο τύπος του Euler με πίνακες
OLD:
```
alt="Euler' s Formula as a Matrix"
```
NEW:
```
alt="Ο τύπος του Euler με πίνακα περιστροφής: e^(ix) και ο πίνακας με στοιχεία cos x, −sin x, sin x, cos x"
```
Evidence: English alt; image 31_00 viewed.

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<p>Κάθε μιγαδικός αριθμός \(a+bi\) μπορεί να παρασταθεί με έναν πίνακα \(2\times2\):</p>
<div>\[a+bi\;\longleftrightarrow\;\begin{pmatrix}a&amp;-b\\ b&amp;a\end{pmatrix}.\]</div>
<p>Η αντιστοιχία διατηρεί την πρόσθεση και τον πολλαπλασιασμό. Γι’ αυτό η εικόνα γράφει «ίσον» ανάμεσα σε αριθμό και πίνακα. Στον αριθμό \(e^{ix}=\cos x+i\sin x\) αντιστοιχεί ο πίνακας της περιστροφής κατά γωνία \(x\):</p>
<div>\[e^{ix}\;\longleftrightarrow\;\begin{pmatrix}\cos x&amp;-\sin x\\ \sin x&amp;\cos x\end{pmatrix}.\]</div>
<p>Για \(x=\pi\) παίρνουμε τον πίνακα της περιστροφής κατά \(180^\circ\), που αντιστοιχεί στο \(-1\):</p>
<div>\[e^{i\pi}=-1\;\longleftrightarrow\;\begin{pmatrix}-1&amp;0\\ 0&amp;-1\end{pmatrix}.\]</div>
<p>Ο ίδιος ο \(i\) αντιστοιχεί στην περιστροφή κατά \(90^\circ\). Δύο τέτοιες περιστροφές δίνουν \(180^\circ\), δηλαδή \(i^2=-1\).</p>
</article>
```
Evidence: Bare picture with «=» between a number and a matrix. sympy: R(a)R(b)=R(a+b), R(π)=−I, R(π/2)²=−I, exp(aJ)=R(a) for J=[[0,−1],[1,0]]. Wikipedia «Rotation matrix»: the matrix [[x,−y],[y,x]] «corresponds to multiplication on the complex number a+ib by x+iy».

## 34 — Τύπος του Euler με ορίζουσα
OLD:
```
alt="Μινιμαλιστική ιαπωνική εικονογράφηση με τον τύπο \(e^{ix}=\cos x+i\sin x\), τον μοναδιαίο κύκλο στο μιγαδικό επίπεδο και το μεμονωμένο κόκκινο κυκλικό λογότυπο."
```
NEW:
```
alt="Ο τύπος e^(ix) = cos x + i sin x δίπλα στον μοναδιαίο κύκλο, σε φόντο με ιαπωνικό τοπίο"
```
Evidence: Raw LaTeX and prompt-like text in alt; image 34_00 viewed.

OLD:
```
\[f(x)=e^{ix},\qquad u(x)=\cos x,\qquad v(x)=\sin x.\]
```
NEW:
```
\[\begin{gathered}f(x)=e^{ix},\\ u(x)=\cos x,\qquad v(x)=\sin x.\end{gathered}\]
```
Evidence: Layout 7d: measured 500 px wide in Chromium at a 390 px viewport (21 px bold font); content unchanged.

OLD:
```
\[f''=-f,\qquad u''=-u,\qquad v''=-v.\]
```
NEW:
```
\[f''=-f,\quad u''=-u,\quad v''=-v.\]
```
Evidence: Layout 7d: ran out of the coloured box at 390 px. Second derivatives rechecked: (e^{ix})″=−e^{ix}, cos″=−cos, sin″=−sin.

OLD:
```
\[\begin{vmatrix}\cos x&amp;\sin x\\-\sin x&amp;\cos x\end{vmatrix}=\cos^2x+\sin^2x=1.\]
```
NEW:
```
\[\begin{gathered}\begin{vmatrix}\cos x&amp;\sin x\\-\sin x&amp;\cos x\end{vmatrix}\\ =\cos^2x+\sin^2x=1.\end{gathered}\]
```
Evidence: Layout 7d: measured 403 px wide at a 390 px viewport.

## 36 — Μιγαδικός λογάριθμος
OLD:
```
Ένας μιγαδικός αριθμός \( z = x + iy \) γράφεται
```
NEW:
```
Ένας μη μηδενικός μιγαδικός αριθμός \( z = x + iy \) γράφεται
```
Evidence: arg(0) and log(0) are not defined (Wikipedia «Complex logarithm»: «The polar form of a nonzero complex number»).

OLD:
```
\[ z = |z|\cos\alpha + i|z|\sin\alpha = |z|(\cos\alpha + i\sin\alpha) = |z|\, e^{i\alpha} \]
```
NEW:
```
\[ \begin{aligned} z &amp;= |z|\cos\alpha + i|z|\sin\alpha \\ &amp;= |z|(\cos\alpha + i\sin\alpha) = |z|\, e^{i\alpha} \end{aligned} \]
```
Evidence: Layout 7d.

OLD:
```
\[ \ln(z) = \ln(|z|\cdot e^{i\alpha}) = \ln|z| + \ln(e^{i\alpha}) = \ln|z| + i\alpha = \ln|z| + i\,\text{arg}(z) \]
```
NEW:
```
\[ \begin{aligned} \ln(z) &amp;= \ln(|z|\cdot e^{i\alpha}) = \ln|z| + \ln(e^{i\alpha}) \\ &amp;= \ln|z| + i\alpha = \ln|z| + i\,\text{arg}(z) \end{aligned} \]
```
Evidence: Layout 7d.

OLD:
```
Έτσι, η πλήρης (πολύτιμη) μορφή του μιγαδικού λογαρίθμου είναι:
```
NEW:
```
Έτσι, η πλήρης (πλειότιμη) μορφή του μιγαδικού λογαρίθμου είναι:
```
Evidence: «πολύτιμη» means «precious»; the term for multi-valued is «πλειότιμη».

OLD:
```
\ln|z| + i(\theta + 2n\pi)
```
NEW:
```
\ln|z| + i(\alpha + 2n\pi)
```
Evidence: θ is not defined anywhere; the angle is called α in the text and in image 36_00.

OLD:
```
Σε αντίθεση με τον πραγματικό λογάριθμο, όπου κάθε αριθμός έχει μία μοναδική τιμή, ο μιγαδικός λογάριθμος αντιστοιχεί έναν μοναδικό μιγαδικό αριθμό σε άπειρες δυνατές τιμές — μία για κάθε ακέραιο \( n \).
```
NEW:
```
Κάθε θετικός αριθμός έχει έναν μόνο πραγματικό λογάριθμο. Αντίθετα, κάθε μη μηδενικός μιγαδικός έχει άπειρους μιγαδικούς λογαρίθμους, έναν για κάθε ακέραιο \( n \). Για παράδειγμα, οι λογάριθμοι του \(-1\) είναι οι \((2n+1)\pi i\), γιατί \(|-1|=1\) και \(\alpha=\pi\). Αν περιοριστούμε σε γωνίες \(-\pi\lt\alpha\le\pi\), μένει μία τιμή, η πρωτεύουσα.
```
Evidence: Wikipedia «Complex logarithm»: «Its principal value is the value that belongs to the interval (−π, π]»; the logarithms of z are «equally spaced along a vertical line». For −1: ln 1 + i(π+2nπ) = (2n+1)πi, as in the live post 2024/07 «Γιατί ln(−1) = π·i».

OLD:
```
το αποτέλεσμα είναι μια ελικοειδής επιφάνεια Riemann, που γεφυρώνει τη μιγαδική άλγεβρα με τη φυσική.
```
NEW:
```
το αποτέλεσμα είναι μια ελικοειδής επιφάνεια, η επιφάνεια Riemann του λογαρίθμου.
```
Evidence: «γεφυρώνει … με τη φυσική» has no support. Wikipedia: «view the logarithm as a function whose domain is … a Riemann surface that covers the punctured complex plane in an infinite-to-1 way».


## DUP 15 live 628609659465342921
KEEP live 628609659465342921 (https://www.eisatopon.gr/2026/05/euler-ei-1.html, answers 200) / DELETE 15 (1642777573784292539). The same proof (partial fractions of 1/(x²+1), integral from 0 to 1, complex logarithms). Post 15 is a bare English picture; the live post has every step in LaTeX, in Greek, and closes the logarithm step safely by squaring −i = e^(−iπ/2). The computation in the picture is correct with principal values. No comments.

## DUP 26 9
KEEP 9 (3112376371168967256) / DELETE 26 (8547926912976146285). Post 26 is a four-sentence teaser for Wikipedia: definition, 2,718281828459…, Napier, Bernoulli. Everything is in 9 (after the edit that adds the 1618 table of Napier's work) and in the live posts 2342590874248598045 and 6297478464775735628. It also has errors: «Επομένως, είναι άρρητος» follows from nothing, and «ο Napier ανέφερε για πρώτη φορά αυτόν τον αριθμό» is false (Wikipedia: the 1618 appendix «did not contain the constant itself»). Its picture is only a word joke, «Eul» + e^r = Σ rⁿ/n! (a correct series). No comments.

## DUP 23 27
KEEP 23 (8308664892150377543) / DELETE 27 (841638094207437939). The same animation: 27 is the uncropped GIF (720×1280, 377 frames, 2,7 MB) with the damaged heading «Euler's-Theorem Vℶsualization»; 23 is the cropped one (450×600, 147 frames, 0,9 MB) without that heading, lighter for phones. Neither had any text; 23 gets a Greek explanation. No comments.

## IMG 9: the formula in the poster is damaged: it shows (1 + 1/⁄n)ⁿ, i.e. a stray slash «/n» in the denominator, and it writes «Calculus & logorithms». Show instead: e = lim_{n→∞} (1 + 1/n)ⁿ with a clean fraction and «logarithms». The text of the post is right.
## IMG 34: wrong label. The dashed horizontal line from the point e^{ix} to the vertical axis is labelled «cos x», but the height of the point is sin x. Show instead: «sin x» on the vertical axis (or on the vertical dashed line) and «cos x» on the horizontal axis under the point. The text of the post is right.

## TITLE 0: Leonhard Euler και εκθετική συνάρτηση: Διάλεξη στο Gresham College (βίντεο, στα αγγλικά)
## TITLE 1: Γιατί η παράγωγος της eˣ είναι η ίδια η eˣ; Τι ξεχωρίζει τον αριθμό e
## TITLE 2: Τύπος του Euler και περιστροφές: Από τον μοναδιαίο κύκλο στα γλωσσικά μοντέλα (RoPE)
## TITLE 3: Μαθηματικό χριστουγεννιάτικο δέντρο από την ισότητα i = e^(iπ/2)
## TITLE 4: Κόσκινο του Euler και τύπος του Legendre: Πόσοι πρώτοι υπάρχουν μέχρι το x; (βίντεο)
## TITLE 7: Γιατί e^(iπ) = −1; Εξήγηση με θεωρία ομάδων και περιστροφές (βίντεο)
## TITLE 9: Ιστορία του αριθμού e: Από τον ανατοκισμό του Bernoulli στο σύμβολο του Euler
## TITLE 11: Προσέγγιση του e με τα ψηφία 1 έως 9: Γιατί δουλεύει το (1 + 9^(−4^(7×6)))^(3^(2^85))
## TITLE 12: Ιστορία των μιγαδικών αριθμών: Πώς οι κυβικές εξισώσεις έφεραν το √(−1) και το i
## TITLE 13: Ο αριθμός e ως συνεχές κλάσμα με αριθμητές 1, 1, 2, 3, 4, …: Απόδειξη
## TITLE 15: Απόδειξη ότι e^(iπ) = −1 με το ολοκλήρωμα της 1/(x² + 1) και λογαρίθμους
## TITLE 16: Απόδειξη της cos²θ + sin²θ = 1 με τον τύπο του Euler
## TITLE 18: Απόδειξη του τύπου του Euler με παραγώγους και ένας πλήρης οδηγός στα αγγλικά
## TITLE 21: Γιατί ο αριθμός e είναι άρρητος; Η απόδειξη του Fourier βήμα προς βήμα
## TITLE 23: Τύπος του Euler σε κίνηση: Πώς ο μοναδιαίος κύκλος δίνει τα cos θ και sin θ
## TITLE 26: Τι είναι ο αριθμός e και ποιος τον βρήκε; Σύντομη εισαγωγή
## TITLE 27: Οπτικοποίηση του τύπου του Euler: Πραγματικό και φανταστικό μέρος του e^(iθ)
## TITLE 31: Ο τύπος του Euler με πίνακες: Το e^(ix) ως πίνακας περιστροφής 2×2
## TITLE 34: Απόδειξη του τύπου του Euler με ορίζουσα Wronski, χωρίς σειρές Taylor
## TITLE 36: Μιγαδικός λογάριθμος: Γιατί κάθε αριθμός έχει άπειρους λογαρίθμους

## UNVERIFIED
- 9: «το πιθανότερο είναι … το επόμενο διαθέσιμο φωνήεν»: MacTutor offers it only as a possibility («it may have just be the next vowel after "a"»). Left, because the post already says «πιθανότερο».
- 12: the year in which Euler first wrote i for √−1 (1777, printed 1794, is often quoted) was not found in the pages fetched (Wikipedia «Imaginary unit», «Leonhard Euler», J. Miller's page of constants); the post gives no year and none was added.

## NOTES
- Cluster e^(iθ) = cos θ + i sin θ: 2 (RoPE), 7 (group theory video), 16 (identity cos²+sin²), 18 (proof with first derivative), 23 (animation), 31 (matrices), 34 (determinant, second-order equation), 36 (logarithm) have different content and stay. Live and also different: 3816028524053753883 (Taylor), 4806682481429442213 (values on the circle), 8952385758633551504 (motion, video).
- Cluster number e: 1 (derivative), 9 (history), 11 (digits 1–9), 13 (continued fraction), 21 (irrationality) stay; #6 is group A's. The live 6297478464775735628 (2026/02, from interest to exponential processes) overlaps with 9 only in the Bernoulli paragraph.
- 11 and live 3177918065714573132 (pandigital approximations of π and e) share the formula; the live post only states it, 11 explains why it works. Both stay. Its digit count, 18.457.734.525.360.901.453.873.570, agrees with MathWorld and with my computation (error 10^(−18457734525360901453873569,695)).
- 12 and live 7821688414151639770 (cubics, general theory after Ward) share the example x³ = 15x + 4 only as background; both stay.
- 13: live 2342590874248598045 lists a continued fraction among four ways to e, without this proof.
- 2: decorative detail at the bottom left of the picture: the point e^{iθ} floats above the plane instead of lying on the circle. The two main diagrams are right.
- 31: the picture writes «=» between a number and a matrix; the added text explains that it is a correspondence.
- 34: mathematics rechecked, nothing to correct in the text (det = 0 because row 3 = −row 1; Wronskian of cos, sin = 1; A = 1, B = i).
- Links: 3blue1brown.com and mathvault.ca answer 200, the three YouTube videos are alive (oembed). gresham.ac.uk 403 and el.wikipedia.org 429 are bot blocks (not used as links in the kept posts).
- Emoji in inner headings were left, except where a heading was edited anyway.

## DESC
- 0: Διάλεξη του Raymond Flood στο Gresham College για τον Euler και τον τύπο που συνδέει την εκθετική συνάρτηση με το ημίτονο και το συνημίτονο.
- 1: Η παράγωγος του 2ᵗ είναι ανάλογη με το 2ᵗ και ο e είναι η βάση όπου ο λόγος γίνεται 1. Με σύνδεσμο στο μάθημα του 3Blue1Brown.
- 2: Ο πολλαπλασιασμός με e^(iθ) είναι περιστροφή. Πώς αυτό γεννά τα ημιτονοειδή κύματα και πού χρησιμοποιείται στα γλωσσικά μοντέλα.
- 3: Ένα δέντρο που φτιάχνεται όταν στην ισότητα i = e^(iπ/2) αντικαθιστούμε ξανά και ξανά το i του εκθέτη με το ίσο του.
- 4: Ο τύπος του Legendre μετρά τους πρώτους μέχρι το x. Παράδειγμα για x = 30 και βίντεο όπου προκύπτει από το κόσκινο του Euler.
- 7: Μετατοπίσεις, τεντώματα και περιστροφές του επιπέδου εξηγούν διαισθητικά γιατί e^(iπ) = −1. Με βίντεο του 3Blue1Brown στα αγγλικά.
- 9: Ο Bernoulli συνάντησε τον e το 1683 μελετώντας τον ανατοκισμό και ο Euler του έδωσε το σύμβολό του. Η ιστορία μέχρι την απόδειξη του Hermite.
- 11: Μια παράσταση που χρησιμοποιεί κάθε ψηφίο από το 1 έως το 9 μία φορά πλησιάζει πολύ τον e. Βλέπουμε ποιο γνωστό όριο κρύβεται μέσα της.
- 12: Από τον Cardano το 1545 και τον Bombelli το 1572 μέχρι το σύμβολο i του Euler, με το παράδειγμα της εξίσωσης x³ = 15x + 4.
- 13: Ένα συνεχές κλάσμα με αριθμητές 1, 1, 2, 3, 4, … ισούται με τον e. Η απόδειξη χρησιμοποιεί τις μεταθέσεις χωρίς σταθερό σημείο.
- 15: Η ανάλυση του 1/(x² + 1) σε απλά μιγαδικά κλάσματα και ένα ολοκλήρωμα από 0 έως 1 οδηγούν στην ισότητα e^(iπ) = −1.
- 16: Πολλαπλασιάζουμε τον e^(iθ) με τον συζυγή του και παίρνουμε τη γνωστή τριγωνομετρική ταυτότητα cos²θ + sin²θ = 1.
- 18: Μια σύντομη απόδειξη του τύπου του Euler: μια συνάρτηση με παράγωγο μηδέν είναι σταθερή. Και σύνδεσμος στον οδηγό του Math Vault.
- 21: Αν ο e ήταν κλάσμα a/b, θα υπήρχε ακέραιος ανάμεσα στο 0 και στο 1. Η απόδειξη του Fourier με όλα τα βήματα.
- 23: Ένα σημείο γυρίζει στον μοναδιαίο κύκλο και οι συντεταγμένες του σχεδιάζουν τις καμπύλες του συνημιτόνου και του ημιτόνου.
- 26: Σύντομη εισαγωγή στον αριθμό e ≈ 2,71828, τη βάση των φυσικών λογαρίθμων, με αναφορά στους Napier και Bernoulli.
- 27: Κινούμενη εικόνα όπου το πραγματικό και το φανταστικό μέρος του e^(iθ) σχεδιάζονται ως καμπύλες καθώς αλλάζει η γωνία.
- 31: Ο μιγαδικός αριθμός e^(ix) αντιστοιχεί στον πίνακα περιστροφής κατά γωνία x. Για x = π προκύπτει ο πίνακας που αντιστοιχεί στο −1.
- 34: Οι e^(ix), cos x και sin x είναι λύσεις της y″ + y = 0. Από εκεί προκύπτει ο τύπος του Euler χωρίς ανάπτυγμα Taylor.
- 36: Από την πολική μορφή προκύπτει ο λογάριθμος ενός μιγαδικού αριθμού. Επειδή η γωνία δεν είναι μοναδική, υπάρχουν άπειρες τιμές.
