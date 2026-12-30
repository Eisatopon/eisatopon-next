# un10 group A: posts 0–24

## DUP un10#4 7896612404862753713 live 6441441956725391674
KEEP 6441441956725391674, DELETE un10#4 7896612404862753713. Same exercise (pigeon, 80 m, 60 m, 10 m/s, same five choices). The live post is bilingual and has labels; #4 has only a hint of its own. Its hint idea goes with the answer into the kept post, un10_live_A.md, where the broken English half is also completed.

## DUP un10#15 4808619299592647346 live 2745025062278784305
KEEP 2745025062278784305, DELETE un10#15 4808619299592647346. Same riddle (ants on a one-metre stick that turn back when they meet, how long until all have fallen); only the number of ants differs and it plays no part. The live post has hint and answer check.

## DUP un10#16 373509057934660210 live 915296855994129611
KEEP 915296855994129611, DELETE un10#16 373509057934660210. Same riddle with the same numbers (200 m, 100 m, 20 s, 50 s); the live post has hint and answer check.

The three kept posts outside the batch answer 200 (curl). None of their ids is marked in un1–un9 reports. No other duplicates start in this range. Looked at and kept as different: #12 (live 2569023743581192731, 6207352846922874088, 4574743783318317949 have other rooms; #12 has the second question about the fly), #14 (live 318553750382526969 is an L-shaped solid), #17 (live 5323698605145912613, 6002742937974677815 ask for the speed of the river), #20 (live 8218878372773318538 has one walker and another question).

## 0 — infinite fraction 1351
OLD:
```
alt="🧠 Το Κλάσμα-Τέρας: Ποιον Γνωστό Αριθμό Κρύβει;"
```
NEW:
```
alt="Άπειρο κλάσμα που διακλαδίζεται: κάθε αριθμητής και παρονομαστής είναι ένας από τους αριθμούς 1, 3, 5, 1 συν νέο κλάσμα"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
Ας υποθέσουμε ότι το παρακάτω γεωμετρικό μοτίβο ορίζει έναν καλά ορισμένο πραγματικό αριθμό. 
    Αν ναι... τότε είναι σίγουρα ένας <strong>πολύ γνωστός αριθμός</strong>. Μπορείς να μαντέψεις ποιος είναι;
```
NEW:
```
Το παρακάτω κλάσμα συνεχίζεται επ’ άπειρον, τόσο στους αριθμητές όσο και στους παρονομαστές. Η τιμή του είναι ένας <strong>πολύ γνωστός αριθμός</strong>. Ποιος είναι;
```
Evidence: python (un10A_calc.py): the fraction converges: truncations 1.3333, 1.1667, 1.3, 1.2267, 1.2776, … → 1.25992104989487…

OLD:
```
το μοτίβο φαίνεται να αναπαράγεται επ’ άπειρον, με τις στήλες να ακολουθούν την περιοδική ακολουθία:
    <code>1351 1351 1351 1351 1351 ...</code></div>
```
NEW:
```
Σε κάθε στήλη οι ακέραιοι, από πάνω προς τα κάτω, είναι διαδοχικά $1, 3, 5, 1$ και η τετράδα επαναλαμβάνεται:
    <code>1351 1351 1351 ...</code></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Υπάρχουν μόνο τέσσερα είδη όρων, ανάλογα με τη θέση τους στην τετράδα $1, 3, 5, 1$. Τους ονομάζουμε $A, B, \Gamma, \Delta$ και ζητάμε τον $A$. Από το σχήμα: $$A=1+\frac{A}{B},\quad B=3+\frac{\Gamma}{\Delta},$$ $$\Gamma=5+\frac{A}{B},\quad \Delta=1+\frac{\Gamma}{\Delta}.$$</p>
<p style="text-align: justify;">Θέτουμε $r=\dfrac{A}{B}$ και $s=\dfrac{\Gamma}{\Delta}$. Τότε $r(3+s)=1+r$ και $s(1+s)=5+r$, δηλαδή $$r(s+2)=1,\qquad s^2+s=5+r.$$</p>
<p style="text-align: justify;">Με $t=s+1$ η απαλοιφή του $r$ δίνει $t^3=6t+6$. Η μοναδική θετική λύση είναι $t=\sqrt[3]{2}+\sqrt[3]{4}$, γιατί $t^3=2+4+3\cdot 2\cdot t$.</p>
<p style="text-align: justify;">Άρα $$r=\frac{1}{t+1}=\frac{1}{1+\sqrt[3]{2}+\sqrt[3]{4}}=\sqrt[3]{2}-1$$ και $A=1+r=\sqrt[3]{2}\approx 1{,}2599$. Είναι ο αριθμός του Δήλιου προβλήματος, του διπλασιασμού του κύβου.</p>
</details>

```
Evidence: python (un10A_calc.py): limit 1.25992104989487316476721 = ∛2; s³+3s²−3s−11 = 0 is the minimal polynomial of ∛2+∛4−1. In the picture every level reads 1, 3, 5, 1 from top to bottom (checked on an enlarged copy for all five levels).

## 1 — cone rotating about P
OLD:
```
alt="🔁 Περιστροφή Κώνου γύρω από Σημείο: Ποιος Όγκος Σαρώνεται;"
```
NEW:
```
alt="Κώνος πάνω σε οριζόντιο επίπεδο, με το σημείο P στην περιφέρεια της βάσης του και βέλος που δείχνει περιστροφή"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
ακτίνα βάσης r=1cm και ύψος h=3cm
```
NEW:
```
ακτίνα βάσης $r=1$ cm και ύψος $h=3$ cm
```
Evidence: Typesetting of the units.

OLD:
```
πάνω σε μια οριζόντια επίπεδη βάση.
```
NEW:
```
πάνω σε οριζόντιο επίπεδο.
```
Evidence: The word «βάση» was used both for the base of the cone and for the plane.

OLD:
```
Καθώς ο κώνος <b>μετακινείται</b> (χωρίς να σηκώνεται και χωρίς να βγαίνει από τα όρια της βάσης), <b>περιστρέφεται μία πλήρη φορά γύρω από ένα σταθερό σημείο P της βάσης.&nbsp;</b>
```
NEW:
```
Ένα σημείο $P$ της περιφέρειας της βάσης του μένει σταθερό. Ο κώνος γλιστρά πάνω στο επίπεδο, χωρίς να σηκώνεται, και κάνει <b>μία πλήρη περιστροφή γύρω από το $P$</b>.&nbsp;
```
Evidence: The picture shows P on the circumference of the base; the text did not say it, and without it the volume is not determined.

OLD:
```
<b>Ποιος είναι ο όγκος του χώρου που διαγράφει ο κώνος κατά την περιστροφή του γύρω από το σημείο P;</b></div>
```
NEW:
```
<b>Ποιος είναι ο όγκος του χώρου που διαγράφει ο κώνος κατά την περιστροφή του γύρω από το σημείο P;</b></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ο κώνος στρέφεται γύρω από την κατακόρυφη ευθεία που περνά από το $P$. Σε ύψος $z$ η τομή του είναι κυκλικός δίσκος ακτίνας $\rho=1-\dfrac z3$, με κέντρο σε απόσταση $1$ από την ευθεία αυτή.</p>
<p style="text-align: justify;">Σε μία πλήρη περιστροφή ο δίσκος σαρώνει δακτύλιο με ακτίνες $1-\rho$ και $1+\rho$, εμβαδού $$\pi(1+\rho)^2-\pi(1-\rho)^2=4\pi\rho.$$</p>
<p style="text-align: justify;">Ο όγκος είναι $$V=\int_0^3 4\pi\left(1-\frac z3\right)dz=6\pi,$$ περίπου $18{,}85$ cm³.</p>
</details>

```
Evidence: python (un10A_calc.py): integral 6π = 18.8496; Monte Carlo with 400000 points 18.90.

## 2 — cone translated
OLD:
```
alt="🔺 Ο Κώνος σε Κίνηση: Ποιον Όγκο Διαγράφει;"
```
NEW:
```
alt="Κώνος που μετακινείται πρώτα κατακόρυφα προς τα πάνω και ύστερα οριζόντια προς τα δεξιά"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
(κάθετα), και στη συνέχεια
```
NEW:
```
(κατακόρυφα) και στη συνέχεια
```
Evidence: Wording: the movement is vertical, as the picture shows.

OLD:
```
 (οριζόντια), ακολουθώντας μια <strong data-end="372" data-start="334">ευθύγραμμη πορεία συνολικού μήκους</strong>.</p>
```
NEW:
```
 (οριζόντια). Ο άξονάς του μένει πάντα κατακόρυφος.</p>
```
Evidence: The phrase «ευθύγραμμη πορεία συνολικού μήκους» has no meaning: the path has two segments and no length is given.

OLD:
```
που διαγράφεται από τον κώνο κατά τη διάρκεια αυτής της κίνησης;<p></p></div>
```
NEW:
```
που διαγράφεται από τον κώνο κατά τη διάρκεια αυτής της κίνησης;<p></p></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><b>Προς τα πάνω.</b> Η βάση διαγράφει κύλινδρο ακτίνας $4$ και ύψους $10$. Από πάνω του βρίσκεται ο κώνος στην ανώτερη θέση. Μαζί έχουν όγκο $$160\pi+\frac{80\pi}{3}=\frac{560\pi}{3}.$$</p>
<p style="text-align: justify;"><b>Προς τα δεξιά.</b> Σε κάθε ύψος η τομή του κώνου είναι δίσκος ακτίνας $\rho$. Όταν μετακινείται κατά $7$, καλύπτει επιπλέον εμβαδόν $7\cdot 2\rho$. Αθροίζοντας σε όλα τα ύψη βρίσκουμε $7$ φορές το εμβαδόν του τριγώνου της αξονικής τομής: $$7\cdot\frac{8\cdot 5}{2}=140.$$</p>
<p style="text-align: justify;">Τα δύο μέρη δεν επικαλύπτονται, άρα $$V=\frac{560\pi}{3}+140\approx 726{,}4\ \text{cm}^3.$$</p>
</details>

```
Evidence: python (un10A_calc.py): 560π/3 + 140 = 726.4306; Monte Carlo with 400000 points 727.6.

