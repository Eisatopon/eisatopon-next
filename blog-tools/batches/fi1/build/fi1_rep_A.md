## 0 — Χρυσή τομή σε ορθογώνιο 1×2 και 1×3: Ο λόγος του μπλε προς το κόκκινο τμήμα
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p><strong>Γιατί.</strong> Παίρνουμε τετράγωνα πλευράς 1. Η μπλε γραμμή περνά από το κέντρο του κύκλου, άρα κάθε κόκκινο τμήμα είναι η ακτίνα μείον το μισό μπλε.</p>
<p>Στο ορθογώνιο \(1\times2\) η ακτίνα είναι \(\frac{\sqrt5}{2}\) και το μπλε τμήμα 1:</p>
\[\frac{1}{\frac{\sqrt5}{2}-\frac12}=\frac{2}{\sqrt5-1}=\frac{1+\sqrt5}{2}=\varphi.\]
<p>Στο ορθογώνιο \(1\times3\) η ακτίνα είναι \(\frac{\sqrt{10}}{2}\) και το μπλε τμήμα \(\sqrt2\):</p>
\[\frac{\sqrt2}{\frac{\sqrt{10}}{2}-\frac{\sqrt2}{2}}=\frac{2}{\sqrt5-1}=\varphi.\]
</div>
</article>
```
Evidence: script: και οι δύο λόγοι = φ με 30 ψηφία· σελίδα cut-the-knot ανοιχτή, αποδίδει το θέμα στον Tran Quang Hung

## 2 — Το 75 ως άθροισμα δυνάμεων του χρυσού αριθμού φ και αριθμοί Lucas
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>\(\varphi=\dfrac{1+\sqrt5}{2}\approx1{,}618\) είναι η χρυσή τομή.</p>
<p>Κάθε παρένθεση είναι ακέραιος, και μάλιστα αριθμός Lucas (1, 3, 4, 7, 11, 18, 29, 47, …):</p>
\[\begin{aligned}
\varphi^2+\varphi^{-2}&=3,&\varphi^4+\varphi^{-4}&=7,\\
\varphi^6+\varphi^{-6}&=18,&\varphi^8+\varphi^{-8}&=47.
\end{aligned}\]
<p>Κάθε ισότητα προκύπτει από τις προηγούμενες: \(\varphi^2+\varphi^{-2}=(\varphi-\varphi^{-1})^2+2=1+2=3\) και \(\varphi^4+\varphi^{-4}=3^2-2=7\). Το άθροισμα είναι \(47+18+7+3=75\), όσος και ο αριθμός της ημέρας: η 15η Μαρτίου ενός δίσεκτου έτους είναι η \(31+29+15=75\)η.</p>
</div>
</article>
```
Evidence: script: άθροισμα = 75.0, αριθμοί Lucas 3, 7, 18, 47· 31+29+15=75

## 2 — Το 75 ως άθροισμα δυνάμεων του χρυσού αριθμού φ και αριθμοί Lucas
OLD:
```
<p style="text-align: left;"><span style="font-size: x-large;">&nbsp;$75= (φ^8 +φ^{-8}) +(φ^6 +φ^{-6})+$</span></p><p style="text-align: right;"><span style="font-size: x-large;">$+ (φ^4 +φ^{-4}) +(φ^2 +φ^{-2})$</span>&nbsp;</p>
```
NEW:
```
\[\begin{aligned}75={}&(\varphi^8+\varphi^{-8})+(\varphi^6+\varphi^{-6})\\&+(\varphi^4+\varphi^{-4})+(\varphi^2+\varphi^{-2})\end{aligned}\]
```
Evidence: ίδια ισότητα (script: 75,0) σε aligned, γιατί έβγαινε από την οθόνη των 390 px

## 3 — Απόδειξη του τύπου του Binet για τους αριθμούς Fibonacci με δυνάμεις του φ
OLD:
```
>Derivation of Binet's Formula</a>
```
NEW:
```
 rel="noopener">Πηγή: Art of Problem Solving, Binet’s Formula (στα αγγλικά)</a>
```
Evidence: ο σύνδεσμος δίνει 403 (όχι νεκρός)· μόνο εξελληνισμός του κειμένου

## 3 — Απόδειξη του τύπου του Binet για τους αριθμούς Fibonacci με δυνάμεις του φ
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<h3 style="font-size:20px;">Απόδειξη του τύπου του Binet</h3>
<p>Έστω \(\varphi=\frac{1+\sqrt5}{2}\) και \(F_0=0,\ F_1=1,\ F_{n+1}=F_n+F_{n-1}\). Οι αριθμοί \(\varphi\) και \(1-\varphi\) είναι οι ρίζες της \(x^2=x+1\). Για κάθε ρίζα \(x\) ισχύει \(x^n=F_nx+F_{n-1}\) για \(n\ge1\): αν ισχύει για τον \(n\), τότε</p>
\[\begin{aligned}x^{n+1}&=F_nx^2+F_{n-1}x\\&=(F_n+F_{n-1})x+F_n\\&=F_{n+1}x+F_n.\end{aligned}\]
<p>Γράφουμε τη σχέση για τις δύο ρίζες και αφαιρούμε τη δεύτερη από την πρώτη:</p>
\[\begin{aligned}
\varphi^n&=F_n\varphi+F_{n-1}\\
(1-\varphi)^n&=F_n(1-\varphi)+F_{n-1}\\
\varphi^n-(1-\varphi)^n&=F_n(2\varphi-1)
\end{aligned}\]
<p>Επειδή \(2\varphi-1=\sqrt5\), προκύπτει ο τύπος του Binet:</p>
\[F_n=\frac{\varphi^n-(1-\varphi)^n}{\sqrt5}.\]
</div>
</article>
```
Evidence: script: ο τύπος δίνει 0,1,1,2,3,5,8,13 και φⁿ=Fₙφ+Fₙ₋₁ για n=1…19· η εικόνα 3_0 μεταγράφηκε

## 5 — Αριθμοί Fibonacci: Από την ινδική ποίηση στον κλειστό τύπο του Binet
OLD:
```
<p data-end="716" data-start="411" style="text-align: justify;">📜 <strong data-end="426" data-start="414">Ιστορικά</strong>, οι αριθμοί αυτοί εμφανίζονται σε έργο του Ινδού λόγιου <strong data-end="495" data-start="483">Πινγκάλα</strong> γύρω στο <strong data-end="517" data-start="505">200 π.Χ.</strong>, στο πλαίσιο μελέτης των ρυθμικών μοτίβων στη σανσκριτική ποίηση. Οι Ινδοί μαθηματικοί τους μελέτησαν σε σχέση με τη δυαδική απαρίθμηση και την αναδρομή, πολύ πριν εμφανιστούν στα ευρωπαϊκά κείμενα.
```
NEW:
```
<p style="text-align: justify;"><strong>Ιστορικά</strong>, οι αριθμοί αυτοί συνδέονται ήδη με το έργο του Ινδού λόγιου <strong>Πινγκάλα</strong> (γύρω στο 200 π.Χ. ή νωρίτερα), ο οποίος μελέτησε τα ρυθμικά μοτίβα της σανσκριτικής ποίησης: με πόσους τρόπους γεμίζει ένας στίχος με βραχείες και μακρές συλλαβές. Σαφέστερα περιγράφει την ακολουθία ο Βιραχάνκα, γύρω στο 700 μ.Χ. Στη δυτική Ευρώπη τη γνώρισε ο Φιμπονάτσι με το βιβλίο του Liber Abaci (1202).
```
Evidence: Wikipedia «Fibonacci sequence» και «Pingala» (ανοιχτές): Pingala 200 π.Χ. ή νωρίτερα, Virahanka c. 700, Liber Abaci 1202

## 5 — Αριθμοί Fibonacci: Από την ινδική ποίηση στον κλειστό τύπο του Binet
OLD:
```
<p data-end="827" data-start="771">Οι αριθμοί Φιμπονάτσι <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>F</mi><mi>n</mi></msub></mrow><annotation encoding="application/x-tex">F_n</annotation></semantics></math></span></span>&nbsp;ορίζονται αναδρομικά ως:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>F</mi><mn>0</mn></msub><mo>=</mo><mn>0</mn><mo separator="true">,</mo><mspace width="1em"></mspace><msub><mi>F</mi><mn>1</mn></msub><mo>=</mo><mn>1</mn><mo separator="true">,</mo><mspace width="1em"></mspace><msub><mi>F</mi><mi>n</mi></msub><mo>=</mo><msub><mi>F</mi><mrow><mi>n</mi><mo>−</mo><mn>1</mn></mrow></msub><mo>+</mo><msub><mi>F</mi><mrow><mi>n</mi><mo>−</mo><mn>2</mn></mrow></msub><mtext>&nbsp;για&nbsp;</mtext><mi>n</mi><mo>≥</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">F_0 = 0,\quad F_1 = 1,\quad F_n = F_{n-1} + F_{n-2} \text{ για } n \geq 2</annotation></semantics></math></span></span></span><p data-end="994" data-start="909">Όμως, υπάρχει και <strong data-end="962" data-start="927">μη αναδρομική (κλειστή) έκφραση</strong>, γνωστή ως <strong data-end="993" data-start="974">τύπος του Binet</strong>:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>F</mi><mi>n</mi></msub><mo>=</mo><mfrac><mrow><msup><mi>φ</mi><mi>n</mi></msup><mo>−</mo><msup><mi>ψ</mi><mi>n</mi></msup></mrow><msqrt><mn>5</mn></msqrt></mfrac></mrow><annotation encoding="application/x-tex">F_n = \frac{\varphi^n - \psi^n}{\sqrt{5}}&nbsp;</annotation></semantics></math></span></span></span>όπου:<ul data-end="1176" data-start="1051">
<li data-end="1114" data-start="1051">
<p data-end="1114" data-start="1053"><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>φ</mi><mo>=</mo><mfrac><mrow><mn>1</mn><mo>+</mo><msqrt><mn>5</mn></msqrt></mrow><mn>2</mn></mfrac></mrow><annotation encoding="application/x-tex">\varphi = \frac{1 + \sqrt{5}}{2}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="mfrac"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist"><span class="sizing reset-size6 size3 mtight"><span class="mord mtight"><span class="mord sqrt mtight"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span><span class="mclose nulldelimiter"></span></span></span></span></span> είναι η <strong data-end="1114" data-start="1100">Χρυσή Τομή</strong></p>
</li>
<li data-end="1176" data-start="1115">
<p data-end="1176" data-start="1117"><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ψ</mi><mo>=</mo><mfrac><mrow><mn>1</mn><mo>−</mo><msqrt><mn>5</mn></msqrt></mrow><mn>2</mn></mfrac></mrow><annotation encoding="application/x-tex">\psi = \frac{1 - \sqrt{5}}{2}</annotation></semantics></math></span></span>&nbsp;είναι η <strong data-end="1172" data-start="1161">συζυγής</strong> της</p>
</li>
</ul>
```
NEW:
```
<p>Οι αριθμοί Φιμπονάτσι \(F_n\) ορίζονται αναδρομικά ως:</p>
\[F_0=0,\qquad F_1=1,\]
\[F_n=F_{n-1}+F_{n-2}\ \text{ για } n\ge2.\]
<p>Όμως υπάρχει και <strong>μη αναδρομική (κλειστή) έκφραση</strong>, γνωστή ως <strong>τύπος του Binet</strong>:</p>
\[F_n=\frac{\varphi^n-\psi^n}{\sqrt5}\]
<p>όπου:</p>
<ul>
<li>\(\varphi=\dfrac{1+\sqrt5}{2}\) είναι η <strong>χρυσή τομή</strong></li>
<li>\(\psi=\dfrac{1-\sqrt5}{2}\) είναι η <strong>συζυγής</strong> της</li>
</ul>
```
Evidence: script: ο τύπος δίνει 0,1,1,2,3,5,8,13· αφαιρέθηκαν τα διπλά κατάλοιπα KaTeX/MathML

## 5 — Αριθμοί Fibonacci: Από την ινδική ποίηση στον κλειστό τύπο του Binet
OLD:
```
ριζικούς και άρρητους αριθμούς
```
NEW:
```
δυνάμεις άρρητων αριθμών
```
Evidence: γλωσσική διόρθωση («ριζικοί αριθμοί» δεν υπάρχει)

## 7 — Τετράγωνα που διπλώνουν σε χρυσό ορθογώνιο και σπείρα: Κινούμενη εικόνα
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Στην κινούμενη εικόνα τα τετράγωνα μικραίνουν σταθερά: η πλευρά του καθενός είναι \(\varphi\) φορές μικρότερη από την πλευρά του προηγούμενου. Καθώς στρέφονται γύρω από τις κοινές κορυφές τους, κουμπώνουν μεταξύ τους και γεμίζουν ένα χρυσό ορθογώνιο, ενώ η διαγώνια γραμμή τους λυγίζει και γίνεται σπείρα.</p>
<p>Ο λόγος προκύπτει από τη σχέση που γράφει η εικόνα, με \(a>b>0\):</p>
\[\frac{a+b}{a}=\frac ab=\varphi.\]
<p>Αν \(x=\frac ab\), τότε \(1+\frac1x=x\), δηλαδή \(x^2=x+1\). Η θετική ρίζα είναι \(\varphi=\frac{1+\sqrt5}{2}\approx1{,}61803\).</p>
</div>
</article>
```
Evidence: κοίταξα 8 από τα 118 καρέ του GIF· πλευρές 103 και 63 px, λόγος 1,63

## 8 — Η χρυσή τομή στο σύμβολο Γιν και Γιανγκ: Τα μήκη φ και 1/φ με απόδειξη
OLD:
```
<div>Απόδειξη</div>
```
NEW:
```
<div>Στον μεγάλο κύκλο ακτίνας 1 τα δύο μικρά κυκλικά τόξα έχουν ακτίνα \(\frac12\). Το ευθύγραμμο τμήμα από το αριστερό άκρο \(B\) προς το κέντρο του πάνω τόξου έχει μήκος \(\varphi^{-1}\) ως το τόξο, ενώ το τμήμα που περνά από το κέντρο του κάτω τόξου και φτάνει ως το απέναντι σημείο του έχει μήκος \(\varphi\).</div><div><strong>Απόδειξη</strong></div>
```
Evidence: σχήματα 8_0 και 8_1· script: √(1+1/4)=1,11803, ±1/2 δίνει φ και 1/φ

## 9 — Αστέρι και έξι κανονικά πεντάγωνα: Πώς το αστέρι κόβει τις πλευρές σε χρυσή τομή
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on image.</div>
```
NEW:
```
<div style="margin:18px 0;">
<p>Ανακλούμε ένα κανονικό πεντάγωνο \(ABCDE\) ως προς κάθε πλευρά του. Παίρνουμε έτσι πέντε νέα ίσα πεντάγωνα γύρω από το αρχικό. Ενώνουμε ανά δύο, παραλείποντας κάθε φορά μία, αντίστοιχες κορυφές των νέων πενταγώνων (στο σχήμα \(X, Y, Z, T,\dots\)) και σχηματίζεται το κόκκινο αστέρι.</p>
<p>Το αστέρι κόβει τις πλευρές του αρχικού πενταγώνου σε χρυσή τομή. Στην πλευρά \(AB\), για παράδειγμα, είναι</p>
\[\frac{SB}{AS}=\varphi=\frac{1+\sqrt5}{2}.\]
<p>Το σχήμα ανάρτησε ο Tran Quang Hung. Με κλικ στην εικόνα ανοίγει η σελίδα του cut-the-knot, στα αγγλικά, που έχει και διαδραστική κατασκευή GeoGebra.</p>
</div>
```
Evidence: script: ανάκλαση πενταγώνου, λόγος τομής 0,6180339887· κείμενο της σελίδας cut-the-knot ανοιχτό

## 12 — Οι ακέραιοι 1, 3, 4, 7, 11, 18 από δυνάμεις του φ: Η χρυσή σκάλα των αριθμών Lucas
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p><strong>Η χρυσή σκάλα:</strong> μια εναλλασσόμενη αρμονία του \(\varphi=\frac{1+\sqrt5}{2}\).</p>
\[\begin{aligned}
1&=\varphi^1-\varphi^{-1},&3&=\varphi^2+\varphi^{-2},\\
4&=\varphi^3-\varphi^{-3},&7&=\varphi^4+\varphi^{-4},\\
11&=\varphi^5-\varphi^{-5},&18&=\varphi^6+\varphi^{-6}.
\end{aligned}\]
<p><strong>Γιατί βγαίνουν ακέραιοι.</strong> Οι αριθμοί \(\varphi\) και \(\psi=-\frac1\varphi\) είναι οι ρίζες της \(x^2=x+1\). Άρα τα αθροίσματα</p>
\[L_n=\varphi^n+\psi^n=\varphi^n+(-1)^n\varphi^{-n}\]
<p>ικανοποιούν τη σχέση \(L_{n+1}=L_n+L_{n-1}\). Επειδή \(L_1=1\) και \(L_2=3\), όλοι οι επόμενοι όροι είναι ακέραιοι: 4, 7, 11, 18, 29, 47, … Πρόκειται για τους αριθμούς Lucas.</p>
</div>
</article>
```
Evidence: script: φⁿ+(−1)ⁿφ⁻ⁿ = 1,3,4,7,11,18,29,47 για n=1…8

## 13 — Χρυσό τμήμα: Πώς η αναλογία A/B = B/(A+B) δίνει τον αριθμό φ
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p><strong>Το χρυσό τμήμα.</strong> Χωρίζουμε ένα τμήμα σε δύο μέρη \(A\lt B\), ώστε το \(A\) να έχει προς το \(B\) τον ίδιο λόγο που έχει το \(B\) προς το όλο \(A+B\):</p>
\[\frac AB=\frac{B}{A+B}\]
<p>Πολλαπλασιάζουμε χιαστί:</p>
\[A(A+B)=B^2,\quad\text{δηλαδή}\quad A^2+AB=B^2.\]
<p>Για την απλούστερη περίπτωση θέτουμε \(A=1\). Τότε \(1+B=B^2\), δηλαδή \(B^2-B-1=0\), με ρίζες</p>
\[B=\frac{1\pm\sqrt5}{2}.\]
<p>Το \(B\) είναι μήκος, άρα κρατάμε τη θετική ρίζα \(B=\frac{1+\sqrt5}{2}=\varphi\approx1{,}618\).</p>
<p>Στη δεύτερη γραμμή της εικόνας λείπει ο εκθέτης: το σωστό είναι \(A(A+B)=B^2\), όπως γράφεται εδώ.</p>
</div>
</article>
```
Evidence: εικόνα 13_0 μεταγράφηκε· ρίζες ελεγμένες, η γραμμή «A(A+B)=B» της εικόνας είναι τυπογραφικό λάθος

## 14 — Υπολογισμός του συν144° με τη χρυσή τομή φ: Απόδειξη χωρίς κομπιουτεράκι
OLD:
```
<a href="https://proofwiki.org/wiki/Cosine_of_144_Degrees">Cosine of 144 Degrees</a>
```
NEW:
```
<div style="margin:18px 0;">
\[\text{συν}144^\circ=-\frac{\varphi}{2}=-\frac{1+\sqrt5}{4}\approx-0{,}809\]
<p><strong>Απόδειξη.</strong> Είναι \(\text{συν}144^\circ=\text{συν}(180^\circ-36^\circ)=-\text{συν}36^\circ\). Μένει να δείξουμε ότι \(\text{συν}36^\circ=\frac\varphi2\).</p>
<p>Έστω \(\theta=36^\circ\) και \(x=2\,\text{συν}\theta\). Επειδή \(3\theta=180^\circ-2\theta\), ισχύει \(\text{συν}3\theta=-\text{συν}2\theta\). Με τους τύπους \(2\,\text{συν}2\theta=x^2-2\) και \(2\,\text{συν}3\theta=x^3-3x\) παίρνουμε</p>
\[x^3+x^2-3x-2=0\]
\[(x+2)(x^2-x-1)=0.\]
<p>Αφού \(x>0\), είναι \(x=\frac{1+\sqrt5}{2}=\varphi\).</p>
</div><a href="https://proofwiki.org/wiki/Cosine_of_144_Degrees">Πηγή: ProofWiki, Cosine of 144 Degrees (στα αγγλικά)</a>
```
Evidence: script: cos144°+φ/2=0· ανάπτυγμα (x+2)(x²−x−1) ελεγμένο· ProofWiki ανοιχτό, ίδια πρόταση

## 15 — Τι είναι το π; Σύντομο βίντεο του OpenLearn από τη σειρά Minute Maths
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Σύντομο βίντεο του OpenLearn, του καναλιού ελεύθερης μάθησης του Open University, με τίτλο «What is Pi?» (Τι είναι το π;). Ανήκει στη σειρά «Minute Maths», που παίζει ολόκληρη ως λίστα αναπαραγωγής στο ίδιο παράθυρο.</p>
<p>Το ερώτημα του τίτλου έχει απλή απάντηση: \(\pi\) είναι ο λόγος της περιφέρειας ενός κύκλου προς τη διάμετρό του,</p>
\[\pi=\frac{\text{περιφέρεια}}{\text{διάμετρος}}\approx3{,}14159,\]
<p>και είναι ο ίδιος για όλους τους κύκλους.</p>
</div>
</article>
```
Evidence: YouTube oEmbed: «What is Pi?», OpenLearn from The Open University, λίστα «Minute Maths»· το ίδιο το βίντεο δεν παρακολουθήθηκε

## 16 — Αποστήματα κανονικού εξαγώνου και πενταγώνου με κοινή πλευρά και ο αριθμός φ
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Το εξάγωνο και το πεντάγωνο έχουν κοινή πλευρά, που την παίρνουμε ίση με 1. Τότε:</p>
\[\frac{1}{a^2-b^2}=\varphi+2=\varphi\sqrt5\]
\[\frac{a^2}{b^2}=\frac{3\sqrt5}{\varphi^3}\]
<details style="margin:16px 0;"><summary>Απόδειξη</summary>
<p>Το απόστημα κανονικού πολυγώνου με \(\nu\) πλευρές μήκους 1 είναι \(\frac{1}{2\,\text{εφ}(180^\circ/\nu)}\). Άρα</p>
\[a^2=\frac34,\qquad b^2=\frac{1}{4\,\text{εφ}^2 36^\circ}=\frac{5+2\sqrt5}{20}.\]
<p>Αφαιρώντας, \(a^2-b^2=\frac{5-\sqrt5}{10}\), οπότε</p>
\[\begin{aligned}\frac{1}{a^2-b^2}&=\frac{10}{5-\sqrt5}=\frac{5+\sqrt5}{2}\\&=\varphi+2=\varphi\sqrt5.\end{aligned}\]
<p>Επειδή \(\varphi^3=2+\sqrt5\), είναι \(b^2=\frac{\varphi^3}{4\sqrt5}\) και \(\frac{a^2}{b^2}=\frac{3\sqrt5}{\varphi^3}\). Η δεύτερη σχέση ισχύει για κάθε μήκος πλευράς, η πρώτη μόνο για πλευρά 1.</p>
</details>
</div>
</article>
```
Evidence: script: και οι δύο σχέσεις μηδενίζονται με 30 ψηφία για πλευρά 1

## 17 — Από το ορθογώνιο τρίγωνο με πλευρές 1, √φ, φ στην τιμή του χρυσού αριθμού
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Στο σχήμα το ορθογώνιο τρίγωνο έχει κάθετες πλευρές \(1\) και \(\sqrt\varphi\) και υποτείνουσα \(\varphi\). Από το Πυθαγόρειο θεώρημα:</p>
\[\varphi^2=\left(\sqrt\varphi\right)^2+1^2\]
\[\varphi^2-\varphi-1=0\]
\[\varphi=\frac{1\pm\sqrt5}{2}\]
<p>Ο \(\varphi\) είναι μήκος, άρα θετικός, και κρατάμε το «+»:</p>
\[\varphi=\frac{1+\sqrt5}{2}\approx\frac{3{,}2361}{2}\approx1{,}618.\]
<p>Αυτή είναι η χρυσή τομή. Με άλλα λόγια, αν οι πλευρές \(1,\ \sqrt x,\ x\) με \(x>1\) σχηματίζουν ορθογώνιο τρίγωνο, τότε αναγκαστικά \(x=\varphi\).</p>
</div>
</article>
```
Evidence: εικόνα 17_0 μεταγράφηκε· script: φ²=φ+1

