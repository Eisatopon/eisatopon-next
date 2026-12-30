# un1 group B: posts 25–49

## DUP un1#30 4038296407887234760 live 1252222754614798746
KEEP 1252222754614798746, DELETE un1#30 4038296407887234760. Same problem (a/3 = b/5 = c/7, 2019/2020); #30 is only a picture with English words, the live post has the Greek text. Answer for the kept post in un1_live_B.md.

## DUP un1#31 710648605382526846 live 276265715867789815
KEEP 276265715867789815, DELETE un1#31 710648605382526846. Same equation x²⁰¹⁰ − 2011x⁶⁷⁰ + √2010 = 0; #31 is only a picture. Answer for the kept post in un1_live_B.md.

## DUP un1#33 5953061602966018940 live 6684914480048783898
KEEP 6684914480048783898, DELETE un1#33 5953061602966018940. Same system x/√(x²+y²) − 1/x = 7, y/√(x²+y²) + 1/y = 4; #33 is only a picture. The source line of #33 and the answer go into the kept post, un1_live_B.md.

## DUP un1#34 7156740133893543040 live 628463944874843978
KEEP 628463944874843978, DELETE un1#34 7156740133893543040. Same cut-the-knot proof of the Weitzenböck inequality; the applet of #34 is dead (geogebra 410, material page 404) and the text is English.

## DUP un1#42 273161906667103756 live 590206587895821583
KEEP 590206587895821583, DELETE un1#42 273161906667103756. #42 is a picture with a link to the BBC Skillswise page «Percentages and fractions»; the kept Greek post describes the whole Skillswise site and names this collection.

## DUP un1#48 6411556850391716945 live 6572491055336077687
KEEP un1#48 6411556850391716945, DELETE 6572491055336077687 (live, «39 - Βρες τον αριθμό», 11 Dec 2023, outside the batch). The same 4×4 grid in other colours; neither post has text, #48 gets statement and answer here.

