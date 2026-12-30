# un7 group B: posts 25–49

## DUP un7#27 819179129807441478 live 7143856856538956145
KEEP 7143856856538956145, DELETE un7#27 819179129807441478. Same subject (spiral of Theodorus, construction from right triangles); the live article (July 2026) contains everything that #27 says. The only thing of its own, the picture with the concentric circles and its sentence, moves into the kept post, un7_live_B.md. un7#26 (Geogebra command, Teuffel) stays.

## DUP un7#30 5604476400023466243 live 5436097710616839256
KEEP 5436097710616839256 («Είναι κάθετες ή όχι; Ισοσκελές τρίγωνο και τρεις κύκλοι»), DELETE un7#30 5604476400023466243. The same problem and figure; the kept post also has the solution.

## DUP un7#31 4461630236978848959 live 7328489930775352536
KEEP 7328489930775352536, DELETE un7#31 4461630236978848959. The same figure (quarter circle, two semicircles, small circle); the live post asks it for any R, #31 only for R = 10. The proof goes into the kept post, un7_live_B.md.

## DUP un7#32 6709201202495709639 live 6171102254743063392
KEEP 6171102254743063392, DELETE un7#32 6709201202495709639. The same picture and question (circles with radii 6, 4, 3, 2). Answer for the kept post in un7_live_B.md.

## DUP un7#34 2769234892269494378 live 9055318127804166637
KEEP un7#34 2769234892269494378, DELETE 9055318127804166637 (live, «Το Πρόβλημα της κυρίας Miniver», March 2025, outside the batch). The live post is false: it presents Mrs. Miniver's problem as a game «smallest unique number», which has nothing to do with it (Wikipedia, «Mrs. Miniver's problem»: «a geometry problem about the area of circles»). #34 has the right problem.

## DUP un7#39 5296925777850110867 live 5229676133477919416
KEEP 5229676133477919416, DELETE un7#39 5296925777850110867. The same figure and question; #39 leaves out the datum (ring = 8 times the small circle) without which there is no answer. The live post has it.

## DUP un7#40 452117405098512745 un7#41 8654164215333528703
KEEP un7#40 452117405098512745, DELETE un7#41 8654164215333528703. The same text and the same picture in two translations.

The kept posts outside the batch answer 200 (curl) and are not marked DELETE in un1–un6. No other duplicates start in this range (#25, #26, #28, #29, #33, #35–#38, #42–#49 searched by text and title, similar ones compared by picture). #37 is not a duplicate of 2788237693284219683 (hexagonal arrangement).

## 25 — Sine wave
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Ημιτονοειδής καμπύλη.</div>
```
NEW:
```
<div style="text-align: justify;">Στην κινούμενη εικόνα υπάρχουν μόνο είκοσι κατακόρυφες γραμμές. Κάθε γραμμή έχει ένα κόκκινο κομμάτι κάτω και ένα μπλε επάνω, που μεγαλώνουν και μικραίνουν. Καμία γραμμή δεν μετακινείται προς τα πλάγια, κι όμως βλέπουμε ένα κύμα να ταξιδεύει.</div>
```
Evidence: Layout: no text inside div.separator (the theme splits it into columns). The post had only two words. Frames read with PIL: 180 frames, 20 vertical bars.

OLD:
```
alt="Sine wave"/></a></div>
```
NEW:
```
alt="Είκοσι κατακόρυφες γραμμές, κόκκινες κάτω και μπλε επάνω, που τα άκρα τους σχηματίζουν ημιτονοειδή καμπύλη"/></a></div>
<div style="text-align: justify;">Το πάνω άκρο κάθε κόκκινης γραμμής βρίσκεται σε ύψος $$y=c+A\,\text{ημ}(\omega x+\varphi),$$ όπου $x$ είναι η θέση της γραμμής. Η φάση $\varphi$ αλλάζει με τον χρόνο και είναι η ίδια για όλες. Σε κάθε στιγμή τα άκρα βρίσκονται επάνω σε μια ημιτονοειδή καμπύλη, ενώ το καθένα κάνει απλώς μια κατακόρυφη ταλάντωση.</div>
```
Evidence: python un7B_calc.py: a sine with period 400 px fitted to the tops of the red bars in frames 0, 45, 90, 135: largest error 1.06 px, phases 178.2°, 88.0°, −1.8°, −92.0° (uniform change).

## TITLE 25: Ημιτονοειδής καμπύλη από είκοσι κατακόρυφες γραμμές: Κινούμενη εικόνα

## 26 — Spiral of Theodorus in GeoGebra
OLD:
```
alt="H Σπείρα του Θεοδώρου του Κυρηναίου"
```
NEW:
```
alt="Η σπείρα του Θεοδώρου με 16 χρωματιστά ορθογώνια τρίγωνα και υποτείνουσες από √2 έως √17"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
justify;">H Σπείρα
```
NEW:
```
justify;">Η σπείρα
```
Evidence: Latin H instead of Greek Η.

OLD:
```
κατακευάζεται
```
NEW:
```
κατασκευάζεται
```
Evidence: Typo (no change of meaning).

OLD:
```
'Ετσι
```
NEW:
```
Έτσι
```
Evidence: Typo (no change of meaning).

OLD:
```
n απο το 1 έως
```
NEW:
```
$n$ από το 1 έως
```
Evidence: Typo (no change of meaning).

OLD:
```
Rotate(A, (-π) / 2, B))))},</div>
```
NEW:
```
Rotate(A, (-π) / 2, B))))}, n)</div>
```
Evidence: The command was cut: the bracket of IterationList never closes and the last argument (number of steps) is missing, although the text introduces the slider n. Syntax in GeoGebra: IterationList(expression, variable, …, start values, count).

## TITLE 26: Σπείρα του Θεοδώρου του Κυρηναίου: Κατασκευή στη GeoGebra με μία εντολή

## 28 — Broken line in a circle
OLD:
```
alt="Σπείρα μέσα σε κύκλο"
```
NEW:
```
alt="Κύκλος χωρισμένος με τέσσερις διαμέτρους σε οκτώ ίσα μέρη και τεθλασμένη γραμμή f₁, f₂, f₃, … που τυλίγεται προς το κέντρο"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Να βρείτε τον τύπο που μας δίνει την περίμετρο του πολυγώνου που αποτελείται από $n$ κάθετα τμήματα στις διαμέτρους του κύκλου.</div>
```
NEW:
```
Να βρείτε τον τύπο που δίνει το συνολικό μήκος της τεθλασμένης γραμμής που αποτελείται από τα $n$ πρώτα κάθετα τμήματα $f_1, f_2, \ldots, f_n$. Ποιο είναι το μήκος, αν συνεχίσουμε επ’ άπειρον;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Δύο διαδοχικές διάμετροι σχηματίζουν γωνία $45^\circ$. Έτσι κάθε κάθετο τμήμα είναι πλευρά ενός ορθογωνίου και ισοσκελούς τριγώνου με κορυφή το $O$. Η υποτείνουσα του πρώτου είναι $OA=1$, άρα $f_1=\dfrac{1}{\sqrt2}$.</p>
<p style="text-align: justify;">Η άλλη κάθετη πλευρά είναι η υποτείνουσα του επόμενου τριγώνου. Επομένως $f_k=\left(\dfrac{1}{\sqrt2}\right)^k$ και το άθροισμα είναι γεωμετρική πρόοδος: $$\begin{aligned}S_n&amp;=f_1+f_2+\cdots+f_n\\ &amp;=(1+\sqrt2)\left(1-\left(\tfrac{1}{\sqrt2}\right)^n\right).\end{aligned}$$</p>
<p style="text-align: justify;">Όταν το $n$ τείνει στο άπειρο, το μήκος τείνει στο $1+\sqrt2\approx 2{,}414$.</p>
</details>

