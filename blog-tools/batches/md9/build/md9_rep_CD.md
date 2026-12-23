# md9 — ομάδα CD (posts 25–49)

Σενάρια: /tmp/claude-0/s/436192197584/scratchpad/md9CD_*.py. Εικόνες latexrender κατέβηκαν από www.mathematica.gr στο md9CD_lx/<md5>.png (φύλλα md9CD_sheet_<post>.png). Από 146 εικόνες latexrender: 116 με επαληθευμένο md5 (hashlib.md5(LaTeX)==όνομα αρχείου), 30 «διαβάστηκαν καθαρά» από την εικόνα (md5 δεν ταίριαξε με τις δοκιμασμένες παραλλαγές). Οι μαθηματικοί όροι μπαίνουν σε \( \) (ή \[ \] όταν η εικόνα είναι μόνη σε κεντραρισμένο div), αφού οι αναρτήσεις αυτές δεν έχουν άλλα μαθηματικά.

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ec682834b072dcb68b26f80a7d18164e.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι)"/>
```
NEW:
```
\(f:\mathbb{R}\to\mathbb{R}\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: f:\mathbb{R}\to\mathbb{R}. Λύσεις/έλεγχοι: Θ3 2^m=7n²+1 → (m,n)=(3,1),(6,3) (md9CD_nt.py)· Θ4 αριθμητικός έλεγχος 200 τυχαίων τριγώνων |μέσο(XY)−A| ≤ 1.1e-09 (md9CD_geo.py)· Θ2 FFD ≤ 11 φορτηγά (md9CD_26t2.py).

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/394ee7e1a2b6fc139cd4060fa6b897be.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 2"/>
```
NEW:
```
\[f(x^2y)+2f(y^2)=(x^2+f(y))f(y)\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: f(x^2y)+2f(y^2)=(x^2+f(y))f(y)

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/32c84ee4679489c93276b56d8c1b416c.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 3"/>
```
NEW:
```
\(x,y\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('x,y.')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6512bd43d9caa6e02c990b0a82652dca.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 5"/>
```
NEW:
```
\(11\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('11')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/39059724f73a9969845dfe4146c5660e.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 6"/>
```
NEW:
```
\(270\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('270')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8f14e45fceea167a5a36dedd4bea2543.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 7"/>
```
NEW:
```
\(7\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('7')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/34173cb38f07f89ddbebc2ac9128303f.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 8"/>
```
NEW:
```
\(30\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('30')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1d61ee0df5b4f14b76dad026d0ce7237.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 9"/>
```
NEW:
```
\((m,n)\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('(m,n)')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8c71757182fcb084f519a50a5a45ffa6.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 10"/>
```
NEW:
```
\[2^m=7n^2+1.\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: 2^m=7n^2+1.

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 11"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/997f70193118a0b2702a6fda882184d0.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 12"/>
```
NEW:
```
\(\angle ABC\neq\angle BCA\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: \angle ABC\neq\angle BCA.

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 13"/>
```
NEW:
```
\(k\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('k')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 14"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/63d7553fe2466dfa95fa9182753c8f08.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 15"/>
```
NEW:
```
\(BC, CA, AB\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BC, CA, AB')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ff9717d5cd5373b8525fe80c60275a4d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 16"/>
```
NEW:
```
\(D, E, F\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('D, E, F.')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e182ebbc166d73366e7986813a7fc5f1.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 17"/>
```
NEW:
```
\(AD\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AD')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 18"/>
```
NEW:
```
\(k\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('k')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b69137a4d7f1bc5b9fa27e655151af34.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 19"/>
```
NEW:
```
\(P\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('P.')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f09564c9ca56850d4cd6b3319e541aee.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 20"/>
```
NEW:
```
\(Q\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('Q')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2c9b682412689d6723e3b31653b5774c.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 21"/>
```
NEW:
```
\(EF\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('EF')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e182ebbc166d73366e7986813a7fc5f1.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 22"/>
```
NEW:
```
\(AD\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AD')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b69137a4d7f1bc5b9fa27e655151af34.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 23"/>
```
NEW:
```
\(P\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('P.')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f936bd3484a9f31e901286247879f6bc.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 24"/>
```
NEW:
```
\(X, Y\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('X, Y')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/406a827681ba573eb9029a9a41cae6d7.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 25"/>
```
NEW:
```
\(AQ\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AQ')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a52f3c22ed6fcde5bf696a6c02c9e73.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 26"/>
```
NEW:
```
\(DE\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('DE')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e23d1d85232f41ebfc2a928ecaa27cd4.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 27"/>
```
NEW:
```
\(DF\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('DF,')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 28"/>
```
NEW:
```
\(A\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('A')==όνομα αρχείου

## 26 — 12ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/31db05985a462198a8eb0a248f0ae9a3.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 12ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 29"/>
```
NEW:
```
\(XY\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('XY.')==όνομα αρχείου

## 26 — Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 1
OLD:
```
κιλών καρπούζια.
```
NEW:
```
κιλών καρπουζιών.
```
Evidence: Γραμματική: «μεταφορά 270 κιλών καρπουζιών» (γενική). Έλεγχος ορθότητας εκφώνησης: FFD σε 20000 τυχαία/δυσμενή στιγμιότυπα (βάρη ≤7, σύνολο 270, χωρητικότητα 30) χρειάστηκε το πολύ 11 φορτηγά (md9CD_26t2.py: «max trucks used by FFD over random instances: 11»).

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c95048a22046e0bf4def07d3697d03ff.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι)"/>
```
NEW:
```
\(f:\mathbb{R}\rightarrow\mathbb{R}\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('f:\\mathbb{R}\\rightarrow\\mathbb{R}')==όνομα αρχείου. Έλεγχοι: Θ1 η f(x)=x ικανοποιεί την εξίσωση (συνεπής)· Θ2 Σ(2a+b)=480 για 30 διακεκριμένες τιμές στο 0..32 ⇒ A ≥ 120 ⇒ B ≤ 240, αντίφαση (συνεπής)· Θ4 |∠KCD−∠DAC| ≤ 4.7e-11 σε 200 τρίγωνα (md9CD_geo.py).

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b9627864f7517c30114f1bf8be589b7b.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 2"/>
```
NEW:
```
\[f(x+yf(x+y))=y^2+f(xf(y+1)),\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: f(x+yf(x+y))=y^2+f(xf(y+1)),

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/eeb52430b25a79300a8c149dac3a2ea7.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 3"/>
```
NEW:
```
\(x,y\in\mathbb{R}\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('x,y\\in\\mathbb{R}')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 5"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/eb2c46fd7f634ae1d8be9e6275fbb85d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 6"/>
```
NEW:
```
\(AB \gt AC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AB > AC')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 7"/>
```
NEW:
```
\(M\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('M')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/55c9ee3beff9b131586901889ba3714f.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 8"/>
```
NEW:
```
\(AC\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('AC.')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 9"/>
```
NEW:
```
\(D\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('D')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0ece6084c14c4498d927715935731914.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 10"/>
```
NEW:
```
\(AB\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('AB,')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/47e8fd4f20c1c20277792917e92723fe.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 11"/>
```
NEW:
```
\(DB = DC\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('DB = DC.')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 12"/>
```
NEW:
```
\(BC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BC')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 13"/>
```
NEW:
```
\(D\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('D')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5089fa881630360a9b3361469c1a0c5d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 14"/>
```
NEW:
```
\(BM\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BM')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/57fbc7ee0cc06365d39eabde4079c0ef.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 15"/>
```
NEW:
```
\(K\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('K.')==όνομα αρχείου

## 29 — 11ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b8e36968adc3d6abd517fb4a4796935a.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 11ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 16"/>
```
NEW:
```
\(\angle KCD = \angle DAC\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\angle KCD = \\angle DAC.')==όνομα αρχείου

## 29 — Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 1
OLD:
```
πάνω από το 50\,\%
```
NEW:
```
πάνω από το 50%
```
Evidence: Ακατέργαστο LaTeX («\,\%») σε κείμενο χωρίς οριοθέτες μαθηματικών· εμφανίζεται κατά λέξη.

## 30 — Problems of KöMaL Contest from Year 2020/2021
OLD:
```
h=20202&amp;t=fiz
```
NEW:
```
h=202012&amp;t=fiz
```
Evidence: Ο σύνδεσμος Physics του «December, 2020» έχει h=20202 (τίτλος σελίδας σκέτο «KöMaL», χωρίς μήνα). curl https://www.komal.hu/feladat?a=honap&h=202012&t=fiz&l=en → 200, <title>«KöMaL Problems in Physics, December 2020». Οι υπόλοιποι 17 σύνδεσμοι δίνουν τον σωστό μήνα (md9CD_komal_res.txt).

## 32 — 🏅 Διαγωνισμοί: 180 ευθείες
OLD:
```
γωνίες $1^0$ μεταξύ
```
NEW:
```
γωνίες $1^\circ$ μεταξύ
```
Evidence: Μοίρες: εκθέτης 0 αντί για \circ. Λύση (md9CD_32.py): 179 σημεία τομής (η ευθεία των 135° είναι παράλληλη), άθροισμα x = 8950.

## 34 — Εξάγωνο από ευθείες
OLD:
```
την $k$-πλευρά του εξαγώνου
```
NEW:
```
την πλευρά $k$ του εξαγώνου
```
Evidence: Διατύπωση (οι πλευρές είναι αριθμημένες 1–6 στο σχήμα). Λύση (md9CD_34.py) από τις κορυφές του σχήματος: f_k(1)=8,3,3,−7,−3,−6, f(1)=−2.

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/24fdb18c78112712708683fe92101c65.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 2"/>
```
NEW:
```
\(a, b, c\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('a, b, c,')==όνομα αρχείου. Έλεγχοι: Θ1 καμία τριάδα έως 150 με (a,b,c)=1 και τις διαιρετότητες σχηματίζει τρίγωνο (md9CD_nt2.py)· Θ3 |∠ANB−∠BNC| ≤ 5.5e-10 σε 100 εγγράψιμα τετράπλευρα (md9CD_geo.py).

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/de50226140220863a7543e5907e27439.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 3"/>
```
NEW:
```
\((a, b, c) = 1\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('(a, b, c) = 1')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2024c144f4985242725916d9e955c9f7.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 4"/>
```
NEW:
```
\(a|(b-c)^2,\quad b|(c-a)^2\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: a|(b-c)^2,\quad b|(c-a)^2

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e08ef7629d4a635b206e66f185bc443b.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 5"/>
```
NEW:
```
\(c|(a-b)^2\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: c|(a-b)^2.

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/51718398f14c2c7248fa166b1c749400.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 6"/>
```
NEW:
```
\(a, b\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('a, b')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/012750d4fc9e49702ad721133305438e.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 7"/>
```
NEW:
```
\(c\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('c.')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ba5b7c5be80bd791bf5fbec44baed891.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 8"/>
```
NEW:
```
\(p_0,p_1,p_2,\ldots\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: p_0,p_1,p_2,...

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 9"/>
```
NEW:
```
\(k\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('k')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1002b2b294eddff835a7ee5951e66589.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 10"/>
```
NEW:
```
\(p_k=2p_{k-1}+1\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: p_k=2p_{k-1}+1

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5518e739777bf5ae613b1213454f8531.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 11"/>
```
NEW:
```
\(p_k=2p_{k-1}-1\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: p_k=2p_{k-1}-1.

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb08ca4a7bb5f9683c19133a84872ca7.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 12"/>
```
NEW:
```
\(ABCD\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABCD')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 13"/>
```
NEW:
```
\(M\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('M')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8d9c307cb7f3c4a32822a51922d1ceaa.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 14"/>
```
NEW:
```
\(N\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('N')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 15"/>
```
NEW:
```
\(AC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AC')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69fbf94086ab800b4a2b812572212180.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 16"/>
```
NEW:
```
\(BD\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('BD,')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/39adc82d8f2ff31ee74025cda1de98ae.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 17"/>
```
NEW:
```
\(\angle AMB = \angle AMD\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\angle AMB = \\angle AMD,')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/59622bc53483d2952ab0beafc41f57e0.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 18"/>
```
NEW:
```
\[\angle ANB = \angle BNC.\]
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\angle ANB = \\angle BNC.')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/eccbc87e4b5ce2fe28308fd9f2a7baf3.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 19"/>
```
NEW:
```
\(3\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('3')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1ba8aaab47179b3d3e24b0ccea9f4e30.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 20"/>
```
NEW:
```
\(x_i\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('x_i')==όνομα αρχείου

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fe6c6a9ccf0b3c98cba16683cf63de59.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 21"/>&nbsp;στού
```
NEW:
```
\(i\)-οστού
```
Evidence: md5 επαληθευμένο: hashlib.md5('i-')==όνομα αρχείου. Το κείμενο «του i- στού μαθητή» γίνεται «του \(i\)-οστού μαθητή».

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ce053821c24576c5387f5e5de0be24a2.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 22"/>
```
NEW:
```
\(\{x_1,x_2,\ldots,x_{299},x_{300}\}=\{1,2,\ldots,N-1,N\}\),
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: \{x_1,x_2,...,x_{299},x_{300}\}=\{1,2,...,N-1,N\},

## 35 — 9ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2c45f80c650c95d1b2dc2b9115fe543b.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 9ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 23"/>
```
NEW:
```
\(N\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('N.')==όνομα αρχείου

## 37 — 🏅 Διαγωνισμοί: Δύο περιστροφές
OLD:
```
(δ) $L = 0$,$L=\dfrac{13}{12}$$
```
NEW:
```
(δ) $L = 0$, $L=\dfrac{13}{12}$
```
Evidence: Περιττό «$» μετά το (δ) (σπασμένοι οριοθέτες). Λύση (md9CD_37.py): V1=8πL²/15, V2=πL/2, λύσεις L=0, 15/16 → σωστό το (β).

## 37 — 🏅 Διαγωνισμοί: Δύο περιστροφές
OLD:
```
αυτές οι δύο έχουν τον ίδιο όγκο
```
NEW:
```
αυτά τα δύο στερεά έχουν τον ίδιο όγκο
```
Evidence: Λείπει το ουσιαστικό· «στερεό» είναι ουδέτερο.

## 38 — 🏅 Διαγωνισμοί: Βέλος στο τρίγωνο
OLD:
```
Σε έναν τοίχο σχεδιασμένο ένα
```
NEW:
```
Σε έναν τοίχο είναι σχεδιασμένο ένα
```
Evidence: Λείπει το ρήμα.

## 38 — 🏅 Διαγωνισμοί: Βέλος στο τρίγωνο
OLD:
```
η τετμημένη $x$ του βέλους του σημείου που θα καρφωθεί το βέλος να είναι μικρότερη από τη τεταγμένη $y$
```
NEW:
```
η τετμημένη $x$ του σημείου όπου θα καρφωθεί το βέλος να είναι μικρότερη από την τεταγμένη $y$
```
Evidence: Χαλασμένη σύνταξη («του βέλους του σημείου … το βέλος») και «τη τεταγμένη» → «την τεταγμένη» (ν πριν από τ). Λύση (md9CD_misc.py): P(x<y)=4/9.

## 41 — Δύο αργυρά και δύο χάλκινα μετάλλια στη Βαλκανική Μαθηματική
OLD:
```
Συγχαίρουμε θερμά την <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://static.xx.fbcdn.net/images/emoji.php/v9/t35/1/16/1f1ec_1f1f7.png" alt="Δύο αργυρά και δύο χάλκινα μετάλλια στη Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO 2023)"/> ομάδα <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://static.xx.fbcdn.net/images/emoji.php/v9/t35/1/16/1f1ec_1f1f7.png" alt="Δύο αργυρά και δύο χάλκινα μετάλλια στη Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO 2023) - Εικόνα 2"/> των νέων
```
NEW:
```
Συγχαίρουμε θερμά την ελληνική ομάδα των νέων
```
Evidence: Δύο εικόνες-emoji σημαίας από static.xx.fbcdn.net (όχι flagcdn) με display:block σπάνε την πρόταση σε τρεις γραμμές· αντικατάσταση με λέξη.

## 41 — Δύο αργυρά και δύο χάλκινα μετάλλια στη Βαλκανική Μαθηματική
OLD:
```
Θερμά</div><div style="text-align: justify;">συγχαρητήρια</div><div style="text-align: justify;">και στα παιδιά
```
NEW:
```
Θερμά συγχαρητήρια και στα παιδιά
```
Evidence: Η φράση είναι σπασμένη σε τρία div (ορατό: «Θερμά / συγχαρητήρια / και …»).

## 41 — Δύο αργυρά και δύο χάλκινα μετάλλια στη Βαλκανική Μαθηματική
OLD:
```
επιτυχία. Θερμά</div><div style="text-align: justify;">συγχαρητήρια και στον
```
NEW:
```
επιτυχία. Θερμά συγχαρητήρια και στον
```
Evidence: Ίδιο σπάσιμο γραμμής μέσα στη φράση.

## 41 — Δύο αργυρά και δύο χάλκινα μετάλλια στη Βαλκανική Μαθηματική
OLD:
```
διακρίσεις σε όλα τα παιδιά! <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://static.xx.fbcdn.net/images/emoji.php/v9/t4c/1/16/1f642.png" alt="Δύο αργυρά και δύο χάλκινα μετάλλια στη Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO 2023) - Εικόνα 4"/>
```
NEW:
```
διακρίσεις σε όλα τα παιδιά! 🙂
```
Evidence: Emoji-εικόνα από fbcdn με display:block (κεντραρισμένη σε δική της γραμμή)· αντικατάσταση με τον χαρακτήρα.

## 41 — Δύο αργυρά και δύο χάλκινα μετάλλια στη Βαλκανική Μαθηματική
OLD:
```
<a href="https://www.facebook.com/achilleas.sinefakopoulos?__cft__[0]=AZWfWErOS95feVa24q2e7rNfMjmq489g8r10ADDV8Z3s80XOY0hcFfljQgSVKQxKFRPLVJq8FYRjji2nbnplY0Sz5ymQmKliPycPdCcHyhAngg&amp;__tn__=-]C%2CP-R">
```
NEW:
```
<a href="https://www.facebook.com/achilleas.sinefakopoulos">
```
Evidence: Αφαίρεση παραμέτρων παρακολούθησης __cft__/__tn__ του Facebook (το προφίλ δεν ελέγχεται με curl).

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 2"/>
```
NEW:
```
\(n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n')==όνομα αρχείου. Έλεγχοι: Θ1 το σημείο (7/6, 4/3) πέφτει πάνω στη χορδή x+y=5/2 ⇒ x_i∈{1/2,2}, 9k=4n ⇒ ελάχιστο n=9· Θ2 p=2,3 (2p²−3p−1=1, 8) έως 200000 (md9CD_nt.py)· Θ3 απόσταση ποδών διχοτόμων ≤ 7.4e-14 (md9CD_geo.py).

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/50add2d36dfb3c4c74d937f874b81295.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 3"/>
```
NEW:
```
\(x_1,x_2,\ldots,x_n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('x_1,x_2,...,x_n')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/be66443a0b65f203932c81a9ba0c1b92.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 4"/>
```
NEW:
```
\(x_i\in\left[\frac{1}{2},2\right]\),
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: x_i\in\left[\frac{1}{2},2\right],

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f9ef83a2d063ef2aeb6d154a5f2e0629.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 5"/>
```
NEW:
```
\(i=1,2,\ldots,n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('i=1,2,...,n')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1a2de6f50c168860fd14d58b039190dc.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 6"/>
```
NEW:
```
\(x_1+x_2+\ldots+x_n\geq\frac{7n}{6}\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: x_1+x_2+...+x_n\geq\frac{7n}{6}

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/970bcd9cbd98b9cf5a73e659e778f884.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 7"/>
```
NEW:
```
\(\frac{1}{x_1}+\frac{1}{x_2}+\ldots+\frac{1}{x_n}\geq\frac{4n}{3}\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: \frac{1}{x_1}+\frac{1}{x_2}+...+\frac{1}{x_n}\geq\frac{4n}{3}

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/83878c91171338902e0fe0fb97a8c47a.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 8"/>
```
NEW:
```
\(p\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('p')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c612a3f280dedb555941ff76babac165.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 9"/>
```
NEW:
```
\(2p^2-3p-1\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: 2p^2-3p-1

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 10"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4fe047bb3edc23b8ccf5cb9381f285ee.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 11"/>
```
NEW:
```
\(AB = AC\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('AB = AC,')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/087c213852df24f142c921a142fa2f59.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 12"/>
```
NEW:
```
\(M, N\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('M, N')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 13"/>
```
NEW:
```
\(BC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BC')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d5d74776e3ac5e9664d309474af670c2.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 14"/>
```
NEW:
```
\(AC\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('AC,')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0b7fc8b6c1c90ddaede8cb36cabe826d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 15"/>
```
NEW:
```
\(\angle BAM=\angle MNC\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: \angle BAM=\angle MNC.

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/943afaf25ac17fe7bc39fdaae916e3a4.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 16"/>
```
NEW:
```
\(MN\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('MN')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 17"/>
```
NEW:
```
\(AB\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AB')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b69137a4d7f1bc5b9fa27e655151af34.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 18"/>
```
NEW:
```
\(P\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('P.')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c6803014d9b092c619a5c7fb0fa97ed5.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 19"/>
```
NEW:
```
\(\angle BAM\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\angle BAM')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b34b34e1d2ce16a3cf73e908dbb91005.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 20"/>
```
NEW:
```
\(\angle BPM\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\angle BPM')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/90b425c2898f0ee7d2629aad1e09646f.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 21"/>
```
NEW:
```
\(BC\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('BC.')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 22"/>
```
NEW:
```
\(n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9a1e1cb16d662515f8b836818fe6879f.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 23"/>
```
NEW:
```
\((2n+1)\times(2n+1)\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: (2n+1)\times(2n+1)

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a3287fa319bc6de5b5c69db370a6183b.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 24"/>
```
NEW:
```
\(m\times m\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('m\\times m')==όνομα αρχείου

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7da6afe143feed7f78f9127c77044acc.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 25"/>
```
NEW:
```
\(1\leq m\leq 2n+1\),
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: 1\leq m\leq 2n+1,

## 42 — 7ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 7ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 26"/>
```
NEW:
```
\(n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n')==όνομα αρχείου

## 43 — 🏅 Διαγωνισμοί: Μίμησις πράξεως
OLD:
```
που είναι πανομοιότυπο σε αναλογίες με το οικογενειακό αυτοκίνητο και το μήκος του είναι
```
NEW:
```
που είναι πανομοιότυπη σε αναλογίες με το οικογενειακό αυτοκίνητο και το μήκος της είναι
```
Evidence: Συμφωνία γένους με «μινιατούρα». Λύση: εμβαδόν ∝ μήκος² → 1·20² = 400 (md9CD_misc.py: «43 400») → (δ).

## 45 — Ακέραιο ισόγωνο εξάγωνο
OLD:
```
όλες $120^0$
```
NEW:
```
όλες $120^\circ$
```
Evidence: Μοίρες: εκθέτης 0 αντί για \circ.

## 45 — Ακέραιο ισόγωνο εξάγωνο
OLD:
```
Πόσα ακέραια ισογωνικά εξάγωνα
```
NEW:
```
Πόσα ακέραια ισόγωνα εξάγωνα
```
Evidence: Ομοιομορφία όρου με τον ορισμό («ακέραιο ισόγωνο εξάγωνο»). Έλεγχος (md9CD_misc.py): συνθήκη a1−a4=a5−a2=a3−a6· τα δύο σχήματα (1,6,2,4,3,5) και (4,3,4,3,4,3) την ικανοποιούν· πλήθος με πλευρές ≤6: 126 ως προς στροφές+ανακλάσεις (161 μόνο στροφές, 666 διατεταγμένες εξάδες).

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/422caf3757f024878096a25b901b1095.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 2"/>
```
NEW:
```
\((m, n)\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('(m, n)')==όνομα αρχείου. Έλεγχοι: Θ1 (m,n)=(3,4),(4,3) (md9CD_nt.py)· Θ2 ομοκυκλικά ⇒ |∠ACP−∠QCB| ≤ 2.0e-12 σε 68 περιπτώσεις (md9CD_geo.py)· Θ3 100 καλεσμένοι.

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/31771dc7c230fa847d6203bf76af258c.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 3"/>
```
NEW:
```
\[(m+1)!+(n+1)!=m^2n^2.\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: (m+1)!+(n+1)!=m^2n^2.

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 4"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 5"/>
```
NEW:
```
\(M\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('M')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0c6ed112a9eb109891082295b6e83622.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 6"/>
```
NEW:
```
\(AB\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('AB.')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 7"/>
```
NEW:
```
\(P\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('P')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 8"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f09564c9ca56850d4cd6b3319e541aee.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 9"/>
```
NEW:
```
\(Q\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('Q')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 10"/>
```
NEW:
```
\(P\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('P')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0ae1285ce5610001567ddb53236e50fe.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 11"/>
```
NEW:
```
\(M\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('M.')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 12"/>
```
NEW:
```
\(D\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('D')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 13"/>
```
NEW:
```
\(E\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('E')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0fd3f8dd5edc33b28db1162e15e8fcbc.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 14"/>
```
NEW:
```
\(AP\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AP')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/96d4cdff8ed57e93e3b3d843cffe3af7.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 15"/>
```
NEW:
```
\(BP\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BP')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 16"/>
```
NEW:
```
\(BC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BC')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d5d74776e3ac5e9664d309474af670c2.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 17"/>
```
NEW:
```
\(AC\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('AC,')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/82c6d9a90839d20a5cfb420ad852f412.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 18"/>
```
NEW:
```
\(A, B, D\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('A, B, D')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 19"/>
```
NEW:
```
\(E\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('E')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/330af141aa3c2cb6177e11399d8ea04c.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 20"/>
```
NEW:
```
\(\angle ACP=\angle QCB\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: \angle ACP=\angle QCB.

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b6d767d2f8ed5d21a44b0e5886680cb9.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 21"/>
```
NEW:
```
\(22\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('22')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/353088ffed2813824584598a5ff1e5cc.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 22"/>
```
NEW:
```
\(f:\mathbb{Z}\to\mathbb{Z}\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: f:\mathbb{Z}\to\mathbb{Z}

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2869720f570b9eb7fb1ddcde3a6a5397.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 23"/>
```
NEW:
```
\[|f(m)-f(n)|\leq 2015\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: |f(m)-f(n)|\leq 2015

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6f8f57715090da2632453988d9a1501b.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 24"/>
```
NEW:
```
\(m\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('m')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 25"/>
```
NEW:
```
\(n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n')==όνομα αρχείου

## 47 — 2ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/28231901eb8a33c0b5724782c6caa484.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2ο ΤΕΣΤ Εξάσκησης (μεγάλοι) - Εικόνα 26"/>
```
NEW:
```
\(|m-n|\leq 2015\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: |m-n|\leq 2015.

## 47 — Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 2
OLD:
```
Διαπιστώθηκε ότι:Αν δύο καλεσμένοι γνωρίζονται, τότε δεν έχουν κοινό γνωστό.Αν δύο
```
NEW:
```
Διαπιστώθηκε ότι:<br />• Αν δύο καλεσμένοι γνωρίζονται, τότε δεν έχουν κοινό γνωστό.<br />• Αν δύο
```
Evidence: Κολλημένες προτάσεις (χαμένη λίστα: «ότι:Αν», «γνωστό.Αν»). Λύση: srg(v,22,0,6) ⇒ v = 1+22+22·21/6 = 100 (md9CD_nt2.py: «47 T3 v= 100»).

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0f13f3c39690d785a4a1d04c50b0f1f8.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 2"/>
```
NEW:
```
\((x, y, z)\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('(x, y, z)')==όνομα αρχείου. Έλεγχοι: Θ1 e1−e2 = (x−y+2z)²+(y−3)² ⇒ (1,3,1), (2,3,1/2) (md9CD_nt2.py)· Θ2 συνευθειακότητα |cross| ≤ 1.1e-15 (md9CD_geo.py)· Θ3 63 διαφορετικά μη κενά υποσύνολα έχουν το πολύ 6·32=192 επιβάτες < 193.

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/40a27920d7a4e2fa66d89d6a0b86efa4.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 3"/>
```
NEW:
```
\[\begin{cases}x^2+y^2+4z^2=6y-4\\2xy-4xz+4yz=y^2+5\end{cases}\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: \begin{cases}x^2+y^2+4z^2=6y-4\\2xy-4xz+4yz=y^2+5\end{cases}

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ec7d79e246b4968d7d6a2dd96427bb7d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 4"/>
```
NEW:
```
\(P, Q\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('P, Q')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e1e1d3d40573127e9ee0480caf1283d6.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 5"/>
```
NEW:
```
\(R\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('R')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dcf5a9d1d0921e88bbbb7524c84d99af.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 6"/>
```
NEW:
```
\(\mathcal{C}\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\mathcal{C}')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/101ec6c4c1830d8f1b998ca99c0a2bd8.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 7"/>
```
NEW:
```
\(PQ = PR\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('PQ = PR')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d8c1ba36e58a69cf539a79eb28a26b74.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 8"/>
```
NEW:
```
\(PQ \gt QR\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('PQ > QR.')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/eefecd9cb0345697ddaac0281588a08d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 9"/>
```
NEW:
```
\(\mathcal{D}\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\mathcal{D}')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 10"/>
```
NEW:
```
\(P\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('P')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f09564c9ca56850d4cd6b3319e541aee.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 11"/>
```
NEW:
```
\(Q\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('Q')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/40ddba83c22acc2acaddff12c66d7adf.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 12"/>
```
NEW:
```
\(R\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('R.')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f09564c9ca56850d4cd6b3319e541aee.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 13"/>
```
NEW:
```
\(Q\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('Q')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e1e1d3d40573127e9ee0480caf1283d6.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 14"/>
```
NEW:
```
\(R\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('R')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dcf5a9d1d0921e88bbbb7524c84d99af.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 15"/>
```
NEW:
```
\(\mathcal{C}\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\mathcal{C}')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/02129bb861061d1a052c592e2dc6b383.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 16"/>
```
NEW:
```
\(X\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('X')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/eefecd9cb0345697ddaac0281588a08d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 17"/>
```
NEW:
```
\(\mathcal{D}\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\mathcal{D}')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7913d13102c39263f5a0ba868f1a75d0.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 18"/>
```
NEW:
```
\(Y\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('Y .')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8a219c58dc9c8ca6c9e9f9f3a70eb549.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 19"/>
```
NEW:
```
\(P, X\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('P, X')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/57cec4137b614c87cb4e24a3d003a3e0.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 20"/>
```
NEW:
```
\(Y\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('Y')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/03afdbd66e7929b125f8597834fa83a4.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 21"/>
```
NEW:
```
\(63\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('63')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c78b3a6e443d966c4ea04214a01436d6.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 22"/>
```
NEW:
```
\(A, B, C, D, E\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('A, B, C, D, E')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e347164d8cc774b623f63491e4f16ebf.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 23"/>
```
NEW:
```
\(F\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('F.')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bd686fd640be98efaae0091fa301e613.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 24"/>
```
NEW:
```
\(193\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('193')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/59e855e36d36e9e8d05de5db0b72451d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 25"/>
```
NEW:
```
\(a_1,a_2,\ldots,a_{2014}\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: a_1,a_2,...,a_{2014}

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bc70d6f35cc8505425a9704cf4aa1505.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 26"/>
```
NEW:
```
\(b_1,b_2,\ldots,b_{2014}\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: b_1,b_2,...,b_{2014}

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a2f837bb38d7ea58db91f9bc3f0668da.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 27"/>
```
NEW:
```
\(1,2,\ldots,2014\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: 1,2,...,2014.

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 28"/>
```
NEW:
```
\(k\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('k')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c40ad22eb2dcc7c64f22ca55a5f872b9.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 29"/>
```
NEW:
```
\(3^k\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('3^k')==όνομα αρχείου

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3817f173cf0edd766837402b65e9bfea.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 30"/>
```
NEW:
```
\[(a_1^2-b_1^2)(a_2^2-b_2^2)\ldots(a_{2014}^2-b_{2014}^2)\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: (a_1^2-b_1^2)(a_2^2-b_2^2)...(a_{2014}^2-b_{2014}^2)

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/59e855e36d36e9e8d05de5db0b72451d.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 31"/>
```
NEW:
```
\(a_1,a_2,\ldots,a_{2014}\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: a_1,a_2,...,a_{2014}

## 48 — 5ο ΤΕΣΤ (μικροί): εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb2da1f0679074b69f4b57440d729a47.png" alt="Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5ο ΤΕΣΤ Εξάσκησης (μικροί) - Εικόνα 32"/>
```
NEW:
```
\(b_1,b_2,\ldots,b_{2014}\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (md9CD_lx/), md5 όχι ταυτίσιμο: b_1,b_2,...,b_{2014}.

## 48 — Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: 5
OLD:
```
τέτοια ώστε ο αριθμός
```
NEW:
```
τέτοιου ώστε ο αριθμός
```
Evidence: Συμφωνία με «του θετικού ακεραίου k». Έλεγχος: 671 πολλαπλάσια του 3 και 1343 μη πολλαπλάσια στο 1..2014 ⇒ τουλάχιστον 1343−671=672 δείκτες με a_i, b_i μη πολλαπλάσια του 3, οπότε 3 | a_i²−b_i² (η απάντηση δεν δίνεται στην ανάρτηση).

## 49 — Problems of KöMaL Contest from Year 1997/98
OLD:
```
Novem,ber, 1997
```
NEW:
```
November, 1997
```
Evidence: Τυπογραφικό: περιττό κόμμα μέσα στη λέξη.

## NOTES (χωρίς αλλαγή)
- 25: Λύση (md9CD_25.py): ηλικία 77, θάνατος 1950, γέννηση 1873 (πρώτος). Wikipedia raw «Constantin_Carathéodory»: «| birth_date        = {{birth date|1873|9|13|df=y}}», «| death_date        = {{death date and age|1950|2|2|1873|9|13|df=y}}» — η απάντηση 1873 είναι σωστή. Σημείωση: πέθανε στις 2/2/1950, πριν από τα 77α γενέθλια (συμπληρωμένα έτη 76)· το πρόβλημα εννοεί τη διαφορά ετών 1950−1873=77. Δεν αλλάζω την εκφώνηση (πρόβλημα διαγωνισμού).
- 27: Ο σύνδεσμος http://www.wfnmc.org/Journal%202021%201.pdf → 200, application/pdf· pdftotext: «Vol 34 No 1 2021 … MATHEMATICS COMPETITIONS Journal of the WORLD FEDERATION OF NATIONAL MATHEMATICS COMPETITIONS». Ο τίτλος (Vol. 34) σωστός.
- 28: Λύση (md9CD_28.py): γινόμενο = 108 (resultant και αριθμητικά: 108.000000000000). Πηγή: αναζήτηση βρήκε τη συλλογή AoPS «2018 CHMMC (Fall)» (artofproblemsolving.com/downloads/printable_post_collections/3027487.pdf) με την ίδια εκφώνηση· το PDF με curl δίνει 403, οπότε η πηγή στηρίζεται στο απόσπασμα αναζήτησης.
- 30/36/46/49 KöMaL: όλοι οι 72 σύνδεσμοι ελέγχθηκαν με curl· μόνο ο Physics του Δεκ. 2020 (#30) ήταν λάθος (διορθώθηκε παραπάνω). Οι παλιές σελίδες verseny/YYYY-MM δίνουν τον σωστό μήνα στο σώμα (π.χ. «September 1998» ×5 στη 1998-09/mat.e.shtml)· η σειρά ετικετών-συνδέσμων ελέγχθηκε (md9CD_komal_res.txt). #46: «March, 1999&nbsp;» / «April, 1999&nbsp;» έχουν αόρατο &nbsp; (το αφήνω).
- 31: Drive 1R1bOymxPsIOsRdquKu1mrOido7ZEiEVO → 200, <title>«ayt_yks_2021.pdf - Google Drive» (ΑΥΤ/YKS 2021 της ÖSYM, συμφωνεί με τον τίτλο).
- 33: Και τα 4 PDF (christosziogas.mysch.gr) → 200 application/pdf. Το περιεχόμενο είναι «ΕΘΝΙΚΕΣ ΕΞΕΤΑΣΕΙΣ ΔΙΑΓΝΩΣΤΙΚΟΥ ΧΑΡΑΚΤΗΡΑ — ΜΑΘΗΜΑ: ΜΑΘΗΜΑΤΙΚΑ ΔΗΜΟΤΙΚΟΥ» (pdftotext), όχι ο διεθνής διαγωνισμός PISA 2022 του ΟΟΣΑ· «ελληνική PISA» είναι το παρατσούκλι τους → βλ. TITLE 33.
- 34: f(1) = −2 (md9CD_34.py). 37: σωστό (β) L=15/16. 38: 4/9. 39: 336 τμήματα, άθροισμα 840√2 ≈ 1187.94 (md9CD_misc.py). 40: 40·(4/5)² = 25,6 → (α). 43: 400 → (δ). 44: απόδειξη, χωρίς αριθμητική απάντηση. 45: 126 εξάγωνα ως προς ισοτοπία (στροφές+ανακλάσεις). Καμία από αυτές τις αναρτήσεις δεν δίνει απάντηση, άρα δεν υπάρχει λάθος απάντηση να διορθωθεί.
- 41: Οι βαθμοί συμφωνούν με τα cutoffs 10/19/29 (25 και 19 → αργυρό, 12 και 12 → χάλκινο, 9 → κανένα). Η JBMO 2023 έγινε στα Τίρανα (23–28/6/2023)· mandoulides.edu.gr/en/?p=18454: «Silver Medal: Lazaros Karageorgiou», «Bronze Medal: Ioanna Zachou», «held from 23rd to 28th June in Tirana, Albania». Η φωτογραφία της ανάρτησης (41_02) δείχνει διαφάνεια «Bronze medal winners … KONSTANTINOS BEROUKAS - Greece, IOANNA ZACHOU - Greece».
- Τεστ ΕΜΕ (26, 29, 35, 42, 47, 48): δεν υπάρχουν διπλοί αριθμοί τεστ (grep των τίτλων «Προετοιμασία» σε batches/*/*.json: 2ο, 5ο (μικροί), 7ο, 9ο, 11ο, 12ο, μόνο στο md9). Οι εικόνες 26_03, 29_03, 35_00, 42_00, 47_00, 48_00 είναι διακοσμητικές («ΤΕΣΤ εξάσκησης»).
- Διπλότυπα: έλεγχος 6-λεκτικών shingles των 25 αναρτήσεων με όλες τις αναρτήσεις των batches/*/ (md9CD_dup.py): καμία επικάλυψη > 0.3. Grep χαρακτηριστικών φράσεων/τύπων (π.χ. «7n^2+1», «xf(y+1)», «6y-4», «ουγγιά», «ισογωνικά», «Καραθεοδωρή γεννήθηκε», «Harvey Mudd») δεν βρήκε το ίδιο πρόβλημα αλλού. Κανένα DUP.
- Εικόνες: καμία εικόνα δεν περιέχει μόνο εκφώνηση/τύπο (25 πορτρέτο, 27 εξώφυλλο, 28/32/33 διαχωριστικά, 34/37/38/39/44/45 σχήματα που χρειάζονται, 40/43 διακοσμητικές, KöMaL λογότυπα)· κανένα IMG.
- Τεχνικά: δεν βρέθηκαν contentReference/oaicite/«chatgpt»/«nnn». #39: το alt της εικόνας περιέχει «$\pm 1$» (ακίνδυνο). #29: οι ζώνες «A» και «B» είναι λατινικά γράμματα ως ονόματα (τα αφήνω).

## UNVERIFIED
- 41: Δεν βρέθηκαν επίσημα αποτελέσματα JBMO 2023 (αναζητήσεις: «JBMO 2023 Tirana official results individual ranking», «hms.gr ΕΜΕ JBMO 2023 Τίρανα …», «JBMO 2023 results Greece silver bronze …»). Επιβεβαιώθηκαν μόνο: Καραγεωργίου αργυρό, Ζάχου και Μπερούκας χάλκινο, Ρουβάς (Κύπρος) χάλκινο (englishschool.ac.cy: «securing a well-deserved bronze medal», χωρίς έτος). ΔΕΝ επιβεβαιώθηκαν: το αργυρό του Μ. Τσουρέκα, οι βαθμοί (25/19/12/12/9), τα cutoffs 10/19/29, τα ονόματα αρχηγού/υπαρχηγού της Κύπρου. Η ανάρτηση είναι αναδημοσίευση από FB (Achilleas Sinefakopoulos).
- Τεστ ΕΜΕ (26, 29, 35, 42, 47, 48): η αρχική πηγή (mathematica.gr forum, tag «Τεστ Εξάσκησης») είναι πίσω από Cloudflare («Just a moment…»), οπότε οι εκφωνήσεις δεν συγκρίθηκαν με το πρωτότυπο· ελέγχθηκαν μόνο ως προς τη μαθηματική συνέπεια (όλα τα θέματα με αριθμητική/γεωμετρική επαλήθευση πέρασαν, βλ. Evidence). Οι 4 σύνδεσμοι viewtopic/search του #29 δεν ελέγχονται.

## TITLE 33: Θέματα και απαντήσεις των Εθνικών Εξετάσεων Διαγνωστικού Χαρακτήρα 2022 («ελληνική PISA»)
## TITLE 39: 🏅 Διαγωνισμοί: Άθροισμα μηκών τμημάτων με κλίση ±1 σε πλέγμα σημείων
## TITLE 43: 🏅 Διαγωνισμοί: Πόση μπογιά χρειάζεται το αυτοκίνητο, αν η μινιατούρα 1:20 θέλει 1 ουγγιά;
## TITLE 44: 🏅 Διαγωνισμοί: Τρεις παραβολές που τέμνονται ανά δύο σε ένα μόνο σημείο

## DESC
- 25: Γρίφος από διαγωνισμό του παραρτήματος Ροδόπης της ΕΜΕ: από ιδιότητες διαιρετότητας βρίσκουμε πόσα χρόνια έζησε και πότε γεννήθηκε ο Καραθεοδωρή.
- 26: Το 12ο τεστ εξάσκησης (μεγάλοι) για τους διαγωνισμούς της ΕΜΕ: συναρτησιακή εξίσωση, φορτηγά με καρπούζια, η εξίσωση 2^m=7n²+1 και γεωμετρία με τον έγκυκλο.
- 27: Σύνδεσμος για το τεύχος Vol. 34 (No 1, 2021) του περιοδικού Mathematics Competitions της World Federation of National Mathematics Competitions.
- 28: Πρόβλημα από τον διαγωνισμό Caltech Harvey Mudd 2018: η τιμή του γινομένου (a³−1)…(e³−1) για τις ρίζες του πολυωνύμου 2x⁵−3x³+2x−7.
- 29: Το 11ο τεστ εξάσκησης (μεγάλοι) της ΕΜΕ: συναρτησιακή εξίσωση, διαγωνισμός τοξοβολίας, 13 ακέραια βάρη και γεωμετρία σε τρίγωνο με AB>AC.
- 30: Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για κάθε μήνα της σχολικής χρονιάς 2020/2021 (Σεπτέμβριος–Μάιος).
- 31: Τα θέματα των εισαγωγικών εξετάσεων ΑΥΤ/YKS 2021 της ÖSYM για την τριτοβάθμια εκπαίδευση στην Τουρκία, σε αρχείο PDF για προβολή και λήψη.
- 32: 180 ευθείες από την αρχή των αξόνων ανά 1° τέμνουν την ευθεία y=−x+100· ζητείται το άθροισμα των τετμημένων των σημείων τομής.
- 33: Θέματα και απαντήσεις Μαθηματικών των Εθνικών Εξετάσεων Διαγνωστικού Χαρακτήρα 2022 για μαθητές της ΣΤ΄ Δημοτικού και της Γ΄ Γυμνασίου.
- 34: Οι έξι πλευρές ενός εξαγώνου ορίζουν γραμμικές συναρτήσεις f_k· ζητείται η τιμή στο 1 του αθροίσματός τους f = f_1+…+f_6.
- 35: Το 9ο τεστ εξάσκησης (μεγάλοι) της ΕΜΕ: διαιρετότητες και τρίγωνα, ακολουθίες πρώτων, εγγράψιμο τετράπλευρο και γνωριμίες 300 μαθητών.
- 36: Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για κάθε μήνα της σχολικής χρονιάς 1999/2000 (Σεπτέμβριος–Μάιος).
- 37: Το χωρίο κάτω από την παραβολή y=Lx(2−x) περιστρέφεται γύρω από δύο άξονες· για ποιες τιμές του L τα δύο στερεά έχουν ίσους όγκους;
- 38: Βέλος ρίχνεται μέσα στο τρίγωνο με κορυφές (0,0), (0,4), (5,0)· ποια η πιθανότητα η τετμημένη του σημείου να είναι μικρότερη από την τεταγμένη;
- 39: Σε πλέγμα σημείων 9×8 ζητείται το άθροισμα των μηκών όλων των ευθύγραμμων τμημάτων με κλίση 1 ή −1 που ενώνουν δύο σημεία του.
- 40: Ραδιενεργή ουσία από 50 σε 40 γραμμάρια σε δύο χρόνια· πόση θα έχει απομείνει τέσσερα χρόνια αργότερα; Πρόβλημα πολλαπλής επιλογής.
- 41: Η ελληνική ομάδα στη JBMO 2023 κέρδισε δύο αργυρά και δύο χάλκινα μετάλλια· ονόματα, βαθμοί, cutoffs και συγχαρητήρια και στην Κύπρο.
- 42: Το 7ο τεστ εξάσκησης (μεγάλοι) της ΕΜΕ: ανισότητες σε [1/2,2], πρώτοι με 2p²−3p−1 κύβο, ισοσκελές τρίγωνο και «καλά» τετράγωνα σκακιέρας.
- 43: Μινιατούρα αυτοκινήτου σε κλίμακα 1/20 βάφεται με 1 ουγγιά μπογιάς· πόση μπογιά χρειάζεται το κανονικό αυτοκίνητο; Πρόβλημα πολλαπλής επιλογής.
- 44: Αν τρεις παραβολές με a₁>a₂>a₃ τέμνονται ανά δύο σε ακριβώς ένα σημείο, να αποδειχθεί ότι και οι τρεις περνούν από κοινό σημείο.
- 45: Πόσα ισόγωνα εξάγωνα με ακέραιες πλευρές, όλες τις γωνίες 120° και καμία πλευρά μεγαλύτερη από 6 υπάρχουν; Δίνονται δύο παραδείγματα.
- 46: Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για κάθε μήνα της σχολικής χρονιάς 1998/99 (Σεπτέμβριος–Μάιος).
- 47: Το 2ο τεστ εξάσκησης (μεγάλοι) της ΕΜΕ: (m+1)!+(n+1)!=m²n², ομοκυκλικά σημεία, πλήθος καλεσμένων σε δεξίωση και 1-1 συναρτήσεις στους ακεραίους.
- 48: Το 5ο τεστ εξάσκησης (μικροί) της ΕΜΕ: σύστημα τριών αγνώστων, συνευθειακά σημεία σε κύκλους, θέσεις επιβατών σε αεροπλάνο και μεταθέσεις.
- 49: Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του περιοδικού KöMaL για κάθε μήνα της σχολικής χρονιάς 1997/98 (Σεπτέμβριος–Μάιος).
