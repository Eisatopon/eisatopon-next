## 34 — Από τον ENIAC (1949) στα 314 τρισεκατομμύρια: Τα ρ
OLD:
```
μια ομάδα με επικεφαλής τον <strong>George W. Reitwiesner</strong>, με τη συμμετοχή του <strong>John von Neumann</strong>, χρησιμοποίησε
```
NEW:
```
μια ομάδα με επικεφαλής τον <strong>George W. Reitwiesner</strong>, ύστερα από το ενδιαφέρον που είχε εκφράσει ο <strong>John von Neumann</strong>, χρησιμοποίησε
```
Evidence: Περίληψη της εργασίας του Reitwiesner (rd.springer.com/chapter/10.1007/978-1-4757-4217-6_34): "in early June, 1949, Professor John von Neumann expressed an interest in the possibility that the ENIAC might sometime be employed to determine the value of π and e".

OLD:
```
χρησιμοποιούσε περίπου 18.000 λυχνίες κενού και προγραμματιζόταν με διακόπτες και καλώδια.
```
NEW:
```
χρησιμοποιούσε περίπου 18.000 λυχνίες κενού και αρχικά προγραμματιζόταν με διακόπτες και καλώδια.
```
Evidence: Wikipedia ENIAC (raw): "ENIAC required rewiring to reprogram until April 1948" – ο υπολογισμός του π έγινε τον Σεπτέμβριο 1949. https://en.wikipedia.org/wiki/ENIAC

OLD:
```
χρησιμοποιήθηκε ένας τύπος τύπου Machin:
```
NEW:
```
χρησιμοποιήθηκε ο τύπος του Machin:
```
Evidence: Λεκτικό («τύπος τύπου»)· 16arctan(1/5)−4arctan(1/239)−π = 0.0 (mpmath 60 ψηφία) και MacTutor: "In 1706 Machin found such a formula: π/4 = 4 tan⁻¹(1/5) − tan⁻¹(1/239)".

OLD:
```
Το αποτέλεσμα δεν ήταν μόνο ρεκόρ: επιβεβαίωσε επίσης ότι τα προηγούμενα ψηφία του \(\pi\) ήταν σωστά.
```
NEW:
```
Το αποτέλεσμα ήταν ρεκόρ: το προηγούμενο, με επιτραπέζια αριθμομηχανή, ήταν 1.120 δεκαδικά ψηφία.
```
Evidence: Ο ισχυρισμός επιβεβαίωσης δεν τεκμηριώνεται (και τα 707 ψηφία του Shanks ήταν λάθος μετά το 527ο). Wikipedia Chronology of computation of π: "1949 | Levi B. Smith and John Wrench | desk calculator | 1,120" και αμέσως μετά "September 1949 | G. W. Reitwiesner et al. | 70 hours | 2,037".

OLD:
```
\frac1\pi=12\sum_{k=0}^{\infty}
\frac{(-1)^k(6k)!(13591409+545140134k)}
{(3k)!(k!)^3(640320)^{3k+3/2}}
```
NEW:
```
\begin{gathered}
\frac1\pi=12\sum_{k=0}^{\infty}
\frac{(-1)^k(6k)!\,(A+Bk)}
{(3k)!\,(k!)^3\,C^{3k+3/2}}\\
A=13591409,\quad B=545140134\\
C=640320
\end{gathered}
```
Evidence: Μόνο διάταξη για οθόνη 390 px, ίδιος τύπος· υπολογισμός: σωστά ψηφία μετά από 1,2,3 όρους = 13.2, 27.5, 41.8 (≈14 ανά όρο).

OLD:
```
ριζικά η δύναμη των μηχανών μας.
</div>
```
NEW:
```
ριζικά η δύναμη των μηχανών μας.
</div></div>
```
Evidence: Λείπει ένα κλείσιμο </div> στο τέλος (μετρητής ετικετών: 1 ανοιχτό div).

## 35 — Δύο σειρές του Ramanujan για το 10 − π² και το ln 
OLD:
```
το ( pi^2 ) και το ( ln 2 )</p>
```
NEW:
```
το \(\pi^2\) και το \(\ln 2\)</p>
```
Evidence: Χαλασμένο LaTeX.

OLD:
```
Οι δύο ταυτότητες του στιγμιοτύπου, που αποδίδονται στον Ινδό μαθηματικό, είναι χαρακτηριστικά παραδείγματα:
```
NEW:
```
Οι δύο ταυτότητες που ακολουθούν αποδίδονται στον Ινδό μαθηματικό· η δεύτερη προκύπτει από την πρώτη πρόταση (Entry 1) του κεφαλαίου 2 στο δεύτερο τετράδιό του:
```
Evidence: Υπόλειμμα («στιγμιοτύπου»). Berndt, Ramanujan's Notebooks I, κεφ. 2, Entry 1: Σ_{k≤n} 1/(n+k) = n/(2n+1) + Σ_{k≤n} 1/((2k)³−2k), Corollary: Log 2 = φ(2) (archive.org/details/ramanujan_notebooks_i, σ. 25–26)· για n→∞ δίνει 1/2 + Σ = ln 2.

OLD:
```
οι παρονομαστές τρίτου και έκτου βαθμού
```
NEW:
```
οι παρονομαστές έκτου και τρίτου βαθμού
```
Evidence: Σειρά των τύπων: k³(k+1)³ έκτου βαθμού, (2k)³−2k τρίτου.

OLD:
```
σχέση με το ( pi ) ή τον
```
NEW:
```
σχέση με το \(\pi\) ή τον
```
Evidence: Χαλασμένο LaTeX.

OLD:
```
\sum_{k=1}^{\infty}\frac1{k^2}=\frac{\pi^2}{6}
\qquad\text{και}\qquad
\lim_{N\to\infty}(H_{2N}-H_N)=\ln 2
```
NEW:
```
\begin{gathered}
\sum_{k=1}^{\infty}\frac1{k^2}=\frac{\pi^2}{6}\\
\lim_{N\to\infty}(H_{2N}-H_N)=\ln 2
\end{gathered}
```
Evidence: Διάταξη για 390 px, ίδιοι τύποι.

OLD:
```
Απόδειξη της πρώτης ταυτότητας: (10-\pi^2)</summary>
```
NEW:
```
Απόδειξη της πρώτης ταυτότητας: \(10-\pi^2\)</summary>
```
Evidence: Χαλασμένο LaTeX.

OLD:
```
\frac{1}{k^3(k+1)^3}
=\frac6k-\frac3{k^2}+\frac1{k^3}
-\frac6{k+1}-\frac3{(k+1)^2}-\frac1{(k+1)^3}.
```
NEW:
```
\begin{aligned}
\frac{1}{k^3(k+1)^3}
={}&amp;\frac6k-\frac3{k^2}+\frac1{k^3}\\
&amp;-\frac6{k+1}-\frac3{(k+1)^2}-\frac1{(k+1)^3}.
\end{aligned}
```
Evidence: Διάταξη για 390 px· sympy apart: -6/(k+1) - 3/(k+1)**2 - 1/(k+1)**3 + 6/k - 3/k**2 + k**(-3).

OLD:
```
Αθροίζοντας από (k=1) έως (N),
```
NEW:
```
Αθροίζοντας από \(k=1\) έως \(N\),
```
Evidence: Χαλασμένο LaTeX.

OLD:
```
Επειδή ( pi^2\approx9{,}8696 ),
```
NEW:
```
Επειδή \(\pi^2\approx9{,}8696\),
```
Evidence: Χαλασμένο LaTeX· π² = 9.8696044.

OLD:
```
<strong>(10-\pi^2\approx0{,}1304)</strong>
```
NEW:
```
<strong>\(10-\pi^2\approx0{,}1304\)</strong>
```
Evidence: Χαλασμένο LaTeX· 10−π² = 0.1303956.

OLD:
```
Απόδειξη της δεύτερης ταυτότητας: (ln 2)</summary>
```
NEW:
```
Απόδειξη της δεύτερης ταυτότητας: \(\ln 2\)</summary>
```
Evidence: Χαλασμένο LaTeX.

OLD:
```
Αν (H_N=1+\frac12+\cdots+\frac1N) είναι ο (N)-οστός
```
NEW:
```
Αν \(H_N=1+\frac12+\cdots+\frac1N\) είναι ο \(N\)-οστός
```
Evidence: Χαλασμένο LaTeX.

OLD:
```
Καθώς (N\to\infty), γνωρίζουμε
```
NEW:
```
Καθώς \(N\to\infty\), γνωρίζουμε
```
Evidence: Χαλασμένο LaTeX.

OLD:
```
H_{2N}-H_N\longrightarrow\ln 2,
\qquad
\frac{1}{2(2N+1)}\longrightarrow0.
```
NEW:
```
\begin{gathered}
H_{2N}-H_N\longrightarrow\ln 2,\\
\frac{1}{2(2N+1)}\longrightarrow0.
\end{gathered}
```
Evidence: Διάταξη για 390 px.

OLD:
```
σταθερές όπως το ( pi ) και το ( ln 2 ).
```
NEW:
```
σταθερές όπως το \(\pi\) και το \(\ln 2\).
```
Evidence: Χαλασμένο LaTeX.

## 36 — Το άθροισμα των τριών πρώτων εξάδων ψηφίων του π κ
OLD:
```
<div class="magic-box" style="font-size: 0.85em;">
```
NEW:
```
<div class="magic-box" style="font-size: 0.85em; overflow-wrap: anywhere; text-align: left;">
```
Evidence: Αδιάσπαστη σειρά 50+ ψηφίων, ξεχειλίζει στα 390 px.

OLD:
```
μια τόσο απλή πράξη (τρία αθροίσματα) «συναντά»
```
NEW:
```
μια τόσο απλή πράξη (η πρόσθεση τριών αριθμών) «συναντά»
```
Evidence: Πρόκειται για ένα άθροισμα τριών όρων: 141592+653589+793238 = 1588419.

