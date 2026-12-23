# md11 fact-check report — group CD (posts 25–49)

## 26 — Bold γραμμή
OLD:
```
στα σημεία $Α, Β$ και $D$
```
NEW:
```
στα σημεία $A, B$ και $D$
```
Evidence: The coordinates use Latin A, B elsewhere ("$ABCD$", "$D$"); in this OLD the letters are GREEK CAPITAL ALPHA/BETA (unicodedata check: [GREEK CAPITAL LETTER ALPHA, COMMA, SPACE, GREEK CAPITAL LETTER BETA]).

## 26 — Bold γραμμή
OLD:
```
Ποιο είναι το συνολικό μήκος του χοντρής γραμμής;
```
NEW:
```
Ποιο είναι το συνολικό μήκος της χοντρής γραμμής;
```
Evidence: Grammar: «μήκος» … «γραμμή» is feminine: «της χοντρής γραμμής».

## 26 — Bold γραμμή
OLD:
```
E) $55$ cm
```
NEW:
```
E) αδύνατο να προσδιοριστεί
```
Evidence: Official Canadian Math Kangaroo 2016 Grade 5-6 (arnos.gr/wp-content/uploads/2018/08/2016gr0506e.pdf), Q19: "The perimeter of the rectangle ABCD is 30 cm. Three other rectangles are placed so that their centres are at the points A, B, and D (see the figure). The sum of their perimeters is 20 cm. What is the total length of the thick line? (A) 50 cm (B) 45 cm (C) 40 cm (D) 35 cm (E) impossible to determine". Option E «55 cm» does not exist in the source. python md11CD_solve.py: "26 40.0" (= 30 − 20/4 + 3·20/4) → answer C) 40 cm, unaffected.

## 28 — Τρία πολυώνυμα
OLD:
```
$deg(p) ≤ deg(q) ≤ deg(r)$
```
NEW:
```
$\deg(p) \le \deg(q) \le \deg(r)$
```
Evidence: LaTeX: "deg" in math renders as italic d·e·g; \deg is the operator; \le instead of Unicode ≤. Math checked: sympy factor(1+…+x^5) = (x+1)(x^2-x+1)(x^2+x+1), values at 1: [2, 3, 1] → p(1)=q(1)=r(1)=6, statement consistent.

## 28 — Τρία πολυώνυμα
OLD:
```
Σημείωση: $deg(f)$ σημαίνει
```
NEW:
```
Σημείωση: $\deg(f)$ σημαίνει
```
Evidence: Same as above (\deg operator).

## 30 — BENJAMIN
OLD:
```
Ποια ψηφίο αντιστοιχεί σε $N$;
```
NEW:
```
Ποιο ψηφίο αντιστοιχεί στο $N$;
```
Evidence: Grammar «ψηφίο» is neuter → «Ποιο ψηφίο»; «αντιστοιχεί στο $N$». Math: python brute force over permutations of 1..7: "30 {5}" → N=5 (D).

## 30 — BENJAMIN
OLD:
```
KANGOUROU Math Competition 2016 (Ε΄ - Στ΄ Δημοτικού)
```
NEW:
```
KANGOUROU Math Competition 2016 (Α΄ - Β΄ Γυμνασίου)
```
Evidence: The problem is NOT in Kangaroo 2016 Ecolier (grade 5-6): Canadian Math Kangaroo 2016 Grade 5-6 PDF has no BENJAMIN problem (grep empty), while Grade 7-8 PDF (arnos.gr/wp-content/uploads/2018/08/2016gr0708e.pdf) Q12: "Each letter in the word BENJAMIN represents one of the digits 1, 2, 3, 4, 5, 6 or 7. Different letters represent different digits. The number BENJAMIN is odd and divisible by 3. Which digit corresponds to the letter N? (A) 1 (B) 2 (C) 3 (D) 5 (E) 7". Grade 7-8 = Α΄-Β΄ Γυμνασίου (Benjamin level).

