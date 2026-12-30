# un7 group C: posts 50–74

## DUP un7#50 6148148552878339350 live 2646279060264551157
KEEP 2646279060264551157, DELETE un7#50 6148148552878339350. Same problem (AIME 2022, hexagon ABO₁CDO₂) and the same picture; the live post also says that the hexagon is convex and has labels. The answer goes into the kept post (un7_live_C.md).

## DUP un7#53 1001543977701750061 live 6322695534797821855
KEEP 6322695534797821855, DELETE un7#53 1001543977701750061. Same problem (A(−1,1), B(1,1), C(1,0), x² − x − α = 0); the live post names the source (Columbus State 2021) and links to a solution (Drive file answers 200). α = 1 in both. No edit needed.

## DUP un7#54 6912663112168774010 live 5131836536565318197
KEEP 5131836536565318197, DELETE un7#54 6912663112168774010. Same problem (equilateral triangle 36 cm², EFD isosceles); the live picture has the letters, in the picture of #54 most of them are missing. Answer in un7_live_C.md.

## DUP un7#60 3120730069904990461 live 4240266152940266628
KEEP 4240266152940266628, DELETE un7#60 3120730069904990461. Same problem (sides 15 and 8, five triangles of equal area); live post since 2012 with labels. Answer in un7_live_C.md.

## DUP un7#61 3424452548011627313 live 7963080407952255779
KEEP 7963080407952255779, DELETE un7#61 3424452548011627313. Same figure and question with other letters (two equal rectangles in a unit square); the live post contains a full solution (2 − √3, checked).

## DUP un7#62 681073989136767757 live 903051322030760848
KEEP 903051322030760848, DELETE un7#62 681073989136767757. Same problem (square rolling around a 3a × a rectangle); the only picture of #62 is dead (matematika.besaba.com has no DNS answer), the live post has a working one. Answer in un7_live_C.md.

## DUP un7#72 2686554357885334198 live 7511268794296200775
KEEP 7511268794296200775, DELETE un7#72 2686554357885334198. Same problem and figure (areas 4, 8, 7, 5, A, B); the live post names the exam (AYT 2019). Answer in un7_live_C.md.

## DUP un7#74 4329769127382043658 live 4624446932142044730
KEEP 4624446932142044730, DELETE un7#74 4329769127382043658. Same problem (sheets 10, 20, 30, 40 cm, 70 cm² uncovered). Answer in un7_live_C.md.

All kept posts outside the batch answer 200 (curl) and none is marked DELETE in the un1–un6 reports. No duplicate was found for 51, 52, 55–59, 63–71, 73 (formula, wording and title searches in all5.json and un_index.txt).

## 51 — red and blue + yellow in the star
OLD:
```
alt="Τρίχρωμο αστέρι"
```
NEW:
```
alt="Πεντάκτινο αστέρι κομμένο με δύο οριζόντιες γραμμές: μπλε επάνω, κόκκινο στη μέση, κίτρινο κάτω"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
Αν $Ε_{κοκ}$ το εμβαδόν της κόκκινης επιφάνεια, $Ε_{κιτρ}$ το εμβαδόν της κίτρινης επιφάνεια, και $Ε_μ$ το εμβαδόν της μπλε επιφάνεια,τότε:</div>i) $Ε_{κοκ}=Ε_{κιτρ} + Ε_μ$<br />
```
NEW:
```
Το αστέρι του σχήματος είναι κανονικό και οι δύο γραμμές που το χωρίζουν είναι παράλληλες. Αν $E_1$ είναι το εμβαδόν της κόκκινης επιφάνειας, $E_2$ της κίτρινης και $E_3$ της μπλε, τι ισχύει;</div>i) $E_1=E_2+E_3$<br />
```
Evidence: Typos (επιφάνεια → επιφάνειας) and Greek words inside math.

OLD:
```
ii) $Ε_{κοκ}&lt;Ε_{κιτρ} + Ε_μ$<br />
```
NEW:
```
ii) $E_1\lt E_2+E_3$<br />
```
Evidence: Same notation.

OLD:
```
iii) $Ε_{κοκ}&gt;Ε_{κιτρ} + Ε_μ$
```
NEW:
```
iii) $E_1\gt E_2+E_3$
```
Evidence: Same notation.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Σωστό είναι το i).</p>
<p style="text-align: justify;">Το αστέρι αποτελείται από ένα κεντρικό κανονικό πεντάγωνο και πέντε ίσες μύτες, με εμβαδόν $T$ η καθεμία. Η κάτω γραμμή είναι διαγώνιος του πενταγώνου και το κόβει σε ένα τραπέζιο (κόκκινο) με εμβαδόν $Q$ και ένα τρίγωνο (κίτρινο) με εμβαδόν $R$.</p>
<p style="text-align: justify;">Άρα $E_1=2T+Q$ και $E_2+E_3=(2T+R)+T$.</p>
<p style="text-align: justify;">Μια διαγώνιος χωρίζει το τραπέζιο σε δύο τρίγωνα. Το ένα έχει δύο πλευρές ίσες με την πλευρά του πενταγώνου και τρίτη τη διαγώνιο, δηλαδή είναι ίσο με το κίτρινο τρίγωνο. Το άλλο έχει βάση την πλευρά του πενταγώνου και δύο διαγωνίους για σκέλη, δηλαδή είναι ίσο με μια μύτη. Επομένως $Q=R+T$ και $E_1=E_2+E_3$.</p>
</details>
</article>
```
Evidence: python (un7C_calc.py), regular star with circumradius 1: red 0.5612849707244817, blue + yellow 0.5612849707244817.

## 52 — angles of the triangle in the pentagon
OLD:
```
alt="Πολύχρωμες γωνίες"
```
NEW:
```
alt="Κανονικό πεντάγωνο με δύο διαγωνίους, κύκλος που εφάπτεται σε αυτές και σε δύο πλευρές, και τρίγωνο με χρωματιστές γωνίες x₁, x₂, x₃"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
Να βρεθούν οι γωνίες του τριγώνου.</div>
```
NEW:
```
Το πεντάγωνο του σχήματος είναι κανονικό. Ο κύκλος εφάπτεται στις δύο επάνω πλευρές του και σε δύο διαγωνίους του. Οι κορυφές του χρωματιστού τριγώνου είναι τρία από τα τέσσερα σημεία επαφής. Να βρεθούν οι γωνίες $x_1$, $x_2$ και $x_3$ του τριγώνου.</div>
```
Evidence: The post had no data in words. Picture read: gap marks for equal sides, circle touching two sides and two diagonals. python: the four tangency distances from the centre are all 0.55901699, so the circle exists.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Κάθε διαγώνιος κανονικού πενταγώνου είναι παράλληλη σε μία πλευρά του. Άρα οι δύο πλευρές και οι δύο διαγώνιοι σχηματίζουν ρόμβο με γωνίες $108^\circ$ (επάνω και κάτω) και $72^\circ$ (αριστερά και δεξιά), και ο κύκλος είναι ο εγγεγραμμένος του.</p>
<p style="text-align: justify;">Τα σημεία επαφής των παράλληλων πλευρών του ρόμβου είναι αντιδιαμετρικά, άρα $x_2=90^\circ$.</p>
<p style="text-align: justify;">Δύο εφαπτόμενες με γωνία $\theta$ ορίζουν τόξο $180^\circ-\theta$ ανάμεσα στα σημεία επαφής. Απέναντι από την $x_1$ το τόξο είναι $180^\circ-108^\circ=72^\circ$ και απέναντι από την $x_3$ είναι $180^\circ-72^\circ=108^\circ$. Επομένως $x_1=36^\circ$ και $x_3=54^\circ$.</p>
</details>
</article>
```
Evidence: python (un7C_calc.py) with coordinates: x1, x2, x3 = 36.0, 90.0, 54.0.

