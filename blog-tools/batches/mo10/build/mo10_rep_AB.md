# mo10 — group AB (indices 0–24)

What I checked and how. I read the 'content' HTML of all 25 posts and looked at every image in mo10i/ (00–15, 23). I recomputed the answers with Python/sympy:
- #0: weekday computation with datetime (mo10AB_calc.py, mo10AB_calc0.py).
- #1: counterexamples (mo10AB_calc.py, mo10AB_calc1.py).
- #2: random tests of greedy-min against greedy-max routes (mo10AB_calc2.py).
- #3: rectangle count (mo10AB_calc.py).
- #4: exact schedule with fractions (mo10AB_calc4.py).
- #14: BFS over all triples ≤15 (mo10AB_calc14.py).
- #15: exhaustive splits of 3000 random graphs with maximum degree 3 (mo10AB_calc15.py).
- #22: full solution set of the system (mo10AB_calc22.py).
- #23: numeric integral (mo10AB_calc.py).

I compared sources:
- NIMO 2015 statement (Hugging Face copy of the AoPS NIMO problem).
- futilitycloset 2014-03-03 «Reunion» (Russia 1999).
- AoPS printable collection c4456, «Romania Team Selection Test 2001».
- Kalva sh81.html.
- ru.wikipedia raw «Всесоюзная олимпиада школьников по математике» (host city and year of each All-Union olympiad).
- en.wikipedia raw «Balkan Mathematical Olympiad», «List of International Mathematical Olympiads», «Crux Mathematicorum», «Concrete Mathematics».
- HMS PDFs: «Greece_medal_BMO.pdf» and «ΕΝΗΜΕΡΩΣΗ Μάιος–Ιούνιος 2014».
- Moldovan ministry report on BMO 2014.
- imo-official.org pages.

I tested every link with curl -L. For the Drive files of #16–#21 and the mo7 shortlist posts I downloaded each file and compared md5, pdfinfo and the first page. Every OLD block below was checked with content.count(OLD)==1.

## 0 — Λάθος δεδομένο: η 1η μέρα του έτους N+2 είναι Παρασκευή (με «Πέμπτη» το πρόβλημα έχει δύο απαντήσεις)
OLD:
```
είναι Πέμπτη. Αν
```
NEW:
```
είναι Παρασκευή. Αν
```
Evidence:
- The original NIMO 2015 problem (AoPS «2015 NIMO Problems», quoted from the Hugging Face dataset Light-R1-Filtered-Numeric) reads: "Suppose the last day of year $N$ is a Tuesday while the first day of year $N+2$ is a Friday. The fourth Sunday of year $N+3$ is the $m$th day of January. What is $m$? *Based on a proposal by Neelabh Deka*". Answer 23.
- mo10AB_calc.py with the post's «Πέμπτη»: N=2002 gives 2005-01-23, N=2013 gives 2016-01-24, N=2024 gives 2027-01-24, and so on. Both m=23 and m=24 occur, so the problem is ill-posed.
- mo10AB_calc0.py with «Παρασκευή»: N=2019, 2047, 2075 all give the 4th Sunday on Jan 23, so m=23 is unique.

## 0 — Περιττό εισαγωγικό στο τέλος
OLD:
```
να βρεθεί ο $m$."
```
NEW:
```
να βρεθεί ο $m$.
```
Evidence: stray «"» with no opening quote.

## 4 — Λατινικό H σε ελληνική λέξη
OLD:
```
H μοτοσικλέτα δεν
```
NEW:
```
Η μοτοσικλέτα δεν
```
Evidence: the character is U+0048 (Latin), not Greek Eta. The answer is verified. The futilitycloset.com «Reunion» (2014-03-03) says: "A Russian problem from the 1999 Mathematical Olympiad … Can the three of them reach grandmother's house in 3 hours? … Yes. … drive 24 kilometers … meet the second son 9 kilometers from home …". mo10AB_calc4.py gives: drop A at 24, meet B at 9 at t=9/5, father and B arrive at 3, A arrives at 3.

