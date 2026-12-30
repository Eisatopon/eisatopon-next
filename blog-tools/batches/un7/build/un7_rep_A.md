# un7 group A: posts 0–24

## DUP un7#3 6512796385479858855 live 3267717225729603089
KEEP 3267717225729603089, DELETE un7#3 6512796385479858855. The same problem of the school book with the same solution, word for word, and the same figure.

## DUP un7#5 6914844524042863446 live 7450159271162342689
KEEP 7450159271162342689, DELETE un7#5 6914844524042863446. The same problem and figure (isosceles triangle, CD = AB, triangle CEB is 3-4-5); the live statement is more precise. The proof for the kept post is in un7_live_A.md.

## DUP un7#13 4840245751582458499 live 4210373053065386451
KEEP 4210373053065386451, DELETE un7#13 4840245751582458499. Same subject (Fibonacci numbers as diagonal sums of Pascal's triangle); #13 is one sentence with a picture whose row 6 is wrong (1 6 15 20 15 5 1 instead of 1 6 15 20 15 6 1). The proof that #13 asks for goes into the kept post, un7_live_A.md.

## DUP un7#15 8731855108148710472 live 3974336332216468437
KEEP 3974336332216468437, DELETE un7#15 8731855108148710472. The same series for π from Pascal's triangle; the kept post explains the binomial coefficients, while the formula picture of #15 has a wrong denominator (384 instead of 364). The name of the discoverer goes into the kept post, un7_live_A.md.

## DUP un7#23 4308811223875695326 live 4582520766192465426
KEEP 4582520766192465426, DELETE un7#23 4308811223875695326 (already decided in un2_rep_A.md).

All five kept posts answer 200 (curl) and none is marked DELETE in un1–un6. Looked at and not duplicates: #7 (proof by similar triangles; 1603063082821035788 is a GIF, 2181589710209050773 a rearrangement), #16 (contest problem; 4152987163256045871 is a long article on the deltoid), #19 (6137577383318768491 is a vector exercise), #20 (4404912166531175413 and 6535514816772937980 are GIFs with one sentence), #22 (2270865848905432979 treats the theorem on rings, without the cycloid).

## 0 — circumcentre distances
OLD:
```
alt="Καθετότητες από το Κέντρο του Περιγεγραμμένου Κύκλου"
```
NEW:
```
alt="Διακοσμητική εικόνα: πολύχρωμα γεωμετρικά σχήματα μέσα σε δίσκο"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
$$\frac{m}{a} + \frac{n}{b} + \frac{p}{c} = \frac{mnp}{abc}.$$
```
NEW:
```
$$\frac{a}{m} + \frac{b}{n} + \frac{c}{p} = \frac{abc}{4mnp}.$$
```
Evidence: The printed relation is false. python (un7A_calc.py), three random acute triangles: m/a+n/b+p/c − mnp/(abc) = 0.989793, 0.932598, 0.964096 (not 0); a/m+b/n+c/p − abc/(4mnp) = 2.5e-29, 6.3e-30, −6.3e-30.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $O$ το περίκεντρο και $A,B,C$ οι γωνίες απέναντι από τις πλευρές $a,b,c$. Το τρίγωνο είναι οξυγώνιο, άρα το $O$ βρίσκεται στο εσωτερικό του. Η πλευρά $a$ φαίνεται από το $O$ με επίκεντρη γωνία $2A$ και η κάθετη $m$ διχοτομεί αυτή τη γωνία. Επομένως $$\begin{aligned}\tan A&amp;=\frac{a}{2m},\\ \tan B&amp;=\frac{b}{2n},\\ \tan C&amp;=\frac{c}{2p}.\end{aligned}$$</p>
<p style="text-align: justify;">Αφού $A+B+C=180^\circ$, ισχύει $$\begin{aligned}&amp;\tan A+\tan B+\tan C\\ &amp;\qquad=\tan A\,\tan B\,\tan C.\end{aligned}$$ Άρα $$\frac{a}{2m}+\frac{b}{2n}+\frac{c}{2p}=\frac{abc}{8mnp}.$$ Πολλαπλασιάζουμε με $2$ και προκύπτει το ζητούμενο.</p>
</details>
</article>
```
Evidence: Same script; the post had no proof.


## 1 — centroid of an octagon
OLD:
```
alt="Κέντρο βάρους οκταγώνου"
```
NEW:
```
alt="Πορτοκαλί οκτάγωνο ABCDEFGH και το σημείο X στο εσωτερικό του"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
$Α(0, 0)$, $Β(0,1)$
```
NEW:
```
$A(0,0)$, $B(0,1)$
```
Evidence: Greek capitals Α, Β, Ε, Η inside the math replaced by Latin letters, as in the name ABCDEFGH and in the figure.

OLD:
```
$Ε(2, 3)$
```
NEW:
```
$E(2,3)$
```
Evidence: Same.

OLD:
```
$Η(2,1)$
```
NEW:
```
$H(2,1)$
```
Evidence: Same.

OLD:
```
Aν οι συντεταγμένες του κέντρου βάρους του είναι
```
NEW:
```
Το κέντρο βάρους της επιφάνειας του οκταγώνου σημειώνεται στο σχήμα με $X$. Αν οι συντεταγμένες του είναι
```
Evidence: Latin A in «Aν»; the figure names the point X; «της επιφάνειας» makes clear that the centroid of the area is meant.

OLD:
```
με $x_G=\dfrac{m}{n}$, να
```
NEW:
```
όπου $x_G=\dfrac{m}{n}$ ανάγωγο κλάσμα, να
```
Evidence: m − n is defined only for a reduced fraction.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Χωρίζουμε το οκτάγωνο με τις $x=1$ και $x=2$ σε τρία κομμάτια.</p>
<p style="text-align: justify;">Για $0\le x\le 1$ το ύψος του είναι $(x+1)-\dfrac{x}{2}=1+\dfrac{x}{2}$. Για $1\le x\le 2$ είναι $3-\dfrac{x}{2}$. Για $2\le x\le 3$ είναι $(4-x)-1=3-x$.</p>
<p style="text-align: justify;">Τα εμβαδά είναι $\dfrac54,\ \dfrac94,\ \dfrac12$, με άθροισμα $4$. Οι ροπές ως προς τον άξονα $y$ είναι $$\begin{aligned}\int_0^1 x\left(1+\frac x2\right)dx&amp;=\frac23,\\ \int_1^2 x\left(3-\frac x2\right)dx&amp;=\frac{10}{3},\\ \int_2^3 x(3-x)\,dx&amp;=\frac76.\end{aligned}$$</p>
<p style="text-align: justify;">Άρα $x_G=\dfrac{1}{4}\left(\dfrac23+\dfrac{10}3+\dfrac76\right)=\dfrac{31}{24}$ και $m-n=31-24=7$.</p>
</details>
</article>
```
Evidence: python (un7A_calc.py), shoelace formulas with fractions: area 4, G = (31/24, 3/2). un7A_calc2.py: areas 5/4, 9/4, 1/2 and moments 2/3, 10/3, 7/6.


## 2 — Canada 2013
OLD:
```
alt="Κύκλοι περιγεγραμμένοι και κέντρο βάρους σε ορθογώνιο τρίγωνο"
```
NEW:
```
alt="Διακοσμητική εικόνα: χρυσός κύκλος σε μαύρο φόντο και οι λέξεις Love Geometry"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
$\angle BCA = 90^\circ∠$
```
NEW:
```
$\angle BCA = 90^\circ$
```
Evidence: Stray «∠» after the degree sign.

