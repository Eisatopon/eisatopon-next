# md3 AB fact-check report (posts 0–24)

## 3 — 🟥🔷⬜ Η Σημαία της Ειρήνης: Ποια Σχέση Ισχύει;
OLD:
```
<span class="katex-display"><div style="text-align: center;"><mtext mathvariant="bold">(A)</mtext><mtext>&nbsp;</mtext><mi>B</mi><mo>=</mo><mi>W&nbsp; &nbsp; &nbsp; &nbsp;</mi><mspace width="2em"></mspace><mtext mathvariant="bold">(B)</mtext><mtext>&nbsp;</mtext><mi>W</mi><mo>=</mo><mi>P&nbsp; &nbsp; &nbsp; &nbsp;</mi><mspace width="2em"></mspace><mtext mathvariant="bold">(C)</mtext><mtext>&nbsp;</mtext><mi>B</mi><mo>=</mo><mi>P&nbsp; &nbsp; &nbsp; &nbsp;&nbsp;</mi><mspace width="2em"></mspace><mtext mathvariant="bold">(D)</mtext><mtext>&nbsp;</mtext><mn>3</mn><mi>B</mi><mo>=</mo><mn>2</mn><mi>P&nbsp; &nbsp; &nbsp; &nbsp;</mi><mspace width="2em"></mspace><mtext mathvariant="bold">(E)</mtext><mtext>&nbsp;</mtext><mn>2</mn><mi>P</mi><mo>=</mo><mi>W</mi></div></span>
```
NEW:
```
<div style="text-align: center;"><b>(A)</b> B = W &nbsp; &nbsp; <b>(B)</b> W = P &nbsp; &nbsp; <b>(C)</b> B = P &nbsp; &nbsp; <b>(D)</b> 3B = 2P &nbsp; &nbsp; <b>(E)</b> 2P = W</div>
```
Evidence: Broken HTML: MathML tags (<mtext>, <mi>, <mspace>) placed directly inside a <div>, with no <math> element (the &nbsp; are inside <mi>). Replaced with plain HTML that shows the same choices.

## 3 — 🟥🔷⬜ Η Σημαία της Ειρήνης: Ποια Σχέση Ισχύει;
OLD:
```
<b>2002 AMC</b>
```
NEW:
```
<b>AMC 10A / AMC 12A 2002, Πρόβλημα 8</b>
```
Evidence: Random Math Wiki, 2002 AMC 10A Problem 8: "Betsy designed a flag using blue triangles, small white squares, and a red center square ... Answer: A". Web search: the same problem is also 2002 AMC 12A Problem 8. Pixel count of the post image (md3AB_flag.py): blue 18258, white 20296, red 12959 px, so B≈W (official solution: 24:24:16 triangles). The post has no answer; the key is (A).

## 4 — 📐 Μια Πρόκληση Γεωμετρίας από το UK Mathematics Trust (2022)
OLD:
```
από τον Διαγωνισμό Μαθηματικών Ηλικιωμένων του Ηνωμένου Βασιλείου (<b>UK Senior Mathematical Challenge</b>) του <b>2022</b>!
```
NEW:
```
από τον Διαγωνισμό Μαθηματικών του Ηνωμένου Βασιλείου για μαθητές των ανώτερων τάξεων (<b>UK Senior Mathematical Challenge</b>) του <b>2022</b> (Πρόβλημα 8)!
```
Evidence: "Senior" does not mean «Ηλικιωμένων» (elderly people). Wikipedia raw, United_Kingdom_Mathematics_Trust: "* '''Senior Mathematical Challenge''' (UK year 13/S6 and below)" and "open to students who are aged 19 or below and are not registered to attend a university". Web search (UKMT SMC 2022 Extended Solutions) identifies the problem as Question 8, answer E 72. My own check (md3AB_hex.py, sympy): inner/outer = 1/3, so 216/3 = 72 (Ε); pink pixel share in the image is 0.346.

## 5 — Alberta High School Mathematics Competition (A.H.S.M.C.): Past Competition Questions & Solutions (2006 - 2024)
OLD:
```
Γραπτός δοκιμασία
```
NEW:
```
Γραπτή δοκιμασία
```
Evidence: Typo: noun/adjective gender agreement.

