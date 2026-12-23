# md7 report, group CD (indices 25–49)

Every OLD below was verified with python as an exact substring of the post's JSON "content" with count==1 (md7CD_build.py, 45 fixes). Links checked with curl -L -A "eisatopon-image-research/1.0" (md7CD_linkres.txt). Problems re-solved in md7CD_p27.py, md7CD_p29.py, md7CD_p34_36.py, md7CD_p42_43_45.py, md7CD_p38_39.py, md7CD_p39.py. #38/#39: every mathematica.gr latexrender formula image (32) was transcribed; 27 are md5-VERIFIED against the file name, 5 READ from the image.

## 25 — KöMaL Δεκέμβριος 2013: λάθος σύνδεσμος Physics
OLD:
```
h=20132&amp;t=fiz
```
NEW:
```
h=201312&amp;t=fiz
```
Evidence: curl: h=20132 -> σελίδα με <title>KöMaL</title> χωρίς προβλήματα (12530 bytes)· h=201312&t=fiz -> 200, <title>KöMaL Problems in Physics, December 2013</title>.

## 33 — KöMaL Δεκέμβριος 2012: λάθος σύνδεσμος Physics
OLD:
```
h=20122&amp;t=fiz
```
NEW:
```
h=201212&amp;t=fiz
```
Evidence: curl: h=20122 -> κενή σελίδα <title>KöMaL</title>· h=201212&t=fiz -> 200, <title>KöMaL Problems in Physics, December 2012</title>.

## 29 — «φυσικοί αριθμοί» περιλαμβάνουν το 0
OLD:
```
γινόμενο των έξι μικρότερων φυσικών αριθμών
```
NEW:
```
γινόμενο των έξι μικρότερων θετικών ακεραίων
```
Evidence: Αν το 0 είναι φυσικός (συνήθης ελληνική σύμβαση), το γινόμενο είναι 0 και το πρόβλημα δεν έχει νόημα. el.wikipedia «Φυσικός αριθμός» (raw): «Δεν υπάρχει καθολική συμφωνία για το αν θα συμπεριλαμβάνεται το [[0 (αριθμός)|μηδέν]] στο σύνολο των φυσικών αριθμών». Με 1·2·3·4·5·6=720: md7CD_p29.py -> 1111111110000 (ο μικρότερος αριθμός με ψηφία 0/1 που διαιρείται με 720).

## 30 — ασαφές «με το άθροισμά τους»
OLD:
```
όταν διαιρεθούν με το άθροισμά τους
```
NEW:
```
όταν διαιρεθούν με το άθροισμα των ψηφίων τους
```
Evidence: Ένας διψήφιος δεν έχει «άθροισμα» από μόνος του· η μόνη λογική ανάγνωση είναι n/S(n)=S(n)/3, δηλ. 3n=S(n)^2. md7CD_p29.py -> [27, 48] (27/9=3=9/3, 48/12=4=12/3). Αποσαφήνιση διατύπωσης· αν προτιμάτε να μην αγγίξουμε τη διατύπωση, παραλείψτε την.

## 37 — οι «λύσεις» είναι του τεύχους 2
OLD:
```
</a> τις λύσεις.
```
NEW:
```
</a> τις λύσεις των προβλημάτων του προηγούμενου τεύχους (Issue 2 [2023]).
```
Evidence: Η σελίδα αρχείου awesomemath.org/mathematical-reflections/archives/ (WebFetch) για το 2023 Issue 3 δίνει το mr_2_2023_solutions_2.pdf ως «last issue's solutions», με ετικέτα «Solutions to Mathematical Reflections 2, 2023». Οι λύσεις των προβλημάτων του Issue 3 είναι στο Issue 4: /wp-pdf-files/math-reflections/mr-2023-04/mr_3_2023_solutions_2.pdf (δεν επιβεβαιώθηκε με curl, 403 bot block).

## 39 — ορθογραφικό
OLD:
```
δύο οποιονδήποτε στοιχείων
```
NEW:
```
δύο οποιωνδήποτε στοιχείων
```
Evidence: Γενική πληθυντικού: «οποιωνδήποτε».

