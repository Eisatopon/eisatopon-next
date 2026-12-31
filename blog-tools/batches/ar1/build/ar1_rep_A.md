# ar1 — Άρρητοι αριθμοί (48 αναρτήσεις)

## 0 — Γιατί το 1/√2 ισούται με άπειρη σειρά με δυνάμεις του π/4;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;">Ο τύπος της εικόνας:
\[\frac{1}{\sqrt2}=\sum_{k=0}^{\infty}\frac{(-1)^k\left(\frac{\pi}{4}\right)^{2k}}{(2k)!}\]
Είναι η σειρά Taylor του συνημιτόνου,
\[\text{συν}\,x=\sum_{k=0}^{\infty}\frac{(-1)^k x^{2k}}{(2k)!},\]
η οποία συγκλίνει για κάθε πραγματικό \(x\). Για \(x=\frac{\pi}{4}\) το αριστερό μέλος γίνεται \(\text{συν}\,\frac{\pi}{4}=\frac{1}{\sqrt2}\).</div>
</article>
```
Evidence: αριθμητικά: 20 όροι της σειράς δίνουν 1/√2 με σφάλμα κάτω από 10⁻¹²

## 1 — Τα πρώτα 685 δεκαδικά ψηφία του άρρητου αριθμού e = 2,71828…
OLD:
```
Τα 500 πρώτα ψηφία του άρρητου και υπερβατικού αριθμού e:
```
NEW:
```
Τα πρώτα 686 ψηφία του άρρητου και υπερβατικού αριθμού e (το 2 και 685 δεκαδικά):
```
Evidence: mpmath: τα ψηφία της ανάρτησης είναι 686 και συμφωνούν όλα με τον e

## 4 — Γιατί ο √2 είναι άρρητος; Απόδειξη με ανθυφαίρεση σε ορθογώνιο τρίγωνο
OLD:
```
<span style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;">Πηγή
```
NEW:
```
<div style="text-align: justify;"><b>Η απόδειξη με λόγια.</b> Έστω ορθογώνιο τρίγωνο \(AB\Gamma\) με κάθετες πλευρές \(AB=A\Gamma=1\), άρα \(B\Gamma=\sqrt2\). Αρκεί να δείξουμε ότι οι \(B\Gamma\) και \(A\Gamma\) είναι ασύμμετρες. Σύμφωνα με την Πρόταση Χ.2 των «Στοιχείων», αυτό συμβαίνει όταν οι διαδοχικές αφαιρέσεις (ανθυφαίρεση) δεν τελειώνουν ποτέ.<br />
Παίρνουμε στη \(B\Gamma\) τμήμα \(B\Delta=A\Gamma\), οπότε \(\Delta\Gamma=\sqrt2-1\). Η κάθετη στη \(B\Gamma\) στο \(\Delta\) τέμνει την \(A\Gamma\) στο \(E\) και είναι \(\Delta E=EA=\Delta\Gamma\). Στην \(E\Gamma\) παίρνουμε \(EZ=\Delta\Gamma\) και βρίσκουμε
\[\begin{aligned}\Gamma Z&=A\Gamma-2\,\Delta\Gamma\\&=1-2(\sqrt2-1)=(\sqrt2-1)^2.\end{aligned}\]
Με τον ίδιο τρόπο
\[\begin{aligned}\Gamma\Theta&=\Delta\Gamma-2\,\Gamma Z\\&=(\sqrt2-1)-2(\sqrt2-1)^2\\&=(\sqrt2-1)^3.\end{aligned}\]
Κάθε υπόλοιπο είναι το προηγούμενο επί \(\sqrt2-1\), άρα δεν μηδενίζεται ποτέ. Η διαδικασία δεν τερματίζεται, οι \(A\Gamma\) και \(B\Gamma\) είναι ασύμμετρες και ο \(\sqrt2\) είναι άρρητος.<br />
<b>Διόρθωση:</b> στη δεύτερη εικόνα το αποτέλεσμα για τη \(\Gamma\Theta\) είναι τυπωμένο \(2(\sqrt2-1)^3\)· το σωστό είναι \((\sqrt2-1)^3\), όπως γράφεται και στην τρίτη εικόνα.</div>
<span style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;">Πηγή
```
Evidence: sympy: 1−2q=q² και q−2q²=q³ για q=√2−1· το κείμενο διαβάστηκε από τις τρεις εικόνες

## 5 — Γιατί ο √2 είναι άρρητος; Απόδειξη με πίνακες, ιδιοτιμές και κλάσματα
OLD:
```
<span style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;">Πηγή
```
NEW:
```
<div style="text-align: justify;"><b>Η απόδειξη με λόγια.</b> Ξεκινάμε από την ακολουθία κλασμάτων
\[\frac{\alpha_\nu}{\beta_\nu}:\quad \frac11,\ \frac32,\ \frac75,\ \frac{17}{12},\ \ldots\]
με \(\alpha_{\nu+1}=\alpha_\nu+2\beta_\nu\) και \(\beta_{\nu+1}=\alpha_\nu+\beta_\nu\). Ο πίνακας της αναδρομής έχει ιδιοτιμές \(\lambda_1=1+\sqrt2\) και \(\lambda_2=1-\sqrt2\), με ιδιοδιανύσματα \((\sqrt2,1)\) και \((-\sqrt2,1)\). Αναλύοντας το \((1,1)\) ως προς αυτά παίρνουμε
\[\begin{aligned}\alpha_\nu&=\sqrt2\left(\mu_1\lambda_1^{\nu-1}-\mu_2\lambda_2^{\nu-1}\right),\\ \beta_\nu&=\mu_1\lambda_1^{\nu-1}+\mu_2\lambda_2^{\nu-1},\end{aligned}\]
όπου \(\mu_1=\frac{1+\sqrt2}{2\sqrt2}\) και \(\mu_2=\frac{\sqrt2-1}{2\sqrt2}\). Επειδή \(0\lt\left|\frac{\lambda_2}{\lambda_1}\right|\lt1\), ο λόγος \(\frac{\alpha_\nu}{\beta_\nu}\) τείνει στο \(\sqrt2\).<br />
<b>Το τελευταίο βήμα.</b> Το όριο μόνο του δεν αποδεικνύει την αρρητότητα. Ισχύει όμως \(\alpha_\nu^2-2\beta_\nu^2=\pm1\) για κάθε \(\nu\), γιατί
\[(\alpha+2\beta)^2-2(\alpha+\beta)^2=-(\alpha^2-2\beta^2).\]
Επομένως
\[0\lt\left|\alpha_\nu-\beta_\nu\sqrt2\right|=\frac{1}{\alpha_\nu+\beta_\nu\sqrt2}\lt\frac1{\beta_\nu}.\]
Αν ήταν \(\sqrt2=\frac pq\) με θετικούς ακεραίους \(p,q\), τότε ο ακέραιος \(\left|q\alpha_\nu-p\beta_\nu\right|\) θα ήταν θετικός και μικρότερος από \(\frac{q}{\beta_\nu}\). Για \(\beta_\nu\gt q\) αυτό είναι αδύνατο.<br />
<b>Διορθώσεις στις εικόνες:</b> ο τρίτος όρος της ακολουθίας είναι \(\frac75\), όχι \(\frac25\)· στο σύστημα για τα \(\mu_1,\mu_2\) η πρώτη εξίσωση είναι \(\sqrt2\mu_1-\sqrt2\mu_2=1\), όχι \(0\)· και στον τύπο του \((\alpha_\nu,\beta_\nu)\) το πρώτο διάνυσμα είναι \((\sqrt2,1)\).</div>
<span style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;">Πηγή
```
Evidence: sympy: οι κλειστοί τύποι δίνουν 1/1, 3/2, 7/5, 17/12, √2μ₁−√2μ₂=1· α²−2β²=±1 για 29 όρους

## 6 — Γιατί ο √2 είναι άρρητος; Απόδειξη με διαδοχικά μικρότερα τετράγωνα
OLD:
```
<span style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;">Πηγή
```
NEW:
```
<div style="text-align: justify;"><b>Η απόδειξη με λόγια.</b> Έστω ότι ο \(\sqrt2\) είναι ρητός. Τότε η διαγώνιος \(A\Gamma\) και η πλευρά \(AB\) του τετραγώνου \(AB\Gamma\Delta\) έχουν κοινή μονάδα μέτρησης \(AE\), δηλαδή
\[A\Gamma=\rho\cdot AE,\qquad AB=\lambda\cdot AE,\]
με \(\rho\gt\lambda\) θετικούς ακεραίους. Πάνω στη \(\Gamma A\) παίρνουμε \(\Gamma Z=AB\) και φέρνουμε κάθετη στην \(A\Gamma\) στο \(Z\), που τέμνει την \(AB\) στο \(H\). Τότε
\[AZ=A\Gamma-AB=(\rho-\lambda)\,AE=\mu\cdot AE.\]
Τα τρίγωνα \(\Gamma ZH\) και \(\Gamma BH\) είναι ίσα, άρα \(HZ=HB\). Το \(AZH\) είναι ορθογώνιο και ισοσκελές, οπότε \(AZ=ZH=HB\) και
\[AH=AB-HB=(\lambda-\mu)\,AE.\]
Έτσι το τετράγωνο \(AZH\Theta\) έχει πλευρά \(AZ\) και διαγώνιο \(AH\) που είναι επίσης πολλαπλάσια του \(AE\), ενώ η πλευρά του είναι μικρότερη από το μισό της \(AB\). Επαναλαμβάνοντας την κατασκευή φτάνουμε σε τετράγωνο με διαγώνιο μικρότερη από \(AE\) και ταυτόχρονα θετικό πολλαπλάσιο του \(AE\), άτοπο. Άρα ο \(\sqrt2\) είναι άρρητος.<br />
<b>Διόρθωση:</b> στην εικόνα γράφεται ότι η κάθετη τέμνει την \(AB\) στο σημείο «Ν»· πρόκειται για το \(H\) του σχήματος.</div>
<span style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;">Πηγή
```
Evidence: έλεγχος: AZ/AB=√2−1≈0,414<1/2 και AH/AZ=√2· το κείμενο διαβάστηκε από τις δύο εικόνες

## 7 — Η γεωμετρική απόδειξη του Tennenbaum ότι ο √2 είναι άρρητος
OLD:
```
<div style="text-align: justify;">Proofs are the bedrock of mathematics. It’s how we know that every rule and theorem we use holds true. Without the logical rigor of proofs, math would be a bunch of wishy-washy assumptions. Proofs come in all shapes and sizes. Some are long and arduous discernible by very few, others stand on such fundamental logic most anyone could reproduce them with a little motivation.<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://miro.medium.com/v2/resize:fit:4320/1*VrM-4KAqHfNAC_Ma0XjOng.jpeg" alt="Prove Square Root 2 is Irrational"/></div></div><div style="text-align: justify;">One such classic proof of number theory and analysis is demonstrating that irrational numbers exist, most commonly that the square root of $2$ is irrational. Now there are many ways to prove this result, and I’ve talked about this before…but that was before I encountered Tennenbaum’s proof. 
```
NEW:
```
<div style="text-align: justify;">Ότι ο \(\sqrt2\) είναι άρρητος αποδεικνύεται με πολλούς τρόπους. Μία από τις πιο σύντομες αποδείξεις είναι γεωμετρική και αποδίδεται στον Αμερικανό μαθηματικό Stanley Tennenbaum, που τη βρήκε ως φοιτητής στις αρχές της δεκαετίας του 1950. Έγινε ευρύτερα γνωστή πολύ αργότερα, μέσα από το βιβλίο «Power» του 2006.</div>
<div style="text-align: justify;">
```
Evidence: Wikipedia, «Stanley Tennenbaum» και «Square root of 2»: δεκαετία 1950, βιβλίο Power (2006)· το «1990’s» του αγγλικού κειμένου δεν επιβεβαιώνεται

## 7 — Η γεωμετρική απόδειξη του Tennenbaum ότι ο √2 είναι άρρητος
OLD:
```
A magnificently clever, yet straight-forward proof of irrationality. Using a basic understanding of geometry we can logically show that square root 2 is irrational. It’s quite a fun little proof!</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Interestingly, this proof has been largely overlooked historically. Perhaps that’s because our problem is an ancient problem that’s been solved many times over, yet this proof wasn’t concocted until the mid-twentieth century by American mathematician Stanley Tennenbaum. The proof was overlooked until the 1990’s when a past student of Tennenbaum’s published it in a book on the power of mathematics. Finally, the proof began to be appreciated for its beauty and simplicity. Watch or read on!!</div><div style="text-align: justify;"><a href="https://medium.com/i-math/a-beautiful-geometric-proof-a8275c981e1b">Read more »</a></div>

