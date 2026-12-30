# un10 group B: posts 25–49

## DUP un10#35 4240598079652513400 live 8467280340121522110
KEEP 8467280340121522110, DELETE un10#35 4240598079652513400. The same riddle (everybody in the circle says whether the neighbour on the right is a liar; the fraction of liars follows). The live post has a hint, the answer and labels; #35 has only the statement and a game banner.

## DUP un10#37 1523736030456192011 live 8769709810566754967
KEEP 8769709810566754967, DELETE un10#37 1523736030456192011. The same picture (column times row of five Chinese characters). Its one useful idea (this is a product of linear algebra) goes into the kept post, un10_live_B.md.

## DUP un10#40 7900941890332850674 live 2669140552602267513
KEEP 2669140552602267513, DELETE un10#40 7900941890332850674. The same series 1/(n ln n) and the same one-sentence statement. The explanation and a concrete title for the kept post are in un10_live_B.md.

## DUP un10#43 2786738048623553560 live 3055543856219224893
KEEP 3055543856219224893, DELETE un10#43 2786738048623553560. The same Sam Loyd problem (Plato's cubes, 729 = 27²). The kept post has the original drawing and three approaches, among them Loyd's.

## DUP un10#45 3137258416679331081 live 5481314152521457750
KEEP 5481314152521457750, DELETE un10#45 3137258416679331081. The same story (59 diamonds, 1/2, 1/4, 1/6, 1/20, 1/60). #45 says wrongly that every heir gets exactly the share of the will; the kept post explains that they do not (30/59 instead of 1/2).

The five kept posts outside the batch answer 200 (curl) and are not marked DELETE in the un1–un9 reports. No duplicate for the other posts of the range: searched by words of the statement in all5.json and by title in un_index.txt. #48 and #49 are different problems from 1803159500010064901 and 5148500223060606985; #41 asks another area than 4883886239755539097 (there without the base).


## 25 — κουβάδες για 1–300 λίτρα
OLD:
```
alt="🪣 300 Μέρες – Πόσους Κουβάδες Πραγματικά Χρειάζεσαι;"
```
NEW:
```
alt="Τρεις κόκκινοι κουβάδες κρεμασμένοι στη σειρά σε γάντζους"
```
Evidence: The picture was viewed; the old alt text repeated the title.

OLD:
```
<strong data-end="660" data-start="587">οποιοδήποτε ζεύγος κουβάδων μπορεί να χρησιμοποιηθεί το πολύ μία φορά</strong> για μεταφορά.</div>
```
NEW:
```
<strong data-end="660" data-start="587">οποιοδήποτε ζεύγος κουβάδων μπορεί να χρησιμοποιηθεί το πολύ μία φορά</strong> για μεταφορά μέσα στην ίδια μέρα. Στη λίμνη μπορείς να γεμίζεις ως επάνω ή να αδειάζεις όποιον κουβά θέλεις, όσες φορές θέλεις. Το νερό που φέρνεις μπορεί να είναι μοιρασμένο σε πολλούς κουβάδες.</div>
```
Evidence: The statement did not say what is allowed at the lake; the minimum depends on it. These are the usual rules of pouring puzzles, and the answer is computed for them.

OLD:
```
κάθε μία από τις 300 μέρες</strong>;</div><p></p>
```
NEW:
```
κάθε μία από τις 300 μέρες</strong>;</div><p></p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Αρκούν $4$ κουβάδες, για παράδειγμα με χωρητικότητες $48$, $61$, $106$ και $108$ λίτρα.</p>
<p style="text-align: justify;">Χωρίς μεταγγίσεις θα χρειαζόμασταν $9$ κουβάδες: $1,2,4,\dots,256$. Κάθε ποσότητα θα ήταν άθροισμα μερικών από αυτούς, ενώ οκτώ κουβάδες δίνουν το πολύ $2^8-1=255$ αθροίσματα. Με τις μεταγγίσεις μετράμε και διαφορές, οπότε αρκούν πολύ λιγότεροι.</p>
<p style="text-align: justify;"><strong>Ημέρα 1:</strong> γεμίζουμε τους κουβάδες των $48$ και $61$ λίτρων και τους αδειάζουμε και τους δύο σε εκείνον των $108$. Στον κουβά των $61$ περισσεύει $48+61-108=1$ λίτρο.</p>
<p style="text-align: justify;"><strong>Ημέρα 300:</strong> γεμίζουμε τον $48$ και τον $108$. Αδειάζουμε τον $48$ στον $61$, τον ξαναγεμίζουμε και τον αδειάζουμε στον $106$. Τον γεμίζουμε πάλι. Συμπληρώνουμε τον $106$ από τον $108$, όπου μένουν $50$ λίτρα, αδειάζουμε εκεί τον $48$ και τον γεμίζουμε μία τελευταία φορά. Έχουμε $$48+48+106+98=300.$$</p>
<p style="text-align: justify;">Με υπολογιστή ελέγξαμε ότι οι τέσσερις αυτοί κουβάδες δίνουν όλες τις ποσότητες από $1$ έως $300$. Με τρεις κουβάδες υπάρχουν μόνο τρία ζεύγη, δηλαδή το πολύ τρεις μεταγγίσεις: σε δοκιμή $12\,000$ τυχαίων τριάδων βγήκαν το πολύ $39$ διαφορετικές ποσότητες, πολύ λιγότερες από $300$.</p>
</details>
```
Evidence: un10B_v.py: breadth-first search over fill/empty/pour (each pair at most once) for (48,61,106,108): every total 1…300 found and each recipe replayed by a separate simulator, «missing []»; also (32,86,88,95). Three buckets: 12 000 random triples, at most 40 totals including 0. The part for three buckets is a computer test, not a proof, and the text says so. No source of the riddle was found (WebSearch).

## 26 — 70% του 2024
OLD:
```
Απομένουν $110$ ημέρες.
```
NEW:
```
Στις 12 Σεπτεμβρίου 2024 είχε περάσει περίπου το $70\%$ του έτους και απέμεναν $110$ ημέρες.
```
Evidence: python datetime: 12/9/2024 is day 256 of 366, 110 days remain, 256/366 = 69.945…%.

OLD:
```
alt="Διανύσαμε το 70% του 2024"
```
NEW:
```
alt="Μπάρα προόδου με τίτλο «2024 Progress Bar», γεμάτη κατά 70% περίπου"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<p style="text-align: justify;">Ο υπολογισμός: το 2024 ήταν δίσεκτο, άρα είχε $366$ ημέρες. Οι οκτώ πρώτοι μήνες είχαν $$\begin{aligned}&amp;31+29+31+30\\ &amp;\quad+31+30+31+31=244\end{aligned}$$ ημέρες, οπότε η 12η Σεπτεμβρίου ήταν η $244+12=256$η ημέρα του έτους. Επομένως $$\frac{256}{366}\approx 0{,}6995$$ και απέμεναν $366-256=110$ ημέρες.</p>
<p style="text-align: justify;">Σε έτος με $365$ ημέρες, η 256η ημέρα είναι η 13η Σεπτεμβρίου.</p>
</article>
```
Evidence: python: sum of the first eight months of 2024 = 244; 244+12 = 256; 256/366 = 0.69945; in 2025 day 256 is 13 September.

## 27 — διαστημικό ταξίδι
OLD:
```
alt="Το Μυστήριο του Κοσμικού Ταξιδιού"
```
NEW:
```
alt="Καπετάνιος διαστημοπλοίου σε πίνακα ελέγχου μιλά σε μαθητές που κρατούν σημειώσεις"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
$$3,141592653 = x + \dfrac{\sqrt{y}}{10} + \dfrac{\sqrt{x}}{10^4} - \dfrac{\sqrt{z-1}}{10^7}.$$
```
NEW:
```
$$\begin{aligned}3{,}141592653\approx{}&amp; x+\dfrac{\sqrt{y}}{10}+\dfrac{\sqrt{x}}{10^4}\\ &amp;-\dfrac{\sqrt{z-1}}{10^7}.\end{aligned}$$
```
Evidence: The relation is an approximation (the next sentence says so). mpmath: for x=3, y=2, z=365 the right side is 3.14159265343966…, not exactly 3.141592653. Split over two lines for the phone.

OLD:
```
και πόσες ολόκληρες ημέρες θα διαρκέσει το ταξίδι;</div>
```
NEW:
```
και πόσες ολόκληρες ημέρες θα διαρκέσει το ταξίδι;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Τρεις γυναίκες, δύο άνδρες και $365$ ημέρες.</p>
<p style="text-align: justify;">Οι δύο τελευταίοι όροι είναι πολύ μικροί, άρα δοκιμάζουμε $x=3$. Τότε $\dfrac{\sqrt y}{10}\approx 0{,}1416$, δηλαδή $y\approx 2{,}005$, οπότε $y=2$.</p>
<p style="text-align: justify;">Υπολογίζουμε $$3+\dfrac{\sqrt2}{10}+\dfrac{\sqrt3}{10^4}\approx 3{,}1415945613.$$ Η διαφορά από το $3{,}141592653$ είναι περίπου $1{,}9083\cdot 10^{-6}$. Άρα $\sqrt{z-1}\approx 19{,}083$ και $z-1\approx 364{,}2$, δηλαδή $z=365$.</p>
<p style="text-align: justify;">Με $x\lt 3$ ή με $y\gt 2$ προκύπτουν ταξίδια με πάνω από $396\,000$ ημέρες.</p>
</details>
```
Evidence: mpmath (un10B_calc.py): 3+√2/10+√3/10⁴ = 3.1415945613…; z−1 = 364.1678; z=365 gives 3.1415926534397, z=364 3.1415926560622, z=366 3.1415926508207. Least z−1 for x=0: 396414.8 (y=987), x=1: 87586306.9 (y=459), x=2: 961671318.2 (y=131).

