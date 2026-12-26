# pn2 group A: posts 0–16 (8 already deleted)

## 0 — Εικόνα από 420 ψηφία
OLD:
```
είναι ένα εκπληκτικό παράδειγμα "καλλιτεχνικής" μαθηματικής ανακάλυψης. Αντί να είναι ένας τυχαίος συνδυασμός ψηφίων, όπως συμβαίνει με τους περισσότερους μεγάλους πρώτους αριθμούς, αυτός διαθέτει ένα συγκεκριμένο μοτίβο που τον καθιστά οπτικά εντυπωσιακό.
```
NEW:
```
σχηματίζει μια εικόνα: αν γράψουμε τα ψηφία του σε 14 σειρές των 30, τα 1 ζωγραφίζουν ένα σχήμα πάνω σε φόντο από 8. Σύμφωνα με τη συλλογή Prime Curios!, το σχήμα είναι το λογότυπο του Grok και τον αριθμό δημοσίευσε ο Elon Musk στο X το 2025.
```
Evidence: Prime Curios https://t5k.org/curios/cpage/49943.html : «80888...88881 (420-digits) This number is a prime. In 2025, Elon Musk posted a 420-digit pictoprime on his social media platform X … that visually spells out the logo of his AI chatbot Grok». 14 rows x 30 digits read from the picture.

OLD:
```
<p class="whitespace-normal break-words" style="text-align: justify;">Η δομή του - με τα 8άρια να αποτελούν το κύριο σώμα και τα 1άρια να εμφανίζονται σε στρατηγικές θέσεις - δημιουργεί ένα σχέδιο που θυμίζει τέχνη ASCII. <span></span></p>
```
NEW:
```
<p>Ο αριθμός, όπως φαίνεται στην εικόνα:</p>
<div style="font-family:monospace;font-size:13px;line-height:1.5;text-align:center;">808888888888888888888888888888<br />888888888888888888888888888888<br />888888888888811118888888118888<br />888888888111111111118811188888<br />888888811111188888881111888888<br />888888111188888888111111188888<br />888888111888888811188111188888<br />888888111888881118888811188888<br />888888111188888888888111888888<br />888888811188888888111111888888<br />888888111811111111111188888888<br />888811888881111111188888888888<br />888888888888888888888888888888<br />888888888888888888888888888881</div>
<p class="whitespace-normal break-words" style="text-align: justify;">Από τα 420 ψηφία, τα 317 είναι 8, τα 102 είναι 1 και υπάρχει ένα μόνο 0, στη δεύτερη θέση. <span></span></p>
```
Evidence: Transcribed from the enlarged picture row by row; script: length 420, counts 0:1, 1:102, 8:317. Primality: sympy isprime True, gmpy2 is_prime(60) True, and a PARI ECPP certificate (primecert) that primecertisvalid accepts, so it is a proven prime.

OLD:
```
Αυτό είναι εξαιρετικά σπάνιο στον κόσμο των μεγάλων πρώτων αριθμών, όπου συνήθως αναζητούμε αριθμούς με ειδικές μαθηματικές ιδιότητες (όπως οι πρώτοι του Mersenne) παρά με αισθητικά χαρακτηριστικά.
```
NEW:
```
Τον ελέγξαμε με υπολογιστή: είναι πράγματι πρώτος, και μάλιστα αποδεδειγμένα (με πιστοποιητικό ελλειπτικών καμπυλών, ECPP), όχι απλώς πιθανός πρώτος.
```
Evidence: The rarity claim is wrong (see next edit). PARI: primecert length 75, primecertisvalid = 1.

OLD:
```
Το γεγονός ότι ένας τόσο μεγάλος αριθμός με συγκεκριμένο μοτίβο είναι πρώτος, αποδεικνύει την απρόβλεπτη ομορφιά των μαθηματικών. Είναι μια υπενθύμιση ότι η μαθηματική αλήθεια μπορεί να συνυπάρχει με την καλλιτεχνική έκφραση, δημιουργώντας κάτι που είναι ταυτόχρονα επιστημονικά σημαντικό και οπτικά συναρπαστικό.
```
NEW:
```
Τέτοιες εικόνες δεν είναι τόσο σπάνιες όσο φαίνονται. Από το θεώρημα των πρώτων αριθμών, κοντά στο 10<sup>420</sup> περίπου ένας στους 967 αριθμούς είναι πρώτος. Αν λοιπόν αλλάξουμε λίγα ψηφία σε μια εικόνα, χωρίς να χαλάσει το σχήμα, έπειτα από μερικές εκατοντάδες ή χιλιάδες δοκιμές βρίσκουμε συνήθως έναν πρώτο. Το τελευταίο ψηφίο πρέπει βέβαια να είναι 1, 3, 7 ή 9.
```
Evidence: ln(10^420) = 420 ln 10 = 967.1 (computed). Technique: https://www.johndcook.com/blog/2025/08/15/american-flag-prime/ and https://mathworld.wolfram.com/PrimeNumberArt.html (located by WebSearch).

## 3 — Adam Spencer, TED
OLD:
```
If you’ve ever doubted that prime numbers could be exciting, <b>Adam Spencer’s</b>&nbsp;entertaining talk will change your mind. With humor and infectious enthusiasm, he dives into the world of <strong data-end="556" data-start="538">monster primes</strong>—those gigantic prime numbers that push the boundaries of both human curiosity and computing power.
```
NEW:
```
Ο Αυστραλός ραδιοφωνικός παραγωγός και κωμικός <strong>Adam Spencer</strong> μιλά για τους «πρώτους-τέρατα», δηλαδή τους τεράστιους πρώτους αριθμούς, και για το κυνήγι τους με τη βοήθεια υπολογιστών. Η ομιλία είναι στα αγγλικά και δόθηκε στο TED τον Φεβρουάριο του 2013.
```
Evidence: TED, https://www.ted.com/talks/adam_spencer_why_i_fell_in_love_with_monster_prime_numbers (transcript, recordedOn 2013-02-27) and YouTube oembed: title «Adam Spencer: Why I fell in love with monster prime numbers», author TED, alive. Transcript: «a humble breakfast radio announcer from Sydney, Australia», «not as a breakfast radio host, not as a comedian». English text put into Greek.