## 18 — Κατασκευή του χρυσού λόγου με τρεις κύκλους διαμέτρου 1 από τον B. E. Erlandsen
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p><strong>Γιατί.</strong> Βάζουμε \(A(0,0)\), \(B(0,1)\), \(C(2,0)\). Ο μεσαίος κύκλος έχει κέντρο \(K\left(1,\frac12\right)\), που είναι το μέσο της \(BC\). Άρα η \(BC\) περνά από το κέντρο, η \(DE\) είναι διάμετρος και \(BK=\frac{\sqrt5}{2}\). Επομένως \(BE=\frac{\sqrt5}{2}+\frac12\) και \(BD=\frac{\sqrt5}{2}-\frac12\).</p>
</div>
</article>
```
Evidence: script: συντεταγμένες, BE=1,618…, BD=0,618…· συμφωνεί με το σχήμα 18_0

## 19 — Έξι άπειρες σειρές με δυνάμεις του χρυσού αριθμού φ και οι αποδείξεις τους
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Για \(\varphi=\frac{1+\sqrt5}{2}\) ισχύουν:</p>
\[\frac{1}{\varphi^0}+\frac{3}{\varphi^1}+\frac{5}{\varphi^2}+\frac{7}{\varphi^3}+\cdots=\varphi^5\]
\[\frac{3}{\varphi^2}+\frac{5}{\varphi^4}+\frac{7}{\varphi^6}+\frac{9}{\varphi^8}+\cdots=\varphi^2\]
\[\frac{3}{\varphi^3}+\frac{5}{\varphi^5}+\frac{7}{\varphi^7}+\frac{9}{\varphi^9}+\cdots=\varphi\]
\[\frac{2}{\varphi^2}+\frac{4}{\varphi^4}+\frac{6}{\varphi^6}+\frac{8}{\varphi^8}+\cdots=2\]
\[\frac{1}{\varphi^1}+\frac{2}{\varphi^2}+\frac{3}{\varphi^3}+\frac{4}{\varphi^4}+\cdots=\varphi^3\]
\[\frac{1}{\varphi^0}+\frac{3}{\varphi^3}+\frac{5}{\varphi^6}+\frac{7}{\varphi^9}+\cdots=\varphi+\frac12\]
<details style="margin:16px 0;"><summary>Απόδειξη</summary>
<p>Για \(|x|\lt1\) ισχύουν οι γνωστές σειρές</p>
\[\sum_{n\ge1}nx^n=\frac{x}{(1-x)^2}\]
\[\sum_{n\ge0}(2n+1)x^n=\frac{1+x}{(1-x)^2}\]
<p>Χρησιμοποιούμε ότι \(1+\frac1\varphi=\varphi\), \(1-\frac1\varphi=\frac1{\varphi^2}\) και \(1-\frac1{\varphi^2}=\frac1\varphi\).</p>
<ul>
<li>1η, με \(x=\frac1\varphi\): \(\varphi\cdot\varphi^4=\varphi^5\).</li>
<li>2η, με \(x=\frac1{\varphi^2}\), χωρίς τον πρώτο όρο 1: \(\left(1+\frac1{\varphi^2}\right)\varphi^2-1=\varphi^2\).</li>
<li>3η: η 2η διαιρεμένη με \(\varphi\).</li>
<li>4η, με \(x=\frac1{\varphi^2}\): \(2\cdot\frac1{\varphi^2}\cdot\varphi^2=2\).</li>
<li>5η, με \(x=\frac1\varphi\): \(\frac1\varphi\cdot\varphi^4=\varphi^3\).</li>
<li>6η, με \(x=\frac1{\varphi^3}\): το κλάσμα γράφεται \(\frac{\varphi^3(\varphi^3+1)}{(\varphi^3-1)^2}\). Με \(\varphi^3=2\varphi+1\) γίνεται \(\frac{(2\varphi+1)(2\varphi+2)}{4\varphi^2}=\frac{2\varphi+1}{2}=\varphi+\frac12\).</li>
</ul>
</details>
</div>
</article>
```
Evidence: script (nsum, 30 ψηφία): και οι έξι σειρές επαληθεύονται· οι αποδείξεις ελέγχθηκαν με sympy

## 21 — Χρυσή τομή και μιγαδικοί αριθμοί: Μια πέμπτη δύναμη που ισούται με i
OLD:
```
<p>οπότε το αποτέλεσμα είναι απλώς:</p>
```
NEW:
```
<p>Συγκεκριμένα είναι \(\theta=18^\circ\), αφού</p>
<p style="text-align: center;">
\[\text{συν}18^\circ=\frac{\sqrt{2+\varphi}}{2},\qquad \text{ημ}18^\circ=\frac{1}{2\varphi},\]
</p>
<p>και \(5\cdot18^\circ=90^\circ\). Το αποτέλεσμα λοιπόν είναι απλώς:</p>
```
Evidence: script: ημ18°=1/(2φ), συν18°=√(2+φ)/2, η πέμπτη δύναμη δίνει i

## 21 — Χρυσή τομή και μιγαδικοί αριθμοί: Μια πέμπτη δύναμη που ισούται με i
OLD:
```
<p>Ο χρυσός λόγος εμφανίζεται στη γεωμετρία του κανονικού πενταγώνου, και η δύναμη 5 εδώ δεν είναι τυχαία. 
Η σύνδεση αυτή αποκαλύπτει πώς διαφορετικοί κλάδοι των μαθηματικών — άλγεβρα, γεωμετρία και μιγαδική ανάλυση — 
συναντιούνται σε μία ενιαία δομή.</p>

<p><strong>Τα μαθηματικά δεν είναι απλώς υπολογισμοί. Είναι συμμετρία.</strong></p>
```
NEW:
```
<p>Ο χρυσός λόγος εμφανίζεται στη γεωμετρία του κανονικού πενταγώνου, και η δύναμη 5 εδώ δεν είναι τυχαία: οι πέντε λύσεις της εξίσωσης \(z^5=i\) είναι κορυφές ενός κανονικού πενταγώνου στον μοναδιαίο κύκλο, και ο αριθμός της ταυτότητας είναι μία από αυτές.</p>
```
Evidence: μαθηματικά ακριβές (ρίζες z⁵=i)· αφαιρέθηκε τυποποιημένο κλείσιμο AI

## 22 — Η χρυσή αναλογία σε επτά φυτά: Φωτογραφίες με λόγους τμημάτων
OLD:
```
Potentilla reptans</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$φ = \frac{AC}{ BC} = 1,61803$
```
NEW:
```
Potentilla reptans</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$\frac{AC}{ BC} \approx 1{,}6$
```
Evidence: μέτρηση των άκρων των γραμμών στη φωτογραφία: 1,59 / 1,54 / 1,64 / 1,53 / 1,68 αντίστοιχα για Potentilla, Eruca, Ophrys, Solenopsis, Hedera

## 22 — Η χρυσή αναλογία σε επτά φυτά: Φωτογραφίες με λόγους τμημάτων
OLD:
```
Eruca sativa</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$φ = \frac{AB}{ BC} = 1,61803$
```
NEW:
```
Eruca sativa</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$\frac{AB}{ BC} \approx 1{,}5$
```
Evidence: μέτρηση των άκρων των γραμμών στη φωτογραφία: 1,59 / 1,54 / 1,64 / 1,53 / 1,68 αντίστοιχα για Potentilla, Eruca, Ophrys, Solenopsis, Hedera

## 22 — Η χρυσή αναλογία σε επτά φυτά: Φωτογραφίες με λόγους τμημάτων
OLD:
```
Ophrys speculum</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$φ = \frac{AB}{ BC} = 1,61803$
```
NEW:
```
Ophrys speculum</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$\frac{AB}{ BC} \approx 1{,}6$
```
Evidence: μέτρηση των άκρων των γραμμών στη φωτογραφία: 1,59 / 1,54 / 1,64 / 1,53 / 1,68 αντίστοιχα για Potentilla, Eruca, Ophrys, Solenopsis, Hedera

## 22 — Η χρυσή αναλογία σε επτά φυτά: Φωτογραφίες με λόγους τμημάτων
OLD:
```
Solenopsis balearica</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$φ = \frac{AB}{ CD} = 1,61803$
```
NEW:
```
Solenopsis balearica</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$\frac{AB}{ CD} \approx 1{,}5$
```
Evidence: μέτρηση των άκρων των γραμμών στη φωτογραφία: 1,59 / 1,54 / 1,64 / 1,53 / 1,68 αντίστοιχα για Potentilla, Eruca, Ophrys, Solenopsis, Hedera

## 22 — Η χρυσή αναλογία σε επτά φυτά: Φωτογραφίες με λόγους τμημάτων
OLD:
```
Hedera canariensis</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$φ = \frac{AC}{ AB} = 1,61803$
```
NEW:
```
Hedera canariensis</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$\frac{AC}{ AB} \approx 1{,}7$
```
Evidence: μέτρηση των άκρων των γραμμών στη φωτογραφία: 1,59 / 1,54 / 1,64 / 1,53 / 1,68 αντίστοιχα για Potentilla, Eruca, Ophrys, Solenopsis, Hedera

## 22 — Η χρυσή αναλογία σε επτά φυτά: Φωτογραφίες με λόγους τμημάτων
OLD:
```
ancratium maritimum</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$φ = \frac{AB}{ AC} = 1,61803$
```
NEW:
```
Pancratium maritimum</u></div>
<div style="text-align: center;">
<span style="font-size: large;">$\frac{AB}{ AC}\approx 1{,}6$
```
Evidence: το γένος είναι Pancratium· μετρημένος λόγος ≈1,60

## 22 — Η χρυσή αναλογία σε επτά φυτά: Φωτογραφίες με λόγους τμημάτων
OLD:
```
</span></div>
<div style="text-align: center;">
<span style="font-size: large;">$φ = \frac{AB}{ BC} = 1,61803$
```
NEW:
```
</span></div>
<div style="text-align: center;">
<span style="font-size: large;">$\frac{AB}{ BC}\approx 1{,}8$
```
Evidence: μέτρηση στη φωτογραφία 22_4: AB/BC ≈ 1,82

## 22 — Η χρυσή αναλογία σε επτά φυτά: Φωτογραφίες με λόγους τμημάτων
OLD:
```
$φ = \frac{AB}{CD} = 1,61803$
```
NEW:
```
$\frac{AB}{CD}\approx 1{,}4$
```
Evidence: μέτρηση στη φωτογραφία 22_5: 1,41 (η γραμμή AB φτάνει ως το όριο της φωτογραφίας)

## 22 — Η χρυσή αναλογία σε επτά φυτά: Φωτογραφίες με λόγους τμημάτων
OLD:
```
$φ = \frac{CD}{ EF} = 1,61803$
```
NEW:
```
$\frac{CD}{ EF}\approx 1{,}6$
```
Evidence: μέτρηση στη φωτογραφία: 1,61

## 22 — Η χρυσή αναλογία σε επτά φυτά: Φωτογραφίες με λόγους τμημάτων
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Κάτω από κάθε φωτογραφία γράφεται κατά προσέγγιση ο λόγος των τμημάτων που έχουν σχεδιαστεί πάνω της. Η χρυσή τομή \(\varphi=\frac{1+\sqrt5}{2}=1{,}61803\ldots\) είναι άρρητος αριθμός, ενώ ένα πραγματικό λουλούδι δεν έχει ακριβείς γεωμετρικές διαστάσεις. Οι λόγοι που μετρήσαμε στις φωτογραφίες είναι από 1,4 έως 1,8 περίπου: κάποιοι πλησιάζουν τον \(\varphi\), άλλοι απέχουν αρκετά.</p>
<p>Ο \(\varphi\) εμφανίζεται ακριβώς στο κανονικό πεντάγωνο, ως λόγος της διαγωνίου προς την πλευρά. Γι’ αυτό τον πλησιάζουν τα λουλούδια με πέντε ίσα πέταλα, όπως η Potentilla reptans.</p>
</div>
</article>
```
Evidence: μέτρηση άκρων στα φύλλα 3–4: 1,41–1,82· διαγώνιος/πλευρά πενταγώνου = φ (Wikipedia «Golden ratio»)

## 24 — Χρυσή σπείρα: Η εξίσωσή της και τι ισχύει πραγματικά στα φύλλα και στα κοχύλια
OLD:
```
<p data-end="324" data-start="81">
Η <strong data-end="229" data-start="213">Χρυσή Σπείρα</strong>, που προκύπτει από τον <strong data-end="267" data-start="253">Χρυσό Λόγο</strong> <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ϕ</mi><mo>=</mo><mfrac><mrow><mn>1</mn><mo>+</mo><msqrt><mn>5</mn></msqrt></mrow><mn>2</mn></mfrac></mrow><annotation encoding="application/x-tex">\phi = \frac{1 + \sqrt{5}}{2}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="mfrac"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist"><span class="sizing reset-size6 size3 mtight"><span class="mord mtight"><span class="mord sqrt mtight"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span><span class="mclose nulldelimiter"></span></span></span></span></span>, εμφανίζεται παντού:</p>
<ul data-end="441" data-start="325">
<li data-end="358" data-start="325">
<p data-end="358" data-start="327">Στη διάταξη των <strong data-end="353" data-start="343">φύλλων</strong> 🌿</p>
</li>
<li data-end="380" data-start="359">
<p data-end="380" data-start="361">Στα <strong data-end="375" data-start="365">κελύφη</strong> 🐚<span></span></p><!--more--><p></p>
</li>
<li data-end="405" data-start="381">
<p data-end="405" data-start="383">Στις <strong data-end="400" data-start="388">ανθίσεις</strong> 🌸</p>
</li>
<li data-end="441" data-start="406">
<p data-end="441" data-start="408">Ακόμα και στους <strong data-end="436" data-start="424">γαλαξίες</strong> 🌌</p>
</li>
</ul>
<p data-end="641" data-start="443">Η φύση, χωρίς να "ξέρει" μαθηματικά, τα ενσωματώνει αρμονικά στις δομές της.<br data-end="522" data-start="519" /></p><div style="text-align: justify;">Μια υπενθύμιση ότι τα <strong data-end="558" data-start="544">μαθηματικά</strong> δεν είναι απλώς αφηρημένες έννοιες — είναι <strong data-end="638" data-start="602">η γλώσσα του ίδιου του σύμπαντος</strong>.</div>
```
NEW:
```
<p>Η <strong>χρυσή σπείρα</strong> είναι η λογαριθμική σπείρα που σε κάθε τέταρτο της στροφής απομακρύνεται από το κέντρο της κατά τον <strong>χρυσό λόγο</strong></p>
\[\varphi=\frac{1+\sqrt5}{2}\approx1{,}618.\]
<!--more-->
<p>Σε πολικές συντεταγμένες, με τη γωνία \(\theta\) σε ακτίνια, έχει εξίσωση</p>
\[r=a\,\varphi^{\,2\theta/\pi}.\]
<p>Στην εικόνα η σπείρα σχεδιάζεται με τεταρτοκύκλια μέσα σε διαδοχικά τετράγωνα. Αυτό είναι μια πολύ καλή προσέγγιση, όχι η ίδια η καμπύλη.</p>
<p><strong>Τι ισχύει στη φύση;</strong></p>
<ul>
<li>Στη διάταξη πολλών <strong>φύλλων και σπόρων</strong> ο χρυσός λόγος εμφανίζεται πράγματι, μέσα από τη χρυσή γωνία των 137,5° περίπου.</li>
<li>Το κέλυφος του <strong>ναυτίλου</strong> μεγαλώνει σε λογαριθμική σπείρα, αλλά οι μετρήσεις δείχνουν ότι συνήθως δεν είναι η χρυσή.</li>
</ul>
<p>Κάθε λογαριθμική σπείρα διατηρεί το σχήμα της καθώς μεγαλώνει. Αυτό εξηγεί γιατί τέτοιες σπείρες εμφανίζονται τόσο συχνά, χωρίς να χρειάζεται ο λόγος τους να είναι ο \(\varphi\).</p>
```
Evidence: Wikipedia «Golden ratio» και Plus Magazine «Myths of maths: The golden ratio» (ανοιχτά): ναυτίλος b≈0,18 αντί 0,306· 137,5077° με script

## 24 — Χρυσή σπείρα: Η εξίσωσή της και τι ισχύει πραγματικά στα φύλλα και στα κοχύλια
OLD:
```
Αν κοιτάξετε προσεκτικά, η φύση αποκαλύπτεται συνεχώς μέσα από <strong data-end="180" data-start="159">μαθηματικά μοτίβα</strong> και <strong data-end="207" data-start="185">τέλειες συμμετρίες</strong>.
```
NEW:
```
Στη φύση συναντάμε συχνά σπείρες: στα φύλλα, στα κοχύλια, στους σπόρους των λουλουδιών. Είναι όμως όλες «χρυσές»;
```
Evidence: αφαίρεση ανυπόστατης γενίκευσης («τέλειες συμμετρίες»)

## 25 — Η χρυσή τομή στο βιβλίο καθηγητή της Γ΄ Γυμνασίου: Ορισμός, πεντάγωνο, Fibonacci
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Πηγή: Βιβλίο καθηγητή Γ Γυμνασίου</div>
```
NEW:
```
<div style="margin:18px 0;">
<h3 style="font-size:20px;">Τα κύρια σημεία του κειμένου</h3>
<p><strong>Το πρόβλημα.</strong> Να χωριστεί ένα ευθύγραμμο τμήμα \(AB=\lambda\) σε δύο άνισα μέρη \(AT=x\) και \(TB=\lambda-x\), ώστε ο λόγος του \(AB\) προς το μεγαλύτερο μέρος \(AT\) να είναι ίσος με τον λόγο του \(AT\) προς το μικρότερο.</p>
\[\frac{\lambda}{x}=\frac{x}{\lambda-x}\]
<p>Η θετική ρίζα είναι \(x=\lambda\,\frac{\sqrt5-1}{2}\), οπότε</p>
\[\frac{\lambda}{x}=\frac{\sqrt5+1}{2}\approx1{,}61803=\varphi.\]
<p><strong>Στα Στοιχεία του Ευκλείδη</strong> (βιβλίο ΙΙ) το ίδιο πρόβλημα διατυπώνεται με εμβαδά: να χωριστεί τμήμα \(\alpha\) έτσι ώστε το ορθογώνιο με πλευρές \(\alpha\) και \(\alpha-x\) να είναι ισοδύναμο με το τετράγωνο πλευράς \(x\).</p>
<p><strong>Στο κανονικό πεντάγωνο</strong> ο λόγος της διαγωνίου προς την πλευρά είναι \(\varphi\). Στο σχήμα είναι \(\frac{A\Delta}{A\Gamma}=\varphi\) και \(\frac{A\Gamma}{AB}=\varphi\).</p>
<p><strong>Ιδιότητες:</strong> \(\varphi^2=\varphi+1\) και \(\frac1\varphi=\varphi-1\).</p>
<p><strong>Χρυσό ορθογώνιο</strong> λέγεται αυτό που έχει λόγο πλευρών \(\frac{\alpha}{\beta}=\varphi\). Αν αφαιρέσουμε το τετράγωνο πλευράς \(\beta\), το ορθογώνιο που μένει, με πλευρές \(\beta\) και \(\alpha-\beta\), είναι πάλι χρυσό.</p>
<p><strong>Fibonacci:</strong> στην ακολουθία 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, … οι λόγοι διαδοχικών όρων πλησιάζουν τον \(\varphi=1{,}6180339887\ldots\):</p>
\[\begin{aligned}\tfrac85&=1{,}6&\tfrac{21}{13}&\approx1{,}615\\ \tfrac{55}{34}&\approx1{,}618&\tfrac{89}{55}&\approx1{,}618\end{aligned}\]
<h3 style="font-size:20px;">Διορθώσεις στο κείμενο των εικόνων</h3>
<ul>
<li>Τα δεκαδικά ψηφία του \(\varphi\) είναι 1,618 033 988 75… και όχι «1,618 133 98875…». Στην ακολουθία, ανάμεσα στο 55 και το 144 λείπει το 89.</li>
<li>Το όνομα «χρυσή τομή» δεν το έδωσε ο Kepler. Εμφανίζεται στα γερμανικά το 1789 και καθιερώνεται τον 19ο αιώνα.</li>
<li>Τα τεταρτοκύκλια μέσα στα τετράγωνα προσεγγίζουν μια λογαριθμική σπείρα, δεν τη δίνουν ακριβώς.</li>
</ul>
</div><div class="separator" style="clear: both; text-align: left;">Πηγή: Βιβλίο καθηγητή Γ Γυμνασίου</div>
```
Evidence: εικόνες 25_0, 25_1 διαβάστηκαν· τύποι με sympy· Wikipedia «Golden ratio»: Gehler 1789· MacTutor: M. Ohm, 19ος αι.

## 26 — Γιατί η χρυσή τομή είναι ο «πιο άρρητος» αριθμός: Συνεχή κλάσματα και Hurwitz
OLD:
```
Η Χρυσή Τομή είναι ο αριθμός που προσφέρεται στη χειρότερη δυνατή προσέγγιση: κανένα κλάσμα δεν μπορεί να την πλησιάσει με μεγάλη ακρίβεια σε σχέση με το μέγεθός του.
```
NEW:
```
Κατά το θεώρημα του Hurwitz, κάθε άρρητος \(\xi\) έχει άπειρες προσεγγίσεις \(\frac pq\) με σφάλμα μικρότερο από \(\frac{1}{\sqrt5\,q^2}\). Για τη Χρυσή Τομή η σταθερά \(\sqrt5\) δεν βελτιώνεται: είναι η χειρότερη δυνατή περίπτωση, και τη μοιράζεται μόνο με τους αριθμούς που το συνεχές κλάσμα τους καταλήγει και αυτό σε συνεχόμενες μονάδες.
```
Evidence: Wikipedia «Golden ratio» (ανοιχτή): ο φ ακραία περίπτωση της ανισότητας Hurwitz, σταθερά √5

