## 33 — Μαύρη τρύπα 123
OLD:
```
Από εκεί και πέρα, η διαδικασία οδηγεί αναπόφευκτα στο 123.
```
NEW:
```
Αν ο αριθμός έχει τουλάχιστον 4 ψηφία, ο νέος έχει πάντα λιγότερα, ενώ από μονοψήφιο ή διψήφιο προκύπτει τριάδα ψηφίων. Έτσι φτάνουμε πάντα σε τριάδα, και το επόμενο βήμα δίνει 033, 123, 213 ή 303 (αφού \( e + o = 3 \)). Καθεμία από αυτές έχει 1 ζυγό και 2 περιττά ψηφία, άρα οδηγεί στο <strong>123</strong>.
```
Evidence: The article promises the reason but gives none. Python: every n in 1..199999 reaches 123 in at most 5 steps; every (e,o,L) type tested for L<3000 also reaches 123. New length <= 3*len(L) < L for L>=4. Triples with e+o=3: 033,123,213,303 each have 1 even + 2 odd digits -> 123.

## 35 — 142857
OLD:
```
142857² = 20,408,122,449
```
NEW:
```
142857² = 20.408.122.449
```
Evidence: 142857**2 = 20408122449; English thousands commas would read as decimal commas in Greek.

OLD:
```
20,408 + 122,449 = <strong>142,857</strong>
```
NEW:
```
20.408 + 122.449 = <strong>142.857</strong>
```
Evidence: 20408+122449 = 142857; same separator defect.

## 36 — Prouhet-Tarry-Escott
OLD:
```
Η γενική μέθοδος για την κατασκευή τέτοιων συνόλων προέρχεται από τον Γάλλο
```
NEW:
```
Μια γενική μέθοδος για την κατασκευή τέτοιων συνόλων (που συνήθως δίνει περισσότερους από τους ελάχιστους όρους) προέρχεται από τον Γάλλο
```
Evidence: Prouhet's Thue-Morse construction splits 0..2^(k+1)-1 into two sets of 2^k numbers: 32 per set for k=5, against the ideal 6. https://en.wikipedia.org/wiki/Prouhet–Tarry–Escott_problem

OLD:
```
δεκαετίες πριν διατυπωθεί επίσημα το πρόβλημα από τους Tarry και Escott, στο όνομα των οποίων συνδέεται σήμερα.
```
NEW:
```
δεκαετίες πριν μελετήσουν το πρόβλημα οι Tarry και Escott, στις αρχές της δεκαετίας του 1910, με το όνομα των οποίων συνδέεται επίσης σήμερα.
```
Evidence: Grammar («στο όνομα των οποίων συνδέεται») and fact: Wikipedia "named after Eugène Prouhet, who studied it in the early 1850s, and Gaston Tarry and Edward B. Escott, who studied it in the early 1910s. The problem originates from letters of Christian Goldbach and Leonhard Euler (1750/1751)". https://en.wikipedia.org/wiki/Prouhet–Tarry–Escott_problem

## 37 — Kaprekar 2025
OLD:
```
, ο οποίος τους μελέτησε συστηματικά τη δεκαετία του 1950.
```
NEW:
```
, ο οποίος τους μελέτησε.
```
Evidence: The decade is unsupported: the paper MacTutor cites is "D R Kaprekar, On Kaprekar numbers, J. Rec. Math. 13 (1980-1981), 81-82". https://mathshistory.st-andrews.ac.uk/Biographies/Kaprekar/

OLD:
```
Το 2025 —έτος με ιδιαίτερη επικαιρότητα— είναι απλώς το τετράγωνο του πρώτου τέτοιου παραδείγματος πέρα από τα προφανή 1, 9 και 99.
```
NEW:
```
Το 2025 είναι απλώς το τετράγωνο του 45, του πρώτου τέτοιου παραδείγματος πέρα από τα προφανή 1 και 9.
```
Evidence: Python: Kaprekar numbers 1, 9, 45, 55, 99, 297, 703, ... ; 45 < 99, so 99 does not precede it. The year 2025 is no longer current (Dec 2026).