OLD:
```
Let’s rewind for a moment:
```
NEW:
```
Ας θυμηθούμε τον ορισμό:
```
Evidence: Translation.

OLD:
```
A <strong data-end="704" data-start="688">prime number</strong> is a natural number greater than 1 that has exactly two distinct positive divisors: <strong data-end="805" data-start="789">1 and itself</strong>. The first few primes—2, 3, 5, 7, 11, …—are familiar. Note that <strong data-end="892" data-start="870">1 is <em data-end="882" data-start="877">not</em> a prime</strong>, a common misconception cleared up by modern definitions to preserve certain desirable properties in number theory.
```
NEW:
```
<strong>Πρώτος</strong> λέγεται ένας φυσικός αριθμός μεγαλύτερος από το 1 που έχει ακριβώς δύο θετικούς διαιρέτες, το <strong>1 και τον εαυτό του</strong>. Οι πρώτοι από αυτούς είναι οι 2, 3, 5, 7, 11, … Το <strong>1 δεν είναι πρώτος</strong>· αν ήταν, η ανάλυση ενός αριθμού σε πρώτους παράγοντες δεν θα ήταν μοναδική.
```
Evidence: Translation; the reason «certain desirable properties» made concrete (uniqueness of factorization: 6 = 2·3 = 1·2·3).

OLD:
```
So why do primes matter?
```
NEW:
```
Πού χρησιμεύουν οι πρώτοι;
```
Evidence: Translation.

OLD:
```
Apart from being foundational to mathematics itself, <strong data-end="1143" data-start="1090">prime numbers play a crucial role in cryptography</strong>, the science of securing digital communication. Today’s internet banking, private emails, and online purchases rely on the difficulty of factoring very large numbers into primes—a task that becomes exponentially harder as the primes grow.
```
NEW:
```
Εκτός από τη θεωρία αριθμών, οι πρώτοι χρησιμοποιούνται και στην <strong>κρυπτογραφία</strong>. Η μέθοδος RSA, για παράδειγμα, στηρίζεται στο ότι είναι πολύ δύσκολο να βρούμε τους δύο πρώτους παράγοντες ενός μεγάλου γινομένου.
```
Evidence: Wikipedia RSA: «The security of RSA is related to the difficulty of factoring the product of two large prime numbers». The original «exponentially harder» is not right: known classical algorithms (number field sieve) are sub-exponential.

OLD:
```
That’s why there’s an ongoing global quest to discover <strong data-end="1467" data-start="1439">bigger and bigger primes</strong>. Not only is it a fascinating computational challenge, but each new prime may also lead to stronger encryption methods.
```
NEW:
```
Το κυνήγι όλο και <strong>μεγαλύτερων πρώτων</strong> γίνεται όμως κυρίως για την υπολογιστική πρόκληση. Η κρυπτογραφία δεν χρειάζεται αριθμούς-ρεκόρ: της αρκούν πρώτοι με μερικές εκατοντάδες ψηφία.
```
Evidence: The claim «each new prime may lead to stronger encryption» is unfounded. Wikipedia RSA: primes between 2^1023 and 2^1024 for a 2,048-bit key; 2^1024 has 309 digits (computed: floor(1024·log10 2)+1 = 309).

OLD:
```
In his talk, Spencer shares the thrill of discovering the <strong data-end="1670" data-start="1647">largest known prime</strong>—a number with a jaw-dropping <strong data-end="1723" data-start="1700">12.5 million digits</strong>.
```
NEW:
```
Στην ομιλία παρουσιάζει τον μεγαλύτερο πρώτο που ήταν γνωστός τότε, τον 2<sup>57885161</sup> − 1 με 17.425.170 ψηφία. Είχε ανακαλυφθεί λίγες εβδομάδες νωρίτερα, στις 25 Ιανουαρίου 2013. Το ρεκόρ έχει καταρριφθεί από τότε· ως τον Δεκέμβριο του 2026 το κατέχει ο 2<sup>136279841</sup> − 1 με 41.024.320 ψηφία.
```
Evidence: WRONG NUMBER in the post (12.5 million). Transcript: «currently the largest prime number we know, is 2 ^ 57,885,161 … subtract the one. This number is almost 17 and a half million digits long». https://www.mersenne.org/primes/ : 48: 17 425 170 digits, 2013 Jan 25, Curtis Cooper; 52: 41 024 320 digits, 2024 Oct 12. Wikipedia «Largest known prime number»: record «as of December 2026».

## 4 — 773
OLD:
```
Όμως κάποια στιγμή, αυτή η αλυσίδα σταματά.
```
NEW:
```
Στην εικόνα κάθε βήμα προσθέτει ένα ψηφίο μπροστά ή πίσω: 2, 23, 223, 1223, 31223, 231223, 6231223, 62312231, 262312231, 1262312231. Και οι δέκα αριθμοί είναι πρώτοι. Στον 1262312231 η αλυσίδα σταματά, γιατί κανένα ψηφίο, μπροστά ή πίσω, δεν δίνει νέο πρώτο.
```
Evidence: sympy: all ten numbers prime; no prime among d·10^10+1262312231 (d=1..9) and 10·1262312231+d (d=0..9). The picture was not explained in the text.

OLD:
```
είτε στην αρχή είτε στο τέλος του. Κανένας από τους αριθμούς που προκύπτουν (όπως 1773, 7731, 9773, κ.ά.) δεν είναι πρώτος!
```
NEW:
```
είτε στην αρχή (διαφορετικού από το 0) είτε στο τέλος του. Για παράδειγμα, 1773 = 3² · 197, 7731 = 3² · 859, 7739 = 71 · 109 και 9773 = 29 · 337. Οι επόμενοι πρώτοι με την ίδια ιδιότητα είναι οι 1103 και 1301.
```
Evidence: Computed: 1773=3²·197, 2773=47·59, 3773=7³·11, 4773=3·37·43, 5773=23·251, 6773=13·521, 7773=3·2591, 8773=31·283, 9773=29·337; 7731=3²·859, 7733=11·19·37, 7737=3·2579, 7739=71·109. Search over all primes below 10000: the first with no extension are 773, 1103, 1301. OEIS A240843 starts 773, 1103, 1301, 3947.

