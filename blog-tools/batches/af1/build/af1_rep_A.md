# af1 group A (index 0–25)

## DUP af1#8 af1#10
af1#10 (6856629841012233512) stays, af1#8 (6578495308986182415) is deleted: the same heptagon with 1, 15, 3, 21, 6, 28; the picture of af1#10 is larger (961×960 against 400×387).

## DUP af2#48 af1#17
af1#17 (5400724828145573671) stays, af2#48 (6511332154050002648) is deleted: the same picture 212 = 25, 213 = 36, 214 = 47, 215 = ??; the picture of af1#17 is larger (655×680 against 563×585) and the post has the question in text.
## DUP af2#61 af1#24
af1#24 (7986652630624039460) stays, af2#61 (7745998540816778619) is deleted: the same wheel with 7, 5, ??, 18, 17, 21, 16, 6 on another background; the picture of af1#24 is larger (1080×1080 against 400×400).

## DUP af2#54 af1#15
af1#15 (1742328383795604863) stays, af2#54 (1797497770825273821) is deleted: the same numbers 14, 11, 22 / 12, 10, 20 / 20, ?, ? in squares instead of circles; the picture of af1#15 is larger (1045×860 against 330×285).

## DUP af2#22 af1#11
af1#11 (3662403218898614465) stays, af2#22 (4266106472347074949) is deleted: the same riddle 5+4=25, 6+2=18, 7+4=35, 8+1=?; the picture of af1#11 is larger (926×990 against 564×564).

## DUP af3#63 af1#6
af1#6 (1632395386048263890) stays, af3#63 (2072312095057196696) is deleted: same riddle 1+4=5, 2+5=12, 3+6=21, 8+11=?; pictures of nearly equal size (327×323 and 358×366), no text of its own in either; the edits here are complete.

## DUP af3#53 af1#7
af1#7 (3143709461304976599) stays, af3#53 (4464270982173871729) is deleted: same riddle 1112=24, 1113=35, 1114=46, 1115=57, 1117=?; pictures of nearly equal size (300×306 and 370×385); the edits here are complete.


## 0 — Οκτώ γράμματα για τους αριθμούς 1–8: Α·Δ = 3·Ζ, Γ·Ε = Ζ + Η, Δ + Ε = Γ
OLD:
```
Να βρεθούν τα γράμματα Α, Β, Γ, Δ,....,Θ.
```
NEW:
```
Τα οκτώ γράμματα Α, Β, Γ, Δ, Ε, Ζ, Η, Θ παριστάνουν τους αριθμούς από το 1 έως το 8, το καθένα διαφορετικό. Ποιος αριθμός αντιστοιχεί σε κάθε γράμμα; Στον πίνακα σημειώνουμε με ✓ ή ✗ τι ταιριάζει και τι αποκλείεται.
```
Evidence: af1A_solve.py: brute force over all arrangements of 1..8 (and of 0..9): exactly one solution (Α..Θ) = (2, 5, 7, 6, 1, 4, 3, 8)

OLD:
```
</table>όπου<br />
```
NEW:
```
</table>Ισχύουν οι ισότητες (το ΑΔ και το ΓΕ είναι γινόμενα):<br />
```
Evidence: af1A_solve.py: brute force over all arrangements of 1..8 (and of 0..9): exactly one solution (Α..Θ) = (2, 5, 7, 6, 1, 4, 3, 8); read as two-digit numbers: no solution

OLD:
```
1. ΑΔ = 3Ζ<br />
```
NEW:
```
1. Α·Δ = 3·Ζ<br />
```
Evidence: af1A_solve.py: brute force over all arrangements of 1..8 (and of 0..9): exactly one solution (Α..Θ) = (2, 5, 7, 6, 1, 4, 3, 8)

OLD:
```
2. ΓΕ = Ζ + Η<br />
```
NEW:
```
2. Γ·Ε = Ζ + Η<br />
```
Evidence: af1A_solve.py: brute force over all arrangements of 1..8 (and of 0..9): exactly one solution (Α..Θ) = (2, 5, 7, 6, 1, 4, 3, 8)

OLD:
```
5. Γ + Ε = Θ&nbsp;</div>
```
NEW:
```
5. Γ + Ε = Θ
<details><summary>Απάντηση</summary><div>Από την 3 και την 5: Θ = Γ + Ε = Δ + 2Ε. Αν το Ε ήταν τουλάχιστον 2, θα ήταν Γ = Δ + Ε τουλάχιστον 3. Το μεγαλύτερο Θ είναι 8, οπότε μένουν λίγες περιπτώσεις, και καμία δεν ικανοποιεί και τις ισότητες 1 και 2. Άρα Ε = 1.<br />Τότε Δ = Γ − 1, Θ = Γ + 1 και Γ = Ζ + Η. Στη Β + Η = Θ βάζουμε Θ = Ζ + Η + 1 και βρίσκουμε Β = Ζ + 1.<br />Το Α·Δ είναι πολλαπλάσιο του 3 και, αν δοκιμάσουμε τις τιμές του Γ από 3 έως 7, μένει μόνο Γ = 7, Δ = 6, Θ = 8. Τότε Ζ = 2·Α, άρα Α = 2, Ζ = 4, Β = 5 και Η = 3.<br /><b>Α = 2, Β = 5, Γ = 7, Δ = 6, Ε = 1, Ζ = 4, Η = 3, Θ = 8.</b><br />Έλεγχος: 2·6 = 3·4, 7·1 = 4 + 3, 6 + 1 = 7, 5 + 3 = 8, 7 + 1 = 8. Ο έλεγχος όλων των περιπτώσεων σε υπολογιστή δίνει αυτή τη μοναδική λύση.</div></details></div>
```
Evidence: af1A_solve.py: brute force over all arrangements of 1..8 (and of 0..9): exactly one solution (Α..Θ) = (2, 5, 7, 6, 1, 4, 3, 8)

OLD:
```
>B<
```
NEW:
```
>Β<
```
Evidence: row heading: Latin B → Greek Β

OLD:
```
>E<
```
NEW:
```
>Ε<
```
Evidence: row heading: Latin E → Greek Ε

