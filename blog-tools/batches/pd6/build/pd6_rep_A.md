# pd6 group A: posts 0–15 (#11 already deleted)

## 2 — 1 € = 10 cents
OLD:
```
Που βρίσκεται το λάθος;</div>
```
NEW:
```
Πού βρίσκεται το λάθος;</div><div style="text-align: left;"><details><summary>Απάντηση</summary>Στο βήμα με τις ρίζες. Βγάλαμε ρίζα από τους αριθμούς, αλλά όχι από τις μονάδες. Η σωστή σχέση είναι $\frac{1}{10}\sqrt{€}=\sqrt{\text{cent}}$, και αν την υψώσουμε στο τετράγωνο ξαναβρίσκουμε το σωστό $\frac{1}{100}$€ = 1 cent. Το ίδιο λάθος φαίνεται και στα μήκη: 1 m² = 10000 cm² δίνει 1 m = 100 cm, γιατί εκεί η ρίζα εφαρμόζεται και στη μονάδα.</details></div>
```
Evidence: Missing resolution. (1/10)²=1/100, so √(€/100)=√€/10 and √(1 cent)=√cent; the post replaces √€ by € and √cent by cent. Same diagnosis (units under squares/roots) as pd2#0. Also accent «Πού».


## 3 — Αχιλλέας και όρια
OLD:
```
που έζησε στην Αθήνα κατά την εποχή του Περικλή και του Καλλία.
```
NEW:
```
που γεννήθηκε γύρω στο 490 π.Χ. στην Ελέα της Κάτω Ιταλίας και, κατά τον Πλάτωνα, επισκέφθηκε την Αθήνα.
```
Evidence: SEP https://plato.stanford.edu/entries/zeno-elea/ : «Zeno was born about 490 B.C.E. He would appear to have been active in Magna Graecia»; «Diogenes also says that Zeno so loved his native Elea that he had no interest in immigrating to Athens»; only a visit to Athens is reported (Plato, Parmenides).

OLD:
```
ο μυθικός ήρωας θα προχωρά κατά μόνο 1 εκατοστό του εκατοστού!
```
NEW:
```
ο μυθικός ήρωας θα προχωρά κατά περίπου 1 χιλιοστό του μέτρου!
```
Evidence: Computed: 1/1024 m = 0.9765625 mm; one hundredth of a centimetre would be 0.1 mm (10 times less).

OLD:
```
αν ακολουθήσουμε την κλασική θεωρία των Μαθηματικών, η απόσταση του Αχιλλέα από τη χελώνα θα μειώνεται συνέχεια, αλλά ποτέ δε θα φτάσει στο μηδέν, μια που
```
NEW:
```
σε κάθε γύρο η απόσταση του Αχιλλέα από τη χελώνα μειώνεται στο μισό, αλλά κανένας γύρος δεν τη μηδενίζει, μια που
```
Evidence: The post said that by classical mathematics Achilles never arrives. True only of each finite round: distance after round n is 1/2^n > 0.

OLD:
```
Αυτή ακριβώς είναι και η φυσική σημασία του ορίου μιας συνάρτησης στα Μαθηματικά: η τιμή της συνάρτησης μπορεί να πλησιάζει την οριακή τιμή, δηλαδή το μηδέν, αν κοιτάξουμε την απόσταση που διανύει σε κάθε βήμα ο ήρωάς μας, αλλά δε θα γίνει ποτέ πραγματικά ίση με αυτό.
```
NEW:
```
Εδώ φαίνεται τι σημαίνει όριο: η απόσταση που διανύει σε κάθε βήμα ο ήρωάς μας πλησιάζει όσο θέλουμε το μηδέν, χωρίς κάποιος όρος της να γίνει ίσος με μηδέν.</div><div style="text-align: justify;">Αυτό όμως δεν σημαίνει ότι ο Αχιλλέας δεν φτάνει τη χελώνα. Αν τρέχουν χωρίς διακοπές, ο Αχιλλέας με 2 m/s και η χελώνα με 1 m/s, οι γύροι διαρκούν $\frac12,\frac14,\frac18,\ldots$ του δευτερολέπτου. Οι άπειροι γύροι χωρούν σε 1 δευτερόλεπτο, και τότε βρίσκονται και οι δύο στα 2 μέτρα. Αμέσως μετά ο Αχιλλέας προσπερνά.
```
Evidence: A limit may well be attained (constant sequence), so «δε θα γίνει ποτέ ίση» is not the meaning of a limit. Computed: Σ 1/2^n (n≥1)=1 s; positions at t=1: 2·1=2 and 1+1·1=2. SEP Zeno’s Paradoxes describes the same standard answer.

OLD:
```
αφού θα γίνει στρογγυλοποίηση στο πλησιέστερο δεκαδικό ψηφίο που «χωράει» στην ακρίβεια των υπολογισμών μας.
```
NEW:
```
αφού θα γίνει στρογγυλοποίηση στον πλησιέστερο αριθμό που «χωράει» στην ακρίβεια των υπολογισμών μας. Σε αριθμητική διπλής ακρίβειας αυτό συμβαίνει στον 54ο γύρο.
```
Evidence: Computed in IEEE double: Achilles’ and the tortoise’s partial sums first become equal (both 2.0) at round 54. Computers round in binary, not at a decimal digit.


## 4 — Newcomb
OLD:
```
ήταν ένας φυσικός με ακαδημαϊκή έδρα στο Πανεπιστήμιο της Καλιφόρνια.
```
NEW:
```
ήταν θεωρητικός φυσικός στο Εργαστήριο Livermore του Πανεπιστημίου της Καλιφόρνια και σκέφτηκε το πρόβλημα το 1960.
```
Evidence: Wikipedia raw «William Newcomb»: «American theoretical physicist and professor at the University of California's Lawrence Livermore Laboratory … creator of Newcomb's paradox, devised in 1960».

OLD:
```
το1969.
```
NEW:
```
το 1969.
```
Evidence: Missing space. Year: SEP https://plato.stanford.edu/entries/decision-causal/ «Robert Nozick (1969) presented a dilemma for decision theory».

OLD:
```
προβλέπει την επιλογή σας  ή να επιλέξετε είτε μόνο το κουτί Β ή και τα δύο κουτιά.
```
NEW:
```
προβλέπει αν θα επιλέξετε μόνο το κουτί Β ή και τα δύο κουτιά.
```
Evidence: Broken syntax.