## 55 — area from the medians
OLD:
```
alt="▪ Eμβαδόν τριγώνου (I)"
```
NEW:
```
alt="Τρίγωνο ABC με τις τρεις διαμέσους AD, BE, CF, το βαρύκεντρο G και το μέσο P του AG"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
<b><u><span style="color: #0b5394;">Πρόβλημα
```
NEW:
```
<div>
<b><u><span style="color: #0b5394;">Πρόβλημα
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
Να υπολογιστεί
```
NEW:
```
<div style="text-align: justify;">
Να υπολογιστεί
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
<b><u><span style="color: #990000;">Απόδειξη
```
NEW:
```
<div>
<b><u><span style="color: #990000;">Απόδειξη
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
Γνωρίζουμε ότι:
```
NEW:
```
<div>
Γνωρίζουμε ότι, αν $G$ είναι το βαρύκεντρο:
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: center;">
$AG =\frac{2}{3}AD$
```
NEW:
```
<div style="text-align: center;">
$AG =\dfrac{2}{3}AD$
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
οπότε</div>
```
NEW:
```
<div>
οπότε</div>
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: center;">
$(AGF) = \frac{1}{2}(ABG) = \frac{1}{6}(ABC)$.
```
NEW:
```
<div style="text-align: center;">
$(AGF) = \dfrac{1}{2}(ABG) = \dfrac{1}{6}(ABC)$.
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
Αν $P$ μέσο
```
NEW:
```
<div>
Αν $P$ μέσο
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: center;">
$PG=\frac{1}{3}m_a$,&nbsp;$FP=\frac{1}{3}m_b$,&nbsp;$FG=\frac{1}{3}m_c$
```
NEW:
```
<div style="text-align: center;">
$PG=\dfrac{1}{3}m_a$,&nbsp;$FP=\dfrac{1}{3}m_b$,&nbsp;$FG=\dfrac{1}{3}m_c$
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
</div>
<div class="separator" style="clear: both;">
οπότε
```
NEW:
```
<div>
οπότε
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: center;">
$(FPG) = \frac{1}{2}(AFG) = \frac{1}{12}(ABC)$.
```
NEW:
```
<div style="text-align: center;">
$(FPG) = \dfrac{1}{2}(AFG) = \dfrac{1}{12}(ABC)$.
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
Σύμφωνα με
```
NEW:
```
<div>
Το τρίγωνο $FPG$ έχει πλευρές $\dfrac{m_a}{3}$, $\dfrac{m_b}{3}$, $\dfrac{m_c}{3}$. Σύμφωνα με
```
Evidence: Layout: text and formulas may not stand in div.separator (the theme splits it into columns).

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
$(ABC)=12(FPG) $</div>

```
NEW:
```
<div>$$\begin{aligned}&amp;(ABC)=12(FPG)\\ &amp;\ =\dfrac{12}{9}\sqrt{m(m-m_a)(m-m_b)(m-m_c)}\\ &amp;\ =\dfrac43\sqrt{m(m-m_a)(m-m_b)(m-m_c)},\end{aligned}$$</div>

```
Evidence: WRONG FORMULA: Heron's root lacks the factor m. python (un7C_calc.py), triangle 6-7-9: area 20.9761769634030; (4/3)√(m(m−m_a)(m−m_b)(m−m_c)) = 20.9761769634030; formula as printed 6.80538411735197.

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; $=12\cdot{\frac{1}{9}}\sqrt{(m-m_a)(m-m_b)(m-m_c)}$</div>

```
NEW:
```

```
Evidence: WRONG FORMULA: Heron's root lacks the factor m. python (un7C_calc.py), triangle 6-7-9: area 20.9761769634030; (4/3)√(m(m−m_a)(m−m_b)(m−m_c)) = 20.9761769634030; formula as printed 6.80538411735197. (Second line, moved into the display above.)

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; $=\frac{4}{3}\sqrt{(m-m_a)(m-m_b)(m-m_c)}$,&nbsp;</div>
<div class="separator" style="clear: both; text-align: left;">

```
NEW:
```
<div>

```
Evidence: WRONG FORMULA: Heron's root lacks the factor m. python (un7C_calc.py), triangle 6-7-9: area 20.9761769634030; (4/3)√(m(m−m_a)(m−m_b)(m−m_c)) = 20.9761769634030; formula as printed 6.80538411735197. (Third line, moved into the display above.)

## 56 — area of the triangle outside ABC
OLD:
```
alt="Εμβαδόν πλαϊνού τριγώνου"
```
NEW:
```
alt="Τρίγωνο ABC με S στην AB και ST κάθετη στη BC· το κίτρινο τρίγωνο ADS έχει την κορυφή D στην προέκταση της TS"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
<a href="http://www.mathematica.gr
```
NEW:
```
<div style="text-align: justify;">Στο τρίγωνο $ABC$ το σημείο $S$ βρίσκεται στην πλευρά $AB$, το $T$ στην πλευρά $BC$ και $ST\perp BC$. Το σημείο $D$ βρίσκεται στην προέκταση της $TS$ προς το μέρος του $S$. Αν $DS=3$, $AS=2\sqrt5$, $\tan A=\dfrac74$ και $\tan C=\dfrac32$, να βρεθεί το εμβαδόν $(ADS)$.</div>
<div>
<a href="http://www.mathematica.gr
```
Evidence: The statement was only in the picture; typed out from the original PNG.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Από $B=180^\circ-(A+C)$ έχουμε $$\begin{aligned}\tan B&amp;=-\frac{\tan A+\tan C}{1-\tan A\tan C}\\ &amp;=-\frac{\frac{13}{4}}{1-\frac{21}{8}}=2.\end{aligned}$$ Άρα $\cos B=\dfrac{1}{\sqrt5}$.</p>
<p style="text-align: justify;">Οι γωνίες $ASD$ και $BST$ είναι κατακορυφήν και το τρίγωνο $BST$ είναι ορθογώνιο στο $T$. Άρα $\angle ASD=90^\circ-B$ και $\sin\angle ASD=\cos B$. Επομένως $$(ADS)=\frac12\cdot 3\cdot 2\sqrt5\cdot\frac{1}{\sqrt5}=3.$$</p>
</details>
</article>
```
Evidence: sympy (un7C_calc.py): tanB = 2, area = 3.

