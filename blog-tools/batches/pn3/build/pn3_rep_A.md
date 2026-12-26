# pn3 group A: posts 0–12 (8 and 10 already deleted)

## 0 — Πρώτος ή σύνθετος (25 ψηφία)
OLD:
```
Επειδή ένας πρώτος αριθμός δεν μπορεί να διαιρεθεί με το $3$, αν βρούμε ότι αυτός ο αριθμός είναι, δεν θα είναι πρώτος.
```
NEW:
```
Ένας πρώτος αριθμός μεγαλύτερος του $3$ δεν διαιρείται με το $3$. Αν λοιπόν βρούμε ότι ο αριθμός μας διαιρείται με το $3$, δεν είναι πρώτος.
```
Evidence: The sentence was broken, and 3 itself is a prime divisible by 3.

OLD:
```
πρώτα διαγράψτε όλα τα μηδενικά και κάθε άλλο μονοψήφιο που διαιρείται με το $3$, κάτι που μας μεταφέρει γρήγορα από τον αρχικό αριθμό 5.230.096.303.003.196.309.630.967 στον 5217&nbsp;
```
NEW:
```
πρώτα διαγράψτε όλα τα μηδενικά και κάθε άλλο ψηφίο που διαιρείται με το $3$ (δηλαδή τα $3$, $6$ και $9$). Από τον αρχικό αριθμό μένουν τότε μόνο τα ψηφία $5$, $2$, $1$ και $7$.
```
Evidence: python: digits of 5230096303003196309630967 not divisible by 3 = 5, 2, 1, 7; sum 15; the full digit sum is 93 = 3·31.

OLD:
```
Έτσι ο $5.230.096.303.003.196.309.630,96$ δεν μπορεί να είναι πρώτος αριθμός.
```
NEW:
```
Έτσι ο αριθμός $5.230.096.303.003.196.309.630.967$ δεν είναι πρώτος. Η πλήρης ανάλυσή του σε πρώτους παράγοντες είναι:</div><div style="text-align: center;">$3\times 7\times 2671\times 44491\times$<br />$2.095.773.456.922.207$
```
Evidence: The number was mistyped («…630,96»). sympy factorint: 5230096303003196309630967 = 3 · 7 · 2671 · 44491 · 2095773456922207; product re-multiplied, all five factors prime (gmpy2; the last is below 2^64, so the test is a proof).

## 1 — Τύπος του Willans
OLD:
```
$12=2\times 3\times 5$
```
NEW:
```
$30=2\times 3\times 5$
```
Evidence: 2·3·5 = 30.

OLD:
```
Κατά συνέπεια οι πρώτοι αριθμοί «γεννούν» όλους τους φυσικούς αριθμούς.
```
NEW:
```
Κατά συνέπεια οι πρώτοι αριθμοί «γεννούν» όλους τους φυσικούς αριθμούς που είναι μεγαλύτεροι του $1$.
```
Evidence: 1 is not a product of primes (the post itself sets 1 apart in its first sentence).

OLD:
```
τους πρώτους αριθμούς;<span><!--more--></span>
```
NEW:
```
τους πρώτους αριθμούς;
```
Evidence: The jump break stands twice; the first one stays.

OLD:
```
την τιμή n=5 και να παίρναμε
```
NEW:
```
την τιμή $n=5$ και να παίρναμε
```
Evidence: Math delimiters.

OLD:
```
είναι περίπλοκος (;) τον αγνοούμε – και είναι ο εξής:
```
NEW:
```
είναι περίπλοκος (;) τον αγνοούμε. Τον δημοσίευσε ο C. P. Willans το 1964 και είναι ο εξής:
```
Evidence: en.wikipedia «Formula for primes»: «In 1964, Willans gave the formula p_n = 1 + Σ …» (The Mathematical Gazette 48, 413–415, «On formulae for the nth prime number»). Same formula as in the picture (01_01, 01_03). Computed: P_1…P_8 = 2, 3, 5, 7, 11, 13, 17, 19.

OLD:
```
Όταν παίρνει την τιμή $1$, τότε ο αριθμός $j$ είναι πρώτος, όταν παίρνει την τιμή $j=0$ είναι σύνθετος.&nbsp;
```
NEW:
```
Για $j>1$, όταν παίρνει την τιμή $1$ ο αριθμός $j$ είναι πρώτος, ενώ όταν παίρνει την τιμή $0$ είναι σύνθετος. Εξαίρεση είναι το $j=1$: ισχύει $F(1)=1$, αν και το $1$ δεν είναι πρώτος.&nbsp;
```
Evidence: «j=0» was a slip for F(j)=0. Computed F(1) = [cos²(2π)] = 1.

OLD:
```
$F(3)=[cos2π]=1$
```
NEW:
```
$F(3)=\left[\cos^2\pi\right]=1$
```
Evidence: (2!+1)/3 = 1, so F(3) = [cos²(π·1)] = 1; the post had «cos2π».

OLD:
```
$F(4)=[cos27π/4]=0$
```
NEW:
```
$F(4)=\left[\cos^2\frac{7\pi}{4}\right]=\left[\frac12\right]=0$
```
Evidence: (3!+1)/4 = 7/4, cos²(7π/4) = 1/2; the exponent was lost («cos27π/4»).

OLD:
```
http://primes.utm.edu/notes/proofs/Wilsons.html
```
NEW:
```
https://t5k.org/notes/proofs/Wilsons.html
```
Evidence: The site moved; https://t5k.org/notes/proofs/Wilsons.html answers 200 («A proof of Wilson's Theorem»).

