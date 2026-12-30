# un8 group A: posts 0–24

## DUP un8#0 1769534353683685270 live 2995472624099821947
KEEP 2995472624099821947, DELETE un8#0 1769534353683685270. Same exercise (volume and surface of x^(2/3)+y^(2/3)+z^(2/3)=1). Neither has text of its own; the live post has title, label and description. Additions to the kept post are in un8_live_A.md.

## DUP un8#5 4554455715616283348 live 5043562908524710297
KEEP 5043562908524710297, DELETE un8#5 4554455715616283348. Same CHMMC 2021–22 sum, same length of text; the live post has title, labels and description. Additions to the kept post are in un8_live_A.md.

## DUP un8#7 2027723888552294769 live 6102932651109190591
KEEP 6102932651109190591, DELETE un8#7 2027723888552294769. Same expression cos(sin⁻¹(tan(cos⁻¹(sin(tan⁻¹(4/3))))))). The live post has hint and full solution (√7/4, recomputed: correct).

## DUP un8#12 2957556745095436570 live 3855539775164771217
KEEP 3855539775164771217, DELETE un8#12 2957556745095436570. Same problem; un8#12 has a broken equation («x 4» instead of x/4), the live post has it right. Additions to the kept post are in un8_live_A.md.

## DUP un8#22 6563869200688539715 live 1550563643271600315
KEEP 1550563643271600315, DELETE un8#22 6563869200688539715. Same sangaku and same statement t = t′ = R/6; un8#22 has only the statement and the picture. Additions to the kept post are in un8_live_A.md.