OLD:
```
Λίγο μετά την τρίτη ομάδα εμφανίζονται τα ψηφία <strong>88419</strong>:
```
NEW:
```
Λίγο μετά την τρίτη ομάδα, από την 34η δεκαδική θέση, εμφανίζονται τα πέντε τελευταία ψηφία του αθροίσματος, <strong>88419</strong>:
```
Evidence: mpmath: πρώτη εμφάνιση του 88419 στη δεκαδική θέση 34.

## 37 — Πώς ο Akira Haraguchi απήγγειλε από μνήμης 100.000
OLD:
```
<p style="color: #2c5282; font-size: 0.95em; margin-top: 4px;"><em>«Ένας άνθρωπος, 16 ώρες, 100.000 αριθμοί — και μια ιστορία που δεν καταγράφηκε ποτέ.»</em></p>
```
NEW:
```
<p style="color: #2c5282; font-size: 0.95em; margin-top: 4px;">Ένας άνθρωπος, 16 ώρες, 100.000 ψηφία — χωρίς επίσημη αναγνώριση από το Guinness.</p>
```
Evidence: Φαινομενικό παράθεμα χωρίς πηγή και ανακριβές (το γεγονός καταγράφηκε σε βίντεο). https://en.wikipedia.org/wiki/Akira_Haraguchi: "The event was filmed"; "Guinness World Records have not yet accepted any of his records".

OLD:
```
<div class="magic-box" style="font-size: 0.85em;">
```
NEW:
```
<div class="magic-box" style="font-size: 0.85em; overflow-wrap: anywhere; text-align: left;">
```
Evidence: Αδιάσπαστη σειρά 100 ψηφίων, ξεχειλίζει στα 390 px (τα ψηφία ελέγχθηκαν, σωστά).

OLD:
```
Να λέτε αριθμούς χωρίς σταματημό, χωρίς λάθος, για περισσότερο από μισή μέρα.
```
NEW:
```
Να λέτε αριθμούς για περισσότερο από μισή μέρα, με σύντομα μόνο διαλείμματα.
```
Evidence: Fox/AP: "took a break of about 5 minutes every one to two hours". https://www.foxnews.com/story/japanese-man-recites-first-100000-digits-of-pi

