# pn4 group A: posts 0–4

## 0 — Goldbach και αριθμοί Fermat
OLD:
```
alt="Αφηρημένη μαθηματική εικόνα ενός φωτεινού δέντρου αριθμών να διακλαδίζεται ατέρμονα προς τα πάνω, με κάθε κλαδί να χωρίζεται σε νέα φύλλα-πρώτους αριθμούς που ποτέ δεν επαναλαμβάνονται"
```
NEW:
```
alt="Χρυσό δέντρο με πολλά φύλλα σε σκούρο πράσινο φόντο και τον τίτλο The Infinity of Prime Numbers"
```
Evidence: Image 00_00 viewed: a golden tree with plain leaves (no numbers) and that English title.

OLD:
```
<p><strong>Επαγωγικό βήμα:</strong> υποθέτοντας ότι ισχύει για n:</p>
```
NEW:
```
<p><strong>Επαγωγικό βήμα:</strong> υποθέτουμε ότι ισχύει για κάποιο \(n\ge1\). Τότε:</p>
```
Evidence: The identity is about n ≥ 1 (for n = 0 there is no factor on the left); the base case is n = 1.

OLD:
```
\[ F_0\cdots F_{n-1}\cdot F_n = (F_n-2)\cdot F_n = (2^{2^n}-1)(2^{2^n}+1) = 2^{2^{n+1}}-1 = F_{n+1}-2 \]
```
NEW:
```
\[ \begin{aligned}
&F_0\cdots F_{n-1}\cdot F_n\\
&\quad= (F_n-2)\cdot F_n\\
&\quad= (2^{2^n}-1)(2^{2^n}+1)\\
&\quad= 2^{2^{n+1}}-1\\
&\quad= F_{n+1}-2
\end{aligned} \]
```
Evidence: Layout (rule 7d): too long for a 390 px phone. Same content. pn4A_calc.py: product F_0…F_{n−1} = F_n − 2 checked for n = 1…8.

OLD:
```
<p>Άρα η σχέση ισχύει για κάθε φυσικό n.</p>
```
NEW:
```
<p>Άρα η σχέση ισχύει για κάθε \(n\ge1\).</p>
```
Evidence: As above: n = 0 is outside the statement.

OLD:
```
<p>Κάθε αριθμός Fermat (πρώτος ή σύνθετος) εισάγει τουλάχιστον έναν νέο πρώτο παράγοντα, που δεν υπήρχε σε κανέναν προηγούμενο.
```
NEW:
```
<p>Κάθε αριθμός Fermat (πρώτος ή σύνθετος) εισάγει τουλάχιστον έναν νέο πρώτο παράγοντα, που δεν υπήρχε σε κανέναν προηγούμενο. Για παράδειγμα, οι μικρότεροι πρώτοι παράγοντες των \(F_0,\ldots,F_6\) είναι οι 3, 5, 17, 257, 65.537, 641 και 274.177.
```
Evidence: Example added. pn4A_calc.py (sympy factorint): smallest prime factors of F_0..F_6 = [3, 5, 17, 257, 65537, 641, 274177]; F_0..F_8 pairwise gcd 1.

OLD:
```
είναι ανά δύο σχετικά πρώτοι (coprime).
```
NEW:
```
είναι ανά δύο σχετικά πρώτοι, δηλαδή δεν έχουν κοινό διαιρέτη μεγαλύτερο από το 1.
```
Evidence: English word in the text; replaced by the definition.

OLD:
```
στις 31 Ιουλίου <strong>1730</strong>. Θεωρείται η πρώτη γνωστή απόδειξη της απειρίας των πρώτων που διαφέρει ουσιαστικά από αυτήν του Ευκλείδη.
```
NEW:
```
στις 31 Ιουλίου <strong>1730</strong> (20 Ιουλίου με το παλιό ημερολόγιο). Φαίνεται ότι είναι η πρώτη απόδειξη της απειρίας των πρώτων που διαφέρει ουσιαστικά από αυτήν του Ευκλείδη.
```
Evidence: R. Meštrović, arXiv 1202.3670, §2.2: «C. Goldbach’s proof presented in a letter to L. Euler in July 20, 1730 … It seems that this was the first proof of IP which essentially differed from that of Euclid». Lemmermeyer’s table of the Euler–Goldbach correspondence (WebSearch result) has July 31, 1730; the difference of 11 days is Julian/Gregorian. t5k.org/notes/proofs/infinite/goldbach.html: «written in a letter to Euler, July 1730».

## 1 — πρώτοι αριθμοί και RSA
OLD:
```
<p>Οι <strong>πρώτοι αριθμοί</strong> – εκείνοι που διαιρούνται μόνο με το 1 και τον εαυτό τους –
```
NEW:
```
<p>Οι <strong>πρώτοι αριθμοί</strong> – οι φυσικοί αριθμοί μεγαλύτεροι από το 1 που διαιρούνται μόνο με το 1 και τον εαυτό τους –
```
Evidence: The definition as written includes 1, which is not prime (Wikipedia «Prime number»: «a natural number greater than 1 that is not a product of two smaller natural numbers»).