```
NEW:
```
</div>
<div style="text-align: center;"><svg viewBox="0 0 300 290" width="300" style="max-width:100%;height:auto;" role="img" aria-label="Τετράγωνο πλευράς a με δύο τετράγωνα πλευράς b σε απέναντι γωνίες, που επικαλύπτονται σε κεντρικό τετράγωνο πλευράς 2b − a"><rect x="40" y="16" width="238" height="238" fill="#ffffff" stroke="#263238" stroke-width="2"/><rect x="40" y="16" width="168" height="168" fill="#1e88e5" fill-opacity="0.35" stroke="#263238" stroke-width="1.5"/><rect x="110" y="86" width="168" height="168" fill="#1e88e5" fill-opacity="0.35" stroke="#263238" stroke-width="1.5"/><g font-family="Arial, sans-serif" font-size="15" fill="#263238" text-anchor="middle"><text x="159" y="140">2b − a</text><text x="243" y="56">a − b</text><text x="75" y="224">a − b</text><text x="159" y="276">a</text><text x="26" y="105">b</text></g></svg></div>
<div style="text-align: justify;"><b>Απόδειξη.</b> Έστω ότι \(\sqrt2=\frac ab\) με θετικούς ακεραίους και με τον μικρότερο δυνατό \(a\). Τότε \(a^2=b^2+b^2\), δηλαδή ένα τετράγωνο πλευράς \(a\) έχει το ίδιο εμβαδόν με δύο τετράγωνα πλευράς \(b\).<br />
Βάζουμε τα δύο μικρά τετράγωνα σε απέναντι γωνίες του μεγάλου. Επικαλύπτονται σε ένα κεντρικό τετράγωνο πλευράς \(2b-a\) και αφήνουν ακάλυπτα δύο γωνιακά τετράγωνα πλευράς \(a-b\). Αφού τα συνολικά εμβαδά είναι ίσα, ό,τι μετρήθηκε δύο φορές ισούται με ό,τι έμεινε ακάλυπτο:
\[(2b-a)^2=2(a-b)^2.\]
Οι αριθμοί \(2b-a\) και \(a-b\) είναι θετικοί ακέραιοι, γιατί \(b\lt a\lt2b\), και ισχύει \(\sqrt2=\frac{2b-a}{a-b}\) με \(2b-a\lt a\). Αυτό αντιφάσκει με την επιλογή του μικρότερου \(a\). Άρα ο \(\sqrt2\) είναι άρρητος.</div>
<div style="text-align: justify;">Πηγή της αρχικής ανάρτησης (στα αγγλικά): <a href="https://medium.com/i-math/a-beautiful-geometric-proof-a8275c981e1b">A Beautiful Geometric Proof, Medium</a></div>

```
Evidence: sympy: αν a²=2b² τότε (2b−a)²−2(a−b)²=0· SVG με a=17, b=12 (238, 168, 98, 70 px)

## 9 — Η √2 είναι άρρητη: Βίντεο απόδειξης με αφορμή την Taylor Swift
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;">Το βίντεο είναι από το κανάλι Mr. Schuler στο YouTube, με αγγλικό τίτλο που σημαίνει «Η Taylor Swift ΑΠΟΔΕΙΚΝΥΕΙ ότι η τετραγωνική ρίζα του 2 είναι άρρητη». Το εξώφυλλο γράφει «Proof that √2 is Irrational» πάνω από γνωστές φωτογραφίες της τραγουδίστριας με μαθηματικά σύμβολα. Η πρόταση λέει ότι δεν υπάρχουν ακέραιοι \(p,q\) με \(\sqrt2=\frac pq\). Τη συνηθισμένη απόδειξη με άτοπο θα τη βρείτε γραμμένη <a href="https://www.eisatopon.gr/2012/01/o-sqrt2-1.html">εδώ</a>.</div>
</article>
```
Evidence: YouTube oEmbed (τίτλος, κανάλι Mr. Schuler) και εξώφυλλο που άνοιξα· το βίντεο δεν το είδα

