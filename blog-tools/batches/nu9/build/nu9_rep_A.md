## 0 — Άρρητοι, περιοδικοί, υπερβατικοί αλλά και ... ακέραιοι αριθμοί
OLD:
```
alt="Άρρητοι, περιοδικοί, υπερβατικοί αλλά και ... ακέραιοι αριθμοί"/></a></div>
```
NEW:
```
alt="Άρρητοι, περιοδικοί, υπερβατικοί αλλά και ... ακέραιοι αριθμοί"/></a></div><div style="text-align: justify;">Οι αριθμοί της εικόνας με τα πρώτα δεκαδικά ψηφία τους:</div><div>\[\begin{aligned}\tfrac13&=0{,}333333333333\ldots\\ 1&=0{,}999999999999\ldots\\ \sqrt2&=1{,}4142135623730950\ldots\\ \sqrt3&=1{,}7320508075688772\ldots\\ e&=2{,}7182818284590452\ldots\\ \pi&=3{,}1415926535897932\ldots\end{aligned}\]</div><div style="text-align: justify;">Ο \(\tfrac13\) είναι ρητός με περιοδικό ανάπτυγμα, ενώ το \(0{,}999\ldots\) με άπειρα εννιάρια είναι ακριβώς ο ακέραιος \(1\). Οι \(\sqrt2\) και \(\sqrt3\) είναι άρρητοι αλλά αλγεβρικοί, και οι \(e\) και \(\pi\) είναι υπερβατικοί.</div>
```
Evidence: image transcription; digits printed by mpmath (60 digits, truncated) and match every legible digit of the image. x²−2, x²−3 make √2, √3 algebraic; e, π transcendental (Hermite, Lindemann).

## 1 — Το 88 κατά προσέγγιση ως δύναμη του π, με τη σταθερά του Catalan, το ln 2 και το √e
OLD:
```
alt="Αριθμός 88"/></a></div>
```
NEW:
```
alt="Αριθμός 88"/></a></div><div style="text-align: justify;">Η προσέγγιση της εικόνας:</div><div>\[88\approx \pi^{\frac{10G}{\ln 2+\sqrt e}}\]</div><div style="text-align: justify;">όπου \(G\) είναι η σταθερά του Catalan:</div><div>\[G=\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)^2}=0{,}91596559\ldots\]</div><div style="text-align: justify;">Η τιμή του δεξιού μέλους είναι \(87{,}9999274\ldots\), δηλαδή πρόκειται για αριθμητική σύμπτωση και όχι για ισότητα.</div>
```
Evidence: mpmath: G = 0.91596559417721901505, pi^(10G/(ln2+sqrt e)) = 87.999927444909551014

## 2 — Δυνάμεις του 2 χωρίς το ψηφίο 0: Οι γνωστοί εκθέτες από το 0 έως το 86
OLD:
```
33, 34 , 35
```
NEW:
```
33, 34, 35
```
Evidence: stray space; the list equals the computed one (k < 8000) and OEIS A007377: "0,1,2,...,81,86", all 36 lines of the image = 2^k

## 3 — Διαδοχικά τετράγωνα με ίσα αθροίσματα: 78² + 79² + ⋯ + 84² = 85² + 86² + ⋯ + 90²
OLD:
```
alt="Υπέροχοι αριθμοί"/></a></div>
```
NEW:
```
alt="Υπέροχοι αριθμοί"/></a></div><div style="text-align: justify;">Τα τετράγωνα επτά διαδοχικών ακεραίων έχουν το ίδιο άθροισμα με τα τετράγωνα των έξι επόμενων:</div><div>\[\begin{aligned}&78^2+79^2+80^2+81^2\\ &\quad+82^2+83^2+84^2\\ &=85^2+86^2+87^2\\ &\quad+88^2+89^2+90^2=45.955\end{aligned}\]</div>
```
Evidence: python: both sums = 45955