OLD:
```
2018 Canadian Mathematical Olympiad</a>
```
NEW:
```
Μαθηματική Ολυμπιάδα Καναδά 2013, 3ο πρόβλημα</a>
```
Evidence: Wrong year. Official paper https://cms.math.ca/wp-content/uploads/2019/07/exam2013.pdf, «45th Canadian Mathematical Olympiad, Wednesday, March 27, 2013», problem 3: «Let G be the centroid of a right-angled triangle ABC with ∠BCA = 90◦ … Prove that the circumcircles of triangles AQG and BPG meet at a point on side AB.»

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $D$ το ίχνος του ύψους από το $C$ στην $AB$. Δείχνουμε ότι και οι δύο κύκλοι περνούν από το $D$.</p>
<p style="text-align: justify;">Η $CG$ είναι η διάμεσος προς την υποτείνουσα, άρα $\angle ACG=\angle CAB=\angle CPA$. Τα τρίγωνα $ACG$ και $APC$ έχουν και κοινή τη γωνία στο $A$, οπότε είναι όμοια και $$AC^2=AG\cdot AP.$$</p>
<p style="text-align: justify;">Στο ορθογώνιο τρίγωνο ισχύει επίσης $AC^2=AD\cdot AB$. Επομένως $AG\cdot AP=AD\cdot AB$, δηλαδή τα σημεία $B,P,G,D$ είναι ομοκυκλικά.</p>
<p style="text-align: justify;">Με τον ίδιο τρόπο $BC^2=BG\cdot BQ=BD\cdot BA$, άρα και τα $A,Q,G,D$ είναι ομοκυκλικά. Οι δύο κύκλοι τέμνονται λοιπόν στο $D$, που ανήκει στο ευθύγραμμο τμήμα $AB$.</p>
</details>
</article>
```
Evidence: python (un7A_calc.py), three random right triangles: with AP = AC²/AG and BQ = BC²/BG the angle conditions hold (differences < 1e-15) and the cross-ratios of A,Q,G,D and B,P,G,D are real (imaginary parts < 1e-15).


## 4 — right triangle in a parabola
OLD:
```
alt="Ορθογώνιο τρίγωνο σε παραβολή"
```
NEW:
```
alt="Παραβολή με κορυφή το O, οριζόντια χορδή AB και σημείο C της καμπύλης με ορθή γωνία ACB, και μεγέθυνση του τριγώνου"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
να βρείτε τη τεταγμένη
```
NEW:
```
να βρείτε την τεταγμένη
```
Evidence: Final ν before τ.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $A(-k,k^2)$, $B(k,k^2)$ με $k\gt 0$ και $C(c,c^2)$. Οι συντελεστές διεύθυνσης των $AC$ και $BC$ είναι $c-k$ και $c+k$. Η γωνία στο $C$ είναι ορθή, άρα $$(c-k)(c+k)=-1,$$ δηλαδή $k^2-c^2=1$.</p>
<p style="text-align: justify;">Το ύψος του τριγώνου από το $C$ είναι λοιπόν $k^2-c^2=1$ και το εμβαδόν του είναι $\dfrac12\cdot 2k\cdot 1=k$. Επομένως $k=2$ και η τεταγμένη του $C$ είναι $c^2=k^2-1=3$.</p>
</details>
</article>
```
Evidence: python (un7A_calc.py): k = 2 gives c = ±√3; un7A_calc2.py: triangle (−2,4), (2,4), (√3,3): scalar product at C 0, area 2.


## 6 — three circles in a circle
OLD:
```
Στο παρακάτω σχήμα, αν $a+b+c = d$, να αποδείξετε
```
NEW:
```
Στο παρακάτω σχήμα οι κύκλοι με κέντρα $A, B, C$ και ακτίνες $a, b, c$ εφάπτονται εξωτερικά ανά δύο. Και οι τρεις εφάπτονται εσωτερικά στον κύκλο με κέντρο $D$ και ακτίνα $d$. Αν $a+b+c = d$, να αποδείξετε
```
Evidence: The data were only in the picture; typed out.

OLD:
```
alt="$a+b+c = d$"
```
NEW:
```
alt="Κύκλος με κέντρο D και ακτίνα d, μέσα του τρεις εφαπτόμενοι κύκλοι με κέντρα A, B, C και το τρίγωνο ABC"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Από τις επαφές έχουμε $BC=b+c$, $CA=c+a$, $AB=a+b$. Από τις εσωτερικές επαφές και τη σχέση $d=a+b+c$ προκύπτει $$\begin{aligned}DA&amp;=d-a=b+c=BC,\\ DB&amp;=d-b=c+a=CA,\\ DC&amp;=d-c=a+b=AB.\end{aligned}$$</p>
<p style="text-align: justify;">Στο σχήμα το $D$ βρίσκεται στην άλλη πλευρά της $AB$ από το $C$. Το τετράπλευρο $ACBD$ έχει τις απέναντι πλευρές του ίσες ($DA=BC$, $DB=CA$), άρα είναι παραλληλόγραμμο. Οι διαγώνιοί του $AB$ και $DC$ είναι ίσες, άρα είναι ορθογώνιο. Επομένως $\angle ACB=90^\circ$.</p>
</details>
</article>
```
Evidence: python (un7A_calc.py): the Cayley–Menger determinant of four points with equal opposite distances factors as −4(x−y−z)(x−y+z)(x+y−z) in the squares x, y, z of the sides, so four coplanar points force a right triangle. Pixel check of the picture: midpoints of AB and CD coincide (254, 173).


## 7 — altitude theorem
OLD:
```
alt="Θεώρημα του Ύψους σε Ορθογώνιο Τρίγωνο"
```
NEW:
```
alt="Ορθογώνιο τρίγωνο ABC με ύψος CD = h, τμήματα p και q, τετράγωνο πλευράς h και ορθογώνιο με πλευρές p και q"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
<p>Από την ομοιότητα παίρνουμε:</p>
```
NEW:
```
<p style="text-align: justify;">Άρα και τα τρίγωνα \( \triangle ACD \) και \( \triangle CBD \) είναι μεταξύ τους όμοια. Από τις πλευρές τους παίρνουμε:</p>
```
Evidence: The proportion h/p = q/h belongs to the pair ACD, CBD, which the text never named.

OLD:
```
\frac{h}{p} = \frac{q}{h}
\quad \Rightarrow \quad
h^2 = pq \quad \Rightarrow \quad
h = \sqrt{pq}
\quad (h, p, q &gt; 0)
```
NEW:
```
\begin{aligned}
\frac{h}{p} = \frac{q}{h}
\quad &amp;\Rightarrow \quad h^2 = pq\\
&amp;\Rightarrow \quad h = \sqrt{pq},
\end{aligned}
```
Evidence: Layout: one long line split for a phone; h, p, q are lengths, so the note «> 0» is not needed.