## 3 — ski jump
OLD:
```
alt="Μέγιστη απόσταση προσγείωσης σκιέρ"
```
NEW:
```
alt="Εφαλτήριο σκι και διάγραμμα: η παραβολή y = x²/4 − 2x + 8, το σημείο κοπής και η τροχιά ως το έδαφος"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
(ένα σκιέρ) κυλάει προς τα κάτω σε ένα παραβολικό εφαλτήριο
```
NEW:
```
(ένας σκιέρ) γλιστρά χωρίς τριβή σε ένα παραβολικό εφαλτήριο
```
Evidence: Grammar; the picture says «Friction and resistance [of the] air does not need to be taken into account».

OLD:
```
με αρχική ταχύτητα $v_0 = 0$.
```
NEW:
```
με αρχική ταχύτητα $v_0 = 0$. Η αντίσταση του αέρα δεν λαμβάνεται υπόψη και το έδαφος είναι η ευθεία $y=0$.
```
Evidence: Same sentence of the picture; the landing level is the x-axis in the diagram.

OLD:
```
Το εφαλτήριο μπορεί να κοπεί σε κάποιο σημείο. Nα υπολογιστεί
```
NEW:
```
Το εφαλτήριο μπορεί να κοπεί σε όποιο σημείο θέλουμε· εκεί ο σκιέρ το εγκαταλείπει κατά την εφαπτομένη. Να υπολογιστεί
```
Evidence: Latin N in «Nα»; the picture says «can be cut at some pre-selected point».

OLD:
```
(την αρχή του επιπέδου) μέχρι
```
NEW:
```
(την αρχή των αξόνων) μέχρι
```
Evidence: Term.

OLD:
```
<div style="text-align: justify;">Δηλαδή, να βρούμε την απόσταση που θα διανύσει το σκιέρ μέχρι το σημείο προσγείωσης και να υπολογίσουμε τη μέγιστη τιμή αυτής της απόστασης.</div>
```
NEW:
```

<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω ότι το εφαλτήριο κόβεται στο $x=a$, με $0\lt a\lt 8$. Η πτώση ως εκεί είναι $$H=8-y(a)=\frac{a(8-a)}{4},$$ άρα $v^2=2gH$. Η κλίση της τροχιάς είναι $m=\dfrac{a-4}{2}$.</p>
<p style="text-align: justify;">Σε οριζόντια απόσταση $d$ από το σημείο κοπής το ύψος του σκιέρ είναι $$h(d)=y(a)+md-\frac{(1+m^2)\,d^2}{4H}.$$ Το $g$ απλοποιείται.</p>
<p style="text-align: justify;">Για το σημείο $x=16$, δηλαδή $d=16-a$, οι πράξεις δίνουν $$h=-\frac{5(3a-16)^2}{a(8-a)}\le 0.$$ Άρα ο σκιέρ έχει ήδη φτάσει στο έδαφος σε κάποιο $x\le 16$.</p>
<p style="text-align: justify;">Η ισότητα ισχύει για $a=\dfrac{16}{3}$. Η μέγιστη απόσταση είναι λοιπόν $16$ μονάδες, όταν το εφαλτήριο κοπεί στο σημείο $\left(\dfrac{16}{3},\dfrac{40}{9}\right)$, όπου η κλίση είναι $\dfrac23$.</p>
</details>

```
Evidence: python (un10A_calc.py): numerical maximum over 80000 cuts and root of the derivative: a = 5.33333…, landing x = 16.0, y(a) = 4.4444…, slope 0.6667; sympy: height at x = 16 factors to 5(3a−16)²/(a(a−8)). The deleted sentence spoke of «the distance travelled», which is another quantity.

## 5 — bricks
OLD:
```
alt="Ίσα ίσα να μην πέσει"
```
NEW:
```
alt="Επτά τούβλα το ένα πάνω στο άλλο, κάθε τούβλο μετατοπισμένο προς τα δεξιά· στη βάση σημειώνονται τα σημεία L και M"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
υπάρχουν πανομοιότυπα (ορθογώνια) τούβλα διαστάσεων $1\times2$ στοιβαγμένα με τέτοιο τρόπο ώστε να κρατιούνται μόλις σε ισορροπία&nbsp;
```
NEW:
```
επτά όμοια ορθογώνια τούβλα διαστάσεων $1\times2$ είναι στοιβαγμένα έτσι ώστε κάθε τούβλο να προεξέχει από το επόμενο όσο γίνεται περισσότερο, χωρίς να πέφτει η στοίβα. Το $L$ είναι το δεξί άκρο του κάτω τούβλου και το $M$ το δεξί άκρο του τούβλου που πατά πάνω του.
```
Evidence: The picture has seven bricks; L and M were not explained. Pixel check: brick width 2 ↔ 325 px, LM ↔ 27 px, ratio 0.166.

OLD:
```
Ποια είναι η απόσταση $LM$;</div>
```
NEW:
```
Ποια είναι η απόσταση $LM$;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Αριθμούμε τα τούβλα από πάνω. Τα $k$ επάνω τούβλα ισορροπούν οριακά όταν το κοινό τους κέντρο βάρους βρίσκεται ακριβώς πάνω από το δεξί άκρο του τούβλου $k+1$.</p>
<p style="text-align: justify;">Τα $k-1$ πρώτα έχουν το κέντρο βάρους τους πάνω από το δεξί άκρο του τούβλου $k$. Το ίδιο το τούβλο $k$ έχει το δικό του $1$ μονάδα πιο αριστερά. Άρα το κέντρο βάρους και των $k$ απέχει από το άκρο αυτό $$\frac{(k-1)\cdot 0+1\cdot 1}{k}=\frac1k.$$</p>
<p style="text-align: justify;">Οι προεξοχές είναι λοιπόν $1,\frac12,\frac13,\ldots$ Πάνω από το κάτω τούβλο υπάρχουν έξι, άρα $LM=\dfrac16$.</p>
</details>

```
Evidence: Centre-of-mass computation above; the picture agrees (previous evidence: LM/2 ↔ 27/325, i.e. LM ≈ 0.166).

## 6 — hula hoop
OLD:
```
alt="Χούλα - χουπ"
```
NEW:
```
alt="Σκίτσο: κορίτσι που γυρίζει ένα πολύχρωμο χούλα χουπ γύρω από τη μέση του"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
γύρω από τη μέση της διαμέτρου $\dfrac{3}{4}$ του ποδιού, ενώ δεν μετακινείται
```
NEW:
```
γύρω από τη μέση της, που έχει διάμετρο $\dfrac{3}{4}$ του ποδιού, ενώ η ίδια δεν μετακινείται
```
Evidence: The old wording could be read as «the middle of the diameter».

OLD:
```
Αν οι δύο φίλες της στέκονται στις αντίθετες άκρες της Ειρήνης και την παρακολουθούν και τυχαίνει να βρίσκονται όσο το δυνατόν πιο κοντά της, χωρίς να παρεμποδίζουν το χούλα-χουπ, ποια είναι η απόσταση που έχουν μεταξύ τους οι δύο φίλες;</div>
```
NEW:
```
Δύο φίλες της την παρακολουθούν, η μία απέναντι από την άλλη, με την Ειρήνη ανάμεσά τους. Στέκονται όσο γίνεται πιο κοντά της, χωρίς να τις αγγίζει το χούλα χουπ. Πόσο απέχουν μεταξύ τους οι δύο φίλες;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Το στεφάνι ακουμπά πάντα στη μέση της Ειρήνης. Στην απέναντι πλευρά το πιο μακρινό του σημείο απέχει από το σημείο επαφής $2\dfrac12$ πόδια, δηλαδή μία διάμετρο.</p>
<p style="text-align: justify;">Από το κέντρο της μέσης η μεγαλύτερη απόσταση είναι $$2\tfrac12-\tfrac38=2\tfrac18\ \text{πόδια}.$$ Τόσο απέχει κάθε φίλη από το κέντρο.</p>
<p style="text-align: justify;">Μεταξύ τους απέχουν $2\cdot 2\dfrac18=4\dfrac14$ πόδια.</p>
</details>

```
Evidence: 2·(5/2 − 3/8) = 17/4 (exact fractions).

## 7 — three parallel chords
OLD:
```
alt="Τρεις παράλληλες χορδές"
```
NEW:
```
alt="Λογότυπο με τη λέξη Geo από χρωματιστά γεωμετρικά σχήματα"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
Σε έναν κύκλο υπάρχουν τρεις παράλληλες χορδές μήκους $16, a$, και $b$ αντίστοιχα
```
NEW:
```
Σε έναν κύκλο υπάρχουν τρεις διαφορετικές παράλληλες χορδές με μήκη $16$, $a$ και $b$ αντίστοιχα
```
Evidence: Wording; the chords must be distinct.

OLD:
```
μήκους $16$ και $a$ είναι $2$ μονάδες ενώ
```
NEW:
```
με μήκη $16$ και $a$ είναι $2$ μονάδες, ενώ
```
Evidence: Wording.

OLD:
```
μήκους $16$ και $β$ είναι $22$ μονάδες
```
NEW:
```
με μήκη $16$ και $b$ είναι $22$ μονάδες
```
Evidence: The chord is called b in the first sentence.

OLD:
```
Αν $a = b$, ποια είναι η τιμή του $a$;</span></span></div>
```
NEW:
```
Αν $a = b$, ποια είναι η τιμή του $a$;</span></span></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι χορδές $a$ και $b$ είναι ίσες, παράλληλες και διαφορετικές. Άρα βρίσκονται συμμετρικά ως προς το κέντρο του κύκλου.</p>
<p style="text-align: justify;">Αν η χορδή $16$ ήταν έξω από τη ζώνη ανάμεσά τους, θα απείχε από το κέντρο περισσότερο από αυτές και θα ήταν μικρότερη. Αυτό αποκλείεται, γιατί $a\lt 16$. Βρίσκεται λοιπόν ανάμεσα.</p>
<p style="text-align: justify;">Οι δύο ίσες χορδές απέχουν $2+22=24$, άρα η καθεμία απέχει $12$ από το κέντρο. Η χορδή $16$ απέχει $12-2=10$. Επομένως $$R^2=8^2+10^2=164,$$ $$a=2\sqrt{164-12^2}=4\sqrt5\approx 8{,}94.$$</p>
</details>

```
Evidence: 164 − 144 = 20, 2√20 = 4√5 = 8.94427. Other case: a, b at distance 10 and chord 16 at 12 from the centre gives a² = 4(208−100) = 432 > 256, excluded by a < 16.