## 42 — λείπει «+» στο παράδειγμα
OLD:
```
+224&nbsp;\times 324 288 \times324$
```
NEW:
```
+224 \times 324 +288 \times324$
```
Evidence: md7CD_p42_43_45.py: (288-224)(324-224)(324-288)=230400 και 224·288+224·324+288·324=230400=480². Ο μικρότερος αριθμός Mathgov = 324 = 18² (a,b,c)=(4,13,16) ή (6,9,18): (9)(12)(3)=324=52+64+208 (πλήρης αναζήτηση: για N≤324 αρκεί a<400).

## 42 — γυμνό «<» μέσα σε μαθηματικά
OLD:
```
$a&lt;b&lt;c$
```
NEW:
```
$a\lt b\lt c$
```
Evidence: Κανόνας: \lt αντί για γυμνό «<» μέσα σε math.

## 43 — λείπει το F
OLD:
```
- (2021) +
```
NEW:
```
- F(2021) +
```
Evidence: md7CD_p42_43_45.py: F(2024)=24 (όπως στο παράδειγμα) και F(2024)-F(2023)+…-F(2001) = -4 (10 ζεύγη δίνουν +1, F(2020)-F(2019)=20-26=-6, F(2010)-F(2009)=17-25=-8).

## 48 — λατινικό «H» στην αρχή
OLD:
```
H Κυπριακή Μαθηματική Εταιρεία ανακοινώνει τη διεξαγωγή του ομαδικού
```
NEW:
```
Η Κυπριακή Μαθηματική Εταιρεία ανακοινώνει τη διεξαγωγή του ομαδικού
```
Evidence: Λατινικό H (U+0048) αντί για ελληνικό Η (U+0397).

## 48 — λατινικό «H» στο alt
OLD:
```
alt="H Κυπριακή
```
NEW:
```
alt="Η Κυπριακή
```
Evidence: Λατινικό H (U+0048) στο alt της εικόνας.

## 48 — ορθογραφικό
OLD:
```
από τρείς μαθητές
```
NEW:
```
από τρεις μαθητές
```
Evidence: «τρεις» χωρίς τόνο (μονοσύλλαβο).