## 57 — blue and purple strips
OLD:
```
alt="Τμήματα βράχου"
```
NEW:
```
alt="Πολύγωνο σε σχήμα βράχου με δεκαπέντε οριζόντιες λωρίδες, μπλε και μοβ εναλλάξ, και μια λευκή τρύπα δεξιά"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
Είναι η μπλε περιοχή μεγαλύτερη, ίση ή μικρότερη από τη μοβ περιοχή;</div>
```
NEW:
```
Ο βράχος του σχήματος είναι κομμένος σε δεκαπέντε οριζόντιες λωρίδες ίσου ύψους, μπλε και μοβ εναλλάξ, και έχει μια τρύπα. Όλες οι κορυφές βρίσκονται πάνω στις γραμμές που χωρίζουν τις λωρίδες. Είναι η μπλε περιοχή μεγαλύτερη, ίση ή μικρότερη από τη μοβ περιοχή;</div>
```
Evidence: The equal height of the strips is needed for the answer. Picture (556 × 399, enlarged 3×): line distances 70–71 px everywhere, 15 strips.

OLD:
```
">@Mirangu</a>
```
NEW:
```
">@Mirangu1</a>
```
Evidence: The linked account is x.com/Mirangu1.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η μοβ περιοχή είναι λίγο μεγαλύτερη.</p>
<p style="text-align: justify;">Χωρίς την τρύπα οι δύο περιοχές θα ήταν ίσες. Έστω $w_0,w_1,\dots,w_{15}$ τα πλάτη του βράχου πάνω στις διαδοχικές γραμμές, με $w_0=w_{15}=0$, και μονάδα το ύψος μιας λωρίδας. Κάθε λωρίδα έχει εμβαδόν $\dfrac{w_k+w_{k+1}}{2}$ και στη διαφορά «μπλε μείον μοβ» όλα τα ενδιάμεσα πλάτη διαγράφονται. Μένει $\dfrac{w_0+w_{15}}{2}=0$.</p>
<p style="text-align: justify;">Η τρύπα έχει πάνω στις γραμμές πλάτη $0,5,7,4,1$. Από τις μοβ λωρίδες αφαιρεί $\dfrac{0+5}{2}+\dfrac{7+4}{2}=8$ και από τις μπλε $\dfrac{5+7}{2}+\dfrac{4+1}{2}=8{,}5$. Άρα η μοβ περιοχή είναι μεγαλύτερη κατά $\dfrac12$, δηλαδή κατά μισό τετράγωνο με πλευρά το ύψος μιας λωρίδας.</p>
</details>
</article>
```
Evidence: Vertices read from the enlarged picture (grid step 70.8 px both ways), python (un7C_calc2.py): blue 92, purple 185/2.

## 58 — pentagon in the square
OLD:
```
alt="Μικρότερη πλευρά"
```
NEW:
```
alt="Τετράγωνο χωρισμένο από το κέντρο του με τρία τμήματα σε δύο ίσα τραπέζια επάνω και ένα πεντάγωνο κάτω"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Κάθε σχήμα έχει εμβαδόν $\dfrac13$. Έστω $x$ οι δύο κατακόρυφες πλευρές του πενταγώνου. Η κατακόρυφος από το κέντρο το χωρίζει σε δύο ίσα τραπέζια με βάσεις $x$ και $\dfrac12$ και ύψος $\dfrac12$. Άρα $$2\cdot\frac12\left(x+\frac12\right)\cdot\frac12=\frac13,$$ οπότε $x=\dfrac16$.</p>
<p style="text-align: justify;">Οι άλλες πλευρές είναι μεγαλύτερες: η βάση έχει μήκος $1$ και οι δύο λοξές $\sqrt{\dfrac14+\dfrac19}=\dfrac{\sqrt{13}}{6}$. Η μικρότερη πλευρά έχει μήκος $\dfrac16$.</p>
</details>
</article>
```
Evidence: sympy (un7C_calc.py): x = 1/6; slanted side 0.600925212577332 = √13/6.

## 59 — volume of the vessel from its net
OLD:
```
alt="🔷 Από Ξεδίπλωμα σε Όγκο: Ποιο Στερεό Σχηματίζεται;"
```
NEW:
```
alt="Ανάπτυγμα: πορτοκαλί ισόπλευρο τρίγωνο και γύρω του έξι ίσα ισοσκελή τραπέζια ανά δύο, με διακεκομμένες τις κοινές μικρές βάσεις"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
Το σχήμα αποτελείται από <strong data-end="329" data-start="304">χρωματισμένες πλευρές</strong> που πρέπει να τοποθετηθούν σωστά κατά τη συναρμολόγηση.</p>
```
NEW:
```
Το διάγραμμα αποτελείται από ένα ισόπλευρο τρίγωνο (τον πυθμένα) και έξι ίσα ισοσκελή τραπέζια. Στις διακεκομμένες γραμμές το διάγραμμα διπλώνεται, και το δοχείο μένει ανοιχτό επάνω.</p>
```
Evidence: Only the triangle is coloured in the picture; the net has 1 triangle + 6 trapezoids and no top face.

OLD:
```
📏 Στο διάγραμμα
```
NEW:
```
Στο διάγραμμα
```
Evidence: Emoji removed.

OLD:
```
>δύο κύκλους με συνεχή γραμμή<
```
NEW:
```
>δύο λευκούς κύκλους ○ με συνεχή γραμμή<
```
Evidence: Clearer: there are white and black circles.

OLD:
```
ενώνει τις <strong data-end="599" data-start="557">δύο διακεκομμένες γραμμές με σύμβολο ●</strong>
```
NEW:
```
ενώνει <strong data-end="599" data-start="557">δύο ● με διακεκομμένη γραμμή</strong>
```
Evidence: In the picture the dashed segment joins two black circles.

OLD:
```
>κύκλο και το ● με συνεχή γραμμή<
```
NEW:
```
>λευκό κύκλο ○ και το ● με συνεχή γραμμή<
```
Evidence: Same.

OLD:
```
Το τελικό σχήμα είναι ένα κανονικό πολύεδρο, και ο όγκος του προκύπτει
```
NEW:
```
Ο όγκος του δοχείου προκύπτει
```
Evidence: FALSE CLAIM: the solid has trapezoidal faces (12, 6, 6, 6), so it is not a regular polyhedron.

OLD:
```
>κανονικής τριγωνικής πυραμίδας</strong> (τετραέδρου)
```
NEW:
```
>κανονικού τετραέδρου</strong>
```
Evidence: A pyramid with all faces equilateral is the regular tetrahedron.

OLD:
```
🧠 <strong data-end="983"
```
NEW:
```
<strong data-end="983"
```
Evidence: Emoji removed.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Τα τρία τραπέζια δίπλα στο τρίγωνο σηκώνονται και σχηματίζουν ένα κόλουρο τετράεδρο με κάτω βάση πλευράς $12$ και επάνω άνοιγμα πλευράς $6$. Τα άλλα τρία ανοίγουν πάλι προς τα επάνω και σχηματίζουν ένα ίσο κόλουρο τετράεδρο, αναποδογυρισμένο.</p>
<p style="text-align: justify;">Έστω $V$ ο όγκος του κανονικού τετραέδρου ακμής $6$ cm. Το τετράεδρο ακμής $12$ cm έχει όγκο $2^3V=8V$. Αν κόψουμε την κορυφή του, ένα τετράεδρο ακμής $6$ cm, μένει κόλουρο με όγκο $7V$. Τα δύο κόλουρα έχουν μαζί όγκο $14V$, άρα $\square=14$.</p>
</details>
</article>
```
Evidence: Side ratio in the picture 224 : 113 : 112 px = 12 : 6 : 6. Angles at a ○ of the triangle 60°+60°+60°, so the lower part is a regular tetrahedron of edge 12 cut at half height. python: 2·(12³ − 6³)/6³ = 14.