```
Evidence: The n segments form an open broken line, not a polygon (all 8 frames of the GIF viewed). python un7B_calc.py: length for n = 6 from coordinates 2.112436867076459, formula 2.112436867076458; limit 2.414213562373095.

## TITLE 28: Τεθλασμένη σπείρα σε κύκλο με οκτώ ίσους τομείς: Το μήκος των n πρώτων τμημάτων

## 29 — Spiral of circles
OLD:
```
alt="Σπείρα Κύκλων και Πράσινα Τριγωνικά Τμήματα"
```
NEW:
```
alt="Σπείρα από λευκούς κύκλους C₀, C₁, …, C₈ που μικραίνουν προς το κέντρο, με πράσινα κενά ανάμεσά τους"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
σχηματίζουν μια σπείρα (spiral), και ο κάθε κύκλος $C_n$ είναι εξωτερικά εφαπτόμενος με τον προηγούμενο $C_{n-1}$​, τον αρχικό κύκλο $C_0$​, και με τους άξονες, όπως φαίνεται στην παραπάνω εικόνα.
```
NEW:
```
σχηματίζουν μια σπείρα. Κάθε κύκλος $C_n$ εφάπτεται εξωτερικά στους κύκλους $C_{n+1}$, $C_{n+7}$ και $C_{n+8}$, όπως φαίνεται στην παραπάνω εικόνα.
```
Evidence: Wrong statement: no axes are drawn and only C₁, C₇, C₈ touch C₀. python un7B_calc.py: the three tangency conditions fix the figure, λ = 0.90633141 (measured in the picture 207/228 = 0.908).

OLD:
```
<p data-end="1199" data-start="1184" style="text-align: justify;">🔍 <strong
```
NEW:
```
<p data-end="1199" data-start="1184" style="text-align: justify;"><strong
```
Evidence: Emoji removed.

OLD:
```
πράσινων κυκλικών τριγώνων
```
NEW:
```
πράσινων καμπυλόγραμμων τριγώνων
```
Evidence: The regions are bounded by three arcs.

OLD:
```
(τα σφηνοειδή τμήματα ανάμεσα στους κύκλους και τους άξονες);&nbsp;</p>
```
NEW:
```
(τα κενά ανάμεσα σε τρεις κύκλους που εφάπτονται ανά δύο);</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $\lambda$ ο συντελεστής σμίκρυνσης, $\varphi$ η γωνία περιστροφής και $a$ η απόσταση του κέντρου του $C_0$ από την αρχή. Θέτουμε $w=\lambda e^{i\varphi}$. Ο $C_n$ έχει ακτίνα $\lambda^n$ και κέντρο $aw^n$. Ο $C_0$ εφάπτεται στους $C_1, C_7, C_8$, άρα $$a\,|1-w^m|=1+\lambda^m,\quad m=1,7,8.$$</p>
<p style="text-align: justify;">Το σύστημα λύνεται αριθμητικά: $\lambda\approx 0{,}9063$, $\varphi\approx 47{,}37^\circ$, $a\approx 2{,}4740$.</p>
<p style="text-align: justify;">Τα πράσινα χωρία είναι δύο ειδών: ανάμεσα στους $C_n, C_{n+1}, C_{n+8}$ και ανάμεσα στους $C_n, C_{n+7}, C_{n+8}$. Για $n=0$, από το εμβαδόν του τριγώνου των κέντρων αφαιρούμε τρεις κυκλικούς τομείς και βρίσκουμε $T\approx 0{,}0823$ και $U\approx 0{,}0555$.</p>
<p style="text-align: justify;">Σε κάθε βήμα τα εμβαδά πολλαπλασιάζονται επί $\lambda^2$. Το συνολικό εμβαδόν είναι λοιπόν $$\frac{T+U}{1-\lambda^2}\approx 0{,}772.$$</p>
</details>

```
Evidence: There are no axes in the picture. python un7B_calc.py: «29 True [2.47398995 0.90633141 0.82672954]» (a, λ, φ in rad = 47.37°), «T,U 0.08231076980835927 0.0555165582007332 total 0.7718678168436467». The picture shows both kinds of region in green.

OLD:
```
αριθμό $<span style="text-align: left;">n$</span>, ο κύκλος $<span style="text-align: left;">C_</span><span style="text-align: left;">n</span><span class="katex"><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​$</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>
```
NEW:
```
αριθμό $n$, ο κύκλος $C_n$
```
Evidence: Broken math: the formula was cut by span tags inside the dollar signs and did not render (seen in Chromium).

OLD:
```
αρχικού κύκλου $<span style="text-align: left;">C_</span><span style="text-align: left;">0$</span><span class="katex"><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>
```
NEW:
```
αρχικού κύκλου $C_0$
```
Evidence: Broken math: the formula was cut by span tags inside the dollar signs and did not render (seen in Chromium).

## TITLE 29: Σπείρα εφαπτόμενων κύκλων: Το συνολικό εμβαδόν των πράσινων κενών

## 33 — Two circles and a square
OLD:
```
alt="Γαλάζια μέρη"
```
NEW:
```
alt="Μεγάλος γαλάζιος κύκλος με κέντρο C, λευκός κύκλος μέσα του που εφάπτεται σε αυτόν και γαλάζιο τετράγωνο μέσα στον λευκό"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Το κέντρο του μεγάλου κύκλου είναι το σημείο $C$.
```
NEW:
```
Το κέντρο του μεγάλου κύκλου είναι το σημείο $C$ και ο μικρός κύκλος εφάπτεται εσωτερικά σε αυτόν. Στην ευθεία των δύο κέντρων η απόσταση ανάμεσα στους κύκλους, από την άλλη πλευρά του $C$, είναι $6$ cm. Στην κάθετη προς αυτήν από το $C$ η απόσταση είναι $4$ cm.
```
Evidence: The data 6 cm and 4 cm were only in the picture.

OLD:
```
είναι τα 4/5 του μικρότερου κύκλου.
```
NEW:
```
είναι τα $\dfrac{4}{5}$ της διαμέτρου του μικρότερου κύκλου.
```
Evidence: A word was missing («of the diameter»); in the picture diagonal/diameter = 266/346 ≈ 0.77.

OLD:
```
Να βρεθεί το εμβαδόν της χρωματισμένης επιφάνειας.</div>
```
NEW:
```
Να βρεθεί το εμβαδόν της χρωματισμένης επιφάνειας.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $R$ και $r$ οι ακτίνες και $d$ η απόσταση των κέντρων. Από την επαφή είναι $R=r+d$. Στην απέναντι πλευρά είναι $R-(r-d)=6$, άρα $2d=6$ και $d=3$.</p>
<p style="text-align: justify;">Στην κάθετη διεύθυνση ο μικρός κύκλος απέχει από το $C$ απόσταση $R-4=r-1$. Από το Πυθαγόρειο θεώρημα $(r-1)^2+3^2=r^2$, άρα $r=5$ και $R=8$.</p>
<p style="text-align: justify;">Η διαγώνιος του τετραγώνου είναι $\dfrac45\cdot 10=8$ cm, οπότε το εμβαδόν του είναι $\dfrac{8^2}{2}=32$ cm². Το ζητούμενο εμβαδόν είναι $$64\pi-25\pi+32=39\pi+32\approx 154{,}5\ \text{cm}^2.$$</p>
</details>

