# pd2 group A: posts 0–16


## 0 — Ψεύτικη απόδειξη ότι 1 δολάριο = 1 σεντ: Πού βρίσκεται το λάθος με τις μονάδες;
OLD:
```
<h1 style="font-family: &quot;STIX Two Text&quot;, serif;"><div class="separator"
```
NEW:
```
<div class="separator"
```
Evidence: Markup: the picture block (separator) stood inside the h1; the heading is reopened after it.

OLD:
```
</a></div>
Η Ψεύτικη Απόδειξη ότι 1 Δολάριο = 1 Σεντ 💵
```
NEW:
```
</a></div>
<h1 style="font-family: &quot;STIX Two Text&quot;, serif;">
Η ψεύτικη απόδειξη ότι 1 δολάριο = 1 σεντ
```
Evidence: Second half of the same repair.

OLD:
```
Μπορεί τα μαθηματικά να κάνουν λάθη;
```
NEW:
```
Μπορούν τα μαθηματικά να κάνουν λάθη;
```
Evidence: Grammar: neuter plural subject after personal «μπορώ».

OLD:
```
Το πρόβλημα βρίσκεται στο βήμα:
</p>
```
NEW:
```
Το πρόβλημα βρίσκεται στο πρώτο βήμα και, για τον ίδιο λόγο, στο προτελευταίο:
</p>
```
Evidence: The post blamed the only correct step. 10¢ = $0.10, so (10¢)² = ($0.10)² is true. The false steps are 100¢ = (10¢)² (= 100¢²) and ($0.10)² = $0.01 (it is 0.01 $²). Check: 1 $ = 100 ¢, so 0.01 $² = 0.01·100² ¢² = 100 ¢². The image says the same («¢² is not cents»).

OLD:
```
\[
(10¢)^2=(\$0.10)^2
\]
```
NEW:
```
\[
\begin{aligned}
100¢&=(10¢)^2\\
(\$0.10)^2&=\$0.01
\end{aligned}
\]
```
Evidence: Same.

OLD:
```
Η αλλαγή από σεντ σε δολάρια δεν είναι απλώς αλλαγή αριθμού.
Είναι αλλαγή <strong>μονάδας μέτρησης</strong>.
```
NEW:
```
Και στις δύο ισότητες το ένα μέλος μετριέται σε χρήματα και το άλλο σε <strong>τετράγωνα</strong> χρημάτων.
Αντίθετα, το ενδιάμεσο βήμα είναι σωστό, γιατί 10¢ είναι πράγματι 0,10 δολάρια.
```
Evidence: Same. No dollar signs in the new text, because $…$ may be read as a math delimiter.

OLD:
```
\[
10m
\]
```
NEW:
```
\[
10\,\text{m}
\]
```
Evidence: Unit symbols upright.

OLD:
```
\[
(10m)^2=100m^2
\]
```
NEW:
```
\[
(10\,\text{m})^2=100\,\text{m}^2
\]
```
Evidence: Same.

OLD:
```
\[
100m^2=100m
\]
```
NEW:
```
\[
100\,\text{m}^2=100\,\text{m}
\]
```
Evidence: Same.

OLD:
```
ιδέες που αλλάζουν τον τρόπο που σκεφτόμαστε.</p>
```
NEW:
```
ιδέες που αλλάζουν τον τρόπο που σκεφτόμαστε.</p></div>
```
Evidence: The outer div was never closed (HTMLParser balance check).


## 1 — Γιατί δεν υπάρχουν γίγαντες: Ο νόμος τετραγώνου-κύβου και το Κέρας του Γαβριήλ
OLD:
```
Η απάντηση δεν έχει καμία σχέση με βιολογία — είναι καθαρά γεωμετρική.
```
NEW:
```
Η βασική απάντηση είναι γεωμετρική.
```
Evidence: Overstated: the argument uses the strength of bones, not geometry alone. https://en.wikipedia.org/wiki/Square–cube_law

OLD:
```
η <strong>επιφάνεια</strong> του
(και άρα η αντοχή των οστών σε διατομή) μεγαλώνει κατά \(k^2\), ενώ ο <strong>όγκος</strong> του
(και άρα το βάρος) μεγαλώνει κατά \(k^3\).
```
NEW:
```
κάθε <strong>εμβαδόν</strong> του
(άρα και η διατομή των οστών, από την οποία εξαρτάται η αντοχή τους) πολλαπλασιάζεται επί \(k^2\), ενώ ο <strong>όγκος</strong> του
(άρα και το βάρος) πολλαπλασιάζεται επί \(k^3\).
```
Evidence: Bone strength follows the cross-section, not the body surface; «μεγαλώνει κατά k²» would mean an addition.

OLD:
```
ένα βαθύ έλλειμμα αντοχής που θα τον έκανε να καταρρεύσει κάτω από το ίδιο του το
βάρος.
```
NEW:
```
η καταπόνηση των οστών του θα διπλασιαζόταν. Για τριπλάσιο ύψος το βάρος γίνεται
27 φορές μεγαλύτερο και η αντοχή μόνο 9 φορές, άρα η καταπόνηση τριπλασιάζεται.
```
Evidence: 2³/2² = 2, 3³ = 27, 3² = 9, 27/9 = 3. That a giant of double height would certainly collapse is not supported by the ratio 2; and the opening question asks about triple height, which was never computed.

OLD:
```
γνωστός ήδη από τον Γαλιλαίο,
```
NEW:
```
διατυπωμένος ήδη από τον Γαλιλαίο το 1638,
```
Evidence: Wikipedia, Square–cube law: «It was first described in 1638 by Galileo Galilei in his Two New Sciences».

OLD:
```
γιατί ένας μυρμηγκο-γίγαντας στο μέγεθος ανθρώπου δεν θα μπορούσε ποτέ να σταθεί όρθιος, πόσο
μάλλον να περπατήσει.
```
NEW:
```
γιατί ένα μυρμήγκι στο μέγεθος ανθρώπου, με τις ίδιες αναλογίες, δεν θα μπορούσε να σηκώσει
το βάρος του.
```
Evidence: Wording («μυρμηγκο-γίγαντας»).

OLD:
```
αλλά ποτέ δεν θα μπορούσες να βάψεις την
(άπειρη) εξωτερική του επιφάνεια, όσο μπογιά κι αν είχες.
```
NEW:
```
αλλά δεν φτάνει καμία πεπερασμένη ποσότητα για να βάψεις την
(άπειρη) επιφάνειά του με στρώμα σταθερού πάχους.
```
Evidence: The claim is true only for a coat of constant thickness: area ∞ × thickness t>0 = ∞. With a coat that thins out as the horn narrows a finite amount suffices (thickness c/x: volume ~ 2πc∫x⁻² dx = 2πc). sympy: ∫₁^∞ π/x² dx = π and 2π∫₁^∞ dx/x = ∞.

OLD:
```
Στην πράξη, γεμίζοντας το κέρας με
μπογιά, «βάφεις» αυτόματα και το εσωτερικό του — μια νύξη ότι η ιδεατή, μαθηματική έννοια του
«εμβαδού μιας επιφάνειας» και η φυσική έννοια του «να βάφεις κάτι» δεν είναι πάντα το ίδιο
πράγμα.
```
NEW:
```
Κι όμως, γεμίζοντας το κέρας με
μπογιά, «βάφεις» και το εσωτερικό του. Η εξήγηση: εκεί το στρώμα γίνεται όλο και λεπτότερο όσο
στενεύει το κέρας, οπότε ο συνολικός όγκος της μπογιάς μένει πεπερασμένος.
```
Evidence: Resolution was only hinted at. The layer inside the horn cannot be thicker than the radius 1/x, which tends to 0 (same computation).

