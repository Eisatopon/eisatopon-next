## 0 — 588² + 2353² = 5882353 – Μια όμορφη αριθμητική σύμπτωση
OLD:
```
✨ Ένα όμορφο αριθμητικό coincidence
```
NEW:
```
✨ Μια όμορφη αριθμητική σύμπτωση
```
Evidence: English word in Greek text (rule 7c). The identity itself: 345744+5536609=5882353, computed, correct.

## 2 — ✂️ Το "Λάθος" Κόλπο Απλοποίησης Κλασμάτων που... Δουλεύει!
OLD:
```
Οριζόντια εικόνα 16:9 σε νέα μοντέρνα γκαλερί
```
NEW:
```
Μοντέρνα γκαλερί
```
Evidence: image-prompt residue in alt.

OLD:
```
19/95 = 1φ/φ5 = 1/5, 16/64 = 1φ/φ4 = 1/4, 26/65 = 2φ/φ5 = 2/5
```
NEW:
```
19/95 = 1/5, 16/64 = 1/4, 26/65 = 2/5
```
Evidence: garbled "φ" in alt; the image shows struck digits 9, 6, 6. Fractions computed equal: python list of two-digit cases = 16/64, 19/95, 26/65, 49/98.

## 3 — Paul Erdős – Ένας από τους πιο παραγωγικούς μαθηματικούς και οι διάσημ
OLD:
```
Infographic Erdős Numbers 0,1,2. Αριστερά καθαρό πορτρέτο Paul Erdős 1913-1996 Hungarian mathematician Erdős Number 0. Μέση το διάγραμμα με εικονίδια ανθρώπων και χαρτιά που δείχνει Erdős → +1 → +1 +2. Δεξιά Hank Aaron 1934-2021 με φανέλα Braves 44 και ρόπαλο, λεζάντα Baseball legend 755 Home Runs Erdős Number = 2.
```
NEW:
```
Αριθμοί Erdős: αριστερά ο Paul Erdős (αριθμός 0), στη μέση διάγραμμα συνεργασιών Erdős → 1 → 2, δεξιά ο Hank Aaron με φανέλα των Braves
```
Evidence: alt text says Aaron has "Erdős Number = 2" and lists data that are not in the image; the text (correctly) says 1. https://en.wikipedia.org/wiki/Paul_Erdős : "Hank Aaron can be considered to have an Erdős number of 1, because they both autographed the same baseball ... when Emory University awarded them honorary degrees on the same day".

OLD:
```
μπέιζμπολίστας
```
NEW:
```
μπεϊζμπολίστας
```
Evidence: typo, two accents in one word.

OLD:
```
Δούλευε σχεδόν 20 ώρες την ημέρα
```
NEW:
```
Λέγεται ότι δούλευε 19 ώρες την ημέρα
```
Evidence: Simon Singh review of Hoffman's biography: "worked for nineteen hours each day" (https://simonsingh.net/books/recommended-books/mathematics-books/the-man-who-loved-only-numbers-2, fetched).

OLD:
```
ακόμα και σήμερα.
</p>
</div>

</div>
```
NEW:
```
ακόμα και σήμερα.
</p>
</div>

</div>
</div>
```
Evidence: broken HTML: one <div> is never closed (tag count 1 open div; 0 after the edit).

## 4 — 🔄 Μια Κομψή Ισότητα: (27/8)^(9/4) = (9/4)^(27/8)!
OLD:
```
Οριζόντια εικόνα 16:9 μιας μοντέρνας γκαλερί
```
NEW:
```
Μοντέρνα γκαλερί
```
Evidence: image-prompt residue in alt.

OLD:
```
 Θέλεις να το δοκιμάσουμε και σε άλλη εκδοχή;
```
NEW:
```

```
Evidence: AI chat residue in alt.

OLD:
```
15,4389…
```
NEW:
```
15,4388…
```
Evidence: mpmath: (27/8)^(9/4) = (9/4)^(27/8) = 15.438887358552583...; with "…" the digits must be 15,4388.

OLD:
```
που ισχύει ακριβώς όταν \( 3x^2 = 2x^3 \)
```
NEW:
```
που (για \( x \gt 0 \) και \( x \neq 1 \)) ισχύει ακριβώς όταν \( 3x^2 = 2x^3 \)
```
Evidence: for x=1 both sides equal 1 although 3x²≠2x³ (computed), so the "exactly when" needs x≠1.

