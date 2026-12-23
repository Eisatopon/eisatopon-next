# md5 report — group AB (posts 0–24)

Scripts and outputs: /tmp/claude-0/s/436192197584/scratchpad/md5AB_math.py, md5AB_p9.py, md5AB_p10.py, md5AB_chk.py (all OLD strings verified with content.count(OLD)==1), md5AB_linkres.txt (link check).

## 4 — Πίτσα: «orange slices», όχι «χυμός»
OLD:
```
$3 \dfrac{1}{2}$ κούπας με χυμό πορτοκαλιού
```
NEW:
```
$3 \dfrac{1}{2}$ κούπας με φέτες πορτοκαλιού
```
Evidence: Official statement (2023 AMC 12A/10A Problem 2, AoPS wiki / Po-Shen Loh archive, located with WebSearch): "1/3 of a large pizza together with 3 1/2 cups of orange slices ... A cup of orange slices weighs 1/4 of a pound". The text says orange slices, not orange juice.

## 4 — Πίτσα (2)
OLD:
```
μαζί με $\dfrac{1}{2}$ κούπας με χυμό πορτοκαλιού
```
NEW:
```
μαζί με $\dfrac{1}{2}$ κούπας με φέτες πορτοκαλιού
```
Evidence: same as above.

## 4 — Πίτσα (3)
OLD:
```
Μία κούπα χυμού πορτοκαλιού ζυγίζει
```
NEW:
```
Μία κούπα με φέτες πορτοκαλιού ζυγίζει
```
Evidence: same as above. Python: (1/3)P+(7/2)(1/4)=(3/4)P+(1/2)(1/4) gives P=9/5 = 1 4/5, answer A, which matches the official key. The post uses κιλό where the original has pound; the numbers are unchanged, so this was left as is.

## 4 — Πίτσα (4): πηγή
OLD:
```
2023 AMC, Problem 2
```
NEW:
```
2023 AMC 12A, Problem 2
```
Evidence: AoPS wiki page title "2023 AMC 12A Problems/Problem 2" (the same as 10A Problem 2).

## 4 — Πίτσα (5): Greek capital Alpha among Latin B, C, D, E
OLD:
```
Α. $1\dfrac{4}{5}$
```
NEW:
```
A. $1\dfrac{4}{5}$
```
Evidence: Python: the first character is U+0391 (Greek Alpha), while B, C, D, E are Latin.

## 7 — unclosed div
OLD:
```
</a>
</article>
```
NEW:
```
</a></div>
</article>
```
Evidence: the content opens `<div class="separator" ...>` and never closes it (count==1 checked).

## 10 — OTIS Mock AIME 2024 P14: wrong data in the statement
OLD:
```
$3, 2, 3, 2, 3, 2, 3, 2$
```
NEW:
```
$3, 2, 3, 2, 3, 2$
```
Evidence: Official PDF https://web.evanchen.cc/exams/OTIS-Mock-AIME-2024.pdf (200, application/pdf), Problem 14: "Given that the side lengths of the hole are 3, 2, 3, 2, 3, 2, in that order". A hexagon has 6 sides, not 8.

## 10 — (2) The hole is equiangular, not regular
OLD:
```
μια κανονική εξαγωνική οπή
```
NEW:
```
μια ισογώνια εξαγωνική οπή
```
Evidence: Official: "another equilateral triangle with an equiangular hexagonal hole inside it". With sides 3 and 2 the hexagon cannot be regular.

## 10 — (3) Missing step: the triangles are flipped over; typo «τε»
OLD:
```
αναδιατάσσουμε και τα τρίγωνα και τε τετράπλευρα
```
NEW:
```
αναποδογυρίζουμε τα τρία τρίγωνα και αναδιατάσσουμε και τα έξι κομμάτια
```
Evidence: Official: "He then flips all three triangles over, then rearranges all six pieces to form another equilateral triangle".

