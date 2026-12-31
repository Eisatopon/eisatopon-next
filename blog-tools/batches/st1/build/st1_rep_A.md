## 0 — Έκπτωση 20% ή 20 ευρώ; Ποια ήταν η αρχική μέση τιμή 1.000 ρούχων
OLD:
```
ο έμπορος θα ζημιώνονταν
```
NEW:
```
ο έμπορος θα ζημιωνόταν
```
Evidence: διόρθωση προσώπου του ρήματος

## 0 — Έκπτωση 20% ή 20 ευρώ; Ποια ήταν η αρχική μέση τιμή 1.000 ρούχων
OLD:
```
</article>
```
NEW:
```
<details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Αν \(x\) ευρώ είναι η αρχική μέση τιμή, η σωστή μέση έκπτωση ήταν \(0{,}2x\), ενώ έγινε έκπτωση 20 ευρώ. Η ζημιά ανά κομμάτι είναι \(8000:1000=8\) ευρώ, άρα</p><p style="margin:0 0 10px;">\[20-0{,}2x=8\iff x=60.\]</p><p style="margin:0 0 10px;">Η αρχική μέση τιμή ήταν <strong>60 ευρώ</strong> (σωστή έκπτωση 12 ευρώ, αντί για 20).</p></details>
</article>
```
Evidence: sympy: 20−x/5=8 ⇒ x=60

## 1 — Μετακόμιση που ανεβάζει τον μέσο όρο IQ και στα δύο χωριά
OLD:
```
</article>
```
NEW:
```
<details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Έστω ότι τα χωριά \(Α\) και \(Β\) είχαν αρχικά \(α\) και \(β\) κατοίκους με μέσους όρους \(m\) και \(n\). Τότε</p><p style="margin:0 0 10px;">\[\begin{aligned}αm-104&=(α-1)(m+1),\\ βn+104&=(β+1)(n+1),\end{aligned}\]</p><p style="margin:0 0 10px;">οπότε \(m=α+103\) και \(n=103-β\).</p><p style="margin:0 0 10px;">Το συνολικό άθροισμα είναι</p><p style="margin:0 0 10px;">\[\begin{aligned}&α(α+103)+β(103-β)\\&\quad=(α+β)(103+α-β)\\&\quad=6102=2\cdot 3^3\cdot 113.\end{aligned}\]</p><p style="margin:0 0 10px;">Ο πρώτος αριθμός \(α+β\) είναι 2, 3 ή 113. Επειδή \(103+α-β\lt 103+α+β\), οι τιμές 2 και 3 αποκλείονται, οπότε \(α+β=113\) και \(α-β=-49\), δηλαδή \(α=32\), \(β=81\), \(n=22\).</p><p style="margin:0 0 10px;">Το ζητούμενο άθροισμα για το χωριό \(Β\) είναι \(81\cdot 22+104=\mathbf{1886}\). (Τα δεδομένα εξυπηρετούν τον γρίφο και όχι τον ρεαλισμό: ο μέσος όρος στο \(Β\) γίνεται 23.)</p></details>
</article>
```
Evidence: πλήρης αναζήτηση: μοναδική λύση α=32, β=81, άθροισμα 1886

## 2 — Απλή γραμμική παλινδρόμηση: Τι σημαίνουν τα β₀, β₁ και το σφάλμα ε
OLD:
```
>What Is Linear Regression?</a>
```
NEW:
```
>Τι είναι η γραμμική παλινδρόμηση (άρθρο του Spiceworks, στα αγγλικά)</a>
```
Evidence: άνοιξε ο σύνδεσμος, άρθρο «What Is Linear Regression?»

## 2 — Απλή γραμμική παλινδρόμηση: Τι σημαίνουν τα β₀, β₁ και το σφάλμα ε
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Τι δείχνει το σχήμα:</strong> το μοντέλο της απλής γραμμικής παλινδρόμησης, \(Y_i=β_0+β_1X_i+ε_i\). Οι μπλε κουκκίδες είναι οι παρατηρήσεις και η κόκκινη ευθεία δίνει την προβλεπόμενη τιμή του \(Y\) για κάθε \(X_i\).</p><p style="margin:0 0 10px;">Το \(β_0\) (intercept) είναι η τεταγμένη του σημείου όπου η ευθεία τέμνει τον άξονα \(Y\), το \(β_1\) (slope) είναι η κλίση της και το \(ε_i\) (random error) είναι η κατακόρυφη απόσταση ανάμεσα στην παρατηρούμενη (observed) και στην προβλεπόμενη (predicted) τιμή.</p><p style="margin:0 0 10px;">Το άρθρο του συνδέσμου εξηγεί την ευθεία καλύτερης προσαρμογής, τους τύπους της γραμμικής παλινδρόμησης και καλές πρακτικές χρήσης της στη μηχανική μάθηση.</p></div>
</article>
```
Evidence: μεταγραφή από την εικόνα 2_0 και περιεχόμενα του ανοιγμένου άρθρου

## 3 — Μέθοδοι Markov chain Monte Carlo: Ο αλγόριθμος Metropolis–Hastings
OLD:
```
Markov chain Monte Carlo methods are used to sample from a Gibbs distribution without knowing the normalizing constant. As the temperature epsilon gets small, samples cluster close to minimizers. Metropolis-Hastings is the simplest provably converging Markov Chain.
```
NEW:
```
Οι μέθοδοι Markov chain Monte Carlo (MCMC) παίρνουν δείγματα από μια κατανομή Gibbs, δηλαδή με πυκνότητα ανάλογη του \(e^{-f(x)/ε}\), χωρίς να χρειάζεται να γνωρίζουμε τη σταθερά κανονικοποίησης. Όσο μικραίνει η «θερμοκρασία» \(ε\), τα δείγματα συγκεντρώνονται κοντά στα σημεία ελαχίστου της \(f\). Ο αλγόριθμος Metropolis–Hastings είναι μια απλή αλυσίδα Markov με αποδεδειγμένη σύγκλιση.
```
Evidence: μετάφραση· το e^{−f/ε} προκύπτει από τον λόγο αποδοχής της εικόνας

## 3 — Μέθοδοι Markov chain Monte Carlo: Ο αλγόριθμος Metropolis–Hastings
OLD:
```
>Read more »</a>
```
NEW:
```
>Περισσότερα για τις μεθόδους MCMC (Wikipedia, στα αγγλικά)</a>
```
Evidence: ο σύνδεσμος άνοιξε (200)

## 3 — Μέθοδοι Markov chain Monte Carlo: Ο αλγόριθμος Metropolis–Hastings
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Ο αλγόριθμος της εικόνας:</strong> από τη θέση \(x_t\) προτείνουμε μια τυχαία μετατόπιση</p><p style="margin:0 0 10px;">\[\tilde x_t=x_t+τ\cdot \text{randn},\]</p><p style="margin:0 0 10px;">όπου randn είναι τυχαίος αριθμός της τυπικής κανονικής κατανομής. Παίρνουμε έναν τυχαίο αριθμό rand από το \((0,1)\) και θέτουμε</p><p style="margin:0 0 10px;">\[x_{t+1}=\begin{cases}\tilde x_t,&\text{αν rand}\lt e^{\frac{f(x_t)-f(\tilde x_t)}{ε}},\\ x_t,&\text{αλλιώς.}\end{cases}\]</p><p style="margin:0 0 10px;">Αν η νέα θέση μικραίνει την \(f\), ο εκθέτης είναι θετικός και το βήμα γίνεται πάντα δεκτό. Αν τη μεγαλώνει, γίνεται δεκτό μόνο μερικές φορές, τόσο σπανιότερα όσο μικρότερο είναι το \(ε\). Τα δύο διαγράμματα συγκρίνουν μεγάλο (large) και μικρό (small) \(ε\).</p></div>
</article>
```
Evidence: μεταγραφή εικόνας 3_0· f μικραίνει ⇒ λόγος >1

## 4 — Εισαγωγή στη Στατιστική σε βίντεο: Η λίστα του The Organic Chemistry Tutor
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Τι περιέχει:</strong> η λίστα «Statistics» του καναλιού The Organic Chemistry Tutor, στα αγγλικά. Στον έλεγχό μας περιείχε 102 βίντεο. Το πρώτο, «Introduction to Statistics», δείχνει πώς βρίσκουμε μέση τιμή, διάμεσο, επικρατούσα τιμή, εύρος, τεταρτημόρια και ακραίες τιμές, και πώς φτιάχνουμε θηκόγραμμα, ιστόγραμμα και πίνακα συχνοτήτων.</p><p style="margin:0 0 10px;">Ακολουθούν βίντεο για την τυπική απόκλιση, την πιθανότητα με συνθήκη, το θεώρημα Bayes, τη διωνυμική, την κατανομή Poisson και την κανονική κατανομή, τον νόμο των μεγάλων αριθμών και το κεντρικό οριακό θεώρημα.</p></div>
</article>
```
Evidence: άνοιξε η λίστα (102 videos) και η περιγραφή του πρώτου βίντεο

## 5 — Κανονική κατανομή και καμπύλη Gauss: Διαδραστικό GeoGebra με μ και σ
OLD:
```
Κάντε κλικ <a href="https://www.geogebra.org/m/dscq6duf">εδώ</a>.
```
NEW:
```
<p>Ανοίξτε το διαδραστικό αρχείο GeoGebra του Daniel Mentrard: <a href="https://www.geogebra.org/m/dscq6duf">Κανονική κατανομή και καμπύλη Gauss</a>.</p>
```
Evidence: η σελίδα άνοιξε: «Normal law and Gauss curve», Author: Daniel Mentrard

## 5 — Κανονική κατανομή και καμπύλη Gauss: Διαδραστικό GeoGebra με μ και σ
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Τι δείχνει η εικόνα:</strong> την καμπύλη της κανονικής κατανομής</p><p style="margin:0 0 10px;">\[f(x)=\frac{1}{\sqrt{2πσ^2}}\,e^{-\frac{(x-μ)^2}{2σ^2}}\]</p><p style="margin:0 0 10px;">για \(μ=8\) και \(σ=1{,}22\). Τα ποσοστά ανά λωρίδα πλάτους \(σ\), από το κέντρο προς κάθε πλευρά, είναι περίπου 34,1%, 13,6%, 2,1% και 0,1%.</p><p style="margin:0 0 10px;">Έτσι στο \([μ-σ,μ+σ]\) βρίσκεται περίπου το 68,3% των τιμών, στο \([μ-2σ,μ+2σ]\) το 95,4% και στο \([μ-3σ,μ+3σ]\) το 99,7%. Για \([μ-4σ,μ+4σ]=[3{,}12,\ 12{,}88]\) η εικόνα γράφει 100% λόγω στρογγυλοποίησης· η ακριβέστερη τιμή είναι 99,994%.</p></div>
</article>
```
Evidence: mpmath: 68,269/95,45/99,73/99,994%, λωρίδες 34,13/13,59/2,14/0,13· 8±4·1,22

## 6 — Νόμος των μεγάλων αριθμών: Πείραμα με 420 τυχαία σημεία, αριστερά ή δεξιά
OLD:
```
Κάντε κλικ <a href="https://dl.dropboxusercontent.com/u/77659381/%CE%9C%CE%95%CE%A1%CE%9F%CE%A3%202%CE%BF/%CE%9F%20%CE%BD%CF%8C%CE%BC%CE%BF%CF%82%20%CF%84%CF%89%CE%BD%20%CE%BC%CE%B5%CE%B3%CE%AC%CE%BB%CF%89%CE%BD%20%CE%B1%CF%81%CE%B9%CE%B8%CE%BC%CF%8E%CE%BD.html">εδώ</a>.
```
NEW:
```
Στιγμιότυπο από διαδραστικό πείραμα.
```
Evidence: ο σύνδεσμος dropbox είναι νεκρός· αποσύνδεση

## 6 — Νόμος των μεγάλων αριθμών: Πείραμα με 420 τυχαία σημεία, αριστερά ή δεξιά
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Τι βλέπουμε:</strong> στο πείραμα πέφτουν τυχαία σημεία, είτε στο αριστερό είτε στο δεξί μισό του πλαισίου. Από τα 420 σημεία, 213 έπεσαν αριστερά και 207 δεξιά, άρα η σχετική συχνότητα του «αριστερά» είναι</p><p style="margin:0 0 10px;">\[\frac{213}{420}\approx 0{,}5071=50{,}71\%.\]</p><p style="margin:0 0 10px;"><strong>Ο νόμος των μεγάλων αριθμών</strong> λέει ότι, όσο αυξάνεται το πλήθος \(ν\) των ανεξάρτητων επαναλήψεων, η σχετική συχνότητα πλησιάζει την πιθανότητα, εδώ το 50%. Η τυπική απόκλιση της σχετικής συχνότητας είναι \(\frac{1}{2\sqrt ν}\): για \(ν=420\) είναι περίπου 2,4 ποσοστιαίες μονάδες, οπότε μια απόκλιση 0,71 είναι απολύτως αναμενόμενη.</p></div>
</article>
```
Evidence: 213/420=0,50714· 1/(2√420)=0,0244

## 7 — Σε τι χρησιμεύει η Στατιστική: Βίντεο για την ιατρική και τις επιχειρήσεις
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Για το βίντεο:</strong> «Ο ρόλος της Στατιστικής», από το κανάλι MaTh Me Up, με επιμέλεια και σκίτσα του Φώτη Καραμπουτάκη. Σύμφωνα με την περιγραφή του, η στατιστική μάς βοηθά να βγάζουμε χρήσιμα συμπεράσματα για κάθε είδους φαινόμενα. Οι πηγές που αναφέρει αφορούν τον ρόλο της στην ιατρική, τη βιοστατιστική και τη χρήση της στις επιχειρήσεις.</p></div>
</article>
```
Evidence: τίτλος, κανάλι και περιγραφή από τη σελίδα του βίντεο

## 9 — Διαδοχικός έλεγχος λόγου πιθανοφανειών (SPRT): Πότε σταματάμε τις μετρήσεις;
OLD:
```
<p data-end="1153" data-start="1007" style="text-align: justify;">Στο <strong data-end="1026" data-start="1011"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Airbus+A380&amp;bbid=7136655045781905113&amp;bpid=6862639708502270809" target="_blank">Airbus A380</a></strong>, το <strong data-end="1039" data-start="1031">SPRT</strong> χρησιμοποιείται για την <strong data-end="1084" data-start="1064">ανίχνευση βλαβών</strong> στους <strong data-end="1120" data-start="1091">υδραυλικούς ενεργοποιητές</strong> του συστήματος ελέγχου πτήσης.</p>
```
NEW:
```
<p style="text-align: justify;">Μια παραλλαγή του SPRT έχει δοκιμαστεί σε δεδομένα πτήσης του <strong>Airbus A380</strong> («New sequential probability ratio test: Validation on A380 flight data», <a href="https://doi.org/10.1016/j.conengprac.2013.09.008">Control Engineering Practice</a>), και η ίδια ιδέα έχει μελετηθεί για την ανίχνευση ταλαντωτικών βλαβών σε υδραυλικούς ενεργοποιητές. Το παράδειγμα που ακολουθεί είναι απλουστευμένο.</p>
```
Evidence: εγγραφές Crossref 10.1016/j.conengprac.2013.09.008 και 10.3182/20110828-6-IT-1002.01257

