## 1 — Κρυπτάριθμος SET + SET + SET + SET = ATE: Ποιο ψηφίο είναι κάθε γράμμα;
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Επειδή το τετραπλάσιο του SET είναι τριψήφιο, το S είναι 1 ή 2. Το E είναι το τελευταίο ψηφίο του 4·T, άρα άρτιο.</p>
<p>Η μοναδική λύση είναι \(182+182+182+182=728\), δηλαδή S = 1, E = 8, T = 2, A = 7.</p>
</details>
</article>
```
Evidence: εξαντλητική αναζήτηση: μία λύση, 4·182 = 728

## 2 — Τέσσερις κρυπτάριθμοι με A, B, C: A + A + A = BA έως ABC + ABC + ABC = BBB
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Κάθε γράμμα αντιστοιχεί σε ένα ψηφίο, διαφορετικά γράμματα σε διαφορετικά ψηφία, και κανένας αριθμός δεν αρχίζει από 0. Να βρεθούν τα ψηφία σε καθεμία από τις τέσσερις προσθέσεις (ανεξάρτητες μεταξύ τους):</div>
<ol start="1">
<li>A + A + A = BA</li>
<li>AB + CB = BBA</li>
<li>AB + AB = BC</li>
<li>ABC + ABC + ABC = BBB</li>
</ol>
<details><summary>Απάντηση</summary>
<ol start="1">
<li>5 + 5 + 5 = 15. Το 3·A τελειώνει σε A, άρα A = 5 (το 0 αποκλείεται).</li>
<li>21 + 91 = 112. Το άθροισμα δύο διψήφιων είναι κάτω από 200, άρα B = 1.</li>
<li>Υπάρχουν πέντε λύσεις και όχι δύο, όπως γράφει η εικόνα: 12 + 12 = 24, 24 + 24 = 48, 25 + 25 = 50, 37 + 37 = 74, 49 + 49 = 98.</li>
<li>148 + 148 + 148 = 444. Το BBB = 111·B διαιρείται με το 3, άρα ABC = 37·B, και μόνο το B = 4 ταιριάζει.</li>
</ol>
<p>Οι 1, 2 και 4 έχουν μοναδική λύση.</p>
</details>
</article>
```
Evidence: επιλυτής: 1, 1, 5, 1 λύσεις (η εικόνα γράφει «2 απαντήσεις» στο 3)

## 3 — Τέσσερις κρυπτάριθμοι με A, B, C: BB + A = ACC έως AB + BC + CA = ABC
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Κάθε γράμμα αντιστοιχεί σε ένα ψηφίο, διαφορετικά γράμματα σε διαφορετικά ψηφία, και κανένας αριθμός δεν αρχίζει από 0. Να βρεθούν τα ψηφία σε καθεμία από τις τέσσερις προσθέσεις (ανεξάρτητες μεταξύ τους):</div>
<ol start="5">
<li>BB + A = ACC</li>
<li>AB + BC = BCB</li>
<li>AAA + BB + A = CAB</li>
<li>AB + BC + CA = ABC</li>
</ol>
<details><summary>Απάντηση</summary>
<ol start="5">
<li>99 + 1 = 100. Διψήφιος συν μονοψήφιος δίνει τριψήφιο μόνο αν αρχίζει από 1, άρα A = 1.</li>
<li>91 + 10 = 101. Στις μονάδες B + C τελειώνει σε B, άρα C = 0· το άθροισμα αρχίζει από 1, άρα B = 1.</li>
<li>555 + 99 + 5 = 659. Στις μονάδες 2·A + B τελειώνει σε B, άρα A = 5.</li>
<li>19 + 98 + 81 = 198. Το αριστερό μέλος είναι 11·(A + B + C), άρα το ABC διαιρείται με το 11.</li>
</ol>
<p>Και οι τέσσερις έχουν μοναδική λύση.</p>
</details>
</article>
```
Evidence: επιλυτής: από μία λύση σε κάθε πρόσθεση

## 5 — Κρυπτάριθμος με πέντε πράξεις A·B = B, C·E = C, B + D = AE: Πόσο κάνει B·C;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Τα γράμματα A, B, C, D, E, F, G παριστάνουν ψηφία από το 1 και πάνω (όχι το 0), και τα AE και FG είναι διψήφιοι αριθμοί. Αν</div>
<div style="text-align: left;">\[
\begin{aligned}
A\cdot B&=B, & C\cdot E&=C,\\
B+D&=\overline{AE}, & D\cdot B&=\overline{FG},\\
F+G&=C,
\end{aligned}
\]</div>
<div style="text-align: left;">πόσο κάνει το B · C;</div>
<details><summary>Απάντηση</summary>
<p>Από τις δύο πρώτες σχέσεις A = 1 και E = 1, άρα B + D = 11. (Η εικόνα δεν απαιτεί διαφορετικά ψηφία για τα A και E.)</p>
<p>Δοκιμάζουμε τα ζεύγη (B, D) με άθροισμα 11: το C είναι το άθροισμα των ψηφίων του γινομένου D · B.</p>
<p>Για B = 3, D = 8 είναι FG = 24, C = 6 και <b>B · C = 18</b>. Για B = 8, D = 3 είναι πάλι C = 6 και <b>B · C = 48</b>.</p>
<p>Αν επιτραπούν κι άλλες συμπτώσεις ψηφίων, το ζεύγος 2 και 9 δίνει FG = 18, C = 9 και B · C = 18 ή 81. Το 4 · 7 = 28 δίνει C = 10 και το 5 · 6 = 30 περιέχει 0, οπότε απορρίπτονται. Τα δεδομένα δεν δίνουν λοιπόν μία μόνο τιμή.</p>
</details>
</article>
```
Evidence: πλήρης έλεγχος 9^7: (B,C,D) = (2,9,9),(3,6,8),(8,6,3),(9,9,2), πάντα A=E=1

## 7 — Κρυπτάριθμος IDEA + CAFE = IDEAS: Βρείτε τα ψηφία και την τιμή της ρίζας
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Αν \[
\begin{array}{r}
\text{IDEA}\\
+\ \text{CAFE}\\
\hline
\text{IDEAS}
\end{array}
\] με διαφορετικά ψηφία στα διαφορετικά γράμματα και πρώτα ψηφία μη μηδενικά, πόσο κάνει</div>
<div style="text-align: left;">\[
\sqrt[S]{\frac{C\times A\times F\times E}{I\times D\times E\times A}}\ ;
\]</div>
<details><summary>Απάντηση</summary>
<p>Το άθροισμα δύο τετραψήφιων είναι κάτω από 20000, άρα I = 1. Στις χιλιάδες το 1 + C (με το κρατούμενο) δίνει 10 ή 11, και αφού το 1 είναι πιασμένο, D = 0.</p>
<p>Η πρόσθεση έχει μοναδική λύση: \(1076+9687=10763\).</p>
<p>Εδώ είναι η παγίδα: επειδή D = 0, ο παρονομαστής I × D × E × A είναι 0, άρα <b>η παράσταση δεν ορίζεται</b>.</p>
</details>
</article>
```
Evidence: επιλυτής: μία λύση, D = 0, παρονομαστής 0

## 8 — Κρυπτάριθμος ABC + DEF + GHI = JJJ: Ποιο ψηφίο είναι υποχρεωτικά το J;
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Τα A έως I και το J είναι δέκα διαφορετικά γράμματα, άρα χρησιμοποιούν όλα τα ψηφία, με άθροισμα 45. Ένας αριθμός αφήνει το ίδιο υπόλοιπο με το 9 όσο το άθροισμα των ψηφίων του, άρα το 45 − J και το 3·J έχουν το ίδιο υπόλοιπο. Επομένως το 4·J διαιρείται με το 9, και αφού J ≠ 0, είναι J = 9.</p>
<p>Ένα παράδειγμα είναι \(150+362+487=999\). Οι λύσεις είναι συνολικά 1080, αφού σε κάθε στήλη τα τρία ψηφία μπορούν να αλλάξουν γραμμή· σε όλες J = 9.</p>
</details>
</article>
```
Evidence: επιλυτής: 1080 λύσεις, σε όλες J = 9

