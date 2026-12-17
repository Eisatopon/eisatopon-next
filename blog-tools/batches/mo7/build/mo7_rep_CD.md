# mo7 — group CD (indices 25–49)

Verified: all 25 posts read from the raw JSON `content`. Links checked with `curl -L -A "eisatopon-image-research/1.0"`: the 12 Drive files of #25–27, #29–34, #38, #41, #45 all return 200 with a public file title (e.g. "imo-2012-shortlist.pdf - Google Drive", "IMO2006SL.pdf", "sl05_0610.pdf", "Apotelesmata.pdf", "imo-1995-shortlist_scan.pdf", "IMO2017SL.pdf"). nagyzoli.web.elte.hu/compendium.pdf (#36) gives 200 application/pdf. irmo.ie (#46, #47) returns 403 CloudFront "Request blocked" for every URL, the home page included, so this is a bot block and the links are not proven dead. cantorsparadise.com (#28) returns 403 "Attention Required! | Cloudflare", also a bot block. imo2023.jp (#49) resets the connection, but the Wayback availability API shows a 200 snapshot from 2026-08-11, so it is not proven dead. salvemini.na.it/om/docs/engel.pdf (#48) returns 404. The old hms.gr PDFs (#42) return 404; I found their new locations on https://hms.gr/competitions/ and each new PDF returns 200 application/pdf. Internal links in #37 and #39: the posts 5 and 2 still exist (200, and the batch JSON urls are /2023/03/5.html and /2023/02/2_01680780412.html), but /2023/03/4.html, /2023/02/3_27.html and /2023/02/1_23.html return 404, and no other batch has a post with those numbers.

Maths: python/sympy scripts are in /tmp/claude-0/s/436192197584/scratchpad (mo7CD_35.py, mo7CD_35b.py, mo7CD_44m.py, mo7CD_39m.py). #35: about 30 of the 144 statements were checked numerically or exactly (inequalities by random search, identities, the divisibility and sum claims, binary-string bounds, small geometry configurations). This found one false statement (lcm/gcd), one inequality with its coefficients swapped, and one false prism identity. #37, #39, #44: every problem was checked and is consistent: the linear combination in #37/1, the solution (11,13,14) of #39/1, 8DE ≤ perimeter in #39/2, the factorisation in #44/1, the 60°/90°/30° angles in #44/2, the maximum 4 in #44/3, and the single solution (9,12) in #44/4. latexrender: md5 brute force with spacing, synonym and \displaystyle variants (mo7CD_md5c.py) gave 41 of the 46 distinct hashes as VERIFIED; the other 5 are READ. The 51 <img> tags are each replaced in their own fix block from the upscaled images (contact sheets mo7CD_s37.png, mo7CD_s39.png, mo7CD_s44.png). Wikipedia was rate-limited (HTTP 429) during this run, so no Wikipedia quotes are used.

## 35 — the divisibility statement is false as written (gcd → lcm)
OLD:
```
\gcd(1,2,\ldots,2n)
```
NEW:
```
\operatorname{lcm}(1,2,\ldots,2n)
```
Evidence: mo7CD_35.py: `lcm(1..2n) % C(2n,n)==0 for n<=300: True`, and `gcd(1..2n)= 1` while C(2,1)=2, so the gcd version already fails at n=1. The post's own note says "The source's use of gcd appears mathematically inconsistent."

## 35 — remove the editorial note once the statement is fixed
OLD:
```
<p><em>Note: The source's use of gcd appears mathematically inconsistent.</em></p>
```
NEW:
```

```
Evidence: see the previous fix.

## 35 — Issue 486, angle AOB = 120°: the coefficients of the inequality are swapped
OLD:
```
a\,HA+b\,HB\leq\sqrt3\,ab.
```
NEW:
```
b\,HA+a\,HB\leq\sqrt3\,ab.
```
Evidence: mo7CD_35b.py, 20000 random (a,b) with ∠AOB=120° and H the foot from O: max (a·HA+b·HB)/(√3ab) = 27.1, so the statement as written is false. For example a=1, b=2 gives HA=0.756, HB=1.890, LHS=4.54 > √3·2=3.46. In contrast max (b·HA+a·HB)/(√3ab) = 0.99999999999936, i.e. ≤ 1 with equality at a=b. (Its other note, «calls this triangle OBC», stays.)

## 37 — typo
OLD:
```
Οι απένταντι πλευρές
```
NEW:
```
Οι απέναντι πλευρές
```
Evidence: spelling (απέναντι).

## 37 — dead internal link: Practice TEST 4 (404)
OLD:
```
<div style="text-align: justify;"><a href="https://eisatopon.blogspot.com/2023/03/4.html">Practice TEST 4</a></div>
```
NEW:
```
<div style="text-align: justify;">Practice TEST 4</div>
```
Evidence: curl -L https://eisatopon.blogspot.com/2023/03/4.html → 404 (https://www.eisatopon.gr/2023/03/4.html). The only practice tests left in all batches are [2], [5] and [6].

## 37 — dead internal link: Practice TEST 3 (404)
OLD:
```
<div style="text-align: justify;"><a href="https://eisatopon.blogspot.com/2023/02/3_27.html">Practice TEST 3</a></div>
```
NEW:
```
<div style="text-align: justify;">Practice TEST 3</div>
```
Evidence: curl -L → 404.

## 37 — dead internal link: Practice TEST 1 (404)
OLD:
```
<div><a href="https://eisatopon.blogspot.com/2023/02/1_23.html">Practice TEST 1</a></div>
```
NEW:
```
<div>Practice TEST 1</div>
```
Evidence: curl -L → 404. (The links to TEST 5 and TEST 2 return 200 and stay.)

