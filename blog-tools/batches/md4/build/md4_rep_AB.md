# md4 fact-check report, group AB (posts 0–24)

Scripts: /tmp/claude-0/s/436192197584/scratchpad/md4AB_calc.py, md4AB_calc2.py, md4AB_c3.py, md4AB_edits.py (each OLD checked with content.count(OLD)==1, all = 1).
Sources downloaded to /tmp/claude-0/s/436192197584/scratchpad/md4AB_src/ and md4AB_dl/.

## 0 — Εύρεση του 2016ου ψηφίου (raw LaTeX in alt text)
OLD:
```
alt="Εύρεση του $2016$ου ψηφίου άρρητης έκφρασης"
```
NEW:
```
alt="Εύρεση του 2016ου ψηφίου άρρητης έκφρασης"
```
Evidence: text defect: `$...$` inside an alt attribute shows up as raw dollar signs. Math check: mpmath at 6000 digits gives the fractional part of (45+√2017)^2016 with digits 2010–2020 = "99999999999" and digit 2016 = 9, because (45−√2017)^2016 ≈ 0.0889^2016 is tiny. The post gives no answer, so nothing conflicts.

## 1 — Κοινοί πρώτοι παράγοντες (statement as written is trivial)
OLD:
```
">$a^{2017} + b^{2017}$ και $\dfrac
```
NEW:
```
">$a + b$ και $\dfrac
```
Evidence: md4AB_c3.py: for every coprime a,b in 1..14, gcd(N, N/(a+b)) == N/(a+b) → "1: quotient divides N always: True". So every prime factor of the quotient is "common" and the question has no content. The usual form asks for the common prime factors of a+b and (a^2017+b^2017)/(a+b). With that form, the computation gives gcd(2017, (1+2016^2017)/2017) = 2017 for a=1, b=2016, and 2017 is prime (answer: only 2017). Source NOT found (see UNVERIFIED). If the owner wants only sourced fixes → treat as DRAFT 1.

## 4 — Το ημερήσιο διάβασμα του Γιάννη (broken numbers/LaTeX)
OLD:
```
ο μέσος όρος ήταν $304.</li>
```
NEW:
```
ο μέσος όρος ήταν $30$.</li>
```
Evidence: official statement (Ευκλείδης 2020, Β΄ Λυκείου, Πρόβλημα 3, arnos.gr PDF «Εκφωνήσεις-Θεμάτων-Διαγωνισμού-Ευκλείδη-Μαθηματικών-Β-Λυκείου-2020.pdf»): "• Από τις 1 μέχρι και τις 20 του Νοέμβρη ο μέσος όρος ήταν 30."

OLD:
```
μέχρι και τις 420$ Νοεμβρίου
```
NEW:
```
μέχρι και τις $20$ Νοεμβρίου
```
Evidence: same PDF: "(β) Αν δίνεται επιπλέον ότι από τις 16 μέχρι και τις 20 του Νοέμβρη ο μέσος όρος των νέων σελίδων που διάβασε ήταν 20". Check: with sums S1..S5 over 5-day blocks, S1+S2+S3=600, S2+S3+S4=300, S3+S4+S5=150 → total = 750−S3. That gives (α) maximum 750 and minimum 600, and (β) S3=100 → 650 pages.

## 14 — Putnam article (typo in alt, facts)
OLD:
```
Μαθηματική Οκιμασία"
```
NEW:
```
Μαθηματική Δοκιμασία"
```
Evidence: typo («Οκιμασία» → «Δοκιμασία»), in the img alt (the title too, see TITLE 14).

OLD:
```
Η ιδρύση του οφείλεται
```
NEW:
```
Η ίδρυσή του οφείλεται
```
Evidence: spelling/accent typo.

OLD:
```
με ρίζες που φτάνουν στο 1938.
```
NEW:
```
ενώ ο διαγωνισμός ιδρύθηκε το 1927 και διεξάγεται ετησίως από το 1938.
```
Evidence: Wikipedia raw "Putnam Competition": "The competition was founded in 1927 by [[Elizabeth Lowell Putnam]] in memory of her husband [[William Lowell Putnam]] ... The competition has been offered annually since 1938 and is administered by the [[Mathematical Association of America]]."

