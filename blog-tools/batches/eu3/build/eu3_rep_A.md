# eu3 group A: posts 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 25, 26, 31, 38, 45

## 2 — Πρόβλημα της Βασιλείας: Η δεύτερη απόδειξη του Euler με το ολοκλήρωμα του arcsin
OLD:
```
Εικόνα 6"/></a></div>
</article>
```
NEW:
```
Εικόνα 6"/></a></div>
<p>Οι έξι καρτέλες παρουσιάζουν τη <strong>δεύτερη απόδειξη</strong> του Euler για το πρόβλημα της Βασιλείας, δηλαδή για το άθροισμα</p>
<div>\[\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{\pi^2}{6}.\]</div>
<p>Ο Euler την έγραψε το 1741 και δημοσιεύτηκε το 1743, σε ένα λιγότερο γνωστό γαλλόφωνο περιοδικό. Η ιδέα είναι να υπολογιστεί το ίδιο ολοκλήρωμα με δύο τρόπους.</p>
<p><strong>1. Απευθείας.</strong> Επειδή \((\arcsin x)'=\dfrac{1}{\sqrt{1-x^2}}\), είναι</p>
<div>\[\int_0^1\frac{\arcsin x}{\sqrt{1-x^2}}\,dx=\left[\frac{(\arcsin x)^2}{2}\right]_0^1=\frac{\pi^2}{8}.\]</div>
<p><strong>2. Με σειρά.</strong> Από το διωνυμικό ανάπτυγμα του \(\dfrac{1}{\sqrt{1-x^2}}\) προκύπτει με ολοκλήρωση όρο προς όρο</p>
<div>\[\arcsin x=\sum_{k=0}^{\infty}\frac{1\cdot3\cdots(2k-1)}{2\cdot4\cdots(2k)}\cdot\frac{x^{2k+1}}{2k+1}.\]</div>
<p>Για κάθε \(k\) ισχύει επίσης (με ολοκλήρωση κατά παράγοντες)</p>
<div>\[\int_0^1\frac{x^{2k+1}}{\sqrt{1-x^2}}\,dx=\frac{2\cdot4\cdots(2k)}{3\cdot5\cdots(2k+1)}.\]</div>
<p>Όταν πολλαπλασιάσουμε, όλοι οι παράγοντες απλοποιούνται και μένει μόνο το \(\dfrac{1}{(2k+1)^2}\). Άρα</p>
<div>\[\begin{aligned}\frac{\pi^2}{8}&=\sum_{k=0}^{\infty}\frac{1}{(2k+1)^2}\\ &=1+\frac{1}{3^2}+\frac{1}{5^2}+\cdots\end{aligned}\]</div>
<p><strong>3. Από τους περιττούς σε όλους.</strong> Οι άρτιοι όροι δίνουν το ένα τέταρτο του συνολικού αθροίσματος \(S\), γιατί \(\dfrac{1}{(2n)^2}=\dfrac14\cdot\dfrac{1}{n^2}\). Επομένως</p>
<div>\[\begin{aligned}S&=\frac{S}{4}+\frac{\pi^2}{8},\\ S&=\frac43\cdot\frac{\pi^2}{8}=\frac{\pi^2}{6}.\end{aligned}\]</div>
<p>Το μόνο βήμα που χρειάζεται επιπλέον αιτιολόγηση είναι η εναλλαγή σειράς και ολοκληρώματος. Σήμερα καλύπτεται, για παράδειγμα, από το θεώρημα μονότονης σύγκλισης του Beppo Levi (1906), αφού όλοι οι όροι είναι μη αρνητικοί.</p>
</article>
```
Evidence: The post had only six English cards; the Greek text states what they show. All six cards read. eu3A_calc.py: the integral formula and the product 1/(2k+1)² hold for k=0..5 to 20 digits; π²/8 = 1.23370055013617 = Σ1/(2k+1)². Dates: Sandifer, How Euler Did It (via WebSearch): «in 1741, he wrote a seldom-read paper in French, published in a rather obscure literary journal»; E63, Journal littéraire d’Allemagne, de Suisse et du Nord 2:1 (1743) 115–127.

## 3 — Γωνίες Euler (yaw, pitch, roll): Τι σημαίνουν και τι είναι το gimbal lock
OLD:
```
<strong data-end="197" data-start="191">3D</strong> ως προς
```
NEW:
```
<strong data-end="197" data-start="191">τρισδιάστατο χώρο</strong> ως προς
```
Evidence: Language: «στο 3D» → Greek (the article «στο» becomes «στον» in the next edit).

OLD:
```
άκαμπτου σώματος</strong> στο 
```
NEW:
```
άκαμπτου σώματος</strong> στον 
```
Evidence: See above.

OLD:
```
διαφορετικά τριάδες
```
NEW:
```
διαφορετικές τριάδες
```
Evidence: Grammar.

OLD:
```
 σε ειδικές στάσεις.</p>
```
NEW:
```
 σε ειδικές στάσεις.</p>
<p style="text-align: justify;"><strong>Τι είναι το gimbal lock;</strong> Με τη σειρά ZYX, όταν το pitch γίνει \(90^\circ\) (η μύτη του αεροπλάνου κοιτά κατακόρυφα), το yaw και το roll περιστρέφουν γύρω από την ίδια ευθεία. Ο προσανατολισμός εξαρτάται τότε μόνο από τη διαφορά των δύο γωνιών. Χάνεται έτσι ένας βαθμός ελευθερίας και άπειρες τριάδες περιγράφουν την ίδια στάση.</p>
<p style="text-align: justify;"><strong>Για την ονομασία:</strong> οι «κλασικές» γωνίες Euler στρέφουν δύο φορές γύρω από τον ίδιο άξονα, π.χ. z–x–z. Η τριάδα yaw, pitch, roll χρησιμοποιεί τρεις διαφορετικούς άξονες και λέγεται ακριβέστερα <strong>γωνίες Tait–Bryan</strong>. Στην πράξη και οι δύο οικογένειες ονομάζονται συχνά γωνίες Euler. Στην εικόνα οι γωνίες σημειώνονται με φ (yaw), θ (pitch) και ζ (roll).</p>
```
Evidence: Wikipedia raw «Euler angles»: «Tait–Bryan angles … yaw, pitch, and roll. Sometimes, both kinds of sequences are called "Euler angles". In that case, the sequences of the first group are called proper or classic Euler angles». eu3A_calc.py (sympy): Rz(y)·Ry(π/2)·Rx(r) = [[0, sin(r−y), cos(r−y)], [0, cos(r−y), −sin(r−y)], [−1,0,0]], a function of r−y only. Image 03_00: Yaw(φ), Pitch(θ), Roll(ζ).

## 4 — Αθροίσματα Euler: Απόδειξη της ταυτότητας ανάκλασης με ζ(p)ζ(q) + ζ(p+q)
OLD:
```
<div style="text-align: justify;">Using <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+generating+functions&amp;bbid=7136655045781905113&amp;bpid=4191418856020502444" target="_blank">generating functions</a> and a simple <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+change+of+variables&amp;bbid=7136655045781905113&amp;bpid=4191418856020502444" target="_blank">change of variables</a>, we derive a clean <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+reflection+identity&amp;bbid=7136655045781905113&amp;bpid=4191418856020502444" target="_blank">reflection identity</a> for <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+Euler+sums&amp;bbid=7136655045781905113&amp;bpid=4191418856020502444" target="_blank">Euler sums</a> built from <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+generalized+harmonic+numbers&amp;bbid=7136655045781905113&amp;bpid=4191418856020502444" target="_blank">generalized harmonic numbers</a>. The proof is short and hinges on symmetry in a <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+double-sum&amp;bbid=7136655045781905113&amp;bpid=4191418856020502444" target="_blank">double-sum</a>/<a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+Beta-integral&amp;bbid=7136655045781905113&amp;bpid=4191418856020502444" target="_blank">Beta-integral</a> argument.</div>
```
NEW:
```
<div style="text-align: justify;"><p>Οι <strong>γενικευμένοι αρμονικοί αριθμοί</strong> ορίζονται ως \(H_n^{(p)}=1+\dfrac{1}{2^p}+\cdots+\dfrac{1}{n^p}\), ενώ \(\zeta(p)=\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^p}\). Για ακεραίους \(p,q\geq2\) ισχύει η <strong>ταυτότητα ανάκλασης</strong> για τα αθροίσματα Euler:</p>
<div>\[\begin{aligned}\sum_{n=1}^{\infty}\frac{H_n^{(p)}}{n^q}+\sum_{n=1}^{\infty}\frac{H_n^{(q)}}{n^p}\\ =\zeta(p)\,\zeta(q)+\zeta(p+q).\end{aligned}\]</div>
<p><strong>Η ιδέα της απόδειξης.</strong> Το γινόμενο \(\zeta(p)\,\zeta(q)\) είναι το διπλό άθροισμα των \(\dfrac{1}{n^p m^q}\) για όλα τα ζεύγη \((n,m)\). Το πρώτο άθροισμα της ταυτότητας μαζεύει τα ζεύγη με \(n\leq m\) και το δεύτερο τα ζεύγη με \(m\leq n\). Μαζί καλύπτουν όλα τα ζεύγη, αλλά τη διαγώνιο \(n=m\) τη μετρούν δύο φορές. Αυτός είναι ο επιπλέον όρος \(\zeta(p+q)\). Η εικόνα γράφει τα ίδια βήματα αναλυτικά.</p>
<p><strong>Παράδειγμα.</strong> Για \(p=q=2\), με \(\zeta(2)=\dfrac{\pi^2}{6}\) και \(\zeta(4)=\dfrac{\pi^4}{90}\), παίρνουμε</p>
<div>\[\begin{aligned}\sum_{n=1}^{\infty}\frac{H_n^{(2)}}{n^2}&=\frac{\zeta(2)^2+\zeta(4)}{2}\\ &=\frac{7\pi^4}{360}\approx1{,}89407.\end{aligned}\]</div></div>
```
Evidence: English intro (with automatic Google links) → Greek. It also described the proof wrongly: the picture uses no generating functions, no change of variables and no Beta integral, only the split of the double sum into n=m, m&lt;n, n&lt;m (every line of 04_00 checked). OLD is long because the whole paragraph is one tangle of links. eu3A_calc.py: p,q=3,4: both sides 2.30936339; 2,3: partial sum 3.014172 → 3.014232; 7π⁴/360 = 1.89406565899. The condition p,q≥2 is needed for ζ(p), ζ(q) to converge.