## 9 — Κρυπτάριθμος MATH + ATH + TH + H = XXXT: Πόσο κάνει M + A + T + H;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Αν \[
\begin{array}{r}
\text{MATH}\\
\text{ATH}\\
\text{TH}\\
+\ \text{H}\\
\hline
\text{XXXT}
\end{array}
\] με διαφορετικά ψηφία στα διαφορετικά γράμματα, πόσο κάνει M + A + T + H;</div>
<div style="text-align: left;">α. 17 &nbsp; β. 18 &nbsp; γ. 19 &nbsp; δ. 20</div>
<details><summary>Απάντηση</summary>
<p>Στις μονάδες το 4·H τελειώνει σε T, άρα το T είναι άρτιο. Στις δεκάδες το 3·T μαζί με το κρατούμενο δίνει το X.</p>
<p>Η μοναδική λύση είναι \(3682+682+82+2=4448\), άρα M + A + T + H = 3 + 6 + 8 + 2 = <b>19</b> (γ).</p>
</details>
</article>
```
Evidence: επιλυτής: μία λύση, άθροισμα 19

## 10 — Κρυπτάριθμος PERU + PERU = EEUU: Πόσο κάνει P + E + R + U;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Αν \[
\begin{array}{r}
\text{PERU}\\
+\ \text{PERU}\\
\hline
\text{EEUU}
\end{array}
\] με διαφορετικά ψηφία στα διαφορετικά γράμματα, πόσο κάνει P + E + R + U;</div>
<details><summary>Απάντηση</summary>
<p>Το 2·U τελειώνει σε U, άρα U = 0. Το 2·R τελειώνει επίσης σε 0, άρα R = 5 και υπάρχει κρατούμενο 1. Το 2·E + 1 τελειώνει σε E, άρα E = 9, και τέλος 2·P + 1 = 9, δηλαδή P = 4.</p>
<p>\(4950+4950=9900\) και P + E + R + U = <b>18</b>. Η λύση είναι μοναδική.</p>
</details>
</article>
```
Evidence: επιλυτής: μία λύση, 2·4950 = 9900

## 14 — Κρυπτάριθμος TRAN + SCEN + DANT = PI + 7777: Βρείτε τα δέκα ψηφία
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Αφού I = 0, στις μονάδες το 2·N + T τελειώνει σε 7, άρα το T είναι περιττό· και επειδή T &lt; S &lt; D, οι μικρές τιμές του T δοκιμάζονται πρώτες.</p>
<p>Η μοναδική λύση είναι \(1458+2798+3581=60+7777=7837\), δηλαδή T = 1, R = 4, A = 5, N = 8, S = 2, C = 7, E = 9, D = 3, P = 6, I = 0.</p>
</details>
</article>
```
Evidence: πλήρης έλεγχος 9! μεταθέσεων: μία λύση

## 15 — Κρυπτάριθμος UN × UN = NEON: Ποιος τριψήφιος αριθμός είναι το ONE;
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Το τετράγωνο του UN τελειώνει σε N, άρα N = 0, 1, 5 ή 6· το 0 αποκλείεται γιατί το NEON αρχίζει από N.</p>
<p>Για N = 1 μόνο το 41² = 1681 αρχίζει από 1 με τέσσερα ψηφία. Για N = 5 το 75² = 5625 είναι το μόνο που αρχίζει από 5. Για N = 6 δεν υπάρχει (56² = 3136, 66² = 4356, 76² = 5776, 86² = 7396).</p>
<p>Άρα υπάρχουν δύο λύσεις: 41 × 41 = 1681 με <b>ONE = 816</b> και 75 × 75 = 5625 με <b>ONE = 256</b>.</p>
</details>
</article>
```
Evidence: πλήρης έλεγχος: μόνο 41² = 1681 και 75² = 5625

## 16 — Κρυπτάριθμος WROC / ŁAW = 4/3: Ποιος επταψήφιος αριθμός είναι το WROCŁAW;
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Είναι WROC = 4k και ŁAW = 3k. Αφού ŁAW &lt; 1000, είναι WROC &lt; 1334, άρα W = 1. Το 3k τελειώνει λοιπόν σε 1, δηλαδή το k τελειώνει σε 7, με k από 250 έως 333.</p>
<p>Από τις τιμές 257, 267, …, 327 μόνο το k = 317 δίνει διαφορετικά ψηφία: ŁAW = 951 και WROC = 1268. Άρα <b>WROCŁAW = 1268951</b>.</p>
</details>
</article>
```
Evidence: πλήρης έλεγχος τριψήφιων: μοναδικό 1268/951 = 4/3

## 17 — Κρυπτάριθμος PROSPEROUS + REPERTOIRE = THERMISTOR (και ένας με RADIOSONDE)
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Κανένας αριθμός δεν αρχίζει από 0. Οι προσθέσεις είναι ανεξάρτητες μεταξύ τους.</div>
<div style="text-align: left;">α)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{PROSPEROUS}\\
+\ \text{REPERTOIRE}\\
\hline
\text{THERMISTOR}
\end{array}
\]</div>
<div style="text-align: left;">β)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{RADIOSONDE}\\
+\ \text{TRANSITION}\\
\hline
\text{ASSORTMENT}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>α) Το P + R εμφανίζεται σε δύο στήλες και δίνει μία φορά T και μία φορά M, άρα τα T και M διαφέρουν μόνο κατά το κρατούμενο: είναι διαδοχικά ψηφία (ή 9 και 0).</p>
\[
\begin{array}{r}
{5123581203}\\
+\ {1858162418}\\
\hline
{6981743621}
\end{array}
\]
<p>β) Το I + N εμφανίζεται σε δύο στήλες και δίνει E και O, άρα τα E και O είναι διαδοχικά ψηφία (ή 9 και 0).</p>
\[
\begin{array}{r}
{1308646705}\\
+\ {2137482867}\\
\hline
{3446129572}
\end{array}
\]
<p>Κάθε πρόσθεση έχει μία μόνο λύση, όπως δείχνει ο πλήρης έλεγχος.</p>
</details>
</article>
```
Evidence: μεταγραφή από μεγέθυνση ×2· επιλυτής: 1 λύση, 1 λύση

## 18 — Κρυπτάριθμος ROUNDHOUSE + UNSTRESSED = ESCUTCHEON (και δύο με STEPPARENT)
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Κανένας αριθμός δεν αρχίζει από 0. Οι προσθέσεις είναι ανεξάρτητες μεταξύ τους.</div>
<div style="text-align: left;">α)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{ROUNDHOUSE}\\
+\ \text{UNSTRESSED}\\
\hline
\text{ESCUTCHEON}
\end{array}
\]</div>
<div style="text-align: left;">β)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{STEPPARENT}\\
+\ \text{TATTLETALE}\\
\hline
\text{ENDANGERED}
\end{array}
\]</div>
<div style="text-align: left;">γ)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{STEPPARENT}\\
+\ \text{TATTLETALE}\\
\hline
\text{PENICILLIN}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>α) Το S + U εμφανίζεται σε δύο στήλες και δίνει E και C, άρα τα E και C είναι διαδοχικά ψηφία (ή 9 και 0).</p>
\[
\begin{array}{r}
{6421394258}\\
+\ {2150685583}\\
\hline
{8572079841}
\end{array}
\]
<p>β) Το A + E εμφανίζεται σε δύο στήλες και δίνει R και G, άρα τα R και G είναι διαδοχικά ψηφία (ή 9 και 0).</p>
\[
\begin{array}{r}
{1342250483}\\
+\ {3533643564}\\
\hline
{4875894047}
\end{array}
\]
<p>γ) Το A + E εμφανίζεται σε δύο στήλες και δίνει L και I, άρα τα L και I είναι διαδοχικά ψηφία (ή 9 και 0).</p>
\[
\begin{array}{r}
{2183374891}\\
+\ {1711681768}\\
\hline
{3895056659}
\end{array}
\]
<p>Κάθε πρόσθεση έχει μία μόνο λύση, όπως δείχνει ο πλήρης έλεγχος.</p>
</details>
</article>
```
Evidence: μεταγραφή από μεγέθυνση ×2· επιλυτής: 1 λύση, 1 λύση, 1 λύση

## 19 — Κρυπτάριθμος APPARITION + INTOLERANT + ORATORICAL = ELECTRONIC (και άλλος ένας)
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Κανένας αριθμός δεν αρχίζει από 0. Οι προσθέσεις είναι ανεξάρτητες μεταξύ τους.</div>
<div style="text-align: left;">α)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{APPARITION}\\
\text{INTOLERANT}\\
+\ \text{ORATORICAL}\\
\hline
\text{ELECTRONIC}
\end{array}
\]</div>
<div style="text-align: left;">β)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{ATTRACTANT}\\
\text{CENTIMETER}\\
+\ \text{PARAMECIUM}\\
\hline
\text{UNAMERICAN}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>α) Στην πρώτη στήλη το A + I + O δίνει E χωρίς νέο κρατούμενο. Τρία διαφορετικά μη μηδενικά ψηφία έχουν άθροισμα τουλάχιστον 6, άρα E ≥ 6.</p>
\[
\begin{array}{r}
{3883425216}\\
{2651974365}\\
+\ {1435142039}\\
\hline
{7970541620}
\end{array}
\]
<p>β) Στην πρώτη στήλη το A + C + P δίνει U χωρίς νέο κρατούμενο, άρα U ≥ 1 + 2 + 3 = 6.</p>
\[
\begin{array}{r}
{1003120180}\\
{2680956063}\\
+\ {4131562975}\\
\hline
{7815639218}
\end{array}
\]
<p>Κάθε πρόσθεση έχει μία μόνο λύση, όπως δείχνει ο πλήρης έλεγχος.</p>
</details>
</article>
```
Evidence: μεταγραφή από μεγέθυνση ×2· επιλυτής: 1 λύση, 1 λύση

