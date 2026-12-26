# pd1 group C: posts 34–49

## 34 — Κοντορσέ
OLD:
```
alt="Ζεστή ιμπρεσιονιστική ζωγραφική με οκτώ διαφορετικούς ανθρώπους γύρω από ξύλινο στρογγυλό τραπέζι σε φωτεινό δωμάτιο με γιρλάντα φώτα, βιβλιοθήκες, γλάστρα παχύφυτο και κούπες τσάι με μπισκότα. Στο κέντρο του τραπεζιού τρία γράμματα Χ, Υ, Ζ ζωγραφισμένα με χοντρά χρυσά κυκλικά βέλη που σχηματίζουν κύκλο Χ προς Ζ προς Υ προς Χ, δείχνοντας ότι η πλειοψηφία γυρίζει κυκλικά. Άνθρωποι συζητούν έντονα με χειρονομίες, σκεπτικοί, ζεστά χρώματα καφέ, μπεζ, πράσινο, φυσικό φως, απλή σύνθεση χωρίς πολύ κείμενο."
```
NEW:
```
alt="Οκτώ άνθρωποι συζητούν γύρω από στρογγυλό τραπέζι με τα γράμματα X, Y, Z και βέλη ανάμεσά τους"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
οι ψηφοφόροι χωρίζονται σε τρεις ομάδες:
```
NEW:
```
οι ψηφοφόροι χωρίζονται σε τρεις <strong>ισάριθμες</strong> ομάδες:
```
Evidence: The cycle needs that no single group has a majority; the code counts each group once. With e.g. groups 60/20/20 X beats both others. Computed 2-1 for equal groups.

OLD:
```
Είναι ένα θεμελιώδες επιχείρημα κατά της απλής ψηφοφορίας και υπέρ πιο σύνθετων μεθόδων, όπως:
```
NEW:
```
Γι’ αυτό έχουν προταθεί διάφορες μέθοδοι που βγάζουν αποτέλεσμα από πλήρεις κατατάξεις, όπως:
```
Evidence: The claim that the paradox argues for these methods is wrong for this very example: python gives Borda X=Y=Z=3 and one pairwise win and one loss for each candidate (Copeland tie).

OLD:
```
<strong>Μέθοδος Κόπλαντ</strong> (Copeland's method)</li></ul>
```
NEW:
```
<strong>Μέθοδος Κόπλαντ</strong> (Copeland's method)</li></ul>
<p>Καμία όμως δεν ξεπερνά πάντα το πρόβλημα. Στο παράδειγμά μας η μέθοδος Μπόρντα δίνει 3 βαθμούς σε κάθε υποψήφιο, ενώ στη μέθοδο Κόπλαντ ο καθένας έχει μία νίκη και μία ήττα: και οι δύο καταλήγουν σε τριπλή ισοπαλία.</p>
```
Evidence: Python: Borda (2-1-0) sums {'X': 3, 'Y': 3, 'Z': 3}; each candidate wins one pair and loses one. The posted code was run: output identical to the one shown.

## 35 — 1+2+4+8+…
OLD:
```
alt="An abstract mathematical art piece set against a dark cosmic background featuring a vibrant nebula and a circular pattern of numbers. In the center is the glowing white text equation &quot;S=1+2+4+8+...&quot;, followed by a red outline question mark that has a triangle shape integrated into its base. To the right is the text &quot;S=-1&quot; with a slightly golden hue. Floating around the main equation are various geometric shapes, with cyan-blue neon rings and triangles on the left and gold wireframe geometric prisms on the right, some of which appear fractured or distorted."
```
NEW:
```
alt="Η σειρά S = 1+2+4+8+… και η τιμή S = −1 με ένα ερωτηματικό ανάμεσα, σε σκούρο φόντο"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
προϋποθέτει ότι το \( S \) είναι ένας κανονικός αριθμός. Όταν το \( S \) είναι άπειρο, η αφαίρεση και η ισότητα χάνουν το νόημά τους.
```
NEW:
```
γράφεται και για \( S=\infty \), αλλά τότε λέει απλώς \( \infty=\infty \). Για να βγάλουμε \( S=-1 \) πρέπει να αφαιρέσουμε το \( S \) και από τα δύο μέλη, και η διαφορά \( \infty-\infty \) δεν ορίζεται.
```
Evidence: «Equality loses its meaning» is inaccurate: in the extended reals 2·∞ = ∞ − 1 holds; the illegal step is the subtraction ∞ − ∞ (standard extended real arithmetic).

OLD:
```
τείνουν στο \( +\infty \).</p>
```
NEW:
```
τείνουν στο \( +\infty \).</p>
<p>Το βλέπουμε και με πεπερασμένα αθροίσματα. Αν \( S_n=1+2+\cdots+2^{n-1}=2^n-1 \), τότε \( 2S_n=S_n-1+2^n \). Ο όρος \( 2^n \), που η «απόδειξη» παραλείπει, δεν μηδενίζεται: μεγαλώνει απεριόριστα.</p>
```
Evidence: Checked by python for n = 1..11: 2S_n = S_n − 1 + 2^n.

OLD:
```
(στην αναλυτική προέκταση της συνάρτησης ζήτα).</li>
</ul>
```
NEW:
```
(στην αναλυτική προέκταση της συνάρτησης ζήτα).</li>
</ul>
<p>Και το \( -1 \) έχει ένα τέτοιο πλαίσιο. Ο τύπος \( 1+2x+4x^2+\cdots=\frac{1}{1-2x} \) ισχύει για \( |x|\lt\frac12 \), αλλά το δεξί μέλος δίνει \( -1 \) για \( x=1 \). Επίσης, στους 2-αδικούς αριθμούς, όπου δύο ακέραιοι θεωρούνται κοντινοί όταν η διαφορά τους διαιρείται με μεγάλη δύναμη του 2, τα μερικά αθροίσματα \( 2^n-1 \) συγκλίνουν πράγματι στο \( -1 \).</p>
```
Evidence: Wikipedia raw «1 + 2 + 4 + 8 + ⋯»: «f(x) = 1 + 2x + 4x^2 + … = 1/(1-2x) has a radius of convergence … of only 1/2»; «Since f(1) = -1, the original series … is said to be summable (E) to −1»; «−1, which is the limit of the series using the 2-adic metric». (2^n−1) − (−1) = 2^n.

OLD:
```
η λογική της αλγεβρας δεν εφαρμόζεται πάντα σε αυτό.
```
NEW:
```
οι πράξεις της άλγεβρας δεν εφαρμόζονται πάντα σε αυτό.
```
Evidence: Typo «αλγεβρας»; and it is the operations, not the logic, that fail.

## 36 — Σκάλα και γκαράζ
OLD:
```
στη <strong>σχετικότητα της ταυτόχρονης χρονικής στιγμής</strong>
```
NEW:
```
στη <strong>σχετικότητα της ταυτοχρονίας</strong>
```
Evidence: Standard term, used in the heading of the same section.

OLD:
```
γινόμενο ακόμη μικρότερο από το φυσικό μήκος της σκάλας.</p>
```
NEW:
```
οπότε γίνεται ακόμη μικρότερο σε σχέση με τη σκάλα.</p>
<p><strong>Παράδειγμα.</strong> Σκάλα με μήκος ηρεμίας 5 m, γκαράζ 4 m και \( v=0{,}8c \), οπότε \( \gamma=\frac53 \). Στο σύστημα του γκαράζ η σκάλα έχει μήκος 3 m και χωράει. Στο σύστημα της σκάλας η σκάλα έχει μήκος 5 m και το γκαράζ μόνο 2,4 m.</p>
```
Evidence: Python: gamma(0.8) = 1.6666666666666667, 5/gamma = 3.0, 4/gamma = 2.4.

OLD:
```
Ο άνθρωπος που κινείται μαζί με τη σκάλα βλέπει τις πόρτες του γκαράζ <strong>να μην κλείνουν ταυτόχρονα</strong>.
```
NEW:
```
Ας υποθέσουμε ότι το γκαράζ έχει πόρτα εισόδου και πόρτα εξόδου, που κλείνουν για μια στιγμή ταυτόχρονα ως προς το γκαράζ, όταν η σκάλα είναι μέσα, και ξανανοίγουν αμέσως. Για τον άνθρωπο που κινείται μαζί με τη σκάλα οι πόρτες <strong>δεν κλείνουν ταυτόχρονα</strong>: πρώτα κλείνει και ανοίγει η πόρτα της εξόδου, και αργότερα (στο παράδειγμα, περίπου 18 δισεκατομμυριοστά του δευτερολέπτου) η πόρτα της εισόδου.
```
Evidence: The doors appeared in the text without introduction. Lorentz: t′ = γ(t − vx/c²), so for equal t the event with larger x (exit) is earlier in the ladder frame; python: γ·v·4 m/c² = 17.790085077234778 ns. Wikipedia raw «Ladder paradox»: «simultaneity is relative to each observer, making the answer to whether the ladder fits inside the garage also relative to each of them».

## 37 — Ξενοδοχείο Hilbert
OLD:
```
alt="Σουρεαλιστική ελαιογραφία ενός άπειρου ξενοδοχειακού διαδρόμου. Ψηλή θολωτή οροφή ζωγραφισμένη με σύννεφα και ουρανό, διακοσμημένη με χρυσές λεπτομέρειες. Μπλε-τιρκουάζ τοίχοι με χρυσά φωτιστικά που ανάβουν και χρυσούς αριθμούς πάνω από ξύλινες πόρτες. Ο διάδρομος εκτείνεται στο άπειρο με προοπτική που χάνεται σε χρυσό φως. Δεκάδες άνθρωποι εποχής 1930-1950 με βαλίτσες και καπέλα μετακινούνται από δωμάτιο σε δωμάτιο - γυναίκες με ροζ φορέματα, άνδρες με καμπαρντίνες και μπλε στολές. Μπροστά αριστερά, ένας θυρωρός δείχνει σε νέο πελάτη με δύο βαλίτσες το ελεύθερο δωμάτιο 1. Στο κέντρο-κάτω, ένας άνδρας με μωβ παλτό και καπέλο βγαίνει από πόρτα στο πάτωμα που οδηγεί σε άλλο επίπεδο. Ατμόσφαιρα ζεστή, φωτεινή, μαγική, με ομίχλη και χρυσόσκονη στον αέρα, χωρίς διαγράμματα ή κουτιά κειμένου."
```
NEW:
```
alt="Ατελείωτος διάδρομος ξενοδοχείου με αριθμημένες πόρτες και πελάτες που αλλάζουν δωμάτιο με τις βαλίτσες τους"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
Καλά, τώρα φτάνουν <strong>άπειροι</strong> νέοι πελάτες μαζί.
```
NEW:
```
Τώρα φτάνουν μαζί <strong>άπειροι</strong> νέοι πελάτες, αριθμημένοι κι αυτοί 1, 2, 3, ….
```
Evidence: The method works for countably many guests only; Wikipedia raw: «It is also possible to accommodate a countably infinite number of new guests».