OLD:
```
η έκφραση $(j-1)!+1$ διαιρείται ακριβώς με το $j$, μόνο όταν ο αριθμός $j$ είναι πρώτος.
```
NEW:
```
για $j>1$ η έκφραση $(j-1)!+1$ διαιρείται ακριβώς με το $j$ όταν ο αριθμός $j$ είναι πρώτος, και μόνο τότε.
```
Evidence: t5k.org: «Let p be an integer greater than one. p is prime if and only if (p-1)! ≡ -1 (mod p).»

OLD:
```
Μόνο που είναι αρκετά δύσχρηστη.&nbsp;
```
NEW:
```
Το άθροισμα των $F(j)$ από $j=1$ ως $m$ είναι το πλήθος των πρώτων ως το $m$, συν ένα. Όσο δεν ξεπερνά το $n$, η μεγάλη αγκύλη ισούται με $1$. Μόλις το ξεπεράσει, γίνεται $0$. Έτσι η αγκύλη δίνει $1$ ακριβώς για τα $m$ που είναι μικρότερα από τον n-στο πρώτο, και μαζί με το αρχικό $1$ βρίσκουμε τον ίδιο τον πρώτο. Για $n=3$, για παράδειγμα, οι όροι με $m=1,2,3,4$ δίνουν $1$ και όλοι οι επόμενοι $0$, άρα ο τρίτος πρώτος είναι $1+4=5$.</div><div style="text-align: justify;">Μόνο που η εξίσωση είναι πολύ δύσχρηστη.&nbsp;
```
Evidence: The post promised «τώρα μπορούμε να κατανοήσουμε την εξίσωση» and gave no explanation. Computed ΣF(j): m=1→1, 2→2, 3→3, 4→3, 5→4, … ; for 1 ≤ S ≤ n: 1 ≤ (n/S)^(1/n) ≤ n^(1/n) < 2, for S > n it is < 1; P_3 = 5. Same reading in en.wikipedia «Formula for primes»: «p_n = 1 + Σ [π(i) < n]».

OLD:
```
Για παράδειγμα αν αναζητούμε τον $121$ κατά σειρά πρώτο αριθμό τότε το παραγοντικό</div><div style="text-align: justify;">$(j-1)! = 120!$ είναι ένας πολύ μεγάλος αριθμός:
```
NEW:
```
Για παράδειγμα, για τον $121$ο κατά σειρά πρώτο αριθμό, που είναι ο $661$, το άθροισμα έχει $2^{121}$ όρους, πλήθος με $37$ ψηφία. Και ήδη για $j=121$ το παραγοντικό</div><div style="text-align: justify;">$(j-1)! = 120!$ είναι ένας τεράστιος αριθμός με $199$ ψηφία:
```
Evidence: 120! belongs to j = 121, not to the 121st prime (n = 121, where j goes up to 2^121). sympy: prime(121) = 661; 2^121 = 2658455991569831745807614120560689152 (37 digits); 120! has 199 digits and equals the picture 01_04 digit for digit.

## 2 — Αντίστροφη μέτρηση 9, 98, 987…
OLD:
```
<div style="text-align: justify;">Θα εμφανιστεί ποτέ ένας πρώτος αριθμός σε αυτή τη σειρά;
```
NEW:
```
<div style="text-align: justify;">Γράφουμε στη σειρά τα ψηφία 9, 8, 7, …, 1, 0 και μετά ξανά από το 9, προσθέτοντας κάθε φορά ένα ψηφίο στο τέλος. Θα εμφανιστεί ποτέ ένας πρώτος αριθμός σε αυτή τη σειρά;
```
Evidence: The rule of the sequence is stated so that the question is clear without counting the lines; the 13 lines of the post were checked against the rule.

OLD:
```
<div style="text-align: justify;">…</div>
```
NEW:
```
<div style="text-align: justify;">…</div>
<details style="margin-top:16px;">
<summary><strong>Απάντηση</strong></summary>
<p>Όχι, ποτέ. Κοιτάμε το τελευταίο ψηφίο:</p>
<ul>
<li>Αν είναι 0, 2, 4, 6 ή 8, ο αριθμός διαιρείται με το 2.</li>
<li>Αν είναι 5, ο αριθμός διαιρείται με το 5.</li>
<li>Αν είναι 1, 3, 7 ή 9, ο αριθμός διαιρείται με το 3.</li>
</ul>
<p>Για την τελευταία περίπτωση αρκεί το άθροισμα των ψηφίων. Κάθε πλήρης δεκάδα 9876543210 έχει άθροισμα 45, που διαιρείται με το 3. Στο τέλος μένει ένα κομμάτι με άθροισμα:</p>
<ul>
<li>9, αν σταματά στο 9,</li>
<li>9 + 8 + 7 = 24, αν σταματά στο 7,</li>
<li>9 + 8 + 7 + 6 + 5 + 4 + 3 = 42, αν σταματά στο 3,</li>
<li>9 + 8 + … + 1 = 45, αν σταματά στο 1.</li>
</ul>
<p>Όλα διαιρούνται με το 3. Επειδή κανένας όρος δεν είναι ο ίδιος το 2, το 3 ή το 5, όλοι είναι σύνθετοι. Την ίδια λύση έδωσε στα σχόλια ο αναγνώστης papadim.</p>
</details>
```
Evidence: The answer was missing. python: all of the first 3000 terms are divisible by 2, 3 or 5; residue sums 9, 24, 42, 45 are multiples of 3. Reader comment (papadim, 20/12/2023): «Όχι, διότι οι ζυγοί όροι είναι πολλαπλάσιοι του 2, οι λήγοντες σε 5 πολλαπλάσιοι του 5 και οι λήγοντες σε 1,3,7 ή 9 πολλαπλάσιοι του 3.»