OLD:
```
είτε 0 ευρώ είτε 1,000,000 ευρώ.
```
NEW:
```
είτε 0 ευρώ είτε 1.000.000 ευρώ.
```
Evidence: Greek thousands separator (the comma is the decimal mark).

OLD:
```
απαντήσεις στo παραπάνω
```
NEW:
```
απαντήσεις στο παραπάνω
```
Evidence: Latin o inside a Greek word.

OLD:
```
Οι περισσότεροι φιλόσοφοι συμφωνούν  ότι η διαισθητικά λογική και αυθόρμητη απόφαση θα ήταν η επιλογή και των δύο κουτιών. Είναι σωστή;
```
NEW:
```
Οι φιλόσοφοι δεν συμφωνούν μεταξύ τους. Στην έρευνα PhilPapers του 2020 το 39% όσων απάντησαν προτίμησε και τα δύο κουτιά και το 31% μόνο το ένα.
```
Evidence: No majority: survey2020.philpeople.org/survey/results/all (read through WebSearch, the page is behind a bot check): «One box 31.19%, two boxes 39.03%», 1071 respondents.

OLD:
```
παρέχει 1,010,000 ευρώ, ενώ επιλέγοντας μόνο το Β παρέχει μόνο 1,000,000 ευρώ.
```
NEW:
```
παρέχει 1.010.000 ευρώ, ενώ επιλέγοντας μόνο το Β παρέχει μόνο 1.000.000 ευρώ.
```
Evidence: Separator. 10000+1000000=1010000 checked.

OLD:
```
είναι η ορθή.</div>
```
NEW:
```
είναι η ορθή. Στη θεωρία αποφάσεων αυτό λέγεται αρχή της κυριαρχίας.</div>
```
Evidence: SEP decision-causal: «two-boxing dominates one-boxing. Two-boxing is the rational choice according to the principle of dominance».

OLD:
```
και του 1,010,000 ευρώ, καθώς
```
NEW:
```
και του 1.010.000 ευρώ, καθώς
```
Evidence: Separator.

OLD:
```
να λάβετε 1,000,000 ευρώ (μόνο το κουτί Β), και συνεπώς το να επιλέξετε μόνο του το  κουτί Β είναι καλύτερη απόφαση.</div>
```
NEW:
```
να λάβετε 1.000.000 ευρώ (μόνο το κουτί Β), και συνεπώς το να επιλέξετε μόνο του το κουτί Β είναι καλύτερη απόφαση.</div><div style="text-align: justify;">Με αριθμούς: αν το πνεύμα πετυχαίνει με πιθανότητα $p$, το ένα κουτί δίνει κατά μέσο όρο $1000000\,p$ ευρώ και τα δύο κουτιά $10000+1000000(1-p)$ ευρώ. Το ένα κουτί υπερέχει μόλις $p&gt;0{,}505$. Οι δύο συλλογισμοί στηρίζονται σε διαφορετικές αρχές (κυριαρχία και μέγιστη αναμενόμενη ωφέλεια), και αυτό ακριβώς είναι το παράδοξο.</div>
```
Evidence: Computed: 10^6 p = 10^4 + 10^6(1−p) gives p = 101/200 = 0.505. SEP: «the standard principle of dominance conflicts with the standard principle of expected-utility maximization».

OLD:
```
Εν έτη 1989
```
NEW:
```
Εν έτει 1989
```
Evidence: Spelling. Broome, «An economic Newcomb problem», Analysis 49 (Oct 1989) 220–222, doi 10.1093/analys/49.4.220 (Crossref).

OLD:
```
Οι οικονομολόγοι πιστεύουν  ότι ο τρόπος για την μείωση της ανεργίας  είναι η αύξηση
```
NEW:
```
Σύμφωνα με μια οικονομική άποψη, ένας τρόπος για τη μείωση της ανεργίας είναι η αύξηση
```
Evidence: Overclaim: presented as the belief of all economists. No source supports that; the abstract of Broome only says that the theory of «rational expectations» provides an example of a practical Newcomb problem.

OLD:
```
οι πιθανές καταστάσεις με τις εξίσου πιθανές εκβάσεις τους είναι  οι εξής:
```
NEW:
```
οι πιθανές καταστάσεις και οι εκβάσεις τους είναι οι εξής:
```
Evidence: «εξίσου πιθανές» is wrong: nothing says that the outcomes are equally likely, and the argument needs that they are not.

OLD:
```
Προφανώς , οι οικονομολόγοι συμφωνούν μεταξύ τους ότι οι κυβερνήσεις πρέπει να αυξάνουν
```
NEW:
```
Ένα πρώτο επιχείρημα λέει ότι οι κυβερνήσεις πρέπει να αυξάνουν
```
Evidence: Overclaim (the same paragraph goes on to describe economists who disagree).

OLD:
```
προκαλεί περισσότερη ανεργία, η οποία είναι προτιμότερη από την μη αλλαγή. Με άλλα λόγια, η πλειοψηφία των απόψεων στο χώρο της οικονομίας  κλίνει υπέρ  του αναλόγου της επιλογής  των δυο κουτιών.
```
NEW:
```
μειώνει την ανεργία, κάτι που είναι προτιμότερο από τη μη αλλαγή. Το επιχείρημα αυτό είναι το ανάλογο της επιλογής των δύο κουτιών.
```
Evidence: Contradiction inside the post: its own list says «Αν προβλεφτεί σταθερότητα, η ανεργία πέφτει (καλύτερη έκβαση)». The «majority» claim has no source.

OLD:
```
Απέτυχαν όμως να λάβουν υπ όψιν τους το γεγονός ότι οι προσδοκίες έχουν ήδη διαμορφωθεί
```
NEW:
```
Οι υπόλοιποι τους απαντούν ότι δεν λαμβάνουν υπόψη τους πως οι προσδοκίες έχουν ήδη διαμορφωθεί
```
Evidence: Spelling, and the post took a side in an open dispute.

OLD:
```
Δείτε ένα σχετικό βίντεο:
```
NEW:
```

```
Evidence: Video jCkGdzsMhXM is dead: YouTube oembed answers «Not Found», player status ERROR.

