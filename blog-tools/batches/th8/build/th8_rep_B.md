# th8 group B: posts 20–34 (without the deleted 26)

## 20 — Gödel, μη πληρότητα
OLD:
```
Gödel’s work in mathematical logic was totally next-level. On top of proving stuff, Gödel also liked to prove whether or not it was possible to prove stuff. His 
```
NEW:
```
Ο Kurt Gödel απέδειξε μερικά από τα σημαντικότερα αποτελέσματα της μαθηματικής λογικής. Εκτός από το να αποδεικνύει προτάσεις, εξέταζε και αν μια πρόταση μπορεί να αποδειχθεί. Τα 
```
Evidence: Translation of the English text (Popular Mechanics) into Greek, without the slang.

OLD:
```
>Incompleteness Theorems</a> are often misunderstood, so here’s a perfect chance to clarify them.
```
NEW:
```
>θεωρήματα μη πληρότητας</a> που δημοσίευσε το 1931 συχνά παρερμηνεύονται.
```
Evidence: Wikipedia raw «Gödel's incompleteness theorems»: «These results, published by Kurt Gödel in 1931».

OLD:
```
alt="These Are the 10 Hardest Math Problems Ever Solved: Gödel’s Incompleteness Theorems [6]"
```
NEW:
```
alt="Σελίδα αγγλικού βιβλίου λογικής με το θεώρημα μη πληρότητας του Gödel (1931)"
```
Evidence: Image th8i/20_00.jpg viewed: «GÖDEL INCOMPLETENESS THEOREM (1931)».

OLD:
```
Gödel’s First Incompleteness Theorem says that, in any proof language, there are always unprovable statements. There’s always something that’s true, that you can’t prove true. It’s possible to understand a (non-mathematically rigorous) version of Gödel’s argument, with some careful thinking. So buckle up, here it is: Consider the statement, “This statement cannot be proven true.”
```
NEW:
```
<b>Πρώτο θεώρημα.</b> Έστω ένα συνεπές σύστημα αξιωμάτων που περιέχει τη στοιχειώδη αριθμητική και του οποίου τα αξιώματα μπορεί να τα απαριθμήσει ένας αλγόριθμος. Τότε υπάρχουν αληθείς προτάσεις για τους φυσικούς αριθμούς που δεν αποδεικνύονται μέσα στο σύστημα. Η ιδέα της απόδειξης, χωρίς αυστηρότητα, φαίνεται στην πρόταση: «Αυτή η πρόταση δεν μπορεί να αποδειχθεί».
```
Evidence: The English claim «in any proof language, there are always unprovable statements» is false without hypotheses. Wikipedia raw: «no consistent system of axioms whose theorems can be listed by an effective procedure … is capable of proving all truths about the arithmetic of natural numbers»; «true arithmetic … is consistent and complete … does not have a recursively enumerable set of axioms».

OLD:
```
Think through every case to see why this is an example of a true, but unprovable statement. If it’s false, then what it says is false, so then it can be proven true, which is contradictory, so this case is impossible. On the other extreme, if it did have a proof, then that proof would prove it true … making it true that it has no proof, which is contradictory, killing this case. So we’re logically left with the case that the statement is true, but has no proof. Yeah, our heads are spinning, too.
```
NEW:
```
Δεχόμαστε ότι το σύστημα αποδεικνύει μόνο αληθείς προτάσεις. Αν η πρόταση ήταν ψευδής, τότε θα μπορούσε να αποδειχθεί, άρα θα ήταν αληθής: άτοπο. Αν πάλι είχε απόδειξη, θα ήταν αληθής, δηλαδή δεν θα είχε απόδειξη: επίσης άτοπο. Μένει μόνο μία περίπτωση: η πρόταση είναι αληθής, αλλά δεν αποδεικνύεται.
```
Evidence: Same argument in Greek; the tacit assumption (provable implies true) is now stated, because both cases use it.

OLD:
```
But follow that nearly-but-not-quite-paradoxical trick, and you’ve illustrated that Gödel’s First Incompleteness Theorem holds.
```
NEW:
```
Ο Gödel έκανε το επιχείρημα αυστηρό: κατασκεύασε μια πρόταση της αριθμητικής που δηλώνει για τον εαυτό της ότι δεν αποδεικνύεται στο συγκεκριμένο σύστημα.
```
Evidence: The informal trick does not itself prove the theorem; Gödel sentence as in th5 post 2764585366110229704 and Wikipedia.

OLD:
```
Gödel’s Second Incompleteness Theorem is similarly weird. It says that mathematical “formal systems” can’t prove themselves consistent. A consistent system is one that won’t give you any logical contradictions.
```
NEW:
```
<b>Δεύτερο θεώρημα.</b> Κανένα τέτοιο σύστημα δεν μπορεί να αποδείξει τη δική του συνέπεια. Συνεπές λέγεται ένα σύστημα από το οποίο δεν προκύπτει καμία αντίφαση.
```
Evidence: Wikipedia raw: «The second incompleteness theorem, an extension of the first, shows that no such system can demonstrate its own consistency».

OLD:
```
Here’s how you can think of that. Imagine Amanda and Bob each have a set of mathematical axioms—baseline math rules—in mind. If Amanda can use her axioms to prove that Bob’s axiom system is free of contradictions, then it’s impossible for Bob to use his axioms to prove Amanda’s system doesn’t yield contradictions.
```
NEW:
```
Μια συνέπειά του: η Αμάντα και ο Μπομπ έχουν ο καθένας από ένα τέτοιο συνεπές σύστημα αξιωμάτων. Αν η Αμάντα μπορεί να αποδείξει με τα δικά της αξιώματα ότι το σύστημα του Μπομπ δεν οδηγεί σε αντιφάσεις, τότε ο Μπομπ δεν μπορεί να αποδείξει με τα δικά του το ίδιο για το σύστημα της Αμάντα.
```
Evidence: Checked by argument: if A proves Con(B) and B proves Con(A), then A proves «B proves Con(A)»; if A were inconsistent, B would prove that too (Σ1 statement), so B would be inconsistent; hence A proves Con(A), against the second theorem. The word «συνεπές» is needed.

OLD:
```
So when mathematicians debate the best choices for the essential axioms of mathematics (it’s much more common than you might imagine) it’s crucial to be aware of this phenomenon.
```
NEW:
```
Όποιος συζητά ποια αξιώματα πρέπει να βρίσκονται στη βάση των μαθηματικών χρειάζεται να έχει υπόψη του αυτόν τον περιορισμό.
```
Evidence: Translation.


## 21 — Πρώτοι 4n+1
OLD:
```
Πηγή:&nbsp;
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Κάθε πρώτος αριθμός της μορφής \(4n+1\) γράφεται ως άθροισμα δύο τετραγώνων φυσικών αριθμών.</div><div style="text-align: justify;">Ο πίνακας της εικόνας δίνει τους επτά μικρότερους τέτοιους πρώτους:\[\begin{aligned}5&=1^2+2^2, & 13&=2^2+3^2,\\17&=1^2+4^2, & 29&=2^2+5^2,\\37&=1^2+6^2, & 41&=4^2+5^2,\\53&=2^2+7^2. & &\end{aligned}\]Για καθέναν από αυτούς δεν υπάρχει άλλη τέτοια γραφή, αν δεν μετράμε τη σειρά των προσθετέων.</div><div style="text-align: justify;">Οι πρώτοι της μορφής \(4n+3\), όπως οι 3, 7, 11 και 19, δεν γράφονται έτσι: το τετράγωνο ενός ακεραίου αφήνει υπόλοιπο 0 ή 1 όταν διαιρείται με το 4, άρα το άθροισμα δύο τετραγώνων δεν αφήνει ποτέ υπόλοιπο 3.</div><div style="text-align: justify;">Η παρατήρηση υπάρχει ήδη στον Albert Girard (1625). Ο Fermat τη διατύπωσε το 1640. Την πρώτη απόδειξη βρήκε ο Euler, με τη μέθοδο της άπειρης καθόδου: την ανακοίνωσε στον Goldbach με επιστολές του 1747 και του 1749 και τη δημοσίευσε λίγα χρόνια αργότερα.</div>Πηγή:&nbsp;
```
Evidence: Wikipedia raw «Fermat's theorem on sums of two squares»: «Albert Girard was the first to make the observation … published in 1625»; «The first proof was found by Euler … based on infinite descent. He announced it in two letters to Goldbach, on May 6, 1747 and on April 12, 1749; he published the detailed proof in two articles (between 1752 and 1755)». 1640: letter to Mersenne of 25 December 1640 (same date in ta1 post 6319913865511147384) and the picture. Computed: the primes = 1 mod 4 up to 53 are exactly 5,13,17,29,37,41,53, each with exactly one representation; 3,7,11,19,23,31,43,47,59 have none.

OLD:
```
alt="Tο θεώρημα $4n+1$. Μια όμορφη πρόταση που αποδείχθηκε από τον Euler το $1749$"
```
NEW:
```
alt="Πίνακας με τους πρώτους αριθμούς 5, 13, 17, 29, 37, 41, 53 γραμμένους ως άθροισμα δύο τετραγώνων"
```
Evidence: Raw $…$ and a Latin T in the alt text; image viewed.