```
Evidence: python un7B_calc.py: «33 [(5, 8, 3)] 154.52211349000194».

## TITLE 33: Δύο εφαπτόμενοι κύκλοι και ένα τετράγωνο: Το εμβαδόν της γαλάζιας επιφάνειας

## 34 — Mrs. Miniver's problem
OLD:
```
style="margin-left: 1em; margin-right: 1em;"><img alt="Πράσινος
```
NEW:
```
><img alt="Πράσινος
```
Evidence: Layout: with the side margins the picture is wider than a 390 px screen.

OLD:
```
<strong>κας Μινίβερ</strong>
```
NEW:
```
<strong>κας Μίνιβερ</strong>
```
Evidence: Accent (Mrs. Míniver), the same spelling everywhere in the post.

OLD:
```
📜 Ο Jan Struther και η μεταφορά
```
NEW:
```
Η Jan Struther και η μεταφορά
```
Evidence: Wikipedia, «Jan Struther» (raw): «the pen name of Joyce Anstruther … (6 June 1901 – 20 July 1953), an English writer»: a woman, the masculine article is wrong.

OLD:
```
<p>Ο <strong>Jan Struther</strong> (1901–1953) ήταν Αγγλίδα συγγραφέας
```
NEW:
```
<p>Η <strong>Jan Struther</strong> (ψευδώνυμο της Joyce Anstruther, 1901–1953) ήταν Αγγλίδα συγγραφέας
```
Evidence: Wikipedia, «Jan Struther» (raw): «the pen name of Joyce Anstruther … (6 June 1901 – 20 July 1953), an English writer»: a woman, the masculine article is wrong.

OLD:
```
Β' Παγκόσμιο Πόλεμο .
```
NEW:
```
Β΄ Παγκόσμιο Πόλεμο.
```
Evidence: Space before the full stop (trace of removed citation marks).

OLD:
```
<p>Στη δεκαετία του 1930, ο Struther δημοσίευσε μια σειρά από σύντομες ιστορίες και δοκίμια. Σε ένα από αυτά, περιέγραψε μια σχέση ως <strong>δύο τεμνόμενους κύκλους</strong> .
```
NEW:
```
<p>Από το 1937 έως το 1939 η Struther δημοσίευε στην εφημερίδα The Times του Λονδίνου σύντομα κείμενα με ηρωίδα την κα Μίνιβερ. Στο «A Country House Visit» η ηρωίδα βλέπει κάθε σχέση ως <strong>δύο τεμνόμενους κύκλους</strong>.
```
Evidence: Wikipedia, «Mrs. Miniver's problem» (raw): «The problem derives from "A Country House Visit", one of Jan Struther's newspaper articles appearing in the Times of London between 1937 and 1939 featuring her character Mrs. Miniver. … "She saw every relationship as a pair of intersecting circles."»

OLD:
```
ιδιωτική σφαίρα του καθενός .
```
NEW:
```
ιδιωτική σφαίρα του καθενός.
```
Evidence: Space before the full stop.

OLD:
```
🔢 Η ισορροπία
```
NEW:
```
Η ισορροπία
```
Evidence: Emoji removed.

OLD:
```
<p>Ο Struther πρότεινε ότι η <strong>τελειότητα</strong> σε μια σχέση επιτυγχάνεται όταν:</p>
```
NEW:
```
<p>Στο κείμενο της Struther η <strong>τελειότητα</strong> σε μια σχέση επιτυγχάνεται πιθανότατα όταν:</p>
```
Evidence: Same source: «Probably perfection is reached when the area of the two outer crescents, added together, is exactly equal to that of the leaf-shaped piece in the middle.»

OLD:
```
(η ατομικότητα του καθενός) .
```
NEW:
```
(η ατομικότητα του καθενός).
```
Evidence: Space before the full stop.

OLD:
```
και <strong>δεν έχει ακριβή λύση</strong> με στοιχειώδεις συναρτήσεις . Όπως σημείωσε ο Struther, <em>
```
NEW:
```
και <strong>λύνεται αριθμητικά</strong>. Για δύο ίσους κύκλους ακτίνας \( r \) βρίσκουμε \( d\approx 0{,}53\,r \). Λύση υπάρχει μόνο όταν η μεγάλη ακτίνα είναι το πολύ \( \sqrt{2} \) φορές η μικρή. Όπως γράφει η Struther, <em>
```
Evidence: Same source: «this gives a transcendental equation … it can be solved numerically», «2cos(θ/2) ≈ 0.529864», ratio between radii √2. python un7B_calc.py: «34 2.6053256746009024 0.529864169205554». For one circle inside the other: π(R² − r²) = πr² gives R = r√2.

OLD:
```
💡 Η ομορφιά
```
NEW:
```
Η ομορφιά
```
Evidence: Emoji removed.

OLD:
```
Η ιστορία του Struther
```
NEW:
```
Η ιστορία της Struther
```
Evidence: Wikipedia, «Jan Struther» (raw): «the pen name of Joyce Anstruther … (6 June 1901 – 20 July 1953), an English writer»: a woman, the masculine article is wrong.

OLD:
```
της ανθρώπινης εμπειρίας .
```
NEW:
```
της ανθρώπινης εμπειρίας.
```
Evidence: Space before the full stop.

OLD:
```
μοναδική και μη-μετρήσιμη</strong> .
```
NEW:
```
μοναδική και μη μετρήσιμη</strong>.
```
Evidence: Space before the full stop.

OLD:
```
να βρεθεί η χρυσή τομή .
```
NEW:
```
να βρεθεί το μέτρο.
```
Evidence: Space before the full stop; «χρυσή τομή» in a mathematical text about circles would be read as the number φ, which has no part here.

## TITLE 34: Το πρόβλημα της κυρίας Μίνιβερ: Πότε το κοινό τμήμα δύο κύκλων ισούται με τα υπόλοιπα

## 35 — Products in circles
OLD:
```
alt="Αριθμοί σε κύκλους"
```
NEW:
```
alt="Οκτώ κύκλοι σε τρεις σειρές, τρεις πάνω, δύο στη μέση και τρεις πράσινοι κάτω, με βέλη και τα γινόμενα 30, 48, 105, 28, 144"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
<div>Ποιο είναι το άθροισμα
```
NEW:
```
<div style="text-align: justify;">Ονομάζουμε τους κύκλους $a, b, c$ (επάνω), $d, e$ (στη μέση) και $f, g, h$ (κάτω), από αριστερά προς τα δεξιά. Στο σχήμα είναι $abc=30$, $bdf=48$, $ceg=105$, $adg=28$ και $beh=144$.</div><div>Ποιο είναι το άθροισμα
```
Evidence: The numbers were only in the picture (black digits on transparent background).

OLD:
```
Ε) $19$</div></div>
```
NEW:
```
Ε) $19$</div></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Είναι $105=3\cdot5\cdot7$, άρα στη γραμμή του $105$ βρίσκονται οι $3, 5, 7$. Το $28$ διαιρείται με το $7$, οπότε ο κοινός κύκλος $g$ των δύο γραμμών είναι το $7$. Τότε $ad=4$, δηλαδή οι $a, d$ είναι οι $1$ και $4$.</p>
<p style="text-align: justify;">Ο $a$ διαιρεί το $30$, άρα $a=1$ και $d=4$, οπότε $bc=30$. Αφού ο $c$ είναι $3$ ή $5$, είναι $c=5$ και $b=6$, άρα $e=3$. Τέλος $f=\dfrac{48}{24}=2$ και $h=\dfrac{144}{18}=8$.</p>
<p style="text-align: justify;">Το άθροισμα είναι $2+7+8=17$, δηλαδή σωστή είναι η Δ.</p>
</details>

