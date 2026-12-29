# eu3 group C (eu3-B in eu_map.md)

## 0 — Βίντεο: το γινόμενο του Euler
OLD:
```
</iframe></div></div>
</article>
```
NEW:
```
</iframe></div></div>
<p>Το γινόμενο του Euler συνδέει τη σειρά όλων των θετικών ακεραίων με τους πρώτους αριθμούς. Για κάθε πραγματικό \(s&gt;1\) ισχύει</p>
\[\sum_{n=1}^{\infty}\frac1{n^s}=\prod_{p}\frac1{1-p^{-s}},\]
<p>όπου το \(p\) διατρέχει όλους τους πρώτους αριθμούς. Η ισότητα εκφράζει με μια σειρά και ένα γινόμενο το ότι κάθε ακέραιος μεγαλύτερος του 1 αναλύεται με έναν μόνο τρόπο σε πρώτους παράγοντες.</p>
<p>Για \(s=2\) το άθροισμα είναι \(\frac{\pi^2}6\approx1{,}6449\). Με τους πρώτους 2, 3, 5 και 7 το γινόμενο είναι ήδη περίπου \(1{,}5951\).</p>
<p>Το βίντεο «The Riemann Hypothesis | Ep. 1: The Euler Product» είναι από το κανάλι Lemmaxiom στο YouTube και έχει αγγλικό τίτλο. Είναι το πρώτο επεισόδιο μιας σειράς για την υπόθεση Riemann.</p>
</article>
```
Evidence: Bare video. oEmbed 200: «The Riemann Hypothesis | Ep. 1: The Euler Product», author Lemmaxiom. Wikipedia «Riemann zeta function»: «Both sides of the Euler product formula converge for Re(s) > 1». mpmath: zeta(2)=1.6449341, product over 2,3,5,7 = 1.5950521.

## 1 — Σχέση ζ(x)Γ(x)
OLD:
```
<a href="https://en.wikipedia.org/wiki/Riemann_zeta_function">Riemann zeta function</a>
```
NEW:
```
<p>Η εικόνα συνδέει τη συνάρτηση ζήτα του Riemann με τη συνάρτηση Γάμμα:</p>
\[\zeta(x)\,\Gamma(x)=\int_0^{\infty}\frac{u^{x-1}}{e^u-1}\,du,\qquad x&gt;1.\]
<p><strong>Διόρθωση στην εικόνα:</strong> πάνω από το «=» γράφει \(x&gt;0\), αλλά το σωστό είναι \(x&gt;1\). Κοντά στο \(u=0\) είναι \(e^u-1\approx u\), άρα η συνάρτηση μέσα στο ολοκλήρωμα μοιάζει με \(u^{x-2}\). Το ολοκλήρωμα συγκλίνει μόνο όταν \(x&gt;1\).</p>
<p><strong>Απόδειξη.</strong> Για \(u&gt;0\) η γεωμετρική σειρά δίνει</p>
\[\frac1{e^u-1}=\sum_{n=1}^{\infty}e^{-nu}.\]
<p>Με την αντικατάσταση \(t=nu\) βρίσκουμε</p>
\[\int_0^{\infty}u^{x-1}e^{-nu}\,du=\frac{\Gamma(x)}{n^x}.\]
<p>Όλοι οι όροι είναι θετικοί, οπότε μπορούμε να αθροίσουμε για \(n=1,2,3,\ldots\) και προκύπτει \(\Gamma(x)\,\zeta(x)\).</p>
<p><strong>Παραδείγματα.</strong> Για \(x=2\) το ολοκλήρωμα είναι \(\frac{\pi^2}6\approx1{,}6449\). Για \(x=4\) είναι \(\frac{\pi^4}{15}\approx6{,}4939\).</p>
<p>Περισσότερα: <a href="https://en.wikipedia.org/wiki/Riemann_zeta_function">Riemann zeta function (Wikipedia, στα αγγλικά)</a></p>
```
Evidence: Bare picture with a wrong condition. mpmath quadrature: x=2 gives 1.644934066848226 = π²/6, x=4 gives 6.493939402266829 = π⁴/15. Integrand ~u^(x-2) at 0, convergent only for x>1.

OLD:
```
alt="ζΓ Relation"
```
NEW:
```
alt="Η σχέση ζ(x)Γ(x) = ∫ u^(x−1)/(e^u − 1) du από 0 έως ∞, με πορτρέτα των Riemann και Euler"
```
Evidence: Image 01_00 viewed.

## 7 — Γκράφιτι με την ταυτότητα του Euler
OLD:
```
alt="Όμορφο γκράφιτι στο λιβάδι"/></div>
```
NEW:
```
alt="Γκράφιτι με την ισότητα e^(iπ) + 1 = 0 στον τοίχο μιας αποθήκης μέσα σε λιβάδι"/></div>
<p>Στον τοίχο μιας μικρής αποθήκης, μέσα σε ένα λιβάδι, κάποιος ζωγράφισε την ταυτότητα του Euler:</p>
\[e^{i\pi}+1=0.\]
<p>Προκύπτει από τον τύπο \(e^{i\theta}=\cos\theta+i\sin\theta\) για \(\theta=\pi\), αφού \(\cos\pi=-1\) και \(\sin\pi=0\). Στην ίδια ισότητα συναντιούνται οι αριθμοί \(0\), \(1\), \(e\), \(i\) και \(\pi\).</p>
```
Evidence: Bare picture 07_00 (viewed, enlarged): e^{iπ}+1=0 on a barn wall. Substitution cosπ=-1, sinπ=0. The place and the painter are not given in the post.

## 15 — Podcast για τη θεωρία γραφημάτων
OLD:
```
Graph theory began in the 18th century with Leonhard Euler’s elegant solution to the Seven Bridges of Königsberg—a puzzle that launched a new way of representing systems through nodes and edges. Since then, it has become a powerful tool for understanding networks, from social interactions to flight paths.
```
NEW:
```
Η αρχή της θεωρίας γραφημάτων τοποθετείται στον 18ο αιώνα, στη λύση που έδωσε ο Leonhard Euler στο πρόβλημα των επτά γεφυρών του Königsberg. Ένα γράφημα αποτελείται από κορυφές και ακμές που τις συνδέουν. Με αυτό περιγράφουμε δίκτυα κάθε είδους, από κοινωνικές σχέσεις μέχρι αεροπορικές διαδρομές.
```
Evidence: English text → Greek; content unchanged.

OLD:
```
In this compelling episode of <em data-end="632" data-start="616">The Joy of Why</em>, Princeton mathematician <strong data-end="678" data-start="658">Maria Chudnovsky</strong> shares her journey into graph theory, her role in solving the long-standing <strong data-end="780" data-start="755">Perfect Graph Theorem</strong>, and how this abstract field helped her plan something surprisingly practical: her wedding seating chart. With co-host <strong data-end="915" data-start="900">Janna Levin</strong>, Chudnovsky also discusses the timeless, universal nature of mathematics and her unexpected role as a “superstar mathematician” in commercials.
```
NEW:
```
Στο επεισόδιο «How Does Graph Theory Shape Our World?» του podcast <em>The Joy of Why</em> (Quanta Magazine, 26 Ιουνίου 2025, στα αγγλικά) η <strong>Maria Chudnovsky</strong>, μαθηματικός στο Princeton, συζητά με τη <strong>Janna Levin</strong>. Μιλά για το πώς ασχολήθηκε με τα γραφήματα, για τα τέλεια γραφήματα, αλλά και για το πώς χρησιμοποίησε τη θεωρία για να μοιράσει τους καλεσμένους του γάμου της στα τραπέζια.</p><p style="text-align: justify;"><strong>Τι απέδειξε.</strong> Ένα γράφημα λέγεται <em>τέλειο</em> αν, σε κάθε επαγόμενο υπογράφημά του, το ελάχιστο πλήθος χρωμάτων για τον χρωματισμό των κορυφών ισούται με το μέγεθος της μεγαλύτερης κλίκας. Οι Chudnovsky, Neil Robertson, Paul Seymour και Robin Thomas απέδειξαν το 2002 το <strong>ισχυρό θεώρημα των τέλειων γραφημάτων</strong>, που είχε εικάσει ο Claude Berge το 1961: τέλεια είναι ακριβώς τα γραφήματα που ούτε τα ίδια ούτε τα συμπληρωματικά τους περιέχουν ως επαγόμενο υπογράφημα κύκλο περιττού μήκους τουλάχιστον 5.</p><p style="text-align: justify;">Το απλό «θεώρημα των τέλειων γραφημάτων» είναι άλλο αποτέλεσμα, του László Lovász (1972): το συμπλήρωμα ενός τέλειου γραφήματος είναι επίσης τέλειο.
```
Evidence: The post said Chudnovsky solved the «Perfect Graph Theorem»; that is Lovász 1972. Wikipedia «Strong perfect graph theorem»: «It was conjectured by Claude Berge in 1961. A proof by Maria Chudnovsky, Neil Robertson, Paul Seymour, and Robin Thomas…», «until its proof in 2002»; «Another conjecture of Berge, proved in 1972 by László Lovász … became known as the perfect graph theorem». Episode: https://www.quantamagazine.org/how-does-graph-theory-shape-our-world-20250626/ «used it to plan her wedding seating chart». Spotify embed alive (oEmbed title «How Does Graph Theory Shape Our World?»).