## 5 — 🔢 Το Εργοστάσιο των Άσσων: Ένα Εντυπωσιακό Μοτίβο με το 9!
OLD:
```
A detailed industrial steampunk scene set in a warm, amber-lit factory. A large brass machine embossed with a clear number &quot;9&quot; nameplate processes bright, glowing golden number &quot;1&quot; digits along an assembly line. Mechanical robotic arms, gears, hanging lanterns, and tiny mechanical animals add detail to the cozy workshop atmosphere.
```
NEW:
```
Ατμοπάνκ εργοστάσιο με μια ορειχάλκινη μηχανή που φέρει τον αριθμό 9 και παράγει φωτεινούς άσσους πάνω σε ιμάντα μεταφοράς
```
Evidence: English generated description as alt in a Greek post; replacement describes the image as seen.

OLD:
```
συνεχίζεται ακριβώς όσο θα περιμέναμε, όσο μακριά κι αν προχωρήσουμε την ακολουθία.
```
NEW:
```
συνεχίζεται όσο μακριά κι αν προχωρήσουμε, αρκεί μετά το 123456789 να λογαριάζουμε και τα κρατούμενα: 123456789 × 9 + 10 = 1111111111 και 1234567900 × 9 + 11 = 11111111111.
```
Evidence: computed: juxtaposing digits fails, 12345678910×9+11 = 111111110201; with N(k+1)=10·N(k)+(k+1), 9·N(k)+(k+1) is a repunit for every k checked up to 39.

## 7 — 🔢 Οι Αριθμοί Dudeney: Μόνο Έξι στο Σύμπαν!
OLD:
```
Μόνο έξι αριθμοί έχουν αυτή
```
NEW:
```
Μόνο έξι θετικοί ακέραιοι έχουν αυτή
```
Evidence: 0 also satisfies it: https://oeis.org/A046459 "0, 1, 8, 17, 18, 26, 27"; python search gives the same six positive ones.

OLD:
```
που τους ανακάλυψε — γνωστό επίσης για τα πολυάριθμα κομψά μαθηματικά παζλ που δημιούργησε στη διάρκεια της ζωής του.
```
NEW:
```
που παρουσίασε την ιδιότητα σε έναν από τους γρίφους του. Την ακολουθία, πάντως, τη βρήκε πρώτος ο Γάλλος μαθηματικός Claude Séraphin Moret-Blanc το 1879.
```
Evidence: https://oeis.org/A046459 : "This sequence was first found by the French mathematician Claude (Séraphin) Moret-Blanc in 1879"; https://en.wikipedia.org/wiki/Dudeney_number : "Henry Dudeney, who noted the existence of these numbers in one of his puzzles, Root Extraction".

## 10 — 🔢 Ο Αριθμός που "Χτίζεται" από τα Δικά του Ψηφία!
OLD:
```
«αρμονικούς αριθμούς Armstrong»
```
NEW:
```
«αριθμούς Armstrong»
```
Evidence: "αρμονικός" (harmonic) is a different notion; the English term given in the same sentence is "narcissistic numbers". The post's number is listed in https://oeis.org/A032799 with 19 other terms.