```
Evidence: python un7B_calc.py: all 8! placements tried, only one: «35 [(1, 6, 5, 4, 3, 2, 7, 8)]» for (a,b,c,d,e,f,g,h).

## TITLE 35: Οι αριθμοί 1 έως 8 σε κύκλους με γινόμενα 30, 48, 105, 28, 144: Το άθροισμα της κάτω σειράς

## 36 — Chain of circles
OLD:
```
alt="Αλυσίδα κύκλων"
```
NEW:
```
alt="Τόξο μεγάλου κύκλου, τρεις μπλε κύκλοι σε σειρά που εφάπτονται σε αυτό και δύο κίτρινοι κύκλοι πάνω στα κενά τους"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
ακτίναw $30$. Υπάρχει μια αλυσίδα από τριών κύκλων
```
NEW:
```
ακτίνας $30$. Υπάρχει μια αλυσίδα τριών κύκλων
```
Evidence: Typos: Latin w for ς, wrong syntax.

OLD:
```
και o καθένας
```
NEW:
```
και ο καθένας
```
Evidence: Latin o.

OLD:
```
δύο κύκλοι με ακτίνας $2$
```
NEW:
```
δύο κύκλοι ακτίνας $2$
```
Evidence: Typo (no change of meaning).

OLD:
```
Βρείτε το άθροισμα $a + b + c + d$.</div>
```
NEW:
```
Βρείτε το άθροισμα $a + b + c + d$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Τα κέντρα των τριών κύκλων απέχουν $30-3=27$ από το κέντρο $O$ του μεγάλου και τα γειτονικά απέχουν $6$ μεταξύ τους. Αν $\theta$ είναι η γωνία δύο γειτονικών κέντρων από το $O$, τότε $\text{ημ}\dfrac{\theta}{2}=\dfrac{3}{27}=\dfrac19$.</p>
<p style="text-align: justify;">Το μέσο δύο γειτονικών κέντρων απέχει από το $O$ απόσταση $\sqrt{27^2-3^2}=12\sqrt5$. Το κέντρο του κύκλου ακτίνας $2$ απέχει $5$ από τα δύο κέντρα, άρα βρίσκεται $\sqrt{5^2-3^2}=4$ πιο κοντά στο $O$, σε απόσταση $12\sqrt5-4$.</p>
<p style="text-align: justify;">Τα κέντρα των δύο κύκλων ακτίνας $2$ φαίνονται από το $O$ υπό γωνία $\theta$. Η απόστασή τους είναι $$2(12\sqrt5-4)\cdot\frac19=\frac{24\sqrt5-8}{9}$$ και το άθροισμα είναι $24+5+8+9=46$.</p>
</details>

```
Evidence: python un7B_calc.py: coordinates: distances 6.0, 5.0, 5.0, distance of the centres 5.07395905111055, (24√5 − 8)/9 = 5.073959051110551.

## TITLE 36: Τρεις κύκλοι ακτίνας 3 μέσα σε κύκλο ακτίνας 30: Η απόσταση δύο κύκλων ακτίνας 2

## 37 — Rolling circle
OLD:
```
alt="Περιστροφή κόκκινου"
```
NEW:
```
alt="Πέντε ίσοι λευκοί κύκλοι σε διάταξη κανονικού πενταγώνου και ένας ίσος κόκκινος κύκλος που εφάπτεται σε δύο από αυτούς"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Πέντε σύμφωνοι κύκλοι
```
NEW:
```
Πέντε ίσοι κύκλοι
```
Evidence: Wrong translation of «congruent».

OLD:
```
πριν επιστρέψει στον κύκλο του. αρχική του θέση.&nbsp;
```
NEW:
```
μέχρι να επιστρέψει για πρώτη φορά στην αρχική του θέση.
```
Evidence: Garbled sentence.

OLD:
```
Βρείτε τον αριθμό $k$.</div>
```
NEW:
```
Βρείτε τον αριθμό $k$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $r$ η ακτίνα. Το κέντρο του κόκκινου κύκλου διαγράφει τόξα ακτίνας $2r$ γύρω από καθέναν από τους πέντε. Όταν ο κόκκινος ακουμπά δύο γειτονικούς, τα τρία κέντρα σχηματίζουν ισόπλευρο τρίγωνο.</p>
<p style="text-align: justify;">Γύρω από κάθε κορυφή του πενταγώνου υπάρχουν η γωνία $108^\circ$ και δύο γωνίες $60^\circ$. Μένει λοιπόν τόξο $360^\circ-108^\circ-120^\circ=132^\circ$, και συνολικά $5\cdot132^\circ=660^\circ$.</p>
<p style="text-align: justify;">Αφού το κέντρο κινείται σε ακτίνα $2r$, ο κύκλος ακτίνας $r$ στρέφεται κατά διπλάσια γωνία. Άρα $k=2\cdot660=1320$.</p>
</details>

```
Evidence: python un7B_calc.py: «37 1320». Same method as the checked live post 2788237693284219683 (hexagonal arrangement, 720° of arc, 4 turns).

## TITLE 37: Κύκλος που κυλά γύρω από πέντε ίσους κύκλους σε πεντάγωνο: Πόσες μοίρες στρέφεται;

## 38 — 36 circles
OLD:
```
alt="Βεντάλια κύκλων"
```
NEW:
```
alt="Κύκλος με σημεία A, B, C και τέσσερις από τους ίσους κύκλους που τον περιβάλλουν: μπλε, πράσινος, πορτοκαλί και κίτρινος"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Γύρω από έναν κύκλο τοποθετούνται 36 ίσοι κύκλοι, όπως φαίνεται
```
NEW:
```
Γύρω από έναν κύκλο τοποθετούνται $36$ ίσοι κύκλοι. Καθένας εφάπτεται στον κεντρικό κύκλο και στους δύο γειτονικούς του, όπως φαίνεται
```
Evidence: The condition was only in the picture, which shows four of the 36 circles.

OLD:
```
Δεδομένου ότι τα σημεία Α και Β είναι εφαπτόμενα σημεία επαφής,</div><div style="text-align: justify;">Πόσες μοιρών είναι
```
NEW:
```
Τα σημεία $A$ και $B$ είναι τα σημεία επαφής δύο γειτονικών κύκλων με τον κεντρικό και το $C$ είναι σημείο του κεντρικού κύκλου.</div><div style="text-align: justify;">Πόσων μοιρών είναι
```
Evidence: Wrong Greek; the position of C read from the picture.

OLD:
```
E) 15</div>
```
NEW:
```
Ε) 15</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι $36$ κύκλοι είναι ίσοι, άρα τα σημεία επαφής χωρίζουν τον κεντρικό κύκλο σε $36$ ίσα τόξα των $\dfrac{360^\circ}{36}=10^\circ$. Η γωνία $ACB$ είναι εγγεγραμμένη και βαίνει στο τόξο $AB$, άρα $$\angle ACB=\frac{10^\circ}{2}=5^\circ.$$ Σωστή είναι η Α.</p>
</details>

