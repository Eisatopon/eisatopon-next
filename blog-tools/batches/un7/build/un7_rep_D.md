# un7 group D: posts 75–100

## DUP un7#86 263451289877169908 live 3071794062535913364
KEEP 3071794062535913364, DELETE un7#86 263451289877169908. Same inequality √(a²+(1−b)²)+√(b²+(1−c)²)+√(c²+(1−a)²) ≥ 3√2/2; #86 is only a picture. Its source line («KöMaL 1998», as printed in the picture) and the answer go into the kept post, un7_live_D.md.

## DUP un7#90 4930586051446145297 live 8324419454161228959
KEEP 8324419454161228959, DELETE un7#90 4930586051446145297. Same system x + y² = y³, y + x² = x³; #90 is only a picture, the kept post has the text and the source (Kyrgyzstan 2009). Answer for the kept post in un7_live_D.md.

## DUP un7#91 7411175185246367057 un8#37 1185537469401586856
KEEP un8#37 1185537469401586856, DELETE un7#91 7411175185246367057. The system of the picture #91 is the third problem of un8#37, which has it typed. The checked solution for the group of un8 is in the NOTES.

## DUP un7#97 1315678701158721476 live 1289223093213263305
KEEP 1289223093213263305, DELETE un7#97 1315678701158721476. Same two hexagons in a parallelogram; the kept post states exactly how the hexagons are inscribed, #97 says only «όπως φαίνεται στο σχήμα». Source and answer for the kept post in un7_live_D.md.

