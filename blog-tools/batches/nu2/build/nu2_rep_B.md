## 18 — 153
OLD:
```
Ας τις δούμε μία προς μία — με διορθωμένους και ελεγμένους όλους τους υπολογισμούς.
```
NEW:
```
Ας τις δούμε μία προς μία.
```
Evidence: Editorial/AI residue (refers to a correction the reader never saw).

OLD:
```
Δεν αποδίδουμε, ωστόσο, στο 504 τον λανθασμένο χαρακτηρισμό «ο μικρότερος» αριθμός με ανάλογη ιδιότητα.
```
NEW:
```
Το 504 δεν είναι, πάντως, ο μικρότερος αριθμός με αυτή την ιδιότητα: ισχύει και \(252^2=144\cdot441\).
```
Evidence: Editorial residue replaced by the fact. python: 252^2 = 63504 = 144*441; 504^2 = 254016 = 288*882.

OLD:
```
που είναι μικρότεροι από το \(x\)
```
NEW:
```
που είναι μικρότεροι ή ίσοι με το \(x\)
```
Evidence: Standard definition of pi(x) (primes <= x); https://en.wikipedia.org/wiki/Prime-counting_function. sympy: primepi(153)=36, primepi(15)=6, so the identity is unaffected.

OLD:
```
<strong>Έλεγχος στοιχείων:</strong> Οι αριθμητικές ισότητες επαληθεύτηκαν ανεξάρτητα. Ενδεικτικές πηγές:
```
NEW:
```
<strong>Πηγές:</strong>
```
Evidence: Editorial residue. The three links return HTTP 200.