## 4 — Εικόνα από http (mixed content)
OLD:
```
src="http://www.futilitycloset.com/wp-content
```
NEW:
```
src="https://www.futilitycloset.com/wp-content
```
Evidence: curl -L http://…/2014-03-03-reunion.png → 308 → https://www.futilitycloset.com/wp-content/uploads/2014/03/2014-03-03-reunion.png 200.

## 5 — Ορθογραφικά (κενό, τόνοι)
OLD:
```
στοΠλέβεν
```
NEW:
```
στο Πλέβεν
```
OLD:
```
Ζητρίδης Αντωνιος
```
NEW:
```
Ζητρίδης Αντώνιος
```
OLD:
```
Χαχάμης Νεστορας
```
NEW:
```
Χαχάμης Νέστορας
```
Evidence: these are typos. The facts in the post are verified:
- en.wikipedia raw «Balkan Mathematical Olympiad»: "*The 31st BMO was held in [[Pleven]], Bulgaria on 2–7 May 2014."
- HMS «Greece_medal_BMO.pdf», 2014 row: "2014 Πλέβεν", Gold 2 «Π. Δημάκης, Α. Σκιαδόπουλος», Silver 0, Bronze 3 «Π. Ντούνης, Ν. Χαχάμης, Α. Ζητρίδης», HM 1 «Μ. Σαράντης», leaders «Σ. Μπραζιτίκος, Ξ. Δημητρίου».
- HMS ΕΝΗΜΕΡΩΣΗ Μάιος–Ιούνιος 2014: "31 Βαλκανική Μαθηματική Ολυμπιάδα … στο Πλέβεν … κατέκτησαν δυο Χρυσά και τρία Χάλκινα μετάλλια".
- Moldovan ministry report: "au participat 110 elevi din 19 ţări". This agrees with 10+9=19. The UKMT page says "20 participating (member and guest) countries", which is a minor discrepancy and needs no change.

## 6 — Νέα διεύθυνση PDF ΕΜΕ (μικροί, 1ος σύνδεσμος)
OLD:
```
<a href="http://www.hms.gr/sites/default/files/subsites/competitions/2013/prokrimatikos_neon_2014_sol.pdf"><span style="color: #990000;
```
NEW:
```
<a href="https://hms.gr/wp-content/uploads/2023/02/prokrimatikos_neon_2014_sol.pdf"><span style="color: #990000;
```
## 6 — (μικροί, 2ος σύνδεσμος)
OLD:
```
<a href="http://www.hms.gr/sites/default/files/subsites/competitions/2013/prokrimatikos_neon_2014_sol.pdf"><span style="font-size: large;">Προκριματικού
```
NEW:
```
<a href="https://hms.gr/wp-content/uploads/2023/02/prokrimatikos_neon_2014_sol.pdf"><span style="font-size: large;">Προκριματικού
```
## 6 — (μεγάλοι, 1ος σύνδεσμος)
OLD:
```
<a href="http://www.hms.gr/sites/default/files/subsites/competitions/2013/prokrimatikos_seniors_2014_sol.pdf"><span style="font-size: large;"><span
```
NEW:
```
<a href="https://hms.gr/wp-content/uploads/2023/02/prokrimatikos_seniors_2014_sol.pdf"><span style="font-size: large;"><span
```
## 6 — (μεγάλοι, 2ος σύνδεσμος)
OLD:
```
<a href="http://www.hms.gr/sites/default/files/subsites/competitions/2013/prokrimatikos_seniors_2014_sol.pdf"><span style="font-size: large;">Προκριματικού
```
NEW:
```
<a href="https://hms.gr/wp-content/uploads/2023/02/prokrimatikos_seniors_2014_sol.pdf"><span style="font-size: large;">Προκριματικού
```
Evidence: curl -L on the new URLs returns 200 application/pdf (208867 and 348782 bytes). Page 1 of each is on ΕΜΕ letterhead. The seniors file says «Προκριματικός διαγωνισμός 2014 / 12 Απριλίου 2014» and the neon file says «12 Απριλίου 2014». The old URLs give 404.