## 22 — Αμπού αλ-Ουάφα
OLD:
```
Abu'l Wafa Al-Buzjani' s Theorem"/></a></div>
```
NEW:
```
Το ημίτονο αθροίσματος και διαφοράς κατά τον Αμπού αλ-Ουάφα, με παράδειγμα το ημ15°"/></a></div><div style="text-align: justify;">Ο Αμπού αλ-Ουάφα αλ-Μπουζτζανί (Abu al-Wafa al-Buzjani, 940–998) ήταν Πέρσης μαθηματικός και αστρονόμος που έζησε στη Βαγδάτη. Γνώριζε τον τύπο για το ημίτονο αθροίσματος και διαφοράς και τον χρησιμοποίησε για να φτιάξει ακριβέστερους πίνακες ημιτόνων.</div><div style="text-align: justify;">Η εικόνα δίνει τον τύπο σε μορφή που περιέχει μόνο ημίτονα. Για οξείες γωνίες \(a,b\):\[\begin{aligned}\sin(a\pm b)&=\sqrt{\sin^2a-\sin^2a\,\sin^2b}\\&\quad\pm\sqrt{\sin^2b-\sin^2a\,\sin^2b}.\end{aligned}\]</div><div style="text-align: justify;">Είναι ο γνωστός τύπος \(\sin(a\pm b)=\sin a\cos b\pm\cos a\sin b\), αφού\[\sin^2a-\sin^2a\,\sin^2b=\sin^2a\,\cos^2b\]και όμοια για τη δεύτερη ρίζα. Οι γωνίες πρέπει να έχουν μη αρνητικό ημίτονο και συνημίτονο, αλλιώς τα πρόσημα των ριζών μπορεί να είναι λάθος.</div><div style="text-align: justify;"><b>Παράδειγμα.</b> Με \(a=45^\circ\) και \(b=30^\circ\):\[\begin{aligned}\sin15^\circ&=\sqrt{\tfrac12-\tfrac12\cdot\tfrac14}-\sqrt{\tfrac14-\tfrac12\cdot\tfrac14}\\&=\frac{\sqrt6}{4}-\frac{\sqrt2}{4}\approx0{,}2588.\end{aligned}\]</div>
```
Evidence: Wikipedia raw «Abu al-Wafa' al-Buzjani»: «Persian mathematician and astronomer (940–998)», «in 959, he moved to Baghdad and remained there until his death in 998», «The trigonometric identities he introduced were: sin(a±b)=sin(a)cos(b)±cos(a)sin(b)». MacTutor (Strick, abul-wafa.pdf): «He succeeded in doing this with the help of the addition theorem for sines and the half-angle theorem». Computed: sqrt6/4-sqrt2/4-sin(pi/12)=0, value 0.25881905; 20000 random acute pairs: greatest difference 6e-12; for a=120°, b=30° the formula gives 1.0 instead of 0.5, so the restriction is necessary.


## 23 — Άπειρος πίθηκος
OLD:
```
alt="Infnite Monkey Theorem"/></div>
```
NEW:
```
alt="Κάρτα της Διεθνούς Μαθηματικής Ολυμπιάδας 2016 (Χονγκ Κονγκ) με το θεώρημα του άπειρου πιθήκου στα αγγλικά"/></div><div style="text-align: justify;"><b>Θεώρημα.</b> Ένας πίθηκος που πατά τυχαία τα πλήκτρα μιας γραφομηχανής επ’ άπειρον θα γράψει σχεδόν βέβαια, δηλαδή με πιθανότητα 1, οποιοδήποτε δεδομένο κείμενο πεπερασμένου μήκους.</div><div style="text-align: justify;">Υποθέτουμε ότι τα πατήματα είναι ανεξάρτητα και ότι κάθε πλήκτρο έχει την ίδια πιθανότητα. Έστω ότι η γραφομηχανή έχει 50 πλήκτρα και περιμένουμε τη λέξη banana. Η πιθανότητα να γραφτεί σε μια εξάδα πατημάτων είναι\[\frac1{50^6}=\frac1{15\,625\,000\,000}.\]</div><div style="text-align: justify;">Η πιθανότητα να μη γραφτεί σε καμία από τις \(n\) πρώτες διαδοχικές εξάδες είναι\[\left(1-\frac1{50^6}\right)^n,\]και τείνει στο 0 όταν \(n\to\infty\). Το ίδιο επιχείρημα ισχύει για κάθε πεπερασμένο κείμενο.</div><div style="text-align: justify;">Στην πράξη ο χρόνος είναι τεράστιος. Με μία εξάδα το δευτερόλεπτο, η αναμενόμενη αναμονή μόνο για τη λέξη banana, αν ελέγχουμε χωριστές εξάδες, είναι περίπου 495 χρόνια.</div><div style="text-align: justify;">Η κάρτα είναι από τη σειρά «IMO Idea» (αριθμός 155) της Διεθνούς Μαθηματικής Ολυμπιάδας 2016 στο Χονγκ Κονγκ και εύχεται καλή χρονιά για το έτος του Πιθήκου.</div>
```
Evidence: Wikipedia raw «Infinite monkey theorem»: «a monkey hitting keys independently and at random on a typewriter keyboard for an infinite amount of time will almost surely type any given text»; the word banana with 50 keys and (1-(1/50)^6)^n are there. Computed: 50**6=15625000000; 15625000000/(365.25*86400)=495.126 years. Picture: «57th IMO Hong Kong 2016», «IMO Idea #155 – Infinte Monkey Theorem», «Happy New Year of the Monkey!».


## 25 — Οντολογική απόδειξη Gödel
OLD:
```
Ευρωπαίοι μαθηματικοί απέδειξαν έπειτα από 40 χρόνια τη θεωρία περί της ύπαρξης του Θεού του Γκέντελ με τη βοήθεια ηλεκτρονικού υπολογιστή.
```
NEW:
```
Δύο ερευνητές έλεγξαν με ηλεκτρονικό υπολογιστή, περίπου 40 χρόνια αργότερα, την οντολογική απόδειξη του Γκέντελ για την ύπαρξη του Θεού.
```
Evidence: They did not prove a «theory» of God's existence but verified the derivation. Wikipedia raw «Gödel's ontological proof»: «In 2014, they computationally verified Gödel's proof»; news in Der Spiegel 23 October 2013: «they have shown that Gödel's proof was correct -- at least on a mathematical level». Gödel showed the proof in 1970; 2013−1970=43.

