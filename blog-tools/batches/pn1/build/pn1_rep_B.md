# pn1 group B: posts 17–33

## 17 — 31, 331, 3331…
OLD:
```
\[a_n=3(10+10^2+\cdots+10^n)+1=\frac{10^{n+1}-7}{3}.\]
```
NEW:
```
\[\begin{aligned}
a_n&=3(10+\cdots+10^n)+1\\
&=\frac{10^{n+1}-7}{3}.
\end{aligned}\]
```
Evidence: Layout: split for a 390 px phone. Checked for n = 1…8: (10^(n+1)−7)/3 equals the written number.

OLD:
```
Για \(n=8\), όμως, παίρνουμε τον σύνθετο αριθμό της παραπάνω παραγοντοποίησης.</p>
```
NEW:
```
Για \(n=8\), όμως, παίρνουμε τον σύνθετο αριθμό της παραπάνω παραγοντοποίησης.</p>

  <p>Το μοτίβο χαλάει, αλλά οι πρώτοι δεν εξαφανίζονται: μέχρι το \(n=150\) ο \(a_n\) είναι πρώτος ακόμη για \(n=17,\) \(39,\) \(49,\) \(59,\) \(77,\) \(100\) και \(150\).</p>
```
Evidence: Own addition, computed: PARI isprime (proof) on (10^(n+1)−7)/3, n = 1…150 → [1, 2, 3, 4, 5, 6, 7, 17, 39, 49, 59, 77, 100, 150]. 333333331 = 17·19607843, both prime (sympy).

OLD:
```
<script>
  MathJax={tex:{inlineMath:[["\\(","\\)"]],displayMath:[["\\[","\\]"]]}};
</script>
<script async="" src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
```
NEW:
```

```
Evidence: Technical residue: a second MathJax configuration and loader inside the post; the theme already loads MathJax.

OLD:
```
\[333\,333\,331=17\times19\,607\,843.\]
```
NEW:
```
\[\begin{aligned}
333\,333\,331&=\\
17&\times19\,607\,843.
\end{aligned}\]
```
Evidence: Layout: at 22 px inside the box the line overflowed a 390 px phone (measured in Chromium). 17·19607843 = 333333331.

## 18 — Πιθανός πρώτος, ρεκόρ
OLD:
```
alt="εικόνα δύο φωτεινών στηλών αριθμών δίπλα-δίπλα που αναπαριστούν πλήθος ψηφίων, η μία μέτρια και η άλλη πολύ ψηλότερη, με αχνό τρόπαιο να ξεθωριάζει από τη μικρότερη στήλη προς τη μεγαλύτερη"
```
NEW:
```
alt="Δύο φωτεινές στήλες, μια χαμηλή για το παλιό ρεκόρ και μια ψηλή για το νέο, με ένα τρόπαιο ανάμεσά τους"
```
Evidence: Alt text began with a lower-case fragment.

OLD:
```
κυρίως το <strong>Μικρό Θεώρημα του Fermat</strong>. ΄</p>
```
NEW:
```
όπως αυτή του <strong>Μικρού Θεωρήματος του Fermat</strong>. Διαφέρει από τον <strong>αποδεδειγμένο</strong> πρώτο: κάποιοι σύνθετοι περνούν επίσης τέτοιους ελέγχους, αν και πολύ σπάνια.</p>
```
Evidence: Stray «΄» removed. PRP Records (primenumbers.net/prptop): «A PRP is a probable prime number, a number that nobody knows how to prove or disprove its primality.»

OLD:
```
Η ιδιότητα αυτή σχετίζεται στενά με την κρυπτογραφία, όπου η αναζήτηση τεράστιων πρώτων αριθμών είναι κεντρικής σημασίας.
```
NEW:
```
Τέτοιοι γρήγοροι έλεγχοι χρησιμοποιούνται και στην κρυπτογραφία, για πρώτους με μερικές εκατοντάδες ψηφία. Οι γίγαντες αυτής της ανάρτησης δεν έχουν πρακτική χρήση· είναι υπόθεση ρεκόρ.
```
Evidence: Overstated: cryptography does not use primes of 10^5 digits or more (a 2048-bit RSA prime factor has 309 digits: 1024·log10 2 = 308.25).

OLD:
```
Στο ιστολόγιο gaussianos.com είχε αναφερθεί, σε παλαιότερο άρθρο, η ανακάλυψη ενός πιθανού πρώτου 339.333 ψηφίων από τον Boris Yavorsky, γνωστό εκείνη την εποχή ως τον μεγαλύτερο γνωστό πιθανό πρώτο αριθμό.&nbsp;</p>
```
NEW:
```
Τον Δεκέμβριο του 2006 στην κορυφή του καταλόγου των πιθανών πρώτων βρισκόταν ένας αριθμός 339.333 ψηφίων, που τον είχε βρει ο Borys Jaworski:</p>
\[\frac{2^{1127239}+2^{563620}+1}{5}\]

```
Evidence: microsiervos.com, 6 December 2006 (/archivo/ciencia/nuevo-primo-probable.html): «El número (2^1127239+2^563620+1)/5 tiene 339.333 dígitos y probablemente es primo … Lo ha descubierto Borys Jaworski y encabeza la lista de Primos Probables». The name in the post was a transliteration of Jaworski. Computed: the sum is divisible by 5 and the quotient has 339333 digits.

OLD:
```
Ελέγξαμε το τρέχον καθεστώς: σήμερα, το πραγματικό ρεκόρ είναι τεράστια πια απόσταση μπροστά. Ο μεγαλύτερος γνωστός πιθανός πρώτος είναι ο
```
NEW:
```
Το ρεκόρ αυτό έχει μείνει πολύ πίσω. Ως τον Δεκέμβριο του 2026 ο μεγαλύτερος γνωστός πιθανός πρώτος είναι ο
```
Evidence: Clumsy sentence, date added. PRP Records list fetched 26 Dec 2026: «1 (10^8177207-1)/9 8177207 Ryan Propper + Sergey Batalov 05/2021».

OLD:
```
<p>Επαληθεύσαμε: αυτός ο σύγχρονος αριθμός είναι περίπου <strong>24 φορές μεγαλύτερος</strong> από τον παλαιότερο αριθμό των 339.333 ψηφίων — μια υπενθύμιση για το πόσο γρήγορα «παλιώνουν» τα ρεκόρ σε αυτόν τον τομέα, χάρη στη συνεχή πρόοδο υπολογιστικής ισχύος και αλγορίθμων δοκιμής πρωτότητας.</p>
```
NEW:
```
<p>Ο αριθμός αυτός έχει περίπου <strong>24 φορές περισσότερα ψηφία</strong> από τον παλιό. Ως προς το μέγεθος η διαφορά είναι ασύλληπτη: ο λόγος των δύο αριθμών έχει και ο ίδιος πάνω από 7,8 εκατομμύρια ψηφία.</p>
<p>Ο μεγαλύτερος γνωστός <em>αποδεδειγμένος</em> πρώτος είναι ακόμη μεγαλύτερος: ο \(2^{136279841}-1\), με 41.024.320 ψηφία. Για τους αριθμούς αυτής της μορφής υπάρχει ειδικό, γρήγορο κριτήριο· για τους αριθμούς με άσους δεν υπάρχει κάτι ανάλογο.</p>
```
Evidence: Error: the number of digits is 24 times larger (8177207/339333 = 24.0979), not the number. 8177207 − 339333 = 7837874 digits for the ratio. Proven record: t5k.org/largest.html rank 1 «2^136279841-1 41024320 2024»; Lucas–Lehmer test: mersenne.org press release.

## 19 — Πλέγμα 22 emirps
OLD:
```
alt="Μινιμαλιστική επιστημονική εικονογράφηση σε κυανούς και ιώδεις τόνους που απεικονίζει έναν φωτεινό πλέγμα αριθμών 10x10. Διαγώνιες, γραμμές και στήλες αναδεικνύονται από απαλό φως υποδηλώνοντας μαθηματική δομή, ενώ στο κέντρο των διαγωνίων εκπέμπει απαλά το λογότυπο του eisatopon.gr."
```
NEW:
```
alt="Διακοσμητική εικόνα: φωτεινό πλέγμα 10×10 με τονισμένες διαγωνίους (τα ψηφία δεν είναι του αριθμού της ανάρτησης)"
```
Evidence: Image 19_00 viewed: its digits are 0234567890 / 1287632502 / …, not those of the prime.

OLD:
```
🔢 Ένας αριθμός, τρεις φορές αντιστρέψιμος
```
NEW:
```
Πρώτος και από την ανάποδη
```
Evidence: «τρεις φορές αντιστρέψιμος» corresponds to nothing in the text.

OLD:
```
\(3139971973786634711391448651577269485891759419122938744591877656925789747974914319422889611373939731\)
```
NEW:
```
<span style="font-family: monospace; word-break: break-all;">3139971973 7866347113 9144865157 7269485891 7594191229 3874459187 7656925789 7479749143 1942288961 1373939731</span>
```
Evidence: 100 digits in one unbreakable formula. The ten groups are generated by script from the same string; PARI isprime (proof): the number and its reverse are both prime, 100 digits.

OLD:
```
σε ένα πλέγμα 10×10:</p>
```
NEW:
```
σε ένα πλέγμα 10×10:</p>
<div style="font-family: monospace; font-size: 18px; letter-spacing: 4px; line-height: 1.5; text-align: center;">3139971973<br />7866347113<br />9144865157<br />7269485891<br />7594191229<br />3874459187<br />7656925789<br />7479749143<br />1942288961<br />1373939731</div>
```
Evidence: The colon announced a grid that was not there (the picture shows other digits). Rows as at https://t5k.org/curios/cpage/5714.html : 3139971973 7866347113 9144865157 7269485891 7594191229 3874459187 7656925789 7479749143 1942288961 1373939731.

OLD:
```
<strong>Και οι 22, χωρίς καμία εξαίρεση, είναι οι ίδιοι αντιστρέψιμοι πρώτοι</strong> — πρώτοι τόσο διαβασμένοι κανονικά όσο και ανάποδα.
```
NEW:
```
<strong>Και οι 22 είναι αντιστρέψιμοι πρώτοι</strong>, δηλαδή πρώτοι και κανονικά και ανάποδα, και όλοι διαφορετικοί μεταξύ τους.
```
Evidence: «οι ίδιοι» reads as «the same primes». Computed: 22 numbers prime with prime reverses, all 22 distinct; with the reverses 44 distinct primes. Prime Curios: «All rows, columns, and main diagonals are distinct reversible primes».

