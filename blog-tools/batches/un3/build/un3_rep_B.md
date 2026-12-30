# un3 group B: posts 25–49

## DUP un3#45 6950588148461848830 live 8844747881746357025
KEEP 8844747881746357025, DELETE un3#45 6950588148461848830. The same comparison of ∫₀^(∫₀¹e^(−x²)dx) e^(x²)dx with ∫₀^(∫₀¹e^(x²)dx) e^(−x²)dx; in #45 the formulas are only in a picture, the live post has them in LaTeX. Answer for the kept post in un3_live_B.md.

## DUP un3#47 4590921170659061188 live 2838338938413102234
KEEP 2838338938413102234, DELETE un3#47 4590921170659061188. The same integral ∫(2 ln x + 1)e^((ln x)²)dx (MIT Integration Bee), published twice on 9 and 10 May 2023. Answer for the kept post in un3_live_B.md.

## DUP un3#48 4385647395096423257 live 4981874673380925668
KEEP 4981874673380925668, DELETE un3#48 4385647395096423257. The same integral ∫ from 1/2 to 2 of log(log(x+1/x)/log(x²−x+17/4))dx. Answer and the source line «MIT Integration Bee» for the kept post in un3_live_B.md.

Summary: DELETE un3#45, #47, #48. KEEP un3#25–#31, #34–#44, #46, #49. The three kept posts outside the batch answer 200 (curl) and are not marked DELETE in the un1/un2 reports. No other duplicates start in this range: text and formulas searched in all5.json; the chess positions #38, #39, #40 compared by occupied squares with the pictures of all chess posts of the blog (no equal position); #29 and #30 have their own content (a video, a photograph) beside the Galois biographies; #42 is not the same expression as the live 6 ÷ 2(1+2) posts.

## DEADLINK 32
The post is only the film http://twigonglow.com/films/embed/measurement-and-scale-jai-singh-1749/ and one English line. The domain does not exist any more (dns.google: Status 3, NXDOMAIN; curl: could not resolve host).

## DEADLINK 33
The post is only the film http://twigonglow.com/films/embed/properties-of-shape-arches-1819/ and one English line. Same dead domain as #32.


## 25 — Euclid’s game
OLD:
```
Η Λουκία και ο Γαβριήλ
```
NEW:
```
Η Ιουλία και ο Γαβριήλ
```
Evidence: The same player is called «Ιουλία» in the three other places of the post.

OLD:
```
δύο θετικούς ακέραιους αριθμούς σε έναν πίνακα
```
NEW:
```
δύο θετικούς ακέραιους αριθμούς σε έναν πίνακα και παίζουν εναλλάξ
```
Evidence: Precision: the turns were not mentioned.

OLD:
```
Πρέπει να αφαιρέσει κάποιο πολλαπλάσιο του μικρότερου
```
NEW:
```
Σε κάθε κίνηση, ο παίκτης αφαιρεί κάποιο θετικό πολλαπλάσιο του μικρότερου
```
Evidence: The text gave the rule only for one player; the multiple 0 must be excluded, otherwise a player could pass.

OLD:
```
να γράψει αυτόν τον αριθμό στον πίνακα και μετά να σβήσει τον μεγαλύτερο αριθμό από τον πίνακα
```
NEW:
```
γράφει το αποτέλεσμα στον πίνακα και σβήνει τον μεγαλύτερο αριθμό
```
Evidence: Same sentence, new syntax.

OLD:
```
$81-30=51$ και να σβήσει το $81,$ ή να γράψει $81-2 \cdot 30=21$ και να σβήσει $51.$
```
NEW:
```
$81-30=51$ και να σβήσει το $81,$ ή να γράψει $81-2 \cdot 30=21$ και να σβήσει πάλι το $81.$
```
Evidence: Error: 51 is not on the board in the second case; the numbers are 81 and 30 and by the rule the larger one, 81, is erased.

OLD:
```
alt="Το παιχνίδι του Ευκλείδη"
```
NEW:
```
alt="Παιδί που σκέφτεται μπροστά σε πίνακα αριθμών, με την επιγραφή Euclid’s Game"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Στρατηγική νίκης έχει ο πρώτος παίκτης, ο Γαβριήλ.</p>
<p style="text-align: justify;">Αφαιρεί $2\cdot 45=90$ και γράφει $33$. Στον πίνακα μένουν οι αριθμοί $45$ και $33$. Η Ιουλία έχει μόνο μία κίνηση, $45-33=12$.</p>
<p style="text-align: justify;">Από τους $33$ και $12$ ο Γαβριήλ γράφει $33-2\cdot 12=9$. Η Ιουλία έχει πάλι μόνο μία κίνηση, $12-9=3$. Από τους $9$ και $3$ ο Γαβριήλ γράφει $9-3\cdot 3=0$ και κερδίζει.</p>
<p style="text-align: justify;">Αν στην αρχή έγραφε $78$ αντί για $33$, η Ιουλία θα έγραφε εκείνη το $33$ και θα κέρδιζε.</p>
</details>
</article>
```
Evidence: python (un3B_calc.py, full game tree): «25 win(123,45) True winning new numbers [33]», (45,33) lost with no winning move, (33,12) → [9], (12,9) lost, (9,3) → [0], (78,45) → [33].