OLD:
```
alt="The Reflection Identity for Euler Sums: A Short Proof"
```
NEW:
```
alt="Η απόδειξη της ταυτότητας ανάκλασης για τα αθροίσματα Euler, γραμμένη βήμα βήμα σε μαύρο πίνακα"
```
Evidence: Greek alt.

OLD:
```
<a href="https://x.com/ChetuyaGamma">
```
NEW:
```
Πηγή: <a href="https://x.com/ChetuyaGamma">
```
Evidence: Label for the credit; the link answers 200.

## 5 — Δίσκος του Euler σε κινούμενο σχήμα: Πώς αλλάζει η ταχύτητα όσο γέρνει
OLD:
```
1790442022636.gif" /></a></div>
```
NEW:
```
1790442022636.gif" alt="Κινούμενο σχήμα: δίσκος του Euler που γέρνει από 55° σε 3° και γράφημα του λόγου Ω/Ω₀ ως προς τη γωνία α" /></a></div>
<p>Το κινούμενο σχήμα δείχνει τον δίσκο να γέρνει. Το \(\alpha\) είναι η γωνία του με το τραπέζι και το \(\Omega\) η ταχύτητα με την οποία τρέχει κυκλικά το σημείο επαφής. Στην αρχή \(\alpha=55^\circ\) και η ταχύτητα είναι \(\Omega_0\). Στο τέλος \(\alpha=3^\circ\) και η ταχύτητα έχει γίνει σχεδόν τετραπλάσια: \(\Omega\approx3{,}96\,\Omega_0\).</p>
```
Evidence: The animation (990 frames, viewed in steps) carried the only data of the post and was not explained. It shows α=55.0°, 47.0°, 37.1°, 26.6°, 14.9°, 3.0° with Ω/Ω₀ = 1.00, 1.06, 1.16, 1.35, 1.78, 3.96. eu3A_calc.py: √(sin55°/sin α) = 1.058, 1.165, 1.353, 1.785, 3.956.

OLD:
```
ενώ ταυτόχρονα ο ρυθμός με τον οποίο μεταβάλλεται ο προσανατολισμός του αυξάνεται.
</p>
```
NEW:
```
ενώ ταυτόχρονα ο ρυθμός με τον οποίο μεταβάλλεται ο προσανατολισμός του αυξάνεται.
</p>
<p style="margin-bottom: 0px;">Για δίσκο που κυλά χωρίς να ολισθαίνει και με το κέντρο του σχεδόν ακίνητο, η ταχύτητα είναι ανάλογη του \(\dfrac{1}{\sqrt{\sin\alpha}}\), ενώ η συνολική ενέργεια είναι ανάλογη του \(\sin\alpha\). Στο κινούμενο σχήμα, από τις \(55^\circ\) ως τις \(3^\circ\), μένει περίπου το \(6{,}4\%\) της αρχικής ενέργειας.</p>
```
Evidence: Wikipedia raw «Euler’s Disk»: Ω = √(g/(ak))·√(1/sin α), total angular velocity ω = −√(g sin α/(ak)). Potential energy Mga·sin α plus kinetic ½kMa²ω² = ½Mga·sin α, i.e. total ∝ sin α. eu3A_calc.py: sin3°/sin55° = 0.06389.

## 6 — Γιατί η μπάλα ποδοσφαίρου έχει 12 πεντάγωνα; Απόδειξη με τον τύπο του Euler
OLD:
```
Πόσο καλά ξέρετε την μπάλα που παίζετε;
```
NEW:
```
Πόσο καλά ξέρετε την μπάλα με την οποία παίζετε;
```
Evidence: Grammar.

OLD:
```
Η επιφάνεια μιας τυπικής μπάλας ποδοσφαίρου αποτελεί ένα θαύμα γεωμετρίας, καλυμμένη από ακριβώς $20$ εξάγωνα και $12$ πεντάγωνα.
```
NEW:
```
Η επιφάνεια της κλασικής μπάλας ποδοσφαίρου αποτελείται από $20$ εξάγωνα και $12$ πεντάγωνα.
```
Evidence: Not every ball: Wikipedia raw «Ball (association football)»: «many different designs of balls exist»; picture caption «4-panel Adidas Trionda». The 32-panel ball has 12 pentagons and 20 hexagons (same article).

OLD:
```
Πόσο περίεργο ακούγεται αυτό; Αλλά γιατί
```
NEW:
```
Γιατί όμως
```
Evidence: Filler.

OLD:
```
Από τα δεδομένα της μπάλα ποδοσφαίρου
```
NEW:
```
Από τα δεδομένα της μπάλας ποδοσφαίρου
```
Evidence: Grammar.

OLD:
```
<div style="text-align: center;">.........</div>
```
NEW:
```
<div style="text-align: justify;">Πολλαπλασιάζουμε με $6$ (οι δύο πρώτοι όροι δίνουν $2-3=-1$ φορά το $5P+6H$):</div><div style="text-align: center;">$-(5P+6H)+6P+6H=12$</div>
```
Evidence: Dots replaced with the missing step; 2(5P+6H)−3(5P+6H) = −(5P+6H); 10P+12H−15P−18H+6P+6H = P (sympy), and the next line −5P−6H+6P+6H=12 follows.

OLD:
```
πρέπει να είναι $12$ για να ικανοποιείται η χαρακτηριστική του Euler για την μπάλα ποδοσφαίρου!&nbsp;</div>
```
NEW:
```
πρέπει να είναι $12$, <strong>όσα κι αν είναι τα εξάγωνα</strong>.</div>
<div style="text-align: justify;"><strong>Και γιατί 20 εξάγωνα;</strong> Αυτό δεν βγαίνει μόνο από τον τύπο του Euler. Στην κλασική μπάλα κάθε πεντάγωνο έχει γύρω του $5$ εξάγωνα και κάθε εξάγωνο αγγίζει $3$ πεντάγωνα. Μετράμε τις κοινές πλευρές με δύο τρόπους: $5P=3H$. Άρα $H=\dfrac{5\cdot12}{3}=20$.</div>
```
Evidence: The post stated 20 hexagons without saying that Euler’s formula leaves H free. eu3A_calc.py (sympy solve): with 5P=3H the system gives P=12, H=20.

## 8 — Τι είναι το ελληνολατινικό τετράγωνο; Ορισμός και παράδειγμα 5×5
OLD:
```
$<em data-end="462" data-start="455">n × n$</em>
```
NEW:
```
$n\times n$
```
Evidence: Broken: an &lt;em&gt; tag opened inside the dollar signs, so the formula was not rendered.

OLD:
```
ονόμασε αυτά τα τετράγωνα "Ελληνο-Λατινικά", επειδή συχνά χρησιμοποιούσε γράμματα από το ελληνικό αλφάβητο στο ένα τετράγωνο και γράμματα από το λατινικό στο άλλο.
```
NEW:
```
μελέτησε τέτοια τετράγωνα γράφοντας το ένα με λατινικά και το άλλο με ελληνικά γράμματα. Από εκεί προέρχεται και το όνομα «ελληνολατινικά».
```
Evidence: The source supports the origin of the name, not that Euler gave it: Wikipedia raw «Mutually orthogonal Latin squares»: «the first n lower-case letters from the Greek alphabet—hence the name Graeco–Latin square».

OLD:
```
Το τετράγωνο είναι αποτέλεσμα της υπέρθεσης δύο ορθογώνιων λατινικών τετραγώνων.</p></li></ul>
```
NEW:
```
Το τετράγωνο είναι αποτέλεσμα της υπέρθεσης δύο ορθογώνιων λατινικών τετραγώνων.</p></li></ul>
<p style="text-align: justify;"><strong>Για ποιες διαστάσεις υπάρχουν;</strong> Για κάθε \(n\geq3\) εκτός από το \(n=6\). Για \(n=2\) δεν υπάρχει κανένα. Η περίπτωση \(n=6\) είναι το γνωστό πρόβλημα των 36 αξιωματικών: ο Euler δεν βρήκε λύση και ο Gaston Tarry απέδειξε γύρω στο 1900 ότι δεν υπάρχει.</p>
```
Evidence: eu3A_calc.py: all 25 pairs of the picture are different and each letter appears once in every row and column (GL5 True). Same article: «Graeco–Latin squares exist for all orders n &gt; 1 except n = 2, 6»; «confirmed in 1901 by Gaston Tarry» (paper 1900–1901).

## 10 — Σταθμοί στην ιστορία των μαθηματικών: Από τον Πυθαγόρα ως τον Euler
OLD:
```
Εισήγαγε την ιδέα ότι οι αριθμοί δεν είναι απλώς εργαλεία μέτρησης, 
```
NEW:
```
Στον ίδιο και στους μαθητές του αποδίδεται η ιδέα ότι οι αριθμοί δεν είναι απλώς εργαλεία μέτρησης, 
```
Evidence: Nothing written by Pythagoras survives; attribution softened.

OLD:
```
αλλά <strong>δομικά στοιχεία της πραγματικότητας</strong>.

```
NEW:
```
αλλά <strong>δομικά στοιχεία της πραγματικότητας</strong>. Το θεώρημα που φέρει το όνομά του 
ήταν γνωστό ως αριθμητική σχέση πολύ νωρίτερα, στους Βαβυλωνίους.

```
Evidence: Wikipedia raw «Pythagoreanism», caption: «The Plimpton 322 tablet records Pythagorean triples from Babylonian times».

OLD:
```
εισήγαγε το αξιωματικό σύστημα: 
```
NEW:
```
οργάνωσε τη γεωμετρία σε αξιωματικό σύστημα: 
```
Evidence: Overclaim softened: «introduced».

OLD:
```
απειροπλησίαστες διαδικασίες
```
NEW:
```
διαδικασίες διαδοχικών προσεγγίσεων (μέθοδος της εξάντλησης)
```
Evidence: «απειροπλησίαστες» is not a word; the English version has «limiting processes».