OLD:
```
<iframe allowfullscreen="" frameborder="0" height="233" src="http://www.youtube-nocookie.com/embed/jCkGdzsMhXM?rel=0" width="300"></iframe>
```
NEW:
```

```
Evidence: Same dead video.


## 5 — Δίδυμοι, Σταμάτης και Γρηγόρης
OLD:
```
“Καλωσόρισες Γρηγόρη ! Πως ήταν το ταξίδι;”
```
NEW:
```
“Καλωσόρισες Γρηγόρη! Πώς ήταν το ταξίδι;”
```
Evidence: Accent, space.

OLD:
```
αλλά μια στιγμή ο Σταμάτης που είναι; “ΕΓΩ
```
NEW:
```
αλλά μια στιγμή, ο Σταμάτης πού είναι;” “ΕΓΩ
```
Evidence: Closing quotation mark and accent missing.

OLD:
```
“Μα ΕΙΜΑΙ 80 ετών, βρισκόμαστε στο έτος 2068…”
```
NEW:
```
“Μα ΕΙΜΑΙ 81 ετών, βρισκόμαστε στο έτος 2069…”
```
Evidence: Computed: distance 30 ly each way and 11 years for the traveller (20→31) give T²=60²+11², T=61, speed 60/61 c. So 2008+61=2069 and 20+61=81; with 60 years exactly the speed would be c and the traveller would not age.

OLD:
```
“ποιος από τους δίδυμους αδερφούς ταξίδεψε με ταχύτητα πλησίον εκείνης του φωτός” διότι αυτός θα είναι που δε θα γέρασε.
```
NEW:
```
“ποιος από τους δίδυμους αδερφούς ταξίδεψε με ταχύτητα πλησίον εκείνης του φωτός”, διότι αυτός θα έχει γεράσει λιγότερο.
```
Evidence: He does age, 11 years by the post itself.

OLD:
```
<span style="font-family: sans-serif; font-size: x-small;"><span style="line-height: 19px;">.</span></span></b></div>
```
NEW:
```
<span style="font-family: sans-serif; font-size: x-small;"><span style="line-height: 19px;">.</span></span></b></div><div style="text-align: justify;"><b>Η εξήγηση:</b> Η κατάσταση των δύο αδελφών δεν είναι συμμετρική. Ο Σταμάτης μένει σε ένα (σχεδόν) αδρανειακό σύστημα, ενώ ο Γρηγόρης αλλάζει σύστημα αναφοράς, όταν στρέφει για να γυρίσει. Γι’ αυτό νεότερος είναι ο Γρηγόρης, και η ειδική σχετικότητα δεν οδηγεί σε αντίφαση.</div><div style="text-align: justify;">Οι αριθμοί της ιστορίας ταιριάζουν με ταχύτητα $u=\frac{60}{61}c\approx 0{,}984c$. Τα 60 έτη φωτός διανύονται τότε σε 61 χρόνια της Γης, και για τον Γρηγόρη περνούν $61\sqrt{1-\left(\frac{60}{61}\right)^2}=11$ χρόνια.</div>
```
Evidence: The post stopped at the question. Computed: β=60/61=0.98360655…, γ=61/11=5.54545…, T=61, T/γ=11. Wikipedia raw «Twin paradox»: «the travelling twin's trajectory involves two different inertial frames … In both views there is no symmetry between the spacetime paths of the twins … not actually a paradox in the sense of a logical contradiction».


## 6 — Γάτα του Schrödinger (βίντεο)
OLD:
```
Πολύ ευχάριστες και χιουμοριστικές εκπαιδευτικές παρουσιάσεις θεμάτων σε μορφή κινουμένων σχεδίων, από το Βρετανικό Ανοιχτό Πανεπιστήμιο.
```
NEW:
```
Η γάτα του Schrödinger είναι ένα νοητικό πείραμα που περιέγραψε ο Erwin Schrödinger το 1935. Μια γάτα είναι κλεισμένη σε ένα κουτί μαζί με μια ραδιενεργή ουσία και έναν μηχανισμό που ελευθερώνει δηλητήριο, αν διασπαστεί ένα άτομο. Αν εφαρμόσουμε κατά γράμμα την κβαντική υπέρθεση, πριν ανοίξει το κουτί η γάτα περιγράφεται ως ζωντανή και νεκρή μαζί. Ο Schrödinger θεωρούσε γελοίο αυτό το συμπέρασμα και το χρησιμοποίησε ως κριτική. Οι ερμηνείες της κβαντομηχανικής το εξηγούν με διαφορετικούς τρόπους.</div><div style="text-align: justify;">Το βίντεο που ακολουθεί έχει τίτλο «Schrödinger's Cat». Είναι στα αγγλικά και είναι το 6ο από τα έξι της σειράς κινουμένων σχεδίων «60-Second Adventures in Thought», από το κανάλι OpenLearn του βρετανικού Ανοιχτού Πανεπιστημίου.
```
Evidence: YouTube oembed answers 200: «Schrödinger's Cat - 60-Second Adventures in Thought (6/6)», author «OpenLearn from The Open University». Animation: https://www.themarginalian.org/2011/10/19/open-university-thought-experiments/ . Facts as sourced in pd2_rep_B #22 (Wikipedia «devised by physicist Erwin Schrödinger in 1935»; Schrödinger: «quite ridiculous»).

OLD:
```
src="http://www.youtube-nocookie.com/embed/d1tn56vWU_g?rel=0"
```
NEW:
```
src="https://www.youtube-nocookie.com/embed/d1tn56vWU_g?rel=0"
```
Evidence: The iframe is served with http:// on an https page (seen in the live page of #9): browsers block it as mixed content.