OLD:
```
Πρόσφατα, το project <strong>Great Internet Mersenne Prime Search (GIMPS)</strong> ανακάλυψε τον μεγαλύτερο γνωστό πρώτο: τον αριθμό <span class="math">2<sup>77.232.917</sup> - 1</span>, με <strong>23.249.425 ψηφία</strong>. Αυτός ο γίγαντας, που θα γέμιζε ~9.000 σελίδες βιβλίου, ξεπερνά κατά πολύ τον αριθμό ατόμων στο παρατηρήσιμο σύμπαν (λιγότερα από 100 ψηφία).
```
NEW:
```
<p>Ως τον Δεκέμβριο του 2026 ο μεγαλύτερος γνωστός πρώτος είναι ο <span class="math">2<sup>136.279.841</sup> − 1</span>, με <strong>41.024.320 ψηφία</strong>. Τον βρήκε στις 12 Οκτωβρίου 2024 ο Luke Durant, μέσα από το πρόγραμμα εθελοντών <strong>Great Internet Mersenne Prime Search (GIMPS)</strong>. Για σύγκριση, το πλήθος των ατόμων στο παρατηρήσιμο σύμπαν εκτιμάται γύρω στο 10<sup>80</sup>, ένας αριθμός με μόλις 81 ψηφία.</p><p>Το ίδιο πρόγραμμα είχε ανακοινώσει τον Ιανουάριο του 2018 το τότε ρεκόρ, τον <span class="math">2<sup>77.232.917</sup> − 1</span>, με <strong>23.249.425 ψηφία</strong>, που σύμφωνα με τα δημοσιεύματα της εποχής θα γέμιζε περίπου 9.000 σελίδες βιβλίου. Το ρεκόρ αυτό έχει σπάσει από τότε δύο φορές.
```
Evidence: t5k.org/largest.html (26 Dec 2026): rank 1 «2^136279841−1 41024320 … 2024 Mersenne 52?», rank 2 2^82589933−1 (2018), rank 3 2^77232917−1 23249425. mersenne.org press M136279841: «Luke Durant, from San Jose, California, found the prime on October 12th». Digits recomputed: 23249425, 41024320. Atoms: Wikipedia «Observable universe»: «approximately 10^80 hydrogen atoms». 9,000 pages: press of January 2018 (earthsky.org and others: «an entire shelf of books totaling 9,000 pages»).

OLD:
```
 χρειάστηκε 14 χρόνια υπολογισμών για να τον επιβεβαιώσει.<p></p>
```
NEW:
```
, στον υπολογιστή του οποίου βρέθηκε, συμμετείχε στην αναζήτηση πάνω από 14 χρόνια. Η ίδια η απόδειξη ότι ο αριθμός είναι πρώτος χρειάστηκε έξι ημέρες συνεχούς υπολογισμού σε έναν κοινό υπολογιστή.</p>
```
Evidence: https://www.mersenne.org/primes/press/M77232917.html : «he has been hunting for big primes with GIMPS for over 14 years»; «The primality proof took six days of non-stop computing on a PC with an Intel i5-6600 CPU».

OLD:
```
<p>Κάθε φυσικός αριθμός &gt;1 αναλύεται μοναδικά σε γινόμενο πρώτων (<em>Θεώρημα Θεμελιώδους Αριθμητικής</em>).
```
NEW:
```
<p>Κάθε φυσικός αριθμός μεγαλύτερος από το 1 αναλύεται με μοναδικό τρόπο, αν δεν μετρά η σειρά, σε γινόμενο πρώτων (<em>Θεμελιώδες Θεώρημα της Αριθμητικής</em>).
```
Evidence: Garbled name of the theorem; uniqueness is up to order (2·5·7 = 7·2·5).

OLD:
```
<h2>1. Θεμελιώδης Αποσύνθεση: Η Δύναμη της Παραγοντοποίησης</h2>
```
NEW:
```
<h2>1. Η παραγοντοποίηση σε πρώτους</h2>
```
Evidence: Clumsy heading («Θεμελιώδης Αποσύνθεση»).

OLD:
```
γίνεται υπολογιστικά ανυπέρβλητη για ημιπρώτους με εκατοντάδες ψηφία – βάση της σύγχρονης κρυπτογράφησης.
```
NEW:
```
γίνεται πρακτικά αδύνατη για γινόμενα δύο μεγάλων πρώτων με περισσότερα από 600 ψηφία. Ως τον Δεκέμβριο του 2026 οι μεγαλύτεροι τέτοιοι αριθμοί των διαγωνισμών RSA που έχουν παραγοντοποιηθεί έχουν 270 ψηφία.
```
Evidence: «Εκατοντάδες ψηφία» is false: numbers of 232–270 digits have been factored. Wikipedia «Integer factorization»: «The largest such semiprime yet factored was RSA-896, an 896-bit number with 270 decimal digits, in September 2026»; «RSA numbers»: RSA-270 factored 12 Nov 2026, «As of November 2026, the smallest 26 of the 54 listed numbers have been factored».

OLD:
```
<p>Το 1978, οι Rivest, Shamir και Adleman δημιούργησαν το <strong>
```
NEW:
```
<p>Το 1977 οι Rivest, Shamir και Adleman παρουσίασαν (και το 1978 δημοσίευσαν σε περιοδικό) το <strong>
```
Evidence: Wikipedia «RSA cryptosystem»: «who publicly described the algorithm in 1977»; journal paper: Communications of the ACM 21 (2), February 1978.