```
Evidence: python un7B_calc.py: «38 5.0» = 360/36/2.

## TITLE 38: 36 ίσοι κύκλοι γύρω από έναν κύκλο: Πόσων μοιρών είναι η γωνία ACB;

## 40 — Seven circles theorem
OLD:
```
alt="Επτά κύκλοι"
```
NEW:
```
alt="Κύκλος 1 με διακεκομμένη γραμμή και γύρω του οι κύκλοι 2 έως 7 σε αλυσίδα, με τον κύκλο 7 να περικλείει τους περισσότερους"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Τοποθετήστε έξι κύκλους γύρω από οποιουδήποτε μεγέθους
```
NEW:
```
Τοποθετήστε γύρω του έξι κύκλους οποιουδήποτε μεγέθους
```
Evidence: Typo (no change of meaning).

OLD:
```
και ο κύκλος $7$ πρέπει να εφάπτεται στον $6$.
```
NEW:
```
και ο κύκλος $7$ πρέπει να εφάπτεται στον $6$ και στον $2$.
```
Evidence: The condition that closes the chain was missing; without it the property is false. Wikipedia, «Seven circles theorem»: «a chain of six circles all tangent to a seventh circle and each tangent to its two neighbors». In the picture 7 touches 2.

OLD:
```
πειραματιστείτε με όλους τους κύκλους. με διάφορα είδη ρυθμίσεων.
```
NEW:
```
πειραματιστείτε με κάθε είδους διατάξεις.
```
Evidence: Garbled sentence.

OLD:
```
Σε αυτό το παράδειγμα, έτυχε να κάνω τον κύκλο $7$ να περικλείει
```
NEW:
```
Σε αυτό το παράδειγμα ο κύκλος $7$ περικλείει
```
Evidence: Typo (no change of meaning).

OLD:
```
των κύκλων με τον κύκλο $1$;&nbsp;</div>
```
NEW:
```
των κύκλων με τον κύκλο $1$;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $P_2, P_3, \ldots, P_7$ τα σημεία επαφής με τον κύκλο $1$, με αυτή τη σειρά πάνω του. Οι τρεις ευθείες που ενώνουν τα απέναντι σημεία, $P_2P_5$, $P_3P_6$ και $P_4P_7$, περνούν από το ίδιο σημείο. Αυτό είναι το θεώρημα των επτά κύκλων (Evelyn, Money-Coutts και Tyrrell, 1974).</p>
<p style="text-align: justify;">Απόδειξη. Έστω $R$ η ακτίνα του κύκλου $1$, $r_i$ η ακτίνα του κύκλου $i$ και $d_i$ η απόσταση των κέντρων τους. Αν οι κύκλοι $i$ και $j$ εφάπτονται, ο νόμος των συνημιτόνων δίνει $$P_iP_j^2=\frac{4R^2r_ir_j}{d_id_j}.$$</p>
<p style="text-align: justify;">Στα γινόμενα $P_2P_3\cdot P_4P_5\cdot P_6P_7$ και $P_3P_4\cdot P_5P_6\cdot P_7P_2$ εμφανίζεται κάθε κύκλος μία φορά, άρα τα γινόμενα είναι ίσα. Σε εγγεγραμμένο εξάγωνο αυτή η ισότητα σημαίνει ότι οι τρεις κύριες διαγώνιες συντρέχουν.</p>
</details>

```
Evidence: Wikipedia, «Seven circles theorem»: «the three lines drawn between opposite pairs of the points of tangency on the seventh circle all pass through the same point … not discovered until 1974 (by Evelyn, Money-Coutts, and Tyrrell)». Numerical test un7B_c40.py with radii like those of the picture and circle 7 enclosing the others: determinant of the three lines 8.410123649439748e-16.

## TITLE 40: Θεώρημα των επτά κύκλων: Έξι κύκλοι σε αλυσίδα γύρω από έναν και τα σημεία επαφής

## 42 — N circles in a triangle
OLD:
```
alt="$N$ κύκλοι"
```
NEW:
```
alt="Στενό ισοσκελές τρίγωνο με γωνία κορυφής α και τέσσερις κύκλους σε στήλη, μπλε, κόκκινος, κίτρινος και πράσινος"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
$N$ κύκλους τοποθετημένοι ο ένας πάνω στον άλλο
```
NEW:
```
$N$ κύκλους τοποθετημένους τον έναν πάνω στον άλλο
```
Evidence: Typo (no change of meaning).

OLD:
```
Όσον αφορά το $Ν$, ποια πρέπει να είναι η γωνία κορυφής $α$, έτσι ώστε ο λόγος $A_C/$A_T$ να γίνεται μέγιστος;</div>
```
NEW:
```
Για κάθε $N$, από ποια εξίσωση προσδιορίζεται η γωνία κορυφής $\alpha$, ώστε ο λόγος $\dfrac{A_C}{A_T}$ να γίνεται μέγιστος; Πόση είναι η $\alpha$ για $N=1$;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Κάθε κύκλος εφάπτεται στα δύο σκέλη, ο κάτω και στη βάση. Έστω $s=\text{ημ}\dfrac{\alpha}{2}$. Ο λόγος των ακτίνων δύο διαδοχικών κύκλων είναι $k=\dfrac{1-s}{1+s}$.</p>
<p style="text-align: justify;">Αν $r$ είναι η ακτίνα του κάτω κύκλου, τότε $$A_C=\pi r^2\,\frac{1-k^{2N}}{1-k^2},$$ $$A_T=\frac{r^2(1+s)^2}{s\sqrt{1-s^2}}.$$ Αφού $1-k^2=\dfrac{4s}{(1+s)^2}$ και $\sqrt{1-s^2}=\dfrac{2\sqrt k}{1+k}$, προκύπτει $$\frac{A_C}{A_T}=\frac{\pi}{2}\cdot\frac{\sqrt k\,(1-k^{2N})}{1+k}.$$</p>
<p style="text-align: justify;">Μηδενίζοντας την παράγωγο βρίσκουμε την εξίσωση $$\begin{aligned}&amp;(1-k)(1-k^{2N})\\ &amp;\qquad=4N\,k^{2N}(1+k).\end{aligned}$$ Στο $(0,1)$ το πρώτο μέλος είναι φθίνον και το δεύτερο αύξον, άρα υπάρχει μία μόνο λύση $k$. Τότε $\text{ημ}\dfrac{\alpha}{2}=\dfrac{1-k}{1+k}$.</p>
<p style="text-align: justify;">Για $N=1$ είναι $k=\dfrac13$ και $\alpha=60^\circ$, δηλαδή το τρίγωνο είναι ισόπλευρο. Για $N=2, 3, 4$ βρίσκουμε αριθμητικά $\alpha\approx 43{,}55^\circ$, $34{,}91^\circ$ και $29{,}45^\circ$.</p>
</details>

```
Evidence: Broken delimiters ($A_C/$A_T$). There is no closed form for general N, so the question asks for the equation. python un7B_calc.py: direct maximisation and the equation agree: N=1 k=0.33333, α=60.0000°; N=2 43.55115892881101°; N=3 34.910360170506685°; N=4 29.450223583576797°; the ratio computed from the circles equals the formula.

## TITLE 42: N κύκλοι σε στήλη μέσα σε ισοσκελές τρίγωνο: Για ποια γωνία καλύπτουν το μέγιστο μέρος;

## 43 — 100 circles
OLD:
```
alt="100 κύκλοι !"
```
NEW:
```
alt="Κίτρινο προσωπάκι που σκέφτεται, με δύο μπλε ερωτηματικά"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
από $100$ κύκλους διαμέτρου $1$.<br /></div>
```
NEW:
```
από $100$ κύκλους διαμέτρου $1$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Εδώ «κύκλος» σημαίνει κυκλικός δίσκος. Ενώνουμε τα μέσα των πλευρών του τριγώνου. Χωρίζεται έτσι σε τέσσερα ίσα τρίγωνα, όμοια με το αρχικό και με λόγο $\dfrac12$.</p>
<p style="text-align: justify;">Σμικρύνουμε το αρχικό τρίγωνο μαζί με τους $25$ κύκλους του με λόγο $\dfrac12$. Οι κύκλοι αποκτούν ακτίνα $\dfrac12$, δηλαδή διάμετρο $1$, και καλύπτουν ένα τρίγωνο ίσο με καθένα από τα τέσσερα. Άρα για όλο το τρίγωνο αρκούν $4\cdot 25=100$ κύκλοι διαμέτρου $1$.</p>
</details>