## 1 — Αριθμοί 1–25 σε τετράγωνο 5×5: Οι διαδοχικοί γειτονεύουν
OLD:
```
alt="▪ Πράσινο αριθμοσταυρόλεξο"/></a></div>
```
NEW:
```
alt="Πράσινο τετράγωνο 5×5 με δέκα συμπληρωμένους αριθμούς"/></a></div>
<div style="margin-top:12px;">Στο τετράγωνο 5×5 θα μπουν οι αριθμοί από το 1 έως το 25, από μία φορά ο καθένας, έτσι ώστε κάθε δύο διαδοχικοί αριθμοί (1 και 2, 2 και 3, …, 24 και 25) να βρίσκονται σε τετραγωνάκια με κοινή πλευρά. Δέκα αριθμοί είναι ήδη στη θέση τους:</div><table style="border-collapse:collapse;margin:12px auto;"><tbody><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">15</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">5</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">24</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">17</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">7</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">13</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">19</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">2</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">21</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">10</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td></tr></tbody></table>
<details><summary>Απάντηση</summary><div>Οι αριθμοί σχηματίζουν μια συνεχή διαδρομή, από το 1 κάτω δεξιά έως το 25 πάνω αριστερά. Με τον κανόνα αυτόν ο έλεγχος όλων των περιπτώσεων σε υπολογιστή δίνει μία μόνο συμπλήρωση:<table style="border-collapse:collapse;margin:12px auto;"><tbody><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">25</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">16</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">15</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">6</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">5</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">24</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">17</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">14</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">7</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">4</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">23</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">18</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">13</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">8</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">3</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">22</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">19</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">12</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">9</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">2</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">21</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">20</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">11</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">10</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">1</td></tr></tbody></table></div></details>
```
Evidence: af1A_rule.py: 1 solution with side adjacency (6 if diagonals are allowed as well); as a magic square with sum 65: 0 solutions

OLD:
```
Να συμπληρωθούν τα κενά τετραγωνάκια.
```
NEW:
```
Να συμπληρωθούν τα κενά τετραγωνάκια με τους αριθμούς από το 1 έως το 25.
```
Evidence: the rule was missing in the post; with it the solution is unique (af1A_rule.py)

## 2 — Σύμβολα ♥, x, #, @ σε τετράγωνο 4×4: Ποιο είναι το άθροισμα της τρίτης γραμμής;
OLD:
```
alt="▪ 3η σειρά"
```
NEW:
```
alt="Τετράγωνο 4×4 με σύμβολα ♥, x, #, @ και αθροίσματα στις άκρες"
```
Evidence: alt text describes the picture

OLD:
```
" /></a></div>
```
NEW:
```
" /></a></div>
<div style="margin-top:12px;">Κάθε σύμβολο παριστάνει έναν αριθμό. Πάνω από τις στήλες και δεξιά από τις γραμμές είναι γραμμένα τα αθροίσματά τους. Ποιο είναι το άθροισμα της τρίτης γραμμής;</div><table style="border-collapse:collapse;margin:12px auto;"><tbody><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">36</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">40</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">50</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">23</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">♥</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">x</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">#</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">@</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">38</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">x</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">x</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">x</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">@</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">41</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">♥</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">♥</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">x</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">@</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;"><b>;</b>&nbsp;</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">♥</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">♥</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">#</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">♥</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">37</td></tr></tbody></table>
<details><summary>Απάντηση</summary><div>Από τη δεύτερη στήλη, 2x + 2♥ = 40, άρα x + ♥ = 20. Από την πρώτη στήλη, x + 3♥ = 36, άρα 2♥ = 16, δηλαδή ♥ = 8 και x = 12.<br />Από την τρίτη στήλη, 2·12 + 2# = 50, άρα # = 13. Από την τέταρτη, 3@ + 8 = 23, άρα @ = 5.<br />Έλεγχος στις άλλες γραμμές: 8 + 12 + 13 + 5 = 38, 3·12 + 5 = 41, 3·8 + 13 = 37.<br />Η τρίτη γραμμή έχει άθροισμα 8 + 8 + 12 + 5 = <b>33</b>.</div></details>
```
Evidence: af1A_rule.py: unique solution ♥=8, x=12, #=13, @=5, row 3 = 33; all 7 given sums hold

OLD:
```
στην τρίτη σειρά?
```
NEW:
```
στην τρίτη σειρά;
```
Evidence: Greek question mark

## 3 — Σειρές από 2, 3, 4, 15, 12 έως 6, 7, 8, ;, 56: Ποιος αριθμός λείπει;
OLD:
```
Nα βρεθεί
```
NEW:
```
Να βρεθεί
```
Evidence: Latin N → Greek Ν

OLD:
```
56</span></div></div>
```
NEW:
```
56</span></div></div>
<div style="margin-top:12px;">Σε κάθε σειρά υπάρχουν πέντε αριθμοί, χωρισμένοι με τελείες. Λείπει ο τέταρτος αριθμός της τελευταίας σειράς.</div>
<details><summary>Απάντηση</summary><div>Ο τελευταίος αριθμός κάθε σειράς είναι το γινόμενο του δεύτερου και του τρίτου (3·4 = 12, …, 7·8 = 56). Ο τέταρτος είναι το γινόμενο του δεύτερου με το άθροισμα των δύο πρώτων:<br />3·(2 + 3) = 15<br />4·(3 + 4) = 28<br />5·(4 + 5) = 45<br />6·(5 + 6) = 66<br />7·(6 + 7) = <b>91</b></div></details>
```
Evidence: af1A_rule.py #3: [(15, 12), (28, 20), (45, 30), (66, 42), (91, 56)]

## 4 — Τρεις γραμμές αριθμών (1, 3, 7, 3, 11, …): Ποια είναι η ενδέκατη στήλη;
OLD:
```
alt="▪ Τρικολόρ"/></a></div>
```
NEW:
```
alt="Τρεις γραμμές αριθμών με τελευταία στήλη που λείπει, σε πράσινο, ροζ και κίτρινο"/></a></div>
<div style="margin-top:12px;">Στον πίνακα οι τρεις γραμμές έχουν από δέκα αριθμούς και λείπει η ενδέκατη στήλη (πράσινο, ροζ και κίτρινο τετραγωνάκι):</div><div style="text-align:center;">1η γραμμή: 1, 3, 7, 3, 11, 13, 13, 19, 19, 55, ;<br />2η γραμμή: 2, 5, 2, 7, 11, 8, 17, 17, 34, 29, ;<br />3η γραμμή: 3, 1, 5, 9, 5, 13, 15, 21, 23, 21, ;</div>
<details><summary>Απάντηση</summary><div>Τρεις γνωστές ακολουθίες είναι πλεγμένες μεταξύ τους: σε κάθε στήλη υπάρχει ένας όρος από την καθεμιά και η θέση του αλλάζει κυκλικά ανά τρεις στήλες.<br />Αριθμοί Fibonacci (γραμμές 1, 3, 2, 1, 3, 2, …): 1, 1, 2, 3, 5, 8, 13, 21, 34, 55 και μετά 89, στην 3η γραμμή.<br />Πρώτοι αριθμοί (γραμμές 2, 1, 3, 2, 1, 3, …): 2, 3, 5, 7, 11, 13, 17, 19, 23, 29 και μετά 31, στην 1η γραμμή.<br />Περιττοί αριθμοί (γραμμές 3, 2, 1, 3, 2, 1, …): 3, 5, 7, 9, 11, 13, 15, 17, 19, 21 και μετά 23, στη 2η γραμμή.<br />Η τελευταία στήλη είναι, από πάνω προς τα κάτω, <b>31, 23, 89</b>.</div></details>
```
Evidence: af1A_rule.py: the three extracted sequences reproduce all 30 numbers: F 1..55, primes 2..29, odds 3..21; next cells: row3=89, row1=31, row2=23