## 63 — two overlapping squares
OLD:
```
alt="Επικαλυπτόμενη επιφάνεια"
```
NEW:
```
alt="Δύο τετράγωνα ABCD και AEFG με κοινή κορυφή A· το γκρι κοινό τους μέρος είναι τετράπλευρο με κορυφές A, E, D"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $K$ η τομή των $EF$ και $CD$. Το κοινό μέρος είναι το τετράπλευρο $AEKD$, με ορθές γωνίες στα $E$ και $D$ και $\angle EAD=60^\circ$. Η $AK$ το χωρίζει σε δύο ίσα ορθογώνια τρίγωνα με γωνία $30^\circ$ στο $A$ και κάθετη πλευρά $12$.</p>
<p style="text-align: justify;">Άρα το εμβαδόν είναι $$2\cdot\frac12\cdot12\cdot12\tan30^\circ=48\sqrt3$$ και $m+n=48+3=51$.</p>
</details>
</article>
```
Evidence: sympy (un7C_calc.py): 144·tan(π/6) = 48√3; 48 + 3 = 51.

## 64 — the length WX
OLD:
```
alt="Μήκος $WX$"
```
NEW:
```
alt="Κίτρινο ισόπλευρο τρίγωνο MSA και μπλε ισόπλευρο τρίγωνο MWY με το W στην πλευρά SA"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πλευρά του $MSA$ είναι $3$. Από τον νόμο των συνημιτόνων στο $MSW$ έχουμε $MW^2=9+1-2\cdot3\cdot1\cdot\dfrac12=7$, δηλαδή $MW=\sqrt7$.</p>
<p style="text-align: justify;">Είναι $\angle SMW=120^\circ-\angle SWM=\angle AWX$, γιατί $\angle MWX=60^\circ$. Αφού και οι γωνίες $S$ και $A$ είναι $60^\circ$, τα τρίγωνα $MSW$ και $WAX$ είναι όμοια. Άρα $$\frac{WX}{MW}=\frac{WA}{MS}=\frac23,$$ δηλαδή $WX=\dfrac{2\sqrt7}{3}$.</p>
</details>
</article>
```
Evidence: sympy (un7C_calc.py) with coordinates: X = (7/3, 0), WX = 2√7/3.

## 65 — star in the equilateral triangle
OLD:
```
alt="Star"
```
NEW:
```
alt="Ισόπλευρο τρίγωνο ABC με έξι διακεκομμένα τμήματα προς τα σημεία τριχοτόμησης και γκρι εξάκτινο αστέρι στο κέντρο"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
Τα σημεία σημεία $A
```
NEW:
```
Τα σημεία $A
```
Evidence: Doubled word.

OLD:
```
την πλευρά $ΑΒ$
```
NEW:
```
την πλευρά $AB$
```
Evidence: Greek capitals in math.

