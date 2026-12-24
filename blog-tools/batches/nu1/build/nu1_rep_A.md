## 1 — Πολυγωνικοί αριθμοί

OLD:
```
<!--Προαιρετικό νέο hero image:
Τοποθετήστε εδώ την εικόνα μέσω Blogger.-->
```
NEW:
```

```
Evidence: AI/editor residue: leftover HTML comment (image placeholder note), no visible effect.

OLD:
```
P(m,n)=1+(m-1)+(2m-3)+\cdots
```
NEW:
```
P(m,n)=1+(m-1)+(2m-3)+\cdots+\left[(m-2)n-(m-3)\right]
```
Evidence: The sum has n terms, not infinitely many; last term d_n=(m-2)n-(m-3), as defined two lines below in the post (d_1=1, d_2=m-1, d_3=2m-3). Python: the table for m=3..8, n=1..10 is reproduced by the closed formula.

## 3 — Τετραγωνικοί-τριγωνικοί

OLD:
```
<!--ΕΔΩ ΤΟΠΟΘΕΤΗΣΤΕ ΤΗΝ HERO IMAGE-->
```
NEW:
```

```
Evidence: AI/editor residue: leftover HTML comment (image placeholder note), no visible effect.

## 6 — Ο κόσμος των αριθμών

OLD:
```
<!--ΕΔΩ ΤΟΠΟΘΕΤΗΣΤΕ ΤΗΝ ΕΙΚΟΝΑ-->
```
NEW:
```

```
Evidence: AI/editor residue: leftover HTML comment (image placeholder note), no visible effect.

OLD:
```
Για παράδειγμα, ακόμη και για το άθροισμα \(\pi+e\) παραμένει άγνωστο αν είναι ρητός, άρρητος ή υπερβατικός.
```
NEW:
```
Για παράδειγμα, ακόμη και για το άθροισμα \(\pi+e\) ήταν άγνωστο αν είναι ρητός, άρρητος ή υπερβατικός. Τον Δεκέμβριο του 2026 η OpenAI δημοσίευσε απόδειξη της εικασίας του Schanuel, από την οποία προκύπτει ότι είναι υπερβατικός. Η τυπική απόδειξη στο σύστημα Lean ελέγχθηκε ανεξάρτητα από τον Andrew Sutherland (MIT), αλλά η εργασία δεν έχει ακόμη περάσει από την καθιερωμένη επιστημονική κρίση.
```
Evidence: Outdated since 12 Dec 2026. https://mathworld.wolfram.com/e.html: "The Lean formal proof checked by Sutherland (2026) showed that [e] and [pi] are algebraically independent ... It follows that [their sum and product] are transcendental". https://math.mit.edu/~drew/schanuel/ (updated 2026-12-19): "All checks have finished"; "short bridges derive ... e + π and eπ are transcendental, and irrational"; caveat "whether they say what the papers claim is a separate question". Wikipedia "Schanuel's conjecture": "independently verified by Andrew Sutherland". Caveat, https://www.datacamp.com/blog/OpenAI-claimed-proof-schanuels-conjecture (16 Dec 2026): "no mathematician has yet reviewed the paper, so the result isn't officially accepted". (Wikipedia "Transcendental number" still says unknown.)

## 7 — 12 σταθερές

OLD:
```
<!--ΕΔΩ ΤΟΠΟΘΕΤΗΣΤΕ ΤΗΝ HERO IMAGE-->
```
NEW:
```

```
Evidence: AI/editor residue: leftover HTML comment (image placeholder note), no visible effect.

OLD:
```
3,1415926536…
```
NEW:
```
3,1415926535…
```
Evidence: mpmath 30 digits: true expansion 3.14159265358979… — the post prints a rounded last digit followed by «…», so the shown digits are not digits of the constant.

OLD:
```
2,7182818285…
```
NEW:
```
2,7182818284…
```
Evidence: mpmath 30 digits: true expansion 2.71828182845904… — the post prints a rounded last digit followed by «…», so the shown digits are not digits of the constant.

OLD:
```
1,4142135624…
```
NEW:
```
1,4142135623…
```
Evidence: mpmath 30 digits: true expansion 1.41421356237309… — the post prints a rounded last digit followed by «…», so the shown digits are not digits of the constant.