## 26 — slides on Book X
OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Παρουσίαση της Μαρίας Δ. Χάλκου, σχολικής συμβούλου, με ημερομηνία 15 Ιουλίου 2014. Έχει επτά διαφάνειες στα ελληνικά. Στο SlideShare έχει τον τίτλο «Irrational Numbers. The mystery».</p>
<p style="text-align: justify;">Οι διαφάνειες ξεκινούν από τον ορισμό του άρρητου αριθμού και τη διάκριση σε αλγεβρικούς και υπερβατικούς. Συνεχίζουν με την ανακάλυψη των ασύμμετρων μεγεθών, τις απόψεις του Πλάτωνα και του Αριστοτέλη και τις άρρητες γραμμές του Θεαίτητου και του Ευκλείδη.</p>
<p style="text-align: justify;"><b>Ένα παράδειγμα με σημερινούς όρους:</b> τα τμήματα με μήκη $1$ και $\sqrt2$ είναι ασύμμετρα, αλλά τα τετράγωνά τους έχουν εμβαδά $1$ και $2$. Το άθροισμα $1+\sqrt2$ είναι διωνυμική γραμμή, η διαφορά $\sqrt2-1$ είναι αποτομή και η $\sqrt{1\cdot\sqrt2}=\sqrt[4]{2}$ είναι μέση γραμμή.</p>
</article>
```
Evidence: The seven slides were read in the embed (https://www.slideshare.net/slideshow/embed_code/36981480, 200): slide 1 «ΑΡΡΗΤΟΙ ΑΡΙΘΜΟΙ ΤΟ 10ο ΒΙΒΛΙΟ ΤΟΥ ΕΥΚΛΕΙΔΗ 15/7/2014 Dr. Maria D. Chalkou, State High School Advisor»; slide 6 defines διωνυμική (sum), αποτομή (difference), μέση γραμμή (γ² = αβ) for lines commensurable in square only. oEmbed title «Irrational Numbers. The mystery», totalSlides 7.


## 27 — the word «γωνία»
OLD:
```
Περιοδικό «Μελέτη», τ. 5</div>
</div>
```
NEW:
```
Περιοδικό «Μελέτη», τ. 5, Νοέμβριος 2019, σελ. 108–124</div>
<p style="text-align: justify;">Το άρθρο παρακολουθεί τη λέξη «γωνία» μέσα από αρχαία κείμενα, με το πρωτότυπο και μετάφραση των αποσπασμάτων. Ξεκινά από τη λέξη «αγκών», που στην Ιλιάδα (ραψωδία 16) σημαίνει και τη γωνιά του τείχους της Τροίας, και από τη λέξη «αγκάς».</p>
<p style="text-align: justify;">Ακολουθούν ο Ηρόδοτος, στον οποίο εμφανίζεται για πρώτη φορά η λέξη «γωνία», ο Πλάτωνας (Φίληβος, Μένων, Τίμαιος) και ο ορισμός του Ήρωνα. Το τελευταίο μέρος εξετάζει τον ορισμό της επίπεδης γωνίας στο πρώτο βιβλίο των Στοιχείων του Ευκλείδη, όπου η γωνία είναι κλίση δύο γραμμών.</p>
</div>
```
Evidence: PDF downloaded from the Drive link of the post (17 pages, footer «Περιοδικό Μελέτη 5 … 108 … Νοέμβριος 2019» to page 124); section headings: «1. Η αφετηρία: Η λέξη άγκών», «2. Η λέξη ἀγκάς», «3. Η λέξη γωνία στον Ηρόδοτο», «4. … Πλάτωνα», «5. Η γωνία στα Στοιχεία του Ευκλείδη»; page 1: «εμφανίζεται για πρώτη φορά σε κείμενα του Ηρόδοτου»; Ήρων, Όροι 15.12; Iliad 16.698–704 «στη γωνιά του τείχους».


## 28 — accelerating universe, January 1998
OLD:
```
alt="9 Ιανουαρίου: This day in sience history"
```
NEW:
```
alt="Αφίσα στα αγγλικά με σχέδιο του σύμπαντος που διαστέλλεται και τη λεζάντα Discovery of Accelerating Universe, 9 Ιανουαρίου 1998"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Η εικόνα γράφει: «Στις 9 Ιανουαρίου 1998 δύο διεθνείς ομάδες επιστημόνων ανακοίνωσαν την ανακάλυψη ότι οι γαλαξίες επιταχύνονται». Η πραγματική σειρά των γεγονότων ήταν λίγο διαφορετική.</p>
<p style="text-align: justify;">Τον Ιανουάριο του 1998, στη συνάντηση της Αμερικανικής Αστρονομικής Εταιρείας, δύο ομάδες παρουσίασαν μετρήσεις από μακρινούς υπερκαινοφανείς αστέρες: η Supernova Cosmology Project του Saul Perlmutter και η High-Z Supernova Search Team. Στις 9 Ιανουαρίου οι New York Times έγραψαν ότι, σύμφωνα με τα νέα δεδομένα, το σύμπαν θα διαστέλλεται για πάντα.</p>
<p style="text-align: justify;">Ο Adam Riess έγραψε αργότερα ότι τα στοιχεία εκείνης της συνάντησης έδειχναν μόνο πως η διαστολή επιβραδύνεται το πολύ λίγο. Το άρθρο της ομάδας High-Z με τις ενδείξεις για <b>επιταχυνόμενη</b> διαστολή αναρτήθηκε στο arXiv στις 15 Μαΐου 1998. Η ομάδα του Perlmutter κατέληξε στο ίδιο συμπέρασμα την ίδια περίοδο.</p>
<p style="text-align: justify;">Το Νόμπελ Φυσικής του 2011 δόθηκε στους Saul Perlmutter, Brian Schmidt και Adam Riess για αυτή την ανακάλυψη.</p>
</article>
```
Evidence: Riess, Shaw lecture, https://www.stsci.edu/~ariess/old/shawlecture.pdf : «Preliminary results from our team and an update from the SCP were reported at the January 1998 AAS to be only good enough to show that the Universe was decelerating only modestly (at most)» and «Saul’s competing team reached the same conclusion during this same period of time (Perlmutter et al. 1999)». Wikipedia «High-Z Supernova Search Team» (raw) cites New York Times 1998-01-09, «New Data Suggest Universe Will Expand Forever». arXiv astro-ph/9805201 «Submitted on 15 May 1998». Wikipedia «Adam Riess» (raw): «2011 Nobel Prize in Physics with Saul Perlmutter and Brian Schmidt».


## 29 — video on Galois
OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το βίντεο «A Brief History of Évariste Galois» είναι του καναλιού moderndaymath, στα αγγλικά, και δημοσιεύτηκε στις 28 Αυγούστου 2022. Παρακολουθεί τη ζωή του με χρονολογική σειρά: σχολικά χρόνια, πρώτη δημοσίευση, τρεις απορρίψεις από την Ακαδημία, θάνατος του πατέρα του, πολιτική δράση, φυλακή και μονομαχία. Στο τέλος εξετάζει ένα χειρόγραφο για τη θεωρία ομάδων.</p>
<p style="text-align: justify;">Ο Galois γεννήθηκε στις 25 Οκτωβρίου 1811 και πέθανε στις 31 Μαΐου 1832, σε ηλικία 20 ετών. Σε κάθε πολυωνυμική εξίσωση με ρητούς συντελεστές αντιστοιχεί μια ομάδα μεταθέσεων των ριζών της. Η εξίσωση λύνεται με ριζικά ακριβώς όταν η ομάδα αυτή είναι επιλύσιμη. Για παράδειγμα, η $x^5-4x+2=0$ έχει ομάδα $S_5$ και δεν λύνεται με ριζικά.</p>
</article>
```
Evidence: oEmbed 200: «A Brief History of Évariste Galois / moderndaymath»; the YouTube page gives «Aug 28, 2022» and the chapters (First Publication, First/Second/Third Academy Rejection, Father’s Death, Becoming More Political, Prison, Brief Affair, Death, Group Theory Manuscript). MacTutor: born 25 October 1811, died 31 May 1832. python (un3B_check.py): x⁵−4x+2 irreducible over ℚ (Eisenstein, p = 2) and exactly 3 real roots, so its group is S₅.