## 8 — altitude of the a, 4a triangle
OLD:
```
alt="$\dfrac{ψ}{χ}=?$"
```
NEW:
```
alt="Ορθογώνιο τρίγωνο με κάθετες πλευρές a και 4a, το ύψος προς την υποτείνουσα και τα τμήματα x και y"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
Να βρεθεί ο λόγος $\dfrac{ψ}{χ}$ των τμημάτων που διαιρεί το ύψος την υποτείνουσα.
```
NEW:
```
Το ύψος χωρίζει την υποτείνουσα σε δύο τμήματα: το $x$, δίπλα στην πλευρά $a$, και το $y$, δίπλα στην πλευρά $4a$. Να βρεθεί ο λόγος $\dfrac{y}{x}$.
```
Evidence: The figure uses x and y, the text χ and ψ; it is now said which segment is which.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Αν $c$ είναι η υποτείνουσα, το τετράγωνο κάθε κάθετης πλευράς ισούται με το γινόμενο της υποτείνουσας επί την προβολή της: $$a^2=c\,x,\qquad (4a)^2=c\,y.$$</p>
<p style="text-align: justify;">Διαιρούμε κατά μέλη και παίρνουμε $\dfrac{y}{x}=\dfrac{16a^2}{a^2}=16$.</p>
</details>
</article>
```
Evidence: python (un7A_calc2.py): coordinates (0,0), (0,1), (4,0): y/x = 16.


## 9 — BD/CD = 5
OLD:
```
alt="$\dfrac{AB}{AC}=?$"
```
NEW:
```
alt="Κόκκινος κύκλος με εγγεγραμμένο τρίγωνο ABC, οι εφαπτόμενες PB και PC και το σημείο D όπου η AP τέμνει τη BC"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
$PC$ εφαπτόμενα τμήματα του.
```
NEW:
```
$PC$ τα εφαπτόμενα τμήματα από το $P$ προς αυτόν.
```
Evidence: Wording.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Τα τρίγωνα $ABP$ και $ACP$ έχουν κοινή πλευρά $AP$, άρα ο λόγος των εμβαδών τους είναι $\dfrac{BD}{CD}$.</p>
<p style="text-align: justify;">Από τη γωνία χορδής και εφαπτομένης είναι $\angle PBC=\angle PCB=A$. Άρα $\angle ABP=B+A=180^\circ-C$ και $\angle ACP=C+A=180^\circ-B$. Επειδή $PB=PC$, έχουμε $$\begin{aligned}\frac{BD}{CD}&amp;=\frac{AB\cdot PB\cdot\sin C}{AC\cdot PC\cdot\sin B}\\ &amp;=\left(\frac{AB}{AC}\right)^2,\end{aligned}$$ αφού $\dfrac{\sin C}{\sin B}=\dfrac{AB}{AC}$.</p>
<p style="text-align: justify;">Επομένως $\dfrac{AB}{AC}=\sqrt5$.</p>
</details>
</article>
```
Evidence: python (un7A_calc.py): (BD/CD)/(AB/AC)² = 1.0 for two triangles on the unit circle.


## 10 — P, D, E, M concyclic
OLD:
```
Έστω <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο"/> ένα οξυγώνιο τρίγωνο με <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1bbebec6968ed8b11109611eb94ae9c5.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 2"/> και <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9582c5b28916a1b0b24404097d4d664d.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 3"/> ο περίκυκλός του με <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f186217753c37b9b9f958d906208506e.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 4"/> το περίκεντρο.&nbsp;
```
NEW:
```
Έστω $ABC$ ένα οξυγώνιο τρίγωνο με $AC\gt AB$ και $(O)$ ο περίκυκλός του με $O$ το περίκεντρο.
```
Evidence: The 15 formulas were single pictures from mathematica.gr, each shown on a line of its own (display:block). All were viewed and typed in LaTeX.

OLD:
```
alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 5"
```
NEW:
```
alt="Τρίγωνο ABC με τον περίκυκλό του, οι εφαπτόμενες στα B και C που τέμνονται στο S, και διακεκομμένος κύκλος από τα P, D, E, M"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
Τον <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9582c5b28916a1b0b24404097d4d664d.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 6"/> επανατέμνει στο <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 7"/> η κάθετη από το <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 8"/> προς την <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 9"/> ενώ οι εφαπτόμενές του στα <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4b9bca0a86aa323765b1ca6e05d18856.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 10"/> τέμνονται στο <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5dbc98dcc983a70728bd082d1a47546e.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 11"/>. Αν <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6fd94a187880b7229173ccf92ef8713c.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 12"/> <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a3b4b7e72840e0c85cd143bffd044c9f.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 13"/>, <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ecc75add5149fadd7347261cbd57bb66.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 14"/> και <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 15"/> το μέσο του <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cf75e54791dd1f49f918345fdfe2430b.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 16"/>, δείξτε ότι <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e7a304bca2a03e6e3191229f5286a5d6.png" alt="Τρίγωνο που θέλει να γίνει αερόστατο - Εικόνα 17"/> ομοκυκλικά.
```
NEW:
```
Η κάθετη από το $A$ προς την $BC$ τέμνει ξανά τον $(O)$ στο $D$, ενώ οι εφαπτόμενες του $(O)$ στα $B, C$ τέμνονται στο $S$. Η $AS$ τέμνει ξανά τον $(O)$ στο $E$ (με $E\neq A$) και η $AD$ τέμνει την $BO$ στο $P$. Αν $M$ είναι το μέσο του $DC$, δείξτε ότι τα σημεία $P, D, E, M$ είναι ομοκυκλικά.
```
Evidence: Same; pictures 10_05 … 10_15: D, A, BC, «B, C», S, «{E} = AS ∩ (O)», «(E ≠ A)», «{P} = AD ∩ BO», M, DC, «P, D, E, M».

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Δείχνουμε ότι τα τρίγωνα $EAP$ και $ECM$ είναι όμοια.</p>
<p style="text-align: justify;"><b>Γωνίες.</b> Είναι $\angle EAP=\angle EAD=\angle ECD=\angle ECM$, γιατί βαίνουν στο ίδιο τόξο $ED$.</p>
<p style="text-align: justify;"><b>Ο λόγος $AP:CM$.</b> Είναι $\angle PBC=\angle OBC=90^\circ-A$ και $\angle CBD=\angle CAD=90^\circ-C$. Άρα $\angle PBD=180^\circ-A-C=\angle ABC$, οπότε $\angle ABP=\angle CBD$. Επίσης $\angle BAP=\angle BAD=\angle BCD$. Τα τρίγωνα $BAP$ και $BCD$ είναι λοιπόν όμοια και $\dfrac{AP}{CD}=\dfrac{AB}{BC}$. Αφού $CD=2\,CM$, έχουμε $\dfrac{AP}{CM}=\dfrac{2AB}{BC}$.</p>
<p style="text-align: justify;"><b>Ο λόγος $EA:EC$.</b> Η $AE$ περνά από το σημείο τομής $S$ των εφαπτομένων, άρα $AB\cdot EC=AC\cdot BE$. Από το θεώρημα του Πτολεμαίου, $$\begin{aligned}AE\cdot BC&amp;=AB\cdot EC+AC\cdot BE\\ &amp;=2AB\cdot EC,\end{aligned}$$ δηλαδή $\dfrac{EA}{EC}=\dfrac{2AB}{BC}$.</p>
<p style="text-align: justify;">Οι δύο λόγοι είναι ίσοι, άρα τα τρίγωνα $EAP$ και $ECM$ είναι όμοια και $\angle EPA=\angle EMC$. Οι ευθείες $AP$ και $CM$ τέμνονται στο $D$, επομένως τα σημεία $P, D, E, M$ βρίσκονται στον ίδιο κύκλο.</p>
</details>
</article>
```
Evidence: python (un7A_calc.py), two triangles with AC > AB on the unit circle: |E| = 1, imaginary part of the cross-ratio of P, D, E, M ≈ 1e-29, EA/EC − 2AB/BC ≈ 2e-31, AP/CM − 2AB/BC ≈ 2e-31.


## 11 — limit in a triangle
OLD:
```
alt="Όριο σε τρίγωνο - 4"
```
NEW:
```
alt="Τρίγωνο ABC με τον εγγεγραμμένο κύκλο, τη διάμεσο AD και το σημείο E όπου η AD τέμνει τη χορδή των σημείων επαφής"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
<div style="text-align: right;"><a href="https://x.com/Eduard16180">
```
NEW:
```
<div style="text-align: justify;">Σε τρίγωνο $ABC$ το $D$ είναι το μέσο της $BC$. Ο εγγεγραμμένος κύκλος εφάπτεται στις $AB$ και $AC$, και η χορδή που ενώνει τα δύο σημεία επαφής τέμνει τη διάμεσο $AD$ στο $E$. Να βρεθεί το όριο $$\lim_{\frac{AE}{DE}\to 2}\frac{\cos\frac{B-C}{2}}{\cos\frac{B+C}{2}}.$$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $a,b,c$ οι πλευρές του τριγώνου και $s$ η ημιπερίμετρος. Τα σημεία επαφής απέχουν από το $A$ απόσταση $s-a$. Αν $AE=t\cdot AD$, τότε $$\overrightarrow{AE}=\frac t2\overrightarrow{AB}+\frac t2\overrightarrow{AC}.$$ Το $E$ ανήκει στη χορδή των σημείων επαφής, άρα $$\frac{t}{2}\cdot\frac{c}{s-a}+\frac t2\cdot\frac{b}{s-a}=1,$$ δηλαδή $t=\dfrac{b+c-a}{b+c}$.</p>
<p style="text-align: justify;">Επομένως $\dfrac{AE}{DE}=\dfrac{t}{1-t}=\dfrac{b+c}{a}-1$.</p>
<p style="text-align: justify;">Από τον νόμο των ημιτόνων, $$\begin{aligned}\frac{b+c}{a}&amp;=\frac{\sin B+\sin C}{\sin(B+C)}\\ &amp;=\frac{\cos\frac{B-C}{2}}{\cos\frac{B+C}{2}}.\end{aligned}$$ Η παράσταση ισούται λοιπόν πάντα με $\dfrac{AE}{DE}+1$, και το ζητούμενο όριο είναι $3$.</p>
</details>
<div style="text-align: right;"><a href="https://x.com/Eduard16180">
```
Evidence: The statement was only in the picture (BD = CD and the limit). python (un7A_calc.py), two random triangles: cos((B−C)/2)/cos((B+C)/2) = AE/DE + 1 = (b+c)/a = 3.152856643 and 3.266469287.

OLD:
```
@Eduard Razvan Tomciuc
```
NEW:
```
Eduard Razvan Tomciuc (@Eduard16180)
```
Evidence: The handle is @Eduard16180 (the link), not the name.


## 12 — nested radicals
OLD:
```
alt="Όριο ... εκτός ορίων"
```
NEW:
```
alt="Πορτοκαλί εικονίδιο με τη λέξη lim και το σύμβολο του απείρου"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
Nα βρεθεί το όριο
```
NEW:
```
Να βρεθεί το όριο
```
Evidence: Latin N in «Να».

OLD:
```
\[\lim_{n\to \infty}\sqrt{5+1\smash[b]{\sqrt{6+2\smash[b]{\sqrt{7+3\smash[b]{\sqrt{\ldots \smash[b]{\sqrt{(n+3)+(n-1)\smash[b]{\sqrt{n+4+n^n}}}}}}}}}}}\]
```
NEW:
```
\[\lim_{n\to\infty}\sqrt{5+1\sqrt{6+2\sqrt{7+3\sqrt{\cdots}}}}\] όπου οι ρίζες τελειώνουν με \[\cdots\sqrt{(n+3)+(n-1)\sqrt{n+4+n^n}}.\]
```
Evidence: Layout: the one-line formula was wider than a 390 px screen; split in two without change of content.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ξεκινάμε από την ταυτότητα $(k+2)^2=(k+4)+k(k+3)$. Αν στη θέση της τελευταίας ρίζας υπήρχε το $n+2$, όλες οι ρίζες θα έβγαιναν ακριβώς και η πρώτη θα ήταν $1+2=3$.</p>
<p style="text-align: justify;">Έστω $v_n=\sqrt{n+4+n^n}$ και $v_k=\sqrt{k+4+k\,v_{k+1}}$ για $k=n-1,\ldots,1$. Θέτουμε $r_k=\dfrac{v_k}{k+2}$. Για $n\ge 3$ είναι $n^n\ge n^2+3n$, άρα $r_n\ge 1$. Από την ταυτότητα, $$r_k^2=\frac{(k+4)+k(k+3)\,r_{k+1}}{(k+4)+k(k+3)},$$ οπότε, αν $r_{k+1}\ge 1$, ισχύει $1\le r_k^2\le r_{k+1}$.</p>
<p style="text-align: justify;">Επαναλαμβάνοντας, $$1\le r_1\le r_n^{1/2^{n-1}}\le \left(n^n\right)^{1/2^{n-1}}.$$ Ο λογάριθμος του δεξιού μέλους είναι $\dfrac{n\ln n}{2^{n-1}}\to 0$. Άρα $r_1\to 1$ και το όριο είναι $3$.</p>
</details>
</article>
```
Evidence: python (un7A_calc.py), 30 digits: n = 5: 3.0870044691174, n = 10: 3.00587297776497, n = 20: 3.00000711890757, n = 40: 3.00000000000772.