```
Evidence: Elementary: a similarity with ratio 1/2 maps discs of radius 1 to discs of radius 1/2; the medial triangle cuts the triangle into four congruent copies of the half-size triangle; 4·25 = 100.

## TITLE 43: Τρίγωνο που καλύπτεται από 25 κύκλους ακτίνας 1: Αρκούν 100 κύκλοι διαμέτρου 1

## 44 — Two circles
OLD:
```
alt="Δύο κύκλοι"
```
NEW:
```
alt="Δύο κύκλοι με κέντρα A και C, ισόπλευρο τρίγωνο EAC, σημεία B, F, G πάνω στους κύκλους και εφαπτόμενο τμήμα EH"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
οι κύκλοι $Χ$ και $Υ$
```
NEW:
```
οι κύκλοι $X$ και $Y$
```
Evidence: Greek letters inside math, Υ was drawn as ϒ; Latin X, Y are used in the rest of the post.

OLD:
```
και η ευθεία $AC$ τέμνει τον κύκλο $X$ στο $B$.
```
NEW:
```
και το τμήμα $AC$ τέμνει τον κύκλο $X$ στο $B$.
```
Evidence: The line AC meets the circle twice; in the picture B lies between A and C.

OLD:
```
$8EB^2 − 5EH^2 − 3FG^2$.</div>
```
NEW:
```
$8EB^2-5EH^2-3FG^2$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $s$ η πλευρά του ισόπλευρου τριγώνου $EAC$. Από τον νόμο των συνημιτόνων στο $EAB$ είναι $EB^2=s^2-6s+36$. Από το ορθογώνιο τρίγωνο $EHC$ είναι $EH^2=s^2-100$.</p>
<p style="text-align: justify;">Στο τρίγωνο $EFG$ είναι $EF=s-6$, $EG=s-10$ και η γωνία $E$ είναι $60^\circ$, άρα $$\begin{aligned}FG^2&amp;=(s-6)^2+(s-10)^2\\ &amp;\quad-(s-6)(s-10)\\ &amp;=s^2-16s+76.\end{aligned}$$</p>
<p style="text-align: justify;">Στην παράσταση οι όροι με $s^2$ και $s$ απαλείφονται: $$8\cdot36+5\cdot100-3\cdot76=560.$$ Η τιμή $EH=17$ δεν χρειάζεται. Δίνει μόνο $s=\sqrt{389}$.</p>
</details>

```
Evidence: python un7B_calc.py: sympy with coordinates: «44 560», s = √389 = 19.72308292331602. The minus signs in the formula were Unicode.

## TITLE 44: Δύο κύκλοι με ακτίνες 6 και 10 και ισόπλευρο τρίγωνο EAC: Βρείτε 8EB² − 5EH² − 3FG²

## 45 — Four tangent circles
OLD:
```
alt="Αλληλοεφαπτόμενοι κύκλοι"
```
NEW:
```
alt="Τόξο μεγάλου κύκλου και μέσα του δύο πράσινοι και δύο μικροί κόκκινοι κύκλοι που εφάπτονται διαδοχικά"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
και <span style="color: #274e13;"><b>δύο μεγαλύτεροι</b></span> ακτίνα $4$.
```
NEW:
```
και οι <span style="color: #274e13;"><b>δύο μεγαλύτεροι</b></span> ακτίνα $4$. Καθένας από τους τέσσερις εφάπτεται στους δύο γειτονικούς του.
```
Evidence: The mutual tangency was only in the picture and in the old title; it is needed for the answer.

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
Να αποδειχθεί
```
NEW:
```
<div style="text-align: justify;">
Να αποδειχθεί
```
Evidence: Layout: no text inside div.separator (the theme splits it into columns).

OLD:
```
να σχεδιάσουμε ένα κύκλο που να
```
NEW:
```
να σχεδιάσουμε έναν κύκλο που να
```
Evidence: Typo (no change of meaning).

OLD:
```
<div class="separator" style="clear: both; text-align: center;">
</div>
```
NEW:
```

<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Παίρνουμε άξονες ώστε τα κέντρα των μεγάλων κύκλων να είναι $(\pm4,0)$. Από συμμετρία τα κέντρα των μικρών είναι $(\pm1,y)$. Η απόσταση γειτονικών κέντρων είναι $5$, άρα $3^2+y^2=25$ και, κάτω από τον άξονα, $y=-4$.</p>
<p style="text-align: justify;">Ζητάμε κύκλο με κέντρο $(0,u)$ και ακτίνα $\rho$ που εφάπτεται εξωτερικά στους τέσσερις: $$16+u^2=(4+\rho)^2,$$ $$1+(u+4)^2=(1+\rho)^2.$$ Λόγω συμμετρίας αρκούν αυτές οι δύο σχέσεις.</p>
<p style="text-align: justify;">Αφαιρώντας βρίσκουμε $u=-2-\dfrac{3\rho}{4}$. Με αντικατάσταση στην πρώτη προκύπτει $$7\rho^2+80\rho-64=0.$$ Η εξίσωση έχει μία θετική ρίζα, άρα ο κύκλος υπάρχει και $$\rho=\frac{32\sqrt2-40}{7}\approx 0{,}75.$$ Η αρνητική ρίζα αντιστοιχεί στον μεγάλο κύκλο, που έχει ακτίνα $\dfrac{32\sqrt2+40}{7}\approx 12{,}18$.</p>
</details>

```
Evidence: python un7B_calc.py: «45 inner 0.7506905708484349», distances 4.750690570848435 = 4+ρ and 1.7506905708484342 = 1+ρ; «outer 12.179261999419863», distances R−4 and R−1 agree. The empty separator is replaced.

## TITLE 45: Κύκλοι ακτίνας 1, 1, 4, 4 που εφάπτονται διαδοχικά: Η ακτίνα του κύκλου ανάμεσά τους

## 46 — Hexagon 30°
OLD:
```
alt="🟡 Το Εξάγωνο των 30° και το Μυστικό της Περιμέτρου"
```
NEW:
```
alt="Γαλάζιο αστέρι με τρεις μύτες, που είναι ισόπλευρο εξάγωνο με τρεις οξείες γωνίες"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Η <b>περικλειόμενη περιοχή</b> του εξαγώνου είναι: $\sqrt{3}$ τ.μ</div>
```
NEW:
```
Το <b>εμβαδόν</b> του εξαγώνου είναι $\sqrt{3}$ τ.μ.</div>
```
Evidence: Typo (no change of meaning).

OLD:
```
Ποια είναι η περίμετρος του εξαγώνου; 🎯</div>
```
NEW:
```
Ποια είναι η περίμετρος του εξαγώνου;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $s$ η πλευρά. Ενώνουμε τις τρεις άλλες κορυφές. Το εξάγωνο χωρίζεται σε τρία ίσα ισοσκελή τρίγωνα με σκέλη $s$ και γωνία $30^\circ$ και σε ένα ισόπλευρο τρίγωνο στη μέση.</p>
<p style="text-align: justify;">Κάθε ισοσκελές έχει εμβαδόν $\dfrac12 s^2\,\text{ημ}\,30^\circ=\dfrac{s^2}{4}$. Η πλευρά $c$ του ισόπλευρου ικανοποιεί τη σχέση $c^2=2s^2-2s^2\,\text{συν}\,30^\circ=(2-\sqrt3)s^2$.</p>
<p style="text-align: justify;">Το συνολικό εμβαδόν είναι $$\begin{aligned}&amp;\frac{3s^2}{4}+\frac{\sqrt3}{4}(2-\sqrt3)s^2\\ &amp;\qquad=\frac{\sqrt3}{2}s^2.\end{aligned}$$ Άρα $s^2=2$ και η περίμετρος είναι $6\sqrt2\approx 8{,}49$ μέτρα.</p>
</details>

```
Evidence: python un7B_calc.py: «46 1.7320508075688774 1.7320508075688772 8.485281374238571» (area for s = √2, √3, perimeter); area for side 1 from coordinates 0.8660254 = √3/2.

## TITLE 46: Ισόπλευρο εξάγωνο με τρεις γωνίες 30° και εμβαδόν √3: Βρείτε την περίμετρο

## 47 — HMMT hexagon
OLD:
```
Δίνεται ισόπλευρο εξάγωνο πλευράς 1 και γωνίες&nbsp;</div>
```
NEW:
```
Δίνεται ισόπλευρο εξάγωνο πλευράς $1$ με γωνίες</div>
```
Evidence: Typo (no change of meaning).