OLD:
```
Να συμπληρωθεί η τελευταία στήλη.
```
NEW:
```
Να συμπληρωθεί η τελευταία στήλη του πίνακα.
```
Evidence: small wording

## 5 — Αν 1053 = 9, 2351 = 11, 5203 = 10 και 3062 = 11, πόσο κάνει το 1032;
OLD:
```
alt="Αριθμογρίφος Νο 262"/></a></div>
```
NEW:
```
alt="Πέντε γραμμές: 1053 = 9, 2351 = 11, 5203 = 10, 3062 = 11, 1032 = ?"/></a></div>
<div style="margin-top:12px;">Οι «ισότητες» της εικόνας κρύβουν έναν κανόνα:</div><div style="text-align:center;">1053 → 9<br />2351 → 11<br />5203 → 10<br />3062 → 11<br />1032 → ;</div>
<details><summary>Απάντηση</summary><div>Προσθέτουμε τα ψηφία του αριθμού:<br />1 + 0 + 5 + 3 = 9<br />2 + 3 + 5 + 1 = 11<br />5 + 2 + 0 + 3 = 10<br />3 + 0 + 6 + 2 = 11<br />Άρα ο αριθμός που λείπει είναι 1 + 0 + 3 + 2 = <b>6</b>.</div></details>
```
Evidence: digit sums printed by af1A_rule.py: [9, 11, 10, 11, 6]

## 6 — Αν 1 + 4 = 5, 2 + 5 = 12 και 3 + 6 = 21, πόσο κάνει 8 + 11;
OLD:
```
alt="Αριθμογρίφος Νο 263"/></a></div>
```
NEW:
```
alt="Τέσσερις γραμμές: 1 + 4 = 5, 2 + 5 = 12, 3 + 6 = 21, 8 + 11 = ?"/></a></div>
<div style="margin-top:12px;">Το «+» δεν είναι εδώ η συνηθισμένη πρόσθεση:</div><div style="text-align:center;">1 + 4 = 5<br />2 + 5 = 12<br />3 + 6 = 21<br />8 + 11 = ;</div>
<details><summary>Απάντηση</summary><div>Ένας κανόνας που ταιριάζει: πολλαπλασιάζουμε τους δύο αριθμούς και προσθέτουμε τον πρώτο.<br />1·4 + 1 = 5<br />2·5 + 2 = 12<br />3·6 + 3 = 21<br />8·11 + 8 = <b>96</b><br />Υπάρχει και δεύτερη ανάγνωση: σε κάθε γραμμή προσθέτουμε και το προηγούμενο αποτέλεσμα (5 + 2 + 5 = 12, 12 + 3 + 6 = 21), οπότε βγαίνει 21 + 8 + 11 = 40.</div></details>
```
Evidence: af1A_rule.py: a*b+a gives 5,12,21 and 96; running sum: 5, 5+7=12, 12+9=21, 21+19=40

## 7 — Αν 1112 = 24, 1113 = 35, 1114 = 46 και 1115 = 57, πόσο κάνει το 1117;
OLD:
```
alt="Αριθμογρίφος Νο 265"/></a></div>
```
NEW:
```
alt="Πέντε γραμμές: 1112 = 24, 1113 = 35, 1114 = 46, 1115 = 57, 1117 = ?"/></a></div>
<div style="margin-top:12px;">Σε κάθε τετραψήφιο αντιστοιχεί ένας διψήφιος:</div><div style="text-align:center;">1112 → 24<br />1113 → 35<br />1114 → 46<br />1115 → 57<br />1117 → ;</div>
<details><summary>Απάντηση</summary><div>Ένας κανόνας που ταιριάζει: το πρώτο ψηφίο του αποτελέσματος είναι το τελευταίο ψηφίο του τετραψήφιου και το δεύτερο είναι κατά 2 μεγαλύτερο: 2 και 4, 3 και 5, 4 και 6, 5 και 7.<br />Για το 1117 παίρνουμε 7 και 9, δηλαδή <b>79</b>.<br />Προσοχή: τα αποτελέσματα αυξάνονται κατά 11 σε κάθε βήμα, αλλά το 1116 λείπει από τη σειρά. Σε εκείνο θα αντιστοιχούσε το 68.</div></details>
```
Evidence: af1A_rule.py: 11d+2 for last digit d: [24, 35, 46, 57, 79]

## 9 — Τρία τετράγωνα με 15 και 10 στο κέντρο: Ποιος αριθμός λείπει στο τρίτο, με 8, 6, 2, 4;
OLD:
```
alt="Αριθμογρίφος Νο 267"/></a></div>
```
NEW:
```
alt="Τρία τετράγωνα με αριθμούς στις γωνίες και στο κέντρο 15, 10 και ερωτηματικό"/></a></div>
<div style="margin-top:12px;">Σε κάθε τετράγωνο τέσσερις αριθμοί είναι στις γωνίες και ένας στο κέντρο. Ποιος αριθμός μπαίνει στο κέντρο του τρίτου;</div><table style="border-collapse:collapse;margin:12px auto;"><tbody><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">&nbsp;</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">1ο</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">2ο</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">3ο</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">πάνω αριστερά</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">4</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">7</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">8</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">πάνω δεξιά</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">5</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">6</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">6</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">κάτω αριστερά</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">1</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">3</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">2</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">κάτω δεξιά</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">5</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">4</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">4</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">κέντρο</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">15</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">10</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;"><b>;</b></td></tr></tbody></table>
<details><summary>Απάντηση</summary><div>Ένας κανόνας που ταιριάζει: πολλαπλασιάζουμε τους αριθμούς σε κάθε διαγώνιο και αφαιρούμε (πάνω αριστερά × κάτω δεξιά μείον πάνω δεξιά × κάτω αριστερά).<br />4·5 − 5·1 = 20 − 5 = 15<br />7·4 − 6·3 = 28 − 18 = 10<br />8·4 − 6·2 = 32 − 12 = <b>20</b></div></details>
```
Evidence: af1A_rule.py search (linear forms with coefficients −2..2, sums/differences of two products, products of sums): the determinant rule fits with 20; the only other hit is the contrived −a+2b−c+2d (→10)