## 7 — Δίδυμοι (βίντεο)
OLD:
```
Πολύ ευχάριστες και χιουμοριστικές εκπαιδευτικές παρουσιάσεις θεμάτων σε μορφή κινουμένων σχεδίων, από το Βρετανικό Ανοιχτό Πανεπιστήμιο.
```
NEW:
```
Σύμφωνα με την ειδική σχετικότητα, αν ο ένας από δύο διδύμους ταξιδέψει με μεγάλη ταχύτητα και επιστρέψει, θα έχει γεράσει λιγότερο από τον αδελφό του που έμεινε στη Γη. Για παράδειγμα, με ταχύτητα 0,8c, όταν στη Γη περάσουν 50 χρόνια, για τον ταξιδιώτη περνούν 30. Το παράδοξο είναι ότι και ο ταξιδιώτης βλέπει τη Γη να κινείται, άρα η κατάσταση μοιάζει συμμετρική. Δεν είναι: μόνο εκείνος αλλάζει σύστημα αναφοράς, όταν στρέφει για να γυρίσει.</div><div style="text-align: justify;">Το βίντεο που ακολουθεί έχει τίτλο «The Twin Paradox». Είναι στα αγγλικά και είναι το 5ο από τα έξι της σειράς κινουμένων σχεδίων «60-Second Adventures in Thought», από το κανάλι OpenLearn του βρετανικού Ανοιχτού Πανεπιστημίου.
```
Evidence: YouTube oembed answers 200: «The Twin Paradox - 60-Second Adventures in Thought (5/6)», author «OpenLearn from The Open University». Animation: https://www.themarginalian.org/2011/10/19/open-university-thought-experiments/ . Computed: 50·√(1−0.8²)=30. Wikipedia raw «Twin paradox»: «the travelling twin's trajectory involves two different inertial frames … there is no symmetry between the spacetime paths of the twins».

OLD:
```
src="http://www.youtube-nocookie.com/embed/oOL2d-5-pJ8?modestbranding=1"
```
NEW:
```
src="https://www.youtube-nocookie.com/embed/oOL2d-5-pJ8?modestbranding=1"
```
Evidence: The iframe is served with http:// on an https page (seen in the live page of #9): browsers block it as mixed content.


## 8 — Παράδοξο του παππού (βίντεο)
OLD:
```
Πολύ ευχάριστες και χιουμοριστικές εκπαιδευτικές παρουσιάσεις θεμάτων σε μορφή κινουμένων σχεδίων, από το Βρετανικό Ανοιχτό Πανεπιστήμιο.
```
NEW:
```
Ένας ταξιδιώτης του χρόνου γυρίζει στο παρελθόν και σκοτώνει τον παππού του, πριν εκείνος αποκτήσει παιδιά. Τότε ο ίδιος δεν γεννιέται ποτέ, άρα δεν μπορεί να γυρίσει πίσω και να τον σκοτώσει. Πολλοί βλέπουν εδώ μια απόδειξη ότι το ταξίδι στο παρελθόν είναι αδύνατο. Μια γνωστή απάντηση, του φιλοσόφου David Lewis (1976), είναι ότι το παρελθόν δεν αλλάζει: ο ταξιδιώτης απλώς θα αποτύχει, για κάποιον συνηθισμένο λόγο.</div><div style="text-align: justify;">Το βίντεο που ακολουθεί έχει τίτλο «The Grandfather Paradox». Είναι στα αγγλικά και είναι το 2ο από τα έξι της σειράς κινουμένων σχεδίων «60-Second Adventures in Thought», από το κανάλι OpenLearn του βρετανικού Ανοιχτού Πανεπιστημίου.
```
Evidence: YouTube oembed answers 200: «The Grandfather Paradox - 60-Second Adventures in Thought (2/6)», author «OpenLearn from The Open University». Animation: https://www.themarginalian.org/2011/10/19/open-university-thought-experiments/ . SEP https://plato.stanford.edu/entries/time-travel/ : «This paradox has actually convinced many people that backwards time travel is impossible»; «She would fail “for some commonplace reason”, as Lewis (1976, 150) puts it».

OLD:
```
src="http://www.youtube-nocookie.com/embed/Y6RjjaEy59I?modestbranding=1"
```
NEW:
```
src="https://www.youtube-nocookie.com/embed/Y6RjjaEy59I?modestbranding=1"
```
Evidence: The iframe is served with http:// on an https page (seen in the live page of #9): browsers block it as mixed content.


## 9 — Αχιλλέας και χελώνα (βίντεο)
OLD:
```
Πολύ ευχάριστες και χιουμοριστικές εκπαιδευτικές παρουσιάσεις θεμάτων σε μορφή κινουμένων σχεδίων, από το Βρετανικό Ανοιχτό Πανεπιστήμιο.
```
NEW:
```
Ο Αχιλλέας κυνηγά μια χελώνα που ξεκίνησε με προβάδισμα. Κάθε φορά που φτάνει στο σημείο όπου βρισκόταν η χελώνα, εκείνη έχει προχωρήσει λίγο. Ο Ζήνων συμπέραινε ότι δεν θα τη φτάσει ποτέ. Οι άπειρες φάσεις όμως μπορούν να έχουν πεπερασμένη συνολική διάρκεια. Με προβάδισμα 100 m και ταχύτητες 10 m/s και 1 m/s, οι χρόνοι είναι $10,\ 1,\ \frac{1}{10},\ \ldots$ δευτερόλεπτα και το άθροισμά τους είναι $\frac{100}{9}\approx 11{,}11$ δευτερόλεπτα.</div><div style="text-align: justify;">Το βίντεο που ακολουθεί έχει τίτλο «Achilles and the Tortoise». Είναι στα αγγλικά και είναι το 1ο από τα έξι της σειράς κινουμένων σχεδίων «60-Second Adventures in Thought», από το κανάλι OpenLearn του βρετανικού Ανοιχτού Πανεπιστημίου.
```
Evidence: YouTube oembed answers 200: «Achilles and the Tortoise - 60-Second Adventures in Thought (1/6)», author «OpenLearn from The Open University». Animation: https://www.themarginalian.org/2011/10/19/open-university-thought-experiments/ . Computed: 10/(1−1/10)=100/9=11.1111…; check 10t=100+t.

OLD:
```
src="http://www.youtube-nocookie.com/embed/skM37PcZmWE?modestbranding=1"
```
NEW:
```
src="https://www.youtube-nocookie.com/embed/skM37PcZmWE?modestbranding=1"
```
Evidence: The iframe is served with http:// on an https page (seen in the live page of #9): browsers block it as mixed content.


## 10 — Κροκόδειλος
OLD:
```
>O Λουκιανός, χαρακτικό
```
NEW:
```
>Ο Λουκιανός, χαρακτικό
```
Evidence: Latin O. Engraving: Commons File:Lucianus.jpg «Lucianus (fictional portrait). Engraving of the English painter William Faithorne», 17th century.