All five kept posts are outside the batch and answer 200 (curl); none of them is marked DELETE in the un1–un7 reports. No other duplicate starts in this range (#1–#4, #6, #8–#11, #13–#21, #23, #24 searched by formula and by title in all5.json and un_index.txt). un8#15 and live 3366976313939242769 (the general √(x²+a²)+√((x−b)²+c²), no solution) are different exercises: both stay.

## 1 — pyramid, two means
OLD:
```
<strong>Ποιος είναι ο όγκος της πυραμίδας;</strong>
```
NEW:
```
<strong>Ποιες τιμές μπορεί να έχει ο όγκος της πυραμίδας;</strong>
```
Evidence: The post's own solution shows that the data give two volumes; the question asked for a single one. python (un8A_calc.py): 2851875 and 2142075, means 197 and 195.

OLD:
```
🔺 Μπορείτε να Βρείτε τον Όγκο της Πυραμίδας;
```
NEW:
```
Μπορείτε να βρείτε τον όγκο της πυραμίδας;
```
Evidence: Sentence case, no emoji.

OLD:
```
L=225,\ H=169
\quad\Longrightarrow\quad
```
NEW:
```
\begin{gathered}L=225,\ H=169
\\ \Rightarrow\ 
```
Evidence: Layout: two lines for a 390 px screen.

OLD:
```
L=169,\ H=225
\quad\Longrightarrow\quad
```
NEW:
```
\begin{gathered}L=169,\ H=225
\\ \Rightarrow\ 
```
Evidence: Layout: two lines for a 390 px screen.

OLD:
```
V=2\,851\,875\ \text{m}^3,
```
NEW:
```
V=2\,851\,875\ \text{m}^3,\end{gathered}
```
Evidence: Second half of the two-line form.

OLD:
```
V=2\,142\,075\ \text{m}^3.
```
NEW:
```
V=2\,142\,075\ \text{m}^3.\end{gathered}
```
Evidence: Second half of the two-line form.

OLD:
```
border="0" data-original-height="941"
```
NEW:
```
style="display:block;height:auto;margin:0 auto;max-width:100%;" border="0" data-original-height="941"
```
Evidence: The 1672 px picture has no width limit of its own; the render at 390 px showed it cut off.

## 2 — trapezium
OLD:
```
alt="Ο Αρμονικός Μέσος στις Βάσεις του Τραπεζίου"
```
NEW:
```
alt="Τραπέζιο ABCD με τις διαγωνίους του και κόκκινο τμήμα PQ από το σημείο τομής τους, παράλληλο στις βάσεις"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
με την έννοια του αρμονικού μέσου.</p>
```
NEW:
```
με την έννοια του αρμονικού μέσου. Στο σχήμα οι λέξεις «harmonic mean» σημαίνουν «αρμονικός μέσος» και το \(K\) είναι το σημείο τομής των διαγωνίων, που δεν έχει γράμμα.</p>
```
Evidence: The picture was viewed: English words, K without a letter.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απόδειξη</summary>
<p style="text-align: justify;">Θέτουμε \(AB=a\) και \(CD=c\). Τα τρίγωνα \(KAB\) και \(KCD\) είναι όμοια, άρα \(\dfrac{AK}{KC}=\dfrac{a}{c}\). Επομένως \(\dfrac{AK}{AC}=\dfrac{a}{a+c}\) και \(\dfrac{KC}{AC}=\dfrac{c}{a+c}\).</p>
<p style="text-align: justify;">Στο τρίγωνο \(ACD\) είναι \(PK\parallel CD\), οπότε \(PK=c\cdot\dfrac{AK}{AC}=\dfrac{ac}{a+c}\).</p>
<p style="text-align: justify;">Στο τρίγωνο \(ABC\) είναι \(KQ\parallel AB\), οπότε \(KQ=a\cdot\dfrac{KC}{AC}=\dfrac{ac}{a+c}\).</p>
<p style="text-align: justify;">Προσθέτουμε και βρίσκουμε \(PQ=\dfrac{2ac}{a+c}\). Προκύπτει επίσης ότι το \(K\) είναι το μέσο του \(PQ\).</p>
</details>
</article>
```
Evidence: python (un8A_chk.py): coordinates A(1,5), B(4,5), D(0,0), C(9,0) give PQ = 9/2 = 2·3·9/(3+9) and PK = KQ = 9/4. The post stated the formula without a proof.

## 3 — logarithms
OLD:
```
$log_a{(abc)^{-1}}+log_b{(abc)^{-1}}+log_c{(abc)^{-1}}$.&nbsp;
```
NEW:
```
$\dfrac{1}{\log_a(abc)}+\dfrac{1}{\log_b(abc)}+\dfrac{1}{\log_c(abc)}$
```
Evidence: The exponent −1 belongs to the logarithm, not to abc: as printed, the sum is −(log_a(abc)+log_b(abc)+log_c(abc)), which does not simplify (a=b=c=2: −9; a=2, b=2, c=4: −10; un8A_chk.py). IMO Longlist 1978: «Simplify 1/log_a(abc) + 1/log_b(abc) + 1/log_c(abc)», WebSearch excerpt of https://mathdb-weld.vercel.app/contests/international-contests/imo-longlists/1978-imo-longlists ; same problem («37 Simplify») in https://artofproblemsolving.com/downloads/printable_post_collections/4010.pdf

OLD:
```
όπου $a,b,c$ θετικοί αριθμοί.
```
NEW:
```
όπου $a,b,c$ είναι θετικοί αριθμοί διαφορετικοί από το $1$, με $abc\ne 1$.
```
Evidence: Conditions for the logarithms and for non-zero denominators.

OLD:
```
1978 IMO LongList Turkey 2
```
NEW:
```
IMO Longlist 1978 (Τουρκία)
```
Evidence: English line in Greek; the country is the statement of the post (see UNVERIFIED).

OLD:
```
alt="▪ Turkey 1978"
```
NEW:
```
alt="Διακοσμητική ταινία κινηματογραφικού φιλμ με χρωματιστά τετράγωνα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Με αλλαγή βάσης ισχύει $\dfrac{1}{\log_a(abc)}=\log_{abc}a$, και όμοια για τους άλλους δύο όρους.</p>
<p style="text-align: justify;">Το άθροισμα γίνεται $$\begin{aligned}\log_{abc}a+\log_{abc}b+\log_{abc}c&amp;=\log_{abc}(abc)\\ &amp;=1.\end{aligned}$$</p>
</details>
</article>
```
Evidence: python (un8A_chk.py): a=2, b=3, c=5 and a=0.4, b=7, c=1.9 give 1.0.

## 4 — shrinking walk
OLD:
```
στο επίπεδο (0,0) και ξεκινάτε μια τυχαία βόλτα, όπου κάθε βήμα κινείται είτε
```
NEW:
```
στο επίπεδο, το σημείο (0,0), και κάνετε μια τυχαία βόλτα. Κάθε βήμα γίνεται είτε
```
Evidence: Wording («ξεκινάτε» twice, «το βήμα κινείται»).

OLD:
```
alt="🌀 Μια Συρρικνούμενη Τυχαία Βόλτα – Πόσο Μακριά θα Πάμε;"
```
NEW:
```
alt="Τρεις τεθλασμένες γραμμές, κίτρινη, μπλε και κόκκινη, πάνω σε μαύρο φόντο με λευκό πλέγμα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
📘Πηγή: Tom Yuster, \textit{Math Horizons}, Απρίλιος 2017.
```
NEW:
```
<p>Πηγή: Tom Yuster, <i>Math Horizons</i>, Απρίλιος 2017.</p>
```
Evidence: Raw \textit outside math.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $b_n=1$ όταν το $n$-οστό βήμα γίνεται δεξιά και $b_n=0$ όταν γίνεται πάνω. Η τελική τετμημένη είναι $$x=\sum_{n\ge 1}\frac{\sqrt2}{2^{n-1}}b_n=2\sqrt2\,U,$$ όπου $U=\displaystyle\sum_{n\ge 1}\frac{b_n}{2^n}$.</p>
<p style="text-align: justify;">Τα $b_n$ είναι τα δυαδικά ψηφία του $U$ και είναι ανεξάρτητα με πιθανότητα $\frac12$ το καθένα. Άρα το $U$ είναι ομοιόμορφα κατανεμημένο στο $[0,1]$.</p>
<p style="text-align: justify;">Το συνολικό μήκος των βημάτων είναι $2\sqrt2$, οπότε $y=2\sqrt2\,(1-U)$. Το τελικό σημείο είναι λοιπόν ομοιόμορφα κατανεμημένο πάνω στο τμήμα με άκρα $(2\sqrt2,0)$ και $(0,2\sqrt2)$.</p>
<p style="text-align: justify;">Η αναμενόμενη απόσταση είναι $$\begin{aligned}E&amp;=2\sqrt2\int_0^1\sqrt{u^2+(1-u)^2}\,du\\ &amp;=\sqrt2+\ln(1+\sqrt2)\approx 2{,}2956.\end{aligned}$$</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): integral 2.295587149392638…, √2+ln(1+√2) = 2.295587149392638…, Monte Carlo with 200000 trials 2.2958.

## 6 — shapes
OLD:
```
alt="Μαθηματικά με Σχήματα"
```
NEW:
```
alt="Πίνακας με την πράξη: τετράγωνο 3/64 συν τρίγωνο 4/21 επί πεντάγωνο 21/60 πλην εξάγωνο 1/72"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
<div style="text-align: justify;">Σύμφωνα με τον παραπάνω κανόνα,
```
NEW:
```
<div style="text-align: justify;">Στην εικόνα υπάρχουν, με τη σειρά: τετράγωνο με τον αριθμό $\dfrac{3}{64}$, συν τρίγωνο με τον αριθμό $\dfrac{4}{21}$, επί πεντάγωνο με τον αριθμό $\dfrac{21}{60}$, πλην εξάγωνο με τον αριθμό $\dfrac{1}{72}$.</div><div style="text-align: justify;">Σύμφωνα με τον παραπάνω κανόνα,
```
Evidence: Transcription of the picture.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι τιμές των σχημάτων είναι:</p>
<p style="text-align: justify;">Τετράγωνο: $4\cdot\dfrac{3}{64}=\dfrac{3}{16}$. Τρίγωνο: $3\cdot\dfrac{4}{21}=\dfrac47$. Πεντάγωνο: $5\cdot\dfrac{21}{60}=\dfrac74$. Εξάγωνο: $6\cdot\dfrac{1}{72}=\dfrac{1}{12}$.</p>
<p style="text-align: justify;">Ο πολλαπλασιασμός γίνεται πρώτος: $$\begin{aligned}\frac{3}{16}+\frac47\cdot\frac74-\frac1{12}&amp;=\frac{3}{16}+1-\frac{1}{12}\\ &amp;=\frac{53}{48}.\end{aligned}$$ Σωστή είναι η απάντηση (E).</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): 53/48.

## 8 — you are here
OLD:
```
alt="Δεν είμαστε ούτε κόκκος άμμου μέσα στο Σύμπαν"
```
NEW:
```
alt="Σκίτσο σπειροειδούς γαλαξία με βέλος και την αγγλική επιγραφή YOU ARE HERE"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το σκίτσο δείχνει έναν σπειροειδή γαλαξία. Ένα βέλος με την επιγραφή «YOU ARE HERE» («Βρίσκεστε εδώ») δείχνει ένα σημείο του, όπως στους χάρτες που βλέπουμε στους δρόμους.</p>
<p style="text-align: justify;">Η διάμετρος του δικού μας Γαλαξία εκτιμάται σε περίπου 87.400 έτη φωτός. Το Ηλιακό Σύστημα απέχει περίπου 27.000 έτη φωτός από το κέντρο του.</p>
<p style="text-align: justify;">Ας τον μικρύνουμε ώστε η διάμετρός του να γίνει 100 χιλιόμετρα. Τότε η τροχιά του Ποσειδώνα, με διάμετρο περίπου 60 αστρονομικές μονάδες, θα είχε πλάτος περίπου 1 χιλιοστό. Όλο το Ηλιακό Σύστημα ως τον Ποσειδώνα θα ήταν δηλαδή όσο ένας κόκκος άμμου.</p>
<p style="text-align: justify;">Η Γη, με διάμετρο 12.742 χιλιόμετρα, θα είχε στην ίδια κλίμακα διάμετρο μόλις 1,5 εκατομμυριοστό του χιλιοστού.</p>
</article>
```
Evidence: Wikipedia raw «Milky Way»: «isophotal diameter estimated at 26.8 ± 1.1 kpc» (= 87,400 ly) and «The Solar System is located … at a radius of about 27,000 light-years (8.3 kpc) from the Galactic Center». Wikipedia raw «Sand»: «sand particles range in diameter from 0.0625 mm … to 2 mm». python (un8A_chk.py): 1.09 mm for Neptune and 1.5e-06 mm for the Earth.

## 9 — chord
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Τιμή χορδής και γινομένου - Εικόνα 2"/>
```
NEW:
```
$AB$
```
Evidence: Formula pictures of another site, shown as separate centred blocks, typed as LaTeX; each one was viewed.

OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d2e1d246e51f52e70ed91e5b23452bcc.png" alt="Τιμή χορδής και γινομένου - Εικόνα 3"/>
```
NEW:
```
$TM\cdot AB$
```
Evidence: Formula pictures of another site, shown as separate centred blocks, typed as LaTeX; each one was viewed.

OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Τιμή χορδής και γινομένου - Εικόνα 4"/>
```
NEW:
```
$AB$
```
Evidence: Formula pictures of another site, shown as separate centred blocks, typed as LaTeX; each one was viewed.

OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4e9df8d500869a38db018db0a466d690.png" alt="Τιμή χορδής και γινομένου - Εικόνα 5"/>
```
NEW:
```
$TM\cdot AB=4\sqrt2,\ r=3$
```
Evidence: Formula pictures of another site, shown as separate centred blocks, typed as LaTeX; each one was viewed.

OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b9ece18c950afbfa6b0fdbfa4ff731d3.png" alt="Τιμή χορδής και γινομένου - Εικόνα 6"/>
```
NEW:
```
$T$
```
Evidence: Formula pictures of another site, shown as separate centred blocks, typed as LaTeX; each one was viewed.

OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/930f0ac22f61e419cd92f46aaa25d1e6.png" alt="Τιμή χορδής και γινομένου - Εικόνα 7"/>
```
NEW:
```
$AB$
```
Evidence: Formula pictures of another site, shown as separate centred blocks, typed as LaTeX; each one was viewed.

OLD:
```
Φέρνω το εφαπτόμενο τμήμα
```
NEW:
```
Φέρνουμε το εφαπτόμενο τμήμα
```
Evidence: Wording.

OLD:
```
alt="Τιμή χορδής και γινομένου"
```
NEW:
```
alt="Πράσινος κύκλος με κέντρο O, κόκκινη χορδή AB με μέσο το M και μπλε τμήμα MT"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Το $OASB$ είναι ρόμβος με πλευρά $r$. Άρα το $M$ είναι και μέσο του $OS$. Θέτουμε $OM=d$, οπότε $OS=2d$ και $AB=2\sqrt{r^2-d^2}$. Αφού το $S$ δεν είναι εσωτερικό σημείο, ισχύει $2d\ge r$.</p>
<p style="text-align: justify;">Το τρίγωνο $OTS$ είναι ορθογώνιο στο $T$ και το $TM$ είναι η διάμεσος προς την υποτείνουσα. Επομένως $TM=\dfrac{OS}{2}=d$.</p>
<p style="text-align: justify;">i) Το $AB$ μεγαλώνει όταν μικραίνει το $d$. Για $d=\dfrac r2$ παίρνουμε τη μέγιστη τιμή $AB=r\sqrt3$ (τότε το $S$ είναι πάνω στον κύκλο και συμπίπτει με το $T$).</p>
<p style="text-align: justify;">Για το γινόμενο έχουμε $$\begin{aligned}TM\cdot AB&amp;=2d\sqrt{r^2-d^2}\\ &amp;\le d^2+(r^2-d^2)=r^2.\end{aligned}$$ Η μέγιστη τιμή $r^2$ επιτυγχάνεται για $d=\dfrac{r}{\sqrt2}$.</p>
<p style="text-align: justify;">ii) Από $2d\sqrt{9-d^2}=4\sqrt2$ προκύπτει $d^2(9-d^2)=8$, άρα $d^2=1$ ή $d^2=8$. Η τιμή $d=1$ απορρίπτεται, γιατί πρέπει $d\ge\dfrac32$. Για $d^2=8$ είναι $AB=2\sqrt{9-8}=2$, και το $T$ βρίσκεται πράγματι στο μεγάλο τόξο.</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): d² ∈ {1, 8}. un8A_chk.py (coordinates, r=3, d²=8): TM = 2.828427…, AB = 2, product 5.656854… = 4√2, T outside the small arc; scan over d ≥ r/2: max AB = 5.196 = 3√3, max product 9.

