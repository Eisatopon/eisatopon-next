# un8 group C: posts 50–74

## DUP un8#52 5365968112353155661 live 6077172802628649217
KEEP 6077172802628649217, DELETE un8#52 5365968112353155661. Same figure (line through (4, 3), intercepts α, β) and same question (α − 4)(β − 3). The live post has a concrete title and labels; statement in words and answer for it in un8_live_C.md.

## DUP un8#57 2319177234617325678 live 2774077091359449215
KEEP 2774077091359449215, DELETE un8#57 2319177234617325678. Same formula of Lagrange; the live post has existence, uniqueness, construction and two worked problems, and 3987051941669747825 has a numerical example with 5 points. #57 has no example, and its only picture is defective («Interpoltation», «Lagrane (1366–1813)», a “curve” that is not the graph of a function).

## DUP un8#58 3853699416206459726 live 1866525132761932597
KEEP 1866525132761932597, DELETE un8#58 3853699416206459726. Same episode (van Roomen 1593, Viète, sin 45θ, 23 positive roots). #58 has an AI picture of Henry IV and Viète as real persons, an untraced quotation and no solution. Its one useful item, the equation itself, goes into the kept post (un8_live_C.md).

## DUP un8#59 3262674599183175512 live 4807902626893289576
KEEP 4807902626893289576, DELETE un8#59 3262674599183175512. #59 has only the two formulas as pictures; the kept post has the formula, the cosine form and a proof.

## DUP un8#63 5720538416412738524 live 3947370638641359756
KEEP 3947370638641359756, DELETE un8#63 5720538416412738524. Same theorem of Marden; the kept post is fuller (centroid, second derivative). The history (Siebeck 1864) goes into the kept post (un8_live_C.md).

## DUP un8#64 1521304119996453145 live 7688775201453770691
KEEP 7688775201453770691, DELETE un8#64 1521304119996453145. Same iteration (x + S/x)/2 for square roots with one example (√20 / √51); the method with √75 is also in 4043672107709121472.

## DUP un8#69 7286882162942197497 live 7237395322392840030
KEEP 7237395322392840030, DELETE un8#69 7286882162942197497. Same exercise √(123456787654321/1234321) = 10001 in base n ≥ 9; #69 has an unrelated picture and a broken formula (br inside the denominator). Proof for the kept post in un8_live_C.md.

## DUP un8#70 934288004999384760 live 3129053154260179933
KEEP 3129053154260179933, DELETE un8#70 934288004999384760. #70 has four sentences (1844, first transcendental numbers, the constant); all of it, with the definition and the reason, is in the kept post. The rest is a birthday note («πριν από 216 χρόνια»).

## DUP un8#73 1828263585971373250 live 5672877941740163301
KEEP 5672877941740163301, DELETE un8#73 1828263585971373250. Same subject (six nines at place 762); a third post, 4598272783282466071, has the Hofstadter quotation. Both pictures of #73 are wrong: an AI face presented as Feynman, and a digit table that ends in ten nines («…7211349999 999999»; real digits …721134999999837…). The facts about place 193.034 and 2π go into the kept post (un8_live_C.md).

## DUP un8#74 901697863419803134 live 6267210236730563749
KEEP 6267210236730563749, DELETE un8#74 901697863419803134. The same four equalities 9 9 9 9 = 1, 10, 100, 111; the live post has a hint and the answer.

The ten kept posts outside the batch answer 200 (curl). None of them is named in the un1–un7 reports. No duplicate for 50, 51, 53–56, 60–62, 65–68, 71, 72. #54 resembles the Chuquet problem 1992068087821786690 (16 coins each) but is another text, an entrance examination of 1947 with other numbers: kept.

## 50 — products of 2×2 matrices
OLD:
```
<div style="text-align: justify;">Έστω $A$ και $B$ πίνακες $2 \times 2$ με ακέραια στοιχεία από το $1$ έως το $9$, όπως αυτοί που παρουσιάζονται παρακάτω. Το γινόμενο αυτών των πινάκων εμφανίζει μια ενδιαφέρουσα ιδιότητα.</div>
```
NEW:
```
<div style="text-align: justify;">Έστω $A$ και $B$ πίνακες $2 \times 2$ με ακέραια στοιχεία από το $1$ έως το $9$, όπως αυτοί της εικόνας. Κάθε στοιχείο του γινομένου $AB$ γράφεται με το αντίστοιχο ψηφίο του $A$ και δίπλα του το αντίστοιχο ψηφίο του $B$:</div>
<div>$$\begin{bmatrix}3&amp;4\\8&amp;7\end{bmatrix}\begin{bmatrix}7&amp;2\\4&amp;9\end{bmatrix}=\begin{bmatrix}37&amp;42\\84&amp;79\end{bmatrix}$$</div>
```
Evidence: The post did not say what the property is. python un8C_calc.py: 3·7+4·4 = 37, 3·2+4·9 = 42, 8·7+7·4 = 84, 8·2+7·9 = 79 («image in list True»).

OLD:
```
alt="Μια Ενδιαφέρουσα Ιδιότητα στο Γινόμενο Πινάκων"
```
NEW:
```
alt="Χέρι κρατά κινητό με γινόμενο δύο πινάκων 2×2: Τα στοιχεία του αποτελέσματος έχουν κόκκινο και μπλε ψηφίο"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Πόσα τέτοια ζεύγη υπάρχουν συνολικά;"</div>
```
NEW:
```
Πόσα τέτοια ζεύγη υπάρχουν συνολικά;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η ιδιότητα γράφεται $AB=10A+B$. Αν $I$ είναι ο μοναδιαίος πίνακας, αυτό ισοδυναμεί με $$(A-I)(B-10I)=10I.$$</p>
<p style="text-align: justify;">Άρα ο $A-I$ πρέπει να αντιστρέφεται, και τότε ο $B$ είναι μοναδικός: $B=10I+10(A-I)^{-1}$. Μένει να δούμε για ποιους από τους $9^4=6561$ πίνακες $A$ ο $B$ έχει και αυτός στοιχεία ακέραια από το $1$ έως το $9$. Ο έλεγχος με υπολογιστή δίνει ακριβώς $100$ ζεύγη. Σε $24$ από αυτά είναι $A=B$.</p>
<p style="text-align: justify;">Δύο άλλα παραδείγματα:</p>
<p style="text-align: justify;">$$\begin{bmatrix}5&amp;3\\3&amp;2\end{bmatrix}\begin{bmatrix}8&amp;6\\6&amp;2\end{bmatrix}=\begin{bmatrix}58&amp;36\\36&amp;22\end{bmatrix}$$</p>
<p style="text-align: justify;">$$\begin{bmatrix}2&amp;2\\9&amp;9\end{bmatrix}\begin{bmatrix}2&amp;2\\9&amp;9\end{bmatrix}=\begin{bmatrix}22&amp;22\\99&amp;99\end{bmatrix}$$</p>
</details>
```
Evidence: python: «50 total 100» (direct search over all A and all columns of B) and «method 6393 100 A=B 24» (exact inverse for every A). (A−I)(B−10I) = AB −10A −B +10I. Stray quotation mark removed.

