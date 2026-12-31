# ako2 group A: posts 0–37


## 0 — Για ποια a₀ η ακολουθία aₙ₊₁ = 2ⁿ − 3aₙ είναι γνησίως αύξουσα;

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;">Να βρεθούν όλοι οι πραγματικοί αριθμοί \(a_0\) για τους οποίους η ακολουθία με \[a_{n+1}=2^n-3a_n,\quad n\ge0,\] είναι γνησίως αύξουσα.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η \(\dfrac{2^n}{5}\) ικανοποιεί την αναδρομή, γιατί \(2^n-\dfrac{3\cdot2^n}{5}=\dfrac{2^{n+1}}{5}\). Η διαφορά από αυτήν πολλαπλασιάζεται κάθε φορά επί \(-3\), άρα \[a_n=\frac{2^n}{5}+\Bigl(a_0-\frac15\Bigr)(-3)^n.\]</p>
<p style="text-align: justify;">Επομένως \[a_{n+1}-a_n=\frac{2^n}{5}-4\Bigl(a_0-\frac15\Bigr)(-3)^n.\] Αν \(a_0\ne\dfrac15\), ο δεύτερος όρος υπερισχύει για μεγάλα \(n\), επειδή \(3\gt2\), και αλλάζει πρόσημο. Τότε η ακολουθία δεν είναι αύξουσα.</p>
<p style="text-align: justify;">Αν \(a_0=\dfrac15\), τότε \(a_n=\dfrac{2^n}{5}\), που είναι γνησίως αύξουσα. Μοναδική τιμή: \(a_0=\dfrac15\).</p>
</details>
</article>
```
Evidence: python με κλάσματα, 60 όροι: αύξουσα για 1/5, όχι για 1/5 ± 10⁻⁶.

## 2 — Ζεύγη (1, 3), (2, 3), (3, 5), (4, 4), …: Ποιοι αριθμοί λείπουν στα (8, ?) και (9, ?);

OLD:
```
$(1,3), (2,3), (3,5), (4,4), (5,4), (6,3), (7,5), (8,... ), (9,... )$
```
NEW:
```
\[\begin{aligned}&amp;(1,3),\ (2,3),\ (3,5),\ (4,4),\ (5,4),\\ &amp;(6,3),\ (7,5),\ (8,\ldots),\ (9,\ldots)\end{aligned}\]
```
Evidence: Ίδια ζεύγη, δύο γραμμές για οθόνη 390 px.

OLD:
```
</article>
```
NEW:
```
<p><i>Υπόδειξη: σκεφτείτε πώς γράφονται οι αριθμοί στα αγγλικά.</i></p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ο δεύτερος αριθμός κάθε ζεύγους είναι το πλήθος των γραμμάτων του πρώτου στα αγγλικά: one 3, two 3, three 5, four 4, five 4, six 3, seven 5.</p>
<p style="text-align: justify;">Το eight έχει 5 γράμματα και το nine έχει 4. Λείπουν λοιπόν οι αριθμοί \(5\) και \(4\): \((8,5)\) και \((9,4)\).</p>
</details>
</article>
```
Evidence: python len(): 3, 3, 5, 4, 4, 3, 5 ταιριάζουν και στα επτά ζεύγη· eight 5, nine 4.

## 3 — Ακολουθία 2, 30, 130, 350, ?, 1342: Ποιος όρος λείπει;

OLD:
```
</article>
```
NEW:
```
<div style="text-align: center;">\(2,\ 30,\ 130,\ 350,\ ?,\ 1342\)</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Κάθε όρος είναι ο κύβος ενός περιττού αριθμού συν τον ίδιο τον αριθμό, \(k^3+k\): \[\begin{aligned}1+1&amp;=2, &amp; 27+3&amp;=30,\\ 125+5&amp;=130, &amp; 343+7&amp;=350.\end{aligned}\]</p>
<p style="text-align: justify;">Για \(k=9\) παίρνουμε \(729+9=738\). Έλεγχος στον τελευταίο όρο: \(11^3+11=1331+11=1342\). Λείπει ο \(738\).</p>
</details>
</article>
```
Evidence: python: k³+k για k=1,3,…,11 δίνει 2, 30, 130, 350, 738, 1342.

## 4 — Ακολουθία 1, 3, 6, 10, 15, 21, …: Ποιος είναι ο επόμενος όρος;

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι διαφορές των διαδοχικών όρων είναι \(2, 3, 4, 5, 6\), άρα η επόμενη είναι \(7\) και ο επόμενος όρος \(21+7=28\).</p>
<p style="text-align: justify;">Είναι οι τριγωνικοί αριθμοί: ο \(n\)-οστός όρος είναι \(1+2+\cdots+n=\dfrac{n(n+1)}{2}\), και για \(n=7\) δίνει \(28\).</p>
</details>
</article>
```
Evidence: n(n+1)/2 για n=1..7: 1, 3, 6, 10, 15, 21, 28.

## 5 — Ακολουθία 10, 8, 11, 9, 12, 10, 13, …: Πόσο κάνει a₃₀ + a₅₅;

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">(</mo><mn>10</mn><mo separator="true">,</mo><mn>8</mn><mo separator="true">,</mo><mn>11</mn><mo separator="true">,</mo><mn>9</mn><mo separator="true">,</mo><mn>12</mn><mo separator="true">,</mo><mn>10</mn><mo separator="true">,</mo><mn>13</mn><mo separator="true">,</mo><mo>…</mo><mtext> </mtext><mo stretchy="false">)</mo></mrow><annotation encoding="application/x-tex">(10, 8, 11, 9, 12, 10, 13, \dots)</annotation></semantics></math></span></span></span><p data-end="267"
```
NEW:
```
<div style="text-align: center;">\(10,\ 8,\ 11,\ 9,\ 12,\ 10,\ 13,\ \ldots\)</div><p data-end="267"
```
Evidence: Ίδιοι όροι με το annotation του αρχικού.

OLD:
```
<p data-end="386" data-start="269">Αν <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mi>n</mi></msub></mrow><annotation encoding="application/x-tex">a_n</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>, με <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>∈</mo><msup><mi mathvariant="double-struck">N</mi><mo>∗</mo></msup></mrow><annotation encoding="application/x-tex">n \in \mathbb{N}^*</annotation></semantics></math></span></span>, είναι ο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi></mrow><annotation encoding="application/x-tex">n</annotation></semantics></math></span></span>-οστός όρος της ακολουθίας, να υπολογιστεί η τιμή της παράστασης:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mn>30</mn></msub><mo>+</mo><msub><mi>a</mi><mn>55</mn></msub><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span><p data-end="424"
```
NEW:
```
<p data-end="386" data-start="269">Αν \(a_n\), με \(n\in\mathbb{N}^*\), είναι ο \(n\)-οστός όρος της ακολουθίας, να υπολογιστεί η τιμή της παράστασης:</p>
<div style="text-align: center;">\(a_{30}+a_{55}\)</div><p data-end="424"
```
Evidence: Ίδιος τύπος με το MathML και την εικόνα (a30 + a55 = ?).

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι όροι στις περιττές θέσεις είναι \(10, 11, 12, 13,\ldots\) και στις άρτιες \(8, 9, 10,\ldots\) Δηλαδή \[a_{2k-1}=k+9,\qquad a_{2k}=k+7.\]</p>
<p style="text-align: justify;">Για \(k=15\) είναι \(a_{30}=22\) και για \(k=28\) είναι \(a_{55}=37\). Το άθροισμα είναι \(22+37=59\), δηλαδή η επιλογή b).</p>
</details>
</article>
```
Evidence: python: a30=22, a55=37, άθροισμα 59.

## 6 — Χρυσή σπείρα και ακολουθία Fibonacci: Εμφανίζονται πράγματι στη φύση και στην τέχνη;

OLD:
```
Αυτή η φαινομενικά απλή ακολουθία εμφανίζεται συχνά στη φύση, την τέχνη, την αρχιτεκτονική και ακόμα και στη μουσική, προσφέροντας μια εκπληκτική σύνδεση μεταξύ μαθηματικών και του φυσικού κόσμου.
```
NEW:
```
Ο λόγος δύο διαδοχικών όρων της πλησιάζει τη χρυσή τομή \(\varphi=\dfrac{1+\sqrt5}{2}\approx1{,}618\), και έτσι η ακολουθία συνδέεται με τη χρυσή σπείρα.
```
Evidence: Αόριστος ισχυρισμός για τέχνη/μουσική αφαιρέθηκε· 21/13=1,615, φ=1,618 (python).

OLD:
```
Στην εικόνα βλέπουμε πώς σχηματίζεται η Χρυσή Σπείρα, μια προσεγγιστική εκδοχή της λογαριθμικής σπείρας. Τα τετράγωνα που εμφανίζονται έχουν πλευρές με μήκη ίσα με αριθμούς της ακολουθίας Fibonacci. Σχεδιάζοντας τόξα που ενώνουν τις αντίστοιχες γωνίες, προκύπτει η εμβληματική σπείρα, η οποία χαρακτηρίζεται από την αρμονία και την αισθητική ισορροπία.
```
NEW:
```
Στην εικόνα βλέπουμε τη σπείρα Fibonacci. Τα τετράγωνα έχουν πλευρές ίσες με αριθμούς της ακολουθίας Fibonacci (φαίνονται οι αριθμοί 5, 8, 13 και 21), και μέσα σε καθένα σχεδιάζουμε ένα τεταρτοκύκλιο που ενώνει δύο απέναντι κορυφές. Η καμπύλη που προκύπτει είναι μια πολύ καλή προσέγγιση της χρυσής σπείρας, δηλαδή της λογαριθμικής σπείρας που μεγαλώνει κατά \(\varphi\) σε κάθε τέταρτο της στροφής. Δεν είναι όμως ακριβώς η ίδια καμπύλη, γιατί αποτελείται από τόξα κύκλων.
```
Evidence: Wikipedia «Golden spiral» (ανοίχτηκε): η Fibonacci spiral προσεγγίζει τη golden spiral, δεν είναι λογαριθμική.