## 10 — min xyz
OLD:
```
alt="Ελαχιστοποίηση Γινομένου Τριών Αριθμών"
```
NEW:
```
alt="Πίνακας με τύπους γραμμένους με κιμωλία και από πάνω η ερώτηση xyz min = ?"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
Έστω ότι x, y και z είναι τρεις θετικοί
```
NEW:
```
Έστω ότι $x$, $y$ και $z$ είναι τρεις θετικοί
```
Evidence: Variables in math.

OLD:
```
ελάχιστη δυνατή τιμή του γινομένου xyz;
```
NEW:
```
ελάχιστη δυνατή τιμή του γινομένου $xyz$;
```
Evidence: Variables in math.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $x\le y\le z\le 2x$. Κρατάμε σταθερό το $x$. Το άθροισμα $y+z=1-x$ είναι σταθερό, άρα το $yz$ γίνεται ελάχιστο όταν τα $y,z$ απέχουν όσο γίνεται περισσότερο.</p>
<p style="text-align: justify;">Αν $\frac15\le x\le\frac14$, αυτό συμβαίνει για $z=2x$, $y=1-3x$. Η τιμή είναι $2x^2(1-3x)$. Η συνάρτηση αυτή αυξάνεται ως το $x=\frac29$ και μετά μειώνεται, άρα το ελάχιστο είναι σε κάποιο άκρο: $\frac{4}{125}=0{,}032$ για $x=\frac15$ και $\frac1{32}=0{,}03125$ για $x=\frac14$.</p>
<p style="text-align: justify;">Αν $\frac14\le x\le\frac13$, αυτό συμβαίνει για $y=x$, $z=1-2x$. Η τιμή $x^2(1-2x)$ αυξάνεται, άρα το ελάχιστο είναι πάλι $\frac1{32}$, για $x=\frac14$.</p>
<p style="text-align: justify;">Η ελάχιστη τιμή είναι $\dfrac1{32}$, για τους αριθμούς $\frac14,\frac14,\frac12$. Σωστή είναι η απάντηση (A).</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): grid with step 1/200, exact fractions: minimum 1/32.