## 9 — Διαδοχικός έλεγχος λόγου πιθανοφανειών (SPRT): Πότε σταματάμε τις μετρήσεις;
OLD:
```
<ul data-end="1557" data-start="1287">
<li data-end="1352" data-start="1287">
<p data-end="1352" data-start="1289"><strong data-end="1309" data-start="1289">Υπόθεση <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>H</mi><mn>0</mn></msub></mrow><annotation encoding="application/x-tex">H_0</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord"><span class="mord mathnormal">H</span><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="sizing reset-size6 size3 mtight"><span class="mord mtight">0</span></span></span><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>:</strong> Ο ενεργοποιητής λειτουργεί <strong data-end="1349" data-start="1337">κανονικά</strong>.</p>
</li>
<li data-end="1409" data-start="1353">
<p data-end="1409" data-start="1355"><strong data-end="1375" data-start="1355">Υπόθεση <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>H</mi><mn>1</mn></msub></mrow><annotation encoding="application/x-tex">H_1</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord"><span class="mord mathnormal">H</span><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="sizing reset-size6 size3 mtight"><span class="mord mtight">1</span></span></span><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>:</strong> Ο ενεργοποιητής έχει <strong data-end="1406" data-start="1397">βλάβη</strong>.</p>
</li>
<li data-end="1557" data-start="1410">
<p data-end="1434" data-start="1412"><strong data-end="1432" data-start="1412">Ανοχή σφάλματος:</strong></p>
<ul data-end="1557" data-start="1437">
<li data-end="1494" data-start="1437">
<p data-end="1494" data-start="1439">Πιθανότητα <strong data-end="1472" data-start="1450">ψευδούς συναγερμού</strong>: <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>α</mi><mo>=</mo><mn>5</mn><mi mathvariant="normal">%</mi></mrow><annotation encoding="application/x-tex">\alpha = 5\%</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">α</span><span class="mspace"></span><span class="mrel">=</span><span class="mspace"></span></span><span class="base"><span class="strut"></span><span class="mord">5%</span></span></span></span></p>
</li>
<li data-end="1557" data-start="1497">
<p data-end="1557" data-start="1499">Πιθανότητα <strong data-end="1534" data-start="1510">μη εντοπισμού βλάβης</strong>: <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>β</mi><mo>=</mo><mn>10</mn><mi mathvariant="normal">%</mi></mrow><annotation encoding="application/x-tex">\beta = 10\%</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">β</span><span class="mspace"></span><span class="mrel">=</span><span class="mspace"></span></span><span class="base"><span class="strut"></span><span class="mord">10%</span></span></span></span>.</p>
</li>
</ul>
</li>
</ul><p data-end="1656" data-start="1559">Παρατηρούμε <strong data-end="1586" data-start="1571">μία μέτρηση</strong> κάθε φορά.<br data-end="1600" data-start="1597" />
Σε κάθε βήμα, υπολογίζουμε τον <strong data-end="1653" data-start="1631">λόγο πιθανοφανειών</strong>:</p><p>









<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi mathvariant="normal">Λ</mi><mi>n</mi></msub><mo>=</mo><mfrac><mrow><mi>P</mi><mo stretchy="false">((δεδομένα)∣</mo><msub><mi>H</mi><mn>1</mn></msub><mo stretchy="false">)</mo></mrow><mrow><mi>P</mi><mo stretchy="false">(δεδομένα)∣</mo><msub><mi>H</mi><mn>0</mn></msub><mo stretchy="false">)​</mo></mrow></mfrac></mrow></semantics></math></span></span></span></p><ul data-end="1964" data-start="1735">
<li data-end="1817" data-start="1735">
<p data-end="1817" data-start="1737"><strong data-end="1743" data-start="1737">Αν</strong> <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi mathvariant="normal">Λ</mi><mi>n</mi></msub><mo>&gt;</mo><mi>A</mi></mrow><annotation encoding="application/x-tex">\Lambda_n &gt; A</annotation></semantics></math></span></span>, <strong data-end="1778" data-start="1765">σταματάμε</strong> και δεχόμαστε ότι υπάρχει <strong data-end="1814" data-start="1805">βλάβη</strong>.</p>
</li>
<li data-end="1916" data-start="1818">
<p data-end="1916" data-start="1820"><strong data-end="1826" data-start="1820">Αν</strong> <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi mathvariant="normal">Λ</mi><mi>n</mi></msub><mo>&lt;</mo><mi>B</mi></mrow><annotation encoding="application/x-tex">\Lambda_n &lt; B</annotation></semantics></math></span></span>, <strong data-end="1861" data-start="1848">σταματάμε</strong> και δεχόμαστε ότι ο ενεργοποιητής είναι <strong data-end="1913" data-start="1902">εντάξει</strong>.</p>
</li>
<li data-end="1964" data-start="1917">
<p data-end="1964" data-start="1919"><strong data-end="1934" data-start="1919">Διαφορετικά</strong>, <strong data-end="1961" data-start="1936">παίρνουμε νέα μέτρηση</strong>.</p>
</li>
</ul><hr data-end="1969" data-start="1966" />
```
NEW:
```
<ul data-end="1557" data-start="1287">
<li data-end="1352" data-start="1287">
<p data-end="1352" data-start="1289"><strong data-end="1309" data-start="1289">Υπόθεση \(H_0\):</strong> Ο ενεργοποιητής λειτουργεί <strong data-end="1349" data-start="1337">κανονικά</strong>.</p>
</li>
<li data-end="1409" data-start="1353">
<p data-end="1409" data-start="1355"><strong data-end="1375" data-start="1355">Υπόθεση \(H_1\):</strong> Ο ενεργοποιητής έχει <strong data-end="1406" data-start="1397">βλάβη</strong>.</p>
</li>
<li data-end="1557" data-start="1410">
<p data-end="1434" data-start="1412"><strong data-end="1432" data-start="1412">Ανοχή σφάλματος:</strong></p>
<ul data-end="1557" data-start="1437">
<li data-end="1494" data-start="1437">
<p data-end="1494" data-start="1439">Πιθανότητα <strong data-end="1472" data-start="1450">ψευδούς συναγερμού</strong>: \(\alpha = 5\%\)</p>
</li>
<li data-end="1557" data-start="1497">
<p data-end="1557" data-start="1499">Πιθανότητα <strong data-end="1534" data-start="1510">μη εντοπισμού βλάβης</strong>: \(\beta = 10\%\).</p>
</li>
</ul>
</li>
</ul><p data-end="1656" data-start="1559">Παρατηρούμε <strong data-end="1586" data-start="1571">μία μέτρηση</strong> κάθε φορά.<br data-end="1600" data-start="1597" />
Σε κάθε βήμα, υπολογίζουμε τον <strong data-end="1653" data-start="1631">λόγο πιθανοφανειών</strong>:</p><p>









\[Λ_n=\frac{P(\text{δεδομένα}\mid H_1)}{P(\text{δεδομένα}\mid H_0)}\]</p><ul data-end="1964" data-start="1735">
<li data-end="1817" data-start="1735">
<p data-end="1817" data-start="1737"><strong data-end="1743" data-start="1737">Αν</strong> \(\Lambda_n \gt A\), <strong data-end="1778" data-start="1765">σταματάμε</strong> και δεχόμαστε ότι υπάρχει <strong data-end="1814" data-start="1805">βλάβη</strong>.</p>
</li>
<li data-end="1916" data-start="1818">
<p data-end="1916" data-start="1820"><strong data-end="1826" data-start="1820">Αν</strong> \(\Lambda_n \lt B\), <strong data-end="1861" data-start="1848">σταματάμε</strong> και δεχόμαστε ότι ο ενεργοποιητής είναι <strong data-end="1913" data-start="1902">εντάξει</strong>.</p>
</li>
<li data-end="1964" data-start="1917">
<p data-end="1964" data-start="1919"><strong data-end="1934" data-start="1919">Διαφορετικά</strong>, <strong data-end="1961" data-start="1936">παίρνουμε νέα μέτρηση</strong>.</p>
</li>
</ul><hr data-end="1969" data-start="1966" />
```
Evidence: μετατροπή διπλού κειμένου KaTeX σε LaTeX, ίδιο νόημα

## 9 — Διαδοχικός έλεγχος λόγου πιθανοφανειών (SPRT): Πότε σταματάμε τις μετρήσεις;
OLD:
```
<ol data-end="2497" data-start="1995">
<li data-end="2207" data-start="1995">
<p data-end="2125" data-start="1998">Για δεδομένα <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>α</mi><mo>=</mo><mn>0.05 και&nbsp;</mn></mrow></semantics></math></span></span><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>β</mi><mo>=</mo><mn>0.10</mn></mrow><annotation encoding="application/x-tex">\beta = 0.10</annotation></semantics></math></span></span>,<br data-end="2057" data-start="2054" />
υπολόγισε τα <strong data-end="2090" data-start="2073">όρια απόφασης</strong> <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>A</mi></mrow><annotation encoding="application/x-tex">A</annotation></semantics></math></span></span>&nbsp;και <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>B</mi></mrow><annotation encoding="application/x-tex">B</annotation></semantics></math></span></span>&nbsp;με τον τύπο:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>A</mi><mo>=</mo><mfrac><mrow><mn>1</mn><mo>−</mo><mi>β</mi></mrow><mi>α</mi></mfrac><mo separator="true">,</mo><mspace width="2em"></mspace><mi>B</mi><mo>=</mo><mfrac><mi>β</mi><mrow><mn>1</mn><mo>−</mo><mi>α​</mi></mrow></mfrac></mrow></semantics></math></span></span></span></li>
<li data-end="2433" data-start="2208">
<p data-end="2266" data-start="2211">Δοκίμασε να εφαρμόσεις το <strong data-end="2245" data-start="2237">SPRT</strong> για τις μετρήσεις:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0.8</mn><mo separator="true">,</mo><mtext>&nbsp;</mtext><mn>1.2</mn><mo separator="true">,</mo><mtext>&nbsp;</mtext><mn>1.6</mn><mo separator="true">,</mo><mtext>&nbsp;</mtext><mn>2.5</mn><mo separator="true">,</mo><mtext>&nbsp;</mtext><mn>2.7</mn><mo separator="true">,</mo><mtext>&nbsp;</mtext><mn>3.0</mn></mrow></semantics></math></span></span></span><p data-end="2433" data-start="2321">(θεώρησε ότι το μοντέλο προβλέπει κανονική κατανομή με μέση τιμή <strong data-end="2393" data-start="2386">1.0</strong> για <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>H</mi><mn>0</mn></msub></mrow><annotation encoding="application/x-tex">H_0</annotation></semantics></math></span></span>&nbsp;και <strong data-end="2417" data-start="2410">2.5</strong> για <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>H</mi><mn>1</mn></msub></mrow><annotation encoding="application/x-tex">H_1</annotation></semantics></math></span></span>).</p>
</li>
<li data-end="2497" data-start="2434">
<p data-end="2497" data-start="2437"><strong data-end="2453" data-start="2437">Σε ποιο βήμα</strong> μπορείς να σταματήσεις <strong data-end="2494" data-start="2477">με βεβαιότητα</strong>;</p>
</li>
</ol>
```
NEW:
```
<ol><li><p>Για \(α=0{,}05\) και \(β=0{,}10\), υπολόγισε τα <strong>όρια απόφασης</strong> \(A\) και \(B\) με τους τύπους:</p>\[A=\frac{1-β}{α},\qquad B=\frac{β}{1-α}.\]</li><li><p>Εφάρμοσε το <strong>SPRT</strong> στις μετρήσεις:</p>\[0{,}8,\ \ 1{,}2,\ \ 1{,}6,\ \ 2{,}5,\ \ 2{,}7,\ \ 3{,}0\]<p>Θεώρησε ότι οι μετρήσεις είναι ανεξάρτητες και ακολουθούν κανονική κατανομή με τυπική απόκλιση <strong>1</strong> και μέση τιμή <strong>1,0</strong> αν ισχύει η \(H_0\), ή <strong>2,5</strong> αν ισχύει η \(H_1\).</p></li><li><p><strong>Σε ποιο βήμα</strong> σταματάς και ποια υπόθεση δέχεσαι;</p></li></ol><details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Τα όρια είναι \(A=\frac{0{,}90}{0{,}05}=18\) και \(B=\frac{0{,}10}{0{,}95}\approx 0{,}1053\), με \(\ln A\approx 2{,}890\) και \(\ln B\approx -2{,}2513\).</p><p style="margin:0 0 10px;">Κάθε μέτρηση \(x\) προσθέτει στον λογάριθμο του λόγου</p><p style="margin:0 0 10px;">\[\begin{aligned}&\frac{(x-1)^2-(x-2{,}5)^2}{2}\\&\quad=1{,}5\,(x-1{,}75).\end{aligned}\]</p><p style="margin:0 0 10px;">Τα αθροίσματα είναι \(-1{,}425\) στο 1ο βήμα, \(-2{,}250\) στο 2ο (οριακά πάνω από το \(\ln B\)) και \(-2{,}475\) στο 3ο.</p><p style="margin:0 0 10px;">Σταματάμε στο <strong>3ο βήμα</strong> και δεχόμαστε την \(H_0\). Οι τρεις τελευταίες μετρήσεις, που μοιάζουν με βλάβη, δεν εξετάζονται καθόλου. Αυτό είναι το τίμημα της γρήγορης απόφασης: δεν είναι βέβαιη, απλώς οι πιθανότητες λάθους κρατούνται περίπου στα επίπεδα \(α\) και \(β\).</p></details>
```
Evidence: script: A=18, B=0,10526· αθροίσματα −1,425, −2,250, −2,475· έλειπε η σ, προστέθηκε σ=1

## 9 — Διαδοχικός έλεγχος λόγου πιθανοφανειών (SPRT): Πότε σταματάμε τις μετρήσεις;
OLD:
```
<strong data-end="2516" data-start="2508">Hint</strong>
```
NEW:
```
<strong>Υπόδειξη</strong>
```
Evidence: μετάφραση

## 9 — Διαδοχικός έλεγχος λόγου πιθανοφανειών (SPRT): Πότε σταματάμε τις μετρήσεις;
OLD:
```
σε ασφαλές συμπέρασμα.
```
NEW:
```
σε συμπέρασμα με ελεγχόμενο σφάλμα.
```
Evidence: ο έλεγχος δίνει σφάλματα α, β, όχι βεβαιότητα

## 10 — Τυπική απόκλιση δείγματος: Ο τύπος με n − 1 και ένα απλό παράδειγμα
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Ο τύπος της εικόνας:</strong> η τυπική απόκλιση ενός δείγματος είναι</p><p style="margin:0 0 10px;">\[s_x=\sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar x)^2}{n-1}},\]</p><p style="margin:0 0 10px;">όπου \(n\) το πλήθος των δεδομένων, \(x_i\) κάθε τιμή και \(\bar x\) η μέση τιμή τους. Στην κανονική κατανομή περίπου το 68% των τιμών απέχει από τη μέση τιμή το πολύ μία τυπική απόκλιση, το 95% το πολύ δύο και το 99,7% το πολύ τρεις.</p><p style="margin:0 0 10px;"><strong>Παράδειγμα:</strong> για τις τιμές 2, 4, 6 είναι \(\bar x=4\) και \(s_x=\sqrt{\frac{4+0+4}{2}}=2\).</p><p style="margin:0 0 10px;">Στα σχολικά βιβλία της Γ΄ Λυκείου ο παρονομαστής είναι \(ν\) αντί για \(ν-1\). Τότε το ίδιο παράδειγμα δίνει \(\sqrt{\frac{8}{3}}\approx 1{,}63\).</p></div>
</article>
```
Evidence: μεταγραφή εικόνας· stdev(2,4,6)=2, pstdev=1,633· τύπος με ν: άσκηση 36, εικόνα 36_7

## 11 — Δημοσκόπηση του Literary Digest (1936): Γιατί έπεσε έξω με 2,38 εκατ. απαντήσεις
OLD:
```
Επιστράφηκαν στο περιοδικό 2.300.000 ερωτηματολόγια και από αυτά προέκυψε ότι θα κέρδιζε ο Λάντον με αναλογία ψήφων 3 προς 2 έναντι του Ρούζβελτ.
```
NEW:
```
Επιστράφηκαν στο περιοδικό περίπου 2,38 εκατομμύρια ερωτηματολόγια και από αυτά προέκυψε ότι θα κέρδιζε ο Λάντον με περίπου 57% των ψήφων έναντι του Ρούζβελτ.
```
Evidence: Wikipedia (1936 election, The Literary Digest): 2,38 εκατ. απαντήσεις, 57,08%· το «3 προς 2» θα ήταν 60%

## 11 — Δημοσκόπηση του Literary Digest (1936): Γιατί έπεσε έξω με 2,38 εκατ. απαντήσεις
OLD:
```
</article>
```
NEW:
```
<details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Το δείγμα ήταν τεράστιο αλλά όχι <strong>αντιπροσωπευτικό</strong>. Οι λίστες (αναγνώστες του περιοδικού, ιδιοκτήτες αυτοκινήτων, κάτοχοι τηλεφώνου) περιείχαν δυσανάλογα πολλούς ανθρώπους με υψηλότερο εισόδημα, που έκλιναν προς τον Λάντον.</p><p style="margin:0 0 10px;">Επιπλέον, απάντησε μόνο ένας στους τέσσερις περίπου (2,38 από τα 10 εκατομμύρια), οπότε μετρούσε και το ποιοι επέλεξαν να απαντήσουν. Το μεγάλο μέγεθος μικραίνει το τυχαίο σφάλμα, δεν διορθώνει όμως ένα μεροληπτικό δείγμα.</p></details>
</article>
```
Evidence: Wikipedia «The Literary Digest»· 2,38/10=23,8%

## 12 — Οι επαναστάσεις της υπολογιστικής στατιστικής: Διάλεξη του Πέτρου Δελλαπόρτα
OLD:
```
<p data-end="969" data-start="833">📍 Δείτε το εδώ →<br data-end="853" data-start="850" />
🔗 <a class="decorated-link" data-end="969" data-start="856" href="https://www.blod.gr/lectures/oi-epanastaseis-tis-ypologistikis-statistikis/" rel="noopener" target="_new">https://thalesandfriends.org/el/2025/11/27/vinteo-apo-tin-ekdilosi-oi-epanastaseis-tis-ypologistikis-statistikis/<span aria-hidden="true" class="ms-0.5 inline-block align-middle leading-none"><svg class="block h-[0.75em] w-[0.75em] stroke-current stroke-[0.75]" data-rtl-flip="" fill="currentColor" height="20" viewbox="0 0 20 20" width="20" xmlns="http://www.w3.org/2000/svg"><path d="M14.3349 13.3301V6.60645L5.47065 15.4707C5.21095 15.7304 4.78895 15.7304 4.52925 15.4707C4.26955 15.211 4.26955 14.789 4.52925 14.5293L13.3935 5.66504H6.66011C6.29284 5.66504 5.99507 5.36727 5.99507 5C5.99507 4.63273 6.29284 4.33496 6.66011 4.33496H14.9999L15.1337 4.34863C15.4369 4.41057 15.665 4.67857 15.665 5V13.3301C15.6649 13.6973 15.3672 13.9951 14.9999 13.9951C14.6327 13.9951 14.335 13.6973 14.3349 13.3301Z"></path></svg></span></a></p>
```
NEW:
```
<p>Η ομιλία διαρκεί περίπου 55 λεπτά και συνοδεύεται από διαφάνειες.<br />🔗 <a href="https://www.blod.gr/lectures/oi-epanastaseis-tis-ypologistikis-statistikis/" rel="noopener" target="_blank">Δείτε το βίντεο της διάλεξης στο Bodossaki Lectures on Demand (blod.gr)</a></p>
```
Evidence: το κείμενο του συνδέσμου έδειχνε άλλη διεύθυνση· blod.gr: διάρκεια 00:55:16

## 12 — Οι επαναστάσεις της υπολογιστικής στατιστικής: Διάλεξη του Πέτρου Δελλαπόρτα
OLD:
```
<p data-end="1030" data-start="999">🔗 <a class="decorated-link" data-end="1030" data-start="1002" href="https://thalesandfriends.org" rel="noopener" target="_new">https://thalesandfriends.org<span aria-hidden="true" class="ms-0.5 inline-block align-middle leading-none"><svg class="block h-[0.75em] w-[0.75em] stroke-current stroke-[0.75]" data-rtl-flip="" fill="currentColor" height="20" viewbox="0 0 20 20" width="20" xmlns="http://www.w3.org/2000/svg"><path d="M14.3349 13.3301V6.60645L5.47065 15.4707C5.21095 15.7304 4.78895 15.7304 4.52925 15.4707C4.26955 15.211 4.26955 14.789 4.52925 14.5293L13.3935 5.66504H6.66011C6.29284 5.66504 5.99507 5.36727 5.99507 5C5.99507 4.63273 6.29284 4.33496 6.66011 4.33496H14.9999L15.1337 4.34863C15.4369 4.41057 15.665 4.67857 15.665 5V13.3301C15.6649 13.6973 15.3672 13.9951 14.9999 13.9951C14.6327 13.9951 14.335 13.6973 14.3349 13.3301Z"></path></svg></span></a></p>
```
NEW:
```
<p>🔗 <a href="https://thalesandfriends.org/el/2025/11/27/vinteo-apo-tin-ekdilosi-oi-epanastaseis-tis-ypologistikis-statistikis/" rel="noopener" target="_blank">Η ανακοίνωση της ομάδας ΘΑΛΗΣ + ΦΙΛΟΙ για την εκδήλωση</a></p>
```
Evidence: η σελίδα της ανακοίνωσης άνοιξε (200)

## 13 — Στατιστική Β΄ Λυκείου: Λύσεις των ασκήσεων του Φακέλου Μαθητή (PDF του ΙΕΠ)
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Τι περιέχει το αρχείο:</strong> τις λύσεις των ασκήσεων του Φακέλου Μαθητή/Μαθήτριας «Στατιστική» για τη Β΄ Γενικού Λυκείου, 27 σελίδες, Ινστιτούτο Εκπαιδευτικής Πολιτικής, 2019. Εκπόνηση: Δημήτριος Διαμαντίδης.</p><p style="margin:0 0 10px;">Έχει τρεις ενότητες: πληθυσμός, δείγμα και μεταβλητές (3.1), παρουσίαση στατιστικών δεδομένων (3.2), και μέτρα θέσης και μεταβλητότητας με θηκόγραμμα και συντελεστή μεταβλητότητας (3.3). Πριν από κάθε λύση υπάρχει και η εκφώνηση.</p></div>
</article>
```
Evidence: άνοιξε το PDF: 27 σελίδες, εξώφυλλο και περιεχόμενα

