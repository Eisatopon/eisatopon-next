# md10 report — group CD (posts 25–49)

Computations: md10CD_math.py, md10CD_37.py, md10CD_38.py, md10CD_edits.py (all OLD verified with content.count(OLD)==1: "ALL OK").

## 25 — Ο Πέτρος κυνηγά τον Χάρη
No change. Check: (17,39) lies on y=2x+5 (True); distance 17√5; t = 17√5/2 − 17√5/3 = 17√5/6 ≈ 6.336 (md10CD_math.py: "25 t= 17*sqrt(5)/6 6.33552593624940 on line? True"). No answer in post.

## 26 — Περιβόλι (SMT 2013)
No change. Brute force: "26 min (40, 2, 7, 1)". Official SMT 2013 General Test, Problem 18 (web.stanford.edu/group/sumo/pdfs/smt2013/general-solutions.pdf): "Caroline wants to plant 10 trees in her orchard. Planting n apple trees requires n2 square meters, planting n apricot trees requires 5n square meters, and planting n plum trees requires n3 square meters... Answer: 40". Statement matches (name changed to Λυδία).

## 27 — Πρώτο δεκαδικό
Math OK: sum = 50502019/10000 = 5050.2019, first decimal digit 2. Duplicate → see DUP.

## 28 — Κινητά τηλέφωνα
OLD:
```
Μια επιχείρηση $p$ ίδια κινητά
```
NEW:
```
Μια επιχείρηση αγόρασε $p$ ίδια κινητά
```
Evidence: verb missing (sentence ungrammatical; "συνολικό κόστος" shows it bought them). Math: 200(p−2) − m/p = 1800 ⇒ m = p(200p − 2200), needs p > 11, smallest prime p=13 ⇒ m=5200 (md10CD_math.py: "28 (5200, 13)").

OLD:
```
κέρδος $200$ ευρώ ανά συσκευή</div>
```
NEW:
```
κέρδος $200$ ευρώ ανά συσκευή.</div>
```
Evidence: missing full stop (text dump shows "συσκευήΤο συνολικό").

## 29 — max M
No change to text. 1−2s²+s on s∈[−1,1] has max 9/8 (s=1/4), so M ≤ 9/8·888 = 999 → M=999 (md10CD_math.py: "29 range [9/8, -2, 0] Mmax 999"). Note: Greek Μ inside math ($Μ$) — renders the same; left as is.

## 30 — Australian Mathematics Competition AMC Past Papers 2019
The five PDFs (all HTTP 200, application/pdf) are NOT 2019 past papers: each is "AMC PRACTICE QUESTIONS AND SOLUTIONS" Set 1, 3–4 pages, 6 questions each labelled "2014 I5", "2014 J5", "2014 MP5", "2014 S6", "2014 UP5"…, footer "Copyright © 2014, 2019 Australian Mathematics Trust … (Set1)" (pdftotext of the downloaded files). Also a stray "2" outside the link breaks the last label.
OLD:
```
2019 Australian Mathematics Competition AMC Intermediate Years 9 and 10&nbsp;
```
NEW:
```
AMC Practice Questions and Solutions (Set 1): Intermediate (Years 9–10)
```
OLD:
```
2019 Australian Mathematics Competition AMC Juniors Years 7 and 8&nbsp;
```
NEW:
```
AMC Practice Questions and Solutions (Set 1): Junior (Years 7–8)
```
OLD:
```
2019 Australian Mathematics Competition AMC Middle Primary Years 3 and 4&nbsp;
```
NEW:
```
AMC Practice Questions and Solutions (Set 1): Middle Primary (Years 3–4)
```
OLD:
```
2019 Australian Mathematics Competition AMC Senior Years 11 and 12&nbsp;
```
NEW:
```
AMC Practice Questions and Solutions (Set 1): Senior (Years 11–12)
```
OLD:
```
<li>2<a 
```
NEW:
```
<li><a 
```
OLD:
```
019 Australian Mathematics Competition AMC Upper Primary Years 5 - 6 and 7&nbsp;
```
NEW:
```
AMC Practice Questions and Solutions (Set 1): Upper Primary (Years 5–6)
```
Evidence: PDF headers "AMC PRACTICE QUESTIONS AND SOLUTIONS / Intermediate|Junior|Middle Primary|Senior|Upper Primary"; file names "...Set1-Upper-primary-yr5-6.pdf" etc.; years of questions all 2014. (OLD "<li>2<a " has a trailing space.)