## 5 — Alberta High School Mathematics Competition (A.H.S.M.C.): Past Competition Questions & Solutions (2006 - 2024)
OLD:
```
οι πέντε καλύτεροι μαθητές της Γ’ Λυκείου (αν δεν είναι ήδη μεταξύ των 50), κι επιπλέον υποψήφιοι ανάλογα με τον αριθμό συμμετοχών ανά σχολείο.
```
NEW:
```
οι πέντε καλύτεροι μαθητές της Grade 10 (περίπου Α΄ Λυκείου), αν δεν είναι ήδη μεταξύ των 50, κι επιπλέον ένας υποψήφιος που μπορεί να προτείνει κάθε σχολείο για κάθε ομάδα 20 μαθητών του στον Πρώτο Γύρο.
```
Evidence: Official page (ualberta.ca, read with WebFetch): "Students in the top 50 of the First Round are invited to write the Second Round." / "The top five Grade 10 students, if not already in the top 50, will also be invited." / "For each group of 20 students from the same school writing the First Round, the school may nominate an extra candidate". The same page confirms "an 80-minute paper, consisting of 16 multiple-choice questions" and "a 3-hour paper, consisting of 5 problems requiring full solutions".

## 5 — Alberta High School Mathematics Competition (A.H.S.M.C.): Past Competition Questions & Solutions (2006 - 2024)
OLD:
```
<div style="text-align: center;"><span style="font-size: large;"><b>Past Competition Questions &amp; Solutions</b></span></div>
```
NEW:
```
<div style="text-align: center;"><span style="font-size: large;"><b>Past Competition Questions &amp; Solutions</b></span></div><div style="text-align: center;">Επίσημο αρχείο (και για τις νεότερες χρονιές): <a href="https://www.ualberta.ca/en/mathematical-and-statistical-sciences/outreach/alberta-high-school-math-competition/past-questions-solutions.html">Question &amp; Solution Archive – University of Alberta</a></div>
```
Evidence: This adds the official archive link from md1#11 (see DUP below), so nothing is lost if md1#11 is deleted. The link gives 403 to curl (bot block). archive.org/wayback/available returns status 200, snapshot 20251118121412.

## 6 — Υπάρχει τρίγωνο με πλευρές που ικανοποιούν αυτό το σύστημα εξισώσεων;
OLD:
```
Δίνονται πραγματικοί αριθμοί a,b,c, τέτοιοι ώστε να αποτελούν πλευρές τριγώνου.&nbsp;
```
NEW:
```
Δίνονται θετικοί πραγματικοί αριθμοί a,b,c.&nbsp;
```
Evidence: The statement first says that a,b,c ARE sides of a triangle and then asks WHETHER such a triangle exists, which contradicts itself. Computation (md3AB_solve1.py, Newton sums): (α) e3=19/3, roots 0.938, 2.531±0.588i → no real a,b,c, so no triangle; (β) e3=7, roots 2−√2/2≈1.293, 2, 2+√2/2≈2.707, and 1.293+2>2.707, so a triangle exists.

## 6 — Υπάρχει τρίγωνο με πλευρές που ικανοποιούν αυτό το σύστημα εξισώσεων;
OLD:
```
που να ικανοποιεί καθένα από τα παραπάνω συστήματα.
```
NEW:
```
που να ικανοποιεί καθένα από τα παρακάτω συστήματα.
```
Evidence: The systems come AFTER this sentence in the post ((α), (β) below it).

## 8 — Υπολογισμός της σταθεράς c για συγκεκριμένο εμβαδόν
OLD:
```
ώστε η εμβαδόν της περιοχής
```
NEW:
```
ώστε το εμβαδόν της περιοχής
```
Evidence: Typo: «εμβαδόν» is neuter. Check: area = (c²−4)/2 = 30 gives c = 8; the sympy integral of c−(|x−1|+|x+1|) over [−4,4] equals 30.

## 11 — Υπολογισμός Υπολοίπου 2001ου Όρου Ακολουθίας
OLD:
```
περιλαμβάνει όλους τους πολλαπλασιασμούς του 3, με αύξουσα σειρά, οι οποίοι είναι ακριβώς 1 λιγότερο από έναν τέλειο τετράγωνο αριθμό.
```
NEW:
```
περιλαμβάνει, σε αύξουσα σειρά, όλα τα θετικά πολλαπλάσια του 3 που είναι κατά 1 μικρότερα από ένα τέλειο τετράγωνο.
```
Evidence: Wrong word: «πολλαπλασιασμούς» (multiplications) should be «πολλαπλάσια» (multiples). The problem is AIME 1994 #1 with 1994 changed to 2001. Brute force (md3AB_solve1.py): sequence 3,15,24,48,63,99,…; term 2001 = 9012003, remainder 3 (for the 1994th term the remainder is 63, the known AIME answer).

