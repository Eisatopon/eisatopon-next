# mo8 — ομάδα AB (αναρτήσεις 0–24)

Τι επαληθεύτηκε και πώς: IMO 2022 (#7) και IMO 2019 (#23) με τις επίσημες σελίδες του imo-official (editions/2022: «Oslo, Norway · July 6 - 16 | 104 | Countries»· results/team/year/2022 και 2019 για Κύπρο/Ελλάδα, όπου τα G/S/B/HM ταιριάζουν με τον τίτλο της #23 και με τον πίνακα της εικόνας). Τόπος της BMO 2022 (#8) από τη Wikipedia. Στο riddle #5 υπολογίστηκε με greedy και με εξαντλητική αναζήτηση η απάντηση 9781920 (η ανάρτηση δεν δίνει απάντηση· mo8AB_p5.py). Τα ISBN της #6: έλεγχος checksum για όλα τα 38. Για την IMO SL 1999 (#21) έγινε brute force για τα A6 και C1, υπολογισμός των C3 και N4, αριθμητικοί έλεγχοι για τα G1, G2 και G5, αντιπαράδειγμα για το C6 και σύγκριση με τις σελίδες λύσεων του Kalva που συνδέει η ίδια ανάρτηση. Για τη BMO 2020 (#16) μεταγράφηκαν οι 38 εικόνες latexrender (29 διαφορετικές) με έλεγχο md5 (28 VERIFIED, 1 READ)· έγινε αριθμητικός έλεγχος του Π1 (με AB = AC η πρόταση ισχύει: απόκλιση 0.0· με AB ≠ AC δεν ισχύει) και brute force του Π2 ως n=9 (μοναδική λύση f(n)=n³). Δειγματοληπτικοί αριθμητικοί έλεγχοι έγιναν στις #9 και #18. Ελέγχθηκαν όλοι οι σύνδεσμοι Drive, YouTube και pdf. Οι τίτλοι ελέγχθηκαν για μήκος, κενά και μικτή γραφή (ελληνικοί και λατινικοί χαρακτήρες). Η αναζήτηση διπλοτύπων έγινε σε όλα τα batches. Κάθε OLD ελέγχθηκε με content.count(OLD)==1 και οι διορθώσεις μιας ανάρτησης δεν επικαλύπτονται.


## 3 — Περιττό «l» μετά το «here»
OLD:
```
<b style="box-sizing: border-box;">here</b>l</a>
```
NEW:
```
<b style="box-sizing: border-box;">here</b></a>
```
Evidence: Ορθογραφικό: το ορατό κείμενο είναι «See herel» (το «l» είναι υπόλειμμα αντιγραφής μέσα στον σύνδεσμο).

## 3 — its → it's
OLD:
```
its definitely this one
```
NEW:
```
it's definitely this one
```
Evidence: Γραμματικό λάθος (it is = it's).

## 3 — Περιττή απόστροφος
OLD:
```
Proofs that Really Count (The Art of Combinatorial Proof)'</i>
```
NEW:
```
Proofs that Really Count (The Art of Combinatorial Proof)</i>
```
Evidence: Υπόλειμμα wiki-markup (μονή απόστροφος στο τέλος του τίτλου).

## 3 — Περιττή απόστροφος
OLD:
```
Hungarian Problem Book'</i>
```
NEW:
```
Hungarian Problem Book</i>
```
Evidence: Υπόλειμμα wiki-markup (μονή απόστροφος στο τέλος του τίτλου).

## 3 — Περιττά εισαγωγικά
OLD:
```
- ''<i style="box-sizing: border-box;">Masum Bilal and Amir Hossein Parvardi"</i>
```
NEW:
```
- <i style="box-sizing: border-box;">Masum Bilal and Amir Hossein Parvardi</i>
```
Evidence: Υπόλειμμα wiki-markup ('' πριν και " μετά τα ονόματα).

## 3 — Ceremona → Cremona
OLD:
```
Luigi Ceremona
```
NEW:
```
Luigi Cremona
```
Evidence: en.wikipedia Luigi_Cremona: «His manual ''Graphical [[Statics]]'' and his ''Elements of Projective Geometry'' ... were published in English by the [[Clarendon Press]].» και «'''Antonio Luigi Gaudenzio Giuseppe Cremona'''».

## 3 — Posamenter → Posamentier
OLD:
```
Alfred S. Posamenter, Charles T. Salkind
```
NEW:
```
Alfred S. Posamentier, Charles T. Salkind
```
Evidence: en.wikipedia Alfred_S._Posamentier: «'''Alfred S. Posamentier''' (born October 18, 1942)» και «* Challenging Problems in Geometry (Dover, 1996)». Η ίδια ανάρτηση γράφει αλλού «Alfred S. Posamentier».

## 3 — Venkatchala → Venkatachala
OLD:
```
B.J. Venkatchala
```
NEW:
```
B.J. Venkatachala
```
Evidence: Η ίδια ανάρτηση γράφει τον ίδιο συγγραφέα «B. J. Venkatachala» (Inequalities An Approach Through Problems).

## 5 — Διπλό κενό
OLD:
```
Regional Olympiad of&nbsp; Honduras
```
NEW:
```
Regional Olympiad of Honduras
```
Evidence: Διπλό κενό (&nbsp; + κενό).

## 6 — Λάθος ISBN (Klamkin, IMO 1978-1985)
OLD:
```
ISBN 088386631X
```
NEW:
```
ISBN 088385631X
```
Evidence: mo8AB_isbn.py: από τα 38 ISBN-10 της ανάρτησης μόνο το 088386631X αποτυγχάνει στο checksum («088386631X 5», δηλ. άθροισμα mod 11 = 5)· το 088385631X δίνει «0» (έγκυρο) και έχει το πρόθεμα 0-88385 της MAA που έχουν και τα άλλα βιβλία MAA της λίστας (0883856190, 0883856344, 0883853167, 0883858037).

## 7 — διεξήχθει → διεξήχθη
OLD:
```
Ο διαγωνισμός διεξήχθει στις
```
NEW:
```
Ο διαγωνισμός διεξήχθη στις
```
Evidence: Ορθογραφικό (αόριστος του «διεξάγομαι»: διεξήχθη). Τα υπόλοιπα στοιχεία επαληθεύτηκαν: imo-official editions/2022 «Oslo, Norway · July 6 - 16 | 104 | Countries»· results/team/year/2022 «Cyprus | CYP | 67 | 85 | 41 | 14 | 0 | 23 | 7 | 0 | 5 | Andreas Philippou | Theoklitos Para…» (67η θέση, 5 HM, αρχηγός/υπαρχηγός όπως στο κείμενο).

## 9 — Ανακατεμένο κείμενο (545, προβλήματα 10–11) [1/2]
OLD:
```
After $n$ steps, there is remain number is always greater than
```
NEW:
```
After $n$ steps, there is only one number on the board. Show that the remaining number is always greater than
```
Evidence: Η φράση «only one number on the board. Show that the» έχει μετακινηθεί στο επόμενο πρόβλημα (εκεί διαβάζεται «which satisfy only one number on the board. Show that the $$…$$»): αποκατάσταση της σειράς· το ίδιο πρόβλημα στο lt1/353613905352436813: «Write \(1,2,\ldots,3n+1\) on a board. At each of \(n\) steps, erase four numbers … Prove the final number exceeds».

## 9 — Ανακατεμένο κείμενο (545, προβλήματα 10–11) [2/2]
OLD:
```
which satisfy only one number on the board. Show that the $$
```
NEW:
```
which satisfy $$
```
Evidence: Βλ. προηγούμενη διόρθωση.

## 9 — ∀∀
OLD:
```
\,\forall \forall x, y
```
NEW:
```
\,\forall x, y
```
Evidence: Διπλό σύμβολο ∀.

## 9 — Give → Given
OLD:
```
Give a trapezium
```
NEW:
```
Given a trapezium
```
Evidence: Ορθογραφικό (όπως όλα τα άλλα «Given …»).

## 9 — repectively
OLD:
```
repectively be the points
```
NEW:
```
respectively be the points
```
Evidence: Ορθογραφικό.

## 17 — Ελληνικά Μ, Ο στο alt «IΜΟ»
OLD:
```
alt="50th IΜΟ
```
NEW:
```
alt="50th IMO
```
Evidence: unicodedata: «I» LATIN CAPITAL LETTER I, «Μ» GREEK CAPITAL LETTER MU, «Ο» GREEK CAPITAL LETTER OMICRON.

## 17 — Typo / αγγλικό κείμενο
OLD:
```
Click on thw image.
```
NEW:
```
Κάντε κλικ στην εικόνα.
```
Evidence: «thw» = typo· η #19 χρησιμοποιεί «Κάντε κλικ στην εικόνα.» Ο σύνδεσμος της εικόνας (pdf στο mathveryyear.wordpress.com) απαντά 206 application/pdf.

## 20 — Αριστοτέλειου → Αριστοτελείου
OLD:
```
του Αριστοτέλειου Πανεπιστημίου
```
NEW:
```
του Αριστοτελείου Πανεπιστημίου
```
Evidence: Ορθογραφικό (γενική: Αριστοτελείου Πανεπιστημίου). Οι ημέρες της εβδομάδας επαληθεύτηκαν: 4/3/2020 Wednesday, 5/3/2020 Thursday, 7/3/2020 Saturday (python datetime).

## 23 — Ελληνικά Ι, Μ, Ο στο alt «ΙΜΟ»
OLD:
```
alt="60η ΙΜΟ
```
NEW:
```
alt="60η IMO
```
Evidence: Και τα τρία γράμματα του «ΙΜΟ» είναι ελληνικά (G,G,G)· το ακρωνύμιο είναι λατινικό (η #24 γράφει «IMO 2019»). Τα αποτελέσματα επαληθεύτηκαν: imo-official results/team/year/2019: «Greece | HEL | 40 | 112 | 42 | 15 | 0 | 34 | 19 | 2 | 1 | 2 | 3» (στήλες Rank, Points, P1–P6, G κενό, S=1, B=2, HM=3), ίδια με τον πίνακα της εικόνας.

## 21 — C3: λείπουν οι ερωτήσεις
OLD:
```
Answer the following questions concerning this process.
```
NEW:
```
How many flies does the chameleon catch before his first rest of \(9\) minutes?
How many minutes (in total) does the chameleon rest before catching fly \(98\)?
How many flies has the chameleon caught after \(1999\) total minutes of rest?
```
Evidence: Εκφώνηση από τη σελίδα λύσης της ίδιας ανάρτησης (prase.cz/kalva/short/soln/sh99c3.html): «How many flies does the chameleon catch before his first rest of 9 minutes? How many minutes (in total) does the chameleon rest before catching fly 98? How many flies has the chameleon caught after 1999 total minutes of rest? … Answer: 510, 312, 462.» Υπολογισμός mo8AB_sl99.py (rest(n)=πλήθος 1 στο δυαδικό του n, που ικανοποιεί τους κανόνες): «flies before: 510», «total rest before fly 98: 312», «flies caught after 1999 minutes 462».

## 21 — C6: λείπει η διαφορά m+n (η πρόταση όπως γράφεται είναι ψευδής)
OLD:
```
\(a-b=m\), \(a-b=n\), or \(a-b=m-n\).
```
NEW:
```
\(a-b\) is equal to \(m\), \(n\), \(m+n\) or \(m-n\).
```
Evidence: Αντιπαράδειγμα (mo8AB_sl99.py): m=1, n=3 (διακεκριμένοι περιττοί, m+n≠0)· χρωματισμός κατά το υπόλοιπο mod 4 (4 χρώματα): «C6 diffs {1, 3, -2} any ≡0 mod 4: False», άρα κανένα ζεύγος ίδιου χρώματος δεν έχει διαφορά 1, 3 ή −2· αντίθετα «m+n mod4 0». Kalva sh99c6: «a - b = m, n m + n or m - n».

## 21 — G5: αόριστη εκφώνηση
OLD:
```
Certain circles through pairs of vertices orthogonal to the incircle
define triangle \(A'B'C'\).
```
NEW:
```
The circle through \(A\) and \(C\) orthogonal to the incircle meets the circle through \(A\) and \(B\) orthogonal to the incircle at \(A\) and \(A'\). The points \(B'\), \(C'\) are defined similarly.
```
Evidence: Kalva sh99g5: «The circle through A and C orthogonal to the incircle meets the circle through A and B orthogonal to the incircle at A and A'. The points B' and C' are defined similarly.» Αριθμητικός έλεγχος mo8AB_g5.py με αυτόν τον ορισμό (5 τυχαία τρίγωνα): «G5 R/(r/2)= 1.0000000000053468» κ.λπ.

## 21 — N4: αόριστη εκφώνηση
OLD:
```
is divisible by 3,
and determine the maximal possible value of a certain digit sum.
```
NEW:
```
is divisible by 3: \(1/p=0.a_1a_2\ldots a_{3k}a_1a_2\ldots\). Among such primes, find the largest possible value of \(a_i+a_{i+k}+a_{i+2k}\). For example, for \(1/7=0.142857\ldots\) the possible values are \(1+2+5=8\) and \(4+8+7=19\).
```
Evidence: Kalva sh99n4: «1/p = 0.a 1 a 2 ... a 3k a 1 a 2 ... . Amongst such primes find the largest possible value for a i + a i+k + a i+2k . For example, 1/7 = 0.142857... So the possible values for p = 7 are 1+2+5 = 8 and 4+8+7 = 19.» Υπολογισμός: «N4 1/7 period 142857 8 19».

## 16 — latexrender εικόνα #1
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ"/>
```
NEW:
```
\(ABC\)
```
Evidence: latexrender md5 902fbdd2b1df0c4f70b4a5d23525e932: hashlib.md5('ABC') == hash

## 16 — latexrender εικόνα #2
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5806fc3bc562ed31c3a16d1fa9c65621.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 2"/>
```
NEW:
```
\(AB = AC\)
```
Evidence: latexrender md5 5806fc3bc562ed31c3a16d1fa9c65621: hashlib.md5('AB = AC') == hash

## 16 — latexrender εικόνα #3
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 3"/>
```
NEW:
```
\(D\)
```
Evidence: latexrender md5 f623e75af30e62bbd73d6df5b50bb7b5: hashlib.md5('D') == hash

## 16 — latexrender εικόνα #4
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 4"/>
```
NEW:
```
\(AC\)
```
Evidence: latexrender md5 4144e097d2fa7a491cec2a7a4322f2bc: hashlib.md5('AC') == hash

## 16 — latexrender εικόνα #5
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ae539dfcc999c28e25a0f3ae65c1de79.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 5"/>
```
NEW:
```
\(\gamma\)
```
Evidence: latexrender md5 ae539dfcc999c28e25a0f3ae65c1de79: hashlib.md5('\\gamma') == hash

## 16 — latexrender εικόνα #6
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/75b85826a15607f238debae369a5571c.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 6"/>
```
NEW:
```
\(ABD\)
```
Evidence: latexrender md5 75b85826a15607f238debae369a5571c: hashlib.md5('ABD') == hash

## 16 — latexrender εικόνα #7
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ae539dfcc999c28e25a0f3ae65c1de79.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 7"/>
```
NEW:
```
\(\gamma\)
```
Evidence: latexrender md5 ae539dfcc999c28e25a0f3ae65c1de79: hashlib.md5('\\gamma') == hash

## 16 — latexrender εικόνα #8
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 8"/>
```
NEW:
```
\(A\)
```
Evidence: latexrender md5 7fc56270e7a70fa81a5935b72eacbe29: hashlib.md5('A') == hash

## 16 — latexrender εικόνα #9
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 9"/>
```
NEW:
```
\(BC\)
```
Evidence: latexrender md5 f85b7b377112c272bc87f3e73f10508d: hashlib.md5('BC') == hash

## 16 — latexrender εικόνα #10
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 10"/>
```
NEW:
```
\(E\)
```
Evidence: latexrender md5 3a3ea00cfc35332cedf6e5e9a32e94da: hashlib.md5('E') == hash

## 16 — latexrender εικόνα #11
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f186217753c37b9b9f958d906208506e.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 11"/>
```
NEW:
```
\(O\)
```
Evidence: latexrender md5 f186217753c37b9b9f958d906208506e: hashlib.md5('O') == hash

## 16 — latexrender εικόνα #12
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/903313b86cfb89682d191d1a6469e398.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 12"/>
```
NEW:
```
\(ABE\)
```
Evidence: latexrender md5 903313b86cfb89682d191d1a6469e398: hashlib.md5('ABE') == hash

## 16 — latexrender εικόνα #13
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2c64c5cf613d8b9f4f7f3980d29aca10.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 13"/>
```
NEW:
```
\(AO\)
```
Evidence: latexrender md5 2c64c5cf613d8b9f4f7f3980d29aca10: hashlib.md5('AO') == hash

## 16 — latexrender εικόνα #14
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ae539dfcc999c28e25a0f3ae65c1de79.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 14"/>
```
NEW:
```
\(\gamma\)
```
Evidence: latexrender md5 ae539dfcc999c28e25a0f3ae65c1de79: hashlib.md5('\\gamma') == hash

## 16 — latexrender εικόνα #15
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fd893ca6024c4453feaee957b1a52ab3.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 16"/>
```
NEW:
```
\(\mathbb Z_{>0}=\{1,2,3,\ldots\}\)
```
Evidence: latexrender md5 fd893ca6024c4453feaee957b1a52ab3: hashlib.md5('\\mathbb Z_{>0}=\\{1,2,3,\\ldots\\}') == hash

## 16 — latexrender εικόνα #16
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5b0fbec1f3fca1ba5095efe1fd818d69.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 17"/>
```
NEW:
```
\(f:\mathbb Z_{>0}\to \mathbb Z_{>0}\)
```
Evidence: latexrender md5 5b0fbec1f3fca1ba5095efe1fd818d69: hashlib.md5('f:\\mathbb Z_{>0}\\to \\mathbb Z_{>0}') == hash

## 16 — latexrender εικόνα #17
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 18"/>
```
NEW:
```
\(n\)
```
Evidence: latexrender md5 7b8b965ad4bca0e41ab51de7b31363a1: hashlib.md5('n') == hash

## 16 — latexrender εικόνα #18
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/411100097e38e76330813531ba1dd4a9.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 19"/>
```
NEW:
```
\(\sum\limits_{k=1}^n f(k)\)
```
Evidence: latexrender md5 411100097e38e76330813531ba1dd4a9: hashlib.md5('\\sum\\limits_{k=1}^n f(k)') == hash

## 16 — latexrender εικόνα #19
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a8988ce0f88f5292aa28b6e49f114d45.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 20"/>
```
NEW:
```
\(f(n)\)
```
Evidence: latexrender md5 a8988ce0f88f5292aa28b6e49f114d45: hashlib.md5('f(n)') == hash

## 16 — latexrender εικόνα #20
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/25ebb7d03839869698867bbbf0a9932a.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 21"/>
```
NEW:
```
\(n^3\)
```
Evidence: latexrender md5 25ebb7d03839869698867bbbf0a9932a: hashlib.md5('n^3') == hash

## 16 — latexrender εικόνα #21
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 22"/>
```
NEW:
```
\(k\)
```
Evidence: latexrender md5 8ce4b16b22b58894aa86c421e8759df3: hashlib.md5('k') == hash

## 16 — latexrender εικόνα #22
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5dc49f46e01ed0888ec5cadc388d8b73.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 23"/>
```
NEW:
```
\(n \geq k + 1\)
```
Evidence: latexrender md5 5dc49f46e01ed0888ec5cadc388d8b73: hashlib.md5('n \\geq k + 1') == hash

## 16 — latexrender εικόνα #23
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 24"/>
```
NEW:
```
\(n\)
```
Evidence: latexrender md5 7b8b965ad4bca0e41ab51de7b31363a1: hashlib.md5('n') == hash

## 16 — latexrender εικόνα #24
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1e382a7763eba8700ab66e3c6ee167f8.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 25"/>
```
NEW:
```
\(b_1, b_2, \ldots, b_n\)
```
Evidence: latexrender md5 1e382a7763eba8700ab66e3c6ee167f8: hashlib.md5('b_1, b_2, \\ldots, b_n') == hash

## 16 — latexrender εικόνα #25
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/865c0c0b4ab0e063e5caa3387c1a8741.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 26"/>
```
NEW:
```
\(i\)
```
Evidence: latexrender md5 865c0c0b4ab0e063e5caa3387c1a8741: hashlib.md5('i') == hash

## 16 — latexrender εικόνα #26
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fe3e01a305f27284ff5115f4c5ea0fa4.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 27"/>
```
NEW:
```
\(b_i\)
```
Evidence: latexrender md5 fe3e01a305f27284ff5115f4c5ea0fa4: hashlib.md5('b_i') == hash

## 16 — latexrender εικόνα #27
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/865c0c0b4ab0e063e5caa3387c1a8741.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 28"/>
```
NEW:
```
\(i\)
```
Evidence: latexrender md5 865c0c0b4ab0e063e5caa3387c1a8741: hashlib.md5('i') == hash

## 16 — latexrender εικόνα #28
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b8f38a652dec37ba81ec346b0b9f474c.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 29"/>
```
NEW:
```
\(k + 1\)
```
Evidence: latexrender md5 b8f38a652dec37ba81ec346b0b9f474c: hashlib.md5('k + 1') == hash

## 16 — latexrender εικόνα #29
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a31a860e7a59c7616c1515ec3ae652a6.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 30"/>
```
NEW:
```
\(k+1\)
```
Evidence: latexrender md5 a31a860e7a59c7616c1515ec3ae652a6: hashlib.md5('k+1') == hash

## 16 — latexrender εικόνα #30
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 31"/>
```
NEW:
```
\(k\)
```
Evidence: latexrender md5 8ce4b16b22b58894aa86c421e8759df3: hashlib.md5('k') == hash

## 16 — latexrender εικόνα #31
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fe3e01a305f27284ff5115f4c5ea0fa4.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 32"/>
```
NEW:
```
\(b_i\)
```
Evidence: latexrender md5 fe3e01a305f27284ff5115f4c5ea0fa4: hashlib.md5('b_i') == hash

## 16 — latexrender εικόνα #32
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/865c0c0b4ab0e063e5caa3387c1a8741.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 33"/>
```
NEW:
```
\(i\)
```
Evidence: latexrender md5 865c0c0b4ab0e063e5caa3387c1a8741: hashlib.md5('i') == hash

## 16 — latexrender εικόνα #33
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/be0f9edb82c3c7112eb22621cc872e77.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 34"/>
```
NEW:
```
\(a_1 = 2\)
```
Evidence: latexrender md5 be0f9edb82c3c7112eb22621cc872e77: hashlib.md5('a_1 = 2') == hash

## 16 — latexrender εικόνα #34
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 35"/>
```
NEW:
```
\(n\)
```
Evidence: latexrender md5 7b8b965ad4bca0e41ab51de7b31363a1: hashlib.md5('n') == hash

## 16 — latexrender εικόνα #35
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb6954257075735c2ac8f53f757d542f.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 36"/>
```
NEW:
```
\(a_{n+1}\)
```
Evidence: latexrender md5 cb6954257075735c2ac8f53f757d542f: hashlib.md5('a_{n+1}') == hash

## 16 — latexrender εικόνα #36
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/825b3fd5bafbc46b9a560ea9f16b21dd.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 37"/>
```
NEW:
```
\(a_n\)
```
Evidence: latexrender md5 825b3fd5bafbc46b9a560ea9f16b21dd: hashlib.md5('a_n') == hash

## 16 — latexrender εικόνα #37
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/825b3fd5bafbc46b9a560ea9f16b21dd.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 38"/>
```
NEW:
```
\(a_n\)
```
Evidence: latexrender md5 825b3fd5bafbc46b9a560ea9f16b21dd: hashlib.md5('a_n') == hash

## 16 — latexrender εικόνα #38
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8b6b25000963ef67d8e603d0e519cadd.png" alt="37η Βαλκανική Μαθηματική Ολυμπιάδα 2020 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 39"/>
```
NEW:
```
\[\{n\in\mathbb{N}:2a_{n+1}=3a_n\}\]
```
Evidence: latexrender md5 8b6b25000963ef67d8e603d0e519cadd: READ από την εικόνα (καμία παραλλαγή κενών δεν έδωσε το hash)

## LX 16
- 902fbdd2b1df0c4f70b4a5d23525e932 | ABC | VERIFIED
- 5806fc3bc562ed31c3a16d1fa9c65621 | AB = AC | VERIFIED
- f623e75af30e62bbd73d6df5b50bb7b5 | D | VERIFIED
- 4144e097d2fa7a491cec2a7a4322f2bc | AC | VERIFIED
- ae539dfcc999c28e25a0f3ae65c1de79 | \gamma | VERIFIED
- 75b85826a15607f238debae369a5571c | ABD | VERIFIED
- 7fc56270e7a70fa81a5935b72eacbe29 | A | VERIFIED
- f85b7b377112c272bc87f3e73f10508d | BC | VERIFIED
- 3a3ea00cfc35332cedf6e5e9a32e94da | E | VERIFIED
- f186217753c37b9b9f958d906208506e | O | VERIFIED
- 903313b86cfb89682d191d1a6469e398 | ABE | VERIFIED
- 2c64c5cf613d8b9f4f7f3980d29aca10 | AO | VERIFIED
- fd893ca6024c4453feaee957b1a52ab3 | \mathbb Z_{>0}=\{1,2,3,\ldots\} | VERIFIED
- 5b0fbec1f3fca1ba5095efe1fd818d69 | f:\mathbb Z_{>0}\to \mathbb Z_{>0} | VERIFIED
- 7b8b965ad4bca0e41ab51de7b31363a1 | n | VERIFIED
- 411100097e38e76330813531ba1dd4a9 | \sum\limits_{k=1}^n f(k) | VERIFIED
- a8988ce0f88f5292aa28b6e49f114d45 | f(n) | VERIFIED
- 25ebb7d03839869698867bbbf0a9932a | n^3 | VERIFIED
- 8ce4b16b22b58894aa86c421e8759df3 | k | VERIFIED
- 5dc49f46e01ed0888ec5cadc388d8b73 | n \geq k + 1 | VERIFIED
- 1e382a7763eba8700ab66e3c6ee167f8 | b_1, b_2, \ldots, b_n | VERIFIED
- 865c0c0b4ab0e063e5caa3387c1a8741 | i | VERIFIED
- fe3e01a305f27284ff5115f4c5ea0fa4 | b_i | VERIFIED
- b8f38a652dec37ba81ec346b0b9f474c | k + 1 | VERIFIED
- a31a860e7a59c7616c1515ec3ae652a6 | k+1 | VERIFIED
- be0f9edb82c3c7112eb22621cc872e77 | a_1 = 2 | VERIFIED
- cb6954257075735c2ac8f53f757d542f | a_{n+1} | VERIFIED
- 825b3fd5bafbc46b9a560ea9f16b21dd | a_n | VERIFIED
- 8b6b25000963ef67d8e603d0e519cadd | \{n\in\mathbb{N}:2a_{n+1}=3a_n\} | READ

## UNVERIFIED
- 1: Και οι 4 σύνδεσμοι Drive (13KVDF…, 13Nwbv…, 13VHLm…, 13cxGv…) δίνουν 404 «Page Not Found … does not exist» (curl, /file/d/<id>/view). Δεν βρέθηκε νέα θέση. Βλ. DRAFT 1.
- 3: Ονόματα που μοιάζουν λανθασμένα, αλλά δεν τα επαλήθευσα: «loan Serdean» (πιθανότατα Ioan), «Stephen Kruli» (πιθανότατα Krulik), «Tamas Erdely» (πιθανότατα Tamás Erdélyi), «Alijadallah Belabess». Επίσης `background-color: whie` / `wite` στο CSS (10 φορές το «whie», αόρατο). Σύνδεσμοι: http://www.cip.ifi.lmu.de/~grinberg/ (2 φορές) λήγει με timeout («upstream connect error … connection timeout»), πιθανότατα νεκρός· το https://parvardi.com/FE2018 δεν απάντησε (000)· picofile 503· awesomemath / worldscientific 403 (μπλοκάρισμα bot)· ο σύνδεσμος mediafire ανοίγει σελίδα με τίτλο «Forum Geometricorum - All volumes» (άρα δεν φαίνεται soft-404)· AoPS 403 = μπλοκάρισμα bot.
- 6: «Lausch, Bosch Giral, Asian Pacific Mathematics Olympiads 1989-2000, AMT 1994»: δεν γίνεται βιβλίο με τους αγώνες ως το 2000 να έχει εκδοθεί το 1994, και το ίδιο ισχύει για το «Taylor, Storozhev, Tournament of the Towns 1993-1997, AMT 1992». Το σωστό έτος δεν επαληθεύτηκε. Οι δύο σύνδεσμοι unl.edu (pdf 0.9Mb / 0.8Mb) δίνουν 403 και πιθανότατα είναι νεκροί· οι σύνδεσμοι prase.cz/kalva/books/* δίνουν 200.
- 7: Δεν επαλήθευσα τις ημερομηνίες διεξαγωγής 11 και 12 Ιουλίου 2022 (υπολογισμός: Monday και Tuesday) ούτε τα ονόματα των μαθητών.
- 8: Η ανάρτηση είναι μόνο ένα ενσωματωμένο post του Facebook (το plugin απαντά 200). Για τη «δεύτερη θέση» της Ελλάδας δεν βρέθηκε επαληθεύσιμη πηγή· Wikipedia Balkan_Mathematical_Olympiad: «*The 39th BMO was held in [[Agros, Cyprus|Agros]], Cyprus on 4–9 May 2022.» (αυτό συμφωνεί).
- 9: Issue 543: \(\lim_{n\rightarrow-\infty}\) για \(n\in\mathbb N\) πιθανότατα πρέπει να είναι \(+\infty\)· στο άθροισμα «\(\ldots+\frac{2020}{2021!}+\frac{2022}{2022!}\)» ο τελευταίος όρος, σύμφωνα με το μοτίβο \(k/(k+1)!\), θα ήταν \(\frac{2021}{2022!}\). Ούτε αυτά επαληθεύτηκαν στο πρωτότυπο (υπάρχουν όμοια και στο lt1). Issue 541: το «\(2007^{n 7}\)» είναι αλλοιωμένο. Αριθμητικοί έλεγχοι που πέρασαν (mo8AB_p9.py, mo8AB_geo.py): 540/1 «88.484 > 87.956»· 541 «6√2 < (MA³+MB³+MC³)/R³ < 3∜216»: εύρος [10, 10.392] μέσα στο (8.485, 11.501)· 542/2 «NA+NC 1.1371580426 = BD 1.1371580426»· 545/4: μέγιστος λόγος 0.586 < √(2/3)=0.816.
- 12: Βλ. DRAFT 12.
- 14: Το YouTube oEmbed για το z64BmERWJLo απαντά «Forbidden». Πιθανότατα έχει απενεργοποιηθεί η ενσωμάτωση ή το βίντεο είναι ιδιωτικό· δεν το επιβεβαίωσα (ο έλεγχος της σελίδας του βίντεο μπλοκαρίστηκε με 429). Τα βίντεο των #13 και #15 είναι ενεργά (oEmbed: «IMO 2021 The opening ceremony», «IMO 2021 The closing ceremony», «IMO 2020 The opening ceremony»).
- 16: Οι προελεύσεις των προβλημάτων (Ηνωμένο Βασίλειο / Αλβανία / Κύπρος / «Σκόπια») δεν επαληθεύτηκαν· η ονομασία «Σκόπια» για τη Βόρεια Μακεδονία μπορεί να θέλει αλλαγή (επιλογή συντάκτη). Στο Π3 η φράση «Δεδομένου ότι περίσσεψε το κουτί b_i, προσθέτουμε σε αυτό i νομίσματα» είναι δύσκολη στην ανάγνωση (από μετάφραση).
- 18: Ήδη υπάρχουν δύο σημειώσεις επιμέλειας (511/8 ορισμός του N· 513/2 φράγματα). Η 513/2 είναι πράγματι λανθασμένη όπως έχει μεταγραφεί: κάθε όρος \((k^2+1)/(k^2+3k+4)\) είναι κοντά στο 1, άρα το άθροισμα 97 όρων είναι πολύ μεγαλύτερο από \(1/83325\)· το πρωτότυπο δεν το βρήκα. Περιέχει επίσης σχόλια HTML «<!--SEO TITLE: …-->» / «<!--META DESCRIPTION: …-->» (αόρατα, υπόλειμμα AI, μπορούν να αφαιρεθούν). Δειγματοληπτικοί έλεγχοι που πέρασαν: 511/2 «angle BCD 20.000»· 511/3 (10 ≤ 4a+3b ≤ 40, 7b ≤ 24a από τον κύκλο (a−4)²+(b−3)²=9)· 511/1 (7⁶, 8⁶, 9⁶).
- 20: Το ακρωνύμιο SEEMOUS αναλύεται συνήθως ως «South Eastern European Mathematical Olympiad for University Students»· η ανάρτηση γράφει «Mathematical Competition». Δεν το επαλήθευσα (η Wikipedia απάντησε 429). Ούτε το «για δεύτερη φορά στην Ελλάδα» επαληθεύτηκε. Ο σύνδεσμος πηγής voria.gr απαντά 200.
- 21: G4 και G7 έχουν αόριστες εκφωνήσεις («defined by given ratios and angles», «with given angle conditions») και δεν τις επαλήθευσα υπολογιστικά. Το Kalva (σύνδεσμος S της ίδιας ανάρτησης) δίνει: G4 «The point X on the side AB is such that AX/XB = 4/5. The point Y on the segment CX is such that CY = 2 XY, and the point Z on the ray CA is such that ∠CXZ + ∠B = 180°. Also ∠XYZ = 45°. Show that the angles of ABC are determined and find the smallest angle.»· G7 «P is a point inside the convex quadrilateral ABCD such that PA = PC, ∠APB = ∠PAD + ∠PCD, and ∠CPD = ∠PCB + ∠PAB.» Συνιστώ να αντικατασταθούν με αυτά. Το C2 λέει «as shown» αλλά δεν υπάρχει σχήμα του πλακιδίου. Όλοι οι 20 σύνδεσμοι prase.cz/kalva/short/soln/sh99*.html κατέβηκαν κανονικά.

## DRAFT 1
Το κύριο περιεχόμενο είναι 4 σύνδεσμοι Drive (Hungarian Problem Book 1–4), και όλοι δίνουν 404 «does not exist». Πέρα από αυτούς η ανάρτηση έχει μόνο ένα στιγμιότυπο οθόνης, άρα είναι DEAD ώσπου να ξαναμπούν τα αρχεία.

## DRAFT 12
Είναι αντιγραμμένο άρθρο (byjus.com) για το «INMO 2022», με αντιφάσεις και ανοησίες: «The INMO is the HBCSE IMO’s third stage» και αμέσως μετά «the second stage»· «candidates must be 28 years old»· «Out of 500 applicants, 30 qualified»· «finish among the top 30 scores in their nation»· «25 areas throughout the world»· «four-hour time limit». Wikipedia Indian_National_Mathematical_Olympiad: «It is a six-question proof-based examination of 4.5 hours duration» και «approximately 30 students from each region qualifying for the INMO each year». Είναι επίσης ξεπερασμένο (αφορά το 2022) και ολόκληρο στα αγγλικά. Δεν διορθώνεται με μικρές αλλαγές.

## DUP 9 lt1/353613905352436813
Η #9 «Mathematical and Youth Magazine Problems 2022 (Issue 540 - 545)» (2022-05-06) περιέχει τα τεύχη 540–545, που περιέχονται όλα και στο lt1/353613905352436813 «🏆 Mathematics and Youth – 132 Μαθηματικά Προβλήματα (Issues 535–545)» (2022-05-17, ήδη επιμελημένο, με MathJax \( \)). KEEP lt1/353613905352436813, DELETE 9. Λόγος: η lt1 καλύπτει περισσότερα τεύχη (535–545) με καθαρή μορφοποίηση, ενώ η #9 έχει $$ μέσα σε κείμενο, ανακατεμένο κείμενο (545/10–11), «∀∀» κ.ά. Προσοχή: στο τεύχος 541 η lt1 έχει μόνο 10 προβλήματα· λείπουν τα «Given a triangle ABC (AB<AC) with ∠BAC=α … AD=(AB+AC)/2. Find ∠ADM» και «equilateral triangle ABC inscribed in (O) … 6√2 < (MA³+MB³+MC³)/R³ < 3∜216», που υπάρχουν στη #9. Να μεταφερθούν στη lt1 πριν από τη διαγραφή.

## DUP 10 30
Η #10 (7489623063256233490, 2022-02-16, διαγωνισμοί επιλογής 2005–2021, 70 σύνδεσμοι pdf) περιέχει όλο το περιεχόμενο της #30 (9122718924114022140, 2019-01-17, 2005–2018, 55 σύνδεσμοι, χωρίς λύσεις για το 2014). KEEP 10, DELETE 30. Λόγος: η #10 είναι υπερσύνολο και πληρέστερη. Και οι 70 σύνδεσμοι της #10 απαντούν 206 application/pdf.

(Ελέγχθηκαν χωρίς να βρεθεί διπλότυπο: #0, #1, #3 (μοναδικά κείμενα / Drive id)· #4 έναντι mo3 «ARCHIMEDES (AoPS) 1985 - 2024» (άλλη πηγή)· #12 έναντι mo4 INMO pdf (θεματική επικάλυψη)· #19 έναντι mo3 Estonian 1992–2024 (η #19 είναι εικόνα-σύνδεσμος προς την αρχική σελίδα, η mo3 έχει τα pdf ανά έτος: θεματική επικάλυψη)· #18 (τεύχη 511–522) έναντι lt1/mo7/mo2 (άλλα τεύχη· η εκφώνηση «a^2+b^2+16=8a+6b» υπάρχει μόνο στη #18)· #21 (το «minrat»/«chameleon» δεν υπάρχει αλλού στα IMO SL)· #22 / #24 (Drive id μόνο εδώ)· #23 έναντι #24 (αποτελέσματα / θέματα)· #13 έναντι #15 (άλλα βίντεο).)

## NOTE
- 16: Όλες οι 38 εικόνες latexrender (29 διαφορετικές) είναι hot-linked από mathematica.gr/forum/ext/geomar/texintegr/latexrender (Cloudflare) και αντικαθίστανται παραπάνω. Το λογότυπο bmo2020.ssmr.ro απαντά 200 image/png. Ο σύνδεσμος πηγής mathematica.gr viewtopic εμφανίζει «Just a moment…» (Cloudflare).
- 4, 11: έγκυρα αρχεία Drive («GREEK OLYMPIAD (1995 - 2022).pdf», «International Olympiad of Metropolises 2016-21 EN with solutions.pdf»)· #0 «olympiad-number-theory challenge.pdf», #2 «mesogeiakos.pdf», #22 «Olympiad 2018  Shortlisted Problems with Solutions.pdf», #24 «60η Διεθνής Μαθηματική Ολυμπιάδα (IMO 2019).pdf»: όλα 200.
- 19: math.olympiaadid.ut.ee/eng/html/index.php 200.

## TITLE 10: Κυπριακή Μαθηματική Εταιρεία: Διαγωνισμοί επιλογής IMO, BMO, EGMO, MYMC (θέματα, λύσεις 2005-2021)
(111 > 100 χαρακτήρες· επίσης τα «ΙΜΟ», «ΒΜΟ» είναι γραμμένα με ελληνικά γράμματα, ενώ τα «EGMO», «MYMC» με λατινικά.)
## TITLE 17: 50th IMO - 50 Years of International Mathematical Olympiads (pdf)
(το «IΜΟ» έχει ελληνικά Μ και Ο)
## TITLE 20: Η 14η Μαθηματική Ολυμπιάδα Νοτιοανατολικής Ευρώπης (SEEMOUS 2020) για πρώτη φορά στη Θεσσαλονίκη
(101 > 100)
## TITLE 21: IMO 1999 Shortlisted Problems with Solutions
(κενό στο τέλος)
## TITLE 22: The 35th Balkan Mathematical Olympiad 2018: Shortlisted Problems with Solutions
(διπλό κενό· «35-th»)
## TITLE 23: 60η IMO 2019: 1 ασημένιο, 2 χάλκινα και 3 εύφημες μνείες κατέκτησε η ομάδα μας
(το «ΙΜΟ» είναι γραμμένο με ελληνικά γράμματα)
## TITLE 9: Mathematics and Youth Magazine Problems 2022 (Issues 540 - 545)
(μόνο αν δεν διαγραφεί· το περιοδικό λέγεται «Mathematics and Youth», όπως στην #18 και στα lt1)
## TITLE 5: Ο 31ψήφιος αριθμός
(προαιρετικό· το σώμα της ανάρτησης γράφει «$31$ψήφιο»)

## DESC
- 0: Το βιβλίο Olympiad Number Theory Through Challenging Problems σε αρχείο pdf, για προετοιμασία στη Θεωρία Αριθμών των Μαθηματικών Ολυμπιάδων.
- 1: Σύνδεσμοι για τα τέσσερα βιβλία Hungarian Problem Book με τα προβλήματα των ουγγρικών μαθηματικών διαγωνισμών από το 1898 έως το 1963.
- 2: Τα θέματα και οι λύσεις του XXV Μεσογειακού Μαθηματικού Διαγωνισμού 2022 σε αρχείο pdf, για όσους προετοιμάζονται για Ολυμπιάδες.
- 3: Κατάλογος βιβλίων για Μαθηματικές Ολυμπιάδες ανά θεματική ενότητα (Άλγεβρα, Θεωρία Αριθμών, Γεωμετρία, Συνδυαστική), από το AoPS.
- 4: Συλλογή θεμάτων της Ελληνικής Μαθηματικής Ολυμπιάδας «Αρχιμήδης» από το 1995 έως το 2022 σε ενιαίο αρχείο pdf.
- 5: Από τον 31ψήφιο αριθμό 123…1920 σβήνουμε 24 ψηφία ώστε να μείνει ο μεγαλύτερος δυνατός αριθμός. Πρόβλημα από την Ολυμπιάδα της Ονδούρας 2022.
- 6: Αναλυτικός κατάλογος βιβλίων και συλλογών προβλημάτων για Μαθηματικές Ολυμπιάδες και τον Putnam, με εκδότες, ISBN και σύντομα σχόλια.
- 7: Η Κύπρος κατέλαβε την 67η θέση και πήρε πέντε εύφημες μνείες στην 63η Διεθνή Μαθηματική Ολυμπιάδα (IMO 2022) στο Όσλο.
- 8: Ανάρτηση για τη δεύτερη θέση της Ελλάδας στην 39η Βαλκανική Μαθηματική Ολυμπιάδα, που έγινε στην Κύπρο το 2022.
- 9: Προβλήματα από τα τεύχη 540–545 του περιοδικού Mathematics and Youth (2022), στα αγγλικά, χωρίς λύσεις.
- 10: Θέματα και λύσεις των διαγωνισμών επιλογής της Κυπριακής Μαθηματικής Εταιρείας για IMO, BMO, EGMO και MYMC από το 2005 έως το 2021.
- 11: Τα προβλήματα της International Olympiad of Metropolises από το 2016 έως το 2021, με λύσεις, σε αρχείο pdf.
- 12: Πληροφορίες στα αγγλικά για την Indian National Mathematical Olympiad (INMO) 2022: προϋποθέσεις συμμετοχής, μορφή, ύλη και αποτελέσματα.
- 13: Βίντεο από την τελετή έναρξης και την τελετή λήξης της Διεθνούς Μαθηματικής Ολυμπιάδας IMO 2021.
- 14: Βίντεο με τις 20 χώρες που έχουν κερδίσει τα περισσότερα χρυσά μετάλλια στη Διεθνή Μαθηματική Ολυμπιάδα από το 1959 έως το 2020.
- 15: Βίντεο από την τελετή έναρξης της Διεθνούς Μαθηματικής Ολυμπιάδας IMO 2020.
- 16: Τα τέσσερα θέματα της 37ης Βαλκανικής Μαθηματικής Ολυμπιάδας 2020 στα ελληνικά: γεωμετρία, συναρτησιακή εξίσωση, παιχνίδι με νομίσματα και ακολουθία διαιρετών.
- 17: Το βιβλίο «50th IMO - 50 Years of International Mathematical Olympiads» σε αρχείο pdf, προσβάσιμο με κλικ στην εικόνα.
- 18: 144 προβλήματα από τα τεύχη 511–522 του περιοδικού Mathematics and Youth, στα αγγλικά, για προετοιμασία σε διαγωνισμούς.
- 19: Σύνδεσμος προς το αρχείο προβλημάτων των μαθηματικών διαγωνισμών της Εσθονίας από το 1992, με λύσεις στα εσθονικά και στα ρωσικά.
- 20: Το Τμήμα Μαθηματικών του ΑΠΘ διοργανώνει τον Μάρτιο του 2020 τη 14η SEEMOUS, για πρώτη φορά στη Θεσσαλονίκη. Στην ανάρτηση: πρόγραμμα και συμμετοχές.
- 21: Επιλεγμένα προβλήματα της Shortlist της IMO 1999 (Άλγεβρα, Συνδυαστική, Γεωμετρία, Θεωρία Αριθμών), με συνδέσμους προς τις λύσεις.
- 22: Τα προβλήματα της Shortlist της 35ης Βαλκανικής Μαθηματικής Ολυμπιάδας 2018, με λύσεις, σε αρχείο pdf.
- 23: Η ελληνική ομάδα πήρε 1 αργυρό, 2 χάλκινα και 3 εύφημες μνείες στην 60ή Διεθνή Μαθηματική Ολυμπιάδα IMO 2019, με πίνακα αποτελεσμάτων.
- 24: Τα θέματα της 60ής Διεθνούς Μαθηματικής Ολυμπιάδας (IMO 2019) σε αρχείο pdf.