## DUP 440769937790439999 live 1289223093213263305
KEEP 1289223093213263305, DELETE 440769937790439999 (live, «Εγγεγραμμένα εξάγωνα: Ποιο είναι μεγαλύτερο;», https://www.eisatopon.gr/2022/04/blog-post_27.html, outside the batch). A third copy of the hexagon problem, with a sentence broken by the picture.

The kept posts outside the batch answer 200 (curl). Looked at and kept as different: #77 (all positive numbers, lower bound 2) and 416400327094315454 (sides of a triangle, 3/2 and 4π/5); #100 (full calculation) and 1897130489551793943 (Putnam 1968, links to #100 for the calculation).

## 75 — 4Σ(x²+y²)z + 4xyzΣ… ≥ 27xyz
OLD:
```
alt="Ανισότητες²: Εικόνες και Εξισώσεις"
```
NEW:
```
alt="Διπλή εικόνα: αριστερά παιδιά παίζουν σε ποτάμι ανάμεσα σε δέντρα, δεξιά άνθρωποι με δοχεία νερού σε ξερή, σκασμένη γη"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
$$ \sum_{cyci} (x^2+y^2)z + \sum_{cyci} \frac{xy}{(x+y)^2} \ge 27xyz. $$
```
NEW:
```
$$\begin{aligned}&amp;4\sum_{cyc}(x^2+y^2)z\\ &amp;\quad+4xyz\sum_{cyc}\frac{xy}{(x+y)^2}\ge 27xyz.\end{aligned}$$ Τα αθροίσματα είναι κυκλικά: οι άλλοι δύο όροι προκύπτουν με την αλλαγή $x\to y\to z\to x$.
```
Evidence: ERROR in the statement. python (un7D_calc.py): for x=y=z=1 left minus right of the old formula = −20.25, so it is false. The source, https://www.cut-the-knot.org/m/Algebra/CyclicInequalityInThreeVariables8.shtml , prints the same faulty line, but its solution begins «Dividing by xyz throughout, we get an equivalent inequality: 4Σ(x/y+y/x)+4Σ 1/(x/y+y/x+2) ≥ 27», i.e. the factors 4 and xyz were lost. Corrected form, 10⁶ random triples: minimum of (left side)/xyz = 27.00004.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Διαιρούμε με $xyz\gt 0$. Αρκεί $$4\sum_{cyc}\Big(\frac xy+\frac yx\Big)+4\sum_{cyc}\frac{xy}{(x+y)^2}\ge 27.$$</p>
<p style="text-align: justify;">Θέτουμε $\alpha=\dfrac xy+\dfrac yx\ge 2$. Τότε $\dfrac{(x+y)^2}{xy}=\alpha+2$. Για κάθε ζευγάρι μεταβλητών ισχύει $$4\alpha+\frac{4}{\alpha+2}\ge 9,$$ γιατί μετά την απαλοιφή του παρονομαστή γράφεται $(\alpha-2)(4\alpha+7)\ge 0$.</p>
<p style="text-align: justify;">Προσθέτουμε τις τρεις ανισότητες, μία για κάθε ζευγάρι. Η ισότητα ισχύει μόνο για $x=y=z$.</p>
</details>
</article>
```
Evidence: python: 4a(a+2)+4−9(a+2) = (a−2)(4a+7).

## 76 — 2(a+b+c)/√(abc)
OLD:
```
alt="Ανισότητες²: Εικόνες και Εξισώσεις"
```
NEW:
```
alt="Διπλή εικόνα: αριστερά μαθητές σε φωτεινή βιβλιοθήκη, δεξιά μαθητές σε πλίνθινη αίθουσα με έναν παλιό υπολογιστή"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
$$ \frac{2(a+b+c)}{abc} \ge \sum_{cyci} \left( \sqrt{\frac{a+b}{2ac}} + \sqrt{\frac{2a}{c(a+b)}} \right). $$
```
NEW:
```
$$\begin{aligned}&amp;\frac{2(a+b+c)}{\sqrt{abc}}\\ &amp;\ \ge\sum_{cyc}\left(\sqrt{\frac{a+b}{2ac}}+\sqrt{\frac{2a}{c(a+b)}}\right).\end{aligned}$$ Το άθροισμα είναι κυκλικό: οι άλλοι δύο όροι προκύπτουν με την αλλαγή $a\to b\to c\to a$.
```
Evidence: ERROR in the statement. python: for a=b=c=2 the old left side minus right side = −2.7426, false. The source https://www.cut-the-knot.org/m/Algebra/CyclicInequalityInThreeVariables6.shtml has the same misprint in the statement, but both printed solutions prove «… ≤ 2(a+b+c)/√(abc), as required». With √(abc) the inequality is homogeneous; for abc=1 (no loss of generality) 10⁶ random triples give a minimum difference 6·10⁻⁸ ≥ 0.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Πολλαπλασιάζουμε και τα δύο μέλη με $\sqrt{abc}$. Η πρώτη ρίζα γίνεται $\sqrt{b\cdot\dfrac{a+b}{2}}$ και η δεύτερη $\sqrt{a\cdot\dfrac{2ab}{a+b}}$.</p>
<p style="text-align: justify;">Από την ανισότητα αριθμητικού–γεωμετρικού μέσου έχουμε $$\sqrt{b\cdot\frac{a+b}{2}}\le\frac12\Big(b+\frac{a+b}{2}\Big)=\frac{a+3b}{4}.$$ Επειδή $\dfrac{2ab}{a+b}\le\dfrac{a+b}{2}$, έχουμε και $$\sqrt{a\cdot\frac{2ab}{a+b}}\le\frac12\Big(a+\frac{a+b}{2}\Big)=\frac{3a+b}{4}.$$</p>
<p style="text-align: justify;">Το άθροισμα των δύο ριζών είναι λοιπόν το πολύ $a+b$. Κυκλικά, το δεξί μέλος είναι το πολύ $(a+b)+(b+c)+(c+a)=2(a+b+c)$. Η ισότητα ισχύει για $a=b=c$.</p>
</details>
</article>
```
Evidence: (a+3b)/4 + (3a+b)/4 = a+b; numerical check above.

## 77 — roots of a/(b+c)
OLD:
```
alt="Ανισότητες²: Εικόνες και Εξισώσεις"
```
NEW:
```
alt="Διπλή εικόνα μιας πόλης: αριστερά ουρανοξύστες και πάρκα, δεξιά παλιές πολυκατοικίες και δρόμος γεμάτος αυτοκίνητα"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Από την ανισότητα αριθμητικού–γεωμετρικού μέσου είναι $$\sqrt{\frac{b+c}{a}}\le\frac12\Big(\frac{b+c}{a}+1\Big)=\frac{a+b+c}{2a}.$$ Άρα $\sqrt{\dfrac{a}{b+c}}\ge\dfrac{2a}{a+b+c}$.</p>
<p style="text-align: justify;">Προσθέτουμε τις τρεις όμοιες σχέσεις και το άθροισμα είναι τουλάχιστον $\dfrac{2(a+b+c)}{a+b+c}=2$.</p>
<p style="text-align: justify;">Η ισότητα θα απαιτούσε $a=b+c$, $b=c+a$ και $c=a+b$, άρα $a+b+c=0$, που είναι αδύνατο για θετικούς αριθμούς. Το άθροισμα είναι επομένως πάντα μεγαλύτερο από $2$. Πλησιάζει όσο θέλουμε το $2$ όταν $a=b$ και $c\to 0$.</p>
</details>
</article>
```
Evidence: python: minimum over 10⁶ random triples 2.0331 > 2; for a=b, c→0: 1+1+0. Same argument in https://www.cut-the-knot.org/m/Algebra/CyclicInequalityInThreeVariables3.shtml .

## 78 — c ≥ b ≥ a
OLD:
```
alt="Ανισότητες²: Εικόνες και Εξισώσεις"
```
NEW:
```
alt="Διπλή εικόνα από ψηλά: αριστερά πόλη με ουρανοξύστες και δέντρα, δεξιά παραγκούπολη με χωματόδρομο"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
$$ \frac{a}{b} + \frac{b}{c} + \frac{c}{a} \ge \frac{\sqrt{3(a^2+b^2+c^2)} \cdot (a+b+c)}{ab+bc+ca}. $$
```
NEW:
```
$$\begin{aligned}&amp;\frac{a}{b}+\frac{b}{c}+\frac{c}{a}\\ &amp;\ \ge\frac{\sqrt{3(a^2+b^2+c^2)}\,(a+b+c)}{ab+bc+ca}.\end{aligned}$$
```
Evidence: Layout: the formula did not fit a 390 px screen on one line. Statement true: 10⁶ random ordered triples, minimum difference 5.6·10⁻⁸ ≥ 0; same statement in https://www.cut-the-knot.org/m/Algebra/CyclicInequalityInThreeVariables5.shtml .

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε $X=\dfrac ab+\dfrac bc+\dfrac ca$, $Y=\dfrac ba+\dfrac cb+\dfrac ac$ και $q=ab+bc+ca$. Είναι $$X-Y=\frac{(b-a)(c-b)(c-a)}{abc}\ge 0,$$ άρα $X\ge\dfrac{X+Y}{2}$.</p>
<p style="text-align: justify;">Για το δεξί μέλος $\Delta$ ισχύει, από την ανισότητα αριθμητικού–γεωμετρικού μέσου, $$\Delta\le\frac{3(a^2+b^2+c^2)+(a+b+c)^2}{2q}.$$ Αρκεί λοιπόν το $\dfrac{X+Y}{2}$ να είναι τουλάχιστον ίσο με το τελευταίο κλάσμα.</p>
<p style="text-align: justify;">Μετά τις πράξεις η διαφορά τους γράφεται $$\frac{S_a(b-c)^2+S_b(c-a)^2+S_c(a-b)^2}{2abc\,q},$$ όπου $$\begin{aligned}S_a&amp;=a(ca+ab-bc),\\ S_b&amp;=b(ab+bc-ca),\\ S_c&amp;=c(bc+ca-ab).\end{aligned}$$</p>
<p style="text-align: justify;">Αφού $a\le b\le c$, είναι $S_b\ge 0$, $S_c\ge 0$ και $(c-a)^2\ge(b-c)^2$. Επίσης $$S_a+S_b=c(a-b)^2+ab(a+b)\gt 0.$$ Άρα ο αριθμητής είναι τουλάχιστον $(S_a+S_b)(b-c)^2+S_c(a-b)^2\ge 0$. Η ισότητα ισχύει για $a=b=c$.</p>
</details>
</article>
```
Evidence: sympy (un7D_calc.py): «78 ident 0», X−Y = −(a−b)(a−c)(b−c)/(abc), S_a+S_b − (c(a−b)²+ab(a+b)) = 0, (3Σa²+p²)/(2q) = 2p²/q − 3.

## 79 — 10a³/(3a²+7bc)
OLD:
```
alt="Ανισότητες²: Εικόνες και Εξισώσεις"
```
NEW:
```
alt="Διπλή εικόνα νοσοκομείου: αριστερά σύγχρονος θάλαμος με μηχανήματα, δεξιά παλιά αίθουσα με μεγάλη ουρά ασθενών"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
$$ \frac{10a^3}{3a^2 + 7bc} + \frac{10b^3}{3b^2 + 7ca} + \frac{10c^3}{3c^2 + 7ab} \ge a + b + c. $$
```
NEW:
```
$$\begin{aligned}&amp;\frac{10a^3}{3a^2+7bc}+\frac{10b^3}{3b^2+7ca}\\ &amp;\quad+\frac{10c^3}{3c^2+7ab}\ge a+b+c.\end{aligned}$$
```
Evidence: Layout: the formula did not fit a 390 px screen on one line. Statement true: 10⁶ random triples, minimum of left/right 1.0000001.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Γράφουμε $\dfrac{a^3}{3a^2+7bc}=\dfrac{a^4}{3a^3+7abc}$ και όμοια τα άλλα κλάσματα. Από την ανισότητα Cauchy–Schwarz (μορφή Engel) το αριστερό μέλος είναι τουλάχιστον $$\frac{10(a^2+b^2+c^2)^2}{3(a^3+b^3+c^3)+21abc}.$$</p>
<p style="text-align: justify;">Αρκεί $$\begin{aligned}&amp;10(a^2+b^2+c^2)^2\\ &amp;\ \ge(a+b+c)\big(3(a^3+b^3+c^3)+21abc\big).\end{aligned}$$ Θέτουμε $K=a^4+b^4+c^4$, $M=a^2b^2+b^2c^2+c^2a^2$, $N=abc(a+b+c)$ και $T$ το άθροισμα των όρων $a^3b+ab^3$ για τα τρία ζευγάρια. Η σχέση γίνεται $7K+20M-3T-21N\ge 0$.</p>
<p style="text-align: justify;">Ισχύει $a^3b+ab^3\le a^4+b^4$, άρα $T\le 2K$. Ισχύει επίσης $K\ge M\ge N$. Επομένως $$\begin{aligned}&amp;7K+20M-3T-21N\\ &amp;\quad\ge K+20M-21N\ge 0.\end{aligned}$$ Η ισότητα ισχύει για $a=b=c$.</p>
</details>
</article>
```
Evidence: sympy: «79 exp 0» (the expansion 7K+20M−3T−21N).

## 80 — a³/(b²(5a+2b))
OLD:
```
alt="Ανισότητες²: Εικόνες και Εξισώσεις"
```
NEW:
```
alt="Διπλή εικόνα κουζίνας: αριστερά οικογένεια σε φωτεινό τραπέζι, δεξιά μητέρα με δύο παιδιά σε φθαρμένο, σκοτεινό δωμάτιο"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
$$ \frac{a^3}{b^2(5a + 2b)} + \frac{b^3}{c^2(5b + 2c)} + \frac{c^3}{a^2(5c + 2a)} \ge \frac{3}{7}. $$
```
NEW:
```
$$\begin{aligned}&amp;\frac{a^3}{b^2(5a+2b)}+\frac{b^3}{c^2(5b+2c)}\\ &amp;\quad+\frac{c^3}{a^2(5c+2a)}\ge\frac37.\end{aligned}$$
```
Evidence: Layout: the formula did not fit a 390 px screen on one line. Statement true: 10⁶ random triples, minimum 0.4285715 (3/7 = 0.4285714).

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε $x=\dfrac ab$, $y=\dfrac bc$, $z=\dfrac ca$. Τότε $xyz=1$, άρα $x+y+z\ge 3$, και το πρώτο κλάσμα γίνεται $\dfrac{x^3}{5x+2}$.</p>
<p style="text-align: justify;">Από την ανισότητα αριθμητικού–γεωμετρικού μέσου για τρεις όρους έχουμε $$\frac{x^3}{5x+2}+\frac{5x+2}{49}+\frac17\ge 3\sqrt[3]{\frac{x^3}{343}}=\frac{3x}{7},$$ δηλαδή $\dfrac{x^3}{5x+2}\ge\dfrac{16x-9}{49}$.</p>
<p style="text-align: justify;">Προσθέτουμε τις τρεις σχέσεις: $$\frac{16(x+y+z)-27}{49}\ge\frac{48-27}{49}=\frac37.$$ Η ισότητα ισχύει για $a=b=c$.</p>
</details>
</article>
```
Evidence: 3x/7 − (5x+2)/49 − 1/7 = (16x−9)/49; 49·7 = 343.

## 81 — Baltic Way 2011
OLD:
```
<span style="font-size: x-large;">$\frac{a}{a^3+8}+\frac{b}{b^3+8}+\frac{c}{c^3+8}+\frac{d}{d^3+8}\le\frac{4}{9}$</span>.
```
NEW:
```
$$\begin{aligned}&amp;\frac{a}{a^3+8}+\frac{b}{b^3+8}\\ &amp;\quad+\frac{c}{c^3+8}+\frac{d}{d^3+8}\le\frac49.\end{aligned}$$
```
Evidence: Layout: the formula did not fit a 390 px screen on one line. Statement true: 10⁶ random quadruples with sum 4, maximum 0.44443 ≤ 4/9. Official solutions: https://www.math.olympiaadid.ut.ee/eng/archive/bw/bw11sol.pdf

OLD:
```
<div style="text-align: left;">
<span style="background-color: #38761d; color: #ffe599; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;&nbsp;www.eisatopon.blogspot.com &nbsp;</span><span style="background-color: red; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: white;">&nbsp;&nbsp;</span><span style="color: white;">&nbsp;</span></span></div>

```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Από την ανισότητα αριθμητικού–γεωμετρικού μέσου είναι $a^3+2=a^3+1+1\ge 3a$. Άρα $a^3+8\ge 3a+6$ και $$\frac{a}{a^3+8}\le\frac{a}{3(a+2)}=\frac13\Big(1-\frac{2}{a+2}\Big).$$</p>
<p style="text-align: justify;">Οι αριθμοί $a+2$, $b+2$, $c+2$, $d+2$ έχουν άθροισμα $12$. Από την ανισότητα Cauchy–Schwarz το άθροισμα των αντιστρόφων τους είναι τουλάχιστον $\dfrac{16}{12}=\dfrac43$.</p>
<p style="text-align: justify;">Το αριστερό μέλος είναι λοιπόν το πολύ $\dfrac13\Big(4-2\cdot\dfrac43\Big)=\dfrac49$. Η ισότητα ισχύει για $a=b=c=d=1$.</p>
</details>

```
Evidence: Removes the old coloured banner «Διασκεδαστικά Μαθηματικά www.eisatopon.blogspot.com» and adds the answer. The first step is also in the official solution: «By the means inequality we have a³+2 = a³+1+1 ≥ 3a».

## 82 — p = a+b+c
OLD:
```
Αν για για τους
```
NEW:
```
Αν για τους
```
Evidence: Doubled word.

OLD:
```
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:402px;max-width:100%;" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg1NFhC7pdNnxxnXBCD1xxmKASTO5rDm_Cy7x1voq8P7E8mCHWGFdJIOaXuummvpFwc7DA-EXms94dTferJdF8l6MViXKMp1DE7frpmrYcKKda8KT9X37uXlwQ5l8UobRYPPII-7H_2_nvCJ2x2pfhB_O2xAX7FDhyphenhyphenmsdN2ygiXGBBBXcv7jattAOU-LzvF/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" alt="Ανισότητες - 355η"/></div>
```
NEW:
```
<div style="margin: 1em 0;">
<p>(α) $\dfrac{bc}{a}+\dfrac{ca}{b}+\dfrac{ab}{c}\ge p$</p>
<p>(β) $(p-a)(p-b)(p-c)\ge 8abc$</p>
<p>(γ) $(p-a)(p-b)(p-c)\le\dfrac{8}{27}p^3$</p>
</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">(α) Είναι $\dfrac{bc}{a}+\dfrac{ca}{b}=c\Big(\dfrac ba+\dfrac ab\Big)\ge 2c$. Όμοια για τα άλλα δύο ζευγάρια κλασμάτων. Προσθέτουμε, διαιρούμε με το $2$ και βρίσκουμε άθροισμα τουλάχιστον $a+b+c=p$.</p>
<p style="text-align: justify;">(β) Είναι $p-a=b+c\ge 2\sqrt{bc}$, $p-b\ge 2\sqrt{ca}$ και $p-c\ge 2\sqrt{ab}$. Το γινόμενό τους είναι τουλάχιστον $8abc$.</p>
<p style="text-align: justify;">(γ) Οι θετικοί αριθμοί $p-a$, $p-b$, $p-c$ έχουν άθροισμα $2p$. Ο γεωμετρικός τους μέσος δεν ξεπερνά τον αριθμητικό, άρα το γινόμενό τους είναι το πολύ $\Big(\dfrac{2p}{3}\Big)^3=\dfrac{8p^3}{27}$.</p>
<p style="text-align: justify;">Και στις τρεις σχέσεις η ισότητα ισχύει για $a=b=c$.</p>
</details>

```
Evidence: ERROR in the picture, which held the whole statement: it prints (b) «≤ 8abc» and (c) «≥ 8/27 p³»; both signs are reversed (and P/p are mixed). python, 10⁶ random triples: minimum of (p−a)(p−b)(p−c)/(8abc) = 1.00000004, maximum of (p−a)(p−b)(p−c)/p³ = 0.296296 = 8/27; minimum of the left side of (a) over p = 1.00000006. The wrong picture is replaced by text.

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9gcyV9f2Oi1TjUGLjaECptBsb6zOSAzd_4v3xuMH67oztWD31KcSQxh3nagFO3DvoqYOiYEy3RAA5ESKwR1CcXHvth1FNHibRvq9rYfmXDlsQBiOEes2FP4EpcXy7X0-aOFxCajV2ZAz-COr-Gtr0fPJM2YYHBmsAW4uIwKlw-Y7ZiPGbqmmBkjAO-MxX/s400/border.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:400px;max-width:100%;" border="0" data-original-height="40" data-original-width="400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9gcyV9f2Oi1TjUGLjaECptBsb6zOSAzd_4v3xuMH67oztWD31KcSQxh3nagFO3DvoqYOiYEy3RAA5ESKwR1CcXHvth1FNHibRvq9rYfmXDlsQBiOEes2FP4EpcXy7X0-aOFxCajV2ZAz-COr-Gtr0fPJM2YYHBmsAW4uIwKlw-Y7ZiPGbqmmBkjAO-MxX/s1600/border.png" alt="Ανισότητες - 355η - Εικόνα 2"/></a></div>
```
NEW:
```

```
Evidence: Ornamental border line under the removed picture.

## 83 — pattern n(n+3)
OLD:
```
<p>Το μοτίβο είναι: κάθε αριθμός
```
NEW:
```
<p>Το «=» εδώ σημαίνει «αντιστοιχεί». Ένας απλός κανόνας που ταιριάζει και στα τέσσερα δεδομένα: κάθε αριθμός
```
Evidence: Four data do not fix the rule uniquely; 8·11=88, 7·10=70, 6·9=54, 5·8=40, 3·6=18 recomputed. The picture was viewed and agrees.

## 84 — Romania TST 2006
OLD:
```
alt="3 - Ανισότητες από Διεθνείς Διαγωνισμούς και Ολυμπιάδες"
```
NEW:
```
alt="Τραμπάλα με μια μπάλα του μπέιζμπολ ψηλά στη μία άκρη και ένα πορτοκαλί φτερό χαμηλά στην άλλη"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
ικανοποιούν την συνθήκη
```
NEW:
```
ικανοποιούν τη συνθήκη
```
Evidence: Spelling (final ν).

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε $q=ab+bc+ca$ και $r=abc$. Ισχύει $$\frac1{a^2}+\frac1{b^2}+\frac1{c^2}\ge\frac1{ab}+\frac1{bc}+\frac1{ca}=\frac3r.$$ Επίσης $a^2+b^2+c^2=9-2q$. Αρκεί λοιπόν $r(9-2q)\le 3$.</p>
<p style="text-align: justify;">Από τη γνωστή σχέση $q^2\ge 3abc(a+b+c)=9r$ έχουμε $r\le\dfrac{q^2}{9}$. Αρκεί $q^2(9-2q)\le 27$, δηλαδή $$2q^3-9q^2+27=(q-3)^2(2q+3)\ge 0,$$ που ισχύει. Η ισότητα ισχύει για $a=b=c=1$.</p>
</details>
</article>
```
Evidence: sympy: 2t³−9t²+27 = (t−3)²(2t+3); 10⁶ random triples with sum 3: minimum difference 3.9·10⁻⁶ > 0. Contest: listed as 2006 Romania Team Selection Test, day 3, problem 4, https://mathdb-weld.vercel.app/contests/national-and-regional-contests/romania-contests/romania-team-selection-test/2006-romania-team-selection-test/4 (WebSearch excerpt).

## 85 — IMO 2001 problem 2
OLD:
```
alt="2 - Ανισότητες από Μαθηματικούς Διαγωνισμούς και Ολυμπιάδες"
```
NEW:
```
alt="Τραμπάλα πάνω σε μωβ κώνο, με μια μεγάλη κίτρινη σφαίρα στην ψηλή άκρη και μια μικρή στη χαμηλή"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
$\displaystyle \frac{a}{\sqrt{a^2+8bc}}+\frac{b}{\sqrt{b^2+8ca}}+\frac{c}{\sqrt{c^2+8ab }} \geqslant 1$.
```
NEW:
```
$$\begin{aligned}&amp;\frac{a}{\sqrt{a^2+8bc}}+\frac{b}{\sqrt{b^2+8ca}}\\ &amp;\quad+\frac{c}{\sqrt{c^2+8ab}}\geqslant 1.\end{aligned}$$
```
Evidence: Layout: the formula did not fit a 390 px screen on one line.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε $A=a^{4/3}$, $B=b^{4/3}$, $C=c^{4/3}$ και δείχνουμε ότι $$\frac{a}{\sqrt{a^2+8bc}}\ge\frac{A}{A+B+C}.$$ Υψώνουμε στο τετράγωνο. Επειδή $A^2=a^2\cdot a^{2/3}$, αρκεί $$(A+B+C)^2-A^2\ge 8a^{2/3}bc.$$</p>
<p style="text-align: justify;">Το αριστερό μέλος είναι $(B+C)(A+A+B+C)$. Από την ανισότητα αριθμητικού–γεωμετρικού μέσου είναι τουλάχιστον $$\begin{aligned}2(BC)^{1/2}\cdot 4(A^2BC)^{1/4}&amp;=8A^{1/2}(BC)^{3/4}\\ &amp;=8a^{2/3}bc.\end{aligned}$$</p>
<p style="text-align: justify;">Προσθέτουμε τις τρεις όμοιες σχέσεις και το άθροισμα είναι τουλάχιστον $\dfrac{A+B+C}{A+B+C}=1$. Η ισότητα ισχύει για $a=b=c$.</p>
</details>
</article>
```
Evidence: python: minimum over 10⁶ random triples 1.00000002. Exponents: A^{1/2} = a^{2/3}, (BC)^{3/4} = bc.

## 87 — Baltic Way 2022
OLD:
```
alt="Ανισότητες από Μαθηματικούς Διαγωνισμούς και Ολυμπιάδες - 7"
```
NEW:
```
alt="Πράσινος πίνακας με την ανισότητα του διαγωνισμού Baltic Way 2022 για θετικούς x, y, z με xy + yz + zx = 1"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
</div>
</article>
```
NEW:
```
</div>
<div style="text-align: justify;margin-top:14px;">Οι θετικοί αριθμοί $x$, $y$, $z$ ικανοποιούν τη σχέση $xy+yz+zx=1$. Να αποδειχθεί ότι $$\begin{aligned}&amp;2(x^2+y^2+z^2)\\ &amp;\ +\frac43\left(\frac1{x^2+1}+\frac1{y^2+1}+\frac1{z^2+1}\right)\ge 5.\end{aligned}$$</div>
<div style="text-align: right;"><b><span style="color: #990000;">Baltic Way 2022</span></b></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε $p=x+y+z$ και $r=xyz$. Αφού $1=xy+yz+zx$, είναι $x^2+1=(x+y)(x+z)$. Άρα $$\begin{aligned}\sum_{cyc}\frac1{x^2+1}&amp;=\frac{2p}{(x+y)(y+z)(z+x)}\\ &amp;=\frac{2p}{p-r}.\end{aligned}$$</p>
<p style="text-align: justify;">Από την ανισότητα Schur είναι $9r\ge p(4-p^2)$. Άρα $p-r\le\dfrac{p(5+p^2)}{9}$ και, με $s=p^2$, το άθροισμα είναι τουλάχιστον $\dfrac{18}{5+s}$. Είναι και $x^2+y^2+z^2=s-2$.</p>
<p style="text-align: justify;">Αρκεί λοιπόν $2(s-2)+\dfrac{24}{5+s}\ge 5$. Αυτό ισοδυναμεί με $(s-3)(2s+7)\ge 0$ και ισχύει, γιατί $s=p^2\ge 3(xy+yz+zx)=3$. Η ισότητα ισχύει για $x=y=z=\dfrac{1}{\sqrt3}$.</p>
</details>
</article>
```
Evidence: The picture was read. Baltic Way 2022, problem 4 (https://balticway2022.no/problems/BalticWay2022fin.pdf and https://www.nms.lu.lv/fileadmin/user_upload/lu_portal/projekti/nms.lu.lv/Arhivs/IMO/BW_2022_uzd_ENG.pdf , WebSearch excerpts: xy+yz+zx = 1, «≥ 5»). python: minimum 5.0000001; (2s−9)(5+s)+24 = (s−3)(2s+7).

## 88 — x² = 1/y + 1/z
OLD:
```
alt="Συστήματα για μαθηματικούς διαγωνισμούς - 21"
```
NEW:
```
alt="Πίνακας με το κυκλικό σύστημα χ² = 1/ψ + 1/z, ψ² = 1/z + 1/χ, z² = 1/χ + 1/ψ"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
</div>
</article>
```
NEW:
```
</div>
<div style="text-align: justify;margin-top:14px;">Να λυθεί στους πραγματικούς αριθμούς το σύστημα (στην εικόνα γράφεται $\chi$, $\psi$ αντί για $x$, $y$): $$\begin{cases}x^2=\dfrac1y+\dfrac1z\\[2mm] y^2=\dfrac1z+\dfrac1x\\[2mm] z^2=\dfrac1x+\dfrac1y\end{cases}$$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι άγνωστοι είναι διαφορετικοί από το $0$. Η πρώτη εξίσωση γράφεται $x^2yz=y+z$ και η δεύτερη $y^2zx=z+x$. Αφαιρούμε και βρίσκουμε $(x-y)(xyz+1)=0$. Όμοια $(y-z)(xyz+1)=0$.</p>
<p style="text-align: justify;"><b>Αν $xyz\neq -1$</b>, τότε $x=y=z$ και $x^2=\dfrac2x$. Προκύπτει $x=y=z=\sqrt[3]{2}$.</p>
<p style="text-align: justify;"><b>Αν $xyz=-1$</b>, η πρώτη εξίσωση γίνεται $-x=y+z$, δηλαδή $x+y+z=0$. Το ίδιο δίνουν και οι άλλες δύο. Αντίστροφα, κάθε τριάδα με $$x+y+z=0,\qquad xyz=-1$$ είναι λύση.</p>
<p style="text-align: justify;">Οι λύσεις αυτές είναι άπειρες. Για δοσμένο $z$, τα $x$, $y$ είναι οι ρίζες της $t^2+zt-\dfrac1z=0$, που είναι πραγματικές όταν $z\gt 0$ ή $z\le-\sqrt[3]{4}$. Για $z=-2$, για παράδειγμα, είναι $x,y=1\pm\dfrac{\sqrt2}{2}$.</p>
<p style="text-align: justify;">Αν ζητήσουμε μόνο θετικούς αριθμούς, η μοναδική λύση είναι $x=y=z=\sqrt[3]{2}$.</p>
</details>
</article>
```
Evidence: sympy Groebner basis (with xyz ≠ 0): (x−y)(x+y+z), (y−z)(x+y+z); the family checked for z = 1, 3, −2 (errors < 10⁻¹⁴); for z=−2: 1.7071068, 0.2928932.

## 89 — x²+2y² = x+2y+3z
OLD:
```
alt="Συστήματα για μαθηματικούς διαγωνισμούς - 22"
```
NEW:
```
alt="Πίνακας με το σύστημα χ² + 2ψ² = χ + 2ψ + 3z, ψ² + 2z² = 2χ + 3ψ + 4z, z² + 2χ² = 3χ + 4ψ + 5z"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
</div>
</article>
```
NEW:
```
</div>
<div style="text-align: justify;margin-top:14px;">Να λυθεί στους πραγματικούς αριθμούς το σύστημα (στην εικόνα γράφεται $\chi$, $\psi$ αντί για $x$, $y$): $$\begin{cases}x^2+2y^2=x+2y+3z\\ y^2+2z^2=2x+3y+4z\\ z^2+2x^2=3x+4y+5z\end{cases}$$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Λύνουμε πρώτα ως προς τα τετράγωνα, σαν γραμμικό σύστημα: $$\begin{aligned}3x^2&amp;=3x+4y+5z,\\ 3y^2&amp;=y+2z,\\ 3z^2&amp;=3x+4y+5z.\end{aligned}$$ Άρα $x^2=z^2$, δηλαδή $x=z$ ή $x=-z$. Από τη δεύτερη σχέση είναι $z=\dfrac{y(3y-1)}{2}$.</p>
<p style="text-align: justify;"><b>Αν $x=z$</b>, τότε $3z^2=8z+4y$. Αντικαθιστούμε το $z$ και βρίσκουμε $y^2(3y-1)^2=16y^2$. Άρα $y=0$, $y=\dfrac53$ ή $y=-1$. Οι λύσεις $(x,y,z)$ είναι $$(0,0,0),\ \Big(\tfrac{10}3,\tfrac53,\tfrac{10}3\Big),\ (2,-1,2).$$</p>
<p style="text-align: justify;"><b>Αν $x=-z$</b> και $z\neq 0$, τότε $3z^2=2z+4y$, δηλαδή $y=\dfrac{3z^2-2z}{4}$. Αντικαθιστούμε στην $3y^2=y+2z$ και βρίσκουμε $9z^3-12z^2-8=0$. Με $z=\dfrac2u$ γίνεται $u^3+6u-9=0$, που έχει μία μόνο πραγματική ρίζα: $$u=\sqrt[3]{\tfrac{9+\sqrt{113}}2}+\sqrt[3]{\tfrac{9-\sqrt{113}}2}.$$ Από εδώ προκύπτει η τέταρτη λύση, $(x,y,z)\approx(-1{,}6571,\ 1{,}2308,\ 1{,}6571)$.</p>
<p style="text-align: justify;">Το σύστημα έχει λοιπόν τέσσερις πραγματικές λύσεις.</p>
</details>
</article>
```
Evidence: sympy Groebner basis: last polynomial z³(z−2)(3z−10)(9z³−12z²−8). Fourth solution printed by the script: x=-1.65705599846, y=1.23084793729, z=1.65705599846, residuals ['7.89e-31', '0.0', '0.0']

## 92 — √(x²+y²) = z+1
OLD:
```
alt="Συστήματα για μαθηματικούς διαγωνισμούς - 26"
```
NEW:
```
alt="Πίνακας με το κυκλικό σύστημα √(χ² + ψ²) = z + 1, √(ψ² + z²) = χ + 1, √(z² + χ²) = ψ + 1"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
</div>
</article>
```
NEW:
```
</div>
<div style="text-align: justify;margin-top:14px;">Να λυθεί στους πραγματικούς αριθμούς το σύστημα (στην εικόνα γράφεται $\chi$, $\psi$ αντί για $x$, $y$): $$\begin{cases}\sqrt{x^2+y^2}=z+1\\ \sqrt{y^2+z^2}=x+1\\ \sqrt{z^2+x^2}=y+1\end{cases}$$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Πρέπει $x,y,z\ge -1$. Υψώνουμε στο τετράγωνο και αφαιρούμε τις δύο πρώτες εξισώσεις. Προκύπτει $x^2-z^2=(z+1)^2-(x+1)^2$, δηλαδή $(x-z)(x+z+1)=0$. Το ίδιο ισχύει για κάθε ζευγάρι αγνώστων.</p>
<p style="text-align: justify;"><b>Αν $x=y=z$</b>, τότε $2x^2=(x+1)^2$, δηλαδή $x^2-2x-1=0$. Άρα $x=1\pm\sqrt2$, και οι δύο τιμές είναι δεκτές, γιατί $1-\sqrt2\gt -1$.</p>
<p style="text-align: justify;"><b>Αν δεν είναι όλοι ίσοι</b>, δύο διαφορετικοί έχουν άθροισμα $-1$. Ο τρίτος είναι ίσος με έναν από αυτούς, αλλιώς θα είχε άθροισμα $-1$ και με τους δύο, άρα οι δύο θα ήταν ίσοι. Οι άγνωστοι είναι λοιπόν $t$, $t$ και $-1-t$. Μία από τις εξισώσεις γίνεται $t^2+(t+1)^2=(t+1)^2$, άρα $t=0$ και ο τρίτος είναι $-1$.</p>
<p style="text-align: justify;">Οι λύσεις $(x,y,z)$ είναι πέντε: η $(1+\sqrt2,1+\sqrt2,1+\sqrt2)$, η $(1-\sqrt2,1-\sqrt2,1-\sqrt2)$ και οι $(0,0,-1)$, $(0,-1,0)$, $(-1,0,0)$.</p>
</details>
</article>
```
Evidence: sympy.solve: exactly these five solutions of the squared system; the condition x, y, z ≥ −1 holds for all.

## 93 — two cube roots
OLD:
```
alt="Εξισώσεις για μαθηματικούς διαγωνισμούς [11]"
```
NEW:
```
alt="Σήμα με τις λέξεις I love equations, με μια κόκκινη καρδιά στη θέση του love"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
10. Να λυθεί η εξίσωση
```
NEW:
```
Να λυθεί στους πραγματικούς αριθμούς η εξίσωση
```
Evidence: Stray number from the source list.

OLD:
```
<div style="text-align: left;">$\sqrt[3]{\dfrac{x^{3}-3 x+\left(x^{2}-1\right) \sqrt{x^{2}-4}}{2}}+$</div><div style="text-align: right;">$+\sqrt[3]{\dfrac{x^{3}-3 x-\left(x^{2}-1\right) \sqrt{x^{2}-4}}{2}}=x^{2}-2$.</div>
```
NEW:
```
<div>$$\begin{aligned}&amp;\sqrt[3]{\frac{x^3-3x+(x^2-1)\sqrt{x^2-4}}2}\\ &amp;\ +\sqrt[3]{\frac{x^3-3x-(x^2-1)\sqrt{x^2-4}}2}\\ &amp;\ =x^2-2.\end{aligned}$$</div>
```
Evidence: Layout: the formula did not fit a 390 px screen on one line.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Πρέπει $|x|\ge 2$. Θέτουμε $x=t+\dfrac1t$, με $\sqrt{x^2-4}=t-\dfrac1t$. (Για $x\ge 2$ παίρνουμε $t\ge 1$ και για $x\le -2$ παίρνουμε $-1\le t\lt 0$.)</p>
<p style="text-align: justify;">Τότε $x^3-3x=t^3+\dfrac1{t^3}$ και $$\begin{aligned}&amp;(x^2-1)\sqrt{x^2-4}\\ &amp;\ =\Big(t^2+1+\frac1{t^2}\Big)\Big(t-\frac1t\Big)=t^3-\frac1{t^3}.\end{aligned}$$ Τα δύο υπόρριζα είναι $t^3$ και $\dfrac1{t^3}$, άρα το αριστερό μέλος είναι $t+\dfrac1t=x$.</p>
<p style="text-align: justify;">Η εξίσωση γίνεται $x=x^2-2$, με ρίζες $2$ και $-1$. Το $-1$ απορρίπτεται, γιατί $|x|\ge 2$. Μοναδική λύση είναι $x=2$.</p>
</details>
</article>
```
Evidence: python: the sum of the two cube roots equals x for x = 2, 3, 7.5, −2, −4; roots of x²−x−2: −1, 2. The problem is also in Mathematics and Youth 499–510 (live post 2862353438103503270).

## 94 — x⁶ − 7x² + √6
OLD:
```
alt="Εξισώσεις για μαθηματικούς διαγωνισμούς [10]"
```
NEW:
```
alt="Σήμα με τις λέξεις I love equations, με μια κόκκινη καρδιά στη θέση του love"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
7. Να λυθεί η εξίσωση
```
NEW:
```
Να λυθεί στους πραγματικούς αριθμούς η εξίσωση
```
Evidence: Stray number from the source list.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε $y=x^2\ge 0$ και η εξίσωση γίνεται $y^3-7y+\sqrt6=0$. Μία ρίζα είναι $y=\sqrt6$, γιατί $6\sqrt6-7\sqrt6+\sqrt6=0$. Άρα $$(y-\sqrt6)(y^2+\sqrt6\,y-1)=0.$$</p>
<p style="text-align: justify;">Το τριώνυμο έχει ρίζες $\dfrac{-\sqrt6\pm\sqrt{10}}2$ και μόνο η $\dfrac{\sqrt{10}-\sqrt6}2$ είναι θετική.</p>
<p style="text-align: justify;">Οι πραγματικές ρίζες είναι τέσσερις: $$x=\pm\sqrt[4]{6},\qquad x=\pm\sqrt{\frac{\sqrt{10}-\sqrt6}2}.$$ Κατά προσέγγιση είναι $\pm 1{,}5651$ και $\pm 0{,}5970$.</p>
</details>
</article>
```
Evidence: sympy: (x²−√6)(x⁴+√6x²−1) = x⁶−7x²+√6; numpy.roots: real roots ±1.56508458, ±0.59698740.

## 95 — four fractions
OLD:
```
alt="Εξισώσεις για μαθηματικούς διαγωνισμούς [12]"
```
NEW:
```
alt="Σήμα με τις λέξεις I love equations, με μια κόκκινη καρδιά στη θέση του love"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
13. Nα βρεθούν
```
NEW:
```
Να βρεθούν
```
Evidence: Stray number from the source list and a Latin N in «Nα».

OLD:
```
<div style="text-align: left;">$\dfrac{1}{5 x^{2}-x+3}+\dfrac{1}{5 x^{2}+x+7} +\dfrac{1}{5 x^{2}+3 x+13}+$</div><div style="text-align: right;">$+\dfrac{1}{5 x^{2}+5 x+21}=\dfrac{4}{x^{2}+6 x+5}$.</div>
```
NEW:
```
<div>$$\begin{aligned}&amp;\frac1{5x^2-x+3}+\frac1{5x^2+x+7}\\ &amp;\ +\frac1{5x^2+3x+13}+\frac1{5x^2+5x+21}\\ &amp;\ =\frac4{x^2+6x+5}.\end{aligned}$$</div>
```
Evidence: Layout: the formula did not fit a 390 px screen on one line.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Για $x\gt 0$ συγκρίνουμε κάθε παρονομαστή με ένα γινόμενο. Με $w=(2x-1)^2\ge 0$ είναι $$\begin{aligned}5x^2-x+3&amp;=(x+1)(x+2)+w,\\ 5x^2+x+7&amp;=(x+2)(x+3)+w,\\ 5x^2+3x+13&amp;=(x+3)(x+4)+w,\\ 5x^2+5x+21&amp;=(x+4)(x+5)+w.\end{aligned}$$</p>
<p style="text-align: justify;">Το αριστερό μέλος είναι λοιπόν το πολύ ίσο με το άθροισμα των όρων $$\begin{aligned}&amp;\frac1{(x+k)(x+k+1)}\\ &amp;\quad=\frac1{x+k}-\frac1{x+k+1}\end{aligned}$$ για $k=1,2,3,4$. Οι ενδιάμεσοι όροι διαγράφονται και μένει $$\frac1{x+1}-\frac1{x+5}=\frac4{x^2+6x+5}.$$</p>
<p style="text-align: justify;">Αυτό είναι το δεξί μέλος. Η ισότητα ισχύει μόνο όταν $w=0$, άρα η μοναδική θετική ρίζα είναι $x=\dfrac12$.</p>
</details>
</article>
```
Evidence: sympy: each denominator minus (x+k)(x+k+1) = (2x−1)²; numerator of left−right = −4(2x−1)²(5x²+2x+12)(25x⁴+20x³+129x²+22x+119).

## 96 — fifth degree
OLD:
```
alt="Εξισώσεις για μαθηματικούς διαγωνισμούς [7]"
```
NEW:
```
alt="Γαλάζιος κύκλος με την ερώτηση x = ? γραμμένη με κίτρινα γράμματα"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
$x^{5}+2018 x^{2}+2019=x^{4}+2019 x^{3}+2020 x$
```
NEW:
```
$$\begin{aligned}&amp;x^5+2018x^2+2019\\ &amp;\quad=x^4+2019x^3+2020x.\end{aligned}$$
```
Evidence: Layout: the formula did not fit a 390 px screen on one line.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Μεταφέρουμε όλους τους όρους στο πρώτο μέλος και παραγοντοποιούμε: $$(x^2+1)(x^3-x^2-2020x+2019)=0.$$</p>
<p style="text-align: justify;">Ο πρώτος παράγοντας δεν μηδενίζεται στους πραγματικούς. Έστω $g(x)=x^3-x^2-2020x+2019$. Είναι $g(-46)\lt 0$, $g(0)=2019\gt 0$, $g(1)=-1\lt 0$ και $g(46)\gt 0$, άρα το $g$ έχει τρεις πραγματικές ρίζες $x_1$, $x_2$, $x_3$.</p>
<p style="text-align: justify;">Από τους τύπους Vieta είναι $x_1+x_2+x_3=1$ και $x_1x_2+x_2x_3+x_3x_1=-2020$. Επομένως $$\begin{aligned}x_1^2+x_2^2+x_3^2&amp;=1^2-2(-2020)\\ &amp;=4041.\end{aligned}$$</p>
</details>
</article>
```
Evidence: sympy: factorisation confirmed; g(−46)=−4513, g(0)=2019, g(1)=−1, g(46)=4319; real roots −44.94417, 0.99950, 44.94466, sum of squares 4041.000….

## 98 — sum of 1/k² and 165/101
OLD:
```
alt="Σύγκριση αριθμών [4]"
```
NEW:
```
alt="Κόκκινος κύκλος με ένα λευκό σύμβολο ανισότητας"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Για $k\ge 3$ ισχύει $$\begin{aligned}\frac1{k^2}&amp;\lt\frac1{k^2-\frac14}\\ &amp;=2\left(\frac1{2k-1}-\frac1{2k+1}\right).\end{aligned}$$ Προσθέτουμε από $k=3$ έως $k=50$ και οι ενδιάμεσοι όροι διαγράφονται: $$\begin{aligned}A&amp;\lt 1+\frac14+2\left(\frac15-\frac1{101}\right)\\ &amp;=\frac{3293}{2020}.\end{aligned}$$</p>
<p style="text-align: justify;">Είναι όμως $B=\dfrac{165}{101}=\dfrac{3300}{2020}$. Άρα $A\lt B$. Κατά προσέγγιση $A\approx 1{,}6251$ και $B\approx 1{,}6337$.</p>
</details>
</article>
```
Evidence: python with exact fractions: 5/4+2(1/5−1/101) = 3293/2020; 165/101 − 3293/2020 = 7/2020; A = 1.62513273362152, B = 1.63366336633663. Same problem in Mathematics and Youth 415–426 (live post 6689231884951322504).

## 99 — sin(cos x) or cos(sin x)
OLD:
```
alt="Σύγκριση συνθέσεων"
```
NEW:
```
alt="Γαλάζια κάρτα με την ερώτηση ποιο είναι μεγαλύτερο, το ημ(συνx) ή το συν(ημx), για πραγματικό x"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
</div>
</article>
```
NEW:
```
</div>
<div style="text-align: justify;margin-top:14px;">Έστω $x$ πραγματικός αριθμός. Ποιο είναι μεγαλύτερο, το $\text{ημ}(\text{συν}\,x)$ ή το $\text{συν}(\text{ημ}\,x)$;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Για κάθε $x$ είναι μεγαλύτερο το $\text{συν}(\text{ημ}\,x)$.</p>
<p style="text-align: justify;">Θέτουμε $u=|\text{ημ}\,x|$ και $v=|\text{συν}\,x|$. Αφού $u^2+v^2=1$, είναι $u+v\le\sqrt2\lt\dfrac{\pi}2$. Άρα $0\le u\lt\dfrac{\pi}2-v\le\dfrac{\pi}2$.</p>
<p style="text-align: justify;">Το συνημίτονο είναι γνησίως φθίνουσα συνάρτηση στο $\Big[0,\dfrac{\pi}2\Big]$, επομένως $$\begin{aligned}\text{συν}(\text{ημ}\,x)&amp;=\text{συν}\,u\\ &amp;\gt\text{συν}\Big(\frac{\pi}2-v\Big)=\text{ημ}\,v\\ &amp;\ge\text{ημ}(\text{συν}\,x).\end{aligned}$$ Η τελευταία σχέση ισχύει γιατί $v\ge\text{συν}\,x$ και το ημίτονο είναι γνησίως αύξουσα στο $[-1,1]$.</p>
</details>
</article>
```
Evidence: The picture was read. python: minimum of cos(sin x) − sin(cos x) on 10⁶ points of [−π, π] = 0.1071269 > 0.

## TITLE 75: Αποδείξτε ότι 4Σ(x² + y²)z + 4xyz·Σ xy/(x + y)² ≥ 27xyz για θετικούς x, y, z
## TITLE 76: Ανισότητα με ρίζες και άνω φράγμα το 2(a + b + c)/√(abc) για θετικούς a, b, c
## TITLE 77: Αποδείξτε ότι √(a/(b + c)) + √(b/(c + a)) + √(c/(a + b)) ≥ 2 για θετικούς a, b, c
## TITLE 78: Αν c ≥ b ≥ a > 0: Κάτω φράγμα με √(3(a² + b² + c²)) για το a/b + b/c + c/a
## TITLE 79: Ανισότητα 10a³/(3a² + 7bc) + 10b³/(3b² + 7ca) + 10c³/(3c² + 7ab) ≥ a + b + c
## TITLE 80: Αποδείξτε ότι a³/(b²(5a + 2b)) + b³/(c²(5b + 2c)) + c³/(a²(5c + 2a)) ≥ 3/7
## TITLE 81: Αν a + b + c + d = 4, το άθροισμα των a/(a³ + 8) είναι το πολύ 4/9 (Baltic Way 2011)
## TITLE 82: Αν a + b + c = p: Τρεις ανισότητες με bc/a + ca/b + ab/c και (p − a)(p − b)(p − c)
## TITLE 83: Αν 8 = 88, 7 = 70, 6 = 54 και 5 = 40, πόσο είναι το 3; Βρείτε το μοτίβο
## TITLE 84: Αν a + b + c = 3, αποδείξτε ότι 1/a² + 1/b² + 1/c² ≥ a² + b² + c² (Ρουμανία TST 2006)
## TITLE 85: Ανισότητα a/√(a² + 8bc) + b/√(b² + 8ca) + c/√(c² + 8ab) ≥ 1 (IMO 2001)
## TITLE 87: Αν xy + yz + zx = 1: Ανισότητα με x² + y² + z² και τα 1/(x² + 1) (Baltic Way 2022)
## TITLE 88: Κυκλικό σύστημα x² = 1/y + 1/z, y² = 1/z + 1/x, z² = 1/x + 1/y στους πραγματικούς
## TITLE 89: Σύστημα x² + 2y² = x + 2y + 3z, y² + 2z² = 2x + 3y + 4z, z² + 2x² = 3x + 4y + 5z
## TITLE 92: Κυκλικό σύστημα √(x² + y²) = z + 1, √(y² + z²) = x + 1, √(z² + x²) = y + 1
## TITLE 93: Εξίσωση με δύο κυβικές ρίζες των (x³ − 3x ± (x² − 1)√(x² − 4))/2 και άθροισμα x² − 2
## TITLE 94: Λύστε στους πραγματικούς την εξίσωση x⁶ − 7x² + √6 = 0
## TITLE 95: Θετικές ρίζες εξίσωσης με τέσσερα κλάσματα, 1/(5x² − x + 3) + … = 4/(x² + 6x + 5)
## TITLE 96: Άθροισμα τετραγώνων των πραγματικών ριζών της x⁵ + 2018x² + 2019 = x⁴ + 2019x³ + 2020x
## TITLE 98: Ποιο είναι μεγαλύτερο, το 1/1² + 1/2² + 1/3² + … + 1/50² ή το 165/101;
## TITLE 99: Ποιο είναι μεγαλύτερο για πραγματικό x, το ημ(συνx) ή το συν(ημx);
## TITLE 100: Γιατί το 22/7 είναι μεγαλύτερο από το π: Η διαφορά τους ως εμβαδόν κάτω από καμπύλη

## IMG 79
AI-made picture: the inscription in the hospital reads «HOSITALHOSPIIAL». It is only decoration (the pun «ανισότητες»), nothing in the text depends on it: KEEP; replace it if a clean picture is at hand.

## IMG 82
The picture with the three relations has two reversed signs: «≤ 8abc» must be «≥ 8abc» and «≥ 8p³/27» must be «≤ 8p³/27». Removed by an edit; the text now has the correct relations.

## UNVERIFIED
- #86: «KoMaL Contest 1998» is only on the picture; one WebSearch found no page of KöMaL with it. The credit is moved to the kept post as printed; the inequality itself is proved.

## NOTES
- #75 and #76 were false as printed (counter-examples x=y=z=1 and a=b=c=2). The misprints come from the source, cut-the-knot; the correct forms follow from the solutions printed there. They are repaired, not sent to DRAFT.
- #100: no edits. Recomputed: the division, 1/7−2/3+1−4/3+4 = 22/7, ∫₀¹x⁴(1−x)⁴dx = 1/630, 22/7−π = 0.00126448926735, between 1/1260 and 1/630. Archimedes, D. P. Dalzell 1944 and the two bounds agree with Wikipedia «Proof that 22/7 exceeds π» (raw text). The picture has the English line «A proof by positive area», correct.
- For un8#37 (system of the deleted #91: x(x−2)+(y−2)(2z+1)=0, x(y+1)+(y−2)(5z+1)=0, √((y+1)²+(5z+1)²)=2√((x−2)²+(2z+1)²)): six real solutions by sympy: (3, 1, 1), (−7, −19, 1), ((4±√13)/3, (1∓2√13)/3, −1/3), (0, 2, (1±√11)/3). Idea: if (x, y−2) ≠ (0, 0), the vectors (x−2, 2z+1) and (y+1, 5z+1) are both perpendicular to it, so the second is ±2 times the first; the case x = 0, y = 2 is separate.
- The logo pictures of #93–#96 and #98 are decoration.

## LABELS
- 75: Ανισότητες | Άλγεβρα
- 76: Ανισότητες | Άλγεβρα
- 77: Ανισότητες | Άλγεβρα
- 78: Ανισότητες | Άλγεβρα
- 79: Ανισότητες | Άλγεβρα
- 80: Ανισότητες | Άλγεβρα
- 81: Ανισότητες | Άλγεβρα | Μαθηματικοί διαγωνισμοί
- 82: Ανισότητες | Άλγεβρα
- 83: Γρίφοι | Αριθμογρίφοι
- 84: Ανισότητες | Άλγεβρα | Μαθηματικοί διαγωνισμοί
- 85: Ανισότητες | Άλγεβρα | Μαθηματικές Ολυμπιάδες
- 87: Ανισότητες | Άλγεβρα | Μαθηματικοί διαγωνισμοί
- 88: Συστήματα | Άλγεβρα | Εξισώσεις
- 89: Συστήματα | Άλγεβρα | Εξισώσεις
- 92: Συστήματα | Άλγεβρα | Εξισώσεις
- 93: Εξισώσεις | Άλγεβρα
- 94: Εξισώσεις | Άλγεβρα | Πολυώνυμα
- 95: Εξισώσεις | Άλγεβρα
- 96: Εξισώσεις | Πολυώνυμα | Άλγεβρα
- 98: Αριθμητική | Ανισότητες | Σειρές
- 99: Τριγωνομετρία | Συναρτήσεις | Ανισότητες
- 100: Αριθμός π | Ολοκληρώματα | Απόδειξη

## DESC
- 75: Κυκλική ανισότητα για τρεις θετικούς αριθμούς. Μετά τη διαίρεση με xyz αρκεί να εξεταστεί μία μόνο μεταβλητή. Με λύση.
- 76: Κυκλική ανισότητα με τετραγωνικές ρίζες για θετικούς a, b, c. Η λύση χρησιμοποιεί μόνο την ανισότητα αριθμητικού–γεωμετρικού μέσου.
- 77: Το άθροισμα τριών τετραγωνικών ριζών για θετικούς a, b, c είναι τουλάχιστον 2. Σύντομη απόδειξη και εξήγηση για την περίπτωση της ισότητας.
- 78: Για c ≥ b ≥ a > 0 ζητείται κάτω φράγμα του a/b + b/c + c/a με ρίζα του αθροίσματος των τετραγώνων. Απόδειξη με άθροισμα τετραγώνων.
- 79: Ανισότητα με τρία κλάσματα τρίτου βαθμού για θετικούς a, b, c. Αποδεικνύεται με την ανισότητα Cauchy–Schwarz.
- 80: Κυκλική ανισότητα με κλάσματα για θετικούς a, b, c. Με τους λόγους a/b, b/c, c/a γίνεται ανισότητα μίας μεταβλητής.
- 81: Τέσσερις μη αρνητικοί αριθμοί με άθροισμα 4 και άνω φράγμα για ένα άθροισμα κλασμάτων. Πρόβλημα του Baltic Way 2011 με λύση.
- 82: Για θετικούς a, b, c με άθροισμα p ζητούνται τρεις βασικές ανισότητες, που αποδεικνύονται με αριθμητικό και γεωμετρικό μέσο.
- 83: Στο 8 αντιστοιχεί το 88, στο 7 το 70, στο 6 το 54 και στο 5 το 40. Ποιος αριθμός αντιστοιχεί στο 3; Γρίφος με μοτίβο και λύση.
- 84: Ανισότητα του Vasile Cirtoaje για θετικούς a, b, c με άθροισμα 3, από τον διαγωνισμό επιλογής της Ρουμανίας το 2006. Με λύση.
- 85: Η γνωστή ανισότητα της Διεθνούς Μαθηματικής Ολυμπιάδας του 2001, που πρότεινε ο Hojoo Lee, με σύντομη απόδειξη.
- 87: Για θετικούς x, y, z με xy + yz + zx = 1 ζητείται μια ανισότητα από τον διαγωνισμό Baltic Way 2022. Λύση με την ανισότητα Schur.
- 88: Κυκλικό σύστημα τριών εξισώσεων με αντίστροφους αριθμούς. Ζητούνται όλες οι πραγματικές λύσεις, με αναλυτική απάντηση.
- 89: Σύστημα τριών εξισώσεων δευτέρου βαθμού με τρεις αγνώστους. Λύνεται πρώτα ως γραμμικό σύστημα ως προς τα τετράγωνα.
- 92: Κυκλικό σύστημα με τετραγωνικές ρίζες στους πραγματικούς αριθμούς. Η λύση ξεχωρίζει περιπτώσεις για ίσους και άνισους αγνώστους.
- 93: Εξίσωση με άθροισμα δύο κυβικών ριζών, που απλοποιείται με την αντικατάσταση x = t + 1/t. Με αναλυτική λύση.
- 94: Εξίσωση έκτου βαθμού με άρρητο σταθερό όρο. Με την αντικατάσταση y = x² γίνεται τρίτου βαθμού και παραγοντοποιείται.
- 95: Ζητούνται οι θετικές ρίζες μιας εξίσωσης με τέσσερα κλάσματα. Η λύση συγκρίνει τους παρονομαστές με γινόμενα διαδοχικών παραγόντων.
- 96: Ζητείται το άθροισμα των τετραγώνων των πραγματικών ριζών μιας εξίσωσης πέμπτου βαθμού. Λύση με παραγοντοποίηση και τύπους Vieta.
- 98: Σύγκριση του αθροίσματος των αντιστρόφων των τετραγώνων από το 1 έως το 50 με ένα κλάσμα, χωρίς υπολογιστή τσέπης.
- 99: Ένας αριθμός x, δύο συνθέσεις του ημιτόνου και του συνημιτόνου. Ποια δίνει μεγαλύτερη τιμή; Με απόδειξη για κάθε πραγματικό x.
- 100: Η διαφορά 22/7 − π γράφεται ως ολοκλήρωμα μιας θετικής συνάρτησης στο [0, 1]. Υπολογισμός βήμα βήμα και όρια για το σφάλμα.