## 39 — typo
OLD:
```
εγγεγραμένου
```
NEW:
```
εγγεγραμμένου
```
Evidence: spelling (εγγεγραμμένος).

## 39 — grammar (agreement with «ακολουθιών»)
OLD:
```
τέτοιοι ώστε
```
NEW:
```
τέτοιες ώστε
```
Evidence: the subject is «ακολουθιών» (feminine).

## 39 — dead internal link: Practice TEST 4
OLD:
```
<div><a href="https://eisatopon.blogspot.com/2023/03/4.html">Practice TEST 4</a></div>
```
NEW:
```
<div>Practice TEST 4</div>
```
Evidence: curl -L → 404.

## 39 — dead internal link: Practice TEST 3
OLD:
```
<div><a href="https://eisatopon.blogspot.com/2023/02/3_27.html">Practice TEST 3</a></div>
```
NEW:
```
<div>Practice TEST 3</div>
```
Evidence: curl -L → 404.

## 39 — dead internal link: Practice TEST 1
OLD:
```
<div><a href="https://eisatopon.blogspot.com/2023/02/1_23.html">Practice TEST 1</a></div>
```
NEW:
```
<div>Practice TEST 1</div>
```
Evidence: curl -L → 404.

## 44 — typo
OLD:
```
διακεκριμμένοι
```
NEW:
```
διακεκριμένοι
```
Evidence: spelling (διακεκριμένος).

## 44 — Greek question mark
OLD:
```
Πότε ισχύει η ισότητα?
```
NEW:
```
Πότε ισχύει η ισότητα;
```
Evidence: Greek punctuation.

## 42 — Latin «O» in «Ο ΑΡΧΙΜΗΔΗΣ» (heading)
OLD:
```
<br />«O ΑΡΧΙΜΗΔΗΣ»
```
NEW:
```
<br />«Ο ΑΡΧΙΜΗΔΗΣ»
```
Evidence: U+004F replaced by Greek U+039F. The official PDF reads "ΑΠΟΤΕΛΕΣΜΑΤΑ 40ΗΣ ΕΘΝΙΚΗΣ ΜΑΘΗΜΑΤΙΚΗΣ ΟΛΥΜΠΙΑΔΑΣ "Ο ΑΡΧΙΜΗΔΗΣ"" (pdftotext).

## 42 — Latin «O» (image alt)
OLD:
```
ΟΛΥΜΠΙΑΔΑ «O ΑΡΧΙΜΗΔΗΣ»&nbsp;"
```
NEW:
```
ΟΛΥΜΠΙΑΔΑ «Ο ΑΡΧΙΜΗΔΗΣ»"
```
Evidence: as above.

## 42 — dead hms.gr link: results, Gymnasium
OLD:
```
http://www.hms.gr/sites/default/files/subsites/competitions/2023/APOTELESMATA_ARXIMHDH_GYMNASIO_2023.pdf
```
NEW:
```
https://hms.gr/wp-content/uploads/2026/03/APOTELESMATA_MIKROI_ARXIMHDHS_2023.pdf
```
Evidence: old URL → 404. https://hms.gr/competitions/ has, under «Σάββατο 18 Φεβρουαρίου 2023», the link «Επιτυχόντες Γυμν/σιου 2023» → /wp-content/uploads/2026/03/APOTELESMATA_MIKROI_ARXIMHDHS_2023.pdf (200 application/pdf). The PDF text is "ΑΠΟΤΕΛΕΣΜΑΤΑ 40ΗΣ … "Ο ΑΡΧΙΜΗΔΗΣ" ΣΑΒΒΑΤΟ 18 ΦΕΒΡΟΥΑΡΙΟΥ 2023 ΜΑΘΗΤΕΣ ΓΥΜΝΑΣΙΟΥ".

## 42 — dead hms.gr link: results, Lyceum
OLD:
```
http://www.hms.gr/sites/default/files/subsites/competitions/2023/APOTELESMATA_ARXIMHDH_LYKEIO_2023.pdf
```
NEW:
```
https://hms.gr/wp-content/uploads/2026/03/APOTELESMATA_MEGALOI_ARXIMHDHS_2023.pdf
```
Evidence: «Επιτυχόντες Λυκείου 2023» → this file (200 application/pdf). The text reads "… ΣΑΒΒΑΤΟ 18 ΦΕΒΡΟΥΑΡΙΟΥ 2023 ΜΑΘΗΤΕΣ ΛΥΚΕΙΟΥ".

## 42 — dead hms.gr link: problems, juniors
OLD:
```
http://www.hms.gr/sites/default/files/subsites/competitions/2023/THEMATA_GYMNASIOY_ARXIMHDH_18_02_2023.pdf.pdf
```
NEW:
```
https://hms.gr/wp-content/uploads/2023/02/solution_arximhdhs_mikroi_2023.pdf
```
Evidence: old URL → 404, and the same file name under /wp-content/uploads/2023/02/ → 404. hms.gr now has only the combined file «Θέματα &amp; Λύσεις Μικρών» → https://hms.gr/wp-content/uploads/2023/02/solution_arximhdhs_mikroi_2023.pdf (200 application/pdf, 286282 bytes), which contains the problems.