## 4 — Βίντεο: κόσκινο του Ερατοσθένη
OLD:
```
<div style="text-align: center;"><div style="margin:18px auto;max-width:760px;">
```
NEW:
```
<p>Το κόσκινο του Ερατοσθένη βρίσκει όλους τους πρώτους αριθμούς ως έναν αριθμό \(N\), μόνο με διαγραφές. Γράφουμε τους αριθμούς από το 2 ως το \(N\). Κρατάμε το 2 και σβήνουμε τα μεγαλύτερα πολλαπλάσιά του. Ο επόμενος αριθμός που δεν έχει σβηστεί είναι πρώτος: τον κρατάμε και σβήνουμε τα δικά του πολλαπλάσια. Σταματάμε όταν το τετράγωνο του επόμενου πρώτου ξεπεράσει το \(N\).</p>
<p>Για \(N=100\) αρκούν οι πρώτοι 2, 3, 5 και 7, και μένουν 25 πρώτοι αριθμοί. Τη μέθοδο αναλυτικά θα τη βρείτε και <a href="https://www.eisatopon.gr/2026/11/blog-post_932.html">εδώ</a>.</p>
<p>Το βίντεο που ακολουθεί έχει τίτλο «Prime Numbers - Sieve of Eratosthenes», είναι στα αγγλικά και ανήκει στο κανάλι Region 10 ESC του YouTube.</p>
<div style="text-align: center;"><div style="margin:18px auto;max-width:760px;">
```
Evidence: Video alive: oembed title «Prime Numbers - Sieve of Eratosthenes», author «Region 10 ESC» (language English: also pn1_rep_A). sympy primepi(100) = 25, 11² = 121 > 100. The linked live post (title «Κόσκινο του Ερατοσθένη: Πώς βρίσκουμε βήμα προς βήμα τους πρώτους ως το 100») opens.

## 5 — Δίδυμοι πρώτοι, Zhang 2013
OLD:
```
ονομάζονται οι αριθμοί που διαιρούνται μόνο με την μονάδα και τον εαυτό τους.
```
NEW:
```
ονομάζονται οι φυσικοί αριθμοί, μεγαλύτεροι του 1, που διαιρούνται μόνο με τη μονάδα και τον εαυτό τους.
```
Evidence: 1 is not a prime (t5k.org: «An integer greater than one is called a prime number if …»).

OLD:
```
<i><u>O μαθηματικός Yitang Ζhang του Πανεπιστημίου του New&nbsp;
```
NEW:
```
<i><u>Ο μαθηματικός Yitang Zhang του Πανεπιστημίου του New&nbsp;
```
Evidence: Latin O in a Greek word, Greek Ζ in «Zhang».

OLD:
```
Hampsire&nbsp;</i>
```
NEW:
```
Hampshire&nbsp;</i>
```
Evidence: Spelling: University of New Hampshire (en.wikipedia «Yitang Zhang»).

OLD:
```
φαίνεται να έχει κάνει ένα σημαντικό βήμα όσον&nbsp;
```
NEW:
```
έκανε το 2013 ένα σημαντικό βήμα όσον&nbsp;
```
Evidence: The proof was published: Annals of Mathematics 179 (2014), 1121–1174.

OLD:
```
«γεννούν» όλους τους φυσικούς αριθμούς.</div>
```
NEW:
```
«γεννούν» όλους τους φυσικούς αριθμούς που είναι μεγαλύτεροι του 1.</div>
```
Evidence: 1 is not a product of primes.

OLD:
```
δεν έχει βρεθεί (μέχρι σήμερα) καμιά λογική στον τρόπο που διαδέχονται ο ένας τον άλλον, δεν υπάρχει δηλαδή μια αναδρομική σχέση που να μπορεί να τους υπολογίσει.
```
NEW:
```
δεν έχει βρεθεί (μέχρι σήμερα) ένας απλός κανόνας για τον τρόπο που διαδέχονται ο ένας τον άλλον. Υπάρχουν βέβαια τύποι που δίνουν τον n-στο πρώτο, όπως του Willans (1964), αλλά είναι πολύ δύσχρηστοι.
```
Evidence: The old claim is false: en.wikipedia «Formula for primes» gives Willans 1964 for the nth prime and has a section «Recurrence relations for primes»; recomputed for n = 1…8. The live batch post pn3#1 explains that formula.

OLD:
```
$2003663613 × 2^{195000 – 1}$ και $2003663613 × 2^{195000 + 1}$
```
NEW:
```
$2003663613\times 2^{195000}-1$ και<br />$2003663613\times 2^{195000}+1$
```
Evidence: The ∓1 stood in the exponent. Nature text (M. McKee, 14 May 2013) read at https://www.scientificamerican.com/article/first-proof-that-infinite-many-prime-numbers-come-in-pairs/: «2,003,663,613 × 2^195,000 − 1 and 2,003,663,613 × 2^195,000 + 1».

OLD:
```
υπάρχουν άπειροι δίδυμοι πρώτοι.</div>
```
NEW:
```
υπάρχουν άπειροι δίδυμοι πρώτοι. Ως τον Δεκέμβριο του 2026 η εικασία παραμένει ανοιχτή.</div>
```
Evidence: MathWorld TwinPrimeConjecture (read 26/12/2026): «It is not known if there are infinitely many such primes»; the 2026 results listed there concern polynomials over finite fields.

OLD:
```
$Ν!+2 , Ν! + 3 , … , Ν! + Ν$
```
NEW:
```
$N!+2,\ N!+3,\ \ldots,\ N!+N$
```
Evidence: Greek capital Ν inside math replaced by N; N!+k is divisible by k for 2 ≤ k ≤ N.