OLD:
```
Ένα όμορφο παράδειγμα του πώς η απλότητα στους αριθμούς κρύβει βαθιά και απρόσμενα μοτίβα.
```
NEW:
```
Στο τέλος αρκεί να δοκιμάσουμε τα 1, 3, 7 και 9: με άρτιο ψηφίο ή με 5 ο νέος αριθμός διαιρείται με το 2 ή με το 5.
```
Evidence: Divisibility by 2 and 5; filler sentence replaced.

## 5 — Θεώρημα πρώτων αριθμών
OLD:
```
<h3 data-end="195" data-start="157">✅ Οι πρώτοι αριθμοί είναι «αραιοί»</h3>
```
NEW:
```
<h3 data-end="195" data-start="157">Οι πρώτοι αριθμοί είναι «αραιοί»</h3>
```
Evidence: Emoji in heading.

OLD:
```
alt="✅ Οι πρώτοι αριθμοί είναι «αραιοί»"
```
NEW:
```
alt="Πίνακας των αριθμών 1 έως 50 με χρωματισμένους τους 15 πρώτους"
```
Evidence: Picture viewed: coloured 2,3,5,7,11,13,17,19,23,29,31,37,41,43,47 = the 15 primes up to 50 (computed), 1 not coloured.

OLD:
```
<h3 data-end="787" data-start="770">📌 Συμπέρασμα</h3>
```
NEW:
```
<p>Το θεώρημα απέδειξαν το 1896, ανεξάρτητα ο ένας από τον άλλον, οι Jacques Hadamard και Charles-Jean de la Vallée Poussin. Μερικές τιμές:</p>
<table style="border-collapse:collapse;margin:14px auto;text-align:right;font-size:15px;">
<tr><th style="padding:4px 8px;">n</th><th style="padding:4px 8px;">π(n)</th><th style="padding:4px 8px;">ποσοστό</th><th style="padding:4px 8px;">1/ln(n)</th></tr>
<tr><td style="padding:4px 8px;">100</td><td style="padding:4px 8px;">25</td><td style="padding:4px 8px;">25%</td><td style="padding:4px 8px;">21,7%</td></tr>
<tr><td style="padding:4px 8px;">10.000</td><td style="padding:4px 8px;">1.229</td><td style="padding:4px 8px;">12,3%</td><td style="padding:4px 8px;">10,9%</td></tr>
<tr><td style="padding:4px 8px;">1.000.000</td><td style="padding:4px 8px;">78.498</td><td style="padding:4px 8px;">7,8%</td><td style="padding:4px 8px;">7,2%</td></tr>
<tr><td style="padding:4px 8px;">10<sup>9</sup></td><td style="padding:4px 8px;">50.847.534</td><td style="padding:4px 8px;">5,1%</td><td style="padding:4px 8px;">4,8%</td></tr>
</table>
<h3 data-end="787" data-start="770">Συμπέρασμα</h3>
```
Evidence: sympy primepi: 25; 1229; 78498; 50847534; percentages 25, 12.29, 7.8498, 5.0848; 100/ln n = 21.7147, 10.8574, 7.2382, 4.8255. 1896, Hadamard and de la Vallée Poussin independently: Wikipedia «Prime number theorem».

## 6 — Repunit R(8177207)
OLD:
```
R₈,₁₇₇,₂₀₇
```
NEW:
```
R<sub>8177207</sub>
```
Evidence: Broken subscript with commas.

OLD:
```
Ο αριθμός αυτός περιέχει <b>8.177.207 συνεχόμενα ψηφία «1»</b> και είναι ένας γίγαντας της θεωρίας αριθμών — ένα ρεκόρ που εντυπωσιάζει τόσο για το μέγεθός του όσο και για την απλότητά του.
```
NEW:
```
Ο αριθμός αυτός έχει <b>8.177.207 ψηφία, όλα «1»</b>. Τον βρήκαν οι Ryan Propper και Serge Batalov τον Μάιο του 2021 και ως τον Δεκέμβριο του 2026 δεν έχει βρεθεί μεγαλύτερος αυτού του είδους.</div><div style="text-align: justify;">«<b>Πιθανός πρώτος</b>» σημαίνει ότι περνά ελέγχους που περνούν όλοι οι πρώτοι και σχεδόν κανένας σύνθετος, αλλά λείπει η απόδειξη. Ο μεγαλύτερος αριθμός από άσους που έχει <b>αποδειχθεί</b> ότι είναι πρώτος έχει 109.297 ψηφία (2025).</div><div style="text-align: justify;">Οι μικρότεροι πρώτοι αυτής της μορφής έχουν 2, 19, 23, 317 και 1.031 ψηφία. Το πλήθος των άσων πρέπει να είναι και αυτό πρώτος αριθμός: για παράδειγμα, 1111 = 11 · 101.
```
Evidence: OEIS A004023 (edited Jun 23 2026): «2,19,23,317,1031,49081,86453,109297,270343,5794777,8177207»; «These indices p must also be prime»; «On May 26 2025 … certificate by Andreas Enge showing R109297 to be provably prime». Wikipedia Repunit: Batalov and Propper, R8177207 on May 8, 2021. t5k.org top 20 Repunit: rank 1 R(109297), May 2025, ECPP. 1111=11·101 computed.

## 7 — Δίδυμοι πρώτοι
OLD:
```
δεν έχει αποδειχθεί ακόμα.
```
NEW:
```
δεν έχει αποδειχθεί ως σήμερα (Δεκέμβριος 2026).
```
Evidence: https://mathworld.wolfram.com/TwinPrimeConjecture.html (updated Dec 22 2026) still lists it as a conjecture; the 2026 results there concern polynomials over finite fields. t5k.org: «conjectured (but never proven)».

