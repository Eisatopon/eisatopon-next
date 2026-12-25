## 0 — Θεώρημα του σταθερού γάμου (Gale–Shapley)
OLD:
```
<b>Theorem&nbsp;</b>
```
NEW:
```
<b>Το θεώρημα του σταθερού γάμου (Gale–Shapley)</b>
```
Evidence: ελληνική απόδοση του «The Stable Marriage Theorem».

OLD:
```
Suppose n women rank n men in order of preference. The men, likewise, rank the n women. Then there exists a stable marriage: a pairing of the women and men such that no pair exists who would rather be married to each other than to their assigned partners.
```
NEW:
```
Έστω ότι \(n\) γυναίκες κατατάσσουν \(n\) άνδρες κατά σειρά προτίμησης και ότι οι άνδρες κατατάσσουν επίσης τις \(n\) γυναίκες. Τότε υπάρχει ένας σταθερός γάμος: ένα ταίριασμα σε \(n\) ζευγάρια, τέτοιο ώστε καμία γυναίκα και κανένας άνδρας που δεν είναι ζευγάρι να μην προτιμούν ο ένας τον άλλον από τους συντρόφους τους.
```
Evidence: PDF theoremoftheday.org (WebFetch, pdftotext): «Suppose n women rank n men in order of preference … no pair exists who would rather be married to each other than to their assigned partners». Δεύτερη πηγή: https://en.wikipedia.org/wiki/Stable_matching_problem («for any equal number … it is always possible»).