## 14 — tangent formulas and Pascal
OLD:
```
alt="Η Σύνδεση της Τριγωνομετρίας με το Τρίγωνο του Πασκάλ"
```
NEW:
```
alt="Κάρτα με το τρίγωνο του Πασκάλ και τους τύπους για tan A, tan 2A, tan 3A και tan 4A"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
η γραμμή που αρχίζει με $1, 4, 6, 4, 1$
```
NEW:
```
η γραμμή $1, 4, 6, 4, 1$
```
Evidence: The numbers are the whole row.

OLD:
```
<div style="text-align: justify;"><b>Τύποι Εφαπτομένης Γωνιών</b></div>
```
NEW:
```
<div style="text-align: justify;">Στην κάρτα υπάρχουν δύο τυπογραφικά λάθη: στον αριθμητή της $\tan 3A$ το σωστό είναι $t^3$ και όχι $t^2$, και στον αριθμητή της $\tan 4A$ το σωστό είναι $4t^3$ και όχι $4t^2$. Οι σωστοί τύποι είναι οι παρακάτω.</div><div style="text-align: justify;"><b>Τύποι για την εφαπτομένη πολλαπλάσιων γωνιών</b></div>
```
Evidence: The picture prints (3t − t²)/(1 − 3t²) and (4t − 4t²)/(1 − 6t² + t⁴). sympy (un7A_calc.py), Im/Re of (1+it)^n: n = 3: (3t − t³)/(1 − 3t²); n = 4: (4t − 4t³)/(t⁴ − 6t² + 1). The text formulas are right.

OLD:
```
, με κάποιες προσαρμογές σημείων λόγω της φύσης των τριγωνομετρικών συναρτήσεων.
```
NEW:
```
, με πρόσημα που εναλλάσσονται.
```
Evidence: «Προσαρμογές σημείων λόγω της φύσης…» says nothing; the signs alternate.

OLD:
```
Αυτή η σύνδεση αναδεικνύει την εκπληκτική σχέση μεταξύ της τριγωνομετρίας και του τριγώνου του Πασκάλ, δείχνοντας πώς διαφορετικοί τομείς των μαθηματικών μπορούν να συνδεθούν με τόσο όμορφο τρόπο. 🌟&nbsp;
```
NEW:
```
Η εξήγηση δίνεται με τους μιγαδικούς αριθμούς. Για $t=\tan A$, από τον τύπο του de Moivre, είναι $$(1+it)^n=\frac{\cos nA+i\sin nA}{\cos^n A}.$$ Άρα η $\tan nA$ είναι το πηλίκο του φανταστικού μέρους του $(1+it)^n$ προς το πραγματικό. Στο ανάπτυγμα οι συντελεστές της γραμμής $n$ πηγαίνουν εναλλάξ στον παρονομαστή και στον αριθμητή, και οι δυνάμεις του $i$ δίνουν τα πρόσημα.
```
Evidence: Empty closing sentence with emoji replaced by the reason. sympy: Im/Re of (1+it)^n gives the three formulas for n = 2, 3, 4.


## 16 — Putnam 1939 deltoid
OLD:
```
alt="Κυλιόμενος κύκλος"
```
NEW:
```
alt="Κύκλος που κυλά μέσα σε τριπλάσιο κύκλο και η γαλάζια περιοχή με τρεις αιχμές που διαγράφει ένα σημείο του"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
κυλάει εσωτερικά της περιφέρειας ενός κύκλου ακτίνας $3r$.
```
NEW:
```
κυλάει χωρίς ολίσθηση στο εσωτερικό ενός κύκλου ακτίνας $3r$.
```
Evidence: Wording.