## 10 — (4) broken degree sign and doubled «γωνίες»
OLD:
```
σχηματίζουν μεταξύ τους γωνίες $120◦$ γωνίες στο κέντρο
```
NEW:
```
σχηματίζουν μεταξύ τους γωνίες $120^\circ$ στο κέντρο
```
Evidence: "◦" (U+25E6) inside math is not a degree sign. Official: "spaced at 120° angles through the center".

## 10 — (5) Latin a in a Greek word
OLD:
```
άθροισμa
```
NEW:
```
άθροισμα
```
Evidence: Python regex found a mixed Greek/Latin word, "άθροισμa". Answer check (md5AB_p10.py): sympy solves the official solution's system ((c+d+e)²−(a+b+e)²=37, b−c=2, d−a=3, c:d:e=(a+e):(b+e):(c+d)), giving x=c+d=703/56, so m+n=759. This matches the official report: "¶ Answer. 759". The hole area 7²−3·2²=37 (in units of √3/4) is also from the official solution.

## 12 — typo
OLD:
```
συγκρότητα
```
NEW:
```
συγκρότημα
```
Evidence: spelling. Python: (2/5)M=(3/4)W ⇔ 8M=15W, so M=15k and W=8k: (15,8), (30,16), (45,24), …, which is infinitely many answers.

## 13 — raw LaTeX: sin/cos written as plain letters
OLD:
```
$2sinxsiny+3cosy +6cosxsiny=7$
```
NEW:
```
$2\sin x\sin y+3\cos y+6\cos x\sin y=7$
```
Evidence: the plain letters render as products of the variables s·i·n·x. Python: max of LHS = √((2sinx+6cosx)²+9) ≤ √(40+9)=7 (numerical max 6.99998). Equality holds at tan x=1/3 and tan y=√40/3, where sympy gives LHS=7 and tan²x+2tan²y=9.

## 13 — (2)
OLD:
```
<div style="text-align: center;">$tan^2x+2tan^2y$.</div>
```
NEW:
```
<div style="text-align: center;">$\tan^2x+2\tan^2y$.</div>
```
Evidence: as above (answer 9).

## 13 — (3) alt text
OLD:
```
alt="$tan^2x+2tan^2y=?$"
```
NEW:
```
alt="$\tan^2x+2\tan^2y=?$"
```
Evidence: as above.

## 14 — doubled word
OLD:
```
ώστε να να μπορεί
```
NEW:
```
ώστε να μπορεί
```
Evidence: typo. Python: rate 125/h; after 6 h, 500+165=665 remain for 4 h, so 166.25/h, an increase of 33%.

## 15 — doubled word and wrong article
OLD:
```
κινούνται προς τον τον γειτονικό τους, ο $A$ προς το $B$
```
NEW:
```
κινούνται προς τον γειτονικό τους, ο $A$ προς τον $B$
```
Evidence: typo ("τον τον"), and "πύραυλος" is masculine.

## 15 — (2) Greek capital Beta in a Latin word
OLD:
```
Βonus:
```
NEW:
```
Bonus:
```
Evidence: Python: the first character is U+0392 (Greek Beta).

## 15 — (3)
OLD:
```
Πόσο καιρό θα χρειαστεί
```
NEW:
```
Πόσος χρόνος θα χρειαστεί
```
Evidence: wording («καιρός» means weather/long period, here it is seconds).

## 15 — (4) the hexagon must be regular
OLD:
```
ενός εξαγώνου πλευράς
```
NEW:
```
ενός κανονικού εξαγώνου πλευράς
```
Evidence: the problem is only well defined for a regular polygon. Python: the time is a/(v(1−cos(2π/n))), giving square 30 s, triangle 20 s and hexagon 60 s. A numerical pursuit simulation gives 30.0, 20.0 and 60.0 s.

## 16 — broken LaTeX (% inside $…$ is a TeX comment)
OLD:
```
$50\ %$
```
NEW:
```
$50\%$
```
Evidence: an unescaped % in MathJax/TeX comments out the rest of the line, including the closing $.