OLD:
```
$$90^0, 120^0, 150^0, 90^0, 120^0, 150^0 $$
```
NEW:
```
$$\begin{aligned}&amp;90^\circ, 120^\circ, 150^\circ,\\ &amp;90^\circ, 120^\circ, 150^\circ\end{aligned}$$
```
Evidence: Degrees were written as the exponent 0.

OLD:
```
<b><span style="color: #990000;">Harvard-MIT Math Tournament, November 2018</span></b></div>
```
NEW:
```
<b><span style="color: #990000;">Harvard-MIT Math Tournament, November 2018</span></b></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $ABCDEF$ το εξάγωνο, με $\angle A=\angle D=90^\circ$, $\angle B=\angle E=120^\circ$ και $\angle C=\angle F=150^\circ$. Οι απέναντι γωνίες και όλες οι πλευρές είναι ίσες, άρα το σχήμα έχει κέντρο συμμετρίας.</p>
<p style="text-align: justify;">Φέρνουμε τις $BF$ και $CE$. Τα τρίγωνα $FAB$ και $CDE$ είναι ορθογώνια με κάθετες πλευρές $1$, άρα έχουν εμβαδόν $\dfrac12$ το καθένα και υποτείνουσα $\sqrt2$.</p>
<p style="text-align: justify;">Το $BCEF$ είναι παραλληλόγραμμο με πλευρές $1$ και $\sqrt2$ και γωνία $\angle FBC=120^\circ-45^\circ=75^\circ$. Το εμβαδόν του είναι $\sqrt2\,\text{ημ}\,75^\circ=\dfrac{1+\sqrt3}{2}$. Συνολικά $$1+\frac{1+\sqrt3}{2}=\frac{3+\sqrt3}{2}.$$</p>
</details>

```
Evidence: python un7B_calc.py: area from coordinates 2.3660254037844393 = (3+√3)/2, the polygon closes (error 6e−16); √2 sin 75° = (1+√3)/2. Official solutions, HMMT November 2018 General Round, problem 6: «An equilateral hexagon with side length 1 has interior angles 90°, 120°, 150°, 90°, 120°, 150° in that order … Answer: (3+√3)/2» (hmmt-archive.s3.amazonaws.com/tournaments/2018/nov/gen/solutions.pdf).

## TITLE 47: Ισόπλευρο εξάγωνο με γωνίες 90°, 120°, 150°, 90°, 120°, 150°: Το εμβαδόν (HMMT 2018)

## 48 — Three rectangles
OLD:
```
alt="Εξάγωνο από ορθογώνια"
```
NEW:
```
alt="Κόκκινο, κίτρινο και πράσινο ορθογώνιο 1 × 2 που επικαλύπτονται και το μπλε εξάγωνο που είναι το κοινό τους μέρος"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">Στο παρακάτω σχήμα έχουμε τρία χρωματιστά ορθογώνια ίσων διαστάσεων.</div>
```
NEW:
```
<div style="text-align: justify;">Στο παρακάτω σχήμα έχουμε τρία ίσα ορθογώνια με διαστάσεις $1$ και $2$. Το κίτρινο έχει κοινή διαγώνιο με το κόκκινο και το πράσινο έχει κοινή με το κόκκινο την άλλη διαγώνιο. Το μπλε εξάγωνο είναι το κοινό μέρος των τριών ορθογωνίων.</div>
```
Evidence: Layout: no text inside div.separator (the theme splits it into columns). The dimensions and the position were only in the picture.

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Να βρεθεί το εμβαδόν του μπλε εξαγώνου.</div>
```
NEW:
```
<div style="text-align: left;">Να βρεθεί το εμβαδόν του μπλε εξαγώνου.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Βάζουμε το κόκκινο ορθογώνιο με κορυφές $(0,0)$, $(1,0)$, $(1,2)$, $(0,2)$. Το κοινό μέρος κόκκινου και κίτρινου είναι ρόμβος με κορυφές τα $(0,2)$ και $(1,0)$. Αν $t$ είναι η πλευρά του, τότε $t^2=1+(2-t)^2$, άρα $t=\dfrac54$.</p>
<p style="text-align: justify;">Οι άλλες κορυφές του ρόμβου είναι τα $\left(0,\tfrac34\right)$ και $\left(1,\tfrac54\right)$. Ο ρόμβος του πράσινου ορθογωνίου είναι συμμετρικός ως προς την ευθεία $x=\tfrac12$.</p>
<p style="text-align: justify;">Το εξάγωνο έχει επομένως δύο κατακόρυφες πλευρές μήκους $\tfrac54-\tfrac34=\tfrac12$. Οι δύο άλλες κορυφές του είναι στη $x=\tfrac12$, στα ύψη $\tfrac{13}{8}$ και $\tfrac38$, και απέχουν $\tfrac54$. Χωρίζεται σε δύο ίσα τραπέζια με ύψος $\tfrac12$, άρα $$\begin{aligned}E&amp;=2\cdot\frac12\cdot\frac{\tfrac12+\tfrac54}{2}\\ &amp;=\frac78.\end{aligned}$$</p>
</details>

```
Evidence: Layout: no text inside div.separator (the theme splits it into columns). python un7B_calc.py: shapely intersection of the three rectangles: area 0.875, vertices (0, 0.75), (0, 1.25), (0.5, 1.625), (1, 1.25), (1, 0.75), (0.5, 0.375); the same proportions as in the picture.

## TITLE 48: Τρία ορθογώνια 1 × 2 με κοινές διαγώνιες: Το εμβαδόν του μπλε εξαγώνου

## 49 — Pentagon in a hexagon
OLD:
```
alt="Εμβαδόν με χρώμα [2]"
```
NEW:
```
alt="Κανονικό εξάγωνο με τέσσερα τμήματα στο εσωτερικό του και πράσινο πεντάγωνο πάνω από την κάτω πλευρά"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Ένα πεντάγωνο σχεδιάστηκε σε ένα κανονικό εξάγωνο με την ένωση κορυφών του και τομών των τμημάτων που συνδέουν μέσα πλευρών και τμημάτων των πλευρών του εξαγώνου..&nbsp;
```
NEW:
```
Σε κανονικό εξάγωνο ενώνουμε τα μέσα των απέναντι πλαγίων πλευρών, οπότε τα δύο τμήματα τέμνονται στο κέντρο. Χωρίζουμε την πάνω πλευρά σε τρία ίσα μέρη και ενώνουμε κάθε σημείο διαίρεσης με την κορυφή της κάτω πλευράς που βρίσκεται στην ίδια μεριά. Το πράσινο πεντάγωνο έχει κορυφές τα άκρα της κάτω πλευράς, το κέντρο και τα δύο σημεία όπου τέμνονται τα τμήματα.
```
Evidence: The description was not understandable. Read from the picture: top side 1126–1362, points at 1205 and 1284 (thirds); points on the slanted sides at the midpoints.

OLD:
```
Ποιο μέρος της συνολικής επιφάνειας του σχήματος είναι χρωματισμένο;</div>
```
NEW:
```
Ποιο μέρος της συνολικής επιφάνειας του σχήματος είναι χρωματισμένο;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Παίρνουμε πλευρά $1$ και άξονες με αρχή το κέντρο. Η κάτω πλευρά έχει άκρα τα $\left(\pm\tfrac12,-\tfrac{\sqrt3}{2}\right)$ και τα σημεία διαίρεσης της πάνω είναι τα $\left(\pm\tfrac16,\tfrac{\sqrt3}{2}\right)$.</p>
<p style="text-align: justify;">Το ένα τμήμα των μέσων είναι πάνω στην ευθεία $y=\dfrac{x}{\sqrt3}$. Τέμνει το αριστερό τμήμα, από το $\left(-\tfrac12,-\tfrac{\sqrt3}{2}\right)$ στο $\left(-\tfrac16,\tfrac{\sqrt3}{2}\right)$, στο σημείο $\left(-\tfrac38,-\tfrac{\sqrt3}{8}\right)$.</p>
<p style="text-align: justify;">Η οριζόντια ευθεία από αυτό το σημείο χωρίζει το πεντάγωνο σε τρίγωνο με βάση $\tfrac34$ και ύψος $\tfrac{\sqrt3}{8}$ και σε τραπέζιο με βάσεις $\tfrac34$, $1$ και ύψος $\tfrac{3\sqrt3}{8}$. Το εμβαδόν είναι $$\frac{3\sqrt3}{64}+\frac{21\sqrt3}{64}=\frac{3\sqrt3}{8}.$$</p>
<p style="text-align: justify;">Το εξάγωνο έχει εμβαδόν $\dfrac{3\sqrt3}{2}$, άρα χρωματισμένο είναι το $\dfrac14$.</p>
</details>