The five kept posts outside the batch answer 200 (curl). No other duplicates start in this range (#25–#29, #32, #35–#37 searched by formula and by title in all5.json).

## DEADLINK 39
All 18 documents are on ikmc.kangaroo.org.pk; the server answers 522 for every one tried (3188, 3308, 3322), also for the home page, kangaroo.org.pk and www.kangaroo.org.pk, in the link script and in my own later tries by curl and WebFetch. The post has nothing else.

## DEADLINK 44
The only content is a link to https://www.youtube.com/watch?v=xQpGsvdZonU ; oEmbed 404, the video is not available. The rest is one film still.

## DEADLINK 49
https://spacemath.gsfc.nasa.gov/Geometry/5Page51.pdf : the host has no DNS address any more (dns.google: only an SOA answer from gsfc.nasa.gov, while science.nasa.gov resolves). The post is only this link and two lines of description. See NOTES for the other posts with the same host.

## 25 — China inequality
OLD:
```
alt="[52] - Algebraic Inequalities from and for Math Contests"
```
NEW:
```
alt="Σκίτσο: ένας άνθρωπος πατά με το πόδι τη μία άκρη μιας τραμπάλας και στην άλλη στέκονται πολλοί μικροί άνθρωποι"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
<b>China Junior High School Mathematics League</b></div>
```
NEW:
```
<b>China Junior High School Mathematics League</b></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Πολλαπλασιάζουμε τη συνθήκη με $xyz$ και μεταφέρουμε όλους τους όρους στο πρώτο μέλος. Προκύπτει $$(xyz-x-y-z)(xy+yz+zx-1)=0.$$ Αφού $xy+yz+zx\neq 1$, ισχύει $xyz=x+y+z$.</p>
<p style="text-align: justify;">Θέτουμε $p=x+y+z=xyz$ και $q=xy+yz+zx$. Γνωρίζουμε ότι $(x+y)(y+z)(z+x)=pq-xyz=pq-p$. Η ζητούμενη σχέση γράφεται $9(pq-p)\geqslant 8pq$, δηλαδή $q\geqslant 9$.</p>
<p style="text-align: justify;">Από την ανισότητα αριθμητικού–γεωμετρικού μέσου είναι $pq\geqslant 9xyz=9p$, άρα $q\geqslant 9$. Η ισότητα ισχύει για $x=y=z=\sqrt{3}$.</p>
</details>

```
Evidence: python (un1B_calc.py): «25 ident 0» (condition·xyz − (xyz−x−y−z)(xy+yz+zx−1) expands to 0), «25 b 0», difference at x=y=z=√3 equals 0.

OLD:
```
<div style="text-align: center;">$\dfrac{(x^2-1)(y^2-1)}{xy} +\dfrac{(y^2-1)(z^2-1)}{yz} +\dfrac{(z^2-1)(x^2-1)}{zx} =4.$</div>
```
NEW:
```
<div>$$\begin{aligned}&amp;\dfrac{(x^2-1)(y^2-1)}{xy}+\dfrac{(y^2-1)(z^2-1)}{yz}\\ &amp;\qquad+\dfrac{(z^2-1)(x^2-1)}{zx}=4.\end{aligned}$$</div>
```
Evidence: Layout: the formula was wider than a 390 px screen.

OLD:
```
<div style="text-align: center;">$9(x+y)(y+z)(z+x)\geqslant 8xyz(xy+yz+zx).$</div>
```
NEW:
```
<div>$$\begin{aligned}&amp;9(x+y)(y+z)(z+x)\\ &amp;\qquad\geqslant 8xyz(xy+yz+zx).\end{aligned}$$</div>
```
Evidence: Layout: the formula was wider than a 390 px screen.

## 26 — Turkey inequality
OLD:
```
<div style="text-align: center;">$$(a+b+c)(a+b+c-abc)\ge2(a^2b+b^2c+c^2a).$$</div>
```
NEW:
```
<div>$$\begin{aligned}&amp;(a+b+c)(a+b+c-abc)\\ &amp;\qquad\ge 2(a^2b+b^2c+c^2a).\end{aligned}$$</div>
```
Evidence: Layout: the formula was wider than a 390 px screen.

OLD:
```
alt="[54] - Algebraic Inequalities from and for Math Contests"
```
NEW:
```
alt="Σκίτσο: δύο άνθρωποι σε δύο δρόμους, ο ένας δρόμος με μεγάλες στροφές πάνω κάτω και ο άλλος ίσιος"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
<b>Turkey TST</b></div>
```
NEW:
```
<b>Turkey JBMO TST 2016</b></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε $p=a+b+c$, $q=ab+bc+ca$, $r=abc$. Από τη σχέση $2a\cdot ab\leqslant a^2+a^2b^2$ και τις όμοιές της έχουμε $$\begin{aligned}&amp;2(a^2b+b^2c+c^2a)\\ &amp;\qquad\leqslant (p^2-2q)+(q^2-2pr).\end{aligned}$$ Αρκεί λοιπόν $p^2-pr\geqslant p^2-2q+q^2-2pr$, δηλαδή $$pr\geqslant q(q-2).$$</p>
<p style="text-align: justify;">Αν $q\leqslant 2$, αυτό είναι φανερό. Έστω $q\gt 2$. Είναι $q\leqslant a^2+b^2+c^2\leqslant 3$ και $p^2\leqslant 3+2q$. Από την ανισότητα Schur, $9pr\geqslant p^2(4q-p^2)$.</p>
<p style="text-align: justify;">Η παράσταση $p^2(4q-p^2)$ μικραίνει όταν το $p^2$ μεγαλώνει πάνω από το $2q$, και $p^2\geqslant 3q$. Άρα $$9pr\geqslant (3+2q)(2q-3)=4q^2-9.$$ Τέλος, $4q^2-9\geqslant 9q(q-2)$, γιατί ισοδυναμεί με $(5q-3)(q-3)\leqslant 0$. Η ισότητα ισχύει για $a=b=c=1$.</p>
</details>

```
Evidence: Source: AoPS «2016 JBMO TST - Turkey», Problem 3, https://artofproblemsolving.com/downloads/printable_post_collections/273374 (found by WebSearch: non-negative a, b, c, a²+b²+c² ≤ 3, same inequality). python (un1B_calc.py): 2·10⁶ random points, minimum of the difference 0.000665 > 0; 9q(q−2) − (4q²−9) = 5q²−18q+9 = (5q−3)(q−3).

## 27 — Silk Road minimum
OLD:
```
alt="[51] - Algebraic Inequalities from and for Math Contests"
```
NEW:
```
alt="Δύο πρόσωπα μπροστά σε δύο σκάλες: η μία έχει πυκνά σκαλοπάτια, η άλλη μόνο δύο"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
<b>Silk Road Mathematical Olympiad</b></div>
```
NEW:
```
<b>Silk Road Mathematical Olympiad</b></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η ελάχιστη τιμή είναι $\sqrt[3]{4}$.</p>
<p style="text-align: justify;">Λόγω συμμετρίας υποθέτουμε $a\gt b\gt c$ και θέτουμε $d=a-c$. Οι θετικοί αριθμοί $a-b$ και $b-c$ έχουν άθροισμα $d$, άρα $(a-b)(b-c)\leqslant \dfrac{d^2}{4}$. Επομένως $1\leqslant \dfrac{d^3}{4}$, δηλαδή $d\geqslant\sqrt[3]{4}$. Τότε $$|a|+|b|+|c|\geqslant |a|+|c|\geqslant a-c\geqslant\sqrt[3]{4}.$$</p>
<p style="text-align: justify;">Η τιμή αυτή λαμβάνεται για $b=0$ και $a=-c=\dfrac{1}{\sqrt[3]{2}}$.</p>
</details>

```
Evidence: python (un1B_calc.py): minimum of (|a|+|b|+|c|)/∛|(a−b)(b−c)(c−a)| over 2·10⁶ random triples 1.58746 (from above), ∛4 = 1.58740. At b=0, a=−c=2^(−1/3): product 2a³ = 1, sum 2a = ∛4.

## 28 — Andreescu fractions
OLD:
```
alt="[4] - Algebraic Inequalities for Contests"
```
NEW:
```
alt="Σκίτσο: ένα δάχτυλο στηρίζει ζυγαριά με μία κόκκινη μπάλα χαμηλά αριστερά και έξι σκούρες μπάλες ψηλά δεξιά"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
<div style="text-align: justify;"><span style="text-align: center;">$$\dfrac{b+c}{a^2}&nbsp; + &nbsp;\dfrac{c+a}{b^2}&nbsp; +&nbsp;\dfrac{a+b}{c^2}&nbsp; + &nbsp;\dfrac{45}{a+b+c} ≥ &nbsp;\dfrac{7}{a}&nbsp; + &nbsp;\dfrac{7}{b}&nbsp;+ &nbsp;\dfrac{7}{c}.$$&nbsp;</span><i style="text-align: right;"><span style="color: #990000;">Titu Andreescu, University of Texas at Dallas, US</span></i></div>
```
NEW:
```
<div>$$\begin{aligned}&amp;\dfrac{b+c}{a^2}+\dfrac{c+a}{b^2}+\dfrac{a+b}{c^2}+\dfrac{45}{a+b+c}\\ &amp;\qquad\ge \dfrac{7}{a}+\dfrac{7}{b}+\dfrac{7}{c}.\end{aligned}$$</div>
<div style="text-align: right;"><i style="color: #990000;">Titu Andreescu, University of Texas at Dallas, ΗΠΑ</i></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Πολλαπλασιάζουμε τη διαφορά των δύο μελών με τον θετικό αριθμό $(a+b+c)\,a^2b^2c^2$. Μετά τις πράξεις προκύπτει το άθροισμα $$\begin{aligned}\tfrac12\big[&amp;a(b-c)^2\,T(a,b,c)\\ &amp;+b(c-a)^2\,T(b,c,a)\\ &amp;+c(a-b)^2\,T(c,a,b)\big],\end{aligned}$$ όπου $$\begin{aligned}T(a,b,c)=\;&amp;a(a+b+c)^2-9abc\\ &amp;+bc(b+c).\end{aligned}$$ Αρκεί να δείξουμε ότι $T(a,b,c)\gt 0$.</p>
<p style="text-align: justify;">Με $s=b+c$ και $m=bc$ είναι $T=a(a+s)^2+m(s-9a)$, όπου $0\lt m\leqslant \dfrac{s^2}{4}$. Η παράσταση είναι πρώτου βαθμού ως προς $m$, άρα είναι θετική αν είναι θετική στα δύο άκρα. Για $m=0$ είναι $a(a+s)^2\gt 0$. Για $m=\dfrac{s^2}{4}$ ισχύει $$4T=4a^3+s\,(8a^2-5as+s^2)\gt 0,$$ γιατί το τριώνυμο έχει αρνητική διακρίνουσα ($25-32\lt 0$).</p>
<p style="text-align: justify;">Η ισότητα ισχύει μόνο για $a=b=c$.</p>
</details>

```
Evidence: Layout: the one-line formula with seven fractions does not fit 390 px. python (un1B_calc.py): «28 ident 0» (sympy: the identity of the answer), 4T at m=s²/4 = 4a³+8a²s−5as²+s³; difference of the two sides over 10⁶ random triples > 0.

## 29 — abcd = 1
OLD:
```
<div style="text-align: center;">&nbsp;$\displaystyle \frac{1}{(a+1)^2}+\frac{1}{(b+1)^2}+\frac{1}{(c+1)^2}+\frac{ 1}{(d+1)^2}\ge 1$.</div>
```
NEW:
```
<div>$$\begin{aligned}&amp;\frac{1}{(a+1)^2}+\frac{1}{(b+1)^2}\\ &amp;\qquad+\frac{1}{(c+1)^2}+\frac{1}{(d+1)^2}\ge 1.\end{aligned}$$</div>
```
Evidence: Layout: the formula was wider than a 390 px screen.

OLD:
```
alt="[9] - Algebraic Inequalities for Contests"
```
NEW:
```
alt="Σκίτσο: ένα δάχτυλο στηρίζει ζυγαριά με μία κόκκινη μπάλα χαμηλά αριστερά και έξι σκούρες μπάλες ψηλά δεξιά"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
την συνθήκη
```
NEW:
```
τη συνθήκη
```
Evidence: Spelling (final ν).

OLD:
```
Vasile Cirtoaje, Κίνα TST 2004</span></b></div>
```
NEW:
```
Vasile Cirtoaje, Κίνα TST 2005</span></b></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Δείχνουμε πρώτα ότι για θετικούς $a,b$ ισχύει $$\frac{1}{(1+a)^2}+\frac{1}{(1+b)^2}\ge\frac{1}{1+ab}.$$ Πράγματι, μετά την απαλοιφή των παρονομαστών η διαφορά των δύο μελών έχει αριθμητή $ab(a-b)^2+(ab-1)^2\ge 0$.</p>
<p style="text-align: justify;">Ομοίως το άθροισμα των άλλων δύο κλασμάτων είναι τουλάχιστον $\dfrac{1}{1+cd}$. Επειδή $cd=\dfrac{1}{ab}$, έχουμε $$\begin{aligned}\frac{1}{1+ab}+\frac{1}{1+cd}&amp;=\frac{1}{1+ab}+\frac{ab}{1+ab}\\ &amp;=1.\end{aligned}$$ Η ισότητα ισχύει για $a=b=c=d=1$.</p>
</details>

```
Evidence: Year: the problem is no. 3 in «China Team Selection Test 2005», https://artofproblemsolving.com/downloads/printable_post_collections/4961.pdf (WebSearch excerpt: «3 Let a, b, c, d > 0 and abcd = 1.» with the terms (1+a)²); a second collection labels it «(China 2005)», https://www.scribd.com/document/14977324/500-Bai-Toan-Bat-Dang-Thuc-Chon-Loc . python (un1B_calc.py): sympy numerator of the difference a³b − a²b² + ab³ − 2ab + 1 = ab(a−b)² + (ab−1)².

## 32 — system with roots
OLD:
```
alt="[74] - Algebraic Systems for and from Math Contests"
```
NEW:
```
alt="Σκιά ανθρώπινου κεφαλιού μπροστά σε πίνακα γεμάτο μαθηματικούς τύπους, με μια τετραγωνική ρίζα του x"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
\sqrt{x + 1} - \sqrt{6 - y} + 5 = 2\sqrt{6 + 5x - y^2}, \\
```
NEW:
```
\sqrt{x+1}-\sqrt{6-y}+5\\ \qquad=2\sqrt{6+5x-y^2}, \\
```
Evidence: Layout: the line is split so that it fits a phone.

OLD:
```
x^4 + 5x^2 - \sqrt{y} = y^4 - \sqrt{x + 5y^2}.
\end{cases}
\]
```
NEW:
```
x^4+5x^2-\sqrt{y}=y^4+5y^2-\sqrt{x}.
\end{cases}
\]
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Πρέπει $x\ge 0$ και $0\le y\le 6$. Η δεύτερη εξίσωση γράφεται $$x^4+5x^2+\sqrt{x}=y^4+5y^2+\sqrt{y}.$$ Η συνάρτηση $f(t)=t^4+5t^2+\sqrt{t}$ είναι γνησίως αύξουσα στο $[0,+\infty)$, άρα $x=y$.</p>
<p style="text-align: justify;">Θέτουμε $u=\sqrt{x+1}$, $v=\sqrt{6-x}$. Τότε $u^2+v^2=7$ και $6+5x-x^2=(x+1)(6-x)=u^2v^2$. Με $s=u-v$ είναι $2uv=7-s^2$ και η πρώτη εξίσωση γίνεται $s+5=7-s^2$, δηλαδή $s=1$ ή $s=-2$.</p>
<p style="text-align: justify;">Αν $s=1$, τότε $uv=3$, $u=\dfrac{1+\sqrt{13}}{2}$ και $x=u^2-1=\dfrac{5+\sqrt{13}}{2}$. Αν $s=-2$, τότε $x=\dfrac52-\sqrt{10}\lt 0$, που απορρίπτεται.</p>
<p style="text-align: justify;">Μοναδική λύση: $x=y=\dfrac{5+\sqrt{13}}{2}\approx 4{,}30$.</p>
</details>

```
Evidence: The printed second equation has the root sign drawn too far (√(x+5y²) instead of √x with a separate 5y²): python (un1B_calc.py): with the printed form the solutions are only numerical, (3.694160810…, 4.021931684…) and a second one with x<0, no closed form; with x⁴+5x²−√y = y⁴+5y²−√x the system is symmetric and the first equation gives x=y=(5+√13)/2 = 4.302775637…, residual 0.0. The other root 5/2−√10 = −0.662277… is negative. No printed source found (one WebSearch).

## 35 — alternating squares
OLD:
```
alt="$3(+)2(-)$"
```
NEW:
```
alt="Η λέξη MATHS σε παρένθεση, με τα σύμβολα ×, =, + και ÷ πάνω στα γράμματα"
```
Evidence: Raw LaTeX in the alt text; picture viewed.

OLD:
```
<div style="text-align: center;">
<div style="text-align: left;">
$Α=1^2 + 2^2 + 3^2-4^2-5^2 + 6^2 + 7^2 +$</div>
<div style="text-align: right;">
$+ 8^2-9^2-10^2 +...-2010^2$</div>
</div>

```
NEW:
```
<div>$$\begin{aligned}A=\;&amp;1^2+2^2+3^2-4^2-5^2\\ &amp;+6^2+7^2+8^2-9^2-10^2\\ &amp;+\dots-2010^2,\end{aligned}$$</div>

```
Evidence: The old lines repeated the plus sign at the break («7² +», «+ 8²») and had a Greek Α inside math.

OLD:
```
όπου τρία διαδοχικά πρόσημα $+$ διαδέχονται από δύο $-$.
```
NEW:
```
όπου τρία διαδοχικά πρόσημα $+$ τα διαδέχονται δύο πρόσημα $-$.
```
Evidence: Grammar.

OLD:
```
Titu Andreescu</span></div>
```
NEW:
```
Titu Andreescu</span></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι $2010$ όροι χωρίζονται σε $402$ πεντάδες. Για $k=0,1,\dots,401$ η πεντάδα είναι $$\begin{aligned}&amp;(5k+1)^2+(5k+2)^2+(5k+3)^2\\ &amp;-(5k+4)^2-(5k+5)^2\\ &amp;=25k^2-30k-27.\end{aligned}$$</p>
<p style="text-align: justify;">Επειδή $\sum k=80601$ και $\sum k^2=21574201$, προκύπτει $$\begin{aligned}A&amp;=25\cdot 21574201-30\cdot 80601\\ &amp;\quad-27\cdot 402\\ &amp;=536926141.\end{aligned}$$</p>
</details>

```
Evidence: python (un1B_calc.py): direct sum of the 2010 terms 536926141, sum of 25k²−30k−27 for k=0..401 also 536926141.

OLD:
```
<span face="'Trebuchet MS', Trebuchet, sans-serif" style="background-color: #38761d; color: #ffe599; font-size: 16px; line-height: 18px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span face="'Trebuchet MS', Trebuchet, sans-serif" style="background-color: #38761d; color: #333333; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span face="'Trebuchet MS', Trebuchet, sans-serif" style="background-color: red; color: white; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;&nbsp;www.eisatopon.blogspot.com &nbsp;</span><span face="'Trebuchet MS', Trebuchet, sans-serif" style="background-color: red; color: #333333; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: white;">&nbsp;&nbsp;</span><span style="color: white;">&nbsp;</span></span>
```
NEW:
```

```
Evidence: Old blog banner («Διασκεδαστικά Μαθηματικά www.eisatopon.blogspot.com»), not part of the problem.

## 36 — Andreescu roots
OLD:
```
alt="A Collection of Titu Andreescu's Algebraic Inequality Problems [3]"
```
NEW:
```
alt="Εξώφυλλο με τίτλο Algebraic Inequalities by Titu Andreescu και αριθμούς που σχηματίζουν πρόσωπα"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
Έστω a,b,c θετικοί
```
NEW:
```
Έστω $a, b, c$ θετικοί
```
Evidence: Letters in math.

OLD:
```
$$ \sqrt{a^2+2ab} + \sqrt{b^2+2bc} + \sqrt{c^2+2ca} \geq \sqrt{3ab} + \sqrt{3bc} + \sqrt{3ca}. $$</div>
```
NEW:
```
$$\begin{aligned}&amp;\sqrt{a^2+2ab}+\sqrt{b^2+2bc}+\sqrt{c^2+2ca}\\ &amp;\qquad\geq\sqrt{3ab}+\sqrt{3bc}+\sqrt{3ca}.\end{aligned}$$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Από την ανισότητα Cauchy–Schwarz, $$\begin{aligned}&amp;\sqrt{3}\,\sqrt{a^2+ab+ab}\\ &amp;\qquad\geq a+\sqrt{ab}+\sqrt{ab}.\end{aligned}$$ Προσθέτουμε τις τρεις όμοιες σχέσεις. Αν $S$ είναι το πρώτο μέλος της ζητούμενης, τότε $$\begin{aligned}\sqrt3\,S\geq\;&amp;(a+b+c)\\ &amp;+2(\sqrt{ab}+\sqrt{bc}+\sqrt{ca}).\end{aligned}$$</p>
<p style="text-align: justify;">Όμως $a+b+c\geq\sqrt{ab}+\sqrt{bc}+\sqrt{ca}$. Άρα $\sqrt3\,S\geq 3(\sqrt{ab}+\sqrt{bc}+\sqrt{ca})$, που είναι η ζητούμενη. Η ισότητα ισχύει για $a=b=c$.</p>
</details>

```
Evidence: python (un1B_calc.py): minimum of the difference over 10⁶ random triples 3.9·10⁻⁷ > 0. Layout: split over two lines.

## 37 — quadratic at 1/Δ²
OLD:
```
$f (\dfrac{1}{∆^2}) ≥ 0$
```
NEW:
```
$f\left(\dfrac{1}{\Delta^2}\right) \geq 0$
```
Evidence: Unicode symbols inside math replaced by LaTeX, larger parentheses.

OLD:
```
$∆ = b^2 − 4ac$
```
NEW:
```
$\Delta = b^2 - 4ac$
```
Evidence: Same.

OLD:
```
<b>Titu Andreescu, University of Texas at Dallas, USA</b></span></div>
```
NEW:
```
<b>Titu Andreescu, University of Texas at Dallas, ΗΠΑ</b></span></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Από την υπόθεση είναι $c\gt 0$ και $b^3c\geq\dfrac{27}{512}$. Θέτουμε $A=-a\gt 0$ και $D=\sqrt{\Delta}$. Τότε $D^2=b^2+4Ac$, άρα $D\gt b$. Η $f$ είναι μη αρνητική ανάμεσα στις ρίζες της, και η θετική ρίζα είναι $$\frac{b+D}{2A}=\frac{2c}{D-b}.$$ Αρκεί λοιπόν $\dfrac{1}{D^4}\leq\dfrac{2c}{D-b}$, δηλαδή $$2cD^4+b\geq D.$$</p>
<p style="text-align: justify;">Από την ανισότητα αριθμητικού–γεωμετρικού μέσου για τους αριθμούς $2cD^4,\dfrac b3,\dfrac b3,\dfrac b3$, $$2cD^4+b\geq 4D\sqrt[4]{\frac{2b^3c}{27}}\geq 4D\sqrt[4]{\frac{1}{256}}=D.$$</p>
</details>

```
Evidence: python (un1B_calc.py): (3/8)³ = 27/512; 4⁴·2·(27/512)/27 = 1.0; f(1/Δ²) ≥ 0 in 10⁶ random triples with b³c ≥ 27/512. (b+D)(D−b) = D²−b² = 4Ac.

## 38 — heart curves
OLD:
```
alt="The Heart of Math: Όταν τα Μαθηματικά Σχηματίζουν Καρδιές"
```
NEW:
```
alt="Αφίσα The Heart of Math με έξι κόκκινες καρδιές και την εξίσωση της καθεμιάς από κάτω"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
<div><p data-end="491" data-start="360"><strong data-end="400" data-start="377">"The Heart of Math"</strong><br data-end="403" data-start="400" /></p><div style="text-align: justify;"><em data-end="491" data-start="403">Αυτές οι εξισώσεις σχηματίζουν καρδιές — καθεμία με τη δική της μαθηματική προσέγγιση!</em></div>
<p></p>
<hr data-end="496" data-start="493" />
<h3 data-end="524" data-start="498">🔵 <strong data-end="524" data-start="505">Πολική εξίσωση:</strong></h3><div style="text-align: center;">$r=1-sinθ$<span><!--more--></span></div><h3 data-end="524" data-start="498">🟠 <strong data-end="591" data-start="565">Καρτεσιανές εξισώσεις:</strong></h3>
<ol data-end="597" data-start="593">
<li data-end="597" data-start="593"></li>
</ol>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">(</mo><msup><mi>x</mi><mn>2</mn></msup><mo>+</mo><msup><mi>y</mi><mn>2</mn></msup><mo>−</mo><mn>1</mn><msup><mo stretchy="false">)</mo><mn>3</mn></msup><mo>−</mo><msup><mi>x</mi><mn>2</mn></msup><msup><mi>y</mi><mn>3</mn></msup><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">(x^2 + y^2 - 1)^3 - x^2 y^3 = 0</annotation></semantics></math></span></span></span><ol data-end="641" data-start="637" start="2"><li data-end="641" data-start="637"><br /></li>
</ol>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>(y</mi><mo>-</mo><mfrac><mrow><mn>2</mn><mo stretchy="false">(</mo><mi mathvariant="normal">∣</mi><mi>x</mi><mi mathvariant="normal">∣</mi><mo>+</mo><msup><mi>x</mi><mn>2</mn></msup><mo>−</mo><mn>6</mn><mo stretchy="false">)</mo></mrow><mrow><mn>3</mn><mo stretchy="false">(</mo><mi mathvariant="normal">∣</mi><mi>x</mi><mi mathvariant="normal">∣</mi><mo>+</mo><msup><mi>x</mi><mn>2</mn></msup><mo>−</mo><mn>2</mn><mo stretchy="false">)</mo></mrow></mfrac><mo>)+</mo><msup><mi>x</mi><mn>2</mn></msup><mo>=</mo><mn>36</mn></mrow></semantics></math></span></span></span>
<hr data-end="838" data-start="835" />
<h3 data-end="874" data-start="840">🟢 <strong data-end="874" data-start="847">Παραμετρικές εξισώσεις:</strong></h3><div style="text-align: center;"><ol><li>$r = \dfrac{\sin (t) \sqrt{|\cos (t)|}}{\sin (t) + \frac{7}{5}} - 2 \sin (t) + 2$</li></ol></div>
<ol data-end="1098" data-start="1094" start="2">
<li data-end="1098" data-start="1094"></li>
</ol>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo fence="true">{</mo><mtable columnalign="left left" columnspacing="1em" rowspacing="0.36em"><mtr><mtd><mstyle displaystyle="false" scriptlevel="0"><mrow><mi>x</mi><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo><mo>=</mo><mn>16</mn><msup><mrow><mi>sin</mi><mo>⁡</mo></mrow><mn>3</mn></msup><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mstyle></mtd></mtr><mtr><mtd><mstyle displaystyle="false" scriptlevel="0"><mrow><mi>y</mi><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo><mo>=</mo><mn>13</mn><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo><mo>−</mo><mn>5</mn><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><mn>2</mn><mi>t</mi><mo stretchy="false">)</mo><mo>−</mo><mn>2</mn><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><mn>3</mn><mi>t</mi><mo stretchy="false">)</mo><mo>−</mo><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><mn>4</mn><mi>t</mi><mo stretchy="false">)</mo></mrow></mstyle></mtd></mtr></mtable></mrow><annotation encoding="application/x-tex">\begin{cases}
x(t) = 16 \sin^3(t) \\
y(t) = 13 \cos(t) - 5 \cos(2t) - 2 \cos(3t) - \cos(4t)
\end{cases}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="minner"><span class="mord"><span class="mtable"><span class="col-align-l"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span><span class="mclose nulldelimiter"></span></span></span></span></span></span>
<ol data-end="1214" data-start="1210" start="3">
<li data-end="1214" data-start="1210"></li>
</ol>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo fence="true">{</mo><mtable columnalign="left left" columnspacing="1em" rowspacing="0.36em"><mtr><mtd><mstyle displaystyle="false" scriptlevel="0"><mrow><mi>x</mi><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo><mo>=</mo><mi>sin</mi><mo>⁡</mo><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo><mi>log</mi><mo>⁡</mo><mo stretchy="false">(</mo><mi mathvariant="normal">∣</mi><mi>t</mi><mi mathvariant="normal">∣</mi><mo stretchy="false">)</mo></mrow></mstyle></mtd></mtr><mtr><mtd><mstyle displaystyle="false" scriptlevel="0"><mrow><mi>y</mi><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo><mo>=</mo><mi mathvariant="normal">∣</mi><mi>t</mi><mi mathvariant="normal">∣</mi><msqrt><mrow><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></msqrt></mrow></mstyle></mtd></mtr></mtable></mrow><annotation encoding="application/x-tex">\begin{cases}
x(t) = \sin(t) \cos(t) \log(|t|) \\
y(t) = |t| \sqrt{\cos(t)}
\end{cases}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="minner"><span class="mord"><span class="mtable"><span class="col-align-l"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span><span class="mclose nulldelimiter"></span></span></span></span></span></span>
```
NEW:
```
<div><p><strong>Έξι καμπύλες σε σχήμα καρδιάς</strong></p>
<div style="text-align: justify;">Η αφίσα «The Heart of Math» δείχνει έξι καρδιές, την καθεμία με τη δική της εξίσωση.<!--more--></div>
<h3>Πολικές εξισώσεις</h3>
<ol>
<li>Μια καρδιοειδής: $r=1-\sin\theta$.</li>
<li>Μια καρδιά με μυτερή κάτω άκρη: $$\begin{aligned}r=\;&amp;\frac{\sin t\,\sqrt{|\cos t|}}{\sin t+\frac75}\\ &amp;-2\sin t+2.\end{aligned}$$</li>
</ol>
<h3>Καρτεσιανές εξισώσεις</h3>
<ol>
<li>$(x^2+y^2-1)^3-x^2y^3=0$</li>
<li>$$\left(y-\frac{2(|x|+x^2-6)}{3(|x|+x^2+2)}\right)^2+x^2=36$$ Στην αφίσα λείπει ο εκθέτης $2$ της μεγάλης παρένθεσης και στον παρονομαστή είναι τυπωμένο $-2$ αντί για $+2$. Με την τυπωμένη μορφή δεν προκύπτει η καρδιά του σχήματος.</li>
</ol>
<h3>Παραμετρικές εξισώσεις</h3>
<ol>
<li>$$\begin{aligned}x&amp;=16\sin^3 t\\ y&amp;=13\cos t-5\cos 2t\\ &amp;\quad-2\cos 3t-\cos 4t\end{aligned}$$</li>
<li>$$\begin{aligned}x&amp;=\sin t\,\cos t\,\ln|t|\\ y&amp;=|t|^{0{,}3}\sqrt{\cos t}\end{aligned}$$ για $-1\le t\le 1$, $t\ne 0$.</li>
</ol>

```
Evidence: MathWorld, https://mathworld.wolfram.com/HeartCurve.html : «x^2+[y-(2(x^2+|x|-6))/(3(x^2+|x|+2))]^2=36», «x =sintcostln|t|; y =|t|^(3/10)sqrt(cost)», «-1<=t<=1», «r(theta)=2-2sintheta+(sinthetasqrt(|costheta|))/(sintheta+7/5)». The text had no exponent 2, −2 in the denominator, |t| instead of |t|^0.3, a polar curve listed as parametric, empty numbered lists and broken MathML («<mi>(y</mi>»).

OLD:
```
Αυτές οι εξισώσεις δεν είναι απλώς μαθηματικοί τύποι — είναι καλλιτεχνικά μοτίβα. Είναι το 
```
NEW:
```
Οι εξισώσεις αυτές είναι μαζί και καλλιτεχνικά μοτίβα: το 
```
Evidence: Wording after the rewrite.

OLD:
```
<h3 data-end="1333" data-start="1315">❤️ <strong data-end="1333" data-start="1322">Σχόλιο:</strong></h3>
```
NEW:
```
<h3>Σχόλιο</h3>
```
Evidence: Same heading style.

## 40 — Facebook group
OLD:
```
alt="👉 Ελάτε στη νέα μας μαθηματική κοινότητα στο Facebook!"
```
NEW:
```
alt="Διαφημιστική εικόνα της ομάδας Eisatopon Math AI Challenges στο Facebook, με μαθηματικά σύμβολα στο φόντο"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
Το Eisatopon Math AI Challenges αλλάζει επίπεδο!
```
NEW:
```
Η ομάδα Eisatopon Math AI Challenges στο Facebook είναι πλέον δημόσια
```
Evidence: Says what the news is.

OLD:
```
Μετατρέψαμε την ιδιωτική ομαδα σε
```
NEW:
```
Τον Σεπτέμβριο του 2025 μετατρέψαμε την ιδιωτική ομάδα σε
```
Evidence: Typo; the news is dated (post of 17 Sept 2025).

OLD:
```
ώστε να μπορεί να το βρίσκει η
```
NEW:
```
ώστε να μπορεί να τη βρίσκει η
```
Evidence: Grammar (η ομάδα).

OLD:
```
γρίφους, παραδόξα και AI challenges
```
NEW:
```
γρίφους, παράδοξα και AI challenges
```
Evidence: Typo.

OLD:
```
📌 Text (English)
```
NEW:
```
English
```
Evidence: Leftover note.

OLD:
```
We have transformed our private group
```
NEW:
```
In September 2025 we turned our private group
```
Evidence: Same date in the English version.

## 41 — RMM group
OLD:
```
alt="Math groups on Facebook: Romanian Mathematical Magazine (RMM)"
```
NEW:
```
alt="Εικόνα της ομάδας Romanian Mathematical Magazine με ένα μεγάλο κτίριο νεοκλασικού ρυθμού"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><p>Η εικόνα οδηγεί στην ομάδα του Facebook του περιοδικού <em>Romanian Mathematical Magazine</em> (RMM).</p>
<p>Το RMM κυκλοφορεί στο διαδίκτυο, στη διεύθυνση <a href="https://www.ssmrmh.ro/">ssmrmh.ro</a>, με ISSN-L 2501-0099. Ιδρυτής και εκδότης του (founding editor) είναι ο Daniel Sitaru. Δημοσιεύει στα αγγλικά προβλήματα με λύσεις, κυρίως ανισότητες και προβλήματα Ανάλυσης, πολλά από αυτά σε συλλογές με τον τίτλο «Marathon».</p>
<p>Για να δείτε τις αναρτήσεις της ομάδας μπορεί να χρειαστεί σύνδεση στο Facebook.</p></div>
```
Evidence: Headers of the magazine’s files: «ROMANIAN MATHEMATICAL MAGAZINE Founding Editor DANIEL SITARU Available online ISSN-L 2501-0099», e.g. RMM Calculus Marathon 701–800, RMM Inequalities Marathon 101–200, RMM Cyclic Inequalities Marathon 301–400 under http://www.ssmrmh.ro/wp-content/uploads/ (WebSearch). curl: ssmrmh.ro 200; the group link redirects to the Facebook login page.

## 43 — chord
OLD:
```
alt="Your Daily Epsilon of Math 2024 Calendar - 15"
```
NEW:
```
alt="Κύκλος με ακτίνα 5√3, επίκεντρη γωνία 2π/3 και μπλε χορδή x, από το ημερολόγιο Your Daily Epsilon of Math 2024"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
<div style="text-align: justify;">Here is today’s <a href="https://twitter.com/hashtag/dailymaths?src=hashtag_click">#dailymaths</a> problem from _Your Daily Epsilon of Math 2024 Calendar.</div>
```
NEW:
```
<div style="text-align: justify;">Το πρόβλημα είναι από το ημερολόγιο τοίχου <em>Your Daily Epsilon of Math 2024</em> των Rebecca Rapoport και Dean Chung (American Mathematical Society).</div>
```
Evidence: English → Greek; authors and publisher read on the cover in the picture. The hashtag link shows nothing about this problem.

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<div style="text-align: justify;">Σε κύκλο ακτίνας $5\sqrt{3}$ μια χορδή $x$ αντιστοιχεί σε επίκεντρη γωνία $\dfrac{2\pi}{3}$. Πόσο είναι το μήκος $x$ της χορδής;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η κάθετος από το κέντρο στη χορδή χωρίζει τη χορδή και τη γωνία στη μέση. Άρα $$x=2\cdot 5\sqrt3\cdot\sin\frac{\pi}{3}=10\sqrt3\cdot\frac{\sqrt3}{2}=15.$$ Στο ημερολόγιο αυτό η απάντηση είναι ο αριθμός της ημέρας, εδώ 15.</p>
</details>
</article>
```
Evidence: python (un1B_calc.py): 2·5√3·sin(π/3) = 15; the picture shows the day number 15.

## 45 — TED-Ed ships
OLD:
```
</iframe></div></div>
</article>
```
NEW:
```
</iframe></div></div>
<div style="text-align: justify;"><p>Το βίντεο του TED-Ed «How does math guide our ships at sea?» (αφήγηση George Christoph, στα αγγλικά) παρουσιάζει την αρχή των λογαρίθμων μέσα από την ιστορία της ναυσιπλοΐας.</p>
<p>Τους λογαρίθμους παρουσίασε ο John Napier το 1614, στο έργο <em>Mirifici Logarithmorum Canonis Descriptio</em>. Το βιβλίο μετέφρασε στα αγγλικά ο Edward Wright, ειδικός στη ναυσιπλοΐα.</p>
<p>Η χρησιμότητά τους στους υπολογισμούς βρίσκεται στην ιδιότητα $$\log(ab)=\log a+\log b,$$ που μετατρέπει τον πολλαπλασιασμό σε πρόσθεση. Για να πολλαπλασιάσει κανείς δύο αριθμούς, έβρισκε τους λογαρίθμους τους σε πίνακα, τους πρόσθετε και διάβαζε στον πίνακα ποιος αριθμός έχει αυτόν τον λογάριθμο.</p></div>
</article>
```
Evidence: oEmbed 200: «How does math guide our ships at sea? - George Christoph», channel TED-Ed. https://ed.ted.com/lessons/how-does-math-guide-our-ships-at-sea-george-christoph : «Explore the beginnings of logarithms through the history of navigation, adventure and new worlds.» Wikipedia, History of logarithms: «publicly propounded for the first time by John Napier in 1614, in his book entitled Mirifici Logarithmorum Canonis Descriptio»; «Edward Wright, an authority on navigation, translated Napier’s Descriptio into English the next year».

## 46 — dancing graphs
OLD:
```
</object></div>
```
NEW:
```
</object></div>
<div style="text-align: justify;"><p>Στο σύντομο βίντεο «When a mathematician dances» (46 δευτερόλεπτα, Bright Side) ένα ανθρωπάκι χορεύει και τα χέρια του παίρνουν το σχήμα γνωστών γραφικών παραστάσεων.</p>
<p>Στην οθόνη εμφανίζονται μεταξύ άλλων: $$\begin{aligned}&amp;y=x,\quad y=-x,\\ &amp;y=|x|,\quad y=-|x|,\\ &amp;y=x^2,\quad y=x^3,\quad y=\frac1x,\\ &amp;y=\log_a x,\quad y=a^x,\\ &amp;y=\sin x,\quad x^2+y^2=R^2.\end{aligned}$$</p>
<p>Η τελευταία είναι εξίσωση κύκλου και δεν ορίζει συνάρτηση $y=f(x)$: σε κάθε $x$ με $|x|\lt R$ αντιστοιχούν δύο τιμές του $y$.</p></div>
```
Evidence: The uploaded video of the live post was fetched through Chromium (HTTP 200, 1607808 bytes, 46.6 s, 360×360) and viewed frame by frame every 2 s (un1B_vs.png): title «WHEN A MATHEMATICIAN DANCES», the listed formulas, end card «BRIGHT SIDE».

## 47 — two birds
OLD:
```
alt="Pigeon and eagle with height as a function of time"
```
NEW:
```
alt="Δύο φωτογραφίες: ένα περιστέρι πάνω σε πέτρα και ένας αετός που πετά μπροστά σε χιονισμένα βουνά" style="height:auto;max-width:100%;"
```
Evidence: Greek alt text; the picture (615 px) had no maximum width for phones.

OLD:
```
<strong>Να βρεθεί μετά από πόσα λεπτά από την ταυτόχρονη απογείωσή τους
ο αετός και το περιστέρι βρίσκονται στο ίδιο ύψος.</strong>
```
NEW:
```
<strong>Να βρεθεί πόσα λεπτά μετά τη χρονική στιγμή \(t=0\)
ο αετός και το περιστέρι βρίσκονται στο ίδιο ύψος.</strong>
```
Evidence: At t=0 the formulas give the heights 2 and 4 metres, so the birds do not «take off» together from the ground at t=0.

OLD:
```
<strong>Determine how many minutes after taking off at the same time
the eagle and the pigeon are at the same height.</strong>
```
NEW:
```
<strong>Determine how many minutes after the time \(t=0\)
the eagle and the pigeon are at the same height.</strong>
```
Evidence: Same.

OLD:
```
</ul>

</section>

</div>

<div id="en" style="display: none;">
```
NEW:
```
</ul>
<details><summary>Απάντηση</summary>
<p>Λύνουμε την εξίσωση \(|t-2|+3t=2t+4\), δηλαδή \(|t-2|=4-t\).</p>
<p>Για \(t\ge 2\) γίνεται \(t-2=4-t\), άρα \(t=3\). Για \(t\lt 2\) γίνεται \(2-t=4-t\), που είναι αδύνατη.</p>
<p>Η απάντηση είναι το C) 3 λεπτά. Τότε και τα δύο πουλιά βρίσκονται σε ύψος 10 μέτρων.</p>
</details>