## 11 — Υπερσύνθετοι Αριθμοί: Τα Νέα Μαθηματικά Εργαλεία για την Ψηφιακή Επεξε
OLD:
```
Διάγραμμα Venn με ομόκεντρες ελλείψεις που αναπαριστά την ιεραρχία των συστημάτων αριθμών μέσω της κατασκευής Cayley-Dickson, συνοδευόμενο από υπόμνημα.Στο εσωτερικό διάγραμμα: Εμφανίζονται διαδοχικά εμπεριεχόμενα σύνολα με τα αντίστοιχα σύμβολά τους: $\mathbb{R}$ (Real numbers / Πραγματικοί), $\mathbb{C}$ (Complex numbers / Μιγαδικοί), $\mathbb{Q}$ (Quaternions / Τετραδόνια), $\mathbb{O}$ (Octonions / Οκταδόνια), $\mathbb{S}$ (Sedenions / Σεδενόνια), $\mathbb{P}$ (Pathions), $\mathbb{X}$ (Chingons), $\mathbb{U}$ (Routons) και $\mathbb{V}$ (Voudons).Στο υπόμνημα (πλαίσιο στο κάτω μέρος): Παρατίθενται τα σύμβολα, οι ονομασίες και οι διαστάσεις (dimensions) κάθε συστήματος:$\mathbb{R}$ – Real numbers (1D)$\mathbb{C}$ – Complex numbers (2D)$\mathbb{Q}$ – Quaternions (4D)$\mathbb{O}$ – Octonions (8D)$\mathbb{S}$ – Sedenions (16D)$\mathbb{P}$ – Pathions (32D)$\mathbb{X}$ – Chingons (64D)$\mathbb{U}$ – Routons (128D)$\mathbb{V}$ – Voudons (256D)
```
NEW:
```
Διάγραμμα με ομόκεντρες ελλείψεις για την ιεραρχία των αριθμητικών συστημάτων Cayley–Dickson: πραγματικοί (1D), μιγαδικοί (2D), τετραδόνια (4D), οκτόνια (8D), σεντένια (16D) και συνέχεια έως τις 256 διαστάσεις
```
Evidence: raw LaTeX ($\mathbb{R}$ ...) in alt. Dimensions as in the image legend and in the paper (4D quaternions, 8D octonions, 16D sedenions ... 256D voudons).