## 16 — Άθροισμα 2020 διαδοχικών ζυγών ακεραίων με διάμεσο 2021
OLD:
```
</article>
```
NEW:
```
<details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Σε άρτιο πλήθος διαδοχικών ζυγών αριθμών η διάμεσος είναι το ημιάθροισμα των δύο μεσαίων, εδώ \(\frac{2020+2022}{2}=2021\).</p><p style="margin:0 0 10px;">Οι αριθμοί είναι συμμετρικοί ως προς τη διάμεσο, άρα και η μέση τιμή τους είναι 2021. Επομένως το άθροισμα είναι \(2020\cdot 2021=\mathbf{4\,082\,420}\).</p></details>
</article>
```
Evidence: script: άθροισμα των 2020 αριθμών = 4082420, διάμεσος 2021

## 17 — Επικρατούσα τιμή σε ομαδοποιημένα δεδομένα: Εύρεση από το ιστόγραμμα
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Ο τύπος που προκύπτει από το σχήμα:</strong> έστω \(L\) το αριστερό άκρο της επικρατούσας κλάσης, \(c\) το πλάτος της, \(Δ_1\) η διαφορά της συχνότητάς της από την προηγούμενη κλάση και \(Δ_2\) από την επόμενη. Από τα όμοια τρίγωνα \(ΖΑΒ\) και \(ΖΓΔ\) παίρνουμε</p><p style="margin:0 0 10px;">\[M_0=L+\frac{Δ_1}{Δ_1+Δ_2}\cdot c.\]</p><p style="margin:0 0 10px;"><strong>Παράδειγμα:</strong> για επικρατούσα κλάση \([20,25)\) με συχνότητα 18 και γειτονικές συχνότητες 10 και 14 είναι \(Δ_1=8\), \(Δ_2=4\), άρα \(M_0=20+\frac{8}{12}\cdot 5\approx 23{,}3\).</p></div>
</article>
```
Evidence: τομή ευθειών: Δ1(1−t)=Δ2t ⇒ t=Δ1/(Δ1+Δ2)· 20+40/12=23,33

## 18 — Μέσος όρος 69% σε 7 τεστ: Πόσο ανεβαίνει αν σβηστεί το χειρότερο;
OLD:
```
ποια είναι η υψηλότερος μέσος όρος στα υπόλοιπα έξι τεστ;
```
NEW:
```
ποιος είναι ο υψηλότερος δυνατός μέσος όρος στα υπόλοιπα έξι τεστ; (Κάθε τεστ βαθμολογείται από $0$ έως $100$.)
```
Evidence: διόρθωση γένους· το κάτω όριο 0 χρειάζεται για τη λύση

## 18 — Μέσος όρος 69% σε 7 τεστ: Πόσο ανεβαίνει αν σβηστεί το χειρότερο;
OLD:
```
</article>
```
NEW:
```
<details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Το άθροισμα των επτά βαθμών είναι \(7\cdot 69=483\). Ο μέσος όρος των υπόλοιπων έξι γίνεται μέγιστος όταν το τεστ που παραλείπεται έχει βαθμό 0. Τότε είναι \(\frac{483}{6}=\mathbf{80{,}5\%}\), τιμή που επιτυγχάνεται, π.χ. με έξι βαθμούς 80,5.</p></details>
</article>
```
Evidence: 483/6=80,5 ≤100

## 19 — Τι είναι ο μέσος όρος και πώς υπολογίζεται: Απλά παραδείγματα
OLD:
```
ότι έχετε τρία φίλους
```
NEW:
```
ότι έχετε τρεις φίλους
```
Evidence: ορθογραφία

## 20 — Ημερίδα Στατιστικής στη Βέροια (2017): Τα θέματα του Νικολάου Φαρμάκη
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Η αφίσα γράφει:</strong> Ελληνική Μαθηματική Εταιρεία, Παράρτημα Ημαθίας. Ημερίδα, Κυριακή 12/02/2017, ώρα 11:00, στην Αίθουσα Δημοτικού Συμβουλίου του Δήμου Βέροιας.</p><p style="margin:0 0 10px;">Ομιλητής: Νικόλαος Φαρμάκης, Αναπληρωτής Καθηγητής του Τμήματος Μαθηματικών του Α.Π.Θ.</p><ol><li>Οι κατανομές και ο συντελεστής μεταβλητότητας μέσα από δειγματοληψία: πολυωνυμική προσέγγιση.</li><li>Μαθηματικά και Στατιστική στην Καθημερινή Χρήση.</li></ol></div>
</article>
```
Evidence: μεταγραφή της αφίσας 20_0

## 21 — Μαθηματικά Γενικής Παιδείας Γ΄ Λυκείου: Θέματα ενδοσχολικών ανά κεφάλαιο (PDF)
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Τι περιέχει το αρχείο:</strong> το συμπιεσμένο αρχείο (zip) έχει ένα PDF 37 σελίδων με τίτλο «Τράπεζα Θεμάτων Γ΄ Γενικής». Ξεκινά με ομαδοποιημένα θέματα θεωρίας (ορισμοί, αποδείξεις, ερωτήσεις Σωστό–Λάθος με τις μονάδες τους) και συνεχίζει με αριθμημένα θέματα ασκήσεων.</p></div>
</article>
```
Evidence: το zip άνοιξε: 1 PDF, 37 σελίδες, θέματα θεωρίας και ασκήσεων

## 22 — Κάθε αριθμός n γραμμένος n φορές, από το 1 ως το 200: Ποια είναι η διάμεσος;
OLD:
```
</article>
```
NEW:
```
<details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Το πλήθος των αριθμών είναι \(1+2+\dots+200=\frac{200\cdot 201}{2}=20\,100\), οπότε η διάμεσος είναι το ημιάθροισμα του 10 050ού και του 10 051ου.</p><p style="margin:0 0 10px;">Οι αριθμοί από το 1 έως το \(n\) καταλαμβάνουν \(\frac{n(n+1)}{2}\) θέσεις: έως το 141 είναι 10 011 και έως το 142 είναι 10 153. Άρα και οι δύο μεσαίοι είναι ίσοι με 142 και η διάμεσος είναι <strong>142</strong>.</p></details>
</article>
```
Evidence: script: median=142, πλήθος 20100, 141·142/2=10011, 142·143/2=10153

## 23 — Καμπύλες συχνοτήτων: Κανονική, ομοιόμορφη και ασύμμετρη κατανομή
OLD:
```
και ότι το πλάτος των κλάσεων
```
NEW:
```
και το πλάτος των κλάσεων
```
Evidence: σύνταξη

## 25 — Συμμετρία της κανονικής κατανομής: Μέση τιμή, διάμεσος και κορυφή συμπίπτουν
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Τι δείχνει το σχήμα:</strong> η καμπύλη της κανονικής κατανομής είναι συμμετρική (symmetry) ως προς την ευθεία \(x=μ\). Γι' αυτό το 50% των τιμών βρίσκεται αριστερά και το 50% δεξιά, και η μέση τιμή (mean), η διάμεσος (median) και η επικρατούσα τιμή (mode) συμπίπτουν στο \(μ\).</p><p style="margin:0 0 10px;">Στο διάστημα από \(μ-σ\) έως \(μ+σ\) βρίσκεται περίπου το 68% των τιμών, από \(μ-2σ\) έως \(μ+2σ\) το 95% και από \(μ-3σ\) έως \(μ+3σ\) το 99,7%.</p><p style="margin:0 0 10px;">Αφαιρώντας, στις δύο κόκκινες λωρίδες μαζί μένει περίπου το 27%, δηλαδή 13,5% στην καθεμία, και στις δύο μπλε μαζί περίπου το 4,7%.</p></div>
</article>
```
Evidence: mpmath 68,27/95,45/99,73· 95−68=27, 99,7−95=4,7

## 26 — Κατανομή του IQ στον πληθυσμό και το όριο 130 για τη Mensa
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Τι δείχνει το διάγραμμα:</strong> η κατανομή των βαθμολογιών IQ με μέσο όρο 100. Οι γραμμές στα 55, 70, 85, 100, 115, 130 και 145 απέχουν 15 μονάδες, δηλαδή μία τυπική απόκλιση.</p><p style="margin:0 0 10px;">Περίπου το 68% του πληθυσμού έχει βαθμολογία από 85 έως 115 και το 95% από 70 έως 130. Τα επιμέρους ποσοστά είναι περίπου 34%, 14%, 2% και 0,1% σε κάθε πλευρά.</p><p style="margin:0 0 10px;"><strong>Το βέλος</strong> δείχνει το όριο εισόδου στη Mensa, το 130. Η οργάνωση ζητά βαθμολογία στο 98ο εκατοστημόριο ή πάνω, και πράγματι στην κανονική κατανομή η πιθανότητα για τιμή πάνω από \(μ+2σ=130\) είναι περίπου 2,3%. Σε τεστ με άλλη κλίμακα το όριο είναι άλλος αριθμός, π.χ. 132 στο Stanford–Binet.</p></div>
</article>
```
Evidence: mpmath: P(Z>2)=2,275%· Wikipedia «Mensa International»: 98ο εκατοστημόριο, 130 Wechsler, 132 Stanford–Binet

## 27 — Από το ραβδόγραμμα στο κυκλικό διάγραμμα: Βρείτε τη γωνία x
OLD:
```
</article>
```
NEW:
```
<div style="text-align:justify;">Στο ραβδόγραμμα οι τιμές \(A\), \(B\), \(C\) έχουν συχνότητες 6, 2 και 4. Τα ίδια δεδομένα παριστάνονται στο κυκλικό διάγραμμα και \(x\) είναι η γωνία του τομέα \(C\).</div><details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Το σύνολο είναι \(6+2+4=12\), άρα</p><p style="margin:0 0 10px;">\[x=\frac{4}{12}\cdot 360^\circ=\mathbf{120^\circ}.\]</p><p style="margin:0 0 10px;">Οι άλλοι δύο τομείς έχουν γωνίες \(180^\circ\) για το \(A\) και \(60^\circ\) για το \(B\).</p></details>
</article>
```
Evidence: μεταγραφή εικόνας· 6,2,4 → 180°,60°,120°

## 28 — Κυκλικό διάγραμμα: Πώς βρίσκουμε τη γωνία κάθε τομέα από τη συχνότητα
OLD:
```
ενός κυκλικού τμήματος στο
```
NEW:
```
ενός κυκλικού τομέα στο
```
Evidence: τομέας, όχι τμήμα, όπως στην προηγούμενη πρόταση

## 28 — Κυκλικό διάγραμμα: Πώς βρίσκουμε τη γωνία κάθε τομέα από τη συχνότητα
OLD:
```
\[a_i=ν_i\cdot{\frac{360^0}{ν}}=360^0\cdot{f_i}\]
```
NEW:
```
\[α_i=ν_i\cdot\frac{360^\circ}{ν}=360^\circ\cdot f_i\]
```
Evidence: ίδιο σύμβολο α_i και μοίρες αντί για εκθέτη 0

## 28 — Κυκλικό διάγραμμα: Πώς βρίσκουμε τη γωνία κάθε τομέα από τη συχνότητα
OLD:
```
για $i=1,2,....κ$.
```
NEW:
```
για $i=1,2,\dots,κ$. Για παράδειγμα, αν $10$ από τις $40$ παρατηρήσεις έχουν την τιμή $x_1$, ο τομέας της έχει γωνία $10\cdot\frac{360^\circ}{40}=90^\circ$.
```
Evidence: 10·360/40=90

## 29 — Μέθοδος ελαχίστων τετραγώνων: Legendre, Gauss και ένα παράδειγμα ευθείας
OLD:
```
με την οποία ελαχιστοποιούνται τα σφάλματα στις μετρήσεις. Περιγράφηκε πρώτη φορά το 1796 από τον
```
NEW:
```
που επιλέγει τις τιμές για τις οποίες το άθροισμα των τετραγώνων των σφαλμάτων γίνεται ελάχιστο. Τη συνδέουμε συνήθως με τον
```
Evidence: ακριβής ορισμός· το 1796 δεν στηρίζεται σε πηγή

## 29 — Μέθοδος ελαχίστων τετραγώνων: Legendre, Gauss και ένα παράδειγμα ευθείας
OLD:
```
ο οποίος ήταν τότε 18 χρονών, αλλά ο ίδιος τη δημοσίευσε το 1809
```
NEW:
```
ο οποίος δήλωσε ότι τη χρησιμοποιούσε από το 1795, αλλά τη δημοσίευσε το 1809
```
Evidence: Wikipedia «Least squares», «Carl Friedrich Gauss»: από το 1794 ή 1795

## 29 — Μέθοδος ελαχίστων τετραγώνων: Legendre, Gauss και ένα παράδειγμα ευθείας
OLD:
```
Παρ’ όλα αυτά γνωρίζουμε ότι η πρώτη ανακάλυψη της μεθόδου έγινε από τον Gauss.
```
NEW:
```
Έτσι ξέσπασε διαμάχη προτεραιότητας: ο Legendre δημοσίευσε πρώτος τη μέθοδο, ενώ ο Gauss υποστήριζε ότι την είχε βρει νωρίτερα.
```
Evidence: Wikipedia «Least squares»: priority dispute with Legendre

## 29 — Μέθοδος ελαχίστων τετραγώνων: Legendre, Gauss και ένα παράδειγμα ευθείας
OLD:
```
Ο Gauss για να εξηγήσει τη μέθοδο επινόησε την λεγόμενη
```
NEW:
```
Ο Gauss συνέδεσε τη μέθοδο με τις πιθανότητες μέσω της λεγόμενης
```
Evidence: Wikipedia «Least squares»· πρώτη μορφή της καμπύλης είχε ο de Moivre (1733)

## 29 — Μέθοδος ελαχίστων τετραγώνων: Legendre, Gauss και ένα παράδειγμα ευθείας
OLD:
```
«καμπάνα» του  Gauss
```
NEW:
```
«καμπάνας» του  Gauss
```
Evidence: πτώση, μετά την προηγούμενη αλλαγή

## 29 — Μέθοδος ελαχίστων τετραγώνων: Legendre, Gauss και ένα παράδειγμα ευθείας
OLD:
```
μια συνάρτηση που έχει σχήμα καμπάνας
```
NEW:
```
μιας συνάρτησης που έχει σχήμα καμπάνας
```
Evidence: πτώση, μετά την προηγούμενη αλλαγή

## 29 — Μέθοδος ελαχίστων τετραγώνων: Legendre, Gauss και ένα παράδειγμα ευθείας
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Παράδειγμα:</strong> για τα σημεία \((1,2)\), \((2,3)\), \((3,5)\), \((4,6)\) η ευθεία \(y=ax+b\) με το μικρότερο άθροισμα τετραγώνων έχει</p><p style="margin:0 0 10px;">\[a=\frac{\sum (x_i-\bar x)(y_i-\bar y)}{\sum (x_i-\bar x)^2}=\frac{7}{5}=1{,}4,\]</p><p style="margin:0 0 10px;">\[b=\bar y-a\bar x=4-1{,}4\cdot 2{,}5=0{,}5.\]</p><p style="margin:0 0 10px;">Άρα \(y=1{,}4x+0{,}5\).</p><p style="margin:0 0 10px;"><strong>Η εικόνα</strong> δείχνει την κανονική κατανομή: στις λωρίδες πλάτους \(σ\) βρίσκονται περίπου το 34,1%, το 13,6% και το 2,15% των τιμών σε κάθε πλευρά, δηλαδή συνολικά 68,2%, 95,4% και 99,7%.</p></div>
</article>
```
Evidence: linear_regression: κλίση 1,4, σταθερά 0,5 (Sxy=7, Sxx=5)· 34,13/13,59/2,14%

## 30 — Μέση τιμή δείγματος: Οι τρεις τύποι με παρατηρήσεις, συχνότητες και fᵢ
OLD:
```
"άθροισμα των $t_1$ από
```
NEW:
```
"άθροισμα των $t_i$ από
```
Evidence: ο δείκτης του αθροίσματος είναι i