## 16 — (2)
OLD:
```
$65$ $\%$
```
NEW:
```
$65\%$
```
Evidence: formatting. Python: 1.15N−28 = 0.57(2N−40) gives N=520, the theatre's capacity.

## 18 — runner's name
OLD:
```
Belayneh Densamo
```
NEW:
```
Belayneh Dinsamo
```
Evidence: Wikipedia raw "Marathon_world_record_progression": "| 2:06:50 || [[Belayneh Dinsamo]] || {{flagu|Ethiopia|1987}} || April 17, 1988 ||" (Rotterdam Marathon, rowspan). Kipchoge: "| 2:01:39 || ... [[Eliud Kipchoge]] || [[2018 Berlin Marathon|September 16, 2018]]".

## 18 — (2) grammar
OLD:
```
δύο τέτοιες χρόνους
```
NEW:
```
δύο τέτοιους χρόνους
```
Evidence: «χρόνος» is masculine.

## 18 — (3) wrong answer format (date format and Greek inside math)
OLD:
```
Δώστε την απάντησή σας ως $ΗΗ/ΜΜ/ΕΕ$.
```
NEW:
```
Δώστε την απάντησή σας σε ώρες, λεπτά και δευτερόλεπτα (ώ:λλ:δδ).
```
Evidence: ΗΗ/ΜΜ/ΕΕ is the Greek date format (ημέρα/μήνας/έτος), but the answer is a time. Python: 7610 s (1988) → 7299 s (2018), linear to 2050: 6967.27 s ≈ 1:56:07.

## 23 — the note contradicts the question
OLD:
```
που μεγιστοποιούν τα κέρδη.
```
NEW:
```
για τις οποίες ισχύει η συνθήκη.
```
Evidence: the question asks for the largest h with second-job pay > first-job pay, not for maximum earnings. Python: 200(1−2^{−h}) > 10h holds up to h=19 (it fails at h=20), so the answer is 19.

## RELINK 19
https://www.ffjm.org/fr/archives-du-championnat-international-de-jeux-mathematiques -> https://www.ffjm.org/fr/archives-du-championnat

(The old URL returns 404. The new page returns 200 text/html, title "Archives du championnat | FFJM". It is linked from the ffjm.org home page menu and lists the championships with énoncés/solutions, 38th–40th and earlier. The old URL appears twice in the post, in the image link and in the visible link text: replace both.)

## DEADLINKS 19
(none after the relink)

## IMG 0
```
Δίνεται η ακολουθία με \(a_1=1\) και \[a_{n+1}=\frac{1}{a_1+a_2+\dots+a_n}-\sqrt{2},\quad n=1,2,\dots\] Αν \(b_n=a_1+a_2+\dots+a_n\), να βρεθεί το \(\displaystyle\lim_{n\to\infty} b_n\).
```
Answer: \(\frac{\sqrt{2}}{2}\) (b_{n+1}=b_n+1/b_n−√2. mpmath: b at n=10^6 is 0.70675 and at n=10^6+1 it is 0.70746. The values oscillate around 1/√2=0.70711 with amplitude about 3.5·10^{-4}, which shrinks like 1/√n.)

## IMG 7
```
Να βρεθεί ο μικρότερος θετικός ακέραιος \(j\) τέτοιος ώστε, για κάθε πολυώνυμο \(p(x)\) με ακέραιους συντελεστές και για κάθε ακέραιο \(k\), ο ακέραιος \[p^{(j)}(k)=\left.\frac{d^j}{dx^j}p(x)\right|_{x=k}\] (η \(j\)-οστή παράγωγος του \(p(x)\) στο \(k\)) να διαιρείται με το \(2016\). (Putnam 2016, A1)
```
Answer: \(j=8\). Source: kskedlaya.org/putnam-archive/2016.tex, "Find the smallest positive integer $j$ such that for every polynomial $p(x)$ with integer coefficients and for every integer $k$, the integer ... is divisible by 2016." Solution 2016s.tex: "The answer is $j=8$ ... $8! = 20 \cdot 2016$". Checked: 8!/2016=20 and 2^5∤7!.

