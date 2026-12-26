# pd5 group C: posts 34–49 (38 and 47 already deleted)

## 34 — 1+2+4+8+… = −1
OLD:
```
style="clear: left; float: left; margin-bottom: 1em; margin-right: 1em;"
```
NEW:
```
style="margin-left: 1em; margin-right: 1em;"
```
Evidence: Layout: the picture floats left and squeezes the text beside it at 390 px; centred instead.

OLD:
```
alt="Παράδοξο: $1 + 2 + 4 + 8 + 16 \ldots= -1$"
```
NEW:
```
alt="Κίτρινη φατσούλα που σκέφτεται"
```
Evidence: Raw LaTeX in alt; image 34_00 viewed: a thinking smiley.

OLD:
```
<div style="text-align: center;">
$1 + 2 + 4 + 8 + 16 \ldots= -1$</div>
```
NEW:
```
<div style="text-align: center;">
$1 + 2 + 4 + 8 + 16 + \ldots = -1$</div>
```
Evidence: Notation: the plus sign before the dots was missing (the sum goes on; «16 …» reads as a product).

OLD:
```
$x = 1 + 2 + 4 + 8 + 16 \ldots$
```
NEW:
```
$x = 1 + 2 + 4 + 8 + 16 + \ldots$
```
Evidence: Notation: the plus sign before the dots was missing (the sum goes on; «16 …» reads as a product).

OLD:
```
$x - 1 = 2 + 4 + 8 + 16 + 32 \ldots$
```
NEW:
```
$x - 1 = 2 + 4 + 8 + 16 + 32 + \ldots$
```
Evidence: Notation: the plus sign before the dots was missing (the sum goes on; «16 …» reads as a product).

OLD:
```
$2x = 2 + 4 + 8 + 16 + 32 \ldots$
```
NEW:
```
$2x = 2 + 4 + 8 + 16 + 32 + \ldots$
```
Evidence: Notation: the plus sign before the dots was missing (the sum goes on; «16 …» reads as a product).

OLD:
```
&nbsp;$1 + 2 + 4 + 8 + 16 \ldots= -1$.</div>
</div>
```
NEW:
```
&nbsp;$1 + 2 + 4 + 8 + 16 + \ldots = -1$.</div>
<p><b>Πού βρίσκεται το λάθος;</b> Στην πρώτη γραμμή, όπου το άθροισμα ονομάζεται $x$ σαν να ήταν ένας συνηθισμένος αριθμός. Η σειρά όμως αποκλίνει: τα μερικά αθροίσματα είναι $1, 3, 7, 15, 31, \ldots$ και μεγαλώνουν απεριόριστα.</p>
<p>Φαίνεται καθαρά αν σταματήσουμε στους πρώτους $\nu$ όρους. Για το άθροισμα</p>
\[S_\nu = 1 + 2 + 4 + \ldots + 2^{\nu-1}\]
<p>ισχύει</p>
\[2S_\nu = S_\nu - 1 + 2^{\nu}, \quad \text{άρα} \quad S_\nu = 2^{\nu} - 1.\]
<p>Η «απόδειξη» εξαφανίζει τον όρο $2^{\nu}$, ο οποίος δεν μηδενίζεται αλλά τείνει στο άπειρο.</p>
<p>Η τιμή $-1$ δεν είναι πάντως τυχαία. Στους 2-αδικούς αριθμούς, όπου το $2^{\nu}$ πλησιάζει το $0$ όσο μεγαλώνει το $\nu$, η ίδια σειρά συγκλίνει πράγματι στο $-1$.</p>
</div>
```
Evidence: The post stopped at the false result. Python: for n=1..6 S_n = 1,3,7,15,31,63 and 2S_n == S_n-1+2^n True. en.wikipedia «1 + 2 + 4 + 8 + ⋯»: «As a series of real numbers it diverges to infinity, so in the usual sense it has no sum»; «As a series of 2-adic numbers this series converges to the same sum, −1». The finite-sum argument is also the one in the reader comment of 2018-06-22.

## 36 — Ποσοστά (Simpson)
OLD:
```
<div dir="ltr" style="text-align: left;" trbidi="on">
<div style="text-align: center;">
<div style="text-align:center;margin:18px 0 0;">
```
NEW:
```
<div dir="ltr" style="text-align: left;" trbidi="on">
<p>Σε μια σχολική δημοσκόπηση για δύο κόμματα, άλλοι μαθητές ρωτήθηκαν αν προτιμούν το Α και άλλοι αν προτιμούν το Β. Τα «ναι» ήταν:</p>
<table style="border-collapse: collapse; margin: 16px auto; text-align: center; width: 100%; max-width: 520px;">
<tbody>
<tr><th style="border: 1px solid #cfd8dc; padding: 6px;">Μαθητές</th><th style="border: 1px solid #cfd8dc; padding: 6px;">Κόμμα Α</th><th style="border: 1px solid #cfd8dc; padding: 6px;">Κόμμα Β</th></tr>
<tr><td style="border: 1px solid #cfd8dc; padding: 6px;">Μεγάλες τάξεις</td><td style="border: 1px solid #cfd8dc; padding: 6px;"><strong>60%</strong><br />30 στους 50</td><td style="border: 1px solid #cfd8dc; padding: 6px;">59%<br />59 στους 100</td></tr>
<tr><td style="border: 1px solid #cfd8dc; padding: 6px;">Μικρές τάξεις</td><td style="border: 1px solid #cfd8dc; padding: 6px;"><strong>50%</strong><br />45 στους 90</td><td style="border: 1px solid #cfd8dc; padding: 6px;">47,5%<br />19 στους 40</td></tr>
<tr><td style="border: 1px solid #cfd8dc; padding: 6px;">Σύνολο</td><td style="border: 1px solid #cfd8dc; padding: 6px;">53,6%<br />75 στους 140</td><td style="border: 1px solid #cfd8dc; padding: 6px;"><strong>55,7%</strong><br />78 στους 140</td></tr>
</tbody>
</table>
<p>Το Α προηγείται και στις μεγάλες και στις μικρές τάξεις, αλλά στο σύνολο προηγείται το Β. Πώς γίνεται;</p>
<p><strong>Η εξήγηση.</strong> Οι μεγάλες τάξεις δίνουν υψηλότερα ποσοστά και στα δύο κόμματα. Για το Β ρωτήθηκαν 100 μαθητές από τις μεγάλες τάξεις και μόνο 40 από τις μικρές, ενώ για το Α 50 και 90. Το συνολικό ποσοστό του Β ανεβαίνει λοιπόν χάρη στη σύνθεση του δείγματος. Αν οι δύο ομάδες είχαν το ίδιο βάρος και για τα δύο κόμματα, το Α θα έπαιρνε 55% και το Β 53,25%. Το φαινόμενο λέγεται παράδοξο του Simpson ή παράδοξο Yule–Simpson.</p>
<p>Το μονοσέλιδο του Yue Kwok Choy (στα αγγλικά) συνεχίζει με μια δεύτερη δημοσκόπηση. Εκεί τα σύνολα γράφονται «στους 200», ενώ οι ερωτηθέντες είναι 50 + 90 + 50 = 190 για το Α και 100 + 40 + 50 = 190 για το Β.</p>
<div style="text-align: center;">
<div style="text-align:center;margin:18px 0 0;">
```
Evidence: The post was a bare embedded PDF with an English title. PDF downloaded (HTTP 200, 1 page, author ykc) and read: table 30/50, 59/100, 45/90, 19/40, 75/140, 78/140. Python: 0.6 0.59 0.5 0.475 0.5357142857142857 0.5571428571428572; equal weights 0.55 and 0.5325; 50+90+50 = 190, 100+40+50 = 190 (the PDF prints «95 out of 200», «97 out of 200»). Name: the PDF says «search the internet for Yule-Simpson paradox»; en.wikipedia «Simpson's paradox … a trend appears in several groups of data but disappears or reverses when the groups are combined».