## 48 — γραμματικό
OLD:
```
και ένα καθηγητή συνοδό
```
NEW:
```
και έναν καθηγητή συνοδό
```
Evidence: Αιτιατική αρσενικού: «έναν».

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/03825546d83669eeadbe853e9d1ba198.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ"/>
```
NEW:
```
\[(x^2+3x+1)^{x^2-x-6}=1.\]
```
Evidence: mathematica.gr latexrender 03825546d83669eeadbe853e9d1ba198.png: READ (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb08ca4a7bb5f9683c19133a84872ca7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(ABCD\)
```
Evidence: mathematica.gr latexrender cb08ca4a7bb5f9683c19133a84872ca7.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9ba488f102bd0d638b27136527df970b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(AD\perp AC\)
```
Evidence: mathematica.gr latexrender 9ba488f102bd0d638b27136527df970b.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8d9c307cb7f3c4a32822a51922d1ceaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(N\)
```
Evidence: mathematica.gr latexrender 8d9c307cb7f3c4a32822a51922d1ceaa.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0d61f8370cad1d412f80b84d143e1257.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(C\)
```
Evidence: mathematica.gr latexrender 0d61f8370cad1d412f80b84d143e1257.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/87a47565be4714701a8bc2354cbaea36.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(BD\)
```
Evidence: mathematica.gr latexrender 87a47565be4714701a8bc2354cbaea36.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(P\)
```
Evidence: mathematica.gr latexrender 44c29edb103a2872f519ad0c9a0fdaaa.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9d5ed678fe57bcca610140957afab571.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(B\)
```
Evidence: mathematica.gr latexrender 9d5ed678fe57bcca610140957afab571.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/55c9ee3beff9b131586901889ba3714f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(AC\).
```
Evidence: mathematica.gr latexrender 55c9ee3beff9b131586901889ba3714f.png: VERIFIED (AC.) (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3e58af7f459e6403bae78b576f4c27b7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(\angle ANP=90^o\)
```
Evidence: mathematica.gr latexrender 3e58af7f459e6403bae78b576f4c27b7.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(n\)
```
Evidence: mathematica.gr latexrender 7b8b965ad4bca0e41ab51de7b31363a1.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ca0a55a29c9d4280d3fd7962f7d4ec41.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(1=d_1\lt d_2\lt \ldots \lt d_k=n\)
```
Evidence: mathematica.gr latexrender ca0a55a29c9d4280d3fd7962f7d4ec41.png: READ (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2c1c9af11c2a5f4d8329a0e95ed08812.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(n^2=d_{22}^2\left(d_7^2+d_{10}^2\right)\)
```
Evidence: mathematica.gr latexrender 2c1c9af11c2a5f4d8329a0e95ed08812.png: READ (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(A\)
```
Evidence: mathematica.gr latexrender 7fc56270e7a70fa81a5935b72eacbe29.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 38 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 39ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(A\)
```
Evidence: mathematica.gr latexrender 7fc56270e7a70fa81a5935b72eacbe29.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m38.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bf97c12b5f0d2c4910c02075a20b3e46.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ"/>
```
NEW:
```
\(p, q, r\)
```
Evidence: mathematica.gr latexrender bf97c12b5f0d2c4910c02075a20b3e46.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/baf926ad8e1a7aedc06a49d71e90c0ef.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(3 \nmid p+q+r\)
```
Evidence: mathematica.gr latexrender baf926ad8e1a7aedc06a49d71e90c0ef.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/138c13ed3d5bfe34be44a31b97137ee5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(p+q+r\)
```
Evidence: mathematica.gr latexrender 138c13ed3d5bfe34be44a31b97137ee5.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ed86e7b65ca97a99a72ebce08dd32eea.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(pq+qr+rp+3\)
```
Evidence: mathematica.gr latexrender ed86e7b65ca97a99a72ebce08dd32eea.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bf97c12b5f0d2c4910c02075a20b3e46.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(p, q, r\)
```
Evidence: mathematica.gr latexrender bf97c12b5f0d2c4910c02075a20b3e46.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b3776ec4d7e6d9f9289df216d2110975.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(3 \mid p+q+r\)
```
Evidence: mathematica.gr latexrender b3776ec4d7e6d9f9289df216d2110975.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/138c13ed3d5bfe34be44a31b97137ee5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(p+q+r\)
```
Evidence: mathematica.gr latexrender 138c13ed3d5bfe34be44a31b97137ee5.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ed86e7b65ca97a99a72ebce08dd32eea.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(pq+qr+rp+3\)
```
Evidence: mathematica.gr latexrender ed86e7b65ca97a99a72ebce08dd32eea.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ec55c1b7757761563ee877171d399c76.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(M=\{1,2,3,\ldots,n\}\)
```
Evidence: mathematica.gr latexrender ec55c1b7757761563ee877171d399c76.png: VERIFIED (M=\{1,2,3,...,n\}) (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(n\)
```
Evidence: mathematica.gr latexrender 7b8b965ad4bca0e41ab51de7b31363a1.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d23a4ce8bca0f4891e037439a79b45a6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(X,Y\)
```
Evidence: mathematica.gr latexrender d23a4ce8bca0f4891e037439a79b45a6.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/35231513d6821d01bdac51a1dbe350c2.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(X\cup Y=M,\ X\cap Y=\emptyset\)
```
Evidence: mathematica.gr latexrender 35231513d6821d01bdac51a1dbe350c2.png: READ (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(n\)
```
Evidence: mathematica.gr latexrender 7b8b965ad4bca0e41ab51de7b31363a1.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c824b1b4f8e2bd0ac76e85022eb17b3a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(X,Y\).
```
Evidence: mathematica.gr latexrender c824b1b4f8e2bd0ac76e85022eb17b3a.png: VERIFIED (X,Y.) (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/924e6d0ad69e55aa5d19e5ecc1d5f90d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\[K=\frac{(x+y)(x^3+y^3)}{(x^2+y^2)^2}\]
```
Evidence: mathematica.gr latexrender 924e6d0ad69e55aa5d19e5ecc1d5f90d.png: READ (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9dd4e461268c8034f5c8564e155c67a6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(x\)
```
Evidence: mathematica.gr latexrender 9dd4e461268c8034f5c8564e155c67a6.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## 39 — εικόνα latexrender (display:block μέσα στη φράση) -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/415290769594460e2e485922904f345d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 37ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(y\)
```
Evidence: mathematica.gr latexrender 415290769594460e2e485922904f345d.png: VERIFIED (VERIFIED = md5 του LaTeX ίσο με το όνομα αρχείου, md7CD_lx.py/md7CD_lx2.py· READ = διαβάστηκε από την εικόνα, md7CD_m39.png).

## IMG 27
```
Junior Mathematical Challenge, 2002. Το κουνέλι μου, ο Nibbles, ζει σε ένα μετακινούμενο ορθογώνιο μαντρί και βοηθά να μένει κοντό το γρασίδι. Το μαντρί έχει διαστάσεις \(3\) μέτρα επί \(2\) μέτρα, όπως φαίνεται στο σχήμα (η πλευρά των \(3\) μέτρων στη διεύθυνση Βορρά–Νότου), όπου το βέλος δείχνει τον Βορρά. Σε διαδοχικές ημέρες, το μαντρί μετακινείται \(1\) μέτρο ανατολικά, \(2\) μέτρα νότια, \(1\) μέτρο δυτικά και \(2\) μέτρα νότια. Ποιο είναι το συνολικό εμβαδόν της περιοχής με γρασίδι που μπορεί να φάει ο Nibbles;
```
Answer: \(19\) τετραγωνικά μέτρα (md7CD_p27.py: ένωση των 5 θέσεων του ορθογωνίου 2×3 πάνω σε πλέγμα 1 m -> 19 κελιά· 6+3+4+2+4=19). Η επίσημη λύση UKMT JMC 2002 δεν βρέθηκε (WebSearch χωρίς αποτέλεσμα).

## IMG 34
```
Να λυθεί στο σύνολο των ακεραίων αριθμών το σύστημα: \[\begin{cases} 3a^4+2b^3=c^2\\ 3a^6+b^5=d^2 \end{cases}\]
```
Answer: \(a=b=c=d=0\) (md7CD_p34_36.py: για \(|a|,|b|\le 300\) η μόνη λύση είναι \(a=b=0\)· υπολογιστικός έλεγχος, όχι απόδειξη). Η πηγή του προβλήματος δεν βρέθηκε (WebSearch με τις δύο εξισώσεις χωρίς αποτέλεσμα).

## RELINK 28
http://www.hms.gr/?q=node/2030 -> https://hms.gr/%ce%b5%cf%85%ce%ba%ce%bb%ce%b5%ce%af%ce%b4%ce%b7%cf%82-%ce%b5%cf%80%ce%b9%cf%84%cf%85%cf%87%cf%8c%ce%bd%cf%84%ce%b5%cf%82-2023-2024/
http://www.hms.gr/?q=node/2031 -> https://hms.gr/%ce%b5%cf%85%ce%ba%ce%bb%ce%b5%ce%af%ce%b4%ce%b7%cf%82-%ce%b5%cf%80%ce%b9%cf%84%cf%85%cf%87%cf%8c%ce%bd%cf%84%ce%b5%cf%82-2023-2024/
http://www.hms.gr/?q=node/2032 -> https://hms.gr/%ce%b5%cf%85%ce%ba%ce%bb%ce%b5%ce%af%ce%b4%ce%b7%cf%82-%ce%b5%cf%80%ce%b9%cf%84%cf%85%cf%87%cf%8c%ce%bd%cf%84%ce%b5%cf%82-2023-2024/
http://www.hms.gr/?q=node/2033 -> https://hms.gr/%ce%b5%cf%85%ce%ba%ce%bb%ce%b5%ce%af%ce%b4%ce%b7%cf%82-%ce%b5%cf%80%ce%b9%cf%84%cf%85%cf%87%cf%8c%ce%bd%cf%84%ce%b5%cf%82-2023-2024/
http://www.hms.gr/?q=node/2034 -> https://hms.gr/%ce%b5%cf%85%ce%ba%ce%bb%ce%b5%ce%af%ce%b4%ce%b7%cf%82-%ce%b5%cf%80%ce%b9%cf%84%cf%85%cf%87%cf%8c%ce%bd%cf%84%ce%b5%cf%82-2023-2024/
Evidence: the old Drupal node links return 200 but land on the hms.gr home page (<title>Ελληνική Μαθηματική Εταιρεία). The new page (200, text/html) has <title>Ευκλείδης: Επιτυχόντες 2023-2024 - Ελληνική Μαθηματική Εταιρεία</title> and tabs «Β' Γυμνασίου (ΑΠΟΤΕΛΕΣΜΑΤΑ ΕΥΚΛΕΙΔΗ 20-01-2024)», «Γ' Γυμνασίου», «Α' Λυκείου», «Β' Λυκείου», «Γ' Λυκείου» with the name lists. All five classes are on the same page. It is linked from https://hms.gr/competitions/ as /10635/ευκλείδης-επιτυχόντες-2023-2024/.

## RELINK 32
http://www.hms.gr/sites/default/files/subsites/competitions/2024/THEMATA_EYKLEIDH_20_1_2024.pdf -> https://hms.gr/wp-content/uploads/2025/02/THEMATA_EYKLEIDH_20_1_2024.pdf
http://www.hms.gr/sites/default/files/subsites/competitions/2024/THEMATA_LYSEIS_EYKLEIDH_20_1_2024.pdf -> https://hms.gr/wp-content/uploads/2025/02/THEMATA_LYSEIS_EYKLEIDH_20_1_2024_neo.pdf
Evidence: old URLs 404. New URLs 200 application/pdf (365544 / 571459 bytes). Both are linked on https://hms.gr/10633/ευκλείδης-ανακοινώσεις-2023-2024/. pdftotext: «ΣΤΑ ΜΑΘΗΜΑΤΙΚΑ “Ο ΕΥΚΛΕΙΔΗΣ” / 20 Ιανουαρίου 2024».

## DEAD 26
All 19 Google Drive links (every volume 2001–2016 and the 3 collected PDFs) return 404, both as drive.google.com/open?id=… and as https://drive.google.com/file/d/<id>/view. The post has no other content. (Minor: «Volume 12 [Problems 268-391]» should read 268-291.)

## DEAD 46
The embedded YouTube video ZellAVTvMfM is private. oEmbed returns 403 «Forbidden», and the watch page shows playabilityStatus «LOGIN_REQUIRED», reason «Private video». It is the only content of the post. (The title also carries an author name, «Paul Zeitz -».)

## DUP 31 md1#33
md7#31 is just one image that links to bmos.ukmt.org.uk/home/rmm.shtml. md1 3419400845211406649 («Romanian Master of Mathematics – UK participation and PDF archive», kept in md1/new-content.json) has a full description and direct links to every RMM PDF on the same UKMT site.
KEEP md1 3419400845211406649, DELETE md7#31.

## DUP 41 mo3 4432537958219223977
md7#41 is English text plus one image that links to the Estonian Baltic Way page. mo3 4432537958219223977 («Baltic Way Mathematical Contests | Problems with Solutions (1990 - 2023)», kept in mo3/new-content.json) holds the full year-by-year list with homepages, problems and solutions. mo13#13 was already deleted as a worse duplicate of that same mo3 post.
KEEP mo3 4432537958219223977, DELETE md7#41.

## DEADLINKS 41
https://artofproblemsolving.com/community/c3231_baltic_way (403 to curl, which is a bot block: archive.org/wayback/available shows status 200 at 2025-10-15. Only relevant if #41 is kept.)

## UNVERIFIED
- 37: curl gets 403 from awesomemath.org for both PDFs, which is a bot block: archive.org/wayback/available gives status 200 for both, and WebFetch of the official archive page lists both URLs under 2023 Issue 3. The Issue 3 solutions URL (mr-2023-04/mr_3_2023_solutions_2.pdf, from the archive page) could not be checked with curl for the same reason, so it is not proposed as a link.
- 27: answer 19 m² is computed only. The official JMC 2002 solution was not found (WebSearch).
- 34: only computational evidence (|a|,|b|≤300). No source found.
- 29/30/36/42/43/45: no source or official answers in the posts, so the answers were computed only: 29 -> 1111111110000; 30 -> 27, 48; 36 -> 37 (h=23k heavier, l=22k lighter, k=44, 2017-1980=37); 42 -> 324; 43 -> −4; 45 -> 38%.
- 38/39 (Αρχιμήδης practice tests from mathematica.gr, Θανάσης Κοντογεώργης): statements are consistent. Checked: 38 Θ1 solutions x∈{−3,−2,−1,0,3}; 38 Θ2 ∠ANP=90° numerically (cos≈1e-16); 38 Θ3 n=2040 is the only n≤2·10⁶; 39 Θ1α (2,3,11), Θ1β exists, e.g. (2,11,23); 39 Θ2 n_max=8, 3 unordered partitions (6 ordered); 39 Θ3 min K=1 (x=y), max at y/x=2±√3. No duplicates found in other batches (grep for «39ο ΤΕΣΤ», «37ο ΤΕΣΤ» and the latexrender hashes).

## TITLE 27: UKMT Πρόβλημα της εβδομάδας 55: Το κουνέλι στο κινητό μαντρί
## TITLE 29: Ο μικρότερος αριθμός με ψηφία 0 και 1 που διαιρείται με το 1·2·3·4·5·6
## TITLE 30: 🏅 Διαγωνισμοί: Διψήφιοι αριθμοί και άθροισμα ψηφίων
## TITLE 33: Problems of KöMaL Contest from Year 2012/2013
## TITLE 34: 🧮 Άλγεβρα: Σύστημα με τέλεια τετράγωνα στους ακεραίους
## TITLE 35: Problems of KöMaL Contest from Year 2010/2011
## TITLE 36: 🏅 Διαγωνισμοί: 2017 μήλα και μέσα βάρη
## TITLE 43: 🏅 Διαγωνισμοί: Εναλλασσόμενο άθροισμα τιμών μιας συνάρτησης ψηφίων
## TITLE 47: 🏅 Κυπριακή Μαθηματική Εταιρεία: Θέματα και λύσεις Παγκύπριων Διαγωνισμών 2023-2024
## TITLE 48: Κυπριακή Μαθηματική Εταιρεία: «Μαθηματική Σκυταλοδρομία 2024» για Γυμνάσια
(33/35: «(pdf)» is removed because the links go to KöMaL HTML pages, not PDFs. 48: Latin «H» at the start, and the title is cut off. 46 would need «Paul Zeitz -» removed, but it is DEAD.)

## Notes (no action)
- 25, 33, 35: every other KöMaL month link returns 200 and its <title> matches the month and year in the text. No KöMaL year appears twice in md7, and no KöMaL archive posts exist in other batches.
- 40: Schweitzer site 200, with PDFs 1987–2024. Not a duplicate of md1 3419…/4370768219466703073 (that is the 1949–1961 book).
- 44: NMC PDF 200 application/pdf, 68 pages, «PROBLEMS AND SOLUTIONS, 1987–2011». No duplicate found.
- 47: CMS page 200. All 16 PDFs (problems and solutions, Ε΄ Δημοτικού to Γ΄ Λυκείου) return 200 application/pdf.
- 48: announcement PDF 200 and matches the text (Τετάρτη 31 Ιανουαρίου 2024, 10:00-13:00, ΟΕΛΜΕΚ, προθεσμία Παρασκευή 19 Ιανουαρίου 2024). The Google Form is now closed (closedform), as expected for a past event.
- 49: all 6 CHMMC 2021 PDFs return 200 application/pdf, and problems.html lists 2010–2021-22. Not a duplicate of md6 «Caltech Math Meet» (a different contest).
- 37: Mathematical Reflections Issue 3 2023 is not a duplicate of mo6 «Issue 4 2023» (a different issue).
- Images: 25/33/35 KöMaL logo, 26/28/38/39/42/43/45/29/30/36 decorative, 31/40/41/44/47/48/49 logo or link images. Only 27 and 34 contain the problem.

## DESC
- 25: Σύνδεσμοι στα μηνιαία προβλήματα Μαθηματικών, Φυσικής και Πληροφορικής του περιοδικού KöMaL για τη σχολική χρονιά 2013/2014.
- 26: Σύνδεσμοι για λήψη των προβλημάτων του περιοδικού In The World Of Mathematics, τόμοι 2001–2016, και συλλογών σε PDF.
- 27: Πρόβλημα της εβδομάδας 55 της UKMT: ένα κουνέλι σε μετακινούμενο μαντρί 3×2 μέτρων· πόσο γρασίδι μπορεί να φάει;
- 28: Σύνδεσμοι στους πίνακες επιτυχόντων του μαθηματικού διαγωνισμού «Ευκλείδης» 2024 της ΕΜΕ, από Β΄ Γυμνασίου έως Γ΄ Λυκείου.
- 29: Βρείτε τον μικρότερο αριθμό με ψηφία μόνο 0 και 1 που διαιρείται με το γινόμενο των έξι μικρότερων θετικών ακεραίων.
- 30: Βρείτε όλους τους διψήφιους αριθμούς που, διαιρούμενοι με το άθροισμα των ψηφίων τους, δίνουν το ένα τρίτο αυτού του αθροίσματος.
- 31: Αρχείο θεμάτων του διεθνούς διαγωνισμού Romanian Master of Mathematics από το 2008 έως το 2024, μέσω της σελίδας της UKMT.
- 32: Τα θέματα και οι ενδεικτικές λύσεις του 84ου Πανελλήνιου Μαθητικού Διαγωνισμού «Ο Ευκλείδης» της ΕΜΕ (20 Ιανουαρίου 2024).
- 33: Σύνδεσμοι στα μηνιαία προβλήματα Μαθηματικών, Φυσικής και Πληροφορικής του περιοδικού KöMaL για τη σχολική χρονιά 2012/2013.
- 34: Να λυθεί στους ακεραίους το σύστημα 3a⁴+2b³=c² και 3a⁶+b⁵=d², όπου και τα δύο αθροίσματα πρέπει να είναι τέλεια τετράγωνα.
- 35: Σύνδεσμοι στα μηνιαία προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για τη σχολική χρονιά 2010/2011.
- 36: Αγρότης μάζεψε 2017 μήλα με μέσο βάρος 100 g· από τα μέσα βάρη των βαρύτερων και ελαφρύτερων βρείτε πόσα ζυγίζουν ακριβώς 100 g.
- 37: Η στήλη προβλημάτων του τεύχους 3 του 2023 του περιοδικού Mathematical Reflections, μαζί με τις λύσεις του προηγούμενου τεύχους.
- 38: Το 39ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: εκθετική εξίσωση, παραλληλόγραμμο, διαιρέτες και ψηφία δεκαεξαψήφιου αριθμού.
- 39: Το 37ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: πρώτοι και τέλεια τετράγωνα, διαμέριση συνόλου, ακρότατα παράστασης.
- 40: Αρχείο με τα προβλήματα του πανεπιστημιακού διαγωνισμού Miklós Schweitzer της Ουγγαρίας από το 1987 έως το 2023.
- 41: Σύνδεσμος στην επίσημη σελίδα με τα θέματα και τις λύσεις όλων των διαγωνισμών Baltic Way και στο φόρουμ του AoPS.
- 42: Ένα τέλειο τετράγωνο N λέγεται αριθμός Mathgov αν N=(b−a)(c−a)(c−b)=ab+ac+bc για κάποια a<b<c· ποιος είναι ο μικρότερος;
- 43: Η F στέλνει τον abcd στον a⁴+b³+c²+d· υπολογίστε το εναλλασσόμενο άθροισμα F(2024)−F(2023)+…−F(2001).
- 44: Τα προβλήματα και οι λύσεις του Nordic Mathematical Contest από το 1987 έως το 2011, σε ένα PDF, και η επίσημη σελίδα.
- 45: Ένα βάζο έχει 14% περισσότερες κίτρινες και 14% λιγότερες κόκκινες καραμέλες από τις μπλε· τι ποσοστό είναι κίτρινες;
- 46: Βίντεο διάλεξης με θέμα «Strategies and Tactics» για στρατηγικές και τακτικές επίλυσης προβλημάτων μαθηματικών διαγωνισμών.
- 47: Θέματα και λύσεις των Παγκύπριων Μαθηματικών Διαγωνισμών 2023-2024 της Κυπριακής Μαθηματικής Εταιρείας, από Δημοτικό έως Λύκειο.
- 48: Η ΚΥΜΕ ανακοινώνει τη «Μαθηματική Σκυταλοδρομία 2024» για ομάδες Γυμνασίων, στις 31 Ιανουαρίου 2024, με αίτηση ως τις 19 Ιανουαρίου.
- 49: Θέματα και λύσεις του Caltech Harvey Mudd Math Competition 2021-22 και σύνδεσμος στο αρχείο προηγούμενων ετών από το 2010.