## 32 — Εξαντλημένος Γιάννης
OLD:
```
θα είναι υποψήφιοι μόνο τα αγόρια
```
NEW:
```
θα είναι υποψήφια μόνο τα αγόρια
```
Evidence: Grammar: «τα αγόρια» (neuter) → «υποψήφια». Math: python "32 444" (1 000 000 cm − 999 556 cm) → Γ) 444, consistent.

## 32 — Εξαντλημένος Γιάννης
OLD:
```
A) $1059$&nbsp; &nbsp; &nbsp; B) $59$
```
NEW:
```
Α) $1059$&nbsp; &nbsp; &nbsp; Β) $59$
```
Evidence: Option labels mix Latin A, B, E (unicodedata: LATIN CAPITAL LETTER A / E) with Greek Γ, Δ; make all Greek.

## 32 — Εξαντλημένος Γιάννης
OLD:
```
E) $344$
```
NEW:
```
Ε) $344$
```
Evidence: Same (Latin E → Greek Ε).

## 34 — Κεντρική Μακεδονία ΕΜΕ - μαθήματα
OLD:
```
μαθητές της Α Γυμνασίου
```
NEW:
```
μαθητές της Α΄ Γυμνασίου
```
Evidence: Missing ordinal mark (Α΄ Γυμνασίου), as written elsewhere in the same sentence («Ε΄ και ΣΤ΄»).

## 34 — Κεντρική Μακεδονία ΕΜΕ - μαθήματα
OLD:
```
Ο ΜΙΚΡΟΣ ΘΑΛΗ</b>Σ.
```
NEW:
```
Ο ΜΙΚΡΟΣ ΘΑΛΗΣ</b>.
```
Evidence: The bold tag splits the word ΘΑΛΗΣ (visible as unbolded final Σ). Source emethes.blogspot.com/p/blog-page_16.html: "ΠΥΘΑΓΟΡΑΣ, ΜΑΘΗΜΑΤΙΚΑ ΚΑΙ ΠΑΙΧΝΙΔΙ, Ο ΜΙΚΡΟΣ ΕΥΚΛΕΙΔΗΣ, Ο ΜΙΚΡΟΣ ΘΑΛΗΣ" and dates "Σάββατο 4 Φεβρουαρίου 2023 Σάββατο 18 Φεβρουαρίου 2023 Σάββατο 4 Μαρτίου 2023" (matches the post).

## 34 — Κεντρική Μακεδονία ΕΜΕ - μαθήματα
OLD:
```
<div style="text-align: justify;">Για συμμετοχή στα μαθήματα μπορείτε να κάνετε εγγραφή στην παρακάτω φόρμα συμμετοχής:</div><div style="text-align: center;"><a href="https://docs.google.com/forms/d/e/1FAIpQLSfjUoAufb8iBesDG39nrY0rJYC3SCP8cSGFDr21-D7Rxhc1RQ/viewform">Φόρμα συμμετοχής στα διαδικτυακά μαθήματα</a></div>
```
NEW:
```
<div style="text-align: justify;">Οι εγγραφές γίνονταν μέσω ηλεκτρονικής φόρμας συμμετοχής, η οποία δεν είναι πλέον διαθέσιμη.</div>
```
Evidence: curl: Google Form returns HTTP 401 (old 2023 registration form, closed). Registration link only → remove (see DEADLINKS 34).

## 36 — Αντίστροφες συντεταγμένες
OLD:
```
μετακινείται στο σημείο $(\dfrac{1}{x}, \dfrac{1}{x})$.
```
NEW:
```
μετακινείται στο σημείο $(\dfrac{1}{x}, \dfrac{1}{y})$.
```
Evidence: The post's own linked file by Κ. Δόρτσιος (drive 12kgDQcYed-uWFDQ6SwwCqkpujCAYrOpD, pdftotext): "το ορθό της ερώτησης είναι η αντιστοίχιση του τυχόντος σημείου (x, y) του τετραγώνου να γίνεται με το σημείο (1/x, 1/y) και όχι με το σημείο (1/x, 1/x) διότι τότε η εικόνα είναι ένα ευθύγραμμο τμήμα ... Έτσι η ορθή απάντηση είναι η (C)." Check: for 1≤x,y≤2, (1/x,1/y) ranges over [1/2,1]×[1/2,1] = figure (C).