OLD:
```
ανεξάρτητα από τον αρχικό τετραψήφιο αριθμό που θα επιλέξει κανείς.
```
NEW:
```
όποιον τετραψήφιο αριθμό κι αν επιλέξει κανείς στην αρχή, αρκεί να μην έχει όλα τα ψηφία του ίδια.
```
Evidence: Wikipedia, Kaprekar's routine: "When leading zeroes are retained, only repdigits lead to the trivial Kaprekar's constant"; MacTutor: "Clearly starting with 1111 will yield 0". https://en.wikipedia.org/wiki/Kaprekar%27s_routine

## 38 — 4679307774
OLD:
```
προς τιμήν του Michael F. Armstrong, στο μάθημα πληροφορικής του οποίου στο Πανεπιστήμιο του Rochester πρωτοεμφανίστηκε η ιδέα.
```
NEW:
```
από τον Michael F. Armstrong, ο οποίος τη δεκαετία του 1960 έδινε την αναζήτησή τους ως άσκηση στο μάθημα πληροφορικής του στο Πανεπιστήμιο του Rochester· η ιδέα, πάντως, ήταν παλαιότερη.
```
Evidence: ProofWiki: "a teacher of computing at Rochester University in the 1960s. He set as an assignment an exercise to hunt for them. While the concept did not originate with him..."; earlier in Dudeney's Modern Puzzles (1926) and Hardy (1940). https://proofwiki.org/wiki/Definition:Pluperfect_Digital_Invariant/Historical_Note

OLD:
```
Το 1985, ο D. Winter απέδειξε —και ο D. Hoey επαλήθευσε— ότι υπάρχουν
```
NEW:
```
Το 1985, ο D. Winter βρήκε —και ο D. Hoey επαλήθευσε— ότι υπάρχουν
```
Evidence: MathWorld: "The 88 positive values were found by D. Winter in 1985 and verified by D. Hoey." https://mathworld.wolfram.com/NarcissisticNumber.html

## 40 — Ρωμαϊκοί αριθμοί
OLD:
```
δεν είναι καν <strong>γνήσια ρωμαϊκής</strong> εφεύρεσης:
```
NEW:
```
δεν είναι καν <strong>γνήσια ρωμαϊκή</strong> εφεύρεση:
```
Evidence: Grammar.

