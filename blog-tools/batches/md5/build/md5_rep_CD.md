# md5 group CD (posts 25–49) — fact-check report

## 25 — Δύο γεωμετρικές πρόοδοι
OLD:
```
$x&nbsp;\neq 0$
```
NEW:
```
$x \neq 0$
```
Evidence: python md5CD_solve.py: x\neq 0 is a math-only typo fix (&nbsp; inside $...$). Answer check "25: 4".

## 26 — ΕΚΠΑ: Τέσσερις φοιτητές του Τμήματος Μαθηματικών απέσπασαν υψηλές διακ
OLD:
```
Kορυφαία επίδοση
```
NEW:
```
Κορυφαία επίδοση
```
Evidence: Latin letters inside Greek words detected by script (K in «Kορυφαία», T/o in «To», Latin MC with Greek Ι in «ΙΜC»). Facts verified with official IMC files: IMC_2024_Results.pdf lines "Dimitrios Emmanouil Kapodistrian University Athens ... 71", "Georgios Georgeles ... 70", "Emmanouil Petrakis ... 61 First Prize", "Themelis Mamouzelos ... 47 Second Prize", last line "401."; IMC_2024_Teams_Unofficial_Results.pdf "6. ... 264.25 points National and Kapodistrian University of Athens"; info page "The 31st IMC 2024 competition was organized by University College London and hosted by the American University in Bulgaria ... Blagoevgrad, Bulgaria, 5 August - 11 August 2024".

## 26 — ΕΚΠΑ: Τέσσερις φοιτητές του Τμήματος Μαθηματικών απέσπασαν υψηλές διακ
OLD:
```
To Τμήμα Μαθηματικών του Πανεπιστημίου Αθηνών συμμετείχε
```
NEW:
```
Το Τμήμα Μαθηματικών του Πανεπιστημίου Αθηνών συμμετείχε
```
Evidence: Latin letters inside Greek words detected by script (K in «Kορυφαία», T/o in «To», Latin MC with Greek Ι in «ΙΜC»). Facts verified with official IMC files: IMC_2024_Results.pdf lines "Dimitrios Emmanouil Kapodistrian University Athens ... 71", "Georgios Georgeles ... 70", "Emmanouil Petrakis ... 61 First Prize", "Themelis Mamouzelos ... 47 Second Prize", last line "401."; IMC_2024_Teams_Unofficial_Results.pdf "6. ... 264.25 points National and Kapodistrian University of Athens"; info page "The 31st IMC 2024 competition was organized by University College London and hosted by the American University in Bulgaria ... Blagoevgrad, Bulgaria, 5 August - 11 August 2024".

## 26 — ΕΚΠΑ: Τέσσερις φοιτητές του Τμήματος Μαθηματικών απέσπασαν υψηλές διακ
OLD:
```
Μαθηματικών (ΙΜC)
```
NEW:
```
Μαθηματικών (IMC)
```
Evidence: Latin letters inside Greek words detected by script (K in «Kορυφαία», T/o in «To», Latin MC with Greek Ι in «ΙΜC»). Facts verified with official IMC files: IMC_2024_Results.pdf lines "Dimitrios Emmanouil Kapodistrian University Athens ... 71", "Georgios Georgeles ... 70", "Emmanouil Petrakis ... 61 First Prize", "Themelis Mamouzelos ... 47 Second Prize", last line "401."; IMC_2024_Teams_Unofficial_Results.pdf "6. ... 264.25 points National and Kapodistrian University of Athens"; info page "The 31st IMC 2024 competition was organized by University College London and hosted by the American University in Bulgaria ... Blagoevgrad, Bulgaria, 5 August - 11 August 2024".

## 28 — Πενταψήφιος και τριψήφιος
OLD:
```
Ο Αδάμ έχει ένα πενταψήφιο αριθμό:
```
NEW:
```
(α) Ο Αδάμ έχει έναν πενταψήφιο αριθμό.
```
Evidence: python: 10n+1=3(100000+n) gives n=42857 (428571=3·142857). Grammar: «έναν πενταψήφιο», tense «τοποθετεί». Adds the missing «(α)» label since the post has «(β)».