## 4 — Το κλάσμα 99/70 ως προσέγγιση της √2: Σύγκριση δεκαδικών ψηφίων
OLD:
```
1,41428571429...
```
NEW:
```
1,41428571428...
```
Evidence: 99/70 = 1.4142857142857142857: with an ellipsis the digits must be truncated, not rounded (√2 = 1.4142135623730950488 is right)

OLD:
```
alt="$\dfrac{99}{70}  \approx \sqrt{2}$"
```
NEW:
```
alt="Το κλάσμα 99/70 ως προσέγγιση της √2"
```
Evidence: raw LaTeX in alt

## 5 — Αριθμοί Fermat Fₙ = 2^(2ⁿ) + 1: Πρώτοι από τον F₀ έως τον F₄, σύνθετος ο F₅
OLD:
```
alt="Fermat Numbers"/></a></div>
```
NEW:
```
alt="Fermat Numbers"/></a></div><div style="text-align: justify;">Οι αριθμοί Fermat ορίζονται από τον τύπο \(F_n=2^{2^n}+1\). Οι πρώτοι έξι είναι:</div><div>\[\begin{aligned}F_0&=3\\ F_1&=5\\ F_2&=17\\ F_3&=257\\ F_4&=65.537\\ F_5&=4.294.967.297\end{aligned}\]</div><div style="text-align: justify;">Οι \(F_0\) έως \(F_4\) είναι πρώτοι, αλλά ο \(F_5\) είναι σύνθετος: \(F_5=641\cdot 6.700.417\).</div>
```
Evidence: sympy: [3, 5, 17, 257, 65537, 4294967297]; isprime True for n=0..4, False for n=5; factorint(F5) = {641: 1, 6700417: 1}

## 6 — Numbers 122 and 213
OLD:
```
alt="Numbers 122 and 213"/></a></div>
```
NEW:
```
alt="Numbers 122 and 213"/></a></div><div style="text-align: justify;">Αν αντιστρέψουμε τα ψηφία των \(122\) και \(213\), αντιστρέφονται και τα ψηφία του γινομένου τους:</div><div>\[\begin{aligned}122\cdot 213&=25986\\ 221\cdot 312&=68952\end{aligned}\]</div>
```
Evidence: python: 122*213 = 25986, 221*312 = 68952

## 7 — Mersenne primes (MPs)
OLD:
```
We know only 51 Mersenne primes (MPs), primes of the form $2ᵖ − 1$, including the largest known prime $2⁸²⁵⁸⁹⁹³³ − 1$ ($24,862,048$ digits long).
```
NEW:
```
Γνωρίζουμε μόνο $52$ πρώτους αριθμούς Mersenne, δηλαδή πρώτους της μορφής $2^p-1$. Ανάμεσά τους είναι και ο μεγαλύτερος γνωστός πρώτος, ο $2^{136279841}-1$, με $41.024.320$ ψηφία (ανακοινώθηκε τον Οκτώβριο του $2024$).
```
Evidence: MathWorld MersennePrime: "the 52 exponents in the table below"; https://en.wikipedia.org/wiki/Mersenne_prime (raw): "52 Mersenne primes are known. The largest known prime number, 2^136279841 − 1, is a Mersenne prime"; WebSearch Dec 2026: no 53rd. Digits by mpmath: 41.024.320

OLD:
```
A double MP is a prime of the form $2ᵖ − 1$ where p is also a MP.
```
NEW:
```
Διπλός πρώτος Mersenne λέγεται ένας πρώτος της μορφής $2^p-1$, όπου και ο $p$ είναι πρώτος Mersenne.
```
Evidence: translation; definition as in https://en.wikipedia.org/wiki/Double_Mersenne_number