## 30 — Μέση τιμή δείγματος: Οι τρεις τύποι με παρατηρήσεις, συχνότητες και fᵢ
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Οι τρεις τύποι των εικόνων:</strong></p><p style="margin:0 0 10px;">\[\bar x=\frac{t_1+t_2+\dots+t_ν}{ν}=\frac{1}{ν}\sum_{i=1}^{ν}t_i\]</p><p style="margin:0 0 10px;">\[\begin{aligned}\bar x&=\frac{x_1ν_1+x_2ν_2+\dots+x_κν_κ}{ν_1+ν_2+\dots+ν_κ}\\&=\frac{1}{ν}\sum_{i=1}^{κ}x_iν_i\end{aligned}\]</p><p style="margin:0 0 10px;">\[\bar x=\sum_{i=1}^{κ}x_i\frac{ν_i}{ν}=\sum_{i=1}^{κ}x_if_i,\]</p><p style="margin:0 0 10px;">όπου \(f_i\) οι σχετικές συχνότητες.</p><p style="margin:0 0 10px;"><strong>Παράδειγμα:</strong> για τις παρατηρήσεις 2, 2, 5, 7 είναι \(\bar x=\frac{2\cdot 2+5\cdot 1+7\cdot 1}{4}=4\).</p></div>
</article>
```
Evidence: μεταγραφή εικόνων 30_0–30_2· (4+5+7)/4=4

## 31 — Διάμεσος: Ορισμός, άρτιο ή περιττό πλήθος και ομαδοποιημένα δεδομένα
OLD:
```
πολύ $50%$ των
```
NEW:
```
πολύ $50\%$ των
```
Evidence: το % μέσα σε math χωρίς \ κόβει τον τύπο

## 31 — Διάμεσος: Ορισμός, άρτιο ή περιττό πλήθος και ομαδοποιημένα δεδομένα
OLD:
```
πολύ $50% $ των
```
NEW:
```
πολύ $50\%$ των
```
Evidence: το % μέσα σε math χωρίς \ κόβει τον τύπο

## 31 — Διάμεσος: Ορισμός, άρτιο ή περιττό πλήθος και ομαδοποιημένα δεδομένα
OLD:
```
έτσι ώστε το $50%$
```
NEW:
```
έτσι ώστε το $50\%$
```
Evidence: το % μέσα σε math χωρίς \ κόβει τον τύπο

## 31 — Διάμεσος: Ορισμός, άρτιο ή περιττό πλήθος και ομαδοποιημένα δεδομένα
OLD:
```
$F_i = 50%$
```
NEW:
```
$F_i = 50\%$
```
Evidence: το % μέσα σε math χωρίς \ κόβει τον τύπο

## 31 — Διάμεσος: Ορισμός, άρτιο ή περιττό πλήθος και ομαδοποιημένα δεδομένα
OLD:
```
$Α$ ($50%$
```
NEW:
```
$Α$ ($50\%$
```
Evidence: το % μέσα σε math χωρίς \ κόβει τον τύπο

## 31 — Διάμεσος: Ορισμός, άρτιο ή περιττό πλήθος και ομαδοποιημένα δεδομένα
OLD:
```
του ύψους των μαθητών στον πίνακα 9 και το
```
NEW:
```
του ύψους (σε cm) ενός δείγματος μαθητών και το
```
Evidence: ο πίνακας 9 δεν υπάρχει στην ανάρτηση

## 31 — Διάμεσος: Ορισμός, άρτιο ή περιττό πλήθος και ομαδοποιημένα δεδομένα
OLD:
```
με την πολυγωνική γραμμή, σχήμα 13.
```
NEW:
```
με την πολυγωνική γραμμή, στο παρακάτω σχήμα.
```
Evidence: το «σχήμα 13» είναι η εικόνα της ανάρτησης

## 31 — Διάμεσος: Ορισμός, άρτιο ή περιττό πλήθος και ομαδοποιημένα δεδομένα
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Πώς βγαίνει το 173:</strong> από το σχήμα, η αθροιστική σχετική συχνότητα είναι 25% στο 168 και 55% στο 174. Με γραμμική παρεμβολή στην κλάση \([168,174)\)</p><p style="margin:0 0 10px;">\[\begin{aligned}δ&=168+\frac{50-25}{55-25}\cdot 6\\&=168+5=173.\end{aligned}\]</p></div>
</article>
```
Evidence: 168+6·25/30=173, τιμές από την εικόνα 31_0

## 32 — Επικρατούσα τιμή σε μη ομαδοποιημένα δεδομένα: Μία, πολλές ή καμία
OLD:
```
δεν έχουμε επικρατούσα τιμή.</div>
```
NEW:
```
δεν έχουμε επικρατούσα τιμή. Μπορεί όμως να υπάρχουν και περισσότερες από μία: στις παρατηρήσεις $1, 2, 2, 3, 5, 5$ επικρατούσες τιμές είναι το $2$ και το $5$.</div>
```
Evidence: συχνότητες 1,2,1,2: μέγιστη στα 2 και 5

## 35 — Τυπική απόκλιση και μέση τιμή από τις ρίζες της f(x) = 2x² − λx + 8
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Η εκφώνηση σε κείμενο:</strong></p><p style="margin:0 0 10px;">Δίνεται η συνάρτηση \(f(x)=2x^2-λx+8\), \(λ\gt 8\), η οποία έχει ρίζες τους αριθμούς \(\frac1s\) και \(\bar x\), όπου \(s\ne 0\) η τυπική απόκλιση και \(\bar x\gt 1\) η μέση τιμή των τιμών ενός δείγματος.</p><p style="margin:0 0 10px;">α. Να δείξετε ότι το δείγμα δεν είναι ομοιογενές.</p><p style="margin:0 0 10px;">β. Αν η ελάχιστη τιμή της \(f\) είναι \(-\frac{225}{8}\), να δείξετε ότι \(s=2\) και \(\bar x=8\).</p><p style="margin:0 0 10px;">γ. Με αυτές τις τιμές, πόσο πρέπει τουλάχιστον να αυξηθούν οι τιμές του δείγματος ώστε να γίνει ομοιογενές;</p></div><details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;"><strong>α.</strong> Το γινόμενο των ριζών είναι \(\frac{\bar x}{s}=\frac{8}{2}=4\), άρα \(CV=\frac{s}{\bar x}=25\%\gt 10\%\).</p><p style="margin:0 0 10px;"><strong>β.</strong> Το ελάχιστο είναι \(8-\frac{λ^2}{8}=-\frac{225}{8}\), οπότε \(λ^2=289\) και, αφού \(λ\gt 8\), \(λ=17\). Οι ρίζες της \(2x^2-17x+8\) είναι \(8\) και \(\frac12\). Επειδή \(\bar x\gt 1\), έχουμε \(\bar x=8\) και \(\frac1s=\frac12\), δηλαδή \(s=2\).</p><p style="margin:0 0 10px;"><strong>γ.</strong> Αν προσθέσουμε \(c\gt 0\) σε όλες τις τιμές, η \(s\) δεν αλλάζει: \(\frac{2}{8+c}\le\frac1{10}\iff c\ge 12\). Χρειάζεται αύξηση <strong>τουλάχιστον 12</strong>.</p></details>
</article>
```
Evidence: sympy: λ=17, ρίζες 1/2 και 8· 2/20=10%

## 36 — Άθροισμα κύβων (x − tᵢ)³ με πέντε παρατηρήσεις: Εύρεση της διακύμανσης
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Η εκφώνηση σε κείμενο:</strong></p><p style="margin:0 0 10px;">Έστω \(t_1,t_2,t_3,t_4,t_5\) οι παρατηρήσεις ενός δείγματος, που δεν είναι όλες ίσες μεταξύ τους, \(\bar x\) η μέση τιμή τους και \(s^2\) η διακύμανση. Θεωρούμε τη συνάρτηση</p><p style="margin:0 0 10px;">\[\begin{aligned}f(x)&=(x-t_1)^3+(x-t_2)^3\\&\quad+\dots+(x-t_5)^3,\ x\in\mathbb R.\end{aligned}\]</p><p style="margin:0 0 10px;">α) Να δείξετε ότι η \(f\) είναι γνησίως αύξουσα.</p><p style="margin:0 0 10px;">β) Αν η \(f'(x)\) παρουσιάζει ελάχιστο το \(f'(6)=30\), i) να δείξετε ότι \(s=\sqrt2\) και ii) να υπολογίσετε το άθροισμα των τετραγώνων των παρατηρήσεων.</p><p style="margin:0 0 10px;">Δίνεται: \(s^2=\frac1ν\left[\sum_{i=1}^{ν}t_i^2-\frac{\left(\sum_{i=1}^{ν}t_i\right)^2}{ν}\right]\).</p></div><details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;"><strong>α)</strong> \(f'(x)=3\sum_{i=1}^{5}(x-t_i)^2\gt 0\) για κάθε \(x\), αφού οι \(t_i\) δεν είναι όλες ίσες και δεν μηδενίζονται όλοι οι όροι μαζί.</p><p style="margin:0 0 10px;"><strong>β) i)</strong> \(f''(x)=6\left(5x-\sum t_i\right)=30(x-\bar x)\), άρα η \(f'\) έχει ελάχιστο στο \(\bar x\), δηλαδή \(\bar x=6\). Τότε \(30=f'(6)=3\cdot 5s^2\), οπότε \(s^2=2\) και \(s=\sqrt2\).</p><p style="margin:0 0 10px;"><strong>ii)</strong> \(\sum t_i^2=5(s^2+\bar x^2)\) \(=5(2+36)=\mathbf{190}\).</p></details>
</article>
```
Evidence: 15s²=30 ⇒ s²=2· 5(2+36)=190

## 37 — Εφαπτόμενες της f(x) = x ln x σε πέντε σημεία: Μέση τιμή και εύρος κλίσεων
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Η εκφώνηση σε κείμενο:</strong></p><p style="margin:0 0 10px;">Δίνεται η συνάρτηση \(f(x)=x\ln x\), \(x\gt 0\).</p><p style="margin:0 0 10px;">α) Να μελετήσετε την \(f\) ως προς τη μονοτονία και τα ακρότατα.</p><p style="margin:0 0 10px;">β) Τα σημεία \(A_1(x_1,y_1)\), \(A_2(x_2,y_2)\), …, \(A_5(x_5,y_5)\), με</p><p style="margin:0 0 10px;">\[0\lt x_1\lt x_2\lt x_3\lt x_4\lt x_5\lt\frac1e,\]</p><p style="margin:0 0 10px;">ανήκουν στη γραφική παράσταση της \(f\) και \(x_1x_2x_3x_4x_5=e^{-22}\). 1) Να βρείτε τη μέση τιμή των συντελεστών διεύθυνσης των εφαπτομένων στα σημεία αυτά. 2) Να βρείτε το εύρος τους, αν επιπλέον \(x_5=e^5x_1\).</p></div><details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;"><strong>α)</strong> \(f'(x)=\ln x+1\). Η \(f\) είναι γνησίως φθίνουσα στο \(\left(0,\frac1e\right]\) και γνησίως αύξουσα στο \(\left[\frac1e,+\infty\right)\), με ελάχιστο \(f\left(\frac1e\right)=-\frac1e\).</p><p style="margin:0 0 10px;"><strong>β) 1)</strong> Οι συντελεστές είναι \(\ln x_i+1\), άρα η μέση τιμή τους είναι</p><p style="margin:0 0 10px;">\[\begin{aligned}&\frac{\ln(x_1x_2x_3x_4x_5)+5}{5}\\&\quad=\frac{-22+5}{5}=\mathbf{-3{,}4}.\end{aligned}\]</p><p style="margin:0 0 10px;"><strong>2)</strong> Η \(f'\) είναι γνησίως αύξουσα, οπότε το εύρος είναι \(f'(x_5)-f'(x_1)=\ln\frac{x_5}{x_1}=\ln e^5=\mathbf{5}\).</p></details>
</article>
```
Evidence: (−22+5)/5=−3,4· ln e⁵=5

## 38 — Συνάρτηση με μέση τιμή και τυπική απόκλιση: Μέγεθος δείγματος, ομοιογένεια
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Η εκφώνηση σε κείμενο:</strong></p><p style="margin:0 0 10px;">Οι παρατηρήσεις \(t_1,t_2,\dots,t_ν\) ενός δείγματος μεγέθους \(ν\) έχουν μέση τιμή \(\bar x\) και τυπική απόκλιση \(s\). Θεωρούμε τη συνάρτηση</p><p style="margin:0 0 10px;">\[f(x)=x\ln x-\bar x\ln x+2s,\ x\gt 0.\]</p><p style="margin:0 0 10px;">Η γραφική παράσταση της \(f\) διέρχεται από το \(A(e,e)\) και η εφαπτομένη της στο \(x_0=1\) είναι παράλληλη στον άξονα \(x'x\).</p><p style="margin:0 0 10px;">Α) Να βρείτε το \(s\) και το \(\bar x\). Β) Να αποδείξετε ότι το δείγμα δεν είναι ομοιογενές. Γ) Αν η κατανομή είναι κανονική και 54 παρατηρήσεις βρίσκονται στο \((1{,}5,\,2)\), να βρείτε i) το μέγεθος του δείγματος και ii) το πλήθος των παρατηρήσεων στο \((0,2)\). Δ) Να βρείτε την ελάχιστη θετική τιμή του \(c\) που πρέπει να προστεθεί σε κάθε παρατήρηση ώστε το δείγμα να γίνει ομοιογενές.</p></div><details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;"><strong>Α)</strong> \(f(e)=e-\bar x+2s=e\) δίνει \(\bar x=2s\). Επίσης \(f'(x)=\ln x+1-\frac{\bar x}{x}\) και \(f'(1)=1-\bar x=0\). Άρα \(\bar x=1\) και \(s=0{,}5\).</p><p style="margin:0 0 10px;"><strong>Β)</strong> \(CV=\frac{0{,}5}{1}=50\%\gt 10\%\).</p><p style="margin:0 0 10px;"><strong>Γ)</strong> Το \((1{,}5,\,2)\) είναι το \((\bar x+s,\bar x+2s)\) και περιέχει περίπου το \(\frac{95\%-68\%}{2}=13{,}5\%\), οπότε \(ν=\frac{54}{0{,}135}=\mathbf{400}\). Το \((0,2)\) είναι το \((\bar x-2s,\bar x+2s)\) και περιέχει το 95%, δηλαδή <strong>380</strong> παρατηρήσεις.</p><p style="margin:0 0 10px;"><strong>Δ)</strong> \(\frac{0{,}5}{1+c}\le\frac1{10}\iff c\ge 4\). Η ελάχιστη τιμή είναι \(c=\mathbf{4}\).</p></details>
</article>
```
Evidence: sympy: x̄=1, s=1/2· 54/0,135=400· 0,95·400=380· 0,5/5=10%

## 39 — Δείγμα 30 παρατηρήσεων με μέση τιμή 31: Μεταβολές, διακύμανση, συντελεστής CV
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Η εκφώνηση σε κείμενο:</strong></p><p style="margin:0 0 10px;">Έστω δείγμα 30 παρατηρήσεων \(t_1,\dots,t_{30}\) με μέση τιμή \(\bar x=31\).</p><p style="margin:0 0 10px;">Α. Να βρείτε τον αριθμό \(c\) που, αν προστεθεί σε κάθε παρατήρηση, δίνει παρατηρήσεις \(y_1,\dots,y_{30}\) με μέση τιμή \(\bar y=40\).</p><p style="margin:0 0 10px;">Β. Αν πέντε από τις παρατηρήσεις \(t_i\) μειωθούν κατά 2 και δέκα αυξηθούν κατά 4, προκύπτουν οι \(z_1,\dots,z_{30}\). i) Να βρείτε τη μέση τιμή \(\bar z\). ii) Να βρείτε τη διακύμανση και την τυπική απόκλιση, αν \(\sum_{i=1}^{30}z_i^2=31800\). iii) Είναι το δείγμα ομοιογενές;</p><p style="margin:0 0 10px;">Γ. Δίνονται οι παρατηρήσεις \(x_1,\dots,x_ν\) μιας μεταβλητής \(X\) με \(\bar x=1\), και οι</p><p style="margin:0 0 10px;">\[y_i=αx_i+β,\qquad t_i=-\frac1αx_i-\frac1β,\]</p><p style="margin:0 0 10px;">με \(i=1,\dots,ν\), \(α\gt 0\), \(β\ne 0\). Να αποδείξετε ότι \(β\cdot CV_y+α\cdot CV_t=0\), όπου \(CV_y\), \(CV_t\) οι συντελεστές μεταβολής των \(Y\) και \(T\).</p></div><details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;"><strong>Α.</strong> \(\bar y=\bar x+c\), άρα \(c=40-31=\mathbf{9}\).</p><p style="margin:0 0 10px;"><strong>Β.</strong> i) \(\bar z=31+\frac{-5\cdot 2+10\cdot 4}{30}=\mathbf{32}\). ii) \(s_z^2=\frac{31800}{30}-32^2\) \(=1060-1024=\mathbf{36}\), άρα \(s_z=\mathbf{6}\). iii) \(CV=\frac{6}{32}=18{,}75\%\gt 10\%\), οπότε δεν είναι ομοιογενές.</p><p style="margin:0 0 10px;"><strong>Γ.</strong> Αν \(s\) είναι η τυπική απόκλιση της \(X\) και \(α+β\ne 0\), τότε</p><p style="margin:0 0 10px;">\[\begin{aligned}\bar y&=α+β,& s_y&=αs,\\ \bar t&=-\frac{α+β}{αβ},& s_t&=\frac{s}{α}.\end{aligned}\]</p><p style="margin:0 0 10px;">Με \(CV=\frac{s}{\text{μέση τιμή}}\) παίρνουμε \(CV_y=\frac{αs}{α+β}\) και \(CV_t=-\frac{βs}{α+β}\), οπότε \(β\,CV_y+α\,CV_t=0\).</p><p style="margin:0 0 10px;"><em>Προσοχή:</em> η ισότητα ισχύει όταν ο συντελεστής μεταβολής κρατά το πρόσημο της μέσης τιμής. Αν στον παρονομαστή βάλουμε την απόλυτη τιμή της, η σχέση δεν ισχύει για \(β\gt 0\) (εφόσον \(s\ne 0\)).</p></details>
</article>
```
Evidence: 31800/30−32²=36· τυχαίες τιμές: με πρόσημο 0, με |μέση τιμή| και β>0 μη μηδενικό

## 40 — Ομοιογένεια του δείγματος 2, 4, 6, 8 και δύο αποδείξεις με μέση τιμή
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Η εκφώνηση σε κείμενο:</strong></p><p style="margin:0 0 10px;">Α. Σε ένα δείγμα οι παρατηρήσεις μιας μεταβλητής \(X\) είναι \(x_1=2\), \(x_2=4\), \(x_3=6\), \(x_4=8\). Να εξετάσετε αν το δείγμα είναι ομοιογενές.</p><p style="margin:0 0 10px;">Β. Οι παρατηρήσεις \(x_1,x_2,\dots,x_ν\) μιας μεταβλητής \(X\) έχουν μέση τιμή \(\bar x\) και τυπική απόκλιση \(S\). Αν \(y_i=\frac{2x_i-3\bar x}{S}\), \(i=1,2,\dots,ν\), είναι οι παρατηρήσεις μιας μεταβλητής \(Ψ\), να αποδείξετε ότι \(\bar y=-\frac{1}{CV_x}\).</p><p style="margin:0 0 10px;">Γ. Οι παρατηρήσεις \(x_1,x_2,\dots,x_ν\) έχουν τυπική απόκλιση μηδέν και μέση τιμή \(\bar x\). Αν για κάθε \(x\in\mathbb R\) ισχύει</p><p style="margin:0 0 10px;">\[\begin{aligned}&f^2(x)+g^2(x)+\bar x^2\\&\quad=2\bar x f(x)-x_1^2+2x_νg(x),\end{aligned}\]</p><p style="margin:0 0 10px;">να αποδείξετε ότι \(f(x)=g(x)\) για κάθε \(x\in\mathbb R\).</p></div><details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;"><strong>Α.</strong> \(\bar x=5\) και \(S^2=\frac{9+1+1+9}{4}=5\), άρα \(CV=\frac{\sqrt5}{5}\approx 44{,}7\%\gt 10\%\). Το δείγμα δεν είναι ομοιογενές.</p><p style="margin:0 0 10px;"><strong>Β.</strong> \(\bar y=\frac{2\bar x-3\bar x}{S}=-\frac{\bar x}{S}=-\frac{1}{CV_x}\).</p><p style="margin:0 0 10px;"><strong>Γ.</strong> Τυπική απόκλιση μηδέν σημαίνει ότι όλες οι παρατηρήσεις είναι ίσες με \(\bar x\), άρα \(x_1=x_ν=\bar x\). Η σχέση γράφεται</p><p style="margin:0 0 10px;">\[\left(f(x)-\bar x\right)^2+\left(g(x)-\bar x\right)^2=0,\]</p><p style="margin:0 0 10px;">οπότε \(f(x)=g(x)=\bar x\) για κάθε \(x\in\mathbb R\).</p></details>
</article>
```
Evidence: pvariance=5, CV=0,447· αριθμητικός έλεγχος του Β· ανάπτυγμα τετραγώνων στο Γ