OLD:
```
<h4>Αρυαμπάτα</h4>
```
NEW:
```
<h4>Αρυαμπάτα (476–550 μ.Χ.)</h4>
```
Evidence: Wikipedia raw «Aryabhata»: «Indian mathematician-astronomer (476–550)».

OLD:
```
Στην Ινδία αναπτύχθηκαν η δεκαδική αναπαράσταση, η τριγωνομετρία 
και αλγοριθμικές μέθοδοι που μεταφέρθηκαν αργότερα στην Ευρώπη.
```
NEW:
```
Στο έργο του υπάρχουν το θεσιακό σύστημα γραφής των αριθμών και ένας πίνακας ημιτόνων. 
Οι ινδικές μέθοδοι πέρασαν αργότερα στον αραβικό κόσμο και στην Ευρώπη.
```
Evidence: The paragraph said nothing about Aryabhata. Same article: «The place-value system … was clearly in place in his work»; «There is also a table of sines»; «When Arabic writers translated his works from Sanskrit into Arabic».

OLD:
```
επιτρέπουν τη μαθηματική περιγραφή της κίνησης.
```
NEW:
```
επιτρέπουν τη μαθηματική περιγραφή της κίνησης. Τον ανέπτυξε την ίδια περίοδο και ο Leibniz.
```
Evidence: MacTutor, The rise of calculus: compares the notations of Newton and Leibniz; «By 1675 Leibniz had settled on the notation».

OLD:
```
και καθιέρωσε τη σύγχρονη σημειογραφία.
```
NEW:
```
και καθιέρωσε μεγάλο μέρος της σύγχρονης σημειογραφίας. Η παρακάτω ταυτότητα είναι άμεση συνέπεια του τύπου του, αν και ίσως δεν την έγραψε ποτέ ο ίδιος σε αυτή τη μορφή.
```
Evidence: Wikipedia «Euler’s identity»: «it is questionable whether the particular concept of linking five fundamental constants in a compact form can be attributed to Euler himself, as he may never have expressed it».

OLD:
```
Introduced the idea that numbers
```
NEW:
```
He and his followers are credited with the idea that numbers
```
Evidence: English parallel.

OLD:
```
Established the axiomatic method, defining mathematics as a logical system.
```
NEW:
```
Organized geometry as an axiomatic system in the <em>Elements</em>.
```
Evidence: English parallel.

OLD:
```
Unified mathematics and physics through calculus.
```
NEW:
```
Described motion mathematically with calculus, which Leibniz developed in the same period.
```
Evidence: English parallel.

OLD:
```
Standardized notation and
```
NEW:
```
Standardized much of modern notation and
```
Evidence: English parallel.

## 11 — Διάγραμμα Venn ή διάγραμμα Euler: Ποια είναι η διαφορά;
OLD:
```
alt="Funny Euler-style diagram with three overlapping circles and a tiny central circle for specialised knowledge"
```
NEW:
```
alt="Διάγραμμα Euler: δύο κύκλοι, 1 και 2, που τέμνονται και ένας μικρός κύκλος 3 μέσα στην τομή τους"
```
Evidence: Greek alt; the picture has two overlapping circles and a small one inside the common part, not three overlapping circles.

OLD:
```
    Η εικόνα εδώ είναι <strong>διάγραμμα Euler</strong>, όχι Venn —
```
NEW:
```
    Στην εικόνα: (1) όσοι ξέρουν τι είναι το διάγραμμα Venn, (2) όσοι ξέρουν τι είναι το διάγραμμα Euler,
    (3) όσοι ξέρουν τη διαφορά.
  </p>
  <p>
    Η εικόνα είναι <strong>διάγραμμα Euler</strong>, όχι Venn —
```
Evidence: The English caption of the picture, translated; without it the joke at the end is not understood.

OLD:
```
    υπάρχει μόνο εκεί όπου (1) και (2) τέμνονται πραγματικά.

```
NEW:
```
    περιέχεται ολόκληρο στην τομή των (1) και (2).
    Ένα διάγραμμα Venn με τρία σύνολα θα είχε \(2^3=8\) περιοχές, μαζί με την εξωτερική. Εδώ υπάρχουν μόνο 5.

```
Evidence: Wikipedia raw «Euler diagram»: «A Venn diagram must contain all 2^n logically possible zones of overlap between its n curves». Counted in the picture: outside, only 1, only 2, the common part without 3, and 3 = 5.

OLD:
```
    Λίγοι ξέρουν τη διαφορά!
  </p>
```
NEW:
```
    Λίγοι ξέρουν τη διαφορά!
  </p>
  <p>
    <strong>Λίγη ιστορία:</strong> ο Euler χρησιμοποίησε τους κύκλους στα <em>Γράμματα σε μια Γερμανίδα πριγκίπισσα</em>,
    για να ελέγχει συλλογισμούς. Δεν ήταν όμως ο πρώτος: παρόμοια σχήματα υπάρχουν ήδη στον 17ο αιώνα, π.χ. στον Leibniz.
    Ο John Venn παρουσίασε τα δικά του διαγράμματα τον 19ο αιώνα.
  </p>
```
Evidence: Same article: «he is only the namesake, not the inventor»; «Letters to a German Princess … syllogistics»; «Sturm (1635–1703) and Leibniz (1646–1716), used circles or lines»; Venn (1834–1923), Symbolic Logic 1881.

## 12 — Οι 36 αξιωματικοί του Euler: Γιατί δεν υπάρχει λύση και τι είναι η κβαντική εκδοχή
OLD:
```
κβανική υπέρθεση
```
NEW:
```
κβαντική υπέρθεση
```
Evidence: Typo in alt.

OLD:
```
<h3 style="color: #263238; font-family: Arial, sans-serif; font-size: 17px;"><div class="separator"
```
NEW:
```
<div class="separator"
```
Evidence: Markup: the picture block stood inside the h3.

OLD:
```
</a></div>Τι σχέση έχει το πρόβλημα
```
NEW:
```
</a></div>
<h3 style="color: #263238; font-family: Arial, sans-serif; font-size: 17px;">Τι σχέση έχει το πρόβλημα
```
Evidence: Second half of the same repair.

OLD:
```
alt="♟️ Οι 36 αξιωματικοί του Euler"
```
NEW:
```
alt="Πίνακας 6×6 όπου έχουν συμπληρωθεί μόνο εννέα κελιά, πάνω αριστερά, με τρεις φιγούρες σε τρία χρώματα· στα υπόλοιπα υπάρχουν ερωτηματικά"
```
Evidence: Alt describes image 12_01.

OLD:
```
έθεσε ένα φαινομενικά απλό ερώτημα:
```
NEW:
```
έθεσε ένα φαινομενικά απλό ερώτημα, σε εργασία που γράφτηκε το 1779 και δημοσιεύτηκε το 1782:
```
Evidence: Dates were missing although the sources speak of a «243-year-old» puzzle. Wikipedia «Mutually orthogonal Latin squares», note: Euler’s work «written in 1779», «published in 1782».

OLD:
```
αντίστοιχες διατάξεις για άλλες διαστάσεις, αλλά όχι για \(6\times6\).
```
NEW:
```
αντίστοιχες διατάξεις όταν το \(n\) είναι περιττός ή πολλαπλάσιο του 4, αλλά όχι για \(2\times2\) ή \(6\times6\).
```
Evidence: Same article: «he demonstrated methods for constructing Graeco–Latin squares where n is odd or a multiple of 4».

OLD:
```
Υποψιάστηκε ότι μια τέτοια διάταξη ήταν αδύνατη.
```
NEW:
```
Υποψιάστηκε ότι η διάταξη είναι αδύνατη, και μάλιστα για κάθε \(n=2,6,10,14,\ldots\).
```
Evidence: Same article: «he conjectured that none exist for any oddly even number n ≡ 2 (mod 4)»; the post later mentions «the more general conjecture» without having stated it.

OLD:
```
εμφανίζεται ο περίφημος <strong>χρυσός αριθμός</strong>:
```
NEW:
```
εμφανίζεται ο περίφημος <strong>χρυσός αριθμός</strong>, ως λόγος δύο από αυτούς:
```
Evidence: Quanta Magazine: «the ratio of the coefficients that the algorithm landed on was Φ, or 1.618…, the famous golden ratio».

OLD:
```
Μπορείτε να χρησιμοποιήσετε τρία χρώματα για τα συντάγματα και τρία διαφορετικά σύμβολα για τους βαθμούς.</p>
```
NEW:
```
Μπορείτε να χρησιμοποιήσετε τρία χρώματα για τα συντάγματα και τρία διαφορετικά σύμβολα για τους βαθμούς.</p>
<details><summary>Μία λύση</summary>
<p>Με συντάγματα Α, Β, Γ και βαθμούς 1, 2, 3:</p>
<p style="text-align: center;">Α1 &nbsp; Β2 &nbsp; Γ3<br />Β3 &nbsp; Γ1 &nbsp; Α2<br />Γ2 &nbsp; Α3 &nbsp; Β1</p>
<p>Και τα εννέα ζεύγη είναι διαφορετικά. Μια λύση με φιγούρες υπάρχει και στην πάνω αριστερή γωνία του πίνακα της εικόνας.</p>
</details>
```
Evidence: Unanswered challenge → answer. eu3A_calc.py: GL3 True; the 3×3 corner of image 12_01 is also a valid solution (pic3 True).

## 13 — Tonnetz του Euler: Πώς οι νότες και οι συγχορδίες γίνονται πλέγμα τριγώνων
OLD:
```
ως τρόπος να αποτυπωθούν γεωμετρικά οι σχέσεις μεταξύ των νοτών, των τριάδων και των τονικοτήτων.
```
NEW:
```
στο έργο του <em>Tentamen novae theoriae musicae</em>. Το αρχικό διάγραμμα συνέδεε νότες που απέχουν <strong>καθαρή πέμπτη</strong> ή <strong>μεγάλη τρίτη</strong>.
```
Evidence: The triads and keys belong to later theory. Wikipedia «Tonnetz» (WebFetch): first appeared in Euler’s 1739 Tentamen; the diagram shows perfect fifths and major thirds («at the top of the image is the note F», C a fifth and A a major third above).