OLD:
```
Αυτή η εντυπωσιακή κατασκευή ανακαλύφθηκε από τον Δανό μαθηματικό ερασιτέχνη <strong>J. K. Andersen</strong>, στις 17 Απριλίου 2003, ως λύση στο «Puzzle 216: Primes in a Square Array» του ιστότοπου primepuzzles.net, του Carlos Rivera — μια πρόκληση για την κατασκευή πλεγμάτων όπου γραμμές, στήλες και διαγώνιοι σχηματίζουν όλες ξεχωριστούς πρώτους αριθμούς.&nbsp;</p>
```
NEW:
```
Την κατασκευή αυτή τη βρήκε ο <strong>Jens Kruse Andersen</strong>, γνωστός κυνηγός μεγάλων πρώτων αριθμών. Δημοσιεύτηκε στη συλλογή Prime Curios! του ιστότοπου PrimePages τον Μάιο του 2003.</p>
```
Evidence: https://t5k.org/curios/cpage/5714.html : «[ Andersen ] Submitted: 2003-05-02». The date 17 April 2003, «Puzzle 216» and «Danish amateur» could not be confirmed (primepuzzles.net/puzz_216 answers with a bot check).

OLD:
```
Η εκδοχή του Andersen πρόσθεσε την επιπλέον, ασυνήθιστη απαίτηση: όλοι οι 22 αριθμοί να είναι όχι απλώς πρώτοι, αλλά αντιστρέψιμοι πρώτοι. Ο αριθμός παραμένει δημοφιλής μέχρι σήμερα στην κοινότητα ψυχαγωγικών μαθηματικών — αναδημοσιεύτηκε πρόσφατα, τον Σεπτέμβριο του 2026, από τον γνωστό συγγραφέα μαθηματικών Cliff Pickover.</p>
```
NEW:
```
Αφού και ο ανάστροφος του 100ψήφιου είναι πρώτος, το ίδιο πλέγμα διαβασμένο από το τέλος προς την αρχή δίνει έναν δεύτερο τέτοιο αριθμό.</p>
```
Evidence: The statements about an extra condition by Andersen and a repost by Pickover in September 2026 have no source. Prime Curios, same page: «This means the reverse 100-digit prime could have been submitted instead!»

## 20 — Conway, 14 κλάσματα
OLD:
```
\[ \frac{17}{91},\ \frac{78}{85},\ \frac{19}{51},\ \frac{23}{38},\ \frac{29}{33},\ \frac{77}{29},\ \frac{95}{23},\ \frac{77}{19},\ \frac{1}{17},\ \frac{11}{13},\ \frac{13}{11},\ \frac{15}{14},\ \frac{15}{2},\ \frac{55}{1} \]
```
NEW:
```
\[\begin{gathered}
\frac{17}{91},\ \frac{78}{85},\ \frac{19}{51},\ \frac{23}{38},\ \frac{29}{33},\ \frac{77}{29},\ \frac{95}{23},\\
\frac{77}{19},\ \frac{1}{17},\ \frac{11}{13},\ \frac{13}{11},\ \frac{15}{14},\ \frac{15}{2},\ \frac{55}{1}
\end{gathered}\]
```
Evidence: Layout: 14 fractions on one line do not fit a phone; same list in two lines. The list was run by script and agrees with Conway’s variant in Wikipedia «FRACTRAN».

OLD:
```
Σημειώστε κάθε φορά που προκύπτει δύναμη του 2.</p>
```
NEW:
```
Σημειώστε κάθε φορά που προκύπτει δύναμη του 2. Για παράδειγμα, από το 2 το πρώτο κλάσμα που δίνει ακέραιο είναι το 15/2, άρα πάμε στο 15. Από το 15 μόνο το 55/1 δίνει ακέραιο, άρα πάμε στο 825.</p>
```
Evidence: Worked first steps added. Computed: 2 → 15 → 825; futilitycloset.com/2010/06/27: «(It’s 15/2.)».

OLD:
```
Εκτελέσαμε τον αλγόριθμο πλήρως, και τα αποτελέσματα ταιριάζουν ακριβώς: η πρώτη δύναμη
```
NEW:
```
Τρέξαμε τον αλγόριθμο σε υπολογιστή. Η πρώτη δύναμη
```
Evidence: The algorithm never ends, so it cannot be run «πλήρως». Own run: (step, exponent) = (19,2) (69,3) (280,5) (707,7) (2363,11) (3876,13) (8068,17) (11319,19).

OLD:
```
στο βήμα 280 — περίπου 200 βήματα μετά
```
NEW:
```
στο βήμα 280, δηλαδή 211 βήματα μετά
```
Evidence: 280 − 69 = 211.

OLD:
```
Το μοτίβο είναι αδιάψευστο: 2, 3, 5, 7, 11, 13 — οι εκθέτες που εμφανίζονται είναι, με τη σειρά, ακριβώς οι πρώτοι αριθμοί, ένας προς έναν, χωρίς καμία εξαίρεση.
```
NEW:
```
Οι εκθέτες που εμφανίζονται είναι 2, 3, 5, 7, 11, 13, … Αυτό δεν είναι σύμπτωση που απλώς παρατηρήθηκε: τα κλάσματα εκτελούν μεταμφιεσμένες διαιρέσεις, ελέγχουν κάθε αριθμό με τη σειρά και αφήνουν δύναμη του 2 μόνο όταν ο αριθμός είναι πρώτος. Έτσι προκύπτουν όλοι οι πρώτοι, στη σωστή σειρά.
```
Evidence: Six cases are not «irrefutable»; the reason is the construction. Wikipedia «FRACTRAN»: «Conway’s prime generating algorithm above is essentially a quotient and remainder algorithm within two loops … the algorithm tries to divide n+1 by each number from n down to 1».

OLD:
```
«την ικανότητα να παράγουν μια άπειρη γκάμα πρώτων αριθμών, ακόμη κι εκείνων που κανείς δεν γνωρίζει ακόμη»
```
NEW:
```
«την ικανότητα να παράγουν άπειρους πρώτους αριθμούς, ακόμη κι εκείνους που κανείς δεν γνωρίζει ακόμη»
```
Evidence: Quote traced: futilitycloset.com «Conway’s Prime-Producing Machine» (27 June 2010): “these fourteen fractions alone have it in them to produce an infinity of primes, even those that no one yet knows about,” writes Dominic Olivastro.

## 21 — M136279841
OLD:
```
alt="Έκφραση 2 εις την 136279841 μείον 1 σε μεγάλα γαλάζια προς λευκά γράμματα, φόντο βαθύ μπλε διαστημικό με αστέρια και νεφελώματα σε κυανό και μωβ, ίδια διάταξη ψηφίων με το αρχικό, χωρίς αντικείμενα"
```
NEW:
```
alt="Ο αριθμός 2 εις την 136279841 μείον 1 σε έναστρο φόντο"
```
Evidence: Image-prompt residue in the alt text.

OLD:
```
Και μετά, η έκρηξη:</p>
```
NEW:
```
Και μετά:</p>
```
Evidence: Hype.

OLD:
```
Διαιρείται μόνο με το 1 και με τον εαυτό του.</p>
```
NEW:
```
Διαιρείται μόνο με το 1 και με τον εαυτό του. Ως τον Δεκέμβριο του 2026 παραμένει ο μεγαλύτερος γνωστός πρώτος αριθμός.</p>
```
Evidence: t5k.org/largest.html fetched 26 Dec 2026: rank 1 «2^136279841-1 41024320 MP1 2024 Mersenne 52?», rank 2 «2^82589933-1». mersenne.org/primes lists 52 primes, the last one the same.

OLD:
```
Η προηγούμενη κάτοχος του ρεκόρ, που βρέθηκε το 2018, είχε 24.862.048 ψηφία. Ο νέος αριθμός είναι <strong>16 εκατομμύρια ψηφία μεγαλύτερος</strong>.
```
NEW:
```
Ο προηγούμενος κάτοχος του ρεκόρ, που βρέθηκε το 2018, είχε 24.862.048 ψηφία. Ο νέος έχει πάνω από <strong>16 εκατομμύρια ψηφία περισσότερα</strong>.
```
Evidence: Grammar and wording. 41024320 − 24862048 = 16162272; digit counts recomputed with mpmath.

OLD:
```
έναν 36χρονο μηχανικό λογισμικού από
```
NEW:
```
έναν 36χρονο ερευνητή από
```
Evidence: mersenne.org press release: «Luke Durant, a 36 year-old researcher and former NVIDIA employee», «from San Jose, California».

OLD:
```
Η ανακάλυψη έγινε στις <strong>12 Οκτωβρίου 2024</strong>. Μια GPU
```
NEW:
```
Στις <strong>11 Οκτωβρίου 2024</strong> μια GPU
```
Evidence: Press release: «On October 11, an NVIDIA A100 GPU in Dublin, Ireland, reported that M136279841 is probably prime. On October 12, an NVIDIA H100 in San Antonio, Texas, USA, confirmed primality with a Lucas-Lehmer test.»

OLD:
```
Την επόμενη μέρα, μια NVIDIA H100 στο Σαν Αντόνιο του Τέξας επιβεβαίωσε την πρωτοτυπία του, με το αυστηρότερο τεστ Lucas-Lehmer.
```
NEW:
```
Την επόμενη μέρα, στις <strong>12 Οκτωβρίου</strong>, μια NVIDIA H100 στο Σαν Αντόνιο του Τέξας απέδειξε ότι είναι πρώτος, με το τεστ Lucas–Lehmer. Αυτή είναι και η επίσημη ημερομηνία της ανακάλυψης. Το λογισμικό GpuOwl, που έκανε δυνατή την αναζήτηση με GPU, το είχε γράψει ο Mihai Preda.
```
Evidence: «πρωτοτυπία» means originality. Same press release: «We have chosen the Lucas-Lehmer date»; «Mihai Preda … wrote the GpuOwl program to test Mersenne numbers for primality».

OLD:
```
η μαθηματική απόδειξη ότι δεν υπάρχουν άλλοι πρώτοι Mersenne ανάμεσα σε αυτούς που γνωρίζουμε έχει επιβεβαιωθεί <strong>μόνο μέχρι τον 48ο</strong> (τον \(M_{57885161}\), που βρέθηκε το 2013).</p>
```
NEW:
```
δεν ξέρουμε ακόμη αν είναι ο 52ος και κατά σειρά μεγέθους. Ως τον Δεκέμβριο του 2026 έχουν ελεγχθεί δύο φορές όλοι οι εκθέτες <strong>μέχρι και τον 51ο</strong>, τον \(M_{82589933}\) του 2018.</p>
```
Evidence: Outdated. mersenne.org/report_milestones (updated 2026-12-26 06:15 UTC): «All exponents below 84 535 393 have been tested and verified. All exponents below 143 192 669 have been tested at least once»; M82589933 is listed as M51, M136279841 as M52* «not yet proven to be the 52nd Mersenne prime».

OLD:
```
Οι πρώτοι από τον 49ο έως τον 52ο έχουν βρεθεί, αλλά δεν έχει αποδειχθεί ακόμη ότι δεν «κρύβεται» κάποιος άλλος πρώτος Mersenne ανάμεσά τους.
```
NEW:
```
Ανάμεσα στον 51ο και στον νέο αριθμό όλοι οι εκθέτες έχουν δοκιμαστεί μία φορά, χωρίς να βρεθεί άλλος πρώτος. Μένει να τελειώσει ο δεύτερος έλεγχος, για να αποκλειστεί κάποιο λάθος.
```
Evidence: Same milestone page: 136279841 < 143192669 (tested once), > 84535393 (double check not finished).