OLD:
```
$Β'$ και $Β''$ που τριχοτομούν
```
NEW:
```
$B'$ και $B''$ τριχοτομούν
```
Evidence: Grammar: «που» left over.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Σωστό είναι το (β) $7$%.</p>
<p style="text-align: justify;">Παίρνουμε $A(0,0)$, $C(20,0)$, $B(10,10\sqrt3)$. Οι τομές των τμημάτων του σχήματος δίνουν $$\begin{aligned}&amp;M(10,5\sqrt3),\ G\left(\tfrac{15}{2},\tfrac{5\sqrt3}{2}\right),\ E\left(\tfrac{25}{2},\tfrac{5\sqrt3}{2}\right),\\ &amp;F(10,2\sqrt3),\ H(8,4\sqrt3),\ D(12,4\sqrt3).\end{aligned}$$</p>
<p style="text-align: justify;">Το $MGE$ είναι ισόπλευρο με πλευρά $5$, άρα έχει το $\dfrac{1}{16}$ του εμβαδού του $ABC$. Το $FHD$ είναι ισόπλευρο με πλευρά $4$ και έχει το $\dfrac{1}{25}$.</p>
<p style="text-align: justify;">Από το $FHD$ εξέχουν τρεις ίσες μύτες. Η μύτη στο $F$ έχει ύψος $\dfrac{\sqrt3}{2}$, το $\dfrac14$ του ύψους $2\sqrt3$ του $FHD$, άρα έχει το $\dfrac{1}{16}\cdot\dfrac{1}{25}=\dfrac{1}{400}$ του $ABC$. Συνολικά το αστέρι έχει το $$\frac{25}{400}+\frac{3}{400}=\frac{7}{100}$$ του εμβαδού.</p>
</details>
</article>
```
Evidence: sympy (un7C_calc.py): the 12-gon of the star divided by the triangle = 7/100; the six points computed with side 3 fall on the letters of the picture.

## 66 — three parabolas in the triangle
OLD:
```
alt="Όταν $n \rightarrow  \infty $"
```
NEW:
```
alt="Ισόπλευρο τρίγωνο με τρεις δέσμες χρωματιστών ευθύγραμμων τμημάτων που ενώνουν σημεία των πλευρών"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
alt="Όταν $n \rightarrow  \infty $ - Εικόνα 2"
```
NEW:
```
alt="Τρεις καμπύλες μέσα σε ισόπλευρο τρίγωνο, από κορυφή σε κορυφή, που το χωρίζουν σε επτά περιοχές"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
συνδέοντας δύο σημεία σε γειτονικές πλευρές με ένα ευθύγραμμο τμήμα, εάν η απόσταση από ένα σημείο σε μία κορυφή $+$ την απόσταση από το άλλο σημείο σε αυτήν την κορυφή ισούται με το μήκος της πλευράς του τριγώνου.
```
NEW:
```
συνδέοντας δύο σημεία σε γειτονικές πλευρές με ένα ευθύγραμμο τμήμα, όταν το άθροισμα των αποστάσεών τους από την κοινή κορυφή των δύο πλευρών ισούται με την πλευρά του τριγώνου.
```
Evidence: Wording: «$+$ την απόσταση»; the same condition in words.

OLD:
```
Να βρεθεί το κλάσμα του εμβαδού του τριγώνου με καθεμία από τις επτά περιοχές που προκύπτουν.
```
NEW:
```
Να βρεθεί ποιο κλάσμα του εμβαδού του τριγώνου καταλαμβάνει καθεμία από τις επτά περιοχές που προκύπτουν.
```
Evidence: Broken syntax.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $1$ το εμβαδόν του τριγώνου. Κάθε καμπύλη είναι παραβολή που περνά από δύο κορυφές και εφάπτεται εκεί στις δύο πλευρές που συναντιούνται στην τρίτη. Από τον τετραγωνισμό του Αρχιμήδη, το μέρος ανάμεσα στην παραβολή και στην απέναντι πλευρά έχει εμβαδόν $\dfrac23$.</p>
<p style="text-align: justify;">Έστω $c$ η κεντρική περιοχή, $b$ καθεμία από τις τρεις που ξεκινούν από κορυφή και $a$ καθεμία από τις τρεις στενές κατά μήκος των πλευρών. Η κεντρική ανήκει και στα τρία παραβολικά μέρη, κάθε $b$ σε δύο και κάθε $a$ σε ένα. Άρα $$\begin{aligned}3a+3b+c&amp;=1,\\ 3a+6b+3c&amp;=3\cdot\tfrac23=2.\end{aligned}$$</p>
<p style="text-align: justify;">Σε βαρυκεντρικές συντεταγμένες η μία παραβολή είναι η $\left(2t(1-t),\,t^2,\,(1-t)^2\right)$ με $0\le t\le1$, και κόβει τις άλλες δύο για $t=\dfrac13$ και $t=\dfrac23$. Η κεντρική περιοχή αποτελείται από ένα τρίγωνο εμβαδού $\dfrac19$ και τρία παραβολικά τμήματα εμβαδού $\dfrac23\left(\dfrac13\right)^3=\dfrac{2}{81}$. Άρα $c=\dfrac19+\dfrac{6}{81}=\dfrac{5}{27}$.</p>
<p style="text-align: justify;">Από το σύστημα προκύπτουν $b=\dfrac{17}{81}$ και $a=\dfrac{5}{81}$. Δηλαδή $\dfrac{5}{27}$ η κεντρική, $\dfrac{17}{81}$ καθεμία από τις τρεις περιοχές στις κορυφές και $\dfrac{5}{81}$ καθεμία από τις τρεις κατά μήκος των πλευρών.</p>
</details>
</article>
```
Evidence: sympy (un7C_calc2.py): the envelope of the segments satisfies x² = 4yz; triangle with vertices (4,4,1)/9, (4,1,4)/9, (1,4,4)/9 has relative area 81/729 = 1/9; Monte Carlo with 4·10⁶ points: 0.06163, 0.20993, 0.18531 against 5/81 = 0.06173, 17/81 = 0.20988, 5/27 = 0.18519; sum 1.

