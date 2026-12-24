## 25 — 2011η ρίζα
OLD:
```
Nα βρεθεί
```
NEW:
```
Να βρεθεί
```
OLD:
```
τη σχάση:
```
NEW:
```
τη σχέση:
```
OLD:
```
$sin(lnx) + 2 cos(3lnx)sin(2lnx) = 0$
```
NEW:
```
$\sin(\ln x) + 2\cos(3\ln x)\sin(2\ln x) = 0$
```
Evidence: Latin N, typo, LaTeX function names. Problem OK: with t=ln x sympy gives sin t+2cos3t sin2t - sin5t = 0, so x=e^(kπ/5), 2011th = e^(2011π/5) (md19CD_solve.py).

## 28 — Τριψήφιος 5ab
OLD:
```
$5ab5ab5ab……..5ab$
```
NEW:
```
$5ab5ab5ab\ldots 5ab$
```
Evidence: raw dots in math. Problem OK: brute force over 500..599 gives the unique answer 546 (md19CD_solve.py).

## 29 — Εξεταστικά κέντρα Θαλή 20-10-2012
OLD:
```
<strong>ATTIKH Α΄
```
NEW:
```
<strong>ΑΤΤΙΚΗ Α΄
```
OLD:
```
<strong>ATTIKH Β΄
```
NEW:
```
<strong>ΑΤΤΙΚΗ Β΄
```
OLD:
```
<strong>ATTIKH Γ΄
```
NEW:
```
<strong>ΑΤΤΙΚΗ Γ΄
```
OLD:
```
<strong>ATTIKH Δ΄
```
NEW:
```
<strong>ΑΤΤΙΚΗ Δ΄
```
OLD:
```
<strong>ATTIKH&nbsp; ΠΕΙΡΑΙΑ
```
NEW:
```
<strong>ΑΤΤΙΚΗ&nbsp; ΠΕΙΡΑΙΑ
```
OLD:
```
Γυμάσιο Τήνου
```
NEW:
```
Γυμνάσιο Τήνου
```
OLD:
```
Γυμάσιο Σίφνου
```
NEW:
```
Γυμνάσιο Σίφνου
```
OLD:
```
Γυμάσιο Αμοργού
```
NEW:
```
Γυμνάσιο Αμοργού
```
OLD:
```
Γυμάσιο Δονουσας
```
NEW:
```
Γυμνάσιο Δονουσας
```
OLD:
```
Γυμνάσιο IOY
```
NEW:
```
Γυμνάσιο ΙΟΥ
```
OLD:
```
ΓΕΝΚΟ ΛΥΚ
```
NEW:
```
ΓΕΝΙΚΟ ΛΥΚ
```
OLD:
```
4ο ΓYM ΛΙΒΑΔΕΙΑΣ
```
NEW:
```
4ο ΓΥΜ ΛΙΒΑΔΕΙΑΣ
```
OLD:
```
>E.M.E</a>
```
NEW:
```
>Ε.Μ.Ε.</a>
```
Evidence: Latin letters in Greek words / obvious typos. Data: all 181 table rows compared by script (md19CD_centres.py) with the official ΕΜΕ page «Εξεταστικά κέντρα Διαγωνισμού Θαλή Σάββατο 20-10-2012»: names and phones identical (only an apostrophe differs, plus the ΕΜΕ header row «ΕΞΕΤ. ΚΕΝΤΡΟ | ΤΗΛΕΦΩΝΟ»). The ΕΜΕ page has the same typos.

## 33 — Σφαίρα
OLD:
```
Να βρεθεί η ακτίνα της σφαίρας;
```
NEW:
```
Να βρεθεί η ακτίνα της σφαίρας.
```
Evidence: punctuation. Problem OK: unique answer r=18 (area 1296π, volume 7776π) (md19CD_solve.py).

## 34 — Στυλό
OLD:
```
H Μάρθα
```
NEW:
```
Η Μάρθα
```
Evidence: Latin H. Problem OK: maximum 14 pens (12 of 2 €, 1 of 3 €, 1 of 4 €) (md19CD_solve.py).