## 20 — Επτά γέφυρες, άρθρο του PRIME magazine
OLD:
```
<i>Από το «PRIME magazine», το περιοδικό των φοιτητών και αποφοίτων του Μαθηματικού Α.Π.Θ.</i></div>
```
NEW:
```
<i>Από το «PRIME magazine», το περιοδικό των φοιτητών και αποφοίτων του Μαθηματικού Α.Π.Θ.</i></div>
<p>Το δισέλιδο άρθρο της Παναγιώτας Τσαμτσακίρη εξηγεί με απλά λόγια τι είναι γράφημα, πώς ο Euler έλυσε το πρόβλημα των γεφυρών του Königsberg και γιατί ο περίπατος που ζητούσαν οι κάτοικοι δεν γίνεται.</p>
<p>Οι τέσσερις περιοχές της πόλης γίνονται κορυφές \(A, B, C, D\) και οι επτά γέφυρες ακμές. Οι βαθμοί είναι \(d(A)=5\) και \(d(B)=d(C)=d(D)=3\). Κάθε ενδιάμεσο πέρασμα από μια περιοχή χρησιμοποιεί δύο γέφυρες, μία για την είσοδο και μία για την έξοδο. Άρα περιττό βαθμό μπορούν να έχουν μόνο η αρχή και το τέλος της διαδρομής. Εδώ περιττό βαθμό έχουν και οι τέσσερις κορυφές, οπότε ο περίπατος είναι αδύνατος.</p>
<p><strong>Δύο διορθώσεις στο κείμενο του PDF.</strong></p>
<ul>
<li>Γράφει ότι η διαδρομή γίνεται αν υπάρχουν ακριβώς δύο κορυφές με <em>ζυγό</em> βαθμό. Το σωστό, σε συνεκτικό γράφημα, είναι δύο κορυφές με <em>περιττό</em> βαθμό (ή καμία).</li>
<li>Γράφει ότι οι βαθμοί στην αρχή και στο τέλος είναι 1. Αρκεί να είναι περιττοί, όχι απαραίτητα 1.</li>
</ul>
<p>Αν έλειπε μία οποιαδήποτε από τις επτά γέφυρες, θα έμεναν ακριβώς δύο κορυφές με περιττό βαθμό και ο περίπατος θα γινόταν.</p>
```
Evidence: PDF downloaded and read (2 pages): «εάν υπήρχαν ακριβώς δύο κορυφές με ζυγό βαθμό τότε ένα μονοπάτι θα ήταν εφικτό», «εκκίνησης και τερματισμού όπου οι βαθμοί των κορυφών αυτών θα ήταν 1». Wikipedia «Seven Bridges of Königsberg»: «connected and have exactly zero or two nodes of odd degree». Computed: degrees 5,3,3,3; removing any one of the 7 bridges leaves exactly 2 odd vertices (7/7 cases).

## 21 — Βιβλίο του Dunham για τον Euler
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Το βιβλίο <em>Euler: The Master of Us All</em> του William Dunham κυκλοφόρησε το 1999 από τη Mathematical Association of America, στη σειρά Dolciani Mathematical Expositions (αρ. 22). Είναι στα αγγλικά. Κάνοντας κλικ στην εικόνα ανοίγει ένα PDF με τις τελευταίες σελίδες του βιβλίου, στον ιστότοπο της AMS.</div>
<p>Ο τίτλος παραπέμπει στα λόγια «Διαβάστε Euler, διαβάστε Euler, είναι ο δάσκαλος όλων μας». Τα αποδίδει στον Laplace ο Guglielmo Libri, που έγραψε στο <em>Journal des Savants</em> (Ιανουάριος 1846) ότι τα άκουσε από τον ίδιο.</p>
<p>Στο εξώφυλλο υπάρχει η ισότητα</p>
\[\sum_{k=1}^{\infty}\frac1k=\prod_{p}\frac1{1-\frac1p},\]
<p>όπου το \(p\) διατρέχει τους πρώτους αριθμούς. Και τα δύο μέλη απειρίζονται, επομένως δεν πρόκειται για ισότητα αριθμών. Από αυτή τη σχέση ο Euler συμπέρανε ότι οι πρώτοι είναι άπειροι: με πεπερασμένους πρώτους το γινόμενο θα ήταν πεπερασμένο, ενώ η αρμονική σειρά απειρίζεται.</p>
```
Evidence: English → Greek. Wikipedia «Leonhard Euler», bibliography: Dunham 1999, MAA, Dolciani Mathematical Expositions vol. 22; the cover (21_00) shows the same. Wikiquote «Pierre-Simon Laplace»: «Reported by Gugliemo Libri in the Journal des Savants, January 1846, p. 51: … que nous avons entendues de sa propre bouche : "Lisez Euler, lisez Euler, c'est notre maître à tous"». Wikipedia «Riemann zeta function»: harmonic series diverges at s=1, which implies infinitely many primes. The ams.org link answers 403 to scripts (bot block); its file name is dol022-endmatter.pdf.

OLD:
```
alt="ΒΙΒΛΙΟ: Euler, The Master of Us All"
```
NEW:
```
alt="Εξώφυλλο του βιβλίου «Euler: The Master of Us All» του William Dunham με πορτρέτο του Euler"
```
Evidence: Image 21_00 viewed.

## 22 — Βίντεο: παραγοντοποίηση του 4294967297
OLD:
```
In the 1630s, Fermat conjectured that 2^2^n+1 was always prime, although he didn't have the tools -- or the patience -- to check beyond the first 5 examples. In this video, we explore how Euler managed to disprove that conjecture, and find some other crazy factorizations in the process.</div>
```
NEW:
```
Ο Fermat, τον 17ο αιώνα, πίστευε ότι όλοι οι αριθμοί \(F_n=2^{2^n}+1\) είναι πρώτοι. Οι πέντε πρώτοι όροι, \(3, 5, 17, 257, 65537\), είναι πράγματι πρώτοι. Το 1732 όμως ο Euler έδειξε ότι ο επόμενος είναι σύνθετος:</div>
\[\begin{aligned}F_5&amp;=2^{32}+1=4294967297\\&amp;=641\cdot6700417.\end{aligned}\]
<p><strong>Πώς περιορίζονται οι δοκιμές.</strong> Κάθε πρώτος διαιρέτης του \(F_5\) έχει τη μορφή \(64k+1\). Οι πρώτοι αυτής της μορφής είναι κατά σειρά \(193, 257, 449, 577, 641,\ldots\), άρα αρκούν πέντε διαιρέσεις για να βρεθεί ο \(641\).</p>
<p>Το βίντεο «How Euler Factored 4,294,967,297 (and Other Massive Numbers)» είναι από το κανάλι Math from Alpha to Omega στο YouTube, με αγγλικό τίτλο και περιγραφή.</p>
```
Evidence: English → Greek. sympy.factorint(2**32+1)={641:1, 6700417:1}; F0..F4 = 3,5,17,257,65537 (all prime); numbers 64k+1 up to 641 that are prime: 193, 257, 449, 577, 641. MathWorld «Fermat Number»: table «5 … Euler 1732»; «In 1770, Euler showed that any prime factor of F_n must have the form k·2^(n+1)+1». The date «1630s» of the old text is not supported (MathWorld gives 1650), so only the century is kept. oEmbed 200, author Math from Alpha to Omega.

## 23 — Σύγχρονο αντίστοιχο των Στοιχείων
OLD:
```
Σύμφωνα με τον Boyer, αυτό το εγχειρίδιο ξεπερνά σε παιδαγωγική αξία ακόμα και τα <b><span style="color: #073763;">Principia Mathematica</span></b> του Newton
```
NEW:
```
Σύμφωνα με τον <a href="https://mathshistory.st-andrews.ac.uk/Extras/Boyer_Foremost_Text/">Boyer</a>, αυτό το έργο ξεπερνά σε παιδαγωγική σημασία ακόμα και τα <b><span style="color: #073763;">Principia</span></b> του Newton
```
Evidence: MacTutor, Boyer «The Foremost Textbook of Modern Times»: «Some would mention the Géométrie of Descartes or the Principia of Newton or the Disquisitiones of Gauss; but in pedagogical significance these classics fell short of a work by Euler titled Introductio in analysin infinitorum». Newton's book is the Principia; «Principia Mathematica» alone is the title of Whitehead–Russell.

OLD:
```
<a href="https://fuuu.be/polytech/INFOF408/Introduction-To-The-Theory-Of-Computation-Michael-Sipser.pdf">Michael Sipser (1996)</a> καθιέρωσε τη θεωρία υπολογισμού και αλγορίθμων, έναν κλάδο που κυριαρχεί στην ψηφιακή εποχή.
```
NEW:
```
Michael Sipser (1996) είναι ένα γνωστό εγχειρίδιο της θεωρίας υπολογισμού, του κλάδου που εξετάζει τι μπορεί να υπολογιστεί και με πόσο κόστος.
```
Evidence: Overclaim: the theory of computation dates from the 1930s (Turing, Church), a 1996 textbook did not establish it. The link is a full copy of a copyrighted book on a third-party site; unlinked.

OLD:
```
<a href="https://eclass.upatras.gr/modules/document/file.php/CEID1245/%CE%98%CE%B5%CF%89%CF%81%CE%AF%CE%B1%20%CF%84%CE%BF%CF%85%20Graph%20Fourier%20Transform/%CE%B2%CE%B9%CE%B2%CE%BB%CE%AF%CE%B1/Sheldon%20Axler%20-%20Linear%20Algebra%20Done%20Right-Springer%20International%20Publishing%20%282015%29.pdf">Linear Algebra Done Right </a>
```
NEW:
```
<a href="https://linear.axler.net/">Linear Algebra Done Right</a> 
```
Evidence: Replaced a third-party copy of the 2015 Springer edition with the author's own page: https://linear.axler.net/ (HTTP 200) «The fourth and most recent edition of Linear Algebra Done Right is an Open Access book available in English, Chinese, Farsi, Greek, Hebrew, and Portuguese».

OLD:
```
του Sheldon Axler (1995), που ανανεώνει
```
NEW:
```
του Sheldon Axler (1995· η 4η έκδοση διατίθεται δωρεάν από τον συγγραφέα, και στα ελληνικά), που ανανεώνει
```
Evidence: Same page: «Open Access book available in English, … Greek».

OLD:
```
Παρόλα αυτά,
```
NEW:
```
Παρ’ όλα αυτά,
```
Evidence: Spelling.

OLD:
```
Ποιο έργο θεωρείτε εσείς ορόσημο των μαθηματικών του 21ου αιώνα;
```
NEW:
```
Ποιο έργο θεωρείτε εσείς ορόσημο της εποχής μας;
```
Evidence: The three books named are of 1967, 1996 and 1995, i.e. of the 20th century.

OLD:
```
alt="Από τον Ευκλείδη στον Euler: Υπάρχει Σύγχρονο Μαθηματικό Αριστούργημα;"
```
NEW:
```
alt="Διακοσμητική σύνθεση σε ύφος παλιού χειρογράφου με τα ονόματα Euclid, Al-Khwarizmi και Euler"
```
Evidence: Image 23_00 viewed: decorative, with invented lettering and digits.

## 24 — Μιγαδικό επίπεδο και τύπος του Euler
OLD:
```
<div style="text-align: justify;"><a href="https://mathvault.ca/euler-formula/">Euler’s Formula: A Complete Guide</a></div>
```
NEW:
```
<p>Κάθε μιγαδικός αριθμός \(z=x+iy\) αντιστοιχεί σε ένα σημείο του επιπέδου. Αν \(R\) είναι η απόστασή του από την αρχή και \(\theta\) η γωνία που σχηματίζει με τον πραγματικό άξονα, τότε \(x=R\cos\theta\) και \(y=R\sin\theta\). Με τον τύπο του Euler</p>
\[e^{i\theta}=\cos\theta+i\sin\theta\]
<p>γράφεται σύντομα \(z=Re^{i\theta}\).</p>
<p><strong>Παράδειγμα.</strong> Για \(z=1+i\) είναι \(R=\sqrt2\) και \(\theta=\frac{\pi}4\), άρα \(z=\sqrt2\,e^{i\pi/4}\). Τότε \(z^2=2e^{i\pi/2}=2i\).</p>
<p><strong>Προσοχή στην εικόνα:</strong> η κατακόρυφη πλευρά γράφει «\(y=i\,R\sin\theta\)». Με \(z=x+iy\) το σωστό είναι \(y=R\sin\theta\)· το \(i\) ανήκει στον όρο \(iy\).</p>
<p>Αναλυτικός οδηγός στα αγγλικά: <a href="https://mathvault.ca/euler-formula/">Euler’s Formula: A Complete Guide</a></p>
```
Evidence: Image 24_00 enlarged: left «Z = x + i y», right «x= R cosθ», «y=i R sinθ», which is inconsistent with z=x+iy. (1+i)²=2i. mathvault.ca HTTP 200.

OLD:
```
alt="EULER'S RELATION"
```
NEW:
```
alt="Ο μιγαδικός z = x + iy στο επίπεδο και η πολική μορφή z = Re^(iθ) πάνω σε κύκλο ακτίνας R"
```
Evidence: Image viewed.

## 29 — Τύπος ανάκλασης της Γάμμα
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on image.</div>
```
NEW:
```
<p>Ο τύπος ανάκλασης του Euler για τη συνάρτηση Γάμμα είναι</p>
\[\Gamma(x)\,\Gamma(1-x)=\frac{\pi}{\sin(\pi x)}\]
<p>και ισχύει για κάθε \(x\) που δεν είναι ακέραιος.</p>
<p><strong>Απόδειξη.</strong> Ξεκινάμε από δύο γνωστά άπειρα γινόμενα: του Weierstrass για τη Γάμμα,</p>
\[\frac1{\Gamma(x)}=x\,e^{\gamma x}\prod_{n=1}^{\infty}\left(1+\frac xn\right)e^{-x/n},\]
<p>και του Euler για το ημίτονο,</p>
\[\sin(\pi x)=\pi x\prod_{n=1}^{\infty}\left(1-\frac{x^2}{n^2}\right).\]
<p>Γράφουμε το πρώτο για το \(x\) και για το \(-x\) και πολλαπλασιάζουμε. Οι εκθετικοί παράγοντες απλοποιούνται:</p>
\[\begin{aligned}\frac1{\Gamma(x)\,\Gamma(-x)}&amp;=-x^2\prod_{n=1}^{\infty}\left(1-\frac{x^2}{n^2}\right)\\&amp;=-\frac{x\sin(\pi x)}{\pi}.\end{aligned}\]
<p>Επειδή \(\Gamma(1-x)=-x\,\Gamma(-x)\), προκύπτει ο τύπος.</p>
<p><strong>Παραδείγματα.</strong> Για \(x=\frac12\) παίρνουμε \(\Gamma\left(\frac12\right)^2=\pi\), δηλαδή \(\Gamma\left(\frac12\right)=\sqrt\pi\). Για \(x=\frac14\) παίρνουμε \(\Gamma\left(\frac14\right)\Gamma\left(\frac34\right)=\pi\sqrt2\approx4{,}4429\).</p>
<p>Η απόδειξη στα αγγλικά: <a href="https://proofwiki.org/wiki/Euler%27s_Reflection_Formula">ProofWiki</a></p>
```
Evidence: «Click on image» stood inside a separator and the post had no text. Proof as on https://proofwiki.org/wiki/Euler%27s_Reflection_Formula (HTTP 200; «∀z∉ℤ», from the Weierstrass form and the Euler formula for sine). mpmath: Γ(1/4)Γ(3/4)=4.442882938158366=π√2, Γ(1/2)²=3.14159265358979.