OLD:
```
A = 2\pi\int_1^{\infty} \frac{1}{x}\sqrt{1+\left(\frac{dy}{dx}\right)^2}\,dx = \infty
```
NEW:
```
\begin{aligned}
A &= 2\pi\int_1^{\infty} \frac{1}{x}\sqrt{1+\left(\frac{dy}{dx}\right)^2}\,dx\\
&= \infty
\end{aligned}
```
Evidence: Layout: rendered with MathJax the one-line formula overflows a 390 px screen. The formula itself is right.


## 2 — Το παράδοξο του Ernst: Πώς τα εισαγωγικά «αποδεικνύουν» ότι 0 = 1
OLD:
```
Το πρόβλημα προκύπτει όταν κατασκευάζουμε μια έκφραση η οποία μπορεί να «διαβαστεί» με δύο
εντελώς διαφορετικούς, αλλά εξίσου έγκυρους, τρόπους — μία φορά ως απλή <strong>παράθεση</strong>
μιας ήδη υπάρχουσας ακολουθίας συμβόλων, και μία φορά ως <strong>κυριολεκτική εντολή</strong> που
περιγράφει μια πράξη προσάρτησης πάνω σε άλλα, ήδη παρατεθειμένα σύμβολα.
</p>
```
NEW:
```
Θεωρούμε την έκφραση μ (το «appended to» σημαίνει «προσαρτημένο στο»):
</p>
<p style="text-align: center;"><code>'b' appended to 'a'</code></p>
<p>
Η μ διαβάζεται με δύο τρόπους:
</p>
<ul>
<li>Ως <strong>παράθεση</strong>: αν βγάλουμε το πρώτο και το τελευταίο εισαγωγικό, μένει η ακολουθία κ, δηλαδή <code>b' appended to 'a</code>. Άρα η μ δηλώνει την κ.</li>
<li>Ως <strong>περιγραφή πράξης</strong>: το «b» προσαρτημένο στο «a» δίνει την ακολουθία λ, δηλαδή <code>ab</code>. Άρα η μ δηλώνει τη λ.</li>
</ul>
```
Evidence: The post announced the trick but never showed the string. https://www.futilitycloset.com/2026/07/20/ernsts-paradox/ : «consider the nonsense string κ: b' appended to 'a … λ: ab … μ: 'b' appended to 'a' … μ is the quotation of κ, so the denotation of μ is κ … 'b' appended to 'a' is 'ab', and the denotation of μ is λ».

OLD:
```
Ανάλογα με το ποια ανάγνωση επιλέξεις, η ίδια ακριβώς ακολουθία χαρακτήρων φαίνεται να «δηλώνει»
δύο διαφορετικές, μη ταυτόσημες εκφράσεις — μία που ξεκινά με το γράμμα «a» και μία που ξεκινά με
το γράμμα «b». Ορίζοντας μια συνάρτηση που μετράει πόσα γράμματα του αλφαβήτου προηγούνται
αλφαβητικά του πρώτου γράμματος μιας έκφρασης, καταλήγουμε στο παράδοξο συμπέρασμα ότι
<strong>0 = 1</strong>.
```
NEW:
```
Έστω τώρα Ν(α) το πλήθος των γραμμάτων του αγγλικού αλφαβήτου που προηγούνται του πρώτου γράμματος
της έκφρασης α. Η λ αρχίζει από «a», άρα Ν(λ) = 0. Η κ αρχίζει από «b», άρα Ν(κ) = 1. Αφού και οι δύο
είναι «η δήλωση της μ», παίρνουμε 0 = Ν(λ) = Ν(κ) = 1, δηλαδή <strong>0 = 1</strong>.
```
Evidence: Same source: «Let N(α) stand for the number of letters of the English alphabet that alphabetically precede the first letter of expression α. Then N(κ) = 1 … and N(λ) = 0 … 0 = N(λ) = N(the denotation of μ) = N(κ) = 1».

OLD:
```
Ο ίδιος ο Boolos έγραψε: «Τι πήγε στραβά; Προφανώς, οι δύο μη ταυτόσημες εκφράσεις δεν μπορούν και
οι δύο να είναι η δήλωση της ίδιας ακολουθίας — άρα, πώς καταλήξαμε να τις θεωρούμε ταυτόσημες;»
Όταν ο Boolos έστειλε το πρόβλημα στον φιλόσοφο <strong>Willard Van Orman Quine</strong> στο
Harvard, εκείνος απάντησε ότι, ακόμη κι αφού σταμάτησε να γελάει, δεν μπόρεσε να βρει τρόπο να το
αντιμετωπίσει.

```
NEW:
```
Ο Boolos έγραψε: «Τι πήγε στραβά; Προφανώς, οι μη ταυτόσημες κ και λ δεν μπορούν να είναι και οι δύο η
δήλωση της μ, και αν δεν είναι, η απόδειξή μας ότι 0 = 1 αποτυγχάνει. Πώς συμπεράναμε ότι ταυτίζονται;»
Όταν έστειλε το πρόβλημα στον φιλόσοφο <strong>Willard Van Orman Quine</strong> στο
Harvard, εκείνος απάντησε ότι χάρηκε πολύ με το παράδοξο, αλλά δεν μπορεί να τα βγάλει πέρα μαζί του,
ακόμη και αφού σταμάτησε να γελάει.

```
Evidence: Quotation completed from the source: «Obviously, the non-identical κ and λ cannot both be the denotation of μ, and unless they are, our demonstration that 0 = 1 fails. How did we conclude that they are identical?»; Quine: «I am delighted with it. But I find I am unable to cope with it, even when I have stopped laughing.»

OLD:
```
<a href="https://archive.org/details/logic-logic-and-logic-george-boolos/page/391/mode/2up" style="color: #7c2d92;"><em>Logic, Logic, and Logic</em></a>
```
NEW:
```
<em>Logic, Logic, and Logic</em>
```
Evidence: Dead link: https://archive.org/details/logic-logic-and-logic-george-boolos returns 404 («Internet Archive: Error»), with and without the page suffix. Book title and year are confirmed by the Futility Closet page.


## 3 — Παράδοξο του Parrondo με τρία νομίσματα: Γιατί η εναλλαγή BBAA δίνει κέρδος;
OLD:
```
Αν το κεφάλαιο γίνει αρνητικό, ο παίκτης χάνει. Σαφώς, κάθε παίκτης θα χάσει το Παιχνίδι Α σε
μακροπρόθεσμο ορίζοντα — η ελαφρώς αρνητική μεροληψία εγγυάται αυτό.
```
NEW:
```
Το κεφάλαιο μπορεί να γίνει και αρνητικό (ο παίκτης χρωστά). Σε κάθε ρίψη η αναμενόμενη μεταβολή είναι
0,495 − 0,505 = −0,01 ευρώ, άρα μακροπρόθεσμα το Παιχνίδι Α οδηγεί σε απώλεια.
```
Evidence: Contradiction inside the post: Game B lists the capitals −9, −6, −3 and lets it fall to −1 while the game goes on. Rules in https://en.wikipedia.org/wiki/Parrondo's_paradox have no ruin barrier.