## 8 — Ο ιστότοπος imo2014.org.za είναι πλέον ξένος (όχι της IMO)
OLD:
```
<a href="http://www.imo2014.org.za/?AspxAutoDetectCookieSupport=1">
```
NEW:
```
<a href="https://www.imo-official.org/editions/2014/">
```
OLD:
```
Κάντε κλικ στην εικόνα, για να επισκεφτείτε την ιστοσελίδα της φετινής 55ης Διεθνούς Μαθηματικής Ολυμπιάδας (ΙΜΟ), που θα γίνει στο Κέιπ Τάουν της Νότιας Αφρικής.
```
NEW:
```
Κάντε κλικ στην εικόνα, για να δείτε τη σελίδα της 55ης Διεθνούς Μαθηματικής Ολυμπιάδας (ΙΜΟ 2014, Κέιπ Τάουν, Νότια Αφρική) στον επίσημο ιστότοπο της IMO.
```
Evidence:
- imo2014.org.za now returns a page titled "IMO2014 — olympiad mathematics desk" that says "Independent desk. Not the IMO and not a national olympiad body".
- https://www.imo-official.org/editions/2014/ returns 200 with «55th IMO 2014».
- imo-official.org/results/team/year/2014/ says: "55th IMO 2014 – Team Results Cape Town, South Africa · 101 teams".
- en.wikipedia raw «List of International Mathematical Olympiads»: "{{flagicon|RSA}} [[Cape Town]] … 2014 || July 3 – July 13".

## 9 — Σύνδεσμος imo-official (η παλιά σελίδα δίνει «Page Not Found»)
OLD:
```
<a href="http://www.imo-official.org/country_info.aspx?code=BGD">
```
NEW:
```
<a href="https://www.imo-official.org/countries/BGD">
```
Evidence: the old URL is a soft 404 (HTTP 200, but the body says "Page Not Found The requested page does not exist."). https://www.imo-official.org/countries/BGD says: "Bangladesh … 2005 First Participation 22 Participations". This also confirms the post's «από το 2005». matholympiad.org.bd works (200, redirects to https).

## 10 — (μόνο αν κρατηθεί· βλ. DUP 10 mo9#34) διορθώσεις όπως στη mo9#34
OLD:
```
Concrete Mathematics, 2nd Edition, Addison-Wesley, 1989.
```
NEW:
```
Concrete Mathematics, 2nd Edition, Addison-Wesley, 1994.
```
Evidence: en.wikipedia raw «Concrete Mathematics»: "|edition=2nd |publisher=[[Addison-Wesley Professional]] |location=Reading, MA, USA |date=February 1994" (1st edition "|date=1989").

OLD:
```
In Polya \’s Footsteps: Misscelaneous Problems
```
NEW:
```
In Pólya’s Footsteps: Miscellaneous Problems
```
Evidence: en.wikipedia raw «Crux Mathematicorum» cites "|title=In Polya's Footsteps: Miscellaneous Problems and Essays |… |year=1997". The «\’» is a leftover escape shown as text.

OLD:
```
Kiselev\’s Geometry
```
NEW:
```
Kiselev’s Geometry
```
Evidence: leftover backslash escape.

OLD:
```
Principles and Techiques in Combinatorics
```
NEW:
```
Principles and Techniques in Combinatorics
```
OLD:
```
John Willey and Sons
```
NEW:
```
John Wiley and Sons
```
OLD:
```
1850 exercices de mathemathique
```
NEW:
```
1850 exercices de mathématique
```
OLD:
```
E.J. Barbeau, M.S. Klamkin. W.O.J. Moser
```
NEW:
```
E.J. Barbeau, M.S. Klamkin, W.O.J. Moser
```
Evidence: these are typos (Techniques, Wiley, mathématique, a full stop instead of a comma between authors). The first three are already corrected in mo9#34 (mo9 new-content.json).

OLD:
```
<a href="http://www.imomath.com/index.php?options=347&amp;lmm=0">imomath</a>
```
NEW:
```
imomath.com
```
Evidence: curl -L returns 404. This is the same fix as in mo9#34.