OLD:
```
, κάθε κορυφή αντιπροσωπεύει μια νότα, ενώ κάθε τρίγωνο
```
NEW:
```
, όπως σχεδιάζεται σήμερα, κάθε κορυφή αντιπροσωπεύει μια νότα, ενώ κάθε τρίγωνο
```
Evidence: The triangles are the modern form (minor thirds added). Wikipedia «Neo-Riemannian theory»: notes are linked if they are a minor third, major third or perfect fifth apart; triads appear as triangles.

OLD:
```
 ανέπτυξαν περαιτέρω το Tonnetz, μετατρέποντάς το
```
NEW:
```
 (ο μουσικολόγος Hugo Riemann, όχι ο μαθηματικός Bernhard Riemann) ανέπτυξαν περαιτέρω το Tonnetz, μετατρέποντάς το
```
Evidence: Risk of confusion on a mathematics blog. Wikipedia: «influential musicologist Hugo Riemann»; Hugo Riemann (1849–1919).

OLD:
```
νεο-Ριμαννική θεωρία
```
NEW:
```
νεοριμανική θεωρία
```
Evidence: Spelling.

OLD:
```
αποκαλύπτοντας τη μαθηματική λογική πίσω από την αρμονία.</p>
```
NEW:
```
αποκαλύπτοντας τη μαθηματική λογική πίσω από την αρμονία.</p>
<p><strong>Ένα παράδειγμα στην εικόνα.</strong> Το έντονο κόκκινο τρίγωνο είναι η Ντο μείζονα (C–E–G) και το έντονο μπλε δίπλα του η Λα ελάσσονα (A–C–E). Έχουν κοινή πλευρά, τις νότες C και E. Για να περάσουμε από τη μία συγχορδία στην άλλη αλλάζει μόνο μία νότα: το G γίνεται A.</p>
<p>Αν θεωρήσουμε ίδιες τις νότες που έχουν δύο ονόματα (π.χ. G♯ και A♭), το πλέγμα επαναλαμβάνεται και τυλίγεται σε <strong>τόρο</strong> με 12 κορυφές, μία για κάθε νότα, και 24 τρίγωνα, ένα για κάθε μείζονα και ελάσσονα συγχορδία.</p>
```
Evidence: Image 13_00: red triangle C–E–G and blue triangle A–C–E share the edge C–E. Wikipedia «Neo-Riemannian theory»: R «C major to A minor: G to A»; the torus has 12 nodes (pitches) and 24 triangles (triads). Count: 12 major + 12 minor = 24; V−E+F = 12−36+24 = 0, as for a torus.

## 14 — Χαρακτηριστική Euler V − E + F: Τι μπορεί να μας πει για το σχήμα της Γης;
OLD:
```
Η απάντηση είναι: Ναι — χάρη στα μαθηματικά του
```
NEW:
```
Μέχρι ενός σημείου, ναι, με τη βοήθεια του
```
Evidence: The original claim (a proof) is too strong; see the edit on the experiment below.

OLD:
```
που μας αποκαλύπτει τη μορφή της επιφάνειας που πατάμε, απλώς και μόνο με σχοινιά, σημεία και λίγη σκέψη.
```
NEW:
```
που ξεχωρίζει, για παράδειγμα, μια σφαίρα από έναν τόρο (το «ντόνατ»). Χρειάζεται όμως ένα δίκτυο σημείων και γραμμών που να καλύπτει <strong>ολόκληρη</strong> την επιφάνεια.
```
Evidence: See below: a local net gives no information.

OLD:
```
Πείραμα με σχοινιά στην αυλή
```
NEW:
```
Ένα πείραμα με σχοινιά: Τι δείχνει και τι όχι
```
Evidence: Heading follows the corrected text.

OLD:
```
Μπορείτε να δοκιμάσετε μια απλή <strong data-end="2304" data-start="2281">τοπολογική απόδειξη</strong> της σφαιρικής Γης στην αυλή σας!
```
NEW:
```
Ας φανταστούμε ένα δίκτυο από ανθρώπους και σχοινιά που απλώνεται πάνω σε <strong>ολόκληρη τη Γη</strong>.
```
Evidence: The back-yard experiment proves nothing: the count of a connected net that covers only a small patch is the same on every surface.

OLD:
```
Συγκεντρώστε άτομα
```
NEW:
```
Τοποθετούμε άτομα
```
Evidence: Follows the thought experiment.

OLD:
```
Δέστε σχοινιά
```
NEW:
```
Δένουμε σχοινιά
```
Evidence: Same.

OLD:
```
μεταξύ τους για να φτιάξετε ένα πλέγμα
```
NEW:
```
μεταξύ τους για να φτιάξουμε ένα πλέγμα
```
Evidence: Same.

OLD:
```
Μετρήστε πόσες περιοχές
```
NEW:
```
Μετράμε πόσες περιοχές
```
Evidence: Same.

OLD:
```
Έπειτα, υπολογίστε:
```
NEW:
```
Έπειτα υπολογίζουμε:
```
Evidence: Same.

OLD:
```
Αν το αποτέλεσμα είναι <strong data-end="2673" data-start="2668">2</strong>, τότε η επιφάνεια που βρίσκεστε είναι τοπολογικά μια σφαίρα. Αν όχι, ίσως κάτι δεν μετρήσατε σωστά – ή ίσως βρίσκεστε σε επιφάνεια με... τοπολογικές εκπλήξεις!
```
NEW:
```
Αν το δίκτυο καλύπτει όλη την επιφάνεια και κάθε περιοχή είναι ένα απλό «μπάλωμα» χωρίς τρύπες, το αποτέλεσμα <strong>2</strong> σημαίνει ότι η επιφάνεια είναι τοπολογικά σφαίρα.</p>
<p style="text-align: justify;"><strong>Σε μια αυλή δεν γίνεται.</strong> Ένα συνεκτικό πλέγμα σε ένα μικρό κομμάτι εδάφους δίνει πάντα το ίδιο αποτέλεσμα, είτε βρισκόμαστε σε σφαίρα είτε σε τόρο: \(V-E+F=1\), ή \(2\) αν μετρήσουμε ως περιοχή και το εξωτερικό του. Για παράδειγμα, ένα τετράγωνο χωρισμένο σε τέσσερα μικρότερα έχει \(V=9\), \(E=12\) και \(F=4\), άρα \(9-12+4=1\).</p>
<p style="text-align: justify;"><strong>Τι δεν λέει ο αριθμός 2.</strong> Και ο κύβος έχει χαρακτηριστική 2. Ο αριθμός αποκλείει τον τόρο, αλλά δεν ξεχωρίζει τη στρογγυλή σφαίρα από τον κύβο. Για το ακριβές σχήμα της Γης χρειάζονται μετρήσεις γωνιών και αποστάσεων.
```
Evidence: Main content error: the post said that a net of ropes in a yard gives 2 «then the surface is a sphere». Euler’s formula for connected plane graphs (post 17 has the proof) gives 2 for every net inside a disc, whatever the surface around it. Example recomputed: 3×3 points, 6+6 edges, 4 cells: 9−12+4 = 1 (+1 with the outside). The cube of the same post has 8−12+6 = 2.

OLD:
```
🔁 Τι συμβαίνει με άλλες επιφάνειες;<div class="separator"
```
NEW:
```
🔁 Τι συμβαίνει με άλλες επιφάνειες;</h3><div class="separator"
```
Evidence: Markup: picture block inside the h3.

OLD:
```
Mobius_strip.jpg" /></a></div></h3>
```
NEW:
```
Mobius_strip.jpg" alt="Λωρίδα Möbius από πράσινο χαρτί" /></a></div>
```
Evidence: Second half of the repair, and the missing alt.

OLD:
```
Δακτύλιος (torus)
```
NEW:
```
Τόρος (torus)
```
Evidence: «Δακτύλιος» is the annulus; the torus is «τόρος».

OLD:
```
δεν έχει σαφή "μέσα" και "έξω".
```
NEW:
```
δεν έχει δύο ξεχωριστές όψεις. Έχει χαρακτηριστική 0, όπως ο τόρος, αλλά έχει και σύνορο.
```
Evidence: A Möbius strip is not a closed surface; non-orientability means one-sidedness here. χ computed: one rectangle with two opposite sides glued with a twist: V=2, E=3, F=1, χ=0.

OLD:
```
Επιφάνειες με οπές
```
NEW:
```
Κλειστές, προσανατολίσιμες επιφάνειες με «τρύπες»
```
Evidence: The formula χ=2−2g holds for closed orientable surfaces; «με οπές» could be read as surfaces with boundary.

OLD:
```
Εκτός από το χαρακτηριστικό Euler,
```
NEW:
```
Εκτός από τη χαρακτηριστική Euler,
```
Evidence: Grammar: the post itself uses «η χαρακτηριστική».

OLD:
```
μας λένε τον τοπολογικό τύπο κάθε επιφάνειας.
```
NEW:
```
καθορίζουν τον τοπολογικό τύπο κάθε συνεκτικής και συμπαγούς επιφάνειας.
```
Evidence: Classification theorem of surfaces holds for compact connected surfaces.

OLD:
```
μας δείχνει ότι δεν χρειάζεται να πετάξουμε στο διάστημα για να επιβεβαιώσουμε ότι η Γη είναι σφαίρα. Το χαρακτηριστικό του Euler μάς δίνει
```
NEW:
```
μας δείχνει ότι κάποια πράγματα για μια επιφάνεια μπορούμε να τα μάθουμε χωρίς να τη δούμε απ’ έξω. Η χαρακτηριστική του Euler μάς δίνει
```
Evidence: Overclaim, as above.

OLD:
```
μας αποδεικνύει ότι η <strong data-end="3967" data-start="3943">μαθηματική κομψότητα</strong> μπορεί να αποκαλύψει θεμελιώδεις αλήθειες για τον κόσμο — ακόμα και για τον πλανήτη μας.
```
NEW:
```
μας άφησε έναν αριθμό που μένει ίδιος όσο κι αν παραμορφώσουμε το σχήμα, και αυτό τον κάνει τόσο χρήσιμο.
```
Evidence: Overclaim («αποδεικνύει», «θεμελιώδεις αλήθειες … για τον πλανήτη μας»).