OLD:
```
Αυτό <strong data-end="1263" data-start="1250">δεν λύνει</strong> την εικασία των διδύμων πρώτων, αλλά είναι <strong data-end="1326" data-start="1307">κολοσσιαίο βήμα</strong> προς αυτήν.
```
NEW:
```
Αυτό <strong data-end="1263" data-start="1250">δεν λύνει</strong> την εικασία των διδύμων πρώτων, αλλά είναι <strong data-end="1326" data-start="1307">μεγάλο βήμα</strong> προς αυτήν. Μέσα σε έναν χρόνο το φράγμα κατέβηκε από τα 70 εκατομμύρια στο <strong>246</strong>, με δουλειά του James Maynard και του προγράμματος Polymath. Για την εικασία θα έπρεπε να φτάσει στο 2.
```
Evidence: Wikipedia «Twin prime»: «One year after Zhang's announcement, the bound had been reduced to 246»; «The Polymath Project improvement of Zhang's bound and the work of Maynard … at most 246 … Improving the bound to 2 would be a proof of the twin prime conjecture».

OLD:
```
Ο μεγαλύτερος γνωστός δίδυμος πρώτος σήμερα
```
NEW:
```
Το μεγαλύτερο γνωστό ζεύγος (Δεκέμβριος 2026)
```
Evidence: Dated; a pair, not a single number.

OLD:
```
Είναι αριθμοί με <strong data-end="1437" data-start="1420">388.342 ψηφία</strong>.
```
NEW:
```
Είναι οι αριθμοί 2996863034895 · 2<sup>1290000</sup> ± 1, με <strong data-end="1437" data-start="1420">388.342 ψηφία</strong> ο καθένας. Βρέθηκαν τον Σεπτέμβριο του 2016.
```
Evidence: https://t5k.org/top20/page.php?id=1 (read Dec 2026): rank 1 «2996863034895 · 2^1290000 − 1, 388342, Sep 2016, Twin (p)». Rank 3 is from Jan 2026, so the list is current.

## 9 — Κόσκινο 100–200
OLD:
```
πώς μπορούμε να τους βρούμε γρήγορα σε ένα συγκεκριμένο διάστημα; Μία από τις πιο κλασικές και αποδοτικές μεθόδους
```
NEW:
```
πώς μπορούμε να βρούμε όλους τους πρώτους ενός διαστήματος; Μία κλασική και αποδοτική μέθοδος για μικρούς αριθμούς
```
Evidence: Wikipedia: «one of the most efficient ways to find all of the smaller primes».

OLD:
```
το οποίο επινοήθηκε από τον αρχαίο Έλληνα μαθηματικό Ερατοσθένη.
```
NEW:
```
το οποίο ο Νικόμαχος ο Γερασηνός αποδίδει στον Ερατοσθένη (3ος αιώνας π.Χ.).
```
Evidence: Wikipedia «Sieve of Eratosthenes»: «The earliest known reference … is in Nicomachus of Gerasa's Introduction to Arithmetic, an early 2nd-century CE book which attributes it to Eratosthenes of Cyrene, a 3rd-century BCE Greek mathematician».

OLD:
```
Διαγράφουμε όλα τα πολλαπλάσιά του (καθώς είναι σύνθετα).
```
NEW:
```
Διαγράφουμε όλα τα μεγαλύτερα πολλαπλάσιά του (είναι σύνθετα), αλλά όχι τον ίδιο.
```
Evidence: As written the prime itself would be deleted too.

OLD:
```
Εφαρμόζουμε το Κόσκινο του Ερατοσθένη στο διάστημα $[100,200]$ και διαγράφουμε τους σύνθετους αριθμούς.
```
NEW:
```
Επειδή $14^2=196$ και $15^2=225$, έχουμε $\sqrt{200}\lt 15$. Αρκεί λοιπόν να διαγράψουμε τα πολλαπλάσια των πρώτων έως το $13$, δηλαδή των $2, 3, 5, 7, 11, 13$.
```
Evidence: Computed: after sieving with 2,3,5,7 only (as in the post) the composites 121, 143, 169, 187 remain; the steps for 11 and 13 were missing.

OLD:
```
$p=2⇒$ Διαγράφουμε $102,104,106,…102, 104, 106, \dots$$
```
NEW:
```
$p=2$: διαγράφουμε τους $100, 102, 104, \dots$
```
Evidence: Broken LaTeX (duplicated text, stray $); 100 is a multiple of 2 and was missing.

OLD:
```
$p=3⇒$ Διαγράφουμε $102,105,108,…102, 105, 108, \dots$
```
NEW:
```
$p=3$: διαγράφουμε τους $102, 105, 108, \dots$
```
Evidence: Duplicated text.

OLD:
```
$p=5⇒$ Διαγράφουμε $100,105,110,…100, 105, 110, \dots$
```
NEW:
```
$p=5$: διαγράφουμε τους $100, 105, 110, \dots$
```
Evidence: Duplicated text.

OLD:
```
$p=7⇒$ Διαγράφουμε $105,112,119,…$</li>
```
NEW:
```
$p=7$: διαγράφουμε τους $105, 112, 119, \dots$</li><li>$p=11$: διαγράφουμε τους $110, 121, 132, \dots$ (νέοι: $121, 143, 187$)</li><li>$p=13$: διαγράφουμε τους $104, 117, 130, \dots$ (νέος: $169$)</li>
```
Evidence: Computed as above: 121=11², 143=11·13, 187=11·17, 169=13².

OLD:
```
οι πρώτοι στο διάστημα:</strong></div><div>101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199</div>
```
NEW:
```
οι 21 πρώτοι του διαστήματος:</strong></div><div>101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199</div>
```
Evidence: sympy primerange(100,201): the same 21 numbers. Spaces added so that the list wraps on a phone.