## 28 — πίνακας πολλαπλασιασμού
OLD:
```
alt="Παζλ πολλαπλασιασμού πίνακα"
```
NEW:
```
alt="Πίνακας πολλαπλασιασμού 5 επί 5 με κενές την πρώτη γραμμή και την πρώτη στήλη, μερικά γινόμενα και τα γράμματα A, B, C, D, E"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
</a></div>Όλοι οι αριθμοί στον πίνακα
```
NEW:
```
</a></div><p style="text-align: justify;">Οι πέντε γραμμές του πίνακα είναι οι εξής (η παύλα σημαίνει κενό κελί):</p>$$\begin{array}{ccccc}A&amp;10&amp;-&amp;20&amp;-\\ 15&amp;B&amp;40&amp;-&amp;-\\ 18&amp;-&amp;C&amp;60&amp;-\\ -&amp;20&amp;-&amp;D&amp;24\\ -&amp;-&amp;56&amp;-&amp;E\end{array}$$Όλοι οι αριθμοί στον πίνακα
```
Evidence: The grid was read from the picture.

OLD:
```
<div style="text-align: center;">$A+B+C+D+E$?</div>
```
NEW:
```
<div style="text-align: center;">$A+B+C+D+E$;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Το άθροισμα είναι $161$.</p>
<p style="text-align: justify;">Ο αριθμός της πρώτης στήλης διαιρεί το $15$ και το $18$, άρα είναι $1$ ή $3$. Ο αριθμός της δεύτερης γραμμής διαιρεί το $15$ και το $40$, άρα είναι $1$ ή $5$. Το γινόμενό τους είναι $15$, οπότε είναι $3$ και $5$.</p>
<p style="text-align: justify;">Τώρα βρίσκονται όλοι με τη σειρά: οι στήλες είναι $3,5,8,10,6$ και οι γραμμές $2,5,6,4,7$.</p>
<p style="text-align: justify;">Επομένως $A=6$, $B=25$, $C=48$, $D=40$, $E=42$ και $$6+25+48+40+42=161.$$</p>
</details>
```
Evidence: Exhaustive search (un10B_calc.py): one solution, rows (2,5,6,4,7), columns (3,5,8,10,6), (A,…,E) = (6,25,48,40,42), sum 161.

## 29 — Lights Out
OLD:
```
<title>Lights Out: Η Μαθηματική Λογική πίσω από το Παζλ των Φώτων</title>
<meta content="Μάθε πώς λύνεται το Lights Out με άλγεβρα mod 2! Η τάξη πατημάτων δεν μετρά, κάθε κουμπί το πολύ μία φορά. Εκπαίδευση με παραδείγματα." name="description"></meta>
```
NEW:
```

```
Evidence: Page <title>/<meta> inside the body: residue.

OLD:
```
<h1><div class="separator"
```
NEW:
```
<div class="separator"
```
Evidence: A picture is not a heading.

OLD:
```
</a></div></h1>
```
NEW:
```
</a></div>
```
Evidence: Same.

OLD:
```
alt="Educational illustration of the Lights Out puzzle showing a 5×5 grid of glowing lights and algebraic formulas representing the logic behind it."
```
NEW:
```
alt="Πλέγμα 5 × 5 με φώτα, άλλα αναμμένα και άλλα σβηστά, σε σκούρο φόντο με ψηφία 0 και 1"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
των τεσσάρων ορθογώνιων γειτόνων του
```
NEW:
```
των γειτόνων του πάνω, κάτω, αριστερά και δεξιά (όσοι υπάρχουν)
```
Evidence: Lights on the border have two or three neighbours, not four.

OLD:
```
Αν όχι, τότε ό,τι και να κάνουμε, θα μείνουν αναμμένα φώτα!
```
NEW:
```
Αν όχι, τότε ό,τι και να κάνουμε, θα μείνουν αναμμένα φώτα! Στο πλέγμα 3×3 ο πίνακας \(A\) αντιστρέφεται, άρα υπάρχει πάντα λύση και είναι μία. Στο 5×5 έχει τάξη 23 και όχι 25, οπότε λύνεται μόνο το 1/4 των αρχικών θέσεων και καθεμία από αυτές έχει τέσσερις λύσεις.
```
Evidence: Rank mod 2 computed (un10B_lo.py): 3×3 rank 9 of 9, 5×5 rank 23 of 25; 2^23/2^25 = 1/4, 2² = 4 solutions. Wikipedia «Lights Out (game)»: «Marlow Anderson and Todd Feil used linear algebra to prove that not all configurations are solvable and also to prove that there are exactly four winning scenarios … for any solvable 5×5 problem». The old title said «λύνεται πάντα».

OLD:
```
<li>Για κάθε κελί στην επόμενη γραμμή: αν το φως από πάνω είναι αναμμένο, πάτησέ το.</li>
```
NEW:
```
<li>Πήγαινε στη δεύτερη γραμμή και πάτησε κάθε φως που έχει <strong>αναμμένο φως ακριβώς από πάνω του</strong>. Έτσι σβήνει όλη η πρώτη γραμμή.</li>
```
Evidence: Clearer wording of the same step.

OLD:
```
<li>Συνέχισε προς τα κάτω. Αν στην τελευταία γραμμή όλα σβήσουν, έχεις λύση!</li>
```
NEW:
```
<li>Συνέχισε με τον ίδιο τρόπο ως την τελευταία γραμμή. Αν σβήσει και αυτή, έχεις λύση. Αν όχι, ξεκίνα πάλι με άλλη επιλογή στην πρώτη γραμμή.</li>
```
Evidence: Without the change of the first row the method usually fails; the chase was run for all first rows in un10B_lo.py.

OLD:
```
Αυτός ο αλγόριθμος λειτουργεί γιατί κάθε πάτημα επηρεάζει μόνο το φως από πάνω του
και δεν χρειάζεται να ξαναγυρίσεις πίσω.  
Το “chase” εξασφαλίζει ότι στο τέλος έχεις ελέγξει όλο το πλέγμα.
```
NEW:
```
Ο αλγόριθμος λειτουργεί γιατί, όταν έχουμε αποφασίσει τα πατήματα μιας γραμμής και των προηγούμενων, κάθε φως της αλλάζει πια μόνο από το φως που βρίσκεται ακριβώς από κάτω του.
Άρα η πρώτη γραμμή καθορίζει όλες τις επόμενες. Στο 5×5 αρκεί να δοκιμάσουμε το πολύ \(2^5=32\) επιλογές για την πρώτη γραμμή, αντί για \(2^{25}\) συνδυασμούς.
```
Evidence: The old sentence «κάθε πάτημα επηρεάζει μόνο το φως από πάνω του» contradicts the rule of the game (a press changes the light itself and all its neighbours). 2^5 = 32.

OLD:
```
(προσεταιριστική ιδιότητα mod 2)
```
NEW:
```
(αντιμεταθετική ιδιότητα της πρόσθεσης mod 2)
```
Evidence: Changing the order is commutativity, not associativity.

OLD:
```
για να σβήσουν όλα τα φώτα.</p>
```
NEW:
```
για να σβήσουν όλα τα φώτα.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Αν στην αρχή είναι όλα τα φώτα αναμμένα, το 3×3 σβήνει με 5 πατήματα (οι τέσσερις γωνίες και το κέντρο) και το 5×5 με 15 πατήματα τουλάχιστον.</p>
</details>
```
Evidence: un10B_lo.py, all first rows tried: all lit 3×3: 1 solution, 5 presses; all lit 5×5: 4 solutions, minimum 15 presses. Corners+centre checked in un10B_chk.py.

OLD:
```
<script>
  window.MathJax = { tex: {inlineMath: [['\\(','\\)'], ['$', '$']]} };
</script>
```
NEW:
```

```
Evidence: Second MathJax loader inside the post; the theme already loads MathJax.

OLD:
```
<script async="" src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
```
NEW:
```

```
Evidence: Same.

## 30 — κήπος με κερασιές
OLD:
```
<img alt="Λύση του παζλ με τον κήπο χωρισμένο σε τέσσερα ίσα όμοια τμήματα σχήματος L, καθένα με μία κερασιά" src="URL_ΤΗΣ_ΛΥΣΗΣ" style="background: rgb(255, 255, 255); border-radius: 14px; display: block; height: auto; margin: 0px auto 22px; max-width: 760px; width: 100%;" />
```
NEW:
```
<svg viewBox="0 0 420 420" role="img" aria-label="Ο κήπος χωρισμένος σε τέσσερα ίσα τμήματα σχήματος L, με μία κερασιά στο καθένα" style="display: block; margin: 0 auto 22px; max-width: 420px; width: 100%; height: auto;">
<g stroke="#29334a" stroke-width="4" stroke-linejoin="round">
<rect x="10" y="10" width="200" height="200" fill="#e9dcc3"></rect>
<path d="M210 10H410V210H310V110H210Z" fill="#cfe8a9"></path>
<path d="M210 110H310V310H110V210H210Z" fill="#ffe2a8"></path>
<path d="M310 210H410V410H210V310H310Z" fill="#bfe3dd"></path>
<path d="M10 210H110V310H210V410H10Z" fill="#dccdf3"></path>
</g>
<g fill="#d24d79">
<circle cx="340" cy="155" r="14"></circle>
<circle cx="345" cy="252" r="14"></circle>
<circle cx="247" cy="266" r="14"></circle>
<circle cx="145" cy="345" r="14"></circle>
</g>
<text x="110" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="24" fill="#29334a">Σπίτι</text>
</svg>
```
Evidence: The src was the placeholder «URL_ΤΗΣ_ΛΥΣΗΣ» (broken picture). Exact drawing instead; un10B_chk.py: the four polygons have area 3 units each (30000 = 3·100²), they cover the garden (120000), and each contains exactly one of the four trees placed as in the first picture.

OLD:
```
Ένας φιλάνθρωπος έχτισε ένα σπίτι σε μια γωνία ενός τετράγωνου οικοπέδου και το νοίκιασε σε τέσσερα άτομα.
```
NEW:
```
Ένας φιλάνθρωπος έχτισε ένα σπίτι σε μια γωνία ενός τετράγωνου οικοπέδου και το νοίκιασε σε τέσσερα άτομα. Το σπίτι πιάνει ένα τετράγωνο με πλευρά τη μισή πλευρά του οικοπέδου.
```
Evidence: The size of the house is needed for the solution and stood only in the hint.

OLD:
```
Στον κήπο υπήρχαν τέσσερις κερασιές.
```
NEW:
```
Στον κήπο υπήρχαν τέσσερις κερασιές, στις θέσεις που δείχνει η εικόνα.
```
Evidence: The positions of the trees are given only by the picture.

