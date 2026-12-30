# sk2 group C: posts 58–86

## Duplicates
No duplicates in posts 58–86. All 42 positions (sk_fen_sk2C.tsv, plus #64) were compared by script, also mirrored and with colours exchanged, with every sk_fen_*.tsv file of the job. KEEP all posts 58–86 except #63 (DRAFT below); DELETE none.

## DRAFT 63
1417494261761876886. The post is only an AI-made picture with a diagram that is not a chess position: two white kings (ε1 and θ5), two black queens (δ8 and ζ6) and three black knights (β8, γ6, η8). The text gives no position. Read as printed: rnbq1bnr/ppp2ppk/2n2q2/3pp2K/4P3/2NP1N2/PP3PPP/R1BQKB1R. Repairs tried with the full search (sk2C_s.cpp), White to play: king ε1 removed, no mate in 2; king θ5 removed, no mate in 2; the piece on θ5 read as a knight, no mate in 2. With a white queen on θ5 Black would be in check while White is to move. With Black to move and the king ε1 removed there is mate in 1 (g7g6, f6g6), so the statement «ματ σε 2» fits nothing.

## 58 — Shinkman #2
OLD:
```
alt="Ματ σε 2"/></a></div><div style="text-align: right;">William Anthony Shinkman, 1880</div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: τα λευκά παίζουν και κάνουν ματ σε 2 κινήσεις, πρόβλημα του W. A. Shinkman"/></a></div><div style="text-align: right;">William Anthony Shinkman, <i>La Presse</i>, 22 Φεβρουαρίου 1880</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρζ3, Ββ5, Πδ6. Μαύρα: Ργ2, Αγ1, πιόνι γ3.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Πδ1!</b> Ο πύργος προσφέρεται στον βασιλιά και τα μαύρα βρίσκονται σε τσούγκτσβανγκ: κάθε κίνησή τους χαλάει την άμυνα.</p>
<ul><li>1…Ρ×δ1 2.Βε2#</li><li>1…Αβ2 2.Βα4#</li><li>1…Α οπουδήποτε στη διαγώνιο γ1–θ6 ή στο α3 2.Ββ1#</li></ul>
</details>

```
Evidence: FEN 8/8/3R4/1Q6/8/2p2K2/2k5/2b5 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is d6d1, no mate in fewer than 2 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 81176, Shinkman, William Anthony, La Presse, 1880-02-22, no. 353, #2, 1.Rd6-d1.

## 59 — Kalendovský #2
OLD:
```
alt="Ματ σε 2"/></a></div><div style="text-align: right;">Jan Kalendovský</div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: δύο λευκοί πύργοι εναντίον αξιωματικού και πιονιού, ματ σε 2 κινήσεις"/></a></div><div style="text-align: right;">Jan Kalendovský</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρε1, Πα2, Πδ1. Μαύρα: Ρθ1, Αη1, πιόνι θ2.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Πζ2!</b> Τα μαύρα έχουν μία μόνο νόμιμη κίνηση, γιατί ο αξιωματικός είναι το μόνο κομμάτι που κινείται.</p>
<ul><li>1…Α×ζ2+ 2.Ρ×ζ2#</li></ul>
<p>Ο λευκός βασιλιάς παίρνει τον αξιωματικό και ανοίγει τη γραμμή του πύργου δ1 προς τον μαύρο βασιλιά, που έχει κλεισμένο το θ2 από το δικό του πιόνι. Το η2 το φυλάει ο λευκός βασιλιάς.</p>
</details>

```
Evidence: FEN 8/8/8/8/8/8/R6p/3RK1bk w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is a2f2, no mate in fewer than 2 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 314469, Kalendovský, Jan, no source given, #2, 1.Rf2.

## 60 — Vorrath #2
OLD:
```
alt="Ματ σε 2"/></a></div><div style="text-align: right;">August Vorrath</div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: πύργος και δύο λευκοί αξιωματικοί εναντίον ενός πιονιού, ματ σε 2 κινήσεις"/></a></div><div style="text-align: right;">August Vorrath, <i>Brownson’s Chess Journal</i>, Μάιος 1877</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρα5, Πγ8, Αδ5, Αε5. Μαύρα: Ργ5, πιόνι γ6.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Πδ8!</b> Ο πύργος φεύγει από τη στήλη γ και αφήνει στα μαύρα μία μόνο νόμιμη κίνηση.</p>
<ul><li>1…γ×δ5 2.Πγ8#</li></ul>
<p>Ο πύργος επιστρέφει στο τετράγωνο από όπου ξεκίνησε. Το πιόνι που έφυγε από το γ6 του άνοιξε τη στήλη.</p>
</details>

```
Evidence: FEN 2R5/8/2p5/K1kBB3/8/8/8/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is c8d8, no mate in fewer than 2 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 124337, Vorrath, August, Brownson's Chess Journal, 1877-05, no. 1361, #2, 1.Rc8-d8.

## 61 — Baird #2
OLD:
```
<p><strong>Δημιουργός:</strong> Mrs. W. J. Baird.</p>
```
NEW:
```
<p><strong>Δημιουργός:</strong> Mrs. W. J. Baird (Edith Elina Helen Baird), <i>Illustrated Sporting and Dramatic News</i>, 1902.</p>
```
Evidence: YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 43187, Baird, Edith Elina Helen, Illustrated Sporting and Dramatic News, 1902, #2.

OLD:
```
<p><strong>Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.</strong></p>
```
NEW:
```
<p><strong>Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.</strong></p>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρβ2, Βζ3, Ιβ3, Ιδ3. Μαύρα: Ργ4, Ιζ6, πιόνια β5, δ6.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Βε2!</b> Η βασίλισσα δίνει στον μαύρο βασιλιά το τετράγωνο δ5, και τα μαύρα είναι σε τσούγκτσβανγκ.</p>
<ul><li>1…Ρδ5 2.Ιβ4#</li><li>1…δ5 2.Βγ2#</li><li>1…β4 2.Ιζ4#</li><li>1…Ι οπουδήποτε 2.Βε4#</li></ul>
<p>Αν ο ίππος πάει στο ε4, η βασίλισσα τον παίρνει: 2.Β×ε4#.</p>
</details>
```
Evidence: FEN 8/8/3p1n2/1p6/2k5/1N1N1Q2/1K6/8 w ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is f3e2, no mate in fewer than 2 moves. All lines were played through python-chess (sk2C_gen.py).

## 62 — Mott-Smith #2
OLD:
```
<p><strong>Δημιουργός:</strong> Geoffrey Mott-Smith.</p>
```
NEW:
```
<p><strong>Δημιουργός:</strong> Geoffrey Mott-Smith, <i>The Chess Review</i>, Αύγουστος 1937.</p>
```
Evidence: YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 1478, Mott-Smith, Geoffrey Arthur, The Chess Review, 1937-08, p. 191, #2, 1.Sf2-e4.

OLD:
```
<p><strong>Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.</strong></p>
```
NEW:
```
<p><strong>Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.</strong></p>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρη5, Βγ3, Αδ7, Ιζ2, πιόνι δ6. Μαύρα: Ρδ5, πιόνι ε7.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ιε4!</b> Ο ίππος προσφέρεται στον βασιλιά και τα μαύρα είναι σε τσούγκτσβανγκ.</p>
<ul><li>1…Ρ×ε4 2.Αγ6#</li><li>1…ε×δ6 2.Ιζ6#</li><li>1…ε6 2.Αγ6#</li><li>1…ε5 2.Βδ3#</li></ul>
</details>
```
Evidence: FEN 8/3Bp3/3P4/3k2K1/8/2Q5/5N2/8 w ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is f2e4, no mate in fewer than 2 moves. All lines were played through python-chess (sk2C_gen.py).

## 64 — Loyd, lone king #3
OLD:
```
Ματ σε τρεις κινήσεις. Sam Loyd<br />
```
NEW:
```
<p>Στο πρόβλημα αυτό του Sam Loyd (<i>The Chess Monthly</i>, Μάιος 1858) τα λευκά έχουν όλα τα κομμάτια στην αρχική τους παράταξη. Ο Loyd ζητούσε να μπει ο μαύρος βασιλιάς σε τέτοιο τετράγωνο, ώστε να γίνεται ματ σε τρεις κινήσεις. Εδώ είναι στο θ4.</p>
<p><b>Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.</b></p>
<p>Το πρόβλημα παρουσιάζεται στο βίντεο «Sam Lloyd’s Chess Puzzle: Lonely King on h4 Mated in 3 Moves» του καναλιού S3 Stores. Το σωστό όνομα είναι Loyd, με ένα l.</p>

```
Evidence: oEmbed answers 200: title «Sam Lloyd's Chess Puzzle: Lonely King on h4 Mated in 3 Moves», author «S3 Stores»; the still of the video carries the words «Sam Loyd - Lonely King» and shows the position after 1.d4 Kg4 2.e4+. YACPDB id 60728: Loyd, Samuel, The Chess Monthly, 1858-05, «Place the Black King on the board so that he can be mated in three moves», a) +bKh4, 1.d2-d4; the same with bKh4 id 564453.

OLD:
```
</tbody></table></div>
```
NEW:
```
</tbody></table>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρε1, Βδ1, Πα1, Πθ1, Αγ1, Αζ1, Ιβ1, Ιη1, πιόνια α2, β2, γ2, δ2, ε2, ζ2, η2, θ2. Μαύρα: Ρθ4.</p>
<details><summary>Απάντηση</summary>
<p><b>1.δ4!</b> Ο βασιλιάς έχει δύο απαντήσεις.</p>
<ul><li>1…Ρη4 2.ε4+ Ρθ4 3.η3#</li><li>1…Ρθ5 2.Βδ3 Ρη4 3.Βθ3#</li><li>1…Ρθ5 2.Βδ3 Ρθ4 3.Βθ3#</li></ul>
</details>
</div>
```
Evidence: FEN 8/8/8/8/7k/8/PPPPPPPP/RNBQKBNR w KQ - 0 1 ; full search of all moves (sk2C_s.cpp): the only first move that forces mate in 3 is d2d4, no mate in 2. All lines were played through python-chess (sk2C_gen.py).

## 65 — five #3 problems
OLD:
```
<div dir="ltr" style="text-align: left;" trbidi="on"><div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Πρόβλημα Σκάκι № 195" src="http://chesspuzzle.ru/chess/board195.gif" /></div><div style="text-align: center;"><span class="Apple-style-span" style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;"><u>Ματ σε 3 κινήσεις</u></span></div><div style="text-align: center;"><span class="Apple-style-span" style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;"><u><br />
</u></span></div><div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 59 819" src="http://chesspuzzle.ru/chess/board59819.gif" /></div><div style="text-align: center;"><span class="Apple-style-span" style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;"><u>Ματ σε 3 κινήσεις</u></span><br />
<!--more--></div><div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 56 362" src="http://chesspuzzle.ru/chess/board56362.gif" /></div><div style="text-align: center;"><span class="Apple-style-span" style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;"><u>Ματ σε 3 κινήσεις</u></span><br />
<span class="Apple-style-span" style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;"><u><br />
</u></span><br />
<span class="Apple-style-span" style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;"><u><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 48 646" src="http://chesspuzzle.ru/chess/board48646.gif" /></u></span><br />
<span class="Apple-style-span" style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;"><u>Ματ σε 3 κινήσεις</u></span><br />
<span class="Apple-style-span" style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;"><u><br />
</u></span><br />
<span class="Apple-style-span" style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;"><u><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 299 333" src="http://chesspuzzle.ru/chess/board299333.gif" /></u></span><br />
<span class="Apple-style-span" style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px;"><u>Ματ σε 3 κινήσεις</u></span></div></div>
```
NEW:
```
<p>Πέντε προβλήματα από τη συλλογή ChessPuzzle. Σε όλα παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.</p>
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 1: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board195.gif" /></div>
<p style="text-align: center;"><b>Πρόβλημα 1.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />Ο δημιουργός δεν αναφέρεται στην πηγή.<br />Λευκά: Ρβ8, Αθ5, Ιε6, πιόνια δ7, ε5, ζ7. Μαύρα: Ρε7.</p>
<details><summary>Απάντηση</summary>
<p><b>1.δ8=Ι!</b> Προαγωγή σε ίππο. Τα μαύρα έχουν μία μόνο νόμιμη κίνηση, και ακολουθεί δεύτερη προαγωγή σε ίππο.</p>
<ul><li>1…Ρδ7 2.ζ8=Ι+ Ρε7 3.Ιγ6#</li></ul>
</details>
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 2: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board59819.gif" /></div>
<p style="text-align: center;"><b>Πρόβλημα 2.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />Stěpán Zimmermann, 1900<br />Λευκά: Ρθ6, Βα1, Ια8, πιόνια α3, β5, γ2, δ4, ζ2. Μαύρα: Ρδ5, Πθ8, Αη8, πιόνια δ6, δ7, ε7, θ7.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Βδ1!</b> Απειλεί 2.Ιγ7+ Ργ4 3.Βδ3# ή 2…Ρε4 3.Βη4#.</p>
<ul><li>1…Ρε4 2.Βη4+ Ρδ5 3.Ιβ6#</li><li>1…Ργ4 2.Βδ3+ Ρδ5 3.Ιγ7#</li><li>1…Ρε6 2.Ιγ7+ Ρζ5 3.Βζ3#</li><li>1…Αε6 2.Βδ3 και σε κάθε απάντηση 3.Ιγ7# ή Ιβ6# ή γ4#</li></ul>
</details>
<!--more-->
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 3: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board56362.gif" /></div>
<p style="text-align: center;"><b>Πρόβλημα 3.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />Milivoj Nešić, <i>Politika</i>, 1998 (δεύτερο βραβείο)<br />Λευκά: Ρδ6, Ββ1, Πθ5, Αδ3, πιόνια γ2, ε2. Μαύρα: Ρδ2, πιόνι α5.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Πθ4!</b> Τσούγκτσβανγκ: τα μαύρα έχουν τρεις κινήσεις.</p>
<ul><li>1…Ρε3 2.Βε1 α4 3.Πε4#</li><li>1…Ργ3 2.Βγ1 α4 3.Πγ4#</li><li>1…α4 2.Ββ4+ Ρε3 3.Βζ4#</li><li>1…α4 2.Ββ4+ Ρδ1 3.Πθ1#</li></ul>
</details>
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 4: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board48646.gif" /></div>
<p style="text-align: center;"><b>Πρόβλημα 4.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />Oskar Blumenthal, <i>Deutsches Wochenschach</i>, 3 Νοεμβρίου 1907<br />Λευκά: Ρζ5, Βα4. Μαύρα: Ρθ5, Ια7, Ιβ4, πιόνια δ4, ζ7.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ββ3!</b> Απειλεί 2.Βθ3#.</p>
<ul><li>1…Ρθ6 2.Β×ζ7 και σε κάθε απάντηση 3.Βη6#</li><li>1…Ρθ4 2.Βζ3 και σε κάθε απάντηση 3.Βη4#</li><li>1…δ3 2.Ββ2 και σε κάθε απάντηση 3.Βθ8# ή Βθ2#</li><li>1…Ιδ3 2.Ββ8 και σε κάθε απάντηση 3.Βθ8# ή Βθ2#</li></ul>
<p>Στις άλλες κινήσεις ακολουθεί αμέσως 2.Βθ3#.</p>
</details>
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 5: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board299333.gif" /></div>
<p style="text-align: center;"><b>Πρόβλημα 5.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />Araz Almammadov, <i>Olimpiya dünyası</i>, 2008<br />Λευκά: Ρα8, Βγ3, Αδ4, πιόνια β2, β4, ζ3, ζ5. Μαύρα: Ρδ5, Πθ5, Αη5, πιόνια β3, β5, β6, ζ4, θ6.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Βε1!</b> Απειλεί 2.Βε6+ Ρ×δ4 3.Βε4#.</p>
<ul><li>1…Ρ×δ4 2.Βε4#</li><li>1…Ργ4 2.Βε4 και σε κάθε απάντηση 3.Α×β6# ή Α×ζ6#</li><li>1…Ργ6 2.Βε6+ Ργ7 3.Α×β6#</li><li>1…Ρδ6 2.Βε6+ Ργ7 3.Α×β6#</li></ul>
</details>
```
Evidence: (1) 1K6/3PkP2/4N3/4P2B/8/8/8/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is d7d8n, no mate in fewer than 3 moves. YACPDB has no match (30 problems with the same material searched). (2) N5br/3pp2p/3p3K/1P1k4/3P4/P7/2P2P2/Q7 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is a1d1, no mate in fewer than 3 moves. YACPDB id 59819, Zimmermann, Stěpán, 1900, #3. (3) 8/8/3K4/p6R/8/3B4/2PkP3/1Q6 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is h5h4, no mate in fewer than 3 moves. YACPDB id 56362, Нешић, Миливој С., Политика (Београд), 1998, 2nd Prize. (4) 8/n4p2/8/5K1k/Qn1p4/8/8/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is a4b3, no mate in fewer than 3 moves. YACPDB id 48646, Blumenthal, Oskar, Deutsches Wochenschach, 1907-11-03, no. 7830. (5) K7/8/1p5p/1p1k1Pbr/1P1B1p2/1pQ2P2/1P6/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is c3e1, no mate in fewer than 3 moves. YACPDB id 299333, Alməmmədov, Araz, Olimpiya dünyası, 2008, 2nd Comm.. All lines were played through python-chess (sk2C_gen.py), final positions are mate. Pictures: https://chesspuzzle.ru/chess/board195.gif answers 200 image/gif.

## 66 — five #3 problems, part 2
OLD:
```
<div dir="ltr" style="text-align: left;" trbidi="on"><div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 299 315" src="http://chesspuzzle.ru/chess/board299315.gif" /></div><div style="text-align: center;"><u>Ματ σε 3 κινήσεις</u></div><div style="text-align: center;"><u><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 299 309" src="http://chesspuzzle.ru/chess/board299309.gif" /></u></div><div style="text-align: center;"><u><span class="Apple-style-span" style="-webkit-text-decorations-in-effect: none;"><u>Ματ σε 3 κινήσεις</u></span></u><br />
<!--more--></div><div style="text-align: center;"><u><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 299 148" src="http://chesspuzzle.ru/chess/board299148.gif" /></u></div><div style="text-align: center;"><u>Ματ σε 3 κινήσεις</u></div><div style="text-align: center;"><u><span class="Apple-style-span" style="-webkit-text-decorations-in-effect: none;"><u><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 299 108" src="http://chesspuzzle.ru/chess/board299108.gif" /></u></span></u></div><div style="text-align: center;"><u><span class="Apple-style-span" style="-webkit-text-decorations-in-effect: none;"><u>Ματ σε 3 κινήσεις</u></span></u></div><div style="text-align: center;"><u><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 298 954" src="http://chesspuzzle.ru/chess/board298954.gif" /></u></div><div style="text-align: center;"><u>Ματ σε 3 κινήσεις</u></div></div>
```
NEW:
```
<p>Πέντε ακόμη προβλήματα από τη συλλογή ChessPuzzle. Σε όλα παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.</p>
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 1: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board299315.gif" /></div>
<p style="text-align: center;"><b>Πρόβλημα 1.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />Vladimír Pachman, διαγωνισμός <i>Paris – Prague</i>, 1946<br />Λευκά: Ρα8, Πε4, Πθ4, Αζ1, Αθ2. Μαύρα: Ρθ1, Βα5, Πα2, Αα1, Ιβ1, Ιβ8, πιόνια α6, β5, γ3, δ4.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Πε1!</b> Ο πύργος στήνεται πίσω από τον αξιωματικό ζ1 και απειλεί 2.Αη3+ Ρη1 3.Αθ3#.</p>
<ul><li>1…Π×θ2 2.Αθ3#</li><li>1…Πη2 2.Αη3+ Ρη1 3.Αε2#</li><li>1…Πζ2 2.Αε2+ Ρη2 3.Πη1#</li><li>1…Πε2 2.Π×ε2 και σε κάθε απάντηση 3.Αη2#</li><li>1…γ2 2.Πε2 και σε κάθε απάντηση 3.Αη2#</li><li>1…Ιδ2 2.Αε5+ Ρη1 3.Α×δ4#</li></ul>
</details>
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 2: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board299309.gif" /></div>
<p style="text-align: center;"><b>Πρόβλημα 2.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />Vladimír Pachman, διαγωνισμός <i>Paris – Prague</i>, 1946<br />Λευκά: Ρθ8, Βα8, Ιζ6, Ιη3, πιόνι ε5. Μαύρα: Ργ7, Αδ2, πιόνια β6, γ2, γ3, γ5, η5, θ2, θ6.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ιηε4!</b> Απειλεί 2.ε6 και μετά 3.Ιε8# ή 3.Ιδ5#.</p>
<ul><li>1…β5 2.Ιδ5+ Ρδ7 3.Ι×γ5#</li><li>1…Αζ4 2.Ι×γ3 και σε κάθε απάντηση 3.Ιγδ5# ή Ιβ5#</li><li>1…Αε3 2.Ι×γ3 και σε κάθε απάντηση 3.Ιγδ5# ή Ιβ5#</li><li>1…θ1=Β 2.ε6 Β×ε4 3.Ιε8#</li><li>1…θ1=Β 2.ε6 Βθ5 3.Ιδ5#</li></ul>
</details>
<!--more-->
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 3: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board299148.gif" /></div>
<p style="text-align: center;"><b>Πρόβλημα 3.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />Igor Agapov, διαγωνισμός <i>Mikhail Marandyuk-60 JT</i>, 2010<br />Λευκά: Ρα6, Βζ1, Πε2, Αθ7, Ιε6, πιόνι β5. Μαύρα: Ρε7, πιόνι ζ7.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Αη6!</b> Ο αξιωματικός προσφέρεται και τα μαύρα είναι σε τσούγκτσβανγκ.</p>
<ul><li>1…ζ×η6 2.Βζ8+ Ρδ7 3.Βδ8#</li><li>1…ζ×ε6 2.Πδ2 ε5 3.Βζ7#</li><li>1…ζ5 2.Βζ4 Ρδ7 3.Βγ7#</li><li>1…ζ5 2.Βζ4 Ρζ6 3.Βη5#</li><li>1…ζ6 2.Βδ1 ζ5 3.Βδ8#</li><li>1…Ρδ6 2.Βδ1+ Ρε7 3.Βδ8#</li><li>1…Ρε8 2.Β×ζ7#</li></ul>
</details>
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 4: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board299108.gif" /></div>
<p style="text-align: center;"><b>Πρόβλημα 4.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />Yuri Kalugin, <i>Problemas</i>, 1979<br />Λευκά: Ρζ8, Βθ5, Πγ7, Αγ3, Ιε7, πιόνι α6. Μαύρα: Ρβ6, Αζ5, πιόνι δ7.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Βε8!</b> Απειλεί 2.Ββ8+.</p>
<ul><li>1…Ρ×γ7 2.Βδ8+ Ρ×δ8 3.Αα5#</li><li>1…Ρ×γ7 2.Βδ8+ Ρδ6 3.Ββ6#</li><li>1…Ρ×α6 2.Βα8+ Ρβ5 3.Βα5#</li><li>1…Ρβ5 2.Ββ8+ Ρα4 3.Ββ4#</li><li>1…δ5 2.Βγ6#</li><li>1…Α σε άλλο τετράγωνο 2.Ββ8+ Ρ×α6 3.Πα7#</li></ul>
<p>Στην πρώτη βαριάντα η βασίλισσα θυσιάζεται και τραβά τον βασιλιά στο δ8, όπου ο αξιωματικός δίνει ματ από το α5.</p>
</details>
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 5: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board298954.gif" /></div>
<p style="text-align: center;"><b>Πρόβλημα 5.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />Vladimir Kozhakin, <i>Troll</i>, 12 Μαΐου 2010<br />Λευκά: Ρβ4, Βη5, Ιγ3, Ιδ5. Μαύρα: Ρδ3, πιόνι γ6.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Βη4!</b> Απειλεί 2.Βδ1#.</p>
<ul><li>1…γ×δ5 2.Βε2+ Ρδ4 3.Ιβ5#</li><li>1…γ5+ 2.Ρα3 και σε κάθε απάντηση 3.Βδ1#</li><li>1…Ργ2 2.Βδ1+ Ρβ2 3.Ββ1#</li><li>1…Ρδ2 2.Βδ1#</li></ul>
</details>
```
Evidence: (1) Kn6/8/p7/qp6/3pR2R/2p5/r6B/bn3B1k w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is e4e1, no mate in fewer than 3 moves. YACPDB id 299315, Pachman, Vladimír, Paris - Prague, 1946, 1st HM. (2) Q6K/2k5/1p3N1p/2p1P1p1/8/2p3N1/2pb3p/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is g3e4, no mate in fewer than 3 moves. YACPDB id 299309, Pachman, Vladimír, Paris - Prague, 1946. (3) 8/4kp1B/K3N3/1P6/8/8/4R3/5Q2 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is h7g6, no mate in fewer than 3 moves. YACPDB id 299148, Агапов, Игорь Алексеевич, Mikhail Marandyuk-60 JT, 2010, 6th HM. (4) 5K2/2RpN3/Pk6/5b1Q/8/2B5/8/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is h5e8, no mate in fewer than 3 moves. YACPDB id 299108, Калугин, Юрий Владимирович, Problemas, 1979. (5) 8/8/2p5/3N2Q1/1K6/2Nk4/8/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is g5g4, no mate in fewer than 3 moves. YACPDB id 298954, Кожакин, Владимир Владимирович, Troll, 2010-05-12, no. 1003. All lines were played through python-chess (sk2C_gen.py), final positions are mate. Pictures: https://chesspuzzle.ru/chess/board195.gif answers 200 image/gif.

## 67 — Kling, mate with the pawn
OLD:
```
Τα λευκά κάνουν ματ με το πιόνι, σε τρεις κινήσεις.
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε τρεις κινήσεις. Το ματ πρέπει να το δώσει το πιόνι.
```
Evidence: The statement made explicit; source text «White to mate with the pawn in three moves», https://www.futilitycloset.com/2012/04/13/black-and-white-39/

OLD:
```
alt="http://books.google.com/books?id=QFFAAAAAYAAJ&amp;source=gbs_navlinks_s"
```
NEW:
```
alt="Σκακιστικό διάγραμμα: λευκή βασίλισσα, αξιωματικός και πιόνι εναντίον μόνου βασιλιά, ματ με το πιόνι σε 3 κινήσεις"
```
Evidence: A web address stood in the alt text.

OLD:
```
Joseph Kling (Chess Euclid, 1849)</div>
```
NEW:
```
Joseph Kling, <i>Chess Euclid</i>, 1849</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρζ6, Βα6, Αζ4, πιόνι ε5. Μαύρα: Ρζ8.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Βα2!</b> Η βασίλισσα αφήνει στον μαύρο βασιλιά μία μόνο κίνηση.</p>
<ul><li>1…Ρε8 2.Βα8+ Ρδ7 3.ε6#</li></ul>
<p>Χωρίς τον όρο του πιονιού το ματ θα γινόταν αμέσως, με 1.Βα8# ή 1.Βγ8#. Με τον όρο αυτόν η λύση είναι μοναδική.</p>
</details>

```
Evidence: FEN 5k2/8/Q4K2/4P3/5B2/8/8/8 w ; sk2C_s.cpp with the condition «the mating move is made by the pawn»: only first move a6a2, no shorter pawn mate; without the condition mate.py gives mate in 1 (Qa8#, Qc8#). The source gives the same solution: https://www.futilitycloset.com/2012/04/13/black-and-white-39/ «White to mate with the pawn in three moves … 1. Qa2 Ke8 2. Qa8+ Kd7 3. e6#».

## 68 — Kipping #3
OLD:
```
alt="▪ Σκάκι - Πρόβλημα 13"
```
NEW:
```
alt="Σκακιστικό διάγραμμα: δύο λευκοί ίπποι και αξιωματικός εναντίον πύργου και πιονιού, ματ σε 3 κινήσεις"
```
Evidence: The old alt text was the old title.

OLD:
```

C S Kipping</div>
```
NEW:
```

C. S. Kipping</div>
```
Evidence: Typography.

OLD:
```

Manchester City News 1911</div>
```
NEW:
```

<i>Manchester City News</i>, Μάιος 1911</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρα4, Αδ5, Ια6, Ιγ6. Μαύρα: Ρα8, Πη2, πιόνι ε2.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ρα5!</b> Ο βασιλιάς πλησιάζει, αν και επιτρέπει στα μαύρα προαγωγή με σαχ.</p>
<ul><li>1…Ρβ7 2.Ιε7+ Ρα7 3.Ιγ8#</li><li>1…Πη8 2.Ιδ4+ Ρα7 3.Ιβ5#</li><li>1…Πη7 2.Ιε7+ Ρα7 3.Ιγ8#</li><li>1…Πη6 2.Ρβ6 Π×γ6+ 3.Α×γ6#</li></ul>
<p>Με 1…ε1=Β+ ακολουθεί 2.Ρβ6, και σε κάθε απάντηση δίνει ματ ένας από τους δύο ίππους.</p>
</details>

```
Evidence: FEN k7/8/N1N5/3B4/K7/8/4p1r1/8 w ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is a4a5, no mate in fewer than 3 moves. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 49416, Kipping, Cyril Henry Stanley, Manchester City News, 1911-05, #3, 1.Ka4-a5.

## 69 — Havel #3
OLD:
```
alt="▪ Σκάκι - Πρόβλημα 25"/></a></div>
<div style="text-align: right;">
M.Havel, Vecerni Praha, 1959</div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις, πρόβλημα του M. Havel"/></a></div>
<div style="text-align: right;">
Miroslav Havel, <i>Večerní Praha</i>, 2 Απριλίου 1959</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρα8, Βα4, Πζ2, Πζ3, Ιδ6, πιόνι η3. Μαύρα: Ρθ3, Αζ4, Αη6, Ιβ2, πιόνια α2, ζ5, θ4.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ιε4!</b> Απειλεί 2.η×ζ4+ Ρη4 3.Ιζ6#.</p>
<ul><li>1…ζ×ε4 2.Βδ7+ Αζ5 3.Β×ζ5#</li><li>1…θ×η3 2.Π×η3+ Ρθ4 3.Πθ2#</li><li>1…Α×η3 2.Ιη5#</li><li>1…Ρη4 2.Π×ζ4+ Ρθ5 3.Π×θ4#</li><li>1…Αθ5 2.Ιη5+ Ρη4 3.Β×ζ4#</li><li>1…Αθ6 2.Ιη5+ Α×η5 3.η4#</li></ul>
</details>

```
Evidence: FEN K7/8/3N2b1/5p2/Q4b1p/5RPk/pn3R2/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is d6e4, no mate in fewer than 3 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 52105, Havel, Miroslav, Večerní Praha, 1959-04-02, #3.

## 70 — Linß #3 1988
OLD:
```
alt="▪ Σκάκι - Πρόβλημα 27"/></a>΄</div>
<div style="text-align: right;">
T.Linss, NBI, 1988</div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις, πρόβλημα του T. Linß"/></a></div>
<div style="text-align: right;">
Torsten Linß, <i>Neue Berliner Illustrierte</i>, 1988</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρε8, Αβ8, Ιγ7, Ιη4, πιόνι ε4. Μαύρα: Ρδ6, Αε3, Ιγ4, πιόνια γ5, γ6, δ7, η7.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ρζ8!</b> Απειλεί 2.Ιε8+ Ρε6 3.Ι×η7#.</p>
<ul><li>1…Ιβ6 2.Ρζ7 και σε κάθε απάντηση 3.Ιε8# ή Ιε6#</li><li>1…Αθ6 2.Ια6+ Ρε6 3.Ι×γ5#</li><li>1…Αδ4 2.Ιδ5+ Ρε6 3.Ιζ4#</li><li>1…Ιδ2 2.ε5#</li><li>1…η6 2.Ιε8+ Ρε6 3.Ιη7#</li></ul>
<p>Ο βασιλιάς προλαβαίνει έτσι να παίξει 2.Ρζ7, όταν ο μαύρος ίππος φύγει προς το β6, το α5, το α3 ή το β2.</p>
</details>

```
Evidence: FEN 1B2K3/2Np2p1/2pk4/2p5/2n1P1N1/4b3/8/8 w ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is e8f8, no mate in fewer than 3 moves. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 54020, Linß, Torsten, Neue Berliner Illustrierte, 1988, #3. A stray accent after the picture is removed.

## 71 — Linß #3 1985
OLD:
```
alt="▪ Σκάκι - Πρόβλημα 30"/></a>΄</div>
<div style="text-align: right;">
T.Linss, Tribune, 1985</div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις, πρόβλημα του T. Linß"/></a></div>
<div style="text-align: right;">
Torsten Linß, <i>Tribüne</i>, 31 Μαΐου 1985</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρβ6, Αη7, Ιγ2, Ιδ6, πιόνια δ3, ε3, ε5. Μαύρα: Ρδ5, Πα4, Πθ4, Αε6, πιόνια α6, β5.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ιε8!</b> Απειλεί 2.Ιγ7#. Τα μαύρα αμύνονται μόνο αν ένας πύργος φτάσει στο γ4 και φυλάξει το γ7.</p>
<ul><li>1…Πθγ4 2.ε4+ Π×ε4 3.Ιγ7#</li><li>1…Παγ4 2.Ιβ4+ Π×β4 3.Ιγ7#</li></ul>
<p>Ο πύργος που πάει στο γ4 κόβει τη γραμμή του άλλου πύργου. Έτσι φυλάει μόνος του και το γ7 και το τετράγωνο όπου δίνεται το σαχ (ε4 ή β4). Αναγκάζεται να πάρει εκεί και αφήνει το γ7.</p>
</details>

```
Evidence: FEN 8/6B1/pK1Nb3/1p1kP3/r6r/3PP3/2N5/8 w ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is d6e8, no mate in fewer than 3 moves. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 54014, Linß, Torsten, Tribüne, 1985-05-31, #3, 1.Sd6-e8. A stray accent after the picture is removed.

## 72 — eight problems
OLD:
```
<div dir="ltr" style="text-align: left;" trbidi="on">
<div style="text-align: center;">
<a href="http://chesspuzzle.ru/problem/89964"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board89964.gif" alt="▪ Ματ σε 3 κινήσεις"/></a>&nbsp; &nbsp;&nbsp;<a href="http://chesspuzzle.ru/problem/89961"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board89961.gif" alt="▪ Ματ σε 3 κινήσεις - Εικόνα 2"/><!--more--></a></div>
<div style="text-align: center;">
<a href="http://chesspuzzle.ru/problem/89960"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board89960.gif" alt="▪ Ματ σε 3 κινήσεις - Εικόνα 3"/></a>&nbsp; &nbsp;&nbsp;<a href="http://chesspuzzle.ru/problem/89959"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board89959.gif" alt="▪ Ματ σε 3 κινήσεις - Εικόνα 4"/></a></div>
<div style="text-align: center;">
<a href="http://chesspuzzle.ru/problem/89958"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board89958.gif" alt="▪ Ματ σε 3 κινήσεις - Εικόνα 5"/></a>&nbsp; &nbsp;&nbsp;<a href="http://chesspuzzle.ru/problem/89957"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board89957.gif" alt="▪ Ματ σε 3 κινήσεις - Εικόνα 6"/></a></div>
<div style="text-align: center;">
<a href="http://chesspuzzle.ru/problem/89956"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board89956.gif" alt="▪ Ματ σε 3 κινήσεις - Εικόνα 7"/></a>&nbsp; &nbsp;&nbsp;<a href="http://chesspuzzle.ru/problem/89955"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board89955.gif" alt="▪ Ματ σε 3 κινήσεις - Εικόνα 8"/></a></div>
</div>
```
NEW:
```
<p>Οκτώ προβλήματα από τη συλλογή ChessPuzzle. Σε όλα παίζουν τα λευκά. Επτά είναι ματ σε 3 κινήσεις, και το έβδομο στη σειρά λύνεται σε 2.</p>
<div style="text-align: center;"><a href="https://chesspuzzle.ru/problem/89964"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 1: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board89964.gif" /></a></div>
<p style="text-align: center;"><b>Πρόβλημα 1.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />J. Ernest Halliwell, <i>The Cricket and Football Field</i>, 1896 (βραβείο)<br />Λευκά: Ρα1, Βζ7, Αδ5, Αε3, πιόνι γ2. Μαύρα: Ρε5, Αζ5, πιόνια γ3, ε4.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Αε6!</b> Ο αξιωματικός προσφέρεται και τα μαύρα είναι σε τσούγκτσβανγκ.</p>
<ul><li>1…Α×ε6 2.Βε7 Ρζ5 3.Βη5#</li><li>1…Α×ε6 2.Βε7 Ρδ5 3.Βγ5#</li><li>1…Ρδ6 2.Α×ζ5 Ρε5 3.Βε6#</li><li>1…Ρδ6 2.Α×ζ5 Ργ6 3.Βδ7#</li><li>1…Α σε άλλο τετράγωνο 2.Αζ4+ Ρδ4 3.Βα7#</li></ul>
</details>
<div style="text-align: center;"><a href="https://chesspuzzle.ru/problem/89961"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 2: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board89961.gif" /></a></div>
<p style="text-align: center;"><b>Πρόβλημα 2.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />J. Ernest Halliwell, <i>Hackney Mercury</i>, 1893 (τρίτο βραβείο)<br />Λευκά: Ρθ8, Ββ1, Αγ7, Αθ7, Ιδ6, πιόνια α3, β7, γ2, ε5. Μαύρα: Ρε6, πιόνια α4, ε7, ζ5.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ββ6!</b> Τσούγκτσβανγκ με πέντε βαριάντες.</p>
<ul><li>1…Ρδ7 2.Ββ5+ Ρ×γ7 3.β8=Β#</li><li>1…Ρδ5 2.Βα5+ Ργ6 3.β8=Ι#</li><li>1…Ρδ5 2.Βα5+ Ρδ4 3.Αβ6#</li><li>1…Ρ×ε5 2.Ι×ζ5+ Ρε4 3.Βγ6#</li><li>1…Ρ×ε5 2.Ι×ζ5+ Ρδ5 3.Ιε3#</li><li>1…ε×δ6 2.Β×δ6+ Ρζ7 3.Αη6#</li><li>1…ζ4 2.Αη8+ Ρ×ε5 3.Ββ2#</li></ul>
</details>
<!--more-->
<div style="text-align: center;"><a href="https://chesspuzzle.ru/problem/89960"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 3: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board89960.gif" /></a></div>
<p style="text-align: center;"><b>Πρόβλημα 3.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />Joseph Graham Campbell, <i>Morning Post</i>, 1856<br />Λευκά: Ρθ3, Βθ6, Αθ8, Ιγ3, πιόνια α3, ζ5. Μαύρα: Ργ5.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ρη4!</b> Τα μαύρα έχουν μία μόνο νόμιμη κίνηση.</p>
<ul><li>1…Ργ4 2.Βθ2 Ργ5 3.Βγ7#</li><li>1…Ργ4 2.Βθ2 Ρδ3 3.Βε2#</li><li>1…Ργ4 2.Βθ2 Ρβ3 3.Βα2#</li></ul>
</details>
<div style="text-align: center;"><a href="https://chesspuzzle.ru/problem/89959"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 4: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board89959.gif" /></a></div>
<p style="text-align: center;"><b>Πρόβλημα 4.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />J. Ernest Halliwell, <i>The Chess Bouquet</i>, 1897<br />Λευκά: Ρζ6, Ββ2, Πβ8, Πθ4, Αη3, Ιβ4, Ιδ2. Μαύρα: Ρδ6, Βδ3, Πβ5, Πγ5, πιόνια γ4, γ7, δ7, ε5, ζ5, ζ7.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Πθ6!</b> Απειλεί 2.Ρ×ζ7#.</p>
<ul><li>1…γ6 2.Ρ×ζ7+ Ργ7 3.Ια6#</li><li>1…Πδ5 2.Ρ×ζ7+ Ργ5 3.Ια6#</li><li>1…Π×β4 2.Ρ×ζ7+ Ρδ5 3.Β×ε5#</li><li>1…Βε3 2.Βδ4+ Β×δ4 3.Ρ×ζ7#</li><li>1…Βε3 2.Βδ4+ Πδ5 3.Ι×γ4#</li><li>1…Βδ5 2.Β×ε5+ Β×ε5+ 3.Ρ×ζ7#</li><li>1…Β×η3 2.Ρ×ζ7+ Βη6+ 3.Π×η6#</li></ul>
</details>
<div style="text-align: center;"><a href="https://chesspuzzle.ru/problem/89958"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 5: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board89958.gif" /></a></div>
<p style="text-align: center;"><b>Πρόβλημα 5.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />R. Hallen, <i>Orillia Packet</i>, 1897<br />Λευκά: Ρζ8, Αβ1, Ιζ4, πιόνια β7, δ6. Μαύρα: Ρθ8, πιόνι γ2.</p>
<details><summary>Απάντηση</summary>
<p><b>1.β8=Π!</b> Προαγωγή σε πύργο. Το 1.β8=Β; αποτυγχάνει, γιατί μετά το 1…γ×β1=Β 2.Β×β1 είναι πατ.</p>
<ul><li>1…γ×β1=Β 2.Π×β1 Ρθ7 3.Πθ1#</li><li>1…Ρθ7 2.Πβ5 και σε κάθε απάντηση 3.Πθ5#</li><li>1…γ1=Β 2.Ρζ7+ Βγ8 3.Π×γ8#</li><li>1…γ1=Ι 2.Ρζ7#</li></ul>
</details>
<div style="text-align: center;"><a href="https://chesspuzzle.ru/problem/89957"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 6: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board89957.gif" /></a></div>
<p style="text-align: center;"><b>Πρόβλημα 6.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />R. Hallen, <i>Orillia Packet</i>, 1892. Την ίδια θέση, σε κατοπτρική μορφή, είχε δημοσιεύσει ο Walter Grimshaw στην <i>The Illustrated London News</i> στις 8 Μαρτίου 1879.<br />Λευκά: Ρα3, Βα8, Πβ7, Πθ3, Αε5, πιόνι δ3. Μαύρα: Ρη4, Πα5, Πθ5, Αα2, Αα7, πιόνια α4, γ5, ε6, η5, θ4.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Πβ3!</b> Απειλεί 2.Βζ3#.</p>
<ul><li>1…Ρζ5 2.Βε4#</li><li>1…α×β3+ 2.Ρβ2 και σε κάθε απάντηση 3.Βζ3# ή Βε4#</li></ul>
<p>Στις άλλες κινήσεις ακολουθεί αμέσως 2.Βζ3#.</p>
</details>
<div style="text-align: center;"><a href="https://chesspuzzle.ru/problem/89956"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 7: τα λευκά παίζουν και κάνουν ματ σε 2 κινήσεις" src="https://chesspuzzle.ru/chess/board89956.gif" /></a></div>
<p style="text-align: center;"><b>Πρόβλημα 7.</b> Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. (Το ChessPuzzle ζητά ματ σε 3 κινήσεις.)<br />R. Hallen, <i>Orillia Packet</i>, 1897<br />Λευκά: Ρα3, Βη2, Αγ7, Ιβ3, Ιβ6, πιόνι ε6. Μαύρα: Ργ3, Πε7, Αε1, Αθ5, πιόνια α6, β7, ζ6.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Βε4!</b> Απειλεί ματ στο γ4, στο δ5 και στο α4.</p>
<ul><li>1…Πδ7 2.Βγ4#</li><li>1…Π×γ7 2.Ιδ5#</li><li>1…Αε2 2.Ια4#</li><li>1…ζ5 2.Ιδ5#</li></ul>
<p>Το ChessPuzzle ζητά ματ σε 3 κινήσεις, αλλά η θέση λύνεται σε 2. Υπάρχει και χωριστή λύση σε 3 κινήσεις: 1.Αε5+ ζ×ε5 2.Βε4 ή 1…Ρδ3 2.Ιγ5+ Ρε3 3.Ιγ4#.</p>
</details>
<div style="text-align: center;"><a href="https://chesspuzzle.ru/problem/89955"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκακιστικό διάγραμμα 8: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις" src="https://chesspuzzle.ru/chess/board89955.gif" /></a></div>
<p style="text-align: center;"><b>Πρόβλημα 8.</b> Παίζουν τα λευκά και κάνουν ματ σε 3 κινήσεις.<br />James S. Hall, <i>South African Chess</i>, 1952<br />Λευκά: Ρθ7, Πζ4, Αη2, πιόνι θ4. Μαύρα: Ρθ5, Ιγ4, Ιε1.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Αγ6!</b> Απειλεί 2.Αε8#.</p>
<ul><li>1…Ιε5 2.Αε8+ Ιη6 3.Α×η6#</li><li>1…Ιε5 2.Αε8+ Ιζ7 3.Α×ζ7#</li><li>1…Ιδ6 2.Αδ5 και σε κάθε απάντηση 3.Αζ7# ή Αζ3#</li></ul>
<p>Στις άλλες κινήσεις ακολουθεί αμέσως 2.Αε8#.</p>
</details>
```
Evidence: (1) 8/5Q2/8/3Bkb2/4p3/2p1B3/2P5/K7 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is d5e6, no mate in fewer than 3 moves. YACPDB id 89964, Halliwell, J. Ernest, The Cricket and Football Field, 1896, Prize. (2) 7K/1PB1p2B/3Nk3/4Pp2/p7/P7/2P5/1Q6 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is b1b6, no mate in fewer than 3 moves. YACPDB id 89961, Halliwell, J. Ernest, Hackney Mercury, 1893, 3rd Prize. (3) 7B/8/7Q/2k2P2/8/P1N4K/8/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is h3g4, no mate in fewer than 3 moves. YACPDB id 89960, Campbell, Joseph Graham, Morning Post, 1856. (4) 1R6/2pp1p2/3k1K2/1rr1pp2/1Np4R/3q2B1/1Q1N4/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is h4h6, no mate in fewer than 3 moves. YACPDB id 89959, Halliwell, J. Ernest, The Chess Bouquet, 1897. (5) 5K1k/1P6/3P4/8/5N2/8/2p5/1B6 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is b7b8r, no mate in fewer than 3 moves. YACPDB id 89958, Hallen, R., Orillia Packet, 1897. (6) Q7/bR6/4p3/r1p1B1pr/p5kp/K2P3R/b7/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is b7b3, no mate in fewer than 3 moves. YACPDB id 89957, Hallen, R., Orillia Packet, 1892; mirrored position id 468614, Grimshaw, Walter, The Illustrated London News, 1879-03-08, no. 1829. (7) 8/1pB1r3/pN2Pp2/7b/8/KNk5/6Q1/4b3 w - - 0 1 ; full search (sk2C_s.cpp and mate.py): mate in 2 by g2e4 (only key in 2); in 3 moves also c7e5. The page https://chesspuzzle.ru/problem/89956 asks for mate in 3 («Мат в 3 хода»); YACPDB id 89956 has #2, 1.Qe4!. YACPDB id 89956, Hallen, R., Orillia Packet, 1897, #2, 1.Qe4. (8) 8/7K/8/7k/2n2R1P/8/6B1/4n3 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is g2c6, no mate in fewer than 3 moves. YACPDB id 89955, Hall, James S., South African Chess, 1952. All lines were played through python-chess (sk2C_gen.py), final positions are mate. Pictures: https://chesspuzzle.ru/chess/board195.gif answers 200 image/gif.

## 73 — Black mates in 3
OLD:
```
alt="Ματ σε 3"/></a></div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: η σκακιέρα από την πλευρά των μαύρων, που παίζουν και κάνουν ματ σε 3 κινήσεις"/></a></div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρθ4, Βζ4, Πα3, Πε7, Αη4, Ιβ3, πιόνια β5, γ4, θ3. Μαύρα: Ρθ6, Βη1, Πη2, Πη5, πιόνια η6, θ7. Το διάγραμμα δείχνει τη σκακιέρα από την πλευρά των μαύρων.</p>
<details><summary>Απάντηση</summary>
<p><b>1…Βζ2+!</b> Τα μαύρα θυσιάζουν τη βασίλισσα για να απομακρύνουν τη λευκή από το ζ4.</p>
<ul><li>1…Βζ2+ 2.Β×ζ2 Πθ5+ 3.Α×θ5 η5#</li><li>1…Βζ2+ 2.Βη3 Β×η3#</li></ul>
<p>Θυσιάζεται και ο πύργος: ο λευκός αξιωματικός πάει στο θ5 και ανοίγει έτσι η στήλη η για τον πύργο η2.</p>
</details>

```
Evidence: FEN 8/4R2p/6pk/1P4r1/2P2QBK/RN5P/6r1/6q1 b - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is g1f2, no mate in fewer than 3 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate. The board is drawn with h1 at the upper left corner (coordinates in the picture).

## 74 — #3 with Qh5
OLD:
```
alt="Ματ σε 3"/></a></div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις"/></a></div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρη1, Βθ5, Πδ4, Πε6, Αγ4, πιόνια β3, ε3, ζ2, η2, θ2. Μαύρα: Ρθ8, Βγ5, Πα8, Πδ8, Ιβ4, πιόνια α7, ζ5, η7, θ7.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Β×θ7+!</b> Η βασίλισσα θυσιάζεται για να ανοίξει η στήλη θ.</p>
<ul><li>1…Ρ×θ7 2.Πθ4+ Ρη8 3.Πε8#</li></ul>
<p>Στο τέλος ο πύργος ε6 ανοίγει τη διαγώνιο του αξιωματικού γ4 και δίνει διπλό σαχ.</p>
</details>

```
Evidence: FEN r2r3k/p5pp/4R3/2q2p1Q/1nBR4/1P2P3/5PPP/6K1 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is h5h7, no mate in fewer than 3 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate.

## 75 — #3 with a rook
OLD:
```
alt="Ματ σε 3"/></a></div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: λευκός πύργος και πιόνι εναντίον δύο μαύρων πιονιών, ματ σε 3 κινήσεις"/></a></div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρζ3, Πδ3, πιόνι γ4. Μαύρα: Ρθ3, πιόνια γ5, γ6.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Πε3!</b> Ο πύργος αφήνει στον βασιλιά δύο κινήσεις, και σε καθεμιά ακολουθεί ήσυχη λευκή κίνηση.</p>
<ul><li>1…Ρθ4 2.Πε5 Ρθ3 3.Πθ5#</li><li>1…Ρθ2 2.Ρζ2 Ρθ1 3.Πθ3#</li></ul>
<p>Στη δεύτερη βαριάντα ματ δίνει και το 2.Πε1 Ρθ3 3.Πθ1#.</p>
</details>

```
Evidence: FEN 8/8/2p5/2p5/2P5/3R1K1k/8/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is d3e3, no mate in fewer than 3 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate.

## 76 — Black mates in 3, Ng6
OLD:
```
alt="Ματ σε 3"/></a></div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: η σκακιέρα από την πλευρά των μαύρων, που παίζουν και κάνουν ματ σε 3 κινήσεις"/></a></div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρθ1, Βδ1, Πα1, Πζ1, Αγ1, Αγ4, Ιβ1, Ιη6, πιόνια α2, β2, γ3, δ5, η2, θ2. Μαύρα: Ρε8, Βθ4, Πα8, Πθ8, Αβ6, Αγ8, πιόνια α7, β7, γ7, δ7, ζ4, ζ7, η7, θ7. Το διάγραμμα δείχνει τη σκακιέρα από την πλευρά των μαύρων.</p>
<details><summary>Απάντηση</summary>
<p><b>1…Β×θ2+!</b> Η βασίλισσα θυσιάζεται για να τραβήξει τον βασιλιά στη στήλη θ.</p>
<ul><li>1…Β×θ2+ 2.Ρ×θ2 θ×η6+ 3.Βθ5 Π×θ5#</li></ul>
<p>Το πιόνι παίρνει τον ίππο και ανοίγει τη στήλη του πύργου θ8. Ο αξιωματικός β6 φυλάει το η1, γι’ αυτό ο βασιλιάς δεν μπορεί να γυρίσει πίσω.</p>
</details>

```
Evidence: FEN r1b1k2r/pppp1ppp/1b4N1/3P4/2B2p1q/2P5/PP4PP/RNBQ1R1K b kq - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is h4h2, no mate in fewer than 3 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate. The board is drawn with h1 at the upper left corner (coordinates in the picture).

## 77 — #3 rook and bishop
OLD:
```
alt="Ματ σε 3"/></div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: λευκός πύργος και αξιωματικός εναντίον μόνου βασιλιά, ματ σε 3 κινήσεις"/></div>
<div style="text-align: right;">François Paul Loquin, <i>Le Palamède</i>, 15 Ιουνίου 1844</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρα6, Πδ1, Αη3. Μαύρα: Ργ8.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Αβ8!</b> Ο αξιωματικός θυσιάζεται και τα μαύρα έχουν μία μόνο νόμιμη κίνηση.</p>
<ul><li>1…Ρ×β8 2.Πγ1 Ρα8 3.Πγ8#</li></ul>
</details>

```
Evidence: FEN 2k5/8/K7/8/8/6B1/8/3R4 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is g3b8, no mate in fewer than 3 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 50491, Loquin, François Paul, Le Palamède, 1844-06-15, no. CXXVII, p. 287, #3.

## 78 — Steinweg #3
OLD:
```
alt="Ματ σε 3"/></a></div><div style="text-align: right;">R. Steinweg</div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: λευκός βασιλιάς και πιόνι εναντίον μόνου βασιλιά, ματ σε 3 κινήσεις"/></a></div><div style="text-align: right;">Richard Steinweg, <i>Brighton Society</i>, 1904</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρδ7, πιόνι γ7. Μαύρα: Ρα8.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ργ6!</b> Τα μαύρα έχουν μία μόνο νόμιμη κίνηση, και μετά το πιόνι γίνεται πύργος.</p>
<ul><li>1…Ρα7 2.γ8=Π Ρα6 3.Πα8#</li></ul>
<p>Η προαγωγή σε βασίλισσα δεν κερδίζει: μετά το 1…Ρα7 2.γ8=Β είναι πατ.</p>
</details>

```
Evidence: FEN k7/2PK4/8/8/8/8/8/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by session-tools/mate.py): the only first move that forces mate is d7c6, no mate in fewer than 3 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 98359, Steinweg, Richard, Brighton Society, 1904, #3; comment «Horatio Bolton, The Illustrated Journal of Australasia, 1857 anticipates Richard Steinweg, Brighton Society, 1904 //130662 (mirrored)».

## 79 — Loyd #4
OLD:
```
Το πρόβλημα έχει τον τίτλο 
```
NEW:
```
Το πρόβλημα είχε το σύνθημα 
```
Evidence: YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 62498, comment «Motto `A Bold Attempt is Half Success`».

OLD:
```
και δημοσιεύθηκε στην εφημερίδα New York Saturday Courier το 1856 κερδίζοντας το πρώτο βραβείο.
```
NEW:
```
και δημοσιεύθηκε στην εφημερίδα <i>New York Clipper</i> στις 11 Οκτωβρίου 1856. Κέρδισε το πρώτο βραβείο στον διαγωνισμό προβλημάτων της <i>Saturday Courier</i>.
```
Evidence: YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 62498, Loyd, Samuel, New York Clipper, 1856-10-11, no. 25, p. 198; tourney «New York Clipper, Saturday Courier Tourney», 1st Prize.

OLD:
```
alt="▪ Ματ σε 4 κινήσεις"
```
NEW:
```
alt="Παλιά φωτογραφία άνδρα με γυαλιά, μουστάκι και παπιγιόν"
```
Evidence: Picture viewed.

OLD:
```
alt="▪ Ματ σε 4 κινήσεις - Εικόνα 2"
```
NEW:
```
alt="Σκακιστικό διάγραμμα: τα λευκά παίζουν και κάνουν ματ σε 4 κινήσεις, πρόβλημα του Sam Loyd"
```
Evidence: Picture viewed.

OLD:
```
<div style="text-align: justify;">Παίζουν τα λευκά και κάνουν ματ σε 4 κινήσεις.</div>
```
NEW:
```
<div style="clear: both; text-align: justify;">Παίζουν τα λευκά και κάνουν ματ σε 4 κινήσεις.</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρε1, Βδ4, Αη3, Ια6, Ιδ6, πιόνι ε5. Μαύρα: Ργ6, Αα2, Ια8, πιόνια β5, β6, δ7, ε6, ζ7, η6.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Βη1!</b> Η απειλή είναι 2.Αζ2, 3.Α×β6 και 4.Βγ5# ή 4.Ιβ4#.</p>
<ul><li>1…η5 2.Αζ2 η4 3.Α×β6 και σε κάθε απάντηση 4.Βγ5# ή Ιβ4#</li><li>1…Αδ5 2.Αζ2 Αε4 3.Α×β6 Ι×β6 4.Βγ5#</li><li>1…Αβ1 2.Βη2+ Αε4 3.Β×ε4#</li><li>1…β4 2.Βη2+ Αδ5 3.Βγ2+ Αγ4 4.Β×γ4#</li></ul>
<p>Η βασίλισσα πάει στο η1, ώστε ο αξιωματικός να μπει μπροστά της στην ίδια διαγώνιο (η1–α7) και να παίρνουν μαζί στο β6 και στο γ5. Ο ελιγμός αυτός λέγεται Loyd–Turton.</p>
</details>

```
Evidence: FEN n7/3p1p2/NpkNp1p1/1p2P3/3Q4/6B1/b7/4K3 w ; full search of all moves (own C++ solver sk2C_s.cpp, defences rechecked line by line with the same program; Stockfish (mate.py --sf, 5 s) did not find the mate within the required number of moves): the only first move that forces mate is d4g1, no mate in fewer than 4 moves. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 62498, same solution 1.Qd4-g1, threat 2.Bg3-f2, 3.Bf2*b6, keyword «Loyd-Turton».

## 80 — #4 without text
OLD:
```
alt="▪ Ματ σε 4 κινήσεις (1)"/></a></div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: λευκή βασίλισσα, ίππος και δύο πιόνια εναντίον πύργου, ματ σε 4 κινήσεις"/></a></div>
<p style="text-align: justify;">Παίζουν τα λευκά και κάνουν ματ σε 4 κινήσεις.</p>
<div style="text-align: right;">Adolf Kraemer, <i>Die Welt</i>, Απρίλιος 1949</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρα2, Βθ2, Ιζ4, πιόνια α6, η7. Μαύρα: Ρζ1, Πε8.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ρβ2!</b> Ήσυχη κίνηση με τον βασιλιά, που απειλεί 2.Βη2+ Ρε1 3.Βε2#.</p>
<ul><li>1…Πβ8+ 2.Ρα3 Πε8 3.Ιδ3 και σε κάθε απάντηση 4.Βζ2# ή η×ζ8=Β# ή Βθ1#</li><li>1…Πβ8+ 2.Ρα3 Πγ8 3.Βη2+ Ρε1 4.Βε2#</li><li>1…Πε3 2.Βη2+ Ρε1 3.Βη1+ Ρδ2 4.Βγ1#</li><li>1…Ρε1 2.Βη1+ Ρδ2 3.Βγ1#</li></ul>
<p>Με 1…Πε2+ ακολουθεί 2.Β×ε2+ και ματ στην επόμενη κίνηση.</p>
</details>

```
Evidence: FEN 4r3/6P1/P7/8/5N2/8/K6Q/5k2 w ; the post had no text; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by Stockfish (mate.py --sf)): the only first move that forces mate is a2b2, no mate in fewer than 4 moves. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 63644, Kraemer, Adolf Herrmann Rudolf Ferdinand, Die Welt, 1949-04, no. 153, #4.