OLD:
```
που επιτρέπει ασφαλή ανταλλαγή δεδομένων (π.χ. αριθμούς καρτών) online.
```
NEW:
```
που επιτρέπει σε δύο ανθρώπους να ανταλλάσσουν δεδομένα με ασφάλεια στο διαδίκτυο (π.χ. αριθμούς καρτών), χωρίς να έχουν συμφωνήσει από πριν κοινό κλειδί.
```
Evidence: Grammar and English word; explains the heading «χωρίς προηγούμενη συνάντηση».

OLD:
```
<li>Ο Υ κρυπτογραφεί μήνυμα με <span class="math">n</span>.</li>
```
NEW:
```
<li>Ο Υ κρυπτογραφεί το μήνυμα με το <span class="math">n</span> και έναν δημόσιο εκθέτη.</li>
```
Evidence: RSA encryption is c ≡ m^e (mod n) with public key (n, e) (Wikipedia «RSA cryptosystem»).

OLD:
```
 – task που, για <span class="math">n</span> με 617+ ψηφία (2048-bit), απαιτεί δισεκατομμύρια χρόνια με κλασικούς υπερυπολογιστές.</p>
```
NEW:
```
. Για <span class="math">n</span> με 617 ψηφία (2048 bit) αυτό είναι σήμερα ανέφικτο με κλασικούς υπολογιστές. Για σύγκριση, η παραγοντοποίηση του RSA-250, με 250 ψηφία, απαίτησε το 2020 περίπου 2.700 έτη ενός πυρήνα επεξεργαστή.</p>
```
Evidence: pn4A_calc.py: a 2048-bit number has 617 digits. 2,700 core-years for RSA-250 (829 bits): Boudot et al., arXiv 2006.06197, and Wikipedia «RSA cryptosystem» («took about 2,700 CPU-years»). «Billions of years» had no source and no unit (it depends on the number of machines).

OLD:
```
<td><span class="math">O(log n)</span></td>
```
NEW:
```
<td>Το πολύ <span class="math">O((log n)<sup>2</sup>)</span></td>
```
Evidence: Schoolbook multiplication of k-digit numbers needs O(k²) digit operations, k ~ log n (Wikipedia «Multiplication algorithm»); O(log n) is wrong. Time «μικροδευτερόλεπτα»: measured 0.76 μs for two 1024-bit numbers in python.

OLD:
```
<td>Εκθετική (GNFS)</td>
```
NEW:
```
<td>Υποεκθετική (GNFS)</td>
```
Evidence: Wikipedia «General number field sieve»: «The running time of the number field sieve is super-polynomial, but sub-exponential in the size of the input».

OLD:
```
<td>&gt;10<sup>18</sup> χρόνια</td>
```
NEW:
```
<td>Της τάξης των 10<sup>14</sup>–10<sup>15</sup> ετών ενός πυρήνα (χονδρική εκτίμηση)</td>
```
Evidence: pn4A_calc.py: scaling the RSA-250 effort with the GNFS formula exp((64/9)^(1/3)(ln n)^(1/3)(ln ln n)^(2/3)), o(1) ignored: ratio 2048/829 bit = 2.33·10^11, times 2,700 = 6.3·10^14 core-years.

OLD:
```
Ασφαλίζει κρυπτονομίσματα και ιδιωτικές συνδέσεις.</li>
```
NEW:
```
Προστατεύουν κρυπτονομίσματα και ιδιωτικές συνδέσεις. Το Bitcoin δεν χρησιμοποιεί RSA αλλά ελλειπτικές καμπύλες, που ορίζονται κι αυτές με έναν μεγάλο πρώτο αριθμό.</li>
```
Evidence: Grammar (two subjects). The list stands under the RSA story, but Bitcoin signs with ECDSA/Schnorr on secp256k1, a curve over the prime field with p = 2^256 − 2^32 − 977 (Wikipedia «Secp256k1», «Bitcoin protocol»; sympy isprime(p) = True).

OLD:
```
<p>Σήμερα αρκούν πρώτοι ~300–617 ψηφίων. Ο νέος Mersenne (23 εκατομμύρια ψηφία) είναι <strong>θεωρητικός θησαυρός</strong>, όχι άμεσα εφαρμόσιμος.</p>
```
NEW:
```
<p>Για το RSA με κλειδιά 2048 έως 4096 bit χρειάζονται πρώτοι με περίπου 309 έως 617 ψηφία. Οι γιγάντιοι πρώτοι του Mersenne, με δεκάδες εκατομμύρια ψηφία, έχουν <strong>θεωρητικό ενδιαφέρον</strong> και δεν χρησιμοποιούνται στην κρυπτογράφηση.</p>
```
Evidence: pn4A_calc.py: 1024-bit primes have 308–309 digits (309 when the product has 2048 bits), 2048-bit ones 617. mersenne.org press 2018: «At present there are few practical uses for this new large prime».