## 20 — Κρυπτάριθμος COLLATERAL + REALLOCATE + STATISTICS = PROPRIETOR (και άλλος ένας)
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Κανένας αριθμός δεν αρχίζει από 0. Οι προσθέσεις είναι ανεξάρτητες μεταξύ τους.</div>
<div style="text-align: left;">α)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{COLLATERAL}\\
\text{REALLOCATE}\\
+\ \text{STATISTICS}\\
\hline
\text{PROPRIETOR}
\end{array}
\]</div>
<div style="text-align: left;">β)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{DEEPROOTED}\\
\text{INSENTIENT}\\
+\ \text{PIEDATERRE}\\
\hline
\text{ASPIRATION}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>α) Στην πρώτη στήλη το C + R + S δίνει P χωρίς νέο κρατούμενο, άρα P ≥ 1 + 2 + 3 = 6.</p>
\[
\begin{array}{r}
{1744695264}\\
{2564471695}\\
+\ {3969039013}\\
\hline
{8278205972}
\end{array}
\]
<p>β) Στην πρώτη στήλη το D + I + P δίνει A χωρίς νέο κρατούμενο, άρα A ≥ 1 + 2 + 3 = 6.</p>
\[
\begin{array}{r}
{1446388541}\\
{2074052405}\\
+\ {6241954334}\\
\hline
{9762395280}
\end{array}
\]
<p>Κάθε πρόσθεση έχει μία μόνο λύση, όπως δείχνει ο πλήρης έλεγχος.</p>
</details>
</article>
```
Evidence: μεταγραφή από μεγέθυνση ×2· επιλυτής: 1 λύση, 1 λύση

## 21 — Κρυπτάριθμος AFFECTATION + RECONNOITER = CONTAMINATE (και ένας με ACCELERATOR)
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Κανένας αριθμός δεν αρχίζει από 0. Οι προσθέσεις είναι ανεξάρτητες μεταξύ τους.</div>
<div style="text-align: left;">α)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{AFFECTATION}\\
+\ \text{RECONNOITER}\\
\hline
\text{CONTAMINATE}
\end{array}
\]</div>
<div style="text-align: left;">β)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{COINCIDENCE}\\
+\ \text{ELECTRICIAN}\\
\hline
\text{ACCELERATOR}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>α) Το I + T εμφανίζεται σε δύο διαδοχικές στήλες και δίνει A και N, άρα τα A και N είναι διαδοχικά ψηφία (ή 9 και 0).</p>
\[
\begin{array}{r}
{13309515642}\\
+\ {80942246508}\\
\hline
{94251762150}
\end{array}
\]
<p>β) Το C + E δίνει A σε δύο στήλες, στην πρώτη και στις χιλιάδες, άρα και οι δύο δέχονται το ίδιο κρατούμενο από τα δεξιά τους.</p>
\[
\begin{array}{r}
{18641635415}\\
+\ {52510961674}\\
\hline
{71152597089}
\end{array}
\]
<p>Κάθε πρόσθεση έχει μία μόνο λύση, όπως δείχνει ο πλήρης έλεγχος.</p>
</details>
</article>
```
Evidence: μεταγραφή από μεγέθυνση ×2· επιλυτής: 1 λύση, 1 λύση

## 22 — Κρυπτάριθμος COMPROMISE + STRETCHIEST + MICROSCOPIC = HOMESTRETCH
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Κανένας αριθμός δεν αρχίζει από 0.</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{COMPROMISE}\\
\text{STRETCHIEST}\\
+\ \text{MICROSCOPIC}\\
\hline
\text{HOMESTRETCH}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>Στην όγδοη στήλη από δεξιά το M + E + R τελειώνει πάλι σε E, άρα το M + R μαζί με το κρατούμενο (0, 1 ή 2) κάνει 10: το M + R είναι 8, 9 ή 10.</p>
\[
\begin{array}{r}
{9317831045}\\
{42852960542}\\
+\ {10983493709}\\
\hline
{63154285296}
\end{array}
\]
<p>Η πρόσθεση έχει μία μόνο λύση, όπως δείχνει ο πλήρης έλεγχος.</p>
</details>
</article>
```
Evidence: μεταγραφή από μεγέθυνση ×2· επιλυτής: 1 λύση

## 23 — Κρυπτάριθμος ACCENTUATE + CONCERTINA + TRANSSONIC = INSTRUCTOR (και άλλος ένας)
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Κανένας αριθμός δεν αρχίζει από 0. Οι προσθέσεις είναι ανεξάρτητες μεταξύ τους.</div>
<div style="text-align: left;">α)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{ACCENTUATE}\\
\text{CONCERTINA}\\
+\ \text{TRANSSONIC}\\
\hline
\text{INSTRUCTOR}
\end{array}
\]</div>
<div style="text-align: left;">β)</div>
<div style="text-align: left;">\[
\begin{array}{r}
\text{APOLITICAL}\\
\text{PENICILLIN}\\
+\ \text{PICKPOCKET}\\
\hline
\text{KNICKKNACK}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>α) Στην πρώτη στήλη το A + C + T δίνει I χωρίς νέο κρατούμενο, άρα I ≥ 1 + 2 + 3 = 6.</p>
\[
\begin{array}{r}
{4112936432}\\
{1091273894}\\
+\ {3749550981}\\
\hline
{8953761307}
\end{array}
\]
<p>β) Στην πρώτη στήλη το A + P + P δίνει K χωρίς νέο κρατούμενο, άρα 2·P ≤ 8, δηλαδή P ≤ 4.</p>
\[
\begin{array}{r}
{6182373462}\\
{1503432230}\\
+\ {1349184957}\\
\hline
{9034990649}
\end{array}
\]
<p>Κάθε πρόσθεση έχει μία μόνο λύση, όπως δείχνει ο πλήρης έλεγχος.</p>
</details>
</article>
```
Evidence: μεταγραφή από μεγέθυνση ×2· επιλυτής: 1 λύση, 1 λύση