## 37 — 0/0 = 2 (only if NOT deleted, see DUP)
OLD:
```
\[\begin{align}
```
NEW:
```
<p>Πού βρίσκεται το λάθος στους παρακάτω υπολογισμούς;</p>
\[\begin{aligned}
```
Evidence: Statement in words was missing; aligned is the environment allowed inside \[ \].

OLD:
```
\end{align}\]</div>
```
NEW:
```
\end{aligned}\]</div>
<p>Το λάθος είναι στην απλοποίηση του παράγοντα $10-10$. Ο παράγοντας αυτός ισούται με $0$ και η διαίρεση με το $0$ δεν επιτρέπεται.</p>
```
Evidence: Only needed if the post is kept (see DUP 37 44). The line (10-10)(10+10)/(10(10-10)) has 10-10 = 0 in both terms; same explanation in the reader comment of 2016-08-31.

## 39 — Ελαιοχρωματιστής (Quantum)
OLD:
```
<span style="color: #990000; font-size: large;">Πόσο κοστίζει τελικά το βάψιμο του δωματίου σας</span><br />
```
NEW:
```
<span style="color: #990000; font-size: large;">Πόσο κοστίζει τελικά το βάψιμο του δωματίου σας;</span></div>
<p>Η σελίδα είναι από την ελληνική έκδοση του περιοδικού Quantum (Μάιος/Ιούνιος 1997) και την υπογράφει ο A. A. Panov. Παίρνουμε άπειρα ορθογώνια στη σειρά: το πρώτο είναι τετράγωνο πλευράς 1 cm και καθένα από τα επόμενα έχει διπλάσιο μήκος και μισό πλάτος από το προηγούμενο. Όλα έχουν εμβαδόν 1 cm², άρα το σχήμα έχει άπειρο εμβαδόν και φαίνεται ότι χρειάζεται άπειρο χρώμα.</p>
<p>Περιστρέφουμε τώρα το σχήμα γύρω από την ευθεία πλευρά του. Προκύπτουν άπειροι κύλινδροι με συνολικό όγκο</p>
\[\pi\left(1+\frac12+\frac1{2^2}+\ldots\right)=2\pi\ \text{cm}^3.\]
<p>Γεμίζουμε το δοχείο με χρώμα και βυθίζουμε μέσα το επίπεδο σχήμα. Βάφηκε ολόκληρο με μόλις $2\pi$ cm³! Η σελίδα αφήνει την εξήγηση στον αναγνώστη.</p>
<details style="margin-top: 16px;"><summary style="cursor: pointer; font-weight: bold;">Δείτε μια εξήγηση</summary>
<p>Οι δύο συλλογισμοί εννοούν διαφορετικό «βάψιμο». Στον πρώτο το στρώμα του χρώματος έχει παντού το ίδιο πάχος, οπότε χρειάζεται άπειρη ποσότητα. Στο δοχείο όμως το χρώμα γύρω από το $\nu$-οστό ορθογώνιο δεν μπορεί να έχει πάχος μεγαλύτερο από $\frac1{2^{\nu-1}}$ cm, την ακτίνα του κυλίνδρου, και το πάχος αυτό τείνει στο μηδέν.</p>
<p>Αν το στρώμα λεπταίνει αρκετά γρήγορα, αρκεί πεπερασμένο χρώμα. Με πάχος $\frac1{2^{\nu}}$ cm στο $\nu$-οστό ορθογώνιο, η μία πλευρά όλου του σχήματος θέλει</p>
\[\frac12+\frac14+\frac18+\ldots=1\ \text{cm}^3.\]
<p>Ένα πραγματικό χρώμα δεν μπορεί να λεπταίνει απεριόριστα, γιατί αποτελείται από μόρια.</p>
</details>
<div style="text-align: center;">
```
Evidence: The post was a bare embedded scan; the question mark of the subtitle is in the scan. PDF downloaded (HTTP 200, 1 page) and read: «ΜΑΪΟΣ / ΙΟΥΝΙΟΣ 1997», «A.A. Panov», r = 1/2^(n-1), h = 2^(n-1), V = 2π cm³. sympy: sum of volumes = 2*pi, area of each rectangle = 1, sum 1/2^n = 1. Resolution: en.wikipedia «Gabriel's horn»: «With "mathematical" paint, it does not follow in the first place that an infinite surface area requires an infinite volume of paint»; «paint that gets thinner at a fast enough rate, remove the paradox too»; «painting the outside of the solid would require an infinite amount of paint because physical paint has a non-zero thickness».

## 40 — Benford
OLD:
```
αναφέρει κάτι εκπληκτικό: σε πολλές κατανομές αριθμών που συναντούμε στη φύση και την κοινωνία, το πρώτο ψηφίο των αριθμών είναι συχνότερα το $1$ παρά οποιοδήποτε άλλο ψηφίο. Στην πραγματικότητα, το ψηφίο $1$ εμφανίζεται περίπου στο $30\%$ των περιπτώσεων!</div>
```
NEW:
```
λέει ότι σε πολλές συλλογές αριθμών που συναντούμε στη φύση και την κοινωνία το πρώτο ψηφίο είναι συχνότερα το $1$ παρά οποιοδήποτε άλλο ψηφίο. Το $1$ εμφανίζεται πρώτο περίπου στο $30\%$ των περιπτώσεων και το $9$ σε λιγότερο από $5\%$. Θα περιμέναμε ίσως $11{,}1\%$ για καθένα από τα εννέα ψηφία.</div>
```
Evidence: en.wikipedia «Benford's law»: «the number 1 appears as the leading significant digit about 30% of the time, while 9 appears … less than 5% of the time. Uniformly distributed digits would each occur about 11.1% of the time»; mpmath log10(2) = 30.103 %, log10(10/9) = 4.57575 %. Hype words removed.

