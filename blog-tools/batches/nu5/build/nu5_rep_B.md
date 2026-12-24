## 17 — 91 ως 4 τετράγωνα
OLD:
```
</semantics></math>
</article>
```
NEW:
```
</semantics></math></span></span></span>
</article>
```
Evidence: Μέτρηση ετικετών: το περιεχόμενο ανοίγει 3 <span> (katex-display, katex, katex-mathml) που δεν κλείνουν ποτέ.

OLD:
```
που συμπίπτει με τον αριθμό του τόμου του έτους <strong data-end="460" data-start="452">2018</strong>,
```
NEW:
```
που είναι και ο αριθμός του τόμου του περιοδικού Mathematics Magazine για το έτος <strong data-end="460" data-start="452">2018</strong>,
```
Evidence: Η φράση δεν έλεγε ποιου εντύπου ο τόμος. Crossref (journals/0025-570X, 2018): "volume":"91","container-title":["Mathematics Magazine"],"issued" 2018.

OLD:
```
μπορεί να εκφραστεί με <strong data-end="516" data-start="485">πέντε διαφορετικούς τρόπους</strong> ως άθροισμα τετραγώνων.
```
NEW:
```
μπορεί να εκφραστεί με ακριβώς <strong data-end="516" data-start="485">πέντε διαφορετικούς τρόπους</strong> ως άθροισμα τεσσάρων τετραγώνων, αν δεν μετρά η σειρά των όρων και επιτρέπεται το 0.
```
Evidence: python (nu5B_calc.py): όλες οι λύσεις a≤b≤c≤d: (0,1,3,9),(1,1,5,8),(1,4,5,7),(3,3,3,8),(4,5,5,5) = 5. Χωρίς τη διευκρίνιση το «άθροισμα τετραγώνων» έχει πολύ περισσότερες λύσεις.

## 18 — Σύνολα αριθμών
OLD:
```
<mi>i, όπου&nbsp;</mi></mrow></semantics></math></span></span>
```
NEW:
```
<mi>i</mi></mrow></semantics></math></span></span>, όπου&nbsp;
```
Evidence: Ελληνικό κείμενο μέσα σε MathML (rule 5).

