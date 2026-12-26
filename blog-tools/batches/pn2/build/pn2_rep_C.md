# pn2 group C: posts 34–49 (43 and 48 already decided as deleted)

## 34 — Βίντεο του Terence Tao
OLD:
```
</iframe></div></div>
</article>
```
NEW:
```
</iframe></div></div>
<p style="margin:16px 0;">Ο Terence Tao, βραβευμένος με το μετάλλιο Fields το 2006, μιλά για τους πρώτους αριθμούς. Το βίντεο έχει τον αγγλικό τίτλο «Terence Tao on Prime Numbers» και βρίσκεται στο κανάλι ABCFora του YouTube.</p>
<p style="margin:16px 0;">Ένα από τα γνωστότερα αποτελέσματά του είναι το <b>θεώρημα Green–Tao</b> (2004), που απέδειξε μαζί με τον Ben Green: για κάθε φυσικό \(k\) υπάρχει αριθμητική πρόοδος με \(k\) όρους που είναι όλοι πρώτοι αριθμοί. Για παράδειγμα, οι δέκα όροι</p>
<p style="margin:16px 0;text-align:center;">199, 409, 619, 829, 1039, 1249, 1459, 1669, 1879, 2089</p>
<p style="margin:16px 0;">είναι όλοι πρώτοι και ο καθένας προκύπτει από τον προηγούμενο αν προσθέσουμε 210.</p>
</article>
```
Evidence: YouTube oembed answers: title «Terence Tao on Prime Numbers», author_name «ABCFora». Wikipedia Green–Tao theorem: «proven by Ben Green and Terence Tao in 2004 … for every natural number k, there exist arithmetic progressions of primes with k terms». Wikipedia Terence Tao: «awarded the Fields Medal in 2006». Python: 199+210k prime for k=0..9: True.

## 35 — Πρώτοι που τελειώνουν σε 2 και 5
OLD:
```
alt="Γνωρίζετε ότι ?"
```
NEW:
```
alt="Μια γυναίκα σκέφτεται μπροστά σε μαυροπίνακα με τη φράση «Γνωρίζετε ότι ?»"
```
Evidence: Image viewed.

OLD:
```
Όλοι οι άλλοι αριθμοί που τελειώνουν με αυτά τα ψηφία δεν είναι πρώτοι.</div>
```
NEW:
```
Όλοι οι άλλοι αριθμοί που τελειώνουν με αυτά τα ψηφία δεν είναι πρώτοι.</div>
<p style="margin:16px 0;"><b>Γιατί;</b> Κάθε αριθμός που τελειώνει σε $2$ είναι άρτιος, άρα διαιρείται με το $2$. Κάθε αριθμός που τελειώνει σε $5$ διαιρείται με το $5$. Αν λοιπόν είναι μεγαλύτερος από το $2$ ή το $5$ αντίστοιχα, έχει διαιρέτη διαφορετικό από το $1$ και τον εαυτό του και είναι σύνθετος. Για παράδειγμα, $12=2\cdot 6$ και $35=5\cdot 7$.</p>
<p style="margin:16px 0;">Το ίδιο ισχύει για τα τελικά ψηφία $0$, $4$, $6$ και $8$. Επομένως κάθε πρώτος μεγαλύτερος από το $5$ τελειώνει σε $1$, $3$, $7$ ή $9$, όπως οι $11$, $13$, $17$ και $19$.</p>
```
Evidence: The claim is right; the reason was missing. Elementary divisibility by 2 and 5 (10a+2=2(5a+1), 10a+5=5(2a+1)).

## 36 — Το γινόμενο p/(p−1)
OLD:
```
alt="Πεπερασμένο ή άπειρο;"
```
NEW:
```
alt="Το σύμβολο ℝ ως φιγούρα με μάτια που κρατά δύο σύμβολα του απείρου"
```
Evidence: Image viewed.

OLD:
```
p \text{ prime}
```
NEW:
```
p \text{ πρώτος}
```
Evidence: English word inside the formula.

