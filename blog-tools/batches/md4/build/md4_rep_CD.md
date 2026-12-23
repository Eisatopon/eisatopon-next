## 25 — Αθλητικά παπούτσια (AMC 8 2024 #19)
OLD:
```
\textbf{(D ) }
```
NEW:
```
\textbf{(D) }
```
Evidence: Typo in answer label «(D )». Problem/answer: md4CD_math.py → "25 4/15" (9 red, 10 high, min red-high = 9+10-15 = 4) = (C). WebSearch: AoPS wiki «2024 AMC 8 Problems/Problem 19», keyed answer C 4/15.

## 25 — Αθλητικά παπούτσια (AMC 8 2024 #19)
OLD:
```
\textbf{(A)} 0
```
NEW:
```
\textbf{(A) } 0
```
Evidence: Uniform spacing with the other labels «\textbf{(B) } …».

## 25 — Αθλητικά παπούτσια (AMC 8 2024 #19)
OLD:
```
αποτελούν ένα μέρος της συλλογής. Ποια είναι η ελάχιστη δυνατή τιμή αυτού του μέρους;
```
NEW:
```
αποτελούν ένα κλάσμα της συλλογής. Ποια είναι η ελάχιστη δυνατή τιμή αυτού του κλάσματος;
```
Evidence: Original AMC wording asks for a "fraction" of the collection (AoPS 2024 AMC 8 Problem 19: "smallest possible fraction"); «μέρος … τιμή αυτού του μέρους» is unclear.

## 25 — Αθλητικά παπούτσια (AMC 8 2024 #19)
OLD:
```
vertical-align: inherit;">AMC 8 2024<
```
NEW:
```
vertical-align: inherit;">AMC 8 2024, Πρόβλημα 19<
```
Evidence: Problem number: WebSearch → artofproblemsolving.com/wiki/index.php/2024_AMC_8_Problems/Problem_19 (Jordan, 15 pairs of sneakers).

## 26 — FLYFLY/BUGBUG (AMC 8 2024 #15)
OLD:
```
Tα γράμματα
```
NEW:
```
Τα γράμματα
```
Evidence: Latin T (U+0054) in a Greek word (script scan: «26 content 'Tα'»). Math check: md4CD_math.py → "26 FLY 123 984 sum 1107" = (C).

## 26 — FLYFLY/BUGBUG (AMC 8 2024 #15)
OLD:
```
#990000;">AMC 8 2024<
```
NEW:
```
#990000;">AMC 8 2024, Πρόβλημα 15<
```
Evidence: WebSearch → AoPS wiki «2024 AMC 8 Problems/Problem 15», answer 1107 (C).

## 29 — COMPENDIUM AMC 8
OLD:
```
Click on the image.
```
NEW:
```
Κάντε κλικ στην εικόνα.
```
Evidence: English text in a Greek post; same phrase as #28 «Κάντε κλικ στην εικόνα.» Drive link alive: 200, title «CompendiumAMC8.pdf - Google Drive».

## 32 — Τοπικοί διαγωνισμοί Α΄ Γυμνασίου
OLD:
```
/view?fbclid=IwY2xjawGzpB9leHRuA2FlbQIxMAABHXDBSOrxLAq24fH_Og5B7SvtD0wdBmgnzDIsEZGUCGtM_rVrtKQNcSS5zQ_aem_9dtnQcnmQoeTFMTUaOhpjQ"
```
NEW:
```
/view"
```
Evidence: Facebook tracking parameter in the Drive link. Clean link checked: https://drive.google.com/file/d/1tZFPM73zWaEjMOItt2Suprdh1W7GVYM3/view → 200, «Θέματα Τοπικών Μαθηματικών Διαγωνισμών.pdf - Google Drive» (309 pages, PDF by perikentro).

## 33 — Θαλής 2022 συμπληρωματικός Α΄ Λυκείου
OLD:
```
<div>τραπέζιο $AB
```
NEW:
```
<div>Δίνεται τραπέζιο $AB
```
Evidence: Missing verb; source mathematica.gr t=76754: «Δίνεται τραπέζιο  τέτοιο ώστε  και».

