# md6 report — group CD (posts 25–49)

Scripts/outputs: /tmp/claude-0/s/436192197584/scratchpad/md6CD_solve.py, md6CD_mats.py, md6CD_cone.py, md6CD_dup.py, md6CD_chk.sh, md6CD_linkstatus.txt, downloads in md6CD_dl/.
I checked every OLD below with content.count(OLD)==1.

## 25 — HKUST: typo «talended» (alt text)
OLD:
```
alt="The HKUST UG Math Competition, for talended students with a mathematical mind"
```
NEW:
```
alt="The HKUST UG Math Competition, for talented students with a mathematical mind"
```
Evidence: the post's own banner image (25_00.jpg) reads «(for talented students with a mathematical mind)».

## 25 — HKUST: typo «undergradate»
OLD:
```
any undergradate mathematics courses
```
NEW:
```
any undergraduate mathematics courses
```
Evidence: spelling. The same typo is on the source page https://www.math.hkust.edu.hk/ug/competition/award.php (grep found «undergradate mathematics courses»), so it was copied from there.

## 26 — Latin K in «Kάντε»
OLD:
```
Kάντε κλικ
```
NEW:
```
Κάντε κλικ
```
Evidence: the script scan for mixed Latin/Greek words found «Kάντε» (Latin K).

## 30 — «σκαφών» vs «βάρκες»
OLD:
```
Το $75\%$ των σκαφών
```
NEW:
```
Το $75\%$ των βαρκών
```
Evidence: wording consistency (the first sentence says «βάρκες»). Math check (md6CD_solve.py): (1/4·0.25 + 3/4·0.6)T − (1/4·0.75 + 3/4·0.4)T = 10 → T = [400]. That gives 100 boats (75 red) and 300 cars (120 red): 195 red vs 205 others, a difference of 10. Answer: 400 toys.

## 31 — missing space
OLD:
```
$ABCD$έχει
```
NEW:
```
$ABCD$ έχει
```
Evidence: typography. Statement checked against the official CEMC 2010 Hypatia Contest, Problem 3 (https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010HypatiaContest.pdf): «3. In the diagram, square ABCD has sides of length 4, and △ABE is equilateral. Line segments BE and AC intersect at P. Point Q is on BC so that PQ is perpendicular to BC and PQ = x. … (d) Determine the exact area of △APE.» The post gives only part (d), so x is defined but never used. That is harmless.
Computation (sympy): P = (6−2√3, −2+2√3), x = PQ = 2√3−2, area APE = 8√3−12 ≈ 1.8564. The official solutions (2010HypatiaSolution.pdf) say: «|△APE| = … = 8√3 − 12». The post gives no answer.

## 34 — equation split into several math pieces
OLD:
```
<span style="font-size: large;">$\overline{abcd}$ = 20 · $\overline{ab}$ + 16 · $\overline{cd}$</span>
```
NEW:
```
<span style="font-size: large;">$\overline{abcd} = 20 \cdot \overline{ab} + 16 \cdot \overline{cd}$</span>
```
Evidence: formatting only, so the whole equation is one $…$ block. Brute force over 1000–9999 (md6CD_solve.py): [1264, 1580, 1896]. The post gives no answer. The image (34_00.jpg, football players) is decorative.

## 41 — «αγώνα» → «αγώνισμα»
OLD:
```
Σε κάθε αγώνα δίνονται
```
NEW:
```
Σε κάθε αγώνισμα δίνονται
```
Evidence: the problem calls the events «αγωνίσματα». The source matches: 1986 Canadian MO Problem 2, mirror https://mathhighschool.blogspot.com/2010/09/18th-canadian-mathematical-olympiad.html: «Three competitors A, B, C compete in a number of sporting events… The final score was A 22, B 9, C 9… B won the 100 meters… How many events were there and who came second in the high jump?» The official CMS PDF (w7.cms.math.ca/…/exam1986.pdf) now returns 404.
Brute force (md6CD_solve.py) gives a unique solution: (N=5, x=5, y=2, z=1). B wins the 100 m; in the other 4 events A is 1st and C is 2nd. Answer: 5 events, and C was second in the high jump. The image (41_00.jpg, high jumper) is decorative.