## 81 — #4 without text
OLD:
```
alt="▪ Ματ σε 4 κινήσεις (2)"/></a></div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: λευκή βασίλισσα και ίππος εναντίον δύο πιονιών, ματ σε 4 κινήσεις"/></a></div>
<p style="text-align: justify;">Παίζουν τα λευκά και κάνουν ματ σε 4 κινήσεις.</p>
<div style="text-align: right;">Yevhen Bohdanov (Євгеній Богданов), <i>Робітнича трибуна</i>, 2002</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρδ7, Βθ4, Ιε4. Μαύρα: Ρζ5, πιόνια θ5, θ7.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ρε7!</b> Ο βασιλιάς πλησιάζει χωρίς σαχ.</p>
<ul><li>1…θ6 2.Ιζ6 Ρη6 3.Βε4+ Ρη7 4.Βθ7#</li><li>1…θ6 2.Ιζ6 Ρη6 3.Βε4+ Ρη5 4.Ιθ7#</li><li>1…θ6 2.Ιζ6 Ρε5 3.Βε4#</li><li>1…Ρε5 2.Ιδ6 Ρδ5 3.Βγ4+ Ρε5 4.Βε4#</li><li>1…Ρε5 2.Ιδ6 θ6 3.Βε4#</li><li>1…Ρη6 2.Βη5#</li></ul>
</details>

```
Evidence: FEN 8/3K3p/8/5k1p/4N2Q/8/8/8 w ; the post had no text; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by Stockfish (mate.py --sf)): the only first move that forces mate is d7e7, no mate in fewer than 4 moves. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 69503, Богданов, Євгеній Михайлович, Робітнича трибуна, 2002, #4.