## 51 — x^1·…·x^6 = 8^7
OLD:
```
alt="Υπολογισμός Δύναμης από Γινόμενο Δυνάμεων"
```
NEW:
```
alt="Ζωγραφικός πίνακας: Κορίτσι σε ξύλινη προβλήτα πλέκει στεφάνι από μαργαρίτες δίπλα στο νερό"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Υπολογίστε την τιμή του $x^7$.&nbsp;</div>
```
NEW:
```
Υπολογίστε την τιμή του $x^7$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Είναι $1+2+3+4+5+6=21$, άρα το πρώτο μέλος ισούται με $x^{21}=(x^7)^3$.</p>
<p style="text-align: justify;">Επίσης $8^7=(2^3)^7=(2^7)^3$. Κάθε πραγματικός αριθμός έχει μία μόνο πραγματική κυβική ρίζα, άρα $x^7=2^7=128$ (και $x=2$).</p>
</details>
```
Evidence: python: 128³ = 2097152 = 8⁷.

## 53 — product of mixed numbers
OLD:
```
<div style="text-align: center;">$m \dfrac{6}{7} \times n \dfrac{1}{3}=23$</div>
```
NEW:
```
<div style="text-align: center;">$m \dfrac{6}{7} \times n \dfrac{1}{3}=23$, δηλαδή $\left(m+\dfrac67\right)\left(n+\dfrac13\right)=23$,</div>
```
Evidence: Made precise: next to a letter m the notation could be read as a product.

OLD:
```
Να βρεθεί το άθροισμα $m+n$.</div>
```
NEW:
```
Να βρεθεί το άθροισμα $m+n$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Πολλαπλασιάζουμε με $7\cdot 3=21$ και παίρνουμε $$(7m+6)(3n+1)=483=3\cdot 7\cdot 23.$$</p>
<p style="text-align: justify;">Ο παράγοντας $7m+6$ αφήνει υπόλοιπο $6$ με το $7$. Από τους διαιρέτες $1, 3, 7, 21, 23, 69, 161, 483$ μόνο ο $69$ έχει αυτό το υπόλοιπο. Άρα $7m+6=69$, δηλαδή $m=9$, και $3n+1=7$, δηλαδή $n=2$. Επομένως $m+n=11$.</p>
</details>
```
Evidence: python: only solution for m, n < 100 is (9, 2); 483 mod-7 residues of the divisors 1,3,0,0,2,6,0,0.

OLD:
```
alt="Γινόμενο μικτών"
```
NEW:
```
alt="Διακοσμητική γραμμή"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

## 54 — three games, Icarus School 1947
OLD:
```
<span style="background-color: red; color: white; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;</span>
```
NEW:
```

```
Evidence: Old site banner, empty red part.

OLD:
```
Τρείς παίκτες παίζουν τρείς παρτίδες. Εις την πρώτην χάνει ό πρώτος, τόσα, ώστε διπλασιάζει τά λεπτά των δύο άλλων, εις την δευτέραν χάνει ό δεύτερος τόσα, ώστε διπλασιάζει τά λεπτά τών δύο άλλων, τέλος εις την τρίτην χάνει ό τρίτος τόσα ώστε διπλασιάζει τά λεπτά τών δύο άλλων.&nbsp;</div>
```
NEW:
```
Τρεις παίκτες παίζουν τρεις παρτίδες. Εις την πρώτην χάνει ο πρώτος τόσα, ώστε διπλασιάζει τα λεπτά των δύο άλλων, εις την δευτέραν χάνει ο δεύτερος τόσα, ώστε διπλασιάζει τα λεπτά των δύο άλλων, τέλος εις την τρίτην χάνει ο τρίτος τόσα, ώστε διπλασιάζει τα λεπτά των δύο άλλων.</div>
```
Evidence: Scanning errors in the accents («ό πρώτος», «τά λεπτά», «Τρείς»); wording unchanged.

OLD:
```
Εις τό τέλος τον παιχνιδιού εύρέθησαν μέ 1000 δρχ. έκαστος. Ευρείν τί χρήματα είχε έκαστος έξ αρχής.</div>
```
NEW:
```
Εις το τέλος του παιχνιδιού ευρέθησαν με 1000 δρχ. έκαστος. Ευρείν τι χρήματα είχε έκαστος εξ αρχής.</div>
```
Evidence: Scanning errors («τον παιχνιδιού», «εύρέθησαν μέ», «έξ»).

OLD:
```
<b><span style="color: #0b5394;">Σχολή Ικάρων 1947&nbsp;</span></b></div>
```
NEW:
```
<b><span style="color: #0b5394;">Σχολή Ικάρων 1947</span></b></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Πηγαίνουμε από το τέλος προς την αρχή. Πριν από κάθε παρτίδα οι δύο κερδισμένοι είχαν τα μισά και ο χαμένος είχε επιπλέον όσα τους έδωσε. Το σύνολο είναι πάντα $3000$ δρχ.</p>
<p style="text-align: justify;">Πριν από την τρίτη παρτίδα: $500,\ 500,\ 2000$.<br />Πριν από τη δεύτερη: $250,\ 1750,\ 1000$.<br />Πριν από την πρώτη: $1625,\ 875,\ 500$.</p>
<p style="text-align: justify;">Άρα ο πρώτος είχε $1625$, ο δεύτερος $875$ και ο τρίτος $500$ δρχ.</p>
</details>
```
Evidence: python: backwards 500/500/2000, 250/1750/1000, 1625/875/500; played forwards it gives 1000/1000/1000.

OLD:
```
alt="Τρεις παρτίδες"
```
NEW:
```
alt="Νομίσματα της δραχμής, στο κέντρο το κατοστάρικο με τον Μέγα Αλέξανδρο"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
&nbsp;Διασκεδαστικά Μαθηματ</span>
```
NEW:
```
</span>
```
Evidence: Old site banner with the former address of the blog, removed piece by piece.

OLD:
```
<span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span>
```
NEW:
```

```
Evidence: Same banner.

OLD:
```
<span style="color: #f3f3f3;">&nbsp;www</span>
```
NEW:
```

```
Evidence: Same banner.

OLD:
```
.eisatopon.blogspot.com &nbsp; &nbsp;&nbsp;
```
NEW:
```