OLD:
```
η απόδειξή τους βασίστηκε σε μια άλλη αναπόδεικτη εικασία.
```
NEW:
```
η απόδειξή τους βασίστηκε σε μια άλλη αναπόδεικτη εικασία, την εικασία Elliott–Halberstam.
```
Evidence: Nature text (M. McKee, 14 May 2013) read at https://www.scientificamerican.com/article/first-proof-that-infinite-many-prime-numbers-come-in-pairs/: «They were assuming a conjecture that no one knows how to prove»; en.wikipedia «Twin prime»: «By assuming the Elliott–Halberstam conjecture or a slightly weaker version, they were able to show that there are infinitely many n such that at least two of n, n+2, n+6, n+8, n+12, n+18, or n+20 are prime».

OLD:
```
O μαθηματικός Yitang Ζhang του Πανεπιστημίου του New Hampsire φαίνεται να έχει κάνει ένα σημαντικό βήμα όσον αφορά την επίλυση της εικασίας των δίδυμων πρώτων.
```
NEW:
```
Το 2013 ο μαθηματικός Yitang Zhang του Πανεπιστημίου του New Hampshire έκανε ένα σημαντικό βήμα προς την επίλυση της εικασίας των δίδυμων πρώτων.
```
Evidence: As above (spelling, date, published proof).

OLD:
```
Απέδειξε ότι ο αριθμός των ζευγών των πρώτων αριθμών με διαφορά $70$ εκατομμύρια είναι άπειρος.
```
NEW:
```
Απέδειξε ότι υπάρχουν άπειρα ζεύγη πρώτων αριθμών που διαφέρουν κατά λιγότερο από $70$ εκατομμύρια.
```
Evidence: en.wikipedia «Yitang Zhang»: «there are infinitely many pairs of prime numbers that differ by less than 70 million». Not «difference 70 million».

OLD:
```
O Yitang Ζhang παρουσίασε την έρευνά του [δείτε <a href="http://golem.ph.utexas.edu/category/2013/05/bounded_gaps_between_primes.html">ΕΔΩ: golem</a>&nbsp;τα βασικά σημεία της μεθόδου που ακολούθησε] στις $13$ Μαΐου στο Πανεπιστήμιο του Harvard στη Μασαχουσέτη και την υπέβαλλε προς δημοσίευση στην επιθεώρηση Annals of Mathematics.
```
NEW:
```
Ο Yitang Zhang παρουσίασε την έρευνά του στις $13$ Μαΐου 2013 στο Πανεπιστήμιο του Harvard στη Μασαχουσέτη. Την είχε υποβάλει προς δημοσίευση στην επιθεώρηση Annals of Mathematics.
```
Evidence: Nature text (M. McKee, 14 May 2013) read at https://www.scientificamerican.com/article/first-proof-that-infinite-many-prime-numbers-come-in-pairs/: «Zhang presented his research on 13 May … at Harvard University … a referee report from the Annals of Mathematics, to which Zhang submitted his paper». golem.ph.utexas.edu does not open (http 503, https no connection, home page too), so the link is removed.

OLD:
```
Σύμφωνα με τον Goldfeld, <i>«Το άλμα από το $2$ μέχρι τα $70$ εκατομμύρια δεν είναι τίποτα, σε σύγκριση με την απόσταση μεταξύ των $70$ εκατομμυρίων και το άπειρο».</i>
```
NEW:
```
Όπως έγραψε το Nature, <i>το άλμα από το $2$ μέχρι τα $70$ εκατομμύρια δεν είναι τίποτα σε σύγκριση με το άλμα από τα $70$ εκατομμύρια στο άπειρο.</i>
```
Evidence: Wrong attribution. Nature text (M. McKee, 14 May 2013) read at https://www.scientificamerican.com/article/first-proof-that-infinite-many-prime-numbers-come-in-pairs/: the sentence «The jump from 2 to 70 million is nothing compared with the jump from 70 million to infinity.» is the journalist's; Goldfeld's quote is the next one, «If this is right, I'm absolutely astounded».

OLD:
```
Μέχρι τώρα πάντως δεν έχει βρεθεί λάθος στην απόδειξη του Yitang Ζhang.
```
NEW:
```
Η απόδειξη του Yitang Zhang ελέγχθηκε και δημοσιεύτηκε το 2014 στα Annals of Mathematics. Μέσα σε έναν χρόνο ο James Maynard, ο Terence Tao και η συνεργασία Polymath κατέβασαν το φράγμα από τα $70$ εκατομμύρια στο $246$. Για την εικασία θα έπρεπε να φτάσει στο $2$.
```
Evidence: en.wikipedia «Yitang Zhang»: Annals 179 (2014), 1121–1174; «Twin prime»: «One year after Zhang's announcement, the bound had been reduced to 246 … discovered independently by James Maynard and Terence Tao»; MathWorld: «Polymath (2014) established the unconditional bound … at most 246».

## 6 — Εικασία του Γκόλντμπαχ (2023)
OLD:
```
για κάθε $n ≧ 2$, $2n=p+q$
```
NEW:
```
για κάθε $n\ge 2$ ισχύει $2n=p+q$
```
Evidence: Notation.

OLD:
```
στην οποία έκανε μια πρώτη αναφορά στην εξής <a
```
NEW:
```
στο περιθώριο της οποίας διατύπωσε την εξής <a
```
Evidence: en.wikipedia «Goldbach's conjecture»: «He then proposed a second conjecture in the margin of his letter».

OLD:
```
<i>«Κάθε άρτιος μεγαλύτερος του $2$ μπορεί να γραφεί ως άθροισμα δύο πρώτων.»</i>
```
NEW:
```
<i>«Κάθε ακέραιος μεγαλύτερος του $2$ μπορεί να γραφεί ως άθροισμα τριών πρώτων.»</i>
```
Evidence: The letter of 7 June 1742 has the three-primes statement: «Es scheinet wenigstens, dass eine jede Zahl, die grösser ist als 2, ein aggregatum trium numerorum primorum sey» (en.wikipedia); MathWorld GoldbachConjecture quotes the same. The even/two-primes form is in Euler's answer.