## 10 — Επτάγωνο με τους αριθμούς 1, 15, 3, 21, 6, 28: Ποιος λείπει στο έβδομο τρίγωνο;
OLD:
```
alt="Αριθμογρίφος Νο 270"/></a></div>
```
NEW:
```
alt="Επτάγωνο χωρισμένο σε επτά τρίγωνα με τους αριθμούς 1, 15, 3, 21, 6, 28 και ερωτηματικό"/></a></div>
<div style="margin-top:12px;">Ένα επτάγωνο χωρίζεται σε επτά τρίγωνα. Με τη φορά των δεικτών του ρολογιού οι αριθμοί είναι 1, 15, 3, 21, 6, 28 και στο έβδομο τρίγωνο, δίπλα στο 1, υπάρχει ερωτηματικό.</div>
<details><summary>Απάντηση</summary><div>Προχωράμε με τη φορά των δεικτών του ρολογιού πηδώντας κάθε φορά ένα τρίγωνο: 1, 3, 6, ;, και στον δεύτερο γύρο 15, 21, 28. Είναι οι τρίγωνοι αριθμοί, με διαφορές 2, 3, 4, 5, 6, 7:<br />1, 3, 6, 10, 15, 21, 28.<br />Λείπει το <b>10</b>.</div></details>
```
Evidence: positions 1,3,5,7 then 2,4,6 give 1,3,6,?,15,21,28 = n(n+1)/2 for n=1..7, n=4 → 10

## 11 — Αν 5 + 4 = 25, 6 + 2 = 18 και 7 + 4 = 35, πόσο κάνει 8 + 1;
OLD:
```
alt="Αριθμογρίφος Νο 271"/></a></div>
```
NEW:
```
alt="Τέσσερις γραμμές: 5+4 = 25, 6+2 = 18, 7+4 = 35, 8+1 = ?"/></a></div>
<div style="margin-top:12px;">Το «+» εδώ σημαίνει κάτι άλλο:</div><div style="text-align:center;">5 + 4 = 25<br />6 + 2 = 18<br />7 + 4 = 35<br />8 + 1 = ;</div>
<details><summary>Απάντηση</summary><div>Ένας κανόνας που ταιριάζει: πολλαπλασιάζουμε τους δύο αριθμούς και προσθέτουμε τον πρώτο.<br />5·4 + 5 = 25<br />6·2 + 6 = 18<br />7·4 + 7 = 35<br />8·1 + 8 = <b>16</b></div></details>
```
Evidence: af1A_rule.py: the only a·xy+bx+cy+d (|a|≤3, others ≤12) that fits is xy+x → 16

## 12 — Πυραμίδα με 2, 3, 4, 8, 11, 20: Ποιος αριθμός λείπει στη σειρά 30, ;, 80, 132;
OLD:
```
alt="Αριθμογρίφος Νο 272"/></a></div>
```
NEW:
```
alt="Πυραμίδα με τέσσερις σειρές αριθμών και ένα ερωτηματικό στην τελευταία"/></a></div>
<div style="margin-top:12px;">Η πυραμίδα έχει τέσσερις σειρές, από πάνω προς τα κάτω:</div><div style="text-align:center;">2<br />3, 4<br />8, 11, 20<br />30, ;, 80, 132</div>
<details><summary>Απάντηση</summary><div>Διαβάζουμε την πυραμίδα σειρά σειρά, από αριστερά προς τα δεξιά: 2, 3, 4, 8, 11, 20, 30, ;, 80, 132. Ένας κανόνας που ταιριάζει: κάθε αριθμός είναι το άθροισμα των δύο προηγούμενων, μείον 1 και συν 1 εναλλάξ.<br />2 + 3 − 1 = 4<br />3 + 4 + 1 = 8<br />4 + 8 − 1 = 11<br />8 + 11 + 1 = 20<br />11 + 20 − 1 = 30<br />20 + 30 + 1 = <b>51</b><br />30 + 51 − 1 = 80<br />51 + 80 + 1 = 132<br />Λείπει το <b>51</b>.</div></details>
```
Evidence: af1A_rule.py: [2, 3, 4, 8, 11, 20, 30, 51, 80, 132] reproduces all 9 given numbers

## 13 — Αν 64 + 1 = 9, 49 + 2 = 9 και 36 + 3 = 9, πόσο κάνει 25 + 4;
OLD:
```
alt="Αριθμογρίφος Νο 274"/></a></div>
```
NEW:
```
alt="Τέσσερις γραμμές: 64+1 = 9, 49+2 = 9, 36+3 = 9, 25+4 = ?"/></a></div>
<div style="margin-top:12px;">Τι κάνει πράγματι το «+» σε αυτές τις γραμμές;</div><div style="text-align:center;">64 + 1 = 9<br />49 + 2 = 9<br />36 + 3 = 9<br />25 + 4 = ;</div>
<details><summary>Απάντηση</summary><div>Οι πρώτοι αριθμοί κάθε γραμμής είναι τέλεια τετράγωνα. Προσθέτουμε την τετραγωνική τους ρίζα και τον δεύτερο αριθμό:<br />√64 + 1 = 8 + 1 = 9<br />√49 + 2 = 7 + 2 = 9<br />√36 + 3 = 6 + 3 = 9<br />√25 + 4 = 5 + 4 = <b>9</b></div></details>
```
Evidence: af1A_rule.py: isqrt(x)+y = [9, 9, 9, 9]

## 14 — Ρόμβοι με αριθμούς: Ποιος λείπει στον τέταρτο με 8 πάνω, 3 αριστερά και 2 δεξιά;
OLD:
```
alt="Αριθμογρίφος Νο 275"
```
NEW:
```
alt="Τέσσερις ρόμβοι με τέσσερις αριθμούς ο καθένας, στον τελευταίο λείπει ο κάτω"
```
Evidence: alt text describes the picture

