# pe1 — Πανελλήνιες εξετάσεις

## 2 — Εισαγωγικές εξετάσεις 1971: Τρία θέματα Τριγωνομετρίας με τις λύσεις τους
OLD:
```
<div style="text-align: justify;">ΜΑΚΕΔ
```
NEW:
```
<div style="margin:18px 0;">
<p><strong>Θέμα 1ο (θεωρία).</strong> Να βρεθεί η απαλείφουσα των εξισώσεων</p>
\[
\begin{aligned}
&\alpha\,\text{ημ}^2x+\beta\,\text{συν}^2x+\gamma\,\text{ημ}x\,\text{συν}x+\delta=0,\\
&\alpha'\text{ημ}^2x+\beta'\text{συν}^2x+\gamma'\text{ημ}x\,\text{συν}x+\delta'=0.
\end{aligned}
\]
<p><strong>Λύση.</strong> Πολλαπλασιάζουμε το \(\delta\) και το \(\delta'\) με \(\text{ημ}^2x+\text{συν}^2x\) και διαιρούμε με \(\text{συν}^2x\). Προκύπτουν δύο τριώνυμα ως προς \(\text{εφ}x\), με συντελεστές \(A=\alpha+\delta\), \(\gamma\), \(B=\beta+\delta\) και \(A'=\alpha'+\delta'\), \(\gamma'\), \(B'=\beta'+\delta'\). Η απαλείφουσά τους είναι</p>
\[
(AB'-A'B)^2=(A\gamma'-A'\gamma)(\gamma B'-\gamma'B).
\]
<p><strong>Θέμα 2ο.</strong> Να δειχθεί ότι σε κάθε τρίγωνο ισχύει</p>
\[
\begin{aligned}
&\alpha\,\text{συν}\tfrac{A}{2}\,\text{ημ}\tfrac{B-\Gamma}{2}+\beta\,\text{συν}\tfrac{B}{2}\,\text{ημ}\tfrac{A-\Gamma}{2}\\
&\quad+\gamma\,\text{ημ}\tfrac{\Gamma}{2}\,\text{συν}\tfrac{A-B}{2}\gt0.
\end{aligned}
\]
<p><strong>Απόδειξη.</strong> Με \(\alpha=2R\,\text{ημ}A\) κ.λπ. οι τρεις όροι γράφονται</p>
\[
\begin{aligned}
&R\,\text{ημ}A\,(\text{συν}\Gamma-\text{συν}B),\\
&R\,\text{ημ}B\,(\text{συν}\Gamma-\text{συν}A),\\
&R\,\text{ημ}\Gamma\,(\text{συν}A+\text{συν}B).
\end{aligned}
\]
<p>Το άθροισμά τους είναι \(R\,(\text{ημ}A+\text{ημ}B-\text{ημ}\Gamma)=\tfrac12(\alpha+\beta-\gamma)\gt0\), από την τριγωνική ανισότητα.</p>
<p><strong>Προσοχή:</strong> στο χειρόγραφο ο τρίτος όρος γράφτηκε με \(\text{συν}A-\text{συν}B\)· το σωστό πρόσημο είναι το «+», όπως χρησιμοποιείται και στην επόμενη γραμμή του. Επίσης, στον δεύτερο όρο της απόδειξης το σωστό είναι \(\text{συν}\frac{B}{2}\) και όχι \(\text{συν}\frac{A}{2}\).</p>
<p><strong>Θέμα 3ο.</strong> Να απαλειφθούν τα \(x\) και \(y\) μεταξύ των εξισώσεων \(\text{ημ}x+\text{ημ}y=\alpha\), \(\text{συν}x+\text{συν}y=\beta\), \(\text{εφ}x+\text{εφ}y=\gamma\).</p>
<p><strong>Λύση.</strong> Οι δύο πρώτες δίνουν \(\text{συν}(x-y)=\frac12(\alpha^2+\beta^2-2)\) και, για \(\beta\neq0\), \(\text{εφ}\frac{x+y}{2}=\frac{\alpha}{\beta}\). Άρα</p>
\[
\begin{aligned}
\text{ημ}(x+y)&=\frac{2\alpha\beta}{\alpha^2+\beta^2},\\
\text{συν}(x+y)&=\frac{\beta^2-\alpha^2}{\alpha^2+\beta^2}.
\end{aligned}
\]
<p>Η τρίτη γράφεται</p>
\[
2\,\text{ημ}(x+y)=\gamma\left[\text{συν}(x+y)+\text{συν}(x-y)\right]
\]
<p>και με αντικατάσταση προκύπτει</p>
\[
\begin{aligned}
8\alpha\beta&=\gamma\left[(\alpha^2+\beta^2)^2-4\alpha^2\right]\\
&=\gamma\,(\alpha^2+\beta^2-2\alpha)(\alpha^2+\beta^2+2\alpha).
\end{aligned}
\]
</div>
<div style="text-align: justify;">ΜΑΚΕΔ
```
Evidence: εικόνα 02_0 μεγεθυμένη· pe1_v.py: 20000 τυχαία τρίγωνα, 20000 ζεύγη (x,y) και 2000 απαλείφουσες επαληθεύονται· τα δύο σφάλματα γραφής φαίνονται στην εικόνα

## 3 — Εισαγωγικές εξετάσεις 1949 και 1959: Δύο θέματα Άλγεβρας και Γεωμετρίας με λύση
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<h2 style="font-size:20px;">Γεωμετρία: Σχολή Μηχανικών Αεροπορίας, 1959 (Ζήτημα 2ο)</h2>
<p>Να κατασκευαστεί ορθογώνιο τρίγωνο ΑΒΓ, του οποίου δίνονται η υποτείνουσα ΒΓ και σταθερό σημείο της Δ, που είναι κορυφή τετραγώνου εγγεγραμμένου στο τρίγωνο: Α) όταν δύο κορυφές του τετραγώνου βρίσκονται πάνω στην υποτείνουσα· Β) όταν μία κορυφή του τετραγώνου συμπίπτει με την κορυφή Α της ορθής γωνίας.</p>
<details style="margin:16px 0;"><summary>Απάντηση</summary>
<p><strong>Α)</strong> Έστω ΒΓ \(=\alpha\), ΒΔ \(=p\) και ΔΕ \(=s\) η πλευρά του τετραγώνου ΔΕΖΗ, με το Ε ανάμεσα στα Δ και Γ. Τα ορθογώνια τρίγωνα ΒΔΗ και ΖΕΓ είναι όμοια, άρα \(s^2=\text{ΒΔ}\cdot\text{ΕΓ}=p(\alpha-p-s)\). Η εξίσωση \(s^2+ps-p(\alpha-p)=0\) έχει μία θετική ρίζα,</p>
\[
s=\frac{-p+\sqrt{p(4\alpha-3p)}}{2},
\]
<p>που κατασκευάζεται με κανόνα και διαβήτη. Υψώνουμε στα Δ και Ε κάθετα τμήματα ΔΗ = ΕΖ = s· οι ευθείες ΒΗ και ΓΖ τέμνονται στο Α. Αν το Ε ληφθεί προς το Β, εργαζόμαστε με το ΓΔ στη θέση του ΒΔ.</p>
<p><strong>Β)</strong> Η διαγώνιος ΑΔ διχοτομεί την ορθή γωνία. Γράφουμε κύκλο με διάμετρο ΒΓ και παίρνουμε το μέσο Μ του ενός ημικυκλίου. Η ευθεία ΜΔ τέμνει το άλλο ημικύκλιο στο Α: οι γωνίες ΒΑΜ και ΜΑΓ είναι ίσες, γιατί βαίνουν σε ίσα τόξα, και η γωνία ΒΑΓ είναι ορθή. Το συμμετρικό του Α ως προς τη ΒΓ δίνει ίσο τρίγωνο.</p>
</details>
</div>
<div style="margin:18px 0;">
<h2 style="font-size:20px;">Άλγεβρα: Πολιτικοί Μηχανικοί, 1949 (Θέμα 2ο)</h2>
<p>Δείξτε ότι για πραγματικούς αριθμούς \(\alpha,\beta,\gamma\) από τις σχέσεις \(2|\beta|\le\alpha\le\gamma\) έπεται \(\alpha\le\frac{2}{\sqrt3}\sqrt{\alpha\gamma-\beta^2}\). Κατόπιν δείξτε ότι, αν \(\alpha\gamma-\beta^2=1\), οι μόνοι ακέραιοι που πληρούν τις παραπάνω σχέσεις είναι οι \(\alpha=1\), \(\beta=0\), \(\gamma=1\), και γενικά ότι υπάρχουν πεπερασμένες τριάδες ακεραίων, όταν το \(\alpha\gamma-\beta^2\) είναι δεδομένος θετικός ακέραιος.</p>
<details style="margin:16px 0;"><summary>Απάντηση</summary>
<p>Από τις σχέσεις είναι \(\alpha\ge0\), \(\alpha\gamma\ge\alpha^2\) και \(\beta^2\le\frac{\alpha^2}{4}\). Άρα \(\alpha\gamma-\beta^2\ge\frac{3\alpha^2}{4}\), που δίνει τη ζητούμενη ανισότητα.</p>
<p>Αν \(\alpha\gamma-\beta^2=1\), τότε \(\alpha\neq0\) (αλλιώς \(\beta=0\) και \(0=1\)) και \(\alpha\le\frac{2}{\sqrt3}\lt2\). Επομένως \(\alpha=1\), \(2|\beta|\le1\), δηλαδή \(\beta=0\), και \(\gamma=1\).</p>
<p>Αν \(\alpha\gamma-\beta^2=\Delta\gt0\), ο \(\alpha\) είναι ακέραιος με \(1\le\alpha\le2\sqrt{\Delta/3}\), ο \(\beta\) έχει \(|\beta|\le\frac{\alpha}{2}\) και το \(\gamma=\frac{\Delta+\beta^2}{\alpha}\) ορίζεται μονοσήμαντα. Οι τριάδες είναι λοιπόν πεπερασμένες.</p>
</details>
</div>
</article>
```
Evidence: εικόνες 03_0 και 03_1· pe1_v.py: 1000 τυχαίες κατασκευές Α και Β (ορθή γωνία, διχοτόμηση) και εξαντλητική αναζήτηση που δίνει μόνο (1,0,1)

## 5 — Επαναληπτικές Πανελλαδικές 2021: Θέματα και λύσεις στα Μαθηματικά Προσανατολισμού
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Τα θέματα της 8ης Σεπτεμβρίου 2021 στα Μαθηματικά Προσανατολισμού, για ημερήσια και εσπερινά Γενικά Λύκεια. Το Θέμα Β έχει αντίστροφη και σύνθεση συναρτήσεων, ασύμπτωτες και όριο. Στο Θέμα Γ ένας μαθητής διασχίζει κυκλική λίμνη ακτίνας 1 km κωπηλατώντας και βαδίζοντας, και ζητείται ο χρόνος ως συνάρτηση γωνίας. Στο Θέμα Δ μελετώνται η εκθετική συνάρτηση και μια παραβολή με κοινή εφαπτομένη, μια ανισότητα και μια εξίσωση με παράμετρο. Οι λύσεις (10 σελίδες) είναι της ομάδας lisari team.</p>
</div>
</article>
```
Evidence: PDF 4 και 10 σελίδων με pdftotext· Γ: t(θ)=θ/4+συν(θ/2), μέγιστο στο π/3, ελάχιστο t(π)=π/4 < t(0)=1, όπως στις λύσεις

## 6 — Επαναληπτικές Πανελλαδικές 2016, Θέμα Δ: Συνάρτηση με ln x, κρίσιμο σημείο και εμβαδόν
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Πηγή
```
NEW:
```
<div style="margin:18px 0;">
<p><strong>Θέμα Δ.</strong> Δίνεται η συνάρτηση</p>
\[
f(x)=\begin{cases}
\dfrac{\ln x}{x}+1, & 0\lt x\lt1\\
1, & x=1\\
\dfrac{\ln x}{x-1}, & x\gt1
\end{cases}
\]
<p><strong>Δ1.</strong> Να δείξετε ότι η \(f\) είναι συνεχής στο \((0,+\infty)\) (μονάδες 3) και να βρείτε, αν υπάρχουν, τις κατακόρυφες ασύμπτωτες της γραφικής παράστασης της \(f\) (μονάδες 2).</p>
<p><strong>Δ2.</strong> Να αποδείξετε ότι το \(x_0=1\) είναι το μοναδικό κρίσιμο σημείο της \(f\) (μονάδες 8).</p>
<p><strong>Δ3.</strong> i) Να αποδείξετε ότι η εξίσωση \(f(x)=0\) έχει μοναδική ρίζα στο \((0,+\infty)\) (μονάδες 3). ii) Αν \(E\) είναι το εμβαδόν του χωρίου που περικλείεται από τη γραφική παράσταση της \(f\), τον άξονα των \(x\) και τις ευθείες \(x=1\) και \(x=x_0\), όπου \(x_0\) η μοναδική ρίζα της \(f(x)=0\) στο \((0,+\infty)\), να αποδείξετε ότι \(E=\frac{-x_0^2-2x_0+2}{2}\) (μονάδες 4).</p>
<p><strong>Δ4.</strong> Αν \(F\) είναι μια παράγουσα της \(f\) στο \([1,+\infty)\), να αποδείξετε ότι \((x+1)F(x)\gt xF(1)+F(x^2)\) για κάθε \(x\gt1\) (μονάδες 5).</p>
<details style="margin:16px 0;"><summary>Απάντηση</summary>
<p><strong>Δ1.</strong> Είναι \(\lim_{x\to1^-}f(x)=1\) και, με τον κανόνα de l’Hôpital, \(\lim_{x\to1^+}\frac{\ln x}{x-1}=1=f(1)\). Στα υπόλοιπα σημεία η \(f\) είναι συνεχής ως πράξεις συνεχών. Επειδή \(\lim_{x\to0^+}f(x)=-\infty\), η μόνη κατακόρυφη ασύμπτωτη είναι η \(x=0\).</p>
<p><strong>Δ2.</strong> Για \(0\lt x\lt1\) είναι \(f'(x)=\frac{1-\ln x}{x^2}\gt0\). Για \(x\gt1\) ο αριθμητής της \(f'\) είναι \(1-\frac1x-\ln x\lt0\), γιατί \(\ln\frac1x\lt\frac1x-1\). Άρα \(f'(x)\neq0\) για \(x\neq1\). Στο 1 οι πλευρικές παράγωγοι είναι \(1\) και \(-\frac12\), οπότε η \(f\) δεν παραγωγίζεται εκεί και το 1 είναι το μοναδικό κρίσιμο σημείο.</p>
<p><strong>Δ3.</strong> i) Στο \((0,1]\) η \(f\) είναι γνησίως αύξουσα με σύνολο τιμών \((-\infty,1]\), άρα έχει εκεί ακριβώς μία ρίζα \(x_0\lt1\). Για \(x\gt1\) είναι \(f(x)\gt0\). ii) Από \(f(x_0)=0\) έχουμε \(\ln x_0=-x_0\). Άρα</p>
\[
\begin{aligned}
E&=\int_{x_0}^{1}\left(\frac{\ln x}{x}+1\right)dx=\left[\frac{\ln^2x}{2}+x\right]_{x_0}^{1}\\
&=1-\frac{x_0^2}{2}-x_0=\frac{-x_0^2-2x_0+2}{2}.
\end{aligned}
\]
<p><strong>Δ4.</strong> Από το Θεώρημα Μέσης Τιμής υπάρχουν \(\xi_1\in(1,x)\) και \(\xi_2\in(x,x^2)\) με \(F(x)-F(1)=(x-1)f(\xi_1)\) και \(F(x^2)-F(x)=x(x-1)f(\xi_2)\). Η \(f\) είναι γνησίως φθίνουσα στο \([1,+\infty)\), άρα \(f(\xi_1)\gt f(\xi_2)\). Πολλαπλασιάζοντας με \(x(x-1)\gt0\) παίρνουμε \(x[F(x)-F(1)]\gt F(x^2)-F(x)\), που είναι η ζητούμενη.</p>
</details>
</div>
<div class="separator" style="clear: both; text-align: left;">Πηγή
```
Evidence: εικόνα 06_0· pe1_v.py: ρίζα 0,567143…, E=0,272031 και με ολοκλήρωση και με τον τύπο, πλευρικές παράγωγοι 1 και −1/2, η Δ4 αριθμητικά για x=1,1· 2· 5· 30

## 7 — Επαναληπτικές Πανελλαδικές ΕΠΑΛ 2023: Θέματα και απαντήσεις στα Μαθηματικά
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Τα θέματα δόθηκαν τη Δευτέρα 25 Σεπτεμβρίου 2023 στα Μαθηματικά (Άλγεβρα), για ημερήσια και εσπερινά ΕΠΑΛ. Το Θέμα Β αφορά την κανονική κατανομή (χρόνος αναμονής σε στάση λεωφορείου), το Θέμα Γ έναν ομαδοποιημένο πίνακα με τα έτη υπηρεσίας 50 υπαλλήλων και το Θέμα Δ τη δεξαμενή με τον μέγιστο όγκο.</p>
<details style="margin:16px 0;"><summary>Τελικές απαντήσεις</summary>
<p><strong>Β.</strong> \(s=1\)· από 3 έως 6 λεπτά: 81,5%· \(\delta=5\), \(CV=20\%\), \(R\approx6\)· μέγεθος δείγματος 400.</p>
<p><strong>Γ.</strong> \(\alpha=7\)· συχνότητες 7, 18, 10, 15· \(F\%\): 14, 50, 70, 100· \(\overline{x}=21{,}6\)· \(\delta=20\).</p>
<p><strong>Δ.</strong> \(y=20-x\)· \(V(x)=100x-5x^2\) με \(0\lt x\lt20\)· μέγιστος όγκος 500 m³ για \(x=10\). Στο \([10,20)\) η \(V\) είναι γνησίως φθίνουσα, άρα μεγαλύτερο όγκο έχει η δεξαμενή Α.</p>
</details>
<p>Αναλυτικές λύσεις (Φροντιστήρια Κελάφας): <a href="https://kelafas.gr/wp-content/uploads/2023/09/maths_epan_epal_2023_a.pdf" rel="noopener" target="_blank">αρχείο PDF</a>.</p>
</div>
</article>
```
Evidence: PDF θεμάτων (5 σελ.)· pe1_chk.py: 380/0,95=400, μέση τιμή 21,6, μέγιστο 500 στο 10· συμφωνεί με το PDF λύσεων (HTTP 200)

## 8 — Το λανθασμένο θέμα με το σημείο καμπής στις Πανελλαδικές του 2003
OLD:
```
<div style="text-align: justify;">
Αυλαία χθες
```
NEW:
```
<div style="margin:18px 0;">
<p><em>Το άρθρο αναφέρεται στις εξετάσεις του 2003: τα Μαθηματικά Θετικής και Τεχνολογικής Κατεύθυνσης δόθηκαν την Πέμπτη 29 Μαΐου 2003.</em></p>
</div>
<div style="text-align: justify;">
Αυλαία χθες
```
Evidence: kelafas.gr 2003/eniaio/mathkat_03.pdf: «ΠΕΜΠΤΗ 29 ΜΑΪΟΥ 2003», ίδια ημερομηνία με το άρθρο

OLD:
```
<div style="text-align: justify;">
Πηγή: <a href="http://www.kathimerini.gr
```
NEW:
```
<div style="margin:18px 0;">
<h2 style="font-size:20px;">Ποιο ήταν το λάθος</h2>
<p><strong>Θέμα 4ο.</strong> Έστω συνάρτηση \(f\) συνεχής σε διάστημα \([\alpha,\beta]\), που έχει συνεχή δεύτερη παράγωγο στο \((\alpha,\beta)\). Αν \(f(\alpha)=f(\beta)=0\) και υπάρχουν \(\gamma,\delta\in(\alpha,\beta)\) με \(f(\gamma)\cdot f(\delta)\lt0\), να αποδείξετε ότι: α) η \(f(x)=0\) έχει μία τουλάχιστον ρίζα στο \((\alpha,\beta)\)· β) υπάρχουν \(\xi_1,\xi_2\in(\alpha,\beta)\) με \(f''(\xi_1)\lt0\) και \(f''(\xi_2)\gt0\)· γ) υπάρχει ένα τουλάχιστον σημείο καμπής της γραφικής παράστασης της \(f\).</p>
<p>Από το β) και το θεώρημα Bolzano προκύπτει ότι η \(f''\) μηδενίζεται κάπου, όχι όμως ότι αλλάζει πρόσημο εκατέρωθεν ενός σημείου. Ένα αντιπαράδειγμα στο \([-2,2]\) είναι η</p>
\[
f(x)=\begin{cases}
-\frac{x}{2}+(x+1)^3, & -2\le x\lt-1\\
-\frac{x}{2}, & -1\le x\le1\\
-\frac{x}{2}+(x-1)^3, & 1\lt x\le2
\end{cases}
\]
<p>Είναι \(f(-2)=f(2)=0\), \(f(-1)f(1)=-\frac14\lt0\) και η \(f''\) είναι συνεχής: αρνητική για \(x\lt-1\), μηδέν στο \([-1,1]\), θετική για \(x\gt1\). Η γραφική παράσταση είναι ευθύγραμμο τμήμα στη μέση, οπότε σε κανένα σημείο δεν περνά από γνησίως κοίλη σε γνησίως κυρτή και δεν υπάρχει σημείο καμπής.</p>
<p>Τα θέματα και οι λύσεις του 2003, με σχόλιο για το λανθασμένο ερώτημα: <a href="https://kelafas.gr/images/stories/Panellinies/2003/eniaio/mathkat_03.pdf" rel="noopener" target="_blank">εκφωνήσεις</a>, <a href="https://kelafas.gr/images/stories/Panellinies/2003/eniaio/mathkat_03_a.pdf" rel="noopener" target="_blank">λύσεις</a>.</p>
</div>
<div style="text-align: justify;">
Πηγή: <a href="http://www.kathimerini.gr
```
Evidence: το PDF των θεμάτων 2003 έχει ακριβώς αυτή την εκφώνηση και το PDF λύσεων σχολιάζει το γ ως λανθασμένο· αντιπαράδειγμα: f(±2)=0, f(±1)=∓1/2, f''=6(x∓1) στα άκρα, 0 στη μέση