OLD:
```
alt="Ο Νόμος του Benford: Ένα Παράδοξο στη Μαθηματική Ανάλυση"
```
NEW:
```
alt="Η επιγραφή benford’s Law και το ψηφίο 1 σε σκούρο φόντο"
```
Evidence: Image 40_00 viewed. The law belongs to statistics/probability, not to mathematical analysis, and is no paradox of analysis.

OLD:
```
Αυτός ο νόμος ισχύει για δεδομένα όπως τα μεγέθη πληθυσμών, οι τιμές μετοχών, ακόμη και οι μήκοι των ποταμών. Μάλιστα, μπορεί να χρησιμοποιηθεί για να εντοπιστεί απάτη σε αριθμητικά δεδομένα, καθώς οι παραποιημένοι αριθμοί συνήθως ακολουθούν διαφορετική κατανομή.
```
NEW:
```
Ο νόμος ισχύει κατά προσέγγιση για δεδομένα όπως οι πληθυσμοί, οι τιμές μετοχών, ακόμη και τα μήκη των ποταμών. Χρησιμοποιείται και ως ένδειξη για πιθανή απάτη, επειδή οι επινοημένοι αριθμοί συχνά ακολουθούν άλλη κατανομή. Δεν είναι όμως απόδειξη, γιατί δεν ταιριάζει σε κάθε συλλογή αριθμών. Αποτυγχάνει, για παράδειγμα, όταν όλες οι τιμές βρίσκονται σε στενό διάστημα.
```
Evidence: Grammar: «οι μήκοι» → «τα μήκη». en.wikipedia: «applies to a wide variety of data sets, including … stock prices, … population numbers, … lengths of rivers»; misuse: «data that was tightly bound in range, which violates the assumption inherent in Benford's law that the range of the data be large»; «a simple, though not foolproof, method of identifying irregularities».

OLD:
```
<div style="text-align: justify;">Είναι πραγματικά εντυπωσιακό το πώς η φύση και η κοινωνία ακολουθούν αυτόν τον παράδοξο μαθηματικό κανόνα!</div>
```
NEW:
```
<p>Η πιθανότητα να είναι $d$ το πρώτο ψηφίο δίνεται από τον τύπο</p>
\[P(d)=\log_{10}\left(1+\frac1d\right),\quad d=1,2,\ldots,9.\]
<p><b>Πώς εξηγείται;</b> Ας σκεφτούμε μια ποσότητα που μεγαλώνει με σταθερό ποσοστό. Για να περάσει από το $1000$ στο $2000$ πρέπει να διπλασιαστεί, ενώ για να περάσει από το $9000$ στο $10000$ αρκεί μια αύξηση περίπου $11\%$. Μένει λοιπόν πολύ περισσότερο χρόνο σε αριθμούς που αρχίζουν από $1$.</p>
<p>Το βλέπουμε στις δυνάμεις του $2$. Από τις πρώτες $1000$, δηλαδή από το $2^0$ ως το $2^{999}$, οι $301$ αρχίζουν από $1$ και μόνο οι $45$ από $9$.</p>
<p>Τον νόμο παρατήρησε ο Simon Newcomb το 1881 και τον διατύπωσε ξανά ο φυσικός Frank Benford το 1938, από τον οποίο πήρε το όνομά του.</p>
```
Evidence: Hype sentence replaced by the formula and the missing explanation. Python: first digits of 2^n, n<1000: [301, 176, 125, 97, 79, 69, 56, 52, 45]; 10000/9000 = 1.111. en.wikipedia: P(d) = log10(1+1/d); «named after physicist Frank Benford, who stated it in 1938 … although it had been previously stated by Simon Newcomb in 1881».

## 42 — Simpson, βίντεο
OLD:
```
<div style="text-align: center;"><div style="margin:18px auto;max-width:760px;">
```
NEW:
```
<p>Το <strong>παράδοξο του Simpson</strong> εμφανίζεται όταν μια τάση που ισχύει σε κάθε ομάδα δεδομένων εξαφανίζεται ή αντιστρέφεται μόλις ενώσουμε τις ομάδες. Πήρε το όνομά του από τον Edward H. Simpson, που το περιέγραψε το 1951.</p>
<p>Ένα μικρό παράδειγμα με δύο παίκτες του μπάσκετ, που κάνουν από 110 σουτ:</p>
<ul>
<li>Εύκολα σουτ: ο Α βάζει 9 στα 10 (90%) και ο Β 80 στα 100 (80%).</li>
<li>Δύσκολα σουτ: ο Α βάζει 40 στα 100 (40%) και ο Β 3 στα 10 (30%).</li>
<li>Σύνολο: ο Α έχει 49 στα 110 (44,5%) και ο Β 83 στα 110 (75,5%).</li>
</ul>
<p>Ο Α είναι καλύτερος και στα εύκολα και στα δύσκολα, αλλά στο σύνολο φαίνεται πολύ χειρότερος, γιατί δοκίμασε κυρίως δύσκολα σουτ.</p>
<p>Το βίντεο «Simpson’s Paradox - Statistics gone wrong?» είναι από το κανάλι του Guillaume Riesen στο YouTube.</p>
<div style="text-align: center;"><div style="margin:18px auto;max-width:760px;">
```
Evidence: Bare video with an English title. YouTube oembed HTTP 200: title «Simpson's Paradox - Statistics gone wrong?», author_name «Guillaume Riesen». Python: 9/10, 80/100, 40/100, 3/10, 49/110 = 0.44545454545454544, 83/110 = 0.7545454545454545. en.wikipedia: «a trend appears in several groups of data but disappears or reverses when the groups are combined»; «Edward H. Simpson first described this phenomenon in a technical paper in 1951».

## 43 — Δον Κιχώτης
OLD:
```
<div dir="ltr" style="text-align: left;" trbidi="on">
<div style="text-align: justify;">
<a href="http://upload.wikimedia.org/wikipedia/commons/thumb/d/d8/El_ingenioso_hidalgo_don_Quijote_de_la_Mancha.jpg/250px-El_ingenioso_hidalgo_don_Quijote_de_la_Mancha.jpg" imageanchor="1" style="clear: left; float: left; margin-bottom: -0.5em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" border="0" src="http://upload.wikimedia.org/wikipedia/commons/thumb/d/d8/El_ingenioso_hidalgo_don_Quijote_de_la_Mancha.jpg/250px-El_ingenioso_hidalgo_don_Quijote_de_la_Mancha.jpg" alt="Tο παράδοξο του Επιμενίδη στον Δον Κιχώτη, και το νησί των τιμιαπατεώνων"/></a>"Κάλπασε ήρεμα,
```
NEW:
```
<div dir="ltr" style="text-align: left;" trbidi="on">
<div style="text-align: justify;">
<a href="http://upload.wikimedia.org/wikipedia/commons/thumb/d/d8/El_ingenioso_hidalgo_don_Quijote_de_la_Mancha.jpg/250px-El_ingenioso_hidalgo_don_Quijote_de_la_Mancha.jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" border="0" src="https://upload.wikimedia.org/wikipedia/commons/thumb/d/d8/El_ingenioso_hidalgo_don_Quijote_de_la_Mancha.jpg/250px-El_ingenioso_hidalgo_don_Quijote_de_la_Mancha.jpg" alt="Η σελίδα τίτλου της πρώτης έκδοσης του Δον Κιχώτη, Μαδρίτη 1605"/></a>«Κάλπασε ήρεμα,
```
Evidence: https address answers 200; http image is mixed content. Layout: the picture floats left and squeezes the text beside it at 390 px; centred instead. Image 43_00 viewed («Año, 1605», «EN MADRID Por Iuan de la Cuesta»); Latin T in the old alt.