OLD:
```
" /></a></div>
```
NEW:
```
" /></a></div>
<div style="margin-top:12px;">Κάθε ρόμβος έχει τέσσερις αριθμούς. Ποιος λείπει από τον τέταρτο;</div><table style="border-collapse:collapse;margin:12px auto;"><tbody><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">ρόμβος</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">πάνω</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">αριστερά</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">δεξιά</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">κάτω</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">1ος</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">10</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">4</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">2</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">4</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">2ος</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">12</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">7</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">3</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">2</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">3ος</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">15</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">2</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">5</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">8</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">4ος</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">8</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">3</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">2</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;"><b>;</b></td></tr></tbody></table>
<details><summary>Απάντηση</summary><div>Από τον πάνω αριθμό αφαιρούμε τον αριστερό και τον δεξιό και βρίσκουμε τον κάτω:<br />10 − 4 − 2 = 4<br />12 − 7 − 3 = 2<br />15 − 2 − 5 = 8<br />8 − 3 − 2 = <b>3</b></div></details>
```
Evidence: af1A_rule.py: top−left−right gives 4, 2, 8 and 3 (only fitting value in the search)

## 15 — Κίτρινος, μπλε και πράσινος κύκλος: Ποιοι δύο αριθμοί πάνε με το 20;
OLD:
```
alt="Αριθμογρίφος Νο 276"/></a></div>
```
NEW:
```
alt="Τρεις ομάδες από κίτρινο, πράσινο και μπλε κύκλο με αριθμούς, στην τρίτη λείπουν δύο"/></a></div>
<div style="margin-top:12px;">Σε κάθε ομάδα υπάρχει ένας κίτρινος, ένας μπλε και ένας πράσινος κύκλος. Στην τρίτη λείπουν δύο αριθμοί:</div><table style="border-collapse:collapse;margin:12px auto;"><tbody><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">ομάδα</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">κίτρινος</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">μπλε</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">πράσινος</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">1η</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">14</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">22</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">11</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">2η</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">12</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">20</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">10</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">3η</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">20</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;"><b>;;</b></td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;"><b>;</b></td></tr></tbody></table>
<details><summary>Απάντηση</summary><div>Ένας κανόνας που ταιριάζει: ο μπλε είναι ο κίτρινος συν 8 και ο πράσινος είναι το μισό του μπλε.<br />14 + 8 = 22 και 22 : 2 = 11<br />12 + 8 = 20 και 20 : 2 = 10<br />20 + 8 = <b>28</b> (μπλε) και 28 : 2 = <b>14</b> (πράσινος)</div></details>
```
Evidence: 14+8=22, 22/2=11; 12+8=20, 20/2=10; 20+8=28, 28/2=14

OLD:
```
Ποιος είναι ο αριθμός που λείπει;
```
NEW:
```
Ποιοι είναι οι δύο αριθμοί που λείπουν;
```
Evidence: the picture has two unknowns (? and ??)

## 16 — Αν (4)² = 20, (5)² = 30 και (6)² = 42, πόσο κάνει (7)²;
OLD:
```
alt="Αριθμογρίφος Νο 277"/></a></div>
```
NEW:
```
alt="Τέσσερις γραμμές: (4)² = 20, (5)² = 30, (6)² = 42, (7)² = ?"/></a></div>
<div style="margin-top:12px;">Τα «τετράγωνα» της εικόνας δεν είναι τα συνηθισμένα:</div><div style="text-align:center;">(4)² = 20<br />(5)² = 30<br />(6)² = 42<br />(7)² = ;</div>
<details><summary>Απάντηση</summary><div>Στο πραγματικό τετράγωνο προστίθεται ο ίδιος ο αριθμός, δηλαδή ο αριθμός πολλαπλασιάζεται με τον επόμενό του:<br />16 + 4 = 4·5 = 20<br />25 + 5 = 5·6 = 30<br />36 + 6 = 6·7 = 42<br />49 + 7 = 7·8 = <b>56</b></div></details>
```
Evidence: af1A_rule.py: n²+n = [20, 30, 42, 56]

## 17 — Αν 212 = 25, 213 = 36 και 214 = 47, πόσο κάνει το 215;
OLD:
```
alt="Αριθμογρίφος Νο 278"/></a></div>
```
NEW:
```
alt="Τέσσερις γραμμές: 212 = 25, 213 = 36, 214 = 47, 215 = ??"/></a></div>
<div style="margin-top:12px;">Σε κάθε τριψήφιο αντιστοιχεί ένας διψήφιος:</div><div style="text-align:center;">212 → 25<br />213 → 36<br />214 → 47<br />215 → ;;</div>
<details><summary>Απάντηση</summary><div>Ένας κανόνας που ταιριάζει: πρώτο ψηφίο του αποτελέσματος είναι το τελευταίο ψηφίο του τριψήφιου και δεύτερο είναι το άθροισμα των ψηφίων του.<br />212: 2 και 2 + 1 + 2 = 5, δηλαδή 25<br />213: 3 και 2 + 1 + 3 = 6, δηλαδή 36<br />214: 4 και 2 + 1 + 4 = 7, δηλαδή 47<br />215: 5 και 2 + 1 + 5 = 8, δηλαδή <b>58</b><br />Το ίδιο δίνει και η απλή παρατήρηση ότι τα αποτελέσματα αυξάνονται κατά 11.</div></details>
```
Evidence: af1A_rule.py: [25, 36, 47, 58]; last digit then digit sum: 2|5, 3|6, 4|7, 5|8

## 18 — Αν 9 + 3 = 612, 7 + 4 = 311 και 8 + 7 = 115, πόσο κάνει 6 + 6;
OLD:
```
alt="Αριθμογρίφος No 279"/></a></div>
```
NEW:
```
alt="Τέσσερις γραμμές: 9 + 3 = 612, 7 + 4 = 311, 8 + 7 = 115, 6 + 6 = ?"/></a></div>
<div style="margin-top:12px;">Το «+» κρύβει δύο πράξεις μαζί:</div><div style="text-align:center;">9 + 3 = 612<br />7 + 4 = 311<br />8 + 7 = 115<br />6 + 6 = ;</div>
<details><summary>Απάντηση</summary><div>Γράφουμε τη διαφορά των δύο αριθμών και δίπλα το άθροισμά τους:<br />9 − 3 = 6 και 9 + 3 = 12, δηλαδή 612<br />7 − 4 = 3 και 7 + 4 = 11, δηλαδή 311<br />8 − 7 = 1 και 8 + 7 = 15, δηλαδή 115<br />6 − 6 = 0 και 6 + 6 = 12, δηλαδή <b>012</b>, που ως αριθμός είναι το 12.</div></details>
```
Evidence: af1A_rule.py: ['612', '311', '115', '012']

## 19 — Αν 5625 = 9 και 625 = 7, ποιος αριθμός αντιστοιχεί στο 25;
OLD:
```
alt="Αριθμογρίφος No 280"/></a></div>
```
NEW:
```
alt="Τρεις γραμμές: 5625 = 9, 625 = 7, 25 = ?"/></a></div>
<div style="margin-top:12px;">Κάθε αριθμός προκύπτει από τον προηγούμενο αν σβήσουμε το πρώτο του ψηφίο. Ποιος αριθμός αντιστοιχεί στο 25;</div><div style="text-align:center;">5625 → 9<br />625 → 7<br />25 → ;</div>
```
Evidence: picture read twice; no rule written (see NOANSWER)