## 35 — Συνεχή κλάσματα Α, Β
OLD:
```
το Α ή το Β?
```
NEW:
```
το Α ή το Β;
```
Evidence: Latin question mark. Exact Fractions: A < B, so B is greater.

## 36 — AIME 1988
OLD:
```
$f ^{1998}(11)$
```
NEW:
```
$f ^{1988}(11)$
```
Evidence: official statement, https://live.poshenloh.com/past-contests/aime/1988 (Problem 2): "For any positive integer k, let f_1(k) denote the square of the sum of the digits of k. For n≥2, let f_n(k)=f_1(f_n-1(k)). Find f_1988(11)." Answer 169 (computed; 11→4→16→49→169→256→169…).

## 37 — Θαλής 2000 (see also DRAFT)
OLD:
```
$ε_1║ε_2$
```
NEW:
```
$ε_1 \parallel ε_2$
```
OLD:
```
$ΓΕ┴ΑΓ$
```
NEW:
```
$ΓΕ \perp ΑΓ$
```
OLD:
```
$ΑΔ┴ΒΓ$
```
NEW:
```
$ΑΔ \perp ΒΓ$
```
Evidence: box-drawing characters used as math symbols; only relevant if the post is kept.

## 42 — Δύο ακολουθίες
OLD:
```
a_n+2 = a_{n+1}
```
NEW:
```
a_{n+2} = a_{n+1}
```
Evidence: broken subscript. https://schoolexercisebooks.blogspot.com/2010/11/16th-all-soviet-union-mathematical.html, Problem 2: "a 1 = 1, a 2 = 2, a n+2 = a n+1 + a n ... How many integers belong to both sequences? Answer 1,2,3 only". Computation on 80 terms: {1,2,3}.

## 44 — Ν ομάδες
OLD:
```
Χωρίζουµε τους αριθµούς&nbsp;
```
NEW:
```
Χωρίζουμε τους αριθμούς&nbsp;
```
OLD:
```
σε  $Ν$  οµάδες σύµφωνα µε τους παρακάτω περιορισµούς
```
NEW:
```
σε  $Ν$  ομάδες σύμφωνα με τους παρακάτω περιορισμούς
```
OLD:
```
• κάθε ένας από τους αριθµούς βρίσκεται σε ακριβώς µία από τις  $Ν$  οµάδες.&nbsp;
```
NEW:
```
• κάθε ένας από τους αριθμούς βρίσκεται σε ακριβώς μία από τις  $Ν$  ομάδες.&nbsp;
```
OLD:
```
• κάθε οµάδα περιέχει τουλάχιστον δύο από τους αριθµούς.&nbsp;
```
NEW:
```
• κάθε ομάδα περιέχει τουλάχιστον δύο από τους αριθμούς.&nbsp;
```
OLD:
```
• αν δύο από τους αριθµούς βρίσκονται στην ίδια οµάδα,  τότε το άθροισµα τους δεν είναι&nbsp;πολλαπλάσιο του  $3$.&nbsp;
```
NEW:
```
• αν δύο από τους αριθμούς βρίσκονται στην ίδια ομάδα,  τότε το άθροισμά τους δεν είναι&nbsp;πολλαπλάσιο του  $3$.&nbsp;
```
OLD:
```
Ποιος είναι ο µικρότερος $Ν$ που έχει αυτή την ιδιότητα;
```
NEW:
```
Ποιος είναι ο μικρότερος $Ν$ που έχει αυτή την ιδιότητα;
```
Evidence: micro sign U+00B5 instead of Greek μ. Problem OK: exhaustive search gives minimum N=4 (md19CD_solve.py).