```
Evidence: Same banner.

## 55 — xy − z = xz − y = yz − x = 1
OLD:
```
</span></span>τέτοιες ώστε
```
NEW:
```
</span></span> τέτοιες ώστε
```
Evidence: Missing space.

OLD:
```
alt="🧩 Τρεις Αριθμοί, Τρεις Εξισώσεις, Μία Σταθερά"
```
NEW:
```
alt="Ζωγραφικός πίνακας: Μπλε και κίτρινο σπίτι με δέντρο, μπροστά σε χωράφι και βουνά"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
\end{cases}</div></span>
```
NEW:
```
\end{cases}</div></span>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Αφαιρούμε τη δεύτερη εξίσωση από την πρώτη: $x(y-z)+(y-z)=0$, δηλαδή $(x+1)(y-z)=0$.</p>
<p style="text-align: justify;">Αν $x=-1$, η πρώτη δίνει $y+z=-1$ και η τρίτη $yz=0$. Προκύπτουν οι τριάδες $(-1,0,-1)$ και $(-1,-1,0)$.</p>
<p style="text-align: justify;">Αν $y=z$, έχουμε $xy=y+1$ και $y^2=x+1$. Με αντικατάσταση $x=y^2-1$ βρίσκουμε $$y^3-2y-1=(y+1)(y^2-y-1)=0.$$ Για $y=-1$ είναι $x=0$. Για $y^2=y+1$ είναι $x=y$.</p>
<p style="text-align: justify;">Οι λύσεις είναι πέντε: $(0,-1,-1)$, $(-1,0,-1)$, $(-1,-1,0)$ και $x=y=z=\dfrac{1\pm\sqrt5}{2}$.</p>
</details>
```
Evidence: sympy solve: exactly these five solutions («55 …» in un8C_calc.py).

## 56 — a²+b=c², b²+c=a², c²+a=b²
OLD:
```
alt="Τρεις εξισώσεις, ένα γινόμενο: Ποιες τιμές παίρνει το abc;"
```
NEW:
```
alt="Ζωγραφικός πίνακας: Κίτρινη στάμνα με ηλιοτρόπια και άλλα λουλούδια πάνω σε τραπέζι"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Βρείτε όλες τις πιθανές τιμές του $abc$.</div>
```
NEW:
```
Βρείτε όλες τις πιθανές τιμές του $abc$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Προσθέτουμε τις τρεις εξισώσεις και παίρνουμε $a+b+c=0$.</p>
<p style="text-align: justify;">Η πρώτη γράφεται $b=(c-a)(c+a)=-b(c-a)$, δηλαδή $b(c-a+1)=0$. Όμοια βρίσκουμε $c(a-b+1)=0$ και $a(b-c+1)=0$.</p>
<p style="text-align: justify;">Αν κανένας από τους $a,b,c$ δεν ήταν μηδέν, θα ήταν $$(c-a+1)+(a-b+1)+(b-c+1)=0,$$ δηλαδή $3=0$, άτοπο. Άρα κάποιος είναι μηδέν και $abc=0$. Η τιμή αυτή εμφανίζεται πράγματι, π.χ. για $(a,b,c)=(1,-1,0)$ ή $(0,0,0)$.</p>
</details>
```
Evidence: sympy groebner with P = abc: last basis element is P, so abc = 0; (1,−1,0): 1−1=0, 1+0=1, 0+1=1.

## 60 — four cubic graphs
OLD:
```
να βρείτε για καθεμία τη μορφή της
```
NEW:
```
να βρείτε για καθεμία τον τύπο της
```
Evidence: Wording.

OLD:
```
alt="Αναγνωρίζοντας Πολυώνυμα 3ου Βαθμού από τη Γραφική Παράσταση"
```
NEW:
```
alt="Τέσσερις καμπύλες τρίτου βαθμού στο ίδιο σύστημα αξόνων, με τα γράμματα A, B, C και D"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
<li>Γράψτε ένα πολυώνυμο της μορφής

```
NEW:
```
<li>Αν η καμπύλη έχει τρεις πραγματικές ρίζες, μετρημένες με την πολλαπλότητά τους, γράψτε

```
Evidence: Curve C has only one real root, so the general form does not cover it.

OLD:
```
f(x)=a\,(x-r_1)^{m_1}(x-r_2)^{m_2}(x-r_3)^{m_3}\!,
```
NEW:
```
f(x)=a\,(x-r_1)(x-r_2)(x-r_3),
```
Evidence: Simpler and correct also for the triple root of D (the old text allowed only m_i ∈ {1,2} with three factors, sum 3).

OLD:
```
με \(m_1+m_2+m_3=3\) και \(m_i\in\{1,2\}\) όπως υπαγορεύει η γραφική παράσταση.
```
NEW:
```
όπου μια διπλή ρίζα γράφεται δύο φορές και μια τριπλή τρεις.
```
Evidence: See above.

OLD:
```
Χρησιμοποιήστε το \(f(0)\) που δίνεται για κάθε καμπύλη, για να βρείτε τον συντελεστή \(a\).
```
NEW:
```
Χρησιμοποιήστε ένα ακόμη σημείο της καμπύλης, για να βρείτε τον συντελεστή \(a\).
```
Evidence: B passes through (0, 0), so f(0) does not give a.

OLD:
```
<li><strong>A:</strong> Ρίζες: \(x=-3\) (απλή), \(x=-1\) (διπλή).  \(f(0)=-6\).</li>
```
NEW:
```
<li><strong>A:</strong> Ρίζες: \(x=-2\), \(x=-1\), \(x=1\) (απλές). \(f(0)=-2\).</li>
```
Evidence: The data did not belong to the picture. Pixels of the picture (un8C_fit.py): cubic fit of curve A 1, 2, −1, −2, that is x³+2x²−x−2 = (x+2)(x+1)(x−1), median deviation 0.004.

OLD:
```
<li><strong>B:</strong> Ρίζες: \(x=-2\) (διπλή), \(x=3\) (απλή).  \(f(0)=8\).</li>
```
NEW:
```
<li><strong>B:</strong> Ρίζες: \(x=-1\) (διπλή), \(x=0\) (απλή). \(f(1)=4\).</li>
```
Evidence: Pixel fit of curve B: 1, 1.99, 1, 0.01, that is x³+2x²+x = x(x+1)², median deviation 0.003.

OLD:
```
<li><strong>C:</strong> Ρίζες: \(x=-4\) (απλή), \(x=0\) (απλή), \(x=2\) (απλή). \(f(1)=-9\).</li>
```
NEW:
```
<li><strong>C:</strong> Μία μόνο πραγματική ρίζα, ανάμεσα στο \(-1\) και στο \(0\). Ο συντελεστής του \(x^3\) είναι \(1\) και \(f(-1)=-2\), \(f(0)=1\), \(f(1)=4\).</li>
```
Evidence: Pixel fit of curve C: 0.97, −0.03, 2.01, 0.98, that is x³+2x+1 (values −2, 1, 4 at −1, 0, 1), median deviation 0.024.

OLD:
```
<li><strong>D:</strong> Ρίζες: \(x=-1\) (διπλή), \(x=4\) (απλή). \(f(2)=10\).</li>
```
NEW:
```
<li><strong>D:</strong> Ρίζα: \(x=1\) (τριπλή). \(f(0)=-1\).</li>
```
Evidence: Curve D against (x−1)³: median deviation 0.009.

OLD:
```
<p>Ρίζες: \(x=-3\) (απλή), \(x=-1\) (διπλή). Άρα:
```
NEW:
```
<p>Ρίζες: \(x=-2\), \(x=-1\), \(x=1\) (απλές). Άρα:
```
Evidence: Follows the corrected data.

OLD:
```
f_A(x) = a(x+3)(x+1)^2.