## 30 — Galois monument
OLD:
```
alt="Το μνημείο του Εβαρίστ Γκαλουά"
```
NEW:
```
alt="Λίθινη στήλη με την επιγραφή Évariste Galois, mathématicien, 1811–1832, σε κοιμητήριο, με λευκή πλάκα στη βάση"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
στο νεκροταφείο του <a
```
NEW:
```
στο νεκροταφείο της γενέτειράς του, του <a
```
Evidence: MacTutor: «Born 25 October 1811 Bourg La Reine»; «A monument was erected in his honour in the cemetery of his birthplace, Bourg-la-Reine».

OLD:
```
Ο Évariste Galois θάφτηκε σε κοινό τάφο η τοποθεσία του οποίου είναι άγνωστη.</div>
```
NEW:
```
Ο Évariste Galois θάφτηκε στις 2 Ιουνίου 1832 στο κοιμητήριο του Μονπαρνάς, στο Παρίσι, σε κοινό τάφο, η ακριβής θέση του οποίου είναι άγνωστη.</div>
<p style="text-align: justify;">Στη στήλη διαβάζουμε: «Évariste Galois, mathématicien, 1811–1832». Η λευκή πλάκα στη βάση είναι αφιερωμένη στον πατέρα του, Nicolas-Gabriel Galois. Γράφει ότι ήταν δήμαρχος του Bourg-la-Reine για 15 χρόνια και ότι πέθανε στο Παρίσι στις 2 Ιουλίου 1829.</p>
```
Evidence: MacTutor, https://mathshistory.st-andrews.ac.uk/Biographies/Galois/ : «his funeral was held on 2 June … He was buried in a mass grave in the Montparnasse Cemetery, the exact location of which is no longer known … An inscription on a marble plaque at the base honours his father, N G Galois, the mayor». The plaque was read in the picture: «Nicolas Gabriel GALOIS Maire de Bourg-la-Reine pendant 15 ans décédé à Paris le 2 juillet 1829».


## 31 — lecture on logarithmic scale
OLD:
```
<blockquote class="twitter-tweet" data-media-max-width="560"><p lang="en" dir="ltr">Two maths questions, one tough, one easy. Or so it seems.<br><br>So begins <a href="https://twitter.com/BristOliver?ref_src=twsrc%5Etfw">@BristOliver</a>&#39;s homage to the representative brilliance of the log scale. Watch his Oxford Mathematics Public Lecture, online Wed 6th March, 5-6pm &amp; any time after.<br><br>Lecture:<a href="https://t.co/5sdeN38Boe">https://t.co/5sdeN38Boe</a> <a href="https://t.co/zbJO3ZGVTf">pic.twitter.com/zbJO3ZGVTf</a></p>&mdash; Oxford Mathematics (@OxUniMaths) <a href="https://twitter.com/OxUniMaths/status/1764630683605995551?ref_src=twsrc%5Etfw">March 4, 2024</a></blockquote> <script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>
```
NEW:
```
<div style="margin:18px auto;max-width:760px;"><iframe allowfullscreen="" loading="lazy" src="https://www.youtube.com/embed/UsK52iZMsxo" title="Logging the World - Oliver Johnson" style="aspect-ratio:16/9;border:0;border-radius:10px;height:auto;width:100%;"></iframe></div>
<p style="text-align: justify;">Το βίντεο «Logging the World» είναι δημόσια διάλεξη της σειράς Oxford Mathematics Public Lectures, στα αγγλικά. Ομιλητής είναι ο Oliver Johnson, καθηγητής Θεωρίας Πληροφορίας στο Πανεπιστήμιο του Bristol. Η διάλεξη έγινε στις 14 Φεβρουαρίου 2024. Σύμφωνα με την ανακοίνωση, εξηγεί βασικά στοιχεία και την ιστορία των λογαρίθμων και γιατί ταιριάζουν σε δεδομένα όπως τα κρούσματα της COVID ή οι ακόλουθοι στο Instagram.</p>
<p style="text-align: justify;">Σε λογαριθμική κλίμακα ίσες αποστάσεις σημαίνουν ίσους λόγους: το $1$ απέχει από το $10$ όσο το $10$ από το $100$. Αν $y=c\cdot a^{x}$ με $a,c\gt 0$, τότε $$\log y=\log c+x\log a.$$ Έτσι η εκθετική αύξηση φαίνεται ως ευθεία, και από την κλίση της βρίσκουμε πόσο γρήγορα μεγαλώνει η ποσότητα.</p>
```
Evidence: The tweet only announced the broadcast of 6 March 2024; its short link leads to https://www.youtube.com/watch?v=UsK52iZMsxo , oEmbed 200 «Logging the World - Oliver Johnson / Oxford Mathematics». https://www.maths.ox.ac.uk/node/66544 : «Date Wed, 14 Feb 2024 17:00 … explain some of the basics and history of logarithms, and show why they are a natural tool to represent numbers ranging from COVID data to Instagram followers … Professor of Information Theory … University of Bristol».


## 34 — OHIO
OLD:
```
Το OHIO διαβάζετε το ίδιο οριζόντια και κατακόρυφα.
```
NEW:
```
Το OHIO διαβάζεται το ίδιο οριζόντια και κατακόρυφα.
```
Evidence: Spelling: passive third person «διαβάζεται».