## 26 — Γιατί η χρυσή τομή είναι ο «πιο άρρητος» αριθμός: Συνεχή κλάσματα και Hurwitz
OLD:
```
Αυτός ο μοναδικός χαρακτήρας της Φ δεν είναι απλώς μια μαθηματική περιέργεια· εξηγεί γιατί εμφανίζεται σε ποικιλία <strong data-end="814" data-start="776">φυσικών και γεωμετρικών φαινομένων</strong> και γιατί αποτελεί διαχρονικό σύμβολο αρμονίας και ισορροπίας.
```
NEW:
```
Οι καλύτερες ρητές προσεγγίσεις της είναι οι λόγοι διαδοχικών αριθμών Fibonacci: \(\frac21,\ \frac32,\ \frac53,\ \frac85,\ \frac{13}8,\dots\) Η ιδιότητα αυτή έχει και εφαρμογή στα φυτά: όταν τα φύλλα βγαίνουν σε γωνία 137,5° περίπου, τη λεγόμενη χρυσή γωνία, δεν πέφτουν το ένα ακριβώς πάνω από το άλλο.
```
Evidence: Wikipedia «Golden ratio»: συγκλίνοντα = λόγοι Fibonacci, χρυσή γωνία στη φυλλοταξία

## 26 — Γιατί η χρυσή τομή είναι ο «πιο άρρητος» αριθμός: Συνεχή κλάσματα και Hurwitz
OLD:
```
<span style="font-size: x-large;">\[\boxed{\;\varphi \;=\; \sqrt{1+\sqrt{1+\sqrt{1+\sqrt{1+\cdots}}}}\;}\]</span>
```
NEW:
```
<span style="font-size: medium;">\[\boxed{\;\varphi \;=\; \sqrt{1+\sqrt{1+\sqrt{1+\sqrt{1+\cdots}}}}\;}\]</span>
```
Evidence: μικρότερο μέγεθος: ο τύπος έβγαινε από την οθόνη των 390 px

## 27 — Κατασκευή χρυσού ορθογωνίου με διαβήτη από ορθογώνιο με πλευρές 2 και 1
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p><strong>Η κατασκευή.</strong> Ξεκινάμε από ορθογώνιο με πλευρές 2 και 1. Η διαγώνιός του είναι \(\sqrt{2^2+1^2}=\sqrt5\).</p>
<ol>
<li>Με τον διαβήτη μεταφέρουμε τη διαγώνιο \(\sqrt5\) πάνω στην ευθεία της πάνω πλευράς, προς τα αριστερά.</li>
<li>Μεταφέρουμε στην ίδια ευθεία, προς τα δεξιά, την πλευρά 1. Το συνολικό μήκος γίνεται \(\sqrt5+1\).</li>
<li>Παίρνουμε ύψος ίσο με την πλευρά 2 και συμπληρώνουμε το ορθογώνιο.</li>
</ol>
<p>Ο λόγος των πλευρών του είναι</p>
\[\frac{\sqrt5+1}{2}=\varphi\approx1{,}618,\]
<p>άρα το ορθογώνιο είναι χρυσό.</p>
</div>
</article>
```
Evidence: script: (√5+1)/2=φ· βήματα από το σχήμα 27_0

## 30 — Πυθαγόρειο θεώρημα και χρυσή τομή σε έναν πίνακα στο ύφος του Mondrian
OLD:
```
$\dfrac{πλευρά - μεσαίου- λευκού -τετραγώνου}{πλευρά - μικρού -μαύρου- τετραγώνου}= φ$
```
NEW:
```
\[\frac{\text{πλευρά λευκού τετραγώνου}}{\text{πλευρά μαύρου τετραγώνου}}=\varphi\]
```
Evidence: ελληνικές λέξεις σε \text· μέτρηση στο σχήμα: 83/51≈1,63

## 30 — Πυθαγόρειο θεώρημα και χρυσή τομή σε έναν πίνακα στο ύφος του Mondrian
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Το σχήμα κρύβει μια απόδειξη του Πυθαγόρειου θεωρήματος. Έστω \(a\) η πλευρά του λευκού και \(b\) η πλευρά του μαύρου τετραγώνου. Όλα τα μεγάλα τετράγωνα έχουν πλευρά \(a+b\) και περιέχουν τέσσερα ίσα ορθογώνια τρίγωνα με κάθετες πλευρές \(a\) και \(b\).</p>
<ul>
<li>Στα μισά μεγάλα τετράγωνα περισσεύει το έγχρωμο τετράγωνο της υποτείνουσας, με εμβαδόν \(c^2\).</li>
<li>Στα άλλα μισά περισσεύουν το λευκό και το μαύρο τετράγωνο, με εμβαδόν \(a^2+b^2\).</li>
</ul>
<p>Άρα \(a^2+b^2=c^2\). Εδώ τα μήκη επιλέχθηκαν ώστε \(\frac ab=\varphi\approx1{,}618\), τον αριθμό που πλησιάζουν οι λόγοι διαδοχικών αριθμών Fibonacci.</p>
</div>
</article>
```
Evidence: σχήμα 30_0: δύο διαμερίσεις του (a+b)² — a²+b²+4·ab/2 και c²+4·ab/2

## 31 — Ο χρυσός αριθμός Φ στη φύση και στην τέχνη: Τι ισχύει και τι είναι μύθος
OLD:
```
Ακριβώς οι ίδιες αναλογίες βρίσκονται τόσο στις ίνες ενός φύλλου οποιοδήποτε δέντρου, όσο και στο... ανθρώπινο σώμα.
```
NEW:
```
Παρόμοιες αναλογίες λέγεται ότι βρίσκονται στα φύλλα των δέντρων και στο ανθρώπινο σώμα. Κάποιοι από αυτούς τους ισχυρισμούς στέκουν, άλλοι όχι.
```
Evidence: Wikipedia «Golden ratio», Nature (ανοιχτή)

## 31 — Ο χρυσός αριθμός Φ στη φύση και στην τέχνη: Τι ισχύει και τι είναι μύθος
OLD:
```
Οι αρμονία αυτή που βρίσκεται σε υπερβολικά πολλά στοιχεία της φύσης δεν θα μπορούσε να περάσει απαρατήρητη από τους ιδιαίτερα παρατηριτικούς αρχαίους Ελληνες μαθηματικούς. Αναζητώντας τον τύπο που δίνει αυτή τη τέλεια αναλογία, ο Πυθαγόρας και ο Ευκλείδης αφιέρωσαν αρκετό χρόνο από τις ζωές τους και εν τέλει κατάφεραν να βρουν ένα... μαγικό αριθμό. Ο Πυθαγόρας είναι θεωρητικά ο πρώτος που ανακάλυψε το «χρυσό» αριθμό Φ, όμως η πρώτη γραπτή απόδειξη ύπαρξης του βρίσκεται σε ένα εκ των δεκατριών βιβλίων των «Στοιχείων» του Ευκλείδη.
```
NEW:
```
Η παράδοση συνδέει τον «χρυσό» αριθμό Φ με τους Πυθαγορείους, που είχαν σύμβολο το πεντάγραμμα. Ο πρώτος γραπτός ορισμός του βρίσκεται στα «Στοιχεία» του Ευκλείδη, όπου η διαίρεση αυτή ονομάζεται «άκρος και μέσος λόγος».
```
Evidence: Wikipedia «Golden ratio»: Ευκλείδης, extreme and mean ratio (Στοιχεία VI)

## 31 — Ο χρυσός αριθμός Φ στη φύση και στην τέχνη: Τι ισχύει και τι είναι μύθος
OLD:
```
Οι δύο μαθηματικοί, κατάφεραν με αυτή τους την ανακάλυψη να επηρεάσουν ολόκληρο το κόσμο της τέχνης, δίνοντας στους καλλιτέχνες όλων των ειδών την ευκαιρία να τελειοποιήσουν τις αναλογίες των έργων τους. Αυτό διότι ο αριθμός Φ, γνωστός και ως Χρυσή Τομή, είναι αυτός που συνδέει με εξαιρετική ακρίβεια την αρμονία των μαθηματικών με αυτή της φύσης, αλλά και της τέχνης.
```
NEW:
```
Αιώνες αργότερα ο αριθμός Φ, γνωστός και ως Χρυσή Τομή, απέκτησε τη φήμη ότι συνδέει τα μαθηματικά με την αρμονία στη φύση και στην τέχνη.
```
Evidence: αφαίρεση ανυπόστατου ισχυρισμού· ίδια πηγή

## 31 — Ο χρυσός αριθμός Φ στη φύση και στην τέχνη: Τι ισχύει και τι είναι μύθος
OLD:
```
Προσπαθώντας να βρουν τον ιδανικό τρόπο διαίρεσης ενός ευθύγραμμου τμήματος, οι δύο γνωστοί μαθηματικοί είχαν την ιδέα να χωρίσουν το συνολικό μήκος του στα δύο, με έναν μοναδικό τρόπο. Εκοψαν λοιπόν μια ευθεία στα δύο, προσέχοντας η αναλογία του μικρού κομματιού προς το μεγάλο να είναι ίση με αυτή που έχει το μεγάλο τμήμα προς το συνολικό μήκος. Αυτό οδήγησε στην ανακάλυψη που έχει επηρεάσει όσο καμία άλλη τον κόσμο της τέχνης. Ο αριθμός Φ είναι ακριβός αυτός ο λόγος των ευθυγράμμων τμημάτων.
```
NEW:
```
Η ιδέα είναι απλή. Κόβουμε ένα ευθύγραμμο τμήμα στα δύο με τέτοιον τρόπο, ώστε ο λόγος του μικρού κομματιού προς το μεγάλο να είναι ίσος με τον λόγο του μεγάλου προς το συνολικό μήκος. Ο αριθμός Φ είναι ο λόγος του όλου προς το μεγάλο κομμάτι, άρα και του μεγάλου προς το μικρό: \(\Phi=\frac{1+\sqrt5}{2}\approx1{,}618\).
```
Evidence: sympy: (a+b)/a=a/b ⇒ φ· ο λόγος μικρό/μεγάλο είναι 1/Φ, όχι Φ

## 31 — Ο χρυσός αριθμός Φ στη φύση και στην τέχνη: Τι ισχύει και τι είναι μύθος
OLD:
```
Για να καταλάβουμε τη χρησιμότητα αυτού του αριθμού δεν χρειάζεται τίποτα άλλο από το ίδιο μας το σώμα. Αν παρατηρήσουμε τα δάχτυλά του χεριού μας, θα δούμε ότι χωρίζονται σε τρία τμήματα. Το κάθε ένα είναι κατά 1,618 φορές πιο «κοντό» από το προηγούμενο. Αν επίσης συγκρίνουμε το μήκος του μπράτσου με αυτό του πήχη, θα καταλήξουμε στον ίδιο ακριβώς αριθμό. Στην περίπτωση δε που μεταφερθούμε στο κεφάλι του ανθρώπινου σώματος, τότε σχεδόν όλα τα μέλη του κρύβουν μέσα τους το... περίεργο 1,618. Αυτός ο αριθμός, δεν είναι άλλος από τη Χρυσή Τομή.
```
NEW:
```
Συχνά διαβάζουμε ότι ο αριθμός κρύβεται στο ίδιο μας το σώμα: στα μήκη των φαλάγγων των δαχτύλων, στον λόγο του μπράτσου προς τον πήχη, στις αναλογίες του προσώπου. Οι πραγματικές μετρήσεις όμως διαφέρουν πολύ από άνθρωπο σε άνθρωπο και συχνά απέχουν αισθητά από το 1,618.
```
Evidence: Wikipedia «Golden ratio», Nature: μεγάλη διακύμανση στις φάλαγγες

## 31 — Ο χρυσός αριθμός Φ στη φύση και στην τέχνη: Τι ισχύει και τι είναι μύθος
OLD:
```
Για την ακρίβεια, ο αριθμός Φ δεν έχει μόνο τρεις αριθμούς μετά την υποδιαστολή. Είναι ένας άρρητος αριθμός, δηλαδή ένας αριθμός που δεν μπορεί να προκύψει από το γινόμενο δύο άλλων, ο οποίος έχει άπειρα δεκαδικά στοιχεία. Με λίγα λόγια, ο αριθμός δεν είναι υπολογίσιμος, είναι όμως προσεγγίσιμος. Ετσι, αν κάποιος γλύπτης ήθελε να δημιουργήσει ένα μαρμάρινο ανθρώπινο με τέλειες αναλογίες δεν είχε παρά να συμβουλευτεί τις ιδιότητες της Χρυσής Τομής.
```
NEW:
```
Για την ακρίβεια, ο αριθμός Φ δεν έχει μόνο τρία ψηφία μετά την υποδιαστολή. Είναι άρρητος αριθμός, δηλαδή δεν μπορεί να γραφεί ως πηλίκο δύο ακεραίων, και έχει άπειρα δεκαδικά ψηφία χωρίς περίοδο. Μπορούμε όμως να τον υπολογίσουμε με όση ακρίβεια θέλουμε.
```
Evidence: ορισμός άρρητου· το πρωτότυπο έγραφε «γινόμενο δύο άλλων» και «δεν είναι υπολογίσιμος»

## 31 — Ο χρυσός αριθμός Φ στη φύση και στην τέχνη: Τι ισχύει και τι είναι μύθος
OLD:
```
Το γράμμα «Φ» είναι αυτό που συμβολίζει τη Χρυσή Τομή, επειδή υπάρχει ο μύθος ότι ο Φειδίας ήταν ο πρώτος που χρησιμοποίησε την... αρμονία του πάνω στο Παρθενώνα. Η αλήθεια είναι πως αν δει κάποιος το αρχαίο μνημείο, θα παρατηρήσει πάνω του αρκετές «χρυσές» αναλογίες.
```
NEW:
```
Το γράμμα «Φ» καθιερώθηκε ως σύμβολο της Χρυσής Τομής στις αρχές του 20ού αιώνα από τον Mark Barr, προς τιμήν του Φειδία. Ότι ο Φειδίας τη χρησιμοποίησε στον Παρθενώνα δεν τεκμηριώνεται, και οι μετρήσεις του μνημείου δεν το επιβεβαιώνουν.
```
Evidence: Wikipedia «Golden ratio»: Barr c. 1910, Παρθενώνας/Devlin

## 31 — Ο χρυσός αριθμός Φ στη φύση και στην τέχνη: Τι ισχύει και τι είναι μύθος
OLD:
```
Από τη στιγμή που η Χρυσή Τομή έγινε γνωστή και μετά, οι περισσότεροι καλλιτέχνες άρχισαν να τη χρησιμοποιούν για να δίνουν την αίσθηση του «τέλειου» στα έργα τους. Εφαρμογές του «μαγικού» αριθμού μπορούν να βρεθούν στην αρχιτεκτονική, την γλυπτική, τη ζωγραφική αλλά ακόμα και τη μουσική.
```
NEW:
```
Τον 20ό αιώνα ορισμένοι δημιουργοί χρησιμοποίησαν πράγματι συνειδητά τη Χρυσή Τομή, όπως ο αρχιτέκτονας Le Corbusier στο σύστημα Modulor και ο ζωγράφος Salvador Dalí.
```
Evidence: Wikipedia «Golden ratio»: Le Corbusier, Dalí

## 31 — Ο χρυσός αριθμός Φ στη φύση και στην τέχνη: Τι ισχύει και τι είναι μύθος
OLD:
```
Ισως το πιο χαρακτηριστικό παράδειγμα χρήσης της να είναι τα ανθρώπινα σώματα που ζωγράφιζε ο Λεονάρντο Ντα Βίντσι, εφαρμοσμένα πάνω σε τέλεια πεντάγωνα. Αντίστοιχα, ο Μότσαρτ διαίρεσε μεγάλο αριθμό από τις σονάτες του σε δύο μέρη, με χρονική αναλογία ίση με τον αριθμό Φ. Οι εφαρμογές της ανακάλυψης των δύο μαθηματικών στη τέχνη είναι εξαιρετικά πολλές και μπορούν να βρεθούν σε κάποια από τα γνωστότερα κτίρια, τους πιο φημισμένους πίνακες ή τα πιο εντυπωσιακά αγάλματα.
```
NEW:
```
Για παλαιότερα έργα χρειάζεται προσοχή. Ο «Άνθρωπος του Βιτρούβιου» του Λεονάρντο ντα Βίντσι παρουσιάζεται συχνά ως παράδειγμα, αλλά οι αναλογίες του δεν είναι ο Φ και το κείμενο που τον συνοδεύει μιλά μόνο για λόγους ακεραίων. Και για τις σονάτες του Μότσαρτ έχει υποστηριχθεί ότι χωρίζονται σε χρυσή τομή, χωρίς να ξέρουμε αν αυτό έγινε σκόπιμα.
```
Evidence: Wikipedia «Golden ratio», Art: Vitruvian Man μόνο ακέραιοι λόγοι

## 32 — Τα πρώτα 100.000 δεκαδικά ψηφία του χρυσού αριθμού φ = (1+√5)/2
OLD:
```
<div style="text-align: justify;"><div class="separator" style="clear: both; text-align: center;">
```
NEW:
```
<p>Ο αριθμός \(\varphi=\frac{1+\sqrt5}{2}\) είναι άρρητος: τα δεκαδικά του ψηφία δεν τελειώνουν ποτέ και δεν επαναλαμβάνονται περιοδικά. Ακολουθούν τα πρώτα 100.000 ψηφία μετά την υποδιαστολή. Η υποδιαστολή γράφεται εδώ ως τελεία.</p>
<div style="overflow-wrap: anywhere; word-break: break-all;"><div class="separator" style="clear: both; text-align: center;">
```
Evidence: script (mpmath, 100.020 ψηφία): και τα 100.000 δεκαδικά ταυτίζονται

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
Ο Πυθαγόρας υποστήριζε ότι αποτελεί μια από τις κρυμμένες αρμονίες της φύσης, ο Ικτίνος τη χρησιμοποίησε στην κατασκευή του Παρθενώνα και ο Λεονάρντο Ντα Βίντσι στα υπέροχα και διαχρονικά ανεπανάληπτα γλυπτά του.
```
NEW:
```
Λέγεται ότι ο Πυθαγόρας τη θεωρούσε μια από τις κρυμμένες αρμονίες της φύσης, ότι ο Ικτίνος τη χρησιμοποίησε στον Παρθενώνα και ο Λεονάρντο ντα Βίντσι στους πίνακές του.
```
Evidence: Wikipedia «Golden ratio»: δεν τεκμηριώνονται· ο Λεονάρντο έγινε γνωστός για πίνακες, όχι γλυπτά

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
Κανένας όμως δεν θα μπορούσε να φανταστεί ότι χαρακτηρίζει τη μορφή φυσικών σχηματισμών σε όλες τις κλίμακες των μεγεθών, από τις μικρότερες όπως είναι τα όστρακα, έως τις μεγαλύτερες όπως είναι οι κυκλώνες και οι γαλαξίες. Πρόκειται, λοιπόν για τη χρυσή τομή! Ο αριθμός αυτός που ισούται με 1,618… ονομάστηκε έτσι από τους αρχαίους και διαιρούσε μια γραμμή με τον τελειότερο τρόπο. Γι’ αυτόν το λόγο ο Πλάτωνας θεωρούσε ότι αυτός ο αριθμός βρίσκεται στον υπερουράνιο τόπο.
```
NEW:
```
Πρόκειται για τη χρυσή τομή, τον αριθμό 1,618… Ο Ευκλείδης ονόμαζε τη διαίρεση αυτή «άκρο και μέσο λόγο». Το όνομα «χρυσή τομή» είναι πολύ νεότερο και καθιερώθηκε τον 19ο αιώνα. 
```
Evidence: Wikipedia «Golden ratio» (Ευκλείδης, Gehler 1789) και MacTutor (M. Ohm)

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
Ο πασίγνωστος αρχιτέκτονας των αρχαίων χρόνων, κατασκεύαζε τα γλυπτά του έτσι ώστε οι αναλογίες των διαστάσεων να δίνουν τον αριθμό 1+ τετραγωνική ρίζα του 5 προς 2, αφού είχε διαπιστωθεί ότι ο χρυσός λόγος υπάρχει ακόμη και στις αναλογίες των διαστάσεων του ανθρώπινου σώματος ενός φυσιολογικού ενήλικου ατόμου.
```
NEW:
```
Ο αριθμός αυτός είναι ο \(\Phi=\frac{1+\sqrt5}{2}\).
```
Evidence: λάθος του πρωτοτύπου (αρχιτέκτονας που «κατασκεύαζε γλυπτά»)· ο τύπος ελεγμένος

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
<div style="text-align: justify;">
<span style="font-size: large;">Αρχαία Ελλάδα</span></div>
```
NEW:
```
<div style="background:#f5f7fa;border-left:4px solid #90a4ae;margin:16px 0;padding:10px 14px;"><strong>Σημείωση.</strong> Τα παραπάνω είναι τα συμπεράσματα της μαθητικής εργασίας. Οι μετρήσεις δεν επιβεβαιώνουν ότι ο Παρθενώνας σχεδιάστηκε με τη χρυσή τομή, και για τους πίνακες του Λεονάρντο δεν υπάρχει σχετική μαρτυρία στα γραπτά του.</div>
<div style="text-align: justify;">
<span style="font-size: large;">Αρχαία Ελλάδα</span></div>
```
Evidence: Wikipedia «Golden ratio»: Devlin για τον Παρθενώνα, Livio για τη Μόνα Λίζα

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
αξιόπιστων ορολογιών
```
NEW:
```
αξιόπιστων ρολογιών
```
Evidence: ορθογραφικό

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
παλλόμενης νότας. Έτσι ένα μουσικό όργανο παίζει μία νότα, παράγει
```
NEW:
```
παλλόμενης χορδής. Έτσι, όταν ένα μουσικό όργανο παίζει μία νότα, παράγει
```
Evidence: η διαφορική εξίσωση αφορά την παλλόμενη χορδή

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
Ο Μότσαρτ διαίρεσε μεγάλο αριθμό από τις σονάτες του σε δύο μέρη, η χρονική αναλογία των οποίων αντιστοιχεί στη χρυσή τομή, του αριθμού Φ.
```
NEW:
```
Έχει υποστηριχθεί ότι ο Μότσαρτ διαίρεσε πολλές από τις σονάτες του σε δύο μέρη με χρονική αναλογία κοντά στη χρυσή τομή.
```
Evidence: ισχυρισμός χωρίς τεκμηρίωση → «έχει υποστηριχθεί»

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
Δηλαδή ο Μότσαρτ, διαίρεσε τις σονάτες του σύμφωνα με τη χρυσή αναλογία.
```
NEW:
```
Αν όμως η επιλογή ήταν σκόπιμη, δεν το γνωρίζουμε.
```
Evidence: ίδιο

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
Άλλοι μουσικοί που εφάρμοσαν τον κανόνα της χρυσής τομής στα έργα τους ήταν οι: Μπέλα Μπάρτοκ(1881-1945) και Κλώντ Ντεμπισύ(1862-1918).
```
NEW:
```
Τη χρυσή τομή έχουν αναζητήσει μελετητές και στα έργα του Μπέλα Μπάρτοκ (1881–1945) και του Κλωντ Ντεμπισύ (1862–1918), χωρίς να συμφωνούν όλοι.
```
Evidence: Wikipedia «Golden ratio», Music: Lendvai για Bartók (αμφισβητείται), Howat για Debussy

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
«vεοπυθαγόρειος»
```
NEW:
```
«νεοπυθαγόρειος»
```
Evidence: λατινικό v αντί ελληνικού ν

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
στον τρόπο με τον</div>
<div style="text-align: justify;">
οποίο γράφεται
```
NEW:
```
στον τρόπο με τον οποίο γράφεται
```
Evidence: ένωση πρότασης που ήταν κομμένη σε δύο παραγράφους

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
η μουσική φόρμα της</div>
<div style="text-align: justify;">
σονάτας εξελίχθηκε
```
NEW:
```
η μουσική φόρμα της σονάτας εξελίχθηκε
```
Evidence: ένωση πρότασης που ήταν κομμένη σε δύο παραγράφους

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
Ξενάκης (1922-2001) ήταν</div>
<div style="text-align: justify;">
ένας από
```
NEW:
```
Ξενάκης (1922-2001) ήταν ένας από
```
Evidence: ένωση πρότασης που ήταν κομμένη σε δύο παραγράφους

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
Φούγκας του Μπαχ, έτσι</div>
<div style="text-align: justify;">
ώστε οι
```
NEW:
```
Φούγκας του Μπαχ, έτσι ώστε οι
```
Evidence: ένωση πρότασης που ήταν κομμένη σε δύο παραγράφους