## 12 — Γιατί 1/(√2 − 1) = √2 + 1; Ρητοποίηση με συζυγή παράσταση
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;">Η ισότητα της εικόνας:
\[\frac{1}{\sqrt2-1}=\sqrt2+1\]
Πολλαπλασιάζουμε αριθμητή και παρονομαστή με τη συζυγή παράσταση \(\sqrt2+1\):
\[\begin{aligned}\frac{1}{\sqrt2-1}&=\frac{\sqrt2+1}{(\sqrt2-1)(\sqrt2+1)}\\&=\frac{\sqrt2+1}{2-1}=\sqrt2+1.\end{aligned}\]
Δηλαδή ο αντίστροφος του \(\sqrt2-1\) διαφέρει από αυτόν κατά \(2\) ακριβώς, παρότι και οι δύο αριθμοί είναι άρρητοι.</div>
</article>
```
Evidence: (√2−1)(√2+1)=1 και (√2+1)−(√2−1)=2

## 18 — Πόσες ημέρες έχει το έτος και πόσο σφάλμα κάνει το Γρηγοριανό ημερολόγιο;
OLD:
```
Για κάθε περιστροφή γύρω απ' τον ήλιο η γη ολοκληρώνει ν περιστροφές γύρω από τον εαυτό της. O αριθμός ν είναι άρρητος και περίπου ίσος με 365,2422. Aυτό σημαίνει ότι ένα έτος δεν έχει 365 ούτε 366 ημέρες ,αλλά άρρητο πλήθος ημερών και επομένως δεν είναι δυνατόν να υπάρξει απόλυτα ακριβές ημερολόγιο.
```
NEW:
```
Όσο η Γη κάνει μία περιφορά γύρω από τον Ήλιο, από τη μία άνοιξη ως την επόμενη, περνούν κατά μέσο όρο περίπου 365,2422 ημέρες. Ο αριθμός αυτός προκύπτει από μετρήσεις και αλλάζει ελαφρά με τους αιώνες, οπότε δεν έχει νόημα να τον χαρακτηρίσουμε ρητό ή άρρητο. Το σημαντικό είναι ότι δεν είναι ακέραιος: το έτος δεν έχει ακριβώς 365 ούτε 366 ημέρες, και γι’ αυτό κάθε ημερολόγιο χρειάζεται δίσεκτα έτη.
```
Evidence: Wikipedia «Tropical year»: 365,24219 ημέρες το 2000, με αργή μεταβολή· μετρημένο μέγεθος δεν αποδεικνύεται άρρητο

## 18 — Πόσες ημέρες έχει το έτος και πόσο σφάλμα κάνει το Γρηγοριανό ημερολόγιο;
OLD:
```
Tο ημερολόγιο που χρησιμοποιεί ο δυτικός κόσμος -το Γρηγοριανό ημερολόγιο - προσεγγίζει τον άρρητο αριθμό ν με τον αριθμό 365,2425. Eπομένως το Γρηγοριανό ημερολόγιο κάνει κάθε χρόνο ένα σφάλμα περίπου 0,0003 ημερών, δηλαδή περίπου 26 δευτερολέπτων.
```
NEW:
```
Το Γρηγοριανό ημερολόγιο, που χρησιμοποιεί ο δυτικός κόσμος, έχει 97 δίσεκτα έτη σε κάθε 400 χρόνια. Το μέσο έτος του έχει 365 + 97/400 = 365,2425 ημέρες. Επομένως κάνει κάθε χρόνο σφάλμα περίπου 0,0003 ημερών, δηλαδή περίπου 27 δευτερολέπτων.
```
Evidence: (365,2425−365,24219)·86400=26,8 δευτερόλεπτα

## 19 — Μικρό θεώρημα του Fermat: Η επιστολή του 1640 και οι αριθμοί Carmichael
OLD:
```
Ο $n$ διαιρεί το $α^n – α$ για όλους
```
NEW:
```
Ένας σύνθετος $n$ διαιρεί το $α^n – α$ για όλους
```
Evidence: Wikipedia «Carmichael number»: το κριτήριο αφορά σύνθετο n

## 19 — Μικρό θεώρημα του Fermat: Η επιστολή του 1640 και οι αριθμοί Carmichael
OLD:
```
8.241 αριθμούς Carmichael μέχρι το $10^12$, 19279 μέχρι το $10^13$, 44706 μέχρι το $10^14$ και 105212 μέχρι το $10^15$
```
NEW:
```
8.241 αριθμούς Carmichael μέχρι το $10^{12}$, 19.279 μέχρι το $10^{13}$, 44.706 μέχρι το $10^{14}$ και 105.212 μέχρι το $10^{15}$
```
Evidence: OEIS A055553: 8241, 19279, 44706, 105212· διορθώθηκαν οι εκθέτες

## 21 — Γιατί η √3 είναι άρρητος αριθμός; Απόδειξη με άτοπο βήμα προς βήμα
OLD:
```
Να αποδειχθεί ότι η τυετραγωνκή ρίζα $\sqrt{3}$​&nbsp;είναι άρρητος αριθμός, δηλαδή δεν μπορεί να εκφραστεί ως λόγος δύο ακεραίων <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mi mathvariant="normal">/</mi><mi>b</mi></mrow><annotation encoding="application/x-tex">a/b</annotation></semantics></math></span></span>.</p>
```
NEW:
```
Να αποδειχθεί ότι η τετραγωνική ρίζα \(\sqrt3\) είναι άρρητος αριθμός, δηλαδή δεν μπορεί να εκφραστεί ως λόγος δύο ακεραίων \(\frac ab\).</p>
```
Evidence: ορθογραφία και κατάλοιπα LaTeX

## 21 — Γιατί η √3 είναι άρρητος αριθμός; Απόδειξη με άτοπο βήμα προς βήμα
OLD:
```
<p data-end="385" data-start="331">Υποθέτουμε ότι <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msqrt><mn>3</mn></msqrt></mrow><annotation encoding="application/x-tex">\sqrt{3}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord sqrt"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span> είναι ρητός αριθμός:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msqrt><mn>3</mn></msqrt><mo>=</mo><mfrac><mi>a</mi><mi>b</mi></mfrac><mo separator="true">,</mo></mrow></semantics></math></span></span></span><p data-end="497" data-start="414">όπου <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo separator="true">,</mo><mi>b</mi></mrow><annotation encoding="application/x-tex">a,b</annotation></semantics></math></span></span>&nbsp;είναι ακέραιοι χωρίς κοινό διαιρέτη (το κλάσμα είναι σε απλή μορφή).
```
NEW:
```
<p>Υποθέτουμε ότι ο \(\sqrt3\) είναι ρητός αριθμός:</p>
\[\sqrt3=\frac ab,\]
<p>όπου \(a,b\) είναι θετικοί ακέραιοι χωρίς κοινό διαιρέτη μεγαλύτερο του 1 (το κλάσμα είναι ανάγωγο).
```
Evidence: ίδιο περιεχόμενο σε καθαρή LaTeX

## 21 — Γιατί η √3 είναι άρρητος αριθμός; Απόδειξη με άτοπο βήμα προς βήμα
OLD:
```
<p data-end="527" data-start="499">Αν υψώσουμε στο τετράγωνο:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mtable width="100%"><mtr><mtd width="50%"></mtd><mtd><mrow><mn>3</mn><mo>=</mo><mfrac><msup><mi>a</mi><mn>2</mn></msup><msup><mi>b</mi><mn>2</mn></msup></mfrac><mspace width="1em"></mspace><mo>⇒</mo><mspace width="1em"></mspace><msup><mi>a</mi><mn>2</mn></msup><mo>=</mo><mn>3</mn><msup><mi>b</mi><mn>2</mn></msup><mi mathvariant="normal">.</mi></mrow></mtd><mtd width="50%"></mtd><mtd><mtext>(1)</mtext></mtd></mtr></mtable><annotation encoding="application/x-tex">3=\frac{a^2}{b^2}\quad \Rightarrow \quad a^2=3b^2. \tag{1}</annotation></semantics></math></span></span></span><p data-end="751" data-start="596">Από την (1) προκύπτει ότι το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mi>a</mi><mn>2</mn></msup></mrow><annotation encoding="application/x-tex">a^2</annotation></semantics></math></span></span>&nbsp;είναι πολλαπλάσιο του 3, άρα και το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi></mrow><annotation encoding="application/x-tex">a</annotation></semantics></math></span></span>&nbsp;είναι πολλαπλάσιο του 3 (θεώρημα για τους πρώτους). Έστω <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo>=</mo><mn>3</mn><mi>k</mi></mrow><annotation encoding="application/x-tex">a=3k</annotation></semantics></math></span></span>.<br data-end="744" data-start="741" />
Τότε:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">(</mo><mn>3</mn><mi>k</mi><msup><mo stretchy="false">)</mo><mn>2</mn></msup><mo>=</mo><mn>3</mn><msup><mi>b</mi><mn>2</mn></msup><mspace width="1em"></mspace><mo>⇒</mo><mspace width="1em"></mspace><mn>9</mn><msup><mi>k</mi><mn>2</mn></msup><mo>=</mo><mn>3</mn><msup><mi>b</mi><mn>2</mn></msup><mspace width="1em"></mspace><mo>⇒</mo><mspace width="1em"></mspace><msup><mi>b</mi><mn>2</mn></msup><mo>=</mo><mn>3</mn><msup><mi>k</mi><mn>2</mn></msup><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span><p data-end="883" data-start="840">Άρα και το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>b</mi></mrow><annotation encoding="application/x-tex">b</annotation></semantics></math></span></span>&nbsp;είναι πολλαπλάσιο του 3.</p>
<p data-end="1039" data-start="885">Συνεπώς τόσο το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi></mrow><annotation encoding="application/x-tex">a</annotation></semantics></math></span></span>&nbsp;όσο και το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>b</mi></mrow><annotation encoding="application/x-tex">b</annotation></semantics></math></span></span>&nbsp;έχουν κοινό παράγοντα το 3, σε αντίθεση με την αρχική μας υπόθεση ότι <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac><mi>a</mi><mi>b</mi></mfrac></mrow><annotation encoding="application/x-tex">\tfrac{a}{b}</annotation></semantics></math></span></span>&nbsp;είναι πλήρως απλοποιημένο.</p>
<p data-end="1107" data-start="1041">Η αντίφαση αυτή δείχνει ότι η υπόθεση ήταν λανθασμένη. Επομένως:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msqrt><mn>3</mn></msqrt><mtext>&nbsp;είναι άρρητος αριθμός</mtext><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span>

```
NEW:
```
<p>Αν υψώσουμε στο τετράγωνο:</p>
\[3=\frac{a^2}{b^2}\quad\Rightarrow\quad a^2=3b^2.\]
<p style="text-align: justify;">Άρα το \(a^2\) είναι πολλαπλάσιο του 3. Επειδή ο 3 είναι πρώτος, και ο \(a\) είναι πολλαπλάσιο του 3. Έστω \(a=3k\). Τότε:</p>
\[9k^2=3b^2\quad\Rightarrow\quad b^2=3k^2.\]
<p style="text-align: justify;">Άρα και ο \(b\) είναι πολλαπλάσιο του 3. Οι \(a\) και \(b\) έχουν λοιπόν κοινό παράγοντα το 3, σε αντίθεση με την υπόθεση ότι το \(\frac ab\) είναι ανάγωγο.</p>
<p style="text-align: justify;">Η αντίφαση δείχνει ότι η υπόθεση ήταν λανθασμένη. Επομένως ο \(\sqrt3\) είναι άρρητος αριθμός.</p>

```
Evidence: η απόδειξη ελέγχθηκε βήμα προς βήμα· αφαιρέθηκαν διπλά σύμβολα και αόρατοι χαρακτήρες

## 22 — Τα δόντια του καρχαρία: Κατασκευή τετραγωνικών ριζών με κύκλους
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><b>Γιατί εμφανίζονται οι ρίζες.</b> Ο πρώτος κύκλος, με κέντρο \((0,0)\) και ακτίνα 1, περνά από το \((0,1)\) και τέμνει την ευθεία \(y=0\) στο \((1,0)\). Κάθε επόμενος κύκλος περνά από το τελευταίο σημείο και έχει κέντρο το άλλο από τα δύο κέντρα. Αν το τελευταίο σημείο έχει τετμημένη \(\sqrt n\), απέχει από το νέο κέντρο κατακόρυφα 1 και οριζόντια \(\sqrt n\), άρα η νέα ακτίνα είναι
\[\sqrt{(\sqrt n)^2+1^2}=\sqrt{n+1}.\]
Ο νέος κύκλος τέμνει την ευθεία που περνά από το κέντρο του στο σημείο με τετμημένη \(\sqrt{n+1}\). Έτσι οι ρίζες των αρτίων \(\sqrt2,\sqrt4,\sqrt6,\ldots\) βρίσκονται πάνω στη \(y=1\) και οι \(\sqrt1,\sqrt3,\sqrt5,\ldots\) πάνω στη \(y=0\).</div>
</article>
```
Evidence: αναλυτικά: ακτίνες 1, √2, √3, 2 με τομές (1,0), (√2,1), (√3,0), (2,1), όπως στην εικόνα

## 23 — Δέκα αποδείξεις ότι ο √2 είναι άρρητος: Άρθρο της Μαθηματικής Επιθεώρησης
OLD:
```
Από το τεύχος 63 του περιοδικού Μαθηματική Επιθεώρηση.
```
NEW:
```
Το άρθρο του Χρήστου Δ. Στατερά, «Η πρώτη μεγάλη κρίση στην ιστορία των Μαθηματικών. Ο αριθμός √2 είναι άρρητος. Δέκα διαφορετικές αποδείξεις», είναι από το τεύχος 63 (2005) του περιοδικού Μαθηματική Επιθεώρηση. Ξεκινά με μια εισαγωγή για τους Πυθαγόρειους και τα ασύμμετρα μεγέθη και τελειώνει με βιβλιογραφία.<br />
Αποδείξεις του άρθρου που θα βρείτε και σε ξεχωριστές αναρτήσεις: <a href="https://www.eisatopon.gr/2012/01/o-sqrt2-1.html">με άρτιους και περιττούς</a>, <a href="https://www.eisatopon.gr/2012/01/o-sqrt2-2.html">με πρώτους παράγοντες</a>, <a href="https://www.eisatopon.gr/2012/01/o-sqrt2-4.html">με διαφορά τετραγώνων</a>, <a href="https://www.eisatopon.gr/2012/01/o-sqrt2-5.html">με ρητές ρίζες πολυωνύμου</a>, <a href="https://www.eisatopon.gr/2012/01/o-sqrt2-6.html">με τον ελάχιστο ακέραιο</a>, <a href="https://www.eisatopon.gr/2012/01/o-sqrt2-7.html">με γραμμική άλγεβρα</a>, <a href="https://www.eisatopon.gr/2012/01/o-sqrt2-8.html">με διαδοχικά τετράγωνα</a>, <a href="https://www.eisatopon.gr/2012/01/o-sqrt2-9.html">με άπειρη κάθοδο</a> και <a href="https://www.eisatopon.gr/2012/01/o-sqrt2-10.html">με ανθυφαίρεση σε ορθογώνιο τρίγωνο</a>.
```
Evidence: άνοιξα το PDF (12 σελίδες, σ. 115–126): συγγραφέας, τεύχος 63, 2005, δέκα αποδείξεις