## 36 — Αντίστροφες συντεταγμένες
OLD:
```
Ποιο από τα παρακάτω σχήματα θα είναι νέο τετράγωνο που θα σχηματιστεί ;
```
NEW:
```
Ποιο από τα παρακάτω σχήματα θα είναι το νέο σχήμα που θα σχηματιστεί;
```
Evidence: Text defect: the image of the square is not necessarily a square (options A, B, D, E are not squares), plus stray space before «;».

## 38 — Columbus State
OLD:
```
2007 Key to the Individuazl Exam
```
NEW:
```
2007 Key to the Individual Exam
```
Evidence: Typo «Individuazl» in visible link text (link itself works: all 77 columbusstate.edu links return 200 and %PDF).

## 41 — Κατακόρυφος άξονας
OLD:
```
<i>O κ. Κώστας Δόρτσιος
```
NEW:
```
<i>Ο κ. Κώστας Δόρτσιος
```
Evidence: Latin "O" at start of the Greek sentence (unicodedata: LATIN CAPITAL LETTER O).

## 41 — Κατακόρυφος άξονας
OLD:
```
μία διοφορετική λύση από αυτή του Μαρίνου Μαρτιάτου
```
NEW:
```
μία διαφορετική λύση από αυτή του Μαρίνου Ματιάτου
```
Evidence: Typo «διοφορετική»; surname: the linked Δόρτσιος PDF (drive 1RmlnYXu-jemr9RzhdrP2Owogmrk-2UvM) says "Σωστή η απάντηση του Ματιάτου Μαρίνου" and the #36 PDF "από τον Μαρίνο Ματιάτο" → «Ματιάτου», not «Μαρτιάτου».

## 41 — Κατακόρυφος άξονας
OLD:
```
Ειδικότερα λέγεται Limaçon trisecteur και ανήκει στον
```
NEW:
```
Λέγεται επίσης κοχλίας του Pascal (Limaçon) και η πρώτη μελέτη της αποδίδεται στον
```
Evidence: False statement. Wikipedia "Limaçon trisectrix" raw: "The limaçon trisectrix specified as a polar equation is r= a(1+2\cos\theta)". The post's curve (x^2+y^2-2x)^2=2(x^2+y^2) is, in polar form (md11CD_41.py, sympy: expr − r^2[(r−2cosθ)^2−2] simplifies to 0), r = 2cosθ+√2, ratio √2:2 ≠ 1:2, so it is a general limaçon, not the trisectrix. Wikipedia "Limaçon" raw: "also known as a limaçon of Pascal or Pascal's Snail ... more specifically, they are epitrochoids" and "The earliest formal research on limaçons is generally attributed to Étienne Pascal, father of Blaise Pascal ... The curve was named by Gilles de Roberval".

## 41 — Κατακόρυφος άξονας
OLD:
```
Ètienne Pascal
```
NEW:
```
Étienne Pascal
```
Evidence: Spelling of the name: Wikipedia "Limaçon" raw: "[[Étienne Pascal]], father of [[Blaise Pascal]]".

## 41 — Κατακόρυφος άξονας
OLD:
```
Ο όρος Limaçon trisecteur μεταφράζεται
```
NEW:
```
Ειδική περίπτωση κοχλία είναι ο Limaçon trisecteur· ο όρος μεταφράζεται
```
Evidence: Keeps the paragraph on the trisectrix but as a special case (see evidence above: trisectrix is only r=a(1+2cosθ)).

## 41 — Κατακόρυφος άξονας
OLD:
```
μέχρι της μέρες μας
```
NEW:
```
μέχρι τις μέρες μας
```
Evidence: Grammar: «μέχρι τις μέρες μας».