## 11 — Νεκρός σύνδεσμος (503) → επίσημο αρχείο IMOmath
OLD:
```
<a href="http://173.44.39.12/~totalsch/database/pcpdf/f1/f41.pdf">
```
NEW:
```
<a href="https://www.imomath.com/othercomp/Journ/ineq.pdf">
```
Evidence:
- en.wikipedia raw «Crux Mathematicorum»: "<ref>[http://www.imomath.com/othercomp/Journ/ineq.pdf Inequalities Proposed in ''Crux Mathematicorum''] from [https://www.imomath.com/ IMOmath.com]</ref>".
- curl -L returns 200 application/pdf (1413725 bytes). Page 1 reads: "Inequalities proposed in “Crux Mathematicorum” (from vol. 1, no. 1 to vol. 4, no. 2 known as “Eureka”) Complete and up-to-date: October 7, 2006".
- The old IP link returns 503.

## 12 — Τόνος / λατινικό B
OLD:
```
Πως μπορεί
```
NEW:
```
Πώς μπορεί
```
OLD:
```
B) Να αποδειχθεί
```
NEW:
```
Β) Να αποδειχθεί
```
Evidence: «Πώς» here is an interrogative and takes an accent. «B» is U+0042 (Latin), while part «Α)» uses Greek Alpha. The source label «7η … 1973 (Κισινιόφ)» matches ru.wikipedia: "* VII Всесоюзная олимпиада школьников по математике — [[Кишинёв]], [[1973]] г."

## 13 — Λάθος έτος: η 6η Πανενωσιακή (Τσελιάμπινσκ) έγινε το 1972
OLD:
```
6η Πανενωσιακή Μαθηματική Ολυμπιάδα 1971 (Τσελιάμπινσκ)
```
NEW:
```
6η Πανενωσιακή Μαθηματική Ολυμπιάδα 1972 (Τσελιάμπινσκ)
```
Evidence: ru.wikipedia raw «Всесоюзная олимпиада школьников по математике»: "* VI Всесоюзная олимпиада школьников по математике — [[Челябинск]], [[1972]] г." and "* V … — [[Рига]], [[1971]] г.". The 1971 olympiad was the 5th, in Riga.

## 15 — Ασαφής/λανθασμένη διατύπωση του συμπεράσματος
OLD:
```
κάθε βουλευτής του ιδίου σώματος να έχει το πολύ έναν εχθρό
```
NEW:
```
κάθε βουλευτής να έχει το πολύ έναν εχθρό μέσα στο σώμα του
```
Evidence: as written, the sentence says each MP has at most one enemy in total. That cannot be achieved by splitting, since an MP with 3 enemies keeps 3 enemies. The intended (classic) claim is «at most one enemy in his own house». mo10AB_calc15.py checked 3000 random graphs with maximum degree 3 (n ≤ 12) exhaustively: in every one a split with at most one enemy inside each house exists (0 failures). The source «13η … 1979 (Τιφλίδα)» matches ru.wikipedia: "* XIII … — [[Тбилиси]], [[1979]] г."

## 17 — «48nd» → «48th» στο εισαγωγικό κείμενο
OLD:
```
<strong>48nd International Mathematical Olympiad 2007 - Problem shortlist with solutions</strong>
```
NEW:
```
<strong>48th International Mathematical Olympiad 2007 - Problem shortlist with solutions</strong>
```
Evidence: page 1 of the PDF (Drive 1CiN72qSf93erul460gjRcppJe86oVzVN) reads "48th International Mathematical Olympiad Shortlisted Problems with Solutions".

## 22 — Λάθος έτος: Romania TST 2001 (42η IMO = 2001)
OLD:
```
Selection examination for the 42nd IMO 2011
```
NEW:
```
Selection examination for the 42nd IMO 2001
```
Evidence:
- The AoPS printable collection c4456 is headed "Romania Team Selection Test 2001 … Day 1 1 Show that if a, b, c are complex numbers that such that (a + b)(a + c) = b (b + c)(b + a) = c (c + a)(c + b) = a then a, b, c are real numbers."
- en.wikipedia «List of International Mathematical Olympiads» lists 2011 as the 52nd IMO.
- The statement itself is true. mo10AB_calc22.py finds 5 solutions, (0,0,0), (1/4,1/4,1/4) and three cyclic permutations of (1.24698, −0.445042, −1.801938), all real. The Gröbner basis has last polynomial 4w^5+3w^4−9w^3−2w^2+w, whose roots are all real.