## 33 — Θαλής 2022 συμπληρωματικός Α΄ Λυκείου
OLD:
```
ισχύει ότι A\Delta=AE.
```
NEW:
```
ισχύει ότι $A\Delta=AE$.
```
Evidence: Raw LaTeX outside delimiters (renders as text "A\Delta=AE"). Geometry checked numerically (md4CD_geo, 3000 random trapezia with BΓ=ΓΔ, AΔ=AE): «33 configs 3000 max |AG-DZ| 3.4e-13», so the statement AΓ=ΔZ holds.

## 33 — Θαλής 2022 συμπληρωματικός Α΄ Λυκείου
OLD:
```
Oι μη παράλληλες
```
NEW:
```
Οι μη παράλληλες
```
Evidence: Latin O (U+004F) in «Oι» (script scan).

## 33 — Θαλής 2022 συμπληρωματικός Α΄ Λυκείου
OLD:
```
Nα αποδείξετε
```
NEW:
```
Να αποδείξετε
```
Evidence: Latin N (U+004E) in «Nα» (script scan).

## 33 — Θαλής 2022 συμπληρωματικός Α΄ Λυκείου
OLD:
```
Nα προσδιορίσετε
```
NEW:
```
Να προσδιορίσετε
```
Evidence: Latin N (U+004E) in «Nα» (script scan). Problem 3 check: md4CD_math.py → "33P3 [2] True" (only A=2, with a=β). Problem 1: unique real solution (x,y)=(1,2) ("33P1 {x: 1, y: 2}", value 0, Hessian det 400>0).

## 34 — Θαλής 2022 συμπληρωματικός Β΄ Λυκείου
OLD:
```
το ευθύγραμμο τμήμα \(\Gamma\Delta\) στο σημείο \(Z\)
```
NEW:
```
το ευθύγραμμο τμήμα \(B\Delta\) στο σημείο \(Z\)
```
Evidence: As written the statement is impossible: the bisector of angle A passes through A, which lies on line AΓΔ, so it cannot meet segment ΓΔ at another point. The ARNOS solution of this paper (arnos.gr «Θαλής-Β-Λυκείου-2o-2022-ΛΥΣΕΙΣ-ΑΡΝΟΣ.pdf») uses Z on BΔ: «Εστω Η το μέσο του … Από Θαλή το Ζ μέσον του ΒΗ … Αρα ΒΖ=ΖΗ=ΗΔ … 2ΓΖ=ΖΗ+ΗΔ=ΖΔ» and «Η ΑΖ είναι διχοτόμος … θεώρημα των διχοτόμων … =2». Numeric check with Z = AE ∩ BΔ: «34 DZ/ZG 2.0» for three apex angles. (mathematica.gr t=76760 has the same «ΓΔ» typo.) Other problems: P1 = 2021 (sympy: (a+b)(b+c)(c+a)/abc − [(a+b+c)(1/a+1/b+1/c) − 1] = 0; ARNOS: «= 2022 − 1 = 2021»); P3 values A ∈ {1,2,3,4,5,6} ("34P3" dict keys).

## 39 — Πυθαγόρεια γωνία (Project Euler 904)
OLD:
```
ελαχιστοποιώντας την απόλυτη διαφορά
```
NEW:
```
που ελαχιστοποιεί την απόλυτη διαφορά
```
Evidence: Grammar («ελαχιστοποιώντας» → relative clause), matching Project Euler 904: «the right-angled triangle minimizing the absolute difference».

## 39 — Πυθαγόρεια γωνία (Project Euler 904)
OLD:
```
επιλέγεται το τρίγωνο με το μέγιστο εμβαδόν.&nbsp;
```
NEW:
```
επιλέγεται το τρίγωνο με το μέγιστο εμβαδόν. Όλες οι γωνίες μετρώνται σε μοίρες.&nbsp;
```
Evidence: Sentence missing from the translation. projecteuler.net/minimal=904: «All angles in this problem are measured in degrees.»