OLD:
```
</strong> μπορεί να παραγοντοποιήσει σε πολυωνυμικό χρόνο. Λύση:
```
NEW:
```
</strong> (1994) θα μπορούσε να παραγοντοποιεί αριθμούς σε πολυωνυμικό χρόνο, αν κατασκευαστεί αρκετά μεγάλος κβαντικός υπολογιστής. Λύση:
```
Evidence: Wikipedia «RSA cryptosystem»: «In 1994, Peter Shor showed that a quantum computer – if one could ever be practically created for the purpose – would be able to factor in polynomial time».

OLD:
```
όχι απαραίτητα σε μεγαλύτερους πρώτους.</p>
```
NEW:
```
όχι απαραίτητα σε μεγαλύτερους πρώτους. Τον Δεκέμβριο του 2026 οι αμερικανικές αρχές και μεγάλες εταιρείες τεχνολογίας κάλεσαν να επιταχυνθεί η μετάβαση σε αυτήν.</p>
```
Evidence: https://www.aljazeera.com/news/2026/12/3/tech-giants-urge-shift-to-post-quantum-encryption-after-us-govt-warning and Wikipedia «RSA cryptosystem», «Recommended transition away from RSA cryptography» (2 Dec 2026).

OLD:
```
«Τα καθαρά μαθηματικά είναι εν γένει σαφώς πιο χρήσιμα από τα εφαρμοσμένα. Ο λόγος για τον οποίο συμβαίνει αυτό είναι ότι χρησιμότερο όλων είναι η τεχνική, και η μαθηματική τεχνική διδάσκεται κυρίως μέσα από τα καθαρά μαθηματικά.»<br />
```
NEW:
```
«Τα καθαρά μαθηματικά είναι σε γενικές γραμμές σαφώς πιο χρήσιμα από τα εφαρμοσμένα. […] Γιατί αυτό που είναι χρήσιμο πάνω απ’ όλα είναι η <em>τεχνική</em>, και η μαθηματική τεχνική διδάσκεται κυρίως μέσα από τα καθαρά μαθηματικά.»<br />
```
Evidence: Genuine: Wikiquote «G. H. Hardy», A Mathematician’s Apology, ch. 26: «[P]ure mathematics is on the whole distinctly more useful than applied. [...] For what is useful above all is technique, and mathematical technique is taught mainly through pure mathematics.» The Greek joined the two parts with words that are not Hardy’s.

OLD:
```
target="_blank">G.H. Hardy</a></strong>
```
NEW:
```
target="_blank">G.H. Hardy</a></strong>, <em>A Mathematician’s Apology</em>, κεφ. 26
```
Evidence: Source of the quotation (as above).

OLD:
```
<p>Η ανακάλυψη Mersenne πρώτων τροφοδοτεί:</p>
```
NEW:
```
<p>Η μελέτη και η αναζήτηση των πρώτων αριθμών τροφοδοτεί:</p>
```
Evidence: Finding single Mersenne primes says nothing about the Riemann hypothesis; the list is true of the study of primes in general.

OLD:
```
<li>Κατανόηση κατανομής πρώτων (<em><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Riemann+Hypothesis&amp;bbid=7136655045781905113&amp;bpid=6871717362761011555" target="_blank">Riemann Hypothesis</a></em>).</li>
```
NEW:
```
<li>Την κατανόηση της κατανομής των πρώτων, με κέντρο την υπόθεση του Riemann. Τον Νοέμβριο του 2026 δημοσιεύτηκε <a href="https://www.eisatopon.gr/2026/11/ai-17.html">απόδειξή της</a>, ελεγμένη από υπολογιστή στη γλώσσα Lean· η αξιολόγηση για το βραβείο του Ινστιτούτου Clay συνεχίζεται.</li>
```
Evidence: MathWorld «Riemann Hypothesis» (26 Dec 2026): «Levent Alpöge (2026a) proved the Riemann hypothesis working with Anthropic’s Claude and released the proof in Lean on November 20, 2026 … Its prize evaluation continues». The link is the blog’s own live post (pn_done.txt). The google link was inside the replaced item.

OLD:
```
<li>Έμπνευση για distributed computing (GIMPS: &gt;1 εκατομμύριο εθελοντές).</li>
```
NEW:
```
<li>Τον κατανεμημένο υπολογισμό: στο GIMPS χιλιάδες εθελοντές προσφέρουν τον χρόνο των υπολογιστών τους.</li>
```
Evidence: mersenne.org press releases 2018 and 2024: «thousands of volunteers using free GIMPS software»; «>1 million volunteers» not found (Wikipedia gives 3.2 million registered machines, not people).

OLD:
```
<table>
```
NEW:
```
<table style="border-collapse: collapse; font-size: 13px; line-height: 1.5; margin: 16px 0px; width: 100%;" cellpadding="4" border="1">
```
Evidence: Layout: the bare table was wider than a 390 px phone (measured in Chromium) and had no lines between the cells.

## 2 — πρώτοι χωρίς το 7 (Maynard)
OLD:
```
alt="Ο μαθηματικός James Maynard, γνωστός για την απόδειξή του ότι υπάρχουν άπειροι πρώτοι χωρίς το ψηφίο 7, συνδέει μουσική, κύματα και γεωμετρία."
```
NEW:
```
alt="Μουσικό κλειδί και έγχορδο όργανο πάνω σε παρτιτούρες"
```
Evidence: Image 02_00 viewed: a clef and a string instrument on sheet music; Maynard is not in it.