## 22 — Τι είναι οι πρώτοι
OLD:
```
να γραφεί με <strong>μοναδικό τρόπο</strong> ως γινόμενο πρώτων αριθμών.
```
NEW:
```
να γραφεί με <strong>μοναδικό τρόπο</strong> ως γινόμενο πρώτων αριθμών, αν δεν μας ενδιαφέρει η σειρά των παραγόντων. Αν μετρούσαμε και το 1 για πρώτο, η μοναδικότητα θα χανόταν: 6 = 2 · 3 = 1 · 2 · 3 = 1 · 1 · 2 · 3.
```
Evidence: Precision: the factorisation is unique up to order (Wikipedia «Fundamental theorem of arithmetic»); the text said that the convention «allows» the theorem without saying why.

OLD:
```
(αποδείχθηκε τον 19ο αιώνα) περιγράφει την πυκνότητα των πρώτων καθώς μεγαλώνουν.
```
NEW:
```
(αποδείχθηκε το 1896) περιγράφει πόσο αραιώνουν οι πρώτοι: κοντά στον αριθμό \(n\) περίπου ένας στους \(\ln n\) είναι πρώτος.
```
Evidence: Hadamard and de la Vallée Poussin, 1896 (MathWorld «Prime Number Theorem»). Made concrete.

OLD:
```
<strong>Το μεγαλύτερο γνωστό πρώτο:</strong> Από τον Οκτώβριο του 2024, το μεγαλύτερο γνωστό πρώτο είναι ο αριθμός Μερσέν
```
NEW:
```
<strong>Ο μεγαλύτερος γνωστός πρώτος:</strong> Από τον Οκτώβριο του 2024 έως και τον Δεκέμβριο του 2026, ο μεγαλύτερος γνωστός πρώτος είναι ο αριθμός Μερσέν
```
Evidence: Grammar (πρώτος αριθμός is masculine) and date. t5k.org/largest.html, 26 Dec 2026: rank 1 is 2^136279841−1, 41024320 digits.

OLD:
```
Παρά την πρόοδο, πολλά <strong>ανοιχτά προβλήματα</strong> παραμένουν:
```
NEW:
```
Δύο από τα πιο γνωστά <strong>προβλήματα</strong> για τους πρώτους παραμένουν ανοιχτά, ενώ σε ένα τρίτο υπήρξε μεγάλη εξέλιξη το 2026:
```
Evidence: MathWorld (fetched 26 Dec 2026), «Goldbach Conjecture»: «It remains open»; «Twin Prime Conjecture»: only polynomial analogues proved; Riemann: see the edit below.

OLD:
```
Υπάρχουν άπειρες ζεύγη πρώτων
```
NEW:
```
Υπάρχουν άπειρα ζεύγη πρώτων
```
Evidence: Grammar.

OLD:
```
Μία από τις σημαντικότερες ανεπίλυτες υποθέσεις, που σχετίζεται με την κατανομή των πρώτων.
```
NEW:
```
Σχετίζεται με το πόσο ομαλά κατανέμονται οι πρώτοι και έμεινε ανοιχτή από το 1859. Τον Νοέμβριο του 2026 δημοσιεύτηκε απόδειξή της, γραμμένη στη γλώσσα Lean και ελεγμένη από υπολογιστή· η αξιολόγησή της για το βραβείο του Ινστιτούτου Clay συνεχίζεται.
```
Evidence: MathWorld «Riemann Hypothesis» (26 Dec 2026): «Levent Alpöge (2026a) proved the Riemann hypothesis working with Anthropic’s Claude and released the proof in Lean on November 20, 2026. Lean’s kernel and independently implemented proof checkers accepted the formal proof … The Clay Mathematics Institute (2026) acknowledged the formal verification … Its prize evaluation continues».

## 23 — Fermat, 100895598169
OLD:
```
alt="A 17th-century scholar's writing desk illuminated by candlelight, an aged parchment letter covered in handwritten mathematical calculations and large numbers, a quill pen resting beside an inkwell, faint geometric diagrams and number sequences visible on scattered papers, warm sepia and amber tones, dramatic chiaroscuro lighting in the style of Baroque painting, atmosphere of quiet intellectual discovery, highly detailed, painterly texture, no visible human face."
```
NEW:
```
alt="Γραφείο λογίου του 17ου αιώνα με κερί, πένα και χειρόγραφο γεμάτο υπολογισμούς"
```
Evidence: English image prompt in the alt text.

OLD:
```
Ο <strong>Marin Mersenne</strong> έγραψε κάποτε στον <strong>Pierre de Fermat</strong> ρωτώντας αν ο αριθμός <strong>100.895.598.169</strong> είναι πρώτος. Ο Fermat απάντησε σχεδόν αμέσως ότι δεν είναι — είναι
```
NEW:
```
Ο <strong>Marin Mersenne</strong> ρώτησε τον <strong>Pierre de Fermat</strong> αν ο αριθμός <strong>100.895.598.169</strong> είναι πρώτος και ζήτησε μια μέθοδο που να το βρίσκει μέσα σε μία ημέρα. Ο Fermat απάντησε ότι δεν είναι πρώτος: είναι
```
Evidence: Text of the letter in É. Lucas, Récréations mathématiques II (t5k.org/mersenne/LukeMirror/lit/lit_068s.htm): «You ask whether the number 100 895 598 169 is prime or not, and for a method to discover, within one day, whether it is prime or composite … is the product of these two primes 898 423 and 112 303». Nothing about seconds or an immediate reply.

OLD:
```
 Επαληθεύσαμε τον υπολογισμό: είναι απολύτως σωστός.</p>
```
NEW:
```
 Ο υπολογισμός είναι σωστός.</p>
```
Evidence: AI residue. 898423·112303 = 100895598169, both prime (sympy).

OLD:
```
Το ανέκδοτο συχνά αφηγείται ως ένα άλυτο μυστήριο — πώς
```
NEW:
```
Η ιστορία συχνά παρουσιάζεται ως άλυτο μυστήριο: πώς
```
Evidence: Language («το ανέκδοτο αφηγείται»).

OLD:
```
🔓 Το μυστήριο έχει, στην πραγματικότητα, λύση
```
NEW:
```
Τι ξέρουμε και τι όχι
```
Evidence: Wrong heading, see next edits.

OLD:
```
Παρά τη δημοφιλή αφήγηση ότι «κανείς δεν ξέρει» πώς το έκανε, οι ιστορικοί των μαθηματικών γνωρίζουν πράγματι την απάντηση — και μάλιστα με μεγάλη ακρίβεια: σε επιστολή του προς τον Mersenne, χρονολογημένη στις
```
NEW:
```
Η απάντηση σώζεται σε επιστολή του Fermat προς τον Mersenne, με ημερομηνία
```
Evidence: False claim: the letter of 7 April 1643, quoted in full by Lucas (URL above), gives only the two factors, no method. futilitycloset.com «Witchcraft» (21 Sept 2007): «To this day, no one knows how he knew this.»

OLD:
```
, ο ίδιος ο Fermat περιέγραψε τη μέθοδο που χρησιμοποίησε, ακριβώς πάνω σε αυτό το παράδειγμα. Είναι η τεχνική που είναι σήμερα γνωστή ως <strong>«μέθοδος παραγοντοποίησης του Fermat»</strong>.</p>
```
NEW:
```
. Δίνει τους δύο παράγοντες, αλλά δεν λέει πώς τους βρήκε. Την ίδια χρονιά ο Fermat περιέγραψε μια μέθοδο με άλλο παράδειγμα, τον 2.027.651.281 = 44.021 · 46.061. Είναι η τεχνική που σήμερα λέγεται <strong>«μέθοδος παραγοντοποίησης του Fermat»</strong>.</p>
```
Evidence: Prime Curios 2027651281 (t5k.org/curios/cpage/50015.html): «In 1643, Pierre de Fermat in a letter to Marin Mersenne, revealed the algorithm to factorize odd numbers by writing them as a difference of two squares. He presented his method for the number 2027651281 = 44021 x 46061 … in just 12 iterations.» Recomputed: product right, 12 trials.

OLD:
```
 — κάτι που ίσχυε στην περίπτωση των 898.423 και 112.303.</p>
```
NEW:
```
.</p>
<p>Στον αριθμό του Mersenne όμως αυτό δεν ισχύει: ο ένας παράγοντας είναι σχεδόν οκταπλάσιος του άλλου και η απλή μέθοδος θα ήθελε 187.723 δοκιμές. Υπάρχει μια πιο κρυφή σχέση: 898.423 = 8 · 112.303 − 1. Γι’ αυτό ο 32N + 1 είναι τέλειο τετράγωνο, το 1.796.847², και όποιος τον δοκιμάσει βρίσκει αμέσως τους παράγοντες. Αν ο Fermat το είχε προσέξει ή αν ακολούθησε άλλον δρόμο, δεν το γνωρίζουμε.</p>
```
Evidence: Computed: floor(sqrt N) = 317640, a = (898423+112303)/2 = 505363, so 505363 − 317640 = 187723 trials; 898424 = 8·112303; 32N+1 = 1796847² (python, exact). The factors are not «relatively close».

OLD:
```
Αποτελεί τη βάση πάνω στην οποία χτίστηκαν πολύ πιο σύγχρονες
```
NEW:
```
Η ιδέα της διαφοράς τετραγώνων βρίσκεται πίσω και από πολύ πιο σύγχρονες
```
Evidence: Precision: quadratic sieve and number field sieve look for a² ≡ b² (mod N) (MathWorld «Quadratic Sieve»).

## 25 — n²+n+41
OLD:
```
alt="🔢 Το Έξυπνο Πολυώνυμο του Euler που Σχεδόν Παράγει Μόνο Πρώτους!"
```
NEW:
```
alt="Ο Euler μπροστά σε μια φανταστική μηχανή που βγάζει τους πρώτους 41, 43, 47, 53, 61, 71"
```
Evidence: Image 25_00 viewed.

OLD:
```
και κάθε φορά, ο νέος αριθμός είναι πρώτος:
```
NEW:
```
και, μέχρι τον 40ό όρο, κάθε νέος αριθμός είναι πρώτος:
```
Evidence: «κάθε φορά» is false: the 41st term is 1681 = 41². Computed: n²+n+41 is composite for n = 40, 41, 44, 49, 56 (n < 60).

OLD:
```
Άρα ο n-οστός όρος της ακολουθίας είναι:
```
NEW:
```
Άρα ο όρος με δείκτη n (ξεκινώντας από n = 0) είναι:
```
Evidence: f(0) = 41 is the first term, so f(n) is not the n-th.