## 16 — Πρόβλημα της Βασιλείας: Από το άθροισμα των 1/n² στη ζήτα και στις πιθανότητες
OLD:
```
μέχρι να λυθεί τελικά από έναν μόλις 28χρονο Ελβετό μαθηματικό, τον <strong data-end="876" data-start="858">Leonhard Euler</strong>, το 1734.
```
NEW:
```
μέχρι να το λύσει ο Ελβετός μαθηματικός <strong>Leonhard Euler</strong>, το 1734–35. Ήταν τότε 27–28 ετών.
```
Evidence: Euler was born 15 April 1707: in 1734 he was 27, on 5 December 1735 he was 28 (Wikipedia «Basel problem»: «brought him … recognition when he was twenty-eight», presented 5 December 1735).

OLD:
```
βασίζονταν σε χειρισμούς που θεωρούνταν ανεπαρκώς αυστηροί για τα μαθηματικά της εποχής
```
NEW:
```
βασίζονταν σε χειρισμούς που δεν ήταν τότε αιτιολογημένοι
```
Evidence: Wikipedia «Basel problem»: «manipulations that were not justified at the time».

OLD:
```
την τιμή της ​ $\zeta(2) = \frac{\pi^2}{6}$​ αποτελεί
```
NEW:
```
την τιμή $\zeta(2) = \frac{\pi^2}{6}$ αποτελεί
```
Evidence: Invisible zero-width characters and a dangling «της».

OLD:
```
που σχετίζονται με τη συνάρτηση αυτή.</div>
```
NEW:
```
που σχετίζονται με τη συνάρτηση αυτή. Ο Euler βρήκε και άλλες τιμές, όπως \(\zeta(4)=1+\dfrac{1}{2^4}+\dfrac{1}{3^4}+\cdots=\dfrac{\pi^4}{90}\).</div>
```
Evidence: eu3A_calc.py: π⁴/90 = 1.08232323371114 = ζ(4). This is the only thing that the deleted post 9 had more.

OLD:
```
Ένας Πιθανός Σύνδεσμος με την Πιθανοθεωρία
```
NEW:
```
Ο σύνδεσμος με τις πιθανότητες
```
Evidence: The link is a theorem, not «possible»: Wikipedia «Basel problem»: the probability «approaches 6/π²»; 6/π² = 0.607927….

OLD:
```
<h3 data-end="3016" data-start="2995"><div class="separator"
```
NEW:
```
<div class="separator"
```
Evidence: Markup: picture block inside the h3.

OLD:
```
Basel_problem_light_analogy.svg.png" /></a></div>Εικόνα-Παρομοίωση</h3>
```
NEW:
```
Basel_problem_light_analogy.svg.png" alt="Πάνω: φωτεινές πηγές στις θέσεις 1, 2, 3, … ενός άξονα και παρατηρητής στο 0. Κάτω: μόνο η πηγή στη θέση 1." /></a></div>
<h3>Μια παρομοίωση με φως</h3>
```
Evidence: Second half of the repair, missing alt and a real heading.

OLD:
```
που φτάνει στο σημείο 0 είναι ακριβώς:</p>
```
NEW:
```
που φτάνει στο σημείο 0, με μονάδα τη φωτεινότητα της πηγής στη θέση 1, είναι ακριβώς:</p>
```
Evidence: Without a unit the brightness is not «exactly» π²/6; image 16_01 compares the row of sources with the single source at 1.

## 17 — Τύπος του Euler V − E + F = 2 στα πέντε πλατωνικά στερεά: Διαδραστικό εργαστήριο
OLD:
```
να ελέγξετε τον τύπο του Euler.</p>
```
NEW:
```
να ελέγξετε τον τύπο του Euler.</p>
<details><summary>Απάντηση 1</summary>
<p>\(V=5\), \(E=8\), \(F=5\) και \(5-8+5=2\).</p>
</details>
```
Evidence: Unanswered exercises → answers. Pyramid: 4+1 vertices, 4+4 edges, 4+1 faces.

OLD:
```
να επαληθεύσετε ότι \(V-E+F=2\).</p>
```
NEW:
```
να επαληθεύσετε ότι \(V-E+F=2\).</p>
<details><summary>Απάντηση 2</summary>
<p>\(V=10\), \(E=15\), \(F=7\) και \(10-15+7=2\).</p>
</details>
```
Evidence: Prism: 5+5 vertices, 5+5+5 edges, 5+2 faces.

OLD:
```
Πόσες κορυφές έχει;</p>
```
NEW:
```
Πόσες κορυφές έχει;</p>
<details><summary>Απάντηση 3</summary>
<p>Το δωδεκάεδρο. Από τον τύπο του Euler \(V=2+30-12=20\).</p>
</details>
```
Evidence: 2+30−12 = 20, as in the table of the post.

OLD:
```
κυρτό κανονικό πολύεδρο που να έχει εξαγωνικές έδρες.</p>
```
NEW:
```
κυρτό κανονικό πολύεδρο που να έχει εξαγωνικές έδρες.</p>
<details><summary>Απάντηση 4</summary>
<p>Κάθε γωνία του κανονικού εξαγώνου είναι \(120^\circ\). Σε κάθε κορυφή συναντώνται τουλάχιστον τρεις έδρες, άρα οι γωνίες έχουν άθροισμα τουλάχιστον \(3\cdot120^\circ=360^\circ\). Σε κυρτό στερεό πρέπει να είναι μικρότερο από \(360^\circ\). Το ίδιο δίνει και ο τύπος: για \(p=6\) η σχέση \(\frac1p+\frac1q\gt\frac12\) απαιτεί \(q\lt3\).</p>
</details>
```
Evidence: 1/q &gt; 1/2 − 1/6 = 1/3. eu3A_calc.py: the only solutions of 1/p+1/q &gt; 1/2 with 3 ≤ p,q &lt; 50 are (3,3),(3,4),(3,5),(4,3),(5,3).

## 19 — Τέλειο τούβλο Euler: Υπάρχει κουτί με ακέραιες πλευρές και διαγωνίους;
OLD:
```
τούβλο Euler</strong> είναι ένα ορθογώνιο
```
NEW:
```
τέλειο τούβλο Euler</strong> είναι ένα ορθογώνιο
```
Evidence: Only if the post is kept (see DUP). The list includes the space diagonal, i.e. it defines the PERFECT brick. MathWorld, Euler Brick: «If the space diagonal is also an integer, the Euler brick is called a perfect cuboid».

OLD:
```
και δεν έχει αποδειχτεί ότι δεν υπάρχει.
```
NEW:
```
και δεν έχει αποδειχτεί ότι δεν υπάρχει. Χωρίς τον τελευταίο όρο υπάρχουν τέτοια τούβλα: το μικρότερο έχει ακμές 44, 117 και 240 και διαγωνίους εδρών 125, 244 και 267.
```
Evidence: MathWorld, Euler Brick: smallest, found by Halcke (1719); eu3A_calc.py: √(44²+117²)=125, √(44²+240²)=244, √(117²+240²)=267, space diagonal 270.6012. MathWorld, Perfect Cuboid (2026): «Existence remains open».

## 25 — Αρμονική σειρά και λογάριθμος: Πόσο καλή είναι η προσέγγιση Hₙ ≈ ln n + γ;
OLD:
```
προσεγγίζεται με εξαιρετική ακρίβεια από τον λογάριθμο του n προστιθέμενο με μία σταθερά:
```
NEW:
```
προσεγγίζεται με μεγάλη ακρίβεια από τον φυσικό λογάριθμο του n, αν του προσθέσουμε μια σταθερά:
```
Evidence: Language.

OLD:
```
Αυτή η προσέγγιση δόθηκε για πρώτη φορά από τον <strong data-end="681" data-start="663">Leonhard Euler</strong> το 1734 — έναν από τους σπουδαιότερους μαθηματικούς όλων των εποχών.
```
NEW:
```
Η σταθερά εμφανίζεται για πρώτη φορά σε εργασία του <strong>Leonhard Euler</strong> που παρουσιάστηκε το 1734 και δημοσιεύτηκε το 1740. Εκεί έδωσε την τιμή 0,577218, με πέντε σωστά δεκαδικά ψηφία.</p>
<p style="text-align: justify;"><strong>Πόσο καλή είναι η προσέγγιση;</strong> Το σφάλμα είναι περίπου \(\dfrac{1}{2n}\) και μικραίνει όσο μεγαλώνει το \(n\):</p>
<ul>
<li>\(n=10\): \(H_{10}\approx2{,}92897\) και \(\ln10+\gamma\approx2{,}87980\)</li>
<li>\(n=100\): \(H_{100}\approx5{,}18738\) και \(\ln100+\gamma\approx5{,}18239\)</li>
<li>\(n=1000\): \(H_{1000}\approx7{,}48547\) και \(\ln1000+\gamma\approx7{,}48497\)</li>
</ul>
<p style="text-align: justify;">Επειδή ο λογάριθμος μεγαλώνει πολύ αργά, το ίδιο συμβαίνει και με το άθροισμα. Για να ξεπεράσει το 10 χρειάζονται 12.367 όροι.</p>
```
Evidence: Lagarias, Euler’s constant (arXiv 1303.1856): «He reports that the constant γ ≈ 0.577218», E43 «Read March 11, 1734», Comment. Petrop. 7 (1740); true value 0.5772156…, so 0.57721 is right (5 decimals). MathWorld: «first defined by Euler (1740)». eu3A_calc.py: H_10=2.92896825, 2.87980076; H_100=5.18737752, 5.18238585; H_1000=7.48547086, 7.48497094; errors 0.04917, 0.004992, 0.0004999; first n with H_n&gt;10: 12367.

## 26 — Κύκλος του Euler, ευθεία Simson και δελτοειδής του Steiner σε αρχείο GeoGebra
OLD:
```
http://www.geogebratube.org/student/m12582
```
NEW:
```
https://www.geogebra.org/m/tG8Wpcgs
```
Evidence: The old address answers 410, but the very same worksheet (GeoGebra API, materials/12582 → id tG8Wpcgs, «Κύκλος Euler-Ευθεία Simson-Κύκλος Steiner.», deleted: false) opens at its current address: loaded in Chromium, the applet runs, author Σούφαρη Αθανασία. Not a replacement, the same file.