## 24 — Σπείρα του Θεόδωρου: Κατασκευή των ριζών και γιατί σταμάτησε στο √17
OLD:
```
— δάσκαλο του Πλάτωνα —
```
NEW:
```
— κατά την παράδοση δάσκαλο του Πλάτωνα —
```
Evidence: Wikipedia «Theodorus of Cyrene»: η μαθητεία του Πλάτωνα χαρακτηρίζεται αμφίβολη παράδοση

## 24 — Σπείρα του Θεόδωρου: Κατασκευή των ριζών και γιατί σταμάτησε στο √17
OLD:
```
<strong>Σημείωση:</strong> Η σπείρα συχνά αποδίδεται εσφαλμένα σε άλλους μαθηματικούς σε
δημοφιλείς αναπαραγωγές — η σωστή απόδοση είναι στον <strong>Θεόδωρο τον Κυρηναίο</strong>, όχι
σε άλλον αρχαίο Έλληνα μαθηματικό.
```
NEW:
```
<strong>Σημείωση:</strong> Για την αρρητότητα των ριζών ως το 17 έχουμε τη μαρτυρία του πλατωνικού «Θεαίτητου». Το ότι ο Θεόδωρος χρησιμοποίησε αυτή τη σπείρα είναι εικασία. Μέχρι την υποτείνουσα \(\sqrt{17}\) οι γωνίες των τριγώνων στο κέντρο έχουν άθροισμα περίπου \(351{,}2^\circ\), ενώ με το επόμενο τρίγωνο ξεπερνούν τις \(360^\circ\).
```
Evidence: Σ τοξεφ(1/√k): 351,15° για k≤16, 364,78° για k≤17· Wikipedia για τον Θεαίτητο 147d

## 28 — Πώς βρίσκουμε τα √2, √3 και √5 με δύο ίσους κύκλους σε πλέγμα;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><b>Τι δείχνει το σχήμα.</b> Δύο κύκλοι ακτίνας 1, ο ένας με κέντρο πάνω στον άλλο, μέσα σε πλέγμα με βήμα 1.<br />
• \(\sqrt1\): η ακτίνα, όσο και το βήμα του πλέγματος.<br />
• \(\sqrt2\): η διαγώνιος τετραγώνου πλευράς 1.<br />
• \(\sqrt3\): η κοινή χορδή των κύκλων. Απέχει \(\frac12\) από κάθε κέντρο, άρα έχει μήκος \(2\sqrt{1-\frac14}=\sqrt3\).<br />
• \(\sqrt4\): η διάμετρος.<br />
• \(\sqrt5\): η υποτείνουσα ορθογωνίου τριγώνου με κάθετες πλευρές 1 και 2.<br />
Από τα πέντε μήκη, τα \(\sqrt1=1\) και \(\sqrt4=2\) είναι ρητά και τα υπόλοιπα άρρητα.</div>
</article>
```
Evidence: συντεταγμένες από την εικόνα: κέντρα σε απόσταση 1, χορδή √3, τμήμα (1,2) μήκους √5

## 31 — Άπειρες σειρές και άπειρα γινόμενα που δίνουν τη √2 και το 1/√2
OLD:
```
<b>[1]</b>. $1 + \sum_{n=1}^{\infty} \dfrac{(-1)^{n-1}}{2^{2n}(2n-1)} \binom{2n}{n}=$&nbsp;<div style="text-align: right;">$= 1 + \dfrac{1}{2} - \dfrac{1}{2 \cdot 4} + \dfrac{1 \cdot 3}{2 \cdot 4 \cdot 6} - +\cdots = \sqrt{2}$</div><div style="text-align: left;"><b>[2]</b>. $1 + \sum_{n=1}^{\infty} \dfrac{(-1)^{n}}{2^{2n}} \binom{2n}{n} = $</div><div style="text-align: right;">$=1 - \dfrac{1}{2} + \dfrac{1 \cdot 3}{2 \cdot 4} - \dfrac{1 \cdot 3 \cdot 5}{2 \cdot 4 \cdot 6} + -\cdots = \dfrac{1}{\sqrt{2}}$</div>
```
NEW:
```
<div><b>[1]</b>
\[\begin{aligned}&1+\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{2^{2n}(2n-1)}\binom{2n}{n}\\&=1+\frac12-\frac{1}{2\cdot4}+\frac{1\cdot3}{2\cdot4\cdot6}-\cdots=\sqrt2\end{aligned}\]
<b>[2]</b>
\[\begin{aligned}&1+\sum_{n=1}^{\infty}\frac{(-1)^{n}}{2^{2n}}\binom{2n}{n}\\&=1-\frac12+\frac{1\cdot3}{2\cdot4}-\frac{1\cdot3\cdot5}{2\cdot4\cdot6}+\cdots=\frac{1}{\sqrt2}\end{aligned}\]</div>
```
Evidence: αριθμητικά, 20.000 όροι: [1] → √2 και [2] → 1/√2· σπάσιμο γραμμών για οθόνη 390 px

## 31 — Άπειρες σειρές και άπειρα γινόμενα που δίνουν τη √2 και το 1/√2
OLD:
```
<div style="text-align: left;"><b>[3]</b>. $\prod_{n=1}^{\infty} \left( 1 + \dfrac{(-1)^{n+1}}{2n-1} \right) =$</div><div style="text-align: right;">$= \left( 1 + \dfrac{1}{1} \right) \left( 1 - \dfrac{1}{3} \right) \left( 1 + \dfrac{1}{5} \right) \left( 1 - \dfrac{1}{7} \right) \cdots = \sqrt{2}$</div><div style="text-align: left;"><b>[4]</b>. $\prod_{n=1}^{\infty} \left( 1 - \dfrac{1}{4(2n-1)^2} \right) =$</div><div style="text-align: right;">$= \dfrac{1 \cdot 3}{2 \cdot 2} \cdot \dfrac{5 \cdot 7}{6 \cdot 6} \cdot \dfrac{9 \cdot 11}{10 \cdot 10} \cdot \dfrac{13 \cdot 15}{14 \cdot 14} \cdots = \dfrac{1}{\sqrt{2}}$</div>

```
NEW:
```
<div><b>[3]</b>
\[\begin{aligned}&\prod_{n=1}^{\infty}\left(1+\frac{(-1)^{n+1}}{2n-1}\right)\\&=\left(1+\frac11\right)\left(1-\frac13\right)\cdots=\sqrt2\end{aligned}\]
<b>[4]</b>
\[\begin{aligned}&\prod_{n=1}^{\infty}\left(1-\frac{1}{4(2n-1)^2}\right)\\&=\frac{1\cdot3}{2\cdot2}\cdot\frac{5\cdot7}{6\cdot6}\cdots=\frac{1}{\sqrt2}\end{aligned}\]</div>
<div style="text-align: justify;"><b>Από πού προκύπτουν.</b> Οι [1] και [2] είναι οι διωνυμικές σειρές των \((1+x)^{1/2}\) και \((1+x)^{-1/2}\) για \(x=1\). Ο [4] είναι το γινόμενο του συνημιτόνου
\[\text{συν}\,\frac{\pi x}{2}=\prod_{n=1}^{\infty}\left(1-\frac{x^2}{(2n-1)^2}\right)\]
για \(x=\frac12\), αφού \(\text{συν}\,\frac{\pi}{4}=\frac1{\sqrt2}\). Στον [3], κάθε ζεύγος διαδοχικών παραγόντων είναι ο αντίστροφος του αντίστοιχου παράγοντα του [4]:
\[\begin{aligned}&\left(1+\frac1{4k-3}\right)\left(1-\frac1{4k-1}\right)\\&=\frac{(4k-2)^2}{(4k-3)(4k-1)}.\end{aligned}\]</div>

```
Evidence: γινόμενα με 200.000 παράγοντες: διαφορά 3·10⁻⁶ και 2·10⁻⁷ από √2 και 1/√2· ταυτότητα ζευγών αλγεβρικά

## 32 — Είναι η ρίζα τάξης √2 του 2 ίση με τη δύναμη √2^√2; Έλεγχος με εκθέτες
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;">Είναι σωστή η ισότητα της εικόνας;
\[\sqrt[\sqrt2]{2}=\sqrt2^{\,\sqrt2}\]</div>
<details><summary>Απάντηση</summary>
<div style="text-align: justify;">Ναι, είναι αληθινή. Γράφουμε και τα δύο μέλη ως δυνάμεις του 2:
\[\begin{aligned}\sqrt[\sqrt2]{2}&=2^{\frac{1}{\sqrt2}}=2^{\frac{\sqrt2}{2}},\\ \sqrt2^{\,\sqrt2}&=\left(2^{\frac12}\right)^{\sqrt2}=2^{\frac{\sqrt2}{2}}.\end{aligned}\]
Η κοινή τιμή είναι περίπου \(1{,}6325\).</div></details>
</article>
```
Evidence: mpmath: και τα δύο μέλη 1,632526919…

## 33 — Γεωμετρική απόδειξη του Tom Apostol ότι ο √2 είναι άρρητος αριθμός
OLD:
```
<p>
Τώρα έρχεται η όμορφη γεωμετρική ιδέα. Με την κατασκευή των κατάλληλων τόξων, όπως φαίνεται στο σχήμα, μέσα από το αρχικό τρίγωνο προκύπτει <strong>ένα νέο, μικρότερο ισοσκελές ορθογώνιο τρίγωνο</strong>.
</p>
```
NEW:
```
<p>
Στο σχήμα είναι \(AB=BC=n\) και \(AC=m\). Με κέντρο το \(A\) γράφουμε τα τόξα \(BD\) και \(CE\), οπότε \(AD=AB=n\) και \(AE=AC=m\). Τα τρίγωνα \(ABC\) και \(ADE\) είναι ίσα, γιατί έχουν δύο πλευρές ίσες και κοινή τη γωνία \(A\). Άρα η γωνία στο \(D\) είναι ορθή και οι γωνίες στα \(E\) και \(C\) είναι \(45^\circ\).
</p>

<p>
Το τρίγωνο \(EBF\) είναι ορθογώνιο και ισοσκελές, άρα \(BF=BE=m-n\). Όμοια, στο ορθογώνιο ισοσκελές τρίγωνο \(FDC\) είναι \(DF=DC=m-n\), και η υποτείνουσά του είναι
</p>
<div style="margin: 18px 0px; text-align: center;">
\[
\begin{aligned}FC&=BC-BF\\&=n-(m-n)=2n-m.\end{aligned}
\]
</div>
<p>
Έτσι προκύπτει <strong>ένα νέο, μικρότερο ισοσκελές ορθογώνιο τρίγωνο</strong>, με κάθετες πλευρές \(m-n\) και υποτείνουσα \(2n-m\).
</p>
```
Evidence: sympy: (2n−m)²−2(m−n)²=0 όταν m²=2n²· τα μήκη συμφωνούν με το σχήμα