OLD:
```
Το αποτέλεσμα αυτό, που παρουσιάστηκε στο <strong data-end="557" data-start="523">Ευρωπαϊκό Συνέδριο Μαθηματικών</strong> το 2016, ήταν αρκετό για να του χαρίσει ένα από τα σημαντικότερα βραβεία της <strong data-end="671" data-start="635">Ευρωπαϊκής Μαθηματικής Εταιρείας</strong>.
```
NEW:
```
Το αποτέλεσμα αυτό παρουσιάστηκε το 2016 στο <strong>Ευρωπαϊκό Συνέδριο Μαθηματικών</strong> στο Βερολίνο, όπου ο Maynard πήρε ένα από τα βραβεία της <strong>Ευρωπαϊκής Μαθηματικής Εταιρείας</strong>, κυρίως για τη δουλειά του στα μικρά κενά ανάμεσα στους πρώτους, και δημοσιεύτηκε το 2019 στο περιοδικό <em>Inventiones Mathematicae</em>. Το 2022 ο Maynard τιμήθηκε με το μετάλλιο Fields.
```
Evidence: The prize was not given for the missing digit. Judges’ words, https://www.maths.ox.ac.uk/node/16441 : «his remarkable and deep results in analytic number theory, dealing especially with the distribution of primes. He is recognised in particular for his new proof, with improved estimates, of the ‘small gaps between the primes theorem’». Paper: «Primes with restricted digits», Invent. math. 217, 127–218 (2019), doi 10.1007/s00222-019-00865-6 (Crossref). Fields Medal 2022: Wikipedia «James Maynard (mathematician)». Congress in Berlin, July 2016: https://plus.maths.org/content/primes-without-7s .

OLD:
```
—αριθμοί που διαιρούνται μόνο με τον εαυτό τους και το 1—
```
NEW:
```
—αριθμοί μεγαλύτεροι από το 1 που διαιρούνται μόνο με τον εαυτό τους και το 1—
```
Evidence: 1 is not a prime.

OLD:
```
Όλοι οι άλλοι φυσικοί αριθμοί μπορούν
```
NEW:
```
Όλοι οι άλλοι φυσικοί αριθμοί από το 2 και πάνω μπορούν
```
Evidence: 0 and 1 are excluded.

OLD:
```
<br data-end="909" data-start="906" />&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; 24 = 2 × 2 × 2 × 3<br data-end="930" data-start="927" />&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; 110 = 2 × 5 × 11</p>
```
NEW:
```
</p><p style="text-align: center;">24 = 2 × 2 × 2 × 3<br />110 = 2 × 5 × 11</p>
```
Evidence: Rows of 52 &nbsp; pushed the products out of place on a phone. Both products recomputed: correct.

OLD:
```
Αυτά τα ερωτήματα συνδέονται με το περίφημο <strong data-end="1218" data-start="1195">Υπόθεμα του Riemann</strong>
```
NEW:
```
Αυτά τα ερωτήματα συνδέονται με την περίφημη <strong data-end="1218" data-start="1195">Υπόθεση του Riemann</strong>
```
Evidence: Wrong word: the Greek name is «υπόθεση» (Riemann hypothesis).

OLD:
```
δύο από τα πιο διάσημα προβλήματα της μαθηματικής επιστήμης.
```
NEW:
```
δύο από τα πιο διάσημα προβλήματα της μαθηματικής επιστήμης. Για την πρώτη δημοσιεύτηκε τον Νοέμβριο του 2026 <a href="https://www.eisatopon.gr/2026/11/ai-17.html">απόδειξη ελεγμένη από υπολογιστή</a>, που η αξιολόγησή της συνεχίζεται· η δεύτερη παραμένει ανοιχτή.
```
Evidence: MathWorld «Riemann Hypothesis» (26 Dec 2026): «Levent Alpöge (2026a) proved the Riemann hypothesis … released the proof in Lean on November 20, 2026 … Its prize evaluation continues». MathWorld «Twin Prime Conjecture» (last updated 22 Dec 2026): «It is not known if there are infinitely many such primes».