```
NEW:
```
f_A(x) = a(x+2)(x+1)(x-1).

```
Evidence: Follows the corrected data.

OLD:
```
Χρησιμοποιούμε το \(f_A(0)=-6\):
```
NEW:
```
Χρησιμοποιούμε το \(f_A(0)=-2\):
```
Evidence: Follows the corrected data.

OLD:
```
-6 = a \cdot 3 \cdot 1^2 \quad\Rightarrow\quad a = -2.
```
NEW:
```
-2 = a \cdot 2 \cdot 1 \cdot (-1) \quad\Rightarrow\quad a = 1.
```
Evidence: 2·1·(−1) = −2.

OLD:
```
\boxed{f_A(x) = -2(x+3)(x+1)^2}.
```
NEW:
```
\boxed{f_A(x) = (x+2)(x+1)(x-1)}.
```
Evidence: Pixel fit of curve A.

OLD:
```
Επαναλάβετε τα ίδια βήματα για τις καμπύλες <strong>B</strong>, <strong>C</strong> και <strong>D</strong>.
```
NEW:
```
Επαναλάβετε τα ίδια βήματα για τις καμπύλες <strong>B</strong> και <strong>D</strong>.
```
Evidence: C needs another way.

OLD:
```
Δουλέψτε από τις δεδομένες ρίζες και στο τέλος βρείτε τον \(a\) από το αντίστοιχο γνωστό σημείο.</p></div>
```
NEW:
```
Για τη <strong>C</strong> γράψτε \(f(x)=x^3+bx^2+cx+d\) και βρείτε τους συντελεστές από τα τρία σημεία.</p></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><strong>B:</strong> \(f(x)=a\,x(x+1)^2\) και \(4=a\cdot1\cdot2^2\), άρα \(a=1\) και \(f_B(x)=x(x+1)^2\).</p>
<p style="text-align: justify;"><strong>C:</strong> Από το \(f(0)=1\) είναι \(d=1\). Από το \(f(1)=4\) είναι \(b+c=2\) και από το \(f(-1)=-2\) είναι \(b-c=-2\). Άρα \(b=0\), \(c=2\) και \(f_C(x)=x^3+2x+1\). Η συνάρτηση είναι γνησίως αύξουσα, γι’ αυτό έχει μία μόνο πραγματική ρίζα.</p>
<p style="text-align: justify;"><strong>D:</strong> \(f(x)=a(x-1)^3\) και \(-1=a(-1)^3\), άρα \(a=1\) και \(f_D(x)=(x-1)^3\).</p>
</details>
```
Evidence: 1+b+c+1=4, −1+b−c+1=−2; all three agree with the pixels of the picture.

## 61 — (x−|x|)²+(y−|y|)²=4
OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
Ποια από τις παρακάτω γραφικές παραστάσεις αποτελεί το σύνολο των λύσεων της εξίσωσης</div>
```
NEW:
```
<div style="text-align: justify;">
Ποια από τις παρακάτω γραφικές παραστάσεις, A έως E, παριστάνει το σύνολο των λύσεων $(x,y)$ της εξίσωσης</div>
```
Evidence: Layout: no text inside div.separator.

OLD:
```
$(χ-  \mid χ \mid )^2+ (ψ-  \mid ψ \mid )^2=4$.</div>
```
NEW:
```
$(x-|x|)^2+(y-|y|)^2=4$;</div>
```
Evidence: The axes in the pictures are x, y; Greek letters inside math.

OLD:
```
alt="Γραφική παράσταη"
```
NEW:
```
alt="Επιλογές A, B, C: Καμπύλη με τόξο κάτω αριστερά, καμπύλη με τόξο πάνω δεξιά, κύκλος ακτίνας 2"
```
Evidence: The picture was viewed; the old alt text only repeated the old title. Typo «παράσταη».

OLD:
```
alt="Γραφική παράσταη - Εικόνα 2"
```
NEW:
```
alt="Επιλογές D και E: Γραμμή με δύο τμήματα και τόξο ακτίνας 2, τεθλασμένη με δύο ημιευθείες"
```
Evidence: The picture was viewed; the old alt text only repeated the old title. Typo «παράσταη».

OLD:
```
</a></div>
</div>

</article>
```
NEW:
```
</a></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Το $x-|x|$ είναι $0$ για $x\ge0$ και $2x$ για $x\lt0$. Το ίδιο ισχύει για το $y$.</p>
<p style="text-align: justify;">Για $x\ge0,\ y\ge0$ η εξίσωση γίνεται $0=4$, χωρίς λύση.<br />Για $x\lt0,\ y\ge0$ γίνεται $4x^2=4$, δηλαδή $x=-1$.<br />Για $x\ge0,\ y\lt0$ γίνεται $y=-1$.<br />Για $x\lt0,\ y\lt0$ γίνεται $x^2+y^2=1$.</p>
<p style="text-align: justify;">Το σύνολο αποτελείται από δύο ημιευθείες και ένα τεταρτοκύκλιο ακτίνας $1$ στο τρίτο τεταρτημόριο. Σωστή είναι η παράσταση A.</p>
</details>
</div>

</article>
```
Evidence: Case check by hand; graph A in the picture has x = −1 above, y = −1 to the right and the arc of radius 1 below left. E has a segment instead of the arc.

## 62 — quadratic with complex coefficients
OLD:
```
alt="Παράσταση εξίσωσης δευτέρου βαθμού με μιγαδικούς συντελεστές στο επίπεδο των μιγαδικών αριθμών"
```
NEW:
```
alt="Μαυροπίνακας με την εξίσωση ax² + bx + c = 0"
```
Evidence: The picture was viewed: a blackboard with the equation, no complex plane.

OLD:
```
Ο κλασικός διακρίνων \(D=b^2-4ac\) δεν έχει νόημα εδώ, αφού
      \( (a+bi)^2 - 4(c+di) \) είναι μιγαδικός και δεν δείχνει τη φύση των ριζών.
```
NEW:
```
Η διακρίνουσα \(D=(a+bi)^2 - 4(c+di)\) είναι εδώ μιγαδικός αριθμός.
      Μηδενίζεται ακριβώς όταν υπάρχει διπλή ρίζα, αλλά δεν έχει πρόσημο και δεν δείχνει αν οι ρίζες είναι πραγματικές.
```
Evidence: «δεν έχει νόημα» is wrong: over ℂ the roots are (−p±√D)/2 with p = a+bi and D = 0 means a double root. Greek term: η διακρίνουσα.