OLD:
```
Έτσι σήμερα η αρχική θεωρία του Goldbach θα γραφόταν ως εξής:
```
NEW:
```
Έτσι σήμερα η αρχική εικασία του Goldbach θα γραφόταν ως εξής:
```
Evidence: It is a conjecture, not a theory.

OLD:
```
<i>«Κάθε περιττός μεγαλύτερος του $5$
```
NEW:
```
<i>«Κάθε ακέραιος μεγαλύτερος του $5$
```
Evidence: en.wikipedia: «A modern version of the marginal conjecture is: Every integer greater than 5 can be written as the sum of three primes.»

OLD:
```
Ο Όιλερ απάντησε με μία ισοδύναμη εκδοχή της εικασίας:Κάθε άρτιος
```
NEW:
```
Ο Όιλερ απάντησε στις $30$ Ιουνίου $1742$ με μία ισοδύναμη εκδοχή της εικασίας: κάθε άρτιος
```
Evidence: en.wikipedia: «Euler replied in a letter dated 30 June 1742»; missing space after the colon.

OLD:
```
προσθέτοντας ότι το δέχεται ως ένα πλήρως ορισμένο θεώρημα (”ein ganz gewisses Theorema”)
```
NEW:
```
προσθέτοντας ότι το θεωρεί απολύτως βέβαιο θεώρημα («ein ganz gewisses Theorema»)
```
Evidence: «ein ganz gewisses theorema» = «a completely certain theorem» (en.wikipedia), not «fully defined».

