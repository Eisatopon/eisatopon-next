# mo11 report — group CD (indices 25–49)

What I checked and how. All maths statements and answers were checked with python/sympy/mpmath in /tmp/claude-0/s/436192197584/scratchpad/mo11CD_math.py:
- #25: floor sums; 12345 = 63·195 + 60, and 60 is not a value of the sum on [0,1).
- #28: P(t) = 6t²-13t+12, so P(x²-1) = 6x⁴-25x²+31.
- #29: g(10) > f(10).
- #31: numerical minimum is 2, at a=b=c=1.
- #34: x210 = -8/5.
- #35: solutions are 0, 1 and tⁿ.
- #41: A gives (8,-4,16); B gives (0,0,0,0).
- #44: solutions (0,0,0) and (1/2,1/2,1/2).
- #46: brute force finds no counterexample.
- #47: answer Β (6).

Contest sources:
- CMS official PDFs (cms.math.ca/wp-content/uploads/2019/07/examYYYY.pdf): #25 is CMO 1981 P1 (correct). #44 is NOT CMO 2011 P2; it is CMO 1996 P2.
- Baltic Way 1993 P9 (www2.math.su.se/bw2005/baltic93.pdf).
- Belarus 2004: the imogeometry.blogspot list has «2004 Belarusian MO C 9.7 Let be given two similar triangles such that the altitudes of the first triangle are equal to the sides of the other. Find the largest possible value of the similarity ratio», so «Pr.7» is correct.
- Swedish 2000 P2 and Swedish 2002 (WebSearch hits on AoPS/kalva-mirror listings).
- 13th Cyprus MO 2012 paper (arnos.gr copy).

News posts were checked against:
- imo-official.org JSON: /editions/2012/, /results/team/year/2012/, /results/individual/year/2012/, /results/individual/country/HEL/, /results/team/country/HEL/.
- The HMS official list of Greek JBMO medals (hms.gr Greece_medal_BMO_junior.pdf).
- A Serbian school report on JBMO 2012 (mg.edu.rs).

Links were tested with curl -L -A "eisatopon-image-research/1.0". The kalva copy at prase.cz has no national-olympiad pages (404). The technion and web.archive mirrors were unreachable from this sandbox. Every OLD below was verified with content.count(OLD)==1 (43 fixes + the USAMTS mapping). The fix list as JSON is /tmp/claude-0/s/436192197584/scratchpad/mo11CD_fixes.json.

No AI artifacts and no broken LaTeX found. All images in 25–49 are decorative or logos, except the #33 photos of the partial-results screens and the #42 figure. The #42 statement is in the text, so nothing goes in IMG2TEX. No mathematica.gr hot-links.

## 27 — Typo «στnν»
OLD:
```
στnν πόλη
```
NEW:
```
στην πόλη
```
Evidence: IMO official, https://www.imo-official.org/editions/2012/ : «Mar del Plata, Argentina · July 4 - 16|100|Countries |547|Contestants». Typo: Latin n in «στnν».

## 27 — Number of countries and contestants
OLD:
```
συμμετείχαν 102 χώρες με τις Εθνικές τους αποστολές και 548 μαθητές (496 αγόρια - 52 κορίτσια).
```
NEW:
```
συμμετείχαν 100 χώρες με τις Εθνικές τους αποστολές και 547 μαθητές.
```
Evidence: Same source; counted from https://www.imo-official.org/results/individual/year/2012/ JSON: 547 contestants, 100 distinct countryCode. Gender split (496/52) not given there: see UNVERIFIED.

## 27 — False claim inside the quote
OLD:
```
 Η χώρα μας κατέλαβε την υψηλότερη θέση από το 1975, δηλαδή από την πρώτη χρονιά που συμμετέχει.
```
NEW:
```

```
Evidence: https://www.imo-official.org/results/team/country/HEL/ JSON gives Greek team rank by year: 1975→15, 1976→17, 1983→17, 1984→19 … 2012→26. So 26th in 2012 is NOT the best place since 1975 (it is beaten by many years, e.g. 15th in 1975). The sentence is inside a quote by Στ. Αμπράζης, so delete it (or add a note). Other claims in the quote checked: Lolas 2012 gold (28), Tsinas 2012 bronze (16), Lolas 2011 bronze (16) per https://www.imo-official.org/results/individual/country/HEL/.

## 28 — Greek letters in «MO»
OLD:
```
40th Swedish ΜΟ 2000
```
NEW:
```
40th Swedish MO 2000
```
Evidence: Codepoint check (python): «ΜΟ» here is GREEK Mu+Omicron inside an English source line.

## 29 — Greek letters in «MO»
OLD:
```
12th Austrian-Polish ΜΟ 1989
```
NEW:
```
12th Austrian-Polish MO 1989
```
Evidence: Same: Greek «ΜΟ» in English text. (Problem checked: g(10)>f(10) by computation, mo11CD_math.py: log2 g(4)=6561 vs log2(f(4)·log2 3)≈812.2, then induction; post gives no answer, nothing to fix.)