OLD:
```
Δεν είναι τυχαίο — για n = 40, κάθε όρος του τύπου γίνεται πολλαπλάσιο του 41, οπότε το αποτέλεσμα δεν μπορεί ποτέ να είναι πρώτος. Το ίδιο ισχύει και για n = 41 (όπου f(41) = 41 × 43).
```
NEW:
```
Δεν είναι τυχαίο: για n = 40 το γινόμενο n(n+1) = 40 · 41 είναι πολλαπλάσιο του 41, άρα και το f(40). Το ίδιο ισχύει για n = 41, όπου f(41) = 41 · 43.
```
Evidence: Error: for n = 40 the terms 1600 and 40 are not multiples of 41, only their sum 40·41 is. f(41) = 1763 = 41·43.

OLD:
```
Κανένα πολυώνυμο δεύτερου βαθμού δεν μπορεί να παράγει πρώτους αριθμούς για πάντα — αλλά ελάχιστα φτάνουν τόσο μακριά όσο αυτό του Euler.
```
NEW:
```
Κανένα μη σταθερό πολυώνυμο με ακέραιους συντελεστές δεν δίνει πρώτους για πάντα. Στην οικογένεια n² + n + p, με p πρώτο, το 41 είναι το καλύτερο δυνατό: καμία άλλη τιμή του p δεν δίνει τόσο μεγάλη αρχική σειρά πρώτων.
```
Evidence: MathWorld «Lucky Number of Euler»: Heegner (1952), Stark (1967); «the longest initial run of prime values among these prime-generating polynomials has 40 terms, attained at [41]».

## 26 — Σπείρα Sacks
OLD:
```
Παρά την απλή τους διατύπωση, η κατανομή
```
NEW:
```
Παρά τον απλό ορισμό τους, η κατανομή
```
Evidence: Language.

OLD:
```
ο μαθηματικός <strong>Robert Sacks</strong>
```
NEW:
```
ο <strong>Robert Sacks</strong>
```
Evidence: Wikipedia «Ulam spiral»: «Robert Sacks devised a variant of the Ulam spiral in 1994»; no source calls him a mathematician.

OLD:
```
(Archimedean spiral).
</p>
```
NEW:
```
(Archimedean spiral), έτσι ώστε σε κάθε πλήρη στροφή να αντιστοιχεί ένα τέλειο τετράγωνο. Ο αριθμός \(n\) βρίσκεται σε απόσταση \(r=\sqrt{n}\) από το κέντρο και σε γωνία \(\theta=2\pi\sqrt{n}\). Γι’ αυτό τα τετράγωνα 0, 1, 4, 9, 16, … πέφτουν όλα πάνω στην ίδια οριζόντια ημιευθεία.
</p>
```
Evidence: The rule was missing. Wikipedia «Ulam spiral»: «spaced so that one perfect square occurs in each full rotation»; numberspiral.com: «arrange the spiral so all the perfect squares line up in a row on the right side»; Math::PlanePath::SacksSpiral: radius √N. For n = k²: θ = 2πk.

OLD:
```
<p>
Κάθε αριθμός αναπαρίσταται
```
NEW:
```
<p>
Στην εκδοχή της εικόνας κάθε αριθμός αναπαρίσταται
```
Evidence: In Sacks’ own pictures (numberspiral.com) the points are plain dots; the divisor discs belong to the version shown here.

OLD:
```
Έτσι, στη σπείρα του Sacks οι πρώτοι αριθμοί
```
NEW:
```
Έτσι, σε αυτή την εκδοχή οι πρώτοι αριθμοί
```
Evidence: As above.

OLD:
```
<strong>διαμέτρου 2</strong>.
</p>
```
NEW:
```
<strong>διαμέτρου 2</strong>, τους μικρότερους από όλους, αν εξαιρέσουμε το 1, που έχει έναν μόνο διαιρέτη.
</p>
```
Evidence: d(1) = 1, d(p) = 2, d(n) ≥ 3 for composite n.

OLD:
```
και καμπύλες που αποκαλύπτουν
κρυμμένες κανονικότητες στην κατανομή των αριθμών.
</p>
```
NEW:
```
και καμπύλες. Οι καμπύλες αυτές αντιστοιχούν σε τετραγωνικά πολυώνυμα. Μία από τις πιο πλούσιες σε πρώτους είναι του \(n^2+n+41\), του πολυωνύμου του Euler που δίνει πρώτους για \(n=0,1,\ldots,39\).
</p>
```
Evidence: numberspiral.com: «Numbers on the marked curve are of the form x²+x+41, the famous prime-generating formula discovered by Euler in 1772». Computed: prime for n = 0…39, f(40) = 41².

OLD:
```
Η οπτικοποίηση αυτή δείχνει ότι ακόμη και σε κάτι
φαινομενικά χαοτικό όπως οι πρώτοι αριθμοί,
υπάρχουν βαθιά μαθηματικά μοτίβα.
```
NEW:
```
Οι καμπύλες δεν προβλέπουν πού είναι ο επόμενος πρώτος.
Δείχνουν όμως ότι κάποια πολυώνυμα δίνουν
πρώτους πολύ πιο συχνά από άλλα.
```
Evidence: Overstated; replaced by what the picture shows.

OLD:
```
<p style="margin-top: 25px;">
Για περισσότερα μαθηματικά μοτίβα, παράδοξα και ιδέες,
επισκεφθείτε το <strong>EisatoponAI – Challenging Recreational Mathematics</strong>.
</p>
```
NEW:
```

```
Evidence: Self-advertising with no link, unrelated to the text.

## 27 — Μαγικό τετράγωνο πρώτων
OLD:
```
<img border="0" src=
```
NEW:
```
<img alt="Μαγικό τετράγωνο 3×3 σε κορνίζα: 67, 1, 43 / 13, 37, 61 / 31, 73, 7" border="0" src=
```
Evidence: Image had no alt text. Image 27_00 viewed: 67 1 43 / 13 37 61 / 31 73 7, all sums 111.

OLD:
```
αποτελείται αποκλειστικά από <strong data-end="249" data-start="215">διαφορετικούς πρώτους αριθμούς</strong>
```
NEW:
```
αποτελείται από οκτώ διαφορετικούς πρώτους αριθμούς <strong>και τον αριθμό 1</strong>
```
Evidence: Error: the picture contains 1, which is not a prime.

OLD:
```
, το μικρότερο δυνατό που μπορεί να επιτευχθεί σε τέτοιο τετράγωνο.</p>
```
NEW:
```
, το μικρότερο δυνατό όταν επιτρέπεται και το 1.</p>
<p>Σήμερα το 1 <strong>δεν</strong> θεωρείται πρώτος. Παλιότερα αρκετοί το μετρούσαν, και έτσι το τετράγωνο αυτό, που το περιέλαβε ο Dudeney στα προβλήματά του, πέρασε στην ιστορία ως «μαγικό τετράγωνο πρώτων». Με πραγματικούς πρώτους το μικρότερο δυνατό άθροισμα είναι <strong>177</strong>:</p>
<table style="border-collapse: collapse; font-size: 22px; margin: 16px auto; text-align: center;"><tbody>
<tr><td style="border: 1px solid #888; padding: 10px 16px;">17</td><td style="border: 1px solid #888; padding: 10px 16px;">113</td><td style="border: 1px solid #888; padding: 10px 16px;">47</td></tr>
<tr><td style="border: 1px solid #888; padding: 10px 16px;">89</td><td style="border: 1px solid #888; padding: 10px 16px;">59</td><td style="border: 1px solid #888; padding: 10px 16px;">29</td></tr>
<tr><td style="border: 1px solid #888; padding: 10px 16px;">71</td><td style="border: 1px solid #888; padding: 10px 16px;">5</td><td style="border: 1px solid #888; padding: 10px 16px;">101</td></tr>
</tbody></table>
<p>Σε κάθε μαγικό τετράγωνο 3×3 το κεντρικό κελί είναι το ένα τρίτο του αθροίσματος: 111 = 3 · 37 και 177 = 3 · 59.</p>
```
Evidence: MathWorld «Prime Magic Square»: «The prime magic square illustrated above contains a 1 and has the smallest possible magic constant 111 (OEIS A073473) when 1 is allowed. Dudeney (1970) included the square … The magic square illustrated above consists of primes only and has the smallest possible magic constant 177 (OEIS A024351)». Own exhaustive search: minimum 177 with primes, 111 with 1 allowed, each square unique up to symmetry; rows, columns, diagonals of the new table all 177, nine distinct primes.

OLD:
```
καθώς οι πρώτοι δεν ακολουθούν κανονικά αριθμητικά μοτίβα.
```
NEW:
```
γιατί οι εννέα αριθμοί πρέπει να σχηματίζουν τριάδες με ίσες διαφορές γύρω από το κέντρο: 5, 59, 113 ή 17, 59, 101.
```
Evidence: Vague claim replaced by the reason: opposite cells sum to twice the centre: 5+113 = 17+101 = 118 = 2·59.

OLD:
```
μπορούν να κρύβουν βαθιές μαθηματικές ιδέες.

```
NEW:
```
μπορούν να κρύβουν ενδιαφέρουσες μαθηματικές ιδέες.</p>

```
Evidence: Unclosed <p> before a <div> and hype.

OLD:
```
     Δες τον Κύβο του Ρούμπικ ▶
  </a>

</div>
```
NEW:
```
     Δες τον Κύβο του Ρούμπικ ▶
  </a>

</div></div>
```
Evidence: One <div> was never closed (4 opened, 3 closed). The link answers 200.

OLD:
```
🔢 Το μικρότερο μαγικό τετράγωνο πρώτων αριθμών 3×3</h2>
```
NEW:
```
Μαγικό τετράγωνο 3×3 με πρώτους αριθμούς</h2>
```
Evidence: The square of the picture is not the smallest one made of primes, see above.

## 28 — 82…1
OLD:
```
22212019181716151413121110987654321
</p>

<p>
Το αποτέλεσμα
```
NEW:
```
222120191817161514131211109876<br />
54321
</p>

<p>
Το αποτέλεσμα
```
Evidence: Layout: 35 digits in the last line overflow a phone, the others have 30. Script: the lines joined equal 82‖81‖…‖1, 155 digits.

OLD:
```
Ορίζουμε:
</p>

<p style="font-size: 1.3rem; text-align: center;">
\( N = \text{concatenate}(82, 81, 80, \ldots, 3, 2, 1) \)
</p>
```
NEW:
```
Ορίζουμε ως \(C(n)\) τον αριθμό που προκύπτει όταν γράψουμε ενωμένους τους αριθμούς \(n, n-1, \ldots, 2, 1\). Για παράδειγμα, \(C(5)=54321\) και \(C(12)=121110987654321\). Ο αριθμός μας είναι ο \(C(82)\).
</p>
```
Evidence: English word inside the formula and a line too wide for a phone. C(12) printed by script.