## 82 — Mandler #4
OLD:
```
alt="▪ Σκάκι - Πρόβλημα 23"/></a></div>
<div style="text-align: right;">
A.Mandler, Smer, 1962</div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: τα λευκά παίζουν και κάνουν ματ σε 4 κινήσεις, πρόβλημα του A. Mandler"/></a></div>
<div style="text-align: right;">
Artur Mandler, <i>Smer</i>, 24 Φεβρουαρίου 1962</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρζ5, Πγ2, Αε7, Ιθ5. Μαύρα: Ρζ3, πιόνια β6, θ3.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ιζ4!</b> Σε κάθε απάντηση υπάρχει διαφορετική συνέχεια.</p>
<ul><li>1…β5 2.Αγ5 β4 3.Πθ2 Ρη3 4.Π×θ3#</li><li>1…β5 2.Αγ5 Ρη3 3.Πγ3+ Ρθ2 4.Π×θ3#</li><li>1…Ρε3 2.Ρη4 Ρδ4 3.Αζ6+ Ρε3 4.Πε2#</li><li>1…Ρε3 2.Ρη4 Ρε4 3.Αζ6 και σε κάθε απάντηση 4.Πε2#</li><li>1…Ρη3 2.Αθ4+ Ρ×θ4 3.Πγ3 και σε κάθε απάντηση 4.Π×θ3#</li><li>1…Ρη3 2.Αθ4+ Ρζ3 3.Πγ3#</li><li>1…θ2 2.Πγ3+ Ρζ2 3.Αθ4+ Ρη1 4.Πγ1#</li></ul>
</details>

```
Evidence: FEN 8/4B3/1p6/5K1N/8/5k1p/2R5/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by Stockfish (mate.py --sf)): the only first move that forces mate is h5f4, no mate in fewer than 4 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 75985, Mandler, Artur, Smer, 1962-02-24, no. 159, #4.