OLD:
```
της επιλογής τους.
```
NEW:
```
της επιλογής τους…
```
Evidence: χαλασμένος χαρακτήρας ελέγχου (0x85) στη θέση των αποσιωπητικών

## 11 — Η Μαύρη Βίβλος του Πάλλα: Τα λανθασμένα θέματα στις εισαγωγικές του ΕΜΠ το 1962
OLD:
```
σχολών του Πολυχνείου
```
NEW:
```
σχολών του Πολυτεχνείου
```
Evidence: ορθογραφικό

OLD:
```
Στην Μαύρη Βίβλιο των
```
NEW:
```
Στην Μαύρη Βίβλο των
```
Evidence: ορθογραφικό, όπως στον τίτλο του εξωφύλλου

OLD:
```
Μαζί με την Μαυρη Βίβλο
```
NEW:
```
Μαζί με την Μαύρη Βίβλο
```
Evidence: τονισμός

## 15 — Θέματα παλαιοτέρων εποχών: Άλγεβρα 1955 και 1966 με λύσεις (Ευκλείδης Β΄, τ. 99)
OLD:
```
Περιοδικό «ΕΥΚΛΕΙΔΗΣ» τ. 99
```
NEW:
```
<div style="margin:18px 0;">
<p>Έξι σελίδες της στήλης «Θέματα παλαιοτέρων εποχών», με επιμέλεια του Γεωργίου Τασσόπουλου. Περιέχουν δύο λυμένα θέματα Άλγεβρας:</p>
<p><strong>1. Ακαδημαϊκό Απολυτήριο τύπου Β΄, 1966.</strong> Να λυθεί η ανίσωση \(\frac{x^3-1}{x^2}+\frac{3\sqrt[3]{2}}{2}\lt0\). Το άρθρο δίνει τρεις τρόπους παραγοντοποίησης και σχόλια για κάθε έναν.</p>
<p><strong>2. Πολιτικοί Μηχανικοί ΕΜΠ, 1955.</strong> Δείξτε ότι το τριώνυμο \(f(x)=x^2+\alpha x+\beta\) με πραγματικούς συντελεστές δεν μπορεί να ικανοποιεί \(-2\lt f(x)\lt2\) για κάθε \(x\) με \(-2\le x\le2\). Εδώ παρουσιάζεται και μια λανθασμένη λύση, με εξήγηση του λάθους και αντιπαράδειγμα.</p>
</div>
Περιοδικό «ΕΥΚΛΕΙΔΗΣ» Β΄, τ. 99
```
Evidence: οι 6 σελίδες του PDF ως εικόνες (υποσέλιδο «ΕΥΚΛΕΙΔΗΣ Β΄ 99 τ.3/70–75»)· με x=∛2·y η ανίσωση γίνεται (y+1)²(2y−1)<0, όπως στο άρθρο

## 16 — Εξετάσεις ομογενών 2015 στα Μαθηματικά Κατεύθυνσης: Θέματα και απαντήσεις
OLD:
```
και από από εδώ: 
```
NEW:
```
και από εδώ: 
```
Evidence: διπλή λέξη

OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Εισαγωγικές εξετάσεις τέκνων Ελλήνων του εξωτερικού, Τρίτη 8 Σεπτεμβρίου 2015. Εκτός από τη θεωρία, ζητούνται: ιδιότητες των μιγαδικών ριζών μιας δευτεροβάθμιας εξίσωσης (Θέμα Β), ασύμπτωτες, ρίζα και εμβαδόν για μια λογαριθμική συνάρτηση (Θέμα Γ), εύρεση συνάρτησης από διαφορική σχέση, σύνολο τιμών και πλήθος ριζών (Θέμα Δ).</p>
<details style="margin:16px 0;"><summary>Τελικές απαντήσεις</summary>
<p><strong>Β.</strong> Για την \(3x^2+\alpha x+3=0\) με \(-6\lt\alpha\lt6\) οι ρίζες είναι συζυγείς με γινόμενο 1, άρα \(|z|=1\). Η ισότητα \(|z-1|^2+|z+1|^2=4\) είναι το Πυθαγόρειο θεώρημα σε γωνία εγγεγραμμένη σε ημικύκλιο. Αν \(\text{Re}(z)=\frac12\), τότε \(\alpha=-3\).</p>
<p><strong>Γ.</strong> \(f(x)=\ln x-\frac1x\): κατακόρυφη ασύμπτωτη η \(x=0\), οριζόντια δεν υπάρχει· \(f(1)=-1\lt0\lt1-\frac1e=f(e)\) και η \(f\) είναι γνησίως αύξουσα· εμβαδόν \(E=(2e-1)\ln2\).</p>
<p><strong>Δ.</strong> \(f(x)=\frac{x^2}{e^x}\): φθίνουσα στο \((-\infty,0]\), αύξουσα στο \([0,2]\), φθίνουσα στο \([2,+\infty)\), με σύνολο τιμών \([0,+\infty)\). Η \(x^2=2e^{x-2}\) γράφεται \(f(x)=\frac{2}{e^2}\) και έχει τρεις ρίζες, επειδή \(0\lt\frac{2}{e^2}\lt\frac{4}{e^2}=f(2)\). Εφαπτομένη στο \((-1,f(-1))\): \(y=-3ex-2e\).</p>
</details>
<p>Αναλυτικές λύσεις (Φροντιστήρια Κελάφας): <a href="https://kelafas.gr/images/stories/Panellinies/2015/omogeneis/math_omo_15_a.pdf" rel="noopener" target="_blank">αρχείο PDF</a>.</p>
</div>
</article>
```
Evidence: PDF 3 σελ. (ως κείμενο και εικόνα)· pe1_chk.py: εμβαδόν (2e−1)ln2, f'(−1)=−3e, ρίζες −0,421· 0,761· 4,156· συμφωνεί με το PDF λύσεων

## 17 — Πανελλαδικές 2013, Μαθηματικά Γενικής Παιδείας: Δέκα σχόλια για τα θέματα
OLD:
```
<div style="text-align: justify;">
κρίμα...</div>
```
NEW:
```
<div style="text-align: justify;">
κρίμα...</div>
<div style="margin:18px 0;">
<p><strong>Σημείωση για τα σχόλια 5 και 6.</strong> Στο Θέμα Β είναι \(A=\{\omega_1,\omega_4\}\), \(B=\{\omega_1,\omega_3\}\), \(P(\omega_1)=\frac14\), \(P(\omega_3)=\frac13\) και \(P(A')=\frac34\). Άρα \(P(\omega_2)=\frac{5}{12}\) και \(P(\omega_4)=0\), οπότε</p>
\[
\begin{aligned}
P[(A-B)\cup(B-A)]&=P(\omega_4)+P(\omega_3)\\
&=\tfrac13
\end{aligned}
\]
<p>και όχι \(\frac56\).</p>
<p>Τα θέματα της 20ής Μαΐου 2013: <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/mathgen_2013_e.pdf" rel="noopener" target="_blank">αρχείο PDF</a>.</p>
</div>

```
Evidence: θέματα 2013 (PDF): P(ω1)=1/4, P(ω3)=1/3, P(Α΄)=3/4, άρα P(ω2)=5/12, P(ω4)=0 και άθροισμα 1/3

## 19 — Τι δείχνουν οι Πανελλαδικές για τη διδασκαλία των Μαθηματικών σε Γυμνάσιο και Λύκειο
OLD:
```
<a href="https://scontent.fskg5-2.fna.fbcdn.net/v/t39.30808-6/463081009_122238106118002769_7838818812569178275_n.jpg?_nc_cat=105&amp;ccb=1-7&amp;_nc_sid=127cfc&amp;_nc_eui2=AeGmOCD5DT_GXeFAbL-fa2wz_v9A7m8fAfz-_0Dubx8B_JXbvw6e279ux4Y9Sxb1BGYkoMPwtBcYImH9F6elImjU&amp;_nc_ohc=xqjZJTW2iL4Q7kNvgHCxZWu&amp;_nc_ht=scontent.fskg5-2.fna&amp;_nc_gid=ApR4lenweFTWuL72t60z2nr&amp;oh=00_AYDmjgYmQuBnvlqEAWlj20yInJHQ6-7VWlG5qyALxxrvqg&amp;oe=6715C8AD">4ο Μαθηματικό Βιωματικό Εργαστήρι</a>
```
NEW:
```
4ο Μαθηματικό Βιωματικό Εργαστήρι
```
Evidence: υπογεγραμμένος σύνδεσμος fbcdn με λήξη oe=6715C8AD (Οκτ. 2024), απαντά 403

## 22 — Πανελλαδικές Εξετάσεις 2011: Θέματα και απαντήσεις ανά μάθημα (PDF)
OLD:
```
<div dir="ltr" style="text-align: left;" trbidi="on"><div style="text-align: center;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif; font-size: large;">ΘΕΜΑΤΑ ΚΑΙ ΑΠΑΝΤΗΣΕΙΣ&nbsp;</span></div><div style="margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px; text-align: justify;"><table border="0" cellpadding="0" cellspacing="0" style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px; text-align: center; width: 485px;"><tbody style="margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;">
<tr style="margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">ΠΕΜΠΤΗ</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">12/5/2011</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- &nbsp;<span class="Apple-style-span" style="color: #990000;">ΝΕΟΕΛΛΗΝΙΚΗ ΓΛΩΣΣΑ</span></span></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #38761d; font-family: Arial, Helvetica, sans-serif;">&nbsp; <a href="https://docs.google.com/viewer?a=v&amp;pid=explorer&amp;chrome=true&amp;srcid=0B_NUXAZTjZoeOWIzNzRlNTQtNmMzOS00MTA2LWFmZDQtODJlZTM4MGM4MzA1&amp;hl=en" style="text-decoration: underline;">Θέματα</a></span></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #38761d; font-family: Arial, Helvetica, sans-serif;">&nbsp;&nbsp;<a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/ekthesi_ap__2011_x.pdf" style="text-decoration: underline;">Απαντήσεις (φροντιστήριο Στόχος)</a></span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">&nbsp;&nbsp;<a href="http://www.minedu.gov.gr/publications/docs2011/them_glo_gen_d_esp_no_1106.pdf">Θέματα (Εσπερινά)</a></span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><br />
</span></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px; text-align: left;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><br />
</span></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><br />
</span></div></td></tr>
<tr style="margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">ΣΑΒΒΑΤΟ</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">14/5/2011&nbsp;</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- <span class="Apple-style-span" style="color: #990000;">ΒΙΟΛΟΓΙΑ</span></span><br />
<span class="Apple-style-span" style="color: #38761d; font-family: Arial, Helvetica, sans-serif;">&nbsp;&nbsp;<a href="http://www.minedu.gov.gr/publications/docs2011/them_bio_gen_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">&nbsp;&nbsp;<a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/biologia_gen_ap__2011.pdf">Απαντήσεις</a></span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">&nbsp;&nbsp;<a href="http://www.minedu.gov.gr/publications/docs2011/them_bio_gen_d_esp_no_1106.pdf">Θέματα (Εσπερινά)</a>&nbsp;</span></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- <span class="Apple-style-span" style="color: #990000;">ΦΥΣΙΚΗ</span></span><br />
<span class="Apple-style-span" style="color: #38761d; font-family: Arial, Helvetica, sans-serif;">&nbsp;&nbsp;<a href="http://www.minedu.gov.gr/publications/docs2011/them_fis_gen_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">&nbsp;&nbsp;<a href="http://reviews.in.gr/files/1/2011/Exams/fys_140511.pdf">Απαντήσεις</a></span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">&nbsp;&nbsp;<a href="http://www.minedu.gov.gr/publications/docs2011/them_bio_gen_d_esp_no_1106.pdf">Θέματα (Εσπερινά)</a></span></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- <span class="Apple-style-span" style="color: #990000;">ΜΑΘΗΜΑΤΙΚΑ ΚΑΙ ΣΤΟΙΧΕΙΑ &nbsp;</span></span><br />
<span class="Apple-style-span" style="color: #990000; font-family: Arial, Helvetica, sans-serif;">&nbsp; ΣΤΑΤΙΣΤΙΚΗΣ</span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><span class="Apple-style-span" style="color: #38761d;">&nbsp;</span><span class="Apple-style-span" style="color: #38761d;"><u><a href="https://docs.google.com/viewer?a=v&amp;pid=explorer&amp;chrome=true&amp;srcid=0B_NUXAZTjZoeOTcxY2YxMDgtYzE0NC00NGMzLWI0NjktMDdjNWQ3NDcyMzA2&amp;hl=en">Θέματα </a></u></span></span><br />
<span class="Apple-style-span" style="color: #38761d; font-family: Arial, Helvetica, sans-serif;">&nbsp;<a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/math_gen_ap__2011(1).pdf">Απαντήσεις (φροντιστήριο Στόχος) </a></span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">&nbsp;<a href="http://www.minedu.gov.gr/publications/docs2011/them_mat_gen_d_esp_no_1106.pdf">Θέματα (Εσπερινά)</a></span><br />
<!--more--></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- <span class="Apple-style-span" style="color: #990000;">ΙΣΤΟΡΙΑ</span></span><br />
<span class="Apple-style-span" style="color: #38761d; font-family: Arial, Helvetica, sans-serif;">&nbsp;<a href="http://www.minedu.gov.gr/publications/docs2011/them_ist_gen_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">&nbsp;<a href="http://reviews.in.gr/files/1/2011/Exams/ist_140511.pdf">Απαντήσεις</a></span><br />
&nbsp;<a href="http://www.minedu.gov.gr/publications/docs2011/them_ist_gen_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">Θέματα (Εσπερινά)</span></a></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><br />
</span></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><br />
</span></div></td></tr>
<tr style="margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">ΔΕΥΤΕΡΑ</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">16/5/2011&nbsp;</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #990000; font-family: Arial, Helvetica, sans-serif;">- ΝΕΟΕΛΛΗΝΙΚΗ ΛΟΓΟΤΕΧΝΙΑ</span><br />
<span class="Apple-style-span" style="color: #38761d; font-family: 'Trebuchet MS', sans-serif;">&nbsp;&nbsp;<a href="http://www.minedu.gov.gr/publications/docs2011/them_neoel_kat_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;"><a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/logotexniakat_ap2011.pdf">Aπαντήσεις (φροντιστήριο Στόχος)</a></span><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_neoel_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά)</span></a></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">&nbsp;-<span class="Apple-style-span" style="color: #990000;">ΜΑΘΗΜΑΤΙΚΑ</span></span><br />
<span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;"><span class="Apple-style-span" style="color: #990000;"></span><span class="Apple-style-span" style="color: #38761d;"><a href="https://docs.google.com/viewer?a=v&amp;pid=explorer&amp;chrome=true&amp;srcid=0B_NUXAZTjZoeZGMyZWNmZjYtODg0Ny00OTYzLThlMzEtYTM0YjQ4YjNiN2Fk&amp;hl=en">Θέματα</a></span></span><br />
<span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;"><a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/mathkat_ap2011.pdf">Απαντήσεις (φροντιστήριο Στόχος)&nbsp;</a></span><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_mat_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά)</span></a></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><div></div></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"></div></td></tr>
<tr style="margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">ΤΕΤΑΡΤΗ</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">18/5/2011</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- ΙΣΤΟΡΙΑ</span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><a href="http://www.minedu.gov.gr/publications/docs2011/them_ist_kat_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/istoria_kat_ap2011.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Απαντήσεις (φροντιστήριο Στόχος) </span></a><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_ist_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά)</span></a></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- ΒΙΟΛΟΓΙΑ</span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><a href="http://www.minedu.gov.gr/publications/docs2011/them_bio_kat_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/biologia_kat_apant_2011.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Aπαντήσεις (φροντιστήριο Στόχος) </span></a><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_bio_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά) </span></a></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- ΧΗΜΕΙΑ&nbsp;</span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><a href="http://www.minedu.gov.gr/publications/docs2011/them_biox_kat_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_biox_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά)  </span></a></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- ΑΡΧΕΣ ΟΡΓΑΝΩΣΗΣ ΚΑΙ ΔΙΟΙΚΗΣΗΣ&nbsp;</span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">&nbsp; ΕΠΙΧΕΙΡΗΣΕΩΝ</span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><a href="http://www.minedu.gov.gr/publications/docs2011/them_org_kat_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/aode_ap2011.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Απαντήσεις (φροντιστήριο Στόχος)  </span></a><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_org_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά)  </span></a></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><br />
</span></div></td></tr>
<tr style="margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">ΠΑΡΑΣΚΕΥΗ</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">20/5/2011</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><span class="Apple-style-span" style="color: #0b5394;">-</span> ΑΡΧΑΙΑ ΕΛΛΗΝΙΚΑ</span><br />
<span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;"><a href="http://www.minedu.gov.gr/publications/docs2011/them_arx_kat_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/arxaia_kat_ap2011.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Aπαντήσεις (φροντιστήριο Στόχος) </span></a><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_arx_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά)</span></a></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- ΦΥΣΙΚΗ</span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><a href="http://www.minedu.gov.gr/publications/docs2011/them_fis_kat_c_hmer_no_1106.pdf">Θέματα </a></span><br />
<a href="http://reviews.in.gr/files/1/2011/Exams/fys_200511.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Aπαντήσεις (φροντιστήριο Ορίζοντες)</span></a><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_fis_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά)</span></a></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"></div></td></tr>
<tr style="margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">ΔΕΥΤΕΡΑ</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">23/5/2011</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><span class="Apple-style-span" style="color: #0b5394;">- </span>ΛΑΤΙΝΙΚΑ</span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><a href="http://www.minedu.gov.gr/publications/docs2011/them_lat_kat_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/latinika_kat_ap2011.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Απαντήσεις (φροντιστήριο Στόχος) </span></a><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_lat_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά)  </span></a></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- ΧΗΜΕΙΑ</span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><a href="http://www.minedu.gov.gr/publications/docs2011/them_xhm_kat_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;"><a href="http://reviews.in.gr/files/1/2011/Exams/xhm_230511.pdf">Aπαντήσεις (φροντιστήριο Ορίζοντες) </a></span><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_xhm_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά)  </span></a></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- ΗΛΕΚΤΡΟΛΟΓΙΑ</span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><a href="http://www.minedu.gov.gr/publications/docs2011/them_hlek_kat_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_hlek_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά)  </span></a></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">-ΑΝΑΠΤΥΞΗ ΕΦΑΡΜΟΓΩΝ</span><br />
<span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><a href="http://www.minedu.gov.gr/publications/docs2011/them_plir_kat_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;"><a href="http://reviews.in.gr/files/1/2011/Exams/anef_230511.pdf">Aπαντήσεις (φροντιστήριο Ορίζοντες)  </a></span><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_plir_kat_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά) </span></a></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><br />
</span></div></td></tr>
<tr style="margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">ΤΕΤΑΡΤΗ</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="color: #0b5394; font-family: Arial, Helvetica, sans-serif;">25/5/2011</span></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;">- ΑΡΧΕΣ ΟΙΚΟΝΟΜΙΚΗΣ ΘΕΩΡΙΑΣ</span><br />
<span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;"><a href="http://www.minedu.gov.gr/publications/docs2011/them_oik_epil_c_hmer_no_1106.pdf">Θέματα</a></span><br />
<span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;"><a href="http://reviews.in.gr/files/1/2011/Exams/aoth_250511.pdf">Aπαντήσεις (φροντιστήριο Ορίζοντες) </a></span><br />
<a href="http://www.minedu.gov.gr/publications/docs2011/them_oik_epil_d_esp_no_1106.pdf"><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;">Θέματα (Εσπερινά) </span></a></div></td><td style="border-bottom-color: rgb(0, 0, 0); border-bottom-style: solid; border-bottom-width: 0px; border-left-color: rgb(0, 0, 0); border-left-style: solid; border-left-width: 0px; border-right-color: rgb(0, 0, 0); border-right-style: solid; border-right-width: 0px; border-top-color: rgb(0, 0, 0); border-top-style: solid; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 3px; padding-left: 3px; padding-right: 3px; padding-top: 3px;" valign="top"><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><br />
</span></div><div style="margin-bottom: 5px; margin-left: 0px; margin-right: 0px; margin-top: 5px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span class="Apple-style-span" style="font-family: Arial, Helvetica, sans-serif;"><br />
</span></div></td></tr>
</tbody></table></div></div>
```
NEW:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<p>Θέματα και απαντήσεις των Πανελλαδικών Εξετάσεων 2011 για τα ημερήσια Γενικά Λύκεια. Στον πίνακα υπάρχουν μόνο τα μαθήματα με ενεργό αρχείο PDF.</p>
<!--more-->
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Πέμπτη 12/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Νεοελληνική Γλώσσα</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/glossa_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/ekthesi_ap__2011_x.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 14/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά και Στοιχεία Στατιστικής</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/mathgen_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/math_gen_ap__2011(1).pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 14/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική Γενικής Παιδείας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/fysgen_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 14/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Βιολογία Γενικής Παιδείας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/biogen_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/biologia_gen_ap__2011.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 14/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ιστορία Γενικής Παιδείας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/istgen_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/istgen_2011_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 16/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά Θετικής και Τεχνολογικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/mathkat_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/mathkat_ap2011.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 16/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Νεοελληνική Λογοτεχνία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/logotexniakat_ap2011.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 18/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Βιολογία Θετικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/biokat_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/biologia_kat_apant_2011.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 18/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ιστορία Θεωρητικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/istkat_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/istoria_kat_ap2011.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 18/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Αρχές Οργάνωσης και Διοίκησης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/aode_ap2011.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 20/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/fyskat_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/fyskat_2011_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 20/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Αρχαία Ελληνικά</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/arxaia_kat_ap2011.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 23/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Λατινικά</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="http://www.stoxos.edu.gr/site/gallery/File/themata/2011/apanthseis/latinika_kat_ap2011.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 25/5/2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Αρχές Οικονομικής Θεωρίας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/economy_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2011/eniaio/economy_2011_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
</tbody></table></div>
<p>Θέματα από την ιστοσελίδα των Φροντιστηρίων Κελάφας. Απαντήσεις από το φροντιστήριο Στόχος (stoxos.edu.gr) και από τα Φροντιστήρια Κελάφας.</p>
</article>
```
Evidence: τα 32 links minedu.gov.gr ανακατευθύνουν στην αρχική και τα 6 reviews.in.gr δίνουν 404· κάθε νέο PDF του πίνακα ανοίχτηκε, με σωστό μάθημα και ημερομηνία 2011