## 24 — Γρίφος με το ψηφίο K: Για ποια τιμή ισχύει K·K·K − K·K = 100;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">\[ K\cdot K\cdot K-K\cdot K=100 \]</div>
<details><summary>Απάντηση</summary>
<p>Γράφεται K²·(K − 1) = 100. Για K = 4 βγαίνει 48, για K = 5 βγαίνει 25 · 4 = 100 και για K &gt; 5 κάτι μεγαλύτερο, άρα <b>K = 5</b>: 125 − 25 = 100.</p>
<p>Αν διαβάσουμε τα KKK και KK ως τριψήφιο και διψήφιο αριθμό, χωρίς τις τελείες του πολλαπλασιασμού, τότε 111K − 11K = 100K = 100, δηλαδή K = 1: 111 − 11 = 100.</p>
</details>
</article>
```
Evidence: έλεγχος K = 0…9: γινόμενα μόνο K = 5, αριθμοί μόνο K = 1

## 25 — Κρυπτάριθμος QED = (Q + E + D) × Q × E × D: Ποιος τριψήφιος είναι το QED;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Εδώ το QED στο αριστερό μέλος είναι τριψήφιος αριθμός.</div>
<details><summary>Απάντηση</summary>
<p>Κανένα ψηφίο δεν είναι 0, αλλιώς το δεξί μέλος θα μηδενιζόταν. Επίσης ο αριθμός QED πρέπει να διαιρείται με το καθένα από τα ψηφία του.</p>
<p>Η μοναδική λύση είναι Q = 1, E = 3, D = 5: (1 + 3 + 5) · 1 · 3 · 5 = 9 · 15 = <b>135</b>.</p>
</details>
</article>
```
Evidence: πλήρης έλεγχος: μοναδικό 135

## 28 — Κρυπτάριθμος COMPLEX + LAPLACE = CALCULUS: Ποιο ψηφίο είναι κάθε γράμμα;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">\[
\begin{array}{r}
\text{COMPLEX}\\
+\ \text{LAPLACE}\\
\hline
\text{CALCULUS}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>Το άθροισμα δύο επταψήφιων είναι κάτω από 20000000, άρα C = 1. Στην πρώτη στήλη το 1 + L (με το κρατούμενο) δίνει 10 ή 11, και αφού το 1 είναι πιασμένο, A = 0.</p>
<p>Η μοναδική λύση είναι \(1864925+9049012=10913937\).</p>
</details>
</article>
```
Evidence: επιλυτής: μία λύση

## 29 — Κρυπτάριθμος DOG + LOG = GOOD: Ποιο ψηφίο είναι κάθε γράμμα;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">\[
\begin{array}{r}
\text{DOG}\\
+\ \text{LOG}\\
\hline
\text{GOOD}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>Το άθροισμα δύο τριψήφιων είναι κάτω από 2000, άρα G = 1 και στις μονάδες D = 2. Στις δεκάδες το 2·O τελειώνει σε O, άρα O = 0. Τέλος D + L = 10, δηλαδή L = 8.</p>
<p>Η μοναδική λύση είναι \(201+801=1002\).</p>
</details>
</article>
```
Evidence: επιλυτής: μία λύση

## 31 — Κρυπτάριθμος UN + UN + NEUF = ONZE: Η γαλλική πρόσθεση 1 + 1 + 9 = 11
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">\[
\begin{array}{r}
\text{UN}\\
\text{UN}\\
+\ \text{NEUF}\\
\hline
\text{ONZE}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>Το O είναι μεγαλύτερο από το N, άρα το E μαζί με το κρατούμενο από τις δεκάδες (το πολύ 2) ξεπερνά το 9 και τελειώνει σε N. Επειδή N ≠ 0, πρέπει E = 9 και κρατούμενο 2, άρα N = 1 και O = 2.</p>
<p>Η μοναδική λύση είναι \(81+81+1987=2149\).</p>
</details>
</article>
```
Evidence: επιλυτής: μία λύση

## 32 — Κρυπτάριθμος DU + CAFE = NOIR: Πόσο είναι το NOIR για το μικρότερο CAFE;
OLD:
```
, καμία φορά δύο ψηφία δεν μπορούν να αντιπροσωπεύονται από το <strong data-end="245" data-start="230">ίδιο γράμμα</strong>, και οι 
```
NEW:
```
, το ίδιο γράμμα αντιστοιχεί πάντα στο ίδιο ψηφίο, και οι 
```
Evidence: η φράση ήταν ασύντακτη

## 32 — Κρυπτάριθμος DU + CAFE = NOIR: Πόσο είναι το NOIR για το μικρότερο CAFE;
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Τα γράμματα είναι δέκα, άρα χρησιμοποιούνται όλα τα ψηφία. Οι χιλιάδες αλλάζουν από C σε N ≠ C, άρα N = C + 1, A = 9 και O = 0. Για το μικρότερο CAFE παίρνουμε C = 1, N = 2.</p>
<p>Υπάρχουν συνολικά 36 λύσεις και το μικρότερο CAFE είναι 1956. Για αυτό όμως βγαίνουν δύο τιμές: 87 + 1956 = 2043 και 78 + 1956 = 2034. Άρα <b>NOIR = 2043 ή 2034</b>.</p>
</details>
</article>
```
Evidence: επιλυτής: 36 λύσεις, ελάχιστο CAFE 1956 με DU = 87 ή 78

## 33 — Κρυπτάριθμος RED + BLUE + GREEN = BROWN με BLUE τέλειο τετράγωνο
OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mtable columnalign="right right right right" columnspacing="1em" rowlines="none none solid" rowspacing="0.16em"><mtr><mtd><mstyle displaystyle="false" scriptlevel="0"><mrow></mrow></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>R</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>E</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>D</mi></mstyle></mtd></mtr><mtr><mtd><mstyle displaystyle="false" scriptlevel="0"><mo lspace="0em" rspace="0em">+</mo></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>B</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>L</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>U</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>E</mi></mstyle></mtd></mtr><mtr><mtd><mstyle displaystyle="false" scriptlevel="0"><mo lspace="0em" rspace="0em">+</mo></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>G</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>R</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>E</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>E</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>N</mi></mstyle></mtd></mtr><mtr><mtd><mstyle displaystyle="false" scriptlevel="0"><mo lspace="0em" rspace="0em">=</mo></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>B</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>R</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>O</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>W</mi></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mi>N</mi></mstyle></mtd></mtr></mtable><annotation encoding="application/x-tex">\begin{array}{rrrr}
 &amp; R &amp; E &amp; D\\
+&amp; B &amp; L &amp; U &amp; E\\
+&amp; G &amp; R &amp; E &amp; E &amp; N\\
\hline
=&amp; B &amp; R &amp; O &amp; W &amp; N
\end{array}</annotation></semantics></math></span></span></span>
```
NEW:
```
\[
\begin{array}{r}
\text{RED}\\
\text{BLUE}\\
+\ \text{GREEN}\\
\hline
\text{BROWN}
\end{array}
\]
```
Evidence: οι στήλες δεν ήταν στοιχισμένες δεξιά (RED πάνω από BLU)

## 33 — Κρυπτάριθμος RED + BLUE + GREEN = BROWN με BLUE τέλειο τετράγωνο
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Στις μονάδες το D + E + N τελειώνει σε N, άρα D + E = 10. Στις δεκάδες χιλιάδες το G γίνεται B, άρα B = G + 1.</p>
<p>Το BLUE είναι τετράγωνο αριθμού από το 32 έως το 99 με διαφορετικά ψηφία. Μόνο το 93² = 8649 οδηγεί σε λύση: 591 + 8649 + 75990 = 85230, άρα <b>BROWN = 85230</b>.</p>
</details>
</article>
```
Evidence: πλήρης έλεγχος τετραγώνων: μοναδική λύση, 10 διαφορετικά ψηφία