## 11 — c50
OLD:
```
alt="Συντελεστής $c_{50}$"
```
NEW:
```
alt="Η λέξη Math με χρωματιστά γράμματα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ο $c_{50}$ είναι το πλήθος των τριάδων $(i,j,k)$ με $i+j+k=50$ και $0\le i,j,k\le 50$. Ο περιορισμός $\le 50$ ισχύει αυτόματα.</p>
<p style="text-align: justify;">Το πλήθος των μη αρνητικών ακέραιων λύσεων είναι $$\binom{52}{2}=\frac{52\cdot 51}{2}=1326.$$ Σωστή είναι η απάντηση (γ).</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): coefficient of x⁵⁰ by multiplication 1326 = C(52,2).

## 13 — unique solution
OLD:
```
alt="Μία και μοναδική"
```
NEW:
```
alt="Δύο συννεφάκια διαλόγου με τις λέξεις eisatopon και μαθηματικά"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
<div style="text-align: center;">$9k^2 (x − 5)^2 − 125k^ 2 ≥ (9 + 5k^2 )(x^ 2 − 10x) + 225$</div>
```
NEW:
```
<div>$$\begin{aligned}&amp;9k^2(x-5)^2-125k^2\\ &amp;\quad\ge (9+5k^2)(x^2-10x)+225\end{aligned}$$</div>
```
Evidence: Layout: the formula was wider than a 390 px screen.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Επειδή $x^2-10x=(x-5)^2-25$, το δεύτερο μέλος γράφεται $(9+5k^2)(x-5)^2-125k^2$. Η ανίσωση γίνεται $$(4k^2-9)(x-5)^2\ge 0.$$</p>
<p style="text-align: justify;">Αν $4k^2\ge 9$, ισχύει για κάθε $x$. Αν $4k^2\lt 9$, ισχύει μόνο για $x=5$. Χρειαζόμαστε λοιπόν $|k|\lt\frac32$.</p>
<p style="text-align: justify;">Από τις τέσσερις τιμές αυτό το ικανοποιεί μόνο η $\dfrac1{2014}$, δηλαδή η απάντηση (α).</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): difference of the two sides = (2k−3)(2k+3)(x−5)².

## 14 — squares of differences
OLD:
```
alt="Τετράγωνες διαφορές"
```
NEW:
```
alt="Η λέξη Math με χρωματιστά γράμματα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
και υπολογίσω το άθροισμα αυτών των έξι διαφορών
```
NEW:
```
και υπολογίσω το άθροισμα των τετραγώνων αυτών των έξι διαφορών
```
Evidence: The formula has squares.

OLD:
```
<div style="text-align: center;">$(a – b)^2 + (b – c)^2 + (c – d)^2 + (d – e)^2 + (e – f)^2 + (f – a)^2$</div>
```
NEW:
```
<div>$$\begin{aligned}&amp;(a-b)^2+(b-c)^2+(c-d)^2\\ &amp;\quad+(d-e)^2+(e-f)^2+(f-a)^2\,;\end{aligned}$$</div>
```
Evidence: Layout: the formula was wider than a 390 px screen.

OLD:
```
<div style="text-align: left;"><span style="text-align: justify;">ποια είναι η ελάχιστη δυνατή τιμή που μπορούμε να πάρουμε;&nbsp;</span></div>
```
NEW:
```

```
Evidence: The question was asked twice in the same sentence.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><b>Τρεις ακέραιοι.</b> Ο μεγαλύτερος και ο μικρότερος διαφέρουν τουλάχιστον κατά 2 και οι άλλες δύο διαφορές είναι τουλάχιστον 1. Άρα το άθροισμα είναι τουλάχιστον $4+1+1=6$, τιμή που δίνουν οι $1,2,3$.</p>
<p style="text-align: justify;"><b>Έξι ακέραιοι.</b> Ο μεγαλύτερος και ο μικρότερος διαφέρουν τουλάχιστον κατά 5. Στον κύκλο $a,b,c,d,e,f$ πηγαίνουμε από τον έναν στον άλλον με δύο δρόμους, άρα το άθροισμα των απόλυτων διαφορών είναι τουλάχιστον 10.</p>
<p style="text-align: justify;">Από την ανισότητα Cauchy–Schwarz το άθροισμα των τετραγώνων είναι τουλάχιστον $\dfrac{10^2}{6}\gt 16$. Οι έξι διαφορές έχουν άθροισμα 0, οπότε το άθροισμα των τετραγώνων τους είναι άρτιο. Άρα είναι τουλάχιστον 18.</p>
<p style="text-align: justify;">Η τιμή 18 επιτυγχάνεται με τη σειρά $1,2,4,6,5,3$: $1+4+4+1+4+4=18$.</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): brute force: minimum 6 for three and 18 for six integers, e.g. (0, 1, 3, 5, 4, 2).

## 15 — minimum by geometry
OLD:
```
Να βρεθεί η ελάχιστη τιμής της συνάρτησης<i> (χωρίς παραγώγους)</i>:</span></span></div><div style="text-align: center;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;">$f(x) = \sqrt{​x^2+​4​x+​13}+​\sqrt{​x^2-​8​x+​41}$</span></span></span></span></div><div style="text-align: justify;"><b><u><span style="color: #990000;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;">Λύση</span></span></span></u></b></div><div style="text-align: justify;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;">Έχουμε&nbsp;</span></span></div><div style="text-align: justify;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;">$f(x)=\sqrt{​x^2+​4​x+​13}+​\sqrt{​x^2-​8​x+​41} = $</span></span></span></span></div><div style="text-align: justify;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;">$=\sqrt{​(x+​2)^2+​9}+​\sqrt{​(x-4)^2 + 25}$</span></span></span></span></div><div style="text-align: justify;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;">Ο πρώτος όρος $\sqrt{​(x+​2)^2+​9}$ είναι η απόσταση του σημείου $(x,0)$ από το σημείο $(-2,-3)$ και ο δεύτερος όρος&nbsp; $\sqrt{​(x-4)^2 + 25}$&nbsp;είναι η απόσταση του σημείου $(x,0)$ από το σημείο $(4,-5)$.<span><!--more--></span></span></span></div><div style="text-align: justify;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;">Προφανώς το άθροισμα της απόστασης από το $(x,0)$ είναι χαμηλότερο όταν τα $(x,0), (-2,3)$ και $(4,5)$ βρίσκονται σε ευθεία γραμμή που είναι (x,0) είναι στην ευθεία από ( -2,3) έως (4,5) τώρα καθώς το (x,0) βρίσκεται μεταξύ της ελάχιστης απόστασης από (-2.-3) έως (4,5)</span></span></span></span></div><div style="text-align: justify;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;">δηλαδή&nbsp;</span></span></span></span></div><div style="text-align: center;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;">$\sqrt{​(4+​2)^2+ (5+​3)^29}=\sqrt{100}=10$.</span></span></div><div style="text-align: center;"><br /></div>

```
NEW:
```
Να βρεθεί η ελάχιστη τιμή της συνάρτησης <i>(χωρίς παραγώγους)</i>:</span></span></div>
<div>$$\begin{aligned}f(x)=&amp;\sqrt{x^2+4x+13}\\ &amp;+\sqrt{x^2-8x+41}.\end{aligned}$$</div>
<!--more-->
<details><summary>Λύση</summary>
<p style="text-align: justify;">Συμπληρώνουμε τα τετράγωνα: $$\begin{aligned}f(x)=&amp;\sqrt{(x+2)^2+9}\\ &amp;+\sqrt{(x-4)^2+25}.\end{aligned}$$</p>
<p style="text-align: justify;">Ο πρώτος όρος είναι η απόσταση του σημείου $X(x,0)$ από το σημείο $A(-2,3)$. Ο δεύτερος όρος είναι η απόσταση του $X$ από το σημείο $B(4,-5)$.</p>
<p style="text-align: justify;">Από την τριγωνική ανισότητα ισχύει $XA+XB\ge AB$. Τα $A$ και $B$ βρίσκονται σε διαφορετικές πλευρές του άξονα $x'x$, άρα το τμήμα $AB$ τέμνει τον άξονα και η ισότητα επιτυγχάνεται στο σημείο τομής.</p>
<p style="text-align: justify;">Η ελάχιστη τιμή είναι $$\begin{aligned}AB&amp;=\sqrt{(4+2)^2+(-5-3)^2}\\ &amp;=\sqrt{100}=10.\end{aligned}$$ Η ευθεία $AB$ τέμνει τον άξονα στο σημείο $\left(\frac14,0\right)$, άρα η ελάχιστη τιμή παρουσιάζεται για $x=\dfrac14$.</p>
</details>