OLD:
```
Αντίστροφα, αν οι ρίζες είναι πραγματικές, τότε από το διαχωρισμό πραγματικού και φανταστικού μέρους
    προκύπτει ότι \(b = d = 0\).
```
NEW:
```
Αντίστροφα, αν οι ρίζες είναι πραγματικές, τότε από τους τύπους του Vieta το άθροισμά τους \(-(a+bi)\)
    και το γινόμενό τους \(c+di\) είναι πραγματικοί αριθμοί, άρα \(b = d = 0\).
```
Evidence: The old argument does not work for a double root (one equation bx+d=0 for one x); Vieta covers both cases.

OLD:
```
Η εξίσωση έχει δύο μιγαδικές ρίζες που <strong>δεν είναι συζυγείς</strong> αν \(b \neq 0\) και \(d^2 - abd + b^2 c \neq 0\).
```
NEW:
```
Η εξίσωση έχει δύο μη πραγματικές ρίζες που <strong>δεν είναι συζυγείς</strong> αν και μόνο αν \(d^2 - abd + b^2 c \neq 0\).
```
Evidence: The case b = 0, d ≠ 0 was missing (x² + i = 0 has the roots ±(1−i)/√2, since (1−i)²/2 = −i). There the expression equals d² ≠ 0, and for b = d = 0 it is 0, so the single condition covers everything.

OLD:
```
Οι προηγούμενες περιπτώσεις (Θεωρήματα 1–3) καλύπτουν όλες τις άλλες δυνατές καταστάσεις.
```
NEW:
```
Αν \(b=0\), η συνθήκη γράφεται \(d \neq 0\). Παράδειγμα είναι η \(x^2+i=0\) με ρίζες \(\pm\frac{1-i}{\sqrt2}\): μια πραγματική ρίζα θα έδινε \(d=0\), ενώ δύο συζυγείς ρίζες θα έδιναν \(b=d=0\).
```
Evidence: See the previous edit; the old sentence was false for b = 0, d ≠ 0.

OLD:
```
τότε καμία ρίζα δεν είναι πραγματική
    και δεν ισχύει η συζυγία.
```
NEW:
```
τότε καμία ρίζα δεν είναι πραγματική
    και οι ρίζες δεν είναι συζυγείς, αφού το άθροισμά τους δεν είναι πραγματικός αριθμός.
    Τα Θεωρήματα 1–3 καλύπτουν όλες τις άλλες περιπτώσεις.
```
Evidence: Reason added: sum −(a+bi) with b ≠ 0.

OLD:
```
<td>\(b \neq 0\) και \(d^2 - abd + b^2 c \neq 0\)</td>
```
NEW:
```
<td>\(d^2 - abd + b^2 c \neq 0\)</td>
```
Evidence: The table claims «αναγκαίες και επαρκείς»; see Theorem 4.

OLD:
```
<td>Μία πραγματική και μία μιγαδική ρίζα</td>
```
NEW:
```
<td>Μία πραγματική και μία μη πραγματική ρίζα</td>
```
Evidence: As in Theorem 3.

OLD:
```
εφαρμόζεται ο κλασικός διακρίνων.
```
NEW:
```
εφαρμόζεται η γνωστή διακρίνουσα.
```
Evidence: Greek term.

## 65 — 2ax² − 5bx + 8b = 0
OLD:
```
alt="$a+b=?$"
```
NEW:
```
alt="Τέσσερις μπαταρίες και η ερώτηση a+b=?"
```
Evidence: Raw LaTeX in the alt text.

OLD:
```
Να βρεθεί το άθροισμα $a+b$;&nbsp;</div>
```
NEW:
```
Να βρεθεί το άθροισμα $a+b$.</div>
```
Evidence: Punctuation.

OLD:
```
Δ) $12$&nbsp; &nbsp; &nbsp; Ε) $15$</div>
```
NEW:
```
Δ) $12$&nbsp; &nbsp; &nbsp; Ε) $15$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Από τους τύπους του Vieta είναι $ab=\dfrac{8b}{2a}=\dfrac{4b}{a}$. Αφού $b\gt0$, παίρνουμε $a^2=4$, άρα $a=2$.</p>
<p style="text-align: justify;">Για το άθροισμα είναι $a+b=\dfrac{5b}{2a}=\dfrac{5b}{4}$, δηλαδή $2+b=\dfrac{5b}{4}$, άρα $b=8$. Επομένως $a+b=10$, επιλογή Γ.</p>
<p style="text-align: justify;">Έλεγχος: η εξίσωση γίνεται $4x^2-40x+64=0$, με ρίζες $2$ και $8$.</p>
</details>
```
Evidence: sympy: solutions (−2, 8/9), (2, 8); only (2, 8) is positive.

## 66 — 37+K, 193+K, 421+K
OLD:
```
alt="▪ $K=?$"
```
NEW:
```
alt="Κόκκινη καρδιά σε σχήμα φρούτου με τη φράση «I LOVE MATH»"
```
Evidence: Raw LaTeX in the alt text.

OLD:
```
είναι όλοι τέλεια τετράγωνα και τετραγωνικές τους ρίζες
```
NEW:
```
είναι όλοι τέλεια τετράγωνα και οι τετραγωνικές τους ρίζες
```
Evidence: Missing article.

OLD:
```
Να βρεθεί ο αριθμός $K$.</div>
```
NEW:
```
Να βρεθεί ο αριθμός $K$.</div>
<div style="clear: both;"></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $x-d,\ x,\ x+d$ οι ρίζες, με $d\gt0$. Αφαιρούμε τα τετράγωνα ανά δύο: $$2xd-d^2=156,\qquad 2xd+d^2=228.$$</p>
<p style="text-align: justify;">Με αφαίρεση βρίσκουμε $2d^2=72$, άρα $d=6$, και μετά $12x=192$, άρα $x=16$. Οι ρίζες είναι $10, 16, 22$ και $K=100-37=63$.</p>
<p style="text-align: justify;">Έλεγχος: $37+63=10^2$, $193+63=16^2$, $421+63=22^2$.</p>
</details>
```
Evidence: python: only K below 100000 with three squares is 63 (10, 16, 22).

## 67 — Luhn algorithm
OLD:
```
είναι μια απλή συνάρτηση ελέγχου αθροίσματος η οποία χρησιμοποιείται ευρέως για έλεγχο ορθότητας αριθμών.&nbsp;</div>
```
NEW:
```
είναι ένας απλός υπολογισμός ψηφίου ελέγχου. Χρησιμοποιείται ευρέως για να εντοπίζονται λάθη στην πληκτρολόγηση αριθμών. Πήρε το όνομά του από τον Hans Peter Luhn της IBM.</div>
```
Evidence: en.wikipedia, Luhn algorithm: «creator: IBM scientist Hans Peter Luhn … is a simple check digit formula used to validate a variety of identification numbers».