OLD:
```
Ο Αγοράστης και
```
NEW:
```
Ο Αγοραστής και
```
Evidence: Accent.

OLD:
```
alt="▪ Το παράδοξο του κροκόδειλου - Εικόνα 2"
```
NEW:
```
alt="Αγγλικό σημείωμα μεταφραστή για τον τίτλο του διαλόγου Βίων πράσις του Λουκιανού"
```
Evidence: Image 10_01 viewed: English note on the title, «The Sale of Philosophers».

OLD:
```
alt="▪ Το παράδοξο του κροκόδειλου - Εικόνα 3"
```
NEW:
```
alt="Το αρχαίο κείμενο του Λουκιανού με το ερώτημα του Χρύσιππου για τον κροκόδειλο"
```
Evidence: Image 10_02 viewed.

OLD:
```
Ένας κροκόδειλος του Νείλου έχει αρπάξει ένα παιδι που παίζει στο ποτάμι.
```
NEW:
```
Στο αρχαίο κείμενο ο Χρύσιππος ρωτά τον Αγοραστή: αν ένας κροκόδειλος βρει το παιδί σου κοντά σε ποτάμι, το αρπάξει και υποσχεθεί να σου το δώσει πίσω, εφόσον πεις αληθινά τι έχει αποφασίσει για την επιστροφή του, τι θα πεις ότι αποφάσισε; Ο Αγοραστής απαντά ότι δεν ξέρει τι από τα δύο να πει.</div><div style="text-align: justify;">Η ιστορία λέγεται συνήθως έτσι: ένας κροκόδειλος έχει αρπάξει ένα παιδί που παίζει στο ποτάμι.
```
Evidence: Typo «παιδι»; the Greek text was only a picture. Rendered from image 10_02: «ἤν πως κροκόδειλος ἁρπάσῃ, πλησίον ποταμοῦ πλαζόμενον εὑρών … ἢν εἴπῃς τἀληθὲς ὅ,τι δέδοκται αὐτῷ περὶ τῆς ἀποδόσεως τοῦ βρέφους, τί φήσεις αὐτὸν ἐγνωκέναι; ΑΓΟ. Δυσαπόκριτον ἐρωτᾷς. ἀπορῶ γὰρ ὁπότερον εἰπὼν ἀπολάβοιμι». The Nile is not in the text.

OLD:
```
Θα αφήσω το παιδί αν καταφέρεις να μαντέψεις σωστά τι θα κάνω.
```
NEW:
```
Θα αφήσω το παιδί αν, και μόνο αν, μαντέψεις σωστά τι θα κάνω.
```
Evidence: The table (rows 2 and 4) needs «if and only if». Wikipedia raw «Crocodile dilemma»: «will be returned if and only if they correctly predict what the crocodile will do next».

OLD:
```
δεν θα το κάνει επειδή ο πατέρας έκανε λάθος μαντεψιά.</div>
```
NEW:
```
δεν θα το κάνει επειδή ο πατέρας έκανε λάθος μαντεψιά. Αν όμως το κρατήσει, η μαντεψιά γίνεται σωστή και πρέπει να το αφήσει.</div><div style="text-align: justify;">Άρα, αν ο πατέρας πει «θα το κρατήσεις», ο κροκόδειλος δεν μπορεί να τηρήσει τον λόγο του, ό,τι κι αν κάνει. Το λάθος βρίσκεται στην ίδια την υπόσχεση: εξαρτάται από μια πρόβλεψη που αφορά την τήρησή της, όπως στο παράδοξο του ψεύτη.</div>
```
Evidence: Resolution missing. Enumerated: with «iff», prediction KEEP: keep → guess right → must return; return → guess wrong → must keep; both break the promise. Prediction RETURN: both actions are consistent. Wikipedia raw: «in the same family of paradoxes as the liar paradox … there is no justifiable solution».


## 13 — Άπειρο και παράδοξα του Ζήνωνα
OLD:
```
</a>H έννοια
```
NEW:
```
</a>Η έννοια
```
Evidence: Latin H.

OLD:
```
όσο και η Ιόνιος Φιλοσοφία με το οποίο ασχολήθηκε πρώτη. Το “άπειρο”ανέκαθεν
```
NEW:
```
όσο και η Ιόνιος Φιλοσοφία, που ασχολήθηκε πρώτη με αυτήν. Το “άπειρο” ανέκαθεν
```
Evidence: Syntax and spacing.

OLD:
```
(496-429 π.Χ.). Αυτά σήμερα έχουν ιστορική μόνο σημασία.
```
NEW:
```
(περίπου 490-430 π.Χ.). Τα μαθηματικά δίνουν σήμερα απάντηση στα περισσότερα, αλλά η φιλοσοφική συζήτηση συνεχίζεται.
```
Evidence: Wikipedia raw «Zeno of Elea»: «c. 490 – c. 430 BC»; SEP: «born about 490 B.C.E.». SEP paradox-zeno §5: «a search of the literature will reveal that these debates continue», so not «ιστορική μόνο σημασία».

OLD:
```
ούτω καθ’εξής.Οι
```
NEW:
```
ούτω καθεξής. Οι
```
Evidence: Spacing.

OLD:
```
οφείλει να είναι άπειρο”.Κατά
```
NEW:
```
οφείλει να είναι άπειρο”. Κατά
```
Evidence: Spacing.

OLD:
```
(ΑΒ) = 2 Κm και η ταχύτητα του κινητού είναι u = 1 Km/min.
```
NEW:
```
(ΑΒ) = 2 km και η ταχύτητα του κινητού είναι u = 1 km/min.
```
Evidence: Unit symbol (and a Greek Κ before Latin m).

OLD:
```
έστω (ΑΜ1) θα διανυθεί σε χρόνο t1 = 1 min ,το μισό του υπολοίπου απόστασης το (Μ1Μ2) σε χρόνο t2 = 1/2 ,το μισό του υπολοίπου, δηλ. το (Μ2Μ3) σε χρόνο t3 = 1/4 min
```
NEW:
```
έστω $(ΑΜ_1)$ θα διανυθεί σε χρόνο $t_1=1$ min, το μισό της υπόλοιπης απόστασης, το $(Μ_1Μ_2)$, σε χρόνο $t_2=\frac12$ min, το μισό του υπολοίπου, δηλ. το $(Μ_2Μ_3)$, σε χρόνο $t_3=\frac14$ min
```
Evidence: Lost subscripts, missing unit. Computed: 1, 1/2, 1/4 km at 1 km/min.