OLD:
```
alt="Proof of Euler's Reflection Formula"
```
NEW:
```
alt="Ο τύπος ανάκλασης του Euler: Γ(x)Γ(1 − x) = π/sin(πx)"
```
Evidence: Image viewed.

## 33 — Βιβλίο του Varadarajan
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Το βιβλίο <em>Euler Through Time: A New Look at Old Themes</em> του V. S. Varadarajan εκδόθηκε το 2006 από την American Mathematical Society (302 σελίδες, στα αγγλικά). Παρουσιάζει θέματα από το έργο του Euler και τη συνέχειά τους στα νεότερα μαθηματικά.</div>
<p>Τα έξι κεφάλαια:</p>
<ol>
<li>Leonhard Euler (1707–1783)</li>
<li>Ο οικουμενικός μαθηματικός</li>
<li>Τιμές της συνάρτησης ζήτα</li>
<li>Ο τύπος αθροίσματος Euler–Maclaurin</li>
<li>Αποκλίνουσες σειρές και ολοκληρώματα</li>
<li>Γινόμενα Euler</li>
</ol>
<p>Κάνοντας κλικ στην εικόνα ανοίγει η σελίδα του βιβλίου στο Internet Archive. Εκεί το βιβλίο διατίθεται μόνο για δανεισμό με λογαριασμό, όχι ως ελεύθερο PDF.</p>
```
Evidence: archive.org/metadata/eulerthroughtime0000vara: «Varadarajan, V. S», 2006, «Providence, R.I. : American Mathematical Society», «viii, 302 p.», contents «Ch. 1. Leonhard Euler (1707-1783) -- Ch. 2. The universal mathematician -- Ch. 3. Zeta values -- Ch. 4. Euler-Maclaurin sum formula -- Ch. 5. Divergent series and integrals -- Ch. 6. Euler products»; access-restricted-item: true, so the «(pdf)» of the title is wrong.

OLD:
```
alt="Euler Through Time: A New Look at Old Themes (pdf)"
```
NEW:
```
alt="Εξώφυλλο του βιβλίου «Euler Through Time» του V. S. Varadarajan"
```
Evidence: Image viewed; no pdf there.

## 35 — Ημιμαγικό τετράγωνο του Beverley
OLD:
```
O Leonhard Euler δημιούργησε το παρακάτω μαγικό τετράγωνο:<br />
```
NEW:
```
Το παρακάτω τετράγωνο κυκλοφορεί συχνά ως «μαγικό τετράγωνο του Euler». Στην πραγματικότητα το συνέθεσε ο William Beverley και δημοσιεύτηκε το 1848 στο <em>Philosophical Magazine</em>. Ο Euler έγραψε για τη διαδρομή του ίππου, αλλά δεν έφτιαξε τέτοιο τετράγωνο 8×8.<br />
```
Evidence: Wrong main attribution. John D. Cook (the source of the post), https://www.johndcook.com/blog/2011/04/06/a-knights-magic-square/ : «It seems the attribution to Euler is a persistent error. Euler did publish the first paper on knight’s tours, but the knight’s tour square above was published by William Beverley in 1848». G. Jelliss, https://www.mayhematics.com/t/1d.htm : «Euler (1759) did NOT construct any magic knight's tours on the 8×8 chessboard … The first magic knight's tour was composed in 1847 by a certain William Beverley». MathWorld «Magic Tour»: «Beverley (1848) composed the semimagic knight's tour».

OLD:
```
Αυτό το μαγικό τετράγωνο έχει τρεις ιδιότητες:
```
NEW:
```
Το τετράγωνο έχει τρεις ιδιότητες:
```
Evidence: Consistency with the correction.

OLD:
```
Η ακολουθία των τετραγώνων που περιέχουν τους αριθμούς 1, 2, 3, …, 64 ισοδυναμεί με την διαδρομή του ίππου στην σκακιέρα.</li>
</ol>
```
NEW:
```
Τα τετράγωνα με τους αριθμούς 1, 2, 3, …, 64, με αυτή τη σειρά, σχηματίζουν διαδρομή του ίππου στη σκακιέρα: από κάθε αριθμό στον επόμενο υπάρχει μία κίνηση ίππου.</li>
</ol>
<p>Οι δύο διαγώνιοι έχουν αθροίσματα 282 και 210, όχι 260. Γι’ αυτό το τετράγωνο λέγεται, ακριβέστερα, <strong>ημιμαγικό</strong>. Το 2003 μια εξαντλητική αναζήτηση με υπολογιστή έδειξε ότι σε σκακιέρα 8×8 δεν υπάρχει διαδρομή του ίππου που να δίνει πλήρως μαγικό τετράγωνο.</p>
```
Evidence: python on the 64 numbers of the image: all rows/columns 260, all half rows/columns 130, numbers 1..64 once each, 63 of 63 consecutive steps are knight moves, diagonals 282 and 210. MathWorld «Magic Tour»: «an exhaustive computer enumeration of all possibilities was completed on August 5, 2003 (Stertenbrink 2003)»; Wikipedia «Knight's tour»: «no fully magic tours exist on an 8x8 board».

OLD:
```
ή η διαδρομή του ίππου στην σκακιέρα
```
NEW:
```
και η διαδρομή του ίππου στη σκακιέρα
```
Evidence: Subtitle: follows the changed title.

OLD:
```
alt="Το μαγικό τετράγωνο του Euler"
```
NEW:
```
alt="Ημιμαγικό τετράγωνο 8×8 με τους αριθμούς 1 έως 64, που σχηματίζουν διαδρομή του ίππου"
```
Evidence: Image recomputed.

OLD:
```
Δείτε επίσης: Knight’s Tour – Numberphile
```
NEW:
```
Δείτε επίσης το βίντεο «Knight’s Tour» του καναλιού Numberphile (στα αγγλικά):
```
Evidence: oEmbed 200: «Knight's Tour - Numberphile».

OLD:
```
<a href="http://www.johndcook.com/blog/magic_knight/">johndcook</a></div>
```
NEW:
```
<a href="https://www.johndcook.com/blog/magic_knight/">John D. Cook</a>, με τη <a href="https://www.johndcook.com/blog/2011/04/06/a-knights-magic-square/">διόρθωση για τον Beverley</a></div>
```
Evidence: Both pages HTTP 200; the first still says «Euler», the second carries the correction.

## 36 — Euler και απείρως μικρές ποσότητες
OLD:
```
οι απείρως μικρές ποσότητες είναι ίσες με το μηδέν. Χαρακτηριστικά έλεγε:&nbsp;</div>
```
NEW:
```
οι απείρως μικρές ποσότητες είναι ίσες με το μηδέν. Το γράφει στο βιβλίο του <em>Institutiones calculi differentialis</em> (1755), στην παράγραφο 83: μια απείρως μικρή ποσότητα δεν είναι παρά μια ποσότητα που μηδενίζεται, άρα είναι πράγματι ίση με 0.</div>
```
Evidence: Latin original, archive.org/details/institutionesca00eulegoog, §83: «quantitas infinite parva nil aliud est nisi quantitas evanescens, ideoque revera erit = 0».

OLD:
```
<i>«Αυτοί που δεν παραδέχονται ότι οι απείρως μικρές ποσότητες είναι ίσες με το μηδέν, είναι σαν να συγκρίνουν τα διαφορικά, με ένα κόκκο άμμου σε σχέση με τη γη. Σaν να λένε δηλαδή, ότι δεν μπορούμε να υπολογίσουμε τον όγκο της γης με ακρίβεια αν δεν έχουμε συμπεριλάβει στους υπολογισμούς μας έναν κόκκο άμμου. Θεωρούν ότι ο λόγος μιας πεπερασμένης ποσότητας προς μια απείρως μικρή ποσότητα είναι όπως ο λόγος της γης προς ένα κόκκο άμμου».</i>
```
NEW:
```
Στην παράγραφο 123 περιγράφει, σε ελεύθερη απόδοση, όσους δεν δέχονται αυτή την άποψη:</div>
<blockquote>
<p>«Όσοι δεν θέλουν τα απείρως μικρά να χάνονται τελείως συγκρίνουν τα διαφορικά με τους μικρότερους κόκκους σκόνης σε σχέση με ολόκληρη τη Γη: κανείς, λένε, δεν θα κατηγορούσε για λάθος στο μέγεθός της κάποιον που έπεσε έξω κατά έναν μόνο κόκκο.»</p>
</blockquote>
<div style="text-align: justify;">
Ο Euler απορρίπτει τη σύγκριση. Στον πρόλογο γράφει ότι η γεωμετρική αυστηρότητα δεν ανέχεται ούτε ένα τόσο μικρό σφάλμα.</div>
<div style="text-align: justify;">
<strong>Παράδειγμα.</strong> Για \(y=x^2\) η αύξηση του \(y\) είναι \(2x\,dx+(dx)^2\) και ο λόγος της προς το \(dx\) είναι \(2x+dx\). Αν το \(dx\) είναι απλώς πολύ μικρό, το \(2x\) είναι προσέγγιση. Για τον Euler το \(dx\) γίνεται ακριβώς 0 και ο λόγος καταλήγει ακριβώς στο \(2x\). Σήμερα διατυπώνουμε την ίδια ιδέα με την έννοια του ορίου.
```
Evidence: The quotation was a loose, partly garbled version («Σaν» with a Latin a; «όγκο») without origin. Original §123: «Qui autem nolunt infinite parva plane in nihilum abire, ii ut vim obiectionis destruere videantur, differentialia comparant minimis pulvisculis ratione totius terrae, cuius quantitatem nemo non veram tradidisse censeretur, qui unico pulvisculo a veritate aberraverit». Preface: «tamen rigor geometricus etiam a tantillo errore abhorret» (same scan, OCR read). (x+h)²-x² = 2xh+h².

OLD:
```
alt="▪ Απείρως μικρές ποσότητες"
```
NEW:
```
alt="Το ψηφίο 0 λευκό σε πράσινο φόντο"
```
Evidence: Image viewed.

OLD:
```
style="clear: left; float: left; margin-bottom: -0.5em; margin-right: 1em;"
```
NEW:
```
style="display: block; text-align: center;"
```
Evidence: Rendered at 390 px: the floated picture left a narrow column (in 37 only the word «Για» stood beside it).

## 37 — Ανέκδοτο για τα άρθρα του Euler
OLD:
```
&nbsp;λέγεται ότι κάθε φορά έγραφε ένα μαθηματικό άρθρο μισή ώρα πριν το φαγητό. Όταν το τελείωνε το τοποθετούσε στην κορυφή μιας στοίβας άρθρων που είχε ήδη γράψει για να δημοσιευτούν και ο τυπογράφος έπαιρνε από το πάνω μέρος το πιο πρόσφατο. Έτσι εξηγείται γιατί συνέβαινε συχνά οι ημερομηνίες δημοσίευσης να έχουν αντίθετη σειρά από εκείνη της συγγραφής του.</div>
```
NEW:
```
&nbsp;λέγεται ότι έγραφε μαθηματικές εργασίες μέσα στη μισή ώρα ανάμεσα στην πρώτη και στη δεύτερη πρόσκληση για φαγητό. Είναι ανέκδοτο που επαναλαμβάνεται σε εκλαϊκευτικά βιβλία και η προέλευσή του δεν είναι σαφής.</div>
<p>Μια δεύτερη ιστορία εξηγεί γιατί οι εργασίες του δεν δημοσιεύονταν πάντα με τη σειρά που γράφτηκαν. Όπως τη διηγείται ο David Burton, στα χρόνια του Βερολίνου ο Euler άφηνε κάθε τελειωμένη εργασία στην κορυφή μιας στοίβας χειρογράφων. Όταν το περιοδικό της Ακαδημίας χρειαζόταν ύλη, οι τυπογράφοι έπαιρναν μερικές από πάνω. Οι παλιότερες έμεναν στον πάτο. Έτσι κάποιες τυπώθηκαν αφού είχαν ήδη δημοσιευτεί οι βελτιώσεις και οι επεκτάσεις τους.</p>
<p>Η Ακαδημία της Αγίας Πετρούπολης συνέχισε να τυπώνει χειρόγραφά του επί δεκαετίες μετά τον θάνατό του, το 1783.</p>
```
Evidence: «κάθε φορά … μισή ώρα πριν το φαγητό» overstated. Dr. Crypton, Timid Virgins Make Dull Company (1984), archive.org full text: «he is said to have "dashed off memoirs in the half-hour between the first and second calls to dinner"». Burton, Elementary Number Theory: «During his stay in Berlin, Euler acquired the habit of writing memoir after memoir, placing each when finished at the top of a pile of manuscripts. Whenever material was needed to fill the Academy’s journal, the printers helped themselves to a few papers from the top of the stack … various papers of Euler were published, when extensions and improvements of the material contained in them had previously appeared in print»; «the St. Petersburg Academy did not finish printing all his manuscripts until 47 years after his death».

OLD:
```
alt="▪Μαθηματικά άρθρα πριν το φαγητό!"
```
NEW:
```
alt="Πορτρέτο άνδρα του 18ου αιώνα με επίσημη στολή, γαλάζια ταινία και παράσημο"
```
Evidence: Image 37_00 does not show Euler, see IMG 37.

OLD:
```
style="clear: left; float: left; margin-bottom: -0.5em; margin-right: 1em;"
```
NEW:
```
style="display: block; text-align: center;"
```
Evidence: Rendered at 390 px: the floated picture left a narrow column (in 37 only the word «Για» stood beside it).

## 39 — Ταυτότητα του Euler
OLD:
```
η ταυτότητα του Euler είναι η εξίσωση:</div>
```
NEW:
```
η ταυτότητα του Euler είναι η ισότητα</div>
\[e^{i\pi}+1=0,\]