## 12 — Tα Αποτελέσματα του 7ου Μαθηματικού Διαγωνισμού «ΠΥΘΑΓΟΡΑΣ» 2024-2025 - ΟΛΑ ΤΑ ΟΝΟΜΑΤΑ
OLD:
```
alt="Tα Αποτελέσματα
```
NEW:
```
alt="Τα Αποτελέσματα
```
Evidence: Latin T (U+0054) instead of Greek Τ in the alt text. The title has the same problem (see TITLE).

## 12 — Tα Αποτελέσματα του 7ου Μαθηματικού Διαγωνισμού «ΠΥΘΑΓΟΡΑΣ» 2024-2025 - ΟΛΑ ΤΑ ΟΝΟΜΑΤΑ
OLD:
```
οννόματα
```
NEW:
```
ονόματα
```
Evidence: Typo. The Box link works (HTTP 200, file "Αποτελέσματα ΠΥΘΑΓΟΡΑ 2025.pdf"). The 7th «ΠΥΘΑΓΟΡΑΣ» was held on 15 March 2025 (hms.gr prosklhsh_2025.pdf, from web search).

## 15 — Πόσα ντόνατς και πόσες βάφλες πωλούνται από Δευτέρα έως Παρασκευή;
OLD:
```
στη Ασημίνα
```
NEW:
```
στην Ασημίνα
```
Evidence: Typo (article «την» before a vowel). Check (md3AB_solve2.py): weekly totals are 8 waffles and 10 donuts. The 30th waffle is bought on the Thursday of week 4, so donuts = 38 (unique answer).

## 18 — Πόσοι χάντρες χρειάζονται για ένα περιδέραιο;
OLD:
```
alt="Πόσοι χάντρες
```
NEW:
```
alt="Πόσες χάντρες
```
Evidence: «χάντρα» is feminine. The title needs the same change (see TITLE). Check (md3AB_solve2.py): 123 beads give 501 mm ≥ 500 mm.

## 20 — The University of Texas at Dallas: Qualifying Exam Archive
OLD:
```
href="https://math.utdallas.edu/math/files/2025/05/StatQEsS24.pdf"
```
NEW:
```
href="https://math.utdallas.edu/math/files/2025/05/StatQEsS25.pdf"
```
Evidence: The Spring 2025 Stat link (2025/05/StatQEsS24.pdf) returns 404. https://math.utdallas.edu/math/files/2025/05/StatQEsS25.pdf returns 200 application/pdf, and its first page reads "January 2025 Qualifying Exam in Statistical Inference" (Spring 2025 semester; the Math link of the same row is 2025/05/MathQEsS25.pdf). The other 54 UTD PDF links all return 200 application/pdf.

## 23 — Δύναμη και Υπόλοιπο: Ένα Πολλαπλάσιο του 15
OLD:
```
Ο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">A είναι ένας ακέραιος αριθμός που, όταν διαιρείται με το&nbsp;</mi></mrow></semantics></math></span></span>
```
NEW:
```
Ο A είναι ένας ακέραιος αριθμός που, όταν διαιρείται με το&nbsp;
```
Evidence: Greek words inside math: the whole Greek sentence sits inside <mi mathvariant="normal"> of a MathML block. Replaced with plain text. The 15 and 2 that follow stay in their own math spans.

## 23 — Δύναμη και Υπόλοιπο: Ένα Πολλαπλάσιο του 15
OLD:
```
Α^{375} + 5</annotation>
```
NEW:
```
A^{375} + 5</annotation>
```
Evidence: The annotation uses Greek capital Alpha (U+0391) where the rendered <mi> uses Latin A. Check (md3AB_solve2.py): 2^375 ≡ 8 (mod 15), so 8+5+x ≡ 7 gives x ≡ 9; the smallest non-negative answer is 9.

