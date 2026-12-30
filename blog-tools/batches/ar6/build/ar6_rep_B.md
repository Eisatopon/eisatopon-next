## DUP ar6#28 7693979807292975740 live 2604809197560321457
DELETE ar6#28, KEEP live 2604809197560321457 (Times headline, Royal Society meeting) and live 246705097603227631 (the 1919 eclipse, 0,87″/1,75″, two expeditions): together they contain everything in #28, more accurately; #28 has nothing of its own except general remarks and a fake AI newspaper page.

## DUP live 246705097603227631 live 4435232954020511343
DELETE live 4435232954020511343 (615 characters on the 29 May 1919 eclipse), KEEP live 246705097603227631: same subject, much fuller.

## DUP ar6#26 790337351364158423 live 4070479300298183634
DELETE live 4070479300298183634, KEEP ar6#26: identical title and text, word for word.

## DUP ar6#34 3827474353555975517 ar6#33 8169760345670139811
DELETE ar6#33, KEEP ar6#34: same question, same picture; #34 is fuller (finite/infinite space, balloon, sphere).

## DUP ar6#41 5353653543762594583 live 2828761122476212923
DELETE live 2828761122476212923 (raw Google Translate of the same Houston essay, same pictures), KEEP ar6#41, which is a readable article on the same material. The source link is added to #41.

## 25 — Βαρυτικό δυναμικό της Γης: Από τον νόμο του Νεύτωνα στην εξίσωση Laplace
OLD:
```
όπως \(V(r)=-GM/r\), \(\vec g=-\nabla V\) και η εξίσωση Laplace \(\nabla^2V=0\). Στα δεξιά εμφανίζεται διάγραμμα ισοδυναμικών επιφανειών με χρωματική κλίμακα, σε φόντο έναστρου ουρανού. Η εικόνα συνδυάζει ρεαλιστική αστρονομική απεικόνιση με μαθηματικά γραφικά και το λογότυπο eisatopon.gr κάτω δεξιά."
```
NEW:
```
όπως το δυναμικό V = −GM/r, το πεδίο g = −∇V και η εξίσωση Laplace ∇²V = 0. Δεξιά υπάρχει μικρή σφαίρα με χρωματική κλίμακα."
```
Evidence: Raw LaTeX in the alt attribute replaced by plain text; formulas as in the picture.

OLD:
```
η μεταβολή του δυναμικού είναι περίπου γραμμική και προκύπτει η γνώριμη σχολική σχέση
```
NEW:
```
η μεταβολή του δυναμικού είναι περίπου γραμμική. Για σώμα μάζας \(m\) η δυναμική ενέργεια είναι \(U=mV\) και, με \(g=GM/R^2\), προκύπτει η γνώριμη σχολική σχέση
```
Evidence: ΔU was used without defining U, m or g. Check: m(−GM/(R+h)+GM/R) = mGMh/(R(R+h)) ≈ m(GM/R²)h.

## 26 — Τι είναι η βαρύτητα: Νεύτωνας, Cavendish, Αϊνστάιν και τα ανοιχτά ερωτήματα
OLD:
```
 είναι η πιο θεμελιώδης αλλά και η πιο μυστηριώδης από τις τέσσερις θεμελιώδεις δυνάμεις της φύσης.
```
NEW:
```
 είναι μία από τις τέσσερις θεμελιώδεις αλληλεπιδράσεις της φύσης και ίσως η πιο μυστηριώδης.
```
Evidence: «The most fundamental» has no basis: all four are fundamental.

OLD:
```
Είναι υπεύθυνη για τα πάντα: από το ότι
```
NEW:
```
Σε αυτήν οφείλονται πολλά: από το ότι
```
Evidence: Overstatement; atoms and chemistry are due to the other interactions.

OLD:
```
Μετέθεσε το κέντρο στο Ηλιακό Σύστημα.
```
NEW:
```
Έβαλε στο κέντρο τον Ήλιο αντί για τη Γη.
```
Evidence: The sentence was meaningless; heliocentric model of De revolutionibus (1543), https://en.wikipedia.org/wiki/Copernican_heliocentrism

OLD:
```
<b>G ≈ 6.674 × 10⁻¹¹</b>
```
NEW:
```
<b>G ≈ 6,674 × 10⁻¹¹ N·m²/kg²</b>
```
Evidence: Units were missing. https://en.wikipedia.org/w/index.php?title=Gravitational_constant&action=raw

OLD:
```
Η βαρύτητα είναι περίπου <b>10⁴⁰ φορές πιο αδύναμη</b> από την ηλεκτρομαγνητική δύναμη.
```
NEW:
```
Ανάμεσα σε δύο πρωτόνια η βαρυτική έλξη είναι περίπου <b>10³⁶ φορές πιο αδύναμη</b> από την ηλεκτρική άπωση. Ανάμεσα σε ένα πρωτόνιο και ένα ηλεκτρόνιο ο λόγος είναι περίπου 2 × 10³⁹.
```
Evidence: Computed ke²/(Gm₁m₂): proton–proton 1.2355516e36, electron–proton 2.2686614e39.

OLD:
```
Το 1798, ο Henry Cavendish μέτρησε τη σταθερά <b>G</b> χρησιμοποιώντας μια 
    <b>ζυγαριά στρέψης</b> με μολύβδινες σφαίρες.
```
NEW:
```
Το 1798, ο Henry Cavendish δημοσίευσε το πρώτο εργαστηριακό πείραμα που μέτρησε τη βαρυτική έλξη, με 
    <b>ζυγό στρέψης</b> και μολύβδινες σφαίρες. Ο ίδιος έδωσε την πυκνότητα της Γης· η σταθερά <b>G</b> υπολογίστηκε αργότερα από τα δεδομένα του.
```
Evidence: «the gravitational constant does not appear explicitly in Cavendish's work. Instead, the result was originally expressed as the relative density of Earth», https://en.wikipedia.org/w/index.php?title=Cavendish_experiment&action=raw

OLD:
```
λιγότερο ακριβώς γνωστές φυσικές σταθερές
```
NEW:
```
φυσικές σταθερές που γνωρίζουμε με τη μικρότερη ακρίβεια
```
Evidence: Wording.

OLD:
```
Η βαρύτητα δεν είναι δύναμη — είναι η
```
NEW:
```
Στη Γενική Σχετικότητα (1915) η βαρύτητα δεν είναι δύναμη. Είναι η
```
Evidence: Attributed to the theory, with its year.

OLD:
```
Τα μαζικά σώματα καμπυλώνουν τον χώρο και τα αντικείμενα ακολουθούν αυτή την καμπύλη.
```
NEW:
```
Η μάζα και η ενέργεια καμπυλώνουν τον χωροχρόνο. Τα σώματα που πέφτουν ελεύθερα ακολουθούν τις «πιο ευθείες» διαδρομές του, τις γεωδαισιακές.
```
Evidence: Spacetime, not space, is curved; free bodies follow geodesics: https://en.wikipedia.org/w/index.php?title=Introduction_to_general_relativity&action=raw

OLD:
```
Την προχώρηση του περιηλίου του Ερμή
```
NEW:
```
Τη μετάπτωση του περιηλίου του Ερμή
```
Evidence: Greek term (μετάπτωση).

OLD:
```
Σε μια μαύρη τρύπα, ούτε το φως δεν μπορεί να διαφύγει.
```
NEW:
```
Από το εσωτερικό μιας μαύρης τρύπας δεν μπορεί να διαφύγει ούτε το φως.
```
Evidence: Wording.

OLD:
```
Το υποθετικό σωματίδιο της, το
```
NEW:
```
Το υποθετικό σωματίδιό της, το
```
Evidence: Accent.

OLD:
```
Οι γαλαξίες περιστρέφονται πιο γρήγορα από όσο προβλέπει η ορατή ύλη → 
    υπάρχει <b>σκοτεινή ύλη</b>.
```
NEW:
```
Οι εξωτερικές περιοχές των γαλαξιών περιστρέφονται πιο γρήγορα από όσο προβλέπει η ορατή ύλη. 
    Αυτή είναι μία από τις βασικές ενδείξεις για τη <b>σκοτεινή ύλη</b>, που δεν έχει ακόμη ανιχνευθεί άμεσα.
```
Evidence: Rotation curves are evidence, not a proof, https://en.wikipedia.org/wiki/Dark_matter

OLD:
```
Το 2015 ανιχνεύθηκαν για πρώτη φορά <b>βαρυτικά κύματα</b> από το LIGO.
```
NEW:
```
Στις 14 Σεπτεμβρίου 2015 το LIGO ανίχνευσε για πρώτη φορά απευθείας <b>βαρυτικά κύματα</b>.
```
Evidence: GW150914, https://en.wikipedia.org/w/index.php?title=First_observation_of_gravitational_waves&action=raw

## 27 — Πείραμα Cavendish (1798): Πώς ο ζυγός στρέψης έδωσε τη μάζα της Γης
OLD:
```
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhvYBYCmAgHcdlU47ZZ8WIHM7q7qj1tEuxXqf-eUHXPUSNcJk71sglLdGCjchDyyIMcN102ywWrn32u3b_PMIKbChLphSOrSosvSodvGcqFE1AGk0EBifCqw2EFNWuqOJEsi4bgpUUxybNKxhvTMynkjp0LpamHGCWCAs0fYLqSc2TgO9CK5QcL2uYpHPc/s1600/image%20(2).jpg" alt="Το Πείραμα του Cavendish (1798): Πώς Υπολογίστηκε η Μάζα της Γης"/></div>
```
NEW:
```
<div style="margin: 0 auto 18px; max-width: 600px;"><svg viewBox="0 0 600 350" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Κάτοψη του ζυγού στρέψης: δύο μικρές σφαίρες στα άκρα ράβδου έλκονται από δύο μεγάλες και η ράβδος στρέφεται λίγο" style="display:block;height:auto;max-width:100%;width:100%;"><rect x="0" y="0" width="600" height="350" fill="#ffffff"/><line x1="110" y1="170" x2="490" y2="170" stroke="#90a4ae" stroke-width="2" stroke-dasharray="8 6"/><line x1="111.0" y1="150.1" x2="489.0" y2="189.9" stroke="#6d4c41" stroke-width="7"/><circle cx="111.0" cy="150.1" r="13" fill="#455a64"/><circle cx="489.0" cy="189.9" r="13" fill="#455a64"/><circle cx="110" cy="75" r="44" fill="#90a4ae" stroke="#455a64" stroke-width="2"/><circle cx="490" cy="265" r="44" fill="#90a4ae" stroke="#455a64" stroke-width="2"/><circle cx="300" cy="170" r="6" fill="#c62828"/><text x="300" y="136" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" fill="#c62828">σύρμα (το βλέπουμε από πάνω)</text><text x="165" y="70" font-family="Arial,sans-serif" font-size="20" fill="#263238">μεγάλη σφαίρα, περίπου 158 kg</text><text x="435" y="295" text-anchor="end" font-family="Arial,sans-serif" font-size="20" fill="#263238">μεγάλη σφαίρα, περίπου 158 kg</text><text x="60" y="205" font-family="Arial,sans-serif" font-size="20" fill="#263238">μικρή σφαίρα, 0,73 kg</text></svg></div><p style="font-size: 15px; text-align: center;">Κάτοψη του ζυγού στρέψης. Οι μεγάλες σφαίρες έλκουν τις μικρές και η ράβδος στρέφεται. Στο σχήμα η γωνία είναι μεγεθυμένη: στο πείραμα ήταν περίπου 0,16°, και μόλις 0,03° με πιο σκληρό σύρμα.</p>
```
Evidence: The picture is an AI portrait in a frame, not Cavendish (rule j3). Replaced by an exact plan of the balance: 6-ft rod, 348-lb = 157.85 kg and 1.61-lb = 0.7303 kg spheres, 0.16°/0.03°, https://en.wikipedia.org/w/index.php?title=Cavendish_experiment&action=raw

OLD:
```
Μέσα σε ένα ήσυχο ξύλινο υπόστεγο, ο Cavendish κρέμασε
```
NEW:
```
Την ιδέα και την πρώτη συσκευή τις είχε ο John Michell, που πέθανε το 1793 πριν κάνει τις μετρήσεις. Μέσα σε ένα κλειστό υπόστεγο στο κτήμα του, ο Cavendish κρέμασε
```
Evidence: «The experiment was devised sometime before 1783 by … John Michell … died in 1793»; «in a closed shed on his estate», https://en.wikipedia.org/w/index.php?title=Cavendish_experiment&action=raw

OLD:
```
μόλις κατά ένα ανεπαίσθητο κλάσμα μοίρας.
```
NEW:
```
μόλις κατά 0,16 της μοίρας ή και λιγότερο.
```
Evidence: «deflected the torsion balance rod by about 0.16 degrees (or only 0.03 degrees with a stiffer suspending wire)», same source.

OLD:
```
απειροελάχιστη — τόσο μικρή
```
NEW:
```
ελάχιστη, τόσο μικρή
```
Evidence: «Infinitesimal» is a mathematical term.

OLD:
```
Μετρώντας την απειροελάχιστη συστροφή
```
NEW:
```
Μετρώντας τη μικρή συστροφή
```
Evidence: Same.

OLD:
```
ο Cavendish μπόρεσε να υπολογίσει τη σταθερά της παγκόσμιας έλξης <strong>G</strong>.
```
NEW:
```
ο Cavendish βρήκε την έλξη ανάμεσα στις σφαίρες και τη συνέκρινε με το βάρος της μικρής σφαίρας. Έτσι υπολόγισε την πυκνότητα της Γης. Η σταθερά <strong>G</strong> δεν εμφανίζεται στην εργασία του· την υπολόγισαν άλλοι αργότερα από τα δεδομένα του, περίπου 6,74 × 10⁻¹¹ N·m²/kg².
```
Evidence: «the gravitational constant does not appear explicitly in Cavendish's work»; «G = 6.74e-11», same source.

OLD:
```
Μόλις η σταθερά G έγινε γνωστή,
```
NEW:
```
Με σημερινούς όρους, μόλις γίνει γνωστή η σταθερά G,
```
Evidence: Same.

OLD:
```
η μάζα της Γης μπορούσε να υπολογιστεί από τον τύπο:
```
NEW:
```
η μάζα της Γης υπολογίζεται από τον τύπο:
```
Evidence: Tense, same.

OLD:
```
Ο Cavendish υπολόγισε τη μάζα της Γης περίπου:
```
NEW:
```
Ο Cavendish δημοσίευσε ότι η Γη είναι 5,48 φορές πυκνότερη από το νερό (με διορθωμένη μια πράξη του, 5,448). Για ακτίνα 6.371 km αυτό δίνει μάζα περίπου:
```
Evidence: «5.448 … (although due to a simple arithmetic error … 5.480 … appears in his paper)», same source. (4/3)πR³·5480 = 5.93597e24 kg, with 5448: 5.90131e24 kg.

OLD:
```
6 × 10²⁴ kg
```
NEW:
```
5,9 × 10²⁴ kg
```
Evidence: Same computation: 5.90e24–5.94e24.

OLD:
```
5.97 × 10²⁴ kg
```
NEW:
```
5,97 × 10²⁴ kg
```
Evidence: Decimal comma.

OLD:
```
Έθεσε τα θεμέλια για:
```
NEW:
```
Άνοιξε τον δρόμο για:
```
Evidence: Softened.

## 29 — Θεωρία των στροβίλων του Ντεκάρτ (1644): Γιατί κινούνται οι πλανήτες χωρίς έλξη
OLD:
```
alt="🌌 Αστρονομία, 1644: Η Θεωρία των Στροβίλων του Ρενέ Ντεκάρτ"
```
NEW:
```
alt="Χαρακτικό με γειτονικούς στροβίλους ύλης, με τον Ήλιο S στο κέντρο του μεσαίου στροβίλου"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
την οποία ονομάζει <strong data-end="577" data-start="564">ολομέλεια</strong>
```
NEW:
```
οπότε ο χώρος είναι παντού <strong data-end="577" data-start="564">πλήρης</strong> (λατινικά plenum)
```
Evidence: «The entire Cartesian plenum, consequently, is comprised of a network or series of separate, interlocking vortices», https://plato.stanford.edu/entries/descartes-physics/ . «Ολομέλεια» is a wrong rendering of plenum.

OLD:
```
τεράστιοι κοσμικοί στροβίλοι, μέσα
```
NEW:
```
τεράστιοι κοσμικοί στρόβιλοι, μέσα
```
Evidence: Accent.

OLD:
```
Αντικατόπτριζε την επιθυμία των επιστημόνων να αντικαταστήσουν τη θεολογική ερμηνεία του κόσμου με μια φυσική και μαθηματική κατανόηση.
```
NEW:
```
Επιχειρούσε να εξηγήσει τις κινήσεις των πλανητών μόνο με ύλη, κίνηση και επαφή. Ο ίδιος ο Ντεκάρτ, πάντως, στήριζε τους νόμους της κίνησης στον Θεό, που διατηρεί σταθερή την ποσότητα της κίνησης.
```
Evidence: Descartes derives the laws from God who conserves the quantity of motion (Principles II 36–37), https://plato.stanford.edu/entries/descartes-physics/ ; the claim about replacing theology is unsupported.

OLD:
```
εγκαταλείφθηκε μετά τις επιτυχίες της
```
NEW:
```
εγκαταλείφθηκε σταδιακά, ως τα μέσα του 18ου αιώνα, μετά τις επιτυχίες της
```
Evidence: «one of the most influential aspects of Cartesian physics, at least until roughly the mid-eighteenth century», same source.

OLD:
```
"από απόσταση δυνάμεις"
```
NEW:
```
«δυνάμεις από απόσταση»
```
Evidence: Word order.

## 30 — Φρίντμαν και Αϊνστάιν (1922–1923): Πώς προέκυψε το σύμπαν που διαστέλλεται
OLD:
```
alt="Πώς ο Αλεξάντερ Φρίντμαν διόρθωσε τα λάθη του Αϊνστάιν"
```
NEW:
```
alt="Ασπρόμαυρη φωτογραφία του Αλεξάντερ Φρίντμαν με καπέλο και σταυρωτό σακάκι"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
είχε ανθρώπινες αδυναμίες: θεωρούσε
```
NEW:
```
ξεκίνησε από μια λανθασμένη παραδοχή: θεωρούσε
```
Evidence: Wording.

OLD:
```
Οι εξισώσεις πεδίου του Αϊνστάιν προέβλεπαν ένα δυναμικό σύμπαν: είτε θα διαστέλλεται, είτε θα συστέλλεται λόγω της βαρυτικής έλξης. Επειδή αυτό ήταν αντίθετο με την τότε επικρατούσα άποψη για ένα "στατικό" σύμπαν, ο Αϊνστάιν πρόσθεσε τεχνητά μια ποσότητα
```
NEW:
```
Οι αρχικές εξισώσεις πεδίου δεν επέτρεπαν ένα στατικό σύμπαν γεμάτο με ύλη. Επειδή τότε όλοι θεωρούσαν το σύμπαν στατικό, ο Αϊνστάιν πρόσθεσε το 1917 μια ποσότητα
```
Evidence: In 1917 nobody had derived expansion; Λ was introduced to obtain a static solution, https://en.wikipedia.org/w/index.php?title=Cosmological_constant&action=raw