## 23 — Νεκρός σύνδεσμος λύσης (Dropbox 404) → απάντηση
OLD:
```
Η <a href="https://dl.dropboxusercontent.com/u/77659381/%CE%9C%CE%95%CE%A1%CE%9F%CE%A3%202%CE%BF/%CE%95%CE%BC%CE%B2%CE%B1%CE%B4%CF%8C%CE%BD%20%CF%87%CF%89%CF%81%CE%AF%CE%BF%CF%85_Romanidis_11_7_13.pdf">λύση</a> της άσκησης από τον Νίκο Φραγκάκη (Ιεράπετρα).
```
NEW:
```
Απάντηση: $E=10+2\pi$. Για $0\le x\le 4$ είναι $f(x)=\sqrt{8-(x-2)^2}$ (τόξο κύκλου κέντρου $(2,0)$ και ακτίνας $2\sqrt{2}$) και για $4\le x\le 6$ είναι $f(x)=x-2$. Έτσι το εμβαδόν είναι τεταρτοκύκλιο $2\pi$ + τρίγωνο $4$ + τραπέζιο $6$. (Η λύση του Νίκου Φραγκάκη, Ιεράπετρα, δεν είναι πλέον διαθέσιμη online.)
```
Evidence: the Dropbox public link returns 404. √(16x²−8x³+x⁴)=|x(x−4)|. mo10AB_calc.py: the numeric ∫₀⁶ f = 16.28 and 10+2π = 16.2832. The source «24th Spanish MO 1988 – First Round» is consistent with the IEC compilation, which lists «Problemes de la XXIV Olimpíada Matemàtica … Primera fase … 1987-88». Owner's choice: alternatively keep only the credit text without the link.

## 24 — iframe που δεν φορτώνει ποτέ (βλ. DUP 24 mo3#6)
OLD:
```
<iframe height="540" src="http://www.imo-official.org/" width="440"></iframe>
```
NEW:
```
<a href="https://www.imo-official.org/">www.imo-official.org</a>
```
Evidence: curl -I https://www.imo-official.org/ returns "x-frame-options: DENY" and "content-security-policy: … frame-ancestors 'none'". The http src is also mixed content on an https blog. The iframe therefore shows an empty or blocked box.

## DRAFT 1
«IMO 1981 Shortlisted Problems with Solutions» is fabricated, with the same template as the fabricated mo9 1982–1985 posts. The real page https://prase.cz/kalva/short/sh81.html (200) is titled "22nd IMO 1981 shortlisted problems" and has numbered problems. It begins "1. A 3 x 3 cube is assembled from 27 white unit cubes…", "2. Let Fn be the Fibonacci sequence…", "3. … a n+1 = (1 + 4a n + √(1 + 24a n ))/16 …". It has no A/C/G/N sections, and none of the post's statements appear (grep for 'digit', 'orthocent', 'f(x+y)', 'tile': none). All 9 «S» links (soln/sh81a1.html, …) return 404, and the real pattern soln/sh811.html also returns 404. False or empty statements:
- G1 «AH²+BH²+CH²=9OG²» is false. For a random triangle, LHS=9.5006 and RHS=0.9254 (mo10AB_calc.py).
- A2 is false. For n=2, x=(100, 10⁻⁴): LHS=1.0098 < RHS=1.8182.
- C1 «T_{2n+1}=0» is false for the straight pentomino. The I-pentomino tilings of 5×n for n=1..8 number [1,1,1,1,2,3,4,5] (mo10AB_calc1.py).
- C3 is false for n=1, x₁=−0.5. The condition floor≤0≤ceil holds, but p₁=1≤x₁ fails.
- C2 is trivial (T=∅).
- G2 «has special properties» is not a statement.
- N1 is a textbook theorem.