OLD:
```
1,7320508076…
```
NEW:
```
1,7320508075…
```
Evidence: mpmath 30 digits: true expansion 1.73205080756887… — the post prints a rounded last digit followed by «…», so the shown digits are not digits of the constant.

OLD:
```
1,2020569032…
```
NEW:
```
1,2020569031…
```
Evidence: mpmath 30 digits: true expansion 1.20205690315959… — the post prints a rounded last digit followed by «…», so the shown digits are not digits of the constant.

OLD:
```
0,9159655942…
```
NEW:
```
0,9159655941…
```
Evidence: mpmath 30 digits: true expansion 0.91596559417721… — the post prints a rounded last digit followed by «…», so the shown digits are not digits of the constant.

OLD:
```
2,4142135624…
```
NEW:
```
2,4142135623…
```
Evidence: mpmath 30 digits: true expansion 2.41421356237309… — the post prints a rounded last digit followed by «…», so the shown digits are not digits of the constant.

OLD:
```
0,6931471806…
```
NEW:
```
0,6931471805…
```
Evidence: mpmath 30 digits: true expansion 0.69314718055994… — the post prints a rounded last digit followed by «…», so the shown digits are not digits of the constant.

OLD:
```
Δεν είναι ακόμη γνωστό αν είναι άρρητος αριθμός.
```
NEW:
```
Το αν είναι άρρητος αριθμός ήταν για πολλά χρόνια ανοικτό πρόβλημα. Τον Σεπτέμβριο του 2026 η OpenAI δημοσίευσε, σε μορφή προδημοσίευσης, απόδειξη ότι είναι άρρητος, μαζί με τυπική επαλήθευση στο σύστημα Lean.
```
Evidence: Outdated. https://mathworld.wolfram.com/CatalansConstant.html: "OpenAI (2026) proved that [K] is irrational. The proof was ... accompanied by a Lean formalization ... The Fragile Proof Audit (2026) independently rebuilt the formalization and checked the axioms used". Preprint 24 Sep 2026: https://github.com/openai/math/blob/main/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf. Wikipedia "Catalan's constant" still calls it "an unverified preprint", hence the neutral wording. (Z.-W. Sun's separate arXiv:2609.04176 has a reported gap, arXiv:2609.22339 — not mentioned.)

## 8 — 76923

OLD:
```
<!--ΕΔΩ ΤΟΠΟΘΕΤΗΣΤΕ ΤΗΝ HERO IMAGE-->
```
NEW:
```

```
Evidence: AI/editor residue: leftover HTML comment (image placeholder note), no visible effect.

## 9 — Αριθμοί στο πιάτο

OLD:
```
Σύμφωνα με την παράδοση που περιγράφεται στην πηγή, οι αριθμοί
```
NEW:
```
Σύμφωνα με την παράδοση, οι αριθμοί
```
Evidence: The post names/links no source: dangling reference ("στην πηγή").

OLD:
```
Μπορείτε να ανακαλύψετε κάποια ιδιαίτερη μαθηματική ιδιότητα αυτών των δεκαέξι αριθμών;
```
NEW:
```
Όπως παρατίθενται, οι δεκαέξι αριθμοί δεν σχηματίζουν μαγικό τετράγωνο. Αν όμως γράψουμε 24.764 αντί για 24.762 στην πρώτη θέση και αλλάξουμε την τελευταία στήλη σε 24.757, 24.769, 24.762 και 24.772, προκύπτει μαγικό τετράγωνο. Μπορείτε να βρείτε το σταθερό του άθροισμα;
```
Evidence: Python: the table as printed has row sums 99621, 99632, 99623, 99632, column sums 99058, 99060, 99060, 101330, diagonals 99630, 99623: no magic property, so the question had no answer. With the 5 changed entries all 4 rows, 4 columns and both diagonals = 99060, 16 distinct numbers; the 11 other entries are untouched, so the printed square is very probably a corrupted copy of this one (inference, presented only as arithmetic).

## 10 — Java 127/128