OLD:
```
Αυτή η προσθήκη δεν βασιζόταν σε παρατήρηση ή θεωρητική ανάγκη, αλλά αποκλειστικά σε φιλοσοφικές πεποιθήσεις.
```
NEW:
```
Η προσθήκη ήταν μαθηματικά επιτρεπτή, αλλά έγινε για να προκύψει το αποτέλεσμα που ο Αϊνστάιν περίμενε.
```
Evidence: «Exclusively philosophical» is unsupported; Λg is allowed by general covariance, same source.

OLD:
```
ξεκινά από τις εξισώσεις του Αϊνστάιν <strong data-end="1698" data-start="1689">χωρίς</strong> την κοσμολογική σταθερά, και υποθέτει ότι η γεωμετρία του σύμπαντος μπορεί να εξελίσσεται με τον χρόνο. Από εκεί καταλήγει σε <strong data-end="1876" data-start="1825">τρεις διαφορετικούς τύπους συμπαντικών μοντέλων</strong>:
```
NEW:
```
κρατά την κοσμολογική σταθερά στις εξισώσεις, αλλά ως ελεύθερη παράμετρο, και υποθέτει ότι η γεωμετρία του σύμπαντος μπορεί να εξελίσσεται με τον χρόνο. Για χώρο θετικής καμπυλότητας βρίσκει κόσμους που διαστέλλονται για πάντα και έναν «περιοδικό κόσμο», που διαστέλλεται και ξανασυστέλλεται. Σε δεύτερη εργασία, το 1924, εξετάζει και την αρνητική καμπυλότητα. Σήμερα, για σύμπαν με ύλη και χωρίς κοσμολογική σταθερά, διακρίνουμε <strong data-end="1876" data-start="1825">τρεις περιπτώσεις</strong>:
```
Evidence: «In Friedman’s models the cosmological constant Λ is a free parameter»; «Friedman called this scenario the “Periodic World”», A. Belenkiy, https://arxiv.org/pdf/1302.1498 . Negative curvature: 1924 paper, https://en.wikipedia.org/w/index.php?title=Alexander_Friedmann&action=raw

OLD:
```
"Σύμπαντα Φρίντμαν" (Friedmann Universes)</strong> και είναι οι πρώτες δυναμικές λύσεις στις εξισώσεις πεδίου του Αϊνστάιν.
```
NEW:
```
«μοντέλα Φρίντμαν» (Friedmann models)</strong>. Η εργασία του 1922 έδωσε τις πρώτες λύσεις των εξισώσεων πεδίου για σύμπαν με ύλη που διαστέλλεται.
```
Evidence: «Friedmann in 1922 introduced the idea of an expanding universe that contained moving matter», https://en.wikipedia.org/w/index.php?title=Alexander_Friedmann&action=raw

OLD:
```
απάντησε στέλνοντας λεπτομερές υπόμνημα με όλους τους υπολογισμούς του. Τελικά, το 1923, ο Αϊνστάιν
```
NEW:
```
του έστειλε στις 6 Δεκεμβρίου 1922 επιστολή με τους υπολογισμούς του. Τον Μάιο του 1923 ο φυσικός Γιούρι Κρούτκοφ συνάντησε τον Αϊνστάιν στο Λέιντεν και του εξήγησε το περιεχόμενό της. Τότε ο Αϊνστάιν
```
Evidence: «In a letter to Einstein of 6 December 1922»; «In May, Krutkov and Einstein met in Leiden», https://arxiv.org/pdf/1309.6590

OLD:
```
"Ο Φρίντμαν είχε δίκιο. Οι υπολογισμοί του είναι σωστοί και η λύση του είναι έγκυρη."
```
NEW:
```
«Η αντίρρησή μου […] στηριζόταν σε λάθος στους υπολογισμούς μου. Θεωρώ ότι τα αποτελέσματα του κ. Φρίντμαν είναι σωστά και ρίχνουν νέο φως.»
```
Evidence: Invented wording. «my objection … rested on an error in my calculations. I consider that Mr. Friedmann's results are correct and shed new light», Zeitschrift für Physik 16 (1923), quoted in https://arxiv.org/pdf/1309.6590 p. 41.

OLD:
```
Ο ίδιος ο Αϊνστάιν αργότερα χαρακτήρισε την κοσμολογική σταθερά ως:
```
NEW:
```
Το 1956, έναν χρόνο μετά τον θάνατο του Αϊνστάιν, ο φυσικός Τζορτζ Γκάμοφ έγραψε ότι ο Αϊνστάιν του είχε χαρακτηρίσει την κοσμολογική σταθερά:
```
Evidence: «all references eventually lead back to one man—physicist George Gamow»; Scientific American, September 1956, https://en.wikipedia.org/w/index.php?title=Cosmological_constant&action=raw

OLD:
```
"Το μεγαλύτερο λάθος της ζωής μου."
```
NEW:
```
«Το μεγαλύτερο λάθος της ζωής μου»
```
Evidence: Quotation marks; reported words.

OLD:
```
Η οριστική επιβεβαίωση των μοντέλων του Φρίντμαν ήρθε με τις
```
NEW:
```
Η ιδέα του Φρίντμαν βρήκε ισχυρό στήριγμα στις
```
Evidence: Hubble 1929 was not a final confirmation; the steady-state theory survived until the microwave background (1965), https://en.wikipedia.org/w/index.php?title=Alexander_Friedmann&action=raw

OLD:
```
, το 1929, όταν ανακάλυψε ότι οι γαλαξίες απομακρύνονται μεταξύ τους — ένδειξη ότι το σύμπαν διαστέλλεται.
```
NEW:
```
, που το 1929 δημοσίευσε ότι οι γαλαξίες απομακρύνονται με ταχύτητα ανάλογη της απόστασής τους. Ο Φρίντμαν δεν πρόλαβε να το δει: είχε πεθάνει το 1925.
```
Evidence: Hubble, PNAS 15 (1929) 168: «A relation between distance and radial velocity»; Friedmann d. 16 September 1925, https://en.wikipedia.org/w/index.php?title=Alexander_Friedmann&action=raw