OLD:
```
</div>πεπερασμένο ή άπειρο;
```
NEW:
```
</div><div>πεπερασμένο ή άπειρο;</div>
<details style="margin:16px 0;"><summary><b>Δείτε την απάντηση</b></summary>
<p style="margin:16px 0;"><b>Είναι άπειρο.</b> Για κάθε πρώτο $p$ ισχύει, από τη γεωμετρική σειρά,</p>
\[\frac{p}{p-1}=\frac{1}{1-\frac1p}=1+\frac1p+\frac1{p^2}+\cdots\]
<p style="margin:16px 0;">Πολλαπλασιάζουμε αυτές τις σειρές για όλους τους πρώτους $p\le N$. Κάθε ακέραιος $n\le N$ είναι γινόμενο δυνάμεων τέτοιων πρώτων, άρα ο όρος $\frac1n$ εμφανίζεται στο ανάπτυγμα. Επομένως</p>
\[\prod_{p\le N}\frac{p}{p-1}\ \ge\ 1+\frac12+\frac13+\cdots+\frac1N.\]
<p style="margin:16px 0;">Το δεξί μέλος είναι η αρμονική σειρά, που ξεπερνά κάθε αριθμό καθώς το $N$ μεγαλώνει. Άρα και το γινόμενο τείνει στο άπειρο.</p>
<p style="margin:16px 0;">Η αύξηση είναι όμως πολύ αργή: με τους πρώτους ως το $10$ το γινόμενο είναι $4{,}375$, ως το $100$ είναι περίπου $8{,}31$, ως το $1000$ περίπου $12{,}35$ και ως το $1.000.000$ περίπου $24{,}61$. Ακολουθεί ότι οι πρώτοι είναι άπειροι, γιατί ένα γινόμενο με πεπερασμένους παράγοντες θα ήταν πεπερασμένο.</p>
</details>
```
Evidence: The question had no answer. Python product over primes: N=10 → 4.375, 100 → 8.31135737891573, 1000 → 12.350975673851663, 10^6 → 24.607382947629866 (Mertens e^γ ln 10^6 = 24.6064, https://mathworld.wolfram.com/MertensTheorem.html). Also checked ≥ H_N.

## 37 — Τρεις κάρτες 44, 59, 38
OLD:
```
alt="Τρεις κάρτες"
```
NEW:
```
alt="Τρεις κάρτες με τους αριθμούς 44, 59 και 38"
```
Evidence: Image viewed.

OLD:
```
Ποιοι είναι οι πρώτοι αριθμοί στο πίσω μέρος των καρτών;</div>
```
NEW:
```
Ποιοι είναι οι πρώτοι αριθμοί στο πίσω μέρος των καρτών;</div>
<details style="margin:16px 0;"><summary><b>Δείτε την απάντηση</b></summary>
<p style="margin:16px 0;">Οι μπροστινοί αριθμοί είναι $44$, $59$ και $38$. Αν και οι τρεις κρυμμένοι πρώτοι ήταν περιττοί, τα αθροίσματα θα ήταν περιττό, άρτιο και περιττό, άρα όχι ίσα. Συνεπώς ένας από αυτούς είναι ο μοναδικός άρτιος πρώτος, το $2$.</p>
<p style="margin:16px 0;">Οι πρώτοι είναι διαφορετικοί, άρα το $2$ εμφανίζεται μία φορά. Το $44$ και το $38$ είναι άρτιοι, οπότε οι αριθμοί πίσω τους είναι είτε και οι δύο άρτιοι είτε και οι δύο περιττοί. Άρα το $2$ βρίσκεται πίσω από το $59$ και το κοινό άθροισμα είναι $59+2=61$.</p>
<p style="margin:16px 0;">Πίσω από το $44$ είναι το $61-44=17$ και πίσω από το $38$ το $61-38=23$. Οι κρυμμένοι πρώτοι είναι λοιπόν <b>17, 2 και 23</b>.</p>
</details>
```
Evidence: Question without answer. Python: front−sum differences force (p2,p1,p3)=(q,q+15,q+21); over primes q<10000 the only solution is (2,17,23). Picture shows 44, 59, 38.

## 38 — Άθροισμα πρώτων του Mersenne
OLD:
```
alt="Sum of Mersenne primes"
```
NEW:
```
alt="Κάρτα IMO Idea #128 (Χονγκ Κονγκ 2016): το άθροισμα των πρώτων του Mersenne ως το 1000 ισούται με το πλήθος των πρώτων ως το 1000"
```
Evidence: Image viewed.

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<p style="margin:16px 0;">Η κάρτα «IMO Idea #128» της 57ης Διεθνούς Μαθηματικής Ολυμπιάδας (Χονγκ Κονγκ, 2016) γράφει: <b>το άθροισμα των πρώτων του Mersenne που δεν ξεπερνούν το 1000 είναι ίσο με το πλήθος των πρώτων αριθμών που δεν ξεπερνούν το 1000.</b></p>
<p style="margin:16px 0;">Πρώτοι του Mersenne είναι οι πρώτοι της μορφής \(2^n-1\). Ως το 1000 υπάρχουν τέσσερις:</p>
\[\begin{aligned}2^2-1&=3, & 2^3-1&=7,\\ 2^5-1&=31, & 2^7-1&=127.\end{aligned}\]
<p style="margin:16px 0;">Το άθροισμά τους είναι \(3+7+31+127=168\). Οι πρώτοι αριθμοί ως το 1000 είναι επίσης 168, από τον 2 ως τον 997.</p>
<p style="margin:16px 0;">Η ισότητα είναι σύμπτωση και όχι γενικός κανόνας. Ως το 100, για παράδειγμα, οι πρώτοι του Mersenne έχουν άθροισμα \(3+7+31=41\), ενώ οι πρώτοι αριθμοί είναι 25.</p>
</article>
```
Evidence: sympy: Mersenne primes ≤1000 = [3, 7, 31, 127], sum 168; primepi(1000)=168, largest prime below 1000 is 997; primepi(100)=25. For n from 3 to 10^6 equality holds only at n = 5, 6, 29, 30, 997–1008, 85931, 85932.

## 39 — 10^69+69
OLD:
```
alt="Is prime number"
```
NEW:
```
alt="Η πρόταση «10^69 + 69 is prime» πάνω σε χρωματιστό φόντο"
```
Evidence: Image viewed.

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<p style="margin:16px 0;">Η εικόνα λέει ότι ο αριθμός \(10^{69}+69\) είναι πρώτος. <b>Είναι σωστό.</b> Ο αριθμός έχει 70 ψηφία: το 1, έπειτα 67 μηδενικά και στο τέλος το 69.</p>
<p style="margin:16px 0;text-align:center;">1 000000000 000000000 000000000 000000000 000000000 000000000 000000000 000069</p>
<p style="margin:16px 0;">Οι αριθμοί \(10^k+k\) είναι σπάνια πρώτοι. Οι μικρότερες τιμές του \(k\) που δίνουν πρώτο είναι</p>
\[k=1,\ 9,\ 69,\ 313,\ 451,\ \ldots\]
<p style="margin:16px 0;">Η πρώτη δίνει \(10+1=11\) και η δεύτερη \(10^9+9=1.000.000.009\), που είναι επίσης πρώτοι.</p>
</article>
```
Evidence: python-flint is_prime (proof, not a probable-prime test): 10^69+69 → 1; len = 70. OEIS A089379 «Numbers k such that 10^k + k is prime»: 1, 9, 69, 313, 451, 13807, 23769. The grouped string in the text, joined, equals 10**69+69 (asserted by script).

## 40 — 1+42, 1+4242, …
OLD:
```
alt="Ωραίοι αριθμοί"
```
NEW:
```
alt="Μαργαρίτες και πίνακας με τα αθροίσματα 1+42, 1+4242, 1+424242, 1+42424242, 1+4242424242 και τη φράση «are prime»"
```
Evidence: Image viewed.

OLD:
```
>@Cliff Pickover</a></div>
```
NEW:
```
>@Cliff Pickover</a></div>
<p style="margin:16px 0;">Επαναλαμβάνουμε το 42 μία, δύο, τρεις, τέσσερις και πέντε φορές και κάθε φορά προσθέτουμε 1. <b>Και οι πέντε αριθμοί είναι πρώτοι:</b></p>
<div style="text-align:center;">1 + 42 = 43<br />1 + 4242 = 4243<br />1 + 424242 = 424243<br />1 + 42424242 = 42424243<br />1 + 4242424242 = 4242424243</div>
<p style="margin:16px 0;">Συνεχίζεται το μοτίβο; Όχι. Με έξι επαναλήψεις βρίσκουμε σύνθετο αριθμό:</p>
\[424242424243=11\cdot 102329\cdot 376897\]
<p style="margin:16px 0;">Σύνθετος είναι και ο επόμενος, με επτά επαναλήψεις. Με οκτώ επαναλήψεις ο αριθμός 4242424242424243 είναι ξανά πρώτος.</p>
```
Evidence: python-flint is_prime (proof): k=1..5 True, k=6,7 False, k=8 True; factorint(424242424243) = {11:1, 102329:1, 376897:1}.

## 41 — 59, 599, 59999, …
OLD:
```
alt="Prime Numbers"
```
NEW:
```
alt="Πίνακας «Prime Numbers» με τους αριθμούς 59, 599, 59999, 599999, 59999999, 59999999999 και 59999999999999"
```
Evidence: Image viewed.

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<p style="margin:16px 0;">Οι αριθμοί της εικόνας αρχίζουν με 5 και συνεχίζουν μόνο με εννιάρια. <b>Και οι επτά είναι πρώτοι:</b></p>
<div style="text-align:center;">59<br />599<br />59999<br />599999<br />59999999<br />59999999999<br />59999999999999</div>
<p style="margin:16px 0;">Ο αριθμός με \(k\) εννιάρια γράφεται \(6\cdot 10^k-1\). Στη λίστα είναι \(k=1, 2, 4, 5, 7, 10, 13\). Οι τιμές που λείπουν δίνουν σύνθετους, για παράδειγμα:</p>
\[\begin{aligned}5999&=7\cdot 857\\ 5999999&=1013\cdot 5923\\ 599999999&=97\cdot 6185567\end{aligned}\]
<p style="margin:16px 0;">Η εικόνα περιέχει λοιπόν όλους τους πρώτους αυτής της μορφής με ένα έως δεκατρία εννιάρια.</p>
</article>
```
Evidence: python-flint is_prime (proof) for 6·10^k−1, k=1..13: True exactly for k=1,2,4,5,7,10,13; factorint(5999)={7,857}, 5999999={1013,5923}, 599999999={97,6185567}. OEIS A093946: 5, 59, 599, 59999, 599999, 59999999, 59999999999, 59999999999999.

## 45 — 27/4/2024
OLD:
```
alt="Ημερομηνία $27 - 4 - 2024$"
```
NEW:
```
alt="Η ημερομηνία April 27, 2024"
```
Evidence: Raw $ in alt; image viewed.

OLD:
```
Για τη σημερινή ημερομηνία:</div>
```
NEW:
```
Για την ημερομηνία 27/4/2024 παίρνουμε τους αριθμούς 27, 4 και 2024 (ή 24), τους υψώνουμε στην ίδια δύναμη και προσθέτουμε:</div>
```
Evidence: «Σημερινή» is dated; explains the pattern.

OLD:
```
$27² + 4^2 + 2024^2$, είναι πρώτος αριθμός&nbsp;
```
NEW:
```
$27^2 + 4^2 + 2024^2 = 4.097.321$, είναι πρώτος αριθμός
```
Evidence: Unicode exponent inside math. sympy: 4097321 prime.

OLD:
```
$27^2 + 4^2 + 24^2$, είναι
```
NEW:
```
$27^2 + 4^2 + 24^2 = 1.321$, είναι
```
Evidence: sympy: 1321 prime.

OLD:
```
$27^7 + 4^7 + 24^7$, είναι
```
NEW:
```
$27^7 + 4^7 + 24^7 = 15.046.841.011$, είναι
```
Evidence: sympy: 15046841011 prime.

OLD:
```
$27^{15} + 4^{15}&nbsp;+ 24^{15}$, είναι πρώτος αριθμός&nbsp;
```
NEW:
```
$27^{15} + 4^{15}+ 24^{15}$, είναι πρώτος αριθμός με 22 ψηφία
```
Evidence: python-flint is_prime → 1 (3459169989507953547091, 22 digits).

OLD:
```
$27^{143}&nbsp;+ 4^{143}&nbsp;+ 24^{143}$, είναι πρώτος&nbsp;
```
NEW:
```
$27^{143}+ 4^{143}+ 24^{143}$, είναι πρώτος αριθμός με 205 ψηφία
```
Evidence: python-flint is_prime (proof) → 1; len 205.

OLD:
```
$27^{319}&nbsp;+ 4^{319}+ 24^{319}$, είναι πρώτος&nbsp;
```
NEW:
```
$27^{319}+ 4^{319}+ 24^{319}$, είναι πρώτος αριθμός με 457 ψηφία
```
Evidence: python-flint is_prime (proof) → 1; len 457.

OLD:
```
$27^{1068}&nbsp;+ 4^{1068}&nbsp;+2024¹⁰⁶⁸^{1068}$, είναι πρώτος&nbsp;&nbsp;
```
NEW:
```
$27^{1068}+ 4^{1068}+2024^{1068}$, είναι πιθανός πρώτος με 3.532 ψηφία
```
Evidence: Broken formula (exponent written twice). Only a probable-prime test was run: gmpy2 is_strong_bpsw_prp → True; factordb status «U». Digits by len().

OLD:
```
$27^{2068}+ 4^{2068}&nbsp;+2024^{2068}$, είναι πρώτος&nbsp;
```
NEW:
```
$27^{2068}+ 4^{2068}+2024^{2068}$, είναι πιθανός πρώτος με 6.838 ψηφία
```
Evidence: Only a probable-prime test was run: gmpy2 is_strong_bpsw_prp → True; factordb status «U». Digits by len().

OLD:
```
$27^{2966} + 4^{2966}&nbsp;+2024^{2966}$, είναι πρώτος&nbsp;</div>
```
NEW:
```
$27^{2966} + 4^{2966}+2024^{2966}$, είναι πιθανός πρώτος με 9.807 ψηφία</div>
<p style="margin:16px 0;">Για τους τρεις τελευταίους λέμε «πιθανός πρώτος», γιατί περνούν τον ισχυρό έλεγχο Baillie–PSW. Ο έλεγχος αυτός δεν αποτελεί απόδειξη, αλλά δεν είναι γνωστός κανένας σύνθετος αριθμός που να τον περνά.</p>
```
Evidence: Only a probable-prime test was run: gmpy2 is_strong_bpsw_prp → True; factordb status «U». Digits by len(). Baillie–PSW: https://en.wikipedia.org/wiki/Baillie%E2%80%93PSW_primality_test (marked unsolved: «Is there a composite number that passes the Baillie–PSW primality test?»).

## 46 — Θερμοκρασίες C και F
OLD:
```
Αυτές είναι οι μοναδικές θερμοκρασίες που είναι πρώτοι ακέραιοι αριθμοί, τόσο σε βαθμούς Κελσίου όσο και σε Φαρενάιτ!
```
NEW:
```
Αν αγνοήσουμε το πρόσημο, αυτές είναι οι μοναδικές θερμοκρασίες που εκφράζονται με πρώτους αριθμούς τόσο σε βαθμούς Κελσίου όσο και σε Φαρενάιτ.
```
Evidence: −5 is not a prime (primes are positive); the statement is right only for the absolute value. Python search C=−273..3000: only (−5, 23), (5, 41).

OLD:
```
alt="Μοναδικές θερμοκρασίες"
```
NEW:
```
alt="Δύο θερμοκρασίες: −5 °C, 23 °F και 5 °C, 41 °F"
```
Evidence: Image viewed.

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<p style="margin:16px 0;">Οι δύο θερμοκρασίες είναι <b>−5 °C = 23 °F</b> και <b>5 °C = 41 °F</b>.</p>
<p style="margin:16px 0;"><b>Γιατί μόνο αυτές;</b> Η μετατροπή γίνεται με τον τύπο</p>
\[F=\frac{9C}{5}+32.\]
<p style="margin:16px 0;">Για να είναι ακέραιοι και το \(C\) και το \(F\), πρέπει το \(C\) να είναι πολλαπλάσιο του 5. Το μόνο πολλαπλάσιο του 5 που είναι πρώτος αριθμός είναι το ίδιο το 5. Άρα \(C=5\) ή \(C=-5\), και οι δύο τιμές δίνουν πρώτο: \(9+32=41\) και \(-9+32=23\).</p>
<p style="margin:16px 0;">Αυστηρά, πρώτοι λέγονται μόνο θετικοί ακέραιοι, άρα το −5 δεν είναι πρώτος. Τότε μένει μία μόνο θερμοκρασία, οι 5 °C.</p>
</article>
```
Evidence: F=9C/5+32: C=5 → 41, C=−5 → 23; 23 and 41 prime (sympy). Picture shows the same two lines.

## 47 — 21/2/2024
OLD:
```
alt="21 Φεβρουαρίου 2024 - Καλή και ευλογημένη ημέρα !"
```
NEW:
```
alt="Φύλλο ημερολογίου: 21 Φεβρουαρίου 2024"
```
Evidence: Image viewed.

OLD:
```
<div><ul style="text-align: left;"><li>ο αριθμός $21² + 2024$ είναι πρώτος</li><li>ο αριθμός $21² + 2024³$ είναι πρώτος </li><li>ο αριθμός $21² + 2024⁵$ είναι πρώτος </li><li>ο αριθμός $21² + (20+24)$ είναι πρώτος </li><li>ο αριθμός $21² + (2+0+2+4)$ είναι πρώτος </li><li>ο αριθμός $21² + (2+0+2+4)³$ είναι πρώτος </li><li>ο αριθμός $21² + (2+0+2+4)⁵$ είναι πρώτος </li><li>ο αριθμός $21² + (2+0+2+4)¹¹$ είναι πρώτος </li><li>ο αριθμός $21² + (2+0+2+4)¹⁵$ είναι πρώτος </li><li>ο αριθμός $21² + (2+0+2+4)$ είναι πρώτος </li><li>ο αριθμός $21² + (2+0+2+4)³$ είναι πρώτος </li><li>ο αριθμός $21² + (2+0+2+4)⁷$ είναι πρώτος </li><li>ο αριθμός $21² + (2+0+2+4)⁹$ είναι πρώτος </li><li>ο αριθμός $21² + (2+0+2+4)²³$ είναι πρώτος</li></ul></div>
```
NEW:
```
<div><p style="margin:16px 0;">Από την ημερομηνία 21/2/2024 παίρνουμε το $21^2=441$, το $2024$ και το άθροισμα ψηφίων $2+0+2+4=8$. Με αφαιρέσεις και προσθέσεις προκύπτουν πρώτοι αριθμοί.</p>
<p style="margin:16px 0;"><b>Με αφαίρεση</b> (ο μεγαλύτερος μείον τον μικρότερο):</p>
<ul style="text-align: left;"><li>$2024-21^2=1.583$</li><li>$2024^3-21^2=8.291.469.383$</li><li>$2024^5-21^2$, δηλαδή 33.966.636.285.722.183</li><li>$21^2-(20+24)=397$</li><li>$21^2-8=433$</li><li>$8^3-21^2=71$</li><li>$8^5-21^2=32.327$</li><li>$8^{11}-21^2=8.589.934.151$</li><li>$8^{15}-21^2$, δηλαδή 35.184.372.088.391</li></ul>
<p style="margin:16px 0;"><b>Με πρόσθεση:</b></p>
<ul style="text-align: left;"><li>$21^2+8=449$</li><li>$21^2+8^3=953$</li><li>$21^2+8^7=2.097.593$</li><li>$21^2+8^9=134.218.169$</li><li>$21^2+8^{23}$, δηλαδή 590.295.810.358.705.652.153</li></ul>
<p style="margin:16px 0;">Και οι δεκατέσσερις αριθμοί είναι πρώτοι. Το πρόσημο κάνει τη διαφορά: για παράδειγμα, $2024-21^2$ είναι πρώτος, αλλά $2024+21^2=2465=5\cdot 17\cdot 29$ είναι σύνθετος.</p></div>
```
Evidence: The list was wrong: with «+», 21²+2024 = 2465 = 5·17·29, 21²+2024³ = 5·13·17·101·74293, 21²+2024⁵ = 5·17·5387·74179967647, 21²+44 = 485 = 5·97, 441+8⁵, 441+8¹¹, 441+8¹⁵ are composite. The first nine lines are all prime with «−» (sympy: 1583, 8291469383, 33966636285722183, 397, 433, 71, 32327, 8589934151, 35184372088391), and for e<40 the values 8^e−441 are prime exactly for e = 3, 5, 11, 15, the exponents of the post; so a lost minus sign is certain. The last five lines (exponents 1, 3, 7, 9, 23) are right with «+» and are exactly all e<60 that give a prime. The lines appeared twice (8 and 8³), because the sign was lost.

## 49 — Τέλειοι, πρώτοι, τριγωνικοί (Κασσέτας)
OLD:
```
ίσος με το άθροισμα των διαιρετών του.&nbsp;
```
NEW:
```
ίσος με το άθροισμα των διαιρετών του, εκτός από τον εαυτό του.
```
Evidence: Definition incomplete: with the number itself included 6 would give 12.

OLD:
```
και οι 1,2,3 είναι οι τρεις διαιρέτες του (6=1+2+3) .
```
NEW:
```
και οι 1, 2, 3 είναι οι διαιρέτες του που είναι μικρότεροι από τον ίδιο (6=1+2+3).
```
Evidence: Divisors of 6: 1, 2, 3, 6.

OLD:
```
Μια από τις ιδέες του Πυθαγόρα ήταν και ότι η τελειότητα σχετίζεται με τις δυνάμεις του $2$. Παρατήρησε δηλαδή ότι όλες
```
NEW:
```
Οι Πυθαγόρειοι συνέδεσαν την τελειότητα με τις δυνάμεις του $2$. Γνώριζαν δηλαδή ότι όλες
```
Evidence: MacTutor, Perfect numbers: «using the fact, known to the Pythagoreans, that 1 + 2 + 4 + … + 2^(k−1) = 2^k − 1» (https://mathshistory.st-andrews.ac.uk/HistTopics/Perfect_numbers/). Attributed to the school, not to him personally.

OLD:
```
το άθροισμα των διαιρετών τους είναι μικρότερο
```
NEW:
```
το άθροισμα των διαιρετών τους (χωρίς τον εαυτό τους) είναι μικρότερο
```
Evidence: Same definition.

OLD:
```
Ας δούμε τον 22 = 4 Δ
```
NEW:
```
Ας δούμε τον $2^2 = 4$. Δ
```
Evidence: Lost exponent: 2^2 = 4.

OLD:
```
>23 = 8 Δ
```
NEW:
```
>$2^3 = 8$. Δ
```
Evidence: Lost exponent: 2^3 = 8.

OLD:
```
>24 = 16 Δ
```
NEW:
```
>$2^4 = 16$. Δ
```
Evidence: Lost exponent: 2^4 = 16.

OLD:
```
>25 = 32 Δ
```
NEW:
```
>$2^5 = 32$. Δ
```
Evidence: Lost exponent: 2^5 = 32.

OLD:
```
>26 = 64 Δ
```
NEW:
```
>$2^6 = 64$. Δ
```
Evidence: Lost exponent: 2^6 = 64.

OLD:
```
Πολλούς αιώνες αργότερα ο Ευκλείδης το διατύπωσε πιο εκλεπτυσμένα. Ανακάλυψε ότι οι όλοι οι τέλειοι αριθμοί είναι πάντοτε γινόμενο μιας δύναμης του 2 επί την επόμενη δύναμη του 2 μείον 1
```
NEW:
```
Αργότερα, γύρω στο 300 π.Χ., ο Ευκλείδης απέδειξε το εξής: αν ο $2^n-1$ είναι πρώτος, τότε ο $2^{n-1}(2^n-1)$ είναι τέλειος. Τον 18ο αιώνα ο Euler απέδειξε ότι κάθε <i>άρτιος</i> τέλειος αριθμός έχει αυτή τη μορφή. Δεν γνωρίζουμε αν υπάρχουν περιττοί τέλειοι αριθμοί. Για τους τρεις πρώτους τέλειους αριθμούς έχουμε:
```
Evidence: Wikipedia Perfect number: «In about 300 BC Euclid showed that if 2^p−1 is prime then 2^(p−1)(2^p−1) is perfect»; «It was not until the 18th century that Leonhard Euler proved that the formula … yields all the even perfect numbers»; MathWorld OddPerfectNumber (cites Ochem 2026): «To this day, it is not known if any odd perfect numbers exist». Euclid did not state the converse.

OLD:
```
6 = 21.(22-1 ) 28 = 22.(23-1 ) 496 = 23.(24-1)
```
NEW:
```
\[\begin{aligned}6&=2^1(2^2-1)\\ 28&=2^2(2^3-1)\\ 496&=2^4(2^5-1)\end{aligned}\]
```
Evidence: Lost exponents and a wrong line: 2^3(2^4−1) = 120, not 496; 2^4·31 = 496.

OLD:
```
Είναι ο 8128 = 24.(25-1) .
```
NEW:
```
Είναι ο $8128 = 2^6(2^7-1)$.
```
Evidence: 2^4(2^5−1) = 496; 2^6·127 = 8128. sympy: perfect numbers below 10000 = 6, 28, 496, 8128.

OLD:
```
Ο «2216091.(2216091-1)» αποτελεί ένα χαρακτηριστικό παράδειγμα.
```
NEW:
```
Ο $2^{216090}(2^{216091}-1)$, με 130.100 ψηφία, αποτελεί ένα χαρακτηριστικό παράδειγμα από το 1985. Ως τον Δεκέμβριο του 2026 ο μεγαλύτερος γνωστός τέλειος αριθμός είναι ο $2^{136279840}(2^{136279841}-1)$, με 82.048.640 ψηφία.
```
Evidence: Lost exponents, and the first one must be 216090. Python len = 130100. mersenne.org/primes (fetched 26 Dec 2026): M216091 «1985 Sep 01 David Slowinski», perfect number 2^216090·(2^216091−1); last entry of the list M136279841 (2024 Oct 12). Digits floor(272559681·log10 2)+1 = 82048640.

OLD:
```
όπως και κάθε ακέραιος που δεν έχει
```
NEW:
```
όπως και κάθε ακέραιος μεγαλύτερος από τον 1 που δεν έχει
```
Evidence: 1 is not a prime.

OLD:
```
κατέληξαν στα 92 διαφορετικά άτομα,
```
NEW:
```
κατέληξαν στα χημικά στοιχεία (σήμερα γνωρίζουμε 118),
```
Evidence: Wikipedia Chemical element: «By November 2016, the IUPAC recognized a total of 118 elements. The first 94 occur naturally».

OLD:
```
Κατ’ αρχήν κανένας πρώτος δεν μπορεί είναι άρτιος.
```
NEW:
```
Κατ’ αρχήν κανένας πρώτος, εκτός από τον 2, δεν μπορεί να είναι άρτιος.
```
Evidence: 2 is an even prime (the post itself lists it in the next sentence); missing «να».

OLD:
```
ενώ στην τρίτη δεκάδα είναι τρεις, ο 23, ο 27 και ο 29 και στην τέταρτη ο 31, ο 37 και ο 39 και στην πέμπτη
```
NEW:
```
ενώ στην τρίτη δεκάδα είναι δύο, ο 23 και ο 29, στην τέταρτη ο 31 και ο 37 και στην πέμπτη
```
Evidence: 27 = 3·9 and 39 = 3·13 are composite. sympy primes ≤50: 2,3,5,7,11,13,17,19,23,29,31,37,41,43,47 = 15, so the total «δεκαπέντε» of the post is right.

OLD:
```
alt="Απλά Τέλειοι … (Πυθαγόρας)"
```
NEW:
```
alt="Εικόνα του άρθρου «Απλά Τέλειοι» από το lecturesbureau"
```
Evidence: Title text with dots as alt; the image could not be opened (see IMG 49).

## DUP 42 live-7563014712187540865
KEEP live 7563014712187540865 (https://www.eisatopon.gr/2022/07/999.html, «Πόσα ζεύγη πρώτων αριθμών έχουν άθροισμα 999;») / DELETE 42 (134834523260689141).
Reason: word for word the same one-sentence question with a decorative «999» picture. The live post has a reader comment, #42 has none. The live post already gives the answer 2 + 997 (checked: the only pair).

## DUP 44 live-7383067039051953703
KEEP live 7383067039051953703 (https://www.eisatopon.gr/2024/06/theorem-of-day-theorem-under.html, «Πρώτοι του Gauss: Φτάνουμε ως το άπειρο με βήματα φραγμένου μήκους;») / DELETE 44 (2399625064849827858).
Reason: 44 is one English sentence copied from Wikipedia plus «Read more» to that article. The live Greek post states the same problem, with definitions, the theorem of Gethner, Wagon and Wick, Tsuchimura's result and the 2026 OpenAI proof. No comments in 44. Its picture (the Gaussian primes with coordinates up to 7, with labels, and parts of a moat of width 2) is correct and clearer than the one in the live post; it could be moved there.

## TITLE 34: Ο Terence Tao για τους πρώτους αριθμούς (βίντεο) και το θεώρημα Green–Tao με παράδειγμα
## TITLE 35: Γιατί μόνο ο 2 και ο 5 είναι πρώτοι από όσους τελειώνουν σε 2 ή 5;
## TITLE 36: Άπειρο γινόμενο p/(p−1) για όλους τους πρώτους: Είναι πεπερασμένο ή άπειρο;
## TITLE 37: Τρεις κάρτες με 44, 59 και 38: Ποιοι πρώτοι αριθμοί κρύβονται πίσω;
## TITLE 38: Άθροισμα των πρώτων του Mersenne ως το 1000 και πλήθος των πρώτων ως το 1000
## TITLE 39: Πρώτος αριθμός με 70 ψηφία: Ο 10⁶⁹ + 69
## TITLE 40: Πρώτοι αριθμοί με επαναλήψεις του 42: 43, 4243, 424243, …
## TITLE 41: Πρώτοι αριθμοί 59, 599, 59999, …: Ένα 5 και μετά μόνο εννιάρια
## TITLE 42: Άθροισμα 999: Πόσα ζεύγη πρώτων αριθμών υπάρχουν;
## TITLE 44: Τάφρος του Gauss: Πρώτοι του Gauss και τάφρος πλάτους 2 γύρω από το 0
## TITLE 45: Ημερομηνία 27/4/2024: Πρώτοι αριθμοί από δυνάμεις των 27, 4 και 2024
## TITLE 46: Θερμοκρασίες με πρώτους αριθμούς σε Κελσίου και Φαρενάιτ: Γιατί είναι μόνο δύο;
## TITLE 47: Ημερομηνία 21/2/2024: Πρώτοι αριθμοί από το 21² και το 2024
## TITLE 49: Τέλειοι, πρώτοι και τριγωνικοί αριθμοί: Από τον Πυθαγόρα στον Ευκλείδη

## IMG 49: https://www.lecturesbureau.gr/1/wp-content/uploads/2017/04/post-763.jpg does not load here
curl gets an HTML page «One moment, please...» (bot protection) instead of a jpg, and in Chromium the image in our post has naturalWidth 0. It is hosted on the other site, so readers may also see a broken picture. Please look at the live post in a normal browser; if it is broken, remove the <img> or show the first perfect numbers 6, 28, 496, 8128.

## UNVERIFIED
- 34: length, date and spoken language of the video (YouTube shows a bot check here, WebSearch has nothing for the id). The text says only the title and the channel. Whether the embed plays was not tested; oembed answers normally.
- 45: the last three numbers (3,532, 6,838 and 9,807 digits) are only probable primes; factordb has no proof (status U).
- 49: «Ο Πυθαγόρας πίστευε ότι …» is the traditional attribution (MacTutor: «studied by Pythagoras and his followers»); left. The page at lecturesbureau.gr could not be compared with our text (bot protection).

## NOTES
- 47: seven of the fourteen lines were composite as printed; a minus sign had been lost. After the edit all fourteen are prime.
- 49: the verses say 3, 6, then 15; the next triangular number after 6 is 10 (15 comes one step later). Left, because it is quoted verse and the prose line under it lists 3, 6, 10, 15 correctly.
- 38, 41, 39, 40, 46: the pictures are right; every line was tested.
- 38 belongs to the Mersenne cluster but has its own statement: keep. 36 is not the same as the live post on Euler's proof (own question): keep.
- The pages of 43 and 48 were not checked (already deleted in pn1_rep_A.md).

## DESC
- 34: Βίντεο του Terence Tao για τους πρώτους αριθμούς, με το θεώρημα Green–Tao και μια πρόοδο δέκα πρώτων αριθμών.
- 35: Γιατί το 2 και το 5 είναι οι μόνοι πρώτοι που τελειώνουν σε 2 ή 5 και ποια τελικά ψηφία έχουν οι υπόλοιποι πρώτοι.
- 36: Το γινόμενο των p/(p−1) για όλους τους πρώτους αριθμούς: ερώτηση, απάντηση με απόδειξη και αριθμητικές τιμές.
- 37: Γρίφος με τρεις κάρτες 44, 59 και 38: βρείτε τους διαφορετικούς πρώτους στο πίσω μέρος, αν όλα τα αθροίσματα είναι ίσα.
- 38: Οι πρώτοι του Mersenne ως το 1000 έχουν άθροισμα 168, όσο και το πλήθος των πρώτων αριθμών ως το 1000.
- 39: Ο αριθμός 10⁶⁹ + 69 έχει 70 ψηφία και είναι πρώτος· για ποια k είναι πρώτος ο 10ᵏ + k.
- 40: Πέντε πρώτοι αριθμοί που προκύπτουν όταν επαναλάβουμε το 42 και προσθέσουμε 1, και πού σταματά το μοτίβο.
- 41: Ένα 5 και μετά μόνο εννιάρια: οι επτά πρώτοι αριθμοί αυτής της μορφής με ένα έως δεκατρία εννιάρια.
- 42: Πόσα ζεύγη πρώτων αριθμών έχουν άθροισμα 999; Σύντομο πρόβλημα με άρτιους και περιττούς.
- 44: Το πρόβλημα της τάφρου για τους πρώτους του Gauss και μια εικόνα με τμήματα τάφρου πλάτους 2.
- 45: Αθροίσματα ίδιων δυνάμεων των 27, 4 και 2024 ή 24 που είναι πρώτοι ή πιθανοί πρώτοι αριθμοί.
- 46: Οι −5 °C = 23 °F και 5 °C = 41 °F είναι οι μόνες θερμοκρασίες με πρώτους αριθμούς στις δύο κλίμακες, με εξήγηση.
- 47: Δεκατέσσερις πρώτοι αριθμοί από την ημερομηνία 21/2/2024, με αφαιρέσεις και προσθέσεις στο 21² = 441.
- 49: Άρθρο του Ανδρέα Ιωάννου Κασσέτα για τους τέλειους, τους πρώτους και τους τριγωνικούς αριθμούς.