## 30 — False «first time» claim
OLD:
```
Για πρώτη φορά στην ιστορία του θεσμού των Βαλκανικών και Διεθνών Ολυμπιάδων και οι έξι μαθητές
```
NEW:
```
Και οι έξι μαθητές
```
Evidence: HMS official list «Η Ελλάδα στις Βαλκανικές Μαθηματικές Ολυμπιάδες Νέων 1997–2025» https://hms.gr/wp-content/uploads/2025/07/Greece_medal_BMO_junior.pdf (font-garbled text, read with pdftotext): row 2001 Λευκωσία-Αγρός: ΧΡΥΣΑ 1 (Σ. Αρετάκης), ΑΡΓΥΡΑ 4 (Α. Γαλάνης, Π. Κερασιώτης, Α. Σγουρίτσα, Κ. Χαλούλος), ΧΑΛΚΙΝΑ 1 (Ι. Ασλανίδου), and the same PDF says that from 2001 «κάθε χώρα συμμετείχε με 6 μαθητές αντί για 5». So 6/6 Greek medals already happened in 2001; the «first time» claim is false. The 2012 row of the same PDF confirms the rest of the post: 2012 Βέροια, 0 gold, 2 silver (Α. Παναγιωτόπουλος, Ν. Χαχάμης), 4 bronze (Π. Ντούνης, Ζ. Τσαγγαλίδου, Σ. Φίλιππας, Α. Μ. Φυσέκη), leaders Α. Βλάχου, Χ. Σαραφοπούλου.

## 34 — Wording of the condition
OLD:
```
Το άθροισμα όλων των 20 διαδοχικών αριθμών είναι 72.
```
NEW:
```
Το άθροισμα οποιωνδήποτε 20 διαδοχικών αριθμών είναι 72.
```
Evidence: Wording: the problem says the sum of ANY 20 consecutive numbers is 72. Computed with sympy linsolve on all 268 window equations plus the 3 given values: unique solution, x210 = -8/5. Source confirmed by a WebSearch hit on the kalva mirror titled «42nd Swedish 2002» (problem with 268 numbers, sum 72).

## 35 — Latin letters / Greek P in math / dash
OLD:
```
Na βρεθούν όλα τα πολυώνυμα $Ρ(t)$
```
NEW:
```
Να βρεθούν όλα τα πολυώνυμα $P(t)$
```
Evidence: The post uses Latin «Na» and a GREEK capital Rho in «$Ρ(t)$» (codepoint check); en dash «–» and «·» inside math. Content checked with sympy: for degree ≤3 the only solutions are 0, 1, t, t², t³, and t^n satisfies the identity for n=0..5.

## 35 — Latin letters / Greek P in math / dash
OLD:
```
$P(x^2 - y^2) = P(x + y)·P(x – y)$
```
NEW:
```
$P(x^2 - y^2) = P(x + y)\cdot P(x - y)$
```
Evidence: The post uses Latin «Na» and a GREEK capital Rho in «$Ρ(t)$» (codepoint check); en dash «–» and «·» inside math. Content checked with sympy: for degree ≤3 the only solutions are 0, 1, t, t², t³, and t^n satisfies the identity for n=0..5.

## 36 — Dead imomath link
OLD:
```
 Alternatively, you may view the IMO Compendiums's version of the shortlist <a href="http://www.imomath.com/index.php?options=imo|shortlist2007">here</a>.
```
NEW:
```

```
Evidence: curl: http://www.imomath.com/index.php?options=imo|shortlist2007 → 404; imomath.com now answers with «Verifying your browser» (bot check), so no new location could be checked. The other links (web.mit.edu …/isl2007.djvu, …/training.html) return 200.

## 41 — Dead Dropbox link
OLD:
```
<a href="https://dl.dropbox.com/u/77659381/2%20%CF%83%CF%85%CF%83%CF%84%CE%AE%CE%BC%CE%B1%CF%84%CE%B1.pdf">Φραγκάκης Νίκος</a>
```
NEW:
```
Φραγκάκης Νίκος
```
Evidence: curl: dl.dropbox.com/u/77659381/… → 404 (public Dropbox folder removed). Statement checked: A) integer search (python) gives only (x,y,z)=(8,-4,16); B) mpmath findroot from 200 random starts finds only (0,0,0,0). B is Baltic Way 1993 Problem 9: https://www2.math.su.se/bw2005/baltic93.pdf «9. Solve the system of equations x^5 = y + y^5, y^5 = z + z^5 …».

## 43 — Date
OLD:
```
<b>4 - 6 Ιουλίου 2012</b>
```
NEW:
```
<b>4 - 16 Ιουλίου 2012</b>
```
Evidence: https://www.imo-official.org/editions/2012/ : «Mar del Plata, Argentina · July 4 - 16» (the post says 4 - 6).

## 43 — Dead link
OLD:
```
Κάντε κλικ <a href="http://www.oma.org.ar/imo2012/">εδώ</a>.
```
NEW:
```
Κάντε κλικ <a href="https://www.imo-official.org/editions/2012/">εδώ</a>.
```
Evidence:  http://www.oma.org.ar/imo2012/ → 404; https://www.imo-official.org/editions/2012/ → 200 (official 2012 page).

## 44 — Latin N / &nbsp; inside math
OLD:
```
Nα λυθεί το σύστημα:
```
NEW:
```
Να λυθεί το σύστημα:
```
Evidence: Latin N in «Nα».

## 44 — Latin N / &nbsp; inside math
OLD:
```
$\frac{4x^2}{1+&nbsp;4x^2} = y$
```
NEW:
```
$\frac{4x^2}{1+4x^2} = y$
```
Evidence: The «&nbsp;» entity is inside $…$ (it becomes a U+00A0 character in the TeX). Solved with sympy: real solutions (0,0,0) and (1/2,1/2,1/2).

## 44 — Latin N / &nbsp; inside math
OLD:
```
$\frac{4y^2}{1+&nbsp;4y^2} = z$
```
NEW:
```
$\frac{4y^2}{1+4y^2} = z$
```
Evidence: The «&nbsp;» entity is inside $…$ (it becomes a U+00A0 character in the TeX). Solved with sympy: real solutions (0,0,0) and (1/2,1/2,1/2).