OLD:
```
src="http://blogs.sch.gr/
```
NEW:
```
src="https://blogs.sch.gr/
```
Evidence: https version answers 200; the http image is mixed content.

OLD:
```
<a href="http://blogs.sch.gr/athsoufari/"
```
NEW:
```
<a href="https://blogs.sch.gr/athsoufari/"
```
Evidence: Same (redirects to https).

OLD:
```
και τα σχετικά με αυτόν. </div>
```
NEW:
```
και των σχετικών με αυτόν, σε διαδραστικό αρχείο GeoGebra.</div>
<ul>
<li><strong>Κύκλος του Euler</strong> (ή των εννέα σημείων): περνά από τα μέσα των πλευρών, τα ίχνη των υψών και τα μέσα των τμημάτων που ενώνουν το ορθόκεντρο με τις κορυφές. Η ακτίνα του είναι \(\dfrac{R}{2}\), όπου \(R\) η ακτίνα του περιγεγραμμένου κύκλου.</li>
<li><strong>Ευθεία Simson</strong> (ή Wallace–Simson): τα ίχνη των καθέτων από ένα σημείο του περιγεγραμμένου κύκλου προς τις πλευρές είναι συνευθειακά.</li>
<li><strong>Δελτοειδής του Steiner</strong>: η καμπύλη που εφάπτεται σε όλες τις ευθείες Simson ενός τριγώνου.</li>
<li><strong>Κύκλος του Steiner</strong>: έχει το ίδιο κέντρο με τον κύκλο του Euler και ακτίνα \(\dfrac{3R}{2}\). Αν ο κύκλος του Euler κυλήσει μέσα του χωρίς να ολισθαίνει, ένα σημείο του διαγράφει τη δελτοειδή.</li>
</ul>
```
Evidence: The post explained none of the four objects. MathWorld, Steiner Deltoid: «the envelope of the Simson lines … Its circumcircle is the Steiner circle, and its incircle is the nine-point circle»; Deltoid: 3-cusped hypocycloid, rolling radius b = a/3, i.e. (3R/2)/3 = R/2. The screenshot itself says: centre = centre of the Euler circle, radius 1.5 times the circumradius. Numerical check in eu3A_geo.py.

OLD:
```
Κάντε κλικ πάνω στην εικόνα, για να δείτε το αρχείο.
```
NEW:
```
Κάντε κλικ στην εικόνα για να ανοίξει το αρχείο.
```
Evidence: Language.

## 31 — Πέντε διάσημα προβλήματα του Euler: Από τις γέφυρες του Königsberg ως τη Βασιλεία
OLD:
```
alt="Five of Euler's best"/>
```
NEW:
```
alt="Πορτρέτο του Leonhard Euler"/>
```
Evidence: Greek alt.

OLD:
```
<a href="http://www-history.mcs.st-and.ac.uk/Biographies/Euler.html">Leonhard Euler</a> is probably the most prolific mathematician of all time. Born in 1707 in Basel, Switzerland, Euler spent much of his life in Berlin. Mathematicians of Berlin are proud of this heritage, which is why it's no surprise that Euler featured in the <a href="https://plus.maths.org/content/european-congress-mathematics-2016">European Congress of Mathematics</a>, which took place in that beautiful city last month. <a href="http://www.mi.fu-berlin.de/math/groups/discgeom/ziegler/">Günter M. Ziegler</a>, a mathematician at the Freie Universität Berlin and champion of public engagement with maths, delivered a lecture on five famous problems that are associated with Euler.<br />
```
NEW:
```
Ο <a href="https://mathshistory.st-andrews.ac.uk/Biographies/Euler/">Leonhard Euler</a> (1707–1783) ήταν ίσως ο πιο παραγωγικός μαθηματικός όλων των εποχών. Γεννήθηκε στη Βασιλεία της Ελβετίας, αλλά έζησε και 25 χρόνια στο Βερολίνο (1741–1766). Τον Ιούλιο του 2016, στο <a href="https://plus.maths.org/content/european-congress-mathematics-2016">Ευρωπαϊκό Συνέδριο Μαθηματικών</a> που έγινε στην πόλη αυτή, ο Günter M. Ziegler, καθηγητής στο Freie Universität Berlin, μίλησε για πέντε διάσημα προβλήματα που συνδέονται με τον Euler.<br />
```
Evidence: English article → Greek (translation, no new claims). The post is dated 18.8.2016 («last month»). 1741–1766: MacTutor, reference «Leonhard Eulers Wirken an der Berliner Akademie der Wissenschaften, 1741-1766». The http address of MacTutor no longer answers; the archive’s own current address is used. The Ziegler homepage link answers 503 and is dropped. OLD is long because whole English paragraphs are translated.

OLD:
```
The beauty of these "five strikes of genius", as Ziegler called them, is that you don't have to be a mathematician to appreciate them: their solution may be tricky, but the problems themselves are easily explained and fun. Which is why we've decided to recap them in this article.
```
NEW:
```
Η ομορφιά τους είναι ότι δεν χρειάζεται να είναι κανείς μαθηματικός για να τα χαρεί. Οι λύσεις μπορεί να είναι δύσκολες, αλλά τα ίδια τα προβλήματα εξηγούνται εύκολα.
```
Evidence: Translation.

OLD:
```
We won't go into Euler's biography here (you can find much interesting information on the <a href="http://www-history.mcs.st-and.ac.uk/Biographies/Euler.html">MacTutor History of Maths archive</a> and in a variety of books written on Euler). Suffice to say that Euler also spent a lot of time in the Russian city of St Petersburg, where he eventually died in 1783, that he produced more than half of his work after having gone blind, and that he had 13 children. Euler claimed that <a href="http://www-history.mcs.st-and.ac.uk/Biographies/Euler.html">"he made some of his greatest mathematical discoveries while holding a baby in his arms with other children playing round his feet</a>". Sadly, only five of his children survived their childhood years.
```
NEW:
```
Δεν θα επεκταθούμε στη βιογραφία του (πολλά στοιχεία υπάρχουν στο <a href="https://mathshistory.st-andrews.ac.uk/Biographies/Euler/">αρχείο MacTutor</a>). Αρκεί να πούμε ότι έζησε πολλά χρόνια και στην Αγία Πετρούπολη, όπου πέθανε το 1783. Εκεί, μετά το 1766 και σχεδόν εντελώς τυφλός, παρήγαγε περίπου το μισό έργο του. Απέκτησε 13 παιδιά, από τα οποία μόνο πέντε επέζησαν της βρεφικής ηλικίας. Έλεγε, σύμφωνα με το ίδιο αρχείο, ότι έκανε μερικές από τις μεγαλύτερες ανακαλύψεις του κρατώντας ένα μωρό στην αγκαλιά, ενώ άλλα παιδιά έπαιζαν γύρω από τα πόδια του.
```
Evidence: Correction: «more than half» → MacTutor: «after his return to St Petersburg (when Euler was 59) he produced almost half his total works despite the total blindness»; «13 children altogether although only five survived their infancy. Euler claimed that he made some of his greatest mathematical discoveries while holding a baby in his arms with other children playing round his feet».

OLD:
```
Leaving Euler's biography to one side, let's turn to the five famous problems. You can read them in sequence or skip to your favourite one.
```
NEW:
```
Ας περάσουμε στα πέντε προβλήματα. Οι σύνδεσμοι οδηγούν σε άρθρα του περιοδικού Plus (στα αγγλικά).
```
Evidence: Translation; all five plus.maths.org links answer 200.

OLD:
```
>The bridges of Königsberg</a>
```
NEW:
```
>Οι γέφυρες του Königsberg</a>
```
Evidence: Translation.

OLD:
```
— Can you find a path through on this city map that crosses every bridge exactly once? Euler's answer to this problem started off the filed of graph theory.
```
NEW:
```
— Μπορούμε να περπατήσουμε στην πόλη περνώντας από κάθε γέφυρα ακριβώς μία φορά; Από την απάντηση του Euler ξεκίνησε η θεωρία γραφημάτων.
```
Evidence: Translation (typo «filed» gone).

OLD:
```
>The knight's tour</a>
```
NEW:
```
>Η διαδρομή του ίππου</a>
```
Evidence: Translation.

OLD:
```
— Can you move a knight on a chessboard so that it visits every square exactly once? Euler was one of the first to analyse this problem systematically, but some questions about it are still open today.
```
NEW:
```
— Μπορεί ένας ίππος να περάσει από όλα τα τετράγωνα της σκακιέρας, από το καθένα ακριβώς μία φορά; Ο Euler ήταν από τους πρώτους που το μελέτησαν συστηματικά, το 1759.
```
Evidence: Translation; Wikipedia «Knight’s tour»: Euler «one of the first mathematicians to investigate the knight’s tour», 1759. The vague «some questions are still open» is dropped.

OLD:
```
>The 36 officers problem</a>
```
NEW:
```
>Το πρόβλημα των 36 αξιωματικών</a>
```
Evidence: Translation.

OLD:
```
— Euler may not have cracked this problem completely, but it led to a lot of important work, including on what we today know as sudoku.
```
NEW:
```
— Ο Euler δεν το έλυσε εντελώς, αλλά οδήγησε σε πολλή σημαντική δουλειά πάνω στα λατινικά τετράγωνα, στα οποία βασίζεται και το σημερινό sudoku.
```
Evidence: Translation; a solved sudoku is a Latin square with extra conditions.

OLD:
```
>Euler's polyhedron formula</a>
```
NEW:
```
>Ο τύπος του Euler για τα πολύεδρα</a>
```
Evidence: Translation.

OLD:
```
— This surprising result about 3D shapes tells us something deep about the nature of space.
```
NEW:
```
— Σε κάθε κυρτό πολύεδρο με \(V\) κορυφές, \(E\) ακμές και \(F\) έδρες ισχύει \(V-E+F=2\). Στον κύβο, για παράδειγμα, \(8-12+6=2\).
```
Evidence: Vague sentence replaced by the statement; 8−12+6 = 2.