OLD:
```
Βρείτε τo εμβαδόν που περιέχεται στην κλειστή καμπύλη που δημιουργείται από ένα σημείο στην περιφέρεια 
```
NEW:
```
Βρείτε το εμβαδόν της περιοχής που περικλείει η κλειστή καμπύλη την οποία διαγράφει ένα σημείο της περιφέρειας 
```
Evidence: Latin o in «τo»; wording.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Με κέντρο του μεγάλου κύκλου την αρχή των αξόνων, το κέντρο του μικρού κύκλου απέχει $2r$ από αυτήν. Όταν έχει στραφεί κατά $\theta$, το σημείο βρίσκεται στη θέση $$\begin{aligned}x&amp;=r(2\cos\theta+\cos2\theta),\\ y&amp;=r(2\sin\theta-\sin2\theta).\end{aligned}$$</p>
<p style="text-align: justify;">Μετά τις πράξεις προκύπτει $xy^{\prime}-yx^{\prime}=2r^2(1-\cos3\theta)$. Άρα $$\begin{aligned}E&amp;=\frac12\int_0^{2\pi}(xy^{\prime}-yx^{\prime})\,d\theta\\ &amp;=r^2\int_0^{2\pi}(1-\cos3\theta)\,d\theta=2\pi r^2.\end{aligned}$$</p>
<p style="text-align: justify;">Η καμπύλη λέγεται <b>δελτοειδής</b> και το εμβαδόν της είναι διπλάσιο από το εμβαδόν του κύκλου που κυλά.</p>
</details>
</article>
```
Evidence: Source: 2nd Putnam 1939, A6 (1), https://prase.cz/kalva/putnam/putn39.html : «A circle radius r rolls around the inside of a circle radius 3r … Find the area inside this figure.» python (un7A_calc.py): numeric integral / π = 2.0 for r = 1.


## 17 — red spots
OLD:
```
alt="Κύκλος που κυλά"
```
NEW:
```
alt="Μικρός κύκλος που κυλά πάνω σε μεγαλύτερο, με μία κόκκινη κουκκίδα στον καθένα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
κυλά κατά μήκος του σταθερού εξωτερικού κύκλου περιφέρειας $2^{ \frac{1}{2}}$.
```
NEW:
```
κυλά χωρίς ολίσθηση γύρω από έναν σταθερό κύκλο περιφέρειας $\sqrt2$, εξωτερικά από αυτόν.
```
Evidence: In the picture the small circle rolls outside the big fixed one; «σταθερού εξωτερικού κύκλου» said the opposite. 2^{1/2} = √2.

OLD:
```
Το σημείο επαφής τους σημειώνεται με μια κουκκίδα κόκκινου χρώματος.
```
NEW:
```
Στην αρχή το σημείο επαφής τους σημειώνεται με φρέσκια κόκκινη μπογιά, που αφήνει μία κουκκίδα σε κάθε κύκλο.
```
Evidence: Makes the rule explicit (two spots in the picture).

OLD:
```
Όταν ο κύκλος κυλά, ζωγραφίζονται νέες κηλίδες και στους δύο κύκλους. Πόσα κόκκινα σημεία θα ζωγραφιστούν στον σταθερό κύκλο μέχρι το τέλος της 100ης περιστροφής του κυλιόμενου κύκλου γύρω από τον σταθερό;
```
NEW:
```
Όταν ο κύκλος κυλά, κάθε κόκκινη κουκκίδα που φτάνει στο σημείο επαφής βάφει και το αντίστοιχο σημείο του άλλου κύκλου. Πόσες κόκκινες κουκκίδες θα έχει συνολικά ο σταθερός κύκλος, μαζί με την αρχική, όταν ο κυλιόμενος κύκλος ολοκληρώσει $100$ γύρους γύρω από αυτόν;
```
Evidence: Precision: how new spots arise, and that the first spot is counted.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Σε $100$ γύρους ο κύκλος κυλά συνολικά μήκος $100\sqrt2\approx141{,}42$.</p>
<p style="text-align: justify;">Η αρχική κουκκίδα του κυλιόμενου κύκλου έρχεται σε επαφή κάθε φορά που έχει κυλήσει μήκος $1$. Βάφει λοιπόν τα σημεία του σταθερού κύκλου σε αποστάσεις $1,2,\ldots,141$ από την αρχή. Μαζί με το αρχικό είναι $142$ σημεία. Είναι όλα διαφορετικά, γιατί ο $\sqrt2$ είναι άρρητος.</p>
<p style="text-align: justify;">Η αρχική κουκκίδα του σταθερού κύκλου βάφει νέα σημεία στον κυλιόμενο, στα μήκη $\sqrt2, 2\sqrt2,\ldots$ Ένα σημείο που βάφτηκε στο μήκος $k\sqrt2$ ξαναβρίσκει τον σταθερό κύκλο στα μήκη $k\sqrt2+j$, με $j=1,2,\ldots$ Εκεί όμως βρίσκεται το σημείο του σταθερού κύκλου που απέχει $j$ από την αρχή, και αυτό έχει ήδη βαφτεί. Άρα δεν προστίθεται τίποτα και οι κουκκίδες είναι $142$.</p>
</details>
</article>
```
Evidence: python (un7A_calc.py): simulation of all contacts at lengths a + b√2 ≤ 100√2: fixed circle 142 spots (labels 0 … 141), rolling circle 101. No source for the riddle found (one WebSearch).


## 18 — Carlyle circle
OLD:
```
alt="Κύκλος Carlyle"
```
NEW:
```
alt="Κύκλος με διάμετρο το τμήμα από το A(0, 1) στο B(s, p), που τέμνει τον άξονα x στα σημεία H1 και H2"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
τον άξονα $χ΄χ$.
```
NEW:
```
τον άξονα $x'x$, όταν αυτά υπάρχουν.
```
Evidence: Greek χ inside math; for a negative discriminant there is no intersection.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Πράγματι, ο κύκλος με διάμετρο το $AB$ έχει εξίσωση $x(x-s)+(y-1)(y-p)=0$. Για $y=0$ γίνεται $x^2-sx+p=0$.</p>
<p style="text-align: justify;">Παράδειγμα: για την εξίσωση $x^2-5x+6=0$ είναι $A(0,1)$ και $B(5,6)$. Ο κύκλος με διάμετρο το $AB$ τέμνει τον άξονα $x'x$ στα σημεία $(2,0)$ και $(3,0)$, που δίνουν τις ρίζες $2$ και $3$.</p>
</article>
```
Evidence: Property and equation: https://en.wikipedia.org/wiki/Carlyle_circle («x(x − s) + (y − 1)(y − p) = 0»). Example computed in un7A_calc2.py: centre (5/2, 7/2), radius² 25/2, points (2,0), (3,0) on the circle.


## 19 — circle of Apollonius
OLD:
```
alt="Ο Κύκλος του Απολλώνιου"
```
NEW:
```
alt="Κινούμενη εικόνα: δύο σταθερά σημεία και ένας κύκλος που μεγαλώνει γύρω από το ένα και ύστερα μικραίνει γύρω από το άλλο"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
που βρίσκονται <b>σε μια σταθερή αναλογία απόστασης</b> από δύο δεδομένα σημεία.
```
NEW:
```
των οποίων οι αποστάσεις από δύο δεδομένα σημεία έχουν <b>σταθερό λόγο</b>, διαφορετικό από το 1.
```
Evidence: Wording; for ratio 1 the locus is a line, as the post says below.

OLD:
```
τα δύο σημεία Aκαι B παραμένει <b>σταθερό</b>:</div>
```
NEW:
```
τα δύο σημεία A και B παραμένει <b>σταθερό</b>:</div>
```
Evidence: Missing space.

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac><mrow><mi>P</mi><mi>A</mi></mrow><mrow><mi>P</mi><mi>B</mi></mrow></mfrac><mo>=</mo><mi>k</mi><mo separator="true">,</mo></mrow></semantics></math></span></span></span>
```
NEW:
```
\[\frac{PA}{PB}=k,\]
```
Evidence: MathML copy replaced by LaTeX (same formula).