## 34 — Μπορούμε να κατασκευάσουμε το √7; Τι ισχύει με τους κύβους και τι όχι
OLD:
```
√1, √2, √3, √5, √6, √8, √10, √13, √14
```
NEW:
```
√1, √2, √3, √4, √5, √6, √8, √9, √10, √11, √12, √13, √14
```
Evidence: οι ετικέτες που διάβασα στην εικόνα

## 34 — Μπορούμε να κατασκευάσουμε το √7; Τι ισχύει με τους κύβους και τι όχι
OLD:
```
<p>
Δεν υπάρχει καμία «απαγόρευση» για το √7.
</p>

<p>
Απλώς η συγκεκριμένη κατασκευή:
</p>

<ul>
<li>παράγει μόνο ορισμένες ρίζες</li>
<li>δεν καλύπτει όλες τις δυνατές γεωμετρικές περιπτώσεις</li>
</ul>

<p>
👉 Πρόκειται για ένα όμορφο μοτίβο — όχι για μαθηματικό περιορισμό.
</p>
```
NEW:
```
<p>
Με κανόνα και διαβήτη το √7 κατασκευάζεται κανονικά. Ως απόσταση ανάμεσα σε δύο κορυφές ενός πλέγματος μοναδιαίων κύβων, όμως, δεν εμφανίζεται ποτέ, όσους κύβους κι αν προσθέσουμε.
</p>

<p>
Ο λόγος είναι ότι κάθε τέτοια απόσταση έχει τη μορφή \(\sqrt{x^2+y^2+z^2}\) με ακεραίους \(x,y,z\). Τα τετράγωνα που δεν ξεπερνούν το 7 είναι τα 0, 1 και 4. Με ένα 4 φτάνουμε το πολύ στο \(4+1+1=6\), με δύο 4 έχουμε ήδη 8, και χωρίς 4 φτάνουμε το πολύ στο 3. Άρα το 7 δεν γράφεται ως άθροισμα τριών τετραγώνων.
</p>
```
Evidence: script: τα αθροίσματα τριών τετραγώνων ως το 14 είναι όλα εκτός από το 7· το «όχι μαθηματικός περιορισμός» ήταν λάθος

## 34 — Μπορούμε να κατασκευάσουμε το √7; Τι ισχύει με τους κύβους και τι όχι
OLD:
```
<div style="background: rgb(240, 247, 255); border-left: 6px solid rgb(30, 136, 229); border-radius: 12px; margin: 30px 0px; padding: 20px;">
<h2>🚀 EisatoponAI</h2>

<p>
Αν σου αρέσουν τέτοια μαθηματικά insights:
</p>

<ul>
<li>Γρίφοι και παράδοξα</li>
<li>Γεωμετρικές κατασκευές</li>
<li>Ολυμπιακά προβλήματα</li>
</ul>

<p><strong>🌐 www.eisatopon.gr</strong></p>
<p style="color: #1e88e5; font-weight: bold;">Your Daily Experience of Math Adventures</p>
</div>
```
NEW:
```

```
Evidence: αφαίρεση διαφημιστικού κατάλοιπου

## 35 — Ο αριθμός e είναι άρρητος: Σύντομη απόδειξη με το φράγμα 11/12
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><b>Η απόδειξη της εικόνας.</b> Έστω ότι \(e=\frac mn\) με \(m,n\) θετικούς ακεραίους. Επειδή \(1+\frac1{1!}+\cdots+\frac1{k!}\to e\), ο αριθμός
\[A=n!\left(\frac mn-1-\frac1{1!}-\cdots-\frac1{n!}\right)\]
είναι θετικός. Είναι και ακέραιος, γιατί το \(n!\) απλοποιεί όλους τους παρονομαστές. Επιπλέον είναι το όριο της ακολουθίας
\[\begin{aligned}g_k={}&\frac1{n+1}+\frac1{(n+1)(n+2)}\\&+\cdots+\frac1{(n+1)\cdots(n+k)}.\end{aligned}\]
Αφού \(n\ge1\), για \(k\ge3\) ισχύει
\[\begin{aligned}g_k&\lt\frac12+\frac1{2\cdot3}+\frac1{2^3}+\cdots+\frac1{2^k}\\&\lt\frac12+\frac16+\frac14=\frac{11}{12}.\end{aligned}\]
Άρα \(0\lt A\le\frac{11}{12}\), αδύνατο για ακέραιο. Επομένως ο \(e\) είναι άρρητος.</div>
</article>
```
Evidence: κλάσματα: 1/2+1/6+1/4=11/12· για n=1, 2, 3 το άθροισμα είναι 0,718, 0,437, 0,310

## 36 — Πώς προσεγγίζουμε άρρητους αριθμούς με κλάσματα; Το π, το 22/7 και το 355/113
OLD:
```
χωρίς να χάσουμε ακρίβεια
```
NEW:
```
χωρίς να χάσουμε πολλή ακρίβεια
```
Evidence: η προσέγγιση με άλλο κλάσμα έχει πάντα σφάλμα

## 36 — Πώς προσεγγίζουμε άρρητους αριθμούς με κλάσματα; Το π, το 22/7 και το 355/113
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;">Στον ιμάντα της εικόνας φαίνονται και τα κλάσματα 99/70 ≈ 1,41429, που προσεγγίζει τη √2, και 19/7 ≈ 2,71429, που προσεγγίζει τον e. Προσοχή: στην εικόνα ο e είναι γραμμένος 2,718281822…, ενώ το σωστό είναι 2,718281828…</div>
</article>
```
Evidence: mpmath: 99/70−√2=7·10⁻⁵, 19/7−e=−0,004, e=2,718281828…

## 37 — Τα πρώτα 638 δεκαδικά ψηφία της τετραγωνικής ρίζας του 2
OLD:
```
<span class="Apple-style-span" style="font-family: sans-serif;">Για περισσότερα ψηφία, κάντε κλικ&nbsp;<a href="http://xn--2-tbo.net/">εδώ</a>.</span>
```
NEW:
```
<span class="Apple-style-span" style="font-family: sans-serif;">Παραπάνω βλέπετε τα πρώτα 638 δεκαδικά ψηφία του √2. Επειδή ο √2 είναι άρρητος, τα ψηφία δεν τελειώνουν και δεν γίνονται ποτέ περιοδικά.</span>
```
Evidence: mpmath: και τα 639 ψηφία συμφωνούν με τον √2· ο σύνδεσμος είναι νεκρός

## 38 — Τετραγωνικές ρίζες ως μήκη σε τρεις κύβους: Από το √1 ως το √11
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;">Τρεις μοναδιαίοι κύβοι στη σειρά. Η απόσταση της κάτω μπροστινής κορυφής από την κορυφή με συντεταγμένες \((x,y,z)\) είναι \(\sqrt{x^2+y^2+z^2}\), όπου \(x\le3\) και \(y,z\le1\). Έτσι εμφανίζονται οι \(\sqrt1,\sqrt2,\sqrt3,\sqrt4,\sqrt5,\sqrt6,\sqrt9,\sqrt{10},\sqrt{11}\). Για παράδειγμα, \(\sqrt{11}=\sqrt{3^2+1^2+1^2}\).<br />
Το \(\sqrt8=\sqrt{2^2+2^2}\) θα εμφανιστεί αν βάλουμε κύβους και σε δεύτερη σειρά. Το \(\sqrt7\) όχι, όσους κύβους κι αν προσθέσουμε, γιατί το 7 δεν είναι άθροισμα τριών τετραγώνων ακεραίων.</div>
</article>
```
Evidence: script: τα x²+y²+z² με x≤3, y,z≤1 είναι 1–6, 9, 10, 11· είδα έξι καρέ του GIF

## 39 — Η √5 ως άπειρη παράσταση με το 1/5 και διαδοχικά τετράγωνα
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;">Ο τύπος της εικόνας:
\[\begin{aligned}&\sqrt5=3-{}\\&10\left(\frac15+\left(\frac15+\left(\frac15+\cdots\right)^2\right)^2\right)^2\end{aligned}\]</div>
<details><summary>Απάντηση</summary>
<div style="text-align: justify;">Έστω \(x\) η τιμή της άπειρης παράστασης \(\frac15+\left(\frac15+\cdots\right)^2\). Είναι το όριο της ακολουθίας με \(x_0=0\) και \[x_{k+1}=\frac15+x_k^2,\] που είναι αύξουσα και μένει κάτω από τη μικρότερη ρίζα της
\[x=\frac15+x^2.\]
Άρα συγκλίνει σε αυτή τη ρίζα, δηλαδή \(x=\frac{5-\sqrt5}{10}\). Τότε \(x^2=x-\frac15\) και
\[\begin{aligned}3-10x^2&=3-10x+2\\&=5-(5-\sqrt5)=\sqrt5.\end{aligned}\]</div></details>
</article>
```
Evidence: mpmath: 400 επαναλήψεις δίνουν √5 με σφάλμα 10⁻⁴⁰

## 40 — Ποιος υπολόγισε το συν(2π/17) μόνο με τετραγωνικές ρίζες;
OLD:
```
υπολογιαμό
```
NEW:
```
υπολογισμό
```
Evidence: ορθογραφία

## 40 — Ποιος υπολόγισε το συν(2π/17) μόνο με τετραγωνικές ρίζες;
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;">Ο τύπος της εικόνας:
\[\begin{aligned}\text{συν}\frac{2\pi}{17}={}&\frac{-1+\sqrt{17}+\sqrt{34-2\sqrt{17}}}{16}\\&+\frac18\sqrt{17+3\sqrt{17}-A-2B},\\ A={}&\sqrt{34-2\sqrt{17}},\\ B={}&\sqrt{34+2\sqrt{17}}\end{aligned}\]</div>
<details><summary>Απάντηση</summary>
<div style="text-align: justify;">Ο Carl Friedrich Gauss. Το 1796 έδειξε ότι το κανονικό 17-γωνο κατασκευάζεται με κανόνα και διαβήτη, και τον τύπο τον έδωσε στο βιβλίο του «Disquisitiones Arithmeticae» (άρθρο 365). Η κατασκευή είναι δυνατή ακριβώς επειδή το \(\text{συν}\frac{2\pi}{17}\) γράφεται μόνο με τις τέσσερις πράξεις και τετραγωνικές ρίζες.</div></details>
</article>
```
Evidence: mpmath: ο τύπος ισχύει με σφάλμα κάτω από 10⁻¹²· Wikipedia «Heptadecagon» (1796, Disquisitiones, άρθρο 365)

## 41 — Κύβος που γυρίζει πάνω σε κορυφή: Τα μήκη √2, √3, √(2/3) και 1/√3
OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><b>Τι δείχνει η κινούμενη εικόνα.</b> Ένας κύβος ακμής 1 ισορροπεί πάνω σε μία κορυφή του και περιστρέφεται γύρω από την κατακόρυφη διαγώνιό του. Το χρωματισμένο τρίγωνο είναι ορθογώνιο, με κάθετες πλευρές την ακμή \(1\) και τη διαγώνιο έδρας \(\sqrt2\). Η υποτείνουσά του είναι η διαγώνιος του κύβου \(\sqrt3\).<br />
Το ύψος προς την υποτείνουσα είναι
\[\frac{1\cdot\sqrt2}{\sqrt3}=\sqrt{\frac23}.\]
Αυτή είναι η ακτίνα του κύκλου που διαγράφει η κορυφή καθώς γυρίζει. Η απόστασή της από το έδαφος είναι η προβολή της ακμής πάνω στη διαγώνιο:
\[\sqrt{1-\frac23}=\frac1{\sqrt3}.\]</div>
</article>
```
Evidence: sympy: √2/√3=√(2/3), 1−2/3=1/3· είδα έξι καρέ του GIF