OLD:
```
Αν προσομοιώσουμε το Παιχνίδι Β σε υπολογιστή για 1.000.000 ρίψεις (είτε με το καλό είτε με το
κακό νόμισμα), το συνολικό ποσοστό ΚΟΡΩΝΑ βγαίνει περίπου <strong>49,4%</strong>. Δηλαδή, κατά
```
NEW:
```
Μακροπρόθεσμα ο παίκτης ρίχνει το «κακό» νόμισμα περίπου στο 38,4% των ρίψεων και το «καλό» στο 61,6%,
οπότε το συνολικό ποσοστό ΚΟΡΩΝΑ είναι περίπου <strong>49,6%</strong>. Δηλαδή, κατά
```
Evidence: Stationary distribution of the mod-3 chain (pd2A_c.py, exact fractions): π = (0.38361, 0.15428, 0.46211), P(heads) = 0.49565, drift −0.0086953 per toss. Wikipedia: «probability of using coin 2 is 0.3836, and that of using coin 3 is 0.6164». The old 49.4% is off by about three standard deviations for 10⁶ tosses.

OLD:
```
δείχνουν ότι το συνδυασμένο
κεφάλαιο τείνει να <strong>αυξάνεται</strong> με την πάροδο του χρόνου, παρότι κάθε παιχνίδι
ξεχωριστά οδηγεί σε βέβαιη απώλεια.
</p>
```
NEW:
```
δείχνουν ότι σε πολλούς συνδυασμούς το
κεφάλαιο τείνει να <strong>αυξάνεται</strong> με την πάροδο του χρόνου, παρότι κάθε παιχνίδι
ξεχωριστά οδηγεί σε απώλεια.
</p>
<p>
Ο ακριβής υπολογισμός δίνει μέση μεταβολή ανά ρίψη περίπου +0,0157 ευρώ όταν το παιχνίδι διαλέγεται με δίκαιο νόμισμα,
+0,0147 για τη σειρά BBAA και +0,0201 για την AAABB. Δεν κερδίζει όμως κάθε εναλλαγή: η σειρά ABAB… δίνει
περίπου −0,0067 ευρώ ανά ρίψη.
</p>
```
Evidence: pd2A_c.py: random mix 0.0157042, BBAA 0.0146505, AAABB 0.0201391, AB −0.0067376. Wikipedia: «Not all alternating sequences of A and B result in winning games. For example, one game of A followed by one game of B (ABABAB...) is a losing game».


## 4 — Δύο φάκελοι, ο ένας με διπλάσια χρήματα: Βρήκατε 500 ευρώ, συμφέρει η ανταλλαγή;
OLD:
```
αλλά δεν μας λέει ποιος είναι ο σωστός.
```
NEW:
```
αλλά δεν μας λέει ποιος έχει τα περισσότερα.
```
Evidence: Wording: there is no «correct» envelope.

OLD:
```
Πώς επιλύεται λοιπόν αυτό το παράδοξο; Μερικοί λένε ότι το έχουν λύσει, ενώ άλλοι λένε ότι
παραμένει ανοιχτό. Με άλλα λόγια — ένα πραγματικό παράδοξο! Το αφήνουμε στο χέρι των αναγνωστών
να το επιλύσουν.
</p>
```
NEW:
```
Πού βρίσκεται λοιπόν το λάθος; Μια συνηθισμένη απάντηση έχει δύο μέρη.
</p>
<p>
<strong>1. Πριν ανοίξουμε.</strong> Αν τα ποσά είναι \(x\) και \(2x\), με την ανταλλαγή κερδίζουμε \(x\) ή χάνουμε \(x\)
με πιθανότητα \(1/2\) το καθένα. Το μέσο κέρδος είναι \(0\). Στον τύπο \(5N/4\) το \(N\) συμβολίζει δύο διαφορετικά ποσά:
το μικρό στη μία περίπτωση και το μεγάλο στην άλλη.
</p>
<p>
<strong>2. Αφού δούμε 500 ευρώ.</strong> Δεν ξέρουμε ότι τα 250 και τα 1.000 έχουν πιθανότητα \(1/2\) το καθένα. Αυτό εξαρτάται
από το πώς διάλεξε τα ποσά ο θείος, και δεν υπάρχει κατανομή πιθανοτήτων που να δίνει \(1/2\) για κάθε ποσό \(N\).
Αν, για παράδειγμα, ο θείος δεν βάζει ποτέ πάνω από 600 ευρώ σε φάκελο, με 500 στο χέρι η ανταλλαγή σίγουρα μας ζημιώνει.
</p>
<p>
Η συζήτηση συνεχίζεται για παραλλαγές στις οποίες το αναμενόμενο ποσό είναι άπειρο.
</p>
```
Evidence: The post stopped at the teaser. https://en.wikipedia.org/wiki/Two_envelopes_problem : «The switching argument is not valid as stated because the symbol A is used inconsistently»; «there is no proper prior distribution such that, given what is in the first envelope A, the other envelope is always equally likely to be larger or smaller»; for the special priors «the expected sum in both envelopes is infinite. There is no gain, on average, in swapping». Average gain ½·x − ½·x = 0. Other numbers recomputed: 29.80, −10.20, 625, 5N/4 correct.


## 5 — Ο Αχιλλέας και η χελώνα: Σε πόσα δευτερόλεπτα τη φτάνει με προβάδισμα 100 m;
OLD:
```
  10 + 1 + 0.1 + 0.01 + ...

```
NEW:
```
  \(10+1+0{,}1+0{,}01+\cdots\) δευτερόλεπτα

```
Evidence: Formula in LaTeX, decimal comma, unit. 100/10 = 10 s, the tortoise is then 10 m ahead: 1 s, and so on.

OLD:
```
  S = a / (1 - r) <br /><br />
  S = 10 / (1 - 0.1) = 11.11 sec

```
NEW:
```
  Πρώτος όρος \(a=10\), λόγος \(r=0{,}1\):
  \[
  \begin{aligned}
  S&=\frac{a}{1-r}=\frac{10}{1-0{,}1}\\
  &=\frac{100}{9}\approx 11{,}11\ \text{s}
  \end{aligned}
  \]

```
Evidence: mpmath: 10/(1−1/10) = 11.1111111111111 = 100/9; it is not exactly 11.11. Same from relative speed: 100/(10−1).

OLD:
```
σε 11.11 δευτερόλεπτα.
```
NEW:
```
σε περίπου 11,11 δευτερόλεπτα (ακριβώς 100/9).
```
Evidence: Same.

OLD:
```
  S = Σ arⁿ = a / (1 - r), όπου |r| &lt; 1

```
NEW:
```
  \[S=\sum_{n=0}^{\infty} ar^n=\frac{a}{1-r},\qquad |r|\lt 1\]

```
Evidence: The starting index was missing: with n from 1 the sum would be ar/(1−r).

OLD:
```
Ο Ζήνων δεν διέθετε τα μαθηματικά εργαλεία της εποχής μας.
  Η λύση ήρθε με τον λογισμό και την έννοια του ορίου.
```
NEW:
```
Ο Ζήνων δεν διέθετε τα μαθηματικά εργαλεία της εποχής μας.
  Η συνηθισμένη μαθηματική απάντηση στηρίζεται στον λογισμό και στην έννοια του ορίου. Ορισμένοι φιλόσοφοι θεωρούν ότι δεν εξαντλεί το ζήτημα.
```
Evidence: https://en.wikipedia.org/wiki/Zeno's_paradoxes «Some philosophers, however, say that Zeno's paradoxes … remain relevant metaphysical problems».


