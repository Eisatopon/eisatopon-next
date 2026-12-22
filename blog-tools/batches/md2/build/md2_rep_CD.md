# md2 — ομάδα CD (posts 25–49) — έλεγχος γεγονότων

## 28 — Ασάφεια χρωμάτων σε σχέση με την εκφώνηση
OLD:
```
Ποιο κλάσμα του εσωτερικού του μεγάλου κύκλου είναι σκιασμένο;
```
NEW:
```
Στο σχήμα οι δύο κίτρινοι κύκλοι παίζουν τον ρόλο των λευκών κύκλων, ενώ ο γαλάζιος και οι τρεις κόκκινοι είναι οι σκιασμένοι. Ποιο κλάσμα του εσωτερικού του μεγάλου κύκλου είναι σκιασμένο;
```
Evidence: Πρωτότυπο: 2023 AMC 8 Problem 12 («The figure below shows a large white circle with a number of smaller white and shaded circles in its interior», AoPS wiki/Think Academy μέσω WebSearch, απάντηση (B) 11/36). Στην εικόνα του post (md2i/28_00.jpg) δεν υπάρχει κανένας λευκός εσωτερικός κύκλος (κίτρινοι, γαλάζιος, κόκκινοι). md2CD_math.py: «28 11/36» = (4π−2π+3·π/4)/9π, δηλαδή οι κίτρινοι αφαιρούνται. Αν κάποιος θεωρήσει και τους κίτρινους «σκιασμένους» βγαίνει (4π+3π/4)/9π = 19/36 = επιλογή (D) — άρα η τωρινή διατύπωση οδηγεί σε δύο διαφορετικές επιλογές.

## 32 — Λάθος όριο αθροίσματος (γνωστό σφάλμα του CMO 2006)
OLD:
```
$$f(2006,1)+f(2006,4)+f(2006,7)+⋯+f(2006,1003).$$
```
NEW:
```
$$f(2006,1)+f(2006,4)+f(2006,7)+\cdots+f(2006,1000)+f(2006,1003)+\cdots+f(2006,4012).$$
```
Evidence: Πρόβλημα 1 της Canadian MO 2006. Οι επίσημες λύσεις της CMS (w7.cms.math.ca/Competitions/CMO/archive/sol2006.pdf, απόσπασμα μέσω WebSearch): «Unfortunately, there was an error in the statement of this problem. It was intended that the sum should continue to f(2006, 4012).» md2CD_math2.py: «32 sum k=1..1003 == 3^2005? False digits 784 | sum k=1..4012 == 3^2005? True» — με το όριο 1003 το άθροισμα είναι ένας άκομψος αριθμός 784 ψηφίων, με το 4012 είναι 3^2005. Επίσης f(3,4)=6, f(3,6)=1, f(3,7)=0 επιβεβαιώθηκαν («32 f(3,4..7) 6 1 0»). Το «⋯» (Unicode μέσα σε math) γίνεται \cdots.

## 33 — Κοινό του διαγωνισμού
OLD:
```
που απευθύνεται κυρίως σε μαθητές λυκείου
```
NEW:
```
που απευθύνεται σε μαθητές γυμνασίου και λυκείου
```
Evidence: internationalmathbowl.com (curl, 200): «The International Math Bowl is an online, global, team-based math competition for middle and high school students (but younger participants and solo competitors are also encouraged to join).» Τα υπόλοιπα (60 λεπτά, 25 ερωτήσεις, top 32, buzzer-style, «no entry fee») επιβεβαιώθηκαν στην ίδια σελίδα.

## 34 — Ελληνικές λέξεις μέσα στα μαθηματικά
OLD:
```
<mn>3 ισχύει:</mn></mrow></semantics></math></span></span></p>
```
NEW:
```
<mn>3</mn></mrow></semantics></math></span></span> ισχύει:</p>
```
Evidence: Το «ισχύει:» βρίσκεται μέσα σε <mn> του MathML (κανόνας: όχι ελληνικά μέσα σε math). Μαθηματικά σωστό: md2CD_math2.py «34 3» (περίοδος 6: 2, 3, 3/2, 1/2, 1/3, 2/3), απάντηση (E) 3 — το post δεν δίνει απάντηση.