## 31 — οικόπεδο 7, 2,7, 2,7, 1,6
OLD:
```
alt="Αεροφωτογραφική απεικόνιση ενός τετράπλευρου οικοπέδου σε αγροτικό τοπίο, με σημειωμένα μήκη πλευρών 7, 2,7, 2,7 και 1,6 χιλιομέτρων."
```
NEW:
```
alt="Πράσινο τετράπλευρο σχεδιασμένο πάνω σε άσφαλτο, με μήκη πλευρών 7, 2,7, 2,7 και 1,6"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
Ο Γιώργος διαθέτει ένα οικόπεδο σε σχήμα τετραπλεύρου,
```
NEW:
```
Ο Γιώργος λέει ότι διαθέτει ένα οικόπεδο σε σχήμα τετραπλεύρου,
```
Evidence: The puzzle is a trick: 2.7+2.7+1.6 = 7, no real quadrilateral has these sides. The statement must not assert that the plot exists.

OLD:
```
<figure style="margin: 25px auto; text-align: center;">
```
NEW:
```

```
Evidence: Empty figure (caption without a picture).

OLD:
```
<figcaption style="color: #607d8b; font-size: 14px; margin-top: 10px;">
      Το οικόπεδο του Γιώργου με τις τέσσερις γνωστές πλευρές.
    </figcaption>
  </figure>
```
NEW:
```

```
Evidence: Same.

OLD:
```
πριν επιχειρήσετε να κάνετε υπολογισμούς.</p>
```
NEW:
```
πριν επιχειρήσετε να κάνετε υπολογισμούς.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Το εμβαδόν είναι $0$: τέτοιο οικόπεδο δεν υπάρχει.</p>
<p style="text-align: justify;">Οι τρεις μικρότερες πλευρές έχουν άθροισμα $$2{,}7+2{,}7+1{,}6=7\text{ km},$$ όσο ακριβώς και η μεγαλύτερη. Σε κάθε πραγματικό τετράπλευρο η μεγαλύτερη πλευρά είναι μικρότερη από το άθροισμα των άλλων τριών. Εδώ ισχύει ισότητα, άρα οι τέσσερις κορυφές βρίσκονται στην ίδια ευθεία και το σχήμα της εικόνας δεν μπορεί να κατασκευαστεί με αυτά τα μήκη.</p>
</details>
```
Evidence: python: 2.7+2.7+1.6 = 7.0; polygon inequality gives equality, so the figure is degenerate.

## 32 — τέσσερις πόλεις
OLD:
```
Γνωρίζουμε τις αποστάσεις των πόλεων:
```
NEW:
```
Το Παρίσι, η Λυών, η Μασσαλία και η Νάντη είναι, με αυτή τη σειρά, οι κορυφές ενός τετραπλεύρου. Γνωρίζουμε το μήκος τεσσάρων διαδρομών, που η καθεμία ακολουθεί τρεις πλευρές του:
```
Evidence: Order read from the picture; makes clear that each number is a route over three sides.

OLD:
```
alt="Τέσσερις πόλεις"
```
NEW:
```
alt="Τετράπλευρο με κορυφές το Παρίσι, τη Λυών, τη Μασσαλία και τη Νάντη"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
Να βρεθεί η περίμετρος του τετραπλεύρου.</div>
```
NEW:
```
Να βρεθεί η περίμετρος του τετραπλεύρου.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η περίμετρος είναι $2064$ χλμ.</p>
<p style="text-align: justify;">Κάθε διαδρομή αφήνει έξω μία πλευρά, κάθε φορά άλλη. Άρα στο άθροισμα των τεσσάρων διαδρομών κάθε πλευρά μετριέται τρεις φορές: $$\begin{aligned}3\Pi&amp;=1680+1683+1750+1079\\ &amp;=6192,\end{aligned}$$ οπότε $\Pi=2064$ χλμ.</p>
<p style="text-align: justify;">Οι πλευρές είναι: Παρίσι–Λυών $381$, Λυών–Μασσαλία $314$, Μασσαλία–Νάντη $985$ και Νάντη–Παρίσι $384$ χλμ.</p>
</details>
```
Evidence: python: (1680+1683+1750+1079)/3 = 2064.0; missing sides 384 (Nantes–Paris), 381 (Paris–Lyon), 314 (Lyon–Marseille), 985 (Marseille–Nantes); 384+381+314 = 1079 as given.

## 33 — τέσσερις προτάσεις
OLD:
```
alt="Καθαρή επαγγελματική εικονογράφηση 16:9 σε vintage ακαδημαϊκό στυλ δεκαετίας 1960, κρεμ φόντο με ελαφριά υφή χαρτιού, τέσσερις κομψές ορθογώνιες κάρτες σε διάταξη 2x2 σε χρώματα βαθύ navy, σιωπηλό πορτοκαλί και teal, κάθε κάρτα περιέχει ένα μεγάλο έντονο θαυμαστικό ! στο κέντρο και διακριτικά εικονίδια true/false στο κάτω μέρος, πάνω στο κέντρο δεσπόζει μεγάλο μυστηριώδες σύμβολο μεταβλητής Χ σε navy με λεπτές γεωμετρικές γραμμές και κύκλους γύρω του, μέτρια φωτεινότητα, χωρίς κείμενο, χωρίς ανθρώπους, χωρίς αριθμητική λύση."
```
NEW:
```
alt="Τέσσερις κάρτες με θαυμαστικό σε διάταξη 2 × 2 και από πάνω το γράμμα Χ"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
<p style="font-size: 14px; margin-top: 24px;">
<strong>Πηγή:</strong> <em>Eureka</em>, Mathematical Society, University of Cambridge, October 1962.
</p>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Είναι \(x=3\): αληθείς είναι οι (α), (γ), (δ) και ψευδής η (β).</p>
<p style="text-align: justify;">Αν η (γ) ήταν ψευδής, θα ήταν και οι τέσσερις αληθείς, άρα και η ίδια. Αυτό είναι αντίφαση, οπότε η (γ) είναι αληθής.</p>
<p style="text-align: justify;">Έστω ότι η (α) είναι ψευδής. Τότε το πολύ μία από τις άλλες τρεις είναι αληθής, δηλαδή μόνο η (γ). Οι (α) και (δ) θα ήταν ψευδείς, άρα η (β) θα ήταν αληθής. Και αυτό είναι αντίφαση, οπότε η (α) είναι αληθής.</p>
<p style="text-align: justify;">Αφού οι (α) και (γ) είναι αληθείς, η (β) δεν μπορεί να ισχύει. Για να ισχύει η (α) χρειάζονται δύο αληθείς ανάμεσα στις (β), (γ), (δ), άρα και η (δ) είναι αληθής. Οι αληθείς είναι τρεις.</p>
</details>

<p style="font-size: 14px; margin-top: 24px;">
<strong>Πηγή:</strong> <em>Eureka</em>, Mathematical Society, University of Cambridge, October 1962.
</p>
```
Evidence: Truth table for every x = 0…4 (un10B_calc.py): the only consistent assignment is x = 3 with (α,β,γ,δ) = (1,0,1,1).

## 34 — 600 κάτοικοι σε κύκλο
OLD:
```
Οι $600$ κάτοικοι του νησιού των ειλικρινών (ιπποτών)&nbsp; και των ψευτών στάθηκαν σε ένα μεγάλο κύκλο.
```
NEW:
```
Σε ένα νησί ζουν ιππότες, που λένε πάντα την αλήθεια, και ψεύτες, που λένε πάντα ψέματα. Οι $600$ κάτοικοί του στάθηκαν σε έναν μεγάλο κύκλο.
```
Evidence: Rules of the puzzle made explicit; language.

OLD:
```
Ο ταξιδιώτης ρώτησε τον καθένα από αυτούς
```
NEW:
```
Ένας ταξιδιώτης ρώτησε τον καθένα από αυτούς
```
Evidence: Language.

OLD:
```
ο ταξιδιώτης μπόρεσε να υπολογίσει πόσοι ήταν ακριβώς στον κύκλο οι ιππότες.
```
NEW:
```
ο ταξιδιώτης μπόρεσε να υπολογίσει με βεβαιότητα πόσοι ήταν οι ιππότες στον κύκλο.
```
Evidence: Word order.

OLD:
```
alt="Ιππότες και ψεύτες"
```
NEW:
```
alt="Άνθρωποι με γκρίζα, μπλε και κόκκινα ρούχα όρθιοι σε έναν μεγάλο κύκλο"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
<div style="text-align: justify;">Πόσοι ήταν;</div>
```
NEW:
```
<div style="text-align: justify;">Πόσοι ήταν;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι ιππότες ήταν $300$.</p>
<p style="text-align: justify;">Εξετάζουμε κάθε κάτοικο μαζί με τους δύο γείτονές του. Με έλεγχο των περιπτώσεων βρίσκουμε ότι απαντά «ναι» ακριβώς όταν στην τριάδα υπάρχει περιττό πλήθος ψευτών.</p>
<p style="text-align: justify;">Αριθμούμε τις θέσεις με τη σειρά και τις χωρίζουμε σε τρεις ομάδες των $200$: θέσεις $1,4,7,\dots$, θέσεις $2,5,8,\dots$ και θέσεις $3,6,9,\dots$ Έστω ότι έχουν $a$, $b$ και $c$ ιππότες. Αν αλλάξουμε τον τύπο όλων σε δύο από τις ομάδες, σε κάθε τριάδα γειτονικών θέσεων αλλάζουν ακριβώς δύο άτομα, άρα οι απαντήσεις μένουν ίδιες.</p>
<p style="text-align: justify;">Αφού το πλήθος προκύπτει με βεβαιότητα, πρέπει να ισχύει $$a+b+c=(200-a)+(200-b)+c,$$ δηλαδή $a+b=200$. Όμοια $b+c=200$ και $a+c=200$. Άρα $a=b=c=100$ και οι ιππότες είναι $300$.</p>
</details>
```
Evidence: Brute force on circles of 6, 9, 12 people (un10B_calc.py): the number of knights is determined by the answers only when it is n/2 (3 of 6, 6 of 12; never for 9). The parity rule was checked for all 8 triples in un10B_chk.py. For n = 600: 300.