## 34 — Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
OLD:
```
με αποτέλεσμα να</div>
<div style="text-align: justify;">
χαρακτηριστεί
```
NEW:
```
με αποτέλεσμα να χαρακτηριστεί
```
Evidence: ένωση πρότασης που ήταν κομμένη σε δύο παραγράφους

## 35 — Υπολογισμός της παράστασης φ¹² + φ⁸ + φ⁵ + 160φ για φ = (√5 − 1)/2
OLD:
```
</article>
```
NEW:
```
<details style="margin:16px 0;"><summary>Απάντηση</summary>
<p>Ο \(\varphi=\frac{\sqrt5-1}{2}\) είναι ρίζα της \(x^2+x-1=0\), άρα \(\varphi^2=1-\varphi\). Με διαδοχικές αντικαταστάσεις βρίσκουμε</p>
\[\begin{aligned}
\varphi^4&=(1-\varphi)^2=2-3\varphi,\\
\varphi^5&=2\varphi-3\varphi^2=5\varphi-3,\\
\varphi^8&=(2-3\varphi)^2=13-21\varphi,\\
\varphi^{12}&=\varphi^8\varphi^4=89-144\varphi.
\end{aligned}\]
<p>Επομένως</p>
\[\begin{aligned}
&\varphi^{12}+\varphi^8+\varphi^5+160\varphi\\
&=(89+13-3)\\
&\quad+(-144-21+5+160)\varphi\\
&=\mathbf{99}.
\end{aligned}\]
</details>
</article>
```
Evidence: script: τιμή 99,0· οι αναγωγές των φ⁵, φ⁸, φ¹² με sympy

## 36 — Σχεδόν ισότητα π⁴ + π⁵ ≈ e⁶: Σε πόσα ψηφία συμφωνούν οι δύο αριθμοί;
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Δηλαδή \(\pi^4+\pi^5\approx e^6\). Οι δύο αριθμοί συμφωνούν σε επτά σημαντικά ψηφία:</p>
\[\begin{aligned}\pi^4+\pi^5&=403{,}428775\ldots\\ e^6&=403{,}428793\ldots\end{aligned}\]
<p>Η διαφορά είναι περίπου 0,0000177. Οι αριθμοί δεν είναι ίσοι: πρόκειται για αριθμητική σύμπτωση, όχι για ταυτότητα.</p>
</div>
</article>
```
Evidence: script: 403,428775819… και 403,428793493…, διαφορά 1,77·10⁻⁵

## 37 — Τέσσερις παραβολές και ο χρυσός αριθμός φ: Οι ρίζες των x² ± x ± 1
OLD:
```
$(x^2 - x – 1)$
```
NEW:
```
$(x^2 - x - 1)$
```
Evidence: παύλα «–» μέσα σε μαθηματικά → πρόσημο

## 37 — Τέσσερις παραβολές και ο χρυσός αριθμός φ: Οι ρίζες των x² ± x ± 1
OLD:
```
$(x^2 + x – 1)$
```
NEW:
```
$(x^2 + x - 1)$
```
Evidence: παύλα «–» μέσα σε μαθηματικά → πρόσημο

## 37 — Τέσσερις παραβολές και ο χρυσός αριθμός φ: Οι ρίζες των x² ± x ± 1
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Με \(\varphi=\frac{1+\sqrt5}{2}\approx1{,}618\) και \(\frac1\varphi=\varphi-1\approx0{,}618\):</p>
<ul>
<li>Η κόκκινη, \(x^2-x-1=0\), έχει ρίζες \(\varphi\) και \(-\frac1\varphi\).</li>
<li>Η πράσινη, \(x^2+x-1=0\), έχει ρίζες \(\frac1\varphi\) και \(-\varphi\).</li>
<li>Η μπλε και η κίτρινη έχουν διακρίνουσα \(1-4=-3\lt0\), γι’ αυτό δεν τέμνουν τον άξονα \(x'x\).</li>
</ul>
<p>Αν στη θέση του \(x\) βάλουμε το \(-x\), η κόκκινη γίνεται πράσινη. Οι δύο καμπύλες είναι συμμετρικές ως προς τον άξονα \(y'y\) και οι ρίζες τους αντίθετες.</p>
</div>
</article>
```
Evidence: ρίζες ελεγμένες (sympy)· χρώματα και τιμές από το σχήμα 37_0

## 39 — Η ιστορία της χρυσής τομής από τον Ευκλείδη και τον Πλάτωνα ως τον Πατσιόλι
OLD:
```
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="https://www.lecturesbureau.gr/1/wp-content/uploads/2016/01/post-114.jpg" alt="ΤΟ ΜΥΣΤΗΡΙΟ ΤΟΥ Φ: το χρυσό νήμα της πολυετούς σοφίας"/></div>
```
NEW:
```

```
Evidence: η εικόνα δίνει 404 (ελέγχθηκε)

## 39 — Η ιστορία της χρυσής τομής από τον Ευκλείδη και τον Πλάτωνα ως τον Πατσιόλι
OLD:
```
Αν και χρησιμοποιήθηκε στην αρχαία Αίγυπτο αλλά και στην πυθαγόρεια παράδοση
```
NEW:
```
Αν και συχνά συνδέεται με την αρχαία Αίγυπτο και με την πυθαγόρεια παράδοση
```
Evidence: Wikipedia «Kepler triangle»: οι Αιγύπτιοι πιθανότατα δεν γνώριζαν τη χρυσή τομή

## 39 — Η ιστορία της χρυσής τομής από τον Ευκλείδη και τον Πλάτωνα ως τον Πατσιόλι
OLD:
```
σύμφωνα με την παράδοση επινόησε και τον όρο section aurea δηλαδή «χρυσή τομή».
```
NEW:
```
σύμφωνα με την παράδοση επινόησε και τον όρο sectio aurea, δηλαδή «χρυσή τομή».
```
Evidence: σωστή λατινική μορφή: sectio aurea

## 39 — Η ιστορία της χρυσής τομής από τον Ευκλείδη και τον Πλάτωνα ως τον Πατσιόλι
OLD:
```
Ωστόσο, η πρώτη δημοσιευμένη χρήση της φράσης βρίσκεται στο έργο Die Reine Elementar-Mathematik [Καθαρά στοιχειώδη μαθηματικά] του Μάρτιν Ομ (1835).
```
NEW:
```
Οι τεκμηριωμένες χρήσεις του όρου είναι πολύ νεότερες: στα γερμανικά απαντά το 1789 στο λεξικό φυσικής του Γκέλερ και το 1835 στο έργο Die Reine Elementar-Mathematik [Καθαρά στοιχειώδη μαθηματικά] του Μάρτιν Ομ.
```
Evidence: Wikipedia «Golden ratio»: Gehler 1789· MacTutor: υποσημείωση του M. Ohm

## 39 — Η ιστορία της χρυσής τομής από τον Ευκλείδη και τον Πλάτωνα ως τον Πατσιόλι
OLD:
```
του γλύπτη Φειδία, που τη χρησιμοποίησε στον Παρθενώνα.
```
NEW:
```
του γλύπτη Φειδία, που λέγεται ότι τη χρησιμοποίησε στον Παρθενώνα, αν και αυτό δεν τεκμηριώνεται.
```
Evidence: Wikipedia «Golden ratio»: Barr, Devlin

## 39 — Η ιστορία της χρυσής τομής από τον Ευκλείδη και τον Πλάτωνα ως τον Πατσιόλι
OLD:
```
√(1Χ9)=3
```
NEW:
```
√(1·9)=3
```
Evidence: τυπογραφικό (Χ ως σύμβολο πολλαπλασιασμού)

## 39 — Η ιστορία της χρυσής τομής από τον Ευκλείδη και τον Πλάτωνα ως τον Πατσιόλι
OLD:
```
μεγάλη χρυσή τιμή 1,6180399…
```
NEW:
```
μεγάλη χρυσή τιμή 1,6180339…
```
Evidence: script: φ=1,6180339887…

## 39 — Η ιστορία της χρυσής τομής από τον Ευκλείδη και τον Πλάτωνα ως τον Πατσιόλι
OLD:
```
μικρή χρυσή τιμή 0,6180399…
```
NEW:
```
μικρή χρυσή τιμή 0,6180339…
```
Evidence: script: 1/φ=0,6180339887…

## 39 — Η ιστορία της χρυσής τομής από τον Ευκλείδη και τον Πλάτωνα ως τον Πατσιόλι
OLD:
```
2,6180399, ή Φ+1
```
NEW:
```
2,6180339…, ή Φ+1
```
Evidence: script: φ²=2,6180339887…

## 39 — Η ιστορία της χρυσής τομής από τον Ευκλείδη και τον Πλάτωνα ως τον Πατσιόλι
OLD:
```
<div style="text-align: justify;"><a href="https://www.lecturesbureau.gr/1/the-mystery-of-the-f-the-golden-thread-of-multiannual-wisdom/">Η ΧΡΥΣΗ ΤΟΜΗ</a></div><div style="text-align: justify;"><a href="https://www.lecturesbureau.gr/1/the-mystery-of-the-f-the-golden-thread-of-multiannual-wisdom/">Το μεγαλύτερο μυστικό της φύσης</a></div><div style="text-align: justify;"><a href="https://www.lecturesbureau.gr/1/the-mystery-of-the-f-the-golden-thread-of-multiannual-wisdom/">SCOTT OLSEN</a></div>

```
NEW:
```
<div style="background:#f5f7fa;border-left:4px solid #90a4ae;margin:16px 0;padding:10px 14px;"><strong>Σημείωση.</strong> Ότι η διαιρεμένη γραμμή της Πολιτείας υπαινίσσεται τη χρυσή τομή είναι ερμηνεία του συγγραφέα. Ο Πλάτωνας ζητά άνιση διαίρεση και ύστερα διαίρεση των δύο μερών στον ίδιο λόγο, χωρίς να ορίζει ποιος είναι αυτός ο λόγος.</div>
<div style="text-align: justify;">Η ΧΡΥΣΗ ΤΟΜΗ</div><div style="text-align: justify;">Το μεγαλύτερο μυστικό της φύσης</div><div style="text-align: justify;">SCOTT OLSEN</div>

```
Evidence: lecturesbureau.gr απαντά «Page not found»· Πολιτεία 509d (Wikipedia «Analogy of the divided line», ανοιχτή)

## 40 — Ο χρυσός αριθμός Φ στη Μεγάλη Πυραμίδα: Βίντεο του Νίκου Παπούλα
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Βίντεο του Νίκου Παπούλα με θέμα τη σχέση της χρυσής τομής με τη Μεγάλη Πυραμίδα της Γκίζας.</p>
<p>Η ιδέα αφορά το ορθογώνιο τρίγωνο που σχηματίζουν η μισή πλευρά της βάσης, το ύψος της πυραμίδας και το ύψος μιας έδρας. Αν ο λόγος του ύψους της έδρας προς τη μισή βάση είναι \(\varphi\approx1{,}618\), τότε οι πλευρές του τριγώνου είναι ανάλογες των \(1,\ \sqrt\varphi,\ \varphi\).</p>
<p>Οι περισσότεροι μελετητές θεωρούν ότι οι Αιγύπτιοι δεν γνώριζαν τη χρυσή τομή και ότι η ομοιότητα είναι σύμπτωση: οι αναλογίες της πυραμίδας εξηγούνται και με ένα απλό ορθογώνιο τρίγωνο με κάθετες πλευρές 11 και 14.</p>
</div>
</article>
```
Evidence: YouTube oEmbed: τίτλος και κανάλι ζωντανά· Wikipedia «Kepler triangle» (ανοιχτή)· το βίντεο δεν παρακολουθήθηκε

## 42 — Συνεχές κλάσμα της χρυσής τομής: Παράδειγμα με το √14 και άσκηση με λύση
OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false"><div class="separator" style="clear: both; text-align: left;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiY3T4KhiRPH403r9b-34fTBa2QvAP0KFjr0e6ZV9RW6YMC_xr860oH9rzXvWAeql9FOXBNbBShuK9K1sOFlk3N_E6aK0tsrtRZ1unK9K5XVtJkCY41YobcRW9KCkxq1OXQ6U4WWeW6iN3djGTae5cFwu97azEOuks6slfSLcvxTRGVOSzfBJaS1ntzNEo/s1175/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-11-01%20193339.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:340px;max-width:100%;" border="0" data-original-height="722" data-original-width="1175" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiY3T4KhiRPH403r9b-34fTBa2QvAP0KFjr0e6ZV9RW6YMC_xr860oH9rzXvWAeql9FOXBNbBShuK9K1sOFlk3N_E6aK0tsrtRZ1unK9K5XVtJkCY41YobcRW9KCkxq1OXQ6U4WWeW6iN3djGTae5cFwu97azEOuks6slfSLcvxTRGVOSzfBJaS1ntzNEo/s1600/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-11-01%20193339.png" alt="Το συνεχές κλάσμα της Χρυσής Τομής – Μια όμορφη μαθηματική προσέγγιση"/></a></div></mo></mrow></semantics></math></span></span></span><p data-end="1099" data-start="1019"><strong data-end="1031" data-start="1019">Ερώτηση:</strong><br data-end="1034" data-start="1031" />
Ποιο είναι το συνεχές κλάσμα που αντιστοιχεί στη <strong data-end="1097" data-start="1083">Χρυσή Τομή</strong></p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ϕ</mi><mo>=</mo><mfrac><mrow><mn>1</mn><mo>+</mo><msqrt><mn>5</mn></msqrt></mrow><mn>2</mn></mfrac><mo separator="true">;</mo></mrow></semantics></math></span></span></span>

```
NEW:
```

\[\begin{aligned}&[n_0;\,n_1,n_2,n_3,\dots]\\&=n_0+\cfrac{1}{n_1+\cfrac{1}{n_2+\cfrac{1}{n_3+\cdots}}}\end{aligned}\]
<div class="separator" style="clear: both; text-align: left;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiY3T4KhiRPH403r9b-34fTBa2QvAP0KFjr0e6ZV9RW6YMC_xr860oH9rzXvWAeql9FOXBNbBShuK9K1sOFlk3N_E6aK0tsrtRZ1unK9K5XVtJkCY41YobcRW9KCkxq1OXQ6U4WWeW6iN3djGTae5cFwu97azEOuks6slfSLcvxTRGVOSzfBJaS1ntzNEo/s1175/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-11-01%20193339.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:340px;max-width:100%;" border="0" data-original-height="722" data-original-width="1175" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiY3T4KhiRPH403r9b-34fTBa2QvAP0KFjr0e6ZV9RW6YMC_xr860oH9rzXvWAeql9FOXBNbBShuK9K1sOFlk3N_E6aK0tsrtRZ1unK9K5XVtJkCY41YobcRW9KCkxq1OXQ6U4WWeW6iN3djGTae5cFwu97azEOuks6slfSLcvxTRGVOSzfBJaS1ntzNEo/s1600/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-11-01%20193339.png" alt="Το συνεχές κλάσμα της Χρυσής Τομής – Μια όμορφη μαθηματική προσέγγιση"/></a></div><div style="margin:18px 0;">
<p>Τα συνεχή κλάσματα δίνουν μια ακολουθία <strong>ρητών</strong> αριθμών που προσεγγίζει έναν άρρητο. (Η εικόνα γράφει εκ παραδρομής «ακέραιων», και στον πρώτο τύπο της λείπει το \(n_0\) από την αγκύλη.)</p>
<p>Παράδειγμα: \(\sqrt{14}=3{,}7416573867\ldots\) Το συνεχές κλάσμα του είναι</p>
\[\sqrt{14}=[3;\,\overline{1,2,1,6}],\]
<p>όπου οι αριθμοί 1, 2, 1, 6 κάτω από τη γραμμή επαναλαμβάνονται επ’ άπειρον. Οι πρώτες προσεγγίσεις είναι:</p>
\[\begin{aligned}
{}[3;1]&=4\\
{}[3;1,2]&=\tfrac{11}{3}\approx3{,}667\\
{}[3;1,2,1]&=\tfrac{15}{4}=3{,}75\\
{}[3;1,2,1,6]&=\tfrac{101}{27}\approx3{,}741
\end{aligned}\]
</div>
<p><strong>Ερώτηση:</strong><br />Ποιο είναι το συνεχές κλάσμα που αντιστοιχεί στη <strong>Χρυσή Τομή</strong></p>
\[\varphi=\frac{1+\sqrt5}{2};\]
<details style="margin:16px 0;"><summary>Απάντηση</summary>
<p>Από τη σχέση \(\varphi^2=\varphi+1\), διαιρώντας με \(\varphi\), παίρνουμε \(\varphi=1+\frac1\varphi\). Αντικαθιστούμε ξανά και ξανά το \(\varphi\) στον παρονομαστή:</p>
\[\begin{aligned}\varphi&=1+\cfrac{1}{1+\cfrac{1}{1+\cfrac{1}{1+\cdots}}}\\&=[1;\,1,1,1,\dots]\end{aligned}\]
<p>Όλοι οι όροι είναι 1. Οι διαδοχικές προσεγγίσεις \(1,\ 2,\ \frac32,\ \frac53,\ \frac85,\dots\) είναι λόγοι διαδοχικών αριθμών Fibonacci.</p>
</details>

```
Evidence: script: [3;1]=4, 3,6667, 3,75, 3,7407, περιοδικό → √14· εικόνα 42_1 μεταγράφηκε

