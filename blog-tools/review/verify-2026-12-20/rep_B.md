# Verification report, group B

Downloads: /tmp/claude-0/s/436192197584/scratchpad/ver/dl/ (Drive PDFs), dl_rm/ (Recreații Matematice), dl_thtt/pdf/ (Toán học và Tuổi trẻ 475, 478, 479, 480, 484, 486, 488, 490), dl_aops/, dl_jb/, dl_bmo/, dl_dmo/. Scripts: B/B_*.py. Every OLD below was checked with content.count(OLD)==1 (B/B_fixes.py prints "ALL OK").

## mo8#25 — Recreații Matematice «Training problems» (27 PDF links)
FINDING: ALIVE. All 27 links are real PDFs. The host (http only) sometimes answers with a JavaScript cookie page (`<script src="/aes.js">… document.cookie="__test=…"`) instead of the file. I did not get around it: I re-requested the URLs one at a time at intervals of 5–15 s, with the honest UA and no cookie. In the end all 27 came back as `%PDF`. Results (B/rm_urls.txt, dl_rm/): every one of PBRM1/2 2005…2018 is a "PDF document", 2–4 pages each (e.g. PBRM12018.pdf: "Training Problems for Mathematical Contests A. Junior level"; PBRM12010.pdf: "Training problems for mathematical contests A. Junior highschool level"). https:// does not answer (curl 000), so the http:// links in the post are correct. A first-time visitor's browser runs the JS check automatically, so it is no obstacle for readers. No change.