OLD:
```
Ξαφνικά πριν από λίγους μήνες εμφανίστηκε η είδηση ότι δύο ευρωπαίοι μαθηματικοί, χρησιμοποιώντας
```
NEW:
```
Τον Οκτώβριο του 2013 εμφανίστηκε η είδηση ότι δύο ερευνητές, χρησιμοποιώντας
```
Evidence: «a few months ago» is out of date; Der Spiegel article dated 23 October 2013 (Wikipedia raw «Gödel's ontological proof»: reference list).

OLD:
```
Λίγο πριν από τον θάνατό του ο μεγάλος αυστριακός μαθηματικός Κουρτ Γκέντελ (Kurt Gödel) δημοσιοποίησε μια μαθηματική απόδειξη για την ύπαρξη του Θεού την οποία επεξεργαζόταν επί 30 χρόνια.
```
NEW:
```
Το 1970 ο μεγάλος αυστριακός μαθηματικός Κουρτ Γκέντελ (Kurt Gödel) έδειξε σε συναδέλφους του μια μαθηματική απόδειξη για την ύπαρξη του Θεού, της οποίας η πρώτη μορφή χρονολογείται γύρω στο 1941. Ο ίδιος δεν τη δημοσίευσε ποτέ· τυπώθηκε το 1987, εννέα χρόνια μετά τον θάνατό του.
```
Evidence: Wikipedia raw «Gödel's ontological proof»: «The first version … is dated "around 1941" … In February [1970], he allowed Dana Scott to copy out a version of the proof, which circulated privately … Gödel would not publish … Gödel died January 14, 1978 … finally published, together with Scott's version, in 1987».

OLD:
```
σημαίνει όυι ξεκινάμε
```
NEW:
```
σημαίνει ότι ξεκινάμε
```
Evidence: Typo.

OLD:
```
Το δεύτερο όμως αποτέλεσε αντικείμενο έρευνας για πάνω από 40 χρόνια επειδή έπρεπε
```
NEW:
```
Το δεύτερο όμως έμεινε για δεκαετίες ανοιχτό ζήτημα, επειδή έπρεπε
```
Evidence: «Research for more than 40 years» is not supported: the proof was only published in 1987 (Wikipedia raw «Gödel's ontological proof»: ).

OLD:
```
Το κατόρθωμα των δύο ευρωπαίων μαθηματικών, του Γερμανού Κρίστοφ Μπεντζμίλερ (Christoph Benzmüller) και του Αυστριακού Μπρούνο Βολτσενλόγκελ Παλέο (Bruno Woltzenlogel Paleo), ήταν
```
NEW:
```
Το κατόρθωμα των δύο ερευνητών, του Κρίστοφ Μπεντζμίλερ (Christoph Benzmüller) από το Ελεύθερο Πανεπιστήμιο του Βερολίνου και του Μπρούνο Βολτσενλόγκελ Παλέο (Bruno Woltzenlogel Paleo) από το Πολυτεχνείο της Βιέννης, ήταν
```
Evidence: Der Spiegel: «Christoph Benzmüller of Berlin's Free University and his colleague, Bruno Woltzenlogel Paleo of the Technical University in Vienna». The nationality «Austrian» of the second was not found in any source.

OLD:
```
του με μαθηματικά σύμβολα. Στη συνέχεια
```
NEW:
```
του σε τυπική γλώσσα, κατάλληλη για υπολογιστή. Στη συνέχεια
```
Evidence: Gödel's own proof is already written in symbols; Wikipedia raw «Gödel's ontological proof»: «formalized Gödel's proof to a level that is suitable for automated theorem proving».

OLD:
```
και αφετέρου να επιβεβαιώσουν την απόδειξη του θεωρήματος.</div>
```
NEW:
```
και αφετέρου να επιβεβαιώσουν την απόδειξη του θεωρήματος.</div><div style="text-align: justify;">Αυτά αφορούν την εκδοχή των αξιωμάτων που διαμόρφωσε ο Ντέινα Σκοτ (Dana Scott) από το κείμενο του Γκέντελ. Το 2016 οι ίδιοι ερευνητές έδειξαν, πάλι με υπολογιστή, ότι η αρχική εκδοχή του 1970 είναι ασυνεπής. Επιπλέον, από τα αξιώματα του Σκοτ προκύπτει ότι κάθε αληθής πρόταση είναι αναγκαία αληθής, συμπέρασμα που πολλοί φιλόσοφοι θεωρούν απαράδεκτο. Ο έλεγχος δείχνει λοιπόν ότι το συμπέρασμα έπεται από τα αξιώματα, όχι ότι τα αξιώματα αληθεύουν.</div>
```
Evidence: Wikipedia raw «Gödel's ontological proof»: «They also proved that this version's axioms are consistent, but imply modal collapse»; «In 2016, they gave an automated proof that the original version … is inconsistent»; modal collapse: «every statement that is true is necessarily true»; «even if the axioms cannot be shown to be false, that does not mean that they are true». Paper: Benzmüller & Woltzenlogel Paleo, IJCAI 2016, pp. 936–942.

OLD:
```
6. Αρα ο Θεός
```
NEW:
```
6. Άρα ο Θεός
```
Evidence: Missing accent.

OLD:
```
Εκεί χρησιμοποίησε την έννοια της αλήθειας μιας πρότασης, η οποία επεκτείνει την αριστοτελική λογική που δέχεται ότι μια πρόταση είναι είτε αληθής είτε ψευδής.
```
NEW:
```
Εκεί χρησιμοποίησε την τροπική λογική, η οποία επεκτείνει την κλασική λογική με τις έννοιες «είναι αναγκαίο» και «είναι δυνατό»: μια πρόταση δεν είναι μόνο αληθής ή ψευδής, αλλά μπορεί να είναι και αναγκαία ή απλώς δυνατή.
```
Evidence: «The notion of truth» does not extend classical logic; Wikipedia raw «Gödel's ontological proof»: «a few other axioms from modal logic were tacitly used in the proof», the proof uses necessity and possibility; Der Spiegel: «by way of higher modal logic».

OLD:
```
η οποία βασίζεται σε αξιώματα όπως το γνωστό «1+1=2», υπάρχουν προτάσεις
```
NEW:
```
η οποία βασίζεται σε λίγα αξιώματα από τα οποία προκύπτουν σχέσεις όπως η γνωστή «1+1=2», υπάρχουν προτάσεις
```
Evidence: 1+1=2 is not an axiom of (Peano) arithmetic; it is derived: 1+1 = S(0)+S(0) = S(S(0)+0) = S(S(0)) = 2.

OLD:
```
Παράλληλα όμως υπήρξε ο λόγος που του προσφέρθηκε το 1940 μια θέση στο Ινστιτούτο Προχωρημένων Σπουδών του Πρίνστον, όπου και παρέμεινε ως καθηγητής ως τον θάνατό του το 1978.
```
NEW:
```
Παράλληλα όμως έκανε τον Γκέντελ διάσημο. Από το 1940 έζησε στο Πρίνστον και εργάστηκε στο Ινστιτούτο Προχωρημένων Σπουδών, όπου έγινε μόνιμο μέλος το 1946 και καθηγητής το 1953. Πέθανε το 1978.
```
Evidence: Wikipedia raw «Kurt Gödel»: «sailed from Japan to San Francisco (which they reached on March 4, 1940), then traveled to Princeton»; «became a permanent member of the Institute for Advanced Study at Princeton in 1946. He became a full professor at the Institute in 1953 and an emeritus professor in 1976».

OLD:
```
του απονεμήθηκε το 1951 από τον ίδιο
```
NEW:
```
του απονεμήθηκε το 1951, μαζί με τον φυσικό Τζούλιαν Σβίνγκερ (Julian Schwinger), από τον ίδιο
```
Evidence: Wikipedia raw «Kurt Gödel»: «Gödel was awarded (with Julian Schwinger) the first Albert Einstein Award in 1951».

OLD:
```
Σιγά-σιγά άρχισε να πιστεύει ότι τον δηλητηριάζουν και κατέληξε να αρνείται να φάει το φαγητό του.
```
NEW:
```
Σιγά-σιγά άρχισε να πιστεύει ότι θέλουν να τον δηλητηριάσουν και έτρωγε μόνο ό,τι μαγείρευε η γυναίκα του, η Αντέλ. Όταν εκείνη νοσηλεύτηκε στα τέλη του 1977, αρνήθηκε να φάει.
```
Evidence: Wikipedia raw «Kurt Gödel»: «developed an obsessive fear of being poisoned, and ate only food prepared by his wife, Adele. Following Adele's admission to hospital after suffering a stroke in late 1977, Gödel refused to eat in her absence». The ulcer and strict diet: MacTutor «After severe bleeding from a duodenal ulcer ... he kept to an extremely strict diet».

OLD:
```
από τον θεμελιωτή της Μαθηματικής Λογικής
```
NEW:
```
από έναν από τους θεμελιωτές της σύγχρονης Μαθηματικής Λογικής
```
Evidence: Overstated: Frege, Russell, Hilbert preceded him (the text itself speaks of the 1920s programme).

OLD:
```
Ο Γκέντελ, πέρα από κάθε λογική, διάλεξε ενσυνείδητα την πρώτη επιλογή – και πέθανε από ασιτία.
```
NEW:
```
Ο Γκέντελ, κυριευμένος από τον φόβο του, δεν έτρωγε – και πέθανε από ασιτία.
```
Evidence: Wikipedia raw «Kurt Gödel»: he died of «malnutrition and inanition caused by personality disturbance»; a «conscious» choice is not supported.

OLD:
```
alt="Το θεώρημα του Θεού"
```
NEW:
```
alt="Τα χέρια του Θεού και του Αδάμ του Μιχαήλ Αγγέλου με μαθηματικά σύμβολα και αστραπές στο φόντο"
```
Evidence: Image th8i/25_00.jpg viewed.


## 27 — Pick (δύο πολύγωνα)
OLD:
```
alt="Pick' s Theorem"/></a></div>
```
NEW:
```
alt="Δύο πολύγωνα σε πλέγμα με σημειωμένα τα εσωτερικά και τα συνοριακά σημεία, και φωτογραφία του Georg Pick"/></a></div><div style="text-align: justify;"><b>Θεώρημα του Pick (1899).</b> Έστω απλό πολύγωνο (χωρίς τρύπες και χωρίς πλευρές που τέμνονται) με όλες τις κορυφές του σε σημεία ενός τετραγωνικού πλέγματος. Αν \(I\) είναι το πλήθος των σημείων του πλέγματος στο εσωτερικό του και \(B\) το πλήθος των σημείων πάνω στο σύνορό του, τότε το εμβαδόν του είναι\[E=I+\frac B2-1.\]</div><div style="text-align: justify;">Στην εικόνα τα εσωτερικά σημεία είναι κόκκινα και τα συνοριακά μπλε.</div><div style="text-align: justify;"><b>Αριστερά</b>, το τετράπλευρο έχει \(I=7\) και \(B=8\), άρα \(E=7+\frac82-1=10\).</div><div style="text-align: justify;"><b>Δεξιά</b>, το τρίγωνο έχει \(I=13\) και \(B=6\), άρα \(E=13+\frac62-1=15\).</div><div style="text-align: justify;">Έλεγχος για το τρίγωνο με συντεταγμένες: αν βάλουμε την αρχή των αξόνων στην αριστερή κορυφή, οι άλλες δύο είναι οι \((3,-4)\) και \((6,2)\). Τότε\[E=\frac12\,|3\cdot2-6\cdot(-4)|=\frac{30}2=15.\]</div>
```
Evidence: Wikipedia raw «Pick's theorem»: «formula for the area of a simple polygon with integer vertex coordinates … first described by Georg Alexander Pick in 1899»; A=i+b/2-1. Coordinates read off the picture; computed (shoelace, gcd): quadrilateral (0,0),(1,-3),(4,0),(4,2): area 10, B=8, I=7; triangle (0,0),(3,-4),(6,2): area 15, B=6, I=13.


## 28 — Τύπος του Faulhaber
OLD:
```
alt="THEOREM OF THE DAY: Faulhaber’s Formula"
```
NEW:
```
alt="Το τρίγωνο του Pascal με τους αριθμούς Bernoulli B₀ έως B₆ και ο τύπος για το άθροισμα των έκτων δυνάμεων"
```
Evidence: Image th8i/28_00.jpg viewed.

OLD:
```
Click on the image.</div>
```
NEW:
```
<b>Θεώρημα.</b> Για κάθε φυσικό \(r\ge1\), το άθροισμα των \(r\)-οστών δυνάμεων των \(n\) πρώτων θετικών ακεραίων είναι\[\begin{aligned}&1^r+2^r+\cdots+n^r\\&=\frac1{r+1}\sum_{k=0}^{r}(-1)^k\binom{r+1}{k}B_k\,n^{r-k+1}.\end{aligned}\]</div><div style="text-align: justify;">Οι \(B_k\) είναι οι αριθμοί Bernoulli. Ξεκινούν από \(B_0=1\), και ο καθένας προκύπτει από τους προηγούμενους με τη σχέση\[\sum_{i=0}^{r}\binom{r+1}{i}B_i=0,\quad r\ge1.\]Έτσι \(B_1=-\frac12\), \(B_2=\frac16\), \(B_4=-\frac1{30}\), \(B_6=\frac1{42}\), ενώ \(B_3=B_5=0\).</div><div style="text-align: justify;">Η εικόνα δείχνει το παράδειγμα \(r=6\). Οι συντελεστές 1, 7, 21, 35, 35, 21, 7 είναι από το τρίγωνο του Pascal, με εναλλασσόμενα πρόσημα:\[\begin{aligned}&1^6+2^6+\cdots+n^6\\&=\tfrac1{42}\left(6n^7+21n^6+21n^5-7n^3+n\right)\\&=\tfrac1{42}\,n(n+1)(2n+1)\\&\quad\cdot(3n^4+6n^3-3n+1).\end{aligned}\]Για \(n=3\) βγαίνει \(1+64+729=794\).</div><div style="text-align: justify;">Ο Johann Faulhaber δημοσίευσε το 1631 συστηματικό κατάλογο τέτοιων πολυωνύμων. Τον γενικό τύπο με τους αριθμούς \(B_k\) βρήκαν ο Jacob Bernoulli (1713) και, ανεξάρτητα, ο Takakazu Seki (1712).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/Faulhaber/TotDFaulhaber.pdf: «The sum of the r-th powers of the first n positive integers is given by 1/(r+1) Σ_{k=0}^{r} (−1)^k C(r+1,k) B_k n^{r−k+1}»; «B0 = 1, B1 = −1/2 … B6 = 1/42»; «Johann Faulhaber was the first, in 1631, to publish a systematic list …»; «due to Jacob Bernoulli (1713) and … Takakazu Seki (1712)». sympy: B=[1,-1/2,1/6,0,-1/30,0,1/42]; formula minus direct sum = 0 for r=1..7; the sixth-power sum factors as n(n+1)(2n+1)(3n^4+6n^3-3n+1)/42; n=3 gives 794.


## 30 — Fermat 1993 (βίντεο)
OLD:
```
Fermat's Last Theorem July 28, 1993, Robert Osserman, Lenore Blum, Karl Rubin, Ken Ribet, John Conway, and Lee Dembart. Musical interludes by Morris Bobrow; songs by Tom Lehrer; and moderated by San Francisco Examiner publisher Will Hearst.&nbsp;
```
NEW:
```
Το <b>Τελευταίο Θεώρημα του Fermat</b> λέει ότι για κάθε ακέραιο \(n\gt2\) η εξίσωση\[x^n+y^n=z^n\]δεν έχει λύσεις με θετικούς ακεραίους \(x,y,z\).
```
Evidence: Statement as in Wikipedia «Fermat's Last Theorem». English text replaced by Greek; the names are moved to the next paragraph.

OLD:
```
Fermat's Last Theorem - The Theorem and Its Proof: An Exploration of Issues and Ideas</div>
```
NEW:
```
Το βίντεο (στα αγγλικά) είναι η εκδήλωση «Fermat’s Last Theorem – The Theorem and Its Proof: An Exploration of Issues and Ideas» της 28ης Ιουλίου 1993, από το κανάλι Graduate Mathematics.</div><div style="text-align: justify;">Μιλούν οι Robert Osserman, Lenore Blum, Karl Rubin, Ken Ribet, John Conway και Lee Dembart, με συντονιστή τον Will Hearst, εκδότη της εφημερίδας San Francisco Examiner. Τα μουσικά διαλείμματα είναι του Morris Bobrow και τα τραγούδια του Tom Lehrer.</div><div style="text-align: justify;">Η εκδήλωση έγινε πέντε εβδομάδες αφότου ο Andrew Wiles ανακοίνωσε την απόδειξή του στο Cambridge (23 Ιουνίου 1993). Αργότερα βρέθηκε κενό στο επιχείρημα. Ο Wiles το διόρθωσε το 1994, με τη συνεργασία του Richard Taylor, και η απόδειξη δημοσιεύτηκε το 1995.</div>
```
Evidence: YouTube oembed 6ymTZEeTjI8 (alive): title «Fermat's Last Theorem - The Theorem and Its Proof: An Exploration of Issues and Ideas [1993]», channel «Graduate Mathematics». The MSRI archive (legacy.slmath.org/general_events/18977) has the event under the same title, July 28, 1993. 23 June to 28 July 1993 = 35 days. Wikipedia raw «Wiles's proof …»: «first announced his proof on 23 June 1993 at a lecture in Cambridge»; Katz's review «led Wiles to recognise that the proof contained a gap»; «on 24 October 1994 Wiles submitted two manuscripts … the second … written with Taylor»; «published … May 1995». Names: from the old text of the post.


## 31 — Google doodle Fermat
OLD:
```
Αυτή την εικόνα βλέπουν όσοι έκαναν αναζήτηση στον ιστότοπο της Google στις 17 Αυγούστου – επέτειο της γέννησης του μεγάλου μαθηματικού
```
NEW:
```
Αυτή την εικόνα έβλεπαν όσοι έκαναν αναζήτηση στον ιστότοπο της Google στις 17 Αυγούστου 2011, επέτειο της γέννησης του μεγάλου μαθηματικού
```
Evidence: Year from the source physicsgg.me/2011/08/17/ («σήμερα 17 Αυγούστου»); tense corrected.

OLD:
```
Ο πίνακας περιέχει την εξίσωση</div>
```
NEW:
```
Ο πίνακας γράφει</div>
```
Evidence: The relation shown is ≠, not an equation; image viewed: «x^n + y^n ≠ z^n [n>2]».

OLD:
```
γνωστή ως το τελευταίο θεώρημα του Fermat.
```
NEW:
```
όπου οι \(x,y,z\) είναι θετικοί ακέραιοι. Είναι το Τελευταίο Θεώρημα του Fermat.
```
Evidence: x, y, z must be positive integers (1^3+0^3=1^3 otherwise).

OLD:
```
alt="Η Google τιμά τον μεγάλο μαθηματικό Pierre Fermat"
```
NEW:
```
alt="Μαυροπίνακας με το σήμα της Google σβησμένο και πάνω του το Τελευταίο Θεώρημα του Fermat"
```
Evidence: Image viewed.

OLD:
```
που έζησε το 3ο αιώνα π.Χ. στην Αλεξάνδρεια
```
NEW:
```
που έζησε πιθανότατα τον 3ο αιώνα μ.Χ. στην Αλεξάνδρεια
```
Evidence: Wikipedia raw «Diophantus»: «3rd-century Greek mathematician», «he probably flourished in the third century CE».

OLD:
```
δίπλα από ένα πρόβλημα ανάλυσης του τετραγώνου ενός ακεραίου σε τετράγωνα δυο ακεραίων έγραψε
```
NEW:
```
δίπλα από ένα πρόβλημα ανάλυσης ενός τετραγώνου σε δύο τετράγωνα, έγραψε
```
Evidence: Wikipedia raw «Fermat's Last Theorem»: «Problem II.8 … asks how a given squared rational number is split into two other squares of rational numbers» (16 = (16/5)²+(12/5)²), not integers.

OLD:
```
Από την άλλη πλευρά είναι αδύνατο
```
NEW:
```
«Από την άλλη πλευρά είναι αδύνατο
```
Evidence: Opening quotation mark of the marginal note was missing.

OLD:
```
δεν είναι αρκετά μεγάλο για να τη χωρέσει.
```
NEW:
```
δεν είναι αρκετά μεγάλο για να τη χωρέσει.»
```
Evidence: Closing quotation mark.

OLD:
```
«την όντως θαυμάσια απόδειξη « την οποία
```
NEW:
```
«την όντως θαυμάσια απόδειξη» την οποία
```
Evidence: Wrong closing quotation mark.

OLD:
```
Μέχρι τις αρχές του 18ου αιώνα κάθε
```
NEW:
```
Μέχρι τις αρχές του 19ου αιώνα κάθε
```
Evidence: Euler refuted the primality of Fermat's numbers in 1732 (Wikipedia «Fermat number»), proved the two-square theorem in 1749 (Wikipedia «Fermat's theorem on sums of two squares») and Cauchy proved the polygonal number theorem in 1813 (Wikipedia «Fermat polygonal number theorem»): these are not the «beginning of the 18th century» but the beginning of the 19th.

OLD:
```
Το θεώρημα αποδείχθηκε το 1993 από τον Adrew Wiles….
```
NEW:
```
Την απόδειξη ανακοίνωσε το 1993 ο Andrew Wiles. Βρέθηκε ένα κενό, που διορθώθηκε το 1994, και η τελική μορφή δημοσιεύτηκε το 1995.
```
Evidence: Wikipedia raw «Wiles's proof of Fermat's Last Theorem»: «initially presented his proof in 1993. It was finally accepted as correct, and published, in 1995, following the correction of a subtle error»; the insight on 19 September 1994. Typo «Adrew».

OLD:
```
O Pierre de Fermat (Αύγουστος 1601 ή 1607/8 – 12 Ιανουαρίου 1665)
```
NEW:
```
Ο Pierre de Fermat (17 Αυγούστου 1601 κατά τις περισσότερες πηγές, 1607 κατ’ άλλες – 12 Ιανουαρίου 1665)
```
Evidence: Wikipedia raw «Pierre de Fermat»: «17 August 1601 [Most sources give Fermat's birth year as 1601; Some sources give … 1607, however, recent research suggests this was the year a half-brother called Piere was born] – 12 January 1665». Latin O at the start.

OLD:
```
Ωστόσο, στις αρχές του 20ου αιώνα ο κορυφαίος ιστορικός των μαθηματικών Ε.Τ. Bell αποκάλεσε, τον Fermat «πρίγκηπα των ερασιτεχνών»
```
NEW:
```
Ωστόσο, τον 20ό αιώνα ο E. T. Bell, συγγραφέας γνωστών βιβλίων για την ιστορία των μαθηματικών, αποκάλεσε τον Fermat «πρίγκιπα των ερασιτεχνών»
```
Evidence: The phrase is the title of the chapter on Fermat in Bell's «Men of Mathematics» (1937), not «early 20th century»; wrong comma and spelling.

OLD:
```
Υποστηρίζει, επίσης , ότι
```
NEW:
```
Υποστηρίζει, επίσης, ότι
```
Evidence: Space before the comma.

OLD:
```
ένα από αυτά ήταν το εξής: κάθε αριθμός <span style="color: #990000;">της μορφής 22ν+1 είναι πρώτος αριθμός για</span> κάθε $ν$. Πολύ αργότερα ανακαλύφθηκε ότι η συγκεκριμένη πρόταση ήταν λανθασμένη διότι βρέθηκε αριθμός με αυτή τη μορφή που δεν ήταν πρώτος….
```
NEW:
```
ένας από τους ισχυρισμούς του ήταν ο εξής: κάθε αριθμός της μορφής \(2^{2^n}+1\) είναι πρώτος, για \(n=0,1,2,\ldots\) Αυτό είναι λάθος. Ισχύει για \(n=0,1,2,3,4\), αλλά το 1732 ο Euler έδειξε ότι για \(n=5\) ο αριθμός είναι σύνθετος:\[2^{32}+1=4294967297=641\cdot6700417.\]
```
Evidence: The exponents were lost («22ν+1»). Wikipedia raw «Fermat number»: «Fermat … conjectured that all Fermat numbers are prime … refuted by Leonhard Euler in 1732 … 2^32+1 = 4294967297 = 641 × 6700417». Computed: 641*6700417=4294967297; F0…F4 prime, F5 not.

OLD:
```
>«To τελευταίο θεώρημα του Fermat», Amir Aczel, εκδόσεις τροχαλία</a>&nbsp;/
```
NEW:
```
>«Το τελευταίο θεώρημα του Fermat», Amir Aczel, εκδόσεις Τροχαλία</a>&nbsp;/ 
```
Evidence: Latin T, o in a Greek word; capital of the publisher's name.


## 32 — NOVA «The Proof»
OLD:
```
<div style="text-align: justify;">ΕΚΦΩΝΗΤΗΣ: Απόψε, στη NOVA.
```
NEW:
```
<div style="text-align: justify;"><i>Το κείμενο είναι η απομαγνητοφώνηση του ντοκιμαντέρ «The Proof» της σειράς NOVA, που προβλήθηκε από το αμερικανικό δίκτυο PBS στις 28 Οκτωβρίου 1997.</i></div><div style="text-align: justify;">ΕΚΦΩΝΗΤΗΣ: Απόψε, στη NOVA.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «PBS Airdate: October 28, 1997»; it is a documentary with many speakers, not an interview of Wiles alone.

OLD:
```
alt="'Η ΑΠΟΔΕΙΞΗ' - Συνέντευξη του Andrew Wiles στο  NOVA TV"
```
NEW:
```
alt="Ο Andrew Wiles δίπλα στην πινακίδα του κτιρίου Andrew Wiles Building του Πανεπιστημίου της Οξφόρδης"
```
Evidence: Image th8i/32_00.jpg viewed: «University of Oxford, Andrew Wiles Building, Mathematical Institute».

OLD:
```
Το μελέτησε. έγραφε σημειώσεις
```
NEW:
```
Το μελέτησε, έγραφε σημειώσεις
```
Evidence: Punctuation (semicolon of the original turned into a full stop with a small letter).

OLD:
```
Ήταν μια από αυτές τις νότες που ήταν η μεγαλύτερη κληρονομιά του Φερμά.
```
NEW:
```
Μία από αυτές τις σημειώσεις ήταν η μεγαλύτερη κληρονομιά του Φερμά.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «It was one of these notes that was Fermat's greatest legacy» (notes = σημειώσεις, not νότες).

OLD:
```
Αλλά αντ 'αυτού, έγραψε μια πιο αινιγματική νότα.
```
NEW:
```
Αλλά αντ’ αυτού έγραψε μια εξαιρετικά αινιγματική σημείωση.
```
Evidence: note = σημείωση.

OLD:
```
Γραμμένος στα Λατινικά, λέει
```
NEW:
```
Γραμμένη στα λατινικά, λέει
```
Evidence: Gender (η σημείωση).

OLD:
```
Hanc marginis exigiutas non caperet
```
NEW:
```
Hanc marginis exiguitas non caperet
```
Evidence: Typo already in the PBS transcript («exigiutas»); Fermat's Latin word is «exiguitas» (Wikipedia «Fermat's Last Theorem»: «Hanc marginis exiguitas non caperet»).

OLD:
```
Οι άνθρωποι τα πήραν ως προκλήσεις, και στο πέρασμα των αιώνων, κάθε ένα από αυτά έχει απορριφθεί, και το τελευταίο που πρέπει να απορριφθεί είναι αυτό.
```
NEW:
```
Οι άνθρωποι τις πήραν ως προκλήσεις, και στο πέρασμα των αιώνων κάθε μία από αυτές έχει κλείσει οριστικά, και η τελευταία που έμενε να κλείσει είναι αυτή.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «every single one of them has been disposed of, and the last one to be disposed of is this one». «Έχει απορριφθεί» (rejected) is wrong.

OLD:
```
Είναι σαν το Έβερεστ. δεν θα φύγει.
```
NEW:
```
Είναι σαν το Έβερεστ· δεν θα φύγει.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «It's like Everest; it won't go away».

OLD:
```
Η εργασία ήταν να αποδείξουμε ότι κανένας αριθμός, εκτός από το 2, δεν ταιριάζει στην εξίσωση.
```
NEW:
```
Το ζητούμενο ήταν να αποδειχθεί ότι κανένας εκθέτης μεγαλύτερος από το 2 δεν ταιριάζει στην εξίσωση.
```
Evidence: The exponent 1 also has solutions (1+2=3); as the narrator says earlier, «Εάν το n είναι μεγαλύτερο από 2».

OLD:
```
λογικές αφαιρέσεις
```
NEW:
```
λογικούς συλλογισμούς
```
Evidence: logical deductions = συλλογισμοί, not αφαιρέσεις (subtraction/abstraction).

OLD:
```
Μια απόδειξη παρέχει μια λογική απόδειξη του γιατί
```
NEW:
```
Μια απόδειξη εξηγεί λογικά γιατί
```
Evidence: Tautology of the machine translation.

OLD:
```
ως ερευνητής υπό την επίβλεψη
```
NEW:
```
ως ερευνητής-φοιτητής υπό την επίβλεψη
```
Evidence: research student.

OLD:
```
σε πιο επικρατέστερα μαθηματικά
```
NEW:
```
σε πιο συνηθισμένα μαθηματικά
```
Evidence: Double comparative; mainstream mathematics.

OLD:
```
χρόνια χωρίς να μην έχετε τίποτα
```
NEW:
```
χρόνια χωρίς να καταφέρετε τίποτα
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «you could spend years getting nothing» (double negation reversed the sense).

OLD:
```
Ξέρετε, δεν είναι όλα τα μαθηματικά προβλήματα άχρηστα.
```
NEW:
```
Ξέρετε, τα μαθηματικά προβλήματα δεν είναι όλα άχρηστα.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «not all mathematical problems are useless».

OLD:
```
Δεν οδηγεί σε τίποτα που είναι χρήσιμο
```
NEW:
```
Δεν οδηγεί σε τίποτα χρήσιμο
```
Evidence: Style of the same sentence.

OLD:
```
Και αυτό το σημείο, πραγματικά παραμερίζω τον Fermat. Δεν είναι ότι το ξέχασα. ήταν πάντα εκεί.
```
NEW:
```
Και σε αυτό το σημείο άφησα στην άκρη τον Fermat. Δεν είναι ότι το ξέχασα· ήταν πάντα εκεί.
```
Evidence: Tense and punctuation.

OLD:
```
Είναι κυβικές καμπύλες των οποίων το διάλυμα έχει σχήμα
```
NEW:
```
Είναι κυβικές καμπύλες των οποίων οι λύσεις έχουν σχήμα
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «They're cubic curves whose solution have a shape that looks like a doughnut»; «διάλυμα» is a chemical solution.

OLD:
```
Φαίνονται τόσο απλά, αλλά
```
NEW:
```
Φαίνονται τόσο απλές, αλλά
```
Evidence: Gender (οι καμπύλες).

OLD:
```
έναν νεαρό άνδρα ονόματι Utaka Taniyama
```
NEW:
```
έναν νεαρό άνδρα ονόματι Yutaka Taniyama
```
Evidence: The name is Yutaka Taniyama (Wikipedia); «Utaka» is an error of the transcript.

OLD:
```
Τότε ήταν που ήρθα πολύ κοντά με την Taniyama. Η Taniyama δεν ήταν πολύ προσεκτικός άνθρωπος ως μαθηματικός.
```
NEW:
```
Τότε ήταν που ήρθα πολύ κοντά με τον Taniyama. Ο Taniyama δεν ήταν πολύ προσεκτικός άνθρωπος ως μαθηματικός.
```
Evidence: Taniyama is a man: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «Taniyama was not a very careful person as a mathematician».

OLD:
```
Μαζί, η Taniyama και η Shimura εργάστηκαν στα πολύπλοκα μαθηματικά των αρθρωτών συναρτήσεων.
```
NEW:
```
Μαζί, ο Taniyama και ο Shimura εργάστηκαν στα πολύπλοκα μαθηματικά των αρθρωτών (modular) συναρτήσεων.
```
Evidence: Both are men; the usual term is added at its first use.

OLD:
```
μοιάζει με ατυχήματα
```
NEW:
```
μοιάζει με σύμπτωση
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «their mere existence seem like accidents».

OLD:
```
Για να δείτε ένα σωστά
```
NEW:
```
Για να τη δείτε σωστά
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «To see one properly».

OLD:
```
να είναι τεντωμένη σε κάτι
```
NEW:
```
να τεντωθεί μέσα σε κάτι
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «stretched into something called hyperbolic space».

OLD:
```
Οι περίεργες αρθρωτές φόρμες φαίνεται
```
NEW:
```
Οι περίεργες αρθρωτές μορφές φαίνεται
```
Evidence: modular forms = αρθρωτές μορφές, as elsewhere in the text.

OLD:
```
Όμως αυτό που πρότειναν η Taniyama και η Shimura σόκαρε
```
NEW:
```
Όμως αυτό που πρότειναν ο Taniyama και ο Shimura σόκαρε
```
Evidence: Gender.

OLD:
```
έγινε ένα διεθνές συμπόσιο και η Taniyama έθεσε
```
NEW:
```
έγινε ένα διεθνές συμπόσιο και ο Taniyama έθεσε
```
Evidence: Gender.

OLD:
```
Τα προβλήματα που έθεσε η Taniyama οδήγησαν
```
NEW:
```
Τα προβλήματα που έθεσε ο Taniyama οδήγησαν
```
Evidence: Gender.

OLD:
```
ήταν πραγματικά μια σπονδυλωτή μορφή μεταμφιεσμένη
```
NEW:
```
ήταν στην πραγματικότητα μια αρθρωτή μορφή μεταμφιεσμένη
```
Evidence: modular = αρθρωτή, the same term everywhere.

OLD:
```
κάθε ορθολογική ελλειπτική καμπύλη είναι σπονδυλωτή
```
NEW:
```
κάθε ρητή ελλειπτική καμπύλη είναι αρθρωτή
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «every rational elliptic curve is modular»: rational = ρητή.

OLD:
```
τα θεωρήματα στον έναν κόσμο μεταφράζονται σε ερωτήσεις, οι διαισθήσεις στον άλλο κόσμο
```
NEW:
```
τα θεωρήματα του ενός κόσμου μεταφράζονται σε ερωτήσεις και διαισθήσεις του άλλου κόσμου
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «a dictionary where questions, intuitions, insights, theorems in the one world get translated».

OLD:
```
όταν η Shimura και η Taniyama άρχισαν
```
NEW:
```
όταν ο Shimura και ο Taniyama άρχισαν
```
Evidence: Gender.

OLD:
```
ο άνθρωπος του οποίου την ενέπνευσε η ιδέα δεν έζησε
```
NEW:
```
ο άνθρωπος του οποίου η ιδέα την ενέπνευσε δεν έζησε
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «the man whose idea inspired it».

OLD:
```
Το 1958, η Τανιγιάμα αυτοκτόνησε.
```
NEW:
```
Το 1958, ο Τανιγιάμα αυτοκτόνησε.
```
Evidence: Gender.

OLD:
```
Ήμουν πολύ μπερδεμένος. Η σύγχυση μπορεί να είναι η καλύτερη λέξη.
```
NEW:
```
Ήμουν πολύ σαστισμένος. Αυτή είναι ίσως η καλύτερη λέξη.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «I was very much puzzled».

OLD:
```
Άρα, με άλλα λόγια, αν ο Φερμά είναι ψευδής, το ίδιο είναι και η Σιμούρα-Τανιγιάμα.
```
NEW:
```
Άρα, με άλλα λόγια, αν ο ισχυρισμός του Φερμά είναι ψευδής, το ίδιο είναι και η εικασία Σιμούρα-Τανιγιάμα.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «if Fermat is false, so is Shimura-Taniyama».

OLD:
```
την πλήρη ισχύ της εικασίας του έψιλον της Σέρρης
```
NEW:
```
την εικασία έψιλον του Serre σε όλη της τη γενικότητα
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «the full strength of Serre's epsilon conjecture»: Jean-Pierre Serre, not the city of Serres.

OLD:
```
να προσθέσεις ένα επιπλέον μηδενικό γάμμα της δομής m και να περάσεις το όρισμά σου, και εξακολουθεί να λειτουργεί, και αυτό δίνει όλα όσα χρειάζεσαι. "
```
NEW:
```
να προσθέσεις μια επιπλέον δομή \(\Gamma_0(m)\) και να ξανακάνεις το επιχείρημά σου, και εξακολουθεί να λειτουργεί, και αυτό δίνει όλα όσα χρειάζεσαι."
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «add on some extra gamma zero of m structure and run through your argument».

OLD:
```
είπα, «Θεέ μου. Έχεις απόλυτο δίκιο.
```
NEW:
```
είπα, «Θεέ μου. Έχεις απόλυτο δίκιο».
```
Evidence: Closing quotation mark.

OLD:
```
και κάθισα και έτρεξα να λύσω την επιχειρηματολογία μου, και λειτούργησε
```
NEW:
```
και κάθισα και ξαναπέρασα όλο το επιχείρημά μου, και λειτούργησε
```
Evidence: Mistranslation of «ran through my argument» (same verb as in Mazur's advice).

OLD:
```
ότι αποδείξατε το έψιλον; εικασία?"
```
NEW:
```
ότι αποδείξατε την εικασία έψιλον;"
```
Evidence: Broken question and foreign question mark.

OLD:
```
είπα, "Ναι. Έχω."
```
NEW:
```
είπα, "Ναι. Την απέδειξα."
```
Evidence: «Yes. I have.» is elliptic in English only.

OLD:
```
Και μόλις είχα ηλεκτριστεί.
```
NEW:
```
Και ένιωσα σαν να με χτύπησε ρεύμα.
```
Evidence: Mistranslation of «I was just electrified».

OLD:
```
Κάνω doodles.
```
NEW:
```
Κάνω μουντζούρες.
```
Evidence: English word.

OLD:
```
ότι τίποτα από όσα δεν έχουν ξαναγίνει δεν είναι καθόλου χρήσιμο
```
NEW:
```
ότι τίποτα από όσα έχουν γίνει μέχρι τώρα δεν είναι χρήσιμο
```
Evidence: The double negation reversed the sense: next clause «πρέπει να βρεις κάτι εντελώς νέο».

OLD:
```
ήταν προσιτή προς απόδειξη προς το παρόν
```
NEW:
```
μπορούσε να αποδειχθεί με τα μέσα της εποχής
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «I did not think that the Shimura-Taniyama conjecture was accessible to proof at present».

OLD:
```
εκτός και αν έχεις αυτό το είδος αδιαίρετης συγκέντρωσης, που πάρα πολλοί θεατές θα είχαν καταστρέψει. .
```
NEW:
```
αν δεν είσαι απερίσπαστος, και οι πάρα πολλοί θεατές θα το είχαν καταστρέψει αυτό.
```
Evidence: Broken sentence and stray full stop.

OLD:
```
γιατί δεν μπορείτε να το κάνετε αυτό με ελλειπτικές καμπύλες και αρθρωτές φόρμες; Γιατί δεν μπορούσατε να μετρήσετε ελλειπτικές καμπύλες, να μετρήσετε αρθρωτές φόρμες, να δείξετε
```
NEW:
```
γιατί δεν μπορείτε να το κάνετε αυτό με ελλειπτικές καμπύλες και αρθρωτές μορφές; Γιατί δεν μπορούσατε να μετρήσετε ελλειπτικές καμπύλες, να μετρήσετε αρθρωτές μορφές, να δείξετε
```
Evidence: modular forms = αρθρωτές μορφές.

OLD:
```
τρόπο να μετρήσω αρθρωτές φόρμες και
```
NEW:
```
τρόπο να μετρήσω αρθρωτές μορφές και
```
Evidence: Same.

OLD:
```
ήδη, είχαν πάρει τρία χρόνια
```
NEW:
```
ήδη είχε πάρει τρία χρόνια
```
Evidence: Subject is «το πρώτο βήμα».

OLD:
```
Έμοιαζα να είμαι πάνω σε έναν τοίχο.
```
NEW:
```
Ήταν σαν να είχα μπροστά μου έναν τοίχο.
```
Evidence: Idiom.

OLD:
```
ταυτόχρονα χαλαρώνετε. επιτρέπετε
```
NEW:
```
ταυτόχρονα χαλαρώνετε· επιτρέπετε
```
Evidence: Punctuation.

OLD:
```
ονομάζεται Formula Αριθμών Τάξης. Χωρίς αυτή την κρίσιμη φόρμουλα
```
NEW:
```
ονομάζεται τύπος του αριθμού κλάσεων (Class Number Formula). Χωρίς αυτόν τον κρίσιμο τύπο
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «something called a Class Number Formula». Greek term: αριθμός κλάσεων.

OLD:
```
καταπιαστεί με τον τύπο του αριθμού τάξης, στην πραγματικότητα, ακριβώς τον τύπο του αριθμού τάξης που χρειαζόμουν
```
NEW:
```
καταπιαστεί με έναν τύπο του αριθμού κλάσεων, στην πραγματικότητα, ακριβώς τον τύπο του αριθμού κλάσεων που χρειαζόμουν
```
Evidence: Same term.

OLD:
```
στην παραγωγή του τύπου αριθμού τάξης.
```
NEW:
```
στην παραγωγή του τύπου του αριθμού κλάσεων.
```
Evidence: Same term.

OLD:
```
να πάω στο γραφείο του. υπήρχε κάτι
```
NEW:
```
να πάω στο γραφείο του· υπήρχε κάτι
```
Evidence: Punctuation.

OLD:
```
ότι θα ήταν σε θέση να αποδείξει την Taniyama-Shimura. Απλά έμεινα
```
NEW:
```
ότι θα ήταν σε θέση να αποδείξει την εικασία Taniyama-Shimura. Απλά έμεινα
```
Evidence: «την Taniyama-Shimura» without noun.

OLD:
```
είχε γράψει αυτό το όμορφο χαρτί και ήθελα να προσπαθήσω να το επεκτείνω για να αποδείξω τον πλήρη τύπο αριθμού τάξης.
```
NEW:
```
είχε γράψει αυτή την όμορφη εργασία και ήθελα να προσπαθήσω να την επεκτείνω για να αποδείξω τον πλήρη τύπο του αριθμού κλάσεων.
```
Evidence: paper = εργασία, not χαρτί.

OLD:
```
η απόδειξη της φόρμουλας του αριθμού τάξης ήταν
```
NEW:
```
η απόδειξη του τύπου του αριθμού κλάσεων ήταν
```
Evidence: Same term.

OLD:
```
απλώς απομάκρυναν, ​​γιατί
```
NEW:
```
απλώς εξαφανίστηκαν σιγά-σιγά, γιατί
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «they just drifted off»; two zero-width characters removed.

OLD:
```
Ίσως του έχουν ξεμείνει από ιδέες.
```
NEW:
```
Ίσως έχει ξεμείνει από ιδέες.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «Maybe he's run out of ideas».

OLD:
```
Ήρθε η ώρα να το πω σε
```
NEW:
```
Ήρθε η ώρα να το πει σε
```
Evidence: The narrator speaks about Wiles: third person.

OLD:
```
αυτές οι λίγες οικογένειες ελλειπτικές καμπύλες που
```
NEW:
```
αυτές οι λίγες οικογένειες ελλειπτικών καμπυλών που
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «these few families of elliptic curves that had escaped the net».

OLD:
```
έριξα μια ματιά σε ένα χαρτί του Barry Mazur, και υπήρχε μόνο μια φράση που έκανε αναφορά στο τι είναι πραγματικά μια κατασκευή του 19ου αιώνα, και Απλώς συνειδητοποίησα
```
NEW:
```
έριξα μια ματιά σε μια εργασία του Barry Mazur, και υπήρχε μόνο μια φράση που έκανε αναφορά σε κάτι που είναι στην ουσία κατασκευή του 19ου αιώνα, και απλώς συνειδητοποίησα
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «there was just one sentence which made a reference to actually what's a 19th century construction».

OLD:
```
Τα μελετούσα χρησιμοποιώντας το πρώτο τρία. Θα μπορούσα να τα αλλάξω και να τα μελετήσω χρησιμοποιώντας την πρώτη πεντάδα.
```
NEW:
```
Τις μελετούσα χρησιμοποιώντας τον πρώτο αριθμό 3. Θα μπορούσα να αλλάξω και να τις μελετήσω χρησιμοποιώντας τον πρώτο αριθμό 5.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «I'd been studying them using the prime three» … «study them using the prime five» (the 3/5 switch). «Την πρώτη πεντάδα» is wrong.

OLD:
```
που έφτασα τόσο αργά. και μετά εκείνη—της είπα
```
NEW:
```
που έφτασα τόσο αργά, και μετά της είπα
```
Evidence: Punctuation.

OLD:
```
Κάτι μεγάλο πρόκειται να σπάσει."
```
NEW:
```
Κάτι μεγάλο πρόκειται να μαθευτεί."
```
Evidence: Idiom (news breaks).

OLD:
```
Πολλά από τα κύρια στοιχεία της αριθμητικής, αλγεβρικής γεωμετρίας ήταν εκεί.
```
NEW:
```
Πολλές από τις μεγάλες μορφές της αριθμητικής αλγεβρικής γεωμετρίας ήταν εκεί.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «A lot of the major figures of arithmetical, algebraic geometry were there»: persons.

OLD:
```
μόνο μία δυνατή γραμμή γροθιάς
```
NEW:
```
μόνο μία δυνατή κατάληξη
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «there was only one possible punch line».

OLD:
```
αφού εξήγησα τον διακόπτη 3/5 στον
```
NEW:
```
αφού εξήγησα την εναλλαγή 3/5 στον
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «I'd explained the 3/5 switch on the blackboard»: change from the prime 3 to the prime 5.

OLD:
```
ήταν ότι κατακλύσαμε από έρευνες από εφημερίδες
```
NEW:
```
ήταν ότι κατακλυστήκαμε από ερωτήσεις από εφημερίδες
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «we were deluged by inquiries from newspapers».

OLD:
```
Τώρα, ήρθε η ώρα να γίνει διαιτησία, δηλαδή να περάσουν άτομα που διορίστηκαν από το περιοδικό
```
NEW:
```
Τώρα ήρθε η ώρα της κρίσης της εργασίας, δηλαδή να την ελέγξουν άτομα που όρισε το περιοδικό
```
Evidence: refereeing of a paper = κρίση, not διαιτησία.

OLD:
```
με μια ερώτηση: Δεν καταλαβαίνω
```
NEW:
```
με μια ερώτηση: "Δεν καταλαβαίνω
```
Evidence: Missing opening quotation mark.

OLD:
```
σε αυτήν τη γραμμή. Φαίνεται ότι
```
NEW:
```
σε αυτήν τη γραμμή", "Φαίνεται ότι
```
Evidence: Quotation marks.

OLD:
```
με το οποίο ακόμα δεν είμαι ικανοποιημένος . Και
```
NEW:
```
με το οποίο ακόμα δεν είμαι ικανοποιημένος. Και
```
Evidence: Space before the full stop.

OLD:
```
και που μας είχε λείψει τελείως όταν έκανε διάλεξη
```
NEW:
```
και που μας είχε ξεφύγει τελείως όταν έκανε διαλέξεις
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «that we had completely missed when he was lecturing in the spring».

OLD:
```
τροποποιήσεις που οποιαδήποτε από τις οποίες μπορεί να λειτουργήσει
```
NEW:
```
τροποποιήσεις, και οποιαδήποτε από αυτές θα μπορούσε να λειτουργήσει
```
Evidence: Broken syntax.

OLD:
```
προσπαθούσε να το φτιάχνει σε μια γωνιά, θα ήταν κάπως — Κάποια άλλη δυσκολία θα αθροιζόταν σε μια άλλη γωνία
```
NEW:
```
προσπαθούσε να το φτιάξει σε μια γωνία, κάποια άλλη δυσκολία εμφανιζόταν σε μια άλλη γωνία
```
Evidence: Broken syntax.

OLD:
```
όταν έτρεχε στις άλλες γωνίες, θα έβγαινε σε αυτή τη γωνία . Και το αν δεν μπορούσες
```
NEW:
```
όταν έτρεχε στην άλλη γωνία, το χαλί πεταγόταν σε αυτήν. Και το αν δεν μπορούσες
```
Evidence: Space before the full stop, wrong sense of «pop up».

OLD:
```
«Χαμογέλασε; "Λοιπόν
```
NEW:
```
"Χαμογέλασε;" "Λοιπόν
```
Evidence: Mismatched quotation marks.

OLD:
```
αφού υπήρχε ένα πρόβλημα με αυτό, Το να κάνω
```
NEW:
```
αφού υπήρξε πρόβλημα με αυτό… Το να κάνω
```
Evidence: Punctuation before the capital letter.

OLD:
```
δομή των Flach and Kolyvagin
```
NEW:
```
κατασκευή των Flach και Kolyvagin
```
Evidence: English «and»; the text calls it κατασκευή elsewhere.

OLD:
```
αλλά ήθελα απλώς να ξεκουραστώ ότι πραγματικά δεν θα μπορούσε να λειτουργήσει
```
NEW:
```
αλλά ήθελα απλώς να ησυχάσω, να βεβαιωθώ ότι πραγματικά δεν μπορούσε να λειτουργήσει
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «I just wanted to set my mind to rest that it really couldn't be made to work».

OLD:
```
Ήταν τόσο απερίγραπτα όμορφο. ήταν
```
NEW:
```
Ήταν τόσο απερίγραπτα όμορφο· ήταν
```
Evidence: Punctuation.

OLD:
```
ήταν ακριβώς αυτό που θα έκανε την οριζόντια θεωρία του Iwasawa.
```
NEW:
```
ήταν ακριβώς αυτό που θα έκανε την οριζόντια θεωρία Iwasawa να λειτουργήσει.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «was exactly what would make horizontal Iwasawa theory»: the sentence breaks off in the transcript; completed by the next sentence («θα έκανε ακριβώς αυτό το αποτέλεσμα»).

OLD:
```
επέστρεψα και κοιμήθηκα σε αυτό.
```
NEW:
```
επέστρεψα στο σπίτι και το άφησα για το πρωί.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): «the first night, I went back and slept on it».

OLD:
```
"Καταλάβατε τι;" Και είπα, "Έφτιαξα την απόδειξή μου.
```
NEW:
```
"Τι έχεις;" Και είπα, "Διόρθωσα την απόδειξή μου.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): the wife asks «Got what?»; «fixed my proof».

OLD:
```
ένα από τα υψηλά επιτεύγματα
```
NEW:
```
ένα από τα κορυφαία επιτεύγματα
```
Evidence: Collocation.

OLD:
```
Ο Andrew's ήταν 200 σελίδες.
```
NEW:
```
Του Andrew ήταν 200 σελίδες.
```
Evidence: English genitive.

OLD:
```
Η εικασία Taniyama-Shimura δεν είναι πλέον εικασία
```
NEW:
```
Η εικασία Taniyama-Shimura, για τις καμπύλες που χρειάζονται εδώ, δεν είναι πλέον εικασία
```
Evidence: Wikipedia raw «Wiles's proof»: Wiles proved it «for semistable elliptic curves»; «His work was extended to a full proof of the modularity theorem over the following six years by others».

OLD:
```
Στο παιχνίδι Φερμά υπήρχε άλλος παίκτης. Έζησε
```
NEW:
```
Στο παιχνίδι του Φερμά υπήρχε και μια άλλη παίκτρια. Έζησε
```
Evidence: Sophie Germain, a woman (next sentence).

OLD:
```
<div style="text-align: justify;">Οι εκπαιδευτικοί μπορούν να παραγγείλουν αυτήν την παράσταση για 19,95 $, συν την αποστολή και τον χειρισμό, καλώντας στο 1-800-949-8670. Και, για να μάθετε περισσότερα για το πώς η επιστήμη μπορεί να λύσει τα μυστήρια του κόσμου μας, ρωτήστε για πολλά άλλα βίντεό μας NOVA.</div>
```
NEW:
```

```
Evidence: 1997 American sales advertisement with a telephone number: nothing to do with the subject.

OLD:
```
Είναι σαν αβίαστο. δεν θα φύγει.
```
NEW:
```
Είναι σαν το Έβερεστ, δεν θα φύγει.
```
Evidence: PBS transcript (www.pbs.org/wgbh/nova/transcripts/2414proof.html, opened with WebFetch): closing line «It's like effortless; it won't go away» is a slip for the sentence Conway says earlier, «It's like Everest; it won't go away».

OLD:
```
Kάντε κλικ <a
```
NEW:
```
Κάντε κλικ <a
```
Evidence: Latin K.

OLD:
```
για να διαβάσετε την συνέντευξη στα Αγγλικά.
```
NEW:
```
για να διαβάσετε το κείμενο στα αγγλικά.
```
Evidence: It is a transcript, small letter.

OLD:
```
μαθηματική είδηση ​​στον αέρα
```
NEW:
```
μαθηματική είδηση στον αέρα
```
Evidence: Two zero-width characters removed.


## 34 — Morley (Λουρίδας)
OLD:
```
Toυ Σωτήρη Λουρίδα
```
NEW:
```
Του Σωτήρη Λουρίδα
```
Evidence: Latin T, o.

OLD:
```
<div style="text-align: left;">Πηγή:&nbsp;
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα του Morley.</b> Αν φέρουμε τις τριχοτόμους των γωνιών ενός οποιουδήποτε τριγώνου, τα τρία σημεία όπου τέμνονται οι τριχοτόμοι που είναι γειτονικές στην ίδια πλευρά είναι κορυφές ισόπλευρου τριγώνου.</div><div style="text-align: justify;">Το αρχείο (PDF, 12 σελίδες) είναι εργασία από τα πρακτικά του 37ου Πανελλήνιου Συνεδρίου Μαθηματικής Παιδείας. Ο συγγραφέας εξετάζει πώς η ανάλυση ενός προβλήματος, δηλαδή η αλυσίδα των «αρκεί να…», οδηγεί στη μέθοδο της λύσης.</div><div style="text-align: justify;">Πρώτα δίνει σύντομα παραδείγματα, όπως ανισότητες και ένα πρόβλημα με 193 κουνούπια που λύνεται με την αρχή του περιστερώνα. Ακολουθούν δύο αποδείξεις του θεωρήματος του Morley. Η δεύτερη είναι συνθετική και προκύπτει από την ανάλυση που έγινε για την πρώτη.</div><div style="text-align: left;">Πηγή:&nbsp;
```
Evidence: PDF downloaded from the Drive link (200, 12 pages, 553674 bytes): «37ο Πανελλήνιο Συνέδριο Μαθηματικής Παιδείας (τόμος Α΄)», «Δύο νέες αποδείξεις του θεωρήματος του Morley που η δεύτερη προκύπτει ως συνθετική από την αναλυτική διαδικασία της πρώτης»; the mosquito problem: lawn 3m x 2m = 96 squares of 25 cm, 193 = 96·2+1. Theorem checked numerically (see NOTES).

## DUP 24 655144023589134749
DELETE #24 (9123086633273509077) / KEEP 655144023589134749 (https://www.eisatopon.gr/2025/07/blog-post_1203.html, live) and 1022914905614621904 (https://www.eisatopon.gr/2025/11/carl-friedrich-gauss.html, live). #24 is one English picture (MathType card) with the plain statement of the fundamental theorem of arithmetic, no text and no comments. The kept posts have the same statement in Greek, one with factor trees of 24 and Euclid's lemma, the other with the history. The only extra of #24 is the product notation n = p₁^α₁ … p_k^α_k. The other post with the same title (5552003269708586951) is already deleted (404).

## DUP 29 9106918323738898145
DELETE #29 (6964035884229850620) / KEEP 9106918323738898145 (https://www.eisatopon.gr/2026/09/fermat_0124266439.html, live). #29 is one English picture (MathType card) «a^p ≡ a (mod p)», no text, no comments. The kept post has exactly this form in Greek, the second form a^(p−1) ≡ 1 and an example.

## DUP 33 27
KEEP #27 (7545968159085177402) / DELETE #33 (2623662715435678473). #33 is a picture with the same polygon as the left half of #27 (I = 7, B = 8, area 10) and the same formula, with the name misspelt «Geoeg Alexander Pick» and a link to a foreign blog; no text, no comments. #27 also has the triangle with area 15.
Pick posts worth keeping: th1 5016046198633278418, th2 4445209163423469060, th4 4045881256550694504 (polygon without lattice vertices), g62 1729508551292245251 (proof text) and, with the edits above, #27, because it is the only one with two worked areas and a check by coordinates. If the owner wants fewer, #27 is the next to go. #35 (9063627105073081880) belongs to another group: its picture has four different polygons, not the ones of #27/#33.

## DUP 23 4802796652200898467
The post «Infinite Monkey Theorem» of 16-12-2023 (sy5, https://www.eisatopon.gr/2023/12/infinite-monkey-theorem.html, live, 0 comments) contains the same card (both images downloaded and compared: mean difference 1 of 255) «IMO Idea #155» and nothing else. KEEP #23 (4240821664397673961), which now gets the statement and a computed example / DELETE 4802796652200898467. If the older one is preferred, move the text of #23 there.

## NOTES
- #20: KEEP. The theorem is also in th1 1211200930644113314, th3 6633306751176535579 and th5 2764585366110229704, but the «Αμάντα και Μπομπ» consequence of the second theorem is only here, and the post belongs to the series of ten problems (ta7 2750770343403291266 is kept). The first English statement was false without hypotheses and is corrected. The source link goes to the front page of Popular Mechanics (200).
- #21: KEEP. ta1 6319913865511147384 has the same theorem (Christmas theorem), but not the table up to 53 or Euler's part. The table in the picture is correct. «1749» in the picture is right (letter to Goldbach of 12 April 1749).
- #22: the picture writes the formula without conditions; it holds for acute angles, and fails e.g. for a = 120°, b = 30°. The text says so. No source was found for this exact square-root form in Abu al-Wafa's own work (WebSearch, MacTutor, Wikipedia give sin a cos b ± cos a sin b); the text therefore attributes only the addition theorem to him and the root form to the picture.
- #23: the picture has the misprint «Infinte».
- #25: two other posts treat Gödel's ontological proof (7207291831185358836, 9191567444457832146), with different content: keep all. The title of the play «Δέκατη έβδομη νύχτα» agrees with «Seventeenth Night» on apostolosdoxiadis.com.
- #28: the picture agrees with today's PDF (r = 6). The date in the URL (2024/11) differs from the publication date; nothing to do.
- #30: video alive (oembed 200). The names of the speakers are those of the old text; the MSRI archive confirms title and date.
- #31: biblionet.gr answers 200 with a waiting page («One moment, please»), physicsgg.me 200.
- #32: the link to pbs.org gives 403 to curl but opens with WebFetch: alive. The text is an unedited Google translation (said at the end of the post). The errors that changed the meaning are corrected; the style is still that of a machine, and the names of the speakers alternate between Greek and Latin letters. A new translation would be a separate job. The 19th of September 1994 was a Monday, as Wiles says (checked).
- #34: PDF alive (12 pages, 2021). g82 2635164979879750068 has another PDF of the same author (7 pages, 2018, for «Ευκλείδης Β΄») with two proofs of the same theorem: a different document, keep both. Morley's theorem checked on random triangles: greatest relative difference of the three sides 1e-13.

## UNVERIFIED
- #30: list of speakers (searched: WebSearch, MSRI/SLMath archive pages, YouTube oembed; none lists them). Kept from the old text.

## TITLE 20: Θεωρήματα μη πληρότητας του Gödel: Αληθείς προτάσεις που δεν αποδεικνύονται
## TITLE 21: Πρώτοι αριθμοί 4n+1 ως άθροισμα δύο τετραγώνων: Το θεώρημα των Fermat και Euler
## TITLE 22: Ημίτονο αθροίσματος και διαφοράς μόνο με ημίτονα: Ο τύπος του Αμπού αλ-Ουάφα
## TITLE 23: Θεώρημα του άπειρου πιθήκου: Γιατί τα τυχαία πλήκτρα γράφουν κάθε κείμενο
## TITLE 24: Θεμελιώδες θεώρημα της αριθμητικής: Μοναδική ανάλυση σε πρώτους παράγοντες
## TITLE 25: Η οντολογική απόδειξη του Gödel για την ύπαρξη του Θεού και ο έλεγχός της με υπολογιστή
## TITLE 27: Θεώρημα του Pick: Εμβαδόν ενός τετραπλεύρου και ενός τριγώνου με μέτρηση σημείων
## TITLE 28: Τύπος του Faulhaber: Άθροισμα δυνάμεων 1ʳ + 2ʳ + … + nʳ με αριθμούς Bernoulli
## TITLE 29: Μικρό θεώρημα του Fermat: aᵖ ≡ a (mod p) για κάθε ακέραιο a
## TITLE 30: Τελευταίο Θεώρημα του Fermat: Η εκδήλωση του 1993 με τους Ribet, Rubin και Conway (βίντεο)
## TITLE 31: Pierre de Fermat: Το doodle της Google για το Τελευταίο Θεώρημα και η ζωή του
## TITLE 32: Andrew Wiles και Τελευταίο Θεώρημα του Fermat: Το κείμενο του ντοκιμαντέρ «The Proof»
## TITLE 33: Θεώρημα του Pick: Πολύγωνο με 7 εσωτερικά και 8 συνοριακά σημεία
## TITLE 34: Θεώρημα του Morley: Δύο αποδείξεις με ανάλυση και σύνθεση, του Σωτήρη Λουρίδα (PDF)

## DESC
- 20: Τι λένε τα δύο θεωρήματα μη πληρότητας του Gödel, με την πρόταση «Αυτή η πρόταση δεν μπορεί να αποδειχθεί» και μια συνέπεια για δύο συστήματα αξιωμάτων.
- 21: Κάθε πρώτος αριθμός της μορφής 4n+1 είναι άθροισμα δύο τετραγώνων: πίνακας από το 5 ως το 53 και η ιστορία από τον Girard ως τον Euler.
- 22: Ο τύπος για το ημίτονο αθροίσματος και διαφοράς γραμμένος μόνο με ημίτονα, πότε ισχύει, και ο υπολογισμός του ημιτόνου των 15 μοιρών.
- 23: Το θεώρημα του άπειρου πιθήκου με παράδειγμα τη λέξη banana: γιατί η πιθανότητα τείνει στο 1 και πόσα χρόνια θα χρειάζονταν στην πράξη.
- 24: Κάθε ακέραιος μεγαλύτερος από το 1 είναι πρώτος ή γράφεται με μοναδικό τρόπο ως γινόμενο πρώτων αριθμών.
- 25: Η οντολογική απόδειξη του Gödel, το επιχείρημα του Ανσέλμου και τι ακριβώς έδειξε ο έλεγχος των Benzmüller και Woltzenlogel Paleo με υπολογιστή.
- 27: Το θεώρημα του Pick για το εμβαδόν πολυγώνου σε πλέγμα, με δύο παραδείγματα και έλεγχο του δεύτερου με συντεταγμένες.
- 28: Ο τύπος του Faulhaber για το άθροισμα των δυνάμεων των n πρώτων ακεραίων, οι αριθμοί Bernoulli και το παράδειγμα των έκτων δυνάμεων.
- 29: Αν ο p είναι πρώτος, τότε για κάθε ακέραιο a οι αριθμοί aᵖ και a αφήνουν το ίδιο υπόλοιπο στη διαίρεση με το p.
- 30: Βίντεο της εκδήλωσης της 28ης Ιουλίου 1993 για το Τελευταίο Θεώρημα του Fermat, πέντε εβδομάδες μετά την ανακοίνωση του Andrew Wiles.
- 31: Το doodle της Google στις 17 Αυγούστου 2011, η σημείωση του Fermat στο περιθώριο και τα επιτεύγματά του στα μαθηματικά.
- 32: Το κείμενο του ντοκιμαντέρ «The Proof» του NOVA (1997) στα ελληνικά: ο Andrew Wiles και άλλοι μαθηματικοί μιλούν για την απόδειξη.
- 33: Το θεώρημα του Pick σε ένα πολύγωνο με 7 εσωτερικά και 8 συνοριακά σημεία του πλέγματος.
- 34: Εργασία του Σωτήρη Λουρίδα για το πώς η ανάλυση οδηγεί στη λύση ενός προβλήματος, με δύο αποδείξεις του θεωρήματος του Morley.