## 31 — Toggle συνάρτηση (AMC Senior 2008)
No change. a+b+c=2, 4a+2b+c=3, 9a+3b+c=1 ⇒ a=−3/2, b=11/2, c=−2 → answer A) −2 (md10CD_math.py: "31 {a: -3/2, b: 11/2, c: -2}").

## 32 — bccbdc (Paul Erdős Math Challenge 2021)
Image-only statement → IMG. Brute force over digits with \(\overline{bb}\) as two-digit exponent: unique solution a=3, b=1, c=7, d=4, i.e. 3^11 = 177147 (md10CD_math.py: "32 bb concat 3 1 7 4"; reading b·b gives no solution).

## 33 — Μελέτη με γυαλιά
No change. (g+1)/(n+1)=1/4, (g−1)/(n−1)=1/5 ⇒ g=7, n=31 (md10CD_math.py: "33 {g: 7, n: 31}"). Answer 31.

## 34 — Μαθήματα Μαθηματικού Εμπλουτισμού 2023 (UCD)
OLD:
```
Τα μαθήματά μας διεξάγονται
```
NEW:
```
Τα μαθήματα διεξάγονται
```
Evidence: first-person text copied from UCD's site ("μας") does not fit the blog. Links: all 7 ucd.ie URLs return 403 "Request blocked" (CloudFront bot block, same body for the /about/ page); Wayback API was "Temporarily Offline". A web search shows the index page https://www.ucd.ie/mathstat/newsandevents/events/mathsenrichment/lecturenotes/lecturenotes2023 still indexed with the same topics/dates (23 Jan Modular Arithmetic, 28 Jan Diophantine Equations, 11 Feb Geometry + Pigeonhole Principle) → links most likely alive; see UNVERIFIED.

## 35 — Πολυωνυμικός βαθμός
OLD:
```
$$f(χ^2+χ+1)=f(χ)g(χ)$$
```
NEW:
```
$$f(x^2+x+1)=f(x)g(x)$$
```
Evidence: Greek χ in the formula but the text says «για κάθε πραγματικό $x$». Statement is true (a real root r gives the strictly larger root r²+r+1>r, an infinite chain; so f has no real roots, even degree). Title has a leading space → TITLE.

## 36 — Μετροταινίας σημάδια
OLD:
```
μεταξύ μεταξύ
```
NEW:
```
μεταξύ
```
Evidence: doubled word. Math: short (¼, ¾) marks = 2 per inch: (a) 12, (b) 804 (md10CD_math.py: "36 12 804").

## 37 — Ισογώνια εξάγωνα
OLD:
```
$120^ο$
```
NEW:
```
$120^\circ$
```
Evidence: Greek omicron used as degree sign. Math: equiangular hexagon ⇔ a1+a2=a4+a5, a2+a3=a5+a6; sides 1..6: 666 labelled, 126 non-congruent (rotations+reflections), 161 up to rotation only (md10CD_37.py: "labelled 666 / up to rot+refl 126 rot only 161"); both pictured hexagons (4,2,6,1,5,3) and (4,3,4,3,4,3) satisfy the conditions. Source: 2012 UNC (UNCO) Math Contest II, Problem 10 ("How many distinct (i.e., non-congruent) integer equiangular hexagons have no side length greater than 6?") — answer 126; AoPS answer key not reachable (403/503).

## 38 — Βοσκότοπος VACHE
No text change. Grid read by pixel analysis of 38_00.jpg (grid lines every ~21.4 px): V(0,6), A(2,2), C(8,0), H(13,4), E(8,9); M(9,4), U(6,6) (y downward). Pentagon 68.5 cells, triangle 6.5 cells → 62 cells × 400 m² = 24800 m² (md10CD_38.py: "68.5 6.5 62.0 24800.0 m^2"). Title contains broken word "π εριέχει" and is the whole first sentence → TITLE.

## 39 — Διαφορετικοί ΦΠΑ
OLD:
```
Algebrαnburg
```
NEW:
```
Algebraburg
```
Evidence: Greek α inside Latin word and inconsistent with "Algebraburg" earlier. Math: P = 287.5/1.15 = 250; 250·1.08·1.05 = 283.5 λίρες (md10CD_math.py: "39 250 567/2").