OLD:
```
$2¹²⁷ − 1$ is the largest double — and only quadruple — MP known.</div>
```
NEW:
```
Ο $2^{127}-1$ είναι ο μεγαλύτερος γνωστός διπλός πρώτος Mersenne και ο μόνος γνωστός τετραπλός, αφού προκύπτει από την αλυσίδα της εικόνας $2\to 3\to 7\to 127\to 2^{127}-1$, όπου κάθε $p$ δίνει τον $2^p-1$:</div><div>\[\begin{aligned}2^{127}-1=\,&170.141.183.460.469.231.731.\\ &687.303.715.884.105.727\end{aligned}\]</div>
```
Evidence: Wikipedia Double_Mersenne_number: "largest_known_term = 170141183460469231731687303715884105727", "127 | prime (quadruple)". python: 2^127−1 = 170.141.183.460.469.231.731.687.303.715.884.105.727 (the image value is right)

## 8 — Υπερβατικός αριθμός iⁱ
OLD:
```
$\sqrt{-1}&nbsp;&nbsp; = i$ δεν είναι υπερβατικός (είναι η ρίζα του $x^2 +1)$, αλλά
```
NEW:
```
$\sqrt{-1}=i$ δεν είναι υπερβατικός (είναι ρίζα του $x^2+1$), αλλά
```
Evidence: formula/LaTeX defect; parenthesis closed inside the math; x²+1 has two roots, i and −i

OLD:
```
alt="Υπερβατικός αριθμός $i^i$"
```
NEW:
```
alt="Η ταυτότητα του Euler: e^(iπ) + 1 = 0"
```
Evidence: raw LaTeX in alt; the image shows e^{iπ}+1=0

OLD:
```
$e^{iθ} = cos θ +isinθ$ και $τ = 2π$.
```
NEW:
```
$e^{i\theta}=\cos\theta+i\sin\theta$ και $\tau=2\pi$ (εννοείται η κύρια τιμή του $i^i$).
```
Evidence: formula/LaTeX defect; i^i is multivalued, exp(−π/2−2kπ); principal value by mpmath 0.20787957635076190855 = e^(−τ/4)

OLD:
```
$sin^2 τ + cos^2 τ$
```
NEW:
```
$\sin^2\tau+\cos^2\tau$
```
Evidence: formula/LaTeX defect; 

OLD:
```
$sin e^ τ$
```
NEW:
```
$\sin e^{\tau}$
```
Evidence: formula/LaTeX defect; 

OLD:
```
$e^{sinτ}$
```
NEW:
```
$e^{\sin\tau}$
```
Evidence: formula/LaTeX defect; 

OLD:
```
$cos^{\frac{τ}{2}}$
```
NEW:
```
$\cos\frac{\tau}{2}$
```
Evidence: formula/LaTeX defect; a cosine with an exponent and no argument has no meaning; the options evaluate to 1, 0.98878…, 1, −1, 0.20787… so the correct option stays the last, unique

OLD:
```
(E) <span style="font-size: medium;">$e^{-\frac{τ}{4}}$
```
NEW:
```
E) <span style="font-size: medium;">$e^{-\frac{\tau}{4}}$
```
Evidence: formula/LaTeX defect; 

## 9 — Perfct Cubic Triples
OLD:
```
alt="Perfct Cubic Triples"/></a></div>
```
NEW:
```
alt="Perfct Cubic Triples"/></a></div><div style="text-align: justify;">Οι τριάδες της εικόνας έχουν άθροισμα κύβων ίσο με τον αριθμό που σχηματίζεται όταν γράψουμε τους τρεις αριθμούς τον έναν δίπλα στον άλλον:</div><div>\[\begin{aligned}&166^3+500^3+333^3=166.500.333\\ &296^3+584^3+415^3=296.584.415\\ &710^3+656^3+413^3=710.656.413\\ &828^3+538^3+472^3=828.538.472\\ &9984^3+1126^3+1211^3\\ &\quad=998.411.261.211\end{aligned}\]</div>
```
Evidence: python: (166, 500, 333): 166500333; (296, 584, 415): 296584415; (710, 656, 413): 710656413; (828, 538, 472): 828538472; (9984, 1126, 1211): 998411261211. The image prints 155500333 in line 1