## 8 — tan beta
OLD:
```
alt="$εφβ=?$"
```
NEW:
```
alt="Δύο κατακόρυφα τμήματα στα άκρα οριζόντιου τμήματος, με τις γωνίες α, β και γ σημειωμένες"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
Δύο κάθετα τμήματα άνισου μήκους βρίσκονται σε απόσταση μεταξύ τους. Οι γωνίες $α, β$ και $γ$ είναι σημειωμένες στο παρακάτω σχήμα.
```
NEW:
```
Δύο κατακόρυφα τμήματα με άνισα μήκη υψώνονται στα άκρα ενός οριζόντιου τμήματος. Η $α$ είναι η γωνία του οριζόντιου τμήματος με την ευθεία από τη βάση του ψηλού ως την κορυφή του χαμηλού. Η $γ$ είναι η γωνία του ψηλού τμήματος με την ευθεία από την κορυφή του ως τη βάση του χαμηλού. Η $β$ είναι η γωνία που σχηματίζει με την οριζόντια η ευθεία των δύο κορυφών.
```
Evidence: The picture shows two parallel vertical segments; «κάθετα» read as perpendicular to each other. The angles are described as drawn.

OLD:
```
προσδιορίστε την τιμή της $εφβ$.</span></span></div>
```
NEW:
```
προσδιορίστε την τιμή της $εφβ$.</span></span></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $H$ το ψηλό τμήμα, $h$ το χαμηλό και $d$ η οριζόντια απόστασή τους. Από τα ορθογώνια τρίγωνα του σχήματος $$\text{εφ}α=\frac hd=\frac18,\qquad \text{εφ}γ=\frac dH=\frac{11}{2}.$$</p>
<p style="text-align: justify;">Άρα $\dfrac Hd=\dfrac{2}{11}$ και $$\text{εφ}β=\frac{H-h}{d}=\frac{2}{11}-\frac18=\frac{5}{88}.$$</p>
</details>

```
Evidence: python (un10A_calc.py): 2/11 − 1/8 = 5/88.

## 9 — safe paths
OLD:
```
alt="Ασφαλή μονοπάτια"
```
NEW:
```
alt="Τετράγωνο πλέγμα 4×4 με γράμματα στις διασταυρώσεις: το Α κάτω αριστερά, το B πάνω δεξιά και τα P, Q, R, S στο κέντρο"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
Ένα ποντίκι, αρχικά στη θέση $Α$, πρέπει να φτάσει στη θέση $Β$, κινούμενος στον λαβύρινθο.
```
NEW:
```
Ένα ποντίκι, αρχικά στη θέση $Α$, πρέπει να φτάσει στη θέση $Β$, κινούμενο στον λαβύρινθο.
```
Evidence: Gender: το ποντίκι.

OLD:
```
κινηθεί μόνο κάθετα προς τα πάνω ή οριζόντια δεξιά
```
NEW:
```
κινηθεί μόνο κατακόρυφα προς τα πάνω ή οριζόντια προς τα δεξιά
```
Evidence: Wording.

OLD:
```
καθώς όταν το ποντίκι φτάσει στο $R$, το φίδι που σέρνεται θα βρίσκεται στο σημείο $P$).</div>
```
NEW:
```
καθώς όταν το ποντίκι φτάσει στο $R$, το φίδι που σέρνεται θα βρίσκεται στο σημείο $P$).</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Σε κάθε χρονική μονάδα τα δύο ζώα προχωρούν κατά ένα τμήμα. Το φίδι βρίσκεται στα $P, Q, R, S$ τις στιγμές $0, 1, 2, 3$, μετά πάλι στο $P$ τη στιγμή $4$ και στο $Q$ τη στιγμή $5$.</p>
<p style="text-align: justify;">Το ποντίκι φτάνει στο $S$ (αν περάσει από εκεί) τη στιγμή $3$, στο $P$ τη στιγμή $4$ και στο $Q$ τη στιγμή $5$. Και στις τρεις περιπτώσεις βρίσκει το φίδι. Πρέπει λοιπόν να αποφύγει τα $S, P, Q$. Το $R$ είναι ασφαλές, γιατί φτάνει εκεί τη στιγμή $4$.</p>
<p style="text-align: justify;">Τη στιγμή $4$ το ποντίκι βρίσκεται σε μία από τις θέσεις $M, W, R, F$, γιατί το $P$ αποκλείεται:</p>
<p style="text-align: justify;">• από το $W$: $4$ δρόμοι ως εκεί και $4$ από εκεί ως το $Β$, δηλαδή $16$·<br />• από το $M$: $1$·<br />• από το $R$: $1$ (μόνο μέσω $E$ και μετά $G$)·<br />• από το $F$: $1$.</p>
<p style="text-align: justify;">Σύνολο: $16+1+1+1=19$ ασφαλή μονοπάτια.</p>
</details>

```
Evidence: python (un10A_calc.py): simulation of all 70 paths, meeting at a point or crossing on a segment: 19 safe; through W 16, M 1, R 1, F 1.

## 10 — cholesterol
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiddcnYzs_gmq2kOwDeiQ2XCSYllKKprpW1KENjkIJFD_BO1p6KBr68yvAihW_uihRA1Z7R3p4uPAtyMQmYnDASs8iHBjSJhxUSYqzBr3wugGwKgkYKJ-4zZsw2QVFLeOymZlBF4xOrdS_SGuYguSpTGYcpncxkE4Zus6j5xp3-t_toodIArUJJCv3bJNQ/s645/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" data-original-height="606" data-original-width="645" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiddcnYzs_gmq2kOwDeiQ2XCSYllKKprpW1KENjkIJFD_BO1p6KBr68yvAihW_uihRA1Z7R3p4uPAtyMQmYnDASs8iHBjSJhxUSYqzBr3wugGwKgkYKJ-4zZsw2QVFLeOymZlBF4xOrdS_SGuYguSpTGYcpncxkE4Zus6j5xp3-t_toodIArUJJCv3bJNQ/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" alt="Μαθηματική Προσέγγιση για την Ασφαλή Χοληστερίνη"/></a></div>
```
NEW:
```

```
Evidence: AI-made picture with meaningless labels («4.2 o.hz», «LJH.», «CLI», «HD» on a heart); it shows nothing of the text. See IMG 10.

OLD:
```
Μπορούμε να χρησιμοποιήσουμε τον τύπο Friedewald για να υπολογίσουμε την LDL χοληστερίνη χωρίς να χρειαστεί ειδική ανάλυση:
```
NEW:
```
Ο τύπος του Friedewald (1972) εκτιμά την LDL χοληστερίνη από τρεις συνηθισμένες εξετάσεις αίματος, με τιμές σε mg/dL:
```
Evidence: Friedewald, Levy, Fredrickson, Clin Chem 1972;18(6):499-502 (PubMed 4337382): «Estimation of the concentration of low-density lipoprotein cholesterol in plasma, without use of the preparative ultracentrifuge». Wikipedia «Low-density lipoprotein»: k is 0.20 if the quantities are measured in mg/dL.

OLD:
```
Σημείωση: Ο τύπος Friedewald είναι ακριβής μόνο όταν τα τριγλυκερίδια είναι &lt; 400 mg/dL.
```
NEW:
```
Σημείωση: Ο τύπος προϋποθέτει αιμοληψία ύστερα από νηστεία και δεν χρησιμοποιείται όταν τα τριγλυκερίδια ξεπερνούν τα 400 mg/dL.
```
Evidence: Wikipedia «Low-density lipoprotein» (raw): «samples must be obtained after a 12 to 14 h fast and that LDL-C cannot be calculated if plasma triglyceride is > 4.52 mmol/L (400 mg/dL). Even at triglyceride levels of 2.5 to 4.5 mmol/L, this formula is considered inaccurate.» So «ακριβής» was wrong.

OLD:
```
<b>2. Βελτιστοποίηση του Αθηρωματικού Δείκτη</b>
```
NEW:
```
<b>2. Αθηρωματικός Δείκτης</b>
```
Evidence: Nothing is optimised in this section.

OLD:
```
Για την εκτίμηση του καρδιαγγειακού κινδύνου, χρησιμοποιούμε τον αθηρωματικό δείκτη:
```
NEW:
```
Ένας από τους δείκτες που χρησιμοποιούνται σε μελέτες για τον καρδιαγγειακό κίνδυνο είναι ο αθηρωματικός δείκτης (atherogenic coefficient):
```
Evidence: WebSearch result: AC = (TC − HDL-C)/HDL-C in PMC9812546, PMC5526781, PMC11588321; other papers use «atherogenic index» for TC/HDL-C, so the English name is given.

OLD:
```
Όσο χαμηλότερος είναι ο δείκτης, τόσο καλύτερη είναι η καρδιαγγειακή υγεία.
```
NEW:
```
Υψηλότερες τιμές του έχουν συσχετιστεί με μεγαλύτερο κίνδυνο. Μόνος του δεν αρκεί για κανένα συμπέρασμα.
```
Evidence: Softened: PMC13889584 (search excerpt) only says that values above 3 have been associated with cardiovascular risk.

OLD:
```
<div style="text-align: justify;"><b>3. Κίνδυνος Καρδιαγγειακών Νοσημάτων</b></div><div style="text-align: justify;">Ένας πιο σύνθετος δείκτης που συνδυάζει την LDL, την HDL και τα τριγλυκερίδια δίνεται από:</div><div style="text-align: justify;">$\text{Δείκτης Κινδύνου} = $</div><div style="text-align: right;">$=\dfrac{\text{LDL Χοληστερίνη}}{\text{HDL Χοληστερίνη}} + 0.2 \times \ln(\text{Τριγλυκερίδια})$</div>
```
NEW:
```

```
Evidence: WebSearch for «LDL/HDL + 0.2 × ln(triglycerides)» found no source for such an index; the post itself names chatbots as its source. Invented formula for a medical risk: removed.

OLD:
```
<div style="text-align: justify;">Όπου \( \ln \) είναι ο φυσικός λογάριθμος.</div><div style="text-align: justify;">Ο δείκτης αυτός δίνει μια εκτίμηση του κινδύνου καρδιαγγειακών νοσημάτων, με χαμηλότερες τιμές να υποδηλώνουν μικρότερο κίνδυνο.</div><div style="text-align: center;">---</div>
```
NEW:
```