OLD:
```
Κι όμως, οι έλεγχοι πρώτου αριθμού (Miller–Rabin με πολλές βάσεις και Lucas probable prime tests) δείχνουν ότι:
```
NEW:
```
Κι όμως, δεν έχει κανέναν διαιρέτη εκτός από το 1 και τον εαυτό του:
```
Evidence: See next edit.

OLD:
```
Δεν βρέθηκε κανένας διαιρέτης.  
Ο αριθμός συμπεριφέρεται σαν ένας αληθινός πρώτος.
```
NEW:
```
Ο αριθμός είναι αποδεδειγμένα πρώτος.
```
Evidence: Error: the number is not merely a probable prime. PARI/GP isprime (rigorous proof) returns 1 for the 155-digit number in 0.04 s; MathWorld «Consecutive Number Sequences»: 82, 155 digits, «Stephan (1998), Fleuren (1999)».

OLD:
```
Στα μαθηματικά αυτό ονομάζεται <b>probable prime</b> (πολύ πιθανόν πρώτος), αλλά οι πιθανότητες λάθους είναι εξωφρενικά μικρές.
```
NEW:
```
Οι γρήγοροι έλεγχοι, όπως ο Miller–Rabin, δείχνουν μόνο ότι ένας αριθμός είναι <b>πιθανός πρώτος</b> (probable prime). Για 155 ψηφία όμως υπάρχουν και αλγόριθμοι που δίνουν πλήρη απόδειξη, σε κλάσματα του δευτερολέπτου. Τον πρώτο αυτόν τον βρήκε ο Ralf Stephan το 1998.
```
Evidence: Same evidence. OEIS A176024 and MathWorld for the discoverer.

OLD:
```
Τέτοιοι «concatenation primes» είναι σπάνιοι.
```
NEW:
```
Τέτοιοι πρώτοι είναι σπάνιοι: για \(n=2,3,\ldots,81\) ο \(C(n)\) είναι πάντα σύνθετος. Ο 82 είναι ο πρώτος που πετυχαίνει.
```
Evidence: Computed for n = 1…150: only n = 82 gives a prime (C(1) = 1 is not a prime). This is the only thing pn1#41 had of its own.

OLD:
```
Ο αριθμός είναι αρκετά μεγάλος ώστε να μην μπορείς να μαντέψεις τίποτα για τη δομή του.
```
NEW:
```
Κανένας σύντομος έλεγχος, όπως το άθροισμα των ψηφίων, δεν προδίδει το αποτέλεσμα.
```
Evidence: The old sentence contradicts the first bullet (the structure is fully known).

OLD:
```
Είναι ένα από τα ωραία «δώρο-της-αριθμητικής» που τόσο αγαπούν οι λάτρεις της θεωρίας αριθμών.
```
NEW:
```
Είναι από τις συμπτώσεις που αγαπούν οι φίλοι της θεωρίας αριθμών.
```
Evidence: Broken Greek (machine translation).

OLD:
```
δεν υπάρχει εγγύηση ότι θα πάρουμε ξανά πρώτο αριθμό.
```
NEW:
```
παίρνουμε σύνθετο αριθμό.
```
Evidence: Computed: C(50) and C(100) composite; C(200) composite (OEIS A176024: next term after 82 is 37765).

OLD:
```
Τα περισσότερα τέτοια concatenations είναι σύνθετα.
</p>
```
NEW:
```
Μετά το 82, η επόμενη γνωστή επιτυχία είναι το 37765: δίνει αριθμό 177.719 ψηφίων, που είναι πιθανός πρώτος, χωρίς να έχει αποδειχθεί.
</p>
```
Evidence: OEIS A176024: 82, 37765; «a(2) was found by Eric W. Weisstein, Apr 06 2010», «a(3) > 84300». MathWorld: «37765 177719 E. W. Weisstein»; «The 37765th term is reported as a probable prime».

OLD:
```
22212019181716151413121110987654321
</p>

<p>
This
```
NEW:
```
222120191817161514131211109876<br />
54321
</p>

<p>
This
```
Evidence: Same layout repair in the English part.

OLD:
```
Defining the number</h3>

<p style="font-size: 1.3rem; text-align: center;">
\( N = \text{concatenate}(82, 81, 80, \ldots, 3, 2, 1) \)
</p>
```
NEW:
```
Defining the number</h3>
<p>
Let \(C(n)\) be the number obtained by writing \(n, n-1, \ldots, 2, 1\) one after the other, for example \(C(5)=54321\). Our number is \(C(82)\).
</p>
```
Evidence: Same as in the Greek part.

OLD:
```
But running strong primality tests (Miller–Rabin with many bases, plus Lucas probable prime checks) shows:
```
NEW:
```
And yet:
```
Evidence: As in the Greek part.

OLD:
```
No divisors.  
The number behaves exactly like a genuine prime.
```
NEW:
```
The number is a proven prime.
```
Evidence: As in the Greek part.

OLD:
```
In modern terminology, it is a <b>probable prime</b> with an extremely small probability of error.
```
NEW:
```
Fast tests such as Miller–Rabin only show that a number is a <b>probable prime</b>, but for 155 digits a full proof takes a fraction of a second. Ralf Stephan found this prime in 1998.
```
Evidence: As in the Greek part.

OLD:
```
Concatenation primes are rare and unpredictable.
```
NEW:
```
Such primes are rare: for \(n=2,\ldots,81\) the number \(C(n)\) is always composite.
```
Evidence: As in the Greek part.

OLD:
```
you will almost always get a composite number.  
Most countdown strings fail.
```
NEW:
```
you get a composite number.  
After 82 the next known success is 37765, a probable prime with 177,719 digits.
```
Evidence: As in the Greek part.

## 29 — Noll και Nickel
OLD:
```
<h3 data-end="211" data-start="149"><strong data-end="211" data-start="153"><div class="separator" style="clear: both; text-align: center;">
```
NEW:
```
<div class="separator" style="clear: both; text-align: center;">
```
Evidence: Markup: the picture block stood inside h3/strong.

OLD:
```
</a></div>Η αναζήτηση για τον μεγαλύτερο πρώτο αριθμό στον κόσμο</strong></h3>
```
NEW:
```
</a></div><h3>Η αναζήτηση για τον μεγαλύτερο πρώτο αριθμό στον κόσμο</h3>
```
Evidence: Second half of the markup repair.

OLD:
```
Στις 16 Νοεμβρίου 1978, οι εφημερίδες
```
NEW:
```
Τον Νοέμβριο του 1978 οι εφημερίδες
```
Evidence: The day could not be confirmed. The discovery itself: 30 October 1978 (isthe.com/chongo/tech/math/prime/mersenne.html «2^21701-1 1978-Oct-30 6533»).

OLD:
```
ανακαλύφθηκε ο μεγαλύτερος γνωστός πρώτος αριθμός.
```
NEW:
```
βρέθηκε νέος μεγαλύτερος γνωστός πρώτος αριθμός.
```
Evidence: Wording: the record was new.

OLD:
```
Η ιστορία ξεκινά τρία χρόνια νωρίτερα, όταν οι δύο μαθητές, στο πλαίσιο ενός σχολικού προγράμματος μαθηματικών, αποφάσισαν
```
NEW:
```
Οι δύο 18χρονοι πήγαιναν ακόμη στο λύκειο, αλλά παρακολουθούσαν και θεωρία αριθμών στο πολιτειακό πανεπιστήμιο του Hayward στην Καλιφόρνια, με δασκάλους τον Lehmer, που τελειοποίησε το τεστ για τους πρώτους Mersenne, και τον Jurca. Αποφάσισαν
```
Evidence: t5k.org/bios/includes/nollnote.php: «found by Laura Nickel and Landon Curt Noll at age 18. Although both … were in high school at the time, they were both studying number theory under Dr. Lehmer (who developed the modern test for Mersenne primes) and Dr. Jurca (a CSUH math professor)». «Three years earlier» and «school programme» have no source.

OLD:
```
<span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">n</span></span></span>
```
NEW:
```

```
Evidence: KaTeX leftover: a second visible «n» right after the formula n.

OLD:
```
2281, 3217, 4423,
```
NEW:
```
2281, 3217, 4253, 4423,
```
Evidence: Missing exponent 4253 (Hurwitz, 1961). t5k.org/mersenne/index.html: «19 4253 1281 … 1961 Hurwitz»; OEIS A000043.

OLD:
```
Οι υπολογισμοί πραγματοποιούνταν τις νύχτες —όταν ο υπολογιστής ήταν ελεύθερος— και η διαδικασία διήρκεσε περίπου τρεις μήνες. Τελικά, στάθηκαν εξαιρετικά τυχεροί: ο πρώτος αριθμός εμφανίστηκε πολύ νωρίτερα απ’ ό,τι περίμεναν, στο
```
NEW:
```
Από εκεί και πέρα δεν είχε ψάξει ακόμη κανείς: ο Tuckerman, που είχε βρει τον προηγούμενο πρώτο, είχε σταματήσει στο 21000. Το πρόγραμμα έτρεχε στον νεκρό χρόνο του υπολογιστή Cyber 174 του πανεπιστημίου. Ο πρώτος αριθμός εμφανίστηκε στις 30 Οκτωβρίου 1978, στο
```
Evidence: Same page: «began their Mersenne prime search at M21000 using idle cpu time on the Cal State University Cyber 174 … Tuckerman, the discoverer of M19937 had stopped at M21000 … discovered, on 30 Oct 1978, that Tuckerman’s island contained M21701». The «three months» have no source.

OLD:
```
προϊόν μαθητικής περιέργειας, επιμονής και καθαρής τύχης.</p>
```
NEW:
```
προϊόν μαθητικής περιέργειας, επιμονής και τύχης.</p><p>Το ρεκόρ κράτησε λίγους μήνες. Στις 9 Φεβρουαρίου 1979 ο Noll, συνεχίζοντας μόνος του, βρήκε τον 2<sup>23209</sup> − 1, με 6987 ψηφία. Ως τον Δεκέμβριο του 2026 ο μεγαλύτερος γνωστός πρώτος είναι ο 2<sup>136279841</sup> − 1, με 41.024.320 ψηφία.</p>
```
Evidence: Same page: «Noll independently went on to show on 9 Feb 1979 that this same island also contained M23209»; digits computed: 6987. Today’s record: t5k.org/largest.html, 26 Dec 2026.

OLD:
```
<p data-end="1758" data-start="1685">Η ανακοίνωση εκείνης της εποχής έκλεινε με λόγια που παραμένουν επίκαιρα:</p><p data-end="290" data-start="184">





</p><blockquote data-end="1882" data-start="1759">
<p data-end="1882" data-start="1761"><i>«Πού θα βρεθεί ο επόμενος μεγάλος πρώτος; Η φήμη λέει πως, ακόμη κι αυτή τη στιγμή, η αναζήτηση συνεχίζεται αδιάκοπα...»</i></p></blockquote>
```
NEW:
```

```
Evidence: The quotation could not be traced (searched for the 1978 announcement, Noll’s own pages and PrimePages).