## 42 — dead hms.gr link: problems, seniors
OLD:
```
http://www.hms.gr/sites/default/files/subsites/competitions/2023/THEMATA_LYKEIOY_ARXIMHDH_18_2_2023.pdf
```
NEW:
```
https://hms.gr/wp-content/uploads/2023/02/solution_arximhdhs_megaloi_2023.pdf
```
Evidence: old URL → 404, and the wp-content variant → 404. «Θέματα &amp; Λύσεις Μεγ.» → this file (200 application/pdf, 494513 bytes).

## 42 — dead hms.gr link: solutions, juniors
OLD:
```
http://www.hms.gr/sites/default/files/subsites/competitions/2023/solution_arximhdhs_mikroi_2023.pdf
```
NEW:
```
https://hms.gr/wp-content/uploads/2023/02/solution_arximhdhs_mikroi_2023.pdf
```
Evidence: old → 404, new → 200 application/pdf (linked from hms.gr/competitions).

## 42 — dead hms.gr link: solutions, seniors
OLD:
```
http://www.hms.gr/sites/default/files/subsites/competitions/2023/solution_arximhdhs_megaloi_2023.pdf
```
NEW:
```
https://hms.gr/wp-content/uploads/2023/02/solution_arximhdhs_megaloi_2023.pdf
```
Evidence: old → 404, new → 200 application/pdf.

## 42 — typo (×2)
OLD:
```
Θεμάτα των μικρών τάξεων
```
NEW:
```
Θέματα των μικρών τάξεων
```
Evidence: spelling.

## 42 — typo
OLD:
```
Θεμάτα των μεγάλων τάξεων
```
NEW:
```
Θέματα των μεγάλων τάξεων
```
Evidence: spelling.

## 42 — parenthesis outside the link
OLD:
```
(PDF</a>)
```
NEW:
```
(PDF)</a>
```
Evidence: visible formatting defect (the closing parenthesis is not part of the link).

## 37 — latexrender image 1/10 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/78b70da0fb6369f45abaccaaef4cabe9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [6]"/>
```
NEW:
```
\(x,y,z\)
```
Evidence: md5("x,y,z") = 78b70da0fb6369f45abaccaaef4cabe9 (VERIFIED)

## 37 — latexrender image 2/10 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d71d0f2e7589cb7caa7eafb4ed4fd5b8.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [6] - Εικόνα 2"/>
```
NEW:
```
\(x+2y+4z\geq 3\)
```
Evidence: md5("\displaystyle{x+2y+4z\geq 3}") = d71d0f2e7589cb7caa7eafb4ed4fd5b8 (VERIFIED)

## 37 — latexrender image 3/10 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/842f0cb43353c473c1e41e02a1629105.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [6] - Εικόνα 3"/>
```
NEW:
```
\(y-3x+2z\geq 5.\)
```
Evidence: md5("\displaystyle{y-3x+2z\geq 5.}") = 842f0cb43353c473c1e41e02a1629105 (VERIFIED)

## 37 — latexrender image 4/10 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/aa68ad99be071659bd37da55c7349840.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [6] - Εικόνα 4"/>
```
NEW:
```
\(y-x+2z\geq 3.\)
```
Evidence: md5("\displaystyle{y-x+2z\geq 3.}") = aa68ad99be071659bd37da55c7349840 (VERIFIED)

## 37 — latexrender image 5/10 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/34d18f441c63f255c99e85f3d7d0fbf4.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [6] - Εικόνα 6"/>
```
NEW:
```
\(2017 \times 2017\)
```
Evidence: md5("2017 \times 2017") = 34d18f441c63f255c99e85f3d7d0fbf4 (VERIFIED)

## 37 — latexrender image 6/10 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4f81b1d964419548f01ca35bbaeeda75.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [6] - Εικόνα 8"/>
```
NEW:
```
\(4035\)
```
Evidence: md5("4035") = 4f81b1d964419548f01ca35bbaeeda75 (VERIFIED)

## 37 — latexrender image 7/10 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6f477c185aa844eb54d7fb16d1210f5a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [6] - Εικόνα 9"/>
```
NEW:
```
\(ABCDEF\)
```
Evidence: md5("A B C D E F") = 6f477c185aa844eb54d7fb16d1210f5a (VERIFIED)

## 37 — latexrender image 8/10 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b23516accda5c790ec881fd14ef983d4.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [6] - Εικόνα 10"/>
```
NEW:
```
\[\angle A+\angle C+\angle E=\angle B+\angle D+\angle F.\]
```
Evidence: READ from downloaded image /tmp/claude-0/s/436192197584/mo7i/lx/37_b23516accda5c790ec881fd14ef983d4.png (md5 not matched with tried spacing variants)

## 37 — latexrender image 9/10 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9d5ed678fe57bcca610140957afab571.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [6] - Εικόνα 11"/>
```
NEW:
```
\(B\)
```
Evidence: md5("B") = 9d5ed678fe57bcca610140957afab571 (VERIFIED)

## 37 — latexrender image 10/10 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8c5d4667ac6b54778b9c36324176dce2.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [6] - Εικόνα 12"/>
```
NEW:
```
\(\{1,2,3,\dots,2016\}\)
```
Evidence: md5("\{1,2,3,\dots,2016\}") = 8c5d4667ac6b54778b9c36324176dce2 (VERIFIED)

## 39 — latexrender image 1/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d3b2045b6c83415e8b72e9a15d2ce0f6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5]"/>
```
NEW:
```
\((u,v,w)\)
```
Evidence: md5("(u,v,w)") = d3b2045b6c83415e8b72e9a15d2ce0f6 (VERIFIED)

## 39 — latexrender image 2/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5117834512af165aed1d2bf07fe916eb.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 2"/>
```
NEW:
```
\(u+v+w=38\)
```
Evidence: md5("u+v+w=38") = 5117834512af165aed1d2bf07fe916eb (VERIFIED)