OLD:
```
είναι η μονάδα του φανταστικού μέρους, με
```
NEW:
```
είναι η φανταστική μονάδα, με
```
Evidence: Ορολογία: imaginary unit, i²=−1 (https://en.wikipedia.org/wiki/Imaginary_unit).

OLD:
```
περιλαμβάνουν όλους τους ρητούς και τους άρρητους αριθμούς,&nbsp;δηλαδή αριθμούς των οποίων
```
NEW:
```
περιλαμβάνουν όλους τους ρητούς και τους άρρητους αριθμούς. Άρρητοι είναι οι αριθμοί των οποίων
```
Evidence: Η πρόταση έδινε τον ορισμό των αρρήτων σαν ορισμό όλων των πραγματικών (λάθος για κάθε ρητό, π.χ. 1,5 που η ίδια ανάρτηση δίνει ως δεκαδικό).

OLD:
```
Κάθε σύνολο είναι υποσύνολο του επόμενου:
```
NEW:
```
Κάθε σύνολο είναι υποσύνολο του επόμενου. (Προσοχή στο σχήμα: ο −13,333… με περίοδο το 3 ισούται με −40/3, άρα είναι ρητός και η σωστή του θέση είναι στο ℚ, όχι έξω από αυτό.)
```
Evidence: Εικόνα 18_00: ο «-13,333...» βρίσκεται στον κίτρινο δακτύλιο ℝ∖ℚ. −13,333… = −40/3 (3·13,333…=40), και το ίδιο το κείμενο λέει ότι τα περιοδικά αναπτύγματα είναι ρητοί.

## 20 — Πυραμίδα ριζών
OLD:
```
$\textbf{αριθμητική πυραμίδα}$
```
NEW:
```
<strong>αριθμητική πυραμίδα</strong>
```
Evidence: Ελληνικό κείμενο μέσα σε LaTeX (rule 5).

OLD:
```
Το μοτίβο συνεχίζεται με αξιοθαύμαστη κανονικότητα, αποδεικνύοντας πως
```
NEW:
```
Το μοτίβο ισχύει μέχρι και τους εννέα άσσους· με δέκα άσσους εμφανίζονται κρατούμενα και η συμμετρία χαλάει: $1111111111^2 = 1234567900987654321$. Η πυραμίδα δείχνει πως
```
Evidence: python: 1111111111**2 = 1234567900987654321 (όχι παλίνδρομος)· 1²…111111111² επαληθεύτηκαν όλα.

## 21 — e^(π√163)
OLD:
```
alt="Το εντυπωσιακό του αριθμού $e^{π \sqrt{163}}$ : Ένας σχεδόν ακέραιος που ξεγελάει τη λογική"
```
NEW:
```
alt="Ο αριθμός e^(π√163), ένας σχεδόν ακέραιος"
```
Evidence: Ωμή LaTeX σε alt (rule 5).

OLD:
```
10&lt;sup&gt;−12&lt;/sup&gt;
```
NEW:
```
10<sup>−12</sup>
```
Evidence: Η ετικέτα sup εμφανίζεται ως κείμενο. mpmath 60 ψηφία: 262537412640768744 − e^(π√163) = 7.4993e-13 < 1e-12 (σωστό).

OLD:
```
Ο Μαγικός Αριθμός 163 και οι Heegner Numbers
```
NEW:
```
Ο αριθμός 163 και οι αριθμοί Heegner
```
Evidence: Αγγλικό υπόλειμμα στην επικεφαλίδα.

OLD:
```
<mtext>&nbsp;με&nbsp;αριθμ</mtext><mover accent="true"><mtext>ο</mtext><mo>ˊ</mo></mover><mtext>&nbsp;κλ</mtext><mover accent="true"><mtext>α</mtext><mo>ˊ</mo></mover><mtext>σης&nbsp;</mtext>
```
NEW:
```
<mtext>&nbsp;με&nbsp;αριθμό&nbsp;κλάσεων&nbsp;</mtext>
```
Evidence: Τα τονισμένα γράμματα ήταν σπασμένα σε <mover>· class number = αριθμός κλάσεων.

OLD:
```
\text{ με αριθμό κλάσης } 1
```
NEW:
```
\text{ με αριθμό κλάσεων } 1
```
Evidence: Ίδια διόρθωση στο annotation.

OLD:
```
είναι αποτέλεσμα της ταυτότητας:
```
NEW:
```
προκύπτει από την προσέγγιση:
```
Evidence: Ο τύπος έχει ≈, δεν είναι ταυτότητα.

OLD:
```
<mo>≈</mo><mi>j</mi><mrow>
```
NEW:
```
<mo>≈</mo><mo>−</mo><mi>j</mi><mrow>
```
Evidence: https://en.wikipedia.org/wiki/Heegner_number (raw): "e^{\pi \sqrt{d}} \approx -j\left(\frac{1+\sqrt{-d}}{2}\right) + 744" και "j\left(\frac{1+\sqrt{-163}}{2}\right)=\left(-640\,320\right)^3". Στην ανάρτηση έλειπαν το πρόσημο − και το +744. python: 640320**3+744 = 262537412640768744.

OLD:
```
<mo fence="true">)</mo></mrow></mrow><annotation
```
NEW:
```
<mo fence="true">)</mo></mrow><mo>+</mo><mn>744</mn></mrow><annotation
```
Evidence: https://en.wikipedia.org/wiki/Heegner_number (raw): "e^{\pi \sqrt{d}} \approx -j\left(\frac{1+\sqrt{-d}}{2}\right) + 744" και "j\left(\frac{1+\sqrt{-163}}{2}\right)=\left(-640\,320\right)^3". Στην ανάρτηση έλειπαν το πρόσημο − και το +744. python: 640320**3+744 = 262537412640768744.

OLD:
```
\approx j\left( \frac{1 + \sqrt{-163}}{2} \right)
```
NEW:
```
\approx -j\left( \frac{1 + \sqrt{-163}}{2} \right) + 744
```
Evidence: https://en.wikipedia.org/wiki/Heegner_number (raw): "e^{\pi \sqrt{d}} \approx -j\left(\frac{1+\sqrt{-d}}{2}\right) + 744" και "j\left(\frac{1+\sqrt{-163}}{2}\right)=\left(-640\,320\right)^3". Στην ανάρτηση έλειπαν το πρόσημο − και το +744. python: 640320**3+744 = 262537412640768744.

OLD:
```
για Heegner αριθμούς. Πρόκειται για ένα από τα πιο εντυπωσιακά παραδείγματα μαθηματικής συμμετρίας και ομορφιάς.
```
NEW:
```
για αριθμούς Heegner. Εδώ η τιμή του είναι $-640320^3$, οπότε $e^{\pi\sqrt{163}} \approx 640320^3 + 744 = 262537412640768744$. Η επόμενη εικόνα δείχνει μια συνέπεια: επειδή $e^{\frac{\pi}{3}\sqrt{163}} \approx 640320{,}0000000006$, το άθροισμα $\sum_{n=1}^{\infty} \left\lfloor n\, e^{\frac{\pi}{3}\sqrt{163}} \right\rfloor 2^{-n}$ είναι σχεδόν ίσο με $2 \cdot 640320 = 1280640$. Το «=» της εικόνας είναι στην πραγματικότητα «≈», με αφάνταστα μικρή διαφορά.
```
Evidence: mpmath: e^(π√163/3) = 640320.000000000000604863735…=640320+ε, ε>0. Άρα ⌊n·(640320+ε)⌋ = 640320n μόνο για n < 1/ε ≈ 1,65·10^12· μετά το άθροισμα ξεπερνά το 1280640 (διαφορά > 0, περίπου 2^(1−1,65·10^12)). Άρα η ισότητα της εικόνας 21_01 δεν είναι ακριβής. j=−640320³: https://en.wikipedia.org/wiki/Heegner_number.

OLD:
```
, χωρίς ποτέ να μελετήσει επίσημα την έννοια του j-αναλλοίωτου, είχε διαίσθηση για τέτοιου είδους αριθμούς.
```
NEW:
```
 έδωσε στην εργασία του «Modular Equations and Approximations to π» (1913–1914) εντυπωσιακά παραδείγματα σχεδόν ακεραίων, χωρίς όμως να αναφέρει αυτόν με το 163. Τον είχε παρατηρήσει ο Hermite ήδη από το 1859. Η ονομασία «σταθερά του Ramanujan» προέρχεται από πρωταπριλιάτικη φάρσα του Martin Gardner το 1975.
```
Evidence: https://mathworld.wolfram.com/RamanujanConstant.html: "Although Ramanujan (1913-1914) gave a few rather spectacular examples of almost integers …, he did not actually mention the particular near-identity given above. In fact, Hermite (1859) observed this property of 163 long before Ramanujan's work. The name … derives from an April Fool's joke played by Martin Gardner (1975a)".

OLD:
```
<blockquote data-end="2116" data-start="1965">
<p data-end="2116" data-start="1967"><em data-end="2069" data-start="1967">“Η φύση φαίνεται να απολαμβάνει να μας πειράζει με αυτές τις σχεδόν τέλειες μαθηματικές συμπτώσεις.”</em><br data-end="2072" data-start="2069" />
— <strong data-end="2090" data-start="2076">G.H. Hardy</strong>, συνεργάτης του Ramanujan</p>
</blockquote>
```
NEW:
```

```
Evidence: Ανύπαρκτο/ανιχνεύσιμο πουθενά: αναζήτηση WebSearch «Nature seems to enjoy teasing us» Hardy Ramanujan almost integer → κανένα αποτέλεσμα· και ο Ramanujan δεν ασχολήθηκε με αυτόν τον αριθμό (MathWorld). Αφαίρεση ολόκληρου του blockquote (γι' αυτό το OLD είναι μεγάλο).

OLD:
```
<strong data-end="2264" data-start="2244">συμβολική λογική</strong>, τη 
```
NEW:
```

```
Evidence: Η συμβολική λογική δεν έχει σχέση: η εξήγηση είναι ο μιγαδικός πολλαπλασιασμός και το q-ανάπτυγμα της j (https://en.wikipedia.org/wiki/Heegner_number: "This coincidence is explained by complex multiplication and the q-expansion of the j-invariant").

OLD:
```
Οι ανακαλύψεις του άγγιζαν
```
NEW:
```
Οι ανακαλύψεις του Ramanujan άγγιζαν
```
Evidence: Για να μη φαίνεται ότι το «του» αναφέρεται στον Gardner μετά την προηγούμενη αλλαγή.

## 24 — Σύμβολο του μηδενός
OLD:
```
χρησιμοποίησαν το γράμμα <strong data-end="404" data-start="389">όμικρον (ο)</strong> ως συντομογραφία του <strong data-end="444" data-start="426">οὐδέν (τίποτα)</strong>, σε πίνακες
```
NEW:
```
χρησιμοποίησαν ένα σύμβολο σαν το <strong data-end="404" data-start="389">όμικρον (ο)</strong>, συχνά με μια γραμμή από πάνω, σε πίνακες
```
Evidence: https://mathshistory.st-andrews.ac.uk/HistTopics/Zero/: "Greek astronomers began to use the symbol O"· https://en.wikipedia.org/wiki/0 (raw): Ptolemy "was using a symbol for zero ({{overset|—|°}})".

OLD:
```
κυρίως για να δηλώσουν την απουσία μεγέθους.
```
NEW:
```
κυρίως για να δηλώσουν την απουσία μεγέθους. Ορισμένοι ιστορικοί το εξηγούν ως το αρχικό γράμμα της λέξης <strong>οὐδέν</strong> (τίποτα). Ο Otto Neugebauer όμως απέρριψε αυτή την εξήγηση, επειδή το όμικρον δήλωνε ήδη τον αριθμό 70.
```
Evidence: https://mathshistory.st-andrews.ac.uk/HistTopics/Zero/: "Some historians favour the explanation that it is omicron, the first letter of the Greek word for nothing namely "ouden". Neugebauer, however, dismisses this explanation since the Greeks already used omicron as a number - it represented 70".

OLD:
```
, για πρακτικούς λόγους (ο κύκλος γράφεται εύκολα και ξεχωρίζει καθαρά από τους άλλους αριθμούς).
```
NEW:
```
. Μικρός κύκλος για το μηδέν υπάρχει στην επιγραφή του Γκβάλιορ, που χρονολογείται στο 876 μ.Χ.
```
Evidence: Οι «πρακτικοί λόγοι» δεν τεκμηριώνονται. https://en.wikipedia.org/wiki/0 (raw): "the indubitable appearance of a symbol for the digit zero, a small circle, appears on a stone inscription found at the Chaturbhuj Temple, Gwalior, in India, dated AD 876"· MacTutor: ίδια χρονολογία.

OLD:
```
Στη δυτική Ευρώπη, κατά τον Μεσαίωνα και την Αναγέννηση, οι πρώτες τυπογραφικές μηχανές υιοθέτησαν το σύμβολο του μηδενός ως
```
NEW:
```
Στη δυτική Ευρώπη οι ινδοαραβικοί αριθμοί διαδόθηκαν σταδιακά από τον ύστερο Μεσαίωνα. Όταν τον 15ο αιώνα εμφανίστηκε η τυπογραφία, το μηδέν τυπωνόταν ως
```
Evidence: Τα ινδοαραβικά ψηφία προϋπήρχαν της τυπογραφίας: https://en.wikipedia.org/wiki/Roman_numerals (raw): "From the 14th century on, Roman numerals began to be replaced by the Hindu–Arabic numeral system; however, this process was gradual". Τυπογραφία με κινητά στοιχεία στην Ευρώπη: περ. 1450 (όχι σε όλο τον Μεσαίωνα).

OLD:
```
, διότι:</p>
```
NEW:
```
. Το σχήμα αυτό:</p>
```
Evidence: Η αιτιολόγηση («διότι») δεν στηρίζεται σε πηγή· μένει ως περιγραφή.

OLD:
```
το «0» ήταν εύκολο να χαραχτεί,
```
NEW:
```
χαράζεται εύκολα,
```
Evidence: Προσαρμογή στην προηγούμενη αλλαγή.

OLD:
```
διέθετε οπτική συμμετρία,
```
NEW:
```
έχει οπτική συμμετρία.
```
Evidence: Προσαρμογή.

OLD:
```
<li data-end="1510" data-start="1459">
<p data-end="1510" data-start="1461" style="text-align: justify;">και ήταν ήδη οικείο μέσω της ελληνικής παράδοσης.</p>
</li>

```
NEW:
```

```
Evidence: Ανυποστήρικτο: https://mathshistory.st-andrews.ac.uk/HistTopics/Zero/ "Only a few exceptional astronomers used the notation and it would fall ou[t of use]" — το ελληνικό σύμβολο δεν ήταν οικείο στους τυπογράφους του 15ου αιώνα.

OLD:
```
Στην ουσία, <strong data-end="1613" data-start="1524">το σύμβολο 0 εξελίχθηκε από συνδυασμούς ανατολικών και ελληνικών γραφικών παραστάσεων</strong>, γι’ αυτό και τελικά μοιάζει τόσο με το γράμμα «Ο».
```
NEW:
```
Το σημερινό 0 κατάγεται από το ινδικό σύμβολο, που έφτασε στην Ευρώπη μέσω των Αράβων. Αν υπάρχει και ιστορική σύνδεση με το ελληνιστικό σύμβολο δεν είναι βέβαιο.
```
Evidence: Ο ισχυρισμός για «συνδυασμούς» δεν τεκμηριώνεται· MacTutor και https://en.wikipedia.org/wiki/0 δίνουν τη διαδρομή Ινδία→Άραβες→Fibonacci ("Fibonacci … credited with introducing the decimal system to Europe, used the term zephyrum").

OLD:
```
γιατί:</p>
```
NEW:
```
επειδή:</p>
```
Evidence: Γλωσσική ομαλοποίηση μαζί με την επόμενη αλλαγή.

OLD:
```
αρχικά συνδέθηκε με τη λέξη «οὐδέν» και το γράμμα όμικρον στην ελληνιστική σκέψη,
```
NEW:
```
παρόμοιο στρογγυλό σύμβολο είχαν ήδη οι Έλληνες αστρονόμοι στους πίνακές τους,
```
Evidence: Όπως παραπάνω (MacTutor: η σύνδεση με το «οὐδέν» αμφισβητείται).

OLD:
```
υιοθέτησε κυκλικό σχήμα από την ινδική παράδοση,
```
NEW:
```
το κυκλικό του σχήμα προέρχεται από την ινδική παράδοση,
```
Evidence: Σύνταξη.

## 26 — Τρία ψηφία
OLD:
```
απέδειξε ένα εντυπωσιακό γεγονός:
```
NEW:
```
ασχολήθηκε με το εξής ερώτημα:
```
Evidence: https://mathworld.wolfram.com/JoyceSequence.html: "Laisant (1906) found the term" j_9 (το πλήθος ψηφίων του 9^(9^9)) — υπολογισμός, όχι απόδειξη «γεγονότος».

OLD:
```
(όπως τελείες, παρενθέσεις, εκθετικούς ή πράξεις)
```
NEW:
```
(όπως τελείες, παρενθέσεις ή σύμβολα πράξεων), αλλά μπορείτε να γράψετε ένα ψηφίο ως εκθέτη
```
Evidence: Αντίφαση: χωρίς εκθέτες ο μέγιστος θα ήταν το 999. Η απάντηση και η εικόνα (9^9^9) χρησιμοποιούν εκθέτες.

OLD:
```
που μπορείτε να γράψετε σε <strong data-end="456" data-start="429">κανονική δεκαδική μορφή</strong>;
```
NEW:
```
που μπορείτε να γράψετε;
```
Evidence: Σε κανονική δεκαδική μορφή με τρία ψηφία ο μέγιστος είναι 999.

OLD:
```
Απάντηση: Ένας αριθμός με <strong data-end="508" data-start="487">369.693.100 ψηφία</strong>!
```
NEW:
```
Απάντηση: Ο $9^{9^9} = 9^{387420489}$, που στη δεκαδική του μορφή έχει <strong data-end="508" data-start="487">369.693.100 ψηφία</strong>!
```
Evidence: python: 9**9 = 387420489, floor(387420489·log10 9)+1 = 369693100.

## 27 — Ισορροπημένος αριθμός
OLD:
```
των μονάδων (δηλαδή του ψηφίου 1) που εμφανίζονται στα ψηφία των αριθμών από το 1 μέχρι και το n, είναι
```
NEW:
```
του πλήθους των μονάδων (δηλαδή του ψηφίου 1) που περιέχει καθένας από τους αριθμούς από το 1 μέχρι και το n, είναι
```
Evidence: python: μονάδες στους 1..n διά n: n=2→1/2, n=11→4/11. Με τον ορισμό της ανάρτησης (πλήθος μονάδων / πλήθος ΑΡΙΘΜΩΝ) υπάρχουν λύσεις (πρώτη μετά το 1 το 199981). Αν διαιρούσαμε με το πλήθος ΨΗΦΙΩΝ, όπως στα παραδείγματα, η ερώτηση θα ήταν τετριμμένη: για n≥2 υπάρχει ψηφίο ≠1, άρα μ.ο. <1. (Και https://programmingpraxis.com/2012/06/15/counting-ones/ : f(n)=n → 199981.)

OLD:
```
Το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">n = 1</annotation></semantics></math></span></span>&nbsp;είναι ισορροπημένο, αφού το μόνο ψηφίο είναι το 1 → μέσος όρος = 1.
```
NEW:
```
Το $n = 1$ είναι ισορροπημένο, αφού ο μόνος αριθμός είναι το 1 και έχει μία μονάδα → μέσος όρος = 1.
```
Evidence: python: μονάδες στους 1..n διά n: n=2→1/2, n=11→4/11. Με τον ορισμό της ανάρτησης (πλήθος μονάδων / πλήθος ΑΡΙΘΜΩΝ) υπάρχουν λύσεις (πρώτη μετά το 1 το 199981). Αν διαιρούσαμε με το πλήθος ΨΗΦΙΩΝ, όπως στα παραδείγματα, η ερώτηση θα ήταν τετριμμένη: για n≥2 υπάρχει ψηφίο ≠1, άρα μ.ο. <1. (Και https://programmingpraxis.com/2012/06/15/counting-ones/ : f(n)=n → 199981.)

OLD:
```
αφού έχουμε τα ψηφία {1, 2} → 1 μονάδα σε 2 ψηφία →
```
NEW:
```
αφού έχουμε τους αριθμούς 1, 2 → 1 μονάδα σε 2 αριθμούς →
```
Evidence: python: μονάδες στους 1..n διά n: n=2→1/2, n=11→4/11. Με τον ορισμό της ανάρτησης (πλήθος μονάδων / πλήθος ΑΡΙΘΜΩΝ) υπάρχουν λύσεις (πρώτη μετά το 1 το 199981). Αν διαιρούσαμε με το πλήθος ΨΗΦΙΩΝ, όπως στα παραδείγματα, η ερώτηση θα ήταν τετριμμένη: για n≥2 υπάρχει ψηφίο ≠1, άρα μ.ο. <1. (Και https://programmingpraxis.com/2012/06/15/counting-ones/ : f(n)=n → 199981.)

OLD:
```
προκύπτει το σύνολο:
```
NEW:
```
προκύπτει η λίστα:
```
Evidence: Σε σύνολο δεν επαναλαμβάνονται στοιχεία (το 1 εμφανίζεται 4 φορές στη λίστα).

OLD:
```
δηλαδή 4 μονάδες σε 12 ψηφία → μέσος όρος =
```
NEW:
```
δηλαδή 4 μονάδες σε 11 αριθμούς → μέσος όρος =
```
Evidence: python: μονάδες στους 1..n διά n: n=2→1/2, n=11→4/11. Με τον ορισμό της ανάρτησης (πλήθος μονάδων / πλήθος ΑΡΙΘΜΩΝ) υπάρχουν λύσεις (πρώτη μετά το 1 το 199981). Αν διαιρούσαμε με το πλήθος ΨΗΦΙΩΝ, όπως στα παραδείγματα, η ερώτηση θα ήταν τετριμμένη: για n≥2 υπάρχει ψηφίο ≠1, άρα μ.ο. <1. (Και https://programmingpraxis.com/2012/06/15/counting-ones/ : f(n)=n → 199981.)

OLD:
```
<mfrac><mn>4</mn><mn>12</mn></mfrac><mo>=</mo><mfrac><mn>1</mn><mn>3</mn></mfrac>
```
NEW:
```
<mfrac><mn>4</mn><mn>11</mn></mfrac>
```
Evidence: python: μονάδες στους 1..n διά n: n=2→1/2, n=11→4/11. Με τον ορισμό της ανάρτησης (πλήθος μονάδων / πλήθος ΑΡΙΘΜΩΝ) υπάρχουν λύσεις (πρώτη μετά το 1 το 199981). Αν διαιρούσαμε με το πλήθος ΨΗΦΙΩΝ, όπως στα παραδείγματα, η ερώτηση θα ήταν τετριμμένη: για n≥2 υπάρχει ψηφίο ≠1, άρα μ.ο. <1. (Και https://programmingpraxis.com/2012/06/15/counting-ones/ : f(n)=n → 199981.)

OLD:
```
\frac{4}{12} = \frac{1}{3}
```
NEW:
```
\frac{4}{11}
```
Evidence: python: μονάδες στους 1..n διά n: n=2→1/2, n=11→4/11. Με τον ορισμό της ανάρτησης (πλήθος μονάδων / πλήθος ΑΡΙΘΜΩΝ) υπάρχουν λύσεις (πρώτη μετά το 1 το 199981). Αν διαιρούσαμε με το πλήθος ΨΗΦΙΩΝ, όπως στα παραδείγματα, η ερώτηση θα ήταν τετριμμένη: για n≥2 υπάρχει ψηφίο ≠1, άρα μ.ο. <1. (Και https://programmingpraxis.com/2012/06/15/counting-ones/ : f(n)=n → 199981.)

## 28 — Ρωμαϊκοί αριθμοί
OLD:
```
Τα Ρωμαϊκά αριθμητικά αποτελούν ένα
```
NEW:
```
Οι ρωμαϊκοί αριθμοί αποτελούν ένα
```
Evidence: Ορολογία, όπως στην υπόλοιπη ανάρτηση και στον τίτλο· συμφωνεί και με το «Βασίζονται».

OLD:
```
Το σύστημα αυτό καθιερώθηκε γύρω στο <strong data-end="576" data-start="564">500 π.Χ.</strong>, και χρησιμοποιήθηκε
```
NEW:
```
Το σύστημα αυτό προέρχεται από τα ετρουσκικά αριθμητικά σύμβολα και χρησιμοποιήθηκε
```
Evidence: https://en.wikipedia.org/wiki/Roman_numerals (raw): "The Roman numerals, in particular, are directly derived from the Etruscan number symbols" και "due to the scarcity of surviving examples, the origins of the system are obscure and there are several competing theories" — καμία χρονολογία 500 π.Χ.

OLD:
```
Το σύστημα αποφεύγει την επανάληψη
```
NEW:
```
Η σημερινή τυποποιημένη γραφή αποφεύγει την επανάληψη
```
Evidence: Οι αρχαίοι έγραφαν και IIII, VIIII. https://en.wikipedia.org/wiki/Roman_numerals (raw): "While subtractive notation for 4, 40, and 400 … is the modern standard, additive notation to represent these numbers (IIII, XXXX, and CCCC)…"· το ίδιο λέει η ανάρτηση nu2 2346048489860960217.

OLD:
```
<strong data-end="1267" data-start="1242">τρεις φορές στη σειρά</strong>.
```
NEW:
```
<strong data-end="1267" data-start="1242">τρεις φορές στη σειρά</strong>· στην αρχαιότητα όμως συναντάμε συχνά και μορφές όπως IIII ή VIIII, και το IIII υπάρχει ακόμη σε πολλά ρολόγια.
```
Evidence: https://en.wikipedia.org/wiki/Roman_numerals (raw): "Modern clock faces that use Roman numerals still very often use IIII for four o'clock"· Καίσαρας: "Atuatucos XVIIII milia".

OLD:
```
<div class="sticky end-(--thread-content-margin) h-0 self-end select-none"><div class="absolute end-0 flex items-end"><span data-state="closed"><button class="bg-token-bg-primary hover:bg-token-bg-tertiary text-token-text-secondary my-1 rounded-sm p-1 transition-opacity group-[:not(:hover):not(:focus-within)]:pointer-events-none group-[:not(:hover):not(:focus-within)]:opacity-0"><svg class="icon-md-heavy" fill="none" height="24" viewbox="0 0 24 24" width="24" xmlns="http://www.w3.org/2000/svg"><path clip-rule="evenodd" d="M7 5C7 3.34315 8.34315 2 10 2H19C20.6569 2 22 3.34315 22 5V14C22 15.6569 20.6569 17 19 17H17V19C17 20.6569 15.6569 22 14 22H5C3.34315 22 2 20.6569 2 19V10C2 8.34315 3.34315 7 5 7H7V5ZM9 7H14C15.6569 7 17 8.34315 17 10V15H19C19.5523 15 20 14.5523 20 14V5C20 4.44772 19.5523 4 19 4H10C9.44772 4 9 4.44772 9 5V7ZM5 9C4.44772 9 4 9.44772 4 10V19C4 19.5523 4.44772 20 5 20H14C14.5523 20 15 19.5523 15 19V10C15 9.44772 14.5523 9 14 9H5Z" fill-rule="evenodd" fill="currentColor"></path></svg></button></span></div></div>
```
NEW:
```

```
Evidence: Ορατό υπόλειμμα του ChatGPT: κουμπί «αντιγραφή πίνακα» (button + svg) (γι' αυτό το OLD είναι μεγάλο).

OLD:
```
ή <strong data-end="1588" data-start="1571">δεκαδική βάση</strong>.
```
NEW:
```
ή <strong data-end="1588" data-start="1571">θεσιακή αξία ψηφίων</strong>.
```
Evidence: Το σύστημα ΕΙΝΑΙ δεκαδικό (I, X, C, M)· δεν είναι θεσιακό. https://en.wikipedia.org/wiki/Roman_numerals (raw): "Roman numerals use different symbols for each power of ten, and there is no zero symbol, in contrast with the place value notation of Arabic numerals".

OLD:
```
Στον 13ο αιώνα, οι
```
NEW:
```
Οι
```
Evidence: https://en.wikipedia.org/wiki/Roman_numerals (raw): "By the 11th century, Arabic numerals had been introduced into Europe from al-Andalus … Roman numerals, however, proved very persistent, remaining in common use in the West well into the 14th and 15th centuries".

OLD:
```
του <strong data-end="2018" data-start="2004">Φιμπονάτσι</strong>— άρχισαν να επικρατούν,
```
NEW:
```
του <strong data-end="2018" data-start="2004">Φιμπονάτσι</strong> (1202)— έγιναν γνωστοί στην Ευρώπη και από τον 14ο αιώνα άρχισαν σταδιακά να επικρατούν,
```
Evidence: https://en.wikipedia.org/wiki/Roman_numerals (raw): "From the 14th century on, Roman numerals began to be replaced by the positional Hindu–Arabic numeral system; however, this process was gradual".

OLD:
```
(π.χ. Ιωάννης Παύλος Β', Ερρίκος Η΄)
```
NEW:
```
(π.χ. John Paul II, Henry VIII· στα ελληνικά γράφουμε συνήθως με ελληνική αρίθμηση: Ιωάννης Παύλος Β΄, Ερρίκος Η΄)
```
Evidence: Τα Β΄, Η΄ είναι ελληνικοί, όχι ρωμαϊκοί αριθμοί (https://en.wikipedia.org/wiki/Greek_numerals). https://en.wikipedia.org/wiki/Roman_numerals (raw): "monarchs and popes, e.g. Elizabeth II of the United Kingdom, Pope Leo XIV".

## 29 — Αριθμός του Πλάτωνα
OLD:
```
Ορίστε το περίφημο απόσπασμα:
```
NEW:
```
Ορίστε το περίφημο απόσπασμα (Πολιτεία 546b–c, σε απόδοση της αγγλικής μετάφρασης του Paul Shorey):
```
Evidence: https://en.wikipedia.org/wiki/Plato%27s_number (raw): μετάφραση Paul Shorey, 546b–c: "whereof a basal four-thirds wedded to the pempad yields two harmonies at the third augmentation, the one the product of equal factors taken one hundred times, the other of equal length one way but oblong, -one dimension of a hundred numbers determined by the rational diameters of the pempad lacking one in each case, or of the irrational lacking two".

OLD:
```
καθιστούν όλα τα πράγματα συνομιλήσιμα και συμβατά μεταξύ τους
```
NEW:
```
καθιστούν όλα τα πράγματα προσήγορα και σύμμετρα μεταξύ τους
```
Evidence: https://en.wikipedia.org/wiki/Plato%27s_number (raw): "render all things conversable and commensurable with one another" (commensurable = σύμμετρα).

OLD:
```
ένα βασικό τέσσερα τρίτα, συνδεδεμένο με το πέμπδιο,
```
NEW:
```
ένας βασικός λόγος τέσσερα προς τρία, συζευγμένος με την πεμπάδα,
```
Evidence: Η λέξη «πέμπδιο» δεν υπάρχει. https://en.wikipedia.org/wiki/Plato%27s_number (raw): μετάφραση Paul Shorey, 546b–c: "whereof a basal four-thirds wedded to the pempad yields two harmonies at the third augmentation, the one the product of equal factors taken one hundred times, the other of equal length one way but oblong, -one dimension of a hundred numbers determined by the rational diameters of the pempad lacking one in each case, or of the irrational lacking two".

OLD:
```
προς τη μία κατεύθυνση αλλά ορθογώνια –
```
NEW:
```
προς τη μία κατεύθυνση αλλά επιμήκης –
```
Evidence: https://en.wikipedia.org/wiki/Plato%27s_number (raw): μετάφραση Paul Shorey, 546b–c: "whereof a basal four-thirds wedded to the pempad yields two harmonies at the third augmentation, the one the product of equal factors taken one hundred times, the other of equal length one way but oblong, -one dimension of a hundred numbers determined by the rational diameters of the pempad lacking one in each case, or of the irrational lacking two".

OLD:
```
από τις ρητές διαμέτρους του πέμπδιου, που λείπει ένα σε κάθε περίπτωση, ή του άρρητου που λείπουν δύο
```
NEW:
```
από τις ρητές διαμέτρους της πεμπάδας, μειωμένες κατά ένα η καθεμία, ή από τις άρρητες, μειωμένες κατά δύο
```
Evidence: https://en.wikipedia.org/wiki/Plato%27s_number (raw): μετάφραση Paul Shorey, 546b–c: "whereof a basal four-thirds wedded to the pempad yields two harmonies at the third augmentation, the one the product of equal factors taken one hundred times, the other of equal length one way but oblong, -one dimension of a hundred numbers determined by the rational diameters of the pempad lacking one in each case, or of the irrational lacking two".

OLD:
```
μπορεί να σχηματιστεί από τους τρεις μικρότερους κύβους πλευράς 3, 4 και 5.
```
NEW:
```
μπορεί να σχηματιστεί από τους τρεις μικρότερους κύβους πλευράς 3, 4 και 5, αν κόψουμε τους δύο μικρότερους σε κατάλληλα κομμάτια.
```
Evidence: Εικόνα 29_01: ο κύβος 5³ μένει ολόκληρος, οι 3³ και 4³ είναι κομμένοι. Ολόκληροι δεν χωρούν: 5+4 > 6 και 5+3 > 6.

OLD:
```
χωράνε ακριβώς μέσα στον κύβο
```
NEW:
```
γεμίζουν ακριβώς, μετά το κόψιμο, τον κύβο
```
Evidence: Όπως παραπάνω.

OLD:
```
Ακόμη και ο Κικέρων, μεταφράζοντας το έργο του Πλάτωνα στα λατινικά, παραδέχτηκε πως <strong data-end="2858" data-start="2826">«το ζήτημα παραμένει ασαφές»</strong>.
```
NEW:
```
Ακόμη και ο Κικέρων, σε επιστολή του προς τον Αττικό (VII.13), έγραψε για ένα αίνιγμα που δεν κατάλαβε ότι είναι <strong data-end="2858" data-start="2826">«πιο σκοτεινό κι από τον αριθμό του Πλάτωνα»</strong>.
```
Evidence: Το παράθεμα της ανάρτησης δεν υπάρχει. http://www.thelatinlibrary.com/cicero/att7.shtml (Att. VII.13): "aenigma [Oppiorum ex Velia] plane non intellexi; est enim numero Platonis obscurius."

OLD:
```
3^3</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord"><span class="mord">3</span><span class="msupsub"><span class="vlist-t"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="sizing reset-size6 size3 mtight"><span class="mord mtight">3</span></span></span></span></span></span></span></span></span></span>
```
NEW:
```
3^3</annotation></semantics></math></span></span>
```
Evidence: Διπλό υπόλειμμα KaTeX (span katex-html): χωρίς το CSS του KaTeX εμφανίζεται δεύτερη φορά ως «33» δίπλα στο 3³.

OLD:
```
4^3</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord"><span class="mord">4</span><span class="msupsub"><span class="vlist-t"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="sizing reset-size6 size3 mtight"><span class="mord mtight">3</span></span></span></span></span></span></span></span></span></span>
```
NEW:
```
4^3</annotation></semantics></math></span></span>
```
Evidence: Διπλό υπόλειμμα KaTeX (span katex-html): χωρίς το CSS του KaTeX εμφανίζεται δεύτερη φορά ως «43» δίπλα στο 4³.

OLD:
```
5^3</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord"><span class="mord">5</span><span class="msupsub"><span class="vlist-t"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="sizing reset-size6 size3 mtight"><span class="mord mtight">3</span></span></span></span></span></span></span></span></span></span>
```
NEW:
```
5^3</annotation></semantics></math></span></span>
```
Evidence: Διπλό υπόλειμμα KaTeX (span katex-html): χωρίς το CSS του KaTeX εμφανίζεται δεύτερη φορά ως «53» δίπλα στο 5³.

OLD:
```
6^3</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord"><span class="mord">6</span><span class="msupsub"><span class="vlist-t"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="sizing reset-size6 size3 mtight"><span class="mord mtight">3</span></span></span></span></span></span></span></span></span></span>
```
NEW:
```
6^3</annotation></semantics></math></span></span>
```
Evidence: Διπλό υπόλειμμα KaTeX (span katex-html): χωρίς το CSS του KaTeX εμφανίζεται δεύτερη φορά ως «63» δίπλα στο 6³.

## 30 — Το 7 στην Παλαιά Διαθήκη
OLD:
```
Οι Ισραηλίτες, κατά εντολή του Θεού, περικυκλώνουν την Ιεριχώ επί <strong data-end="1469" data-start="1457">7 ημέρες</strong>, και την
```
NEW:
```
Οι Ισραηλίτες, κατ’ εντολή του Θεού, κάνουν τον γύρο της Ιεριχούς μία φορά την ημέρα επί έξι ημέρες, και την
```
Evidence: https://bible-api.com (WEB) Joshua 6:3-4: "going around the city once. You shall do this six days… On the seventh day, you shall march around the city seven times".

OLD:
```
Το καθαρτήριο των ημερών
```
NEW:
```
Οι ημέρες του καθαρισμού
```
Evidence: Λευιτικό 12:4 «days of her purifying»· «καθαρτήριο» είναι άλλη έννοια (purgatory).

OLD:
```
Μετά τον τοκετό, μια γυναίκα
```
NEW:
```
Μετά τη γέννηση αγοριού, μια γυναίκα
```
Evidence: https://bible-api.com (WEB) Leviticus 12:2-5: "bears a male child, then she shall be unclean seven days … But if she bears a female child, then she shall be unclean two weeks".

OLD:
```
(Λευιτικό 12:2).
```
NEW:
```
(Λευιτικό 12:2)· μετά τη γέννηση κοριτσιού, για δύο εβδομάδες (12:5).
```
Evidence: Όπως παραπάνω.

OLD:
```
Ο λύχνος με τις 7 λυχνίες
```
NEW:
```
Η λυχνία με τους 7 λύχνους
```
Evidence: https://bible-api.com (WEB) Exodus 25:31-37: "You shall make a lamp stand (λυχνία) … You shall make its lamps (λύχνους) seven". Οι όροι ήταν αντεστραμμένοι.

OLD:
```
<strong data-end="1808" data-start="1795">7 λυχνίες</strong>
```
NEW:
```
<strong data-end="1808" data-start="1795">7 λύχνους</strong>
```
Evidence: Όπως παραπάνω.

OLD:
```
περιγράφονται τα <strong data-end="2534" data-start="2506">επτά πνεύματα του Κυρίου</strong>:
```
NEW:
```
περιγράφονται, κατά τη μετάφραση των Εβδομήκοντα, τα <strong data-end="2534" data-start="2506">επτά πνεύματα του Κυρίου</strong> (το εβραϊκό κείμενο αναφέρει έξι ιδιότητες, χωρίς την ευσέβεια):
```
Evidence: Verbum Vitae 2025 (https://czasopisma.kul.pl/index.php/vv/article/download/18690/16334), σύνοψη αναζήτησης: το εβραϊκό έχει έξι, οι Ο΄ τα κάνουν επτά. LXX (en.katabiblon.com, Is 11): «πνεῦμα γνώσεως καὶ εὐσεβείας· ἐμπλήσει αὐτὸν πνεῦμα φόβου Θεοῦ»· εβραϊκό (WEB): "wisdom and understanding … counsel and might … knowledge and of the fear of Yahweh".

OLD:
```
🔚&nbsp;</h2>
```
NEW:
```
Συμπέρασμα</h2>
```
Evidence: Επικεφαλίδα χωρίς κείμενο.

## 32 — 2025-αριθμοί
OLD:
```
$30+25=55$, και $55^2=3025$ ⇒ ✅ 3025 είναι 2025-αριθμός
```
NEW:
```
<li><p>$30+25=55$, και $55^2=3025$ ⇒ ✅ 3025 είναι 2025-αριθμός</p></li>
```
Evidence: Κείμενο μέσα σε <ul> έξω από <li> (σπασμένη λίστα).

OLD:
```
<mn>99, αλλά&nbsp;</mn></mrow></semantics></math></span></span>
```
NEW:
```
<mn>99</mn></mrow></semantics></math></span></span> και 
```
Evidence: Ελληνικό κείμενο μέσα σε MathML.

OLD:
```
<mn>9801 όχι το αντίστροφο → 9801 δεν είναι 2025-αριθμός</mn></mrow></semantics></math></span></span>
```
NEW:
```
<mn>9801</mn></mrow></semantics></math></span></span>, όμως η ένωση των ψηφίων του 98 και του 1 είναι το 981 και όχι το 9801 → το 9801 δεν είναι 2025-αριθμός
```
Evidence: https://projecteuler.net/problem=932 (από εκεί προέρχεται το πρόβλημα): "Note $9801$ is not a $2025$-number because the concatenation of $98$ and $1$ is $981$." Το «όχι το αντίστροφο» δεν εξηγούσε τίποτα.

## 33 — 2520
OLD:
```
$1, 2, 3, ..., 10.$
```
NEW:
```
$1, 2, 3, \ldots, 10$.
```
Evidence: Στίξη μέσα στον τύπο. python: lcm(1..10)=2520· και οι 10 διαιρέσεις της εικόνας σωστές.

## DUP 0 23
KEEP 0 (2107667816507783748) / DELETE 23 (2298926777219893291). Ίδιο ακριβώς περιεχόμενο (144=12², ψηφία τετράγωνα, 1+4+4=9, 441=21²)· το #0 έχει επιπλέον το «12ος Fibonacci» και ερώτηση. Το #23 δεν προσθέτει τίποτα (οι αριθμοί του είναι σωστοί).

## DUP 22 nu1
KEEP 7737690356294529247 (nu1, «Ευτυχισμένοι αριθμοί: Το μαθηματικό παιχνίδι που καταλήγει στο 1») / DELETE 22 (1556077673372378662). Ίδιος ορισμός και ίδιο παράδειγμα (19→82→68→100→1)· η nu1 έχει επιπλέον τον κύκλο του 4, τους πρώτους όρους, άσκηση και πηγές. Το #22 δεν έχει λάθος, αν ο ιδιοκτήτης θέλει να μείνει.

## TITLE 17: Το 91 ως άθροισμα τεσσάρων τετραγώνων με πέντε διαφορετικούς τρόπους
## TITLE 18: Τα σύνολα αριθμών N, Z, D, Q, R και C: Από τους φυσικούς μέχρι τους μιγαδικούς
## TITLE 19: Το άθροισμα των κύβων 2³ + 3³ + 4³ + … + 9³: Ποιο έτος προκύπτει;
## TITLE 20: Τετραγωνικές ρίζες των 121, 12321, 1234321, …: Η πυραμίδα με τους άσσους
## TITLE 21: Σταθερά του Ramanujan e^(π√163): Γιατί είναι σχεδόν ακέραιος αριθμός
## TITLE 22: Ευτυχείς και δυστυχείς αριθμοί: Το άθροισμα τετραγώνων των ψηφίων και το 19
## TITLE 23: Τέλεια τετράγωνα στον αριθμό 144: Τα ψηφία, το άθροισμά τους και το 441
## TITLE 24: Γιατί το μηδέν μοιάζει με το γράμμα Ο: Η ιστορία του συμβόλου 0
## TITLE 25: Αριθμός 545: Όποιο ψηφίο κι αν αλλάξεις, δεν διαιρείται ποτέ με το 11
## TITLE 26: Ποιος είναι ο μεγαλύτερος αριθμός που γράφεται με μόνο τρία ψηφία;
## TITLE 27: Πόσες φορές εμφανίζεται το ψηφίο 1 από το 1 έως το n; Ισορροπημένοι αριθμοί
## TITLE 28: Ρωμαϊκοί αριθμοί: Προέλευση, τα επτά σύμβολα I, V, X, L, C, D, M και κανόνες γραφής
## TITLE 29: Ο αριθμός του Πλάτωνα στην Πολιτεία: Το 216 και η ισότητα 3³ + 4³ + 5³ = 6³
## TITLE 30: Ο αριθμός 7 στην Παλαιά Διαθήκη: Δημιουργία, Ιεριχώ, επτάφωτη λυχνία, Ιωβηλαίο
## TITLE 31: Η ισότητα 567² = 321489 χρησιμοποιεί όλα τα ψηφία 1 έως 9 από μία φορά
## TITLE 32: Αριθμοί όπως 2025 = (20 + 25)²: Πόσο είναι το άθροισμα όσων έχουν έως 16 ψηφία;
## TITLE 33: Ο αριθμός 2520: Ο μικρότερος που διαιρείται με όλους από το 1 έως το 10

## UNVERIFIED
- 27: η πηγή του προβλήματος δεν βρέθηκε (WebSearch: olympiad "average number of ones" balanced 1..n, 199981). Η διόρθωση στηρίζεται στην ασυμφωνία ορισμού–παραδειγμάτων και στον υπολογισμό. Αν η πηγή μετρά ανά ψηφίο, τα αρχικά παραδείγματα είναι σωστά αλλά η ερώτηση γίνεται τετριμμένη.
- 25: η πηγή του προβλήματος δεν βρέθηκε (WebSearch). Η ιδιότητα του 545 επαληθεύτηκε για όλες τις αντικαταστάσεις· είναι ο μόνος τέτοιος αριθμός κάτω από το 10000 και δεν υπάρχει κανένας με 4 ή 6 ψηφία.
- 21: παράθεμα Hardy, δεν βρέθηκε πουθενά → αφαιρείται.

## NOTES
- 21, εικόνα 21_00: ΛΑΘΟΣ δύο φορές. Γράφει e^√163 (λείπει το π) και 26253741264076744 (17 ψηφία, λείπει το 8 πριν από το τελικό 744: το σωστό είναι 262537412640768744, 18 ψηφία). Συνιστώ να αφαιρεθεί ή να αντικατασταθεί· το κείμενο έχει τους σωστούς τύπους. Εικόνα 21_01: το «=» είναι «≈» (διορθώθηκε στο κείμενο).
- 18, εικόνα: ο −13,333… είναι σε λάθος δακτύλιο (ℝ∖ℚ αντί ℚ)· προστέθηκε σημείωση στο κείμενο. Τα υπόλοιπα στοιχεία της εικόνας σωστά.
- 24, εικόνα: αγγλικές ετικέτες. Τα «Hebrew Zero» και «Egyptian Zero» δεν τα επιβεβαίωσα· δεν τα αναφέρει το κείμενο.
- 32: το πρόβλημα είναι το Project Euler 932. python: T(4)=5131 σωστό (81, 2025, 3025). Η παραπλήσια b03 4930410734473795691 (3025) δέχεται 98|01, άρα δίνει και το 9801· δεν υπάρχει αντίφαση, είναι άλλος ορισμός. Κρατάμε και τις δύο.
- 21 / nu4 7104620043039273812: ίδιος αριθμός, αλλά το #21 εξηγεί τη σχέση με τη j και δείχνει το άθροισμα 1280640 → κρατάμε και τις δύο.
- 20 / nu3 2241503858703115318 (Demlo): ίδια τετράγωνα, αλλά άλλη οπτική (ρίζες/εικόνα έναντι ιστορίας Kaprekar) → κρατάμε και τις δύο· θα βοηθούσε αμοιβαίος σύνδεσμος. Η a45 8568314436916834825 ζητά μόνο τη ρίζα.
- 28 / nu2 2346048489860960217: ίδιο θέμα, άλλο περιεχόμενο → κρατάμε και τις δύο.
- 33 / ta12 7664377193551597281: εκεί ζητείται το ΕΚΠ 1–20 → κρατάμε και τις δύο.
- 19, 22, 23, 25, 31: όλοι οι αριθμοί (κείμενο και εικόνες) σωστοί, καμία αλλαγή. 31: επίσης 854²=729316 είναι η μόνη άλλη τέτοια ισότητα με τριψήφιο (python).
- 28: ο σύνδεσμος britannica δίνει 403 σε bot (όχι νεκρός). Πίνακας 39/246/789/2421/1999 σωστός.
- 29: 216=3³+4³+5³=6³ και οι τιμές 1728, 3600, 5040, 8128, 17500, 760000, 12960000 συμφωνούν με τη Wikipedia.

## DESC
- 17: Το θεώρημα του Lagrange για τα τέσσερα τετράγωνα και οι πέντε τρόποι να γραφεί το 91 ως άθροισμα τεσσάρων τετραγώνων.
- 18: Τι περιέχει καθένα από τα έξι βασικά σύνολα αριθμών, με παραδείγματα, και πώς το καθένα περιέχεται στο επόμενο.
- 19: Υπολογίζουμε βήμα βήμα το άθροισμα των κύβων των αριθμών από το 2 έως το 9 και βρίσκουμε ένα γνωστό έτος.
- 20: Οι αριθμοί 1, 121, 12321, 1234321, … είναι τέλεια τετράγωνα και οι ρίζες τους γράφονται μόνο με το ψηφίο 1, μέχρι τους εννέα άσσους.
- 21: Ο αριθμός e^(π√163) απέχει λιγότερο από 10⁻¹² από ακέραιο· η εξήγηση βρίσκεται στους αριθμούς Heegner και στο j-αναλλοίωτο.
- 22: Τι είναι ευτυχής και τι δυστυχής αριθμός, με παράδειγμα το 19 και τα διαδοχικά αθροίσματα τετραγώνων των ψηφίων.
- 23: Το 144 είναι τετράγωνο, τα ψηφία του είναι τετράγωνα, το άθροισμά τους επίσης, όπως και ο αντίστροφός του, το 441.
- 24: Η διαδρομή του συμβόλου του μηδενός από τους Έλληνες αστρονόμους και τους Ινδούς μέχρι τους Άραβες και την ευρωπαϊκή τυπογραφία.
- 25: Αν στο 545 αλλάξουμε ένα οποιοδήποτε ψηφίο, δεν προκύπτει πολλαπλάσιο του 11. Υπάρχει τέτοιος αριθμός με άρτιο πλήθος ψηφίων;
- 26: Το ερώτημα που απασχόλησε τον C. A. Laisant το 1906 για τον μεγαλύτερο αριθμό με τρία ψηφία και το πλήθος των ψηφίων του.
- 27: Ισορροπημένος λέγεται ο n όταν οι αριθμοί από 1 έως n έχουν κατά μέσο όρο ένα ψηφίο 1. Είναι το 1 ο μοναδικός;
- 28: Η προέλευση των ρωμαϊκών αριθμών, τα επτά σύμβολα, η αφαιρετική γραφή, παραδείγματα μετατροπής και η σημερινή τους χρήση.
- 29: Το αινιγματικό χωρίο της Πολιτείας για τον «γεωμετρικό αριθμό», η ερμηνεία του ως 216 και οι άλλες τιμές που έχουν προταθεί.
- 30: Πού εμφανίζεται ο αριθμός 7 στην Παλαιά Διαθήκη: στη Δημιουργία, στην Ιεριχώ, στη λυχνία, στις εορτές, στο Ιωβηλαίο και στον Ησαΐα.
- 31: Στην ισότητα 567² = 321489 τα ψηφία από το 1 έως το 9 εμφανίζονται όλα, το καθένα ακριβώς μία φορά.
- 32: Πότε ένας αριθμός ισούται με το τετράγωνο του αθροίσματος των δύο μερών του, όπως τα 81, 2025 και 3025, και το ερώτημα για το T(16).
- 33: Το 2520 είναι το ελάχιστο κοινό πολλαπλάσιο των αριθμών από το 1 έως το 10 και διαιρείται ακριβώς με όλους τους.