## 36 — Κομμένο HTML (ημιτελές katex-html στο τέλος του post)
OLD:
```
<span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="mfrac"><span class="vlist-t vlist-t2"><span class="vlist-r">
</article>
```
NEW:
```
</span></span>
</article>
```
Evidence: Το post τελειώνει μέσα σε μισό katex-html με 6 ανοιχτά <span> χωρίς κλείσιμο (python: το content τελειώνει στο «<span class=\"vlist-r\">\n</article>»). Οι επιλογές διατηρούνται στο MathML/annotation (\textbf{(A) }14\frac{14}{23} … (E) 13\frac{13}{23}). Μαθηματικά: md2CD_math2.py «36 312/23 13/23» → n = 13 13/23, επιλογή (E).

## 39 — Υπόλοιπο AI (κουμπί chat.openai.com)
OLD:
```
<div style="text-align: center; margin: 15px;"><a href="https://chat.openai.com/?q=Λύσε το πρόβλημα: Eisatopon%20Math%20AI%20Challenges" target="_blank" style="background: #2196f3; color: white; padding: 10px 20px; border-radius: 20px; text-decoration: none; font-size: 14px; font-weight: bold;">🤖 AI Solution</a></div>
```
NEW:
```
</p>
```
Evidence: Σύνδεσμος προς chat.openai.com/?q=… (AI artifact, κατά το brief αφαιρείται). Το NEW κλείνει την <p> που μένει ανοιχτή. Μαθηματικά: md2CD_math2.py «39 {N: 81, k: 8}» (81 μπάλες ανά κουτί, 10·81−55·8 = 370, 81−80 = 1).

## 41 — Ελληνικά μέσα στα μαθηματικά (MathML χωρίς annotation)
OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">∣</mi><mn>8</mn><mo>−</mo><mi>x</mi><mi mathvariant="normal">∣</mi><mo>+</mo><mi>y</mi><mo>≤</mo><mn>10</mn><mspace width="1em"></mspace><mtext>και</mtext><mspace width="1em"></mspace><mn>3</mn><mi>y</mi><mo>−</mo><mi>x</mi><mo>≥</mo><mn>15</mn><mtext> </mtext><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span>
```
NEW:
```
<p style="text-align: center;">\( |8-x|+y\le 10 \) και \( 3y-x\ge 15 \).</p>
```
Evidence: Το «και» είναι μέσα στο MathML block (|8−x|+y≤10 και 3y−x≥15), χωρίς <annotation>. Το NEW το αντικαθιστά με LaTeX (ο τύπος διαβάστηκε από τα <mi>/<mn> του block και συμφωνεί με την εικόνα 41_00.jpg: «y ≥ x/3+5», «y ≤ 10−|x−8|»), με το «και» έξω από τα μαθηματικά. Μαθηματικά: md2CD_math3.py «41 vertices [(8, 10), (39/4, 33/4), (9/2, 13/2)]», «41 V 343*sqrt(10)*pi/120» = 343π/(12√10) → m+n+p = 343+12+10 = 365.

## 41 — Νεκρός εσωτερικός σύνδεσμος (404)
OLD:
```
href="https://www.eisatopon.gr/2012/03/blog-post_3582.html"
```
NEW:
```
href="https://www.eisatopon.gr/2026/11/blog-post_14.html"
```
Evidence: curl: 404 για 2012/03/blog-post_3582.html. Blogger feed (q=Δόρτσιος): «Στη μνήμη του Κώστα Δόρτσιου: του δασκάλου που ζωντάνευε τη Γεωμετρία» https://www.eisatopon.gr/2026/11/blog-post_14.html (200), με βιογραφικό («Γεννήθηκε … στον Άγιο Γεώργιο, το Τσούρχλι Γρεβενών»). Εναλλακτικά https://www.eisatopon.gr/2012/10/eisatopon.html «Συνεργασία eisatopon και Κωνσταντίνου Δόρτσιου» (200). Ο αρχικός στόχος υπάρχει στο Wayback (archive.org/wayback/available: snapshot 20250701112733) αλλά το web.archive.org δεν ήταν προσβάσιμο από εδώ για να δω το περιεχόμενό του. Αν δεν γίνει αντικατάσταση: αφαίρεση του <a>, κρατώντας το κείμενο «κ. Κ. Δόρτσιου».

## 42 — Αγγλικό κείμενο σε ελληνικό blog
OLD:
```
Here you can find all the past exams from the <b>
```
NEW:
```
Εδώ θα βρείτε όλα τα θέματα προηγούμενων ετών του <b>
```
Evidence: Το εισαγωγικό κείμενο είναι στα αγγλικά. Μαζί με το επόμενο OLD.

## 42 — Αγγλικό κείμενο (συνέχεια)
OLD:
```
</a></b>. Browse materials from 2006 through 2025 and explore the history of the contest year by year.
```
NEW:
```
</a></b> (Μαθηματικός Διαγωνισμός του Πανεπιστημίου του Χιούστον). Υπάρχει υλικό από το 2006 έως το 2026 (το 2007 δεν υπάρχει στο αρχείο του διαγωνισμού).
```
Evidence: mathcontest.uh.edu/previous.html (curl, 200): η λίστα αρχίζει με «2026 Contest Exams | 2026 List of Winners | 2026 Contest Result Slides» και τελειώνει με «2006 Contest Results, | 2006 Contest Exams»· δεν υπάρχει 2007· για το 2010 μόνο «2010 Contest Results». Όλα τα 23 links του post: 200.

## 42 — Λείπει το 2026
OLD:
```
<a href="https://mathcontest.uh.edu/Exams2025/index.html">
```
NEW:
```
<a href="https://mathcontest.uh.edu/Exams2026/index.html">2026 Contest Exams</a><br /><a href="https://mathcontest.uh.edu/Exams2025/index.html">
```
Evidence: previous.html: «Exams2026/index.html | 2026 Contest Exams» (προστέθηκε μετά τη δημοσίευση του post).

## 43 — Σχετικός χρόνος «χθες»
OLD:
```
Ολοκληρώθηκε χθες ο 
```
NEW:
```
Ολοκληρώθηκε στις 3 Αυγούστου 2025, στο Μπλαγκόεβγκραντ της Βουλγαρίας, ο 32ος 
```
Evidence: imc-math.org.uk/?year=2025: «The 32nd IMC competition … took place in Blagoevgrad, Bulgaria, 28 July - 3 August 2025.» (το post δημοσιεύτηκε 2025-08-04, άρα το «χθες» ήταν σωστό αλλά δεν διαβάζεται σωστά πια). Όλα τα αποτελέσματα των Ελλήνων επιβεβαιώθηκαν από IMC_2025_Results.pdf (βλ. σημειώσεις).

## 43 — Πρόβλημα 1: η ευθεία είναι υποσύνολο, όχι στοιχείο
OLD:
```
\(\ell_x \in \mathbb{R}^2\)
```
NEW:
```
\(\ell_x \subset \mathbb{R}^2\)
```
Evidence: IMC_2025_Day_1_Questions.pdf: «let ℓx ⊂ R2 denote the line tangent to the graph of P at the point (x, P (x))».

## 43 — Πρόβλημα 8: στροφή A^R, όχι \mathbb{R} (1/3)
OLD:
```
συμβολίζουμε με \( A^{\mathbb{R}} \)
```
NEW:
```
συμβολίζουμε με \( A^{\mathsf{R}} \)
```
Evidence: IMC_2025_Day_2_Questions.pdf (απόδοση σελίδας σε PNG): «denote by A^R its counter-clockwise 90° rotation» — ο εκθέτης είναι sans-serif R (το ίδιο κείμενο γράφει χωριστά M_n(ℝ) με blackboard). Με \mathbb{R} ο συμβολισμός μπερδεύεται με το σύνολο των πραγματικών.

## 43 — Πρόβλημα 8 (2/3)
OLD:
```
\end{bmatrix}^{\mathbb{R}}
```
NEW:
```
\end{bmatrix}^{\mathsf{R}}
```
Evidence: Όπως παραπάνω.

## 43 — Πρόβλημα 8 (3/3)
OLD:
```
αν \( A = A^{\mathbb{R}} \)
```
NEW:
```
αν \( A = A^{\mathsf{R}} \)
```
Evidence: Όπως παραπάνω («Prove that if A = A^R then …»).

## 46 — Λάθος έτος έναρξης
OLD:
```
που διεξάγεται από το 1997.
```
NEW:
```
που διεξάγεται εδώ και δεκαετίες (το 2025 έγινε για 46η φορά)· το αρχείο θεμάτων του ξεκινά από το 1997.
```
Evidence: mathcomp.math.umd.edu (curl): «The 46th University of Maryland High School Math Competition will be held on the following days: Part I: Wednesday, October 22, 2025 … Part II: Wednesday, December 3, 2025» — 46η διοργάνωση το 2025 αποκλείει έναρξη το 1997. Το /past-contests/ τελειώνει με «1997 Part I: Problems Part II: Problems» (το 1997 είναι το παλαιότερο έτος του αρχείου).

## 46 — Μήνας Μέρους ΙΙ
OLD:
```
Μέρος ΙΙ (Νοέμβριος):
```
NEW:
```
Μέρος ΙΙ (Δεκέμβριος):
```
Evidence: mathcomp.math.umd.edu: «Part II: Wednesday, December 3, 2025» και για το 2026 «Part II: Wednesday, December 2, 2026».

## 46 — Κριτήριο πρόκρισης
OLD:
```
5 ερωτήσεις απόδειξης, για το κορυφαίο 15% του Μέρους Ι.
```
NEW:
```
5 ερωτήσεις απόδειξης, για όσους ξεπεράσουν το όριο πρόκρισης του Μέρους Ι (π.χ. το 2025 προκρίθηκαν 222 από 1184 μαθητές).
```
Evidence: /past-contests/: «In 2025 a total of 1184 students took Part I. … The cut-off for Part II was 96, and 222 students qualified for Part II.» (222/1184 ≈ 18,8%, όχι 15%· το FAQ λέει μόνο «High scorers on Part I will qualify to participate in Part II»). Οι 25 ερωτήσεις / 5 αποδείξεις επιβεβαιώνονται στο FAQ («Part I consists of 25 multiple choice questions, and Part II consists of 5 essay/proof problems»)· το «out of 150» του Μέρους Ι ταιριάζει με 25×6.

## 46 — Honorable Mention
OLD:
```
Οι 50 μαθητές με την υψηλότερη συνολική βαθμολογία λαμβάνουν
```
NEW:
```
Όσοι μαθητές ξεπεράσουν ένα όριο συνολικής βαθμολογίας (π.χ. 200 από 300 το 2025) λαμβάνουν
```
Evidence: /past-contests/ 2025: «A score of 200 (out of 300) or higher (on Part I and II combined) was needed to earn Honorable Mention.» Τα βραβεία των τριών πρώτων και ανά κομητεία επιβεβαιώνονται στο FAQ («The top three winners … the highest scorer in each county and in Baltimore City and in the District of Columbia will be awarded a prize of $100»).
## DEAD 35
«Η «φόρμουλα» του Γουάμ Σανγκ»: μετάφραση της σελίδας-αστείου «The Wam Sang Formula» του AoPS wiki (WebSearch: «The Wam Sang Formula is a formula regarding a person named Sam Wang … Owen Jiang then decided to write an article about it»). Δεν έχει μαθηματικό περιεχόμενο ούτε διαγωνιστικό θέμα. Ονομάζει έναν ιδιώτη ανήλικο μαθητή («μαθητής της 7ης τάξης») και το παρατσούκλι του, με μόνη πηγή μια σελίδα που έγραψαν χρήστες. Οι σύνδεσμοι του post είναι μόνο αναζητήσεις Google. Προτείνεται διαγραφή.

## TITLE 30: Ακολουθίες τύπου K σε πλέγμα 8 × 8 – Θέμα εξετάσεων Πεκίνου 2025
(ο τωρινός «K - Ακολουθίες σε πλέγμα  8 × 8» ξεκινά με μονό λατινικό γράμμα και έχει διπλό κενό)
## TITLE 42: Μαθηματικός Διαγωνισμός του Πανεπιστημίου του Χιούστον – Θέματα προηγούμενων ετών (2006–2026)
(ο τωρινός τίτλος είναι αγγλικός· το 2026 υπάρχει πλέον στο previous.html)
## TITLE 46: Θέματα του Διαγωνισμού Μαθηματικών του Πανεπιστημίου του Maryland (1997–2026)
(το /past-contests/ περιέχει πλέον «2026 Part I: Problems and Solutions» και το 2025· το 1997 είναι το πρώτο έτος του αρχείου, όχι η χρονιά έναρξης του διαγωνισμού)

## IMG 34
Η εικόνα 34_00 είναι μόνο ο τύπος (πίνακας κιμωλίας). Μεταγραφή για να μπει κάτω από την εικόνα (ο ίδιος τύπος υπάρχει και ως MathML στο κείμενο):
\[ a_n = \frac{a_{n-1}}{a_{n-2}} \]
## IMG 49
Η εικόνα 49_00 (φωτογραφία με πίνακα) γράφει τους τύπους του προβλήματος· μεταγραφή:
\[ P(x)=\left(1+x+x^2+\cdots+x^{17}\right)^2-x^{17},\qquad a_1+a_2+a_3+a_4+a_5=\frac{m}{n},\qquad m+n=? \]
(τα δεδομένα συμφωνούν με το κείμενο· md2CD_math3.py «49 count 34 first5 [1/19, 1/17, 2/19, 2/17, 3/19] 159/323» → m+n = 482, AIME 2004 I #13)

## UNVERIFIED
- #30 «2025 Beijing Exam»: WebSearch (κινέζικα, «2025 北京高考 数学 第21题 … K-数列») βρήκε μόνο ότι το 21ο θέμα των Πανελλαδικών Πεκίνου 2025 ήταν «创新题» για νέα έννοια (bjnews.com.cn, zizzs.com)· την επίσημη εκφώνηση δεν τη βρήκα για να τη συγκρίνω. Το ερώτημα 1 ελέγχθηκε: md2CD_math.py «30 second term from (3,3): [(6, 7), (7, 6)]». Το post δεν δίνει απαντήσεις.
- #38: Με την κύρια (principal) τετραγωνική ρίζα, η τετραπλή ρίζα έχει όρισμα −7,5° (md2CD_math2.py «38 principal 16th root (0.99144… − 0.13053…j) −7.5») και δεν γράφεται στη μορφή του post. Η μορφή (√a+√b+i√c−i√d)/e με c>d ισχύει μόνο αν πάρουμε όρισμα στο [0, 2π) (240° → 120° → 60° → 30° → 15°): «38 sol 6 2 6 2 4 arg 15.0 sum 32», δηλαδή (√6+√2+i√6−i√2)/4 και 2a+b+2c+d+e = 32 (A). Η απλούστερη μορφή είναι μοναδική (οι επόμενες έχουν e=8, 16). Δεν βρέθηκε η αρχική πηγή του προβλήματος (grep στα batches για «\sqrt{3}i» / «√3i»: 0). Προτείνεται μια φράση στο post, π.χ. «(με όρισμα στο [0, 2π))».
- #47 «2006 AMC 12»: η εκφώνηση και οι επιλογές συμφωνούν με την απάντηση (C) 8√1003 (md2CD_math3.py «47 … 8*sqrt(1003)» μετά από απλοποίηση: 8(√2−1)(√2+1)√1003). Δεν επιβεβαιώθηκε αν είναι η 12A ή η 12B (το AoPS δίνει 403 = μπλοκάρισμα bot).
- #25, #27, #36, #45: Δεν βρέθηκε η αρχική πηγή (μοιάζουν με παλιά AHSME). Οι λύσεις υπολογίστηκαν: #25 μία λύση (s,c)=(14,25), c>s → (E)· #27 R=(√5−1)/2, η παράσταση = 2 → (A)· #36 13 13/23 → (E)· #45 το ύψος του βάζου πρέπει να είναι μικρότερο από 7√5−3√5 = 4√5 ≈ 8,94, άρα μόνο το (A) 3√5.

## Σημειώσεις (χωρίς OLD/NEW)
- Επιβεβαιώσεις Putnam: #26 = 1996 B2 (kskedlaya.org/putnam-archive/1996.pdf: «B–2 Show that for every positive integer n, ((2n−1)/e)^{(2n−1)/2} < 1·3·5···(2n−1) < ((2n+1)/e)^{(2n+1)/2}»· αριθμητικός έλεγχος για n=1…50: True)· #31 = 1994 B3 («Find the set of all real numbers k with the following property: For any positive, differentiable function f that satisfies f′(x) > f(x) for all x, there is some number N such that f(x) > e^{kx} for all x > N.»)· #44 = 1989 A3 («Prove that if 11z^10 + 10iz^9 + 10iz − 11 = 0, then |z| = 1.»· nroots: max||z|−1| = 0). Οι αριθμοί/έτη είναι σωστά.
- #48 = 2025 AMC 8 Problem 21, σωστός αριθμός. Επίσημο κείμενο (poshenloh PDF amc8-2025-exam.pdf): «21. The Konigsberg School has assigned grades 1 through 7 to pods A through G, one grade per pod. … differing by 2 or more grade levels.» Ταιριάζει με τη μετάφραση. Brute force σε όλες τις 5040 αναθέσεις με τις ακμές της εικόνας: «48 {12}» → (A) 12.
- #29 = 2004 AIME II Problem 15 (WebSearch: randommath/poshenloh «2004 AIME II Problem 15», «Answer: 593»)· η προσομοίωση δίνει «29 below 942: 593».
- #49 = 2004 AIME I #13, απάντηση 482 (υπολογισμός πιο πάνω). #41: απάντηση 365. #40: «40 [125]» (15 = 12% του 125). #37: 40% («37 [2/5]»). #34: (E) 3.
- #43: Όλα τα στοιχεία των Ελλήνων ελέγχθηκαν με IMC_2025_Results.pdf (imc-math.org.uk/archive/results/2025/): βαθμοί και διακρίσεις ταυτίζονται για όλους τους 24 (π.χ. «Orestis Lignos Kapodistrian … 81 First Prize», «Georgios Vaos National Technical … 64 First Prize», «Anastasios Pastos … 60 First Prize», «Ioannis Galamatis … 54 Second Prize», «Georgios Soukaras University of Patras … 48 Second Prize», «Konstantinos Fotiadis … 47 Second Prize», Konstantopoulos 43 / Mavrikos 42 / Σουλδάτος 41 / Fotoglou 37 Third Prize, Gomatos 30 / Mamouzelos 30 / Oikonomidis 21 Honourable Mention, οι υπόλοιποι certificate). Σύνολα 3/3/4/3 σωστά. Βάσεις από το PDF: ελάχιστοι βαθμοί First 56, Second 44, Third 34 (το post γράφει «34 / 44 / 56»). Οι εκφωνήσεις 1–10 συμφωνούν με τα επίσημα Day 1/Day 2 Questions, εκτός από τα σημεία που διορθώνονται πιο πάνω. Ο σύνδεσμος mathematica.gr: 200.
- #33: το post δεν αναφέρει ημερομηνίες. Αν θέλετε να προστεθούν (internationalmathbowl.com): «Register before September 30», «Anytime from October 12 to October 18, 2025: Open Round», «December 7, 2025: Final Round». Το «οποιαδήποτε συνεχόμενη ώρα» δεν το γράφει ο ιστότοπος (γράφει «offered throughout the week»)· είναι μικρό.
- Επικολλημένο KaTeX MathML από ChatGPT (katex-mathml/katex-html, data-start/data-end) στα #25, #27, #28, #30, #34, #36, #38, #41, #44, #49: πρέπει να περάσουν από τον μετατροπέα KX. Μερικά blocks δεν έχουν <annotation> (25:1, 27:2, 28:1, 30:3, 34:3, 38:1, 41:2, 49:2). Στο #27 ο εκθέτης-πύργος R^{[R^{(R^2+R^{-1})}+R^{-1}]}+R^{-1} υπάρχει μόνο ως MathML: στο απλό κείμενο εμφανίζεται ως «R[R(R2+R−1)+R−1]+R−1».
- #39: το content δεν έχει τυλιχτεί σε <article> όπως τα άλλα posts.
- #41: η εικόνα 41_01 είναι λογότυπο «EisatoponAI» (διακοσμητικό). Ο σύνδεσμος Drive (λύση) και το GeoGebra: 200.
- #29, #30, #35: σύνδεσμοι «google.com/search?…&bbid=…» (αναζητήσεις Google, όχι πηγές). Ας γίνουν απλό κείμενο ή σύνδεσμοι στην πραγματική πηγή.
- DUP: grep σε όλα τα batches (686 φάκελοι) για τα χαρακτηριστικά δεδομένα κάθε προβλήματος (25s+26c / βόδια, f(2006, 942, 11z^{10}, 2006π, K[öo]nigsberg, x^{17}, e^{kx}, 370 μπάλες, 12% του, 3y−x, a_{2006}, \sqrt{20}+\sqrt{5}, K-ακολουθ, Wam Sang, mathcontest.uh.edu, mathcomp.math.umd.edu, International Math Bowl). Οι εμφανίσεις που βρέθηκαν είναι άσχετα posts (π.χ. c43 «(f(2006))²⁰⁰⁵», mo1 Königsberg = γέφυρες του Euler, mo8/lt1 Mathematics and Youth). Καμία διπλοεγγραφή μέσα στην ομάδα CD ή με την ομάδα AB.

## DESC
- 25: Με 1000 δολάρια αγοράζονται βόδια προς 25 και αγελάδες προς 26 δολάρια: πόσες λύσεις έχει η εξίσωση 25s + 26c = 1000 σε θετικούς ακεραίους;
- 26: Putnam 1996 B2: να αποδειχθεί ότι το γινόμενο 1·3·5···(2n−1) βρίσκεται ανάμεσα σε δύο εκθετικές παραστάσεις με βάση (2n∓1)/e.
- 27: Ένα τμήμα χωρίζεται κατά τη χρυσή τομή με λόγο R· να υπολογιστεί μια παράσταση με εκθέτες του R, με πέντε επιλογές.
- 28: Μέσα σε μεγάλο κύκλο υπάρχουν μικρότεροι λευκοί και σκιασμένοι κύκλοι σε τετραγωνισμένο πλέγμα: ποιο κλάσμα του κύκλου είναι σκιασμένο;
- 29: Ταινία 1024×1 διπλώνεται δέκα φορές από δεξιά προς τα αριστερά: πόσα τετράγωνα βρίσκονται κάτω από το αρχικό 942ο; Θέμα AIME 2004.
- 30: Ακολουθίες σημείων στο πλέγμα 8×8 με βήματα (3,4) ή (4,3): τρία ερωτήματα από τις εξετάσεις του Πεκίνου του 2025.
- 31: Putnam 1994 B3: για ποιους πραγματικούς k κάθε θετική συνάρτηση με f′(x) > f(x) ξεπερνά τελικά την e^{kx};
- 32: Με πόσους τρόπους μοιράζονται k καραμέλες σε n παιδιά, όταν κάθε παιδί παίρνει το πολύ δύο; Άθροισμα τιμών f(2006,k), από το CMO 2006.
- 33: Το International Math Bowl: δωρεάν διαδικτυακός ομαδικός διαγωνισμός με ανοιχτό γύρο 25 ερωτήσεων και τελικό buzzer για τις 32 καλύτερες ομάδες.
- 34: Ακολουθία με a₁ = 2, a₂ = 3 και aₙ = aₙ₋₁/aₙ₋₂: ποια είναι η τιμή του a₂₀₀₆; Πρόβλημα πολλαπλής επιλογής.
- 35: Η ιστορία πίσω από το σχολικό αστείο «Wam Sang», που προέκυψε από την αντιστροφή των αρχικών ενός μαθητή σε πρόβλημα διαγωνισμού.
- 36: Ένα ρολόι χάνει 2½ λεπτά την ημέρα: πόση διόρθωση χρειάζεται όταν δείχνει 9 π.μ. στις 21 Μαρτίου, αν ρυθμίστηκε στις 15 Μαρτίου;
- 37: Δύο οπωρώνες με 65% και 45% μηλιές, και 53% συνολικά: τι ποσοστό των δέντρων βρίσκεται στον πρώτο οπωρώνα;
- 38: Η τετραπλή τετραγωνική ρίζα του (−1 − √3 i)/2 γράφεται στη μορφή (√a + √b + i√c − i√d)/e: να βρεθεί το 2a + b + 2c + d + e.
- 39: Δέκα κουτιά με ίσο αριθμό μπαλών, πωλήσεις x, 2x, …, 10x και 370 μπάλες που απέμειναν: πόσες μπάλες είχε αρχικά κάθε κουτί;
- 40: Να βρεθεί ο τριψήφιος abc για τον οποίο ο διψήφιος ac είναι ίσος με το 12% του abc.
- 41: Η τριγωνική περιοχή |8 − x| + y ≤ 10, 3y − x ≥ 15 περιστρέφεται γύρω από την ευθεία 3y − x = 15: ο όγκος του στερεού, με λύση του Κ. Δόρτσιου.
- 42: Σύνδεσμοι στα θέματα και στα αποτελέσματα του Μαθηματικού Διαγωνισμού του Πανεπιστημίου του Χιούστον, ανά έτος από το 2006.
- 43: Τα αποτελέσματα των Ελλήνων φοιτητών στον 32ο IMC 2025 (Βουλγαρία) ανά πανεπιστήμιο και τα δέκα προβλήματα του διαγωνισμού στα ελληνικά.
- 44: Putnam 1989 A3: να αποδειχθεί ότι κάθε ρίζα της εξίσωσης 11z¹⁰ + 10iz⁹ + 10iz − 11 = 0 έχει μέτρο 1.
- 45: Δύο ράφια σε ύψη √20 + √5 και √45 + √80: ποιο από τα πέντε δοσμένα μήκη μπορεί να είναι το ύψος του βάζου ανάμεσά τους;
- 46: Ο Διαγωνισμός Μαθηματικών του Πανεπιστημίου του Maryland για μαθητές λυκείου: δομή σε δύο μέρη, βαθμολόγηση, διακρίσεις και αρχείο θεμάτων.
- 47: Ορθογώνιο με εμβαδόν 2006 και έλλειψη με εμβαδόν 2006π που περνά από τα A, C με εστίες τα B, D: πόση είναι η περίμετρος; Θέμα AMC 12 του 2006.
- 48: AMC 8 2025, πρόβλημα 21: οι τάξεις 1–7 τοποθετούνται σε συνδεδεμένα pods ώστε γειτονικές τάξεις να διαφέρουν τουλάχιστον κατά 2· βρείτε το C + E + F.
- 49: Οι 34 ρίζες του (1 + x + ⋯ + x¹⁷)² − x¹⁷ σε πολική μορφή: να βρεθεί το άθροισμα των πέντε μικρότερων ορισμάτων a₁, …, a₅.