OLD:
```
<i>Click on the image.</i>
```
NEW:
```
Η εικόνα δείχνει το βασικό βήμα του αλγορίθμου. Μια ελεύθερη γυναίκα \(W\) διαλέγει τον άνδρα \(M\) που βρίσκεται ψηλότερα στη λίστα της. Αν ο \(M\) είναι ελεύθερος, γίνονται ζευγάρι. Αν είναι ήδη με τη \(W'\), κρατά όποια από τις δύο προτιμά, και η άλλη τον σβήνει από τη λίστα της. Το βήμα επαναλαμβάνεται μέχρι να μη μείνει κανείς μόνος.</div><div style="text-align: justify;">Το θεώρημα και τον αλγόριθμο δημοσίευσαν οι David Gale και Lloyd Shapley το 1962. Ο Shapley μοιράστηκε με τον Alvin Roth το Νόμπελ Οικονομικών του 2012 για τη θεωρία των σταθερών κατανομών.</div><div style="text-align: justify;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i>
```
Evidence: PDF theoremoftheday.org (WebFetch, pdftotext): «let some as-yet unattached woman W choose her highest ranked male, M … otherwise he sticks with W′ and it is W who crosses him off her list». Έτος: το PDF γράφει 1961, αλλά η δημοσίευση είναι American Mathematical Monthly 69 (1), 1962, σ. 9–14 (https://en.wikipedia.org/wiki/Gale–Shapley_algorithm: «who published it in 1962 in The American Mathematical Monthly»· «Shapley and Roth were awarded the 2012 Nobel Memorial Prize … for the theory of stable allocations»). Έλεγχος του αλγορίθμου σε 2000 τυχαία παραδείγματα (n = 2–7): όλα σταθερά (th3A_mk.py).

OLD:
```
alt="THEOREM OF THE DAY The Stable Marriage Theorem"
```
NEW:
```
alt="Σκίτσο με μια γυναίκα W που εκτοπίζει την W΄ από το ζευγάρι της με τον M"
```
Evidence: η εικόνα: W «Woos» M, M «Jilts» W′, W «Ousts!» W′.

## 1 — Τελευταίο Θεώρημα του Fermat
OLD:
```
"I think I'll stop here." This is how, on 23rd June 1993,
```
NEW:
```
«Νομίζω ότι θα σταματήσω εδώ» («I think I’ll stop here»). Με αυτή τη φράση, στις 23 Ιουνίου 1993, ο
```
Evidence: μετάφραση του αγγλικού κειμένου. Η φράση και η ημερομηνία: https://plus.maths.org/content/very-old-problem-turns-30 («"I think I'll stop here." This is how, on 23rd June 1993, Andrew Wiles ended his series of lectures»).

OLD:
```
ended his series of lectures at the
```
NEW:
```
ολοκλήρωσε τις διαλέξεις του στο
```
Evidence: μετάφραση, ίδια πηγή.

OLD:
```
(INI), our neighbour here at the Centre for Mathematical Sciences. The applause, so witnesses report, was thunderous. Wiles had just announced a proof that had eluded mathematicians for over 350 years: the proof of Fermat's Last Theorem.
```
NEW:
```
του Cambridge. Το χειροκρότημα, όπως λένε όσοι ήταν εκεί, ήταν θυελλώδες. Ο Wiles είχε μόλις ανακοινώσει απόδειξη του Τελευταίου Θεωρήματος του Fermat, που έμενε αναπόδεικτο πάνω από 350 χρόνια: για ακέραιο \(n&gt;2\), η εξίσωση \(x^n+y^n=z^n\) δεν έχει λύσεις σε θετικούς ακεραίους.</div><div style="text-align: justify;">Η απόδειξη που ανακοινώθηκε τότε είχε ένα κρίσιμο λάθος, το οποίο εντοπίστηκε στην κρίση του χειρογράφου. Ο Wiles το ξεπέρασε τον Σεπτέμβριο του 1994. Η πλήρης απόδειξη δημοσιεύτηκε το 1995 σε δύο εργασίες, η μία μαζί με τον Richard Taylor.
```
Evidence: https://en.wikipedia.org/wiki/Fermat's_Last_Theorem: «it became apparent during peer review that a critical point in the proof was incorrect … alerted Wiles on 23 August 1993»· «on the morning of 19 September 1994 … sudden insight»· «two papers were vetted and published as the entirety of the May 1995 issue of the Annals of Mathematics». Το αγγλικό κείμενο άφηνε να εννοηθεί ότι η απόδειξη ήταν πλήρης το 1993.

OLD:
```
Wiles' announcement, 30 years ago today, was a thrilling moment in mathematical history. But Fermat's Last Theorem is not just the story of one person.
```
NEW:
```
Το επεισόδιο του podcast (στα αγγλικά) ετοιμάστηκε για τα 30 χρόνια από εκείνη την ανακοίνωση. Το Τελευταίο Θεώρημα του Fermat όμως δεν είναι ιστορία ενός μόνο ανθρώπου. Ο
```
Evidence: μετάφραση· το «30 years ago today» ίσχυε μόνο στις 23/6/2023 (τίτλος του player: «A very old problem turns 30!»).

OLD:
```
who works on new mathematics that builds on Wiles' proof, told us that it is actually a story of people talking to each other over a period of centuries.
```
NEW:
```
που δουλεύει σε νέα μαθηματικά βασισμένα στην απόδειξη του Wiles, λέει ότι είναι στην πραγματικότητα μια ιστορία ανθρώπων που συνομιλούν μεταξύ τους μέσα στους αιώνες.
```
Evidence: μετάφραση, ίδια πηγή. Σύνδεσμοι ox.ac.uk, newton.ac.uk, dpmms.cam.ac.uk και podbean: HTTP 200.

## 2 — Θεώρημα του Helly στο επίπεδο
OLD:
```
Έστω μια οικογένεια από
```
NEW:
```
Έστω μια πεπερασμένη οικογένεια από
```
Evidence: https://en.wikipedia.org/wiki/Helly%27s_theorem: «Let X1, ..., Xn be a finite collection of convex subsets … For infinite collections one has to assume compactness».

OLD:
```
Αν από οποιαδήποτε
```
NEW:
```
Αν για οποιαδήποτε
```
Evidence: γλωσσική διόρθωση.

OLD:
```
αυτών των συνόλων τομή τους είναι
```
NEW:
```
αυτών των συνόλων η τομή είναι
```
Evidence: γλωσσική διόρθωση.

OLD:
```
η οικογένεια έχει τουλάχιστον τέσσερα σύνολα</strong>.&nbsp;</p>
```
NEW:
```
η οικογένεια έχει τουλάχιστον τέσσερα σύνολα</strong>.&nbsp;</p>
<p style="text-align: justify;">Στην εικόνα τα τέσσερα σύνολα είναι μια έλλειψη, ένα ορθογώνιο, ένα τρίγωνο και ένα πεντάγωνο. Πάνω φαίνεται με κόκκινο η κοινή περιοχή κάθε τριάδας και κάτω η κοινή περιοχή και των τεσσάρων.</p>
<p style="text-align: justify;">Για άπειρες οικογένειες χρειάζεται επιπλέον υπόθεση, π.χ. τα σύνολα να είναι κλειστά και φραγμένα. Τα ημιεπίπεδα \(y\ge n\), με \(n=1,2,3,\dots\), είναι κυρτά και κάθε τρία έχουν κοινά σημεία, αλλά κανένα σημείο δεν ανήκει σε όλα.</p>
<p style="text-align: justify;">Το θεώρημα το βρήκε ο Eduard Helly το 1913 και το δημοσίευσε το 1923.</p>
```
Evidence: https://en.wikipedia.org/wiki/Helly%27s_theorem: «discovered by Eduard Helly in 1913, but not published by him until 1923»· «collection of compact convex subsets». Αντιπαράδειγμα: τρία ημιεπίπεδα έχουν κοινό το y ≥ max(n), ενώ το σημείο (x, y) δεν ανήκει στο y ≥ n για n > y.

OLD:
```
alt="📐 Το Θεώρημα του Helly (στο επίπεδο)"
```
NEW:
```
alt="Τέσσερα κυρτά σχήματα: οι κοινές περιοχές κάθε τριάδας και η κοινή περιοχή όλων"
```
Evidence: περιγραφή της εικόνας, χωρίς emoji.

## 3 — Θεώρημα του Barbier
OLD:
```
επί τον αριθμό π (π),
```
NEW:
```
επί τον αριθμό π,
```
Evidence: διπλή γραφή του ίδιου συμβόλου (υπόλειμμα μετάφρασης).

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><i>Αυτά τα πολύγωνα Reuleaux έχουν όλα το ίδιο πλάτος-&nbsp;</i></div><div class="separator" style="clear: both; text-align: center;"><i>επομένως, σύμφωνα με το θεώρημα του Barbier, έχουν επίσης ίσες περιμέτρους.</i></div>
```
NEW:
```
<div style="text-align: center;"><i>Αυτά τα πολύγωνα Reuleaux έχουν όλα το ίδιο πλάτος. Επομένως, σύμφωνα με το θεώρημα του Barbier, έχουν και ίσες περιμέτρους.</i></div><div style="text-align: justify;">Στην πρώτη φωτογραφία οι τροχοί του ποδηλάτου δεν είναι κύκλοι: ο μπροστινός μοιάζει με πεντάγωνο και ο πίσω με τρίγωνο Reuleaux.</div>
```
Evidence: κείμενο έξω από το separator (κανόνας διάταξης)· https://en.wikipedia.org/wiki/Barbier%27s_theorem: «These Reuleaux polygons have constant width, and all have the same width; therefore by Barbier's theorem they also have equal perimeters». Φωτογραφία: 03_00.jpg.

## 4 — Λήμμα του Zorn
OLD:
```
Αν <em>μικρό</em> είναι οποιοδήποτε μη κενό
```
NEW:
```
Αν \(S\) είναι οποιοδήποτε μη κενό
```
Evidence: https://mathworld.wolfram.com/ZornsLemma.html: «if [S] is any nonempty partially ordered set in which every chain has an upper bound, then [S] has a maximal element» («μικρό» = αυτόματη μετάφραση του συμβόλου S).

OLD:
```
τότε <em>μικρό</em> έχει ένα μέγιστο στοιχείο.
```
NEW:
```
τότε το \(S\) έχει ένα <strong>μεγιστικό</strong> (maximal) στοιχείο, δηλαδή στοιχείο από το οποίο κανένα άλλο δεν είναι μεγαλύτερο. Δεν είναι απαραίτητα <em>μέγιστο</em>, δηλαδή μεγαλύτερο από όλα τα άλλα.
```
Evidence: https://mathworld.wolfram.com/ZornsLemma.html: «has a maximal element»· https://en.wikipedia.org/wiki/Zorn%27s_lemma: «An element m … is maximal if there is no other element of P greater than m … a partially ordered set may have any number of maximal elements». Αντιπαράδειγμα για το «μέγιστο»: {α, β} με δύο μη συγκρίσιμα στοιχεία.

OLD:
```
σχετικά με το Λήμμα του Zorn:
```
NEW:
```
σχετικά με το Λήμμα του Zorn. Στα αγγλικά το lemma (λήμμα) ηχεί σαν lemon (λεμόνι) και lemming (λέμινγκ, ένα τρωκτικό):
```
Evidence: https://mathworld.wolfram.com/ZornsLemma.html: «Renteln and Dundes (2005) gave the following (bad) mathematical jokes … A: Zorn's lemon … A: Zorn's lemming».

OLD:
```
πιο αφηρημένα αξιώματα
```
NEW:
```
πιο αφηρημένες μαθηματικές προτάσεις
```
Evidence: το Λήμμα του Zorn είναι πρόταση ισοδύναμη με το αξίωμα της επιλογής (https://en.wikipedia.org/wiki/Zorn%27s_lemma: «is a proposition of set theory»).

OLD:
```
alt="Το Λήμμα του Zorn και η Σχέση του με το Αξίωμα της Επιλογής"
```
NEW:
```
alt="Εικόνα με την επιγραφή ZORNS LEMMA και έναν άνδρα που βάφει τοίχο"
```
Evidence: περιγραφή της εικόνας.

## 5 — «Μηχανή που μετατρέπει τον καφέ σε θεωρήματα»
OLD:
```
Η εικόνα δείχνει απλά φλυτζάνια με καφέ — αλλά για έναν μαθηματικό, η γεωμετρία και οι σχέσεις μεταξύ των σχημάτων μοιάζουν με μικρά θεωρήματα που περιμένουν να ανακαλυφθούν.
```
NEW:
```
Η εικόνα δείχνει δεκάδες φλιτζάνια καφέ. Γιατί ένας μαθηματικός να πει «βλέπω θεωρήματα»; Το αστείο στηρίζεται σε μια γνωστή φράση: «Ο μαθηματικός είναι μια μηχανή που μετατρέπει τον καφέ σε θεωρήματα».
```
Evidence: https://en.wikipedia.org/wiki/Alfréd_Rényi: «A mathematician is a device for turning coffee into theorems». Χωρίς τη φράση το αστείο δεν εξηγούνταν.

OLD:
```
Ο <b>διάσημος μαθηματικός Paul Erdős</b> ήταν γνωστός για την αστείρευτη παραγωγικότητά του — και&nbsp;λέγεται ότι ο καφές ήταν το «καύσιμο» που τον κρατούσε σε εγρήγορση, έτοιμο να λύσει προβλήματα και να γεννήσει νέες ιδέες.
```
NEW:
```
Η φράση αποδίδεται συχνά στον <b>Paul Erdős</b>, που ήταν γνωστός για την παραγωγικότητά του και έπινε πολύ καφέ. Ο ίδιος όμως την απέδιδε στον φίλο και συνεργάτη του, τον Ούγγρο μαθηματικό <b>Alfréd Rényi</b> (1921–1970).
```
Evidence: https://en.wikipedia.org/wiki/Paul_Erdős: «Erdős drank copious quantities; this quotation is often attributed incorrectly to Erdős, but Erdős ascribed it to Rényi»· «Alfréd Rényi (32 papers)» στους συνεργάτες· https://en.wikipedia.org/wiki/Alfréd_Rényi: «Alfred Renyi (March 20, 1921-February 1, 1970)».

OLD:
```
Ο καφές δεν ήταν απλώς ρόφημα για τον Erdős — ήταν η πηγή της μαθηματικής του έμπνευσης, που τον έκανε να βλέπει μαθηματικά παντού γύρω του.
```
NEW:
```
Έχει προταθεί ότι η φράση ήταν αρχικά λογοπαίγνιο στα γερμανικά, όπου η λέξη Satz σημαίνει και «θεώρημα» και «κατακάθι του καφέ». Πιθανότερο θεωρείται ότι ειπώθηκε στα ουγγρικά.
```
Evidence: ατεκμηρίωτος ισχυρισμός → https://en.wikipedia.org/wiki/Alfréd_Rényi: «It has been suggested that this sentence was originally formulated in German … double entendre on the meaning of the word Satz (theorem or coffee residue), but it is more likely that the original formulation was in Hungarian».

OLD:
```
alt="9 στους 10 μαθηματικούς που βλέπουν αυτή την εικόνα θα σκεφτούν: «Βλέπω θεωρήματα!»"
```
NEW:
```
alt="Δεκάδες φλιτζάνια με καφέ πάνω σε ξύλινο τραπέζι"
```
Evidence: περιγραφή της εικόνας.

## 6 — Θεώρημα μη πληρότητας του Gödel
OLD:
```
It's Gödels all the way down... Gödel's Incompleteness Theorem is a tough concept to understand, but trying to explain it in 90 seconds is a whole lot tougher. I hope that my speed run of this is coherent and can maybe help you understand the topic!
```
NEW:
```
Ένα σύντομο βίντεο στα αγγλικά, από το κανάλι Phycostatic, προσπαθεί να εξηγήσει σε 90 δευτερόλεπτα το θεώρημα μη πληρότητας του Gödel. Το πρώτο θεώρημα (1931) λέει ότι ένα συνεπές σύστημα αξιωμάτων, που περιέχει αρκετή αριθμητική και τα θεωρήματά του μπορούν να απαριθμηθούν με αλγόριθμο, δεν αποδεικνύει όλες τις αλήθειες για τους φυσικούς αριθμούς.
```
Evidence: https://en.wikipedia.org/wiki/Gödel%27s_incompleteness_theorems: «no consistent system of axioms whose theorems can be listed by an effective procedure (i.e. an algorithm) is capable of proving all truths about the arithmetic of natural numbers»· «published by Kurt Gödel in 1931». Βίντεο ζωντανό: YouTube oEmbed 200, τίτλος «Gödel's Incompleteness Theorem in 90 Seconds!», κανάλι Phycostatic.

## 7 — Θεωρήματα μη πληρότητας του Gödel με απλά λόγια
OLD:
```
Σε κάθε αρκετά ισχυρό και συνεπές μαθηματικό σύστημα (όπως η αριθμητική),
```
NEW:
```
Σε κάθε συνεπές μαθηματικό σύστημα που περιέχει αρκετή αριθμητική και έχει αξιώματα που μπορεί να τα απαριθμήσει ένας αλγόριθμος (όπως η αριθμητική του Peano),
```
Evidence: https://en.wikipedia.org/wiki/Gödel%27s_incompleteness_theorems: «The incompleteness theorems apply to formal systems that are of sufficient complexity to express the basic arithmetic of the natural numbers and which are consistent and effectively axiomatized». Χωρίς την τελευταία υπόθεση είναι λάθος: «true arithmetic … is consistent and complete … does not have a recursively enumerable set of axioms».

OLD:
```
Ο Γκέντελ έδειξε ότι <strong data-end="765" data-start="685">θα υπάρχουν πάντα λέξεις που δεν μπορεί να εξηγήσει με τους δικούς του όρους</strong>, όσο καλό κι αν είναι το λεξικό.
```
NEW:
```
Όσο καλό κι αν είναι, <strong data-end="765" data-start="685">κάποιες λέξεις θα μένουν χωρίς πραγματική εξήγηση</strong>, αλλιώς οι ορισμοί κάνουν κύκλους. Η εικόνα είναι μόνο μια αναλογία: το θεώρημα του Γκέντελ αφορά αποδείξεις και όχι ορισμούς λέξεων.
```
Evidence: ο Gödel δεν απέδειξε τίποτα για λεξικά· https://en.wikipedia.org/wiki/Gödel%27s_incompleteness_theorems: «two theorems of mathematical logic that are concerned with the limits of provability in formal axiomatic theories».

OLD:
```
<strong data-end="934" data-start="867">ένα τέτοιο σύστημα δεν μπορεί να αποδείξει τη δική του συνέπεια</strong>
```
NEW:
```
<strong data-end="934" data-start="867">ένα τέτοιο συνεπές σύστημα δεν μπορεί να αποδείξει τη δική του συνέπεια</strong>
```
Evidence: https://en.wikipedia.org/wiki/Gödel%27s_incompleteness_theorems: «an inconsistent set of axioms will prove every statement in its language», άρα και τη συνέπειά του· η υπόθεση είναι απαραίτητη.

OLD:
```
alt="Κατανοώντας το Θεώρημα του Γκέντελ: Γιατί Δεν Αρκούν οι Αποδείξεις"
```
NEW:
```
alt="Ο Kurt Gödel (1906–1978)"
```
Evidence: η εικόνα γράφει «Kurt Gödel 1906 - 1978».

## 8 — Θεώρημα του Tunnell
OLD:
```
Let $n$ be a square-free positive integer and denote by $S_n(a, b, c)$ the number of solutions in integers, $x, y,z$, of the equation&nbsp;
```
NEW:
```
Ένας θετικός ακέραιος λέγεται <b>συμφωνός</b> (congruent) αν είναι το εμβαδόν ορθογωνίου τριγώνου με ρητές πλευρές. Έστω $n$ θετικός ακέραιος που δεν διαιρείται με το τετράγωνο κανενός ακεραίου μεγαλύτερου του 1, και έστω $S_n(a,b,c)$ το πλήθος των ακέραιων λύσεων $(x,y,z)$ της εξίσωσης&nbsp;
```
Evidence: PDF theoremoftheday.org (WebFetch, pdftotext): «Let n be a square-free positive integer and denote by Sn(a, b, c) the number of solutions in integers …»· «A positive integer n is called congruent if it is the area of some right triangle with rational sides». Ίδια διατύπωση: https://en.wikipedia.org/wiki/Tunnell%27s_theorem.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><i>Click on the image.</i></div>
```
NEW:
```
<div style="text-align: center;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div>
```
Evidence: κείμενο έξω από το separator· οδηγία του brief.

OLD:
```
Then a necessary condition for $n$ to be a congruent number is that&nbsp;
```
NEW:
```
<b>Θεώρημα (Tunnell, 1983).</b> Αν ο $n$ είναι συμφωνός, τότε&nbsp;
```
Evidence: ίδιο PDF: «a necessary condition for n to be a congruent number is that…»· «Jerrold Bates Tunnell’s 1983 result».

OLD:
```
$S_n(2, 1, 8) = 2S_n(2, 1, 32)$ $n$ odd&nbsp;
```
NEW:
```
$S_n(2,1,8)=2S_n(2,1,32)$, για $n$ περιττό,&nbsp;
```
Evidence: ίδιο PDF.

OLD:
```
<div style="text-align: justify;">and&nbsp;</div>
```
NEW:
```
<div style="text-align: justify;">και&nbsp;</div>
```
Evidence: μετάφραση.

OLD:
```
$S_n(8, 2, 16) = 2S_n(8, 2, 64)$ $n$ even.&nbsp;
```
NEW:
```
$S_n(8,2,16)=2S_n(8,2,64)$, για $n$ άρτιο.&nbsp;
```
Evidence: ίδιο PDF.

OLD:
```
Moreover, if the <b>Birch and Swinnerton-Dyer </b>conjecture is true then this condition is also sufficient
```
NEW:
```
Αν ισχύει η εικασία των <b>Birch και Swinnerton-Dyer</b> για τις ελλειπτικές καμπύλες $y^2=x^3-n^2x$, τότε η συνθήκη είναι και ικανή. Στις 19 Δεκεμβρίου 2026 η OpenAI δημοσίευσε απόδειξη της εικασίας (στην ασθενή μορφή της) με τυπική επαλήθευση στο Lean· η αξιολόγηση από κριτές δεν έχει ολοκληρωθεί.</div><div style="text-align: justify;"><b>Παραδείγματα.</b> Για $n=26$ έχουμε $S_{26}(8,2,16)=12$ και $S_{26}(8,2,64)=4$. Επειδή $12\ne 2\cdot 4$, ο 26 δεν είναι συμφωνός. Αντίθετα, ο 5 είναι: το ορθογώνιο τρίγωνο με πλευρές $\frac32,\ \frac{20}{3},\ \frac{41}{6}$ έχει εμβαδόν 5. Η εικόνα δείχνει την καμπύλη $y^2=x^3-25x$ και σημεία της που αντιστοιχούν σε τέτοια τρίγωνα εμβαδού 5.
```
Evidence: PDF theoremoftheday.org (WebFetch, pdftotext): «E.g. n = 26 cannot be congruent because S26(8,2,16) = … 12 ≠ 2 × S26(8,2,64) = … 8»· υπολογισμός (th3A_c1.py): «26 (12, 4)»· (th3A_c2.py) εμβαδόν 5, α²+β²−γ² = 0, σημείο 1 = (25/4, 75/8) πάνω στην y² = x³ − 25x. BSD: https://en.wikipedia.org/wiki/Birch_and_Swinnerton-Dyer_conjecture: «On 19 December 2026, OpenAI published on GitHub both a successful Lean formalization, as well as a yet to be peer-reviewed natural language proof, of the weak version»· Quanta (21/12/2026): «On Saturday, December 19, OpenAI announced a proof of the Birch and Swinnerton-Dyer conjecture».

OLD:
```
alt="THEOREM OF THE DAY: Tunnell’s Theorem"
```
NEW:
```
alt="Η ελλειπτική καμπύλη y² = x³ − 25x με έξι αριθμημένα σημεία"
```
Evidence: περιγραφή της εικόνας.

## 9 — Θεώρημα του καλτσόνε
OLD:
```
Διαλέγουμε ένα σημείο Ρ πάνω ή μέσα σε μια σφαίρα (σκαλτσόνε). Φανταστείτε μια ευθεία που περνάει από το Ρ και τέσσερα επίπεδα που τέμνουν την ευθεία σε γωνίες 45°.&nbsp;
```
NEW:
```
Το καλτσόνε (ή σκαλτσόνε, ιταλικά calzone) είναι διπλωμένη πίτσα και το θεώρημα είναι το τρισδιάστατο ανάλογο του θεωρήματος της πίτσας. Διαλέγουμε ένα σημείο \(P\) μέσα σε μια συμπαγή σφαίρα και μια ευθεία που περνάει από το \(P\). Κόβουμε με τέσσερα επίπεδα που περιέχουν όλα την ευθεία και σχηματίζουν διαδοχικά μεταξύ τους γωνίες 45°.&nbsp;
```
Evidence: https://arxiv.org/pdf/2105.07288: «the so-called calzone theorem, which is the analogue of the pizza theorem for a ball in R3 that is cut by one horizontal plane and by 2k equally-spaced vertical planes all meeting at one point in the ball» (k = 2: τέσσερα επίπεδα). Τα επίπεδα περιέχουν την ευθεία, δεν την τέμνουν υπό γωνία 45°.

OLD:
```
Μαζί με ένα κάθετο επίπεδο, η σφαίρα χωρίζεται σε <strong>16 ίσα τμήματα</strong>. Αν τα βάψουμε εναλλάξ μαύρα και άσπρα... <em>το άθροισμα των όγκων των μαύρων τμημάτων ισούται με αυτό των άσπρων</em>.
```
NEW:
```
Κόβουμε και με ένα πέμπτο επίπεδο, που περνάει από το \(P\) και είναι κάθετο στην ευθεία. Έτσι η σφαίρα χωρίζεται σε <strong>16 κομμάτια</strong>, που γενικά δεν είναι ίσα μεταξύ τους. Τα βάφουμε μαύρα και άσπρα, ώστε δύο κομμάτια με κοινή έδρα να έχουν πάντα διαφορετικό χρώμα. Τότε <em>ο συνολικός όγκος των μαύρων κομματιών είναι ίσος με τον συνολικό όγκο των άσπρων</em>, όπου κι αν βρίσκεται το \(P\).
```
Evidence: αριθμητικός έλεγχος (th3A_c2.py) για ακτίνα 1 και P = (0,5· 0,2· 0,3): οι 16 όγκοι από 0,018 έως 0,9395, άρα όχι ίσοι· διαφορά μαύρων–άσπρων 8,9·10⁻¹⁷. Για άλλα τρία P: 7,1·10⁻¹⁷, 0, 1,4·10⁻¹⁷. Χωρίς αλλαγή χρώματος κάτω από το πέμπτο επίπεδο η διαφορά είναι 0,0269 ≠ 0. Χρωματισμός: ίδιο άρθρο, «Each chamber T has a sign (−1)^T determined by the parity of the number of hyperplanes separating it from the base chamber».

OLD:
```
alt="🔍 Το Θεώρημα του Σκαλτσόνε"
```
NEW:
```
alt="Σφαίρα κομμένη με επίπεδα σε κομμάτια βαμμένα εναλλάξ μαύρα και άσπρα"
```
Evidence: περιγραφή της εικόνας, χωρίς emoji.

## 10 — Τελευταίο Θεώρημα του Fermat με πίνακες 2×2
OLD:
```
Η εικόνα που είδαμε (ή μπορείτε να φανταστείτε) είναι ένα εκπληκτικό παράδειγμα που αποδεικνύει ότι για τους πίνακες, οι κανόνες αλλάζουν!
```
NEW:
```
Η εικόνα δίνει ένα παράδειγμα με πίνακες \(2\times2\) που έχουν ακέραια στοιχεία:
```
Evidence: υπόλειμμα AI («ή μπορείτε να φανταστείτε») και υπερβολή.

OLD:
```
\begin{equation*}
\begin{pmatrix} 3 &amp; -2 \\ 1 &amp; 2 \end{pmatrix}^4 + \begin{pmatrix} 2 &amp; -4 \\ 2 &amp; 0 \end{pmatrix}^4 = \begin{pmatrix} 1 &amp; 2 \\ -1 &amp; 2 \end{pmatrix}^4
\end{equation*}
```
NEW:
```
\[
\begin{aligned}
&amp;\begin{pmatrix} 3 &amp; -2 \\ 1 &amp; 2 \end{pmatrix}^4 + \begin{pmatrix} 2 &amp; -4 \\ 2 &amp; 0 \end{pmatrix}^4 \\[6pt]
&amp;\qquad = \begin{pmatrix} 1 &amp; 2 \\ -1 &amp; 2 \end{pmatrix}^4
\end{aligned}
\]
```
Evidence: sympy (th3A_c1.py): A⁴ = [[−1, −90], [45, −46]], B⁴ = [[−16, 96], [−48, 32]], A⁴ + B⁴ = C⁴ = [[−17, 6], [−3, −14]]: σωστό. Σπάσιμο σε δύο γραμμές για κινητό.

OLD:
```
και παρόλα αυτά, η σχέση $A^4 + B^4 = C^4$ ισχύει!&nbsp;
```
NEW:
```
και παρ’ όλα αυτά η σχέση $A^4 + B^4 = C^4$ ισχύει. Και τα δύο μέλη είναι ίσα με \[\begin{pmatrix} -17 &amp; 6 \\ -3 &amp; -14 \end{pmatrix}.\]
```
Evidence: ίδιος υπολογισμός.

OLD:
```
ότι το $\textbf{Τελευταίο Θεώρημα του Φερμά ΔΕΝ ισχύει στους πίνακες}$. Οι ιδιότητες των πινάκων, όπως η μη αντιμεταθετικότητα του πολλαπλασιασμού, επιτρέπουν λύσεις που είναι αδύνατες στον κόσμο των ακεραίων αριθμών.&nbsp;
```
NEW:
```
ότι το <b>Τελευταίο Θεώρημα του Φερμά δεν ισχύει για πίνακες</b>.</div><div style="text-align: justify;">Η αιτία εδώ δεν είναι ότι ο πολλαπλασιασμός πινάκων δεν είναι αντιμεταθετικός. Οι τρεις πίνακες αντιμετατίθενται, γιατί $B=2A-4I$ και $C=4I-A$, όπου $I$ ο ταυτοτικός πίνακας. Πίσω από το παράδειγμα βρίσκεται η ισότητα \[(1+\sqrt{-7})^4+(1-\sqrt{-7})^4=2^4,\] που ισχύει αν δεχτούμε και αριθμούς με το $\sqrt{-7}$.&nbsp;
```
Evidence: το κείμενο απέδιδε το παράδειγμα στη μη αντιμεταθετικότητα: λάθος. sympy: AB − BA = 0, B − 2A + 4I = 0, C + A − 4I = 0, (1+√−7)⁴ + (1−√−7)⁴ = 16. Ιδιοτιμές A: (5±√−7)/2, B: 1±√−7, C: (3±√−7)/2, και (λ_A/λ_C)⁴ = ((1+√−7)/2)⁴, (λ_B/λ_C)⁴ = ((1−√−7)/2)⁴ (διαφορές 0). Επίσης ελληνικά μέσα σε \textbf χωρίς \text.

OLD:
```
alt="Το Τελευταίο Θεώρημα του Φερμά... αλλά όχι όπως το ξέρουμε! 🧐"
```
NEW:
```
alt="Ισότητα με τέταρτες δυνάμεις τριών πινάκων 2×2"
```
Evidence: περιγραφή της εικόνας, χωρίς emoji.

## 11 — Θεώρημα του Pratt
OLD:
```
<b>Vaughan Pratt’s Theorem</b> Primality testing is in <b>NP</b>.
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα (Vaughan Pratt, 1975).</b> Ο έλεγχος αν ένας αριθμός είναι πρώτος ανήκει στην κλάση <b>NP</b>: για κάθε πρώτο \(N\) υπάρχει ένα σύντομο «πιστοποιητικό», με το οποίο επαληθεύεται σε πολυωνυμικό χρόνο, ως προς το πλήθος των ψηφίων του, ότι ο \(N\) είναι πρώτος.</div>
```
Evidence: PDF theoremoftheday.org (WebFetch, pdftotext): «Primality testing is in NP … NP is the class of those decision (Yes-No) problems for which a Yes-certificate may stated and checked in an amount of time which is a polynomial in the input size»· https://en.wikipedia.org/wiki/Primality_certificate: «Pratt certificate, conceived in 1975 by Vaughan Pratt … Every prime has a succinct certificate, SIAM Journal on Computing, vol. 4, pp. 214–220».

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Το πιστοποιητικό στηρίζεται στο κριτήριο του Lucas: ο \(N\ge2\) είναι πρώτος αν και μόνο αν υπάρχει ακέραιος \(c\) με
\[
\begin{aligned}
&amp;c^{N-1}\equiv1\pmod N,\\
&amp;c^{(N-1)/p}\not\equiv1\pmod N
\end{aligned}
\]
για κάθε πρώτο διαιρέτη \(p\) του \(N-1\). Οι διαιρέτες αυτοί χρειάζονται με τη σειρά τους πιστοποιητικό, μέχρι να φτάσουμε σε μικρούς πρώτους.</div><div style="text-align: justify;">Η εικόνα δείχνει το πιστοποιητικό του 2444789759, με \(c=11\). Στην τελευταία γραμμή είναι \(258107-1=2\cdot23\cdot31\cdot181\) και \(c=2\).</div><div style="text-align: justify;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div>
```
Evidence: PDF theoremoftheday.org (WebFetch, pdftotext): «an integer N ≥ 2 is prime if and only if an integer c can be found such that c^(N−1) mod N = 1 and, for all prime factors p of N − 1, c^((N−1)/p) mod N ≠ 1. … the prime factors may need certifying in their turn». sympy (th3A_c1.py): και οι 9 αριθμοί του πίνακα είναι πρώτοι, οι παραγοντοποιήσεις των N−1 σωστές, κάθε c αρχική ρίζα· 258106 = 2·23·31·181· 2^8326 mod 258107 = 71301, όπως στην εικόνα.

OLD:
```
alt="THEOREM OF THE DAY: Vaughan Pratt’s Theorem"
```
NEW:
```
alt="Πίνακας με το πιστοποιητικό του Pratt για τον πρώτο αριθμό 2444789759"
```
Evidence: περιγραφή της εικόνας.

## 12 — Θεώρημα των πέντε χρωμάτων
OLD:
```
έτσι ώστε καμία γειτονική περιοχή να μην έχει το ίδιο χρώμα.
```
NEW:
```
έτσι ώστε δύο γειτονικές περιοχές να μην έχουν ποτέ το ίδιο χρώμα.
```
Evidence: γλωσσική/λογική διόρθωση της διατύπωσης.

OLD:
```
</a></em></div><p></p>
```
NEW:
```
</a></em></div><p style="text-align: justify;">Ο χάρτης της εικόνας είναι χρωματισμένος με πέντε χρώματα, αν μετρήσουμε και το φόντο ως περιοχή. Αρκούν όμως τέσσερα, αρκεί να αλλάξουμε το χρώμα σε τουλάχιστον τέσσερις από τις δέκα περιοχές.</p>
```
Evidence: υπολογισμός (th3A_c2.py) στο γράφημα των 10 περιοχών: 0 χρωματισμοί με 3 χρώματα, 192 με 4· ελάχιστες αλλαγές από τον χρωματισμό της εικόνας: 4. Αρχείο εικόνας «4CT Non-Counterexample 1»· https://en.wikipedia.org/wiki/Four_color_theorem: «In the first map, which exceeds four colors … However, the colors can be rearranged».

OLD:
```
, χρησιμοποιώντας μόνο τεχνικές της κλασικής μαθηματικής επαγωγής και θεωρίας γραφημάτων.
```
NEW:
```
. Ο Heawood βρήκε λάθος στην απόδειξη που είχε δώσει ο Alfred Kempe το 1879 για τα τέσσερα χρώματα και, με βάση τις ιδέες του Kempe, έδωσε σωστή απόδειξη για τα πέντε.
```
Evidence: https://en.wikipedia.org/wiki/Five_color_theorem: «first proved by Percy John Heawood in 1890, based on a purported proof of the four color theorem given by Alfred Kempe in 1879 … Heawood found an error in it; he did manage to give a correct proof of the weaker five color theorem, based on Kempe's work».

OLD:
```
<strong data-end="1324" data-start="1282">αποδείχθηκε με καθαρά μαθηματικό τρόπο</strong>, χωρίς υπολογιστική βοήθεια.
```
NEW:
```
<strong data-end="1324" data-start="1282">έχει πολύ απλούστερη απόδειξη</strong>, που ελέγχεται με το χέρι.
```
Evidence: https://en.wikipedia.org/wiki/Five_color_theorem: «considerably easier to prove»· η παλιά διατύπωση υπονοούσε ότι το θεώρημα των τεσσάρων χρωμάτων δεν αποδείχθηκε μαθηματικά.

OLD:
```
<strong data-end="1467" data-start="1434">απαιτεί ακριβώς πέντε χρώματα</strong>;</em></p></blockquote>
```
NEW:
```
<strong data-end="1467" data-start="1434">απαιτεί ακριβώς πέντε χρώματα</strong>;</em></p></blockquote>
<p style="text-align: justify;"><strong>Απάντηση:</strong> Όχι, αν ο χάρτης είναι επίπεδος και κάθε περιοχή αποτελείται από ένα μόνο κομμάτι. Το θεώρημα των τεσσάρων χρωμάτων, που απέδειξαν με υπολογιστή οι Kenneth Appel και Wolfgang Haken το 1976, λέει ότι τέσσερα χρώματα φτάνουν πάντα.</p>
```
Evidence: https://en.wikipedia.org/wiki/Four_color_theorem: «resisted until 1976, when it was proven by Kenneth Appel and Wolfgang Haken in a computer-aided proof»· για χώρες με δύο κομμάτια: «If we want those regions to receive the same color, then five colors are required».

OLD:
```
alt="🎨 Πέντε χρώματα αρκούν! Το λιγότερο διάσημο αλλά απολύτως εντυπωσιακό θεώρημα των πέντε χρωμάτων"
```
NEW:
```
alt="Χάρτης με δέκα περιοχές, το φόντο μαζί, χρωματισμένος με πέντε χρώματα"
```
Evidence: περιγραφή της εικόνας, χωρίς emoji.

## 13 — Θεώρημα ενδιάμεσων τιμών
OLD:
```
<b><span style="color: #990000;">Theorem</span></b>
```
NEW:
```
<b><span style="color: #990000;">Θεώρημα ενδιάμεσων τιμών</span></b>
```
Evidence: μετάφραση.

OLD:
```
Let $f(x)$ be a real-valued function which is continuous on the closed interval $[a, b]$ and such that $f(a) &lt; f(b)$. Then for any value $y_0$ satisfying $f(a) &lt; y_0 &lt; f(b)$, there is a value $x_0$ satisfying $a &lt; x_0 &lt; b$ for which $f(x_0) = y_0$.
```
NEW:
```
Έστω $f$ πραγματική συνάρτηση, συνεχής στο κλειστό διάστημα $[a,b]$, με $f(a)&lt;f(b)$. Τότε για κάθε τιμή $y_0$ με $f(a)&lt;y_0&lt;f(b)$ υπάρχει $x_0$ με $a&lt;x_0&lt;b$ τέτοιο ώστε $f(x_0)=y_0$. Το ίδιο ισχύει και όταν $f(a)&gt;f(b)$, για $f(b)&lt;y_0&lt;f(a)$.
```
Evidence: PDF theoremoftheday.org (WebFetch, pdftotext): «Let f(x) be a real-valued function which is continuous on the closed interval [a, b] and such that f(a) < f(b). …». Η αντίστροφη περίπτωση προκύπτει εφαρμόζοντας το θεώρημα στην −f.

OLD:
```
Click on the image.
```
NEW:
```
Η εικόνα δείχνει μια εφαρμογή, το «θεώρημα των δύο τηγανιτών»: για δύο απλές κλειστές καμπύλες του επιπέδου υπάρχει μία ευθεία που κόβει και των δύο το εμβαδόν στη μέση. Και οι τρεις ευθείες χωρίζουν στη μέση το αριστερό σχήμα. Στο δεξί, η μία γαλάζια ευθεία περνά πολύ χαμηλά και η άλλη πολύ ψηλά. Άρα σε κάποια ενδιάμεση διεύθυνση το χωρίζει και αυτό στη μέση, περίπου εκεί όπου βρίσκεται η μοβ ευθεία.</div><div style="text-align: justify;">Ο Bernard Bolzano έδωσε το 1817 την πρώτη απόδειξη του θεωρήματος, με βάση έναν αυστηρό ορισμό της συνέχειας.</div><div style="text-align: justify;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i>
```
Evidence: PDF theoremoftheday.org (WebFetch, pdftotext): «The Two Pancakes Theorem Let P1 and P2 be simple closed curves in the plane. Then there is a straight line in the plane which simultaneously bisects the area of both»· «One crosses the right-hand pancake too low down … another crosses too high … this right-hand bisection is approximate». Υπολογισμός από τις συντεταγμένες της εικόνας (th3A_c2.py), μέρος εμβαδού κάτω από κάθε ευθεία: αριστερά 0,502 / 0,503 / 0,503, δεξιά 0,088 / 0,834 / 0,524. https://en.wikipedia.org/wiki/Intermediate_value_theorem: «The theorem was first proved by Bernard Bolzano in 1817».

OLD:
```
alt="THEOREM OF THE DAY: The Intermediate Value Theorem"
```
NEW:
```
alt="Δύο κίτρινα πολύγωνα και τρεις ευθείες που χωρίζουν στη μέση το εμβαδόν του αριστερού"
```
Evidence: περιγραφή της εικόνας.

## 14 — Θεώρημα BEST
OLD:
```
<div style="text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα BEST.</b> Έστω \(G=(V,E)\) ένα συνεκτικό κατευθυνόμενο γράφημα, στο οποίο σε κάθε κορυφή \(v\) μπαίνουν τόσες ακμές όσες βγαίνουν, έστω \(d(v)\). Τότε το πλήθος \(\varepsilon(G)\) των κυκλωμάτων Euler, δηλαδή των κλειστών διαδρομών που περνούν ακριβώς μία φορά από κάθε ακμή, είναι
\[\varepsilon(G)=t_x\prod_{v\in V}\bigl(d(v)-1\bigr)!\]
όπου \(x\) είναι οποιαδήποτε σταθερή κορυφή και \(t_x\) το πλήθος των παραγόντων δέντρων στα οποία κάθε κορυφή έχει κατευθυνόμενη διαδρομή προς τη \(x\).</div><div style="text-align: justify;">Η εικόνα δείχνει το ίδιο γράφημα δύο φορές, με 7 κορυφές και 17 ακμές. Με κόκκινο σημειώνονται δύο διαφορετικά τέτοια δέντρα προς την κορυφή \(A\). Στο γράφημα αυτό είναι \(t_A=68\) και το γινόμενο των παραγοντικών ισούται με \(2!\cdot2!\cdot2!=8\), άρα υπάρχουν \(68\cdot8=544\) κυκλώματα Euler.</div><div style="text-align: justify;">Το όνομα BEST προέρχεται από τα αρχικά των de Bruijn, van Aardenne-Ehrenfest, Smith και Tutte. Οι Smith και Tutte απέδειξαν το 1941 την περίπτωση όπου κάθε \(d(v)=2\), και οι άλλοι δύο τη γενική το 1951.</div><div style="text-align: justify;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div>
```
Evidence: PDF theoremoftheday.org (WebFetch, pdftotext): «Let G = (V, E) be a directed graph in which, for each vertex v in V, the indegree and outdegree have the same value, d(v) … ε(G) = t_x ∏(d(v) − 1)!»· «d(v) = 2 … proved in 1941 by Cedric Smith and Bill Tutte. Nicholaas de Bruijn and Tatyana van Aardenne-Ehrenfest … 1951». Η συνεκτικότητα λείπει από το PDF: https://en.wikipedia.org/wiki/BEST_theorem «in a connected Eulerian graph G». Υπολογισμός για το γράφημα της εικόνας: 17 ακμές, t = 68 για κάθε ρίζα (th3A_c1.py), 68·8 = 544· ανεξάρτητη πλήρης απαρίθμηση κυκλωμάτων με σταθερή πρώτη ακμή: 544.

OLD:
```
alt="THEOREM OF THE DAY: The BEST Theorem"
```
NEW:
```
alt="Κατευθυνόμενο γράφημα με επτά κορυφές, σχεδιασμένο δύο φορές με διαφορετικό κόκκινο δέντρο"
```
Evidence: περιγραφή της εικόνας.

## 15 — Θεώρημα της Cartwright
OLD:
```
<div>Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα (Cartwright).</b> Για κάθε ακέραιο \(p\ge1\) υπάρχει σταθερά \(C_p\) με την εξής ιδιότητα. Αν η \(f(z)=\sum_{n=0}^{\infty}a_nz^n\) είναι αναλυτική στον δίσκο \(|z|\lt1\) και παίρνει εκεί κάθε τιμή το πολύ \(p\) φορές (και κάποια τιμή ακριβώς \(p\) φορές), τότε για κάθε \(r\lt1\) και κάθε \(z\) με \(|z|\le r\) ισχύει
\[|f(z)|\le\frac{\max_{0\le i\le p}|a_i|}{(1-r)^{2p}}\,C_p.\]</div><div style="text-align: justify;">Παράδειγμα για \(p=1\): η \(f(z)=\dfrac{z}{(1-z)^2}\) παίρνει κάθε τιμή το πολύ μία φορά στον δίσκο, με \(a_0=0\) και \(a_1=1\). Για \(z=r\) είναι \(f(r)=\dfrac{r}{(1-r)^2}\), οπότε ο εκθέτης 2 του \(1-r\) δεν μπορεί να μικρύνει.</div><div style="text-align: justify;">Στην εικόνα, οι δύο πάνω επιφάνειες αφορούν μια συνάρτηση με \(p=10\) και οι δύο κάτω μια συνάρτηση με \(p=2\), που φαίνεται και σε μεγέθυνση κοντά στο 0.</div><div style="text-align: justify;">Η Mary Cartwright (1900–1998) απέδειξε το θεώρημα αφού πήγε στο Cambridge το 1930, λύνοντας ένα ανοιχτό πρόβλημα που είχε θέσει στα μαθήματά του ο Littlewood.</div><div style="text-align: justify;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div>
```
Evidence: PDF theoremoftheday.org (WebFetch, pdftotext): «For every integer p ≥ 1, there is a constant Cp such that any function f(z), analytic and p-valent in the disc |z| < 1 …»· «p-valent … if it takes no value more than p times on U and takes some value exactly p times»· λεζάντες «p = 10, real part», «p = 10, absolute value», «p = 2, real part», «zooming in to the disc |z|<0.2»· «solved an open problem posed by Littlewood … after she arrived in Cambridge in 1930». Ίδια διατύπωση: https://en.wikipedia.org/wiki/Cartwright%27s_theorem. sympy: u/(1−u)² − v/(1−v)² = (u−v)(1−uv)/((1−u)²(1−v)²), άρα μηδενίζεται στον δίσκο μόνο για u = v.

OLD:
```
alt="THEOREM OF THE DAY: Cartwright’s Theorem"
```
NEW:
```
alt="Τέσσερις τρισδιάστατες επιφάνειες και ο τύπος του θεωρήματος Cartwright"
```
Evidence: περιγραφή της εικόνας.

## 16 — Θεώρημα του Kawasaki στο origami
OLD:
```
που προκύπτει από την γεωμετρία του origami και έχει σημαντικές πρακτικές εφαρμογές στην επιστήμη και τη μηχανική.
```
NEW:
```
από τη γεωμετρία του origami. Δείχνει πότε ένα σχέδιο πτυχών γύρω από ένα σημείο διπλώνει επίπεδα.
```
Evidence: https://en.wikipedia.org/wiki/Kawasaki%27s_theorem: «describes the crease patterns with a single vertex that may be folded to form a flat figure»· η παλιά φράση ήταν υπερβολική για το ίδιο το θεώρημα.

OLD:
```
Αν διπλώσεις ένα φύλλο χαρτί και μετά το ξεδιπλώσεις,
```
NEW:
```
Αν διπλώσεις επίπεδα ένα φύλλο χαρτί και μετά το ξεδιπλώσεις,
```
Evidence: https://en.wikipedia.org/wiki/Kawasaki%27s_theorem: «To fold flat, the number of creases must be even» (το άρτιο πλήθος ισχύει για επίπεδο δίπλωμα).

OLD:
```
γύρω από κάθε κορυφή (σημείο διπλώματος).
```
NEW:
```
γύρω από κάθε κορυφή (σημείο στο εσωτερικό του φύλλου όπου συναντιούνται πτυχές).
```
Evidence: https://en.wikipedia.org/wiki/Kawasaki%27s_theorem: «all emanating from the same point interior to the sheet. (This point is called the vertex of the pattern.)».

OLD:
```
Αυτό είναι αναγκαία και ικανή συνθήκη ώστε το δίπλωμα να μπορεί να γίνει επίπεδα χωρίς να σκιστεί το χαρτί.
```
NEW:
```
Για σχέδιο με μία μόνο κορυφή, η συνθήκη αυτή είναι αναγκαία και ικανή ώστε το χαρτί να διπλώνει επίπεδα. Αν οι κορυφές είναι περισσότερες, πρέπει να ισχύει σε καθεμία, αλλά αυτό δεν αρκεί πάντα.
```
Evidence: https://en.wikipedia.org/wiki/Kawasaki%27s_theorem: «the pattern is flat-foldable if and only if …»· «there exist crease patterns that are locally flat-foldable but that have no global flat folding».

OLD:
```
$4$ γωνίες: $a_1​,a_2​,a_3​,a_4​$
```
NEW:
```
$4$ γωνίες: $a_1,a_2,a_3,a_4$
```
Evidence: αόρατοι χαρακτήρες U+200B μέσα στα μαθηματικά.

OLD:
```
$a1​+a3​=180∘$ και άρα $a_2​+a_4​=180∘$
```
NEW:
```
$a_1+a_3=180^\circ$ και άρα $a_2+a_4=180^\circ$</div><div style="text-align: justify;">Στην εικόνα φαίνεται ένας χάρτινος γερανός και το σχέδιο των πτυχών του όταν ξεδιπλωθεί. Στο κέντρο του τετραγώνου συναντιούνται έξι πτυχές, με διαδοχικές γωνίες $45^\circ,45^\circ,90^\circ,45^\circ,45^\circ,90^\circ$. Πράγματι, $45^\circ+90^\circ+45^\circ=180^\circ$.
```
Evidence: χαλασμένο LaTeX ($a1+a3=180∘$ με U+200B). Εικόνα (θέσεις πτυχών σε μεγέθυνση ×3): από το κέντρο οι πτυχές έχουν διευθύνσεις 0°, 45°, 90°, 180°, 225°, 270°, άρα διαφορές 45, 45, 90, 45, 45, 90 με εναλλασσόμενα αθροίσματα 180 και 180.

OLD:
```
Το Kawasaki theorem δεν είναι μόνο θεωρητικό. Έχει εφαρμογές σε:
```
NEW:
```
Τα μαθηματικά του διπλώματος, στα οποία ανήκει και το θεώρημα του Kawasaki, έχουν χρησιμοποιηθεί σε:
```
Evidence: οι πηγές αποδίδουν τις εφαρμογές στη θεωρία του origami συνολικά, όχι στο συγκεκριμένο θεώρημα (https://en.wikipedia.org/wiki/Mathematics_of_paper_folding).

OLD:
```
Αναδίπλωση ηλιακών πάνελ σε δορυφόρους.
```
NEW:
```
Αναδίπλωση ηλιακών πάνελ σε δορυφόρους (πτυχή Miura).
```
Evidence: https://en.wikipedia.org/wiki/Mathematics_of_paper_folding: «the Miura map fold is a rigid fold that has been used to deploy large solar panel arrays for space satellites».

OLD:
```
Μικροσκοπικές ιατρικές συσκευές που "ξεδιπλώνονται".
```
NEW:
```
Εμφυτεύματα stent που τοποθετούνται διπλωμένα και ανοίγουν μέσα στο σώμα.
```
Evidence: https://en.wikipedia.org/wiki/Origami: «techniques have been developed for the deployment of car airbags and stent implants from a folded position».

OLD:
```
<b>Αεροναυπηγική:</b> Συστήματα αυτόματης ανάπτυξης πτερύγων ή δομών.
```
NEW:
```
<b>Διάστημα:</b> Μελέτη για το πώς θα χωρέσει στον πύραυλο το τηλεσκόπιο James Webb με τα μεγάλα κάτοπτρά του.
```
Evidence: https://en.wikipedia.org/wiki/Mathematics_of_paper_folding: «Lang worked with researchers at the Lawrence Livermore National Laboratory to develop a solution for the James Webb Space Telescope, particularly its large mirrors, to fit into a rocket». Για «πτέρυγες» δεν βρέθηκε πηγή.

OLD:
```
Φουσκωτές δομές όπως αερόσακοι.
```
NEW:
```
Δίπλωμα των αερόσακων στα αυτοκίνητα.
```
Evidence: https://en.wikipedia.org/wiki/Mathematics_of_paper_folding: «Robert Lang participated in a project … to develop automotive airbag folding designs».

OLD:
```
alt="Το Θεώρημα του Kawasaki: Η Γεωμετρία Πίσω από το Origami"
```
NEW:
```
alt="Χάρτινος γερανός και το σχέδιο των πτυχών του στο ξεδιπλωμένο τετράγωνο"
```
Evidence: περιγραφή της εικόνας.

## DUP 3 2701183599889807502
KEEP 2701183599889807502 (https://www.eisatopon.gr/2026/11/barbier.html, «Το θεώρημα του Barbier: Διαφορετικά σχήματα σταθερού πλάτους, ίδια περίμετρος») / DELETE 4228881482094193396 (#3).
Λόγος: η νεότερη ανάρτηση έχει τη διατύπωση, τον κύκλο, το τρίγωνο Reuleaux με πλήρη υπολογισμό, γενική απόδειξη και πηγές. Η #3 είναι μετάφραση του λήμματος της Wikipedia και δεν έχει δικό της κείμενο. Δικές της είναι μόνο δύο εικόνες: φωτογραφία ποδηλάτου με υδατογράφημα τρίτου (cfp.cn) και τέσσερα πολύγωνα Reuleaux από τη Wikipedia. Αν κρατηθεί, οι διορθώσεις είναι παραπάνω.

## IMG 9: το σχήμα έχει για σημείο/άξονα το γράμμα R (το κείμενο λέει P), ο χρωματισμός δεν είναι συνεπής (γκρι κομμάτια, γειτονικά κομμάτια με ίδιο χρώμα) και τα επίπεδα δεν φαίνονται καθαρά. Χρειάζεται νέο σχήμα: σφαίρα, σημείο P εκτός κέντρου, κατακόρυφη ευθεία, τέσσερα επίπεδα ανά 45° που την περιέχουν και ένα οριζόντιο, με εναλλασσόμενα χρώματα. Το κείμενο μετά τις διορθώσεις στέκει και χωρίς την εικόνα.

## UNVERIFIED
- #4: η εικόνα μοιάζει να προέρχεται από την ταινία «Zorns Lemma» του Hollis Frampton (1970, με τον Robert Huot, en.wikipedia.org/wiki/Zorns_Lemma). Η ταινία υπάρχει, αλλά η προέλευση της συγκεκριμένης εικόνας δεν επιβεβαιώθηκε, γι' αυτό δεν γράφτηκε στο κείμενο.

## NOTES
- #7: καλύπτει το ίδιο θέμα με τη th1 #1 (1211200930644113314) πολύ συντομότερα. Κρατήθηκε ως εξήγηση με απλά λόγια· αν θέλετε λιγότερες αναρτήσεις για τον Gödel, είναι η πρώτη υποψήφια για διαγραφή.
- #6 είναι βίντεο, η th1 #1 κείμενο: διαφορετικό περιεχόμενο.
- #1 και #20: διαφορετικό μέσο (podcast του Plus/Cambridge, αντίστοιχα BBC)· η th8 #42 έχει μόνο βίντεο YouTube. Όχι διπλές.
- #2 και th2 #4: επίπεδο και μία διάσταση. Διαφορετικές.
- #12 και οι αναρτήσεις για τα τέσσερα χρώματα (th4 #10, th7 #42, 1678340798095692908 κ.ά.): διαφορετικό θεώρημα.
- #13 και 2552671356109489047 (Θ.Ε.Τ. στα ελληνικά): ίδιο θεώρημα, αλλά η #13 έχει την εφαρμογή με τις δύο «τηγανίτες».
- #8 και 1654057687705122047 (Congruent Number): εκεί υπάρχει μόνο ο ορισμός με το παράδειγμα 6.
- #16 και 2988831599807842490 (Μαθηματικά της αναδίπλωσης): εκεί το θεώρημα Kawasaki αναφέρεται σε μία φράση.
- Εκτός παρτίδας: η 1131390469654742310 (Erdős και καφές, 2025/06/paul-erdos.html) έχει ανέκδοτο με αυτούσιους διαλόγους χωρίς πηγή («17 κόκκοι καφέ ανά 100 ml … 3,14159 λεπτά»). Δεν ελέγχθηκε· αξίζει έλεγχο.
- #0: το PDF γράφει έτος 1961, η δημοσίευση είναι του 1962. Στο κείμενο μπήκε το 1962.
- #11: όλοι οι αριθμοί της εικόνας σωστοί. Η σφραγίδα κρύβει μέρος της τελευταίας γραμμής.
- #3: τα inline στυλ (κίτρινο φόντο #fce8b2, γραμματοσειρά Ubuntu / Walter Turncoat) είναι ξένα προς το θέμα· αν κρατηθεί η ανάρτηση, καλό είναι να αφαιρεθούν μαζικά.
- Και τα 6 PDF του theoremoftheday.org άνοιξαν κανονικά με WebFetch. Κανένα DEADLINK, κανένα DRAFT.

## TITLE 0: Θεώρημα του σταθερού γάμου (Gale–Shapley): Ταίριασμα χωρίς δυσαρεστημένα ζευγάρια
## TITLE 1: Τελευταίο Θεώρημα του Fermat: Η ανακοίνωση του Andrew Wiles το 1993 (podcast)
## TITLE 2: Θεώρημα του Helly στο επίπεδο: Όταν κάθε τρία κυρτά σύνολα έχουν κοινό σημείο
## TITLE 3: Θεώρημα του Barbier: Γιατί οι καμπύλες πλάτους w έχουν όλες περίμετρο πw
## TITLE 4: Λήμμα του Zorn: Τι λέει, η σχέση με το αξίωμα της επιλογής και δύο αστεία
## TITLE 5: «Μηχανή που μετατρέπει τον καφέ σε θεωρήματα»: Ποιος το είπε, ο Erdős ή ο Rényi;
## TITLE 6: Θεώρημα μη πληρότητας του Gödel: Μια εξήγηση σε 90 δευτερόλεπτα (βίντεο)
## TITLE 7: Θεωρήματα μη πληρότητας του Gödel με απλά λόγια: Αληθείς προτάσεις χωρίς απόδειξη
## TITLE 8: Θεώρημα του Tunnell: Ποιοι ακέραιοι είναι εμβαδά ορθογωνίων με ρητές πλευρές;
## TITLE 9: Θεώρημα του καλτσόνε: Σφαίρα σε 16 κομμάτια, ίσος όγκος για μαύρα και άσπρα
## TITLE 10: Τελευταίο Θεώρημα του Fermat με πίνακες 2×2: Μια λύση της A⁴ + B⁴ = C⁴
## TITLE 11: Θεώρημα του Pratt: Πώς πιστοποιούμε γρήγορα ότι ένας αριθμός είναι πρώτος
## TITLE 12: Θεώρημα των πέντε χρωμάτων: Κάθε επίπεδος χάρτης χρωματίζεται με το πολύ πέντε
## TITLE 13: Θεώρημα ενδιάμεσων τιμών: Μία ευθεία που κόβει στη μέση δύο σχήματα μαζί
## TITLE 14: Θεώρημα BEST: Πόσα κυκλώματα Euler έχει ένα κατευθυνόμενο γράφημα;
## TITLE 15: Θεώρημα της Cartwright: Πόσο μεγαλώνει μια αναλυτική συνάρτηση στον μοναδιαίο δίσκο
## TITLE 16: Θεώρημα του Kawasaki στο origami: Πότε ένα σχέδιο πτυχών διπλώνει επίπεδα;

## DESC
- 0: Διατύπωση του θεωρήματος Gale–Shapley για τον σταθερό γάμο και το βασικό βήμα του αλγορίθμου που βρίσκει το ταίριασμα.
- 1: Πώς ανακοίνωσε ο Andrew Wiles το 1993 την απόδειξη του Τελευταίου Θεωρήματος του Fermat, το λάθος που διορθώθηκε και ένα podcast.
- 2: Αν κάθε τρία από πεπερασμένα κυρτά σύνολα του επιπέδου έχουν κοινό σημείο, τότε έχουν όλα κοινό σημείο.
- 3: Κάθε καμπύλη σταθερού πλάτους έχει περίμετρο ίση με το πλάτος της επί π, όπως ο κύκλος και τα πολύγωνα Reuleaux.
- 4: Η διατύπωση του Λήμματος του Zorn, η ισοδυναμία με το αξίωμα της επιλογής και δύο μαθηματικά λογοπαίγνια.
- 5: Από πού προέρχεται η φράση ότι ο μαθηματικός μετατρέπει τον καφέ σε θεωρήματα και γιατί αποδίδεται συχνά στον Erdős.
- 6: Ένα βίντεο στα αγγλικά που εξηγεί σε 90 δευτερόλεπτα το θεώρημα μη πληρότητας του Gödel, με σύντομη διατύπωση στα ελληνικά.
- 7: Τι λένε με απλά λόγια το πρώτο και το δεύτερο θεώρημα μη πληρότητας του Gödel, με μια αναλογία από τα λεξικά.
- 8: Το κριτήριο του Tunnell για τους συμφωνούς αριθμούς, η σχέση με την εικασία Birch και Swinnerton-Dyer και παραδείγματα για το 5 και το 26.
- 9: Το τρισδιάστατο ανάλογο του θεωρήματος της πίτσας: 16 κομμάτια μιας σφαίρας βάφονται εναλλάξ και οι δύο συνολικοί όγκοι είναι ίσοι.
- 10: Τρεις πίνακες 2×2 με ακέραια στοιχεία ικανοποιούν τη σχέση A⁴ + B⁴ = C⁴, και εξηγείται από πού προκύπτει το παράδειγμα.
- 11: Το θεώρημα του Pratt και το πιστοποιητικό του πρώτου αριθμού 2444789759 με βάση το κριτήριο του Lucas.
- 12: Το θεώρημα των πέντε χρωμάτων του Heawood (1890), η σχέση με τα τέσσερα χρώματα και ένας χάρτης ως παράδειγμα.
- 13: Διατύπωση του θεωρήματος ενδιάμεσων τιμών και εφαρμογή του στη διχοτόμηση δύο εμβαδών με μία ευθεία.
- 14: Ο τύπος του θεωρήματος BEST για το πλήθος των κυκλωμάτων Euler και ένα παράδειγμα με 7 κορυφές και 544 κυκλώματα.
- 15: Το φράγμα της Mary Cartwright για αναλυτικές συναρτήσεις που παίρνουν κάθε τιμή το πολύ p φορές στον μοναδιαίο δίσκο.
- 16: Το θεώρημα του Kawasaki για το επίπεδο δίπλωμα χαρτιού: τα εναλλασσόμενα αθροίσματα γωνιών είναι 180°, με παράδειγμα τον γερανό.