## 20 — Τετράγωνο 3×3 με 40, 24, 56, 16, 72, 8, 48, 32: Ποιος αριθμός είναι στο κέντρο;
OLD:
```
alt="Αριθμογρίφος Νο 281"/></a></div>
```
NEW:
```
alt="Τετράγωνο 3×3 με τους αριθμούς 40, 24, 56, 16, 72, 8, 48, 32 και ερωτηματικό στο κέντρο"/></a></div>
<div style="margin-top:12px;">Στο τετράγωνο 3×3 λείπει ο αριθμός του κέντρου:</div><table style="border-collapse:collapse;margin:12px auto;"><tbody><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">40</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">24</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">56</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">16</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;"><b>;</b></td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">72</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">8</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">48</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">32</td></tr></tbody></table>
<details><summary>Απάντηση</summary><div>Ένας κανόνας που ταιριάζει: στα εννέα τετραγωνάκια βρίσκονται, ανακατεμένα, τα εννέα πρώτα πολλαπλάσια του 8, δηλαδή 8, 16, 24, 32, 40, 48, 56, 64, 72. Από αυτά λείπει το <b>64</b>.</div></details>
```
Evidence: sorted: 8,16,24,32,40,48,56,72 = 8·{1,…,7,9}; missing 8·8 = 64

## 21 — Αν 11 × 5 = 11, 21 × 6 = 20 και 31 × 7 = 31, πόσο κάνει 51 × 9;
OLD:
```
alt="Αριθμογρίφος No 284"/></a></div>
```
NEW:
```
alt="Τέσσερις γραμμές: 11 × 5 = 11, 21 × 6 = 20, 31 × 7 = 31, 51 × 9 = ?"/></a></div>
<div style="margin-top:12px;">Το «×» εδώ δεν είναι ο γνωστός πολλαπλασιασμός:</div><div style="text-align:center;">11 × 5 = 11<br />21 × 6 = 20<br />31 × 7 = 31<br />51 × 9 = ;</div>
<details><summary>Απάντηση</summary><div>Ένας κανόνας που ταιριάζει: πολλαπλασιάζουμε το άθροισμα των ψηφίων του πρώτου αριθμού με τον δεύτερο και προσθέτουμε το πρώτο ψηφίο.<br />(1 + 1)·5 + 1 = 11<br />(2 + 1)·6 + 2 = 20<br />(3 + 1)·7 + 3 = 31<br />(5 + 1)·9 + 5 = <b>59</b></div></details>
```
Evidence: af1A_rule.py: [11, 20, 31, 59]; every fitting form a·xy+bx+cy+d of the search gives 59

## 22 — Οκτάγωνο με 60, 10, ;, 9, 45, 5, 30, 6 γύρω του: Ποιος αριθμός λείπει;
OLD:
```
alt="Αριθμογρίφος Νο 287"/></a></div>
```
NEW:
```
alt="Οκτάγωνο με τους αριθμούς 60, 10, ερωτηματικό, 9, 45, 5, 30, 6 γύρω του"/></a></div>
<div style="margin-top:12px;">Γύρω από ένα οκτάγωνο υπάρχουν κόκκινοι και μπλε αριθμοί εναλλάξ. Με τη φορά των δεικτών του ρολογιού, ξεκινώντας από πάνω, είναι: 60 (κόκκινο), 10 (μπλε), ; (κόκκινο), 9 (μπλε), 45 (κόκκινο), 5 (μπλε), 30 (κόκκινο), 6 (μπλε).</div>
<details><summary>Απάντηση</summary><div>Κάθε κόκκινος αριθμός είναι το γινόμενο των δύο γειτονικών μπλε:<br />6·10 = 60<br />9·5 = 45<br />5·6 = 30<br />10·9 = <b>90</b></div></details>
```
Evidence: 6·10=60, 9·5=45, 5·6=30, 10·9=90

## 23 — Σκάλα με 4, 3–7, 2–5–12 και 1–;–8–20: Ποιος αριθμός λείπει στην κάτω σειρά;
OLD:
```
alt="Αριθμογρίφος Νο 289"/></a></div>
```
NEW:
```
alt="Σκάλα από κουτάκια με αριθμούς, στην κάτω σειρά 1, ερωτηματικό, 8, 20"/></a></div>
<div style="margin-top:12px;">Τα κουτάκια σχηματίζουν σκάλα με τέσσερις σειρές:</div><table style="border-collapse:collapse;margin:12px auto;"><tbody><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">4</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">3</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">7</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">2</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">5</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">12</td></tr><tr><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">1</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;"><b>;</b></td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">8</td><td style="border:1px solid #90a4ae;padding:4px 9px;text-align:center;">20</td></tr></tbody></table>
<details><summary>Απάντηση</summary><div>Κάθε αριθμός, εκτός από την πρώτη στήλη, είναι το άθροισμα του αριστερού του και εκείνου που βρίσκεται πάνω από τον αριστερό του:<br />3 + 4 = 7<br />2 + 3 = 5 και 5 + 7 = 12<br />8 + 12 = 20<br />Άρα στη θέση του ερωτηματικού είναι 1 + 2 = <b>3</b>. Επαλήθευση: 3 + 5 = 8.</div></details>
```
Evidence: left + above-left: 3+4=7, 2+3=5, 5+7=12, 1+2=3, 3+5=8, 8+12=20

## 24 — Τέσσερις ευθείες και οκτώ τομείς: Ποιος αριθμός λείπει στην άκρη, δίπλα στο 5 και το 18;
OLD:
```
alt="Αριθμογρίφος Νο 290"/></a></div>
```
NEW:
```
alt="Τέσσερις ευθείες από κοινό κέντρο με αριθμούς στις άκρες και στους τομείς"/></a></div>
<div style="margin-top:12px;">Τέσσερις ευθείες περνούν από το ίδιο σημείο και σχηματίζουν οκτώ τομείς. Με τη φορά των δεικτών του ρολογιού, ξεκινώντας από πάνω:<br />στις άκρες των ευθειών: 7, 5, ;, 18, 17, 21, 16, 6·<br />στους τομείς: 9 (ανάμεσα στο 7 και το 5), 12, 4, 2, 5, 0, 10, 8.</div>
<details><summary>Απάντηση</summary><div>Ο αριθμός στην άκρη μιας ευθείας είναι το άθροισμα των δύο τομέων που ακουμπούν στην αντίθετη άκρη της:<br />7 = 2 + 5<br />5 = 5 + 0<br />18 = 10 + 8<br />17 = 8 + 9<br />21 = 9 + 12<br />16 = 12 + 4<br />6 = 4 + 2<br />Απέναντι από το ερωτηματικό είναι οι τομείς 0 και 10, άρα λείπει το 0 + 10 = <b>10</b>.</div></details>
```
Evidence: af1A_rule.py #24: all 7 outer numbers equal the sum of the two opposite sectors; missing = 10