## 39 — latexrender image 3/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/54300311b0ad17ab44fe4367d1d10527.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 3"/>
```
NEW:
```
\(uvw=2002\)
```
Evidence: md5("uvw=2002") = 54300311b0ad17ab44fe4367d1d10527 (VERIFIED)

## 39 — latexrender image 4/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4f824c3b5a9fc7556f7d65e6bbdbe5ef.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 4"/>
```
NEW:
```
\(0\leq u\leq 11\)
```
Evidence: md5("0\leq u\leq 11") = 4f824c3b5a9fc7556f7d65e6bbdbe5ef (VERIFIED)

## 39 — latexrender image 5/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7d0366852118d2fc9a781aac21bef3a5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 5"/>
```
NEW:
```
\(w\geq 14\)
```
Evidence: md5("w\geq 14") = 7d0366852118d2fc9a781aac21bef3a5 (VERIFIED)

## 39 — latexrender image 6/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 7"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5("ABC") = 902fbdd2b1df0c4f70b4a5d23525e932 (VERIFIED)

## 39 — latexrender image 7/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 8"/>
```
NEW:
```
\(D\)
```
Evidence: md5("D") = f623e75af30e62bbd73d6df5b50bb7b5 (VERIFIED)

## 39 — latexrender image 8/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 9"/>
```
NEW:
```
\(AB\)
```
Evidence: md5("AB") = b86fc6b051f63d73de262d4c34e3a0a9 (VERIFIED)

## 39 — latexrender image 9/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 10"/>
```
NEW:
```
\(E\)
```
Evidence: md5("E") = 3a3ea00cfc35332cedf6e5e9a32e94da (VERIFIED)

## 39 — latexrender image 10/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 11"/>
```
NEW:
```
\(AC\)
```
Evidence: md5("AC") = 4144e097d2fa7a491cec2a7a4322f2bc (VERIFIED)

## 39 — latexrender image 11/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a52f3c22ed6fcde5bf696a6c02c9e73.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 12"/>
```
NEW:
```
\(DE\)
```
Evidence: md5("DE") = 3a52f3c22ed6fcde5bf696a6c02c9e73 (VERIFIED)

## 39 — latexrender image 12/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 13"/>
```
NEW:
```
\(BC\)
```
Evidence: md5("BC") = f85b7b377112c272bc87f3e73f10508d (VERIFIED)

## 39 — latexrender image 13/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a52f3c22ed6fcde5bf696a6c02c9e73.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 14"/>
```
NEW:
```
\(DE\)
```
Evidence: md5("DE") = 3a52f3c22ed6fcde5bf696a6c02c9e73 (VERIFIED)

## 39 — latexrender image 14/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 15"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5("ABC") = 902fbdd2b1df0c4f70b4a5d23525e932 (VERIFIED)

## 39 — latexrender image 15/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e1c3f69b65e9627736ba49507d9c2627.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 16"/>
```
NEW:
```
\[8DE\leq AB+BC+CA.\]
```
Evidence: READ from downloaded image /tmp/claude-0/s/436192197584/mo7i/lx/39_e1c3f69b65e9627736ba49507d9c2627.png (md5 not matched with tried spacing variants)

## 39 — latexrender image 16/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/43163322aa885ad7bdadc48d3feaad3d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 17"/>
```
NEW:
```
\(a_1,a_2,\dots,a_{2016}\)
```
Evidence: md5("a_1,a_2,\dots,a_{2016}") = 43163322aa885ad7bdadc48d3feaad3d (VERIFIED)

## 39 — latexrender image 17/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e3f3b5ef91cacba17ddd638d0b69c8e8.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 18"/>
```
NEW:
```
\(1,2,\dots,2016\)
```
Evidence: md5("1,2,\dots,2016") = e3f3b5ef91cacba17ddd638d0b69c8e8 (VERIFIED)

## 39 — latexrender image 18/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/82cc5477997fbe5d97cf17174d5c61f8.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 19"/>
```
NEW:
```
\[|a_1-1|=|a_2-2|=\cdots=|a_{2016}-2016|.\]
```
Evidence: READ from downloaded image /tmp/claude-0/s/436192197584/mo7i/lx/39_82cc5477997fbe5d97cf17174d5c61f8.png (md5 not matched with tried spacing variants)

## 39 — latexrender image 19/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5dbc98dcc983a70728bd082d1a47546e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 20"/>
```
NEW:
```
\(S\)
```
Evidence: md5("S") = 5dbc98dcc983a70728bd082d1a47546e (VERIFIED)

## 39 — latexrender image 20/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b9ece18c950afbfa6b0fdbfa4ff731d3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 21"/>
```
NEW:
```
\(T\)
```
Evidence: md5("T") = b9ece18c950afbfa6b0fdbfa4ff731d3 (VERIFIED)

## 39 — latexrender image 21/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c8758b517083196f05ac29810b924aca.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 22"/>
```
NEW:
```
\(2011\)
```
Evidence: md5("2011") = c8758b517083196f05ac29810b924aca (VERIFIED)

## 39 — latexrender image 22/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5dbc98dcc983a70728bd082d1a47546e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 23"/>
```
NEW:
```
\(S\)
```
Evidence: md5("S") = 5dbc98dcc983a70728bd082d1a47546e (VERIFIED)