```
Evidence: The formula existed only in the picture.

OLD:
```
είναι ο φανταστικός αριθμός του οποίου το τετράγωνο ισούται με μείον ένα
```
NEW:
```
είναι η φανταστική μονάδα, με τετράγωνο ίσο με μείον ένα
```
Evidence: −i also has square −1, so «ο φανταστικός αριθμός του οποίου…» is not a definition of one number.

OLD:
```
ο λόγος του μήκους της περιφέρειας ενός κύκλου προς τη διάμετρό του.</li></ul></div>
```
NEW:
```
είναι ο λόγος του μήκους ενός κύκλου προς τη διάμετρό του.</li></ul></div><p>Η εικόνα δείχνει πώς προκύπτει. Στον τύπο \(e^{i\theta}=\cos\theta+i\sin\theta\) βάζουμε \(\theta=\pi\). Επειδή \(\cos\pi=-1\) και \(\sin\pi=0\), βρίσκουμε \(e^{i\pi}=-1\).</p>
```
Evidence: Image 39_00 viewed: exactly these steps.

OLD:
```
>Leonard&nbsp;Euler</a>&nbsp;και
```
NEW:
```
>Leonhard&nbsp;Euler</a>&nbsp;και
```
Evidence: Spelling of the name.

OLD:
```
<span style="color: #cc0000;">εξίσωση του Euler</span></b>.</div>
```
NEW:
```
<span style="color: #cc0000;">εξίσωση του Euler</span></b>. Ο ίδιος δεν φαίνεται να την έγραψε πουθενά ρητά, αν και προκύπτει αμέσως από τον τύπο του.</div>
```
Evidence: Wikipedia «Euler's identity»: «(also known as Euler's equation)»; «Even Euler does not seem to have written it down explicitly—and certainly it doesn't appear in any of his publications».

OLD:
```
alt="Tαυτότητα του Euler"
```
NEW:
```
alt="Από το e^(iπ) = cos π + i sin π προκύπτει e^(iπ) = −1, δηλαδή e^(iπ) + 1 = 0"
```
Evidence: Latin T; image viewed.

## 40 — Βίντεο της Ελβετικής Μαθηματικής Εταιρείας
OLD:
```
<div style="text-align: left;">Από την Ελβετική Μαθηματική Εταιρεία.</div>
```
NEW:
```