OLD:
```
<b>Πού εμφανίζεται η Χρυσή Σπείρα;</b></div><div style="text-align: justify;">Αυτό το μοτίβο δεν είναι απλώς ένα μαθηματικό τέχνασμα, αλλά εμφανίζεται σε πολλά φυσικά και τεχνητά συστήματα:</div><div style="text-align: justify;"><ul><li><b>Κοχύλια</b> ναυτίλου και άλλα θαλάσσια όστρακα, όπου η ανάπτυξη των θαλάμων τους ακολουθεί τη λογαριθμική σπείρα</li><li><b>Ηλιοτρόπια</b>, στις διατάξεις των σπόρων τους, οι οποίοι σχηματίζουν σπειροειδή μοτίβα βασισμένα στη Χρυσή Αναλογία</li><li><b>Γαλαξίες</b>, όπως ο Σπειροειδής Γαλαξίας της Ανδρομέδας, που ακολουθεί αυτή τη σπειροειδή δομή</li><li><b>Αναλογίες</b> στην τέχνη και την αρχιτεκτονική, από το Παρθενώνα μέχρι τον σχεδιασμό σύγχρονων κτιρίων και έργων τέχνης</li></ul></div><div style="text-align: justify;">Η ανθρώπινη ανατομία, όπως οι αναλογίες του προσώπου και των άκρων, που συχνά σχετίζονται με τη Χρυσή Τομή</div><div style="text-align: justify;">Μπορείτε να βρείτε τη Χρυσή Σπείρα γύρω σας;</div><div style="text-align: justify;">Εξερευνήστε το περιβάλλον σας! Παρατηρήστε φυτά, κοχύλια, ακόμα και τη διάταξη των κυμάτων στον ωκεανό. Η Χρυσή Σπείρα είναι παντού και αποδεικνύει τη μαγεία της μαθηματικής τάξης στη φύση.</div>
```
NEW:
```
<b>Εμφανίζεται η χρυσή σπείρα στη φύση και στην τέχνη;</b></div><div style="text-align: justify;">Λέγεται συχνά πως ναι. Τα περισσότερα γνωστά παραδείγματα όμως δεν επιβεβαιώνονται από τις μετρήσεις:</div><div style="text-align: justify;"><ul><li><b>Κοχύλια:</b> ο ναυτίλος μεγαλώνει πράγματι σε λογαριθμική σπείρα, αλλά η γωνία της διαφέρει συνήθως καθαρά από τη γωνία της χρυσής σπείρας.</li><li><b>Ηλιοτρόπια:</b> εδώ υπάρχει πραγματική σχέση με τη χρυσή τομή, επειδή διαδοχικοί σπόροι απέχουν κατά τη χρυσή γωνία, περίπου 137,5°. Η διάταξη μοιάζει όμως περισσότερο με σπείρα του Φερμά παρά με λογαριθμική.</li><li><b>Γαλαξίες:</b> η γωνία των σπειροειδών βραχιόνων αλλάζει με την απόσταση από το κέντρο, ενώ στη χρυσή σπείρα μένει σταθερή.</li><li><b>Παρθενώνας και ανθρώπινο σώμα:</b> ο μαθηματικός George Markowsky (<i>Misconceptions about the Golden Ratio</i>, The College Mathematics Journal) κατατάσσει και τα δύο στις παρανοήσεις για τη χρυσή τομή. Για τον Παρθενώνα σημειώνει ότι οι διαστάσεις διαφέρουν από πηγή σε πηγή, οπότε καθένας μπορεί να διαλέξει όσες του ταιριάζουν.</li></ul></div><div style="text-align: justify;">Η σπείρα Fibonacci είναι λοιπόν πρώτα απ' όλα μια όμορφη γεωμετρική κατασκευή. Πηγή για τις σπείρες στη φύση: <a href="https://en.wikipedia.org/wiki/Golden_spiral">Golden spiral, Wikipedia</a> (στα αγγλικά).</div>
```
Evidence: Wikipedia «Golden spiral» (nautilus, galaxies, phyllotaxis/golden angle) και Markowsky, CMJ (PDF, ενότητες Parthenon, Human Body) διαβάστηκαν· 360°(1−1/φ)=137,5°.

## 7 — Χρυσή τομή και αριθμοί Fibonacci στην καθημερινή ζωή: Ομιλία για αλήθειες και μύθους

OLD:
```
http://www.blod.gr/lectures/Pages/viewlecture.aspx?LectureID=1715#
```
NEW:
```
https://www.blod.gr/lectures/i-hrysi-tomi-kai-oi-arithmoi-fibonacci-stin-kathimerini-mas-zoi/
```
Evidence: Ο παλιός σύνδεσμος καταλήγει στην αρχική σελίδα με 403· η νέα διεύθυνση απαντά 200, ίδιος τίτλος και ομιλητής.

OLD:
```
<i>Κάντε κλικ στην εικόνα.</i></span></div>
```
NEW:
```
<i>Κάντε κλικ στην εικόνα για την ομιλία (18 Νοεμβρίου 2014, 53 λεπτά).</i></span></div>
<div style="text-align: justify;">
Η εικόνα δείχνει τον ορισμό: χωρίζουμε ένα τμήμα μήκους \(1\) σε μεγάλο μέρος \(x\) και μικρό \(1-x\), ώστε \(\dfrac1x=\dfrac{x}{1-x}\). Προκύπτει \(x^2+x-1=0\), άρα \(x=\dfrac{\sqrt5-1}{2}\approx0{,}618\) και ο λόγος \(\dfrac1x\) είναι \(\varphi\approx1{,}618\).</div>
```
Evidence: Σελίδα blod.gr: 18/11/2014, διάρκεια 53:55· sympy: ρίζα 0,6180, 1/x=1,6180.

## 9 — Μεγάπτερες φάλαινες σχηματίζουν σπείρα Fibonacci με φυσαλίδες στην Ανταρκτική (βίντεο)

OLD:
```
Η σπείρα ή ακολουθία Fibonacci, είναι ένα μοτίβο που εισήγαγε ο Ιταλός μαθηματικός Λεονάρντο της Πίζας και πέραν της μαθηματικής του ουσίας, έχει παρατηρηθεί σε διάφορες μορφές στη φύση: από τα κοχύλια σαλιγκαριών έως τις διατάξεις φύλλων στα δέντρα.
```
NEW:
```
Η σπείρα Fibonacci σχεδιάζεται με τεταρτοκύκλια μέσα σε τετράγωνα που έχουν πλευρές 1, 1, 2, 3, 5, 8, 13, …, τους αριθμούς δηλαδή της ακολουθίας Fibonacci, που πήρε το όνομά της από τον Ιταλό μαθηματικό Λεονάρντο της Πίζας.
```
Evidence: Σπείρα και ακολουθία είναι διαφορετικά πράγματα· κατασκευή από Wikipedia «Golden spiral».

OLD:
```
H συγκεκριμένη τεχνική κυνηγιού, εκτελείται συνήθως από ομάδες τεσσάρων ή πέντε φαλαινών: Οι -εν προκειμένω Μεγάπτερες- φάλαινες καταδύονται αρκετές εκατοντάδες μέτρα απελευθερώνοντας φυσαλίδες σε σπειροειδές μοτίβο: Πλην όμως «σε μία ακριβή στιγμή και με ακριβή σειρά».
```
NEW:
```
Η τεχνική στηρίζεται στον συγχρονισμό: οι μεγάπτερες φάλαινες καταδύονται και αφήνουν φυσαλίδες προς τα πάνω. Συνήθως μία φάλαινα οδηγεί και φτιάχνει τις φυσαλίδες, ενώ οι άλλες κολυμπούν γύρω από τα ψάρια και τα σπρώχνουν μέσα στην παγίδα.
```
Evidence: ScienceAlert (ανοίχτηκε): «One whale is usually the lead bubble blower…»· «4–5 φάλαινες, εκατοντάδες μέτρα» δεν υπάρχει στην πηγή.

OLD:
```
«Το σχήμα εκτελέστηκε τέλεια, ήταν έκανε απίστευτο», δήλωσε ο Van den Bemd , προσθέτοντας ότι ήταν μια στιγμή που «δεν θα ξεχάσει ποτέ»
```
NEW:
```
«Το σχήμα της σπείρας Fibonacci, τέλεια εκτελεσμένο, το έκανε απίστευτο», δήλωσε ο Van den Bemd, προσθέτοντας ότι ήταν μια στιγμή που δεν θα ξεχάσει ποτέ.
```
Evidence: ScienceAlert: "The Fibonacci spiral shape executed perfectly made it incredible".

OLD:
```
Eπαγγελματίας φωτογράφος και πολικός ξεναγός, ο Piet van den Bemd βρέθκε
```
NEW:
```
Επαγγελματίας φωτογράφος και πολικός ξεναγός, ο Piet van den Bemd βρέθηκε
```
Evidence: Ορθογραφικό, λατινικό E.

OLD:
```
συμμετρτικού μοτίβου, υψώνονταν δύο γιγαντιαία
```
NEW:
```
συμμετρικού μοτίβου υψώθηκαν δύο γιγαντιαία
```
Evidence: Ορθογραφικό.

OLD:
```
οι φάλειανες χρησιμοποιούν
```
NEW:
```
οι φάλαινες χρησιμοποιούν
```
Evidence: Ορθογραφικό.

OLD:
```
Αυτή η τελευταία στρατηγική ονομάζεται κυνήγι με δίχτυ φυσαλίδων και βασίζεται στην λεπτομερή συνεργασία
```
NEW:
```
Αυτή η τελευταία στρατηγική ονομάζεται κυνήγι με δίχτυ φυσαλίδων και βασίζεται στην προσεκτική συνεργασία
```
Evidence: ScienceAlert: "careful cooperation between two or more humpbacks".

OLD:
```
Κάποιοι μερικοί βλέπουν πίσω από αυτή τη σπείρα, μία μαθηματική ακολουθία στη φύση, ως αποτέλεσμα κάποιας βαθύτερης μορφής αιτιότητας, σε περιπτώσεις όμως αυτή το σχήμα πρόκειται απλώς για μια καλοφτιαγμένη σπείρα, πιθανότατα δε αποτέλεσμα ενός καλά εξασκημένου χρονισμού.
```
NEW:
```
Μερικοί βλέπουν τα σχήματα Fibonacci στη φύση ως αποτέλεσμα κάποιας βαθύτερης αποδοτικότητας. Σε περιπτώσεις όπως αυτή, όμως, πρόκειται απλώς για μια σφιχτή σπείρα, πιθανότατα αποτέλεσμα καλά εξασκημένου χρονισμού.
```
Evidence: ScienceAlert: "merely a tight spiral, one likely the result of well-practiced timing".

## 10 — Διαίρεση με το 3 ή πολλαπλασιασμός με το 4: Ο 100ός όρος της ακολουθίας 20, 81, 27, …

OLD:
```
Aν ένας αριθμός διαιρείται με το τρία, τότε διαιρέστε τον με το τρία.
```
NEW:
```
Αν ένας αριθμός διαιρείται με το τρία, τότε τον διαιρείτε με το τρία.
```
Evidence: Λατινικό A, ομοιόμορφη έκφραση.

OLD:
```
στο επόμενο πολλαπλάσιο. του τρία.
```
NEW:
```
στο επόμενο πολλαπλάσιο του τρία.
```
Evidence: Περισσευούμενη τελεία.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Συνεχίζουμε με τους κανόνες: \[\begin{aligned}&amp;20,\ 81,\ 27,\\ &amp;9,\ 3,\ 1,\ 6,\ 2,\ 9,\ 3,\ 1,\ 6,\ 2,\ \ldots\end{aligned}\] Για παράδειγμα \(20\cdot4=80\to81\), \(1\cdot4=4\to6\) και \(2\cdot4=8\to9\).</p>
<p style="text-align: justify;">Από τον 4ο όρο και μετά επαναλαμβάνονται οι πέντε αριθμοί \(9, 3, 1, 6, 2\). Απομένουν \(100-3=97=5\cdot19+2\) όροι, άρα ο 100ός είναι ο δεύτερος της πεντάδας, ο \(3\).</p>
</details>
</article>
```
Evidence: python προσομοίωση: 20, 81, 27, 9, 3, 1, 6, 2, 9, …· 100ός όρος 3.

## 12 — Αναδρομική ακολουθία aₙ₊₂ = (aₙ₊₁ + 1)/aₙ με a₁ = 1776, a₂ = 1999: Ποιος είναι ο a₂₀₀₂;

OLD:
```
$α_1=1776$, $α_2=1999$, .... , $α_{n+2}= \dfrac{a_{n+1}+1}{a_n}$
```
NEW:
```
\(a_1=1776,\quad a_2=1999\)</div><div style="text-align: center;">\(a_{n+2}=\dfrac{a_{n+1}+1}{a_n},\quad n\ge1\)
```
Evidence: Ίδιος τύπος, ενιαίο σύμβολο a.

OLD:
```
$α_{2002}$.</div>
```
NEW:
```
\(a_{2002}\).</div>
```
Evidence: Ενιαίο σύμβολο a.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε \(a_1=x\) και \(a_2=y\). Οι επόμενοι όροι είναι \[\begin{aligned}a_3&amp;=\frac{y+1}{x}, &amp; a_4&amp;=\frac{x+y+1}{xy},\\ a_5&amp;=\frac{x+1}{y}, &amp; a_6&amp;=x,\quad a_7=y.\end{aligned}\]</p>
<p style="text-align: justify;">Η ακολουθία επαναλαμβάνεται λοιπόν ανά πέντε όρους. Επειδή \(2002=5\cdot400+2\), είναι \(a_{2002}=a_2=1999\).</p>
</details>
</article>
```
Evidence: python με ακριβή κλάσματα: a6=1776, a7=1999, a2002=1999.

