# te1 group C: posts 73–93 (animated patterns, Mathematica)

## 73 — Ομόκεντροι κύκλοι που μεγαλώνουν γύρω από 11 κέντρα, με κώδικα Mathematica
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο.<br />
```
NEW:
```
<p>Έντεκα κέντρα βρίσκονται στον ίδιο κατακόρυφο άξονα, στα σημεία \((0,i)\) με \(i=-5,\ldots,5\). Από καθένα ξεκινούν ομόκεντροι κύκλοι που μεγαλώνουν, και οι τομές τους σχηματίζουν ένα πλέγμα από τόξα.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. Code read: centres (0,i), i=-5..5; radius t+(16-n)(1+Sign[16-n])/2 = t+16..t+1 for n=0..15 and t for n>=16. GIF: 10 frames of 100 ms, frame 5 (t=0.5) shows neighbouring small circles tangent; GIF is white on black, code default is black on white.

OLD:
```
src="http://25.media.tumblr.com/tumblr_lv8vd6fzsJ1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 1"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_lv8vd6fzsJ1qfjvexo1_500.gif" alt="Άσπροι ομόκεντροι κύκλοι σε μαύρο φόντο με 11 κέντρα στον ίδιο κατακόρυφο άξονα"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
<div>Animate[<br />
Graphics[<br />
Table[<br />
Circle[{0, i}, t + (16 - n) (1 + Sign[16 - n])/2],<br />
{n, 0, 100, 1}, {i, -5, 5,1}],<br />
PlotRange -&gt; 6],<br />
{t, 0, 1, .01}]
```
NEW:
```
<div><p>Γύρω από κάθε κέντρο οι ακτίνες είναι \(t,\,t+1,\,t+2,\ldots,t+16\), με το \(t\) να πηγαίνει από το 0 στο 1. Όταν το \(t\) φτάσει στο 1, ο κύκλος ακτίνας \(t\) έχει πάρει τη θέση του επόμενου, ο επόμενος του μεθεπόμενου κ.ο.κ. Το σχήμα είναι ξανά ίδιο με το αρχικό, γι’ αυτό η κίνηση μοιάζει ατέλειωτη. Στη μέση της διαδρομής, για \(t=\tfrac12\), οι μικρότεροι κύκλοι γειτονικών κέντρων εφάπτονται, αφού τα κέντρα απέχουν 1.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a> (σχεδιάζει μαύρες γραμμές σε λευκό φόντο· στην εικόνα τα χρώματα είναι αντεστραμμένα):</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">Animate[
Graphics[
Table[
Circle[{0, i}, t + (16 - n) (1 + Sign[16 - n])/2],
{n, 0, 100, 1}, {i, -5, 5,1}],
PlotRange -&gt; 6],
{t, 0, 1, .01}]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 74 — Αστεροειδές πολύγωνο με 401 κορυφές: Πώς σχηματίζεται το μοτίβο μουαρέ
OLD:
```
<span style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: left;">Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο.</span><br />
```
NEW:
```
<p>Το σχήμα είναι μία μόνο τεθλασμένη γραμμή με 401 χορδές ενός κύκλου. Κάθε χορδή είναι σχεδόν διάμετρος, και όλες μαζί σχηματίζουν τα σκούρα και ανοιχτά «νερά» που λέγονται <strong>μοτίβο μουαρέ</strong>.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. te1C_calc.py: 360/2.005 = 179.55112219451374; 1/2.005 = 200/401; cos(pi/2.005) = 0.003917187804571769. GIF: 3 frames.

OLD:
```
src="http://i1204.photobucket.com/albums/bb406/sumitsijher/tumblr_lu40fzlxfR1qfjvex.gif" alt="▪ Όμορφα μοτίβα - 4"/>
```
NEW:
```
src="https://i1204.photobucket.com/albums/bb406/sumitsijher/tumblr_lu40fzlxfR1qfjvex.gif" alt="Εκατοντάδες χορδές κύκλου που περνούν σχεδόν από το κέντρο και σχηματίζουν μοτίβο μουαρέ"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
r = 1<br />
2.005 ≤ a ≤ 2.00502<br />
401 ≥ s ≥ 399<br />
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
Manipulate[Graphics[Line[ Table[{-r^n*Sin[n*2*Pi/a], r^n*Cos[n*2*Pi/a]}, {n, 0, s}]],<br />
PlotRange -&gt; 1.3],<br />
{r, .1, 1}, {a, 0.001, 6*Pi, .00001}, {s, 1, 800, 1}]
```
NEW:
```
<p>Από κορυφή σε κορυφή η γωνία αλλάζει κατά \(\dfrac{360^\circ}{a}\). Για \(a=2{,}005\) αυτό δίνει περίπου \(179{,}551^\circ\), δηλαδή \(\tfrac{200}{401}\) του κύκλου. Ύστερα από 401 βήματα η γραμμή κλείνει και έχει σχηματιστεί το αστεροειδές πολύγωνο \(\{401/200\}\). Κάθε χορδή περνά από το κέντρο σε απόσταση μόλις \(0{,}0039\) της ακτίνας. Η κινούμενη εικόνα έχει τρία καρέ, με πολύ μικρές αλλαγές στο \(a\) και στο πλήθος \(s\) των χορδών.</p>
<p>Τιμές της εικόνας: \(r=1\), \(2{,}005\le a\le 2{,}00502\), \(399\le s\le 401\).</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a>:</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">Manipulate[Graphics[Line[ Table[{-r^n*Sin[n*2*Pi/a], r^n*Cos[n*2*Pi/a]}, {n, 0, s}]],
PlotRange -&gt; 1.3],
{r, .1, 1}, {a, 0.001, 6*Pi, .00001}, {s, 1, 800, 1}]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 75 — Πεντάγωνα που στρίβουν σε σπείρες: Μια τεθλασμένη γραμμή με κώδικα Mathematica
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο.<br />
```
NEW:
```
<p>Μία συνεχής τεθλασμένη γραμμή γυρίζει γύρω από το κέντρο και σε κάθε βήμα το πλησιάζει λίγο. Καθώς αλλάζει η γωνία στροφής, το σχήμα περνά από πυκνές σπείρες σε στριμμένα πεντάγωνα και πάλι σε σπείρες.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. te1C_c3.py: best fit of the redrawn polyline to the frames: frame 0 a=5.265, frame 4 a=5.155, frame 9 a=4.995, frame 14 a=4.845, frame 18 a=4.72, all with r=.99, s=100. 19 frames.

OLD:
```
src="http://25.media.tumblr.com/tumblr_lubhdcI98O1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 2"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_lubhdcI98O1qfjvexo1_500.gif" alt="Τεθλασμένη γραμμή που σχηματίζει στριμμένα πεντάγωνα και σπείρες"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:</div><div>Manipulate[Graphics[Line[<br />
Table[{-r^n*Sin[n*2*Pi/a], r^n*Cos[n*2*Pi/a]}, {n, 0, s}]],<br />
PlotRange -&gt; 1.3],<br />
{r, .1, 1}, {a, 0.001, 4*Pi, .0001}, {s, 1,500, 1}]
```
NEW:
```
<p>Η \(n\)-οστή κορυφή απέχει \(r^n\) από το κέντρο και έχει στραφεί κατά \(n\cdot\dfrac{360^\circ}{a}\). Αν \(a=5\), το βήμα είναι ακριβώς \(72^\circ\), κάθε πέντε κορυφές η γραμμή ξαναγυρνά στην ίδια κατεύθυνση και βλέπουμε πεντάγωνα το ένα μέσα στο άλλο. Αν το \(a\) είναι λίγο μεγαλύτερο ή λίγο μικρότερο από 5, οι κορυφές ξεφεύγουν λίγο σε κάθε γύρο και γράφουν πέντε σπείρες, προς τη μία ή προς την άλλη φορά.</p>
<p>Σχεδιάσαμε ξανά τα καρέ από τον κώδικα: ταιριάζουν με \(r=0{,}99\), 100 τμήματα και \(a\) που κατεβαίνει περίπου από 5,27 σε 4,72.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a>:</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">Manipulate[Graphics[Line[
Table[{-r^n*Sin[n*2*Pi/a], r^n*Cos[n*2*Pi/a]}, {n, 0, s}]],
PlotRange -&gt; 1.3],
{r, .1, 1}, {a, 0.001, 4*Pi, .0001}, {s, 1,500, 1}]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 76 — Μοτίβο μουαρέ από πέντε οικογένειες ομόκεντρων κύκλων που απομακρύνονται
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο.<br />
```
NEW:
```
<p>Πέντε ίδιες οικογένειες από 20 ομόκεντρους κύκλους ξεκινούν η μία πάνω στην άλλη. Οι τέσσερις απομακρύνονται προς τα πάνω, κάτω, δεξιά και αριστερά και μετά επιστρέφουν. Όπου επικαλύπτονται, εμφανίζονται ζώνες που δεν ανήκουν σε καμία οικογένεια: είναι το <strong>μοτίβο μουαρέ</strong>.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. Code: Table[Circle[..,r],{r,0,1,.05}] = 20 circles + the point r=0, five families; centres at distance 2t. GIF: 40 frames; in every frame the drawing spans the same pixels 15..398 (te1C_c2.py), i.e. automatic PlotRange; measured frame 17 centre distance 111 px / radius 66 px = 1.68 = 2(.85) approx.

