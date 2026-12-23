# md8 — ομάδα CD (posts 25–49)

Σενάρια ελέγχου: md8CD_*.py (scratchpad). Εικόνες latexrender: md8CD_lx/<md5>.png, φύλλα md8CD_sheet_<post>.png.

## 25 — Μέση αξία: «στη τσάντα»
OLD:
```
στη τσάντα είναι
```
NEW:
```
στην τσάντα είναι
```
Evidence: Ορθογραφία: «στην» πριν από τ (σύμφωνο στιγμιαίο). Λύση (md8CD_solve1.py): 50g+12s=30(g+s) ⇒ 10g=9s ⇒ ελάχιστα g=9, s=10, σύνολο 19 νομίσματα.

## 25 — Μέση αξία: «στη τσάντα»
OLD:
```
στη τσάντα του
```
NEW:
```
στην τσάντα του
```
Evidence: Ίδιο με το προηγούμενο.

## 26 — Πυθαγόρας: λατινικό B
OLD:
```
>B Δ<
```
NEW:
```
>Β Δ<
```
Evidence: Λατινικό «B» στο «B Δημοτικού» (πίνακας τάξεων) → ελληνικό «Β».

## 27 — Εύδημος: λατινικά T, I στον τίτλο
OLD:
```
ΜΑΘΗΜΑTIΚΗ
```
NEW:
```
ΜΑΘΗΜΑΤΙΚΗ
```
Evidence: Λατινικά T, I μέσα στη λέξη (U+0054, U+0049).

## 27 — Εύδημος: Θέμα 1Α, 5.8 = 5·8
OLD:
```
-5.8+
```
NEW:
```
-5\cdot8+
```
Evidence: md8CD_27.py: με 5·8 το Α=2024=2^3·11·23 (ακέραιος, ώστε να έχει νόημα το Γ «ανάλυση σε πρώτους παράγοντες»)· με δεκαδικό 5.8 βγαίνει 2058.2. Το Β=1380=2^2·3·5·23, ΜΚΔ=92, ΕΚΠ=30360. Η τελεία είναι το σύμβολο πολλαπλασιασμού του πρωτοτύπου.

## 27 — Εύδημος: «Β}»
OLD:
```
Β} Να
```
NEW:
```
Β) Να
```
Evidence: Τυπογραφικό: άγκιστρο αντί για παρένθεση (όπως Α), Γ), Δ)).

## 27 — Εύδημος: «τριrτλασιάζουμε»
OLD:
```
τριrτλασιάζουμε
```
NEW:
```
τριπλασιάζουμε
```
Evidence: Τυπογραφικό με λατινικό r.

## 27 — Εύδημος: «'Ενα»
OLD:
```
'Ενα παράδειγμα
```
NEW:
```
Ένα παράδειγμα
```
Evidence: Απόστροφος αντί για τονισμένο Έ.

## 27 — Εύδημος: Collatz
OLD:
```
Cvllatz
```
NEW:
```
Collatz
```
Evidence: Η εικασία του Collatz (λάθος OCR «Cvllatz»). Έλεγχος md8CD_27.py: η ακολουθία του 24 είναι 24,12,6,3,10,5,16,8,4,2,1· σειρές 8 όρων: 3 (5 άρτιοι, 3 περιττοί), 20 ή 21 (6 άρτιοι, 2 περιττοί), φθίνουσα 128,64,…,1.

## 27 — Εύδημος: «Α. Β. Γ»
OLD:
```
$Α. Β. Γ$
```
NEW:
```
$Α, Β, Γ$
```
Evidence: Οι τρεις στήλες απαριθμούνται με κόμματα (όπως $Α, Β, Γ, Δ$ στο Θέμα 4).

## 27 — Εύδημος: «0 κύριος»
OLD:
```
0 κύριος
```
NEW:
```
Ο κύριος
```
Evidence: Μηδέν (0) αντί για κεφαλαίο Ο (OCR).

## 27 — Εύδημος: «Θέλει»
OLD:
```
Αποστόλης Θέλει
```
NEW:
```
Αποστόλης θέλει
```
Evidence: Κεφαλαίο Θ μέσα στην πρόταση (OCR).

## 27 — Εύδημος: «Θα»
OLD:
```
πόσες λίρες Θα
```
NEW:
```
πόσες λίρες θα
```
Evidence: Ίδιο. Λύση Θ3 (md8CD_27.py): 5+10+15+20+25=75 ≤ 101 < 105, άρα 5 στήλες και περισσεύουν 26· 7Γ=101 αδύνατο σε ακεραίους (Β: δεν λέει αλήθεια).

## 27 — Εύδημος: «Μονάδες Ι» (Θ3)
OLD:
```
περισσέψουν;&nbsp;</div><div style="text-align: right;">Μονάδες Ι + 2 + 2 = 5
```
NEW:
```
περισσέψουν;&nbsp;</div><div style="text-align: right;">Μονάδες 1 + 2 + 2 = 5
```
Evidence: Λατινικό/ελληνικό Ι αντί για ψηφίο 1 (1+2+2=5).

## 27 — Εύδημος: «Μονάδες Ι» (Θ4)
OLD:
```
ίδιου χρώματος.&nbsp;</div><div style="text-align: right;">Μονάδες Ι + 2 + 2 = 5
```
NEW:
```
ίδιου χρώματος.&nbsp;</div><div style="text-align: right;">Μονάδες 1 + 2 + 2 = 5
```
Evidence: Ίδιο. Λύση Θ4: 6 ευθείες· 6+1+4·4=23· ⌈23/7⌉=4.