## 42 — Latin O/o and the official contest name
OLD:
```
O 18oς Μαθηματικός Διαγωνισμός
```
NEW:
```
Ο 18ος Μαθητικός Διαγωνισμός
```
Evidence: «O» and the «o» in «18oς» are Latin letters (scan). The official ΕΜΕ papers are titled «18ος Πανελλήνιος Μαθητικός Διαγωνισμός «Παιχνίδι και Μαθηματικά»» (pdftotext of hms.gr/wp-content/uploads/2026/03/themata_ST_2024_04_05.pdf).

## 46 — Latin Z
OLD:
```
Ο Zαχαρίας
```
NEW:
```
Ο Ζαχαρίας
```
Evidence: the scan found «Zαχαρίας» (Latin Z). The same name is spelled with Greek Ζ later in the sentence.

## 46 — «και ένα ύψους»
OLD:
```
ακτίνας $5$ και ένα ύψους $10$
```
NEW:
```
ακτίνας $5$ και ύψους $10$
```
Evidence: Greek grammar (stray «ένα»).

## 46 — «να είναι περιέχεται»
OLD:
```
να είναι περιέχεται μέσα
```
NEW:
```
να περιέχεται μέσα
```
Evidence: Greek grammar. Math check (md6CD_cone.py): take the apex at the origin and a ball resting in the cone, centre on the axis at height h. Its radius is the distance to the side line 2ρ = z, which is h/√5. At least half the volume is inside exactly when h ≤ 10, so r_max = 10/√5 = 2√5 ≈ 4.472. Numerically, the inside fraction at h = 10, r = 2√5 is 0.49999999 (≈ 1/2). The post gives no answer. Source not found (see UNVERIFIED).

## 47 — broken ellipsis
OLD:
```
$3, 3, 2, 1, . . ..$
```
NEW:
```
$3, 3, 2, 1, \ldots$
```
Evidence: formatting. Computation: the sequence is 3,3,2,1,3,0,3,3,2,1,3,0,… with period 6. 1209 = 6·201 + 3, so term 1209 = 2 (md6CD_solve.py: «term1209= 2 period: [6]»). The post gives no answer.

## IMG 32
```
Αν \[ \sum_{n=0}^{\infty} \frac{\cos(n\theta)}{3^n} = 1, \] να υπολογιστεί το \(\cos\theta\).
```
Answer: \(\cos\theta = \frac{1}{3}\)
Evidence: Re Σ (e^{iθ}/3)^n = 3(cosθ − 3)/(2(3cosθ − 5)) = 1 ⇒ cosθ = 1/3. Numerical check with θ = arccos(1/3): sum = 1.000000. The official CHMMC Fall 2019 papers (caltechmathmeet.org/problems/2019-fall, Team/Individual Round PDF) have «Problem 7. Compute cos(θ) if Σ_{n=0}^∞ cos(nθ)/3^n = 1», with solution 1/3. The competition is CHMMC (Caltech Harvey Mudd Math Competition), which the image calls «Caltech Math Competition».

## IMG 36
```
Σε ένα επίπεδο υπάρχουν \(n \geq 3\) ίσα κυκλικά σουβέρ \(B_1, B_2, \ldots, B_n\), όπου το \(B_k\) εφάπτεται με το \(B_{k+1}\) για \(k = 1, 2, \ldots, n-1\) και το \(B_n\) εφάπτεται με το \(B_1\). Τα σουβέρ είναι τοποθετημένα έτσι ώστε ένα ακόμη ίσο σουβέρ \(B\), κυλώντας στο εξωτερικό της αλυσίδας, να εφάπτεται διαδοχικά με όλα με τη δοθείσα σειρά. Πόσες περιστροφές κάνει το \(B\) μέχρι να επιστρέψει στην αρχική του θέση;
```
Answer: \(\frac{n}{3} + 2\) περιστροφές
Evidence: md6CD_mats.py, centre-path length / 2πr. Regular n = 3,4,5,6,7,12 gives 3.0, 3.333, 3.667, 4.0, 4.333, 6.0, which equals n/3 + 2. An irregular equilateral hexagon also gives 4.0. Analytically, the sweep around B_k is 4π/3 − α_k, and Σα_k = (n−2)π. The statement source could not be fetched (see UNVERIFIED). This post is also a duplicate (see DUP 36).