OLD:
```
alt="Αλγόριθμος του Λουν"
```
NEW:
```
alt="Πιστωτικές κάρτες η μία πάνω στην άλλη, σε κοντινή λήψη"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Για παράδειγμα χρησιμοποιείται σε έλεγχο ορθότητας αριθμών πιστωτικών καρτών, κώδικες IMEI κινητών αλλά και σε αριθμούς κοινωνικής ασφάλειας στις ΗΠΑ και στον Καναδά.</div>
```
NEW:
```
Χρησιμοποιείται, για παράδειγμα, στους αριθμούς πιστωτικών καρτών, στους κωδικούς IMEI των κινητών, στους αριθμούς κοινωνικής ασφάλισης του Καναδά και στον ελληνικό ΑΜΚΑ.</div>
<div style="text-align: justify;"><b>Πώς ελέγχουμε έναν αριθμό:</b> Ξεκινάμε από το τελευταίο ψηφίο και πηγαίνουμε προς τα αριστερά. Διπλασιάζουμε κάθε δεύτερο ψηφίο, δηλαδή το προτελευταίο, το τέταρτο από το τέλος κ.ο.κ. Αν το διπλάσιο ξεπερνά το $9$, αφαιρούμε $9$. Προσθέτουμε όλα τα ψηφία. Ο αριθμός είναι έγκυρος όταν το άθροισμα διαιρείται με το $10$.</div>
<div style="text-align: justify;"><b>Παράδειγμα:</b> Στον αριθμό $17893729974$ το τελευταίο ψηφίο, το $4$, είναι το ψηφίο ελέγχου. Τα υπόλοιπα, από δεξιά προς τα αριστερά, δίνουν $$5+9+9+2+5+3+9+8+5+1=56.$$ Με το $4$ το άθροισμα γίνεται $60$, άρα ο αριθμός περνά τον έλεγχο.</div>
<div style="text-align: justify;">Ο αλγόριθμος εντοπίζει κάθε λάθος σε ένα ψηφίο και σχεδόν κάθε αντιμετάθεση γειτονικών ψηφίων. Δεν ξεχωρίζει όμως το $09$ από το $90$. Δεν προστατεύει από απάτη, αφού ο καθένας μπορεί να υπολογίσει το ψηφίο ελέγχου.</div>
```
Evidence: Error: the US Social Security number is not checked by Luhn. en.wikipedia, Social Security number: «Unlike many similar numbers, Social Security numbers have no check digit.» Luhn article, Uses: «Credit card numbers … IMEI numbers … Canadian social insurance numbers … Greek Social Security Numbers (ΑΜΚΑ)»; «will detect all single-digit errors, as well as almost all transpositions of adjacent digits. It will not, however, detect transposition of the two-digit sequence 09 to 90». Example: python luhn(1789372997) → sum 56, check digit 4; the article gives «17893729974».

OLD:
```
Διαβάστε περισσότερα »</a>
```
NEW:
```
Περισσότερα στη Βικιπαίδεια</a>
```
Evidence: Concrete link text (link answers 200).

## 68 — AoPS videos, number theory
OLD:
```
>'Multiple' Facts</a></li>
```
NEW:
```
>'Multiple' Facts</a>: ιδιότητες των πολλαπλασίων</li>
```
Evidence: Translation of the English title.

OLD:
```
>Divisibility Rules for 2, 4, 5, and 25</a></li>
```
NEW:
```
>Divisibility Rules for 2, 4, 5, and 25</a>: κριτήρια διαιρετότητας με 2, 4, 5 και 25</li>
```
Evidence: Translation of the English title.

OLD:
```
>Divisibility Rules for 3 and 9</a></li>
```
NEW:
```
>Divisibility Rules for 3 and 9</a>: κριτήρια διαιρετότητας με 3 και 9</li>
```
Evidence: Translation of the English title.

OLD:
```
>How to Tell if a Number is Prime</a></li>
```
NEW:
```
>How to Tell if a Number is Prime</a>: πώς ελέγχουμε αν ένας αριθμός είναι πρώτος</li>
```
Evidence: Translation of the English title.

OLD:
```
>Problem Solving with Prime Factorization</a></li>
```
NEW:
```
>Problem Solving with Prime Factorization</a>: προβλήματα με ανάλυση σε πρώτους παράγοντες</li>
```
Evidence: Translation of the English title.

OLD:
```
>Least Common Multiple</a></li>
```
NEW:
```
>Least Common Multiple</a>: ελάχιστο κοινό πολλαπλάσιο</li>
```
Evidence: Translation of the English title.

OLD:
```
>Least Common Multiple Slick Trick</a></li>
```
NEW:
```
>Least Common Multiple Slick Trick</a>: ένα τέχνασμα για το ΕΚΠ</li>
```
Evidence: Translation of the English title.

OLD:
```
>A Challenging Divisor Problem</a></li>
```
NEW:
```
>A Challenging Divisor Problem</a>: ένα δύσκολο πρόβλημα με διαιρέτες</li>
```
Evidence: Translation of the English title.

OLD:
```
>Greatest Common Divisor</a></li>
```
NEW:
```
>Greatest Common Divisor</a>: μέγιστος κοινός διαιρέτης</li>
```
Evidence: Translation of the English title.

OLD:
```
>LCM Times GCD</a></li>
```
NEW:
```
>LCM Times GCD</a>: ΕΚΠ επί ΜΚΔ</li>
```
Evidence: Translation of the English title.

OLD:
```
Μια διαδρομή στη διαιρετότητα, στους πρώτους αριθμούς και σε βασικά εργαλεία της θεωρίας αριθμών. Οι επιμέρους σύνδεσμοι οδηγούν στα αντίστοιχα βιντεομαθήματα.
```
NEW:
```
Δέκα βιντεομαθήματα του Art of Problem Solving για τη διαιρετότητα, τους πρώτους αριθμούς, το ΕΚΠ και τον ΜΚΔ. Οι σύνδεσμοι οδηγούν στον ιστότοπο του AoPS.
```
Evidence: The list has ten titles on exactly these subjects.