OLD:
```
αφού και τα περιττά είναι άπειρα, χωρούν άνετα όλους τους νέους πελάτες.
```
NEW:
```
αφού και τα περιττά είναι άπειρα, χωρούν όλους τους νέους πελάτες: ο υπ’ αριθμόν \(k\) πηγαίνει στο δωμάτιο \(2k-1\).
```
Evidence: k ↦ 2k−1 is a bijection from 1,2,3,… to the odd numbers.

OLD:
```
σε μια διάλεξη του 1924-1925, με τίτλο
```
NEW:
```
σε πανεπιστημιακές διαλέξεις του χειμερινού εξαμήνου 1924-1925, με τίτλο
```
Evidence: Kragh, arXiv:1403.0059: «semi-popular lecture course he gave in Göttingen during the winter semester 1924-1925».

OLD:
```
χάρη στις σημειώσεις του βοηθού του, Lothar Nordheim.
```
NEW:
```
χάρη στις σημειώσεις του βοηθού του, Lothar Nordheim, που τυπώθηκαν μόλις το 2013.
```
Evidence: Wikipedia raw: «Published only in 2013 : David Hilbert's Lectures on the Foundations of Arithmetic and Logic 1917-1933»; Kragh: «lecture notes … were prepared and written up by Lothar Nordheim … one of Hilbert’s assistants».

OLD:
```
χρησιμοποιώντας, για παράδειγμα, μια έξυπνη αντιστοίχιση βασισμένη σε πρώτους αριθμούς.
```
NEW:
```
χρησιμοποιώντας, για παράδειγμα, πρώτους αριθμούς. Ο πελάτης του δωματίου \(n\) πηγαίνει στο \(2^n\) και ο επιβάτης της θέσης \(n\) του λεωφορείου \(c\) στο \(2^n\cdot3^c\). Επειδή κάθε αριθμός αναλύεται σε πρώτους με έναν μόνο τρόπο, δεν συμπίπτουν ποτέ δύο πελάτες (μένουν βέβαια και άδεια δωμάτια, όπως το 5).
```
Evidence: Wikipedia raw: «Each person of a certain seat n and coach c can be put into room 2^n 3^c (presuming c=0 for the people already in the hotel…)». Room 5 is not of this form.

OLD:
```
Ο ίδιος ο Hilbert, παρά την αγάπη του για αυτό το νοητικό πείραμα, πίστευε φιλοσοφικά ότι
```
NEW:
```
Ο ίδιος ο Hilbert πίστευε ότι
```
Evidence: «Love for this thought experiment» contradicts the source; Kragh: «merely an example and one that he attached no particular importance to». The rest is right: «The infinity is nowhere to be found in reality … The role that remains for the infinite is solely that of an idea».

## 38 — Επιμενίδης
OLD:
```
alt="Εικονογράφηση σε φωτεινό μεσογειακό στυλ. Αριστερά ηλικιωμένος άνδρας με γκρίζα γενειάδα, δάφνινο στεφάνι και πορτοκαλί τήβεννο, σε φόντο ελληνικού νησιού με λευκά σπίτια με κεραμιδί στέγες, μπλε παράθυρα, κυπαρίσσια και θάλασσα. Φούσκα ομιλίας με κείμενο All Cretans are liars. - Epimenides, c. 600 BCE. Δεξιά μεγάλο κυκλικό διάγραμμα με μπλε βέλη που σχηματίζουν βρόγχο, με κουτιά κειμένου: Epimenides is Cretan → If statement is TRUE, Then all Cretans are liars → Statement is a LIE, If statement is a LIE → Not all Cretans are liars → Contradiction, στο κέντρο PARADOX LOOP με εικονίδιο ανακύκλωσης και ερωτηματικό. Κάτω γαλάζια κορδέλα με κείμενο Self-referential statement creates logical contradiction - no consistent truth value. Στο κάτω μέρος διακοσμητικό πλαίσιο με φύλλα ελιάς και επιγραφή THE EPIMENIDES PARADOX, A Self-Referential Paradox of Truth &amp; Lies"
```
NEW:
```
alt="Ο Επιμενίδης λέει «All Cretans are liars» και δίπλα ένα κυκλικό διάγραμμα του συλλογισμού"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
κι αν είναι ψευδής, τότε φαίνεται να αναγκάζεται να είναι αληθής.
```
NEW:
```
κι αν είναι ψευδής, λέγεται συχνά ότι τότε όλοι οι Κρήτες λένε αλήθεια, άρα και ο Επιμενίδης.
```
Evidence: Fowler’s 1869 version, quoted in Wikipedia raw «Epimenides paradox»; the flaw is explained in the next edit.

OLD:
```
και ο Παύλος προσθέτει πως αυτή η μαρτυρία είναι αληθής.</p>
```
NEW:
```
και ο Παύλος προσθέτει πως αυτή η μαρτυρία είναι αληθής.</p>
<p><strong>Πού σπάει ο κύκλος;</strong> Στο δεύτερο βήμα. Η άρνηση του «όλοι οι Κρήτες είναι ψεύτες» δεν είναι «όλοι οι Κρήτες λένε αλήθεια», αλλά «υπάρχει τουλάχιστον ένας Κρητικός που δεν είναι ψεύτης». Αυτός δεν χρειάζεται να είναι ο Επιμενίδης. Η πρόταση μπορεί λοιπόν να είναι απλώς ψευδής, χωρίς καμία αντίφαση, παρά το «Contradiction» που γράφει το σχήμα. Πραγματική αντίφαση δίνει το παράδοξο του ψεύτη: «Αυτή η πρόταση είναι ψευδής».</p>
```
Evidence: Wikipedia raw «Epimenides paradox»: «The mistake made by Thomas Fowler (and many other people) … is to think that the negation of "all Cretans are liars" is "all Cretans are honest" … when in fact the negation is "there exists a Cretan who is honest"»; «Hence, from the assumption that the statement is false, it does not follow that the statement is true». The post lacked this resolution.

OLD:
```
Η λύση του Αριστοτέλη</h3>
```
NEW:
```
Μια δεύτερη διέξοδος και ο Αριστοτέλης</h3>
```
Evidence: Aristotle does not discuss Epimenides (see next edit).

OLD:
```
Ο Αριστοτέλης, όπως θα περίμενε κανείς, είδε αμέσως πού βρίσκεται η διέξοδος από το φαινομενικό αδιέξοδο: δεν υπάρχει καμία λογική αντίφαση στην υπόθεση ότι κάποιος λέει συνήθως ψέματα, αλλά σε αυτή τη συγκεκριμένη περίπτωση —όταν δηλώνει δημόσια τη δική του ψευδολογία— λέει τυχαία την αλήθεια.
```
NEW:
```
Ο Αριστοτέλης δεν αναφέρει τον Επιμενίδη. Στους <em>Σοφιστικούς Ελέγχους</em> (κεφ. 25) εξετάζει όμως κάποιον που ορκίζεται ότι θα επιορκήσει και το κάνει: γενικά είναι επίορκος, αλλά τον συγκεκριμένο όρκο τον τήρησε. Κάτι ανάλογο, προσθέτει, ισχύει για το αν ο ίδιος άνθρωπος ψεύδεται και λέει αλήθεια συγχρόνως. Πολλοί μεσαιωνικοί συγγραφείς διάβασαν εκεί το παράδοξο του ψεύτη. Με την ίδια διάκριση, δεν είναι αντιφατικό να λέει κάποιος συνήθως ψέματα και αυτή τη φορά την αλήθεια.
```
Evidence: Stanford Encyclopedia, «Insolubles» (plato.stanford.edu/archives/sum2024/entries/insolubles/): «Aristotle considers someone who takes an oath that he will become an oath-breaker, and then does so. Absolutely … such a man is an oath-breaker, even though with respect to the particular oath … he is an oath-keeper. Then Aristotle adds the intriguing remark, “The argument is similar too concerning the same man’s lying and speaking the truth at the same time” (180b2–3). It was this sentence that many medieval authors took to be a reference to the Liar Paradox».

## 39 — Ασανσέρ
OLD:
```
alt="Ανσανσέρ του 1950"
```
NEW:
```
alt="Παλιό ασανσέρ με μεταλλικό κιγκλίδωμα δίπλα σε σκάλα με κόκκινο χαλί"
```
Evidence: Typo; the photo shows an ornate cage lift, no date visible.

OLD:
```
Τη δεκαετία του 1950, οι φυσικοί <strong>George Gamow</strong> και <strong>Marvin Stern</strong> εργάζονταν στο ίδιο επταώροφο κτίριο.
```
NEW:
```
Το καλοκαίρι του 1956 οι φυσικοί <strong>George Gamow</strong> και <strong>Marvin Stern</strong> εργάζονταν στο ίδιο επταώροφο κτίριο της εταιρείας Convair, στο Σαν Ντιέγκο.
```
Evidence: Gamow & Stern, Puzzle-Math, prologue (archive.org full text): «During the summer of 1956, one of us (GG) was visiting San Diego, California, as a consultant to Convair … the office of one of us (MS), on the sixth floor … (GG) would usually take the elevator from the second floor»; «it must be seven stories high».

OLD:
```
παρατήρησε ότι το πρώτο ασανσέρ που έφτανε στο γραφείο του κατέβαινε τις περισσότερες φορές.
```
NEW:
```
παρατήρησε ότι το πρώτο ασανσέρ που έφτανε στον όροφό του κατέβαινε περίπου πέντε φορές στις έξι.
```
Evidence: Same source: «in about five cases out of six, the first car was going down».

OLD:
```
νέα βαγόνια ασανσέρ στη μέση του κτιρίου.
```
NEW:
```
νέοι θάλαμοι στη μέση του κτιρίου.
```
Evidence: Greek term for an elevator car («βαγόνι» is a train car).

OLD:
```
και μόνο έναν από πάνω, οπότε το ασανσέρ βρίσκεται συνήθως χαμηλότερα, και φτάνει ανεβαίνοντας.
```
NEW:
```
και μόνο έναν από πάνω, οπότε το ασανσέρ βρίσκεται συνήθως χαμηλότερα, και φτάνει ανεβαίνοντας. Αν ένα μοναδικό ασανσέρ κινείται ομαλά πάνω-κάτω, η πιθανότητα είναι και στις δύο περιπτώσεις \(\frac56\). Αυτό αφορά το <em>πρώτο</em> ασανσέρ μετά την άφιξή μας: σε όλη τη μέρα, από κάθε ενδιάμεσο όροφο περνούν τόσα ανεβαίνοντας όσα και κατεβαίνοντας.
```
Evidence: MathWorld «Elevator Paradox»: «about 5/6 of the time, the first elevator to stop on his floor was going down … 5 of the 6 floors 1, 3, 4, 5, 6, 7 are above the second». Wikipedia raw: «An observer who remains by the elevator doors … would note an equal number of elevators traveling in each direction».