OLD:
```
src="http://i1204.photobucket.com/albums/bb406/sumitsijher/5circlemoire.gif" alt="▪ Όμορφα μοτίβα - 3"/>
```
NEW:
```
src="https://i1204.photobucket.com/albums/bb406/sumitsijher/5circlemoire.gif" alt="Πέντε οικογένειες ομόκεντρων κύκλων σε σχήμα σταυρού με μοτίβα μουαρέ στις επικαλύψεις"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
Code for <a href="http://www.wolfram.com/mathematica/">Mathematica</a>:<br />
<div>Manipulate[<br />
Graphics[<br />
{Thickness[.005],<br />
{Table[Circle[{0, 0}, r], {r, 0, 1, .05}],<br />
Table[Circle[{2 t, 0}, r], {r, 0, 1, .05}], <br />
Table[Circle[{-2 t, 0}, r], {r, 0, 1, .05}], <br />
Table[Circle[{0, 2 t}, r], {r, 0, 1, .05}], <br />
Table[Circle[{0, -2 t}, r], {r, 0, 1, .05}]}}], <br />
{t, 0, 1, .05}]
```
NEW:
```
<div><p>Οι ακτίνες είναι \(0{,}05,\ 0{,}10,\ldots,1\) και τα κέντρα των τεσσάρων εξωτερικών οικογενειών βρίσκονται στα σημεία \((\pm 2t,0)\) και \((0,\pm 2t)\). Στη μέγιστη απομάκρυνση, για \(t=1\), τα κέντρα απέχουν 2 από το μεσαίο, όσο δύο ακτίνες, άρα οι μεγάλοι κύκλοι μόλις που εφάπτονται. Οι κύκλοι φαίνονται να μικραίνουν, αλλά οι ακτίνες τους δεν αλλάζουν: το πρόγραμμα σμικρύνει την εικόνα ώστε να χωρά ολόκληρο το σχήμα.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a>:</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">Manipulate[
Graphics[
{Thickness[.005],
{Table[Circle[{0, 0}, r], {r, 0, 1, .05}],
Table[Circle[{2 t, 0}, r], {r, 0, 1, .05}],
Table[Circle[{-2 t, 0}, r], {r, 0, 1, .05}],
Table[Circle[{0, 2 t}, r], {r, 0, 1, .05}],
Table[Circle[{0, -2 t}, r], {r, 0, 1, .05}]}}],
{t, 0, 1, .05}]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 77 — Ασπρόμαυρη σπείρα που στριφογυρίζει: Κινούμενη εικόνα με γεωμετρικό μοτίβο
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο. <br />
```
NEW:
```
<p>Ασπρόμαυρες λωρίδες τυλίγονται σε σπείρες γύρω από ένα σημείο κοντά στη μέση. Ανάμεσά τους σχηματίζονται στενές σπειροειδείς ζώνες με μικρά άσπρα και μαύρα κομμάτια, σαν σκακιέρα.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. All 35 frames viewed (30 ms each, total 1050 ms). Dark zone: frame 0 bottom left, 10 left, 19 top, 29 right, 34 bottom again. Creator: file name tumblr_m3osooJFkz1qkwf5qo1 searched, no hit; the qkwf5q suffix differs from the qfjvex files of Into the Continuum.

OLD:
```
src="http://25.media.tumblr.com/tumblr_m3osooJFkz1qkwf5qo1_500.gif" alt="▪ Όμορφα μοτίβα - 7"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_m3osooJFkz1qkwf5qo1_500.gif" alt="Ασπρόμαυρες λωρίδες σε σπειροειδή διάταξη που στενεύουν προς το κέντρο"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
</div></div>
</article>
```
NEW:
```
</div>
<p>Όσο πλησιάζουμε στο κέντρο, οι λωρίδες στενεύουν και πυκνώνουν, αλλά το σχέδιο μένει του ίδιου τύπου. Έτσι το μάτι δεν βρίσκει σταθερό μέγεθος για σύγκριση και η σπείρα μοιάζει να βυθίζεται. Μια σκούρα σκιά διατρέχει τις σπείρες και κάνει έναν γύρο, με τη φορά των δεικτών του ρολογιού, σε κάθε επανάληψη της εικόνας. Η επανάληψη έχει 35 καρέ και διαρκεί περίπου ένα δευτερόλεπτο.</p>
<p>Η σειρά «Όμορφα μοτίβα» παρουσιάζει κινούμενες εικόνες από το Tumblr. Τον δημιουργό αυτής της εικόνας δεν τον εντοπίσαμε.</p></div>
</article>
```
Evidence: See the first edit.

## 78 — Ασπρόμαυρο αστέρι από ένα πολύγωνο 100 κορυφών: Το μοτίβο αλλάζει με τη γωνία
OLD:
```
<div style="text-align: justify;">Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο.&nbsp;</div>
```
NEW:
```
<p>Όλο το σχέδιο είναι ένα μόνο πολύγωνο με 100 κορυφές πάνω σε έναν κύκλο. Οι πλευρές του τέμνονται, και κάθε περιοχή βάφεται μαύρη ή άσπρη ανάλογα με το αν την περικλείει περιττό ή άρτιο πλήθος στροφών. Από εκεί προκύπτει η «σκακιέρα».</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. te1C_calc.py: 2.59523/(2 pi)=0.41304368 (19/46), 2.59994/(2 pi)=0.41379330 (12/29); cos(a/2)=0.26980 and 0.26753; 32 values of a = 32 frames. Even-odd redraw of the polygon in numpy/cv2 correlates 0.86–0.91 with frames 0,1,16,30,31 at exactly the coded a.

OLD:
```
src="http://25.media.tumblr.com/tumblr_m3oegcrNvA1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 8"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_m3oegcrNvA1qfjvexo1_500.gif" alt="Ασπρόμαυρο ψηφιδωτό από χορδές γύρω από έναν μαύρο δίσκο"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/"><a name='more'></a>Mathematica</a> code:ListAnimate[Table[<br />
Graphics[<br />
GraphicsComplex[<br />
Table[<br />
{-1^n*Sin[n*a], 1^n*Cos[n*a]}, {n, 0, 100}],<br />
Polygon[Table[i, {i, 1, 100, 1}]]], <br />
PlotRange -&gt; .65, ImageSize -&gt; 500],<br />
{a, 2.59523, 2.59994, .00015}]]
```
NEW:
```
<a name='more'></a><p>Από κορυφή σε κορυφή η γωνία είναι \(a\) ακτίνια, με \(2{,}59523\le a\le 2{,}59994\). Κάθε πλευρά, πλην εκείνης που κλείνει το πολύγωνο, εφάπτεται στον ίδιο κύκλο, με ακτίνα \(\left|\text{συν}\,\frac a2\right|\approx 0{,}27\) της μεγάλης. Αυτός είναι ο δίσκος στη μέση.</p>
<p>Στην αρχή το \(a\) είναι σχεδόν \(\tfrac{19}{46}\) του κύκλου. Οι κορυφές ξαναπέφτουν περίπου στα ίδια 46 σημεία, σχεδόν όλες οι πλευρές διπλασιάζονται και αλληλοαναιρούνται, γι’ αυτό το πρώτο καρέ έχει λίγες μόνο μεγάλες περιοχές. Στο τέλος πλησιάζει τα \(\tfrac{12}{29}\) του κύκλου. Στα 32 καρέ το \(a\) αλλάζει κάθε φορά μόνο κατά 0,00015.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a>:</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">ListAnimate[Table[
Graphics[
GraphicsComplex[
Table[
{-1^n*Sin[n*a], 1^n*Cos[n*a]}, {n, 0, 100}],
Polygon[Table[i, {i, 1, 100, 1}]]],
PlotRange -&gt; .65, ImageSize -&gt; 500],
{a, 2.59523, 2.59994, .00015}]]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 79 — Επτά σπείρες σε ασπρόμαυρη σκακιέρα από δύο πολύγωνα, με κώδικα Mathematica
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο. <br />
```
NEW:
```
<p>Μια ασπρόμαυρη σκακιέρα στρέφεται γύρω από το κέντρο και λυγίζει σε επτά βραχίονες. Δεν σχεδιάστηκε τετράγωνο το τετράγωνο: είναι δύο αυτοτεμνόμενα πολύγωνα με 416 κορυφές το καθένα, το ένα πάνω στο άλλο, με διαφορετική διαφάνεια.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. te1C_calc.py: 3.586 rad = 205.4627 deg; 7*3.586-8 pi = -0.0307412 rad = -1.7613 deg. te1C_c3.py: redraw of both polygons with the coded opacities (0.3/0.7 at t=0, 1/0 at t=.8) correlates 0.74, 0.78, 0.77 with frames 0, 16, 19. 20 frames = 20 values of t. Polygon uses points 1..416.

OLD:
```
src="http://25.media.tumblr.com/tumblr_m3q4x8qKaf1qfjvexo1_r2_500.gif" alt="▪ Όμορφα μοτίβα - 9"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_m3q4x8qKaf1qfjvexo1_r2_500.gif" alt="Παραμορφωμένη ασπρόμαυρη σκακιέρα με επτά σπειροειδείς βραχίονες"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
<div>ListAnimate[<br />
Table[Show[<br />
Table[Graphics[<br />
GraphicsComplex[<br />
Table[<br />
{-(.975 + .025*Mod[.5 t + .5 G, 1])^n*Sin[n*3.586],<br />
(.975 + .025*Mod[.5 t + .5 G, 1])^n*Cos[n*3.586]},<br />
{n, 0, 416}],<br />
{Opacity[(G +(.3+ t) (-1)^G)], Polygon[Table[i, {i, 1, 416, 1}]]}], <br />
PlotRange -&gt; .04, ImageSize -&gt; 500],<br />
{G, {0, 1}}]],<br />
{t, 0, .95, .05}]]
```
NEW:
```
<div><p>Η \(n\)-οστή κορυφή έχει απόσταση \(r^n\) από το κέντρο και γωνία \(3{,}586\,n\) ακτίνια, δηλαδή περίπου \(205{,}46^\circ\) ανά βήμα. Επτά βήματα κάνουν σχεδόν τέσσερις πλήρεις στροφές: \(7\cdot 3{,}586=25{,}102\), ενώ \(8\pi\approx 25{,}133\). Λείπουν μόνο \(1{,}76^\circ\), και γι’ αυτό οι κορυφές μοιράζονται σε επτά ελαφρά στριμμένους βραχίονες.</p>
<p>Στην κίνηση μεταβάλλεται το \(r\), ανάμεσα στο 0,975 και στο 1. Από τα δύο πολύγωνα το ένα σβήνει σιγά σιγά και μένει μόνο το άλλο. Βλέπουμε ένα μικρό παράθυρο κοντά στο κέντρο, με πλάτος 0,08.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a>:</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">ListAnimate[
Table[Show[
Table[Graphics[
GraphicsComplex[
Table[
{-(.975 + .025*Mod[.5 t + .5 G, 1])^n*Sin[n*3.586],
(.975 + .025*Mod[.5 t + .5 G, 1])^n*Cos[n*3.586]},
{n, 0, 416}],
{Opacity[(G +(.3+ t) (-1)^G)], Polygon[Table[i, {i, 1, 416, 1}]]}],
PlotRange -&gt; .04, ImageSize -&gt; 500],
{G, {0, 1}}]],
{t, 0, .95, .05}]]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 80 — Η καμπύλη της κάνναβης σε πολικές συντεταγμένες: Ένα φύλλο με επτά φυλλάρια
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο. <br />
```
NEW:
```
<p>Η εξίσωση γράφει ένα φύλλο με επτά φυλλάρια. Στο MathWorld ονομάζεται <strong>καμπύλη της κάνναβης</strong> (cannabis curve). Εδώ το ίδιο σχήμα επαναλαμβάνεται σε πολλά μεγέθη και μεγαλώνει μέχρι να ξεπεράσει το κάδρο.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. Code defines P[t_] and then plots C[t], which is never defined. te1C_c2.py: max r = 3.971 at theta=pi/2; r at the 8 directions: 0.5815, 0.0 (-90 deg), 0.5815, 1.9855, 3.3895, 3.971, 3.3895, 1.9855. MathWorld https://mathworld.wolfram.com/CannabisCurve.html : «The "cannabis" curve is the name given here to the polar curve r(theta)=a[1+9/(10)cos(8theta)][1+1/(10)cos(24theta)][9/(10)+1/(10)cos(200theta)](1+sintheta)» (there 1/10, here .05 before cos 200θ). 23 frames = 23 values of s.