```
Evidence: WebSearch for «LDL/HDL + 0.2 × ln(triglycerides)» found no source for such an index; the post itself names chatbots as its source. Invented formula for a medical risk: removed.

OLD:
```
<div style="text-align: justify;">$\text{Δείκτης Κινδύνου} = $</div><div style="text-align: right;">$=\dfrac{110}{50} + 0.2 \times \ln(150) \approx 2.2 + 0.2 \times 5.01 \approx 3.20$</div><div style="text-align: justify;">Όσο χαμηλότερος είναι ο δείκτης κινδύνου, τόσο μικρότερη η πιθανότητα καρδιαγγειακών νοσημάτων.</div>
```
NEW:
```

```
Evidence: Example of the removed index. The other two results are right: 200 − 50 − 30 = 110 and 150/50 = 3.

OLD:
```
Οι μαθηματικές προσεγγίσεις αυτές παρέχουν ενδείξεις, αλλά δεν αντικαθιστούν την ιατρική αξιολόγηση.
```
NEW:
```
Οι τύποι αυτοί δείχνουν μόνο την αριθμητική πίσω από μια εξέταση αίματος και δεν αντικαθιστούν την ιατρική αξιολόγηση.
```
Evidence: Wording.

OLD:
```
Τα στοιχεία είναι από OpenAI +Grok.
```
NEW:
```
Πηγή του τύπου: W. T. Friedewald, R. I. Levy, D. S. Fredrickson, Clinical Chemistry 18 (1972), 499–502.
```
Evidence: PubMed 4337382: «Clin Chem. 1972 Jun;18(6):499-502. … Friedewald WT, Levy RI, Fredrickson DS.»

OLD:
```
<div style="text-align: right;">$=\text{Ολική Χοληστερίνη} - \text{HDL Χοληστερίνη} - \dfrac{\text{Τριγλυκερίδια}}{5}$</div>
```
NEW:
```
<div style="text-align: right;">$=\text{Ολική Χοληστερίνη} - \text{HDL Χοληστερίνη}$</div><div style="text-align: right;">$- \dfrac{\text{Τριγλυκερίδια}}{5}$</div>
```
Evidence: Layout: the line was 470 px wide, more than a 390 px screen.

OLD:
```
$\text{LDL Χοληστερίνη} =200 - 50 - \dfrac{150}{5} = 110 \text{ mg/dL}$
```
NEW:
```
<div style="text-align: justify;">$\text{LDL Χοληστερίνη} =$</div><div style="text-align: right;">$=200 - 50 - \dfrac{150}{5} = 110 \text{ mg/dL}$</div>
```
Evidence: Layout: the line was 430 px wide.

## 11 — runner and canal
OLD:
```
alt="Δρομέας"
```
NEW:
```
alt="Σχέδιο: δρομέας από το A στο B μέσα από κανάλι πλάτους 1, με αποστάσεις 3 και 4½ από τις όχθες και οριζόντια απόσταση 10"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
και το σημείο $Β$ βρίσκεται $41/2$ μίλια
```
NEW:
```
και το σημείο $Β$ βρίσκεται $4\frac12$ μίλια
```
Evidence: The picture says 4½; «41/2» would be 20.5.

OLD:
```
τρέχει στο κανάλι, κολυμπάει κατευθείαν κατά μήκος του καναλιού και μετά τρέχει στο σημείο $Β$.
```
NEW:
```
τρέχει ως το κανάλι, το διασχίζει κολυμπώντας κάθετα στις όχθες και μετά τρέχει ως το σημείο $Β$.
```
Evidence: «κατά μήκος του καναλιού» means along the canal; the picture shows a straight crossing.

OLD:
```
που μπορεί να τρέξει ένας τέτοιος αγωνιζόμενος δρομέας.
```
NEW:
```
που θα τρέξει ο δρομέας (χωρίς το κολύμπι).
```
Evidence: The swimming mile does not count in the question; otherwise 13.5 is not among the choices.

OLD:
```
(Δ) $12,5$&nbsp; &nbsp; &nbsp; (Ε) $13$</div>
```
NEW:
```
(Δ) $12,5$&nbsp; &nbsp; &nbsp; (Ε) $13$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Το κολύμπι είναι πάντα $1$ μίλι, κάθετα στις όχθες. Αφαιρούμε νοερά το κανάλι και ενώνουμε τις δύο όχθες.</p>
<p style="text-align: justify;">Τότε τα $Α$ και $Β$ απέχουν οριζόντια $10$ μίλια και κατακόρυφα $3+4\frac12=7\frac12$ μίλια. Το τρέξιμο είναι ελάχιστο όταν τα δύο κομμάτια του ανήκουν στην ίδια ευθεία: $$\sqrt{10^2+7{,}5^2}=12{,}5\ \text{μίλια}.$$ Σωστό είναι το (Δ).</p>
</details>

```
Evidence: python (un10A_calc.py): sqrt(100 + 56.25) = 25/2.

## 12 — spider and fly
OLD:
```
alt="Γεωμετρικό πρόβλημα: αράχνη και μύγα σε δωμάτιο 4×6×5, αναδίπλωση τοίχων για ελάχιστη διαδρομή και μέγιστη απομάκρυνση."
```
NEW:
```
alt="Φωτογραφία παλιού εγκαταλειμμένου δωματίου με παράθυρο στον στενό τοίχο και ένα κρεβάτι"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
Μια αράχνη βρίσκεται στον τελικό τοίχο ενός δωματίου διαστάσεων
```
NEW:
```
Μια αράχνη βρίσκεται στον έναν από τους δύο στενούς τοίχους ενός δωματίου διαστάσεων
```
Evidence: «τελικός τοίχος» is a literal translation of «end wall» (the 4×5 wall).

OLD:
```
μπορεί να <strong data-end="1202" data-start="1184">μεγιστοποιήσει</strong> την απόσταση από τη συντομότερη διαδρομή της αράχνης.
```
NEW:
```
μπορεί να κάνει τη συντομότερη διαδρομή της αράχνης <strong data-end="1202" data-start="1184">όσο γίνεται μεγαλύτερη</strong>.
```
Evidence: The old sentence spoke of the distance from the path; meant is the length of the shortest path.

OLD:
```
η νέα μέγιστη απόσταση της από την αράχνη (υπολογισμένη κατά μήκος επιφανειών);</p>
```
NEW:
```
η νέα απόστασή της από την αράχνη (μετρημένη πάνω στις επιφάνειες);</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><b>Συντομότερη διαδρομή.</b> Από το ταβάνι η αράχνη διανύει $1+6+4=11$ m. Αν περάσει από πλαϊνό τοίχο, ξεδιπλώνουμε τους τρεις τοίχους σε ένα επίπεδο. Η οριζόντια απόσταση είναι $2+6+2=10$ m και η υψομετρική διαφορά $4-1=3$ m. Το μήκος είναι $$\sqrt{10^2+3^2}=\sqrt{109}\approx 10{,}44\ \text{m}.$$ Τα άλλα ξεδιπλώματα δίνουν μεγαλύτερα μήκη.</p>
<p style="text-align: justify;"><b>Η μύγα κατεβαίνει κατά $x$ μέτρα.</b> Η διαδρομή από τον πλαϊνό τοίχο γίνεται $\sqrt{100+(3+x)^2}$ και μεγαλώνει. Υπάρχει όμως και η διαδρομή πλαϊνός τοίχος, πάτωμα, τοίχος της μύγας. Στο ανάπτυγμα οι κάθετες πλευρές είναι $9-x$ και $6$, άρα το μήκος της είναι $\sqrt{(9-x)^2+36}$ και μικραίνει.</p>
<p style="text-align: justify;">Το καλύτερο για τη μύγα είναι να γίνουν ίσες: $$100+(3+x)^2=(9-x)^2+36.$$ Προκύπτει $24x=8$, δηλαδή $x=\dfrac13$ m.</p>
<p style="text-align: justify;">Τότε η απόσταση είναι $$\sqrt{100+\frac{100}{9}}=\frac{10\sqrt{10}}{3}\approx 10{,}54\ \text{m}.$$</p>
</details>

```
Evidence: python (un10A_geo.py), all unfoldings over sequences of different faces, tested on Dudeney’s 30×12×12 room (gives 40): start 10.44030650891055 = √109; maximum over 2001 positions of the fly on the vertical line 10.54082 at x = 0.333; 10√10/3 = 10.5409.

## 13 — touch the wall
OLD:
```
alt="Συντομότερη διαδρομή"
```
NEW:
```
alt="Τα σημεία Α και Γ από την ίδια πλευρά ενός τοίχου Β από κόκκινα τούβλα· το Α απέχει περισσότερο από τον τοίχο"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
Ο μικρός Νικόλαο; θέλει
```
NEW:
```
Ο μικρός Νικόλαος θέλει
```
Evidence: Typo.

OLD:
```
να αγγίξει τον τοίχο από τούβλα $Β$ και
```
NEW:
```
να αγγίξει σε κάποιο σημείο τον τοίχο $Β$ από τούβλα και
```
Evidence: B names the wall in the picture; any point of it may be touched.

OLD:
```
Περιγράψτε τη&nbsp; συντομότερη διαδρομή που μπορεί να ακολουθήσει ο Νικόλαος.</div>
```
NEW:
```
Περιγράψτε τη συντομότερη διαδρομή που μπορεί να ακολουθήσει ο Νικόλαος.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Παίρνουμε το συμμετρικό $Γ΄$ του $Γ$ ως προς την ευθεία του τοίχου. Για κάθε σημείο $T$ του τοίχου ισχύει $TΓ=TΓ΄$, άρα το μήκος της διαδρομής είναι $ΑT+TΓ΄$.</p>
<p style="text-align: justify;">Το άθροισμα αυτό γίνεται ελάχιστο όταν τα $Α$, $T$, $Γ΄$ είναι στην ίδια ευθεία. Ο Νικόλαος πρέπει λοιπόν να τρέξει ευθεία ως το σημείο $T$ όπου η $ΑΓ΄$ τέμνει τον τοίχο και από εκεί ευθεία στο $Γ$. Στο σχήμα το σημείο αυτό βρίσκεται πάνω στον τοίχο, προς τη δεξιά του άκρη.</p>
<p style="text-align: justify;">Στο $T$ οι δύο διαδρομές σχηματίζουν ίσες γωνίες με τον τοίχο, όπως μια ακτίνα φωτός που ανακλάται σε καθρέφτη.</p>
</details>