OLD:
```
ότι η πραγματική πιθανότητα με δύο ανεξάρτητα ασανσέρ είναι 13/18, όχι 5/6 όπως είχαν αρχικά υπολογίσει.
```
NEW:
```
ότι με δύο ανεξάρτητα ασανσέρ η πιθανότητα δεν μένει 5/6, όπως πίστευαν, αλλά πέφτει στα 13/18. Όσο αυξάνεται το πλήθος των ασανσέρ, πλησιάζει το 1/2.
```
Evidence: Puzzle-Math text: «If there are many trains … the situation will, of course, remain the same»; Knuth, quoted at benvitale-funwithnum3ers.blogspot.com/2011/02/gamow-stern-elevator-puzzle.html: «if there are two independent elevators, then the first elevator to arrive at Gamow's floor will be going down with probability 13/18, which is not equal to 5/6». Exact computation 1/2 + (1/2)(2/3)² = 13/18; simulation of two independent cars (300000 runs) 0.72161 vs 0.72222. MathWorld: «the analysis by Gamow and Stern (1958) turns out to be incorrect (Knuth 1969)»; Wikipedia raw: «with an infinite number of elevators, the probabilities would be equal».

## 40 — 50 δολάρια
OLD:
```
alt="Εικονογράφηση σε flat design με λευκό φόντο. Νεαρός με γυαλιά, μπλε πουκάμισο και πορτοκαλί τιράντες στέκεται σε γκισέ τράπεζας με πορτοκαλί πάγκο. Κρατάει χαρτονομίσματα, ένα χαρτονόμισμα $10 στο ένα χέρι. Στο κεφάλι του σύννεφο σκέψης με μεγάλο πορτοκαλί ερωτηματικό. Πίσω από το γκισέ με επιγραφή TELLER, ένα μεγάλο ημιδιάφανο μπλε κέρμα με $1 αιωρείται σαν φάντασμα με διακεκομμένο κύκλο και αστεράκια, συμβολίζοντας το επιπλέον δολάριο-ψευδαίσθηση του παραδόξου. Στο γκισέ στοίβα πορτοκαλί χαρτονομισμάτων $10 και απόδειξη ανάληψης."
```
NEW:
```
alt="Σκίτσο: πελάτης με χαρτονομίσματα μπροστά σε γκισέ τράπεζας αναρωτιέται για ένα δολάριο"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
Στη συνέχεια, τα ανέλησε σε δόσεις.
```
NEW:
```
Στη συνέχεια έκανε διαδοχικές αναλήψεις, μέχρι να τα πάρει όλα.
```
Evidence: «ανέλησε» is not a Greek form.

OLD:
```
Όταν ανέκτησε και τα 50 δολάρια, παρατήρησε ότι στο λογαριασμό είχε μείνει <strong>1 δολάριο</strong> — αν και ο λογαριασμός δεν είχε αποδώσει κανέναν τόκο.
```
NEW:
```
Όταν πήρε και τα 50 δολάρια, παρατήρησε ότι τα υπόλοιπα που έγραφε το βιβλιάριο έκαναν μαζί <strong>51 δολάρια</strong>, δηλαδή 1 παραπάνω, αν και ο λογαριασμός δεν είχε αποδώσει κανέναν τόκο.
```
Evidence: The text contradicted its own table, whose last balance is 0: nothing was left in the account. 30+15+6+0 = 51.

OLD:
```
$30 + $15 + $6 + $0 = $51
```
NEW:
```
\( 30+15+6+0=51 \)
```
Evidence: The blog’s MathJax has $ as delimiter (page source: inlineMath [['$','$'],…]), so the line was typeset as broken math. Sum checked.

OLD:
```
🔍 Η απάντηση (spoiler)
```
NEW:
```
🔍 Η απάντηση
```
Evidence: Leftover English note.

OLD:
```
Τα υπόλοιπα είναι <strong>τυχαία ποσά</strong> που προκύπτουν από τη μείωση του αρχικού κεφαλαίου. Το άθροισμά τους είναι απλώς ένας αριθμός — <strong>δεν πρέπει να ισούται με το αρχικό ποσό</strong>.
```
NEW:
```
Τα ίδια χρήματα μετρώνται πολλές φορές: τα τελευταία 6 δολάρια περιέχονται και στο υπόλοιπο 30 και στο 15 και στο 6. Γι’ αυτό το άθροισμα των υπολοίπων <strong>δεν χρειάζεται να ισούται με το αρχικό ποσό</strong>.
```
Evidence: The balances are not random; the real reason is multiple counting: 30 = 15+9+6, 15 = 9+6, 6 = 6.

OLD:
```
αν κάποιος ανέλησε 50 δολάρια σε μία κίνηση, τα υπόλοιπα θα ήταν μόνο 0 — και το άθροισμά τους 0, όχι 50.
```
NEW:
```
αν έκανε μία μόνο ανάληψη 50 δολαρίων, το άθροισμα των υπολοίπων θα ήταν 0. Με αναλήψεις 20, 10 και 20 δολαρίων τα υπόλοιπα 30, 20 και 0 θα έκαναν τυχαία ακριβώς 50.
```
Evidence: 50−20 = 30, 30−10 = 20, 20−20 = 0; 30+20+0 = 50.

OLD:
```
δεν είναι ποτέ ίσο με το αρχικό ποσό.
```
NEW:
```
δεν έχει λόγο να είναι ίσο με το αρχικό ποσό.
```
Evidence: «Never» is false: withdrawals 20, 10, 20 give balances 30+20+0 = 50.

## 41 — Swift, Άρης
OLD:
```
alt="Ο Jonathan Swift προβλέπει τα δύο φεγγάρια του Άρη στο Ταξίδια του Γκιούλιβερ 1726 - οι αστρονόμοι της ιπτάμενης Λαπούτα παρατηρούν με τηλεσκόπια τον πλανήτη Άρη με τους δορυφόρους Φόβο και Δείμο σε τροχιά, vintage χαρακτική 18ου αιώνα με φόντο γαλαξία, προφητική ανακάλυψη πριν τον Asaph Hall το 1877"
```
NEW:
```
alt="Χαρακτική: οι αστρονόμοι της ιπτάμενης Λαπούτα παρατηρούν με τηλεσκόπια τον Άρη και δύο δορυφόρους"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
📖 Μια εκπληκτική «πρόβλεψη»
```
NEW:
```
📖 Τι έγραψε ο Swift
```
Evidence: Hype heading.

OLD:
```
περιστρεφόμενους σε <strong>10</strong>
```
NEW:
```
που ολοκληρώνουν μια περιφορά σε <strong>10</strong>
```
Evidence: Orbital periods, not rotation. Python: 10²/3³ = 3.7037, 21.5²/5³ = 3.698, so Kepler’s law holds approximately as the text says; Wikipedia raw «Moons of Mars»: «distances of 3 and 5 Martian diameters with periods of 10 and 21.5 hours».

OLD:
```
1,4 διαμέτρους από το κέντρο του Άρη και περιστρέφεται σε
```
NEW:
```
1,4 διαμέτρους από το κέντρο του Άρη και περιφέρεται γύρω του σε
```
Evidence: Phobos 9374.96 km /6779 km = 1.383 diameters, period 7.6539 h (Wikipedia infobox).

OLD:
```
3,5 διαμέτρους και περιστρέφεται σε
```
NEW:
```
3,5 διαμέτρους και περιφέρεται σε
```
Evidence: Deimos 23457.5 km /6779 km = 3.460 diameters, period 30.2984 h.

OLD:
```
Ο <strong>Voltaire</strong> είχε κάνει παρόμοια εικασία στο μυθιστόρημά του <em>Micromégas</em> (1752).
```
NEW:
```
Δύο φεγγάρια του Άρη αναφέρει και ο <strong>Voltaire</strong> στο διήγημά του <em>Micromégas</em> (1752), πιθανότατα επηρεασμένος από τον Swift.
```
Evidence: Wikipedia raw: «Voltaire's 1752 short story "Micromégas" … also refers to two moons of Mars. Voltaire was presumably influenced by Swift».

OLD:
```
πιθανότατα υιοθέτησαν απλώς αυτή τη δημοφιλή εικασία της εποχής τους — «σωστή απάντηση, για λάθος λόγο».
```
NEW:
```
πιθανότατα υιοθέτησαν απλώς αυτή την εικασία της εποχής τους. Οι αριθμοί του Swift δεν ήταν άλλωστε ακριβείς: ο Φόβος βρίσκεται στη μισή περίπου απόσταση από εκείνη που έγραψε.
```
Evidence: Quotation without source removed. 1.383/3 = 0.46. Wikipedia raw: «The view of most astronomers is that Swift was simply employing a common argument of the time»; mathpages.com/home/kmath151: Kepler «concluded that Mars must have two moons (by the geometrical progression 1,2,4...)».

OLD:
```
🪐 Τρεις κρατήρες, ένας φόρος τιμής
```
NEW:
```
🪐 Κρατήρες με ονόματα από τον Γκιούλιβερ
```
Evidence: Eight craters on Phobos plus two on Deimos, not three in all (see next).

OLD:
```
Υπάρχει μάλιστα και ένας τρίτος, λιγότερο γνωστός φόρος τιμής: το 2006, η Διεθνής Αστρονομική Ένωση ονόμασε έναν κρατήρα στον <strong>Φόβο</strong> «<strong>Limtoc</strong>», προς τιμήν ενός χαρακτήρα από τα ίδια τα <em>Ταξίδια του Γκιούλιβερ</em>.
```
NEW:
```
Το 2006 πήραν ονόματα από τα <em>Ταξίδια του Γκιούλιβερ</em> και οκτώ κρατήρες στον <strong>Φόβο</strong>: Clustril, Drunlo, Flimnap, Grildrig, Gulliver, Limtoc, Reldresal και Skyresh.
```
Evidence: Wikipedia raw «Phobos (moon)», crater table (USGS Gazetteer 14257–14264): exactly these eight, all with year 2006 and all from Gulliver’s Travels. Deimos: «Only two geological features on Deimos have been given names … Swift and Voltaire» (1973).