## 83 — #4
OLD:
```
alt="Ματ σε 4"/></a></div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: τα λευκά παίζουν και κάνουν ματ σε 4 κινήσεις, μαύρος βασιλιάς στο ε8"/></a></div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρε1, Βε3, Πδ1, Πθ1, Ιδ5, Ιζ3, πιόνια β3, γ3, ζ2, η2, θ2. Μαύρα: Ρε8, Βα2, Πδ8, Πθ8, Αβ5, Αε7, Ιη8, πιόνια α7, β6, ζ7, η7, θ6.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Β×ε7+!</b> Η βασίλισσα θυσιάζεται για τον αξιωματικό και όλες οι απαντήσεις είναι αναγκαστικές.</p>
<ul><li>1…Ι×ε7 2.Ιγ7+ Ρζ8 3.Π×δ8+ Αε8 4.Π×ε8#</li></ul>
<p>Ο ίππος πρέπει να πάρει τη βασίλισσα και έτσι φράζει το ε7. Μετά το 2.Ιγ7+ ανοίγει η στήλη δ για τον πύργο.</p>
</details>

```
Evidence: FEN 3rk1nr/p3bpp1/1p5p/1b1N4/8/1PP1QN2/q4PPP/3RK2R w Kk - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by Stockfish (mate.py --sf)): the only first move that forces mate is e3e7, no mate in fewer than 4 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate.