## 49 — Ανισότητα
OLD:
```
Αν a, b, c είναι
```
NEW:
```
Αν $a, b, c$ είναι
```
OLD:
```
$a² + b² + c² = 1$
```
NEW:
```
$a^2 + b^2 + c^2 = 1$
```
OLD:
```
<img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" border="0" src="http://latex.codecogs.com/gif.download?a+b+c+\frac{1}{a}+\frac{1}{b}+\frac{1}{c}\geq&amp;space;4\sqrt{3}" alt="▪ Ανισότητες - 97η"/>
```
NEW:
```
$a+b+c+\dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c}\geq 4\sqrt{3}$
```
OLD:
```
<img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" border="0" src="http://latex.codecogs.com/gif.download?\frac{1}{a}+\frac{1}{b}+\frac{1}{c}-a-b-c\geq&amp;space;2\sqrt{3}" alt="▪ Ανισότητες - 97η - Εικόνα 2"/>
```
NEW:
```
$\dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c}-a-b-c\geq 2\sqrt{3}$
```
Evidence: codecogs formula images → MathJax (LaTeX taken from the image URLs, checked against the pictures). Both inequalities true: s=a+b+c≤√3 and 1/a+1/b+1/c≥9/s; 200000 random points give minima 6.92822 ≥ 4√3=6.92820 and 3.46413 ≥ 2√3=3.46410 (md19CD_solve.py).

## IMG 35
```
\[ A = 1+\cfrac{1}{2+\cfrac{1}{3+\cfrac{1}{4+\ddots+\cfrac{1}{2006+\cfrac{1}{2007}}}}} \]
\[ B = 1+\cfrac{1}{2+\cfrac{1}{3+\cfrac{1}{4+\ddots+\cfrac{1}{2005+\cfrac{1}{2006}}}}} \]
```
Answer: B > A (exact fractions).

## RELINK 29
http://e.m.e/ -> https://hms.gr/%ce%b5%ce%be%ce%b5%cf%84%ce%b1%cf%83%cf%84%ce%b9%ce%ba%ce%ac-%ce%ba%ce%ad%ce%bd%cf%84%cf%81%ce%b1-%ce%b4%ce%b9%ce%b1%ce%b3%cf%89%ce%bd%ce%b9%cf%83%ce%bc%ce%bf%cf%8d-%ce%b8%ce%b1%ce%bb%ce%ae-%cf%83/
Verified: fetched, official ΕΜΕ page of this very list, same rows.

## DUP 31 md17#3
Same Stanford Mathematics Tournament 2010 problem with the same numbers; the other post («f(X, Y, Z)», 15-3-2015) also names the source. Answer 3 in both.
KEEP md17#3 (457880224151489685, https://www.eisatopon.gr/2015/03/fx-y-z_15.html → 200), DELETE md19#31 (688888437326038369)

## DRAFT 37
Question i) is cut: the text says only «i) το λόγο» and never says which ratio; the picture does not show it either. Searched: 4 web searches (ΕΜΕ / mathematica.gr / «τραπεζίου ΑΔΓΕ» / Θαλής 2000 Γ΄ Γυμνασίου) and the hms.gr search and media library: no copy of the 2000 paper. Question ii) is sound: (ΑΔΓΕ) = ½(α/2+2α)·α√3/2 = 5α²√3/8.