## 42 — Ποτήρι
OLD:
```
alt="Μια φωτογραφία από το εσωτερικό ενός μουσείου ή γκαλερί, με έμφαση σε μια κεντρική γυάλινη προθήκη. Πάνω στο γυαλί της προθήκης είναι χαραγμένο το εξής μαθηματικό παράδοξο: «a glass 1/2 empty = a glass 1/2 full» (ένα ποτήρι 1/2 άδειο = ένα ποτήρι 1/2 γεμάτο). Κάτω από αυτό, μια γραμμή κλάσματος και ο πολλαπλασιασμός «x 2», που οδηγεί στο συμπέρασμα: «a glass empty = a glass full» (ένα ποτήρι άδειο = ένα ποτήρι γεμάτο)."
```
NEW:
```
alt="Γυάλινη προθήκη με χαραγμένη την ισότητα a glass 1/2 empty = a glass 1/2 full, επί 2, a glass empty = a glass full"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
<p><strong>Πού είναι το λάθος</strong> σε αυτό το επιχείρημα;</p>
```
NEW:
```
<p><strong>Πού είναι το λάθος</strong> σε αυτό το επιχείρημα;</p>
<details style="margin-top: 16px;"><summary style="cursor: pointer; font-weight: bold;">Δείτε την απάντηση</summary>
<p>Το πρώτο «=» δεν είναι ισότητα αριθμών. Λέει ότι δύο περιγραφές ταιριάζουν στο ίδιο ποτήρι. Αν ο όγκος του ποτηριού είναι \(V\), τότε το «μισοάδειο» λέει ότι ο κενός όγκος είναι \(\frac V2\), και το «μισογεμάτο» ότι ο όγκος του νερού είναι \(\frac V2\).</p>
<p>Η ισότητα των αριθμών είναι λοιπόν: κενός όγκος = όγκος νερού = \(\frac V2\). Αν τη διπλασιάσουμε, παίρνουμε δύο μισογεμάτα ποτήρια, που έχουν μαζί κενό όγκο \(V\) και νερό \(V\). Αυτό είναι σωστό, αλλά δεν λέει ότι ένα άδειο ποτήρι είναι ίδιο με ένα γεμάτο. Το λάθος είναι ότι διπλασιάσαμε τις λέξεις «μισοάδειο» και «μισογεμάτο» σαν να ήταν αριθμοί.</p></details>
```
Evidence: The post had only the question. Arithmetic: 2·(V/2) = V for the empty volume and for the water, summed over two glasses of total volume 2V.

## 43 — Polchinski
OLD:
```
alt="Top-down billiard table with two blue glowing wormholes, black 8-ball traveling through time loop, clocks t1 5s, t2 5s, t3 10s, collision in center, TIME TRAVEL LOOP arrow, educational diagram."
```
NEW:
```
alt="Σχήμα με μπιλιάρδο, δύο στόμια σκουληκότρυπας, σύγκρουση δύο μπαλών και ρολόγια t₁, t₂, t₃"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
<h2 style="font-size: 24px; margin: 0px 0px 20px;"><div class="separator"
```
NEW:
```
<div class="separator"
```
Evidence: Image block wrongly placed inside a heading (div in h2 is invalid HTML).

OLD:
```
</a></div></h2>
```
NEW:
```
</a></div>
```
Evidence: Closing tag of the previous edit.

OLD:
```
Το <strong>1990</strong>, ο φυσικός <strong>Joseph Polchinski</strong> περιέγραψε ένα προβληματικό σενάριο:
```
NEW:
```
Γύρω στο <strong>1990</strong>, ο φυσικός <strong>Joseph Polchinski</strong> περιέγραψε, σε μήνυμά του προς τον Kip Thorne, ένα προβληματικό σενάριο:
```
Evidence: Wikipedia raw «Joseph Polchinski»: «In an unpublished communication to Kip Thorne circa 1990».

OLD:
```
μια εκδοχή του διάσημου <strong>παράδοξου του παππού</strong>
```
NEW:
```
μια εκδοχή του διάσημου <strong>παραδόξου του παππού</strong>
```
Evidence: Accent (genitive παραδόξου, as elsewhere in the blog).

OLD:
```
γλιτώνοντάς μας από το παράδοξο.
```
NEW:
```
χωρίς καμία αντίφαση.
```
Evidence: Colloquial translation residue.