OLD:
```
και τις επεκτάσεις των Γκέοργκ Λεμαίτρ
```
NEW:
```
και τη δουλειά των Ζορζ Λεμέτρ
```
Evidence: Belgian, Georges Lemaître; he worked independently («Unaware of Friedmann's work, in 1927»), same source.

OLD:
```
δεν απλώς διόρθωσε έναν τεχνικό υπολογισμό.
```
NEW:
```
δεν διόρθωσε απλώς έναν τεχνικό υπολογισμό.
```
Evidence: Word order.

## 31 — Φαινόμενο Doppler και ερυθρή μετατόπιση: Πώς ξέρουμε ότι το Σύμπαν διαστέλλεται
OLD:
```
<title>Πώς καταλάβαμε ότι το Σύμπαν διαστέλλεται – Το φαινόμενο Doppler εξηγημένο απλά</title>
<meta content="Από το φαινόμενο Doppler μέχρι τη διαστολή του Σύμπαντος. Μια απλή αλλά εντυπωσιακή εξήγηση με μαθηματικό υπόβαθρο." name="description"></meta>
```
NEW:
```

```
Evidence: Leftover <title> and <meta> tags inside the body.

OLD:
```
<h2><div style="text-align: center;"><img border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi-U62Hro92l9pkgBTB2_dVDAV4v8-vguc2qudSkkbzuhW4KYE3qIlh93vOQPkZgv0PRY55R7UC53k_7v-dbykIQ6KcZ6SOKHUjoGgXNK4xJsOMg9W9bJksuZ-mPcrWhRpRcHp1RvEWLsuqGeeQ7AL51CXU3JdAD8SiGs4AWPRuyYk_QguDpVSDwpEY4MQ/w514-h640/image%20(7).jpg" /></div>
```
NEW:
```
<h2>
```
Evidence: The picture is an AI «portrait» and its formula has v + v_s in the denominator instead of v ∓ v_s. Replaced by a computed drawing (next edit).

OLD:
```
Πώς καταλάβαμε ότι το Σύμπαν διαστέλλεται;</h2>
```
NEW:
```
Πώς καταλάβαμε ότι το Σύμπαν διαστέλλεται;</h2>
<div style="margin: 0 auto 18px; max-width: 600px;"><svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Τρία φάσματα με τρεις γραμμές του υδρογόνου: μετατοπισμένες προς το μπλε, στη θέση τους και μετατοπισμένες προς το κόκκινο" style="display:block;height:auto;max-width:100%;width:100%;"><defs><linearGradient id="dopSp6" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#5a2ca0"/><stop offset="0.2" stop-color="#2b5fd9"/><stop offset="0.4" stop-color="#2aa84a"/><stop offset="0.6" stop-color="#f2d32c"/><stop offset="0.75" stop-color="#f08a24"/><stop offset="1" stop-color="#c62828"/></linearGradient></defs><rect x="0" y="0" width="600" height="330" fill="#ffffff"/><text x="30" y="30" font-family="Arial,sans-serif" font-size="20" fill="#263238">Πηγή που πλησιάζει</text><rect x="30" y="38" width="540" height="46" fill="url(#dopSp6)"/><line x1="53.1" x2="53.1" y1="38" y2="84" stroke="#111111" stroke-width="4"/><line x1="142.3" x2="142.3" y1="38" y2="84" stroke="#111111" stroke-width="4"/><line x1="433.7" x2="433.7" y1="38" y2="84" stroke="#111111" stroke-width="4"/><text x="30" y="122" font-family="Arial,sans-serif" font-size="20" fill="#263238">Πηγή ακίνητη</text><rect x="30" y="130" width="540" height="46" fill="url(#dopSp6)"/><line x1="91.2" x2="91.2" y1="130" y2="176" stroke="#111111" stroke-width="4"/><line x1="185.0" x2="185.0" y1="130" y2="176" stroke="#111111" stroke-width="4"/><line x1="491.3" x2="491.3" y1="130" y2="176" stroke="#111111" stroke-width="4"/><text x="30" y="214" font-family="Arial,sans-serif" font-size="20" fill="#263238">Πηγή που απομακρύνεται</text><rect x="30" y="222" width="540" height="46" fill="url(#dopSp6)"/><line x1="131.3" x2="131.3" y1="222" y2="268" stroke="#111111" stroke-width="4"/><line x1="229.9" x2="229.9" y1="222" y2="268" stroke="#111111" stroke-width="4"/><line x1="552.0" x2="552.0" y1="222" y2="268" stroke="#111111" stroke-width="4"/><text x="30" y="308" font-family="Arial,sans-serif" font-size="20" fill="#263238">400 nm</text><text x="570" y="308" text-anchor="end" font-family="Arial,sans-serif" font-size="20" fill="#263238">700 nm</text></svg></div><p style="font-size: 15px; font-weight: normal; text-align: center;">Τρεις γραμμές του υδρογόνου (434,0, 486,1 και 656,3 nm στο εργαστήριο), υπολογισμένες για πηγή που κινείται με το 5% της ταχύτητας του φωτός.</p>
```
Evidence: Hydrogen lines 434.0, 486.1, 656.3 nm; factor √(1.05/0.95) = 1.0513149660756937; script values 412.8, 462.4, 624.3 and 456.3, 511.0, 690.0 nm.

OLD:
```
<strong>v_o</strong>
```
NEW:
```
<strong>v<sub>o</sub></strong>
```
Evidence: Raw underscore.

OLD:
```
<strong>v_s</strong>
```
NEW:
```
<strong>v<sub>s</sub></strong>
```
Evidence: Raw underscore.

OLD:
```
👉 Αν πλησιάζουμε → η συχνότητα αυξάνεται
```
NEW:
```
Τα πάνω πρόσημα ισχύουν όταν παρατηρητής και πηγή πλησιάζουν, τα κάτω όταν απομακρύνονται. Αυτός είναι ο τύπος για τον ήχο. Για το φως χρειάζεται η σχετικότητα: όταν η πηγή απομακρύνεται με ταχύτητα \(v\),
\[
f' = f\,\sqrt{\frac{1-v/c}{1+v/c}}.
\]
👉 Αν πλησιάζουμε → η συχνότητα αυξάνεται
```
Evidence: The displayed formula is the classical one for waves in a medium; light needs the relativistic formula, https://en.wikipedia.org/wiki/Relativistic_Doppler_effect 

OLD:
```
👉 απομακρύνονται από εμάς.
```
NEW:
```
👉 απομακρύνονται από εμάς. Το 1929 ο Edwin Hubble έδειξε ότι όσο πιο μακριά είναι ένας γαλαξίας, τόσο πιο γρήγορα απομακρύνεται.
```
Evidence: The decisive observation was missing: https://en.wikipedia.org/w/index.php?title=Hubble%27s_law&action=raw

OLD:
```
👉 και άρα το Σύμπαν <strong>διαστέλλεται</strong>.
```
NEW:
```
👉 και άρα το Σύμπαν <strong>διαστέλλεται</strong>. Ακριβέστερα, οι γαλαξίες δεν ταξιδεύουν μέσα στον χώρο: μεγαλώνει ο ίδιος ο χώρος ανάμεσά τους και μαζί του τεντώνεται το φως. Το φαινόμενο Doppler είναι καλή προσέγγιση για τους κοντινούς γαλαξίες.
```
Evidence: Cosmological redshift is due to the expansion of space, Doppler only for small z, https://en.wikipedia.org/w/index.php?title=Hubble%27s_law&action=raw

## 32 — Υπάρχει κέντρο του Σύμπαντος; Η διαστολή και η αναλογία του μπαλονιού
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjJEFOXHQARqRN3B1SbhKHqu33HPRt977iCKB2H8YlW1AFLkT7fua_iaDA5b4jNi02WiszBBYnBzTgwtnbEtOyN6xdqAEbRTNVc1FAtdHJvIrfWAsGNkH-3eFkwGMNh68xm4qfv7-i9ZSzjDeRZ-6I2Wv75FBl-bNB-tmBvNFCKGEVv28nSO8-e-3-epGs/s750/big-bang-700x400-1.jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" data-original-height="475" data-original-width="750" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjJEFOXHQARqRN3B1SbhKHqu33HPRt977iCKB2H8YlW1AFLkT7fua_iaDA5b4jNi02WiszBBYnBzTgwtnbEtOyN6xdqAEbRTNVc1FAtdHJvIrfWAsGNkH-3eFkwGMNh68xm4qfv7-i9ZSzjDeRZ-6I2Wv75FBl-bNB-tmBvNFCKGEVv28nSO8-e-3-epGs/s1600/big-bang-700x400-1.jpg" alt="🌌 Υπάρχει Κέντρο του Σύμπαντος; Η Επιστημονική Αλήθεια Πίσω από τη Διαστολή"/></a></div>
```
NEW:
```

```
Evidence: The picture shows an explosion bursting out of a central point, the opposite of what the article says; the second picture (balloon) stays.

OLD:
```
alt="🎈 Η Αναλογία του Μπαλονιού"
```
NEW:
```
alt="Πράσινο μπαλόνι με κόκκινες κουκκίδες σε δύο φάσεις: όταν φουσκώνει, οι κουκκίδες απομακρύνονται"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
Πριν από έναν αιώνα, ο Αϊνστάιν περιέγραφε το σύμπαν ως στατικό.
```
NEW:
```
Το 1917 ο Αϊνστάιν περιέγραφε το σύμπαν ως στατικό.
```
Evidence: Einstein's static model is of 1917, https://en.wikipedia.org/w/index.php?title=Cosmological_constant&action=raw

OLD:
```
άλλαξαν τα δεδομένα: οι γαλαξίες
```
NEW:
```
άλλαξαν τα δεδομένα το 1929: οι μακρινοί γαλαξίες
```
Evidence: Hubble, PNAS 1929; nearby galaxies (Andromeda) may approach, https://en.wikipedia.org/w/index.php?title=Hubble%27s_law&action=raw

OLD:
```
ομοιογενές και ισότροπο: δεν
```
NEW:
```
ομοιογενές και ισότροπο, σε πολύ μεγάλη κλίμακα: δεν
```
Evidence: The principle holds on large scales only, https://en.wikipedia.org/wiki/Cosmological_principle

OLD:
```
κάθε παρατηρητής βλέπει την ίδια εικόνα διαστολής
```
NEW:
```
κάθε παρατηρητής βλέπει ουσιαστικά την ίδια εικόνα διαστολής
```
Evidence: Same.

## 34 — Αν το Σύμπαν διαστέλλεται, μέσα σε τι διαστέλλεται;
OLD:
```
alt="🌌 Αν το Σύμπαν διαστέλλεται, μέσα σε τι διαστέλλεται;"
```
NEW:
```
alt="Διάγραμμα της ιστορίας του Σύμπαντος: από τον πληθωρισμό και το πρώτο φως ως την επιταχυνόμενη διαστολή, σε 13,77 δισεκατομμύρια χρόνια"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
ο ίδιος ο χωροχρόνος</strong>
```
NEW:
```
ο ίδιος ο χώρος</strong>
```
Evidence: What expands is space (the spatial metric), not spacetime, https://en.wikipedia.org/wiki/Expansion_of_the_universe

OLD:
```
Σύμφωνα με τη Γενική Σχετικότητα και τις παρατηρήσεις μας:
```
NEW:
```
Στα συνηθισμένα κοσμολογικά μοντέλα της Γενικής Σχετικότητας:
```
Evidence: Whether space is finite is not known; the observations do not decide it.

OLD:
```
Ο ίδιος ο χωροχρόνος "τεντώνεται"</strong> - η μετρική του χώρου αλλάζει
```
NEW:
```
Ο ίδιος ο χώρος «τεντώνεται»</strong> - η μετρική του αλλάζει με τον χρόνο
```
Evidence: Space, as above.

OLD:
```
Οι <strong>αποστάσεις μεταξύ των γαλαξιών</strong> μεγαλώνουν συνεχώς
```
NEW:
```
 μεγαλώνουν συνεχώς (όχι όμως μέσα σε έναν γαλαξία ή ένα σμήνος, που τα συγκρατεί η βαρύτητα)
```
Evidence: Bound systems do not expand, https://en.wikipedia.org/wiki/Expansion_of_the_universe

OLD:
```
εσωτερική ιδιότητα του χωροχρόνου</strong> - ο χώρος διαστέλλεται επειδή έτσι λειτουργεί η φυσική του, όχι επειδή "σπρώχνεται" σε κάποιον εξωτερικό χώρο.
```
NEW:
```
εσωτερική ιδιότητα του χώρου</strong>: μπορούμε να την περιγράψουμε και να τη μετρήσουμε χωρίς να αναφερθούμε σε κάποιον εξωτερικό χώρο.
```
Evidence: «Because that is how its physics works» explains nothing; the metric description is intrinsic.

OLD:
```
συνεπές με όλες τις παρατηρήσεις μας</strong> και τη θεωρία της Γενικής Σχετικότητας που έχει επιβεβαιωθεί χιλιάδες φορές.
```
NEW:
```
συνεπές με τις παρατηρήσεις μας</strong> και με τη Γενική Σχετικότητα, μια θεωρία που έχει περάσει πολλούς και ακριβείς ελέγχους.
```
Evidence: «All» and «thousands of times» are unsupported counts.

## 35 — Ορίζοντας γεγονότων και τοπολογία: Ανοικτό ή κλειστό σύνολο η μαύρη τρύπα;
OLD:
```
alt="Μαύρες Τρύπες και Τοπολογία: Ο Ορίζοντας Γεγονότων ως Σύνορο του Σύμπαντος"
```
NEW:
```
alt="Καλλιτεχνική εικόνα: αστροναύτης βαδίζει προς το σκοτεινό άνοιγμα μιας σήραγγας από φως και σκόνη"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
όπου δεσπόζει η μοναδικότητα.
```
NEW:
```
όπου βρίσκεται η ιδιομορφία (singularity).
```
Evidence: Greek term for singularity.

OLD:
```
Το σύνορο μπορεί να προσαρτηθεί είτε στο εσωτερικό είτε στο εξωτερικό. Αν προσαρτηθεί, τότε το αντίστοιχο σύνολο
```
NEW:
```
Το σύνορο μπορεί να προσαρτηθεί ολόκληρο είτε στο εσωτερικό είτε στο εξωτερικό. Αν προσαρτηθεί, τότε το αντίστοιχο σύνολο
```
Evidence: A part of the boundary would make neither set open nor closed.

OLD:
```
και το «τελευταίο τικ» δεν φτάνει ποτέ σε πεπερασμένο χρόνο.
```
NEW:
```
και το «τικ» που γίνεται ακριβώς πάνω στον ορίζοντα δεν φτάνει ποτέ σε αυτόν.
```
Evidence: Every tick before the horizon does arrive in finite time; only the one at the horizon never does (t → ∞ as r → r_s), https://en.wikipedia.org/w/index.php?title=Schwarzschild_metric&action=raw

OLD:
```
Κάθε στιγμή το ρολόι περιβάλλεται
```
NEW:
```
Κάθε στιγμή που βλέπει, το ρολόι περιβάλλεται
```
Evidence: Precision.

OLD:
```
τοπολογικά ένα <strong data-end="2074" data-start="2056">ανοικτό σύνολο</strong>.
```
NEW:
```
τοπολογικά ένα <strong>ανοικτό σύνολο</strong>. Αυτό συμφωνεί με τον αυστηρό ορισμό: το εξωτερικό είναι το σύνολο των γεγονότων από τα οποία ένα σήμα μπορεί να φτάσει μακριά, στο άπειρο, και είναι ανοικτό. Η μαύρη τρύπα είναι το συμπλήρωμά του, άρα κλειστό, και περιέχει τον ορίζοντα.
```
Evidence: Black hole region B = M − J⁻(ℐ⁺); J⁻(ℐ⁺) is open, so B is closed and contains the horizon ∂B, https://en.wikipedia.org/wiki/Event_horizon (Wald, General Relativity, ch. 12).

OLD:
```
το <strong data-end="889" data-start="852">γεγονότο-ορίζοντα (event horizon)
```
NEW:
```
ο <strong data-end="889" data-start="852">ορίζοντας γεγονότων (event horizon)
```
Evidence: «Γεγονότο-ορίζοντα» is not Greek.

## 36 — Μετρική Schwarzschild: Ο τύπος, οι όροι της και η ακτίνα 2GM/c²
OLD:
```
η μετρική Schwarzschild γράφεται:</p>

  <p>
    \( ds^2 = -\left(1-\frac{2GM}{c^2 r}\right)c^2dt^2
    + \left(1-\frac{2GM}{c^2 r}\right)^{-1}dr^2
    + r^2 d\theta^2
    + r^2 \sin^2\theta \, d\varphi^2 \)
  </p>
```
NEW:
```
η μετρική Schwarzschild γράφεται:</p>

  <p>
\[
\begin{aligned}
ds^2={}&-\left(1-\frac{2GM}{c^2 r}\right)c^2dt^2\\
&+\left(1-\frac{2GM}{c^2 r}\right)^{-1}dr^2\\
&+r^2\, d\theta^2+r^2\sin^2\theta \, d\varphi^2
\end{aligned}
\]
  </p>
```
Evidence: Same formula, split over three lines so that it fits a 390 px phone; signs as in the picture (−,+,+,+).

OLD:
```
the Schwarzschild metric is written as:</p>

  <p>
    \( ds^2 = -\left(1-\frac{2GM}{c^2 r}\right)c^2dt^2
    + \left(1-\frac{2GM}{c^2 r}\right)^{-1}dr^2
    + r^2 d\theta^2
    + r^2 \sin^2\theta \, d\varphi^2 \)
  </p>
```
NEW:
```
the Schwarzschild metric is written as:</p>

  <p>
\[
\begin{aligned}
ds^2={}&-\left(1-\frac{2GM}{c^2 r}\right)c^2dt^2\\
&+\left(1-\frac{2GM}{c^2 r}\right)^{-1}dr^2\\
&+r^2\, d\theta^2+r^2\sin^2\theta \, d\varphi^2
\end{aligned}
\]
  </p>
```
Evidence: Same formula, split over three lines so that it fits a 390 px phone; signs as in the picture (−,+,+,+).

OLD:
```
Περιγράφει με απόλυτη ακρίβεια τη γεωμετρία
```
NEW:
```
Είναι ακριβής λύση, χωρίς προσεγγίσεις, και περιγράφει τη γεωμετρία
```
Evidence: «Absolute accuracy» would be a claim about nature; what is meant is an exact solution.

OLD:
```
γύρω από μια <strong>σφαιρικά συμμετρική
```
NEW:
```
στο κενό γύρω από μια <strong>σφαιρικά συμμετρική
```
Evidence: Vacuum exterior solution, https://en.wikipedia.org/w/index.php?title=Schwarzschild_metric&action=raw

OLD:
```
It precisely describes the geometry of spacetime around a
```
NEW:
```
It describes the geometry of the empty spacetime around a
```
Evidence: Same correction in the English version.

OLD:
```
εμφανίζεται ο <strong>ορίζοντας γεγονότων</strong>.
```
NEW:
```
βρίσκεται ο <strong>ορίζοντας γεγονότων</strong>, αλλά μόνο αν όλη η μάζα χωράει μέσα σε αυτή την ακτίνα. Για τον Ήλιο η ακτίνα αυτή είναι περίπου 2,95 km και για τη Γη περίπου 8,9 mm, βαθιά μέσα στην ύλη τους, όπου η λύση του κενού δεν ισχύει.
```
Evidence: 2GM/c²: Sun 2.9532502681 km, Earth 8.8701028719 mm; horizon only if the body lies inside r_s, https://en.wikipedia.org/w/index.php?title=Schwarzschild_radius&action=raw

OLD:
```
</strong> appears. Beyond this boundary
```
NEW:
```
</strong> lies there, but only if the whole mass fits inside this radius (about 2.95 km for the Sun and 8.9 mm for the Earth). From inside this boundary
```
Evidence: Same correction in the English version.

OLD:
```
Πέρα από αυτό το όριο, ούτε το φως ούτε η πληροφορία μπορούν να διαφύγουν.
```
NEW:
```
Από το εσωτερικό αυτού του ορίου δεν μπορούν να διαφύγουν ούτε το φως ούτε η πληροφορία.
```
Evidence: «Πέρα από» read as outside.

OLD:
```
εξηγεί την προχώρηση του περιηλίου
```
NEW:
```
εξηγεί τη μετάπτωση του περιηλίου
```
Evidence: Greek term.

OLD:
```
height="525"
```
NEW:
```

```
Evidence: Fixed size wider than a phone; next edit gives the fluid width.

OLD:
```
width="520" />
```
NEW:
```
style="display:block;height:auto;margin:0 auto;max-width:100%;width:520px;" />
```
Evidence: Same; scrollWidth at 390 px was 562 px.

## 37 — Μέσα σε μια μαύρη τρύπα: Πόσος χρόνος μένει από τον ορίζοντα ως το κέντρο;
OLD:
```
alt="Μέσα σε μια μαύρη τρύπα, ο χώρος και ο χρόνος ανταλλάσσουν ρόλους. Το κέντρο δεν είναι πια ένα σημείο — είναι μια στιγμή στο μέλλον σας."
```
NEW:
```
alt="Καλλιτεχνική απεικόνιση μαύρης τρύπας: σκοτεινός δίσκος με φωτεινό, στρεβλωμένο δίσκο ύλης γύρω του"
```
Evidence: Alt describes what is seen.

OLD:
```
Αυτό δεν είναι μεταφορά — προκύπτει αυστηρά από τις εξισώσεις του Αϊνστάιν:
```
NEW:
```
Αυτό δεν είναι μεταφορά. Για μια μη περιστρεφόμενη μαύρη τρύπα (λύση Schwarzschild) προκύπτει αυστηρά από τις εξισώσεις του Αϊνστάιν:
```
Evidence: The statement and πGM/c³ hold for the non-rotating solution, https://en.wikipedia.org/w/index.php?title=Schwarzschild_metric&action=raw

OLD:
```
ένα καθαρά οπτικό/συντεταγμένο φαινόμενο, όχι κάτι που βιώνει ο ίδιος ο ταξιδιώτης.
```
NEW:
```
οφείλεται στο φως, που φτάνει στον μακρινό παρατηρητή όλο και πιο καθυστερημένο, και δεν είναι κάτι που βιώνει ο ίδιος ο ταξιδιώτης.
```
Evidence: «Συντεταγμένο φαινόμενο» is not Greek; the light of the last moments arrives with unbounded delay, https://en.wikipedia.org/w/index.php?title=Schwarzschild_metric&action=raw

OLD:
```
θα σας έδινε αρκετά δευτερόλεπτα.
```
NEW:
```
θα σας έδινε περίπου ένα λεπτό.
```
Evidence: πGM/c³ = 15.4739 μs per solar mass; × 4·10⁶ = 61.8955 s, × 4.3·10⁶ = 66.5377 s.

OLD:
```
Το πιο αντιδιαισθητικό: αν ανάψετε τους προωθητήρες του διαστημοπλοίου σας προσπαθώντας να «αντισταθείτε», <strong>ο χρόνος που σας απομένει μειώνεται ακόμη περισσότερο</strong>, δεν αυξάνεται. Επειδή η πτώση χωρίς κινητήρες (ελεύθερη πτώση) είναι ακριβώς η διαδρομή που <strong>μεγιστοποιεί</strong> τον διαθέσιμο χρόνο σας — κάθε απόκλιση από αυτήν, όπως και η επιτάχυνση, τον συντομεύει, με μια λογική αντίστοιχη του παράδοξου των διδύμων στην ειδική σχετικότητα.
```
NEW:
```
Το πιο αντιδιαισθητικό: οι κινητήρες δεν σας σώζουν. Ο <strong>μέγιστος</strong> χρόνος πGM/c³ αντιστοιχεί σε ελεύθερη πτώση που ξεκινά από ηρεμία ακριβώς στον ορίζοντα. Σε αυτή την περίπτωση κάθε χρήση των κινητήρων <strong>μειώνει τον χρόνο που απομένει</strong>, με λογική αντίστοιχη του παράδοξου των διδύμων. Αν όμως πέφτετε από μακριά και περάσετε τον ορίζοντα με ταχύτητα, ένα σύντομο φρενάρισμα μπορεί να σας δώσει λίγο χρόνο ακόμη, ποτέ όμως πάνω από αυτό το όριο.
```
Evidence: The post repeated a known error. Lewis & Kwan, «No Way Back», https://arxiv.org/abs/0705.1029: «the use of such rockets can increase your remaining time, but only up to a maximum value; this is at odds with the “more you struggle, the less time you have” statement»; «this maximum time applies to a faller who drops from rest at the event horizon».

OLD:
```
σταματά να δίνει προβλέψιμες, πεπερασμένες απαντήσεις
```
NEW:
```
σταματά να δίνει πεπερασμένες απαντήσεις
```
Evidence: Wording.

## 38 — Ο χρόνος στη Σχετικότητα: Γιατί ένα ρολόι κοντά σε μαύρη τρύπα χτυπά πιο αργά
OLD:
```
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:540px;max-width:100%;" alt="Οπτικοποίηση διαστολής χρόνου κοντά σε μαύρη τρύπα με βαρυτική ερυθρή μετατόπιση" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEifK248OAi5HsSMBJoCVON6_le2uRF6kvgSsrPyCaL2XNRfGLL5XxYXz3QoeaUNFpKj5AHgEJ8GK1SncsNuxebitXo49U7Fw-LtkdaEiPli6Kqkm6RK5Z1A7iHTw822lZ967bdEadnepXIXqC2RunKNUo0kbwvHB_44Px5nP-2zTtN7UnFTtuvTJgUZrm4/s1600/ssstwitter.com_1769534904254.gif" /></div>
```
NEW:
```

```
Evidence: Broken picture: the GIF ssstwitter.com_1769534904254.gif answers 404 at every size.

OLD:
```
⏳ Η Δυσδιάκριτη Έννοια του Χρόνου: Γιατί ο Χρόνος δεν Είναι Αυτό που Νομίζουμε
```
NEW:
```
Γιατί δεν υπάρχει ένα ρολόι για όλο το Σύμπαν
```
Evidence: «Δυσδιάκριτη έννοια» is a mistranslation of subtle; the heading now says what follows.

OLD:
```
αποκτά «στρέψη». Αυτό δεν είναι νέα δύναμη· είναι η <strong data-end="1253" data-start="1240">γεωμετρία</strong>
```
NEW:
```
παρασύρεται γύρω από το σώμα (φαινόμενο Lense–Thirring). Αυτό δεν είναι νέα δύναμη· είναι η <strong data-end="1253" data-start="1240">γεωμετρία</strong>
```
Evidence: Torsion is a different notion; rotation gives frame-dragging, https://en.wikipedia.org/wiki/Frame-dragging

OLD:
```
🌀 Τι βλέπουμε στο animation</h2><p data-end="1499" data-start="1383">Δεν παρακολουθούμε απλώς μια σκηνή με μαύρη τρύπα. Παρακολουθούμε ένα <strong data-end="1474" data-start="1453">μάθημα γεωμετρίας</strong> μεταμφιεσμένο σε εικόνα.</p><p data-end="2016" data-start="1501">Η «ύφανση» αναπαριστά το πεδίο που καθορίζει τους ρυθμούς των ρολογιών και τις διαδρομές του φωτός. Καθώς πλησιάζουμε τον ορίζοντα γεγονότων, οι ταλαντώσεις επιβραδύνονται ορατά — όχι επειδή κάτι «σπάει», αλλά επειδή ο <strong data-end="1734" data-start="1720">ιδιοχρόνος</strong> αλλάζει.<br data-end="1746" data-start="1743" />
Ο δίσκος προσαύξησης παραμορφώνεται από βαρυτική φακοποίηση, ενώ η φωτεινότητά του επηρεάζεται από <strong data-end="1866" data-start="1845">ερυθρή μετατόπιση</strong> και σχετικιστική δέσμη. Σημεία σε διαφορετικές ακτίνες πάλλονται με διαφορετικούς ρυθμούς, αποκαλύπτοντας τη διαστολή του χρόνου χωρίς καμία ετικέτα.</p>
```
NEW:
```
Πόσο πιο αργά χτυπά ένα ρολόι κοντά σε μαύρη τρύπα</h2><p>Για μια μη περιστρεφόμενη μαύρη τρύπα με ακτίνα Schwarzschild \(r_s\), ένα ρολόι ακίνητο σε απόσταση \(r\) χτυπά με ρυθμό</p>
\[
\frac{d\tau}{dt}=\sqrt{1-\frac{r_s}{r}}
\]
<p>ως προς ένα ρολόι πολύ μακριά.</p><div style="margin: 16px auto; max-width: 600px;"><svg viewBox="0 0 600 370" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Καμπύλη του ρυθμού ενός ακίνητου ρολογιού ως προς την απόσταση από μια μαύρη τρύπα: μηδέν στον ορίζοντα και τιμές που πλησιάζουν το 1 μακριά" style="display:block;height:auto;max-width:100%;width:100%;"><rect x="0" y="0" width="600" height="370" fill="#ffffff"/><line x1="60" x2="570" y1="290" y2="290" stroke="#546e7a" stroke-width="2"/><text x="50" y="296" text-anchor="end" font-family="Arial,sans-serif" font-size="20" fill="#263238">0</text><line x1="60" x2="570" y1="170" y2="170" stroke="#cfd8dc" stroke-width="1"/><text x="50" y="176" text-anchor="end" font-family="Arial,sans-serif" font-size="20" fill="#263238">0,5</text><line x1="60" x2="570" y1="50" y2="50" stroke="#cfd8dc" stroke-width="1"/><text x="50" y="56" text-anchor="end" font-family="Arial,sans-serif" font-size="20" fill="#263238">1</text><line x1="60" x2="60" y1="50" y2="290" stroke="#546e7a" stroke-width="2"/><polyline points="60.0,290.0 60.0,289.5 60.0,288.5 60.0,287.2 60.0,285.6 60.0,283.9 60.1,282.0 60.1,279.9 60.2,277.6 60.2,275.2 60.3,272.7 60.4,270.1 60.5,267.3 60.6,264.5 60.8,261.5 61.0,258.5 61.2,255.3 61.5,252.1 61.7,248.8 62.0,245.4 62.4,242.0 62.7,238.5 63.1,235.0 63.6,231.4 64.1,227.8 64.6,224.2 65.2,220.5 65.8,216.8 66.5,213.1 67.2,209.4 68.0,205.7 68.8,202.0 69.7,198.4 70.6,194.7 71.6,191.1 72.7,187.5 73.8,183.9 74.9,180.3 76.2,176.9 77.5,173.4 78.9,170.0 80.3,166.7 81.9,163.4 83.5,160.1 85.1,157.0 86.9,153.8 88.7,150.8 90.6,147.8 92.6,144.9 94.7,142.1 96.9,139.3 99.2,136.6 101.5,134.0 103.9,131.4 106.5,128.9 109.1,126.5 111.8,124.1 114.7,121.8 117.6,119.6 120.6,117.5 123.8,115.4 127.0,113.4 130.3,111.4 133.8,109.5 137.4,107.7 141.1,105.9 144.9,104.2 148.8,102.5 152.8,100.9 157.0,99.3 161.2,97.8 165.6,96.4 170.2,95.0 174.8,93.6 179.6,92.3 184.5,91.0 189.6,89.8 194.7,88.6 200.1,87.5 205.5,86.4 211.1,85.3 216.8,84.3 222.7,83.3 228.8,82.3 234.9,81.4 241.3,80.5 247.7,79.7 254.3,78.8 261.1,78.0 268.1,77.2 275.2,76.5 282.4,75.7 289.8,75.0 297.4,74.4 305.1,73.7 313.0,73.1 321.1,72.4 329.4,71.9 337.8,71.3 346.4,70.7 355.1,70.2 364.1,69.7 373.2,69.1 382.5,68.7 392.0,68.2 401.7,67.7 411.5,67.3 421.6,66.9 431.8,66.4 442.2,66.0 452.8,65.6 463.6,65.3 474.6,64.9 485.9,64.5 497.3,64.2 508.9,63.9 520.7,63.5 532.7,63.2 544.9,62.9 557.4,62.6 570.0,62.3" fill="none" stroke="#1565c0" stroke-width="4"/><circle cx="116.7" cy="120.3" r="6" fill="#c62828"/><circle cx="230.0" cy="82.2" r="6" fill="#c62828"/><circle cx="570.0" cy="62.3" r="6" fill="#c62828"/><text x="60" y="314" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" fill="#263238">1</text><text x="117" y="314" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" fill="#263238">2</text><text x="230" y="314" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" fill="#263238">4</text><text x="343" y="314" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" fill="#263238">6</text><text x="457" y="314" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" fill="#263238">8</text><text x="570" y="314" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" fill="#263238">10</text><text x="60" y="30" font-family="Arial,sans-serif" font-size="20" fill="#263238">Ρυθμός του ρολογιού (μακριά: 1)</text><text x="315" y="348" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" fill="#263238">Απόσταση r σε ακτίνες Schwarzschild</text></svg></div><p>Σε απόσταση \(2r_s\) ο ρυθμός είναι περίπου 0,707, σε \(4r_s\) περίπου 0,866 και σε \(10r_s\) περίπου 0,949. Όσο πλησιάζουμε τον ορίζοντα, ο ρυθμός τείνει στο μηδέν.</p>
```
Evidence: The section described an animation that no longer exists. Replaced by the formula and its exact curve: √(1−1/2) = 0.7071067811865476, √(1−1/4) = 0.8660254037844386, √(1−1/10) = 0.9486832980505138; formula https://en.wikipedia.org/w/index.php?title=Schwarzschild_metric&action=raw

OLD:
```
, με μικρότερη συχνότητα και ενέργεια. Η εικόνα το κάνει αυτό ορατό.
```
NEW:
```
, με μικρότερη συχνότητα και ενέργεια.
```
Evidence: No such picture.

## 39 — Τρισδιάστατος χρόνος και σύμπαν έξι διαστάσεων: Η πρόταση του Kletetschka (2025)
OLD:
```
Ο φυσικός <b>Gunther Kletetschka</b> (University of Alaska Fairbanks)
```
NEW:
```
Ο <b>Gunther Kletetschka</b>, αναπληρωτής καθηγητής έρευνας στο Γεωφυσικό Ινστιτούτο του University of Alaska Fairbanks,
```
Evidence: «associate research professor Gunther Kletetschka at the UAF Geophysical Institute», https://www.uaf.edu/news/uaf-professors-work-is-a-step-toward-elusive-theory-of-everything.php

OLD:
```
Physicist <b>Gunther Kletetschka</b> (University of Alaska Fairbanks) suggests
```
NEW:
```
<b>Gunther Kletetschka</b>, associate research professor at the Geophysical Institute of the University of Alaska Fairbanks, suggests
```
Evidence: Same source.

OLD:
```
Δεν σημαίνει ότι έχουμε “τρεις ώρες”
```
NEW:
```
Κατά τον Kletetschka, ο τρισδιάστατος χρόνος είναι το πρωταρχικό υπόβαθρο και ο χώρος δευτερεύουσα εκδήλωσή του. Δεν σημαίνει ότι έχουμε “τρεις ώρες”
```
Evidence: «These three time dimensions are the primary fabric of everything … Space still exists with its three dimensions, but it’s more like the paint on the canvas», same source: the main thesis was missing.

OLD:
```
It doesn’t mean “three clocks” running at once.
```
NEW:
```
For Kletetschka, three-dimensional time is the primary fabric and space is a secondary manifestation. It doesn’t mean “three clocks” running at once.
```
Evidence: Same.

OLD:
```
Είναι μια πρόταση που βρίσκεται σε <b>θεωρητικό στάδιο</b>.
```
NEW:
```
Είναι μια πρόταση που βρίσκεται σε <b>θεωρητικό στάδιο</b>. Η ανακοίνωση του ίδιου του πανεπιστημίου τοποθετεί την έρευνα για τον πολυδιάστατο χρόνο έξω από το κύριο ρεύμα της Φυσικής.
```
Evidence: «a subject outside of mainstream physics», same source.

OLD:
```
It is currently a <b>theoretical proposal</b>.
```
NEW:
```
It is currently a <b>theoretical proposal</b>. The university’s own release places research on multidimensional time outside mainstream physics.
```
Evidence: Same.

OLD:
```
Οι επιστήμονες την εξετάζουν γιατί μπορεί
```
NEW:
```
Ορισμένοι ερευνητές εξετάζουν τέτοιες ιδέες γιατί μπορεί
```
Evidence: Not «the scientists».

OLD:
```
Physicists explore such frameworks
```
NEW:
```
Some physicists explore such frameworks
```
Evidence: Same.

OLD:
```
Πηγή: Reports in Advances of Physical Sciences (2025)
```
NEW:
```
Πηγή: G. Kletetschka, Reports in Advances of Physical Sciences (2025), DOI: 10.1142/S2424942425500045
```
Evidence: Reference as in the English version; DOI confirmed by the search result (21 April 2025).

OLD:
```
Αν τελικά η θεωρία επαληθευτεί ή όχι, δεν το ξέρουμε.
```
NEW:
```
Αν τελικά η θεωρία θα επαληθευτεί, δεν το ξέρουμε.
```
Evidence: Grammar.

OLD:
```
height="360"
```
NEW:
```

```
Evidence: Fixed size wider than a phone; next edit gives the fluid width.

OLD:
```
width="640" />
```
NEW:
```
style="display:block;height:auto;margin:0 auto;max-width:100%;width:640px;" />
```
Evidence: Same; scrollWidth at 390 px was 648 px.

## 40 — GPS και Σχετικότητα: Γιατί τα ρολόγια των δορυφόρων χρειάζονται διόρθωση
OLD:
```
το λεγόμενο <em data-end="1495" data-start="1468">βαρυτικό χρονικό διάστημα</em>
```
NEW:
```
η λεγόμενη <em>βαρυτική διαστολή του χρόνου</em>
```
Evidence: «Βαρυτικό χρονικό διάστημα» is a wrong rendering of gravitational time dilation.

OLD:
```
Η διαφορά είναι μόλις <strong data-end="1760" data-start="1726">38 μικροδευτερόλεπτα την ημέρα</strong>, αλλά αν δεν διορθωνόταν, θα προκαλούσε ένα σφάλμα <strong data-end="1848" data-start="1812">περίπου 10 χιλιομέτρων την ημέρα</strong> στις μετρήσεις θέσης!
```
NEW:
```
Η συνολική διαφορά είναι μόλις <strong>38 μικροδευτερόλεπτα την ημέρα</strong>. Σε τόσο χρόνο, όμως, το φως διανύει περίπου 11,5 χιλιόμετρα. Γι’ αυτό, χωρίς διόρθωση, το σφάλμα στις αποστάσεις θα μεγάλωνε κατά <strong>περισσότερο από 10 χιλιόμετρα την ημέρα</strong>.
```
Evidence: Computed for a = 26,561.75 km: GR +45.7194, SR −7.2132, net 38.5062 μs/day; × c = 11.5439 km/day.

OLD:
```
κινούνται με μεγάλη ταχύτητα, οπότε ο χρόνος τους επιβραδύνεται.
```
NEW:
```
κινούνται με μεγάλη ταχύτητα, οπότε τα ρολόγια τους πηγαίνουν πίσω περίπου 7,2 μικροδευτερόλεπτα την ημέρα.
```
Evidence: Computed: 7.2131626 μs/day.

OLD:
```
βρίσκονται πιο μακριά από το βαρυτικό πεδίο της Γης, οπότε ο χρόνος τους επιταχύνεται.
```
NEW:
```
βρίσκονται ψηλά, όπου η βαρύτητα της Γης είναι ασθενέστερη, οπότε τα ρολόγια τους πηγαίνουν μπροστά περίπου 45,7 μικροδευτερόλεπτα την ημέρα.
```
Evidence: Computed: 45.7194045 μs/day. The satellites are inside the field, not away from it.

OLD:
```
Ο συνδυασμός αυτών των φαινομένων οδηγεί
```
NEW:
```
Το άθροισμα, περίπου +38,5, διορθώνεται, και αυτό οδηγεί
```
Evidence: 45.72 − 7.21 = 38.51.

OLD:
```
Η Γη, για παράδειγμα, δεν ασκεί δύναμη όπως την περιέγραφε ο Νεύτωνας·
```
NEW:
```
Στην εικόνα αυτή η Γη δεν ασκεί δύναμη, όπως την περιέγραφε ο Νεύτωνας·
```
Evidence: Attributed to the theory.

OLD:
```
Από τα όρη της Ελβετίας όπου ο Einstein συνέλαβε τη θεωρία του,
```
NEW:
```
Από το γραφείο ευρεσιτεχνιών της Βέρνης, όπου ο Einstein είχε το 1907 την πρώτη ιδέα,
```
Evidence: Einstein worked at the Bern patent office until 1909 and formulated the equivalence principle there in 1907; no mountains. https://en.wikipedia.org/w/index.php?title=Introduction_to_general_relativity&action=raw

## 41 — Αϊνστάιν, Λόρεντζ και Πουανκαρέ: Ποιος θεμελίωσε την Ειδική Σχετικότητα;
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiuL2djl49Ems8HqNol_NHB3WRGw9Hb1ygb75U6axvvUxEvFwDhouNJUlF2Liao2h28ihG7IY_5ZB8Cv7RvLfFsiW8df8kVOSPZGZRJO7gRp7hl4e50F9i05mLKfuM_5pws9p7wPml01j4XGmxZ766VCiMNw1drOTmj49Dr4pY7gUReK5lUWk3X5L-3q1E/s600/2099cd03-472c-4ce6-9f61-d0e075ba7cc1.jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:600px;max-width:100%;" border="0" data-original-height="600" data-original-width="600" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiuL2djl49Ems8HqNol_NHB3WRGw9Hb1ygb75U6axvvUxEvFwDhouNJUlF2Liao2h28ihG7IY_5ZB8Cv7RvLfFsiW8df8kVOSPZGZRJO7gRp7hl4e50F9i05mLKfuM_5pws9p7wPml01j4XGmxZ766VCiMNw1drOTmj49Dr4pY7gUReK5lUWk3X5L-3q1E/s1600/2099cd03-472c-4ce6-9f61-d0e075ba7cc1.jpg" alt="Ήταν η Θεωρία της Σχετικότητας αποκλειστικά έργο του Αϊνστάιν;"/></a></div>
```
NEW:
```

```
Evidence: AI portrait of Einstein (rule j3); the article keeps five real pictures.

OLD:
```
αντιλαμβανόμαστε το,χώρο
```
NEW:
```
αντιλαμβανόμαστε τον χώρο
```
Evidence: Typo.

OLD:
```
alt="Από τον Μάξγουελ στη γέννηση της σχετικότητας"
```
NEW:
```
alt="Παλιά φωτογραφία του Τζέιμς Κλερκ Μάξγουελ σε προφίλ, με μεγάλη γενειάδα"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
alt="Από τον Μάξγουελ στη γέννηση της σχετικότητας - Εικόνα 2"
```
NEW:
```
alt="Το ηλεκτρομαγνητικό φάσμα από τις ακτίνες γ ως τα ραδιοκύματα, με μεγέθυνση του ορατού φωτός (400–700 nm)"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
alt="Οι προάγγελοι: Λόρεντζ και Πουανκαρέ"
```
NEW:
```
alt="Ο Χέντρικ Λόρεντζ καθισμένος μπροστά σε πίνακα με εξισώσεις"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
alt="Οι προάγγελοι: Λόρεντζ και Πουανκαρέ - Εικόνα 2"
```
NEW:
```
alt="Πορτρέτο του Ανρί Πουανκαρέ με γυαλιά και γενειάδα"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
Ένα διάγραμμα που δείχνει το ορατό φάσμα.
```
NEW:
```
Το ηλεκτρομαγνητικό φάσμα. Το ορατό φως είναι μια στενή ζώνη του, από 400 ως 700 nm περίπου.
```
Evidence: The picture shows the whole electromagnetic spectrum.

OLD:
```
Ο Άλμπερτ Αϊνστάιν και ο Χέντρικ Άντουν Λόρεντς/
```
NEW:
```
Ο Άλμπερτ Αϊνστάιν και ο Χέντρικ Λόρεντζ, 1921
```
Evidence: Typos; the year is the one in the alt text.

OLD:
```
συνέθεσε ένα σύνολο <strong data-end="1150" data-start="1128">τεσσάρων εξισώσεων</strong>
```
NEW:
```
συνέθεσε ένα σύνολο <strong>εξισώσεων</strong> (σήμερα γράφονται ως τέσσερις)
```
Evidence: The four-equation form is due to Heaviside (1884), not Maxwell, https://en.wikipedia.org/wiki/History_of_Maxwell%27s_equations

OLD:
```
ίδιοι για όλους τους παρατηρητές</strong>, ανεξαρτήτως ταχύτητας
```
NEW:
```
ίδιοι για όλους τους παρατηρητές</strong> που κινούνται ομαλά μεταξύ τους
```
Evidence: Principle of relativity concerns uniform motion, https://en.wikipedia.org/w/index.php?title=Relativity_priority_dispute&action=raw

OLD:
```
Χρησιμοποίησε τα ίδια μαθηματικά με τον Λόρεντζ
```
NEW:
```
Κατέληξε στους ίδιους μετασχηματισμούς με τον Λόρεντζ
```
Evidence: Einstein derived the transformations from two principles, same source.

OLD:
```
ο χρόνος και ο χώρος <strong data-end="3941" data-start="3908">εξαρτώνται από την παρατήρηση</strong>
```
NEW:
```
ο χρόνος και ο χώρος <strong>εξαρτώνται από την κίνηση του παρατηρητή</strong>
```
Evidence: Not «on the observation».

OLD:
```
Ακόμα και ο ίδιος ο Λόρεντζ παραδέχτηκε αργότερα:
```
NEW:
```
Ο ίδιος ο Λόρεντζ, σε συνέδριο το 1927, είπε ότι για εκείνον ο μετασχηματισμός του χρόνου ήταν μόνο μια βοηθητική υπόθεση, και πρόσθεσε:
```
Evidence: «I considered my time transformation only as a heuristic working hypothesis. So the theory of relativity is really solely Einstein's work», Conference on the Michelson–Morley Experiment (1927, printed 1928), https://en.wikipedia.org/w/index.php?title=Relativity_priority_dispute&action=raw

OLD:
```
«Η θεωρία της σχετικότητας είναι πράγματι αποκλειστικά έργο του Αϊνστάιν.»
```
NEW:
```
«Έτσι, η θεωρία της σχετικότητας είναι πράγματι αποκλειστικά έργο του Αϊνστάιν.»
```
Evidence: Exact wording, same source.

OLD:
```
Από αυτήν προέκυψαν η <strong data-end="4310" data-start="4288">γενική σχετικότητα</strong>, η <strong data-end="4328" data-start="4314">κοσμολογία</strong>, η <strong data-end="4353" data-start="4332">πυρηνική ενέργεια</strong>, αλλά και η <strong data-end="4384" data-start="4366">τεχνολογία GPS</strong> που χρησιμοποιούμε καθημερινά.
```
NEW:
```
Την ακολούθησαν η <strong>γενική σχετικότητα</strong> (1915) και η σύγχρονη <strong>κοσμολογία</strong>. Τη χρειαζόμαστε επίσης για να υπολογίσουμε την ενέργεια των <strong>πυρηνικών αντιδράσεων</strong> και για να λειτουργεί σωστά το <strong>GPS</strong>.
```
Evidence: Nuclear energy did not «result» from relativity; E = mc² gives the energy balance.

OLD:
```
και έναν <strong data-end="5017" data-start="4998">δημιουργό ιδεών</strong>.
```
NEW:
```
και έναν <strong>δημιουργό ιδεών</strong>.</p><p>Πηγή έμπνευσης: <a href="https://engines.egr.uh.edu/episode/3021" target="_blank">«The Engines of Our Ingenuity», επεισόδιο 3021</a>, University of Houston.
```
Evidence: The article follows this essay (same pictures, same Lorentz sentence); the link comes from the duplicate that is deleted.

## 42 — Ειδική και Γενική Σχετικότητα: Ποιες είναι οι διαφορές τους;
OLD:
```
alt="Ποια είναι η διαφορά μεταξύ Ειδικής και Γενικής Θεωρίας της Σχετικότητας;"
```
NEW:
```
alt="Εξώφυλλο του βιβλίου «Relativity: The Special and the General Theory» με φωτογραφία του Αϊνστάιν"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
Εξετάζει την <strong data-end="453" data-start="415">κίνηση σωμάτων με σταθερή ταχύτητα</strong> (χωρίς επιτάχυνση), και <strong data-end="552" data-start="478">τι συμβαίνει όταν αυτές οι ταχύτητες πλησιάζουν την ταχύτητα του φωτός</strong>.
```
NEW:
```
Εξετάζει τον χώρο και τον χρόνο <strong>όταν η βαρύτητα είναι αμελητέα</strong>, όπως τους μετρούν παρατηρητές που κινούνται μεταξύ τους με σταθερή ταχύτητα. Τα φαινόμενά της γίνονται έντονα <strong>όταν οι ταχύτητες πλησιάζουν την ταχύτητα του φωτός</strong>. Μπορεί να περιγράψει και σώματα που επιταχύνονται.
```
Evidence: Special relativity does treat accelerated bodies; what it leaves out is gravity, https://en.wikipedia.org/wiki/Acceleration_(special_relativity)

OLD:
```
Ο χρόνος κυλά πιο αργά για έναν παρατηρητή που κινείται γρήγορα σε σχέση με έναν ακίνητο.
```
NEW:
```
Ένα ρολόι που κινείται ως προς εμάς το μετράμε να πηγαίνει πιο αργά από το δικό μας.
```
Evidence: The effect is mutual; nobody is «at rest» absolutely.

OLD:
```
Τα αντικείμενα συρρικνώνονται στη διεύθυνση της κίνησης.
```
NEW:
```
Το μήκος ενός σώματος που κινείται ως προς εμάς το μετράμε μικρότερο, στη διεύθυνση της κίνησης.
```
Evidence: Same.

OLD:
```
κινούμενα ή επιταχυνόμενα συστήματα αναφοράς
```
NEW:
```
οποιαδήποτε συστήματα αναφοράς
```
Evidence: General covariance; moving frames belong already to the special theory.

OLD:
```
Οι μάζες κινούνται σε «ευθείες γραμμές»
```
NEW:
```
Τα σώματα που πέφτουν ελεύθερα κινούνται σε «ευθείες γραμμές»
```
Evidence: Only free bodies follow geodesics.

OLD:
```
κοντά σε μεγάλα βαρυτικά πεδία
```
NEW:
```
κοντά σε μεγάλες μάζες
```
Evidence: Wording.

OLD:
```
Υπαρξη μαύρων τρυπών
```
NEW:
```
Ύπαρξη μαύρων τρυπών
```
Evidence: Accent.

OLD:
```
Τεχνολογίες ακριβείας (GPS, βαρυτικά κύματα κ.ά.)
```
NEW:
```
Μετρήσεις ακριβείας (GPS, ανίχνευση βαρυτικών κυμάτων κ.ά.)
```
Evidence: Gravitational waves are not a technology.

OLD:
```
Ομοιόμορφη κίνηση (χωρίς επιτάχυνση)
```
NEW:
```
Κάθε κίνηση, χωρίς βαρύτητα
```
Evidence: As above.

OLD:
```
Επιταχυνόμενη κίνηση, βαρύτητα
```
NEW:
```
Κάθε κίνηση, με βαρύτητα
```
Evidence: As above.

OLD:
```
Εξηγεί τη βαρύτητα ως καμπύλωση χώρου
```
NEW:
```
Εξηγεί τη βαρύτητα ως καμπύλωση του χωροχρόνου
```
Evidence: Spacetime.

OLD:
```
Ειδική γεωμετρία, απλές μετασχηματίσεις
```
NEW:
```
Μετασχηματισμοί Λόρεντζ, γεωμετρία Μινκόφσκι
```
Evidence: «Απλές μετασχηματίσεις» is not Greek; tools of the special theory, https://en.wikipedia.org/w/index.php?title=Spacetime&action=raw

OLD:
```
Μαύρες τρύπες, σύμπαν, κοσμολογία
```
NEW:
```
GPS, μαύρες τρύπες, κοσμολογία
```
Evidence: Satellite clocks need both theories (computed −7.2 and +45.7 μs/day).

OLD:
```
" /></a></div>✅ <strong data-end="1256"
```
NEW:
```
" alt="Αριστερά διαστημόπλοιο με ρολόγια για την Ειδική Σχετικότητα, δεξιά πλανήτης με τροχιές για τη Γενική" /></a></div>✅ <strong data-end="1256"
```
Evidence: The picture had no alt.

## 43 — Χέρμαν Μινκόφσκι: Ο μαθηματικός που ένωσε χώρο και χρόνο στον χωροχρόνο
OLD:
```
Σήμερα, 22 Ιουνίου, συμπληρώνονται ακριβώς 161 χρόνια από τη γέννηση του <b>Χέρμαν Μινκόφσκι (1864–1909)</b>, ενός από τους πιο σημαντικούς μαθηματικούς και φυσικούς της σύγχρονης εποχής.
```
NEW:
```
Στις 22 Ιουνίου 1864 γεννήθηκε ο <b>Χέρμαν Μινκόφσκι (1864–1909)</b>, ένας από τους σημαντικότερους μαθηματικούς της εποχής του και δάσκαλος του Αϊνστάιν στη Ζυρίχη.
```
Evidence: «Today … exactly 161 years» was true only on 22 June 2025. «22 June 1864 – 12 January 1909»; «he was one of Einstein's teachers», https://en.wikipedia.org/w/index.php?title=Hermann_Minkowski&action=raw

OLD:
```
alt="Χέρμαν Μινκόφσκι: Ο Μαθηματικός που Ενέπνευσε τη Θεωρία της Σχετικότητας"
```
NEW:
```
alt="Φωτογραφία του νεαρού Χέρμαν Μινκόφσκι με σγουρά μαλλιά και γυαλιά μύτης"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
" /></a></div>Τι είναι ο χωροχρόνος;
```
NEW:
```
" alt="Ο Χέρμαν Μινκόφσκι δίπλα στη μετρική του επίπεδου χωροχρόνου: διαγώνιος πίνακας με στοιχεία 1, −1, −1, −1" /></a></div>Τι είναι ο χωροχρόνος;
```
Evidence: The picture had no alt; matrix as seen, diag(1,−1,−1,−1).

OLD:
```
"χωροχρόνο" — μια ιδέα που αποτέλεσε τη βάση για τη θεωρία της ειδικής σχετικότητας του Άλμπερτ Αϊνστάιν.
```
NEW:
```
«χωροχρόνο». Έδωσε έτσι, το 1908, γεωμετρική μορφή στην ειδική σχετικότητα που είχε δημοσιεύσει ο Άλμπερτ Αϊνστάιν το 1905. Πάνω σε αυτή τη γεωμετρία στηρίχτηκε αργότερα και η γενική σχετικότητα.
```
Evidence: Wrong order: special relativity (1905) came first. «By 1908 Minkowski realized that the special theory of relativity, introduced by his former student Albert Einstein in 1905 …», https://en.wikipedia.org/w/index.php?title=Hermann_Minkowski&action=raw

OLD:
```
Ο Μινκόφσκι γεννήθηκε στη Γερμανία και εργάστηκε κυρίως ως καθηγητής στο Πανεπιστήμιο του Γκέτινγκεν.
```
NEW:
```
Ο Μινκόφσκι γεννήθηκε στο Αλεξότας, τότε στη Ρωσική Αυτοκρατορία και σήμερα μέρος του Κάουνας στη Λιθουανία. Το 1872 η οικογένειά του εγκαταστάθηκε στο Κένιγκσμπεργκ. Δίδαξε στη Βόννη, στο Κένιγκσμπεργκ, στη Ζυρίχη και, από το 1902 ως τον θάνατό του, στο Γκέτινγκεν. Θεμελίωσε επίσης τη γεωμετρία των αριθμών.
```
Evidence: «born in the town of Aleksotas … Kingdom of Poland, since 1864 part of the Russian Empire»; «the family moved to Königsberg in 1872»; «taught in Bonn (1887–1894), Königsberg (1894–1896) and Zürich (1896–1902), and finally in Göttingen from 1902», https://en.wikipedia.org/w/index.php?title=Hermann_Minkowski&action=raw

OLD:
```
Ο Μινκόφσκι περιέγραψε με τη χαρακτηριστική του διαύγεια την αλλαγή στην αντίληψη του χώρου και του χρόνου με τα λόγια:
```
NEW:
```
Στην ομιλία του «Χώρος και Χρόνος», στην Κολωνία στις 21 Σεπτεμβρίου 1908, ο Μινκόφσκι είπε:
```
Evidence: «address called “Space and Time” delivered at the 80th Assembly of German Natural Scientists and Physicians (21 September 1908)», https://en.wikipedia.org/w/index.php?title=Hermann_Minkowski&action=raw

OLD:
```
«Πλέον, ο χώρος από μόνος του, και ο χρόνος από μόνος του, είναι καταδικασμένοι να εξαφανιστούν σε απλές σκιές· μόνο η ένωση και των δύο μπορεί να διατηρήσει μια ανεξάρτητη, αληθινή πραγματικότητα.»
```
NEW:
```
«Από εδώ και πέρα ο χώρος από μόνος του και ο χρόνος από μόνος του είναι καταδικασμένοι να σβήσουν σε απλές σκιές, και μόνο ένα είδος ένωσης των δύο θα διατηρήσει ανεξάρτητη πραγματικότητα.»
```
Evidence: «Henceforth space by itself, and time by itself, are doomed to fade away into mere shadows, and only a kind of union of the two will preserve an independent reality», https://en.wikipedia.org/w/index.php?title=Hermann_Minkowski&action=raw

OLD:
```
, ανοίγοντας τον δρόμο για τη θεωρία της σχετικότητας και μια βαθύτερη κατανόηση της πραγματικότητας.
```
NEW:
```
 και άνοιξε τον δρόμο για τη γενική σχετικότητα του 1915.
```
Evidence: Special relativity preceded it.

OLD:
```
Ο Μινκόφσκι απέδειξε ότι ο χρόνος και ο χώρος δεν είναι απόλυτα ανεξάρτητα, αλλά συνυπάρχουν και αλληλεπιδρούν με τρόπους που εξηγούν φαινόμενα όπως η σταθερή ταχύτητα του φωτός και η σχετικότητα του χρόνου.
```
NEW:
```
Δύο παρατηρητές που κινούνται μεταξύ τους μετρούν διαφορετικές αποστάσεις και διαφορετικές διάρκειες. Συμφωνούν όμως στην ποσότητα \(x^2+y^2+z^2-c^2t^2\), που παίζει στον χωροχρόνο τον ρόλο της απόστασης.
```
Evidence: Constancy of c is a postulate, not explained by it; «the invariant interval x²+y²+z²−c²t²», https://en.wikipedia.org/w/index.php?title=Hermann_Minkowski&action=raw

OLD:
```
Αυτό σημαίνει πως ο χρόνος για κάποιον που κινείται πολύ γρήγορα θα κυλά διαφορετικά σε σχέση με κάποιον που είναι ακίνητος.
```
NEW:
```
Από αυτό προκύπτει ότι δύο παρατηρητές που κινούνται γρήγορα ο ένας ως προς τον άλλον δεν μετρούν τον ίδιο χρόνο ανάμεσα στα ίδια γεγονότα.
```
Evidence: Nobody is absolutely at rest.

## 44 — Καρλ Σβάρτσιλντ: Η πρώτη ακριβής λύση των εξισώσεων του Αϊνστάιν (1915)
OLD:
```
ενώ ο Α' Παγκόσμιος Πόλεμος μαίνονταν στο Ανατολικό Μέτωπο
```
NEW:
```
ενώ ο Α' Παγκόσμιος Πόλεμος μαινόταν
```
Evidence: Grammar; the front follows in the next sentence.

OLD:
```
, από τα χαρακώματα του πολέμου, βρήκε την πρώτη ακριβή λύση των εξισώσεων της Γενικής Σχετικότητας του Άλμπερτ Αϊνστάιν—μια λύση που χρειάστηκε στον ίδιο τον Αϊνστάιν μια ολόκληρη δεκαετία για να διατυπώσει.
```
NEW:
```
, που υπηρετούσε στο πυροβολικό στο ρωσικό μέτωπο, βρήκε την πρώτη ακριβή λύση των εξισώσεων της Γενικής Σχετικότητας. Ο Άλμπερτ Αϊνστάιν τις είχε παρουσιάσει μόλις έναν μήνα νωρίτερα, ύστερα από περίπου οκτώ χρόνια δουλειάς.
```
Evidence: Einstein needed the years for the equations, not for this solution; equations 25 November 1915, letter 22 December 1915; work 1907–1915, https://en.wikipedia.org/w/index.php?title=Introduction_to_general_relativity&action=raw ; service in the artillery, https://en.wikipedia.org/w/index.php?title=Karl_Schwarzschild&action=raw

OLD:
```
Η απάντηση του πατέρα της σχετικότητας ήταν γεμάτη θαυμασμό: <em>«Δεν περίμενα ότι ένα τόσο περίπλοκο πρόβλημα θα μπορούσε να λυθεί με τόσο απλό τρόπο. Η δουλειά σας με εντυπωσίασε βαθύτατα.»</em>
```
NEW:
```
Ο Αϊνστάιν του απάντησε στις αρχές του 1916: <em>«Διάβασα την εργασία σας με το μεγαλύτερο ενδιαφέρον. Δεν περίμενα ότι θα μπορούσε κανείς να διατυπώσει με τόσο απλό τρόπο την ακριβή λύση του προβλήματος. Μου άρεσε πολύ η μαθηματική σας πραγμάτευση.»</em>
```
Evidence: «I have read your paper with the utmost interest. I had not expected that one could formulate the exact solution of the problem in such a simple way. I liked very much your mathematical treatment of the subject», https://en.wikipedia.org/w/index.php?title=Karl_Schwarzschild&action=raw

OLD:
```
Λίγες μέρες αργότερα, η Πρωσική Ακαδημία Επιστημών δημοσίευσε την εργασία.
```
NEW:
```
Τον Ιανουάριο του 1916 ο Αϊνστάιν παρουσίασε την εργασία στην Πρωσική Ακαδημία Επιστημών, που τη δημοσίευσε την ίδια χρονιά.
```
Evidence: Same letter (9 January 1916): «Next Thursday I shall present the work to the Academy»; Sitzungsberichte 1916, p. 189 ff., https://en.wikipedia.org/w/index.php?title=Karl_Schwarzschild&action=raw

OLD:
```
δημοσίευσε την πρώτη του επιστημονική εργασία για δυαδικά αστέρια
```
NEW:
```
είχε ήδη γράψει δύο εργασίες για τις τροχιές των διπλών αστέρων
```
Evidence: «he wrote his first two papers on the theory of orbits of double stars at this age … published in Astronomische Nachrichten in 1890», https://mathshistory.st-andrews.ac.uk/Biographies/Schwarzschild/

OLD:
```
Πριν κλείσει τα 20, ο νεαρός Σβάρτσιλντ ασχολούνταν ήδη με βαθιά ζητήματα όπως η εξέλιξη των άστρων και η φύση της αστρικής ύλης.
```
NEW:
```
Σπούδασε στο Στρασβούργο και στο Μόναχο, όπου έγινε διδάκτορας το 1896, και εργάστηκε στο αστεροσκοπείο Kuffner της Βιέννης.
```
Evidence: The original sentence has no source; studies and Kuffner observatory: https://en.wikipedia.org/w/index.php?title=Karl_Schwarzschild&action=raw

OLD:
```
σε ηλικία μόλις 28 ετών, έγινε ένας από τους νεότερους διευθυντές αστεροσκοπείου στη Γερμανία.
```
NEW:
```
στα 28 του, έγινε καθηγητής και διευθυντής του αστεροσκοπείου του Γκέτινγκεν. Από το 1909 διηύθυνε το Αστροφυσικό Αστεροσκοπείο του Πότσδαμ.
```
Evidence: «From 1901 until 1909 he was extraordinary professor at Göttingen and also director of the Observatory there … near the end of 1909 … director of the Astrophysical Observatory in Potsdam», https://mathshistory.st-andrews.ac.uk/Biographies/Schwarzschild/

OLD:
```
στο γαλαξία μας
```
NEW:
```
στον γαλαξία μας
```
Evidence: Final ν.

OLD:
```
Το πάθος του για την επιστήμη ήταν τόσο έντονο, που το <strong>1905</strong>, παρά το γεγονός ότι έχασε μέρος της όρασής του παρατηρώντας ηλιακή έκλειψη χωρίς κατάλληλη προστασία, συνέχισε αδιάκοπα τη δουλειά του.
```
NEW:
```
Το <strong>1905</strong> ταξίδεψε στην Αλγερία για να παρατηρήσει την ολική έκλειψη Ηλίου.
```
Evidence: Expedition: Hertzsprung's obituary (1917), https://articles.adsabs.harvard.edu/pdf/1917ApJ....45..285H . The loss of sight is in no source found (two searches; MacTutor, Hertzsprung, Wikipedia are silent).

OLD:
```
Υπηρέτησε στο Ανατολικό Μέτωπο, όπου, ανάμεσα
```
NEW:
```
Υπηρέτησε στο Βέλγιο, στη Γαλλία και στη Ρωσία. Εκεί, ανάμεσα
```
Evidence: «He served in Belgium … France … and then Russia», https://mathshistory.st-andrews.ac.uk/Biographies/Schwarzschild/

OLD:
```
<strong>Σταθερός χρόνος</strong>: Οι συνθήκες δεν αλλάζουν με το χρόνο
```
NEW:
```
<strong>Στατικότητα</strong>: Τίποτα δεν αλλάζει με τον χρόνο
```
Evidence: «Constant time» is not the assumption; the solution is static.

OLD:
```
σε μία μόνο μεταβλητή: την
```
NEW:
```
σε συναρτήσεις μίας μόνο μεταβλητής: της
```
Evidence: What remains are functions of r.

OLD:
```
<strong>ακτίνα r</strong>
```
NEW:
```
<strong>ακτίνας r</strong>
```
Evidence: Agreement with the previous edit.

OLD:
```
Η λύση του αποκάλυψε κάτι εκπληκτικό: υπάρχει μια <strong>κρισιμή απόσταση</strong> από ένα συμπιεσμένο άστρο, πέρα από την οποία ούτε καν το φως δεν μπορεί να δραπετεύσει.
```
NEW:
```
Στη λύση του εμφανίζεται μια <strong>κρίσιμη απόσταση</strong>. Αν όλη η μάζα ενός άστρου συμπιεστεί μέσα σε αυτήν, από το εσωτερικό της δεν μπορεί να δραπετεύσει ούτε το φως. Αυτή η ερμηνεία όμως δόθηκε δεκαετίες αργότερα: ο ίδιος ο Σβάρτσιλντ δεν πίστευε ότι κάτι τέτοιο έχει φυσική σημασία.
```
Evidence: «πέρα από την οποία» was the wrong side; «The modern interpretation … as describing a black hole developed only gradually after Schwarzschild's death», https://en.wikipedia.org/w/index.php?title=Karl_Schwarzschild&action=raw ; «Schwarzschild himself makes clear that he believes that the theoretical solution is physically meaningless», https://mathshistory.st-andrews.ac.uk/Biographies/Schwarzschild/

OLD:
```
<strong>Rs = 2GM/c²</strong>
```
NEW:
```
<strong>R<sub>s</sub> = 2GM/c²</strong>
```
Evidence: Subscript.

OLD:
```
<strong>Rs</strong> =
```
NEW:
```
<strong>R<sub>s</sub></strong> =
```
Evidence: Subscript.

OLD:
```
<strong>δεν πίστευε</strong>
```
NEW:
```
<strong>δεν πίστευε</strong> (και το υποστήριξε σε άρθρο του 1939)
```
Evidence: Einstein 1939, Annals of Mathematics 40, 922; https://en.wikipedia.org/w/index.php?title=Oppenheimer%E2%80%93Snyder_model&action=raw

OLD:
```
από αυτοάνοση νόσο που επιδεινώθηκε λόγω των συνθηκών στο μέτωπο.
```
NEW:
```
πιθανότατα από πέμφιγα, μια αυτοάνοση νόσο του δέρματος που εκδηλώθηκε ενώ υπηρετούσε στη Ρωσία.
```
Evidence: «possibly from the autoimmune disease pemphigus, which he developed while at the Russian front», https://en.wikipedia.org/w/index.php?title=Karl_Schwarzschild&action=raw ; worsening by the conditions is unsupported.

OLD:
```
να δει την επιβεβαίωση της θεωρίας του
```
NEW:
```
να δει τι περιέγραφε η λύση του
```
Evidence: He had no theory of black holes.

OLD:
```
Απέδειξαν ότι πολύ μεγάλα άστρα, όταν
```
NEW:
```
Έδειξαν, με ένα εξιδανικευμένο μοντέλο, ότι πολύ μεγάλα άστρα, όταν
```
Evidence: Homogeneous pressureless sphere, https://en.wikipedia.org/w/index.php?title=Oppenheimer%E2%80%93Snyder_model&action=raw

OLD:
```
Ήταν η <strong>άμεση επιβεβαίωση</strong> όχι μόνο της ύπαρξης των μαύρων τρυπών, αλλά και της Γενικής Σχετικότητας και, κατ' επέκταση, της λύσης του Σβάρτσιλντ.
```
NEW:
```
Ήταν <strong>ισχυρή επιβεβαίωση</strong> και της ύπαρξης των μαύρων τρυπών και της Γενικής Σχετικότητας. Οι πραγματικές μαύρες τρύπες, πάντως, περιστρέφονται, και τις περιγράφει η γενικότερη λύση του Kerr (1963).
```
Evidence: The final hole of GW150914 had spin about 0.67, so the metric is Kerr, https://en.wikipedia.org/w/index.php?title=First_observation_of_gravitational_waves&action=raw

OLD:
```
κατέγραψε την πρώτη εικόνα του ορίζοντος γεγονότων μιας μαύρης τρύπας—μια άμεση οπτική επιβεβαίωση των ιδεών που γεννήθηκαν στα χαρακώματα του 1915.
```
NEW:
```
έδωσε στη δημοσιότητα την πρώτη εικόνα της <strong>σκιάς</strong> μιας μαύρης τρύπας, στο κέντρο του γαλαξία M87. Ο ίδιος ο ορίζοντας δεν φαίνεται· βλέπουμε τον φωτεινό δακτύλιο γύρω του.
```
Evidence: The EHT image shows the shadow, not the horizon, https://en.wikipedia.org/w/index.php?title=Event_Horizon_Telescope&action=raw

OLD:
```
Η κληρονομιά ενός ανεκπλήρωτου νου
```
NEW:
```
Η κληρονομιά του
```
Evidence: «Ανεκπλήρωτος νους» is meaningless.

OLD:
```
<strong>112 επιστημονικές εργασίες</strong> σε διάφορους τομείς
```
NEW:
```
<strong>Περίπου 120 δημοσιεύσεις</strong> σε πολλούς τομείς της αστρονομίας, της οπτικής και
```
Evidence: Hertzsprung (1917): a list that «contains about 120 numbers», https://articles.adsabs.harvard.edu/pdf/1917ApJ....45..285H ; no source for 112.

OLD:
```
Το <strong>πρώτο αναλυτικό μοντέλο μαύρης τρύπας</strong> στην ιστορία
```
NEW:
```
Η <strong>πρώτη ακριβής λύση</strong> των εξισώσεων του Αϊνστάιν, που σήμερα τη διαβάζουμε ως το απλούστερο μοντέλο μαύρης τρύπας
```
Evidence: «the simplest exact model of a black hole», understood later, https://en.wikipedia.org/w/index.php?title=Karl_Schwarzschild&action=raw

OLD:
```
στη σκοτεινή πλευρά της Σελήνης
```
NEW:
```
στην αθέατη πλευρά της Σελήνης
```
Evidence: «on the far side of the Moon», https://en.wikipedia.org/w/index.php?title=Karl_Schwarzschild&action=raw ; it is not dark.

OLD:
```
όπου ο χωροχρόνος στρέφεται προς τα μέσα και ο χρόνος ίδιος σταματά
```
NEW:
```
όπου η καμπύλωση του χωροχρόνου γίνεται ακραία
```
Evidence: Time does not stop for the falling observer.

OLD:
```
«Η επιστήμη είναι η μόνη δραστηριότητα του ανθρώπου που παίρνει αληθινά σοβαρά υπόψη της το θέμα των ατομικών πράξεων και των ατομικών ανακαλύψεων.»
```
NEW:
```
«Τα μαθηματικά, η φυσική, η χημεία και η αστρονομία βαδίζουν σε ένα μέτωπο. Όποια μένει πίσω, τη σέρνουν οι άλλες. Όποια προτρέχει, βοηθά τις υπόλοιπες.»
```
Evidence: The quotation is in no source (searched). Real words: «Mathematics, physics, chemistry, astronomy, march in one front. Whichever lags behind is drawn after. Whichever hastens ahead helps on the others», https://mathshistory.st-andrews.ac.uk/Biographies/Schwarzschild/

OLD:
```
— <strong>Καρλ Σβάρτσιλντ</strong>
```
NEW:
```
— <strong>Καρλ Σβάρτσιλντ</strong>, ομιλία στην Ακαδημία του Βερολίνου, 1913
```
Evidence: Same source.

OLD:
```
"</em> των <a
```
NEW:
```
"</em> του <a
```
Evidence: One author.

OLD:
```
Η λύση που γεννήθηκε στα χαρακώματα
```
NEW:
```
Η λύση που γεννήθηκε στο μέτωπο
```
Evidence: He served in artillery staff work and ballistics, not in the trenches, https://en.wikipedia.org/w/index.php?title=Karl_Schwarzschild&action=raw

## 45 — Το έκτο πρόβλημα του Χίλμπερτ: Μπορεί η φυσική να αποκτήσει αξιώματα;
OLD:
```
alt="Το Έκτο Πρόβλημα του Χίλμπερτ"
```
NEW:
```
alt="Ασπρόμαυρη φωτογραφία του Ντέιβιντ Χίλμπερτ σκεπτικού, με το χέρι στο μέτωπο"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
<b>23 προβλήματα που παρουσίασε ο Γερμανός μαθηματικός στο Διεθνές Συνέδριο Μαθηματικών στο Παρίσι</b>, άνοιξε το δρόμο για ένα ταξίδι στο οποίο συνεχίζουν να ταξιδεύουν οι επιστήμονες — την αναζήτηση μιας ενοποιημένης θεωρίας της φυσικής.<span>
```
NEW:
```
<b>23 προβλήματα που έθεσε ο Γερμανός μαθηματικός με αφορμή το Διεθνές Συνέδριο Μαθηματικών του 1900 στο Παρίσι</b> (στην ομιλία του ανέφερε τα δέκα, ανάμεσά τους και το έκτο) ζητά κάτι ασυνήθιστο: να μπουν σε αξιωματική βάση οι κλάδοι της φυσικής όπου κυριαρχούν τα μαθηματικά.<span>
```
Evidence: He spoke of ten (1, 2, 6, 7, 8, 13, 16, 19, 21, 22), all 23 appeared in print, https://en.wikipedia.org/wiki/Hilbert%27s_problems ; the sixth asks for axiomatization, not a unified theory, https://en.wikipedia.org/w/index.php?title=Hilbert%27s_sixth_problem&action=raw

OLD:
```
το λαμπρό μυαλό του <b>Ντέιβιντ
```
NEW:
```
το μυαλό του <b>Ντέιβιντ
```
Evidence: Hype.

OLD:
```
Ο Χίλμπερτ πρότεινε την ανάπτυξη ενός συνόλου αξιωμάτων, μέσω των οποίων να περιγραφούν μαθηματικά όλα τα φυσικά φαινόμενα. Ήταν μια πρόκληση για ενοποίηση, που θα διέλυε τα όρια μεταξύ των διαφορετικών κλάδων της φυσικής, και στην ουσία ζητούσε την ύπαρξη μιας «κοινής γλώσσας», στην οποία θα μπορούσε να εκφραστεί κάθε φυσική αλήθεια.
```
NEW:
```
Ο Χίλμπερτ είχε δώσει το 1899 αυστηρά αξιώματα για τη γεωμετρία. Πρότεινε να γίνει το ίδιο για τις φυσικές επιστήμες στις οποίες τα μαθηματικά παίζουν σημαντικό ρόλο, πρώτα για τη θεωρία των πιθανοτήτων και τη μηχανική. Ζήτησε ακόμη να αποδειχθεί με αυστηρότητα πώς από τις κινήσεις των ατόμων προκύπτουν οι νόμοι των συνεχών μέσων, όπως τα ρευστά.
```
Evidence: «those physical sciences in which already today mathematics plays an important part; in the first rank are the theory of probabilities and mechanics»; «the limiting processes … which lead from the atomistic view to the laws of motion of continua», https://en.wikipedia.org/w/index.php?title=Hilbert%27s_sixth_problem&action=raw

OLD:
```
Τα μαθηματικά γίνονταν όλο και πιο αφηρημένα, ενώ η φυσική άλλαζε με την εμφάνιση της θεωρίας της σχετικότητας και της κβαντομηχανικής. Παρόλα αυτά, η προσπάθεια ενοποίησης παραμένει εξαιρετικά απαιτητική και έως σήμερα είναι ένα από τα πιο δύσκολα επιστημονικά ζητήματα.
```
NEW:
```
Τα μαθηματικά γίνονταν όλο και πιο αφηρημένα, ενώ η σχετικότητα και η κβαντομηχανική δεν είχαν ακόμη εμφανιστεί. Από τότε έγιναν σημαντικά βήματα: ο Αντρέι Κολμογκόροφ έδωσε το 1933 τα αξιώματα των πιθανοτήτων και ο Τζον φον Νόιμαν το 1932 αυστηρή μαθηματική μορφή στην κβαντομηχανική. Το 2025 οι Γιου Ντενγκ, Ζάχερ Χάνι και Σιάο Μα ανακοίνωσαν ότι παράγουν τις εξισώσεις των ρευστών από τους νόμους του Νεύτωνα για τα σωματίδια. Το πρόβλημα στο σύνολό του δεν θεωρείται λυμένο.
```
Evidence: Relativity (1905) and quantum mechanics (1920s) did not exist in 1900. «In the 1930s, probability theory was put on an axiomatic basis by Andrey Kolmogorov»; von Neumann 1932; Deng, Hani, Ma, arXiv 2503.01800 (2025), https://en.wikipedia.org/w/index.php?title=Hilbert%27s_sixth_problem&action=raw

OLD:
```
Αυτή η ασυμβατότητα αντικατοπτρίζει ακριβώς το μέγεθος και την πολυπλοκότητα του έκτου προβλήματος του Χίλμπερτ.
```
NEW:
```
Όσο δεν υπάρχει ενιαία θεωρία, δεν μπορεί να υπάρξει και ένα κοινό σύστημα αξιωμάτων για ολόκληρη τη φυσική.
```
Evidence: «because there is no ‘theory of everything’ in physics yet, a general axiomatization has not occurred» (post 2433722971729858015, abakcus); https://en.wikipedia.org/w/index.php?title=Hilbert%27s_sixth_problem&action=raw

OLD:
```
Η αναζήτηση για ενοποίηση οδήγησε σε συναρπαστικές θεωρίες όπως:
```
NEW:
```
Παράλληλα, και χωρίς να ξεκινούν από το πρόβλημα του Χίλμπερτ, οι φυσικοί ανέπτυξαν θεωρίες που πλησιάζουν μια ενιαία περιγραφή:
```
Evidence: These theories did not arise from the sixth problem, https://en.wikipedia.org/w/index.php?title=Hilbert%27s_sixth_problem&action=raw

OLD:
```
ασύμβατες και δεν έχουν ενοποιηθεί
```
NEW:
```
δύσκολο να συμβιβαστούν και δεν έχουν ενοποιηθεί
```
Evidence: Precision: no accepted quantum theory of gravity, https://en.wikipedia.org/wiki/Quantum_gravity

OLD:
```
Κάθε μια από αυτές
```
NEW:
```
Καθεμιά από αυτές
```
Evidence: Spelling.

OLD:
```
Όπως έχει ειπωθεί, αυτή η αναζήτηση αποτελεί «το μεγάλο και ευγενές κάλεσμα όσων επιθυμούν να διακρίνουν το νου του Θεού».
```
NEW:
```
Για πολλούς, αυτή η αναζήτηση είναι το μεγάλο και ευγενές κάλεσμα όσων επιθυμούν να διακρίνουν τον νου του Θεού.
```
Evidence: The words in quotation marks have no traceable author; the thought stays, the quotation marks and «όπως έχει ειπωθεί» go.

## 46 — Αϊνστάιν και Χίλμπερτ, Νοέμβριος 1915: Ποιος βρήκε πρώτος τις εξισώσεις πεδίου;
OLD:
```
alt="Ο αγώνας δρόμου Αϊνστάιν–Χίλμπερτ: Ποιος διατύπωσε πρώτος τις εξισώσεις της Γενικής Σχετικότητας;"
```
NEW:
```
alt="Δύο ασπρόμαυρες φωτογραφίες: αριστερά ο Άλμπερτ Αϊνστάιν, δεξιά ο Ντέιβιντ Χίλμπερτ σε προφίλ"
```
Evidence: Picture viewed: the alt now describes what is seen.

OLD:
```
προσπαθούσε για σχεδόν <strong data-end="581" data-start="566">δέκα χρόνια</strong>
```
NEW:
```
προσπαθούσε από το 1907, δηλαδή για περίπου <strong>οκτώ χρόνια</strong>,
```
Evidence: «developed by Albert Einstein between 1907 and 1915», https://en.wikipedia.org/w/index.php?title=Introduction_to_general_relativity&action=raw

OLD:
```
και τα βρήκε στη διαφορική γεωμετρία και τις γεωδαιτικές εξισώσεις του Riemann.
```
NEW:
```
και τα βρήκε στη γεωμετρία του Riemann, με τη βοήθεια του φίλου του μαθηματικού Marcel Grossmann.
```
Evidence: «first made by Einstein and Marcel Grossmann in the so-called Entwurf theory published 1913. Grossmann identified the contracted Riemann tensor as the key», https://en.wikipedia.org/w/index.php?title=General_relativity_priority_dispute&action=raw

OLD:
```
και θεμελιωτής της αξιωματικής μεθόδου. Το 1915, πληροφορείται τις ιδέες του Αϊνστάιν και επιχειρεί
```
NEW:
```
και από τους θεμελιωτές της σύγχρονης αξιωματικής μεθόδου. Το καλοκαίρι του 1915 προσκαλεί τον Αϊνστάιν στο Γκέτινγκεν για μια εβδομάδα διαλέξεων και μετά επιχειρεί
```
Evidence: «David Hilbert invited Einstein to the University of Göttingen for a week to give six two-hour lectures on general relativity, which he did in June–July 1915», https://en.wikipedia.org/w/index.php?title=General_relativity_priority_dispute&action=raw

OLD:
```
μέσω του <strong data-end="1075" data-start="1058">λαγκρανζιανού</strong> της δράσης.
```
NEW:
```
μέσω μιας <strong>αρχής ελάχιστης δράσης</strong>.
```
Evidence: «using an elegant variational principle», https://en.wikipedia.org/w/index.php?title=General_relativity_priority_dispute&action=raw

OLD:
```
16 Νοεμβρίου 1915</strong>: Ο Αϊνστάιν γράφει στον Χίλμπερτ και του εκφράζει ανησυχίες για το αν οι εξισώσεις του ικανοποιούν τη γενική συμμετρία (γενική σχετικότητα).
```
NEW:
```
18 Νοεμβρίου 1915</strong>: Ο Αϊνστάιν απαντά σε γράμμα του Χίλμπερτ ότι, απ’ όσο μπορεί να δει, το σύστημά του συμφωνεί με αυτό που βρήκε ο ίδιος τις προηγούμενες εβδομάδες. Την ίδια μέρα παρουσιάζει στην Ακαδημία του Βερολίνου τον υπολογισμό για το περιήλιο του Ερμή.
```
Evidence: On 16 November Hilbert gave a talk; the letter is of 18 November: «as far as he (Einstein) could tell, Hilbert's system was equivalent to the one he (Einstein) had found in the preceding weeks»; «18 November: Einstein presented the calculation of the perihelion advance», https://en.wikipedia.org/w/index.php?title=General_relativity_priority_dispute&action=raw

OLD:
```
όπου περιλαμβάνονται εξισώσεις πεδίου όμοιες (αλλά όχι πανομοιότυπες) με αυτές του Αϊνστάιν.
```
NEW:
```
με μια αρχή δράσης από την οποία μπορούν να προκύψουν οι εξισώσεις του βαρυτικού πεδίου. Στα τυπογραφικά δοκίμια της 6ης Δεκεμβρίου που σώθηκαν, οι εξισώσεις δεν είναι γραμμένες ρητά και λείπει ένα κομμάτι σελίδας.
```
Evidence: «galley proofs … marked “December 6” … about a quarter of a page is missing … contains Hilbert's action from which the field equations can be obtained … though this was not done in the extant proofs», https://en.wikipedia.org/w/index.php?title=General_relativity_priority_dispute&action=raw

OLD:
```
 Είναι η πιο σημαντική μέρα της καριέρας του.
```
NEW:
```
 Η εργασία δημοσιεύεται στις 2 Δεκεμβρίου.
```
Evidence: Unsupported superlative; «The published paper (Einstein 1915d) appeared on 2 December», https://en.wikipedia.org/w/index.php?title=General_relativity_priority_dispute&action=raw

OLD:
```
το άρθρο του πριν τη δημοσίευση και <strong data-end="1829" data-start="1814">ενσωματώνει</strong> τελικά τα αποτελέσματα του Αϊνστάιν.
```
NEW:
```
το άρθρο του πριν τη δημοσίευση. Αφαιρεί μια συνθήκη που δεν ήταν γενικά συναλλοίωτη και γράφει ότι οι εξισώσεις του φαίνεται να συμφωνούν με τη θεωρία του Αϊνστάιν.
```
Evidence: «dropping a non-covariant gauge condition … he said his differential equations seemed to agree with the “magnificent theory of general relativity established by Einstein in his later papers”», https://en.wikipedia.org/w/index.php?title=General_relativity_priority_dispute&action=raw

OLD:
```
➖ Μη πλήρως σωστές στις 20/11
```
NEW:
```
➖ Δεν γράφονται ρητά στα δοκίμια του Δεκεμβρίου
```
Evidence: Same source.

OLD:
```
Πρώτος που δημοσίευσε τις σωστές εξισώσεις
```
NEW:
```
Πότε δημοσιεύτηκαν οι σωστές εξισώσεις
```
Evidence: Table row made factual.

OLD:
```
✅ Αϊνστάιν
```
NEW:
```
2 Δεκεμβρίου 1915
```
Evidence: «appeared on 2 December», https://en.wikipedia.org/w/index.php?title=General_relativity_priority_dispute&action=raw

OLD:
```
❌ Όχι πρώτος
```
NEW:
```
Μάρτιος 1916
```
Evidence: «Hilbert rewrote his paper for publication (in March 1916)», https://en.wikipedia.org/w/index.php?title=General_relativity_priority_dispute&action=raw

OLD:
```
<div class="sticky end-(--thread-content-margin) h-0 self-end select-none"><div class="absolute end-0 flex items-end"><span class="" data-state="closed"><button aria-label="Copy Table" class="hover:bg-token-bg-tertiary text-token-text-secondary my-1 rounded-sm p-1 transition-opacity group-[:not(:hover):not(:focus-within)]:pointer-events-none group-[:not(:hover):not(:focus-within)]:opacity-0"><svg class="icon" fill="currentColor" height="20" viewbox="0 0 20 20" width="20" xmlns="http://www.w3.org/2000/svg"><path d="M12.668 10.667C12.668 9.95614 12.668 9.46258 12.6367 9.0791C12.6137 8.79732 12.5758 8.60761 12.5244 8.46387L12.4688 8.33399C12.3148 8.03193 12.0803 7.77885 11.793 7.60254L11.666 7.53125C11.508 7.45087 11.2963 7.39395 10.9209 7.36328C10.5374 7.33197 10.0439 7.33203 9.33301 7.33203H6.5C5.78896 7.33203 5.29563 7.33195 4.91211 7.36328C4.63016 7.38632 4.44065 7.42413 4.29688 7.47559L4.16699 7.53125C3.86488 7.68518 3.61186 7.9196 3.43555 8.20703L3.36524 8.33399C3.28478 8.49198 3.22795 8.70352 3.19727 9.0791C3.16595 9.46259 3.16504 9.95611 3.16504 10.667V13.5C3.16504 14.211 3.16593 14.7044 3.19727 15.0879C3.22797 15.4636 3.28473 15.675 3.36524 15.833L3.43555 15.959C3.61186 16.2466 3.86474 16.4807 4.16699 16.6348L4.29688 16.6914C4.44063 16.7428 4.63025 16.7797 4.91211 16.8027C5.29563 16.8341 5.78896 16.835 6.5 16.835H9.33301C10.0439 16.835 10.5374 16.8341 10.9209 16.8027C11.2965 16.772 11.508 16.7152 11.666 16.6348L11.793 16.5645C12.0804 16.3881 12.3148 16.1351 12.4688 15.833L12.5244 15.7031C12.5759 15.5594 12.6137 15.3698 12.6367 15.0879C12.6681 14.7044 12.668 14.211 12.668 13.5V10.667ZM13.998 12.665C14.4528 12.6634 14.8011 12.6602 15.0879 12.6367C15.4635 12.606 15.675 12.5492 15.833 12.4688L15.959 12.3975C16.2466 12.2211 16.4808 11.9682 16.6348 11.666L16.6914 11.5361C16.7428 11.3924 16.7797 11.2026 16.8027 10.9209C16.8341 10.5374 16.835 10.0439 16.835 9.33301V6.5C16.835 5.78896 16.8341 5.29563 16.8027 4.91211C16.7797 4.63025 16.7428 4.44063 16.6914 4.29688L16.6348 4.16699C16.4807 3.86474 16.2466 3.61186 15.959 3.43555L15.833 3.36524C15.675 3.28473 15.4636 3.22797 15.0879 3.19727C14.7044 3.16593 14.211 3.16504 13.5 3.16504H10.667C9.9561 3.16504 9.46259 3.16595 9.0791 3.19727C8.79739 3.22028 8.6076 3.2572 8.46387 3.30859L8.33399 3.36524C8.03176 3.51923 7.77886 3.75343 7.60254 4.04102L7.53125 4.16699C7.4508 4.32498 7.39397 4.53655 7.36328 4.91211C7.33985 5.19893 7.33562 5.54719 7.33399 6.00195H9.33301C10.022 6.00195 10.5791 6.00131 11.0293 6.03809C11.4873 6.07551 11.8937 6.15471 12.2705 6.34668L12.4883 6.46875C12.984 6.7728 13.3878 7.20854 13.6533 7.72949L13.7197 7.87207C13.8642 8.20859 13.9292 8.56974 13.9619 8.9707C13.9987 9.42092 13.998 9.97799 13.998 10.667V12.665ZM18.165 9.33301C18.165 10.022 18.1657 10.5791 18.1289 11.0293C18.0961 11.4302 18.0311 11.7914 17.8867 12.1279L17.8203 12.2705C17.5549 12.7914 17.1509 13.2272 16.6553 13.5313L16.4365 13.6533C16.0599 13.8452 15.6541 13.9245 15.1963 13.9619C14.8593 13.9895 14.4624 13.9935 13.9951 13.9951C13.9935 14.4624 13.9895 14.8593 13.9619 15.1963C13.9292 15.597 13.864 15.9576 13.7197 16.2939L13.6533 16.4365C13.3878 16.9576 12.9841 17.3941 12.4883 17.6982L12.2705 17.8203C11.8937 18.0123 11.4873 18.0915 11.0293 18.1289C10.5791 18.1657 10.022 18.165 9.33301 18.165H6.5C5.81091 18.165 5.25395 18.1657 4.80371 18.1289C4.40306 18.0962 4.04235 18.031 3.70606 17.8867L3.56348 17.8203C3.04244 17.5548 2.60585 17.151 2.30176 16.6553L2.17969 16.4365C1.98788 16.0599 1.90851 15.6541 1.87109 15.1963C1.83431 14.746 1.83496 14.1891 1.83496 13.5V10.667C1.83496 9.978 1.83432 9.42091 1.87109 8.9707C1.90851 8.5127 1.98772 8.10625 2.17969 7.72949L2.30176 7.51172C2.60586 7.0159 3.04236 6.6122 3.56348 6.34668L3.70606 6.28027C4.04237 6.136 4.40303 6.07083 4.80371 6.03809C5.14051 6.01057 5.53708 6.00551 6.00391 6.00391C6.00551 5.53708 6.01057 5.14051 6.03809 4.80371C6.0755 4.34588 6.15483 3.94012 6.34668 3.56348L6.46875 3.34473C6.77282 2.84912 7.20856 2.44514 7.72949 2.17969L7.87207 2.11328C8.20855 1.96886 8.56979 1.90385 8.9707 1.87109C9.42091 1.83432 9.978 1.83496 10.667 1.83496H13.5C14.1891 1.83496 14.746 1.83431 15.1963 1.87109C15.6541 1.90851 16.0599 1.98788 16.4365 2.17969L16.6553 2.30176C17.151 2.60585 17.5548 3.04244 17.8203 3.56348L17.8867 3.70606C18.031 4.04235 18.0962 4.40306 18.1289 4.80371C18.1657 5.25395 18.165 5.81091 18.165 6.5V9.33301Z"></path></svg></button></span></div></div>
```
NEW:
```

```
Evidence: Leftover «Copy Table» button of ChatGPT.

OLD:
```
π.χ. τροχιά του Ερμή, καμπύλωση φωτός
```
NEW:
```
π.χ. τροχιά του Ερμή, εκτροπή του φωτός
```
Evidence: Term.

OLD:
```
Σήμερα, η επιστημονική κοινότητα αποδίδει <strong data-end="2706" data-start="2694">ξεκάθαρα</strong> την ανακάλυψη στον <strong data-end="2738" data-start="2726">Αϊνστάιν</strong>, καθώς εκείνος παρουσίασε <strong data-end="2792" data-start="2765">πρώτος και πλήρως σωστά</strong> τη θεωρία της Γενικής Σχετικότητας με όλα τα απαραίτητα φυσικά θεμέλια.
```
NEW:
```
Σήμερα οι περισσότεροι ιστορικοί αποδίδουν τη Γενική Σχετικότητα στον <strong>Αϊνστάιν</strong>, που παρουσίασε <strong>πρώτος ρητά</strong> τις σωστές εξισώσεις μαζί με τη φυσική τους σημασία. Στον Χίλμπερτ αναγνωρίζεται η κομψή παραγωγή τους από μια αρχή δράσης, τη σημερινή «δράση Αϊνστάιν–Χίλμπερτ». Για το κομμένο κομμάτι των δοκιμίων η συζήτηση δεν έκλεισε εντελώς.
```
Evidence: Corry–Renn–Stachel 1997 for Einstein, Winterberg 2003 against, others «worked independently»: https://en.wikipedia.org/w/index.php?title=General_relativity_priority_dispute&action=raw

OLD:
```
Ο Αϊνστάιν έγραψε αργότερα με σεβασμό για τον Χίλμπερτ, παρόλο που ένιωσε πίεση ή και απειλή από την ταχύτητά του. Ο Χίλμπερτ, από τη μεριά του, αναγνώρισε τη συνεισφορά του Αϊνστάιν, δηλώνοντας:
```
NEW:
```
Στις 20 Δεκεμβρίου 1915 ο Αϊνστάιν έγραψε στον Χίλμπερτ ότι υπήρξε ανάμεσά τους μια δυσαρέσκεια και ότι τον σκέφτεται ξανά «με αμείωτη φιλικότητα». Ο Χίλμπερτ, στο δημοσιευμένο άρθρο του, έγραψε ότι οι διαφορικές εξισώσεις της βαρύτητας που βρήκε συμφωνούν, όπως του φαίνεται, με
```
Evidence: «There has been a certain resentment between us … I again think of you with undiminished kindness», D. Kennefick, https://press.princeton.edu/node/4545 ; «The differential equations of gravitation that result are, as it seems to me, in agreement with the magnificent theory of general relativity established by Einstein», https://en.wikipedia.org/w/index.php?title=General_relativity_priority_dispute&action=raw

OLD:
```
«Ο Αϊνστάιν έκανε τη φυσική θεωρία, όχι εγώ.»
```
NEW:
```
«τη μεγαλειώδη θεωρία της γενικής σχετικότητας που θεμελίωσε ο Αϊνστάιν».
```
Evidence: The quotation in the post has no source; the printed words of Hilbert replace it, same source.

## 47 — Όστβαλντ και Αϊνστάιν: Από την αναπάντητη επιστολή του 1901 στις προτάσεις για Νόμπελ
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhvp4lHXEYRwAfnVa4kvsv2ZWS6Z02trACIvYomWlebp58nwWOZj60JnmrVQdZdtDEcCespOFdNcZfOw9EpSIC-vixS-PlbdV66LEfOuTsRYdeGTS7rbfTE8OK9HlRb-Ak5YYZ8hi8GYxoFeqqSnFf-uq-_41ZkFlZhrPO8JDP62FhUpJYCA23myLBuV-w/s1024/unnamed%20(1).jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" alt="Ο νεαρός Άλμπερτ Αϊνστάιν γράφει επιστολές ζητώντας δουλειά, ενώ στο βάθος ο Βίλχελμ Όστβαλντ αγνοεί την επιστολή του — μια ιστορική στιγμή πριν την αναγνώριση." border="0" data-original-height="1024" data-original-width="1024" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhvp4lHXEYRwAfnVa4kvsv2ZWS6Z02trACIvYomWlebp58nwWOZj60JnmrVQdZdtDEcCespOFdNcZfOw9EpSIC-vixS-PlbdV66LEfOuTsRYdeGTS7rbfTE8OK9HlRb-Ak5YYZ8hi8GYxoFeqqSnFf-uq-_41ZkFlZhrPO8JDP62FhUpJYCA23myLBuV-w/s1600/unnamed%20(1).jpg" /></a></div>
```
NEW:
```

```
Evidence: AI-made scene with invented portraits of Einstein and Ostwald (rule j3).

OLD:
```
αναζητούσε απεγνωσμένα μια θέση εργασίας.
```
NEW:
```
αναζητούσε μια θέση εργασίας.
```
Evidence: Wording.

OLD:
```
ζητώντας του απλώς να του επιτρέψει να εργαστεί κοντά του.
```
NEW:
```
στέλνοντάς του την πρώτη δημοσιευμένη εργασία του, που ανέφερε τον Όστβαλντ, και στις 3 Απριλίου 1901 του ξαναέγραψε.
```
Evidence: «Offprints were sent to several prominent physicists, notably Wilhelm Ostwald (who is cited in the paper), as part of Einstein's unsuccessful attempt during that spring to find a position as Assistent»; «a second note by Einstein», https://www.einstein.caltech.edu/news/interview-with-epp-director-airs-on-c-span-march-2-3-2019 ; the letter of 3 April 1901: https://einsteinpapers.press.princeton.edu/vol1-trans/184

OLD:
```
«Παρακαλώ συγχωρήστε έναν πατέρα που απευθύνεται σε εσάς με όλο το θάρρος, αξιότιμε κύριε Καθηγητά, μόνο για το καλό του γιου του.<br data-end="1161" data-start="1158" />
Ο γιος μου, Άλμπερτ Αϊνστάιν, είναι απόφοιτος του Πολυτεχνείου της Ζυρίχης και έχει αφιερωθεί με πάθος στη Φυσική.<br data-end="1280" data-start="1277" />
Δυστυχώς, δεν έχει κατορθώσει ακόμη να βρει κάποια θέση και αντιμετωπίζει οικονομικές δυσκολίες.<br data-end="1381" data-start="1378" />
Θα σας ήμουν βαθιά υπόχρεος αν μπορούσατε να του δώσετε μια ευκαιρία να αποδείξει την αξία του.»
```
NEW:
```
Τον Απρίλιο του 1901 ο Χέρμαν Αϊνστάιν ζήτησε συγγνώμη που ως πατέρας τολμά να απευθυνθεί στον καθηγητή για χάρη του γιου του. Έγραψε ότι ο Άλμπερτ είναι 22 ετών, σπούδασε τέσσερα χρόνια στο Πολυτεχνείο της Ζυρίχης και πέρασε τις διπλωματικές εξετάσεις στα μαθηματικά και στη φυσική. Τώρα είναι βαθιά δυστυχισμένος που δεν έχει θέση. Ζητούσε λίγα λόγια ενθάρρυνσης και, αν ήταν δυνατόν, μια θέση βοηθού.
```
Evidence: The «quotation» was invented (e.g. «να αποδείξει την αξία του»). Replaced by a summary of the real letter: Collected Papers of Albert Einstein, vol. 1, doc. 99, https://einsteinpapers.press.princeton.edu/vol1-trans/187 (WebSearch excerpt: 22 years old, four years at the Zurich Polytechnikum, diploma examinations in mathematics and physics, profoundly unhappy with his present lack of position); «an appeal that he send words of encouragement or even a job offer», https://www.einstein.caltech.edu/news/interview-with-epp-director-airs-on-c-span-march-2-3-2019

OLD:
```
Και το πιο συγκινητικό είναι ότι <strong data-end="1590" data-start="1562">ο Άλμπερτ δεν έμαθε ποτέ</strong> πως ο πατέρας του είχε γράψει αυτό το γράμμα. Το γεγονός αποκαλύφθηκε <strong data-end="1686" data-start="1661">πολλά χρόνια αργότερα</strong>, μέσα από τα προσωπικά αρχεία του Όστβαλντ.
```
NEW:
```
Στο τέλος ο πατέρας σημείωνε ότι <strong>ο Άλμπερτ δεν ήξερε τίποτα</strong> για αυτό το ασυνήθιστο διάβημα.
```
Evidence: «notes that his son knows nothing about this unusual step», same letter. That Albert never learned of it, and how it was found, is not documented.

OLD:
```
Ο Όστβαλντ, που κάποτε είχε αγνοήσει τις εκκλήσεις του, <strong data-end="2088" data-start="2056">αναγνώρισε τη μεγαλοφυΐα του</strong> και έγινε <strong data-end="2141" data-start="2099">ένας από τους πρώτους υποστηρικτές του</strong>.
```
NEW:
```
Ο Όστβαλντ, που κάποτε είχε αφήσει αναπάντητες τις επιστολές, έγινε ο <strong>πρώτος που τον πρότεινε για Νόμπελ</strong>.
```
Evidence: 1910: only one nomination of Einstein, by Ostwald, https://www.nobelprize.org/prizes/physics/1921/einstein/nominations

OLD:
```
(το 1913 και το 1914)
```
NEW:
```
(για το 1912 και το 1913)
```
Evidence: «Physics 1910, nominee: Albert Einstein; Physics 1912, nominee: Albert Einstein; Physics 1913, nominee: Albert Einstein; Physics 1914, nominee: Ernst Mach», https://www.nobelprize.org/prizes/chemistry/1909/ostwald/nominations/

OLD:
```
θεωρούσε τις θεωρίες του Αϊνστάιν «πολύ θεωρητικές» και χωρίς επαρκή πειραματική επιβεβαίωση.
```
NEW:
```
θεωρούσε ότι η σχετικότητα δεν είχε ακόμη επαρκή πειραματική επιβεβαίωση.
```
Evidence: «it was argued that the evidences were not compelling enough to merit a prize for the theory», https://arxiv.org/pdf/2112.13519 ; the quoted words have no source.

OLD:
```
Μόνο το <strong data-end="2440" data-start="2432">1921</strong> ο Αϊνστάιν τιμήθηκε τελικά με το Νόμπελ, όχι για τη σχετικότητα, αλλά για την <strong data-end="2560" data-start="2519">εξήγηση του φωτοηλεκτρικού φαινομένου</strong> — το ίδιο έργο που είχε προτείνει ο Όστβαλντ.
```
NEW:
```
Τελικά ο Αϊνστάιν πήρε το Νόμπελ του <strong>1921</strong>, που του απονεμήθηκε το 1922. Η αιτιολογία δεν ήταν η σχετικότητα, για την οποία τον είχε προτείνει ο Όστβαλντ, αλλά κυρίως ο <strong>νόμος του φωτοηλεκτρικού φαινομένου</strong>.
```
Evidence: Ostwald's nominations were for relativity: «All these nominations were for his theory of Special Relativity», https://arxiv.org/pdf/2112.13519 ; prize citation «especially for his discovery of the law of the photoelectric effect», https://www.nobelprize.org/prizes/physics/1921/summary/

OLD:
```
έγινε αργότερα <strong data-end="2935" data-start="2901">ο πρώτος που είδε τη λάμψη του</strong>.
```
NEW:
```
έγινε αργότερα <strong>ο πρώτος που τον πρότεινε για Νόμπελ</strong>.
```
Evidence: Not the first to see his worth (Planck supported him from 1905); the nomination is documented.

OLD:
```
Και ο πατέρας που έγραψε με δάκρυα για τον γιο του, δεν έζησε ποτέ για να δει τον Άλμπερτ να γίνεται <strong data-end="3091" data-start="3040">το πιο διάσημο όνομα στην ιστορία της επιστήμης</strong>.
```
NEW:
```
Και ο πατέρας που έγραψε για τον γιο του πέθανε το 1902 και δεν πρόλαβε να δει την αναγνώρισή του.
```
Evidence: Hermann Einstein d. 10 October 1902, https://en.wikipedia.org/wiki/Hermann_Einstein ; «with tears» is invented.

OLD:
```
Μερικά χρόνια αργότερα, το
```
NEW:
```
Τέσσερα χρόνια αργότερα, το
```
Evidence: 1901 → 1905.

OLD:
```
στατιστική φυσική — τις ίδιες εργασίες που θα άλλαζαν για πάντα την επιστήμη.
```
NEW:
```
στατιστική φυσική.
```
Evidence: Repetition and hype.

## 48 — Ο κανόνας του 80%: Γιατί να μένει κενό το 20% του προγράμματος της ημέρας;
OLD:
```
Ανακάλυψε τον <strong data-end="266" data-start="248">κανόνα του 80%</strong> και πώς προσωπικότητες όπως ο <strong data-end="312" data-start="297">Ζάκερμπεργκ</strong>, ο <strong data-end="328" data-start="316">Αϊνστάιν</strong> και ο <strong data-end="345" data-start="335">Τζομπς</strong> τον εφάρμοσαν για να ενισχύσουν τη <strong data-end="400" data-start="381">δημιουργικότητα</strong>, την <strong data-end="424" data-start="406">παραγωγικότητα</strong> και την <strong data-end="447" data-start="433">καινοτομία</strong>.</i>
```
NEW:
```
Τι είναι ο <strong>κανόνας του 80%</strong>, ποιος τον διατύπωσε και τι έχει πει ο <strong>Μαρκ Ζάκερμπεργκ</strong> για τον χρόνο που αφήνει κενό στο πρόγραμμά του.</i>
```
Evidence: Einstein and Jobs did not «apply» a rule formulated by a Google productivity adviser; https://www.storyboard18.com/digital/mark-zuckerberg-embraces-the-80-rule-to-combat-burnout-80108.htm

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><i><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEijKcH7CZRu_2iMoBwy4-Nn-jwr_Xr655JbJn-1uG_2FKKn0UE2WdlKr0HRupLgdTgM2Cq2Icma2_oPiDSBqk5Mbd6h1c8XGtXuaqLNDCxzEx_c-wOYFdLoULOhGgqf1yqQdLw6rLT5xNH565sVYrF03DLcPRnCe5cVcpkUtRCRVBL-RboL-CqeN3dygfg/s1536/BCO.535c3976-a775-4d28-943e-82592dcc900d.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" data-original-height="1024" data-original-width="1536" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEijKcH7CZRu_2iMoBwy4-Nn-jwr_Xr655JbJn-1uG_2FKKn0UE2WdlKr0HRupLgdTgM2Cq2Icma2_oPiDSBqk5Mbd6h1c8XGtXuaqLNDCxzEx_c-wOYFdLoULOhGgqf1yqQdLw6rLT5xNH565sVYrF03DLcPRnCe5cVcpkUtRCRVBL-RboL-CqeN3dygfg/s1600/BCO.535c3976-a775-4d28-943e-82592dcc900d.png" alt="Ο κανόνας του 80%: Πώς ο Μαρκ Ζάκερμπεργκ ακολούθησε τα βήματα του Άλμπερτ Αϊνστάιν και του Στιβ Τζομπς"/></a></i></div>
```
NEW:
```

```
Evidence: AI-made portraits of real persons, one of them living (rule j3).

OLD:
```
Πώς κατάφεραν ο <strong data-end="510" data-start="490">Μαρκ Ζάκερμπεργκ</strong>, ο <strong data-end="534" data-start="514">Άλμπερτ Αϊνστάιν</strong> και ο <strong data-end="556" data-start="541">Στιβ Τζομπς</strong> να γίνουν κορυφαίες προσωπικότητες στον τομέα τους;
```
NEW:
```
Πόσο γεμάτο πρέπει να είναι το πρόγραμμα της ημέρας;
```
Evidence: The premise (their success is due to the rule) has no source.

OLD:
```
Ένα από τα κοινά τους μυστικά είναι ο
```
NEW:
```
Μια απάντηση δίνει ο
```
Evidence: Same.

OLD:
```
που ενισχύει τη <strong data-end="743" data-start="724">δημιουργικότητα</strong> και οδηγεί σε <strong data-end="781" data-start="758">πρωτοποριακές ιδέες</strong>.<span>
```
NEW:
```
που προτείνει να μένει ένα μέρος του προγράμματος <strong>κενό</strong>.<span>
```
Evidence: Claimed effect removed.

OLD:
```
υποστηρίζει ότι πρέπει να αφιερώνουμε <strong data-end="903" data-start="888">μόνο το 80%</strong> του χρόνου και της ενέργειάς μας σε <strong data-end="964" data-start="940">καθημερινές εργασίες</strong> και να κρατάμε το <strong data-end="999" data-start="983">υπόλοιπο 20%</strong> για:
```
NEW:
```
της Laura Mae Martin, συμβούλου παραγωγικότητας της Google, λέει να προγραμματίζουμε <strong>περίπου το 80%</strong> του χρόνου εργασίας μας και να αφήνουμε <strong>το υπόλοιπο 20%</strong> ελεύθερο για επείγοντα και για πράγματα όπως:
```
Evidence: «suggests leaving about 20% of one's work hours open. This buffer, according to Google productivity expert Laura Mae Martin, allows employees to adapt to urgent matters and pursue creative side projects», https://www.storyboard18.com/digital/mark-zuckerberg-embraces-the-80-rule-to-combat-burnout-80108.htm

OLD:
```
Πώς το εφάρμοσαν οι μεγάλοι
```
NEW:
```
Τι ξέρουμε για τρία γνωστά πρόσωπα
```
Evidence: As above.

OLD:
```
Ο ιδρυτής του Facebook εφαρμόζει τον κανόνα του 80% διατηρώντας <strong data-end="1429" data-start="1407">20% του χρόνου του</strong> αποκλειστικά για <strong data-end="1463" data-start="1447">νέα projects</strong> και <strong data-end="1488" data-start="1468">καινοτόμες ιδέες</strong>. Έτσι δημιουργήθηκαν προϊόντα όπως το <strong data-end="1540" data-start="1527"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Facebook+Messenger&amp;bbid=7136655045781905113&amp;bpid=936207497150597658" target="_blank">Messenger</a></strong>, το <strong data-end="1555" data-start="1545"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Meta+Oculus&amp;bbid=7136655045781905113&amp;bpid=936207497150597658" target="_blank">Oculus</a></strong> και το <strong data-end="1574" data-start="1563"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Meta+AI&amp;bbid=7136655045781905113&amp;bpid=936207497150597658" target="_blank">Meta AI</a></strong>.
```
NEW:
```
Τον Μάιο του 2025, σε συζήτηση με τον John Collison της Stripe, είπε ότι αφήνει ελεύθερο ένα σημαντικό μέρος του χρόνου του και αποφεύγει τις τακτικές προγραμματισμένες συναντήσεις ένας προς έναν. Έτσι μπορεί κάθε μέρα να ασχοληθεί με ό,τι κρίνει πιο σημαντικό. Δεν ανέφερε ποσοστό· τη σύνδεση με τον κανόνα του 80% την έκαναν δημοσιογράφοι.
```
Evidence: «2025年5月、Stripeの共同創業者ジョン・コリソン氏との対談», «かなりの時間をオープンにする», https://www.lifehacker.jp/article/2509-mark-zuckerberg-is-the-latest-super-achiever-to-say-he-swears-by-the-80-rule/ (translation of Fast Company). That Messenger, Oculus (bought in 2014) and Meta AI came from a 20% is unsupported.

OLD:
```
Ο Αϊνστάιν πίστευε στη <strong data-end="1657" data-start="1631">δύναμη της περιέργειας</strong> και αφιέρωνε <strong data-end="1690" data-start="1671">σημαντικό χρόνο</strong> σε <strong data-end="1706" data-start="1694">στοχασμό</strong> και <strong data-end="1727" data-start="1711">πειραματισμό</strong>. Ο ίδιος έλεγε:</p><blockquote data-end="1903" data-start="1746">
<p data-end="1903" data-start="1748"></p><div style="text-align: justify;">«Η δημιουργικότητα είναι η νοημοσύνη που διασκεδάζει.»</div><div style="text-align: justify;">Η θεωρία της <strong data-end="1834" data-start="1818">Σχετικότητας</strong> δεν θα υπήρχε χωρίς την ελευθερία να <strong data-end="1902" data-start="1872">σκεφτεί έξω από τα πλαίσια</strong>.</div><p></p>
</blockquote>
```
NEW:
```
Αναφέρεται συχνά ως παράδειγμα ανθρώπου που άφηνε χρόνο για σκέψη, αλλά κανόνας με ποσοστά δεν υπάρχει στα κείμενά του. Ούτε η φράση «Η δημιουργικότητα είναι η νοημοσύνη που διασκεδάζει», που του αποδίδεται στο διαδίκτυο, είναι δική του: προέρχεται από παρόμοια φράση του συγγραφέα George Scialabba, του 1984.</p>
```
Evidence: Quote Investigator: no substantive evidence for Einstein; George Scialabba, «Mindplay», Harvard Magazine, March 1984, https://quoteinvestigator.com/2017/03/02/fun/

OLD:
```
Ο Τζομπς θεωρούσε απαραίτητο να <strong data-end="2008" data-start="1971">αφήνει χώρο για δημιουργική σκέψη</strong>. Οργάνωνε «χώρους ηρεμίας» όπου το μυαλό μπορούσε να <strong data-end="2079" data-start="2062">απελευθερωθεί</strong> από καθημερινές πιέσεις, οδηγώντας σε επαναστατικά προϊόντα όπως το <strong data-end="2158" data-start="2148"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=iPhone&amp;bbid=7136655045781905113&amp;bpid=936207497150597658" target="_blank">iPhone</a></strong> και το <strong data-end="2174" data-start="2166"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=iPad&amp;bbid=7136655045781905113&amp;bpid=936207497150597658" target="_blank">iPad</a></strong>.
```
NEW:
```
Άρθρα για την παραγωγικότητα γράφουν ότι και ο Τζομπς άφηνε σκόπιμα ελεύθερο χρόνο για σκέψη. Και εδώ, όμως, δεν γίνεται λόγος για συγκεκριμένο ποσοστό.
```
Evidence: «Steve Jobs liked to purposefully keep chunks of time open to think things through», https://www.gobankingrates.com/money/wealth/80-percent-rule-billionaires-follow-how-it-can-help-build-wealth/ ; «quiet rooms» leading to iPhone and iPad: no source.

OLD:
```
αφήνοντας τουλάχιστον <strong data-end="2319" data-start="2294">μία μέρα την εβδομάδα</strong> για στοχασμό.
```
NEW:
```
αφήνοντας περίπου <strong>το ένα πέμπτο</strong> ελεύθερο: σε πέντε εργάσιμες ημέρες, όσο μία ημέρα.
```
Evidence: 20% = 1/5; one of five working days.

## TITLE 25: Βαρυτικό δυναμικό της Γης: Από τον νόμο του Νεύτωνα στην εξίσωση Laplace
## TITLE 26: Τι είναι η βαρύτητα: Νεύτωνας, Cavendish, Αϊνστάιν και τα ανοιχτά ερωτήματα
## TITLE 27: Πείραμα Cavendish (1798): Πώς ο ζυγός στρέψης έδωσε τη μάζα της Γης
## TITLE 28: Έκλειψη του 1919: Η εκτροπή του φωτός 1,75″ και η Γενική Σχετικότητα
## TITLE 29: Θεωρία των στροβίλων του Ντεκάρτ (1644): Γιατί κινούνται οι πλανήτες χωρίς έλξη
## TITLE 30: Φρίντμαν και Αϊνστάιν (1922–1923): Πώς προέκυψε το σύμπαν που διαστέλλεται
## TITLE 31: Φαινόμενο Doppler και ερυθρή μετατόπιση: Πώς ξέρουμε ότι το Σύμπαν διαστέλλεται
## TITLE 32: Υπάρχει κέντρο του Σύμπαντος; Η διαστολή και η αναλογία του μπαλονιού
## TITLE 33: Σε τι διαστέλλεται το Σύμπαν; Η επιφάνεια του μπαλονιού ως παράδειγμα
## TITLE 34: Αν το Σύμπαν διαστέλλεται, μέσα σε τι διαστέλλεται;
## TITLE 35: Ορίζοντας γεγονότων και τοπολογία: Ανοικτό ή κλειστό σύνολο η μαύρη τρύπα;
## TITLE 36: Μετρική Schwarzschild: Ο τύπος, οι όροι της και η ακτίνα 2GM/c²
## TITLE 37: Μέσα σε μια μαύρη τρύπα: Πόσος χρόνος μένει από τον ορίζοντα ως το κέντρο;
## TITLE 38: Ο χρόνος στη Σχετικότητα: Γιατί ένα ρολόι κοντά σε μαύρη τρύπα χτυπά πιο αργά
## TITLE 39: Τρισδιάστατος χρόνος και σύμπαν έξι διαστάσεων: Η πρόταση του Kletetschka (2025)
## TITLE 40: GPS και Σχετικότητα: Γιατί τα ρολόγια των δορυφόρων χρειάζονται διόρθωση
## TITLE 41: Αϊνστάιν, Λόρεντζ και Πουανκαρέ: Ποιος θεμελίωσε την Ειδική Σχετικότητα;
## TITLE 42: Ειδική και Γενική Σχετικότητα: Ποιες είναι οι διαφορές τους;
## TITLE 43: Χέρμαν Μινκόφσκι: Ο μαθηματικός που ένωσε χώρο και χρόνο στον χωροχρόνο
## TITLE 44: Καρλ Σβάρτσιλντ: Η πρώτη ακριβής λύση των εξισώσεων του Αϊνστάιν (1915)
## TITLE 45: Το έκτο πρόβλημα του Χίλμπερτ: Μπορεί η φυσική να αποκτήσει αξιώματα;
## TITLE 46: Αϊνστάιν και Χίλμπερτ, Νοέμβριος 1915: Ποιος βρήκε πρώτος τις εξισώσεις πεδίου;
## TITLE 47: Όστβαλντ και Αϊνστάιν: Από την αναπάντητη επιστολή του 1901 στις προτάσεις για Νόμπελ
## TITLE 48: Ο κανόνας του 80%: Γιατί να μένει κενό το 20% του προγράμματος της ημέρας;

## IMG 27: AI portrait in a gilded frame, not Cavendish. Removed by an edit; an inline SVG plan of the torsion balance takes its place.
## IMG 31: AI «portrait» with a wrong formula (v + v_s in the denominator instead of v ∓ v_s). Removed; an inline SVG of shifted hydrogen lines takes its place.
## IMG 32: the first picture shows an explosion from a centre and contradicts the text. Removed; the balloon photo stays.
## IMG 38: broken GIF (404 at every size). Removed with the section that described it; replaced by the exact curve √(1 − r_s/r).
## IMG 41: AI portrait of Einstein removed; five real pictures stay.
## IMG 47: AI scene with Einstein and Ostwald removed; no other picture in the post.
## IMG 48: AI portraits of Zuckerberg, Einstein, Jobs removed; no other picture in the post.

## UNVERIFIED
- 47: the wording of Hermann Einstein's letter was read only through search excerpts (Collected Papers, vol. 1, doc. 99); the Princeton page now redirects to a sales page. For this reason the post gives a summary, not a quotation.
- 44: the eye injury at the 1905 eclipse and the number 112 were removed: two searches, MacTutor, Hertzsprung 1917 and Wikipedia give nothing for them.
- 45: the author of «the great and noble calling of those who wish to discern the mind of God» was not found; the sentence stays without quotation marks.
- 30, 43, 45: the photographs are taken to show Friedmann, Minkowski and Hilbert; no independent check of the pictures was made.

## NOTES
- 28 and 33 are deleted as duplicates, so they have no edits; titles and descriptions are given only in case the decision changes. The first picture of 28 is an AI newspaper page; the real Times clipping is the second one.
- 25: in the picture «∇²V = 0 (r > 0)» holds for a point mass; for the real Earth it holds only outside it, as the text says. The picture stays.
- 34: the NASA/WMAP picture gives 13.77 billion years; Planck gives about 13.8. The picture stays.
- 35: the picture is decorative (an AI astronaut in a tunnel); no error in it.
- 31: the Portify box at the end is left as it is, as in earlier batches.
- 36, 39: both language buttons were clicked in Chromium: each shows only its own text and Greek is shown first.
- 46: the long OLD block is the leftover «Copy Table» button with its SVG path.
- ar7#88 (5635480212916612988, GPS and differential geometry) also treats GPS; its subject is different, but its sentence that satellite distances are «curved because of the geometry of the Earth» is wrong. It belongs to batch ar7.

## DESC
- 25: Το βαρυτικό δυναμικό V = −GM/r, η σχέση του με το πεδίο g, η εξίσωση Laplace και το πώς προκύπτει το mgh κοντά στην επιφάνεια της Γης.
- 26: Σύντομη διαδρομή από τον νόμο του Νεύτωνα και το πείραμα του Cavendish ως την καμπύλωση του χωροχρόνου, τη σκοτεινή ύλη και τα βαρυτικά κύματα.
- 27: Πώς ο Henry Cavendish μέτρησε το 1798 την έλξη ανάμεσα σε μολύβδινες σφαίρες και πώς από αυτήν βγαίνει η μάζα της Γης, περίπου 6 × 10²⁴ kg.
- 28: Οι παρατηρήσεις της έκλειψης της 29ης Μαΐου 1919 και η υποδοχή τους από τους Times ως ανατροπή των νευτώνειων ιδεών.
- 29: Στα Principia Philosophiae του 1644 ο Ντεκάρτ εξηγεί τις κινήσεις των πλανητών με στροβίλους ύλης που τους παρασύρουν γύρω από τον Ήλιο.
- 30: Ο Αλεξάντερ Φρίντμαν βρήκε το 1922 λύσεις για σύμπαν που μεταβάλλεται με τον χρόνο· ο Αϊνστάιν τις απέρριψε και το 1923 παραδέχτηκε το λάθος του.
- 31: Πώς αλλάζει η συχνότητα του φωτός όταν μια πηγή πλησιάζει ή απομακρύνεται και πώς η ερυθρή μετατόπιση των γαλαξιών έδειξε τη διαστολή του Σύμπαντος.
- 32: Γιατί η διαστολή του Σύμπαντος δεν έχει κεντρικό σημείο και τι δείχνουν οι κουκκίδες πάνω σε ένα μπαλόνι που φουσκώνει.
- 33: Γιατί το Σύμπαν δεν μεγαλώνει μέσα σε άδειο χώρο και τι σημαίνει ότι διαστέλλεται ο ίδιος ο χώρος.
- 34: Τι σημαίνει ότι διαστέλλεται ο ίδιος ο χώρος, γιατί δεν χρειάζεται εξωτερικό περιβάλλον και πού βοηθούν ή μπερδεύουν το μπαλόνι και η σφαίρα.
- 35: Ο ορίζοντας γεγονότων ως σύνορο δύο συνόλων: γιατί το εξωτερικό μιας μαύρης τρύπας είναι ανοικτό σύνολο και πού ανήκει ο ορίζοντας.
- 36: Η μετρική Schwarzschild με τους όρους της, στα ελληνικά και στα αγγλικά: βαρυτική διαστολή του χρόνου, ακτίνα Schwarzschild και ορίζοντας γεγονότων.
- 37: Γιατί μέσα στον ορίζοντα το κέντρο βρίσκεται στο μέλλον, πόσο διαρκεί το πολύ η πτώση (πGM/c³) και τι αλλάζει αν ανάψουν οι κινητήρες.
- 38: Ιδιοχρόνος, κώνοι φωτός και ο ρυθμός ενός ακίνητου ρολογιού κοντά σε μαύρη τρύπα, με τον τύπο και την καμπύλη του.
- 39: Η πρόταση του Gunther Kletetschka για τρεις διαστάσεις χρόνου και σύμπαν έξι διαστάσεων, στα ελληνικά και στα αγγλικά, και γιατί δεν είναι αποδεκτή θεωρία.
- 40: Τα ρολόγια των δορυφόρων GPS κερδίζουν περίπου 38 μικροδευτερόλεπτα την ημέρα: πώς προκύπτει ο αριθμός και τι σφάλμα θα προκαλούσε.
- 41: Τι οφείλει η Ειδική Σχετικότητα στον Μάξγουελ, στον Λόρεντζ και στον Πουανκαρέ, ποιο ήταν το βήμα του Αϊνστάιν και τι είπε ο ίδιος ο Λόρεντζ.
- 42: Σύγκριση της Ειδικής (1905) με τη Γενική Σχετικότητα (1915): αρχές, συνέπειες, μαθηματικά εργαλεία και εφαρμογές, με συνοπτικό πίνακα.
- 43: Η ζωή του Χέρμαν Μινκόφσκι και η ομιλία του 1908, όπου ο χώρος και ο χρόνος ενώνονται σε έναν τετραδιάστατο χωροχρόνο.
- 44: Η ζωή του Καρλ Σβάρτσιλντ, η λύση που έστειλε στον Αϊνστάιν τον Δεκέμβριο του 1915 από το ρωσικό μέτωπο και η ακτίνα που φέρει το όνομά του.
- 45: Τι ζήτησε ο Χίλμπερτ το 1900 για την αξιωματική θεμελίωση της φυσικής, τι έχει γίνει από τότε και γιατί το πρόβλημα μένει ανοιχτό.
- 46: Το χρονολόγιο του Νοεμβρίου 1915, τα τυπογραφικά δοκίμια του Χίλμπερτ και το πώς μοιράζουν σήμερα οι ιστορικοί τα εύσημα.
- 47: Ο Όστβαλντ δεν απάντησε το 1901 στον άνεργο Αϊνστάιν ούτε στον πατέρα του, όμως τον πρότεινε τρεις φορές για το Νόμπελ Φυσικής.
- 48: Ο κανόνας του 80% της Laura Mae Martin, όσα έχει πει ο Ζάκερμπεργκ για τον ελεύθερο χρόνο του και απλές ιδέες για το πρόγραμμα της ημέρας.
