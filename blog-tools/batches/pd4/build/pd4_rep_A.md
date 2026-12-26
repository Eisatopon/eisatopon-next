# pd4 group A: posts 0–16 (3, 12, 14 already deleted)

## 0 — κέικ και 0,333
OLD:
```
alt="Το Παράδοξο του Κέικ"
```
NEW:
```
alt="Συνομιλία σε κινητό στα αγγλικά: ένα κέικ κόβεται σε 3 κομμάτια των 0,333, το σύνολο βγαίνει 0,999 και το 0,001 που λείπει «έμεινε στο μαχαίρι»"
```
Evidence: Image 00_00 viewed; the old alt only repeated the title.

OLD:
```
</article>
```
NEW:
```
<p>Στη συνομιλία της εικόνας (στα αγγλικά) ο ένας ρωτά: «Αν κόψω ένα κέικ σε 3 κομμάτια, κάθε κομμάτι είναι 0,333 του κέικ, σωστά;». Ο άλλος συμφωνεί. «Τρεις φορές το 0,333 κάνει 0,999. Πού πήγε το 0,001;» «Θα το βρεις πάνω στο μαχαίρι.»</p>
<p><strong>Πού είναι το λάθος;</strong> Αν τα κομμάτια είναι ίσα, το καθένα είναι ακριβώς \(\frac13\) του κέικ και όχι \(0{,}333\). Το \(0{,}333\) είναι στρογγυλοποίηση και είναι μικρότερο από το \(\frac13\):</p>
<div style="text-align: center;">\[\frac13-\frac{333}{1000}=\frac{1}{3000}.\]</div>
<p>Στα τρία κομμάτια η διαφορά γίνεται \(3\cdot\frac{1}{3000}=\frac{1}{1000}=0{,}001\), δηλαδή όσο ακριβώς «λείπει». Κανένα ψίχουλο δεν χάθηκε. Με τα άπειρα δεκαδικά ψηφία, \(\frac13=0{,}333\ldots\) και \(3\cdot0{,}333\ldots=0{,}999\ldots=1\).</p>
</article>
```
Evidence: Post was only a picture with English text. Python Fraction: 1/3−333/1000 = 1/3000; 1−3·333/1000 = 1/1000. 0,999…=1: geometric series 0,9/(1−0,1)=1 (also pd1#10).

## 1 — τρίγωνο 10×12 με τρύπα
OLD:
```
alt="Μια τρύπα έκπληξη"
```
NEW:
```
alt="Τα ίδια έξι κομμάτια σε δύο τρίγωνα με βάση 10 και ύψος 12: στο δεύτερο μένει ένα κόκκινο ορθογώνιο κενό 2 επί 1"
```
Evidence: Image 01_00 viewed and measured on its grid (33 px per unit): base 330/33=10, height 394/33≈12, red gap 66×33 px = 2×1.

OLD:
```
</article>
```
NEW:
```
<p><strong>Η εξήγηση.</strong> Κανένα από τα δύο μεγάλα σχήματα δεν είναι πραγματικό τρίγωνο. Μετρώντας στο πλέγμα, βρίσκουμε δύο ορθογώνια τρίγωνα με κάθετες \(2\) και \(5\) και δύο με κάθετες \(3\) και \(7\). Οι υποτείνουσές τους έχουν διαφορετικές κλίσεις:</p>
<div style="text-align: center;">\[\frac52=2{,}5\qquad\text{και}\qquad\frac73=2{,}333\ldots\]</div>
<p>Άρα οι πλάγιες πλευρές των μεγάλων σχημάτων είναι ελαφρά τεθλασμένες. Ένα κανονικό τρίγωνο με βάση \(10\) και ύψος \(12\) θα είχε πλευρές με κλίση \(\frac{12}{5}=2{,}4\) και εμβαδόν \(60\). Ας προσθέσουμε όμως τα κομμάτια:</p>
<ul>
<li>Στο αριστερό σχήμα τα μικρά τρίγωνα είναι επάνω και το μεσαίο ορθογώνιο είναι \(4\times7\): συνολικά \(10+21+28=59\).</li>
<li>Στο δεξί τα μεγάλα τρίγωνα είναι επάνω και το μεσαίο ορθογώνιο είναι \(6\times5\): το περίγραμμα περικλείει \(10+21+30=61\).</li>
</ul>
<p>Το αριστερό σχήμα είναι κατά \(1\) μικρότερο από το τρίγωνο και το δεξί κατά \(1\) μεγαλύτερο. Η διαφορά, \(61-59=2\), είναι ακριβώς το εμβαδόν του κόκκινου ορθογωνίου \(2\times1\).</p>
</article>
```
Evidence: No resolution in the post. Python: slopes 2.5, 2.3333, 2.4; left 59, right 61, true triangle 60. Pieces measured on image 01_00: left picture: top triangles 2×5 (y 12→176 px), sides 3×7, middle 4×7; right: top 3×7, sides 2×5, middle 6×5 with gap 2×1. Same principle as pd1#3 (Curry).

## 2 — δέκα παράδοξα (μετάφραση στα ελληνικά)
OLD:
```
alt="10 Brilliant paradoxes from the history of Physics and Mathematics"
```
NEW:
```
alt="Αφίσα στα αγγλικά με τίτλο Paradoxes in Physics and Mathematics και κατάλογο δέκα παραδόξων, από τα παράδοξα του Ζήνωνα ως το παράδοξο του παππού"
```
Evidence: Image 02_00 viewed: list of the same ten paradoxes.

OLD:
```
<b>Zeno’s paradoxes:</b> A series of paradoxes that challenge the notions of motion, space, and time. One of them is the dichotomy paradox, which states that in order to reach a destination, one must first reach the halfway point, then the halfway point of the remaining distance, and so on, implying that motion is impossible.
```
NEW:
```
<b>Παράδοξα του Ζήνωνα:</b> Μια ομάδα επιχειρημάτων που αμφισβητούν τις έννοιες της κίνησης, του χώρου και του χρόνου. Στο παράδοξο της διχοτομίας, για να φτάσουμε σε έναν προορισμό πρέπει πρώτα να φτάσουμε στη μέση της διαδρομής, ύστερα στη μέση της υπόλοιπης και ούτω καθεξής, οπότε η κίνηση μοιάζει αδύνατη. Η συνηθισμένη μαθηματική απάντηση είναι ότι τα άπειρα τμήματα έχουν πεπερασμένο άθροισμα: \(\frac12+\frac14+\frac18+\cdots=1\).
```
Evidence: Translation; sum of 1/2^k from k=1 equals 1.

OLD:
```
<b>Russell’s paradox:</b> A paradox that arises from the naive set theory, which allows the construction of a set of all sets that do not contain themselves. The paradox is whether this set contains itself or not. If it does, then it does not belong to the set by definition. If it does not, then it belongs to the set by definition.
```
NEW:
```
<b>Παράδοξο του Russell:</b> Στην «αφελή» θεωρία συνόλων μπορούμε να ορίσουμε το σύνολο όλων των συνόλων που δεν περιέχουν τον εαυτό τους. Περιέχει αυτό το σύνολο τον εαυτό του; Αν ναι, τότε από τον ορισμό του δεν τον περιέχει. Αν όχι, τότε από τον ορισμό του τον περιέχει.
```
Evidence: Greek translation of the English paragraph (the post was entirely in English); content of the paradox checked, statement unchanged.

OLD:
```
<b>The barber paradox:</b> A variation of Russell’s paradox, which involves a male barber who shaves all and only those men who do not shave themselves. The paradox is whether the barber shaves himself or not. If he does, then he does not belong to the group of men he shaves. If he does not, then he belongs to the group of men he shaves.
```
NEW:
```
<b>Παράδοξο του κουρέα:</b> Μια παραλλαγή του παραδόξου του Russell. Ένας κουρέας ξυρίζει όλους τους άνδρες που δεν ξυρίζονται μόνοι τους και μόνο αυτούς. Ξυρίζει τον εαυτό του; Αν ναι, δεν ανήκει σε αυτούς που ξυρίζει. Αν όχι, ανήκει σε αυτούς. Συμπέρασμα: τέτοιος κουρέας δεν μπορεί να υπάρχει.
```
Evidence: Translation; logic: S(b,b) ⇔ ¬S(b,b) impossible, so no such barber exists.

OLD:
```
<b>The liar paradox:</b> A paradox that involves a statement that contradicts itself, such as “This sentence is false”. The paradox is whether the statement is true or false. If it is true, then it is false by its own assertion. If it is false, then it is true by its own negation.
```
NEW:
```
<b>Παράδοξο του ψεύτη:</b> Η πρόταση «Αυτή η πρόταση είναι ψευδής» μοιάζει να αναιρεί τον εαυτό της. Αν είναι αληθής, τότε είναι ψευδής, όπως λέει η ίδια. Αν είναι ψευδής, τότε αυτό που λέει ισχύει, άρα είναι αληθής.
```
Evidence: Greek translation of the English paragraph (the post was entirely in English); content of the paradox checked, statement unchanged.

OLD:
```
<b>The sorites paradox: </b>A paradox that involves the vagueness of predicates and the problem of drawing a sharp boundary between two categories. For example, if one grain of sand is not a heap, and adding one grain of sand to a non-heap does not make it a heap, then how many grains of sand are required to make a heap? The paradox is that there seems to be no clear answer to this question.
```
NEW:
```
<b>Παράδοξο του σωρείτη:</b> Αφορά λέξεις χωρίς σαφή όρια. Αν ένας κόκκος άμμου δεν είναι σωρός και αν με την προσθήκη ενός κόκκου κάτι που δεν είναι σωρός δεν γίνεται σωρός, τότε πόσοι κόκκοι χρειάζονται για να γίνει σωρός; Δεν φαίνεται να υπάρχει σαφής απάντηση.
```
Evidence: Greek translation of the English paragraph (the post was entirely in English); content of the paradox checked, statement unchanged.

OLD:
```
<b>The Monty Hall problem:</b> Though not exactly a paradox it is a mathematical problem, rather an interesting one, that involves a game show scenario, where a contestant is given a choice of three doors, behind one of which is a prize and behind the other two are goats. After the contestant picks a door, the host opens one of the other doors that reveals a goat and offers the contestant a chance to switch to the remaining door. The point is that the contestant should always switch, as this doubles their probability of winning the prize from 1/3 to 2/32.
```
NEW:
```
<b>Πρόβλημα του Monty Hall:</b> Δεν είναι ακριβώς παράδοξο, αλλά πρόβλημα πιθανοτήτων με αποτέλεσμα που ξαφνιάζει. Σε ένα τηλεπαιχνίδι ο παίκτης διαλέγει μία από τρεις πόρτες. Πίσω από τη μία υπάρχει ένα δώρο και πίσω από τις άλλες δύο κατσίκες. Ο παρουσιαστής, που ξέρει πού είναι το δώρο, ανοίγει μία από τις άλλες πόρτες που έχει κατσίκα και προτείνει στον παίκτη να αλλάξει επιλογή. Τον συμφέρει να αλλάξει: η πιθανότητα να κερδίσει διπλασιάζεται, από \(\frac13\) σε \(\frac23\).
```
Evidence: The English text had «2/32» instead of 2/3. By Bayes with a host who knows: switch wins 2/3.

OLD:
```
<b>The birthday paradox:</b> Another one from mathematics that seems a little counter-intuitive. It involves the probability of finding two people with the same birthday in a given group. The point is that this probability is much higher than one might expect. For example, in a group of 23 people, there is a 50% chance that two people share a birthday.
```
NEW:
```
<b>Παράδοξο των γενεθλίων:</b> Η πιθανότητα δύο άτομα μιας ομάδας να έχουν γενέθλια την ίδια μέρα είναι πολύ μεγαλύτερη από όσο θα περίμενε κανείς. Σε μια ομάδα 23 ατόμων είναι ήδη λίγο πάνω από 50%.
```
Evidence: Python: 1−∏(365−i)/365 for 23 people = 0.5072972343 (22: 0.4756953077), so slightly above 50%, not exactly.

OLD:
```
<b>The Banach-Tarski paradox:</b> A paradox that involves the axiom of choice and the concept of non-measurable sets in mathematics. The paradox states that it is possible to decompose a solid sphere into a finite number of pieces and reassemble them into two solid spheres of the same size and volume as the original one.
```
NEW:
```
<b>Παράδοξο των Banach και Tarski:</b> Με τη βοήθεια του αξιώματος της επιλογής αποδεικνύεται ότι μια συμπαγής σφαίρα μπορεί να χωριστεί σε πεπερασμένο πλήθος κομματιών, τα οποία ανασυντίθενται σε δύο σφαίρες ίδιες με την αρχική. Τα κομμάτια δεν είναι συνηθισμένα στερεά: δεν μπορούν να έχουν όλα όγκο, γι’ αυτό και δεν παραβιάζεται η διατήρηση του όγκου.
```
Evidence: https://en.wikipedia.org/wiki/Banach%E2%80%93Tarski_paradox : «It can be proven using the axiom of choice, which allows for the construction of non-measurable sets … in this case it is impossible to define the volumes of the considered subsets».

OLD:
```
<b>The twin paradox: </b>A paradox that involves the special theory of relativity and the phenomenon of time dilation. The paradox states that if one twin travels at a high speed in a spaceship and returns to Earth, they will find that their sibling has aged more than them. However, from the perspective of the traveling twin, it is their sibling who has traveled at a high speed and should have aged less.
```
NEW:
```
<b>Παράδοξο των διδύμων:</b> Αφορά τη διαστολή του χρόνου στην ειδική σχετικότητα. Αν ο ένας από δύο διδύμους ταξιδέψει με μεγάλη ταχύτητα σε ένα διαστημόπλοιο και γυρίσει στη Γη, θα βρει τον αδελφό του πιο γερασμένο. Από τη δική του πλευρά, όμως, ο αδελφός ήταν εκείνος που κινούνταν. Γιατί δεν βγαίνει το αντίθετο; Επειδή οι δύο ρόλοι δεν είναι συμμετρικοί: μόνο ο ταξιδιώτης αλλάζει κατεύθυνση για να επιστρέψει.
```
Evidence: Greek translation of the English paragraph (the post was entirely in English); content of the paradox checked, statement unchanged.

OLD:
```
<b>The grandfather paradox:</b> A paradox that involves the concept of time travel and its implications for causality. The paradox states that if one travels back in time and kills their own grandfather before their father or mother is born, then they will prevent their own existence. However, if they do not exist, then they cannot travel back in time and kill their grandfather.
```
NEW:
```
<b>Παράδοξο του παππού:</b> Αφορά το ταξίδι στον χρόνο και την αιτιότητα. Αν κάποιος γυρίσει στο παρελθόν και σκοτώσει τον παππού του πριν γεννηθεί ο γονέας του, τότε δεν θα γεννηθεί ούτε ο ίδιος. Αν όμως δεν γεννηθεί, δεν μπορεί να ταξιδέψει στο παρελθόν και να σκοτώσει τον παππού του.
```
Evidence: Greek translation of the English paragraph (the post was entirely in English); content of the paradox checked, statement unchanged.

## 4 — παράδοξο του παππού
OLD:
```
Μια από τις θεωρίες που επιχειρούν να αποφύγουν το Παράδοξο του Παππού είναι η "ερμηνεία πολλών κόσμων" της κβαντομηχανικής. Σύμφωνα με αυτήν, κάθε πιθανό ιστορικό γεγονός συμβαίνει σε ένα ξεχωριστό, παράλληλο σύμπαν.
```
NEW:
```
Μια ιδέα που επιχειρεί να αποφύγει το Παράδοξο του Παππού στηρίζεται στην «ερμηνεία των πολλών κόσμων» της κβαντομηχανικής. Σύμφωνα με αυτήν, όλα τα δυνατά κβαντικά ενδεχόμενα πραγματοποιούνται, το καθένα σε δικό του, ξεχωριστό κλάδο της ιστορίας.
```
Evidence: https://en.wikipedia.org/wiki/Temporal_paradox : «The many-worlds interpretation (MWI) of quantum physics poses that all possible quantum events can occur in mutually exclusive histories» (quantum events, not «historical events»); it is an interpretation, not a theory made for the paradox.

OLD:
```
Έτσι, ο ταξιδιώτης του χρόνου, με την παρέμβασή του, δεν αλλάζει την "κύρια" χρονική γραμμή αλλά δημιουργεί μια νέα ή επηρεάζει μια προϋπάρχουσα.</div>
```
NEW:
```
Σε μια παραλλαγή της ιδέας, ο ταξιδιώτης φτάνει σε άλλο κλάδο από αυτόν που ξεκίνησε, οπότε η παρέμβασή του δεν αλλάζει το δικό του παρελθόν.</div><div style="text-align: justify;">Μια δεύτερη απάντηση είναι η αρχή της αυτοσυνέπειας του Ρώσου φυσικού Igor Novikov: μπορούν να συμβούν μόνο γεγονότα που δεν οδηγούν σε αντίφαση. Ο ταξιδιώτης ίσως συναντήσει τον παππού του, αλλά κάτι θα εμποδίσει την απόπειρά του, αφού ο ίδιος υπάρχει. Άλλοι πάλι συμπεραίνουν απλώς ότι το ταξίδι στο παρελθόν είναι αδύνατο.</div>
```
Evidence: https://en.wikipedia.org/wiki/Temporal_paradox : «A variation of this interpretation, called interacting many-worlds, may involve time travelers arriving in a different universe than the one they came from»; «One proposed resolution for this paradox is that a time traveller can do anything that did happen, but cannot do anything that did not happen. Another proposed resolution is simply that time travel is impossible»; section «Novikov self-consistency principle».

OLD:
```
alt="Το Παράδοξο του Παππού: Ένα Διάσημο Πείραμα Σκέψης για το Ταξίδι στον Χρόνο"
```
NEW:
```
alt="Ένας ηλικιωμένος ταξιδιώτης του χρόνου μέσα σε γαλάζια λάμψη συναντά ένα αγόρι δίπλα σε φράχτη αγροκτήματος, κάτω από ένα μεγάλο ρολόι"
```
Evidence: Image 04_00 viewed.

## 5 — «Κάθε κανόνας έχει εξαίρεση»
OLD:
```
Αυτός είναι ένας ενδιαφέρων λογικός προβληματισμός που συχνά αναφέρεται ως το "παράδοξο της εξαίρεσης". Αν δεχτούμε ότι κάθε κανόνας έχει μια εξαίρεση, τότε αυτό δημιουργεί μια αντίφαση όταν το εφαρμόζουμε στον ίδιο τον κανόνα:
```
NEW:
```
Ας το ονομάσουμε «παράδοξο της εξαίρεσης». Αν δεχτούμε ότι κάθε κανόνας έχει μια εξαίρεση, τότε προκύπτει αντίφαση όταν το εφαρμόσουμε στον ίδιο τον κανόνα:
```
Evidence: «Often referred to as» could not be traced (the Wikipedia title «Exception paradox» gives 404 and «List of paradoxes» has no such entry); neutral wording.

OLD:
```
Αυτό σημαίνει ότι πρέπει να υπάρχει τουλάχιστον ένας κανόνας που δεν έχει εξαίρεση.
```
NEW:
```
Αν τον εφαρμόσουμε στον εαυτό του, έχει και αυτός μια εξαίρεση. Εξαίρεσή του είναι ένας κανόνας που δεν έχει εξαίρεση.
```
Evidence: The step was a non sequitur («every rule has an exception» does not directly «mean» that a rule without exception exists); it follows only by self-application. Logic, checked by enumeration in Python over all worlds with 0–3 other rules (each with/without exception): rule R = «every rule has an exception», R has an exception iff R is false. Consistent worlds all have R false and at least one rule without exception; no world has R true. So R is refuted (self-refuting), but «R false» is consistent, unlike the Liar.

OLD:
```
<strong>Εξαίρεση</strong>: Υπάρχει ένας κανόνας που δεν έχει εξαίρεση.
```
NEW:
```
<strong>Εξαίρεση</strong>: Υπάρχει λοιπόν ένας κανόνας που δεν έχει εξαίρεση.
```
Evidence: Connects the two steps.

OLD:
```
Η λογική αυτή οδηγεί σε ένα αδιέξοδο ή παράδοξο, καθώς ο κανόνας δεν μπορεί να ισχύει και να μην ισχύει ταυτόχρονα.
```
NEW:
```
Η υπόθεση ότι ο κανόνας ισχύει οδηγεί σε αντίφαση, άρα ο κανόνας είναι ψευδής. Εδώ όμως το αδιέξοδο τελειώνει: αν είναι ψευδής, τότε απλώς υπάρχει κάποιος κανόνας χωρίς καμία εξαίρεση, και αυτό δεν αντιφάσκει με τίποτα.
```
Evidence: Logic, checked by enumeration in Python over all worlds with 0–3 other rules (each with/without exception): rule R = «every rule has an exception», R has an exception iff R is false. Consistent worlds all have R false and at least one rule without exception; no world has R true. So R is refuted (self-refuting), but «R false» is consistent, unlike the Liar.

OLD:
```
Τέτοιες προτάσεις, όπως και άλλα γνωστά παράδοξα (π.χ. το Παράδοξο του Ψεύτη: "Αυτή η πρόταση είναι ψευδής"), συχνά δημιουργούν αντιφάσεις.
```
NEW:
```
Διαφέρει όμως από το Παράδοξο του Ψεύτη («Αυτή η πρόταση είναι ψευδής»), που καταλήγει σε αντίφαση είτε το θεωρήσουμε αληθές είτε ψευδές. Ο κανόνας της εξαίρεσης αναιρεί απλώς τον εαυτό του.
```
Evidence: The post put it on a par with the Liar. Logic, checked by enumeration in Python over all worlds with 0–3 other rules (each with/without exception): rule R = «every rule has an exception», R has an exception iff R is false. Consistent worlds all have R false and at least one rule without exception; no world has R true. So R is refuted (self-refuting), but «R false» is consistent, unlike the Liar.

OLD:
```
<strong>Αποδοχή της αντίφασης</strong>:
```
NEW:
```
<strong>Απόρριψη του κανόνα</strong>:
```
Evidence: Its text describes rejecting the rule, not accepting the contradiction.

OLD:
```
Μπορεί κάποιος να αποδεχτεί ότι ο κανόνας "κάθε κανόνας έχει εξαίρεση" είναι αυτοαναφορικά αντιφατικός και άρα δεν μπορεί να ισχύει απολύτως.
```
NEW:
```
Η πιο απλή απάντηση: ο κανόνας «κάθε κανόνας έχει εξαίρεση» αναιρεί τον εαυτό του, άρα δεν ισχύει. Υπάρχουν κανόνες χωρίς εξαιρέσεις.
```
Evidence: Logic, checked by enumeration in Python over all worlds with 0–3 other rules (each with/without exception): rule R = «every rule has an exception», R has an exception iff R is false. Consistent worlds all have R false and at least one rule without exception; no world has R true. So R is refuted (self-refuting), but «R false» is consistent, unlike the Liar.

OLD:
```
Δηλαδή, υπάρχουν κάποιοι κανόνες που δεν έχουν εξαιρέσεις, αλλά αυτός ο συγκεκριμένος κανόνας εξαιρείται από τον ορισμό του.
```
NEW:
```
Δηλαδή, κάθε <em>άλλος</em> κανόνας έχει εξαίρεση, και αυτός είναι ο μόνος που δεν έχει. Έτσι διατυπωμένος, δεν οδηγεί σε αντίφαση.
```
Evidence: The old sentence did not restrict the rule. Restricted rule R′ = «every rule other than R′ has an exception» is satisfiable: all others with exceptions, R′ true without exception.

OLD:
```
αλλά μας δείχνει τα όρια της λογικής και της γλώσσας. Αυτοαναφορικές προτάσεις, όπως αυτή, συχνά αποκαλύπτουν
```
NEW:
```
αλλά μας δείχνει πόσο εύκολα μια γενική πρόταση στρέφεται εναντίον του εαυτού της. Αυτοαναφορικές προτάσεις, όπως αυτή, αποκαλύπτουν
```
Evidence: Overstated: a simple reductio does not show «the limits of logic».

OLD:
```
Εν κατακλείδι, το "παράδοξο της εξαίρεσης" μας προκαλεί να εξετάσουμε την ουσία της λογικής και της γλώσσας και να αναγνωρίσουμε πότε μια φαινομενικά απλή πρόταση μπορεί να κρύβει βαθύτερες αντιφάσεις.
```
NEW:
```
Το «παράδοξο της εξαίρεσης» μας θυμίζει ότι μια φαινομενικά απλή πρόταση μπορεί να κρύβει αντίφαση.
```
Evidence: Same overstatement, shortened.

OLD:
```
alt="Η Εξαίρεση που Αμφισβητεί τον Κανόνα: Ένα Παράδοξο Λογικής"
```
NEW:
```
alt="Κύλινδροι χαρτιού με τις λέξεις Rule και Exception γύρω από ένα φωτεινό φύλλο με τη φράση «Κάθε κανόνας έχει μια εξαίρεση» στα αγγλικά"
```
Evidence: Image 05_00 viewed.

## 6 — τρία κουτιά του Bertrand
OLD:
```
src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh8pUlyXI826EQK9dSgjo3B4NZan3RO8kN9tfNRhQJn5dTdmMPWCIbM4kzBtKfmGXN2HlQYwL6L9TAyO0YPBx5u_jWi5totY9jMfdSj3pumnaO1OPsq-qTPwoNYag9MrL3g0nitwW8VY9xzdX3cT_3haBeOv47LEztT1BeVAcwn2q6PVQNvBvJadCqvcp1c/s1600/a6dfc78a-fdc7-49ec-8df6-355c38b62897.webp"
```
NEW:
```
src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjUoE_yT8HZzAzCgNjBjk6kBzg-jgXLrsC41lbyvzd578bBeRcUtdK_x9Tl0NOp8HZBNQB2D2OdH6LWlibENH5buIwmXsbur7t2GD6gs6nVTyeHNLXkC_bzxzybiyWew8WMDd6CO_RqrhdxPvBWt8Lf2O9CtHjtJy17p1U-UbuFypcZVCDtGxEDCyxPt7DR/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png"
```
Evidence: The picture of #6 is a generated image that contradicts the text (all drawers show coins with the number 2, no gold/silver). The picture of #21 (21_00, viewed) shows exactly the three boxes: gold-gold, gold-silver, silver-silver. It is on blogger.googleusercontent.com; #21 itself goes (see DUP).

OLD:
```
href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh8pUlyXI826EQK9dSgjo3B4NZan3RO8kN9tfNRhQJn5dTdmMPWCIbM4kzBtKfmGXN2HlQYwL6L9TAyO0YPBx5u_jWi5totY9jMfdSj3pumnaO1OPsq-qTPwoNYag9MrL3g0nitwW8VY9xzdX3cT_3haBeOv47LEztT1BeVAcwn2q6PVQNvBvJadCqvcp1c/s1024/a6dfc78a-fdc7-49ec-8df6-355c38b62897.webp"
```
NEW:
```
href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjUoE_yT8HZzAzCgNjBjk6kBzg-jgXLrsC41lbyvzd578bBeRcUtdK_x9Tl0NOp8HZBNQB2D2OdH6LWlibENH5buIwmXsbur7t2GD6gs6nVTyeHNLXkC_bzxzybiyWew8WMDd6CO_RqrhdxPvBWt8Lf2O9CtHjtJy17p1U-UbuFypcZVCDtGxEDCyxPt7DR/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png"
```
Evidence: Link of the same picture.

OLD:
```
data-original-height="1024" data-original-width="1024"
```
NEW:
```
data-original-height="210" data-original-width="400"
```
Evidence: Size of the new picture (21_00: 400×210).

OLD:
```
width:560px;
```
NEW:
```
width:400px;
```
Evidence: Size of the new picture.

OLD:
```
alt="Γιατί Όλοι Παρεξηγούν τη Λύση στο Παράδοξο των Τριών Κουτιών του Τζόζεφ Μπέρτραντ"
```
NEW:
```
alt="Τρία κουτιά με δύο συρτάρια: το πρώτο με δύο χρυσά νομίσματα, το δεύτερο με ένα χρυσό και ένα ασημένιο, το τρίτο με δύο ασημένια"
```
Evidence: Image 21_00 viewed.

OLD:
```
Το ένα κουτί (AA) περιέχει δύο χρυσά νομίσματα.
```
NEW:
```
Το ένα κουτί (ΧΧ) περιέχει δύο χρυσά νομίσματα.
```
Evidence: Labels: «AA» for two gold and «GG» for two silver coins are misleading (G = gold in the usual notation GG/SS/GS, https://en.wikipedia.org/wiki/Bertrand%27s_box_paradox ; in Greek Α reads «ασημένιο»). Changed everywhere to Χ = χρυσό, Α = ασημένιο.

OLD:
```
Το δεύτερο (GG) περιέχει δύο ασημένια.
```
NEW:
```
Το δεύτερο (ΑΑ) περιέχει δύο ασημένια.
```
Evidence: Same relabelling.

OLD:
```
Το τρίτο (AG) περιέχει
```
NEW:
```
Το τρίτο (ΧΑ) περιέχει
```
Evidence: Same relabelling.

OLD:
```
Οι περισσότεροι θα υποθέσουν ότι
```
NEW:
```
Πολλοί υποθέτουν ότι
```
Evidence: «The majority» has no source; softened.

OLD:
```
αποκλείουμε το κουτί GG, καθώς
```
NEW:
```
αποκλείουμε το κουτί ΑΑ, καθώς
```
Evidence: Same relabelling.

OLD:
```
Το κουτί AA, όπου και τα δύο
```
NEW:
```
Το κουτί ΧΧ, όπου και τα δύο
```
Evidence: Same relabelling.

OLD:
```
Το κουτί AG, όπου μόνο
```
NEW:
```
Το κουτί ΧΑ, όπου μόνο
```
Evidence: Same relabelling.

OLD:
```
Αν επιλέξουμε το κουτί AA, η πιθανότητα
```
NEW:
```
Αν επιλέξουμε το κουτί ΧΧ, η πιθανότητα
```
Evidence: Same relabelling.

OLD:
```
ενώ αν επιλέξουμε το AG, η πιθανότητα
```
NEW:
```
ενώ αν επιλέξουμε το ΧΑ, η πιθανότητα
```
Evidence: Same relabelling.

OLD:
```
να έχουμε επιλέξει το κουτί AA αυξάνεται
```
NEW:
```
να έχουμε επιλέξει το κουτί ΧΧ αυξάνεται
```
Evidence: Same relabelling.

OLD:
```
Από τα τρία πιθανά σενάρια, το ένα σχετίζεται με το κουτί AG (1/3) και τα δύο με το κουτί AA (2/3), καθώς κάθε συρτάρι του AA είναι ισοπίθανο να επιλεγεί.
```
NEW:
```
Υπάρχουν συνολικά τρία χρυσά νομίσματα, και το καθένα είναι εξίσου πιθανό να είναι αυτό που βρήκαμε. Τα δύο βρίσκονται στο κουτί ΧΧ και μόνο το ένα στο κουτί ΧΑ.
```
Evidence: The sentence was unclear («three scenarios … each drawer of AA equally likely»). Three gold coins, each with probability 1/3·1/2=1/6.

OLD:
```
<p style="text-align: justify;">Συνεπώς, αν βρούμε χρυσό, η πιθανότητα το άλλο συρτάρι να περιέχει επίσης χρυσό είναι <strong>2/3</strong>.</p>
```
NEW:
```
<p style="text-align: justify;">Συνεπώς, αν βρούμε χρυσό, η πιθανότητα το άλλο συρτάρι να περιέχει επίσης χρυσό είναι <strong>2/3</strong>. Το ίδιο δίνει και ο τύπος του Bayes:</p>
<div style="text-align: center;">\[\frac{\frac13\cdot1}{\frac13\cdot1+\frac13\cdot\frac12+\frac13\cdot0}=\frac23.\]</div>
```
Evidence: Python: Fraction gives 2/3; simulation of 600 000 draws gives 0.6679.

## 7 — σοκολάτα 3×5 (κινούμενη εικόνα)
OLD:
```
alt="Χμ, κάτι περίεργο συμβαίνει εδώ!"
```
NEW:
```
alt="Κινούμενη εικόνα: μια σοκολάτα με 15 κομμάτια, ένα από αυτά καφέ, ξαναστήνεται, το καφέ κομμάτι βγαίνει έξω και μένουν πάλι 15 κομμάτια"
```
Evidence: GIF viewed: 534 frames, sampled across the whole length.

OLD:
```
</article>
```
NEW:
```
<p>Στην αρχή η σοκολάτα έχει \(5\) σειρές των \(3\), δηλαδή \(15\) κομμάτια: \(14\) λευκά και \(1\) καφέ. Τα κομμάτια ξαναστήνονται σε τετράγωνο \(4\times4\), το καφέ βγαίνει έξω, και τα υπόλοιπα σχηματίζουν πάλι μια σοκολάτα \(3\times5\), ολόκληρη λευκή. Πώς περίσσεψε ένα κομμάτι;</p>
<h3>Η εξήγηση</h3>
<p>Αρκεί να μετρήσουμε. Ένα τετράγωνο \(4\times4\) χρειάζεται \(16\) κομμάτια, ενώ η σοκολάτα είχε \(15\). Κάπου στη διαδρομή μπήκε λοιπόν ένα επιπλέον:</p>
<div style="text-align: center;">\[15+1=16=4\cdot4\]\[16-1=15=3\cdot5\]</div>
<p>Το επιπλέον κομμάτι φαίνεται από την αρχή: μια λευκή άκρη του ξεπροβάλλει στο δεξί όριο της εικόνας. Το χέρι το φέρνει στη θέση του την ώρα που σκεπάζει τη δεύτερη από κάτω σειρά του τετραγώνου. Δεν πρόκειται λοιπόν για γεωμετρικό τέχνασμα με λοξές τομές, όπως στο γνωστό κόλπο με τη «σοκολάτα που δεν τελειώνει», αλλά για ταχυδακτυλουργία.</p>
</article>
```
Evidence: No text in the post. All counts read from the frames of the original GIF (534 frames): frame 0: 3×5=15 pieces (1 brown) and a white edge at the right border (x≈318, y≈270); frame 228: 9 in the upper block + 2 + 4 = 15; frames 234–262: the right hand covers the second row; frame 266: 3+3+2 above + 4+4 below = 16, and the edge at the right border is gone (frames 300, 533); frames 340–430: 4×4 with the brown one, which is then taken out; frame 533: 3×5 all white. Different trick from pd1#6 (animated bar with slanted cut), so both stay.

## 8 — παράδοξο του Ehrenfest
OLD:
```
alt="Παράδοξο Ehrenfest: Οι Περιφέρειες των Κύκλων Δεν Είναι Πάντα Ίσες!"
```
NEW:
```
alt="Διακοσμητική εικόνα: χρωματιστοί κυκλικοί δίσκοι με σχήματα και σύμβολα που μοιάζουν με μαθηματικά"
```
Evidence: Image 08_00 viewed: generated picture (mark GROK) with meaningless pseudo-formulas; decorative.

OLD:
```
<b>### Η Περιφέρεια των Κύκλων: Μια Διαχρονική Σταθερά&nbsp;</b>
```
NEW:
```
<b>Η περιφέρεια του κύκλου</b>
```
Evidence: Markdown residue «###».

OLD:
```
Αυτή η εξίσωση υπήρξε θεμέλιος λίθος της γεωμετρίας από την εποχή των αρχαίων πολιτισμών, όπως των Αιγυπτίων και των Κινέζων, ενώ ο Αρχιμήδης τον 3ο αιώνα π.Χ. υπολόγισε την τιμή του \( \pi \) με εξαιρετική ακρίβεια. Κατά τον 18ο αιώνα, οι μαθηματικοί απέδειξαν ότι το \( \pi \) είναι άρρητος αριθμός, με άπειρη μη περιοδική δεκαδική επέκταση.
```
NEW:
```
Προσεγγίσεις του \( \pi \) χρησιμοποιούσαν ήδη οι Βαβυλώνιοι και οι Αιγύπτιοι. Τον 3ο αιώνα π.Χ. ο Αρχιμήδης απέδειξε ότι \( \frac{223}{71}\lt\pi\lt\frac{22}{7} \). Τον 18ο αιώνα ο Johann Heinrich Lambert απέδειξε ότι το \( \pi \) είναι άρρητος αριθμός, δηλαδή έχει άπειρα δεκαδικά ψηφία που δεν επαναλαμβάνονται περιοδικά.
```
Evidence: https://en.wikipedia.org/wiki/Pi : Babylonian tablet 1900–1600 BCE treats π as 25/8; Rhind papyrus (16/9)²; Archimedes «proved that 223/71 < π < 22/7»; «Lambert in 1768 proved that π is irrational» (another reference there: 1761). Python: 3.140845…, 3.142857….

OLD:
```
\( 2\pi \times 0,5 = 3,14 \)
```
NEW:
```
\( 2\pi \cdot 0{,}5 \approx 3{,}14 \)
```
Evidence: Python: 3.1416, so ≈, not =.

OLD:
```
\( 2\pi \times 50 = 314,16 \) μέτρα. Ωστόσο, η θεμελιώδης αυτή εξίσωση παύει να ισχύει υπό συγκεκριμένες συνθήκες, όπως στην περίπτωση περιστροφής ενός κύκλου με ταχύτητες που προσεγγίζουν την ταχύτητα του φωτός.
```
NEW:
```
\( 2\pi \cdot 50 \approx 314{,}16 \) μέτρα.</div><div style="text-align: justify;">Στην ευκλείδεια γεωμετρία η εξίσωση ισχύει πάντα. Τι γίνεται όμως αν μετράμε την περιφέρεια ενός δίσκου ενώ γυρίζουμε μαζί του, με ταχύτητα κοντά σε αυτή του φωτός;
```
Evidence: Python: 314.1593 (≈). C=2πr is a theorem of Euclidean geometry and does not «cease to hold»; what changes is the geometry of the measurements on the disc (https://en.wikipedia.org/wiki/Ehrenfest_paradox: «geometry is non-Euclidean for rotating observers»).

OLD:
```
## Τι Είναι το Παράδοξο Ehrenfest;&nbsp;
```
NEW:
```
Τι είναι το παράδοξο του Ehrenfest;
```
Evidence: Markdown residue «##».

OLD:
```
<a href="## Παράδοξο Ehrenfest: Οι Περιφέρειες των Κύκλων Δεν Είναι Πάντα Ίσες! ">Paul Ehrenfest</a>
```
NEW:
```
<a href="https://en.wikipedia.org/wiki/Paul_Ehrenfest">Paul Ehrenfest</a>
```
Evidence: The href was the title of the post (broken link). https://en.wikipedia.org/wiki/Paul_Ehrenfest : «was an Austrian theoretical physicist», fetched 200.

OLD:
```
η διάσταση ενός αντικειμένου κατά την κατεύθυνση της κίνησης συρρικνώνεται όταν πλησιάζει την ταχύτητα του φωτός.
```
NEW:
```
ένα αντικείμενο που κινείται ως προς εμάς με ταχύτητα \(v\) το μετράμε κοντύτερο κατά την κατεύθυνση της κίνησης, κατά τον παράγοντα \(\sqrt{1-v^2/c^2}\). Το φαινόμενο γίνεται αισθητό όταν η \(v\) πλησιάζει την ταχύτητα \(c\) του φωτός.
```
Evidence: Contraction exists at every speed, factor sqrt(1−v²/c²): https://en.wikipedia.org/wiki/Ehrenfest_paradox «will undergo Lorentz contraction by a factor of sqrt(1−(ωR)²/c²)».

OLD:
```
Στην περίπτωση ενός περιστρεφόμενου κύκλου: - Η ακτίνα, που είναι κάθετη στη διεύθυνση της κίνησης, παραμένει αμετάβλητη. - Η περιφέρεια, όμως, η οποία αποτελείται από τμήματα παράλληλα στη διεύθυνση της κίνησης, συρρικνώνεται. Έτσι, η κλασική σχέση \( C = 2\pi r \) δεν ισχύει πλέον.
```
NEW:
```
Ας φανταστούμε έναν τελείως άκαμπτο δίσκο που αρχίζει να περιστρέφεται. Η ακτίνα του είναι κάθετη στην κίνηση, άρα θα έπρεπε να μείνει αμετάβλητη. Η περιφέρεια όμως είναι παράλληλη στην κίνηση, άρα θα έπρεπε να μικρύνει. Τα δύο μαζί αντιφάσκουν με τη σχέση \( C = 2\pi r \), και αυτό είναι το παράδοξο.
```
Evidence: Inline markdown list; and the contraction was asserted as fact, while it is the contradiction itself: https://en.wikipedia.org/wiki/Ehrenfest_paradox «This leads to the contradiction that R = R0 and R < R0».

OLD:
```
<b>### Ανάλυση του Παραδόξου&nbsp;</b>
```
NEW:
```
<b>Ανάλυση του παραδόξου</b>
```
Evidence: Markdown residue.

OLD:
```
<b>**Ο Παρατηρητής Έξω από τον Κύκλο**:&nbsp;</b>
```
NEW:
```
<b>Ο παρατηρητής έξω από τον δίσκο</b>
```
Evidence: Markdown residue «**».

OLD:
```
Ένας παρατηρητής που βρίσκεται ακίνητος παρατηρεί ότι οι ράβδοι μέτρησης που τοποθετούνται κατά μήκος της περιφέρειας του περιστρεφόμενου κύκλου κονταίνουν λόγω της συστολής του μήκους. Καθώς δημιουργούνται κενά ανάμεσα στις ράβδους, απαιτείται η προσθήκη περισσότερων ράβδων για να καλυφθεί η περιφέρεια.
```
NEW:
```
Για έναν ακίνητο παρατηρητή ο κύκλος που διαγράφει η άκρη του δίσκου έχει περιφέρεια \(2\pi r\), όπως πάντα. Οι μικρές ράβδοι μέτρησης όμως που κινούνται μαζί με την άκρη είναι γι’ αυτόν κοντύτερες. Άρα χωρούν περισσότερες γύρω από τον δίσκο.
```
Evidence: The old text left out that for the outside observer the circle remains Euclidean (C=2πr). https://en.wikipedia.org/wiki/Ehrenfest_paradox : «because rulers moving parallel to their length axis appear shorter as measured by static observers, the disk-riding observers can fit more smaller rulers of a given length around the circumference».

OLD:
```
<b>**Ο Παρατηρητής που Περιστρέφεται με τον Κύκλο**:&nbsp;</b>
```
NEW:
```
<b>Ο παρατηρητής που περιστρέφεται με τον δίσκο</b>
```
Evidence: Markdown residue.

OLD:
```
Ο παρατηρητής που περιστρέφεται μαζί με τον κύκλο δεν παρατηρεί καμία συστολή στις ράβδους μέτρησης. Ωστόσο, αντιλαμβάνεται τα κενά που δημιουργούνται ανάμεσα στις ράβδους, γεγονός που τον οδηγεί στο συμπέρασμα ότι η περιφέρεια φαίνεται μεγαλύτερη από ό,τι θα προέβλεπε η Ευκλείδεια γεωμετρία. Έτσι, προκύπτει μια "μη-Ευκλείδεια" γεωμετρία στην άκρη του κύκλου.
```
NEW:
```
Αυτός βλέπει τις ράβδους με το κανονικό τους μήκος και απλώς τις μετρά. Αφού χωρούν περισσότερες, βρίσκει περιφέρεια <em>μεγαλύτερη</em> από \(2\pi r\):</div><div style="text-align: center;">\[C'=\frac{2\pi r}{\sqrt{1-v^2/c^2}}.\]</div><div style="text-align: justify;">Για παράδειγμα, αν η άκρη κινείται με \(v=0{,}6c\), τότε \(C'=1{,}25\cdot2\pi r\). Για τους παρατηρητές του δίσκου, λοιπόν, η γεωμετρία δεν είναι ευκλείδεια. Αυτό το συμπέρασμα του Αϊνστάιν έπαιξε ρόλο στον δρόμο του προς τη γενική σχετικότητα.
```
Evidence: https://en.wikipedia.org/wiki/Ehrenfest_paradox : «a disk-riding observer will measure a circumference C′ = 2πR/√(1−v²/c²)»; «This indicates that geometry is non-Euclidean for rotating observers, and was important for Einstein's development of general relativity». Python: γ(0.6)=1.25.

OLD:
```
<b>### Το Παράδοξο Ehrenfest και η Φυσική των Στερεών Σωμάτων&nbsp;</b>
```
NEW:
```
<b>Το παράδοξο και τα άκαμπτα σώματα</b>
```
Evidence: Markdown residue.

OLD:
```
Καθώς η περιφέρεια ενός περιστρεφόμενου κύκλου συρρικνώνεται, η ακτίνα του παραμένει σταθερή, οδηγώντας σε παραμορφώσεις που δεν επιτρέπουν στο σώμα να παραμείνει φυσικά σταθερό.
```
NEW:
```
Ένας δίσκος δεν μπορεί να περάσει από την ηρεμία στην περιστροφή χωρίς να παραμορφωθεί: κάποια μέρη του πρέπει να τεντωθούν ή να συμπιεστούν. Έτσι λύνεται η αντίφαση, αφού ο τελείως άκαμπτος δίσκος της υπόθεσης δεν υπάρχει.
```
Evidence: https://en.wikipedia.org/wiki/Ehrenfest_paradox : «According to special relativity an object cannot be spun up from a non-rotating state while maintaining Born rigidity».

OLD:
```
Στην πράξη, οι φυγόκεντρες δυνάμεις που ασκούνται κατά την περιστροφή προκαλούν τη διάλυση του σώματος, ακόμη και σε ταχύτητες
```
NEW:
```
Στην πράξη, οι φυγόκεντρες δυνάμεις θα διέλυαν έναν δίσκο από συνηθισμένο υλικό σε ταχύτητες
```
Evidence: https://en.wikipedia.org/wiki/Ehrenfest_paradox : «Any rigid object made from real material that is rotating with a transverse velocity close to that material's speed of sound must exceed the point of rupture due to centrifugal force».

OLD:
```
<b>### Συμπέρασμα και Νέα Ερωτήματα&nbsp;</b>
```
NEW:
```
<b>Συμπέρασμα</b>
```
Evidence: Markdown residue.

OLD:
```
Το Παράδοξο Ehrenfest προκαλεί την παραδοσιακή αντίληψη ότι οι γεωμετρικές ιδιότητες των κύκλων παραμένουν αμετάβλητες, ανεξάρτητα από τις συνθήκες. Η επίδραση της Ειδικής Σχετικότητας στη γεωμετρία αποκαλύπτει την ανάγκη για μια βαθύτερη κατανόηση της σχέσης μεταξύ φυσικής και μαθηματικών. Ίσως το \( \pi \) να μην πρέπει να θεωρείται απόλυτα σταθερή, αλλά μια συνάρτηση που εξαρτάται από τις συνθήκες κίνησης.
```
NEW:
```
Ο αριθμός \( \pi \) δεν αλλάζει: είναι μια μαθηματική σταθερά. Αυτό που αλλάζει είναι ο λόγος της περιφέρειας προς τη διάμετρο, όταν τον μετρούν παρατηρητές που γυρίζουν μαζί με τον δίσκο. Για \(v=0{,}6c\) βρίσκουν \(1{,}25\,\pi\approx3{,}927\) αντί για \( \pi \).
```
Evidence: WRONG claim: «π maybe should not be considered constant but a function of the conditions of motion». π is a number; only the measured ratio C′/(2r)=πγ changes. Python: 1.25·π = 3.9269908….

OLD:
```
Μια τέτοια θεώρηση μπορεί να ανοίξει νέους δρόμους στη μελέτη μη-Ευκλείδειων γεωμετριών και στη σύνδεσή τους με τη φυσική υψηλών ταχυτήτων.
```
NEW:
```
Το παράδοξο δείχνει ότι η γεωμετρία που μετράμε στον φυσικό χώρο δεν είναι υποχρεωτικά η ευκλείδεια.
```
Evidence: Speculation built on the wrong sentence about π.

## 9 — παράδοξο της λοταρίας
OLD:
```
alt="The Lottery Paradox: A Logical Contradiction"
```
NEW:
```
alt="Εικονογράφηση: ένας άνδρας κάθεται μπροστά σε έναν τοίχο από λαχεία, κάτω από την επιγραφή The Lottery Paradox"
```
Evidence: Image 09_00 viewed (the sign is misspelt «LOTTERYY PRADOXX»).

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Tap the image and dive into the Lottery Paradox audio explanation.</div>
```
NEW:
```
<p>Μια δίκαιη λοταρία έχει \(1000\) λαχνούς και ακριβώς ένας κερδίζει. Ας συμφωνήσουμε ότι είναι λογικό να δεχόμαστε κάθε πρόταση με πιθανότητα πάνω από \(0{,}99\).</p>
<p>Ο λαχνός 1 δεν κερδίζει με πιθανότητα \(\frac{999}{1000}=0{,}999\), άρα δεχόμαστε ότι δεν θα κερδίσει. Το ίδιο ισχύει για τον λαχνό 2, για τον λαχνό 3 και για όλους τους άλλους. Αν τα ενώσουμε όλα, δεχόμαστε ότι <em>κανένας</em> λαχνός δεν θα κερδίσει. Ξέρουμε όμως ότι ένας θα κερδίσει. Το παράδοξο αυτό διατύπωσε ο φιλόσοφος Henry E. Kyburg Jr. σε βιβλίο του το 1961.</p>
<p><strong>Πού μπορεί να σπάσει ο συλλογισμός;</strong> Τρεις αρχές φαίνονται εύλογες, αλλά δεν στέκουν μαζί:</p>
<ul>
<li>Δεχόμαστε ό,τι είναι πολύ πιθανό.</li>
<li>Δεν δεχόμαστε προτάσεις που ξέρουμε ότι αντιφάσκουν.</li>
<li>Αν δεχόμαστε δύο προτάσεις χωριστά, τις δεχόμαστε και μαζί.</li>
</ul>
<p>Ο ίδιος ο Kyburg απέρριψε την τρίτη. Πράγματι, η πιθανότητα να ισχύουν πολλές πολύ πιθανές προτάσεις μαζί μπορεί να είναι μικρή, και εδώ είναι \(0\). Άλλοι απορρίπτουν την πρώτη: το «πολύ πιθανό» δεν σημαίνει «αληθές».</p>
<p>Η εικόνα οδηγεί σε ένα αρχείο ήχου (mp3, στο Google Drive) για το παράδοξο.</p>
```
Evidence: The post was one English line inside a separator div. https://en.wikipedia.org/wiki/Lottery_paradox : «Henry E. Kyburg Jr. considering a fair 1,000-ticket lottery that has exactly one winning ticket … greater than 0.99»; Kyburg, «Probability and the Logic of Rational Belief», 1961, p. 197; three principles listed there; «taking the first two principles above seriously and rejecting the last»; «for orthodox probabilists … the first principle is rejected». 999/1000=0.999. Drive link: HTTP 200, title «ttsMP3.com_VoiceText_2024-12-14_12-40-35.mp3».

## 10 — σωρείτης (βίντεο)
OLD:
```
</article>
```
NEW:
```
<p>Ένα εκατομμύριο κόκκοι άμμου είναι σωρός. Αν από έναν σωρό αφαιρέσουμε έναν κόκκο, μένει πάλι σωρός. Με τις δύο αυτές παραδοχές, και αφαιρώντας έναν κόκκο κάθε φορά, φτάνουμε στο συμπέρασμα ότι και ένας μόνο κόκκος είναι σωρός. Πού έγινε το λάθος;</p>
<p>Το παράδοξο του σωρείτη αποδίδεται συνήθως στον Ευβουλίδη τον Μιλήσιο (4ος αιώνας π.Χ.) και πήρε το όνομά του από τη λέξη «σωρός». Η δυσκολία είναι ότι η λέξη δεν έχει σαφές όριο. Κατά μία άποψη, το όριο υπάρχει, αλλά δεν μπορούμε να το γνωρίζουμε. Άλλοι φιλόσοφοι δέχονται ότι υπάρχουν ενδιάμεσες περιπτώσεις, στις οποίες η πρόταση «είναι σωρός» δεν είναι ούτε καθαρά αληθής ούτε καθαρά ψευδής, και αλλάζουν ανάλογα τη λογική. Κοινά αποδεκτή λύση δεν υπάρχει.</p>
<p>Το βίντεο έχει τίτλο «Sorites Paradox» και είναι από το κανάλι EisatoponAI στο YouTube.</p>
</article>
```
Evidence: Post was only the video. oembed 200: title «Sorites Paradox», author «EisatoponAI». https://en.wikipedia.org/wiki/Sorites_paradox (premises 1 and 2 with 1,000,000 grains; σωρείτης from σωρός). https://plato.stanford.edu/entries/sorites-paradox/ : «The Megarian philosopher Eubulides (4th century BC) is usually credited with the first formulation»; «epistemicists think that vagueness is just a form of ignorance: vague terms have sharp boundaries whose locations are hidden from us»; «semantic theories typically introduce special nonclassical logics and/or semantics … (and accommodate the phenomenon of borderline cases)».

## 13 — παράδοξο του Allais
OLD:
```
alt="Το παράδοξο του Allais"
```
NEW:
```
alt="Δύο ζεύγη επιλογών με κομμάτια πίτσας. Πρώτο: 100% ένα κομμάτι ή 89% ένα, 10% τρία, 1% κανένα. Δεύτερο: 11% ένα κομμάτι ή 10% τρία"
```
Evidence: Image 13_00 viewed; numbers 100 / 89-10-1 and 89-11 / 90-10 correct (each sums to 100).

OLD:
```
<div style="text-align: justify;">Το παράδοξο Allais καταδεικνύει ότι τα άτομα σπάνια παίρνουν ορθολογικές αποφάσεις με συνέπεια όταν απαιτείται να το κάνουν αμέσως.&nbsp;</div>
```
NEW:
```
<p>Στην εικόνα έχουμε δύο ξεχωριστές επιλογές, με βραβείο κομμάτια πίτσας (το πράσινο φύλλο σημαίνει ότι δεν παίρνουμε πίτσα):</p>
<ul>
<li><strong>Πρώτη επιλογή.</strong> Ένα κομμάτι στα σίγουρα, ή 89% ένα κομμάτι, 10% τρία κομμάτια και 1% τίποτα.</li>
<li><strong>Δεύτερη επιλογή.</strong> 11% ένα κομμάτι (89% τίποτα), ή 10% τρία κομμάτια (90% τίποτα).</li>
</ul>
<p>Σε πολλά πειράματα οι περισσότεροι διαλέγουν ό,τι δείχνουν τα σημάδια: στην πρώτη το σίγουρο, στη δεύτερη τα τρία κομμάτια. Ο Allais χρησιμοποιούσε χρηματικά ποσά αντί για πίτσα.</p>
```
Evidence: The old sentence («people rarely make rational decisions … when required immediately») is an unsupported generalisation, Allais himself held the choices reasonable, and the picture was never explained. https://en.wikipedia.org/wiki/Allais_paradox : «when presented with a choice between 1A and 1B, most people would choose 1A. Likewise … most people would choose 2B»; «Allais further asserted that both of these preferences could be reasonable»; table with 100 / 89-1-10 and 89-11 / 90-10.

OLD:
```
Το αξίωμα της ανεξαρτησίας της θεωρίας της αναμενόμενης χρησιμότητας, το οποίο απαιτεί ότι οι προτιμήσεις ενός ατόμου δεν πρέπει να αλλάζουν όταν αλλάζουν δύο λαχειοφόροι αγορές σε ίσες αναλογίες, αποδείχθηκε ότι παραβιάστηκε από το παράδοξο.&nbsp;</div>
```
NEW:
```
Ας γράψουμε \(u_0,u_1,u_3\) για την αξία που έχουν για κάποιον τα 0, 1 και 3 κομμάτια. Κατά τη θεωρία της αναμενόμενης χρησιμότητας, η πρώτη προτίμηση σημαίνει</div>
<div style="text-align: center;">\[\begin{aligned}u_1&\gt0{,}89u_1+0{,}10u_3+0{,}01u_0\\ \Rightarrow\;0{,}11u_1&\gt0{,}10u_3+0{,}01u_0\end{aligned}\]</div>
<p>και η δεύτερη</p>
<div style="text-align: center;">\[\begin{aligned}0{,}10u_3+0{,}90u_0&\gt0{,}11u_1+0{,}89u_0\\ \Rightarrow\;0{,}10u_3+0{,}01u_0&\gt0{,}11u_1.\end{aligned}\]</div>
<p>Οι δύο ανισότητες αντιφάσκουν, όποιες κι αν είναι οι αξίες. Οι δύο επιλογές διαφέρουν μόνο σε ένα κοινό μέρος 89%, που στην πρώτη δίνει ένα κομμάτι και στη δεύτερη τίποτα. Σύμφωνα με το αξίωμα της ανεξαρτησίας, αυτό το κοινό μέρος δεν θα έπρεπε να επηρεάζει την προτίμηση. Μια συνηθισμένη εξήγηση είναι ότι η βεβαιότητα μας ελκύει περισσότερο από όσο προβλέπει η θεωρία.</p>
```
Evidence: The contradiction was missing and the sentence was an unreadable translation. Sympy: difference of the first preference = −u0/100+11u1/100−u3/10, of the second = u0/100−11u1/100+u3/10, sum = 0, so both cannot be positive. https://en.wikipedia.org/wiki/Allais_paradox : «equal outcomes added to each of two choices … should have no effect»; «The most common explanation of the Allais paradox is that individuals prefer certainty over a risky outcome».

OLD:
```
Διαβάστε περισσότερα »
```
NEW:
```
Διαβάστε περισσότερα στη Wikipedia (στα αγγλικά)
```
Evidence: Link text says where it goes.

## 15 — Gödel (βίντεο TED-Ed)
OLD:
```
Marcus du Sautoy: Explore Gödel’s Incompleteness Theorem, a discovery which changed what we know about mathematical proofs and statements.
```
NEW:
```
Μπορεί κάθε αληθής πρόταση των μαθηματικών να αποδειχθεί; Το 1931 ο Kurt Gödel δημοσίευσε την απάντηση, και είναι αρνητική. Το πρώτο θεώρημα μη πληρότητας λέει το εξής: αν ένα σύστημα αξιωμάτων δεν οδηγεί σε αντιφάσεις, αν τα αξιώματά του μπορούν να δοθούν με έναν αλγόριθμο και αν αρκεί για τη στοιχειώδη αριθμητική των φυσικών αριθμών, τότε υπάρχουν αληθείς προτάσεις για τους φυσικούς που το σύστημα δεν μπορεί να αποδείξει.
```
Evidence: English sentence → Greek + statement. https://en.wikipedia.org/wiki/G%C3%B6del%27s_incompleteness_theorems : «no consistent system of axioms whose theorems can be listed by an effective procedure (i.e. an algorithm) is capable of proving all truths about the arithmetic of natural numbers»; «published by Kurt Gödel in 1931».

OLD:
```
</article>
```
NEW:
```
<p>Η ιδέα της απόδειξης θυμίζει το παράδοξο του ψεύτη. Ο Gödel κατασκεύασε μια πρόταση που, με κατάλληλη κωδικοποίηση, λέει για τον εαυτό της: «δεν αποδεικνύομαι σε αυτό το σύστημα». Ένα σύστημα που αποδεικνύει μόνο αληθείς προτάσεις δεν μπορεί να την αποδείξει, γιατί τότε θα αποδείκνυε κάτι ψευδές. Άρα αυτό που λέει η πρόταση είναι αληθές.</p>
<p>Το βίντεο του TED-Ed, στα αγγλικά, έχει τίτλο «The paradox at the heart of mathematics: Gödel's Incompleteness Theorem» και το μάθημα είναι του μαθηματικού Marcus du Sautoy.</p>
</article>
```
Evidence: oembed 200: title «The paradox at the heart of mathematics: Gödel's Incompleteness Theorem - Marcus du Sautoy», author «TED-Ed». Sketch of the proof: same Wikipedia article (diagonal argument, Gödel sentence «G is not provable in F»); informal version with a system that proves only truths.

## DUP 11 pd5#23
KEEP pd5#23 (2543240122273575564, https://www.eisatopon.gr/2023/11/arrow.html) / DELETE #11 (7990797905230829183). Both are the same article by Δημήτρης Χριστοφίδης, word for word. pd5#23 also has the introduction and the whole proof; #11 stops with a link «εδώ» to the proof on the author's site and has nothing of its own. No reader comments on either. Note: pd5#23 names only the source («Πηγή: christofides»). The full author name «Του Δημήτρη Χριστοφίδη» stands in #11, so add it to pd5#23 when that batch is edited.

## DUP 16 pd4#27
KEEP pd4#27 (4116857369929501677) / DELETE #16 (7671999103723251682). #16 is a short text (question, replacement of the planks, second ship from the old planks) that is wholly contained in pd4#27, which also has the Plutarch passage and names Hobbes for the second ship. The long pd5#0 has the subject as well. #16 also wrongly says that Plutarch «proposed» the thought experiment: he reported an existing debate (Life of Theseus 23.1), and it presents the second ship without Hobbes (De Corpore, 1655). Its two pictures (cartoon; diagram ship A / ship B) are the only thing of its own; if wanted, the diagram 16_01 can go into pd4#27 at the Hobbes paragraph.

## DUP 21 pd4#6
KEEP pd4#6 (7559857787889810966) / DELETE pd4#21 (209666187807003040). #21 states only the question that #6 states and solves, and its last clause is wrong («να έχουμε επιλέξει το ζεύγος ΑΑ», but ΑΑ is the box with two silver coins; it should be ΧΧ). Its picture is better than that of #6 and is moved there by my edits.

## DUP 48 pd4#4
KEEP pd4#4 (2924056017038260547) / DELETE pd4#48 (8939359187424350951). #48 is the English original (@PhysInHistory) of which #4 is the Greek translation, paragraph for paragraph.

## DUP 46 pd4#1
KEEP pd4#1 (4348346470288408418) / DELETE pd4#46 (4970768854771402307). #46 is a bare picture with no text and an English title: the same figure cut in half (triangles 2×5 and 3×7, height 12, half base 5). Computed: its left half has pieces of area 10,5+5+15=30,5 and the right half 10,5+5+14=29,5, against 30 for a true triangle, so the missing unit is again the two slopes 5/2 and 7/3. #1 now explains exactly this.

## TITLE 0: Κέικ σε τρία κομμάτια των 0,333: Πού πήγε το 0,001 που λείπει;
## TITLE 1: Τρίγωνο με τρύπα: Γιατί τα ίδια κομμάτια αφήνουν κενό όταν αναδιαταχθούν;
## TITLE 2: Δέκα παράδοξα των μαθηματικών και της φυσικής, από τον Ζήνωνα ως τον παππού
## TITLE 4: Το παράδοξο του παππού: Μπορούμε να αλλάξουμε το παρελθόν;
## TITLE 5: «Κάθε κανόνας έχει μια εξαίρεση»: Ισχύει και για τον ίδιο τον κανόνα;
## TITLE 6: Τα τρία κουτιά του Bertrand: Αν βρούμε χρυσό νόμισμα, είναι χρυσό και το άλλο;
## TITLE 7: Σοκολάτα 3×5: Πώς περισσεύει ένα κομμάτι και μένει πάλι ολόκληρη;
## TITLE 8: Το παράδοξο του Ehrenfest: Ποια περιφέρεια έχει ένας δίσκος που περιστρέφεται;
## TITLE 9: Το παράδοξο της λοταρίας: Αν κανένας λαχνός δεν κερδίζει, ποιος κερδίζει;
## TITLE 10: Το παράδοξο του σωρείτη: Πόσοι κόκκοι άμμου κάνουν έναν σωρό;
## TITLE 11: Το παράδοξο του Arrow: Υπάρχει δίκαιο εκλογικό σύστημα χωρίς δικτάτορα;
## TITLE 13: Το παράδοξο του Allais: Πού αντιφάσκουν οι προτιμήσεις μας στο ρίσκο;
## TITLE 15: Θεώρημα μη πληρότητας του Gödel: Αποδεικνύεται κάθε αλήθεια; (βίντεο TED-Ed)
## TITLE 16: Το πλοίο του Θησέα: Αν αλλάξουν όλα τα ξύλα, είναι ακόμη το ίδιο πλοίο;

## DESC
- 0: Αν κάθε τρίτο ενός κέικ είναι 0,333, το σύνολο βγαίνει 0,999. Πού πήγε το 0,001 που λείπει; Η απάντηση με κλάσματα.
- 1: Τα ίδια κομμάτια σχηματίζουν δύο τρίγωνα με βάση 10 και ύψος 12, αλλά το ένα έχει τρύπα. Η εξήγηση βρίσκεται στις κλίσεις των πλευρών.
- 2: Ζήνωνας, Russell, κουρέας, ψεύτης, σωρείτης, Monty Hall, γενέθλια, Banach και Tarski, δίδυμοι, παππούς: δέκα παράδοξα με λίγα λόγια.
- 4: Αν ένας ταξιδιώτης του χρόνου εμποδίσει τον παππού του να αποκτήσει παιδιά, πώς γεννήθηκε ο ίδιος; Το παράδοξο και τρεις απαντήσεις.
- 5: Αν κάθε κανόνας έχει εξαίρεση, τότε έχει και αυτός ο κανόνας. Γιατί η πρόταση αναιρεί τον εαυτό της και σε τι διαφέρει από τον ψεύτη.
- 6: Τρία κουτιά με χρυσά και ασημένια νομίσματα: αν το ένα συρτάρι έχει χρυσό, ποια είναι η πιθανότητα να έχει και το άλλο; Η λύση βήμα βήμα.
- 7: Μια σοκολάτα με 15 κομμάτια ξαναστήνεται, περισσεύει ένα και μένει πάλι ολόκληρη. Το μέτρημα των κομματιών αποκαλύπτει το κόλπο.
- 8: Τι γίνεται με τον τύπο C = 2πr σε έναν δίσκο που γυρίζει σχεδόν με την ταχύτητα του φωτός; Το παράδοξο του 1909 και η εξήγησή του.
- 9: Σε μια λοταρία με 1000 λαχνούς, για κάθε λαχνό είναι λογικό να πιστεύουμε ότι χάνει. Κάποιος όμως κερδίζει. Το παράδοξο του Kyburg.
- 10: Αν από έναν σωρό άμμου αφαιρούμε έναν κόκκο κάθε φορά, πότε παύει να είναι σωρός; Το αρχαίο παράδοξο του σωρείτη, με βίντεο.
- 11: Βουλευτές ζητούν από έναν μαθηματικό ένα δίκαιο εκλογικό σύστημα και οι όροι τους οδηγούν στο παράδοξο του Arrow.
- 13: Δύο επιλογές με κομμάτια πίτσας δείχνουν γιατί οι συνηθισμένες προτιμήσεις μας αντιφάσκουν με την αναμενόμενη χρησιμότητα.
- 15: Τι λέει το πρώτο θεώρημα μη πληρότητας του Gödel και πώς συνδέεται με το παράδοξο του ψεύτη, με βίντεο του TED-Ed.
- 16: Αν αντικατασταθούν ένα ένα όλα τα ξύλα του πλοίου του Θησέα, είναι ακόμη το ίδιο; Και αν τα παλιά ξύλα γίνουν δεύτερο πλοίο;

## IMG 6: the generated picture shows golden coins with the number 2 in every drawer and an invented portrait, nothing of the gold/silver boxes; replaced by the picture of #21 (edits above).

## UNVERIFIED
- #9: the content and the language of the mp3 were not heard; the text says only that it is a sound file about the paradox (file and link exist, public).
- #10: the content and the language of the video were not checked (only title and channel by oembed); the text says nothing more about it.
- #5: the name «παράδοξο της εξαίρεσης» was not found in Wikipedia («Exception paradox» 404, «List of paradoxes» has no entry); worded as our own name.

## NOTES
- #11, #16: TITLE and DESC are given only in case the coordinator keeps them; no edits were written.
- #37 (group C/D) and pd6#8 embed the same Open University video «The Grandfather Paradox - 60-Second Adventures in Thought (2/6)» (Y6RjjaEy59I, alive). One of them is enough; #4 is a text and stays in any case.
- #1 beside pd1#3 (classic Curry triangle 5×13), pd5#14 (isosceles, 4 squares missing) and pd5#11: other numbers, own example → stays.
- #7 beside pd1#6: other trick (an extra piece enters the picture), stays.
- #0 beside pd1#10: rounding joke, the article proves 0,999…=1; both stay.
- #8: the picture is decorative with meaningless signs (GROK mark); harmless, alt says so.
- #15: many posts of the blog treat Gödel; none of the batches has this TED-Ed video, so it stays.
