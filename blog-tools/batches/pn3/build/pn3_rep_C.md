# pn3 group C: posts 26–37 (33 skipped: already deleted)

## 26 — Ο πρώτος 134757431 ως άθροισμα δυνάμεων με βάσεις και εκθέτες 1–9: Τρεις τρόποι
OLD:
```
μπορεί να γραφεί με τρεις διαφορετικούς τρόπους ως άθροισμα δυνάμεων, χρησιμοποιώντας όλα τα ψηφία από το 1 έως το 9, από δύο φορές. Μία φορά ως βάση της δύναμης και μία ως εκθέτης.
```
NEW:
```
μπορεί να γραφεί με τρεις διαφορετικούς τρόπους ως άθροισμα εννέα δυνάμεων, στις οποίες κάθε ψηφίο από το 1 έως το 9 εμφανίζεται δύο φορές: μία ως βάση και μία ως εκθέτης.
```
Evidence: pn3C_a.py: all three sums = 134757431, exponents in each = 1..9 once each, isprime True; over all 9! permutations exactly 3 give this number. The sentence was broken («από δύο φορές. Μία φορά…»).

OLD:
```
$134757431 = 1^7+2^3+3^8+4^5+5^4+6^2+7^1+8^9+9^6$<br />
$= 1^7+2^5+3^8+4^1+5^2+6^4+7^3+8^9+9^6$<br />
$= 1^7+2^8+3^4+4^2+5^3+6^5+7^1+8^9+9^6$.<br />
```
NEW:
```
\[
\begin{aligned}
134757431 ={}&amp; 1^7+2^3+3^8+4^5+5^4\\
&amp;+6^2+7^1+8^9+9^6\\[4pt]
={}&amp; 1^7+2^5+3^8+4^1+5^2\\
&amp;+6^4+7^3+8^9+9^6\\[4pt]
={}&amp; 1^7+2^8+3^4+4^2+5^3\\
&amp;+6^5+7^1+8^9+9^6
\end{aligned}
\]
<p style="text-align: justify;">Ο 134757431 διαβάζεται ίδιος και ανάποδα. Είναι μάλιστα ο μοναδικός παλινδρομικός πρώτος αριθμός που γράφεται με τρεις τέτοιους τρόπους. Την ιδιότητα την έχει καταγράψει ο Carlos Rivera στη συλλογή Prime Curios!.</p>
```
Evidence: Same three sums, split over two lines each for a 390 px screen (rule 7d). Prime Curios https://t5k.org/curios/page.php/134757431.html : «134757431 is the only nine-digit palindromic prime which can be expressed in three distinct ways powering all the integers 1 to 9 … [ Rivera ]». pn3C_c.py over all 9! exponent orders: 243 primes have 3 or more ways, the only palindrome among them is 134757431 (3 ways).