## 30 — Willans
OLD:
```
ο μαθηματικός <strong data-end="628" data-start="617">
```
NEW:
```
ο C. P. <strong data-end="628" data-start="617">
```
Evidence: Wikipedia «Formula for primes»: Willans, C. P. (December 1964), «On formulae for the nth prime number», The Mathematical Gazette 48, 413–415. No source on his profession.

OLD:
```
<span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span>
```
NEW:
```

```
Evidence: Empty KaTeX leftover with a zero-width character.

OLD:
```
<p data-end="1088" data-start="990">Αν και φαίνεται αινιγματική, η <strong data-end="1045" data-start="1021">φόρμουλα του Willans</strong> έχει μια συγκεκριμένη μαθηματική λογική:</p>
```
NEW:
```
<div>
<p>Η ίδια εξίσωση σε δύο βήματα. Πρώτα ορίζουμε</p>
\[F(j)=\left\lfloor\cos^2\left(\pi\,\frac{(j-1)!+1}{j}\right)\right\rfloor\]
<p>και μετά</p>
\[p_n=1+\sum_{i=1}^{2^n}\left\lfloor\left(\frac{n}{\sum_{j=1}^{i}F(j)}\right)^{1/n}\right\rfloor.\]
</div>
<p>Αν και φαίνεται αινιγματική, η φόρμουλα του Willans έχει απλή λογική:</p>
```
Evidence: The formula was only in the picture. Same formula as Wikipedia «Formula for primes». Exact integer evaluation: n = 1…7 gives 2, 3, 5, 7, 11, 13, 17.

OLD:
```
, για να ελέγχει αν κάθε αριθμός είναι πρώτος.</p>
```
NEW:
```
, για να ελέγχει αν κάθε αριθμός είναι πρώτος. Κατά το θεώρημα του Wilson, ο \((j-1)!+1\) διαιρείται με το \(j\) μόνο όταν το \(j\) είναι πρώτος ή 1.</p>
```
Evidence: Wilson’s theorem; computed F(1…11) = 1,1,1,0,1,0,1,0,0,0,1.

OLD:
```
Οι <strong data-end="1272" data-start="1250">γωνιακές ιδιότητες</strong> της συνάρτησης συνημιτόνου επιτρέπουν στην εξίσωση να «αναγνωρίζει» τους πρώτους αριθμούς με τρόπο απόλυτα ντετερμινιστικό.
```
NEW:
```
Τότε η γωνία είναι ακέραιο πολλαπλάσιο του \(\pi\), το \(\cos^2\) είναι 1 και \(F(j)=1\). Σε κάθε άλλη περίπτωση το \(\cos^2\) είναι μικρότερο από 1 και \(F(j)=0\). Άρα το άθροισμα στον παρονομαστή μετρά τους πρώτους μέχρι το \(i\), συν 1.
```
Evidence: Vague sentence replaced by the reason. F(1)=1, so F(1)+…+F(i) = 1+π(i).

OLD:
```
Ο τύπος <strong data-end="1449" data-start="1409">δεν χρειάζεται προηγούμενους πρώτους</strong>· υπολογίζει απευθείας τον <strong data-end="1486" data-start="1476">n-οστό</strong>!
```
NEW:
```
Όσο οι πρώτοι μέχρι το \(i\) είναι λιγότεροι από \(n\), ο αντίστοιχος όρος είναι 1· μετά γίνεται 0. Έτσι ο τύπος απλώς μετρά. Για \(n=5\) οι όροι είναι 1 για \(i=1,\ldots,10\) και μετά 0, άρα \(p_5=1+10=11\).
```
Evidence: «Computes the n-th directly» is misleading. Wikipedia: «This formula is also not efficient … it computes p_n by adding up p_n copies of 1; for example p_5 = 1+1+…+0 = 11». n/(1+π(i)) ≤ n < 2^n, so the root is below 2.

OLD:
```
Παρόλο που η εξίσωση δεν είναι <strong data-end="1534" data-start="1522">πρακτική</strong> για μεγάλους υπολογισμούς, καθώς περιλαμβάνει επαναλαμβανόμενες πράξεις και υπολογισμό παραγοντικών, έχει <strong data-end="1659" data-start="1641">θεωρητική αξία</strong>: αποδεικνύει ότι <strong data-end="1712" data-start="1677">υπάρχει ρητή μαθηματική έκφραση</strong> για κάθε πρώτο αριθμό.
```
NEW:
```
Η εξίσωση δεν είναι πρακτική: για τον 5ο πρώτο θέλει ήδη 32 όρους και παραγοντικά μέχρι το 31!. Δείχνει όμως ότι υπάρχει ρητή μαθηματική έκφραση για κάθε πρώτο αριθμό.
```
Evidence: 2^5 = 32 terms, j up to 32, so (j−1)! up to 31!.

OLD:
```
<p data-end="2090" data-start="1739">Η σημασία του τύπου του Willans είναι <strong data-end="1793" data-start="1777">εννοιολογική</strong>. Δείχνει ότι οι πρώτοι, αν και φαίνονται «τυχαίοι», μπορούν να παραχθούν <strong data-end="1890" data-start="1867">με απόλυτη ακρίβεια</strong> από έναν <strong data-end="1926" data-start="1900">καθαρό μαθηματικό νόμο</strong>. Η εξίσωση αυτή αποτελεί <strong data-end="2005" data-start="1952">ένα κομψό παράδειγμα μαθηματικής δημιουργικότητας</strong>, που γεφυρώνει <strong data-end="2045" data-start="2021">την αναλυτική λογική</strong> με <strong data-end="2089" data-start="2049">την αισθητική της μαθηματικής μορφής</strong>.</p>
```
NEW:
```
<p>Η σημασία του τύπου είναι εννοιολογική. Δεν αποκαλύπτει κάτι καινούργιο για τους πρώτους, γιατί μέσα του κρύβεται ένας πλήρης έλεγχος όλων των αριθμών, έναν προς έναν.</p>
```
Evidence: Overstated praise replaced. Wikipedia: the formula «tautologically defines p_n as the smallest integer m for which π(m) is at least n».

OLD:
```
<p data-end="2235" data-start="2092">Όπως έχει ειπωθεί, <em data-end="2235" data-start="2111">«οι πρώτοι αριθμοί είναι η μουσική των αριθμών — και ο τύπος του Willans είναι μία από τις πιο ακριβείς παρτιτούρες τους.»</em></p>
```
NEW:
```

```
Evidence: Quotation without author; untraceable («Όπως έχει ειπωθεί»).

## 31 — Βιολογία
OLD:
```
μοιάζει αφηρημένη, ωστόσο συναντάται ξανά και ξανά μέσα στη βιολογία.
```
NEW:
```
μοιάζει αφηρημένη, ωστόσο πρώτοι αριθμοί συναντώνται και στη βιολογία, άλλοτε με πιθανή εξήγηση και άλλοτε από σύμπτωση.
```
Evidence: Softened; see the conclusion.

OLD:
```
 – αριθμοί που συνδέονται με πρώτους. Ακόμη,
```
NEW:
```
: το 61 και το 3 είναι πρώτοι, αλλά το σύνολό τους, τα 64 κωδικόνια, δεν είναι. Ακόμη,
```
Evidence: 61 + 3 = 64 = 4³; 61, 3, 37, 13 prime (sympy).

OLD:
```
Έτσι αποφεύγεται ο συχνός ανταγωνισμός, αφού η κοινή εμφάνιση γίνεται μόνο κάθε 221 χρόνια (13×17).
```
NEW:
```
Ένα σμήνος των 13 και ένα των 17 χρόνων εμφανίζονται μαζί μόνο κάθε 221 χρόνια (13 × 17). Κατά δύο γνωστές υποθέσεις, οι πρώτοι κύκλοι βοηθούν τα τζιτζίκια να αποφεύγουν θηρευτές με μικρότερους κύκλους ή τη διασταύρωση με άλλα σμήνη. Καμία από τις δύο δεν έχει αποδειχθεί οριστικά.
```
Evidence: Wikipedia «Periodical cicadas»: «It has been hypothesized that the prime-number development times (13 and 17 years) improve avoidance of predators with shorter reproductive cycles … A second hypothesis posits that the prime-numbered developmental times are an adaptation that prevents hybridization between broods»; «The next such dual emergence of these two particular broods will occur in 2245, 221 years after 2024».

OLD:
```
παράγονται <strong data-end="2003" data-start="1995">1091</strong> κύτταρα,
```
NEW:
```
παράγονται <strong>1090</strong> σωματικά κύτταρα στον ερμαφρόδιτο οργανισμό,
```
Evidence: Error. PMC4981262: «out of the 1090 cells generated during the development of the hermaphrodite soma, exactly 131 reproducibly undergo programmed cell death». 1090 − 131 = 959.

OLD:
```
καταστρέφονται μέσω απόπτωσης, με τη δράση <strong data-end="2082" data-start="2077">3</strong> γονιδίων – όλοι πρώτοι αριθμοί.
```
NEW:
```
καταστρέφονται μέσω απόπτωσης και μένουν 959. Τρία γονίδια προωθούν αυτόν τον θάνατο, τα egl-1, ced-3 και ced-4. Το 131 και το 3 είναι πρώτοι, το 1090 και το 959 όχι.
```
Evidence: 1090 = 2·5·109, 959 = 7·137. Colorado (Xue lab) review: «Three death-promoting genes egl-1, ced-3 and ced-4 are required for most, if not all, programmed cell death in C. elegans».

OLD:
```
Πέντε αμινοξέα έχουν μοριακό βάρος πρώτο αριθμό:
```
NEW:
```
Πέντε από τα 20 βασικά αμινοξέα έχουν μοριακό βάρος που, στρογγυλεμένο, είναι πρώτος αριθμός:
```
Evidence: Wikipedia «Proteinogenic amino acid»: 149.21, 89.09, 131.17, 131.17, 181.19; the other 15 round to 121, 133, 147, 165, 75, 155, 146, 132, 115, 146, 174, 105, 119, 117, 204, none of them prime.

OLD:
```
Τα νουκλεοτίδια του DNA έχουν μοριακά βάρη: Αδενίνη (331), Θυμίνη (322), Γουανίνη (347), Κυτοσίνη (307).
```
NEW:
```
Τα νουκλεοτίδια του DNA (βάση, σάκχαρο και φωσφορική ομάδα) έχουν στρογγυλεμένα μοριακά βάρη 331 με αδενίνη, 322 με θυμίνη, 347 με γουανίνη και 307 με κυτοσίνη.
```
Evidence: The numbers belong to the nucleotides, not to the bases. Computed from the formulas: dAMP 331.22, dTMP 322.21, dGMP 347.22, dCMP 307.20.