## 84 — #5
OLD:
```
alt="▪ Ματ σε 5 κινήσεις"/></a></div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: τα λευκά παίζουν και κάνουν ματ σε 5 κινήσεις, μαύρος βασιλιάς στο θ7"/></a></div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ρζ2, Βε2, Πθ2, Αδ2, Ιε5, Ιζ3, πιόνι δ4. Μαύρα: Ρθ7, Ββ6, Πβ3, Πη8, Αζ6, Αη6, Ιθ5, πιόνια γ7, ε6, ζ5, η7.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Π×θ5+!</b> Ο πύργος θυσιάζεται για τον ίππο και τραβά τον αξιωματικό η6 στο θ5.</p>
<ul><li>1…Α×θ5 2.Ιη5+ Α×η5 3.Β×θ5+ Αθ6 4.Βη6+ Ρθ8 5.Ιζ7#</li><li>1…Α×θ5 2.Ιη5+ Ρθ6 3.Ιηζ7+ Ρθ7 4.Β×θ5#</li><li>1…Α×θ5 2.Ιη5+ Ρθ8 3.Β×θ5#</li></ul>
<p>Στην κύρια βαριάντα ο βασιλιάς κλείνεται από τα δικά του κομμάτια: τον πύργο η8, το πιόνι η7 και τον αξιωματικό θ6.</p>
</details>

```
Evidence: FEN 6r1/2p3pk/1q2pbb1/4Np1n/3P4/1r3N2/3BQK1R/8 w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by Stockfish (mate.py --sf)): the only first move that forces mate is h2h5, no mate in fewer than 5 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate.

