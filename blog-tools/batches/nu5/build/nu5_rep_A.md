## 0 — Αριθμός 144: Τετράγωνο με τετράγωνα ψηφία και ο 12
OLD:
```
(<b>o αριθμός των αγγέλων</b>) . Είναι
```
NEW:
```
. Είναι
```
Evidence: Το «o» είναι λατινικό· ο ισχυρισμός είναι αριθμολογικός, χωρίς μαθηματικό περιεχόμενο ή πηγή. Διορθώνεται και το κενό πριν από την τελεία.

OLD:
```
Υπάρχει άλλος τριψήφιος αριθμός που:
```
NEW:
```
Ποιοι άλλοι τριψήφιοι αριθμοί έχουν αυτές τις δύο ιδιότητες:
```
Evidence: python: τριψήφιοι με ψηφία στο {0,1,4,9} και άθροισμα ψηφίων τέλειο τετράγωνο: 100, 144, 400, 414, 441, 900. Το «υπάρχει άλλος» έχει ήδη απαντηθεί από το 441 της ίδιας ανάρτησης.

## 1 — Υπάρχει περιττός τέλειος αριθμός; Τι έχουν δείξει 
OLD:
```
<mn>1</mn></mrow></msup></mrow><annotation encoding="application/x-tex">2^{p-1}(2^p - 1)
```
NEW:
```
<mn>1</mn></mrow></msup><mo stretchy="false">(</mo><msup><mn>2</mn><mi>p</mi></msup><mo>−</mo><mn>1</mn><mo stretchy="false">)</mo></mrow><annotation encoding="application/x-tex">2^{p-1}(2^p - 1)
```
Evidence: Το ορατό MathML δείχνει μόνο 2^{p-1}, ενώ το annotation γράφει 2^{p-1}(2^p - 1). python: 2^(p-1)(2^p-1) τέλειος για p=2,3,5,7,13.

OLD:
```
$6,28,496,8.128,33.550.336,...$
```
NEW:
```
$6,\ 28,\ 496,\ 8128,\ 33550336,\ \ldots$
```
Evidence: python sigma(n)-n==n: 6, 28, 496, 8128, 33550336 όλοι True. Το κόμμα χωρίς κενό μαζί με την τελεία χιλιάδων διαβάζεται σαν δεκαδικός.

OLD:
```
απέδειξε ήδη από την αρχαιότητα ότι αν ο αριθμός&nbsp;
```
NEW:
```
απέδειξε ήδη από την αρχαιότητα ότι ο αριθμός&nbsp;
```
Evidence: Βλ. επόμενη διόρθωση.

OLD:
```
&nbsp;είναι ακέραιος, όπου το 
```
NEW:
```
&nbsp;είναι τέλειος, όταν το 
```
Evidence: «Αν ο 2^{p-1}(2^p-1) είναι ακέραιος» δεν είναι υπόθεση (ισχύει πάντα). Wikipedia Perfect number: "Euclid showed that if 2^p-1 is prime then 2^{p-1}(2^p-1) is perfect" https://en.wikipedia.org/w/index.php?title=Perfect_number&action=raw

OLD:
```
>πρώτος του Μερσέν</strong>, τότε ο αριθμός αυτός είναι τέλειος. Ο 
```
NEW:
```
>πρώτος του Μερσέν</strong>. Ο 
```
Evidence: Συνέχεια της προηγούμενης αναδιατύπωσης.

OLD:
```
Παρά <strong data-end="1232" data-start="1154">εκτεταμένες έρευνες που έχουν εξετάσει αριθμούς μέχρι και το 
```
NEW:
```
Με <strong data-end="1232" data-start="1154">υπολογισμούς που αποκλείουν κάθε περιττό τέλειο αριθμό μέχρι και το 
```
Evidence: MathWorld, Odd Perfect Number: "Ochem and Rao (2012) proved that an odd perfect number must exceed 10^(1500), and a subsequent extension of their computation raised this bound to 10^(2200) (Ochem 2026)". https://mathworld.wolfram.com/OddPerfectNumber.html Δεν εξετάστηκαν ένας ένας οι αριθμοί· αποδείχθηκε κάτω φράγμα.

OLD:
```
(δηλαδή αριθμούς με περισσότερα από 2.200 ψηφία!)
```
NEW:
```
(αν υπάρχει, θα έχει περισσότερα από 2.200 ψηφία)
```
Evidence: MathWorld, Odd Perfect Number: "Ochem and Rao (2012) proved that an odd perfect number must exceed 10^(1500), and a subsequent extension of their computation raised this bound to 10^(2200) (Ochem 2026)". https://mathworld.wolfram.com/OddPerfectNumber.html Το 10^2200 έχει 2201 ψηφία.

OLD:
```
, με ιστορία που ξεπερνά τα 
```
NEW:
```
. Οι ίδιοι οι τέλειοι αριθμοί μελετώνται εδώ και περισσότερα από 
```
Evidence: MathWorld: "In a 1638 letter to Mersenne, Descartes ... among the first to consider the existence of odd perfect numbers". Τα 2.000+ χρόνια αφορούν τους τέλειους αριθμούς (Ευκλείδης, περ. 300 π.Χ.), όχι το ερώτημα για τους περιττούς.