```
Evidence: Reflection principle. Coordinates read from the picture (enlarged): A(778,52), Γ(1121,158), wall face y = 192 from x = 752 to 1149; T has x = 778 + 343·140/174 = 1054, inside the wall.

## 14 — ant and cheese
OLD:
```
alt="Προοπτική απεικόνιση ενός ορθογώνιου παραλληλεπίπεδου σε γαλάζιο φόντο με διαστάσεις 14, 4 και 3. Ένα μικρό μυρμήγκι απεικονίζεται στη δεξιά πλευρά και ένα κομμάτι τυρί στην πάνω αριστερή γωνία, συνοδευόμενα από την ερώτηση για τη συντομότερη απόσταση μεταξύ τους."
```
NEW:
```
alt="Ορθογώνιο παραλληλεπίπεδο μήκους 14 με μυρμήγκι στην τετράγωνη έδρα, 1 από τη δεξιά ακμή και 2 από την κάτω, και τυρί στην απέναντι πάνω αριστερή κορυφή"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
Πάνω σε ένα ορθογώνιο παραλληλεπίπεδο με διαστάσεις <strong>14, 4 και 3</strong> μονάδες, ένα μυρμήγκι βρίσκεται σε μια καθορισμένη θέση στη μία πλευρά του, ενώ ένα κομμάτι τυρί βρίσκεται στην κορυφή της απέναντι ακμής.
```
NEW:
```
Ένα ορθογώνιο παραλληλεπίπεδο έχει μήκος <strong>14</strong> μονάδες, πλάτος <strong>4 + 1 = 5</strong> και ύψος <strong>3 + 2 = 5</strong>. Ένα μυρμήγκι βρίσκεται στην έδρα 5×5, σε απόσταση 1 από τη δεξιά ακμή της και 2 από την κάτω. Ένα κομμάτι τυρί βρίσκεται στην απέναντι έδρα 5×5, στην πάνω κορυφή που ανήκει στην αριστερή πλευρά του στερεού, όπως φαίνεται στο σχήμα.
```
Evidence: In the picture 4 and 1 are the two parts of the width and 3 and 2 the two parts of the height: the ant is 1 from the right edge and 2 above the base. The box is 14×5×5, not 14×4×3.

OLD:
```
για να φτάσει στο τυρί, διασχίζοντας τις επιφάνειες του στερεού.</strong></p>
```
NEW:
```
για να φτάσει στο τυρί, διασχίζοντας τις επιφάνειες του στερεού.</strong></p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ξεδιπλώνουμε τις έδρες σε ένα επίπεδο. Κάθε σειρά εδρών δίνει ένα ευθύγραμμο τμήμα, και κρατάμε το μικρότερο.</p>
<p style="text-align: justify;">• Μόνο από την πάνω έδρα: \(\sqrt{(14+3)^2+4^2}=\sqrt{305}\approx 17{,}46\).<br />• Μόνο από την αριστερή πλαϊνή έδρα: \(\sqrt{(14+4)^2+3^2}=\sqrt{333}\approx 18{,}25\).<br />• Από τη δεξιά πλαϊνή έδρα και μετά από την πάνω: οριζόντια \(1+14=15\), κατακόρυφα \(3+5=8\), άρα \(\sqrt{15^2+8^2}=17\).</p>
<p style="text-align: justify;">Τα υπόλοιπα ξεδιπλώματα δίνουν μεγαλύτερα μήκη. Η συντομότερη διαδρομή έχει μήκος <strong>17</strong> και περνά από τρεις έδρες, πρώτα από την πλευρά που είναι μακριά από το τυρί.</p>
</details>

```
Evidence: python (un10A_geo.py), all unfoldings: geodesic 17.0 through end face → right side → top; √305 = 17.4642; √333 = 18.2483. The straight segment crosses the two edges inside them (at height 2.53 and at length 4.625).

## 17 — life ring
OLD:
```
alt="Ανάντη - κατάντη"
```
NEW:
```
alt="Κόκκινο σωσίβιο που επιπλέει σε γαλαζοπράσινο νερό"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
το καθένα με την ίδια ταχύτητα.&nbsp;
```
NEW:
```
με την ίδια ταχύτητα ως προς το νερό.&nbsp;
```
Evidence: The speed must be relative to the water, otherwise the answer changes.

OLD:
```
Καθώς φεύγουν, ρίχνει κάποιος ένα σωσίβιο στο νερό.
```
NEW:
```
Τη στιγμή που φεύγουν, κάποιος ρίχνει ένα σωσίβιο στο νερό, που παρασύρεται από το ρεύμα.
```
Evidence: Makes the statement precise.

OLD:
```
Ποιο θα φτάσει πρώτο στο σωσίβιο;</div>
```
NEW:
```
Ποιο θα φτάσει πρώτο στο σωσίβιο;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θα φτάσουν ταυτόχρονα.</p>
<p style="text-align: justify;">Το ρεύμα παρασύρει το ίδιο το σωσίβιο και τα δύο πλοία. Για έναν παρατηρητή πάνω στο σωσίβιο το νερό είναι ακίνητο, και τα πλοία απομακρύνονται με την ίδια ταχύτητα $v$ προς αντίθετες κατευθύνσεις.</p>
<p style="text-align: justify;">Ύστερα από μία ώρα απέχουν και τα δύο $v\cdot 1$ από αυτό. Για να γυρίσουν χρειάζονται άλλη μία ώρα.</p>
</details>

```
Evidence: Ground frame with current c: buoy at 2c after 2 h; ships at ±v+c after 1 h, back after another hour at (v+c)+(−v+c) = 2c and (−v+c)+(v+c) = 2c.

## 18 — rowing upstream
OLD:
```
alt="Χρόνος για Ανάντη Πλεύση σε Ποταμό"
```
NEW:
```
alt="Γαλάζιο ποτάμι ανάμεσα σε δάσος με κίτρινα και πράσινα δέντρα, από ψηλά"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
<strong data-end="111" data-start="94">πλάτος 1 mile</strong>. Ο Π<strong data-end="123" data-start="115">ερικλής</strong>&nbsp;χρειάζεται
```
NEW:
```
<strong data-end="111" data-start="94">πλάτος 1 μίλι</strong>. Ο <strong data-end="123" data-start="115">Περικλής</strong>&nbsp;κωπηλατεί με σταθερή ταχύτητα ως προς το νερό και χρειάζεται
```
Evidence: English word; bold inside the name; the assumption of the problem is stated.

OLD:
```
<strong data-end="174" data-start="164">1 mile</strong> <strong data-end="186" data-start="175">κατάντη</strong> με <strong data-end="199" data-start="190">κουπί</strong>, και
```
NEW:
```
<strong data-end="174" data-start="164">1 μίλι</strong> <strong data-end="186" data-start="175">κατάντη</strong> και
```
Evidence: English word.

OLD:
```
<strong data-end="244" data-start="234">1 mile</strong> <strong data-end="255" data-start="245">κάθετα</strong> προς το ρεύμα, μέχρι το
```
NEW:
```
<strong data-end="244" data-start="234">1 μίλι</strong> <strong data-end="255" data-start="245">κάθετα</strong> προς το ρεύμα, μέχρι το ακριβώς
```
Evidence: English word.

OLD:
```
<strong data-end="395" data-start="378">1 mile ανάντη</strong>;
```
NEW:
```
<strong data-end="395" data-start="378">1 μίλι ανάντη</strong>;
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $v$ η ταχύτητα του Περικλή στο νερό και $c$ η ταχύτητα του ρεύματος, σε μίλια ανά λεπτό. Κατάντη ισχύει $v+c=\dfrac1{27}$.</p>
<p style="text-align: justify;">Για να περάσει ακριβώς απέναντι, το ρεύμα εξουδετερώνεται από μια συνιστώσα της ταχύτητάς του. Μένει ταχύτητα $\sqrt{v^2-c^2}=\dfrac1{36}$.</p>
<p style="text-align: justify;">Άρα $$v-c=\frac{v^2-c^2}{v+c}=\frac{27}{36^2}=\frac1{48}.$$ Ανάντη χρειάζεται $48$ λεπτά για $1$ μίλι.</p>
</details>

```
Evidence: python (un10A_calc.py): 1296/27 = 48.

## 19 — three friends and a bike
OLD:
```
alt="Τρεις φίλοι"
```
NEW:
```
alt="Σκίτσο με τρεις φίλους που στέκονται αγκαλιασμένοι από τους ώμους"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
Τρεις φίλοι, ο Αντρέας ο Μάριος και ο Κώστας θα
```
NEW:
```
Τρεις φίλοι, ο Αντρέας, ο Μάριος και ο Κώστας, θα
```
Evidence: Commas.

OLD:
```
Ο Άντρέας και ο Μάριος
```
NEW:
```
Ο Αντρέας και ο Μάριος
```
Evidence: Accent typo.

OLD:
```
υ_Α=1$ km/ℎ
```
NEW:
```
υ_Α=1$ km/h
```
Evidence: The character ℎ (U+210E) instead of the letter h.

OLD:
```
υ_Μ=2$ km/ℎ
```
NEW:
```
υ_Μ=2$ km/h
```
Evidence: Same.

OLD:
```
υ_Κ=&nbsp;8$ km/ℎ
```
NEW:
```
υ_Κ=8$ km/h
```
Evidence: Same; &nbsp; inside the formula.

OLD:
```
<i>(Θεωρούμε ότι οι κινήσεις με τα πόδια και το ποδήλατο γίνονται με σταθερές ταχύτητες σε όλη τη διαδρομή.)</i></div>
```
NEW:
```
<i>(Θεωρούμε ότι οι κινήσεις με τα πόδια και το ποδήλατο γίνονται με σταθερές ταχύτητες σε όλη τη διαδρομή.)</i></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω ότι ο Κώστας αφήνει τον Αντρέα στο $x$ km και παίρνει τον Μάριο στο $y$ km. Οι χρόνοι των τριών, σε ώρες, είναι:<br />• Αντρέας: $\dfrac x8+(40-x)=\dfrac{320-7x}{8}$<br />• Μάριος: $\dfrac y2+\dfrac{40-y}8=\dfrac{3y+40}{8}$<br />• Κώστας, που διανύει $x+(x-y)+(40-y)$ km: $\dfrac{2x-2y+40}{8}$</p>
<p style="text-align: justify;">Οι χρόνοι είναι ίσοι, άρα $280-7x=3y=2x-2y$. Από εδώ $5y=2x$ και $7x+3y=280$, δηλαδή $$x=\frac{1400}{41},\qquad y=\frac{560}{41}.$$</p>
<p style="text-align: justify;">Ο χρόνος είναι $$\frac{3y+40}{8}=\frac{415}{41}\approx 10{,}12\ \text{ώρες},$$ περίπου $10$ ώρες και $7$ λεπτά.</p>
</details>