OLD:
```
που χρησιμοποιούσε ήδη παρόμοια σύμβολα ήδη από το 900 π.Χ. — πολύ πριν καν ιδρυθεί η ίδια η Ρώμη.
```
NEW:
```
που χρησιμοποιούσε παρόμοια σύμβολα για το 1, το 5, το 10, το 50 και το 100.
```
Evidence: 900 BC is the start of the Etruscan civilization, not of its numerals: Wikipedia "used by the Etruscans ... to write their language, from about 700 BC" (https://en.wikipedia.org/wiki/Etruscan_alphabet), after the traditional founding of Rome (753 BC). Symbols: "directly derived from the Etruscan number symbols ... for 1, 5, 10, 50, and 100" (https://en.wikipedia.org/wiki/Roman_numerals). Also doubled «ήδη».

OLD:
```
 — με την αθροιστική μορφή μάλιστα να προτιμάται συχνότερα σε επίσημες επιγραφές.
```
NEW:
```
 — δεν υπήρξε, άλλωστε, ποτέ ένα επίσημο, κοινά αποδεκτό πρότυπο.
```
Evidence: The preference claim is not in the source, which says: "there has never been an official or universally accepted standard for Roman numerals. Usage varied greatly in ancient Rome". https://en.wikipedia.org/wiki/Roman_numerals

OLD:
```
(τα τέσσερα πρώτα «I» ισορροπούν οπτικά με τα τέσσερα τελευταία ψηφία στην άλλη πλευρά)
```
NEW:
```
(τα τέσσερα σύμβολα του IIII ισορροπούν οπτικά με τα τέσσερα του VIII στην απέναντι πλευρά)
```
Evidence: The original is meaningless; on a dial 4 lies opposite 8 across the vertical axis, and len('IIII') = len('VIII') = 4.

OLD:
```
(όπως ο Ερρίκος Η΄ ή ο Λουδοβίκος ΙΔ΄)
```
NEW:
```
(όπως Henry VIII ή Louis XIV — στα ελληνικά γράφουμε Ερρίκος Η΄ και Λουδοβίκος ΙΔ΄, με ελληνική αρίθμηση)
```
Evidence: Η΄ and ΙΔ΄ are Greek numerals (8, 14), not Roman ones, so they do not illustrate the point; Wikipedia writes Henry VIII, Louis XIV. https://en.wikipedia.org/wiki/Roman_numerals

## 41 — Αυγουστίνος
OLD:
```
Το <strong>412 μ.Χ.</strong>, στο έργο του <em>
```
NEW:
```
Γύρω στο <strong>417 μ.Χ.</strong>, στο 12ο βιβλίο του έργου του <em>
```
Evidence: J. J. O'Donnell: "Books 1-3: No later than 1 September 413; probably no earlier than late 412 ... Books 11-13: By 417/18"; the passage is Book XII, ch. 18. https://faculty.georgetown.edu/jod/augustine/civ.html , https://www.newadvent.org/fathers/120112.htm

OLD:
```
θα έφτανε στα όρια της ασέβειας, αφού
```
NEW:
```
θα βυθιζόταν στα βάθη της ασέβειας, αφού
```
Evidence: City of God XII.18: "in order that they may sound the depths of their impiety, that God does not know all numbers". https://bkv.unifr.ch/works/cpl-313/versions/the-city-of-god/divisions/355

OLD:
```
Το αγαπημένο απόσπασμα του Cantor
```
NEW:
```
Το απόσπασμα που παρέθεσε ο Cantor
```
Evidence: See next evidence (Dauben): 'favourite' is not in the source.

OLD:
```
αυτό το ακριβώς απόσπασμα έγινε, 1.400 και πλέον χρόνια αργότερα, ένα από τα αγαπημένα κείμενα του <strong>Georg Cantor</strong>
```
NEW:
```
ακριβώς αυτό το απόσπασμα παρέθεσε, 1.400 και πλέον χρόνια αργότερα, σε εκτενή υποσημείωση των <em>Mitteilungen</em> (1887) ο <strong>Georg Cantor</strong>
```
Evidence: Dauben, Georg Cantor, p. 229: "he even went so far as to footnote an entire excerpt in the Mittheilungen, specifically part of Augustin's Chapter 19 of Book XII"; note 37: "Cantor (1887), 401". https://archive.org/details/georg-cantor-his-mathematics-and-philosophy-of-the-infinite-joseph-warren-dauben ; 1887-417 = 1470.

OLD:
```
 — του μαθηματικού που τον 19ο αιώνα
```
NEW:
```
 — ο μαθηματικός που τον 19ο αιώνα
```
Evidence: Agreement with the previous edit.

OLD:
```
Όταν ο Cantor ανακάλυψε το κείμενο του Αυγουστίνου, ενθουσιάστηκε βλέποντας ότι κάποιος, αιώνες πριν από αυτόν, είχε ήδη προβλέψει με θεολογικούς όρους μια ιδέα πολύ κοντινή στη δική του.
```
NEW:
```
Όπως είπε αργότερα ο Cantor, διαπίστωσε ότι ο Αυγουστίνος είχε ήδη εκφράσει, με θεολογικούς όρους, μια ιδέα πολύ κοντινή στη δική του.
```
Evidence: Dauben p. 229: "Years later, Cantor said he realized that Saint Augustine had expressed much the same idea in his De civitate Dei". No enthusiasm mentioned.

## 42 — Fibonacci σε κλάσμα
OLD:
```
Ομαδοποιήστε τα δεκαδικά ψηφία σε αυξανόμενα πλήθη — <strong>1, 1, 2, 3, 5, 8, 13, 21, 34, 55, ...</strong> — και θα αναγνωρίσετε αμέσως την ακολουθία <strong>Fibonacci</strong>!
```
NEW:
```
Διαβάστε τα πρώτα ψηφία ένα ένα — <strong>1, 1, 2, 3, 5</strong> — και θα αναγνωρίσετε αμέσως την αρχή της ακολουθίας <strong>Fibonacci</strong> (1, 1, 2, 3, 5, 8, 13, 21, ...)!
```
Evidence: Python: 100/89 = 1.12359550561797752808988764...; only 1,1,2,3,5 are readable, no grouping gives 8, 13, 21, 34, 55.

OLD:
```
το αρχικό ψηφίο δείχνει «1.1 2 3 5 9(5505...)» αντί να συνεχίζει καθαρά με το 8, 13, 21 κ.λπ.
```
NEW:
```
μετά το 1.1235 εμφανίζεται 9 αντί για 8: ο επόμενος όρος, το 13, είναι διψήφιος και μεταφέρει μία μονάδα στην προηγούμενη θέση.
```
Evidence: Same expansion: digit 9 = F_6 (8) + carry 1 from F_7 = 13. «το αρχικό ψηφίο δείχνει» makes no sense.

OLD:
```
ακριβώς η μορφή «1 − x − x²» του παρονομαστή της γεννήτριας συνάρτησης, με x
```
NEW:
```
ακριβώς η παράσταση 1 − x − x² του παρονομαστή της γεννήτριας συνάρτησης, πολλαπλασιασμένη επί 10², 10⁴ και 10⁶, με x
```
Evidence: 1-1/10-1/100 = 89/100, 1-1/100-1/10000 = 9899/10000, 1-1/1000-1/10^6 = 998999/10^6.

## 43 — 5554³
OLD:
```
ο κύβος ενός τριψήφιου αθροίσματος
```
NEW:
```
ο κύβος ενός αθροίσματος τριών αριθμών
```
Evidence: 1713+2377+1464 = 5554, a four-digit number.

OLD:
```
επειδή δεν προκύπτουν από κανέναν γνωστό κανόνα
```
NEW:
```
επειδή δεν προκύπτουν από κάποιον προφανή κανόνα
```
Evidence: These numbers are a studied family: OEIS A006887 "Kaprekar triples": ..., 4949, 5049, 5455, 5554, 7172, ...; Iannucci and Foster, Kaprekar Triples, J. Integer Seq. 8 (2005). https://oeis.org/A006887

## 44 — 8208
OLD:
```
(ή αρμστρόνγκ αριθμοί, armstrong numbers)
```
NEW:
```
(ναρκισσιστικοί αριθμοί, γνωστοί και ως αριθμοί Armstrong)
```
Evidence: Wikipedia: "an Armstrong number (after Michael F. Armstrong)"; name wrongly in lower case/transliterated. https://en.wikipedia.org/wiki/Narcissistic_number

OLD:
```
🔍 Μόνο τρεις σε όλο το δεκαδικό σύστημα
```
NEW:
```
🔍 Μόνο τρεις τετραψήφιοι
```
Evidence: Python: 4-digit ones are 1634, 8208, 9474, but there are others of other lengths (153, 370, 371, 407, 54748, ...).

OLD:
```
αλλά γίνονται ολοένα και σπανιότεροι όσο αυξάνεται το πλήθος των ψηφίων, αφού η μέγιστη δυνατή τιμή του αθροίσματος αυξάνεται πολύ πιο αργά από το πλήθος των υποψήφιων αριθμών.
```
NEW:
```
αλλά είναι συνολικά μόλις 88 (χωρίς το 0), αφού για μεγάλα πλήθη ψηφίων η μέγιστη δυνατή τιμή του αθροίσματος είναι μικρότερη από κάθε αριθμό με τόσα ψηφία.
```
Evidence: Counts do not decrease steadily (python: 4 digits 3, 6 digits 1, 7 digits 4, 10 digits 1, 11 digits 8). MathWorld: 89 including 0, 88 positive; n*9^n < 10^(n-1) from n = 61. https://mathworld.wolfram.com/NarcissisticNumber.html

## 45 — 135, 175, 518, 598
OLD:
```
<p>Κοιτάξτε αυτούς τους τέσσερις τρίψηφιους αριθμούς:</p>
```
NEW:
```
<p>Κοιτάξτε αυτούς τους τέσσερις τριψήφιους αριθμούς:</p>
```
Evidence: Accent typo (τριψήφιος).

OLD:
```
οι μόνοι τρίψηφιοι αριθμοί
```
NEW:
```
οι μόνοι τριψήφιοι αριθμοί
```
Evidence: Accent typo.

OLD:
```
900 τρίψηφιους αριθμούς (100
```
NEW:
```
900 τριψήφιους αριθμούς (100
```
Evidence: Accent typo.

OLD:
```
🎯 Οι μόνοι τέσσερις που υπάρχουν
```
NEW:
```
🎯 Οι μόνοι τριψήφιοι που υπάρχουν
```
Evidence: Python: same property outside three digits: 89 = 8+9², 1306, 1676, 2427, 2646798.

## 47 — Πέντε διάσημοι αριθμοί
OLD:
```
ο μαθηματικός ιστορικός <strong>Eli Maor</strong>
```
NEW:
```
ο ιστορικός των μαθηματικών <strong>Eli Maor</strong>
```
Evidence: Wording («μαθηματικός ιστορικός» = mathematical historian, mistranslation).

OLD:
```
αναρωτώμενος αν πρόκειται για αξιοσημείωτη σύμπτωση ή για κάτι βαθύτερο στη δομή των μαθηματικών —
```
NEW:
```
αναρωτώμενος αν πρόκειται για αξιοσημείωτη σύμπτωση ή για μια απλή λεπτομέρεια στο μεγάλο σχέδιο του Δημιουργού —
```
Evidence: Maor, e: The Story of a Number: "those that are most important to mathematics—0, 1, √2, e and π—are located within less than four units on the number line. A remarkable coincidence? A mere detail in the Creator's grand design? I let the reader decide." https://archive.org/details/e-the-story-of-a-number-eli-maor

OLD:
```
ήταν ο πρώτος αριθμός που αποδείχθηκε <strong>άρρητος</strong>, από
```
NEW:
```
ήταν πιθανότατα ο πρώτος αριθμός που αποδείχθηκε <strong>άρρητος</strong>, από
```
Evidence: Wikipedia: "It was probably the first number known to be irrational ... Little is known with certainty about the time or circumstances of this discovery". https://en.wikipedia.org/wiki/Square_root_of_2

OLD:
```
Ο φυσικός Richard Feynman την αποκαλούσε «την πιο αξιοσημείωτη εξίσωση των μαθηματικών», ακριβώς επειδή συνδέει
```
NEW:
```
Ο φυσικός Richard Feynman, έφηβος ακόμη, την έγραψε στο σημειωματάριό του ως «τον πιο αξιοσημείωτο τύπο των μαθηματικών». Η ταυτότητα συνδέει
```
Evidence: Gleick, Genius, reproduces the teenage notebook: "THE MOST REMARKABLE FORMULA IN MATH. e^{iπ}+1=0 (FROM SCIENCE HISTORY OF THE UNIVERSE)" https://archive.org/details/genius-the-life-and-science-of-richard-feynman-james-gleick . In the Lectures the similar phrase refers to the general formula e^{iθ} (https://en.wikipedia.org/wiki/Euler%27s_formula). The reason «ακριβώς επειδή» is not his.

OLD:
```
τη γεωμετρία και τους μιγαδικούς αριθμούς.</p>
```
NEW:
```
τη γεωμετρία και τους μιγαδικούς αριθμούς.</p></div>
```
Evidence: HTML: the post has one unclosed <div> (openings minus closings = 1); after the edit the count is balanced.

## 48 — Κολοβούμενοι πρώτοι
OLD:
```
και κάθε φορά που μένει θα είναι πρώτος αριθμός:
```
NEW:
```
και κάθε φορά αυτό που μένει θα είναι πρώτος αριθμός:
```
Evidence: Missing words. Python: all 8 numbers in the chain are prime.

OLD:
```
που υπάρχουν στο δεκαδικό σύστημα.</p>
```
NEW:
```
που υπάρχουν στο δεκαδικό σύστημα (χωρίς μηδενικά στα ψηφία τους).</p>
```
Evidence: Python with non-zero digits: 4260 left-truncatable primes, largest 357686312646216567629137 (24 digits); the count holds only when zeros are excluded.

OLD:
```
άρα κάθε ψηφίο μετά το πρώτο (εκτός από το ίδιο το τελευταίο) πρέπει
```
NEW:
```
άρα κάθε ψηφίο μετά το πρώτο, και το τελευταίο, πρέπει
```
Evidence: The last digit must also be 1, 3, 7 or 9, because the whole number is a prime > 5 (the article itself says so). Python: 83 in total, using only these digits.

OLD:
```
Το φαινόμενο μελετήθηκε συστηματικά για πρώτη φορά το <strong>1977</strong>, σε άρθρο των
```
NEW:
```
Το φαινόμενο είχε συζητηθεί ήδη από τα τέλη της δεκαετίας του 1960 και μελετήθηκε συστηματικά το <strong>1977</strong>, σε άρθρο των
```
Evidence: Prime Pages: "Card called them snowball primes in 1968 ... Walstrom and Berg in 1969 called them prime-primes". https://t5k.org/glossary/xpage/RightTruncatablePrime.html

## 49 — 6210001000
OLD:
```
Ο αριθμός αυτός εμφανίστηκε για πρώτη φορά σε γρίφους ψυχαγωγικών μαθηματικών στα τέλη της δεκαετίας του <strong>1970</strong>.
```
NEW:
```
Ο αριθμός αυτός εμφανίζεται σε γρίφους ψυχαγωγικών μαθηματικών τουλάχιστον από το <strong>1968</strong>, όταν απόδειξη της μοναδικότητάς του δημοσιεύτηκε στη στήλη γρίφων του Allan Gottlieb στο Technology Review του MIT.
```
Evidence: Gardner, Mathematical Circus, answer 7: "The only answer is 6,210,001,000 ... a good one [proof] by Edward P. DeLorenzo is in Allan J. Gottlieb's puzzle column in the Massachusetts Institute of Technology's Technical Review for February 1968". https://archive.org/details/mathematical-circus

OLD:
```
ο οποίος τον περιέγραψε ως «tally number» (αριθμό-καταμέτρησης) στο βιβλίο του
```
NEW:
```
ο οποίος τον παρουσίασε ως γρίφο («The 10-Digit Number») στο βιβλίο του
```
Evidence: Full-text search of the same book: 'tally' 0 hits; the problem is headed "7. THE 10-DIGIT NUMBER". OEIS A046043 also cites "M. Gardner, Mathematical Circus, pp. 128; 135 Prob. 7".

## TITLE 40: 🏛️ Οι Ρωμαϊκοί Αριθμοί: Πάνω από Δύο Χιλιετίες Επιβίωσης
## TITLE 45: 🔢 Οι Τέσσερις Τριψήφιοι που «Χτίζονται» από τα Ίδια τους τα Ψηφία

## UNVERIFIED
None left. The title of #40 («2.800 Χρόνια») rested on 900 BC, which I could not find as a date for Etruscan numerals (searched Wikipedia: Etruscan numerals, alphabet, language, civilization); hence the TITLE proposal.

## NOTES
- No DRAFT and no DUP proposed.
- #48 image: shows 73957 with the last 7 cut off. 73957 = 13 × 5689 and 7395 = 3·5·17·29, so neither number is prime. The article text is right and does not mention them, but the image contradicts the topic: a replacement showing 73939133 is advisable.
- #40 image: carries «ETRUSCAN ORIGINS · 900 BC» (alt text too). 900 BC is the start of the Etruscan civilization; writing is attested from about 700 BC. Replacement advisable, not essential.
- #47 image: the list under «Η ταυτότητα του Euler» includes √2, which is not in the identity; faint background text reads π ≈ 3.11829; the scale is not uniform after 2. The main labels (1.414, 2.718, 3.142) are right.
- All other images checked, numbers correct (#35, #36 both, #37, #38, #39, #42, #43, #44, #45, #46, #49).
- #34, #39, #46: no edits; checked (Erdős quotation: MacTutor quotations page and TodayInSci citing Hoffman 1998, p. 44; 25935017 and 27594 recomputed).
- #41 quotation is a fair rendering of City of God XII.18 (New Advent: "presume to fix limits to His knowledge").
- Overlaps, keep both unless the owner prefers one: #35 / nu1 2676980219108750872 (142857) share the table and 1/7, but #35 alone has 142857² and nu1 alone has ×7 = 999999; #28 has a short 142857 section. This is the closest pair.
- #36 / nu1 1195145490398882889: the nu1 sets are the #36 sets plus 1; different text. #49 / nu1 374803583774184666 (autobiographical numbers), b23, b248: different content. #38 / #44 / #18 / b36: different narcissistic numbers. #37 / b03 4930410734473795691: article versus puzzle. #33 / b113 1559415614520453697: article versus a short item in a collection.

## DESC
- 33: Μετράμε ζυγά, περιττά και συνολικά ψηφία ενός αριθμού ξανά και ξανά: δείτε γιατί η διαδικασία καταλήγει πάντα στο 123.
- 34: Γιατί είναι όμορφοι οι αριθμοί; Η απάντηση του Paul Erdős με την Ένατη Συμφωνία του Μπετόβεν και λίγα λόγια για τη ζωή του.
- 35: Τα πολλαπλάσια του 142857 από το 1 έως το 6 έχουν τα ίδια ψηφία σε κυκλική σειρά: η σχέση με το 1/7 και μια ιδιότητα του τετραγώνου του.
- 36: Δύο εξάδες αριθμών με ίσα αθροίσματα από την πρώτη έως την πέμπτη δύναμη: μια ιδανική λύση του προβλήματος Prouhet-Tarry-Escott.
- 37: 2025 = (20+25)², 3025 = (30+25)² και 9801 = (98+01)²: γνωρίστε τους αριθμούς Kaprekar και τη σταθερά 6174.
- 38: Το 4.679.307.774 ισούται με το άθροισμα των δέκατων δυνάμεων των ψηφίων του: ο μοναδικός 10ψήφιος ναρκισσιστικός αριθμός.
- 39: Το 25.935.017 είναι το άθροισμα των τετραγώνων των παραγοντικών από το 1! έως το 7!: μια κομψή αριθμητική περιέργεια.
- 40: Από τους Ετρούσκους ως τα σημερινά ρολόγια: πώς λειτουργούν οι ρωμαϊκοί αριθμοί, γιατί δεν έχουν μηδέν και το μυστήριο του IIII.
- 41: Στην Πολιτεία του Θεού ο Αυγουστίνος υποστήριξε ότι ο Θεός γνωρίζει όλους τους άπειρους αριθμούς, ιδέα που παρέθεσε αργότερα ο Cantor.
- 42: Το 100/89, το 10000/9899 και το 1000000/998999 κρύβουν στα δεκαδικά τους τους αριθμούς Fibonacci: η εξήγηση με τη γεννήτρια συνάρτηση.
- 43: (1713 + 2377 + 1464)³ = 171323771464: ο κύβος του αθροίσματος είναι η συνένωση των τριών προσθετέων του.
- 44: 8⁴ + 2⁴ + 0⁴ + 8⁴ = 8208: οι τρεις τετραψήφιοι αριθμοί που ισούνται με το άθροισμα των τέταρτων δυνάμεων των ψηφίων τους.
- 45: 135, 175, 518 και 598: οι μόνοι τριψήφιοι που ισούνται με το άθροισμα των ψηφίων τους υψωμένων στην 1η, 2η και 3η δύναμη.
- 46: 73 × 9 × 42 = 7 × 3942: τα ίδια πέντε ψηφία, ομαδοποιημένα διαφορετικά, δίνουν και στις δύο πλευρές γινόμενο 27.594.
- 47: Οι αριθμοί 0, 1, √2, e και π απέχουν λιγότερο από 4 μονάδες: η παρατήρηση του Eli Maor και η ταυτότητα του Euler.
- 48: Ο 73939133 μένει πρώτος όσα ψηφία κι αν κόψουμε από δεξιά: οι 83 τέτοιοι πρώτοι και οι 4.260 που κόβονται από αριστερά.
- 49: Ο 6210001000 περιγράφει τα ίδια του τα ψηφία και είναι ο μοναδικός τέτοιος αριθμός στο δεκαδικό: τι ισχύει σε άλλες βάσεις.