## 25 — Κύκλοι ενωμένοι με γραμμές: Ποιος αριθμός ταιριάζει στον μαύρο κύκλο;
OLD:
```
alt="▪Αριθμογρίφος - 292"/></a></div>
```
NEW:
```
alt="Δίκτυο από χρωματιστούς κύκλους με αριθμούς, ενωμένους με γραμμές, και έναν μαύρο κύκλο με ερωτηματικό"/></a></div>
<div style="margin-top:12px;">Δεκατέσσερις κύκλοι με αριθμούς και ένας μαύρος ενώνονται με γραμμές. Ο μαύρος κύκλος με το ερωτηματικό ενώνεται με το γαλάζιο 3 (πάνω), το κιτρινοπράσινο 2 (πάνω), το 5, το γαλάζιο 6 και το 3 στα δεξιά του. Ποιος αριθμός του ταιριάζει;</div>
<details><summary>Απάντηση</summary><div>Ο αριθμός κάθε κύκλου δείχνει πόσες γραμμές ξεκινούν από αυτόν. Για παράδειγμα, από το 6 ξεκινούν έξι γραμμές, από το 5 πέντε και από κάθε 1 μία. Ο κανόνας ισχύει και για τους δεκατέσσερις κύκλους με αριθμό.<br />Από τον μαύρο κύκλο ξεκινούν πέντε γραμμές, άρα λείπει το <b>5</b>.</div></details>
```
Evidence: edge list typed from the picture (21 edges): degree = printed number for all 14 numbered circles, degree of the black circle = 5

## NOANSWER 19
Post 3376719235445454073: 5625 = 9, 625 = 7, 25 = ?. Tried: digit sums/products, all +,−,× between the digits (5−6+2·5 = 9, 6·2−5 = 7: different signs, no common rule), square roots (75, 25, 5), blocks of two digits, divisors, digit counts, letters and strokes; two web searches without a hit. Fits such as «2·(number of digits)+1» (→5) and «half the digit sum rounded up» (→4) have as much freedom as data and give different numbers, so no answer was written; statement and data are typed.

## TITLE 0: Οκτώ γράμματα για τους αριθμούς 1–8: Α·Δ = 3·Ζ, Γ·Ε = Ζ + Η, Δ + Ε = Γ
## TITLE 1: Αριθμοί 1–25 σε τετράγωνο 5×5: Οι διαδοχικοί γειτονεύουν
## TITLE 2: Σύμβολα ♥, x, #, @ σε τετράγωνο 4×4: Ποιο είναι το άθροισμα της τρίτης γραμμής;
## TITLE 3: Σειρές από 2, 3, 4, 15, 12 έως 6, 7, 8, ;, 56: Ποιος αριθμός λείπει;
## TITLE 4: Τρεις γραμμές αριθμών (1, 3, 7, 3, 11, …): Ποια είναι η ενδέκατη στήλη;
## TITLE 5: Αν 1053 = 9, 2351 = 11, 5203 = 10 και 3062 = 11, πόσο κάνει το 1032;
## TITLE 6: Αν 1 + 4 = 5, 2 + 5 = 12 και 3 + 6 = 21, πόσο κάνει 8 + 11;
## TITLE 7: Αν 1112 = 24, 1113 = 35, 1114 = 46 και 1115 = 57, πόσο κάνει το 1117;
## TITLE 8: Ο έβδομος αριθμός στο χωρισμένο επτάγωνο με 1, 15, 3, 21, 6 και 28
## TITLE 9: Τρία τετράγωνα με 15 και 10 στο κέντρο: Ποιος αριθμός λείπει στο τρίτο, με 8, 6, 2, 4;
## TITLE 10: Επτάγωνο με τους αριθμούς 1, 15, 3, 21, 6, 28: Ποιος λείπει στο έβδομο τρίγωνο;
## TITLE 11: Αν 5 + 4 = 25, 6 + 2 = 18 και 7 + 4 = 35, πόσο κάνει 8 + 1;
## TITLE 12: Πυραμίδα με 2, 3, 4, 8, 11, 20: Ποιος αριθμός λείπει στη σειρά 30, ;, 80, 132;
## TITLE 13: Αν 64 + 1 = 9, 49 + 2 = 9 και 36 + 3 = 9, πόσο κάνει 25 + 4;
## TITLE 14: Ρόμβοι με αριθμούς: Ποιος λείπει στον τέταρτο με 8 πάνω, 3 αριστερά και 2 δεξιά;
## TITLE 15: Κίτρινος, μπλε και πράσινος κύκλος: Ποιοι δύο αριθμοί πάνε με το 20;
## TITLE 16: Αν (4)² = 20, (5)² = 30 και (6)² = 42, πόσο κάνει (7)²;
## TITLE 17: Αν 212 = 25, 213 = 36 και 214 = 47, πόσο κάνει το 215;
## TITLE 18: Αν 9 + 3 = 612, 7 + 4 = 311 και 8 + 7 = 115, πόσο κάνει 6 + 6;
## TITLE 19: Αν 5625 = 9 και 625 = 7, ποιος αριθμός αντιστοιχεί στο 25;
## TITLE 20: Τετράγωνο 3×3 με 40, 24, 56, 16, 72, 8, 48, 32: Ποιος αριθμός είναι στο κέντρο;
## TITLE 21: Αν 11 × 5 = 11, 21 × 6 = 20 και 31 × 7 = 31, πόσο κάνει 51 × 9;
## TITLE 22: Οκτάγωνο με 60, 10, ;, 9, 45, 5, 30, 6 γύρω του: Ποιος αριθμός λείπει;
## TITLE 23: Σκάλα με 4, 3–7, 2–5–12 και 1–;–8–20: Ποιος αριθμός λείπει στην κάτω σειρά;
## TITLE 24: Τέσσερις ευθείες και οκτώ τομείς: Ποιος αριθμός λείπει στην άκρη, δίπλα στο 5 και το 18;
## TITLE 25: Κύκλοι ενωμένοι με γραμμές: Ποιος αριθμός ταιριάζει στον μαύρο κύκλο;