```
Evidence: Moved into the text below.

OLD:
```
http://www.math.ch/videos/Euler_E.php
```
NEW:
```
https://www.math.ch/videos/Euler_E.php
```
Evidence: Redirects there, HTTP 200.

OLD:
```
<div style="text-align: left;">Κάντε κλικ στην εικόνα.</div></div></div>
```
NEW:
```
</div></div>
<p>Το ντοκιμαντέρ <strong>«Euler: A glimpse into the future»</strong> έγινε το 2007, στα 300 χρόνια από τη γέννηση του Leonhard Euler (Βασιλεία, 15 Απριλίου 1707). Διαρκεί περίπου 11 λεπτά και 38 δευτερόλεπτα και βρίσκεται στον ιστότοπο της Ελβετικής Μαθηματικής Εταιρείας. Για να το δείτε, κάντε κλικ στην εικόνα.</p>
<p>Θέμα του είναι οι εξισώσεις του Euler για την κίνηση των ρευστών και η χρήση τους σήμερα σε προσομοιώσεις με υπολογιστή, για παράδειγμα στη ροή του αέρα γύρω από αεροπλάνα. Για ασυμπίεστο ρευστό χωρίς τριβές, με σταθερή πυκνότητα και χωρίς εξωτερικές δυνάμεις, γράφονται</p>
\[\begin{gathered}\frac{\partial\mathbf u}{\partial t}+(\mathbf u\cdot\nabla)\mathbf u=-\frac1{\rho}\nabla p,\\[4pt]\nabla\cdot\mathbf u=0,\end{gathered}\]
<p>όπου \(\mathbf u\) είναι η ταχύτητα, \(p\) η πίεση και \(\rho\) η πυκνότητα του ρευστού.</p>
```
Evidence: Link alive: https://www.math.ch/videos/Euler_E.php «Euler: A glimpse into the future», «Swiss Mathematical Society | Euler-Kommission, Basel, 2007». ffprobe of its mp4: 697.65 s = 11 min 38 s. Frames sampled every 30 s: flow simulations, an aircraft, EPFL, a blackboard with a fluid element, the Euler equations. Equations: standard form (homogeneous incompressible Euler equations).

OLD:
```
alt="▪ Video αφιερωμένο στον Euler"
```
NEW:
```
alt="Πορτρέτο του Leonhard Euler, σύνδεσμος για το ντοκιμαντέρ"
```
Evidence: Image viewed.

## 42 — Στήλη How Euler Did It
OLD:
```
<div style="text-align: justify;"><b><span style="color: #990000;">By Ed Sandifer</span></b></div>
```
NEW:
```

```
Evidence: Merged in the Greek text.

OLD:
```
How Euler Did It is an online MAA column, written by Ed Sandifer of Western Connecticut State University from 2003 to 2010. Each article examines a specific work or concept developed by Leonhard Euler, with the topics ranging from number theory to geography to fluid mechanics.
```
NEW:
```
Το <em>How Euler Did It</em> ήταν διαδικτυακή στήλη της Mathematical Association of America (MAA). Την έγραφε από το 2003 ως το 2010 ο Ed Sandifer, του Western Connecticut State University. Κάθε άρθρο εξετάζει μία εργασία ή μία ιδέα του Leonhard Euler, με θέματα από τη θεωρία αριθμών ως τη γεωγραφία και τη μηχανική των ρευστών. Τα άρθρα είναι στα αγγλικά.
```
Evidence: English → Greek; the page http://eulerarchive.maa.org/hedi/ (HTTP 200) has the same text.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><i><span style="color: #990000;">Click on the image.</span></i></div>
```
NEW:
```
<div style="text-align: center;"><i>Κάντε κλικ στην εικόνα για τον κατάλογο των άρθρων.</i></div>
```
Evidence: Text inside separator; English.

OLD:
```
The Euler Archive, in collaboration with the MAA, hosts the article collection for the How Euler Did It series. The series was published in two volumes, both volumes are available from the MAA:
```
NEW:
```
Τα άρθρα υπάρχουν σε PDF στο Euler Archive. Κυκλοφόρησαν και σε δύο τόμους από την MAA:
```
Evidence: Same source.

OLD:
```
<a href="http://www.maa.org/press/books/how-euler-did-even-more">How Euler Did Even More</a> (2014).</div>
```
NEW:
```
<a href="http://www.maa.org/press/books/how-euler-did-even-more">How Euler Did Even More</a> (2014).</div>
<p>Το ίδιο το <a href="https://scholarlycommons.pacific.edu/euler/">Euler Archive</a>, με τα πρωτότυπα των έργων του Euler και όσες μεταφράσεις υπάρχουν, φιλοξενείται σήμερα στο University of the Pacific.</p>
```
Evidence: https://scholarlycommons.pacific.edu/euler/ (HTTP 200): «summaries of and access to digitized versions of original publications, and references to available translations», «previously hosted by the Mathematical Association of America 2011-2018». The maa.org links answer 403 to scripts (bot block).

OLD:
```
alt="How Euler Did It series"
```
NEW:
```
alt="Τα εξώφυλλα των βιβλίων How Euler Did It και How Euler Did Even More"
```
Evidence: Image viewed.