## 43 — Ο χρυσός αριθμός φ: Ορισμός, Παρθενώνας, τέχνη και χρονολόγιο από τον Ευκλείδη
OLD:
```
<div style="text-align: justify;">Ο χρυσός αριθμός φ , ανιχνεύθηκε για πρώτη φορά από τους αρχαίους Έλληνες οι οποίοι παρατήρησαν ότι όλα πάνω στην γη, από τα φυτά μέχρι το ίδιο το ανθρώπινο σώμα, αναπτύσσονται βάσει μίας αναλογίας.<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="https://www.lecturesbureau.gr/1/wp-content/uploads/2020/09/post-2302.jpg" alt="Το Σύμπαν όλο σαστίζει μπροστά στον «χρυσό αριθμό» Φ. Ποια είναι η χρυσή τομή ;"/></div></div><div style="text-align: justify;">Ο Πυθαγόρας ήταν ο πρώτος που διατύπωσε τον μαθηματικό ορισμό της αναλογίας χρησιμοποιώντας δύο ευθύγραμμα τμήματα.<span><!--more--></span></div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Η σκέψη του ήταν πως αν υπάρχει ένα ευθύγραμμο τμήμα και ένα σημείο τομής να το τέμνει ασύμμετρα έτσι ώστε το μήκος του μεγαλύτερου τμήματος προς όλο το μήκος του τμήματος να είναι ίσο με το μήκος του μικρότερου τμήματος προς το μήκος του μεγαλύτερου,τότε ο λόγος τους φανερώνει κάποιους είδους αναλογία.</div><div style="text-align: center;"><a href="https://www.lecturesbureau.gr/1/wp-content/uploads/2020/09/Screen-Shot-2020-09-12-at-13.43.50.png"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="https://www.lecturesbureau.gr/1/wp-content/uploads/2020/09/Screen-Shot-2020-09-12-at-13.43.50.png" alt="Το Σύμπαν όλο σαστίζει μπροστά στον «χρυσό αριθμό» Φ. Ποια είναι η χρυσή τομή ; - Εικόνα 2"/></a></div><div style="text-align: justify;">Υπέθεσε ότι υπάρχει ένα τμήμα ΑΒ. Τέμνοντάς το σε δύο μέρη τα οποία δεν είναι ίσα μεταξύ τους στο σημείο Γ, δημιουργούνται δύο ευθύγραμμα τμήματα.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Έστω ότι ΑΓ&amp;ΒΓ τότε ΑΒ/ΑΓ=ΑΓ/ΒΓ. Το σημείο τομής Γ δίνει την χρυσή αναλογία γιατί ο λόγος των ΑΒ/ΑΓ και ΑΓ/ΒΓ δίνει αποτέλεσμα 1.618 που είναι και ο χρυσός αριθμός φ. Ο αριθμός αυτός φανερώνει την αρμονία που διακατέχει ένα αντικείμενο το οποίο εξετάζεται.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Είναι ο μοναδικός αριθμός για τον οποίο ισχύει η σχέση φ =φ+1 και φ=1+√5/2.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Η κυριότερη διαπίστωση είναι ότι το αποτέλεσμα είναι άρρητος αριθμός. Αυτό δείχνει ότι δεν είναι δυνατόν ένα μικρότερο ευθύγραμμο τμήμα να χωράει σε ένα μεγαλύτερό του ακριβώς.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Συνεπώς υπάρχουν και κάποιοι αριθμοί που η λειτουργία τους είναι έξω από το ανθρώπινα αντιληπτό και πεδίο ορισμού τους είναι το ιδεατό.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Έτσι ανακαλύφθηκε και η έννοια της ιδέας,την οποία ερεύνησε ο Πλάτων και διατύπωσε την θεωρία των ιδεών.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Είναι φανερό ότι ήξεραν τα πάντα για την χρήση του αριθμού φ γιατί και το πεντάγραμμα που ήταν το σύμβολο της σχολής των πυθαγορείων υπόκειται σε αυτή την αναλογία.</div><div style="text-align: justify;"><br /></div> <div style="text-align: justify;"><span style="font-size: large;">Ο «χρυσός» αριθμός Φ</span></div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Ο Πυθαγόρας πρώτος παρατήρησε ότι τα φυτά και τα ζώα δεν μεγαλώνουν τυχαία, αλλά σύμφωνα με ακριβείς μαθηματικούς κανόνες. Δεν είναι τυχαία δηλαδή τα όμορφα σχέδια των λουλουδιών.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Οι αρχαίοι Έλληνες βρήκαν ότι τα σχέδια των λουλουδιών βασίζονται σε γεωμετρική αναλογία. Επίσης η ακολουθία κάνει την εμφάνισή της στη διάταξη των φύλων γύρω από το μίσχο.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Εμφανίζεται ακόμα και στην ανάπτυξη των βελόνων αρκετών ειδών ελάτου, καθώς επίσης και στη διάταξη των πετάλων στις μαργαρίτες και τα ηλιοτρόπια. Μερικά κωνοφόρα δένδρα παρουσιάζουν τη σειρά αριθμών στη δομή της επιφάνειας των κορμών τους, ενώ τα φοινικόδεντρα στους δακτυλίους των κορμών τους.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Με τις πράξεις που έκανε ο Ιταλός μαθηματικός Fibonacci, ο οποίος ήταν πολύ γνωστός στην εποχή του και αναγνωρίζεται και σήμερα, βρήκε ότι το κλειδί της ομορφιάς είναι η αναλογία 1 προς 1,618, ο αριθμός Φ.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Για παράδειγμα, η σχέση από το πάτωμα ως τον ομφαλό και από εκεί στο κεφάλι θα είναι 1 προς Φ, αν οι αναλογίες είναι ιδανικές.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;"><span style="font-size: large;">Σχέση των αναλογιών στο σώμα μας και την χρυσή τομή</span></div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Ο αρχιτέκτονας Le Corbusier (1887-1965) κατασκεύασε μια κλίμακα αναλογιών που ονόμασε Le Modulor, η οποία βασίζεται στο ανθρώπινο σώμα. Σύμφωνα με αυτή, ο ομφαλός διαιρεί το ανθρώπινο σώμα σε λόγο χρυσής τομής.</div><div style="text-align: center;"><a href="https://www.lecturesbureau.gr/1/wp-content/uploads/2020/09/Screen-Shot-2020-09-12-at-13.44.30.png"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="https://www.lecturesbureau.gr/1/wp-content/uploads/2020/09/Screen-Shot-2020-09-12-at-13.44.30.png" alt="Το Σύμπαν όλο σαστίζει μπροστά στον «χρυσό αριθμό» Φ. Ποια είναι η χρυσή τομή ; - Εικόνα 3"/></a></div><div style="text-align: justify;">Προχωρώντας σε λεπτομερέστερα σημεία του ανθρωπίνου σώματος μπορούμε να παρατηρήσουμε και άλλες διαιρέσεις σε χρυσό λόγο.</div><div style="text-align: center;"><a href="https://www.lecturesbureau.gr/1/wp-content/uploads/2020/09/Screen-Shot-2020-09-12-at-13.44.47.png"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="https://www.lecturesbureau.gr/1/wp-content/uploads/2020/09/Screen-Shot-2020-09-12-at-13.44.47.png" alt="Το Σύμπαν όλο σαστίζει μπροστά στον «χρυσό αριθμό» Φ. Ποια είναι η χρυσή τομή ; - Εικόνα 4"/></a></div><div style="text-align: justify;">Για παράδειγμα ο καρπός διαιρεί το χέρι από τον αγκώνα και κάτω σε λόγο χρυσής τομής, ενώ αν παρατηρήσουμε τις φάλαγγες του δείκτη μας, φαίνεται πως καθεμιά βρίσκεται σε χρυσή αναλογία με την επόμενή της. (παρατηρήστε τους αριθμούς Fibonacci στις μετρήσεις).</div><div style="text-align: center;"><a href="https://www.lecturesbureau.gr/1/wp-content/uploads/2020/09/Screen-Shot-2020-09-12-at-13.45.03.png"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="https://www.lecturesbureau.gr/1/wp-content/uploads/2020/09/Screen-Shot-2020-09-12-at-13.45.03.png" alt="Το Σύμπαν όλο σαστίζει μπροστά στον «χρυσό αριθμό» Φ. Ποια είναι η χρυσή τομή ; - Εικόνα 5"/></a></div><div style="text-align: justify;">Η χρυσή αναλογία εμφανίζεται στις αναλογίες των δοντιών μας, του αυτιού μας αλλά και σε πολλές άλλες λεπτομέρειες του προσώπου μας όπως είναι τα χείλη, τα μάτια ή ακόμα και η μύτη.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Επίσης, το πλάτος του στόματος είναι Φ φορές το πλάτος της μύτης.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Ο Χρυσός αριθμός θεωρούταν από τους αρχαίους Έλληνες ως η θεϊκή αναλογία όπου η εφαρμογή του σε καλλιτεχνικά δημιουργήματα και κατασκευές οδηγούσε σε «άριστα» και «ωραία» αποτελέσματα.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Μετά από πάρα πολλά χρόνια ο Fibonacci ανακάλυψε μία ακολουθία αριθμών που είχαν την ιδιότητα να εμφανίζουν την χρυσή αναλογία.</div><div style="text-align: justify;"><br /></div> <div style="text-align: justify;">Είναι η ακολουθία α =α +α . Για να προκύψει νέος αριθμός θα πρέπει να προστεθούν μεταξύ τους οι δύο προηγούμενοι με μοναδικό περιορισμό ότι για τον πρώτο αριθμό της ακολουθίας (α )δεν ισχύει η σχέση και για τον δεύτερο ισχύει α =2α .</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Ξεκινώντας από το 1 η ακολουθία είναι 1,2,3,5,8,13,21,34,55,89,144,233,377, 610, 987, 1597, 2584, 4181, 6765, 10946, 17711, 28657 και συνεχίζει επ’ άπειρον.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Αν χ=α /α τότε παρατηρείται το εξής:Για α =1 χ=1/1=1,για α =1 και α =2 χ=2/1=2,για α =2 και α =3 χ=3/2=1.5, για α =3 και α =5 χ=5/3=1.67, για α =5 και α =8 χ=8/5=1.6 και από εκεί και πέρα για οποιαδήποτε διαίρεση μεταξύ δύο διαδοχικών αριθμών της ακολουθίας όσο η ακολουθία προχωρά τόσο το αποτέλεσμα συγκλίνει όλο και με μεγαλύτερη ακρίβεια στον χρυσό αριθμό, το 1.618.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Ομοίως και για οποιαδήποτε άλλη ακολουθία με σημείο εκκίνησης οποιονδήποτε αριθμό.</div><div style="text-align: justify;"><br /></div> <div style="text-align: center;"><span style="color: #990000; font-size: large;">ΜΕΡΙΚΕΣ ΕΦΑΡΜΟΓΕΣ ΤΟΥ ΑΡΙΘΜΟΥ Φ</span></div><div style="text-align: justify;"><br /></div>
```
NEW:
```
<div style="text-align: justify;"><p>Ο χρυσός αριθμός φ απασχόλησε ήδη τους αρχαίους Έλληνες μαθηματικούς. Ο λόγος αυτός εμφανίζεται στο κανονικό πεντάγωνο και στο πεντάγραμμα, το σύμβολο των Πυθαγορείων. Τον πρώτο γραπτό ορισμό τον δίνει ο Ευκλείδης.</p><!--more-->
<p>Παίρνουμε ένα τμήμα ΑΒ και το χωρίζουμε με ένα σημείο Γ σε δύο άνισα μέρη, ΑΓ > ΒΓ, έτσι ώστε</p>
\[\frac{\text{ΑΒ}}{\text{ΑΓ}}=\frac{\text{ΑΓ}}{\text{ΒΓ}}.\]
<p>Ο κοινός λόγος είναι ο χρυσός αριθμός φ. Αν ΒΓ = 1 και ΑΓ = φ, τότε \(\frac{\varphi+1}{\varphi}=\varphi\), δηλαδή</p>
\[\varphi^2=\varphi+1,\qquad \varphi=\frac{1+\sqrt5}{2}\approx1{,}618.\]
<p>Ο φ είναι άρρητος. Αυτό σημαίνει ότι τα τμήματα ΑΓ και ΒΓ είναι ασύμμετρα: δεν υπάρχει μονάδα μήκους που να χωρά ακέραιες φορές και στα δύο.</p>
<h3 style="font-size:20px;">Ο φ και οι αριθμοί Fibonacci</h3>
<p>Στην ακολουθία 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, … κάθε όρος, από τον τρίτο και μετά, είναι το άθροισμα των δύο προηγούμενων:</p>
\[a_n=a_{n-1}+a_{n-2},\qquad a_1=a_2=1.\]
<p>Οι λόγοι διαδοχικών όρων πλησιάζουν τον φ:</p>
\[\begin{aligned}\tfrac21&=2,&\tfrac32&=1{,}5,\\ \tfrac53&\approx1{,}67,&\tfrac85&=1{,}6\end{aligned}\]
<p>Το ίδιο συμβαίνει με κάθε ακολουθία που ακολουθεί τον ίδιο κανόνα και ξεκινά από δύο θετικούς αριθμούς.</p>
<p>Αριθμοί Fibonacci εμφανίζονται και στα φυτά, στη σπειροειδή διάταξη των φύλλων γύρω από τον μίσχο.</p>
<h3 style="font-size:20px;">Το ανθρώπινο σώμα</h3>
<p>Ο αρχιτέκτονας Le Corbusier (1887–1965) κατασκεύασε μια κλίμακα αναλογιών, το Modulor, όπου ο ομφαλός διαιρεί το ύψος του ανθρώπου σε χρυσή τομή. Αυτό είναι σχεδιαστική επιλογή, όχι νόμος της φύσης: στις πραγματικές μετρήσεις οι αναλογίες του σώματος διαφέρουν πολύ από άνθρωπο σε άνθρωπο.</p>
</div>

```
Evidence: τύποι με sympy, λόγοι Fibonacci με script· Wikipedia «Golden ratio» (Ευκλείδης, Modulor, Nature)· 5 εικόνες lecturesbureau δίνουν 404

## 43 — Ο χρυσός αριθμός φ: Ορισμός, Παρθενώνας, τέχνη και χρονολόγιο από τον Ευκλείδη
OLD:
```
Η πρόσοψη του Παρθενώνα αποτελεί ένα παράδειγμα χρήσης της χρυσής τομής(Φ) στην αρχιτεκτονική. Δεν είναι γνωστό όμως αν οι αναλογίες δόθηκαν διαισθητικά ή με γνώση του αριθμού Φ.
```
NEW:
```
Ο Παρθενώνας αναφέρεται πολύ συχνά ως παράδειγμα χρήσης της χρυσής τομής (Φ) στην αρχιτεκτονική. Τα στοιχεία όμως δεν το στηρίζουν.
```
Evidence: Wikipedia «Golden ratio», Parthenon: «largely discredited»

## 43 — Ο χρυσός αριθμός φ: Ορισμός, Παρθενώνας, τέχνη και χρονολόγιο από τον Ευκλείδη
OLD:
```
<div style="text-align: justify;"><span style="font-size: large;">Το Φ στην τέχνη</span></div><div style="text-align: justify;">Αργότερα ο Leonardo Da Vinci ζωγράφισε το πρόσωπο της Mona Lisa ώστε αυτό να χωράει τέλεια σε ένα χρυσό ορθογώνιο και δόμησε τον υπόλοιπο πίνακα γύρω από το πρόσωπο χωρίζοντάς τον επίσης σε χρυσά ορθογώνια.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Κατά την Αναγέννηση οι καλλιτέχνες άρχισαν να επιστρέφουν στα κλασσικά θέματα της αρχαιότητας για τις εμπνεύσεις τους και τις τεχνικές τους.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Θα μπορούσαμε για παράδειγμα να αναφέρουμε τους Michelangelo (1475-1564) και Raphael (1483-1530) οι οποίοι επανέφεραν στις συνθέσεις τους την χρυσή τομή.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Ο ομφαλός διαιρεί το σώμα του Δαβίδ του Michelangelo σε λόγο χρυσής τομής.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Η πιο πρόσφατη αναζήτηση για μία «γραμματική» στην τέχνη οδήγησε μοιραία τους σύγχρονους καλλιτέχνες στην χρήση της χρυσής τομής.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Η Παρέλαση του Γάλλου νέο-ιμπρεσιονιστή καλλιτέχνη Seurat (1859 – 1891), που χαρακτηρίζεται από το γνωστό του στυλ με τις άπειρες κουκκίδες, περιέχει πλήθος παραδειγμάτων χρυσών αναλογιών.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Σύμφωνα με έναν εμπειρογνώμονα τέχνης, ο Seurat «επιτέθηκε σε κάθε καμβά του με τη χρυσή αναλογία».</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Τα χρυσά ορθογώνια είναι πολύ εμφανή στους Λουόμενούς του.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Ο Μυστικός Δείπνος του Salvador Dali (1904-1989) πλαισιώνεται από ένα χρυσό ορθογώνιο.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Χρυσοί λόγοι χρησιμοποιήθηκαν για να καθορίσουν την θέση κάθε φιγούρας ενώ ο θόλος του δωματίου σχηματίζεται από τις έδρες κανονικού δωδεκάεδρου που όπως είδαμε είναι ένα από τα στερεά που συνδέεται άμεσα με την χρυσή τομή.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;"><span style="font-size: large;">Μουσική</span></div><div style="text-align: justify;">Να αναφέρουμε τέλος πως και η μουσική δεν έμεινε ανεπηρέαστη από την χρυσή τομή.</div><div style="text-align: justify;">Αγνοούμε όμως αν αυτό έγινε συνειδητά ή ασυνείδητα.</div><div style="text-align: justify;">Παρατηρούμε και εδώ στα έργα των μεγάλων συνθετών όπως του Μότσαρτ ή του Μπετόβεν να υπάρχει μία διαίρεση των συνθέσεων σε λόγους χρυσής τομής.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Για να το κατανοήσουμε αυτό καλύτερα, ας δούμε ένα παράδειγμα από την Πέμπτη συμφωνία του Μπετόβεν.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Το περίφημο μοτίβο της διαιρεί την πρώτη πράξη,σε λόγο χρυσής τομής.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Ο Mozart διαίρεσε μεγάλο αριθμό από τις σονάτες του σε δύο μέρη, η χρονική αναλογία των οποίων αντιστοιχεί στη χρυσή τομή, τον αριθμό φ, αν και υπάρχει σημαντική διχογνωμία για το κατά πόσο αυτό έγινε σκόπιμα.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;"><span style="font-size: large;">Το Φ στη Γεωμετρία των Fractals</span></div><div style="text-align: justify;">Ένας καλλιτέχνης του 15ου αιώνα που παρήγαγε ένα fractal αντικείμενο. Θεωρούμε ένα κανονικό πεντάγωνο και στην κάθε πλευρά του ας προσαρτήσουμε από άλλο ένα ίδιο κανονικό πεντάγωνο.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Με τον τρόπο αυτόν δημιουργούνται μέσα έξι νέα πεντάγωνα στα οποία εφαρμόζοντας την ίδια διαδικασία λαμβάνουμε ένα fractal απίστευτο για την εποχή του.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Από υπολογισμούς μπορούμε να δούμε ότι ο λόγος των πλευρών κάθε ισοσκελούς τριγώνου βρίσκεται στη χρυσή τομή.</div><div style="text-align: justify;"><br /></div> <div style="text-align: justify;"><span style="font-size: large;">Το Φ στον άνθρωπο</span></div><div style="text-align: justify;">Το ανθρώπινο σώμα έχει δομηθεί και αναπτύσσεται σε αναλογίες Φ.</div><div style="text-align: justify;">Δεν είναι τυχαίο ότι πολλές «ανατολίτικες θρησκείες» και κινήματα στα πλαίσια της διδασκαλίας τους για διαλογισμό και την «αυτοσυγκέντρωση και στο λεγόμενο «γιόγκα» η στάση του ανθρώπινου σώματος γίνεται κατά αυτό τον τρόπο έτσι ώστε τα «κεντρικά – κομβικά» σημεία του σώματος να βρίσκονται σε αναλογίες Φ.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Τέλος υπάρχουν καταγραφές που μιλούν για την ύπαρξη του Φ στην δομή του DNA.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Η χρήση του αριθμού φ στην αρχαιότητα είναι εντυπωσιακή. Στον Παρθενώνα από τα αετώματα και τα σκαλίσματα σε αυτά μέχρι τα κιονόκρανα, στο αρχαίο θέατρο της Επιδαύρου, σε όλα τα αγάλματα, στις Πυραμίδες της Αιγύπτου που ακολουθούν την δομή ισοσκελούς τριγώνου.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Οι αρχαίοι Αιγύπτιοι ήταν οι πρώτοι που χρησιμοποίησαν τα Μαθηματικά στην τέχνη.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Είναι σχεδόν βέβαιο ότι απέδιδαν μαγικές ιδιότητες στην χρυσή τομή – χρυσό λόγο και τους έκαναν χρήση στο χτίσιμο των μεγάλων πυραμίδων.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Εάν τμήσουμε κάθετα την μεγάλη πυραμίδα της Γκίζας, θα πάρουμε  ένα ορθογώνιο τρίγωνο, το ονομαζόμενο Αιγυπτιακό Τρίγωνο.</div><div style="text-align: justify;"><br /></div> <div style="text-align: justify;">Ο λόγος του ύψους της παράπλευρης επιφάνειας της πυραμίδας (υποτείνουσα του τριγώνου) προς την απόσταση της πλευράς από το κέντρο (μισή πλευρά της βάσης ) είναι 1,61804… που διαφέρει από τον αριθμό  στο πέμπτο δεκαδικό ψηφίο.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Αυτό σημαίνει ότι αν η πλευρά της βάσης είναι 2 μονάδες μήκους, τότε το ύψος ενός από τα τέσσερα τρίγωνα που απαρτίζουν την παράπλευρη επιφάνεια της πυραμίδας είναι, ενώ το ύψος της πυραμίδας είναι Ö, όπως φαίνεται και στο παρακάτω σχεδιάγραμμα.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Φυσικά η επιρροή του λόγου χρυσής τομής ήταν τεράστια σε όλο τον αρχαίο ελλαδικό χώρο.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Οι αρχαίοι Έλληνες κατασκεύαζαν σχεδόν όλα τους τα κτίσματα αλλά και τις διακοσμήσεις τους, με τον κανόνα της χρυσής τομής.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Όμως όλα αυτά φαντάζουν μηδαμινά μπροστά στο μέγιστο επίτευγμα των αρχαίων Ελλήνων.</div><div style="text-align: justify;">Την κατασκευή της Ελληνικής γλώσσας η οποία είναι καθαρά μαθηματική γλώσσα και αποδεικνύεται μέσω των λεξαρίθμων.</div><div style="text-align: center;"><a href="https://www.lecturesbureau.gr/1/wp-content/uploads/2020/09/Screen-Shot-2020-09-12-at-13.46.20.png"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="https://www.lecturesbureau.gr/1/wp-content/uploads/2020/09/Screen-Shot-2020-09-12-at-13.46.20.png" alt="Το Σύμπαν όλο σαστίζει μπροστά στον «χρυσό αριθμό» Φ. Ποια είναι η χρυσή τομή ; - Εικόνα 7"/></a></div><div style="text-align: justify;">Είναι πάρα πολλά τα παραδείγματα που μία λέξη ισούται με καποια άλλη λεξαριθμητικά και ενώ έχουν διαφορετικό νόημα ως αυτόνομες λέξεις σαν λεξάριθμοι σχηματίζουν ένα νόημα και σχετίζονται άμεσα με τον χρυσό αριθμό φ αλλά και το π=3.14.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Σε καμία άλλη γλώσσα δεν ισχύει κάτι παρόμοιο και καμία άλλη γλώσσα δεν έχει θεωρηθεί σαν ένα αριστούργημα παγκοσμίως.</div><div style="text-align: justify;"><br /></div> <div style="text-align: justify;">Το ότι η μελέτη των αρχαίων Ελληνικών έχει αποδειχθεί ότι βοηθά στην ανάπτυξη νευρώνων του εγκεφάλου κάνοντας τους ανθρώπους πιο έξυπνους είναι αποτέλεσμα της πολυπλοκότητας κατασκευής της γλώσσας.</div><div style="text-align: justify;"><br /></div> <div style="text-align: justify;">Με την βοήθεια των φ και π και των πράξεων μεταξύ των λέξεων λειτουργεί και σαν μέσο κρυπτογράφησης.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Όλα αυτά ουσιαστικά είναι αποδείξεις που ακυρώνουν την ανακάλυψη του Fibonacci γιατί χρησιμοποιούνταν ήδη σε μέγιστο βαθμό οι συγκεκριμένες ακολουθίες με κύριο παράδειγμα την ίδια την γλώσσα και την διάταξη των διαζωμάτων στο θέατρο της Επιδαύρου.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Στην μεταγενέστερη εποχή χρησιμοποιείται στους πίνακες μεγάλων ζωγράφων όπως του Da Vinci που δόμησε την Mona Lisa με βάση ένα χρυσό τρίγωνο και την ζωγράφισε επεκτείνοντάς το με άλλα χρυσά τρίγωνα,σε σχέδια που βασίζονται σε γεωμετρικά σχήματα όπως τα Fractals.</div><div style="text-align: justify;"><br /></div> <div style="text-align: justify;">Επίσης ανακαλύφθηκε ότι και το DNA ακολουθεί την αναλογία αλλά και ολόκληρο το σύμπαν. Μέχρι και η κίνηση των πλανητών γίνεται βάσει της χρυσής αναλογίας.</div><div style="text-align: justify;"><br /></div>
```
NEW:
```
<div style="text-align: justify;"><h3 style="font-size:20px;">Το Φ στην τέχνη</h3>
<p>Ο Λεονάρντο ντα Βίντσι εικονογράφησε το βιβλίο του Πατσιόλι για τη «θεία αναλογία». Ότι χρησιμοποίησε τη χρυσή τομή στη Μόνα Λίζα δεν προκύπτει από τα δικά του γραπτά. Και για τον Seurat, οι μελέτες των γραπτών και των έργων του δείχνουν απλούς λόγους ακεραίων.</p>
<p>Συνειδητά τη χρησιμοποίησε ο Salvador Dalí (1904–1989) στον πίνακα «Ο Μυστικός Δείπνος»: ο καμβάς έχει διαστάσεις χρυσού ορθογωνίου και πάνω από τη σκηνή αιωρείται ένα τεράστιο δωδεκάεδρο, στερεό με έδρες κανονικά πεντάγωνα.</p>
<h3 style="font-size:20px;">Μουσική</h3>
<p>Μελετητές έχουν αναζητήσει τη χρυσή τομή σε έργα του Μότσαρτ, του Μπάρτοκ και του Ντεμπισί. Για το αν οι συνθέτες την επιδίωξαν υπάρχει σημαντική διχογνωμία.</p>
<h3 style="font-size:20px;">Οι πυραμίδες</h3>
<p>Στη Μεγάλη Πυραμίδα της Γκίζας ο λόγος του ύψους μιας έδρας προς τη μισή πλευρά της βάσης είναι πολύ κοντά στον φ. Αν η βάση έχει πλευρά 2, τότε το ύψος της έδρας είναι περίπου \(\varphi\) και το ύψος της πυραμίδας περίπου \(\sqrt\varphi\). Οι περισσότεροι μελετητές θεωρούν ότι πρόκειται για σύμπτωση, αφού δεν υπάρχει ένδειξη ότι οι Αιγύπτιοι γνώριζαν τη χρυσή τομή.</p>
</div>

```
Evidence: Wikipedia «Golden ratio» (Art, Music, Seurat) και «Kepler triangle»· αφαιρέθηκαν οι ανυπόστατοι ισχυρισμοί για λεξαρίθμους, DNA, πλανήτες και γιόγκα