OLD:
```
Από αυτούς, οι τρεις είναι πρώτοι. Οι συνδυασμοί τους δίνουν επίσης πρώτους αριθμούς, όπως:
```
NEW:
```
Οι τρεις είναι πρώτοι, ενώ 322 = 2 · 7 · 23. Πρώτα είναι και δύο αθροίσματα:
```
Evidence: sympy: 331, 347, 307 prime.

OLD:
```
A+T+G+C = 1037
```
NEW:
```
A+T+G+C = 1307
```
Evidence: Error (digits swapped): 331+322+347+307 = 1307, a prime. 1037 = 17·61 is not a prime.

OLD:
```
<div style="text-align: justify;">Η αναλογία αυτή θυμίζει μηχανισμό «παραγωγής πρώτων αριθμών» μέσα από βιολογικές ακολουθίες.</div>
```
NEW:
```

```
Evidence: No meaning: a sum of four rounded weights is not a «prime-producing mechanism».

OLD:
```
εμφανίζονται με εντυπωσιακούς τρόπους στη βιολογία: στον γενετικό κώδικα, στους κύκλους ζωής, στις πρωτεΐνες και στο DNA. Δεν γνωρίζουμε ακόμη αν αυτό είναι <strong data-end="3006" data-start="2994">σύμπτωση</strong> ή <strong data-end="3038" data-start="3009">βαθύτερος νόμος της φύσης</strong>. Σε κάθε περίπτωση, αποκαλύπτει τη μυστική ενότητα των μαθηματικών με τη ζωή.
```
NEW:
```
εμφανίζονται και στη βιολογία. Μόνο στα τζιτζίκια όμως υπάρχει σοβαρή υπόθεση ότι παίζει ρόλο το ότι οι αριθμοί είναι πρώτοι. Τα μοριακά βάρη είναι πρώτοι μόνο επειδή τα στρογγυλέψαμε, και ανάμεσα στους αριθμούς μέχρι το 100 ο ένας στους τέσσερις είναι ούτως ή άλλως πρώτος. Οι υπόλοιπες περιπτώσεις εξηγούνται εύκολα ως <strong>σύμπτωση</strong>.</p>
```
Evidence: Overstated conclusion and unclosed <p>. 25 primes up to 100.

## 32 — Prime Pythagorean triangles
OLD:
```
A prime Pythagorean triangle has three integer sides of which the hypotenuse and one leg are primes. In this article we investigate their properties and distribution.&nbsp;
```
NEW:
```
Σε ποια ορθογώνια τρίγωνα με ακέραιες πλευρές είναι πρώτοι αριθμοί και η υποτείνουσα και η μία κάθετη; Το γνωστό 3, 4, 5 είναι το μικρότερο. Τα τρίγωνα αυτά μελετούν οι Harvey Dubner και Tony Forbes στο άρθρο «Prime Pythagorean triangles» (Journal of Integer Sequences, 2001).
```
Evidence: English → Greek. PDF opened: «Journal of Integer Sequences, Vol. 4 (2001), Article 01.2.3, Prime Pythagorean triangles, Harvey Dubner, Tony Forbes».

OLD:
```
alt="Prime Pythagorean triangles"
```
NEW:
```
alt="Ορθογώνιο τρίγωνο με κάθετες 3 και 4 και υποτείνουσα 5"
```
Evidence: Image 32_00 viewed.

OLD:
```
We are also interested in finding chains of such triangles, where the hypotenuse of one triangle is the leg of the next in the sequence. We exhibit a chain of seven prime Pythagorean triangles and we include a brief discussion of primality proofs for the larger elements (up to 2310 digits) of the associated set of eight primes.
```
NEW:
```
<p>Αν η κάθετη \(p\) είναι περιττός πρώτος, τότε από την \(p^2=(c-b)(c+b)\) προκύπτει αναγκαστικά \(c-b=1\) και \(c+b=p^2\). Άρα οι άλλες δύο πλευρές είναι διαδοχικοί αριθμοί:</p>
\[b=\frac{p^2-1}{2},\qquad c=\frac{p^2+1}{2}.\]
<p>Μένει να είναι πρώτος και ο \(c\). Τα πρώτα τρίγωνα είναι τα (3, 4, 5), (5, 12, 13), (11, 60, 61), (19, 180, 181), (29, 420, 421) και (59, 1740, 1741). Για \(p=7\) αποτυγχάνει: \(c=25\).</p>
<p>Το άρθρο ψάχνει και <strong>αλυσίδες</strong>, όπου η υποτείνουσα του ενός τριγώνου είναι κάθετη του επόμενου. Παράδειγμα με δύο τρίγωνα: (11, 60, 61) και (61, 1860, 1861). Οι συγγραφείς βρήκαν αλυσίδα επτά τριγώνων, όπου ο μεγαλύτερος από τους οκτώ πρώτους έχει 2310 ψηφία. Αν υπάρχουν άπειρα τέτοια τρίγωνα δεν έχει αποδειχθεί· προκύπτει όμως από μια γνωστή εικασία, την υπόθεση (H) των Schinzel και Sierpiński.</p>
```
Evidence: Table 1 of the PDF: 3 4 5; 5 12 13; 11 60 61; 19 180 181; 29 420 421; 59 1740 1741 …, recomputed by script. (p²−1)/2 and (p²+1)/2: equation (2.1) of the paper. Chain: 61 = (11²+1)/2, 1861 = (61²+1)/2, both prime. «The conjecture, based on the famous Conjecture (H) of Sierpiński and Schinzel, states that there is an infinite number of Pythagorean triangles which have a leg and hypotenuse both prime»; «chain of seven … up to 2310 digits … eight primes».

OLD:
```
Click <a href="https://drive.google.com/file/d/1TCv9AYLDl63dKVJHWxN7VdEiiper3tP0/view">here</a>.
```
NEW:
```
<a href="https://drive.google.com/file/d/1TCv9AYLDl63dKVJHWxN7VdEiiper3tP0/view">Το άρθρο σε PDF (αγγλικά, 11 σελίδες)</a>
```
Evidence: English → Greek. The Drive file opens (200, pyth.pdf, 11 pages).

## 33 — 73939133
OLD:
```
<strong data-end="144" data-start="106">μεγαλύτερος γνωστός πρώτος αριθμός</strong>
```
NEW:
```
<strong>μεγαλύτερος πρώτος αριθμός</strong>
```
Evidence: Not «known»: the maximum is proven by exhaustive search. Computed: 83 such primes, largest 73939133, no 9-digit continuation.

OLD:
```
με μια μοναδική ιδιότητα:
```
NEW:
```
με την εξής ιδιότητα:
```
Evidence: Not unique: 83 numbers have the property.

OLD:
```
Αυτός ο “μαγικός” αριθμός ανήκει στην κατηγορία των <strong data-end="471" data-start="443">right-truncatable primes</strong> — πρώτοι αριθμοί που <strong data-end="514" data-start="493">παραμένουν πρώτοι</strong> όσο αφαιρούμε ψηφία από τα δεξιά.
```
NEW:
```
Οι αριθμοί με αυτή την ιδιότητα λέγονται right-truncatable primes. Υπάρχουν ακριβώς 83, και πέντε από αυτούς έχουν οκτώ ψηφία: 23399339, 29399999, 37337999, 59393339 και 73939133.
```
Evidence: Hype removed. Computed list (83 in all, five with 8 digits).

## TITLE 17: Πρώτοι αριθμοί 31, 331, 3331, 33331, …: Γιατί η σειρά σπάει στο όγδοο βήμα;
## TITLE 18: Ο μεγαλύτερος γνωστός πιθανός πρώτος: Ένας αριθμός με 8.177.207 άσους
## TITLE 19: Πλέγμα 10×10 με 22 αντιστρέψιμους πρώτους σε γραμμές, στήλες και διαγωνίους
## TITLE 20: Η μηχανή του Conway: 14 κλάσματα που παράγουν όλους τους πρώτους αριθμούς
## TITLE 21: Ο 52ος πρώτος Mersenne: Πώς βρέθηκε ο 2^(136279841) − 1 με 41.024.320 ψηφία
## TITLE 22: Τι είναι οι πρώτοι αριθμοί; Ορισμός, ιδιότητες, εφαρμογές και ανοιχτά προβλήματα
## TITLE 23: Πώς παραγοντοποίησε ο Fermat τον 100.895.598.169; Το γράμμα στον Mersenne (1643)
## TITLE 24: Ο πρώτος αριθμός 2^(82589933) − 1 με 24.862.048 ψηφία: Το ρεκόρ του 2018
## TITLE 25: Πολυώνυμο n² + n + 41 του Euler: Γιατί σταματούν οι πρώτοι στο n = 40;
## TITLE 26: Η σπείρα του Sacks: Πώς οι πρώτοι αριθμοί σχηματίζουν καμπύλες
## TITLE 27: Μαγικό τετράγωνο 3×3 με πρώτους αριθμούς: Ποιο έχει το μικρότερο άθροισμα;
## TITLE 28: Αντίστροφη μέτρηση 82, 81, …, 2, 1 σε έναν αριθμό: Ένας πρώτος με 155 ψηφία
## TITLE 29: Δύο μαθητές βρίσκουν τον μεγαλύτερο γνωστό πρώτο αριθμό: Noll και Nickel, 1978
## TITLE 30: Ο τύπος του Willans για τον n-οστό πρώτο αριθμό: Πώς λειτουργεί;
## TITLE 31: Πρώτοι αριθμοί στη βιολογία: Τζιτζίκια, γενετικός κώδικας, αμινοξέα και DNA
## TITLE 32: Πυθαγόρεια τρίγωνα με δύο πλευρές πρώτους αριθμούς: Ποια είναι και πώς βρίσκονται;
## TITLE 33: Ο 73939133 μένει πρώτος όταν σβήνουμε ψηφία από δεξιά

## DUP 21 pn1#24
KEEP pn1#21 (2725114390402547666) / DELETE pn1#24 (2175231322233038110). «Ο μεγαλύτερος γνωστός πρώτος … μέχρι σήμερα» for 2^82589933−1 is false since October 2024; nothing else in it except the name Patrick Laroche; the number and its digit count are in #21. No comments.

## DUP 21 pn1#48
KEEP pn1#21 (2725114390402547666) / DELETE pn1#48 (3043526425313508652). The same GIMPS press release, shorter, with slips («πρωτοπυθίας», Mersenne «πρώτος τους μελέτησε», old link primes.utm.edu). Its one useful detail (Mihai Preda's GPU program) is taken over in the edits of #21. No comments.

## DUP 21 pn2#16
KEEP pn1#21 (2725114390402547666) / DELETE pn2#16 (2189093446822759475). Same news in a few lines plus the number of atoms 10^80. No comments.

## DUP 21 pn2#22
KEEP pn1#21 (2725114390402547666) / DELETE pn2#22 (3319400576312075126). Same news in three sentences. No comments.

## DUP 21 pn2#23
KEEP pn1#21 (2725114390402547666) / DELETE pn2#23 (5838092425845058480). Same news in two sentences. No comments.