OLD:
```
είναι μια θετική σταθερά.<p></p>
```
NEW:
```
είναι μια θετική σταθερά. Στην κινούμενη εικόνα το k μεταβάλλεται: όταν είναι μικρότερο από 1 ο κύκλος περιβάλλει το A, και όταν είναι μεγαλύτερο από 1 περιβάλλει το B.<p></p>
```
Evidence: All 66 frames of the GIF checked: the circle grows around the left point, becomes almost a straight line in the middle, then shrinks around the right point.

OLD:
```
κάθετη μεσοκάθετο
```
NEW:
```
μεσοκάθετο
```
Evidence: Pleonasm.

OLD:
```
<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>A</mi><mi>B</mi></mrow><annotation encoding="application/x-tex">AB</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">A</span><span class="mord mathnormal">B</span></span></span></span>
```
NEW:
```
\(AB\)
```
Evidence: KaTeX copy: without its CSS «AB» is shown twice.


## 20 — circle area with triangles
OLD:
```
alt="Πώς το Άθροισμα των Εμβαδών των Τριγώνων Δίνει το Εμβαδόν του Κύκλου;"
```
NEW:
```
alt="Κίτρινο τρίγωνο χωρισμένο σε πολλά λεπτά τρίγωνα με κοινή κορυφή, με ύψος h = r και βάση b = 2πr"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
να τον προκύψουμε διαισθητικά!
```
NEW:
```
να τον βρούμε διαισθητικά.
```
Evidence: Grammar: προκύπτω takes no object.

OLD:
```
Αν πάρουμε έναν πολύ μεγάλο αριθμό από τέτοιες φέτες, μπορούμε να τις αναδιατάξουμε έτσι ώστε να σχηματίζουν ένα σχήμα που μοιάζει με τρίγωνο.
```
NEW:
```
Αν οι φέτες είναι πάρα πολλές, ξεδιπλώνουμε την περιφέρεια σε ευθεία και οι βάσεις τους μπαίνουν η μία δίπλα στην άλλη. Ένα τρίγωνο δεν αλλάζει εμβαδόν όταν η κορυφή του μετακινείται παράλληλα προς τη βάση. Έτσι μπορούμε να φέρουμε όλες τις κορυφές στο ίδιο σημείο, και προκύπτει ένα μεγάλο τρίγωνο.
```
Evidence: A mere rearrangement of the slices does not give the triangle of the picture; the apexes are moved parallel to the base (equal base and height, equal area).

OLD:
```
δηλαδή 2πr</li>
```
NEW:
```
δηλαδή $2\pi r$.</li>
```
Evidence: Plain-text formula and missing full stop.

OLD:
```
$A=\dfrac{1}{2}&nbsp;×(βάση)×(ύψος)$
```
NEW:
```
$A=\dfrac{1}{2}\cdot(\text{βάση})\cdot(\text{ύψος})$
```
Evidence: Greek words inside math without \text.

OLD:
```
$A=12×(2πr)×r=πr^2$
```
NEW:
```
$A=\dfrac{1}{2}\cdot(2\pi r)\cdot r=\pi r^2$
```
Evidence: Broken fraction: 12·(2πr)·r is 24πr², not πr²; it must be 1/2.


## 21 — is the area exact?
OLD:
```
alt="Μπορούμε να βρούμε ακριβώς το εμβαδόν ενός κύκλου;"
```
NEW:
```
alt="Μπλε κάρτα με τον τύπο E = π·R² και την ερώτηση αν το εμβαδόν του κύκλου είναι συγκεκριμένος αριθμός"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το εμβαδόν ενός κύκλου ακτίνας $R$ είναι $E=\pi R^2$. Ο αριθμός $\pi$ είναι άρρητος. Είναι λοιπόν το εμβαδόν του κύκλου ένας συγκεκριμένος αριθμός ή είναι «περίπου τόσο»;</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Είναι ένας συγκεκριμένος αριθμός. Άρρητος δεν σημαίνει ασαφής· σημαίνει ότι ο αριθμός δεν γράφεται ως κλάσμα δύο ακεραίων και ότι τα δεκαδικά του ψηφία δεν τελειώνουν ούτε επαναλαμβάνονται περιοδικά. Ο $\pi$ έχει μία μόνο θέση πάνω στην ευθεία των πραγματικών αριθμών.</p>
<p style="text-align: justify;">Για $R=1$ το εμβαδόν είναι ακριβώς $\pi$. Η τιμή $3{,}14$ είναι προσέγγισή του. Το «περίπου» αφορά λοιπόν τη δεκαδική γραφή που χρησιμοποιούμε και όχι το ίδιο το εμβαδόν.</p>
<p style="text-align: justify;">Το εμβαδόν μπορεί να είναι και ρητός αριθμός: για $R=\dfrac{1}{\sqrt{\pi}}$ είναι $E=\pi\cdot\dfrac1\pi=1$. Όταν όμως η ακτίνα είναι ρητός αριθμός, το εμβαδόν είναι πάντα άρρητος.</p>
</details>
</article>
```
Evidence: The post was only the picture; its text is typed out. π·(1/√π)² = 1; for rational R ≠ 0, πR² rational would make π rational.


## 22 — cycloid and Mamikon
OLD:
```
alt="Εμβαδόν ενός Κυκλοειδούς με το Θεώρημα του Mamikon"
```
NEW:
```
alt="Το ορθογώνιο γύρω από ένα τόξο κυκλοειδούς, με τις εφαπτόμενες σε χρωματιστές λωρίδες που συγκεντρώνονται σε κύκλο στη μέση"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
όταν ένα σημείο στην περιφέρεια ενός κύκλου ακτίνας&nbsp;<span style="text-align: left;">r</span>&nbsp;κυλάει χωρίς ολίσθηση κατά μήκος μιας ευθείας.
```
NEW:
```
από ένα σημείο της περιφέρειας ενός κύκλου ακτίνας \(r\), όταν ο κύκλος κυλάει χωρίς ολίσθηση κατά μήκος μιας ευθείας.
```
Evidence: The circle rolls, not the point.

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
```
NEW:
```
<div style="text-align: justify;">
```
Evidence: Text inside div.separator is broken into columns by the theme.

OLD:
```
Σκεφτόμαστε το ορθογώνιο που περιβάλλει το κυκλοειδές.
```
NEW:
```
Σκεφτόμαστε το ορθογώνιο που περιβάλλει ένα τόξο του κυκλοειδούς.
```
Evidence: One arch.

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>2</mn><mi>r</mi><mo>×</mo><mn>2</mn><mi>π</mi><mi>r</mi><mo>=</mo><mn>4</mn><mi>π</mi><msup><mi>r</mi><mn>2</mn></msup><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span>
```
NEW:
```
\[2r\times 2\pi r=4\pi r^2.\]
```
Evidence: MathML copy replaced by LaTeX (same formula; computed: area under the arch / π = 3.0, area above it in the rectangle / π = 1.0 for r = 1).

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>A</mi><mrow><mtext>κύκλου</mtext></mrow></msub><mo>=</mo><mi>π</mi><msup><mi>r</mi><mn>2</mn></msup><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span>
```
NEW:
```
\[A_{\text{κύκλου}}=\pi r^2.\]
```
Evidence: MathML copy replaced by LaTeX (same formula; computed: area under the arch / π = 3.0, area above it in the rectangle / π = 1.0 for r = 1).

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>A</mi><mrow><mtext>κυκλοειδούς</mtext></mrow></msub><mo>=</mo><mn>4</mn><mi>π</mi><msup><mi>r</mi><mn>2</mn></msup><mo>−</mo><mi>π</mi><msup><mi>r</mi><mn>2</mn></msup><mo>=</mo><mn>3</mn><mi>π</mi><msup><mi>r</mi><mn>2</mn></msup><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span>
```
NEW:
```
\[\begin{aligned}A_{\text{κυκλοειδούς}}&amp;=4\pi r^2-\pi r^2\\ &amp;=3\pi r^2.\end{aligned}\]
```
Evidence: MathML copy replaced by LaTeX (same formula; computed: area under the arch / π = 3.0, area above it in the rectangle / π = 1.0 for r = 1).