## 10 — Η αξιοπερίεργη ισότητα 166³ + 500³ + 333³ = 166.500.333
OLD:
```
alt="Κοίτα να δεις !"/></a></div>
```
NEW:
```
alt="Κοίτα να δεις !"/></a></div><div style="text-align: justify;">Το άθροισμα των κύβων των \(166\), \(500\) και \(333\) γράφεται με τους ίδιους τους αριθμούς στη σειρά. Η ισότητα ανήκει σε ένα μοτίβο που ξεκινά από το \(153\):</div><div>\[\begin{aligned}&1^3+5^3+3^3=153\\ &16^3+50^3+33^3=165.033\\ &166^3+500^3+333^3=166.500.333\\ &1666^3+5000^3+3333^3\\ &\quad=166.650.003.333\end{aligned}\]</div>
```
Evidence: python: (1, 5, 3): 153; (16, 50, 33): 165033; (166, 500, 333): 166500333; (1666, 5000, 3333): 166650003333. OEIS A281857 "Numbers occurring in a curious cubic identity": 153,165033,166500333,166650003333

## 11 — Μαθηματικά: Mystical αριθμοί, σφαίρες και μια γυναίκα
OLD:
```
Ποια ήταν αυτοδίδακτη
```
NEW:
```
Ποια ήταν η αυτοδίδακτη
```
Evidence: typo / missing accent on the initial capital

OLD:
```
Οσοι ασχολούνται
```
NEW:
```
Όσοι ασχολούνται
```
Evidence: typo / missing accent on the initial capital

OLD:
```
Οϊλερ
```
NEW:
```
Όιλερ
```
Evidence: typo / missing accent on the initial capital

OLD:
```
Ενας απαγωγέας
```
NEW:
```
Ένας απαγωγέας
```
Evidence: typo / missing accent on the initial capital

OLD:
```
Ολα αυτά
```
NEW:
```
Όλα αυτά
```
Evidence: typo / missing accent on the initial capital

OLD:
```
Ενας θετικός ακέραιος
```
NEW:
```
Ένας θετικός ακέραιος
```
Evidence: typo / missing accent on the initial capital

OLD:
```
Ηταν κάτι
```
NEW:
```
Ήταν κάτι
```
Evidence: typo / missing accent on the initial capital

OLD:
```
Ωστε να πληρώσει
```
NEW:
```
Ώστε να πληρώσει
```
Evidence: typo / missing accent on the initial capital

OLD:
```
Ετσι κάνουμε
```
NEW:
```
Έτσι κάνουμε
```
Evidence: typo / missing accent on the initial capital

OLD:
```
στα πρώτο και
```
NEW:
```
στο πρώτο και
```
Evidence: typo / missing accent on the initial capital

OLD:
```
από τη λύση και ο αναγνώστης να μην είχε προσέξει
```
NEW:
```
από τη λύση και που ο αναγνώστης ίσως να μην είχε προσέξει
```
Evidence: typo / missing accent on the initial capital

OLD:
```
είχε εφεύρει και τον ψεύτικο «Κύριο Λεμπλάν», όπου με
```
NEW:
```
είχε δανειστεί το όνομα ενός φοιτητή, του «Κυρίου Λεμπλάν», και με
```
Evidence: https://mathshistory.st-andrews.ac.uk/Biographies/Germain/ : "We note that the pseudonym 'M LeBlanc' was not a made-up name but rather it was the name of the student Antoine-August Le…"

OLD:
```
81 x 102 και
```
NEW:
```
81 × 10² και
```
Evidence: lost superscript: 81*10^2 = 8100, 81*102 = 8262

OLD:
```
του τύπου 2Β που να λήγει σε 3.
```
NEW:
```
του τύπου 2Β, όπου ο Β λήγει σε 3 και άρα είναι περιττός.
```
Evidence: 6…6 = 2·3…3: 2B is even, it is B that ends in 3