## 40 — Τηλεφωνικό καλώδιο
OLD:
```
$Α, Β$ και $C$
```
NEW:
```
$A, B$ και $C$
```
OLD:
```
Το κομμάτι $ΑΒ$ αντιστοιχεί
```
NEW:
```
Το κομμάτι $AB$ αντιστοιχεί
```
OLD:
```
Αν τυλίξει το κομμάτι $ΑΒ$
```
NEW:
```
Αν τυλίξει το κομμάτι $AB$
```
Evidence: Greek capitals Α, Β mixed with Latin C, AC, BC; the figure labels A, B, C in Latin. Math: BC = 1/6 − 1/15 = 1/10; turns = 2·(1/10)/(1/15) = 3 (md10CD_math.py: "40 3").

## 41 — Τρία χωριά (Kangaroo 2021)
No change. y+z=x+1, x+z=y+5, x+y=z+7 ⇒ x=6, y=4, z=3 → shortest 3 km, (C) (md10CD_math.py: "41 {X: 6, Y: 4, Z: 3}"). Title should be descriptive → TITLE.

## 42 — Baltic Way 2022
Drive file alive: title "BalticWay2022eng.pdf"; PDF text "Baltic Way Tromsø Romsa 12. November 2022 … Version: English". Duplicate → see DUP.

## 43 — Αμερικανική σημαία
OLD:
```
ρίγες σε ίση απόσταση μεταξύ τους
```
NEW:
```
ρίγες ίσου πλάτους
```
OLD:
```
Ποιο μέρος της σημαίας είναι οι λευκές ρίγες;
```
NEW:
```
Ποιο μέρος της σημαίας είναι οι λευκές ρίγες; (Το μπλε ορθογώνιο καλύπτει τις επτά πάνω ρίγες και το $40\%$ του μήκους της σημαίας.)
```
Evidence: Wikipedia raw "Flag_of_the_United_States": "thirteen horizontal stripes, alternating red and white starting with red"; "Hoist (height) of the canton ("union"): C = 0.5385 (A × 7/13, spanning seven stripes)"; "Fly (width) of the canton: D = 0.76 (B × 2/5, two-fifths of the flag width)" (the image also shows 40%). Without this data the question cannot be solved from the text. Answer: top 7 stripes contain 3 white ones, so white = (3 + 3·0.6)/13 = 24/65 ≈ 36,9% (md10CD_math.py: "43 24/65").

## 44 — Τιμή παράστασης
OLD:
```
$𝑝(𝑥) = 𝑥^4 + 𝑎𝑥^3 + 𝑏𝑥^2 + 𝑐𝑥 + 𝑑$
```
NEW:
```
$p(x) = x^4 + ax^3 + bx^2 + cx + d$
```
OLD:
```
$𝑝(1) = 841$, $𝑝(2) = 1682$
```
NEW:
```
$p(1) = 841$, $p(2) = 1682$
```
OLD:
```
$𝑝(3) = 523$
```
NEW:
```
$p(3) = 523$
```
OLD:
```
$\dfrac{p(9)+p(-5) - 2}{-8}$
```
NEW:
```
$\dfrac{p(9)+p(-5) - 4}{-16}$
```
Evidence: Unicode math-italic letters (𝑝, 𝑥 …) inside LaTeX. The expression as posted gives the non-integer 44967/4; p(9)+p(−5) = −89932 (independent of the free root). The original problem (freemathhelp.com forum thread "Let p(x) = x^4 + ax^3 + bx^2 + cx + d … p(1) = 841, p(2) = 1682, p(3) = 523"), post #31 by Dr.Peterson: "\dfrac{q(7)+q(-7)-4}{-16} … =\dfrac{2(-44966)-4}{-16}=5621" and post #29 "minus that with 4 and divide by -16 giving 5621". Recomputed: (p(9)+p(−5)−4)/(−16) = 5621 (python/sympy output "5621").

## 45 — Κέρκυρα «ΚΩΣΤΑΣ ΖΕΡΒΟΣ» (2018–2022)
Drive check (/view): 1JgmjGsnuREOtE2NpKLqcOwJrHnCcs_Pl 200 "5ος Διαγωνισμός Κώστας Ζερβός.pdf" (PDF: "ΠΑΡΑΡΤΗΜΑ ΚΕΡΚΥΡΑΣ … 11 Νοεμβρίου 2022 5ος ΤΟΠΙΚΟΣ ΔΙΑΓΩΝΙΣΜΟΣ ΣΤΑ ΜΑΘΗΜΑΤΙΚΑ ❝ΚΩΣΤΑΣ ΖΕΡΒΟΣ❞"); the other four (2021, 2020, 2019, 2018) return 401 (restricted). → DEADLINKS + DRAFT.