## 67 — red and green in the octagon
OLD:
```
alt="Red - Green"
```
NEW:
```
alt="Κανονικό οκτάγωνο πλευράς 1 με τρεις διαγωνίους, σημειωμένα τα μέσα τους, ένα πράσινο εξάγωνο και κόκκινη την υπόλοιπη επιφάνεια"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
Δίνεται ένα κανονικό οκτάγωνο με πλευρά $1$ και τρία μέσα τριών διαγωνίων του.&nbsp;
```
NEW:
```
Δίνεται ένα κανονικό οκτάγωνο με πλευρά $1$ και τα μέσα τριών διαδοχικών μικρών διαγωνίων του. Τα μέσα αυτά και τρεις κορυφές του οκταγώνου είναι οι κορυφές του πράσινου πολυγώνου.&nbsp;
```
Evidence: Statement made precise from the picture (three consecutive short diagonals, green hexagon).

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Το κόκκινο μέρος αποτελείται από τρία τρίγωνα με δύο πλευρές $1$ και γωνία $135^\circ$, εμβαδού $\dfrac{\sqrt2}{4}$ το καθένα, και δύο τρίγωνα ανάμεσα σε διαδοχικές διαγωνίους.</p>
<p style="text-align: justify;">Για κάθε μικρή διαγώνιο $d$ ισχύει $d^2=1+1-2\cos135^\circ=2+\sqrt2$, και δύο διαδοχικές διαγώνιοι είναι κάθετες. Άρα καθένα από τα δύο αυτά τρίγωνα έχει εμβαδόν $\dfrac12\cdot\dfrac d2\cdot\dfrac d2=\dfrac{2+\sqrt2}{8}$.</p>
<p style="text-align: justify;">Το κόκκινο εμβαδόν είναι $$3\cdot\frac{\sqrt2}{4}+2\cdot\frac{2+\sqrt2}{8}=\frac12+\sqrt2.$$ Όλο το οκτάγωνο έχει εμβαδόν $2+2\sqrt2$, άρα το πράσινο είναι $\dfrac32+\sqrt2$. Το πράσινο είναι μεγαλύτερο κατά $1$.</p>
</details>
</article>
```
Evidence: python (un7C_calc.py): octagon 4.82842712474619, green 2.914213562373095, red 1.914213562373095, red − green = −1.0.

## 68 — difference of the extreme roots
OLD:
```
alt="Ακραίων ριζών διαφορά"
```
NEW:
```
alt="Κορίτσι με γαλάζια μπλούζα μπροστά σε πίνακα με τύπους ολοκληρωμάτων"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
Βρείτε τη διαφορά μεταξύ της υψηλότερης και της χαμηλότερης ρίζας του $$f(x) = x^3 – 54x^2 +969x – 5780.$$
```
NEW:
```
Βρείτε τη διαφορά μεταξύ της μεγαλύτερης και της μικρότερης ρίζας του πολυωνύμου $$f(x) = x^3-54x^2+969x-5780.$$
```
Evidence: Wording; en dashes inside math replaced by minus signs.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Αναζητούμε ρίζες στους διαιρέτες του $5780=2^2\cdot5\cdot17^2$. Είναι $f(20)=8000-21600+19380-5780=0$ και η διαίρεση με $x-20$ δίνει $$\begin{aligned}f(x)&amp;=(x-20)(x^2-34x+289)\\ &amp;=(x-20)(x-17)^2.\end{aligned}$$</p>
<p style="text-align: justify;">Οι ρίζες είναι $20$ και $17$ (διπλή), άρα η διαφορά είναι $3$.</p>
</details>
</article>
```
Evidence: sympy (un7C_calc.py): factor = (x − 20)(x − 17)².

## 69 — medial and orthic triangle
OLD:
```
alt="Διαφορά εμβαδών"
```
NEW:
```
alt="Τρίγωνο ABC με το τρίγωνο DEF των μέσων των πλευρών και το τρίγωνο PQR των ιχνών των υψών"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
$P QR$
```
NEW:
```
$PQR$
```
Evidence: Stray space in math.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Από τον τύπο του Ήρωνα με $s=21$ είναι $(ABC)=\sqrt{21\cdot7\cdot6\cdot8}=84$, άρα $(DEF)=\dfrac{84}{4}=21$.</p>
<p style="text-align: justify;">Από τον νόμο των συνημιτόνων, $\cos A=\dfrac{5}{13}$, $\cos B=\dfrac35$ και $\cos C=\dfrac{33}{65}$. Τα τρίγωνα $AQR$, $BRP$, $CPQ$ είναι όμοια με το $ABC$ με λόγους $\cos A$, $\cos B$, $\cos C$. Άρα $$\begin{aligned}(PQR)&amp;=84\left(1-\frac{25}{169}-\frac{9}{25}-\frac{1089}{4225}\right)\\ &amp;=84\cdot\frac{198}{845}=\frac{16632}{845}.\end{aligned}$$</p>
<p style="text-align: justify;">Η διαφορά είναι $21-\dfrac{16632}{845}=\dfrac{1113}{845}\approx1{,}317$.</p>
</details>
</article>
```
Evidence: sympy (un7C_calc.py) with coordinates: orthic 16632/845, medial 21, difference 1113/845 = 1.3171597633136094.

## 70 — areas BDE and BEA
OLD:
```
alt="Διαφορά εμβαδών"
```
NEW:
```
alt="Ορθογώνιο τρίγωνο ABC με ορθή γωνία C και σημεία E, D πάνω στην κάθετη AC, ενωμένα με το B"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
το $ABC$ είναι ορθογώνιο τρίγωνο.&nbsp;</div>
```
NEW:
```
το $ABC$ είναι ορθογώνιο τρίγωνο με $\angle C=90^\circ$ και τα σημεία $E$, $D$ βρίσκονται στην $AC$.&nbsp;</div>
```
Evidence: Right angle and points as marked in the picture.

OLD:
```
$|Μ-Ν|$
```
NEW:
```
$|M-N|$
```
Evidence: Greek capitals Μ, Ν in the formula; the text defines Latin M, N.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $AE=BE=x$. Τότε $CE=20-x$ και από το ορθογώνιο τρίγωνο $BCE$ έχουμε $x^2=(20-x)^2+16$, άρα $x=\dfrac{52}{5}$ και $CE=\dfrac{48}{5}$.</p>
<p style="text-align: justify;">Έστω $DE=BD=y$. Τότε $CD=\dfrac{48}{5}-y$ και $y^2=\left(\dfrac{48}{5}-y\right)^2+16$, άρα $y=\dfrac{169}{30}$.</p>
<p style="text-align: justify;">Τα δύο τρίγωνα έχουν ύψος $BC=4$. Επομένως $M=2y=\dfrac{169}{15}$, $N=2x=\dfrac{104}{5}$ και $|M-N|=\dfrac{143}{15}$.</p>
</details>
</article>
```
Evidence: sympy (un7C_calc.py): AE = 52/5, DE = 169/30, M = 169/15, N = 104/5, difference 143/15.

## 71 — regular pentagon in the 72° triangle
OLD:
```
alt="Πενταγωνισμός"
```
NEW:
```
alt="Ισοσκελές τρίγωνο ABC με γωνία 72° στη βάση, εγγεγραμμένο κανονικό πεντάγωνο MQSTP, ο περίκυκλός του και ο κύκλος των A, T, S"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
$\displaystyle ABC$ με γωνίες βάσης από $72^0$, να εγγράψετε κανονικό πεντάγωνο, όπως δείχνει το σχήμα.
```
NEW:
```
$ABC$ $(AB=AC)$ με γωνίες βάσης $72^\circ$ να εγγράψετε κανονικό πεντάγωνο $MQSTP$, όπως δείχνει το σχήμα: το $M$ στη βάση $BC$, τα $P$, $T$ στην $AB$ και τα $Q$, $S$ στην $AC$.
```
Evidence: Degree sign written as exponent 0; the letters of the figure named.