## 85 — Linß #5
OLD:
```
alt="▪ Σκάκι - Πρόβλημα 32"/></a></div>
<div style="text-align: right;">
T.Linss, Forderungsturnier, 1985</div>
```
NEW:
```
alt="Σκακιστικό διάγραμμα: τα λευκά παίζουν και κάνουν ματ σε 5 κινήσεις, πρόβλημα του T. Linß"/></a></div>
<div style="text-align: right;">
Torsten Linß, <i>Nationales Förderungsturnier des DSV der DDR</i>, 1985 (έπαινος)</div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ργ6, Αγ5, Αθ5, Ια4, πιόνι α2. Μαύρα: Ργ4, Πθ1, Ιζ1, Ιθ8, πιόνια δ3, ζ6, θ3.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Αδ1!</b> Απειλεί 2.Αβ3#. Η μόνη άμυνα που παρατείνει είναι ο ίππος στο δ2.</p>
<ul><li>1…Ιδ2 2.Αη4 ζ5 3.Α×ζ5 Πε1 4.Αγ8 και σε κάθε απάντηση 5.Αα6# ή Αε6#</li><li>1…δ2 2.Αε2#</li><li>1…Οποιαδήποτε άλλη κίνηση 2.Αβ3#</li></ul>
<p>Ο ίδιος αξιωματικός κινείται τέσσερις φορές (θ5–δ1–η4–ζ5–γ8) και απειλεί κάθε φορά ματ: στο β3, δύο φορές στο ε6 και στο τέλος στο α6. Με 2…Πε1 ακολουθεί αμέσως 3.Αγ8.</p>
</details>

```
Evidence: FEN 7n/8/2K2p2/2B4B/N1k5/3p3p/P7/5n1r w - - 0 1 ; full search of all moves (own C++ solver sk2C_s.cpp, defences rechecked line by line with the same program; Stockfish (mate.py --sf, 5 s) did not find the mate within the required number of moves): the only first move that forces mate is h5d1, no mate in fewer than 5 moves. All lines were played through python-chess (sk2C_gen.py), final positions are mate. YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 65982, Linß, Torsten, #5, Nationales Förderungsturnier des DSV der DDR 1985, Commendation (Schach 5/1986, no. 10987).