OLD:
```
Αυτός ο αριθμός δεν μπορεί να είναι τέλειο τετράγωνο αφού κανείς από τους 1 έως 9 όταν πολλαπλασιάζεται με τον εαυτό του δεν δίνει αριθμό με τελευταίο ψηφίο 3.
```
NEW:
```
Ο 2Β διαιρείται με το 2 αλλά όχι με το 4.
```
Evidence: the original argument is invalid: "B is not a square" does not exclude 2B being a square (B=2, 2B=4). Correct: B odd ⇒ 2B ≡ 2 mod 4; squares mod 4 are {0,1} (python: {k*k%4 for k in range(4)} = {0, 1})

OLD:
```
Υπάρχει και το 2 μπροστά που επίσης αποκλείει το τέλειο τετράγωνο.
```
NEW:
```
Κάθε άρτιο τέλειο τετράγωνο όμως διαιρείται με το 4, επομένως ο αριθμός δεν μπορεί να είναι τέλειο τετράγωνο.
```
Evidence: completes the corrected argument

## 12 — Roman Numerals | Their Origins, Rules & Facts!
OLD:
```
width:100%;"></iframe></div></div>
```
NEW:
```
width:100%;"></iframe></div></div><div style="text-align: justify;">Βίντεο (στα αγγλικά) για τους ρωμαϊκούς αριθμούς: την προέλευσή τους, τους κανόνες γραφής τους και μερικές ενδιαφέρουσες πληροφορίες.</div>
```
Evidence: YouTube oembed 200: "Roman Numerals | Their Origins, Rules & Facts!" by Matematickcom Official

## 13 — Η σταθερά Kaprekar 6174
OLD:
```
αν επαναλάβουμε την παραπάνω διαδικασία.
```
NEW:
```
αν επαναλάβουμε την παρακάτω διαδικασία.
```
Evidence: nothing stands above; the procedure follows

OLD:
```
τα ψηφία από με φθίνουσα
```
NEW:
```
τα ψηφία με φθίνουσα
```
Evidence: typo

OLD:
```
Επαναλαμβάνουμε $2-4$&nbsp; φορές.
```
NEW:
```
Επαναλαμβάνουμε τα τρία αυτά βήματα με το αποτέλεσμα, γράφοντάς το πάντα με τέσσερα ψηφία.
```
Evidence: mistranslation of "repeat steps 2–4"; this very example needs 7 subtractions: 4358 → 5085, 7992, 7173, 6354, 3087, 8352, 6174 (python)

OLD:
```
Επαναλαμβάνοντας $2-4$ φορές, έχουμε
```
NEW:
```
Έτσι έχουμε
```
Evidence: same mistranslation

OLD:
```
$2110 – 0112 = 1899$
```
NEW:
```
$2110 – 0112 = 1998$
```
Evidence: python: 2110-112 = 1998

OLD:
```
$7641 – 1476 = 6174$
```
NEW:
```
$7641 – 1467 = 6174$
```
Evidence: python: ascending digits of 4176 are 1467; 7641-1467 = 6174, 7641-1476 = 6165

OLD:
```
Το ερώτημα είναι θα φτάσουν όλοι οι τετραψήφιοι αριθμοί στο $6174$ μετά από έναν ορισμένο αριθμό βημάτων; Η απάντηση είναι ναι.
```
NEW:
```
Θα φτάσουν όλοι οι τετραψήφιοι αριθμοί, εκτός από εκείνους με όλα τα ψηφία ίδια, στο $6174$ μετά από έναν ορισμένο αριθμό βημάτων; Η απάντηση είναι ναι, σε $7$ το πολύ βήματα.
```
Evidence: python over 1000..9999: all non-repdigits reach 6174, maximum 7 steps; Wikipedia Kaprekar's routine: "will reach 6174 within seven iterations"

OLD:
```
Dattaraya Ramchandra
```
NEW:
```
Dattatreya Ramchandra
```
Evidence: https://en.wikipedia.org/wiki/D._R._Kaprekar : "Dattatreya Ramchandra Kaprekar"