OLD:
```
ο κύκλος $(A,T,S)$ είναι
```
NEW:
```
ο κύκλος που περνά από τα $A$, $T$, $S$ είναι
```
Evidence: Notation $(A,T,S)$ explained.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><b>Κατασκευή.</b> Έστω $M$ το μέσο της $BC$. Φέρνουμε από το $M$ δύο ημιευθείες που σχηματίζουν γωνία $36^\circ$ με τις $MB$ και $MC$ και κόβουν τις $AB$, $AC$ στα $P$ και $Q$. Πάνω στις $PA$ και $QA$ παίρνουμε $PT=PM$ και $QS=QM$.</p>
<p style="text-align: justify;"><b>Απόδειξη.</b> Είναι $\angle PMQ=180^\circ-2\cdot36^\circ=108^\circ$. Στο τρίγωνο $BMP$ οι γωνίες στα $B$ και $M$ είναι $72^\circ$ και $36^\circ$, άρα $\angle BPM=72^\circ$ και $\angle MPT=108^\circ$. Όμοια $\angle MQS=108^\circ$. Λόγω συμμετρίας $MP=MQ$ και $TS\parallel BC$, άρα $\angle PTS=\angle QST=108^\circ$. Το πεντάγωνο έχει όλες τις γωνίες του $108^\circ$ και τέσσερις διαδοχικές πλευρές ίσες, άρα είναι κανονικό.</p>
<p style="text-align: justify;"><b>Ίσοι κύκλοι.</b> Στον περίκυκλο του πενταγώνου η χορδή $TS$ φαίνεται από το $M$ με γωνία $\dfrac{72^\circ}{2}=36^\circ$. Στον κύκλο που περνά από τα $A$, $T$, $S$ η ίδια χορδή φαίνεται από το $A$ με γωνία $180^\circ-2\cdot72^\circ=36^\circ$. Ίσες χορδές με ίσες εγγεγραμμένες γωνίες ανήκουν σε ίσους κύκλους, γιατί $2R=\dfrac{TS}{\sin36^\circ}$ και στους δύο.</p>
</details>
</article>
```
Evidence: python (un7C_calc3.py) with coordinates, BC = 2: all five sides and all five angles equal, sides 1.0 each, angles 108.0 each, both radii 0.850650808352.

## 73 — four equal trapezoids
OLD:
```
alt="Βιτρό"
```
NEW:
```
alt="Ορθογώνιο χωρισμένο σε τέσσερα ίσα ορθογώνια τραπέζια με ένα κατακόρυφο τμήμα στη μέση και δύο λοξά προς τις γωνίες"
```
Evidence: The original picture was viewed; the old alt text says nothing about it.

OLD:
```
τέσσερα ίσα τραπέζια γυαλιά, χωρίς να αφήνει κενό μεταξύ τους
```
NEW:
```
τέσσερα ίσα γυάλινα τραπέζια, χωρίς να αφήνει κενό μεταξύ τους
```
Evidence: Wording («τραπέζια γυαλιά»).

OLD:
```
καθενός από αυτά τα τραπέζια γυαλιά;
```
NEW:
```
καθενός από αυτά τα τραπέζια;
```
Evidence: Wording.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Σωστό είναι το α) $24$.</p>
<p style="text-align: justify;">Έστω $a$ η μεγάλη βάση κάθε τραπεζίου, $b$ η μικρή και $t$ το ύψος. Η μικρή βάση του επάνω τραπεζίου είναι ταυτόχρονα το ύψος του αριστερού, άρα $b=t$. Το πλάτος του ορθογωνίου είναι $a$ και ισούται με τα δύο ύψη του αριστερού και του δεξιού τραπεζίου, άρα $a=2t$. Το ύψος του ορθογωνίου είναι $a+t=3t$.</p>
<p style="text-align: justify;">Από την περίμετρο, $2(2t+3t)=40$, δηλαδή $t=4$. Το ορθογώνιο είναι $8\times12$ και κάθε τραπέζιο έχει εμβαδόν $\dfrac{96}{4}=24$.</p>
</details>
</article>
```
Evidence: python: trapezoid (8 + 4)·4/2 = 24, perimeter 2(8 + 12) = 40; in the picture width : height = 250 : 375 px = 2 : 3.

## TITLE 51: Κανονικό πεντάκτινο αστέρι: Το κόκκινο εμβαδόν ή το κίτρινο και το μπλε μαζί;
## TITLE 52: Τρίγωνο σε κύκλο μέσα σε κανονικό πεντάγωνο: Βρείτε τις γωνίες του
## TITLE 55: Εμβαδόν τριγώνου από τις τρεις διαμέσους του: Ο τύπος και η απόδειξη
## TITLE 56: Εμβαδόν τριγώνου ADS όταν DS = 3, AS = 2√5, εφA = 7/4 και εφC = 3/2
## TITLE 57: Μπλε και μοβ λωρίδες σε έναν βράχο με τρύπα: Ποιο χρώμα έχει μεγαλύτερο εμβαδόν;
## TITLE 58: Τετράγωνο σε δύο τραπέζια και πεντάγωνο ίσου εμβαδού: Η μικρότερη πλευρά
## TITLE 59: Ανάπτυγμα δοχείου με ένα τρίγωνο και έξι τραπέζια: Βρείτε τον όγκο του
## TITLE 63: Δύο τετράγωνα πλευράς 12 με κοινή κορυφή: Το εμβαδόν του κοινού μέρους
## TITLE 64: Δύο ισόπλευρα τρίγωνα με κοινή κορυφή M και SW = 1, WA = 2: Βρείτε το μήκος WX
## TITLE 65: Εξάκτινο αστέρι μέσα σε ισόπλευρο τρίγωνο: Τι ποσοστό του εμβαδού καλύπτει;
## TITLE 66: Τρεις παραβολές μέσα σε ισόπλευρο τρίγωνο: Τα εμβαδά των επτά περιοχών
## TITLE 67: Κανονικό οκτάγωνο πλευράς 1: Η διαφορά του κόκκινου από το πράσινο εμβαδόν
## TITLE 68: Πολυώνυμο x³ − 54x² + 969x − 5780: Διαφορά μεγαλύτερης και μικρότερης ρίζας
## TITLE 69: Τρίγωνο 13-14-15: Διαφορά εμβαδών του τριγώνου των μέσων και του ορθικού τριγώνου
## TITLE 70: Ορθογώνιο τρίγωνο με κάθετες 4 και 20, AE = BE και DE = BD: Διαφορά δύο εμβαδών
## TITLE 71: Κανονικό πεντάγωνο εγγεγραμμένο σε ισοσκελές τρίγωνο με γωνίες βάσης 72°
## TITLE 73: Ορθογώνιο βιτρό περιμέτρου 40 από τέσσερα ίσα τραπέζια: Το εμβαδόν καθενός