## 34 — Λέξεις με αξία: Αν ARNAUD = 15 και LUNA = 17, πόσο κάνει RADA;
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Από το LUNA: 10 + U + N + 1 = 17, άρα U + N = 6. Από το ARNAUD: τα δύο A δίνουν 2, οπότε R + N + U + D = 13 και R + D = 7.</p>
<p>Άρα RADA = R + D + 2·A = 7 + 2 = <b>9</b> (επιλογή Ε).</p>
</details>
</article>
```
Evidence: γραμμικός υπολογισμός: R+D = 7, RADA = 9

## 36 — Κρυπτάριθμος ABCB + 1434 = CABA: Βρείτε όλες τις τιμές των A, B και C
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Στις χιλιάδες το A + 1, ίσως με ένα κρατούμενο, δίνει C, άρα C = A + 1 ή C = A + 2. Η ισότητα γράφεται 990·C − 899·A − 91·B = 1434.</p>
<p>Για C = A + 1 γίνεται 91·(A − B) = 444, που δεν έχει ακέραια λύση. Για C = A + 2 γίνεται 91·(A − B) = −546, άρα B = A + 6.</p>
<p>Επειδή B ≤ 9, υπάρχουν τρεις λύσεις: (A, B, C) = (1, 7, 3), (2, 8, 4), (3, 9, 5), δηλαδή 1737 + 1434 = 3171, 2848 + 1434 = 4282 και 3959 + 1434 = 5393.</p>
</details>
</article>
```
Evidence: πλήρης έλεγχος: ακριβώς τρεις τριάδες

## 37 — Κρυπτάριθμος ABBCB + BCADA = DBDDD: Πόσες τιμές μπορεί να πάρει το D;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">\[
\begin{array}{r}
\text{ABBCB}\\
+\ \text{BCADA}\\
\hline
\text{DBDDD}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>Στις δεκάδες το C + D τελειώνει σε D, άρα C = 0 χωρίς κρατούμενο από τις μονάδες, ή C = 9 με κρατούμενο 1.</p>
<p>Αν C = 9, στις μονάδες θα ήταν A + B = D + 10. Τότε όμως στην πρώτη στήλη το A + B θα ξεπερνούσε το 9 και το αποτέλεσμα θα είχε έξι ψηφία. Άρα C = 0 και A + B = D.</p>
<p>Τα A και B είναι διαφορετικά και μη μηδενικά, άρα D ≥ 3. Για κάθε D από 3 έως 9 παίρνουμε A = 1, B = D − 1. Άρα το D έχει <b>7</b> δυνατές τιμές: απάντηση (C).</p>
</details>
</article>
```
Evidence: επιλυτής: 32 λύσεις, D στο {3,…,9}

## 38 — Κρυπτάριθμος IT + IT + IT = DID: Ποιοι αριθμοί κρύβονται στα γράμματα;
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Το 3·IT είναι κάτω από 300, άρα D = 1 ή D = 2. Για D = 1 το 3·T τελειώνει σε 1, άρα T = 7 και I = 4. Για D = 2 θα ήταν T = 4 και 2·I + 1 = 20, αδύνατο.</p>
<p>Η μοναδική λύση είναι \(47+47+47=141\).</p>
</details>
</article>
```
Evidence: επιλυτής: μία λύση, 3·47 = 141

## 39 — Κρυπτάριθμος 1777 + 1855 + CARL = GAUSS: Βρείτε όλες τις λύσεις
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">\[
\begin{array}{r}
\text{1777}\\
\text{1855}\\
+\ \text{CARL}\\
\hline
\text{GAUSS}
\end{array}
\]</div>
<details><summary>Απάντηση</summary>
<p>Είναι 1777 + 1855 = 3632, άρα GAUSS = 3632 + CARL και το άθροισμα είναι κάτω από 14000: G = 1. Οι δύο τελευταίες στήλες πρέπει να δίνουν το ίδιο ψηφίο S, και αυτό συνδέει τα R και L.</p>
<p>Υπάρχουν τρεις λύσεις: CARL = 7023 με GAUSS = 10655, CARL = 9234 με GAUSS = 12866, και CARL = 9245 με GAUSS = 12877.</p>
</details>
</article>
```
Evidence: πλήρης έλεγχος: τρεις λύσεις

## 40 — Κρυπτάριθμος ABCD + ABCD + ABCD + ABCD = DCBA: Ποιος αριθμός αντιστρέφεται;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">\[
\begin{array}{r}
\text{ABCD}\\
\text{ABCD}\\
\text{ABCD}\\
+\ \text{ABCD}\\
\hline
\text{DCBA}
\end{array}
\] Κανένας αριθμός δεν αρχίζει από 0.</div>
<details><summary>Απάντηση</summary>
<p>Το 4·ABCD είναι τετραψήφιο, άρα A = 1 ή 2, και το A είναι άρτιο ως τελευταίο ψηφίο του 4·D: A = 2. Τότε D ≥ 8 και το 4·D τελειώνει σε 2, άρα D = 8.</p>
<p>Από τις υπόλοιπες στήλες βγαίνει B = 1 και C = 7. Η μοναδική λύση είναι 4 · 2178 = <b>8712</b>.</p>
</details>
</article>
```
Evidence: επιλυτής: μία λύση, 4·2178 = 8712

## 41 — Γρίφος με γράμματα: Αν H² = 25 και HM = 30, πόσο κάνει HM²;
OLD:
```
Ένα απλό αλλά ύπουλο αλγεβρικό γρίφο έρχεται
```
NEW:
```
Ένας απλός αλλά ύπουλος αλγεβρικός γρίφος έρχεται
```
Evidence: γραμματική

## 41 — Γρίφος με γράμματα: Αν H² = 25 και HM = 30, πόσο κάνει HM²;
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Ο εκθέτης ανήκει μόνο στο M: HM² = H·M·M = (HM)·M = 30·M.</p>
<p>Από H² = 25 είναι H = 5 ή H = −5. Για H = 5 βγαίνει M = 6 και HM² = <b>180</b>. Για H = −5 βγαίνει M = −6 και HM² = <b>−180</b>.</p>
<p>Αν μιλάμε για θετικούς αριθμούς, η απάντηση είναι 180. Το 900 είναι το (HM)², που είναι άλλη παράσταση.</p>
</details>
</article>
```
Evidence: 5·36 = 180, (−5)·36 = −180

## 43 — Κρυπτάριθμος √PASSION = KISS: Το πρόβλημα 411 του Crux Mathematicorum
OLD:
```
1979 Canadian Math Society’s magazine,
Crux Mathematicorum
```
NEW:
```
Πρόβλημα 411 του Alan Wayne, περιοδικό Crux Mathematicorum (Canadian Mathematical Society), Φεβρουάριος 1979, σ. 46
```
Evidence: Crux v5n02 και v5n10 (smc.math.ca PDF): Problem 411, proposed by Alan Wayne [1979: 46]

## 43 — Κρυπτάριθμος √PASSION = KISS: Το πρόβλημα 411 του Crux Mathematicorum
OLD:
```
</article>
```
NEW:
```
<div style="text-align: left;">Κανένας αριθμός δεν αρχίζει από 0.</div>
<details><summary>Απάντηση</summary>
<p>Το PASSION έχει επτά ψηφία, άρα το KISS βρίσκεται ανάμεσα στο 1000 και το 3162. Το S δεν μπορεί να είναι 0, 1, 5 ή 6, γιατί τότε και το τετράγωνο θα τελείωνε σε S, ενώ τελειώνει σε N.</p>
<p>Από τους αριθμούς KISS που μένουν, μόνο ένας έχει τετράγωνο με το διπλό S στη σωστή θέση: 2033² = 4133089. Άρα <b>KISS = 2033</b> και <b>PASSION = 4133089</b>.</p>
</details>
</article>
```
Evidence: πλήρης έλεγχος: μοναδικό 2033² = 4133089, ίδιο με τη λύση του Crux

## 45 — Κρυπτάριθμος πολλαπλασιασμού ABCD × ED = GDHID: Ποια είναι η τιμή του F;
OLD:
```
κρατώντας προσεκτικά τα κρατούμενα.
</p>

</details>
```
NEW:
```
κρατώντας προσεκτικά τα κρατούμενα.
</p>

</details>