</section>

</div>

<div id="en" style="display: none;">
```
Evidence: python (un1B_calc.py): solve |t−2|+3t = 2t+4 → [3]; heights 1+9 = 10 and 6+4 = 10.

OLD:
```
</ul>

</section>

</div>

<script>
```
NEW:
```
</ul>
<details><summary>Answer</summary>
<p>We solve \(|t-2|+3t=2t+4\), that is \(|t-2|=4-t\).</p>
<p>For \(t\ge 2\) it becomes \(t-2=4-t\), so \(t=3\). For \(t\lt 2\) it becomes \(2-t=4-t\), which is impossible.</p>
<p>The answer is C) 3 minutes. Both birds are then at a height of 10 metres.</p>
</details>


</section>

</div>

<script>
```
Evidence: Same computation.

## 48 — missing number
OLD:
```
<div class="separator" style="clear: both; text-align: left;"><span style="text-align: justify;">Ποιος είναι ο αριθμός που λείπει;</span></div>
```
NEW:
```
<div>Στο τετράγωνο $4\times 4$ λείπει ένας αριθμός. Ποιος είναι;</div>
```
Evidence: Text must not be inside div.separator (layout rule).

OLD:
```
alt="38 - Βρες τον αριθμό <img src='https://pic.sopili.net/pub/emoji/noto-emoji/png/128/emoji_u2753.png' width=20 height=20>"
```
NEW:
```
alt="Τετράγωνο 4×4 με έγχρωμα κελιά και μονοψήφιους αριθμούς, με ένα ερωτηματικό στην τελευταία σειρά"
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
<div>Οι αριθμοί της εικόνας είναι: $$\begin{array}{|c|c|c|c|}\hline 6&amp;4&amp;2&amp;7\\ \hline 3&amp;2&amp;7&amp;9\\ \hline 4&amp;3&amp;2&amp;8\\ \hline 9&amp;?&amp;1&amp;9\\ \hline\end{array}$$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ένας κανόνας που ταιριάζει σε όλες τις γνωστές στήλες είναι ο εξής: πολλαπλασιάζουμε τους τρεις πρώτους αριθμούς της στήλης και προσθέτουμε τα ψηφία του γινομένου, ώσπου να μείνει ένα ψηφίο.</p>
<ul>
<li>Πρώτη στήλη: $6\cdot3\cdot4=72$ και $7+2=9$.</li>
<li>Τρίτη στήλη: $2\cdot7\cdot2=28$, $2+8=10$ και $1+0=1$.</li>
<li>Τέταρτη στήλη: $7\cdot9\cdot8=504$ και $5+0+4=9$.</li>
</ul>
<p>Στη δεύτερη στήλη $4\cdot2\cdot3=24$ και $2+4=6$. Με αυτόν τον κανόνα ο αριθμός που λείπει είναι το $6$.</p>
</details>
</article>
```
Evidence: python (un1B_calc.py): digital roots of the column products [9, 6, 1, 9] for columns 1, 2, 3, 4; the grid was read from the picture (un1B_img48_0.jpg; the file in un1i is only the emoji of the alt text). The series gives no rule, so the answer states the rule used.

## TITLE 25: Αποδείξτε ότι 9(x+y)(y+z)(z+x) ≥ 8xyz(xy+yz+zx) για θετικούς x, y, z με μια συνθήκη
## TITLE 26: Αν a² + b² + c² ≤ 3, αποδείξτε ότι (a+b+c)(a+b+c−abc) ≥ 2(a²b + b²c + c²a) (Τουρκία 2016)
## TITLE 27: Αν |(a−b)(b−c)(c−a)| = 1, ποια είναι η ελάχιστη τιμή του |a| + |b| + |c|; (Silk Road)
## TITLE 28: Ανισότητα (b+c)/a² + (c+a)/b² + (a+b)/c² + 45/(a+b+c) ≥ 7/a + 7/b + 7/c για θετικούς a, b, c
## TITLE 29: Αν abcd = 1, αποδείξτε ότι 1/(a+1)² + 1/(b+1)² + 1/(c+1)² + 1/(d+1)² ≥ 1 (Κίνα 2005)
## TITLE 32: Σύστημα με ρίζες: √(x+1) − √(6−y) + 5 = 2√(6+5x−y²) και x⁴ + 5x² − √y = y⁴ + 5y² − √x
## TITLE 35: Υπολογίστε το άθροισμα 1² + 2² + 3² − 4² − 5² + 6² + 7² + 8² − 9² − 10² + … − 2010²
## TITLE 36: Αποδείξτε ότι √(a²+2ab) + √(b²+2bc) + √(c²+2ca) ≥ √(3ab) + √(3bc) + √(3ca)
## TITLE 37: Τριώνυμο f(x) = ax² + bx + c με a < 0 < b και b∛c ≥ 3/8: Αποδείξτε ότι f(1/Δ²) ≥ 0
## TITLE 38: Έξι εξισώσεις που σχεδιάζουν καρδιές: Πολικές, καρτεσιανές και παραμετρικές
## TITLE 40: Eisatopon Math AI Challenges: Η δημόσια ομάδα του eisatopon στο Facebook
## TITLE 41: Romanian Mathematical Magazine (RMM): Η ομάδα του περιοδικού στο Facebook
## TITLE 43: Χορδή κύκλου ακτίνας 5√3 με επίκεντρη γωνία 2π/3: Πόσο είναι το μήκος της;
## TITLE 45: Λογάριθμοι και ναυσιπλοΐα: Πώς τα μαθηματικά οδηγούσαν τα πλοία (βίντεο TED-Ed)
## TITLE 46: Ο χορός των γραφικών παραστάσεων: Συναρτήσεις με κινήσεις των χεριών (βίντεο)
## TITLE 47: Περιστέρι και αετός: Πότε πετούν στο ίδιο ύψος, αν h = |t − 2| + 3t και h = 2t + 4;
## TITLE 48: Ποιος αριθμός λείπει από το τετράγωνο 4×4 με γραμμές 6-4-2-7, 3-2-7-9 και 4-3-2-8;

## IMG 40
AI-made banner with meaningless formulas in the background («(a+b)' = √(a²+2ab²», «a = −b²»). It is the banner of the owner's own group and nothing in the text refers to the formulas: KEEP; if the owner has a clean banner, replace it.

## IMG 38
Third heart (row 2, left): the exponent 2 of the big parenthesis is missing and the denominator has −2 instead of +2. KEEP the picture; the text now says it and gives the right equation.

## UNVERIFIED
- #25, #27: the contests («China Junior High School Mathematics League», «Silk Road») could not be traced to a year; one WebSearch each. The statements are proved, the credit lines stay unchanged.
- #32: no printed source found for the system; the corrected second equation rests on the computation in the Evidence.
- #41: the link redirects to the Facebook login page, so the content of the group was not seen.

## NOTES
- #46: in the batch JSON the video is an <object class="BLOG_video_class" contentid=…>, on the live page it is an iframe blogger.com/video.g. After publishing check that the video still plays; if not, use the iframe of the live content (all5.json).
- #49 and un1#50, #51 (group C): the host spacemath.gsfc.nasa.gov is gone from the DNS. all5.json has 36 live posts with links to it; those with label «SPACE MATH @ NASA» have the same dead links.
- un1i/48_00.jpg and 49_00.jpg are only the emoji of the old alt text; the real pictures were fetched and viewed.
- #29: AoPS and a second collection say China TST 2005, not 2004. #26: Turkey JBMO TST 2016, not the senior TST.
- #40: «δεκάδες νέες αναρτήσεις καθημερινά» was left: all5.json has 28 posts dated 17 Sept 2025, the day of the post.

## LABELS
- 25: Ανισότητες | Άλγεβρα | Μαθηματικοί διαγωνισμοί
- 26: Ανισότητες | Άλγεβρα | Μαθηματικοί διαγωνισμοί
- 27: Ανισότητες | Άλγεβρα | Μαθηματικοί διαγωνισμοί
- 28: Ανισότητες | Άλγεβρα
- 29: Ανισότητες | Άλγεβρα | Μαθηματικοί διαγωνισμοί
- 32: Συστήματα | Εξισώσεις | Άλγεβρα
- 35: Άλγεβρα | Αριθμητική
- 36: Ανισότητες | Άλγεβρα
- 37: Άλγεβρα | Ανισότητες | Πολυώνυμα
- 38: Γνωστές καμπύλες | Εξισώσεις | Τέχνη και Μαθηματικά
- 40: Ιστοσελίδες
- 41: Ιστοσελίδες | Μαθηματικά περιοδικά
- 43: Γεωμετρία | Κύκλος
- 45: TEDEd | Λογάριθμοι | Video
- 46: Συναρτήσεις | Video | Τέχνη και Μαθηματικά
- 47: Εξισώσεις | Συναρτήσεις | Άλγεβρα
- 48: Αριθμογρίφοι | Γρίφοι

## DESC
- 25: Από μια συνθήκη για τους θετικούς x, y, z προκύπτει ότι xyz = x + y + z και αποδεικνύεται μια ανισότητα. Με λύση.
- 26: Ανισότητα για μη αρνητικούς a, b, c με a² + b² + c² ≤ 3, από τον τουρκικό διαγωνισμό επιλογής για την JBMO 2016. Με λύση.
- 27: Ζητείται η ελάχιστη τιμή του αθροίσματος των απολύτων τιμών, όταν το γινόμενο των διαφορών έχει απόλυτη τιμή 1. Με λύση.
- 28: Ανισότητα του Titu Andreescu με κλάσματα για τρεις θετικούς αριθμούς και απόδειξη με άθροισμα τετραγώνων.
- 29: Ανισότητα του Vasile Cirtoaje για τέσσερις θετικούς αριθμούς με γινόμενο 1. Η απόδειξη στηρίζεται σε ένα λήμμα για δύο αριθμούς.
- 32: Να λυθεί ένα σύστημα δύο εξισώσεων με τετραγωνικές ρίζες. Η λύση χρησιμοποιεί μια γνησίως αύξουσα συνάρτηση και μια αντικατάσταση.
- 35: Τα τετράγωνα των αριθμών από 1 έως 2010 με πρόσημα που επαναλαμβάνονται ανά πέντε. Ο υπολογισμός γίνεται με πεντάδες όρων.
- 36: Ανισότητα με τετραγωνικές ρίζες για θετικούς a, b, c από συλλογή προβλημάτων του Titu Andreescu, με απόδειξη Cauchy–Schwarz.
- 37: Για το τριώνυμο f(x) = ax² + bx + c με a < 0 < b και b∛c ≥ 3/8 ζητείται να αποδειχθεί ότι f(1/Δ²) ≥ 0. Με απόδειξη.
- 38: Μια αφίσα με έξι καμπύλες σε σχήμα καρδιάς και οι εξισώσεις τους, με διόρθωση ενός τύπου που είναι τυπωμένος λάθος.
- 40: Η ομάδα Eisatopon Math AI Challenges στο Facebook έγινε δημόσια τον Σεπτέμβριο του 2025. Ο σύνδεσμος της ομάδας, στα ελληνικά και στα αγγλικά.
- 41: Σύνδεσμος για την ομάδα στο Facebook του περιοδικού Romanian Mathematical Magazine και λίγα στοιχεία για το περιοδικό.
- 43: Σε κύκλο με γνωστή ακτίνα και επίκεντρη γωνία 2π/3 ζητείται το μήκος της χορδής. Από το ημερολόγιο Your Daily Epsilon of Math 2024.
- 45: Βίντεο του TED-Ed, στα αγγλικά, για την αρχή των λογαρίθμων μέσα από την ιστορία της ναυσιπλοΐας, και πώς ο λογάριθμος απλοποιεί τις πράξεις.
- 46: Σε βίντεο 46 δευτερολέπτων ένα ανθρωπάκι δείχνει με τα χέρια του τις γραφικές παραστάσεις γνωστών συναρτήσεων.
- 47: Το ύψος ενός περιστεριού και ενός αετού δίνεται ως συνάρτηση του χρόνου. Ζητείται πότε βρίσκονται στο ίδιο ύψος, με πέντε επιλογές και λύση.
- 48: Γρίφος με αριθμούς σε τετράγωνο 4×4: ποιος αριθμός λείπει από την τελευταία γραμμή; Με έναν κανόνα που ταιριάζει σε όλες τις στήλες.