## DUP 21 pn3#8
KEEP pn1#21 (2725114390402547666) / DELETE pn3#8 (7310393281688691378). Outdated record of 2018 (dated April 2023), nothing else. No comments.

## DUP 28 pn1#41
KEEP pn1#28 (429507249923680355) / DELETE pn1#41 (190448136858406775). Same number, same picture content; its own remark (composite for n = 2…81) is taken over in #28; its title («ο μικρότερος γνωστός “αντίστροφος” πρώτος») is misleading. No comments.

## DUP 28 pn1#46
KEEP pn1#28 (429507249923680355) / DELETE pn1#46 (2839723828758345590). Same number, nothing of its own. No comments.

## DUP 26 pn1#37
KEEP pn1#26 (4986792572831249453) / DELETE pn1#37 (3392819228980812558). The same picture («The Eye of God») and the same description. The construction recipe of #37 is wrong for a Sacks spiral: with a constant angle step and r = a + bθ the radius grows like n, not like √n, and the squares do not line up. The right rule is now in #26. No comments.

## DUP 17 pn2#2
KEEP pn1#17 (8335233442142461133) / DELETE pn2#2 (4515553981161220226). A bare English picture with the same pattern (it even skips 333331). No comments.

## DUP 25 euler-40
KEEP 6536628346722448611 (live, https://www.eisatopon.gr/2026/12/euler-40.html) / DELETE pn1#25 (8952703025903943154). The live post of 16 December 2026 starts in the same way (41, +2, +4, +6, …), derives n(n+1), gives f(40) = 41² and f(41) = 41·43, and has an interactive tool. #25 has nothing of its own. No comments. (The edits for #25 above are a fallback, in case it is kept.)

## DUP 25 pn2#30
KEEP 6536628346722448611 (live) / DELETE pn2#30 (2275902365831630627). Two sentences and a picture of the formula. No comments. The other live post, 2701151359892516890, has its own numbers (33 primes for x = 40…79, 2x² − 199) and stays.

## DUP 33 live
KEEP 6589950127190732039 (live, https://www.eisatopon.gr/2026/08/blog-post_145.html) / DELETE pn1#33 (7924425182267122207). The live post has the same chain 73939133 → … → 7, the count 83 and also the left-truncatable primes. #33 has nothing of its own, no comments. The cluster belongs to group A (first post pn1#6): if A decides otherwise, the edits of #33 above are ready.

## IMG 18: 18_00.jpg
The picture says «ΠΡΟΗΓΟΥΜΕΝΟ ΡΕΚΟΡ 3.692 ΨΗΦΙΑ» and «ΝΕΟ ΡΕΚΟΡ 23.925 ΨΗΦΙΑ». Both numbers are invented and contradict the text. It must say 339.333 and 8.177.207 ψηφία.

## IMG 19: 19_00.jpg
The digits in the grid are not those of the number (first row 0234567890 instead of 3139971973), rows even end in 0, and the labels ΣR = K, ΣC = K, ΣD = K belong to a magic square, not to this construction. Show the real grid, rows from top to bottom: 3139971973, 7866347113, 9144865157, 7269485891, 7594191229, 3874459187, 7656925789, 7479749143, 1942288961, 1373939731, with the two diagonals coloured (3849155161 and 3115946791), and no Σ labels.

## IMG 29: 29_00.jpg
The screen shows 2^19937−1 «MERSENNE PRIME FOUND!». That is Tuckerman's prime of 1971. It must show 2^21701−1.

## UNVERIFIED
- 19: Puzzle 216 / 17 April 2003 / «Danish amateur» / repost by Cliff Pickover in September 2026. Searched the web and PrimePages; primepuzzles.net answers with a bot check. Removed from the text.
- 26: that the disc diameter in the picture is exactly the number of divisors. The picture agrees with it qualitatively (large discs along the row of squares); no source for this particular picture found.
- 29: the Los Angeles Times article of 16 November 1978, «three years earlier», «three months», and the closing quotation. PrimePages and Noll's own pages do not mention them. Date softened to November 1978, the rest replaced with sourced facts; the name of the newspaper was left in.
- 23: how Fermat found the factors. No source gives his method for this number; the text now says so. The observation 898423 = 8·112303 − 1 is our own computation.

## NOTES
- 20 and pn1#47 (3519860365967380053): same machine, but #47 has its own animated GIF (300 frames, the 14 fractions right, 2^2 and 2^3 appear) and a worked first step; both stay. In #47 the list «2, 4, 8, 16, …» of powers must lose 16: it never appears, because 4 is not a prime.
- 26 / pn1#37: the report of group C would keep #37 for its construction steps. Those steps are the wrong ones (constant angle step), so I keep #26, which now has the right rule; if #37 is preferred, its recipe must be replaced by r = √n, θ = 2π√n.
- 20: the picture is decorative; the fractions on the bars (3/4, 7/8, 1/2 …) are not Conway's. The printed output 2, 3, 5, 7, 11, 13, 17 is right.
- 22: picture 0–100 checked: the 25 red numbers are exactly the primes; 0 and 1 are white.
- 23: the picture is decorative (invented numbers on the parchment).
- 17 and the live post 4755942990862453300 (2011): same numbers, but the live one tells Simon Singh's story of the 17th century and was revised recently; both stay.
- 28 and the live posts 3631135507390881816 (Ralf Stephan, second prime with 479 digits) and 2802441817544209519 (picture with residues mod 4): same number, different content; all stay. In #28 the language buttons and both language versions are kept; both were corrected.
- 21 and pn2#24 (5221243793286905681, «Πόσους αριθμούς Μερσέν γνωρίζουμε;»): it has its own chart (digits of the largest known Mersenne prime by year, 1950–2018), so it stays; its text must say 52 as of December 2026.
- 21 and pn3#9 (M77232917, 2018), pn3#18 (M57885161, 2013): old record news, but with their own story (Jonathan Pace, Curtis Cooper). They stay if they are dated in the title and text («ήταν το ρεκόρ ως τον Δεκέμβριο του 2018» and «ως τον Ιανουάριο του 2016»). M57885161 is now confirmed as the 48th.
- 23 and pn1#42: different content (the letter to Mersenne / the attack on weak RSA keys); both stay. The example 2027651281 in #42 is right (12 trials).
- 30 and pn2#20 (video by Eric Rowland, alive on YouTube, in English) and pn3#1 (own explanation of F(j) through Wilson's theorem, own pictures): all stay. pn3#1 says «30 γράφεται 12 = 2×3×5» and must be corrected there.
- 31 and pn3#13 (Magicicada): different content; both stay.
- 18: the largest known probable prime is much smaller than the largest known proven prime; the post now says so.


## DESC
- 17: Οι 31, 331, …, 33333331 είναι πρώτοι, αλλά ο επόμενος, ο 333333331, είναι ίσος με 17 επί 19607843: ένα μάθημα για τα μοτίβα και τις αποδείξεις.
- 18: Τι σημαίνει πιθανός πρώτος, ποιος κρατούσε το ρεκόρ το 2006 με 339.333 ψηφία και γιατί το σημερινό ρεκόρ είναι ένας αριθμός γραμμένος μόνο με άσους.
- 19: Ένας πρώτος αριθμός με 100 ψηφία, γραμμένος σε πλέγμα 10×10, δίνει 22 δεκαψήφιους πρώτους που παραμένουν πρώτοι και όταν διαβαστούν ανάποδα.
- 20: Ξεκινάμε από το 2, πολλαπλασιάζουμε με δεκατέσσερα κλάσματα του Conway και οι δυνάμεις του 2 που εμφανίζονται έχουν εκθέτες ακριβώς τους πρώτους αριθμούς.
- 21: Ο Luke Durant βρήκε τον Οκτώβριο του 2024 με χιλιάδες GPU τον πρώτο Mersenne με 41.024.320 ψηφία, που παραμένει ο μεγαλύτερος γνωστός πρώτος αριθμός.
- 22: Ορισμός των πρώτων αριθμών, γιατί το 1 δεν είναι πρώτος, τι λένε τα βασικά θεωρήματα, πού χρησιμοποιούνται και ποια προβλήματα μένουν ανοιχτά.
- 23: Το 1643 ο Fermat έγραψε στον Mersenne ότι ο 100.895.598.169 ισούται με 898.423 επί 112.303. Τι ξέρουμε για τη μέθοδό του και τι παραμένει άγνωστο.
- 24: Ο πρώτος Mersenne που βρήκε το 2018 ο Patrick Laroche μέσω του GIMPS έχει 24.862.048 ψηφία και ήταν ο μεγαλύτερος γνωστός πρώτος ως το 2024.
- 25: Ξεκινώντας από το 41 και προσθέτοντας 2, 4, 6, … παίρνουμε 40 πρώτους στη σειρά. Το πολυώνυμο του Euler εξηγεί γιατί ο επόμενος όρος είναι 41 στο τετράγωνο.
- 26: Ο Robert Sacks τοποθέτησε το 1994 τους ακεραίους σε σπείρα του Αρχιμήδη. Οι πρώτοι αριθμοί συγκεντρώνονται σε καμπύλες που δίνουν τετραγωνικά πολυώνυμα.
- 27: Το γνωστό τετράγωνο με άθροισμα 111 περιέχει το 1, που δεν είναι πρώτος. Ποιο είναι το μικρότερο μαγικό τετράγωνο 3×3 με εννέα πραγματικούς πρώτους;
- 28: Αν γράψουμε στη σειρά τους αριθμούς από το 82 ως το 1, προκύπτει πρώτος αριθμός με 155 ψηφία. Για κάθε μικρότερη αφετηρία το αποτέλεσμα είναι σύνθετος.
- 29: Οι 18χρονοι Curt Noll και Laura Nickel βρήκαν το 1978, με τον υπολογιστή ενός πανεπιστημίου, τον πρώτο Mersenne με εκθέτη 21701 και 6533 ψηφία.
- 30: Ο Willans έδωσε το 1964 έναν τύπο που υπολογίζει τον n-οστό πρώτο με παραγοντικά, συνημίτονα και ακέραια μέρη. Εξηγούμε βήμα βήμα γιατί δουλεύει.
- 31: Πού εμφανίζονται πρώτοι αριθμοί στη βιολογία, από τα τζιτζίκια των 13 και 17 χρόνων ως τα αμινοξέα, και πότε πρόκειται απλώς για σύμπτωση.
- 32: Ορθογώνια τρίγωνα με ακέραιες πλευρές όπου η υποτείνουσα και μία κάθετη είναι πρώτοι: ο τύπος τους, τα πρώτα παραδείγματα και αλυσίδες τέτοιων τριγώνων.
- 33: Αν από τον 73939133 αφαιρούμε ένα ένα τα ψηφία από δεξιά, κάθε αριθμός που μένει είναι πρώτος. Είναι ο μεγαλύτερος από τους 83 με αυτή την ιδιότητα.