OLD:
```
κατάλληλων διαιρετών
```
NEW:
```
γνήσιων διαιρετών
```
Evidence: Κατά λέξη μετάφραση του proper divisors· ο ελληνικός όρος είναι «γνήσιοι διαιρέτες» (όπως γράφει και το #6 του ίδιου πακέτου).

## 2 — (υπάρχων τίτλος)
OLD:
```
 - 2"/></a></div><p></p>
</article>
```
NEW:
```
 - 2"/></a></div><p></p>
<p>Όταν αντιστρέψουμε τα ψηφία του αριθμού, αντιστρέφονται και τα ψηφία του τετραγώνου του:</p>
<p>\[\begin{aligned}102^2&amp;=10404 &amp; 201^2&amp;=40401\\103^2&amp;=10609 &amp; 301^2&amp;=90601\\112^2&amp;=12544 &amp; 211^2&amp;=44521\\113^2&amp;=12769 &amp; 311^2&amp;=96721\\1012^2&amp;=1024144 &amp; 2101^2&amp;=4414201\\1112^2&amp;=1236544 &amp; 2111^2&amp;=4456321\\1212^2&amp;=1468944 &amp; 2121^2&amp;=4498641\\2012^2&amp;=4048144 &amp; 2102^2&amp;=4418404\end{aligned}\]</p>
</article>
```
Evidence: Μεταγραφή της εικόνας (8 ζεύγη). python: και τα 16 τετράγωνα σωστά, str(a²)[::-1]==str(rev(a)²) True σε όλα.

## 3 — Αριθμοί Μινχάουζεν: Γιατί 3435 = 3³ + 4⁴ + 3³ + 5⁵
OLD:
```
Στη βάση 10 υπάρχει μόνο ένας πραγματικά "μεγάλος", ο 3435.
```
NEW:
```
Στη βάση 10 ο πιο γνωστός είναι ο 3435.
```
Evidence: MathWorld, Münchhausen Number: "Under the alternative convention 0^0=0, there are exactly four: 0, 1, 3435, and 438579088 (OEIS A046253)". https://mathworld.wolfram.com/MuenchhausenNumber.html. Και python, εξαντλητικά έως 10 ψηφία: [0, 1, 3435, 438579088].

OLD:
```
Και αυτοί είναι <strong data-end="1187" data-start="1163">οι μόνοι στη βάση 10</strong>.
```
NEW:
```
Με τη σύμβαση \(0^0=0\), στη βάση 10 υπάρχουν ακόμη μόνο ο 0 και ο 438579088. Αν δεχτούμε \(0^0=1\), μένουν <strong>μόνο ο 1 και ο 3435</strong>.
```
Evidence: MathWorld, Münchhausen Number: "Under the alternative convention 0^0=0, there are exactly four: 0, 1, 3435, and 438579088 (OEIS A046253)". https://mathworld.wolfram.com/MuenchhausenNumber.html. Και python, εξαντλητικά έως 10 ψηφία: [0, 1, 3435, 438579088]. Και: "Under the convention 0^0=1 ... the only decimal Münchhausen numbers are 1 and 3435".

OLD:
```
υπάρχουν αριθμοί όπως ο <code data-end="1395" data-start="1390">343</code> (σε βάση 5), που αν τον μετατρέψουμε σε δεκαδικό και εφαρμόσουμε τον κανόνα, ισχύει το κριτήριο Μινχάουζεν.
```
NEW:
```
ο \(103_5\) (δηλαδή ο 28) και ο \(2024_5\) (δηλαδή ο 264): \(1^1+0^0+3^3=1+0+27=28\) και \(2^2+0^0+2^2+4^4=4+0+4+256=264\).
```
Evidence: python: 343 (βάση 5) = 98, ενώ 3^3+4^4+3^3 = 310, άρα το παράδειγμα είναι λάθος. Εξαντλητικά στη βάση 5 με 0^0=0: 0, 1, 28 (103), 264 (2024). Με 0^0=1 μόνο ο 1 (OEIS A166623).

OLD:
```
<li data-end="1632" data-start="1504">
<p data-end="1632" data-start="1506" style="text-align: justify;">Το φαινόμενο σχετίζεται στενά με την <em data-end="1579" data-start="1543">ψηφιακή ανάλυση σε διάφορες βάσεις</em> και την έννοια της <strong data-end="1618" data-start="1599">υπερ-ταυτότητας</strong> ενός αριθμού.</p>
</li>
```
NEW:
```
<li>
<p>Στη <strong>βάση 6</strong>, ο \(22352_6\) (δηλαδή ο 3164): \(2^2+2^2+3^3+5^5+2^2=4+4+27+3125+4=3164\).</p>
</li>
```
Evidence: Η «υπερ-ταυτότητα αριθμού» δεν βρέθηκε ως μαθηματικός όρος· αντικαθίσταται με πραγματικό παράδειγμα. python: 22352 (βάση 6)=3164, άθροισμα 3164. OEIS A166623, γραμμή βάσης 6: 1, 3164, 3416.

OLD:
```
, έναν μυθικό χαρακτήρα γνωστό
```
NEW:
```
, έναν λογοτεχνικό ήρωα (εμπνευσμένο από υπαρκτό Γερμανό ευγενή του 18ου αιώνα) γνωστό
```
Evidence: Wikipedia Baron Munchausen: "a fictional German nobleman created by ... Rudolf Erich Raspe ... loosely based on Hieronymus Karl Friedrich Freiherr von Münchhausen" (1720–1797) https://en.wikipedia.org/w/index.php?title=Baron_Munchausen&action=raw

## 4 — (υπάρχων τίτλος)
OLD:
```
 - 1"/></div><p></p>
</article>
```
NEW:
```
 - 1"/></div><p></p>
<p>Αριθμοί που η κυβική τους ρίζα ισούται με το άθροισμα των ψηφίων τους:</p>
<p>\[\begin{aligned}\sqrt[3]{0}&amp;=0\\\sqrt[3]{1}&amp;=1\\\sqrt[3]{512}&amp;=5+1+2=8\\\sqrt[3]{4913}&amp;=4+9+1+3=17\\\sqrt[3]{5832}&amp;=5+8+3+2=18\\\sqrt[3]{17576}&amp;=1+7+5+7+6=26\\\sqrt[3]{19683}&amp;=1+9+6+8+3=27\end{aligned}\]</p>
</article>
```
Evidence: Μεταγραφή της εικόνας. python: n³ με άθροισμα ψηφίων n: 0, 1, 512, 4913, 5832, 17576, 19683 (αυτοί ακριβώς).

## 5 — Αριθμός του Graham: Πώς ορίζεται με τα βέλη του Kn
OLD:
```
εμφανίζεται ένας αριθμός τόσο μεγάλος, που αργότερα έγινε διάσημος ως:
```
NEW:
```
χρειάζεται ένα άνω φράγμα. Σε αδημοσίευτη εργασία του ο Graham χρησιμοποίησε ως φράγμα έναν αριθμό που παρουσίασε ο Martin Gardner στο Scientific American το 1977 και έγινε διάσημος ως:
```
Evidence: Wikipedia Graham's number https://en.wikipedia.org/w/index.php?title=Graham%27s_number&action=raw: "This weaker upper bound for the problem, attributed to an unpublished work of Graham, was eventually published and named by Martin Gardner in Scientific American in November 1977". Δεν βρίσκεται στο άρθρο των Graham–Rothschild του 1971.

OLD:
```
Το 1971, ο Αριθμός
```
NEW:
```
Το 1980, ο Αριθμός
```
Evidence: Wikipedia Graham's number https://en.wikipedia.org/w/index.php?title=Graham%27s_number&action=raw: "The number was described in the 1980 Guinness Book of World Records".

OLD:
```
ο μεγαλύτερος αριθμός που χρησιμοποιήθηκε ποτέ σε μια μαθηματική απόδειξη
```
NEW:
```
ο μεγαλύτερος αριθμός που είχε χρησιμοποιηθεί ως τότε σε μαθηματική απόδειξη
```
Evidence: Wikipedia Graham's number https://en.wikipedia.org/w/index.php?title=Graham%27s_number&action=raw: "At the time of its introduction, it was the largest specific positive integer ever to have been used in a published mathematical proof."

OLD:
```
Είναι <strong data-end="1439" data-start="1424">απαραίτητος</strong> στην απόδειξη
```
NEW:
```
Χρησιμοποιήθηκε ως <strong>άνω φράγμα</strong> στην απόδειξη
```
Evidence: Wikipedia Graham's number https://en.wikipedia.org/w/index.php?title=Graham%27s_number&action=raw: "smaller upper bounds on the Ramsey theory problem from which Graham's number was derived have since been proven to be valid" (Lavrov, Lee, Mackey 2014)· άρα όχι απαραίτητος.

OLD:
```
Η <strong data-end="2038" data-start="1995">μόνη πρακτική μέθοδος αναπαράστασής του</strong> είναι μέσω
```
NEW:
```
Ένας <strong>πρακτικός τρόπος να τον περιγράψουμε</strong> είναι μέσω
```
Evidence: Wikipedia Graham's number https://en.wikipedia.org/w/index.php?title=Graham%27s_number&action=raw: "explicitly given by computable recursive formulas using Knuth's up-arrow notation or equivalent" - όχι μόνο έτσι.

OLD:
```
<strong data-end="2328" data-start="2304">χρωματισμό των ακμών</strong> ενός υπερκύβου –
```
NEW:
```
<strong data-end="2328" data-start="2304">χρωματισμό των ακμών</strong> του πλήρους γράφου που ενώνει ανά δύο τις κορυφές ενός υπερκύβου –
```
Evidence: Wikipedia Graham's number https://en.wikipedia.org/w/index.php?title=Graham%27s_number&action=raw: "Connect each pair of geometric vertices of an n-dimensional hypercube to obtain a complete graph on 2^n vertices. Colour each of the edges ... red or blue."

OLD:
```
χρειάζεται... τον αριθμό του Graham.
```
NEW:
```
ο Graham χρησιμοποίησε ως άνω φράγμα τον αριθμό που πήρε το όνομά του. Από τότε έχουν αποδειχθεί πολύ μικρότερα φράγματα.
```
Evidence: Wikipedia Graham's number https://en.wikipedia.org/w/index.php?title=Graham%27s_number&action=raw: "This was reduced in 2014 via upper bounds on the Hales–Jewett number".

OLD:
```
Για να αποδείξει κανείς ότι 
```
NEW:
```
Για να αποδείξει ότι 
```
Evidence: Συμφωνία με το νέο υποκείμενο της πρότασης (Graham).

OLD:
```
Ο <strong data-end="2894" data-start="2871">μεγαλύτερος αριθμός</strong> που <strong data-end="2946" data-start="2899">χρησιμοποιήθηκε ποτέ σε πραγματική απόδειξη</strong>,
```
NEW:
```
Ο αριθμός που <strong>όταν παρουσιάστηκε ήταν ο μεγαλύτερος σε μαθηματική απόδειξη</strong>,
```
Evidence: Wikipedia Graham's number https://en.wikipedia.org/w/index.php?title=Graham%27s_number&action=raw: "Other specific integers (such as TREE(3)) known to be far larger than Graham's number have since appeared in many serious mathematical proofs".

## 6 — Τέλειοι αριθμοί από τον Ευκλείδη στον Φίλωνα: Το 6
OLD:
```
<mo stretchy="false"><br /></mo></mrow>
```
NEW:
```
<mo stretchy="false">(</mo><msup><mn>2</mn><mi>p</mi></msup><mo>−</mo><mn>1</mn><mo stretchy="false">)</mo></mrow>
```
Evidence: Το ορατό MathML δείχνει μόνο 2^{p-1} και ένα <br/>· το annotation γράφει 2^{p-1}(2^p - 1). python: ισχύει για p=2,3,5,7,13.

OLD:
```
33,550,336
```
NEW:
```
33.550.336
```
Evidence: Ελληνική μορφή χιλιάδων (όχι κόμμα). python: 33550336 τέλειος, True.

OLD:
```
φιλόσοφος του 1ου αιώνα π.Χ., θεωρούσε
```
NEW:
```
φιλόσοφος (περ. 20 π.Χ.–50 μ.Χ.), θεωρούσε
```
Evidence: Wikipedia Philo: "Philo of Alexandria (c. 20 BC – c. 50 AD)". https://en.wikipedia.org/w/index.php?title=Philo&action=raw

OLD:
```
που είναι ο δεύτερος τέλειος αριθμός.
```
NEW:
```
που είναι ο δεύτερος τέλειος αριθμός (στην πραγματικότητα σε περίπου 27,3 ημέρες).
```
Evidence: Φίλων, De opificio mundi 101: "The number seven when compounded of numbers beginning with the unit, makes eight-and-twenty, a perfect number ... calculated to reproduce the revolutions of the moon" (https://cts.perseids.org/read/greekLit/tlg0018/tlg001/1st1K-eng1/101-120). Wikipedia Orbit of the Moon: "27.322 days" (αστρικός μήνας).

## 7 — Αριθμοί που διαβάζονται ανάποδα: Τι είναι τα ambig
OLD:
```
69 ↔️ 96
```
NEW:
```
69 ↔️ 69 (ίδιο με στροφή 180°)</p>
</li>
<li>
<p style="text-align: justify;">66 ↔️ 99
```
Evidence: python, στροφή 180° (αντιστροφή σειράς και 6↔9): 69→69, 96→96, 66→99. Wikipedia Ambigram: "Like all strobogrammatic numbers, 69 is a natural rotational ambigram." Το 69→96 είναι λάθος. https://en.wikipedia.org/w/index.php?title=Ambigram&action=raw

## 8 — Εικασία των διδύμων πρώτων: Τι έχει αποδειχθεί από
OLD:
```
200 χρόνια προσπάθειας. Άπειρες δοκιμές.
```
NEW:
```
Πάνω από 170 χρόνια προσπάθειας. Αμέτρητες δοκιμές.
```
Evidence: Wikipedia Twin prime: "In 1849, de Polignac made the more general conjecture". 2026-1849=177 χρόνια. https://en.wikipedia.org/w/index.php?title=Twin_prime&action=raw

OLD:
```
που διατυπώθηκε επισήμως τον 19ο αιώνα από τον 
```
NEW:
```
ειδικής περίπτωσης μιας γενικότερης εικασίας που διατύπωσε το 1849 ο 
```
Evidence: Ίδια πηγή: "The case k=1 of de Polignac's conjecture is the twin prime conjecture."

OLD:
```
Γάλλο μαθηματικό Αλφόνς
```
NEW:
```
Γάλλος μαθηματικός Αλφόνς
```
Evidence: Σύνταξη: συμφωνία με την προηγούμενη διόρθωση.

OLD:
```
Πράγματι, κατάφεραν να την μειώσουν αρχικά στα <strong data-end="2568" data-start="2561">246</strong>, ύστερα σε <strong data-end="2585" data-start="2580">6</strong>, και τελικά <strong data-end="2606" data-start="2598">σε 2</strong>, <strong data-end="2634" data-start="2608">υπό ορισμένες συνθήκες</strong>. Όμως, <strong data-end="2663" data-start="2642">η πλήρης απόδειξη</strong> της Εικασίας <strong data-end="2699" data-start="2677">παραμένει άπιαστη.</strong>
```
NEW:
```
Μαζί με τη δουλειά του James Maynard, η απόσταση έπεσε μέσα σε έναν χρόνο στα <strong>246</strong>. Αν ισχύει η εικασία Elliott–Halberstam, πέφτει στα <strong>12</strong> και, με τη γενικευμένη μορφή της, στα <strong>6</strong>. Το 2026 ανακοινώθηκαν μικρές βελτιώσεις χωρίς υποθέσεις (240 και 236), σε προδημοσιεύσεις. Στο <strong>2</strong>, που θα ήταν η ίδια η Εικασία, <strong>δεν έχει φτάσει κανείς</strong>.
```
Evidence: Wikipedia Twin prime: "One year after Zhang's announcement, the bound had been reduced to 246"· "assuming the Elliott–Halberstam conjecture and its generalized form ... the bound is 12 and 6, respectively". Ποτέ 2. Stadlmann, arXiv, 31-8-2026, "Bounded gaps between primes": "improved bound H_1 ≤ 240". Song & Yue, https://eprint.iacr.org/2026/1893: "we prove H_1≤236" (Preprint). MathWorld Twin Prime Conjecture (12/2026): "It is not known if there are infinitely many such primes".

## 9 — Ινδοαραβικοί αριθμοί: Πώς έφτασαν τα ψηφία 0 έως 9
OLD:
```
Αυτά τα ψηφία εισήχθησαν στην Ευρώπη τον 12ο αιώνα από τον Ιταλό μαθηματικό <strong data-end="501" data-start="481">Λεονάρντο Πιζάνο</strong>, ευρέως γνωστό ως 
```
NEW:
```
Στην Ευρώπη τα ψηφία 1 έως 9 εμφανίζονται για πρώτη φορά σε χειρόγραφο του 976, αλλά το σύστημα έγινε ευρύτερα γνωστό τον 13ο αιώνα με το βιβλίο Liber Abaci (1202) του Ιταλού μαθηματικού <strong data-end="501" data-start="481">Λεονάρντο Πιζάνο</strong>, ευρέως γνωστού ως 
```
Evidence: Wikipedia Arabic numerals https://en.wikipedia.org/w/index.php?title=Arabic_numerals&action=raw: "The first mentions of the numerals from 1 to 9 in the West are found in the 976 Codex Vigilanus"· "his 13th-century work Liber Abaci became crucial in making them known in Europe". Liber Abaci: 1202 (https://en.wikipedia.org/w/index.php?title=Liber_Abaci&action=raw).

OLD:
```
>ινδουιστικό αριθμητικό σύστημα<
```
NEW:
```
>ινδοαραβικό αριθμητικό σύστημα<
```
Evidence: Ινδουιστικό = θρησκευτικός όρος· το σύστημα λέγεται ινδοαραβικό (όπως στον τίτλο).

OLD:
```
Το μηδέν αναπτύχθηκε και χρησιμοποιήθηκε για πρώτη φορά από τους Ινδούς μαθηματικούς
```
NEW:
```
Το μηδέν ως αριθμός, με δικούς του κανόνες πράξεων, αναπτύχθηκε από τους Ινδούς μαθηματικούς (Βραχμαγκούπτα, 7ος αιώνας)· σύμβολα για την κενή θέση είχαν χρησιμοποιήσει νωρίτερα και οι Βαβυλώνιοι
```
Evidence: Wikipedia 0 https://en.wikipedia.org/w/index.php?title=0&action=raw: "By 300 BC, a punctuation symbol (two slanted wedges)..." ως placeholder στη Βαβυλώνα· Brahmasphuṭasiddhānta (7th century) "states the sum of zero with itself as zero".

OLD:
```
>Το ξυλάκι Ishango: Πρωτόγονη αριθμομηχανή</h4>
```
NEW:
```
>Το οστό Ishango: Ένα παλαιολιθικό εργαλείο μέτρησης;</h4>
```
Evidence: Wikipedia Ishango bone https://en.wikipedia.org/w/index.php?title=Ishango_bone&action=raw: "is a bone tool and possible mathematical device". Δεν είναι ξύλο.

OLD:
```
alt="Το ξυλάκι Ishango: Πρωτόγονη αριθμομηχανή"
```
NEW:
```
alt="Το οστό Ishango με τις εγχαράξεις του"
```
Evidence: Ίδιο.

OLD:
```
είναι το <strong data-end="1687" data-start="1670">ραβδί Ishango</strong>, που προέρχεται από την Κεντρική Αφρική και έχει ηλικία περίπου 20.000-35.000 ετών
```
NEW:
```
είναι το <strong data-end="1687" data-start="1670">οστό Ishango</strong>, που βρέθηκε στο σημερινό Κονγκό και έχει ηλικία περίπου 20.000 ετών
```
Evidence: Wikipedia Ishango bone https://en.wikipedia.org/w/index.php?title=Ishango_bone&action=raw: "it is now believed to be about 20,000 years old (dating from between 18,000 BCE and 20,000 BCE)"· βρέθηκε στη Democratic Republic of the Congo.

OLD:
```
Υποδεικνύει τη χρήση του δωδεκαδικού συστήματος αριθμοποίησης πριν από το σύγχρονο δεκαδικό.
```
NEW:
```
Ορισμένοι ερευνητές το συνδέουν με αρίθμηση με βάση το 12, αλλά η ερμηνεία αυτή δεν είναι βέβαιη.
```
Evidence: Wikipedia Ishango bone https://en.wikipedia.org/w/index.php?title=Ishango_bone&action=raw: "Huylebrouck and Pletser have proposed that the Ishango bone is a counting tool using the base 12"· "it has also been suggested that the scratches might have been to create a better grip".

OLD:
```
Η εφεύρεση του μηδενός και του συστήματος θέσης-αξιών είναι μοναδικές καινοτομίες του ινδικού πολιτισμού.
```
NEW:
```
Το δεκαδικό σύστημα θέσης με εννέα ψηφία και μηδέν είναι καινοτομία του ινδικού πολιτισμού. (Συστήματα θέσης, με άλλη βάση, είχαν και οι Βαβυλώνιοι και οι Μάγια.)
```
Evidence: Wikipedia 0 https://en.wikipedia.org/w/index.php?title=0&action=raw: "Babylonian mathematics had a sophisticated base 60 positional numeral system"· "It was independently used by the Maya civilization".

## 10 — Γιατί οι ακέραιοι αριθμοί συμβολίζονται με το γράμ
OLD:
```
Η απάντηση είναι πως το <strong data-end="753" data-start="748">I</strong> έχει ήδη «καταληφθεί» από τους <strong data-end="806" data-start="785">άρρητους αριθμούς</strong>, που αποτελούν το σύνολο των πραγματικών αριθμών χωρίς τους ρητούς. Συγκεκριμένα, το σύνολο αυτό εκφράζεται με το σύμβολο&nbsp;</div><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="double-struck">R</mi><mo>∖</mo><mi mathvariant="double-struck">Q</mi></mrow><annotation encoding="application/x-tex">\mathbb{R} \setminus \mathbb{Q}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><div style="text-align: justify;"><span class="katex"><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord mathbb">R</span><span class="mspace"></span><span class="mbin">∖</span><span class="mspace"></span></span><span class="base"><span class="strut"></span><span class="mord mathbb">Q</span></span></span></span> (δηλαδή οι πραγματικοί αριθμοί χωρίς τους ρητούς), αλλά πολλές φορές οι μαθηματικοί επιλέγουν να χρησιμοποιούν το&nbsp;</div></span></span><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>I</mi></mrow><annotation encoding="application/x-tex">I</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><div style="text-align: justify;"><span class="katex"><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord mathnormal">I</span></span></span></span> ως συντομογραφία για τους άρρητους.</div></span></span>
```
NEW:
```
Το <strong>I</strong> όμως δεν έχει μία καθιερωμένη σημασία: ορισμένα βιβλία το χρησιμοποιούν για τους <strong data-end="806" data-start="785">άρρητους αριθμούς</strong>, άλλα για το διάστημα \([0,1]\) ή τους φανταστικούς αριθμούς. Το σύνολο των αρρήτων, δηλαδή των πραγματικών αριθμών χωρίς τους ρητούς, γράφεται συνήθως \(\mathbb{R}\setminus\mathbb{Q}\).</div>
```
Evidence: Wikipedia Blackboard bold, γραμμή 𝕀: "The closed unit interval or the ideal of polynomials vanishing on a subset. Occasionally the identity mapping ... The set of purely imaginary numbers"· για τους άρρητους αναφέρει το ℙ. Irrational number: ℝ∖ℚ. Άρα «έχει καταληφθεί από τους άρρητους» = υπερβολή. https://en.wikipedia.org/w/index.php?title=Blackboard_bold&action=raw. Επιπλέον το HTML δείχνει δύο φορές το «R∖Q» και το «I» (MathML + katex-html σε aria-hidden)· λύνεται με την ίδια αντικατάσταση.

## 11 — Προσέγγιση του 1729 με τετραγωνικές ρίζες πρώτων α
OLD:
```
href="https://drive.google.com/file/d/1-e3pTe398QBdOI2fZ3N0MIqFops32b90/view"
```
NEW:
```
href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhvnpu_3Fitean7OWHyNx7v6Vz77RbI4E-WlILKcWCkOG4EG_Pc8WtmBEwyqVgpn9oPOImHeWjDee8rotS7fmH14TL_IVhbu2qPrJwqiSWsRvYjOvlCgxMNhsqILvPAhwBzj9pE5x4RbeO6J8M1k2uJtHLimwOfD8jZkw04ED1F6RMRr9gKvmBU6lZH-f0/s1600/175083195164740016%20(4).png"
```
Evidence: curl: /view -> 401, uc?export=download -> ανακατεύθυνση σε accounts.google.com/v3/signin. Το αρχείο ΔΕΝ είναι δημόσιο· ο σύνδεσμος πηγαίνει πλέον στην ίδια την εικόνα.

OLD:
```
Click to enlarge.
```
NEW:
```
</div><p>Ο 1729, γνωστός ως αριθμός Hardy–Ramanujan (αριθμός ταξί), προσεγγίζεται από ένα πηλίκο με τετραγωνικές ρίζες των πρώτων αριθμών έως το 29. Αν
\[\begin{aligned}A={}&amp;7\sqrt2-14\sqrt3+44\sqrt5-16\sqrt7+11\sqrt{11}\\&amp;-68\sqrt{13}+31\sqrt{17}-7\sqrt{19}+18\sqrt{23}-43\sqrt{29},\\B={}&amp;30\sqrt2-50\sqrt3+22\sqrt5-24\sqrt7+36\sqrt{11}\\&amp;-19\sqrt{13}-15\sqrt{17}-33\sqrt{19}+11\sqrt{23}+27\sqrt{29}+15,\end{aligned}\]
τότε \(\dfrac{A}{B}\approx 1729{,}0000000000000000000001\ldots\): μετά την υποδιαστολή ακολουθούν 21 μηδενικά.</p><div>
```
Evidence: mpmath, 60 ψηφία: A=-214.92199787182915..., B=-0.12430422086282773..., A/B=1729.000000000000000000000107011481... (21 μηδενικά, μετά 1). Η εικόνα γράφει ...0002 (λάθος μόνο το τελευταίο ψηφίο).

## 12 — Μπορούν τα κοράκια να μετρούν; Το πείραμα με τα έν
OLD:
```
Μελέτες στην επιστήμη της ζωικής νοημοσύνης έχουν αποκαλύψει ότι τα κοράκια διαθέτουν εκπληκτικές ικανότητες αρίθμησης, παρόμοιες με αυτές μικρών παιδιών.
```
NEW:
```
Μελέτη που δημοσιεύτηκε στο Science το 2024 έδειξε ότι τα κοράκια μπορούν να ελέγχουν πόσες φορές θα κράξουν, με τρόπο που θυμίζει τα νήπια όταν μαθαίνουν να μετρούν.
```
Evidence: Liao, Brecht, Veit, Nieder, Science 2024 (https://gwern.net/doc/psychology/animal/bird/2024-liao.pdf): "We trained three carrion crows (Corvus corone) to flexibly produce a variable number of one to four vocalizations"· "This competency in crows also mirrors toddlers' enumeration skills before they learn to understand cardinal number words".

OLD:
```
Τα κοράκια μπορούν να μετρούν τουλάχιστον μέχρι το τέσσερα, δείχνοντας έτσι μια μορφή αριθμητικής κατανόησης.
```
NEW:
```
Τρία εκπαιδευμένα πουλιά έβγαζαν από ένα έως τέσσερα κρωξίματα, ανάλογα με το σύμβολο που έβλεπαν ή τον ήχο που άκουγαν.
```
Evidence: Liao, Brecht, Veit, Nieder, Science 2024 (https://gwern.net/doc/psychology/animal/bird/2024-liao.pdf): "...one to four vocalizations in response to visual and auditory cues (visual: colored Arabic numerals; auditory: distinct sounds)".

OLD:
```
Αξίζει να σημειωθεί ότι το τέσσερα δεν αποτελεί όριο για αυτά τα πουλιά. Οι ερευνητές εκτιμούν ότι τα κοράκια έχουν τη δυνατότητα να κατανοήσουν και να μετρήσουν ακόμα μεγαλύτερους αριθμούς, αποδεικνύοντας ότι
```
NEW:
```
Το τέσσερα ήταν το όριο του πειράματος, όχι αναγκαστικά των πουλιών. Σε παλαιότερη μελέτη (2016), δύο κοράκια ξεχώριζαν κατά προσέγγιση πλήθη από 1 έως 30, ένδειξη ότι
```
Evidence: Στο άρθρο του 2024 δεν εξετάζονται αριθμοί >4 και δεν βρέθηκε τέτοια «εκτίμηση». Ditz & Nieder, Proc. R. Soc. B 283:20160083 (2016), https://pmc.ncbi.nlm.nih.gov/articles/PMC4822466: δύο κοράκια (Corvus corone corone), delayed match-to-sample, "we tested ... two carrion crows (Corvus corone) to a broad range of numerosities from 1 to 30".

OLD:
```
ο μόνος που έχει μαθηματικές ικανότητες.
```
NEW:
```
ο μόνος που έχει αίσθηση του πλήθους.
```
Evidence: Liao, Brecht, Veit, Nieder, Science 2024 (https://gwern.net/doc/psychology/animal/bird/2024-liao.pdf): το άρθρο μιλά για πρόδρομο της αρίθμησης ("evolutionary precursor of true counting"), όχι για μαθηματικές ικανότητες.

## 13 — Αριθμοί με γινόμενο ίσο με το άθροισμά τους: (1 + 
OLD:
```
Μοτίβο με Γενίκευση"/></a></div>
```
NEW:
```
Μοτίβο με Γενίκευση"/></a></div>
<p>Στις παρακάτω περιπτώσεις το γινόμενο δύο αριθμών ισούται με το άθροισμά τους:</p>
<p>\[\begin{aligned}\left(1+\tfrac12\right)\times3&amp;=4\tfrac12=1+\tfrac12+3\\\left(1+\tfrac13\right)\times4&amp;=5\tfrac13=1+\tfrac13+4\\\left(1+\tfrac14\right)\times5&amp;=6\tfrac14=1+\tfrac14+5\\\left(1+\tfrac15\right)\times6&amp;=7\tfrac15=1+\tfrac15+6\end{aligned}\]</p>
<p>Γενικά, για κάθε θετικό ακέραιο \(n\):</p>
<p>\[\left(1+\frac1n\right)\times(n+1)=(n+2)\,\frac1n=1+\frac1n+(n+1),\]</p>
<p>όπου το \((n+2)\,\frac1n\) είναι μεικτός αριθμός, δηλαδή \(n+2+\frac1n\).</p>
```
Evidence: Μεταγραφή της εικόνας. sympy: (1+1/n)(n+1) = n+2+1/n = (1+1/n)+(n+1), διαφορές 0· οι περιπτώσεις n=2,3,4,5 True.

## 14 — Λάθος απλοποίηση, σωστό αποτέλεσμα: Τα κλάσματα 16
OLD:
```
" /></a></div></h3>
```
NEW:
```
" alt="Λανθασμένες απλοποιήσεις με σωστό αποτέλεσμα: 16/64, 26/65, 19/95, 49/98" /></a></div></h3>
<p>\[\frac{16}{64}=\frac14,\qquad \frac{26}{65}=\frac25,\qquad \frac{19}{95}=\frac15,\qquad \frac{49}{98}=\frac48\]</p>
<p>Σε κάθε κλάσμα «σβήνουμε» το κοινό ψηφίο (6 ή 9) από τον αριθμητή και τον παρονομαστή. Από τα κλάσματα με διψήφιους όρους που είναι μικρότερα του 1 και δεν έχουν μηδενικά, αυτά τα τέσσερα είναι τα μόνα όπου το σβήσιμο του τελευταίου ψηφίου πάνω με το ίδιο πρώτο ψηφίο κάτω δίνει σωστό αποτέλεσμα.</p>
```
Evidence: Η εικόνα δεν έχει alt και η ανάρτηση τελειώνει μετά το «Παραδείγματα:». python, όλα τα (10a+b)/(10b+c) < 1 με μη μηδενικά ψηφία και τιμή a/c: 16/64, 19/95, 26/65, 49/98 ακριβώς.

## 15 — Μεταβλητοί πρώτοι αριθμοί: Τα 199, 919 και 991 μέν
OLD:
```
Ο μεγαλύτερος γνωστός μεταβλητός πρώτος αριθμός σήμερα είναι ο&nbsp;<strong data-end="756" data-start="738">(10²⁷⁰³⁴³−1)/9</strong>, ένας τεράστιος αριθμός που αποτελείται μόνο από επαναλαμβανόμενα ψηφία του 1.
```
NEW:
```
Μεταβλητοί πρώτοι είναι και οι πρώτοι αριθμοί που αποτελούνται μόνο από ψηφία 1. Ο μεγαλύτερος που έχει αποδειχθεί πρώτος είναι ο <strong>(10¹⁰⁹²⁹⁷−1)/9</strong>, με 109.297 ψηφία (2025), ενώ υπάρχουν και μεγαλύτεροι «πιθανοί πρώτοι», όπως ο (10⁸¹⁷⁷²⁰⁷−1)/9.
```
Evidence: Wikipedia Repunit https://en.wikipedia.org/w/index.php?title=Repunit&action=raw: "the largest probable prime R_8177207 and the largest elliptic curve primality-proven prime R_109297"· R_270343 "probably prime", αναπόδεικτος και όχι ο μεγαλύτερος. PrimePages Top 20 Repunit: "1 R(109297) 109297 E12 May 2025" https://t5k.org/top20/page.php?id=57. OEIS A004023 (Mar 15 2026): "On May 26 2025 ... R109297 to be provably prime".

## 16 — Υπάρχουν οι αριθμοί ή τους επινοήσαμε; Η σκέψη του
OLD:
```
— John B. Fraleigh, <em
```
NEW:
```
— John B. Fraleigh και Raymond A. Beauregard, <em
```
Evidence: Wikiquote Mathematics: "Numbers exist only in our minds. There is no physical entity that is number 1." — John B. Fraleigh, Raymond A. Beauregard, Linear Algebra (1995) (https://en.wikiquote.org/wiki/Mathematics). Το πλήρες κείμενο συμφωνεί με το https://godandmath.com/2015/10/ [Fraleigh and Beauregard, Introduction].

## DUP 0 23
KEEP 0 (2107667816507783748) / DELETE 23 (2298926777219893291). Όλο το περιεχόμενο του #23 (12², τετράγωνα ψηφία, άθροισμα 9, 441 = 21²) υπάρχει στο #0, που έχει επιπλέον Fibonacci και ερώτηση.

## DUP 3 45
KEEP 3 (1227379958717431351) / DELETE 45 (8892857956817859955). Το #45 έχει μόνο τον ορισμό, το 3435 και την ονομασία, που υπάρχουν όλα στο #3.

## DUP 16 38
KEEP 16 (68581235505239631) / DELETE 38 (553598328208309181). Ίδιο απόσπασμα Fraleigh και ίδιο θέμα· το #38 είναι σύντομη εκδοχή και αποδίδει το απόσπασμα στην πλατωνική θεώρηση, ενώ λέει το αντίθετο.

## DUP 5 nu4
KEEP 8927283684275967057 (nu4, ήδη διορθωμένο) / DELETE 5 (1117102592819459542). Ίδιο θέμα και δομή (προέλευση, Guinness, βέλη Knuth, TREE(3)), με πολλά ιστορικά λάθη στο #5. Αν κρατηθεί, ισχύουν οι διορθώσεις παραπάνω.

## DUP 4 nu2
KEEP 5983553201548215597 (nu2, αριθμοί Dudeney) / DELETE 4 (5217177378325732161). Το nu2 έχει και τους έξι θετικούς αριθμούς της εικόνας, με όνομα και απόδειξη πληρότητας· το #4 είναι μόνο εικόνα. Το ίδιο καλύπτει και το #48 (μόνο ο 19683).

## TITLE 0: Αριθμός 144: Τετράγωνο με τετράγωνα ψηφία και ο 12ος αριθμός Fibonacci
## TITLE 1: Υπάρχει περιττός τέλειος αριθμός; Τι έχουν δείξει οι υπολογισμοί έως το 10²²⁰⁰
## TITLE 3: Αριθμοί Μινχάουζεν: Γιατί 3435 = 3³ + 4⁴ + 3³ + 5⁵ και τι ισχύει σε άλλες βάσεις
## TITLE 5: Αριθμός του Graham: Πώς ορίζεται με τα βέλη του Knuth και από ποιο πρόβλημα προέκυψε
## TITLE 6: Τέλειοι αριθμοί από τον Ευκλείδη στον Φίλωνα: Το 6, το 28 και οι επόμενοι
## TITLE 7: Αριθμοί που διαβάζονται ανάποδα: Τι είναι τα ambigram και το 2 + 1 + 5 = 8
## TITLE 8: Εικασία των διδύμων πρώτων: Τι έχει αποδειχθεί από τον Zhang και μετά
## TITLE 9: Ινδοαραβικοί αριθμοί: Πώς έφτασαν τα ψηφία 0 έως 9 από την Ινδία στην Ευρώπη
## TITLE 10: Γιατί οι ακέραιοι αριθμοί συμβολίζονται με το γράμμα Z και όχι με το I;
## TITLE 11: Προσέγγιση του 1729 με τετραγωνικές ρίζες πρώτων αριθμών: 21 μηδενικά μετά το κόμμα
## TITLE 12: Μπορούν τα κοράκια να μετρούν; Το πείραμα με τα ένα έως τέσσερα κρωξίματα
## TITLE 13: Αριθμοί με γινόμενο ίσο με το άθροισμά τους: (1 + 1/2) × 3 = (1 + 1/2) + 3
## TITLE 14: Λάθος απλοποίηση, σωστό αποτέλεσμα: Τα κλάσματα 16/64, 26/65, 19/95 και 49/98
## TITLE 15: Μεταβλητοί πρώτοι αριθμοί: Τα 199, 919 και 991 μένουν πρώτοι σε κάθε αναδιάταξη
## TITLE 16: Υπάρχουν οι αριθμοί ή τους επινοήσαμε; Η σκέψη του Fraleigh για το 1 στο μουσείο

## UNVERIFIED
- #1 το 10^2200 στηρίζεται στο MathWorld (Ochem 2026)· η σελίδα του Ochem (lirmm.fr) δεν άνοιξε από εδώ. Η Wikipedia γράφει ακόμη 10^1500.
- #10 «N από Natural, Q από Quotient, Z από Zahlen»: το Z και το Q επιβεβαιώθηκαν (Wikipedia Integer, Blackboard bold)· για το N δεν αναζητήθηκε ξεχωριστή πηγή.

## NOTES
- #11: ο σύνδεσμος Drive ΔΕΝ είναι δημόσιος (401 και ανακατεύθυνση σε σύνδεση Google). Στην εικόνα το τελευταίο ψηφίο είναι λάθος: γράφει 1729.(21 μηδενικά)2..., το σωστό είναι 1729.(21 μηδενικά)107...
- #8: η εικόνα γράφει «περισσότερα από 200 χρόνια» και «αδύνατο μαθηματικό πρόβλημα». Η εικασία του de Polignac είναι του 1849 (177 χρόνια) και το πρόβλημα είναι ανοιχτό, όχι αδύνατο. Προτείνεται αλλαγή εικόνας.
- #9: η πρώτη εικόνα («Converting Arabic numerals to Roman numerals») είναι άσχετη με το κείμενο.
- #5: ο σύνδεσμος web.archive.org δεν άνοιξε από εδώ (connection reset· δεν αποδεικνύει ότι είναι νεκρός). Οδηγεί στο άρθρο Graham–Rothschild του 1971, που δεν περιέχει τον αριθμό που λέμε σήμερα αριθμό του Graham. Η εικόνα γράφει «The largest useful number» (υπερβολή).
- #14 και nu3 6111064636891156628: ίδιο θέμα. Το nu3 έχει τρία κλάσματα με εξήγηση, το #14 έχει και το 49/98. Δεν το δηλώνω διπλό επειδή έχει επιπλέον περιεχόμενο· αν προτιμηθεί συγχώνευση, κρατήστε το nu3 και προσθέστε το 49/98.
- #1, #6 και nu4 7657738293347953598, 7047170043714714861: ίδιο θέμα, διαφορετική εστίαση (περιττοί τέλειοι / Φίλων)· κρατιούνται όλα.
- #2 και b271 356622382561525671: το b271 είναι γρίφος για το αν υπάρχουν άπειρα τέτοια τετράγωνα· κρατιούνται και τα δύο.
- #2, #4: οι νέοι τίτλοι είναι σωστοί, δεν προτείνω αλλαγή.
- #15: απάντηση στο ερώτημα (python): 9 τριψήφιοι, 113, 131, 199, 311, 337, 373, 733, 919, 991.
- #7: το GIF είναι σωστό (συμμετρία στροφής και καθρέφτη).

## DESC
- 0: Ο 144 είναι 12², έχει τετράγωνα ψηφία με άθροισμα 9, αντιστρέφεται στο 441 = 21² και είναι ο δωδέκατος αριθμός Fibonacci.
- 1: Τι είναι οι τέλειοι αριθμοί, ποια μορφή έχουν οι άρτιοι και γιατί παραμένει ανοιχτό αν υπάρχει έστω ένας περιττός.
- 2: Οκτώ ζεύγη τετραγώνων που αντιστρέφονται μαζί με τις βάσεις τους, από το 102² = 10404 έως το 2012² = 4048144.
- 3: Τι είναι οι αριθμοί Μινχάουζεν, ποιοι υπάρχουν στη βάση 10, παραδείγματα σε άλλες βάσεις και από πού πήραν το όνομά τους.
- 4: Οι επτά αριθμοί, από το 0 έως το 19683, που η κυβική τους ρίζα ισούται με το άθροισμα των ψηφίων τους.
- 5: Από πού προέκυψε ο αριθμός του Graham, πώς γράφεται με τα βέλη του Knuth και γιατί δεν είναι πια ο μεγαλύτερος σε απόδειξη.
- 6: Ορισμός και παραδείγματα τέλειων αριθμών, οι πέντε πρώτοι, η μορφή των αρτίων και οι σκέψεις του Φίλωνα για το 6 και το 28.
- 7: Αριθμοί και πράξεις που διαβάζονται και ανάποδα, όπως το 69, το 808 και η ισότητα 2 + 1 + 5 = 8 = 5 + 1 + 2.
- 8: Τι λέει η εικασία των διδύμων πρώτων, τι απέδειξε ο Yitang Zhang το 2013 και πόσο έχει μικρύνει από τότε η απόσταση.
- 9: Η διαδρομή των ινδοαραβικών ψηφίων από την Ινδία στην Ευρώπη, ο ρόλος του μηδενός και του Φιμπονάτσι και το οστό Ishango.
- 10: Το Z των ακεραίων προέρχεται από τη γερμανική λέξη Zahlen· τι σημαίνουν τα N, Q, R και C και πώς γράφονται οι άρρητοι.
- 11: Ένα πηλίκο με τετραγωνικές ρίζες των πρώτων έως το 29 που διαφέρει από τον 1729 μόλις στο 22ο δεκαδικό ψηφίο.
- 12: Μελέτη του 2024 έδειξε ότι κοράκια μπορούν να βγάζουν από ένα έως τέσσερα κρωξίματα ανάλογα με το σήμα που δέχονται.
- 13: Μοτίβο με αριθμούς που έχουν γινόμενο ίσο με το άθροισμά τους, όπως 1½ και 3, και η γενική του μορφή για κάθε n.
- 14: Τέσσερα κλάσματα στα οποία η λανθασμένη διαγραφή ενός κοινού ψηφίου δίνει τυχαία το σωστό αποτέλεσμα.
- 15: Τι είναι οι μεταβλητοί πρώτοι αριθμοί, παράδειγμα με τα ψηφία 1, 9, 9 και ερώτημα για όλους τους τριψήφιους.
- 16: Με αφορμή ένα απόσπασμα του Fraleigh, οι αριθμοί ως νοητές κατασκευές και η διαφωνία πλατωνισμού και φορμαλισμού.