OLD:
```
νόημα της περιπέτειας."</div>
<div style="text-align: right;">
<span style="color: #cc0000;">Miguel
```
NEW:
```
νόημα της περιπέτειας.»</div>
<div style="text-align: right;">
<span style="color: #cc0000;">Miguel
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
H ετυμολογία της λέξης "Παράδοξο" είναι προφανής . Παρά -(την)- Δόξα
```
NEW:
```
Η ετυμολογία της λέξης «Παράδοξο» είναι προφανής: παρά (την) δόξα
```
Evidence: Latin H instead of Greek Η.

OLD:
```
γενική άποψη ,τα καθιερωμένα
```
NEW:
```
γενική άποψη, τα καθιερωμένα
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
Paradox,κ.λ.π
```
NEW:
```
paradox κ.λπ.
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
λέξη "Αντινομία" (
```
NEW:
```
λέξη «Αντινομία» (
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
λογικής) επίσης,αλλά σε μικρότερο
```
NEW:
```
λογικής) επίσης, αλλά σε μικρότερο
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
την "πλάνη" των
```
NEW:
```
την «πλάνη» των
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
, οι  μαθηματικοί μάλλον
```
NEW:
```
, οι μαθηματικοί μάλλον
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
έργο του Κάντορ άρχισε να γίνεται αποδεκτό ως η παγκόσμια "κοινή γλώσσα" των Μαθηματικών , η ανακάλυψη και δημοσιοποίηση από τον Ράσελ των αντιφάσεων-
```
NEW:
```
έργο του Κάντορ άρχισε να γίνεται αποδεκτό ως η παγκόσμια «κοινή γλώσσα» των Μαθηματικών, η ανακάλυψη και δημοσιοποίηση από τον Ράσελ των αντιφάσεων-
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
Θεωρία Συνόλων , δημιούργησε
```
NEW:
```
Θεωρία Συνόλων, δημιούργησε
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
ενδιαφέροντα κλασικά  παράδοξα συνιστούν "Αντινομίες", προτάσεις δηλαδή ταυτόχρονα αληθινές και ψευδείς!
```
NEW:
```
ενδιαφέροντα κλασικά παράδοξα συνιστούν «Αντινομίες», προτάσεις δηλαδή που οδηγούν σε αντίφαση είτε τις πούμε αληθείς είτε ψευδείς!
```
Evidence: «Αληθινές και ψευδείς ταυτόχρονα» is only the dialetheist view; en.wikipedia «Liar paradox»: «Sentences can be constructed that cannot consistently be assigned a truth value».

OLD:
```
"Παράδοξο του ψεύτη"
```
NEW:
```
«Παράδοξο του ψεύτη»
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
έμεινε "κοιμισμένος" μέσα
```
NEW:
```
έμεινε «κοιμισμένος» μέσα
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
όταν ξύπνησε ,ελαφρώς ζαλισμένος
```
NEW:
```
όταν ξύπνησε, ελαφρώς ζαλισμένος
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
..., σκάρωσε ένα ποίημα ,το "Περί Κρήτης"
```
NEW:
```
… σκάρωσε ένα ποίημα, τα «Κρητικά»,
```
Evidence: en.wikipedia «Epimenides»: «Epimenides' Cretica (Κρητικά)»; the 57-year sleep in a cave sacred to Zeus is confirmed there (Diogenes Laërtius i. 109–115).

OLD:
```
"Κρήτες αεί ψεύσται!"
```
NEW:
```
«Κρήτες αεί ψεύσται!»
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
"Λέω πάντα ψέματα!"
```
NEW:
```
«Λέω πάντα ψέματα!»
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
και καθώς λέει ότι ψεύδεται,άρα αναγκαστικά λέει την αλήθεια.
```
NEW:
```
και καθώς λέει ότι ψεύδεται, άρα αναγκαστικά λέει την αλήθεια.
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
λέει οτι ψεύδεται
```
NEW:
```
λέει ότι ψεύδεται
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
Αν λοιπόν λέει ψέματα,τότε λέει την αλήθεια!
```
NEW:
```
Αν λοιπόν λέει ψέματα, τότε λέει την αλήθεια!
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
την αλήθεια,τότε ψεύδεται!
```
NEW:
```
την αλήθεια, τότε ψεύδεται!
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
του Επιμενίδη.</div>
```
NEW:
```
του ψεύτη.</div>
```
Evidence: en.wikipedia «Philitas of Cos»: «Philitas worried so much over the liar paradox that he died of insomnia» (St. George Stock); epitaph «'Twas the Liar who made me die». The liar, not the Cretan saying of Epimenides.

OLD:
```
το "Ψεύδομαι πάντα" δεν
```
NEW:
```
το «Ψεύδομαι πάντα» δεν
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
"Ψεύδομαι πάντα" δεν είναι το "Λέω πάντα την αλήθεια"
```
NEW:
```
«Ψεύδομαι πάντα» δεν είναι το «Λέω πάντα την αλήθεια»
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
μας ,αλλά το "Δεν ψεύδομαι πάντα" ή η ισοδύναμη δήλωση "Μερικές φορές λέω την αλήθεια".
```
NEW:
```
μας, αλλά το «Δεν ψεύδομαι πάντα» ή η ισοδύναμη δήλωση «Μερικές φορές λέω την αλήθεια».
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
όπως το επεσήμανε ο Ράσελ , αν απαντήσουμε στον Επιμενίδη: "Αυτή η φράση είναι ψευδής" καταλήγουμε σε πραγματικό ,
```
NEW:
```
 αν πάρουμε τη φράση «Αυτή η φράση είναι ψευδής», καταλήγουμε σε πραγματικό, 
```
Evidence: The remark is not Russell's: his 1908 paper opens with the Epimenides itself («The oldest contradiction of the kind in question is the Epimenides … Was this a lie?», quoted in en.wikipedia «Epimenides paradox»). No source gives this observation to him; the attribution is dropped.

OLD:
```
υποθέσουμε οτι η
```
NEW:
```
υποθέσουμε ότι η
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
λέει λοιπόν ,πρέπει να
```
NEW:
```
λέει λοιπόν, πρέπει να
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
"Αρχή της δισθένειας"
```
NEW:
```
«Αρχή της δισθένειας»
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
"Αρχή τη μη αντίφασης"
```
NEW:
```
«Αρχή της μη αντίφασης»
```
Evidence: Typo «τη» → «της».