## IMG 37
```
Να βρεθούν οι \(a, b, c\) ώστε \[ \sqrt[3]{\sqrt[3]{2} - 1} = \sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c}. \] (American Regions Mathematics League 1997)
```
Answer: \(\{a, b, c\} = \left\{\frac{1}{9}, -\frac{2}{9}, \frac{4}{9}\right\}\)
Evidence: numerically, (2^{1/3} − 1)^{1/3} = 0.6381858208606442 and (1/9)^{1/3} − (2/9)^{1/3} + (4/9)^{1/3} = 0.6381858208606441.

## IMG 38
```
Αν \(a\) είναι ο μοναδικός πραγματικός αριθμός με \(\log_{2020} a = 202020 - a\) και \(b\) ο μοναδικός πραγματικός αριθμός με \(2020^b = 202020 - b\), να βρεθεί το \(a + b\). (Stanford Math Tournament 2020)
```
Answer: \(a + b = 202020\)
Evidence: nsolve gives b = 1.60509135737824 and a = 2020^b = 202018.394908643, so a + b = 202020.000000000. The official SMT 2020 Algebra solutions (stanfordmathtournament.com/pdfs/smt2020/algebra-solutions.pdf, via search) say: «x must be equal to b. Therefore, a + b = 202020».

## IMG 40
```
Ποιος αριθμός είναι μεγαλύτερος: ο \(999!\) ή ο \(500^{999}\);
```
Answer: \(500^{999} > 999!\)
Evidence: lgamma(1000) − 999·ln 500 = −303.17 < 0. AM-GM gives k(1000−k) \lt 500^2.

## IMG 44
```
Δίνεται η συνάρτηση \[ f(x) = \frac{2033 \cdot 25^x}{25^x + 5}. \] Να υπολογιστεί το άθροισμα \[ S = \sum_{k=1}^{2020} \left[ \frac{\left[ f\left(\frac{k}{2021}\right) \right]}{19} \right], \] όπου \([x]\) ο μεγαλύτερος ακέραιος αριθμός που δεν ξεπερνάει τον \(x\).
```
Answer: \(S = 107060\)
Evidence: mpmath at 60 digits gives S = 107060. The minimum distance of f(k/2021) to an integer is 0.00048, so the floors are safe. Also f(x) + f(1−x) = 2033. The same problem is in lt1 «Mathematics and Youth – 132 Μαθηματικά Προβλήματα (Issues 535–545)», with the same formula.

## IMG 45
```
Πόσες από τις παρακάτω δηλώσεις είναι αληθείς;
• Καμία από αυτές τις δηλώσεις δεν είναι αληθής.
• Ακριβώς μία από αυτές τις δηλώσεις είναι αληθής.
• Ακριβώς δύο από αυτές τις δηλώσεις είναι αληθείς.
• Όλες αυτές οι δηλώσεις είναι αληθείς.
(Junior Mathematical Challenge, 2005)
```
Answer: Μία (μόνο η δεύτερη δήλωση είναι αληθής).
Evidence: brute force over 2^4 truth assignments. The only consistent one is (0,1,0,0), with 1 true statement.