## 46 — ΠΥΘΑΓΟΡΑΣ Γυμνασίου 2021
Drive alive: "2021_PYTAGORAS_GYMNASIO.pdf", 22 pages, "ΕΛΛΗΝΙΚΗ ΜΑΘΗΜΑΤΙΚΗ ΕΤΑΙΡΕΙΑ … ΠΥΘΑΓΟΡΑΣ … ΘΕΜΑΤΑ & ΛΥΣΕΙΣ ΓΥΜΝΑΣΙΟΥ", date 3-4-2021. OK.

## 47 — Δυναμοπαράσταση
OLD:
```
>Aν</div>
```
NEW:
```
>Αν</div>
```
OLD:
```
$$(72 + 24^2 )^4 × (52 + 10^2 )^5
```
NEW:
```
$$(7^2 + 24^2 )^4 × (5^2 + 10^2 )^5
```
Evidence: Latin A in «Aν». Exponents lost: as posted the product = 2^27·3^16·5^36·19^5, not a power of 5; with 7², 5²: 625=5⁴, 125=5³, 15625=5⁶ ⇒ product = 5^67, n = 67 (md10CD_math.py: "47 {5: 67} {2: 27, 3: 16, 5: 36, 19: 5}").

## 48 — «Ίππαρχος» 2023 Α΄ Γυμνασίου
OLD:
```
διοργανώει
```
NEW:
```
διοργανώνει
```
OLD:
```
Δωδεκανήσου  της
```
NEW:
```
Δωδεκανήσου της
```
Evidence: typo, double space. Drive file alive: "Θέματα_ΙΠΠΑΡΧΟΣ_18_2_2023.pdf", PDF "ΤΕΛΙΚΟΣ ΔΙΑΓΩΝΙΣΜΟΣ ΜΑΘΗΜΑΤΙΚΩΝ Α΄ ΓΥΜΝΑΣΙΟΥ 2022-2023 «Ο ΙΠΠΑΡΧΟΣ» Σάββατο 18 Φεβρουαρίου 2023" — matches the title. Solutions link (blogs.sch.gr) not checkable: see UNVERIFIED. Title has a trailing space.

## 49 — ΠΥΘΑΓΟΡΑΣ Δημοτικού 2021
Drive alive: "2021_PYTH_.pdf", 21 pages, "ΘΕΜΑΤΑ & ΛΥΣΕΙΣ ΔΗΜΟΤΙΚΟΥ … ΤΑ ΘΕΜΑΤΑ ΤΗΣ Β΄ ΔΗΜΟΤΙΚΟΥ 2021 … Γ΄ και Δ΄ ΔΗΜΟΤΙΚΟΥ 2021". OK.

## IMG 32
```
Βρείτε τα ψηφία \(a, b, c\) και \(d\) έτσι ώστε: \[a^{\overline{bb}} = \overline{bccbdc}\]
```
Answer: \(a=3,\ b=1,\ c=7,\ d=4\), αφού \(3^{11} = 177147\).

## DUP 27 ta9#46
md10#27 «🏅 Διαγωνισμοί: Πρώτο δεκαδικό» (2023-05-20) has the same statement word for word as ta9#46 «🔢 Θεωρία Αριθμών: Πρώτο δεκαδικό» (id 5451962374999742661, 2023-04-06, already reviewed and improved in ta9/new-content.json). KEEP ta9#46, DELETE md10#27. Note: a third copy, ta10#38 (id 5275982027640107485, 2022-09-14, same sum, slightly different wording) is not marked in ta10/skip.json.

## DUP 42 mo3
md10#42 (one Drive PDF with the Baltic Way 2022 problems, English title, no text) is covered by the mo3 archive post «Baltic Way Mathematical Contests | Problems with Solutions (1990 - 2023)» (id 4432537958219223977), which has a "Baltic Way 2022 (Tromsø, Norway)" row with links to bw22eng.pdf and bw22_res.pdf (plus mo6 «Baltic Way … 1990 - 2023»). KEEP mo3 (4432537958219223977), DELETE md10#42.