## 28 — Πενταψήφιος και τριψήφιος
OLD:
```
από ό,τι όταν τοποθετούσε ένα $1$ στην αρχή
```
NEW:
```
από ό,τι όταν τοποθετεί ένα $1$ στην αρχή
```
Evidence: python: 10n+1=3(100000+n) gives n=42857 (428571=3·142857). Grammar: «έναν πενταψήφιο», tense «τοποθετεί». Adds the missing «(α)» label since the post has «(β)».

## 30 — Δεκαψήφιοι αριθμοί
OLD:
```
Πόσοι 10 -ψήφιοι θετικοί αριθμοί $\overline{abcdefghij}$, όλοι διαφορετικοί μεταξύ τους, για τους οποίους ισχύουν&nbsp;
```
NEW:
```
Πόσοι δεκαψήφιοι θετικοί αριθμοί $\overline{abcdefghij}$, με όλα τα ψηφία τους διαφορετικά μεταξύ τους, υπάρχουν, για τους οποίους ισχύει
```
Evidence: python brute force over all permutations: "30 3456". The \\ line breaks inside inline $…$ and the «?» inside math are removed; question mark goes outside math as Greek «;». Wording: «όλοι διαφορετικοί μεταξύ τους» refers to digits.

## 30 — Δεκαψήφιοι αριθμοί
OLD:
```
$a + j = \\ b + i = \\ c + h = \\ d + g =&nbsp;\\ e + f = 9?$
```
NEW:
```
$a + j = b + i = c + h = d + g = e + f = 9$;
```
Evidence: python brute force over all permutations: "30 3456". The \\ line breaks inside inline $…$ and the «?» inside math are removed; question mark goes outside math as Greek «;». Wording: «όλοι διαφορετικοί μεταξύ τους» refers to digits.

## 31 — 🏅 Διαγωνισμοί: Δύο αμαξοστοιχίες
OLD:
```
σε ομοκυκλικές τροχιές
```
NEW:
```
σε ομόκεντρες κυκλικές τροχιές
```
Evidence: python: ω1=150/12=12.5, ω2=120/10=12 rad/h, relative 98 rad in 4 h → 15.597 revolutions → 15 meetings. Wording «ομοκυκλικές» → «ομόκεντρες κυκλικές» (same as the duplicate b38 post: «σε τροχιές στις περιφέρειες δύο ομόκεντρων κύκλων»).

## 31 — 🏅 Διαγωνισμοί: Δύο αμαξοστοιχίες
OLD:
```
κύκλο ακτίνας 10 km
```
NEW:
```
κύκλο ακτίνας $10$ km
```
Evidence: python: ω1=150/12=12.5, ω2=120/10=12 rad/h, relative 98 rad in 4 h → 15.597 revolutions → 15 meetings. Wording «ομοκυκλικές» → «ομόκεντρες κυκλικές» (same as the duplicate b38 post: «σε τροχιές στις περιφέρειες δύο ομόκεντρων κύκλων»).

## 36 — 🏅 Διαγωνισμοί: Max ενός
OLD:
```
Αν το γινόμενο των θετικών ακεραίων $2021$ ισούται με το διπλάσιο του αθροίσματος τους,
```
NEW:
```
Αν το γινόμενο $2021$ θετικών ακεραίων ισούται με το διπλάσιο του αθροίσματός τους,
```
Evidence: Grammar: «των θετικών ακεραίων $2021$» reads as one integer named 2021; «αθροίσματος τους» needs the enclitic accent «αθροίσματός τους». python: 2019 ones + 3 + 4044 → max 4044 (pairs (3,4044),(4,2023),(45,96),(49,88); triples max 2022).

## 37 — 🏅 Διαγωνισμοί: Πράξη ♣
OLD:
```
$(1234\clubsuit&nbsp; 5678) = (1 × 5) (2 × 6) (3 × 7) (4 × 8) = 70$
```
NEW:
```
$(1234\clubsuit 5678) = (1 × 5) + (2 × 6) + (3 × 7) + (4 × 8) = 70$
```
Evidence: python: example sum 1·5+2·6+3·7+4·8 = 70 needs «+» signs (the products written side by side mean multiplication); value of the 2024-digit operation = 10117. &nbsp; inside math removed.