```
Evidence: python (un10A_calc.py): T = 415/41, x = 1400/41, y = 560/41; 0.12195 h = 7.3 min. Official solution of ΚΥΜΕ (cdn.b3web.xyz/web/cms/optimizedPagkypriosCGymnasiou-liseis.pdf1672742599.pdf, linked from cms.org.cy, Pancyprian 2022-2023): x = 1400/41, y = 560/41, answer 415/41 hours.

## 20 — two shadows
OLD:
```
alt="Δύο πεζοί που απομακρύνονται από φανοστάτη με τις σκιές τους να εκτείνονται στο δρόμο."
```
NEW:
```
alt="Σκιά ανθρώπου δίπλα σε φανοστάτη, πάνω σε πλακόστρωτο δρόμο"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
 (η προβολή στο έδαφος) 
```
NEW:
```
 (δηλαδή η άκρη της στο έδαφος) 
```
Evidence: The speed asked for is that of the tip of the shadow.

OLD:
```
καθώς περπατούν; Του ψηλότερου ή του κοντύτερου;
```
NEW:
```
καθώς περπατούν; Του ψηλότερου ή του κοντύτερου;
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Πιο γρήγορα κινείται η άκρη της σκιάς του <strong>ψηλότερου</strong>.</p>
<p style="text-align: justify;">Έστω $H$ το ύψος του λαμπτήρα, $h\lt H$ το ύψος του πεζού και $v$ η ταχύτητά του. Αν ο πεζός απέχει $x$ από τον φανοστάτη και η άκρη της σκιάς $s$, τα όμοια τρίγωνα δίνουν $$\frac{s-x}{s}=\frac hH,\quad\text{άρα}\quad s=\frac{H}{H-h}\,x.$$</p>
<p style="text-align: justify;">Η άκρη της σκιάς κινείται με σταθερή ταχύτητα $\dfrac{H}{H-h}\,v$. Όσο μεγαλύτερο είναι το $h$, τόσο μικρότερος είναι ο παρονομαστής και τόσο μεγαλύτερη η ταχύτητα. Για παράδειγμα, με $H=4$ m, ύψος $2$ m δίνει $2v$, ενώ ύψος $1{,}5$ m δίνει $1{,}6v$.</p>
</details>

```
Evidence: Similar triangles; 4/(4−2) = 2, 4/(4−1.5) = 1.6. Same formula as in the live post 8218878372773318538.

## 21 — light nanosecond
OLD:
```
alt="💡 Γνωρίζετε ότι το Φως Ταξιδεύει Ένα Πόδι σε Ένα Νανοδευτερόλεπτο;"
```
NEW:
```
alt="Γαλάζιες δέσμες φωτός που ανοίγουν σαν βεντάλια μπροστά από τον Γαλαξία"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
Στο κενό το φως κινείται με ταχύτητα περίπου:
```
NEW:
```
Στο κενό το φως κινείται με ταχύτητα ακριβώς:
```
Evidence: The value 299 792 458 m/s is exact, by the SI definition of the metre (Wikipedia «Speed of light»).

OLD:
```
Όμως αυτός ο αριθμός είναι τόσο μεγάλος που δύσκολα μπορούμε να τον φανταστούμε.
```
NEW:
```
Η τιμή αυτή είναι ακριβής, γιατί με βάση αυτήν ορίζεται το μέτρο. Είναι όμως τόσο μεγάλη που δύσκολα τη φανταζόμαστε.
```
Evidence: Same source.

OLD:
```
να εξετάσουμε ένα απίστευτα μικρό χρονικό διάστημα:
```
NEW:
```
να εξετάσουμε ένα πολύ μικρό χρονικό διάστημα:
```
Evidence: Hype word.

OLD:
```
0,000000001 \text{ δευτερόλεπτα}
```
NEW:
```
0{,}000000001\ \text{δευτερόλεπτα}
```
Evidence: Decimal comma in LaTeX.

OLD:
```
Μέσα σε αυτόν τον απειροελάχιστο χρόνο, το φως ταξιδεύει περίπου:
```
NEW:
```
Μέσα σε αυτόν τον χρόνο το φως ταξιδεύει περίπου:
```
Evidence: A nanosecond is not infinitesimal.

OLD:
```
δηλαδή σχεδόν <strong>ένα πόδι (foot)</strong>.
```
NEW:
```
δηλαδή σχεδόν <strong>ένα πόδι (foot)</strong>: 29,98 εκατοστά, ενώ το πόδι είναι 30,48 εκατοστά.
```
Evidence: python (un10A_calc.py): 29.9792458 cm; ratio to 30.48 cm 0.98357.

OLD:
```
Το φως είναι απίστευτα γρήγορο.
```
NEW:
```
Το φως είναι πολύ γρήγορο.
```
Evidence: Hype word. The other numbers are right: 299.79 m, 299.79 km, 299792458/40075016.7 = 7.48 turns of the equator.

OLD:
```
ανάμεσα στα άστρα.
</strong>

</p>

</div>


</div>
```
NEW:
```
ανάμεσα στα άστρα.
</strong>

</p>

</div>