```
Evidence: python un7B_calc.py: «49 {x: -3/8, y: -sqrt(3)/8}», «49 3*sqrt(3)/8 1/4 0.25».

## TITLE 49: Πράσινο πεντάγωνο στο κάτω μέρος κανονικού εξαγώνου: Ποιο μέρος του καλύπτει;

## NOTES
- 29: the total area is a numerical value; I found no closed form. The original text said that the circles touch «the axes», which do not exist in the picture.
- 26: the embedded Facebook video answers and contains a playable file; I did not check in a browser that it plays without login. The GeoGebra command was checked for syntax only, not run.
- 29, 33, 35, 36, 37, 40, 42, 44, 46, 49: the pictures have a transparent background with black or grey lines and digits; they need a white background (on a dark theme the numbers of #35 and the letters of #44 are lost).
- 43: the picture is only a decorative smiley.
- Other short posts on the spiral of Theodorus stay live outside the batch: 1877652688110079079, 2754112835928446736, 428801487276468996. They overlap with the kept article 7143856856538956145 and could be merged by the owner.

## LABELS
- 25: Τριγωνομετρία | Συναρτήσεις
- 26: Γεωμετρία | Geogebra | Άρρητοι αριθμοί
- 28: Γεωμετρία | Ακολουθίες | Κύκλος
- 29: Γεωμετρία | Κύκλος | εμβαδόν
- 33: Γεωμετρία | Κύκλος | εμβαδόν
- 34: Γεωμετρία | Κύκλος | εμβαδόν
- 35: Γρίφοι | Αριθμογρίφοι | Αριθμητική
- 36: Γεωμετρία | Κύκλος
- 37: Γεωμετρία | Κύκλος | Κανονικά πολύγωνα
- 38: Γεωμετρία | Κύκλος
- 40: Γεωμετρία | Κύκλος | Θεωρήματα
- 42: Γεωμετρία | Κύκλος | Ανάλυση
- 43: Γεωμετρία | Τρίγωνα | Κύκλος
- 44: Γεωμετρία | Κύκλος | Τρίγωνα
- 45: Γεωμετρία | Κύκλος | Μαθηματικοί διαγωνισμοί
- 46: Γεωμετρία | εμβαδόν
- 47: Γεωμετρία | εμβαδόν | Μαθηματικοί διαγωνισμοί
- 48: Γεωμετρία | εμβαδόν
- 49: Γεωμετρία | εμβαδόν | Κανονικά πολύγωνα

## DESC
- 25: Είκοσι κατακόρυφες γραμμές ταλαντώνονται και τα άκρα τους σχηματίζουν ένα ημιτονοειδές κύμα που φαίνεται να ταξιδεύει. Με τον τύπο της καμπύλης.
- 26: Η σπείρα του Θεοδώρου κατασκευάζεται στη GeoGebra με την εντολή IterationList. Με βίντεο και το αποτέλεσμα του Teuffel (1958) για τις υποτείνουσες.
- 28: Από σημείο κύκλου ακτίνας 1 φέρνουμε διαδοχικές κάθετες στις διαμέτρους που τον χωρίζουν σε οκτώ ίσα μέρη. Ζητείται το μήκος της σπείρας.
- 29: Ένας μοναδιαίος κύκλος μικραίνει και περιστρέφεται ξανά και ξανά, ώστε να σχηματιστεί σπείρα. Ζητείται το εμβαδόν των κενών ανάμεσα στους κύκλους.
- 33: Ένας κύκλος εφάπτεται εσωτερικά σε μεγαλύτερο και περιέχει ένα τετράγωνο. Με αποστάσεις 6 cm και 4 cm ζητείται το γαλάζιο εμβαδόν.
- 34: Η Jan Struther περιέγραψε κάθε σχέση ως δύο τεμνόμενους κύκλους. Πότε το κοινό τμήμα έχει εμβαδόν ίσο με το άθροισμα των δύο εξωτερικών;
- 35: Οι αριθμοί 1 έως 8 μπαίνουν σε οκτώ κύκλους και δίνονται τα γινόμενα κάθε γραμμής. Ζητείται το άθροισμα των τριών κάτω κύκλων.
- 36: Τρεις κύκλοι ακτίνας 3 εφάπτονται σε κύκλο ακτίνας 30 και δύο κύκλοι ακτίνας 2 ακουμπούν πάνω τους. Ζητείται η απόσταση των κέντρων τους.
- 37: Πέντε ίσοι κύκλοι έχουν κέντρα στις κορυφές κανονικού πενταγώνου. Ένας έκτος κυλά γύρω τους χωρίς να γλιστρά. Κατά πόσες μοίρες στρέφεται;
- 38: Γύρω από έναν κύκλο τοποθετούνται 36 ίσοι εφαπτόμενοι κύκλοι. Δύο γειτονικά σημεία επαφής και ένα σημείο του κύκλου ορίζουν τη ζητούμενη γωνία.
- 40: Έξι κύκλοι σε κλειστή αλυσίδα εφάπτονται όλοι σε έναν έβδομο. Ποια ιδιότητα έχουν τα έξι σημεία επαφής πάνω του; Με απόδειξη.
- 42: Σε ισοσκελές τρίγωνο τοποθετούνται N εφαπτόμενοι κύκλοι ο ένας πάνω στον άλλο. Ζητείται η γωνία κορυφής που μεγιστοποιεί τον λόγο των εμβαδών.
- 43: Ένα τρίγωνο καλύπτεται από 25 κύκλους ακτίνας 1. Να αποδειχθεί ότι μπορεί να καλυφθεί και από 100 κύκλους διαμέτρου 1. Με απόδειξη.
- 44: Τα κέντρα δύο κύκλων με ακτίνες 6 και 10 και ένα σημείο E σχηματίζουν ισόπλευρο τρίγωνο. Ζητείται η τιμή μιας παράστασης με τρία μήκη.
- 45: Δύο κύκλοι ακτίνας 1 και δύο ακτίνας 4 εφάπτονται εσωτερικά σε μεγαλύτερο κύκλο. Ζητείται ο κύκλος που εφάπτεται εξωτερικά και στους τέσσερις.
- 46: Ένα ισόπλευρο εξάγωνο έχει τρεις μη γειτονικές οξείες γωνίες 30° και εμβαδόν √3 τ.μ. Ζητείται η περίμετρός του.
- 47: Ένα εξάγωνο έχει όλες τις πλευρές ίσες με 1 και γωνίες 90°, 120°, 150°, 90°, 120°, 150° με αυτή τη σειρά. Ζητείται το εμβαδόν του.
- 48: Τρία ίσα ορθογώνια 1 × 2 επικαλύπτονται, με κοινές διαγώνιες ανά δύο. Το κοινό τους μέρος είναι ένα μπλε εξάγωνο. Ποιο είναι το εμβαδόν του;
- 49: Μέσα σε κανονικό εξάγωνο τέσσερα τμήματα ορίζουν ένα πράσινο πεντάγωνο πάνω από την κάτω πλευρά. Τι μέρος του εξαγώνου είναι χρωματισμένο;