## 43 — Ο χρυσός αριθμός φ: Ορισμός, Παρθενώνας, τέχνη και χρονολόγιο από τον Ευκλείδη
OLD:
```
με τον Priya Hemenway:Ο Φειδίας
```
NEW:
```
με την Priya Hemenway: Ο Φειδίας
```
Evidence: διόρθωση άρθρου και κενού

## 43 — Ο χρυσός αριθμός φ: Ορισμός, Παρθενώνας, τέχνη και χρονολόγιο από τον Ευκλείδη
OLD:
```
Φιμπονάτσι προσεγγίζει ασυμπτωτικά την χρυσή τομή
```
NEW:
```
Φιμπονάτσι τείνει στη χρυσή τομή
```
Evidence: μαθηματική διατύπωση

## 43 — Ο χρυσός αριθμός φ: Ορισμός, Παρθενώνας, τέχνη και χρονολόγιο από τον Ευκλείδη
OLD:
```
Divina Proportione
```
NEW:
```
Divina proportione
```
Evidence: ορθή γραφή τίτλου (Wikipedia)

## 43 — Ο χρυσός αριθμός φ: Ορισμός, Παρθενώνας, τέχνη και χρονολόγιο από τον Ευκλείδη
OLD:
```
αποδεικνύει ότι η χρυσή τομή είναι το όριο
```
NEW:
```
παρατηρεί (1608) ότι η χρυσή τομή είναι το όριο
```
Evidence: Wikipedia «Golden ratio»: Kepler rediscovered it in 1608, δεν το απέδειξε

## 43 — Ο χρυσός αριθμός φ: Ορισμός, Παρθενώνας, τέχνη και χρονολόγιο από τον Ευκλείδη
OLD:
```
({\displaystyle \lim _{n\to \infty }{\frac {F_{n+1}}{F_{n}}}=\varphi }<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="https://wikimedia.org/api/rest_v1/media/math/render/svg/18f69a6b0b545f05649eef8b8c352ebab81fa4e4" alt="Το Σύμπαν όλο σαστίζει μπροστά στον «χρυσό αριθμό» Φ. Ποια είναι η χρυσή τομή ; - Εικόνα 8"/>)
```
NEW:
```
(\(\lim\limits_{n\to\infty}\frac{F_{n+1}}{F_n}=\varphi\))
```
Evidence: ωμή LaTeX και εικόνα τύπου → MathJax· όριο ελεγμένο

## 43 — Ο χρυσός αριθμός φ: Ορισμός, Παρθενώνας, τέχνη και χρονολόγιο από τον Ευκλείδη
OLD:
```
επισημαίνει ότι στη φυλλοταξία φυτών που πηγαίνουν με την φορά των δεικτών του ρολογιού και αντίστροφα υπήρχαν συχνά δύο διαδοχικές ακολουθίες Φιμπονάτσι.
```
NEW:
```
επισημαίνει ότι στις δύο οικογένειες σπειρών της φυλλοταξίας, τη δεξιόστροφη και την αριστερόστροφη, τα πλήθη ήταν συχνά δύο διαδοχικοί αριθμοί Φιμπονάτσι.
```
Evidence: διόρθωση ακατανόητης πρότασης («διαδοχικές ακολουθίες»)

## 43 — Ο χρυσός αριθμός φ: Ορισμός, Παρθενώνας, τέχνη και χρονολόγιο από τον Ευκλείδη
OLD:
```
πιστεύεται ότι είναι ο πρώτος που χρησιμοποίησε τον όρο goldener Schnitt (χρυσή τομή) για να περιγράψει αυτό το λόγο, το 1835.
```
NEW:
```
χρησιμοποιεί τον όρο goldener Schnitt (χρυσή τομή) για αυτόν τον λόγο το 1835. Συγγενής γερμανικός όρος υπάρχει ήδη στο λεξικό φυσικής του Gehler, το 1789.
```
Evidence: Wikipedia «Golden ratio»: Gehler 1789, güldnen Schnitt

## 44 — Τρίγωνο του Kepler με πλευρές 1, √φ, φ: Γιατί είναι ορθογώνιο και ποιος το βρήκε
OLD:
```
με πλευρές \(\sqrt{\varphi}\), \(1\), και \(\varphi\) — τρεις
αριθμούς σε <strong>γεωμετρική πρόοδο</strong> (ο καθένας προκύπτει από τον προηγούμενο
πολλαπλασιασμένο επί \(\sqrt{\varphi}\)).
```
NEW:
```
με πλευρές \(1\), \(\sqrt{\varphi}\) και \(\varphi\) — τρεις
αριθμούς σε <strong>γεωμετρική πρόοδο</strong> (ο καθένας προκύπτει από τον προηγούμενο
πολλαπλασιασμένο επί \(\sqrt{\varphi}\)).
```
Evidence: η σειρά √φ, 1, φ δεν είναι πρόοδος· σωστή: 1, √φ, φ

## 44 — Τρίγωνο του Kepler με πλευρές 1, √φ, φ: Γιατί είναι ορθογώνιο και ποιος το βρήκε
OLD:
```
χωρίζεται φυσικά σε δύο κομμάτια: ένα με πλατος \(1\) και ένα με πλάτος
\(1/\varphi\) — αφού \(1+\dfrac{1}{\varphi}=\varphi\) (μια ακόμη γνωστή ιδιότητα του χρυσού λόγου).
```
NEW:
```
χωρίζεται από την προέκταση του ύψους του τριγώνου σε δύο ορθογώνια: ένα με πλάτος \(1\) και ένα με πλάτος
\(1/\varphi\) — αφού \(1+\dfrac{1}{\varphi}=\varphi\) (μια ακόμη γνωστή ιδιότητα του χρυσού λόγου). Τα εμβαδά τους είναι \(1\cdot\varphi=\varphi\) και \(\frac1\varphi\cdot\varphi=1\), όσα και τα εμβαδά των δύο μικρότερων τετραγώνων.
```
Evidence: προβολές καθέτων στην υποτείνουσα φ: φ/φ=1 και 1/φ· σχήμα 44_0

## 44 — Τρίγωνο του Kepler με πλευρές 1, √φ, φ: Γιατί είναι ορθογώνιο και ποιος το βρήκε
OLD:
```
παρατηρώντας τη σχέση ανάμεσα στο Πυθαγόρειο θεώρημα και τον
χρυσό λόγο. Το τρίγωνο του Kepler θεωρείται από πολλούς ένα από τα δύο πιο «αξιοσημείωτα»
ορθογώνια τρίγωνα στα μαθηματικά — το άλλο είναι το κλασικό τρίγωνο 3-4-5.
```
NEW:
```
συνδέοντας το Πυθαγόρειο θεώρημα με τον
χρυσό λόγο. Δεν ήταν όμως ο πρώτος: ο ίδιος το αποδίδει σε έναν καθηγητή μουσικής, τον Magirus, και το ίδιο τρίγωνο
περιγράφεται στην Practica geometriae του Fibonacci (1220–1221) και, ακόμη νωρίτερα, σε αραβικό βιβλίο γεωμετρίας.
```
Evidence: Wikipedia «Kepler triangle» (ανοιχτή): επιστολή 1597, Magirus, Fibonacci, Abû Bekr

## 45 — Το χρυσό παράθυρο του Jerzy Kocik: Πέντε ημικύκλια, ένας κύκλος και ο αριθμός φ
OLD:
```
\approx 1.618
```
NEW:
```
\approx 1{,}618
```
Evidence: ελληνική υποδιαστολή

## 45 — Το χρυσό παράθυρο του Jerzy Kocik: Πέντε ημικύκλια, ένας κύκλος και ο αριθμός φ
OLD:
```
"A Golden Window,"
```
NEW:
```
"Golden Window,"
```
Evidence: Crossref DOI 10.4169/002557010x529815: τίτλος «Golden Window», 83(5), 384–390

## 45 — Το χρυσό παράθυρο του Jerzy Kocik: Πέντε ημικύκλια, ένας κύκλος και ο αριθμός φ
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p><strong>Τι δείχνει το σχήμα.</strong> Μέσα σε ένα μεγάλο ημικύκλιο ακτίνας \(\varphi^3\), πάνω στη διάμετρό του, βρίσκονται:</p>
<ul>
<li>δύο ημικύκλια ακτίνας \(\varphi\), με κέντρα σε απόσταση \(\varphi^2\) από το μέσο της διαμέτρου,</li>
<li>δύο μικρά ημικύκλια διαμέτρου 1 στη μέση.</li>
</ul>
<p>Τα μήκη ταιριάζουν επειδή \(1+\varphi=\varphi^2\) και \(\varphi+\varphi^2=\varphi^3\).</p>
<p>Ο έγχρωμος κύκλος εφάπτεται και στα πέντε ημικύκλια. Αν \(r\) είναι η ακτίνα του, από την επαφή με το μεγάλο ημικύκλιο και με τα ημικύκλια ακτίνας \(\varphi\) έχουμε</p>
\[(\varphi^3-r)^2+(\varphi^2)^2=(r+\varphi)^2,\]
<p>που δίνει \(r=\dfrac{\varphi^3}{\sqrt5}\approx1{,}894\). Για την ίδια ακτίνα ισχύει και \((\varphi^3-r)^2+\left(\frac12\right)^2=\left(r+\frac12\right)^2\), άρα ο κύκλος εφάπτεται ταυτόχρονα και στα δύο μικρά ημικύκλια.</p>
</div>
</article>
```
Evidence: sympy: και οι δύο εξισώσεις επαφής μηδενίζονται για r=φ³/√5· αποστάσεις σύμφωνες με το σχήμα 45_0

## 46 — Τρεις ομόκεντροι κύκλοι με ακτίνες 1, 2, 4 και η χρυσή τομή: Κατασκευή με απόδειξη
OLD:
```
<p data-end="664" data-start="447" style="text-align: justify;">Σχεδιάζουμε <strong data-end="484" data-start="459">μια ευθεία εφαπτομένη</strong> στον μικρότερο κύκλο, η οποία διέρχεται διαδοχικά από τους δύο άλλους, τέμνοντάς τους στα σημεία <strong data-end="587" data-start="582">Α</strong> και <strong data-end="597" data-start="592">Β</strong>. Επεκτείνοντας αυτή τη γραμμή, θεωρούμε ένα σημείο G&nbsp;πάνω της.</p>
<p data-end="772" data-start="666" style="text-align: justify;">Προκύπτει ότι ο λόγος του μήκους <strong data-end="705" data-start="699">ΑG</strong>&nbsp;προς το <strong data-end="720" data-start="714">ΑΒ</strong> είναι ίσος με τον <strong data-end="757" data-start="739">χρυσό αριθμό Φ</strong> (Phi), δηλαδή:
```
NEW:
```
<p style="text-align: justify;">Φέρνουμε <strong>μια εφαπτομένη</strong> του μικρότερου κύκλου. Η ευθεία τέμνει τον μεσαίο κύκλο στα σημεία \(A\) και \(B\). Την προεκτείνουμε προς το μέρος του \(B\), ώσπου να συναντήσει τον μεγάλο κύκλο στο \(G\).</p>
<p style="text-align: justify;">Προκύπτει ότι ο λόγος του \(AG\) προς το \(AB\) είναι ίσος με τον <strong>χρυσό αριθμό Φ</strong> (Phi):
```
Evidence: σχήμα 46_0: Α, Β στον μεσαίο κύκλο, G στον μεγάλο· το αρχικό κείμενο ήταν ανακριβές

## 46 — Τρεις ομόκεντροι κύκλοι με ακτίνες 1, 2, 4 και η χρυσή τομή: Κατασκευή με απόδειξη
OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac><mrow><mi mathvariant="normal">AG</mi></mrow><mrow><mi mathvariant="normal">A</mi><mi mathvariant="normal">B</mi></mrow></mfrac><mo>=</mo><mi>φ</mi><mo>=</mo><mn>1,6180339887</mn><mo>…</mo></mrow><annotation encoding="application/x-tex">\frac{ΑΓ}{ΑΒ} = \varphi = 1{,}6180339887\ldots</annotation></semantics></math></span></span></span><h3 data-end="841" data-start="828">Απόδειξη:</h3>
<ul data-end="993" data-start="843">
<li data-end="914" data-start="843">
<p data-end="880" data-start="845">Το μήκος του τμήματος <strong data-end="873" data-start="867">ΑΒ</strong> είναι:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">A</mi><mi mathvariant="normal">B</mi><mo>=</mo><mn>2</mn><mo>⋅</mo><msqrt><mn>3</mn></msqrt></mrow></semantics></math></span></span></span></li>
<li data-end="993" data-start="918">
<p data-end="955" data-start="920">Το μήκος του τμήματος <strong data-end="948" data-start="942">ΑG</strong>&nbsp;είναι:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">AG</mi><mo>=</mo><msqrt><mn>15</mn></msqrt><mo>+</mo><msqrt><mn>3​</mn></msqrt></mrow></semantics></math></span></span></span></li>
</ul>
<p data-end="1055" data-start="995">οπότε:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac><mrow><mi mathvariant="normal">AG</mi></mrow><mrow><mi mathvariant="normal">A</mi><mi mathvariant="normal">B</mi></mrow></mfrac><mo>=</mo><mfrac><mrow><msqrt><mn>15</mn></msqrt><mo>+</mo><msqrt><mn>3</mn></msqrt></mrow><mrow><mn>2</mn><msqrt><mn>3</mn></msqrt></mrow></mfrac><mo>=</mo><mfrac><mrow><msqrt><mn>5</mn></msqrt><mo>+</mo><mn>1</mn></mrow><mn>2</mn></mfrac><mo>=</mo><mi>φ</mi></mrow><annotation encoding="application/x-tex">\frac{ΑΓ}{ΑΒ} = \frac{\sqrt{15} + \sqrt{3}}{2\sqrt{3}} = \frac{\sqrt{5} + 1}{2} = \varphi</annotation></semantics></math></span></span></span>
```
NEW:
```
\[\frac{AG}{AB}=\varphi=1{,}6180339887\ldots\]
<h3>Απόδειξη:</h3>
<p>Έστω \(M\) το σημείο επαφής. Οι ακτίνες είναι 1, 2 και 4, και η \(OM\) είναι κάθετη στην ευθεία. Από το Πυθαγόρειο θεώρημα:</p>
\[MA=MB=\sqrt{2^2-1^2}=\sqrt3\]
\[MG=\sqrt{4^2-1^2}=\sqrt{15}\]
<p>Άρα \(AB=2\sqrt3\) και \(AG=\sqrt3+\sqrt{15}\), οπότε:</p>
\[\frac{AG}{AB}=\frac{\sqrt{15}+\sqrt3}{2\sqrt3}=\frac{\sqrt5+1}{2}=\varphi\]

```
Evidence: script: (√15+√3)/(2√3)−φ=0· αφαιρέθηκαν τα διπλά κατάλοιπα KaTeX

## 47 — Όγδοη δύναμη του φ: Πώς γράφεται ως 21φ + 13 με αριθμούς Fibonacci
OLD:
```
<div dir="ltr" style="text-align: left;" trbidi="on"><div class="separator" style="clear: both; text-align: center;"></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhSA43j55JUm8ujJB2PW_52wVb0sLATWRZ69diFwWVFd23XVJf83IWF7M2R7rc5FHK5vkKL1H73ni4Fup-nEOeHCF7W8wCtoRJopun1Wq2uniQHvAYF1pQlLs7CAoMx7Gja2-vVCF1d84Lb/s1600/Untitled.png" imageanchor="1" style="clear: right; float: right; margin-bottom: 1em; margin-left: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:166px;max-width:100%;" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhSA43j55JUm8ujJB2PW_52wVb0sLATWRZ69diFwWVFd23XVJf83IWF7M2R7rc5FHK5vkKL1H73ni4Fup-nEOeHCF7W8wCtoRJopun1Wq2uniQHvAYF1pQlLs7CAoMx7Gja2-vVCF1d84Lb/s1600/Untitled.png" alt="▪ Φ εις την ογδόοη"/></a></div><span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi-b.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 2"/><b style="text-align: -webkit-auto;"><sup>8</sup></b><span style="text-align: -webkit-auto;">&nbsp;=&nbsp;</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 3"/><sup style="text-align: -webkit-auto;">7</sup><span style="text-align: -webkit-auto;">&nbsp;+&nbsp;</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 4"/><sup style="text-align: -webkit-auto;">6</sup><span style="text-align: -webkit-auto;">&nbsp;=&nbsp;</span></span></span><br />
<span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">(</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 5"/><sup style="text-align: -webkit-auto;">6</sup><span style="text-align: -webkit-auto;">&nbsp;+&nbsp;</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 6"/><sup style="text-align: -webkit-auto;">5</sup><span style="text-align: -webkit-auto;">) +&nbsp;</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 7"/><sup style="text-align: -webkit-auto;">6</sup><span style="text-align: -webkit-auto;">&nbsp;=&nbsp;</span></span></span><br />
<span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">((</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 8"/><sup style="text-align: -webkit-auto;">5</sup><span style="text-align: -webkit-auto;">&nbsp;+&nbsp;</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 9"/><sup style="text-align: -webkit-auto;">4</sup><span style="text-align: -webkit-auto;">) +&nbsp;</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 10"/><sup style="text-align: -webkit-auto;">5</sup><span style="text-align: -webkit-auto;">) + (</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 11"/><sup style="text-align: -webkit-auto;">5</sup><span style="text-align: -webkit-auto;">&nbsp;+&nbsp;</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 12"/><sup style="text-align: -webkit-auto;">4</sup><span style="text-align: -webkit-auto;">) =&nbsp;</span></span></span><br />
<span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">3</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 13"/><sup style="text-align: -webkit-auto;">5</sup><span style="text-align: -webkit-auto;">&nbsp;+ 2</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 14"/><sup style="text-align: -webkit-auto;">4</sup><span style="text-align: -webkit-auto;">&nbsp;=&nbsp;</span></span></span><br />
<span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">3(</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 15"/><sup style="text-align: -webkit-auto;">4</sup><span style="text-align: -webkit-auto;">&nbsp;+&nbsp;</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 16"/><sup style="text-align: -webkit-auto;">3</sup><span style="text-align: -webkit-auto;">) + 2(</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 17"/><sup style="text-align: -webkit-auto;">3</sup><span style="text-align: -webkit-auto;">&nbsp;+&nbsp;</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 18"/><sup style="text-align: -webkit-auto;">2</sup><span style="text-align: -webkit-auto;">) =&nbsp;</span></span></span><br />
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiMMdnlDkhflUyGIMpNYnYvXRg6xWfxGYfkYaADK0FWu23SF3eVCTuZA6Pq9CCxv4iJEgi7yB71GwErsXIaMS71seQyhSOaARklXX71sYjoMzodagEEYHeZkIasJdeYPT5gdWRUwTZLBMsC/s1600/Untitled.png" imageanchor="1" style="clear: right; float: right; margin-bottom: 1em; margin-left: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:166px;max-width:100%;" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiMMdnlDkhflUyGIMpNYnYvXRg6xWfxGYfkYaADK0FWu23SF3eVCTuZA6Pq9CCxv4iJEgi7yB71GwErsXIaMS71seQyhSOaARklXX71sYjoMzodagEEYHeZkIasJdeYPT5gdWRUwTZLBMsC/s1600/Untitled.png" alt="▪ Φ εις την ογδόοη - Εικόνα 19"/></a><span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">(3</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 20"/><sup style="text-align: -webkit-auto;">4</sup><span style="text-align: -webkit-auto;">&nbsp;+ 3</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 21"/><sup style="text-align: -webkit-auto;">3</sup><span style="text-align: -webkit-auto;">) + (2</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 22"/><sup style="text-align: -webkit-auto;">3</sup><span style="text-align: -webkit-auto;">&nbsp;+ 2</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 23"/><sup style="text-align: -webkit-auto;">2</sup><span style="text-align: -webkit-auto;">) =&nbsp;</span></span></span><br />
<span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">3</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 24"/><sup style="text-align: -webkit-auto;">4</sup><span style="text-align: -webkit-auto;">&nbsp;+ 5</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 25"/><sup style="text-align: -webkit-auto;">3</sup><span style="text-align: -webkit-auto;">&nbsp;+ 2</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 26"/><sup style="text-align: -webkit-auto;">2</sup><span style="text-align: -webkit-auto;">&nbsp;=&nbsp;</span></span></span><br />
<span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">3(</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 27"/><sup style="text-align: -webkit-auto;">3</sup><span style="text-align: -webkit-auto;">&nbsp;+&nbsp;</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 28"/><sup style="text-align: -webkit-auto;">2</sup><span style="text-align: -webkit-auto;">) + 5</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 29"/><sup style="text-align: -webkit-auto;">3</sup><span style="text-align: -webkit-auto;">&nbsp;+ 2</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 30"/><sup style="text-align: -webkit-auto;">2</sup><span style="text-align: -webkit-auto;">&nbsp;=&nbsp;</span></span></span><br />
<span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">(3</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 31"/><sup style="text-align: -webkit-auto;">3</sup><span style="text-align: -webkit-auto;">&nbsp;+ 3</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 32"/><sup style="text-align: -webkit-auto;">2</sup><span style="text-align: -webkit-auto;">) + 5</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 33"/><sup style="text-align: -webkit-auto;">3</sup><span style="text-align: -webkit-auto;">&nbsp;+ 2</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 34"/><sup style="text-align: -webkit-auto;">2</sup><span style="text-align: -webkit-auto;">&nbsp;=&nbsp;</span></span></span><br />
<span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">8</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 35"/><sup style="text-align: -webkit-auto;">3</sup><span style="text-align: -webkit-auto;">&nbsp;+ 5</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 36"/><sup style="text-align: -webkit-auto;">2</sup><span style="text-align: -webkit-auto;">&nbsp;=&nbsp;</span></span></span><br />
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgV3RiI-ce8SyaP_LgbZelk2F5dBdsr3IsnCpzM6FaYYyZz_rv3jYGj1xt4ehoS7wtfR77JE7cOM-tWTf3AMUAPwqVN2zlX_5NZJeGgNsdTO9zt-L508shMTPdwFV9YQZDjutF4VIlTMNzj/s1600/Untitled.png" imageanchor="1" style="clear: right; float: right; margin-bottom: 1em; margin-left: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:166px;max-width:100%;" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgV3RiI-ce8SyaP_LgbZelk2F5dBdsr3IsnCpzM6FaYYyZz_rv3jYGj1xt4ehoS7wtfR77JE7cOM-tWTf3AMUAPwqVN2zlX_5NZJeGgNsdTO9zt-L508shMTPdwFV9YQZDjutF4VIlTMNzj/s1600/Untitled.png" alt="▪ Φ εις την ογδόοη - Εικόνα 37"/></a><span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">8(</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 38"/><sup style="text-align: -webkit-auto;">2</sup><span style="text-align: -webkit-auto;">&nbsp;+&nbsp;</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 39"/><span style="text-align: -webkit-auto;">) + 5(</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 40"/><span style="text-align: -webkit-auto;">&nbsp;+ 1) =&nbsp;</span></span></span><br />
<span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">(8</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 41"/><sup style="text-align: -webkit-auto;">2</sup><span style="text-align: -webkit-auto;">&nbsp;+ 8</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 42"/><span style="text-align: -webkit-auto;">) + (5</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 43"/><span style="text-align: -webkit-auto;">&nbsp;+ 5) =&nbsp;</span></span></span><br />
<span style="background-color: #ffe599;"><span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">8</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 44"/><sup style="text-align: -webkit-auto;">2</sup><span style="text-align: -webkit-auto;">&nbsp;+ 13</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 45"/><span style="text-align: -webkit-auto;">&nbsp;+ 5 =&nbsp;</span></span></span><br />
<span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">8(</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 46"/><span style="text-align: -webkit-auto;">&nbsp;+ 1) + 13</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 47"/><span style="text-align: -webkit-auto;">&nbsp;+ 5 =&nbsp;</span></span><br />
<span style="font-family: Times, 'Times New Roman', serif;"><span style="text-align: -webkit-auto;">(8</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 48"/><span style="text-align: -webkit-auto;">&nbsp;+ 8) + 13</span><img style="text-align: -webkit-auto;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 49"/><span style="text-align: -webkit-auto;">&nbsp;+ 5 =&nbsp;</span></span><br />
<b style="text-align: -webkit-auto;"><span style="font-family: Times, 'Times New Roman', serif;">21<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="middle" src="http://www.friesian.com/images/greek/phi-b.gif" alt="▪ Φ εις την ογδόοη - Εικόνα 50"/>&nbsp;+ 13</span></b></div>

```
NEW:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhSA43j55JUm8ujJB2PW_52wVb0sLATWRZ69diFwWVFd23XVJf83IWF7M2R7rc5FHK5vkKL1H73ni4Fup-nEOeHCF7W8wCtoRJopun1Wq2uniQHvAYF1pQlLs7CAoMx7Gja2-vVCF1d84Lb/s1600/Untitled.png" imageanchor="1" style="margin-bottom: 1em; margin-left: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:166px;max-width:100%;" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhSA43j55JUm8ujJB2PW_52wVb0sLATWRZ69diFwWVFd23XVJf83IWF7M2R7rc5FHK5vkKL1H73ni4Fup-nEOeHCF7W8wCtoRJopun1Wq2uniQHvAYF1pQlLs7CAoMx7Gja2-vVCF1d84Lb/s1600/Untitled.png" alt="▪ Φ εις την ογδόοη"/></a></div>
<p>Από τη σχέση \(\varphi^2=\varphi+1\) προκύπτει ότι κάθε δύναμη του χρυσού αριθμού είναι το άθροισμα των δύο προηγούμενων. Εφαρμόζοντάς το ξανά και ξανά κατεβάζουμε τον εκθέτη:</p>
\[\begin{aligned}
\varphi^8&=\varphi^7+\varphi^6\\
&=(\varphi^6+\varphi^5)+\varphi^6\\
&=(\varphi^5+\varphi^4)+\varphi^5+(\varphi^5+\varphi^4)\\
&=3\varphi^5+2\varphi^4\\
&=3(\varphi^4+\varphi^3)+2(\varphi^3+\varphi^2)\\
&=3\varphi^4+5\varphi^3+2\varphi^2\\
&=3(\varphi^3+\varphi^2)+5\varphi^3+2\varphi^2\\
&=8\varphi^3+5\varphi^2\\
&=8(\varphi^2+\varphi)+5(\varphi+1)\\
&=8\varphi^2+13\varphi+5\\
&=8(\varphi+1)+13\varphi+5\\
&=21\varphi+13
\end{aligned}\]
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiMMdnlDkhflUyGIMpNYnYvXRg6xWfxGYfkYaADK0FWu23SF3eVCTuZA6Pq9CCxv4iJEgi7yB71GwErsXIaMS71seQyhSOaARklXX71sYjoMzodagEEYHeZkIasJdeYPT5gdWRUwTZLBMsC/s1600/Untitled.png" imageanchor="1" style="margin-bottom: 1em; margin-left: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:166px;max-width:100%;" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiMMdnlDkhflUyGIMpNYnYvXRg6xWfxGYfkYaADK0FWu23SF3eVCTuZA6Pq9CCxv4iJEgi7yB71GwErsXIaMS71seQyhSOaARklXX71sYjoMzodagEEYHeZkIasJdeYPT5gdWRUwTZLBMsC/s1600/Untitled.png" alt="▪ Φ εις την ογδόοη - Εικόνα 19"/></a></div>
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgV3RiI-ce8SyaP_LgbZelk2F5dBdsr3IsnCpzM6FaYYyZz_rv3jYGj1xt4ehoS7wtfR77JE7cOM-tWTf3AMUAPwqVN2zlX_5NZJeGgNsdTO9zt-L508shMTPdwFV9YQZDjutF4VIlTMNzj/s1600/Untitled.png" imageanchor="1" style="margin-bottom: 1em; margin-left: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:166px;max-width:100%;" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgV3RiI-ce8SyaP_LgbZelk2F5dBdsr3IsnCpzM6FaYYyZz_rv3jYGj1xt4ehoS7wtfR77JE7cOM-tWTf3AMUAPwqVN2zlX_5NZJeGgNsdTO9zt-L508shMTPdwFV9YQZDjutF4VIlTMNzj/s1600/Untitled.png" alt="▪ Φ εις την ογδόοη - Εικόνα 37"/></a></div>
<p>Οι συντελεστές 3, 5, 8, 13, 21 είναι αριθμοί Fibonacci. Γενικά ισχύει \(\varphi^n=F_n\varphi+F_{n-1}\), και για \(n=8\) είναι \(F_8=21\) και \(F_7=13\).</p>