```
Evidence: python (un8A_calc.py): f(1/4) = 15/4 + 25/4 = 10. Defects of the old text: the points (−2,−3) and (4,−5) lie on the same side of the axis, so the segment between them does not meet it (and has length √40); the text then changed to (−2,3), (4,5) and «(-2.-3)»; the last formula had a stray 9 («(5+3)^29»); machine translation («το άθροισμα της απόστασης … είναι χαμηλότερο»); zero-width characters inside the formulas.

OLD:
```
alt="Ελάχιστη τιμή"
```
NEW:
```
alt="Σκίτσο ντετέκτιβ με καπέλο και μεγεθυντικό φακό"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

## 16 — P(15)
OLD:
```
alt="Ελάχιστη τιμή"
```
NEW:
```
alt="Ο συμβολισμός P(x) με λευκά γράμματα σε κόκκινο φόντο"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Από τις τιμές του πολυωνύμου υπολογίζουμε $$P(5)+P(25)-2P(15)=9000a+200b.$$</p>
<p style="text-align: justify;">Αφού $P(5)+P(25)=1906$, προκύπτει $$P(15)=953-4500a-100b.$$ Οι δυνατές τιμές διαφέρουν από το $953$ κατά πολλαπλάσιο του $100$. Οι πιο κοντινές στο μηδέν είναι το $53$ και το $-47$, άρα $|P(15)|\ge 47$.</p>
<p style="text-align: justify;">Η τιμή επιτυγχάνεται, π.χ. με $P(x)=10x^2-2297$: τότε $P(5)+P(25)=-2047+3953=1906$ και $P(15)=-47$. Η ελάχιστη τιμή είναι $47$.</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): P(5)+P(25)−2P(15) = 9000a+200b; example d = −2297: sum 1906, P(15) = −47.

## 17 — parabola
OLD:
```
alt="Ελάχιστη τιμή τεταγμένης σε παραβολή"
```
NEW:
```
alt="Άξονες x και y σχεδιασμένοι με κιμωλία και η εξίσωση y + x = (y − x)² + 3(y − x) + 3"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε \(u=y-x\). Τότε \(y+x=u^2+3u+3\) και με πρόσθεση κατά μέλη</p>
<p style="text-align: justify;">\[\begin{aligned}2y&amp;=u^2+4u+3\\ &amp;=(u+2)^2-1.\end{aligned}\]</p>
<p style="text-align: justify;">Άρα \(y\ge-\dfrac12\). Η ισότητα ισχύει για \(u=-2\), δηλαδή στο σημείο \(\left(\dfrac32,-\dfrac12\right)\) της παραβολής. Η ελάχιστη τιμή του \(y\) είναι \(-\dfrac12\).</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): (u²+4u+3)/2 − ((u+2)²−1)/2 = 0; at (3/2, −1/2) both sides equal 1.

## 18 — max–min
OLD:
```
alt="Max - Min"
```
NEW:
```
alt="Τραμπάλα με ένα πορτοκαλί φτερό στη μία άκρη και μια μπάλα του μπέιζμπολ στην άλλη"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
πραγματικοί αριθμοί $x,\,y,\,z$</div><div style="text-align: center;">\[(x+y-1)^2+(y+z-1)^2+(z+x-1)^2=27.\]</div>
```
NEW:
```
πραγματικοί αριθμοί $x,\,y,\,z$ για τους οποίους ισχύει</div><div>\[\begin{aligned}&amp;(x+y-1)^2+(y+z-1)^2\\ &amp;\quad+(z+x-1)^2=27.\end{aligned}\]</div>
```
Evidence: The verb of the condition was missing; the line is split for a phone.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε $s=x+y+z$ και $q=x^2+y^2+z^2$. Η συνθήκη γράφεται $s^2+q-4s=24$, δηλαδή $$q=28-(s-2)^2.$$</p>
<p style="text-align: justify;">Επειδή οι αριθμοί είναι μη αρνητικοί, ισχύει $\dfrac{s^2}{3}\le q\le s^2$. Από την πρώτη ανισότητα προκύπτει $s\le 6$ και από τη δεύτερη $s\ge 1+\sqrt{13}$. Σε αυτό το διάστημα το $q$ μειώνεται όταν αυξάνεται το $s$, άρα $$12\le q\le(1+\sqrt{13})^2.$$</p>
<p style="text-align: justify;"><b>Ελάχιστη τιμή.</b> $x^4+y^4+z^4\ge\dfrac{q^2}{3}\ge\dfrac{144}{3}=48$, με ισότητα για $x=y=z=2$.</p>
<p style="text-align: justify;"><b>Μέγιστη τιμή.</b> $$\begin{aligned}x^4+y^4+z^4&amp;\le q^2\le(1+\sqrt{13})^4\\ &amp;=248+56\sqrt{13}\end{aligned}$$ (περίπου $449{,}91$), με ισότητα όταν ο ένας αριθμός είναι $1+\sqrt{13}$ και οι άλλοι δύο είναι $0$.</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): condition − (s²+q−4s−24) = 0; (1+√13)⁴ = 56√13+248 = 449.910871425983; both points give 27 in the condition. un8A_chk.py: random points on the surface stay between 48 and 449.91.

## 19 — 8088
OLD:
```
alt="$8088$"
```
NEW:
```
alt="Ο αριθμός 8088 με μπλε ψηφία"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
$Α = −2 + 4 − 6 + 8 − · · · + 8088$
```
NEW:
```
$A=-2+4-6+8-\cdots+8088$
```
Evidence: Greek capital Alpha and typed dots inside math.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι όροι είναι οι άρτιοι από το $2$ ως το $8088$, δηλαδή $4044$ όροι. Τους χωρίζουμε σε $2022$ ζεύγη: $$\begin{aligned}&amp;(-2+4)+(-6+8)+\cdots\\ &amp;\quad+(-8086+8088).\end{aligned}$$</p>
<p style="text-align: justify;">Κάθε ζεύγος έχει άθροισμα $2$, άρα $A=2022\cdot 2=4044$.</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): 4044.

## 20 — x2022
OLD:
```
alt="$x_{2022}= ?$"
```
NEW:
```
alt="Λευκό πλάγιο γράμμα e σε κόκκινο φόντο"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
$x_1, x_2, . . . , x_{2022}$
```
NEW:
```
$x_1,x_2,\ldots,x_{2022}$
```
Evidence: Typed dots inside math.

OLD:
```
&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; $x_{2021} + x_{2022} = 2021$
```
NEW:
```
$x_{2021} + x_{2022} = 2021$
```
Evidence: A row of non-breaking spaces pushed the line off centre.