OLD:
```
από τη σειρά t=t1+t2+.....+tn+... , δηλαδή t = 1+1/2 +1/4 +...+1/2ν+...</div>
```
NEW:
```
από τη σειρά $t=t_1+t_2+\cdots+t_n+\cdots$, δηλαδή</div><div style="text-align: center;">$t=1+\frac12+\frac14+\cdots+\frac{1}{2^{n}}+\cdots$</div>
```
Evidence: Exponent lost: «1/2ν» reads 1/(2ν), a divergent series; the terms are 1/2^n.

OLD:
```
Ισχύει ότι t® 2,αλλά ποτέ δεν το υπερβαίνει. Κατά συνέπεια ο χρόνος είναι t = 2 min
```
NEW:
```
Τα μερικά αθροίσματα τείνουν στο 2, χωρίς να το ξεπερνούν. Κατά συνέπεια ο χρόνος είναι t = 2 min
```
Evidence: Symbol-font residue «®» for an arrow. Σ 1/2^n (n≥0) = 2.

OLD:
```
η χελώνα προσπερνά τον Αχιλλέα 100 m και ότι η ταχύτητα uA του Αχιλλέα είναι uA=10 m/sec και της χελώνας, ux, είναι ux=1 m/sec. Τότε ο Αχιλλέας σε χρόνο t1=10 sec θα διανύσει την απόσταση (ΑΧ1)=100 m, την οποία τον προσπερνούσε η χελώνα. Κατά τη διάρκεια αυτού του χρόνου t1 η χελώνα θα διανύσει το διάστημα (x1x2) =10 m.
```
NEW:
```
η χελώνα προηγείται του Αχιλλέα κατά 100 m και ότι η ταχύτητα του Αχιλλέα είναι $u_A=10$ m/sec και της χελώνας $u_X=1$ m/sec. Τότε ο Αχιλλέας σε χρόνο $t_1=10$ sec θα διανύσει την απόσταση $(ΑΧ_1)=100$ m, κατά την οποία προηγούνταν η χελώνα. Κατά τη διάρκεια αυτού του χρόνου $t_1$ η χελώνα θα διανύσει το διάστημα $(Χ_1Χ_2)=10$ m.
```
Evidence: «προσπερνά» means overtakes; the tortoise has a head start. Lost subscripts. 100/10=10 s, 1·10=10 m.

OLD:
```
θα χρειαστεί χρόνο t2 =1 sec. Κατά το χρόνο t2 η χελώνα θα διανύσει το διάστημα (x2x3) =1 m και ο Αχιλλέας θα το διατρέξει σε χρόνο t3 =1/10 sec.Η κίνηση
```
NEW:
```
θα χρειαστεί χρόνο $t_2=1$ sec. Κατά το χρόνο $t_2$ η χελώνα θα διανύσει το διάστημα $(Χ_2Χ_3)=1$ m και ο Αχιλλέας θα το διατρέξει σε χρόνο $t_3=\frac{1}{10}$ sec. Η κίνηση
```
Evidence: Lost subscripts, spacing. 10/10=1 s, 1/10 s.

OLD:
```
t=t1+t2+.....+tn  ή t=10+1+1/10+...+1/10ν. Όμως και αυτή η σειρά έχει πεπερασμένο άθροισμα και είναι ίσο με t=111/9sec.
```
NEW:
```
$t=t_1+t_2+\cdots+t_n+\cdots$, δηλαδή $t=10+1+\frac{1}{10}+\frac{1}{10^{2}}+\cdots$. Όμως και αυτή η σειρά έχει πεπερασμένο άθροισμα, ίσο με $t=\frac{100}{9}=11\frac19$ sec.
```
Evidence: «111/9» lost the space of the mixed number 11 1/9: 111/9=12.33 is wrong. Computed 10/(1−1/10)=100/9=11.1111… The sum is infinite and the exponent was lost.

OLD:
```
δηλαδή μια “κινηματογραφική” και όχι φυσική κίνηση.<br />
```
NEW:
```
δηλαδή μια “κινηματογραφική” και όχι φυσική κίνηση.</div><div style="text-align: justify;">Μια συνηθισμένη σημερινή απάντηση είναι ότι η ταχύτητα δεν ορίζεται από μία μόνο στιγμή. Κίνηση σημαίνει ότι το βέλος βρίσκεται σε διαφορετικές θέσεις σε διαφορετικές στιγμές. Το ότι δεν διανύει απόσταση μέσα σε μια στιγμή μηδενικής διάρκειας δεν σημαίνει ότι ηρεμεί.<br />
```
Evidence: Resolution missing. SEP paradox-zeno §3.3: «it is fallacious to conclude from the fact that the arrow doesn’t travel any distance in an instant…»; «getting from X to Y is a matter of occupying exactly one place in between at each instant» (the “at-at” conception).

OLD:
```
μεταξύ των χρόνων t1 και t2.Ανάμεσα σ’ αυτά υπάρχουν πολλά σημεία Σn και αντίστοιχα κατά την κίνηση πολλά χρονικά σημεία tn με n=1,2,3,...
```
NEW:
```
μεταξύ των χρόνων $t_1$ και $t_2$. Ανάμεσα σ’ αυτά υπάρχουν πολλά σημεία και αντίστοιχα κατά την κίνηση πολλά χρονικά σημεία.
```
Evidence: Lost subscripts; Σn, tn with n=1,2,3… clash with the end points Σ1, Σ2, t1, t2.

OLD:
```
τρείς παράλληλες
```
NEW:
```
τρεις παράλληλες
```
Evidence: Spelling.