OLD:
```
>The Basel problem</a>
```
NEW:
```
>Το πρόβλημα της Βασιλείας</a>
```
Evidence: Translation.

OLD:
```
— Here's an infinite sum that puzzled quite a few famous mathematicians until Euler found the surprising answer.
```
NEW:
```
— Πόσο κάνει το άπειρο άθροισμα \(1+\frac14+\frac19+\frac1{16}+\cdots\); Απασχόλησε πολλούς γνωστούς μαθηματικούς, ώσπου ο Euler βρήκε την απάντηση: \(\frac{\pi^2}{6}\).
```
Evidence: Translation plus the statement; eu3A_calc.py: π²/6 = 1.6449340668482264.

OLD:
```
alt="Five of Euler's best - Εικόνα 2"
```
NEW:
```
alt="Οι γέφυρες του Königsberg"
```
Evidence: Greek alt.

OLD:
```
alt="Five of Euler's best - Εικόνα 3"
```
NEW:
```
alt="Ίππος σε σκακιέρα"
```
Evidence: Greek alt.

OLD:
```
alt="Five of Euler's best - Εικόνα 4"
```
NEW:
```
alt="Αξιωματικοί"
```
Evidence: Greek alt.

OLD:
```
alt="Five of Euler's best - Εικόνα 5"
```
NEW:
```
alt="Πολύεδρο"
```
Evidence: Greek alt.

OLD:
```
alt="Five of Euler's best - Εικόνα 6"
```
NEW:
```
alt="Πρόβλημα της Βασιλείας"
```
Evidence: Greek alt.

## 38 — Δίσκος του Euler: Γιατί κινείται όλο και πιο γρήγορα ενώ χάνει ενέργεια;
OLD:
```
ο φυσικός <strong>H. Keith Moffatt</strong>
```
NEW:
```
ο Βρετανός μαθηματικός <strong>H. Keith Moffatt</strong>
```
Evidence: Wikipedia «Keith Moffatt»: «British mathematician and physicist».

OLD:
```
Η σχέση αυτή δεν υποδηλώνει αύξηση της συνολικής ενέργειας. Η ενέργεια εξακολουθεί να χάνεται λόγω των τριβών και άλλων μηχανισμών απόσβεσης.
```
NEW:
```
Η σχέση αυτή δεν σημαίνει ότι αυξάνεται η ενέργεια. Για ομογενή λεπτό δίσκο μάζας \(M\) και ακτίνας \(a\), στην ίδια προσέγγιση, η συνολική ενέργεια είναι περίπου</p>
<p>
\[
E\approx\frac32\,M g a\,\alpha .
\]
</p>
<p>Όταν λοιπόν το \(\alpha\) μικραίνει, η ενέργεια τείνει στο μηδέν ενώ το \(\Omega\) μεγαλώνει. Η ενέργεια χάνεται λόγω των τριβών και άλλων μηχανισμών απόσβεσης.
```
Evidence: Wikipedia raw «Euler’s Disk»: ω = −√(g sin α/(ak)) about a diameter, k = 1/4 for a uniform disk. Kinetic ½·(kMa²)·ω² = ½Mga sin α, potential Mga sin α, sum (3/2)Mga sin α ≈ (3/2)Mgaα (α in radians). The post claimed the loss without showing it.

## 45 — Σειρές Fourier πριν από τον Fourier: Τι είχε ήδη βρει ο Euler
OLD:
```
Ήδη το 1744, ο Euler ήταν ο πρώτος που εξέφρασε μια αλγεβρική συνάρτηση μέσω τέτοιας σειράς. Το 1748, τις χρησιμοποιούσε για να μοντελοποιήσει διαταραχές στην τροχιά της Σελήνης, στο πλαίσιο της ουράνιας μηχανικής.
```
NEW:
```
Ήδη το 1744, σε επιστολή του προς τον Goldbach, έγραψε μια απλή αλγεβρική συνάρτηση ως άθροισμα ημιτόνων. Λίγα χρόνια αργότερα, σε εργασία που βραβεύτηκε το 1752 από την Ακαδημία των Παρισίων, χρησιμοποίησε τέτοιες σειρές για τις ανωμαλίες στην κίνηση του Δία και του Κρόνου.
```
Evidence: «1748, Moon» has no support. arXiv 1406.7397 (Euler as astronomer): «for the 1752 contest, Euler developed a beautiful method of the variation of constants, introducing trigonometric series to address the question of the inequalities in the movements of Saturn and Jupiter»; the 1748 prize was also on Jupiter and Saturn. Laskar, arXiv 1209.5996: «Euler was twice awarded a Prize of the Academy for these questions, in 1748 and 1752». 1744: Encyclopedia of Mathematics, Trigonometric series: «first encountered in the work of L. Euler (1744)»; F. Müller (Heidelberg): the identity was sent to Goldbach on 4 July 1744.

OLD:
```
—ακριβώς 30 χρόνια πριν από το θεμελιώδες υπόμνημα του Fourier το 1807— ο Euler είχε ήδη παραγάγει, μέσω διαδοχικής ολοκλήρωσης όρο προς όρο,
```
NEW:
```
—30 χρόνια πριν από το θεμελιώδες υπόμνημα του Fourier το 1807— ο Euler είχε ήδη βρει, με ολοκλήρωση όρο προς όρο,
```
Evidence: Encyclopedia of Mathematics: «they were encountered earlier by A. Clairaut (1754) and Euler (1777) via term-by-term integration».

OLD:
```
που σήμερα αποκαλούμε «τύπους Fourier».
```
NEW:
```
που σήμερα αποκαλούμε «τύπους Fourier». Η εργασία αυτή τυπώθηκε μόλις το 1798.
```
Evidence: E704, dated 1777, published 1798 (Wanner–Henry lecture slides, canum2020.math.cnrs.fr, via WebSearch).

OLD:
```
Υπάρχει μάλιστα ένα πολύ συγκεκριμένο, εντυπωσιακό παράδειγμα: ο Euler δημοσίευσε τον τύπο
```
NEW:
```
Υπάρχει μάλιστα ένα πολύ συγκεκριμένο παράδειγμα. Στην επιστολή του 1744 ο Euler έδωσε τον τύπο
```
Evidence: The formula is in the letter of 1744 (Wanner–Henry; Müller: «allerdings ohne Beweis»).

OLD:
```
—την ακριβή σειρά Fourier της συνάρτησης «πριονωτού κύματος»— πολύ πριν καν ξεκινήσει το έργο του Fourier πάνω στο θέμα. Επαληθεύσαμε αριθμητικά τον τύπο, αθροίζοντας τους πρώτους 10.000 όρους της σειράς για διάφορες τιμές του x: η σύγκλιση στο x/2 είναι σχεδόν τέλεια.
```
NEW:
```
για \(-\pi\lt x\lt\pi\). Είναι η σειρά Fourier της συνάρτησης του «πριονωτού κύματος». Για \(x=1\), οι πρώτοι 10.000 όροι δίνουν \(0{,}50004\) αντί για \(0{,}5\). Έξω από το διάστημα αυτό το άθροισμα δεν είναι πια \(\frac{x}{2}\), γιατί επαναλαμβάνεται με περίοδο \(2\pi\).
```
Evidence: The interval of validity was missing and «Επαληθεύσαμε» is AI residue. eu3A_calc.py: partial sums of 10000 terms: x=1: 0.50004129, x=2: 0.99990758, x=3: 1.5004603; for x=4 the sum is −1.1416047 = 4/2 − π (exact −1.1415927), not 2.

OLD:
```
Ήταν μια τόσο ριζοσπαστική γενίκευση για την εποχή της, που η ίδια η Γαλλική Ακαδημία αρνήθηκε αρχικά να τη δημοσιεύσει, καθυστερώντας την πλήρη έκδοσή της μέχρι το 1822, στο βιβλίο του
```
NEW:
```
Ο ισχυρισμός συνάντησε τις αντιρρήσεις των Lagrange και Laplace και το υπόμνημα έμεινε αδημοσίευτο. Μια νεότερη μορφή του βραβεύτηκε στον διαγωνισμό του 1811 και το πλήρες έργο εκδόθηκε το 1822, ως βιβλίο με τίτλο
```
Evidence: MacTutor, Fourier: the memoir was read to the Paris Institute on 21 December 1807, «at the time it caused controversy»; the first objection was by Lagrange and Laplace; prize of 1811; «the Académie published his prize winning essay Théorie analytique de la chaleur in 1822». No source says that the Academy «refused» publication.

OLD:
```
ικανό να περιγράψει σχεδόν οποιοδήποτε φαινόμενο — και αυτή η τόλμη, τελικά, του χάρισε το όνομα.
```
NEW:
```
ικανό να περιγράψει σχεδόν οποιαδήποτε συνάρτηση, και αυτό τελικά έδωσε στις σειρές το όνομά του. Κατά γράμμα ο ισχυρισμός του δεν ισχύει για κάθε συνάρτηση: ακριβείς προϋποθέσεις σύγκλισης έδωσε ο Dirichlet το 1829.
```
Evidence: The naming was reversed (the series got Fourier’s name). Wikipedia raw «Fourier series»: Dirichlet, «Sur la convergence des séries trigonométriques…», 1829; «In what sense that is actually true is a somewhat subtle issue».