<details><summary>Απάντηση</summary>
<p>Το δεύτερο ενδιάμεσο γινόμενο είναι ο ίδιος ο ABCD, άρα E = 1. Το D² τελειώνει σε D, και τα D = 0, D = 1 αποκλείονται γιατί το CFDED είναι πενταψήφιο, άρα D = 5 ή D = 6.</p>
<p>Οι δεκάδες του CFDED είναι E = 1. Για D = 5 το 5·C + 2 δεν τελειώνει ποτέ σε 1. Για D = 6 το 6·C + 3 τελειώνει σε 1 όταν C = 3 ή C = 8· το 8 αποκλείεται, γιατί 6·ABCD &lt; 60000. Άρα C = 3.</p>
<p>Στις εκατοντάδες το 6·B + 2 τελειώνει σε 6, άρα B = 4 ή B = 9, και επειδή 6·ABCD = 3····, είναι A = 5. Το B = 9 δίνει 5936 · 6 = 35616 με F = A, που απαγορεύεται. Μένει B = 4: 5436 · 6 = 32616 και 5436 · 16 = 86976.</p>
<p>Άρα <b>F = 2</b>, και η λύση είναι μοναδική.</p>
</details>
```
Evidence: πλήρης έλεγχος: μόνο 5436 × 16 = 86976, F = 2

## 46 — Κρυπτάριθμος (AB + A) × C = DAC: Βρείτε και τις οκτώ λύσεις
OLD:
```
τα τέσσερα ψηφία (2,3,5,1) είναι
```
NEW:
```
τα τέσσερα ψηφία 2, 3, 5, 1 είναι
```
Evidence: περιττές παρενθέσεις από χαμένη LaTeX· οι 8 λύσεις επαληθεύτηκαν

## 46 — Κρυπτάριθμος (AB + A) × C = DAC: Βρείτε και τις οκτώ λύσεις
OLD:
```
Επειδή (AB=10A+B) και (DAC=100D+10A+C), η
```
NEW:
```
Επειδή \(AB=10A+B\) και \(DAC=100D+10A+C\), η
```
Evidence: περιττές παρενθέσεις από χαμένη LaTeX· οι 8 λύσεις επαληθεύτηκαν

## 46 — Κρυπτάριθμος (AB + A) × C = DAC: Βρείτε και τις οκτώ λύσεις
OLD:
```
ως ψηφίο και το (0), υπάρχουν
```
NEW:
```
ως ψηφίο και το 0, υπάρχουν
```
Evidence: περιττές παρενθέσεις από χαμένη LaTeX· οι 8 λύσεις επαληθεύτηκαν

## 46 — Κρυπτάριθμος (AB + A) × C = DAC: Βρείτε και τις οκτώ λύσεις
OLD:
```
τα ψηφία (1) έως (9), αποκλείονται οι λύσεις με (60) και (90), οπότε
```
NEW:
```
τα ψηφία 1 έως 9, αποκλείονται οι λύσεις με το 60 και το 90, οπότε
```
Evidence: περιττές παρενθέσεις από χαμένη LaTeX· οι 8 λύσεις επαληθεύτηκαν

## 46 — Κρυπτάριθμος (AB + A) × C = DAC: Βρείτε και τις οκτώ λύσεις
OLD:
```
Αντικαταστήστε τα (A,B,C,D) με
```
NEW:
```
Αντικαταστήστε τα A, B, C, D με
```
Evidence: περιττές παρενθέσεις από χαμένη LaTeX· οι 8 λύσεις επαληθεύτηκαν

## 46 — Κρυπτάριθμος (AB + A) × C = DAC: Βρείτε και τις οκτώ λύσεις
OLD:
```
Το (AB) είναι διψήφιος αριθμός και το (DAC) τριψήφιος. Τα (A,B,C,D) παριστάνουν
```
NEW:
```
Το AB είναι διψήφιος αριθμός και το DAC τριψήφιος. Τα A, B, C, D παριστάνουν
```
Evidence: περιττές παρενθέσεις από χαμένη LaTeX· οι 8 λύσεις επαληθεύτηκαν

## 47 — Δύο κρυπτάριθμοι: AB × BA = 3154 και AH + A = HEE
OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p><b>Πρόκληση 1.</b> Είναι AB · A = 114 = 2 · 3 · 19. Ο μόνος διψήφιος που ταιριάζει με το πρώτο του ψηφίο είναι 38 · 3 = 114, άρα <b>A = 3, B = 8</b>. Έλεγχος: 38 · 8 = 304 και 38 · 83 = 3154.</p>
<p><b>Πρόκληση 2.</b> Διψήφιος συν μονοψήφιος δίνει τριψήφιο μόνο αν αρχίζει από 1, άρα H = 1. Το A1 + A φτάνει το 100 μόνο για A = 9: 91 + 9 = <b>100</b>, άρα HEE = 100.</p>
</details>
</article>
```
Evidence: πλήρης έλεγχος: μοναδικές λύσεις (3,8) και 91 + 9 = 100

## TITLE 0: Αφαίρεση με γράμματα A8A − B69 = BC5: Βρείτε το άθροισμα A + B + C
## TITLE 1: Κρυπτάριθμος SET + SET + SET + SET = ATE: Ποιο ψηφίο είναι κάθε γράμμα;
## TITLE 2: Τέσσερις κρυπτάριθμοι με A, B, C: A + A + A = BA έως ABC + ABC + ABC = BBB
## TITLE 3: Τέσσερις κρυπτάριθμοι με A, B, C: BB + A = ACC έως AB + BC + CA = ABC
## TITLE 4: Αφαίρεση A8A − B69 = BC5 με κρυμμένα ψηφία: Ποιο είναι το A + B + C;
## TITLE 5: Κρυπτάριθμος με πέντε πράξεις A·B = B, C·E = C, B + D = AE: Πόσο κάνει B·C;
## TITLE 6: Κρυπτάριθμος πολλαπλασιασμού BOB × BOB = MARLEY: Ποιος είναι ο BOB;
## TITLE 7: Κρυπτάριθμος IDEA + CAFE = IDEAS: Βρείτε τα ψηφία και την τιμή της ρίζας
## TITLE 8: Κρυπτάριθμος ABC + DEF + GHI = JJJ: Ποιο ψηφίο είναι υποχρεωτικά το J;
## TITLE 9: Κρυπτάριθμος MATH + ATH + TH + H = XXXT: Πόσο κάνει M + A + T + H;
## TITLE 10: Κρυπτάριθμος PERU + PERU = EEUU: Πόσο κάνει P + E + R + U;
## TITLE 11: Κρυπτάριθμος PERU + PERU = EEUU: Βρείτε τα τέσσερα ψηφία
## TITLE 12: Κρυπτάριθμος SEND + MORE = MONEY: Ποιο ψηφίο είναι κάθε γράμμα;
## TITLE 13: Κρυπτάριθμος EVE / DID = 0,TALKTALK…: Βρείτε τα ψηφία της διαίρεσης
## TITLE 14: Κρυπτάριθμος TRAN + SCEN + DANT = PI + 7777: Βρείτε τα δέκα ψηφία
## TITLE 15: Κρυπτάριθμος UN × UN = NEON: Ποιος τριψήφιος αριθμός είναι το ONE;
## TITLE 16: Κρυπτάριθμος WROC / ŁAW = 4/3: Ποιος επταψήφιος αριθμός είναι το WROCŁAW;
## TITLE 17: Κρυπτάριθμος PROSPEROUS + REPERTOIRE = THERMISTOR (και ένας με RADIOSONDE)
## TITLE 18: Κρυπτάριθμος ROUNDHOUSE + UNSTRESSED = ESCUTCHEON (και δύο με STEPPARENT)
## TITLE 19: Κρυπτάριθμος APPARITION + INTOLERANT + ORATORICAL = ELECTRONIC (και άλλος ένας)
## TITLE 20: Κρυπτάριθμος COLLATERAL + REALLOCATE + STATISTICS = PROPRIETOR (και άλλος ένας)
## TITLE 21: Κρυπτάριθμος AFFECTATION + RECONNOITER = CONTAMINATE (και ένας με ACCELERATOR)
## TITLE 22: Κρυπτάριθμος COMPROMISE + STRETCHIEST + MICROSCOPIC = HOMESTRETCH
## TITLE 23: Κρυπτάριθμος ACCENTUATE + CONCERTINA + TRANSSONIC = INSTRUCTOR (και άλλος ένας)
## TITLE 24: Γρίφος με το ψηφίο K: Για ποια τιμή ισχύει K·K·K − K·K = 100;
## TITLE 25: Κρυπτάριθμος QED = (Q + E + D) × Q × E × D: Ποιος τριψήφιος είναι το QED;
## TITLE 26: Ισότητα με ρίζες √PI + E = √PIE: Βρείτε τα ψηφία P, I και E
## TITLE 27: Κρυπτάριθμος με τετραγωνική ρίζα √PASSION = KISS: Βρείτε τα ψηφία
## TITLE 28: Κρυπτάριθμος COMPLEX + LAPLACE = CALCULUS: Ποιο ψηφίο είναι κάθε γράμμα;
## TITLE 29: Κρυπτάριθμος DOG + LOG = GOOD: Ποιο ψηφίο είναι κάθε γράμμα;
## TITLE 30: Κρυπτάριθμος STEVE + STEVE + APPLE = OPLTES: Έχει λύση αυτή η πρόσθεση;
## TITLE 31: Κρυπτάριθμος UN + UN + NEUF = ONZE: Η γαλλική πρόσθεση 1 + 1 + 9 = 11
## TITLE 32: Κρυπτάριθμος DU + CAFE = NOIR: Πόσο είναι το NOIR για το μικρότερο CAFE;
## TITLE 33: Κρυπτάριθμος RED + BLUE + GREEN = BROWN με BLUE τέλειο τετράγωνο
## TITLE 34: Λέξεις με αξία: Αν ARNAUD = 15 και LUNA = 17, πόσο κάνει RADA;
## TITLE 35: Βρείτε τα ψηφία A, B, C στην αφαίρεση A8A − B69 = BC5
## TITLE 36: Κρυπτάριθμος ABCB + 1434 = CABA: Βρείτε όλες τις τιμές των A, B και C
## TITLE 37: Κρυπτάριθμος ABBCB + BCADA = DBDDD: Πόσες τιμές μπορεί να πάρει το D;
## TITLE 38: Κρυπτάριθμος IT + IT + IT = DID: Ποιοι αριθμοί κρύβονται στα γράμματα;
## TITLE 39: Κρυπτάριθμος 1777 + 1855 + CARL = GAUSS: Βρείτε όλες τις λύσεις
## TITLE 40: Κρυπτάριθμος ABCD + ABCD + ABCD + ABCD = DCBA: Ποιος αριθμός αντιστρέφεται;
## TITLE 41: Γρίφος με γράμματα: Αν H² = 25 και HM = 30, πόσο κάνει HM²;
## TITLE 42: Κρυπτάριθμος √(PI) + E = √(PIE): Ποια τρία ψηφία ταιριάζουν;
## TITLE 43: Κρυπτάριθμος √PASSION = KISS: Το πρόβλημα 411 του Crux Mathematicorum
## TITLE 44: Κρυπτάριθμος DO + RE + MI + FA + LA + SI = SOL: Πόσες λύσεις έχει;
## TITLE 45: Κρυπτάριθμος πολλαπλασιασμού ABCD × ED = GDHID: Ποια είναι η τιμή του F;
## TITLE 46: Κρυπτάριθμος (AB + A) × C = DAC: Βρείτε και τις οκτώ λύσεις
## TITLE 47: Δύο κρυπτάριθμοι: AB × BA = 3154 και AH + A = HEE