## 71 — Fili, Eudoxus and the real numbers (PDF)
OLD:
```
<span style="background-color: #cc0000; color: white;">&nbsp;Της Χριστίνας Φίλη&nbsp; &nbsp;</span>
```
NEW:
```
<span style="background-color: #cc0000; color: white;">&nbsp;Της Χριστίνας Φίλη&nbsp; &nbsp;</span>
<div style="text-align: justify;"><p>Κείμενο 124 σελίδων της Χριστίνας Φίλη (Ε.Μ.Π.), στα ελληνικά, με ημερομηνία Κέρκυρα, 29 Οκτωβρίου 2010. Στις σελίδες αναγράφεται ο γενικός τίτλος «Οι αρχαιοελληνικές καταβολές των σύγχρονων μαθηματικών». Το κείμενο παρακολουθεί την έννοια του αριθμού από τους Πυθαγορείους ως τον 19ο αιώνα.</p>
<p>Τα κεφάλαια: Η προϊστορία. Οι Πυθαγόρειοι. Η ανακάλυψη των ασυμμέτρων. Η θεώρηση του αριθμού. Η θεωρία των αναλογιών του Ευδόξου (5ο Βιβλίο των <i>Στοιχείων</i>). Το 10ο Βιβλίο των <i>Στοιχείων</i> και η ταξινόμηση των αρρήτων. Η αραβική συμβολή: ο Ομάρ Καγιάμ. Οι δυσκολίες που συνάντησαν οι μαθηματικοί στις μεταγενέστερες εποχές. Οι θεωρίες των πραγματικών αριθμών κατά τον 19ο αιώνα: Méray, Weierstrass, Dedekind, Cantor.</p></div>
```
Evidence: The file was downloaded and read (pdfinfo: 124 pages): title page «ΧΡΙΣΤΙΝΑ ΦΙΛΗ Ε.Μ.Π. Η ΘΕΩΡΙΑ ΤΩΝ ΑΝΑΛΟΓΙΩΝ ΤΟΥ ΕΥΔΟΞΟΥ ΚΑΙ Η ΘΕΩΡΙΑ ΤΩΝ ΠΡΑΓΜΑΤΙΚΩΝ ΑΡΙΘΜΩΝ ΚΑΤΑ ΤΟΝ 19ο ΑΙΩΝΑ», running head «ΟΙ ΑΡΧΑΙΟΕΛΛΗΝΙΚΕΣ ΚΑΤΑΒΟΛΕΣ ΤΩΝ ΣΥΓΧΡΟΝΩΝ ΜΑΘΗΜΑΤΙΚΩΝ», headings 1–9 on pages 1, 3, 8, 25, 29, 40, 50, 58, 85, last page «ΚΕΡΚΥΡΑ 29 ΟΚΤΩΒΡΙΟΥ 2010».

## 72 — Zacharias' chickens
OLD:
```
Ο Ζαχαρίας μέτρησε τα κοτόπουλα του και είχε πάνω από χίλια.
```
NEW:
```
Ο Ζαχαρίας μέτρησε τα κοτόπουλά του και βρήκε πάνω από χίλια.
```
Evidence: Accent and wording.

OLD:
```
Και η Άννα ανέφερε την καταμέτρηση στον Νέστορα. Και ο Ιησούς του Νέστορα ανέφερε την καταμέτρηση στον Κάλλιστο.&nbsp;</div>
```
NEW:
```
Και η Άννα ανέφερε την καταμέτρηση στον Δωρόθεο. Και ο Δωρόθεος ανέφερε την καταμέτρηση στον Κάλλιστο.</div>
```
Evidence: Garbled translation: the second part of the post has Άννα → Δωρόθεος → Κάλλιστος → Ραχήλ; «ο Ιησούς του Νέστορα» has no meaning.

OLD:
```
Και ο Κάλλιστος ανέφερε τον καταμέτρηση στη Ραχήλ.
```
NEW:
```
Και ο Κάλλιστος ανέφερε την καταμέτρηση στη Ραχήλ.
```
Evidence: Typo.

OLD:
```
είχε υπερμετρήσει τα κοτόπουλα του κατά εννέα κοτόπουλα.&nbsp;
```
NEW:
```
είχε μετρήσει εννέα κοτόπουλα παραπάνω από όσα είχε.&nbsp;
```
Evidence: Wording («υπερμετρήσει»).

OLD:
```
τα δύο τελευταία ψηφία της μέτρησης πριν το αναφέρει στον Δωρόθεο.
```
NEW:
```
τα δύο τελευταία ψηφία του αριθμού πριν τον αναφέρει στον Δωρόθεο.
```
Evidence: Agreement.

OLD:
```
αντάλλαξε το πρώτο και το τρίτο ψηφίο του αριθμού που του αναφέρθηκε πριν το αναφέρει στον Κάλλιστο.&nbsp;
```
NEW:
```
αντάλλαξε το πρώτο και το τρίτο ψηφίο (από αριστερά) του αριθμού που του αναφέρθηκε πριν τον αναφέρει στον Κάλλιστο.&nbsp;
```
Evidence: Made precise: counted from the right there is no solution up to 1,000,000 (python: «from right []»).

OLD:
```
διπλασίασε τον αριθμό που του αναφέρθηκε πριν τον αναφέρει στην Ραχήλ.
```
NEW:
```
διπλασίασε τον αριθμό που του αναφέρθηκε πριν τον αναφέρει στη Ραχήλ.
```
Evidence: Final ν.

OLD:
```
alt="Τελικά πέτυχε"
```
NEW:
```
alt="Κότες σε λιβάδι με δέντρα στο βάθος"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Πόσα ήταν τα κοτόπουλα τελικά;</div>
```
NEW:
```
Πόσα ήταν τα κοτόπουλα τελικά;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $\overline{abcd}$ ο τετραψήφιος που βρήκε ο Ζαχαρίας. Η Άννα λέει $\overline{abdc}$ και ο Δωρόθεος $\overline{dbac}$. Ο Κάλλιστος λέει το διπλάσιο, που είναι ο σωστός αριθμός: $$2\cdot\overline{dbac}=\overline{abcd}-9.$$</p>
<p style="text-align: justify;">Το διπλάσιο είναι άρτιο, άρα το $d$ είναι περιττό. Αφού $2\cdot1000d\lt10000$, το $d$ είναι $1$ ή $3$. Από τις τιμές αυτές προκύπτει μία μόνο λύση, $a=2,\ b=0,\ c=6,\ d=1$.</p>
<p style="text-align: justify;">Μέτρησε $2061$, η Άννα είπε $2016$, ο Δωρόθεος $1026$ και ο Κάλλιστος $2052$. Τα κοτόπουλα ήταν $2052=2061-9$. Ο έλεγχος με υπολογιστή ως το $1.000.000$ δεν δίνει άλλη λύση.</p>
</details>
```
Evidence: python un8C_calc.py: «[(2052, 2061, 2016, 1026, 2052)]», the only solution up to 1,000,000.