## TITLE 2: Πρόβλημα της Βασιλείας: Η δεύτερη απόδειξη του Euler με το ολοκλήρωμα του arcsin
## TITLE 3: Γωνίες Euler (yaw, pitch, roll): Τι σημαίνουν και τι είναι το gimbal lock
## TITLE 4: Αθροίσματα Euler: Απόδειξη της ταυτότητας ανάκλασης με ζ(p)ζ(q) + ζ(p+q)
## TITLE 5: Δίσκος του Euler σε κινούμενο σχήμα: Πώς αλλάζει η ταχύτητα όσο γέρνει
## TITLE 6: Γιατί η μπάλα ποδοσφαίρου έχει 12 πεντάγωνα; Απόδειξη με τον τύπο του Euler
## TITLE 8: Τι είναι το ελληνολατινικό τετράγωνο; Ορισμός και παράδειγμα 5×5
## TITLE 9: Πρόβλημα της Βασιλείας: Τα αθροίσματα των 1/n² και των 1/n⁴
## TITLE 10: Σταθμοί στην ιστορία των μαθηματικών: Από τον Πυθαγόρα ως τον Euler
## TITLE 11: Διάγραμμα Venn ή διάγραμμα Euler: Ποια είναι η διαφορά;
## TITLE 12: Οι 36 αξιωματικοί του Euler: Γιατί δεν υπάρχει λύση και τι είναι η κβαντική εκδοχή
## TITLE 13: Tonnetz του Euler: Πώς οι νότες και οι συγχορδίες γίνονται πλέγμα τριγώνων
## TITLE 14: Χαρακτηριστική Euler V − E + F: Τι μπορεί να μας πει για το σχήμα της Γης;
## TITLE 16: Πρόβλημα της Βασιλείας: Από το άθροισμα των 1/n² στη ζήτα και στις πιθανότητες
## TITLE 17: Τύπος του Euler V − E + F = 2 στα πέντε πλατωνικά στερεά: Διαδραστικό εργαστήριο
## TITLE 19: Τέλειο τούβλο Euler: Υπάρχει κουτί με ακέραιες πλευρές και διαγωνίους;
## TITLE 25: Αρμονική σειρά και λογάριθμος: Πόσο καλή είναι η προσέγγιση Hₙ ≈ ln n + γ;
## TITLE 26: Κύκλος του Euler, ευθεία Simson και δελτοειδής του Steiner σε αρχείο GeoGebra
## TITLE 31: Πέντε διάσημα προβλήματα του Euler: Από τις γέφυρες του Königsberg ως τη Βασιλεία
## TITLE 38: Δίσκος του Euler: Γιατί κινείται όλο και πιο γρήγορα ενώ χάνει ενέργεια;
## TITLE 45: Σειρές Fourier πριν από τον Fourier: Τι είχε ήδη βρει ο Euler

## DUP 9 live-2290607735966288025
KEEP 2290607735966288025 (live: https://www.eisatopon.gr/2026/09/euler_01628493568.html, «Πρόβλημα της Βασιλείας: Η απόδειξη του Euler…») / DELETE 9 (5332580505201132207, 2012, no comments).
Reason: 9 is four lines that state π²/6 and π⁴/90, without date, proof or picture. The live post has the statement, history, convergence and proof. The only extra, π⁴/90, is added to post 16 by an edit above.

## DUP 19 live-1153909803381992655
KEEP 1153909803381992655 (live: https://www.eisatopon.gr/2026/08/euler_01245266644.html, «Το Τούβλο του Euler…») / DELETE 19 (3457739005374374290, 2025, no comments).
Reason: 19 has only the definition and «not found yet», and it confuses the plain Euler brick (which exists) with the perfect one. The live post has the correct definition, the example 44–117–240, history and search bounds. Two fallback edits for 19 are given above in case it is kept.

## UNVERIFIED
- 12: link 2 (old.maa.org, Euler Squares) answered 521 (server down) on four tries, some seconds apart. A server fault, not a 404; recheck later. Secondary link, so left in place.
- 45: that the 1744 letter has the exact form x/2 = sin x − ½ sin 2x + … rests on the Wanner–Henry slides as shown by WebSearch (the PDF did not download). Müller (Heidelberg, downloaded) gives the equivalent form Σ sin(2πnx)/(πn) = ½ − x in the letter of 4 July 1744; the slides say June. The text therefore says only «1744». The 1798 printing date of E704 is also from those slides through WebSearch.
- 2, 6, 11, 13, 16, 25, 38: some Wikipedia pages (Basel problem, Tonnetz, Neo-Riemannian theory, Knight’s tour, Truncated icosahedron) answered 429 to the raw request; they were read through WebFetch, whose quotes are partly paraphrased.

## NOTES
- Cluster Basel (decided here): keep 2 (second proof, with arcsin; no other post has it), 16 (probability, light analogy) and 31 (five problems). Delete 9.
- Cluster Euler’s disk: keep both. 5 has the animation with the values of α and Ω/Ω₀, now explained; 38 has the formula, Moffatt and the experiments.
- Cluster 36 officers: keep 8 (definition, 5×5 example), 12 (full article with the quantum version) and 31.
- Live post 344413215901781503 (https://www.eisatopon.gr/2025/04/36-euler.html) has the title «Το Άλυτο Πρόβλημα των 36 Αξιωματικών», but the problem was settled by Tarry around 1900. Not in this batch; its title needs correction.
- Tonnetz (13): the only post of the whole-blog list with this word in its title; keep. eu2#33 belongs to another batch and was not read by this group.
- 14: the main claim (a net of ropes in a yard proves a spherical Earth) was false. Corrected with edits; no draft needed.
- 17: tested in Chromium at 390 and 900 px. All five solids give the right V, E, F and incidences, rotation works, no script errors. Close to live 5447864659528411659 («γιατί μόνο πέντε», also interactive), but 17 has the proof of the formula, the table and duality: keep both.
- 25: near the live post on γ (6656178913650488422). Kept, because after the edits it answers a different question (how good the approximation is).
- 26: the old GeoGebra address answers 410. The same worksheet is alive at its current address, so the link is updated and there is no DEADLINK.
- 45: the picture is decorative and contains illegible pseudo-formulas; nothing in the text depends on it.
- 10: bilingual with a language switch; both versions edited in parallel.
- 4 and 31 have long OLD blocks, because whole English paragraphs become Greek. In 4 the block contains google.com/search links: apply the edit BEFORE the automatic unwrapping, otherwise the OLD will not match.
- Pictures viewed: all of the group, and the animation of 5 in eight frames spread over its 990. 04_00 is a one-frame gif.


## DESC
- 2: Η δεύτερη απόδειξη του Euler ότι το άθροισμα των 1/n² είναι π²/6, με διπλό υπολογισμό του ολοκληρώματος του arcsin x/√(1−x²), βήμα βήμα στα ελληνικά.
- 3: Οι γωνίες yaw, pitch και roll, γιατί μετρά η σειρά των περιστροφών, τι είναι το gimbal lock και σε τι διαφέρουν οι γωνίες Euler από τις Tait–Bryan.
- 4: Η ταυτότητα ανάκλασης για τα αθροίσματα Euler με γενικευμένους αρμονικούς αριθμούς, η ιδέα της απόδειξης και το παράδειγμα 7π⁴/360.
- 5: Κινούμενο σχήμα του δίσκου του Euler: όσο η κλίση πέφτει από 55° σε 3°, η ταχύτητα μετάπτωσης σχεδόν τετραπλασιάζεται ενώ η ενέργεια μειώνεται.
- 6: Με τον τύπο V − E + F = 2 αποδεικνύεται ότι μια μπάλα από πεντάγωνα και εξάγωνα έχει 12 πεντάγωνα, και με διπλή μέτρηση ότι τα εξάγωνα είναι 20.
- 8: Ορισμός του ελληνολατινικού τετραγώνου, παράδειγμα 5×5 με λατινικά και ελληνικά γράμματα και για ποιες διαστάσεις υπάρχει.
- 9: Τα αθροίσματα των αντιστρόφων των τετραγώνων και των τέταρτων δυνάμεων που βρήκε ο Euler: π²/6 και π⁴/90.
- 10: Σύντομη διαδρομή στην ιστορία των μαθηματικών: Πυθαγόρας, Ευκλείδης, Αρχιμήδης, Αρυαμπάτα, Νεύτων και Euler, στα ελληνικά και στα αγγλικά.
- 11: Το διάγραμμα Venn δείχνει όλες τις δυνατές περιοχές, το διάγραμμα Euler μόνο όσες υπάρχουν· η διαφορά εξηγείται με ένα σχήμα τριών συνόλων.
- 12: Το πρόβλημα των 36 αξιωματικών, η σχέση με τα λατινικά τετράγωνα, η απόδειξη του Tarry, η διάψευση της γενικής εικασίας και η κβαντική λύση του 2022.
- 13: Το Tonnetz που ξεκίνησε από τον Euler το 1739: νότες σε πλέγμα, συγχορδίες ως τρίγωνα και το τύλιγμα του πλέγματος σε τόρο.
- 14: Τι είναι η χαρακτηριστική V − E + F, παραδείγματα με κύβο, σφαίρα και τόρο, και γιατί ένα δίκτυο μόνο στην αυλή μας δεν δείχνει το σχήμα της Γης.
- 16: Η ιστορία του προβλήματος της Βασιλείας, η λύση π²/6 του Euler, η συνάρτηση ζήτα, η πιθανότητα 6/π² και μια παρομοίωση με πηγές φωτός.
- 17: Διαδραστικό εργαστήριο με τα πέντε πλατωνικά στερεά, ο τύπος V − E + F = 2, γιατί είναι μόνο πέντε και τέσσερις ασκήσεις με απαντήσεις.
- 19: Τι είναι το τέλειο τούβλο Euler, ένα κουτί με ακέραιες ακμές, διαγωνίους εδρών και διαγώνιο χώρου, που δεν έχει βρεθεί μέχρι σήμερα.
- 25: Το άθροισμα 1 + 1/2 + … + 1/n προσεγγίζεται από το ln n + γ· με αριθμητικά παραδείγματα για n = 10, 100 και 1000 και το μέγεθος του σφάλματος.
- 26: Διαδραστικό αρχείο GeoGebra για τον κύκλο των εννέα σημείων, την ευθεία Simson, τον κύκλο και τη δελτοειδή του Steiner, με σύντομους ορισμούς.
- 31: Πέντε προβλήματα που συνδέονται με τον Euler: οι γέφυρες του Königsberg, η διαδρομή του ίππου, οι 36 αξιωματικοί, τα πολύεδρα και η Βασιλεία.
- 38: Γιατί η μετάπτωση του δίσκου του Euler επιταχύνεται ενώ η ενέργειά του χάνεται, και τι έδειξαν ο Moffatt και τα πειράματα για το απότομο τέλος.
- 45: Ο Euler είχε γράψει συναρτήσεις ως αθροίσματα ημιτόνων από το 1744 και βρήκε τους τύπους των συντελεστών το 1777, πριν από το υπόμνημα του Fourier.