## 39 — Πυθαγόρεια γωνία (Project Euler 904)
OLD:
```
$F(45000, 10^{10})$.</div>
```
NEW:
```
$F(45000, 10^{10})$.</div><div style="text-align: right;"><b><span style="color: #990000;">Project Euler, Πρόβλημα 904</span></b></div>
```
Evidence: Source not credited. projecteuler.net/problem=904 title «Pythagorean Angle»; the given examples were re-computed (md4CD_pe904.py): «f(30,100)= 198», «f(10,1e6)= 1600158», «F(10,1e6)= 16684370» – all match.

## 41 — Μετοχή ±n%
OLD:
```
κατά $n%$
```
NEW:
```
κατά $n\%$
```
Evidence: Inside MathJax «%» starts a comment and swallows the rest of the formula; must be «\%».

## 41 — Μετοχή ±n%
OLD:
```
$0&lt;n&lt;100$
```
NEW:
```
$0\lt n\lt 100$
```
Evidence: Brief rule: use \lt instead of bare «<». Math: answer is «Όχι»: equality needs (100+n)^p(100−n)^q = 100^{p+q} with p+q>0; md4CD_math.py → "41 n with 100+-n both 2^a5^b: [60]"; for n=60: 2^{5p+3q}5^{p+q} = 2^{2(p+q)}5^{2(p+q)} forces p+q=0. So no such n.

## 42 — Εξάγωνο σε παραβολή
OLD:
```
μιας παραβολης
```
NEW:
```
μιας παραβολής
```
Evidence: Missing accent (typo).

## 42 — Εξάγωνο σε παραβολή
OLD:
```
Οι κορυφές του εξαγώνου βρίσκονται πάνω στον άξονα $x$ και επί της παραβολής.
```
NEW:
```
Δύο κορυφές του εξαγώνου βρίσκονται πάνω στον άξονα $x$ και οι άλλες τέσσερις επί της παραβολής.
```
Evidence: Clarifies the figure (2 vertices on the x-axis, 4 on the parabola), as in image 42_00. Answer: md4CD_math.py → "42 … dist 2*sqrt(7)" (y = 7/√3 − x²/√3, roots ±√7, AB = 2√7).

## 42 — Εξάγωνο σε παραβολή
OLD:
```
των δύο σημείων σημείων τομής
```
NEW:
```
των δύο σημείων τομής
```
Evidence: Duplicated word «σημείων σημείων».
## UNVERIFIED
- 31: source line «Διαγωνισμός Θαλής Β΄ Γυμνασίου, 1995» could not be confirmed (WebSearch «"200 αυγά" καλάθια "διαφορετικό αριθμό αυγών" Θαλής 1995» – no hit). The math is fine: 1+2+…+19 = 190 ≤ 200 < 210 = 1+…+20 → 19 καλάθια (md4CD_math.py "31 19 190"), the extra 10 eggs go into the largest basket. (If an empty basket were allowed as "0 αυγά", the answer would be 20; the usual reading is 19.) The image is a Getty Images stock photo (file name «gettyimages-173040706-612x612.jpg») – licensing risk; consider replacing.
- 27: source of the problem not found (two WebSearch queries on tap A/tap B, 30 hours, upper two thirds – no hit). See DRAFT 27.
- 46: no source named in the post; not searched further. Answer (not given in the post) by brute force: md4CD_math2.py → «46 [(5, 39), (13, 19), (13, 59), (18, 39), (18, 69), (22, 59), (22, 73), (23, 69)]» (8 ordered pairs). Graph check: centre from ∇=0 is (−2,−6), consistent with the plotted ellipse.
- 35: source «Μαθηματική Σκυταλοδρομία 2023» not checked. Answer: md4CD_math.py → «35 [('2024-01-14', 'Sunday'), ('2024-04-11', 'Thursday')] Thursday» → 14/01/2024 Κυριακή, 11/04/2024 Πέμπτη (30/11/2023 is indeed Thursday).
- 43: probably AIME 1987 #7 (same data), not checked online; answer computed: 70 ordered triples (md4CD_math.py "43 70").