## 37 — 🏅 Διαγωνισμοί: Πράξη ♣
OLD:
```
\clubsuit&nbsp;&nbsp; \underbrace
```
NEW:
```
\clubsuit \underbrace
```
Evidence: python: example sum 1·5+2·6+3·7+4·8 = 70 needs «+» signs (the products written side by side mean multiplication); value of the 2024-digit operation = 10117. &nbsp; inside math removed.

## 39 — Δέκα ομόκεντροι κύκλοι
OLD:
```
φροντίζοντας όμως:α) σε
```
NEW:
```
φροντίζοντας όμως:</div><div style="text-align: justify;">α) σε
```
Evidence: Glued «:α)» onto same line as «β)» is split; missing $…$ for 5. Claim verified: md5CD_39.py "signed sums over 2000 random valid sign patterns: {0}" (algebraically: minus-set sum = 10·5·45 + 5·55 = 2525 = 5050/2).

## 39 — Δέκα ομόκεντροι κύκλοι
OLD:
```
ακριβώς 5 "πλην"
```
NEW:
```
ακριβώς $5$ "πλην"
```
Evidence: Glued «:α)» onto same line as «β)» is split; missing $…$ for 5. Claim verified: md5CD_39.py "signed sums over 2000 random valid sign patterns: {0}" (algebraically: minus-set sum = 10·5·45 + 5·55 = 2525 = 5050/2).