OLD:
```
<div style="text-align: center;"><img style="background-color: #ffe599;color: #333333;font-family: 'Trebuchet MS', Trebuchet, sans-serif;font-size: 16px;line-height: 22px;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="http://www.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Αριθμός 134757431"/><span style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;">&nbsp;</span><img style="background-color: #ffe599;color: #333333;font-family: 'Trebuchet MS', Trebuchet, sans-serif;font-size: 16px;line-height: 22px;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="http://www.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Αριθμός 134757431 - Εικόνα 2"/> </div>
```
NEW:
```

```
Evidence: Two decorative bars (http://www.clarku.edu/~djoyce/trig/bar.gif), no content, hot-linked over http.

## 27 — Διαδοχικοί αριθμοί που είναι γινόμενα διαδοχικών πρώτων, όπως οι 4199 και 4200
OLD:
```
Tα παρακάτω ζεύγη αριθμών έχουν τις εξής ιδιότητες:<div>
```
NEW:
```
Τα παρακάτω ζεύγη αριθμών έχουν τις εξής ιδιότητες:<div>
```
Evidence: Latin T in «Tα».

OLD:
```
2. αναλύονται σε γινόμενο <u>διαδοχικών</u> πρώτων αριθμών.</div>
```
NEW:
```
2. ο καθένας αναλύεται σε γινόμενο <u>διαδοχικών</u> πρώτων αριθμών (κάθε πρώτος μπορεί να εμφανίζεται και σε δύναμη).</div>
```
Evidence: sympy: 384=2^7·3, 385=5·7·11, 539=7²·11, 540=2²·3³·5, 2430=2·3^5·5, 2431=11·13·17, 4199=13·17·19, 4200=2³·3·5²·7: exponents > 1 are used, so the condition must say it.

OLD:
```
Μπορείτε να βρείτε τέτοια άλλα ζεύγη αριθμών;</div>
```
NEW:
```
Μπορείτε να βρείτε άλλα τέτοια ζεύγη αριθμών;</div>
<details style="margin: 14px 0;"><summary style="cursor: pointer; font-weight: bold;">Απάντηση</summary>
<p>Ναι. Αν ζητήσουμε κάθε αριθμός να έχει τουλάχιστον δύο διαφορετικούς πρώτους παράγοντες, κάτω από το 10.000 υπάρχουν άλλα επτά ζεύγη:</p>
<p>(35, 36), (143, 144), (323, 324), (899, 900), (3599, 3600), (4374, 4375), (5183, 5184).</p>
<p>Για παράδειγμα, \(4374 = 2 \cdot 3^7\) και \(4375 = 5^4 \cdot 7\).</p>
<p>Τα άλλα έξι προκύπτουν από δίδυμους πρώτους \(p\) και \(p+2\), γιατί</p>
\[ p(p+2) = (p+1)^2 - 1. \]
<p>Αρκεί ο \(p+1\) να αναλύεται σε διαδοχικούς πρώτους. Με \(p = 11\) παίρνουμε \(143 = 11 \cdot 13\) και \(144 = 2^4 \cdot 3^2\).</p>
</details>
```
Evidence: pn3C_f.py, all n < 10000 with ≥ 2 distinct consecutive prime factors in both n and n+1: (35,36), (143,144), (323,324), (384,385), (539,540), (899,900), (2430,2431), (3599,3600), (4199,4200), (4374,4375), (5183,5184). Minus the four of the post = 7. Of these only 4374 is not of the form p(p+2) (35=5·7, 143=11·13, 323=17·19, 899=29·31, 3599=59·61, 5183=71·73). 4374=2·3^7, 4375=5^4·7, 143=11·13, 144=2^4·3^2. The question had no answer.

OLD:
```
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="http://www.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Διαδοχικοί πρώτοι"/>&nbsp;<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="http://www.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Διαδοχικοί πρώτοι - Εικόνα 2"/> </div>
```
NEW:
```

```
Evidence: Two decorative bars from www.clarku.edu, no content.

## 28 — Αναλύστε σε πρώτους παράγοντες τους αριθμούς 111, 1111, …, 111111111
OLD:
```
Οι παρακάτω αριθμοί είναι γινόμενα πρώτων αριθμών π.χ<br />
111 = 3x37.<br />
```
NEW:
```
Οι παρακάτω αριθμοί, που γράφονται μόνο με το ψηφίο 1, είναι γινόμενα πρώτων αριθμών, π.χ.<br />
111 = 3 · 37.<br />
```
Evidence: sympy: 111=3·37; none of 111…111111111 is prime. «π.χ» without final dot, letter x as multiplication sign.

OLD:
```
Αναλύστε και τους υπόλοιπους αριθμούς σε γινόμενα πρώτων παραγόντων.</span> </div>
```
NEW:
```
Αναλύστε και τους υπόλοιπους αριθμούς σε γινόμενα πρώτων παραγόντων.</span> </div>
<details style="margin: 14px 0;"><summary style="cursor: pointer; font-weight: bold;">Απάντηση</summary>
\[
\begin{aligned}
111 &amp;= 3 \cdot 37\\
1111 &amp;= 11 \cdot 101\\
11111 &amp;= 41 \cdot 271\\
111111 &amp;= 3 \cdot 7 \cdot 11 \cdot 13 \cdot 37\\
1111111 &amp;= 239 \cdot 4649\\
11111111 &amp;= 11 \cdot 73 \cdot 101 \cdot 137\\
111111111 &amp;= 3^2 \cdot 37 \cdot 333667
\end{aligned}
\]
</details>
```
Evidence: sympy factorint: 111={3: 1, 37: 1}; 1111={11: 1, 101: 1}; 11111={41: 1, 271: 1}; 111111={3: 1, 7: 1, 11: 1, 13: 1, 37: 1}; 1111111={239: 1, 4649: 1}; 11111111={11: 1, 73: 1, 101: 1, 137: 1}; 111111111={3: 2, 37: 1, 333667: 1}. The exercise had no answer.

## 29 — Πρώτος αριθμός και σε κάθε κόψιμο από τα δεξιά, όπως ο 7331: Βρείτε έναν μεγαλύτερο
OLD:
```
Ένας σούπερ πρώτος αριθμός είναι ένας ακέραιος αριθμός (όπως ο 7331), που όλα από τα αριστερά προς τα δεξιά - μέρη του αριθμού είναι πρώτοι. Για τον πρώτο αριθμό 7331 τα μέρη του 7, 73, 733, και 7331, είναι όλοι πρώτοι αριθμοί. Βρείτε έναν μεγαλύτερο σούπερ πρώτο αριθμό από τον 7331.</div>
```
NEW:
```
Σούπερ πρώτος λέγεται εδώ ένας πρώτος αριθμός που μένει πρώτος όσα ψηφία κι αν κόψουμε από τα δεξιά του. Για παράδειγμα, στον 7331 τα αρχικά τμήματα 7, 73, 733 και 7331 είναι όλα πρώτοι αριθμοί. Βρείτε έναν σούπερ πρώτο αριθμό μεγαλύτερο από τον 7331.</div>
<details style="margin: 14px 0; clear: both;"><summary style="cursor: pointer; font-weight: bold;">Απάντηση</summary>
<p>Ο αμέσως μεγαλύτερος είναι ο 7333, με τμήματα 7, 73, 733, 7333. Άλλη λύση, που έδωσε αναγνώστης στα σχόλια, είναι ο 73313: οι 7, 73, 733, 7331 και 73313 είναι όλοι πρώτοι.</p>
<p>Υπάρχουν συνολικά 83 τέτοιοι αριθμοί στο δεκαδικό σύστημα και ο μεγαλύτερος είναι ο 73939133. Στην αγγλική βιβλιογραφία λέγονται right-truncatable primes, ενώ ο όρος super-prime χρησιμοποιείται συνήθως για κάτι άλλο: για τους πρώτους που βρίσκονται σε θέση με πρώτο αύξοντα αριθμό (3, 5, 11, 17, 31, …).</p>
</details>
```
Evidence: The definition was ungrammatical and unclear. pn3C_b.py: 83 right-truncatable primes, max 73939133, next after 7331 is 7333; 7,73,733,7331,73313 all prime (reader comment of 2012-06-22, Doloros: a=73313). Wikipedia Truncatable_prime: «There are 83 right-truncatable primes … The largest is the 8-digit 73939133». Wikipedia Super-prime: «prime numbers that occupy prime-numbered positions … 3, 5, 11, 17, 31, 41».

## 30 — Κυκλικοί πρώτοι αριθμοί, όπως ο 197: Πόσοι είναι μικρότεροι από το 1.000.000;
OLD:
```
επειδή όλες οι εναλλαγές των ψηφίων του:&nbsp;</div>
```
NEW:
```
επειδή όλες οι κυκλικές μεταθέσεις των ψηφίων του (μεταφέρουμε κάθε φορά το πρώτο ψηφίο στο τέλος):&nbsp;</div>
```
Evidence: Not all rearrangements: 179 is prime, but 791=7·113 and 917=7·131 are not. MathWorld CircularPrime: «a prime number that remains prime after any cyclic permutation of its digits».

OLD:
```
είναι και αυτοί πρώτοι αριθμοί.&nbsp;</div>
```
NEW:
```
είναι πρώτοι αριθμοί.&nbsp;</div>
```
Evidence: 197 itself is in the list, so «και αυτοί» was wrong. 197, 971, 719 prime (sympy).

OLD:
```
που είναι μικρότεροι από το 1.000.000;</div>
```
NEW:
```
που είναι μικρότεροι από το 1.000.000;</div>
<details style="margin: 14px 0; clear: both;"><summary style="cursor: pointer; font-weight: bold;">Απάντηση</summary>
<p>Υπάρχουν 55 (τους έγραψε και αναγνώστης στα σχόλια):</p>
<p>2, 3, 5, 7, 11, 13, 17, 31, 37, 71, 73, 79, 97, 113, 131, 197, 199, 311, 337, 373, 719, 733, 919, 971, 991, 1193, 1931, 3119, 3779, 7793, 7937, 9311, 9377, 11939, 19391, 19937, 37199, 39119, 71993, 91193, 93719, 93911, 99371, 193939, 199933, 319993, 331999, 391939, 393919, 919393, 933199, 939193, 939391, 993319, 999331.</p>
<p>Από τους διψήφιους και πάνω, τα ψηφία μπορεί να είναι μόνο 1, 3, 7 ή 9. Αν υπήρχε ψηφίο 0, 2, 4, 5, 6 ή 8, κάποια κυκλική μετάθεση θα τελείωνε σε αυτό και θα διαιρούνταν με το 2 ή το 5.</p>
</details>
```
Evidence: pn3C_b.py: 55 circular primes below 10^6, list printed by the script and copied; same start as OEIS A068652. MathWorld CircularPrime: «Circular primes with more than one digit in base 10 do not contain any of the digits 0, 2, 4, 5, 6, or 8». The comment of 2012-03-11 says 55 (it lists 91193 twice). First 13 below 100 correct.

## 31 — Γράφεται ο πρώτος αριθμός 34421 ως άθροισμα έξι διαδοχικών πρώτων;
OLD:
```
Έχει βρεθεί ότι ο πρώτος αριθμός
```
NEW:
```
Ο πρώτος αριθμός
```
Evidence: Lead-in shortened; the fact is recomputed (next line).

OLD:
```
Μπορεί, ο αριθμός 34421, να γραφεί ως άθροισμα έξι (6) διαδοχικών πρώτων;</div>
```
NEW:
```
Μπορεί ο αριθμός 34421 να γραφεί ως άθροισμα έξι (6) διαδοχικών πρώτων;</div>
<details style="margin: 14px 0; clear: both;"><summary style="cursor: pointer; font-weight: bold;">Απάντηση</summary>
<p>Όχι. Εκτός από το 2, όλοι οι πρώτοι αριθμοί είναι περιττοί. Το άθροισμα έξι περιττών είναι άρτιος αριθμός, ενώ ο 34421 είναι περιττός. Αν πάλι συμμετείχε το 2, το άθροισμα θα ήταν 2 + 3 + 5 + 7 + 11 + 13 = 41. Την ίδια ιδέα έδωσε και αναγνώστης στα σχόλια.</p>
<p>Γενικότερα, αν δεν συμμετέχει το 2, το πλήθος των όρων πρέπει να είναι περιττό, όπως στις πέντε γραφές παραπάνω: 71, 23, 9, 7 και 3. Ο 34421 είναι ο μικρότερος πρώτος που γράφεται με πέντε τρόπους ως άθροισμα δύο ή περισσότερων διαδοχικών πρώτων.</p>
</details>
```
Evidence: pn3C_b.py: representations of 34421: 269–709 (71), 1429–1571 (23), 3793–3853 (9), 4889–4937 (7), 11467–11483 (3): all five of the post are right and there are no others. Nearest six-term sums: 34398 and 34466. pn3C_e.py: 34421 is the first prime with 5 such sums. Prime Curios counts the number itself too: «The smallest prime expressible in six distinct ways as the sum of consecutive primes [Rivera]». Even count with 2 included: 2+3+5+7+11+13=41; for other even counts the start 2 gives an odd sum, but among all sums starting with 2 none equals 34421 (search above). Comment of 2012-03-01 has the parity argument.

## 32 — Πίνακας με τους 168 πρώτους αριθμούς από το 1 έως το 1000
OLD:
```
<table><tbody>

```
NEW:
```
<div style="overflow-x: auto; max-width: 100%;"><table><tbody>

```
Evidence: The table has 12 columns of 40 px (480 px and more): wider than a 390 px phone. Scrolls inside its own box now.

OLD:
```
<tr height="10"></tr>
</tbody></table><span
```
NEW:
```
</tbody></table></div><span
```
Evidence: Closing tag of the scroll box; empty row removed.

OLD:
```
Θέλετε να μάθετε ποιοί είναι πρώτοι αριθμοί μέχρι το 1.000.000 ή και περισσότερο; Κάντε κλικ <a href="http://britton.disted.camosun.bc.ca/jbprimelist.htm">εδώ</a>.
```
NEW:
```
Όσο προχωράμε, οι πρώτοι αραιώνουν: μέχρι το 10.000 είναι 1.229, μέχρι το 100.000 είναι 9.592 και μέχρι το 1.000.000 είναι 78.498. Για να ελέγξουμε αν ένας αριθμός μικρότερος από το 1000 είναι πρώτος, αρκεί να δοκιμάσουμε διαιρέσεις με τους πρώτους μέχρι το 31, γιατί 32² = 1024 &gt; 1000.
```
Evidence: Dead link: curl http and https «Could not resolve host: britton.disted.camosun.bc.ca» (also noted dead in pn1_rep_A.md). The post has its own content (the table), so it stays without the link. sympy primepi: 1229, 9592, 78498. A composite n < 1000 has a prime factor ≤ √n < 31.63. Table: the 168 numbers equal primerange(1,1000) exactly.

## 34 — Από τον 17333 στον 31337: Μεταφέρουμε ένα ένα τα ψηφία και μένουν όλοι πρώτοι
OLD:
```
Ο αριθμός 17333, που βρίσκεται στην πρώτη σειρά του πίνακα, είναι πρώτος, στη δεύτερη σειρά  τον χωρίζουμε σε δύο άλλους αριθμούς που είναι επίσης πρώτοι αριθμοί, το ίδιο κάνουμε  και στις υπόλοιπες σειρές.
```
NEW:
```
Ο αριθμός 17333, στην πρώτη σειρά του πίνακα, είναι πρώτος. Σε κάθε επόμενη σειρά παίρνουμε ένα ψηφίο από τον αριστερό αριθμό και το τοποθετούμε σε οποιαδήποτε θέση του δεξιού, χωρίς να αλλάξει η σειρά των υπόλοιπων ψηφίων. Κάθε φορά και οι δύο αριθμοί είναι πρώτοι, μέχρι να περάσουν όλα τα ψηφία δεξιά.
```
Evidence: pn3C_34.py tested every row of the three tables: from row to row exactly one digit leaves the left number and enters the right one (any position), order of the others kept; all numbers prime. The old rule («τον χωρίζουμε σε δύο άλλους») does not describe rows 3–6 (733 | 13, 73 | 313, 3 | 3137).

OLD:
```
Μπορείτε να βρείτε ένα μεγαλύτερο αριθμός από τον 17333, που να έχει αυτήν την ιδιότητα?<br />
```
NEW:
```
Μπορείτε να βρείτε έναν μεγαλύτερο αριθμό από τον 17333 που να έχει αυτή την ιδιότητα;<br />
```
Evidence: Grammar; Latin question mark.

OLD:
```
<a name='more'></a><div>Η Απάντηση</div>
```
NEW:
```
<a name='more'></a><details style="margin: 14px 0;"><summary style="cursor: pointer; font-weight: bold;">Απάντηση</summary><p>Ο αμέσως μεγαλύτερος είναι ο 19037:</p><div style="text-align: center;">19037 και -<br />1907 και 3<br />907 και 13<br />97 και 103<br />7 και 1093<br />- και 10937</div><p>Πολύ μεγαλύτεροι είναι ο επταψήφιος 9767699:</p>
```
Evidence: pn3C_c.py (full search of all moves, no number with a leading zero): primes up to 20000 with the property after 17333: 19037, 19073, 19373, …; the chain printed by the script: (19037,-),(1907,3),(907,13),(97,103),(7,1093),(-,10937). The answer goes into details.

OLD:
```
<u>και</u>
```
NEW:
```
και ένας αριθμός με 49 ψηφία:
```
Evidence: Count: the first number of the long table has 49 digits (len in Python).

OLD:
```
<div style="text-align: center;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">329363263663363639336699366366<wbr></wbr>3636963933633636363, -<br />
<wbr></wbr>329363263663363639366993663663<wbr></wbr>636963933633636363,&nbsp;&nbsp;3<br />
393632636633636393669936636636<wbr></wbr>36963933633636363,&nbsp;&nbsp;23<br />
393632636633663936699366366363<wbr></wbr>6963933633636363,&nbsp;&nbsp;233<br />
393632636633663936699366366363<wbr></wbr>693933633636363,&nbsp;&nbsp;2633<br />
393632636633663936699366366363<wbr></wbr>63933633636363,&nbsp;&nbsp;26393<br />
393632636633663936693663663636<wbr></wbr>3933633636363,&nbsp;&nbsp;269393<br />
336326366336639366936636636363<wbr></wbr>933633636363,&nbsp;&nbsp;2699393<br />
336326366336393669366366363639<wbr></wbr>33633636363,&nbsp;&nbsp;26996393<br />
336326366336393669363663636393<wbr></wbr>3633636363,&nbsp;&nbsp;269963693<br />
336326366336393669363663636393<wbr></wbr>363336363,&nbsp;&nbsp;2669963693<br />
336326366336396693636636363933<wbr></wbr>63336363,&nbsp;&nbsp;26699363693<br />
336326366336966936366363639336<wbr></wbr>3336363,&nbsp;&nbsp;266993636933<br />
336323663369669363663636393363<wbr></wbr>336363,&nbsp;&nbsp;2669963636933<br />
336323663396693636636363933633<wbr></wbr>36363,&nbsp;&nbsp;26699636369633<br />
336326633966936366363639336333<wbr></wbr>6363,&nbsp;&nbsp;266996363696333<br />
336266339669363663636393363336<wbr></wbr>363,&nbsp;&nbsp;2663996363696333<br />
362663396693636636363933633363<wbr></wbr>63,&nbsp;&nbsp;32663996363696333<br />
362663396693636636363936333636<wbr></wbr>3,&nbsp;&nbsp;326639963636936333<br />
362663396693636636363936336363<wbr></wbr>,&nbsp;&nbsp;3266399363636936333<br />
36266339669363663636393636363,<wbr></wbr>&nbsp;&nbsp;32663993636363936333<br />
3626633966936366363693636363,&nbsp;&nbsp;326633993636363936333<br />
362663396693636636369363363,&nbsp;&nbsp;3626633993636363936333<br />
36266339693636636369363363,&nbsp;&nbsp;36266339693636363936333<br />
3626633969363663639363363,&nbsp;&nbsp;362663396936366363936333<br />
362663396936366363936333,&nbsp;&nbsp;3626633969363663639363363<br />
36266339693636363936333,&nbsp;&nbsp;36266339693636636369363363<br />
3626633993636363936333,&nbsp;&nbsp;362663396693636636369363363<br />
326633993636363936333,&nbsp;&nbsp;3626633966936366363693636363<br />
32663993636363936333,&nbsp;&nbsp;36266339669363663636393636363<br />
3266399363636936333,&nbsp;&nbsp;362663396693636636363936336363<br />
326639963636936333,&nbsp;&nbsp;362663396693636636363936333636<wbr></wbr>3<br />
32663996363696333,&nbsp;&nbsp;362663396693636636363933633363<wbr></wbr>63<br />
2663996363696333,&nbsp;&nbsp;336266339669363663636393363336<wbr></wbr>363<br />
266996363696333,&nbsp;&nbsp;336326633966936366363639336333<wbr></wbr>6363<br />
26699636369633,&nbsp;&nbsp;336326633966936363636363933633<wbr></wbr>36363<br />
2669963636933,&nbsp;&nbsp;336326633966936636363636393363<wbr></wbr>336363<br />
266993636933,&nbsp;&nbsp;336326633966936636363636393363<wbr></wbr>3636363<br />
26699363693,&nbsp;&nbsp;336326633966933663636363639336<wbr></wbr>33636363<br />
2669963693,&nbsp;&nbsp;336326633966933663636363639333<wbr></wbr>633636363<br />
269963693,&nbsp;&nbsp;336326633966693366363636363933<wbr></wbr>3633636363<br />
26996393,&nbsp;&nbsp;336326633966693366363636366393<wbr></wbr>33633636363<br />
2699393,&nbsp;&nbsp;336326663396669336636363636639<wbr></wbr>333633636363<br />
269393,&nbsp;&nbsp;336326663396669336636363636639<wbr></wbr>3336336369363<br />
26393,&nbsp;&nbsp;933632666339666933663636363663<wbr></wbr>93336336369363<br />
2633,&nbsp;&nbsp;933632666339666933663636363663<wbr></wbr>933363369369363<br />
233,&nbsp;&nbsp;933632666339666933663663636366<wbr></wbr>3933363369369363<br />
23,&nbsp;&nbsp;933632666339666933663366363636<wbr></wbr>63933363369369363<br />
-, 933632666339666933663366363636<wbr></wbr>6393336336329369363</span></div><div style="text-align: justify;"><span class="Apple-style-span" style="font-family: verdana, arial, geneva; font-size: x-small;"></span></div>
```
NEW:
```
<div style="text-align: left; overflow-wrap: anywhere;">
<div style="margin: 6px 0;">3293632636633636393366993663663636963933633636363 και -</div>
<div style="margin: 6px 0;">329363263663363639366993663663636963933633636363 και 3</div>
<div style="margin: 6px 0;">39363263663363639366993663663636963933633636363 και 23</div>
<div style="margin: 6px 0;">3936326366336639366993663663636963933633636363 και 233</div>
<div style="margin: 6px 0;">393632636633663936699366366363693933633636363 και 2633</div>
<div style="margin: 6px 0;">39363263663366393669936636636363933633636363 και 26393</div>
<div style="margin: 6px 0;">3936326366336639366936636636363933633636363 και 269393</div>
<div style="margin: 6px 0;">336326366336639366936636636363933633636363 και 2699393</div>
<div style="margin: 6px 0;">33632636633639366936636636363933633636363 και 26996393</div>
<div style="margin: 6px 0;">3363263663363936693636636363933633636363 και 269963693</div>
<div style="margin: 6px 0;">336326366336393669363663636393363336363 και 2669963693</div>
<div style="margin: 6px 0;">33632636633639669363663636393363336363 και 26699363693</div>
<div style="margin: 6px 0;">3363263663369669363663636393363336363 και 266993636933</div>
<div style="margin: 6px 0;">336323663369669363663636393363336363 και 2669963636933</div>
<div style="margin: 6px 0;">33632366339669363663636393363336363 και 26699636369633</div>
<div style="margin: 6px 0;">3363266339669363663636393363336363 και 266996363696333</div>
<div style="margin: 6px 0;">336266339669363663636393363336363 και 2663996363696333</div>
<div style="margin: 6px 0;">36266339669363663636393363336363 και 32663996363696333</div>
<div style="margin: 6px 0;">3626633966936366363639363336363 και 326639963636936333</div>
<div style="margin: 6px 0;">362663396693636636363936336363 και 3266399363636936333</div>
<div style="margin: 6px 0;">36266339669363663636393636363 και 32663993636363936333</div>
<div style="margin: 6px 0;">3626633966936366363693636363 και 326633993636363936333</div>
<div style="margin: 6px 0;">362663396693636636369363363 και 3626633993636363936333</div>
<div style="margin: 6px 0;">36266339693636636369363363 και 36266339693636363936333</div>
<div style="margin: 6px 0;">3626633969363663639363363 και 362663396936366363936333</div>
<div style="margin: 6px 0;">362663396936366363936333 και 3626633969363663639363363</div>
<div style="margin: 6px 0;">36266339693636363936333 και 36266339693636636369363363</div>
<div style="margin: 6px 0;">3626633993636363936333 και 362663396693636636369363363</div>
<div style="margin: 6px 0;">326633993636363936333 και 3626633966936366363693636363</div>
<div style="margin: 6px 0;">32663993636363936333 και 36266339669363663636393636363</div>
<div style="margin: 6px 0;">3266399363636936333 και 362663396693636636363936336363</div>
<div style="margin: 6px 0;">326639963636936333 και 3626633966936366363639363336363</div>
<div style="margin: 6px 0;">32663996363696333 και 36266339669363663636393363336363</div>
<div style="margin: 6px 0;">2663996363696333 και 336266339669363663636393363336363</div>
<div style="margin: 6px 0;">266996363696333 και 3363266339669363663636393363336363</div>
<div style="margin: 6px 0;">26699636369633 και 33632663396693636363636393363336363</div>
<div style="margin: 6px 0;">2669963636933 και 336326633966936636363636393363336363</div>
<div style="margin: 6px 0;">266993636933 και 3363266339669366363636363933633636363</div>
<div style="margin: 6px 0;">26699363693 και 33632663396693366363636363933633636363</div>
<div style="margin: 6px 0;">2669963693 και 336326633966933663636363639333633636363</div>
<div style="margin: 6px 0;">269963693 και 3363266339666933663636363639333633636363</div>
<div style="margin: 6px 0;">26996393 και 33632663396669336636363636639333633636363</div>
<div style="margin: 6px 0;">2699393 και 336326663396669336636363636639333633636363</div>
<div style="margin: 6px 0;">269393 και 3363266633966693366363636366393336336369363</div>
<div style="margin: 6px 0;">26393 και 93363266633966693366363636366393336336369363</div>
<div style="margin: 6px 0;">2633 και 933632666339666933663636363663933363369369363</div>
<div style="margin: 6px 0;">233 και 9336326663396669336636636363663933363369369363</div>
<div style="margin: 6px 0;">23 και 93363266633966693366336636363663933363369369363</div>
<div style="margin: 6px 0;">3 και 933632666339666933663366363636639333633629369363</div>
<div style="margin: 6px 0;">- και 9336326663396669336633663636366393336336329369363</div>
</div>
</details>
```
Evidence: (1) A row was missing: the table jumped from 2 + 47 digits to 0 + 49 digits. pn3C_c.py: the only row that fills the gap is 3 | 933632666339666933663366363636639333633629369363 (48 digits). (2) Layout: rows with two 20+ digit numbers were 457 px wide on a 390 px phone; now each row is its own block that wraps. The new block is generated by pn3C_build.py from the digits of the old one and tested there: 50 rows, each step moves exactly one digit, every number proven prime (FLINT is_prime). (3) Closes the details box, drops an empty paragraph.

## 35 — Ο 1304119699 δίνει πάντα πρώτο αριθμό όποιο ψηφίο του κι αν γίνει 7
OLD:
```
Ο αριθμός <b>
```
NEW:
```
Ο πρώτος αριθμός <b>
```
Evidence: sympy: 1304119699 itself is prime.

OLD:
```
αν αντικαταστήσετε ένα οποιοδήποτε ψηφίο του με το 7, οι αριθμοί που θα προκύπτουν θα είναι όλοι πρώτοι.<br />
```
NEW:
```
αν αντικαταστήσετε ένα οποιοδήποτε ψηφίο του με το 7, ο αριθμός που προκύπτει είναι πάντα πρώτος. Στον πίνακα φαίνονται και οι δέκα περιπτώσεις.<br />
```
Evidence: pn3C_b.py: all ten replacements prime, table rows match one by one. Prime Curios https://t5k.org/curios/page.php/1304119699.html : «Replace any single digit of 1304119699 with a 7 and the result is always prime. [ Rivera ]».

## 36 — Μαγικό τετράγωνο 3×3 με εννέα διαδοχικούς πρώτους αριθμούς (Harry Nelson, 1988)
OLD:
```
αριθμούς . <o:p>
```
NEW:
```
αριθμούς. <o:p>
```
Evidence: Space before the full stop.

OLD:
```
<table align="left" border="1"
```
NEW:
```
<table align="center" border="1"
```
Evidence: The floated table needed four empty paragraphs to push the text down; centred instead.

OLD:
```
</tbody></table><div class="MsoNormal"><br />
</div><div class="MsoNormal"><br />
</div><div class="MsoNormal"><br />
</div><div class="MsoNormal"><br />
</div><div class="MsoNormal"><span style="font-family: &quot;Segoe UI&quot;,&quot;sans-serif&quot;;">Το σταθερό άθροισμα που σχηματίζεται οριζοντίως , καθέτως και διαγωνίως είναι 4440084513 . <o:p></o:p></span></div>
```
NEW:
```
</tbody></table><p>Το σταθερό άθροισμα σε κάθε γραμμή, στήλη και διαγώνιο είναι 4440084513, δηλαδή το τριπλάσιο του κεντρικού αριθμού 1480028171.</p>
<p>Είναι το μικρότερο δυνατό σταθερό άθροισμα για μαγικό τετράγωνο 3×3 με εννέα διαδοχικούς πρώτους. Ο Nelson το δημοσίευσε το 1988 στο περιοδικό <em>Journal of Recreational Mathematics</em>, απαντώντας σε πρόκληση του Martin Gardner, και κέρδισε το βραβείο των 100 δολαρίων που εκείνος είχε προσφέρει. Βρήκε και άλλα 20 τέτοια τετράγωνα.</p>
```
Evidence: pn3C_b.py: the nine entries are exactly primerange(1480028129, 1480028214); all 3 rows, 3 columns, 2 diagonals sum to 4440084513 = 3·1480028171. MathWorld PrimeMagicSquare: «discovered by Nelson … in response to a challenge by Martin Gardner. It has the smallest possible magic constant 4440084513 (OEIS A073520) among squares of consecutive primes. Nelson collected Gardner's $100 prize, and also found 20 other such squares (Guy 1994, p. 18)»; reference «Nelson, H. L. "A Consecutive Prime Magic Square." J. Recr. Math. 20, 214–216, 1988». OEIS A073519 agrees.

## 37 — Άπειροι πρώτοι αριθμοί: Η απόδειξη του Ευκλείδη στην «Απολογία» του Hardy
OLD:
```
Οι πρώτοι διαιρούνται από την μονάδα και τον εαυτό τους . Εί­ναι
```
NEW:
```
Οι πρώτοι διαιρούνται μόνο από τη μονάδα και τον εαυτό τους. Είναι
```
Evidence: «μόνο» was missing (every number is divisible by 1 and itself). Soft hyphen removed.

OLD:
```
Κάθε αριθμός που δεν είναι ο ίδιος πρώτος,
```
NEW:
```
Κάθε αριθμός μεγαλύτερος από το 1 που δεν είναι ο ίδιος πρώτος,
```
Evidence: 1 is neither prime nor divisible by a prime.

OLD:
```
<div style="text-align: justify;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Q = </span><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">(2 · 3 · 5 ... · P) + 1.<o:p></o:p></span></div>
```
NEW:
```
<div>\[ Q = (2 \cdot 3 \cdot 5 \cdots P) + 1. \]</div>
```
Evidence: The formula was pushed to the middle with 40 non-breaking spaces (overflows on a phone).

OLD:
```
όπλα του μαθηματικού." Είναι
```
NEW:
```
όπλα του μαθηματικού. Είναι
```
Evidence: Stray quotation mark. Text checked against Hardy, Wikiquote G. H. Hardy (Ch. 12, p. 94): «Reductio ad absurdum, which Euclid loved so much, is one of a mathematician's finest weapons. It is a far finer gambit than any chess gambit: a chess player may offer the sacrifice of a pawn or even a piece, but a mathematician offers the game.»

OLD:
```
<span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">Από το βιβλίο :&nbsp;</span>
```
NEW:
```
Ο Q δεν είναι πάντα ο ίδιος πρώτος. Για παράδειγμα, 2 · 3 · 5 · 7 · 11 · 13 + 1 = 30031 = 59 · 509, και οι 59 και 509 είναι νέοι πρώτοι, μεγαλύτεροι από τον 13. (Σημείωση του ιστολογίου.)</div><div style="text-align: justify;">Το απόσπασμα είναι από το βιβλίο:
```
Evidence: sympy: 2·3·5·7·11·13+1 = 30031, factorint = {59:1, 509:1}. Space before the colon.

OLD:
```
<a href="http://www.cup.gr/SearchTableLookup.aspx?TableId=163&amp;val=613177&amp;LangId=1"><span style="color: #333333;">HARDY G.H.</span></a>
```
NEW:
```
<span style="color: #333333;">HARDY G.H.</span>
```
Evidence: Dead link: curl → https://cup.gr/SearchTableLookup.aspx?… HTTP 404. Unlinked.

OLD:
```
α­πλώς
```
NEW:
```
απλώς
```
Evidence: Soft hyphen (U+00AD) inside the word: breaks search.

OLD:
```
ακο­λουθία
```
NEW:
```
ακολουθία
```
Evidence: Soft hyphen (U+00AD) inside the word: breaks search.

OLD:
```
πλή­ρης
```
NEW:
```
πλήρης
```
Evidence: Soft hyphen (U+00AD) inside the word: breaks search.

OLD:
```
ορί­ζεται
```
NEW:
```
ορίζεται
```
Evidence: Soft hyphen (U+00AD) inside the word: breaks search.

OLD:
```
εί­ναι
```
NEW:
```
είναι
```
Evidence: Soft hyphen (U+00AD) inside the word: breaks search.

OLD:
```
μαθηματι­κός
```
NEW:
```
μαθηματικός
```
Evidence: Soft hyphen (U+00AD) inside the word: breaks search.

## TITLE 26: Ο πρώτος 134757431 ως άθροισμα δυνάμεων με βάσεις και εκθέτες 1–9: Τρεις τρόποι
## TITLE 27: Διαδοχικοί αριθμοί που είναι γινόμενα διαδοχικών πρώτων, όπως οι 4199 και 4200
## TITLE 28: Αναλύστε σε πρώτους παράγοντες τους αριθμούς 111, 1111, …, 111111111
## TITLE 29: Πρώτος αριθμός και σε κάθε κόψιμο από τα δεξιά, όπως ο 7331: Βρείτε έναν μεγαλύτερο
## TITLE 30: Κυκλικοί πρώτοι αριθμοί, όπως ο 197: Πόσοι είναι μικρότεροι από το 1.000.000;
## TITLE 31: Γράφεται ο πρώτος αριθμός 34421 ως άθροισμα έξι διαδοχικών πρώτων;
## TITLE 32: Πίνακας με τους 168 πρώτους αριθμούς από το 1 έως το 1000
## TITLE 34: Από τον 17333 στον 31337: Μεταφέρουμε ένα ένα τα ψηφία και μένουν όλοι πρώτοι
## TITLE 35: Ο 1304119699 δίνει πάντα πρώτο αριθμό όποιο ψηφίο του κι αν γίνει 7
## TITLE 36: Μαγικό τετράγωνο 3×3 με εννέα διαδοχικούς πρώτους αριθμούς (Harry Nelson, 1988)
## TITLE 37: Άπειροι πρώτοι αριθμοί: Η απόδειξη του Ευκλείδη στην «Απολογία» του Hardy

## DESC
- 26: Ο πρώτος αριθμός 134757431 γράφεται με τρεις τρόπους ως άθροισμα δυνάμεων, με κάθε ψηφίο από 1 έως 9 μία φορά βάση και μία εκθέτη.
- 27: Ζεύγη διαδοχικών αριθμών, όπως οι 4199 και 4200, που αναλύονται και οι δύο σε διαδοχικούς πρώτους. Βρείτε και άλλα τέτοια ζεύγη.
- 28: Οι αριθμοί από το 111 έως το 111111111, που γράφονται μόνο με άσους, και η ανάλυσή τους σε γινόμενο πρώτων παραγόντων.
- 29: Ο 7331 μένει πρώτος όσα ψηφία κι αν κόψουμε από τα δεξιά. Βρείτε έναν μεγαλύτερο αριθμό με την ίδια ιδιότητα.
- 30: Στον κυκλικό πρώτο 197 και οι κυκλικές μεταθέσεις 971 και 719 είναι πρώτοι. Πόσοι τέτοιοι αριθμοί υπάρχουν κάτω από το 1.000.000;
- 31: Ο πρώτος 34421 είναι με πέντε τρόπους άθροισμα διαδοχικών πρώτων. Μπορεί να γραφεί και ως άθροισμα έξι διαδοχικών πρώτων;
- 32: Όλοι οι πρώτοι αριθμοί από το 1 έως το 1000 σε έναν πίνακα: είναι 168, από το 2 μέχρι το 997.
- 34: Μεταφέρουμε ένα ένα τα ψηφία του 17333 σε έναν δεύτερο αριθμό και όλοι οι αριθμοί είναι πρώτοι. Βρείτε μεγαλύτερο αριθμό με την ίδια ιδιότητα.
- 35: Στον πρώτο αριθμό 1304119699, αν αντικαταστήσουμε οποιοδήποτε ψηφίο με το 7, προκύπτει πάντα πρώτος αριθμός: και οι δέκα περιπτώσεις.
- 36: Μαγικό τετράγωνο 3×3 του Harry Nelson με εννέα διαδοχικούς πρώτους αριθμούς και σταθερό άθροισμα 4440084513.
- 37: Η απόδειξη του Ευκλείδη με απαγωγή σε άτοπο ότι οι πρώτοι αριθμοί δεν τελειώνουν ποτέ, από το βιβλίο του G. H. Hardy «Η απολογία ενός μαθηματικού».

## UNVERIFIED
- none.

## NOTES
- #33 skipped (deleted as DUP of pn1#5). No DUP and no DEADLINK in this group.
- #26 #27: the only pictures are the decorative bars of clarku.edu; both edits remove them.
- #29 overlaps with live 6589950127190732039 (73939133) and #30 with live 2750142303605243454 (193939), but both are riddles with a reader comment and their own question: keep. #28 differs from pn2#6 and live 3508718112882424220 (repunits): keep.
- #27: up to 10^12 the only pairs not of the form (p(p+2), (p+1)²) are those starting with 384, 539, 2430, 4199, 4374 (pn3C_d.py, search up to 10^12); not put into the text.
- #29 #30 #31: comments checked: 73313 right; 55 right (91193 typed twice); parity argument right.
- #29 #30 #31 pictures (superhero, detective, question mark) and #37 (book cover) are decorative, nothing to correct.
- #32: the dead link is not the main content, the table is; the post stays unlinked. Cluster «sieve»: pn1_rep_A.md also keeps #32.
- #34: the OLD of the last edit is the whole 49-digit table (long), because every row had to be laid out again. #37: note in the text is marked as a note of the blog, because the rest is a quotation from Hardy's book.