## 24 — Σύνολο Εικόνων Συνάρτησης Απόστασης σε Κανονικό Εξάγωνο
OLD:
```
P \text{ και } Q \text{ κορυφές ενός κανονικού εξαγώνου}
```
NEW:
```
P, Q \text{ διαφορετικές κορυφές ενός κανονικού εξαγώνου}
```
Evidence: Ambiguous: as written, V contains the pairs (P,P), and then the range is {0, s, √3·s, 2s}, which is 4 elements (β). With distinct vertices it is 3 elements (α) (md3AB_solve2.py). Choices 15 = C(6,2) and 30 = 6·5 show the problem means distinct vertices. No source found (web search for the exact statement gave no match).

## UNVERIFIED
- 19: The main link https://form.simcc.org/2023-smc-past-year-papers/ returns 403 to curl and WebFetch (bot block). archive.org/wayback/available gives status 200, snapshot 20251222163107, so the page exists, but I could not read what it contains. The web search for SMC past papers on simcc.org found nothing. I also could not check the English intro ("so SINGAPORE MATH has been born" looks like a copy error for "SINGAPORE MATH CHALLENGE"). The post has no Greek text at all.
- 24: No source found for the exact problem (searched for the English wording). The proposed «διαφορετικές» follows the answer choices (15, 30) and is not taken from a source.
- 22: All conditions are met only by non-integer grades: Πέτρος 52.5, Γιάννης 38.5, Μαρία 61.5, sum 152.5, so the answer is (Γ) (md3AB_solve2.py). Ninth prime = 23. The problem is consistent, but half-point grades may surprise readers. No source found.
- 7, 10, 13, 14, 17: No source named in the post; I only re-solved them. 7: k=1/7, ratio after swap 4. 10: unique number 1854. 13: 4 middle fish, so 10 fish in total (feasibility check with averages). 14: L=19 m, speed ratio 8:11, the carp finishes first. 17: 36+34 tulips, 46 of other colours. None of these posts gives an answer to compare with.

## DRAFT 22
The decorative AI image (22_00.jpg) has a wrong name label under the third child: «Γιάννηι» instead of «Γιάννης». By the owner's rule (wrong text inside an image), the image should be replaced or cropped. The text of the problem itself is correct and solvable (see UNVERIFIED).

## DUP 1 a16#2597608910326261310
#1 and a16 «Περιοδικότητα ή Χάος; Τι Κρύβει η Ακολουθία;» (2025/04/blog-post_126.html) have the same statement (AIME 2001 II Problem 3: x1=211, x2=375, x3=420, x4=523, x531+x753+x975). Neither has a solution. Answer 898 (md3AB_solve1.py; Random Math Wiki "2001 AIME II Problem 3" has the same statement). #1 only adds an unrelated AI still-life painting. KEEP a16 (already reviewed, earlier), DELETE 1.

## DUP 16 b233#6227036824895856211
#16 is the same problem as b233 «Πόσο Γάλα Έστειλε η Φάρμα ΔΕΛΤΑ για Βούτυρο;» (2025/02/blog-post_308.html) with the farms renamed: productions 1:2:4, 3/4 and 7/8 sent, 90% in total. The reviewed b233 has a hint and the answer 19/20 (95%). #16 has neither, and a stray </div> wraps the whole post in a centred div. Answer 19/20 checked (md3AB_solve2.py). KEEP b233, DELETE 16.

## DUP 5 md1#11 (337110920341698099)
Both are Alberta AHSMC archives. md1#11 has only a short text and 2 links to the official ualberta.ca pages. Its "2006/07 έως 2025/26" is true for the official archive, which is a bot-blocked 403 to curl, but archive.org snapshots from 2025-11/2026-01 exist. #5 has the competition rules (checked above) and 72 direct links: 44 Google Drive/Docs copies return 200, with file titles that match the labelled years (e.g. "2018-2019-PART1-Questions.pdf", "143615366-Alberta-HighSchool-2008-Round-1.pdf"); 28 math.ualberta.ca/ualberta.ca PDFs return 403 to curl but all 28 have a 200 snapshot in archive.org (2024-08 / 2025-07). #5 is more complete. KEEP 5 (with the official-archive link added, see edit above, so the 2024/25–2025/26 years stay reachable), DELETE md1#11.