OLD:
```
Αυτό, όμως ,σημαίνει ότι η κίνηση θα μπορούσε να θεωρηθεί ότι συντελείται συνεχώς δια μέσου των διαδοχικά διαιρετών μερών της χωροχρονικής έκτασης.
```
NEW:
```
Στον ίδιο χρόνο, λοιπόν, το Γ1 πέρασε δύο σημεία της σειράς Β, αλλά μόνο ένα της σειράς Α. Από αυτό ο Ζήνων συμπέραινε, κατά τον Αριστοτέλη, ότι ο μισός χρόνος είναι ίσος με τον διπλάσιό του. Η συνηθισμένη απάντηση είναι ότι η ταχύτητα είναι σχετική: ως προς τη σειρά Β το Γ1 κινείται με διπλάσια ταχύτητα, άρα οι δύο χρόνοι είναι ίσοι.
```
Evidence: The paradox itself was missing. Positions recomputed: start Β1,Β2,Β3 at 3,2,1 and Γ1 at 3; then Β at 4,3,2 and Γ1 at 2: Γ1 passes Β2, Β3 (two) and moves from Α3 to Α2 (one). SEP §3.4: «half the time is equal to its double…. (Aristotle Physics, 239b33)»; «they do so at twice the relative speed, and so the times are the same either way».


## 15 — Κουρέας
OLD:
```
Ο κάθε κάτοικος είτε ξυρίζεται μόνος του είτε τον ξυρίζει ο κουρέας .
```
NEW:
```
Για κάθε κάτοικο ισχύει ακριβώς ένα από τα δύο: ή ξυρίζεται μόνος του ή τον ξυρίζει ο κουρέας.
```
Evidence: The argument uses the exclusive «or»; with the inclusive one a self-shaving barber satisfies both and there is no contradiction.

OLD:
```
alt="Το Παράδοξο του Κουρέα"
```
NEW:
```
alt="Ποντίκι κινουμένων σχεδίων που σκέφτεται, με τη φράση Let me think!"
```
Evidence: GIF viewed (30 frames, first, last and two between): same scene, no mathematics.

OLD:
```
πράγμα άτοπο γιατί υπάρχει μόνο ένας κουρέας.</div>
```
NEW:
```
πράγμα άτοπο γιατί υπάρχει μόνο ένας κουρέας.</div><div style="text-align: justify;"><b>Η λύση:</b> Οι δύο κανόνες δεν μπορούν να ισχύουν μαζί, όταν ο κουρέας είναι κάτοικος του χωριού. Άρα τέτοιο χωριό δεν υπάρχει. Αν ο κουρέας μένει αλλού, ο δεύτερος κανόνας δεν τον αφορά και η αντίφαση χάνεται. Η ιστορία συνδέεται με το παράδοξο του Russell για το σύνολο όλων των συνόλων που δεν περιέχουν τον εαυτό τους. Ο ίδιος ο Russell όμως έγραψε ότι ο κουρέας είναι ευκολότερη περίπτωση, γιατί αρκεί να δεχτούμε ότι δεν υπάρχει.</div>
```
Evidence: Resolution missing. Wikipedia raw «Barber paradox»: «no such barber can exist»; Russell, The Philosophy of Logical Atomism: «In this form the contradiction is not very difficult to solve. But in our previous form…».


## DUP 0 pd5#36
KEEP pd5#36 (2243990454882883013) / DELETE 0 (1923535032246821888). Same worksheet (Yue Kwok Choy). The only link of #0 (dl.dropbox.com/u/77659381/…) answers 404; the PDF of pd5#36 on Google Drive opens (one page) and contains exactly the table that #0 shows as a picture, plus the question. No comments. If pd5#36 has been deleted in the meantime, treat #0 as DEADLINK. Table recomputed, correct: 30/50=60%, 59/100=59%, 45/90=50%, 19/40=47.5%, 75/140=53.571…%, 78/140=55.714…%.

## DUP 1 pd4#22
KEEP pd4#22 (7727365717470850294) / DELETE 1 (6513436921799209903). The same experiment, but #1 stops at the question, while pd4#22 also gives the halfers, the thirders and the third position. The source link of #1 answers 404 and its picture is a hotlinked Disney image. No comments. Another live post also covers it with both arguments: 4483105662706062324 (batch b315).

## DUP 6 pd4#38
KEEP 6 (3988517455940285746) / DELETE pd4#38 (5503930627627033828). Same video (d1tn56vWU_g); pd4#38 is only the iframe with an English title. Check the decision of the pd4 group first, so that exactly one of the two remains.

## DUP 7 pd4#34
KEEP 7 (5942226334986372394) / DELETE pd4#34 (6418535321592034405). Same video (oOL2d-5-pJ8), bare iframe with an English title. Same caution.

## DUP 8 pd4#37
KEEP 8 (4030203043848181271) / DELETE pd4#37 (4318517596031293956). Same video (Y6RjjaEy59I), bare iframe with an English title. Same caution.

## DEADLINK 12
The post is only a screenshot with a link. The page math.ucr.edu/~jdp/Relativity/TwinParadox.html answers 200, but its content is two Flash files (Twin_Pdx.swf, Flyout_Menu.swf), which browsers no longer play; only an English side text remains. The post has no text of its own and no comments; #5, #7 and pd2#11 cover the twins. The numbers of the page (0.8c, 50 and 30 years) are in the new text of #7.

## DUP 13 pd5#5
KEEP 13 (3672955598802524579) / DELETE pd5#5 (7956387182033923987). Word-by-word comparison: 1031 against 1028 words, the differences are only quotation marks, spaces, some $…$ and the word «Βιβλιογραφία:»; pd5#5 has the same errors («1/2ν», «111/9 sec», «προσπερνά») and nothing of its own except a decorative picture. #13 has 2 reader comments.

## DUP 14 pd2#37
KEEP pd2#37 (9115584445884635686) / DELETE 14 (3079123958963779506). #14 consists of a title, an author's name and one quotation of Russell; the promised essay is not there and there is no link. No comments. #13 and pd2#37 cover the four paradoxes.