OLD:
```
Η μέθοδος του Mamikon μας επιτρέπει να αντικαταστήσουμε την περίπλοκη καμπύλη με την <strong data-end="798" data-start="774">εφαπτομενική συστάδα</strong> (tangent cluster), η οποία μπορεί να ομαδοποιηθεί και να σχηματίσει έναν κύκλο ακτίνας&nbsp;<span style="text-align: left;">r</span>. 
```
NEW:
```
Από κάθε σημείο του κυκλοειδούς φέρνουμε το τμήμα της εφαπτομένης ως την πάνω πλευρά του ορθογωνίου. Τα τμήματα αυτά σαρώνουν την περιοχή ανάμεσα στο κυκλοειδές και στην πλευρά αυτή. Αν τα μεταφέρουμε παράλληλα ώστε να ξεκινούν από κοινό σημείο, σχηματίζουν μια <strong>δέσμη εφαπτομένων</strong> (tangent cluster). Κατά το θεώρημα του Mamikon η δέσμη έχει το ίδιο εμβαδόν με την περιοχή που σαρώθηκε. Εδώ η δέσμη είναι κύκλος ακτίνας \(r\). 
```
Evidence: The old text («αντικαταστήσουμε την καμπύλη με τη συστάδα… μπορεί να ομαδοποιηθεί») did not state the theorem. https://en.wikipedia.org/wiki/Visual_calculus : «The area of a tangent sweep is equal to the area of its tangent cluster»; «considering the area between it and an enclosing rectangle. These tangents can all be clustered to form a circle … radius r and area πr²».

OLD:
```
Το Εντυπωσιακό Αποτέλεσμα
```
NEW:
```
Το αποτέλεσμα
```
Evidence: Hype word.

OLD:
```
Αυτή η κομψότητα οφείλεται στο ότι οι εφαπτόμενες στο κυκλοειδές, όταν συσταδοποιηθούν, σχηματίζουν ακριβώς τον κύκλο δημιουργίας, προσφέροντας μια ισχυρή γεωμετρική οπτικοποίηση.
```
NEW:
```
Η δέσμη είναι κύκλος για τον εξής λόγο: η εφαπτόμενη του κυκλοειδούς σε ένα σημείο περνά πάντα από το ψηλότερο σημείο του κύκλου που κυλά. Κάθε εφαπτόμενο τμήμα είναι λοιπόν χορδή αυτού του κύκλου, και όλες οι χορδές έχουν το ένα άκρο τους στο ψηλότερο σημείο.
```
Evidence: Garbled sentence replaced by the reason. un7A_calc2.py (sympy): the line through (t − sin t, 1 − cos t) and (t, 2) is parallel to the tangent (1 − cos t, sin t).


## 24 — area equals length
OLD:
```
alt="Ιδιότητα Καμπύλης: Εμβαδόν = Μήκος"
```
NEW:
```
alt="Καμπύλη y = f(x) που περνά από το (0, 1), με χρωματισμένη την περιοχή κάτω από αυτήν από το a ως το b"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
όλες τις συναρτήσεις\( f(x) \).
```
NEW:
```
όλες τις συναρτήσεις \( f(x) \).
```
Evidence: Missing space.