OLD:
```
alt="Οι πρώτοι αριθμοί χωρίς το 7: Η ανακάλυψη του James Maynard και η «μουσική» των αριθμών"
```
NEW:
```
alt="Ο μαθηματικός James Maynard"
```
Evidence: Image 02_01: his portrait.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><i>James Maynard</i></div>
```
NEW:
```
<div style="text-align: center;"><i>James Maynard</i></div>
```
Evidence: Layout rule: no text inside div.separator.

OLD:
```
Όπως εξηγεί ο ίδιος, «οι περισσότεροι μεγάλοι αριθμοί περιέχουν πολλά 7 — το να μην έχει κανένα είναι σπάνιο. Παρόλα αυτά, κατάφερα να δείξω ότι υπάρχουν άπειροι τέτοιοι πρώτοι».
```
NEW:
```
Όπως εξηγεί ο ίδιος, «η συντριπτική πλειονότητα των μεγάλων αριθμών έχει μέσα πάρα πολλά 7, οπότε το να μην έχει κανένα είναι σπάνια ιδιότητα για έναν ακέραιο». Πράγματι, από τους 168 πρώτους κάτω από το 1.000 δεν έχουν 7 οι 100, ενώ από τους 664.579 κάτω από τα 10 εκατομμύρια μόνο οι 266.823. Παρ’ όλα αυτά, ο Maynard έδειξε ότι τέτοιοι πρώτοι υπάρχουν άπειροι.
```
Evidence: Plus: «The vast majority of big numbers have lots and lots of 7s in them, so having no 7s is a rare property for any whole number to have.» The second sentence of the Greek quotation is not Maynard’s. pn4A_calc.py: 100 of 168 primes below 10^3, 266823 of 664579 below 10^7.

OLD:
```
Όπως λέει ο Maynard, «αν οι πρώτοι αριθμοί ταλαντώνονταν με έναν συγκεκριμένο τρόπο, θα υπήρχαν αντίστοιχες “νότες” που θα το αποκάλυπταν».
```
NEW:
```
Όπως λέει ο Maynard, «αν το πλήθος των πρώτων ταλαντωνόταν με έναν ορισμένο τρόπο, θα το έβρισκα ως κάποια “νότα” συνδεδεμένη με τους πρώτους αριθμούς».
```
Evidence: Plus: «If the number of primes oscillated in a certain way, I’d find this as some ‘note’ associated to the prime numbers.»

OLD:
```
alt="Από τη Μουσική στη Θεωρία Αριθμών"
```
NEW:
```
alt="Εξώφυλλο του βιβλίου The Music of the Primes του Marcus du Sautoy"
```
Evidence: Image 02_02: the book cover.

OLD:
```
height:auto;width:680px;max-width:100%;
```
NEW:
```
height:auto;width:300px;max-width:100%;
```
Evidence: The cover (1078×1600) at 680 px wide is about 1,000 px high; 300 px, like the portrait, is enough.

OLD:
```
alt="Από τη Μουσική στην Εικόνα"
```
NEW:
```
alt="Κόκκινο ορθογώνιο παραλληλεπίπεδο μέσα σε τρισδιάστατο πλέγμα σημείων"
```
Evidence: Image 02_03 viewed.

OLD:
```
υποδεικνύει αν εμφανίζονται «ανωμαλίες» στις εξισώσεις — σαν να αλλάζει η ένταση μιας μουσικής νότας.
```
NEW:
```
υποδεικνύει αν υπάρχουν ενοχλητικοί όροι στις εξισώσεις: αν τα σημεία είναι ασυνήθιστα πολλά, οι αντίστοιχες «νότες» μπορεί να ακούγονται πολύ πιο δυνατά και να δημιουργούν πρόβλημα στην απόδειξη.
```
Evidence: Plus: «the ‘notes’ associated to prime numbers were very quiet and didn’t cause a disturbance in the equations I was looking at, unless a certain cuboid had unusually many [lattice] points inside it … these different notes would be much louder and cause lots of problems in my equations».

OLD:
```
Όπως λέει ο Maynard, «κανείς δεν θα συνέδεε τους πρώτους αριθμούς με τη μουσική ή με ένα κυβικό σχήμα γεμάτο σημεία — κι όμως, όλα αυτά μπορούν να ενοποιηθούν σε ένα αρμονικό μαθηματικό σύνολο».
```
NEW:
```
Όπως λέει ο Maynard, «αν πεις “πρώτοι αριθμοί”, κανείς δεν σκέφτεται τη μουσική και κανείς δεν σκέφτεται παραλληλεπίπεδα με σημεία μέσα τους. Αποδεικνύεται όμως ότι όλα αυτά μπορούν να συνδεθούν μεταξύ τους».
```
Evidence: Plus: «If you say ‘prime numbers’ nobody thinks music and nobody thinks cuboids with points in them. But it turns out that all of these things can be related to each other». The «αρμονικό μαθηματικό σύνολο» is not in the source.

OLD:
```
<p>










</p>
```
NEW:
```

```
Evidence: Empty paragraph.

OLD:
```
τις μελωδίες τους.</p>
```
NEW:
```
τις μελωδίες τους.</p>
<p style="font-size: 15px;">Τα λόγια του Maynard είναι από τη συνέντευξή του στη Marianne Freiberger: <a href="https://plus.maths.org/content/primes-without-7s" target="_blank"><em>Primes without 7s</em></a>, περιοδικό Plus, 1 Αυγούστου 2016.</p>
```
Evidence: The article follows this source closely and did not name it. Page fetched (200): «Primes without 7s, Marianne Freiberger, 1 August, 2016 … She interviewed James Maynard at the European Congress of Mathematics in Berlin in July 2016».

## 3 — τι είναι οι πρώτοι
OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
```
NEW:
```
<div style="text-align: justify;">
```
Evidence: Layout rule: the whole article stood inside a div.separator (the theme breaks text in it into columns). The closing tag stays.