OLD:
```
εραλδικό έργο της Ισπανικής
```
NEW:
```
εμβληματικό έργο της ισπανικής
```
Evidence: «Εραλδικό» means heraldic (coats of arms); the word meant is «εμβληματικό».

OLD:
```
"Δον Κιχώτη" του Μιγκέλ Θερβάντες ,
```
NEW:
```
«Δον Κιχώτη» του Μιγκέλ Θερβάντες, 
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
, παρουσιάζεται μια σύνοψη των δύσκολων αποφάσεων που θα πρέπει να πάρει ο πιστός ακόλουθος του Δον,
```
NEW:
```
, παρουσιάζεται μια σύνοψη των δύσκολων αποφάσεων που πρέπει να πάρει ο πιστός ακόλουθος του Δον,
```
Evidence: In Part II ch. LI Sancho is already governor: Gutenberg #996, «The señor governor got up … he undertook to deliver judgments that day».

OLD:
```
όταν θα γίνει
```
NEW:
```
ως
```
Evidence: In Part II ch. LI Sancho is already governor: Gutenberg #996, «The señor governor got up … he undertook to deliver judgments that day».

OLD:
```
Μπαρατάρια. Το κεφάλαιο τιτλοφορείται "Σχετικά με την πρόοδο της
```
NEW:
```
Μπαρατάρια. Το κεφάλαιο τιτλοφορείται «Σχετικά με την πρόοδο της
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
παρόμοια γεγονότα". Προηγουμένως
```
NEW:
```
παρόμοια γεγονότα». Προηγουμένως
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
κεφάλαιο XVIII , ο
```
NEW:
```
κεφάλαιο XVIII, ο
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
"..σε κάθε περίπτωση,θα τα χρειαζόταν!"
```
NEW:
```
«σε κάθε βήμα» θα τα χρειαζόταν
```
Evidence: Gutenberg #996, Part II ch. XVIII: «He must know mathematics, for at every turn some occasion for them will present itself to him».

OLD:
```
του να του λένε,ορκιζόμενοι στην τιμή τους,
```
NEW:
```
του να του λένε, ορκιζόμενοι στην τιμή τους,
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
αλήθεια, τούς άφηνε να περάσουν,αλλά αν έλεγαν ψέματα τούς κρεμούσε επιτόπου!</div>
<div style="text-align: justify;">
Εφαρμοζόταν για καιρό αυτός ο "νόμος", και οι δικαστές άφηναν σχεδόν όλο τον
```
NEW:
```
αλήθεια, τούς άφηνε να περάσουν, αλλά αν έλεγαν ψέματα τούς κρεμούσε επιτόπου!</div>
<div style="text-align: justify;">
Εφαρμοζόταν για καιρό αυτός ο «νόμος», και οι δικαστές άφηναν σχεδόν όλο τον
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
είπαν: "Αν αφήσουμε
```
NEW:
```
είπαν: «Αν αφήσουμε
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
του και άρα πρέπει,σύμφωνα με τον νόμο,
```
NEW:
```
του και άρα πρέπει, σύμφωνα με τον νόμο,
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
πεθάνει. Αλλά,αν τον κρεμάσουμε
```
NEW:
```
πεθάνει. Αλλά, αν τον κρεμάσουμε
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
ορκίστηκε οτι θα
```
NEW:
```
ορκίστηκε ότι θα
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
νόμο, πρέπει να αφεθεί ελεύθερος!"</div>
<div style="text-align: justify;">
Δύσκολο πρόβλημα και προφανής
```
NEW:
```
νόμο, πρέπει να αφεθεί ελεύθερος!»</div>
<div style="text-align: justify;">
Δύσκολο πρόβλημα και προφανής
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
Δίλημα για τον Σάντσο Πάντσα ,
```
NEW:
```
Δίλημμα για τον Σάντσο Πάντσα, 
```
Evidence: Typo: δίλημμα.

OLD:
```
"είναι πάντα καλύτερο να κάνεις το καλό, παρά το κακό"...</div>
<div style="text-align: justify;">
Τέλος ,ένα προβληματάκι λογικής ,
```
NEW:
```
«είναι πάντα πιο αξιέπαινο να κάνεις το καλό παρά το κακό».</div>
<div style="text-align: justify;">
Τέλος, ένα προβληματάκι λογικής, 
```
Evidence: Gutenberg #996, Part II ch. LI: «they should let him pass freely, as it is always more praiseworthy to do good than to do evil».

OLD:
```
<div style="text-align: justify;">
'Eνας ταξιδιώτης
```
NEW:
```
<div style="text-align: justify;">
Ένας ταξιδιώτης
```
Evidence: Latin E with an apostrophe instead of «Έ».

OLD:
```
"Τι είπε ο Α;"
```
NEW:
```
«Τι είπε ο Α;»
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
απαντάει: "Ο Α είπε ότι είναι απατεώνας!". Εκείνη τη στιγμή,
```
NEW:
```
απαντάει: «Ο Α είπε ότι είναι απατεώνας!». Εκείνη τη στιγμή,
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
ταξιδιώτη: "Μην πιστεύεις
```
NEW:
```
ταξιδιώτη: «Μην πιστεύεις
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
ψέματα!".</div>
```
NEW:
```
ψέματα!».</div>
```
Evidence: Typography: spaces around punctuation, Greek quotation marks, accents.

OLD:
```
κατοικων Α, Β και Γ; ή κάποιων απ'αυτούς;</div>
```
NEW:
```
κατοίκων Α, Β και Γ ή κάποιων απ’ αυτούς;</div>
<details style="margin-top: 16px;"><summary style="cursor: pointer; font-weight: bold;">Δείτε την απάντηση</summary>
<p>Κανένας κάτοικος δεν μπορεί να πει «είμαι απατεώνας»: ο τίμιος θα έλεγε ψέμα και ο απατεώνας θα έλεγε αλήθεια. Άρα ο Β λέει ψέματα και είναι απατεώνας, ενώ ο Γ λέει αλήθεια και είναι τίμιος. Για τον Α δεν μπορούμε να αποφασίσουμε.</p>
</details>
```
Evidence: Answer was missing in the text. Python over all 8 cases: consistent only (A,B,C honest) = 0 0 1 and 1 0 1, so B knave, C honest, A undetermined (same answer in the reader comment of 2013-08-02).

## 44 — 0/0 = 2
OLD:
```
<span style="font-size: x-large;">$\frac{0}{0}$</span>$=2$.</div>
```
NEW:
```
$\dfrac{0}{0}=2$.</div>
```
Evidence: One formula instead of two pieces of different size.