## 42 — Γιατί το √7 χρειάζεται τέταρτη διάσταση; Πυθαγόρειο θεώρημα σε κύβους
OLD:
```
Στον τρισδιάστατο χώρο, <strong data-end="787" data-start="669">δεν υπάρχει τρόπος να φτιάξουμε ορθογώνιο τρίγωνο με κάθετες πλευρές μήκους 1, 1 και 1 που να δίνει υποτείνουσα $\sqrt{7}$</strong>.
```
NEW:
```
Ανάμεσα σε κορυφές μοναδιαίων κύβων οι αποστάσεις έχουν τη μορφή $\sqrt{x^2+y^2+z^2}$ με ακεραίους $x,y,z$, και <strong>το 7 δεν γράφεται ως άθροισμα τριών τετραγώνων</strong>: με ένα 4 φτάνουμε το πολύ στο $4+1+1=6$, ενώ με δύο 4 έχουμε ήδη 8.
```
Evidence: script: το 7 λείπει από τα αθροίσματα τριών τετραγώνων· η αρχική φράση με πλευρές 1, 1, 1 δεν είχε νόημα

## 42 — Γιατί το √7 χρειάζεται τέταρτη διάσταση; Πυθαγόρειο θεώρημα σε κύβους
OLD:
```
το $\sqrt{7}$ εμφανίζεται ως η απόσταση από το (0,0,0,0) στο (1,1,1,1).
```
NEW:
```
το $\sqrt{7}$ εμφανίζεται ως η απόσταση από το $(0,0,0,0)$ στο $(2,1,1,1)$, αφού $2^2+1^2+1^2+1^2=7$.
```
Evidence: το (1,1,1,1) απέχει √4=2, όχι √7

## 43 — Η απόδειξη του Estermann ότι ο √2 είναι άρρητος χωρίς άρτιους και περιττούς
OLD:
```
 Επαληθεύσαμε συμβολικά κάθε βήμα αυτής της απόδειξης, και είναι πλήρως ορθή.
```
NEW:
```

```
Evidence: κατάλοιπο κειμένου AI· τα βήματα ελέγχθηκαν

## 43 — Η απόδειξη του Estermann ότι ο √2 είναι άρρητος χωρίς άρτιους και περιττούς
OLD:
```
Η ίδια βασική ιδέα —η σύγκριση παρονομαστών αντί για αρτιότητα— χρησιμοποιήθηκε αργότερα και για την απόδειξη της αρρητότητας της τετραγωνικής ρίζας οποιουδήποτε μη τέλειου τετραγώνου φυσικού αριθμού.
```
NEW:
```
Η ίδια ιδέα δουλεύει για κάθε φυσικό \(n\) που δεν είναι τέλειο τετράγωνο: στη θέση του \(\sqrt2-1\) παίρνουμε τη διαφορά του \(\sqrt n\) από το ακέραιο μέρος του.
```
Evidence: Crossref: Math. Gazette 59 (408), 1975, σ. 110· γενίκευση: αν b√n ακέραιος, τότε b(√n−⌊√n⌋) μικρότερος θετικός ακέραιος

## 44 — Κατασκευή της √15 με κανόνα και διαβήτη από τέσσερις ίσους κύκλους
OLD:
```
<p data-sourcepos="28:1-28:36"><strong>3. Βρίσκοντας τα Σημεία A και B:</strong></p><ul data-sourcepos="29:1-31:0"><li data-sourcepos="29:1-29:134" style="text-align: justify;"><span class="hide-tail" style="height: 1.08em; min-width: 0.853em;"></span>Στις τομές αυτών των κύκλων μεταξύ τους ή με τους άξονες, φέρνουμε κάθετες γραμμές (όπως οι διακεκομμένες στην εικόνα μας).<br /></li>
<li data-sourcepos="30:1-31:0" style="text-align: justify;">Εντοπίζουμε τα σημεία <strong>Α</strong> και <strong>Β</strong>, που είναι οι τομές αυτών των κάθετων.&nbsp;</li>
</ul><p data-sourcepos="32:1-32:51"><strong>4. Κατασκευάζοντας τους "Μεγαλύτερους" Κύκλους:</strong></p><ul data-sourcepos="33:1-37:0">
<li data-sourcepos="33:1-35:74">Με κέντρο ξανά το <strong>O</strong>, σχεδιάζουμε δύο νέους κύκλους:
<ul data-sourcepos="34:5-35:74">
<li data-sourcepos="34:5-34:72" style="text-align: justify;">Ο <strong>πρώτος</strong> έχει ακτίνα το μήκος του ευθύγραμμου τμήματος <strong>OA</strong>.</li>
<li data-sourcepos="35:5-35:74" style="text-align: justify;">Ο <strong>δεύτερος</strong> έχει ακτίνα το μήκος του ευθύγραμμου τμήματος <strong>OB</strong>.</li>
</ul>
</li>
<li data-sourcepos="36:1-37:0" style="text-align: justify;">Αυτοί οι κύκλοι θα τέμνουν τους άξονες σε δύο σημεία, τα οποία ονομάζουμε <strong>C</strong> και <strong>D</strong>.&nbsp;</li>
</ul><p data-sourcepos="38:1-38:39"><strong>5. Το Μήκος CD!</strong></p><ul data-sourcepos="39:1-41:0">
<li data-sourcepos="39:1-39:87" style="text-align: justify;">Μετρήστε το ευθύγραμμο τμήμα <strong>CD</strong>. Το μήκος του είναι... η τετραγωνική ρίζα του 15!</li>
<li data-sourcepos="40:1-41:0"><strong>CD ≈ 3,87298</strong>, που είναι ακριβώς το <span class="katex"><span class="strut" style="height: 1.04em; vertical-align: -0.1328em;"></span><span class="mord sqrt"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist" style="height: 0.9072em;"><span class="svg-align" style="top: -3em;"><span class="pstrut" style="height: 3em;"></span><span class="mord" style="padding-left: 0.833em;"><span class="mord">15</span></span></span><span style="top: -2.8672em;"><span class="pstrut" style="height: 3em;"></span></span></span><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist" style="height: 0.1328em;"><span></span></span></span></span></span></span>!</li></ul><p style="text-align: justify;"></p><h3 data-end="1946" data-start="1933">🎓 Σχόλιο</h3>
<p data-end="1994" data-start="1948"><span style="color: #990000;">Η μέθοδος αυτή βασίζεται στoν γνωτό μας τύπο:</span></p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow></mrow></semantics></math><span style="color: #990000;"><msqrt><mrow><msup><mi>a</mi><mn>2</mn></msup><mo>+</mo><msup><mi>b</mi><mn>2</mn></msup></mrow></msqrt><mo>=</mo><mrow><mtext>απόσταση από την αρχή στο σημείο&nbsp;</mtext></mrow><mo stretchy="false">(</mo><mi>a</mi><mo separator="true">,</mo><mi>b</mi><mo stretchy="false">)</mo></span></span></span></span><p data-end="2254" data-start="2069"><span style="color: #990000;">Άρα, για να κατασκευάσουμε το&nbsp;<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msqrt><mn>15</mn></msqrt><mo>=</mo><msqrt><mrow><mn>9</mn><mo>+</mo><mn>6</mn></mrow></msqrt></mrow><annotation encoding="application/x-tex">\sqrt{15} = \sqrt{9 + 6}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord sqrt"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span>, μπορούμε να φτάσουμε στο σημείο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">(</mo><mn>3</mn><mo separator="true">,</mo><msqrt><mn>6</mn></msqrt><mo stretchy="false">)</mo></mrow><annotation encoding="application/x-tex">(3, \sqrt{6})</annotation></semantics></math></span></span>, ή γενικά να εφαρμόσουμε το Πυθαγόρειο θεώρημα με κατάλληλους κάθετους άξονες.</span></p>

```
NEW:
```
<p><strong>3. Βρίσκοντας τα σημεία A και B</strong></p>
<p style="text-align: justify;">Φέρνουμε τις διακεκομμένες ευθείες που εφάπτονται στους κύκλους στα άκρα του σχήματος. Αριστερά και πάνω είναι οι \(x=-1\) και \(y=1\), που τέμνονται στο \(A(-1,1)\). Δεξιά και κάτω είναι οι \(x=3\) και \(y=-2\), που τέμνονται στο \(B(3,-2)\).</p>
<p><strong>4. Οι δύο μεγαλύτεροι κύκλοι</strong></p>
<p style="text-align: justify;">Με κέντρο το O γράφουμε δύο τόξα. Το πρώτο έχει ακτίνα \(OA\) και τέμνει τον άξονα Y στο \(C\). Το δεύτερο έχει ακτίνα \(OB\) και τέμνει τον άξονα X στο \(D\).</p>
<p><strong>5. Το μήκος CD</strong></p>
<p style="text-align: justify;">Από το Πυθαγόρειο θεώρημα:</p>
\[\begin{aligned}OC&=OA=\sqrt{1^2+1^2}=\sqrt2,\\ OD&=OB=\sqrt{3^2+2^2}=\sqrt{13}.\end{aligned}\]
<p style="text-align: justify;">Το τρίγωνο \(COD\) είναι ορθογώνιο στο O, άρα</p>
\[\begin{aligned}CD&=\sqrt{OC^2+OD^2}=\sqrt{2+13}\\&=\sqrt{15}\approx3{,}87298.\end{aligned}\]

```
Evidence: συντεταγμένες από την εικόνα: A(−1,1), B(3,−2)· √(2+13)=3,872983· το παλιό σχόλιο με (3, √6) δεν αντιστοιχούσε στο σχήμα