OLD:
```
μια νέα κατηγορία αριθμών, οι <b>
```
NEW:
```
μια ευρύτερη κατηγορία αριθμών, οι <b>
```
Evidence: not a new class: the paper itself (https://doi.org/10.3390/math13030504) covers quaternions and octonions as 19th-century systems: "in 1843, the Irish mathematician Sir William R. Hamilton defined quaternions"; "The first bicomplex numbers, called tessarines, were proposed ... in 1848 by James Cockle".

OLD:
```
Σε πρόσφατη δημοσίευση στο περιοδικό
```
NEW:
```
Σε δημοσίευση του Φεβρουαρίου 2025 στο περιοδικό
```
Evidence: Crossref https://api.crossref.org/works/10.3390/math13030504 : published 2025-2-3.

OLD:
```
Η μελέτη συγκρίνει δύο βασικές προσεγγίσεις αναπαράστασης σημάτων:
```
NEW:
```
Η μελέτη παρουσιάζει δύο πιθανές προσεγγίσεις για την αναπαράσταση των υπερσύνθετων αριθμών:
```
Evidence: abstract (Crossref): "Two possible approaches for representing hypercomplex numbers are proposed—based on real numbers and based on complex numbers." Not signals.

OLD:
```
<i>Hypercomplex Numbers in Digital Signal Processing</i>
```
NEW:
```
<i>Hypercomplex Numbers—A Tool for Enhanced Efficiency and Intelligence in Digital Signal Processing</i>, Mathematics, 2025
```
Evidence: Crossref title of DOI 10.3390/math13030504.

## 12 — 🚂 Οι Θαυμαστοί Αριθμοί Demlo – Τα Τετράγωνα των Repunits
OLD:
```
Fall in love with some activity, and do it! Nobody ever figures out what life is all about, and it doesn't matter. Explore the world. Nearly everything is really interesting if you go into it deeply enough. Work as hard and as much as you want to on the things you like to do the best. Don't think about what you want to be, but what you want to do. Keep up some kind of a minimum with other things so that society doesn't stop you from doing anything at all.  -- R. Feynman
```
NEW:
```
Τα τετράγωνα των αριθμών 1, 11, 111, … έως 111111111 και το παλινδρομικό μοτίβο 121, 12321, 1234321, …
```
Evidence: alt holds an unrelated Feynman quotation; the image shows √121=11 ... √12345678987654321=111111111 (all nine lines recomputed, correct).

## 13 — 0️⃣ Το Μηδέν - Η πιο ισχυρή απουσία στην ιστορία της ανθρωπότητας
OLD:
```
log<sub>a</sub>(1) = 0.
```
NEW:
```
log<sub>a</sub>(1) = 0 (για a &gt; 0, a ≠ 1).
```
Evidence: the preceding condition a ≠ 0 is not enough: the logarithm needs a>0, a≠1 (log 1/log a is undefined at a=1).

OLD:
```
Οι εξισώσεις λύνονται μεταφέροντας όλους τους όρους στο μηδέν.
```
NEW:
```
Πολλές εξισώσεις λύνονται αν μεταφέρουμε όλους τους όρους στο ένα μέλος, ώστε στο άλλο να μείνει το μηδέν.
```
Evidence: overstated and unclear: e.g. 2x=6 is solved without it.

OLD:
```
Η ιδέα του μηδενός γεννήθηκε στην Ινδία (~200 π.Χ.) με το σύμβολο bindu (τελεία) που
ονομαζόταν shunya (= κενό).
```
NEW:
```
Στην Ινδία η λέξη shunya (= κενό) χρησιμοποιείται για το μηδέν ήδη από τον Pingala (3ος–2ος αιώνας π.Χ.), ενώ το σύμβολο της τελείας (bindu) εμφανίζεται σε μεταγενέστερα χειρόγραφα. Ένα σύμβολο κενής θέσης είχαν νωρίτερα και οι Βαβυλώνιοι.
```
Evidence: https://en.wikipedia.org/wiki/0 : "Pingala (c. 3rd or 2nd century BC) ... used the Sanskrit word śūnya explicitly to refer to zero"; "A symbol for zero, a black dot, is used throughout the Bakhshali manuscript ... date the manuscript to AD 799 – 1102"; "By 300 BC, a punctuation symbol (two slanted wedges) was repurposed as a placeholder" (Babylonian; three hooks at Kish as early as 700 BC).

OLD:
```
συνδυάζει «βροχή» και «εντολή», συμβολίζοντας ομίχλη όπου
δεν φαίνεται τίποτα.
```
NEW:
```
αποτελείται από το «βροχή» (雨) και το 令, που δηλώνει την προφορά. Αρχικά σήμαινε ψιλή βροχή και αργότερα «λίγο που απομένει», απ’ όπου και το μηδέν.
```
Evidence: https://en.wiktionary.org/wiki/零 : phono-semantic compound "雨 rain + phonetic 令"; "obsolete: drizzle"; "repurposed in 1248 by mathematician Li Ye as a placeholder, extending from its a little bit (of rain) meaning to indicate a bit more remaining". No "fog".

OLD:
```
(0 Kelvin, περίπου −273,15°C)
```
NEW:
```
(0 Kelvin, δηλαδή −273,15°C)
```
Evidence: https://en.wikipedia.org/wiki/Absolute_zero : "The Kelvin scale is defined so that absolute zero is 0 Kelvin, equivalent to −273.15 °C".

OLD:
```
το σημείο όπου παύει κάθε θερμική κίνηση σωματιδίων.
```
NEW:
```
το σημείο όπου η κίνηση των σωματιδίων γίνεται η ελάχιστη δυνατή, χωρίς να μηδενίζεται εντελώς λόγω της κβαντικής ενέργειας μηδενικού σημείου.
```
Evidence: https://en.wikipedia.org/wiki/Absolute_zero : "The particles still exhibit zero-point energy motion, as mandated by the Heisenberg uncertainty principle".

OLD:
```
in Null Komma nichts
```
NEW:
```
in null Komma nichts
```
Evidence: https://www.duden.de/rechtschreibung/null_Kardinalzahl (fetched): "in null Komma nichts (umgangssprachlich: überraschend, sehr schnell)", lower case.

OLD:
```
= τοπικό, αυθεντικό προϊόν.
```
NEW:
```
= τοπικό προϊόν, που έχει διανύσει μικρή απόσταση.
```
Evidence: https://it.wikipedia.org/wiki/Chilometro_zero : "dicendo che un prodotto è \"a chilometri zero\" s'intende dire che, per arrivare dal luogo di produzione a ..." (distance, not authenticity).

OLD:
```
Στον Ταοϊσμό, το Wuji (0) συμβολίζει το Χάος, την Αρχή και το Τέλος.
```
NEW:
```
Στην κινεζική φιλοσοφία, το Wuji (= «χωρίς όριο») δηλώνει το άπειρο και, αργότερα, την αρχέγονη κατάσταση του σύμπαντος.
```
Evidence: https://en.wikipedia.org/wiki/Wuji_(philosophy) : "meaning 'without limit') originally referred to infinity. In Neo-Confucian cosmology, it came to mean the \"primordial universe\"".

## 14 — 🔵🔢 Topology of Numbers: Ένα δωρεάν βιβλίο που ενώνει αριθμούς και σχήμ
OLD:
```
καθηγητής στο Πανεπιστήμιο Cornell
```
NEW:
```
ομότιμος καθηγητής στο Πανεπιστήμιο Cornell
```
Evidence: https://math.cornell.edu/allen-hatcher : "Professor Emeritus"; his homepage: "I have retired from teaching".

## 15 — Το Μηδέν που Δεν Υπήρχε – Γιατί οι Ρωμαϊκοί Αριθμοί δεν Έχουν Μηδέν
OLD:
```
Οι Ρωμαίοι χτίσαν
```
NEW:
```
Οι Ρωμαίοι έχτισαν
```
Evidence: grammar.

OLD:
```
<img border="0" data-original-height="1254" data-original-width="1254" src="
```
NEW:
```
<img alt="Ρωμαϊκοί αριθμοί από το I έως το XII σε ομόκεντρους κύκλους που μικραίνουν προς μια κεντρική τελεία" border="0" data-original-height="1254" data-original-width="1254" src="
```
Evidence: the image has no alt; description from the image as seen.

OLD:
```
η
τιμή κάθε συμβόλου δεν εξαρτάται από τη θέση του, όπως συμβαίνει στο δικό μας δεκαδικό σύστημα.
```
NEW:
```
η
αξία κάθε συμβόλου δεν πολλαπλασιάζεται ανάλογα με τη θέση του, όπως συμβαίνει στο δικό μας δεκαδικό σύστημα.
```
Evidence: position does matter in subtractive forms (IX=9, XI=11; the image itself shows both), only not as a place value. https://en.wikipedia.org/wiki/Roman_numerals : "As a non-positional numeral system, Roman numerals have no \"place-keeping\" zeros".

OLD:
```
X σημαίνει πάντα 10, όπου κι αν εμφανιστεί.
```
NEW:
```
X αξίζει πάντα 10, είτε προστίθεται (LX = 60) είτε αφαιρείται (XL = 40).
```
Evidence: XL = 50−10 = 40, LX = 50+10 = 60: the same subtractive rule.

OLD:
```
έφτασε στην Ευρώπη κυρίως μέσω του
```
NEW:
```
διαδόθηκε στην Ευρώπη σε μεγάλο βαθμό χάρη στον
```
Evidence: see next edit. https://en.wikipedia.org/wiki/0 : "The Hindu–Arabic numeral system (base 10) reached Western Europe in the 11th century, via Al-Andalus"; "Fibonacci ... was instrumental in bringing the system into European mathematics in 1202".

OLD:
```
<strong>Fibonacci</strong> και του βιβλίου του
```
NEW:
```
<strong>Fibonacci</strong> και στο βιβλίο του
```
Evidence: agreement with the previous edit.

## 16 — 🔢 Ο Αριθμός 12 στην Αγία Γραφή και η Μαθηματική του Συμμετρία
OLD:
```
Πότε η θρησκευτική
```
NEW:
```
Όταν η θρησκευτική
```
Evidence: the subtitle is not a question; wrong word.

OLD:
```
(Αρ. 1:44)
```
NEW:
```
(Αρ. 1:20-44)
```
Evidence: https://bible-api.com/numbers+1:42-47 (WEB): v.44 is only the summary "These are those who were counted ... being twelve men"; the tribe-by-tribe count runs before it (it starts at 1:20 "The children of Reuben ...", World English Bible on Wikisource, and ends with Naphtali in vv. 42-43).

OLD:
```
Είναι ο λόγος που ο άνθρωπος επέλεξε το 12
ξανά και ξανά σε πρακτικά συστήματα μέτρησης: 12 μήνες τον χρόνο, 12 ώρες στον κύκλο του
ρολογιού, 12 ίντσες στο πόδι (foot), 12 ζώδια.
```
NEW:
```
Βοηθά να εξηγήσουμε γιατί το 12 εμφανίζεται
ξανά και ξανά σε συστήματα μέτρησης: 12 ώρες στον κύκλο του
ρολογιού, 12 ίντσες στο πόδι (foot). Οι 12 μήνες, πάντως, συνδέονται με τους περίπου δώδεκα κύκλους της Σελήνης μέσα σε έναν χρόνο.
```
Evidence: divisibility is not "the reason" for the months: https://en.wikipedia.org/wiki/Lunar_month : "a lunar year of twelve synodic months, or 354.36707 days"; 365.2422/29.530589 = 12.37.

OLD:
```
είναι
επίσης ασυνήθιστα πλούσιος: για παράδειγμα, υπάρχουν
```
NEW:
```
είναι
επίσης μεγάλος: για παράδειγμα, υπάρχουν
```
Evidence: overstated: C(n,k) grows for every n, 12 is not unusual (C(13,2)=78, C(13,3)=286 ...). The three values 66, 220, 495 computed, correct.

OLD:
```
δωδεκαδικό (base-12) σύστημα αρίθμησης χρησιμοποιήθηκε ιστορικά σε πολλούς πολιτισμούς ακριβώς
επειδή το 12 διαιρείται τόσο βολικά.
```
NEW:
```
δωδεκαδικό (base-12) σύστημα αρίθμησης απαντά σε λίγες γλώσσες, ενώ οι Ρωμαίοι χρησιμοποιούσαν δωδεκαδικά κλάσματα,
ακριβώς επειδή το 12 διαιρείται τόσο βολικά.
```
Evidence: https://en.wikipedia.org/wiki/Duodecimal : "Languages using duodecimal number systems are uncommon"; https://en.wikipedia.org/wiki/Roman_numerals : "The Romans used a duodecimal rather than a decimal system for fractions, as the divisibility of twelve ... makes it easier to handle the common fractions of 1/3 and 1/4".

## TITLE 0: 588² + 2353² = 5882353 – Μια όμορφη αριθμητική σύμπτωση
## TITLE 3: Paul Erdős – Ένας από τους πιο παραγωγικούς μαθηματικούς και οι διάσημοι αριθμοί Erdős
## TITLE 9: 🔢 Γιατί το 73 θεωρείται ο «καλύτερος» αριθμός του Sheldon Cooper;
## TITLE 12: 🚂 Οι Θαυμαστοί Αριθμοί Demlo – Τα Τετράγωνα των Repunits
## TITLE 15: Το Μηδέν που Δεν Υπήρχε – Γιατί οι Ρωμαϊκοί Αριθμοί δεν Έχουν Μηδέν

## DUP 7 5983553201548215597
KEEP 5983553201548215597 (batch nu2, «🧊 Οι Αριθμοί που Αποκαλύπτουν την Κυβική τους Ρίζα») / DELETE 7 (7964501948711713092).
Reason: same content, the six Dudeney numbers with the same six digit-sum lines and the naming after Dudeney. The nu2 post also gives the formula and the proof that there are no others; #7 has nothing beyond it and wrongly said that Dudeney discovered them. If the owner prefers to keep both, the edits under "## 7" make #7 correct.

## UNVERIFIED
- #16: Greek term for "highly composite number". The text has «υπερβολικά σύνθετος αριθμός» (with the English term beside it). Tried el.wikipedia (rate-limited, 429) and one web search (no Greek source), so no edit proposed. «άκρως σύνθετος» would read better.

## NOTES
- #0, #1, #5, #6, #8, #9, #10, #12: every number, multiple, power sum and pattern line recomputed; correct apart from the edits above. #1: all 16 multiples of 0588235294117647 are cyclic shifts. No edits for #1, #6, #8, #9 (title only for #9: the text says «καλύτερο αριθμό» and "perfect number" means something else).
- #7: Wikipedia uses "Dudeney numbers" for the cubes (1, 512, 4913, ...), OEIS A046459 for the roots (1, 8, 17, ...) as in the post. Both usages exist.
- #11 image: in the diagram the octonion ring is labelled Q instead of O (legend below is right: O – Octonions 8D). Not essential for the text. The Greek term «υπερσύνθετοι» for hypercomplex was left unchanged (used in the title).
- #12 image: English poster; in the first line the root bar extends over the "=" sign (cosmetic).
- #13: the run 00000000 in pi at position 172,330,850 confirmed by OEIS A050279. The zeroth law statement confirmed (Wikipedia: established by Fowler in the 1930s, "long after the first, second, and third laws").
- #14: PDF opened, 362 pages, link alive. The book was also published in print by the AMS in 2022 (author's page).
- #12: 1923 and the Demlo station confirmed by MacTutor (Kaprekar biography), 1938 paper by OEIS A002477.
- #13 and #15 (zero): same subject, different content; keep both. #15 vs nu2 2346048489860960217 (Roman numerals in general): that one covers the numerals in general and only touches zero; keep both. #1 vs #24 (Midy, 2343914248293094908): different subject. #8 vs g77 1938729715940922960 (English teaser on the Pythagorean pattern) and nu3 5830161243155469533 (the general pattern of consecutive squares): shared equation, different subject; keep all.
- #15, #16: visible "EisatoponAI" footer boxes left as they are.

## DESC
- 0: Το άθροισμα των τετραγώνων του 588 και του 2353 δίνει τον αριθμό 5882353, που σχηματίζεται από τα ψηφία τους ενωμένα.
- 1: Η περίοδος του 1/17 έχει 16 ψηφία και, όταν πολλαπλασιάζεται με τους ακέραιους από 1 έως 16, δίνει κυκλικές μεταθέσεις των ίδιων ψηφίων.
- 2: Τρία κλάσματα, τα 19/95, 16/64 και 26/65, όπου η λανθασμένη διαγραφή ενός κοινού ψηφίου δίνει τυχαία το σωστό αποτέλεσμα.
- 3: Η ζωή του Ούγγρου μαθηματικού Paul Erdős, οι αριθμοί Erdős και η περίεργη περίπτωση του μπεϊζμπολίστα Hank Aaron.
- 4: Γιατί το 27/8 υψωμένο στο 9/4 ισούται ακριβώς με το 9/4 υψωμένο στο 27/8: το μυστικό είναι ότι και τα δύο είναι δυνάμεις του 3/2.
- 5: Ένα αριθμητικό μοτίβο με πολλαπλασιασμούς επί 9, όπως 123 × 9 + 4 = 1111, που παράγει αριθμούς αποτελούμενους μόνο από άσσους.
- 6: Οι τετράδες 27, 2, 4, 21 και 28, 1, 9, 18 έχουν ίσα αθροίσματα τετραγώνων, ίσα αθροίσματα τετάρτων δυνάμεων και ίσα γινόμενα.
- 7: Οι έξι θετικοί ακέραιοι 1, 8, 17, 18, 26 και 27 ισούνται με το άθροισμα των ψηφίων του κύβου τους και συνδέονται με τον Henry Dudeney.
- 8: Ο αριθμός 365 γράφεται ως άθροισμα τριών διαδοχικών τετραγώνων, 10² + 11² + 12², αλλά και των δύο επόμενων, 13² + 14².
- 9: Ο αγαπημένος αριθμός του Sheldon Cooper: το 73 είναι ο 21ος πρώτος, το 37 είναι ο 12ος και η δυαδική γραφή του 73 είναι παλίνδρομη.
- 10: Ο αριθμός 2.646.798 ισούται με το άθροισμα των ψηφίων του, όταν καθένα υψωθεί σε δύναμη ίση με τη θέση του στον αριθμό.
- 11: Παρουσίαση μελέτης για τους υπερσύνθετους αριθμούς στην ψηφιακή επεξεργασία σήματος, με έμφαση στους bicomplex αριθμούς και τις εφαρμογές τους.
- 12: Τα τετράγωνα των αριθμών 1, 11, 111 και των επόμενων έως τους εννέα άσσους σχηματίζουν παλίνδρομα, τους αριθμούς Demlo του Kaprekar.
- 13: Το μηδέν στα μαθηματικά, στην ιστορία, στη γλώσσα και στη φυσική: ιδιότητες, προέλευση του συμβόλου και μερικές περίεργες λεπτομέρειες.
- 14: Το δωρεάν βιβλίο Topology of Numbers του Allen Hatcher παρουσιάζει τη θεωρία αριθμών με γεωμετρικά και οπτικά εργαλεία.
- 15: Γιατί οι ρωμαϊκοί αριθμοί δεν είχαν σύμβολο για το μηδέν και πώς η ινδική ιδέα του μηδενός διαδόθηκε στην Ευρώπη.
- 16: Ο αριθμός 12 στην Παλαιά και στην Καινή Διαθήκη και οι μαθηματικές του ιδιότητες: είναι ο μικρότερος αριθμός με έξι διαιρέτες.