## 14 — 10958 = still not available
OLD:
```
alt="10958 = still not available"/></a></div>
```
NEW:
```
alt="10958 = still not available"/></a></div><div style="text-align: justify;">Η εικόνα γράφει τους αριθμούς από το \(10950\) έως το \(10968\) με τα ψηφία \(1, 2, \ldots, 9\) σε αύξουσα σειρά, τις τέσσερις πράξεις, δυνάμεις και παρενθέσεις. Για παράδειγμα:</div><div>\[\begin{aligned}10957&=(1+2)^{3+4}\cdot5-67+89\\ 10959&=12+3+456\cdot(7+8+9)\end{aligned}\]</div><div style="text-align: justify;">Ο Inder J. Taneja βρήκε τέτοιες παραστάσεις για όλους τους αριθμούς από το \(0\) έως το \(11111\), εκτός από το \(10958\). Εξαντλητική αναζήτηση με υπολογιστή (arXiv, \(2018\)) έδειξε ότι με αυτούς τους κανόνες δεν υπάρχει λύση. Αν όμως επιτρέψουμε και παραγοντικά, υπάρχει:</div><div>\[\begin{aligned}10958=\,&(1-2+3)\\ &\cdot(456+7!-8-9)\end{aligned}\]</div>
```
Evidence: python: all 18 lines of the image are right and use 1..9 in order. https://arxiv.org/abs/1302.1479 : "there are no missing numbers, except one, i.e., 10958 in the increasing case". https://arxiv.org/pdf/1810.05070 : "exhaustive proof that under Taneja's rules, 10958 is indeed impossible"; "10958 = (1 − 2 + 3) × (456 + 7! − 8 − 9), [Emmanuel Vantieghem]" (python: 10958)

## 15 — Τι είναι ο αριθμός Munchausen; Ορισμός και παράδειγμα το 3435
OLD:
```
alt="Munchausen Number"/></div>
```
NEW:
```
alt="Munchausen Number"/></div><div style="text-align: justify;">Αριθμός Munchausen λέγεται ένας φυσικός αριθμός που ισούται με το άθροισμα των ψηφίων του, αφού το καθένα υψωθεί στον εαυτό του. Για παράδειγμα:</div><div>\[3^3+4^4+3^3+5^5=3435\]</div>
```
Evidence: python: 27+256+27+3125 = 3435; definition as in the image