## 41 — Στατιστική ΕΠΑΛ: Από το πολύγωνο συχνοτήτων στη μέση τιμή και τη διάμεσο
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Τα στοιχεία του πολυγώνου:</strong> οι κορυφές του έχουν τετμημένες 47,5 · 52,5 · 57,5 · 62,5 · 67,5 · 72,5 (βάρος σε Kg) και αντίστοιχα ύψη \(f_i\%\) ίσα με 0, 15, 40, 25, 20, 0. Οι κλάσεις έχουν πλάτος 5.</p></div><details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;"><strong>α.</strong> Πάνω από 65 Kg βρίσκεται το 20%, άρα \(0{,}20\,ν=8\) και \(ν=40\).</p><div style="overflow-x:auto;"><table style="border-collapse:collapse;margin:10px auto;text-align:center;"><tr><th style="border:1px solid #cfd8dc;padding:6px;">Κλάσεις</th><th style="border:1px solid #cfd8dc;padding:6px;">\(x_i\)</th><th style="border:1px solid #cfd8dc;padding:6px;">\(ν_i\)</th><th style="border:1px solid #cfd8dc;padding:6px;">\(f_i\%\)</th><th style="border:1px solid #cfd8dc;padding:6px;">\(N_i\)</th><th style="border:1px solid #cfd8dc;padding:6px;">\(F_i\%\)</th></tr><tr><td style="border:1px solid #cfd8dc;padding:6px;">[50, 55)</td><td style="border:1px solid #cfd8dc;padding:6px;">52,5</td><td style="border:1px solid #cfd8dc;padding:6px;">6</td><td style="border:1px solid #cfd8dc;padding:6px;">15</td><td style="border:1px solid #cfd8dc;padding:6px;">6</td><td style="border:1px solid #cfd8dc;padding:6px;">15</td></tr><tr><td style="border:1px solid #cfd8dc;padding:6px;">[55, 60)</td><td style="border:1px solid #cfd8dc;padding:6px;">57,5</td><td style="border:1px solid #cfd8dc;padding:6px;">16</td><td style="border:1px solid #cfd8dc;padding:6px;">40</td><td style="border:1px solid #cfd8dc;padding:6px;">22</td><td style="border:1px solid #cfd8dc;padding:6px;">55</td></tr><tr><td style="border:1px solid #cfd8dc;padding:6px;">[60, 65)</td><td style="border:1px solid #cfd8dc;padding:6px;">62,5</td><td style="border:1px solid #cfd8dc;padding:6px;">10</td><td style="border:1px solid #cfd8dc;padding:6px;">25</td><td style="border:1px solid #cfd8dc;padding:6px;">32</td><td style="border:1px solid #cfd8dc;padding:6px;">80</td></tr><tr><td style="border:1px solid #cfd8dc;padding:6px;">[65, 70)</td><td style="border:1px solid #cfd8dc;padding:6px;">67,5</td><td style="border:1px solid #cfd8dc;padding:6px;">8</td><td style="border:1px solid #cfd8dc;padding:6px;">20</td><td style="border:1px solid #cfd8dc;padding:6px;">40</td><td style="border:1px solid #cfd8dc;padding:6px;">100</td></tr><tr><td style="border:1px solid #cfd8dc;padding:6px;">Σύνολο</td><td style="border:1px solid #cfd8dc;padding:6px;"></td><td style="border:1px solid #cfd8dc;padding:6px;">40</td><td style="border:1px solid #cfd8dc;padding:6px;">100</td><td style="border:1px solid #cfd8dc;padding:6px;"></td><td style="border:1px solid #cfd8dc;padding:6px;"></td></tr></table></div><p style="margin:0 0 10px;"><strong>β.</strong> Η μέση τιμή είναι</p><p style="margin:0 0 10px;">\[\begin{aligned}\bar x&=52{,}5\cdot 0{,}15+57{,}5\cdot 0{,}40\\&\quad+62{,}5\cdot 0{,}25+67{,}5\cdot 0{,}20\\&=\mathbf{60}\text{ Kg}.\end{aligned}\]</p><p style="margin:0 0 10px;">Το 50% βρίσκεται στην κλάση \([55,60)\), οπότε η διάμεσος είναι \(δ=55+\frac{50-15}{40}\cdot 5=\mathbf{59{,}375}\text{ Kg}\).</p><p style="margin:0 0 10px;"><strong>γ.</strong> Μέχρι τα 68 Kg είναι το \(80\%+\frac{68-65}{5}\cdot 20\%=\mathbf{92\%}\) των μαθητών (με ομοιόμορφη κατανομή μέσα στις κλάσεις).</p></details>
</article>
```
Evidence: script: ν=40, 6/16/10/8, x̄=60, δ=59,375, 92%

## 42 — Στατιστική Γ΄ ΕΠΑΛ: Βιβλιομάθημα 67 σελίδων με θεωρία, θέματα και λύσεις (PDF)
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Τι περιέχει το αρχείο:</strong> PDF 67 σελίδων του Βαγγέλη Νικολακάκη (2017), δεύτερο από τρία βιβλιομαθήματα επανάληψης για τα Μαθηματικά της Γ΄ ΕΠΑΛ, αφιερωμένο στο κεφάλαιο της Στατιστικής.</p><p style="margin:0 0 10px;">Έχει ερωτήσεις θεωρίας με απαντήσεις και αποδείξεις, ερωτήσεις Σωστό–Λάθος με τις απαντήσεις τους, θέματα προσομοίωσης επιπέδου εξετάσεων και στο τέλος τις λύσεις τους.</p></div>
</article>
```
Evidence: άνοιξε το PDF: 67 σελίδες, εξώφυλλο, πρόλογος, περιεχόμενα

## 43 — Ποιος μεγάλος στατιστικός είναι στη φωτογραφία; Στο γραφείο του, το 1910
OLD:
```
</article>
```
NEW:
```
<details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Είναι ο <strong>Karl Pearson</strong> (1857–1936), στο γραφείο του, σε φωτογραφία του 1910. Ήταν Βρετανός μαθηματικός και βιοστατιστικός, και σε αυτόν αποδίδεται η θεμελίωση της μαθηματικής στατιστικής. Το 1911 ίδρυσε στο University College London το πρώτο πανεπιστημιακό τμήμα στατιστικής στον κόσμο.</p><p style="margin:0 0 10px;">Το όνομά του έχουν ο συντελεστής συσχέτισης Pearson και ο έλεγχος \(χ^2\) του Pearson.</p></details>
</article>
```
Evidence: ίδια φωτογραφία με το «Karl Pearson, 1910» της Wikipedia (σύγκριση εικόνων)· βιογραφικά από το ίδιο λήμμα

## 44 — Ο μέσος όρος βρίσκεται πάντα ανάμεσα στο ελάχιστο και στο μέγιστο
OLD:
```
<p data-end="383" data-start="243">Αν γνωρίζουμε τον μέσο όρο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mover accent="true"><mi>x</mi><mo>ˉ</mo></mover></mrow><annotation encoding="application/x-tex">\bar{x}</annotation></semantics></math></span></span>&nbsp;ενός συνόλου αριθμών <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>x</mi><mn>1</mn></msub><mo separator="true">,</mo><msub><mi>x</mi><mn>2</mn></msub><mo separator="true">,</mo><mo>…</mo><mo separator="true">,</mo><msub><mi>x</mi><mi>n</mi></msub></mrow><annotation encoding="application/x-tex">x_1, x_2, \dots, x_n</annotation></semantics></math></span></span>, τότε μπορούμε εύκολα να βρούμε και το άθροισμά τους:</p><p>

<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>x</mi><mn>1</mn></msub><mo>+</mo><msub><mi>x</mi><mn>2</mn></msub><mo>+</mo><mo>⋯</mo><mo>+</mo><msub><mi>x</mi><mi>n</mi></msub><mo>=</mo><mi>n</mi><mo>⋅</mo><mover accent="true"><mi>x</mi><mo>ˉ</mo></mover></mrow><annotation encoding="application/x-tex">x_1 + x_2 + \dots + x_n = n \cdot \bar{x}</annotation></semantics></math></span></span></span></p><p data-end="612" data-start="432">Για παράδειγμα, το γνωστό άθροισμα των ακεραίων από το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn></mrow><annotation encoding="application/x-tex">1</annotation></semantics></math></span></span>&nbsp;έως το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi></mrow><annotation encoding="application/x-tex">n</annotation></semantics></math></span></span>&nbsp;μπορεί να προκύψει πανέξυπνα:<br data-end="538" data-start="535" />
ο μέσος όρος τους είναι <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mstyle displaystyle="true" scriptlevel="0"><mfrac><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow><mn>2</mn></mfrac></mstyle></mrow><annotation encoding="application/x-tex">\dfrac{n+1}{2}</annotation></semantics></math></span></span>&nbsp;και υπάρχουν <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi></mrow><annotation encoding="application/x-tex">n</annotation></semantics></math></span></span>&nbsp;όροι, άρα:<span></span></p><!--more--><p></p><p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mo>+</mo><mn>2</mn><mo>+</mo><mo>⋯</mo><mo>+</mo><mi>n</mi><mo>=</mo><mi>n</mi><mo>⋅</mo><mfrac><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow><mn>2</mn></mfrac><mo>=</mo><mfrac><mrow><mi>n</mi><mo stretchy="false">(</mo><mi>n</mi><mo>+</mo><mn>1</mn><mo stretchy="false">)</mo></mrow><mn>2​</mn></mfrac></mrow></semantics></math></span></span></span></p><p data-end="760" data-start="680">Αντίστοιχα, το άθροισμα των ακεραίων από <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi></mrow><annotation encoding="application/x-tex">a</annotation></semantics></math></span></span>&nbsp;έως <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>b</mi></mrow><annotation encoding="application/x-tex">b</annotation></semantics></math></span></span>&nbsp;δίνεται από τον τύπο:</p><p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo>+</mo><mo stretchy="false">(</mo><mi>a</mi><mo>+</mo><mn>1</mn><mo stretchy="false">)</mo><mo>+</mo><mo>⋯</mo><mo>+</mo><mi>b</mi><mo>=</mo><mfrac><mrow><mo stretchy="false">(</mo><mi>b</mi><mo>−</mo><mi>a</mi><mo>+</mo><mn>1</mn><mo stretchy="false">)</mo><mo stretchy="false">(</mo><mi>a</mi><mo>+</mo><mi>b</mi><mo stretchy="false">)</mo></mrow><mn>2​</mn></mfrac></mrow></semantics></math></span></span></span></p><hr data-end="818" data-start="815" /><h3 data-end="855" data-start="820"><strong data-end="853" data-start="824">Το Θεώρημα του Μέσου Όρου: Πάντα Ανάμεσα στο Ελάχιστο και το Μέγιστο!</strong></h3><blockquote data-end="941" data-start="856">
<p data-end="941" data-start="858">Αν <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mover accent="true"><mi>x</mi><mo>ˉ</mo></mover></mrow><annotation encoding="application/x-tex">\bar{x}</annotation></semantics></math></span></span>&nbsp;είναι ο μέσος όρος του συνόλου <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">{</mo><msub><mi>x</mi><mn>1</mn></msub><mo separator="true">,</mo><msub><mi>x</mi><mn>2</mn></msub><mo separator="true">,</mo><mo>…</mo><mo separator="true">,</mo><msub><mi>x</mi><mi>n</mi></msub><mo stretchy="false">}</mo></mrow><annotation encoding="application/x-tex">\{x_1, x_2, \dots, x_n\}</annotation></semantics></math></span></span>, τότε:</p>
</blockquote><p>


<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>min</mi><mo>⁡</mo><mo stretchy="false">(</mo><msub><mi>x</mi><mi>i</mi></msub><mo stretchy="false">)</mo><mo>≤</mo><mover accent="true"><mi>x</mi><mo>ˉ</mo></mover><mo>≤</mo><mi>max</mi><mo>⁡</mo><mo stretchy="false">(</mo><msub><mi>x</mi><mi>i</mi></msub><mo stretchy="false">)</mo></mrow></semantics></math></span></span></span></p><p data-end="1075" data-start="986">Δηλαδή, ο μέσος όρος βρίσκεται <strong data-end="1026" data-start="1017">πάντα</strong> ανάμεσα στη μικρότερη και στη μεγαλύτερη τιμή.</p><ul data-end="1194" data-start="1076">
<li data-end="1142" data-start="1076">
<p data-end="1142" data-start="1078">Αν όλοι οι αριθμοί είναι ίσοι, τότε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>min</mi><mo>⁡</mo><mo>=</mo><mover accent="true"><mi>x</mi><mo>ˉ</mo></mover><mo>=</mo><mi>max</mi><mo>⁡</mo></mrow><annotation encoding="application/x-tex">\min = \bar{x} = \max</annotation></semantics></math></span></span>.</p>
</li>
<li data-end="1194" data-start="1143">
<p data-end="1194" data-start="1145">Αν όχι, τότε οι τρεις τιμές είναι διαφορετικές.</p>
</li>
</ul><hr data-end="1199" data-start="1196" /><h3 data-end="1253" data-start="1201"><strong data-end="1251" data-start="1205">Σταθμισμένος Μέσος Όρος (Weighted Average)</strong></h3><p data-end="1321" data-start="1254">Σε πολλές εφαρμογές, κάθε τιμή έχει διαφορετική βαρύτητα <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>w</mi><mi>i</mi></msub></mrow><annotation encoding="application/x-tex">w_i</annotation></semantics></math></span></span>:</p><p>




<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mover accent="true"><mi>x</mi><mo>ˉ</mo></mover><mo>=</mo><mfrac><mrow><msub><mi>w</mi><mn>1</mn></msub><msub><mi>x</mi><mn>1</mn></msub><mo>+</mo><msub><mi>w</mi><mn>2</mn></msub><msub><mi>x</mi><mn>2</mn></msub><mo>+</mo><mo>⋯</mo><mo>+</mo><msub><mi>w</mi><mi>n</mi></msub><msub><mi>x</mi><mi>n</mi></msub></mrow><mrow><msub><mi>w</mi><mn>1</mn></msub><mo>+</mo><msub><mi>w</mi><mn>2</mn></msub><mo>+</mo><mo>⋯</mo><mo>+</mo><msub><mi>w</mi><mi>n​</mi></msub></mrow></mfrac></mrow></semantics></math></span></span></span></p><p data-end="1444" data-start="1403">Αν τα βάρη αθροίζονται στο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn></mrow><annotation encoding="application/x-tex">1</annotation></semantics></math></span></span>, τότε:</p><p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mover accent="true"><mi>x</mi><mo>ˉ</mo></mover><mo>=</mo><msub><mi>w</mi><mn>1</mn></msub><msub><mi>x</mi><mn>1</mn></msub><mo>+</mo><msub><mi>w</mi><mn>2</mn></msub><msub><mi>x</mi><mn>2</mn></msub><mo>+</mo><mo>⋯</mo><mo>+</mo><msub><mi>w</mi><mi>n</mi></msub><msub><mi>x</mi><mi>n​</mi></msub></mrow></semantics></math></span></span></span></p>
```
NEW:
```
<p data-end="383" data-start="243">Αν γνωρίζουμε τον μέσο όρο \(\bar{x}\)&nbsp;ενός συνόλου αριθμών \(x_1, x_2, \dots, x_n\), τότε μπορούμε εύκολα να βρούμε και το άθροισμά τους:</p><p>

\[x_1 + x_2 + \dots + x_n = n \cdot \bar{x}\]</p><p data-end="612" data-start="432">Για παράδειγμα, το γνωστό άθροισμα των ακεραίων από το \(1\)&nbsp;έως το \(n\)&nbsp;μπορεί να προκύψει πανέξυπνα:<br data-end="538" data-start="535" />
ο μέσος όρος τους είναι \(\dfrac{n+1}{2}\)&nbsp;και υπάρχουν \(n\)&nbsp;όροι, άρα:<span></span></p><!--more--><p></p><p>
\[\begin{aligned}1+2+\dots+n&=n\cdot\frac{n+1}{2}\\&=\frac{n(n+1)}{2}\end{aligned}\]</p><p data-end="760" data-start="680">Αντίστοιχα, το άθροισμα των ακεραίων από \(a\)&nbsp;έως \(b\)&nbsp;δίνεται από τον τύπο:</p><p>
\[\begin{aligned}&a+(a+1)+\dots+b\\&\quad=\frac{(b-a+1)(a+b)}{2}\end{aligned}\]</p><hr data-end="818" data-start="815" /><h3 data-end="855" data-start="820"><strong data-end="853" data-start="824">Το Θεώρημα του Μέσου Όρου: Πάντα Ανάμεσα στο Ελάχιστο και το Μέγιστο!</strong></h3><blockquote data-end="941" data-start="856">
<p data-end="941" data-start="858">Αν \(\bar{x}\)&nbsp;είναι ο μέσος όρος του συνόλου \(\{x_1, x_2, \dots, x_n\}\), τότε:</p>
</blockquote><p>


\[\min(x_i)\le\bar x\le\max(x_i)\]</p><p data-end="1075" data-start="986">Δηλαδή, ο μέσος όρος βρίσκεται <strong data-end="1026" data-start="1017">πάντα</strong> ανάμεσα στη μικρότερη και στη μεγαλύτερη τιμή.</p><ul data-end="1194" data-start="1076">
<li data-end="1142" data-start="1076">
<p data-end="1142" data-start="1078">Αν όλοι οι αριθμοί είναι ίσοι, τότε \(\min = \bar{x} = \max\).</p>
</li>
<li data-end="1194" data-start="1143">
<p data-end="1194" data-start="1145">Αν όχι, τότε οι ανισότητες είναι αυστηρές: \(\min\lt\bar x\lt\max\).</p>
</li>
</ul><hr data-end="1199" data-start="1196" /><h3 data-end="1253" data-start="1201"><strong data-end="1251" data-start="1205">Σταθμισμένος Μέσος Όρος (Weighted Average)</strong></h3><p data-end="1321" data-start="1254">Σε πολλές εφαρμογές, κάθε τιμή έχει διαφορετική βαρύτητα \(w_i\gt 0\):</p><p>




\[\bar x=\frac{w_1x_1+w_2x_2+\dots+w_nx_n}{w_1+w_2+\dots+w_n}\]</p><p data-end="1444" data-start="1403">Αν τα βάρη αθροίζονται στο \(1\), τότε:</p><p>
\[\bar x=w_1x_1+w_2x_2+\dots+w_nx_n\]</p>
```
Evidence: μετατροπή διπλού KaTeX σε LaTeX· τύποι ελεγμένοι αριθμητικά