## TITLE 25: 🏅 Διαγωνισμοί: Η 2011η μικρότερη λύση μιας τριγωνομετρικής εξίσωσης με λογαρίθμους
## TITLE 26: 🧮 Άλγεβρα: Πολυώνυμο 4ου βαθμού με μέγιστο 3 – Πόσο είναι το P(5);
## TITLE 27: 🏅 Διαγωνισμοί: Ο μικρότερος πρώτος αριθμός Tribonacci πάνω από το 100
## TITLE 28: 🏅 Διαγωνισμοί: Τριψήφιος 5ab γραμμένος 99 φορές και πολλαπλάσιο του 91
## TITLE 30: 🔢 Θεωρία Αριθμών: Ακέραιες λύσεις της εξίσωσης x⁶ + 3x³ + 1 = y⁴
## TITLE 33: 🏅 Διαγωνισμοί: Σφαίρα με εμβαδόν και όγκο τετραψήφια πολλαπλάσια του π
## TITLE 34: 🏅 Διαγωνισμοί: Πόσα στυλό μπορεί να αγοράσει η Μάρθα με 31 €;
## TITLE 35: 🏅 Διαγωνισμοί: Ποιο από τα δύο συνεχή κλάσματα είναι μεγαλύτερο;
## TITLE 36: 🏅 Διαγωνισμοί: Το τετράγωνο του αθροίσματος των ψηφίων (AIME 1988)
## TITLE 37: 📐 Θαλής 2000, Γ΄ Γυμνασίου: Ισόπλευρο τρίγωνο και εμβαδόν τραπεζίου
## TITLE 38: 📐 Ευκλείδης 1999, Γ΄ Γυμνασίου: Λόγος εμβαδών δύο τετραγώνων
## TITLE 39: 🏅 Επίπεδο με 2 χρώματα: Δύο ομόχρωμα σημεία σε απόσταση 1
## TITLE 40: 🏅 Διαγωνισμοί: Ισόπλευρο τρίγωνο και τετράγωνο με ίσες περιμέτρους
## TITLE 41: 🧮 Άλγεβρα: Άθροισμα τιμών πολυωνύμου στις ρίζες μιας εξίσωσης (AIME II 2003)
## TITLE 42: 🧮 Άλγεβρα: Κοινοί όροι δύο ακολουθιών τύπου Fibonacci
## TITLE 43: 🏅 Διαγωνισμοί: Ποιον από τους επτά αριθμούς δεν χρησιμοποίησε ο Γιάννης;
## TITLE 44: 🏅 Διαγωνισμοί: Χωρισμός των αριθμών 1 έως 12 σε ομάδες
## TITLE 45: 🏅 Διαγωνισμοί: 36 καγκουρό με 3 χρώματα
## TITLE 46: 🏅 Διαγωνισμοί: Ποταμός και παραπόταμοι – Τι κλάσμα του νερού φτάνει στο Β;
## TITLE 48: 🏅 Άθροισμα τετραγώνων: Γινόμενο που γράφεται στη μορφή X² + Y²
## TITLE 49: 🧮 Ανισότητες - 97η: Δύο ανισότητες με a² + b² + c² = 1

## DESC
- 25: Ζητείται ο 2011ος μικρότερος αριθμός x > 1 που ικανοποιεί μια τριγωνομετρική εξίσωση με λογαρίθμους.
- 26: Πολυώνυμο 4ου βαθμού μηδενίζεται στο 1 και έχει μέγιστη τιμή 3 στα x = 2 και x = 3. Ζητείται η τιμή P(5).
- 27: Από τον αναδρομικό ορισμό των αριθμών Tribonacci ζητείται ο μικρότερος που ξεπερνά το 100 και είναι πρώτος.
- 28: Ο τριψήφιος αριθμός 5ab γράφεται 99 φορές στη σειρά και προκύπτει πολλαπλάσιο του 91. Ποιος είναι ο αριθμός;
- 29: Κατάλογος των εξεταστικών κέντρων του μαθηματικού διαγωνισμού «Θαλής» της 20ής Οκτωβρίου 2012, ανά νομό, με τα τηλέφωνά τους.
- 30: Να βρεθούν όλα τα ζεύγη ακεραίων (x, y) που ικανοποιούν τη διοφαντική εξίσωση x⁶ + 3x³ + 1 = y⁴.
- 33: Το εμβαδόν και ο όγκος μιας σφαίρας είναι τετραψήφια πολλαπλάσια του π. Ζητείται η ακτίνα της σφαίρας.
- 34: Η Μάρθα ξοδεύει 31 € σε στυλό των 2, 3 και 4 €, με τουλάχιστον ένα από κάθε είδος. Πόσα το πολύ μπορεί να αγοράσει;
- 35: Δύο συνεχή κλάσματα, το ένα έως το 2007 και το άλλο έως το 2006: ποιο από τα δύο είναι μεγαλύτερο;
- 36: Η συνάρτηση f δίνει το τετράγωνο του αθροίσματος των ψηφίων ενός αριθμού. Ζητείται η 1988η επανάληψή της στο 11 (AIME 1988).
- 37: Θέμα του διαγωνισμού «Θαλής» 2000 για τη Γ΄ Γυμνασίου με παράλληλες ευθείες, ισόπλευρο τρίγωνο και εμβαδόν τραπεζίου.
- 38: Θέμα του διαγωνισμού «Ευκλείδης» 1999 για τη Γ΄ Γυμνασίου: ο λόγος των εμβαδών δύο τετραγώνων μέσα σε ένα τρίτο τετράγωνο.
- 39: Τα σημεία του επιπέδου χρωματίζονται με 2 χρώματα. Να αποδειχθεί ότι δύο ομόχρωμα σημεία απέχουν απόσταση 1.
- 40: Ένα ισόπλευρο τρίγωνο και ένα τετράγωνο έχουν ίσες περιμέτρους. Έχουν άραγε και ίσα εμβαδά;
- 41: Ζητείται το άθροισμα των τιμών ενός πολυωνύμου 6ου βαθμού στις τέσσερις ρίζες μιας εξίσωσης (AIME II 2003).
- 42: Δύο ακολουθίες έχουν τον ίδιο αναδρομικό τύπο αλλά διαφορετικούς αρχικούς όρους. Πόσοι ακέραιοι ανήκουν και στις δύο;
- 43: Έξι από επτά ακέραιους αριθμούς μοιράζονται σε δύο ομάδες με ίσα αθροίσματα. Ποιος αριθμός έμεινε εκτός;
- 44: Οι αριθμοί από το 1 έως το 12 χωρίζονται σε ομάδες χωρίς ζεύγη με άθροισμα πολλαπλάσιο του 3. Ποιο είναι το ελάχιστο πλήθος ομάδων;
- 45: Ο Μιχάλης ζωγράφισε 36 καγκουρό με 3 χρώματα. Σε πόσα από αυτά χρησιμοποίησε μόνο ένα χρώμα;
- 46: Ένα ποτάμι χωρίζεται σε παραπόταμους που ξανασυναντιούνται. Ζητείται το κλάσμα του αρχικού νερού που ρέει στο σημείο Β.
- 48: Να αποδειχθεί ότι ένα γινόμενο αθροισμάτων τετραγώνων διαδοχικών ακεραίων γράφεται ως άθροισμα δύο τετραγώνων.
- 49: Για θετικούς a, b, c με άθροισμα τετραγώνων ίσο με 1 ζητείται η απόδειξη δύο ανισοτήτων με τους αντίστροφούς τους.