OLD:
```
alt="Οι Πρώτοι Αριθμοί – Τα «άτομα» της Αριθμητικής"
```
NEW:
```
alt="Διαφημιστική πινακίδα σε δρόμο πόλης με τις λέξεις Prime Numbers"
```
Evidence: Image 03_00 viewed.

OLD:
```
είναι οι αριθμοί που διαιρούνται ακριβώς μόνο με τον
```
NEW:
```
είναι οι φυσικοί αριθμοί μεγαλύτεροι από το 1 που διαιρούνται μόνο με τον
```
Evidence: The definition as written includes 1, against the note further down; «ακριβώς μόνο» is clumsy.

OLD:
```
υπάρχει μόνο ένας τρόπος: ένα κουτί με
```
NEW:
```
υπάρχει μόνο ένας τρόπος (1×13): ένα κουτί με
```
Evidence: Precision; divisors(13) = [1, 13], divisors(12) = [1, 2, 3, 4, 6, 12] (pn4A_calc.py).

OLD:
```
<strong data-end="759" data-start="747">Απάντηση</strong>
```
NEW:
```
<strong data-end="759" data-start="747">Οι πρώτοι αριθμοί ως το 100</strong>
```
Evidence: «Απάντηση» without any question in the post.

OLD:
```
<strong data-end="802" data-start="765">πρώτοι αριθμοί μικρότεροι του 100</strong> είναι:
```
NEW:
```
<strong data-end="802" data-start="765">πρώτοι αριθμοί μικρότεροι του 100</strong> είναι 25:
```
Evidence: pn4A_calc.py: primerange(100) gives exactly the printed list, 25 primes.