OLD:
```
<p>Αυτό έκανε ο <strong>Akira Haraguchi</strong>, ένας 59χρονος Ιάπωνας ψυχίατρος, το 2005. Το ρεκόρ του;
```
NEW:
```
<p>Ο Ιάπωνας <strong>Akira Haraguchi</strong>, σύμβουλος ψυχικής υγείας, έφτασε εκεί σε δύο βήματα. Το 2005, σε ηλικία 59 ετών, απήγγειλε
```
Evidence: NBC/AP: "A Japanese psychiatric counselor … Akira Haraguchi, 59" (https://www.nbcnews.com/id/wbna8456677)· δεν ήταν ψυχίατρος· οι 16 ώρες αφορούν το 2006.

OLD:
```
Αλλά η ιστορία δεν τελειώνει εκεί. Το 2006, το πήγε ακόμα πιο μακριά: <strong>100.000 ψηφία</strong>
```
NEW:
```
Το 2006 συνέχισε ακόμα πιο μακριά: <strong>100.000 ψηφία</strong>
```
Evidence: Προσαρμογή στην προηγούμενη διόρθωση· 9:00→1:28 = 16 ώρες 28 λεπτά.

OLD:
```
<div class="stats-grid">
```
NEW:
```
<div class="stats-grid" style="display: grid; gap: 12px; grid-template-columns: repeat(2, 1fr); text-align: center;">
```
Evidence: Η κλάση stats-grid δεν έχει CSS στη ζωντανή σελίδα (grep στο HTML).

OLD:
```
Ο Haraguchi σχεδόν <strong>διπλασίασε</strong> τον αριθμό — και μετά τον ξεπέρασε.
```
NEW:
```
Ο Haraguchi σχεδόν <strong>διπλασίασε</strong> τον αριθμό το 2005 και τον ξεπέρασε κατά πολύ το 2006.
```
Evidence: 83431/42195 = 1.977…, 100000/42195 = 2.369….

OLD:
```
📌 Το Παλάτι της Μνήμης
```
NEW:
```
📌 Από τα ψηφία σε ιστορίες
```
Evidence: Άλλη μέθοδος: Wikipedia "assigns kana symbols to numbers, allowing for the memorization of pi as a collection of stories", όχι παλάτι της μνήμης.

OLD:
```
<p>Ο λόγος είναι απλός: η εταιρεία Guinness απαιτεί από τους υποψήφιους να υποβάλουν <strong>επίσημο αίτημα</strong> με αποδεικτικά στοιχεία. Ο Haraguchi, όπως αναφέρεται, <strong>δεν ακολούθησε αυτή τη διαδικασία</strong> το 1995 (όταν σημείωσε την πρώτη του μεγάλη επίδοση) και πιθανότατα ούτε το 2005.</p>
```
NEW:
```
<p>Για να εξεταστεί μια επίδοση, το Guinness ζητά από τους υποψηφίους να υποβάλουν <strong>αίτημα</strong> με αποδεικτικά στοιχεία, όπως βίντεο και καταθέσεις μαρτύρων. Το γραφείο του Haraguchi δήλωσε το 2006 ότι θα έστελνε το υλικό για έλεγχο, όμως καμία επίδοσή του δεν έχει αναγνωριστεί μέχρι σήμερα.</p>
```
Evidence: Fox/AP: "would have to make a record claim … and supply evidence, including video footage and witness statements"; "videotaped for evidence that will later be sent for verification by the Guinness Book of Records" (https://www.foxnews.com/story/japanese-man-recites-first-100000-digits-of-pi)· Wikipedia: "have not yet accepted any of his records set". Η επίδοση των 83.431 είναι του 2005, όχι του 1995.

OLD:
```
<p>Έτσι, το επίσημο ρεκόρ Guinness παρέμεινε για χρόνια στα <strong>42.195 ψηφία</strong>, επίδοση του Ιάπωνα Hiroyuki Goto, επίσης από το 1995.</p>
```
NEW:
```
<p>Το επίσημο ρεκόρ ήταν τότε τα <strong>42.195 ψηφία</strong> του Hiroyuki Goto, από το 1995. Ακολούθησαν ο Κινέζος Lu Chao με 67.890 ψηφία (2005) και ο Ινδός Rajveer Meena με <strong>70.000 ψηφία</strong> (21 Μαρτίου 2015), που κατέχει το ρεκόρ Guinness.</p>
```
Evidence: Wikipedia Hiroyuki Goto: "held for more than a decade until Lu Chao beat it in 2005"· GWR: "The most Pi places memorised is 70,000 … Rajveer Meena (India) … 21 March 2015" https://guinnessworldrecords.com/world-records/most-pi-places-memorised

OLD:
```
βίντεο, μάρτυρες, και 100.000 ψηφία που μίλησαν από μόνα τους.
```
NEW:
```
βίντεο και μάρτυρες που παρακολουθούσαν την απαγγελία.
```
Evidence: Ύφος/υπερβολή· https://www.foxnews.com/story/japanese-man-recites-first-100000-digits-of-pi

OLD:
```
Ο Haraguchi δεν ήταν επαγγελματίας μνημονιστής. Ήταν <strong>ψυχίατρος</strong> και <strong>μηχανικός</strong> . Η ενασχόλησή του με το π ξεκίνησε ως ένα προσωπικό στοίχημα — μια πρόκληση που έβαλε στον εαυτό του.
```
NEW:
```
Ο Haraguchi ήταν <strong>μηχανικός</strong> που αργότερα εργάστηκε ως <strong>σύμβουλος ψυχικής υγείας</strong>. Το π άρχισε να τον συναρπάζει γύρω στα 40 του, όταν παρακολουθούσε μαθήματα φυσικής δι’ αλληλογραφίας.
```
Evidence: Wikipedia: "retired Japanese engineer"· Fox: "psychiatric counselor"· Japan Times 23/8/2005: "His fascination with pi recitation dates back to around age 40 … learning physics through a college correspondence course" (https://japantimes.co.jp/news/2005/08/23/national/chiba-man-couldnt-settle-for-just-piece-of-pi)

OLD:
```
<p>«Το π είναι ένας αριθμός που δεν τελειώνει ποτέ. Είναι σαν το σύμπαν. Και ήθελα να εξερευνήσω αυτό το σύμπαν», είπε σε μια συνέντευξη.</p>
```
NEW:
```

```
Evidence: Παράθεμα που δεν εντοπίζεται (Japan Times 2005/2006, AP/NBC/Fox, Wikipedia).

OLD:
```
<p>Ξεκίνησε την προετοιμασία του <strong>10 χρόνια νωρίτερα</strong>, το 1995, όταν ήδη είχε απομνημονεύσει 54.000 ψηφία . Το 2005, απήγγειλε 83.431 ψηφία σε μια δημόσια εκδήλωση στο Kisarazu της Ιαπωνίας, που κράτησε περίπου 16 ώρες .</p>
```
NEW:
```
<p>Η συστηματική απομνημόνευση ξεκίνησε όταν ήταν <strong>50 ετών</strong>. Η καλύτερη επίδοσή του πριν από το 2005 ήταν 54.000 ψηφία. Τον Ιούλιο του 2005 απήγγειλε 83.431 ψηφία σε δημόσια αίθουσα ανατολικά του Τόκιο.</p>
```
Evidence: Japan Times 2005: "After his pi-recitation quest turned full-scale at age 50"· NBC: "breaking his own personal best of 54,000 digits … at a public hall in Chiba city, east of Tokyo". Τα 54.000 δεν είναι του 1995 και οι 16 ώρες δεν αφορούν το 2005.

OLD:
```
Το 2006, το πήγε ακόμα πιο μακριά: ξεκίνησε στις 9 π.μ. της 3ης Οκτωβρίου και ολοκλήρωσε στις 1:28 π.μ. της 4ης Οκτωβρίου . Το γεγονός καταγράφηκε σε βίντεο, με 31 άτομα να παρακολουθούν και να επιβεβαιώνουν την ακρίβεια.
```
NEW:
```
Το 2006, στο Kisarazu, ξεκίνησε στις 9 π.μ. της 3ης Οκτωβρίου και ολοκλήρωσε στη 1:28 π.μ. της 4ης Οκτωβρίου. Η απαγγελία καταγράφηκε σε βίντεο, ενώ 31 άτομα παρακολουθούσαν εκ περιτροπής.
```
Evidence: Fox: "Two local education officials joined 29 conference hall staff who worked in rotation to monitor Haraguchi"; "at a public hall in Kisarazu".

OLD:
```
Σύμφωνα με αναφορές, το 2015 (Ημέρα του π) ισχυρίστηκε ότι είχε φτάσει τα <strong>111.701 ψηφία</strong>
```
NEW:
```
Την Ημέρα του π του 2015 δήλωσε ότι μπορεί να απαγγείλει <strong>111.701 ψηφία</strong>
```
Evidence: Wikipedia: "On Pi Day, 2015, he claimed to be able to recite 111,701 digits".

OLD:
```
αλλά αυτό δεν έχει επαληθευτεί επίσημα.</p></div>
```
NEW:
```
αλλά αυτό δεν έχει επαληθευτεί επίσημα.</p></div></div>
```
Evidence: Λείπει ένα κλείσιμο </div> στο τέλος (μετρητής ετικετών: 1 ανοιχτό div).

## 38 — Ο Zu Chongzhi και το 355/113: Η προσέγγιση του π π
OLD:
```
\frac{355}{113} = 3.141592\ldots
```
NEW:
```
\frac{355}{113} = 3.1415929\ldots
```
Evidence: 355/113 = 3.14159292035398…, ενώ π = 3.14159265358979…: το ανάπτυγμα έκρυβε τη διαφορά.

OLD:
```
Η τιμή αυτή δεν ξεπεράστηκε στην Ευρώπη μέχρι τον 16ο αιώνα — περισσότερα από 1.000 χρόνια αργότερα.
```
NEW:
```
Για σχεδόν 900 χρόνια κανείς δεν υπολόγισε το π με μεγαλύτερη ακρίβεια. Στην Ευρώπη η τιμή αυτή ξεπεράστηκε μόλις τον 16ο αιώνα, περισσότερα από 1.000 χρόνια αργότερα.
```
Evidence: https://en.wikipedia.org/wiki/Zu_Chongzhi: "for almost nine hundred years thereafter no subsequent mathematician computed a value this precise".

OLD:
```
Ο Zu Chongzhi απέδειξε αυστηρά ότι:
```
NEW:
```
Ο Zu Chongzhi έδωσε για το π τα όρια:
```
Evidence: Wikipedia Milü: "It is not known what method Zu used to calculate this result" – δεν σώζεται απόδειξη.

OLD:
```
—επτά δεκαδικά ψηφία— χρησιμοποίησε την ίδια βασική ιδέα
```
NEW:
```
—επτά δεκαδικά ψηφία— πιθανότατα χρησιμοποίησε την ίδια βασική ιδέα
```
Evidence: MacTutor: "Zu must have used an inscribed regular 24,576-gon … Since his book is lost we will never know". https://mathshistory.st-andrews.ac.uk/Biographies/Zu_Chongzhi/

OLD:
```
φτάνοντας όμως πολύ πιο μακριά: υπολόγισε την περίμετρο ενός κανονικού πολυγώνου με <strong>24.576 πλευρές</strong> εγγεγραμμένου σε κύκλο — υπολογισμοί που εκτελούσε αποκλειστικά με ξύλινες ράβδους μέτρησης
```
NEW:
```
φτάνοντας όμως πολύ πιο μακριά: οι ιστορικοί εκτιμούν ότι έφτασε σε κανονικό πολύγωνο με <strong>24.576 πλευρές</strong> εγγεγραμμένο σε κύκλο — υπολογισμοί που γίνονταν με ξύλινες ράβδους μέτρησης
```
Evidence: Ίδια πηγή· έλεγχος: 24576·sin(π/24576) = 3.14159264503… > 3.1415926.

OLD:
```
οκτακόσια περίπου χρόνια νωρίτερα
```
NEW:
```
επτακόσια περίπου χρόνια νωρίτερα
```
Evidence: Αρχιμήδης π. 287–212 π.Χ., Zu 429–500 μ.Χ.: διαφορά περίπου 640–740 χρόνια από την ακμή τους (212+462=674, 250+480=730).

OLD:
```
Ο Ιάπωνας ιστορικός των μαθηματικών Yoshio Mikami σημείωσε πως το κλάσμα αυτό δεν εμφανίζεται πουθενά σε ελληνικά, ινδικά ή αραβικά χειρόγραφα, μέχρι που ο Ολλανδός
```
NEW:
```
Ο Ιάπωνας ιστορικός των μαθηματικών Yoshio Mikami σημείωσε πως το κλάσμα 355/113 δεν εμφανίζεται πουθενά σε ελληνικά, ινδικά ή αραβικά χειρόγραφα, μέχρι που ο Ολλανδός
```
Evidence: Σαφήνεια· Wikipedia Zu Chongzhi, παράθεμα Mikami.

OLD:
```
το 1585 — και πρότεινε να ονομαστεί, προς τιμήν του αρχικού ανακαλυπτή του, «κλάσμα του Zu» (Zu ratio).
```
NEW:
```
το 1585. Ο Mikami πρότεινε μάλιστα να ονομαστεί, προς τιμήν του αρχικού ανακαλυπτή του, «κλάσμα του Zu».
```
Evidence: Wikipedia: "Hence Mikami strongly urged that the fraction 355/113 be named after Zu Chongzhi as Zu's fraction" – όχι ο Anthonisz.

OLD:
```
Φωτεινό ιστορικό σκηνικό στην αρχαία Κίνα. Κινέζος λόγιος
```
NEW:
```
Κινέζος λόγιος
```
Evidence: Alt: υπόλειμμα περιγραφής εικόνας.

OLD:
```
 Φωτεινό παρατηρητήριο με κόκκινες κολώνες και ξύλινα παράθυρα, έντονο φως ημέρας, ζωντανά κορεσμένα χρώματα, χωρίς κείμενο."
```
NEW:
```
"
```
Evidence: Alt: υπόλειμμα image prompt.

## 39 — Μια ιστορία που κρύβει 402 ψηφία του π: Το «Circle
OLD:
```
Μινιμαλιστικό hero image με σύμβολο π σε θερμή ακουαρέλα κεραμιδί-καφέ στο κέντρο, περιτριγυρισμένο από δύο αφηρημένες καμπύλες πινελιές που σχηματίζουν κύκλο, λευκό φόντο με ελαφριές πιτσιλιές ακουαρέλας, 16:9, ζεστή παλέτα.
```
NEW:
```
Το σύμβολο π σε ακουαρέλα, μέσα σε κύκλο από πινελιές
```
Evidence: Alt: υπόλειμμα image prompt.

OLD:
```
δημοσίευσε μια ασυνήθιστη ιστορία. Το κείμενο,
```
NEW:
```
δημοσίευσε μια ασυνήθιστη ιστορία, το «Circle Digits: A Self-Referential Story» του <strong>Michael Keith</strong>. Το κείμενο,
```
Evidence: Springer: M. Keith, "Circle digits a self-referential story", The Mathematical Intelligencer 8, 56–57 (1986) https://link.springer.com/article/10.1007/BF03025792

OLD:
```
<p>Το μνημονικό αυτό είναι ένα από τα πιο φιλόδοξα που έχουν γραφτεί ποτέ. Η βασική ιδέα
```
NEW:
```
<p>Ο ίδιος ο Keith έγραψε αργότερα πολύ μεγαλύτερα κείμενα του ίδιου είδους, με 3.835 και με 10.000 ψηφία του π. Η βασική ιδέα
```
Evidence: Wikipedia Mike Keith: "the first 3835 digits of the number pi"; "Not A Wake: … Embodying π's Digits Fully for 10000 Decimals" https://en.wikipedia.org/wiki/Mike_Keith_(mathematician)

OLD:
```
ενώ οι τελείες δηλώνουν το τέλος μιας περιόδου αλλά δεν επηρεάζουν την καταμέτρηση .
```
NEW:
```
ενώ οι τελείες δεν επηρεάζουν την καταμέτρηση.
```
Evidence: Υπολογισμός (pi1C_cd.py): με αυτούς τους κανόνες (τελεία = τίποτα, άλλη στίξη = 0, ψηφίο = ο εαυτός του) η αρχή του κειμένου «For a time I stood pondering on circle sizes…» δίνει 163 διαδοχικά σωστά ψηφία του π.

OLD:
```
(3, 1, 4, 1, 5, 9) — μετρώντας τα γράμματα κάθε λέξης .
```
NEW:
```
(3, 1, 4, 1, 5, 9, 2) — μετρώντας τα γράμματα κάθε λέξης.
```
Evidence: python: μήκη λέξεων [3, 1, 4, 1, 5, 9, 2] (έλειπε το 2 της λέξης «pi»).

OLD:
```
Το κείμενο εξηγείται από μόνο του: <em>«Μετρήστε τα γράμματα σε κάθε λέξη [...] και θα λάβετε τα πρώτα 402 ψηφία του π.»</em> .
```
NEW:
```
Το κείμενο εξηγείται από μόνο του: η ίδια η ιστορία αφηγείται πώς ο συγγραφέας της σκέφτηκε να κρύψει τα ψηφία στα μήκη των λέξεων και πώς έλυσε το πρόβλημα των μηδενικών.
```
Evidence: Το παράθεμα δεν εντοπίστηκε πουθενά· στο κείμενο υπάρχει "a problem of zeros did exist … solution subsequently appeared" και "by self reference a tale mnemonically helpful was ensured".

OLD:
```
και παραμένει ένα από τα πιο φιλόδοξα εγχειρήματα μνημονικής τεχνικής που έχουν επιχειρηθεί ποτέ.
```
NEW:
```
και άνοιξε τον δρόμο για τα μεγαλύτερα κείμενα που ακολούθησαν.
```
Evidence: Υπερβολή· ο ίδιος ο Keith έγραψε κείμενα 3.835 και 10.000 ψηφίων (βλ. παραπάνω).

OLD:
```
g> του π .
```
NEW:
```
g> του π.
```
Evidence: Κενό πριν από τελεία.

OLD:
```
02 ψηφία .
```
NEW:
```
02 ψηφία.
```
Evidence: Κενό πριν από τελεία.

## 40 — Γιατί το π είναι άρρητο και υπερβατικό: Οι αποδείξ
OLD:
```
Μια σύνθετη, έγχρωμη εικόνα 16:9, χωρισμένη σε δύο κύρια πάνελ. Το αριστερό πάνελ, με υφή παλαιού χαρτιού, περιέχει ένα λεπτομερές, ρεαλιστικά χρωματισμένο πορτρέτο του Johann Heinrich Lambert. Απεικονίζεται ως ένας άνδρας του 18ου αιώνα με γκρίζα, πουδραρισμένη περούκα και μπλε, βελούδινο παλτό, με μια ήρεμη και στοχαστική έκφραση. Το δεξί πάνελ είναι μια καθαρή, έγχρωμη αναπαραγωγή, σε warm cream πάπυρο, της αρχικής σελίδας του 'Mémoire sur Pi' του Lambert, με το πλήρες, verbatim γαλλικό κείμενο, τους αριθμούς (όπως '265'), τις διακοσμητικές κεφαλίδες και τη μαθηματική φόρμουλα για τη συνεχή κλάσμα, όλα αποτυπωμένα με ευκρίνεια. Η ετικέτα 'trigonometric function' είναι ορατή στη σελίδα. Η συνολική σύνθεση είναι καθαρή, με ζεστά, ιστορικά χρώματα.
```
NEW:
```
Ο Johann Heinrich Lambert και η πρώτη σελίδα του υπομνήματός του για τις κυκλικές και λογαριθμικές ποσότητες
```
Evidence: Alt: υπόλειμμα image prompt.

OLD:
```
Ένα ασυνήθιστο δρόμο μέσω της εφαπτομένης
```
NEW:
```
Ένας ασυνήθιστος δρόμος μέσω της εφαπτομένης
```
Evidence: Γραμματική.

OLD:
```
Το 1761, ο Ελβετο-γερμανός πολυμαθής <strong>Johann Heinrich Lambert</strong> απέδειξε πρώτος ότι το <strong>π είναι άρρητος</strong> αριθμός. Η απόδειξή του
```
NEW:
```
Τη δεκαετία του 1760, ο πολυμαθής <strong>Johann Heinrich Lambert</strong>, από τη Μυλούζη της Αλσατίας, απέδειξε πρώτος ότι το <strong>π είναι άρρητος</strong> αριθμός. Η εργασία του ανήκει στον τόμο της Ακαδημίας του Βερολίνου για το 1761, που τυπώθηκε το 1768. Η απόδειξή του
```
Evidence: MacTutor: "In a paper presented to the Berlin Academy in 1768 Lambert showed…"· Wikipedia (Proof that π is irrational): "In 1768, Johann Heinrich Lambert published a proof"· Lambert: "publication-date=1768|date=1761" (ο τόμος φέρει το έτος 1761). Γέννηση: Mulhouse, "Alsatian polymath".

OLD:
```
μάλιστα, εικαζόταν ήδη τότε πως και το π και το e ήταν πιθανότατα κάτι ακόμη πιο ασυνήθιστο από απλώς άρρητα — μια εικασία που θα επιβεβαιωνόταν πλήρως δεκαετίες αργότερα.
```
NEW:
```
μάλιστα, είκαζε ήδη τότε πως το π και το e είναι κάτι ακόμη πιο ασυνήθιστο από απλώς άρρητα, δηλαδή υπερβατικά — μια εικασία που θα επιβεβαιωνόταν περισσότερο από έναν αιώνα αργότερα.
```
Evidence: MacTutor: "Lambert conjectured in this paper that e and π are transcendental. This was not proved for another century"· 1873−1768=105, 1882−1768=114.

OLD:
```
♾️ 121 χρόνια αργότερα: υπερβατικό
```
NEW:
```
♾️ 1882: Το π είναι και υπερβατικό
```
Evidence: MacTutor: "In a paper presented to the Berlin Academy in 1768 Lambert showed…"· Wikipedia (Proof that π is irrational): "In 1768, Johann Heinrich Lambert published a proof"· Lambert: "publication-date=1768|date=1761" (ο τόμος φέρει το έτος 1761). Τα «121 χρόνια» υπολογίζονται από το ονομαστικό έτος του τόμου.

OLD:
```
δεν υπάρχει κανένα πολυώνυμο με ρητούς
```
NEW:
```
δεν υπάρχει κανένα μη μηδενικό πολυώνυμο με ρητούς
```
Evidence: Ορισμός: το μηδενικό πολυώνυμο έχει κάθε αριθμό ως ρίζα.

## 41 — Το νομοσχέδιο της Ιντιάνα (1897) που οδηγούσε σε π
OLD:
```
A vintage, slightly humorous editorial illustration of a 19th-century politician holding up a large document (a bill) with a giant circle drawn on it, showing the clearly wrong numbers &quot;32&quot; and &quot;7&quot; on the circle. The background is an old legislative chamber in sepia tones. The style is a mix of vintage lithograph and modern flat vector illustration. Soft warm lighting, highly detailed, high contrast, suitable for a blog article header
```
NEW:
```
Σκίτσο: πολιτικός του 19ου αιώνα παρουσιάζει ένα νομοσχέδιο στη Βουλή
```
Evidence: Alt: αγγλικό image prompt.

OLD:
```
η Βουλή των Αντιπροσώπων της πολιτείας της Ιντιάνα παραλίγο να περάσει ένα νομοσχέδιο που θα <strong>όριζε με νόμο</strong> μια νέα μαθηματική αλήθεια .
```
NEW:
```
η πολιτεία της Ιντιάνα παραλίγο να θεσπίσει ένα νομοσχέδιο που θα <strong>όριζε με νόμο</strong> μια «νέα μαθηματική αλήθεια».
```
Evidence: Η Βουλή το ψήφισε: "the bill passed on February 6, 1897 without a dissenting vote" https://en.wikipedia.org/wiki/Indiana_pi_bill

OLD:
```
περιείχε μια σειρά από μαθηματικούς ισχυρισμούς, συμπεριλαμβανομένης της λανθασμένης τιμής <strong>π = 3.2</strong>
```
NEW:
```
περιείχε μια σειρά από μαθηματικούς ισχυρισμούς, από τους οποίους προκύπτει η λανθασμένη τιμή <strong>π = 3,2</strong>
```
Evidence: Το κείμενο δεν γράφει την τιμή· "the ratio of the diameter and circumference is as five-fourths to four" ⇒ 4/1.25 = 3.2.

OLD:
```
Το νομοσχέδιο πέρασε από τη Βουλή χωρίς καμία αρνητική ψήφο, αλλά η τύχη του άλλαξε όταν
```
NEW:
```
Το νομοσχέδιο πέρασε από τη Βουλή των Αντιπροσώπων με 67 ψήφους υπέρ και καμία κατά, αλλά η τύχη του άλλαξε όταν
```
Evidence: Wikipedia: "passed February 6, 1897, (67-0)".

OLD:
```
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjC5jFS7fxiCs7ncGARYXLQ-97S8TvV3sMl7kkSQLkCqchCW63KiPR-yuwqpjlGxBSWbgcsc3UBK38g2kXVEvawk6_NUoKrYQCDrnC7Sz7no6qSP7lsyZPlqq6VyO_j_ZJrtid8YhKmyXjqh39Gb79Ll9gG1APvyvKboWn-QUbtr3lkAqBqrP-KdnI1vc0/s963/Amusements_in_mathematics_-_The_Pierrot's_Puzzle.png" style="margin-left: 1em; margin-right: 1em;"><img border="0"
```
NEW:
```
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjC5jFS7fxiCs7ncGARYXLQ-97S8TvV3sMl7kkSQLkCqchCW63KiPR-yuwqpjlGxBSWbgcsc3UBK38g2kXVEvawk6_NUoKrYQCDrnC7Sz7no6qSP7lsyZPlqq6VyO_j_ZJrtid8YhKmyXjqh39Gb79Ll9gG1APvyvKboWn-QUbtr3lkAqBqrP-KdnI1vc0/s963/Amusements_in_mathematics_-_The_Pierrot's_Puzzle.png" style="margin-left: 1em; margin-right: 1em;"><img alt="Κύκλος διαμέτρου 10 με εγγεγραμμένο τετράγωνο: τόξο 90° με μήκος 8, χορδή 7, ακτίνα 5" border="0"
```
Evidence: Έλειπε alt.

OLD:
```
η δηλωμένη περιφέρεια είναι <strong>"32"</strong> (αντί για την πραγματική 31,4159~). Αυτό είναι το πρώτο μεγάλο λάθος, καθώς αντιστοιχεί σε τιμή π = 3.2. Επιπλέον, η χορδή των 90° (η κάθετη γραμμή στο κέντρο, μήκους 5) έχει δηλωμένο μήκος <strong>"7"</strong> (αντί για το πραγματικό 7,0710~), δείχνοντας ότι ο Goodwin θυσίασε τη μαθηματική ακρίβεια για να πετύχει στρογγυλούς, εύχρηστους αριθμούς, ώστε να κάνει τους υπολογισμούς του να "βγαίνουν".
```
NEW:
```
κάθε τόξο 90° έχει δηλωμένο μήκος 8, άρα όλη η περιφέρεια είναι 4 · 8 = <strong>32</strong> (αντί για την πραγματική 31,4159…). Αυτό είναι το πρώτο μεγάλο λάθος, καθώς αντιστοιχεί σε π = 3,2. Επιπλέον, η χορδή των 90°, δηλαδή η πλευρά του εγγεγραμμένου τετραγώνου, έχει δηλωμένο μήκος <strong>7</strong> (αντί για το πραγματικό 7,0710…, αφού η ακτίνα είναι 5).
```
Evidence: Η εικόνα γράφει 8, 7, 5, 10 (όχι 32)· η κάθετη γραμμή 5 είναι ακτίνα, όχι χορδή. 10π = 31.4159265…, √50 = 7.0710678…. Τα κίνητρα του Goodwin δεν τεκμηριώνονται.

OLD:
```
Η μέθοδός του για το εμβαδόν του κύκλου ισοδυναμούσε με την παραδοχή ότι \( \pi = 4 \), κάτι που οδηγεί σε σοβαρές μαθηματικές αντιφάσεις .
```
NEW:
```
Για το εμβαδόν, ο Goodwin ισχυριζόταν ότι ο κύκλος έχει το ίδιο εμβαδόν με το τετράγωνο ίσης περιμέτρου. Ο κανόνας αυτός δίνει μόνο το \( \pi/4 \) του πραγματικού εμβαδού και συχνά ερμηνεύεται σαν να δεχόταν ότι \( \pi = 4 \).
```
Evidence: Wikipedia: "The area found by Goodwin's rule is π/4 times the true area … interpreted as a claim that π = 4, but there is no evidence in the bill that Goodwin intended to make such a claim".

OLD:
```
δεν χρησιμοποιεί τη λέξη «π» στο νομοσχέδιο .
```
NEW:
```
δεν αναφέρει πουθενά το «π» στο νομοσχέδιο.
```
Evidence: Wikipedia: "its text does not use the word 'pi' at all".

OLD:
```
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgqPI6We1_Q6T8FcCL11xvrLIMuqhn9R4kU1EwLGfdyTVoQKJVG8-RsBSB3R5D8y06NOZTTywIdAA8PLF32M3m4n3laNKKenDj-FmlFTiz42qPFzSlhcFvzU1liDv-Aj06m4dLTLF3RFb4u7meLPeSItFi5TpyciWLces5IcBKHS71UxGa132QmvDtvwbY/s734/Indianapicartoon.jpg" style="margin-left: 1em; margin-right: 1em;"><img border="0"
```
NEW:
```
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgqPI6We1_Q6T8FcCL11xvrLIMuqhn9R4kU1EwLGfdyTVoQKJVG8-RsBSB3R5D8y06NOZTTywIdAA8PLF32M3m4n3laNKKenDj-FmlFTiz42qPFzSlhcFvzU1liDv-Aj06m4dLTLF3RFb4u7meLPeSItFi5TpyciWLces5IcBKHS71UxGa132QmvDtvwbY/s734/Indianapicartoon.jpg" style="margin-left: 1em; margin-right: 1em;"><img alt="Γελοιογραφία του 1897: ο βουλευτής Record με έναν κύκλο που γράφει «A bill to square the circle at a ratio of 32…»" border="0"
```
Evidence: Έλειπε alt.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><span face="Arial, sans-serif" style="color: #1f2937;"><i>Ένα πολιτικό
```
NEW:
```
<div style="clear: both; text-align: center;"><span face="Arial, sans-serif" style="color: #1f2937;"><i>Ένα πολιτικό
```
Evidence: Κείμενο μέσα σε div.separator (κανόνας διάταξης).

OLD:
```
Ενημέρωσε τους γερουσιαστές για τη γελοιότητα του νομοσχεδίου .
```
NEW:
```
Μίλησε όμως με τους γερουσιαστές και, στις 12 Φεβρουαρίου 1897, η Γερουσία ανέβαλε επ’ αόριστον τη συζήτηση. Το νομοσχέδιο δεν έγινε ποτέ νόμος.
```
Evidence: Wikipedia: "Waldo had talked to the senators previously … the Senate on February 12, 1897, postponed the bill indefinitely"; "never became law". Το άρθρο δεν έλεγε την κατάληξη.

OLD:
```
παραδείγματα «<strong>μαθηματικής παρεκτροπής</strong>» (mathematical crank) και
```
NEW:
```
παραδείγματα <strong>ψευδομαθηματικών</strong> και
```
Evidence: «crank» είναι ο άνθρωπος, όχι η παρεκτροπή· Wikipedia: Category:Pseudomathematics.

OLD:
```
λου</strong> .
```
NEW:
```
λου</strong>.
```
Evidence: Κενό πριν από τελεία.

OLD:
```
1.429 \) .
```
NEW:
```
1.429 \).
```
Evidence: Κενό πριν από τελεία.

OLD:
```
 σώματος .
```
NEW:
```
 σώματος.
```
Evidence: Κενό πριν από τελεία.

OLD:
```
τος</strong> .
```
NEW:
```
τος</strong>.
```
Evidence: Κενό πριν από τελεία.

OLD:
```
σω νόμου .
```
NEW:
```
σω νόμου.
```
Evidence: Κενό πριν από τελεία.

OLD:
```
εια</strong> .
```
NEW:
```
εια</strong>.
```
Evidence: Κενό πριν από τελεία.

OLD:
```
 εξουσία .
```
NEW:
```
 εξουσία.
```
Evidence: Κενό πριν από τελεία.

## 43 — Το γινόμενο του Wallis για το π/2: Η ιστορία του τ
OLD:
```
➗ Το π, χωρίς γεωμετρία ή λογισμό
```
NEW:
```
➗ Το π ως γινόμενο απλών κλασμάτων
```
Evidence: Αντιφάσκει με το παρακάτω «υπολόγισε συγκεκριμένα ολοκληρώματα».

OLD:
```
\[ \frac{\pi}{2} = \prod_{k=1}^{\infty} \left( \frac{2k}{2k-1} \cdot \frac{2k}{2k+1} \right) = \frac{2}{1} \cdot \frac{2}{3} \cdot \frac{4}{3} \cdot \frac{4}{5} \cdot \frac{6}{5} \cdot \frac{6}{7} \cdots \]
```
NEW:
```
\[ \begin{aligned} \frac{\pi}{2} &amp;= \prod_{k=1}^{\infty} \left( \frac{2k}{2k-1} \cdot \frac{2k}{2k+1} \right) \\ &amp;= \frac{2}{1} \cdot \frac{2}{3} \cdot \frac{4}{3} \cdot \frac{4}{5} \cdot \frac{6}{5} \cdot \frac{6}{7} \cdots \end{aligned} \]
```
Evidence: Διάταξη για 390 px, ίδιος τύπος.

OLD:
```
Επαληθεύσαμε αριθμητικά: υπολογίζοντας τα δύο πρώτα εκατομμύρια όρους του γινομένου, το αποτέλεσμα πλησιάζει το π/2 με ακρίβεια πέντε δεκαδικών ψηφίων. Το εντυπωσιακό είναι ότι ο τύπος χρησιμοποιεί αποκλειστικά απλά κλάσματα ζυγών και μονών αριθμών — καμία γεωμετρία κύκλου, κανένα ολοκλήρωμα.
```
NEW:
```
Η σύγκλιση είναι αργή: με δύο εκατομμύρια κλάσματα (k έως 1.000.000) το γινόμενο βγαίνει 1,5707959…, ενώ π/2 = 1,5707963… Το εντυπωσιακό είναι ότι στον τύπο εμφανίζονται μόνο απλά κλάσματα ζυγών και μονών αριθμών.
```
Evidence: numpy: K=10⁶ → 1.5707959340960602, π/2 − P = 3.93e-07· π/2 = 1.5707963267….

OLD:
```
Ήταν μόλις η <strong>δεύτερη φορά</strong> στην ιστορία που το π εκφραζόταν ως άπειρο γινόμενο — η πρώτη ανήκε στον Γάλλο μαθηματικό François Viète, το 1593.
```
NEW:
```
Είχε προηγηθεί, το 1593, ένα άλλο άπειρο γινόμενο για το π, του Γάλλου μαθηματικού François Viète.
```
Evidence: Το «μόλις δεύτερη φορά» δεν τεκμηριώνεται· Viète 1593 επιβεβαιωμένο.

OLD:
```
 Χαρακτηριστικά, ο ίδιος ο Wallis είχε γράψει ότι συνήθιζε να συνάγει γενικά θεωρήματα από πίνακες απλών περιπτώσεων, μέσω επαγωγής.
```
NEW:
```

```
Evidence: Έμμεσο παράθεμα του Wallis χωρίς πηγή (αναζήτηση: MacTutor, Wikipedia John Wallis, Wallis product).

OLD:
```
👦 Ο έφηβος Newton το διάβασε
```
NEW:
```
👦 Ο νεαρός Newton το διάβασε
```
Evidence: Το άρθρο λέει 22 ετών, δηλαδή όχι έφηβος.

OLD:
```
Το 1665, σε ηλικία 22 ετών, ο Newton μελέτησε
```
NEW:
```
Τον χειμώνα του 1664–1665, σε ηλικία 22 ετών, ο Newton μελέτησε
```
Evidence: Newton, υπόμνημα 4/7/1699: "made these annotations out of Schooten & Wallis in winter between the years 1664 & 1665 – At which time I found the method of infinite series" https://newtonproject.ox.ac.uk/view/texts/normalized/THEM00174

OLD:
```
Το ίδιο αντίτυπο του βιβλίου, με τα χειρόγραφα σχόλια του νεαρού Newton στο περιθώριο, σώζεται μέχρι σήμερα.
```
NEW:
```
Οι σημειώσεις που κράτησε τότε από τον Wallis σώζονται σε σημειωματάριό του· το βιβλίο, όπως έγραψε ο ίδιος, το είχε δανειστεί.
```
Evidence: Ίδια πηγή: "In one of Sir I. N.s paper books near some annotations of Dr Wallis's Arithmetica Infinitorum"; "& borrowed Wallis's works". Δεν πρόκειται για αντίτυπο με σχόλια στο περιθώριο.

## 44 — Αν κάθε ψηφίο του π είχε το μισό πλάτος του προηγο
OLD:
```
Αυτή ακριβώς τη σκέψη απεικονίζει η κάρτα.
```
NEW:
```
Αυτή τη σκέψη απεικονίζει η κάρτα (στο σχέδιο τα ψηφία μικραίνουν πιο αργά, ώστε να διαβάζονται).
```
Evidence: Στην εικόνα διακρίνονται πάνω από 20 ψηφία· με υποδιπλασιασμό το 20ό θα είχε πλάτος 1/2¹⁹ = 1/524288 του πρώτου.

OLD:
```
χωρίς ποτέ να επαναλαμβάνεται</strong>
```
NEW:
```
χωρίς ποτέ να γίνεται περιοδικός</strong>
```
Evidence: Τα ψηφία/ομάδες επαναλαμβάνονται (π.χ. 3.14159: το 1 δύο φορές)· άρρητος = μη περιοδικός.

OLD:
```
\[ W_{total} = W + \frac{1}{2}W + \frac{1}{4}W + \frac{1}{8}W + \dots = \frac{W}{1-\frac{1}{2}} = 2W \]
```
NEW:
```
\[ \begin{aligned} W_{\text{ολ}} &amp;= W + \tfrac{1}{2}W + \tfrac{1}{4}W + \tfrac{1}{8}W + \cdots \\ &amp;= \frac{W}{1-\frac{1}{2}} = 2W \end{aligned} \]
```
Evidence: Διάταξη για 390 px, ίδιο αποτέλεσμα W/(1−1/2)=2W.

OLD:
```
μετά από μερικά ψηφία το μέγεθός τους θα γινόταν μικρότερο κι από άτομο
```
NEW:
```
μετά από μερικές δεκάδες ψηφία το πλάτος τους θα γινόταν μικρότερο κι από άτομο
```
Evidence: python: για πρώτο ψηφίο πλάτους 1 cm, κάτω από 10⁻¹⁰ m στο 28ο ψηφίο.

## 45 — Η προσέγγιση (1 + 1/π)^(π+1) ≈ π: Πόσο κοντά φτάνε
OLD:
```
Dark IMAX cinema with audience, huge screen displaying glowing formula (1 + 1 over pi) to the pi+1 approx equal to pi.  Ελληνικά: Σκοτεινή αίθουσα IMAX με θεατές, τεράστια οθόνη που δείχνει με φωτεινά γράμματα τον τύπο (1 + 1/π)^{π+1} ≈ π.
```
NEW:
```
Κινηματογραφική οθόνη με τον τύπο (1 + 1/π)^(π+1) ≈ π
```
Evidence: Alt: αγγλικά υπολείμματα.

OLD:
```
Αν κάνουμε το έλεγχο αριθμητικά:
```
NEW:
```
Αν κάνουμε τον έλεγχο αριθμητικά:
```
Evidence: Γραμματική· (1+1/π)^(π+1) = 3.140968878…, διαφορά 0.00062377, 0.01986 %.

OLD:
```
η ίδια συνάρτηση f(x) = (1+1/x)^x είναι αυτή που, καθώς το x τείνει στο άπειρο, ορίζει τη σταθερά <strong>e</strong>
```
NEW:
```
η συγγενική συνάρτηση g(x) = (1+1/x)^x, όπως και η ίδια η f, τείνει στη σταθερά <strong>e</strong> όταν το x τείνει στο άπειρο
```
Evidence: Η f ορίστηκε παραπάνω με εκθέτη x+1, όχι x· f(x)=g(x)(1+1/x) → e.

OLD:
```
προκύπτουν από συστηματική αναζήτηση συναρτήσεων που, τυχαία, δίνουν τιμές
```
NEW:
```
είναι απλώς παραστάσεις που, τυχαία, δίνουν τιμές
```
Evidence: Ο ισχυρισμός για «συστηματική αναζήτηση» δεν τεκμηριώνεται.

## 46 — Η ταυτότητα του Euler e^(iπ) = −1 και το σχόλιο το
OLD:
```
Portrait of Leonhard Euler with white wig and dark blue coat with gold embroidery, navy background with golden mathematical patterns, glowing golden formula e^{iπ}+1=0 at bottom.  Ελληνικά: Πορτρέτο του Leonhard Euler με λευκή περούκα και σκούρο μπλε παλτό με χρυσό κέντημα, βαθύ μπλε φόντο με χρυσά μαθηματικά μοτίβα, φωτεινή χρυσή φόρμουλα e^{iπ}+1=0 στο κάτω μέρος.
```
NEW:
```
Πορτρέτο του Leonhard Euler με την ταυτότητα e^(iπ) + 1 = 0
```
Evidence: Alt: αγγλικά υπολείμματα.

OLD:
```
<h2 style="font-size: 24px; margin: 0px 0px 20px;"><div class="separator"
```
NEW:
```
<div style="margin: 0px 0px 20px;"><div class="separator"
```
Evidence: Κενή επικεφαλίδα h2 γύρω από εικόνα.

OLD:
```
</div></h2>
```
NEW:
```
</div></div>
```
Evidence: Κλείσιμο του προηγούμενου.

OLD:
```
\[ e = 2{,}71828\ldots \qquad i = \sqrt{-1} \qquad \pi = 3{,}14159\ldots \]
```
NEW:
```
\[ \begin{gathered} e = 2{,}71828\ldots \\ i = \sqrt{-1} \\ \pi = 3{,}14159\ldots \end{gathered} \]
```
Evidence: Διάταξη για 390 px· e=2.71828182…, π=3.14159265….

## 47 — Η φράση «How I want a drink…»: 15 ψηφία του π από 
OLD:
```
Ο <strong>Isaac Asimov</strong> πρότεινε αυτή τη μνημονική φράση (στα αγγλικά) για τον διάσημο αριθμό π:
```
NEW:
```
Αυτή η μνημονική φράση (στα αγγλικά) για τον αριθμό π αποδίδεται στον Βρετανό φυσικό και αστρονόμο <strong>Sir James Jeans</strong>. Στο διαδίκτυο κυκλοφορεί συχνά με το όνομα του Isaac Asimov, χωρίς τεκμηρίωση:
```
Evidence: MathWorld (Pi Wordplay): "originally due to Sir James Jeans (Gardner 1966, p. 92; Castellanos 1988, p. 152; Eves 1990, p. 122…)" https://mathworld.wolfram.com/PiWordplay.html · Hawkesworth, Amer. Math. Monthly 38 (1931) 158: "The following mnemonic for π is due to Sir James Hopwood Jeans" (παρατίθεται στη Wikipedia Piphilology). Για Asimov δεν υπάρχει πηγή (Talk:Piphilology).

OLD:
```
Δεν είναι σύμπτωση ότι η φράση αναφέρεται σε «βαριές διαλέξεις κβαντικής μηχανικής» — ο Asimov ήταν διάσημος βιοχημικός και συγγραφέας επιστημονικής φαντασίας, γνωστός για το χιούμορ του πάνω σε επιστημονικά θέματα.
```
NEW:
```
Η φράση είχε δημοσιευτεί ήδη το 1931 στο <em>American Mathematical Monthly</em>, με απόδοση στον Jeans και με τη λέξη «chapters» αντί για «lectures». Και οι δύο λέξεις έχουν οκτώ γράμματα, οπότε τα ψηφία δεν αλλάζουν.
```
Evidence: MathWorld (Pi Wordplay): "originally due to Sir James Jeans (Gardner 1966, p. 92; Castellanos 1988, p. 152; Eves 1990, p. 122…)" https://mathworld.wolfram.com/PiWordplay.html · Hawkesworth, Amer. Math. Monthly 38 (1931) 158: "The following mnemonic for π is due to Sir James Hopwood Jeans" (παρατίθεται στη Wikipedia Piphilology). Για Asimov δεν υπάρχει πηγή (Talk:Piphilology). Παραλλαγή 1931: "after the heavy chapters involving quantum mechanics"· len(chapters)=len(lectures)=8.

## 48 — Τα 16470 και 44899 στα ψηφία του π: Αριθμοί που βρ
OLD:
```
Πολύχρωμη spiral απεικόνιση των ψηφίων του π σε μαύρο φόντο, τύπου Martin Krzywinski. Κυκλική σπείρα από φωτεινές πολύχρωμες γραμμές που συνδέουν τα ψηφία του π, με τα ψηφία 0-9 γύρω από τον εξωτερικό κύκλο σε διαφορετικά χρώματα. Στο κέντρο μεγάλο φωτεινό χρυσό σύμβολο π με έντονο glow που κυριαρχεί στην εικόνα, χωρίς υπόμνημα χρωμάτων.
```
NEW:
```
Πολύχρωμη κυκλική απεικόνιση των ψηφίων του π με το σύμβολο π στο κέντρο
```
Evidence: Alt: υπόλειμμα image prompt.

OLD:
```
συμβαίνουν δύο ιδιαίτερα όμορφα και σπάνια φαινόμενα:
```
NEW:
```
εμφανίζονται δύο όμορφες συμπτώσεις. Αριθμούμε τις θέσεις από το πρώτο ψηφίο μετά την υποδιαστολή:
```
Evidence: OEIS A057680: "1, 16470, 44899, 79873884, 711939213, …"; "16470 is a term because the string … occurs starting at position 16470 (after the decimal point)". https://oeis.org/A057680 · mpmath: στις δεκαδικές θέσεις 16470–16474 και 44899–44903 υπάρχουν ακριβώς 16470 και 44899· κάτω από 120000 μόνοι τέτοιοι αριθμοί: 1, 16470, 44899.

OLD:
```
✨ Τα δύο coincidences
```
NEW:
```
✨ Οι δύο συμπτώσεις
```
Evidence: Αγγλικό υπόλειμμα.

OLD:
```
🔢 Self-locating strings
```
NEW:
```
🔢 Αυτοτοποθετούμενες ακολουθίες
```
Evidence: Αγγλικό υπόλειμμα.

OLD:
```
Είναι από τα πιο χαριτωμένα «τυχαία» μαθηματικά coincidences που έχουν ανακαλυφθεί μέσα στο π.
</p>
</div>
```
NEW:
```
Ο μόνος μικρότερος αριθμός με την ίδια ιδιότητα είναι το 1, που είναι το πρώτο δεκαδικό ψηφίο του π. Μετά το 44899, ο επόμενος είναι ο 79873884.
</p>
</div></div>
```
Evidence: OEIS A057680: "1, 16470, 44899, 79873884, 711939213, …"; "16470 is a term because the string … occurs starting at position 16470 (after the decimal point)". https://oeis.org/A057680 · mpmath: στις δεκαδικές θέσεις 16470–16474 και 44899–44903 υπάρχουν ακριβώς 16470 και 44899· κάτω από 120000 μόνοι τέτοιοι αριθμοί: 1, 16470, 44899. Επίσης Λείπει ένα κλείσιμο </div> στο τέλος (μετρητής ετικετών: 1 ανοιχτό div).

## 49 — Η σειρά του Ramanujan για το 1/π με τους αριθμούς 
OLD:
```
📐 Μια φόρμουλα «προφανής» μόνο για εκείνον
```
NEW:
```
📐 Μια φόρμουλα χωρίς απόδειξη
```
Evidence: Ο χαρακτηρισμός «προφανή» δεν τεκμηριώνεται. arXiv 2411.15803: "In 1914, Ramanujan provided a list of 17 formulae for π without proofs … In 1987, the Borwein brothers gave proofs of all of Ramanujan's π formulae" https://arxiv.org/pdf/2411.15803

OLD:
```
Υπάρχουν πολλές ιστορίες για το πώς ο <strong>Srinivasa Ramanujan</strong> αποκαλούσε αποτελέσματα «προφανή», ενώ κανείς άλλος δεν τα καταλάβαινε. Ένα παράδειγμα είναι η φόρμουλά του για τον υπολογισμό του π:
```
NEW:
```
Το 1914 ο <strong>Srinivasa Ramanujan</strong> δημοσίευσε 17 τύπους για το π χωρίς αποδείξεις. Πλήρεις αποδείξεις έδωσαν οι αδελφοί Borwein το 1987. Ο πιο γνωστός από τους τύπους αυτούς είναι:
```
Evidence: arXiv 2411.15803: "In 1914, Ramanujan provided a list of 17 formulae for π without proofs … In 1987, the Borwein brothers gave proofs of all of Ramanujan's π formulae" https://arxiv.org/pdf/2411.15803

OLD:
```
Ακόμα και ο πρώτος όρος δίνει μια πολύ ακριβή τιμή του π.
```
NEW:
```
Μόνο με τον πρώτο όρο (k = 0) βρίσκουμε π ≈ 3,14159273, δηλαδή έξι σωστά δεκαδικά ψηφία.
```
Evidence: mpmath: 1 όρος → 3.1415927300133056603, 2 όροι → 3.141592653589793878. Wikipedia Srinivasa Ramanujan: "correct to six decimal places".

OLD:
```
💭 Ιδέες που «ήρθαν» στα όνειρά του
```
NEW:
```
💭 Τα όνειρα και η θεά Namagiri
```
Evidence: https://en.wikipedia.org/wiki/Srinivasa_Ramanujan: "He credited his acumen to his family goddess, Namagiri Thayar … He looked to her for inspiration in his work and said he dreamed of blood drops … visions of scrolls of complex mathematical content unfolding before his eyes" (Kanigel 1991).

OLD:
```
Ο Ramanujan έλεγε ότι τέτοιες φόρμουλες του έρχονταν φυσικά. Δεν μπορούσε να εξηγήσει καθαρά πώς τις έβρισκε. Απλώς τις έγραφε καθώς εμφανίζονταν στα όνειρά του.
```
NEW:
```
Σύμφωνα με τους βιογράφους του, ο Ramanujan απέδιδε την έμπνευσή του στην οικογενειακή του θεά, τη Namagiri, και έλεγε ότι σε οράματα ξετυλίγονταν μπροστά του πάπυροι με μαθηματικά. Για τη συγκεκριμένη φόρμουλα δεν υπάρχει μαρτυρία ότι την είδε σε όνειρο.
```
Evidence: https://en.wikipedia.org/wiki/Srinivasa_Ramanujan: "He credited his acumen to his family goddess, Namagiri Thayar … He looked to her for inspiration in his work and said he dreamed of blood drops … visions of scrolls of complex mathematical content unfolding before his eyes" (Kanigel 1991). (Αναζήτηση για σύνδεση με τη σειρά του 1/π: κανένα αποτέλεσμα.)

OLD:
```
Για παράδειγμα, οι αριθμοί <b>9801</b>, <b>1103</b>,&nbsp;<strong>26390</strong>&nbsp;και <b>396</b>&nbsp;που εμφανίζονται μέσα στη φόρμουλα. Ο ίδιος το αντιμετώπιζε ως κάτι απόλυτα φυσικό, ενώ στους άλλους φαινόταν απίστευτο και εκπληκτικό.
```
NEW:
```
Οι αριθμοί <b>9801</b>, <b>1103</b>, <b>26390</b> και <b>396</b> μοιάζουν αυθαίρετοι, αλλά δεν είναι τυχαίοι: για παράδειγμα, 16 · 9801 = 396². Προκύπτουν από τη θεωρία των ελλειπτικών και των αρθρωτών (modular) συναρτήσεων.
```
Evidence: Η αρχική πρόταση ήταν ελλιπής (χωρίς ρήμα). Wikipedia: "16×9801 = 396²" (156816 = 396²)· Ramanujan 1914 «Modular Equations and Approximations to π».

## TITLE 34: Από τον ENIAC (1949) στα 314 τρισεκατομμύρια: Τα ρεκόρ υπολογισμού ψηφίων του π
## TITLE 35: Δύο σειρές του Ramanujan για το 10 − π² και το ln 2: Απόδειξη με τηλεσκοπικά αθροίσματα
## TITLE 36: Το άθροισμα των τριών πρώτων εξάδων ψηφίων του π και το 88419 που ξαναεμφανίζεται
## TITLE 37: Πώς ο Akira Haraguchi απήγγειλε από μνήμης 100.000 ψηφία του π το 2006
## TITLE 38: Ο Zu Chongzhi και το 355/113: Η προσέγγιση του π που έμεινε αξεπέραστη 900 χρόνια
## TITLE 39: Μια ιστορία που κρύβει 402 ψηφία του π: Το «Circle Digits» του Michael Keith
## TITLE 40: Γιατί το π είναι άρρητο και υπερβατικό: Οι αποδείξεις των Lambert και Lindemann
## TITLE 41: Το νομοσχέδιο της Ιντιάνα (1897) που οδηγούσε σε π = 3,2 και ο τετραγωνισμός του κύκλου
## TITLE 42: Πού είναι το λάθος στην «απόδειξη» ότι π = 3, με αφετηρία x = (π + 3)/2;
## TITLE 43: Το γινόμενο του Wallis για το π/2: Η ιστορία του τύπου και η επίδραση στον Newton
## TITLE 44: Αν κάθε ψηφίο του π είχε το μισό πλάτος του προηγούμενου, πόσο χώρο θα έπιαναν όλα;
## TITLE 45: Η προσέγγιση (1 + 1/π)^(π+1) ≈ π: Πόσο κοντά φτάνει και γιατί δεν είναι ισότητα
## TITLE 46: Η ταυτότητα του Euler e^(iπ) = −1 και το σχόλιο του Benjamin Peirce στους φοιτητές του
## TITLE 47: Η φράση «How I want a drink…»: 15 ψηφία του π από το πλήθος γραμμάτων κάθε λέξης
## TITLE 48: Τα 16470 και 44899 στα ψηφία του π: Αριθμοί που βρίσκονται στη θέση που δηλώνουν
## TITLE 49: Η σειρά του Ramanujan για το 1/π με τους αριθμούς 9801, 1103, 26390 και 396
## DUP pi1#36 pi2#33
KEEP pi1#36 (3663814780703062999) / DELETE pi2#33 (417336489862927830). Ίδιο θέμα (141592 + 653589 + 793238 = 1588419 → 88419)· το παλιό έχει λάθος («15 ψηφία μετά την υποδιαστολή»: το 88419 αρχίζει στη δεκαδική θέση 34), διπλογραμμένους τύπους και άσχετη διακοσμητική εικόνα.

## DUP pi1#42 pi3#39
KEEP pi1#42 (5182204990145657625) / DELETE pi3#39 (7448812833308927744). Το παλιό έχει μόνο εικόνα με την ίδια αλυσίδα εξισώσεων, χωρίς απάντηση.

## DUP pi1#38 pi3#29
KEEP pi1#38 (9048400658152343725) / DELETE pi3#29 (8318072511037044439). Το παλιό έχει δύο προτάσεις για τον Tsu Chung-chih, που περιλαμβάνονται στο νέο.

## DUP pi1#41 pi3#6
KEEP pi1#41 (5060384091513622489) / DELETE pi3#6 (2306620568154802611). Σύντομη περίληψη της ίδιας ιστορίας· το 67–0 και η κατάληξη στη Γερουσία μπήκαν στο #41.

## DUP pi1#41 pi3#35
KEEP pi1#41 (5060384091513622489) / DELETE pi3#35 (1768852868500106161). Όπως παραπάνω· δεν έχει κάτι δικό του στο κείμενο.

## DUP pi1#43 pi2#14
KEEP pi1#43 (771454487956886213) / DELETE pi2#14 (3085262305486981215). Ο ίδιος τύπος με γενικόλογο κείμενο, χωρίς απόδειξη ή στοιχεία που λείπουν από τα #43 και #27.

## IMG 36: Λάθος μαθηματικά στην εικόνα. Γράφει 502884 + 716939 + 375105 = 1588419, αλλά το άθροισμα αυτό είναι 1594928. Πρέπει να δείχνει 141592 + 653589 + 793238 = 1588419 (και οι ετικέτες στο «ποτάμι» να είναι 141592, 653589, 793238). Η σειρά ψηφίων πάνω αριστερά είναι σωστή. Αντικατάσταση ή αφαίρεση.

## IMG 37: Τα ψηφία δίπλα στο κεφάλι γράφουν 3.14159833… (σωστό: 3.14159265…) και οι υπόλοιπες σπείρες είναι ψευδοψηφία. Επιπλέον είναι φανταστικό πορτρέτο υπαρκτού προσώπου. Προτείνεται αντικατάσταση ή αφαίρεση.

## IMG 41: Η πρώτη εικόνα γράφει «PROPOSED BUDGET BILL – SECTION IV: FINANCIAL ALLOCATIONS» και «32,7» σε κύκλο. Δεν ήταν προϋπολογισμός και δεν υπήρχε τιμή 32,7 (παρανόηση των ξεχωριστών αριθμών 32 και 7). Αντικατάσταση ή αφαίρεση· οι άλλες δύο εικόνες (σχήμα κύκλου, γελοιογραφία 1897) είναι σωστές και αρκούν.

## IMG 47: Η εικόνα δείχνει τον Isaac Asimov, αλλά η φράση αποδίδεται στον James Jeans. Τα ψηφία της (3.14159265358979 και τα τμήματα 265358979323846, 2643383279) είναι σωστά τμήματα του π, όχι όμως συνεχόμενη σειρά. Χρειάζεται άλλη εικόνα (π.χ. η φράση με το πλήθος γραμμάτων κάτω από κάθε λέξη) ή αφαίρεση.

## IMG 48: Στον εξωτερικό κύκλο υπάρχουν 12 ετικέτες, 0 1 2 3 3 4 5 6 7 8 9 9: το 3 και το 9 είναι διπλά. Πρέπει να υπάρχουν δέκα, 0–9 από μία φορά. Διακοσμητική εικόνα· αντικατάσταση αν είναι εύκολη.

## IMG 44: Η κάρτα γράφει «Each digit is half as wide as the previous one», αλλά τα ψηφία μικραίνουν πολύ πιο αργά (διακρίνονται πάνω από 20). Το κείμενο διορθώθηκε με παρένθεση· προαιρετική αντικατάσταση.

## UNVERIFIED
- 34: ότι ο ENIAC χρησιμοποίησε ειδικά τον τύπο του Machin. Ο τύπος είναι σωστός και η πληροφορία πιθανή· το άρθρο του Reitwiesner (ams.org) επιστρέφει 403, η Wikipedia (Chronology, ENIAC) και το MacTutor δεν το αναφέρουν ρητά. Δεν άλλαξα την απόδοση.
- 35: ότι το Σ 1/(k³(k+1)³) = 10 − π² είναι του Ramanujan. Έψαξα Berndt Notebooks I (OCR, κεφ. 2 και 9), MathWorld Pi Formulas και τρεις αναζητήσεις· δεν βρέθηκε. Το άρθρο λέει ήδη «αποδίδονται». Η σειρά του ln 2 επιβεβαιώθηκε.
- 39: το πλήρες κείμενο του «Circle Digits» είναι πίσω από συνδρομή (Springer)· τους κανόνες τους έλεγξα υπολογιστικά στα πρώτα 163 ψηφία, το σύνολο 402 το επιβεβαιώνει ο ίδιος ο Keith (Springer 10.1007/978-1-4757-4217-6_69).

## NOTES
- 34: Το ρεκόρ ισχύει ακόμη: Guinness «314,000,000,000,000 digits … 18 November 2025 … 110 days» και η λίστα του y-cruncher (με εγγραφές ως 25/10/2026) έχει κορυφή τα 314 τρισ. Το URL της Guinness με «340-trillionth» (6/2026) είναι τυπογραφικό: το κείμενο λέει 314. Ο πίνακας, οι 13 συνεχόμενες θέσεις, 384 πυρήνες, 1,5 TB, 40×61,44 TB ≈ 2,46 PB ελέγχθηκαν. Η κανονικότητα του π παραμένει ανοιχτή (MathWorld Normal Number, 22/12/2026).
- 40: Ο τίτλος «121 χρόνια» στηριζόταν στο 1761 (ονομαστικό έτος τόμου)· άλλαξε. Η σελίδα στην εικόνα έχει ορθογραφικό λάθος «TRASSCENDENTES» και υποσημείωση «Lu en 1767», άρα συμφωνεί ότι το 1761 δεν είναι η πραγματική χρονολογία.
- 42: Ο συλλογισμός και η απάντηση είναι σωστά (3−x = −(π−x))· καμία διόρθωση.
- 43/27: Κρατάμε και τα δύο: το #27 έχει πίνακα και απόδειξη, το #43 ιστορία. Το #27 (άλλη ομάδα) γράφει ότι ο Wallis δημοσίευσε το 1655· ο τύπος δημοσιεύτηκε το 1656 (MacTutor, Wikipedia). Το pi2#30 έχει δική του ιδέα απόδειξης με το sin x του Euler.
- 45/33: Η ίδια προσέγγιση υπάρχει στο #33 μαζί με μία για το e. Το #45 έχει δική του συζήτηση για τη συνάρτηση f· μένουν και τα δύο.
- 48: Το pi5#15 παρουσιάζει τον επόμενο αριθμό, 79873884· μπορεί να συνδεθεί.
- 49/28: Ο ίδιος τύπος, αλλά διαφορετικό περιεχόμενο (#28: μετατροπή από διπλά παραγοντικά)· μένουν και τα δύο. Το #28 (άλλη ομάδα) γράφει «περίπου οκτώ σωστά δεκαδικά» για τον πρώτο όρο· είναι έξι (3,14159273…).
- 37: Παλιότερο άρθρο pi6#43 λέει ότι ο Lu Chao κατέχει το ρεκόρ· από το 2015 είναι ο Rajveer Meena (70.000).


## DESC
- 34: Τα ρεκόρ υπολογισμού ψηφίων του π, από τα 2.037 ψηφία του ENIAC το 1949 έως τα 314 τρισεκατομμύρια του 2025, και ο αλγόριθμος Chudnovsky.
- 35: Αποδεικνύουμε με απλά κλάσματα και τηλεσκοπικά αθροίσματα δύο σειρές που αποδίδονται στον Ramanujan και δίνουν το 10 − π² και το ln 2.
- 36: Οι τρεις πρώτες εξάδες δεκαδικών ψηφίων του π έχουν άθροισμα 1588419 και τα ψηφία 88419 εμφανίζονται λίγο παρακάτω στο ίδιο το π.
- 37: Ο Ιάπωνας Akira Haraguchi απήγγειλε 83.431 ψηφία του π το 2005 και 100.000 το 2006, μετατρέποντας τα ψηφία σε ιστορίες.
- 38: Ο Κινέζος αστρονόμος Zu Chongzhi έδωσε τον 5ο αιώνα την προσέγγιση 355/113 και τα όρια 3,1415926 και 3,1415927 για το π.
- 39: Το 1986 ο Michael Keith δημοσίευσε μια ιστορία όπου τα μήκη των λέξεων και τα σημεία στίξης δίνουν 402 ψηφία του π.
- 40: Ο Lambert απέδειξε ότι το π είναι άρρητο και ο Lindemann το 1882 ότι είναι υπερβατικό, άρα ο τετραγωνισμός του κύκλου είναι αδύνατος.
- 41: Το 1897 η Βουλή της Ιντιάνα ψήφισε νομοσχέδιο με λανθασμένο τετραγωνισμό του κύκλου, από το οποίο προκύπτει π = 3,2.
- 42: Μια αλυσίδα αλγεβρικών βημάτων καταλήγει στο π = 3. Βρείτε σε ποιο βήμα κρύβεται το λάθος και δείτε την εξήγηση.
- 43: Ο John Wallis δημοσίευσε το 1656 ένα άπειρο γινόμενο απλών κλασμάτων για το π/2, που επηρέασε τον νεαρό Newton.
- 44: Αν κάθε ψηφίο του π έχει το μισό πλάτος του προηγούμενου, η γεωμετρική πρόοδος δείχνει πόσο χώρο πιάνουν όλα μαζί.
- 45: Η παράσταση (1 + 1/π)^(π+1) ισούται με 3,140968… και διαφέρει από το π μόνο κατά 0,0006. Πρόκειται για αριθμητική σύμπτωση.
- 46: Η ταυτότητα του Euler e^(iπ) = −1 συνδέει τους αριθμούς e, i και π, και ο Benjamin Peirce τη χαρακτήρισε απολύτως παράδοξη.
- 47: Μια αγγλική μνημονική φράση που αποδίδεται στον James Jeans δίνει 15 ψηφία του π, αν μετρήσουμε τα γράμματα κάθε λέξης.
- 48: Στο δεκαδικό ανάπτυγμα του π τα ψηφία 16470 και 44899 ξεκινούν ακριβώς στις θέσεις 16.470 και 44.899 μετά την υποδιαστολή.
- 49: Η σειρά του Ramanujan για το 1/π προσθέτει περίπου οκτώ σωστά ψηφία σε κάθε όρο και αποδείχθηκε πλήρως το 1987.