OLD:
```
Αυτό όμως δεν έχει αποδειχθεί αυστηρά ακόμη.
```
NEW:
```
Οι ίδιοι δεν το απέδειξαν γενικά. Το 2010 οι J. Dolanský και P. Krtouš έδειξαν, σε ένα απλοποιημένο μη σχετικιστικό μοντέλο με ελαστική μπάλα, ότι όλες οι συνηθισμένες αρχικές συνθήκες έχουν συνεπή εξέλιξη, συχνά μάλιστα περισσότερες από μία.
```
Evidence: arXiv:1011.2881 abstract: «It is demonstrated that all standard initial conditions have a consistent evolution, including those `paradoxical' ones … for a wide class of initial conditions more than one globally consistent evolution exist».

OLD:
```
Μια άλλη ικανοποιητική δυνατότητα είναι ότι η μεγαλύτερη μπάλα βγάζει τη νεότερη εντελώς από τον δρόμο της και η ίδια μπαίνει ξανά στη σκουληκότρυπα. Αυτό δημιουργεί έναν <strong>άπειρο βρόχο</strong>, και κάποια υπαρξιακή σύγχυση, αλλά κανένα παράδοξο.
```
NEW:
```
Μια άλλη λογικά δυνατή εκδοχή είναι ότι μια μπάλα βγαίνει από τη σκουληκότρυπα, διώχνει εντελώς την αρχική από τον δρόμο της και μπαίνει η ίδια ξανά στη σκουληκότρυπα. Δεν υπάρχει αντίφαση, αλλά αυτή η δεύτερη μπάλα δεν είναι ο μελλοντικός εαυτός της αρχικής: υπάρχει μόνο μέσα σε έναν <strong>κλειστό χρονικό βρόχο</strong>, χωρίς αρχή.
```
Evidence: Logical check: in this version the original ball never enters the wormhole, so the ball that comes out cannot be its older self, as the post said. Wikipedia raw «Temporal paradox»: a causal loop «occurs when any event, such as … an object … ultimately causes itself».

OLD:
```
άρα τέτοια παράδοξα δεν μπορούν ποτέ πραγματικά να συμβούν.
```
NEW:
```
άρα, σύμφωνα με αυτήν, τέτοια παράδοξα δεν μπορούν να συμβούν. Πρόκειται για εικασία, όχι για αποδεδειγμένο νόμο της φυσικής.
```
Evidence: Wikipedia raw: «also known as the Novikov self-consistency conjecture».

## 44 — Αυτοαναίρεση
OLD:
```
alt="A man in a dark coat stands with his back to the viewer, hand thoughtfully near his chin, gazing into an infinite golden-framed mirror tunnel that creates endless reflections of himself in a deep blue-teal atmosphere."
```
NEW:
```
alt="Άνδρας με σκούρο παλτό μπροστά σε καθρέφτες που επαναλαμβάνουν το είδωλό του επ’ άπειρον"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
Η πρόταση <strong>αυτοαναιρείται</strong>.</p>
```
NEW:
```
Η πρόταση <strong>αυτοαναιρείται</strong>.</p>
<p>Δεν είναι όμως παράδοξο με την αυστηρή έννοια: αρκεί να δεχτούμε ότι η δήλωση είναι ψευδής, δηλαδή ότι υπάρχουν αλήθειες που δεν αποδεικνύονται επιστημονικά, και δεν μένει καμία αντίφαση.</p>
```
Evidence: Logic: P = «every true statement is provable». If P is not provable, P true gives a contradiction, P false gives none.

OLD:
```
Αυτό το ακριβές επιχείρημα δεν είναι δικό μας εύρημα — είναι μία από τις πιο διάσημες αντιρρήσεις στη φιλοσοφία της επιστήμης του 20ού αιώνα.
```
NEW:
```
Ένα πολύ παρόμοιο επιχείρημα είναι από τις πιο γνωστές αντιρρήσεις στη φιλοσοφία του 20ού αιώνα.
```
Evidence: It is similar, not «exactly this»: the principle below concerns meaning, not truth. Superlative softened.

OLD:
```
Σχεδόν αμέσως, κριτικοί επεσήμαναν το ίδιο πρόβλημα που είδαμε παραπάνω:
```
NEW:
```
Κριτικοί, αλλά και υποστηρικτές της, επεσήμαναν ένα πρόβλημα ανάλογο με το παραπάνω:
```
Evidence: Wikipedia raw «Verificationism»: «Friends and critics of verificationism have long noted that a general "criterion of cognitive meaning" is itself neither analytic nor empirically verifiable».

OLD:
```
Αυτή η αντίρρηση θεωρείται από πολλούς το «χτύπημα» που οδήγησε τελικά στην παρακμή του Λογικού Θετικισμού ως φιλοσοφικού κινήματος.
```
NEW:
```
Οι λογικοί θετικιστές απαντούσαν συνήθως ότι η Αρχή δεν είναι ισχυρισμός για τον κόσμο, αλλά πρόταση για το πώς να χρησιμοποιούμε τη λέξη «νόημα».
```
Evidence: The causal claim has no source; the reply was missing. Same article: «Logical empiricists typically replied that the verification principle was not meant as a factual thesis about language, but as part of an explication»; Reichenbach «characterised the verifiability requirement as a stipulation governing the use of "meaning"».

OLD:
```
μια πρόταση που μιλάει (και υπονομεύει) τον εαυτό της— είναι το ίδιο μοτίβο πίσω από το αρχαίο
```
NEW:
```
μια πρόταση που μιλάει για τον εαυτό της και τον υπονομεύει— θυμίζει το αρχαίο
```
Evidence: Syntax error; and the liar gives a real contradiction in both cases, unlike this sentence.

OLD:
```
(«Αυτή η πρόταση είναι ψευδής»), γνωστό ήδη από τον Επιμενίδη τον Κρήτα, τον 6ο αιώνα π.Χ.
```
NEW:
```
(«Αυτή η πρόταση είναι ψευδής»), που αποδίδεται στον Ευβουλίδη τον Μιλήσιο, τον 4ο αιώνα π.Χ.
```
Evidence: Wikipedia raw «Liar paradox»: «One version of the liar paradox is attributed to the Greek philosopher Eubulides of Miletus, who lived in the 4th century BC»; the Epimenides sentence «not logically equivalent» to it.

OLD:
```
Η ίδια λογική δομή εμφανίζεται ξανά και ξανά στα θεμέλια της μαθηματικής λογικής — ακόμη και
```
NEW:
```
Η αυτοαναφορά παίζει ρόλο και στη μαθηματική λογική, για παράδειγμα
```
Evidence: Gödel sentences are self-referential but not self-refuting, so «the same logical structure» is wrong.

OLD:
```
όπου προτάσεις που «μιλούν για τον εαυτό τους» αποδεικνύουν θεμελιώδη όρια
```
NEW:
```
όπου μια πρόταση που «μιλάει για τον εαυτό της» δείχνει θεμελιώδη όρια
```
Evidence: Agreement with the previous correction.

## 45 — Κρασί και νερό
OLD:
```
alt="Ρεαλιστική φωτογραφία παράδοξου κρασιού και νερού σε 16:9, δύο αληθινά ποτήρια σε ξύλινο τραπέζι ένα με κόκκινο κρασί και ένα με καθαρό νερό, δύο ασημένια κουταλάκια μεταφέρουν υγρό με σταγόνες στον αέρα, φυσικό φως"
```
NEW:
```
alt="Ένα ποτήρι κόκκινο κρασί και ένα ποτήρι νερό, με δύο κουταλάκια που μεταφέρουν υγρό"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
από το πρώτο ποτήρι στο δεύτερο. Στη συνέχεια, μεταφέρετε ένα κουταλάκι του γλυκού από αυτό το μείγμα πίσω στο πρώτο ποτήρι.
```
NEW:
```
από το πρώτο ποτήρι στο δεύτερο. Στη συνέχεια, μεταφέρετε ένα ίδιο, γεμάτο κουταλάκι από αυτό το μείγμα πίσω στο πρώτο ποτήρι.
```
Evidence: The result needs equal transferred volumes.

OLD:
```
<p><strong>Μπορείτε να καταλάβετε γιατί;</strong></p>
```
NEW:
```
<p><strong>Μπορείτε να καταλάβετε γιατί;</strong></p>
<details><summary style="cursor: pointer; font-weight: bold;">Δείτε την εξήγηση</summary>
<p>Στο τέλος κάθε ποτήρι έχει τον ίδιο όγκο υγρού που είχε και στην αρχή. Άρα όσο κρασί λείπει από το πρώτο ποτήρι, τόσο νερό έχει πάρει τη θέση του. Και το κρασί που λείπει βρίσκεται όλο στο ποτήρι με το νερό.</p>
<p>Παράδειγμα: με 100 ml σε κάθε ποτήρι και κουταλάκι των 5 ml, το μείγμα έχει 5 ml κρασί στα 105 ml. Το κουταλάκι που επιστρέφει περιέχει \(5\cdot\frac{5}{105}\approx0{,}24\) ml κρασί και περίπου 4,76 ml νερό. Στο νερό μένουν \(5-0{,}24=4{,}76\) ml κρασί: ακριβώς όσο είναι και το νερό στο κρασί.</p>
<p>Δεν χρειάζεται ούτε καλό ανακάτεμα ούτε ίσα ποτήρια· αρκεί οι δύο μεταφορές να έχουν τον ίδιο όγκο.</p></details>
```
Evidence: The post stopped at the question (the reason is only in a reader’s comment). Python: 5·5/105 = 5/21 = 0.238…, 5 − 5/21 = 4.761904761904762 for both.

## 46 — Hempel
OLD:
```
alt="Atmospheric split illustration: a glossy black raven perched on a branch in cool twilight light on the left, a vivid red apple on a rustic wooden table in warm golden light on the right, connected by a thin glowing thread of light between the raven’s beak and the apple. Painterly style with soft bokeh, rich color contrast, and a dreamlike philosophical mood. No text."
```
NEW:
```
alt="Ένα μαύρο κοράκι σε κλαδί και ένα κόκκινο μήλο σε ξύλινο τραπέζι, ενωμένα με μια λεπτή κλωστή"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
παράξενοος
```
NEW:
```
παράξενος
```
Evidence: Typo.

OLD:
```
θα πρέπει να αυξήσετε την αυτοπεποίθησή σας ότι
```
NEW:
```
θα έπρεπε, κατά το επιχείρημα που ακολουθεί, να αυξήσετε τη βεβαιότητά σας ότι
```
Evidence: «αυτοπεποίθηση» (self-confidence) is a mistranslation of «confidence».

OLD:
```
🤯 Λογικά αναπόφευκτο
```
NEW:
```
🤔 Είναι αναπόφευκτο;
```
Evidence: See next edit.

OLD:
```
Αυτό είναι <strong>λογικά αναπόφευκτο</strong>, ακόμα κι αν είναι αντίθετο με τη διαίσθηση. Είναι γνωστό
```
NEW:
```
Το συμπέρασμα στηρίζεται σε δύο παραδοχές: ότι κάθε παράδειγμα ενός κανόνα τον επιβεβαιώνει, και ότι ό,τι επιβεβαιώνει μια πρόταση επιβεβαιώνει και κάθε ισοδύναμή της. Όποιος απορρίπτει μία από τις δύο δεν είναι υποχρεωμένος να το δεχτεί. Το επιχείρημα είναι γνωστό
```
Evidence: «Logically inevitable» is false. Wikipedia raw «Raven paradox»: «A resolution to the paradox must reject at least one out of: negative instances having no influence, equivalence condition, or validation by positive instances».

OLD:
```
ανάμεσα στη λογική επαγωγή και τη διαίσθησή μας για το τι πραγματικά μετράει ως «απόδειξη».
</p>
```
NEW:
```
ανάμεσα στην επαγωγική λογική και τη διαίσθησή μας για το τι πραγματικά μετράει ως ένδειξη υπέρ μιας πρότασης.
</p>
<p>
Μια συνηθισμένη απάντηση, με πιθανότητες κατά Bayes, είναι ότι το μήλο όντως προσφέρει ένδειξη, αλλά απειροελάχιστη: τα μη μαύρα αντικείμενα είναι ασύγκριτα περισσότερα από τα κοράκια. Ένα μαύρο κοράκι αποτελεί πολύ ισχυρότερη ένδειξη. Σε καμία περίπτωση πάντως το μήλο δεν <em>αποδεικνύει</em> ότι όλα τα κοράκια είναι μαύρα.
</p>
```
Evidence: The post gave no resolution. Same article: «One of the most popular proposed resolutions is to accept the conclusion that the observation of a green apple provides evidence that all ravens are black but to argue that the amount of confirmation provided is very small, due to the large discrepancy between the number of ravens and the number of non-black objects» (I. J. Good 1960). «evidence» is ένδειξη, not απόδειξη.

## 47 — Κανόνας και εξαίρεση
OLD:
```
alt="Painterly fantasy illustration of a winding cobblestone path at golden hour, lined with weathered stone road signs carved as arrows. The signs form an infinite ouroboros-style loop and spiral into the distance, with large circular stone arches framing the path. Warm orange and amber light casts long dramatic shadows; one sign appears cracked or reversed. Dreamlike atmospheric landscape with rich textures of stone and wood, no readable text."
```
NEW:
```
alt="Λιθόστρωτο μονοπάτι με πέτρινες πινακίδες-βέλη και κυκλικές αψίδες, η μία μέσα στην άλλη"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
"Αν κάθε κανόνας έχει μια εξαίρεση, τότε πρέπει να υπάρχει μια εξαίρεση στον κανόνα ότι κάθε κανόνας έχει μια εξαίρεση."
```
NEW:
```
«Αν κάθε κανόνας έχει μια εξαίρεση, τότε πρέπει να υπάρχει μια εξαίρεση στον κανόνα ότι κάθε κανόνας έχει μια εξαίρεση.»
```
Evidence: Greek quotation marks.

OLD:
```
🌀 Γιατί είναι τόσο κομψό
```
NEW:
```
🌀 Πού οδηγεί
```
Evidence: The paragraph below is now an argument.

OLD:
```
οδηγούμαστε σε ένα γοητευτικό δίλημμα: αν ισχύει καθολικά, τότε πρέπει να έχει και η ίδια μια εξαίρεση — δηλαδή δεν ισχύει καθολικά. Αν όμως δεν ισχύει καθολικά, τότε υπάρχουν κανόνες χωρίς εξαίρεση — που είναι ακριβώς αυτό που θα σήμαινε να είναι η ίδια η εξαίρεση.
```
NEW:
```
βλέπουμε το εξής: αν ισχύει καθολικά, τότε πρέπει να έχει και η ίδια μια εξαίρεση, δηλαδή να υπάρχει κανόνας χωρίς εξαίρεση. Άρα δεν ισχύει καθολικά. Αν πάλι δεν ισχύει καθολικά, δεν προκύπτει καμία αντίφαση: υπάρχει απλώς τουλάχιστον ένας κανόνας χωρίς εξαίρεση. Επομένως η πρόταση είναι ψευδής.
```
Evidence: The original claimed a dilemma. Let R = «every rule has an exception». R true ⇒ R has an exception ⇒ some rule has none ⇒ R false. R false ⇒ some rule has no exception, which is consistent. So R is false; no two-sided contradiction.

OLD:
```
είναι στενός συγγενής διάσημων λογικών παραδόξων, όπως το «Παράδοξο του Ψεύτη» («Αυτή η πρόταση είναι ψευδής»).
```
NEW:
```
θυμίζει το «Παράδοξο του Ψεύτη» («Αυτή η πρόταση είναι ψευδής»), αλλά με μια διαφορά: η πρόταση του ψεύτη δίνει αντίφαση και αν τη δεχτούμε και αν την απορρίψουμε, ενώ η δική μας μόνο αν τη δεχτούμε.
```
Evidence: Follows from the case check above; Wikipedia raw «Liar paradox»: contradiction under both assumptions.

## 48 — Τροχός Αριστοτέλη
OLD:
```
alt="Ακριβές διάγραμμα παράδοξου Αριστοτέλη με δύο ομόκεντρους κύκλους, εξωτερικός σε συμπαγή γραμμή ΑΒ και εσωτερικός σε διακεκομμένη γραμμή CD που δεν προεκτείνεται πέραν των σημείων C και D, με μικρό κενό ανάμεσα στις δύο γραμμές, 16:9"
```
NEW:
```
alt="Δύο ομόκεντροι κύκλοι πριν και μετά το κύλισμα, με τα ευθύγραμμα τμήματα AB και CD"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
<title>🤔 Έχουν όλοι οι κύκλοι την ίδια περίμετρο; Ένα μαθηματικό παράδοξο</title>
```
NEW:
```

```
Evidence: Page-head element left inside the article body.

OLD:
```
<meta content="Ένα εντυπωσιακό γεωμετρικό παράδοξο φαίνεται να αποδεικνύει ότι όλοι οι κύκλοι έχουν την ίδια περίμετρο. Πού βρίσκεται το κρυφό λάθος;" name="description"></meta>
```
NEW:
```