## DRAFT 27
Text contradicts the figure and contains a nonsense fragment: «η βρύση Β αδειάζει το πάνω μισό - $8$ m - της πισίνας σε $30$ ώρες». The figure (27_00.jpg) shows B at height h of a pool of height 3h, i.e. B drains the upper two thirds (2h), not the upper half, and there is no "8 m" anywhere. The two readings give different answers, both among the choices: figure reading (B empties upper 2/3 in 30 h) → 70 h (Ε); text reading (upper half) → 45 h (Β) (md4CD_math.py: «27 image 2/3 above B 70», «27 text half 45»). Original source not found, so the intended wording cannot be confirmed. Suggested fix if the owner accepts the figure as authoritative: «…η βρύση $Β$ αδειάζει τα πάνω δύο τρίτα της πισίνας (πάνω από το ύψος $h$) σε $30$ ώρες.» → answer Ε) 70. Also: math labels «$Α$», «$Β$» use Greek capitals while the figure uses Latin A, B (cosmetic).

## DUP 48 a42
#48 (image only: «2^{3100} or 3^{2100} which is bigger?») is the same problem as a42 #4188904372876311111 «🧮 Άλγεβρα: Σύγκριση αριθμών [2]» (text «Να συγκριθούν οι αριθμοί $2^{3100}$, $3^{2100}$», already reviewed, with description). KEEP a42, DELETE 48. (Answer: 3^{2100} is bigger: 3100·ln2 = 2148.76 < 2100·ln3 = 2307.09, md4CD_math2.py.)

## NOTES (images / facts)
- 33, 34: the banner image (same file in both, «Χωρίς τίτλο (1).png») reads «82ος Πανελλήνιος Μαθητικός Διαγωνισμός … «Ο ΘΑΛΗΣ»», but the contest of November 2022 is the 83ος (the 85ος is 8 Νοεμβρίου 2024 per the ΕΜΕ προκήρυξη of #38: «1η Φάση 85ος (Π.Μ.Δ.) στα Μαθηματικά «Ο ΘΑΛΗΣ» Παρασκευή 8 Νοεμβρίου 2024»). Post titles (83ος) are correct; the banner should be replaced or removed (wrong text inside an image – owner's rule would make it DRAFT if the banner stays).
- 36: title says «12ος» but the PDF (Drive, «ΕΜΕ ΒΟΙΩΤΙΑΣ 2024 (1).pdf») says «14ος Βοιωτικός Μαθητικός Διαγωνισμός στα Μαθηματικά «ΕΥΑΓΓΕΛΟΣ ΣΤΑΜΑΤΗΣ Ι» Παρασκευή 8 Νοεμβρίου 2024 Α΄ Γυμνασίου» → see TITLE 36.
- 32: title claims «ΟΛΑ ΤΑ ΘΕΜΑΤΑ ΜΕ ΤΙΣ ΑΠΑΝΤΗΣΕΙΣ», but the 309-page PDF is a collection of problem papers (pdftotext finds only 4 «ΛΥΣΕΙΣ» headings); it is compiled by perikentro (not issued by ΕΜΕ itself). Covers 15 local ΕΜΕ contests (Βοιωτίας, Ημαθίας, Ροδόπης, Ηλείας, Χανίων, Δωδεκανήσων, Μαγνησίας, Ηρακλείου, Σερρών, Αιτωλοακαρνανίας, Κέρκυρας).
- 28: main link is an external PDF on toomates.net (200, application/pdf, 1.3 MB) of an MAA copyrighted book – alive, but licensing risk.
- 31: Getty Images stock photo (see UNVERIFIED).
- 39: the figure is Project Euler's own image (0904_pythagorean_angle) – credit added by the edit above. No answer is given (PE answers are not public) – fine.
- 37: Drive PDF alive («ΘΕΜΑΤΑ-ΥΠΑΤΙΑΣ-2024.pdf»: «16ος Ημαθιώτικος Μαθητικός Διαγωνισμός στα Μαθηματικά «Η ΥΠΑΤΙΑ» Παρασκευή 8 Νοεμβρίου 2024 Α΄ Γυμνασίου»); solutions link emeimathias.gr alive (200, application/pdf), same header «ΑΠΑΝΤΗΣΕΙΣ ΘΕΜΑΤΩΝ». Title correct.
- 38: Drive PDF alive («PROKIRIXI 85_DIAG_2024 (1).pdf»), content matches the title (85ος Θαλής 8/11/2024, Ευκλείδης 18/1/2025, Αρχιμήδης 22/2/2025). Title has double spaces («στα  Μαθηματικά «Ο  ΘΑΛΗΣ»») → TITLE 38.
- 30: Drive alive («Compendium_Kangaroo.pdf»). 29: Drive alive («CompendiumAMC8.pdf»). 49: YouTube playlist alive (oembed 200, «Grade 11 & 12 - Basic IQ Mathematics»), playlist page shows «23 videos» – matches the title.
- 26: image is a decorative stock banner «MATHEMATICS» (file 360_F_431518365… = Adobe Stock preview) – licensing risk; consider replacing.
- 34 P3, 33 P1 etc. answers are not given in the posts; values computed above for reference.
- 47: both identities verified exactly (Fractions) for n = 1..8: md4CD_math2.py «47 n 8 1 128/6435 128/6435» (a) sum = 1; b) sum = (n!)²2ⁿ/(2n)!).
- 45: complete solution set (0,−1),(0,0),(0,1): brute force |y|≤60 (md4CD_math2.py «45 [(0, -1), (0, 0), (0, 1)]»); for y≥2, gcd(y, y^{2022}−1)=1 forces y^{2022}−1 to be a square, impossible between (y^{1011}−1)² and (y^{1011})²; for y≤−2 the right side y(y^{2022}−1) is negative.
- 40: 2012^{9^{9^a}} is greater: compare 9^a·ln9 vs a^9·ln a after two logs: a·ln9 ≈ 2.71·10^8 vs 9·ln a ≈ 167.7 (md4CD_math.py line «40»).
- 44: last digit 6 (md4CD_math.py «44 6»; k⁵ ≡ k mod 10, 1+…+2011 = 2023066).