OLD:
```
(Θεμελιώδες Θεώρημα της Αριθμητικής).
```
NEW:
```
(Θεμελιώδες Θεώρημα της Αριθμητικής). Αν το 1 ήταν πρώτος, θα είχαμε 6 = 2 × 3 = 1 × 2 × 3 = 1 × 1 × 2 × 3 και ούτω καθεξής.
```
Evidence: Shows the reason (same explanation as pn1#22).

OLD:
```
Κάθε φυσικός αριθμός αναλύεται μοναδικά σε γινόμενο πρώτων.
```
NEW:
```
Κάθε φυσικός αριθμός μεγαλύτερος από το 1 αναλύεται σε γινόμενο πρώτων με μοναδικό τρόπο, αν δεν μετρά η σειρά.
```
Evidence: 1 is excluded; uniqueness up to order.

OLD:
```
Δεν υπάρχει απλός κανόνας για την κατανομή τους· σχετίζονται με μεγάλα προβλήματα (Riemann, διδύμων πρώτων).
```
NEW:
```
Το θεώρημα των πρώτων αριθμών περιγράφει πόσο αραιώνουν κατά μέσο όρο, όχι όμως πού ακριβώς βρίσκεται ο επόμενος. Σχετίζονται με μεγάλα προβλήματα, όπως η υπόθεση του Riemann και η εικασία των δίδυμων πρώτων.
```
Evidence: «No rule for their distribution» is too strong: MathWorld «Prime Number Theorem», π(x) ~ x/ln x (proved 1896). No statement open/solved is made.

## 4 — πηλίκο με εκθέτη 2017
OLD:
```
    \[
      a^{2017}+b^{2017}
      \qquad\text{και}\qquad
      \frac{a^{2017}+b^{2017}}{a+b}.
    \]
```
NEW:
```
    \[
      a^{2017}+b^{2017}
      \quad\text{και}\quad
      \frac{a^{2017}+b^{2017}}{a+b}.
    \]
```
Evidence: Layout only: less space for the phone.

OLD:
```
κάθε πρώτος διαιρέτης του \(Q\) διαιρεί αυτομάτως και τον πρώτο αριθμό.
```
NEW:
```
κάθε πρώτος διαιρέτης του \(Q\) διαιρεί αυτομάτως και τον \(a^{2017}+b^{2017}\).
```
Evidence: «Τον πρώτο αριθμό» (= the first number) reads as «the prime number».

OLD:
```
        Q=\frac{a^{2017}+b^{2017}}{a+b}
        =a^{2016}-a^{2015}b+\cdots-ab^{2015}+b^{2016}.
```
NEW:
```
        \begin{aligned}
        Q&=\frac{a^{2017}+b^{2017}}{a+b}\\
        &=a^{2016}-a^{2015}b+\cdots\\
        &\quad-ab^{2015}+b^{2016}.
        \end{aligned}
```
Evidence: Layout (rule 7d): too wide for a phone. The factorisation is right (odd exponent).

OLD:
```
άρα \(q\mid Q\).</p>
```
NEW:
```
άρα \(q\mid Q\).</p>

    <p><strong>Παράδειγμα.</strong> Ο μικρότερος πρώτος της δεύτερης μορφής είναι ο \(8069=2\cdot4034+1\). Για \(a=4,\ b=1\) ο \(8069\) διαιρεί τον \(4^{2017}+1\), ενώ δεν διαιρεί το \(a+b=5\). Άρα διαιρεί και το πηλίκο.</p>
```
Evidence: pn4A_calc.py: primes ≡ 1 mod 4034 start 8069, 36307, 48409; Q(4,1) mod 8069 = 0 by exact integers. Exhaustive test q < 20000, a < 60, b < 12 (all residues for q < 60): only 2017 and primes ≡ 1 mod 4034 occur; Q odd for all coprime a, b < 40; 2017 | Q(1, 2016).

OLD:
```
        \boxed{\ q=2017
        \quad\text{ή}\quad
        q\equiv1\pmod{4034}\ }.
```
NEW:
```
        \boxed{\begin{gathered}q=2017\\
        \text{ή}\quad q\equiv1\pmod{4034}\end{gathered}}
```
Evidence: Layout: the bold 20px box overflows inside the solution frame on a phone. Same result.

OLD:
```
\[t^{2017}\equiv1\pmod q,\qquad t\not\equiv1\pmod q.\]
```
NEW:
```
\[\begin{gathered}t^{2017}\equiv1\pmod q,\\ t\not\equiv1\pmod q.\end{gathered}\]
```
Evidence: Layout (rule 7d): 384 px wide in a 320 px frame on a 390 px phone (measured in Chromium). Same content.

## TITLE 0: Άπειροι πρώτοι αριθμοί: Η απόδειξη του Goldbach με τους αριθμούς Fermat (1730)
## TITLE 1: Πρώτοι αριθμοί και κρυπτογραφία RSA: Γιατί η παραγοντοποίηση προστατεύει το διαδίκτυο
## TITLE 2: Πρώτοι αριθμοί χωρίς το ψηφίο 7: Γιατί είναι άπειροι και τι απέδειξε ο James Maynard
## TITLE 3: Τι είναι οι πρώτοι αριθμοί: Το παράδειγμα με τα αυγά και η λίστα ως το 100
## TITLE 4: Ποιοι πρώτοι διαιρούν και τον a²⁰¹⁷ + b²⁰¹⁷ και το πηλίκο (a²⁰¹⁷ + b²⁰¹⁷)/(a + b);

## DESC
- 0: Η απόδειξη του Goldbach (1730) ότι οι πρώτοι αριθμοί είναι άπειροι, με το ότι οι αριθμοί Fermat δεν έχουν ανά δύο κοινό πρώτο διαιρέτη.
- 1: Πώς οι μεγάλοι πρώτοι αριθμοί στηρίζουν το RSA, πόσο δύσκολη είναι η παραγοντοποίηση και ποιος είναι ο μεγαλύτερος γνωστός πρώτος.
- 2: Ο James Maynard απέδειξε ότι υπάρχουν άπειροι πρώτοι χωρίς το ψηφίο 7, και το ίδιο για κάθε ψηφίο, με ανάλυση Fourier και σημεία ενός πλέγματος.
- 3: Τι είναι οι πρώτοι αριθμοί, με το παράδειγμα των 12 και 13 αυγών, οι 25 πρώτοι κάτω από το 100 και γιατί το 1 δεν είναι πρώτος.
- 4: Άσκηση με πλήρη λύση: ποιοι πρώτοι διαιρούν τον a²⁰¹⁷ + b²⁰¹⁷ και το πηλίκο του με το a + b, όταν οι a, b είναι πρώτοι μεταξύ τους.

## IMG 1: what is wrong and what should be shown
The picture 01_00.jpg (Grok mark) shows «2^77 232,917 –1» with only the 77 as exponent, the headline «The Largest Known Prime Number … as of my last update in 2023» and unreadable English text. The right number is 2^77,232,917 − 1, and already since December 2018 it was not the record (2^82,589,933 − 1). The edit in post 1 removes it. If a replacement is wanted: a clean card with 2¹³⁶²⁷⁹⁸⁴¹ − 1 (whole number in the exponent, «41.024.320 ψηφία», «ο μεγαλύτερος γνωστός πρώτος, Δεκέμβριος 2026») or a plain p × q = n scheme with a lock. If the picture is kept, skip that one edit; nothing else depends on it. After removal the post has no thumbnail.

## IMG 3: optional
The billboard «Prime Numbers» is decorative and not wrong. A better picture would show the article’s own example: 12 eggs in boxes 3×4 and 2×6, and 13 eggs in one row 1×13.

## UNVERIFIED
Nothing left as an open doubt in the texts. The figure of 10^14–10^15 core-years in post 1 is my own extrapolation (formula in the evidence), labelled as rough in the text.

## NOTES
- No duplicates, no dead links, no drafts. All five posts have 0 comments.
- 0: Goldbach’s proof exists in the label only as one line in the list of proofs pn2#17 (Greek PDF); no other post gives it. Keep.
- 3: same subject as pn1#22 (post https://www.eisatopon.gr/2026/08/blog-post_993.html, live), which has the record, Mersenne/Fermat primes and open problems, while this one has the egg boxes and the reason why 1 is excluded. Different content, keep both.
- 4: the solution was checked step by step and by computer; it is complete and correct. The chalkboard picture has meaningless scribbles, only «Prime Factors» is readable; decorative.
- 2: the article is a close paraphrase of the Plus article; the source line is now added. Decorative pictures 02_00 to 02_03 are not wrong.
- 1: the URL has 2019, the raw date is 2025-11-01; the text was the news of January 2018.
- 0: statement F_5 = 4294967297 = 641 × 6700417 recomputed, correct.