The cover image says «EisatoponAI». The title also has a trailing space. To rebuild the post, use the real sh81.html (problems 1–… with solutions soln/sh811.html etc., which currently return 404, so link only the problems page).

## DEAD 7
The post's only content is the link «31η ΒΑΛΚΑΝΙΚΗ ΜΑΘΗΜΑΤΙΚΗ ΟΛΥΜΠΙΑΔΑ» (and the image) to http://www.hms.gr/node/833, which returns 404. The «final ranking» it promises is not in the post.
- Searched: WebSearch on hms.gr for the 2014 τελική κατάταξη of Archimedes and the selection exam; hms.gr/wp-content/uploads/2023/02/ (where the other 2014 files moved) has only Arximides_2014solutionsfinal.pdf and the prokrimatikos PDFs, not the ranking.
- archive.org has a snapshot (20140419) but it is blocked from this environment.
- The title also has 109 characters (see TITLE 7).

Recommendation: delete, or link the 2014 results from HMS if the owner can find the file.

## DUP 10 mo9#34
KEEP mo9#34, DELETE 10. Both posts have the same imomath book list: 130 lines each, and line by line only 7 lines differ. Those 7 are the typos already corrected in mo9#34 (mathématique, Concrete Mathematics 1994, Pólya’s / Miscellaneous, Wiley, Kiselev’s, Techniques, «Πηγή: imomath.com»). mo9#34 is the corrected version and has the more complete title.

## DUP 16 mo7#32
KEEP mo7#32, DELETE 16. Same Drive PDF: md5 ce2ff5352b… for both files (18hLIssuNVv32mjwJmasWn9pD0vDw3k6Q and 0B1wl0ZTW2zvOOHlSdmNDTHJDR00), 65 pages, Title «IMO 2006 Shortlisted Problems». Both are bare embeds of equal quality. mo7 is the consistent series «IMO 20xx: Shortlisted Problems with solutions (pdf)», which follows the mo9 precedent (DUP mo9#18 → keep mo7#31).

## DUP 17 mo7#31
KEEP mo7#31, DELETE 17. Both are the «48th IMO … Shortlisted Problems with Solutions» PDF: #17 has 65 pages (md5 1e9ceba75d…) and mo7#31 has 64 pages (md5 3664da291b…), with the same first page. mo9#18 (another 2007 copy) was already marked DUP → keep mo7#31.

## DUP 18 mo7#29
KEEP mo7#29, DELETE 18. Identical file: md5 739a314c19…, 90 pages, «Bremen … Germany 2009 Problem Shortlist with Solutions».

## DUP 19 mo7#30
KEEP mo7#30, DELETE 19. Identical file: md5 262ea5614d…, 53 pages, «IMO 2008 Shortlisted Problems».

## DUP 20 mo7#27
KEEP mo7#27, DELETE 20. Identical file: md5 15d5eb3587…, 77 pages, «51st International Mathematical Olympiad Shortlisted Problems with Solutions».

## DUP 21 mo7#26
KEEP mo7#26, DELETE 21. Identical file: md5 20c08740a1…, 77 pages, «Problem Shortlist IMO2011».

All Drive /view links for #16–#21 and mo7#26/27/29–32 return 200. All the files are genuine official shortlists. (Side note on mo7#26: its cover image alt text «Διαφορικός και ολοκληρωτικός λογισμός…» does not fit a shortlist.)

## DUP 24 mo3#6
KEEP mo3#6, DELETE 24. Both posts are «the official IMO site» in an iframe of imo-official.org. mo3#6 adds a link and a 3-sentence description, while #24 has only one line and an http iframe. Note: imo-official.org forbids framing (X-Frame-Options: DENY), so the iframe in mo3#6 is also empty. A plain link is enough there too.

Checked, not DUP: #5 vs #25 (BMO 2014 vs BMO 2013, same press-release template with different results); #5 vs #7 (medals vs a dead link to a ranking).