## 86 — Glišić #7
OLD:
```
alt="Ματ σε 7"
```
NEW:
```
alt="Σκακιστικό διάγραμμα: τα λευκά παίζουν και κάνουν ματ σε 7 κινήσεις, πρόβλημα του D. Glišić"
```
Evidence: The old alt text was the old title.

OLD:
```
<div style="text-align: right;">Dejan I. Glisic</div>
```
NEW:
```
<div style="text-align: right;">Dejan Glišić, <i>Problem Online</i>, 13 Ιουνίου 2004</div>
```
Evidence: YACPDB (https://www.yacpdb.org/gateway/ql, same position): id 258189, Glišić, Dejan, Problem Online, 2004-06-13, no. C0003, #7.

OLD:
```
<i>Μου το έστειλε ο φίλος Carlo de Grandi.</i></div>
```
NEW:
```
<i>Μου το έστειλε ο φίλος Carlo de Grandi.</i></div>
<p style="text-align: center;"><b>Η θέση.</b> Λευκά: Ργ2, Πα1, Πβ1, Ιε3, πιόνι α2. Μαύρα: Ρα3, Βγ8, Πα6, Πβ7, Αδ5, Ια8, Ιβ8, πιόνια α4, β5, γ5, γ6, γ7, ε4.</p>
<details><summary>Απάντηση</summary>
<p><b>1.Ρδ2!</b> Απειλεί 2.Ιγ2#. Η μόνη άμυνα είναι ο αξιωματικός στο β3, και από εκεί όλες οι απαντήσεις είναι αναγκαστικές.</p>
<ul><li>1…Αβ3 2.α×β3+ Ρβ4 3.β×α4+ Ρα5 4.α×β5+ Ρβ6 5.β×α6+ Ρα7 6.α×β7+ Ια6 7.β×γ8=Ι#</li></ul>
<p>Το πιόνι του α2 κάνει και τις έξι επόμενες κινήσεις, όλες με αιχμαλωσία, και δίνει ματ με προαγωγή σε ίππο. Η προαγωγή σε βασίλισσα δεν θα ήταν ματ.</p>
</details>

```
Evidence: FEN nnq5/1rp5/r1p5/1ppb4/p3p3/k3N3/P1K5/RR6 w ; full search of all moves (own C++ solver sk2C_s.cpp, confirmed by Stockfish (mate.py --sf)): the only first move that forces mate is c2d2, no mate in fewer than 7 moves. All lines were played through python-chess (sk2C_gen.py).

## TITLE 58: Ματ σε 2 κινήσεις: Πρόβλημα του W. A. Shinkman (La Presse, 1880)
## TITLE 59: Ματ σε 2 κινήσεις του Jan Kalendovský με δύο λευκούς πύργους
## TITLE 60: Ματ σε 2 κινήσεις: Πρόβλημα του August Vorrath (1877)
## TITLE 61: Ματ σε 2 κινήσεις: Πρόβλημα της Mrs. W. J. Baird (1902)
## TITLE 62: Ματ σε 2 κινήσεις: Πρόβλημα του Geoffrey Mott-Smith (1937)
## TITLE 64: Ο μοναχικός βασιλιάς στο θ4: Ματ σε 3 κινήσεις του Sam Loyd (1858)
## TITLE 65: Ματ σε 3 κινήσεις: Πέντε προβλήματα των Blumenthal, Zimmermann, Nešić κ.ά.
## TITLE 66: Ματ σε 3 κινήσεις: Πέντε προβλήματα των Pachman, Agapov, Kalugin, Kozhakin
## TITLE 67: Ματ με το πιόνι σε 3 κινήσεις: Πρόβλημα του Joseph Kling (1849)
## TITLE 68: Ματ σε 3 κινήσεις: Πρόβλημα του C. S. Kipping (Manchester City News, 1911)
## TITLE 69: Ματ σε 3 κινήσεις: Πρόβλημα του Miroslav Havel (Večerní Praha, 1959)
## TITLE 70: Ματ σε 3 κινήσεις του Torsten Linß: Ο μαύρος βασιλιάς στο δ6 (1988)
## TITLE 71: Ματ σε 3 κινήσεις του Torsten Linß: Ο μαύρος βασιλιάς στο δ5 (1985)
## TITLE 72: Οκτώ προβλήματα ματ σε 3 και σε 2 κινήσεις: Halliwell, Hallen, Campbell, Hall
## TITLE 73: Παίζουν τα μαύρα: Ματ σε 3 κινήσεις με βασίλισσα και δύο πύργους
## TITLE 74: Ματ σε 3 κινήσεις: Λευκή βασίλισσα στο θ5, πύργοι στο δ4 και στο ε6
## TITLE 75: Ματ σε 3 κινήσεις με έναν πύργο: Ο μαύρος βασιλιάς στο θ3
## TITLE 76: Παίζουν τα μαύρα: Ματ σε 3 κινήσεις με λευκό ίππο στο η6
## TITLE 77: Ματ σε 3 κινήσεις με πύργο και αξιωματικό: Πρόβλημα του F. P. Loquin (1844)
## TITLE 78: Ματ σε 3 κινήσεις με ένα πιόνι: Πρόβλημα του Richard Steinweg (1904)
## TITLE 79: Ματ σε 4 κινήσεις του Sam Loyd: «A Bold Attempt Is Half Success» (1856)
## TITLE 80: Ματ σε 4 κινήσεις: Πρόβλημα του Adolf Kraemer (Die Welt, 1949)
## TITLE 81: Ματ σε 4 κινήσεις με βασίλισσα και ίππο: Πρόβλημα του Y. Bohdanov (2002)
## TITLE 82: Ματ σε 4 κινήσεις: Πρόβλημα του Artur Mandler (Smer, 1962)
## TITLE 83: Ματ σε 4 κινήσεις: Λευκή βασίλισσα στο ε3, μαύρος βασιλιάς στο ε8
## TITLE 84: Ματ σε 5 κινήσεις: Δύο λευκοί ίπποι και ο μαύρος βασιλιάς στο θ7
## TITLE 85: Ματ σε 5 κινήσεις με δύο αξιωματικούς: Πρόβλημα του Torsten Linß (1985)
## TITLE 86: Ματ σε 7 κινήσεις: Πρόβλημα του Dejan Glišić (2004)

## UNVERIFIED
- 59: no source or year for the problem of Jan Kalendovský. YACPDB has the same position (id 314469) without a source.
- 65 (second problem, Stěpán Zimmermann, 1900): YACPDB gives no name of the magazine. The pages of chesspuzzle.ru (65, 66, 72) name no composer. The composers in the text come from YACPDB, where the same positions have the same numbers.
- 73, 74, 75, 76, 83, 84: no composer or source in the post. 74 carries the address chess-teacher.com. 75 was searched in YACPDB by material (28 problems, no match). 73, 74, 76, 83 and 84 look like game positions and were not searched there.

## NOTES
- The build of the Popeye solver from GitHub was refused by the permission system, so it was not used. All proofs come from mate.py, my own full-search program (sk2C_s.cpp) and Stockfish. For problems up to 3 moves mate.py and sk2C_s.cpp agree on every key. For 4 moves and more Stockfish (5 s) gives the same key in 80, 81, 82, 83, 84 and 86. In 79 and 85 it did not find the mate in time; there the proof is sk2C_s.cpp, and YACPDB (ids 62498, 65982) gives the same stipulation and the same key.
- 72, seventh diagram: chesspuzzle.ru asks for mate in 3, the position has mate in 2 (YACPDB id 89956 gives #2 as well). The text now says so. All other positions have exactly one solution.
- 65: the first problem has no composer (YACPDB: 30 problems with the same material, no match).
- 72, sixth diagram: Walter Grimshaw published the mirrored position in 1879 (YACPDB id 468614); this is in the text.
- 78 and 86 have forerunners according to YACPDB: Horatio Bolton 1857 (mirrored position) for 78, L. Kubbel for 86. This is not in the text.
- 65, 66, 72: the whole body is replaced by clean HTML. The pictures stay on chesspuzzle.ru, now with https. The <!--more--> mark stays after the second diagram.
- 73 and 76: the pictures show the board from Black's side. The position in words uses the normal coordinates.
- No edits in posts outside the batch, so there is no sk2_live_C.md.

## DESC
- 58: Τα λευκά παίζουν και κάνουν ματ σε 2 κινήσεις με βασίλισσα και πύργο. Πρόβλημα του William Anthony Shinkman από το 1880, με τη λύση του.
- 59: Τα λευκά έχουν βασιλιά και δύο πύργους και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Jan Kalendovský με τη λύση του.
- 60: Τα λευκά έχουν πύργο και δύο αξιωματικούς και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του August Vorrath από το 1877, με τη λύση του.
- 61: Τα λευκά παίζουν και κάνουν ματ σε 2 κινήσεις με βασίλισσα και δύο ίππους. Πρόβλημα της Mrs. W. J. Baird από το 1902, με τη λύση του.
- 62: Τα λευκά παίζουν και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Geoffrey Mott-Smith από το The Chess Review (1937), με όλες τις βαριάντες.
- 64: Τα λευκά έχουν όλα τα κομμάτια στην αρχική θέση και ο μαύρος βασιλιάς είναι μόνος στο θ4. Ματ σε 3 κινήσεις, πρόβλημα του Sam Loyd (1858).
- 65: Πέντε σκακιστικά διαγράμματα από τη συλλογή ChessPuzzle: τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις. Θέσεις και λύσεις με βαριάντες.
- 66: Πέντε ακόμη προβλήματα από τη συλλογή ChessPuzzle, όλα ματ σε 3 κινήσεις με τα λευκά. Κάθε διάγραμμα έχει τη θέση με λόγια και τη λύση.
- 67: Τα λευκά πρέπει να κάνουν ματ με το πιόνι σε 3 κινήσεις. Πρόβλημα του Joseph Kling από το βιβλίο Chess Euclid (1849), με τη λύση του.
- 68: Τα λευκά έχουν δύο ίππους και αξιωματικό και κάνουν ματ σε 3 κινήσεις. Πρόβλημα του C. S. Kipping από το 1911, με τη λύση του.
- 69: Τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις με βασίλισσα, δύο πύργους και ίππο. Πρόβλημα του Miroslav Havel (1959), με τη λύση του.
- 70: Τα λευκά έχουν αξιωματικό και δύο ίππους και κάνουν ματ σε 3 κινήσεις. Πρόβλημα του Torsten Linß από το 1988, με τις βαριάντες.
- 71: Τα λευκά έχουν αξιωματικό και δύο ίππους εναντίον δύο πύργων και κάνουν ματ σε 3 κινήσεις. Πρόβλημα του Torsten Linß (1985).
- 72: Οκτώ διαγράμματα από τη συλλογή ChessPuzzle με λευκά στην κίνηση: επτά ματ σε 3 κινήσεις και ένα σε 2, με τις λύσεις τους.
- 73: Τα μαύρα παίζουν και κάνουν ματ σε 3 κινήσεις με βασίλισσα και δύο πύργους στη στήλη η. Η θέση με λόγια και η λύση.
- 74: Τα λευκά παίζουν και κάνουν ματ σε 3 κινήσεις με βασίλισσα, δύο πύργους και αξιωματικό εναντίον του βασιλιά στο θ8. Με τη λύση.
- 75: Τα λευκά έχουν βασιλιά, πύργο και ένα πιόνι και κάνουν ματ σε 3 κινήσεις. Η θέση με λόγια και η λύση.
- 76: Τα μαύρα παίζουν και κάνουν ματ σε 3 κινήσεις σε θέση ανοίγματος, με λευκό ίππο στο η6. Η θέση με λόγια και η λύση.
- 77: Τα λευκά έχουν βασιλιά, πύργο και αξιωματικό και κάνουν ματ σε 3 κινήσεις στον μόνο βασιλιά στο γ8. Πρόβλημα του F. P. Loquin (1844).
- 78: Τα λευκά έχουν μόνο βασιλιά και ένα πιόνι στο γ7 και κάνουν ματ σε 3 κινήσεις. Πρόβλημα του Richard Steinweg από το 1904.
- 79: Τα λευκά παίζουν και κάνουν ματ σε 4 κινήσεις. Πρόβλημα του Sam Loyd από το 1856, πρώτο βραβείο στον διαγωνισμό της Saturday Courier.
- 80: Τα λευκά έχουν βασίλισσα, ίππο και δύο πιόνια εναντίον ενός πύργου. Ματ σε 4 κινήσεις, πρόβλημα του Adolf Kraemer (1949) με τη λύση του.
- 81: Τα λευκά έχουν βασίλισσα και ίππο εναντίον δύο πιονιών. Ματ σε 4 κινήσεις, πρόβλημα του Yevhen Bohdanov (2002) με τη λύση του.
- 82: Τα λευκά έχουν πύργο, αξιωματικό και ίππο εναντίον δύο πιονιών και κάνουν ματ σε 4 κινήσεις. Πρόβλημα του Artur Mandler (1962).
- 83: Τα λευκά παίζουν και κάνουν ματ σε 4 κινήσεις στον μαύρο βασιλιά που έμεινε στο ε8. Η θέση με λόγια και η λύση.
- 84: Τα λευκά παίζουν και κάνουν ματ σε 5 κινήσεις με βασίλισσα, πύργο και δύο ίππους εναντίον του βασιλιά στο θ7. Με τη λύση.
- 85: Τα λευκά έχουν δύο αξιωματικούς, ίππο και πιόνι και κάνουν ματ σε 5 κινήσεις. Πρόβλημα του Torsten Linß από το 1985, με τη λύση του.
- 86: Τα λευκά έχουν δύο πύργους, ίππο και ένα πιόνι και κάνουν ματ σε 7 κινήσεις. Πρόβλημα του Dejan Glišić από το 2004, με τη λύση του.