## 43 — Το βιβλίο από την ταινία Hidden Figures
OLD:
```
The book that was used in the movie <b><span style="color: #2b00fe;">"Hidden Figures"</span></b>&nbsp;to look up the Euler Method was <b><span style="color: #990000;">"The Mathematics of Physics and Chemistry."</span></b>
```
NEW:
```
Στην ταινία <b><span style="color: #2b00fe;">«Hidden Figures»</span></b> (2016) η Katherine Johnson ανοίγει ένα βιβλίο για να βρει τη μέθοδο του Euler. Η σελίδα που φαίνεται είναι από το <b><span style="color: #990000;">The Mathematics of Physics and Chemistry</span></b> των Henry Margenau και George Moseley Murphy (1η έκδοση 1943), ενότητα 13.17, «The Modified Euler Method».
```
Evidence: Checked against the film still at https://aperiodical.com/2018/11/eulers-method-in-structural-engineering/ («A still from the film, in which Katherine Johnson looks the method up in a textbook»): it shows «13.17. The Modified Euler Method.—If the intervals between successive values of x are small enough we may write Δx = h and … (13-34)». The archive.org text of Margenau–Murphy has the identical section number, sentence and equation numbers (13-34), (13-35). First edition 1943: Wikipedia «Henry Margenau».

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on image.</div>
```
NEW:
```
<p>Η απλή μέθοδος του Euler λύνει προσεγγιστικά την εξίσωση \(y'=f(x,y)\) με μικρά βήματα \(h\):</p>
\[y_1=y_0+h\,f(x_0,y_0).\]
<p>Η τροποποιημένη μέθοδος της σελίδας χρησιμοποιεί αυτή την τιμή ως πρώτη εκτίμηση \(\tilde y_1\) και παίρνει τον μέσο όρο των δύο κλίσεων:</p>
\[y_1=y_0+\frac h2\bigl[f(x_0,y_0)+f(x_1,\tilde y_1)\bigr].\]
<p><strong>Παράδειγμα.</strong> Για \(y'=y\), \(y(0)=1\) και \(h=0{,}1\) η απλή μέθοδος δίνει \(1{,}1\) και η τροποποιημένη \(1{,}105\). Η ακριβής τιμή είναι \(e^{0{,}1}\approx1{,}10517\).</p>
<p>Κάνοντας κλικ στην εικόνα ανοίγει ψηφιοποιημένο αντίτυπο του βιβλίου στο Internet Archive.</p>
```
Evidence: Text inside separator; English. Method as in the book, eqs (13-35)–(13-37). Computed: 1.1; 1+0.05(1+1.1)=1.105; exp(0.1)=1.10517091807565. Archive link HTTP 200.

OLD:
```
alt="ΒΙΒΛΙΟ: The Mathematics Of Physics And Chemistry"
```
NEW:
```
alt="Σελίδα τίτλου του βιβλίου The Mathematics of Physics and Chemistry των Margenau και Murphy, δεύτερη έκδοση"
```
Evidence: Image viewed.

## 44 — Η εργασία E19 του Euler
OLD:
```
alt="Η πρώτη σελίδα της εργασίας του Euler 'De progressionibus transcendentibus seu quarum termini generales algebraice dari"/></a></div>
</article>
```
NEW:
```
alt="Η πρώτη σελίδα της εργασίας De progressionibus transcendentibus του Euler, σελίδα 36"/></a></div>
<p>Η εικόνα δείχνει την πρώτη σελίδα (σελ. 36) της εργασίας E19 του Euler. Ο λατινικός τίτλος σημαίνει «Περί υπερβατικών ακολουθιών, δηλαδή ακολουθιών που ο γενικός όρος τους δεν μπορεί να δοθεί αλγεβρικά». Γράφτηκε το 1729 και δημοσιεύτηκε το 1738 στα <em>Commentarii</em> της Ακαδημίας της Αγίας Πετρούπολης (τόμος 5, σελ. 36–57).</p>
<p>Ο Euler ξεκινά από τα παραγοντικά \(1,\ 1\cdot2,\ 1\cdot2\cdot3,\ 1\cdot2\cdot3\cdot4,\ldots\) και γράφει τον όρο με δείκτη \(n\) ως άπειρο γινόμενο:</p>
\[\frac{1\cdot2^n}{1+n}\cdot\frac{2^{1-n}\,3^n}{2+n}\cdot\frac{3^{1-n}\,4^n}{3+n}\cdots\]
<p>Για \(n=0\) και \(n=1\) δίνει 1, για \(n=2\) δίνει 2 και για \(n=3\) δίνει 6. Ο τύπος έχει νόημα και για μη ακέραια \(n\): για \(n=\frac12\) η τιμή είναι \(\frac{\sqrt\pi}2\approx0{,}8862\).</p>
<p>Στην ίδια εργασία εμφανίζεται το ολοκλήρωμα</p>
\[\int_0^1\left(\ln\frac1t\right)^{n}dt=n!,\]
<p>που με \(t=e^{-z}\) γίνεται \(\int_0^{\infty}z^ne^{-z}\,dz\). Είναι η συνάρτηση που σήμερα ονομάζουμε Γάμμα: \(\Gamma(n+1)=n!\).</p>
<p>Ολόκληρη η εργασία, με μεταφράσεις στα αγγλικά και στα γερμανικά: <a href="https://scholarlycommons.pacific.edu/euler-works/19/">Euler Archive, E19</a></p>
</article>
```
Evidence: https://scholarlycommons.pacific.edu/euler-works/19/ (HTTP 200): «On transcendental progressions, that is, those whose general terms cannot be given algebraically», «Published Date 1738», «Written Date 1729», «Volume 5, pp. 36-57», «He defines [x] to be ∫₀¹(ln(1/t))^x dt, which after substituting t = e^-z gives … the Gamma function», files E019en.pdf, E019de. Image 44_01 read: product, «casus n=0 et n=1 … abit in 1», «termino secundo 2», «termino tertio 6». mpmath partial products (20000 factors): n=2 → 1.9999, n=3 → 5.9991, n=1/2 → 0.88623; √π/2 = 0.886227. (The Archive summary prints [1/2]=√(π/2); the correct value is √π/2.)

OLD:
```
alt="Η πρώτη σελίδα της εργασίας του Euler 'De progressionibus transcendentibus seu quarum termini generales algebraice dari"/></a></div><div style="text-align: center;"><a
```
NEW:
```
alt="Πορτρέτο του Leonhard Euler σε μεγάλη ηλικία, σε οβάλ πλαίσιο"/></a></div><div style="text-align: center;"><a
```
Evidence: Both images had the same alt; the first is a portrait.

## 46 — Αριθμός Eneström
OLD:
```
Το 1910  και 1913  ο Σουηδός&nbsp;μαθηματικός
```
NEW:
```
Από το 1910 ως το 1913 ο Σουηδός&nbsp;μαθηματικός
```
Evidence: Wikipedia «Leonhard Euler»: «compiled by Swedish mathematician Gustaf Eneström and published from 1910 to 1913».

OLD:
```
>Gustav Eneström</span>
```
NEW:
```
>Gustaf Eneström</span>
```
Evidence: Wikipedia: «Gustaf Hjalmar Eneström (5 September 1852 – 10 June 1923)».

OLD:
```
ολοκλήρωσε την πρώτη συστηματική αρχειοθέτηση
```
NEW:
```
δημοσίευσε έναν συστηματικό κατάλογο
```
Evidence: The sources speak of «a comprehensive survey»; «first» is not supported (Fuss had already published a list; the Euler Archive gives a «Fuss Index» number).

OLD:
```
μέρος της σημαντικής άλληλογραφίας
```
NEW:
```
μερικές σημαντικές επιστολές
```
Evidence: Typo (accent). https://scholarlycommons.pacific.edu/euler-works/ : «866 distinct works, including books, journal articles, and some letters he deemed to be especially important».

OLD:
```
από το Ε1 μέχρι το Ε866 που είναι&nbsp;γνωστός
```
NEW:
```
από το E1 μέχρι το E866, κατά σειρά δημοσίευσης, που είναι&nbsp;γνωστός
```
Evidence: English index: «First Section. Euler’s work organized chronologically by date of publication», E1 (1726) … E866. Latin E as in the source.

OLD:
```
Αυτό αποτέλεσε έναν πολύ καλό τρόπο άμεσης προσπέλασης στα&nbsp;γραπτά του
```
NEW:
```
Έτσι εντοπίζονται εύκολα τα&nbsp;γραπτά του
```
Evidence: Style.

OLD:
```
Η ολοκληρωμένη λίστα δημοσιεύθηκε το 1913  με τον τίτλο
```
NEW:
```
Για παράδειγμα, η εργασία E53 είναι εκείνη για τις γέφυρες του Königsberg. Ο κατάλογος έχει τίτλο <i>Verzeichnis der Schriften Leonhard Eulers</i> και τρία μέρη: τα έργα κατά έτος έκδοσης, κατά έτος συγγραφής και κατά θέμα. Το δεύτερο μέρος έχει τίτλο
```
Evidence: The German title quoted is only that of Section 2: EnestromIndex-Sec2.pdf (faculty.washington.edu/etou/euler/indexes/): «Zweite Abteilung. Die Schriften Eulers chronologisch nach den Jahren geordnet, in denen sie verfaßt worden sind»; site: «Section 1 – Ordered by date published … Section 2 – Ordered by date written. Section 3 – Ordered by subject». Whole work «Verzeichnis der Schriften Leonhard Eulers» (archive.org/details/enestrom-test). E53 = Solutio problematis ad geometriam situs pertinentis (Wikipedia «Seven Bridges», link euler-works/53).

OLD:
```
ταξινομημένα με βάση το έτος που έγραψε το καθένα από αυτά]
```
NEW:
```
με χρονολογική σειρά, κατά το έτος που γράφτηκαν]
```
Evidence: Translation.

OLD:
```
<a href="http://xn--the%20enestrm%20index-sec/">The Eneström Index</a>
```
NEW:
```
Ο κατάλογος με όλους τους αριθμούς: <a href="https://scholarlycommons.pacific.edu/euler-works/">Euler Archive</a>
```
Evidence: The old href is not an address (malformed). The page used as source above is HTTP 200.

OLD:
```
alt="▪ Aριθμός Eneström"
```
NEW:
```
alt="Πορτρέτο του Leonhard Euler"
```
Evidence: Latin A; the image shows Euler, not Eneström.

OLD:
```
style="clear: left; float: left; margin-bottom: -0.5em; margin-right: 1em;"
```
NEW:
```
style="display: block; text-align: center;"
```
Evidence: Rendered at 390 px: the floated picture left a narrow column (in 37 only the word «Για» stood beside it).

## 47 — Ο ορισμός της συνάρτησης από τον Euler
OLD:
```
alt="Πώς όρισε ο Euler τη συνάρτηση"/></a></div>
```
NEW:
```
alt="Ο ορισμός της συνάρτησης από τον Euler στα αγγλικά, με το πορτρέτο του"/></a></div>
<p>Στην <em>Introductio in analysin infinitorum</em> (1748) ο Euler έδωσε τον ορισμό που βλέπουμε στην εικόνα:</p>
<blockquote><p>«Συνάρτηση μιας μεταβλητής ποσότητας είναι μια αναλυτική έκφραση που σχηματίζεται με οποιονδήποτε τρόπο από τη μεταβλητή ποσότητα και από αριθμούς ή σταθερές ποσότητες.»</p></blockquote>
<p>Συνάρτηση, δηλαδή, είναι ένας τύπος, όπως \(x^2+3x+2\).</p>
<p>Το 1755, στις <em>Institutiones calculi differentialis</em>, έδωσε έναν γενικότερο ορισμό: αν κάποιες ποσότητες εξαρτώνται από άλλες, έτσι ώστε να μεταβάλλονται όταν μεταβάλλονται εκείνες, τότε λέγονται συναρτήσεις τους. Εδώ δεν απαιτείται πια τύπος.</p>
<p>Στον σημερινό ορισμό, συνάρτηση από ένα σύνολο \(A\) σε ένα σύνολο \(B\) είναι μια αντιστοίχιση που δίνει σε κάθε στοιχείο του \(A\) ακριβώς ένα στοιχείο του \(B\).</p>
```
Evidence: Bare picture with an English quotation. Wikipedia «History of the function concept»: Introductio 1748, «A function of a variable quantity is an analytic expression composed in any way whatsoever of the variable quantity and numbers or constant quantities» (example x²+3x+2); 1755: «When certain quantities depend on others in such a way that they undergo a change when the latter change, then the first are called functions of the second».

## 49 — Επτά γέφυρες του Κένιγκσμπεργκ
OLD:
```
στην πόλη, να περάσει από κάθε γέφυρα ακριβώς μία φορά και να επιστρέψει στο σημείο από όπου ξεκίνησε;
```
NEW:
```
στην πόλη και να περάσει από κάθε γέφυρα ακριβώς μία φορά;
```
Evidence: Wikipedia «Seven Bridges of Königsberg»: «a walking tour through the bridges of the city … where each of the city's bridges is crossed exactly once»; the return is not part of the question.

OLD:
```
<strong>Λέοναρντ Όιλερ</strong>
το 1736 αντιμετώπισε το πρόβλημα με έναν εντελώς νέο τρόπο.
```
NEW:
```
<strong>Λέοναρντ Όιλερ</strong> (Leonhard Euler)
αντιμετώπισε το πρόβλημα με έναν νέο τρόπο. Παρουσίασε τη λύση του στην Ακαδημία της Αγίας Πετρούπολης τον Αύγουστο του 1735. Η εργασία του τυπώθηκε το 1741, στον 8ο τόμο των πρακτικών της Ακαδημίας.
```
Evidence: Wikipedia: «Euler's work was presented to the St. Petersburg Academy on 26 August 1735, and published … in the journal Commentarii academiae scientiarum Petropolitanae in 1741» (its scan there: commentariiacade08impe, vol. 8, pp. 128–140).

OLD:
```
Ο Euler έκανε μια επαναστατική απλοποίηση:
```
NEW:
```
Με σημερινή γλώσσα, η απλοποίηση που πέτυχε ο Euler γράφεται ως εξής:
```
Evidence: Wikipedia: «In modern terms, one replaces each land mass with an abstract "vertex" … and each bridge with … an "edge"». Robin Wilson, Gresham College lecture (gresham.ac.uk/node/15433) and Hopkins–Wilson «The Truth about Königsberg» (maa.org/node/113964): Euler did not draw this graph; its earliest appearance is in a book of 1892 (located by WebSearch).

OLD:
```
<li>κάθε περιοχή της πόλης έγινε ένα σημείο, ένας <strong>κόμβος</strong>,</li>
```
NEW:
```
<li>κάθε περιοχή της πόλης γίνεται ένα σημείο, ένας <strong>κόμβος</strong>,</li>
```
Evidence: Tense, see above.

OLD:
```
<li>κάθε γέφυρα έγινε μια γραμμή, μια <strong>ακμή</strong>.</li>
</ul>
```
NEW:
```
<li>κάθε γέφυρα γίνεται μια γραμμή, μια <strong>ακμή</strong>.</li>
</ul>
<p>
Ο ίδιος ο Euler δεν σχεδίασε τέτοιο γράφημα: δούλεψε με γράμματα για τις περιοχές και τις γέφυρες. Το γνωστό σχήμα με τους τέσσερις κόμβους εμφανίστηκε σε βιβλίο του 1892.
</p>
```
Evidence: Same sources.

OLD:
```
Κάθε φορά που φτάνουμε σε μια περιοχή μέσω μιας γέφυρας, πρέπει κάποια στιγμή να φύγουμε μέσω μιας άλλης γέφυρας.
```
NEW:
```
Κάθε φορά που περνάμε από μια περιοχή στη μέση της διαδρομής, μπαίνουμε από μία γέφυρα και βγαίνουμε από μια άλλη.
```
Evidence: The argument must cover open walks as well.

OLD:
```
Άρα οι γέφυρες σε κάθε περιοχή πρέπει να εμφανίζονται σε ζευγάρια:
μία είσοδος και μία έξοδος.
```
NEW:
```
Άρα, εκτός ίσως από την αρχή και το τέλος, οι γέφυρες κάθε περιοχής εμφανίζονται σε ζευγάρια:
μία είσοδος και μία έξοδος.
```
Evidence: As above.

OLD:
```
Επομένως κάθε περιοχή πρέπει να έχει <strong>άρτιο αριθμό γεφυρών</strong>.
```
NEW:
```
Επομένως <strong>το πολύ δύο περιοχές</strong> μπορούν να έχουν περιττό αριθμό γεφυρών: εκείνη όπου ξεκινάμε και εκείνη όπου τελειώνουμε. Αν θέλουμε και να επιστρέψουμε στην αρχή, όλες πρέπει να έχουν άρτιο αριθμό.
```
Evidence: The old text proved only the impossibility of a closed walk. Wikipedia: «exactly zero or two nodes of odd degree».

OLD:
```
Στο Κένιγκσμπεργκ όμως και οι τέσσερις περιοχές είχαν περιττό αριθμό γεφυρών.
```
NEW:
```
Στο Κένιγκσμπεργκ όμως και οι τέσσερις περιοχές είχαν περιττό αριθμό γεφυρών: 5, 3, 3 και 3.
```
Evidence: Counted on the map of the post: west island 5, east island 3, north bank 3, south bank 3 (sum 14 = 2·7).

OLD:
```
ενός κλάδου που σήμερα βρίσκεται πίσω από:
```
NEW:
```
ενός κλάδου που σήμερα χρησιμοποιείται, μεταξύ άλλων, σε:
```
Evidence: Softened.

OLD:
```
<li>τα κοινωνικά δίκτυα,</li>
<li>τους χάρτες πλοήγησης,</li>
<li>τα δίκτυα υπολογιστών,</li>
<li>τους αλγορίθμους τεχνητής νοημοσύνης.</li>
```
NEW:
```
<li>κοινωνικά δίκτυα,</li>
<li>χάρτες πλοήγησης,</li>
<li>δίκτυα υπολογιστών,</li>
<li>αλγορίθμους τεχνητής νοημοσύνης.</li>
```
Evidence: Grammar after the change above.

OLD:
```
Μελετούν τις κρυφές δομές που οργανώνουν τον κόσμο.
</strong>
</p>