## 27 — Εύδημος: «Μονάδες1»
OLD:
```
Μονάδες1+1+1+2=5
```
NEW:
```
Μονάδες 1+1+1+2=5
```
Evidence: Λείπει κενό.

## 35 — Το πρωί για τη δουλειά: «ανά την ώρα»
OLD:
```
χιλιόμετρα ανά την ώρα
```
NEW:
```
χιλιόμετρα την ώρα
```
Evidence: Συντακτικό («ανά ώρα» ή «την ώρα»). Λύση md8CD_solve1.py: ο Μιχάλης φτάνει τον Πέτρο μετά από 8+16/19 ώρες = 8 ώρες 50,5 λεπτά ≈ 8 ώρες 51 λεπτά → απάντηση (β).

## 45 — 415 Θέματα: όνομα επιμελητή
OLD:
```
Μπάμπης Τσιρόπουλος
```
NEW:
```
Μπάμπης Τσιριόπουλος
```
Evidence: Το ίδιο το PDF του Drive (1UVc5Ru9TZ4ytpxg9J6GcTxtbTRkzwSOQ, 271 σελ., pdftotext σελ. 1): «Επιμέλεια: Μπάμπης Τσιριόπουλος». Περιέχει θέματα Γ.001–Γ.415.

## 48 — KöMaL 2004/2005: σύνδεσμοι Μαΐου → Απρίλιος
OLD:
```
May, 2005</div><div style="text-align: center;"><a href="https://www.komal.hu/feladat?a=honap&amp;h=200504&amp;t=mat
```
NEW:
```
May, 2005</div><div style="text-align: center;"><a href="https://www.komal.hu/feladat?a=honap&amp;h=200505&amp;t=mat
```
Evidence: Οι σύνδεσμοι του «May, 2005» έδειχναν h=200504 (Απρίλιος, διπλός). curl: https://www.komal.hu/feladat?a=honap&h=200505&t=mat&l=en → 200 text/html, τίτλος «KöMaL Problems in Mathematics, May 2005».