## 6 — Το στοίχημα του ενός δολαρίου: Γιατί δεν τελειώνει ποτέ για τον Bob και τη Sue;
OLD:
```
Το παράδοξο αυτό δείχνει πώς μια φαινομενικά απλή πρόταση μπορεί να δημιουργήσει έναν <b>ατέρμονα λογικό κύκλο</b>.
```
NEW:
```
Το παράδοξο αυτό δείχνει πώς μια φαινομενικά απλή πρόταση μπορεί να δημιουργήσει έναν <b>ατέρμονα λογικό κύκλο</b>. Όλα κρέμονται από τις λέξεις «για να το κρατήσω»: αν ο Bob πληρώσει το χαμένο στοίχημα με το ίδιο δολάριο, τότε δεν το κράτησε, άρα το στοίχημα το κέρδισε.
```
Evidence: Resolution of why the outcome flips, a logical consequence of the bet itself. Text of the bet confirmed at https://www.futilitycloset.com/?s=%22Alphabet+Avenue%22+dollar («Circulation»): «I’ll bet you a dollar you won’t give me a dollar to keep».


## 7 — Παράδοξο του Tullock: Γιατί ξοδεύονται τόσο λίγα χρήματα για πολιτική επιρροή;
OLD:
```
</ul><hr data-end="1802" data-start="1799" /><h3 data-end="1827" data-section-id="6q0nkf" data-start="1804">Γιατί έχει σημασία;
```
NEW:
```
</ul><p>Ο οικονομολόγος Luigi Zingales έθεσε το ερώτημα ως εξής: «Γιατί υπάρχουν τόσο λίγα χρήματα στην πολιτική;». Στις εξηγήσεις που αναφέρει είναι ότι οι ψηφοφόροι μπορεί να τιμωρήσουν πολιτικούς που παίρνουν μεγάλα ποσά, ότι ο ανταγωνισμός ανάμεσα σε πολιτικούς ρίχνει την «τιμή» μιας εύνοιας, και ότι οι δύο πλευρές δεν εμπιστεύονται η μία την άλλη, αφού μια τέτοια συμφωνία δεν μπορεί να επιβληθεί νομικά.</p><hr data-end="1802" data-start="1799" /><h3 data-end="1827" data-section-id="6q0nkf" data-start="1804">Γιατί έχει σημασία;
```
Evidence: https://en.wikipedia.org/wiki/Rent-seeking#Tullock_paradox : «Luigi Zingales frames it by asking, "Why is there so little money in politics?"»; explanations: «Voters may punish politicians who take large bribes … Competition between different politicians … Lack of trust between the rent-seekers and the politicians … unavailability of … legal recourse». The sourced explanations were missing. 1980 and the name are confirmed there (Tullock, «Efficient rent-seeking», 1980).


## 8 — Μάχη του Gettysburg: Γιατί βρέθηκαν τόσα γεμάτα όπλα στο πεδίο της μάχης;
OLD:
```
αναφέρθηκε ότι από περίπου 27.000 όπλα που συλλέχθηκαν στο πεδίο της μάχης, τουλάχιστον 24.000 ήταν γεμάτα, ενώ πολλά περιείχαν περισσότερες από μία γομώσεις.
```
NEW:
```
τον Ιούλιο του 1863, αναφέρθηκε ότι από τα 27.574 όπλα που συλλέχθηκαν στο πεδίο της μάχης, τουλάχιστον 24.000 ήταν γεμάτα. Περίπου τα μισά από αυτά είχαν δύο γομώσεις, το ένα τέταρτο από τρεις έως δέκα, και σε ένα βρέθηκαν 23. Ορισμένοι ιστορικοί θεωρούν τον αριθμό 24.000 υπερβολικό.
```
Evidence: https://civilwarnews.com/issues/2017/january/provenance-of-loaded-muskets-recovered-from-gettysburg/ : Master Armorer J. Dudley, report of 4 Jan 1864 (RG156): «Of the number received (27,574), at least 24,000 of them were loaded. About one half contained two loads each, one forth contained from three to ten loads each and the rest had only one load … Twenty-three loads were». https://historicalpublicationsllc.com/civil-war-news-archives/articles/2016/craig-barry-2016-04/ : «Paddy Griffith … is dismissive of those figures as quite likely exaggerated».

OLD:
```
<b>Battle of Gettysburg</b>
```
NEW:
```
<b>μάχη του Gettysburg</b>
```
Evidence: English left in the Greek sentence.

OLD:
```
ο οποίος υποστήριξε ότι ένα σημαντικό ποσοστό στρατιωτών αποφεύγει συνειδητά να σκοτώσει, ακόμη και σε συνθήκες μάχης.
```
NEW:
```
ο οποίος στο βιβλίο του «On Killing» υποστήριξε ότι οι περισσότεροι άνθρωποι έχουν βαθιά, έμφυτη απροθυμία να σκοτώσουν, ακόμη και σε συνθήκες μάχης.
```
Evidence: https://en.wikipedia.org/wiki/On_Killing : «Grossman's theory … is that most of the population deeply resists killing another human»; «innate resistance to killing». The text said «συνειδητά».