## IMG 8
```
Να βρεθούν φυσικοί αριθμοί \(x, y, z\) τέτοιοι ώστε \[x^{y^z}+y^{z^x}+z^{x^y}=1994^{1994}\cdot xyz.\]
```
Answer: not verified (see DRAFT 8).

## IMG 17
```
Έστω \(\mathcal{P}\) το σύνολο των διανυσμάτων \[\mathcal{P}=\left\{\begin{pmatrix}a\\ b\end{pmatrix} : 0\le a\le 2,\ 0\le b\le 100,\ a,b\in\mathbb{Z}\right\}.\] Να βρεθούν όλα τα \(\mathbf{v}\in\mathcal{P}\) για τα οποία το σύνολο \(\mathcal{P}\setminus\{\mathbf{v}\}\) μπορεί να διαμεριστεί σε δύο σύνολα με ίσο πλήθος στοιχείων και ίσο άθροισμα. (Putnam 2018, B1)
```
Answer: τα \(\mathbf{v}=(1,b)\) με \(0\le b\le 100\) και \(b\) άρτιο. Source: kskedlaya.org/putnam-archive/2018.tex, "0 \leq a \leq 2, 0 \leq b \leq 100 ... can be partitioned into two sets of equal size and equal sum". 2018s.tex: "The answer is the collection of vectors $(1,b)$ where $0 \leq b \leq 100$ and $b$ is even."

## IMG 21
```
Χωρίς αριθμομηχανή, να υπολογιστεί η τιμή της παράστασης \[\frac{1^4+2007^4+2008^4}{1^2+2007^2+2008^2}.\]
```
Answer: \(4030057\) (=2007²+2007+1. Python Fraction gives exactly 4030057. The identity 1+a⁴+(a+1)⁴=2(a²+a+1)² was checked.)

## DRAFT 8
The image holds the whole problem, x^{y^z}+y^{z^x}+z^{x^y}=1994^{1994}·xyz, with no source and no answer. Searches for the exact equation turned up no source or solution: WebSearch "1994^{1994} xyz x^{y^z}+y^{z^x}+z^{x^y}", "find natural x y z ... = 1994^1994 xyz olympiad", and "x^{y^z}+y^{z^x}+z^{x^y}". I could not settle by computation whether solutions exist. Partial checks: x=y=z is impossible (3x^{x^x}=1994^{1994}x³ forces 3|1994), and at least one variable must be even (parity). The main content cannot be verified, so this stays DRAFT until a source is found. Title «Πολύπλοκος υπολογισμός» is also uninformative.

## DRAFT 17
The image has wrong data. It reads "0 ≤ a ≤ 1" and "partitioned into sets", but the official Putnam 2018 B1 has 0 ≤ a ≤ 2 and "two sets of equal size and equal sum" (kskedlaya 2018.tex, quoted above). With a∈{0,1}, |P\{v}|=201 is odd, so the problem in the image is impossible as stated. The post consists only of this image. Add the IMG 17 transcription, or replace the image, before publishing.

## UNVERIFIED
- 3: The YouTube playlist is alive (oembed 200, title "Grade 7 & 8 - Basic IQ Mathematics", channel "IQ MATH, SCIENCE & LOGICAL REASONING"). The "234 video" count in the title could not be read from the playlist page.
- 1: The text says «Le Kangourou 2025 aura lieu le jeudi 20 mars», which is outdated (2024/25 news). All three links return 200 (resultats.mathkang.org, mathkang.org/concours/sujsol2024.html, www2.mathkang.org/default.html). I did not check the current Kangourou date.
- 11: The Putnam 1942 attribution was confirmed via Kalva (mks.mff.cuni.cz/kalva/putnam/psoln/psol423.html, titled "Does ∑n≥0 n! k^n/(n + 1)^n converge or diverge for k = 19/7?"). The answer was computed: the ratio test limit is k/e = 0.99853 < 1 (19/7 = 2.714286 < e), so the series converges. No change needed.