## 44 — Ο μέσος όρος βρίσκεται πάντα ανάμεσα στο ελάχιστο και στο μέγιστο
OLD:
```
<p data-end="1668" data-start="1494">Μια ιδιαίτερη περίπτωση είναι όταν τα <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>w</mi><mi>i</mi></msub></mrow><annotation encoding="application/x-tex">w_i</annotation></semantics></math></span></span>&nbsp;αντιστοιχούν σε πιθανότητες· τότε ο μέσος όρος γίνεται <strong data-end="1615" data-start="1595">αναμενόμενη τιμή</strong> — έννοια που συναντάμε συχνά στη θεωρία πιθανοτήτων.
```
NEW:
```
<p data-end="1668" data-start="1494">Μια ιδιαίτερη περίπτωση είναι όταν τα \(w_i\)&nbsp;αντιστοιχούν σε πιθανότητες· τότε ο μέσος όρος γίνεται <strong data-end="1615" data-start="1595">αναμενόμενη τιμή</strong> — έννοια που συναντάμε συχνά στη θεωρία πιθανοτήτων.
```
Evidence: μετατροπή διπλού KaTeX σε LaTeX

## 45 — Αγγλικά 63%, Πληροφορική 60%: Πόσοι μαθητές δεν παρακολουθούν κανένα;
OLD:
```
Αγγλικά ανάμεσα</div>
```
NEW:
```
Αγγλικά ανάμεσα σε αυτούς που παρακολουθούν Πληροφορική είναι διπλάσιο από το ποσοστό των μαθητών που παρακολουθούν Αγγλικά ανάμεσα σε αυτούς που δεν παρακολουθούν Πληροφορική.</div>
```
Evidence: η εικόνα έκοβε την πρόταση στη μέση

## 45 — Αγγλικά 63%, Πληροφορική 60%: Πόσοι μαθητές δεν παρακολουθούν κανένα;
OLD:
```
<div style="text-align: justify;">σε αυτούς που παρακολουθούν Πληροφορική είναι διπλάσιο από το ποσοστό των μαθητών που παρακολουθούν Αγγλικά ανάμεσα σε αυτούς που δεν παρακολουθούν Πληροφορική.</div><div style="text-align: justify;">Βρείτε
```
NEW:
```
<div style="text-align: justify;">Βρείτε
```
Evidence: το κείμενο μεταφέρθηκε πάνω από την εικόνα

## 45 — Αγγλικά 63%, Πληροφορική 60%: Πόσοι μαθητές δεν παρακολουθούν κανένα;
OLD:
```
</article>
```
NEW:
```
<details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Έστω \(x\) το ποσοστό όσων παρακολουθούν Αγγλικά ανάμεσα σε αυτούς που δεν παρακολουθούν Πληροφορική. Τότε ανάμεσα σε όσους παρακολουθούν Πληροφορική είναι \(2x\), και</p><p style="margin:0 0 10px;">\[\begin{aligned}0{,}60\cdot 2x+0{,}40\cdot x&=0{,}63\\ x&=0{,}39375.\end{aligned}\]</p><p style="margin:0 0 10px;">Ούτε το ένα ούτε το άλλο παρακολουθεί το \(0{,}40\,(1-0{,}39375)=0{,}2425\), δηλαδή το <strong>24,25%</strong> των μαθητών.</p></details>
</article>
```
Evidence: κλάσματα: x=63/160, 0,4(1−x)=0,2425

## 46 — Κάτω των 25 ετών το 80% των γυναικών και το 40% των ανδρών: Πόσοι οι άνδρες;
OLD:
```
</article>
```
NEW:
```
<details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Έστω \(x\) το ποσοστό των ανδρών (ως δεκαδικός). Τότε</p><p style="margin:0 0 10px;">\[\begin{aligned}0{,}8(1-x)+0{,}4x&=0{,}5\\0{,}4x&=0{,}3\\x&=0{,}75.\end{aligned}\]</p><p style="margin:0 0 10px;">Οι άνδρες είναι το <strong>75%</strong> των εργαζομένων.</p></details>
</article>
```
Evidence: sympy: x=3/4

## 47 — Ίδια μέση ηλικία μετά από 4 χρόνια: Πόσο νεότερο είναι το νέο μέλος;
OLD:
```
</article>
```
NEW:
```
<details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Αν δεν είχε γίνει καμία αλλαγή, το άθροισμα των ηλικιών των 10 μελών θα είχε αυξηθεί σε 4 χρόνια κατά \(10\cdot 4=40\). Αφού ο μέσος όρος, άρα και το άθροισμα, έμεινε ίδιος, η αντικατάσταση το μείωσε κατά 40. Το νέο μέλος είναι <strong>40 χρόνια</strong> μικρότερο από αυτό που αντικατέστησε.</p></details>
</article>
```
Evidence: 10·4=40

## 48 — Ανανάς ή μπανάνα; Πόσοι μαθητές δεν προτιμούν κανένα από τα δύο
OLD:
```
</article>
```
NEW:
```
<details style="background:#f1f8e9;border-left:5px solid #7cb342;border-radius:10px;clear:both;margin:24px 0;padding:14px 20px;text-align:left;"><summary style="cursor:pointer;font-weight:700;">Απάντηση</summary><p style="margin:0 0 10px;">Έστω \(n\) οι μαθητές που δεν τους αρέσει κανένα από τα δύο φρούτα. Το σύνολο είναι \(60+48+n=108+n\).</p><p style="margin:0 0 10px;">Αν προσθέσουμε όσους δεν τους αρέσει ο ανανάς και όσους δεν τους αρέσει η μπανάνα, οι 48 μετριούνται μία φορά και οι \(n\) δύο:</p><p style="margin:0 0 10px;">\[\begin{aligned}0{,}3(108+n)+36&=48+2n\\1{,}7n&=20{,}4\\n&=12.\end{aligned}\]</p><p style="margin:0 0 10px;">Άρα <strong>12 μαθητές</strong>. Επαλήθευση: σύνολο 120, δεν τους αρέσει ο ανανάς σε \(24+12=36=30\%\cdot 120\), και η μπανάνα σε \(24+12=36\).</p></details>
</article>
```
Evidence: sympy: n=12, σύνολο 120

## 49 — Σταθμικός μέσος: Ο τύπος με συντελεστές βαρύτητας και ένα παράδειγμα
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Ο τύπος της εικόνας:</strong></p><p style="margin:0 0 10px;">\[\begin{aligned}\bar x&=\frac{x_1w_1+x_2w_2+\dots+x_νw_ν}{w_1+w_2+\dots+w_ν}\\&=\frac{\sum_{i=1}^{ν}x_iw_i}{\sum_{i=1}^{ν}w_i}\end{aligned}\]</p><p style="margin:0 0 10px;"><strong>Παράδειγμα:</strong> μαθητής έχει βαθμό 12 με συντελεστή 2 και βαθμό 18 με συντελεστή 1. Ο σταθμικός μέσος είναι \(\frac{12\cdot 2+18\cdot 1}{2+1}=\frac{42}{3}=14\), ενώ ο απλός μέσος όρος θα ήταν 15.</p></div>
</article>
```
Evidence: μεταγραφή εικόνας 49_0· 42/3=14

## 50 — Κουαρτέτο του Anscombe: Ίδια στατιστικά, τέσσερα διαφορετικά διαγράμματα
OLD:
```
στη στατιστική και τη δεδομένα ανάλυση
```
NEW:
```
στη στατιστική και την ανάλυση δεδομένων
```
Evidence: διόρθωση κακής μετάφρασης

## 50 — Κουαρτέτο του Anscombe: Ίδια στατιστικά, τέσσερα διαφορετικά διαγράμματα
OLD:
```
Παρουσιάζει μια σχεδόν τέλεια γραμμική συσχέτιση.
```
NEW:
```
Τα σημεία σκορπίζονται γύρω από μια ευθεία, με μέτρια έως ισχυρή γραμμική συσχέτιση (πάνω διάγραμμα της πρώτης εικόνας).
```
Evidence: υπολογισμός από τα δεδομένα: r=0,816, όχι σχεδόν 1

## 50 — Κουαρτέτο του Anscombe: Ίδια στατιστικά, τέσσερα διαφορετικά διαγράμματα
OLD:
```
Έχει μια παραβολική κατανομή, όπου τα δεδομένα σχηματίζουν ένα τόξο.
```
NEW:
```
Τα σημεία σχηματίζουν ένα τόξο: η σχέση είναι σαφής αλλά όχι γραμμική (πάνω διάγραμμα της δεύτερης εικόνας).
```
Evidence: αντιστοίχιση με την εικόνα 50_2

## 50 — Κουαρτέτο του Anscombe: Ίδια στατιστικά, τέσσερα διαφορετικά διαγράμματα
OLD:
```
Υπάρχει ένα εξαιρετικό σημείο δεδομένων που επηρεάζει σημαντικά τη συσχέτιση.
```
NEW:
```
Όλα τα σημεία βρίσκονται σχεδόν πάνω σε μια ευθεία, εκτός από ένα ακραίο, που μετατοπίζει την ευθεία παλινδρόμησης και ρίχνει τη συσχέτιση (κάτω διάγραμμα της πρώτης εικόνας).
```
Evidence: Wikipedia «Anscombe's quartet» και εικόνα 50_1

## 50 — Κουαρτέτο του Anscombe: Ίδια στατιστικά, τέσσερα διαφορετικά διαγράμματα
OLD:
```
Έχει όλα τα σημεία δεδομένων να συγκεντρώνονται σε ένα σημείο εκτός από ένα, το οποίο διαφέρει σημαντικά.
```
NEW:
```
Τα δέκα από τα έντεκα σημεία έχουν την ίδια τετμημένη, \(x=8\). Ένα μόνο απομακρυσμένο σημείο, με \(x=19\), καθορίζει την ευθεία και τη συσχέτιση (κάτω διάγραμμα της δεύτερης εικόνας).
```
Evidence: στο σύνολο 4 ταυτίζονται μόνο οι τετμημένες (10 φορές x=8, μία x=19)

## 50 — Κουαρτέτο του Anscombe: Ίδια στατιστικά, τέσσερα διαφορετικά διαγράμματα
OLD:
```
ότι οι στατιστικές μέτρες μπορεί
```
NEW:
```
ότι τα στατιστικά μέτρα μπορεί
```
Evidence: διόρθωση κακής μετάφρασης

## 50 — Κουαρτέτο του Anscombe: Ίδια στατιστικά, τέσσερα διαφορετικά διαγράμματα
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Τι κοινό έχουν και τα τέσσερα σύνολα</strong> (11 ζεύγη \((x,y)\) το καθένα):</p><ul><li>μέση τιμή του \(x\) ίση με 9 και διακύμανση (με παρονομαστή 10) ίση με 11,</li><li>μέση τιμή του \(y\) περίπου 7,50 και διακύμανση περίπου 4,12 έως 4,13,</li><li>συντελεστή συσχέτισης περίπου 0,816,</li><li>ευθεία παλινδρόμησης περίπου \(y=3+0{,}5x\).</li></ul></div>
</article>
```
Evidence: υπολογισμός από τα δεδομένα Anscombe: 9, 11, 7,50, 4,123–4,128, 0,816, 0,5x+3,00