## 19 — Σταθερά του Brun (same text in 23)
OLD:
```
Σε μία από τις διαλέξεις του αναφέρεται στους δίδυμους πρώτους και
```
NEW:
```
Στο πρώτο του δείπνο με την ηρωίδα της Streisand της μιλά για τους δίδυμους πρώτους και
```
Evidence: Film script (https://www.springfieldspringfield.co.uk/movie_script.php?movie=mirror-has-two-faces-the): "Oh, the twin-prime conjecture. It explores pairs of prime numbers... - A first date like a game show. - I didn't mean to lecture"; later, in class: "I don't understand twin primes... My wife understood it on our first date!". So the explanation comparing pairs is in the restaurant, not in a lecture.

OLD:
```
Γνωρίζουμε πολύ καλά την αριθμητική της τιμή, αλλά δεν γνωρίζουμε αν
```
NEW:
```
Η τιμή \(1.90216\ldots\) είναι εκτίμηση που στηρίζεται σε ευρετικές υποθέσεις για την κατανομή των δίδυμων πρώτων· με αυστηρή απόδειξη γνωρίζουμε μόνο ότι \(1.8405\lt B_2\lt 2.2885\). Επίσης, δεν γνωρίζουμε αν
```
Evidence: https://mathworld.wolfram.com/BrunsConstant.html : "The extrapolated numerical estimates below rely on heuristic assumptions. Their quoted uncertainties are not rigorous error bounds"; "The rigorous unconditional bounds 1.840503<B<2.288490 were proved by Platt and Trudgian (2020)".

## 24 — Αριθμοί Keith
OLD:
```
δεν υπάρχει καμία γνωστή γενική μέθοδος πέρα από εξαντλητική αναζήτηση.
```
NEW:
```
δεν είναι γνωστός κάποιος απλός τύπος και οι μεγάλοι αριθμοί Keith εντοπίζονται με υπολογιστική αναζήτηση.
```
Evidence: https://mathworld.wolfram.com/KeithNumber.html : "Exhaustive search is one technique"; "found in 2004 by D. Lichtblau using integer linear programming".

OLD:
```
Μέχρι σήμερα είναι γνωστοί μόλις περίπου <strong>125</strong> τέτοιοι αριθμοί συνολικά, κάτω από το \(10^{15}\).
```
NEW:
```
Κάτω από το \(10^{15}\) υπάρχουν μόλις <strong>55</strong> τέτοιοι αριθμοί, ενώ ο κατάλογος της OEIS περιλαμβάνει (Δεκέμβριος 2026) 157, με έως και 45 ψηφία.
```
Evidence: b-file https://oeis.org/A007629/b007629.txt : 157 terms, 55 of them with <=15 digits (counted; agrees with MathWorld digit counts 6+2+9+7+10+2+3+2+0+2+4+2+3+3=55). OEIS: "The list of 157 numbers in the b-file is believed to be complete through 45-digit numbers". Own brute force gives the 34 terms below 10^6.

OLD:
```
Το 2006, οι μαθηματικοί Martin Klazar και Florian Luca απέδειξαν αυστηρά
```
NEW:
```
Σε εργασία που δημοσιεύτηκε το 2007, οι μαθηματικοί Martin Klazar και Florian Luca απέδειξαν
```
Evidence: Journal of Integer Sequences, Vol. 10 (2007), Article 07.2.2, https://cs.uwaterloo.ca/journals/JIS/VOL10/Klazar/klazar15.html

OLD:
```
 — είναι δηλαδή, σε αυστηρή μαθηματική έννοια, ακόμη πιο σπάνιοι από τους πρώτους αριθμούς.
```
NEW:
```
. Μηδενική πυκνότητα έχουν βέβαια και οι πρώτοι αριθμοί· στους υπολογισμούς, όμως, οι αριθμοί Keith εμφανίζονται ασύγκριτα πιο σπάνια.
```
Evidence: Density zero does not separate them from the primes, pi(x)/x -> 0. Klazar-Luca Theorem 1.2 only gives #K(x) << x/sqrt(log x), weaker than x/log x, and they add "The above estimate is very weak". So "rarer in a strict sense" is not proved; empirically 55 Keith numbers below 10^15.

## 25 — Παράδοξο του Perron
OLD:
```
Το παράδοξο του Perron: σκάλα θετικών ακεραίων που συνεχίζεται προς το άπειρο και συλλογισμός που, από την υπόθεση ότι υπάρχει μεγαλύτερος θετικός ακέραιος \(N\), οδηγεί στην αντίφαση \(N^2&gt;N\) και στο παράλογο συμπέρασμα \(N=1\).
```
NEW:
```
Το παράδοξο του Perron: σκάλα θετικών ακεραίων προς το άπειρο και ο συλλογισμός που, από την υπόθεση ότι υπάρχει μεγαλύτερος θετικός ακέραιος N, οδηγεί στο παράλογο συμπέρασμα N = 1.
```
Evidence: Raw LaTeX in alt attribute; content checked against the image.

## 26 — Είναι το 1 αριθμός;
OLD:
```
Hero banner με λευκό μαρμάρινο φόντο, μεγάλος έντονος τίτλος IS NUMBER 1 A NUMBER σε βαθύ μπλε, κεντρικό χρυσό στεφάνι δάφνης με μεγάλο μπλε-χρυσό αριθμό 1, κάτω χρυσό κείμενο ancient debate και χρυσός μαίανδρος, έντονα κορεσμένα χρώματα, 16:9.
```
NEW:
```
Μπλε-χρυσός αριθμός 1 μέσα σε χρυσό στεφάνι δάφνης, με τον τίτλο «Is number 1 a number?» και τη φράση «ancient debate».
```
Evidence: AI image-prompt residue in alt ("Hero banner ... 16:9"); checked against the image.

OLD:
```
ρωτούσε ευθέως σε ποια κατηγορία ανήκουν η μονάδα και ο αριθμός — τοποθετώντας τα, εξ ορισμού, σε ξεχωριστές κατηγορίες.
```
NEW:
```
ρωτούσε σε ποια κατηγορία ανήκουν η μονάδα και ο αριθμός — αναφέροντάς τα ως δύο ξεχωριστά πράγματα.
```
Evidence: Republic VII, Jowett (https://classics.mit.edu/Plato/republic.8.vii.html): "And to which class do unity and number belong?" - the classes are things that do / do not provoke thought, so Plato asks about ONE class for both; he only names the two separately (D. E. Smith, History of Mathematics vol. II (https://archive.org/stream/in.ernet.dli.2015.70012/2015.70012.History-Of-Mathematics-Vol2_djvu.txt), pp. 27-29: "the two being thus put into separate categories").

OLD:
```
όπου παρέμεινε αδιαμφισβήτητη για αιώνες. Ακόμη νωρίτερα, τον 7ο αιώνα, ο επίσκοπος Ισίδωρος της Σεβίλλης είχε ήδη διατυπώσει την ίδια αρχή:
```
NEW:
```
όπου κυριάρχησε για αιώνες. Τον 7ο αιώνα ο επίσκοπος Ισίδωρος της Σεβίλλης διατύπωσε την ίδια αρχή:
```
Evidence: 7th century is LATER than Boethius (c. 510). Isidore c. 636: "one is the seed of number but not number" (https://arxiv.org/pdf/1209.2007 p. 3). Not undisputed: Rabbi ben Ezra (c. 1140) "argues that one should be looked upon as a number" (D. E. Smith, History of Mathematics vol. II (https://archive.org/stream/in.ernet.dli.2015.70012/2015.70012.History-Of-Mathematics-Vol2_djvu.txt), pp. 27-29).

OLD:
```
Ο Al-Khwarizmi, ο Fibonacci, ο Sacrobosco — όλοι απέκλειαν
```
NEW:
```
Ο Al-Khwarizmi, ο Ψελλός, ο Sacrobosco — όλοι απέκλειαν
```
Evidence: D. E. Smith, History of Mathematics vol. II (https://archive.org/stream/in.ernet.dli.2015.70012/2015.70012.History-Of-Mathematics-Vol2_djvu.txt), pp. 27-29: "medieval writers in general, such as al-Khowarizmi (c. 825), Psellus (c. 1075) ... excluded unity from the number field"; Sacrobosco (John of Holywood): "Unity is not a number" (https://cs.uwaterloo.ca/journals/JIS/VOL15/Caldwell2/cald6.pdf p. 8). No source found for Fibonacci in this list.

OLD:
```
Ο Άγγλος μαθηματικός <strong>Robert Recorde</strong>, το 1542, έγραφε
```
NEW:
```
Ο Άγγλος συγγραφέας <strong>Humphrey Baker</strong>, το 1568, έγραφε
```
Evidence: The quotation is Baker's: D. E. Smith, History of Mathematics vol. II (https://archive.org/stream/in.ernet.dli.2015.70012/2015.70012.History-Of-Mathematics-Vol2_djvu.txt), pp. 27-29: "the English writer Baker (1568) remarks that 'an vnitie is no number but the beginning and original of number'". First name: see NOTES.

OLD:
```
Η αλλαγή ήρθε από τον Ολλανδό μαθηματικό <strong>Simon Stevin</strong>, στο έργο του <em>De Thiende</em> (1585) — το ίδιο έργο που εισήγαγε στην Ευρώπη τη σύγχρονη δεκαδική γραφή κλασμάτων.
```
NEW:
```
Η αλλαγή ήρθε από τον Φλαμανδό μαθηματικό <strong>Simon Stevin</strong>, στο έργο του <em>L’Arithmétique</em> (1585) — την ίδια χρονιά που το βιβλίο του <em>De Thiende</em> συνέβαλε στη διάδοση των δεκαδικών κλασμάτων στην Ευρώπη.
```
Evidence: The argument "Que l'unité est nombre" stands in L'Arithmétique 1585 (text: https://www.vliz.be/imisdocs/publications/ocrd/213989.pdf). https://en.wikipedia.org/wiki/De_Thiende quoting the Princeton Companion: "The Flemish mathematician ... not the first to use decimal fractions ... De Thiende ... led to their widespread adoption in Europe".

OLD:
```
άρα το 1 δεν είναι ίσο με το 0, άρα είναι αριθμός.
```
NEW:
```
άρα το 1 δεν είναι «μη αριθμός», δηλαδή είναι αριθμός.
```
Evidence: L'Arithmétique: "Si du nombre donné l'on ne soubstraict nul nombre, le nombre donné demeure" (vliz PDF); D. E. Smith, History of Mathematics vol. II (https://archive.org/stream/in.ernet.dli.2015.70012/2015.70012.History-Of-Mathematics-Vol2_djvu.txt), pp. 27-29: "if from 3 we take 1, 3 does not remain; hence 1 is not no number".

OLD:
```
Μέχρι το τέλος του 17ου αιώνα, οι περισσότεροι μαθηματικοί είχαν πλέον αποδεχτεί το 1 ως πλήρη αριθμό. Τα σχολικά εγχειρίδια, όμως, άργησαν να ακολουθήσουν — ακόμη και
```
NEW:
```
Η αποδοχή ήρθε αργά: ακόμη και το 1728 η <em>Cyclopaedia</em> του Chambers σημείωνε ότι οι περισσότεροι συγγραφείς δεν θεωρούσαν τη μονάδα αριθμό. Τα σχολικά εγχειρίδια άργησαν ακόμη περισσότερο — και
```
Evidence: E. Chambers 1728: "'Tis disputed among Mathematicians, whether or no Unity be a Number.—The generality of Authors hold the Negative" (cald6.pdf p. 14), which contradicts "by the end of the 17th c. most accepted". D. E. Smith, History of Mathematics vol. II (https://archive.org/stream/in.ernet.dli.2015.70012/2015.70012.History-Of-Mathematics-Vol2_djvu.txt), pp. 27-29: "The school arithmetics kept the Boethian limitation until the close of the 18th century".

## 27 — Λογιστική των Σουμερίων
OLD:
```
αλλά το <strong>αρχαιότερο λογιστικό φύλλο</strong> της ανθρωπότητας.
```
NEW:
```
αλλά ένα πολύ παλιό <strong>«λογιστικό φύλλο»</strong>.
```
Evidence: Older ones exist: https://en.wikipedia.org/wiki/Proto-cuneiform : c. 3350-3000 BC, "The texts are essentially administrative in nature. They record movements of goods entering or leaving the stores".

OLD:
```
📜 Το παλαιότερο «Excel» του κόσμου
```
NEW:
```
📜 Ένα «Excel» από πηλό
```
Evidence: Same evidence as above.

OLD:
```
Η πινακίδα αυτή είναι ένα από τα πρώτα παραδείγματα <strong>λογιστικής πρακτικής</strong>, που δείχνει
```
NEW:
```
Η πινακίδα αυτή είναι ένα πρώιμο παράδειγμα <strong>λογιστικής πρακτικής</strong>, που δείχνει
```
Evidence: Same evidence: administrative tablets precede 2600 BC by about 700 years.

OLD:
```
ήταν το εργαλείο για να λογοδοτούν οι διοικούντες στους πολίτες.
```
NEW:
```
ήταν το εργαλείο για τον έλεγχο της διαχείρισης των αγαθών.
```
Evidence: Proto-cuneiform article (same URL): tablets recorded goods in the stores of institutions; accountability to "citizens" is an anachronism with no source.

## 28 — 73 και 142857
OLD:
```
Πράσινος σχολικός πίνακας με ξύλινο πλαίσιο, λευκή κιμωλία χειρόγραφη: Math Notes - 73 ⇌ 37 mirror primes, 21st &amp; 12th, binary palindrome 1001001, cyclic number 142857 circle rotations, δεξιά μικρός κυκλικός κύκλος με βέλη 142857 → 285714 → 428571 → 571428 → 714285 → 857142 → 142857, καθαρός όχι φορτωμένος infographic, ποικιλία παλέτας πράσινος πίνακας σε αντίθεση με προηγούμενη έρημο.
```
NEW:
```
Πράσινος σχολικός πίνακας με σημειώσεις: 73 και 37 ως κατοπτρικοί πρώτοι, 21ος και 12ος, δυαδικό παλίνδρομο 1001001 και τα πολλαπλάσια του 142857 σε κύκλο.
```
Evidence: AI image-prompt residue in alt ("καθαρός όχι φορτωμένος infographic ... προηγούμενη έρημο"); the cycle order quoted there also differs from the image.

OLD:
```
Τα πολλαπλάσιά του είναι απλώς περιστροφές των ίδιων ψηφίων:
```
NEW:
```
Τα πολλαπλάσιά του επί 1 έως 6 είναι απλώς περιστροφές των ίδιων ψηφίων:
```
Evidence: Not true for all multiples: 142857*7 = 999999. The six listed products were recomputed and are right.

OLD:
```
Όπως είπε ο Πυθαγόρας: <em>«Οι αριθμοί κυβερνούν το σύμπαν.»</em> Και όπως είπε ο Αϊνστάιν:
```
NEW:
```
Στον Πυθαγόρα αποδίδεται η φράση <em>«Οι αριθμοί κυβερνούν το σύμπαν.»</em> Και όπως έγραψε ο Αϊνστάιν:
```
Evidence: https://en.wikiquote.org/wiki/Pythagoras : "Number rules the universe" is given only "As quoted in The Story of a Number by E. Maor; also in Comic Sections (1993)", no ancient source. Einstein genuine, written in the Noether obituary: "Pure mathematics is, in its way, the poetry of logical ideas" (https://mathshistory.st-andrews.ac.uk/Obituaries/Noether_Emmy_Einstein/).

## 29 — Κιστερκιανά αριθμητικά
OLD:
```
Το σύστημα επινοήθηκε από τον <strong>John of Basingstoke</strong>, Άγγλο αρχιδιάκονο του Leicester και μελετητή των ελληνικών γραμμάτων, κοντά στα σύνορα Γαλλίας-Βελγίου. Αρχικά σχεδιάστηκε μόνο για αριθμούς έως το 99, αλλά επεκτάθηκε γρήγορα ώστε να καλύψει έως το 9.999.
```
NEW:
```
Πρόδρομός του φαίνεται πως ήταν ένα σύστημα για αριθμούς έως το 99, που αποδίδεται στον <strong>John of Basingstoke</strong>, Άγγλο αρχιδιάκονο του Leicester και μελετητή των ελληνικών γραμμάτων. Η επέκταση έως το 9.999 έγινε σε κιστερκιανά μοναστήρια της Αινώ (Hainaut), στα σημερινά σύνορα Γαλλίας-Βελγίου.
```
Evidence: King 1993 quoted in https://www.unicode.org/L2/L2020/20290-cistercian-digits.pdf : "a more useful set of ciphers [than Basingstoke's], originating in Cistercian monasteries in Hainault, had been devised to represent any number up to 9999"; "An apparently ancestral system attributed to John of Basingstoke covered numbers 1 to 99".

OLD:
```
Χρησιμοποιήθηκε σε μοναστήρια σε ολόκληρη την Ευρώπη — από την Πορτογαλία μέχρι την Πολωνία, από την Αγγλία μέχρι την Ιταλία και τη Σουηδία — για
```
NEW:
```
Τα σωζόμενα χειρόγραφα προέρχονται από μια μεγάλη περιοχή της Ευρώπης — από την Αγγλία μέχρι την Ιταλία και από τη Νορμανδία μέχρι τη Σουηδία. Χρησιμοποιήθηκε για
```
Evidence: King, same PDF: "Their provenance spans England to Italy, Normandy to Sweden". No source found for Portugal/Poland.

OLD:
```
<strong>δεν μπορούσε να χρησιμοποιηθεί για αριθμητικές πράξεις</strong>
```
NEW:
```
<strong>δεν χρησιμοποιούνταν για αριθμητικές πράξεις</strong>
```
Evidence: https://en.wikipedia.org/wiki/Cistercian_numerals : "The numbers were not used for arithmetic, fractions or accounting".

OLD:
```
μουσική σημειογραφία, ακόμη και για την αρίθμηση βαρελιών κρασιού και τη μέτρηση της περιεκτικότητάς τους, πρακτική που επέζησε μέχρι και τον 18ο αιώνα.
```
NEW:
```
μουσική σημειογραφία. Έξω από το τάγμα, τους αριθμούς αυτούς τους χρησιμοποιούσαν και οι μετρητές κρασιού στην περιοχή της Μπριζ, τουλάχιστον μέχρι τις αρχές του 18ου αιώνα.
```
Evidence: https://en.wikipedia.org/wiki/Cistercian_numerals : "marginal use continued outside the order ... The numerals were used by wine-gaugers in the Bruges area at least until the early eighteenth century" - not by the monks.

OLD:
```
Σήμερα, προτάσεις κωδικοποίησής του υπάρχουν ακόμη και στο σύστημα Unicode — μια εντυπωσιακή δεύτερη ζωή για μια εφεύρεση 800 ετών.
```
NEW:
```
Σήμερα δεν έχει ενταχθεί στο Unicode, υπάρχουν όμως ειδικές ψηφιακές γραμματοσειρές — μια δεύτερη ζωή για μια εφεύρεση σχεδόν 800 ετών.
```
Evidence: https://www.unicode.org/L2/L2021/21016-script-adhoc-rept.pdf on L2/20-290: "just an informational document ... Notes this document but takes no further action"; https://en.wikipedia.org/wiki/Cistercian_numerals : "Unicode has declined to assign character codes", FRB Cistercian font exists.

## 30 — Διαίρεση με το 99
OLD:
```
Απέραντη έρημος με αμμόλοφους στο βάθος κάτω από γαλάζιο ουρανό, στο πρώτο πλάνο στην άμμο χαραγμένα βαθιά τα ψηφία όπως στην αρχική σου εικόνα: 34/99 = 0.343434... και 78/99 = 0.787878..., ρεαλιστική υφή άμμου με κυματισμούς, σκιές από το χάραγμα, φως ερήμου.
```
NEW:
```
Έρημος με αμμόλοφους και χαραγμένες στην άμμο τις ισότητες 34/99 = 0.343434... και 78/99 = 0.787878...
```
Evidence: AI image-prompt residue in alt ("όπως στην αρχική σου εικόνα"). Image values right: 34/99, 78/99.

OLD:
```
Πάρτε οποιονδήποτε δίψηφιο αριθμό, εκτός του 99, και
```
NEW:
```
Πάρτε οποιονδήποτε θετικό ακέραιο μικρότερο από το 99, γράψτε τον με δύο ψηφία (π.χ. το 7 ως 07) και
```
Evidence: The first example, 7/99 = 0.(07), is not a two-digit number; also typo δίψηφιο. python: n/99 has block n written with 2 digits for n=1..98.

OLD:
```
ακριβώς τον ίδιο δίψηφιο αριθμό:
```
NEW:
```
ακριβώς τα ίδια δύο ψηφία:
```
Evidence: Typo and consistency with the above.

OLD:
```
(τον δίψηφιο αριθμό σας)
```
NEW:
```
(τον αριθμό σας)
```
Evidence: Typo and consistency with the above.

## 31 — Αντεστραμμένα τετράγωνα
OLD:
```
Pop art αφίσα σε έντονο νέον φούξια, τιρκουάζ και κίτρινο, δύο μεγάλα κουτιά με 6501² = 42263001 σε ροζ και 3168² = 10036224 σε κίτρινο, κάτω banner 42263001 MIRRORED AS 10036224, comic στυλ με αστεράκια και halftone τελείες, τελείως διαφορετική παλέτα από τα προηγούμενα χρυσό-μπλε.
```
NEW:
```
Αφίσα pop art με τις ισότητες 6501² = 42263001 και 3168² = 10036224 και την ένδειξη ότι οι δύο αριθμοί είναι αντίστροφοι στη γραφή τους.
```
Evidence: AI image-prompt residue in alt ("τελείως διαφορετική παλέτα από τα προηγούμενα"). python: 6501**2=42263001, 3168**2=10036224, reversal confirmed.

## 32 — 31 αριθμοί
OLD:
```
Κάθε φυσικός αριθμός μεγαλύτερος του 128 μπορεί πάντα να γραφτεί ως άθροισμα διακριτών τετραγώνων.
```
NEW:
```
Κάθε φυσικός αριθμός μεγαλύτερος του 128 μπορεί πάντα να γραφτεί ως άθροισμα διακριτών τετραγώνων. Οι 31 εξαιρέσεις είναι: 2, 3, 6, 7, 8, 11, 12, 15, 18, 19, 22, 23, 24, 27, 28, 31, 32, 33, 43, 44, 47, 48, 60, 67, 72, 76, 92, 96, 108, 112, 128.
```
Evidence: The title announces "the 31 numbers" but they are never listed. Subset-sum computation to 1200 gives exactly these 31, maximum 128; same list in batch ta2 post 5515179999948411809.

## DUP 19 23
KEEP 19 (5257321649782963707) / DELETE 23 (7795418734852214182): text and image are identical (diff shows only the image upload URL differs); 19 is the newer one and carries the extra label «Πρώτοι αριθμοί». If 23 is kept instead, the two edits of 19 apply to it unchanged.

## TITLE 21: 🔢 Πανψηφιακά τετράγωνα: Όλα τα ψηφία, ακριβώς μία φορά

## UNVERIFIED
- 27: the tablet itself (1 sheep, 80 rams, 166 goats, 2600–2400 BC). WebSearch (3 queries: Shuruppak/Girsu/Telloh, Louvre, British Museum, CDLI) found no museum record with these counts; Wikimedia Commons search was refused by rate limit. The closest hit is a Louvre tablet from Telloh, "count of goats and rams, 2360 BC". The arithmetic 60+10+10=80 and 2·60+4·10+6=166 is right.
- 25: the Young quotation matches https://www.futilitycloset.com/2009/10/15/perrons-paradox/ sentence by sentence; that page does not name the book, and I did not see the book, so the title/publisher/section («Perron’s Paradox», W. B. Saunders 1969) are unconfirmed.
- 26: Arnauld's reply is confirmed through Smith (p. 28-29), not in Arnauld's own text. The Recorde 1542 wording was not found in any source.

## NOTES
- 17, 20, 22: every number, identity and example recomputed, no edits. 21: 87 squares confirmed by full search 31623..99999; the ten examples match Futility Closet; only the title has a stray final hyphen.
- 18: all 14 properties recomputed; maximum 13 steps for multiples of 3 below 10000, first at 177, confirmed.
- 19: twin prime conjecture still open per MathWorld (Dec 2026). MathWorld also reports a stronger bound B<2.1594 using GRH "now proved (Sutherland 2026)"; I used only the unconditional 2020 bounds.
- 24: title kept: below 10^15 there are 55 Keith numbers, so "rarer than the primes" holds as an observation, not as a theorem.
- 26: Baker identified as Humphrey Baker (fl. 1562–1587), author of The Wellspring of Sciences: https://en.wikipedia.org/wiki/Humphrey_Baker. The book first appeared in 1562; Smith cites 1568.
- 27: image looks like an AI re-drawing of a tablet; its cuneiform signs do not demonstrably show the labelled counts. Image also says "c. 2600–2400 BCE". Not wrong data, but not a photograph of an identified object.
- 28: the text is right, but the small circle in the image runs 142857→285714→428571→857142→714285→571428, which is neither the order of the multiples nor successive one-place rotations. Cosmetic.
- 28 / 35 / nu1 2676980219108750872: all treat 142857. 28 is half about 73, so keep; the coordinator should compare 35 with the nu1 post.
- 32 / ta2 5515179999948411809: the ta2 post already contains the 31 exceptions with the full list and more explanation. 32 is a short subset of it; I kept it and added the list, but deleting it is defensible.
- 17, 18, 20 contain MathJax <script> blocks; the earlier build scripts (buildmd*.py) strip these. buildlight.py has no such rule, so check which one is used.

## DESC
- 17: Οι αριθμοί 819 και 1221 εμφανίζονται ο ένας στη δεκαδική περίοδο του αντιστρόφου του άλλου, επειδή 819·1221 = 999999.
- 18: Δεκατέσσερις ιδιότητες του 153: κύβοι ψηφίων, παραγοντικά, τριγωνικοί και εξαγωνικοί αριθμοί, διαιρέτες και η περίοδος του 1/153.
- 19: Τι είναι η σταθερά του Brun, γιατί συγκλίνει το άθροισμα των δίδυμων πρώτων και πώς συνδέεται με μια ταινία της Barbra Streisand.
- 20: Κριτήριο διαιρετότητας, δεκαδικές περίοδοι, γρήγορος πολλαπλασιασμός και τρίγωνο του Pascal: όσα προκύπτουν από τη σχέση του 11 με το 10.
- 21: Δέκα τετράγωνα που περιέχουν όλα τα ψηφία από το 0 έως το 9 ακριβώς μία φορά και ο έλεγχος που δείχνει ότι υπάρχουν συνολικά 87.
- 22: Οι αριθμοί Dudeney ισούνται με τον κύβο του αθροίσματος των ψηφίων τους· είναι ακριβώς έξι και εδώ εξηγείται το γιατί.
- 23: Η σταθερά του Brun, η σύγκλιση του αθροίσματος των δίδυμων πρώτων και η εμφάνισή τους σε ταινία της Barbra Streisand.
- 24: Ο 197 εμφανίζεται ξανά σε μια ακολουθία που ξεκινά από τα ψηφία του: τι είναι οι αριθμοί Keith και πόσο σπάνιοι είναι.
- 25: Μια «απόδειξη» ότι ο μεγαλύτερος θετικός ακέραιος είναι το 1 δείχνει γιατί πρέπει πρώτα να εξασφαλίζουμε την ύπαρξη μιας λύσης.
- 26: Από τον Ευκλείδη και τον Βοήθιο ως τον Simon Stevin: η μακρόχρονη διαφωνία για το αν η μονάδα είναι αριθμός.
- 27: Μια σουμεριακή πήλινη πινακίδα με πρόβατα, κριάρια και κατσίκες δείχνει πώς καταγράφονταν οι ποσότητες στο εξηνταδικό σύστημα.
- 28: Η συμμετρία του 73 με το 37, το δυαδικό παλίνδρομο 1001001 και οι κυκλικές περιστροφές των ψηφίων του 142857.
- 29: Πώς οι Κιστερκιανοί μοναχοί έγραφαν κάθε αριθμό από το 1 έως το 9.999 με ένα μόνο σύμβολο και πού χρησιμοποιούσαν το σύστημα.
- 30: Γιατί η διαίρεση ενός αριθμού με το 99 επαναλαμβάνει τα δύο ψηφία του επ’ άπειρον: η εξήγηση με μια γεωμετρική σειρά.
- 31: Το 42.263.001 είναι το τετράγωνο του 6.501 και, αν διαβαστεί ανάποδα, δίνει το 10.036.224, που είναι το τετράγωνο του 3.168.
- 32: Ακριβώς 31 φυσικοί αριθμοί δεν γράφονται ως άθροισμα διαφορετικών τετραγώνων και ο μεγαλύτερος από αυτούς είναι το 128.