## 36 — Math Chaser PRO
OLD:
```
<html lang="el">
<head>
<meta charset="UTF-8"></meta>
<meta content="width=device-width, initial-scale=1.0" name="viewport"></meta>
<title>Math Chaser PRO: Το Ελληνικό Παιχνίδι Μαθηματικών που Έγινε Viral - Review & Gameplay</title>
<style>
body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  line-height: 1.8;
  color: #333;
  background: #f5f5f5;
  margin: 0;
  padding: 0;
}

.article-container {
  max-width: 900px;
  margin: 2rem auto;
  background: white;
  padding: 3rem;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.article-header {
  text-align: center;
  margin-bottom: 3rem;
}

h1 {
  font-size: 2.5rem;
  color: #1a1a1a;
  margin-bottom: 1rem;
  line-height: 1.3;
}

.meta-info {
  color: #666;
  font-size: 0.95rem;
  margin-bottom: 2rem;
}

/* Featured Image - Logo */
.featured-image {
  width: 100%;
  margin: 2rem 0 3rem;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 5px 20px rgba(0,0,0,0.15);
}

.featured-image img {
  width: 100%;
  height: auto;
  display: block;
}

/* Article Content */
.article-content {
  font-size: 1.1rem;
}

.article-content h2 {
  font-size: 1.8rem;
  color: #DC143C;
  margin-top: 2.5rem;
  margin-bottom: 1rem;
  border-left: 4px solid #DC143C;
  padding-left: 1rem;
}

.article-content h3 {
  font-size: 1.4rem;
  color: #333;
  margin-top: 2rem;
  margin-bottom: 1rem;
}

.article-content p {
  margin-bottom: 1.5rem;
}

.article-content ul, .article-content ol {
  margin: 1.5rem 0;
  padding-left: 2rem;
}

.article-content li {
  margin-bottom: 0.8rem;
}

.highlight-box {
  background: #f0f9ff;
  border-left: 4px solid #2563eb;
  padding: 1.5rem;
  margin: 2rem 0;
  border-radius: 5px;
}

.highlight-box.warning {
  background: #fef3c7;
  border-color: #f59e0b;
}

.highlight-box.success {
  background: #dcfce7;
  border-color: #10b981;
}

/* Features Grid */
.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
  margin: 2rem 0;
}

.feature-card {
  background: #f8f9fa;
  padding: 1.5rem;
  border-radius: 8px;
  text-align: center;
  border: 2px solid #e9ecef;
}

.feature-card .icon {
  font-size: 3rem;
  margin-bottom: 0.5rem;
}

.feature-card h4 {
  font-size: 1.1rem;
  margin-bottom: 0.5rem;
  color: #DC143C;
}

/* Levels Table */
.levels-table {
  width: 100%;
  border-collapse: collapse;
  margin: 2rem 0;
}

.levels-table th,
.levels-table td {
  padding: 1rem;
  text-align: left;
  border-bottom: 1px solid #e9ecef;
}

.levels-table th {
  background: #f8f9fa;
  font-weight: 700;
  color: #DC143C;
}

.levels-table tr:hover {
  background: #f8f9fa;
}

.level-badge {
  display: inline-block;
  padding: 0.3rem 0.8rem;
  border-radius: 20px;
  font-weight: 600;
  font-size: 0.9rem;
}

.level-badge.easy { background: #dcfce7; color: #166534; }
.level-badge.medium { background: #dbeafe; color: #1e40af; }
.level-badge.hard { background: #fef3c7; color: #92400e; }
.level-badge.chaser { background: #fee2e2; color: #991b1b; }

/* CTA Button */
.cta-box {
  background: linear-gradient(135deg, #DC143C, #8B0000);
  color: white;
  padding: 3rem;
  text-align: center;
  border-radius: 10px;
  margin: 3rem 0;
}

.cta-box h3 {
  font-size: 2rem;
  margin-bottom: 1rem;
  color: white;
}

.cta-button {
  display: inline-block;
  padding: 1.2rem 3rem;
  background: #FFD700;
  color: #000;
  text-decoration: none;
  font-weight: 900;
  font-size: 1.5rem;
  border-radius: 50px;
  transition: all 0.3s;
  box-shadow: 0 5px 15px rgba(0,0,0,0.3);
}

.cta-button:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 20px rgba(0,0,0,0.4);
}

/* Share Buttons */
.share-buttons {
  margin: 3rem 0;
  text-align: center;
  padding: 2rem;
  background: #f8f9fa;
  border-radius: 10px;
}

.share-buttons h4 {
  margin-bottom: 1rem;
  color: #333;
}

.share-btn {
  display: inline-block;
  padding: 0.8rem 1.5rem;
  margin: 0.5rem;
  border-radius: 5px;
  text-decoration: none;
  color: white;
  font-weight: 600;
  transition: all 0.3s;
}

.share-btn:hover {
  transform: translateY(-2px);
}

.share-btn.facebook { background: #1877f2; }
.share-btn.twitter { background: #1da1f2; }
.share-btn.linkedin { background: #0077b5; }
.share-btn.whatsapp { background: #25d366; }

@media (max-width: 768px) {
  .article-container {
    padding: 1.5rem;
  }
  
  h1 {
    font-size: 1.8rem;
  }
  
  .features-grid {
    grid-template-columns: 1fr;
  }
}
</style>
</head>
<body>

<div class="article-container">
```
NEW:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<p style="text-align: center;"><img alt="Το λογότυπο του Math Chaser PRO σε κόκκινο και μαύρο φόντο" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgKALBTfJao1vrFNsZwU6YCnVzUnigkFPFL2ryv5nso6YMlUTTYyADFjhsi1n3kJl_vk9ihbpPW9Ahu5DwIXa_DQqlqXQizPYY8hz-wzzAyL7T32Q1j9f2uY5aZcoixtNwO31_ISLRrA1q8qE331eux-NhCWQphRh_K-8P5ptz0ZR3vxEXY4SLC_BffY7Y/w640-h433-rw/2026-01-12-heeschs-problem-2.png" style="height: auto; max-width: 100%; width: 600px;" /></p>
<p style="text-align: justify;">Το <a href="https://www.eisatopon.gr/p/math-chaser-eisatoponai-root.html" target="_blank">Math Chaser PRO</a> είναι ένα δωρεάν παιχνίδι νοερών υπολογισμών του eisatopon. Παίζεται στον browser, σε υπολογιστή ή κινητό, στα ελληνικά και στα αγγλικά. Θυμίζει το βρετανικό τηλεπαιχνίδι «The Chase»: απαντάς σε ερωτήσεις με χρόνο και προσπαθείς να ξεφύγεις από τον Chaser.</p>
<h2>Οι κανόνες</h2>
<ul>
<li>Στον κλασικό τρόπο ένα λάθος αρκεί για να σε πιάσει ο Chaser.</li>
<li>Όσο μεγαλώνει το σερί των σωστών απαντήσεων, τόσο λιγοστεύει ο χρόνος για την επόμενη ερώτηση.</li>
<li>Κάθε δέκατη ερώτηση είναι «Boss» και δίνει διπλούς πόντους.</li>
</ul>
<h2>Τα έξι επίπεδα και ο αρχικός χρόνος ανά ερώτηση</h2>
<ul>
<li>Πολύ εύκολο: 15 δευτερόλεπτα, απλές πράξεις</li>
<li>Εύκολο: 12 δευτερόλεπτα, νοεροί υπολογισμοί</li>
<li>Κανονικό: 10 δευτερόλεπτα, μικτή ύλη</li>
<li>Δύσκολο: 8 δευτερόλεπτα, σύνθετες πράξεις</li>
<li>Πολύ δύσκολο: 6 δευτερόλεπτα, προχωρημένη ύλη</li>
<li>Αδύνατο: 4,5 δευτερόλεπτα</li>
</ul>
<h2>Άλλοι τρόποι παιχνιδιού</h2>
<ul>
<li><strong>3 ζωές:</strong> μετά από κάθε λάθος βλέπεις πώς λύνεται η ερώτηση.</li>
<li><strong>Προπόνηση:</strong> χωρίς χρόνο και χωρίς αποκλεισμό.</li>
<li><strong>Επιβίωση:</strong> παίζεις μέχρι να κάνεις λάθος.</li>
<li><strong>Πρόκληση Ημέρας:</strong> ένα παιχνίδι για κάθε ημερομηνία.</li>
</ul>
<p style="text-align: justify;">Οι ερωτήσεις καλύπτουν αριθμητική, δυνάμεις και ρίζες, ποσοστά, κλάσματα, άλγεβρα, γεωμετρία, θεωρία αριθμών και, στα δύσκολα επίπεδα, τριγωνομετρία, λογαρίθμους και ανάλυση. Το παιχνίδι κρατά στατιστικά ανά θέμα και έχει έντεκα επιτεύγματα.</p>
<p style="text-align: justify;">Τα στοιχεία αυτά ισχύουν για την έκδοση του Δεκεμβρίου 2026.</p>
<p style="text-align: center;"><a href="https://www.eisatopon.gr/p/math-chaser-eisatoponai-root.html" target="_blank"><strong>Παίξτε το Math Chaser PRO</strong></a></p>
</article>
```
Evidence: Source of the game page https://www.eisatopon.gr/p/math-chaser-eisatoponai-root.html (fetched today, opened in Chromium): LEVEL_CONFIG baseTime 15, 12, 10, 8, 6, 4.5 for six levels; rule1 «Ένα λάθος = σε πιάνει», rule2 «Σερί σωστών = λιγότερος χρόνος», rule3 «Boss κάθε 10η = διπλοί πόντοι»; hLives, hPractice, survivalHint, daily; 11 entries in ACH. The old text said four levels with 18/14/11/9 s, 30 questions per level, «viral», «χιλιάδες παίκτες», two invented player quotations and a rating 9/10 of the blog for its own game.

OLD:
```
<div class="article-header">
    <h1>Math Chaser PRO: Το Ελληνικό Παιχνίδι Μαθηματικών που Έγινε Viral</h1>
    <div class="meta-info">
      📅 14 Ιανουαρίου 2026 | ✍️ EisatoponAI | 🎮 Gaming | ⏱️ 5 λεπτά ανάγνωσης
    </div>
  </div>