## 51 — Πλήρες μάθημα Στατιστικής του freeCodeCamp σε βίντεο, με τη Monika Wahi
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Για το βίντεο:</strong> «Statistics – A Full University Course on Data Science Basics», από το κανάλι freeCodeCamp.org, στα αγγλικά. Διδάσκει η Monika Wahi, με βάση το βιβλίο Understanding Basic Statistics των Brase &amp; Brase (6η έκδοση).</p><p style="margin:0 0 10px;">Τα πρώτα κεφάλαια: τι είναι στατιστική, δειγματοληψία (0:33:34), σχεδιασμός πειραμάτων (1:21:20), τυχαιοποίηση (2:00:32), ιστόγραμμα συχνοτήτων (2:16:25), μέτρα κεντρικής τάσης (3:39:41), μέτρα μεταβλητότητας (4:11:56), εκατοστημόρια και θηκογράμματα (4:58:35).</p></div>
</article>
```
Evidence: τίτλος, κανάλι και χρόνοι κεφαλαίων από τη σελίδα του βίντεο

## 52 — Γιατί η κανονική κατανομή είναι τόσο σημαντική; Άρθρο του Θανάση Κοπάδη
OLD:
```
De Movrie
```
NEW:
```
de Moivre
```
Evidence: ορθό όνομα: Abraham de Moivre

## 52 — Γιατί η κανονική κατανομή είναι τόσο σημαντική; Άρθρο του Θανάση Κοπάδη
OLD:
```
κανονική κατανομή(normal
```
NEW:
```
κανονική κατανομή (normal
```
Evidence: τυπογραφικό

## 52 — Γιατί η κανονική κατανομή είναι τόσο σημαντική; Άρθρο του Θανάση Κοπάδη
OLD:
```
τονGauss
```
NEW:
```
τον Gauss
```
Evidence: τυπογραφικό

## 52 — Γιατί η κανονική κατανομή είναι τόσο σημαντική; Άρθρο του Θανάση Κοπάδη
OLD:
```
εκπαίδευσηη
```
NEW:
```
εκπαίδευση η
```
Evidence: τυπογραφικό

## 52 — Γιατί η κανονική κατανομή είναι τόσο σημαντική; Άρθρο του Θανάση Κοπάδη
OLD:
```
μεσοπροθεσμων
```
NEW:
```
μεσοπρόθεσμων
```
Evidence: τυπογραφικό

## 52 — Γιατί η κανονική κατανομή είναι τόσο σημαντική; Άρθρο του Θανάση Κοπάδη
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Σημείωση για δύο παραδείγματα:</strong> το εισόδημα δεν ακολουθεί κανονική κατανομή, αλλά είναι συνήθως ασύμμετρο με μακριά ουρά προς τις υψηλές τιμές. Και η διάρκεια ζωής των συσκευών περιγράφεται συχνότερα με άλλες κατανομές, όπως η εκθετική ή η Weibull. Το Κεντρικό Οριακό Θεώρημα αφορά αθροίσματα και μέσους όρους πολλών ανεξάρτητων μεγεθών με πεπερασμένη διακύμανση, όχι κάθε μέγεθος χωριστά.</p><p style="margin:0 0 10px;"><strong>Πρώτη εικόνα:</strong> η κλίμακα (standard score) με μέση τιμή 100. Με τυπική απόκλιση 15, οι τιμές 70, 80, 90, 110, 115 και 130 βρίσκονται περίπου στα εκατοστημόρια 2, 9, 25, 75, 84 και 98. Τα εκατοστημόρια της εικόνας είναι στρογγυλεμένα και το 115 είναι τοποθετημένο πιο ψηλά από το σωστό.</p><p style="margin:0 0 10px;"><strong>Δεύτερη εικόνα:</strong> χωρισμός επιδόσεων σε ζώνες 10%, 15%, 50%, 15% και 10%, από «πολύ χαμηλή απόδοση» έως «εξαιρετική απόδοση». Το μεσαίο 50% ανταποκρίνεται στις προσδοκίες.</p></div>
</article>
```
Evidence: mpmath: 2,3/9,1/25,2/74,8/84,1/97,7%· 10+15+50+15+10=100· Wikipedia «Log-normal» (εισόδημα) και «Weibull» (χρόνος έως βλάβη)

## 53 — Έλεγχος υποθέσεων: Μηδενική και εναλλακτική υπόθεση με παράδειγμα νομίσματος
OLD:
```
<p data-end="1044" data-start="932">της <strong data-end="958" data-start="936">μηδενικής υπόθεσης</strong> (<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>H</mi><mn>0</mn></msub></mrow><annotation encoding="application/x-tex">H_0</annotation></semantics></math></span></span>), η οποία αντιπροσωπεύει την αρχική παραδοχή σχετικά με την παράμετρο, και<span></span></p><!--more--><p></p>
</li>
<li data-end="1151" data-start="1045">
<p data-end="1151" data-start="1047">της <strong data-end="1076" data-start="1051">εναλλακτικής υπόθεσης</strong> (<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>H</mi><mi>a</mi></msub></mrow><annotation encoding="application/x-tex">H_a</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>), η οποία αντιπροσωπεύει μια διαφορετική εκδοχή από τη <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>H</mi><mn>0</mn></msub></mrow><annotation encoding="application/x-tex">H_0</annotation></semantics></math></span></span>.</p>
</li>
</ul>

```
NEW:
```
<p data-end="1044" data-start="932">της <strong data-end="958" data-start="936">μηδενικής υπόθεσης</strong> (\(H_0\)), η οποία αντιπροσωπεύει την αρχική παραδοχή σχετικά με την παράμετρο, και<span></span></p><!--more--><p></p>
</li>
<li data-end="1151" data-start="1045">
<p data-end="1151" data-start="1047">της <strong data-end="1076" data-start="1051">εναλλακτικής υπόθεσης</strong> (\(H_a\)), η οποία αντιπροσωπεύει μια διαφορετική εκδοχή από τη \(H_0\).</p>
</li>
</ul>

```
Evidence: μετατροπή διπλού KaTeX σε LaTeX

## 53 — Έλεγχος υποθέσεων: Μηδενική και εναλλακτική υπόθεση με παράδειγμα νομίσματος
OLD:
```
<p data-end="1341" data-start="1153">Η απόφαση για την απόρριψη ή μη της <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>H</mi><mn>0</mn></msub></mrow><annotation encoding="application/x-tex">H_0</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span> βασίζεται σε στατιστικό κριτήριο, το οποίο προκύπτει από το δείγμα και συγκρίνεται με μία προκαθορισμένη <strong data-end="1325" data-start="1302">τιμή σημαντικότητας</strong> (<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>α</mi></mrow><annotation encoding="application/x-tex">\alpha</annotation></semantics></math></span></span>).</p>
```
NEW:
```
<p>Από το δείγμα υπολογίζουμε ένα στατιστικό κριτήριο και από αυτό την <strong>τιμή \(p\)</strong>: την πιθανότητα να προκύψει αποτέλεσμα τουλάχιστον τόσο ακραίο, αν ισχύει η \(H_0\). Απορρίπτουμε την \(H_0\) όταν η τιμή \(p\) δεν ξεπερνά ένα προκαθορισμένο <strong>επίπεδο σημαντικότητας</strong> \(α\), συνήθως 0,05.</p>
```
Evidence: με το α συγκρίνεται η τιμή p, όχι το ίδιο το κριτήριο

## 53 — Έλεγχος υποθέσεων: Μηδενική και εναλλακτική υπόθεση με παράδειγμα νομίσματος
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Το σχήμα:</strong> στις δύο κόκκινες ουρές απορρίπτουμε τη μηδενική υπόθεση (reject), ενώ στο μεσαίο τμήμα δεν την απορρίπτουμε (fail to reject). Αυτό δεν σημαίνει ότι την αποδείξαμε.</p><p style="margin:0 0 10px;"><strong>Παράδειγμα:</strong> σε 100 ρίψεις ενός νομίσματος ήρθαν 60 «κορώνα». Είναι δίκαιο το νόμισμα; Με \(H_0\): πιθανότητα \(\frac12\) και \(H_a\): διαφορετική από \(\frac12\), η διωνυμική κατανομή δίνει \(p\approx 0{,}057\gt 0{,}05\), οπότε στο επίπεδο 5% δεν απορρίπτουμε την \(H_0\). Με 61 «κορώνα» θα ήταν \(p\approx 0{,}035\) και θα την απορρίπταμε.</p></div>
</article>
```
Evidence: ακριβής διωνυμική: δίπλευρο p(60)=0,0569, p(61)=0,0352

## 54 — Συντελεστής μεταβολής (CV): Πότε ένα δείγμα είναι ομοιογενές
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Ο τύπος της εικόνας:</strong></p><p style="margin:0 0 10px;">\[\begin{aligned}CV&=\frac{\text{τυπική απόκλιση}}{\text{μέση τιμή}}\cdot 100\%\\&=\frac{s}{\bar x}\cdot 100\%\end{aligned}\]</p><p style="margin:0 0 10px;">Αν η μέση τιμή είναι αρνητική, στον παρονομαστή βάζουμε την απόλυτη τιμή της, ενώ για \(\bar x=0\) ο συντελεστής δεν ορίζεται.</p><p style="margin:0 0 10px;"><strong>Παράδειγμα:</strong> ένα δείγμα με \(\bar x=8\) και \(s=2\) έχει \(CV=25\%\), άρα δεν είναι ομοιογενές. Αν αυξήσουμε όλες τις τιμές κατά 12, γίνεται \(\bar x=20\), η \(s\) μένει 2 και \(CV=10\%\), οπότε το δείγμα γίνεται ομοιογενές.</p></div>
</article>
```
Evidence: μεταγραφή εικόνας 54_0· Wikipedia «Coefficient of variation» για την απόλυτη τιμή· 2/8=25%, 2/20=10%

## 55 — Ζουν περισσότερο οι νομπελίστες; Σωστές στατιστικές, λάθος συμπεράσματα
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Ένα μικρό παράδειγμα:</strong> τέσσερις υποψήφιοι πεθαίνουν στα 50, 60, 70 και 80, και το βραβείο δίνεται στα 65 σε όποιον ζει. Οι βραβευμένοι έζησαν κατά μέσο όρο 75 χρόνια και οι άλλοι 55, χωρίς το βραβείο να έχει προσφέρει ούτε μία μέρα ζωής.</p><p style="margin:0 0 10px;"><strong>Για την ίδια την έρευνα:</strong> η εργασία «Mortality and Immortality» (<a href="https://doi.org/10.2139/ssrn.958726">SSRN, 2007</a>) αναφέρει στην περίληψή της ότι χρησιμοποιεί διορθώσεις για πιθανές μεροληψίες και καταλήγει σε διαφορά 1 έως 2 ετών. Η ένσταση της ανάρτησης αφορά λοιπόν την απλή σύγκριση μέσων όρων, όπως την παρουσίαζε το άρθρο.</p></div>
</article>
```
Evidence: (70+80)/2=75, (50+60)/2=55· περίληψη SSRN 958726 μέσω Crossref

## 56 — Η Στατιστική στην καθημερινότητα: Καιρός, φάρμακα, δημοσκοπήσεις, ασφάλειες
OLD:
```
τα μαθηματικά είναι κάτι περισσότερο από απλά.
```
NEW:
```
τα μαθηματικά είναι κάτι περισσότερο από αριθμούς και πράξεις.
```
Evidence: ημιτελής φράση· ίδια διόρθωση με τις άλλες της σειράς

## 56 — Η Στατιστική στην καθημερινότητα: Καιρός, φάρμακα, δημοσκοπήσεις, ασφάλειες
OLD:
```
>Uses of statistics in daily life</a>
```
NEW:
```
>Χρήσεις της στατιστικής στην καθημερινή ζωή (άρθρο στα αγγλικά)</a>
```
Evidence: ο σύνδεσμος άνοιξε

## 56 — Η Στατιστική στην καθημερινότητα: Καιρός, φάρμακα, δημοσκοπήσεις, ασφάλειες
OLD:
```
</article>
```
NEW:
```
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Παραδείγματα από το άρθρο του συνδέσμου:</strong> πρόγνωση του καιρού και προειδοποιήσεις για φυσικές καταστροφές, έλεγχος της αποτελεσματικότητας φαρμάκων, δημοσκοπήσεις πριν από τις εκλογές, υπολογισμός των ασφαλίστρων, ποιοτικός έλεγχος προϊόντων με δείγματα και ανάλυση του χρηματιστηρίου. Οι προβλέψεις αυτές δεν είναι βέβαιες: δίνουν πιθανότητες και περιθώρια σφάλματος.</p></div>
</article>
```
Evidence: περιεχόμενα του ανοιγμένου άρθρου namasteui.com

## 57 — Διακριτή και συνεχής μεταβλητή: Αριθμός μαθητών και μέσο ύψος τάξης
OLD:
```
20.5 μαθητές.
```
NEW:
```
20,5 μαθητές.
```
Evidence: ελληνική υποδιαστολή, όπως στην υπόλοιπη ανάρτηση

## 58 — Η καμπύλη Gauss: Πώς αλλάζει το σχήμα της με τη μέση τιμή μ και την απόκλιση σ
OLD:
```
απλοί και ισχυροί μαθηματικοί νόμοι.
</p>
```
NEW:
```
απλοί και ισχυροί μαθηματικοί νόμοι.
</p>
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;clear:both;margin:24px 0;padding:16px 20px;text-align:left;"><p style="margin:0 0 10px;"><strong>Οι τρεις καμπύλες της εικόνας:</strong> για \(μ=0\), \(σ^2=1\) η κορυφή έχει ύψος περίπου 0,40, για \(μ=0\), \(σ^2=5\) περίπου 0,18 και για \(μ=-2\), \(σ^2=0{,}5\) περίπου 0,56.</p><p style="margin:0 0 10px;">Το \(μ\) μετακινεί την καμπύλη δεξιά ή αριστερά, ενώ το \(σ\) καθορίζει πόσο απλωμένη είναι. Η κορυφή έχει ύψος \(\frac{1}{σ\sqrt{2π}}\), γιατί το εμβαδόν κάτω από την καμπύλη είναι πάντα 1: όσο απλώνει, τόσο χαμηλώνει.</p></div>
```
Evidence: 1/√(2πσ²): 0,3989, 0,1784, 0,5642, συμφωνούν με την εικόνα

## 60 — Μηδενική υπόθεση και τιμή p: Πότε ένα αποτέλεσμα είναι στατιστικά σημαντικό
OLD:
```
δεν σημαίνει ότι αποδείξαμε πως είναι αληθής.
```
NEW:
```
δεν σημαίνει ότι αποδείξαμε πως είναι αληθής. Στο παράδειγμα με το μήλο (3 στους 4 έναντι 2 στους 4), ο μονόπλευρος ακριβής έλεγχος του Fisher δίνει \(p=0{,}5\): τα δεδομένα δεν επιτρέπουν κανένα συμπέρασμα.
```
Evidence: υπεργεωμετρική: (30+5)/70=1/2

## 61 — Το μνημείο του Gauss στο Braunschweig: Το 17-γωνο και η καμπύλη του
OLD:
```
Σε ηλικία μόλις 19 ετών, το 1796, ο Gauss απέδειξε
```
NEW:
```
Στις 30 Μαρτίου 1796, έναν μήνα πριν κλείσει τα 19, ο Gauss απέδειξε
```
Evidence: de.wikipedia «Carl Friedrich Gauß»: 30/3/1796, γέννηση 30/4/1777

## 61 — Το μνημείο του Gauss στο Braunschweig: Το 17-γωνο και η καμπύλη του
OLD:
```
είναι διακριτοί <strong>
```
NEW:
```
είναι διαφορετικοί μεταξύ τους <strong>
```
Evidence: «distinct» = διαφορετικοί ανά δύο

## 61 — Το μνημείο του Gauss στο Braunschweig: Το 17-γωνο και η καμπύλη του
OLD:
```
Ο ίδιος ο Gauss θεωρούσε αυτή την ανακάλυψη τόσο σημαντική, που ζήτησε να χαραχθεί ένα κανονικό 17-γωνο πάνω στον τάφο του.
```
NEW:
```
Λέγεται ότι ο Gauss ζήτησε να χαραχθεί ένα κανονικό 17-γωνο στον τάφο του. Στη βάση του μνημείου του στο Braunschweig υπάρχει πάντως ένα χρυσό κανονικό 17-γωνο.
```
Evidence: de.wikipedia «Gauß-Denkmal (Braunschweig)»: χρυσό 17-γωνο στη δυτική όψη του βάθρου· για τον τάφο δεν βρέθηκε πηγή

## 61 — Το μνημείο του Gauss στο Braunschweig: Το 17-γωνο και η καμπύλη του
OLD:
```
από τον Braunschweig-εργάτη <strong>Hermann Heinrich Howaldt</strong>
```
NEW:
```
στο Braunschweig από τον χύτη <strong>Hermann Heinrich Howaldt</strong>
```
Evidence: de.wikipedia: Erzgießer Hermann Heinrich Howaldt

## 61 — Το μνημείο του Gauss στο Braunschweig: Το 17-γωνο και η καμπύλη του
OLD:
```
παρατηρείστε την πιο διάσημη συμβολή του Gauss στα μαθηματικά: την
```
NEW:
```
παρατηρήστε το σχήμα του: θυμίζει μια από τις πιο γνωστές καμπύλες των μαθηματικών, που συνδέθηκε με το όνομα του Gauss, την
```
Evidence: ορθογραφία και σύνταξη· το μονοπάτι θυμίζει την καμπύλη

## 62 — Το πρόβλημα των γερμανικών αρμάτων: Εκτίμηση παραγωγής από σειριακούς αριθμούς
OLD:
```
<p>Κατά τη διάρκεια του Β΄ Παγκοσμίου Πολέμου
```
NEW:
```
<p style="color:#607d8b;font-size:13px;margin-top:8px;text-align:center;">Φανταστική εικονογράφηση, όχι ιστορική φωτογραφία. Στην πραγματικότητα οι εκτιμήσεις έγιναν από αναλυτές των Συμμάχων.</p>
<p>Κατά τη διάρκεια του Β΄ Παγκοσμίου Πολέμου
```
Evidence: η εικόνα δείχνει Γερμανό αξιωματικό να κάνει τον υπολογισμό· PMC11147940: τον έκαναν οι Σύμμαχοι

## TITLE 0: Έκπτωση 20% ή 20 ευρώ; Ποια ήταν η αρχική μέση τιμή 1.000 ρούχων
## TITLE 1: Μετακόμιση που ανεβάζει τον μέσο όρο IQ και στα δύο χωριά
## TITLE 2: Απλή γραμμική παλινδρόμηση: Τι σημαίνουν τα β₀, β₁ και το σφάλμα ε
## TITLE 3: Μέθοδοι Markov chain Monte Carlo: Ο αλγόριθμος Metropolis–Hastings
## TITLE 4: Εισαγωγή στη Στατιστική σε βίντεο: Η λίστα του The Organic Chemistry Tutor
## TITLE 5: Κανονική κατανομή και καμπύλη Gauss: Διαδραστικό GeoGebra με μ και σ
## TITLE 6: Νόμος των μεγάλων αριθμών: Πείραμα με 420 τυχαία σημεία, αριστερά ή δεξιά
## TITLE 7: Σε τι χρησιμεύει η Στατιστική: Βίντεο για την ιατρική και τις επιχειρήσεις
## TITLE 8: Ανάλυση διασποράς και μέγιστη πιθανοφάνεια: Το έργο του Ronald Fisher
## TITLE 9: Διαδοχικός έλεγχος λόγου πιθανοφανειών (SPRT): Πότε σταματάμε τις μετρήσεις;
## TITLE 10: Τυπική απόκλιση δείγματος: Ο τύπος με n − 1 και ένα απλό παράδειγμα
## TITLE 11: Δημοσκόπηση του Literary Digest (1936): Γιατί έπεσε έξω με 2,38 εκατ. απαντήσεις
## TITLE 12: Οι επαναστάσεις της υπολογιστικής στατιστικής: Διάλεξη του Πέτρου Δελλαπόρτα
## TITLE 13: Στατιστική Β΄ Λυκείου: Λύσεις των ασκήσεων του Φακέλου Μαθητή (PDF του ΙΕΠ)
## TITLE 14: Τι είναι το ραβδόγραμμα: Συχνότητες και σχετικές συχνότητες σε στήλες
## TITLE 15: Κυκλικό διάγραμμα συχνοτήτων: Τομείς και τόξα ανάλογα με τις συχνότητες
## TITLE 16: Άθροισμα 2020 διαδοχικών ζυγών ακεραίων με διάμεσο 2021
## TITLE 17: Επικρατούσα τιμή σε ομαδοποιημένα δεδομένα: Εύρεση από το ιστόγραμμα
## TITLE 18: Μέσος όρος 69% σε 7 τεστ: Πόσο ανεβαίνει αν σβηστεί το χειρότερο;
## TITLE 19: Τι είναι ο μέσος όρος και πώς υπολογίζεται: Απλά παραδείγματα
## TITLE 20: Ημερίδα Στατιστικής στη Βέροια (2017): Τα θέματα του Νικολάου Φαρμάκη
## TITLE 21: Μαθηματικά Γενικής Παιδείας Γ΄ Λυκείου: Θέματα ενδοσχολικών ανά κεφάλαιο (PDF)
## TITLE 22: Κάθε αριθμός n γραμμένος n φορές, από το 1 ως το 200: Ποια είναι η διάμεσος;
## TITLE 23: Καμπύλες συχνοτήτων: Κανονική, ομοιόμορφη και ασύμμετρη κατανομή
## TITLE 24: Κανονική κατανομή: Ο κανόνας 68% – 95% – 99,7% και το εύρος R ≈ 6s
## TITLE 25: Συμμετρία της κανονικής κατανομής: Μέση τιμή, διάμεσος και κορυφή συμπίπτουν
## TITLE 26: Κατανομή του IQ στον πληθυσμό και το όριο 130 για τη Mensa
## TITLE 27: Από το ραβδόγραμμα στο κυκλικό διάγραμμα: Βρείτε τη γωνία x
## TITLE 28: Κυκλικό διάγραμμα: Πώς βρίσκουμε τη γωνία κάθε τομέα από τη συχνότητα
## TITLE 29: Μέθοδος ελαχίστων τετραγώνων: Legendre, Gauss και ένα παράδειγμα ευθείας
## TITLE 30: Μέση τιμή δείγματος: Οι τρεις τύποι με παρατηρήσεις, συχνότητες και fᵢ
## TITLE 31: Διάμεσος: Ορισμός, άρτιο ή περιττό πλήθος και ομαδοποιημένα δεδομένα
## TITLE 32: Επικρατούσα τιμή σε μη ομαδοποιημένα δεδομένα: Μία, πολλές ή καμία
## TITLE 33: Μέση τιμή ως μέτρο θέσης: Ορισμός και υπολογισμός από κατανομή συχνοτήτων
## TITLE 34: Σταθμικός μέσος ως μέτρο θέσης: Τιμές με διαφορετική βαρύτητα
## TITLE 35: Τυπική απόκλιση και μέση τιμή από τις ρίζες της f(x) = 2x² − λx + 8
## TITLE 36: Άθροισμα κύβων (x − tᵢ)³ με πέντε παρατηρήσεις: Εύρεση της διακύμανσης
## TITLE 37: Εφαπτόμενες της f(x) = x ln x σε πέντε σημεία: Μέση τιμή και εύρος κλίσεων
## TITLE 38: Συνάρτηση με μέση τιμή και τυπική απόκλιση: Μέγεθος δείγματος, ομοιογένεια
## TITLE 39: Δείγμα 30 παρατηρήσεων με μέση τιμή 31: Μεταβολές, διακύμανση, συντελεστής CV
## TITLE 40: Ομοιογένεια του δείγματος 2, 4, 6, 8 και δύο αποδείξεις με μέση τιμή
## TITLE 41: Στατιστική ΕΠΑΛ: Από το πολύγωνο συχνοτήτων στη μέση τιμή και τη διάμεσο
## TITLE 42: Στατιστική Γ΄ ΕΠΑΛ: Βιβλιομάθημα 67 σελίδων με θεωρία, θέματα και λύσεις (PDF)
## TITLE 43: Ποιος μεγάλος στατιστικός είναι στη φωτογραφία; Στο γραφείο του, το 1910
## TITLE 44: Ο μέσος όρος βρίσκεται πάντα ανάμεσα στο ελάχιστο και στο μέγιστο
## TITLE 45: Αγγλικά 63%, Πληροφορική 60%: Πόσοι μαθητές δεν παρακολουθούν κανένα;
## TITLE 46: Κάτω των 25 ετών το 80% των γυναικών και το 40% των ανδρών: Πόσοι οι άνδρες;
## TITLE 47: Ίδια μέση ηλικία μετά από 4 χρόνια: Πόσο νεότερο είναι το νέο μέλος;
## TITLE 48: Ανανάς ή μπανάνα; Πόσοι μαθητές δεν προτιμούν κανένα από τα δύο
## TITLE 49: Σταθμικός μέσος: Ο τύπος με συντελεστές βαρύτητας και ένα παράδειγμα
## TITLE 50: Κουαρτέτο του Anscombe: Ίδια στατιστικά, τέσσερα διαφορετικά διαγράμματα
## TITLE 51: Πλήρες μάθημα Στατιστικής του freeCodeCamp σε βίντεο, με τη Monika Wahi
## TITLE 52: Γιατί η κανονική κατανομή είναι τόσο σημαντική; Άρθρο του Θανάση Κοπάδη
## TITLE 53: Έλεγχος υποθέσεων: Μηδενική και εναλλακτική υπόθεση με παράδειγμα νομίσματος
## TITLE 54: Συντελεστής μεταβολής (CV): Πότε ένα δείγμα είναι ομοιογενές
## TITLE 55: Ζουν περισσότερο οι νομπελίστες; Σωστές στατιστικές, λάθος συμπεράσματα
## TITLE 56: Η Στατιστική στην καθημερινότητα: Καιρός, φάρμακα, δημοσκοπήσεις, ασφάλειες
## TITLE 57: Διακριτή και συνεχής μεταβλητή: Αριθμός μαθητών και μέσο ύψος τάξης
## TITLE 58: Η καμπύλη Gauss: Πώς αλλάζει το σχήμα της με τη μέση τιμή μ και την απόκλιση σ
## TITLE 59: Βάρος γέννησης με κανονική κατανομή: Εύρεση μέσης τιμής και διακύμανσης
## TITLE 60: Μηδενική υπόθεση και τιμή p: Πότε ένα αποτέλεσμα είναι στατιστικά σημαντικό
## TITLE 61: Το μνημείο του Gauss στο Braunschweig: Το 17-γωνο και η καμπύλη του
## TITLE 62: Το πρόβλημα των γερμανικών αρμάτων: Εκτίμηση παραγωγής από σειριακούς αριθμούς

## DESC
- 0: Μια υπάλληλος κατέβασε τις τιμές κατά 20 ευρώ αντί για 20%· βρίσκουμε την αρχική μέση τιμή των 1.000 ρούχων, με λύση.
- 1: Γρίφος με μέσους όρους: ένας κάτοικος με IQ 104 αλλάζει χωριό και οι δύο μέσοι όροι ανεβαίνουν κατά 1, με αναλυτική λύση.
- 2: Το μοντέλο της απλής γραμμικής παλινδρόμησης εξηγημένο πάνω σε σχήμα, με σύνδεσμο σε εισαγωγικό άρθρο.
- 3: Πώς ο αλγόριθμος Metropolis–Hastings παίρνει δείγματα από μια κατανομή Gibbs και τι ρόλο παίζει η θερμοκρασία ε.
- 4: Λίστα βίντεο στα αγγλικά για στατιστική και πιθανότητες, από τη μέση τιμή ως το κεντρικό οριακό θεώρημα.
- 5: Διαδραστικό αρχείο GeoGebra για την κανονική κατανομή, με τα ποσοστά των τιμών σε απόσταση 1, 2, 3 και 4 τυπικών αποκλίσεων.
- 6: Η σχετική συχνότητα σε πείραμα με 420 τυχαία σημεία και τι λέει ο νόμος των μεγάλων αριθμών για την απόκλιση από το 50%.
- 7: Ελληνικό βίντεο του καναλιού MaTh Me Up για τον ρόλο της στατιστικής στην κοινωνία, την ιατρική και τις επιχειρήσεις.
- 8: Οι κύριες συνεισφορές του Ronald Fisher στη στατιστική: ANOVA, μέγιστη πιθανοφάνεια, σχεδιασμός πειραμάτων και p-values.
- 9: Πώς λειτουργεί ο διαδοχικός έλεγχος SPRT, με υπολογισμό των ορίων απόφασης και εφαρμογή σε έξι μετρήσεις, με λύση.
- 10: Ο τύπος της τυπικής απόκλισης δείγματος, τα σύμβολά του, ένα αριθμητικό παράδειγμα και η διαφορά του n από το n − 1.
- 11: Πώς μια δημοσκόπηση με εκατομμύρια απαντήσεις προέβλεψε λάθος νικητή στις αμερικανικές εκλογές του 1936.
- 12: Το βίντεο της διάλεξης του Πέτρου Δελλαπόρτα για την υπολογιστική στατιστική, εκδήλωση της ομάδας ΘΑΛΗΣ + ΦΙΛΟΙ.
- 13: Οι λύσεις των ασκήσεων Στατιστικής του Φακέλου Μαθητή της Β΄ Λυκείου, σε PDF 27 σελίδων του ΙΕΠ.
- 14: Τι είναι το ραβδόγραμμα, πότε χρησιμοποιείται και τι δείχνει το ύψος κάθε στήλης σε μια κατανομή συχνοτήτων.
- 15: Ορισμός του κυκλικού διαγράμματος και ο τύπος για το τόξο που αντιστοιχεί σε κάθε συχνότητα.
- 16: Από τη διάμεσο 2020 διαδοχικών ζυγών ακεραίων υπολογίζουμε το άθροισμά τους, με σύντομη λύση.
- 17: Πώς βρίσκουμε γραφικά την επικρατούσα τιμή σε ομαδοποιημένα δεδομένα, με τον τύπο και αριθμητικό παράδειγμα.
- 18: Η Άννα έχει μέσο όρο 69% σε επτά τεστ· βρίσκουμε τον μέγιστο δυνατό μέσο όρο αν παραλειφθεί το χαμηλότερο.
- 19: Ο μέσος όρος με απλά λόγια: πώς υπολογίζεται, παραδείγματα και γιατί δεν λέει πάντα όλη την ιστορία.
- 20: Η αφίσα της ημερίδας της ΕΜΕ Ημαθίας στη Βέροια στις 12 Φεβρουαρίου 2017, με τα δύο θέματα και τον ομιλητή.
- 21: Συλλογή θεμάτων θεωρίας και ασκήσεων από ενδοσχολικές εξετάσεις λυκείων των Δωδεκανήσων, σε PDF 37 σελίδων.
- 22: Σε μια σειρά όπου κάθε ακέραιος n από 1 ως 200 εμφανίζεται n φορές, βρίσκουμε τη διάμεσο, με λύση.
- 23: Πώς προκύπτει η καμπύλη συχνοτήτων και πώς ξεχωρίζουν η κανονική, η ομοιόμορφη και οι ασύμμετρες κατανομές.
- 24: Τα ποσοστά των παρατηρήσεων σε απόσταση μίας, δύο και τριών τυπικών αποκλίσεων από τη μέση τιμή στην κανονική κατανομή.
- 25: Σχήμα της κανονικής κατανομής με εξήγηση της συμμετρίας και των ποσοστών 68%, 95% και 99,7%.
- 26: Διάγραμμα της κατανομής του IQ με μέσο όρο 100, τα ποσοστά ανά ζώνη και το όριο εισόδου στη Mensa.
- 27: Ένα ραβδόγραμμα με τρεις συχνότητες μετατρέπεται σε κυκλικό διάγραμμα και ζητείται η γωνία ενός τομέα, με λύση.
- 28: Ορισμός του κυκλικού διαγράμματος και ο τύπος που δίνει τη γωνία κάθε τομέα, με αριθμητικό παράδειγμα.
- 29: Η ιστορία της μεθόδου των ελαχίστων τετραγώνων και υπολογισμός της ευθείας για τέσσερα σημεία.
- 30: Ορισμός της μέσης τιμής και οι τύποι της με παρατηρήσεις, συχνότητες και σχετικές συχνότητες, με παράδειγμα.
- 31: Ορισμός και υπολογισμός της διαμέσου σε απλά και ομαδοποιημένα δεδομένα, με λυμένα παραδείγματα.
- 32: Ορισμός της επικρατούσας τιμής σε μη ομαδοποιημένα δεδομένα, με παραδείγματα όπου δεν υπάρχει ή υπάρχουν δύο.
- 33: Ορισμός της μέσης τιμής ενός δείγματος και υπολογισμός της από κατανομή συχνοτήτων και σχετικών συχνοτήτων.
- 34: Πότε χρησιμοποιούμε τον σταθμικό μέσο και πώς υπολογίζεται με συντελεστές στάθμισης.
- 35: Επαναληπτικό θέμα Γ΄ Λυκείου που συνδέει τις ρίζες τριωνύμου με μέση τιμή, τυπική απόκλιση και ομοιογένεια, με λύση.
- 36: Επαναληπτικό θέμα Γ΄ Λυκείου: μονοτονία, ελάχιστο της παραγώγου και διακύμανση πέντε παρατηρήσεων, με λύση.
- 37: Επαναληπτικό θέμα Γ΄ Λυκείου: μονοτονία της x ln x και στατιστικά των κλίσεων σε πέντε σημεία, με λύση.
- 38: Επαναληπτικό θέμα Γ΄ Λυκείου με παράγωγο, κανονική κατανομή, μέγεθος δείγματος και συντελεστή μεταβολής, με λύση.
- 39: Επαναληπτικό θέμα Γ΄ Λυκείου: πώς αλλάζουν μέση τιμή και διακύμανση όταν μεταβάλλονται οι παρατηρήσεις, με λύση.
- 40: Επαναληπτικό θέμα Γ΄ Λυκείου: ομοιογένεια δείγματος, γραμμικός μετασχηματισμός και μηδενική τυπική απόκλιση, με λύση.
- 41: Θέμα Β για τα ΕΠΑΛ: πίνακας συχνοτήτων, μέση τιμή, διάμεσος και ποσοστό από πολύγωνο συχνοτήτων, με λύση.
- 42: Επαναληπτικό PDF του Βαγγέλη Νικολακάκη για τη Στατιστική της Γ΄ ΕΠΑΛ, με θεωρία, Σωστό–Λάθος και λυμένα θέματα.
- 43: Μια ιστορική φωτογραφία ενός κορυφαίου στατιστικού: δοκιμάστε να τον αναγνωρίσετε και δείτε ποιος είναι.
- 44: Πώς ο μέσος όρος δίνει αθροίσματα ακεραίων, γιατί μένει ανάμεσα στις ακραίες τιμές και τι είναι ο σταθμισμένος μέσος.
- 45: Πρόβλημα ποσοστών με δεσμευμένες αναλογίες: μαθητές που δεν παρακολουθούν ούτε Αγγλικά ούτε Πληροφορική, με λύση.
- 46: Από τα ποσοστά των εργαζομένων κάτω των 25 ετών βρίσκουμε το ποσοστό των ανδρών στην εταιρεία, με λύση.
- 47: Η μέση ηλικία δέκα μελών έμεινε ίδια χάρη σε μία αντικατάσταση· βρίσκουμε τη διαφορά ηλικίας, με σύντομη λύση.
- 48: Πρόβλημα με σύνολα και ποσοστά από έρευνα σε μαθητές για τον ανανά και την μπανάνα, με λύση και επαλήθευση.
- 49: Ορισμός και τύπος του σταθμικού μέσου, με παράδειγμα δύο βαθμών που έχουν διαφορετικό συντελεστή.
- 50: Τέσσερα σύνολα δεδομένων με ίδια μέση τιμή, διακύμανση και συσχέτιση, αλλά εντελώς διαφορετική εικόνα.
- 51: Μάθημα στατιστικής σε βίντεο στα αγγλικά: δειγματοληψία, ιστογράμματα, μέτρα θέσης και μεταβλητότητας.
- 52: Η σημασία της κανονικής κατανομής, σταθμοί της ιστορίας της και παραδείγματα, με διευκρινίσεις για τα όριά της.
- 53: Μηδενική και εναλλακτική υπόθεση, τιμή p και επίπεδο σημαντικότητας, με παράδειγμα 100 ρίψεων νομίσματος.
- 54: Ορισμός του συντελεστή μεταβολής, γιατί δεν εξαρτάται από τις μονάδες μέτρησης και το όριο ομοιογένειας 10%.
- 55: Κριτική σε άρθρο για τη μακροζωία των νομπελιστών και η παγίδα της σύγκρισης μέσων όρων ηλικίας.
- 56: Πού συναντάμε τη στατιστική κάθε μέρα: πρόγνωση καιρού, φάρμακα, δημοσκοπήσεις, ασφάλιστρα και ποιοτικός έλεγχος.
- 57: Η διαφορά διακριτών και συνεχών μεταβλητών με παράδειγμα τον αριθμό και το μέσο ύψος των μαθητών μιας τάξης.
- 58: Ο τύπος της κανονικής κατανομής, η σημασία των μ και σ και σύγκριση τριών καμπυλών με διαφορετικές παραμέτρους.
- 59: Από δύο πιθανότητες για το βάρος γέννησης βρίσκουμε τη μέση τιμή και τη διακύμανση κανονικής κατανομής, με λύση.
- 60: Τι είναι η μηδενική υπόθεση, τι σημαίνει πραγματικά η τιμή p και ποια είναι τα δύο είδη στατιστικών σφαλμάτων.
- 61: Η ζωή του Gauss, η κατασκευή του κανονικού 17-γώνου και το άγαλμά του στους πρόποδες του Gaußberg.
- 62: Πώς οι Σύμμαχοι εκτίμησαν την παραγωγή γερμανικών αρμάτων από σειριακούς αριθμούς, με τον τύπο και παράδειγμα.

## DUP 15 — σβήνεται 470163483024762498, μένει 4816710149475835953, ίδιο κείμενο και ίδιος τύπος για το κυκλικό διάγραμμα· η 28 έχει επίπεδο διάγραμμα, που δεν παραμορφώνει τις γωνίες, και διορθωμένο τύπο
## DUP 33 — σβήνεται 1284496358915164723, μένει 7147434667337621333, ίδιο κείμενο για τη μέση τιμή· στην 33 η πρώτη εικόνα είναι λάθος τύπος, η 30 έχει τον σωστό και εξηγεί το σύμβολο Σ
## DUP 34 — σβήνεται 5154026760094163193, μένει 7247782866686591906, ίδιο κείμενο και ίδιος τύπος του σταθμικού μέσου

## NOTES
- 33: η πρώτη εικόνα δείχνει τον τύπο με τις συχνότητες αντί για τον τύπο με τα t_i. Λύνεται με το DUP (μένει η 30).
- 9: η εκφώνηση δεν έδινε τυπική απόκλιση. Προστέθηκε σ = 1, αλλιώς το βήμα διακοπής δεν ορίζεται. Οι δύο εργασίες για τον A380 και τους ενεργοποιητές ελέγχθηκαν μόνο ως εγγραφές Crossref (τίτλος), όχι στο πλήρες κείμενο.
- 18: προστέθηκε η κλίμακα 0–100, απαραίτητη για τη λύση.
- 39 Γ: η ζητούμενη ισότητα ισχύει μόνο με CV που κρατά το πρόσημο της μέσης τιμής· γράφτηκε σημείωση.
- 55: ο σύνδεσμος longevity.about.com δίνει 403, άρα το παράθεμα του άρθρου δεν επαληθεύτηκε. Η σημείωση στηρίζεται στην περίληψη της εργασίας Rablen–Oswald (Crossref).
- 61: δεν βρέθηκε πηγή για το αίτημα του Gauss να χαραχθεί 17-γωνο στον τάφο· γράφτηκε «Λέγεται».
- 62: η φωτογραφία του Bundesarchiv και η σελίδα της έδωσαν 429, άρα η φόρτωσή της και η λεζάντα δεν επαληθεύτηκαν. Δεν σημειώθηκε ως χαλασμένη. Το άρθρο του Guardian επέστρεψε σχεδόν κενή σελίδα· οι αριθμοί 1.400/246/245 επιβεβαιώθηκαν από τη Wikipedia «German tank problem».
- 4, 7, 51: ελέγχθηκαν οι σελίδες, οι τίτλοι και οι περιγραφές, δεν παρακολουθήθηκαν τα βίντεο.
- 55, 61, 62: οριζόντια υπέρβαση στα 390 px υπάρχει και στο αρχικό HTML (δοκιμή χωρίς εικόνες και χωρίς το CSS του ιστολογίου)· δεν άλλαξε.
- 8, 14, 24, 59: χωρίς edits στο κείμενο, μόνο τίτλος και περιγραφή. Στην 59 οι τιμές ξαναϋπολογίστηκαν: μ = 3,0077, σ² = 0,3639.