## Not duplicates (checked)
- 0 vs e4#18 (5270829183814898307 «x^(yˣ)=y^(xʸ)»): not a duplicate. It is a tool artefact: both posts start with the same phrase «Να βρεθούν οι ακέραιες λύσεις της εξίσωσης», but e4#18 is the equation x^{y^x}=y^{x^y}, a different problem. No other SFFT post exists in batches/* (regex "Favorite Factoring|SFFT").
- 19 SMC, 20 UT Dallas, 21 STEP: no other archive post for these in batches/*/*.json (title/content regex search). The STEP hits are unrelated lesson-plan posts that contain the word "STEP".
- I searched for the problems of 2,3,4,6,7,8,9,10,11,13,14,15,17,18,22,23,24 with number- and phrase-specific regexes over all 23054 post JSONs in batches/*: no other post with the same problem. (a51 «Εύρεση Ρ(x)» is a different inequality, P(x)P(1/x) ≤ P(1)².)

## TITLE 12: Τα Αποτελέσματα του 7ου Μαθηματικού Διαγωνισμού «ΠΥΘΑΓΟΡΑΣ» 2024-2025 - ΟΛΑ ΤΑ ΟΝΟΜΑΤΑ
(The first letter is Latin T U+0054 and needs to be Greek Τ; I also removed the trailing space.)

## TITLE 18: Πόσες χάντρες χρειάζονται για ένα περιδέραιο;
(«χάντρα» is feminine; the title has «Πόσοι».)

## IMG 2
The post has NO text; the image (02_00.jpg) contains only the problem. Add below the image:
`<div style="text-align: justify;">Να βρεθούν όλα τα πολυώνυμα \(P(x)\) τέτοια ώστε για κάθε πραγματικό \(x \neq 0\) να ισχύει</div><div style="text-align: center;">\[P(x)\,P\left(\frac{1}{x}\right) = P(x) + P\left(\frac{1}{x}\right).\]</div>`
(The post has no math delimiters of its own; \( \) / \[ \] are suggested.) The English text in the image lacks "such that". Checked (md3AB_solve1.py): P≡0, P≡2 and P=1±x^n satisfy the equation, and a brute-force search over integer polynomials of degree ≤4 with coefficients −3..3 finds only 0, 2, 1±x^n (n=1..4).

## IMG notes (no action needed)
- 3_00 / 4_00: the figures match the official AMC 2002 and UKMT SMC 2022 Q8 problems. The answer keys (A) and (Ε) 72 were checked by computation, but the posts do not state them.
- 1_00, 6_00, 7_00, 8_00, 9_00, 10_00, 11_00, 13_00–18_00, 23_00, 24_00 are decorative. 21_01 is a blurred screenshot of the STEP table.
- 20: 96 KB of Tailwind inline style variables (--tw-…) in the table, copied from the source site. This is optional cleanup and does not show on the page.
- 0: the title contains a person's name ("Simon’s"), but it is the standard name of the technique (AoPS), so I kept it. The mathematics was checked: (x+k)(y+j) expands to xy+jx+ky+jk; 167 is prime; brute force on |x|,|y|<400 gives exactly (−176,−10), (−10,−176), (−8,158), (158,−8), as in the post.
- 9: answer C (x = y²−4y+2), checked by reflecting (s, s²) to (s²−2, s+2) (md3AB_solve1.py). The post does not state it.
- 14: the HTML has <strong><div><strong>…</strong></div></strong> (block inside inline). This is cosmetic.

## DESC
- 0: Το τέχνασμα SFFT: προσθέτουμε σταθερό όρο ώστε η xy+jx+ky=a να γίνει γινόμενο, με λυμένο παράδειγμα την xy+9x+9y=86.
- 1: Αναδρομική ακολουθία τέταρτης τάξης με x₁=211, x₂=375, x₃=420, x₄=523: ζητείται το άθροισμα x₅₃₁+x₇₅₃+x₉₇₅.
- 2: Βρείτε όλα τα πολυώνυμα P(x) για τα οποία P(x)P(1/x)=P(x)+P(1/x) για κάθε μη μηδενικό πραγματικό x.
- 3: Πρόβλημα AMC 2002 για μια σημαία με μπλε τρίγωνα, λευκά τετράγωνα και κόκκινο τετράγωνο: ποια σχέση ισχύει ανάμεσα στα εμβαδά;
- 4: Πρόβλημα από το UK Senior Mathematical Challenge 2022: κανονικό εξάγωνο εμβαδού 216 cm² και το εμβαδόν του εσωτερικού ροζ εξαγώνου.
- 5: Ο διαγωνισμός A.H.S.M.C. της Αλμπέρτα: δομή των δύο γύρων και σύνδεσμοι σε θέματα και λύσεις από το 2006/07 έως το 2023/24.
- 6: Υπάρχει τρίγωνο με πλευρές a, b, c που ικανοποιούν τα συστήματα με a+b+c=6, a²+b²+c²=13 και a³+b³+c³=28 ή 30;
- 7: Η τιμή της κορνίζας είναι ανάλογη της τιμής του πίνακα: πώς αλλάζει ο λόγος τιμών 9 προς 1 όταν ανταλλάσσονται οι κορνίζες;
- 8: Βρείτε την τιμή του c ώστε η περιοχή ανάμεσα στο γράφημα της y=|x−1|+|x+1| και στην ευθεία y=c να έχει εμβαδόν 30.
- 9: Η παραβολή y=x² ανακλάται ως προς την ευθεία y=x+2: ποια από τις πέντε επιλογές είναι η εξίσωση της ανακλώμενης καμπύλης;
- 10: Βρείτε τον τετραψήφιο αριθμό του οποίου τα ψηφία ικανοποιούν τρεις σχέσεις ανάμεσα σε αθροίσματα ψηφίων.
- 11: Η ακολουθία 3, 15, 24, 48, … των πολλαπλασίων του 3 που είναι κατά 1 μικρότερα από τέλειο τετράγωνο: υπόλοιπο του 2001ου όρου με το 1000.
- 12: Σύνδεσμος με τα ονόματα των μαθητών που διακρίθηκαν στον 7ο Μαθηματικό Διαγωνισμό «ΠΥΘΑΓΟΡΑΣ» 2024-2025 της ΕΜΕ.
- 13: Ο ψαράς πουλά τα τρία βαρύτερα ψάρια (−35% βάρος) και δίνει τα τρία ελαφρύτερα (−5/13): πόσα ψάρια είχε πιάσει;
- 14: Πέστροφα και κυπρίνος κολυμπούν αντίθετα και συναντώνται στα 8 m και στα 5 m: ποιος τερματίζει πρώτος και πόσο μακριά είναι η πισίνα;
- 15: Η Ασημίνα αγοράζει βάφλες και ντόνατς με σταθερό εβδομαδιαίο πρόγραμμα: έχοντας αγοράσει 30 βάφλες, πόσα ντόνατς έχει αγοράσει;
- 16: Τρεις φάρμες με παραγωγές γάλακτος 1:2:4 στέλνουν μέρος του γάλακτος για βούτυρο, συνολικά 90%: τι μέρος έστειλαν οι Νηρηίδες;
- 17: Δύο παιδιά φυτεύουν 70 τουλίπες, με κόκκινες τα 5/9 της μιας και κίτρινες τα 2/17 του άλλου: πόσες δεν είναι ούτε κόκκινες ούτε κίτρινες;
- 18: Χάντρες A, B, C σε ομάδες που μεγαλώνουν κατά μία: πόσες χάντρες χρειάζονται για περιδέραιο μήκους τουλάχιστον 50 cm;
- 19: Σύνδεσμος στα θέματα προηγούμενων ετών του Singapore Math Challenge (SMC), πρώην SINGA Math (Singapore Math Competition).
- 20: Αρχείο με τα Qualifying Exams στα Μαθηματικά και τη Στατιστική του University of Texas at Dallas, από το 2007 έως το 2025.
- 21: Σύνδεσμος σε βάση δεδομένων με τα θέματα STEP (Sixth Term Examination Paper) από το 1998 έως το 2024, με λύσεις.
- 22: Βαθμοί τριών μαθητών με δεδομένα ΕΚΠ, πρώτους αριθμούς και διαφορές: σε ποιο διάστημα βρίσκεται το άθροισμά τους;
- 23: Ο ακέραιος A αφήνει υπόλοιπο 2 στη διαίρεση με το 15: ποιος είναι ο μικρότερος αριθμός που πρέπει να προστεθεί στο A³⁷⁵+5;
- 24: Πόσες διαφορετικές τιμές παίρνει η απόσταση ανάμεσα σε δύο κορυφές ενός κανονικού εξαγώνου; Ερώτηση πολλαπλής επιλογής.