## UNVERIFIED
- #2, #12, #14, #15: whether these exact problems belong to the named All-Union olympiads. The number, year and city in each label agree with ru.wikipedia (XI Tallinn 1977, VII Kishinev 1973, V Riga 1971, XIII Tbilisi 1979), and the mathematics checks out: #2 had 0 violations in 20000 random cost matrices, #14 can always empty a vessel for all triples ≤15, #15 is above. kalva's ASU section is gone (soviet.html 404), and WebSearch on problems.ru wording found nothing.
- #12 part B (3 weighings prove all 14 coins) was not checked by computation.
- #13: the problem's attribution to the 6th olympiad (only the year was fixed).
- #3: the source «1998 SMO Senior Round 1» was not found. The search covered the NUS sms.math.nus.edu.sg Medley archives and the Singapore TST 1994–1998 PDF. The answer, from the image (6×6 grid, shaded cell in row 2, column 3), is 3·4·2·5 = 120 rectangles (mo10AB_calc.py).
- #5: the HMS lists name the guest countries only as «μεταξύ των οποίων η Ιταλία και η Αγγλία». The count 10+9=19 agrees with the Moldovan report; UKMT says 20 countries.

## NOTE
- #2: the image is an AI-generated map full of garbled pseudo-text («DIRECT TRAVL OUT», «BIRSHIFISED OTHER CITIE», «Fictional country»). Consider replacing it.
- #1: the cover says «EisatoponAI» (fabricated post, see DRAFT 1).
- #15: the image is hot-linked from encrypted-tbn2.gstatic.com (a Google thumbnail cache, unstable). It currently answers 200. Re-host it.
- #4: the image comes from futilitycloset over http (fix above).
- No mathematica.gr hot-linked images in 0–24. No AI artifact strings (contentReference, oaicite, chatgpt, nnn, As an AI) in 0–24.

## TITLE 7: Τελική κατάταξη για την 31η ΒΜΟ και τη 18η Βαλκανική Μαθηματική Ολυμπιάδα Νέων 2014
(the current title is 109 characters, over the 100 limit; the new one is 83)
## TITLE 16: 🏅 47th International Mathematical Olympiad 2006 - Problem shortlist with solutions
## TITLE 17: 48th International Mathematical Olympiad 2007 - Problem shortlist with solutions
## TITLE 18: 50th International Mathematical Olympiad 2009 - Problem shortlist with solutions
## TITLE 19: 49th International Mathematical Olympiad 2008 - Problem shortlist with solutions
## TITLE 20: 51st International Mathematical Olympiad 2010 - Problem shortlist with solutions
## TITLE 1: IMO 1981 Shortlisted Problems with Solutions
(trailing space removed; moot if DRAFT)

## IMG2TEX
- 3: Σε ένα ορθογώνιο πλέγμα \(6\times 6\) μοναδιαίων τετραγώνων είναι χρωματισμένο το τετράγωνο της 2ης γραμμής (από πάνω) και της 3ης στήλης (από αριστερά). Να βρεθεί ο αριθμός των ορθογωνίων του πλέγματος (με πλευρές πάνω στις γραμμές του πλέγματος) που περιέχουν το χρωματισμένο τετράγωνο. (Απάντηση: \(3\cdot 4\cdot 2\cdot 5=120\).)