OLD:
```
απευθύνεται κυρίως σε προπτυχιακούς από τις ΗΠΑ και τον Καναδά.
```
NEW:
```
απευθύνεται σε προπτυχιακούς φοιτητές ιδρυμάτων των ΗΠΑ, του Καναδά και του Μεξικού.
```
Evidence: Wikipedia raw: "annual mathematics competition for undergraduate college students enrolled at institutions of higher learning in the [[United States]], [[Canada]], and [[Mexico]] (regardless of the students' nationalities)". Other facts in the post check out against the same page: "first Saturday in December, ... two three-hour sittings", "Each of the twelve questions is worth 10 points", "out of 120", and "In 2019 ... a school's team consisting of its top three scorers". William Lowell Putnam: "American lawyer and banker" (Wikipedia raw "William Lowell Putnam").

## 15 — Τοίχος παιδικού σταθμού (broken LaTeX)
OLD:
```
αριθμημένα από το $14 έως το $14$.
```
NEW:
```
αριθμημένα από το $1$ έως το $14$.
```
Evidence: the image (15_00.jpg) shows cells numbered 1–14. Blue cells: 1,3,5,7,9,11,13 → A=49. Green cells: 2,4,6,8,10,12,14 → B=56. So A=B−7, answer Δ.

OLD:
```
την τιμή του A ως
```
NEW:
```
την τιμή του $A$ ως
```
Evidence: a variable outside math, unlike the $A$/$B$ around it.