OLD:
```
τότε να βρεθεί η τιμή του $x_{2022}$ ?
```
NEW:
```
να βρεθεί η τιμή του $x_{2022}$.
```
Evidence: Punctuation.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Αφαιρούμε δύο διαδοχικές σχέσεις: $x_{n+2}-x_n=1$. Άρα κάθε δύο θέσεις ο αριθμός μεγαλώνει κατά $1$ και $$\begin{aligned}x_{499}&amp;=x_1+249,\\ x_{999}&amp;=x_1+499,\\ x_{1501}&amp;=x_1+750.\end{aligned}$$</p>
<p style="text-align: justify;">Η συνθήκη δίνει $4x_1+1498=222$, οπότε $x_1=-319$ και $x_2=1-x_1=320$.</p>
<p style="text-align: justify;">Επομένως $x_{2022}=x_2+1010=1330$.</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): the sequence from x₁ = −319: sum 222, x₂ = 320, x₂₀₂₁ = 691, x₂₀₂₂ = 1330, 691+1330 = 2021.

## 21 — Capitán sangaku
OLD:
```
<h3 style="clear: both; text-align: right;"><span style="font-weight: normal;"><span style="color: #0b5394;">The problem - by Francisco Javier García Capitán</span></span></h3><h3 style="clear: both; text-align: left;"><span style="font-weight: normal;"><span style="color: #990000;"><u>Solution<span><!--more--></span></u></span></span></h3><div class="separator" style="clear: both; text-align: left;">Assume that the left yellow circle is described by $x^2+(y-R_1)^2=R_1^2;\,$ the right yellow circle by $(x-a)^2+(y-R_2)^2=R_2^2,\,$ $a\gt 0.\,$ The two being externally tangent, we have by the <a href="https://www.cut-the-knot.org/pythagoras/index.shtml">Pythagorean theorem</a>,</div>

<p class="shift">
$a^2+(R_1-R_2)^2=(R_1+R_2)^2,$
</p> 

<p>implying $a=2\sqrt{R_1R_2}.\,$ Hence, the right yellow circle is described by $(x-2\sqrt{R_1R_2})^2+(y-R_2)^2=R_2^2.\,$</p>

<p>The rightmost red circle is described by $(x-b)^2+(y-r)^2=r^2.\,$ It being externally tangent to the right yellow circle, we get $(2\sqrt{R_1R_2}-b)^2+(r-R_2)^2=(r+R_2)^2,\,$ implying $b=2\sqrt{R_1R_2}-2\sqrt{rR_2}.$</p>

<p>Similarly, the leftmost red circle has the equation $(x-c)^2+(y-r)^2=r^2,\,$ where $c=2\sqrt{rR_1}.\,$ But $b-c=2(n-1)r\,$ such that $(n-1)r=\sqrt{R_1R_2}-\sqrt{r}(\sqrt{R_1}+\sqrt{R_2}),\,$ i.e., $\sqrt{r}(\sqrt{R_1}+\sqrt{R_2})=\sqrt{R_1R_2}-(n-1)r,\,$ and, by squaring, we obtain</p>

<p class="shift">
$(n-1)^2r^2-(R_1+R_2+2n\sqrt{R_1R_2})r+R_1R_2=0.$.</p><p class="shift">Πηγή:&nbsp;<a href="http://www.cut-the-knot.org/">cut-the-knot</a></p>

```
NEW:
```
<p style="text-align: justify;">Δύο κύκλοι με ακτίνες $R_1$ και $R_2$ εφάπτονται εξωτερικά μεταξύ τους και εφάπτονται σε μια ευθεία, από την ίδια πλευρά της. Στον χώρο ανάμεσα στους δύο κύκλους και στην ευθεία βρίσκονται $n$ ίσοι κύκλοι ακτίνας $r$. Όλοι εφάπτονται στην ευθεία και ο καθένας εφάπτεται στον επόμενο. Ο πρώτος εφάπτεται στον αριστερό μεγάλο κύκλο και ο τελευταίος στον δεξιό.</p>
<p>Να αποδειχθεί ότι</p>
<div>$$\begin{aligned}(n-1)^2r^2&amp;-\left(R_1+R_2+2n\sqrt{R_1R_2}\right)r\\ &amp;+R_1R_2=0.\end{aligned}$$</div>
<p style="text-align: right;">Πρόβλημα του Francisco Javier García Capitán</p>
<!--more-->
<h3>Λύση</h3>
<p style="text-align: justify;">Παίρνουμε την ευθεία ως άξονα $x'x$ και το σημείο επαφής του αριστερού κίτρινου κύκλου ως αρχή. Ο κύκλος αυτός έχει εξίσωση $x^2+(y-R_1)^2=R_1^2$. Ο δεξιός κίτρινος κύκλος έχει κέντρο $(a,R_2)$ με $a\gt 0$. Αφού εφάπτονται εξωτερικά, το <a href="https://www.cut-the-knot.org/pythagoras/index.shtml">Πυθαγόρειο θεώρημα</a> δίνει</p>
<p style="text-align: center;">$a^2+(R_1-R_2)^2=(R_1+R_2)^2,$</p>
<p>άρα $a=2\sqrt{R_1R_2}$.</p>
<p style="text-align: justify;">Με τον ίδιο τρόπο, το κέντρο $(c,r)$ του πρώτου κόκκινου κύκλου ικανοποιεί τη σχέση $c=2\sqrt{rR_1}$. Για το κέντρο $(b,r)$ του τελευταίου κόκκινου κύκλου ισχύει $a-b=2\sqrt{rR_2}$, δηλαδή $b=2\sqrt{R_1R_2}-2\sqrt{rR_2}$.</p>
<p style="text-align: justify;">Οι $n$ κόκκινοι κύκλοι εφάπτονται διαδοχικά, άρα $b-c=2(n-1)r$. Επομένως</p>
<div>$$\begin{aligned}&amp;\sqrt r\left(\sqrt{R_1}+\sqrt{R_2}\right)\\ &amp;\qquad=\sqrt{R_1R_2}-(n-1)r.\end{aligned}$$</div>
<p style="text-align: justify;">Υψώνουμε στο τετράγωνο και μεταφέρουμε όλους τους όρους στο ένα μέλος. Προκύπτει η ζητούμενη σχέση.</p>
<p style="text-align: justify;">Για $n\gt 1$ η εξίσωση έχει δύο θετικές ρίζες. Δεκτή είναι η μικρότερη, γιατί πρέπει $(n-1)r\lt\sqrt{R_1R_2}$.</p>
<p>Πηγή: <a href="http://www.cut-the-knot.org/">cut-the-knot</a></p>

```
Evidence: English text translated into Greek; the statement was only in the picture. python (un8A_chk.py): (√(R₁R₂)−(n−1)r)² − r(√R₁+√R₂)² expands to the stated polynomial (difference 0); for R₁=4, R₂=9, n=5 the smaller root gives five circles with b−c = 8r. The old last formula ended in «$.» plus a second full stop.