</div>


</div>
```
NEW:
```
Μελετούν και τις δομές που συνδέουν τα πράγματα μεταξύ τους.
</strong>
</p>

</div>


</div>
</div>
```
Evidence: Markup: one of the two outer divs was never closed (html.parser balance before: 1 open div, after: 0). «Οργανώνουν τον κόσμο» softened.

## DUP 18 8575090234688869587
KEEP 8575090234688869587 (https://www.eisatopon.gr/2026/09/euler_0748148613.html) / DELETE 18 (1747027743494795584). Same story (conjecture, 1966, 27⁵+84⁵+110⁵+133⁵=144⁵, «one example is enough») already told better and correctly there. Post 18 credits the 1966 discovery to Lander, Parkin and Selfridge (the paper, picture of post 34, is by Lander and Parkin only), gives as its example of the conjecture «ένα άθροισμα τεσσάρων τετάρτων δυνάμεων δεν θα μπορούσε ποτέ να ισούται με μία τέταρτη δύναμη», which the conjecture does not say (it needs at least 4 terms; 30⁴+120⁴+272⁴+315⁴=353⁴), contains :contentReference[oaicite:1] and a second full English text behind buttons. No comments.

## DUP 27 4527517932762120822
KEEP 4527517932762120822 (https://www.eisatopon.gr/2024/01/the-theorem-of-day-eulers-product.html) / DELETE 27 (1330753364199821317). 27 is a bare picture of the same sieve proof; the kept post has the statement, the proof in Greek, the condition Re s > 1 and a numerical example. The picture of 27 also states «s ∈ ℂ» without Re s > 1. No comments.

## DUP 28 1259628745072643445
KEEP 1259628745072643445 (https://www.eisatopon.gr/2026/08/euler.html) / DELETE 28 (1283696889969901564). 28 is a bare picture of Σ1/n = Π1/(1−1/p), both sides divergent, with a Wikipedia link; the kept post presents the same relation with Euler's argument for infinitely many primes. No comments.

## DUP 30 3191496857860860081
KEEP 3191496857860860081 (https://www.eisatopon.gr/2026/08/blog-post_225.html) / DELETE 30 (2480190163647235086). The live post describes the same picture (formula, plot of the first 10 000 values, line y = x − 1) and explains it in Greek; 30 is the bare picture. No comments.

## DUP 32 4673371170172188883
KEEP 4673371170172188883 (https://www.eisatopon.gr/2012/02/100_20.html, has 1 comment) / DELETE 32 (6277269214855679035). 32 has only portraits with English names of 12 mathematicians, in exactly the order of the first 12 names of the list of 100 in the kept post, published two days later. The word «μεγαλύτεροι» has no source in 32.

## DUP 34 1317019422953817056
KEEP 1317019422953817056 (https://www.eisatopon.gr/2026/02/the-shortest-paper-that-shook.html) / DELETE 34 (2719839186349391903). Both show the two-sentence paper of 1966; the kept post explains it. In 34 the words «εργασία των Lander και Parkin» link to the article on a different conjecture (Lander–Parkin–Selfridge). No comments.

## DUP 41 20
KEEP 20 (8135941304387342560, 1 comment) / DELETE 41 (5330340038703222544). The two Drive PDFs have identical text (pdftotext md5 69ce67ab5667d1abd8677667d293c4c2 for both): the same article of Π. Τσαμτσακίρη.

## DUP 48 5264187801697812229
KEEP 5264187801697812229 (https://www.eisatopon.gr/2026/09/euler.html) / DELETE 48 (1393809724942793158). Same structure: 1769, Lander–Parkin 1966, Elkies, Frye 1988 with the same numbers, relation to Fermat, «one counterexample is enough». Both are correct in the text; the kept one is already revised and has a timeline and the original papers as sources. The current title of 48 is wrong: the general conjecture fell in 1966, i.e. 197 years after 1769, not 218. If you prefer to keep 48 it needs only the title below.

## DUP eu2#6 7765134602309080974
KEEP 7765134602309080974 (https://www.eisatopon.gr/2026/10/euler-aime-23.html) / DELETE eu2#6 (7160645730377713085). Same question «which n» with the same identity (AIME 1989); eu2#6 credits Selfridge with the 1966 result, while the paper has two authors, and adds nothing else that the live posts 6766548808426020838 and 8088990509965243032 (Elkies numbers) do not have.

## TITLE 0: Γινόμενο του Euler και πρώτοι αριθμοί: Το πρώτο βήμα προς την υπόθεση Riemann (βίντεο)
## TITLE 1: Απόδειξη της σχέσης ζ(x)Γ(x) = ∫ uˣ⁻¹/(eᵘ − 1) du από 0 έως ∞ για x > 1
## TITLE 7: Γκράφιτι με την ταυτότητα του Euler e^(iπ) + 1 = 0 σε αποθήκη στο λιβάδι
## TITLE 15: Maria Chudnovsky: Τα τέλεια γραφήματα και τα τραπέζια ενός γάμου (podcast)
## TITLE 18: Εικασία του Euler για αθροίσματα δυνάμεων: Πώς ανατράπηκε με υπολογιστή το 1966
## TITLE 20: Επτά γέφυρες του Königsberg: Λύση με βαθμούς κορυφών και άρθρο του PRIME (PDF)
## TITLE 21: Βιβλίο «Euler: The Master of Us All» του William Dunham και η φράση του Laplace
## TITLE 22: Πώς ο Euler βρήκε ότι ο 4294967297 = 2³² + 1 είναι σύνθετος αριθμός (βίντεο)
## TITLE 23: Ποιο σύγχρονο βιβλίο μαθηματικών συγκρίνεται με τα Στοιχεία του Ευκλείδη;
## TITLE 24: Μιγαδικός αριθμός z = x + iy σε πολική μορφή z = Re^(iθ) με τον τύπο του Euler
## TITLE 27: Συνάρτηση ζήτα και γινόμενο του Euler: Απόδειξη με διαδοχική διαγραφή πολλαπλασίων
## TITLE 28: Αρμονική σειρά και γινόμενο του Euler στους πρώτους αριθμούς: Σ1/n και Π1/(1 − 1/p)
## TITLE 29: Τύπος ανάκλασης Γ(x)Γ(1 − x) = π/ημ(πx): Απόδειξη με άπειρα γινόμενα
## TITLE 30: Συνάρτηση φ(n) του Euler: Τύπος με τους πρώτους παράγοντες και γράφημα 10.000 τιμών
## TITLE 32: Δώδεκα μεγάλοι μαθηματικοί σε πορτρέτα: Από τον Αρχιμήδη ως τον Grothendieck
## TITLE 33: Βιβλίο «Euler Through Time» του Varadarajan: Τιμές της ζήτα και αποκλίνουσες σειρές
## TITLE 34: Εργασία δύο προτάσεων των Lander και Parkin (1966) για την εικασία του Euler
## TITLE 35: Διαδρομή του ίππου σε ημιμαγικό τετράγωνο 8×8: Του Beverley και όχι του Euler
## TITLE 36: Γιατί ο Euler θεωρούσε τις απείρως μικρές ποσότητες ίσες με το μηδέν
## TITLE 37: Η στοίβα με τα χειρόγραφα του Euler και γιατί οι εργασίες του τυπώνονταν ανάποδα
## TITLE 39: Ταυτότητα του Euler e^(iπ) + 1 = 0: Πώς προκύπτει για θ = π από τον τύπο του e^(iθ)
## TITLE 40: Εξισώσεις του Euler για τα ρευστά: Ντοκιμαντέρ της Ελβετικής Μαθηματικής Εταιρείας
## TITLE 41: Γέφυρες του Königsberg και θεωρία γραφημάτων: Άρθρο από το περιοδικό PRIME (PDF)
## TITLE 42: How Euler Did It: Τα άρθρα του Ed Sandifer για το έργο του Euler (2003–2010)
## TITLE 43: Ταινία Hidden Figures: Σε ποιο βιβλίο βρίσκει η Katherine Johnson τη μέθοδο Euler;
## TITLE 44: Η εργασία του Euler που γενίκευσε το παραγοντικό: Πρώτη σελίδα και άπειρο γινόμενο
## TITLE 46: Αριθμός Eneström: Τι σημαίνουν οι κωδικοί E1 έως E866 στα έργα του Euler
## TITLE 47: Πώς όρισε ο Euler τη συνάρτηση το 1748 και πώς άλλαξε τον ορισμό το 1755
## TITLE 48: Εικασία του Euler (1769): Αντιπαραδείγματα με πέμπτες και τέταρτες δυνάμεις
## TITLE 49: Οι επτά γέφυρες του Κένιγκσμπεργκ: Γιατί δεν υπάρχει διαδρομή που τις περνά όλες;

## IMG 37: the portrait does not show Euler
The picture (241×242) shows an unidentified 18th-century man with a red and gold uniform, a blue sash and the star of an order. It looks nothing like the portraits of Euler in the same batch (Handmann, posts 18, 40, 46). Replace it with a portrait of Euler, e.g. the Handmann pastel already on the blog (picture 1 of post 18, which is proposed for deletion, or the picture of post 40), and set alt="Πορτρέτο του Leonhard Euler".

## IMG 1: «x > 0» above the equals sign
It should read «x > 1» (the integral diverges for x ≤ 1). The correct condition and a warning are now in the text; redrawing is optional.

## IMG 46: tiny hot-linked thumbnail
The picture is a 100×125 px Google thumbnail (t3.gstatic.com), not stored on the blog. It loads today, but upload a proper portrait of Euler instead.

## UNVERIFIED
- 37: no contemporary witness (Fuss, Condorcet, MacTutor) was found for the «half hour before dinner»: the Fuss eulogy (MacTutor) and the Condorcet eulogy (Euler Archive) were searched for dinner/printer/pile, and three web searches were made. The text therefore says «ανέκδοτο … η προέλευσή του δεν είναι σαφής». The stack-of-manuscripts story is given as told by Burton.
- 21: the content of the linked PDF (www.ams.org, 403 to scripts) could not be opened; the description «τελευταίες σελίδες» rests only on its file name dol022-endmatter.pdf.
- 49: that the graph first appeared in a book of 1892 was read in web-search extracts of Robin Wilson's Gresham lecture, not in the lecture itself.
- 40: the subject of the film was judged from 23 frames (one per 30 s); the sound was not checked.

## NOTES
- eu_map calls this group «eu3-B» and gives it the clusters zeta/Euler product, Königsberg, sums of powers, Eneström/Euler Archive.
- Zeta cluster: 0 (video) and 1 (ζΓ relation) stay; 27 and 28 are duplicates of revised live posts. 1 is not the same as 4489816814102488309, whose picture gives only the definitions of ζ and Γ.
- Königsberg cluster: 15 (podcast), 20 (PDF article, 1 comment) and 49 (own article with map) stay, besides the live riddle 5488875420170642206 and 3848811119061129590. Only 41 goes.
- Eneström cluster: 42 (column), 46 (numbers) and eu2#19 (Euler Archive) have different content; all stay. In eu2#19 use https://scholarlycommons.pacific.edu/euler/ (HTTP 200), the present home of the Archive.
- e^(iπ) cluster (decided by eu1-A): the edits of 7, 24 and 39 are written as if the posts stay. 24 is really about the polar form of a complex number, not about e^(iπ)+1=0, and is worth keeping.
- Selected live posts outside this batch, seen while comparing: 3191496857860860081 defines φ(n) as counting «τους θετικούς ακέραιους που είναι πρώτοι … με n» without «μέχρι το n» (as written, infinitely many). 4673371170172188883 still has a truncated title ending in «Carl F».
- Sums of powers: the date of the conjecture is given as 1769 in most posts and as 1778 in 6766548808426020838. Wikipedia now says «presented … in 1778»; other sources say 1769. Not a contradiction to fix blindly, but the blog should mention both dates once, in the post that is kept as the main one.
- 7 and 24 pictures with English lettering are fine. Picture 23_00 is decorative with invented letters («AL-KHWARZMI»). Picture 48_00 is correct (95800⁴+217519⁴+414560⁴=422481⁴ recomputed).
- 18, 34, 48: 27⁵+84⁵+110⁵+133⁵=144⁵=61917364224 recomputed, true.
- 49 and 48: the header <img> has no width/max-width in its tag; on a bare page it overflows (1650 px at a 390 px screen). The theme probably limits it; the build should make sure.
- Link tests: math.ch, eulerarchive.maa.org/hedi, scholarlycommons.pacific.edu, proofwiki, mathvault, archive.org, johndcook.com, both Drive files, Spotify and the three YouTube videos answer 200. www.maa.org, www.ams.org and sciencedirect.com answer 403 to scripts (bot block). No DEADLINK in this group.

## DESC
- 0: Το γινόμενο του Euler για τη συνάρτηση ζήτα, με αριθμητικό παράδειγμα για s = 2 και ένα βίντεο του καναλιού Lemmaxiom.
- 1: Η σχέση ζ(x)Γ(x) με το ολοκλήρωμα του uˣ⁻¹/(eᵘ − 1), η απόδειξή της με γεωμετρική σειρά και δύο παραδείγματα για x = 2 και x = 4.
- 7: Η ταυτότητα του Euler ζωγραφισμένη στον τοίχο μιας αποθήκης μέσα σε λιβάδι και πώς προκύπτει από τον τύπο του.
- 15: Podcast του Quanta με τη Maria Chudnovsky για τη θεωρία γραφημάτων και τι λέει το ισχυρό θεώρημα των τέλειων γραφημάτων.
- 18: Η εικασία του Euler για αθροίσματα δυνάμεων και το αντιπαράδειγμα με πέμπτες δυνάμεις που βρέθηκε με υπολογιστή το 1966.
- 20: Άρθρο του PRIME για τις επτά γέφυρες του Königsberg, η λύση με τους βαθμούς των κορυφών και δύο διορθώσεις στο κείμενο.
- 21: Το βιβλίο του William Dunham για τον Euler, η προέλευση της φράσης του τίτλου και η ισότητα που υπάρχει στο εξώφυλλο.
- 22: Ο Euler έδειξε ότι ο 2³² + 1 διαιρείται με το 641: πώς περιορίζονται οι δοκιμές και βίντεο με την ιστορία.
- 23: Τα Στοιχεία, η άλγεβρα του al-Khwarizmi, η Introductio του Euler και το ερώτημα ποιο βιβλίο έχει ανάλογη θέση στην εποχή μας.
- 24: Καρτεσιανή και πολική μορφή μιγαδικού αριθμού με τον τύπο του Euler, παράδειγμα για το 1 + i και διόρθωση στην εικόνα.
- 27: Απόδειξη σε εικόνα ότι η σειρά της συνάρτησης ζήτα του Riemann ισούται με το γινόμενο του Euler στους πρώτους αριθμούς.
- 28: Η σχέση της αρμονικής σειράς με το γινόμενο του Euler στους πρώτους αριθμούς, γραμμένη με το χέρι σε μια εικόνα.
- 29: Ο τύπος ανάκλασης του Euler για τη συνάρτηση Γάμμα, η απόδειξή του με άπειρα γινόμενα και οι τιμές για x = 1/2 και x = 1/4.
- 30: Η συνάρτηση φ(n) του Euler σε μια εικόνα: ο τύπος με τους πρώτους παράγοντες και το γράφημα των πρώτων 10.000 τιμών.
- 32: Πορτρέτα δώδεκα μαθηματικών, από τον Νεύτωνα, τον Αρχιμήδη και τον Gauss ως τον Leibniz, τον Grothendieck και τον Fermat.
- 33: Το βιβλίο του V. S. Varadarajan για το έργο του Euler: στοιχεία έκδοσης, τα έξι κεφάλαια και πού μπορεί κανείς να το δανειστεί.
- 34: Η εργασία δύο προτάσεων με την οποία οι Lander και Parkin έδωσαν το 1966 αντιπαράδειγμα στην εικασία του Euler.
- 35: Τετράγωνο 8×8 με γραμμές και στήλες αθροίσματος 260 που είναι και διαδρομή ίππου: ποιος το έφτιαξε και γιατί λέγεται ημιμαγικό.
- 36: Τι έγραψε ο Euler το 1755 για τις απείρως μικρές ποσότητες, η σύγκριση με τον κόκκο σκόνης και τη Γη και ένα παράδειγμα.
- 37: Δύο ιστορίες για τον τρόπο που έγραφε και δημοσίευε ο Euler: η μισή ώρα πριν το φαγητό και η στοίβα των χειρογράφων.
- 39: Η ταυτότητα του Euler, τι σημαίνουν τα e, i και π και πώς προκύπτει από τον τύπο του e^(iθ) για θ = π.
- 40: Ντοκιμαντέρ του 2007 για τις εξισώσεις του Euler στην κίνηση των ρευστών, με τις ίδιες τις εξισώσεις και σύνδεσμο.
- 41: Άρθρο του περιοδικού PRIME του Μαθηματικού Α.Π.Θ. για το πρόβλημα των επτά γεφυρών του Königsberg, σε PDF.
- 42: Η στήλη του Ed Sandifer για το έργο του Euler: τι περιέχει, πού βρίσκονται τα άρθρα και οι δύο τόμοι που κυκλοφόρησαν.
- 43: Το βιβλίο των Margenau και Murphy που φαίνεται στην ταινία Hidden Figures και πώς λειτουργεί η τροποποιημένη μέθοδος Euler.
- 44: Η πρώτη σελίδα της εργασίας E19 του Euler, με το άπειρο γινόμενο και το ολοκλήρωμα που επεκτείνουν το παραγοντικό.
- 46: Τι είναι ο αριθμός Eneström, πώς αριθμήθηκαν τα 866 έργα του Euler και ποια είναι τα τρία μέρη του καταλόγου.
- 47: Οι δύο ορισμοί της συνάρτησης που έδωσε ο Euler, το 1748 και το 1755, δίπλα στον σημερινό ορισμό με σύνολα.
- 48: Η εικασία του Euler για αθροίσματα δυνάμεων, τα αντιπαραδείγματα των Lander, Parkin, Elkies και Frye και η σχέση με τον Fermat.
- 49: Το πρόβλημα των επτά γεφυρών του Κένιγκσμπεργκ, η απόδειξη του Euler ότι δεν λύνεται και η αρχή της θεωρίας γραφημάτων.