## 41 — Κατακόρυφος άξονας
OLD:
```
Η αναλυτική εξίσωση του Limaçon trisecteur γενικότερα είναι η ακόλουθη:
```
NEW:
```
Η αναλυτική εξίσωση ενός κοχλία του Pascal γενικότερα είναι η ακόλουθη:
```
Evidence: The equation (x^2+y^2-2ax)^2=b^2(x^2+y^2) is the general limaçon (polar r = 2a cosθ ± b), not specifically the trisectrix (Wikipedia "Limaçon trisectrix": r= a(1+2\cos\theta)).

## 41 — Κατακόρυφος άξονας
OLD:
```
$a, b\in&nbsp; R$
```
NEW:
```
$a, b\in \mathbb{R}$
```
Evidence: Raw "R" meaning the reals and stray &nbsp; inside math; here R is the set of real numbers (not a point), so \mathbb{R} is correct.

## 46 — Καγκουρό και μερικά κοάλα
OLD:
```
Υπάρχουν $2022$&nbsp; που ζουν σε επτά πάρκα.
```
NEW:
```
Υπάρχουν $2022$ καγκουρό και μερικά κοάλα που ζουν σε επτά πάρκα.
```
Evidence: Missing noun. Official Kangaroo 2022 Cadet (ncm.gu.se/media/namnaren/kanguru/2022/problem_facit/Cadet_problem_ENG.pdf) Q24: "There are 2022 kangaroos and some koalas living across seven parks. In each park the number of kangaroos is equal to the total number of koalas in all the other parks. How many koalas live in the seven parks in total? A 288 B 337 C 576 D 674 E 2022 [Estonia]". Norwegian key (matematikksenteret.no, Cadet 2022 løsninger): "24. B) 337". python: 2022/6 = 337.

## IMG 43
```
Η παρακάτω παράσταση είναι ένας ακέραιος αριθμός:
\[ \dfrac{\sqrt{20+16\,\dfrac{\sqrt{20+16\,\dfrac{\sqrt{20+16\cdots}}{2}}}{2}}}{2} \]
```
Answer: 5 (python md11CD_solve.py: X = √(20+16X)/2 ⇒ X² − 4X − 5 = 0, sympy solve → [5]; fixed-point iteration → 5.0)

## IMG 44
```
\( (23\ldots)^2 + (1\ldots 2)^2 = 7133029 \) (ορισμένα ψηφία καλύπτονται από μελάνι)
```
Answer: Γ) 5 (python brute force: "44 [(2385, 1202)]", i.e. \(2385^2+1202^2=7133029\); official Norwegian key Kengurukonkurransen 2022 Cadet: "9. C) 5"; statement matches ncm.gu.se Cadet 2022 Q9 "Gerard wrote down the sum of squares of two numbers ... What is the last digit of the first number? A3 B4 C5 D6 E7")