```
Evidence: sympy: κάθε γραμμή ισούται με φ⁸ (≈46,979)· τα 47 εικονίδια «φ» (γράμμα ως GIF) έγιναν LaTeX, οι φωτογραφίες έμειναν

## 48 — Χρυσό ορθογώνιο και σπείρα: Τι σημαίνει (a+b)/a = a/b ≈ 1,618
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Στην πρώτη εικόνα, το μεγάλο ορθογώνιο χωρίζεται σε ένα τετράγωνο πλευράς \(a\) και ένα μικρότερο ορθογώνιο με πλευρές \(a\) και \(b\). Τα δύο ορθογώνια είναι όμοια όταν</p>
\[\frac{a+b}{a}=\frac ab=\varphi\approx1{,}61803.\]
<p>Το μικρό ορθογώνιο χωρίζεται με τον ίδιο τρόπο, και αυτό συνεχίζεται επ’ άπειρον. Ένα τεταρτοκύκλιο σε κάθε τετράγωνο σχηματίζει τη γνωστή σπείρα.</p>
<p>Η δεύτερη εικόνα δείχνει ένα φυτό με φύλλα σε σπειροειδή διάταξη.</p>
</div>
</article>
```
Evidence: εικόνες 48_0 και 48_1· λύση του (a+b)/a=a/b με sympy

## 49 — Γιατί το τετράγωνο του χρυσού αριθμού είναι φ² = φ + 1: Απόδειξη με πράξεις
OLD:
```
Το τετράγωνό της είναι μόνο ένα περισσότερο από τον εαυτό της.
```
NEW:
```
Το τετράγωνό του είναι κατά ένα μεγαλύτερο από τον ίδιο.
```
Evidence: διόρθωση γένους (ο αριθμός)· φ²−φ=1 με sympy

## 49 — Γιατί το τετράγωνο του χρυσού αριθμού είναι φ² = φ + 1: Απόδειξη με πράξεις
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p><strong>Απόδειξη</strong> με \(\varphi=\frac{1+\sqrt5}{2}\):</p>
\[\begin{aligned}
\varphi^2&=\left(\frac{1+\sqrt5}{2}\right)^2=\frac{1+2\sqrt5+5}{4}\\
&=\frac{6+2\sqrt5}{4}=\frac{3+\sqrt5}{2}\\
&=\frac{1+\sqrt5}{2}+1=\varphi+1
\end{aligned}\]
</div>
</article>
```
Evidence: εικόνα 49_0 μεταγράφηκε· κάθε βήμα ελεγμένο

## 52 — Χρυσά ορθογώνια και σπείρες σε ανθρώπινο προφίλ: Τι δείχνει η εικόνα
OLD:
```
</article>
```
NEW:
```
<div style="margin:18px 0;">
<p>Σε ένα προφίλ έχουν σχεδιαστεί χρυσά ορθογώνια και σπείρες: γύρω από το κεφάλι, το αυτί, τη μύτη και το στόμα. Χρυσό λέγεται το ορθογώνιο με λόγο πλευρών</p>
\[\varphi=\frac{1+\sqrt5}{2}\approx1{,}618.\]
<p>Η εικόνα δεν αποδεικνύει ότι το πρόσωπο «υπακούει» στον \(\varphi\). Τα ορθογώνια τα τοποθέτησε ο σχεδιαστής, με διαφορετικό μέγεθος και θέση κάθε φορά, και με αρκετή ελευθερία μπορούμε σχεδόν πάντα να βρούμε κάποιο που να ταιριάζει. Οι αναλογίες του ανθρώπινου σώματος διαφέρουν αισθητά από άτομο σε άτομο.</p>
</div>
</article>
```
Evidence: εικόνα 52_0· Wikipedia «Golden ratio», Nature: μεγάλη διακύμανση στις ανθρώπινες αναλογίες

## 54 — Χρυσός ρόμβος: Διαγώνιοι σε λόγο φ, γωνίες και εμβαδόν με σχήμα
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEijDnK6mpH7JmWMxPmjerP9YUycu3y8UhsgSRYokVaYhFXqqhwQcgUpCRRch7a5-eRq5a56MlUzgFMyB7rmzrCX4MYVB0nxhcbrVxx6ANp9YxgH0EsNzUXL3Eq-HosPq-a-0UB_S4FUEAS9/s1600/Untitled.png" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:147px;max-width:100%;" alt="▪ Χρυσός ρόμβος" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEijDnK6mpH7JmWMxPmjerP9YUycu3y8UhsgSRYokVaYhFXqqhwQcgUpCRRch7a5-eRq5a56MlUzgFMyB7rmzrCX4MYVB0nxhcbrVxx6ANp9YxgH0EsNzUXL3Eq-HosPq-a-0UB_S4FUEAS9/s1600/Untitled.png" /></a></div>
```
NEW:
```
<div style="margin:18px 0;text-align:center;"><svg viewBox="0 0 260 270" width="260" style="height:auto;max-width:100%;" role="img" aria-label="Χρυσός ρόμβος με διαγώνιους σε λόγο φ" xmlns="http://www.w3.org/2000/svg"><g stroke="#263238" stroke-width="1.5"><polygon points="130,21.74 200,135 130,135" fill="#f0b3ff"/><polygon points="130,21.74 60,135 130,135" fill="#b3ffb8"/><polygon points="130,248.26 60,135 130,135" fill="#ffd257"/><polygon points="130,248.26 200,135 130,135" fill="#b0e2ff"/></g></svg></div>
<div style="margin:18px 0;">
<p>Αν η μικρή διαγώνιος είναι \(\delta\), η μεγάλη είναι \(\varphi\delta\), με \(\varphi=\frac{1+\sqrt5}{2}\). Οι διαγώνιοι τέμνονται κάθετα και διχοτομούνται, άρα για τη μισή οξεία γωνία \(\omega\) ισχύει \(\text{εφ}\,\omega=\frac1\varphi\). Η οξεία γωνία του ρόμβου είναι περίπου \(63{,}43^\circ\) και η αμβλεία \(116{,}57^\circ\).</p>
<p>Το εμβαδόν του είναι \(\frac{\varphi\delta^2}{2}\).</p>
</div>
```
Evidence: script: 63,4349° και 116,5651°· το αρχικό σχήμα είχε λόγο διαγωνίων 238/138≈1,72, το SVG 226,52/140=1,618

## 55 — Ο χρυσός αριθμός ως άπειρο συνεχές κλάσμα: Από τη σχέση φ = 1 + 1/φ
OLD:
```
​Αν επαναλάβουμε
```
NEW:
```
Αν επαναλάβουμε
```
Evidence: αφαίρεση αόρατου χαρακτήρα U+200B

## 55 — Ο χρυσός αριθμός ως άπειρο συνεχές κλάσμα: Από τη σχέση φ = 1 + 1/φ
OLD:
```
Κάθε επίπεδο της παράστασης προσθέτει μια ακόμη "στρώση" από τον ίδιο τον αριθμό, φανερώνοντας την αρμονία και το μυστήριο του $ϕ$.
```
NEW:
```
Το κλάσμα αποτελείται μόνο από μονάδες: \[\varphi=1+\cfrac{1}{1+\cfrac{1}{1+\cfrac{1}{1+\cdots}}}\] Αν σταματήσουμε σε κάποιο βήμα, παίρνουμε τις προσεγγίσεις \(1,\ 2,\ \frac32,\ \frac53,\ \frac85,\ \frac{13}{8},\dots\), δηλαδή λόγους διαδοχικών αριθμών Fibonacci.
```
Evidence: εικόνα 55_0· συγκλίνοντα ελεγμένα με script

## 55 — Ο χρυσός αριθμός ως άπειρο συνεχές κλάσμα: Από τη σχέση φ = 1 + 1/φ
OLD:
```
Αυτός ο αριθμός εμφανίζεται παντού: στην αρχιτεκτονική, στη φύση, στη ζωγραφική, και —φυσικά— στη θεωρία αριθμών.
```
NEW:
```
Επειδή όλοι οι όροι του κλάσματος είναι 1, οι προσεγγίσεις πλησιάζουν τον \(\varphi\) πολύ αργά. Γι’ αυτό ο χρυσός αριθμός λέγεται συχνά ο «πιο άρρητος» από όλους.
```
Evidence: Wikipedia «Golden ratio»: small terms explain why the approximants converge so slowly

## 56 — Σημαία του Τόγκο και χρυσό ορθογώνιο: Τι λένε οι πηγές για τις διαστάσεις της
OLD:
```
Ποια σημαία στον κόσμο έχει σχεδιαστεί σύμφωνα με ένα από τα πιο όμορφα και αρμονικά μαθηματικά πρότυπα όλων των εποχών; Η απάντηση είναι: <strong data-end="590" data-start="568">Η σημαία του Τόγκο</strong>!
```
NEW:
```
Υπάρχει εθνική σημαία που λέγεται ότι σχεδιάστηκε με βάση τη χρυσή τομή: <strong>η σημαία του Τόγκο</strong>.
```
Evidence: Wikipedia «Flag of Togo» (ανοιχτή): ισχυρισμός, οι πηγές διαφωνούν

## 56 — Σημαία του Τόγκο και χρυσό ορθογώνιο: Τι λένε οι πηγές για τις διαστάσεις της
OLD:
```
<p data-end="844" data-start="593" style="text-align: justify;">Η σημαία αυτή είναι μοναδική γιατί έχει <strong data-end="685" data-start="633">διαστάσεις που σχηματίζουν ένα "χρυσό ορθογώνιο"</strong>. Δηλαδή, <strong data-end="757" data-start="695">ο λόγος μήκους προς πλάτος της είναι ίσος με τη χρυσή τομή</strong>, έναν αριθμό που εδώ και αιώνες θεωρείται σύμβολο αρμονίας και αισθητικής τελειότητας.
```
NEW:
```
<p style="text-align: justify;">Αυτό σημαίνει ότι οι διαστάσεις της σχηματίζουν ένα <strong>χρυσό ορθογώνιο</strong>, δηλαδή ο λόγος μήκους προς πλάτος είναι ίσος με τη χρυσή τομή. Τη σημαία σχεδίασε ο καλλιτέχνης Paul Ahyi. Το Σύνταγμα της χώρας όμως δεν ορίζει τις αναλογίες της, και οι πηγές δίνουν διαφορετικούς λόγους: 3:5, 2:3 ή 1:φ.
```
Evidence: Wikipedia «Flag of Togo»: Smith 3:5, Znamierowski 2:3, Posamentier & Lehmann 1:φ (Ahyi)

## 56 — Σημαία του Τόγκο και χρυσό ορθογώνιο: Τι λένε οι πηγές για τις διαστάσεις της
OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ϕ</mi><mo>=</mo><mfrac><mrow><mn>1</mn><mo>+</mo><msqrt><mn>5</mn></msqrt></mrow><mn>2</mn></mfrac><mo>≈</mo><mn>1,6180339887</mn><mo>…</mo></mrow></semantics></math></span></span></span>
```
NEW:
```
\[\varphi=\frac{1+\sqrt5}{2}\approx1{,}6180339887\ldots\]
```
Evidence: script: φ=1,6180339887…· αφαίρεση καταλοίπων KaTeX

## 56 — Σημαία του Τόγκο και χρυσό ορθογώνιο: Τι λένε οι πηγές για τις διαστάσεις της
OLD:
```
Είναι ένας άρρητος αριθμός που εμφανίζεται στη φύση, στην τέχνη, στην αρχιτεκτονική, ακόμα και στο ανθρώπινο σώμα.
```
NEW:
```
Είναι ένας άρρητος αριθμός, που εμφανίζεται για παράδειγμα στο κανονικό πεντάγωνο, ως λόγος της διαγωνίου προς την πλευρά.
```
Evidence: Wikipedia «Golden ratio»

## 56 — Σημαία του Τόγκο και χρυσό ορθογώνιο: Τι λένε οι πηγές για τις διαστάσεις της
OLD:
```
 — και θεωρείται ιδανικό από άποψη συμμετρίας και ισορροπίας.
```
NEW:
```
.
```
Evidence: αφαίρεση υποκειμενικού ισχυρισμού

## 56 — Σημαία του Τόγκο και χρυσό ορθογώνιο: Τι λένε οι πηγές για τις διαστάσεις της
OLD:
```
Η σημαία του Τόγκο έχει αναλογία:
```
NEW:
```
Σύμφωνα με αυτή την εκδοχή, η σημαία έχει αναλογία:
```
Evidence: οι πηγές διαφωνούν (Wikipedia)

## 56 — Σημαία του Τόγκο και χρυσό ορθογώνιο: Τι λένε οι πηγές για τις διαστάσεις της
OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac><mrow><mtext>Μήκος</mtext></mrow><mrow><mtext>Πλάτος</mtext></mrow></mfrac><mo>=</mo><mi>ϕ</mi></mrow></semantics></math></span></span></span>
```
NEW:
```
\[\frac{\text{Μήκος}}{\text{Πλάτος}}=\varphi\]
```
Evidence: αφαίρεση καταλοίπων KaTeX

## 56 — Σημαία του Τόγκο και χρυσό ορθογώνιο: Τι λένε οι πηγές για τις διαστάσεις της
OLD:
```
<p data-end="1677" data-start="1556" style="text-align: justify;">Αυτό την καθιστά <strong data-end="1613" data-start="1573">τη μοναδική εθνική σημαία στον κόσμο</strong> της οποίας οι διαστάσεις βασίζονται <strong data-end="1661" data-start="1650">ακριβώς</strong> στη χρυσή τομή!</p>
```
NEW:
```
<p style="text-align: justify;">Στην πράξη οι δύο λόγοι σχεδόν δεν ξεχωρίζουν με το μάτι: με πλάτος 3 μονάδες, ο λόγος 3:5 δίνει μήκος 5 και η χρυσή τομή 4,85 περίπου.</p>
```
Evidence: 3φ=4,854· ο ισχυρισμός «μοναδική, ακριβώς» δεν τεκμηριώνεται

## 56 — Σημαία του Τόγκο και χρυσό ορθογώνιο: Τι λένε οι πηγές για τις διαστάσεις της
OLD:
```
<p data-end="2018" data-start="1878" style="text-align: justify;">Αξιοσημείωτο είναι πως το κόκκινο τετράγωνο <strong data-end="1950" data-start="1922">είναι πράγματι τετράγωνο</strong>, τονίζοντας ακόμη περισσότερο την γεωμετρική ακρίβεια της σύνθεσης.</p>
```
NEW:
```
<p style="text-align: justify;">Το κόκκινο τετράγωνο έχει πλευρά ίση με τρεις λωρίδες, δηλαδή τα 3/5 του πλάτους της σημαίας.</p>
<p style="text-align: justify;">Η δεύτερη εικόνα δείχνει και την κατασκευή του χρυσού ορθογωνίου. Από το μέσο της βάσης ενός τετραγώνου πλευράς 1 παίρνουμε ακτίνα ως την απέναντι κορυφή, \(\frac{\sqrt5}{2}\), και τη μεταφέρουμε πάνω στη βάση. Το συνολικό μήκος γίνεται \(\frac12+\frac{\sqrt5}{2}=\varphi\).</p>
```
Evidence: εικόνες 56_0, 56_1: το τετράγωνο πιάνει 3 από 5 λωρίδες· √(1+1/4)=√5/2

## 56 — Σημαία του Τόγκο και χρυσό ορθογώνιο: Τι λένε οι πηγές για τις διαστάσεις της
OLD:
```
<hr data-end="2023" data-start="2020" style="text-align: justify;" /><h3 data-end="2051" data-start="2025" style="text-align: justify;">📐 Γιατί έχει σημασία;</h3><p>






</p><p data-end="2266" data-start="2053" style="text-align: justify;">Η χρήση του <strong data-end="2081" data-start="2065">χρυσού λόγου</strong> στη σημαία του Τόγκο δείχνει ότι τα μαθηματικά <strong data-end="2176" data-start="2129">δεν περιορίζονται στις θεωρητικές εξισώσεις</strong>, αλλά <strong data-end="2222" data-start="2183">ζωντανεύουν στην καθημερινότητά μας</strong> – ακόμα και μέσα από τα εθνικά μας σύμβολα!</p>

```
NEW:
```

```
Evidence: αφαίρεση τυποποιημένου κλεισίματος AI