## 10 — 17 και Fibonacci
OLD:
```
της <a href="https://el.wikipedia.org/wiki/%CE%91%CE%BA%CE%BF%CE%BB%CE%BF%CF%85%CE%B8%CE%AF%CE%B1_%CE%A6%CE%B9%CE%BC%CF%80%CE%BF%CE%BD%CE%AC%CF%84%CF%83%CE%B9">ακολουθίας Fibonacci</a>.</div>
```
NEW:
```
της <a href="https://el.wikipedia.org/wiki/%CE%91%CE%BA%CE%BF%CE%BB%CE%BF%CF%85%CE%B8%CE%AF%CE%B1_%CE%A6%CE%B9%CE%BC%CF%80%CE%BF%CE%BD%CE%AC%CF%84%CF%83%CE%B9">ακολουθίας Fibonacci</a>. Πράγματι, \(\dfrac{13+21}{2}=17\).</div>
<p><strong>Γιατί δεν υπάρχει άλλος;</strong> Αν \(F_1=F_2=1\), ο μέσος όρος δύο διαδοχικών όρων είναι
\[\frac{F_{n}+F_{n+1}}{2}=\frac{F_{n+2}}{2}.\]
Για να είναι ακέραιος, ο \(F_{n+2}\) πρέπει να είναι άρτιος. Αυτό συμβαίνει μόνο όταν ο δείκτης διαιρείται με το 3, δηλαδή \(n+2=3k\). Ισχύει όμως
\[F_{3k}=F_k\left(5F_k^2+3(-1)^k\right).\]</p>
<ul>
<li>Για \(k=1, 2, 3\) ο μέσος όρος είναι \(1\), \(4\) και \(17\).</li>
<li>Για \(k\ge 4\) έχουμε \(F_k\ge 3\) και η παρένθεση είναι τουλάχιστον \(42\). Ένας από τους δύο παράγοντες είναι άρτιος. Αν τον διαιρέσουμε με το 2, μένουν δύο παράγοντες μεγαλύτεροι από το 1, άρα ο μέσος όρος είναι σύνθετος.</li>
</ul>
```
Evidence: Own proof, checked by script: identity F(3k)=F(k)(5F(k)²+3(−1)^k) true for k=1..59; F(k) even only if 3|k, and then F(k)≥8 for k≥4 so F(k)/2≥4; bracket ≥ 5·9−3=42 for k≥4. Direct search over 398 consecutive pairs: the only prime mean is 17. All 41 terms of the picture (0 to 102334155) agree with the computed sequence.

## 11 — Εκθέτες Mersenne
OLD:
```
Και ακόμα δεν υπάρχει μόνιμη λύση!&nbsp;
```
NEW:
```
Υπάρχουν άπειροι πρώτοι της μορφής 2<sup>p</sup> − 1; Κανείς δεν το γνωρίζει ως σήμερα (Δεκέμβριος 2026).
```
Evidence: The post never said which problem it means. Wikipedia «Mersenne prime»: «unsolved: Are there infinitely many Mersenne primes?»

OLD:
```
($2^p−1$, όπου $p$ είναι πρώτος) συνεχίζουν
```
NEW:
```
(πρώτοι αριθμοί της μορφής $2^p-1$, όπου αναγκαστικά και ο $p$ είναι πρώτος) συνεχίζουν
```
Evidence: p prime is not enough: 2^11−1 = 2047 = 23·89.

OLD:
```
Μέχρι σήμερα, έχουν βρεθεί μόνο $52$ τέτοιοι αριθμοί σε $381$ χρόνια, με τον τελευταίο να ανακαλύφθηκε πέρυσι $p = 136,279,841$!
```
NEW:
```
Ο Mersenne δημοσίευσε τον κατάλογό του το 1644. Σήμερα γνωρίζουμε $52$ τέτοιους πρώτους. Ο τελευταίος βρέθηκε τον Οκτώβριο του 2024 και έχει εκθέτη $p = 136279841$.
```
Evidence: https://www.mersenne.org/primes/ (Dec 2026): 52 entries, the last 2024 Oct 12, still «provisional ranking». «52 in 381 years» was wrong, because seven of them (exponents 2,3,5,7,13,17,19) were known by 1588 (same table); «πέρυσι» was dated. 1644: Wikipedia «Mersenne prime»: «The exponents listed by Mersenne in 1644».

OLD:
```
Ακολουθεί η λίστα για το $p$ σε $2^p — 1$ που καταλήγουν σε Mersenne Prime:
```
NEW:
```
Οι $52$ γνωστοί εκθέτες $p$ για τους οποίους ο $2^p-1$ είναι πρώτος:
```
Evidence: Em dash instead of minus, English words. The list was compared with mersenne.org: 52 exponents, all correct.

OLD:
```
Οι μεγάλοι αριθμοί έχουν περισσότερους παράγοντες, ενώ η ανεύρεση νέων Μερσέν απαιτεί δοκιμές εκατομμυρίων αριθμών.
```
NEW:
```
Οι πρώτοι Μερσέν αραιώνουν πολύ γρήγορα και ο έλεγχος ενός μόνο υποψηφίου με δεκάδες εκατομμύρια ψηφία απαιτεί τεράστιο υπολογισμό.
```
Evidence: «Larger numbers have more factors» is false as stated (some are prime). Digits of recent candidates: 24 862 048 and 41 024 320 (mersenne.org).

OLD:
```
Υπάρχουν άπειροι Μερσέν;
```
NEW:
```
Υπάρχουν άπειροι πρώτοι Μερσέν;
```
Evidence: Precision: there are infinitely many Mersenne numbers.