## UNVERIFIED
- #25, 28, 31, 43: no source named in the post; searched nothing further possible. Math re-solved: 25 → 13 problems attempted (6 correct, 7 wrong: "25 [(6, 7, 13)]"); 28 → p = q = r = (1+x)(1+x+x²)(1−x+x²)^c with exponents c summing to 3 (e.g. c = 0,1,2 / 1,1,1 / 0,0,3); 31 → 1/6 + 3/30 = 4/15 (image read: half white, right half in thirds: bottom third grey, middle white, top third in 5 slices of which 3 grey); 43 → 5.
- #29: statement verified (Canadian Math Kangaroo 2016 Grade 5-6, Q15 "The number 2581953764 is written on a strip of paper ... (A) 2675 (B) 2975 (C) 2978 (D) 4217 (E) 4298"); python min sum 2975 → B. Source attribution OK.
- #32 (Kangaroo 2020 level 5-6), 33 (Kangaroo 2013), 39 (Math Kangaroo USA 2022 Grade 2), 41 (Känguru der Mathematik 2015), 42 (HMMT, no year), 36 (Kangaroo, year not given): web searches for the exact problem texts (WebSearch on key phrases; arnos.gr Canadian Kangaroo 2013 Gr 5-6/7-8/9-10 PDFs grepped for "13 sides") found no official copy. Math re-solved: 32 → 444 (Γ); 33 → C(13,3) − 13·C(6,2) = 91 (C), brute force "33 91 286"; 39 → 3 (brute force over subsets: big red square + big white circle + small red circle); 41 → y΄y is line a (x-axis is the symmetry axis c since F(x,−y)=F(x,y); tangent lines at the node y=±x are b and d), agreeing with the linked Δόρτσιος PDF "ο άξονας των τεταγμένων είναι ο άξονας a"; 42 → 8/3 miles; 36 → (C).
- #27: PDF (Drive 1xPUk7iRD5XVKN6dfvfVFAACUROkmgBk9, 3 pages, ΕΜΕ Μαγνησίας "12ος ΤΟΠΙΚΟΣ ΔΙΑΓΩΝΙΣΜΟΣ ΓΙΑ ΜΑΘΗΤΕΣ Α΄ ΓΥΜΝΑΣΙΟΥ ΣΤΑ ΜΑΘΗΜΑΤΙΚΑ «Ο ΕΥΚΛΕΙΔΗΣ ΓΙΑ ΤΗΝ Α΄» ΠΑΡΑΣΚΕΥΗ 20 ΙΑΝΟΥΑΡΙΟΥ 2023") checked: Θ1 A = 144 − 144 + 27 + 16 − 13 = 30, Z = 30⁴ − 30⁴ = 0; Θ2 176 g / 416 g fruit, 59,2 kg, cheapest 2 large + 3 small = 22,60 € (python check over combos with ≥1700 g: min 22.60); Θ3 areas 49, 12, 12, 4, 6 cm² — all consistent. (Minor wording issue in the official Θ2γ «μέχρι 1700γρ.» while solution option I has 1780 g; official document, not editable.)

## DEADLINKS 34
https://docs.google.com/forms/d/e/1FAIpQLSfjUoAufb8iBesDG39nrY0rJYC3SCP8cSGFDr21-D7Rxhc1RQ/viewform -> HTTP 401 (closed 2023 registration form); removed via the OLD/NEW above. https://emethes.blogspot.com/p/blog-page_16.html works (200) and is kept.

Link check summary (curl -L, honest UA): all other external links in 25–49 return 200: Drive /view files 27, 35, 36, 41 (all downloadable PDFs); 37 Berkeley (44 links); 38 Columbus State (77, all %PDF); 40 sumo.stanford.edu (208, all %PDF); 49 kskedlaya.org (211); 48 itym.org/welcome; 46 znews.gr image. No YouTube links.

## DUP 35 md10#13
Same Drive file 18x9K5R15OdY7tpzCuS51Jv0A6W5Fxd7E (ARML & Power & Local Contests 2009–2014 book) in both posts; md10#13 already reviewed with cleaned title. KEEP md10#13, DELETE 35. (Note: the full copyrighted ARML book — "Copyright 2015 by ARML. All rights reserved." — is re-hosted on Drive.)

## DUP 37 md3#30
Both are the Berkeley Math Circle archive link lists (mathcircle.berkeley.edu/circle-archives/...); md3#30 covers 1998–2025, 37 only to 2021-22. KEEP md3#30, DELETE 37.

## DUP 40 md6#19
Both Stanford Math Tournament past-test posts. 40 is a list of 208 direct PDF links 2011–2022 (all still working); md6#19 points to the official stanfordmathtournament.org/past-tests page (200), which includes later years. KEEP md6#19, DELETE 40 (if the owner prefers the direct links, 40 has no defects to fix).

## DUP 49 md6#12
Both are the Putnam archive table from kskedlaya.org/putnam-archive; md6#12 runs to 2023, 49 only to 2021 (md8#24 «William Lowell Putnam Competition Archive (1980 - 2022)» is a third copy). KEEP md6#12, DELETE 49.

No other duplicates found: grep of every batch JSON for the key numbers/phrases of 25–34, 36, 38, 39, 41–48 (e.g. 2581953764, BENJAMIN, 7133029, 9941, «13$ πλευρών», «Ιουλιανή», «γκαράζ», «κοάλα», columbusstate, itym) gave no matching problem posts.