## 45 — Σταθερά του Liouville: Ο αριθμός 0,110001… και οι υπερβατικοί αριθμοί
OLD:
```
με ασύλληπτη ταχύτητα.
```
NEW:
```
με ασύλληπτη ταχύτητα. Η αρχική εικόνα είναι μόνο συμβολική: οι μονάδες της δεν βρίσκονται στις πραγματικές τους θέσεις.
```
Evidence: στην εικόνα οι μονάδες 1! και 2! χωρίζονται από τέσσερα μηδενικά, ενώ είναι διπλανές

## 45 — Σταθερά του Liouville: Ο αριθμός 0,110001… και οι υπερβατικοί αριθμοί
OLD:
```
με δημοσίευση του <strong>1850
```
NEW:
```
με δημοσίευση του <strong>1851
```
Evidence: Wikipedia «Transcendental number»: πρώτα δεκαδικά παραδείγματα το 1851

## 45 — Σταθερά του Liouville: Ο αριθμός 0,110001… και οι υπερβατικοί αριθμοί
OLD:
```
το 1850 τη γνωστή
```
NEW:
```
το 1851 τη γνωστή
```
Evidence: ίδια πηγή

## 47 — Ψευδορητοί αριθμοί: Άρρητες ρίζες με μεγάλες ομάδες ίδιων ψηφίων
OLD:
```
Ποιο αριθμητικό μοτίβο παρατηρείτε;</p>
```
NEW:
```
Ποιο αριθμητικό μοτίβο παρατηρείτε;</p>
<details><summary>Απάντηση</summary>
<div style="text-align: justify;">\(f(6)=123456\), \(f(7)=1234567\) και \(f(8)=12345678\). Για τον περιττό δείκτη 7:
\[\sqrt{1234567}\approx1111{,}1107055554815\ldots\]
Η ρίζα αρχίζει με έξι συνεχόμενα 1 και λίγο αργότερα έχει μια ομάδα από συνεχόμενα 5. Είναι το ίδιο μοτίβο με τη \(\sqrt{f(9)}\), με μικρότερες ομάδες. Για τον άρτιο δείκτη 8 είναι \(\sqrt{12345678}\approx3513{,}6417\ldots\), χωρίς τέτοιες επαναλήψεις στην αρχή.</div></details>
```
Evidence: mpmath: √1234567=1111,1107055554815…, √12345678=3513,64170057…

## 47 — Ψευδορητοί αριθμοί: Άρρητες ρίζες με μεγάλες ομάδες ίδιων ψηφίων
OLD:
```
123456,\quad1234567,\quad12345678,\quad123456789,\ldots
```
NEW:
```
\begin{aligned}&123456,\quad1234567,\\&12345678,\quad123456789,\ldots\end{aligned}
```
Evidence: σπάσιμο γραμμής για οθόνη 390 px

## TITLE 0: Γιατί το 1/√2 ισούται με άπειρη σειρά με δυνάμεις του π/4;
## TITLE 1: Τα πρώτα 685 δεκαδικά ψηφία του άρρητου αριθμού e = 2,71828…
## TITLE 2: Η κλασική απόδειξη ότι η √2 είναι άρρητη με άρτιους αριθμούς
## TITLE 3: Σπείρα τετραγωνικών ριζών από το 1 ως το √17 με ομόκεντρους κύκλους
## TITLE 4: Γιατί ο √2 είναι άρρητος; Απόδειξη με ανθυφαίρεση σε ορθογώνιο τρίγωνο
## TITLE 5: Γιατί ο √2 είναι άρρητος; Απόδειξη με πίνακες, ιδιοτιμές και κλάσματα
## TITLE 6: Γιατί ο √2 είναι άρρητος; Απόδειξη με διαδοχικά μικρότερα τετράγωνα
## TITLE 7: Η γεωμετρική απόδειξη του Tennenbaum ότι ο √2 είναι άρρητος
## TITLE 8: Η σπείρα του Θεόδωρου με χρωματιστά ορθογώνια τρίγωνα ως το √17
## TITLE 9: Η √2 είναι άρρητη: Βίντεο απόδειξης με αφορμή την Taylor Swift
## TITLE 10: Σύντομη απόδειξη ότι √2 ∉ ℚ με τον μικρότερο φυσικό αριθμό
## TITLE 11: Η απόδειξη του Apostol για την αρρητότητα της √2 με δύο τόξα κύκλου
## TITLE 12: Γιατί 1/(√2 − 1) = √2 + 1; Ρητοποίηση με συζυγή παράσταση
## TITLE 13: Απόδειξη ότι ο αριθμός e είναι άρρητος με τη σειρά των 1/n!
## TITLE 14: Θεώρημα τριών τετραγώνων: Γιατί το √7 λείπει από το πλέγμα κύβων
## TITLE 15: Γιατί η √2 είναι άρρητη; Απόδειξη με άτοπο και άρτιους αριθμούς
## TITLE 16: Γιατί η √2 είναι άρρητη; Απόδειξη με πρώτους παράγοντες
## TITLE 17: Γιατί ο √2 είναι άρρητος; Απόδειξη με άπειρη κάθοδο σε τετράγωνο
## TITLE 18: Πόσες ημέρες έχει το έτος και πόσο σφάλμα κάνει το Γρηγοριανό ημερολόγιο;
## TITLE 19: Μικρό θεώρημα του Fermat: Η επιστολή του 1640 και οι αριθμοί Carmichael
## TITLE 20: Γιατί οι ρητοί αριθμοί δεν γεμίζουν την ευθεία; Η ανακάλυψη του √2
## TITLE 21: Γιατί η √3 είναι άρρητος αριθμός; Απόδειξη με άτοπο βήμα προς βήμα
## TITLE 22: Τα δόντια του καρχαρία: Κατασκευή τετραγωνικών ριζών με κύκλους
## TITLE 23: Δέκα αποδείξεις ότι ο √2 είναι άρρητος: Άρθρο της Μαθηματικής Επιθεώρησης
## TITLE 24: Σπείρα του Θεόδωρου: Κατασκευή των ριζών και γιατί σταμάτησε στο √17
## TITLE 25: Η √2 είναι άρρητη: Απόδειξη με διαφορά τετραγώνων
## TITLE 26: Η √2 είναι άρρητη: Απόδειξη με το θεώρημα ρητών ριζών
## TITLE 27: Η √2 είναι άρρητη: Απόδειξη με τον ελάχιστο ακέραιο
## TITLE 28: Πώς βρίσκουμε τα √2, √3 και √5 με δύο ίσους κύκλους σε πλέγμα;
## TITLE 29: Τετραγωνικές ρίζες από το √1 ως το √6 σε δύο διπλανούς κύβους
## TITLE 30: Οι άρρητοι αριθμοί στα σχολικά βιβλία Β΄ Γυμνασίου και Α΄ Λυκείου: Έρευνα
## TITLE 31: Άπειρες σειρές και άπειρα γινόμενα που δίνουν τη √2 και το 1/√2
## TITLE 32: Είναι η ρίζα τάξης √2 του 2 ίση με τη δύναμη √2^√2; Έλεγχος με εκθέτες
## TITLE 33: Γεωμετρική απόδειξη του Tom Apostol ότι ο √2 είναι άρρητος αριθμός
## TITLE 34: Μπορούμε να κατασκευάσουμε το √7; Τι ισχύει με τους κύβους και τι όχι
## TITLE 35: Ο αριθμός e είναι άρρητος: Σύντομη απόδειξη με το φράγμα 11/12
## TITLE 36: Πώς προσεγγίζουμε άρρητους αριθμούς με κλάσματα; Το π, το 22/7 και το 355/113
## TITLE 37: Τα πρώτα 638 δεκαδικά ψηφία της τετραγωνικής ρίζας του 2
## TITLE 38: Τετραγωνικές ρίζες ως μήκη σε τρεις κύβους: Από το √1 ως το √11
## TITLE 39: Η √5 ως άπειρη παράσταση με το 1/5 και διαδοχικά τετράγωνα
## TITLE 40: Ποιος υπολόγισε το συν(2π/17) μόνο με τετραγωνικές ρίζες;
## TITLE 41: Κύβος που γυρίζει πάνω σε κορυφή: Τα μήκη √2, √3, √(2/3) και 1/√3
## TITLE 42: Γιατί το √7 χρειάζεται τέταρτη διάσταση; Πυθαγόρειο θεώρημα σε κύβους
## TITLE 43: Η απόδειξη του Estermann ότι ο √2 είναι άρρητος χωρίς άρτιους και περιττούς
## TITLE 44: Κατασκευή της √15 με κανόνα και διαβήτη από τέσσερις ίσους κύκλους
## TITLE 45: Σταθερά του Liouville: Ο αριθμός 0,110001… και οι υπερβατικοί αριθμοί
## TITLE 46: Τύπος του Binet: Απόδειξη και υπολογισμός αριθμών Fibonacci με στρογγυλοποίηση
## TITLE 47: Ψευδορητοί αριθμοί: Άρρητες ρίζες με μεγάλες ομάδες ίδιων ψηφίων