## 39 — latexrender image 23/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b9ece18c950afbfa6b0fdbfa4ff731d3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 24"/>
```
NEW:
```
\(T\)
```
Evidence: md5("T") = b9ece18c950afbfa6b0fdbfa4ff731d3 (VERIFIED)

## 39 — latexrender image 24/24 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b9ece18c950afbfa6b0fdbfa4ff731d3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [5] - Εικόνα 25"/>
```
NEW:
```
\(T\)
```
Evidence: md5("T") = b9ece18c950afbfa6b0fdbfa4ff731d3 (VERIFIED)

## 44 — latexrender image 1/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a44c56c8177e32d3613988f4dba7962e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2]"/>
```
NEW:
```
\(a,b,c\)
```
Evidence: md5("a,b,c") = a44c56c8177e32d3613988f4dba7962e (VERIFIED)

## 44 — latexrender image 2/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/12dd1f249a07441481eb07bfa2727508.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 2"/>
```
NEW:
```
\[\frac{a-b}{1+ab}+\frac{b-c}{1+bc}+\frac{c-a}{1+ca}\]
```
Evidence: READ from downloaded image /tmp/claude-0/s/436192197584/mo7i/lx/44_12dd1f249a07441481eb07bfa2727508.png (md5 not matched with tried spacing variants)

## 44 — latexrender image 3/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 4"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5("ABC") = 902fbdd2b1df0c4f70b4a5d23525e932 (VERIFIED)

## 44 — latexrender image 4/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5035aa27301e0900984f3bbcb4536eb6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 5"/>
```
NEW:
```
\(E,Z\)
```
Evidence: md5("E , Z") = 5035aa27301e0900984f3bbcb4536eb6 (VERIFIED)

## 44 — latexrender image 5/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/378cd3c3ce6bc0f231dd41f94e2e3a9c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 6"/>
```
NEW:
```
\(AB,BC\)
```
Evidence: md5("AB , BC") = 378cd3c3ce6bc0f231dd41f94e2e3a9c (VERIFIED)

## 44 — latexrender image 6/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/66d2c90e9db49024ccb64d333ea43390.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 7"/>
```
NEW:
```
\(EZ\)
```
Evidence: md5("EZ") = 66d2c90e9db49024ccb64d333ea43390 (VERIFIED)

## 44 — latexrender image 7/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 8"/>
```
NEW:
```
\(AC\)
```
Evidence: md5("AC") = 4144e097d2fa7a491cec2a7a4322f2bc (VERIFIED)

## 44 — latexrender image 8/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dfcf28d0734569a6a693bc8194de62bf.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 9"/>
```
NEW:
```
\(G\)
```
Evidence: md5("G") = dfcf28d0734569a6a693bc8194de62bf (VERIFIED)

## 44 — latexrender image 9/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/070e4d8c4a92fe6928e41b319e6b7f3b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 10"/>
```
NEW:
```
\(BEZ\)
```
Evidence: md5("BEZ") = 070e4d8c4a92fe6928e41b319e6b7f3b (VERIFIED)

## 44 — latexrender image 10/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 11"/>
```
NEW:
```
\(M\)
```
Evidence: md5("M") = 69691c7bdcc3ce6d5d8a1361f22d04ac (VERIFIED)

## 44 — latexrender image 11/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/546a9a80eb981c7f0aabcaeb34d9514e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 12"/>
```
NEW:
```
\(AZ\)
```
Evidence: md5("AZ") = 546a9a80eb981c7f0aabcaeb34d9514e (VERIFIED)

## 44 — latexrender image 12/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/29aeffa4d5aa21d25d7196db3728f72c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 13"/>
```
NEW:
```
\(GMC\)
```
Evidence: md5("GMC") = 29aeffa4d5aa21d25d7196db3728f72c (VERIFIED)

## 44 — latexrender image 13/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f713655a6ee74e6f472aa86feecfba62.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 14"/>
```
NEW:
```
\(a,b,c\)
```
Evidence: md5("\displaystyle{a,b,c}") = f713655a6ee74e6f472aa86feecfba62 (VERIFIED)

## 44 — latexrender image 14/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5be80d2e8a2916c50347607e56b4a456.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 15"/>
```
NEW:
```
\(a+b+c=3\)
```
Evidence: md5("\displaystyle{a + b + c = 3}") = 5be80d2e8a2916c50347607e56b4a456 (VERIFIED)

## 44 — latexrender image 15/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0f7ac9c677f4eceda1b829452a69a03e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 16"/>
```
NEW:
```
\[ab^2+bc^2+ca^2+abc\leq 4.\]
```
Evidence: READ from downloaded image /tmp/claude-0/s/436192197584/mo7i/lx/44_0f7ac9c677f4eceda1b829452a69a03e.png (md5 not matched with tried spacing variants)

## 44 — latexrender image 16/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dc45698f1e371c4ea8bf281bd847d2c2.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 17"/>
```
NEW:
```
\(x,n\)
```
Evidence: md5("x,n") = dc45698f1e371c4ea8bf281bd847d2c2 (VERIFIED)

## 44 — latexrender image 17/17 → math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb5bde3a316017fa1694bd80fbfcea67.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» [2] - Εικόνα 18"/>
```
NEW:
```
\[x^3+3367=2^n.\]
```
Evidence: md5("\displaystyle{x^3+3367=2^n.}") = cb5bde3a316017fa1694bd80fbfcea67 (VERIFIED)