## TITLE 25: 🏅 Διαγωνισμοί: Τεστ 20 προβλημάτων με συνολικά 13 βαθμούς
## TITLE 26: 🏅 Διαγωνισμοί: Ορθογώνια στις κορυφές και μήκος της χοντρής γραμμής
## TITLE 27: Ε.Μ.Ε. Παράρτημα Μαγνησίας: 12ος Διαγωνισμός «Ο Ευκλείδης για την Α΄» 2023 - Θέματα και λύσεις
## TITLE 30: 🏅 Διαγωνισμοί: Η λέξη BENJAMIN ως αριθμός διαιρετός με το 3
## TITLE 32: Εξαντλημένος Γιάννης
## TITLE 39: 🏅 Διαγωνισμοί: Ο μικρότερος αριθμός σχημάτων που επέλεξε η Ιουλιανή
## TITLE 41: Κοχλίας του Pascal: ποια ευθεία είναι ο άξονας y΄y;
## TITLE 47: Γκαράζ: πόσα οχήματα πρέπει να μετακινηθούν για να βγει το μαύρο αυτοκίνητο;
(27: missing final dot in «Ε.Μ.Ε» and the official contest name is «Ο Ευκλείδης για την Α΄»; 32: trailing space removed.)

## NOTES
- #46: the image is hotlinked from znews.gr (https://znews.gr/wp-content/uploads/2020/01/koala-kangouro.jpg, third-party photo) — consider replacing/re-hosting.
- #47: answer verified: BFS over the garage grid (md11CD_47.py) → "min others moved 4 [('busV0', 'busV3', 'carV0', 'busH5')]"; official Kangaroo 2022 Benjamin (matematikksenteret.no Benjamin 2022 engelsk.pdf Q6: "(A) 2 (B) 3 (C) 4 (D) 6 (E) 7"), key "6. (C) 4".
- #45: answer 6 (Δ): glass 14 cm + 4 cm per extra glass, 14+4·5 = 34 ≤ 36; official key "10. D) 6"; statement matches Cadet 2022 Q10.
- #26 answer C) 40, 30 answer D) 5, 29 answer B) 2975, 33 answer C) 91 — none of the posts states an answer, so nothing to correct there.
- No AI artifacts, latexrender images or author names in titles found in 25–49 (the label «Κώστας Δόρτσιος» in 36/41 is fine).
- Image check: 25 «13» graphic, 28 «P(x)», 29 student photo, 30 «Benjamin» logo, 32/33/34/37/38/42/45/48 decorative/logos, 40_00–07 SMT logos (decorative) — no transcription needed; 26, 31, 36, 39, 41, 47 are figures needed for the problem (read and used above); 43, 44 contain the formula → IMG above.