## DESC
- 0: Η σειρά Taylor του συνημιτόνου για x = π/4 δίνει το 1/√2 ως άπειρο άθροισμα· δείτε τον τύπο και από πού προκύπτει.
- 1: Ο κατάλογος με τα πρώτα 686 ψηφία του αριθμού e, δηλαδή το 2 και 685 δεκαδικά, χωρισμένα σε πεντάδες.
- 2: Η κλασική απόδειξη με άτοπο ότι η √2 δεν γράφεται ως κλάσμα δύο ακεραίων χωρίς κοινούς παράγοντες.
- 3: Σχήμα με διαδοχικά ορθογώνια τρίγωνα και ομόκεντρους κύκλους που δίνει τις τετραγωνικές ρίζες ως το √17.
- 4: Οι διαδοχικές αφαιρέσεις σε ορθογώνιο ισοσκελές τρίγωνο δεν τελειώνουν ποτέ, άρα η υποτείνουσα και η πλευρά είναι ασύμμετρες.
- 5: Τα κλάσματα 1/1, 3/2, 7/5, 17/12 πλησιάζουν τον √2· με πίνακες και ιδιοτιμές φτάνουμε στην αρρητότητά του.
- 6: Αν διαγώνιος και πλευρά τετραγώνου είχαν κοινή μονάδα, θα φτιάχναμε όλο και μικρότερα τετράγωνα με την ίδια μονάδα, άτοπο.
- 7: Ένα τετράγωνο πλευράς a και δύο πλευράς b αρκούν για να δείξουμε με σχήμα ότι ο √2 δεν είναι ρητός αριθμός.
- 8: Η σπείρα του Θεόδωρου σε έγχρωμο σχήμα με δεκαέξι ορθογώνια τρίγωνα και υποτείνουσες ως το √17.
- 9: Βίντεο του καναλιού Mr. Schuler στο YouTube για την αρρητότητα της √2, με αφορμή την Taylor Swift.
- 10: Χειρόγραφη απόδειξη λίγων γραμμών ότι η √2 δεν είναι ρητή, με τον μικρότερο φυσικό k για τον οποίο ο k√2 είναι φυσικός.
- 11: Με δύο τόξα σε ορθογώνιο ισοσκελές τρίγωνο προκύπτει μικρότερο ακέραιο τρίγωνο, άρα η √2 είναι άρρητη.
- 12: Πολλαπλασιάζοντας με τη συζυγή παράσταση βλέπουμε γιατί ο αντίστροφος του √2 − 1 είναι ο √2 + 1.
- 13: Αναλυτική απόδειξη με άτοπο ότι ο e δεν είναι ρητός: πολλαπλασιάζουμε τη σειρά με q! και φράσσουμε το υπόλοιπο.
- 14: Σε πλέγμα μοναδιαίων κύβων εμφανίζονται πολλές τετραγωνικές ρίζες, όχι όμως το √7· η εξήγηση με το θεώρημα τριών τετραγώνων.
- 15: Αν η √2 ήταν ανάγωγο κλάσμα μ/ν, τότε και ο μ και ο ν θα ήταν άρτιοι· η κλασική απόδειξη με άτοπο.
- 16: Στην ισότητα μ² = 2ν² ο εκθέτης του 2 θα έπρεπε να είναι άρτιος και περιττός μαζί· απόδειξη με πρώτους παράγοντες.
- 17: Από πλευρά και διαγώνιο τετραγώνου φτιάχνουμε όλο και μικρότερα μήκη με τον ίδιο λόγο και καταλήγουμε σε άτοπο.
- 18: Το έτος δεν έχει ακέραιο πλήθος ημερών· πόσο κοντά φτάνει το μέσο Γρηγοριανό έτος των 365,2425 ημερών.
- 19: Στις 18 Οκτωβρίου 1640 ο Fermat έγραψε στον Frenicle το μικρό θεώρημα· τι δείχνουν το κριτήριο του Korselt και ο 561.
- 20: Οι ρητοί βρίσκονται παντού πυκνά, αλλά η διαγώνιος του μοναδιαίου τετραγώνου δείχνει ότι δεν καλύπτουν την ευθεία.
- 21: Απόδειξη με άτοπο ότι η √3 δεν είναι λόγος δύο ακεραίων, με χρήση της διαιρετότητας με το 3.
- 22: Κύκλοι με κέντρα εναλλάξ τα (0,0) και (0,1) τέμνουν δύο παράλληλες ευθείες στις διαδοχικές τετραγωνικές ρίζες.
- 23: Άρθρο του Χρήστου Δ. Στατερά (τεύχος 63, 2005) με δέκα αποδείξεις ότι ο √2 είναι άρρητος και ιστορική εισαγωγή.
- 24: Πώς χτίζονται οι ρίζες √2, √3, √4 και οι επόμενες με ορθογώνια τρίγωνα και τι ξέρουμε για τον Θεόδωρο τον Κυρηναίο.
- 25: Γράφουμε ν² = (μ + ν)(μ − ν) και με έναν πρώτο διαιρέτη του ν καταλήγουμε σε άτοπο για την √2.
- 26: Οι μόνες πιθανές ρητές ρίζες του x² − 2 είναι οι ±1 και ±2· ο έλεγχός τους αποδεικνύει ότι η √2 είναι άρρητη.
- 27: Αν υπήρχε ελάχιστος θετικός ακέραιος q με q√2 ακέραιο, θα βρίσκαμε μικρότερο· απόδειξη ότι η √2 είναι άρρητη.
- 28: Δύο κύκλοι ακτίνας 1 σε πλέγμα δίνουν τα μήκη √1, √2, √3, √4 και √5· από πού βγαίνει το καθένα.
- 29: Δύο κύβοι ακμής 1 δίπλα δίπλα δίνουν ως αποστάσεις κορυφών τις τετραγωνικές ρίζες από το √1 ως το √6.
- 30: Έρευνα του Θωμά Καραλιά για τον τρόπο που παρουσιάζονται οι άρρητοι αριθμοί στα ελληνικά σχολικά βιβλία Μαθηματικών.
- 31: Δύο άπειρες σειρές και δύο άπειρα γινόμενα για τη √2 και το 1/√2, με εξήγηση από πού προκύπτει το καθένα.
- 32: Μια ισότητα με άρρητη τάξη ρίζας και άρρητο εκθέτη: ελέγχουμε αν ισχύει γράφοντας και τα δύο μέλη ως δυνάμεις του 2.
- 33: Από ένα ορθογώνιο ισοσκελές τρίγωνο με ακέραιες πλευρές προκύπτει πάντα μικρότερο· η απόδειξη του Apostol με σχήμα.
- 34: Το √7 κατασκευάζεται με ορθογώνιο τρίγωνο πλευρών 2 και √3, αλλά δεν εμφανίζεται ως απόσταση κορυφών σε πλέγμα κύβων.
- 35: Αν ο e ήταν κλάσμα m/n, θα υπήρχε θετικός ακέραιος μικρότερος από 1· η απόδειξη με όρια και γεωμετρική σειρά.
- 36: Τι σημαίνει να προσεγγίζουμε έναν άρρητο με κλάσμα και πόσο κοντά στο π βρίσκονται τα 22/7 και 355/113.
- 37: Ο κατάλογος με τα πρώτα 638 δεκαδικά ψηφία του √2, που δεν τελειώνουν και δεν γίνονται ποτέ περιοδικά.
- 38: Κινούμενη εικόνα με τρεις μοναδιαίους κύβους: ποιες τετραγωνικές ρίζες εμφανίζονται ως μήκη και γιατί λείπει το √7.
- 39: Ένας τύπος για τη √5 με το 1/5 μέσα σε άπειρα τετράγωνα και η απόδειξή του με μια δευτεροβάθμια εξίσωση.
- 40: Ο ακριβής τύπος του συν(2π/17) με τετραγωνικές ρίζες και το ερώτημα ποιος μεγάλος μαθηματικός τον βρήκε.
- 41: Κινούμενη εικόνα κύβου που ισορροπεί σε κορυφή, με εξήγηση για τα μήκη √2, √3, √(2/3) και 1/√3.
- 42: Οι αποστάσεις σε ενωμένους κύβους δίνουν √2, √3, √5, √6, όχι όμως √7· τι αλλάζει στις τέσσερις διαστάσεις.
- 43: Η απόδειξη που δημοσίευσε ο Theodor Estermann το 1975 συγκρίνει παρονομαστές αντί για άρτιους και περιττούς.
- 44: Τέσσερις κύκλοι ακτίνας 1 και δύο μεγαλύτερα τόξα δίνουν τμήμα μήκους √15· η κατασκευή βήμα προς βήμα.
- 45: Μονάδες στις θέσεις 1!, 2!, 3!, 4! και παντού αλλού μηδέν: γιατί ο αριθμός του Liouville είναι υπερβατικός.
- 46: Ο τύπος του Binet δίνει κάθε αριθμό Fibonacci χωρίς τους προηγούμενους· απόδειξη, στρογγυλοποίηση και παραδείγματα.
- 47: Η αναδρομή f(n) = 10f(n−1) + n δίνει ρίζες που μοιάζουν περιοδικές αλλά είναι άρρητες· παραδείγματα και άσκηση με λύση.

## DUP 2 — 2480816406284006035, 6996759440538164721, ίδια κλασική απόδειξη με άρτιους, μόνο σε αγγλική εικόνα
## DUP 3 — 855727243762185268, 7143856856538956145, ίδια σπείρα τετραγωνικών ριζών ως το √17, μόνο εικόνα χωρίς κείμενο
## DUP 8 — 428801487276468996, 7143856856538956145, ίδια εικόνα «Spiral of Theodorus» και μόνο σύνδεσμος Wikipedia
## DUP 10 — 8412384326933713431, 3993813953230988913, ίδια απόδειξη με τον ελάχιστο ακέραιο, μόνο σε χειρόγραφη αγγλική εικόνα
## DUP 11 — 7217165187883890643, 6512869553665078085, ίδια απόδειξη του Apostol με το ίδιο σχήμα, στα αγγλικά από Wikipedia· οι υπολογισμοί μπήκαν στην 33
## DUP 14 — 598428531935561632, 2766751813451768459, ίδιο πλέγμα κύβων και ίδια εξήγηση με το θεώρημα τριών τετραγώνων
## DUP 29 — 6104970624032043205, 6812953140538190292, ίδιο σχήμα δύο κύβων με √1 ως √6, μία πρόταση
## DUP (εκτός παρτίδας, η 32 μένει) — 3457553561159516048, 2612649258227138660, ίδια ισότητα √2-οστής ρίζας, χωρίς λύση· η 32 έχει τώρα λύση

## IMG 7 — η εικόνα του miro.medium.com επιστρέφει 403 στον έλεγχο (δεν την είδα)· αντικαταστάθηκε με ακριβές inline SVG του σχήματος Tennenbaum
## IMG 45 — οι μονάδες στην εικόνα δεν βρίσκονται στις θέσεις 1!, 2!, 4!· διακοσμητική, μένει με διευκρίνιση στο κείμενο
## IMG 36 — ο e γράφεται 2,718281822 στην εικόνα· μένει με διόρθωση στο κείμενο

## NOTES
- 9: το βίντεο δεν το είδα· περιγράφονται μόνο τίτλος, κανάλι και εξώφυλλο.
- 11_1, 11_2, 20_1: οι σύνδεσμοι Wikimedia έδωσαν 429 στον έλεγχο, δεν θεωρούνται νεκροί. Το σχήμα YBC 7289 της 20 δεν το είδα· περιγραφή, δημιουργός και χρονολογία συμφωνούν με τη σελίδα του αρχείου στο Commons.
- 19: το θέμα είναι θεωρία αριθμών, όχι άρρητοι· οι ετικέτες «Άρρητοι αριθμοί» και «Υπερβατικοί αριθμοί» δεν ταιριάζουν. Το παράθεμα του Carmichael (1912) και η εργασία του Chernick (1939) δεν επαληθεύτηκαν σε πηγή.
- 30: το PDF της διπλωματικής έδωσε 403· δεν το άνοιξα και δεν άλλαξα το κείμενο.
- 36: ο ισχυρισμός για τα ψηφία του π που χρησιμοποιεί η NASA δεν επαληθεύτηκε σε πηγή.
- 3240123797706877488 (εκτός παρτίδας): στην εικόνα ο τύπος του συν(2π/17) φαίνεται λάθος, λείπει το μεγάλο ριζικό· ο σωστός είναι στην 40.