## mo8#31 — Διαγαλαξιακή αυτοκρατορία
FINDING: The source attribution is correct. AoPS collection «2015 Saint Petersburg Mathematical Olympiad» (https://artofproblemsolving.com/downloads/printable_post_collections/552450, pdftotext), Grade 9, problem 6: "There are 10^2015 planets in an Intergalactic empire. Every two planets are connected by a two-way space line served by one of 2015 travel companies. The Emperor would like to close k of these companies such that it is still possible to reach any planet from any other planet. Find the maximum value of k for which this is always possible. (D. Karpov)". The post matches. The source PDF gives no answer, and neither does the post.
Answer (my own derivation, checked by computation): **k = 1007**.
- k = 1007 is always possible. Split the companies into a group A of 1007 and a group B of 1008. If the lines of A do not connect all planets, then the lines of B do, because the complement of a disconnected graph is connected. So we can close A (1007 companies), or else B (1008).
- k = 1008 is not always possible. Take one planet v_S for each 1008-set S of companies; any two such sets intersect, since 2·1008 > 2015. All remaining planets are copies of one planet v_0, and there are enough planets because C(2015,1008)+1 < 2^2015 < 10^2015. Give the line v_S–v_T a company in S∩T and the line v_S–v_0 a company in S. Closing the companies of S then isolates v_S.
- B/B_planets.py checks the same construction for 3, 5 and 7 companies ("closing (m+1)/2 always disconnects: True"), and random colourings show that closing ⌊m/2⌋ is always possible ("True").
Optional fixes: add the year/grade to the source line. A line with the answer (k = 1007) could also be added, if the owner wants answers in the post.

[source line]
OLD:
```
Μαθηματική Ολυμπιάδα Αγίας Πετρούπολης&nbsp;</span>
```
NEW:
```
Μαθηματική Ολυμπιάδα Αγίας Πετρούπολης 2015 (9η τάξη, Πρόβλημα 6, D. Karpov)</span>
```

## mo8#35 — «Τρία προβλήματα» (Azerbaijan 2015)
FINDING: The attribution is correct. AoPS «2015 Azerbaijan National Olympiad», Junior Level (https://artofproblemsolving.com/downloads/printable_post_collections/166174.pdf): P3 "Find all polynomials P(x) with real coefficents such that P(P(x)) = (x^2+x+1)·P(x)"; P4 "Natural number M has 6 divisors, such that sum of them are equal to 3500. Find the all values of M"; P5 "In the convex quadrilateral ABCD angle ∠BAD = 90, ∠BAC = 2·∠BDC and ∠DBA + ∠DCB = 180. Then find the angle ∠DBA". The three Greek statements match. (These are the Junior-level problems; the post could say «Junior».) The post gives no answers. The answers, by computation (B/B_azer.py, B/B_azer3.py):
1. A non-constant P must have degree 2 (n² = n+2). The sympy solve of the coefficient equations gives `{a:0,b:0,c:0}, {a:1,b:1,c:0}`, and a constant c needs c = c(x²+x+1), so c = 0. Answer: P ≡ 0 or P(x) = x² + x.
2. M = 1996 is the only one (divisors 1, 2, 4, 499, 998, 1996; sum 3500; brute force over M ≤ 3500 gives `[1996]`).
3. ∠DBA = 45°. Set A=(0,0), B=(1,0), D=(0,d), and put C on the arc where ∠DCB = 180°−∠DBA. Then ∠BAC − 2∠BDC changes sign only for d = 1 (AB = AD); there it vanishes identically along the arc (max error 6e-13). For d = 0.3…5, d ≠ 1, there is no convex solution; the only sign changes are at the degenerate endpoint C→B. With d = 1, ∠DBA = 45°.
No fix needed. Answers can be added if wanted.

## mo8#37 — Flemish Mathematics Olympiad (vwo.be)
FINDING: The official site is still www.vwo.be, but the linked page has moved.
- Old URL http(s)://www.vwo.be/vwo/oefenen/vragen-per-jaargang-en-ronde: WebFetch got "HTTP 404 Not Found". The last Wayback 200 capture is from 2013: availability API → `"timestamp": "20130514200502"`, even when asked for timestamp=20261201.
- Current page: https://www.vwo.be/vwo/wedstrijdvragen-per-jaargang-en-ronde/ — search result titled «Wedstrijdvragen per jaargang en ronde» ("De eerste VWO-editie dateert van 1986 … meer dan 3000 wedstrijdvragen"). Wayback availability: `"status": "200" … "timestamp": "20250520140226"`. The site's final reports are also under www.vwo.be/vwo/wp-content/uploads/2025/09/.
- From this sandbox, www.vwo.be (134.58.134.35, KU Leuven) resets the TLS handshake ("Connection reset by peer"), and WebFetch got 502 for the new page. So I could not confirm a live 200 myself; the evidence is the search index plus the 2025 Wayback capture.
Fix (replace the dead path with the current one):

[vwo link]
OLD:
```
<a href="https://www.vwo.be/vwo/oefenen/vragen-per-jaargang-en-ronde"
```
NEW:
```
<a href="https://www.vwo.be/vwo/wedstrijdvragen-per-jaargang-en-ronde/"
```

## mo8#40 — «Thoughts behind the Solution» (Νίκος Αθανασίου)
FINDING: The book exists. bookpoint.gr (Greek book trade database; curl 200, https://bookpoint.gr/book/1234706): "Thoughts behind the Solution An Approach to Olympiad-Level Problem solving Athanasiou, Nikolaos Πρόλογος: Λάμπρου, Μιχάλης Κυκλοφορεί ISBN: 978-960-16-6463-7 Εκδόσεις Πατάκη, Αθήνα, 4/2018 … Γλώσσα πρωτοτύπου: Αγγλική € 8.99 … Ebook, PDF 201 σελ." This confirms the post's "written in English, and only in pdf form". "A former IMO participant from Greece": imo-official HEL individual results list `"year":"2011" … "name":"Nikolaos","surname":"Athanasiou" … "total":6` (scratchpad indiv_HEL.html), and the hall of fame lists "Nikolaos Athanasiou". Google Books API answered 403 (proxy scope), so it was not used.
Link: http://www.patakis.gr/ViewShopProduct.aspx?Id=743587 → 403 Cloudflare challenge, so I cannot tell whether it is alive. Search shows a current Patakis product URL, https://patakis.gr/product/507188/diafora/Thoughts-behind-the-solution-e-book-pdf, also behind Cloudflare, so not verified. Recommendation: KEEP AS IS, or switch the link to the verified bookpoint.gr record if the owner prefers a link that can be checked. No fix proposed.

## mo8#46 — JBMO 2017 official results
FINDING: CONFIRMED CORRECT. Official organiser page https://www.jbmo2017.bg/greece.html (curl 200) lists Greece: "Adamopoulos Dionysios 10 2 0 0 12 BRONZE | Lignos Orestis 9 2 1 0 12 BRONZE | Margaritis Minas 10 4 2 0 16 BRONZE | Mastoris Stergios 1 1 1 0 3 | Ntokas Efthymios 2 10 1 2 15 BRONZE | Skoularikis Anastasios 10 0 1 0 11 BRONZE" (Leader Sygkelakis Alexandros, Deputy Poulos Andreas). The post's table rows match all problem scores, totals and medals. (After the code, the post's flattened rows carry a contestant number, HEL1–HEL6; that is not a score.) «Πέντε χάλκινα μετάλλια» is correct. The ranks (50, 52, 68, 69, 71, 99) are not on the country page, and the all-countries page (results.html) now carries no table, so I did not check them. No fix.

## mo8#49 — BMO 2017 Greek scores
FINDING: Consistent with every source I could reach. One part rests on search-index evidence.
- UK leader's report https://www.imo-register.org.uk/2017-balkan-report.pdf (pdftotext): "The medal boundaries were Gold: Σ ≥ 39, Silver: Σ ≥ 31, Bronze: Σ ≥ 16." and "Congratulations to Bulgaria and to the seven students with perfect scores who hailed from Serbia, Romania, Italy, Greece and Bulgaria (×3)." So 40 = Gold (and Greece had one perfect score), 32 and 31 = Silver, 30 and 27 = Bronze, and 14 < 16 means no medal, which fits «Εύφημη Μνεία».
- Individual scores: scoreboard.bc-pf.org/en/results/math/balkan-mathematical-olympiad/2017 (the only per-contestant source found). It answered 502 to every curl/WebFetch, so I only have the search engine's extract of that page: "Georgiadis Vasileios | 40 | Gold", "Melas Dimitrios | 32 | Silver", "Tsiamis Rafail | 31 | Silver", "Psiroukis Rafail … 30 … Bronze", "Lolas Dimitrios … 27 … Bronze", "Papasotiriou Sotirios … 14 … Diploma". All six match the post (40, 32, 31, 30, 27, 14; Diploma = honourable mention).
No fix. The individual scores are confirmed only through the search extract of a page that is currently down. The medal cutoffs are confirmed from the leader's report.

## mo7#28 — «1988 IMO Question Six» excerpt
FINDING: CONFIRMED. cantorsparadise.com and medium.com both answer 403. A full mirror of the article is at https://shockfilmfest.com/education/1988-imo-question-six/ (curl 200). Every sentence of the post's excerpt appears there word for word, e.g. "I spent several days solving this problem, whereas in the competition they have 4 and a half hours for 3 questions. But I’m not amazing at mathematics — I’m an undergraduate economist." and "Rome wasn’t built in a day, and nor was it built by one person!" The only differences are spaces that the mirror inserts around links. Wikipedia raw «International_Mathematical_Olympiad», line 41: "The competition is held over two consecutive days with three problems each; each day, the contestants have 4.5 hours to solve three problems." So «4 and a half hours for 3 questions» is correct. No fix.

## mo7#35 — Mathematics and Youth 475–486
FINDING: I found the Vietnamese originals: scans of «Toán học và Tuổi trẻ» issues 475, 478, 479, 480, 484 and 486, plus the solution issues 488 and 490. They are public Google-Drive files linked from tailieumontoan.com (e.g. https://tailieumontoan.com/download-tap-chi-toan-hoc-va-tuoi-tre-thang-1-nam-2017-so-475-2431/). Each issue has the Vietnamese «Đề ra kỳ này» and the English «Problems in this issue». molympiad mym-2017 (scratchpad mym/p.html) has the same defects as the post for every noted problem: e.g. "Let $\beta$ be the angle between $(A'B'C')$ and $(ACC'A')$", "Solve the equation \[2x^{4}-8x^{3}+60x^{2}-104x-240.\]", "$\lim(3-\sqrt{5})^{n}x^{n}$", "A point O varies", "Given a triangle $OBC$", "[a_{1}n]+[a_{n}n]-1", and the denominator "|\sin2x|^{k}+|\cos2x|^{k}". The magazine itself gives the correct statements:
(a) T8/475, prism. Original VN (issue 475, PDF p.18): «Gọi α là góc tạo bởi A'B với mặt phẳng (ACC'A') và β là góc giữa mặt phẳng (A'BC') với mặt phẳng (ACC'A'). Chứng minh rằng: α<60⁰ và cot²α−cot²β=1/3». Original EN (p.29): "let β be the angle between (A'BC') and (ACC'A')". The transcription turned (A'BC') into (A'B'C'). Check: with base side 1 and height h, cot²α=(4h²+1)/3 and cot²β=4h²/3 (dihedral angle along A'C'); sympy gives the difference = 1/3. → FIX.
(b) T7/484. The original says the same, «Chứng minh rằng với mọi số nguyên dương n» (every positive integer). The official solution (issue 488, p.29) uses ∏_{k=2}^{n}, i.e. it assumes n≥2. At n=1 all three sides are 0 (B/B_mym.py: n=1 False; n=2,3,10 True). → FIX to n≥2. This narrows the statement minimally; the source wording itself is defective.
(c) There are 9 problems with English notes, not 10. In the live HTML I count 9 `<p><em>Note: …` (T10/478; T8, T9, T10/479; T2/480; T5, T11/484; T4, T8/486).
 - T10/478 (VN p.18): «Khi một trong các con đường phải cấm đi lại để sửa chữa thì ta vẫn có thể đi lại được từ thành phố này tới thành phố khác trên các con đường còn lại. Chứng minh rằng khi đó có thể chọn các con đường này sao cho độ dài tổng cộng nhỏ hơn 300 km.» The route is between any two cities, using the remaining roads. (EN p.26 is just as vague.) → FIX.
 - T8/479 (VN p.18): «E, F theo thứ tự là giao điểm của BP, CP và AC, AB. K là giao điểm của AP và EF. H là hình chiếu vuông góc của K trên BC. Điểm M thuộc đoạn AF. N là giao điểm của MK và PE. Chứng minh rằng ∠KHM=∠KHN.» Numerical check B/B_479.py: max|KHM−KHN| = 3e-11° over 2000 random configurations. → FIX.
 - T9/479 (VN p.18): «…a<b<c<d và f(a)+f(d)=f(b)+f(c).» → FIX.
 - T10/479 (VN p.18): «0≤u_{m+n}−u_m−u_n≤2 với mọi m,n≥1 … hai số thực dương a₁,a₂ sao cho [a₁n]+[a₂n]−1≤u_n≤[a₁n]+[a₂n]+1 với mọi n≤2017.» → FIX.
 - T2/480 (VN p.18): «Trên các cạnh BC, AB và AC lần lượt lấy các điểm M, D, E tùy ý. Tìm giá trị nhỏ nhất của MD+ME.» The post already matches this exactly. The note is unfounded: the problem is well defined, and the minimum is a, because MD+ME ≥ d(M,AB)+d(M,AC) = a. → remove the note only.
 - T5/484 (VN p.26): «Giải phương trình 2x⁴−8x³+60x²−104x−240=0.» (sympy: 2(x²−2x−4)(x²−2x+30), real roots 1±√5.) → FIX.
 - T11/484: the problem itself (VN p.27) prints «Tính lim(3−√5)ⁿxⁿ», but the official solution (issue 488, p.32) restates it as «Tính lim_{n→+∞}(3−√5)ⁿ x_n» and gets (10−4√5)/5. My recursion (B/B_mym.py) gives (3−√5)ⁿx_n → 0.21114561800016824 = 2−4√5/5, the same value. → FIX to x_n.
 - T4/486 (VN p.24): «Trên nửa đường tròn tâm O đường kính AB … Điểm P di động trên tia đối của tia EB». O is the centre and P is the moving point; the "O" in molympiad is a transcription slip. → FIX.
 - T8/486: the problem itself (VN p.24; EN p.25) says «Cho tam giác OBC … aHA+bHB≤√3ab». The official solution (issue 490, p.28) restates it as «Cho tam giác OAB có góc AOB=120⁰, OA=b, OB=a … a.HA+b.HB≤√3ab», which is the post's version with a and b swapped. The post's inequality b·HA+a·HB ≤ √3ab (OA=a, OB=b) is the true one: the random test B/B_486.py gives max ratio 0.99999999999963, while the literal printed version aHA+bHB with OA=a reaches 519. → only the triangle name needs fixing, plus removing the note.
 - Additional transcription error, with no note in the post: T7/486. The original (VN p.24, EN p.25, and the solution in issue 490 p.28) has the denominator |sin2x|^k + **4**|cos2x|^k; the post (and molympiad) dropped the 4. → FIX.
Fixes:

[475 prism]
OLD:
```
and \(\beta\) the angle between planes \((A'B'C')\) and \((ACC'A')\)
```
NEW:
```
and \(\beta\) the angle between planes \((A'BC')\) and \((ACC'A')\)
```

[T10/478 roads]
OLD:
```
If any one road is closed, the remaining network stays connected. Prove a route of length under 300 km can be chosen.
<p><em>Note: The endpoints of the required route are not explicitly stated in the original.</em></p>
```
NEW:
```
When any one road is closed for repairs, one can still travel from any city to any other on the remaining roads. Prove that then such a route between any two cities can be chosen with total length less than 300 km.
```

[T8/479]
OLD:
```
Given triangle \(ABC\) and interior \(P\), let \(E\) and \(F\) be points described in the original construction, with \(K\) a projection on \(BC\). Choose \(M\in AF\), and let \(N=MK\cap PE\). Prove
\[
\angle KHM=\angle KHN.
\]
<p><em>Note: Several points and incidences are missing in the original transcription.</em></p>
```
NEW:
```
Given triangle \(ABC\) and a point \(P\) inside it, let \(E=BP\cap AC\) and \(F=CP\cap AB\). Let \(K=AP\cap EF\), and let \(H\) be the foot of the perpendicular from \(K\) to \(BC\). Choose \(M\) on segment \(AF\), and let \(N=MK\cap PE\). Prove
\[
\angle KHM=\angle KHN.
\]
```

[T9/479]
OLD:
```
f(x)+f(d)=f(b)+f(c).
\]
<p><em>Note: \(x\) is undefined in the original conclusion.</em></p>
```
NEW:
```
f(a)+f(d)=f(b)+f(c).
\]
```

[T10/479]
OLD:
```
0\leq u_{m+n}-u_m-u_n\leq2.
\]
Prove there exist positive \(a_1,a_2\) such that
\[
\lfloor a_1n\rfloor+\lfloor a_nn\rfloor-1
\leq u_n\leq
\lfloor a_1n\rfloor+\lfloor a_2n\rfloor+1
\]
for \(n\leq2017\).
<p><em>Note: The term \(a_n\) in the lower bound is undefined.</em></p>
```
NEW:
```
0\leq u_{m+n}-u_m-u_n\leq2\quad\text{for all } m,n\geq1.
\]
Prove there exist positive reals \(a_1,a_2\) such that
\[
\lfloor a_1n\rfloor+\lfloor a_2n\rfloor-1
\leq u_n\leq
\lfloor a_1n\rfloor+\lfloor a_2n\rfloor+1
\]
for all \(n\leq2017\).
```

[T2/480 note]
OLD:
```
Find the minimum of \(MD+ME\).
<p><em>Note: The roles of \(D,E\) in the minimization are ambiguous in the original.</em></p>
```
NEW:
```
Find the minimum of \(MD+ME\).
```

[T5/484]
OLD:
```
Solve the expression
\[
2x^4-8x^3+60x^2-104x-240.
\]
<p><em>Note: The equality sign is absent in the source.</em></p>
```
NEW:
```
Solve the equation
\[
2x^4-8x^3+60x^2-104x-240=0.
\]
```

[T7/484]
OLD:
```
For positive integer \(n\), prove
\[
\ln\frac{n+1}{2}
```
NEW:
```
For every integer \(n\geq2\), prove
\[
\ln\frac{n+1}{2}
```

[T11/484]
OLD:
```
(3-\sqrt5)^nx^n.
\]
<p><em>Note: The \(x^n\) factor lacks an index in the original.</em></p>
```
NEW:
```
(3-\sqrt5)^nx_n.
\]
```

[T4/486]
OLD:
```
On a semicircle with diameter \(AB\), choose \(E,F\), with \(E\) on arc \(BF\). A point varies on the opposite ray of \(EB\). The circumcircle of \(ABP\) meets line \(BF\) again at \(Q\). Let \(R\) be midpoint of \(PQ\). Prove the circle with diameter \(AR\) always passes through a fixed point.
<p><em>Note: The original introduces the moving point as \(O\), but later names it \(P\).</em></p>
```
NEW:
```
On a semicircle with centre \(O\) and diameter \(AB\), choose \(E,F\), with \(E\) on arc \(BF\). A point \(P\) varies on the opposite ray of \(EB\). The circumcircle of \(ABP\) meets line \(BF\) again at \(Q\). Let \(R\) be midpoint of \(PQ\). Prove the circle with diameter \(AR\) always passes through a fixed point.
```

[T7/486]
OLD:
```
{|\sin2x|^k+|\cos2x|^k}
```
NEW:
```
{|\sin2x|^k+4|\cos2x|^k}
```

[T8/486]
OLD:
```
Given the triangle described in the source, with
\[
\angle AOB=120^\circ,\quad OA=a,\quad OB=b,
\]
and \(H\) the projection of \(O\) onto \(AB\), prove
\[
b\,HA+a\,HB\leq\sqrt3\,ab.
\]
<p><em>Note: The original calls this triangle \(OBC\), although it uses \(A\).</em></p>
```
NEW:
```
Given triangle \(OAB\) with
\[
\angle AOB=120^\circ,\quad OA=a,\quad OB=b,
\]
and \(H\) the projection of \(O\) onto \(AB\), prove
\[
b\,HA+a\,HB\leq\sqrt3\,ab.
\]
```

## mo7#37 — Θέμα 2 tile figure (mathematica.gr, Cloudflare)
FINDING: The figure is still hot-linked from https://www.mathematica.gr/forum/download/file.php?id=66910, which redirects to `__cfm_challenge` (302). Wayback has no capture of the file (availability API: `"archived_snapshots": {}`). The topic page t=57655 has a 2017 capture, but web.archive.org itself is blocked from here ("Blocked by egress policy"), so I could not read it. The problem itself is a known one: «Квант» problem M1283 (D. V. Fomin, Kvant 1991 No. 5, pp. 24–25; solution No. 10, p. 28), https://www.kvant.digital/problems/m1283/ (WebFetch): «Квадрат 99×99 разбит на фигурки трёх типов (рис. 1). 1. Докажите, что фигурок первого типа не меньше чем 199.» This is the same problem with 2017→99 (4035 = 2·2017+1, 199 = 2·99+1). According to the solution, type 1 is the 3-cell «уголок» (L-tromino) and types 2 and 3 are 4-cell figures. The same three-type figure (рис. 1) is on the kvant.digital page, but I could not download the image (curl connection to kvant.digital failed; WebFetch gives text only). Recommendation: re-upload the figure to Blogger. The owner can take it from the Kvant M1283 page, or, if the reader can see the mathematica.gr image in a browser, from there. No text fix proposed.

## mo7#49 — imo2023.jp
FINDING: ALIVE. http://www.imo2023.jp/, https://www.imo2023.jp/ and https://imo2023.jp/ all → 200, redirecting to https://imo2023.jp/en/, `<title>IMO2023 | Home`; the post links https://imo2023.jp/en/. (The earlier TLS reset was transient.) https://www.imo-official.org/editions/2023/ → 200, "Chiba", "Japan", "July 2 - 13", for reference. No change.

## mo6#0 — Ολλανδική Μαθηματική Ολυμπιάδα Εφήβων 2008 (hexagon)
FINDING: Source and statement confirmed. https://www.wiskundeolympiade.nl/files/jaarverslag/dmo2008.pdf (200), section "Junior Mathematical Olympiad, October 3, 2008, Vrije Universiteit Amsterdam", Problems part 2, problem 10: "A hexagon has six angles all equal to 120 degrees. The lengths of four consecutive sides are 2000, 2006, 2008 and 2009. Determine the perimeter of the hexagon." The post (with the earlier 120° fix) matches; «Εφήβων» = Junior is correct. Perimeter: in an equiangular hexagon a1+a2=a4+a5 and a2+a3=a5+a6, so a5 = 2000+2006−2009 = 1997 and a6 = 2006+2008−1997 = 2017. Check: a3+a4 = 4017 = a6+a1. Perimeter = **12037**. The answer sheet is not in that PDF, so this is computed only. The wrong logo (physics olympiad) was already reported. No text fix.

## mo6#18 — Francophone.pdf
FINDING: Downloaded to dl/Francophone.pdf (8 pages, AoPS printables). It contains the 2023, 2022, 2021 and 2020 «Francophone Mathematical Olympiad», each with Juniors 1–4 and Seniors 1–4, in English, problems only. The word "solution" appears only once, inside a problem statement. The title «ALL PROBLEMS 2020 - 2023» is correct, as is the description. Optional precision fix:

[desc]
OLD:
```
(Olympiade Francophone de Mathématiques) από το 2020 έως το 2023." style="display:none"
```
NEW:
```
(Olympiade Francophone de Mathématiques) από το 2020 έως το 2023 (Juniors και Seniors, μόνο εκφωνήσεις, στα αγγλικά)." style="display:none"
```

## mo6#19 — APMO (1989 - 2023).pdf
FINDING: The description overclaims. Downloaded to dl/APMO.pdf (35 pages, AoPS printables). The page headers run "1990 APMO … 2023 APMO", 34 years with problems 1–5 each, problems only. **1989 is missing**: "1989" occurs 0 times in the text. The APMO did start in 1989 (Wikipedia raw «Asian_Pacific_Mathematics_Olympiad»: "The Asian Pacific Mathematics Olympiad (APMO) starting from 1989"). So «1989 - 2023» in the title, the image alt and the description is wrong; it should be 1990–2023. The post title is not in 'content'. Recommend changing it by hand to «Asian Pacific Mathematical Olympiad: ALL PROBLEMS 1990 - 2023 (one pdf)» (the Drive file name also says 1989). Fixes:

[img alt]
OLD:
```
(APMO) από το 1989 έως το 2023."/>
```
NEW:
```
(APMO) από το 1990 έως το 2023."/>
```

[desc]
OLD:
```
(APMO) από το 1989 έως το 2023." style="display:none"
```
NEW:
```
(APMO) από το 1990 έως το 2023 (μόνο εκφωνήσεις· λείπει το 1989)." style="display:none"
```