</div>
</div>
```
Evidence: The outer div was never closed (div balance +1 before, 0 after).

## 22 — Thoth
OLD:
```
alt="Ένας Γρίφος με Χοάνη, Σχοινί και Κρανίο Κοτόπουλου"
```
NEW:
```
alt="Εικόνα σαν πάπυρος: ο Θωθ δίπλα σε χοάνη πλάτους 1000 ποδιών, με έναν πύργο ankh στο κέντρο και έναν στην άκρη"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
<li>Ο Ahmes δένει τη μία άκρη του σχοινιού στον πύργο της άκρης.</li>
```
NEW:
```
<li>Ο Ahmes δένει τη μία άκρη του σχοινιού στη βάση του πύργου που βρίσκεται στην άκρη της χοάνης.</li>
```
Evidence: Published solution: J. Stevenson, «The Thoth Maneuver» (josmfs.net/wordpress/wp-content/uploads/2020/10/Thoth-Maneuver-200829.pdf), «Pickover’s Solution: Ahmes ties the rope around the base of the ankh tower on the edge of the funnel and then carries the rope on a walk around the funnel’s edge. As he completes half his walk around the circular aperture, the rope begins to wrap around the central ankh … When Ahmes reaches his starting point, he ties the other end of the rope to the ankh on the edge of the funnel. Having created a rope bridge from ankh to ankh, he can pull himself across. The chicken skull serves no purpose.» The solution in the post (skull as a weight, thrown 500 feet through a loop) was invented.

OLD:
```
<li>Χρησιμοποιεί το κρανίο του κοτόπουλου ως βάρος, για να ρίξει την άλλη άκρη πάνω από τα 500
πόδια, στοχεύοντας στον χαρακτηριστικό <strong>βρόχο</strong> στην κορυφή του κεντρικού ankh — το
ίδιο το σχήμα του συμβόλου προσφέρεται ως φυσικό σημείο αγκίστρωσης.</li>
```
NEW:
```
<li>Κρατώντας την άλλη άκρη, περπατά γύρω από το χείλος της χοάνης.</li>
```
Evidence: Published solution: J. Stevenson, «The Thoth Maneuver» (josmfs.net/wordpress/wp-content/uploads/2020/10/Thoth-Maneuver-200829.pdf), «Pickover’s Solution: Ahmes ties the rope around the base of the ankh tower on the edge of the funnel and then carries the rope on a walk around the funnel’s edge. As he completes half his walk around the circular aperture, the rope begins to wrap around the central ankh … When Ahmes reaches his starting point, he ties the other end of the rope to the ankh on the edge of the funnel. Having created a rope bridge from ankh to ankh, he can pull himself across. The chicken skull serves no purpose.» The solution in the post (skull as a weight, thrown 500 feet through a loop) was invented.

OLD:
```
<li>Μόλις το σχοινί περάσει μέσα από τον βρόχο, τραβάει την άκρη πίσω προς τον εαυτό του — το
σχοινί διασχίζει τώρα το κενό <strong>δύο φορές</strong> (πήγαινε-έλα).</li>
```
NEW:
```
<li>Όταν έχει κάνει τον μισό γύρο, βρίσκεται απέναντι από το σημείο εκκίνησης. Το σχοινί περνά πια από το κέντρο και αρχίζει να τυλίγεται γύρω από τον κεντρικό πύργο.</li>
```
Evidence: Published solution: J. Stevenson, «The Thoth Maneuver» (josmfs.net/wordpress/wp-content/uploads/2020/10/Thoth-Maneuver-200829.pdf), «Pickover’s Solution: Ahmes ties the rope around the base of the ankh tower on the edge of the funnel and then carries the rope on a walk around the funnel’s edge. As he completes half his walk around the circular aperture, the rope begins to wrap around the central ankh … When Ahmes reaches his starting point, he ties the other end of the rope to the ankh on the edge of the funnel. Having created a rope bridge from ankh to ankh, he can pull himself across. The chicken skull serves no purpose.» The solution in the post (skull as a weight, thrown 500 feet through a loop) was invented.

OLD:
```
<li>Αυτό απαιτεί \(2\times500=1000\) πόδια σχοινί, συν περίπου \(2\pi\approx6{,}28\) πόδια
επιπλέον για το τύλιγμα γύρω από τους δύο κρίκους — που ταιριάζει ακριβώς με τα δοσμένα
<strong>1.006,28 πόδια</strong>.</li>
```
NEW:
```
<li>Όταν συμπληρώσει τον γύρο, δένει και τη δεύτερη άκρη στον πύργο της άκρης. Το σχοινί πηγαίνει τώρα ως τον κεντρικό πύργο και επιστρέφει. Αυτό θέλει \(2\cdot 500=1000\) πόδια, και το δοσμένο μήκος αφήνει άλλα 6,28 πόδια για το τύλιγμα και τους κόμπους.</li>
```
Evidence: Published solution: J. Stevenson, «The Thoth Maneuver» (josmfs.net/wordpress/wp-content/uploads/2020/10/Thoth-Maneuver-200829.pdf), «Pickover’s Solution: Ahmes ties the rope around the base of the ankh tower on the edge of the funnel and then carries the rope on a walk around the funnel’s edge. As he completes half his walk around the circular aperture, the rope begins to wrap around the central ankh … When Ahmes reaches his starting point, he ties the other end of the rope to the ankh on the edge of the funnel. Having created a rope bridge from ankh to ankh, he can pull himself across. The chicken skull serves no purpose.» The solution in the post (skull as a weight, thrown 500 feet through a loop) was invented. 1006.28 − 1000 = 6.28.

OLD:
```
<li>Με το σχοινί πλέον διπλό και αγκιστρωμένο και στα δύο άκρα, ο Ahmes τραβάει τον εαυτό του
πάνω από το κενό χέρι-χέρι, κρατώντας και τα δύο σκέλη — χωρίς ποτέ να αγγίξει την ολισθηρή
πλαγιά ή το υγρό.</li>
```
NEW:
```
<li>Έτσι έχει φτιάξει μια γέφυρα από σχοινί ανάμεσα στους δύο πύργους. Κρατιέται από αυτήν και περνά πάνω από το κενό ως τον κεντρικό πύργο.</li>
```
Evidence: Published solution: J. Stevenson, «The Thoth Maneuver» (josmfs.net/wordpress/wp-content/uploads/2020/10/Thoth-Maneuver-200829.pdf), «Pickover’s Solution: Ahmes ties the rope around the base of the ankh tower on the edge of the funnel and then carries the rope on a walk around the funnel’s edge. As he completes half his walk around the circular aperture, the rope begins to wrap around the central ankh … When Ahmes reaches his starting point, he ties the other end of the rope to the ankh on the edge of the funnel. Having created a rope bridge from ankh to ankh, he can pull himself across. The chicken skull serves no purpose.» The solution in the post (skull as a weight, thrown 500 feet through a loop) was invented.

OLD:
```
<p>
Αφού το σχοινί μικραίνει ένα πόδι την ώρα, ο Ahmes έχει περίπου <strong>6 ώρες</strong> στη
διάθεσή του πριν το σχοινί γίνει πολύ κοντό για τη διπλή διαδρομή.
</p>
```
NEW:
```
<p>
Πρέπει να βιαστεί: το σχοινί χάνει ένα πόδι την ώρα, άρα έπειτα από λίγο περισσότερο από <strong>6 ώρες</strong> δεν θα φτάνει για τη διπλή απόσταση. Ο γύρος της χοάνης είναι \(1000\pi\approx 3142\) πόδια, δηλαδή λιγότερο από ένα χιλιόμετρο.
</p>
<p>
Το κρανίο του κοτόπουλου δεν χρησιμεύει σε τίποτα· δόθηκε για να μας μπερδέψει.
</p>
```
Evidence: Published solution: J. Stevenson, «The Thoth Maneuver» (josmfs.net/wordpress/wp-content/uploads/2020/10/Thoth-Maneuver-200829.pdf), «Pickover’s Solution: Ahmes ties the rope around the base of the ankh tower on the edge of the funnel and then carries the rope on a walk around the funnel’s edge. As he completes half his walk around the circular aperture, the rope begins to wrap around the central ankh … When Ahmes reaches his starting point, he ties the other end of the rope to the ankh on the edge of the funnel. Having created a rope bridge from ankh to ankh, he can pull himself across. The chicken skull serves no purpose.» The solution in the post (skull as a weight, thrown 500 feet through a loop) was invented. Computation: 6.28 ft at 1 ft/h = 6.28 h; 1000π = 3141.6 ft = 957.6 m.

OLD:
```
Ο γρίφος («The Thoth Maneuver») προέρχεται από το
```
NEW:
```
Ο γρίφος («The Thoth Maneuver») και η λύση του είναι του Clifford A. Pickover, από τη στήλη «Brain Bogglers» του περιοδικού <em>Discover</em> (Μάρτιος 1996, σ. 108). Τον βρήκαμε στο
```
Evidence: Same PDF, reference [1]: «Pickover, Clifford A., “Brain Bogglers: The Thoth Maneuver” Discover, Walt Disney Publ. Group Inc., New York, March 1996. p.108.» The picture carries «1996 Discover magazine».

## 23 — monkey and peaches
OLD:
```
alt="Τα ροδάκινα της μαιμούς"
```
NEW:
```
alt="Ζωγραφιά: μαϊμουδάκι με ψάθινο καπέλο και ένα καλάθι ροδάκινα πάνω σε κλαδί"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
$\dfrac{3}{4}$ από τα ροδάκινα της. Τα
```
NEW:
```
$\dfrac{3}{4}$ από τα ροδάκινά της. Τα
```
Evidence: Accent (ροδάκινά της).

OLD:
```
$\dfrac{7}{11}$ από τα ροδάκινα της. Τα
```
NEW:
```
$\dfrac{7}{11}$ από τα ροδάκινά της. Τα
```
Evidence: Accent (ροδάκινά της).

OLD:
```
$\dfrac{5}{9}$ από τα ροδάκινα της. Τα
```
NEW:
```
$\dfrac{5}{9}$ από τα ροδάκινά της. Τα
```
Evidence: Accent (ροδάκινά της).

OLD:
```
$\dfrac{2}{7}$ από τα ροδάκινα της. Τα
```
NEW:
```
$\dfrac{2}{7}$ από τα ροδάκινά της. Τα
```
Evidence: Accent (ροδάκινά της).

OLD:
```
$\dfrac{2}{3}$ από τα ροδάκινα της. Τα
```
NEW:
```
$\dfrac{2}{3}$ από τα ροδάκινά της. Τα
```
Evidence: Accent (ροδάκινά της).

OLD:
```
Πόσοι ροδάκινα έμειναν στο τέλος;</div>
```
NEW:
```
Πόσα ροδάκινα της έμειναν στο τέλος;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Κάθε μέρα κρατάμε το κλάσμα και αφαιρούμε το ένα που έφαγε:</p>
<p style="text-align: justify;">$60\cdot\frac34-1=44$<br />$44\cdot\frac7{11}-1=27$<br />$27\cdot\frac59-1=14$<br />$14\cdot\frac27-1=3$<br />$3\cdot\frac23-1=1$</p>
<p style="text-align: justify;">Στο τέλος έμεινε ένα ροδάκινο.</p>
</details>

```
Evidence: python (un10A_calc.py): 44, 27, 14, 3, 1.

## 24 — sun and rain
OLD:
```
alt="Ήλιος - βροχή"
```
NEW:
```
alt="Σκίτσο: ένας ήλιος μισοκρυμμένος πίσω από σύννεφο και ένας ήλιος σε καθαρό ουρανό"
```
Evidence: The picture was viewed; the old alt text was the old title or did not describe it.

OLD:
```
Σε μία περιοχή, κάθε ηλιόλουστη μέρα προηγούνται αμέσως δύο διαδοχικές βροχερές ημέρες. Επίσης, πέντε μέρες μετά από κάθε βροχερή μέρα, είναι άλλη μια βροχερή μέρα. Είναι ηλιόλουστα σήμερα.&nbsp;
```
NEW:
```
Σε μία περιοχή κάθε μέρα είναι ή ηλιόλουστη ή βροχερή. Πριν από κάθε ηλιόλουστη μέρα προηγούνται αμέσως δύο διαδοχικές βροχερές. Επίσης, πέντε μέρες μετά από κάθε βροχερή μέρα είναι πάλι βροχερή μέρα. Σήμερα έχει ήλιο.&nbsp;
```
Evidence: Grammar; the problem needs only two kinds of days.

OLD:
```
<div style="text-align: justify;"><span style="vertical-align: inherit;">(Δ) Δεν μπορούμε να προβλέψουμε ούτε μια μέρα μπροστά&nbsp;</span></div><div style="text-align: justify;"><br /></div>
```
NEW:
```
<div style="text-align: justify;"><span style="vertical-align: inherit;">(Δ) Δεν μπορούμε να προβλέψουμε ούτε μια μέρα μπροστά&nbsp;</span></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><b>Αύριο και μεθαύριο:</b> βροχή. Μια ηλιόλουστη μέρα χρειάζεται πριν της δύο βροχερές, ενώ σήμερα έχει ήλιο.</p>
<p style="text-align: justify;"><b>Τρίτη και τέταρτη μέρα:</b> βροχή. Προχθές και χθες έβρεξε, αφού σήμερα έχει ήλιο. Πέντε μέρες μετά από αυτές είναι η τρίτη και η τέταρτη μέρα από σήμερα.</p>
<p style="text-align: justify;"><b>Πέμπτη μέρα:</b> δεν ξέρουμε. Ο καιρός μπορεί να επαναλαμβάνεται ανά πέντε μέρες (ήλιος και τέσσερις βροχές) ή να βρέχει συνέχεια από αύριο. Και οι δύο περιπτώσεις τηρούν τους κανόνες.</p>
<p style="text-align: justify;">Άρα προβλέπουμε με βεβαιότητα $4$ ημέρες, απάντηση (Γ).</p>
</details>