## 24 — Πανελλαδικές ΕΠΑΛ 2017: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Τα θέματα της 8ης Ιουνίου 2017 στα Μαθηματικά (Άλγεβρα), για ημερήσια και εσπερινά ΕΠΑΛ: βαθμοί φοιτητή με μέση τιμή, διακύμανση και συντελεστή μεταβολής (Θέμα Β), ηλικίες εργαζομένων με κανονική κατανομή (Θέμα Γ), μελέτη πολυωνυμικής συνάρτησης τρίτου βαθμού (Θέμα Δ).</p>
<details style="margin:16px 0;"><summary>Τελικές απαντήσεις</summary>
<p><strong>Β.</strong> \(\kappa=3\)· \(\overline{x}=5\)· \(s^2=1{,}4\)· \(CV\approx\frac{1{,}18}{5}=23{,}6\%\).</p>
<p><strong>Γ.</strong> \(\overline{x}=40\), \(s=5\)· πάνω από 45 ετών: 16%, δηλαδή 64 εργαζόμενοι· από 30 έως 45 ετών: 81,5%, δηλαδή 326 εργαζόμενοι.</p>
<p><strong>Δ.</strong> \(f'(x)=-(x-1)(x-3)\)· τοπικό ελάχιστο \(f(1)=-\frac13\), τοπικό μέγιστο \(f(3)=1\)· ζητούμενο σημείο \(\left(2,\frac13\right)\)· αφού \(f''(x)=-2x+4\), η τυπική απόκλιση των τεταγμένων είναι \(|-2|\cdot3=6\).</p>
</details>
<p>Αναλυτικές λύσεις (Φροντιστήρια Κελάφας): <a href="https://kelafas.gr/images/stories/Panellinies/2017/epal/maths_epal_2017_a.pdf" rel="noopener" target="_blank">αρχείο PDF</a>.</p>
</div>
</article>
```
Evidence: PDF 4 σελ.· pe1_chk.py: κ=3, μέση τιμή 5, διακύμανση 1,4, ακρότατα −1/3 και 1· 0,16·400=64, 0,815·400=326· συμφωνεί με το PDF λύσεων

## 25 — Πανελλαδικές ΕΠΑΛ 2020: Θέματα και λύσεις στα Μαθηματικά (Άλγεβρα)
OLD:
```
http://kelafas.gr/panelladikes-2020/?filename=wp-content/uploads/2020/06/maths_epal_2020_a.pdf
```
NEW:
```
https://kelafas.gr/wp-content/uploads/2020/06/maths_epal_2020_a.pdf
```
Evidence: η παλιά σελίδα προβολής δεν ανοίγει το αρχείο· το PDF απευθείας: HTTP 200, application/pdf

OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Τα θέματα της 18ης Ιουνίου 2020 στα Μαθηματικά (Άλγεβρα), για ημερήσια και εσπερινά ΕΠΑΛ. Το Θέμα Β είναι ένας πίνακας συχνοτήτων με τα βιβλία που διάβασαν οι μαθητές ενός σχολείου το καλοκαίρι. Το Θέμα Γ ζητά μονοτονία, ακρότατα και όριο για την \(f(x)=x^3-\lambda x^2+2\). Το Θέμα Δ ζητά παράγωγο σύνθετης συνάρτησης, εφαπτομένη και ρυθμό μεταβολής απόστασης για την \(f(x)=(x^2+4x+5)^{20}\).</p>
</div>
</article>
```
Evidence: PDF θεμάτων 4 σελ.· οι λύσεις ελέγχθηκαν: λ=3, ακρότατα f(0)=2 και f(2)=−2, f(−2)=1

## 27 — Πανελλαδικές Εξετάσεις 2012: Θέματα και απαντήσεις σε όλα τα μαθήματα (PDF)
OLD:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<div dir="ltr" style="text-align: left;" trbidi="on"><div style="text-align: justify;">Τα θέματα και οι απαντήσεις των Πανελλαδικών εξετάσεων 2012 σε όλα τα μαθήματα, από τα φροντιστήρια Κελάφα.</div><div dir="ltr" style="text-align: left;" trbidi="on"><div style="text-align: justify;"><table border="0" cellpadding="2" cellspacing="2" style="background-color: white; color: #646464; font-family: Arial, Helvetica, sans-serif; font-size: 12px; line-height: 18px;" w1idth="90%"><tbody>
<tr><td align="center" bgcolor="#ddd091" height="23" style="margin: 0px; padding: 1px;" width="152"><h6 style="color: #d25028; font-family: Georgia, 'Times New Roman', Times, serif; font-size: 15px; font-weight: normal; line-height: 15px; margin: 0px 0px 5px; padding: 0px;">ΗΜΕΡΟMHNIA</h6></td><td align="center" bgcolor="#ddd091" colspan="3" style="margin: 0px; padding: 1px;"><h6 style="color: #d25028; font-family: Georgia, 'Times New Roman', Times, serif; font-size: 15px; font-weight: normal; line-height: 15px; margin: 0px 0px 5px; padding: 0px;">ΕΞΕΤΑΖΟΜΕΝΟ ΜΑΘΗΜΑ</h6></td></tr>
<tr><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><b><strong><b><strong><b>&nbsp;<b><strong><b><b><b><strong><b><span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b><strong><b>ΔΕΥΤΕΡΑ &nbsp;21</b></strong>/5/2012</b></span></b></span></b></span></b></strong></b></b></b></strong></b></b></strong></b></strong></b></td><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px;" width="363"><div align="center" style="margin: 0px; padding: 0px;"><b>ΕΚΘΕΣΗ - ΕΚΦΡΑΣΗ ΓΕΝΙΚΗΣ ΠΑΙΔΕΙΑΣ</b></div></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;" width="81"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/glossa_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/glossa_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td colspan="7" height="4" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="4" style="margin: 0px; padding: 1px;"><span style="font-weight: bold;">ΤΕΤΑΡΤΗ 23/5/2012</span></td><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px;"><b>ΜΑΘΗΜΑΤΙΚΑ &amp; ΣΤΟΙΧΕΙΑ ΣΤΑΤΙΣΤΙΚΗΣ</b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/mathgen_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/mathgen_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px;"><b>ΒΙΟΛΟΓΙΑ ΓΕΝΙΚΗΣ ΠΑΙΔΕΙΑΣ</b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/biogen_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/biogen_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px;"><b>ΦΥΣΙΚΗ ΓΕΝΙΚΗΣ ΠΑΙΔΕΙΑΣ</b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/fysgen_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/fysgen_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px;"><b>ΙΣΤΟΡΙΑ ΓΕΝΙΚΗΣ ΠΑΙΔΕΙΑΣ</b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/istgen_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/istgen_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td colspan="7" height="5" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="2" style="margin: 0px; padding: 1px;"><strong>ΠΑΡΑΣΚΕΥΗ 25/5/2012</strong></td><td align="center" bgcolor="#fef4ca" height="20" style="margin: 0px; padding: 1px;"><div align="center" style="margin: 0px; padding: 0px;"><b>ΦΥΣΙΚΗ ΘΕΤΙΚΗΣ &amp; ΤΕΧΝΟΛΟΓΙΚΗΣ</b></div></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/fyskat_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/fyskat_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px;"><div align="center" style="margin: 0px; padding: 0px;"><b>ΝΕΟΕΛΛΗΝΙΚΗ ΛΟΓΟΤΕΧΝΙΑ ΘΕΩΡΗΤΙΚΗΣ</b></div></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/logo_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/logo_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td colspan="7" height="7" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="2" style="margin: 0px; padding: 1px;"><strong>ΔΕΥΤΕΡΑ 28/5/2012</strong></td><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px;"><div align="center" style="margin: 0px; padding: 0px;"><b>ΜΑΘΗΜΑΤΙΚΑ ΘΕΤΙΚΗΣ &amp; ΤΕΧΝΟΛΟΓΙΚΗΣ</b></div></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/mathkat_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/mathkat_2012_a7.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px;"><b>ΑΡΧΑΙΑ ΕΛΛΗΝΙΚΑ ΘΕΩΡΗΤΙΚΗΣ</b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/arxaia_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/arxaia_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td colspan="7" height="3" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="4" style="margin: 0px; padding: 1px;"><strong><b><b>ΤΕΤΑΡΤΗ<span class="Apple-style-span" style="font-weight: normal;"><strong><b>&nbsp;30/5/2012</b></strong></span></b></b></strong></td><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px;"><div align="center" style="margin: 0px; padding: 0px;"><b>ΒΙΟΛΟΓΙΑ ΘΕΤΙΚΗΣ</b></div></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/biokat_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/biokat_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px;"><b>ΙΣΤΟΡΙΑ ΘΕΩΡΗΤΙΚΗΣ</b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/istkat_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/istkat_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px;"><b>&nbsp;<b>ΑΡΧΕΣ ΟΡΓΑΝΩΣΗΣ &amp; ΔΙΟΙΚΗΣΗΣ&nbsp;<span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b>ΤΕΧΝΟΛΟΓΙΚΗΣ</b></span></b></span></b></b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/organosi_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/organosi_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px;"><b><b>ΧΗΜΕΙΑ - ΒΙΟΧΗΜΕΙΑ&nbsp;<span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b>ΤΕΧΝΟΛΟΓΙΚΗΣ</b></span></b></span></b></b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/biochem_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/biochem_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td colspan="7" height="3" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="4" style="margin: 0px; padding: 1px;"><b><strong><b><strong><b>&nbsp;<b><strong><b><b><b><strong><b><span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b><strong><b>ΠΑΡΑΣΚΕΥΗ &nbsp;1</b></strong>/6/2012</b></span></b></span></b></span></b></strong></b></b></b></strong></b></b></strong></b></strong></b></td><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px;"><b>ΧΗΜΕΙΑ ΘΕΤΙΚΗΣ</b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/chem_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/chem_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px;"><b>ΛΑΤΙΝΙΚΑ ΘΕΩΡΗΤΙΚΗΣ</b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/latin_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/latin_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" class="Apple-style-span" color="#0000ff" font="" span="" style="margin: 0px; padding: 1px;" td=""><b>&nbsp;<b>ΑΝΑΠΤΥΞΗ ΕΦΑΡΜΟΓΩΝ&nbsp;<span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b>ΤΕΧΝΟΛΟΓΙΚΗΣ</b></span></b></span></b></b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/anef_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/anef_2012_a5.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" class="Apple-style-span" color="#0000ff" font="" span="" style="margin: 0px; padding: 1px;" td=""><b>&nbsp;<b>ΗΛΕΚΤΡΟΛΟΓΙΑ&nbsp;<span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b>ΤΕΧΝΟΛΟΓΙΚΗΣ</b></span></b></span></b></b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/elec_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/elec_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
<tr><td colspan="7" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><span style="font-weight: bold;">ΤΡΙΤΗ 5/6/2012</span></td><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px;" width="363"><div align="center" style="margin: 0px; padding: 0px;"><b>ΑΡΧΕΣ ΟΙΚΟΝΟΜΙΚΗΣ ΘΕΩΡΙΑΣ</b></div></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;" width="81"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/economy_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b>ΘΕΜΑΤΑ</b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;" width="103"><a href="http://www.kelafas.gr/themata.html?filename=2012/eniaio/economy_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b>ΑΠΑΝΤΗΣΕΙΣ</b></a></td></tr>
</tbody></table></div></div></div>
</article>
```
NEW:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<p>Τα θέματα και οι απαντήσεις των Πανελλαδικών Εξετάσεων 2012 σε όλα τα μαθήματα των ημερήσιων Γενικών Λυκείων, από τα Φροντιστήρια Κελάφας. Κάθε σύνδεσμος ανοίγει απευθείας το αρχείο PDF.</p>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 21/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Έκθεση – Έκφραση</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/glossa_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/glossa_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 23/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά και Στοιχεία Στατιστικής</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/mathgen_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/mathgen_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 23/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Βιολογία Γενικής Παιδείας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/biogen_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/biogen_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 23/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική Γενικής Παιδείας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/fysgen_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 23/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ιστορία Γενικής Παιδείας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/istgen_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/istgen_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 25/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική Θετικής και Τεχνολογικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/fyskat_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/fyskat_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 25/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Νεοελληνική Λογοτεχνία Θεωρητικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/logo_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/logo_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 28/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά Θετικής και Τεχνολογικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/mathkat_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/mathkat_2012_a7.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 28/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Αρχαία Ελληνικά Θεωρητικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/arxaia_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/arxaia_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 30/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Βιολογία Θετικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/biokat_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/biokat_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 30/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ιστορία Θεωρητικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/istkat_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/istkat_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 30/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Αρχές Οργάνωσης και Διοίκησης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/organosi_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/organosi_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 30/5/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία – Βιοχημεία Τεχνολογικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/biochem_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/biochem_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 1/6/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία Θετικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/chem_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/chem_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 1/6/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Λατινικά Θεωρητικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/latin_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/latin_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 1/6/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ανάπτυξη Εφαρμογών σε Προγραμματιστικό Περιβάλλον</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/anef_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/anef_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 1/6/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ηλεκτρολογία Τεχνολογικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/elec_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/elec_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τρίτη 5/6/2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Αρχές Οικονομικής Θεωρίας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/economy_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/eniaio/economy_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
</tbody></table></div>
</article>
```
Evidence: οι παλιοί σύνδεσμοι themata.html?filename=… ανοίγουν κενή σελίδα· τα ίδια αρχεία στο /images/stories/Panellinies/ δίνουν application/pdf (λείπει μόνο το fysgen_2012_a)

## 28 — Μαθηματικά ΕΠΑΛ και Εσπερινών Λυκείων 2012: Θέματα και απαντήσεις (PDF)
OLD:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<div dir="ltr" style="text-align: left;" trbidi="on"><div dir="ltr" style="text-align: left;" trbidi="on"><div style="text-align: center;"><span style="background-color: #0b5394; color: white; font-size: large;">ΕΣΠΕΡΙΝΑ ΛΥΚΕΙΑ</span></div><table border="0" cellpadding="2" cellspacing="2" style="background-color: white; color: #646464; font-family: Arial, Helvetica, sans-serif; line-height: 18px;" w1idth="90%"><tbody>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px;"><b><span style="font-size: large;">ΜΑΘΗΜΑΤΙΚΑ &amp; ΣΤΟΙΧΕΙΑ ΣΤΑΤΙΣΤΙΚΗΣ</span></b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/esperina/mathgen_esp_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b><span style="font-size: large;">ΘΕΜΑΤΑ</span></b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/esperina/mathgen_esp_2012_a.pdf" style="color: #d25028; text-decoration: none;"><b><span style="font-size: large;">ΑΠΑΝΤΗΣΕΙΣ</span></b></a></td></tr>
</tbody></table></div><div style="text-align: center;"><table border="0" cellpadding="2" cellspacing="2" style="background-color: white; color: #646464; font-family: Arial, Helvetica, sans-serif; line-height: 18px; text-align: center;" w1idth="90%"><tbody>
<tr><td bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; text-align: center;"><div style="margin: 0px; padding: 0px; text-align: center;"><b><span style="font-size: large;">ΜΑΘΗΜΑΤΙΚΑ ΘΕΤΙΚΗΣ &amp; ΤΕΧΝΟΛΟΓΙΚΗΣ</span></b></div></td><td bgcolor="#f0ecda" style="margin: 0px; padding: 1px; text-align: center;"><a href="http://www.kelafas.gr/themata.html?filename=2012/esperina/mathkat_esp_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b><span style="font-size: large;">ΘΕΜΑΤΑ</span></b></a></td><td bgcolor="#f0ecda" style="margin: 0px; padding: 1px; text-align: center;"><a href="http://www.kelafas.gr/themata.html?filename=2012/esperina/mathkat_esp_2012_a1.pdf" style="color: #d25028; text-decoration: none;"><b><span style="font-size: large;">ΑΠΑΝΤΗΣΕΙΣ</span></b></a></td></tr>
</tbody></table><span style="background-color: #a64d79; color: white; font-size: large;">ΕΠΑΝΑΛΗΠΤΙΚΕΣ ΕΞΕΤΑΣΕΙΣ</span><br />
<table border="0" cellpadding="2" cellspacing="2" style="background-color: white; color: #646464; font-family: Arial, Helvetica, sans-serif; line-height: 18px;" w1idth="90%"><tbody>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px;"><div align="center" style="margin: 0px; padding: 0px;"><b><span style="font-size: large;">ΜΑΘΗΜΑΤΙΚΑ ΘΕΤΙΚΗΣ &amp; ΤΕΧΝΟΛΟΓΙΚΗΣ</span></b></div></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/epanaliptikes/esp/mathkat_esp_epan_2012_e.pdf" style="color: #d25028; text-decoration: none;"><b><span style="font-size: large;">ΘΕΜΑΤΑ</span></b></a></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;"><strong><span style="font-size: large;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
</tbody></table><span style="background-color: #0b5394; color: #eeeeee; font-size: large;">ΕΠΑΓΓΕΛΜΑΤΙΚΑ ΛΥΚΕΙΑ</span></div><table border="0" cellpadding="2" cellspacing="2" style="background-color: white; color: #646464; font-family: Arial, Helvetica, sans-serif; font-size: 12px; line-height: 18px;"><tbody>
<tr><td bgcolor="#e5ddb9" class="border" height="25" style="margin: 0px; padding: 1px; text-align: center;"><strong><span style="font-size: large;">ΜΑΘΗΜΑΤΙΚΑ Ι (Ημερησίων)</span></strong></td><td bgcolor="#f0ecda" class="border" style="margin: 0px; padding: 1px; width: 138px;"><div align="center" style="margin: 0px; padding: 0px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/epal/math_epal_2012_e.pdf" style="color: #d25028; text-decoration: none;"><strong><span style="font-size: large;">ΘΕΜΑΤΑ</span></strong></a></div><span style="font-size: large;"><a href="http://www.kelafas.gr/themata.html?filename=2011/epal/math_epal_2011_e.pdf" style="color: #d25028; text-decoration: none;"></a></span></td><td bgcolor="#f0ecda" class="border" style="margin: 0px; padding: 1px; width: 161px;"><div align="center" style="margin: 0px; padding: 0px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/epal/math_epal_2012_a.pdf" style="color: #d25028; text-decoration: none;"><strong><span style="font-size: large;">AΠANTΗΣΕΙΣ</span></strong></a></div><span style="font-size: large;"><a href="http://www.kelafas.gr/themata.html?filename=2011/epal/math_epal_2011_a.pdf" style="color: #d25028; text-decoration: none;"></a></span></td></tr>
<tr><td bgcolor="#e5ddb9" class="border" height="25" style="margin: 0px; padding: 1px; text-align: center;"><span style="font-size: large;"><strong>ΜΑΘΗΜΑΤΙΚΑ Ι</strong>&nbsp;<strong>(Εσπερινών)</strong></span></td><td bgcolor="#f0ecda" class="border" style="margin: 0px; padding: 1px; width: 138px;"><div align="center" style="margin: 0px; padding: 0px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/epal/math_epal_esp_2012_e.pdf" style="color: #d25028; text-decoration: none;"><strong><span style="font-size: large;">ΘΕΜΑΤΑ</span></strong></a></div><span style="font-size: large;"><a href="http://www.kelafas.gr/themata.html?filename=2011/epal/math_epal_esp_2011_e.pdf" style="color: #d25028; text-decoration: none;"></a></span></td><td bgcolor="#f0ecda" class="border" style="margin: 0px; padding: 1px; width: 161px;"><div align="center" style="margin: 0px; padding: 0px;"><a href="http://www.kelafas.gr/themata.html?filename=2012/epal/math_epal_esp_2012_a1.pdf" style="color: #d25028; text-decoration: none;"><strong><span style="font-size: large;">AΠANTΗΣΕΙΣ</span></strong></a></div></td></tr>
</tbody></table></div>
</article>
```
NEW:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<p>Τα θέματα Μαθηματικών των Πανελλαδικών Εξετάσεων 2012 για τα Εσπερινά Γενικά Λύκεια και τα Επαγγελματικά Λύκεια, από τα Φροντιστήρια Κελάφας. Για τα ΕΠΑΛ υπάρχουν και τα θέματα του 2011.</p>
<h2 style="font-size:20px;">Εσπερινά Γενικά Λύκεια</h2>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά και Στοιχεία Στατιστικής</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/esperina/mathgen_esp_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/esperina/mathgen_esp_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά Θετικής και Τεχνολογικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/esperina/mathkat_esp_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά Κατεύθυνσης, επαναληπτικές εξετάσεις</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/epanaliptikes/esp/mathkat_esp_epan_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/epanaliptikes/esp/mathkat_esp_epan_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
</tbody></table></div>
<h2 style="font-size:20px;">Επαγγελματικά Λύκεια</h2>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά Ι, ημερήσια ΕΠΑΛ, 2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/epal/math_epal_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2012/epal/math_epal_2012_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά Ι, εσπερινά ΕΠΑΛ, 2012</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2012/epal/math_epal_esp_2012_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά Ι, ημερήσια ΕΠΑΛ, 2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/epal/math_epal_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2011/epal/math_epal_2011_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά Ι, εσπερινά ΕΠΑΛ, 2011</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2011/epal/math_epal_esp_2011_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
</tbody></table></div>
</article>
```
Evidence: κάθε PDF του πίνακα απαντά application/pdf· δύο αρχεία απαντήσεων (mathkat_esp_2012_a1, math_epal_esp_2012_a1) δεν υπάρχουν πια· ο τύπος Ι και η χρονιά φαίνονται στην πρώτη σελίδα

## 30 — Πανελλαδικές Εξετάσεις 2013: Θέματα και απαντήσεις ανά ημέρα και μάθημα (PDF)
OLD:
```
Το <b><span style="color: red;">e</span><span style="color: blue;">i</span><span style="color: #990000;">s</span><span style="color: #6aa84f;">a</span><span style="color: #e69138;">t</span><span style="color: #351c75;">o</span><span style="color: magenta;">p</span><span style="color: #3d85c6;">o</span><span style="color: #cc0000;">n</span></b> εύχεται καλή επιτυχία σε όλους τους μαθητές&nbsp;που συμμετέχουν στις Πανελλαδικές Εξετάσεις. Από αυτήν την στήλη θα μπορούν οι υποψήφιοι να βλέπουν έγκαιρα τις απαντήσεις των θεμάτων στο μάθημα της κάθε ημέρας.</div>
<div class="" style="clear: both; text-align: center;">
Δευτέρα 27 Μαΐου 2013&nbsp;</div>
<div class="" style="clear: both; text-align: center;">
<b><span style="color: #0b5394;">Εξεταζόμενα μαθήματα:</span></b>&nbsp;</div>
<div style="text-align: center;">
<b><span style="color: #cc0000;">ΑΡΧΑΙΑ ΕΛΛΗΝΙΚΑ</span></b></div>
<div style="text-align: center;">
<b><span style="color: #cc0000;">ΜΑΘΗΜΑΤΙΚΑ</span></b></div>
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi0Kj0VluqZOxL7yTLdVuxZ1DopevzbPBirTF4aMfu9xXQ0jrLvxM8mycejR0cPDfb6ayDwZd2nBcGhzC9j-jt5bkPuwubY-H0hRPipdHBT8bBIUzi02BDcEEFfRl59suD0LYOYzxLsskI/s1600/Untitled.png" imageanchor="1" style="margin-left: -100em; margin-right: -100em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:340px;max-width:100%;" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi0Kj0VluqZOxL7yTLdVuxZ1DopevzbPBirTF4aMfu9xXQ0jrLvxM8mycejR0cPDfb6ayDwZd2nBcGhzC9j-jt5bkPuwubY-H0hRPipdHBT8bBIUzi02BDcEEFfRl59suD0LYOYzxLsskI/s1600/Untitled.png" alt="▪Πανελλαδικές εξετάσεις 2013 - Τα θέματα και οι απαντήσεις τους από τα Φροντιστήρια Κελάφα - Εικόνα 2"/></a></div>

```
NEW:
```
Τα θέματα των Πανελλαδικών Εξετάσεων 2013 για τα ημερήσια Γενικά Λύκεια και οι απαντήσεις των Φροντιστηρίων Κελάφας, ανά ημέρα και μάθημα.</div>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 17/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Νεοελληνική Γλώσσα</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/glossa_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/glossa_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 20/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά και Στοιχεία Στατιστικής</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/mathgen_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 20/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική Γενικής Παιδείας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/fysgen_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/fysgen_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 20/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Βιολογία Γενικής Παιδείας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/biogen_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/biogen_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 20/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ιστορία Γενικής Παιδείας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/istgen_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/istgen_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 22/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική Θετικής και Τεχνολογικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/fyskat_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/fyskat_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 22/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Νεοελληνική Λογοτεχνία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/logo_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/logo_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 24/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Βιολογία Θετικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/biokat_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/biokat_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 24/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία – Βιοχημεία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/biochem_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/biochem_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 24/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ιστορία Θεωρητικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/istkat_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/istkat_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 27/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Μαθηματικά Θετικής και Τεχνολογικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/mathkat_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/mathkat_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 27/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Αρχαία Ελληνικά</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/arxaia_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/arxaia_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 29/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία Θετικής Κατεύθυνσης</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/chem_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/chem_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 29/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ανάπτυξη Εφαρμογών σε Προγραμματιστικό Περιβάλλον</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/anef_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/anef_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 29/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ηλεκτρολογία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/elec_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/elec_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 29/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Λατινικά</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/latin_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/latin_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 31/5/2013</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Αρχές Οικονομικής Θεωρίας</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/economy_2013_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2013/eniaio/economy_2013_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
</tbody></table></div>

```
Evidence: κάθε PDF ανοίχτηκε· μάθημα και ημερομηνία από την πρώτη σελίδα του. Η εικόνα «Θέματα ημερησίων/εσπερινών» αφαιρέθηκε, γιατί δεν οδηγούσε πουθενά

OLD:
```
Κάντε κλικ <a href="http://www.kelafas.gr/2013.html">εδώ</a>, για να δείτε τα θέματα και τις απαντήσεις στα σημερινά μαθήματα.&nbsp;
```
NEW:
```
Πηγή: <a href="https://kelafas.gr/2011/04/17/2013/">Φροντιστήρια Κελάφας, Πανελλαδικές 2013</a>
```
Evidence: η παλιά διεύθυνση ανακατευθύνει σε αυτήν (HTTP 200)

## 33 — Μαθηματικά Γενικής Παιδείας, Πανελλαδικές 2015: Θέματα και λύσεις (PDF)
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Τα θέματα της 20ής Μαΐου 2015 στα Μαθηματικά και Στοιχεία Στατιστικής, για ημερήσια Γενικά Λύκεια. Το Θέμα Β αφορά πιθανότητες ενδεχομένων που βρίσκονται από τις ρίζες εξισώσεων, το Θέμα Γ ομαδοποιημένες παρατηρήσεις σε πέντε κλάσεις και το Θέμα Δ το εμβαδόν ορθογωνίου εγγεγραμμένου σε κύκλο ακτίνας 5.</p>
</div>
</article>
```
Evidence: PDF θεμάτων (5 σελ.) και λύσεων (8 σελ.)· τα δύο αρχεία των Εσπερινών στο blogs.sch.gr ανοίγουν (HTTP 200)· ν=1780/8,9=200, μέγιστο στο 5√2

## 34 — Πανελλαδικές Εξετάσεις 2016: Θέματα και απαντήσεις, νέο και παλαιό σύστημα (PDF)
OLD:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<div dir="ltr" style="text-align: left;" trbidi="on">
<div style="text-align: center;">
<span style="color: #990000; font-size: x-large;">ΠΑΝΕΛΛΑΔΙΚΕΣ ΕΞΕΤΑΣΕΙΣ</span></div>
<div style="text-align: center;">
<span style="color: #990000; font-size: x-large;">ΗΜΕΡΗΣΙΩΝ ΛΥΚΕΙΩΝ 2016</span></div>
<table border="0" cellpadding="2" cellspacing="2" style="background-color: white; color: #646464; font-family: Arial, Helvetica, sans-serif; font-size: 12px; line-height: 18px; width: 461px;" w1idth="90%"><tbody>
<tr><td align="center" bgcolor="#ddd091" height="23" style="margin: 0px; padding: 1px; width: 138px;" width="152"><h6 style="color: #d25028; font-weight: normal; line-height: 15px; margin: 0px 0px 5px; padding: 0px;">
<span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">
ΗΜΕΡΟMHNIA</span></h6>
</td><td align="center" bgcolor="#ddd091" colspan="3" style="margin: 0px; padding: 1px; width: 461px;"><h6 style="color: #d25028; font-weight: normal; line-height: 15px; margin: 0px 0px 5px; padding: 0px;">
<span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">
ΕΞΕΤΑΖΟΜΕΝΟ ΜΑΘΗΜΑ</span></h6>
</td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="2" style="margin: 0px; padding: 1px; width: 138px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΔΕΥΤΕΡΑ</strong><strong>&nbsp;</strong></span><br />
<span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>16/5/2016</strong></span></td><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px; width: 291px;" width="363"><div align="center" style="margin: 0px; padding: 0px;">
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">&nbsp; &nbsp; ΝΕΟΕΛΛΗΝΙΚΗ ΓΛΩΣΣΑ ΓΕΝΙΚΗΣ ΠΑΙΔΕΙΑΣ &nbsp; &nbsp; &nbsp; (νέο σύστημα)</span></strong></div>
</td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;" width="81"><b><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://docs.google.com/viewerng/viewer?url=http://kelafas.gr/images/stories/Panellinies/2016/eniaio/glossa_2016_e.pdf">ΘΕΜΑΤΑ</a></span></b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><b><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://docs.google.com/viewerng/viewer?url=http://kelafas.gr/images/stories/Panellinies/2016/eniaio/glossa_2016_a.pdf">ΑΠΑΝΤΗΣΕΙΣ</a></span></b></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;" width="363"><div align="center" style="margin: 0px; padding: 0px;">
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΝΕΟΕΛΛΗΝΙΚΗ ΓΛΩΣΣΑ ΓΕΝΙΚΗΣ ΠΑΙΔΕΙΑΣ (παλαιό σύστημα)</span></strong></div>
</td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px;" width="81"><b><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://docs.google.com/viewerng/viewer?url=http://kelafas.gr/images/stories/Panellinies/2016/eniaio/glossa_2016_e.pdf">ΘΕΜΑΤΑ</a></span></b></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><b><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://docs.google.com/viewerng/viewer?url=http://kelafas.gr/images/stories/Panellinies/2016/eniaio/glossa_2016_a.pdf">ΑΠΑΝΤΗΣΕΙΣ</a></span></b></td></tr>
<tr><td colspan="7" height="3" style="margin: 0px; padding: 1px;" td=""></td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="4" style="margin: 0px; padding: 1px; width: 138px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΤΕΤΑΡΤΗ&nbsp;</span></strong><br />
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">18/5/2016</span></strong></td><td align="center" bgcolor="#fef4ca" height="20" style="margin: 0px; padding: 1px; width: 291px;"><div align="center" style="margin: 0px; padding: 0px;">
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΜΑΘΗΜΑΤΙΚΑ ΠΡΟΣΑΝΑΤΟΛΙΣΜΟΥ</span></strong></div>
<div align="center" style="margin: 0px; padding: 0px;">
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">(νέο σύστημα)</span></strong></div>
</td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://docs.google.com/viewerng/viewer?url=http://kelafas.gr/images/stories/Panellinies/2016/eniaio/mathkat_2016_e.pdf">ΘΕΜΑΤΑ</a></span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://docs.google.com/viewerng/viewer?url=http://kelafas.gr/images/stories/Panellinies/2016/eniaio/mathkat_2016_a.pdf">ΑΠΑΝΤΗΣΕΙΣ</a></span></strong></td></tr>
<tr><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px; width: 291px;"><div align="center" style="margin: 0px; padding: 0px;">
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΡΧΑΙΑ ΠΡΟΣΑΝΑΤΟΛΙΣΜΟΥ</span></strong></div>
<div align="center" style="margin: 0px; padding: 0px;">
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">(νέο σύστημα)</span></strong></div>
</td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://docs.google.com/viewerng/viewer?url=http://kelafas.gr/images/stories/Panellinies/2016/eniaio/arxaia_2016_e.pdf">ΘΕΜΑΤΑ</a></span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://docs.google.com/viewerng/viewer?url=http://kelafas.gr/images/stories/Panellinies/2016/eniaio/arxaia_2016_a.pdf">ΑΠΑΝΤΗΣΕΙΣ</a></span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" height="20" style="margin: 0px; padding: 1px; width: 291px;"><div align="center" style="margin: 0px; padding: 0px;">
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΜΑΘΗΜΑΤΙΚΑ ΘΕΤΙΚΗΣ &amp; ΤΕΧΝΟΛΟΓΙΚΗΣ</span></strong></div>
<div align="center" style="margin: 0px; padding: 0px;">
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">(παλαιό σύστημα)</span></strong></div>
</td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://docs.google.com/viewerng/viewer?url=http://kelafas.gr/images/stories/Panellinies/2016/eniaio/mathkat_2016_e.pdf">ΘΕΜΑΤΑ</a></span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;"><div align="center" style="margin: 0px; padding: 0px;">
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΡΧΑΙΑ ΘΕΩΡΗΤΙΚΗΣ</span></strong></div>
<div align="center" style="margin: 0px; padding: 0px;">
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">(παλαιό σύστημα)</span></strong></div>
</td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://docs.google.com/viewerng/viewer?url=http://kelafas.gr/images/stories/Panellinies/2016/eniaio/arxaia_2016_e.pdf">ΘΕΜΑΤΑ</a></span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td colspan="7" height="3" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="6" style="margin: 0px; padding: 1px; width: 138px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΠΑΡΑΣΚΕΥΗ</strong><strong>&nbsp;</strong></span><br />
<span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>20/5/2016</strong></span></td><td bgcolor="#fef4ca" style="margin: 0px; padding: 1px; text-align: center; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; ΜΑΘΗΜΑΤΙΚΑ &amp; ΣΤΟΙΧΕΙΑ ΣΤΑΤΙΣΤΙΚΗΣ</strong><strong>&nbsp; &nbsp; &nbsp; (νέο σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://www.minedu.gov.gr/publications/docs2016/EXETASEIS-2016/them_mat_gen_c_hmer_ns_160520.pdf">ΘΕΜΑΤΑ</a></span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px; width: 291px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΙΣΤΟΡΙΑ ΓΕΝΙΚΗΣ ΠΑΙΔΕΙΑΣ &nbsp;(νέο σύστημα)</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://www.minedu.gov.gr/publications/docs2016/EXETASEIS-2016/them_ist_gen_c_hmer_ns_160520.pdf">ΘΕΜΑΤΑ</a></span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΒΙΟΛΟΓΙΑ ΓΕΝΙΚΗΣ ΠΑΙΔΕΙΑΣ (παλαιό σύστημα)</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://www.minedu.gov.gr/publications/docs2016/EXETASEIS-2016/them_mat_gen_c_hmer_ns_160520.pdf">ΘΕΜΑΤΑ</a></span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong><br />
<!--more--></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">&nbsp; &nbsp; &nbsp; &nbsp;ΜΑΘΗΜΑΤΙΚΑ &amp; ΣΤΟΙΧΕΙΑ ΣΤΑΤΙΣΤΙΚΗΣ &nbsp; &nbsp;(παλαιό σύστημα)</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΦΥΣΙΚΗ ΓΕΝΙΚΗΣ ΠΑΙΔΕΙΑΣ&nbsp;</strong><strong>(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΙΣΤΟΡΙΑ ΓΕΝΙΚΗΣ ΠΑΙΔΕΙΑΣ&nbsp;</strong><strong>(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td colspan="7" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="4" style="margin: 0px; padding: 1px; width: 138px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>&nbsp;ΔΕΥΤΕΡΑ</strong><b>&nbsp;</b><strong>&nbsp;</strong></span><br />
<span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>23/5/2016</strong></span></td><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px; width: 291px;"><div align="center" style="margin: 0px; padding: 0px;">
<span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΦΥΣΙΚΗ ΠΡΟΣΑΝΑΤΟΛΙΣΜΟΥ&nbsp;</strong><strong>(νέο σύστημα)</strong></span></div>
</td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://www.minedu.gov.gr/publications/docs2016/EXETASEIS-2016/them_fis_op_c_hmer_ns_160523.pdf">ΘΕΜΑΤΑ</a></span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong><b><b>ΙΣΤΟΡΙΑ&nbsp;</b><b>&nbsp;ΠΡΟΣΑΝΑΤΟΛΙΣΜΟΥ&nbsp;</b></b></strong><strong>(νέο σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><a href="https://www.minedu.gov.gr/publications/docs2016/EXETASEIS-2016/them_ist_op_c_hmer_ns_160523.pdf">ΘΕΜΑΤΑ</a></span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; ΦΥΣΙΚΗ ΘΕΤΙΚΗΣ &amp; ΤΕΧΝΟΛΟΓΙΚΗΣ &nbsp; &nbsp; &nbsp;</strong><strong>&nbsp;</strong><strong>(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong><b><b>ΙΣΤΟΡΙΑ&nbsp;</b><b>&nbsp;ΘΕΩΡΗΤΙΚΗΣ&nbsp;</b></b></strong><strong>&nbsp;</strong><strong>(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td colspan="7" height="3" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" colspan="1" rowspan="2" style="margin: 0px; padding: 1px; width: 138px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΤΕΤΑΡΤΗ</strong><strong><b>&nbsp;</b></strong></span><br />
<span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong><b><strong><b><strong>25/5/2016</strong></b></strong></b></strong></span></td><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px; width: 291px;" width="363"><div align="center" style="margin: 0px; padding: 0px;">
<strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΡΧΕΣ ΟΙΚΟΝΟΜΙΚΗΣ ΘΕΩΡΙΑΣ (νέο σύστημα)</span></strong></div>
</td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;" width="81"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;" width="103"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;" width="363"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΡΧΕΣ ΟΙΚΟΝΟΜΙΚΗΣ ΘΕΩΡΙΑΣ (παλαιό σύστημα)</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;" width="81"></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;" width="103"></td></tr>
<tr><td colspan="7" height="5" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="5" style="margin: 0px; padding: 1px; width: 138px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΠΑΡΑΣΚΕΥΗ</strong><strong><b>&nbsp;<strong>&nbsp;</strong></b></strong></span><br />
<span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong><b><strong>27/5/2016</strong></b></strong></span></td><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px; width: 291px;"><div align="center" style="margin: 0px; padding: 0px;">
<span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΒΙΟΛΟΓΙΑ ΠΡΟΣΑΝΑΤΟΛΙΣΜΟΥ&nbsp;</strong><strong>&nbsp;</strong><strong>(νέο σύστημα)</strong></span></div>
</td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong><b><b>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;<b>ΑΝΑΠΤΥΞΗ ΕΦΑΡΜΟΓΩΝ ΣΕ &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; ΠΡΟΓΡΑΜΜΑΤΙΣΤΙΚΟ ΠΕΡΙΒΑΛΛΟΝ&nbsp;</b></b></b></strong><strong>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;</strong><strong>(νέο σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΒΙΟΛΟΓΙΑ ΘΕΤΙΚΗΣ&nbsp;</strong><strong>(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong><b><b>&nbsp;<b>ΑΝΑΠΤΥΞΗ ΕΦΑΡΜΟΓΩΝ ΣΕ ΠΡΟΓΡΑΜΜΑΤΙΣΤΙΚΟ ΠΕΡΙΒΑΛΛΟΝ &nbsp;<strong><b><b><b>ΤΕΧΝΟΛΟΓΙΚΗΣ&nbsp;</b></b></b></strong></b></b></b></strong><strong>(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong><b><b><b>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;ΗΛΕΚΤΡΟΛΟΓΙΑ&nbsp;<strong><b><b><b>ΤΕΧΝΟΛΟΓΙΚΗΣ &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;&nbsp;</b></b></b></strong></b></b></b></strong><strong>(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td colspan="7" height="7" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="4" style="margin: 0px; padding: 1px; width: 138px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΔΕΥΤΕΡΑ&nbsp;</strong></span><br />
<span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><b><strong><b><strong><b><b><strong><b><b><b><strong><b><span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b><strong><b>30</b></strong>/<strong><b><strong>5/2016</strong></b></strong></b></span></b></span></b></span></b></strong></b></b></b></strong></b></b></strong></b></strong></b></span></td><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΧΗΜΕΙΑ&nbsp;</strong><strong>(νέο σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΛΑΤΙΝΙΚΑ&nbsp;</strong><strong>(νέο σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" class="Apple-style-span" color="#0000ff" font="" span="" style="margin: 0px; padding: 1px; width: 291px;" td=""><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><b>ΧΗΜΕΙΑ ΘΕΤΙΚΗΣ&nbsp;</b><strong>&nbsp;(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" class="Apple-style-span" color="#0000ff" font="" span="" style="margin: 0px; padding: 1px; width: 291px;" td=""><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΛΑΤΙΝΙΚΑ ΘΕΩΡΗΤΙΚΗΣ&nbsp;</strong><strong>&nbsp;(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td colspan="7" height="7" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#f0ecda" rowspan="4" style="margin: 0px; padding: 1px; width: 138px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>ΤΕΤΑΡΤΗ&nbsp;</strong></span><br />
<span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><b><strong><b><strong><b><b><strong><b><b><b><strong><b><span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b><span class="Apple-style-span" style="font-weight: normal;"><b><strong><b>1</b></strong>/<strong><b><strong>6/2016</strong></b></strong></b></span></b></span></b></span></b></strong></b></b></b></strong></b></b></strong></b></strong></b></span></td><td align="center" bgcolor="#fef4ca" style="margin: 0px; padding: 1px; width: 291px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΒΙΟΛΟΓΙΑ ΓΕΝΙΚΗΣ ΠΑΙΔΕΙΑΣ &nbsp;(νέο σύστημα)</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" style="margin: 0px; padding: 1px; width: 291px;"><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong><b><b>ΝΕΟΕΛΛΗΝΙΚΗ ΛΟΓΟΤΕΧΝΙΑ&nbsp;</b><b>ΘΕΩΡΗΤΙΚΗΣ &nbsp;</b></b></strong><strong>(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" class="Apple-style-span" color="#0000ff" font="" span="" style="margin: 0px; padding: 1px; width: 291px;" td=""><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; ΑΡΧΕΣ ΟΡΓΑΝΩΣΗΣ &amp; ΔΙΟΙΚΗΣΗΣ &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; ΕΠΙΧΕΙΡΗΣΕΩΝ ΤΕΧΝΟΛΟΓΙΚΗΣ &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;&nbsp;</strong><strong>(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
<tr><td align="center" bgcolor="#e5ddb9" class="Apple-style-span" color="#0000ff" font="" span="" style="margin: 0px; padding: 1px; width: 291px;" td=""><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;"><strong>&nbsp; &nbsp; &nbsp; &nbsp;&nbsp;</strong><strong><b><b><b>ΧΗΜΕΙΑ - ΒΙΟΧΗΜΕΙΑ&nbsp;<strong><b><b><b>ΤΕΧΝΟΛΟΓΙΚΗΣ &nbsp;&nbsp;</b></b></b></strong></b></b></b></strong><strong>(παλαιό σύστημα)</strong></span></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 74px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΘΕΜΑΤΑ</span></strong></td><td align="center" bgcolor="#f0ecda" style="margin: 0px; padding: 1px; width: 95px;"><strong><span style="font-family: &quot;times&quot; , &quot;times new roman&quot; , serif; font-size: small;">ΑΠΑΝΤΗΣΕΙΣ</span></strong></td></tr>
</tbody></table>
Πηγή:&nbsp;<a href="http://www.kelafas.gr/">kelafas.gr</a></div>

</article>
```
NEW:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<p>Τα θέματα και οι απαντήσεις των Πανελλαδικών Εξετάσεων 2016 για τα ημερήσια Γενικά Λύκεια, στο νέο και στο παλαιό σύστημα. Στον πίνακα υπάρχουν τα μαθήματα με ενεργό αρχείο PDF.</p>
<!--more-->
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 16/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Νεοελληνική Γλώσσα (νέο και παλαιό σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/glossa_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/glossa_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 18/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><strong>Μαθηματικά</strong> Προσανατολισμού (νέο σύστημα) και Κατεύθυνσης (παλαιό σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/mathkat_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/mathkat_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 18/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Αρχαία Ελληνικά (νέο και παλαιό σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/arxaia_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/arxaia_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 20/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><strong>Μαθηματικά</strong> και Στοιχεία Στατιστικής (νέο και παλαιό σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/mathgen_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/mathgen_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 20/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ιστορία Γενικής Παιδείας (νέο και παλαιό σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/istgen_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/istgen_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 23/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική Προσανατολισμού (νέο σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/fyskat_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/fyskat_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 23/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ιστορία (νέο και παλαιό σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/istkat_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/istkat_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 25/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Αρχές Οικονομικής Θεωρίας (νέο και παλαιό σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/economy_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/economy_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 27/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Βιολογία Προσανατολισμού και Κατεύθυνσης (νέο και παλαιό σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/biokat_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/biokat_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 27/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Ανάπτυξη Εφαρμογών σε Προγραμματιστικό Περιβάλλον (νέο σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/anef_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/anef_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 30/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία Προσανατολισμού (νέο σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/chem_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/chem_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 30/5/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Λατινικά Προσανατολισμού (νέο σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/latin_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/latin_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 1/6/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Βιολογία Γενικής Παιδείας (νέο σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/biogen_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/biogen_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 1/6/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Νεοελληνική Λογοτεχνία (παλαιό σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/logo_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/logo_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 1/6/2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία – Βιοχημεία (παλαιό σύστημα)</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/biochem_2016_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/2016/eniaio/biochem_2016_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
</tbody></table></div>
<p>Πηγή: <a href="http://www.kelafas.gr/">kelafas.gr</a></p>
</article>
```
Evidence: ο παλιός πίνακας είχε 45 «ΘΕΜΑΤΑ/ΑΠΑΝΤΗΣΕΙΣ» χωρίς σύνδεσμο και τη Βιολογία συνδεδεμένη με το PDF των Μαθηματικών· κάθε νέο PDF ανοίχτηκε, με σύστημα, μάθημα και ημερομηνία από την πρώτη σελίδα

## 35 — Εξετάσεις ομογενών 2017 στα Μαθηματικά Προσανατολισμού: Θέματα και απαντήσεις
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Εισαγωγικές εξετάσεις τέκνων Ελλήνων του εξωτερικού, Τρίτη 5 Σεπτεμβρίου 2017, Μαθηματικά Προσανατολισμού. Το Θέμα Β ζητά πλήρη μελέτη μιας εκθετικής συνάρτησης και ένα ολοκλήρωμα, το Θέμα Γ το ελάχιστο εμβαδόν τετραγώνου εγγεγραμμένου σε τετράγωνο και το Θέμα Δ τη μελέτη της \(f\) από τη γραφική παράσταση της \(f'\).</p>
<details style="margin:16px 0;"><summary>Τελικές απαντήσεις</summary>
<p><strong>Β.</strong> \(h(x)=\frac{e^x}{1+e^{2x}}\): αύξουσα στο \((-\infty,0]\), φθίνουσα στο \([0,+\infty)\), μέγιστο \(h(0)=\frac12\)· σύνολο τιμών \(\left(0,\frac12\right]\)· οριζόντια ασύμπτωτη η \(y=0\) και στα δύο άκρα· \(\int_0^1e^xh(x)\,dx=\frac12\ln\frac{1+e^2}{2}\).</p>
<p><strong>Γ.</strong> \(\text{ΕΖ}=\sqrt{2x^2-4x+4}\)· ελάχιστο εμβαδόν 2 cm² για \(x=1\), μέγιστο 4 cm² για \(x=0\) και \(x=2\). Δεν υπάρχει τέτοιο \(x_0\), γιατί \(4e^{x_0}+1\ge5\gt4\).</p>
<p><strong>Δ.</strong> \(\lim_{x\to1}\frac{f(x)}{\ln x}=f'(1)=-3\), ενώ το \(\lim_{x\to0}\frac{x}{f(x)-2}\) δεν είναι πραγματικός αριθμός: ισούται με \(-\infty\), αφού \(f'(0)=0\) και η \(f\) είναι φθίνουσα κοντά στο 0. Η \(f\) είναι φθίνουσα στο \([0,2]\), αύξουσα στο \([2,3]\), κοίλη στο \([0,1]\), κυρτή στο \([1,3]\)· τοπικά μέγιστα στα 0 και 3, ελάχιστο στο 2, σημείο καμπής στο 1. Το μοναδικό \(x_0\) είναι η ρίζα της \(f\) στο \((2,3)\), όπου η \(f\) αλλάζει πρόσημο.</p>
</details>
<p>Αναλυτικές λύσεις (Φροντιστήρια Κελάφας): <a href="https://kelafas.gr/images/stories/Panellinies/2017/omogeneis/mathpros_omo_2017_a.pdf" rel="noopener" target="_blank">αρχείο PDF</a>.</p>
</div>
</article>
```
Evidence: PDF 4 σελ., σελ. 3–4 και ως εικόνα· pe1_chk.py: ολοκλήρωμα ½ln((1+e²)/2), εμβαδά 2 και 4, f'(1)=−3 από το σχήμα· συμφωνεί με το PDF λύσεων

## 36 — Πανελλαδικές ΕΠΑΛ 2022: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Τα θέματα της 4ης Ιουνίου 2022 στα Μαθηματικά (Άλγεβρα), για ημερήσια και εσπερινά ΕΠΑΛ: στατιστικά μέτρα για τις απουσίες πέντε μαθητών (Θέμα Β), μελέτη της \(f(x)=x^3-9x^2+\alpha x+1\) (Θέμα Γ) και συνδυασμός παραγώγου με κανονική κατανομή για τον χρόνο επιστροφής των μαθητών (Θέμα Δ).</p>
<details style="margin:16px 0;"><summary>Τελικές απαντήσεις</summary>
<p><strong>Β.</strong> \(\overline{x}=15\), \(R=20\)· \(s^2=50\)· \(CV=\frac{5\sqrt2}{15}\approx47{,}1\%\gt10\%\), άρα το δείγμα δεν είναι ομοιογενές.</p>
<p><strong>Γ.</strong> \(\alpha=15\)· εφαπτομένη στο \(M(2,3)\): \(y=-9x+21\)· \(f'(x)=3(x-1)(x-5)\), τοπικό μέγιστο \(f(1)=8\) και τοπικό ελάχιστο \(f(5)=-24\)· το όριο είναι \(-6\).</p>
<p><strong>Δ.</strong> \(x\neq-1\), \(f'(x)=\frac{1}{(x+1)^2}\)· \(\overline{x}=9\), \(s=2\)· από 5 έως 11 λεπτά: 81,5%, δηλαδή 1630 μαθητές· πάνω από 15 λεπτά: 0,15%, δηλαδή 3 μαθητές· μετά την αύξηση κατά 3 λεπτά: μέση τιμή 12 και τυπική απόκλιση 2.</p>
</details>
<p>Αναλυτικές λύσεις (Φροντιστήρια Κελάφας): <a href="https://kelafas.gr/wp-content/uploads/2022/06/maths_epal_2022_a.pdf" rel="noopener" target="_blank">αρχείο PDF</a>.</p>
</div>
</article>
```
Evidence: PDF 4 σελ.· pe1_chk.py: διακύμανση 50, εφαπτομένη 21−9x, f(5)=−24, όριο −6, 1630 και 3 μαθητές· συμφωνεί με το PDF λύσεων

## 37 — Πανελλαδικές ΕΠΑΛ 2024: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Οι εξετάσεις έγιναν το Σάββατο 1 Ιουνίου 2024. Το Θέμα Β ζητά παράγωγο, ακρότατα, εφαπτομένη και όριο για την \(f(x)=\frac13x^3-3x^2+5x+\frac13\). Το Θέμα Γ αφορά τις θερμοκρασίες πέντε πόλεων (συντελεστής μεταβολής, μέση τιμή, διάμεσος) και το Θέμα Δ ορθογώνιο τρίγωνο με υποτείνουσα 10.</p>
<p><strong>Προσοχή στο Θέμα Γ:</strong> για \(\kappa=10\) οι τιμές είναι 22, 18, 30, 14, 16, με μέση τιμή 20 αλλά διακύμανση 32. Η τυπική απόκλιση είναι \(\sqrt{32}\approx5{,}66\) και όχι 4, άρα τα δεδομένα της εκφώνησης δεν είναι συμβατά μεταξύ τους.</p>
</div>
</article>
```
Evidence: και τα δύο PDF της Καθημερινής ανοίγουν· pe1_v.py: μέση τιμή 20, διακύμανση 32

## 39 — Πανελλαδικές ΕΠΑΛ 2025: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
OLD:
```
Δείτε <a href="https://www.panellinies.net/mathimatika-epal-2025/">εδώ</a> τις απαντήσεις.
```
NEW:
```
Δείτε τις απαντήσεις: <a href="https://www.panellinies.net/mathimatika-epal-2025/">panellinies.net</a> ή <a href="https://kelafas.gr/wp-content/uploads/2025/06/maths_epal_2025_a.pdf">Φροντιστήρια Κελάφας (PDF)</a>.
<div style="margin:18px 0;">
<p>Οι εξετάσεις έγιναν την Τρίτη 3 Ιουνίου 2025. Το Θέμα Β έχει πίνακα συχνοτήτων με τις υπερωρίες 50 υπαλλήλων. Τα Θέματα Γ και Δ αφορούν δύο πολυωνυμικές συναρτήσεις τρίτου βαθμού, την \(f(x)=-2x^3+6x^2+\alpha\) και την \(f(x)=\frac13x^3+\lambda x^2+7x+\frac23\), με μονοτονία, ακρότατα, εφαπτομένη και όρια.</p>
<p><strong>Διόρθωση:</strong> στο PDF των λύσεων η εφαπτομένη του Γ3 γράφεται στο τέλος \(y=6x+14\). Το σωστό είναι \(y=6x-14\), αφού \(f(1)=-8\) και \(f'(1)=6\).</p>
</div>

```
Evidence: panellinies.net απαντά 403 (όχι νεκρό)· το PDF Κελάφα ανοίγει· για α=−12: f(1)=−2+6−12=−8, f'(1)=−6+12=6, άρα β=−14

## 40 — Μαθηματικά ΕΠΑΛ 2024: Το Θέμα Γ με τα ασύμβατα δεδομένα είχε τεθεί και το 2006
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<h2 style="font-size:20px;">Οι δύο εκφωνήσεις</h2>
<p><strong>2006, Θέμα 1ο.</strong> Δίνονται 5 παρατηρήσεις μιας ποσοτικής μεταβλητής \(X\): 16, 14, 22, 18, \(20+\alpha\), όπου \(\alpha\in\mathbb{R}\). Αν ο συντελεστής μεταβλητότητας (CV) των παρατηρήσεων είναι 20% και η τυπική απόκλισή τους \(s\) είναι 4, τότε: α) να δείξετε ότι η μέση τιμή είναι \(\overline{x}=20\)· β) να υπολογίσετε την τιμή του \(\alpha\)· γ) για αυτή την τιμή του \(\alpha\) να βρείτε τη διάμεσο· δ) είναι το δείγμα ομοιογενές ή όχι και γιατί;</p>
<p><strong>2024, Θέμα Γ.</strong> Το πρωί μιας ημέρας οι τιμές της θερμοκρασίας (σε °C) σε 5 πόλεις της Ελλάδας ήταν 22, 18, \(20+\kappa\), 14, 16, όπου \(\kappa\) πραγματικός αριθμός. Ο συντελεστής μεταβολής είναι \(CV=20\%\) και η τυπική απόκλιση \(s=\lim_{x\to1}\frac{x^2+6x-7}{2x-2}\). Γ1. Να δείξετε ότι \(s=4\). Γ2. Να δείξετε ότι \(\overline{x}=20\). Γ3. Να δείξετε ότι \(\kappa=10\) και να βρείτε τη διάμεσο \(\delta\). Γ4. Αν το μεσημέρι οι τιμές αυξήθηκαν κατά 10%, να υπολογίσετε τον νέο συντελεστή μεταβολής.</p>
<h2 style="font-size:20px;">Γιατί τα δεδομένα δεν είναι συμβατά</h2>
<p>Από \(CV=20\%\) και \(s=4\) προκύπτει \(\overline{x}=20\), άρα \(\frac{90+\alpha}{5}=20\) και \(\alpha=10\). Οι παρατηρήσεις όμως 14, 16, 18, 22, 30 έχουν</p>
\[
s^2=\frac{36+16+4+4+100}{5}=32,
\]
<p>δηλαδή \(s=\sqrt{32}\approx5{,}66\) και \(CV\approx28{,}3\%\). Αντίστροφα, τυπική απόκλιση 4 έχουμε μόνο για \(\alpha=5\) ή \(\alpha=-10\), και τότε η μέση τιμή είναι 19 ή 16. Κανένας αριθμός δεν ικανοποιεί και τις δύο συνθήκες.</p>
</div>
</article>
```
Evidence: εικόνες 40_1–40_4· pe1_v.py: διακύμανση 32 για α=10 και λύσεις s=4 μόνο α=−10, 5

## 41 — Πανελλαδικές Μαθηματικών 2016–2019: Επιλογή θεμάτων, βαθμολόγηση και επιδόσεις
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Εργασία 25 σελίδων (Θεσσαλονίκη, Μάιος 2020). Συγκρίνει τις ετήσιες επιδόσεις στα Μαθηματικά, εξετάζει τα ποσοστά των αριστούχων και την επιλογή των θεμάτων, και εξηγεί πώς λειτουργεί ένα Βαθμολογικό Κέντρο. Από τον πρώτο πίνακά της, για τον Προσανατολισμό Θετικών Σπουδών:</p>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Έτος</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Γραπτά</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Βαθμός κάτω από 10</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Βαθμός 18–20</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">2016</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">19.380</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">46,76%</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">6,60%</td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">2017</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">21.487</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">56,26%</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">4,39%</td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">2018</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">22.866</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">56,21%</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">4,98%</td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">2019</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">21.521</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">46,59%</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">9,74%</td></tr>
</tbody></table></div>
</div>
</article>
```
Evidence: PDF 25 σελ.· τα ποσοστά ελέγχθηκαν με τα πλήθη του ίδιου πίνακα: 9062/19380, 12087/21487, 12854/22866, 10027/21521 και 1278, 944, 1140, 2097

## 42 — Το εξεταστικό σύστημα του 1971 και τα Ετήσια Δελτία Θεμάτων του Πάλλα
OLD:
```
<a href="https://www.facebook.com/nsmavrogiannis?__cft__[0]=AZVYANQsIXWZBvJ_dEJYZSBiFc26hp9XrGUiEJwn2-rcQJjCNVltfr4yvDYIiRz3-1skzk-7aMiu9yFNkT7Rg6_g_0XiFRGDLatLjMxdozVH4GfWhl_EjNokhC28gXjyY6zLyK6oLss7bZ_XLvRLl3_ZAqzljotNtZYN1rC6M-u2yg&amp;__tn__=-UC%2CP-R">
```
NEW:
```
<a href="https://www.facebook.com/nsmavrogiannis">
```
Evidence: αφαίρεση παραμέτρων παρακολούθησης

OLD:
```
<div style="text-align: justify;">Η δικτατορία είχε
```
NEW:
```
<div style="font-size:15px;text-align: center;"><em>Στην εικόνα: το εξώφυλλο του τεύχους του 1947.</em></div><div style="text-align: justify;">Η δικτατορία είχε
```
Evidence: εικόνα 42_0: «ΤΟ ΕΤΟΣ 1947 ΜΕΤΑ ΤΩΝ ΛΥΣΕΩΝ ΑΥΤΩΝ», όχι σελίδες του 1971

OLD:
```
ευρυμάθεια και και να
```
NEW:
```
ευρυμάθεια και να
```
Evidence: διπλή λέξη

OLD:
```
https://parmenides51.blogspot.com/p/ethsia-deltia-toy-palla.html?fbclid=IwZXh0bgNhZW0CMTAAAR0nBa8k7VmVT6OsDsG_aQx0XTIiAYJLUT3YZP7c7yApsePTLqwfK8xhdiM_aem_Aa1ZYzN0g1aIotzs6vX2v4TbAsLpIPWN-bCFaEQK6wtPQxFYlSL6yeh3xGCJ-ITFpYu5XrFLsh_OqEn_ksdpWuSP
```
NEW:
```
https://parmenides51.blogspot.com/p/ethsia-deltia-toy-palla.html
```
Evidence: αφαίρεση fbclid· η σελίδα ανοίγει και έχει τα τεύχη 1947–80, και του 1971

## 43 — Πανελλαδικές ΕΠΑΛ 2019: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Τα θέματα της 8ης Ιουνίου 2019 στα Μαθηματικά (Άλγεβρα), για ημερήσια και εσπερινά ΕΠΑΛ: δείγμα με άγνωστη τιμή και δεδομένο συντελεστή μεταβολής (Θέμα Β), μελέτη της \(f(x)=\sqrt{x^2-2x+10}\) (Θέμα Γ) και της \(f(x)=x^3-3x^2+\lambda x\) (Θέμα Δ).</p>
<details style="margin:16px 0;"><summary>Τελικές απαντήσεις</summary>
<p><strong>Β.</strong> \(\overline{x}=10\)· \(\kappa=8\)· \(\delta=10{,}5\), \(R=6\)· στις νέες τιμές \(\overline{x}=8\), \(s=2\), \(CV=25\%\gt10\%\), άρα το δείγμα δεν είναι ομοιογενές.</p>
<p><strong>Γ.</strong> Φθίνουσα στο \((-\infty,1]\), αύξουσα στο \([1,+\infty)\), ελάχιστο \(f(1)=3\)· εφαπτομένη στο \(M(5,5)\): \(y=\frac45x+1\)· \(A\left(-\frac54,0\right)\) και \(B(0,1)\).</p>
<p><strong>Δ.</strong> Για \(\lambda=3\): \(f'(x)=3(x-1)^2\), άρα η \(f\) είναι γνησίως αύξουσα και \(f\left(\frac38\right)\lt f\left(\frac56\right)\)· το όριο είναι 6· ελάχιστη κλίση στο σημείο \((1,1)\). Η \(f\) δεν έχει ακρότατα για \(\lambda\ge3\), με μικρότερη τιμή \(\lambda=3\).</p>
</details>
<p>Αναλυτικές λύσεις (Φροντιστήρια Κελάφας): <a href="https://kelafas.gr/wp-content/uploads/2019/06/maths_epal_2019_a.pdf" rel="noopener" target="_blank">αρχείο PDF</a>.</p>
</div>
</article>
```
Evidence: PDF 4 σελ. (σελ. 4 ως εικόνα: παρονομαστής (√x−1)(x²−x))· pe1_chk.py: κ=8, διάμεσος 10,5, εφαπτομένη 4x/5+1, όριο 6· συμφωνεί με το PDF λύσεων

## 44 — Πανελλαδικές ΕΠΑΛ 2023: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Το Θέμα Β ζητά παράγωγο, ακρότατα και όριο για την \(f(x)=2x^3+\alpha x^2-12x+10\). Στο Θέμα Γ οι μαθητές ενός ΕΠΑΛ απάντησαν πόσες ώρες πέρασαν στα μέσα κοινωνικής δικτύωσης και ζητούνται διακύμανση και συντελεστής μεταβολής. Το Θέμα Δ αφορά την \(f(x)=-\frac{1}{x^2}\) και σημεία μιας εφαπτομένης της.</p>
</div>
</article>
```
Evidence: PDF θεμάτων (4 σελ., και ως εικόνα) και λύσεων (9 σελ.) ανοίγουν· οι λύσεις ελέγχθηκαν: α=3, ν3=10, s²=16, εφαπτομένη y=2x−3, CV=4/5

## 45 — Εισιτήριες εξετάσεις 1972: Θέματα Πολυτεχνικού και Φυσικομαθηματικού κύκλου
OLD:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<div dir="ltr" style="text-align: left;" trbidi="on">
<table border="0" cellpadding="2" cellspacing="2" style="background-color: white; color: #646464; font-family: Arial, Helvetica, sans-serif; font-size: 12px; width: 440px;" w1idth="90%"><tbody>
<tr><td align="center" bgcolor="#DDD091" colspan="4" height="23" style="margin: 0px; padding: 1px; width: 582px;" width="152"><span style="font-size: 14px;"><span style="color: #0000cc;"><b>ΠΟΛΥΤΕΧΝΙΚΟΣ ΚΥΚΛΟΣ</b></span></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΠΑΡΑΣΚΕΥΗ&nbsp;</strong><strong>1</strong><strong>/9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΕΚΘΕΣΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/ekthesi_c_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΔΕΥΤΕΡΑ</strong><strong>&nbsp; 4/</strong><strong>9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΦΥΣΙΚΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/fysiki_c_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>&nbsp;&nbsp;</strong><strong>ΤΕΤΑΡΤΗ</strong><strong>&nbsp;&nbsp;</strong><strong>6</strong><strong>/9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">&nbsp;</b><b style="font-size: 14px;">ΑΛΓΕΒΡΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/maths_algebra_c_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><strong style="font-size: 14px;">ΑΠΑΝΤΗΣΕΙΣ</strong></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΠΑΡΑΣΚΕΥΗ&nbsp;</strong><strong>8</strong><strong>/9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΤΡΙΓΩΝΟΜΕΤΡ</b><b style="font-size: 14px;">ΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/maths_trigonometria_c_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><span style="font-size: 14px;"><strong>ΑΠΑΝΤΗΣΕΙΣ</strong></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>&nbsp;</strong><strong>ΔΕΥΤΕΡΑ 11</strong><strong>/9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΓΕΩΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/maths_geo_c_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><strong style="font-size: 14px;">ΑΠΑΝΤΗΣΕΙΣ</strong></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΤΕΤΑΡΤΗ 13</strong><strong>/9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΧΗΜΕ</b><b style="font-size: 14px;">Ι</b><b style="font-size: 14px;">Α</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/chemistry_c_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>&nbsp;</strong><strong>ΣΑΒΒΑΤΟ&nbsp;&nbsp;</strong><strong>16</strong><strong>/9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΓΡΑΜΜΙΚΟ ΣΧΕΔΙΟ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΤΡΙΤΗ&nbsp;</strong><strong>19</strong><strong>/9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΕΛΕΥΘΕΡΟ ΣΧΕΔΙΟ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></td></tr>
<tr><td colspan="7" height="4" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#DDD091" colspan="4" height="23" style="margin: 0px; padding: 1px; width: 582px;" width="152"><span style="font-size: 14px;"><span style="color: #0000cc;"><b>ΦΥΣΙΚΟΜΑΘΗΜΑΤΙΚΟΣ&nbsp; -&nbsp;&nbsp;</b></span></span><b style="color: #0000cc; font-size: 14px;">ΓΕΩΠΟΝΟΔΑΣΟΛΟΓΙΚΟΣ ΚΥΚΛΟΣ</b></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΣΑΒΒΑΤΟ</strong><strong>&nbsp;</strong><strong>2</strong><strong>/9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΦΥΣΙΚΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/fysiki_de_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>&nbsp;</strong><strong>ΤΡΙΤΗ&nbsp;</strong><strong>5/9</strong><strong>/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΤΡΙΓΩΝΟΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/maths_trigonometria_de_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><strong style="font-size: 14px;">ΑΠΑΝΤΗΣΕΙΣ</strong></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΠΕΜΠΤΗ&nbsp; 7/9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΑΛΓΕΒΡΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/maths_algebra_de_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><span style="font-size: 14px;"><strong>ΑΠΑΝΤΗΣΕΙΣ</strong></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΣΑΒΒΑΤΟ</strong><strong>&nbsp;</strong><strong>9/9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΓΕΩΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/maths_geo_de_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><span style="font-size: 14px;"><strong>ΑΠΑΝΤΗΣΕΙΣ</strong></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΤΡΙΤΗ&nbsp;</strong><strong>1</strong><strong>2</strong><strong>/9/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΕΚΘΕΣΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/ekthesi_de_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΠΕΜΠΤΗ&nbsp;</strong><strong>14/9</strong><strong>/197</strong><strong>2</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΧΗΜΕ</b><b style="font-size: 14px;">Ι</b><b style="font-size: 14px;">Α</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1972/C/chemistry_de_1972_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
</tbody></table>
<a href="http://www.kelafas.gr/72/g72.html">Πηγή</a></div>

</article>
```
NEW:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<p>Τα θέματα των Γενικών Εισιτηρίων Εξετάσεων του Σεπτεμβρίου 1972 σε Άλγεβρα, Τριγωνομετρία, Γεωμετρία, Φυσική, Χημεία και Έκθεση. Κάθε σύνδεσμος ανοίγει απευθείας το αρχείο PDF.</p>
<h2 style="font-size:20px;">Πολυτεχνικός κύκλος</h2>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 1/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Έκθεση</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/ekthesi_c_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 4/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/fysiki_c_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 6/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Άλγεβρα</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/maths_algebra_c_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 8/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τριγωνομετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/maths_trigonometria_c_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 11/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Γεωμετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/maths_geo_c_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 13/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/chemistry_c_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
</tbody></table></div>
<h2 style="font-size:20px;">Φυσικομαθηματικός – Γεωπονοδασολογικός κύκλος</h2>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 2/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/fysiki_de_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τρίτη 5/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τριγωνομετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/maths_trigonometria_de_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Πέμπτη 7/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Άλγεβρα</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/maths_algebra_de_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 9/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Γεωμετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/maths_geo_de_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τρίτη 12/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Έκθεση</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/ekthesi_de_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Πέμπτη 14/9/1972</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1972/C/chemistry_de_1972_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
</tbody></table></div>
<p>Πηγή: <a href="http://www.kelafas.gr/72/g72.html" rel="noopener" target="_blank">Φροντιστήρια Κελάφας</a></p>
</article>
```
Evidence: οι παλιοί σύνδεσμοι themata.html?filename=… ανοίγουν κενή σελίδα· τα ίδια 12 αρχεία στο /images/stories/Panellinies/ δίνουν application/pdf· ημέρες και ημερομηνίες συμφωνούν με το ημερολόγιο

## 46 — Εισιτήριες εξετάσεις 1973: Θέματα και απαντήσεις για Πολυτεχνικό και Φυσικομαθηματικό
OLD:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<div dir="ltr" style="text-align: left;" trbidi="on">
<table border="0" cellpadding="2" cellspacing="2" style="background-color: white; color: #646464; font-family: Arial, Helvetica, sans-serif; font-size: 12px; width: 440px;" w1idth="90%"><tbody>
<tr><td align="center" bgcolor="#DDD091" colspan="4" height="23" style="margin: 0px; padding: 1px; width: 582px;" width="152"><span style="font-size: 14px;"><span style="color: #0000cc;"><b>ΠΟΛΥΤΕΧΝΙΚΟΣ ΚΥΚΛΟΣ</b></span></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΔΕΥΤΕΡΑ&nbsp;</strong><strong>3</strong><strong>/9/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΕΚΘΕΣΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/ekthesi_c_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>&nbsp;&nbsp;</strong><strong>ΤΕΤΑΡΤΗ</strong><strong>&nbsp;&nbsp;</strong><strong>5</strong><strong>/9/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">&nbsp;</b><b style="font-size: 14px;">ΑΛΓΕΒΡΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_algebra_c_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_algebra_c_1973_a.pdf" style="color: #d25028; text-decoration-line: none;"><strong style="font-size: 14px;">ΑΠΑΝΤΗΣΕΙΣ</strong></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>&nbsp;</strong><strong>ΠΑΡΑΣΚΕΥΗ 7</strong><strong>/9/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΓΕΩΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_geo_c_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_geo_c_1973_a.pdf" style="color: #d25028; text-decoration-line: none;"><strong style="font-size: 14px;">ΑΠΑΝΤΗΣΕΙΣ</strong></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΔΕΥΤΕΡΑ&nbsp;</strong><strong>10</strong><strong>/9/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΤΡΙΓΩΝΟΜΕΤΡ</b><b style="font-size: 14px;">ΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_trigonometria_c_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_trigonometria_c_1973_a.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><strong>ΑΠΑΝΤΗΣΕΙΣ</strong></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΤΕΤΑΡΤΗ</strong><strong>&nbsp;&nbsp;</strong><strong>1</strong><strong>2</strong><strong>/9/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΦΥΣΙΚΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/fysiki_c_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΠΑΡΑΣΚΕΥΗ 14</strong><strong>/9/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΧΗΜΕ</b><b style="font-size: 14px;">Ι</b><b style="font-size: 14px;">Α</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/chemistry_c_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΣΑΒΒΑΤΟ&nbsp;&nbsp;</strong><strong>15</strong><strong>/9/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΕΛΕΥΘΕΡΟ ΣΧΕΔΙΟ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>&nbsp;</strong><strong>ΔΕΥΤΕΡΑ&nbsp;</strong><strong>17</strong><strong>/9/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΓΡΑΜΜΙΚΟ ΣΧΕΔΙΟ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></td></tr>
<tr><td colspan="7" height="4" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#DDD091" colspan="4" height="23" style="margin: 0px; padding: 1px; width: 582px;" width="152"><span style="font-size: 14px;"><span style="color: #0000cc;"><b>ΦΥΣΙΚΟΜΑΘΗΜΑΤΙΚΟΣ ΚΥΚΛΟΣ</b></span></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΤΡΙΤΗ&nbsp; 4/9/197</strong><strong>3</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΑΛΓΕΒΡΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_algebra_d_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_algebra_d_1973_a.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><strong>ΑΠΑΝΤΗΣΕΙΣ</strong></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΠΕΜΠΤΗ</strong><strong>&nbsp;</strong><strong>6/9/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΓΕΩΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_geo_d_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_geo_d_1973_a.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><strong>ΑΠΑΝΤΗΣΕΙΣ</strong></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>&nbsp;</strong><strong>ΣΑΒΒΑΤΟ&nbsp;</strong><strong>8/9</strong><strong>/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΤΡΙΓΩΝΟΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 73px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_trigonometria_d_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 111px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/maths_trigonometria_d_1973_a.pdf" style="color: #d25028; text-decoration-line: none;"><strong style="font-size: 14px;">ΑΠΑΝΤΗΣΕΙΣ</strong></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΤΡΙΤΗ&nbsp;</strong><strong>11</strong><strong>/9/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΕΚΘΕΣΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/ekthesi_de_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΠΕΜΠΤΗ</strong><strong>&nbsp;</strong><strong>13/9/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΦΥΣΙΚΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/fysiki_de_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 156px;"><strong>ΣΑΒΒΑΤΟ&nbsp;</strong><strong>15/9</strong><strong>/1973</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 222px;"><b style="font-size: 14px;">ΧΗΜΕ</b><b style="font-size: 14px;">Ι</b><b style="font-size: 14px;">Α</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1973/C/chemistry_d_1973_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td colspan="7" height="4" style="margin: 0px; padding: 1px;"></td></tr>
</tbody></table>
<a href="http://www.kelafas.gr/pan1973/73.html">Πηγή</a></div>

</article>
```
NEW:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<p>Τα θέματα των Γενικών Εισιτηρίων Εξετάσεων του Σεπτεμβρίου 1973, με απαντήσεις στην Άλγεβρα, τη Γεωμετρία και την Τριγωνομετρία. Κάθε σύνδεσμος ανοίγει απευθείας το αρχείο PDF.</p>
<h2 style="font-size:20px;">Πολυτεχνικός κύκλος</h2>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 3/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Έκθεση</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/ekthesi_c_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 5/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Άλγεβρα</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_algebra_c_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_algebra_c_1973_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 7/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Γεωμετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_geo_c_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_geo_c_1973_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 10/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τριγωνομετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_trigonometria_c_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_trigonometria_c_1973_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 12/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/fysiki_c_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 14/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/chemistry_c_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
</tbody></table></div>
<h2 style="font-size:20px;">Φυσικομαθηματικός κύκλος</h2>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τρίτη 4/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Άλγεβρα</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_algebra_d_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_algebra_d_1973_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Πέμπτη 6/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Γεωμετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_geo_d_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_geo_d_1973_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 8/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τριγωνομετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_trigonometria_d_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1973/C/maths_trigonometria_d_1973_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τρίτη 11/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Έκθεση</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/ekthesi_de_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Πέμπτη 13/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/fysiki_de_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 15/9/1973</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1973/C/chemistry_d_1973_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
</tbody></table></div>
<p>Πηγή: <a href="http://www.kelafas.gr/pan1973/73.html" rel="noopener" target="_blank">Φροντιστήρια Κελάφας</a></p>
</article>
```
Evidence: οι παλιοί σύνδεσμοι themata.html?filename=… ανοίγουν κενή σελίδα· τα ίδια 18 αρχεία στο /images/stories/Panellinies/ δίνουν application/pdf· ημέρες και ημερομηνίες συμφωνούν με το ημερολόγιο

## 47 — Εισιτήριες εξετάσεις 1974: Θέματα και απαντήσεις για Πολυτεχνικό και Φυσικομαθηματικό
OLD:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<div dir="ltr" style="text-align: left;" trbidi="on">
<table border="0" cellpadding="2" cellspacing="2" style="background-color: white; color: #646464; font-family: Arial, Helvetica, sans-serif; font-size: 12px; width: 440px;" w1idth="90%"><tbody>
<tr><td align="center" bgcolor="#DDD091" colspan="4" height="23" style="margin: 0px; padding: 1px; width: 582px;" width="152"><span style="font-size: 14px;"><span style="color: #0000cc;"><b>ΠΟΛΥΤΕΧΝΙΚΟΣ ΚΥΚΛΟΣ</b></span></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>ΠΑΡΑΣΚΕΥΗ</strong><strong>&nbsp; 30</strong><strong>/8/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">ΕΚΘΕΣΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/ekthesi_c_1974_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>&nbsp;&nbsp;</strong><strong>ΔΕΥΤΕΡΑ&nbsp;</strong><strong>2</strong><strong>/9/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">&nbsp;</b><b style="font-size: 14px;">ΑΛΓΕΒΡΑ&nbsp;</b><b style="font-size: 14px;">- ΤΡΙΓΩΝΟΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 72px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/maths_algebra_c_1974_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 112px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/maths_algebra_c_1974_a.pdf" style="color: #d25028; text-decoration-line: none;"><strong style="font-size: 14px;">ΑΠΑΝΤΗΣΕΙΣ</strong></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>ΤΕΤΑΡΤΗ</strong><strong>&nbsp;&nbsp;</strong><strong>4</strong><strong>/9/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">ΓΕΩΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 72px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/maths_geo_c_1974_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 112px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/maths_geo_c_1974_a.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><strong>ΑΠΑΝΤΗΣΕΙΣ</strong></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>ΠΑΡΑΣΚΕΥΗ 6</strong><strong>/9/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">ΦΥΣΙΚΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/fysiki_c_1974_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>ΔΕΥΤΕΡΑ 9</strong><strong>/9/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">ΧΗΜΕ</b><b style="font-size: 14px;">Ι</b><b style="font-size: 14px;">Α</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/chemistry_c_1974_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>ΤΕΤΑΡΤΗ</strong><strong>&nbsp;&nbsp;</strong><strong>11</strong><strong>/9/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">ΕΛΕΥΘΕΡΟ ΣΧΕΔΙΟ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>&nbsp;</strong><strong>ΠΕΜΠΤΗ</strong><strong>&nbsp; 1</strong><strong>2</strong><strong>/9/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">ΓΡΑΜΜΙΚΟ ΣΧΕΔΙΟ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/grsxed_1974.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td></tr>
<tr><td colspan="7" height="4" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#DDD091" colspan="4" height="23" style="margin: 0px; padding: 1px; width: 582px;" width="152"><span style="font-size: 14px;"><span style="color: #0000cc;"><b>ΦΥΣΙΚΟΜΑΘΗΜΑΤΙΚΟΣ - ΓΕΩΠΟΝΟΔΑΣΟΛΟΓΙΚΟΣ ΚΥΚΛΟΣ</b></span></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>ΣΑΒΒΑΤΟ</strong><strong>&nbsp;31</strong><strong>/8/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">ΕΚΘΕΣΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/ekthesi_de_1974_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>ΤΡΙΤΗ&nbsp;</strong><strong>3</strong><strong>/9/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">ΑΛΓΕΒΡΑ</b><b style="font-size: 14px;">&nbsp;- ΤΡΙΓΩΝΟΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 72px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/maths_algebra_de_1974_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 112px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/maths_algebra_de_1974_a.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><strong>ΑΠΑΝΤΗΣΕΙΣ</strong></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>&nbsp;</strong><strong>ΠΕΜΠΤΗ</strong><strong>&nbsp;</strong><strong>5/9/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">ΓΕΩΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 72px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/maths_geo_de_1974_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 112px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/maths_geo_de_1974_a.pdf" style="color: #d25028; text-decoration-line: none;"><strong style="font-size: 14px;">ΑΠΑΝΤΗΣΕΙΣ</strong></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>ΣΑΒΒΑΤΟ&nbsp;</strong><strong>7/9</strong><strong>/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">ΦΥΣΙΚΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1974/C/fysiki_de_1974_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 139px;"><strong>ΤΡΙΤΗ&nbsp;</strong><strong>10</strong><strong>/9/1974</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 239px;"><b style="font-size: 14px;">ΧΗΜΕ</b><b style="font-size: 14px;">Ι</b><b style="font-size: 14px;">Α</b></td></tr>
</tbody></table>
<a href="http://www.kelafas.gr/x1974/74.html">Πηγή</a>
</div>

</article>
```
NEW:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<p>Τα θέματα των Γενικών Εισιτηρίων Εξετάσεων του 1974, με απαντήσεις στην Άλγεβρα – Τριγωνομετρία και στη Γεωμετρία. Κάθε σύνδεσμος ανοίγει απευθείας το αρχείο PDF.</p>
<h2 style="font-size:20px;">Πολυτεχνικός κύκλος</h2>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 30/8/1974</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Έκθεση</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1974/C/ekthesi_c_1974_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 2/9/1974</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Άλγεβρα – Τριγωνομετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1974/C/maths_algebra_c_1974_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1974/C/maths_algebra_c_1974_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τετάρτη 4/9/1974</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Γεωμετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1974/C/maths_geo_c_1974_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1974/C/maths_geo_c_1974_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 6/9/1974</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1974/C/fysiki_c_1974_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Δευτέρα 9/9/1974</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1974/C/chemistry_c_1974_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Πέμπτη 12/9/1974</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Γραμμικό σχέδιο</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1974/C/grsxed_1974.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
</tbody></table></div>
<h2 style="font-size:20px;">Φυσικομαθηματικός – Γεωπονοδασολογικός κύκλος</h2>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 31/8/1974</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Έκθεση</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1974/C/ekthesi_de_1974_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τρίτη 3/9/1974</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Άλγεβρα – Τριγωνομετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1974/C/maths_algebra_de_1974_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1974/C/maths_algebra_de_1974_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Πέμπτη 5/9/1974</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Γεωμετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1974/C/maths_geo_de_1974_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1974/C/maths_geo_de_1974_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 7/9/1974</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1974/C/fysiki_de_1974_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
</tbody></table></div>
<p>Πηγή: <a href="http://www.kelafas.gr/x1974/74.html" rel="noopener" target="_blank">Φροντιστήρια Κελάφας</a></p>
</article>
```
Evidence: οι παλιοί σύνδεσμοι themata.html?filename=… ανοίγουν κενή σελίδα· τα ίδια 14 αρχεία στο /images/stories/Panellinies/ δίνουν application/pdf· ημέρες και ημερομηνίες συμφωνούν με το ημερολόγιο

## 48 — Εισιτήριες εξετάσεις 1975: Θέματα και απαντήσεις για Πολυτεχνικό και Φυσικομαθηματικό
OLD:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<div dir="ltr" style="text-align: left;" trbidi="on">
<table border="0" cellpadding="2" cellspacing="2" style="background-color: white; color: #646464; font-family: Arial, Helvetica, sans-serif; font-size: 12px; width: 440px;" w1idth="90%"><tbody>
<tr><td align="center" bgcolor="#DDD091" colspan="4" height="23" style="margin: 0px; padding: 1px; width: 582px;" width="152"><span style="font-size: 14px;"><span style="color: #0000cc;"><b>ΠΟΛΥΤΕΧΝΙΚΟΣ ΚΥΚΛΟΣ</b></span></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>ΠΕΜΠΤΗ 28</strong><strong>/8/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">ΕΚΘΕΣΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/ekthesi_c_1975_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>&nbsp;&nbsp;</strong><strong>ΣΑΒΒΑΤΟ&nbsp;</strong><strong>3</strong><strong>0</strong><strong>/8/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">&nbsp;</b><b style="font-size: 14px;">ΑΛΓΕΒΡΑ&nbsp;</b><b style="font-size: 14px;">- ΤΡΙΓΩΝΟΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 72px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/maths_algebra_c_1975_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 112px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/maths_algebra_c_1975_a.pdf" style="color: #d25028; text-decoration-line: none;"><strong style="font-size: 14px;">ΑΠΑΝΤΗΣΕΙΣ</strong></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>ΤΡΙΤΗ&nbsp;</strong><strong>2/9/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">ΓΕΩΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 72px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/maths_geo_c_1975_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 112px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/maths_geo_c_1975_a.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><strong>ΑΠΑΝΤΗΣΕΙΣ</strong></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>ΠΕΜΠΤΗ&nbsp;</strong><strong>4/9/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">ΦΥΣΙΚΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/fysiki_c_1975_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>ΣΑΒΒΑΤΟ&nbsp;</strong><strong>6/9/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">ΧΗΜΕ</b><b style="font-size: 14px;">Ι</b><b style="font-size: 14px;">Α</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/chemistry_c_1975_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>ΤΕΤΑΡΤΗ&nbsp;</strong><strong>10/9/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">ΕΛΕΥΘΕΡΟ ΣΧΕΔΙΟ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>&nbsp;ΠΑΡΑΣΚΕΥ</strong><strong>Η</strong><strong>&nbsp; 1</strong><strong>2</strong><strong>/9/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">ΓΡΑΜΜΙΚΟ ΣΧΕΔΙΟ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/grsxed_1975.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td></tr>
<tr><td colspan="7" height="4" style="margin: 0px; padding: 1px;"></td></tr>
<tr><td align="center" bgcolor="#DDD091" colspan="4" height="23" style="margin: 0px; padding: 1px; width: 582px;" width="152"><span style="font-size: 14px;"><span style="color: #0000cc;"><b>ΦΥΣΙΚΟΜΑΘΗΜΑΤΙΚΟΣ - ΓΕΩΠΟΝΟΔΑΣΟΛΟΓΙΚΟΣ ΚΥΚΛΟΣ</b></span></span></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>ΠΕΜΠΤΗ 28</strong><strong>/8/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">ΕΚΘΕΣΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/ekthesi_de_1975_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>ΣΑΒΒΑΤΟ&nbsp;</strong><strong>30/8</strong><strong>/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">ΦΥΣΙΚΗ</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/fysiki_de_1975_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>ΤΡΙΤΗ&nbsp;</strong><strong>2</strong><strong>/9/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">ΧΗΜΕ</b><b style="font-size: 14px;">Ι</b><b style="font-size: 14px;">Α</b></td><td align="center" bgcolor="#F0ECDA" colspan="2" rowspan="1" style="margin: 0px; padding: 1px; width: 188px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/chemistry_de_1975_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>ΠΕΜΠΤΗ&nbsp;</strong><strong>4/9/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">ΑΛΓΕΒΡΑ</b><b style="font-size: 14px;">&nbsp;- ΤΡΙΓΩΝΟΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 72px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/maths_algebra_de_1975_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜΑΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 112px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/maths_algebra_de_1975_a.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><strong>ΑΠΑΝΤΗΣΕΙΣ</strong></span></a></td></tr>
<tr><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 143px;"><strong>&nbsp;&nbsp;</strong><strong>ΣΑΒΒΑΤΟ&nbsp;</strong><strong>6/9/1975</strong></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 238px;"><b style="font-size: 14px;">ΓΕΩΜΕΤΡΙΑ</b></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 72px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/maths_geo_de_1975_e.pdf" style="color: #d25028; text-decoration-line: none;"><span style="font-size: 14px;"><b>ΘΕΜAΤΑ</b></span></a></td><td align="center" bgcolor="#F0ECDA" rowspan="1" style="margin: 0px; padding: 1px; width: 112px;"><a href="http://www.kelafas.gr/themata.html?filename=1975/C/maths_geo_de_1975_a.pdf" style="color: #d25028; text-decoration-line: none;"><strong style="font-size: 14px;">ΑΠΑΝΤΗΣΕΙΣ</strong></a></td></tr>
<tr><td colspan="7" height="4" style="margin: 0px; padding: 1px;"></td></tr>
</tbody></table>
<a href="http://www.kelafas.gr/75/geneis75.html">Πηγή</a></div>

</article>
```
NEW:
```
<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<p>Τα θέματα των Γενικών Εισιτηρίων Εξετάσεων του 1975, με απαντήσεις στην Άλγεβρα – Τριγωνομετρία και στη Γεωμετρία. Κάθε σύνδεσμος ανοίγει απευθείας το αρχείο PDF.</p>
<h2 style="font-size:20px;">Πολυτεχνικός κύκλος</h2>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Πέμπτη 28/8/1975</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Έκθεση</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1975/C/ekthesi_c_1975_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 30/8/1975</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Άλγεβρα – Τριγωνομετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1975/C/maths_algebra_c_1975_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1975/C/maths_algebra_c_1975_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τρίτη 2/9/1975</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Γεωμετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1975/C/maths_geo_c_1975_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1975/C/maths_geo_c_1975_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Πέμπτη 4/9/1975</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1975/C/fysiki_c_1975_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 6/9/1975</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1975/C/chemistry_c_1975_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Παρασκευή 12/9/1975</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Γραμμικό σχέδιο</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1975/C/grsxed_1975.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
</tbody></table></div>
<h2 style="font-size:20px;">Φυσικομαθηματικός – Γεωπονοδασολογικός κύκλος</h2>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;font-size:15px;width:100%;"><thead><tr><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Ημερομηνία</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Μάθημα</th><th style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;background:#eceff1;text-align:left;">Αρχεία</th></tr></thead><tbody>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Πέμπτη 28/8/1975</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Έκθεση</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1975/C/ekthesi_de_1975_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 30/8/1975</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Φυσική</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1975/C/fysiki_de_1975_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Τρίτη 2/9/1975</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Χημεία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1975/C/chemistry_de_1975_e.pdf" rel="noopener" target="_blank">Θέματα</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Πέμπτη 4/9/1975</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Άλγεβρα – Τριγωνομετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1975/C/maths_algebra_de_1975_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1975/C/maths_algebra_de_1975_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Σάββατο 6/9/1975</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;">Γεωμετρία</td><td style="border:1px solid #cfd8dc;padding:8px;vertical-align:top;"><a href="https://kelafas.gr/images/stories/Panellinies/1975/C/maths_geo_de_1975_e.pdf" rel="noopener" target="_blank">Θέματα</a> · <a href="https://kelafas.gr/images/stories/Panellinies/1975/C/maths_geo_de_1975_a.pdf" rel="noopener" target="_blank">Απαντήσεις</a></td></tr>
</tbody></table></div>
<p>Πηγή: <a href="http://www.kelafas.gr/75/geneis75.html" rel="noopener" target="_blank">Φροντιστήρια Κελάφας</a></p>
</article>
```
Evidence: οι παλιοί σύνδεσμοι themata.html?filename=… ανοίγουν κενή σελίδα· τα ίδια 15 αρχεία στο /images/stories/Panellinies/ δίνουν application/pdf· ημέρες και ημερομηνίες συμφωνούν με το ημερολόγιο

## 54 — Θέματα Πανελλαδικών 1983–2021 στα Μαθηματικά ανά ενότητα, με λύσεις (PDF)
OLD:
```
<div style="text-align: center;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: center;">Κάντε κλικ στην εικόνα.</div><div style="margin:18px 0;">
<p>Το αρχείο (358 σελίδες) είναι των Στέλιου Μιχαήλογλου και Δημήτρη Πατσιμά. Περιέχει 349 θέματα Πανελλαδικών Εξετάσεων 1983–2021, ταξινομημένα σε ενότητες που αρχίζουν από τις συναρτήσεις και τα όρια. Στο πρώτο μέρος βρίσκονται οι εκφωνήσεις και στο δεύτερο οι λύσεις. Δεν περιλαμβάνονται θέματα με μιγαδικούς, πίνακες, συστήματα, πιθανότητες, στατιστική και κωνικές τομές.</p>
</div>

```
Evidence: PDF 358 σελ.: πρόλογος «Συνολικά τα θέματα είναι 349»· 349 γραμμές «Λύση»· η ενότητα 1 εμφανίζεται ξανά στην αρχή των λύσεων

OLD:
```
<a href="https://www.blogger.com/#">askisopolis</a>
```
NEW:
```
<a href="https://www.askisopolis.gr/">askisopolis.gr</a>
```
Evidence: ο σύνδεσμος έδειχνε στο blogger.com/#· το εξώφυλλο γράφει www.Askisopolis.gr, HTTP 200

## 55 — Σύρμα 8 m σε τετράγωνο και κύκλο (Πανελλαδικές 2018, Γ2): Έξι αποδείξεις
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Το πρόβλημα: σύρμα μήκους 8 m κόβεται σε δύο τμήματα. Με το ένα σχηματίζουμε τετράγωνο και με το άλλο κύκλο. Να αποδείξετε ότι το άθροισμα των εμβαδών των δύο σχημάτων ελαχιστοποιείται, όταν η πλευρά του τετραγώνου ισούται με τη διάμετρο του κύκλου.</p>
<p>Η εργασία (7 σελίδες) δίνει έξι απαντήσεις: με τριώνυμο ως προς την πλευρά ή την ακτίνα, με ταυτότητες, με την ταυτότητα Lagrange και με διανύσματα. Η κεντρική ιδέα: αν \(\alpha\) η πλευρά και \(\rho\) η ακτίνα, τότε \(2\alpha+\pi\rho=4\) και</p>
\[
\alpha^2+\pi\rho^2=\frac{\pi(\alpha-2\rho)^2+16}{\pi+4},
\]
<p>που γίνεται ελάχιστο ακριβώς όταν \(\alpha=2\rho\).</p>
</div>
</article>
```
Evidence: PDF 7 σελ.· (π+4)(α²+πρ²)−(2α+πρ)²=π(α−2ρ)² με πράξεις

## 57 — Θέματα Πανελλαδικών στα Μαθηματικά 2000–2018: ΓΕΛ, ΕΠΑΛ, εσπερινά και ομογενείς
OLD:
```
<a href="https://drive.google.com/open?id=0ByjSMMmlaA0iLUprM1QzVVBZVEU&amp;authuser=0">Μαθηματικά Γ Λυκείου Γενικής Παιδείας</a> (32 θέματα)
```
NEW:
```
Μαθηματικά Γ Λυκείου Γενικής Παιδείας (32 θέματα, ο φάκελος δεν είναι πια δημόσιος)
```
Evidence: ο φάκελος Drive ζητά σύνδεση Google, άρα δεν είναι δημόσιος

OLD:
```
<a href="https://drive.google.com/open?id=0ByjSMMmlaA0iNVR2UlZSajNWUVk&amp;authuser=0">Μαθηματικά προσανατολισμού Γ Λυκείου</a> (30 θέματα)
```
NEW:
```
Μαθηματικά προσανατολισμού Γ Λυκείου (30 θέματα, ο φάκελος δεν είναι πια δημόσιος)
```
Evidence: ο φάκελος Drive ζητά σύνδεση Google, άρα δεν είναι δημόσιος

OLD:
```
Μαθηματικά και Στοιχεία Στατιστικης
```
NEW:
```
Μαθηματικά και Στοιχεία Στατιστικής
```
Evidence: τονισμός

## TITLE 0: 1ο Λύκειο Γιαννιτσών - Πανελλαδικές εξετάσεις 2016: ΟΛΑ ΤΑ ΟΝΟΜΑΤΑ ΤΩΝ ΕΠΙΤΥΧΟΝΤΩΝ
## TITLE 1: Γ΄ Λυκείου Μαθηματικά Γενικής Παιδείας 2012 : Μοριοδότηση ερωτημάτων
## TITLE 2: Εισαγωγικές εξετάσεις 1971: Τρία θέματα Τριγωνομετρίας με τις λύσεις τους
## TITLE 3: Εισαγωγικές εξετάσεις 1949 και 1959: Δύο θέματα Άλγεβρας και Γεωμετρίας με λύση
## TITLE 4: Εκδήλωση - Συζήτηση στην Ελληνογαλλική Σχολή Καλαμαρί (Σάββατο 12 Δεκεμβρίου)
## TITLE 5: Επαναληπτικές Πανελλαδικές 2021: Θέματα και λύσεις στα Μαθηματικά Προσανατολισμού
## TITLE 6: Επαναληπτικές Πανελλαδικές 2016, Θέμα Δ: Συνάρτηση με ln x, κρίσιμο σημείο και εμβαδόν
## TITLE 7: Επαναληπτικές Πανελλαδικές ΕΠΑΛ 2023: Θέματα και απαντήσεις στα Μαθηματικά
## TITLE 8: Το λανθασμένο θέμα με το σημείο καμπής στις Πανελλαδικές του 2003
## TITLE 9: Εφαρμογή ΥΠΟΛΟΓΙΣΜΟΥ ΜΟΡΙΩΝ ΓΕΛ/ΕΠΑΛ 2025
## TITLE 10: Η αντίφαση των Πανελλαδικών Εξετάσεων: Ανακοίνωση της ΠΑ.Π.Ε.Δ.Ε. το 2013
## TITLE 11: Η Μαύρη Βίβλος του Πάλλα: Τα λανθασμένα θέματα στις εισαγωγικές του ΕΜΠ το 1962
## TITLE 12: Ημερίδα για τα Μαθηματικά της Γ΄ Λυκείου και τις Πανελλαδικές Εξετάσεις
## TITLE 13: Τα Μαθηματικά στις Πανελλαδικές: Βίντεο από την ημερίδα στα Γιαννιτσά το 2019
## TITLE 14: ΗΜΕΡΙΔΑ ΜΑΘΗΜΑΤΙΚΩΝ με θέματα: Α και Β Θέμα το κλειδί για την επιτυχία
## TITLE 15: Θέματα παλαιοτέρων εποχών: Άλγεβρα 1955 και 1966 με λύσεις (Ευκλείδης Β΄, τ. 99)
## TITLE 16: Εξετάσεις ομογενών 2015 στα Μαθηματικά Κατεύθυνσης: Θέματα και απαντήσεις
## TITLE 17: Πανελλαδικές 2013, Μαθηματικά Γενικής Παιδείας: Δέκα σχόλια για τα θέματα
## TITLE 18: Πανελλαδικές 2020, Θέμα Γ1–Γ2: Βρείτε το λάθος στη λύση του μαθητή
## TITLE 19: Τι δείχνουν οι Πανελλαδικές για τη διδασκαλία των Μαθηματικών σε Γυμνάσιο και Λύκειο
## TITLE 20: Οι βάσεις εισαγωγής για τις Μαθηματικές σχολές
## TITLE 21: Πανελλήνιες 2023: 20 σε όλα τα μαθήματα και από τους οκτώ βαθμολογητές
## TITLE 22: Πανελλαδικές Εξετάσεις 2011: Θέματα και απαντήσεις ανά μάθημα (PDF)
## TITLE 23: Πανελλήνιες εξετάσεις 2012: Τα ονόματα των επιτυχόντων του Νομού Πέλλας
## TITLE 24: Πανελλαδικές ΕΠΑΛ 2017: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
## TITLE 25: Πανελλαδικές ΕΠΑΛ 2020: Θέματα και λύσεις στα Μαθηματικά (Άλγεβρα)
## TITLE 26: Πανελλαδικές 2023: Στο Κέμπριτζ ο πρώτος των πρώτων
## TITLE 27: Πανελλαδικές Εξετάσεις 2012: Θέματα και απαντήσεις σε όλα τα μαθήματα (PDF)
## TITLE 28: Μαθηματικά ΕΠΑΛ και Εσπερινών Λυκείων 2012: Θέματα και απαντήσεις (PDF)
## TITLE 29: Πανελλαδικές εξετάσεις 2013 - Οι επιτυχόντες του Ν. Πέλλας
## TITLE 30: Πανελλαδικές Εξετάσεις 2013: Θέματα και απαντήσεις ανά ημέρα και μάθημα (PDF)
## TITLE 31: Πανελλαδικές εξετάσεις 2013 - Όλα τα θέματα και οι απαντήσεις τους από την Ο.Ε.Φ.Ε.
## TITLE 32: Στατιστικά βαθμολογιών Πανελλαδικών 2015 ανά μάθημα και κατεύθυνση
## TITLE 33: Μαθηματικά Γενικής Παιδείας, Πανελλαδικές 2015: Θέματα και λύσεις (PDF)
## TITLE 34: Πανελλαδικές Εξετάσεις 2016: Θέματα και απαντήσεις, νέο και παλαιό σύστημα (PDF)
## TITLE 35: Εξετάσεις ομογενών 2017 στα Μαθηματικά Προσανατολισμού: Θέματα και απαντήσεις
## TITLE 36: Πανελλαδικές ΕΠΑΛ 2022: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
## TITLE 37: Πανελλαδικές ΕΠΑΛ 2024: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
## TITLE 38: Πανελλαδικές Εξετάσεις 2024: Αυτές είναι οι ελάχιστες βάσεις εισαγωγής
## TITLE 39: Πανελλαδικές ΕΠΑΛ 2025: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
## TITLE 40: Μαθηματικά ΕΠΑΛ 2024: Το Θέμα Γ με τα ασύμβατα δεδομένα είχε τεθεί και το 2006
## TITLE 41: Πανελλαδικές Μαθηματικών 2016–2019: Επιλογή θεμάτων, βαθμολόγηση και επιδόσεις
## TITLE 42: Το εξεταστικό σύστημα του 1971 και τα Ετήσια Δελτία Θεμάτων του Πάλλα
## TITLE 43: Πανελλαδικές ΕΠΑΛ 2019: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
## TITLE 44: Πανελλαδικές ΕΠΑΛ 2023: Θέματα και απαντήσεις στα Μαθηματικά (Άλγεβρα)
## TITLE 45: Εισιτήριες εξετάσεις 1972: Θέματα Πολυτεχνικού και Φυσικομαθηματικού κύκλου
## TITLE 46: Εισιτήριες εξετάσεις 1973: Θέματα και απαντήσεις για Πολυτεχνικό και Φυσικομαθηματικό
## TITLE 47: Εισιτήριες εξετάσεις 1974: Θέματα και απαντήσεις για Πολυτεχνικό και Φυσικομαθηματικό
## TITLE 48: Εισιτήριες εξετάσεις 1975: Θέματα και απαντήσεις για Πολυτεχνικό και Φυσικομαθηματικό
## TITLE 49: Πρακτικός και ερμηνευτικός οδηγός για τις Πανελλαδικές εξετάσεις του 2016
## TITLE 50: Πρόσκληση σε διαδικτυακή ενημέρωση για τις Πανελλαδικές Εξετάσεις 2024
## TITLE 51: Στατιστικά των βαθμολογιών για τις πανελλαδικές εξετάσεις 2014
## TITLE 52: Στις 21 Ιουνίου οι βαθμολογίες των Πανελλαδικών Εξετάσεων 2013
## TITLE 53: Άγχος στις Πανελλήνιες Εξετάσεις: Πέντε συμβουλές για τους υποψηφίους
## TITLE 54: Θέματα Πανελλαδικών 1983–2021 στα Μαθηματικά ανά ενότητα, με λύσεις (PDF)
## TITLE 55: Σύρμα 8 m σε τετράγωνο και κύκλο (Πανελλαδικές 2018, Γ2): Έξι αποδείξεις
## TITLE 56: Υπολογισμός Μορίων Υποψηφίων Ομάδων προσανατολισμού - ΝΕΟ ΣΥΣΤΗΜΑ
## TITLE 57: Θέματα Πανελλαδικών στα Μαθηματικά 2000–2018: ΓΕΛ, ΕΠΑΛ, εσπερινά και ομογενείς
## TITLE 58: Ρουμανικό Bacalaureat στα Μαθηματικά: Κατευθύνσεις, τύποι εξέτασης και βαθμολόγηση
## TITLE 59: Εξετάσεις YKS της Τουρκίας: Η δωρεάν πλατφόρμα προετοιμασίας YKS Hazırlık

## DESC
- 0: Ανακοίνωση του 2016 για τους επιτυχόντες ενός λυκείου στις Πανελλαδικές Εξετάσεις.
- 1: Η κατανομή μονάδων στα Μαθηματικά Γενικής Παιδείας των Πανελλαδικών Εξετάσεων 2012.
- 2: Τρία θέματα Τριγωνομετρίας του 1971 με λύσεις: απαλείφουσα, ανισότητα σε κάθε τρίγωνο και απαλοιφή γωνιών από σύστημα τριών εξισώσεων.
- 3: Κατασκευή ορθογωνίου τριγώνου με εγγεγραμμένο τετράγωνο (1959) και μια ανισότητα με ακέραιες τριάδες (1949), με σύντομες λύσεις.
- 4: Ανακοίνωση εκδήλωσης του 2015 για τις Πανελλαδικές Εξετάσεις Μαθηματικών.
- 5: Τα θέματα της 8ης Σεπτεμβρίου 2021 στα Μαθηματικά Προσανατολισμού σε PDF και οι αναλυτικές λύσεις της ομάδας lisari team.
- 6: Συνέχεια, κρίσιμο σημείο, ρίζα, εμβαδόν και ανισότητα με παράγουσα για συνάρτηση τριών κλάδων, με αναλυτική λύση.
- 7: Τα θέματα Άλγεβρας της 25ης Σεπτεμβρίου 2023 για τα ΕΠΑΛ, με τελικές απαντήσεις και σύνδεσμο για αναλυτικές λύσεις.
- 8: Άρθρο της Καθημερινής για το θέμα 4γ των Μαθηματικών Κατεύθυνσης του 2003, με την εκφώνηση και ένα αντιπαράδειγμα.
- 9: Εφαρμογή του Υπουργείου Παιδείας για τον υπολογισμό μορίων ΓΕΛ και ΕΠΑΛ του 2025.
- 10: Η Πανελλήνια Παιδαγωγική Εταιρεία Δευτεροβάθμιας Εκπαίδευσης για τη δυσκολία των θεμάτων του 2013 και τέσσερις προτάσεις για τον θεσμό.
- 11: Πώς ο Αριστείδης Πάλλας κατήγγειλε έξι λανθασμένα θέματα στις εισαγωγικές του Πολυτεχνείου το 1962, με ολόκληρο το βιβλίο σε PDF.
- 12: Ανακοίνωση ημερίδας του 2013 στη Βέροια για τα Μαθηματικά της Γ΄ Λυκείου.
- 13: Βίντεο της ημερίδας της 14ης Απριλίου 2019 για τα Μαθηματικά στις Πανελλαδικές, με τρεις εισηγητές μαθηματικούς.
- 14: Ανακοίνωση ημερίδας Μαθηματικών του Μαΐου 2025 στη Λάρισα για τις Πανελλαδικές Εξετάσεις.
- 15: Μια ανίσωση του 1966 με τρεις τρόπους λύσης και ένα τριώνυμο του 1955 με σωστή και λανθασμένη λύση, από τον Ευκλείδη Β΄.
- 16: Τα θέματα της 8ης Σεπτεμβρίου 2015 για τους ομογενείς: μιγαδικοί, λογαριθμική συνάρτηση, εμβαδόν και πλήθος ριζών, με απαντήσεις.
- 17: Ο Θανάσης Νικολόπουλος σχολιάζει τη διατύπωση, τη δυσκολία και τις ενδεικτικές λύσεις των θεμάτων της 20ής Μαΐου 2013.
- 18: Διαδραστική άσκηση: αξιολογήστε βήμα προς βήμα τη λύση ενός μαθητή στη συνέχεια και στην εφαπτομένη συνάρτησης δύο κλάδων.
- 19: Εισήγηση των Γιάννη Θωμαΐδη και Δημήτρη Μπαρούτη στο 4ο Μαθηματικό Βιωματικό Εργαστήρι της Σχολής Καλαμαρί, σε PDF.
- 20: Οι βάσεις εισαγωγής του 2013 στα Μαθηματικά τμήματα των ελληνικών πανεπιστημίων.
- 21: Συνέντευξη του 2023 με υποψήφιο που συγκέντρωσε 20.000 μόρια στις Πανελλαδικές Εξετάσεις.
- 22: Πίνακας με τα θέματα και τις απαντήσεις των Πανελλαδικών Εξετάσεων του Μαΐου 2011 για τα ημερήσια Γενικά Λύκεια.
- 23: Κατάλογος επιτυχόντων του Νομού Πέλλας στις Πανελλήνιες Εξετάσεις του 2012.
- 24: Τα θέματα Άλγεβρας της 8ης Ιουνίου 2017 για τα ΕΠΑΛ, με τελικές απαντήσεις και σύνδεσμο για αναλυτικές λύσεις.
- 25: Τα θέματα Άλγεβρας της 18ης Ιουνίου 2020 για τα ΕΠΑΛ σε PDF, με σύνδεσμο για τις λύσεις τους.
- 26: Συνέντευξη του 2023 με υποψήφιο που έγινε δεκτός στο Πανεπιστήμιο του Κέμπριτζ.
- 27: Πίνακας ανά ημέρα με τα θέματα και τις απαντήσεις των Πανελλαδικών Εξετάσεων 2012 για τα ημερήσια Γενικά Λύκεια.
- 28: Τα θέματα Μαθηματικών του 2012 για ΕΠΑΛ και Εσπερινά Λύκεια σε PDF, μαζί με τα θέματα ΕΠΑΛ του 2011.
- 29: Κατάλογος επιτυχόντων του Νομού Πέλλας στις Πανελλαδικές Εξετάσεις του 2013.
- 30: Πίνακας με τα θέματα και τις απαντήσεις των Πανελλαδικών Εξετάσεων του Μαΐου 2013 για δεκαεπτά μαθήματα.
- 31: Πίνακας με τα θέματα των Πανελλαδικών Εξετάσεων 2013 και τις απαντήσεις της Ο.Ε.Φ.Ε.
- 32: Ποσοστά γραπτών ανά κλίμακα βαθμολογίας στις Πανελλαδικές του 2015 και συγκριτικά στοιχεία έξι ετών σε αρχείο Excel.
- 33: Τα θέματα της 20ής Μαΐου 2015 και οι λύσεις τους σε PDF, για ημερήσια και εσπερινά Γενικά Λύκεια.
- 34: Πίνακας ανά ημέρα με τα θέματα και τις απαντήσεις των Πανελλαδικών Εξετάσεων 2016 για τα ημερήσια Γενικά Λύκεια.
- 35: Τα θέματα της 5ης Σεπτεμβρίου 2017 για τους ομογενείς: εκθετική συνάρτηση, εγγεγραμμένο τετράγωνο και μελέτη της f από την f′.
- 36: Τα θέματα Άλγεβρας της 4ης Ιουνίου 2022 για τα ΕΠΑΛ, με τελικές απαντήσεις και σύνδεσμο για αναλυτικές λύσεις.
- 37: Τα θέματα Άλγεβρας της 1ης Ιουνίου 2024 για τα ΕΠΑΛ σε PDF, οι απαντήσεις τους και μια παρατήρηση για το Θέμα Γ.
- 38: Οι συντελεστές της ελάχιστης βάσης εισαγωγής για τις Πανελλαδικές Εξετάσεις του 2024.
- 39: Τα θέματα Άλγεβρας της 3ης Ιουνίου 2025 για τα ΕΠΑΛ σε PDF, με συνδέσμους για τις απαντήσεις και μια διόρθωση.
- 40: Σύγκριση των δύο εκφωνήσεων Στατιστικής του 2006 και του 2024 και εξήγηση γιατί τα δεδομένα τους αντιφάσκουν.
- 41: Μελέτη του Γιάννη Θωμαΐδη για τα θέματα, τη βαθμολόγηση και τα ποσοστά επιτυχίας στα Μαθηματικά, με πίνακα 2016–2019.
- 42: Σχόλιο του Ν. Σ. Μαυρογιάννη για τις εισαγωγικές εξετάσεις του 1971 και σύνδεσμος για τα Ετήσια Δελτία του Αριστείδη Πάλλα.
- 43: Τα θέματα Άλγεβρας της 8ης Ιουνίου 2019 για τα ΕΠΑΛ, με τελικές απαντήσεις και σύνδεσμο για αναλυτικές λύσεις.
- 44: Τα θέματα Άλγεβρας της 3ης Ιουνίου 2023 για τα ΕΠΑΛ και οι λύσεις τους, σε αρχεία PDF.
- 45: Τα θέματα του Σεπτεμβρίου 1972 σε Άλγεβρα, Γεωμετρία, Τριγωνομετρία, Φυσική, Χημεία και Έκθεση, σε αρχεία PDF.
- 46: Τα θέματα του Σεπτεμβρίου 1973 σε PDF, με απαντήσεις στην Άλγεβρα, τη Γεωμετρία και την Τριγωνομετρία.
- 47: Τα θέματα του 1974 σε PDF, με απαντήσεις στην Άλγεβρα – Τριγωνομετρία και στη Γεωμετρία των δύο κύκλων.
- 48: Τα θέματα του 1975 σε PDF, με απαντήσεις στην Άλγεβρα – Τριγωνομετρία και στη Γεωμετρία των δύο κύκλων.
- 49: Οδηγός του 2016 για τις ομάδες προσανατολισμού, τα επιστημονικά πεδία και τα μόρια.
- 50: Πρόσκληση σε διαδικτυακή ενημέρωση του Δεκεμβρίου 2023 για τις Πανελλαδικές Εξετάσεις.
- 51: Ανακοίνωση για τα στατιστικά στοιχεία των βαθμολογιών στις Πανελλαδικές Εξετάσεις του 2014.
- 52: Ανακοίνωση του 2013 για τις βαθμολογίες των Πανελλαδικών και το μηχανογραφικό δελτίο.
- 53: Πώς ένας υποψήφιος μπορεί να διαχειριστεί το άγχος: σκέψεις, ξεκούραση, άσκηση, συζήτηση και ρεαλιστικές προσδοκίες.
- 54: Συλλογή 358 σελίδων με 349 θέματα Πανελλαδικών Εξετάσεων στα Μαθηματικά, ταξινομημένα ανά ενότητα και λυμένα.
- 55: Ο Δημήτριος Σπαθάρας αποδεικνύει με έξι τρόπους πότε ελαχιστοποιείται το άθροισμα των εμβαδών, και με στοιχειώδη μαθηματικά.
- 56: Σελίδες υπολογισμού μορίων για τις ομάδες προσανατολισμού του 2016, στο νέο σύστημα.
- 57: Φάκελοι με θέματα Πανελλαδικών στα Μαθηματικά ανά τύπο λυκείου και λυμένα τα θέματα του 2017 και του 2018.
- 58: Οι τέσσερις κατευθύνσεις των ρουμανικών απολυτηρίων εξετάσεων, οι τύποι δοκιμίων και τι περιέχουν το Subiect και το Barem.
- 59: Τι προσφέρει η πλατφόρμα YKS Hazırlık για τις τουρκικές εισαγωγικές εξετάσεις: δοκιμαστικά, περιλήψεις, βίντεο και ερωτήσεις.

## DEADLINK 0 — πέρασε (κατάλογος μαθητών)
## DEADLINK 1 — νεκρό: το μοναδικό αρχείο (Dropbox) απαντά «Dropbox – Error», δεν υπάρχει τίποτε άλλο στην ανάρτηση
## DEADLINK 4 — πέρασε: εκδήλωση της 12/12/2015
## DEADLINK 9 — πέρασε: υπολογισμός μορίων 2025
## DEADLINK 12 — πέρασε: ημερίδα της 20/10/2013
## DEADLINK 14 — πέρασε: ημερίδα της 3/5/2025
## DEADLINK 20 — πέρασε: βάσεις 2013
## DEADLINK 21 — πέρασε: είδηση της ημέρας (συνέντευξη υποψηφίου 2023)
## DEADLINK 23 — πέρασε (κατάλογος μαθητών)
## DEADLINK 26 — πέρασε: είδηση της ημέρας (συνέντευξη υποψηφίου 2023)
## DEADLINK 29 — πέρασε (κατάλογος μαθητών)
## DEADLINK 31 — νεκρό: όλοι οι σύνδεσμοι oefe.gr (40 αρχεία) οδηγούν στη σελίδα 404· τα ίδια θέματα με απαντήσεις υπάρχουν στην ανάρτηση 30 (4310086058014032915)
## DEADLINK 38 — πέρασε: συντελεστές ΕΒΕ για το 2024
## DEADLINK 49 — πέρασε: οδηγός εξετάσεων 2016
## DEADLINK 50 — πέρασε: διαδικτυακή ενημέρωση της 6/12/2023
## DEADLINK 51 — νεκρό: το μοναδικό αρχείο στατιστικών του 2014 (esos.gr) δίνει 404
## DEADLINK 52 — πέρασε: ανακοίνωση βαθμολογιών 2013, νεκροί σύνδεσμοι
## DEADLINK 56 — πέρασε: υπολογισμός μορίων 2016
## DUP 57 — σβήνεται 3464163820630507143 («Όλα τα θέματα πανελλαδικών εξετάσεων στα Μαθηματικά μέχρι το 2014»), μένει 7796135775915377250: οι ίδιοι επτά φάκελοι Drive, η 57 έχει επιπλέον τα λυμένα θέματα 2017 και 2018. Η πρώτη δεν ανήκει στην παρτίδα pe1, αν και έχει την ίδια ετικέτα.

## NOTES
- 32: κρατήθηκε χωρίς edit. Οι εκτιμήσεις βάσεων 2015 έχουν περάσει, αλλά το PDF και το αρχείο Excel με τα στατιστικά ανοίγουν (HTTP 200, παρά την ένδειξη 5xx στο digest).
- 10, 42, 53: κείμενα γνώμης ή συμβουλών χωρίς μαθηματικό έλεγχο· κρατήθηκαν ως σχόλια διαρκούς αξίας. Αν θέλετε αυστηρότερη διαλογή, πρώτα η 53.
- 8: ο σύνδεσμος της Καθημερινής απαντά 403. Το έτος 2003 βγαίνει από τα ίδια τα θέματα (Πέμπτη 29 Μαΐου 2003).
- 11: δεν επαληθεύτηκαν από ανεξάρτητη πηγή η χρονολογία 1927, η δικαστική διαμάχη και τα πρόσωπα. Το mathematica.gr ζητά έλεγχο ρομπότ, οπότε οι τέσσερις σύνδεσμοι δεν ανοίχτηκαν. Το PDF (346 σελ.) ανοίγει.
- 13: επιβεβαιώθηκαν μόνο ο τίτλος και η ημερομηνία του βίντεο (YouTube oEmbed), όχι το περιεχόμενό του.
- 17: η φράση ότι η επιτροπή έδινε 5/6 είναι μαρτυρία του συντάκτη· ελέγχθηκε μόνο ότι το σωστό είναι 1/3.
- 18: δοκιμή σε Chromium 390 px: λάθος βήμα το 3, ξεκλειδώνει το Γ2, εμφανίζεται η τελική κάρτα, κανένα σφάλμα JavaScript. Κανένα edit.
- 19: το PDF του kalamari.gr απαντά 403 (όχι νεκρό)· δεν διαβάστηκε.
- 22: το αρχείο fysgen_2011_a του kelafas.gr έχει επικεφαλίδα 17 Μαΐου 2010, γι’ αυτό δεν μπήκε ως απαντήσεις Φυσικής 2011.
- 22, 34: έφυγαν τα μαθήματα χωρίς ενεργό αρχείο (και οι γραμμές των Εσπερινών του 2011).
- 27, 28, 45–48: οι παλιοί σύνδεσμοι φαίνονταν ζωντανοί (200), αλλά άνοιγαν κενή σελίδα. Το ίδιο μπορεί να συμβαίνει σε άλλες αναρτήσεις με «kelafas.gr/themata.html?filename=»: η νέα μορφή είναι https://kelafas.gr/images/stories/Panellinies/ και μετά η τιμή του filename.
- 58: οι ρουμανικές πηγές (subiecte.edu.ro) απάντησαν 503, οπότε οι πληροφορίες δεν επαληθεύτηκαν. Κανένα edit.
- 59: το ogmmateryal.eba.gov.tr δεν απάντησε· δεν επαληθεύτηκε το περιεχόμενο της πλατφόρμας.