```
NEW:
```

```
Evidence: Part of the replaced article (split at the HTML comments).

OLD:
```
<div class="featured-image">
```
NEW:
```

```
Evidence: Part of the replaced article (split at the HTML comments).

OLD:
```
<img alt="Math Chaser PRO - Hero Image" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgKALBTfJao1vrFNsZwU6YCnVzUnigkFPFL2ryv5nso6YMlUTTYyADFjhsi1n3kJl_vk9ihbpPW9Ahu5DwIXa_DQqlqXQizPYY8hz-wzzAyL7T32Q1j9f2uY5aZcoixtNwO31_ISLRrA1q8qE331eux-NhCWQphRh_K-8P5ptz0ZR3vxEXY4SLC_BffY7Y/w640-h433-rw/2026-01-12-heeschs-problem-2.png" style="height: auto; width: 100%;" />
  </div>
```
NEW:
```

```
Evidence: Part of the replaced article (split at the HTML comments).

OLD:
```
<div style="margin: 2rem 0; text-align: center;">
    <a href="https://www.eisatopon.gr/p/math-chaser-eisatoponai-root.html" onmouseout="this.style.transform='translateY(0)'" onmouseover="this.style.transform='translateY(-3px)'" style="background: linear-gradient(135deg, #FFD700, #FFA500); border-radius: 50px; box-shadow: 0 5px 15px rgba(255, 215, 0, 0.4); color: black; display: inline-block; font-size: 1.5rem; font-weight: 900; padding: 1.2rem 3rem; text-decoration: none; transition: all 0.3s;" target="_blank">
      ▶️ ΠΑΙΞΕ ΤΩΡΑ
    </a>
  </div>
```
NEW:
```

```
Evidence: Part of the replaced article (split at the HTML comments).

OLD:
```
<div class="article-content">
    
    <p><strong>Ξέφυγε από τον Chaser!</strong> Αυτό είναι το μόνο που χρειάζεται να θυμάσαι όταν παίζεις το <a href="https://www.eisatopon.gr/p/math-chaser-eisatoponai-root.html" style="color: crimson; font-weight: bold;" target="_blank">Math Chaser PRO</a>, το νέο addictive παιχνίδι μαθηματικών που έχει κατακλύσει το ελληνικό gaming scene τις τελευταίες εβδομάδες.</p>

    <h2>🎮 Τι είναι το Math Chaser PRO;</h2>
    
    <p>Το <a href="https://www.eisatopon.gr/p/math-chaser-eisatoponai-root.html" style="color: crimson; font-weight: bold;" target="_blank">Math Chaser PRO</a> είναι ένα <strong>100% δωρεάν browser-based παιχνίδι</strong> που συνδυάζει την αγωνία των quiz shows με την εκπαιδευτική αξία των μαθηματικών. Εμπνευσμένο από το διάσημο βρετανικό τηλεπαιχνίδι "The Chase", το παιχνίδι σε βάζει σε έναν αγώνα δρόμου με το χρόνο.</p>

    <div class="highlight-box">
      <strong>💡 Γιατί έγινε viral;</strong><br />
      Το Math Chaser PRO κατάφερε να συνδυάσει τρία στοιχεία που λατρεύει το κοινό: <em>gamification</em>, <em>εκπαίδευση</em> και <em>ανταγωνισμό</em>. Σε λίγες μέρες συγκέντρωσε χιλιάδες παίκτες!
    </div>

    <h2>🎯 Πώς Παίζεται;</h2>
    
    <p>Ο στόχος είναι απλός: <strong>λύσε όσο το δυνατόν περισσότερες μαθηματικές ερωτήσεις πριν τελειώσει ο χρόνος</strong>. Κάθε λάθος απάντηση μειώνει τον διαθέσιμο χρόνο σου, κάνοντας το παιχνίδι όλο και πιο δύσκολο.</p>

    <h3>Βασικά Χαρακτηριστικά:</h3>
    
    <div class="features-grid">
      <div class="feature-card">
        <div class="icon">⏱️</div>
        <h4>Countdown Timer</h4>
        <p>Ο χρόνος τρέχει! Απάντησε γρήγορα ή ο Chaser θα σε πιάσει.</p>
      </div>
      
      <div class="feature-card">
        <div class="icon">🔥</div>
        <h4>Combo System</h4>
        <p>Συνεχόμενες σωστές απαντήσεις σου δίνουν combo multipliers!</p>
      </div>
      
      <div class="feature-card">
        <div class="icon">🏆</div>
        <h4>Achievements</h4>
        <p>Ξεκλείδωσε 6+ επιτεύγματα και γίνε Math Master!</p>
      </div>
      
      <div class="feature-card">
        <div class="icon">📊</div>
        <h4>Leaderboards</h4>
        <p>Ανέβασε το σκορ σου και κατάκτησε την κορυφή!</p>
      </div>
    </div>

    <h2>📊 Τα 4 Επίπεδα Δυσκολίας</h2>
    
    <p>Το Math Chaser PRO προσφέρει τέσσερα επίπεδα για όλες τις ικανότητες:</p>

    <table class="levels-table">
      <thead>
        <tr>
          <th>Επίπεδο</th>
          <th>Χρόνος</th>
          <th>Περιγραφή</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><span class="level-badge easy">🟢 Εύκολο</span></td>
          <td>18s</td>
          <td>Βασικές πράξεις - ιδανικό για αρχάριους</td>
        </tr>
        <tr>
          <td><span class="level-badge medium">🔵 Μεσαίο</span></td>
          <td>14s</td>
          <td>Πολλαπλασιασμοί, τετράγωνα, ποσοστά</td>
        </tr>
        <tr>
          <td><span class="level-badge hard">🟡 Δύσκολο</span></td>
          <td>11s</td>
          <td>ΕΚΠ, ΜΚΔ, σύνθετες πράξεις</td>
        </tr>
        <tr>
          <td><span class="level-badge chaser">🔴 Chaser</span></td>
          <td>9s</td>
          <td>Πρώτοι αριθμοί &amp; extreme math - για τους πιο hardcore!</td>
        </tr>
      </tbody>
    </table>

    <h2>✨ Τι το Κάνει Ξεχωριστό;</h2>

    <h3>1. Sound Effects &amp; Animations</h3>
    <p>Κάθε σωστή απάντηση συνοδεύεται από <strong>particle effects</strong> και δυναμικούς ήχους που σε κάνουν να νιώθεις την επιτυχία!</p>

    <h3>2. Random Question System</h3>
    <p>Κάθε επίπεδο έχει <strong>30 ερωτήσεις</strong> και κάθε παιχνίδι επιλέγει τυχαία 15 από αυτές. Αυτό σημαίνει ότι κάθε φορά που παίζεις, αντιμετωπίζεις διαφορετικές ερωτήσεις σε διαφορετική σειρά - το παιχνίδι παραμένει <strong>φρέσκο και προκλητικό</strong>!</p>

    <h3>3. Bilingual Interface</h3>
    <p>Παίξε στα <strong>Ελληνικά ή στα Αγγλικά</strong> με ένα κλικ!</p>

    <h3>4. No Download Required</h3>
    <p>Παίξε απευθείας από το browser σου - desktop ή mobile!</p>

    <div class="highlight-box success">
      <strong>🌟 Pro Tip:</strong> Για να πετύχεις combo 5x, πρέπει να απαντήσεις σωστά 5 συνεχόμενες ερωτήσεις. Αυτό σου δίνει τεράστιο boost στο σκορ!
    </div>

    <h2>🎓 Εκπαιδευτική Αξία</h2>
    
    <p>Παρόλο που το Math Chaser PRO είναι κυρίως ένα παιχνίδι, έχει <strong>τεράστια εκπαιδευτική αξία</strong>:</p>

    <ul>
      <li><strong>Mental Math Training:</strong> Βελτιώνει την ταχύτητα υπολογισμών</li>
      <li><strong>Pressure Management:</strong> Μαθαίνεις να σκέφτεσαι κάτω από πίεση</li>
      <li><strong>Pattern Recognition:</strong> Αναγνωρίζεις γρήγορα τύπους ερωτήσεων</li>
      <li><strong>Consistency:</strong> Το combo system σε ενθαρρύνει να μην κάνεις λάθη</li>
    </ul>

    <h2>📱 Τεχνικές Προδιαγραφές</h2>
    
    <p>Το παιχνίδι είναι κατασκευασμένο με:</p>
    <ul>
      <li>Pure HTML5, CSS3, και Vanilla JavaScript</li>
      <li>Web Audio API για sound effects</li>
      <li>LocalStorage για αποθήκευση scores και achievements</li>
      <li>Responsive design που δουλεύει σε όλες τις συσκευές</li>
    </ul>

    <h2>💬 Τι Λένε οι Παίκτες;</h2>

    <div class="highlight-box">
      <p style="font-style: italic; margin-bottom: 0.5rem;">"Δεν μπορώ να σταματήσω να παίζω! Είναι σαν να κάνω εξάσκηση χωρίς να το καταλαβαίνω."</p>
      <p style="margin-bottom: 0;"><strong>- Μαρία Κ., Φοιτήτρια</strong></p>
    </div>

    <div class="highlight-box">
      <p style="font-style: italic; margin-bottom: 0.5rem;">"Το χρησιμοποιώ με τους μαθητές μου. Τους αρέσει πολύ περισσότερο από τα κλασικά worksheets!"</p>
      <p style="margin-bottom: 0;"><strong>- Γιώργος Π., Καθηγητής Μαθηματικών</strong></p>
    </div>

    <h2>🚀 Μελλοντικά Updates</h2>
    
    <p>Η ομάδα του EisatoponAI έχει ανακοινώσει ότι σχεδιάζει:</p>
    <ul>
      <li>Multiplayer mode (1v1 battles)</li>
      <li>Custom difficulty με user-defined χρόνους</li>
      <li>Themed question packs (Γεωμετρία, Άλγεβρα, κλπ)</li>
      <li>Mobile app versions (iOS &amp; Android)</li>
    </ul>
```
NEW:
```