## DEADLINKS 45
https://drive.google.com/file/d/1Cg-FRjGGXF4pHfpsBkspA8HMMnH1LIl_/view (4ος 2021) — 401
https://drive.google.com/file/d/102vjdQ3ihxKdk5ZEOOy-1N9jIDwV3v7d/view (3ος 2020) — 401
https://drive.google.com/file/d/1JzX0snjwuxCNgYXGC3wZLibx_jI1zetq/view (2ος 2019) — 401
https://drive.google.com/file/d/1ow8JHikUXCfRKYsGSIzthcDRVtKL5YqL/view (1ος 2018) — 401
Searched for replacements («Κώστας Ζερβός» διαγωνισμός Κέρκυρα, ΕΜΕ Παράρτημα Κέρκυρας θέματα 2019–2021): nothing found.

## DRAFT 45
4 of the 5 files (2018–2021) are restricted (401) and no replacement was found; only the 2022 (5ος) file opens. The title «(2018 - 2022)» no longer fits. Either keep it as a 2022-only post (remove the four dead links, retitle) or DEAD.

## UNVERIFIED
- 34: ucd.ie links (7) all 403 bot block from here; Wayback offline. Search shows the lecturenotes2023 index page still exists with the same topics → probably alive, not confirmed.
- 48: blogs.sch.gr solutions PDF: connection reset by peer (curl, retried with pauses) and 503 via WebFetch → not checked.
- 32: source «Paul Erdős International Math Challenge 2021» not found by web search ("bccbdc"); the solution is unique by brute force anyway.
- 41: attribution «KANGOUROU 2021 Level 7-8» not found by search (Downend/Uphill/Middleton); math is self-consistent.
- 31: attribution AMC Senior 2008 not checked against an official paper (no accessible source found); math checked.
- 37: AoPS answer key for UNC 2012 II P10 not reachable (403/503); 126 is from my own count.

## TITLE 29: 🧮 Άλγεβρα: Μέγιστος ακέραιος M ώστε η συν²x − ημ²x + ημx = M/888 να έχει λύση
## TITLE 30: Australian Mathematics Competition (AMC): Ερωτήσεις εξάσκησης με λύσεις, Set 1 (pdf)
## TITLE 31: 🏅 Διαγωνισμοί: Τετραγωνική συνάρτηση με f(1)=2, f(2)=3, f(3)=1 (AMC 2008)
## TITLE 32: 🏅 Διαγωνισμοί: Βρείτε τα ψηφία a, b, c, d στην ισότητα a^bb = bccbdc
## TITLE 35: Πολυωνυμικός βαθμός: Αν f(x²+x+1) = f(x)g(x), ο βαθμός του f είναι άρτιος
## TITLE 38: 🏅 Βοσκότοπος: Εμβαδόν πενταγωνικού βοσκότοπου με τριγωνική λιμνούλα
## TITLE 41: 🏅 Διαγωνισμοί: Τρία χωριά και η συντομότερη απευθείας διαδρομή (Kangaroo 2021)
## TITLE 42: Baltic Way 2022: Τα θέματα του διαγωνισμού (pdf)
## TITLE 44: 🧮 Άλγεβρα: Τιμή παράστασης από τιμές πολυωνύμου τέταρτου βαθμού
## TITLE 48: Παράρτημα ΕΜΕ Δωδεκανήσου: Θέματα και λύσεις του διαγωνισμού «Ίππαρχος» 2023, Α΄ Γυμνασίου