## 12 — Φράση του Euler
OLD:
```
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEidthVvXyEfmrF48jegm6oay9A5cUOKFRE4giGQyh4lTpohBDGu8iYY1u7T5FfQ6ZX33I6_z8NkJQkJeLOJqIw8Vi2uzi4CsQRKa6w7pJ62mSdas215GvyBSMZ4eLOF1RIGN6z644nzoYNNCwxdW97N53oxyp1wR2J_HWyfsowyblUNTZ4rLvc2EeUJaSM/s4096/Gj-uznSWEAA05sN.jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em; text-align: center;"></a></p>
```
NEW:
```
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEidthVvXyEfmrF48jegm6oay9A5cUOKFRE4giGQyh4lTpohBDGu8iYY1u7T5FfQ6ZX33I6_z8NkJQkJeLOJqIw8Vi2uzi4CsQRKa6w7pJ62mSdas215GvyBSMZ4eLOF1RIGN6z644nzoYNNCwxdW97N53oxyp1wR2J_HWyfsowyblUNTZ4rLvc2EeUJaSM/s4096/Gj-uznSWEAA05sN.jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em; text-align: center;"></a></p>
<blockquote><p>«Οι μαθηματικοί προσπάθησαν ως τώρα μάταια να ανακαλύψουν κάποια τάξη στην ακολουθία των πρώτων αριθμών και έχουμε λόγους να πιστεύουμε ότι πρόκειται για μυστήριο στο οποίο ο ανθρώπινος νους δεν θα μπορέσει ποτέ να διεισδύσει.»<br />
<strong>Leonhard Euler</strong> (1707–1783)</p></blockquote>
<p>Με αυτή τη φράση αρχίζει το άρθρο του Euler «Découverte d’une loi tout extraordinaire des nombres, par rapport à la somme de leurs diviseurs», που γράφτηκε το 1747 και δημοσιεύτηκε το 1751. Για να πειστούμε, συνεχίζει, αρκεί μια ματιά στους πίνακες πρώτων αριθμών που είχαν φτάσει πέρα από το 100.000.</p>
<p>Το άρθρο όμως περιγράφει μια απρόσμενη τάξη σε κάτι συγγενικό: στο <strong>άθροισμα των διαιρετών</strong> ενός αριθμού. Για το 12, για παράδειγμα, το άθροισμα αυτό είναι 1 + 2 + 3 + 4 + 6 + 12 = 28. Για έναν πρώτο p είναι πάντα p + 1.</p>
<p>Κάποια τάξη βρέθηκε αργότερα και στους ίδιους τους πρώτους, αλλά μόνο κατά μέσο όρο: σύμφωνα με το θεώρημα των πρώτων αριθμών, που αποδείχθηκε το 1896, ως το n υπάρχουν περίπου n/ln(n) πρώτοι.</p>
```
Evidence: Primary source read (page image of http://eulerarchive.maa.org/docs/originals/E175.pdf): «Les mathématiciens ont tâché jusqu'ici en vain à découvrir un ordre quelconque dans la progression des nombres premiers, et on a lieu de croire, que c'est un mystère auquel l'esprit humain ne saurait jamais pénétrer. Pour s'en convaincre, on n'a qu'à jeter les yeux sur les tables … au-delà de cent-mille»; «∫12 … 1+2+3+4+6+12=28»; written 1747, published 1751: https://scholarlycommons.pacific.edu/euler-works/175/ . The English text of the picture is in Simmons, Calculus Gems (Wikiquote). 1896: Wikipedia PNT. The post was a bare picture.

## 13 — Πολυώνυμο 26 μεταβλητών
OLD:
```
μια ομάδα μαθηματικών από τον Καναδά και την Ιαπωνία, με επικεφαλής τον <strong data-end="240" data-start="222">James P. Jones</strong>, ανακάλυψε ένα αξιοσημείωτο πολυώνυμο
```
NEW:
```
οι <strong data-end="240" data-start="222">James P. Jones</strong>, Daihachiro Sato, Hideo Wada και Douglas Wiens, από πανεπιστήμια του Καναδά και της Ιαπωνίας, δημοσίευσαν ένα πολυώνυμο
```
Evidence: The paper (https://www.math.umd.edu/~laskow/Pubs/713/Diorepofprimes.pdf): Jones and Wiens, Calgary; Sato, Regina, Saskatchewan; Wada, Sophia University, Tokyo. No «leader» is named.

OLD:
```
την εξής μοναδική ιδιότητα:
```
NEW:
```
την εξής ιδιότητα:
```
Evidence: Not unique: Wikipedia «Formula for primes»: «there is a prime-generating polynomial inequality as above with only 10 variables».

OLD:
```
στους μη αρνητικούς ακέραιους, τότε <strong data-end="470" data-start="431">παράγει όλους τους πρώτους αριθμούς</strong>.
```
NEW:
```
στους μη αρνητικούς ακεραίους, κάθε πρώτος αριθμός <strong data-end="470" data-start="431">εμφανίζεται ανάμεσα στις τιμές του</strong>.
```
Evidence: Paper, Theorem 1: «The set of prime numbers is identical with the set of positive values taken on by the polynomial» for nonnegative integers.

OLD:
```
<strong data-end="550" data-start="520">αναγκαστικά πρώτος αριθμός</strong>!</div>
```
NEW:
```
<strong data-end="550" data-start="520">αναγκαστικά πρώτος αριθμός</strong>.</div><div style="text-align: justify;">Η ιδέα φαίνεται στη μορφή του, που την αναπτύσσει πλήρως η εικόνα: $$(k+2)\left(1-\alpha_0^2-\alpha_1^2-\cdots-\alpha_{13}^2\right)$$ Τα $\alpha_0,\dots,\alpha_{13}$ είναι οι 14 αγκύλες της εικόνας. Αφού αφαιρούμε τετράγωνα ακεραίων, η τιμή είναι θετική μόνο όταν όλες οι αγκύλες μηδενίζονται, και τότε ισούται με $k+2$. Οι εξισώσεις είναι φτιαγμένες έτσι, ώστε να έχουν κοινή λύση ακριβώς όταν ο $k+2$ είναι πρώτος.</div>
```
Evidence: Wikipedia «Formula for primes»: the 14 equations α0…α13 and «(k+2)(1−α0²−α1²−⋯−α13²) > 0». All 14 brackets of the picture were compared with that list one by one: identical.

OLD:
```
προέρχεται από την έρευνα του <strong data-end="621" data-start="603">Julia Robinson</strong> και συνδέεται με το <strong data-end="676" data-start="642">Θεώρημα του Matijasevic (1970)</strong>, το οποίο έδειξε ότι το σύνολο των πρώτων αριθμών είναι διοφαντικό, δηλαδή μπορεί να παρασταθεί ως λύση πολυωνυμικής εξίσωσης με ακέραιους συντελεστές.
```
NEW:
```
στηρίζεται στην έρευνα των Martin Davis, Hilary Putnam και <strong data-end="621" data-start="603">Julia Robinson</strong>, που ολοκλήρωσε το 1970 ο <strong data-end="676" data-start="642">Yuri Matiyasevich</strong>. Από το θεώρημά τους προκύπτει ότι το σύνολο των πρώτων αριθμών είναι διοφαντικό: υπάρχει πολυωνυμική εξίσωση με ακέραιους συντελεστές και μια παράμετρο, που έχει ακέραιες λύσεις ακριβώς όταν η παράμετρος είναι πρώτος αριθμός.
```
Evidence: Paper, Introduction: «Martin Davis, Yuri Matijasevic, Hilary Putnam and Julia Robinson have proven that every recursively enumerable set is Diophantine, and hence that the set of prime numbers is Diophantine». «του Julia Robinson» was also a gender error.

OLD:
```
Παρόλα αυτά, το πολυώνυμο του Jones αποτελεί μία από τις πιο εντυπωσιακές συνδέσεις μεταξύ αριθμητικής θεωρίας και διοφαντικών εξισώσεων!
```
NEW:
```
Παρ’ όλα αυτά, το πολυώνυμο δείχνει μια στενή σχέση ανάμεσα στους πρώτους αριθμούς και στις διοφαντικές εξισώσεις.
```
Evidence: Hype; «θεωρία αριθμών», not «αριθμητική θεωρία».

## 14 — Πρώτοι του Mersenne
OLD:
```
$\textbf{πρώτοι του Μερσέν}$
```
NEW:
```
<strong>πρώτοι του Μερσέν</strong>
```
Evidence: Greek inside math.

OLD:
```
$\textbf{Marin Mersenne}$
```
NEW:
```
<strong>Marin Mersenne</strong>
```
Evidence: Text formatting inside math.

OLD:
```
$\textbf{GIMPS (Great Internet Mersenne Prime Search)}$
```
NEW:
```
<strong>GIMPS (Great Internet Mersenne Prime Search)</strong>
```
Evidence: Text inside math, 45 characters that cannot wrap on a phone.

OLD:
```
Μερικοί από τους γνωστούς πρώτους του Μερσέν είναι:
```
NEW:
```
Οι οκτώ μικρότεροι πρώτοι του Μερσέν είναι:
```
Evidence: https://www.mersenne.org/primes/ nos 1–8: 2,3,5,7,13,17,19,31; the eight values recomputed and tested prime.

OLD:
```
Αυτοί οι αριθμοί είναι σημαντικοί όχι μόνο στη θεωρία αριθμών, αλλά και στην κρυπτογραφία και σε άλλες εφαρμογές της πληροφορικής.
```
NEW:
```
Μερικοί από αυτούς χρησιμοποιούνται και στην πράξη: η ελλειπτική καμπύλη P-521 της κρυπτογραφίας, για παράδειγμα, στηρίζεται στον πρώτο \(2^{521}-1\).
```
Evidence: Vague claim made concrete. Wikipedia «Elliptic-curve cryptography»: «p = 2^521 − 1 (P-521)»; 521 is no. 13 in the mersenne.org list.

## DUP 1 live-3151047536820573523
KEEP live 3151047536820573523 (https://www.eisatopon.gr/2026/08/blog-post_10.html) / DELETE pn2#1 (2421444655247353587). The same proof in the same steps (list, product + 1, D prime / D not prime, conclusion). The live post is longer and also has the examples 211 and 30031 = 59·509. #1 has nothing of its own, and it has errors: the opening «quote» of Euclid is invented (IX.20 says «Prime numbers are more than any assigned multitude of prime numbers», https://mathcs.clarku.edu/~djoyce/elements/bookIX/propIX20.html), and step 1 assumes that the list has all primes, while Euclid takes any three primes A, B, C and argues directly. Replies 0. For the rest of the cluster: pn3#37 (Hardy, «Η απολογία ενός μαθηματικού») is a different text: keep. pn2#17 (six proofs, link) is group B's.

## DUP 2 pn1#17
Already decided in pn1_rep_B.md (KEEP pn1#17 8335233442142461133 / DELETE pn2#2 4515553981161220226); I agree. #2 is a bare English picture, and its list skips the prime 333331 (it goes from 33331 to 3333331). Replies 0.

## DUP 15 live-2728149934389547215
KEEP live 2728149934389547215 (https://www.eisatopon.gr/2026/08/blog-post_820.html) / DELETE pn2#15 (6805877221423711773). The live post has the whole story (Lucas 1876, 31 October 1903, both products, the applause, the three years of Sundays) and Cole's biography. #15 has nothing more, and it has errors: the second display lacks a digit («147.573.952.589.67.412.927»), «τρεις Κυριακές κάθε εβδομάδα για τρία χρόνια» is a mistranslation of «three years of Sundays», and the AI picture shows wrong numbers. Replies 0.

## DUP pn3#19 live-2728149934389547215
KEEP live 2728149934389547215 / DELETE pn3#19 (4111354905361608725). Short version of the same story, with a wrong value twice: 147.573.952.588.676.412.927 instead of 147.573.952.589.676.412.927 (computed 2^67−1 = 147573952589676412927 = 193707721 × 761838257287, both factors prime). Replies 0.

## DUP 16 pn1#21
Already decided in pn1_rep_B.md (KEEP pn1#21 2725114390402547666 / DELETE pn2#16 2189093446822759475); I agree. Replies 0.

## IMG 15: the blackboard shows «2-67-7-1», «FACT0621 (7 6721)», «761888355787» and similar nonsense; it should show 2^67 − 1 = 147573952589676412927 = 193707721 × 761838257287. Irrelevant if #15 is deleted.

## TITLE 0: Ένας πρώτος αριθμός με 420 ψηφία που σχηματίζουν εικόνα με 8 και 1
## TITLE 1: Απειρία των πρώτων αριθμών: Η απόδειξη του Ευκλείδη βήμα προς βήμα (Στοιχεία ΙΧ.20)
## TITLE 2: 31, 331, 3331, 33331: Πρώτοι αριθμοί και το μοτίβο που σταματά στον 333333331
## TITLE 3: Οι τεράστιοι πρώτοι αριθμοί: Ομιλία του Adam Spencer στο TED (2013, βίντεο)
## TITLE 4: 773: Ο μικρότερος πρώτος που δεν μένει πρώτος όποιο ψηφίο κι αν του προσθέσουμε
## TITLE 5: Θεώρημα των πρώτων αριθμών: Τι ποσοστό των αριθμών ως το n είναι πρώτοι;
## TITLE 6: Ο μεγαλύτερος γνωστός πιθανός πρώτος με όλα τα ψηφία 1: Έχει 8.177.207 άσους
## TITLE 7: Δίδυμοι πρώτοι αριθμοί: Η εικασία, το φράγμα του Zhang και το μεγαλύτερο ζεύγος
## TITLE 9: Κόσκινο του Ερατοσθένη: Πώς βρίσκουμε τους πρώτους αριθμούς από το 100 ως το 200
## TITLE 10: Γιατί μόνο ο 17 είναι πρώτος και μέσος όρος δύο διαδοχικών αριθμών Fibonacci
## TITLE 11: Οι 52 γνωστοί εκθέτες p με 2ᵖ − 1 πρώτο: Υπάρχουν άπειροι πρώτοι Mersenne;
## TITLE 12: Ο Euler για την τάξη στους πρώτους αριθμούς: Από πού προέρχεται η γνωστή φράση
## TITLE 13: Πολυώνυμο 26 μεταβλητών που οι θετικές τιμές του είναι ακριβώς οι πρώτοι αριθμοί
## TITLE 14: Πρώτοι αριθμοί του Mersenne: Οι οκτώ μικρότεροι και η εξαίρεση 2¹¹ − 1 = 23 × 89
## TITLE 15: Ο Cole και οι παράγοντες του 2⁶⁷ − 1: Η διάλεξη χωρίς λόγια του 1903
## TITLE 16: Ο μεγαλύτερος γνωστός πρώτος αριθμός: 2^(136279841) − 1 με 41.024.320 ψηφία

## DESC
- 0: Τα 420 ψηφία του πρώτου αυτού αριθμού, γραμμένα σε 14 σειρές των 30, σχηματίζουν εικόνα· γιατί τέτοιοι αριθμοί δεν είναι τόσο σπάνιοι.
- 1: Η απόδειξη του Ευκλείδη ότι οι πρώτοι αριθμοί είναι άπειροι, με τον αριθμό που προκύπτει αν προσθέσουμε 1 στο γινόμενό τους.
- 2: Οι αριθμοί 31, 331, 3331 και οι επόμενοι είναι πρώτοι, όμως ο 333333331 ισούται με 17 επί 19607843.
- 3: Η ομιλία του Adam Spencer στο TED το 2013 για τους τεράστιους πρώτους αριθμούς, με σύντομη εξήγηση στα ελληνικά και το σημερινό ρεκόρ.
- 4: Προσθέτουμε ψηφία μπροστά ή πίσω σε έναν πρώτο αριθμό και ζητάμε νέο πρώτο· ο 773 είναι ο μικρότερος όπου αυτό δεν γίνεται.
- 5: Το θεώρημα των πρώτων αριθμών λέει ότι ως το n υπάρχουν περίπου n/ln(n) πρώτοι· πίνακας με πραγματικά ποσοστά ως το ένα δισεκατομμύριο.
- 6: Ο αριθμός με 8.177.207 άσους είναι ο μεγαλύτερος γνωστός πιθανός πρώτος του είδους του· τι σημαίνει «πιθανός» και ποιος έχει αποδειχθεί.
- 7: Τι είναι οι δίδυμοι πρώτοι, τι λέει η εικασία, τι απέδειξε ο Yitang Zhang το 2013 και ποιο είναι το μεγαλύτερο γνωστό ζεύγος.
- 9: Τα βήματα του κόσκινου του Ερατοσθένη και εφαρμογή στο διάστημα από το 100 ως το 200, όπου βρίσκουμε 21 πρώτους αριθμούς.
- 10: Ο 17 είναι ο μέσος όρος του 13 και του 21· σύντομη απόδειξη ότι κανένας άλλος πρώτος δεν είναι μέσος όρος διαδοχικών αριθμών Fibonacci.
- 11: Ο κατάλογος των 52 γνωστών εκθετών των πρώτων Mersenne, γιατί είναι δύσκολο να βρεθούν νέοι και το ανοιχτό ερώτημα αν είναι άπειροι.
- 12: Η φράση του Euler για την έλλειψη τάξης στους πρώτους αριθμούς, στα ελληνικά, με την πηγή της σε άρθρο του 1747 για τα αθροίσματα διαιρετών.
- 13: Το πολυώνυμο των Jones, Sato, Wada και Wiens (1976): γιατί οι θετικές τιμές του είναι ακριβώς οι πρώτοι και γιατί δεν χρησιμεύει στην πράξη.
- 14: Ορισμός των πρώτων του Mersenne, οι οκτώ μικρότεροι με τις τιμές τους και το αντιπαράδειγμα 2047 = 23 × 89.
- 15: Το 1903 ο Frank Nelson Cole έδειξε χωρίς να μιλήσει ότι ο 2^67 − 1 είναι γινόμενο δύο παραγόντων, που τους αναζητούσε τρία χρόνια.
- 16: Ο πρώτος αριθμός με 41.024.320 ψηφία που βρήκε ο Luke Durant το 2024, σε σύγκριση με τα άτομα του παρατηρήσιμου σύμπαντος.

## UNVERIFIED
- None.

## NOTES
- 0: the zero in the second place is probably the digit that was adjusted to get a prime; no source, so it is not claimed.
- 3: the video is alive; its content is described only from the TED transcript.
- 5: same subject as live 4788904499984233577 (formula, values up to 10.000, history). #5 has the percentage form π(n)/n and now a table up to 10^9: keep both. pn1#40 is the biography of de la Vallée Poussin: keep.
- 6: live 3508718112882424220 (T741, T534, T123) is an exercise on the same kind of numbers, and pn1#18 is about old records: keep all.
- 7: kept in pn1_rep_A.md too. The text «Στους αριθμούς από 100001 έως 100100, μόνο 6» is right (100003, 100019, 100043, 100049, 100057, 100069).
- 10: the el.wikipedia link answered 429 to the script (bot block), not dead.
- 11: the full list of the 52 exponents is not in live 1718332542184395199 (only nine) nor in 3863476540031487624: keep.
- 13: the polynomial of the picture is transcribed correctly.
- Pictures 6, 7, 16 are decorative; picture 5 (primes up to 50), 9 (sieve) and 10 (Fibonacci terms) are correct.