```
Evidence: Part of the replaced article (split at the HTML comments).

OLD:
```
<div class="cta-box">
      <h3>🎮 Έτοιμος να Αντιμετωπίσεις τον Chaser;</h3>
      <p style="font-size: 1.2rem; margin-bottom: 2rem;">Παίξε τώρα ΔΩΡΕΑΝ και δες πόσο ψηλά μπορείς να φτάσεις!</p>
      <a class="cta-button" href="https://www.eisatopon.gr/p/math-chaser-eisatoponai-root.html" target="_blank">▶️ ΠΑΙΞΕ ΤΩΡΑ</a>
    </div>

    <h2>🎯 Verdict</h2>
    
    <p>Το Math Chaser PRO είναι ένα <strong>εξαιρετικό παράδειγμα</strong> του πώς τα edutainment games μπορούν να είναι ταυτόχρονα διασκεδαστικά και χρήσιμα. Με το addictive gameplay, το polish production value και την εκπαιδευτική αξία, είναι ένα must-try για όποιον αγαπάει τα μαθηματικά - ή θέλει να αρχίσει να τα αγαπάει!</p>

    <div class="highlight-box success">
      <strong>⭐ Rating: 9/10</strong><br />
      Pros: Addictive, εκπαιδευτικό, δωρεάν, όμορφο design<br />
      Cons: Θα ήθελα περισσότερα levels και multiplayer<br /><br />
      <a href="https://www.eisatopon.gr/p/math-chaser-eisatoponai-root.html" style="color: crimson; font-size: 1.1rem; font-weight: bold;" target="_blank">👉 Παίξε και πες τη δική σου γνώμη!</a>
    </div>

  </div>
</div>

</body>
</html>
```
NEW:
```

```
Evidence: Part of the replaced article (split at the HTML comments).

## 38 — πορτρέτο
OLD:
```
<img border="0" height="520"
```
NEW:
```
<img alt="Πορτρέτο άντρα με γκρίζα γενειάδα σε σκαλιστή χρυσή κορνίζα" border="0" height="520"
```
Evidence: No alt text.

OLD:
```
<strong>Ερώτηση:</strong> Ποιος απεικονίζεται στο πορτρέτο;
</p>
```
NEW:
```
<strong>Ερώτηση:</strong> Ποιος απεικονίζεται στο πορτρέτο;
</p>

<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ο γιος του οικοδεσπότη.</p>
<p style="text-align: justify;">Ο οικοδεσπότης δεν έχει αδέρφια, άρα «ο γιος του πατέρα μου» είναι ο ίδιος. Η φράση γίνεται: «ο πατέρας αυτού του άντρα είμαι εγώ».</p>
</details>
```
Evidence: Logic: no siblings ⇒ «my father's son» = the speaker ⇒ the speaker is the father of the man in the portrait.

## 39 — 25 δρομείς
OLD:
```
alt="25 colorful runner silhouettes in red orange yellow green blue purple pink on white background above 5-lane track in rainbow colors, no text no letters no words, minimalist vivid."
```
NEW:
```
alt="Είκοσι πέντε πολύχρωμες φιγούρες δρομέων και από κάτω ένας στίβος με διαδρόμους"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
<strong>3η</strong> θέση;</p>
```
NEW:
```
<strong>3η</strong> θέση; (Κάθε δρομέας τρέχει πάντα με την ίδια ταχύτητα και δεν υπάρχουν ισοπαλίες.)</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Χρειάζονται 7 αγώνες.</p>
<p style="text-align: justify;"><strong>Αγώνες 1–5:</strong> τρέχουν όλοι, σε πέντε ομάδες των πέντε. <strong>Αγώνας 6:</strong> τρέχουν οι πέντε νικητές. Ονομάζουμε τις ομάδες Α, Β, Γ, Δ, Ε με τη σειρά του έκτου αγώνα. Ο Α1 είναι ο ταχύτερος όλων.</p>
<p style="text-align: justify;"><strong>Αγώνας 7:</strong> για τη 2η και την 3η θέση μένουν μόνο πέντε υποψήφιοι: Α2, Α3, Β1, Β2, Γ1. Όλοι οι άλλοι έχουν ήδη τουλάχιστον τρεις ταχύτερους. Οι δύο πρώτοι αυτού του αγώνα παίρνουν τη 2η και την 3η θέση.</p>
<p style="text-align: justify;">Με 6 αγώνες δεν γίνεται πάντα. Πρέπει να χάσουν τουλάχιστον μία φορά 24 δρομείς και κάθε αγώνας δίνει το πολύ 4 νέους ηττημένους, άρα οι έξι αγώνες φτάνουν μόλις για να βρεθεί ο πρώτος.</p>
</details>
```
Evidence: un10B_chk.py: 20 000 random orders, the scheme gives the right top three each time; candidates with fewer than three known faster runners after race 6: exactly {A2,A3,B1,B2,C1}. 24 = 6·4. Constant speeds and no ties are needed for the puzzle.

## 41 — τρεις κύβοι
OLD:
```
alt="Τρεις κύβοι"
```
NEW:
```
alt="Τρεις κύβοι στοιβαγμένοι κατά μέγεθος: κίτρινος κάτω, μπλε στη μέση, κόκκινος επάνω"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
Nα βρεθεί
```
NEW:
```
Να βρεθεί
```
Evidence: Latin N.

OLD:
```
συμπεριλαμβανομένης της βάσης.</div>
```
NEW:
```
συμπεριλαμβανομένης της βάσης.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Το εμβαδόν είναι $74\text{ m}^2$.</p>
<p style="text-align: justify;">Οι τρεις κύβοι χωριστά έχουν συνολική επιφάνεια $$6\,(1^2+2^2+3^2)=84\text{ m}^2.$$ Όπου ακουμπά ένας κύβος πάνω σε άλλον, χάνονται δύο ίσα τετράγωνα: $2\cdot 1^2$ και $2\cdot 2^2$. Άρα $84-2-8=74\text{ m}^2$.</p>
</details>
```
Evidence: python: 6(1+4+9) − 2·1 − 2·4 = 74.

## 42 — σωροί κύβων
OLD:
```
Πόσοι κύβοι υπάρχουν στην τρίτη σωρό;
```
NEW:
```
Ο πρώτος σωρός έχει $18$ ίσους κύβους και ο δεύτερος $24$. Κάθε κύβος στηρίζεται σε άλλους κύβους ή στο έδαφος, άρα δεν υπάρχουν κρυμμένα κενά. Πόσοι κύβοι υπάρχουν στον τρίτο σωρό;
```
Evidence: «σωρός» is masculine; the data of the picture typed out.

OLD:
```
alt="18 → 24 → ?"
```
NEW:
```
alt="Τρεις κλιμακωτοί σωροί από κύβους: ο πρώτος = 18, ο δεύτερος = 24, ο τρίτος = ;"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ο τρίτος σωρός έχει $19$ κύβους.</p>
<p style="text-align: justify;">Μετράμε κατά σειρές, από μπροστά προς τα πίσω, και γράφουμε το ύψος κάθε στήλης. Μπροστά: $1+1+1=3$. Στη μέση: $3+2+1=6$. Πίσω: $4+3+3=10$. Σύνολο $3+6+10=19$.</p>
<p style="text-align: justify;">Ο ίδιος τρόπος δίνει $3+6+9=18$ για τον πρώτο σωρό και $4+8+12=24$ για τον δεύτερο.</p>
</details>
</article>
```
Evidence: Column heights read from the picture at full size (cells of 62 px, step 21 px in depth): front 1,1,1; middle 3,2,1; back 4,3,3; sum 19. Checks: 3+6+9 = 18, 4+8+12 = 24 agree with the numbers in the picture.

## 44 — Ducci
OLD:
```
(14,\ 30,\ 30,\ 14).
\]
</div>
```
NEW:
```
(14,\ 30,\ 30,\ 14).
\]
</div>

<p>
Μετά έρχονται οι τετράδες \((16,0,16,0)\), \((16,16,16,16)\) και \((0,0,0,0)\).
</p>
```
Evidence: python: (8,30,38,0) → (22,8,38,8) → (14,30,30,14) → (16,0,16,0) → (16,16,16,16) → (0,0,0,0).

OLD:
```
ότι αυτό συμβαίνει πάντοτε;
</p>
```
NEW:
```
ότι αυτό συμβαίνει πάντοτε;
</p>