OLD:
```
δύο μη μηδενικών αναφορών τύπου <code>Integer</code>
```
NEW:
```
δύο αναφορών τύπου <code>Integer</code> που δεν είναι <code>null</code>
```
Evidence: «μη μηδενικών» (mistranslation of non-null) reads as "non-zero"; equals works for value 0, only null fails (Oracle Integer API: equals is true iff "the argument is not null and is an Integer object that contains the same int value").

## 15 — Googolplex διαιρέτες

OLD:
```
με τη σωστή μαθηματική παράσταση \(10^{10^{100}}\) να δεσπόζει φωτεινή στο διάστημα
```
NEW:
```
με έναν φωτεινό πύργο δυνάμεων του 10 να δεσπόζει στο διάστημα
```
Evidence: Raw LaTeX inside an alt attribute (never rendered) and false: the picture shows 10^10^10^100… followed by further "70, 1000, 100, 100, 100", not 10^(10^100).

## 16 — Εννιάρια

OLD:
```
<div style="margin: 24px auto; text-align: center;">

<!--Εδώ εισάγεται από το Blogger το GIF της ανάρτησης.-->

</div>
```
NEW:
```

```
Evidence: Empty container with leftover editor note; the GIF is already at the top of the post.

## TITLE 4: Η τετράδα του Fermat: Το αριθμητικό μυστήριο των 1, 3, 8 και 120
Reason: the set {1,3,8,120} is Fermat's, as the post itself and its image say. Wikipedia "Diophantine quintuple": "The first Diophantine quadruple was found by Fermat: {1,3,8,120}"; Diophantus found the rational {1/16, 33/16, 17/4, 105/16}.

## TITLE 7: 🔢 12 θεμελιώδεις μαθηματικές σταθερές: Από το π και το e έως τη σταθερά Ωμέγα
Reason: present title has 105 characters (>100).

## UNVERIFIED
- 9: the origin of the table (the numbers as printed), the husband belief and the ink name "Ashat Gandh". Searched the web for the exact numbers, for the ink name, Futility Closet, and archive.org for Idries Shah's Oriental Magic (full-text search not available). Only the general practice was confirmed: a Taylor & Francis chapter abstract on northern Indian magic squares says they are written on a porcelain plate or paper and "the writing is washed off and drunk" (https://www.taylorfrancis.com/books/9781315312330/chapters/10.4324/9781315312330-39, seen in search result only). "Ashat Gandh" may be a misspelling of ashtagandha; not changed.