OLD:
```
src="http://24.media.tumblr.com/tumblr_m2teeig8TL1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 10"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_m2teeig8TL1qfjvexo1_500.gif" alt="Χρωματιστές καμπύλες σε σχήμα φύλλου κάνναβης με επτά φυλλάρια σε μαύρο φόντο"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
P[t_] := (1 + 0.9 Cos[8 t]) (1 + 0.1 Cos[24 t]) (0.9 + 0.05 Cos[200 t]) (1 + Sin[t])<br />
T[t_] := <br />
If[0 &lt; t &lt; 17, .01 t, <br />
If[16 &lt; t &lt; 25, .2 + .1 (t - 16)/2, <br />
If[24 &lt; t &lt; 35, 0 + (t - 24)/2, <br />
If[34 &lt; t &lt; 45, -3 + 20*(t - 34)/2, 0]]]]<br />
ListAnimate[<br />
Table[<br />
Show[<br />
&nbsp;PolarPlot[<br />
Evaluate[<br />
Table[<br />
(T[Mod[s, 45]]*1/.85^n)*C[t],<br />
{n, 0, 20, 1}],<br />
{t, -Pi, Pi}], <br />
PlotRange -&gt; {{-7.5, 7.5}, {-4.3, 15.7}}, <br />
Background -&gt; Black, Axes -&gt; False, ImageSize -&gt; 500],<br />
&nbsp;PolarPlot[<br />
Evaluate[<br />
Table[<br />
(T[Mod[s + 5, 45]]*1/.85^n)*C[t],<br />
{n, 0, 20, 1}],<br />
{t, -Pi, Pi}], <br />
PlotRange -&gt; {{-7.5, 7.5}, {-4.3, 15.7}}, <br />
Background -&gt; Black]],<br />
{s, 1, 45, 2}]]
```
NEW:
```
<p>Σε πολικές συντεταγμένες:</p>
<p>\[\begin{aligned}r(\theta)=\;&(1+0{,}9\,\text{συν}\,8\theta)(1+0{,}1\,\text{συν}\,24\theta)\\&\cdot(0{,}9+0{,}05\,\text{συν}\,200\theta)(1+\text{ημ}\,\theta)\end{aligned}\]</p>
<p>Ο όρος \(\text{συν}\,8\theta\) γίνεται μέγιστος σε οκτώ κατευθύνσεις, ανά \(45^\circ\). Στην κατεύθυνση προς τα κάτω, όμως, ο παράγοντας \(1+\text{ημ}\,\theta\) μηδενίζεται, οπότε μένουν επτά φυλλάρια. Το μεγαλύτερο δείχνει προς τα πάνω και έχει μήκος 3,971. Ο όρος \(\text{συν}\,200\theta\) δίνει τα πυκνά δοντάκια. Κάθε αντίγραφο του φύλλου είναι \(1/0{,}85\approx 1{,}18\) φορές μεγαλύτερο από το προηγούμενο.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a> (η συνάρτηση ορίζεται ως <code>P[t]</code>, αλλά στον αρχικό κώδικα καλείται ως <code>C[t]</code>· το διορθώσαμε):</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">P[t_] := (1 + 0.9 Cos[8 t]) (1 + 0.1 Cos[24 t]) (0.9 + 0.05 Cos[200 t]) (1 + Sin[t])
T[t_] :=
If[0 &lt; t &lt; 17, .01 t,
If[16 &lt; t &lt; 25, .2 + .1 (t - 16)/2,
If[24 &lt; t &lt; 35, 0 + (t - 24)/2,
If[34 &lt; t &lt; 45, -3 + 20*(t - 34)/2, 0]]]]
ListAnimate[
Table[
Show[
 PolarPlot[
Evaluate[
Table[
(T[Mod[s, 45]]*1/.85^n)*P[t],
{n, 0, 20, 1}],
{t, -Pi, Pi}],
PlotRange -&gt; {{-7.5, 7.5}, {-4.3, 15.7}},
Background -&gt; Black, Axes -&gt; False, ImageSize -&gt; 500],
 PolarPlot[
Evaluate[
Table[
(T[Mod[s + 5, 45]]*1/.85^n)*P[t],
{n, 0, 20, 1}],
{t, -Pi, Pi}],
PlotRange -&gt; {{-7.5, 7.5}, {-4.3, 15.7}},
Background -&gt; Black]],
{s, 1, 45, 2}]]</pre>
```
Evidence: Code set as preformatted text. Changes in the code: C[t] → P[t]. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 81 — Ασπρόμαυρες σφήνες που τρεμοπαίζουν: Οφθαλμαπάτη με μόνο τρία καρέ
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο. <br />
```
NEW:
```
<p>Σχεδόν οριζόντιες ευθείες τέμνονται ανά δύο και χωρίζουν την εικόνα σε μακρόστενες σφήνες, άσπρες και μαύρες εναλλάξ. Στη μέση υπάρχει μια μαύρη λωρίδα που δεν αλλάζει ποτέ.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. 3 frames viewed; central black rows 222..278 of 500 in all three (te1C_c3.py). GIF comment: «Created by Wolfram Mathematica 8.0». File suffix qfjvexo1 = Into the Continuum files (the blog post 36777528557769408 has alt «intothecontinuum: Mathematica code…» for tumblr_m6317oXg6m1qfjvexo1).

OLD:
```
src="http://25.media.tumblr.com/tumblr_m5zzleV3rH1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 11"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_m5zzleV3rH1qfjvexo1_500.gif" alt="Ασπρόμαυρες σφήνες από σχεδόν οριζόντιες ευθείες πάνω και κάτω από μαύρη λωρίδα"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
</div></div>
</article>
```
NEW:
```
</div>
<p>Όλη η κίνηση γίνεται με τρία μόνο καρέ. Από το ένα στο άλλο αλλάζουν λίγο οι κλίσεις των ευθειών, και τα σημεία τομής τους μετατοπίζονται αισθητά στο πλάι: όταν δύο ευθείες είναι σχεδόν παράλληλες, μια μικρή στροφή αρκεί για να μεταφέρει μακριά το σημείο τομής. Κοντά στη μαύρη λωρίδα οι ευθείες πυκνώνουν, και οι τομές τους ενώνονται οπτικά σε πλάγιες ακτίνες φωτός και σκιάς που δεν υπάρχουν ως γραμμές στο σχέδιο.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο».</p></div>
</article>
```
Evidence: See the first edit.

## 82 — Τυχαίος περίπατος μέσα σε κύκλο: Πόσα βήματα χρειάζονται ως την έξοδο;
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο. <br />
```
NEW:
```
<p>Ένα σημείο ξεκινά κοντά στο κέντρο ενός κίτρινου δίσκου και κάθε φορά κάνει ένα μικρό βήμα προς τυχαία κατεύθυνση. Η κίνηση σταματά μόλις φτάσει στην περιφέρεια. Οι τρεις εικόνες δείχνουν τρεις διαφορετικές διαδρομές.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. GIFs: 26, 32, 14 frames, last frame held 3 s; walk starts near the centre and ends at the rim (top, bottom, right). te1C_c2.py: 3000 simulated unit-step walks, R=30: mean 933.505, R^2=900 (|S_n|^2-n is a martingale, so E[N]=E|S_N|^2, slightly above R^2 by the overshoot). First and second image of the post are the same file (md5 5381a07f), one removed.