## 16 — Construction and Definition of Numbers
OLD:
```
<div style="text-align: justify;">The concept of numbers
```
NEW:
```
<div style="text-align: justify;">Το αγγλικό κείμενο που ακολουθεί είναι η αρχή ενός άρθρου του science4all.org για το πώς κατασκευάζονται οι αριθμοί μέσα από τη θεωρία συνόλων. Εξηγεί γιατί χρειάστηκε προσοχή στην επιλογή των αξιωμάτων, μετά το παράδοξο του Russell, και τι είναι το σύστημα αξιωμάτων ZFC.</div><div><br /></div><div style="text-align: justify;">The concept of numbers
```
Evidence: Greek introduction; Russell 1901 and Zermelo 1908 confirmed in Wikipedia (Russell's paradox; Zermelo–Fraenkel set theory)

OLD:
```
alt="Construction and Definition of Numbers"/></a></div>
```
NEW:
```
alt="Construction and Definition of Numbers"/></a></div><div style="text-align: justify;">Στην εικόνα οι ακέραιοι ορίζονται από ζεύγη φυσικών αριθμών: τα ζεύγη \((a,b)\) με την ίδια διαφορά \(a-b\) παριστάνουν τον ίδιο ακέραιο. Για παράδειγμα, τα \((0,2)\), \((1,3)\) και \((2,4)\) παριστάνουν το \(-2\).</div>
```
Evidence: image: diagonal bands of pairs labelled 5,4,…,−5; band of 0,2 / 1,3 / 2,4 / 3,5 is −2

## DUP 6 3739262223848277534
KEEP 3739262223848277534 / DELETE 6
Reason: same statement (312·221 = 68952, 213·122 = 25986); the other post (live, https://www.eisatopon.gr/2025/02/blog-post_1696.html) has it as text with its source; #6 is only an English image.

## DUP 15 1227379958717431351
KEEP 1227379958717431351 / DELETE 15
Reason: the live article https://www.eisatopon.gr/2025/07/blog-post_61.html has the same definition and the same example 3435, plus other bases; #15 is only an English image.

## DUP 5 1989249395158276065
KEEP 1989249395158276065 / DELETE 5
Reason: the live article https://www.eisatopon.gr/2026/09/fermat_01714101446.html contains the formula, F₀…F₄ prime and F₅ = 4.294.967.297; #5 is only an English image with the same list.

## TITLE 0: Δεκαδικά αναπτύγματα των 1/3, √2, √3, e και π, και η ισότητα 1 = 0,999…
## TITLE 1: Το 88 κατά προσέγγιση ως δύναμη του π, με τη σταθερά του Catalan, το ln 2 και το √e
## TITLE 2: Δυνάμεις του 2 χωρίς το ψηφίο 0: Οι γνωστοί εκθέτες από το 0 έως το 86
## TITLE 3: Διαδοχικά τετράγωνα με ίσα αθροίσματα: 78² + 79² + ⋯ + 84² = 85² + 86² + ⋯ + 90²
## TITLE 4: Το κλάσμα 99/70 ως προσέγγιση της √2: Σύγκριση δεκαδικών ψηφίων
## TITLE 5: Αριθμοί Fermat Fₙ = 2^(2ⁿ) + 1: Πρώτοι από τον F₀ έως τον F₄, σύνθετος ο F₅
## TITLE 6: Αντίστροφα ψηφία στο γινόμενο: 122 × 213 = 25986 και 221 × 312 = 68952
## TITLE 7: Πόσους πρώτους αριθμούς Mersenne γνωρίζουμε και ποιοι λέγονται διπλοί;
## TITLE 8: Ο υπερβατικός αριθμός iⁱ: Πώς γράφεται αλλιώς με τον τύπο του Euler;
## TITLE 9: Τριάδες με άθροισμα κύβων τον αριθμό που σχηματίζουν, όπως 296³ + 584³ + 415³
## TITLE 10: Η ισότητα 166³ + 500³ + 333³ = 166.500.333 και το μοτίβο που ξεκινά από το 153
## TITLE 11: Σοφί Ζερμέν, αριθμοί mystical και το πρόβλημα με το ρεβόλβερ και τις δύο σφαίρες
## TITLE 12: Ρωμαϊκοί αριθμοί: Προέλευση, κανόνες γραφής και ενδιαφέροντα στοιχεία (βίντεο)
## TITLE 13: Σταθερά Kaprekar 6174: Τρία παραδείγματα με τους αριθμούς 4358, 2011 και 3712
## TITLE 14: Γράφεται το 10958 με τα ψηφία από το 1 έως το 9 σε αύξουσα σειρά;
## TITLE 15: Τι είναι ο αριθμός Munchausen; Ορισμός και παράδειγμα το 3435
## TITLE 16: Πώς ορίζονται οι φυσικοί αριθμοί στη θεωρία συνόλων: Το παράδοξο Russell και η ZFC

## UNVERIFIED
- none

## NOTES
- Edits and titles are also given for the DUP posts 5, 6, 15, in case they are kept.
- 9: first line of the image is wrong: it prints 155500333, the correct value is 166500333 (166³+500³+333³). The other four lines are right. The added text says so.
- 9/10: the identity of #10 is the first line of #9; #10 now shows the pattern from 153, so keep both.
- 13 vs 6180897821674558872 and 7716843198615449319 (both live): same subject; #13 has three different fully worked examples, so kept. If only one is wanted, #13 is the weakest.
- 7 vs 1527308105346694353, 2725114390402547666, #35: same subject, but only #7 deals with double Mersenne primes: keep.
- 2 vs 3331425821738178690: that one is about whether 2^86 is the last; #2 has the full list: keep.
- 8 vs 2941852896143494099, 5427344599190935226: those derive the value; #8 is a multiple-choice question: keep.
- 12 vs 8682137063125273505, 7136723444273359334: different content (the video is not in 8682137063125273505): keep.
- 11: the Gauss quotation of 1837 is confirmed (Wikipedia, Sophie Germain, citing Mackinnon 1990 p. 347). Quiz values checked: 81649; 80 %; n = 1, 3; n = 2 (n < 300); not added to the post.
- 4: the image is a stock photo of a surprised woman, without mathematics.
- All links answered 200 (oeis, x.com, tovima.gr, science4all ×2, wikipedia, youtube oembed).

## DESC
- 0: Τα πρώτα δεκαδικά ψηφία των 1/3, √2, √3, e και π, μαζί με την ισότητα 1 = 0,999…, και σε ποια κατηγορία ανήκει κάθε αριθμός.
- 1: Μια αριθμητική σύμπτωση που δίνει σχεδόν 88 ως δύναμη του π, με εκθέτη που περιέχει τη σταθερά του Catalan, το ln 2 και το √e.
- 2: Οι γνωστοί εκθέτες k για τους οποίους το 2 στην k δεν περιέχει το ψηφίο 0, με τις αντίστοιχες δυνάμεις του 2 στην εικόνα.
- 3: Το άθροισμα των τετραγώνων από το 78 έως το 84 ισούται με το άθροισμα των τετραγώνων από το 85 έως το 90.
- 4: Σύγκριση των δεκαδικών ψηφίων του κλάσματος 99/70 και της τετραγωνικής ρίζας του 2.
- 5: Ο ορισμός των αριθμών Fermat και οι έξι πρώτοι όροι τους, από τον F₀ = 3 έως τον σύνθετο F₅ = 4.294.967.297.
- 6: Αν αντιστραφούν τα ψηφία των 122 και 213, αντιστρέφονται και τα ψηφία του γινομένου τους.
- 7: Πόσοι πρώτοι αριθμοί Mersenne είναι γνωστοί, ποιος είναι ο μεγαλύτερος και τι είναι ένας διπλός πρώτος Mersenne.
- 8: Τι είναι υπερβατικός αριθμός και μια ερώτηση πολλαπλής επιλογής για το iⁱ με τον τύπο του Euler.
- 9: Πέντε τριάδες αριθμών με άθροισμα κύβων ίσο με τον αριθμό που προκύπτει όταν γραφούν ο ένας δίπλα στον άλλον.
- 10: Η ισότητα 166³ + 500³ + 333³ = 166.500.333 και το μοτίβο στο οποίο ανήκει, με αρχή το 153.
- 11: Η ζωή της μαθηματικού Σοφί Ζερμέν, ένα πρόβλημα πιθανοτήτων με ρεβόλβερ, τρεις γρίφοι και οι λύσεις τριών παλαιότερων.
- 12: Βίντεο στα αγγλικά για την προέλευση και τους κανόνες γραφής των ρωμαϊκών αριθμών.
- 13: Η διαδικασία που οδηγεί κάθε τετραψήφιο με ψηφία όχι όλα ίδια στο 6174, με τρία αναλυτικά παραδείγματα.
- 14: Οι αριθμοί από το 10950 έως το 10968 γραμμένοι με τα ψηφία 1 έως 9 στη σειρά, και η εξαίρεση του 10958.
- 15: Ο ορισμός του αριθμού Munchausen και η επαλήθευση για το 3435 με δυνάμεις των ψηφίων του.
- 16: Αγγλικό κείμενο με ελληνική εισαγωγή για την κατασκευή των αριθμών στη θεωρία συνόλων, το παράδοξο Russell και τη ZFC.