## 13 — Απόδειξη με επαγωγή του τύπου για τον n-οστό όρο της ακολουθίας Fibonacci

OLD:
```
Nα αποδειχθεί ότι ο $n$-οστός όρος της $F_n$, δίνεται από τον τύπο </div>
```
NEW:
```
Να αποδειχθεί ότι ο $n$-οστός όρος $F_n$ δίνεται από τον τύπο της εικόνας:</div>
```
Evidence: Λατινικό N, διατύπωση.

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;">\[F_n=\frac1{\sqrt5}\left(\left(\frac{1+\sqrt5}2\right)^{n}-\left(\frac{1-\sqrt5}2\right)^{n}\right)\]</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω \(\varphi=\dfrac{1+\sqrt5}{2}\) και \(\psi=\dfrac{1-\sqrt5}{2}\). Είναι οι ρίζες της \(x^2=x+1\), άρα \(\varphi^{n+2}=\varphi^{n+1}+\varphi^n\) και \(\psi^{n+2}=\psi^{n+1}+\psi^n\).</p>
<p style="text-align: justify;">Θέτουμε \(G_n=\dfrac{\varphi^n-\psi^n}{\sqrt5}\). Αφαιρώντας τις δύο ισότητες βρίσκουμε \(G_{n+2}=G_{n+1}+G_n\), δηλαδή την ίδια αναδρομή με την \(F_n\).</p>
<p style="text-align: justify;">Οι πρώτοι όροι συμφωνούν: \(\varphi-\psi=\sqrt5\), άρα \(G_1=1\), και \(\varphi+\psi=1\), άρα \[G_2=\frac{(\varphi-\psi)(\varphi+\psi)}{\sqrt5}=1.\] Με επαγωγή \(F_n=G_n\) για κάθε \(n\ge1\).</p>
</details>
</article>
```
Evidence: sympy: ο τύπος δίνει 1, 1, 2, 3, 5, 8, 13, … για n=1..30.

## 14 — Ακολουθία √4, √(4+12), √(4+12+20), …: Ποιος είναι ο νιοστός όρος;

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;">\[\begin{aligned}a_1&amp;=\sqrt4\\ a_2&amp;=\sqrt{4+12}\\ a_3&amp;=\sqrt{4+12+20}\\ a_4&amp;=\sqrt{4+12+20+28}\\ &amp;\;\;\vdots\\ a_n&amp;=\ ?\end{aligned}\]</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι προσθετέοι είναι \(4\cdot1,\ 4\cdot3,\ 4\cdot5,\ 4\cdot7,\ldots\), ο \(n\)-οστός \(4(2n-1)\). Το άθροισμα των \(n\) πρώτων περιττών αριθμών είναι \(n^2\), άρα \[\begin{aligned}a_n&amp;=\sqrt{4\,(1+3+\cdots+(2n-1))}\\ &amp;=\sqrt{4n^2}=2n.\end{aligned}\]</p>
</details>
</article>
```
Evidence: python: a1..a7 = 2, 4, …, 14.

## 15 — Πώς βγαίνει ο τύπος του Binet για τους αριθμούς Fibonacci με γεννήτρια συνάρτηση

OLD:
```
<p>



<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>F</mi><mn>0</mn></msub><mo>=</mo><mn>0</mn><mo separator="true">,</mo><mspace width="1em"></mspace><msub><mi>F</mi><mn>1</mn></msub><mo>=</mo><mn>1</mn><mo separator="true">,</mo><mspace width="1em"></mspace><msub><mi>F</mi><mi>n</mi></msub><mo>=</mo><msub><mi>F</mi><mrow><mi>n</mi><mo>−</mo><mn>1</mn></mrow></msub><mo>+</mo><msub><mi>F</mi><mrow><mi>n</mi><mo>−</mo><mn>2</mn></mrow></msub><mtext>&nbsp;&nbsp;</mtext><mo stretchy="false">(</mo><mi>n</mi><mo>≥</mo><mn>2</mn><mo stretchy="false">)</mo><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span></p>
```
NEW:
```
<div style="text-align: justify;">\[\begin{aligned}F_0&amp;=0,\quad F_1=1,\\ F_n&amp;=F_{n-1}+F_{n-2}\quad(n\ge2)\end{aligned}\]</div>
```
Evidence: Ίδιος τύπος με το MathML.

OLD:
```
<p>



<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>F</mi><mi>n</mi></msub><mo>=</mo><mfrac><mrow><msup><mi>φ</mi><mi>n</mi></msup><mo>−</mo><msup><mi>ψ</mi><mi>n</mi></msup></mrow><mrow><mi>φ</mi><mo>−</mo><mi>ψ</mi></mrow></mfrac><mo separator="true">,</mo></mrow></semantics></math></span></span></span></p>
```
NEW:
```
<div style="text-align: justify;">\[F_n=\frac{\varphi^n-\psi^n}{\varphi-\psi},\]</div>
```
Evidence: Ίδιος τύπος με MathML και εικόνα· sympy n=0..30.

OLD:
```
<p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>φ</mi><mo>=</mo><mfrac><mrow><mn>1</mn><mo>+</mo><msqrt><mn>5</mn></msqrt></mrow><mn>2</mn></mfrac><mo separator="true">,</mo><mspace width="1em"></mspace><mi>ψ</mi><mo>=</mo><mfrac><mrow><mn>1</mn><mo>−</mo><msqrt><mn>5</mn></msqrt></mrow><mn>2</mn></mfrac><mi mathvariant="normal">.</mi></mrow><annotation encoding="application/x-tex">\varphi = \frac{1+\sqrt{5}}{2},\quad \psi = \frac{1-\sqrt{5}}{2}.</annotation></semantics></math></span></span></span></p>
```
NEW:
```
<div style="text-align: justify;">\[\varphi=\frac{1+\sqrt5}{2},\quad\psi=\frac{1-\sqrt5}{2}.\]</div>
```
Evidence: Από το annotation του αρχικού.

OLD:
```
<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>φ</mi></mrow><annotation encoding="application/x-tex">\varphi</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">φ</span></span></span></span> και της «συζυγούς» της <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ψ</mi></mrow><annotation encoding="application/x-tex">\psi</annotation></semantics></math></span></span>.</p>
```
NEW:
```
\(\varphi\) και της «συζυγούς» της \(\psi\).</p>
```
Evidence: Κατάλοιπα katex.

OLD:
```
<p>



<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>G</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>=</mo><mfrac><mi>x</mi><mrow><mn>1</mn><mo>−</mo><mi>x</mi><mo>−</mo><msup><mi>x</mi><mn>2</mn></msup></mrow></mfrac><mi mathvariant="normal">.</mi></mrow><annotation encoding="application/x-tex">G(x) = \frac{x}{1 - x - x^2}.</annotation></semantics></math></span></span></span></p>
```
NEW:
```
<div style="text-align: justify;">\[\begin{aligned}G(x)&amp;=\sum_{n=0}^{\infty}F_nx^n\\ &amp;=\frac{x}{1-x-x^2}.\end{aligned}\]</div>
```
Evidence: sympy series: 0, 1, 1, 2, 3, 5, 8, …

OLD:
```
<p data-end="1326" data-start="1237" style="text-align: justify;">Η ανάλυση σε μερικά κλάσματα και η επέκταση σε σειρά δυνάμεων οδηγεί στον κλειστό τύπο.</p>
```
NEW:
```
<p style="text-align: justify;">Η ανάλυση σε μερικά κλάσματα και η επέκταση σε σειρά δυνάμεων οδηγεί στον κλειστό τύπο. Επειδή \(1-x-x^2=(1-\varphi x)(1-\psi x)\), είναι \[\begin{aligned}G(x)=\frac{1}{\varphi-\psi}\Bigl(&amp;\frac1{1-\varphi x}\\ &amp;-\frac1{1-\psi x}\Bigr),\end{aligned}\] και ο συντελεστής του \(x^n\) είναι ακριβώς \(\dfrac{\varphi^n-\psi^n}{\varphi-\psi}\).</p>
```
Evidence: sympy: η διαφορά των δύο μελών απλοποιείται σε 0.

OLD:
```
<p>





<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mo>+</mo><mi>x</mi><mo>+</mo><msup><mi>x</mi><mn>2</mn></msup><mo>+</mo><msup><mi>x</mi><mn>3</mn></msup><mo>+</mo><mo>⋯</mo><mo>=</mo><mfrac><mn>1</mn><mrow><mn>1</mn><mo>−</mo><mi>x</mi></mrow></mfrac><mo separator="true">,</mo><mspace width="1em"></mspace><mi mathvariant="normal">∣</mi><mi>x</mi><mi mathvariant="normal">∣</mi><mo>&lt;</mo><mn>1..</mn></mrow></semantics></math></span></span></span></p>
```
NEW:
```
<div style="text-align: justify;">\[1+x+x^2+x^3+\cdots=\frac{1}{1-x},\quad|x|\lt1\]</div>
```
Evidence: Ίδιος τύπος, γνωστή σειρά· sympy.

OLD:
```
μετατρέπεται σε έναν απλό κλάσμα
```
NEW:
```
μετατρέπεται σε ένα απλό κλάσμα
```
Evidence: Γραμματικό.

OLD:
```
Η ακολουθία <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mo separator="true">,</mo><mn>3</mn><mo separator="true">,</mo><mn>6</mn><mo separator="true">,</mo><mn>10</mn><mo separator="true">,</mo><mn>15</mn><mo separator="true">,</mo><mo>…</mo></mrow><annotation encoding="application/x-tex">1,3,6,10,15,\ldots</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord">1</span><span class="mpunct">,</span><span class="mspace"></span><span class="mord">3</span><span class="mpunct">,</span><span class="mspace"></span><span class="mord">6</span><span class="mpunct">,</span><span class="mspace"></span><span class="mord">10</span><span class="mpunct">,</span><span class="mspace"></span><span class="mord">15</span><span class="mpunct">,</span><span class="mspace"></span><span class="minner">…</span></span></span></span> (οι τριγωνικοί αριθμοί) έχει γεννήτρια:</p>
```
NEW:
```
Η ακολουθία \(1, 3, 6, 10, 15, \ldots\) των τριγωνικών αριθμών \(T_n=\dfrac{n(n+1)}{2}\), \(n\ge1\), έχει γεννήτρια:</p>
```
Evidence: Κατάλοιπα katex, διατύπωση.

OLD:
```
<p>


<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac><mi>x</mi><mrow><mo stretchy="false">(</mo><mn>1</mn><mo>−</mo><mi>x</mi><msup><mo stretchy="false">)</mo><mn>3</mn></msup></mrow></mfrac><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span></p>
```
NEW:
```
<div style="text-align: justify;">\[\sum_{n=1}^{\infty}T_nx^n=\frac{x}{(1-x)^3}\]</div>
```
Evidence: sympy series: x + 3x² + 6x³ + 10x⁴ + 15x⁵ + …

OLD:
```
<p>


<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>G</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>=</mo><mfrac><mi>x</mi><mrow><mn>1</mn><mo>−</mo><mi>x</mi><mo>−</mo><msup><mi>x</mi><mn>2​</mn></msup></mrow></mfrac></mrow></semantics></math></span></span></span></p>
```
NEW:
```
<div style="text-align: justify;">\[G(x)=\frac{x}{1-x-x^2}\]</div>
```
Evidence: Ίδιος τύπος με το MathML.