OLD:
```
alt="O H I O"
```
NEW:
```
alt="Κινούμενη εικόνα: η λέξη OHIO στρέφεται από κατακόρυφη σε οριζόντια θέση και πάλι πίσω"
```
Evidence: All 61 frames of the GIF were checked.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Με στροφή κατά $90^\circ$ το H μοιάζει με I (με τις μικρές οριζόντιες γραμμές στα άκρα) και το I μοιάζει με H, ενώ το O δεν αλλάζει. Όταν η λέξη στρέφεται αντίθετα από τους δείκτες του ρολογιού, τα γράμματα από πάνω προς τα κάτω είναι τα O, I, H, O της αρχικής λέξης. Μετά τη στροφή όμως διαβάζονται O, H, I, O.</p>
</article>
```
Evidence: Seen in the GIF: frame 1 (vertical) shows from top to bottom O, H-shape, I-shape, O; frames 28–32 show the horizontal word.


## 35 — moves 3–4 on the grid
OLD:
```
(0,0)<span class="katex"><span aria-hidden="true" class="katex-html"><span class="base"><span class="mclose">)</span></span></span></span>
```
NEW:
```
(0,0)
```
Evidence: A stray second «)» was visible.

OLD:
```
<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">(</mo><mn>1</mn><mo separator="true">,</mo><mn>0</mn><mo stretchy="false">)</mo></mrow><annotation encoding="application/x-tex">(1,0)</annotation></semantics></math></span></span>
```
NEW:
```
$(1,0)$
```
Evidence: The copied KaTeX/MathML markup can show the point twice («(1,0)(1,0)»).

OLD:
```
alt="Ελάχιστες κινήσεις για να φτάσουμε στο (1,0)"
```
NEW:
```
alt="Τεθλασμένη γραμμή με δέκα τμήματα σε σύστημα αξόνων, από το (0,0) ως το (3,−1)"
```
Evidence: Vertices read from the picture: (0,0), (−3,−4), (−7,−1), (−3,2), (−6,6), (−2,3), (2,0), (−1,4), (−4,0), (−1,−4), (3,−1); python: 10 moves, all allowed.

OLD:
```
διαδρομή με <strong data-end="379" data-start="371">δέκα</strong> κινήσεις.
```
NEW:
```
διαδρομή με <strong data-end="379" data-start="371">δέκα</strong> κινήσεις, που καταλήγει στο $(3,-1)$.
```
Evidence: See the vertices above; without this the reader may think that the path ends at (1,0).

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Χρειάζονται $7$ κινήσεις (επιλογή Β).</p>
<p style="text-align: justify;">Έστω $p$ κινήσεις με οριζόντια μετατόπιση $\pm3$ και $q$ κινήσεις με οριζόντια μετατόπιση $\pm4$. Οι συνολικές μετατοπίσεις είναι $$\begin{aligned}3A+4B&amp;=1,\\ 4C+3D&amp;=0,\end{aligned}$$ όπου οι $A,C$ είναι αθροίσματα $p$ όρων $\pm1$ και οι $B,D$ αθροίσματα $q$ όρων $\pm1$.</p>
<p style="text-align: justify;">Από την πρώτη σχέση ο $A$ είναι περιττός, άρα ο $p$ είναι περιττός και το ίδιο ισχύει για τον $C$. Επομένως $C\neq0$. Από τη δεύτερη σχέση ο $C$ είναι πολλαπλάσιο του $3$ και ο $D$ πολλαπλάσιο του $4$. Άρα $p\ge|C|\ge3$ και $q\ge|D|\ge4$, δηλαδή $p+q\ge7$.</p>
<p style="text-align: justify;">Με $7$ κινήσεις γίνεται: τρεις φορές $(3,4)$, τρεις φορές $(-4,-3)$ και μία φορά $(4,-3)$. Πράγματι, $9-12+4=1$ και $12-9-3=0$.</p>
</details>
</article>
```
Evidence: python (un3B_calc.py, all reachable points): (1,0) not reachable with 1–6 moves, reachable with 7. Example checked: 3(3,4)+3(−4,−3)+(4,−3) = (1,0).


## 36 — crisps
OLD:
```
Στο δρόμο
```
NEW:
```
Στον δρόμο
```
Evidence: Spelling (final ν before δ).

OLD:
```
Κατά την διάρκεια
```
NEW:
```
Κατά τη διάρκεια
```
Evidence: Spelling (final ν).

OLD:
```
και έδωσε 140 δραχμές.
```
NEW:
```
και έδωσε 140 δραχμές, όσο ήταν το μερίδιό του.
```
Evidence: Precision: the reasoning needs that he paid exactly his share.

OLD:
```
alt="Οι καλοί λογαριασμοί κάνουν τους καλούς φίλους"
```
NEW:
```
alt="Σχέδιο μιας μοβ σακούλας με πατατάκια και την επιγραφή CHIPS"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
<br />
<div style="text-align: left;">
<span style="background-color: #38761d; color: #ffe599; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 18px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;&nbsp;www.eisatopon.blogspot.com &nbsp; &nbsp;&nbsp;</span></div>
```
NEW:
```

```
Evidence: Leftover footer «Διασκεδαστικά Μαθηματικά www.eisatopon.blogspot.com» (old address of the blog).

OLD:
```
</article>
```
NEW:
```
<div style="clear: both;">
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ο Νίκος πρέπει να πάρει $160$ δραχμές.</p>
<p style="text-align: justify;">Και οι τρεις έφαγαν το ίδιο, άρα το μερίδιο του καθενός είναι $140$ δραχμές και όλες οι σακούλες κόστισαν $3\cdot140=420$ δραχμές. Κάθε σακούλα κόστισε $420:7=60$ δραχμές.</p>
<p style="text-align: justify;">Ο Νίκος πλήρωσε $5\cdot60=300$ δραχμές, δηλαδή $160$ παραπάνω από το μερίδιό του. Ο Γιάννης πλήρωσε $2\cdot60=120$, άρα χρωστά και αυτός $20$. Ο Νίκος παίρνει λοιπόν $140$ δραχμές από τον Γιώργο και $20$ από τον Γιάννη.</p>
</details>
</div>
</article>
```
Evidence: python (un3B_calc.py): bag 60, Νίκος (5 − 7/3)·60 = 160, Γιάννης (2 − 7/3)·60 = −20.


## 37 — LIFE photographs, orbits
OLD:
```
alt="Οι επιστήμονες της NASA κάνουν τους υπολογισμούς τους (1957)"
```
NEW:
```
alt="Έξι άνδρες, οι περισσότεροι σε σκάλες, γράφουν εξισώσεις και σχήματα σε έναν τεράστιο πίνακα"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
alt="Οι επιστήμονες της NASA κάνουν τους υπολογισμούς τους (1957) - Εικόνα 2"
```
NEW:
```
alt="Οι ίδιοι άνδρες με σακάκια γράφουν στον πίνακα, στραμμένοι προς αυτόν"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
alt="Οι επιστήμονες της NASA κάνουν τους υπολογισμούς τους (1957) - Εικόνα 3"
```
NEW:
```
alt="Οι έξι άνδρες κάθονται μπροστά στον συμπληρωμένο πίνακα, οι περισσότεροι πάνω σε σκάλες"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Οι φωτογραφίες είναι του J. R. Eyerman για το περιοδικό LIFE, από την εταιρεία Systems Labs στην Καλιφόρνια, το 1957. Συχνά κυκλοφορούν με τη λεζάντα «Επιστήμονες της NASA». Η NASA όμως ιδρύθηκε το 1958 και άρχισε να λειτουργεί την 1η Οκτωβρίου εκείνης της χρονιάς.</p>
<p style="text-align: justify;">Οι έξι επιστήμονες γράφουν εξισώσεις για την τροχιά ενός δορυφόρου. Επάνω αριστερά φαίνεται η έλλειψη με μεγάλο ημιάξονα $a$ και εκκεντρότητα $e$. Στον πίνακα διακρίνονται, μεταξύ άλλων:</p>
<ul>
<li>η απόσταση από την εστία, $r=\dfrac{p}{1+e\cos v}$, με $p=a(1-e^2)$,</li>
<li>η εξίσωση του Κέπλερ, $M=E-e\sin E$, που συνδέει τον χρόνο με τη θέση,</li>
<li>η σχέση για την ταχύτητα, $\dot s^2=\mu\left(\dfrac2r-\dfrac1a\right)$.</li>
</ul>
<p style="text-align: justify;">Σε κυκλική τροχιά είναι $e=0$ και $r=a$. Τότε η τελευταία σχέση δίνει $\dot s^2=\dfrac{\mu}{r}$: όσο πιο ψηλά βρίσκεται ο δορυφόρος, τόσο πιο αργά κινείται.</p>
</article>
```
Evidence: https://rarehistoricalphotos.com/nasa-scientists-board-calculations-1957/ : «Six unidentified scientists uses ladders and a large chalkboard to work out equations for satellite orbits at Systems Labs, California, 1957», «Photographer: J. R. Eyerman / LIFE magazine». Wikipedia «NASA» (raw): «established on July 29, 1958 … began operations on October 1, 1958»; nasa.gov/history: «Since its founding in 1958». The formulas were read in the first photograph; sympy: μ(2/r − 1/a) − μ(1+2e cos v+e²)/p = 0, the two forms on the board agree.