<details><summary>Απόδειξη</summary>
<p>Η διαφορά δύο αριθμών είναι άρτια ή περιττή όπως και το άθροισμά τους. Κοιτάζουμε λοιπόν μόνο ποιοι αριθμοί είναι περιττοί. Ξεκινώντας από \((a,b,c,d)\), μετά από δύο βήματα οι θέσεις έχουν την ίδια αρτιότητα με τα \(a+c,\ b+d,\ c+a,\ d+b\). Μετά από τέσσερα βήματα έχουν την αρτιότητα των \(2(a+c)\) και \(2(b+d)\), δηλαδή είναι όλες άρτιες.</p>
<p>Αν διαιρέσουμε μια τετράδα με το 2, η διαδικασία συνεχίζεται με τον ίδιο τρόπο. Άρα μετά από \(4k\) βήματα όλοι οι αριθμοί διαιρούνται με το \(2^k\).</p>
<p>Ο μεγαλύτερος αριθμός όμως δεν αυξάνεται ποτέ, γιατί η διαφορά δύο μη αρνητικών αριθμών δεν ξεπερνά τον μεγαλύτερο. Όταν το \(2^k\) γίνει μεγαλύτερο από αυτόν, μόνο το 0 διαιρείται με το \(2^k\), άρα έχουμε φτάσει στη \((0,0,0,0)\). Η αμέσως προηγούμενη διαφορετική τετράδα είχε τέσσερις ίσους αριθμούς.</p>
</details>
```
Evidence: python: for all 6⁴ quadruples with entries 0–5 (all parities) the fourth iterate is even; the maximum does not increase. Wikipedia «Ducci sequence»: «If n is a power of 2 every Ducci sequence eventually reaches the n-tuple (0,0,...,0) in a finite number of steps»; «Enrico Ducci (1864–1940), the Italian mathematician who discovered in the 1930s».

## 46 — ισοδύναμα κλάσματα με αυγά
OLD:
```
alt="Ισοδύναμα κλάσματα"
```
NEW:
```
alt="Ζυγαριά με βραστά αυγά: έξι τέταρτα στον αριστερό δίσκο και τρία μισά στον δεξιό"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
/></div>
```
NEW:
```
/></div>
<p style="text-align: justify;">Στον αριστερό δίσκο της ζυγαριάς υπάρχουν έξι τέταρτα αυγού και στον δεξιό τρία μισά αυγά. Τα κομμάτια είναι διαφορετικά, αλλά η ποσότητα είναι ίδια, ενάμισι αυγό: $$\frac{6}{4}=\frac{3}{2}.$$</p>
<p style="text-align: justify;">Δύο κλάσματα είναι ισοδύναμα όταν εκφράζουν την ίδια ποσότητα. Από το ένα περνάμε στο άλλο αν πολλαπλασιάσουμε ή διαιρέσουμε αριθμητή και παρονομαστή με τον ίδιο μη μηδενικό αριθμό: $$\frac{3}{2}=\frac{3\cdot 2}{2\cdot 2}=\frac{6}{4}.$$ Για έλεγχο κάνουμε χιαστί πολλαπλασιασμό: $6\cdot 2=4\cdot 3=12$.</p>
```
Evidence: Picture: six wedges (quarters) on the left pan, three halves on the right pan. 6/4 = 3/2 = 1.5; 6·2 = 4·3 = 12.

## 47 — ωραίες ώρες
OLD:
```
alt="Ωραίες ώρες"
```
NEW:
```
alt="Ψηφιακό ρολόι που δείχνει 3:03 πάνω σε ξύλινο τραπέζι, δίπλα σε βάζο με λευκό λουλούδι"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
<b>Stanford Math Tournament 2023</b></div>
```
NEW:
```
<b>Stanford Math Tournament 2023</b></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι ωραίες στιγμές είναι $112$ την ημέρα.</p>
<p style="text-align: justify;">Για κάθε ώρα από $1$ έως $12$ μετράμε τα λεπτά από $00$ έως $59$ που έχουν άθροισμα ψηφίων ίσο με την ώρα. Το ψηφίο των δεκάδων είναι από $0$ έως $5$.</p>
<p style="text-align: justify;">Για τις ώρες $1,2,3,4,5$ υπάρχουν $2,3,4,5,6$ τέτοια λεπτά. Για τις ώρες $6,7,8,9$ υπάρχουν από $6$. Για τις ώρες $10,11,12$ υπάρχουν $5,4,3$. Συνολικά $$20+24+12=56.$$ Το ρολόι των $12$ ωρών κάνει δύο κύκλους την ημέρα, άρα $2\cdot 56=112$.</p>
</details>
```
Evidence: Enumeration (un10B_calc.py): [2,3,4,5,6,6,6,6,6,5,4,3], sum 56, twice 112. The official answer is also 112 (SMT 2023 team round, https://stanfordmathtournament.com/pdfs/smt2023/team-solutions.pdf, read through WebSearch only).

## 48 — τρεις γρίφοι με δείκτες
OLD:
```
alt="Clock Hands"
```
NEW:
```
alt="Τοίχος γεμάτος παλιά ρολόγια με ρωμαϊκούς αριθμούς"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
<strong>ανταλλάξει θέσεις</strong>.
</p>

<p>
<strong>Πότε επιστρέφει;</strong>
</p>
```
NEW:
```
<strong>ανταλλάξει θέσεις</strong>. Έλειψε λιγότερο από μία ώρα.
</p>

<p>
<strong>Πότε επιστρέφει;</strong>
</p>
```
Evidence: Without a limit there are several solutions: 12:05→1:00, 12:10→2:00, 12:15→3:01 … (un10B_calc.py, k = 1, 2, 3). Under one hour only k = 1 remains (12k/13 h).

OLD:
```
<strong>exchanged places</strong>.
</p>

<p>
<strong>When does he return?</strong>
</p>
```
NEW:
```
<strong>exchanged places</strong>. He was away for less than an hour.
</p>

<p>
<strong>When does he return?</strong>
</p>
```
Evidence: Same, English version.

OLD:
```
<strong>(C)</strong> Ένα
```
NEW:
```
<strong>(Γ)</strong> Ένα
```
Evidence: Greek numbering.

OLD:
```
και <strong>ποια ώρα</strong> το ολοκληρώνει;
</p>
```
NEW:
```
και <strong>ποια ώρα</strong> το ολοκληρώνει;
</p>

<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><strong>(A)</strong> Περίπου στη 1:00 και 25 δευτερόλεπτα. Όταν οι δείκτες ανταλλάσσουν θέσεις, έχουν διαγράψει μαζί έναν ακέραιο αριθμό κύκλων. Σε μία ώρα διαγράφουν μαζί \(1+\frac1{12}=\frac{13}{12}\) του κύκλου, άρα η απουσία διαρκεί \(\frac{12}{13}\) της ώρας ή πολλαπλάσιό της. Αφού έλειψε λιγότερο από μία ώρα, έλειψε \(55\frac5{13}\) λεπτά. Έφυγε \(5\frac5{143}\) λεπτά μετά τις 12 και γύρισε \(\frac{60}{143}\) του λεπτού μετά τη 1.</p>
<p style="text-align: justify;"><strong>(B)</strong> Ο περίπατος διαρκεί πολλαπλάσιο των \(\frac{12}{13}\) της ώρας. Ανάμεσα στις 2 και στις 3 ώρες βρίσκεται μόνο το \(3\cdot\frac{12}{13}=\frac{36}{13}\), δηλαδή 2 ώρες και \(46\frac2{13}\) λεπτά.</p>
<p style="text-align: justify;"><strong>(Γ)</strong> Ο λεπτοδείκτης κερδίζει \(5{,}5^\circ\) το λεπτό. Από τη σύμπτωση ως την αντίθετη θέση κερδίζει \(180^\circ\), άρα χρειάζονται \(\frac{180}{5{,}5}=32\frac8{11}\) λεπτά. Οι δείκτες συμπίπτουν στις 4 και \(\frac{120}{5{,}5}=21\frac9{11}\) λεπτά, οπότε το αγόρι τελειώνει στις 4 και \(54\frac6{11}\) λεπτά.</p>
</details>
```
Evidence: un10B_chk.py with fractions: leaves 720/143 = 5 5/143 min after 12, returns 60 60/143 min after 12, difference 720/13 = 55 5/13 min; hands exchanged exactly. 36/13 h = 2 h 46 2/13 min. 120/5.5 = 21 9/11, 300/5.5 = 54 6/11, 180/5.5 = 32 8/11.

OLD:
```
and <strong>when</strong> does he finish?
</p>
```
NEW:
```
and <strong>when</strong> does he finish?
</p>