## TITLE 26: 🏅 Διαγωνισμοί: Κρυπτάριθμος 8·FLYFLY = BUGBUG (AMC 8 2024)
## TITLE 29: 🏅 COMPENDIUM AMC 8: Προβλήματα με λύσεις (AoPS) 1985–2024
## TITLE 31: 🏅 Διαγωνισμοί: 200 αυγά σε καλάθια με διαφορετικό πλήθος αυγών
## TITLE 32: Θέματα τοπικών μαθηματικών διαγωνισμών της ΕΜΕ για την Α΄ Γυμνασίου (2011–2018)
## TITLE 34: 83ος Μαθηματικός Διαγωνισμός «ΘΑΛΗΣ» 2022 – Συμπληρωματικός Β΄ Λυκείου
## TITLE 33: 83ος Μαθηματικός Διαγωνισμός «ΘΑΛΗΣ» 2022 – Συμπληρωματικός Α΄ Λυκείου
## TITLE 35: 🏅 Διαγωνισμοί: Ημερομηνίες με τέσσερα ψηφία που εμφανίζονται δύο φορές
## TITLE 36: 14ος Βοιωτικός Μαθητικός Διαγωνισμός στα Μαθηματικά «Ευάγγελος Σταμάτης Ι» 2024 – Α΄ Γυμνασίου
## TITLE 38: Προκήρυξη 85ου Πανελλήνιου Μαθητικού Διαγωνισμού στα Μαθηματικά «Ο ΘΑΛΗΣ» 2024
## TITLE 40: 🏅 Διαγωνισμοί: Ποιος είναι μεγαλύτερος, 2012^(9^(9^a)) ή 2013^(a^(a^9));
## TITLE 41: 🏅 Διαγωνισμοί: Μετοχή που ανεβαίνει ή πέφτει κατά n% – ίδια τιμή δύο φορές;
## TITLE 43: 🏅 Διαγωνισμοί: Τριάδες θετικών ακεραίων με δοσμένα ΕΚΠ
## TITLE 44: 🏅 Διαγωνισμοί: Τελευταίο ψηφίο του 1⁵ + 2⁵ + … + 2011⁵
## TITLE 45: 🏅 Διαγωνισμοί: Ακέραιες λύσεις της εξίσωσης x² + y = y²⁰²³
## TITLE 47: Δύο ταυτότητες με διωνυμικούς συντελεστές στους θετικούς ακεραίους
## TITLE 48: Ποιος είναι μεγαλύτερος: 2³¹⁰⁰ ή 3²¹⁰⁰;
## TITLE 49: Βασικά μαθηματικά τεστ IQ για Β΄ και Γ΄ Λυκείου (λίστα 23 βίντεο)