## 38 — mate in two
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Kc6, Qh2, Bc4, Bg1. Μαύρα: Ka8, Rh1, πιόνι g2"
```
Evidence: Position read from the picture.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;"><b>Λευκά:</b> Kc6, Qh2, Bc4, Bg1. <b>Μαύρα:</b> Ka8, Rh1 και πιόνι στο g2.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι $1.$ Bd5. Ο αξιωματικός μπαίνει στη διαγώνιο του μαύρου βασιλιά, πίσω από τον λευκό βασιλιά. Τα μαύρα έχουν μόνο δύο νόμιμες κινήσεις:</p>
<p style="text-align: justify;">• Αν $1\ldots$ Rxh2, τότε $2.$ Kc7#.</p>
<p style="text-align: justify;">• Αν $1\ldots$ Rxg1, τότε $2.$ Kb6#.</p>
<p style="text-align: justify;">Και στις δύο περιπτώσεις ο λευκός βασιλιάς φεύγει από τη διαγώνιο και ο αξιωματικός του d5 δίνει σαχ. Το τετράγωνο φυγής διαφέρει, γιατί κάθε φορά λείπει άλλο λευκό κομμάτι.</p>
<p style="text-align: justify;">Στην απάντηση οι κινήσεις γράφονται με τα λατινικά σύμβολα: K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, # ματ.</p>
</details>
</article>
```
Evidence: python-chess (un3B_chess.py), full search from the position in the picture (valid position, no mate in one): only key Bd5; replies {Rxh2: Kc7#, Rxg1: Kb6#}.


## 39 — mate in two
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Kb1, Qf1, Rd4, πιόνια a5, b4, c2, g4. Μαύρα: Ka4, πιόνια a6, d5"
```
Evidence: Position read from the picture.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;"><b>Λευκά:</b> Kb1, Qf1, Rd4 και πιόνια στα a5, b4, c2, g4. <b>Μαύρα:</b> Ka4 και πιόνια στα a6, d5.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι $1.$ Qf8. Τα μαύρα έχουν μόνο δύο νόμιμες κινήσεις, και τις δύο με τον βασιλιά:</p>
<p style="text-align: justify;">• Αν $1\ldots$ Kb5, τότε $2.$ Qe8#.</p>
<p style="text-align: justify;">• Αν $1\ldots$ Ka3, τότε $2.$ b5#: το πιόνι προχωρεί και ανοίγει η διαγώνιος f8–a3.</p>
<p style="text-align: justify;">Στην απάντηση οι κινήσεις γράφονται με τα λατινικά σύμβολα: K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, # ματ.</p>
</details>
</article>
```
Evidence: python-chess (un3B_chess.py), full search from the position in the picture (valid position, no mate in one): only key Qf8; replies {Kb5: Qe8#, Ka3: b5#}.


## 40 — mate in two
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ka8, Qg3, Rd4. Μαύρα: Kc8, Rd8, πιόνια c7, d7"
```
Evidence: Position read from the picture.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;"><b>Λευκά:</b> Ka8, Qg3, Rd4. <b>Μαύρα:</b> Kc8, Rd8 και πιόνια στα c7, d7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι $1.$ Qd6, με θυσία της βασίλισσας.</p>
<p style="text-align: justify;">• Αν $1\ldots$ cxd6, τότε $2.$ Rc4#.</p>
<p style="text-align: justify;">• Αν $1\ldots$ c6 ή $1\ldots$ c5, τότε $2.$ Qb8#.</p>
<p style="text-align: justify;">• Αν ο μαύρος πύργος φύγει προς τα δεξιά, τότε $2.$ Qxd7#.</p>
<p style="text-align: justify;">Στην απάντηση οι κινήσεις γράφονται με τα λατινικά σύμβολα: K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, # ματ.</p>
</details>
</article>
```
Evidence: python-chess (un3B_chess.py), full search from the position in the picture (valid position, no mate in one): only key Qd6; replies {cxd6: Rc4#, c6: Qb8#, c5: Qb8#/Qxc5#, Re8/Rf8/Rg8/Rh8: Qxd7#}.


## 41 — limits exercise
OLD:
```
alt="Η άσκηση της ημέρας (12 - 10 - 2016)"
```
NEW:
```
alt="Διακοσμητική εικόνα της στήλης «Η άσκηση της ημέρας»"
```
Evidence: Small decorative picture; the old alt text repeated the old title.

OLD:
```
$a\in \Re$
```
NEW:
```
όπου $a\in \mathbb{R}$
```
Evidence: Notation: \Re is the real-part symbol.

OLD:
```
i. να αποδείξετε
```
NEW:
```
i. Να αποδείξετε
```
Evidence: Capital letter.

OLD:
```
ii. να βρείτε το όριο<br />
<div style="text-align: center;">
$\underset{x\to {{0}
```
NEW:
```
ii. Να βρείτε το όριο<br />
<div style="text-align: center;">
$\underset{x\to {{0}
```
Evidence: Capital letter.

OLD:
```
iii. να βρείτε
```
NEW:
```
iii. Να βρείτε
```
Evidence: Capital letter.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><b>i.</b> Για $x\neq0$ θέτουμε $h(x)=\dfrac{\sqrt{x+1}-1}{x}=\dfrac{1}{\sqrt{x+1}+1}$, οπότε $\lim\limits_{x\to0}h(x)=\dfrac12$. Για $x\gt0$ η ανισότητα δίνει $a\,\dfrac{f(x)}{x}\le h(x)$, άρα στο όριο $a\le\dfrac12$. Για $x\lt0$ η φορά αλλάζει, $a\,\dfrac{f(x)}{x}\ge h(x)$, άρα $a\ge\dfrac12$. Επομένως $a=\dfrac12$.</p>
<p style="text-align: justify;"><b>ii.</b> Κοντά στο $0$ είναι $\dfrac{f(x)}{x}\gt0$, άρα $f(x)\lt0$ για $x\lt0$. Γράφουμε $\dfrac1{f(x)}=\dfrac{x}{f(x)}\cdot\dfrac1x$. Ο πρώτος παράγοντας τείνει στο $1$ και ο δεύτερος στο $-\infty$. Το όριο είναι $-\infty$.</p>
<p style="text-align: justify;"><b>iii.</b> Διαιρούμε αριθμητή και παρονομαστή με $x$. Είναι $\dfrac{\eta\mu 2016x}{x}\to2016$ και $\dfrac{f(2x)}{x}=2\,\dfrac{f(2x)}{2x}\to2$. Το όριο είναι $\dfrac{1+2016}{2-1}=2017$.</p>
</details>
</article>
```
Evidence: sympy with f(x) = x − x²/2: limit iii = 2017 (un3B_calc.py). Such a function exists: f(x) = 2√(x+1) − 2 gives equality for a = 1/2 and f(x)/x → 1.


## 42 — 8÷2(2+2)
OLD:
```
alt="Το Παζλ της Ημέρας 🧠"
```
NEW:
```
alt="Λευκά γράμματα σε σκούρο φόντο: 8 ÷ 2(2 + 2) ="
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
Ποια είναι η σωστή απάντηση;<div
```
NEW:
```
Ποια είναι η σωστή απάντηση στην παράσταση $8\div2(2+2)$;<div
```
Evidence: The expression was only in the picture.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η παράσταση είναι γραμμένη ασαφώς. Με τον σχολικό κανόνα το αποτέλεσμα είναι $16$: πρώτα η παρένθεση, και μετά διαίρεση και πολλαπλασιασμός από αριστερά προς τα δεξιά. $$8\div2\cdot4=4\cdot4=16$$</p>
<p style="text-align: justify;">Όσοι βρίσκουν $1$ διαβάζουν το $2(2+2)$ ως ένα γινόμενο που προηγείται, επειδή λείπει το σύμβολο του πολλαπλασιασμού: $$8\div\big(2\cdot4\big)=8\div8=1$$</p>
<p style="text-align: justify;">Μια επιπλέον παρένθεση λύνει το πρόβλημα. Γράφουμε $(8\div2)(2+2)$ αν εννοούμε $16$ και $8\div\big(2(2+2)\big)$ αν εννοούμε $1$. Η παράσταση συζητήθηκε πολύ στο διαδίκτυο το καλοκαίρι του 2019.</p>
</details>
</article>
```
Evidence: Scientific American, «The Only Way to Win Is Not to Play the Game»: «If you want the answer to be 16, write (8÷2)(2+2). If you want it to be 1, write 8÷(2(2+2))»; «some people … compute the answer left to right or do the multiplication on the right side of the obelus first». Education Week, August 2019 (URL …/2019/08): the viral problem, 16 by left to right, and Strogatz: «No professional mathematician would ever write something so obviously ambiguous».


## 43 — fruit integral
OLD:
```
alt="Ολοκλήρωμα με Φρούτα"
```
NEW:
```
alt="Ολοκλήρωμα με μήλο στη θέση της μεταβλητής, πορτοκάλι κάτω όριο και αχλάδι άνω όριο"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το πορτοκάλι και το αχλάδι είναι θετικές πραγματικές σταθερές και το μήλο είναι η μεταβλητή. Αν τα ονομάσουμε $a$, $b$ και $x$, ζητείται το ολοκλήρωμα</p>
<div>$$\int_a^b\frac{x}{x^5+1}\,dx,\qquad a,b\gt0.$$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $\varphi=\dfrac{1+\sqrt5}{2}$. Ο παρονομαστής παραγοντοποιείται: $$\begin{aligned}x^5+1=(x+1)&amp;\left(x^2-\varphi x+1\right)\\ \cdot&amp;\left(x^2+\tfrac{x}{\varphi}+1\right).\end{aligned}$$</p>
<p style="text-align: justify;">Με ανάλυση σε απλά κλάσματα βρίσκουμε την παράγουσα $$\begin{aligned}F(x)=&amp;-\tfrac15\ln(x+1)\\ &amp;+\tfrac{\varphi}{10}\ln\left(x^2+\tfrac{x}{\varphi}+1\right)\\ &amp;-\tfrac{1}{10\varphi}\ln\left(x^2-\varphi x+1\right)\\ &amp;+\tfrac25\sin\tfrac{2\pi}{5}\,\arctan\frac{x-\varphi/2}{\sin(\pi/5)}\\ &amp;-\tfrac25\sin\tfrac{\pi}{5}\,\arctan\frac{x+1/(2\varphi)}{\sin(2\pi/5)}.\end{aligned}$$</p>
<p style="text-align: justify;">Το ζητούμενο είναι $F(b)-F(a)$. Για παράδειγμα, για $a=1$ και $b=2$ η τιμή είναι περίπου $0{,}21256$.</p>
</details>
</article>
```
Evidence: python (un3B_check.py): the factorisation expands to x⁵+1; the F of the answer against numerical integration for (1,2), (0.3,5), (4,0.5): differences below 10⁻¹⁶; value for (1,2) 0.2125639969829…


## 44 — piecewise integral
OLD:
```
alt="Το ολοκλήρωμα της ημέρας 16/12/2023"
```
NEW:
```
alt="Διακοσμητική εικόνα με το σύμβολο του ολοκληρώματος"
```
Evidence: Small decorative picture; the old alt text repeated the old title.

OLD:
```
199. Αν
```
NEW:
```
Αν
```
Evidence: Leftover number of the series.

OLD:
```
$f(x) =\begin{cases}x+1 &amp; x &lt;0\\x^2 &amp; x \geq 0\end{cases}$
```
NEW:
```
$f(x) =\begin{cases}x+1, &amp; x \lt 0\\x^2, &amp; x \geq 0\end{cases}$
```
Evidence: Bare «<» inside math → \lt; commas.

OLD:
```
τότε</div>
```
NEW:
```
να υπολογιστεί το ολοκλήρωμα</div>
```
Evidence: Greek statement instead of «=?».

OLD:
```
$\int_1^3 f(x-2) dx=?$
```
NEW:
```
$\displaystyle\int_1^3 f(x-2)\, dx.$
```
Evidence: Greek statement instead of «=?».

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε $u=x-2$. Τα όρια $1$ και $3$ γίνονται $-1$ και $1$, οπότε $$\begin{aligned}\int_1^3 f(x-2)\,dx&amp;=\int_{-1}^{0}(u+1)\,du\\ &amp;\quad+\int_0^1u^2\,du\\ &amp;=\frac12+\frac13=\frac56.\end{aligned}$$</p>
</details>
</article>
```
Evidence: python: numerical integral 0.8333333333, 5/6 = 0.8333333333.


## 46 — log integral
OLD:
```
alt="Το ολοκλήρωμα της ημέρας 9/6/2023"
```
NEW:
```
alt="Διακοσμητική εικόνα με το σύμβολο του ολοκληρώματος"
```
Evidence: Small decorative picture; the old alt text repeated the old title.

OLD:
```
42. Nα υπολογιστεί
```
NEW:
```
Να υπολογιστεί
```
Evidence: Leftover number of the series; the N was a Latin letter.

OLD:
```
$\int \dfrac{3logx - 1+2x}{xlogx+x^2 + 2x^4}dx$
```
NEW:
```
$\displaystyle\int \dfrac{3\ln x - 1+2x}{x\ln x+x^2 + 2x^4}\,dx$
```
Evidence: «logx» was set as the product l·o·g·x; natural logarithm, written \ln as in the other posts of the series.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε $u=\ln x+x+2x^3$, οπότε ο παρονομαστής είναι $x\,u$ και $x\,u'=1+x+6x^3$. Ο αριθμητής γράφεται $$\begin{aligned}&amp;3\ln x-1+2x\\ &amp;\quad=3(\ln x+x+2x^3)\\ &amp;\qquad-(1+x+6x^3)\\ &amp;\quad=3u-x\,u'.\end{aligned}$$</p>
<p style="text-align: justify;">Επομένως το κλάσμα είναι $\dfrac3x-\dfrac{u'}{u}$ και το ολοκλήρωμα ισούται με $$3\ln x-\ln\left|\ln x+x+2x^3\right|+c$$ σε κάθε διάστημα του $(0,+\infty)$ όπου $u\neq0$.</p>
</details>
</article>
```
Evidence: python (un3B_calc.py): integral on [1,2] 0.2498968345832444… = difference of the antiderivative; on [0.8,3] 0.37366450771385….


## 49 — relation of p and q
OLD:
```
alt="Το ολοκλήρωμα της ημέρας 4/9/2023"
```
NEW:
```
alt="Διακοσμητική εικόνα με το σύμβολο του ολοκληρώματος"
```
Evidence: Small decorative picture; the old alt text repeated the old title.

OLD:
```
116. Εάν $p$ και $q$ είναι θετικοί αριθμοί και
```
NEW:
```
Η συνάρτηση $f$ είναι συνεχής με $f(x)\gt0$ για κάθε $x$. Εάν $p$ και $q$ είναι θετικοί αριθμοί και
```
Evidence: Leftover number removed. Without a condition on f the answer does not follow: for f(x) = 5π·sin(πx), ∫₀¹ f = 10 and ∫₀^√3 2x f(x²)dx = 10, so p = 1, q = √3 satisfies both equations (un3B_check.py).

OLD:
```
$\int_0^p f(x)dx=10$ και $\int_0^q 2xf(x^2)dx=10$
```
NEW:
```
$\displaystyle\int_0^p f(x)\,dx=10$ &nbsp;και&nbsp; $\displaystyle\int_0^q 2xf(x^2)\,dx=10,$
```
Evidence: Typography of the integrals.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Σωστή είναι η επιλογή γ) $q=\sqrt p$.</p>
<p style="text-align: justify;">Στο δεύτερο ολοκλήρωμα θέτουμε $u=x^2$, $du=2x\,dx$: $$\int_0^q2xf(x^2)\,dx=\int_0^{q^2}f(u)\,du.$$ Άρα $\displaystyle\int_0^{q^2}f(u)\,du=\int_0^pf(u)\,du$. Επειδή $f\gt0$, η $\displaystyle\int_0^tf(u)\,du$ είναι γνησίως αύξουσα ως προς $t$, οπότε $q^2=p$, δηλαδή $q=\sqrt p$.</p>
</details>
</article>
```
Evidence: python (un3B_check.py): f(x) = 5π sin(πx): ∫₀¹ f = 10 and ∫₀^√3 2x f(x²) dx = 10, although √3 ≠ √1, so a condition such as f > 0 is needed.


## TITLE 25: Το παιχνίδι του Ευκλείδη με τους αριθμούς 123 και 45: Ποιος παίκτης κερδίζει;
## TITLE 26: Άρρητοι αριθμοί και το 10ο βιβλίο των Στοιχείων του Ευκλείδη (παρουσίαση, 7 διαφάνειες)
## TITLE 27: Η λέξη «γωνία» από τον Όμηρο ως τον Ευκλείδη: Άρθρο του Κώστα Δόρτσιου (PDF, 17 σελίδες)
## TITLE 28: 9 Ιανουαρίου 1998 και επιταχυνόμενο σύμπαν: Τι ανακοίνωσαν οι δύο ομάδες υπερκαινοφανών;
## TITLE 29: Η ζωή του Évariste Galois σε βίντεο: Οι τρεις απορρίψεις, η φυλακή και η μονομαχία
## TITLE 30: Το μνημείο του Évariste Galois στο Bourg-la-Reine: Γιατί δεν είναι ο τάφος του
## TITLE 31: Λογαριθμική κλίμακα: Διάλεξη του Oliver Johnson στην Οξφόρδη (βίντεο)
## TITLE 34: Η λέξη OHIO διαβάζεται ίδια οριζόντια και κατακόρυφα: Γιατί συμβαίνει;
## TITLE 35: Κινήσεις 3 και 4 μονάδων στο πλέγμα: Πόσες χρειάζονται από το (0,0) στο (1,0);
## TITLE 36: Τρεις φίλοι και επτά σακούλες πατατάκια: Πόσα χρήματα πρέπει να πάρει ο Νίκος;
## TITLE 37: Πίνακας με εξισώσεις για τροχιές δορυφόρων: Τρεις φωτογραφίες του LIFE από το 1957
## TITLE 38: Ματ σε δύο κινήσεις με βασίλισσα και δύο αξιωματικούς: Παίζουν τα λευκά
## TITLE 39: Ματ σε δύο κινήσεις από τον Aladár Erdey: Μαύρος βασιλιάς στο a4
## TITLE 40: Ματ σε δύο κινήσεις με βασίλισσα και πύργο: Μαύρος βασιλιάς στο c8
## TITLE 41: Αν lim f(x)/x = 1 στο 0 και a·f(x) + 1 ≤ √(x+1), αποδείξτε ότι a = 1/2: Άσκηση με όρια
## TITLE 42: Πόσο κάνει 8 ÷ 2(2+2); Γιατί άλλοι βρίσκουν 16 και άλλοι 1
## TITLE 43: Ολοκλήρωμα με φρούτα στη θέση των μεταβλητών: ∫ x/(x⁵ + 1) dx από a έως b
## TITLE 44: Ολοκλήρωμα της f(x − 2) από 1 έως 3 για συνάρτηση με δύο κλάδους (x + 1 και x²)
## TITLE 46: Αόριστο ολοκλήρωμα του κλάσματος (3 ln x − 1 + 2x)/(x ln x + x² + 2x⁴)
## TITLE 49: Αν ∫₀ᵖ f(x)dx = 10 και ∫ 2x·f(x²)dx = 10 από 0 έως q, ποια σχέση συνδέει τα p και q;

## LABELS
- 25: Θεωρία Παιγνίων | Θεωρία Αριθμών | Γρίφοι
- 26: Στοιχεία Ευκλείδη | Άρρητοι αριθμοί | Ευκλείδης
- 27: Κώστας Δόρτσιος | Γεωμετρία | Ευκλείδης
- 28: Αστρονομία | Φυσική | Ιστορικά στοιχεία
- 29: Video | Ιστορία των Μαθηματικών | Άλγεβρα
- 30: Ιστορία των Μαθηματικών | Ιστορικά στοιχεία
- 31: Λογάριθμοι | Video
- 34: Συμμετρία
- 35: Γρίφοι | Συνδυαστική | Θεωρία Αριθμών
- 36: Γρίφοι | Αριθμητική
- 37: Αστρονομία | Φυσική | Ιστορικά στοιχεία
- 38: Σκάκι | Γρίφοι
- 39: Σκάκι | Γρίφοι
- 40: Σκάκι | Γρίφοι
- 41: Συναρτήσεις | Μαθηματικά κατεύθυνσης Γ Λυκείου
- 42: Αριθμητική | Μαθηματικά στην Καθημερινότητα
- 43: Ολοκληρώματα | Ανάλυση
- 44: Ολοκληρώματα | Μαθηματικά κατεύθυνσης Γ Λυκείου
- 46: Ολοκληρώματα | Μαθηματικά κατεύθυνσης Γ Λυκείου
- 49: Ολοκληρώματα | Μαθηματικά κατεύθυνσης Γ Λυκείου

## DESC
- 25: Δύο παίκτες αφαιρούν πολλαπλάσια του μικρότερου αριθμού από τον μεγαλύτερο, ώσπου κάποιος να γράψει το 0. Ποιος έχει στρατηγική νίκης; Με λύση.
- 26: Παρουσίαση επτά διαφανειών της Μαρίας Χάλκου για τα ασύμμετρα μεγέθη στο 10ο βιβλίο του Ευκλείδη: διωνυμική, αποτομή και μέση γραμμή.
- 27: Άρθρο 17 σελίδων για τη λέξη «γωνία»: από τον ομηρικό «αγκώνα» στον Ηρόδοτο, στον Πλάτωνα και στον ορισμό της επίπεδης γωνίας του Ευκλείδη.
- 28: Τι ανακοινώθηκε τον Ιανουάριο του 1998 για τη διαστολή του σύμπαντος και πότε δημοσιεύτηκε η ένδειξη ότι η διαστολή επιταχύνεται.
- 29: Βίντεο στα αγγλικά για τη ζωή του Évariste Galois, που πέθανε στα 20 του μετά από μονομαχία, και για το τι απέδειξε για τις εξισώσεις.
- 30: Φωτογραφία του μνημείου του Évariste Galois στο κοιμητήριο της γενέτειράς του. Ο ίδιος θάφτηκε στο Μονπαρνάς, σε κοινό τάφο.
- 31: Βίντεο της διάλεξης «Logging the World» για τους λογαρίθμους και ένα παράδειγμα: πώς η εκθετική αύξηση γίνεται ευθεία σε λογαριθμική κλίμακα.
- 34: Κινούμενη εικόνα όπου η λέξη OHIO στρέφεται κατά 90° και διαβάζεται πάλι OHIO. Η εξήγηση με τα γράμματα H και I.
- 35: Σε πλέγμα κάθε κίνηση είναι 3 μονάδες στη μία διεύθυνση και 4 στην άλλη. Ποιος είναι ο ελάχιστος αριθμός κινήσεων ως το (1,0); Με απόδειξη.
- 36: Ο ένας αγόρασε πέντε σακούλες πατατάκια, ο άλλος δύο και ο τρίτος πλήρωσε 140 δραχμές. Πώς μοιράζονται σωστά τα έξοδα; Με απάντηση.
- 37: Έξι επιστήμονες γράφουν σε μεγάλο πίνακα τις εξισώσεις της κίνησης ενός δορυφόρου. Τι σημαίνουν οι τύποι που διακρίνονται στις φωτογραφίες.
- 38: Σκακιστικό πρόβλημα: τα λευκά, με βασίλισσα και δύο αξιωματικούς, κάνουν ματ σε δύο κινήσεις. Η θέση γραμμένη και η λύση.
- 39: Σκακιστικό πρόβλημα του Aladár Erdey: τα λευκά παίζουν και κάνουν ματ σε δύο κινήσεις. Η θέση γραμμένη και η λύση.
- 40: Σκακιστικό πρόβλημα με επτά κομμάτια: τα λευκά, με βασίλισσα και πύργο, κάνουν ματ σε δύο κινήσεις. Η θέση γραμμένη και η λύση.
- 41: Από ένα όριο και μια ανισότητα βρίσκεται η παράμετρος a και υπολογίζονται δύο ακόμη όρια της f στο 0. Με λύση.
- 42: Η παράσταση 8 ÷ 2(2+2) που συζητήθηκε πολύ στο διαδίκτυο το 2019: από πού προκύπτουν τα δύο αποτελέσματα και πώς γράφεται χωρίς ασάφεια.
- 43: Σε εικόνα με μήλα, πορτοκάλι και αχλάδι ζητείται το ολοκλήρωμα του x/(x⁵+1) από a έως b. Με ανάλυση σε απλά κλάσματα και τη λύση.
- 44: Δίνεται συνάρτηση με δύο κλάδους και ζητείται το ολοκλήρωμα της f(x − 2) από 1 έως 3. Η λύση γίνεται με αλλαγή μεταβλητής.
- 46: Να υπολογιστεί ένα αόριστο ολοκλήρωμα με λογάριθμο στον αριθμητή και στον παρονομαστή. Το κλάσμα γράφεται ως διαφορά δύο απλούστερων.
- 49: Ερώτηση πολλαπλής επιλογής: δύο ολοκληρώματα με άνω όρια p και q είναι ίσα και ζητείται η σχέση των p και q. Με λύση.

## UNVERIFIED
- 28: the exact day of the AAS press briefing. A search summary of APS News gives 8 January 1998 and says that it is disputed whether acceleration was claimed there; aps.org and newscenter.lbl.gov answer 403, so the text says only «τον Ιανουάριο του 1998».
- 39: the composer «Aladár Erdey» stays as printed in the post; year and first publication were not searched further.

## NOTES
- 28: the picture says that the acceleration was announced on 9 January 1998 by both teams. By the account of A. Riess this is not exact; the text under the picture explains it. The picture can stay.
- 37: NASA is removed from the title, because the photographs are of 1957 and NASA was founded in 1958. The URL still contains «nasa-1957».
- 31: the tweet is replaced by the video of the lecture, to which the tweet itself linked.
- 26: slide 4 attributes the discovery of incommensurables to Pythagoras himself; this is the opinion of the slides and is not repeated in the text.
- No post of this range links to spacemath.gsfc.nasa.gov, so there is no HOLD.
- 41: the title begins with «Αν lim …»; the pictures of #41, #44, #46, #49 are only small decorations.