## DESC
- 25: Πρόβλημα διαγωνισμού: σε τεστ 20 προβλημάτων με +8 για σωστή και −5 για λάθος λύση, ένας μαθητής πήρε 13 βαθμούς· πόσα προσπάθησε;
- 26: Πρόβλημα Kangaroo 2016: ορθογώνιο περιμέτρου 30 cm και τρία ορθογώνια με κέντρα στις κορυφές του· βρείτε το μήκος της χοντρής γραμμής.
- 27: Τα θέματα και οι ενδεικτικές λύσεις του 12ου διαγωνισμού «Ο Ευκλείδης για την Α΄» της ΕΜΕ Μαγνησίας για μαθητές Α΄ Γυμνασίου (2023).
- 28: Πρόβλημα άλγεβρας: βρείτε τρία πολυώνυμα με γινόμενο (1+x+…+x⁵)³, ίσες τιμές στο 1 και αύξοντες βαθμούς.
- 29: Πρόβλημα Kangaroo 2016: κόβοντας τη λωρίδα με τον αριθμό 2581953764 σε τρία κομμάτια, ποιο είναι το μικρότερο δυνατό άθροισμα;
- 30: Πρόβλημα Kangaroo 2016: τα γράμματα της λέξης BENJAMIN είναι ψηφία από 1 έως 7 και ο αριθμός είναι περιττός και διαιρετός με το 3· ποιο είναι το N;
- 31: Πρόβλημα πιθανοτήτων: ένας κυκλικός στόχος χωρίζεται σε μισά, τρίτα και πέμπτα· ποια η πιθανότητα το βελάκι να πέσει σε γκρι περιοχή;
- 32: Πρόβλημα Kangaroo 2020: ο Γιάννης έτρεξε 9941 μέτρα και 5456 εκατοστά· πόσα εκατοστά του έλειψαν για τα 10 χιλιόμετρα;
- 33: Πρόβλημα Kangaroo 2013: πόσα τρίγωνα με κορυφές σε κανονικό 13-γωνο περιέχουν το κέντρο του περιγεγραμμένου κύκλου;
- 34: Το Παράρτημα Κεντρικής Μακεδονίας της ΕΜΕ ανακοινώνει διαδικτυακά μαθήματα προετοιμασίας για διαγωνισμούς, Φεβρουάριο και Μάρτιο 2023.
- 35: Το βιβλίο της ARML με τα θέματα και τις λύσεις των διαγωνισμών ARML, Power και Local της περιόδου 2009–2014 σε αρχείο pdf.
- 36: Πρόβλημα Kangaroo: σε ποιο σχήμα μετασχηματίζεται ένα τετράγωνο όταν κάθε σημείο του (x, y) πηγαίνει στο (1/x, 1/y), με σχόλια του Κ. Δόρτσιου.
- 37: Σύνδεσμοι στο αρχείο του Berkeley Math Circle με φυλλάδια μαθημάτων και μηνιαίους διαγωνισμούς από το 1998 έως το 2022.
- 38: Αρχείο με τα θέματα και τις λύσεις του μαθηματικού τουρνουά του Columbus State University από το 1993 έως το 2022.
- 39: Πρόβλημα Math Kangaroo 2022: ποιος είναι ο ελάχιστος αριθμός σχημάτων ώστε να υπάρχουν 2 χρωματιστά, 2 μεγάλα και 2 στρογγυλά;
- 40: Σύνδεσμοι στα θέματα και τις λύσεις του Stanford Math Tournament για τα έτη 2011–2022, ανά κατηγορία και γύρο.
- 41: Πρόβλημα Känguru 2015: ποια ευθεία είναι ο άξονας y΄y στο γράφημα ενός κοχλία του Pascal, με ιστορικό σημείωμα του Κ. Δόρτσιου.
- 42: Πρόβλημα HMMT: δύο αυτοκίνητα σε απόσταση 4 μιλίων κινούνται αντίθετα, το ένα με διπλάσια ταχύτητα· πού συναντιούνται;
- 43: Πρόβλημα με άπειρα εμφωλευμένα ριζικά: η παράσταση με τα 20 και 16 είναι ακέραιος αριθμός· ποιος είναι;
- 44: Πρόβλημα Kangaroo 2022: σε άθροισμα δύο τετραγώνων ίσο με 7133029 κάποια ψηφία έχουν σβηστεί· ποιο είναι το τελευταίο ψηφίο του πρώτου αριθμού;
- 45: Πρόβλημα Kangaroo 2022: από τα ύψη στοιβών 8 και 2 ποτηριών, πόσα ποτήρια χωρούν το πολύ σε ράφι ύψους 36 cm;
- 46: Πρόβλημα Kangaroo 2022: 2022 καγκουρό και μερικά κοάλα ζουν σε επτά πάρκα· βρείτε πόσα κοάλα υπάρχουν συνολικά.
- 47: Πρόβλημα Kangaroo 2022: ποιος είναι ο ελάχιστος αριθμός οχημάτων που πρέπει να μετακινηθούν για να βγει το μαύρο αυτοκίνητο από το γκαράζ;
- 48: Σύνδεσμος στην ιστοσελίδα του International Tournament of Young Mathematicians (ITYM), ενός διεθνούς ομαδικού μαθηματικού τουρνουά.
- 49: Αρχείο με τα θέματα, τις λύσεις και τους νικητές του διαγωνισμού Putnam από το 1985 έως το 2021, με συνδέσμους σε TeX, PDF και HTML.