OLD:
```
Σήμερα, η επικρατούσα άποψη είναι ότι το φαινόμενο των πολλαπλών γομώσεων δεν αποτελεί απόδειξη «απροθυμίας να σκοτώσουν», αλλά ένδειξη του χάους και των δυσκολιών που επικρατούσαν στο πεδίο της μάχης.
```
NEW:
```
Για τους επικριτές του Grossman, λοιπόν, οι πολλαπλές γομώσεις δεν αποδεικνύουν «απροθυμία να σκοτώσουν». Μπορεί να δείχνουν απλώς το χάος και τις δυσκολίες που επικρατούσαν στο πεδίο της μάχης.
```
Evidence: «Επικρατούσα άποψη» not supported by any source found. The criticism is (R. Engen, Canadian Military Journal, quoted in https://en.wikipedia.org/wiki/On_Killing: «the bulwark of his historical evidence … can be verifiably disproven»).

OLD:
```
αμφισβητείται έντονα από σύγχρονους ιστορικούς.
```
NEW:
```
αμφισβητείται από σύγχρονους ιστορικούς.
```
Evidence: Softened to what the source supports.


## 9 — Μετρήστε τα γράμματα μιας λέξης: Γιατί στα αγγλικά φτάνουμε πάντα στο 4 (four);
OLD:
```
<title>Ο Μαύρος Τρύπα Αριθμός 4 | Το Γλωσσικό Μαθηματικό Παράδοξο</title>
```
NEW:
```

```
Evidence: Page-head tag pasted into the body of the post (junk; also a gender error «Ο Μαύρος Τρύπα»).

OLD:
```
<meta content="Γιατί ο αριθμός 4 λέγεται “black hole number”; Ένα απλό παιχνίδι με λέξεις που καταλήγει πάντα στο 4!" name="description"></meta>
```
NEW:
```

```
Evidence: Page-head tag pasted into the body of the post (junk).

OLD:
```
<meta content="black hole number, αριθμός 4, μαθηματικό παράδοξο, λογικό παιχνίδι, μαθηματικό κουίζ, EisatoponAI" name="keywords"></meta>
```
NEW:
```

```
Evidence: Page-head tag pasted into the body of the post (junk).

OLD:
```
<meta content="EisatoponAI" name="author"></meta>
```
NEW:
```

```
Evidence: Page-head tag pasted into the body of the post (junk).

OLD:
```
<meta content="index, follow" name="robots"></meta>
```
NEW:
```

```
Evidence: Page-head tag pasted into the body of the post (junk).

OLD:
```
<meta content="Ο Αριθμός 4: Η Μαθηματική Μαύρη Τρύπα" property="og:title"></meta>
```
NEW:
```

```
Evidence: Page-head tag pasted into the body of the post (junk).

OLD:
```
<meta content="Δοκίμασε αυτό το γλωσσικό παιχνίδι και δες γιατί όλα καταλήγουν στο 4." property="og:description"></meta>
```
NEW:
```

```
Evidence: Page-head tag pasted into the body of the post (junk).

OLD:
```
<meta content="article" property="og:type"></meta>
```
NEW:
```

```
Evidence: Page-head tag pasted into the body of the post (junk).

OLD:
```
<meta content="el_GR" property="og:locale"></meta>
```
NEW:
```

```
Evidence: Page-head tag pasted into the body of the post (junk).

OLD:
```
ό,τι κι αν ξεκινήσεις… τελικά καταλήγει σε αυτόν.
```
NEW:
```
από όποια λέξη κι αν ξεκινήσεις, στα αγγλικά… τελικά καταλήγεις σε αυτόν.
```
Evidence: Works for English number words only (Greek: see below).

OLD:
```
Γράψε τον αριθμό αυτόν με λέξεις.
```
NEW:
```
Γράψε τον αριθμό αυτόν με λέξεις, στα αγγλικά.
```
Evidence: Same.

OLD:
```
Επειδή το <strong data-end="575" data-start="567">four</strong> έχει 4 γράμματα.&nbsp;Άρα μόλις φτάσεις εκεί, μένεις για πάντα. Σαν μαθηματική… μαύρη τρύπα. 🕳️</p>
```
NEW:
```
Για δύο λόγους. Πρώτον, το <strong>four</strong> είναι ο μοναδικός αγγλικός αριθμός που έχει τόσα γράμματα όση είναι η τιμή του. Δεύτερον, κάθε αριθμός μεγαλύτερος από το 4 γράφεται με λιγότερα γράμματα από την τιμή του, άρα η ακολουθία κατεβαίνει. Οι μικροί αριθμοί φτάνουν επίσης στο 4: one → 3, two → 3, three → 5, five → 4.</p>
<p>
<strong>Και στα ελληνικά;</strong> Εκεί το παιχνίδι τελειώνει αλλιώς. Το «πέντε» έχει 5 γράμματα, άρα το 5 μένει σταθερό. Το «τέσσερα» όμως έχει 7 γράμματα και το «επτά» έχει 4, οπότε πολλές λέξεις παγιδεύονται στον κύκλο 4 → 7 → 4 → 7…
</p>
```
Evidence: The explanation was incomplete: a fixed point alone does not force every start to reach it. Program over 0–99,999 (English number words, letters only): fixed points [4]; numbers whose word is not shorter than their value: [0, 1, 2, 3, 4]; all reach 4, in at most 6 steps. Greek 0–20: 5 → 5; 4 → 7 → 4; all others end in one of the two (0, 5, 9, 15, 19 in the 5, the rest in the cycle). Examples recounted: MATHEMATICS 11, GREECE 6, EISATOPON 9.


## 11 — Scott και Mark Kelly: Πόσο λιγότερο γέρασε ο δίδυμος που έζησε στο Διάστημα;
OLD:
```
<div class="separator" style="clear: both; text-align: justify;"><span style="text-align: left;">Η ζωή
```
NEW:
```
<div style="text-align: justify;"><span style="text-align: left;">Η ζωή
```
Evidence: Text inside div.separator (layout rule).

OLD:
```
επιτάχυναν ορισμένες διαδικασίες βιολογικής γήρανσης στον Scott Kelly.
Ιδιαίτερα αξιοσημείωτη ήταν η ταχύτερη βράχυνση των τελομερών του DNA — ένα φαινόμενο που συνδέεται άμεσα με τη γήρανση των κυττάρων.
```
NEW:
```
επιβάρυναν τον οργανισμό του Scott Kelly.
Ιδιαίτερα αξιοσημείωτη ήταν η συμπεριφορά των τελομερών, των άκρων του DNA που κονταίνουν με την ηλικία. Όσο ήταν στο Διάστημα, τα τελομερή του, αντί να κοντύνουν, <strong>μάκρυναν</strong> κατά 14,5% κατά μέσο όρο. Κόντυναν απότομα μέσα σε περίπου 48 ώρες από την επιστροφή και σταθεροποιήθηκαν κοντά στα αρχικά επίπεδα μέσα σε λίγους μήνες, αλλά βρέθηκαν περισσότερα πολύ κοντά τελομερή από πριν.
```
Evidence: The post said the opposite. NASA Twins Study, Science 2019 (https://pmc.ncbi.nlm.nih.gov/articles/PMC7580864/): «a significant increase in telomere length during flight for TW (14.5%)»; «telomere length shortened rapidly upon TW’s return to Earth, within ~48 hours … and stabilized to near preflight averages within months»; «increased numbers of short telomeres were observed».

OLD:
```
ο χρόνος για έναν άνθρωπο που κινείται με μεγάλη ταχύτητα και βρίσκεται μακριά από ισχυρό βαρυτικό πεδίο κυλά ελάχιστα πιο αργά.
Έτσι, κατά τη διάρκεια της αποστολής του, ο Scott Kelly γέρασε χρονικά περίπου <strong>8,6 χιλιοστά του δευτερολέπτου λιγότερο</strong> από τον αδελφό του στη Γη.
```
NEW:
```
ο χρόνος για έναν άνθρωπο που κινείται με μεγάλη ταχύτητα κυλά ελάχιστα πιο αργά. Το μεγαλύτερο ύψος, όπου η βαρύτητα είναι λίγο ασθενέστερη, έχει το αντίθετο αποτέλεσμα: ο χρόνος κυλά ελάχιστα πιο γρήγορα. Στον Διεθνή Διαστημικό Σταθμό υπερισχύει η ταχύτητα (περίπου 7,7 km/s).
Έτσι, στις 340 ημέρες της αποστολής του, ο Scott Kelly γέρασε περίπου <strong>8 με 9 χιλιοστά του δευτερολέπτου λιγότερο</strong> από τον αδελφό του στη Γη.
```
Evidence: Physics error: weaker gravity makes clocks run faster, not slower. pd2A_c.py (height 405 km, 340 days): v = 7669.77 m/s, velocity effect 9.61 ms slower, gravity effect 1.22 ms faster, net 8.39 ms. The source of the post (https://www.futilitycloset.com/2026/02/04/sibling-rivalry/) gives «about 8.6 milliseconds less»; the range covers both. «after a 340-day space mission» (Science 2019 paper, same PMC page).

OLD:
```
αν και ο Scott Kelly είναι χρονικά ελάχιστα νεότερος, το σώμα του υπέστη μεγαλύτερη βιολογική καταπόνηση.
Η φυσική κέρδισε στα μαθηματικά του χρόνου, αλλά η βιολογία είχε τον τελευταίο λόγο στο ανθρώπινο σώμα.
```
NEW:
```
η αποστολή αυτή έκανε τον Scott Kelly ελάχιστα «νεότερο» στο ρολόι, αλλά το σώμα του υπέστη μεγαλύτερη καταπόνηση.
Οι περισσότερες μεταβολές, πάντως, είχαν υποχωρήσει έξι μήνες μετά την επιστροφή.
```
Evidence: Same paper: «the majority of these eventually returned to a preflight state»; «91.3% of the genes that changed expression … returned to normal ranges within 6 months postflight».


## 12 — Μηχανικό παράδοξο του Ferguson: Γιατί τρία όμοια γρανάζια γυρίζουν διαφορετικά;
OLD:
```
Στα μέσα του 18ου αιώνα παρουσιάστηκε ένα παράδοξο που, αν και
```
NEW:
```
Γύρω στο 1751 ο James Ferguson παρουσίασε σε έναν δύσπιστο ωρολογοποιό ένα παράδοξο που, αν και
```
Evidence: https://proofwiki.org/wiki/Henry_Ernest_Dudeney/Modern_Puzzles/222_-_A_Mechanical_Paradox/Solution (Dudeney 1926): «by James Ferguson about the year 1751 … contrived by him as a challenge to a sceptical watchmaker».

OLD:
```
<strong>παραπλανητικό</strong> ακόμη και για έμπειρους τεχνίτες.
```
NEW:
```
<strong>παραπλανητικό</strong> ακόμη και για έναν έμπειρο τεχνίτη.
```
Evidence: Same source: one watchmaker, who «failed to detect the cause of the strange paradox».

OLD:
```
  <li>το ίδιο πλήθος δοντιών με τους άλλους τρεις</li>
  <li>τριπλάσιο πάχος</li>
```
NEW:
```
  <li>δόντια που πιάνουν ταυτόχρονα και στους τρεις λεπτούς</li>
  <li>τριπλάσιο πάχος</li>
```
Evidence: Wrong and fatal to the mechanism: the thin wheels must NOT all have the same number of teeth. Same source: «G must have at least one tooth fewer, and H at least one tooth more, than D».

OLD:
```
Οι τρεις λεπτοί τροχοί τοποθετούνται πάνω στον ίδιο άξονα και
ακουμπούν ταυτόχρονα στον παχύ τροχό.
```
NEW:
```
Οι τρεις λεπτοί τροχοί τοποθετούνται χαλαρά πάνω στον ίδιο άξονα, ώστε ο καθένας να γυρίζει ανεξάρτητα.
```
Evidence: Same source: «put the three wheels all loose upon one axis and set the thick wheel to turn them».

OLD:
```
Αν περιστρέψουμε τον παχύ τροχό κατά μία πλήρη περιστροφή,
```
NEW:
```
Αν περιστρέψουμε τον παχύ τροχό,
```
Evidence: Same source: «if I turn the thick wheel round, how must it turn the others?».

OLD:
```
όλοι οι λεπτοί τροχοί θα πρέπει να κινηθούν προς την ίδια κατεύθυνση.
```
NEW:
```
όλοι οι λεπτοί τροχοί θα πρέπει να γυρίσουν αντίθετα από τον παχύ.
```
Evidence: Same source: «The watchmaker replied that it was obvious that all three must be turned the contrary way».

OLD:
```
  <li>δύο από τους λεπτούς τροχούς περιστρέφονται προς τη μία κατεύθυνση</li>
  <li>ο τρίτος περιστρέφεται προς την <strong>αντίθετη</strong></li>
```
NEW:
```
  <li>ο ένας λεπτός τροχός γυρίζει προς την ίδια κατεύθυνση με τον παχύ</li>
  <li>ο δεύτερος γυρίζει προς την <strong>αντίθετη</strong></li>
  <li>ο τρίτος μένει <strong>ακίνητος</strong></li>
```
Evidence: Wrong result. Same source: «one of the thin wheels revolved in the same way, the second the contrary way, and the third remained stationary».

OLD:
```
Η εξήγηση βρίσκεται:
</p>
```
NEW:
```
Το μυστικό είναι ότι ο παχύς τροχός δεν γυρίζει σε σταθερό άξονα:
</p>
```
Evidence: The old three bullets (contact geometry, rolling points, sliding) are not the explanation.

OLD:
```
  <li>στη γεωμετρία επαφής των δοντιών</li>
  <li>στην κατανομή των σημείων κύλισης</li>
  <li>στην αλληλεπίδραση περιστροφής και ολίσθησης</li>
</ul>
```
NEW:
```
  <li>όλοι οι τροχοί βρίσκονται σε ένα πλαίσιο που περιστρέφεται γύρω από έναν ακίνητο τροχό</li>
  <li>ο παχύς τροχός κυλά πάνω στον ακίνητο και παρασύρει τους τρεις λεπτούς</li>
  <li>οι λεπτοί τροχοί μοιάζουν ίδιοι, αλλά έχουν διαφορετικό πλήθος δοντιών, για παράδειγμα 19, 20 και 21</li>
</ul>
<p>
Αν ο ακίνητος τροχός έχει \(n\) δόντια και ένας λεπτός έχει \(m\), τότε σε μία πλήρη στροφή του πλαισίου ο λεπτός κάνει
\[
1-\frac{n}{m}
\]
στροφές. Με \(n=20\) βρίσκουμε \(0\) για \(m=20\) (ακίνητος), \(\frac{1}{21}\) για \(m=21\) (ίδια φορά) και \(-\frac{1}{19}\) για \(m=19\) (αντίθετη φορά).
</p>
```
Evidence: https://507movements.com/mm_504.html : «Suppose A to have twenty teeth, F twenty, E twenty-one, and G nineteen … F will appear not to turn on its axis … while E will appear to turn slowly in one and G in the other direction». Dudeney (same page): frame turning round a fixed wheel D; «turns the same way … contrary way … remains stationary». Computation: relative to the frame ω_m−ω = −(n/m)·(…) with two meshings, (ω_m−ω)/(0−ω) = n/m, so ω_m = ω(1−n/m): 1−20/20 = 0, 1−20/21 = 1/21, 1−20/19 = −1/19; thick wheel with e teeth turns ω(1+n/e), same sense as the frame.

OLD:
```
Το πρόβλημα αυτό χρησιμοποιείται μέχρι και σήμερα:
```
NEW:
```
Το πρόβλημα αυτό παραμένει χρήσιμο:
```
Evidence: Unsourced «χρησιμοποιείται μέχρι και σήμερα» softened.


## 15 — Παράδοξο του Richard: Ο μικρότερος ακέραιος που δεν ορίζεται με λίγες λέξεις
OLD:
```
<h2>Το Παράδοξο του Ρικάρ:
```
NEW:
```
<h2>Το Παράδοξο του Ρισάρ:
```
Evidence: Transliteration: French «ch» in Richard is σ (Ρισάρ), not κ; the post itself gives the name Jules Richard. Year: https://en.wikipedia.org/wiki/Richard's_paradox : «first described by the French mathematician Jules Richard in 1905».

OLD:
```
<b>Παράδοξο του Ρικάρ</b>, που διατυπώθηκε στις αρχές του 20ού αιώνα
από τον Γάλλο μαθηματικό <b>Ζιλ Ρικάρ</b> (Jules Richard).
```
NEW:
```
<b>Παράδοξο του Ρισάρ</b>, που διατυπώθηκε το 1905
από τον Γάλλο μαθηματικό <b>Ζυλ Ρισάρ</b> (Jules Richard).
```
Evidence: Transliteration: French «ch» in Richard is σ (Ρισάρ), not κ; the post itself gives the name Jules Richard. Year: https://en.wikipedia.org/wiki/Richard's_paradox : «first described by the French mathematician Jules Richard in 1905».

OLD:
```
Το παράδοξο του Ρικάρ δεν είναι λοιπόν
```
NEW:
```
Το παράδοξο του Ρισάρ δεν είναι λοιπόν
```
Evidence: Transliteration: French «ch» in Richard is σ (Ρισάρ), not κ; the post itself gives the name Jules Richard. Year: https://en.wikipedia.org/wiki/Richard's_paradox : «first described by the French mathematician Jules Richard in 1905».

OLD:
```
μήνυμα του παραδόξου του Ρικάρ:
```
NEW:
```
μήνυμα του παραδόξου του Ρισάρ:
```
Evidence: Transliteration: French «ch» in Richard is σ (Ρισάρ), not κ; the post itself gives the name Jules Richard. Year: https://en.wikipedia.org/wiki/Richard's_paradox : «first described by the French mathematician Jules Richard in 1905».

OLD:
```
Υπάρχουν μόνο πεπερασμένες προτάσεις που αποτελούνται
```
NEW:
```
Υπάρχουν μόνο πεπερασμένες σε πλήθος προτάσεις που αποτελούνται
```
Evidence: Every sentence is finite; what is meant is their number.

OLD:
```
από είκοσι τρεις λέξεις».
```
NEW:
```
από τριάντα λέξεις».
```
Evidence: python len(split()): the quoted sentence has 25 words, so with the limit «είκοσι τρεις» it was NOT shorter than its own limit and no paradox arose. With «τριάντα» it has 24 words, 24 < 30.

OLD:
```
σε προτάσεις με λιγότερες από 23 λέξεις.
```
NEW:
```
σε προτάσεις με λιγότερες από 30 λέξεις.
```
Evidence: Same.

OLD:
```
η ίδια η πρόταση είναι μια πρόταση με λιγότερες από 23 λέξεις
(ή, αν το όριο αλλάξει λίγο, μπορεί να τροποποιηθεί έτσι ώστε να είναι).
```
NEW:
```
η ίδια η πρόταση έχει μόλις 24 λέξεις, δηλαδή λιγότερες από 30.
```
Evidence: Same count.

OLD:
```
<h3>Γιατί αυτό δεν είναι απλώς λογοπαίγνιο</h3>
```
NEW:
```
<h3>Ρισάρ ή Μπέρι;</h3>
<p>
Η εκδοχή με τους ακεραίους και τις λίγες λέξεις είναι γνωστή και ως <b>παράδοξο του Μπέρι</b>: τη δημοσίευσε πρώτος ο Bertrand Russell, που την απέδωσε στον G. G. Berry, βιβλιοθηκάριο της Οξφόρδης.
Το αρχικό παράδοξο του Ρισάρ αφορά πραγματικούς αριθμούς. Βάζουμε σε σειρά όλες τις φράσεις που ορίζουν έναν πραγματικό αριθμό και φτιάχνουμε έναν νέο αριθμό που διαφέρει από τον \(n\)-οστό στο \(n\)-οστό δεκαδικό ψηφίο. Ο νέος αριθμός ορίστηκε με μια φράση, κι όμως δεν βρίσκεται στη λίστα.
</p>
<p>
Μια συνηθισμένη απάντηση είναι ότι το «ορίζεται με μια φράση» δεν έχει αυστηρό νόημα μέσα στη φυσική γλώσσα, άρα ούτε η λίστα ούτε ο «μικρότερος ακέραιος που δεν ορίζεται» είναι καλά ορισμένα.
</p>

<h3>Γιατί αυτό δεν είναι απλώς λογοπαίγνιο</h3>
```
Evidence: The number version in the post is Berry's paradox. https://en.wikipedia.org/wiki/Berry_paradox : «Bertrand Russell, the first to discuss the paradox in print, attributed it to G. G. Berry (1867–1928), a junior librarian at Oxford's Bodleian Library … called Richard's paradox by Jean-Yves Girard». https://en.wikipedia.org/wiki/Richard's_paradox : list of phrases defining real numbers, diagonal number r; «there is no well-defined notion of when an English phrase defines a real number».

OLD:
```
by the French logician <b>Jules Richard</b>,
```
NEW:
```
in 1905 by the French mathematician <b>Jules Richard</b>,
```
Evidence: Same source as above.

## TITLE 0: Ψεύτικη απόδειξη ότι 1 δολάριο = 1 σεντ: Πού βρίσκεται το λάθος με τις μονάδες;
## TITLE 1: Γιατί δεν υπάρχουν γίγαντες: Ο νόμος τετραγώνου-κύβου και το Κέρας του Γαβριήλ
## TITLE 2: Το παράδοξο του Ernst: Πώς τα εισαγωγικά «αποδεικνύουν» ότι 0 = 1
## TITLE 3: Παράδοξο του Parrondo με τρία νομίσματα: Γιατί η εναλλαγή BBAA δίνει κέρδος;
## TITLE 4: Δύο φάκελοι, ο ένας με διπλάσια χρήματα: Βρήκατε 500 ευρώ, συμφέρει η ανταλλαγή;
## TITLE 5: Ο Αχιλλέας και η χελώνα: Σε πόσα δευτερόλεπτα τη φτάνει με προβάδισμα 100 m;
## TITLE 6: Το στοίχημα του ενός δολαρίου: Γιατί δεν τελειώνει ποτέ για τον Bob και τη Sue;
## TITLE 7: Παράδοξο του Tullock: Γιατί ξοδεύονται τόσο λίγα χρήματα για πολιτική επιρροή;
## TITLE 8: Μάχη του Gettysburg: Γιατί βρέθηκαν τόσα γεμάτα όπλα στο πεδίο της μάχης;
## TITLE 9: Μετρήστε τα γράμματα μιας λέξης: Γιατί στα αγγλικά φτάνουμε πάντα στο 4 (four);
## TITLE 11: Scott και Mark Kelly: Πόσο λιγότερο γέρασε ο δίδυμος που έζησε στο Διάστημα;
## TITLE 12: Μηχανικό παράδοξο του Ferguson: Γιατί τρία όμοια γρανάζια γυρίζουν διαφορετικά;
## TITLE 15: Παράδοξο του Richard: Ο μικρότερος ακέραιος που δεν ορίζεται με λίγες λέξεις

## DUP 4 14
KEEP #4 (6136538534171369240) and the already published 6942157384788789489 («Το παράδοξο των δύο φακέλων: Να αλλάξω ή όχι;»).
DELETE #14 (5386279395589648573, https://www.eisatopon.gr/2026/01/strange-mathematics-two-boxes-paradox.html).
Reason: #14 is the two-envelopes problem with «boxes» (not Newcomb). Its short text has no numbers and no worked example; its one idea (the equal-probability assumption is not justified) is now in #4 with the calculation. Its last claim («μόλις οριστεί σωστά μια κατανομή, το παράδοξο εξαφανίζεται») is also too strong: Nalebuff and Broome gave proper distributions where switching still looks favourable. No comments. Not to be confused with pd6#4 (Newcomb), which stays.

## DUP 16 pd3#14
KEEP pd3#14 (3862186574601194244) and pd5#24 (2474656796468958338).
DELETE #16 (8149660886623754023, https://www.eisatopon.gr/2026/01/strange-mathematics-banachtarski-paradox.html).
Reason: a short bilingual text. Finite decomposition, two equal balls and the Axiom of Choice are all in pd3#14; five pieces and the 1924 story are in pd5#24. No comments. The only sentence of its own should be moved into pd3#14 or pd5#24: «Τα κομμάτια είναι τόσο ακανόνιστα σύνολα σημείων που δεν ορίζεται ο όγκος τους· γι’ αυτό δεν υπάρχει αντίφαση με τη διατήρηση του όγκου.» For the later group: the number of pieces is five (Robinson 1947, minimum; Wikipedia «Banach–Tarski paradox»: «doubling the ball can be accomplished with five pieces, and fewer than five pieces will not suffice»), while pd3#14 says «έξι». If #16 is kept after all, it is mathematically correct as it stands.

## DUP 3 pd3#21
KEEP #3 (7104350348767571267), also live 7485200942787252457 and 4750139807549668994 with the same numbers.
DELETE pd3#21 (337206667197738600).
Reason: pd3#21 gives only a sketch with no probabilities for game B and no example. The three others contain everything except its short history (Brownian ratchet). No comments.

## IMG 5: δεν συμφωνεί με το κείμενο. Γράφει «10 + 1 + 0.1 + 0.1 + … 11.11 sec» (ο τέταρτος όρος είναι 0,01), τα σκαλοπάτια λένε 100 m, 100 m, 10 m, 10 m, 1 m (σωστά: 100, 10, 1, 0,1 m) και υπάρχουν άσχετα κλάσματα 1/4, 1/8, 1/8. Πρέπει να δείχνει 100 m, 10 m, 1 m, 0,1 m και 10 + 1 + 0,1 + 0,01 + … = 100/9 s.
## IMG 0: στο πλαίσιο δεξιά το «100» στη σχέση «1 dollar = 100 cents ✓» είναι διαγραμμένο με Χ, ενώ είναι σωστό. Πρέπει να φαίνεται «1 dollar = 100 cents ✓» χωρίς διαγραφή. Τα υπόλοιπα είναι σωστά.
## IMG 15: ο πίνακας έχει ανόητους τύπους («c³ = a² + b²», «x = √(…−6A²)») και μια τάξη του 18ου αιώνα, άσχετη με τον Richard (1905). Καλύτερα άλλη εικόνα, π.χ. μια λίστα φράσεων που ορίζουν αριθμούς.

## UNVERIFIED
- #11: «8,6 ms» appears only in Futility Closet (source of the post). WebSearch: EarthSky says «only a few milliseconds», Scott Kelly himself about three. Own computation gives 8.4 ms, so the text now says 8–9 ms.
- #8: no scholarly source found for «επικρατούσα άποψη» (searched WebSearch and Civil War News); softened.

## NOTES
- #1: the picture shows a golden spiral, not the straight trumpet of y = 1/x; decorative. The video is alive (YouTube oembed: «The Paradox of Giants: Strange Consequences in High Dimension — Lectures on Infinity (Lecture 3)», channel Ergo). The horn is covered in more depth in pd1#5; here it is a second example, so keep both.
- #2, #3, #4, #6, #7, #8, #9, #11, #12: pictures are decorative or correct. #12 shows ordinary gears, not Ferguson's device.
- #3 and the two published Parrondo posts share the numbers, but #3 has its own step-by-step story: keep.
- #5, #37 and pd3#36 (Zeno): different examples and scope, keep all.
- #0 and pd6#2 (1 € = 10 cents, 4 comments): different trick (square roots of units), keep both.
- #6: the source is confirmed (Futility Closet, «Circulation», from Morice).
- #8 has no mathematics; it is a history post about interpreting data. Kept, the owner may drop the label «Παράδοξα».
- #9: the <style> block is used by the page (hero box) and stays; the Math Chaser link is alive.
- #15: the Greek/English toggle; the English part is a short summary.

## DESC
- 0: Μια αλυσίδα ισοτήτων καταλήγει στο 1 δολάριο = 1 σεντ επειδή μπερδεύει τα σεντ με τα τετράγωνα των σεντ.
- 1: Με διπλάσιο ύψος το βάρος οκταπλασιάζεται αλλά η αντοχή των οστών μόνο τετραπλασιάζεται· δίπλα, το Κέρας του Γαβριήλ με όγκο π και άπειρη επιφάνεια.
- 2: Μια έκφραση με εισαγωγικά διαβάζεται με δύο τρόπους και οδηγεί στο συμπέρασμα ότι 0 = 1: το παράδοξο που έδειξε ο Michael Ernst στον George Boolos.
- 3: Δύο παιχνίδια με μεροληπτικά νομίσματα χάνουν όταν παίζονται χωριστά, αλλά δίνουν κέρδος με κατάλληλη εναλλαγή, όπως η BBAA.
- 4: Ο υπολογισμός της αναμενόμενης τιμής φαίνεται να λέει ότι πάντα συμφέρει να αλλάζουμε φάκελο· δείχνουμε πού σφάλλει.
- 5: Με ταχύτητες 10 m/s και 1 m/s και προβάδισμα 100 m, τα άπειρα βήματα του Ζήνωνα δίνουν μια γεωμετρική σειρά με πεπερασμένο άθροισμα.
- 6: Ο Bob στοιχηματίζει ένα δολάριο ότι η Sue δεν θα του δώσει ένα δολάριο για να το κρατήσει, και το δολάριο αλλάζει χέρια ασταμάτητα.
- 7: Το παράδοξο του Tullock ρωτά γιατί οι δαπάνες για πολιτική επιρροή είναι πολύ μικρότερες από το όφελος που επιδιώκεται, και ποιες εξηγήσεις έχουν προταθεί.
- 8: Μετά τη μάχη του Gettysburg αναφέρθηκε ότι τα περισσότερα από τα 27.574 όπλα ήταν γεμάτα· δύο αντίθετες ερμηνείες του ευρήματος.
- 9: Μετράμε τα γράμματα μιας λέξης, γράφουμε τον αριθμό στα αγγλικά και επαναλαμβάνουμε· δείχνουμε γιατί φτάνουμε στο 4 και τι γίνεται στα ελληνικά.
- 11: Οι 340 ημέρες του Scott Kelly στον Διεθνή Διαστημικό Σταθμό: η διαφορά χρόνου από τον δίδυμο αδελφό του και τι έπαθαν τα τελομερή του.
- 12: Ένας παχύς οδοντωτός τροχός κινεί τρεις λεπτούς: ο ένας γυρίζει ίδια, ο άλλος αντίθετα και ο τρίτος μένει ακίνητος, χάρη στο πλήθος των δοντιών.
- 15: Μια φράση με λίγες λέξεις ορίζει τον αριθμό που «δεν ορίζεται με λίγες λέξεις»: τα παράδοξα του Richard και του Berry και η σημασία τους.
