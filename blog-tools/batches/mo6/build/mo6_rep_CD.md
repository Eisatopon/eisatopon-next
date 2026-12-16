Verified for posts 25–49 (batch mo6, group CD): all text/HTML read from the JSON 'content'; mixed-script words and AI artifacts scanned with python (mo6CD_scan.py, mo6CD_scan2.py; no contentReference/oaicite/chatgpt/nnn found); every OLD below checked with content.count(OLD)==1 (mo6CD_write.py). Links checked with curl -L -A "eisatopon-image-research/1.0" (Drive, box.com, AoPS, awesomemath, HKUST Excalibur PDFs, math.aau.at, mimuw.edu.pl, yufeizhao.com, egmo sites, ma8imatikos.gr images). Facts checked against Wikipedia raw wikitext (List_of_International_Mathematical_Olympiads, International_Mathematical_Olympiad, European_Girls'_Mathematical_Olympiad). Practice tests #34, #35, #36, #39: every latexrender formula transcribed; 59 of the 72 (per-post distinct) formulas VERIFIED by md5 of the TeX source (brute force + spacing variants, mo6CD_bf.py, mo6CD_try.py, mo6CD_sp.py), the rest READ from the downloaded PNGs; problem statements checked numerically where feasible: #34 T4 (D is midpoint of KL, mo6CD_34geo.py, error ~1e-15), #39 T4 (DE = AC+BC, mo6CD_39geo.py, 5 random configurations), #39 T2 (min b = 21 with a=123: 225, 81, 144), #39 T3 (90 colourings), #36 T4 (inequality, min ≈ 0 at a=b=1 over 2·10^5 samples), #36 T3 (∠ADB = 10°), #35 T2 (pairs (2,3), (6,15)), #35 T4 (AE ∥ MN under BD ⊥ CF and concurrency, mo6CD_35geo2.py, error ~1e-16); no errors in the statements found. #41 answer computed (72°). The posts contain statements only (no solutions), so nothing else to correct mathematically.

## 26 — English typo (were be able)
OLD:
```
so that they were be able to give
```
NEW:
```
so that they would be able to give
```
Evidence: Grammar: "were be able" is ungrammatical; the same sentence is repeated in #22 (same typo).

## 36 — Typo οποιονδήποτε → οποιωνδήποτε
OLD:
```
οποιονδήποτε τριών
```
NEW:
```
οποιωνδήποτε τριών
```
Evidence: Spelling: genitive plural of «οποιοσδήποτε» is «οποιωνδήποτε».

## 36 — Latin letters in «To»
OLD:
```
To σημείο
```
NEW:
```
Το σημείο
```
Evidence: "To" is Latin T+o (U+0054 U+006F); scan script mo6CD_scan2.py.

## 37 — Latin K in «Kάντε»
OLD:
```
Kάντε κλικ
```
NEW:
```
Κάντε κλικ
```
Evidence: Mixed-script word found by mo6CD_scan.py: 'Kάντε' (Latin K U+004B).

## 41 — Double period
OLD:
```
σχήμα..
```
NEW:
```
σχήμα.
```
Evidence: Typo.

## 41 — Options: degree sign inside math and mixed Latin/Greek labels
OLD:
```
(a) $60◦$&nbsp; &nbsp; &nbsp;(b) $72◦$&nbsp; &nbsp; &nbsp;(c) $75◦$&nbsp; &nbsp; &nbsp;(d) $80◦$&nbsp; &nbsp; &nbsp;(ε) Άλλη απάντηση
```
NEW:
```
(α) $60^\circ$&nbsp; &nbsp; &nbsp;(β) $72^\circ$&nbsp; &nbsp; &nbsp;(γ) $75^\circ$&nbsp; &nbsp; &nbsp;(δ) $80^\circ$&nbsp; &nbsp; &nbsp;(ε) Άλλη απάντηση
```
Evidence: The math contains U+25E6 (white bullet "◦"), not a degree sign (mo6CD_m41.py); labels mixed Latin (a)-(d) with Greek (ε). Answer check (mo6CD_zig.py/mo6CD_zig2.py, segments at angle α from A, reflecting on the diameter): contact x-coordinates for α=72°: [-0.618, 0.0, 0.618, 1.0] i.e. exactly 4 touches then B; α=60° gives 2 touches, 75° gives 5, 80° gives 6. So the intended answer (β) 72° is among the options (post gives no answer; general α=90°·n/(n+1)).

## 44 — Gender agreement (Η ΙΜΟ … ο μεγαλύτερος)
OLD:
```
Η ΙΜΟ είναι ο μεγαλύτερος και ο πιο διάσημος από όλες τις διεθνείς ολυμπιάδες
```
NEW:
```
Η ΙΜΟ είναι η μεγαλύτερη και η πιο διάσημη από όλες τις διεθνείς ολυμπιάδες
```
Evidence: Grammar: «η ΙΜΟ/η ολυμπιάδα» is feminine.

## 44 — «φετινή» is wrong in a post dated 2023-07-26 (event is 2024)
OLD:
```
Η φετινή Ολυμπιάδα έπρεπε
```
NEW:
```
Η Ολυμπιάδα του 2024 έπρεπε
```
Evidence: Wikipedia List_of_International_Mathematical_Olympiads: "The originally determined location for hosting the 2024 IMO was [[Ukraine]]. ... the location was changed to Bath"; post published 2023-07-26, so «φετινή» (= 2023, Chiba) is misleading (literal translation of the site's "This year's event").

## 46 — Latin O in caption
OLD:
```
<i>O Γιώργος
```
NEW:
```
<i>Ο Γιώργος
```
Evidence: Latin capital O (U+004F) before Greek word (mo6CD_scan2.py).

## 46 — Agreement «Εύφημο Μνεία»
OLD:
```
1 Εύφημο Μνεία
```
NEW:
```
1 Εύφημη Μνεία
```
Evidence: Grammar: «η εύφημη μνεία» (the same post earlier writes «μία εύφημη μνεία»).

## 49 — Lost superscript a^n (link text)
OLD:
```
>an ± 1</a>
```
NEW:
```
><em>a<sup>n</sup></em> ± 1</a>
```
Evidence: Source page https://yufeizhao.com/olympiad/ (curl): `<a href="exponent_lifting.pdf"><em>a<sup>n</sup></em> ± 1</a>`.

## 49 — Lost superscript a^n (description)
OLD:
```
of the form an ± 1 and
```
NEW:
```
of the form <em>a<sup>n</sup></em> ± 1 and
```
Evidence: Source page: "Working with expression of the form <em>a<sup>n</sup></em> ± 1 and the exponent lifting lemma."

## 49 — Typo occuring
OLD:
```
commonly occuring configurations
```
NEW:
```
commonly occurring configurations
```
Evidence: Spelling (typo is inherited from the source page).

## 40 — Dead "home page" link
OLD:
```
 (<a href="https://egmo2020.nl/">home page</a>)
```
NEW:
```

```
Evidence: curl -L: egmo2020.nl → "SSL: no alternative certificate subject name matches target host name" (http: "Could not resolve host"); egmo2018.org → 503; egmo2017.ch → 500. The official list https://www.egmo.org/egmos/ (curl) shows no home page for 2017 and 2020. (Moot if #40 is deleted as DUP.)

## 40 — Dead "home page" link
OLD:
```
 (<a href="http://www.egmo2018.org/">home page</a>)
```
NEW:
```

```
Evidence: curl -L: egmo2020.nl → "SSL: no alternative certificate subject name matches target host name" (http: "Could not resolve host"); egmo2018.org → 503; egmo2017.ch → 500. The official list https://www.egmo.org/egmos/ (curl) shows no home page for 2017 and 2020. (Moot if #40 is deleted as DUP.)

## 40 — Dead "home page" link
OLD:
```
 (<a href="https://www.egmo2017.ch/">home page</a>)
```
NEW:
```

```
Evidence: curl -L: egmo2020.nl → "SSL: no alternative certificate subject name matches target host name" (http: "Could not resolve host"); egmo2018.org → 503; egmo2017.ch → 500. The official list https://www.egmo.org/egmos/ (curl) shows no home page for 2017 and 2020. (Moot if #40 is deleted as DUP.)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/de0ec0360350a2f3e4345a1c20bb7208.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\[\begin{cases} a^2=b^3+c^3,\\ a^3=b^2+c^2 \end{cases}\]
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9f61d20e1fd10a3dafbe79d8695a9db8.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(\{1,2,\ldots,2015\}\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e182ebbc166d73366e7986813a7fc5f1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(AD\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f5d469c12fc75b25deda28687c5dc241.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(\vartriangle ABC\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9582c5b28916a1b0b24404097d4d664d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\((O)\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(E\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f0412e3c4f9232cfc64f498344ee0749.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(A\)-
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f5d469c12fc75b25deda28687c5dc241.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(\vartriangle ABC\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9582c5b28916a1b0b24404097d4d664d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\((O)\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d3ac810121de7f4b9988b28c1761ae0b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(E\ne A\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/062ab5655ac235c0cce99023ac00b4c4.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(\vartriangle EDB,\vartriangle EDC\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1c82f1f08f1e0404dda6a37e41292e65.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(AB, AC\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c22089599905924377b2bfb51176c237.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(K, L\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/669ae11d69ca2780089607519565a01d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(K\ne B\) και \(L\ne C\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(D\)
```
Evidence: see ## LX 34 (md5 of TeX source)

## 34 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7e9293e90055a83d4943872232ff638f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 33ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(KL\).
```
Evidence: see ## LX 34 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a886218e38f1e1b8be1caa0ba288de26.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ"/>
```
NEW:
```
\(80\%\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0bca02d3ae9f1660cd4ae674390e0eac.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(80\%\).
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a886218e38f1e1b8be1caa0ba288de26.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(80\%\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8f1f56c08f93a3a0589a20b64ef42462.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\((a, b)\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/84c8be233e636883340aeedab8dfca65.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\[a+b+(a,b)^2=[a,b]=2\cdot[a-1,b].\]
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c060cd5b5212e57203d7f84cd85e3a4d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(\mathbb{R}\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3addd305a3a15d8c325379d79b8141f3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\[\begin{cases} 1+x^4\le 2(y-z)^2\\ 1+y^4\le 2(z-x)^2\\ 1+z^4\le 2(x-y)^2 \end{cases}\]
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f186217753c37b9b9f958d906208506e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(O\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/559c983930535af2d9e30c498faadbb0.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(A, B, C, D, E, F\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7cd17479056db5fe0b80f33f3d08e8da.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(BD\perp CF\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e741a287fa9a5b9d3982dc47c8d04449.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(CF, BE, AD\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(M\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9d5ed678fe57bcca610140957afab571.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(B\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(AC\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8d9c307cb7f3c4a32822a51922d1ceaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(N\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(D\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7a86131338bf955e0a56311f264aa6aa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(CE\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 35 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a6c9902f519bac60f98f779e79b5d118.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 28ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(AE\parallel MN\)
```
Evidence: see ## LX 35 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="text-align: justify;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ba9bf43ad118aadf5af90daf8adbe32e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ"/>
```
NEW:
```
\(a, b, c, d\)
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="text-align: center;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/53c114d0470efae975eb5432161c8e17.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(ab+cd\)
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(n\)
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/36cb6ed5283e452800c275dd6934aecc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(n\).
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(ABC\)
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/844f571006f4cfc1d4f8432afba26bdc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(\angle ABC=60^{\circ}\)
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8cd9b806a78b590a8b04bb665efd3921.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(\angle ACB=40^{\circ}\).
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(D\)
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1386a33c8084d2507f95822d41bc77e1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(BC\),
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b89e5a133abfb103cd888ed2cad06dc5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(C\),
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e2e947302065492186ace94a7e948673.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\[CD=AB+BC+AC.\]
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5362a389f85f50ddeb892c2725df999a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(\angle ADB\).
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/240e4e1c806a28aee1a5722bcdab4743.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\[a^2b^2(a^2+b^2-2)\geq (a+b)(ab-1),\]
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0cc175b9c0f1b6a831c399e269772661.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(a\)
```
Evidence: see ## LX 36 (md5 of TeX source)

## 36 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2dd7ce2d41fb3bc94a98a058ea9f3832.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 23ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(b\).
```
Evidence: see ## LX 36 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b8bdcc2fe32f52e7d765d3cfb3eb4e32.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ"/>
```
NEW:
```
\(x_1, x_2, \ldots, x_9\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3bebf1dad4d879d7ecc3e8cf67c52f09.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\[x_1^2+x_2^2+\cdots+x_9^2\geq 25.\]
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a85803f14639bef7f4539bad631d088c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(5\).
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0cc175b9c0f1b6a831c399e269772661.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(a\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/92eb5ffee6ae2fec3ad71c777531578f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(b\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f8d51bdbf91b39ae6401e0408c58ee2f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(2a-b\), \(a-2b\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4cc0d03c7d577c8204d58d152375ddc9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(a+b\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2dd7ce2d41fb3bc94a98a058ea9f3832.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(b\).
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a90d73338b85d85b864d2b3471cd0415.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(4\times 4\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(ABC\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(P\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f0415ca02045739d081cc5b5c7871afb.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(M_B\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6f499f8236475df8cbc8f22adb5754ce.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(M_A\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a65e5fea37e3c3b57087a180ec6f345c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(k_B\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/19d7691f6d9fc1dd503107094b60ab00.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(k_A\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/036578329f4509e4a7be59eb39666009.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(ACP\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0024e209ac2b8d474985178d04afac1f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(BCP\),
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4b5b9eab089a2e0ff9b286f012e61feb.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(ABC\).
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2625c1aafff46c2758d6559a95227c48.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\(A, P\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6f499f8236475df8cbc8f22adb5754ce.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\(M_A\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d462c7e3cd28911427ef47ecc3236df7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 22"/>
```
NEW:
```
\(B, P\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c9ceb0cf0c03bdf9c315f96bda82dcae.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 23"/>
```
NEW:
```
\(M_B\).
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 24"/>
```
NEW:
```
\(P\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 25"/>
```
NEW:
```
\(AB\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/19d7691f6d9fc1dd503107094b60ab00.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 26"/>
```
NEW:
```
\(k_A\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a65e5fea37e3c3b57087a180ec6f345c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 27"/>
```
NEW:
```
\(k_B\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 28"/>
```
NEW:
```
\(D\)
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/81abe48fe82cf2c47dd5fb144f189659.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 29"/>
```
NEW:
```
\(E\),
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4fde301ef1b1f2b34bf0d6fd4c35e81e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 30"/>
```
NEW:
```
\(D, E\ne P\).
```
Evidence: see ## LX 39 (md5 of TeX source)

## 39 — latexrender image → inline math
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/10012516ca4a8c80edb8727277a15439.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 6ο ΤΕΣΤ - Εικόνα 31"/>
```
NEW:
```
\(DE=AC+BC\).
```
Evidence: see ## LX 39 (md5 of TeX source)

## IMG2TEX
- 34: ΘΕΜΑ 1ο — Να λυθεί η εξίσωση \( |x|-|x+2|+|x+4|-|x+6|+\ldots-|x+998|=|x+1|-|x+3|+|x+5|-|x+7|+\ldots-|x+999| \). (The equation is split over the two Blogger images 34_00 and 34_01; the third Blogger image 34_02 is the decorative «ΤΕΣΤ εξάσκησης» banner, as are 35_03, 36_02, 39_03.)

## DEAD 43
The only content is the embedded Drive file 1_s__kbCoe2H4GpAeIPrQp3tVuOdS4g1S. curl -L of /view returns HTTP 401 with the page text "Sign in to your Google Account — You must sign in to access this content", while public files in the same batch (e.g. #45 15N-ZqOZKohuhv6pZIQu38O-msNR_vNnm → 200, title "2023_hel.pdf - Google Drive"; #28 → 200 "Czech Polish Slovak Mathematical Match.pdf") open normally. The file is private, so the post has no usable content.

## DUP 22 26
Same official IMO 2024 website text (About IMO2024 / Contestant site / About the competition, identical sentences incl. the typo "were be able"). KEEP 22 (2023-12-06), DELETE 26 (2023-12-04): #22 contains all of #26's text plus the deadline/programme dates, the IMO 2024 Key Deadlines list and the Draft Programme; #26 only adds two Bath photos and a link to imo2024.uk (the link could be moved into #22). (#44 is a short Greek translation of the first paragraph with a link, and #24 a tweet embed: topic overlap only, not DUP.)

## DUP 40 mo3#27
mo3#27 (id 4763788773195228464, 2024-11-25, "Past and future European Girls’ Mathematical Olympiads (EGMO)") is the same list from egmo.org. KEEP mo3#27, DELETE 40 (2023-08-19): mo3#27 is more complete and current (adds EGMO 2026, home-page links for 2024/2025, Türkiye) while #40 stops at 2025 and has three dead home-page links (egmo2020.nl, egmo2018.org, egmo2017.ch).

## DUP 32 mo1#7 / mo3#26
#32 (2023-11-11, "1988 – 2023"), mo3#26 (id 2909624533678283795, 2024-11-27, "1988 – 2024") and mo1#7 (id 1694218955280780131, 2026-09-25) all point to the same Irish Maths Olympiad Compendium of Mark Dukes; #32 and mo3#26 link the identical URL https://maths.ucd.ie/~dukes/Irish_Maths_Olympiad_Compendium.pdf with only "Κάντε κλικ στην εικόνα". KEEP mo1#7 (full description, working Drive file → 200), DELETE 32 (bare image link, outdated year range in title); mo3#26 is likewise a weaker duplicate of mo1#7.

Checked, NOT DUP: #27 (full Excalibur issue table) vs #9 (one Olympiad-Corner image) and vs mo1 6660128122331222086 (Greek description with one link to the index page) — topic overlap; #31 (IMO Compendium) vs mo5 2624720104226806462 / mo1 IMO problem bank — different books/resources; #45 (IMO 2023 problems) vs mo4 2215197602240885734 (IMO 2023 Shortlist) — different documents; #25 vs mo4 INMO 1986–2024 — different book; #29 (Chinese 1993–2001) vs mo1 (1981–1993) — different volume; #28 vs mo1 Czech and Slovak MO — different contest; #38, #47, #49, #33, #37, #42, #48 — no earlier post with the same content found (title/URL grep over all batches); practice tests 33ο, 28ο, 23ο, 6ο appear only once in all batches (grep «ΤΕΣΤ»).

## TITLE 25: Indian National Mathematics Olympiad with Solved Papers of RMO & INMO 2016-2019 (pdf)
(double space before "(pdf)")
## TITLE 28: Czech - Polish - Slovak Mathematical Match: ALL PROBLEMS 1995 - 2023 (one pdf)
(«ΑLL» starts with Greek Alpha U+0391)
## TITLE 30: Hong Kong National Mathematical Olympiad - Team Selection Test
(trailing space)
## TITLE 31: ΒΙΒΛΙΟ: The IMO Compendium (1959 – 2004)
Evidence: the post's own cover image (31_00) reads "The IMO Compendium — A Collection of Problems Suggested for The International Mathematical Olympiads — 1959 - 2004"; Wikipedia International_Mathematical_Olympiad: "|title=The IMO Compendium: A Collection of Problems Suggested for the International Olympiads, 1959–2004". The current title says "(1988 – 2004)" and an invented name "IMO Mathematical Olympiads Compendium".
## TITLE 37: ΒΙΒΛΙΟ: 103 Trigonometry Problems – From the Training of the USA IMO Team (pdf)
(author names Titu Andreescu, Zuming Feng removed; subtitle from the cover image 37_00)
## TITLE 38: Austrian Mathematical Olympiad (ÖMO): Problems and Solutions (2014 - 2023)
(was 107 chars; now 74)
## TITLE 42: The Creation of Mathematical Olympiad Problems (pdf)
(author name Arthur Engel removed)
## TITLE 44: Στο Ηνωμένο Βασίλειο η 65η Διεθνής Μαθηματική Ολυμπιάδα 2024
(trailing space)
## TITLE 46: Ο Χρυσός Ολυμπιονίκης της 64ης Διεθνούς Μαθηματικής Ολυμπιάδας (2023) γράφει τις εντυπώσεις του
(was 122 chars with author name Γιώργος Τζαχρήστας; now 95)

## NOTE 38 — archive incomplete (not an error, optional additions)
The post lists 2023, 2022, 2021 (only Regional and Final part 1), 2018–2015 and for 2014 only "Beginners' Competition Problems" (it ends there). curl -L on math.aau.at shows that the missing years exist with the same URL scheme: problems/{LWA,GWF,ZWF,BWF}/2019, /2020, /2021 and solutions/{LWA,GWF,ZWF,BWF}/2019, /2020, /2021 all return 200 application/pdf (e.g. problems/LWA/2019 = "50th Austrian Mathematical Olympiad Junior Regional Competition 18th June 2019", problems/BWF/2020 = "51st Austrian Mathematical Olympiad National Competition—Final Round (Day 1)", problems/LWA/2021 = "52nd … Junior Regional Competition 15th June 2021"). For 2014 only problems/LWA/2014 exists (all other 2014 paths → 404), so the 2014 block is as complete as possible. Sample links of the existing list checked: 200 application/pdf.

## NOTE 46 — external images
The four ma8imatikos.gr images are real: image-5.png (PNG 775×1000), image-6.png (PNG 1000×701), 20230712_165335-768x1024.jpg (JPEG 768×1024) → 200; geortz-735x400.png returned an HTML page on the first request and a PNG on the second (intermittent server/bot protection), and the linked full-size geortz.png is a PNG 774×578. External images are the user's responsibility; no action needed. The last one uses http:// (mixed content); an https request to the same path returned an HTML page (same intermittent protection), so no replacement is proposed.

## NOTE links (other)
- #30 AoPS (403 text/plain, 17 bytes) and #33 awesomemath.org PDF (403 "Access to this page is forbidden"; the site home page also returns 403 to curl) are bot blocks, not proven dead.
- #25 app.box.com link alive (file "531357121-Indian-National-Mathematics-Olympiad-by-Rajeev-Manocha.pdf"); #29 scribd, #31 nagyzoli.web.elte.hu/compendium.pdf, #32 maths.ucd.ie, #37, #42 wfnmc.org, #48, HKUST Excalibur PDFs (v1_n1, V18_n1, v22_n4), #47 mimuw.edu.pl pages/PDFs, all 35 links of #49 (yufeizhao.com, sites.google.com/site/imocanada) → 200/206.

## UNVERIFIED
- 46: the facts «Ήρθε 26η στον κόσμο», «112 χώρες με πάνω από 600 διαγωνιζόμενους», «τέταρτο χρονικά Έλληνα Χρυσό Ολυμπιονίκη», «ρεκόρ 35/42» are not in the Wikipedia pages fetched (List_of_International_Mathematical_Olympiads confirms only "64 … Chiba … 2023 || July 2 – July 13"); internally consistent (5 full solutions × 7 = 35), left unchanged.
- 26/22: "It was the home of the famous mathematician Adelard (his translations … introduced the Hindu-Arabic numeral system to Europe)" — quoted site text, not checked.



## LX 34
- de0ec0360350a2f3e4345a1c20bb7208 | \begin{cases} a^2=b^3+c^3,\\ a^3=b^2+c^2 \end{cases} | READ
- 9f61d20e1fd10a3dafbe79d8695a9db8 | \{1,2,...,2015\} | VERIFIED
- e182ebbc166d73366e7986813a7fc5f1 | AD | VERIFIED
- f5d469c12fc75b25deda28687c5dc241 | \vartriangle ABC | VERIFIED
- 9582c5b28916a1b0b24404097d4d664d | \left( O \right) | VERIFIED
- 3a3ea00cfc35332cedf6e5e9a32e94da | E | VERIFIED
- f0412e3c4f9232cfc64f498344ee0749 | A- | VERIFIED
- d3ac810121de7f4b9988b28c1761ae0b | E\ne A | VERIFIED
- 062ab5655ac235c0cce99023ac00b4c4 | \vartriangle EDB,\vartriangle EDC | VERIFIED
- 1c82f1f08f1e0404dda6a37e41292e65 | AB,AC | VERIFIED
- c22089599905924377b2bfb51176c237 | K,L | VERIFIED
- 669ae11d69ca2780089607519565a01d | K\neq B \quad \& \quad L\neq C | READ
- f623e75af30e62bbd73d6df5b50bb7b5 | D | VERIFIED
- 7e9293e90055a83d4943872232ff638f | KL | VERIFIED

## LX 35
- a886218e38f1e1b8be1caa0ba288de26 | 80\% | VERIFIED
- 0bca02d3ae9f1660cd4ae674390e0eac | 80\%. | VERIFIED
- 8f1f56c08f93a3a0589a20b64ef42462 | (a, b) | VERIFIED
- 84c8be233e636883340aeedab8dfca65 | a+b+(a,b)^2=[a,b]=2\cdot [a-1,b]. | READ
- c060cd5b5212e57203d7f84cd85e3a4d | \mathbb{R} | READ
- 3addd305a3a15d8c325379d79b8141f3 | \left\{ \begin{matrix} 1+x^4\le 2(y-z)^2 \\ 1+y^4\le 2(z-x)^2 \\ 1+z^4\le 2(x-y)^2 \end{matrix} \right. | READ
- f186217753c37b9b9f958d906208506e | O | VERIFIED
- 559c983930535af2d9e30c498faadbb0 | A,B,C,D,E,F | READ
- 7cd17479056db5fe0b80f33f3d08e8da | BD\perp CF | READ
- e741a287fa9a5b9d3982dc47c8d04449 | CF,BE,AD | VERIFIED
- 69691c7bdcc3ce6d5d8a1361f22d04ac | M | VERIFIED
- 9d5ed678fe57bcca610140957afab571 | B | VERIFIED
- 4144e097d2fa7a491cec2a7a4322f2bc | AC | VERIFIED
- 8d9c307cb7f3c4a32822a51922d1ceaa | N | VERIFIED
- f623e75af30e62bbd73d6df5b50bb7b5 | D | VERIFIED
- 7a86131338bf955e0a56311f264aa6aa | CE | VERIFIED
- a6c9902f519bac60f98f779e79b5d118 | AE \parallel MN | VERIFIED

## LX 36
- ba9bf43ad118aadf5af90daf8adbe32e | a, b, c, d | VERIFIED
- 53c114d0470efae975eb5432161c8e17 | ab + cd | VERIFIED
- 7b8b965ad4bca0e41ab51de7b31363a1 | n | VERIFIED
- 36cb6ed5283e452800c275dd6934aecc | n. | VERIFIED
- 902fbdd2b1df0c4f70b4a5d23525e932 | ABC | VERIFIED
- 844f571006f4cfc1d4f8432afba26bdc | \angle ABC=60^{\circ} | VERIFIED
- 8cd9b806a78b590a8b04bb665efd3921 | \angle ACB=40^{\circ}. | READ
- f623e75af30e62bbd73d6df5b50bb7b5 | D | VERIFIED
- 1386a33c8084d2507f95822d41bc77e1 | BC, | VERIFIED
- b89e5a133abfb103cd888ed2cad06dc5 | C, | VERIFIED
- e2e947302065492186ace94a7e948673 | CD = AB + BC + AC. | READ
- 5362a389f85f50ddeb892c2725df999a | \angle ADB. | VERIFIED
- 240e4e1c806a28aee1a5722bcdab4743 | a^2b^2(a^2+b^2-2)\geq (a+b)(ab-1), | READ
- 0cc175b9c0f1b6a831c399e269772661 | a | VERIFIED
- 2dd7ce2d41fb3bc94a98a058ea9f3832 | b. | VERIFIED

## LX 39
- b8bdcc2fe32f52e7d765d3cfb3eb4e32 | x_1,x_2,...,x_9 | READ
- 3bebf1dad4d879d7ecc3e8cf67c52f09 | x_1^2+x_2^2+...+x_9^2\geq 25. | READ
- a85803f14639bef7f4539bad631d088c | 5. | VERIFIED
- 0cc175b9c0f1b6a831c399e269772661 | a | VERIFIED
- 92eb5ffee6ae2fec3ad71c777531578f | b | VERIFIED
- f8d51bdbf91b39ae6401e0408c58ee2f | 2a-b,a-2b | READ
- 4cc0d03c7d577c8204d58d152375ddc9 | a + b | VERIFIED
- 2dd7ce2d41fb3bc94a98a058ea9f3832 | b. | VERIFIED
- a90d73338b85d85b864d2b3471cd0415 | 4\times 4 | VERIFIED
- 902fbdd2b1df0c4f70b4a5d23525e932 | ABC | VERIFIED
- 44c29edb103a2872f519ad0c9a0fdaaa | P | VERIFIED
- f0415ca02045739d081cc5b5c7871afb | M_B | VERIFIED
- 6f499f8236475df8cbc8f22adb5754ce | M_A | VERIFIED
- a65e5fea37e3c3b57087a180ec6f345c | k_B | VERIFIED
- 19d7691f6d9fc1dd503107094b60ab00 | k_A | VERIFIED
- 036578329f4509e4a7be59eb39666009 | ACP | VERIFIED
- 0024e209ac2b8d474985178d04afac1f | BCP, | VERIFIED
- 4b5b9eab089a2e0ff9b286f012e61feb | ABC. | VERIFIED
- 2625c1aafff46c2758d6559a95227c48 | A, P | VERIFIED
- d462c7e3cd28911427ef47ecc3236df7 | B,P | VERIFIED
- c9ceb0cf0c03bdf9c315f96bda82dcae | M_B. | VERIFIED
- b86fc6b051f63d73de262d4c34e3a0a9 | AB | VERIFIED
- f623e75af30e62bbd73d6df5b50bb7b5 | D | VERIFIED
- 81abe48fe82cf2c47dd5fb144f189659 | E, | VERIFIED
- 4fde301ef1b1f2b34bf0d6fd4c35e81e | D, E \ne P. | VERIFIED
- 10012516ca4a8c80edb8727277a15439 | DE = AC + BC. | VERIFIED

## DESC
- 25: Σύνδεσμος προς το βιβλίο Indian National Mathematics Olympiad με λυμένα θέματα των διαγωνισμών RMO και INMO των ετών 2016–2019 σε μορφή pdf.
- 26: Παρουσίαση της επίσημης ιστοσελίδας της 65ης Διεθνούς Μαθηματικής Ολυμπιάδας (IMO 2024), με έδρα των διαγωνιζομένων το Πανεπιστήμιο του Bath.
- 27: Πλήρης κατάλογος με συνδέσμους σε όλα τα τεύχη του περιοδικού Mathematical Excalibur του HKUST, από τον τόμο 1 έως τον τόμο 22.
- 28: Ενσωματωμένο pdf με όλα τα προβλήματα του διαγωνισμού Czech-Polish-Slovak Mathematical Match από το 1995 έως το 2023.
- 29: Σύνδεσμος προς το βιβλίο Chinese Mathematics Competitions and Olympiads 1993–2001 με θέματα κινεζικών μαθηματικών διαγωνισμών και Ολυμπιάδων.
- 30: Σύνδεσμος προς τη συλλογή του AoPS με θέματα των διαγωνισμών του Χονγκ Κονγκ, ανάμεσά τους η Εθνική Ολυμπιάδα και τα Team Selection Tests.
- 31: Σύνδεσμος προς το βιβλίο The IMO Compendium με τα προτεινόμενα προβλήματα των Διεθνών Μαθηματικών Ολυμπιάδων των ετών 1959–2004.
- 32: Σύνδεσμος προς το pdf The Irish Mathematical Olympiads Compendium του Mark Dukes με τα θέματα της Ιρλανδικής Μαθηματικής Ολυμπιάδας από το 1988.
- 33: Σύνδεσμος προς το άρθρο Linear Approximation Implies Unique Solution των Titu Andreescu και Marian Tetiva σε μορφή pdf.
- 34: Το 33ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: εξίσωση με απόλυτες τιμές, σύστημα σε ακεραίους, επιλογή αριθμών χωρίς πρώτες διαφορές και γεωμετρία.
- 35: Το 28ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: ποσοστό ευστοχίας 80%, εξίσωση με ΜΚΔ και ΕΚΠ, σύστημα στο ℝ και γεωμετρία σε κύκλο.
- 36: Το 23ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: μη ακέραιοι αριθμοί, χρωματισμός του επιπέδου, γωνία τριγώνου και ανισότητα δύο μεταβλητών.
- 37: Σύνδεσμος προς το βιβλίο 103 Trigonometry Problems, με προβλήματα τριγωνομετρίας από την προετοιμασία της ομάδας των ΗΠΑ για την IMO.
- 38: Σύνδεσμοι προς τα θέματα και τις λύσεις της Αυστριακής Μαθηματικής Ολυμπιάδας για τις φάσεις του διαγωνισμού, από το 2014 έως το 2023.
- 39: Το 6ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: ανισότητα με εννέα αριθμούς, τέλεια τετράγωνα, χρωματισμοί πίνακα 4×4 και γεωμετρία.
- 40: Κατάλογος των διοργανώσεων της Ευρωπαϊκής Μαθηματικής Ολυμπιάδας Κοριτσιών (EGMO) από το 2012 έως το 2025, με πόλεις και ιστοσελίδες.
- 41: Πρόβλημα από τη Μεξικανική Μαθηματική Ολυμπιάδα 2021: μια γραμμή ζιγκ ζαγκ σε ημικύκλιο αγγίζει την περιφέρεια 4 φορές· ζητείται η γωνία α.
- 42: Σύνδεσμος προς το άρθρο του Arthur Engel The Creation of Mathematical Olympiad Problems, για το πώς δημιουργούνται τα προβλήματα των Ολυμπιάδων.
- 43: Ενσωματωμένο αρχείο με τα προβλήματα του τεύχους 4 του 2023 του Mathematical Reflections, σε επίπεδα Junior, Senior, Undergraduate και Olympiad.
- 44: Η 65η Διεθνής Μαθηματική Ολυμπιάδα του 2024 μεταφέρθηκε από την Ουκρανία στο Ηνωμένο Βασίλειο, που έχει ήδη φιλοξενήσει τον διαγωνισμό τρεις φορές.
- 45: Ενσωματωμένο αρχείο pdf με τα θέματα της 64ης Διεθνούς Μαθηματικής Ολυμπιάδας του 2023.
- 46: Ο χρυσός Ολυμπιονίκης Γιώργος Τζαχρήστας περιγράφει την εμπειρία του από την 64η Διεθνή Μαθηματική Ολυμπιάδα στην Τσίμπα της Ιαπωνίας το 2023.
- 47: Αρχείο με τα θέματα των τριών γύρων της Πολωνικής Μαθηματικής Ολυμπιάδας από την 44η (1992/93) έως την 50ή (1998/99), σε αρχεία GIF και PDF.
- 48: Σύνδεσμος προς το βιβλίο 360 Problems for Mathematical Contests των Titu Andreescu και Dorin Andrica σε μορφή pdf.
- 49: Οι σημειώσεις του Yufei Zhao για την προετοιμασία Ολυμπιάδων σε άλγεβρα, συνδυαστική, γεωμετρία και θεωρία αριθμών, μαζί με προτάσεις βιβλίων.