## LX 37
- 78b70da0fb6369f45abaccaaef4cabe9 | x,y,z | VERIFIED
- d71d0f2e7589cb7caa7eafb4ed4fd5b8 | \displaystyle{x+2y+4z\geq 3} | VERIFIED
- 842f0cb43353c473c1e41e02a1629105 | \displaystyle{y-3x+2z\geq 5.} | VERIFIED
- aa68ad99be071659bd37da55c7349840 | \displaystyle{y-x+2z\geq 3.} | VERIFIED
- 34d18f441c63f255c99e85f3d7d0fbf4 | 2017 \times 2017 | VERIFIED
- 4f81b1d964419548f01ca35bbaeeda75 | 4035 | VERIFIED
- 6f477c185aa844eb54d7fb16d1210f5a | A B C D E F | VERIFIED
- b23516accda5c790ec881fd14ef983d4 | \angle A+\angle C+\angle E=\angle B+\angle D+\angle F. | READ
- 9d5ed678fe57bcca610140957afab571 | B | VERIFIED
- 8c5d4667ac6b54778b9c36324176dce2 | \{1,2,3,\dots,2016\} | VERIFIED

## LX 39
- d3b2045b6c83415e8b72e9a15d2ce0f6 | (u,v,w) | VERIFIED
- 5117834512af165aed1d2bf07fe916eb | u+v+w=38 | VERIFIED
- 54300311b0ad17ab44fe4367d1d10527 | uvw=2002 | VERIFIED
- 4f824c3b5a9fc7556f7d65e6bbdbe5ef | 0\leq u\leq 11 | VERIFIED
- 7d0366852118d2fc9a781aac21bef3a5 | w\geq 14 | VERIFIED
- 902fbdd2b1df0c4f70b4a5d23525e932 | ABC | VERIFIED
- f623e75af30e62bbd73d6df5b50bb7b5 | D | VERIFIED
- b86fc6b051f63d73de262d4c34e3a0a9 | AB | VERIFIED
- 3a3ea00cfc35332cedf6e5e9a32e94da | E | VERIFIED
- 4144e097d2fa7a491cec2a7a4322f2bc | AC | VERIFIED
- 3a52f3c22ed6fcde5bf696a6c02c9e73 | DE | VERIFIED
- f85b7b377112c272bc87f3e73f10508d | BC | VERIFIED
- e1c3f69b65e9627736ba49507d9c2627 | 8DE\leq AB+BC+CA. | READ
- 43163322aa885ad7bdadc48d3feaad3d | a_1,a_2,\dots,a_{2016} | VERIFIED
- e3f3b5ef91cacba17ddd638d0b69c8e8 | 1,2,\dots,2016 | VERIFIED
- 82cc5477997fbe5d97cf17174d5c61f8 | |a_1-1|=|a_2-2|=\cdots=|a_{2016}-2016|. | READ
- 5dbc98dcc983a70728bd082d1a47546e | S | VERIFIED
- b9ece18c950afbfa6b0fdbfa4ff731d3 | T | VERIFIED
- c8758b517083196f05ac29810b924aca | 2011 | VERIFIED

## LX 44
- a44c56c8177e32d3613988f4dba7962e | a,b,c | VERIFIED
- 12dd1f249a07441481eb07bfa2727508 | \frac{a-b}{1+ab}+\frac{b-c}{1+bc}+\frac{c-a}{1+ca} | READ
- 902fbdd2b1df0c4f70b4a5d23525e932 | ABC | VERIFIED
- 5035aa27301e0900984f3bbcb4536eb6 | E , Z | VERIFIED
- 378cd3c3ce6bc0f231dd41f94e2e3a9c | AB , BC | VERIFIED
- 66d2c90e9db49024ccb64d333ea43390 | EZ | VERIFIED
- 4144e097d2fa7a491cec2a7a4322f2bc | AC | VERIFIED
- dfcf28d0734569a6a693bc8194de62bf | G | VERIFIED
- 070e4d8c4a92fe6928e41b319e6b7f3b | BEZ | VERIFIED
- 69691c7bdcc3ce6d5d8a1361f22d04ac | M | VERIFIED
- 546a9a80eb981c7f0aabcaeb34d9514e | AZ | VERIFIED
- 29aeffa4d5aa21d25d7196db3728f72c | GMC | VERIFIED
- f713655a6ee74e6f472aa86feecfba62 | \displaystyle{a,b,c} | VERIFIED
- 5be80d2e8a2916c50347607e56b4a456 | \displaystyle{a + b + c = 3} | VERIFIED
- 0f7ac9c677f4eceda1b829452a69a03e | ab^2+bc^2+ca^2+abc\leq 4. | READ
- dc45698f1e371c4ea8bf281bd847d2c2 | x,n | VERIFIED
- cb5bde3a316017fa1694bd80fbfcea67 | \displaystyle{x^3+3367=2^n.} | VERIFIED