<details><summary>Answer</summary>
<p style="text-align: justify;"><strong>(A)</strong> About 25 seconds past 1:00. When the hands exchange places, together they have swept a whole number of circles. In one hour they sweep \(\frac{13}{12}\) of a circle, so the absence is a multiple of \(\frac{12}{13}\) of an hour, here \(55\frac5{13}\) minutes. He left \(5\frac5{143}\) minutes past 12 and returned \(\frac{60}{143}\) of a minute past 1.</p>
<p style="text-align: justify;"><strong>(B)</strong> The walk lasts \(3\cdot\frac{12}{13}=\frac{36}{13}\) hours, that is \(46\frac2{13}\) minutes more than 2 hours.</p>
<p style="text-align: justify;"><strong>(C)</strong> The minute hand gains \(5.5^\circ\) per minute. It needs \(\frac{180}{5.5}=32\frac8{11}\) minutes to gain \(180^\circ\). He starts at \(21\frac9{11}\) minutes past 4 and finishes at \(54\frac6{11}\) minutes past 4.</p>
</details>
```
Evidence: Same computation, English version.

## 49 — ανάποδος λεπτοδείκτης
OLD:
```
alt="Ανάποδος λεπτοδείκτης"
```
NEW:
```
alt="Κίτρινο πρόσωπο που σκέφτεται, με ένα ερωτηματικό"
```
Evidence: The picture was viewed; the old alt text did not describe it.

OLD:
```
Η ώρα λειτουργεί κανονικά, αλλά ο δείκτης του λεπτού</div><div style="text-align: justify;">πάει προς τα πίσω
```
NEW:
```
Ο ωροδείκτης κινείται κανονικά, αλλά ο λεπτοδείκτης πηγαίνει προς τα πίσω
```
Evidence: Wrong words («δείκτης του λεπτού») and a sentence broken over two blocks.

OLD:
```
αντί για $60$ λεπτά.&nbsp;
```
NEW:
```
αντί για $60$ λεπτά. Στις $12:00$ και οι δύο δείκτες δείχνουν το $12$.&nbsp;
```
Evidence: The starting position of the minute hand is needed for the count.

OLD:
```
Πώς πόσες φορές θα ευθυγραμμιστούν οι δύο δείκτες σε τέσσερις ώρες μεταξύ
```
NEW:
```
Πόσες φορές θα συμπέσουν οι δύο δείκτες στις τέσσερις ώρες μεταξύ
```
Evidence: Typo «Πώς πόσες»; «συμπέσουν» excludes opposite hands (coincidences are meant: 9 is among the choices).

OLD:
```
E) $11$</div>
```
NEW:
```
E) $11$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Σωστό είναι το Γ: συμπίπτουν $9$ φορές.</p>
<p style="text-align: justify;">Ο λεπτοδείκτης κάνει $360^\circ$ σε $30$ λεπτά, δηλαδή $12^\circ$ το λεπτό προς τα πίσω. Ο ωροδείκτης κάνει $0{,}5^\circ$ το λεπτό προς τα εμπρός. Πλησιάζουν λοιπόν με $12{,}5^\circ$ το λεπτό.</p>
<p style="text-align: justify;">Στις $11:30$ ο λεπτοδείκτης δείχνει το $12$ και ο ωροδείκτης απέχει $15^\circ$ από αυτό. Η πρώτη σύμπτωση γίνεται μετά από $\frac{15}{12{,}5}=1{,}2$ λεπτά και οι επόμενες κάθε $\frac{360}{12{,}5}=28{,}8$ λεπτά.</p>
<p style="text-align: justify;">Μέσα σε $240$ λεπτά χωρούν οι χρόνοι $1{,}2+28{,}8k$ με $k=0,1,\dots,8$, δηλαδή $9$ συμπτώσεις. Η τελευταία γίνεται στα $231{,}6$ λεπτά.</p>
</details>
```
Evidence: un10B_calc.py: times 1.2, 30, 58.8, …, 231.6, then 260.4 > 240: nine coincidences.

## TITLE 25: Κουβάδες με ακέραια χωρητικότητα: Πόσοι αρκούν για 1, 2, 3, …, 300 λίτρα νερό;
## TITLE 26: Ποια μέρα συμπληρώνεται το 70% του έτους; Ο υπολογισμός για το 2024
## TITLE 27: Διαστημικό ταξίδι με x γυναίκες, y άνδρες, z ημέρες και μια προσέγγιση του π
## TITLE 28: Πίνακας πολλαπλασιασμού χωρίς τους παράγοντες: Βρείτε το A + B + C + D + E
## TITLE 29: Lights Out: Πώς λύνεται με γραμμική άλγεβρα mod 2 και πότε δεν έχει λύση
## TITLE 30: Κήπος με σπίτι στη γωνία και τέσσερις κερασιές: Πώς μοιράζεται σε τέσσερα ίσα μέρη;
## TITLE 31: Οικόπεδο με τέσσερις πλευρές 7, 2,7, 2,7 και 1,6 km: Πόσο είναι το εμβαδόν του;
## TITLE 32: Παρίσι, Λυών, Μασσαλία, Νάντη: Η περίμετρος του τετραπλεύρου από τέσσερις διαδρομές
## TITLE 33: Τέσσερις προτάσεις που μιλούν για τον εαυτό τους: Πόσες είναι αληθείς; (Eureka, 1962)
## TITLE 34: 600 ιππότες και ψεύτες σε κύκλο μιλούν για τους δύο γείτονές τους: Πόσοι είναι ιππότες;
## TITLE 36: Math Chaser PRO: Κανόνες, επίπεδα και τρόποι παιχνιδιού με νοερούς υπολογισμούς
## TITLE 38: «Ο πατέρας αυτού του άντρα είναι ο γιος του πατέρα μου»: Ποιος είναι στο πορτρέτο;
## TITLE 39: 25 δρομείς, 5 σε κάθε αγώνα, χωρίς χρονόμετρο: Πόσοι αγώνες για τους τρεις πρώτους;
## TITLE 41: Τρεις κύβοι με ακμές 1, 2 και 3 m ο ένας πάνω στον άλλον: Η επιφάνεια του στερεού
## TITLE 42: Σωροί με 18 και 24 κύβους: Πόσους κύβους έχει ο τρίτος σωρός της εικόνας;
## TITLE 44: Παιχνίδι του Ducci: Γιατί οι διαφορές τεσσάρων αριθμών σε κύκλο καταλήγουν στο 0
## TITLE 46: Ισοδύναμα κλάσματα με αυγά στη ζυγαριά: Έξι τέταρτα και τρία μισά
## TITLE 47: Ψηφιακό ρολόι: Πόσες φορές τη μέρα τα ψηφία των λεπτών έχουν άθροισμα την ώρα; (SMT 2023)
## TITLE 48: Δείκτες ρολογιού που ανταλλάσσουν θέσεις ή γίνονται αντίθετοι: Τρεις γρίφοι
## TITLE 49: Ρολόι με λεπτοδείκτη που γυρίζει ανάποδα: Πόσες φορές συμπίπτουν οι δείκτες;

## LABELS
- 25: Γρίφοι
- 26: Μαθηματικά στην Καθημερινότητα | Αριθμητική
- 27: Γρίφοι | Αριθμός π
- 28: Γρίφοι | Αριθμητική
- 29: Γραμμική Άλγεβρα | Puzzles
- 30: Γρίφοι | Γεωμετρία | εμβαδόν
- 31: Γρίφοι | Γεωμετρία | εμβαδόν
- 32: Γρίφοι
- 33: Γρίφοι | Λογική
- 34: Γρίφοι | Λογική
- 36: Αριθμητική | Puzzles
- 38: Γρίφοι | Λογική
- 39: Γρίφοι | Λογική
- 41: Στερεομετρία | εμβαδόν
- 42: Γρίφοι
- 44: Ακολουθίες | Αριθμοί
- 46: Αριθμητική
- 47: Γρίφοι | Μαθηματικοί διαγωνισμοί
- 48: Γρίφοι
- 49: Γρίφοι

## DESC
- 25: Κάθε μέρα φέρνεις από τη λίμνη ένα λίτρο περισσότερο, ως τα 300. Πόσοι κουβάδες αρκούν αν επιτρέπονται μεταγγίσεις μία φορά ανά ζεύγος;
- 26: Στις 12 Σεπτεμβρίου 2024 είχε περάσει περίπου το 70% του έτους: ο υπολογισμός με τις 256 από τις 366 ημέρες.
- 27: Ο καπετάνιος δίνει μια προσέγγιση του 3,141592653 με τρεις ακέραιους x, y, z. Βρείτε πόσες γυναίκες, πόσοι άνδρες και πόσες ημέρες.
- 28: Σε πίνακα πολλαπλασιασμού 5 × 5 λείπουν οι παράγοντες και υπάρχουν λίγα γινόμενα. Βρείτε το άθροισμα A + B + C + D + E.
- 29: Οι κανόνες του Lights Out, η εξίσωση A·x = b mod 2, η μέθοδος του κατεβάσματος γραμμών και πότε το 5 × 5 δεν λύνεται.
- 30: Ένα σπίτι πιάνει τη γωνία ενός τετράγωνου οικοπέδου. Μοιράστε τον κήπο σε τέσσερα ίσα μέρη με μία κερασιά στο καθένα. Με λύση και σχήμα.
- 31: Ένα τετράπλευρο οικόπεδο έχει πλευρές 7, 2,7, 2,7 και 1,6 km. Πόσο είναι το εμβαδόν του; Προσέξτε πρώτα τα μήκη των πλευρών.
- 32: Τέσσερις διαδρομές από τρεις πλευρές η καθεμία ενώνουν Παρίσι, Λυών, Μασσαλία και Νάντη. Βρείτε την περίμετρο του τετραπλεύρου.
- 33: Τέσσερις προτάσεις μιλούν για το πόσες από αυτές είναι αληθείς ή ψευδείς. Γρίφος του περιοδικού Eureka με αναλυτική λύση.
- 34: Οι 600 κάτοικοι ενός νησιού στέκονται σε κύκλο και απαντούν αν οι γείτονές τους είναι ένας ιππότης και ένας ψεύτης. Πόσοι είναι οι ιππότες;
- 36: Τι είναι το Math Chaser PRO του eisatopon: οι κανόνες, τα έξι επίπεδα με τον χρόνο ανά ερώτηση και οι άλλοι τρόποι παιχνιδιού.
- 38: «Αδέρφια και αδερφές δεν έχω. Όμως, ο πατέρας αυτού του άντρα είναι ο γιος του πατέρα μου». Ποιος είναι στο πορτρέτο;
- 39: Με 25 δρομείς, αγώνες των πέντε και χωρίς χρονόμετρο, πόσοι αγώνες χρειάζονται για να βρεθούν οι τρεις ταχύτεροι; Με αναλυτική λύση.
- 41: Τρεις κύβοι με ακμές 1, 2 και 3 μέτρα στοιβάζονται ο ένας πάνω στον άλλον. Βρείτε το εμβαδόν της επιφάνειας μαζί με τη βάση.
- 42: Δύο σωροί έχουν 18 και 24 ίσους κύβους. Μετρήστε πόσους κύβους έχει ο τρίτος, μαζί με όσους δεν φαίνονται στην εικόνα.
- 44: Τέσσερις ακέραιοι σε κύκλο αντικαθίστανται από τις διαφορές τους ξανά και ξανά. Παράδειγμα και απόδειξη ότι καταλήγουμε σε τέσσερα μηδενικά.
- 46: Έξι τέταρτα αυγού στον έναν δίσκο της ζυγαριάς και τρία μισά στον άλλο: μια εικόνα για την ισότητα των κλασμάτων 6/4 και 3/2.
- 47: Σε ρολόι 12 ωρών, πόσες στιγμές της ημέρας το άθροισμα των ψηφίων των λεπτών είναι ίσο με την ώρα; Πρόβλημα διαγωνισμού με λύση.
- 48: Τρεις γρίφοι με ρολόγια, στα ελληνικά και στα αγγλικά: δείκτες που ανταλλάσσουν θέσεις, συμπίπτουν ή γίνονται αντίθετοι. Με λύσεις.
- 49: Ο λεπτοδείκτης γυρίζει ανάποδα και κάνει έναν κύκλο σε 30 λεπτά. Πόσες φορές συναντά τον ωροδείκτη από τις 11:30 ως τις 3:30;

## IMG 29: the faint decoration reads «A^x = b mod 2» instead of A·x = b (mod 2). The formula in the text is right; the picture may stay. Better picture: the same grid without the formulas.
## IMG 34: AI picture with meaningless words («LIANG», «LIEING») and numbers; decorative and small (270 px). It states nothing wrong, it may stay.

## UNVERIFIED
- 33: the source «Eureka, October 1962» (WebSearch with the wording of the statements; archim.org.uk gives no readable list). Nothing found for or against it; left as the author wrote it.
- 34: the credit «Quantum / Α. Tutubalina» was not checked in the magazine; left as it is.

## NOTES
- 30: the old title says «Το Σπίτι του Dudeney». Two searches found no such puzzle by Dudeney (nearest: «The Four Householders», another problem). The post itself does not name him, so the new title does not either.
- 36: the whole body was replaced. The old one had four levels with wrong times, invented player quotations, «viral» and «χιλιάδες παίκτες». The body is cut at the HTML comments into several OLD blocks, so the edits work before or after the comments are stripped. If the owner prefers no article about the game, DRAFT is the alternative: the game has its own page.
- 38: the game banner at the end stays; its link answers 200.
- 48: the language buttons call setLang('gr') and setLang('en'), and the script tests the same names.
- 25: the minimum 4 is computed under the rules now written in the statement (free filling and emptying at the lake). That three do not suffice rests on a computer test, not a proof.