## LABELS
- 51: Γεωμετρία | εμβαδόν | Κανονικά πολύγωνα
- 52: Γεωμετρία | Κανονικά πολύγωνα | Κύκλος
- 55: Γεωμετρία | Τρίγωνα | εμβαδόν
- 56: Γεωμετρία | Τρίγωνα | εμβαδόν
- 57: Γεωμετρία | εμβαδόν | Γρίφοι
- 58: Γεωμετρία | Τετράγωνα | εμβαδόν
- 59: Στερεομετρία | Γεωμετρία
- 63: Γεωμετρία | Τετράγωνα | εμβαδόν
- 64: Γεωμετρία | Τρίγωνα
- 65: Γεωμετρία | Τρίγωνα | εμβαδόν
- 66: Γνωστές καμπύλες | εμβαδόν | Τρίγωνα
- 67: Γεωμετρία | Κανονικά πολύγωνα | εμβαδόν
- 68: Πολυώνυμα | Άλγεβρα | Εξισώσεις
- 69: Γεωμετρία | Τρίγωνα | εμβαδόν
- 70: Γεωμετρία | Πυθαγόρειο θεώρημα | εμβαδόν
- 71: Γεωμετρία | Γεωμετρικές κατασκευές | Κανονικά πολύγωνα
- 73: Γεωμετρία | εμβαδόν

## DESC
- 51: Ένα κανονικό πεντάκτινο αστέρι κόβεται με δύο παράλληλες γραμμές σε μπλε, κόκκινο και κίτρινο μέρος. Συγκρίνετε το κόκκινο με τα άλλα δύο μαζί. Με λύση.
- 52: Κύκλος εφάπτεται σε δύο πλευρές και δύο διαγωνίους κανονικού πενταγώνου. Τρία σημεία επαφής ορίζουν τρίγωνο, του οποίου ζητούνται οι γωνίες. Με λύση.
- 55: Το εμβαδόν ενός τριγώνου εκφράζεται με τις τρεις διαμέσους του, με τη βοήθεια του βαρύκεντρου και του τύπου του Ήρωνα.
- 56: Στο τρίγωνο ABC η ST είναι κάθετη στη BC και το D βρίσκεται στην προέκτασή της. Από δύο μήκη και δύο εφαπτομένες ζητείται το εμβαδόν (ADS). Με λύση.
- 57: Ένα πολύγωνο με τρύπα χωρίζεται σε δεκαπέντε λωρίδες ίσου ύψους, μπλε και μοβ εναλλάξ. Συγκρίνετε τα δύο συνολικά εμβαδά. Με λύση.
- 58: Τρία τμήματα από το κέντρο μοναδιαίου τετραγώνου το χωρίζουν σε δύο τραπέζια και ένα πεντάγωνο ίσου εμβαδού. Ζητείται η μικρότερη πλευρά του πενταγώνου.
- 59: Από το ανάπτυγμα ενός δοχείου με ένα τρίγωνο και έξι τραπέζια βρίσκουμε πόσες φορές ο όγκος του περιέχει ένα κανονικό τετράεδρο ακμής 6 cm. Με λύση.
- 63: Δύο τετράγωνα πλευράς 12 έχουν κοινή κορυφή A και το τρίγωνο AED είναι ισόπλευρο. Ζητείται το εμβαδόν του κοινού μέρους στη μορφή m√n. Με λύση.
- 64: Τα τρίγωνα MSA και MWY είναι ισόπλευρα και το W χωρίζει την SA σε τμήματα 1 και 2. Ζητείται το μήκος WX με όμοια τρίγωνα. Με λύση.
- 65: Τα τμήματα από τις κορυφές ισόπλευρου τριγώνου προς τα σημεία τριχοτόμησης των πλευρών ορίζουν ένα αστέρι. Ζητείται το ποσοστό του εμβαδού του. Με λύση.
- 66: Ευθύγραμμα τμήματα σε ισόπλευρο τρίγωνο σχηματίζουν στο όριο τρεις παραβολές. Ζητείται το εμβαδόν καθεμίας από τις επτά περιοχές. Με λύση.
- 67: Σε κανονικό οκτάγωνο πλευράς 1 τα μέσα τριών μικρών διαγωνίων ορίζουν ένα πράσινο εξάγωνο. Ζητείται η διαφορά του από το κόκκινο μέρος. Με λύση.
- 68: Να βρεθεί πόσο απέχουν η μεγαλύτερη και η μικρότερη ρίζα ενός πολυωνύμου τρίτου βαθμού με ακέραιους συντελεστές. Με παραγοντοποίηση.
- 69: Σε τρίγωνο με πλευρές 13, 14, 15 συγκρίνονται το τρίγωνο των μέσων των πλευρών και το τρίγωνο των ιχνών των υψών. Με λύση.
- 70: Σε ορθογώνιο τρίγωνο με κάθετες πλευρές 4 και 20 δύο ισοσκελή τρίγωνα ορίζουν τα σημεία E και D. Ζητείται η διαφορά δύο εμβαδών. Με λύση.
- 71: Κατασκευή κανονικού πενταγώνου μέσα σε ισοσκελές τρίγωνο με γωνίες βάσης 72° και απόδειξη ότι δύο κύκλοι του σχήματος είναι ίσοι.
- 73: Τέσσερα ίσα τραπέζια σχηματίζουν ορθογώνιο βιτρό με περίμετρο 40. Ζητείται το εμβαδόν κάθε τραπεζίου, με πέντε επιλογές. Με λύση.

## NOTES
- 55: the published formula was wrong (Heron's formula without the factor m); this is the only mathematical error in the kept posts besides 59 («κανονικό πολύεδρο»).
- 57: the answer rests on the vertices read from the picture (all on a square grid, step 70.8 px at 3× size).
- 61: outside the batch the kept post 7963080407952255779 has a second copy, 731088966501502994 («Ίσα ορθογώνια σε μοναδιαίο τετράγωνο: Πόσο είναι το BE;», same figure and letters, five choices, no solution). I did not mark it DELETE; the owner may decide.
- 56, 71: the source links to mathematica.gr show a browser check to scripts; they are left as they are.
- 52, 54, 56, 57, 59, 61, 64, 65, 69, 70, 71: the PNG files have a transparent background; the local JPG copies are black there. The originals were fetched and viewed on white. On a dark page their black lines would not be visible.

## UNVERIFIED
None.