OLD:
```
src="http://25.media.tumblr.com/tumblr_lxo7wuPTjf1qfjvexo2_250.gif" alt="▪ Όμορφα μοτίβα - 14"/><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://25.media.tumblr.com/tumblr_lxo7wuPTjf1qfjvexo2_250.gif" alt="▪ Όμορφα μοτίβα - 14 - Εικόνα 2"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_lxo7wuPTjf1qfjvexo2_250.gif" alt="Τυχαίος περίπατος σε κίτρινο δίσκο που καταλήγει στο πάνω μέρος της περιφέρειας"/>
```
Evidence: The second image is the same file as the first (same URL).

OLD:
```
src="http://25.media.tumblr.com/tumblr_lxo7wuPTjf1qfjvexo1_250.gif" alt="▪ Όμορφα μοτίβα - 14 - Εικόνα 3"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_lxo7wuPTjf1qfjvexo1_250.gif" alt="Τυχαίος περίπατος σε κίτρινο δίσκο που καταλήγει στο κάτω μέρος της περιφέρειας"/>
```
Evidence: https address answers 200 image/gif; descriptive alt.

OLD:
```
src="http://24.media.tumblr.com/tumblr_lxo7wuPTjf1qfjvexo3_250.gif" alt="▪ Όμορφα μοτίβα - 14 - Εικόνα 4"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_lxo7wuPTjf1qfjvexo3_250.gif" alt="Τυχαίος περίπατος σε κίτρινο δίσκο που καταλήγει δεξιά στην περιφέρεια"/>
```
Evidence: https address answers 200 image/gif; descriptive alt.

OLD:
```
 </div></div>
</article>
```
NEW:
```
</div>
<p>Στην πρώτη το σημείο βγαίνει από πάνω, στη δεύτερη από κάτω και στην τρίτη από δεξιά. Η διάρκεια διαφέρει επίσης πολύ: 26, 32 και 14 καρέ. Αν η εκκίνηση είναι ακριβώς στο κέντρο και όλες οι κατευθύνσεις είναι ισοπίθανες, τότε και όλα τα σημεία της περιφέρειας είναι, λόγω συμμετρίας, εξίσου πιθανά σημεία εξόδου.</p>
<p>Πόσα βήματα χρειάζονται; Αν η ακτίνα είναι \(R\) και το βήμα έχει μήκος \(\ell\), ο μέσος αριθμός βημάτων είναι περίπου \((R/\ell)^2\). Για ακτίνα ίση με 30 βήματα, αυτό δίνει περίπου 900 βήματα και όχι 30. Σε δική μας προσομοίωση με 3000 περιπάτους ο μέσος όρος βγήκε 934: λίγο πάνω από το 900, επειδή το τελευταίο βήμα ξεπερνά συνήθως την περιφέρεια.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο».</p></div>
</article>
```
Evidence: See the first edit.

## 83 — Ομόκεντροι κύκλοι που γίνονται ψηφιδωτό: Ένα παράδειγμα αναδίπλωσης (aliasing)
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο. <br />
```
NEW:
```
<p>Η εικόνα δείχνει σταυρούς, ρόμβους και τόξα σαν υπερβολές. Η συνάρτηση που σχεδιάζεται, όμως, δεν έχει τίποτα από αυτά: είναι η \(\text{ημ}\left(100\,|(x+iy)^n|\right)\), που εξαρτάται μόνο από την απόσταση από το κέντρο.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. abs((x+Iy)^n)=(x^2+y^2)^(n/2). Local wavelength 2 pi/(100 n r^(n-1)): 0.1182 at r=2.5, 0.1311 at the corners r=3.536 (n=.7), 0.1078 and 0.1179 for n=.74 (te1C_build.py); initial grid step 5/29=0.1724. GIF 5 frames.

OLD:
```
src="http://24.media.tumblr.com/tumblr_lx5agpMXIj1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 15"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_lx5agpMXIj1qfjvexo1_500.gif" alt="Πολύχρωμο ψηφιδωτό με υπερβολές και ρόμβους που προκύπτει από αραιή δειγματοληψία"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
<div>Animate[<br />
DensityPlot[<br />
Sin[100*Abs[(x + I y)^n]], <br />
{x, -2.5, 2.5}, {y, -2.5, 2.5}, <br />
PlotPoints -&gt; 30, Mesh -&gt; False, Frame -&gt; False, ColorFunction -&gt; Hue],<br />
{n, .7, .74}]
```
NEW:
```
<div><p>Πράγματι \(|(x+iy)^n|=(x^2+y^2)^{n/2}\), άρα η σωστή γραφική παράσταση αποτελείται από ομόκεντρους κύκλους. Οι κύκλοι αυτοί είναι πολύ πυκνοί: για \(n=0{,}7\) η απόσταση του ενός από τον επόμενο δεν ξεπερνά πουθενά στο τετράγωνο το 0,14, ενώ ο κώδικας ξεκινά με μόλις 30 σημεία σε κάθε πλευρά μήκους 5, δηλαδή ένα κάθε 0,17 περίπου.</p>
<p>Με τόσο αραιά δείγματα οι κύκλοι δεν διακρίνονται και στη θέση τους εμφανίζονται ψεύτικα σχήματα. Το φαινόμενο λέγεται <strong>αναδίπλωση</strong> (aliasing). Η συμμετρία που βλέπουμε προέρχεται από το τετράγωνο πλέγμα των σημείων. Στα πέντε καρέ ο εκθέτης \(n\) αλλάζει από 0,70 ως 0,74.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a>:</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">Animate[
DensityPlot[
Sin[100*Abs[(x + I y)^n]],
{x, -2.5, 2.5}, {y, -2.5, 2.5},
PlotPoints -&gt; 30, Mesh -&gt; False, Frame -&gt; False, ColorFunction -&gt; Hue],
{n, .7, .74}]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 84 — Τέσσερις σπείρες από ευθύγραμμα τμήματα: Μεγέθυνση που δεν τελειώνει ποτέ
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο.<br />
```
NEW:
```
<p>Το σχέδιο αποτελείται μόνο από ευθύγραμμα τμήματα. Είναι μία τεθλασμένη με 2000 τμήματα, και οι καμπύλες που βλέπουμε σχηματίζονται εκεί όπου πυκνώνουν οι κορυφές της.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. te1C_calc.py: 4.72185 rad = 270.54208 deg, excess 0.54208 deg; 90 deg after 166.03 steps, factor .995^-166.03 = 2.2984. Redrawn frames match with p = .09, .08, .07, .06, .05 (correlation .79–.80); next .04 ~ .09/2.2984=.0392.

OLD:
```
src="http://24.media.tumblr.com/tumblr_lwg0gdq7ge1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 16"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_lwg0gdq7ge1qfjvexo1_500.gif" alt="Τέσσερις σπειροειδείς βραχίονες που σχηματίζονται από πυκνά ευθύγραμμα τμήματα"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
Animate[<br />
Graphics[<br />
Line[<br />
Table[{-.995^n*Sin[n*4.72185], .995^n*Cos[n*4.72185]}, {n, 0, 2000}]],<br />
PlotRange -&gt; p],<br />
{p, .04, .09, .01}]
```
NEW:
```
<p>Σε κάθε βήμα η απόσταση από το κέντρο πολλαπλασιάζεται επί 0,995 και η γωνία αυξάνεται κατά 4,72185 ακτίνια, δηλαδή \(270{,}54^\circ\). Αν ήταν ακριβώς \(270^\circ\), οι κορυφές θα έπεφταν πάνω σε έναν σταυρό. Οι \(0{,}54^\circ\) που περισσεύουν στρίβουν τον σταυρό σε τέσσερις λογαριθμικές σπείρες.</p>
<p>Στην κινούμενη εικόνα το παράθυρο μικραίνει, άρα κάνουμε μεγέθυνση προς το κέντρο. Ύστερα από περίπου 166 βήματα το σχήμα έχει στραφεί κατά \(90^\circ\) και συμπίπτει σχεδόν με τον εαυτό του, 2,3 φορές μικρότερο. Γι’ αυτό πέντε καρέ αρκούν για μια μεγέθυνση που μοιάζει ατέλειωτη.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a> (με αυτή τη σειρά τιμών του <code>p</code> η εικόνα σμικρύνεται· στην κινούμενη εικόνα η σειρά είναι αντίστροφη):</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">Animate[
Graphics[
Line[
Table[{-.995^n*Sin[n*4.72185], .995^n*Cos[n*4.72185]}, {n, 0, 2000}]],
PlotRange -&gt; p],
{p, .04, .09, .01}]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 85 — Κύκλοι με κέντρα πάνω σε κύκλο: Πώς σχηματίζεται ο δακτύλιος, με κώδικα
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο. <br />
```
NEW:
```
<p>Είκοσι τρία κέντρα μοιράζονται ομοιόμορφα πάνω σε έναν κύκλο ακτίνας 0,25. Γύρω από καθένα μεγαλώνει ένας κύκλος, και όλοι μαζί σχηματίζουν έναν δακτύλιο με κενό στη μέση.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. Code step i*2Pi/23 with {i,0,7,1} draws only 8 centres; frame 0 of the GIF (t=0) shows 23 dots all around the circle (te1C_build.py). Ring measured in the frames (te1C_c2.py): t=0: .25 and next ring from .745; frame 5: hole .003, outer .505; frame 13: hole .695, i.e. |t-.25|, t+.25 with t=.25 and t=.95. 14 frames.