## RELINK 26
http://www.hms.gr/?q=node/2061 -> https://hms.gr/%ce%b1%cf%80%ce%bf%cf%84%ce%b5%ce%bb%ce%ad%cf%83%ce%bc%ce%b1%cf%84%ce%b1-18%ce%bf%cf%85-%ce%b4%ce%b9%ce%b1%ce%b3%cf%89%ce%bd%ce%b9%cf%83%ce%bc%ce%bf%cf%8d-%cf%80%ce%b1%ce%b9%cf%87%ce%bd%ce%af%ce%b4/
(The old Drupal link now just lands on the hms.gr homepage, «https://hms.gr/?q=node%2F2061». The new page returns 200 text/html, with title «Αποτελέσματα 18ου διαγωνισμού Παιχνίδι και Μαθηματικά 05-04-2024» and a tab «Επιτυχόντες 05-04-2024». I found it with the hms.gr wp-json search.)

## RELINK 42
https://iep.edu.gr/images/IEP/hms.gr/2024/themata_E_2024_04_05.pdf -> https://hms.gr/wp-content/uploads/2026/03/themata_E_2024_04_05.pdf
https://iep.edu.gr/images/IEP/hms.gr/2024/themata_ST_2024_04_05.pdf -> https://hms.gr/wp-content/uploads/2026/03/themata_ST_2024_04_05.pdf
https://iep.edu.gr/images/IEP/hms.gr/2024/LYSEIS_E_2024_04_05.pdf -> https://hms.gr/wp-content/uploads/2026/03/themata_LYSEIS_E_2024_04_05.pdf
https://iep.edu.gr/images/IEP/hms.gr/2024/LYSEIS_ST_2024_04_05.pdf -> https://hms.gr/wp-content/uploads/2026/03/themata_LYSEIS_ST_2024_04_05.pdf
(All four new links return 200 application/pdf. Page 1 text checked:
- E: «18 Πανελλήνιος Μαθητικός Διαγωνισμός… Για μαθητές της Ε΄ Τάξης»
- ST: «…ΣΤ΄ Τάξης»
- the LYSEIS files: «Ενδεικτικές Λύσεις», for Ε΄ and ΣΤ΄ respectively.)

## DEADLINKS 35
https://drive.google.com/file/d/1ZExxcKE7cZi02L9CZsy9KSLMS0sfRzY_/view?usp=sharing
(This is the «5ος Διαγωνισμός 2019 – Α' & Β' Θέματα» link; Drive /view returns 404 «Page Not Found». The other 29 Drive files return 200 with matching names, e.g. «ΜΜΣ 2016 Θέματα Α-Β.pdf». The 5th contest's files are named «ΜΜΣ2 2019 …», so the label «5ος … 2019» is consistent.)

## DUP 48 md3#5
#48 (Alberta past competitions, 2006/07–2022/23, 2024-03) and md3#5 («Alberta High School Mathematics Competition (A.H.S.M.C.): Past Competition Questions & Solutions (2006 - 2024)», 2025-07) are the same archive (similarity 1.00); md3#5 is newer and covers more years. KEEP md3#5, DELETE md6#48. (#48's ualberta links return 403, a bot block, so they could not be checked.)

## DUP 49 md3#36
#49 (UNA written exams 2014–2024) and md3#36 («🏅 University of North Alabama: Previous Years' Written Exams 2014 - 2025», 2025-04) are the same archive (similarity 1.00); md3#36 covers more years. KEEP md3#36, DELETE md6#49. (All 43 una.edu links in #49 return 206/200.)

## DUP 36 sy5#30
#36 «🏅 Bundeswettbewerb Mathematik 1972, Problem 2» (2024-04) uses the same problem image and title as sy5#30 (id 3962299883117586555, «🎲 Bundeswettbewerb Mathematik 1972, Problem 2», 2023-12). sy5#30 was already reviewed (its new-content has a Greek alt text and description). KEEP sy5#30, DELETE md6#36.

## DUP 37 a58
#37 (image-only ARML 1997, \(\sqrt[3]{\sqrt[3]{2}-1}=\sqrt[3]{a}+\sqrt[3]{b}+\sqrt[3]{c}\)) is the same problem as a58 «🧮 Άλγεβρα: ARML 1997» (id 8773175046525249935, 2012-12). a58 already has the statement as Greek text. KEEP a58, DELETE md6#37. (If #37 is kept instead, use IMG 37 and a descriptive title.)

## UNVERIFIED
- #36: I could not fetch the original Bundeswettbewerb 1972 statement. bundeswettbewerb-mathematik.de returns an HTML page instead of the PDF, mathdb is behind a Vercel checkpoint (429), and WebSearch in German and English found nothing. The image text is the IMO 2016 «IMO Places #17 – Germany» paraphrase. The answer n/3+2 is from computation only.
- #46: I found no source for the ice-cream problem (WebSearch on «Zach ice cream cone radius 5 height 10 at least half scoop» returned only unrelated textbook problems). The answer 2√5 assumes the ball cannot pierce the cone wall. If overlapping the wall were allowed, a pure volume-only reading gives about 4.92 (md6CD_cone.py), which is physically meaningless.
- #45: the UKMT JMC 2005 original was not found online. The answer is from brute force.
- #37: the ARML 1997 attribution was not confirmed from an ARML source. a58 gives the source as «From the training of the USA IMO TEAM, T. Andreescu – Z. Feng». The identity is verified numerically.
- #39: all 18 ukmt.org.uk PDF links return 403 to curl (bot block); I could not verify them, and they are not necessarily dead.
- #44: the answer 107060 is computed only; I did not look up the Mathematics and Youth solution.

## TITLE 25: The HKUST UG Math Competition, for talented students with a mathematical mind
## TITLE 26: Αποτελέσματα 18ου διαγωνισμού «Παιχνίδι και Μαθηματικά» (5-4-2024) - Όλα τα ονόματα
## TITLE 28: ΒΙΒΛΙΟ: A Primer For Mathematics Competitions (pdf)
## TITLE 31: 🏅 Hypatia 2010: Εμβαδόν τριγώνου σε τετράγωνο με ισόπλευρο τρίγωνο
## TITLE 32: Caltech Harvey Mudd Math Competition (CHMMC), Fall 2019: Σειρά συνημιτόνων
## TITLE 33: Caltech Harvey Mudd Math Competition (CHMMC) - Αρχείο προβλημάτων (2010 - 2022)
## TITLE 38: 🏅 SMT 2020: Λογαριθμική και εκθετική εξίσωση με το 2020, να βρεθεί το άθροισμα
## TITLE 40: 🏅 Διαγωνισμοί: Ποιος είναι μεγαλύτερος, ο 999! ή ο 500^999;
## TITLE 41: 🏅 Καναδική Ολυμπιάδα 1986: Πόσα αγωνίσματα είχε το Mathlon;
## TITLE 42: 18ος Μαθητικός Διαγωνισμός «Παιχνίδι και Μαθηματικά» Ε.Μ.Ε. 2024 - Τα θέματα και οι λύσεις τους
## TITLE 44: Άθροισμα ακέραιων μερών με τη συνάρτηση 2033·25^x/(25^x+5)
## TITLE 45: Πρόβλημα της εβδομάδας: Πόσες δηλώσεις είναι αληθείς; (JMC 2005)
## TITLE 46: 🏅 Διαγωνισμοί: Η μεγαλύτερη μπάλα παγωτού σε χωνάκι
## TITLE 47: 🧮 Άλγεβρα: Ο 1209ος όρος ακολουθίας υπολοίπων διαίρεσης με το 4

Notes on the titles:
- #25: fixes the typo «talended».
- #28: authors «Alexander Zawaira, Gavin Hitchcock» removed per the rule.
- #33: the current title has a leading space and the wrong contest name.
- #37/#36/#48/#49: no title proposed, because they are recommended for deletion.

## NOTES (report only)
- #29 «Cambridge Practice Tests for IELTS 1 (pdf)» is an English-exam book (cover by Jakeman & McDowell, Cambridge UP). It is not mathematics and does not belong under «Μαθηματικοί διαγωνισμοί». It also links to a full copyrighted book on Drive (ielts1.pdf, 200). Recommend removing the label or deleting the post (owner's decision).
- #28 links to a full PDF of an Oxford University Press book on a third-party WordPress blog (206 application/pdf). This is a copyright concern; noted only.
- #26: the cover image is «Ο μικρός Ευκλείδης» issue 72 (April–June 2022), while the post is about the 2024 results. It is decorative but dated.
- #25: the banner says «THE 3rd HKUST UG MATH COMPETITION» while the text says the competition has run since 2013. The text is copied in English from the HKUST page (link 200).
- #27: Drive file returns 200 («Inter_KANG_2023.pdf»). md4 «COMPENDIUM KANGAROO | Math Kangaroo Competition 2003 - 2023» is a different (USA Math Kangaroo) compendium, so it is not a DUP.
- #31 vs g41#33 / g57#35: different problems (only the sentence «Να βρεθεί το εμβαδόν του τριγώνου» matches), so no DUP.
- #43: Drive file returns 200 («28_discussion on Mock Additional Math 09.pdf»). The post image is a GeoGebra figure.
- #33: all 15 caltechmathmeet.org links return 206/200.
- #30, #34, #41, #46, #47: the images are decorative photos and need no transcription. #31's image is the problem figure and agrees with the official one.
- No AI artifacts (contentReference/oaicite/chatgpt/nnn) found in 25–49.

## DESC
- 25: Ο προπτυχιακός μαθηματικός διαγωνισμός του HKUST, με Junior και Senior γραπτά τεστ, και σύνδεσμος για τα θέματα προηγούμενων ετών.
- 26: Σύνδεσμος προς τα αποτελέσματα και τα ονόματα των επιτυχόντων του 18ου διαγωνισμού «Παιχνίδι και Μαθηματικά» της ΕΜΕ (5-4-2024).
- 27: Τα θέματα όλων των τάξεων του 33ου Διεθνούς Μαθηματικού Διαγωνισμού Kangaroo 2023 μαζί με τις απαντήσεις τους, σε ένα αρχείο pdf.
- 28: Το βιβλίο «A Primer For Mathematics Competitions» σε μορφή pdf, μια εισαγωγή στις τεχνικές επίλυσης προβλημάτων μαθηματικών διαγωνισμών.
- 29: Το βιβλίο Cambridge Practice Tests for IELTS 1 σε μορφή pdf, με τεστ εξάσκησης για τις εξετάσεις αγγλικής γλώσσας IELTS.
- 30: Σε ένα κατάστημα το ένα τέταρτο των παιχνιδιών είναι βάρκες και τα υπόλοιπα αυτοκίνητα· από τα ποσοστά των κόκκινων βρείτε πόσα είναι όλα.
- 31: Τετράγωνο πλευράς 4 και ισόπλευρο τρίγωνο ABE: οι AC και BE τέμνονται στο P. Να βρεθεί το εμβαδόν του τριγώνου APE (Hypatia 2010).
- 32: Πρόβλημα του CHMMC Fall 2019: αν η σειρά των cos(nθ)/3^n ισούται με 1, να υπολογιστεί το cos θ.
- 33: Σύνδεσμοι προς τα θέματα του διαγωνισμού Caltech Harvey Mudd Math Competition (CHMMC) από το 2010 έως το 2022.
- 34: Βρείτε όλους τους τετραψήφιους αριθμούς abcd για τους οποίους ο αριθμός ισούται με 20 φορές το ab συν 16 φορές το cd.
- 35: Θέματα και λύσεις του διαγωνισμού «Μαθηματικά για μικρούς σκακιστές» 2016–2019 για όλες τις τάξεις του Δημοτικού.
- 36: n ίσα σουβέρ σε κλειστή αλυσίδα και ένα ακόμη κυλά γύρω τους· πόσες περιστροφές κάνει μέχρι να επιστρέψει (Bundeswettbewerb 1972).
- 37: Πρόβλημα ARML 1997: γράψτε την κυβική ρίζα του ∛2 − 1 ως άθροισμα τριών κυβικών ριζών ρητών αριθμών a, b, c.
- 38: Πρόβλημα SMT 2020: ο a λύνει τη log₂₀₂₀ a = 202020 − a και ο b την 2020^b = 202020 − b· να βρεθεί το a + b.
- 39: Σύνδεσμοι προς τα θέματα και τις λύσεις του διαγωνισμού Pink Kangaroo της UKMT για τα έτη 2015 έως 2023.
- 40: Ένα κλασικό πρόβλημα σύγκρισης μεγάλων αριθμών: ποιος είναι μεγαλύτερος, το παραγοντικό 999! ή η δύναμη 500^999;
- 41: Οι A, B, Γ αγωνίζονται σε Mathlon με 22, 9 και 9 πόντους· πόσα ήταν τα αγωνίσματα και ποιος ήρθε δεύτερος στο ύψος;
- 42: Θέματα και ενδεικτικές λύσεις για την Ε΄ και ΣΤ΄ Δημοτικού του 18ου διαγωνισμού «Παιχνίδι και Μαθηματικά» της ΕΜΕ (2024).
- 43: Αρχείο pdf με συζήτηση δύο μικρών προβλημάτων από διαγώνισμα προσομοίωσης Additional Mathematics του 2009.
- 44: Για f(x)=2033·25^x/(25^x+5), να υπολογιστεί το άθροισμα των ακέραιων μερών [[f(k/2021)]/19] για k από 1 έως 2020.
- 45: Πρόβλημα της εβδομάδας από το Junior Mathematical Challenge 2005: πόσες από τέσσερις δηλώσεις για τον εαυτό τους είναι αληθείς;
- 46: Χωνάκι παγωτού ακτίνας 5 και ύψους 10: βρείτε την ακτίνα της μεγαλύτερης σφαιρικής μπάλας με τουλάχιστον τη μισή μέσα στον κώνο.
- 47: Η ακολουθία 3, 3, 2, 1, … έχει κάθε όρο ίσο με το υπόλοιπο του αθροίσματος των δύο προηγούμενων διά 4· βρείτε τον 1209ο όρο.
- 48: Θέματα και λύσεις των δύο φάσεων του μαθηματικού διαγωνισμού λυκείου του University of Alberta, από το 2006/07 έως το 2022/23.
- 49: Γραπτά θέματα Geometry, Algebra II και Comprehensive του μαθηματικού διαγωνισμού του University of North Alabama, 2014–2024.