## 19 — Επιτυχόντες 85ου Θαλή (Latin O in alt)
OLD:
```
«O ΘΑΛΗΣ» 2024"
```
NEW:
```
«Ο ΘΑΛΗΣ» 2024"
```
Evidence: Latin "O" inside Greek text (the title too, see TITLE 19). The date 8-11-2024 in the image matches the 85ος Θαλής proclamation PDF (post #38, Drive 1O41tAR8…): "Ο διαγωνισμός θα διεξαχθεί την Παρασκευή 8 Νοεμβρίου 2024".

## Other checks (no change needed)
- 2: (α) count of n-digit elements = 2^n (computed [2,4,8,16,32]). (β) S ≈ 1.83341 (sum over all elements up to 15 digits) ≤ 3: true.
- 3: a=1, three steps → 12 (matches text). a=15, 53 steps → 226 = Δ (the post gives no answer). Source line «25η Κυπριακή Μαθηματική Ολυμπιάδα 2024»: a 25th Cyprus Math Olympiad 2024 exists (cms.org.cy page "AWARD CEREMONIES OF THE 25th CYPRUS MATH OLYMPIAD 2024"), but the problem text was not found.
- 3 and 4: decorative AI images. #3's image has garbled English labels ("Oven numbers", "Odd numbers", "Even"). Consider replacing it, though it is not part of the problem.
- 12: poster «7ος ΠΥΘΑΓΟΡΑΣ, Σάββατο 15 Μαρτίου 2025». Python: 15/3/2025 = Saturday.
- 17: Drive PDF is alive («ΘΕΜΑΤΑΛΥΣΕΙΣ-ΚΑΡΑΘΕΟΔΩΡΗ-2025.pdf», 3 pages, "16ος Ημαθιώτικος Μαθητικός Διαγωνισμός στα Μαθηματικά «Κ. ΚΑΡΑΘΕΟΔΩΡΗ» Σάββατο 18 Ιανουαρίου 2025"), but it holds only Α΄ Γυμνασίου (ΘΕΜΑ 1ο–4ο), while the title suggests the whole contest. See TITLE 17. The thin 7px image is a decorative flag strip.
- 18: Drive PDF is alive («THEMATA_EYKLEIDH_18_01_2025.pdf», 5 pages, "85ος ΠΑΝΕΛΛΗΝΙΟΣ ΜΑΘΗΤΙΚΟΣ ΔΙΑΓΩΝΙΣΜΟΣ ΣΤΑ ΜΑΘΗΜΑΤΙΚΑ “Ο ΕΥΚΛΕΙΔΗΣ” 18 Ιανουαρίου 2025"). It holds the problems only; the solutions are at the mathematica.gr link (200, "ΕΥΚΛΕΙΔΗΣ 2024-2025 (ΘΕΜΑΤΑ-ΛΥΣΕΙΣ)"). The ordinal 85ος = 2024–25 is correct. The title says «Μαθηματικός Διαγωνισμός», but the official name is «Μαθητικός Διαγωνισμός στα Μαθηματικά» (see TITLE 18).
- 20: Drive file alive. Its name is «TheContestProblemBook8 (1).pdf.crdownload», but the download is a valid PDF (229 pages, Title "The Contest Problem Book VIII", ends with the authors' bios). Fine; the file could be renamed on Drive.
- 24: Drive PDF alive («ΕΠΑΡΧΙΑΚΟΣ ΓΥΜΝΑΣΙΟ 2024-25.pdf», 11 pages, Α’/Β’/Γ’ ΓΥΜΝΑΣΙΟΥ, "Ημερομηνία: 09/11/2024", includes solutions). Matches the title.
- 5: hmmt.org/www/archive/problems → 200 "Past Tournaments | HMMT". 7: AoPS 403 (bot block, not dead). 9: Drive alive («Italia2_organized.pdf», 78 pages, "Esame di Stato Matematica 1999-2024", Sessione ordinaria 1999…2024). 16: Drive alive (159 pages, Salkind, The Contest Problem Book).
- 5, 7, 16, 20: English text "Click on the image."; 9: Italian "Fare clic sull'immagine." These are language inconsistencies, not errors.
- No AI artifacts (contentReference/oaicite/chatgpt) found in posts 0–24.

## UNVERIFIED
- 1: source of the problem not found. Searches: "relatively prime" "common prime factors" "a^{2017}+b^{2017}" "a+b"; "a^{2017}+b^{2017}" "a+b" common prime factors olympiad. The correction rests on computation only.
- 3: problem text of the «25η Κυπριακή Μαθηματική Ολυμπιάδα 2024» not found. Search: "25η Κυπριακή Μαθηματική Ολυμπιάδα 2024 μηχανή a+3 a+5 53 φορές" found only the cms.org.cy award-ceremony page. The math itself is verified (226).
- 10, 11, 21, 22, 23: the contest source of these eisatopon images is not stated, and none was searched for (they are not attributed to any contest). The math is verified by computation (see IMG).

## DRAFT 8
The image says «Harvard – MIT Tournament 2004» (and the title says «HMMT 2004»), but the problem is HMMT November 2024, General Round, Problem 8. Official PDF hmmt-archive.s3.amazonaws.com/tournaments/2024/nov/gen/problems.pdf: "HMMT November 2024 … General Round … 8. Let f(x) = ···||x| − 1| − 2 − 3 − ··· − 10 . Compute f(1) + f(2) + ··· + f(54) + f(55)." The solutions PDF gives 285. Python gives 285 too. The wrong year is inside the image → IMG + DRAFT (fix the image or caption, and change the title; see TITLE 8).

## DEAD 19
The main link http://www.hms.gr/?q=node/2113 (results list) now redirects to https://hms.gr/?q=node%2F2113 and serves the new WordPress home page (current news about TCGM-2026 and BMO 2026), with no list of winners. The post's content is only the image plus «Κάντε κλικ στην εικόνα». A search for a current official hms.gr page of the 85th Θαλής winners found nothing (only school press releases). If kept: replace the link with an official results page, if the owner finds one.

## DUP 13 md2#45
#13 (image-only, Putnam 1989 A3, «11z^10+10iz^9+10iz=11 ⇒ |z|=1») duplicates md2#45 (id 8133717885433108731, «Putnam Exam 1989 Problem A3 – Math Contest Challenge»), which has the same problem as full Greek text. Statement verified: Kedlaya Putnam archive 1989.pdf "A–3 Prove that if 11z10 + 10iz9 + 10iz − 11 = 0, then |z| = 1". Numerically all 10 roots have |z|=1.0. KEEP md2#45, DELETE #13.

## DUP 5 md1#13
#5 (image of the HMMT archive page + link to hmmt.org/www/archive/problems, "Click on the image.") overlaps md1#13 (id 365102830209305256, «🏆 HMMT — Ο Διαγωνισμός Μαθηματικών Harvard-MIT»), a Greek article that links the same archive page. KEEP md1#13, DELETE #5. If you prefer to keep #5, it needs a Greek title and text.

Checked, not duplicates: #10 has the same title as a22 «Άγνωστοι θετικοί ακέραιοι» (id 7598900583205181567), but that is a different problem (65(x³y³+x²+y²)=81(xy³+1)), so only the title clashes (see TITLE 10). #22 vs a40 «Θετικό ακέραιο ζεύγος»: different problem (a/b − (a+1)/(b+1) = (a+2)/(b+2)). #16 (Contest Problem Book I), #20 (VIII) and #28 (IX) are different volumes. Book-list posts mo8/mo9/mo10 only mention the Contest Problem Book.

## TITLE 6: Όριο με επαναλαμβανόμενα ολοκληρώματα του ln x (Putnam 2008 B2)
## TITLE 8: Άθροισμα εμφωλευμένων απολύτων τιμών f(1)+…+f(55) (HMMT Νοέμβριος 2024)
## TITLE 9: Esame di Stato Ιταλίας: Θέματα Μαθηματικών Liceo Scientifico 1999–2024 (PDF)
## TITLE 10: Ένθετες ρίζες ίσες με a·cos(π/b): βρείτε τους θετικούς ακεραίους a, b
## TITLE 11: Τριγωνομετρική ανισότητα σε τρίγωνο: sinA/tanB + sinB/tanC + sinC/tanA ≥ 3/2
## TITLE 13: Putnam 1989 A3: οι ρίζες της 11z¹⁰ + 10iz⁹ + 10iz − 11 = 0 έχουν μέτρο 1
## TITLE 14: Ο Διαγωνισμός William Lowell Putnam: Η Πιο Απαιτητική Μαθηματική Δοκιμασία
## TITLE 17: 16ος Ημαθιώτικος Μαθητικός Διαγωνισμός «Κ. Καραθεοδωρή» 2025: Θέματα και λύσεις Α΄ Γυμνασίου
## TITLE 18: 85ος Πανελλήνιος Μαθητικός Διαγωνισμός στα Μαθηματικά «Ο Ευκλείδης» 2025: Θέματα και λύσεις
## TITLE 19: Επιτυχόντες 85ου Πανελλήνιου Μαθητικού Διαγωνισμού στα Μαθηματικά «Ο ΘΑΛΗΣ» 2024
## TITLE 21: Τριγωνομετρική ανισότητα σε τρίγωνο με εφαπτομένες μισών γωνιών (≥ 9/2)
## TITLE 22: Ακέραιες λύσεις της εξίσωσης a² + ab + b² = a²b²
## TITLE 23: Φυσικοί αριθμοί x, y με x⁵ = y⁵ + 10y³ + 20y + 1
## TITLE 24: Επαρχιακός διαγωνισμός Μαθηματικών Κύπρου 2024-25: Θέματα και λύσεις Α΄, Β΄ και Γ΄ Γυμνασίου
Notes: #9's «PAU» is a Spanish acronym (Prueba de Acceso a la Universidad), wrong for the Italian Esame di Stato. #24: missing space in «Β΄και». #7 and #16 have long English titles; Greek titles optional: #7 «Αμερικανικοί διαγωνισμοί AMC 8/10/12, AIME, USAMO, USAJMO: θέματα και λύσεις (AoPS)», #16 «The Contest Problem Book I (MAA, Salkind): προβλήματα και λύσεις (PDF)». No author names in titles, except book editors on covers.

## IMG 6
```
Έστω \(F_0(x)=\ln x\). Για \(n \ge 0\) και \(x \gt 0\), έστω \(F_{n+1}(x)=\int_0^x F_n(t)\,dt\). Να υπολογίσετε το
\[\lim_{n\to\infty}\frac{n!\,F_n(1)}{\ln n}.\]
```
Answer: \(-1\) (sympy: \(n!F_n(1)=-H_n\) for n=1..7, i.e. [-1, -3/2, -11/6, -25/12, …]; Kedlaya archive 2008.pdf "B2 Let F0(x) = ln x. For n ≥ 0 and x > 0, let Fn+1(x) = ∫0^x Fn(t) dt. Evaluate lim n!Fn(1)/ln n.")

## IMG 8
```
Harvard – MIT Tournament 2004
Αν
\[f(x)=\Big|\big|\cdots\big|\big|\,|x-1|-2\big|-3\cdots\big|-10\Big|,\]
να υπολογίσετε το άθροισμα των τιμών της συνάρτησης από \(x=1\) έως \(x=55\):
\[\sum_{x=1}^{55} f(x).\]
```
Answer: 285 (python; HMMT Nov 2024 official solution "= 285". The image's year 2004 is wrong: see DRAFT 8)

## IMG 10
```
Αν
\[\sqrt{8+\sqrt{32+\sqrt{768}}}=a\cos\frac{\pi}{b},\]
να βρείτε τους θετικούς ακεραίους \(a, b\).
```
Answer: \(a=4,\ b=24\) (mpmath: value 3.96577944549524… = 4cos(π/24); brute force a≤199, b≤1999 → only (4, 24))

## IMG 11
```
Δίνεται τρίγωνο \(ABC\) με \(A, B, C \ne \frac{\pi}{2}\). Να αποδείξετε ότι
\[\frac{\sin A}{\tan B}+\frac{\sin B}{\tan C}+\frac{\sin C}{\tan A}\ge \frac{3}{2}.\]
```
Answer: the inequality holds (10^6 random non-right triangles: minimum 1.5000009 near the equilateral triangle; equality for \(A=B=C=\frac{\pi}{3}\))

## IMG 13
```
Putnam 1989
\[11z^{10}+10iz^{9}+10iz=11 \implies |z|=1\]
```
Answer: all roots have \(|z|=1\) (numerical roots: all 10 moduli = 1.0)

## IMG 21
```
Δίνεται τρίγωνο \(ABC\). Να αποδείξετε ότι
\[\frac{\sin A}{\tan\frac{B}{2}}+\frac{\sin B}{\tan\frac{C}{2}}+\frac{\sin C}{\tan\frac{A}{2}}\ge \frac{9}{2}.\]
```
Answer: holds (random search over 300 000 triangles: minimum 4.50001; equality for the equilateral triangle, value 4.5)

## IMG 22
```
Αν
\[a^2+ab+b^2=a^2b^2,\]
να βρείτε τους ακεραίους \((a,b)\).
```
Answer: \((a,b)=(0,0),\ (1,-1),\ (-1,1)\) (brute force |a|,|b|≤300)

## IMG 23
```
Αν
\[x^5=y^5+10y^3+20y+1,\]
να βρείτε τους φυσικούς αριθμούς \(x, y\).
```
Answer: \((x,y)=(2,1)\), and also \((1,0)\) if \(0\) counts as a natural number (brute force y≤2999; for y≥2, y^5 \lt RHS \lt (y+1)^5 because (y+1)^5−RHS = 5y^4+10y^2−15y \gt 0)

## IMG 15 (optional; the image is a figure, not text)
```
Τοίχος με τμήματα αριθμημένα από \(1\) έως \(14\): πάνω σειρά \(1, 2, 3, 4, 5, 6, 7\), κάτω σειρά \(8, 9, 10, 11, 12, 13, 14\). Μπλε: \(1, 3, 5, 7, 9, 11, 13\). Πράσινα: \(2, 4, 6, 8, 10, 12, 14\).
```
Answer: Δ) \(A=B-7\) (A=49, B=56)

## DESC
- 0: Ζητείται το 2016ό δεκαδικό ψηφίο του αριθμού (45 + √2017)^2016, ένα κλασικό πρόβλημα με συζυγείς άρρητους.
- 1: Για σχετικά πρώτους θετικούς ακεραίους a, b ζητούνται οι κοινοί πρώτοι παράγοντες εκφράσεων με το a^2017 + b^2017.
- 2: Άθροισμα αντιστρόφων των αριθμών με ψηφία μόνο 1 ή 2: πλήθος n-ψήφιων στοιχείων, απόδειξη ότι S ≤ 3 και φράγματα.
- 3: Μηχανή που προσθέτει 3 στους περιττούς και 5 στους άρτιους: ποια έξοδος προκύπτει από το 15 μετά από 53 χρήσεις;
- 4: Πρόβλημα μέσων όρων σελίδων από τον διαγωνισμό «Ευκλείδης» 2020 Β΄ Λυκείου: πόσες σελίδες είχε το βιβλίο του Γιάννη;
- 5: Σύνδεσμος προς το επίσημο αρχείο προβλημάτων, λύσεων και αποτελεσμάτων του Harvard-MIT Mathematics Tournament.
- 6: Πρόβλημα Putnam: επαναλαμβανόμενα ολοκληρώματα του ln x και υπολογισμός του ορίου n!F_n(1)/ln n.
- 7: Σύνδεσμος προς τη συλλογή του AoPS με θέματα και λύσεις των αμερικανικών διαγωνισμών AMC, AIME, USAMO και άλλων.
- 8: Άθροισμα των τιμών μιας συνάρτησης με εμφωλευμένες απόλυτες τιμές για x από 1 έως 55, από το HMMT.
- 9: Συλλογή σε PDF με τα θέματα Μαθηματικών των ιταλικών εξετάσεων Esame di Stato του Liceo Scientifico, 1999–2024.
- 10: Ένθετη τετραγωνική ρίζα γράφεται στη μορφή a·cos(π/b): ζητούνται οι θετικοί ακέραιοι a και b.
- 11: Να αποδειχθεί ότι σε τρίγωνο χωρίς ορθή γωνία ισχύει sinA/tanB + sinB/tanC + sinC/tanA ≥ 3/2.
- 12: Αφίσα του 7ου Διαγωνισμού Μαθηματικών Ικανοτήτων «Πυθαγόρας» της ΕΜΕ, το Σάββατο 15 Μαρτίου 2025.
- 13: Πρόβλημα Putnam 1989: αν 11z^10 + 10iz^9 + 10iz = 11, να αποδειχθεί ότι ο μιγαδικός z έχει μέτρο 1.
- 14: Παρουσίαση του διαγωνισμού Putnam: ιστορία, διεξαγωγή, δώδεκα προβλήματα των 10 μονάδων και βαθμολογία ομάδων.
- 15: Τοίχος με μπλε και πράσινα τμήματα από 1 έως 14: ποια σχέση συνδέει το άθροισμα A των μπλε με το B των πράσινων;
- 16: Το βιβλίο The Contest Problem Book του MAA σε PDF, με προβλήματα και λύσεις από τους ετήσιους σχολικούς διαγωνισμούς.
- 17: Θέματα και λύσεις της Α΄ Γυμνασίου από τον 16ο Ημαθιώτικο Μαθητικό Διαγωνισμό «Κ. Καραθεοδωρή» 2025 σε αρχείο PDF.
- 18: Τα θέματα του 85ου Πανελλήνιου διαγωνισμού «Ευκλείδης» 2025 σε PDF και σύνδεσμος προς τις λύσεις στο mathematica.gr.
- 19: Ανακοίνωση των επιτυχόντων του 85ου Πανελλήνιου Μαθητικού Διαγωνισμού «Ο Θαλής» της 8ης Νοεμβρίου 2024.
- 20: Το βιβλίο The Contest Problem Book VIII του MAA με τα θέματα και τις λύσεις του AMC 10 της περιόδου 2000–2007.
- 21: Να αποδειχθεί ότι σε κάθε τρίγωνο το άθροισμα sinA/tan(B/2) + sinB/tan(C/2) + sinC/tan(A/2) είναι τουλάχιστον 9/2.
- 22: Ζητούνται όλα τα ζεύγη ακεραίων (a, b) που ικανοποιούν την εξίσωση a² + ab + b² = a²b².
- 23: Ζητούνται οι φυσικοί αριθμοί x, y που ικανοποιούν την εξίσωση x⁵ = y⁵ + 10y³ + 20y + 1.
- 24: Θέματα και λύσεις του επαρχιακού διαγωνισμού Μαθηματικών Α΄, Β΄ και Γ΄ Γυμνασίου της Κύπρου, Νοέμβριος 2024.