OLD:
```
src="http://25.media.tumblr.com/tumblr_lup83bVD1v1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 17"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_lup83bVD1v1qfjvexo1_500.gif" alt="Είκοσι τρεις ίσοι κύκλοι που τέμνονται και σχηματίζουν δακτύλιο με κενό στη μέση"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
<div>Animate[<br />
Graphics[<br />
Table[<br />
Circle[{.25*Cos[i*2Pi/23], .25*Sin[i*2Pi/23]},<br />
t + (100 - n) (1 + Sign[100 - n])/2],<br />
{n, 0, 100, 1}, {i, 0, 7, 1}],<br />
PlotRange -&gt; 1, ImageSize -&gt; 500],<br />
{t, 0, 1, .1}]
```
NEW:
```
<div><p>Αν η κοινή ακτίνα είναι \(t\), οι κύκλοι αγγίζουν εσωτερικά έναν κύκλο ακτίνας \(|t-0{,}25|\) και εξωτερικά έναν κύκλο ακτίνας \(t+0{,}25\). Στην αρχή η τρύπα μικραίνει. Όταν \(t=0{,}25\), όλοι οι κύκλοι περνούν από το κέντρο και η τρύπα εξαφανίζεται. Μετά ξανανοίγει και μεγαλώνει μαζί με τον δακτύλιο.</p>
<p>Υπάρχουν και κύκλοι με ακτίνες \(t+1,\ t+2\) κ.λπ., γι’ αυτό γύρω από τον δακτύλιο φαίνεται να πλησιάζει ο επόμενος. Όταν το \(t\) γίνει 1, ο ένας έχει πάρει τη θέση του άλλου και η κίνηση ξαναρχίζει χωρίς διακοπή.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a> (για να βγουν και οι 23 κύκλοι, το <code>i</code> πρέπει να πάει ως το 22· στον αρχικό κώδικα έφτανε μόνο ως το 7):</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">Animate[
Graphics[
Table[
Circle[{.25*Cos[i*2Pi/23], .25*Sin[i*2Pi/23]},
t + (100 - n) (1 + Sign[100 - n])/2],
{n, 0, 100, 1}, {i, 0, 22, 1}],
PlotRange -&gt; 1, ImageSize -&gt; 500],
{t, 0, 1, .1}]</pre>
```
Evidence: Code set as preformatted text. Changes in the code: {i, 0, 7, 1} → {i, 0, 22, 1}. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 86 — Στριμμένο πλέγμα μέσα σε τετράγωνο με κοίλες πλευρές: Κινούμενη εικόνα
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο. <br />
```
NEW:
```
<p>Ένα ασπρόμαυρο πλέγμα με τέσσερις κοίλες πλευρές έχει στριφτεί γύρω από το κέντρο του. Κοντά στις γωνίες τα κελιά μοιάζουν ακόμη με τετράπλευρα, ενώ προς τη μέση οι γραμμές λυγίζουν σαν δίνη.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. 13 frames viewed; correlation of frame 0 with its 90-degree rotation .88; with frames 1..12: .84 .62 .43 .39 … .43 .63 .84 (te1C_c3.py), a closed loop. Creator: file name tumblr_ltyx8hJaDN1qkwf5qo1 searched, no hit.

OLD:
```
src="http://25.media.tumblr.com/tumblr_ltyx8hJaDN1qkwf5qo1_500.gif" alt="▪ Όμορφα μοτίβα - 18"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_ltyx8hJaDN1qkwf5qo1_500.gif" alt="Ασπρόμαυρο πλέγμα στριμμένο γύρω από το κέντρο, με κοίλες πλευρές"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
</div></div>
</article>
```
NEW:
```
</div>
<p>Τέτοια παραμόρφωση προκύπτει όταν κάθε σημείο στρέφεται γύρω από το κέντρο κατά γωνία που δεν είναι παντού ίδια, αλλά εξαρτάται από την απόστασή του. Αν η γωνία ήταν σταθερή, το πλέγμα απλώς θα γύριζε ολόκληρο και οι γραμμές του δεν θα λύγιζαν.</p>
<p>Αν στρέψουμε την εικόνα κατά \(90^\circ\), συμπίπτει σχεδόν με τον εαυτό της. Στην κίνηση οι γραμμές μετατοπίζονται λίγο λίγο, και ύστερα από 13 καρέ το σχέδιο επανέρχεται στην αρχή. Το περίγραμμα μένει ακίνητο.</p>
<p>Η σειρά «Όμορφα μοτίβα» παρουσιάζει κινούμενες εικόνες από το Tumblr. Τον δημιουργό αυτής της εικόνας δεν τον εντοπίσαμε.</p></div>
</article>
```
Evidence: See the first edit.

## 87 — Πώς ο λογάριθμος μετατρέπει ευθείες σε σπείρες: 24 χρωματιστές λογαριθμικές σπείρες
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο.<br />
```
NEW:
```
<p>Μπλε, πράσινα, ροζ και κίτρινα κομμάτια ακολουθούν σπείρες προς το κέντρο. Πίσω από το σχέδιο βρίσκονται απλές παράλληλες ευθείες, που τις λυγίζει ένας λογάριθμος.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. te1C_c2.py: 28*sin(1.03) = 24.0043717; colours read along the circle of radius 220 px follow the cycle Y,B,G,P; filling the pieces hidden by the sectors gives 24 arms (6 cycles). Code: Disk sectors k=0..37, each .7*Pi/19. 30 frames = 30 values of t.