## IMG 40
```
Έστω \(a=123456789\). Ποιος αριθμός είναι μεγαλύτερος, ο \(2012^{9^{9^{a}}}\) ή ο \(2013^{a^{a^{9}}}\);
```
Answer: Μεγαλύτερος είναι ο \(2012^{9^{9^{a}}}\).

## IMG 43
```
Δίνεται ότι \(a,b,c\in\mathbb{Z}^{+}\) με \(\mathrm{lcm}(a,b)=1000\), \(\mathrm{lcm}(b,c)=2000\), \(\mathrm{lcm}(a,c)=2000\). Να βρεθεί η τριάδα \((a,b,c)\).
```
Answer: Υπάρχουν 70 διατεταγμένες τριάδες· σε όλες ο \(c\) είναι ένας από τους \(16, 80, 400, 2000\).

## IMG 44
```
Δίνεται \(A=1^{5}+2^{5}+3^{5}+\ldots+2011^{5}\). Να βρεθεί το τελευταίο ψηφίο του \(A\).
```
Answer: 6

## IMG 45
```
Να λυθεί η εξίσωση \(x^{2}+y=y^{2023}\), όπου \(x,y\in\mathbb{Z}\).
```
Answer: \((x,y)=(0,-1),\ (0,0),\ (0,1)\)

## IMG 47
```
Να αποδείξετε ότι για κάθε \(n\in\mathbb{Z}^{+}\):
α) \(\displaystyle\sum_{k=1}^{n}\frac{(-1)^{k-1}}{2k-1}C_{n}^{k}\cdot C_{n+k-1}^{k-1}=1\)
β) \(\displaystyle\sum_{k=1}^{n}\frac{(-1)^{k-1}\cdot k^{n}}{2k-1}C_{n}^{k}=\frac{(n!)^{2}\cdot 2^{n}}{(2n)!}\)
```

## IMG 48
```
Ποιος αριθμός είναι μεγαλύτερος, ο \(2^{3100}\) ή ο \(3^{2100}\);
```
Answer: Ο \(3^{2100}\).