## TITLE 50: Πίνακες 2×2 με ψηφία: Πότε το γινόμενο AB γράφεται με τα ψηφία τους δίπλα δίπλα;
## TITLE 51: Αν x¹·x²·x³·x⁴·x⁵·x⁶ = 8⁷ για πραγματικό x, πόσο είναι το x⁷;
## TITLE 53: Γινόμενο δύο μικτών αριθμών ίσο με 23: Βρείτε το άθροισμα m + n
## TITLE 54: Τρεις παίκτες, τρεις παρτίδες και 1000 δραχμές στο τέλος (Σχολή Ικάρων 1947)
## TITLE 55: Σύστημα xy − z = xz − y = yz − x = 1: Βρείτε όλες τις πραγματικές λύσεις
## TITLE 56: Αν a² + b = c², b² + c = a² και c² + a = b², ποιες τιμές παίρνει το abc;
## TITLE 60: Πώς βρίσκουμε τον τύπο ενός πολυωνύμου 3ου βαθμού από τη γραφική του παράσταση
## TITLE 61: Ποια γραφική παράσταση έχει η εξίσωση (x − |x|)² + (y − |y|)² = 4;
## TITLE 62: Εξίσωση 2ου βαθμού με μιγαδικούς συντελεστές: Πότε έχει πραγματικές ή συζυγείς ρίζες
## TITLE 65: Η εξίσωση 2ax² − 5bx + 8b = 0 έχει ρίζες τους θετικούς a και b: Πόσο είναι το a + b;
## TITLE 66: Οι 37 + K, 193 + K και 421 + K είναι τέλεια τετράγωνα: Βρείτε τον θετικό ακέραιο K
## TITLE 67: Αλγόριθμος του Luhn: Πώς ελέγχεται ο αριθμός πιστωτικής κάρτας και ο ΑΜΚΑ
## TITLE 68: Βιντεομαθήματα AoPS: Διαιρετότητα, πρώτοι αριθμοί, ΕΚΠ και ΜΚΔ
## TITLE 71: Η θεωρία αναλογιών του Ευδόξου και οι πραγματικοί αριθμοί τον 19ο αιώνα (PDF)
## TITLE 72: Τα κοτόπουλα του Ζαχαρία: Μπερδεμένα ψηφία που δίνουν τον σωστό αριθμό

## UNVERIFIED
none

## NOTES
- 60: the data of the old text (roots −3, −1, f(0) = −6 …) belonged to other polynomials than the four curves of the picture; text, example and answers now follow the picture.
- 68: the ten AoPS links answer 403 to curl (Cloudflare). WebFetch opens external.php?video_id=38 and 45 on the AoPS site: the page frame «Videos» comes, the player needs a browser («Something appears to not have loaded correctly»). The individual videos could therefore not be seen. The ten sister posts of the series (label Video) have the same kind of links and are live, so the post is kept.
- 59: besides the kept 4807902626893289576 the blog has two more posts on the same product, 4615557583958251793 and 5905580140881360413 (outside the job).
- 54: the picture has the watermark of the stock agency 123RF.

## DESC
- 50: Βρείτε ζεύγη πινάκων 2×2 με ψηφία 1–9, στα οποία κάθε στοιχείο του γινομένου σχηματίζεται από τα δύο αντίστοιχα ψηφία.
- 51: Το γινόμενο των δυνάμεων του x με εκθέτες από 1 έως 6 είναι 8⁷. Υπολογίζουμε την έβδομη δύναμη του πραγματικού αριθμού x.
- 53: Δύο μικτοί αριθμοί με ακέραια μέρη m και n έχουν γινόμενο 23. Βρίσκουμε το άθροισμα m + n με παραγοντοποίηση.
- 54: Σε κάθε παρτίδα ο χαμένος διπλασιάζει τα χρήματα των άλλων δύο. Στο τέλος έχουν όλοι 1000 δραχμές. Πόσα είχε ο καθένας στην αρχή;
- 55: Αν αφαιρέσουμε καθέναν από τρεις πραγματικούς αριθμούς από το γινόμενο των άλλων δύο, βρίσκουμε πάντα 1. Ποιες είναι οι τριάδες;
- 56: Σύστημα τριών εξισώσεων με πραγματικούς αριθμούς a, b, c. Ζητούνται όλες οι πιθανές τιμές του γινομένου abc.
- 60: Τέσσερις καμπύλες τρίτου βαθμού: Από τις ρίζες, την πολλαπλότητά τους και ένα ακόμη σημείο βρίσκουμε τον τύπο κάθε πολυωνύμου.
- 61: Πέντε γραφικές παραστάσεις και μία εξίσωση με απόλυτες τιμές. Ποια από τις πέντε παριστάνει το σύνολο των λύσεων;
- 62: Για την εξίσωση x² + (a+bi)x + (c+di) = 0 δίνονται οι συνθήκες για πραγματικές, συζυγείς και μη συζυγείς ρίζες, με πίνακα σύνοψης.
- 65: Οι ρίζες της εξίσωσης 2ax² − 5bx + 8b = 0 είναι οι ίδιοι οι θετικοί αριθμοί a και b. Ζητείται το άθροισμά τους, με πέντε επιλογές.
- 66: Τρεις αριθμοί με τον ίδιο άγνωστο K είναι τέλεια τετράγωνα και οι ρίζες τους σχηματίζουν αριθμητική πρόοδο. Ποιος είναι ο K;
- 67: Πώς λειτουργεί ο αλγόριθμος του Luhn (mod 10), πού χρησιμοποιείται, ένα παράδειγμα με ψηφίο ελέγχου και ποια λάθη εντοπίζει.
- 68: Δέκα βιντεομαθήματα του Art of Problem Solving στα αγγλικά για διαιρετότητα, πρώτους αριθμούς, ΕΚΠ και ΜΚΔ.
- 71: Κείμενο 124 σελίδων της Χριστίνας Φίλη για την έννοια του αριθμού, από τους Πυθαγορείους και τον Εύδοξο ως τον Dedekind και τον Cantor.
- 72: Ένα λάθος στο μέτρημα, δύο αλλαγές ψηφίων και ένας διπλασιασμός οδηγούν τελικά στον σωστό αριθμό. Πόσα είναι τα κοτόπουλα;

## LABELS
- 50: Γραμμική Άλγεβρα | Αριθμοί
- 51: Άλγεβρα | Εξισώσεις
- 53: Διοφαντικές εξισώσεις | Αριθμητική
- 54: Γρίφοι | Αριθμητική
- 55: Συστήματα | Άλγεβρα
- 56: Συστήματα | Άλγεβρα
- 60: Πολυώνυμα | Συναρτήσεις
- 61: Αναλυτική Γεωμετρία | Εξισώσεις
- 62: Μιγαδικοί αριθμοί | Εξισώσεις
- 65: Εξισώσεις | Άλγεβρα
- 66: Θεωρία Αριθμών | Αριθμοί
- 67: Αριθμητική | Μαθηματικά στην Καθημερινότητα
- 68: Video | Θεωρία Αριθμών | Πρώτοι αριθμοί
- 71: Ιστορία των Μαθηματικών | Άρρητοι αριθμοί
- 72: Γρίφοι | Αριθμοί