OLD:
```
src="http://25.media.tumblr.com/tumblr_m1shvbNKwi1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 20"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_m1shvbNKwi1qfjvexo1_500.gif" alt="Χρωματιστοί ρόμβοι σε μαύρο φόντο που ακολουθούν λογαριθμικές σπείρες"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:Id[x_, y_] := {x, y}<br />
f[x_, y_] := {Log[Sqrt[x^2 + y^2]], ArcTan[x, y]}<br />
ListAnimate[<br />
Table[<br />
Show[<br />
&nbsp;ImageTransformation[<br />
Graphics[<br />
Rotate[<br />
Table[<br />
{If[ Mod[j, 4] == 0, Blue,<br />
If[ Mod[j, 4] == 1, Green,<br />
If[ Mod[j, 4] == 2, Pink,<br />
If[ Mod[j, 4] == 3, Yellow]]]],<br />
Thickness[.01],<br />
Line[{{j + t, 40 + t}, {j + t, -20 + t}}]},<br />
{j, -12, 37, 1}],<br />
1.03],<br />
PlotRange -&gt; {{-.5, 27.5}, {-.5, 27.5}},<br />
ImageSize -&gt; 500, Background -&gt; Black],<br />
f[#[[1]], #[[2]]] &amp;, DataRange -&gt; {{-Pi, Pi}, {-Pi, Pi}}],<br />
&nbsp;ImageTransformation[<br />
Graphics[<br />
Table[<br />
{Black,<br />
Disk[{13.75, 13.75}, 20, {k*Pi/19, (k + 1) Pi/19 - .3*Pi/19}]},<br />
{k, 0, 37, 1}],<br />
PlotRange -&gt; {{-.5, 27.5}, {-.5, 27.5}}, <br />
ImageSize -&gt; 500, Background -&gt; None],<br />
Id[#[[1]], #[[2]]] &amp;, DataRange -&gt; {{-Pi, Pi}, {-Pi, Pi}}]],<br />
{t, 0, 2.9, .1}]]
```
NEW:
```
<p>Σε κάθε σημείο της εικόνας με πολικές συντεταγμένες \((\rho,\theta)\) δίνεται το χρώμα που έχει το σημείο \((\ln\rho,\theta)\) στο αρχικό σχέδιο. Αυτή είναι η απεικόνιση \(z\mapsto\ln z\) των μιγαδικών αριθμών. Μια πλάγια ευθεία \(\theta=\alpha\ln\rho+\beta\) γίνεται έτσι <strong>λογαριθμική σπείρα</strong>.</p>
<p>Οι ευθείες έχουν στραφεί κατά 1,03 ακτίνια. Η τιμή δεν είναι τυχαία: στο ύψος των 28 μονάδων, που αντιστοιχεί σε έναν πλήρη κύκλο, χωρούν \(28\cdot\text{ημ}\,1{,}03\approx 24{,}004\) ευθείες. Επειδή το αποτέλεσμα είναι σχεδόν ακέραιο και πολλαπλάσιο του 4, οι σπείρες και τα τέσσερα χρώματα κλείνουν χωρίς ορατή ραφή. Από πάνω μπαίνουν 38 μαύροι κυκλικοί τομείς, που κόβουν τις σπείρες σε κομμάτια.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a>:</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">Id[x_, y_] := {x, y}
f[x_, y_] := {Log[Sqrt[x^2 + y^2]], ArcTan[x, y]}
ListAnimate[
Table[
Show[
 ImageTransformation[
Graphics[
Rotate[
Table[
{If[ Mod[j, 4] == 0, Blue,
If[ Mod[j, 4] == 1, Green,
If[ Mod[j, 4] == 2, Pink,
If[ Mod[j, 4] == 3, Yellow]]]],
Thickness[.01],
Line[{{j + t, 40 + t}, {j + t, -20 + t}}]},
{j, -12, 37, 1}],
1.03],
PlotRange -&gt; {{-.5, 27.5}, {-.5, 27.5}},
ImageSize -&gt; 500, Background -&gt; Black],
f[#[[1]], #[[2]]] &amp;, DataRange -&gt; {{-Pi, Pi}, {-Pi, Pi}}],
 ImageTransformation[
Graphics[
Table[
{Black,
Disk[{13.75, 13.75}, 20, {k*Pi/19, (k + 1) Pi/19 - .3*Pi/19}]},
{k, 0, 37, 1}],
PlotRange -&gt; {{-.5, 27.5}, {-.5, 27.5}},
ImageSize -&gt; 500, Background -&gt; None],
Id[#[[1]], #[[2]]] &amp;, DataRange -&gt; {{-Pi, Pi}, {-Pi, Pi}}]],
{t, 0, 2.9, .1}]]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 89 — Λογαριθμικός μετασχηματισμός ενός ψηφιδωτού: Μοτίβο με τριπλή συμμετρία
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο.<br />
```
NEW:
```
<p>Πράσινα, μπλε και κόκκινα σχήματα επαναλαμβάνονται γύρω από το κέντρο και μικραίνουν όσο το πλησιάζουν. Αν στρέψουμε την εικόνα κατά \(120^\circ\), συμπίπτει σχεδόν με τον εαυτό της.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. te1C_c2.py: correlation of frame 0 with its rotations inside the disc: 120 deg .889, 60 deg -.059, 72 deg -.046, 90 deg -.094, 180 deg -.051; frame 5: 120 deg .835. 104.54*(5/26)^2/(2 pi) = 0.61531 ~ 8/13, so the sampled pattern repeats every 6.5 grid steps on the half-step grid; the 600 px crop is about 19.5 steps = 3 repeats. 10 frames.

OLD:
```
src="http://25.media.tumblr.com/tumblr_m1ixeqb1HW1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 22"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_m1ixeqb1HW1qfjvexo1_500.gif" alt="Πολύχρωμο ψηφιδωτό που επαναλαμβάνεται τρεις φορές γύρω από το κέντρο και μικραίνει προς αυτό"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
<div>f[x_, y_] := {Log[Sqrt[(x)^2 + (y)^2]], ArcTan[x, y]}<br />
ListAnimate[<br />
Table[<br />
ImageTransformation[<br />
ImageResize[ImageTake[ImageCrop[<br />
DensityPlot[<br />
Sin[104.54*Abs[(x + I y)^2]], <br />
{x, -2.5, 2.5}, {y, -2.5, 2.5}, PlotPoints -&gt; 27, <br />
Mesh -&gt; False, Frame -&gt; False, ColorFunction -&gt; Hue, ImageSize -&gt; 834],<br />
800], {100 + t, 700 + t}, {100 - t, 700 - t}],{500, 500}],<br />
f[#[[1]], #[[2]]] &amp;, DataRange -&gt; {{-Pi, Pi}, {-Pi, Pi}}],<br />
{t, 0, 90, 10}],<br />
10, AnimationRunning -&gt; False]
```
NEW:
```
<div><p>Η κατασκευή έχει δύο στάδια. Πρώτα σχεδιάζεται η συνάρτηση \(\text{ημ}\left(104{,}54\,(x^2+y^2)\right)\) με πολύ λίγα σημεία δειγματοληψίας, 27 σε κάθε πλευρά. Οι πυκνοί ομόκεντροι κύκλοι χάνονται και στη θέση τους βγαίνει ένα ψηφιδωτό που επαναλαμβάνεται (αναδίπλωση, aliasing).</p>
<p>Μετά ένα τετράγωνο κομμάτι του τυλίγεται γύρω από το κέντρο με την απεικόνιση \((\rho,\theta)\mapsto(\ln\rho,\theta)\), δηλαδή τον μιγαδικό λογάριθμο. Το κομμάτι χωρά περίπου τρεις επαναλήψεις, και από εκεί προκύπτει η τριπλή συμμετρία. Στα δέκα καρέ το κομμάτι μετακινείται διαγώνια, γι’ αυτό η εικόνα στρέφεται και συγχρόνως αλλάζει μέγεθος.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a>:</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">f[x_, y_] := {Log[Sqrt[(x)^2 + (y)^2]], ArcTan[x, y]}
ListAnimate[
Table[
ImageTransformation[
ImageResize[ImageTake[ImageCrop[
DensityPlot[
Sin[104.54*Abs[(x + I y)^2]],
{x, -2.5, 2.5}, {y, -2.5, 2.5}, PlotPoints -&gt; 27,
Mesh -&gt; False, Frame -&gt; False, ColorFunction -&gt; Hue, ImageSize -&gt; 834],
800], {100 + t, 700 + t}, {100 - t, 700 - t}],{500, 500}],
f[#[[1]], #[[2]]] &amp;, DataRange -&gt; {{-Pi, Pi}, {-Pi, Pi}}],
{t, 0, 90, 10}],
10, AnimationRunning -&gt; False]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 90 — Οκταγωνική σπείρα: Μια τεθλασμένη γραμμή που βυθίζεται προς το κέντρο
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο.<br />
```
NEW:
```
<p>Με την πρώτη ματιά φαίνονται οκτάγωνα το ένα μέσα στο άλλο. Στην πραγματικότητα είναι μία μόνο γραμμή, που γυρίζει γύρω από το κέντρο και το πλησιάζει λίγο σε κάθε βήμα: μια <strong>οκταγωνική σπείρα</strong>.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. te1C_calc.py: .987^8 = 0.9006109466, 1/.9006109 = 1.1103573677. 4 frames, the drawing grows from frame to frame.

OLD:
```
src="http://25.media.tumblr.com/tumblr_lxx5w0NsYk1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 23"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_lxx5w0NsYk1qfjvexo1_500.gif" alt="Άσπρη οκταγωνική σπείρα σε μαύρο φόντο που πυκνώνει προς το κέντρο"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
<div>Animate[<br />
Graphics[<br />
Line[<br />
Table[{-.987^n*Sin[n*Pi/4], .987^n*Cos[n*Pi/4]}, {n, 0, 800}]],<br />
PlotRange -&gt; p],<br />
{p, .5, .47, .01}]
```
NEW:
```
<div><p>Σε κάθε βήμα η γραμμή στρέφεται κατά \(\tfrac{\pi}{4}=45^\circ\) και η απόσταση από το κέντρο πολλαπλασιάζεται επί 0,987. Ύστερα από οκτώ βήματα ξαναβρίσκεται στην ίδια κατεύθυνση, σε απόσταση \(0{,}987^8\approx 0{,}9006\) της αρχικής. Κάθε γύρος είναι λοιπόν περίπου 10% μικρότερος από τον προηγούμενο.</p>
<p>Αυτό δίνει και την αίσθηση του τούνελ. Αν μεγεθύνουμε την εικόνα κατά \(1/0{,}9006\approx 1{,}11\), η κάθε στροφή πέφτει πάνω στην προηγούμενη και το σχήμα μένει ίδιο. Στα τέσσερα καρέ το παράθυρο στενεύει από 0,50 σε 0,47.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a> (σχεδιάζει μαύρη γραμμή σε λευκό φόντο· στην εικόνα τα χρώματα είναι αντεστραμμένα):</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">Animate[
Graphics[
Line[
Table[{-.987^n*Sin[n*Pi/4], .987^n*Cos[n*Pi/4]}, {n, 0, 800}]],
PlotRange -&gt; p],
{p, .5, .47, .01}]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 91 — Σπείρα με βήμα ενός ακτινίου: Μια τεθλασμένη γραμμή με κώδικα Mathematica
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο. <br />
```
NEW:
```
<p>Μια τεθλασμένη γραμμή πλησιάζει το κέντρο γυρίζοντας γύρω του. Σε κάθε γύρο αφήνει λίγο περισσότερες από έξι κορυφές, γι’ αυτό τα «πολύγωνα» δεν κλείνουν ποτέ και στρέφονται συνεχώς.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. te1C_calc.py: 7.284-2 pi = 1.0008146928 rad = 57.34246 deg; 2 pi/1.0008147 = 6.27807; 44 steps minus 7 turns = .05354933 rad = 3.06815 deg. 3 frames; the redrawn polylines correlate best with a = 7.286, 7.285, 7.284 in that order.

OLD:
```
src="http://24.media.tumblr.com/tumblr_lur25bUCa41qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 24"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_lur25bUCa41qfjvexo1_500.gif" alt="Τεθλασμένη γραμμή που πλησιάζει σπειροειδώς το κέντρο σχηματίζοντας στρεβλά πολύγωνα"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
r = .98<br />
7.284 ≤ a ≤ 7.286<br />
s = 600<br />
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
<div>Manipulate[<br />
Graphics[<br />
Line[<br />
Table[{-r^n*Sin[n*a], r^n*Cos[n*a]}, {n, 0, s}]],<br />
PlotRange -&gt; .01],<br />
{r, .1, 1}, {a, .001, 4*Pi, .001}, {s, 1, 800, 1}]
```
NEW:
```
<div><p>Σε κάθε βήμα η απόσταση από το κέντρο πολλαπλασιάζεται επί \(r=0{,}98\) και η γωνία αυξάνεται κατά \(a\) ακτίνια. Για \(a=7{,}284\) αφαιρούμε μια πλήρη στροφή: \(7{,}284-2\pi\approx 1{,}0008\). Η γραμμή στρέφεται δηλαδή κατά ένα σχεδόν ακτίνιο, περίπου \(57{,}3^\circ\), και χωρούν 6,28 βήματα σε κάθε γύρο.</p>
<p>Ύστερα από 44 βήματα έχει κάνει σχεδόν ακριβώς 7 γύρους, με διαφορά περίπου \(3^\circ\). Είναι η γνωστή προσέγγιση \(\pi\approx\tfrac{22}{7}\) με άλλη μορφή: \(2\pi\approx\tfrac{44}{7}\). Η εικόνα έχει τρία καρέ, δείχνει πολύ μεγεθυμένο το κέντρο και αλλάζει μόνο το \(a\).</p>
<p>Τιμές της εικόνας: \(r=0{,}98\), \(7{,}284\le a\le 7{,}286\), \(s=600\) τμήματα.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a>:</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">Manipulate[
Graphics[
Line[
Table[{-r^n*Sin[n*a], r^n*Cos[n*a]}, {n, 0, s}]],
PlotRange -&gt; .01],
{r, .1, 1}, {a, .001, 4*Pi, .001}, {s, 1, 800, 1}]</pre>
```
Evidence: Code set as preformatted text. Code unchanged. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 92 — Κύματα από καμπύλες Gauss σε κίνηση: Το σχέδιο κορυφογραμμών σε Mathematica
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο.<br />
```
NEW:
```
<p>Εκατό γραμμές, η μία μπροστά από την άλλη, υψώνονται και χαμηλώνουν σαν δύο σειρές από βουνά. Κάθε γραμμή είναι μια <strong>καμπύλη Gauss</strong>, η γνωστή «καμπάνα», με δικό της ύψος, πλάτος και θέση.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. Code read; sin(3 pi n/50+t) has period 33.33 in n, so 3 periods in 100 lines; three pairs of peaks visible in the 30 frames. ListAnimate[Show[…],{t,…}] has no list: https://reference.wolfram.com/language/ref/ListAnimate.html (ListAnimate[{expr1,expr2,…}]), Animate[expr,{u,umin,umax,du}]. https://en.wikipedia.org/wiki/Unknown_Pleasures (raw): «debut studio album … Joy Division … released in June 1979»; «the image is a ridgeline plot of the radio emissions given out by a pulsar … Originally named CP 1919 … Each line on the image is an individual pulse».

OLD:
```
src="http://24.media.tumblr.com/tumblr_m4v5wx49rr1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 5"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_m4v5wx49rr1qfjvexo1_500.gif" alt="Εκατό γραμμές με εξογκώματα σε σχήμα καμπάνας που σχηματίζουν δύο σειρές από βουνά"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
<div>
S[n_, t_] := Sin[n*3 Pi/50 + t]<br />
ListAnimate[<br />
Show[<br />
Table[<br />
Plot[<br />
100 - n + (20*Abs[S[n,t]] + .02)*Exp[-(x - 4*S[n, t])^2/Abs[S[n,t]]], <br />
{x, -10, 10},<br />
PlotStyle -&gt; Directive[Black, Thick], PlotRange -&gt; {{-7, 7}, {0, 100}},<br />
Filling -&gt; Axis, FillingStyle -&gt; White, Axes -&gt; False, AspectRatio -&gt; Full, <br />
ImageSize -&gt; {500, 750}],<br />
{n, 1, 100, 1}]],<br />
{t, .001, 2 Pi + .001, (2 Pi + .001)/30}, AnimationRunning-&gt;False]
```
NEW:
```
<div><p>Για τη \(n\)-οστή γραμμή υπολογίζεται ο αριθμός \(S=\text{ημ}\left(\tfrac{3\pi n}{50}+t\right)\). Στη γραμμή προστίθεται το εξόγκωμα</p>
<p>\[(20|S|+0{,}02)\;e^{-(x-4S)^2/|S|}\]</p>
<p>Όταν το \(S\) είναι θετικό, το βουνό βρίσκεται δεξιά, και όταν είναι αρνητικό, αριστερά. Όσο πλησιάζει στο μηδέν, το βουνό χαμηλώνει και στενεύει. Στις 100 γραμμές χωρούν τρεις πλήρεις περίοδοι του ημιτόνου. Κάτω από κάθε καμπύλη το σχέδιο γεμίζει με λευκό και έτσι κρύβει ό,τι βρίσκεται πίσω της.</p>
<p>Τέτοιο διάγραμμα λέγεται στα αγγλικά ridgeline plot. Το πιο γνωστό ίσως είναι στο εξώφυλλο του δίσκου <em>Unknown Pleasures</em> των Joy Division (1979), που δείχνει διαδοχικούς παλμούς από το πάλσαρ CP 1919.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a> (η εντολή <code>ListAnimate</code> του αρχικού κώδικα θέλει λίστα από καρέ· βάλαμε στη θέση της την <code>Animate</code>):</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">S[n_, t_] := Sin[n*3 Pi/50 + t]
Animate[
Show[
Table[
Plot[
100 - n + (20*Abs[S[n,t]] + .02)*Exp[-(x - 4*S[n, t])^2/Abs[S[n,t]]],
{x, -10, 10},
PlotStyle -&gt; Directive[Black, Thick], PlotRange -&gt; {{-7, 7}, {0, 100}},
Filling -&gt; Axis, FillingStyle -&gt; White, Axes -&gt; False, AspectRatio -&gt; Full,
ImageSize -&gt; {500, 750}],
{n, 1, 100, 1}]],
{t, .001, 2 Pi + .001, (2 Pi + .001)/30}, AnimationRunning-&gt;False]</pre>
```
Evidence: Code set as preformatted text. Changes in the code: ListAnimate[ → Animate[. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## 93 — Τυχαίες κορυφές σε 101 γραμμές: Άθροισμα καμπυλών Gauss με κώδικα Mathematica
OLD:
```
Mια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο.<br />
```
NEW:
```
<p>Εκατόν μία κυματιστές γραμμές στοιβάζονται η μία πάνω στην άλλη. Οι κορυφές τους μένουν στις ίδιες οριζόντιες θέσεις, αλλά δυναμώνουν και σβήνουν, και η έντασή τους ταξιδεύει προς τα πάνω.</p>
```
Evidence: Tagline of the source blog, repeated in all posts of the series, replaced by what the picture shows. Code read: «m/100 + t» uses m, never defined, while {n, 0, 100, 1} is the outer iterator and n is also the inner one; the bracket after {x,-10,110} closes Plot before its options. After the four changes all brackets balance (counted by te1C_build.py). T = sum over k of exp(-(k-R-m/100-t)^2/.01) has period 1 in t; 15 frames = t 0..14/15. Lines m=0..100 = 101; centres 100 R[n], R in [0,1].

OLD:
```
src="http://25.media.tumblr.com/tumblr_m5mzo8xVvE1qfjvexo1_500.gif" alt="▪ Όμορφα μοτίβα - 6"/>
```
NEW:
```
src="https://64.media.tumblr.com/tumblr_m5mzo8xVvE1qfjvexo1_500.gif" alt="Πυκνές κυματιστές γραμμές η μία πάνω από την άλλη με κορυφές σε σταθερές θέσεις"/>
```
Evidence: https address answers 200 image/gif (te1C_get.py); descriptive alt.

OLD:
```
<a href="http://www.wolfram.com/mathematica/">Mathematica</a> code:<br />
<div>
R[n_] := (SeedRandom[n]; RandomReal[])<br />
G[A_, s_, c_, T_, x_] := A*T*Exp[-(x - c)^2/s]<br />
ListAnimate[<br />
Show[<br />
Table[<br />
Plot[<br />
100 - n + <br />
Sum[G[2, 8, 100*R[n], <br />
Sum[G[1, .01, k - R[2 n], 1, m/100 + t], <br />
{k, -3, 3, 1}], <br />
x],<br />
{n, 1, 50, 1}], <br />
{x, -10, 110}],<br />
PlotStyle -&gt; Directive[Black], PlotRange -&gt; {{-10, 105}, {0, 100.5}},<br />
Filling -&gt; Axis, FillingStyle -&gt; White, Axes -&gt; False, AspectRatio -&gt; Full, <br />
ImageSize -&gt; {500, 700}],<br />
{n, 0, 100, 1}]],<br />
{t, 0, 14/15, 1/15}, AnimationRunning-&gt;False]
```
NEW:
```
<div><p>Κάθε γραμμή είναι το άθροισμα 50 <strong>καμπυλών Gauss</strong>, δηλαδή όρων της μορφής \(A\,e^{-(x-c)^2/8}\). Οι θέσεις \(c\) επιλέγονται τυχαία από το 0 ως το 100 και είναι κοινές για όλες τις γραμμές. Το ύψος \(A\) αλλάζει από γραμμή σε γραμμή: κάθε κορυφή ανάβει για λίγο, σε δική της τυχαία στιγμή, και αυτό επαναλαμβάνεται με περίοδο 1 ως προς τον χρόνο \(t\).</p>
<p>Τα 15 καρέ καλύπτουν ακριβώς μία περίοδο, από \(t=0\) ως \(t=\tfrac{14}{15}\), γι’ αυτό η κίνηση ξαναρχίζει χωρίς άλμα. Η εντολή <code>SeedRandom[n]</code> φροντίζει να βγαίνουν κάθε φορά οι ίδιοι «τυχαίοι» αριθμοί, αλλιώς οι κορυφές θα χοροπηδούσαν από καρέ σε καρέ.</p>
<p>Η κινούμενη εικόνα προέρχεται από το ιστολόγιο <a href="https://intothecontinuum.tumblr.com/" target="_blank" rel="noopener">Into the Continuum</a>, που περιγράφεται ως «μια προοπτική για τα μαθηματικά, το μοτίβο και το αφηρημένο». Ο κώδικας σε <a href="https://www.wolfram.com/mathematica/" target="_blank" rel="noopener">Mathematica</a> (διορθωμένος: στον αρχικό το <code>m</code>, που αριθμεί τις γραμμές, δεν οριζόταν, υπήρχε μία αγκύλη σε λάθος θέση και <code>ListAnimate</code> αντί για <code>Animate</code>):</p>
<pre style="overflow-x:auto;font-size:14px;line-height:1.5;text-align:left;">R[n_] := (SeedRandom[n]; RandomReal[])
G[A_, s_, c_, T_, x_] := A*T*Exp[-(x - c)^2/s]
Animate[
Show[
Table[
Plot[
100 - m +
Sum[G[2, 8, 100*R[n],
Sum[G[1, .01, k - R[2 n], 1, m/100 + t],
{k, -3, 3, 1}],
x],
{n, 1, 50, 1}],
{x, -10, 110},
PlotStyle -&gt; Directive[Black], PlotRange -&gt; {{-10, 105}, {0, 100.5}},
Filling -&gt; Axis, FillingStyle -&gt; White, Axes -&gt; False, AspectRatio -&gt; Full,
ImageSize -&gt; {500, 700}],
{m, 0, 100, 1}]],
{t, 0, 14/15, 1/15}, AnimationRunning-&gt;False]</pre>
```
Evidence: Code set as preformatted text. Changes in the code: ListAnimate[ → Animate[; 100 - n + → 100 - m +; {x, -10, 110}], → {x, -10, 110},; {n, 0, 100, 1} → {m, 0, 100, 1}. Reading of the code and numbers: see the first edit. Source blog: https://intothecontinuum.tumblr.com/ , description «a perspective on mathematics, the pattern, and the abstract».

## DUP te1#80 te1#88
Keep te1#80 (3100858383921675485, «Όμορφα μοτίβα - 10»), delete te1#88 (7549989784650650142, «Όμορφα μοτίβα - 21»). Same GIF (md5 9b6f9ad7, tumblr_m2teeig8TL1qfjvexo1) and the same code; no reader comments in either; #80 is the older one. Nothing to move.

## DUP te1#85 blog:1464087948755721241
Keep te1#85 (1198984046486862550, «Όμορφα μοτίβα - 17»), delete the blog post 1464087948755721241 (https://www.eisatopon.gr/2012/06/2_23.html, titled «Όμορφα μοτίβα - 2», not in this label, live: HTTP 200). Same GIF tumblr_lup83bVD1v1qfjvexo1 and the same code. It has no reader comments (comments feed totalResults 0).

## TITLE 73: Ομόκεντροι κύκλοι που μεγαλώνουν γύρω από 11 κέντρα, με κώδικα Mathematica
## TITLE 74: Αστεροειδές πολύγωνο με 401 κορυφές: Πώς σχηματίζεται το μοτίβο μουαρέ
## TITLE 75: Πεντάγωνα που στρίβουν σε σπείρες: Μια τεθλασμένη γραμμή με κώδικα Mathematica
## TITLE 76: Μοτίβο μουαρέ από πέντε οικογένειες ομόκεντρων κύκλων που απομακρύνονται
## TITLE 77: Ασπρόμαυρη σπείρα που στριφογυρίζει: Κινούμενη εικόνα με γεωμετρικό μοτίβο
## TITLE 78: Ασπρόμαυρο αστέρι από ένα πολύγωνο 100 κορυφών: Το μοτίβο αλλάζει με τη γωνία
## TITLE 79: Επτά σπείρες σε ασπρόμαυρη σκακιέρα από δύο πολύγωνα, με κώδικα Mathematica
## TITLE 80: Η καμπύλη της κάνναβης σε πολικές συντεταγμένες: Ένα φύλλο με επτά φυλλάρια
## TITLE 81: Ασπρόμαυρες σφήνες που τρεμοπαίζουν: Οφθαλμαπάτη με μόνο τρία καρέ
## TITLE 82: Τυχαίος περίπατος μέσα σε κύκλο: Πόσα βήματα χρειάζονται ως την έξοδο;
## TITLE 83: Ομόκεντροι κύκλοι που γίνονται ψηφιδωτό: Ένα παράδειγμα αναδίπλωσης (aliasing)
## TITLE 84: Τέσσερις σπείρες από ευθύγραμμα τμήματα: Μεγέθυνση που δεν τελειώνει ποτέ
## TITLE 85: Κύκλοι με κέντρα πάνω σε κύκλο: Πώς σχηματίζεται ο δακτύλιος, με κώδικα
## TITLE 86: Στριμμένο πλέγμα μέσα σε τετράγωνο με κοίλες πλευρές: Κινούμενη εικόνα
## TITLE 87: Πώς ο λογάριθμος μετατρέπει ευθείες σε σπείρες: 24 χρωματιστές λογαριθμικές σπείρες
## TITLE 88: Φύλλο με επτά φυλλάρια από πολική εξίσωση: Η καμπύλη της κάνναβης σε κίνηση
## TITLE 89: Λογαριθμικός μετασχηματισμός ενός ψηφιδωτού: Μοτίβο με τριπλή συμμετρία
## TITLE 90: Οκταγωνική σπείρα: Μια τεθλασμένη γραμμή που βυθίζεται προς το κέντρο
## TITLE 91: Σπείρα με βήμα ενός ακτινίου: Μια τεθλασμένη γραμμή με κώδικα Mathematica
## TITLE 92: Κύματα από καμπύλες Gauss σε κίνηση: Το σχέδιο κορυφογραμμών σε Mathematica
## TITLE 93: Τυχαίες κορυφές σε 101 γραμμές: Άθροισμα καμπυλών Gauss με κώδικα Mathematica

## UNVERIFIED
- 77, 86: creator not found. Searched the two file names (tumblr_m3osooJFkz1qkwf5qo1, tumblr_ltyx8hJaDN1qkwf5qo1) with WebSearch; no signature in any frame. The suffix qkwf5q differs from the qfjvex of the other files, so they are not credited to Into the Continuum.
- The individual Tumblr posts could not be opened (HTTP 429), so the credit goes to the blog as a whole. The page smtsjhr.com (description «Sumit Sijher…») links to the blog and the photobucket account of 74 and 76 is «sumitsijher», but no page states that he is the author; his name is not used.

## NOTES
- All 22 GIF addresses (21 posts, 82 has three files) answer 200, all frames were looked at. No dead links.
- 90: the original code has {p, .5, .47, .01}, a positive step with decreasing limits; it was left as it is because we have no Mathematica to test it.
- 80, 85, 92, 93: errors in the published code were corrected and said so in the text. The corrected code was read and bracket-checked, not run in Mathematica.
- 73, 90: GIF colours are the inverse of what the code gives; said in the text.
- 81 (3 frames), 74 (3 frames), 78 and 91 flicker strongly; a warning for photosensitive readers could be considered by the owner.

## DESC
- 73: Κινούμενη εικόνα με 11 οικογένειες ομόκεντρων κύκλων που μεγαλώνουν ασταμάτητα, η εξήγηση του βρόχου και ο κώδικας Mathematica.
- 74: Μια τεθλασμένη με 401 χορδές ενός κύκλου, σχεδόν διαμέτρους, γεννά μοτίβο μουαρέ. Με υπολογισμό της γωνίας και κώδικα Mathematica.
- 75: Μια τεθλασμένη γραμμή που μικραίνει κατά 1% σε κάθε βήμα σχηματίζει στριμμένα πεντάγωνα και σπείρες, με εξήγηση και κώδικα Mathematica.
- 76: Πέντε όμοιες οικογένειες ομόκεντρων κύκλων απομακρύνονται και ξανασμίγουν, δημιουργώντας μοτίβα μουαρέ. Με κώδικα Mathematica.
- 77: Κινούμενη εικόνα 35 καρέ με ασπρόμαυρες λωρίδες σε σπείρες που στενεύουν προς το κέντρο, και τι προκαλεί την αίσθηση περιστροφής.
- 78: Ένα αυτοτεμνόμενο πολύγωνο με 100 κορυφές σε κύκλο δίνει ασπρόμαυρα μοτίβα γύρω από έναν μαύρο δίσκο. Εξήγηση και κώδικας Mathematica.
- 79: Δύο πολύγωνα με εκατοντάδες κορυφές σε σπείρα συνθέτουν μια ασπρόμαυρη σκακιέρα με επτά βραχίονες. Εξήγηση και κώδικας Mathematica.
- 80: Η πολική εξίσωση που σχεδιάζει φύλλο με επτά φυλλάρια, γιατί δεν είναι οκτώ, και ο κώδικας Mathematica της κινούμενης εικόνας.
- 81: Κινούμενη εικόνα με σχεδόν οριζόντιες ευθείες που τέμνονται και σχηματίζουν ασπρόμαυρες σφήνες γύρω από μια ακίνητη μαύρη λωρίδα.
- 82: Τρεις κινούμενες εικόνες τυχαίου περιπάτου από το κέντρο ενός δίσκου ως την περιφέρεια, και πόσα βήματα χρειάζονται κατά μέσο όρο.
- 83: Η συνάρτηση ημ(100|z|ⁿ) δίνει ομόκεντρους κύκλους, αλλά η αραιή δειγματοληψία δείχνει ψηφιδωτό. Εξήγηση και κώδικας Mathematica.
- 84: Μια τεθλασμένη με 2000 τμήματα γράφει τέσσερις λογαριθμικές σπείρες, και η μεγέθυνση κατά 2,3 ξαναδίνει το ίδιο σχήμα. Με κώδικα Mathematica.
- 85: 23 ίσοι κύκλοι με κέντρα πάνω σε μικρότερο κύκλο μεγαλώνουν και σχηματίζουν δακτύλιο. Υπολογισμός των ορίων του και κώδικας Mathematica.
- 86: Κινούμενη εικόνα με ένα πλέγμα που στρίβεται γύρω από το κέντρο: πώς μια στροφή που αλλάζει με την απόσταση λυγίζει τις ευθείες.
- 87: Παράλληλες ευθείες γίνονται 24 λογαριθμικές σπείρες με τον μιγαδικό λογάριθμο. Γιατί το σχέδιο κλείνει σωστά και ο κώδικας Mathematica.
- 88: Κινούμενη εικόνα της πολικής καμπύλης που μοιάζει με φύλλο κάνναβης, με τον κώδικα Mathematica (ίδια εικόνα με την ανάρτηση 80).
- 89: Ένα περιοδικό ψηφιδωτό τυλίγεται γύρω από ένα σημείο με μιγαδικό λογάριθμο και αποκτά τριπλή συμμετρία. Εξήγηση και κώδικας Mathematica.
- 90: Μια τεθλασμένη με στροφή 45° και σμίκρυνση 1,3% σε κάθε βήμα γράφει οκταγωνική σπείρα. Εξήγηση της μεγέθυνσης και κώδικας Mathematica.
- 91: Μια τεθλασμένη με στροφή περίπου ενός ακτινίου σε κάθε βήμα γράφει σπείρα, και το 44/7 εξηγεί πότε σχεδόν επαναλαμβάνεται.
- 92: Εκατό καμπύλες Gauss, η μία μπροστά από την άλλη, σχηματίζουν βουνά που μετακινούνται. Οι τύποι, το εξώφυλλο που θυμίζουν και ο κώδικας.
- 93: Κάθε γραμμή είναι άθροισμα 50 καμπυλών Gauss σε τυχαίες θέσεις που δυναμώνουν και σβήνουν. Εξήγηση και διορθωμένος κώδικας Mathematica.