## UNVERIFIED
- 35 (Issue 475, prism): «uniform triangular prism … β the angle between planes (A'B'C') and (ACC'A') … cot²α−cot²β=1/3» is false as transcribed. In a right prism the base plane (A'B'C') is perpendicular to the lateral face (ACC'A'), so β=90° and cot β=0, while mo7CD_35.py gives cot²α−cot²β = 0.667, 1.667, 5.667 for heights 0.5, 1, 2 (cot²α = 1/3+4h²/3). The first claim α<60° is true. The intended plane for β is unknown, so no fix is proposed.
- 35: the AI-written English editorial notes («Note: The endpoints … not explicitly stated», «Several points and incidences are missing», «\(x\) is undefined», «The term \(a_n\) … is undefined», «The roles of \(D,E\) … ambiguous», «The equality sign is absent», «The \(x^n\) factor lacks an index», «introduces the moving point as \(O\)», «calls this triangle \(OBC\)») flag statements that are incomplete as transcribed (10 of the 144). The original Vietnamese issues were not available, so they cannot be corrected. Likely intended readings, NOT verified: f(a)+f(d)=f(b)+f(c); ⌊a_2n⌋ in the lower bound; x_n in the limit. Consider removing these 10 problems or the whole problem numbering.
- 35 (Issue 484): «For positive integer \(n\), prove ln((n+1)/2) < 1/2+…+1/n < log₂((n+1)/2)» is an equality 0=0=0 at n=1 (mo7CD_35.py: n=1 False, n≥2 True). It needs n≥2, but the source wording was not checked.
- 35 (Issue 480): «2a_{n+1}a_n−3 fourth power»: the only n<60 is n=3 (2·1·2−3=1). Consistent, no change.
- 37 Θέμα 2: the figure of the three tile types is hot-linked from https://www.mathematica.gr/forum/download/file.php?id=66910, which answers 302 to a Cloudflare challenge (cfm-edge). It probably does not show for visitors, and the problem cannot be read without it. It was not downloaded. Suggest re-uploading the figure to Blogger.
- 34: «40η BMO 2023 / 27η JBMO 2023»: the numbering was not verified (Wikipedia answered 429). The results are only in the Drive PDF «Apotelesmata.pdf» (200).
- 28: the excerpt (in English, first person, copied from cantorsparadise.com) was not checked against the article (403 Cloudflare). «4 and a half hours for 3 questions» was not verified (Wikipedia 429).
- 46, 47: every irmo.ie URL, the home page included, gives 403 CloudFront "Request blocked". This is a bot block and the links are not proven dead.
- 49: imo2023.jp resets the connection (TLS reset). Wayback has a 200 snapshot from 2026-08-11, so it is not proven dead.

## DEAD 48
The only content is the cover image linking to http://www.salvemini.na.it/om/docs/engel.pdf. curl -L → 404 (https://www.salvemini.na.it/om/docs/engel.pdf, text/html). The Wayback availability API lists a snapshot (http://web.archive.org/web/20240221075209/http://www.salvemini.na.it/om/docs/engel.pdf, status 200), but downloading it here was "Blocked by egress policy", so there is no verified live copy. If someone confirms that snapshot in a browser, the anchor could point there instead of drafting. (mo2#27, the Engel biography, has no PDF link and is not a DUP.)

## DUP 17 45
Same Drive file 1UDv37AfMpQeZsR6cBViF3HTySwV83-j1 (IMO2017SL.pdf, 200). KEEP 45 (2023-02-23), DELETE 17 (2023-04-30). #45 embeds the PDF viewer (iframe) with the «Άνοιγμα του αρχείου» button, like all the other shortlist posts, and has «(pdf)» in its title. #17 is only a cover image linking to /view, with the English caption «Click on the image.». (Its label «Βιβλία» can be added to #45.)

## DUP 36 mo6#31
mo6 id 784740465018213505 (2023-11-24, current title «ΒΙΒΛΙΟ: The IMO Compendium (1959 – 2004)») links the identical https://nagyzoli.web.elte.hu/compendium.pdf (200 application/pdf) with a cover image. KEEP 36 (2023-03-09), DELETE mo6#31. The content is equivalent (cover image + link). #36 has the Greek caption «Κάντε κλικ στην εικόνα.» and the book's full correct subtitle. mo6#31 has the English «Click on the image.», and its original title was wrong ("IMO Mathematical Olympiads Compendium (1988 – 2004)"; corrected in mo6).

Checked, NOT DUP:
- the shortlist posts #25–27, #29–33, #38, #41: their Drive IDs appear nowhere else in any batch (ta7#3 is a single IMO SL 2019 N2 image; mo1/mo4/mo2 have other years).
- #28: ta9 2772874360224519542 is Campbell's PDF solution, and ta6/ta7/lt1 are Greek solutions; different texts.
- #46 vs sy6 6219384036176000548 (IrMO notes on Discrete Mathematics, different PDFs) and the g* geometry notes.
- #47 (irmo.ie/irmo.pdf, 1988–2014) vs mo1#7 / mo6 / mo3 (Dukes' compendium on maths.ucd.ie / Drive): different file. It may be an older edition, but that could not be compared (403).
- #49 (website link) vs #3 (problems).
- #42 (official results) vs #37/#39/#44 (practice tests).
- #48 vs mo2#27 (biography).
- #35: "Mathematics and Youth" issues 475–486 appear only here (lt1 has 379–390).
- #40 vs #43: different problems.