OLD:
```
Που βρίσκεται το λάθος;</div>
```
NEW:
```
Πού βρίσκεται το λάθος;</div>
<details style="margin-top: 16px; text-align: left;"><summary style="cursor: pointer; font-weight: bold;">Δείτε την εξήγηση</summary>
<p><b>Το λάθος</b> είναι στην απλοποίηση του παράγοντα $10-10$. Ο παράγοντας αυτός ισούται με $0$ και η διαίρεση με το $0$ δεν επιτρέπεται.</p>
<p>Με τον ίδιο τρόπο θα «αποδεικνύαμε» ότι το $\frac{0}{0}$ ισούται με οποιονδήποτε αριθμό, γιατί $0=k\cdot 0$ για κάθε $k$. Γι’ αυτό το $\frac{0}{0}$ δεν ορίζεται ως αριθμός.</p>
</details>
```
Evidence: Explanation taken over from pd2_rep_B.md «## 19» (deleted post) and adapted to the $ notation. (10+10)(10-10)/(10(10-10)): the cancelled factor is 10-10 = 0. Accent: interrogative «Πού».

OLD:
```
<div style="text-align: left;">
<span style="background-color: #38761d; color: #ffe599; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 18px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;&nbsp;www.eisatopon.blogspot.com &nbsp;</span><span style="background-color: red; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: white;">&nbsp;&nbsp;</span><span style="color: white;">&nbsp;</span></span></div>
```
NEW:
```

```
Evidence: Residue: coloured signature with the old blog address (eisatopon.blogspot.com).

## 45 — Bertrand, χορδή
OLD:
```
style="clear: left; float: left; margin-bottom: -0.5em; margin-right: 1em;"
```
NEW:
```
style="margin-left: 1em; margin-right: 1em;"
```
Evidence: Layout: the picture floats left and squeezes the text beside it at 390 px; centred instead.

OLD:
```
alt="▪ 6 - Μαθηματικό κουίζ"
```
NEW:
```
alt="Κίτρινη φατσούλα με ερωτηματικά"
```
Evidence: Image 45_00 viewed: decorative smiley.

OLD:
```
Ποια είναι η σωστή απάντηση στο παράδοξο του&nbsp;Bertrand;<br />
```
NEW:
```
<p>Σε έναν κύκλο εγγράφουμε ένα ισόπλευρο τρίγωνο και επιλέγουμε στην τύχη μια χορδή του κύκλου. Ποια είναι η πιθανότητα να είναι η χορδή μεγαλύτερη από την πλευρά του τριγώνου; Το ερώτημα είναι το παράδοξο του Joseph Bertrand (1889). Ποια είναι η σωστή απάντηση;</p>

```
Evidence: The question itself was missing, so the quiz could not be answered. en.wikipedia «Bertrand paradox (probability)»: «Consider an equilateral triangle that is inscribed in a circle. Suppose a chord of the circle is chosen at random. What is the probability that the chord is longer than a side of the triangle?»; «introduced it in his work Calcul des probabilités (1889)».

OLD:
```
e) εξαρτάται<br />
<span style="background-color: #38761d; color: #ffe599; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 18px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;&nbsp;www.eisatopon.blogspot.com &nbsp;</span><span style="background-color: red; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: white;">&nbsp;&nbsp;</span><span style="color: white;">&nbsp;</span></span>
```
NEW:
```
e) εξαρτάται
<details style="margin-top: 16px;"><summary style="cursor: pointer; font-weight: bold;">Δείτε την απάντηση</summary>
<p>Η απάντηση είναι το e: εξαρτάται από το τι εννοούμε «στην τύχη». Ο ίδιος ο Bertrand έδωσε τρεις λύσεις.</p>
<ul>
<li>Διαλέγουμε τυχαία τα δύο άκρα της χορδής πάνω στον κύκλο: πιθανότητα $\frac13$.</li>
<li>Διαλέγουμε τυχαίο σημείο μιας ακτίνας και φέρνουμε εκεί την κάθετη χορδή: πιθανότητα $\frac12$.</li>
<li>Διαλέγουμε το μέσο της χορδής τυχαία μέσα στον κύκλο: πιθανότητα $\frac14$.</li>
</ul>
<p>Αν δεν οριστεί ο τρόπος επιλογής, το πρόβλημα δεν έχει μία μόνο λύση. Ο E. T. Jaynes υποστήριξε το 1973 ότι το $\frac12$ είναι η φυσική επιλογή, επειδή δεν εξαρτάται από τη θέση και το μέγεθος του κύκλου, αλλά η πρότασή του δεν έγινε δεκτή από όλους.</p>
</details>
```
Evidence: Resolution missing; the coloured signature of the old blog removed. en.wikipedia: random endpoints 1/3, random radial point 1/2, random midpoint 1/4; «the problem as stated has no unique solution»; Jaynes 1973 «The Well-Posed Problem», «Method 2 is the only one that is both scale invariant and translation invariant»; Drory 2015 «Failure and Uses of Jaynes' Principle of Transformation Groups». Own simulation, 400000 chords per method: 0.3341925 0.50135 0.2511725.

## 46 — Λάμπα του Thomson
OLD:
```
style="clear: left; float: left; margin-bottom: -0.5em; margin-right: 1em;"
```
NEW:
```
style="margin-left: 1em; margin-right: 1em;"
```
Evidence: Layout: the picture floats left and squeezes the text beside it at 390 px; centred instead.

OLD:
```
alt="▪ Το παράδοξο της λάμπας του Thompson"
```
NEW:
```
alt="Σκίτσο με μια αναμμένη λάμπα"
```
Evidence: Image 46_00 viewed; name is Thomson.

OLD:
```
Κάποια στιγμή η <b><a href="http://en.wikipedia.org/wiki/Thomson%27s_lamp"><span style="color: #990000;">λάμπα του Thompson</span></a> </b>ανάβει.
```
NEW:
```
Κάποια στιγμή η <b><a href="https://en.wikipedia.org/wiki/Thomson%27s_lamp"><span style="color: #990000;">λάμπα του Thomson</span></a></b> ανάβει.
```
Evidence: en.wikipedia «Thomson's lamp … devised in 1954 by British philosopher James F. Thomson»; Crossref: J. F. Thomson, «Tasks and Super-Tasks», Analysis 15 (Oct 1954).

OLD:
```
Μετά από 1/4 του δευτερολέπτου ξανανάβει, μετά απο 1/8 ξανασβήνει κ.ο.κ. Τίθεται
```
NEW:
```
Μετά από 1/4 του δευτερολέπτου ξανανάβει, μετά από 1/8 ξανασβήνει κ.ο.κ. Οι χρόνοι έχουν άθροισμα 1/2 + 1/4 + 1/8 + … = 1 δευτερόλεπτο. Τίθεται
```
Evidence: Accent «από»; sympy: sum 1/2^n, n>=1, = 1.