## 44 — Latin N / &nbsp; inside math
OLD:
```
$\frac{4z^2}{1+&nbsp;4z^2} = x$
```
NEW:
```
$\frac{4z^2}{1+4z^2} = x$
```
Evidence: The «&nbsp;» entity is inside $…$ (it becomes a U+00A0 character in the TeX). Solved with sympy: real solutions (0,0,0) and (1/2,1/2,1/2).

## 46 — Latin N
OLD:
```
Nα αποδειχθεί ότι
```
NEW:
```
Να αποδειχθεί ότι
```
Evidence: Latin N in «Nα». Statement checked by brute force (python, a,b,c,d ≤ 59, also with 0): no counterexample.

## 47 — Missing option Ε and source detail
OLD:
```
Δ. 36 &nbsp;</div>
```
NEW:
```
Δ. 36 &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;Ε. Καμία από αυτές</div>
```
Evidence: Official text in the Cyprus MS paper «13η Κυπριακή Μαθηματική Ολυμπιάδα Απρίλιος 2012, Β΄ - Γ΄ Λυκείου» (copy on arnos.gr, URL in #49), problem 25: «Α. 1  Β. 6  Γ. 35  Δ. 36  Ε. Καμία από αυτές». The post leaves out option Ε. Answer checked (sympy): minimal polynomials 4x²-3 and 9x²-2, product 36x⁴-35x²+6 → smallest positive coefficient 6 (Β).

## 47 — Missing option Ε and source detail
OLD:
```
13η Κυπριακή Μαθηματική Ολυμπιάδα 2012</span>
```
NEW:
```
13η Κυπριακή Μαθηματική Ολυμπιάδα 2012 (Β΄ - Γ΄ Λυκείου, θέμα 25)</span>
```
Evidence: Official text in the Cyprus MS paper «13η Κυπριακή Μαθηματική Ολυμπιάδα Απρίλιος 2012, Β΄ - Γ΄ Λυκείου» (copy on arnos.gr, URL in #49), problem 25: «Α. 1  Β. 6  Γ. 35  Δ. 36  Ε. Καμία από αυτές». The post leaves out option Ε. Answer checked (sympy): minimal polynomials 4x²-3 and 9x²-2, product 36x⁴-35x²+6 → smallest positive coefficient 6 (Β).

## 45 — Wrong year in links
OLD:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=1998&amp;sid=fd83b89293e6e303bb926483386fd63e">1999 
```
NEW:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=1999&amp;sid=fd83b89293e6e303bb926483386fd63e">1999 
```
Evidence: Anchor text vs href: the links labelled 1999, 2000, 2001, 2002, 2003, 2004 all have year=1998 (python check of the content). The fix only corrects the year parameter. These old AoPS resources.php URLs return 403 to curl (AoPS bot block), so whether they still work could not be checked: see UNVERIFIED.

## 45 — Wrong year in links
OLD:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=1998&amp;sid=fd83b89293e6e303bb926483386fd63e">2000 
```
NEW:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=2000&amp;sid=fd83b89293e6e303bb926483386fd63e">2000 
```
Evidence: Anchor text vs href: the links labelled 1999, 2000, 2001, 2002, 2003, 2004 all have year=1998 (python check of the content). The fix only corrects the year parameter. These old AoPS resources.php URLs return 403 to curl (AoPS bot block), so whether they still work could not be checked: see UNVERIFIED.

## 45 — Wrong year in links
OLD:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=1998&amp;sid=fd83b89293e6e303bb926483386fd63e">2001 
```
NEW:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=2001&amp;sid=fd83b89293e6e303bb926483386fd63e">2001 
```
Evidence: Anchor text vs href: the links labelled 1999, 2000, 2001, 2002, 2003, 2004 all have year=1998 (python check of the content). The fix only corrects the year parameter. These old AoPS resources.php URLs return 403 to curl (AoPS bot block), so whether they still work could not be checked: see UNVERIFIED.

## 45 — Wrong year in links
OLD:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=1998&amp;sid=fd83b89293e6e303bb926483386fd63e">2002 
```
NEW:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=2002&amp;sid=fd83b89293e6e303bb926483386fd63e">2002 
```
Evidence: Anchor text vs href: the links labelled 1999, 2000, 2001, 2002, 2003, 2004 all have year=1998 (python check of the content). The fix only corrects the year parameter. These old AoPS resources.php URLs return 403 to curl (AoPS bot block), so whether they still work could not be checked: see UNVERIFIED.

## 45 — Wrong year in links
OLD:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=1998&amp;sid=fd83b89293e6e303bb926483386fd63e">2003 
```
NEW:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=2003&amp;sid=fd83b89293e6e303bb926483386fd63e">2003 
```
Evidence: Anchor text vs href: the links labelled 1999, 2000, 2001, 2002, 2003, 2004 all have year=1998 (python check of the content). The fix only corrects the year parameter. These old AoPS resources.php URLs return 403 to curl (AoPS bot block), so whether they still work could not be checked: see UNVERIFIED.

## 45 — Wrong year in links
OLD:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=1998&amp;sid=fd83b89293e6e303bb926483386fd63e">2004 
```
NEW:
```
<a href="http://www.artofproblemsolving.com/Forum/resources.php?c=1&amp;cid=21&amp;year=2004&amp;sid=fd83b89293e6e303bb926483386fd63e">2004 
```
Evidence: Anchor text vs href: the links labelled 1999, 2000, 2001, 2002, 2003, 2004 all have year=1998 (python check of the content). The fix only corrects the year parameter. These old AoPS resources.php URLs return 403 to curl (AoPS bot block), so whether they still work could not be checked: see UNVERIFIED.

## 32 — Ranks (current official data)
OLD:
```
>94.15%</span>
```
NEW:
```
>94.2%</span>
```
Evidence: https://www.imo-official.org/results/individual/country/HEL/ (current): 2012 Lolas rank 33, 94.2%; Dimakis 85, 84.6%; Mousatov 182, 66.9%; Tsinas 204, 62.9%; Skiadopoulos 229, 58.3%; Tsampasidis 398, 27.4%. Scores and awards in the post match exactly. The post copied the 2012 table when there were 548 contestants; today the official site lists 547, so ranks from Mousatov down shift by 1. Optional fix (the post is a 2012 snapshot); team values 107 / rank 26 match /results/team/year/2012/ («"HEL"…"total":107,"rank":26,"relRank":0.75»).

## 32 — Ranks (current official data)
OLD:
```
>84.64%</span>
```
NEW:
```
>84.6%</span>
```
Evidence: https://www.imo-official.org/results/individual/country/HEL/ (current): 2012 Lolas rank 33, 94.2%; Dimakis 85, 84.6%; Mousatov 182, 66.9%; Tsinas 204, 62.9%; Skiadopoulos 229, 58.3%; Tsampasidis 398, 27.4%. Scores and awards in the post match exactly. The post copied the 2012 table when there were 548 contestants; today the official site lists 547, so ranks from Mousatov down shift by 1. Optional fix (the post is a 2012 snapshot); team values 107 / rank 26 match /results/team/year/2012/ («"HEL"…"total":107,"rank":26,"relRank":0.75»).

## 32 — Ranks (current official data)
OLD:
```
>183</span>
```
NEW:
```
>182</span>
```
Evidence: https://www.imo-official.org/results/individual/country/HEL/ (current): 2012 Lolas rank 33, 94.2%; Dimakis 85, 84.6%; Mousatov 182, 66.9%; Tsinas 204, 62.9%; Skiadopoulos 229, 58.3%; Tsampasidis 398, 27.4%. Scores and awards in the post match exactly. The post copied the 2012 table when there were 548 contestants; today the official site lists 547, so ranks from Mousatov down shift by 1. Optional fix (the post is a 2012 snapshot); team values 107 / rank 26 match /results/team/year/2012/ («"HEL"…"total":107,"rank":26,"relRank":0.75»).

## 32 — Ranks (current official data)
OLD:
```
>66.73%</span>
```
NEW:
```
>66.9%</span>
```
Evidence: https://www.imo-official.org/results/individual/country/HEL/ (current): 2012 Lolas rank 33, 94.2%; Dimakis 85, 84.6%; Mousatov 182, 66.9%; Tsinas 204, 62.9%; Skiadopoulos 229, 58.3%; Tsampasidis 398, 27.4%. Scores and awards in the post match exactly. The post copied the 2012 table when there were 548 contestants; today the official site lists 547, so ranks from Mousatov down shift by 1. Optional fix (the post is a 2012 snapshot); team values 107 / rank 26 match /results/team/year/2012/ («"HEL"…"total":107,"rank":26,"relRank":0.75»).

## 32 — Ranks (current official data)
OLD:
```
>205</span>
```
NEW:
```
>204</span>
```
Evidence: https://www.imo-official.org/results/individual/country/HEL/ (current): 2012 Lolas rank 33, 94.2%; Dimakis 85, 84.6%; Mousatov 182, 66.9%; Tsinas 204, 62.9%; Skiadopoulos 229, 58.3%; Tsampasidis 398, 27.4%. Scores and awards in the post match exactly. The post copied the 2012 table when there were 548 contestants; today the official site lists 547, so ranks from Mousatov down shift by 1. Optional fix (the post is a 2012 snapshot); team values 107 / rank 26 match /results/team/year/2012/ («"HEL"…"total":107,"rank":26,"relRank":0.75»).

## 32 — Ranks (current official data)
OLD:
```
>62.71%</span>
```
NEW:
```
>62.9%</span>
```
Evidence: https://www.imo-official.org/results/individual/country/HEL/ (current): 2012 Lolas rank 33, 94.2%; Dimakis 85, 84.6%; Mousatov 182, 66.9%; Tsinas 204, 62.9%; Skiadopoulos 229, 58.3%; Tsampasidis 398, 27.4%. Scores and awards in the post match exactly. The post copied the 2012 table when there were 548 contestants; today the official site lists 547, so ranks from Mousatov down shift by 1. Optional fix (the post is a 2012 snapshot); team values 107 / rank 26 match /results/team/year/2012/ («"HEL"…"total":107,"rank":26,"relRank":0.75»).

## 32 — Ranks (current official data)
OLD:
```
>230</span>
```
NEW:
```
>229</span>
```
Evidence: https://www.imo-official.org/results/individual/country/HEL/ (current): 2012 Lolas rank 33, 94.2%; Dimakis 85, 84.6%; Mousatov 182, 66.9%; Tsinas 204, 62.9%; Skiadopoulos 229, 58.3%; Tsampasidis 398, 27.4%. Scores and awards in the post match exactly. The post copied the 2012 table when there were 548 contestants; today the official site lists 547, so ranks from Mousatov down shift by 1. Optional fix (the post is a 2012 snapshot); team values 107 / rank 26 match /results/team/year/2012/ («"HEL"…"total":107,"rank":26,"relRank":0.75»).

## 32 — Ranks (current official data)
OLD:
```
>58.14%</span>
```
NEW:
```
>58.3%</span>
```
Evidence: https://www.imo-official.org/results/individual/country/HEL/ (current): 2012 Lolas rank 33, 94.2%; Dimakis 85, 84.6%; Mousatov 182, 66.9%; Tsinas 204, 62.9%; Skiadopoulos 229, 58.3%; Tsampasidis 398, 27.4%. Scores and awards in the post match exactly. The post copied the 2012 table when there were 548 contestants; today the official site lists 547, so ranks from Mousatov down shift by 1. Optional fix (the post is a 2012 snapshot); team values 107 / rank 26 match /results/team/year/2012/ («"HEL"…"total":107,"rank":26,"relRank":0.75»).

## 32 — Ranks (current official data)
OLD:
```
>399</span>
```
NEW:
```
>398</span>
```
Evidence: https://www.imo-official.org/results/individual/country/HEL/ (current): 2012 Lolas rank 33, 94.2%; Dimakis 85, 84.6%; Mousatov 182, 66.9%; Tsinas 204, 62.9%; Skiadopoulos 229, 58.3%; Tsampasidis 398, 27.4%. Scores and awards in the post match exactly. The post copied the 2012 table when there were 548 contestants; today the official site lists 547, so ranks from Mousatov down shift by 1. Optional fix (the post is a 2012 snapshot); team values 107 / rank 26 match /results/team/year/2012/ («"HEL"…"total":107,"rank":26,"relRank":0.75»).

## 32 — Ranks (current official data)
OLD:
```
>27.24%</span>
```
NEW:
```
>27.4%</span>
```
Evidence: https://www.imo-official.org/results/individual/country/HEL/ (current): 2012 Lolas rank 33, 94.2%; Dimakis 85, 84.6%; Mousatov 182, 66.9%; Tsinas 204, 62.9%; Skiadopoulos 229, 58.3%; Tsampasidis 398, 27.4%. Scores and awards in the post match exactly. The post copied the 2012 table when there were 548 contestants; today the official site lists 547, so ranks from Mousatov down shift by 1. Optional fix (the post is a 2012 snapshot); team values 107 / rank 26 match /results/team/year/2012/ («"HEL"…"total":107,"rank":26,"relRank":0.75»).

## 32 — Ranks (current official data)
OLD:
```
>74.75%</span>
```
NEW:
```
>75%</span>
```
Evidence: https://www.imo-official.org/results/individual/country/HEL/ (current): 2012 Lolas rank 33, 94.2%; Dimakis 85, 84.6%; Mousatov 182, 66.9%; Tsinas 204, 62.9%; Skiadopoulos 229, 58.3%; Tsampasidis 398, 27.4%. Scores and awards in the post match exactly. The post copied the 2012 table when there were 548 contestants; today the official site lists 547, so ranks from Mousatov down shift by 1. Optional fix (the post is a 2012 snapshot); team values 107 / rank 26 match /results/team/year/2012/ («"HEL"…"total":107,"rank":26,"relRank":0.75»).

## 49 — Dead cms.org.cy links
OLD:
```
<a href="http://www.cms.org.cy/assets/files/Olympiada%202012/3.%20A+B_GYMN_GR_2012.pdf"><span style="font-size: large;"><span style="color: #990000;">Β' - Γ' ΛΥΚΕΙΟΥ</span>&nbsp;</span></a>
```
NEW:
```
<a href="https://arnos.gr/wp-content/uploads/2018/08/%CE%95%CE%BA%CF%86%CF%89%CE%BD%CE%AE%CF%83%CE%B5%CE%B9%CF%82-%CE%BA%CE%B1%CE%B9-%CE%91%CF%80%CE%B1%CE%BD%CF%84%CE%AE%CF%83%CE%B5%CE%B9%CF%82-%CE%98%CE%B5%CE%BC%CE%AC%CF%84%CF%89%CE%BD-%CE%9F%CE%BB%CF%85%CE%BC%CF%80%CE%B9%CE%AC%CE%B4%CE%B1%CF%82-%CE%9B%CF%85%CE%BA%CE%B5%CE%AF%CE%BF%CF%85-2012.pdf"><span style="font-size: large;"><span style="color: #990000;">Β' - Γ' ΛΥΚΕΙΟΥ</span>&nbsp;</span></a>
```
Evidence: curl: every http(s)://www.cms.org.cy/assets/files/… link returns 403 (the old asset store of the rebuilt cms.org.cy, which has no 2012 archive page). A verified copy of the official Β΄-Γ΄ Λυκείου paper: https://arnos.gr/wp-content/uploads/2018/08/Εκφωνήσεις-και-Απαντήσεις-Θεμάτων-Ολυμπιάδας-Λυκείου-2012.pdf → 200, pdftotext p.1: «Β΄ - Γ΄ Λυκείου / 13η Κυπριακή Μαθηματική Ολυμπιάδα / Απρίλιος 2012». No answers in that file.

## 49 — Dead cms.org.cy links
OLD:
```
<a href="http://www.cms.org.cy/assets/files/Olympiada%202012/1.%20C+D_DEM_GR_2012.pdf"><span style="color: #0b5394; font-size: large;">Γ' - Δ' ΔΗΜΟΤΙΚΟΥ&nbsp;</span></a>
```
NEW:
```
<span style="color: #0b5394; font-size: large;">Γ' - Δ' ΔΗΜΟΤΙΚΟΥ&nbsp;</span>
```
Evidence: Dead link (403, see above), no verified replacement found (WebSearch «13η Κυπριακή Μαθηματική Ολυμπιάδα 2012 θέματα pdf»; arnos.gr Γυμνασίου-2012 → 404). Remove the anchor, keep the label. Also note: the «Ε' - ΣΤ' ΔΗΜ» half pointed to a 2011 file, and Γ' Γυμν., Β'-Γ' Λυκ. and ΑΠΑΝΤΗΣΕΙΣ all pointed to the Α'-Β' Γυμνασίου file.

## 49 — Dead cms.org.cy links
OLD:
```
<a href="http://www.cms.org.cy/assets/files/Olymbiada2011_EStgym.pdf"><span style="color: #990000;">Ε' - ΣΤ' ΔΗΜ</span></a><a href="http://www.cms.org.cy/assets/files/Olympiada%202012/2.%20E+S_DEM_GR_2012.pdf"><span style="color: #990000;">ΟΤΙΚΟΥ</span><span style="color: #0b5394;">&nbsp;</span></a>
```
NEW:
```
<span style="color: #990000;">Ε' - ΣΤ' ΔΗΜΟΤΙΚΟΥ</span>&nbsp;
```
Evidence: Dead link (403, see above), no verified replacement found (WebSearch «13η Κυπριακή Μαθηματική Ολυμπιάδα 2012 θέματα pdf»; arnos.gr Γυμνασίου-2012 → 404). Remove the anchor, keep the label. Also note: the «Ε' - ΣΤ' ΔΗΜ» half pointed to a 2011 file, and Γ' Γυμν., Β'-Γ' Λυκ. and ΑΠΑΝΤΗΣΕΙΣ all pointed to the Α'-Β' Γυμνασίου file.

## 49 — Dead cms.org.cy links
OLD:
```
<a href="http://www.cms.org.cy/assets/files/Olympiada%202012/3.%20A+B_GYMN_GR_2012.pdf"><span style="color: #38761d;">Α' - Β' ΓΥΜΝΑΣΙΟΥ</span><span style="color: #0b5394;">&nbsp;</span></a>
```
NEW:
```
<span style="color: #38761d;">Α' - Β' ΓΥΜΝΑΣΙΟΥ</span>&nbsp;
```
Evidence: Dead link (403, see above), no verified replacement found (WebSearch «13η Κυπριακή Μαθηματική Ολυμπιάδα 2012 θέματα pdf»; arnos.gr Γυμνασίου-2012 → 404). Remove the anchor, keep the label. Also note: the «Ε' - ΣΤ' ΔΗΜ» half pointed to a 2011 file, and Γ' Γυμν., Β'-Γ' Λυκ. and ΑΠΑΝΤΗΣΕΙΣ all pointed to the Α'-Β' Γυμνασίου file.

## 49 — Dead cms.org.cy links
OLD:
```
<a href="http://www.cms.org.cy/assets/files/Olympiada%202012/3.%20A+B_GYMN_GR_2012.pdf"><span style="font-size: large;"><span style="color: #0b5394;">Γ' ΓΥΜΝΑΣΙΟΥ - Α' ΛΥΚΕΙΟΥ</span>&nbsp;</span></a>
```
NEW:
```
<span style="font-size: large;"><span style="color: #0b5394;">Γ' ΓΥΜΝΑΣΙΟΥ - Α' ΛΥΚΕΙΟΥ</span>&nbsp;</span>
```
Evidence: Dead link (403, see above), no verified replacement found (WebSearch «13η Κυπριακή Μαθηματική Ολυμπιάδα 2012 θέματα pdf»; arnos.gr Γυμνασίου-2012 → 404). Remove the anchor, keep the label. Also note: the «Ε' - ΣΤ' ΔΗΜ» half pointed to a 2011 file, and Γ' Γυμν., Β'-Γ' Λυκ. and ΑΠΑΝΤΗΣΕΙΣ all pointed to the Α'-Β' Γυμνασίου file.

## 49 — Dead cms.org.cy links
OLD:
```
<a href="http://www.cms.org.cy/assets/files/Olympiada%202012/3.%20A+B_GYMN_GR_2012.pdf"><span style="font-size: large;"><span style="color: #38761d;">ΑΠΑΝΤΗΣΕΙΣ</span>&nbsp;</span></a>
```
NEW:
```
<span style="font-size: large;"><span style="color: #38761d;">ΑΠΑΝΤΗΣΕΙΣ</span>&nbsp;</span>
```
Evidence: Dead link (403, see above), no verified replacement found (WebSearch «13η Κυπριακή Μαθηματική Ολυμπιάδα 2012 θέματα pdf»; arnos.gr Γυμνασίου-2012 → 404). Remove the anchor, keep the label. Also note: the «Ε' - ΣΤ' ΔΗΜ» half pointed to a 2011 file, and Γ' Γυμν., Β'-Γ' Λυκ. and ΑΠΑΝΤΗΣΕΙΣ all pointed to the Α'-Β' Γυμνασίου file.

## 40 — USAMTS links (170 hrefs repointed, 2 removed)
All 170 old links point to http://www.usamts.org/Tests/… or /Solutions/…, which no longer exist. The official archive page https://usamts.org/contest/past-problems now links every file as https://files.usamts.org/<name>. Mapping rule (exact OLD href → NEW href, one per line in /tmp/claude-0/s/436192197584/scratchpad/mo11CD_usamts_map.tsv; each OLD `href="…"` occurs exactly once in the content):
- `Tests/USAMTSProblems_Y_R.pdf` and `Tests/usYY0R.pdf` → `https://files.usamts.org/Problems_Y_R.pdf`
- `Solutions/SolutionK_R_Y.pdf` (one file per problem) → `https://files.usamts.org/Solutions_Y_R.pdf` (one file for the whole round, so the five «Problem K» links of a round all go to the same file)
- `Tests/usYY0Rs.pdf` («Solutions») and `Tests/usYY0Rq.pdf` («Quick answers and comments») → `https://files.usamts.org/Solutions_Y_R.pdf`. Checked: Solutions_15_1.pdf p.1 reads «CREDITS and QUICK ANSWERS / Round 1 — Year 15».
- `http://mathzine.com/tag/problems/` and `/tag/solutions/` → 404, remove the anchors (keep the text).
Evidence: all 106 distinct new URLs answered 206/200 to a ranged curl GET; usamts.org resets connections often, so retries were needed. Problems_22_1.pdf p.1: «USA Mathematical Talent Search / Round 1 Problems / Year 22 — Academic Year 2010–2011». All target names occur in the past-problems page.

## TITLE 30: 🏅 Έξι (6) μετάλλια των Ελλήνων μαθητών στη 16η Βαλκανική Μαθηματική Ολυμπιάδα Νέων
(«Εξι» is missing its accent.)
## TITLE 32: 🏅 IMO 2012 - Επίσημα αποτελέσματα: Συγχαρητήρια σε όλα τα παιδιά
(«ΙΜΟ» is written in GREEK Iota-Mu-Omicron.)
## TITLE 42: 📐 Belarus Mathematical Olympiad 2004 - Pr.7
(«Oλympiad» has a Greek λ. Also: Latin O in «Oλ».)
## TITLE 44: 🧮 Canadian Mathematical Olympiad 1996 - Problem 2
Evidence: https://cms.math.ca/wp-content/uploads/2019/07/exam1996.pdf «PROBLEM 2 Find all real solutions to the following system of equations … 4x²/(1+4x²) = y …». In https://cms.math.ca/wp-content/uploads/2019/07/exam2011.pdf, problem (2) is «Let ABCD be a cyclic quadrilateral whose opposite sides are not parallel…».
## TITLE 49: 🏅 Τα θέματα της 13ης Κυπριακής Μαθηματικής Ολυμπιάδας 2012
(The image alt in the content also says «13η Κυπριακής». Optional: change it with the title.)

## DRAFT 38
The «official results» table is not JBMO 2012 data. Evidence:
- It lists Serbia as «SCG» (Serbia and Montenegro, a code from 2003–2006) with 1 gold, 2 silver and 2 bronze (SCG1 30, SCG4 24, SCG3 22, SCG6 19, SCG2 19). The 2012 Serbian report https://www.mg.edu.rs/en/news/2012/06/sest-medalja-za-juniore says «Na 16. Juniorskoj balkanskoj olimpijadi … u Grčkoj (Veria) … osvojili su šest medalja i to tri srebrne i tri bronzane».
- It gives Greece 4 bronzes and 2 students without a medal (HEL2 18, HEL4 17, HEL3 16, HEL6 14; HEL5 10, HEL1 8). The HMS official list (Greece_medal_BMO_junior.pdf, row 2012 Βέροια) and post #30 both give Greece 2 silver and 4 bronze.
The table is probably a template or old data that sat on hms.gr/16jbmo2012. The post's whole content is this table, so it cannot be fixed with a small edit. A correct 2012 table could not be found (searches: «16th Junior Balkan Mathematical Olympiad 2012 Veria results», «JBMO 2012 Veria results Greece silver»; hms.gr/16jbmo2012/main.htm returns an empty page). Recommendation: DRAFT/delete, or rewrite from the HMS medal list. The flags are hot-linked from hms.gr/16jbmo2012/flags/ and return 301.

## DRAFT 39
DEAD: all 22 links (studiestoday.com question-paper-…-NNN.html) return 404 over both http and https, and the site's 404 page says «Page not found». That list is the whole content. WebSearch «studiestoday.com Olympiads Mathematics Question Paper 1989 INMO» found no new location (only a Scribd upload, which I do not recommend). The title «International Mathematics Olympiad - India» also does not match what the content was (INMO-type papers).

## UNVERIFIED
- #27: the gender split «496 αγόρια - 52 κορίτσια». imo-official's 2012 JSON has no gender field; I searched imo-official edition/individual/team pages and found nothing. The fix above drops it.
- #27: «Ο Παναγιώτης Λώλας είναι ο πρώτος μαθητής … της Β΄ λυκείου [με] χρυσό». It is a quote. imo-official has no school grade, so I could not check it.
- #30: «με τη συμμετοχή 16 χωρών». Searched WebSearch (×3) and the HMS JBMO PDF; no country count for 2012 found.
- #45: the AoPS links (www.artofproblemsolving.com/Forum/resources.php…) return 403 to curl (bot block), so I could not check them or a replacement. The modern AoPS JBMO collection could not be fetched either. The year-parameter fix above is purely internal consistency.
- #36: a new imomath location for the 2007 Shortlist, because the site shows a browser-verification page to curl. Fix above: remove the sentence.
- #26 (23rd Brasil 2001), #29 (12th Austrian-Polish 1989), #46 (23rd Yugoslav 1982): the kalva pages for these are not on prase.cz (404), and the technion mirror and web.archive were unreachable. The ordinal numbers fit the founding years (Brazil 1979, Austrian-Polish 1978, Yugoslav 1960), but that is arithmetic, not a source. No change proposed.
- #31: no contest source is named. Inequality verified numerically (minimum 2).

## DUP
No true duplicates in 25–49. Checked:
- #37 (Kuczma, IMO 1986–1999) vs mo2#49 and mo5#31: different books (1959–2000).
- #37 vs mo7#14: AoPS IMO list.
- #45 vs mo9#20 (list of JBMO venues) and mo3#24 (2003–2024 compendium on Drive): different content.
- #49 vs mo7#11: Cyprus 2023, not 2012.
- #38 vs #48: results table vs announcement.
- #32 vs #33: final vs partial results; #43 is only a link; #27 is a Trikala news story.
These overlap in topic only.

## NOTE
- #37: links to a full PDF of the copyrighted MAA book (Kuczma, «International Mathematical Olympiads 1986–1999») on Google Drive. The link works (Drive title «Marcin E. Kuczma - International Mathematical Olympiads_ 1986-1999.pdf»). Possible copyright problem; the owner should decide.
- #36: the content is English text copied from the Canadian camp page.
- #33: partial-results photos (33_00…08) agree with the text: HEL1 = Dimakis, HEL2 = Lolas (imo-official registrationOrder 1 and 2), both 7 on P1 and P5.
- #27: images hot-linked from trikalain.gr (200 now).
- #29, #34, #35, #47: decorative bar.gif hot-linked from clarku.edu (200).
- #42: the post gives no answer or solution. The text defines a,b,c,d,e,f for a solution that does not follow.

## IMG2TEX
(none)

## IMG
(none)

## DESC
- 25: Πρόβλημα από την 13η Καναδική Μαθηματική Ολυμπιάδα 1981: να αποδειχθεί ότι η εξίσωση με ακέραια μέρη [x]+[2x]+…+[32x]=12345 δεν έχει λύση.
- 26: Ανισότητα από τη Βραζιλιάνικη Ολυμπιάδα 2001: για θετικούς a, b, c να αποδειχθεί ότι (a+b)(a+c) ≥ 2√(abc(a+b+c)).
- 27: Ο Τρικαλινός Παναγιώτης Λώλας κέρδισε χρυσό και ο Κωνσταντίνος Τσίνας χάλκινο μετάλλιο στη 53η Διεθνή Μαθηματική Ολυμπιάδα 2012 στην Αργεντινή.
- 28: Σουηδική Ολυμπιάδα 2000: αν P(x²+1) = 6x⁴ − x² + 5, να βρεθεί το πολυώνυμο P(x²−1).
- 29: Πρόβλημα της Αυστροπολωνικής Ολυμπιάδας 1989 που συγκρίνει δύο πύργους δυνάμεων με βάσεις 2 και 3: ποιος είναι μεγαλύτερος, ο f(10) ή ο g(10);
- 30: Δελτίο τύπου της ΕΜΕ: και οι έξι Έλληνες μαθητές πήραν μετάλλιο (2 αργυρά, 4 χάλκινα) στη 16η Βαλκανική Μαθηματική Ολυμπιάδα Νέων στη Βέροια.
- 31: Ανισότητα με θετικούς a, b, c και a+b+c=3: να αποδειχθεί ότι το κυκλικό άθροισμα a²(b+1)/(a+b+ab) είναι τουλάχιστον 2.
- 32: Τα επίσημα αποτελέσματα της ελληνικής ομάδας στην IMO 2012: ένα χρυσό, ένα αργυρό, τρία χάλκινα μετάλλια και μία εύφημη μνεία.
- 33: Μερικά αποτελέσματα της IMO 2012 όσο γινόταν η βαθμολόγηση, με φωτογραφίες των πινάκων βαθμολογίας όλων των χωρών.
- 34: Σουηδική Ολυμπιάδα 2002: 268 αριθμοί σε κύκλο, κάθε 20 διαδοχικοί έχουν άθροισμα 72· δίνονται τρεις από αυτούς και ζητείται ο 210ός.
- 35: Να βρεθούν όλα τα πολυώνυμα P με P(x²−y²) = P(x+y)·P(x−y) για όλους τους πραγματικούς x, y.
- 36: Σύνδεσμοι για το υλικό του θερινού προπονητικού καμπ της Καναδικής ομάδας IMO 2008, που βασίστηκε στη Shortlist της IMO 2007.
- 37: Σύνδεσμος για το βιβλίο του Marcin Kuczma «International Mathematical Olympiads 1986–1999» (MAA Problem Books).
- 38: Πίνακες βαθμολογίας ανά χώρα και ανά μαθητή που παρουσιάζονται ως επίσημα αποτελέσματα της Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων 2012.
- 39: Κατάλογος συνδέσμων προς θέματα ινδικών Μαθηματικών Ολυμπιάδων των ετών 1989 έως 2010.
- 40: Αρχείο με τα προβλήματα και τις λύσεις όλων των γύρων του αμερικανικού διαγωνισμού USAMTS, από το 10ο έως το 23ο έτος.
- 41: Δύο συστήματα: ένα με εκθετικές εξισώσεις σε ακεραίους και ένα κυκλικό σύστημα με πέμπτες δυνάμεις από το Baltic Way 1993.
- 42: Λευκορωσία 2004: τα ύψη ενός τριγώνου είναι ίσα με τις πλευρές ενός όμοιού του· ποια είναι η μέγιστη τιμή του λόγου ομοιότητας;
- 43: Σύνδεσμος για την επίσημη σελίδα της 53ης Διεθνούς Μαθηματικής Ολυμπιάδας 2012 στο Mar del Plata της Αργεντινής.
- 44: Καναδική Ολυμπιάδα 1996: να λυθεί στους πραγματικούς το κυκλικό σύστημα 4x²/(1+4x²)=y, 4y²/(1+4y²)=z, 4z²/(1+4z²)=x.
- 45: Σύνδεσμοι για τα θέματα της Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων κάθε χρονιάς από το 1997 έως το 2011.
- 46: Γιουγκοσλαβικός διαγωνισμός 1982: αν (a+b)²+a = (c+d)²+c για φυσικούς αριθμούς, να αποδειχθεί ότι a=c και b=d.
- 47: Θέμα πολλαπλής επιλογής από την Κυπριακή Ολυμπιάδα 2012 για τον μικρότερο θετικό συντελεστή πολυωνύμου με ρίζες √3/2 και √2/3.
- 48: Ανακοίνωση της ΕΜΕ Ημαθίας ότι αναλαμβάνει τη 16η Βαλκανική Μαθηματική Ολυμπιάδα Νέων στη Βέροια, 25–29 Ιουνίου 2012.
- 49: Τα θέματα της 13ης Κυπριακής Μαθηματικής Ολυμπιάδας 2012 για όλες τις τάξεις από το Δημοτικό έως το Λύκειο, μαζί με τις απαντήσεις.