## 48 — KöMaL 2004/2005: φυσική Μαΐου
OLD:
```
h=200504&amp;t=fiz&amp;l=en">Problems in Physics</a></div>
</article>
```
NEW:
```
h=200505&amp;t=fiz&amp;l=en">Problems in Physics</a></div>
</article>
```
Evidence: curl: https://www.komal.hu/feladat?a=honap&h=200505&t=fiz&l=en → 200, τίτλος «KöMaL Problems in Physics, May 2005». (Όλοι οι άλλοι σύνδεσμοι #47/#48 ελέγχθηκαν: σωστός μήνας, 200· οι παλιές σελίδες verseny/2004-09…2005-02 δίνουν τίτλους «… September 2004» κ.λπ.)

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/06c21f8323c7d10a07efe9f58b211c99.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ"/>
```
NEW:
```
\(a_1,a_2,\ldots,a_{12}\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): a_1,a_2,...,a_{12}

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/98f13708210194c475687be6106a3b84.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(20\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('20')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/012eaf50f1a554629760e1514b56717d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\[\max\{a_1,a_2,\ldots,a_{12}\}-\min\{a_1,a_2,\ldots,a_{12}\}=20.\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): \max\{a_1,a_2,...,a_{12}\}-\min\{a_1,a_2,...,a_{12}\}=20.

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/314337c7fd148cf8e1a28648ecc7df35.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\((a_1,a_2,a_3,\ldots,a_{2011})\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('(a_1,a_2,a_3,...,a_{2011})')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/66e4f1586ef10ddcc6f173cc6121dd6f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(1,2,3,\ldots,2011\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('1,2,3,...,2011')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/eeac3b996bf94e6341fca0d3ffd0820a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(j,k\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('j,k')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8f81516f8ef9450509e0cfefea0d53fe.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(1\le j \lt k\le 2011\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): 1\le j<k\le 2011

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4b2d6455cabd9f9d1bea7982194050b3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(|a_j-j|=|a_k-k|\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('|a_j-j|=|a_k-k|')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6343b233d6b0a68586892eff118eb66e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(B, C\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('B, C')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(BC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BC')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b9f7c98eebd61c336d7b1d406db6e984.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(Q, P\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('Q, P')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4a4d58ea1a3c136422b6bb67e398e553.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(BQ=BA\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BQ=BA')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/288b617698c421f110f9598652e7303c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(CP=CA\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('CP=CA.')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/be22fbcbd168f783599ce827b75db6e6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(BP, CQ\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BP, CQ')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5dbc98dcc983a70728bd082d1a47546e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(S\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('S')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/852589ab9a432d1eb71d4611f94f7146.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(AP, AQ\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AP, AQ')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(BC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BC')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9650e38232df6baca3f56f4e36effe13.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\(M, N\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('M, N.')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a2c29192484301fa800100e16e494acf.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\(AS\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AS')==όνομα αρχείου

## 33 — 31ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<span style="color: white;"><span style="border-color: initial; border-image: initial; border-style: initial; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-stretch: inherit; font-variant-alternates: inherit; font-variant-east-asian: inherit; font-variant-numeric: inherit; font-variant-position: inherit; font-variation-settings: inherit; line-height: inherit;"><img style="background-color: #f6f6f6;border: 0px;color: #141414;font-family: &quot;Lucida Grande&quot;, &quot;Trebuchet MS&quot;, Verdana, Helvetica, Arial, sans-serif;font-feature-settings: inherit;font-kerning: inherit;font-optical-sizing: inherit;font-size: 13px;font-stretch: inherit;font-variant-alternates: inherit;font-variant-east-asian: inherit;font-variant-numeric: inherit;font-variant-position: inherit;font-variation-settings: inherit;line-height: inherit;padding: 0px;vertical-align: middle;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" align="absmiddle" alt="MN." src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ec660a3250415856da32e6441d61ae62.png" title="MN." /></span></span>
```
NEW:
```
\(MN\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('MN.')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2317793a8de61ab32c0f17adff9ea8d4.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ"/>
```
NEW:
```
\(x, y\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('x, y')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fbade9e36a3f36d3d676c1b808451dd7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(z\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('z')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ce843e8c2e5d1506b036f5cd12340d64.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(z^2=(x^2+1)(y^2-1)+n\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): z^2=(x^2+1)(y^2-1)+n

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/25d1f7cd17943c7c1286b36b2151265d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(n = 2006\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n = 2006')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5f82fbb0983be0bb2f92812e9dae7aa9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(n = 2007\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n = 2007')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5f4238afbd8792f5826e919e4ef8e1bd.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(O\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('O.')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(M\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('M')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(AC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AC')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(D\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('D')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e1354cc842cc323c307b3424ed3dfa81.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(A\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('A.')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1d43a61d31daf8523c598d4679150bd5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(OAM\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('OAM')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2ecda7a0252b442ac6ecf47462119f51.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(DM\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('DM')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a3247210b78ed64c3bed7c8cecd8e503.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(P\,(\neq M)\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): P\,(\neq M)

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/77991f438eb6eb01778542b6e147d2ec.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(B, O, P\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('B, O, P')==όνομα αρχείου

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/096b7935eba6030d2732788ee8cd5a42.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\[(x^4+3y^2)\sqrt{|x+2|+|y|}=4|xy^2|.\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): (x^4+3y^2)\sqrt{|x+2|+|y|}=4|xy^2|.

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a24543ee4fc93272662dbaf9da4fd12a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(1,2,\ldots,64\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): 1,2,...,64

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3dd573266cff1c668f26bb0e0bcd1e78.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(8\times 8\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): 8\times 8.

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/464bb56cf0511e5c702dbacd32b03a30.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\(3\times 3\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): 3\times 3

## 36 — 30ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dea37c2d8cd57d5248c8db1206ed7259.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 30ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\(145\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('145.')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dde189e713fc6dd76fedcc9c6f155100.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ"/>
```
NEW:
```
\(a,b,c \gt 0\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('a,b,c>0')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cbd99eaa49fd5909c13639377e61cefa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(a+b+c=3\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('a+b+c=3,')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cae3ee35a1ffed556896e62427ba2e98.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\[\frac{a^2+bc}{b+ca}+\frac{b^2+ca}{c+ab}+\frac{c^2+ab}{a+bc}\ge 3.\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): \frac{a^2+bc}{b+ca}+\frac{b^2+ca}{c+ab}+\frac{c^2+ab}{a+bc}\ge 3.

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1a58f249932a2915e61842f01ae0feca.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(n\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('n,')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a3cbe72badc6a5e482ba0d642aa689fa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(d(n)\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('d(n)')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d57f8a7e3dd0ef3f54432d8914c90691.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\[d(1008)+d(1009)+\ldots+d(2015).\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): d(1008)+d(1009)+...+d(2015).

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4a36100b73fedfc8bb96bc2e48d1eeeb.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(\widehat{C}=90^\circ\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): \widehat{C}=90^\circ

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(D\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('D')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e182ebbc166d73366e7986813a7fc5f1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(AD\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AD')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/834cb54b61bbed9d4296c995e4c5d8b2.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(CB\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('CB')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8d9c307cb7f3c4a32822a51922d1ceaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(N\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('N')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/71cf41f504c0f1cdd0e68965442cbfaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(CA+AD=CB\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('CA+AD=CB')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a85ba7c59afdc68aa300eccb8cbcd82b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(CN=2\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('CN=2')==όνομα αρχείου

## 40 — 27ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f0e830424544178301073a09bf236472.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(NB\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('NB')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/72b979851f2cb946a6569f0c46f86e1a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ"/>
```
NEW:
```
\(1,2,3,\ldots,n\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('1,2,3,...,n.')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8b36712362f306d073628f0fe78b5fac.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(22\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('22.')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/21a32232ea866682c393d2e470a2f328.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\[|36^k - 5^m|,\]
```
Evidence: md5 επαληθευμένο: hashlib.md5('|36^k - 5^m|,')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(k\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('k')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6f8f57715090da2632453988d9a1501b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(m\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('m')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/62998849b60e107f9c015888d7338525.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(ABCD\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABCD,')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(AC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AC')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/87a47565be4714701a8bc2354cbaea36.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(BD\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BD')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/096b5dbdd0efe5fdefa4e357e9a7225c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(E\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('E.')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/800618943025315f869e4e1f09471012.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(F\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('F')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4170acd6af571e8d0d59fdad999cc605.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(CD\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('CD')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b536d8bee23681a4e7abeccdf354e687.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(\angle CAF = \angle FAD\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\angle CAF = \\angle FAD.')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/06fa567b72d78b7e3ea746973fbbd1d5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(AF\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AF')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4e67af4d9f8ced24cc2feead828efbf6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(ED\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ED')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dfcf28d0734569a6a693bc8194de62bf.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(G\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('G')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/821f0633a687c306a9e33219dc6a67ae.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(EG=24\ \text{cm}\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): EG=24\ \text{cm}

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/51da60a928de41353fe42a3a8587c674.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(CF\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('CF.')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\(AB\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AB')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\(BC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BC')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb08ca4a7bb5f9683c19133a84872ca7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 22"/>
```
NEW:
```
\(ABCD\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABCD')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 23"/>
```
NEW:
```
\(E\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('E')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/800618943025315f869e4e1f09471012.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 24"/>
```
NEW:
```
\(F\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('F')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bfb0d73e365ada0d997b62c5c9802226.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 25"/>
```
NEW:
```
\(BE = BF\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BE = BF')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fc37fbde490e37c1258738a18b9aa4c7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 26"/>
```
NEW:
```
\(BN\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BN')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/42451d370b188bc4ed2a312be0bd3c49.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 27"/>
```
NEW:
```
\(BCE\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('BCE')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/67b0467160619da6264f59d11b0b9cef.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 28"/>
```
NEW:
```
\(\angle DNF = 90^{\circ}\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\angle DNF = 90^{\\circ}')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 29"/>
```
NEW:
```
\(n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7015440590904d38e35615ff0672d21c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 30"/>
```
NEW:
```
\(+1\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('+1')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d6ef9e4b79ec0696c1b692545e4df020.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 31"/>
```
NEW:
```
\(-1\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('-1.')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d3d9446802a44259755d38e6d163e820.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 32"/>
```
NEW:
```
\(10\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('10')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/36b8e1133a9d046fbd840f67896716b7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 33"/>
```
NEW:
```
\(0\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('0,')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c20ad4d76fe97759aa27a0c99bff6710.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 34"/>
```
NEW:
```
\(12\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('12')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4b6c6e6106b8933b98cdbbb388209294.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 35"/>
```
NEW:
```
\(0\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('0.')==όνομα αρχείου

## 42 — 26ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/36cb6ed5283e452800c275dd6934aecc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 36"/>
```
NEW:
```
\(n\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('n.')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69aef69712461f576488eb46dfcd0687.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ"/>
```
NEW:
```
\(\mathfrak{D}\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('\\mathfrak{D}')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2b1b4503186f7beafbe99972850c26e8.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(\mathfrak{D}\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): \mathfrak{D}

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c8758b517083196f05ac29810b924aca.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(2011\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('2011')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/500653ad0b2582e9ef022a9547979800.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(\mathfrak{D}\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): \mathfrak{D}.

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/36cb6ed5283e452800c275dd6934aecc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(n\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('n.')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f97aa2140513f71d93afd9f38f1486e7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(n\times n\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): n\times n

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/607acaa73c762411b20745149a11e90b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(n\times n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n\\times n')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7164f9d748c1b83ba6b563614b75a9bc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(4n\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('4n.')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ee380f3087822767aa0e74ac2bfc631b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(n+2\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): n+2

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6773d4b296bff8a0d98c243f16f94f3f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(n+4\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): n+4.

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/83878c91171338902e0fe0fb97a8c47a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(p\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('p')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7694f4a66316e53c8cdd9d9954bd611d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(q\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('q')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9aa636e360a04580e0ba25797c3f5cbc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(p\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('p.')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(k\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('k')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/382da15dfcfa571b3973cb5ae2223f76.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\(pq\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('pq')==όνομα αρχείου

## 44 — 26ο(;) ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f2b569b1b494e7968fefe9eb95354b1f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\[q^k+1-k.\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): q^k+1-k.

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9dd4e461268c8034f5c8564e155c67a6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ"/>
```
NEW:
```
\(x\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('x')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/415290769594460e2e485922904f345d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(y\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('y')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1e5e2bb2a30d5d096af78e28a0f83d89.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(x^3, y^3\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('x^3, y^3')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/205b7801d2d1c683bee12560d59679e6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(x + y\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('x + y')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9dd4e461268c8034f5c8564e155c67a6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(x\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('x')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/415290769594460e2e485922904f345d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(y\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('y')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f10bc3c94b77e1d6b9f98106daf335c1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(x,y\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('x,y')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/620b668b3d7b74e603b8bb632fbeef0a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(AC \gt BC\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): AC>BC

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5dbc98dcc983a70728bd082d1a47546e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(S\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('S')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(AB\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AB')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5dbc98dcc983a70728bd082d1a47546e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(S\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('S')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(D\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('D')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0d61f8370cad1d412f80b84d143e1257.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(C\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('C')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/68d5d0b47652f4e0c6a7870f145ca1a7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(\angle ACB+2\cdot\angle ACD=180^\circ\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): \angle ACB+2\cdot\angle ACD=180^\circ

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(E\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('E')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(D\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('D')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(AC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AC')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/606ea8f5cde5aec9439b9533d1a96251.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\(BC+CE=AE\)
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): BC+CE=AE

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\(n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('n')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ff6698c72a8cf674c467e275fb13c24e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 22"/>
```
NEW:
```
\[\left(\sum_{i=1}^n a_i^2\right)\left(\sum_{i=1}^n a_i\right)-\sum_{i=1}^n a_i^3\ge 6\prod_{i=1}^n a_i\]
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): \left(\sum_{i=1}^n a_i^2\right)\left(\sum_{i=1}^n a_i\right)-\sum_{i=1}^n a_i^3\ge 6\prod_{i=1}^n a_i

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/aaa54a2f160170858fbe1f4ac3f96900.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 23"/>
```
NEW:
```
\(a_1, \dots, a_n\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('a_1, \\dots, a_n')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2838023a778dfaecdc212708f721b788.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 24"/>
```
NEW:
```
\(51\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('51')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8f885610bb42e76530f8902d55629b72.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 25"/>
```
NEW:
```
\(100\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('100.')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 26"/>
```
NEW:
```
\(k\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('k')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3aa40b0976d29660c0cc644943fa56ae.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 27"/>
```
NEW:
```
\(1\le k\le 99\),
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): 1\le k\le 99,

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 28"/>
```
NEW:
```
\(k\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('k')==όνομα αρχείου

## 46 — 24ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a4dad82373f7c013946625ce5eaa78f8.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ - Εικόνα 29"/>
```
NEW:
```
\(100-k\).
```
Evidence: διαβάστηκε καθαρά από την εικόνα latexrender (κατέβηκε στο md8CD_lx/, md5 όχι ταυτίσιμο με τις δοκιμασμένες παραλλαγές): 100-k.

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0cc175b9c0f1b6a831c399e269772661.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ"/>
```
NEW:
```
\(a\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('a')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4dc877f14ffd5c138e5915abda34a4e6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\[x(x+1)^3=(2x+a+1)(x+a)\]
```
Evidence: md5 επαληθευμένο: hashlib.md5('x(x+1)^3=(2x+a+1)(x+a)')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ac8242942174ddadc98c2d81e968d8e7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(3m\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('3m')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f35406ba562b1b41cbaefc8e3d482ad1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(1, 1, 1, 2, 2, 2, 3, 3, 3, \ldots, m, m, m\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('1, 1, 1, 2, 2, 2, 3, 3, 3, \\ldots, m, m, m,')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c9f0f895fb98ab9159f51fd0297e236d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(8\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('8')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6f8f57715090da2632453988d9a1501b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(m\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('m')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4b5b9eab089a2e0ff9b286f012e61feb.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(ABC\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC.')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f186217753c37b9b9f958d906208506e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(O\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('O')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dd7536794b63bf90eccfd37f9b147d7f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(I\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('I')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0767b300f51e7be192a41bcad3bc775c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(ABC\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC, ')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4b2eee93fecf3566109def18c70b4f24.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(D,  E\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('D,  E')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(A\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('A')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d6f81c56fe7a3129122604426390ebda.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(B\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('B,')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3ba0f40775d6d6ace27ef929f5be3cdf.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(CI\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('CI')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('ABC')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/203b72e01aead089a31554ab7f19520e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(K\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('K,')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e0aa021e21dddbd6d8cecec71e9cf564.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(OK\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('OK')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(AB\)
```
Evidence: md5 επαληθευμένο: hashlib.md5('AB')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b69137a4d7f1bc5b9fa27e655151af34.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\(P\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('P.')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dd61b542448a8f0c384b3cc67d3d7f77.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\(OK = IK\),
```
Evidence: md5 επαληθευμένο: hashlib.md5('OK = IK,')==όνομα αρχείου

## 49 — 22ο ΤΕΣΤ: εικόνα latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3f371234a61986b4aa893d82ef443f85.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ - Εικόνα 22"/>
```
NEW:
```
\(DEP\).
```
Evidence: md5 επαληθευμένο: hashlib.md5('DEP.')==όνομα αρχείου

## IMG 32
```
Με πόσους τρόπους μπορεί κάποιος να επιλέξει 3 βιβλία Χημείας και 2 βιβλία Φυσικής από 7 διαφορετικά βιβλία Χημείας και 5 διαφορετικά βιβλία Φυσικής;
```
Answer: \(\binom{7}{3}\cdot\binom{5}{2}=35\cdot 10=350\) τρόποι (md8CD_solve1.py).

## IMG 38
```
\[\log_3\sqrt[4]{\frac{1}{81}\sqrt[8]{x\sqrt{\frac{729}{81^{0.5}}}}}=-\frac{7}{8}\]
```
Answer: \(x=9\), άρα το άθροισμα των ψηφίων είναι \(9\) — απάντηση (γ) (sympy, md8CD_solve1.py).

## IMG 39
```
\[\sqrt{3x}\left(1+\frac{1}{x+y}\right)=2\]
\[\sqrt{7y}\left(1-\frac{1}{x+y}\right)=4\sqrt{2}\]
```
Answer: \(x=\frac{11+4\sqrt{7}}{21},\ y=\frac{22+8\sqrt{7}}{7}\) (μοναδική λύση· nsolve από πολλά σημεία εκκίνησης + ακριβής επαλήθευση, md8CD_solve39.py).

## DEAD 37
Το μόνο περιεχόμενο είναι μια εικόνα-σύνδεσμος προς την προκήρυξη του 84ου «Θαλή» στο http://www.hms.gr/sites/default/files/subsites/competitions/2023/84TH_SITE_PROKIRIXI%20EME.pdf → 404. Αναζήτηση στο hms.gr (wp-json/wp/v2/media?search=84TH / PROKIRIXI / prokirixi / EME / egkyklios, δοκιμές /wp-content/uploads/2023/02|10/84TH_SITE_PROKIRIXI…pdf → 404) δεν βρήκε την προκήρυξη· το hms.gr έχει μόνο τα θέματα-λύσεις (https://hms.gr/wp-content/uploads/2025/07/themata_lyseis_THALH_04_11_2023_final.pdf, 200 application/pdf), που ήδη καλύπτει η #31. Ανακοίνωση για διαγωνισμό που έχει γίνει, χωρίς ζωντανό περιεχόμενο → DEAD (εναλλακτικά DUP 31 37: KEEP 31, DELETE 37).

## DUP 41 g41:2896867978792059804
Ίδιο βιβλίο («Challenging Mathematical Problems: 1000 Solved Problems for Bachelor's Entrances», T. Chakraborty), μόνο εξώφυλλο + «κάντε κλικ». Η #41 δείχνει σε Drive PDF που ζει (1DENormNlv7VTBHE7ows7-lxHse63kVw-, 200, PDF 350 σελ., σελ. 1 «CHALLENGING MATHEMATICAL PROBLEMS … By Tanujit Chakraborty»)· η g41 δείχνει στο https://www.ctanujit.org/uploads/2/5/3/9/25393293/bs_book.pdf → 404. KEEP 41, DELETE g41:2896867978792059804 (ή αλλαγή του συνδέσμου της g41 στο Drive της #41).

## RELINK 26
http://www.hms.gr/pythagoras/index.html -> https://hms.gr/%cf%80%cf%85%ce%b8%ce%b1%ce%b3%cf%8c%cf%81%ce%b1%cf%82/
(παλιό → 404· νέο → 200 text/html, σελίδα «Πυθαγόρας - Ελληνική Μαθηματική Εταιρεία» του διαγωνισμού, με προκήρυξη, οργάνωση και «YLIKO_EXETASHS.pdf» = ύλη· βρέθηκε με hms.gr/wp-json/wp/v2/pages?search=Πυθαγόρας)

## DEADLINKS 26
http://www.hms.gr/?q=node/1653
https://www.mathkar.gr/%CE%BC%CE%B9%CE%BA%CF%81%CF%8C%CF%82-%CE%B5%CF%85%CE%BA%CE%BB%CE%B5%CE%AF%CE%B4%CE%B7%CF%82/
(το πρώτο ανακατευθύνεται στην αρχική σελίδα του hms.gr — το υλικό του περιοδικού «Πυθαγόρας» δεν υπάρχει πια εκεί· το δεύτερο 404. Όλα τα άλλα 23 links της #26 (mathkar PDF, bit.ly/cutt.ly/forms.gle → Google Forms) δίνουν 200.)

## TITLE 28: ΕΜΕ Παράρτημα Χανίων: 11ος Διαγωνισμός Μαθηματικών Α΄ Γυμνασίου «ΣΤΑΜΑΤΗΣ ΜΠΑΤΣΗΣ» [2023 - 24]
## TITLE 29: ΕΜΕ Παράρτημα Ημαθίας: 15ος Ημαθιώτικος Διαγωνισμός Μαθηματικών Α΄ Γυμνασίου «ΥΠΑΤΙΑ» [2023 - 24]
## TITLE 30: ΕΜΕ Βοιωτίας: 13ος Διαγωνισμός Μαθηματικών Α΄ Γυμνασίου «ΕΥΑΓΓΕΛΟΣ ΣΤΑΜΑΤΗΣ Ι» [2023 - 24]
## TITLE 31: 84ος Πανελλήνιος Μαθηματικός Διαγωνισμός «ΘΑΛΗΣ» (2023-2024) - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ
## TITLE 32: 🏅 Διαγωνισμοί: Με πόσους τρόπους επιλέγουμε 3 βιβλία Χημείας και 2 Φυσικής;
## TITLE 33: Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 31ο ΤΕΣΤ
## TITLE 34: ΕΜΕ Παράρτημα Σερρών: 84ος Διαγωνισμός «ΘΑΛΗΣ» και 5ος Διαγωνισμός «ΔΙΟΦΑΝΤΟΣ» (4/11/2023)
## TITLE 35: Το πρωί για τη δουλειά: πότε θα φτάσει ο Μιχάλης τον Πέτρο;
## TITLE 36: Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 30ό ΤΕΣΤ
## TITLE 38: 🧮 Άλγεβρα: Άθροισμα ψηφίων της λύσης λογαριθμικής εξίσωσης με ριζικά
## TITLE 39: Σύστημα άρρητων εξισώσεων με δύο αγνώστους
## TITLE 40: Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 27ο ΤΕΣΤ
## TITLE 42: Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ
## TITLE 43: Προβλήματα για μαθητές του Δημοτικού. Προετοιμασία για τον μαθηματικό διαγωνισμό «Πυθαγόρας»
## TITLE 44: Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 26ο ΤΕΣΤ
## TITLE 45: ΕΜΕ: 415 θέματα από τους διαγωνισμούς των παραρτημάτων για την Α΄ Γυμνασίου (με λύσεις)
## TITLE 46: Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 24ο ΤΕΣΤ
## TITLE 49: Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - 22ο ΤΕΣΤ
(28/29/30/45: >100 χαρακτήρες· 30, 31: τελικό κενό/διπλό κενό· 37, 43: διπλό κενό· Αρχιμήδης >100. Για το 36 το «30ό» μπορεί να μείνει «30ο» όπως στα άλλα.)

## UNVERIFIED
* #42 / #44: και οι δύο έχουν τίτλο «… - 26ο ΤΕΣΤ» (44: 16/10/2023, 42: 18/10/2023). Η σειρά ημερομηνιών (22ο 10/10, 23ο mo6 13/10, 24ο 14/10, ;; 16/10, ;; 18/10, 27ο 19/10, 28ο mo6 24/10, 30ό 27/10, 31ο 30/10) δείχνει ότι η #44 είναι μάλλον το 25ο ΤΕΣΤ. Δεν επιβεβαιώθηκε: η σελίδα-ετικέτα του mathematica.gr είναι πίσω από Cloudflare challenge (curl → «Just a moment…»), WebSearch («Τεστ Εξάσκησης 25 κουαρτέτο "2011 άλλες ευθείες"») χωρίς αποτέλεσμα. Τα θέματα των δύο posts είναι διαφορετικά (όχι DUP).
* #36 ΘΕΜΑ 4ο: «υπάρχει υποπίνακας 3×3 … άθροισμα μεγαλύτερο του 145» είναι σωστό αλλά τετριμμένο (4 ξένοι 3×3 υποπίνακες έχουν άθροισμα ≥ 1+…+36=666, άρα κάποιος ≥ 166,5 — md8CD_36.py)· ίσως το πρωτότυπο έχει άλλο αριθμό/μέγεθος. WebSearch στο mathematica.gr («1,2,...,64 πίνακα 8×8 υποπίνακας 3×3 άθροισμα μεγαλύτερο») δεν βρήκε το πρωτότυπο. Αφήνεται ως έχει.
* #27: δεν βρέθηκε επίσημο PDF του 14ου «Εύδημου» 2023 (WebSearch, μόνο αρχείο 2010–2019)· η διόρθωση 5.8→5·8 στηρίζεται στον υπολογισμό (μόνο έτσι το Α είναι ακέραιος).
* Οι 25 εικόνες latexrender με ένδειξη «read» δεν ταυτίστηκαν με md5 (δοκιμάστηκαν παραλλαγές ... / \ldots / \dots, κενά, \le/\leq κ.λπ.)· διαβάστηκαν καθαρά από τις εικόνες (md8CD_sheet_<post>.png).

## NOTES (μαθηματικός έλεγχος — όλα σωστά, καμία δοθείσα απάντηση λάθος)
* #25 — 19 νομίσματα (9 χρυσά, 10 ασημένια). 32: 350. 35: (β) 8 ώρες 51 λεπτά. 38: (γ) 9. 39: λύση όπως στο IMG.
* #27 — Α=2024, Β=1380, ΜΚΔ 92, ΕΚΠ 30360· Θ2–Θ4 όπως στα Evidence.
* #33 — Θ1 α) 11 κενά ≥ d και άθροισμα d+19 ⇒ d=1· β) {0,…,10,20} δίνει όλες τις διαφορές 1–20 (md8CD_33.py). Θ2: Σ|a_i−i| ≡ Σ(a_i−i)=0 (mod 2), ενώ 0+1+…+2010=2021055 περιττός. Θ3: n_min=115 (φράγμα (2/3)·240−(1/3)·135=115 και κατασκευή με το σχέδιο 2-(6,3,2) + 105 μαθητές σε 2 μαθήματα, md8CD_33.py). Θ4: αριθμητικός έλεγχος, η AS διχοτομεί το MN.
* #36 — Θ1 n=2006 έχει λύσεις π.χ. (4,6,51)· n=2007 αδύνατο mod 8. Θ2 συνευθειακά (αριθμητικά). Θ3 λύσεις (0,0), (−2,0), (−2,±4).
* #40 — Θ1 ελάχιστο 3 (a=b=c=1). Θ2 ισχύει για περιττό πλήθος (για n=4, 6 υπάρχουν αντιπαραδείγματα· 2021 περιττός — εντάξει). Θ3 άθροισμα = 1008² = 1016064. Θ4 Â=60°, NB=4.
* #42 — Θ1 τρεις λύσεις: (n=42, έσβησε 1), (43, 22), (44, 44). Θ2 ελάχιστο 11 (k=1, m=2). Θ3α CF=48 cm, Θ3β ∠DNF=90°. Θ4 μέγιστο n=15 (brute force).
* #44 — Θ1 n=2012 ή 4022. Θ2 μέγιστο n=4 (5×5 αδύνατο, brute force), μέγιστος αριθμός μαύρων 9. Θ4 ελέγχθηκε για μικρά p, q.
* #46 — Θ1 όχι για μη θετικούς (π.χ. x=∛2, y=−∛2). Θ2 α), β) αριθμητικά. Θ3 μόνο n=3. Θ4 τυχαίοι έλεγχοι ΟΚ.
* #49 — Θ1 x(x+1)³−(2x+a+1)(x+a)=(x²−a)(x²+3x+1+a) ⇒ 0<a<5/4, a≠1/4, a≠1. Θ2 το {1,…,28} χρωματίζεται, το {1,…,29} όχι. Θ3 m_min=11 (κάθε κουτί χρειάζεται ≥4 αριθμούς ⇒ m≥⌈32/3⌉=11· κάλυψη του K8 με 11 τρίγωνα βρέθηκε, md8CD_49b.py). Θ4 Ĉ=60° και το DEP είναι ισόπλευρο (γωνίες 60°).
* Drive: 28 (Χανιά «Σταμάτης Μπάτσης» 4/11/2023, ελέγχθηκε το PDF), 29 («ΘΕΜΑΤΑ 15ου Διαγωνισμού Υπατία 2023»), 30 («ΕΥΑΓΓΕΛΟΣ ΣΤΑΜΑΤΗΣ Ι (2023)»), 31 («THALIS 2023_24_Ekfoniseis_04_11_2023.pdf»), 41, 43, 45 — όλα 200 με σωστό τίτλο. #31 λύσεις ma8imatikos.gr → 200 PDF. mathematica.gr: Cloudflare (δεν ελέγχεται)· τα links ετικέτας στα τεστ είναι διπλά κωδικοποιημένα (%25CE…), ίσως σπασμένα. AoPS: bot block.
* #34 — η 2η εικόνα είναι emoji ρολογιού του Facebook (static.xx.fbcdn.net) σε μορφή block έως 340px — διακοσμητικό, μπορεί να αφαιρεθεί.
* DUP: #31 (θέματα + λύσεις), #34 (αφίσα Σερρών) και #37 (προκήρυξη) έχουν διαφορετικό περιεχόμενο· δεν βρέθηκαν διπλότυπα των προβλημάτων σε άλλες παρτίδες (grep σε batches/*: Black Jack, Πέτρος φεύγει, κουαρτέτο, Ευρύμαχος, λέσχη διαβάσματος, hashes latexrender, Drive ids). KöMaL 2004/05 και 2005/06: μοναδικά.

## DESC
- 25: Πρόβλημα μέσης αξίας: χρυσά νομίσματα των 50 € και ασημένια των 12 € με μέση αξία 30 €. Ποιος είναι ο ελάχιστος αριθμός νομισμάτων;
- 26: Υλικό προετοιμασίας για τον διαγωνισμό «Πυθαγόρας»: θεωρία, θέματα προηγούμενων ετών και ερωτήσεις με αυτόματη βαθμολόγηση ανά τάξη.
- 27: Όλα τα θέματα του 14ου Διαγωνισμού Μαθηματικών Α΄ Γυμνασίου «Ο Εύδημος» του παραρτήματος Δωδεκανήσου της ΕΜΕ (4 Νοεμβρίου 2023).
- 28: Τα θέματα του 11ου Τοπικού Διαγωνισμού Μαθηματικών Α΄ Γυμνασίου «Σταμάτης Μπάτσης» του παραρτήματος Χανίων της ΕΜΕ (2023), σε PDF.
- 29: Τα θέματα του 15ου Ημαθιώτικου Διαγωνισμού Μαθηματικών Α΄ Γυμνασίου «Υπατία» του παραρτήματος Ημαθίας της ΕΜΕ (2023), σε PDF.
- 30: Τα θέματα του 13ου Βοιωτικού Διαγωνισμού Μαθηματικών Α΄ Γυμνασίου «Ευάγγελος Σταμάτης Ι» της ΕΜΕ Βοιωτίας (2023), σε PDF.
- 31: Τα θέματα του 84ου Πανελλήνιου Μαθηματικού Διαγωνισμού «Θαλής» (4 Νοεμβρίου 2023) σε PDF, με σύνδεσμο για τις λύσεις.
- 32: Συνδυαστική: με πόσους τρόπους διαλέγουμε 3 από 7 βιβλία Χημείας και 2 από 5 βιβλία Φυσικής;
- 33: Το 31ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: διαφορές ακεραίων, αναδιάταξη, λέσχη διαβάσματος και γεωμετρία ορθογωνίου τριγώνου.
- 34: Η ΕΜΕ Σερρών ανακοινώνει τον 84ο «Θαλή» και τον 5ο τοπικό διαγωνισμό «Διόφαντος» για την Α΄ Γυμνασίου, Σάββατο 4 Νοεμβρίου 2023.
- 35: Ο Πέτρος οδηγεί με 20 km/h και ο Μιχάλης ξεκινά 3 ώρες μετά με ταχύτητες 15, 18, 21, … km/h. Πότε θα τον φτάσει;
- 36: Το 30ό τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: διοφαντική εξίσωση, συνευθειακά σημεία, εξίσωση με ρίζα και πίνακας 8×8.
- 38: Λογαριθμική εξίσωση με εμφωλευμένα ριζικά: βρείτε τον x και το άθροισμα των ψηφίων του, με έξι επιλογές απάντησης.
- 39: Να λυθεί ένα σύστημα δύο άρρητων εξισώσεων με αγνώστους x και y, που περιέχουν τις ρίζες των 3x και 7y.
- 40: Το 27ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: ανισότητα, γνωριμίες σε πάρτι, μέγιστος περιττός διαιρέτης και ορθογώνιο τρίγωνο.
- 41: Το βιβλίο «Challenging Mathematical Problems» με 1000 λυμένα προβλήματα για εισαγωγικές εξετάσεις, σε PDF· κάντε κλικ στην εικόνα.
- 42: Τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: σβησμένος αριθμός, ελάχιστο του |36^k−5^m|, τετράγωνα και ακολουθίες ±1.
- 43: Επίλυση προβλημάτων στο Δημοτικό: φυλλάδιο σε PDF για την προετοιμασία των μαθητών για τον διαγωνισμό «Πυθαγόρας».
- 44: Τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: ευθείες που τέμνονται, χρωματισμός πίνακα, χρώματα ακεραίων και διαιρετότητα.
- 45: Συλλογή 415 θεμάτων από τους διαγωνισμούς των παραρτημάτων της ΕΜΕ για την Α΄ Γυμνασίου, με τις λύσεις τους, σε PDF.
- 46: Το 24ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: ρητοί αριθμοί, μέσο τόξου, ανισότητα αθροισμάτων και 51 ακέραιοι σε ευθεία.
- 47: Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του διαγωνισμού του KöMaL για τη χρονιά 2005/2006, μήνα προς μήνα.
- 48: Σύνδεσμοι για τα προβλήματα Μαθηματικών και Φυσικής του διαγωνισμού του KöMaL για τη χρονιά 2004/2005, μήνα προς μήνα.
- 49: Το 22ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών: εξίσωση με παράμετρο, χρωματισμός ακεραίων, μπάλες σε κουτιά και γεωμετρία.