```
Evidence: Page-head element left inside the article body.

OLD:
```
Πάτα «Εκκίνηση» και παρακολούθησε γιατί η διαίσθησή μας ξεγελιέται.
```
NEW:
```
Πατήστε «Εκκίνηση» και συγκρίνετε τη διαδρομή του μικρού κύκλου με την περίμετρό του. Με την επιλογή «ολίσθηση» φαίνεται με πορτοκαλί το κομμάτι που δεν καλύπτεται από την κύλιση.
```
Evidence: Plural address as in the rest of the blog; explains the corrected tool.

OLD:
```
<input id="awp-ratio" max="0.85" type="range" value="0.5" />
```
NEW:
```
<input id="awp-ratio" max="0.85" min="0.2" step="0.01" type="range" value="0.5" />
```
Evidence: The slider was dead: without a step attribute the step is 1 counted from 0.5, so no other value fits below 0.85. Chromium test, setting 0.2, 0.3, 0.7, 0.85: old page reads back 0.5 every time, new page 0.2, 0.3, 0.7, 0.85.

OLD:
```
Μικρός / Μεγάλος
```
NEW:
```
Λόγος r/R
```
Evidence: What the slider sets.

OLD:
```
>πr</span>
```
NEW:
```
>2πr</span>
```
Evidence: Circumference is 2πr.

OLD:
```
περίμετρος μεγάλου<
```
NEW:
```
περίμετρος μεγάλου (R = 1)<
```
Evidence: Unit for the numbers of the corrected tool.

OLD:
```
μικρός κύκλος (ολισθαίνει)
```
NEW:
```
μικρός κύκλος (περιστρέφεται και ολισθαίνει)
```
Evidence: It also rotates.

OLD:
```
flex: 1; min-width: 180px;
```
NEW:
```
flex: 1; min-width: 230px;
```
Evidence: At 600 px the slider overlapped the next checkbox (screenshot).

OLD:
```
(function(){
  const canvas = document.getElementById('awp-c');
  const ctx = canvas.getContext('2d');
  const wrap = canvas.parentElement;
  const playBtn = document.getElementById('awp-play');
  const resetBtn = document.getElementById('awp-reset');
  const ratioSlider = document.getElementById('awp-ratio');
  const trailsCheck = document.getElementById('awp-trails');
  const slipCheck = document.getElementById('awp-slip');
  const statBig = document.getElementById('awp-s-big');
  const statSmall = document.getElementById('awp-s-small');
  const statTravel = document.getElementById('awp-s-travel');

  let R = 70, r = 35, cx = 150, groundY = 230;
  let angle = 0, running = false, animId = null;
  let trailBig = [], trailSmall = [];
  const maxAngle = Math.PI * 2;

  function resize() {
    const dpr = window.devicePixelRatio || 1;
    const w = wrap.clientWidth, h = wrap.clientHeight;
    canvas.width = w * dpr; canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    R = Math.min(w, h) * 0.22;
    r = R * parseFloat(ratioSlider.value);
    cx = w * 0.22;
    draw();
  }

  function updateStats() {
    statBig.textContent = (2 * Math.PI * R / 50).toFixed(2) + 'π';
    statSmall.textContent = (2 * Math.PI * r / 50).toFixed(2) + 'π';
    statTravel.textContent = (R * angle / 50).toFixed(2) + 'π';
  }

  function draw() {
    const w = wrap.clientWidth, h = wrap.clientHeight;
    ctx.clearRect(0, 0, w, h);

    ctx.strokeStyle = '#a1a1a6';
    ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(0, groundY); ctx.lineTo(w, groundY); ctx.stroke();
    ctx.fillStyle = '#86868b';
    ctx.font = '12px Arial';
    ctx.fillText('A', 10, groundY + 14);

    if (trailsCheck.checked) {
      ctx.strokeStyle = '#0b57d0';
      ctx.lineWidth = 2;
      ctx.beginPath();
      trailBig.forEach((p, i) => { if (i === 0) ctx.moveTo(p.x, p.y); else ctx.lineTo(p.x, p.y); });
      ctx.stroke();

      ctx.strokeStyle = '#c41e3a';
      ctx.setLineDash([6, 4]);
      ctx.beginPath();
      trailSmall.forEach((p, i) => { if (i === 0) ctx.moveTo(p.x, p.y); else ctx.lineTo(p.x, p.y); });
      ctx.stroke();
      ctx.setLineDash([]);
    }

    const bigX = cx + R * angle;
    const smallX = cx + R * angle;

    ctx.strokeStyle = '#c41e3a';
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.arc(smallX, groundY - r, r, 0, Math.PI * 2); ctx.stroke();

    ctx.strokeStyle = '#0b57d0';
    ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.arc(bigX, groundY - R, R, 0, Math.PI * 2); ctx.stroke();

    ctx.globalAlpha = 0.35;
    ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(bigX, groundY - R); ctx.lineTo(bigX + R * Math.sin(angle), groundY - R + R * Math.cos(angle)); ctx.stroke();
    ctx.strokeStyle = '#c41e3a';
    ctx.beginPath(); ctx.moveTo(smallX, groundY - r); ctx.lineTo(smallX + r * Math.sin(angle), groundY - r + r * Math.cos(angle)); ctx.stroke();
    ctx.globalAlpha = 1;

    ctx.fillStyle = '#0b57d0';
    ctx.beginPath(); ctx.arc(bigX, groundY, 4, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#c41e3a';
    ctx.beginPath(); ctx.arc(smallX, groundY, 4, 0, Math.PI * 2); ctx.fill();

    if (slipCheck.checked) {
      const slip = (R - r) * angle;
      ctx.strokeStyle = '#f39c12';
      ctx.lineWidth = 2;
      ctx.setLineDash([3, 3]);
      ctx.beginPath(); ctx.moveTo(smallX, groundY + 12); ctx.lineTo(smallX + slip, groundY + 12); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = '#f39c12';
      ctx.font = '11px Arial';
      ctx.fillText('ολίσθηση', smallX + slip/2 - 18, groundY + 26);
    }

    if (angle > 0.1) {
      ctx.fillStyle = '#6e6e73';
      ctx.font = '12px Arial';
      ctx.fillText('B', bigX + 6, groundY + 14);
      ctx.fillText('D', smallX + 6, groundY + 14);
    }
    if (angle > 0.2) {
      ctx.fillStyle = '#1f2937';
      ctx.font = '13px Arial';
      ctx.fillText('AB = CD = ' + (R * angle / 50).toFixed(2) + 'π', cx + (R*angle)/2 - 35, groundY - 8);
    }
  }

  function step() {
    if (!running) return;
    angle += 0.015;
    if (angle > maxAngle) { angle = maxAngle; running = false; playBtn.textContent = '▶ Εκκίνηση'; }
    const bigX = cx + R * angle;
    const smallX = cx + R * angle;
    trailBig.push({ x: bigX, y: groundY });
    trailSmall.push({ x: smallX, y: groundY });
    updateStats(); draw();
    if (running) animId = requestAnimationFrame(step);
  }

  playBtn.addEventListener('click', () => {
    if (running) { running = false; playBtn.textContent = '▶ Συνέχεια'; cancelAnimationFrame(animId); }
    else { if (angle >= maxAngle) { angle = 0; trailBig = []; trailSmall = []; } running = true; playBtn.textContent = '⏸ Παύση'; step(); }
  });

  resetBtn.addEventListener('click', () => {
    running = false; playBtn.textContent = '▶ Εκκίνηση'; cancelAnimationFrame(animId);
    angle = 0; trailBig = []; trailSmall = []; updateStats(); draw();
  });

  ratioSlider.addEventListener('input', () => {
    r = R * parseFloat(ratioSlider.value);
    if (!running) { trailBig = []; trailSmall = []; angle = 0; updateStats(); draw(); }
  });

  trailsCheck.addEventListener('change', draw);
  slipCheck.addEventListener('change', draw);
  window.addEventListener('resize', resize);
  resize(); updateStats();
})();
```
NEW:
```
(function(){
  const canvas = document.getElementById('awp-c');
  const ctx = canvas.getContext('2d');
  const wrap = canvas.parentElement;
  const playBtn = document.getElementById('awp-play');
  const resetBtn = document.getElementById('awp-reset');
  const ratioSlider = document.getElementById('awp-ratio');
  const trailsCheck = document.getElementById('awp-trails');
  const slipCheck = document.getElementById('awp-slip');
  const statBig = document.getElementById('awp-s-big');
  const statSmall = document.getElementById('awp-s-small');
  const statTravel = document.getElementById('awp-s-travel');
  const groundY = 230, maxAngle = Math.PI * 2;
  let R = 40, cx = 50, angle = 0, running = false, animId = null;
  const ratio = () => parseFloat(ratioSlider.value);
  const piText = (x) => x.toFixed(2).replace('.', ',') + 'π';
  function line(x1, y1, x2, y2, color, width, dash) {
    ctx.strokeStyle = color; ctx.lineWidth = width; ctx.setLineDash(dash || []);
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); ctx.setLineDash([]);
  }
  function circle(x, y, rad, color, width) {
    ctx.strokeStyle = color; ctx.lineWidth = width;
    ctx.beginPath(); ctx.arc(x, y, rad, 0, Math.PI * 2); ctx.stroke();
  }
  function dot(x, y, color) {
    ctx.fillStyle = color; ctx.beginPath(); ctx.arc(x, y, 4, 0, Math.PI * 2); ctx.fill();
  }
  function text(s, x, y, color) {
    ctx.fillStyle = color; ctx.font = '13px Arial'; ctx.fillText(s, x, y);
  }
  function resize() {
    const dpr = window.devicePixelRatio || 1;
    const w = wrap.clientWidth, h = wrap.clientHeight;
    canvas.width = w * dpr; canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    R = Math.min(h * 0.25, (w - 20) / (2 * Math.PI + 2));
    cx = R + 10;
    draw();
  }
  function updateStats() {
    statBig.textContent = piText(2);
    statSmall.textContent = piText(2 * ratio());
    statTravel.textContent = piText(angle / Math.PI);
  }
  function draw() {
    const w = wrap.clientWidth, h = wrap.clientHeight;
    const r = R * ratio(), x = cx + R * angle, centerY = groundY - R, smallY = centerY + r;
    ctx.clearRect(0, 0, w, h);
    line(0, groundY, w, groundY, '#a1a1a6', 1);
    if (trailsCheck.checked) {
      line(cx, groundY, x, groundY, '#0b57d0', 3);
      line(cx, smallY, x, smallY, '#c41e3a', 2, [6, 4]);
    }
    if (slipCheck.checked) {
      line(cx + r * angle, smallY, x, smallY, '#f39c12', 5);
      text('ολίσθηση: ' + piText((1 - ratio()) * angle / Math.PI), 10, 40, '#b36b00');
    }
    circle(x, centerY, R, '#0b57d0', 2.5);
    circle(x, centerY, r, '#c41e3a', 2);
    const ex = x - R * Math.sin(angle), ey = centerY + R * Math.cos(angle);
    line(x, centerY, ex, ey, '#86868b', 1.5);
    dot(ex, ey, '#0b57d0');
    dot(x - r * Math.sin(angle), centerY + r * Math.cos(angle), '#c41e3a');
    text('A', cx - 4, groundY + 18, '#0b57d0');
    text('C', cx - 16, smallY + 4, '#c41e3a');
    if (angle > 0.5) {
      text('B', x - 4, groundY + 18, '#0b57d0');
      text('D', x + 8, smallY + 4, '#c41e3a');
      text('AB = CD = ' + piText(angle / Math.PI), 10, 20, '#1f2937');
    }
  }
  function step() {
    if (!running) return;
    angle = Math.min(angle + 0.015, maxAngle);
    if (angle === maxAngle) { running = false; playBtn.textContent = '▶ Εκκίνηση'; }
    updateStats(); draw();
    if (running) animId = requestAnimationFrame(step);
  }
  playBtn.addEventListener('click', () => {
    if (running) { running = false; playBtn.textContent = '▶ Συνέχεια'; cancelAnimationFrame(animId); }
    else { if (angle === maxAngle) angle = 0; running = true; playBtn.textContent = '⏸ Παύση'; step(); }
  });
  resetBtn.addEventListener('click', () => {
    running = false; playBtn.textContent = '▶ Εκκίνηση'; cancelAnimationFrame(animId);
    angle = 0; updateStats(); draw();
  });
  ratioSlider.addEventListener('input', () => { updateStats(); draw(); });
  trailsCheck.addEventListener('change', draw);
  slipCheck.addEventListener('change', draw);
  window.addEventListener('resize', resize);
  resize(); updateStats();
})();
```
Evidence: Errors of the old script: (1) the small circle was drawn at centre height groundY−r, i.e. touching the ground, not concentric with the big one (2) the numbers had π twice: (2·Math.PI·R/50)+"π" (3) A was at x = 10, not at the start, C was missing (4) at 340 px width the wheel left the canvas (R = 66, cx = 75, cx+2πR = 490 > 340) (5) the slip segment was drawn beyond the wheel. New script: same ids and controls, units R = 1, AB = CD = 2π, slip = 2π(1−r/R). Tested in Chromium at page widths 390 and 640 px, no script errors, no horizontal overflow.

OLD:
```
Ο μικρός κύκλος <strong>δεν κυλάει</strong>. Κάθε στιγμή, διαφορετικό σημείο της περιφέρειάς του βρίσκεται στο χαμηλότερο σημείο. Δεν είναι το ίδιο υλικό σημείο που «ξετυλίγεται» — ο κύκλος <strong>ολισθαίνει</strong> προς τα εμπρός.
```
NEW:
```
Ο μικρός κύκλος <strong>δεν κυλάει χωρίς ολίσθηση</strong> πάνω στην ευθεία CD. Το χαμηλότερο σημείο του μεγάλου κύκλου έχει κάθε στιγμή ταχύτητα μηδέν ως προς το έδαφος. Το χαμηλότερο σημείο του μικρού όμως κινείται προς τα εμπρός με ταχύτητα (R − r)ω, όπου ω η γωνιακή ταχύτητα του τροχού: ο μικρός κύκλος περιστρέφεται και συγχρόνως <strong>ολισθαίνει</strong>.
```
Evidence: The old reason (a different point is lowest each moment) holds equally for the big circle, so it explains nothing. Velocity of lowest point = Rω − rω.

OLD:
```
Η απόσταση που διανύει ο μικρός κύκλος προκύπτει από <strong>ολίσθηση + περιστροφή</strong>, όχι από καθαρό κύλισμα. Το ίχνος CD δημιουργείται από άπειρα διαφορετικά σημεία, όχι από ένα που κάνει πλήρη περιστροφή.
```
NEW:
```
Σε μία πλήρη στροφή ο μικρός κύκλος διανύει 2πR = 2πr + 2π(R − r): το πρώτο μέρος αντιστοιχεί στην περίμετρό του και το δεύτερο είναι <strong>ολίσθηση</strong>. Κάθε σημείο του μικρού κύκλου αγγίζει βέβαια την CD μία φορά, όπως κάθε σημείο του μεγάλου αγγίζει την AB. Αυτή η αντιστοίχιση ένα προς ένα όμως δεν σημαίνει ότι τα μήκη είναι ίσα.</p>
<p>Το πρόβλημα βρίσκεται στα <em>Μηχανικά</em>, έργο που αποδίδεται στον Αριστοτέλη, αλλά πιθανότατα γράφτηκε από μεταγενέστερο μέλος της σχολής του.
```
Evidence: AB is also traced by infinitely many different points, so the old sentence was no explanation. 2πR = 2πr + 2π(R−r) identity. Wikipedia raw «Aristotle's wheel paradox»: «described in the Greek work Mechanica, traditionally attributed to Aristotle, but widely believed to have been written by a later member of his school».

## 49 — Russell
OLD:
```
alt="Οριζόντια 16:9 εικονογράφηση του Bertrand Russell με βικτωριανό μπορντώ και χρυσό κοστούμι, περιτριγυρισμένος από ημιδιαφανείς σπειροειδείς κύκλους που συμβολίζουν το παράδοξο των συνόλων που δεν ανήκουν στον εαυτό τους"
```
NEW:
```
alt="Εικονογράφηση του Bertrand Russell σε προχωρημένη ηλικία μπροστά σε ημιδιαφανείς κύκλους με σπείρες"
```
Evidence: The alt text was a leftover image-generation prompt; replaced after viewing the image.

OLD:
```
στο Trelleck/Monmouth της Ουαλίας (18 Μαΐου 1872 – 2 Φεβρουαρίου 1970).
```
NEW:
```
στο Trellech του Monmouthshire, στη σημερινή Ουαλία, και πέθανε στις <strong>2 Φεβρουαρίου 1970</strong>.
```
Evidence: Wikipedia raw: «born at Ravenscroft, a country house in Trellech, Monmouthshire»; «Though today in Wales, Monmouthshire's status was ambiguous at the time»; death 1970-02-02. Repeated birth date removed.

OLD:
```
ήταν εκείνος που το 1814 επισκέφτηκε, κατ' εντολή της βρετανικής κυβέρνησης, τον Ναπολέοντα στην εξορία, και έγινε
```
NEW:
```
συνάντησε τον Δεκέμβριο του 1814 τον Ναπολέοντα, εξόριστο στην Έλβα, και έγινε
```
Evidence: Wikipedia raw «John Russell, 1st Earl Russell»: «Russell had a 90-minute meeting with Napoleon in December 1814, during the former emperor's exile at Elba»; nothing there about a government order.

OLD:
```
Έμεινε στην ιστορία για το <strong>Reform Bill</strong> — έναν εκλογικό νόμο που περιόριζε τα πολιτικά προνόμια των αριστοκρατών.
```
NEW:
```
Ήταν από τους βασικούς εισηγητές του <strong>Reform Act</strong> του 1832, του νόμου που αναμόρφωσε το εκλογικό σύστημα και κατάργησε πολλές μικρές περιφέρειες με ελάχιστους ψηφοφόρους.
```
Evidence: Same article: «He was one of the principal architects of the Reform Act 1832»; «chosen to introduce the bill in March 1831». Wikipedia raw «Reform Act 1832», provisions, «Abolition of seats» (rotten boroughs).

OLD:
```
Το γενεαλογικό δέντρο του Russell είναι ριζωμένο στον ανανεωτισμό των Whigs, και ξεκινά με τον Λόρδο William Russell, ο οποίος εκτελέστηκε το 1683 επειδή πήρε μέρος σε απόπειρα κατά των Stuarts. Όταν ο Bertrand Russell ήταν 3 ετών, πέθαναν οι γονείς του, και έτσι ανατράφηκε, μαζί με τον μεγαλύτερο αδελφό του Frank, από τον παππού και τη γιαγιά του.
```
NEW:
```
Οι Russell ήταν μία από τις μεγάλες οικογένειες των Whigs. Γνωστός πρόγονος ήταν ο Λόρδος William Russell, που εκτελέστηκε το 1683 για προδοσία, μετά την αποκάλυψη της συνωμοσίας του Rye House εναντίον του Καρόλου Β΄. Η μητέρα του Bertrand πέθανε το 1874, όταν εκείνος ήταν 2 ετών, και ο πατέρας του τον Ιανουάριο του 1876. Έτσι ανατράφηκε, μαζί με τον μεγαλύτερο αδελφό του Frank, στο σπίτι του παππού και της γιαγιάς του.
```
Evidence: Wikipedia raw «Bertrand Russell»: «prominent in England for several centuries … coming to power … with the rise of the Tudor dynasty» (so the family does not begin with William); «In June 1874 Russell's mother died of diphtheria … In January 1876, his father died of bronchitis»; born May 1872, so aged 2 and 3. «William Russell, Lord Russell»: tried and convicted of treason after the Rye House Plot against Charles II was disclosed, executed 1683.

OLD:
```
Όπως έγραψε αργότερα ο ίδιος, εκείνο που τον προβλημάτιζε ήταν η «τυφλή αποδοχή» των αξιωμάτων — ένα ερώτημα που αργότερα θα αντιμετώπιζε στο πλαίσιο της Μαθηματικής Λογικής.
```
NEW:
```
Όπως έγραψε αργότερα ο ίδιος, του είχαν πει ότι ο Ευκλείδης αποδεικνύει όσα λέει και απογοητεύτηκε που ξεκινούσε από αξιώματα. Όταν ρώτησε γιατί να τα δεχτεί, ο αδελφός του απάντησε ότι αλλιώς δεν μπορούν να προχωρήσουν. Η αμφιβολία για τις αφετηρίες των μαθηματικών τον συνόδευσε και στο μετέπειτα έργο του.
```
Evidence: The quoted words «τυφλή αποδοχή» could not be traced. Autobiography, vol. 1, as quoted at russell-j.com/beginner/AB11-290.HTM: «I had been told that Euclid proved things, and was much disappointed that he started with axioms»; «If you don’t accept them we cannot go on»; the doubt about the premisses of mathematics «remained with me, and determined the course of my subsequent work».

OLD:
```
Και οι δύο απαντήσεις οδηγούν σε αντίφαση.
</p>
```
NEW:
```
Και οι δύο απαντήσεις οδηγούν σε αντίφαση.
</p>
<p>
Το συμπέρασμα είναι ότι δεν υπάρχει τέτοιο σύνολο \( A \): δεν μπορούμε να δεχόμαστε ότι κάθε ιδιότητα ορίζει ένα σύνολο. Ο Russell βρήκε το παράδοξο το 1901. Το 1908 προτάθηκαν δύο διέξοδοι, η θεωρία τύπων του ίδιου και τα αξιώματα του Zermelo, από τα οποία προήλθε η σημερινή θεωρία Zermelo–Fraenkel. Σε αυτήν δεν υπάρχει ούτε το «σύνολο όλων των συνόλων» που χρησιμοποιήσαμε πιο πάνω ως παράδειγμα.
</p>
```
Evidence: The post stopped at the contradiction. Wikipedia raw «Russell's paradox»: 1901; «Two influential ways of avoiding the paradox were both proposed in 1908: Russell's own type theory and the Zermelo set theory … developed into the standard Zermelo–Fraenkel set theory».

## DUP 46 pd6#11
KEEP 46 (8580963884719377546) / DELETE pd6#11 (7934543735966260343). Same paradox in five lines, no comments, nothing of its own, and it wrongly concludes from green apples that «Άρα τα κοράκια είναι μαύρα».

## DUP 38 pd3#23
KEEP 38 (1117193976800355308) / DELETE pd3#23 (6035879055054728160). Short text on the same sentence, no comments. Its main claim («αληθής αν και μόνο αν είναι ψευδής») is false and post 38 now contains the correct resolution and the liar comparison.

## DUP 35 pd5#38
KEEP 35 (7751380945582267070) / DELETE pd5#38 (6888337916070352378). Same algebra, only the question «Πού βρίσκεται το λάθος;», no comments.
Also pd5#34 (7097359342763971357) is the same algebra with no explanation, but it has one reader comment that finds the omitted 2^ν: suggest keeping it because of the comment and linking it to 35.

## DUP 37 pd2#42
KEEP 37 (7703388494715925545) / DELETE pd2#42 (6744349355399022433). Short version of the same three steps, no comments; its only extra (2^m·3^n) is now in 37.

## DUP 37 pd2#13
KEEP 37 (7703388494715925545) / DELETE pd2#13 (3692206442763498759). Bilingual text with only the n+1 and 2n steps, no comments, wholly contained in 37.

## DUP 37 pd5#15
KEEP 37 (7703388494715925545) / DELETE pd5#15 (4777061758962735123). Two English sentences and a «Read more» link, no comments.

## DUP 48 pd5#6
KEEP 48 (3182397819633295093) / DELETE pd5#6 (8642013794405928023). Three sentences ending in the false «όλοι οι κύκλοι έχουν την ίδια περιφέρεια», without explanation, plus an animation; no comments. The interactive tool of 48 (after the correction) shows the same.

## DUP 45 5448509442408045992
KEEP 45 (7636558096222956961, has a reader comment) / DELETE 5448509442408045992 (https://www.eisatopon.gr/2025/08/blog-post_4421.html, label Interview Questions). Same question with jars, no answer, no comments. Another post, 1453246525786728695 («Νερό και κρασί», Γρίφοι), has the same riddle with its own answer and was already edited: keep or merge, owner's choice.

## IMG 38: diagram text is wrong. It says «If statement is a LIE → Not all Cretans are liars → Contradiction» and «no consistent truth value». Correct: if false, at least one Cretan is not a liar, no contradiction; the ribbon should read «The statement can simply be false». The corrected text warns the reader.

## IMG 43: the timeline is impossible and the caption describes something else. t₁ = 5 s (ball approaches) and t₂ = 5 s (collision) are the same moment; ball B comes from the right side, though the EXIT is bottom left; the younger ball is deflected toward the EXIT, not away from the ENTRANCE at top right; the box says that the collision makes the ball enter the wormhole («consistent self-causing loop»), which is the Echeverria–Klinkhammer solution, not Polchinski's paradox; the legend is garbled («Ball t₃»). Should show: ball heads for the ENTRANCE (say t = 0), collision t = 5 s, entry would be t = 10 s, exit in the past t = 4 s, older ball coming from the EXIT and knocking the younger one off its path.

## IMG 34: the arrows between X, Y, Z go both ways (inner double-headed arrows, outer cycle X→Z→Y→X), so no direction of preference can be read. Should show one cycle X → Y → Z → X («X beats Y» etc.). The text is right.

## IMG 37: door numbers contradict each other (frame «1» with door «2», frame «5» with door «3», wall «3», left side 1, 2, 3, 6, 4, 6, 5). Decorative, but the numbering is the point of the story: doors should read 1, 2, 3, 4, … once each.

## TITLE 34: Το παράδοξο του Κοντορσέ: Όταν η πλειοψηφία προτιμά X από Y, Y από Z και Z από X
## TITLE 35: Η «απόδειξη» ότι 1 + 2 + 4 + 8 + … = −1: Πού βρίσκεται το λάθος;
## TITLE 36: Το παράδοξο της σκάλας στη σχετικότητα: Χωράει σκάλα 5 m σε γκαράζ 4 m;
## TITLE 37: Το ξενοδοχείο του Hilbert: Πώς χωρούν άπειροι νέοι πελάτες σε γεμάτο ξενοδοχείο
## TITLE 38: Παράδοξο του Επιμενίδη: Είναι αντίφαση το «όλοι οι Κρήτες είναι ψεύτες»;
## TITLE 39: Το ασανσέρ των Gamow και Stern: Γιατί στον 2ο όροφο κατεβαίνει και στον 6ο ανεβαίνει;
## TITLE 40: Κατάθεση 50 δολαρίων και υπόλοιπα που αθροίζουν 51: Από πού βγαίνει το 1 δολάριο;
## TITLE 41: Τα δύο φεγγάρια του Άρη στα «Ταξίδια του Γκιούλιβερ» (1726) και οι πραγματικές τιμές
## TITLE 42: Μισοάδειο = μισογεμάτο, άρα άδειο = γεμάτο; Πού είναι το λάθος
## TITLE 43: Παράδοξο του Polchinski: Μια μπάλα μπιλιάρδου χτυπά τον παλαιότερο εαυτό της
## TITLE 44: «Αληθές είναι μόνο ό,τι αποδεικνύεται επιστημονικά»: Μια πρόταση που αυτοαναιρείται
## TITLE 45: Ένα κουταλάκι κρασί στο νερό και πίσω: Περισσότερο κρασί στο νερό ή νερό στο κρασί;
## TITLE 46: Το παράδοξο του Hempel: Επιβεβαιώνει ένα κόκκινο μήλο ότι όλα τα κοράκια είναι μαύρα;
## TITLE 47: «Κάθε κανόνας έχει εξαίρεση»: Έχει εξαίρεση και αυτός ο κανόνας;
## TITLE 48: Ο τροχός του Αριστοτέλη: Έχουν όλοι οι κύκλοι την ίδια περίμετρο;
## TITLE 49: Bertrand Russell: Η οικογένεια, τα παιδικά χρόνια και το παράδοξο των συνόλων

## UNVERIFIED
Nothing remains open in the text after the edits. The «τυφλή αποδοχή» quotation of post 49 was searched (web search on the Autobiography, Euclid passage) and not found; it is replaced by the traced passage.

## NOTES
- 48: the image shows AB = 836 px for a radius of 286 px, i.e. 0.465 of 2πR, so it is not to scale for a full turn. Acceptable as a sketch. The interactive tool was broken (dead slider, non-concentric circle, double π) and is rewritten; it uses <style> and <script>, which must survive the build script.
- 35: faint background digits in the image (35, 34, 18, 12) are not powers of 2; decorative.
- 36: the runner in the image is not carrying the ladder; decorative.
- 40: a different post (159866935641085958, withdrawals of 100 dollars, balances 97) treats the same idea with other numbers: keep both. 1519290664475589465 is the hotel riddle, another subject.
- 39: 5674007481189541667 (15 floors, single lift, short riddle) has the same idea without Gamow–Stern or Knuth: keep both.
- 34: pd2#21 (social choice in general), pd4#11 and pd5#23 (Arrow) have other content: keep. pd4#11 and pd5#23 are the same article: the groups of those batches should choose.
- 37: pd3#5 (uncountably many guests) and pd3#19 (longer, method p_k^n) have own content: keep. 48: pd3#17 (hexagons) and pd3#27 (velocities) keep; pd5#20 is one picture and a GeoGebra link: judge in pd5.
- 43: grandfather-paradox posts of the map do not mention Polchinski: no duplicate.
- 42 and 45: each has one reader comment that answers the question; the answers are now in the text too.
- 49: the paradox itself is also in 13 and 31, but this post is a biography: keep.
- Checked and correct as they stand: Python output of 34; dates 1743–1794, 1877, 1936, 1931; Swift's figures; the references to Puzzle-Math 1958 and Knuth 1969.

## DESC
- 34: Με τρεις ισάριθμες ομάδες ψηφοφόρων η πλειοψηφία προτιμά κυκλικά X, Y, Z. Επαλήθευση με Python και σύγκριση με τις μεθόδους Μπόρντα και Κόπλαντ.
- 35: Ένας απλός πολλαπλασιασμός επί 2 φαίνεται να δίνει 1 + 2 + 4 + 8 + … = −1. Το λάθος, και το πλαίσιο όπου το −1 έχει νόημα.
- 36: Μια σκάλα που κινείται με 0,8c χωράει σε μικρότερο γκαράζ για τον έναν παρατηρητή, όχι για τον άλλον. Η λύση με τη σχετικότητα της ταυτοχρονίας.
- 37: Ένα γεμάτο ξενοδοχείο με άπειρα δωμάτια δέχεται έναν, άπειρους ή άπειρα λεωφορεία πελάτες. Οι αντιστοιχίσεις και η ιστορία από τον Hilbert στον Gamow.
- 38: Ο Κρητικός Επιμενίδης λέει ότι όλοι οι Κρήτες είναι ψεύτες. Γιατί δεν προκύπτει αντίφαση και τι γράφει ο Αριστοτέλης για κάτι παρόμοιο.
- 39: Οι Gamow και Stern έβλεπαν το πρώτο ασανσέρ να έρχεται πέντε φορές στις έξι από την ίδια κατεύθυνση. Η εξήγηση και η διόρθωση του Knuth για δύο ασανσέρ.
- 40: Οι αναλήψεις αθροίζουν 50 δολάρια, τα υπόλοιπα 51. Γιατί το άθροισμα των υπολοίπων δεν λέει τίποτα για τα χρήματα του λογαριασμού.
- 41: Ο Swift περιέγραψε το 1726 δύο δορυφόρους του Άρη με αποστάσεις και περιόδους. Σύγκριση με τον Φόβο και τον Δείμο, που ανακαλύφθηκαν το 1877.
- 42: Από το «μισοάδειο = μισογεμάτο» πολλαπλασιάζουμε επί 2 και βγαίνει «άδειο = γεμάτο». Πού βρίσκεται το λάθος του επιχειρήματος;
- 43: Μια μπάλα μπιλιάρδου περνά από σκουληκότρυπα στο παρελθόν και εκτρέπει τον εαυτό της. Οι αυτοσυνεπείς λύσεις και η αρχή του Novikov.
- 44: Η πρόταση «καμία δήλωση δεν είναι αληθής εκτός αν αποδειχθεί επιστημονικά» δεν αντέχει το δικό της κριτήριο. Η σχέση με την Αρχή της Επαλήθευσης.
- 45: Ένα κουταλάκι κρασί πηγαίνει στο νερό και ένα κουταλάκι μείγμα επιστρέφει. Γιατί οι δύο «ξένες» ποσότητες βγαίνουν πάντα ίσες, με αριθμητικό παράδειγμα.
- 46: «Όλα τα κοράκια είναι μαύρα» ισοδυναμεί με «ό,τι δεν είναι μαύρο δεν είναι κοράκι». Τι σημαίνει αυτό για ένα κόκκινο μήλο και πώς απαντούν οι φιλόσοφοι.
- 47: Αν κάθε κανόνας έχει εξαίρεση, τότε και αυτός πρέπει να έχει. Πού οδηγεί ο συλλογισμός και σε τι διαφέρει από το παράδοξο του ψεύτη.
- 48: Δύο ομόκεντροι κύκλοι διανύουν την ίδια απόσταση σε μία στροφή, αν και έχουν άλλη περίμετρο. Διαδραστικό σχήμα και εξήγηση με την ολίσθηση.
- 49: Η καταγωγή και τα παιδικά χρόνια του Bertrand Russell, η πρώτη του επαφή με τον Ευκλείδη και το παράδοξο με το σύνολο που οδηγεί σε αντίφαση.