## DESC
- 0: Πρόβλημα ημερολογίου από τον NIMO 2015: από τις ημέρες της εβδομάδας δύο ετών βρίσκουμε ποια μέρα του Ιανουαρίου πέφτει η τέταρτη Κυριακή.
- 1: Ανάρτηση με υποτιθέμενα προβλήματα του IMO Shortlist 1981 σε άλγεβρα, συνδυαστική, γεωμετρία και θεωρία αριθμών, με συνδέσμους λύσεων.
- 2: Πρόβλημα της 11ης Πανενωσιακής Ολυμπιάδας (Τάλλιν 1977): η διαδρομή με το ελάχιστο κόστος σε κάθε βήμα δεν κοστίζει περισσότερο από εκείνη με το μέγιστο.
- 3: Πρόβλημα από τον διαγωνισμό SMO 1998: πόσα ορθογώνια ενός τετραγωνισμένου πλέγματος περιέχουν το χρωματισμένο τετράγωνο;
- 4: Πρόβλημα της Ρωσικής Ολυμπιάδας 1999: πατέρας με μοτοσικλέτα και δύο γιοι πεζοί μπορούν να διανύσουν 33 km σε 3 ώρες;
- 5: Δελτίο Τύπου της ΕΜΕ: δύο χρυσά, τρία χάλκινα μετάλλια και μία εύφημη μνεία για την Ελλάδα στην 31η Βαλκανική Μαθηματική Ολυμπιάδα (Πλέβεν 2014).
- 6: Σύνδεσμοι προς τα θέματα και τις λύσεις των προκριματικών διαγωνισμών μικρών και μεγάλων 2014 της Ελληνικής Μαθηματικής Εταιρείας.
- 7: Σύνδεσμος προς την τελική βαθμολογία του «Αρχιμήδη» και του προκριματικού 2014 για τις ομάδες της ΒΜΟ και της ΒΜΟ Νέων.
- 8: Η 55η Διεθνής Μαθηματική Ολυμπιάδα (IMO 2014) στο Κέιπ Τάουν της Νότιας Αφρικής: σύνδεσμος προς την ιστοσελίδα της διοργάνωσης.
- 9: Σύνδεσμος προς την ιστοσελίδα των Μαθηματικών Ολυμπιάδων του Μπαγκλαντές, που συμμετέχει στη Διεθνή Μαθηματική Ολυμπιάδα από το 2005.
- 10: Λίστα προτεινόμενων αγγλόγλωσσων βιβλίων για Μαθηματικές Ολυμπιάδες, ανά θεματική ενότητα, από το imomath.
- 11: Σύνδεσμος προς τη συλλογή ανισοτήτων που προτάθηκαν στο περιοδικό «Crux Mathematicorum».
- 12: Πρόβλημα ζυγίσεων της 7ης Πανενωσιακής Ολυμπιάδας (Κισινιόφ 1973): με τρεις ζυγίσεις ο ειδικός αποδεικνύει ποια από τα 14 νομίσματα είναι κάλπικα.
- 13: Πρόβλημα της 6ης Πανενωσιακής Ολυμπιάδας: τετράγωνα συνολικού εμβαδού 1 χωρούν χωρίς επικάλυψη σε τετράγωνο εμβαδού 2.
- 14: Πρόβλημα της 5ης Πανενωσιακής Ολυμπιάδας (Ρίγα 1971): με διαδοχικές μεταγγίσεις νερού μπορούμε να αδειάσουμε ένα από τρία δοχεία;
- 15: Πρόβλημα της 13ης Πανενωσιακής Ολυμπιάδας (Τιφλίδα 1979): κοινοβούλιο όπου κάθε μέλος έχει το πολύ τρεις εχθρούς χωρίζεται σε δύο σώματα.
- 16: Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 47ης Διεθνούς Μαθηματικής Ολυμπιάδας 2006.
- 17: Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 48ης Διεθνούς Μαθηματικής Ολυμπιάδας 2007.
- 18: Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 50ής Διεθνούς Μαθηματικής Ολυμπιάδας 2009.
- 19: Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 49ης Διεθνούς Μαθηματικής Ολυμπιάδας 2008.
- 20: Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 51ης Διεθνούς Μαθηματικής Ολυμπιάδας 2010.
- 21: Το επίσημο αρχείο pdf με τα προτεινόμενα προβλήματα (Shortlist) και τις λύσεις της 52ης Διεθνούς Μαθηματικής Ολυμπιάδας 2011.
- 22: Πρόβλημα από τα Romanian TST: αν οι μιγαδικοί z, v, w ικανοποιούν ένα κυκλικό σύστημα τριών εξισώσεων, τότε είναι πραγματικοί.
- 23: Πρόβλημα της Ισπανικής Ολυμπιάδας 1988: γραφική παράσταση μιας συνάρτησης με ρίζες και εμβαδόν χωρίου χωρίς χρήση ολοκληρωμάτων.
- 24: Παρουσίαση της επίσημης ιστοσελίδας των Διεθνών Μαθηματικών Ολυμπιάδων (IMO), www.imo-official.org.