## DESC
- 0: Αφαίρεση τριψήφιων με τρία άγνωστα ψηφία A, B, C: ζητείται το άθροισμά τους.
- 1: Πρόσθεση με τέσσερις φορές τον αριθμό SET και άθροισμα ATE: βρείτε τα ψηφία S, E, T, A, με εξήγηση του πρώτου βήματος.
- 2: Τέσσερις μικροί κρυπτάριθμοι πρόσθεσης με τα γράμματα A, B, C, με όλες τις λύσεις και το πρώτο βήμα για τον καθένα.
- 3: Τέσσερις κρυπτάριθμοι πρόσθεσης με τρία γράμματα, κατάλληλοι για αρχάριους, με λύσεις και σύντομη εξήγηση για τον καθένα.
- 4: Εικόνα με την αφαίρεση A8A − B69 = BC5 και ζητούμενο το άθροισμα A + B + C.
- 5: Πέντε μικρές πράξεις με τα γράμματα A έως G κρύβουν ψηφία και ζητούν το γινόμενο B·C· εξετάζονται όλες οι περιπτώσεις.
- 6: Κάθετος πολλαπλασιασμός BOB × BOB = MARLEY με ενδιάμεσα γινόμενα: βρείτε τα ψηφία.
- 7: Λύνουμε την πρόσθεση IDEA + CAFE = IDEAS και με τα ψηφία της εξετάζουμε μια ρίζα με κλάσμα που κρύβει παγίδα.
- 8: Τρεις τριψήφιοι με όλα τα γράμματα διαφορετικά έχουν άθροισμα JJJ: γιατί το J είναι ένα μόνο ψηφίο και πόσες λύσεις υπάρχουν.
- 9: Κρυπτάριθμος πολλαπλής επιλογής με τη λέξη MATH που χάνει ένα γράμμα σε κάθε γραμμή: βρείτε το άθροισμα M + A + T + H.
- 10: Ο αριθμός PERU προστίθεται στον εαυτό του και δίνει EEUU: τα ψηφία βρίσκονται ένα ένα, ξεκινώντας από τις μονάδες.
- 11: Εικόνα με την πρόσθεση PERU + PERU = EEUU και ζητούμενο το άθροισμα των ψηφίων.
- 12: Ο γνωστός κρυπτάριθμος SEND + MORE = MONEY: κάθε γράμμα και ένα διαφορετικό ψηφίο.
- 13: Διαίρεση δύο τριψήφιων με περιοδικό δεκαδικό αποτέλεσμα TALKTALK: βρείτε τα ψηφία.
- 14: Κρυπτάριθμος με τον υπερβατικό π: τρεις τετραψήφιοι έχουν άθροισμα PI + 7777, με τους όρους T < S < D, R < C και I = 0.
- 15: Το τετράγωνο του διψήφιου UN είναι ο τετραψήφιος NEON: ποιες τιμές μπορεί να πάρει το ONE, με όλες τις περιπτώσεις για το N.
- 16: Το κλάσμα WROC / ŁAW ισούται με 4/3: με λίγη διαιρετότητα βρίσκουμε τα ψηφία του ονόματος της πόλης WROCŁAW.
- 17: Δύο κρυπτάριθμοι πρόσθεσης με δεκαψήφιους αριθμούς, γραμμένοι σε κείμενο, με το πρώτο βήμα και τη μοναδική λύση του καθενός.
- 18: Τρεις κρυπτάριθμοι με δεκαψήφιους αριθμούς· στους δύο οι ίδιοι προσθετέοι δίνουν άλλο άθροισμα. Με το πρώτο βήμα και τη λύση.
- 19: Δύο κρυπτάριθμοι με τρεις δεκαψήφιους προσθετέους, με άθροισμα ELECTRONIC και UNAMERICAN, με το πρώτο βήμα και τη λύση.
- 20: Δύο κρυπτάριθμοι με τρεις δεκαψήφιους προσθετέους, με άθροισμα PROPRIETOR και ASPIRATION, με το πρώτο βήμα και τη λύση.
- 21: Δύο κρυπτάριθμοι πρόσθεσης με ενδεκαψήφιους αριθμούς, γραμμένοι σε κείμενο, με το πρώτο βήμα και τη μοναδική λύση του καθενός.
- 22: Κρυπτάριθμος με τρεις μεγάλους προσθετέους και ενδεκαψήφιο άθροισμα HOMESTRETCH, με το πρώτο βήμα και τη μοναδική λύση.
- 23: Δύο κρυπτάριθμοι με τρεις δεκαψήφιους προσθετέους, με άθροισμα INSTRUCTOR και KNICKKNACK, με το πρώτο βήμα και τη λύση.
- 24: Ένα μόνο ψηφίο K και η ισότητα K·K·K − K·K = 100: βρείτε το K, με σχόλιο για τη διαφορετική ανάγνωση KKK − KK.
- 25: Ένας τριψήφιος ισούται με το άθροισμα των ψηφίων του επί το γινόμενό τους: βρείτε τα Q, E, D του «όπερ έδει δείξαι».
- 26: Τρεις διαφορετικοί ακέραιοι από 1 έως 9 ικανοποιούν μια ισότητα με δύο τετραγωνικές ρίζες.
- 27: Κρυπτάριθμος με τετραγωνική ρίζα: βρείτε ποιο ψηφίο αντιστοιχεί σε κάθε γράμμα.
- 28: Πρόσθεση με μαθηματικές λέξεις, COMPLEX + LAPLACE = CALCULUS: πώς βγαίνουν αμέσως τα C και A και ποια είναι η λύση.
- 29: Εύκολος κρυπτάριθμος πρόσθεσης, DOG + LOG = GOOD, που λύνεται βήμα βήμα χωρίς δοκιμές, με πλήρη εξήγηση.
- 30: Πρόσθεση με γράμματα από τις λέξεις STEVE και APPLE, με διαφορετικά ψηφία στα διαφορετικά γράμματα.
- 31: Στα γαλλικά 1 + 1 + 9 = 11, και η πρόσθεση UN + UN + NEUF = ONZE λύνεται και με ψηφία: δείτε πώς βγαίνουν τα E, N και O.
- 32: Η πρόσθεση DU + CAFE = NOIR έχει πολλές λύσεις· ζητείται το NOIR όταν ο αριθμός CAFE είναι ο μικρότερος δυνατός.
- 33: Πρόσθεση χρωμάτων με δέκα διαφορετικά γράμματα και το BLUE τέλειο τετράγωνο: βρείτε τον πενταψήφιο αριθμό BROWN.
- 34: Κάθε γράμμα έχει μια ακέραια τιμή και κάθε λέξη το άθροισμά τους: με A = 1 και L = 10 υπολογίστε την αξία της λέξης RADA.
- 35: Εικόνα με την αφαίρεση A8A − B69 = BC5, όπου ζητούνται τα τρία ψηφία.
- 36: Τετραψήφιοι με τα ψηφία A, B, C και η ισότητα ABCB + 1434 = CABA: πώς βρίσκονται όλες οι λύσεις με λίγη άλγεβρα.
- 37: Πρόσθεση πενταψήφιων με τέσσερα γράμματα και ερώτηση πολλαπλής επιλογής: πόσες διαφορετικές τιμές παίρνει το ψηφίο D.
- 38: Τρεις φορές ο διψήφιος IT δίνει τον τριψήφιο DID: βρείτε τα ψηφία I, T, D εξετάζοντας δύο μόνο περιπτώσεις.
- 39: Τα έτη γέννησης και θανάτου του Gauss συν τον αριθμό CARL δίνουν GAUSS: βρείτε όλες τις τιμές των επτά γραμμάτων.
- 40: Τέσσερις φορές ο ABCD δίνει τον ίδιο αριθμό γραμμένο ανάποδα: βρείτε τα τέσσερα ψηφία, με εξήγηση στήλη στήλη.
- 41: Από τις σχέσεις H² = 25 και HM = 30 ζητείται το HM²: σε ποιο γράμμα ανήκει ο εκθέτης και τι γίνεται με τα πρόσημα.
- 42: Ισότητα με δύο τετραγωνικές ρίζες και τρία διαφορετικά ψηφία P, I και E.
- 43: Η τετραγωνική ρίζα του επταψήφιου PASSION είναι ο τετραψήφιος KISS: πρόβλημα του Alan Wayne από το 1979, με λύση.
- 44: Μουσικός κρυπτάριθμος με δέκα γράμματα και δέκα ψηφία: βρείτε μία λύση και δείτε αν είναι η μοναδική.
- 45: Κάθετος πολλαπλασιασμός με γράμματα και ενδιάμεσα γινόμενα CFDED και ABCD: βρείτε το ψηφίο F, με υπόδειξη και πλήρη λύση.
- 46: Τέσσερα διαφορετικά ψηφία A, B, C, D ικανοποιούν την ισότητα (AB + A) × C = DAC: μία εύκολη λύση και όλες οι υπόλοιπες.
- 47: Ένας πολλαπλασιασμός με γνωστά ενδιάμεσα γινόμενα και μια σύντομη πρόσθεση: βρείτε τα ψηφία των A, B, H και E, με λύσεις.