## TITLE 34: Αποτελέσματα επιλογής για την 40η Βαλκανική Μαθηματική Ολυμπιάδα (BMO 2023) και την 27η JBMO 2023
(was 142 chars; now 97; «jBMO» → «JBMO»)
## TITLE 36: The IMO Compendium: Problems Suggested for the International Mathematical Olympiads (1959–2004)
(was 112 chars; now 95)
## TITLE 42: ΑΠΟΤΕΛΕΣΜΑΤΑ - ΘΕΜΑΤΑ & ΛΥΣΕΙΣ 40ης ΕΘΝΙΚΗΣ ΜΑΘΗΜΑΤΙΚΗΣ ΟΛΥΜΠΙΑΔΑΣ «Ο ΑΡΧΙΜΗΔΗΣ» 18/2/2023
(Latin O → Greek Ο)
## TITLE 48: ΒΙΒΛΙΟ: Problem-Solving Strategies (pdf)
(author name «Arthur Engel» removed; moot if DEAD)
(#28 title is in English; no author name. The other titles are ≤100 chars with no leading single Latin letter.)

## IMG2TEX
- 40: Όλοι οι θετικοί ακέραιοι γράφονται σε επτά στήλες A, B, C, D, E, F, G κατά σειρές: \(1,2,\dots,7\) στην πρώτη σειρά, \(8,\dots,14\) στη δεύτερη, \(15,\dots,19,\dots\) στην τρίτη κ.ο.κ. Κάτω από ποια στήλη/γράμμα θα εμφανιστεί το \(1000\); (Απάντηση: \(1000=7\cdot142+6\), άρα στη στήλη F.)
- 43: Ολόκληρη η εξωτερική επιφάνεια (μαζί με τη βάση) ενός ξύλινου κύβου ακμής 4 ιντσών βάφτηκε μωβ και στη συνέχεια ο κύβος κόπηκε σε κυβάκια ακμής 1 ίντσας. Πόσα κυβάκια δεν έχουν μωβ μπογιά σε καμία έδρα; (Απάντηση: \((4-2)^3=8\).)

## IMG
- 40: the image text reads «arranged in columns as shown at below» (stray «at»). Cosmetic, inside the image; the maths is correct (1000 mod 7 = 6 → F).

## DESC
- 25: Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2012 και τις λύσεις τους, σε αρχείο pdf.
- 26: Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2011 και τις λύσεις τους, σε αρχείο pdf.
- 27: Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2010 και τις λύσεις τους, σε αρχείο pdf.
- 28: Απόσπασμα άρθρου που λύνει το περίφημο Πρόβλημα 6 της IMO 1988 μόνο με άλγεβρα λυκείου, με σύνδεσμο προς το πλήρες κείμενο.
- 29: Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2009 και τις λύσεις τους, σε αρχείο pdf.
- 30: Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2008 και τις λύσεις τους, σε αρχείο pdf.
- 31: Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2007 και τις λύσεις τους, σε αρχείο pdf.
- 32: Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2006 και τις λύσεις τους, σε αρχείο pdf.
- 33: Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2005 και τις λύσεις τους, σε αρχείο pdf.
- 34: Τα αποτελέσματα επιλογής των μαθητών της Ελλάδας για τη Βαλκανική Μαθηματική Ολυμπιάδα 2023 και τη Βαλκανική Ολυμπιάδα Νέων 2023, σε pdf.
- 35: Συλλογή 144 προβλημάτων από τα τεύχη 475–486 του περιοδικού Mathematics and Youth, σε Άλγεβρα, Γεωμετρία, Θεωρία Αριθμών, Ανάλυση και Συνδυαστική.
- 36: Σύνδεσμος προς το βιβλίο The IMO Compendium με τα προτεινόμενα προβλήματα των Διεθνών Μαθηματικών Ολυμπιάδων 1959–2004.
- 37: Έκτο τεστ εξάσκησης για τον «Αρχιμήδη», με τέσσερα θέματα: ανισότητες, κάλυψη τετραγώνου, εξάγωνο και υποσύνολα με άθροισμα πολλαπλάσιο του 2017.
- 38: Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2001 και τις λύσεις τους, σε αρχείο pdf.
- 39: Πέμπτο τεστ εξάσκησης για τον «Αρχιμήδη», με σύστημα εξισώσεων, γεωμετρική ανισότητα, μεταθέσεις και πρόβλημα αθροισμάτων σε σύνολο ακεραίων.
- 40: Πρόβλημα της εβδομάδας του MOEMS: σε ποια στήλη εμφανίζεται ο αριθμός 1000 όταν οι φυσικοί γράφονται σε επτά στήλες.
- 41: Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 1995 και τις λύσεις τους, σε σαρωμένο αρχείο pdf.
- 42: Αποτελέσματα, θέματα και λύσεις της 40ής Εθνικής Μαθηματικής Ολυμπιάδας «Ο Αρχιμήδης» (18/2/2023) για Γυμνάσιο και Λύκειο, σε pdf.
- 43: Πρόβλημα της εβδομάδας του MOEMS: πόσα από τα κυβάκια ενός βαμμένου κύβου 4×4×4 δεν έχουν καθόλου μπογιά.
- 44: Δεύτερο τεστ εξάσκησης για τον «Αρχιμήδη», με αλγεβρική παράσταση, ισόπλευρο τρίγωνο, ανισότητα και την εξίσωση x³+3367=2ⁿ.
- 45: Το επίσημο φυλλάδιο με τα προτεινόμενα προβλήματα (Shortlist) της IMO 2017 και τις λύσεις τους, σε αρχείο pdf.
- 46: Σημειώσεις της Ιρλανδικής Μαθηματικής Ολυμπιάδας για ανισότητες: τριγωνομετρικές ταυτότητες, γεωμετρικές και αλγεβρικές ανισότητες.
- 47: Συλλογή με τα προβλήματα της Ιρλανδικής Μαθηματικής Ολυμπιάδας (IrMO) από το 1988 έως το 2014, σε αρχείο pdf.
- 48: Σύνδεσμος προς το βιβλίο Problem-Solving Strategies με στρατηγικές επίλυσης προβλημάτων για μαθηματικούς διαγωνισμούς, σε pdf.
- 49: Σύνδεσμος προς την επίσημη ιστοσελίδα της 64ης Διεθνούς Μαθηματικής Ολυμπιάδας, που έγινε στις 2–13 Ιουλίου 2023.