OLD:
```
alt="FJG Capitán's Sangaku"
```
NEW:
```
alt="Δύο κίτρινοι κύκλοι που εφάπτονται μεταξύ τους και σε ευθεία, με πέντε ίσους κόκκινους κύκλους ανάμεσά τους"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

## 23 — sangaku in square
OLD:
```
Το τετράγωνο $ABCD$ περιέχει ημικύκλιο με διάμετρο την πλευρά $AB$ και κέντρο $O_1$, το οποίο βρίσκεται εντός του τετραγώνου.
```
NEW:
```
Μέσα στο τετράγωνο $ABCD$ γράφουμε ημικύκλιο με διάμετρο την πλευρά $AB$ και κέντρο $O_1$.
```
Evidence: The relative clause said that the centre O₁ is inside the square; it is the midpoint of the side AB.

OLD:
```
Μια εξωτερική κοινή εφαπτομένη του ημικυκλίου
```
NEW:
```
Η κοινή εξωτερική εφαπτομένη του ημικυκλίου
```
Evidence: There are two external common tangents, one is the side AD; the other is fixed by the points R, N, M.

OLD:
```
alt="Sangaku σε Τετράγωνο"
```
NEW:
```
alt="Τετράγωνο ABCD με ημικύκλιο στην πλευρά AB, δύο κύκλους με κέντρα O₂ και O₃ και τις ευθείες CG και RN που τέμνονται στο M"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απόδειξη</summary>
<p style="text-align: justify;">Παίρνουμε πλευρά $12$ και συντεταγμένες $A(0,0)$, $B(12,0)$, $C(12,12)$, $D(0,12)$. Τότε $O_1(6,0)$ και η ακτίνα του ημικυκλίου είναι $6$.</p>
<p style="text-align: justify;"><b>Ο κύκλος $O_2$.</b> Έστω $AG=g$. Οι εφαπτόμενες από τα $C$ και $G$ δίνουν $CG=CB+GA=12+g$. Από το Πυθαγόρειο θεώρημα στο $CDG$ έχουμε $(12+g)^2=12^2+(12-g)^2$, άρα $g=3$. Το $CDG$ έχει πλευρές $9,12,15$, οπότε $r_2=\dfrac{9+12-15}{2}=3$ και $O_2(3,9)$.</p>
<p style="text-align: justify;"><b>Η εφαπτομένη $RN$.</b> Η ευθεία $4x+3y=54$ απέχει $\dfrac{|24-54|}{5}=6$ από το $O_1$ και $\dfrac{|12+27-54|}{5}=3$ από το $O_2$, και τα δύο κέντρα είναι στην ίδια πλευρά της. Είναι λοιπόν η κοινή εξωτερική εφαπτομένη (η άλλη είναι η $AD$). Τέμνει την $BC$ στο $N(12,2)$.</p>
<p style="text-align: justify;"><b>Ο κύκλος $O_3$.</b> Η $CG$ έχει κλίση $\frac34$ και η $RN$ κλίση $-\frac43$, άρα τέμνονται κάθετα στο $M$. Είναι $CN=10$ και $CM=\dfrac{|48+36-54|}{5}=6$, οπότε $MN=8$ και $r_3=\dfrac{6+8-10}{2}=2$.</p>
<p style="text-align: justify;">Επομένως $\dfrac{r_2}{r_3}=\dfrac32$.</p>
</details>
</article>
```
Evidence: sympy (un8A_g.py): AG = 3, O₂ = (3, 9), r₂ = 3, the only tangent lines on one side of both circles are x = 0 and 4x+3y = 54, R(9/2, 12), N(12, 2), M(36/5, 42/5), RN ⟂ CG, r₃ = 2, ratio 3/2.

## 24 — sin 1°
OLD:
```
$$ημ1^0=\dfrac{\sqrt[90]{\sqrt{-1}}-\sqrt[90]{-\sqrt{-1}}}{2\sqrt{-1}}$$
```
NEW:
```
$$\text{ημ}\,1^\circ=\dfrac{\sqrt[90]{\sqrt{-1}}-\sqrt[90]{-\sqrt{-1}}}{2\sqrt{-1}}$$
```
Evidence: Greek letters inside math without \text; 1^0 reads as a power.

OLD:
```
alt="Μια περίεργη έκφραση για το ημίτονο μιας μοίρας"
```
NEW:
```
alt="Διακοσμητική ταινία με τέσσερις χρωματιστές γραμμές"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Ο τύπος ισχύει όταν παίρνουμε τις κύριες τιμές των ριζών, δηλαδή $\sqrt{-1}=i$ και, για κάθε ενενηκοστή ρίζα, εκείνη με το μικρότερο κατά απόλυτη τιμή όρισμα.</p>
<details><summary>Απόδειξη</summary>
<p style="text-align: justify;">Γράφουμε $i=e^{i\pi/2}$ και $-i=e^{-i\pi/2}$. Οι κύριες ενενηκοστές ρίζες τους είναι $e^{i\pi/180}$ και $e^{-i\pi/180}$.</p>
<p style="text-align: justify;">Το $\frac{\pi}{180}$ είναι η $1^\circ$ σε ακτίνια. Από τον τύπο του Euler προκύπτει $$\begin{aligned}\frac{e^{i\pi/180}-e^{-i\pi/180}}{2i}&amp;=\text{ημ}\,\frac{\pi}{180}\\ &amp;=\text{ημ}\,1^\circ\approx 0{,}0174524.\end{aligned}$$</p>
</details>
</article>
```
Evidence: python (un8A_calc.py): principal roots give 0.01745240643728351281941898 = sin(π/180). The 90th root has 90 values, so the choice must be stated.

## TITLE 1: Πυραμίδα με τετράγωνη βάση: Ο όγκος όταν πλευρά και ύψος έχουν μέσους 197 και 195
## TITLE 2: Παράλληλη από την τομή των διαγωνίων τραπεζίου: Γιατί δίνει τον αρμονικό μέσο των βάσεων
## TITLE 3: Απλοποιήστε το άθροισμα 1/logₐ(abc) + 1/log_b(abc) + 1/log_c(abc) (IMO Longlist 1978)
## TITLE 4: Τυχαία βόλτα με βήματα που μικραίνουν στο μισό: Ποια είναι η αναμενόμενη απόσταση;
## TITLE 6: Πράξη με κλάσματα μέσα σε τετράγωνο, τρίγωνο, πεντάγωνο και εξάγωνο: Πόσο κάνει;
## TITLE 8: Πού βρισκόμαστε μέσα στον Γαλαξία; Το σκίτσο «You are here» και μια κλίμακα μεγεθών
## TITLE 9: Χορδή AB κύκλου με SA = SB = r: Μέγιστο μήκος και μέγιστο γινόμενο TM·AB
## TITLE 10: Ελάχιστο του xyz όταν x + y + z = 1 και κανένας δεν ξεπερνά το διπλάσιο άλλου
## TITLE 11: Ποιος είναι ο συντελεστής του x⁵⁰ στο ανάπτυγμα του (1 + x + x² + … + x⁵⁰)³;
## TITLE 13: Για ποια τιμή του k έχει μοναδική λύση η ανίσωση με τα (x − 5)² και x² − 10x;
## TITLE 14: Ελάχιστο άθροισμα τετραγώνων των διαφορών για τρεις και για έξι διαφορετικούς ακεραίους
## TITLE 15: Ελάχιστη τιμή της √(x² + 4x + 13) + √(x² − 8x + 41) χωρίς παραγώγους
## TITLE 16: Πολυώνυμο με ακέραιους συντελεστές και P(5) + P(25) = 1906: Ελάχιστη τιμή του |P(15)|
## TITLE 17: Παραβολή y + x = (y − x)² + 3(y − x) + 3: Ποια είναι η ελάχιστη τιμή του y;
## TITLE 18: Μέγιστο και ελάχιστο του x⁴ + y⁴ + z⁴ όταν (x+y−1)² + (y+z−1)² + (z+x−1)² = 27
## TITLE 19: Πόσο κάνει το άθροισμα −2 + 4 − 6 + 8 − … + 8088;
## TITLE 20: Αν x₁ + x₂ = 1, x₂ + x₃ = 2, …, x₂₀₂₁ + x₂₀₂₂ = 2021: Πόσο είναι ο x₂₀₂₂;
## TITLE 21: Sangaku του García Capitán: n ίσοι κύκλοι ανάμεσα σε δύο κύκλους και μια ευθεία
## TITLE 23: Sangaku σε τετράγωνο με ημικύκλιο και δύο κύκλους: Αποδείξτε ότι r₂/r₃ = 3/2
## TITLE 24: Το ημίτονο της 1° γραμμένο με ενενηκοστές ρίζες του i και του −i

## LABELS
- 1: Στερεομετρία | Εξισώσεις
- 2: Γεωμετρία | Θεωρήματα
- 3: Λογάριθμοι | Μαθηματικές Ολυμπιάδες
- 4: Πιθανότητες
- 6: Γρίφοι | Αριθμητική
- 8: Αστρονομία
- 9: Γεωμετρία | Κύκλος
- 10: Άλγεβρα | Ανισότητες
- 11: Άλγεβρα | Συνδυαστική
- 13: Άλγεβρα
- 14: Θεωρία Αριθμών | Ανισότητες
- 15: Συναρτήσεις | Γεωμετρία
- 16: Πολυώνυμα | Θεωρία Αριθμών
- 17: Κωνικές τομές | Άλγεβρα
- 18: Άλγεβρα | Ανισότητες
- 19: Άλγεβρα
- 20: Άλγεβρα | Συστήματα
- 21: Sangaku | Γεωμετρία | Κύκλος
- 23: Sangaku | Γεωμετρία | Τετράγωνα
- 24: Μιγαδικοί αριθμοί | Τριγωνομετρία

## DESC
- 1: Η πλευρά της βάσης και το ύψος μιας πυραμίδας έχουν αριθμητικό μέσο 197 m και γεωμετρικό μέσο 195 m. Ζητείται ο όγκος. Με λύση.
- 2: Το τμήμα που φέρνουμε από το σημείο τομής των διαγωνίων ενός τραπεζίου, παράλληλα στις βάσεις, είναι ο αρμονικός μέσος τους. Με απόδειξη.
- 3: Άθροισμα τριών αντίστροφων λογαρίθμων του abc με βάσεις a, b, c, από το Longlist της Μαθηματικής Ολυμπιάδας του 1978. Με λύση.
- 4: Ένα νόμισμα ορίζει αν θα κινηθούμε δεξιά ή πάνω και κάθε βήμα είναι μισό από το προηγούμενο. Ζητείται η αναμενόμενη τελική απόσταση. Με λύση.
- 6: Κάθε σχήμα αξίζει τον αριθμό που περιέχει επί το πλήθος των πλευρών του. Ζητείται το αποτέλεσμα μιας πράξης με τέσσερα σχήματα και πέντε επιλογές.
- 8: Ένα σκίτσο γαλαξία με βέλος «You are here» και μια κλίμακα: αν ο Γαλαξίας είχε διάμετρο 100 km, πόσο μεγάλο θα ήταν το Ηλιακό Σύστημα;
- 9: Μεταβλητή χορδή AB κύκλου και σημείο S με SA = SB = r. Ζητούνται το μέγιστο της χορδής και του γινομένου TM·AB. Με λύση.
- 10: Τρεις θετικοί αριθμοί έχουν άθροισμα 1 και κανένας δεν ξεπερνά το διπλάσιο κάποιου άλλου. Ζητείται το ελάχιστο γινόμενό τους. Με λύση.
- 11: Στο ανάπτυγμα του κύβου του 1 + x + x² + … + x⁵⁰ ζητείται ο συντελεστής του x⁵⁰, με τέσσερις επιλογές και λύση με συνδυασμούς.
- 13: Ανίσωση με παράμετρο k που πρέπει να έχει μία μόνο λύση. Η λύση την απλοποιεί με τη βοήθεια του (x − 5)².
- 14: Ποια είναι η ελάχιστη τιμή του αθροίσματος των τετραγώνων των διαδοχικών διαφορών για τρεις και για έξι διαφορετικούς ακεραίους; Με απόδειξη.
- 15: Η ελάχιστη τιμή ενός αθροίσματος δύο τετραγωνικών ριζών βρίσκεται γεωμετρικά, με αποστάσεις σημείων και την τριγωνική ανισότητα.
- 16: Για πολυώνυμο P(x) = ax³ + bx² + cx + d με ακέραιους συντελεστές και P(5) + P(25) = 1906 ζητείται το ελάχιστο του |P(15)|. Με λύση.
- 17: Παραβολή με πλάγιο άξονα δίνεται από μια σχέση των y + x και y − x. Ζητείται η ελάχιστη τεταγμένη των σημείων της. Με λύση.
- 18: Τρεις μη αρνητικοί αριθμοί ικανοποιούν μια συνθήκη με τρία τετράγωνα. Ζητούνται οι ακραίες τιμές του αθροίσματος των τετάρτων δυνάμεων. Με λύση.
- 19: Οι άρτιοι αριθμοί από το 2 ως το 8088 με εναλλασσόμενα πρόσημα. Το άθροισμα υπολογίζεται με ζεύγη όρων.
- 20: Για 2022 αριθμούς γνωρίζουμε τα αθροίσματα των διαδοχικών ζευγών και το άθροισμα τεσσάρων από αυτούς. Ζητείται ο τελευταίος. Με λύση.
- 21: Σχέση ανάμεσα στις ακτίνες δύο εφαπτόμενων κύκλων και n ίσων κύκλων που βρίσκονται ανάμεσα σε αυτούς και σε μια ευθεία. Με απόδειξη.
- 23: Σε τετράγωνο με ημικύκλιο στην πλευρά AB ζητείται ο λόγος των ακτίνων δύο εγγεγραμμένων κύκλων. Με απόδειξη με συντεταγμένες.
- 24: Ένας τύπος για το ημίτονο της μίας μοίρας με ενενηκοστές ρίζες μιγαδικών αριθμών και η απόδειξή του με τον τύπο του Euler.

## UNVERIFIED
- 3: that the problem was proposed by Turkey («Turkey 2»). The problem itself is in the IMO Longlist 1978; two WebSearch queries gave no country, imomath.com answers 403.
- 4: the source line «Tom Yuster, Math Horizons, Απρίλιος 2017»: two WebSearch queries and a Crossref query gave nothing for or against it. The line stays.
- 18: the source line «Korea Winter Program Practice Test» was not searched further than all5.json. The line stays.

## NOTES
- 1: the picture (chalk drawing of two pyramids) has a note on the left wall with a garbled word: «Τα μαθηματικά κάνουν.ικά κάνουν τον κόσμο πιο ενδιαφέρον!». It is small and not part of the problem; the picture stays.
- 3, 11, 13, 14, 15, 16, 18, 19, 20, 24: the pictures are decoration only (film strip, logo, detective, see-saw, letters), so nothing had to be transcribed.
- 22: a third live post, 2891904882378370976, has the same sangaku as a question («Ποια σχέση έχουν τα t, t′ και R;») with a paper by K. Dortsios. It is not in the batch and is older work; the owner may want to merge it with 1550563643271600315.
- Titles and labels are given only for the 20 kept posts, not for the five DUP posts.