## DRAFT 30 — η πρόσθεση δεν έχει λύση. Η εικόνα γράφει STEVE + STEVE + APPLE = OPLTES και ο τίτλος STEVE + STEVE = OPLTES· ο πλήρης έλεγχος δίνει 0 λύσεις και στις δύο μορφές. Αλλαγή της σειράς των γραμμάτων του OPLTES δίνει 107 διαφορετικές μορφές με μοναδική λύση, άρα το σωστό κείμενο δεν προκύπτει, και πηγή δεν βρέθηκε.

## DUP 0 — σβήνεται 8557712801837838354, μένει 6845371020511891847, ίδια αφαίρεση A8A − B69 = BC5, η άλλη έχει υπόδειξη και λύση
## DUP 4 — σβήνεται 889600771584815149, μένει 6845371020511891847, ίδια αφαίρεση A8A − B69 = BC5, μόνο εικόνα
## DUP 35 — σβήνεται 3484004972385793431, μένει 6845371020511891847, ίδια αφαίρεση A8A − B69 = BC5, μόνο εικόνα
## DUP 6 — σβήνεται 3939225282533720881, μένει 8626497097777858192, ίδιος πολλαπλασιασμός BOB × BOB = MARLEY, η άλλη έχει κείμενο και υπόδειξη
## DUP 11 — σβήνεται 5176390252056952559, μένει 690692347128314939, ίδιος κρυπτάριθμος PERU + PERU = EEUU, μικρότερη εικόνα
## DUP 12 — σβήνεται 4341009694598157604, μένει 319424325765633925, ίδιος κρυπτάριθμος SEND + MORE = MONEY, εδώ η εικόνα είναι εντελώς μαύρη
## DUP 13 — σβήνεται 6494097814537648784, μένει 7878682976318047873, ίδιος κρυπτάριθμος EVE/DID = 0,TALKTALK…, η άλλη έχει πλήρη λύση
## DUP 26 — σβήνεται 3935335067510154028, μένει 3629301002761220424, ίδια ισότητα √PI + E = √PIE, η άλλη έχει λύση
## DUP 42 — σβήνεται 6322470811548816434, μένει 3629301002761220424, ίδια ισότητα √PI + E = √PIE, η άλλη έχει λύση
## DUP 27 — σβήνεται 3727484042986632202, μένει 8768501099906458020, ίδιος κρυπτάριθμος √PASSION = KISS, η άλλη έχει την πηγή
## DUP 46 — σβήνεται 3636161273152687390, μένει 9170147023911361309, ίδιος κρυπτάριθμος (AB + A) × C = DAC, η άλλη έχει τις ίδιες οκτώ λύσεις και την εξήγηση

## NOTES
- DUP 46: σβήνεται η 3636161273152687390, που είναι εκτός παρτίδας· η ανάρτηση 46 της παρτίδας μένει.
- 25: η QED = (Q + E + D) × Q × E × D είναι μαθηματικά ίδια με την 6216495051911655518 (THC = (T + H + C) × T × H × C) με άλλα γράμματα. Κρατήθηκε για το λογοπαίγνιο· αν θεωρηθεί διπλότυπο, σβήνεται η 9177418265473546406.
- 2: η εικόνα γράφει «2 απαντήσεις» για το AB + AB = BC, οι λύσεις είναι πέντε· διορθώθηκε στο κείμενο.
- 15 και 32: η εκφώνηση ζητά μία τιμή, αλλά υπάρχουν δύο (ONE = 816 ή 256, NOIR = 2043 ή 2034).
- 5: αν όλα τα γράμματα έπρεπε να είναι διαφορετικά ψηφία δεν θα υπήρχε λύση (A = E = 1)· δίνονται όλες οι περιπτώσεις.
- 7: η ζητούμενη παράσταση έχει παρονομαστή 0.
- 44: η λύση και το πλήθος 1872 επαληθεύτηκαν, χωρίς αλλαγή στο κείμενο.