## 38 — International Mathematics Competition for University Students 2024 - P
OLD:
```
>Manolis Petrakis</a>
```
NEW:
```
>Μανόλη Πετράκη</a>
```
Evidence: Name in Latin inside Greek sentence; official result list: "Emmanouil Petrakis ... First Prize" (Μανόλης = Εμμανουήλ, as in post #26). The 🎉 Facebook emoji is an <img> with a wrong alt "Downloadable PDFs" and display:block (breaks the sentence); replace by the Unicode emoji.

## 38 — International Mathematics Competition for University Students 2024 - P
OLD:
```
<img style="text-align: left;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://static.xx.fbcdn.net/images/emoji.php/v9/t8c/1/16/1f389.png" alt="Downloadable PDFs"/>
```
NEW:
```
🎉
```
Evidence: Name in Latin inside Greek sentence; official result list: "Emmanouil Petrakis ... First Prize" (Μανόλης = Εμμανουήλ, as in post #26). The 🎉 Facebook emoji is an <img> with a wrong alt "Downloadable PDFs" and display:block (breaks the sentence); replace by the Unicode emoji.

## IMG 25
```
\[\dfrac{b_3a_1^8}{a_2^8b_1} = ?\]
```
Answer: 4 (python: with ratio r of the first progression, \(y=xr^4\); ratio s of the second, \(s^2=2y/x=2r^4\); \(b_3/b_1=s^4=4r^8\), \(a_1^8/a_2^8=r^{-8}\) → 4)

## IMG 29
```
Να βρεθεί το τελευταίο ψηφίο του αριθμού:
\[1^{2^{3^4}} + 2^{3^{4^1}} + 3^{4^{1^2}} + 4^{1^{2^3}}\]
```
Answer: 8 (python: 1 + (2^81 mod 10 = 2) + (3^4 mod 10 = 1) + 4 = 8)

## IMG 41
```
\(X = 8888^{9999}\)
\(Y = 9999^{8888}\)
```
Answer: \(X > Y\) (python: 9999·ln 8888 > 8888·ln 9999 → True)

## IMG 43
```
Korean CSAT Exam Math, Q13, 2008. Difficult Problem with Distance.
Στο σχήμα: η παραβολή \(y = x^2\) και τα σημεία \(P_0, P_1, P_2, P_3\) πάνω της, με ορθές γωνίες στα \(P_1, P_2\).
\(l_n = \overline{P_{n-1}P_n}\)
Ποιο είναι το \(\displaystyle\lim_{n\to\infty} \frac{l_n}{n}\);
```
Answer: not given by the post; if (as the figure suggests) \(P_0=(0,0)\), \(P_0P_1\) has slope 1 and each \(P_nP_{n+1}\perp P_{n-1}P_n\), python gives \(P_1=(1,1), P_2=(-2,4), P_3=(3,9)\), \(l_n=\sqrt2(2n-1)\), limit \(2\sqrt2\) — UNVERIFIED (statement not in post; see DRAFT 43)

## IMG 46
```
Korean CSAT Exam Math, Q23, 2009.
\[\sum_{n=1}^{\infty} a_n a_{n+1} a_{n+1} = \frac{p}{q}\]
What is \(p+q\)?
```
(The image writes \(a_{n+1}\) twice, probably a typo for \(a_{n+2}\); the sequence \(a_n\) is never defined → DRAFT 46.)

## IMG 47
```
\[\sqrt{4444488889} = ?\]
```
Answer: 66667 (python: isqrt(4444488889)=66667 and 66667² = 4444488889 → True)

## DRAFT 28
Part (β) is ill-posed: «Αν προσθέσετε ένα 1 με τον ίδιο τρόπο σε έναν τριψήφιο αριθμό, πόσες φορές μεγαλύτερος θα είναι αυτός;» — python over n = 100…999: the ratio (10n+1)/(1000+n) depends on n and is an integer only for n = 111 (ratio 1); with ratio 3 the equation 7n = 2999 has no integer solution. Part (α) is correct (42857; 428571 = 3·142857, confirmed also by examsbook/byjus "10x + 1 = 3(100000 + x) … x = 42857"). Searched (web, English/Greek) for the original with a three-digit part: not found. Fix (β) from a source or delete it.

## DRAFT 43
Post = only a YouTube-style thumbnail (no text, no video embed). The image does not give the full statement (how the points \(P_n\) are built is only suggested by the figure) and its notation is garbled («ln=Pn−1Pn» for \(l_n=\overline{P_{n-1}P_n}\)). Searched for the official 2008 CSAT 수리 가형 Q13 statement (Korean and English web search, KICE): not found. Add the official statement or delete.

## DRAFT 46
Post = only a thumbnail. The sequence \(a_n\) is not defined anywhere, so the problem cannot be solved; the image also contains a typo (\(a_n a_{n+1} a_{n+1}\)). Searched for CSAT 2009 Q23 (English web search): not found. Add the statement or delete.

## DEAD 32
All 39 PDF links (stcloudstate.edu/mathstat/_files/documents/mathcontest{78,910,1112}exam{2009…2024}.pdf) are dead: they 301 to /math/_files/documents/… which returns 404 for all 39 (curl -L, checked each). The current official page https://www.stcloudstate.edu/math/math-contest/exams.aspx ("Past Math Contest Exams") now says: "Contest exams are available upon request. Email Dr. Keith Agre to request an exam by year or grade level." — no new public location. (The Wayback availability API lists snapshots for 37 of 39 PDFs, e.g. http://web.archive.org/web/20240419081659/https://www.stcloudstate.edu/mathstat/_files/documents/mathcontest78exam2019.pdf; list in /tmp/claude-0/s/436192197584/scratchpad/md5CD_wb32.txt; I could not fetch web.archive.org through the proxy to verify them, so no RELINK.) Main content gone → DEAD (or relink to Wayback if the owner accepts archive links).

## DUP 31 b38/4998051920644972733
Same problem (two trains, radii 12 and 10 km, 150 and 120 km/h, opposite directions, 4 hours); b38 «Κυκλικές τροχιές: Πόσες φορές διασταυρώνονται τα τρένα;» (2023-09-06) has the options (Α)–(Ε), a hint and the answer (Δ) 15. KEEP b38/4998051920644972733, DELETE md5#31.

## DUP 41 b290/4824382587170263006
Same comparison \(8888^{9999}\) vs \(9999^{8888}\); b290 «Which is Greater? The Power Challenge!» has the question in text, a hint and the answer; md5#41 is a bare image. KEEP b290/4824382587170263006, DELETE md5#41.

## DUP 47 a25/4109375634805417058
Same problem \(\sqrt{4444488889}\) («🧮 Άλγεβρα: Ρίζα 4444488889», 2024-08-20, also image-only). md5#47 is older (2024-07-09) and has the text «Να υπολογιστεί:»; with the IMG transcription above it becomes the better one. KEEP md5#47, DELETE a25/4109375634805417058.

## DUP 42 mo11/8110302649742037644
mo11 «🏅 USA Mathematical Talent Search (USAMTS) – Problems and Solutions» (2012) covers Years 10–22 only; md5#42 covers Years 10–34 with the same files.usamts.org PDFs (superset). KEEP md5#42, DELETE mo11/8110302649742037644.

## RELINK 38
https://www.imc-math.org.uk/imc2024/imc2024-day1-questions.pdf -> https://www.imc-math.org.uk/archive/problems/2024/IMC_2024_Day_1_Questions.pdf
https://www.imc-math.org.uk/imc2024/imc2024-day1-solutions.pdf -> https://www.imc-math.org.uk/archive/problems/2024/IMC_2024_Day_1_Solutions.pdf
https://www.imc-math.org.uk/imc2024/imc2024-day2-questions.pdf -> https://www.imc-math.org.uk/archive/problems/2024/IMC_2024_Day_2_Questions.pdf
https://www.imc-math.org.uk/imc2024/imc2024-day2-solutions.pdf -> https://www.imc-math.org.uk/archive/problems/2024/IMC_2024_Day_2_Solutions.pdf
(Evidence: new links read from https://www.imc-math.org.uk/?year=2024&item=problems; each returned 200 application/pdf.)

## DEADLINKS 38
Soft-dead (return 200 but now show only the generic IMC home page, no problem text). Suggested target for all: https://www.imc-math.org.uk/?year=2024&item=problems (200 text/html, lists the 4 PDFs). The 12 links (as in the HTML, with &amp;):
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=day1
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=prob1q
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=prob2q
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=prob3q
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=prob4q
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=prob5q
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=day2
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=prob6q
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=prob7q
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=prob8q
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=prob9q
https://www.imc-math.org.uk/?year=2024&amp;section=problems&amp;item=prob10q
(Note: the link checker's "'ascii' codec" errors on these were a checker bug — it decoded "&sect" as «§»; the URLs themselves answer 200.) The 3 Facebook profile links carry tracking parameters (__cft__/__tn__); consider removing the links.

## DEADLINKS 44
No new location found (not listed on the new site, guessed paths 404). 1997 files (site's year folders start at 1998):
https://www.cemc.uwaterloo.ca/contests/past_contests/1997/1997PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1997/1997PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1997/1997CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1997/1997CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1997/1997FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1997/1997FermatSolution.pdf
"Download all … as single PDF" combined files (17; the new site no longer offers combined PDFs):
https://www.cemc.uwaterloo.ca/contests/past_contests/GaussCombinedG7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/GaussCombinedG8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/GaussCombinedGR78Solutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/PascalCombinedContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/PascalCombinedSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/CayleyCombinedContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/CayleyCombinedSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/FermatCombinedContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/FermatCombinedSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/FryerCombinedContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/FryerCombinedSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/GaloisCombinedContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/GaloisCombinedSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/HypatiaCombinedContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/HypatiaCombinedSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/EuclidCombinedContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/EuclidCombinedSolutions.pdf
Suggestion: remove the six "Download all … as single PDF" rows and the 1997 cells, or point them to https://cemc.uwaterloo.ca/resources/past-contests.

## RELINK 44
(Old pattern https://www.cemc.uwaterloo.ca/contests/past_contests/<Y>/<file> now 301 → cemc.uwaterloo.ca → 404 for all 677. New pattern https://cemc.uwaterloo.ca/sites/default/files/documents/<Y>/<file> found on https://cemc.uwaterloo.ca/resources/past-contests (crawled all category pages: md5CD_cemc_all.txt). Each NEW URL below was requested and returned HTTP 206/200 with content-type application/pdf. 4 files live in a different year folder or with a new name — the last 4 lines. 654 of 677 links mapped.)
https://www.cemc.uwaterloo.ca/contests/past_contests/1998/1998CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1998/1998CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1998/1998CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1998/1998CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1998/1998EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1998/1998EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1998/1998EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1998/1998EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1998/1998FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1998/1998FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1998/1998FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1998/1998FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1998/1998Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1998/1998Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1998/1998Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1998/1998Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1998/1998GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1998/1998GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1998/1998PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1998/1998PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1998/1998PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1998/1998PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1999/1999CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1999/1999CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1999/1999CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1999/1999CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1999/1999EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1999/1999EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1999/1999EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1999/1999EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1999/1999FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1999/1999FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1999/1999FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1999/1999FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1999/1999Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1999/1999Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1999/1999Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1999/1999Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1999/1999GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1999/1999GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1999/1999PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1999/1999PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/1999/1999PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/1999/1999PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2000/2000CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2000/2000CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2000/2000CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2000/2000CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2000/2000EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2000/2000EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2000/2000EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2000/2000EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2000/2000FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2000/2000FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2000/2000FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2000/2000FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2000/2000Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2000/2000Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2000/2000Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2000/2000Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2000/2000GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2000/2000GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2000/2000PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2000/2000PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2000/2000PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2000/2000PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2001/2001PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2001/2001PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2002/2002PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2002/2002PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2003/2003PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2003/2003PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2004/2004PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2004/2004PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2005/2005PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2005/2005PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2006/2006PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2006/2006PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2007/2007PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2007/2007PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2008/2008PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2008/2008PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2009/2009PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2009/2009PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2010/2010PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2010/2010PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2011/2011PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2011/2011PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2012/2012PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2012/2012PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2013/2013PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2013/2013PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014CTMCProblems.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014CTMCProblems.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014CTMCSolutions.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014CTMCSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2014/2014PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2014/2014PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015CTMCProblems.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015CTMCProblems.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015CTMCSolutions.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015CTMCSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2015/2015PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2015/2015PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016CTMCProblems.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016CTMCProblems.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016CTMCSolutions.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016CTMCSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2016/2016PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2016/2016PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017CTMCProblems.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017CTMCProblems.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017CTMCSolutions.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017CTMCSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2017/2017PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2017/2017PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018CTMCProblems.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018CTMCProblems.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018CTMCSolutions.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018CTMCSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2018/2018PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2018/2018PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019CTMCProblems.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019CTMCProblems.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019CTMCSolutions.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019CTMCSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2019/2019PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2019/2019PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020CTMCProblems.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020CTMCProblems.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020CTMCSolutions.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020CTMCSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2020/2020PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021CTMCProblems.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021CTMCProblems.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021CTMCSolutions.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021CTMCSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2021/2021PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2021/2021PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022CTMCProblems.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022CTMCProblems.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022CTMCSolutions.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022CTMCSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2022/2022PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2022/2022PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023CIMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023CIMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023CIMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023CIMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023CSMC.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023CSMC.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023CTMCProblems.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023CTMCProblems.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023CTMCSolutions.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023CTMCSolutions.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023CxMCResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023CxMCResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023Gauss7Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023Gauss7Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023Gauss8Contest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023Gauss8Contest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023GaussResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023GaussResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023GaussSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023GaussSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2023/2023PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2023/2023PascalSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024CTMCProblems.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024CTMCProblems.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024CayleyContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024CayleyContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024CayleyResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024CayleyResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024CayleySolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024CayleySolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024EuclidContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024EuclidContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024EuclidResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024EuclidResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024FGHResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024FGHResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024FermatContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024FermatContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024FermatResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024FermatResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024FermatSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024FermatSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024FryerContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024FryerContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024FryerSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024FryerSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024GaloisContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024GaloisContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024GaloisSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024GaloisSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024HypatiaContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024HypatiaContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024HypatiaSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024HypatiaSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024PascalContest.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024PascalContest.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024PascalResults.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024PascalResults.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020CSMCSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2020CSMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2020/2020EuclidSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2025/2020EuclidSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024CTMCSolutions.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2024/2024CTMCSolution.pdf
https://www.cemc.uwaterloo.ca/contests/past_contests/2024/2024PascalSolution.pdf -> https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2024PascalSolution.pdf

## DEADLINKS 42
None confirmed dead. 213 of 219 files.usamts.org PDFs verified 206 application/pdf over several slow passes; the server rate-limits (429) and resets connections. The 6 below only ever gave resets/429 (never 404), most likely the same rate limiting — recheck by hand:
https://files.usamts.org/Problems_14_1.pdf
https://files.usamts.org/Rubric_30_1.pdf
https://files.usamts.org/Rubric_31_3.pdf
https://files.usamts.org/Solutions_15_4.pdf
https://files.usamts.org/Solutions_20_4.pdf
https://files.usamts.org/Solutions_23_2.pdf

## UNVERIFIED
- 27: every mathcontest.unm.edu URL (root included) answers 403 to curl and WebFetch here (bot/IP block, not proof of death). WebSearch shows the same URL pattern indexed as live, including newer files (e.g. https://mathcontest.unm.edu/PastContests/2025-2026/2025-2026_Problems1.pdf, https://mathcontest.unm.edu/PastContests/2024-2025/2024-2025_Solutions1.pdf), and the Wayback availability API has a 200 snapshot of https://mathcontest.unm.edu/PastContests/2023-2024/2023-2024_Problems1.pdf (2024-09-24). So the 68 links are most likely fine, but I could not verify them individually. Optional: add 2024-2025 and 2025-2026 rows.
- 39: attribution «Αρχιμήδης Μικρών, 1996» — searched hms.gr / web (Greek wording, "Αρχιμήδης 1996 μικροί ομόκεντροι κύκλοι"): no source found. The mathematics is correct (see 39 evidence).
- 26: «77 ομάδες από 42 χώρες» and «στις 7 και 8 Αυγούστου» come from the protothema article (link 200); the official IMC page only says 5–11 August 2024, and the unofficial team list ends at position "79." (with ties), so 77/42 could not be confirmed. The 401 students, 6th team place, three First Prizes and one Second Prize ARE confirmed (official PDFs). IMC awards "First/Second Prize", the article's «χρυσό/αργυρό μετάλλιο» is the usual press wording.
- 37: answer 10117 computed by python (no official answer in the post or found online).
- 48: the 3 images link only to https://ukmt.org.uk/ (403 = bot block, not dead). The post has no papers, only "Click on the images." (English); thin post — consider adding links to the UKMT past-papers pages or merging with md1/mo2 UKMT archive posts.
- 43/46: see DRAFT; no official CSAT statement found.

## TITLE 35: 🏅 Διαγωνισμοί: Άθροισμα ψηφίων του 10²⁰²³ − 20 × 23
## TITLE 36: 🏅 Διαγωνισμοί: 2021 ακέραιοι με γινόμενο το διπλάσιο του αθροίσματός τους
## TITLE 37: 🏅 Διαγωνισμοί: Άθροισμα γινομένων αντίστοιχων ψηφίων δύο αριθμών 2024 ψηφίων
## TITLE 29: Τελευταίο ψηφίο ενός αθροίσματος πύργων δυνάμεων
## TITLE 40: Snow College Math Contest - Previous Tests (2003 - 2024)
(leading space removed)
## TITLE 44: CEMC University of Waterloo - Past Contests and Solutions (1998 - 2024)
(the organisation is the "Centre for Education in Mathematics and Computing (CEMC)" — cemc.uwaterloo.ca home page: "the Centre for Education in Mathematics and Computing (CEMC) is the largest outreach organization…"; page title "Past contests, solutions and results | University of Waterloo - CEMC"; the post's archive actually spans 1997/1998–2024, not "1998 - 2023")

## DESC
- 25: Δύο γεωμετρικές πρόοδοι με κοινούς όρους x και y: να υπολογιστεί το πηλίκο b₃a₁⁸/(a₂⁸b₁).
- 26: Τέσσερις φοιτητές του Μαθηματικού του ΕΚΠΑ κέρδισαν τρία πρώτα βραβεία και ένα δεύτερο στον 31ο διεθνή φοιτητικό διαγωνισμό IMC 2024 στη Βουλγαρία.
- 27: Θέματα και λύσεις των δύο γύρων του UNM-PNM Statewide High School Mathematics Contest του Νέου Μεξικού από το 2004 έως το 2024.
- 28: Αν γράψουμε το 1 στο τέλος ενός πενταψήφιου αριθμού, παίρνουμε το τριπλάσιο από ό,τι αν το γράψουμε στην αρχή. Ποιος είναι ο αριθμός;
- 29: Να βρεθεί το τελευταίο ψηφίο του αθροίσματος 1^(2^(3^4)) + 2^(3^(4^1)) + 3^(4^(1^2)) + 4^(1^(2^3)).
- 30: Πόσοι δεκαψήφιοι αριθμοί με διαφορετικά ψηφία έχουν τα συμμετρικά ζεύγη ψηφίων τους με άθροισμα 9;
- 31: Δύο τρένα κινούνται αντίθετα σε ομόκεντρους κύκλους ακτίνας 12 και 10 km. Πόσες φορές συναντιούνται μέσα σε 4 ώρες;
- 32: Αρχείο θεμάτων του St. Cloud State Mathematics Contest για τις τάξεις 7–12, από το 2009 έως το 2024.
- 33: Πωλήσεις πουκαμίσων με μείωση 15% και αύξηση 15%: πόσα πρέπει να πουληθούν το 2024 για αύξηση 30% σε σχέση με το 2021;
- 34: Να βρεθεί το M + N, αν 4⁴·21²¹·M^M·N^N = 3³·7⁷·14¹⁴·18¹⁸ με M, N ακέραιους.
- 35: Να βρεθεί το άθροισμα των ψηφίων του αριθμού 10²⁰²³ − 20 × 23.
- 36: Το γινόμενο 2021 θετικών ακεραίων ισούται με το διπλάσιο του αθροίσματός τους. Ποια είναι η μεγαλύτερη δυνατή τιμή ενός από αυτούς;
- 37: Μια πράξη ♣ αθροίζει τα γινόμενα των αντίστοιχων ψηφίων δύο αριθμών. Να υπολογιστεί για τους 2024ψήφιους 123123… και 12341234…
- 38: Τα δέκα προβλήματα και οι λύσεις του διεθνούς φοιτητικού διαγωνισμού IMC 2024, με συγχαρητήρια στους βραβευμένους φοιτητές του ΕΚΠΑ.
- 39: Σε δέκα ομόκεντρους κύκλους με τους αριθμούς 1 έως 100 μπαίνουν 50 πρόσημα «πλην». Να δειχθεί ότι το άθροισμα είναι μηδέν.
- 40: Θέματα και λύσεις του Snow College Math Contest για Senior και Junior Division, από το 2003 έως το 2024.
- 41: Ποιος αριθμός είναι μεγαλύτερος, ο 8888⁹⁹⁹⁹ ή ο 9999⁸⁸⁸⁸; Μια κλασική σύγκριση τεράστιων δυνάμεων.
- 42: Προβλήματα, λύσεις και κριτήρια βαθμολόγησης του USA Mathematical Talent Search (USAMTS) από το Year 10 έως το Year 34.
- 43: Πρόβλημα 13 των κορεατικών εξετάσεων CSAT 2008: σημεία πάνω στην παραβολή y = x² και το όριο του lₙ/n.
- 44: Θέματα, λύσεις και αποτελέσματα των διαγωνισμών Gauss, Pascal, Cayley, Fermat, Fryer, Galois, Hypatia, Euclid και CTMC του CEMC Waterloo.
- 45: Θέματα των High School Math Contests του University of South Carolina, από τον 27ο (2013) έως τον 36ο διαγωνισμό (2023).
- 46: Πρόβλημα 23 των κορεατικών εξετάσεων CSAT 2009: άθροισμα σειράς γινομένων όρων μιας ακολουθίας σε μορφή p/q.
- 47: Να υπολογιστεί η τετραγωνική ρίζα του αριθμού 4444488889 χωρίς αριθμομηχανή.
- 48: Σύνδεσμοι προς τους διαγωνισμούς Junior, Intermediate και Senior του UK Mathematics Trust (UKMT).
- 49: Σύνδεσμος προς τα προβλήματα παλαιότερων ετών του Canguro Matemático της Αργεντινής, από το 2017 έως το 2024.

## Notes (no action)
- 33, 34, 35: statements and options re-solved (33: 2021 sales 9200, target 11960 = option (δ); 34: M, N = 8, 9 → M + N = 17, unique positive solution; 35: 10²⁰²³ − 460 = 99…9540, digit sum 18189). No errors.
- 40: all 72 snow.edu PDF links 200 application/pdf. 45: all 10 sc.edu pages 200. 49: oma.org.ar page 200. 26: protothema links 200.
- 28, 30, 33, 34, 35, 36, 37: images are decorative (stars, flag, shirts, letters M N, spoons, MAX, shamrock) — no IMG needed. 39: figure checked, numbering consistent with the text.
- No AI artifacts in 25–49 (the only "nnn" hit is inside an image URL of #39).