## TITLE 0: Παράδοξο του Simpson: Πώς το κόμμα που χάνει σε κάθε ομάδα κερδίζει στο σύνολο
## TITLE 1: Ωραία Κοιμωμένη: Πόσο πιθανή είναι η κορώνα όταν ξυπνά;
## TITLE 2: Ψεύτικη απόδειξη ότι 1 € = 10 cents με τετραγωνικές ρίζες: Πού είναι το λάθος;
## TITLE 3: Ο Αχιλλέας, η χελώνα και τα όρια: Το άθροισμα 1 + 1/2 + 1/4 + 1/8 + …
## TITLE 4: Παράδοξο του Newcomb: Θα παίρνατε το ένα κουτί ή και τα δύο;
## TITLE 5: Παράδοξο των διδύμων: Ποιος από τους δύο 20άχρονους αδελφούς γερνά λιγότερο;
## TITLE 6: Η γάτα του Schrödinger: Βίντεο ενός λεπτού από το Ανοιχτό Πανεπιστήμιο
## TITLE 7: Το παράδοξο των διδύμων: Βίντεο ενός λεπτού από το Ανοιχτό Πανεπιστήμιο
## TITLE 8: Το παράδοξο του παππού και το ταξίδι στον χρόνο: Βίντεο ενός λεπτού
## TITLE 9: Ο Αχιλλέας και η χελώνα: Βίντεο ενός λεπτού για το παράδοξο του Ζήνωνα
## TITLE 10: Παράδοξο του κροκόδειλου: Τι να μαντέψει ο πατέρας για να σώσει το παιδί;
## TITLE 12: Παράδοξο των διδύμων: Ταξίδι με ταχύτητα 0,8c και τα ρολόγια Γης και πλοίου
## TITLE 13: Τα τέσσερα παράδοξα του Ζήνωνα: Διχοτομία, Αχιλλέας, βέλος και στάδιο
## TITLE 14: Τα παράδοξα του Ζήνωνα και το άπειρο: Τι έγραψε ο Russell
## TITLE 15: Παράδοξο του κουρέα: Ποιος ξυρίζει τον μοναδικό κουρέα του χωριού;

## UNVERIFIED
- #13: the quotation of E. Northrop («το άπειρο είναι ένας από τους καθαρούς εχθρούς της ησυχίας του πνεύματος των μαθηματικών»). One web search found his «Riddles in Mathematics» (1944) but not this sentence. It is left as it stands, inside a signed extract; delete the sentence if untraced quotations are not wanted.
- #4: Broome's article exists (Analysis 49, 1989, 220–222, Crossref) and its abstract says that «rational expectations» gives a practical Newcomb problem. I did not have the full text, so the ranking of the four outcomes is not checked against it; only the inner contradiction and the overclaims were corrected.
- #4: the survey percentages (39.03% / 31.19%) were read through a web search of survey2020.philpeople.org; the page itself is behind a bot check.

## NOTES
- #6–#9: the videos are alive (oembed), but I did not watch them. The new texts describe the paradox and give title, channel, language and position in the series, not the content of the video. No other post with the video of #9 (skM37PcZmWE) was found in the local batches.
- #3 and #13 are signed texts: the corrections touch the errors and add the missing answers, the rest is unchanged. In #3 the source page (openscience.gr) opens and has the same errors.
- #3: the table was recomputed, all 11 rows are right. The sentence that calls Achilles «βασιλιάς των Μυρμιδόνων» was left.
- #4: table of outcomes right. The post uses 10000 € in the open box, the usual version (SEP) has 1000 $; the paradox is the same.
- #10: images 10_01 (an English translator's note) and 10_02 (the Greek text) are readable and agree with the post.
- #15: the comments of readers stay valid; the picture is decorative.
- Layout: the new formulas are short; no display line was added that should exceed 390 px, but the pages were not rendered in a browser.

## DESC
- 0: Σε μια δημοσκόπηση το κόμμα Α προηγείται σε δύο ομάδες μαθητών, αλλά στο σύνολο των 140 απαντήσεων προηγείται το κόμμα Β.
- 1: Η Ωραία Κοιμωμένη ξυπνά μία ή δύο φορές ανάλογα με το νόμισμα και πρέπει να πει πόσο πιθανή θεωρεί την κορώνα.
- 2: Μια ψεύτικη απόδειξη με τετραγωνικές ρίζες βγάζει ότι 1 € = 10 cents, και η απάντηση δείχνει σε ποιο βήμα χάθηκαν οι μονάδες.
- 3: Ο Αχιλλέας τρέχει διπλάσια από τη χελώνα που προηγείται ένα μέτρο: οι γύροι σε πίνακα, το άθροισμα της σειράς και τι σημαίνει όριο.
- 4: Ένα πνεύμα προβλέπει αν θα πάρετε ένα ή δύο κουτιά: οι δύο αντίθετες στρατηγικές και ένα ανάλογο από την οικονομία.
- 5: Ο Γρηγόρης ταξιδεύει σε αστέρι 30 έτη φωτός μακριά και γυρίζει 31 ετών, ενώ ο δίδυμος αδελφός του έχει γίνει παππούς.
- 6: Τι λέει το νοητικό πείραμα με τη γάτα του Schrödinger και ένα σύντομο αγγλικό βίντεο κινουμένων σχεδίων για αυτό.
- 7: Γιατί ο δίδυμος που ταξιδεύει γυρίζει νεότερος, με παράδειγμα για ταχύτητα 0,8c και ένα σύντομο αγγλικό βίντεο.
- 8: Τι συμβαίνει αν κάποιος γυρίσει στο παρελθόν και σκοτώσει τον παππού του: το παράδοξο, μια απάντηση και ένα αγγλικό βίντεο.
- 9: Γιατί ο Ζήνων έλεγε ότι ο Αχιλλέας δεν φτάνει τη χελώνα, πώς απαντά το άθροισμα της σειράς και ένα σύντομο αγγλικό βίντεο.
- 10: Ο κροκόδειλος υπόσχεται να αφήσει το παιδί αν ο πατέρας μαντέψει σωστά: οι τέσσερις περιπτώσεις και το κείμενο του Λουκιανού.
- 12: Εικόνα από προσομοίωση του παραδόξου των διδύμων, με διαστημόπλοιο που κινείται με ταχύτητα 0,8c.
- 13: Διχοτομία, Αχιλλέας και χελώνα, βέλος και στάδιο: τι ισχυρίζεται κάθε παράδοξο του Ζήνωνα και πώς απαντούν οι σειρές.
- 14: Σύντομη εισαγωγή σε κείμενο για τα παράδοξα του Ζήνωνα, με μια φράση του Russell για τον χώρο και το άπειρο.
- 15: Σε ένα χωριό με έναν μόνο κουρέα, όποιος δεν ξυρίζεται μόνος του πηγαίνει σε αυτόν: ποιος ξυρίζει τον ίδιο τον κουρέα;