## 16 — Οι αγελάδες του Ναραγιάνα: Η ακολουθία 1, 1, 1, 2, 3, 4, 6, 9, 13, 19, …

OLD:
```
Κάθε αγελάδα <strong data-end="539" data-start="519">αρχίζει να γεννά</strong> από το <strong data-end="574" data-start="547">3ο έτος της ηλικίας της</strong>.
```
NEW:
```
Κάθε αγελάδα <strong data-end="539" data-start="519">αρχίζει να γεννά</strong> όταν κλείσει τα <strong data-end="574" data-start="547">τρία έτη</strong>, δηλαδή από το 4ο έτος της ζωής της.
```
Evidence: el.wikipedia: «αρχίζοντας από το τέταρτο έτος της ζωής της»· MathWorld: «from the age of three»· μόνο έτσι N₃=2.

OLD:
```
Ο Ναραγιάνα ρώτησε:
```
NEW:
```
Ο Ναραγιάνα έθεσε το ερώτημα για 20 χρόνια. Γενικά ρωτάμε:
```
Evidence: en.wikipedia «Supergolden ratio»: ρώτησε για 20 χρόνια.

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>N</mi><mn>0</mn></msub><mo>=</mo><mn>1</mn><mo separator="true">,</mo><mspace width="1em"></mspace><msub><mi>N</mi><mn>1</mn></msub><mo>=</mo><mn>1</mn><mo separator="true">,</mo><mspace width="1em"></mspace><msub><mi>N</mi><mn>2</mn></msub><mo>=</mo><mn>1</mn></mrow></semantics></math></span></span></span><p data-end="848" data-start="825">και για κάθε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>≥</mo><mn>3</mn></mrow><annotation encoding="application/x-tex">n ≥ 3</annotation></semantics></math></span></span>:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>N</mi><mi>n</mi></msub><mo>=</mo><msub><mi>N</mi><mrow><mi>n</mi><mo>−</mo><mn>1</mn></mrow></msub><mo>+</mo><msub><mi>N</mi><mrow><mi>n</mi><mo>−</mo><mn>3​</mn></mrow></msub></mrow></semantics></math></span></span></span>
```
NEW:
```
<div style="text-align: justify;">Έστω \(N_n\) το πλήθος των ζώων μετά από \(n\) χρόνια, με αρχή ένα νεογέννητο. Τότε \[N_0=N_1=N_2=1\] και για κάθε \(n\ge3\): \[N_n=N_{n-1}+N_{n-3}\]</div>
```
Evidence: Ίδια αναδρομή (OEIS A000930)· python προσομοίωση κοπαδιού.

OLD:
```
Δηλαδή, κάθε νέος όρος είναι το άθροισμα της προηγούμενης χρονιάς και της χρονιάς πριν τρία χρόνια.
```
NEW:
```
Κάθε χρονιά υπάρχουν όσα ζώα υπήρχαν την προηγούμενη, συν ένα μοσχαράκι για κάθε ζώο που ζούσε ήδη πριν από τρία χρόνια.
```
Evidence: Εξήγηση της αναδρομής, ελεγμένη με προσομοίωση.

OLD:
```
<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>≈</mo><mn>1.46557</mn></mrow><annotation encoding="application/x-tex">≈ 1.46557</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mrel">≈</span><span class="mspace"></span></span><span class="base"><span class="strut"></span><span class="mord">1.46557</span></span></span></span>.</p>
```
NEW:
```
\(\approx1{,}46557\), τη ρίζα της εξίσωσης \(x^3=x^2+1\).</p>
```
Evidence: python: N₆₀/N₅₉ = 1,465571.

OLD:
```
Η ακολουθία εμφανίζεται σε <strong data-end="1443" data-start="1417">συνδυαστικά προβλήματα</strong> (combinatorics) και σε <strong data-end="1500" data-start="1467">προβλήματα διάσπασης ακεραίων</strong>.</p>
```
NEW:
```
Ο όρος \(N_n\) δίνει και το πλήθος των τρόπων να γραφτεί ο \(n\) ως άθροισμα από \(1\) και \(3\), όταν μετράει η σειρά των προσθετέων. Για παράδειγμα \(4=1+1+1+1=1+3=3+1\), άρα \(N_4=3\).</p>
```
Evidence: en.wikipedia/MathWorld (compositions into 1 and 3)· python απαρίθμηση n=0..15.

OLD:
```
Ο μόνος <strong data-end="1525" data-start="1515">Fermat</strong> αριθμός στην ακολουθία είναι το <strong data-end="1563" data-start="1558">3</strong> (N₅).</p>
```
NEW:
```
Ο μόνος αριθμός του Φερμά (\(2^{2^k}+1\)) στην ακολουθία είναι το <strong>3</strong>, δηλαδή ο \(N_4\).</p>
```
Evidence: Bhoi & Ray, Integers 22 (2022) A16 (ανοίχτηκε)· εκεί N₅ επειδή αρχίζει με N₀=0· εδώ στον πίνακα N₄=3.

OLD:
```
Το <strong data-end="1584" data-start="1578">88</strong> είναι η μόνη <strong data-end="1610" data-start="1598">repdigit</strong> (όλοι οι ψηφια ίδιοι) της ακολουθίας.</p>
```
NEW:
```
Το <strong>88</strong> (\(N_{13}\)) είναι ο μόνος όρος με δύο ή περισσότερα ψηφία που είναι όλα ίδια.</p>
```
Evidence: arXiv 2007.12797, Corollary 3 (ανοίχτηκε)· python N₁₃=88, κανένας άλλος ως N₃₉₉.

## 17 — Ομοιόμορφη σύγκλιση ακολουθίας συναρτήσεων: Ορισμός, κριτήριο, παράδειγμα xⁿ και ιδιότητες

OLD:
```
<p data-end="328" data-start="45">Μια ακολουθία συναρτήσεων <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">{</mo><msub><mi>f</mi><mi>n</mi></msub><mo stretchy="false">}</mo></mrow><annotation encoding="application/x-tex">\{f_n\}</annotation></semantics></math></span></span>, με <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>f</mi><mi>n</mi></msub><mo>:</mo><mi>X</mi><mo>→</mo><mi mathvariant="double-struck">R</mi></mrow><annotation encoding="application/x-tex">f_n:X\to \mathbb{R}</annotation></semantics></math></span></span>&nbsp;(ή γενικότερα σε μετρικό χώρο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>Y</mi></mrow><annotation encoding="application/x-tex">Y</annotation></semantics></math></span></span>), λέγεται ότι <strong data-end="185" data-start="161">συγκλίνει ομοιόμορφα</strong> σε συνάρτηση <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>f</mi><mo>:</mo><mi>X</mi><mo>→</mo><mi mathvariant="double-struck">R</mi></mrow><annotation encoding="application/x-tex">f:X\to\mathbb{R}</annotation></semantics></math></span></span>&nbsp;αν για κάθε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ε</mi><mo>&gt;</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\varepsilon&gt;0</annotation></semantics></math></span></span>&nbsp;υπάρχει <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi></mrow><annotation encoding="application/x-tex">N</annotation></semantics></math></span></span>&nbsp;ώστε για όλα τα <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>≥</mo><mi>N</mi></mrow><annotation encoding="application/x-tex">n\ge N</annotation></semantics></math></span></span>και για <strong data-end="307" data-start="299">κάθε</strong> <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>x</mi><mo>∈</mo><mi>X</mi></mrow><annotation encoding="application/x-tex">x\in X</annotation></semantics></math></span></span>&nbsp;να ισχύει</p><p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">∣</mi><msub><mi>f</mi><mi>n</mi></msub><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>−</mo><mi>f</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mi mathvariant="normal">∣</mi><mo>&lt;</mo><mi>ε</mi><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span></p>
```
NEW:
```
<div style="text-align: justify;">Μια ακολουθία συναρτήσεων \(\{f_n\}\), με \(f_n:X\to\mathbb{R}\) (ή γενικότερα με τιμές σε μετρικό χώρο \(Y\)), λέγεται ότι <strong>συγκλίνει ομοιόμορφα</strong> στη συνάρτηση \(f:X\to\mathbb{R}\) αν για κάθε \(\varepsilon\gt0\) υπάρχει \(N\) ώστε για όλα τα \(n\ge N\) και για κάθε \(x\in X\) να ισχύει \[|f_n(x)-f(x)|\lt\varepsilon.\]</div>
```
Evidence: Ίδιος ορισμός, καθαρή LaTeX.

OLD:
```
Η απαίτηση «το ίδιο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi></mrow><annotation encoding="application/x-tex">N</annotation></semantics></math></span></span>&nbsp;να δουλεύει για όλα τα <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>x</mi></mrow><annotation encoding="application/x-tex">x</annotation></semantics></math></span></span>» κάνει την ομοιόμορφη σύγκλιση αυστηρότερη από την <strong data-end="483" data-start="468">κατά σημείο</strong> (pointwise) σύγκλιση.<span><!--more--></span><p></p>
```
NEW:
```
<div style="text-align: justify;">Στο σχήμα η μαύρη καμπύλη είναι η \(f\) και οι διακεκομμένες είναι οι \(f-\varepsilon\) και \(f+\varepsilon\). Ομοιόμορφη σύγκλιση σημαίνει ότι από κάποιον δείκτη και μετά ολόκληρη η γραφική παράσταση της \(f_n\) μένει μέσα σε αυτή τη ζώνη. Η κόκκινη καμπύλη βγαίνει από τη ζώνη, η μπλε μένει μέσα.</div><div style="text-align: justify;">Η απαίτηση «το ίδιο \(N\) να δουλεύει για όλα τα \(x\)» κάνει την ομοιόμορφη σύγκλιση αυστηρότερη από την κατά σημείο σύγκλιση.<!--more--></div>
```
Evidence: Σχήμα 17_0.jpg.

OLD:
```
<p data-end="624" data-start="507"><strong data-end="556" data-start="507">Παράδειγμα (κατά σημείο αλλά όχι ομοιόμορφη).</strong> Στο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">[</mo><mn>0</mn><mo separator="true">,</mo><mn>1</mn><mo stretchy="false">]</mo></mrow><annotation encoding="application/x-tex">[0,1]</annotation></semantics></math></span></span>, ορίστε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>f</mi><mi>n</mi></msub><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>=</mo><msup><mi>x</mi><mi>n</mi></msup></mrow><annotation encoding="application/x-tex">f_n(x)=x^n</annotation></semantics></math></span></span>. Τότε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>f</mi><mi>n</mi></msub><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>→</mo><mi>f</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo></mrow><annotation encoding="application/x-tex">f_n(x)\to f(x)</annotation></semantics></math></span></span>, όπου</p><p>