OLD:
```
Αυτή η προγενέστερη εικασία είναι σήμερα γνωστή ως “τριαδική” εικασία του Γκόλντμπαχ, ενώ η μεταγενέστερη ως “ισχυρή” ή “δυαδική” εικασία του Γκόλνμπαχ. Η εικασία ότι όλοι οι περιττοί αριθμοί μεγαλύτεροι του $9$ μπορούν να γραφτούν ως άθροισμα τριών περιττών πρώτων αριθμών καλείται ως η “αδύναμη” εικασία του Γκόλντμπαχ. Και οι δύο παραμένουν άλυτες μέχρι σήμερα.
```
NEW:
```
Η μορφή με τους δύο πρώτους είναι σήμερα γνωστή ως «ισχυρή» ή «δυαδική» εικασία του Γκόλντμπαχ και παραμένει άλυτη (Δεκέμβριος 2026). Με υπολογιστή έχει επαληθευτεί για όλους τους άρτιους ως το $4\cdot 10^{18}$.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">«Αδύναμη» ή «τριαδική» εικασία του Γκόλντμπαχ λέγεται η πρόταση ότι κάθε περιττός μεγαλύτερος του $5$ είναι άθροισμα τριών πρώτων, π.χ. $11=3+3+5$. Αυτή την απέδειξε το $2013$ ο Harald Helfgott. Τον Νοέμβριο του $2026$ ανακοινώθηκε ότι η απόδειξή του, που ξεπερνά τις $500$ σελίδες, επαληθεύτηκε και τυπικά με υπολογιστή.
```
Evidence: MathWorld GoldbachConjecture (read 26/12/2026): «It remains open. … The related weak Goldbach conjecture, concerning sums of three primes, is now a theorem»; WeakGoldbachConjecture: «It is now a theorem, proved by Helfgott (2013, 2014)». Quanta, 11/11/2026 (https://www.quantamagazine.org/updates/transformation/ais-ability-to-autoformalize-proofs-is-changing-math/): «more than 500 pages … Helfgott's proof of the ternary Goldbach conjecture, it too, has been formally verified, as of November 10»; example «11 = 3 + 3 + 5». Verification to 4·10^18: Oliveira e Silva, Herzog, Pardi 2014 (en.wikipedia). «Greater than 9» was also wrong: 9 = 3+3+3.

OLD:
```
υπάρχει ένας μεγάλος αριθμός από διαδεδομένες αποδείξεις της εικασίας του Γκόλντμπαχ, από τις οποίες όμως καμία δεν έχει γίνει ακόμα αποδεκτή από την μαθηματική κοινότητα.
```
NEW:
```
υπάρχει ένας μεγάλος αριθμός από υποτιθέμενες αποδείξεις της εικασίας του Γκόλντμπαχ, από τις οποίες όμως καμία δεν έχει γίνει αποδεκτή από τη μαθηματική κοινότητα.
```
Evidence: Wording: they are claimed proofs. MathWorld: «It remains open.»

OLD:
```
προσέφερε το βραβείο του ενός εκατομμυρίου δολαρίων σε όποιον αποδείκνυε την εικασία του Γκόλντμπαχ μέσα στο χρονικό διάστημα από τις 10 Μαρτίου 2000 μέχρι
```
NEW:
```
προσέφερε βραβείο ενός εκατομμυρίου δολαρίων σε όποιον αποδείκνυε την εικασία του Γκόλντμπαχ μέσα στο χρονικό διάστημα από τις 20 Μαρτίου 2000 μέχρι
```
Evidence: MathWorld GoldbachConjecture: «Faber and Faber offered a prize to anyone who proved Goldbach's conjecture between March 20, 2000 and March 20, 2002, but the prize went unclaimed».

OLD:
```
Από wikipedia.
```
NEW:
```
Πηγή: Wikipedia.
```
Evidence: Wording.

## 7 — Βίντεο: The Music of the Primes
OLD:
```
<div style="text-align: center;"><div style="margin:18px auto;max-width:760px;">
```
NEW:
```
<p>«The Music of the Primes» είναι ο τίτλος του βιβλίου που εξέδωσε το 2003 ο Marcus du Sautoy, καθηγητής μαθηματικών στο Πανεπιστήμιο της Οξφόρδης. Αφηγείται την ιστορία της έρευνας για τους πρώτους αριθμούς, με κέντρο την υπόθεση του Riemann.</p>
<p>Η υπόθεση του Riemann λέει ότι όλα τα μη τετριμμένα μηδενικά της συνάρτησης \(\zeta(s)\) έχουν πραγματικό μέρος \(\frac12\). Αν ισχύει, ελέγχει πόσο απέχει το πλήθος των πρώτων ως έναν αριθμό από την εκτίμηση που δίνει το θεώρημα των πρώτων αριθμών. Για τις εξελίξεις του 2026 δείτε <a href="https://www.eisatopon.gr/2026/11/ai-17.html">την ανάρτηση για την απόδειξη που ανακοινώθηκε</a>.</p>
<p>Το βίντεο που ακολουθεί έχει τον ίδιο τίτλο, είναι στα αγγλικά και ανήκει στο κανάλι PoincareDuality του YouTube.</p>
<div style="text-align: center;"><div style="margin:18px auto;max-width:760px;">
```
Evidence: Video alive: oembed title «The Music of the Primes - Marcus du Sautoy», author «PoincareDuality». en.wikipedia «The Music of the Primes»: «a 2003 book by Marcus du Sautoy, a professor in mathematics at the University of Oxford, on the history of prime number theory. In particular he examines the Riemann hypothesis»; publisher Fourth Estate. Riemann statement and the 2026 announcement: live post 9033668864485134590 (opened).

## 9 — Ρεκόρ M77232917 (2018)
OLD:
```
Μια διεθνής ερευνητική ομάδα, με τη βοήθεια διασυνδεμένων υπολογιστών από όλο τον κόσμο, ανακάλυψε τον μεγαλύτερο μέχρι σήμερα πρώτο αριθμό,
```
NEW:
```
<strong>Η είδηση είναι του Ιανουαρίου 2018 και το ρεκόρ έχει πια σπάσει.</strong> Τον Δεκέμβριο του 2018 βρέθηκε ο M82589933, με 24.862.048 ψηφία. Ως τον Δεκέμβριο του 2026 ο μεγαλύτερος γνωστός πρώτος είναι ο M136279841, με 41.024.320 ψηφία, που βρέθηκε τον Οκτώβριο του 2024.</div>
<div style="text-align: justify;">
<br /></div>
<div style="text-align: justify;">
Μια διεθνής ερευνητική ομάδα, με τη βοήθεια διασυνδεμένων υπολογιστών από όλο τον κόσμο, ανακάλυψε τον μεγαλύτερο ως τότε γνωστό πρώτο αριθμό,
```
Evidence: https://www.mersenne.org/primes/ (read 26/12/2026): #51 2^82589933−1, 24 862 048 digits, 2018 Dec 07; #52* 2^136279841−1, 41 024 320 digits, 2024 Oct 12; no later entry. en.wikipedia: «The largest known prime number as of December 2026 is 2^136,279,841 − 1». mpmath: digit counts 23249425, 22338618, 41024320 for the exponents 77232917, 74207281, 136279841.

OLD:
```
src="http://s.kathimerini.gr/resources/2018-01/14s9mathimatika-thumb-large-thumb-large.jpg" alt="Ανακαλύφθηκε ο μεγαλύτερος πρώτος αριθμός με πάνω από 23 εκατομμύρια ψηφία"
```
NEW:
```
src="https://s.kathimerini.gr/resources/2018-01/14s9mathimatika-thumb-large-thumb-large.jpg" alt="Χέρι με μολύβι πάνω σε σελίδα με γραφικές παραστάσεις"
```
Evidence: http answers 403, https answers 200 (JPEG 960×599, viewed: a hand with a pencil on a page of graphs).

OLD:
```
Ο νέος αριθμός, γνωστός με την κωδική ονομασία M77232917, διαθέτει
```
NEW:
```
Ο αριθμός αυτός, γνωστός με την κωδική ονομασία M77232917, διαθέτει
```
Evidence: Dated wording.

OLD:
```
από το όνομα του Γάλλου μοναχού του 17ου αιώνα Μαρέν Μαρσέλ που τους μελέτησε πρώτος. Πρόκειται για τον 50ό κατά σειρά αριθμό Μερσέν που έχει ποτέ βρεθεί.
```
NEW:
```
από το όνομα του Γάλλου μοναχού του 17ου αιώνα Μαρέν Μερσέν, που τους μελέτησε. Τέτοιοι πρώτοι απασχολούσαν ήδη τον Ευκλείδη. Ήταν ο 50ός πρώτος του Μερσέν που είχε βρεθεί.
```
Evidence: The name was wrong (Marin Mersenne) and he was not first: GIMPS press release https://www.mersenne.org/primes/press/M77232917.html: «Mersenne primes have been central to number theory since they were first discussed by Euclid about 350 BC»; «the 50th known Mersenne prime ever discovered».

OLD:
```
χρησιμοποίησε τέσσερις υπολογιστές άλλων εθελοντών για να επιβεβαιώσει το αποτέλεσμα.
```
NEW:
```
επιβεβαίωσε το αποτέλεσμα με τέσσερα διαφορετικά προγράμματα σε διαφορετικούς υπολογιστές.
```
Evidence: Press release: «independently verified using four different programs on four different hardware configurations» (it then lists five runs).

OLD:
```
Όμως η ανακάλυψη του νέου μεγαλύτερου πρώτου αριθμού δεν αναμένεται να έχει κάποια άμεση πρακτική χρησιμότητα.
```
NEW:
```
Όμως ένας τόσο μεγάλος πρώτος αριθμός δεν έχει άμεση πρακτική χρησιμότητα.
```
Evidence: Press release: «At present there are few practical uses for this new large prime»; en.wikipedia: «primes with millions of digits are not» used for cryptography.

OLD:
```
Ο επόμενος πιο φιλόδοξος στόχος του προγράμματος GIMPS είναι να βρει ένα πρώτο αριθμό με 100 εκατομμύρια ψηφία, πράγμα που θα πλουτίσει κατά 150.000 δολάρια όποιον τον βρει, καθώς το βραβείο θα είναι πολύ μεγαλύτερο.
```
NEW:
```
Ο επόμενος πιο φιλόδοξος στόχος του προγράμματος GIMPS είναι ένας πρώτος αριθμός με 100 εκατομμύρια ψηφία. Για αυτόν το Electronic Frontier Foundation έχει προκηρύξει βραβείο 150.000 δολαρίων. Αν τον βρει η GIMPS, ο εθελοντής που θα τον ανακαλύψει παίρνει 50.000 δολάρια.
```
Evidence: The finder does not get $150,000: https://www.mersenne.org/legal/ «100 Million Digit Prime Award of USD $50,000.00 Awarded to a GIMPS Participant … each Participant assigns all interest in this [EFF $150,000] award entirely to GIMPS».

## 11 — Εικασία του Γκόλντμπαχ (2015, 1 σχόλιο)
OLD:
```
έτσι ώστε για κάθε $n ≧ 2$, $2n = p + q$, όπου
```
NEW:
```
έτσι ώστε για κάθε $n\ge 2$ να ισχύει $2n = p + q$, όπου
```
Evidence: Notation, syntax.

OLD:
```
$14 = 3 + 11 = 7 + 7$ κτλ.</div>
```
NEW:
```
$14 = 3 + 11 = 7 + 7$ κτλ.<br /><br />Ως τον Δεκέμβριο του 2026 η εικασία δεν έχει αποδειχθεί. Έχει όμως επαληθευτεί με υπολογιστή για όλους τους άρτιους ως το $4\cdot 10^{18}$.</div>
```
Evidence: The six decompositions were recomputed (complete). MathWorld GoldbachConjecture (read 26/12/2026): «It remains open»; en.wikipedia: «verified the conjecture for n ≤ 4×10^18 … as of 2013».

## 12 — Fermat και 1601 (1 σχόλιο)
OLD:
```
γεννήθηκε στις 17 Αυγούστου 1601. Παρεμπιπτόντως ο αριθμός&nbsp;
```
NEW:
```
γεννήθηκε, σύμφωνα με τις περισσότερες πηγές, στις 17 Αυγούστου 1601 στο Beaumont-de-Lomagne της Γαλλίας. Κάποιες πηγές δίνουν ως έτος γέννησης το 1607. Παρεμπιπτόντως ο αριθμός&nbsp;
```
Evidence: MacTutor: «Born 17 August 1601 Beaumont-de-Lomagne, France». en.wikipedia: «Most sources give Fermat's birth year as 1601; Some sources give Fermat's birth year as 1607, however, recent research suggests this was the year a half-brother called Piere was born».

OLD:
```
είναι πρώτος.</div>
<div style="text-align: justify;">
<span style="background-color: #38761d; color: #ffe599; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 18px;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px;">&nbsp;&nbsp;www.eisatopon.blogspot.com &nbsp; &nbsp;&nbsp;</span></div>
```
NEW:
```
είναι πρώτος και γράφεται ως άθροισμα δύο τετραγώνων. Αυτό ταιριάζει με ένα από τα πιο γνωστά θεωρήματα του Φερμά: ένας περιττός πρώτος είναι άθροισμα δύο τετραγώνων ακριβώς όταν αφήνει υπόλοιπο $1$ στη διαίρεση με το $4$. Πράγματι, $1601=4\cdot 400+1$.</div>
<div style="text-align: justify;">
Αντίθετα, και ο $1607$ είναι πρώτος, αλλά $1607=4\cdot 401+3$, άρα δεν είναι άθροισμα δύο τετραγώνων.</div>
```
Evidence: sympy: 1601 and 1607 prime; 1² + 40² = 1601; 1601 mod 4 = 1, 1607 mod 4 = 3; brute force: 1601 = 1²+40² only, 1607 has no representation. The coloured banner with the old address www.eisatopon.blogspot.com (the blog's own signature) is removed. Theorem: MathWorld, https://mathworld.wolfram.com/Fermats4nPlus1Theorem.html .

## DUP 3 live-5952939441975718734
KEEP live 5952939441975718734 (https://www.eisatopon.gr/2026/11/6400-6399-8.html, answers 200) / DELETE pn3#3 (5775169657982793792). The same number, the same facts (Dubner 1991, 6400 digits, all 9 except one 8 in the 48th place). The live post says more (47 nines, then 8, then 6.352 nines; Dubner; sources). #3 only adds the wall of 6400 digits; I checked it: exactly 6400 digits, one 8 at position 48, equal to 10^6400 − 10^6352 − 1. Replies 0. If #3 stays, no correction is needed in the text, but the digits need word-break: break-all.

## IMG 6: the portrait labelled «Christian Goldbach» is Hermann Grassmann (same engraving as in MacTutor). Removed by an edit. If a picture is wanted, use the letter of 7 June 1742 (Wikimedia Commons, File:Letter Goldbach-Euler.jpg).

## IMG 11: the left portrait on the slide is Hermann Grassmann, not Goldbach. A caption under the picture says so (edit above). The formula on the slide («Για κάθε n≥2, 2n = p + q, όπου p, q πρώτοι αριθμοί»), the letter and Euler are right. A clean replacement would be the letter alone.

## TITLE 0: Είναι πρώτος ο 5.230.096.303.003.196.309.630.967; Έλεγχος σε λίγα δευτερόλεπτα
## TITLE 1: Τύπος που δίνει τον n-στο πρώτο αριθμό: Η εξίσωση του Willans και πώς λειτουργεί
## TITLE 2: Αντίστροφη μέτρηση 9, 98, 987, 9876…: Θα εμφανιστεί ποτέ πρώτος αριθμός;
## TITLE 3: Ο πρώτος αριθμός 10⁶⁴⁰⁰ − 10⁶³⁵² − 1 με όλα τα 6.400 ψηφία του
## TITLE 4: Κόσκινο του Ερατοσθένη: Βίντεο για την εύρεση των πρώτων αριθμών (στα αγγλικά)
## TITLE 5: Δίδυμοι πρώτοι αριθμοί: Η εικασία, ο Zhang και τα κενά κάτω από 70 εκατομμύρια
## TITLE 6: Εικασία του Γκόλντμπαχ: Ιστορία, ισχυρή και αδύναμη μορφή, προσπάθειες απόδειξης
## TITLE 7: «The Music of the Primes»: Βίντεο του Marcus du Sautoy για τους πρώτους αριθμούς
## TITLE 9: Ο πρώτος αριθμός M77232917 με 23.249.425 ψηφία: Το ρεκόρ του 2018
## TITLE 11: Κάθε άρτιος μεγαλύτερος του 2 άθροισμα δύο πρώτων; Η εικασία του Κρίστιαν Γκόλντμπαχ
## TITLE 12: Fermat και 1601: Το έτος γέννησής του είναι πρώτος και άθροισμα δύο τετραγώνων

## UNVERIFIED
- 9: the statement of Curtis Cooper («λίγο λυπημένος που έχασε το ρεκόρ τόσο γρήγορα», «14 χρόνια σκληρής δουλειάς»). Two searches (Guardian, New Scientist, press release) did not find the original. The «14 years» fits the GIMPS press release («hunting for big primes with GIMPS for over 14 years»). Caldwell's «dead cats» quote is confirmed (Newsweek, citing The Guardian). «Είναι σαν να ρωτάει κανείς … γιατί ανεβαίνει σε ένα βουνό» was not found either. Both are left as the news agency (ΑΠΕ-ΜΠΕ) printed them.

## NOTES
- 1: all pictures checked. Formula pictures 01_01 and 01_03 are the same formula and right; F(j) right; 120! right digit for digit (199 digits). The photo collage shows 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, all prime.
- 1, pn1#30, pn2#20 (Willans): pn1_rep_B decided that all stay.
- 4: pn1_rep_A decided that the video stays. Language and channel only; I did not watch the content.
- 5: cluster decision of pn1_rep_A kept (pn3#5 stays, pn3#15 goes). nature.com gives 503 to scripts (bot block), link kept. The photo from physicsgg.files.wordpress.com opens. Woit's page opens.
- 6 and 11: same subject. #6 is the long article, #11 has a reader comment and the biographical lines, so both stay.
- 7: YouTube answers 429 to scripts for the page itself; only oembed was read, so nothing is said about place or date of the recording.
- 9: pn1_rep_B decided that it stays, if dated (done in the text and the title).
- 12: the MAA Convergence article «When Was Pierre de Fermat Born?» (cited in Wikipedia for the year) did not open from here.
- 0: the phrase «μέσα σε 19 δευτερόλεπτα» belongs to the puzzle; the picture is decorative (man in front of a clock).

## DESC
- 0: Πώς ελέγχουμε με το άθροισμα των ψηφίων αν ένας αριθμός με 25 ψηφία διαιρείται με το 3, και η πλήρης ανάλυσή του σε πρώτους παράγοντες.
- 1: Ο τύπος του Willans (1964) για τον n-στο πρώτο αριθμό, η συνάρτηση F(j) με το θεώρημα του Wilson και γιατί ο τύπος είναι δύσχρηστος.
- 2: Οι αριθμοί 9, 98, 987, 9876… σχηματίζονται με αντίστροφη μέτρηση των ψηφίων. Εξετάζουμε αν κάποιος είναι πρώτος, με πλήρη απάντηση.
- 3: Ο πρώτος αριθμός του Harvey Dubner (1991) με 6.400 ψηφία: όλα 9 εκτός από ένα 8 στην 48η θέση, γραμμένος ολόκληρος.
- 4: Πώς λειτουργεί το κόσκινο του Ερατοσθένη για την εύρεση των πρώτων αριθμών, με παράδειγμα ως το 100 και βίντεο στα αγγλικά.
- 5: Τι λέει η εικασία των δίδυμων πρώτων, τι απέδειξε ο Yitang Zhang το 2013 για τα κενά ανάμεσα στους πρώτους και πώς το φράγμα έφτασε στο 246.
- 6: Η εικασία του Γκόλντμπαχ: η επιστολή στον Όιλερ το 1742, η ισχυρή μορφή που μένει άλυτη και η αδύναμη που απέδειξε ο Helfgott.
- 7: Βίντεο του Marcus du Sautoy με τίτλο «The Music of the Primes» και λίγα λόγια για το ομώνυμο βιβλίο και την υπόθεση του Riemann.
- 9: Η είδηση του 2018 για τον M77232917 με 23.249.425 ψηφία: ποιος τον βρήκε, πώς επαληθεύτηκε και ποιος είναι ο σημερινός κάτοχος του ρεκόρ.
- 11: Ποιος ήταν ο Κρίστιαν Γκόλντμπαχ, τι λέει η εικασία του για τους άρτιους αριθμούς και παραδείγματα από το 4 ως το 14.
- 12: Ο Πιερ ντε Φερμά γεννήθηκε το 1601, αριθμό πρώτο που γράφεται 1² + 40², όπως προβλέπει το θεώρημά του για τα δύο τετράγωνα.