## TITLE 0: Χρυσή τομή σε ορθογώνιο 1×2 και 1×3: Ο λόγος του μπλε προς το κόκκινο τμήμα
## TITLE 1: Άπειρο άθροισμα 1 + 3/φ + 5/φ² + 7/φ³ + … ίσο με την πέμπτη δύναμη του φ
## TITLE 2: Το 75 ως άθροισμα δυνάμεων του χρυσού αριθμού φ και αριθμοί Lucas
## TITLE 3: Απόδειξη του τύπου του Binet για τους αριθμούς Fibonacci με δυνάμεις του φ
## TITLE 4: Τύπος του Binet: Πώς προκύπτει από τη σχέση των δυνάμεων του φ με τους Fibonacci
## TITLE 5: Αριθμοί Fibonacci: Από την ινδική ποίηση στον κλειστό τύπο του Binet
## TITLE 6: Χρυσή έλλειψη με εγγεγραμμένο και περιγεγραμμένο κύκλο: Ορισμός και σχεδίαση
## TITLE 7: Τετράγωνα που διπλώνουν σε χρυσό ορθογώνιο και σπείρα: Κινούμενη εικόνα
## TITLE 8: Η χρυσή τομή στο σύμβολο Γιν και Γιανγκ: Τα μήκη φ και 1/φ με απόδειξη
## TITLE 9: Αστέρι και έξι κανονικά πεντάγωνα: Πώς το αστέρι κόβει τις πλευρές σε χρυσή τομή
## TITLE 10: Ο αριθμός Φ στην εκπομπή Terra Incognita του Γιάννη Μούτσου
## TITLE 11: Χρυσή σκάλα: Οι ακέραιοι 1, 3, 4, 7, 11, 18 με εναλλασσόμενες δυνάμεις του φ
## TITLE 12: Οι ακέραιοι 1, 3, 4, 7, 11, 18 από δυνάμεις του φ: Η χρυσή σκάλα των αριθμών Lucas
## TITLE 13: Χρυσό τμήμα: Πώς η αναλογία A/B = B/(A+B) δίνει τον αριθμό φ
## TITLE 14: Υπολογισμός του συν144° με τη χρυσή τομή φ: Απόδειξη χωρίς κομπιουτεράκι
## TITLE 15: Τι είναι το π; Σύντομο βίντεο του OpenLearn από τη σειρά Minute Maths
## TITLE 16: Αποστήματα κανονικού εξαγώνου και πενταγώνου με κοινή πλευρά και ο αριθμός φ
## TITLE 17: Από το ορθογώνιο τρίγωνο με πλευρές 1, √φ, φ στην τιμή του χρυσού αριθμού
## TITLE 18: Κατασκευή του χρυσού λόγου με τρεις κύκλους διαμέτρου 1 από τον B. E. Erlandsen
## TITLE 19: Έξι άπειρες σειρές με δυνάμεις του χρυσού αριθμού φ και οι αποδείξεις τους
## TITLE 20: Άπειρη τετραγωνική ρίζα √(1 + √(1 + √(1 + …))): Ποια είναι η τιμή της;
## TITLE 21: Χρυσή τομή και μιγαδικοί αριθμοί: Μια πέμπτη δύναμη που ισούται με i
## TITLE 22: Η χρυσή αναλογία σε επτά φυτά: Φωτογραφίες με λόγους τμημάτων
## TITLE 23: Χρυσή γωνία 137,5°: Ο κύκλος χωρισμένος σε δύο τόξα με λόγο φ
## TITLE 24: Χρυσή σπείρα: Η εξίσωσή της και τι ισχύει πραγματικά στα φύλλα και στα κοχύλια
## TITLE 25: Η χρυσή τομή στο βιβλίο καθηγητή της Γ΄ Γυμνασίου: Ορισμός, πεντάγωνο, Fibonacci
## TITLE 26: Γιατί η χρυσή τομή είναι ο «πιο άρρητος» αριθμός: Συνεχή κλάσματα και Hurwitz
## TITLE 27: Κατασκευή χρυσού ορθογωνίου με διαβήτη από ορθογώνιο με πλευρές 2 και 1
## TITLE 28: Λογάριθμος του φ ως ορισμένο ολοκλήρωμα της 1/√(x² + 1) από 0 έως 1/2
## TITLE 29: Μαθηματικά και ομορφιά: Γεωμετρική μάσκα πάνω σε ζωγραφισμένο πρόσωπο
## TITLE 30: Πυθαγόρειο θεώρημα και χρυσή τομή σε έναν πίνακα στο ύφος του Mondrian
## TITLE 31: Ο χρυσός αριθμός Φ στη φύση και στην τέχνη: Τι ισχύει και τι είναι μύθος
## TITLE 32: Τα πρώτα 100.000 δεκαδικά ψηφία του χρυσού αριθμού φ = (1+√5)/2
## TITLE 33: Ο αριθμός φ και ο αντίστροφός του ως ρίζες δύο τριωνύμων με γραφικές παραστάσεις
## TITLE 34: Η χρυσή τομή στη μουσική: Μαθητική εργασία για Μότσαρτ, Μπάρτοκ και Ξενάκη
## TITLE 35: Υπολογισμός της παράστασης φ¹² + φ⁸ + φ⁵ + 160φ για φ = (√5 − 1)/2
## TITLE 36: Σχεδόν ισότητα π⁴ + π⁵ ≈ e⁶: Σε πόσα ψηφία συμφωνούν οι δύο αριθμοί;
## TITLE 37: Τέσσερις παραβολές και ο χρυσός αριθμός φ: Οι ρίζες των x² ± x ± 1
## TITLE 38: Άπειρο άθροισμα 3/φ³ + 5/φ⁵ + 7/φ⁷ + 9/φ⁹ + … με άθροισμα τον ίδιο τον φ
## TITLE 39: Η ιστορία της χρυσής τομής από τον Ευκλείδη και τον Πλάτωνα ως τον Πατσιόλι
## TITLE 40: Ο χρυσός αριθμός Φ στη Μεγάλη Πυραμίδα: Βίντεο του Νίκου Παπούλα
## TITLE 41: Ορθογώνιο τρίγωνο με κάθετες πλευρές 1 και √φ και υποτείνουσα φ
## TITLE 42: Συνεχές κλάσμα της χρυσής τομής: Παράδειγμα με το √14 και άσκηση με λύση
## TITLE 43: Ο χρυσός αριθμός φ: Ορισμός, Παρθενώνας, τέχνη και χρονολόγιο από τον Ευκλείδη
## TITLE 44: Τρίγωνο του Kepler με πλευρές 1, √φ, φ: Γιατί είναι ορθογώνιο και ποιος το βρήκε
## TITLE 45: Το χρυσό παράθυρο του Jerzy Kocik: Πέντε ημικύκλια, ένας κύκλος και ο αριθμός φ
## TITLE 46: Τρεις ομόκεντροι κύκλοι με ακτίνες 1, 2, 4 και η χρυσή τομή: Κατασκευή με απόδειξη
## TITLE 47: Όγδοη δύναμη του φ: Πώς γράφεται ως 21φ + 13 με αριθμούς Fibonacci
## TITLE 48: Χρυσό ορθογώνιο και σπείρα: Τι σημαίνει (a+b)/a = a/b ≈ 1,618
## TITLE 49: Γιατί το τετράγωνο του χρυσού αριθμού είναι φ² = φ + 1: Απόδειξη με πράξεις
## TITLE 50: Χρυσή σπείρα πάνω στη Μόνα Λίζα: Η εικόνα με τον λόγο 1 προς 1,618
## TITLE 51: Κινούμενη εικόνα με το άπειρο συνεχές κλάσμα του χρυσού αριθμού φ
## TITLE 52: Χρυσά ορθογώνια και σπείρες σε ανθρώπινο προφίλ: Τι δείχνει η εικόνα
## TITLE 53: Ο χρυσός αριθμός φ ως συνεχές κλάσμα με μονάδες σε κινούμενη εικόνα
## TITLE 54: Χρυσός ρόμβος: Διαγώνιοι σε λόγο φ, γωνίες και εμβαδόν με σχήμα
## TITLE 55: Ο χρυσός αριθμός ως άπειρο συνεχές κλάσμα: Από τη σχέση φ = 1 + 1/φ
## TITLE 56: Σημαία του Τόγκο και χρυσό ορθογώνιο: Τι λένε οι πηγές για τις διαστάσεις της

## DESC
- 0: Σε ορθογώνιο 1×2 και 1×3 εγγεγραμμένο σε κύκλο, δύο τμήματα της ίδιας χορδής έχουν λόγο τη χρυσή τομή· ακολουθεί η απόδειξη.
- 1: Ένα άπειρο άθροισμα με περιττούς αριθμητές και δυνάμεις του χρυσού αριθμού φ στους παρονομαστές.
- 2: Το 75 γράφεται ως άθροισμα τεσσάρων παρενθέσεων με δυνάμεις του φ, και κάθε παρένθεση είναι αριθμός Lucas.
- 3: Βήμα προς βήμα απόδειξη του τύπου του Binet, με αφαίρεση δύο σχέσεων για τις δυνάμεις του φ και του 1 − φ.
- 4: Η απόδειξη του τύπου του Binet για τους αριθμούς Fibonacci σε μία εικόνα.
- 5: Η αναδρομική ακολουθία Fibonacci, η σχέση της με την αρχαία ινδική ποίηση και ο κλειστός τύπος του Binet με τη χρυσή τομή.
- 6: Χρυσή λέγεται η έλλειψη που οι άξονές της έχουν λόγο τη χρυσή τομή· δείτε τη μαζί με τους δύο κύκλους της.
- 7: Κινούμενη εικόνα όπου τετράγωνα με λόγο πλευρών φ στρέφονται, γεμίζουν ένα χρυσό ορθογώνιο και σχηματίζουν σπείρα.
- 8: Στο σύμβολο Γιν και Γιανγκ με ακτίνα 1 εμφανίζονται τα μήκη φ και 1/φ· η απόδειξη χρησιμοποιεί μόνο το Πυθαγόρειο θεώρημα.
- 9: Ανακλώντας ένα κανονικό πεντάγωνο στις πλευρές του σχηματίζεται αστέρι που κόβει τις πλευρές σε χρυσή τομή.
- 10: Παρουσίαση της εκπομπής Terra Incognita για τον αριθμό Φ, το όνομά του και τη σχέση του με τον Φειδία.
- 11: Οι ακέραιοι 1, 3, 4, 7, 11, 18 ως αθροίσματα και διαφορές δυνάμεων του χρυσού αριθμού φ.
- 12: Οι παραστάσεις φⁿ ± φ⁻ⁿ με εναλλασσόμενο πρόσημο δίνουν ακέραιους, τους αριθμούς Lucas· εξηγούμε γιατί.
- 13: Η διαίρεση ενός τμήματος σε άκρο και μέσο λόγο οδηγεί σε δευτεροβάθμια εξίσωση με λύση τη χρυσή τομή.
- 14: Πώς υπολογίζεται η ακριβής τιμή του συν144° με τη χρυσή τομή, από την εξίσωση που ικανοποιεί το συν36°.
- 15: Σύντομο βίντεο του OpenLearn (Open University) με θέμα τον αριθμό π, μαζί με τον ορισμό του.
- 16: Κανονικό εξάγωνο και πεντάγωνο με κοινή πλευρά 1: δύο σχέσεις των αποστημάτων τους με τον φ και η απόδειξή τους.
- 17: Το Πυθαγόρειο θεώρημα στο ορθογώνιο τρίγωνο με πλευρές 1, √φ, φ δίνει την εξίσωση και την τιμή της χρυσής τομής.
- 18: Τρεις ίσοι κύκλοι διαμέτρου 1 στη σειρά και μια υποτείνουσα √5 αρκούν για να κατασκευαστούν τα μήκη φ και 1/φ.
- 19: Έξι άπειρα αθροίσματα με δυνάμεις του χρυσού αριθμού φ και σύντομες αποδείξεις με γνωστές δυναμοσειρές.
- 20: Μια άπειρη αλυσίδα από τετραγωνικές ρίζες του 1 και το ερώτημα ποια είναι η τιμή της.
- 21: Μια ταυτότητα που συνδέει τον χρυσό αριθμό φ με τη φανταστική μονάδα i, με εξήγηση από τον τύπο του De Moivre.
- 22: Επτά φωτογραφίες φυτών με σχεδιασμένα τμήματα και τους λόγους τους, και πόσο κοντά είναι στην πραγματικότητα στον φ.
- 23: Ορισμός της χρυσής γωνίας: η επίκεντρη γωνία του μικρότερου τόξου όταν ο κύκλος χωρίζεται σε χρυσή τομή.
- 24: Ορισμός και πολική εξίσωση της χρυσής σπείρας, και τι δείχνουν οι μετρήσεις για τα φύλλα και το κέλυφος του ναυτίλου.
- 25: Το κείμενο για τη χρυσή τομή από το βιβλίο καθηγητή της Γ΄ Γυμνασίου, με τους κύριους τύπους και τρεις διορθώσεις.
- 26: Η χρυσή τομή προσεγγίζεται από κλάσματα δυσκολότερα από κάθε άλλον αριθμό· το εξηγούν το συνεχές κλάσμα της και ο Hurwitz.
- 27: Σε τρία βήματα, με τη διαγώνιο √5 ενός ορθογωνίου 2×1, κατασκευάζεται ορθογώνιο με λόγο πλευρών φ.
- 28: Ο λογάριθμος της χρυσής τομής γραμμένος ως ορισμένο ολοκλήρωμα από 0 έως 1/2.
- 29: Μια γεωμετρική μάσκα αναλογιών σχεδιασμένη πάνω σε πρόσωπο ζωγραφικού πίνακα.
- 30: Ένα σχέδιο στο ύφος του Mondrian κρύβει απόδειξη του Πυθαγόρειου θεωρήματος και τον λόγο φ.
- 31: Τι είναι ο χρυσός αριθμός Φ και ποιοι από τους ισχυρισμούς για το σώμα, τον Παρθενώνα και την τέχνη στέκουν.
- 32: Τα πρώτα 100.000 δεκαδικά ψηφία της χρυσής τομής φ = (1+√5)/2, ελεγμένα με υπολογιστή.
- 33: Τέσσερις παραβολές στο ίδιο σύστημα αξόνων και οι ρίζες που σχετίζονται με τον φ και τον 1/φ.
- 34: Μαθητική εργασία του 1ου ΓΕΛ Ξάνθης για τη σχέση της χρυσής τομής και των μαθηματικών με τη μουσική.
- 35: Άσκηση Άλγεβρας με δυνάμεις του φ = (√5 − 1)/2, με αναλυτική λύση που αποφεύγει τα δεκαδικά.
- 36: Το άθροισμα π⁴ + π⁵ είναι εντυπωσιακά κοντά στο e⁶· δείτε τα ψηφία και γιατί πρόκειται για σύμπτωση.
- 37: Τέσσερις παραβολές στο ίδιο σχήμα: δύο χωρίς ρίζες και δύο που τέμνουν τον άξονα στα σημεία ±φ και ±1/φ.
- 38: Ένα άπειρο άθροισμα με περιττές δυνάμεις του χρυσού αριθμού φ.
- 39: Από τον άκρο και μέσο λόγο του Ευκλείδη και τη διαιρεμένη γραμμή του Πλάτωνα ως τον Πατσιόλι, σε κείμενο του Scott Olsen.
- 40: Βίντεο για τη χρυσή τομή στη Μεγάλη Πυραμίδα της Γκίζας, με σύντομη εξήγηση του τριγώνου 1, √φ, φ.
- 41: Το σχήμα του ορθογωνίου τριγώνου με πλευρές 1, √φ και φ, που συνδέει το Πυθαγόρειο με τη χρυσή τομή.
- 42: Τι είναι το συνεχές κλάσμα, πώς προσεγγίζει το √14 και ποιο είναι το συνεχές κλάσμα της χρυσής τομής, με λύση.
- 43: Ορισμός του χρυσού αριθμού φ, σχέση με τους Fibonacci, τι ισχύει για τον Παρθενώνα και την τέχνη, και χρονολόγιο.
- 44: Το ορθογώνιο τρίγωνο με πλευρές 1, √φ, φ σε γεωμετρική πρόοδο, η οπτική του απόδειξη και η ιστορία του ονόματος.
- 45: Στο χρυσό παράθυρο του Kocik ένας κύκλος εφάπτεται σε πέντε ημικύκλια με μήκη που είναι δυνάμεις του φ.
- 46: Η εφαπτομένη του μικρότερου από τρεις ομόκεντρους κύκλους τέμνει τους άλλους δύο σε τμήματα με λόγο φ.
- 47: Με διαδοχικές εφαρμογές της φ² = φ + 1, η όγδοη δύναμη του φ γράφεται με αριθμούς Fibonacci.
- 48: Πώς ένα χρυσό ορθογώνιο χωρίζεται σε τετράγωνο και μικρότερο χρυσό ορθογώνιο, και πώς σχηματίζεται η σπείρα.
- 49: Ο χρυσός αριθμός φ και το τετράγωνό του διαφέρουν ακριβώς κατά 1· η απόδειξη με απλές πράξεις.
- 50: Η Μόνα Λίζα του Λεονάρντο ντα Βίντσι με μια χρυσή σπείρα σχεδιασμένη πάνω της.
- 51: Μια κινούμενη εικόνα με το άπειρο συνεχές κλάσμα του χρυσού αριθμού φ.
- 52: Χρυσά ορθογώνια και σπείρες πάνω σε ένα προφίλ, και γιατί η εικόνα δεν αποδεικνύει κάτι για το πρόσωπο.
- 53: Το συνεχές κλάσμα του χρυσού αριθμού φ σε κινούμενη εικόνα, με σύνδεσμο για περισσότερα.
- 54: Ορισμός του χρυσού ρόμβου, ακριβές σχήμα, υπολογισμός των γωνιών του και τύπος για το εμβαδόν.
- 55: Από τη σχέση φ = 1 + 1/φ προκύπτει ένα άπειρο συνεχές κλάσμα με μονάδες και οι λόγοι των αριθμών Fibonacci.
- 56: Λέγεται ότι η σημαία του Τόγκο είναι χρυσό ορθογώνιο· τι δίνουν οι πηγές και πώς κατασκευάζεται ένα τέτοιο ορθογώνιο.

## DEADLINK 10 — νεκρό: το βίντεο ZpWIg_bxAM4 δεν υπάρχει πια στο YouTube (oEmbed «Not Found», μικρογραφία 404)· μένουν μόνο δύο προτάσεις, η πρώτη με ανακριβή ισχυρισμό για Πυθαγόρα/Φειδία
## DUP 1 — 8325553269806180297, 6161000980779239239, η ίδια σειρά είναι η πρώτη από τις έξι της 19, όπου υπάρχει και απόδειξη
## DUP 4 — 6925191633701812243, 3475339624403040858, ίδια εικόνα με την 3, που έχει και πηγή
## DUP 6 — 7008484538398784082, 6967323927308048711, ίδιος ορισμός και ίδιοι δύο κύκλοι· εκεί υπάρχει και το εμβαδόν του δακτυλίου
## DUP 11 — 3384463578262821422, 3513708330698122184, ίδιοι τύποι, η 12 έχει πιο καθαρή εικόνα
## DUP 20 — 5285389481761877744, 9009929919609673849, μόνο το ερώτημα √(1+√(1+…))· εκεί υπάρχει η εξήγηση από φ²=φ+1
## DUP 23 — 2386213146426378724, 5731197615093691327, μόνο ο ορισμός της χρυσής γωνίας· εκεί υπολογισμός και φυλλοταξία
## DUP 28 — 6024947045572681950, 7898123115236128274, ίδιο ολοκλήρωμα, εκεί υπάρχει η απόδειξη
## DUP 29 — 645494327009494368, 4582642976577678834, μόνο εικόνα μάσκας· εκεί εξηγείται η μάσκα Marquardt
## DUP 33 — 5571330093723456368, 1770673100534091417, ίδιο σχήμα και τριώνυμα· η 33 έχει ανταλλαγμένα τα χρώματα/ρίζες
## DUP 38 — 3599588685374278616, 6161000980779239239, η ίδια σειρά είναι η τρίτη από τις έξι της 19
## DUP 41 — 7298454609769487307, 6557962228289055530, μόνο το σχήμα 1, √φ, φ· η 44 το αναλύει
## DUP 50 — 2056648240302323326, 598854674011492758, μόνο η Μόνα Λίζα με σπείρα· εκεί εξηγείται τι τεκμηριώνεται
## DUP 51 — 2337416870355448761, 676432805506516843, μόνο το συνεχές κλάσμα του φ· η 55 το εξηγεί
## DUP 53 — 9043087260136309391, 676432805506516843, ίδιο GIF με την 51· η 55 το εξηγεί
## DUP 18 — 679853765441776800, 9074868089887603513, ίδια κατασκευή με τρεις κύκλους χωρίς απόδειξη· η 18 έχει απόδειξη και δημιουργό
## DUP 18 — 2849723404504952561, 9074868089887603513, ίδια κατασκευή με τρεις κύκλους χωρίς απόδειξη· η 18 έχει απόδειξη και δημιουργό
## DUP 46 — 3969650904933386820, 7728482595690562581, ίδια κατασκευή με ομόκεντρους κύκλους χωρίς απόδειξη· η 46 έχει απόδειξη και δημιουργό
## IMG 39 — η μοναδική εικόνα (lecturesbureau.gr) δίνει 404· αφαιρέθηκε
## IMG 43 — έξι εικόνες του lecturesbureau.gr δίνουν 404 και η εικόνα τύπου της Wikimedia έγινε LaTeX· αφαιρέθηκαν, έμεινε ο Παρθενώνας
## IMG 54 — ο ρόμβος της εικόνας έχει λόγο διαγωνίων ≈1,72 (σχεδόν √3), όχι φ· αντικαταστάθηκε με ακριβές inline SVG

## NOTES
- 15: το θέμα είναι ο π· η ετικέτα «αριθμός φ» είναι λάθος, ταιριάζει «Αριθμός π». 36: το ίδιο, ταιριάζουν «αριθμός e» και «Αριθμός π».
- 15, 40: επιβεβαιώθηκαν μόνο ο τίτλος, το κανάλι και ότι τα βίντεο υπάρχουν (oEmbed)· το περιεχόμενό τους δεν παρακολουθήθηκε.
- 47: τα μικρά GIF του γράμματος φ έγιναν LaTeX. Οι δύο μεγάλες εικόνες που δεν ήταν στα φύλλα έμειναν ως έχουν, χωρίς να τις έχω δει.
- 18, 46: δεν επαληθεύτηκε από δεύτερη πηγή η απόδοση στους Erlandsen (2006) και Kutler/Lautizar.
- 34, 43: δεν επαληθεύτηκαν το παράθεμα του Putz, το παράθεμα του Gazalé στα ελληνικά και οι τέσσερις θέσεις του Φουτάκη· επαληθεύτηκε το γενικό συμπέρασμά του (Wikipedia).
- 25: το κείμενο των σελίδων δόθηκε ως σύνοψη των μαθηματικών σημείων, όχι αυτολεξεί· οι σελίδες μένουν ως εικόνες.
- Στο blog υπάρχουν και άλλες τρεις σύντομες αναρτήσεις για το τρίγωνο 1, √φ, φ (5475095667514847458, 8254454674428283707, 6184694040961304042), εκτός παρτίδας, που θα μπορούσαν να συγχωνευθούν.