<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>f</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>=</mo><mrow><mo fence="true">{</mo><mtable columnalign="left left" columnspacing="1em" rowspacing="0.36em"><mtr><mtd><mstyle displaystyle="false" scriptlevel="0"><mrow><mn>0</mn><mo separator="true">,</mo></mrow></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mrow><mn>0</mn><mo>≤</mo><mi>x</mi><mo>&lt;</mo><mn>1</mn><mo separator="true">,</mo></mrow></mstyle></mtd></mtr><mtr><mtd><mstyle displaystyle="false" scriptlevel="0"><mrow><mn>1</mn><mo separator="true">,</mo></mrow></mstyle></mtd><mtd><mstyle displaystyle="false" scriptlevel="0"><mrow><mi>x</mi><mo>=</mo><mn>1</mn><mo separator="true">,</mo></mrow></mstyle></mtd></mtr></mtable></mrow></mrow><annotation encoding="application/x-tex">f(x)=\begin{cases}
0, &amp; 0\le x&lt;1,\\
1, &amp; x=1,
\end{cases}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="minner"><span class="mord"><span class="mtable"><span class="col-align-l"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span></span></span></span></span></span></span></span></span></span>αλλά η σύγκλιση δεν είναι ομοιόμορφη, διότι κοντά στο x=1&nbsp;η απόκλιση δεν ελέγχεται με ενιαίο N.</p>
```
NEW:
```
<p style="text-align: justify;"><strong>Παράδειγμα (κατά σημείο αλλά όχι ομοιόμορφη).</strong> Στο \([0,1]\) ορίζουμε \(f_n(x)=x^n\). Τότε \(f_n(x)\to f(x)\), όπου \[f(x)=\begin{cases}0,&amp;0\le x\lt1,\\ 1,&amp;x=1.\end{cases}\] Η σύγκλιση δεν είναι ομοιόμορφη: για κάθε \(n\) υπάρχει \(x\lt1\) με \(x^n=\frac12\), δηλαδή \(x=2^{-1/n}\), και εκεί \(|f_n(x)-f(x)|=\frac12\).</p>
```
Evidence: sympy: (2^(−1/n))ⁿ = 1/2.

OLD:
```
<h2 data-end="833" data-start="794">Ισοδύναμος χαρακτήρας με το υπέρτατο</h2><p data-end="940" data-start="834">Αν <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mrow><mi>lim</mi><mo>⁡</mo></mrow><mrow><mi>n</mi><mo>→</mo><mi mathvariant="normal">∞</mi></mrow></msub><msub><mi>f</mi><mi>n</mi></msub><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>=</mo><mi>f</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo></mrow><annotation encoding="application/x-tex">\lim_{n\to\infty}f_n(x)=f(x)</annotation></semantics></math></span></span>&nbsp;για όλα τα <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>x</mi><mo>∈</mo><mi>X</mi></mrow><annotation encoding="application/x-tex">x\in X</annotation></semantics></math></span></span>, τότε η σύγκλιση είναι ομοιόμορφη αν και μόνο αν</p><p>


<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><munder><mrow><mi>lim</mi><mo>⁡</mo></mrow><mrow><mi>n</mi><mo>→</mo><mi mathvariant="normal">∞</mi></mrow></munder><mtext>&nbsp;</mtext><munder><mrow><mi>sup</mi><mo>⁡</mo></mrow><mrow><mi>x</mi><mo>∈</mo><mi>X</mi></mrow></munder><mi mathvariant="normal">∣</mi><msub><mi>f</mi><mi>n</mi></msub><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>−</mo><mi>f</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mi mathvariant="normal">∣</mi><mo>=</mo><mn>0.</mn></mrow></semantics></math></span></span></span></p><p data-end="1102" data-start="996">Ισοδύναμα, με την ομοιόμορφη νόρμα <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">∥</mi><mi>g</mi><msub><mi mathvariant="normal">∥</mi><mi mathvariant="normal">∞</mi></msub><mo>=</mo><msub><mrow><mi>sup</mi><mo>⁡</mo></mrow><mrow><mi>x</mi><mo>∈</mo><mi>X</mi></mrow></msub><mi mathvariant="normal">∣</mi><mi>g</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mi mathvariant="normal">∣</mi></mrow><annotation encoding="application/x-tex">\|g\|_\infty=\sup_{x\in X}|g(x)|</annotation></semantics></math></span></span>, έχουμε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">∥</mi><msub><mi>f</mi><mi>n</mi></msub><mo>−</mo><mi>f</mi><msub><mi mathvariant="normal">∥</mi><mi mathvariant="normal">∞</mi></msub><mo>→</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\|f_n-f\|_\infty\to 0</annotation></semantics></math></span></span>.</p>
```
NEW:
```
<h2 data-end="833" data-start="794">Ισοδύναμο κριτήριο με το supremum</h2><div style="text-align: justify;">Αν \(\lim_{n\to\infty}f_n(x)=f(x)\) για κάθε \(x\in X\), τότε η σύγκλιση είναι ομοιόμορφη αν και μόνο αν \[\lim_{n\to\infty}\,\sup_{x\in X}|f_n(x)-f(x)|=0.\] Με την ομοιόμορφη νόρμα \(\|g\|_\infty=\sup_{x\in X}|g(x)|\) αυτό γράφεται \(\|f_n-f\|_\infty\to0\). Στο παράδειγμα \(f_n(x)=x^n\) το supremum είναι \(1\) για κάθε \(n\).</div>
```
Evidence: sup του xⁿ στο [0,1) είναι 1 (αριθμητικά, n ως 200).

OLD:
```
<strong data-end="1140" data-start="1127">Συνέχεια:</strong> Αν κάθε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>f</mi><mi>n</mi></msub></mrow><annotation encoding="application/x-tex">f_n</annotation></semantics></math></span></span>&nbsp;είναι συνεχής και <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>f</mi><mi>n</mi></msub><mo>→</mo><mi>f</mi></mrow><annotation encoding="application/x-tex">f_n\to f</annotation></semantics></math></span></span>&nbsp;ομοιόμορφα, τότε το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>f</mi></mrow><annotation encoding="application/x-tex">f</annotation></semantics></math></span></span>&nbsp;είναι συνεχές.</p>
```
NEW:
```
<strong>Συνέχεια:</strong> Αν κάθε \(f_n\) είναι συνεχής και \(f_n\to f\) ομοιόμορφα, τότε η \(f\) είναι συνεχής.</p>
```
Evidence: Γνωστό θεώρημα, διόρθωση γένους.

OLD:
```
<p data-end="1371" data-start="1231"><strong data-end="1302" data-start="1231">Ολοκλήρωση (π.χ. Riemann, Lebesgue, Stieltjes) σε κλειστό διάστημα:</strong> Αν <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>f</mi><mi>n</mi></msub><mo>→</mo><mi>f</mi></mrow><annotation encoding="application/x-tex">f_n\to f</annotation></semantics></math></span></span>ομοιόμορφα και κάθε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>f</mi><mi>n</mi></msub></mrow><annotation encoding="application/x-tex">f_n</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span> είναι ολοκληρώσιμη, τότε</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>∫</mo><msub><mi>f</mi><mi>n</mi></msub><mtext>&nbsp;</mtext><mo>⟶</mo><mtext>&nbsp;</mtext><mo>∫</mo><mi>f</mi><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span>
```
NEW:
```
<p style="text-align: justify;"><strong>Ολοκλήρωση σε κλειστό διάστημα \([a,b]\):</strong> Αν \(f_n\to f\) ομοιόμορφα και κάθε \(f_n\) είναι ολοκληρώσιμη (κατά Ρίμαν ή κατά Λεμπέγκ), τότε και η \(f\) είναι ολοκληρώσιμη και \[\int_a^b f_n\,dx\;\longrightarrow\;\int_a^b f\,dx.\]</p>
```
Evidence: |∫f_n − ∫f| ≤ (b−a)·sup|f_n − f|· η αναφορά Stieltjes έφυγε, θέλει προϋπόθεση για τον ολοκληρωτή.

OLD:
```
<p data-end="1782" data-start="1422"><strong data-end="1464" data-start="1422">Παράγωγος (προσοχή στις προϋποθέσεις):</strong> Αν <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>f</mi><mi>n</mi></msub></mrow><annotation encoding="application/x-tex">f_n</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span> είναι παραγωγίσιμες στο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">[</mo><mi>a</mi><mo separator="true">,</mo><mi>b</mi><mo stretchy="false">]</mo></mrow><annotation encoding="application/x-tex">[a,b]</annotation></semantics></math></span></span>, υπάρχει σημείο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>x</mi><mn>0</mn></msub></mrow><annotation encoding="application/x-tex">x_0</annotation></semantics></math></span></span>&nbsp;με <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>f</mi><mi>n</mi></msub><mo stretchy="false">(</mo><msub><mi>x</mi><mn>0</mn></msub><mo stretchy="false">)</mo><mo>→</mo><mi>L</mi></mrow><annotation encoding="application/x-tex">f_n(x_0)\to L</annotation></semantics></math></span></span>, και οι παράγωγοι <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msubsup><mi>f</mi><mi>n</mi><mo lspace="0em" mathvariant="normal" rspace="0em">′</mo></msubsup></mrow><annotation encoding="application/x-tex">f_n'</annotation></semantics></math></span></span>&nbsp;συγκλίνουν ομοιόμορφα σε κάποια <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>g</mi></mrow><annotation encoding="application/x-tex">g</annotation></semantics></math></span></span>, τότε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>f</mi><mi>n</mi></msub><mo>→</mo><mi>f</mi></mrow><annotation encoding="application/x-tex">f_n\to f</annotation></semantics></math></span></span>&nbsp;ομοιόμορφα, το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>f</mi></mrow><annotation encoding="application/x-tex">f</annotation></semantics></math></span></span>&nbsp;είναι παραγωγίσιμη και <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mi>f</mi><mo lspace="0em" mathvariant="normal" rspace="0em">′</mo></msup><mo>=</mo><mi>g</mi></mrow><annotation encoding="application/x-tex">f'=g</annotation></semantics></math></span></span>. (Χωρίς ομοιόμορφη σύγκλιση των <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msubsup><mi>f</mi><mi>n</mi><mo lspace="0em" mathvariant="normal" rspace="0em">′</mo></msubsup></mrow><annotation encoding="application/x-tex">f_n'</annotation></semantics></math></span></span>&nbsp;η παραγωγισιμότητα του ορίου μπορεί να αποτύχει.)</p>
```
NEW:
```
<p style="text-align: justify;"><strong>Παράγωγος (προσοχή στις προϋποθέσεις):</strong> Αν οι \(f_n\) είναι παραγωγίσιμες στο \([a,b]\), υπάρχει σημείο \(x_0\) στο οποίο η \(f_n(x_0)\) συγκλίνει, και οι παράγωγοι \(f_n^{\prime}\) συγκλίνουν ομοιόμορφα σε κάποια \(g\), τότε οι \(f_n\) συγκλίνουν ομοιόμορφα σε μια παραγωγίσιμη \(f\) και \(f^{\prime}=g\). Χωρίς ομοιόμορφη σύγκλιση των \(f_n^{\prime}\) αυτό μπορεί να αποτύχει: η \(f_n(x)=\dfrac{\sin(nx)}{n}\) τείνει ομοιόμορφα στο \(0\), ενώ \(f_n^{\prime}(0)=1\) για κάθε \(n\).</p>
```
Evidence: sympy: παράγωγος του sin(nx)/n στο 0 είναι 1, sup ≤ 1/n.

## 18 — Δύο αριθμητικές πρόοδοι από το 2023 ως το 3023 με 26 κοινούς όρους: Πόσο διαφέρουν οι διαφορές;

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ο λόγος των διαφορών είναι \(5:2\), άρα τις γράφουμε \(5t\) και \(2t\). Κοινός όρος υπάρχει όταν \(5t\cdot i=2t\cdot j\), δηλαδή όταν ο \(i\) είναι άρτιος. Οι κοινοί όροι απέχουν λοιπόν κατά \(10t\).</p>
<p style="text-align: justify;">Οι \(26\) κοινοί όροι, από το \(2023\) ως το \(3023\), αφήνουν \(25\) ίσα κενά: \(25\cdot10t=1000\), άρα \(t=4\).</p>
<p style="text-align: justify;">Οι διαφορές είναι \(20\) και \(8\), και η απόλυτη διαφορά τους είναι \(12\).</p>
</details>
</article>
```
Evidence: python: από όλα τα ζεύγη 5t, 2t μόνο 20 και 8 δίνουν 26 κοινούς όρους· 20−8=12.

## 19 — Ποιο είναι το 2005ο ψηφίο της ακολουθίας 123456789101112…;

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι μονοψήφιοι δίνουν \(9\) ψηφία και οι διψήφιοι \(90\cdot2=180\), μαζί \(189\). Μένουν \(2005-189=1816\) ψηφία από τριψήφιους.</p>
<p style="text-align: justify;">Είναι \(1816=3\cdot605+1\). Οι \(605\) πρώτοι τριψήφιοι είναι οι \(100\) ως \(704\), οπότε το ζητούμενο είναι το πρώτο ψηφίο του \(705\), δηλαδή το \(7\).</p>
</details>
</article>
```
Evidence: python: το 2005ο ψηφίο της συμβολοσειράς είναι 7.

## 20 — Ποιοι δύο αριθμοί ακολουθούν: 12, 34, 10, 11, 12, 5, 6, 7, 13, 14, …;

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Μια ερμηνεία που ταιριάζει σε όλα τα δεδομένα είναι να διαβάσουμε τα \(12\) και \(34\) ως \(1,2,3,4\). Τότε εναλλάσσονται ομάδες διαδοχικών αριθμών από δύο σειρές: \[\begin{aligned}&amp;1,2,3,4\ |\ 5,6,7\ |\ 8,9\\ &amp;10,11,12\ |\ 13,14\end{aligned}\]</p>
<p style="text-align: justify;">Η πρώτη σειρά έχει ομάδες με \(4, 3, 2\) αριθμούς και η δεύτερη με \(3, 2\). Μετά την ομάδα \(13, 14\) έρχεται η ομάδα \(8, 9\), άρα οι δύο επόμενοι είναι \(8\) και \(9\). Σε τέτοιους γρίφους μπορεί να υπάρχουν και άλλοι κανόνες.</p>
</details>
</article>
```
Evidence: Δική μας ερμηνεία, ελεγμένη με script (1234|10 11 12|567|13 14|89)· επίσημη λύση δεν βρέθηκε, βλ. NOTES.

## 21 — Ποιος αριθμός ακολουθεί στην ακολουθία 3, 5, 8, 16, 29, 53, 98, 180, 331, …;

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Από τον τέταρτο όρο και μετά, κάθε όρος είναι το άθροισμα των τριών προηγούμενων: \(3+5+8=16\), \(5+8+16=29\), \(8+16+29=53\) και ούτω καθεξής.</p>
<p style="text-align: justify;">Ο επόμενος όρος είναι \(98+180+331=609\).</p>
</details>
</article>
```
Evidence: python: η αναδρομή δίνει 16, 29, 53, 98, 180, 331, 609.

## 23 — Ποιος αριθμός συνεχίζει την ακολουθία 3, 3, 5, 4, 4, 6; Επιλογές 5, 6, 7, 8

OLD:
```
</article>
```
NEW:
```
<div style="text-align: center;">Ποιος είναι ο επόμενος αριθμός; \[3,\ 3,\ 5,\ 4,\ 4,\ 6,\ ?\]</div>
<div style="text-align: center;">Α: \(5\) &nbsp; Β: \(6\) &nbsp; Γ: \(7\) &nbsp; Δ: \(8\)</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Χωρίζουμε τους όρους σε τριάδες: \((3,3,5)\), \((4,4,6)\). Κάθε τριάδα έχει έναν αριθμό δύο φορές και μετά τον κατά \(2\) μεγαλύτερο, και κάθε νέα τριάδα είναι κατά \(1\) μεγαλύτερη.</p>
<p style="text-align: justify;">Η επόμενη τριάδα είναι \((5,5,7)\), άρα ο επόμενος αριθμός είναι ο \(5\) (απάντηση Α).</p>
</details>
</article>
```
Evidence: python: οι διαφορές 0, +2, −1, 0, +2 επαναλαμβάνονται, επόμενη −1 → 5.

## 24 — Ποιος είναι ο 100ός όρος της ακολουθίας 12, 6, 3, 10, 5, 16, …;

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Αν ένας όρος είναι άρτιος, τον διαιρούμε με το \(2\). Αν είναι περιττός, τον τριπλασιάζουμε και προσθέτουμε \(1\) (είναι ο κανόνας της εικασίας του Κόλατζ). Οι όροι συνεχίζονται: \[\begin{aligned}&amp;12,\ 6,\ 3,\ 10,\ 5,\ 16,\ 8,\\ &amp;4,\ 2,\ 1,\ 4,\ 2,\ 1,\ \ldots\end{aligned}\]</p>
<p style="text-align: justify;">Από τον 8ο όρο και μετά επαναλαμβάνεται η τριάδα \(4, 2, 1\). Απομένουν \(100-7=93=3\cdot31\) όροι, άρα ο 100ός είναι ο τελευταίος της τριάδας, ο \(1\).</p>
</details>
</article>
```
Evidence: python: 100ός όρος 1.

## 26 — Ποιος είναι ο 2024ος όρος της ακολουθίας −1, 0, 3, 8, 15, …;

OLD:
```
</article>
```
NEW:
```
<div style="text-align: center;">\(-1,\ 0,\ 3,\ 8,\ 15,\ \ldots\)</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Κάθε όρος είναι ένα τέλειο τετράγωνο μείον \(1\): \[\begin{aligned}0^2-1&amp;=-1, &amp; 1^2-1&amp;=0,\\ 2^2-1&amp;=3, &amp; 3^2-1&amp;=8,\\ 4^2-1&amp;=15.\end{aligned}\] Άρα \(a_n=(n-1)^2-1=n(n-2)\).</p>
<p style="text-align: justify;">Για \(n=2024\) είναι \(a_{2024}=2024\cdot2022=4\,092\,528\).</p>
</details>
</article>
```
Evidence: python: 2023²−1 = 4092528.

## 27 — Ποιος είναι ο 3997ος όρος της περιοδικής ακολουθίας 5, 0, 0, 0, −5, −5, 5, 0, …;

OLD:
```
ος όρος της ακολουθίας?
```
NEW:
```
ος όρος της ακολουθίας;
```
Evidence: Ελληνικό ερωτηματικό.

OLD:
```
$5, 0, 0, 0, -5, -5, 5, 0, 0, 0, -5, -5, 5, 0, 0, 0, -5, -5$, …
```
NEW:
```
\[\begin{aligned}&amp;5, 0, 0, 0, -5, -5,\ 5, 0, 0, 0, -5, -5,\\ &amp;5, 0, 0, 0, -5, -5,\ \ldots\end{aligned}\]
```
Evidence: Ίδιοι όροι, δύο γραμμές για οθόνη 390 px.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι έξι όροι \(5, 0, 0, 0, -5, -5\) επαναλαμβάνονται. Επειδή \(3997=6\cdot666+1\), ο \(3997\)ος όρος είναι ο πρώτος της εξάδας, δηλαδή το \(5\).</p>
</details>
</article>
```
Evidence: python: 3997 mod 6 = 1.

## 28 — Ακολουθία 1, 2, 2, 3, 2, 4, 2, …: Ποιος αριθμός έρχεται στην όγδοη θέση;

OLD:
```
</article>
```
NEW:
```
<div style="text-align: center;">\(1,\ 2,\ 2,\ 3,\ 2,\ 4,\ 2,\ ?\)</div>
<p><i>Υπόδειξη: μετρήστε τους διαιρέτες των αριθμών 1, 2, 3, 4, …</i></p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ο \(n\)-οστός όρος είναι το πλήθος των θετικών διαιρετών του \(n\): ο \(1\) έχει έναν, ο \(2\) και ο \(3\) από δύο, ο \(4\) τρεις, ο \(5\) δύο, ο \(6\) τέσσερις, ο \(7\) δύο.</p>
<p style="text-align: justify;">Ο \(8\) έχει τους διαιρέτες \(1, 2, 4, 8\), άρα ο επόμενος αριθμός είναι ο \(4\).</p>
</details>
</article>
```
Evidence: sympy divisor_count(1..8) = 1, 2, 2, 3, 2, 4, 2, 4.

## 29 — Ακολουθία 1, 1, 2, 3, 6, 7, 10, 11, …: Ποιος είναι ο επόμενος αριθμός;

OLD:
```
</article>
```
NEW:
```
<div style="text-align: center;">Ποιος είναι ο επόμενος αριθμός; \[1,\ 1,\ 2,\ 3,\ 6,\ 7,\ 10,\ 11,\ ?\]</div>
<p><i>Υπόδειξη: γράψτε από πάνω τους πρώτους αριθμούς.</i></p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Από κάθε πρώτο αριθμό αφαιρούμε τη σειρά του: \[\begin{aligned}2-1&amp;=1, &amp; 3-2&amp;=1,\\ 5-3&amp;=2, &amp; 7-4&amp;=3,\\ 11-5&amp;=6, &amp; 13-6&amp;=7,\\ 17-7&amp;=10, &amp; 19-8&amp;=11.\end{aligned}\]</p>
<p style="text-align: justify;">Ο ένατος πρώτος είναι ο \(23\), άρα ο επόμενος αριθμός είναι \(23-9=14\).</p>
</details>
</article>
```
Evidence: sympy prime(n)−n για n=1..9: 1, 1, 2, 3, 6, 7, 10, 11, 14.

## 30 — Ακολουθία 15, 15, 18, 26, 41, 65, …: Ποιος είναι ο επόμενος όρος;

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι διαφορές των διαδοχικών όρων είναι \(0, 3, 8, 15, 24\), δηλαδή \(1^2-1,\ 2^2-1,\ 3^2-1,\ 4^2-1,\ 5^2-1\).</p>
<p style="text-align: justify;">Η επόμενη διαφορά είναι \(6^2-1=35\), άρα ο επόμενος όρος είναι \(65+35=100\).</p>
</details>
</article>
```
Evidence: python: διαφορές 0, 3, 8, 15, 24· 65+35=100.

## 32 — Ποιος είναι ο όρος a₄ που λείπει από την ακολουθία 1, 5, 11, a₄, 29, 41;

OLD:
```
</article>
```
NEW:
```
<div style="text-align: center;">Ποιος όρος λείπει από την ακολουθία; \[\begin{aligned}a_1&amp;=1, &amp; a_2&amp;=5, &amp; a_3&amp;=11,\\ a_4&amp;=\ ?, &amp; a_5&amp;=29, &amp; a_6&amp;=41\end{aligned}\]</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι διαφορές αυξάνονται κατά \(2\): \(5-1=4\), \(11-5=6\), άρα οι επόμενες είναι \(8\), \(10\) και \(12\). Επομένως \(a_4=11+8=19\).</p>
<p style="text-align: justify;">Έλεγχος: \(19+10=29\) και \(29+12=41\). Ο γενικός όρος είναι \(a_n=n^2+n-1\).</p>
</details>
</article>
```
Evidence: python: n²+n−1 για n=1..6: 1, 5, 11, 19, 29, 41.

## 33 — Πού μπαίνουν οι αριθμοί 6, 10 και 12 στη σειρά 1, 2, 4, 5, 9, 3, 7, 8, 11;

OLD:
```
</article>
```
NEW:
```
<p><i>Υπόδειξη: γράψτε τους αριθμούς με λέξεις στα αγγλικά.</i></p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι αριθμοί είναι ταξινομημένοι με βάση το πλήθος των γραμμάτων της αγγλικής λέξης τους, και με το ίδιο πλήθος από τον μικρότερο στον μεγαλύτερο:</p>
<p style="text-align: justify;">3 γράμματα: one, two, six, ten<br />4 γράμματα: four, five, nine<br />5 γράμματα: three, seven, eight<br />6 γράμματα: eleven, twelve</p>
<p style="text-align: justify;">Η πλήρης σειρά είναι \[\begin{aligned}&amp;1,\ 2,\ \mathbf{6},\ \mathbf{10},\ 4,\ 5,\ 9,\\ &amp;3,\ 7,\ 8,\ 11,\ \mathbf{12}.\end{aligned}\]</p>
</details>
</article>
```
Evidence: python sorted(1..12, key=(len(λέξη), n)): 1, 2, 6, 10, 4, 5, 9, 3, 7, 8, 11, 12.

## 34 — Όριο λόγου αθροισμάτων για φθίνουσα ακολουθία θετικών όρων με αποκλίνουσα σειρά

OLD:
```
Έστω η ακολουθία \( a_1, a_2, \dots \) μη αύξουσα ακολουθία θετικών
```
NEW:
```
Έστω \( a_1, a_2, \dots \) μια φθίνουσα (όχι αναγκαστικά γνησίως) ακολουθία θετικών
```
Evidence: Γραμματικό· η σχέση a_j ≥ a_{j+1} μένει.

OLD:
```
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Θέτουμε \(P_n=a_1+a_3+\cdots+a_{2n-1}\) και \(A_n=a_2+a_4+\cdots+a_{2n}\). Ο αριθμητής περιέχει όλους τους όρους από τον \(a_2\) ως τον \(a_{2n}\), άρα είναι \(P_n+A_n-a_1\).</p>
<p style="text-align: justify;">Επειδή η ακολουθία είναι φθίνουσα, \(a_{2j}\le a_{2j-1}\) και \(a_{2j+1}\le a_{2j}\). Προσθέτοντας βρίσκουμε \[P_n-a_1\le A_n\le P_n.\]</p>
<p style="text-align: justify;">Η σειρά αποκλίνει και \(P_n\ge\frac12(P_n+A_n)\), άρα \(P_n\to\infty\). Διαιρούμε με \(P_n\) και από το κριτήριο παρεμβολής \(\dfrac{A_n}{P_n}\to1\).</p>
<p style="text-align: justify;">Το ζητούμενο όριο είναι \[\lim_{n\to\infty}\Bigl(1+\frac{A_n}{P_n}-\frac{a_1}{P_n}\Bigr)=2.\] Αν στον αριθμητή κρατούσαμε μόνο τους όρους με άρτιο δείκτη, το όριο θα ήταν \(1\).</p>
</details>
</article>
```
Evidence: python: σταθερή a=1 δίνει (2n−1)/n → 2· a=1/√n, n=10⁶: 1,9989· απόδειξη ελεγμένη.

## 37 — Ο 47ος όρος της ακολουθίας Fibonacci χωρίς να βρούμε τους 46 προηγούμενους

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mo separator="true">,</mo><mtext>  </mtext><mn>1</mn><mo separator="true">,</mo><mtext>  </mtext><mn>2</mn><mo separator="true">,</mo><mtext>  </mtext><mn>3</mn><mo separator="true">,</mo><mtext>  </mtext><mn>5</mn><mo separator="true">,</mo><mtext>  </mtext><mn>8</mn><mo separator="true">,</mo><mtext>  </mtext><mn>13</mn><mo separator="true">,</mo><mtext>  </mtext><mn>21</mn><mo separator="true">,</mo><mtext>  </mtext><mn>34</mn><mo separator="true">,</mo><mtext>  </mtext><mn>55</mn><mo separator="true">,</mo><mtext>  </mtext><mo>…</mo></mrow><annotation encoding="application/x-tex">1, \; 1, \; 2, \; 3, \; 5, \; 8, \; 13, \; 21, \; 34, \; 55, \; \dots</annotation></semantics></math></span></span></span><p data-end="610" data-start="525" style="text-align: justify;">Συνδέεται στενά με τη «χρυσή τομή» (<strong data-end="566" data-start="561">Φ</strong>, phi), γνωστή και ως <em data-end="607" data-start="588">divine proportion</em>.<span></span></p>
```
NEW:
```
<div style="text-align: center;">\(1, 1, 2, 3, 5, 8, 13, 21, 34, 55, \ldots\)</div><div style="text-align: justify;">Συνδέεται στενά με τη <strong>χρυσή τομή</strong> \(\varphi\).</div>
```
Evidence: Ίδιοι όροι, κατάλοιπα katex.

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>F</mi><mi>n</mi></msub><mo>=</mo><mfrac><mrow><msup><mi>φ</mi><mi>n</mi></msup><mo>−</mo><mo stretchy="false">(</mo><mn>1</mn><mo>−</mo><mi>φ</mi><msup><mo stretchy="false">)</mo><mi>n</mi></msup></mrow><msqrt><mn>5</mn></msqrt></mfrac></mrow><annotation encoding="application/x-tex">F_n = \frac{\varphi^n - (1-\varphi)^n}{\sqrt{5}}&nbsp;</annotation></semantics></math></span></span></span><p data-end="827" data-start="821">όπου</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>φ</mi><mo>=</mo><mfrac><mrow><mn>1</mn><mo>+</mo><msqrt><mn>5</mn></msqrt></mrow><mn>2</mn></mfrac><mo>≈</mo><mn>1.618...</mn></mrow><annotation encoding="application/x-tex">\varphi = \frac{1 + \sqrt{5}}{2} \approx 1.618...</annotation></semantics></math></span></span></span><p data-end="965" data-start="887">🔹 Για παράδειγμα, αν θέλετε το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>F</mi><mn>47</mn></msub></mrow><annotation encoding="application/x-tex">F_{47}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>, αρκεί να βάλετε&nbsp;<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>47</mn></mrow><annotation encoding="application/x-tex">n=47</annotation></semantics></math></span></span>&nbsp;στον τύπο.</p>
```
NEW:
```
<div style="text-align: justify;">\[F_n=\frac{\varphi^n-(1-\varphi)^n}{\sqrt5},\] όπου \[\varphi=\frac{1+\sqrt5}{2}\approx1{,}618.\]</div><div style="text-align: justify;">Για \(n=47\) ο όρος \(\dfrac{(1-\varphi)^{47}}{\sqrt5}\) είναι σχεδόν μηδέν. Αρκεί λοιπόν να υπολογίσουμε το \(\dfrac{\varphi^{47}}{\sqrt5}\), με αρκετά δεκαδικά ψηφία του \(\varphi\), και να στρογγυλοποιήσουμε στον πλησιέστερο ακέραιο: \[F_{47}=2\,971\,215\,073.\]</div>
```
Evidence: sympy: fibonacci(47)=2971215073, φ⁴⁷/√5 = 2971215072,9999999999.

## DUP 8 — 277870234875598291 που σβήνεται, 1699115588533956866 που μένει, ίδιο θέμα· το #8 λέει γενικότητες χωρίς να αναφέρει τους αριθμούς Fibonacci, το ζωντανό το εξηγεί με τη γεννήτρια συνάρτηση
## DUP 11 — 3132731100436779071 που σβήνεται, 8599776868363223692 που μένει, ίδιο θέμα· το #11 λέει λάθος ότι η εγγύτητα 1,609 και φ «δεν είναι τυχαία», το άλλο (παρτίδα ako3) έχει σωστά σφάλματα και γενική μέθοδο
## DUP 22 — 661468794850344480 που σβήνεται, 4018104003216346139 που μένει, ίδια ακολουθία· το ζωντανό έχει υπόδειξη, έλεγχο και απάντηση 356 (ελέγχθηκε)
## DUP 24 — 3180359385649441463 που σβήνεται, 8646986579705547 που μένει, ίδια άσκηση χωρίς λύση στο 3180359385649441463 (παρτίδα ako1)· μένει το #24 με λύση
## DUP 25 — 5519927460151724248 που σβήνεται, 184410074578824524 που μένει, ίδια άσκηση και επιλογές· το ζωντανό έχει υπόδειξη και έλεγχο με 157 (ελέγχθηκε)
## DUP 28 — 2344734351359991519 που σβήνεται, 263333115088827875 που μένει, ίδιο θέμα, μόνο εικόνα στο 2344734351359991519 (παρτίδα ako1)· μένει το #28 με κείμενο και λύση
## DUP 35 — 3468980382506097824 που σβήνεται, 7272497451159388050 που μένει, ίδια ακολουθία· το ζωντανό έχει κείμενο και ερώτηση a₂₀₂₆, η λύση γενικού όρου στο ako2_live_A.md

## TITLE 0: Για ποια a₀ η ακολουθία aₙ₊₁ = 2ⁿ − 3aₙ είναι γνησίως αύξουσα;
## TITLE 1: Γνησίως αύξουσα, αύξουσα, γνησίως φθίνουσα και φθίνουσα ακολουθία: Ορισμοί και παραδείγματα
## TITLE 2: Ζεύγη (1, 3), (2, 3), (3, 5), (4, 4), …: Ποιοι αριθμοί λείπουν στα (8, ?) και (9, ?);
## TITLE 3: Ακολουθία 2, 30, 130, 350, ?, 1342: Ποιος όρος λείπει;
## TITLE 4: Ακολουθία 1, 3, 6, 10, 15, 21, …: Ποιος είναι ο επόμενος όρος;
## TITLE 5: Ακολουθία 10, 8, 11, 9, 12, 10, 13, …: Πόσο κάνει a₃₀ + a₅₅;
## TITLE 6: Χρυσή σπείρα και ακολουθία Fibonacci: Εμφανίζονται πράγματι στη φύση και στην τέχνη;
## TITLE 7: Χρυσή τομή και αριθμοί Fibonacci στην καθημερινή ζωή: Ομιλία για αλήθειες και μύθους
## TITLE 8: Τα κλάσματα 1/89, 1/9899, 1/998999: Το μοτίβο στους παρονομαστές με 9 και 8
## TITLE 9: Μεγάπτερες φάλαινες σχηματίζουν σπείρα Fibonacci με φυσαλίδες στην Ανταρκτική (βίντεο)
## TITLE 10: Διαίρεση με το 3 ή πολλαπλασιασμός με το 4: Ο 100ός όρος της ακολουθίας 20, 81, 27, …
## TITLE 11: Μίλια σε χιλιόμετρα με διαδοχικούς αριθμούς Fibonacci: 3 → 5, 5 → 8, 8 → 13
## TITLE 12: Αναδρομική ακολουθία aₙ₊₂ = (aₙ₊₁ + 1)/aₙ με a₁ = 1776, a₂ = 1999: Ποιος είναι ο a₂₀₀₂;
## TITLE 13: Απόδειξη με επαγωγή του τύπου για τον n-οστό όρο της ακολουθίας Fibonacci
## TITLE 14: Ακολουθία √4, √(4+12), √(4+12+20), …: Ποιος είναι ο νιοστός όρος;
## TITLE 15: Πώς βγαίνει ο τύπος του Binet για τους αριθμούς Fibonacci με γεννήτρια συνάρτηση
## TITLE 16: Οι αγελάδες του Ναραγιάνα: Η ακολουθία 1, 1, 1, 2, 3, 4, 6, 9, 13, 19, …
## TITLE 17: Ομοιόμορφη σύγκλιση ακολουθίας συναρτήσεων: Ορισμός, κριτήριο, παράδειγμα xⁿ και ιδιότητες
## TITLE 18: Δύο αριθμητικές πρόοδοι από το 2023 ως το 3023 με 26 κοινούς όρους: Πόσο διαφέρουν οι διαφορές;
## TITLE 19: Ποιο είναι το 2005ο ψηφίο της ακολουθίας 123456789101112…;
## TITLE 20: Ποιοι δύο αριθμοί ακολουθούν: 12, 34, 10, 11, 12, 5, 6, 7, 13, 14, …;
## TITLE 21: Ποιος αριθμός ακολουθεί στην ακολουθία 3, 5, 8, 16, 29, 53, 98, 180, 331, …;
## TITLE 22: Ποιος αριθμός ακολουθεί στην ακολουθία 4, 4, 8, 12, 20, 32, 52, 84, 136, 220;
## TITLE 23: Ποιος αριθμός συνεχίζει την ακολουθία 3, 3, 5, 4, 4, 6; Επιλογές 5, 6, 7, 8
## TITLE 24: Ποιος είναι ο 100ός όρος της ακολουθίας 12, 6, 3, 10, 5, 16, …;
## TITLE 25: Ποιος είναι ο 12.345ος όρος της ακολουθίας 1, 2, 2, 3, 3, 3, 4, 4, 4, 4, …;
## TITLE 26: Ποιος είναι ο 2024ος όρος της ακολουθίας −1, 0, 3, 8, 15, …;
## TITLE 27: Ποιος είναι ο 3997ος όρος της περιοδικής ακολουθίας 5, 0, 0, 0, −5, −5, 5, 0, …;
## TITLE 28: Ακολουθία 1, 2, 2, 3, 2, 4, 2, …: Ποιος αριθμός έρχεται στην όγδοη θέση;
## TITLE 29: Ακολουθία 1, 1, 2, 3, 6, 7, 10, 11, …: Ποιος είναι ο επόμενος αριθμός;
## TITLE 30: Ακολουθία 15, 15, 18, 26, 41, 65, …: Ποιος είναι ο επόμενος όρος;
## TITLE 31: Ποιος κανόνας παράγει την ακολουθία 18, 20, 24, 30, 32, 38, 42, … και πώς συνεχίζεται;
## TITLE 32: Ποιος είναι ο όρος a₄ που λείπει από την ακολουθία 1, 5, 11, a₄, 29, 41;
## TITLE 33: Πού μπαίνουν οι αριθμοί 6, 10 και 12 στη σειρά 1, 2, 4, 5, 9, 3, 7, 8, 11;
## TITLE 34: Όριο λόγου αθροισμάτων για φθίνουσα ακολουθία θετικών όρων με αποκλίνουσα σειρά
## TITLE 35: Ρίζες αθροισμάτων περιττών αριθμών √1, √(1+3), √(1+3+5), …: Ο νιοστός όρος
## TITLE 36: Πώς προκύπτει η ακολουθία Fibonacci από τις διαγωνίους του τριγώνου του Pascal;
## TITLE 37: Ο 47ος όρος της ακολουθίας Fibonacci χωρίς να βρούμε τους 46 προηγούμενους

## DESC
- 0: Να βρεθούν οι πραγματικοί a₀ για τους οποίους η ακολουθία aₙ₊₁ = 2ⁿ − 3aₙ είναι γνησίως αύξουσα, με πλήρη λύση από τον γενικό όρο.
- 1: Οι ορισμοί της γνησίως αύξουσας, αύξουσας, γνησίως φθίνουσας και φθίνουσας ακολουθίας, με αριθμητικά παραδείγματα και συγκριτικό πίνακα.
- 2: Γρίφος με εννέα διατεταγμένα ζεύγη: ο δεύτερος αριθμός εξαρτάται από τον πρώτο με έναν κανόνα που δεν είναι αριθμητική πράξη.
- 3: Βρείτε τον πέμπτο όρο της ακολουθίας 2, 30, 130, 350, ?, 1342 και τον κανόνα με τον οποίο σχηματίζονται οι όροι της.
- 4: Παρατηρήστε τις διαφορές των διαδοχικών όρων στην ακολουθία 1, 3, 6, 10, 15, 21 και βρείτε τον έβδομο όρο.
- 5: Άσκηση πολλαπλής επιλογής: βρείτε τον κανόνα της ακολουθίας 10, 8, 11, 9, 12, 10, 13 και υπολογίστε το άθροισμα του 30ού και του 55ου όρου.
- 6: Πώς σχεδιάζεται η σπείρα Fibonacci με τετράγωνα και τι ισχύει για τον ναυτίλο, τα ηλιοτρόπια, τους γαλαξίες και τον Παρθενώνα.
- 7: Ομιλία του Βασίλη Συμεωνίδη στο Café Scientifique για το τι ισχύει και τι όχι για τη χρυσή τομή στη φύση, στην τέχνη και στην αρχιτεκτονική.
- 8: Τα κλάσματα 1/89, 1/9899, 1/998999 και 1/99989999 και το μοτίβο με τα ψηφία 9 και 8 στους παρονομαστές τους.
- 9: Δύο μεγάπτερες φάλαινες κυνηγούν με δίχτυ από φυσαλίδες που μοιάζει με σπείρα Fibonacci, σε πλάνα από drone του Piet van den Bemd.
- 10: Μια ακολουθία με δύο κανόνες για τα πολλαπλάσια και τα μη πολλαπλάσια του τρία: βρείτε τον 100ό όρο της, με αρχή τον αριθμό 20.
- 11: Διαδοχικοί αριθμοί Fibonacci μετατρέπουν πρόχειρα μίλια σε χιλιόμετρα, επειδή ο λόγος τους είναι κοντά στο 1,609.
- 12: Πρόβλημα από το περιοδικό Quantum: κάθε όρος ισούται με τον προηγούμενο συν 1, διά τον προπροηγούμενο. Βρείτε τον όρο με δείκτη 2002.
- 13: Να αποδειχθεί ο τύπος που δίνει τον n-οστό αριθμό Fibonacci με τη ρίζα του 5, με σύντομη απόδειξη από την εξίσωση x² = x + 1.
- 14: Κάτω από τις ρίζες προστίθενται οι αριθμοί 4, 12, 20, 28, 36 και ούτω καθεξής: βρείτε έναν απλό τύπο για τον νιοστό όρο.
- 15: Από την αναδρομή των αριθμών Fibonacci στον κλειστό τύπο, με γεννήτρια συνάρτηση, μερικά κλάσματα και άλλα δύο παραδείγματα σειρών.
- 16: Το κοπάδι του Ινδού μαθηματικού Ναραγιάνα Παντίτα, η αναδρομή Nₙ = Nₙ₋₁ + Nₙ₋₃, οι πρώτοι όροι και οι ιδιότητες της ακολουθίας.
- 17: Τι σημαίνει ομοιόμορφη σύγκλιση ακολουθίας συναρτήσεων, σε τι διαφέρει από την κατά σημείο και τι ισχύει για συνέχεια, ολοκλήρωμα και παράγωγο.
- 18: Οι πρόοδοι του Μπόλεκ και του Λόλεκ έχουν λόγο διαφορών 5 προς 2 και 26 κοινούς όρους από το 2023 ως το 3023. Βρείτε τις διαφορές τους.
- 19: Γράφουμε στη σειρά τους φυσικούς αριθμούς 1, 2, 3 και ούτω καθεξής: ποιο ψηφίο βρίσκεται στη θέση 2005 και πώς το βρίσκουμε με μέτρημα.
- 20: Γρίφος ακολουθίας με δέκα γνωστούς αριθμούς και δύο άγνωστους, μαζί με μία ερμηνεία που ταιριάζει σε όλους τους όρους.
- 21: Βρείτε τον κανόνα που συνδέει κάθε όρο της ακολουθίας 3, 5, 8, 16, 29, 53 με τους προηγούμενους και υπολογίστε τον δέκατο όρο.
- 22: Βρείτε τον κανόνα της ακολουθίας 4, 4, 8, 12, 20, 32, 52, 84, 136, 220 και υπολογίστε τον ενδέκατο όρο της.
- 23: Γρίφος πολλαπλής επιλογής: παρατηρήστε πώς ομαδοποιούνται οι όροι 3, 3, 5, 4, 4, 6 και βρείτε τον έβδομο αριθμό.
- 24: Η ακολουθία 12, 6, 3, 10, 5, 16 ακολουθεί διαφορετικό κανόνα για άρτιους και περιττούς: βρείτε τον κανόνα και τον 100ό όρο.
- 25: Κάθε φυσικός αριθμός γράφεται τόσες φορές όσες η τιμή του: βρείτε ποιος βρίσκεται στη θέση 12.345, με τέσσερις επιλογές.
- 26: Βρείτε τον γενικό όρο της ακολουθίας −1, 0, 3, 8, 15 με τη βοήθεια των τέλειων τετραγώνων και υπολογίστε τον 2024ο όρο.
- 27: Οι όροι 5, 0, 0, 0, −5, −5 επαναλαμβάνονται συνεχώς: με μια διαίρεση βρίσκουμε ποιος είναι στη θέση 3997.
- 28: Γρίφος ακολουθίας με τους αριθμούς 1, 2, 2, 3, 2, 4, 2: ο κανόνας κρύβεται στη διαιρετότητα των φυσικών αριθμών.
- 29: Γρίφος ακολουθίας με τους αριθμούς 1, 1, 2, 3, 6, 7, 10, 11: βρείτε πώς συνδέονται με τους πρώτους αριθμούς και ποιος ακολουθεί.
- 30: Παρατηρήστε τις διαφορές των διαδοχικών όρων στην ακολουθία 15, 15, 18, 26, 41, 65 και βρείτε τον έβδομο όρο.
- 31: Γρίφος με τους αριθμούς 18, 20, 24, 30, 32, 38, 42: βρείτε τον απλό κανόνα και τους τρεις επόμενους όρους, με υπόδειξη και λύση.
- 32: Από έξι όρους λείπει ο τέταρτος: βρείτε τον από τις διαφορές των διαδοχικών όρων και γράψτε τον γενικό τύπο της ακολουθίας.
- 33: Οι αριθμοί από το 1 ως το 12 είναι ταξινομημένοι με έναν ασυνήθιστο κανόνα: βάλτε τους 6, 10 και 12 στη σωστή θέση.
- 34: Υπολογισμός ορίου για φθίνουσα ακολουθία θετικών αριθμών με άπειρο άθροισμα, με λύση από ανισότητες και κριτήριο παρεμβολής.
- 35: Η εικόνα δείχνει τις τετραγωνικές ρίζες των αθροισμάτων διαδοχικών περιττών αριθμών και ζητά τον νιοστό όρο.
- 36: Τα αθροίσματα στις πλάγιες διαγωνίους του τριγώνου του Pascal δίνουν τους αριθμούς Fibonacci, με εικόνα και απόδειξη.
- 37: Ένας μαθητής ρωτά αν χρειάζονται όλοι οι προηγούμενοι όροι για τον 47ο αριθμό Fibonacci, και ο τύπος του Binet δίνει την απάντηση.

## NOTES
- 20: δεν βρέθηκε επίσημη λύση (η σελίδα στο Quora απαντά 403). Η απάντηση 8, 9 είναι δική μας ερμηνεία και γράφεται ως ερμηνεία. Το αποτέλεσμα αναζήτησης ανέφερε για το Quora 15 και 11, χωρίς εξήγηση.
- 34: ο αριθμητής γράφει a₂ + a₃ + ⋯ + a₂ₙ. Ίσως το αρχικό ήταν a₂ + a₄ + ⋯ + a₂ₙ (όριο 1). Η εκφώνηση έμεινε όπως είναι (όριο 2) και η λύση αναφέρει και τα δύο.
- 1, 31, 36: ελέγχθηκαν όλοι οι όροι και οι ορισμοί, καμία αλλαγή στο κείμενο. 12: οι δύο εικόνες είναι κόκκινες διακοσμητικές γραμμές.
- 7: το περιεχόμενο της ομιλίας (βίντεο) δεν προβλήθηκε, μόνο η σελίδα της.
- 4018104003216346139 και 6511818442002783186 (εκτός παρτίδας) είναι διπλότυπα μεταξύ τους, και τα δύο με λύση.