## Link check summary
- 6 (UNG): 80 links. All 64 PDFs return 200 application/pdf, and the 16 accordion links (sample-questions.php#...) return 200. No dead links. The live page now also has 2024 and 2025. 2011 and 2020–2022 are absent from both the site and the post, so the title "2004 - 2023" is fine.
- 20 (Mathex): Drive folder 200, "Questions&answers - Google Drive", with year folders up to 2025 and zips from 2007.
- 19: relinked above.
- 1, 3: alive.

## DUP 5 e2:5481613285806729931
Both posts are the same short problem, solve m^n=n^m, with no solution given. md5 #5 states the domain (positive integers). e2's post («🧮 Άλγεβρα: η mⁿ = nᵐ χωρίς λογαρίθμους») gives no domain. Python: the solutions are m=n, (2,4) and (4,2). KEEP md5 5, DELETE e2 5481613285806729931 (or merge the «χωρίς λογαρίθμους» remark into #5).

## TITLE 2: 🏅 Διαγωνισμοί: Είναι το 1+√2 άθροισμα δύο τετραγώνων της μορφής (x+y√2)²;
## TITLE 5: Η εξίσωση m^n = n^m στους θετικούς ακεραίους
## TITLE 7: Putnam 2016 A1: Ο μικρότερος j ώστε η p^(j)(k) να διαιρείται με το 2016
## TITLE 8: Εκθετική εξίσωση: x^(y^z)+y^(z^x)+z^(x^y) = 1994^1994·xyz
## TITLE 9: Ισορροπημένο και έκκεντρο σύνολο σημείων (IMO 2015)
## TITLE 17: Putnam 2018 B1: Διαμέριση συνόλου διανυσμάτων σε δύο ισοπληθή σύνολα με ίσο άθροισμα
## TITLE 21: 🏅 Διαγωνισμοί: (1+2007⁴+2008⁴)/(1+2007²+2008²) χωρίς αριθμομηχανή
## TITLE 4: Πίτσα και φέτες πορτοκαλιού: Πόσο ζυγίζει η πίτσα; (AMC 12A 2023)

Notes on titles: 9 has the typo «Ισσοροποημένο» (also in the image alt text). Post 9 is IMO 2015 Problem 1 (AoPS wiki located via WebSearch; the statement matches). Python (md5AB_p9.py) confirms that regular n-gons are balanced and centre-free for odd n=3..11 and not balanced for even n, consistent with the official answer "all odd n ≥ 3". No author names in titles.

## Other notes (no action required)
- 22: leftover Google-Translate `<span style="vertical-align: inherit;">` wrappers (invisible). Answer 3/4 (Monte Carlo 0.7494).
- 24: brute force over distinct digits 1–9: unique solution S=1, A=3, T=9, R=2 (139² = 19321).
- 2: No. Comparing rational parts gives (x−y√2)²+(z−t√2)² = 1−√2 < 0, which is impossible (sympy expansion in md5AB_p9.py).
- 9: «έκκεντρο» is a loose rendering of "centre-free", and the post does not name IMO 2015 as its source.

## DESC
- 0: Ακολουθία με a₁=1 και a_{n+1}=1/(a₁+…+a_n)−√2: ζητείται το όριο του αθροίσματος b_n=a₁+…+a_n.
- 1: Ανακοίνωση του γαλλικού διαγωνισμού Kangourou des Mathématiques με συνδέσμους για τα αποτελέσματα και τα θέματα του 2024.
- 2: Υπάρχουν ρητοί x, y, z, t ώστε το 1+√2 να γράφεται ως (x+y√2)²+(z+t√2)²; Ένα πρόβλημα ύπαρξης από διαγωνισμό.
- 3: Λίστα YouTube με βίντεο «Grade 7 & 8 – Basic IQ Mathematics» με μαθηματικά προβλήματα λογικής για μαθητές.
- 4: Πρόβλημα 2 του AMC 12A 2023: από τη σύγκριση βαρών με πίτσα και φέτες πορτοκαλιού βρίσκουμε το βάρος μιας πίτσας.
- 5: Να λυθεί στους θετικούς ακεραίους η εκθετική εξίσωση m^n = n^m, ένα κλασικό πρόβλημα διαγωνισμών.
- 6: Αρχείο με θέματα και λύσεις του Math Tournament του University of North Georgia (2004–2023), σε μορφή PDF.
- 7: Putnam 2016 A1: ο μικρότερος j ώστε η j-οστή παράγωγος κάθε ακέραιου πολυωνύμου σε ακέραιο να διαιρείται με το 2016.
- 8: Να βρεθούν φυσικοί x, y, z που ικανοποιούν την εκθετική εξίσωση x^(y^z)+y^(z^x)+z^(x^y)=1994^1994·xyz.
- 9: Ισορροπημένα και έκκεντρα πεπερασμένα σύνολα σημείων του επιπέδου: ύπαρξη για κάθε n και για ποια n ισχύουν και τα δύο.
- 10: OTIS Mock AIME 2024: ισόπλευρο τρίγωνο κόβεται σε έξι κομμάτια που σχηματίζουν τρίγωνο με εξαγωνική οπή· βρείτε το x.
- 11: Putnam 1942: συγκλίνει ή αποκλίνει η σειρά Σ n!·k^n/(n+1)^n για k=19/7; Μια λεπτή εφαρμογή του κριτηρίου λόγου.
- 12: Τα 2/5 των ανδρών είναι παντρεμένοι με τα 3/4 των γυναικών: πόσοι άνδρες και πόσες γυναίκες ζουν στο συγκρότημα;
- 13: Αν 2sinx·siny+3cosy+6cosx·siny=7, να υπολογιστεί το άθροισμα tan²x+2tan²y.
- 14: Ομάδα επεξεργάζεται 1250 αντικείμενα σε 10 ώρες και δέχεται 165 επιπλέον: κατά τι ποσοστό πρέπει να αυξήσει τον ρυθμό;
- 15: Τέσσερις πύραυλοι στις κορυφές τετραγώνου κυνηγούν ο ένας τον άλλο: πότε συναντώνται; Και για τρίγωνο και εξάγωνο.
- 16: Δύο γεμάτες παραστάσεις με διαφορετικό ποσοστό παιδιών και κοινούς θεατές: πόσες θέσεις έχει το θέατρο;
- 17: Putnam 2018 B1: για ποια διανύσματα v το σύνολο P χωρίς το v διαμερίζεται σε δύο ισοπληθή σύνολα με ίσο άθροισμα;
- 18: Με γραμμική προέκταση δύο παγκόσμιων ρεκόρ μαραθωνίου (1988, 2018) εκτιμάται ο χρόνος του ρεκόρ το 2050.
- 19: Σύνδεσμος προς τα αρχεία του Championnat des Jeux Mathématiques et Logiques της FFJM με θέματα και λύσεις.
- 20: Φάκελος Google Drive με θέματα και απαντήσεις του διαγωνισμού Mathex της Auckland Mathematical Association (2007–2023).
- 21: Υπολογισμός χωρίς αριθμομηχανή του κλάσματος (1⁴+2007⁴+2008⁴)/(1²+2007²+2008²) με μια έξυπνη ταυτότητα.
- 22: Δύο αριθμοί επιλέγονται τυχαία από το (0,1): ποια η πιθανότητα η διαφορά τους να είναι το πολύ 1/2;
- 23: Σταθερή αμοιβή 10 την ώρα ή 100 την πρώτη ώρα με υποδιπλασιασμό: για πόσες ώρες συμφέρει η δεύτερη δουλειά;
- 24: Κρυπτάριθμος √STARS = SAT: να βρεθούν τα διαφορετικά ψηφία A, R, S, T από το 1 έως το 9.