OLD:
```
η λάμπα θα είναι αναμμένη ή σβηστή;</div>
```
NEW:
```
η λάμπα θα είναι αναμμένη ή σβηστή;</div>
<p>Το πείραμα πρότεινε ο φιλόσοφος James F. Thomson το 1954. Σκέφτηκε ως εξής: η λάμπα δεν μπορεί να είναι αναμμένη, γιατί κάθε φορά που άναβε, έπειτα έσβηνε. Δεν μπορεί να είναι ούτε σβηστή, γιατί κάθε φορά που έσβηνε, έπειτα ξανάναβε. Συμπέρανε ότι μια διαδικασία με άπειρα βήματα δεν μπορεί να ολοκληρωθεί.</p>
<p><b>Μια απάντηση</b> έδωσε ο Paul Benacerraf το 1962. Η περιγραφή λέει τι κάνει η λάμπα σε κάθε στιγμή <em>πριν</em> από το τέλος του δευτερολέπτου και τίποτα για το ίδιο το τέλος. Η ακολουθία «αναμμένη, σβηστή, αναμμένη, …» δεν έχει όριο, οπότε και οι δύο τελικές καταστάσεις είναι συμβατές με την περιγραφή. Το ερώτημα δεν έχει λοιπόν αντίφαση, αλλά του λείπει ένα δεδομένο.</p>
```
Evidence: Resolution missing. SEP «Supertasks» (plato.stanford.edu/entries/spacetime-supertasks/) §1.2: «for each moment that the lamp was turned on, there is a later moment at which it was turned off … This paradox, according to Thomson, suggests that the supertask associated with the lamp is impossible»; «Benacerraf (1962) … The description of the Thomson lamp only actually specifies what the lamp is doing at each finite stage … It says nothing about what happens at 2 minutes … this by itself does not amount to a logical inconsistency». The post uses 1 second instead of 2 minutes.

## 49 — Πινόκιο
OLD:
```
style="clear: left; float: left; margin-bottom: -0.5em; margin-right: 1em;"
```
NEW:
```
style="margin-left: 1em; margin-right: 1em;"
```
Evidence: Layout: the picture floats left and squeezes the text beside it at 390 px; centred instead.

OLD:
```
alt="▪ Το παράδοξο του Πινόκιο"
```
NEW:
```
alt="Ο Πινόκιο της ταινίας της Disney με πράσινη κουρτίνα πίσω του"
```
Evidence: Image 49_00 viewed.

OLD:
```
Αν ο Πινόκιο πει ότι θα μεγαλώσει η μύτη του και δεν γίνει, θα λέει ψέματα. Αλλά επειδή η μύτη του μεγαλώνει όταν ψεύδεται, αυτή θα πρέπει να μεγαλώσει. Άρα η μύτη του Πινόκιο μεγαλώνει και όταν αυτός λέει την αλήθεια!</div>
```
NEW:
```
Η μύτη του Πινόκιο μεγαλώνει όταν, και μόνο όταν, αυτός λέει ψέματα. Τι γίνεται αν πει «Η μύτη μου μεγαλώνει τώρα»;</div>
<ul>
<li>Αν η μύτη δεν μεγαλώνει, η φράση είναι ψέμα. Τότε όμως η μύτη πρέπει να μεγαλώνει.</li>
<li>Αν η μύτη μεγαλώνει, η φράση είναι αλήθεια. Τότε όμως η μύτη δεν πρέπει να μεγαλώνει.</li>
</ul>
<p>Και στις δύο περιπτώσεις καταλήγουμε σε αντίφαση, όπως στο παράδοξο του ψεύτη («Αυτή η πρόταση είναι ψευδής»). Μια διαφορά είναι ότι ο Πινόκιο δεν μιλά για την αλήθεια ή το ψεύδος της φράσης του αλλά για τη μύτη του.</p>
<p>Το παράδοξο το σκέφτηκε το 2001 η Veronique Eldridge-Smith, 11 ετών, όταν ο πατέρας της, ο φιλόσοφος Peter Eldridge-Smith, της εξήγησε το παράδοξο του ψεύτη. Οι δυο τους υπογράφουν το άρθρο «The Pinocchio paradox» στο περιοδικό Analysis (2010).</p>
<p><b>Μια απάντηση:</b> η αντίφαση δείχνει ότι δεν μπορεί να υπάρχει μύτη που υπακούει πάντα σε αυτόν τον κανόνα. Αν πούμε απλώς «θα μεγαλώσει», το παράδοξο εξασθενεί, γιατί η μύτη μπορεί να μεγαλώσει αργότερα από κάποιο άλλο ψέμα.</p>
```
Evidence: The old conclusion («μεγαλώνει και όταν λέει την αλήθεια») is not the paradox: with the rule «grows iff he lies» both cases contradict. en.wikipedia «Pinocchio paradox»: «causes Pinocchio's nose to grow if and only if it does not grow»; «it is a special case because it has no semantic predicates»; «proposed in February 2001 by 11-year-old Veronique Eldridge-Smith … daughter of Peter Eldridge-Smith»; «The present tense … appears to provide a better opportunity to generate the liar paradox». Crossref 10.1093/analys/anp173: P. Eldridge-Smith, V. Eldridge-Smith, «The Pinocchio paradox», Analysis 70(2) 212-215, 2010. «No such nose»: the rule N <=> not-N has no solution in {0,1}.

OLD:
```
<div style="text-align: justify;">
Κάντε κλικ <a href="http://www.youtube.com/watch?feature=player_embedded&amp;v=uG4YdnpYjBA">εδώ</a>.</div>
```
NEW:
```

```
Evidence: Dead link: YouTube answers «Private video … Please sign in to verify that you may see it», oembed 403, thumbnail 404.