OLD:
```
Τι γίνεται αν \( f(0) = c \) και η \( f(x) \) είναι συνεχής για κάθε \( x \);
```
NEW:
```
Τι γίνεται αν \( f(0) = c \) και η \( f(x) \) είναι μόνο συνεχής και κατά τμήματα παραγωγίσιμη;
```
Evidence: A length by the usual formula needs a derivative except at isolated points.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><b>Πρώτο ερώτημα.</b> Για κάθε διάστημα πρέπει \[\int_a^b f(x)\,dx=\int_a^b\sqrt{1+f^{\prime}(x)^2}\,dx.\] Άρα \(f=\sqrt{1+(f^{\prime})^2}\), δηλαδή \(f\ge 1\) και \((f^{\prime})^2=f^2-1\).</p>
<p style="text-align: justify;">Μία λύση είναι η σταθερή \(f(x)=1\). Όπου \(f\gt 1\), η εξίσωση δίνει \(f(x)=\cosh(x-h)\), την αλυσοειδή καμπύλη. Η \(\cosh(x-h)\) φτάνει στην τιμή \(1\) με οριζόντια εφαπτομένη, οπότε τα δύο είδη λύσεων ενώνονται ομαλά.</p>
<p style="text-align: justify;">Επομένως όλες οι λύσεις με \(f(0)=1\) είναι οι \[f(x)=\begin{cases}\cosh(x-p), &amp; x\lt p\\ 1, &amp; p\le x\le q\\ \cosh(x-q), &amp; x\gt q\end{cases}\] με \(p\le 0\le q\), όπου επιτρέπεται και \(p=-\infty\) ή \(q=+\infty\). Για \(p=q=0\) προκύπτει η \(f(x)=\cosh x=\dfrac{e^x+e^{-x}}{2}\).</p>
<p style="text-align: justify;"><b>Δεύτερο ερώτημα.</b> Για \(c\lt 1\) δεν υπάρχει λύση, αφού \(f\ge 1\). Για \(c\ge 1\) υπάρχουν άπειρες. Η καμπύλη αποτελείται από κομμάτια της \(y=1\) και κομμάτια της μορφής \(y=\cosh(x-h)\), που ενώνονται συνεχόμενα και μπορούν τώρα να σχηματίζουν γωνίες. Παράδειγμα με γωνία στο \(0\) είναι η \(f(x)=\cosh(|x|+k)\), όπου \(k\gt 0\) και \(\cosh k=c\).</p>
</details>
</article>
```
Evidence: python (un7A_calc.py, un7A_calc2.py): area − length = 0 on [−1, 2] for cosh x, for the glued solution with p = −0.4, q = 0.7 and for cosh(|x| + 0.5).

## TITLE 0: Αποστάσεις του περίκεντρου από τις πλευρές: Αποδείξτε ότι a/m + b/n + c/p = abc/(4mnp)
## TITLE 1: Κέντρο βάρους οκταγώνου με ακέραιες συντεταγμένες: Πώς το υπολογίζουμε;
## TITLE 2: Κέντρο βάρους ορθογωνίου τριγώνου και δύο κύκλοι που τέμνονται στην AB (Καναδάς 2013)
## TITLE 4: Ορθογώνιο τρίγωνο με εμβαδόν 2 στην παραβολή y = x²: Βρείτε την τεταγμένη του C
## TITLE 6: Τρεις εφαπτόμενοι κύκλοι μέσα σε κύκλο με d = a + b + c: Ορθογώνιο το τρίγωνο των κέντρων
## TITLE 7: Θεώρημα του ύψους στο ορθογώνιο τρίγωνο: Απόδειξη του h = √(pq) με όμοια τρίγωνα
## TITLE 8: Ορθογώνιο τρίγωνο με κάθετες a και 4a: Σε ποιον λόγο χωρίζει το ύψος την υποτείνουσα;
## TITLE 9: Εφαπτόμενα τμήματα PB, PC και λόγος BD/CD = 5: Πόσος είναι ο λόγος AB/AC;
## TITLE 10: Κάθετη στην BC και εφαπτόμενες του περίκυκλου: Δείξτε ότι τα P, D, E, M είναι ομοκυκλικά
## TITLE 11: Όριο του συν((B−C)/2)/συν((B+C)/2) σε τρίγωνο με διάμεσο AD, όταν AE/DE → 2
## TITLE 12: Όριο με φωλιασμένες ρίζες √(5 + 1√(6 + 2√(7 + 3√…))) που τελειώνουν σε nⁿ
## TITLE 14: Οι τύποι tan 2A, tan 3A, tan 4A και οι συντελεστές τους στο τρίγωνο του Πασκάλ
## TITLE 16: Κύκλος ακτίνας r κυλά μέσα σε κύκλο ακτίνας 3r: Το εμβαδόν της καμπύλης (Putnam 1939)
## TITLE 17: Κύκλος περιφέρειας 1 κυλά γύρω από κύκλο περιφέρειας √2: Πόσες κόκκινες κουκκίδες;
## TITLE 18: Κύκλος του Carlyle: Οι ρίζες της x² − sx + p = 0 πάνω στον άξονα των x
## TITLE 19: Κύκλος του Απολλώνιου: Τα σημεία P με σταθερό λόγο αποστάσεων PA/PB
## TITLE 20: Γιατί το εμβαδόν του κύκλου είναι πr²: Λεπτά τρίγωνα με συνολική βάση 2πr και ύψος r
## TITLE 21: Ο π είναι άρρητος: Είναι το εμβαδόν του κύκλου συγκεκριμένος αριθμός ή «περίπου τόσο»;
## TITLE 22: Εμβαδόν κάτω από ένα τόξο κυκλοειδούς με το θεώρημα του Mamikon
## TITLE 24: Καμπύλη με εμβαδόν ίσο με το μήκος της σε κάθε διάστημα: Βρείτε τις συναρτήσεις f

## UNVERIFIED
- 17: no source of the riddle found (one WebSearch with the data of the problem); the answer is by simulation and proof.

## NOTES
- 0: the relation in the post was false; the corrected one is proved. The picture is only decoration.
- 2: the year 2018 was wrong, the paper of 2013 was opened. The credit was a Google search link (unwrapped by the build script). The picture is only decoration.
- 14: the picture has two misprints (t² for t³ in tan 3A and tan 4A); this is now said in the text.
- 10: the page of mathematica.gr is behind a browser check; the link stays.

## LABELS
- 0: Γεωμετρία | Τρίγωνα | Τριγωνομετρία
- 1: Γεωμετρία | Αναλυτική Γεωμετρία
- 2: Γεωμετρία | Μαθηματικές Ολυμπιάδες | Τρίγωνα
- 4: Αναλυτική Γεωμετρία | Κωνικές τομές | Τρίγωνα
- 6: Γεωμετρία | Κύκλος | Τρίγωνα
- 7: Γεωμετρία | Θεωρήματα | Τρίγωνα
- 8: Γεωμετρία | Τρίγωνα
- 9: Γεωμετρία | Κύκλος | Τρίγωνα
- 10: Γεωμετρία | Κύκλος | Τρίγωνα
- 11: Ανάλυση | Τρίγωνα | Τριγωνομετρία
- 12: Ανάλυση | Ακολουθίες
- 14: Τριγωνομετρία | Blaise Pascal
- 16: Γνωστές καμπύλες | εμβαδόν | Μαθηματικοί διαγωνισμοί
- 17: Γρίφοι | Κύκλος | Άρρητοι αριθμοί
- 18: Αναλυτική Γεωμετρία | Κύκλος | Εξισώσεις
- 19: Γεωμετρία | Κύκλος
- 20: Γεωμετρία | Κύκλος | εμβαδόν
- 21: Κύκλος | εμβαδόν | Άρρητοι αριθμοί
- 22: Γνωστές καμπύλες | εμβαδόν | Θεωρήματα
- 24: Ανάλυση | Συναρτήσεις | Διαφορικές εξισώσεις

## DESC
- 0: Σε οξυγώνιο τρίγωνο με πλευρές a, b, c οι αποστάσεις του περίκεντρου από τις πλευρές είναι m, n, p. Μια ισότητα προς απόδειξη, με λύση.
- 1: Οκτάγωνο με ακέραιες συντεταγμένες κορυφών. Ζητείται η τετμημένη του κέντρου βάρους του ως ανάγωγο κλάσμα, με αναλυτική λύση.
- 2: Ορθογώνιο τρίγωνο ABC με κέντρο βάρους G και δύο περιγεγραμμένοι κύκλοι που τέμνονται πάνω στην AB. Ολυμπιάδα Καναδά 2013, με απόδειξη.
- 4: Τρία σημεία της παραβολής y = x² σχηματίζουν ορθογώνιο τρίγωνο με οριζόντια υποτείνουσα και εμβαδόν 2. Ζητείται η τεταγμένη του C.
- 6: Τρεις κύκλοι εφάπτονται μεταξύ τους και στο εσωτερικό ενός μεγαλύτερου. Αν d = a + b + c, το τρίγωνο των κέντρων είναι ορθογώνιο. Με απόδειξη.
- 7: Το ύψος προς την υποτείνουσα ορθογωνίου τριγώνου είναι ο γεωμετρικός μέσος των δύο τμημάτων της. Απόδειξη με όμοια τρίγωνα.
- 8: Σε ορθογώνιο τρίγωνο με κάθετες πλευρές a και 4a φέρνουμε το ύψος στην υποτείνουσα. Ζητείται ο λόγος των δύο τμημάτων της, με λύση.
- 9: Τρίγωνο ABC εγγεγραμμένο σε κύκλο και εφαπτόμενα τμήματα PB, PC. Από τον λόγο BD/CD = 5 ζητείται ο λόγος AB/AC, με λύση.
- 10: Γεωμετρικό πρόβλημα με τον περίκυκλο ενός οξυγώνιου τριγώνου, δύο εφαπτόμενες και τέσσερα σημεία που είναι ομοκυκλικά. Με απόδειξη.
- 11: Η διάμεσος AD τέμνει τη χορδή των σημείων επαφής του εγγεγραμμένου κύκλου στο E. Ζητείται ένα όριο όταν ο λόγος AE/DE τείνει στο 2.
- 12: Ένα όριο με n φωλιασμένες τετραγωνικές ρίζες, όπου η τελευταία περιέχει το n στη δύναμη n. Με απόδειξη.
- 14: Οι τύποι για tan 2A, tan 3A και tan 4A έχουν τους συντελεστές των γραμμών του τριγώνου του Πασκάλ. Η εξήγηση με τον τύπο του de Moivre.
- 16: Σημείο ενός κύκλου ακτίνας r που κυλά μέσα σε κύκλο ακτίνας 3r διαγράφει καμπύλη με τρεις αιχμές. Ζητείται το εμβαδόν της, με λύση.
- 17: Ένας κύκλος με κόκκινη κουκκίδα κυλά γύρω από έναν σταθερό και τον βάφει. Πόσες κουκκίδες υπάρχουν ύστερα από 100 γύρους; Με λύση.
- 18: Ο κύκλος του Carlyle μιας εξίσωσης δευτέρου βαθμού τέμνει τον άξονα x στις ρίζες της. Ορισμός, εξήγηση και παράδειγμα.
- 19: Τα σημεία του επιπέδου με σταθερό λόγο αποστάσεων από δύο σημεία A και B σχηματίζουν κύκλο. Κινούμενη εικόνα και λίγα λόγια για τον Απολλώνιο.
- 20: Ο κύκλος χωρίζεται σε πολλά λεπτά τρίγωνα που σχηματίζουν ένα τρίγωνο με βάση 2πr και ύψος r. Από εκεί προκύπτει ο τύπος πr².
- 21: Ο αριθμός π είναι άρρητος. Σημαίνει αυτό ότι το εμβαδόν ενός κύκλου δεν είναι ακριβές; Μια ερώτηση με σύντομη απάντηση.
- 22: Οι εφαπτόμενες ενός κυκλοειδούς, μεταφερμένες σε κοινό σημείο, σχηματίζουν κύκλο. Έτσι βρίσκεται το εμβαδόν κάτω από ένα τόξο του.
- 24: Μια καμπύλη έχει σε κάθε διάστημα εμβαδόν ίσο με το μήκος της. Ζητούνται όλες οι συναρτήσεις με αυτή την ιδιότητα, με λύση.