```
Evidence: python (un10A_calc.py): all sequences from day −10 to day 11 that satisfy the rules and have sun on day 0: days 1–4 always rain, day 5 both possible.

OLD:
```
Για πόσες μέρες το πολύ μπορούμε να προβλέψουμε τον καιρό με βεβαιότητα;
```
NEW:
```
Για πόσες συνεχόμενες μέρες, αρχίζοντας από αύριο, μπορούμε να προβλέψουμε τον καιρό με βεβαιότητα;
```
Evidence: Without «consecutive» the answer is not one of the choices: day 6 is also certain (rain on day 1), only day 5 is not.

## TITLE 0: Άπειρο κλάσμα με τους αριθμούς 1, 3, 5, 1 σε κάθε βαθμίδα: Ποιος γνωστός αριθμός είναι;
## TITLE 1: Κώνος που στρέφεται γύρω από σημείο της βάσης του: Πόσο όγκο σαρώνει;
## TITLE 2: Κώνος που μετακινείται 10 cm πάνω και 7 cm δεξιά: Πόσος είναι ο όγκος που διαγράφει;
## TITLE 3: Σκιέρ σε παραβολικό εφαλτήριο y = x²/4 − 2x + 8: Πόσο μακριά μπορεί να προσγειωθεί;
## TITLE 5: Επτά τούβλα 1×2 σε οριακή ισορροπία: Πόσο προεξέχει το δεύτερο από κάτω;
## TITLE 6: Χούλα χουπ γύρω από τη μέση: Πόσο απέχουν οι δύο φίλες που παρακολουθούν;
## TITLE 7: Τρεις παράλληλες χορδές κύκλου, μία με μήκος 16 και δύο ίσες: Πόσο είναι οι ίσες;
## TITLE 8: Δύο κατακόρυφα τμήματα με εφα = 1/8 και εφγ = 11/2: Πόσο είναι η εφβ;
## TITLE 9: Ποντίκι και φίδι σε λαβύρινθο 4×4: Πόσες ασφαλείς διαδρομές υπάρχουν από το Α στο Β;
## TITLE 10: LDL χοληστερίνη με τον τύπο του Friedewald και αθηρωματικός δείκτης: Παράδειγμα
## TITLE 11: Δρομέας που διασχίζει κανάλι πλάτους 1 μιλίου: Πόσα μίλια θα τρέξει το λιγότερο;
## TITLE 12: Αράχνη και μύγα σε δωμάτιο 4×6×5 m: Συντομότερη διαδρομή και πόσο να κατέβει η μύγα
## TITLE 13: Από το σπίτι στον τοίχο και μετά στον φίλο: Ποια είναι η συντομότερη διαδρομή;
## TITLE 14: Μυρμήγκι και τυρί σε κουτί 14×5×5: Ποια είναι η συντομότερη διαδρομή στην επιφάνεια;
## TITLE 17: Δύο πλοία, ανάντη και κατάντη, και ένα σωσίβιο στο ποτάμι: Ποιο θα το φτάσει πρώτο;
## TITLE 18: Κωπηλασία σε ποτάμι: 27 λεπτά κατάντη, 36 κάθετα. Πόσα χρειάζονται ανάντη;
## TITLE 19: Τρεις φίλοι και ένα ηλεκτρικό ποδήλατο σε διαδρομή 40 km: Σε πόσες ώρες φτάνουν;
## TITLE 20: Ψηλός και κοντός απομακρύνονται από φανοστάτη: Ποιου η σκιά κινείται πιο γρήγορα;
## TITLE 21: Το φως διανύει περίπου 30 εκατοστά, σχεδόν ένα πόδι, σε ένα νανοδευτερόλεπτο
## TITLE 22: Ο γρίφος του Θωθ: Πώς θα φτάσει ο Ahmes στον κεντρικό πύργο με σχοινί 1.006,28 ποδιών;
## TITLE 23: Η μαϊμού και τα 60 ροδάκινα: Πόσα της μένουν ύστερα από πέντε μέρες;
## TITLE 24: Ήλιος μόνο μετά από δύο βροχερές μέρες: Για πόσες μέρες ξέρουμε σίγουρα τον καιρό;

## IMG 10
AI-made picture with garbled labels («4.2 o.hz», «LJH.», «CLI», «HD» on a heart). REMOVE (done by an edit under ## 10); no replacement is needed.

## IMG 12
The picture is a photo of an old room with a window and a bed; it shows neither the measures nor the unfolded walls that the old alt text promised. KEEP as decoration; alt text corrected.

## UNVERIFIED
- #10: for the removed «Δείκτης Κινδύνου» = LDL/HDL + 0,2·ln(TG) one WebSearch for the exact formula found no source («I couldn't find a source for the exact formula»); the post itself names only chatbots. The definition of the atherogenic coefficient rests on WebSearch excerpts of PMC papers; their full text could not be opened by script.

## NOTES
- #22: the solution in the post was invented; it is replaced by the published solution of Pickover (PDF of the linked page). The link is alive.
- #14: the text said 14, 4, 3; the picture gives a box 14×5×5. The answer 17 comes from a path over three faces, shorter than the two obvious ones.
- #24: the question was made precise («συνεχόμενες μέρες, αρχίζοντας από αύριο»), because day 6 is certain too.
- #1: the position of P (on the circumference of the base) was taken from the picture.
- #3: the diagram in the picture shows one cut (about x = 4,6, landing 14,8), not the best one. No contradiction with the answer.
- #7: the picture is only a «Geo» logo.

## LABELS
- 0: Γρίφοι | Ακολουθίες | Αριθμοί
- 1: Στερεομετρία | Ολοκληρώματα
- 2: Στερεομετρία
- 3: Προβλήματα Φυσικής | Κωνικές τομές | Ανάλυση
- 5: Γρίφοι | Προβλήματα Φυσικής | Ακολουθίες
- 6: Γρίφοι | Κύκλος
- 7: Γεωμετρία | Κύκλος | Πυθαγόρειο θεώρημα
- 8: Τριγωνομετρία | Γεωμετρία
- 9: Συνδυαστική | Γρίφοι
- 10: Μαθηματικά στην Καθημερινότητα | Αριθμητική
- 11: Γρίφοι | Γεωμετρία | Πυθαγόρειο θεώρημα
- 12: Γρίφοι | Στερεομετρία | Πυθαγόρειο θεώρημα
- 13: Γρίφοι | Γεωμετρία
- 14: Γρίφοι | Στερεομετρία | Πυθαγόρειο θεώρημα
- 17: Γρίφοι | Προβλήματα Φυσικής
- 18: Γρίφοι | Προβλήματα Φυσικής | Άλγεβρα
- 19: Μαθηματικοί διαγωνισμοί | Κυπριακή Μαθηματική εταιρεία | Συστήματα
- 20: Γρίφοι | Προβλήματα Φυσικής | Γεωμετρία
- 21: Γνωρίζετε ότι | Φυσική | Αστρονομία
- 22: Γρίφοι
- 23: Γρίφοι | Αριθμητική
- 24: Γρίφοι | Λογική

## DESC
- 0: Κάθε αριθμητής και παρονομαστής ενός άπειρου κλάσματος είναι ένας από τους 1, 3, 5, 1 συν νέο κλάσμα. Ζητείται η τιμή του, με λύση.
- 1: Κώνος με ακτίνα 1 cm και ύψος 3 cm στρέφεται γύρω από σημείο της περιφέρειας της βάσης του. Ζητείται ο όγκος που σαρώνει, με λύση.
- 2: Κώνος με ακτίνα 4 cm και ύψος 5 cm ανεβαίνει 10 cm και μετά κινείται 7 cm δεξιά. Υπολογίζουμε τον όγκο που διαγράφει.
- 3: Σκιέρ ξεκινά από το (0, 8) σε παραβολικό εφαλτήριο χωρίς τριβές. Πού πρέπει να κοπεί το εφαλτήριο για το πιο μακρινό άλμα; Με λύση.
- 5: Επτά όμοια τούβλα προεξέχουν όσο γίνεται περισσότερο το ένα από το άλλο. Ζητείται η προεξοχή στη βάση της στοίβας, με λύση.
- 6: Η Ειρήνη γυρίζει ένα χούλα χουπ διαμέτρου 2½ ποδιών. Πόσο απέχουν δύο φίλες της που στέκονται όσο γίνεται πιο κοντά; Με λύση.
- 7: Τρεις παράλληλες χορδές ενός κύκλου, με γνωστές τις μεταξύ τους αποστάσεις. Η μία έχει μήκος 16 και οι άλλες δύο είναι ίσες.
- 8: Από τις εφαπτομένες δύο γωνιών σε σχήμα με δύο κατακόρυφα τμήματα ζητείται η εφαπτομένη μιας τρίτης γωνίας. Με λύση.
- 9: Ένα ποντίκι ανεβαίνει σε πλέγμα 4×4 ενώ ένα φίδι γυρίζει γύρω από το κεντρικό τετράγωνο. Μετράμε τα ασφαλή μονοπάτια.
- 10: Πώς υπολογίζεται η LDL χοληστερίνη με τον τύπο του Friedewald, πότε δεν ισχύει ο τύπος και τι είναι ο αθηρωματικός δείκτης.
- 11: Ένας δρομέας τρέχει ως το κανάλι, το διασχίζει κάθετα κολυμπώντας και συνεχίζει. Ζητείται το ελάχιστο τρέξιμο, με λύση.
- 12: Αράχνη και μύγα στους απέναντι τοίχους ενός δωματίου: η συντομότερη διαδρομή και πόσο πρέπει να κατέβει η μύγα για να τη μεγαλώσει.
- 13: Ο Νικόλαος πρέπει να αγγίξει τον τοίχο πηγαίνοντας στον φίλο του. Η συντομότερη διαδρομή βρίσκεται με συμμετρία.
- 14: Ένα μυρμήγκι περπατά πάνω σε κουτί 14×5×5 για να φτάσει στο τυρί. Συγκρίνουμε τα ξεδιπλώματα και βρίσκουμε το μικρότερο.
- 17: Δύο πλοία φεύγουν αντίθετα σε ποτάμι και γυρίζουν ύστερα από μία ώρα προς ένα σωσίβιο που παρασύρει το ρεύμα. Με εξήγηση.
- 18: Από τους χρόνους ενός κωπηλάτη κατάντη και κάθετα στο ρεύμα ζητείται ο χρόνος για ένα μίλι ανάντη. Με λύση.
- 19: Πρόβλημα από τον Παγκύπριο Διαγωνισμό του Δεκεμβρίου 2022 για τη Γ΄ Γυμνασίου: τρεις φίλοι, ένα ποδήλατο και 40 km. Με λύση.
- 20: Δύο φίλοι με διαφορετικό ύψος απομακρύνονται από έναν φανοστάτη με την ίδια ταχύτητα. Συγκρίνουμε τις σκιές τους με όμοια τρίγωνα.
- 21: Σε ένα νανοδευτερόλεπτο το φως διανύει 29,98 εκατοστά, λίγο λιγότερο από ένα πόδι. Πόσο διανύει σε 1 μs, 1 ms και 1 s;
- 22: Γρίφος του Clifford Pickover από το περιοδικό Discover: ένας πύργος στο κέντρο μιας χοάνης, ένα σχοινί και ένα κρανίο κοτόπουλου.
- 23: Μια μαϊμού δίνει κάθε μέρα ένα μέρος από τα ροδάκινά της και τρώει ένα. Ξεκινά με 60 και ζητείται πόσα μένουν. Με λύση.
- 24: Δύο κανόνες για ηλιόλουστες και βροχερές μέρες και σήμερα έχει ήλιο. Για πόσες συνεχόμενες μέρες προβλέπεται ο καιρός;