## UNVERIFIED
- #25: contest source not found (1 web search on the exact equation). The problem itself is correct.
- #38: Ευκλείδης 1999 paper not found (web search «ΑΗΖΕ ΚΛΜΝ», hms.gr search). Statement and figure are consistent; ratio = (s²/4)/(2s²/9) = 9/8.
- #39: the label «3η Ελληνική Μαθηματική Ολυμπιάδα 1986» was not confirmed; ΕΜΕ's SYNDYASTIKH_03.pdf (test01.hms.gr) has the same problem but names no contest or year. Statement true (equilateral triangle of side 1).
- #40: the label «46ος … 1986» was not confirmed (web search). Statement OK: areas are not equal (ratio 0.7698).
- #43: the label «Καγκουρό 2008 11-12» was not confirmed; the Swedish 2008 Student paper has a similar but different problem at no. 9 (−9, 0, −5, 5, −4, −1, −3, paired in twos). Answer -4 is unique.
- #44: the official Kangaroo 2009 Student paper (Austrian copy on profved.com no. 28, Swedish copy on ncm.gu.se no. 23) has this problem with the numbers 1, 2, 3, …, 99 (answer 33). The post has 1–12 (answer 4), also a sound problem and possibly another national version, so nothing was changed.
- #48: in P there is a gap between (3²+4²) and (2011²+2012²); dots («\cdots») were probably lost, but no source was found (1 web search). The statement is true both for the 4 printed factors (90500² + 70425²) and for the full product, so nothing was changed.

## NOTES (no action needed)
- Answers computed: #26 P(5) = -24; #27 149; #30 (0, ±1); #41 6 (official AIME II 2003 Problem 9: same polynomials, answer 6); #45 4 (same data in the Swedish 2008 Student paper, no. 14, where 4 is one of the options); #46 1/2 (same data in the Swedish 2008 Student paper, no. 5).
- #30 is also item iii) of the list post ta13 «Διοφαντικές εξισώσεις (Ι)» (9082696330614124611); a list versus a single problem, so not marked DUP.