## DESC
- 25: Πρόβλημα AMC 8 2024: 15 ζευγάρια αθλητικά παπούτσια, κόκκινα και λευκά, ψηλά και χαμηλά· ποιο είναι το ελάχιστο κλάσμα κόκκινων ψηλών;
- 26: Πρόβλημα AMC 8 2024 με γράμματα-ψηφία: αν 8·FLYFLY = BUGBUG με το μεγαλύτερο FLYFLY, πόσο είναι το άθροισμα FLY + BUG;
- 27: Πρόβλημα με δύο βρύσες: η Α γεμίζει την πισίνα σε 30 ώρες, η Β αδειάζει το πάνω μέρος της· σε πόσες ώρες γεμίζει όταν ανοίξουν μαζί;
- 28: Το βιβλίο The Contest Problem Book IX της MAA με τα θέματα του AMC 12 από το 2001 έως το 2007, σε αρχείο PDF.
- 29: Συλλογή σε PDF με όλα τα προβλήματα του διαγωνισμού AMC 8 από το 1985 έως το 2024 μαζί με τις λύσεις τους από το AoPS.
- 30: Συλλογή σε PDF με θέματα του διεθνούς διαγωνισμού Math Kangaroo από το 2003 έως το 2023, με σύνδεσμο για άνοιγμα σε νέα καρτέλα.
- 31: Θέμα Θαλή Β΄ Γυμνασίου: μοιράζουμε 200 αυγά σε καλάθια με διαφορετικό πλήθος αυγών το καθένα· πόσα καλάθια το πολύ;
- 32: Συλλογή σε PDF με θέματα τοπικών μαθηματικών διαγωνισμών της ΕΜΕ για την Α΄ Γυμνασίου από το 2011 έως το 2018.
- 33: Τα τρία θέματα του συμπληρωματικού διαγωνισμού «Θαλής» 2022 της Α΄ Λυκείου για Χίο και Καστοριά: εξίσωση, τραπέζιο και ακέραιο κλάσμα.
- 34: Τα τρία θέματα του συμπληρωματικού διαγωνισμού «Θαλής» 2022 της Β΄ Λυκείου για Χίο και Καστοριά: παράσταση, ισοσκελές τρίγωνο, κλάσμα.
- 35: Μετά την 30/11/2023 βρείτε τις δύο επόμενες ημερομηνίες όπου τέσσερα ψηφία εμφανίζονται ακριβώς δύο φορές, και τι ημέρα είναι.
- 36: Τα θέματα του Βοιωτικού Μαθητικού Διαγωνισμού στα Μαθηματικά «Ευάγγελος Σταμάτης Ι» 2024 για την Α΄ Γυμνασίου, σε αρχείο PDF.
- 37: Τα θέματα του 16ου Ημαθιώτικου Μαθητικού Διαγωνισμού «Η Υπατία» 2024 για την Α΄ Γυμνασίου, με σύνδεσμο προς τις λύσεις.
- 38: Η προκήρυξη της ΕΜΕ για τον 85ο Πανελλήνιο Μαθητικό Διαγωνισμό στα Μαθηματικά «Ο Θαλής» 2024, σε αρχείο PDF.
- 39: Πρόβλημα για ορθογώνια τρίγωνα με ακέραιες πλευρές και τη γωνία των διαμέσων προς τις κάθετες πλευρές· ζητείται το F(45000, 10^10).
- 40: Με a = 123456789, ποιος αριθμός είναι μεγαλύτερος: το 2012 υψωμένο στο 9^(9^a) ή το 2013 υψωμένο στο a^(a^9);
- 41: Η τιμή μιας μετοχής κάθε μέρα αυξάνεται ή μειώνεται κατά n%. Μπορεί για κάποιο ακέραιο n να πάρει την ίδια τιμή δύο φορές;
- 42: Κανονικό εξάγωνο πλευράς 2 μέσα σε παραβολή, με κορυφές στον άξονα x και στην παραβολή· βρείτε την απόσταση των σημείων τομής με τον άξονα.
- 43: Βρείτε τις τριάδες θετικών ακεραίων (a, b, c) με ΕΚΠ(a, b) = 1000, ΕΚΠ(b, c) = 2000 και ΕΚΠ(a, c) = 2000.
- 44: Βρείτε το τελευταίο ψηφίο του αθροίσματος A = 1^5 + 2^5 + 3^5 + … + 2011^5.
- 45: Λύστε στο σύνολο των ακεραίων την εξίσωση x^2 + y = y^2023, δηλαδή βρείτε όλα τα ακέραια ζεύγη (x, y).
- 46: Βρείτε όλα τα ζεύγη μη αρνητικών ακεραίων (x, y) που ικανοποιούν την εξίσωση της έλλειψης 10x² − 6xy + 4x + y² = 621.
- 47: Αποδείξτε δύο ταυτότητες με εναλλασσόμενα αθροίσματα διωνυμικών συντελεστών για κάθε θετικό ακέραιο n.
- 48: Σύγκριση δύο τεράστιων δυνάμεων: ποιος αριθμός είναι μεγαλύτερος, το 2^3100 ή το 3^2100;
- 49: Λίστα με 23 βίντεο στο YouTube με βασικά μαθηματικά τεστ IQ για μαθητές Β΄ και Γ΄ Λυκείου (Grade 11 & 12).