## DEADLINK 35
The only content is a cover picture linking to stemtec.aut.ac.nz/…/Paradoxes-and-Sophisms-in-Calculus-MAA-e-book.pdf. Plain curl and the first bytes: HTTP 403, a Cloudflare page «Just a moment…», never a PDF. No text, 0 comments. The same book is in the live post 4454940081065052233 (https://www.eisatopon.gr/2023/06/paradoxes-and-sophisms-in-calculus-pdf.html), whose Google Drive file does return %PDF.

## DUP 37 44
KEEP 44 (3574652091271605231) / DELETE 37 (747502546018821308). The same chain 0/0 = (100−100)/(100−100) = (10²−10²)/(10(10−10)) = … = 2, one step shorter, no text at all. #44 is fuller and receives the explanation. JUDGEMENT CALL: each has 1 reader comment; the one of #37 («παράγοντες … διάφοροι του μηδενός») is lost with the deletion, and the new text of #44 says the same. If the comment must stay, keep #37 with the edits above.

## DUP 41 pd1#5
KEEP pd1#5 (858090376405535225) / DELETE 41 (2408661930790542110). Same solid; pd1#5 has history, both integrals and the paint discussion, #41 has no computation (only the integrals inside the picture). What is its own is weak: it explains the paradox by «διαφορετικές διαστάσεις» with «μονοδιάστατων δακτυλίων», and misspells the name as «Gabriel’s corn». 0 comments.

## DUP 48 pd1#4
KEEP pd1#4 (8125408757106034254) / DELETE 48 (860463232270013817). Bare picture (screenshot of a French applet, «PARADOXE DE CURRY», 8 × 8 = 13 × 5, 64 = 65), no text, 0 comments; pd1#4 explains the same dissection in full.

## DUP 36 pd6#0
KEEP 36 (2243990454882883013) / DELETE pd6#0 (1923535032246821888). Same document and title; the link of pd6#0 (dl.dropbox.com/u/…) answers 404, the embedded Drive file of #36 works. 0 comments in both.

## IMG 34: decorative smiley, unrelated to the series; a sketch of the partial sums 1, 3, 7, 15, 31 would suit.
## IMG 45: decorative smiley; a circle with an inscribed equilateral triangle, one longer and one shorter chord should be shown.

## UNVERIFIED
- 43: that Russell pointed out the difference between «ψεύδομαι πάντα» and «αυτή η φράση είναι ψευδής». Searched the Wikipedia articles Epimenides paradox, Liar paradox, Russell's paradox; not there, so the attribution is removed by the edit.

## NOTES
- 34 kept although pd1#35 is on the same series: it has a reader comment, and it now has its own content (finite sums, 2-adic convergence), which pd1#35 lacks.
- 46 kept although the newer post 5891410597654683653 (label Γρίφοι) asks the same question: #46 has a comment and now gives Thomson's argument and Benacerraf's answer, which the other lacks.
- 40 kept although 3166351026145788990 (Theorem of the Day) covers the law: other examples, own explanation. Its label Παράδοξα is debatable. Published 2015-01-07 but the URL says 2025/01.
- 36: the PDF itself has an arithmetic slip that we cannot correct: «95 out of 200», «97 out of 200» should be 95/190 = 50% and 97/190 = 51,1%. The conclusion (Β leads) stays. The new text says so.
- 39: in the scan «h = 2^(n−1) cm³» should be cm (magazine misprint).
- 42: the other Simpson posts (pd2#25, pd2#35, 7802410546642375105) use cricket, elections and kidney stones; the example here is new. The content of the video itself was not checked.
- 43: the title page shown is of Part I (1605), while the episode is in Part II, ch. LI. The opening quotation is in Part I (Gutenberg #996: «taking that which his horse chose, for in this he believed lay the essence of adventures»).

## TITLE 34: «Απόδειξη» ότι 1 + 2 + 4 + 8 + 16 + … = −1: Ποιο βήμα δεν επιτρέπεται;
## TITLE 35: Βιβλίο για παράδοξα και σοφίσματα στον απειροστικό λογισμό (στα αγγλικά)
## TITLE 36: Παράδοξο με ποσοστά: Προηγείται σε κάθε ομάδα μαθητών αλλά χάνει στο σύνολο
## TITLE 37: Πού είναι το λάθος; Από το 100 − 100 στο 0/0 = 2 με διαφορά τετραγώνων
## TITLE 39: Παράδοξο του ελαιοχρωματιστή: Άπειρη επιφάνεια που βάφεται με 2π cm³ χρώμα
## TITLE 40: Νόμος του Benford: Γιατί τόσοι αριθμοί αρχίζουν από 1 και τόσο λίγοι από 9;
## TITLE 41: Σάλπιγγα του Torricelli: Άπειρη επιφάνεια, πεπερασμένος όγκος και διαστάσεις
## TITLE 42: Παράδοξο του Simpson: Πώς αντιστρέφεται ένα ποσοστό όταν ενώνουμε ομάδες (βίντεο)
## TITLE 43: Παράδοξο του ψεύτη στον Δον Κιχώτη: Ο όρκος του ταξιδιώτη και ο Σάντσο Πάντσα
## TITLE 44: «Απόδειξη» ότι 0/0 = 2 με διαφορά τετραγώνων: Ποια απλοποίηση είναι λάθος;
## TITLE 45: Παράδοξο του Bertrand: Πόσο πιθανό είναι μια χορδή να ξεπερνά την πλευρά τριγώνου;
## TITLE 46: Παράδοξο του Thomson: Μια λάμπα ανάβει και σβήνει άπειρες φορές σε 1 δευτερόλεπτο
## TITLE 48: Τετράγωνο 8 × 8 που γίνεται ορθογώνιο 13 × 5: Το σχήμα του παραδόξου 64 = 65
## TITLE 49: Παράδοξο του Πινόκιο: Τι γίνεται αν πει «Η μύτη μου μεγαλώνει τώρα»;

## DESC
- 34: Η γνωστή «απόδειξη» ότι 1 + 2 + 4 + 8 + … = −1, με εξήγηση του λάθους μέσα από τα μερικά αθροίσματα.
- 35: Εξώφυλλο και σύνδεσμος για το βιβλίο Paradoxes and Sophisms in Calculus, στα αγγλικά.
- 36: Δημοσκόπηση σε μαθητές όπου το κόμμα Α προηγείται σε κάθε ομάδα αλλά το Β στο σύνολο, με πίνακα και εξήγηση.
- 37: Μια λανθασμένη σειρά ισοτήτων που οδηγεί στο 0/0 = 2, με εξήγηση της απλοποίησης που δεν επιτρέπεται.
- 39: Σελίδα του περιοδικού Quantum για ένα σχήμα με άπειρο εμβαδόν που βυθίζεται σε δοχείο με 2π cm³ χρώμα.
- 40: Ο νόμος του πρώτου ψηφίου: ο τύπος του, μια εξήγηση με ποσοστιαία αύξηση και το παράδειγμα των δυνάμεων του 2.
- 41: Το στερεό που προκύπτει από την περιστροφή της y = 1/x έχει πεπερασμένο όγκο και άπειρη επιφάνεια.
- 42: Τι λέει το παράδοξο του Simpson, ένα παράδειγμα με δύο παίκτες του μπάσκετ και ένα βίντεο του Guillaume Riesen.
- 43: Το παράδοξο του ψεύτη από τον Επιμενίδη ως την κρίση του Σάντσο Πάντσα, και ένας γρίφος με τίμιους και απατεώνες.
- 44: Η «απόδειξη» ότι 0/0 = 2 βήμα βήμα, με εξήγηση του λάθους και του λόγου που το 0/0 δεν ορίζεται.
- 45: Κουίζ για την τυχαία χορδή κύκλου και το ισόπλευρο τρίγωνο, με τις τρεις λύσεις που έδωσε ο Bertrand.
- 46: Λάμπα που ανάβει και σβήνει σε χρόνους 1/2, 1/4, 1/8, …: το επιχείρημα του Thomson και η απάντηση του Benacerraf.
- 48: Εικόνα με τέσσερα κομμάτια ενός τετραγώνου 8 × 8 που φαίνεται να σχηματίζουν ορθογώνιο 13 × 5.
- 49: Γιατί η φράση «Η μύτη μου μεγαλώνει τώρα» οδηγεί τον Πινόκιο σε αντίφαση και ποιος σκέφτηκε το παράδοξο.