## DESC
- 25: Ο Χάρης τρέχει πάνω στην ευθεία y = 2x + 5 και ο Πέτρος τον φτάνει στο (17, 39). Πόσα δευτερόλεπτα αργότερα ξεκίνησε ο Πέτρος;
- 26: Πρόβλημα από το Stanford Math Tournament 2013: ο ελάχιστος χώρος για 10 μηλιές, βερικοκιές και δαμασκηνιές με διαφορετικές απαιτήσεις.
- 27: Ποιο είναι το πρώτο ψηφίο μετά την υποδιαστολή στο άθροισμα 1,002019 + 2,002019 + … + 100,002019;
- 28: Μια επιχείρηση πουλά p κινητά, δύο από αυτά στη μισή τιμή κόστους, και κερδίζει 1800 ευρώ. Ποια είναι η μικρότερη τιμή του m;
- 29: Ποιος είναι ο μεγαλύτερος θετικός ακέραιος M για τον οποίο η τριγωνομετρική εξίσωση συν²x − ημ²x + ημx = M/888 έχει λύση;
- 30: Σύνδεσμοι σε pdf με ερωτήσεις εξάσκησης και λύσεις του Australian Mathematics Competition για όλες τις κατηγορίες, από το Δημοτικό ως το Λύκειο.
- 31: Μια τετραγωνική συνάρτηση f με f(1)=2, f(2)=3 και f(3)=1 (toggle συνάρτηση). Βρείτε τον σταθερό όρο c· πρόβλημα από το AMC Senior 2008.
- 32: Βρείτε τα ψηφία a, b, c, d για τα οποία ο αριθμός a υψωμένος στο διψήφιο bb δίνει τον εξαψήφιο bccbdc (Paul Erdős Math Challenge 2021).
- 33: Ένας φοιτητής με γυαλιά μπαίνει ή βγαίνει από τη βιβλιοθήκη και το κλάσμα γίνεται 1/4 ή 1/5. Πόσοι φοιτητές ήταν στη βιβλιοθήκη;
- 34: Σημειώσεις των μαθημάτων Μαθηματικού Εμπλουτισμού 2023 του University College Dublin: αριθμοθεωρία, διοφαντικές εξισώσεις, γεωμετρία, ανισότητες, περιστερώνας.
- 35: Αν τα πολυώνυμα f, g ικανοποιούν f(x²+x+1) = f(x)g(x) για κάθε πραγματικό x, να αποδείξετε ότι ο βαθμός του f είναι άρτιος.
- 36: Πόσα κοντά σημάδια (τέταρτα της ίντσας) υπάρχουν σε μια μετροταινία από την 1η ως την 7η ίντσα και από την 11η ως την 413η;
- 37: Πόσα διαφορετικά ακέραια ισογώνια εξάγωνα, με όλες τις γωνίες 120° και πλευρές το πολύ 6, υπάρχουν;
- 38: Ένας πενταγωνικός βοσκότοπος σε τετραγωνισμένο χαρτί με τριγωνική λιμνούλα. Πόσο εμβαδόν μένει για τις αγελάδες;
- 39: Το ίδιο βιβλίο με φόρο 15% στη μία πόλη και με διαδοχικούς φόρους 8% και 5% στην άλλη. Πόσο πλήρωσε ο Φρίξος;
- 40: Σε ένα καλώδιο με κόμπους A, B, C, το AB κάνει δύο στροφές γύρω από έναν κορμό. Πόσες στροφές κάνει το κομμάτι BC;
- 41: Τρία χωριά, οι παρακάμψεις τους και η πιο κοντινή απευθείας διαδρομή: ένα πρόβλημα πολλαπλής επιλογής από το Kangaroo 2021.
- 42: Τα θέματα του διεθνούς μαθηματικού διαγωνισμού Baltic Way 2022 (Tromsø, Νορβηγία) σε αρχείο pdf, στα αγγλικά.
- 43: Η αμερικανική σημαία έχει 13 ρίγες και ένα μπλε ορθογώνιο με 50 αστέρια. Ποιο μέρος της επιφάνειάς της καλύπτουν οι λευκές ρίγες;
- 44: Για το πολυώνυμο p(x) = x⁴ + ax³ + bx² + cx + d με γνωστά p(1), p(2), p(3), βρείτε την τιμή μιας παράστασης με τα p(9) και p(−5).
- 45: Θέματα και λύσεις του Τοπικού Διαγωνισμού Μαθηματικών «Κώστας Ζερβός» του Παραρτήματος Κέρκυρας της ΕΜΕ, από το 2018 ως το 2022.
- 46: Τα θέματα και οι λύσεις του διαγωνισμού μαθηματικών ικανοτήτων «Πυθαγόρας» 2021 της ΕΜΕ για την Α΄, Β΄ και Γ΄ Γυμνασίου, σε pdf.
- 47: Αν το γινόμενο δυνάμεων αθροισμάτων τετραγώνων ισούται με 5 στη n, ποια είναι η τιμή του n;
- 48: Θέματα και λύσεις του τελικού διαγωνισμού «Ίππαρχος» 2023 της ΕΜΕ Δωδεκανήσου για την Α΄ Γυμνασίου (18 Φεβρουαρίου 2023).
- 49: Τα θέματα και οι λύσεις του διαγωνισμού μαθηματικών ικανοτήτων «Πυθαγόρας» 2021 της ΕΜΕ για τις τάξεις Β΄ έως ΣΤ΄ Δημοτικού, σε pdf.