## UNVERIFIED
None.

## NOTES
- 0: the post did not say that the letters are the numbers 1–8 (visible only from the 8×8 table) nor that ΑΔ, ΓΕ are products; added. As two-digit numbers there is no solution.
- 1: the picture is not a magic square (0 solutions with sum 65). The rule «consecutive numbers side by side» gives exactly one filling; the rule was not in the post, it is my reading.
- 6: two usual readings (96 and 40), both are named in the answer.
- 7: 1116 is missing in the picture's list; the answer 79 says so.
- 20, 24: the pictures carry the mark «World of Engineering»; left as they are.
- 8: deleted as duplicate, so no edits; title and DESC are given only for completeness.

## DESC
- 0: Οκτώ γράμματα, από το Α έως το Θ, παριστάνουν τους αριθμούς 1 έως 8· πέντε ισότητες και ένας πίνακας 8×8 βοηθούν να βρεθούν.
- 1: Σε ένα τετράγωνο 5×5 δίνονται δέκα αριθμοί, ανάμεσά τους οι 24, 13 και 2, και ζητείται να μπουν οι υπόλοιποι από το 1 έως το 25.
- 2: Σε τετράγωνο 4×4 με τέσσερα σύμβολα δίνονται τα αθροίσματα στηλών 36, 40, 50, 23 και τριών γραμμών· ζητείται το άθροισμα της τρίτης γραμμής.
- 3: Πέντε σειρές αριθμών, από 2, 3, 4, 15, 12 έως 5, 6, 7, 66, 42, ακολουθούν τον ίδιο κανόνα· ζητείται ο τέταρτος αριθμός στη σειρά με 6, 7, 8 και 56.
- 4: Πίνακας με τρεις γραμμές από δέκα αριθμούς, που αρχίζουν με 1, 3, 7 και 2, 5, 2 και 3, 1, 5· ζητούνται οι τρεις αριθμοί της τελευταίας στήλης.
- 5: Σε τέσσερις τετραψήφιους αριθμούς, όπως 1053 και 2351, αντιστοιχίζονται οι 9, 11, 10 και 11· ζητείται τι αντιστοιχεί στον 1032.
- 6: Τρεις παράξενες προσθέσεις, 1 + 4 = 5, 2 + 5 = 12 και 3 + 6 = 21, ακολουθούν έναν κανόνα· ζητείται το αποτέλεσμα για 8 + 11.
- 7: Στους αριθμούς 1112, 1113, 1114 και 1115 αντιστοιχούν οι 24, 35, 46 και 57· ζητείται ο αριθμός που αντιστοιχεί στον 1117.
- 8: Επτάγωνο με επτά τρίγωνα και τους αριθμούς 1, 15, 3, 21, 6 και 28· ζητείται ο αριθμός στο τρίγωνο με το ερωτηματικό.
- 9: Τρία τετράγωνα έχουν τέσσερις αριθμούς στις γωνίες· στα δύο πρώτα το κέντρο είναι 15 και 10 και ζητείται το κέντρο του τρίτου, με γωνίες 8, 6, 2, 4.
- 10: Ένα επτάγωνο χωρισμένο σε επτά τρίγωνα περιέχει γύρω γύρω τους αριθμούς 1, 15, 3, 21, 6 και 28· ζητείται ο έβδομος.
- 11: Δίνονται οι παράξενες προσθέσεις 5 + 4 = 25, 6 + 2 = 18 και 7 + 4 = 35· ζητείται το αποτέλεσμα για 8 + 1.
- 12: Πυραμίδα με τέσσερις σειρές, 2, μετά 3 και 4, μετά 8, 11, 20 και τέλος 30, ένα ερωτηματικό, 80, 132· ζητείται ο αριθμός που λείπει.
- 13: Τρεις παράξενες προσθέσεις, 64 + 1, 49 + 2 και 36 + 3, δίνουν όλες 9· ζητείται το αποτέλεσμα για 25 + 4.
- 14: Τέσσερις ρόμβοι έχουν από τέσσερις αριθμούς, ο πρώτος 10, 4, 2 και 4· στον τέταρτο φαίνονται οι 8, 3, 2 και ζητείται ο κάτω αριθμός.
- 15: Τρεις ομάδες από κίτρινο, μπλε και πράσινο κύκλο· οι δύο πρώτες έχουν 14, 22, 11 και 12, 20, 10, στην τρίτη δίνεται μόνο το 20 στον κίτρινο.
- 16: Με έναν παράξενο κανόνα τα «τετράγωνα» των 4, 5 και 6 είναι 20, 30 και 42· ζητείται το αντίστοιχο για το 7.
- 17: Στους αριθμούς 212, 213 και 214 αντιστοιχούν οι 25, 36 και 47· ζητείται ο διψήφιος που αντιστοιχεί στον 215.
- 18: Τρεις παράξενες προσθέσεις, 9 + 3 = 612, 7 + 4 = 311 και 8 + 7 = 115, ακολουθούν τον ίδιο κανόνα· ζητείται τι δίνει το 6 + 6.
- 19: Στον αριθμό 5625 αντιστοιχεί το 9 και στον 625 το 7· ζητείται ο αριθμός που αντιστοιχεί στο 25.
- 20: Τετράγωνο 3×3 με γραμμές 40, 24, 56 και 16, ένα ερωτηματικό, 72 και 8, 48, 32· ζητείται ο αριθμός στο κέντρο.
- 21: Τρεις παράξενοι πολλαπλασιασμοί, 11 × 5 = 11, 21 × 6 = 20 και 31 × 7 = 31, ακολουθούν έναν κανόνα· ζητείται τι δίνει το 51 × 9.
- 22: Γύρω από ένα οκτάγωνο εναλλάσσονται οι κόκκινοι 60, 45, 30 και οι μπλε 10, 9, 5, 6· ζητείται ο κόκκινος ανάμεσα στο 10 και το 9.
- 23: Σκάλα από δέκα κουτάκια με σειρές 4, μετά 3 και 7, μετά 2, 5, 12 και τέλος 1, ένα ερωτηματικό, 8, 20· ζητείται ο αριθμός που λείπει.
- 24: Τέσσερις ευθείες με κοινό κέντρο έχουν στις άκρες 7, 5, 18, 17, 21, 16, 6 και στους τομείς οκτώ αριθμούς· ζητείται ο όγδοος στην άκρη.
- 25: Δίκτυο από χρωματιστούς κύκλους με αριθμούς από το 1 έως το 6, ενωμένους με γραμμές· ζητείται ο αριθμός του μαύρου κύκλου.