## NOTES
- No DRAFT and no DUP in this group. Everything else recomputed and correct: 0 (all identities, n=1..7), 1 (table, differences, challenge 3 = 9-gon), 2 (Moessner run for k=5 matches the embedded table; 1951/Perron 1951 per Wikipedia), 3 (table, recurrences, 33.9706; the script), 4 (6 products; family tested n=2..59; Baker-Davenport 1969), 5 (product equality), 8 (13 multiples, both cycles), 11, 12 (sequence, cycle), 13, 14 (BLISS etc.), 15 (201 digits, 1|99 zeros|2|99 zeros|1), 16 (sums).
- 1 hero image: the orange "pentagonal numbers" are wrong: 1, 5, 11, 26 balls instead of 1, 5, 12, 22. Text and second image are right; image should be regenerated.
- 15 hero image: shows a tower 10^10^10^100 with further random 70/1000/100/100, not googolplex 10^(10^100). Alt fixed above; image should be regenerated.
- 14 hero image: the display shows 0.773.4 (two decimal points) instead of 0.7734; the text is right.
- 16 GIF: some intermediate frames have garbled digits (e.g. "123303 + 9999 = 33302", "1333304 + 99999 = 433303", first digit of the 6-row shown as 9). First and last frames are right.
- 2 hero image: decorative strips skip numbers irregularly (blue strip lacks 9; white strip 9, then 12, 13). Second image is hotlinked from futilitycloset.com (HTTP 200 today).
- 6 image: fine; legend colour for C is black while the box is grey, and the heading "Non-Real Numbers" is repeated.
- 3: label "ΓΝΩΡΙΖΑΤΕ ΟΤΙ…; | 11" under the image looks like an intentional series label; left.
- Links: all alive; medium.com gives 403 (bot block), korea.net redirects bots (302) but is indexed with matching content.
- Overlaps, all keep: 12 and ta3/4800466830193948393 (happy numbers, puzzle form); 0 and b203/894350724719625879, b251/648938446348529443 (44…488…89); 15 and 27 (googolplex: divisors vs size); 8 and 44 (cyclic numbers 1/13 vs 1/7); 1 and 25/43 (pentagonal numbers).
- For the other groups: the 2026 AI proofs (OpenAI releases of 6 Oct and 12 Dec 2026; Catalan's constant, Schanuel, others) make many "still open" statements time-critical. For γ (post 48) MathWorld still says "not known if this constant is irrational" (checked today).

## DESC
- 0: Τρία αριθμητικά μοτίβα που καταλήγουν πάντα σε τέλεια τετράγωνα, με την αλγεβρική απόδειξη για το καθένα και προκλήσεις για εξάσκηση.
- 1: Τι είναι οι πολυγωνικοί αριθμοί και πώς βρίσκουμε τον γενικό τύπο τους με αριθμητική πρόοδο και πεπερασμένες διαφορές.
- 2: Το θεώρημα του Moessner δείχνει πώς με διαγραφές και μερικά αθροίσματα οι φυσικοί αριθμοί δίνουν τετράγωνα, κύβους και πέμπτες δυνάμεις.
- 3: Αριθμοί όπως το 36 και το 1.225 είναι ταυτόχρονα τετραγωνικοί και τριγωνικοί· η εξίσωση Pell εξηγεί γιατί είναι άπειροι.
- 4: Το γινόμενο δύο οποιωνδήποτε από τους αριθμούς 1, 3, 8 και 120, αυξημένο κατά 1, είναι τέλειο τετράγωνο: η τετράδα του Fermat.
- 5: Ο πολλαπλασιασμός 203313 × 657624 δίνει το ίδιο γινόμενο ακόμη και όταν αντιστρέψουμε τα ψηφία των δύο παραγόντων.
- 6: Από τους φυσικούς έως τους μιγαδικούς: η ιεραρχία των αριθμητικών συνόλων και η διάκριση αλγεβρικών και υπερβατικών αριθμών.
- 7: Δώδεκα σημαντικές μαθηματικές σταθερές, από το π και το e έως τη σταθερά Ωμέγα, με ορισμούς, τιμές και βασικές ιδιότητες.
- 8: Τα πολλαπλάσια του 76923 από το 1 έως το 12 σχηματίζουν δύο κυκλικές οικογένειες ψηφίων, με το μυστικό κρυμμένο στο 1/13.
- 9: Ένα αριθμητικό τετράγωνο 16 πενταψήφιων αριθμών από την Ινδία, που η λαϊκή δοξασία συνέδεε με την εύρεση συζύγου.
- 10: Γιατί στη Java δύο αντικείμενα Integer με τιμή 127 βγαίνουν ίσα με τον τελεστή ==, ενώ με τιμή 128 μπορεί να βγουν διαφορετικά.
- 11: Η τετραφοβία εξηγεί γιατί σε ορισμένα κτίρια της Ανατολικής Ασίας λείπει ο αριθμός 4 και τι σημαίνει το 4 στα Μαθηματικά.
- 12: Ευτυχισμένοι αριθμοί: αθροίζουμε επανειλημμένα τα τετράγωνα των ψηφίων και βλέπουμε αν καταλήγουμε στο 1 ή σε έναν κύκλο.
- 13: Τρισκαιδεκαφοβία, Παρασκευή και Τρίτη και 13: τι είναι ο φόβος του αριθμού 13 και ποιες μαθηματικές ιδιότητες έχει το 13.
- 14: Πώς ο αριθμός 0.7734 γίνεται HELLO όταν γυρίσουμε ανάποδα την αριθμομηχανή, με πίνακα αντιστοιχιών και μια πρόκληση.
- 15: Πόσους θετικούς διαιρέτες έχει ο googolplex; Η ανάλυση σε πρώτους παράγοντες δίνει έναν αριθμό με μόλις 201 ψηφία.
- 16: Προσθέσεις με διαδοχικά εννιάρια και τριάρια σχηματίζουν ένα αριθμητικό μοτίβο που εξηγείται από τα κρατούμενα της πρόσθεσης.
