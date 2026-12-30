# sk1 group B: posts 29–57

## DUP sk1#46 sk2#1 (8349831687073286094, 5312611209854757064)
KEEP sk1#46 8349831687073286094, DELETE sk2#1 5312611209854757064. Same FEN 8/8/4B3/3PBp2/2pPkNn1/1nQNPpRK/8/8 and the same problem (A. C. White, key d6). sk1#46 has the lower index and names the magazine; the name «Η Πυραμίδα» of sk2#1 is moved into its title and text here.


## 29 — Ματ σε 2 κινήσεις του Jacob Schumer (1906): Βασίλισσα και αξιωματικός

OLD:
```
alt="schumer chess problem"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρδ6, Βθ1, Αη4. Μαύρα: Ρβ8"
```
Evidence: Diagram read square by square, FEN 1k6/8/3K4/8/6B1/8/8/7Q w - - 0 1; the identical position is in YACPDB, entry 22890.

OLD:
```
J. Schumer, Transvaal Leader, 1906
```
NEW:
```
J. Schumer, <i>Transvaal Leader</i>, 1906 (2ο βραβείο)
```
Evidence: YACPDB entry 22890, same position, https://www.yacpdb.org/#22890 (read through its search https://www.yacpdb.org/json.php): «Schumer, Jacob … Transvaal Leader, 4/1906 … 2nd Prize».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρδ6, Βθ1, Αη4. <b>Μαύρα:</b> Ρβ8.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Αγ8</b>. Ο αξιωματικός θυσιάζεται και απειλεί 2. Ββ7#.</p>
<ul>
<li>Αν 1… Ρ×γ8, τότε 2. Βα8#.</li>
<li>Αν 1… Ρα7, τότε 2. Ββ7#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Bc8, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 30 — Ματ σε 2 κινήσεις του C. S. Kipping (1910): Ποια ήταν η τελευταία κίνηση των μαύρων;

OLD:
```
Ποια ήταν η τελευταία κίνηση του Μαύρου;<br />
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Για να το βρείτε, σκεφτείτε πρώτα: ποια ήταν η τελευταία κίνηση των μαύρων;<br />
```
Evidence: The post had only the question, not the task; checked by full search.

OLD:
```
alt="▪ Ματ σε 2 κινήσεις"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρα5, Πδ7, Πβ8, Αα3, Αγ8, Ια6, Ιγ7, πιόνια β4, γ5, ε4, ζ6. Μαύρα: Ργ6, Πα8, Αδ8, Αε8, πιόνια α4, α7, β5, ε7, ζ7"
```
Evidence: Diagram read square by square, FEN rRBbb3/p1NRpp2/N1k2P2/KpP5/pP2P3/B7/8/8 w - b6 0 1; the identical position is in YACPDB, entry 39640.

OLD:
```

</article>
```
NEW:
```

<div style="text-align: right;">C. S. Kipping, <i>The Daily Telegraph</i>, 1910</div>
<p><b>Λευκά:</b> Ρα5, Πδ7, Πβ8, Αα3, Αγ8, Ια6, Ιγ7, πιόνια β4, γ5, ε4, ζ6. <b>Μαύρα:</b> Ργ6, Πα8, Αδ8, Αε8, πιόνια α4, α7, β5, ε7, ζ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>γ×β6</b>. Η τελευταία κίνηση των μαύρων ήταν <b>β7–β5</b>: κανένα άλλο κομμάτι τους δεν μπορεί να έχει μόλις παίξει, και αν το πιόνι ερχόταν από το β6, θα έδινε ήδη σαχ στον λευκό βασιλιά. Γι’ αυτό το λευκό πιόνι γ5 μπορεί να πάρει το πιόνι β5 εν διελεύσει (en passant). Απειλείται 2. β5#. Χωρίς αυτό το δικαίωμα δεν υπάρχει ματ σε δύο κινήσεις.</p>
<ul>
<li>Αν 1… α×β6+, τότε 2. Π×β6#.</li>
<li>Σε κάθε άλλη κίνηση: 2. β5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key cxb6, «συντομότερο ματ: 2 | κλειδιά: 1» with the en passant right on b6 (without it: «συντομότερο ματ: None | κλειδιά: 0»). sk1B_retro.py: of all black retractions only b7–b5 gives a possible earlier position; the king moves leave a double or triple check that no white move can give. Every defence is covered by the list and each mate was replayed (sk1B_chk.py). YACPDB entry 39640, same position, https://www.yacpdb.org/#39640 (read through its search https://www.yacpdb.org/json.php): «Kipping, Cyril Henry Stanley … The Daily Telegraph, 12/1910», keyword «Retro», solution «1.c5*b6 ep.!».


## 31 — Ματ σε 2 κινήσεις του Stanislav Marek (1984): Δύο λευκοί πύργοι και μαύρος βασιλιάς στο δ5

OLD:
```
trbidi="on">
```
NEW:
```
trbidi="on"><div style="text-align: justify;">Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.</div>
```
Evidence: The post had no statement; checked by full search.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"></div>
```
NEW:
```

```
Evidence: Empty block.

OLD:
```
alt="▪ Ματ σε 2 κινήσεις"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρα2, Ββ8, Πε6, Πβ7, Αδ6, Αα8, Ιγ1, Ιζ5. Μαύρα: Ρδ5, Βη8, Πθ2, Πα4, Αθ3, Αδ4, Ια1, Ιζ8, πιόνια α3, α6, γ2, η7"
```
Evidence: Diagram read square by square, FEN BQ3nq1/1R4p1/p2BR3/3k1N2/r2b4/p6b/K1p4r/n1N5 w - - 0 1; the identical position is in YACPDB, entry 42575.

OLD:
```

</article>
```
NEW:
```

<div style="text-align: right;">Stanislav Marek, <i>Pravda</i> (Μπρατισλάβα), 1984</div>
<p><b>Λευκά:</b> Ρα2, Ββ8, Πε6, Πβ7, Αδ6, Αα8, Ιγ1, Ιζ5. <b>Μαύρα:</b> Ρδ5, Βη8, Πθ2, Πα4, Αθ3, Αδ4, Ια1, Ιζ8, πιόνια α3, α6, γ2, η7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Πε4</b>. Ο πύργος θυσιάζεται. Απειλούνται 2. Πβ4# και 2. Πγ7#.</p>
<ul>
<li>Αν 1… Ρ×ε4+ ή 1… Ργ6+, τότε 2. Πζ7#.</li>
<li>Αν 1… Ργ4 ή 1… Βζ7, τότε 2. Πγ7#.</li>
<li>Αν 1… Πγ4, τότε 2. Πβ5#.</li>
<li>Αν 1… Α×ζ5, τότε 2. Πβ4#.</li>
<li>Αν 1… Αε5, τότε 2. Πε7#.</li>
<li>Αν ο αξιωματικός δ4 φύγει αλλού, τότε 2. Πδ7#.</li>
<li>Σε κάθε άλλη κίνηση: 2. Πβ4#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Re4, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py). YACPDB entry 42575, same position, https://www.yacpdb.org/#42575 (read through its search https://www.yacpdb.org/json.php): «Marek, Stanislav … Pravda (Bratislava), 5/10/1984».


## 32 — Ματ σε 2 κινήσεις του Karol Mlynka (1995): Μαύρος βασιλιάς στο δ4

OLD:
```
trbidi="on">
```
NEW:
```
trbidi="on"><div style="text-align: justify;">Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.</div>
```
Evidence: The post had no statement; checked by full search.

OLD:
```
alt="▪ Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη4, Βδ1, Πθ4, Πδ7, Αε1, Αδ5, Ιδ3, Ιε4, πιόνια β3, γ4, ε6, ζ2, η3, θ5. Μαύρα: Ρδ4, Ββ7, Πθ2, Αα1, Αβ1, Ιγ5, πιόνια β4, γ7, ζ3, θ3"
```
Evidence: Diagram read square by square, FEN 8/1qpR4/4P3/2nB3P/1pPkN1KR/1P1N1pPp/5P1r/bb1QB3 w - - 0 1; the identical position is in YACPDB, entry 37191.

OLD:
```

</article>
```
NEW:
```

<div style="text-align: right;">Karol Mlynka, <i>Mat-Pat</i>, 1995</div>
<p><b>Λευκά:</b> Ρη4, Βδ1, Πθ4, Πδ7, Αε1, Αδ5, Ιδ3, Ιε4, πιόνια β3, γ4, ε6, ζ2, η3, θ5. <b>Μαύρα:</b> Ρδ4, Ββ7, Πθ2, Αα1, Αβ1, Ιγ5, πιόνια β4, γ7, ζ3, θ3.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ρζ5</b>. Ο βασιλιάς ανοίγει την τέταρτη οριζόντια για τον πύργο θ4. Απειλείται 2. Ιε×γ5#.</p>
<ul>
<li>Αν 1… Β×δ5+, τότε 2. Π×δ5#.</li>
<li>Αν 1… Α×δ3, τότε 2. Β×α1#.</li>
<li>Αν 1… Π×ζ2, τότε 2. Α×ζ2#.</li>
<li>Αν 1… Ι×ε4, τότε 2. Π×ε4#.</li>
<li>Αν 1… Ι×ε6 ή 1… Ι×δ3, τότε 2. Αγ6#.</li>
<li>Αν ο ίππος γ5 φύγει αλλού, τότε 2. Ιεγ5#.</li>
<li>Σε κάθε άλλη κίνηση: 2. Ιε×γ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Kf5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py). YACPDB entry 37191, same position, https://www.yacpdb.org/#37191 (read through its search https://www.yacpdb.org/json.php): «Mlynka, Karol … Mat-Pat, 1995».


## 33 — Ματ σε 2 κινήσεις του W. Timbrell Pierce (1873): Βασίλισσα, πύργος και ίππος

OLD:
```
alt="▪ Black and White - 1"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ6, Βζ5, Πγ3, Ιδ5. Μαύρα: Ρδ4, Ιδ3, πιόνια γ4, γ5, ζ7"
```
Evidence: Diagram read square by square, FEN 8/5p2/5K2/2pN1Q2/2pk4/2Rn4/8/8 w - - 0 1; the identical position is in YACPDB, entry 175807.

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρζ6, Βζ5, Πγ3, Ιδ5. <b>Μαύρα:</b> Ρδ4, Ιδ3, πιόνια γ4, γ5, ζ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βθ5</b>. Η βασίλισσα υποχωρεί και αφήνει ελεύθερο το ε4. Δεν υπάρχει απειλή, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… Ρε4, τότε 2. Π×γ4#.</li>
<li>Αν 1… Ιε5, τότε 2. Β×ε5#.</li>
<li>Αν ο ίππος πάει αλλού, τότε 2. Βε5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qh5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py). YACPDB entry 175807, same position, https://www.yacpdb.org/#175807 (read through its search https://www.yacpdb.org/json.php): «Pierce, William Timbrell … Chess Problems [Pierce], 1873»: the source line of the post is right.


## 34 — Ματ σε 2 κινήσεις της Bianca Fleischmann (1876): Βασίλισσα, δύο αξιωματικοί και ίππος

OLD:
```
alt="▪ Black and White - 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρβ2, Βθ8, Αη5, Αθ5, Ιβ6. Μαύρα: Ρε4, πιόνι δ5"
```
Evidence: Diagram read square by square, FEN 7Q/8/1N6/3p2BB/4k3/8/1K6/8 w - - 0 1; the identical position is in YACPDB, entry 124266.

OLD:
```
Bertha Fleischmann
```
NEW:
```
Bianca Fleischmann, <i>Detroit Free Press</i>, 1876
```
Evidence: YACPDB entry 124266, same position, https://www.yacpdb.org/#124266 (read through its search https://www.yacpdb.org/json.php): «Fleischmann, Bianca … Detroit Free Press, 30/1/1876 … Miss Bianca Fleischmann (1862-1957) was the sister of Simon Fleischmann». Same name in Edward Winter’s Chess Notes, https://www.chesshistory.com/winter/winter155.html («the composers were Bianca Fleischmann (1862-1957) and Simon Fleischmann (1859-1930)», text seen through WebSearch). «Bertha» comes from Futility Closet, 3 Aug 2012.

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρβ2, Βθ8, Αη5, Αθ5, Ιβ6. <b>Μαύρα:</b> Ρε4, πιόνι δ5.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βα8</b>. Η βασίλισσα πηγαίνει από γωνία σε γωνία και απειλεί 2. Β×δ5#. Ο μαύρος βασιλιάς έχει τέσσερις κινήσεις, αλλά καμία δεν τον σώζει.</p>
<ul>
<li>Αν 1… Ρζ5, 1… Ρε5, 1… Ρδ4 ή 1… Ρδ3, τότε 2. Β×δ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qa8, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 35 — Ματ σε 2 κινήσεις του F. C. Collins (1881): Μαύρος βασιλιάς στο ε5

OLD:
```
alt="▪ Black and White - 3"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρε2, Βα1, Πδ4, Αθ8, Ιη5, πιόνια β3, γ4. Μαύρα: Ρε5, Αζ6, πιόνια β7, γ5, ε7, ζ5"
```
Evidence: Diagram read square by square, FEN 7B/1p2p3/5b2/2p1kpN1/2PR4/1P6/4K3/Q7 w - - 0 1; the identical position is in YACPDB, entry 273866.

OLD:
```
F.C. Collins
```
NEW:
```
F. C. Collins, 1881
```
Evidence: YACPDB entry 273866, same position, https://www.yacpdb.org/#273866 (read through its search https://www.yacpdb.org/json.php): «Collins, Francis Charles … A Selection of One Hundred and Seven Chess Problems, 1881, no. 9».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρε2, Βα1, Πδ4, Αθ8, Ιη5, πιόνια β3, γ4. <b>Μαύρα:</b> Ρε5, Αζ6, πιόνια β7, γ5, ε7, ζ5.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βα8</b>. Η βασίλισσα πηγαίνει στην άλλη γωνία. Δεν υπάρχει απειλή, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… Ρ×δ4, τότε 2. Βα1#.</li>
<li>Αν 1… γ×δ4, τότε 2. Ββ8#.</li>
<li>Αν 1… Α×θ8, τότε 2. Β×θ8#.</li>
<li>Αν 1… Αη7, τότε 2. Α×η7#.</li>
<li>Αν 1… ε6, τότε 2. Ιζ3#.</li>
<li>Αν 1… ζ4, τότε 2. Πδ5#.</li>
<li>Αν 1… β6 ή 1… β5, τότε 2. Βδ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qa8, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 36 — Ματ σε 2 κινήσεις του H. van Beek (1926): Βασίλισσα και ίππος εναντίον ίππου

OLD:
```
alt="van beek chess problem"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη6, Βδ8, Ιε5, πιόνι δ4. Μαύρα: Ρε6, Ιζ6, πιόνι ε7"
```
Evidence: Diagram read square by square, FEN 3Q4/4p3/4knK1/4N3/3P4/8/8/8 w - - 0 1; the identical position is in YACPDB, entry 41216.

OLD:
```
H. Van Beek, Chemnitzer Wochenschach, 1926
```
NEW:
```
H. van Beek, <i>Allgemeine Zeitung</i> (Chemnitz), 1926 (1ο βραβείο)
```
Evidence: YACPDB entry 41216, same position, https://www.yacpdb.org/#41216 (read through its search https://www.yacpdb.org/json.php): «van Beek, Huibrecht … Allgemeine Zeitung (Chemnitz), 3/10/1926, problem 495 … 1st Prize, TT Miniatures». The old line repeats Futility Closet, 20 July 2012 («Chemnitzer Wochenschach, 1926 (special prize)»); the database gives the issue date and the number.

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρη6, Βδ8, Ιε5, πιόνι δ4. <b>Μαύρα:</b> Ρε6, Ιζ6, πιόνι ε7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ιγ4</b>. Ο ίππος φεύγει από το ε5, αλλά συνεχίζει να το ελέγχει. Δεν υπάρχει απειλή, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… Ιδ7, τότε 2. Βη8#.</li>
<li>Αν 1… Ιδ5, τότε 2. Βγ8#.</li>
<li>Αν ο ίππος πάει αλλού, τότε 2. δ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Nc4, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 37 — Ματ σε 2 κινήσεις του Philipp Klett (1878): Βασίλισσα, ίππος και δύο πιόνια

OLD:
```
alt="http://books.google.com/books?id=p1pAAAAAYAAJ&amp;rview=1"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρδ3, Βγ1, Ιγ8, πιόνια β4, δ6. Μαύρα: Ρδ5, πιόνια β5, β6, δ7, ε6"
```
Evidence: Diagram read square by square, FEN 2N5/3p4/1p1Pp3/1p1k4/1P6/3K4/8/2Q5 w - - 0 1; the identical position is in YACPDB, entry 36043.

OLD:
```
P. Klett
```
NEW:
```
P. Klett, <i>Ph. Klett’s Schachprobleme</i>, 1878
```
Evidence: YACPDB entry 36043, same position, https://www.yacpdb.org/#36043 (read through its search https://www.yacpdb.org/json.php): «von Klett, Maximilian Philipp Friedrich … Ph. Klett's Schachprobleme, 1878, no. 1».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρδ3, Βγ1, Ιγ8, πιόνια β4, δ6. <b>Μαύρα:</b> Ρδ5, πιόνια β5, β6, δ7, ε6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βθ6</b>. Δεν υπάρχει απειλή, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ) και έχουν μόνο τρεις κινήσεις.</p>
<ul>
<li>Αν 1… Ργ6, τότε 2. Βθ1#.</li>
<li>Αν 1… Ρε5, τότε 2. Βη5#.</li>
<li>Αν 1… ε5, τότε 2. Ιε7#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qh6, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 38 — Ματ σε 2 κινήσεις του Frank Healey: Βασίλισσα και δύο αξιωματικοί, μαύρος πύργος στο θ4

OLD:
```
alt="▪ 1 - Ματ σε δύο κινήσεις"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ1, Ββ1, Αζ3, Αζ6, Ιε5, πιόνι θ2. Μαύρα: Ρδ6, Πθ4, Αη8, Ιγ7, πιόνια α7, γ5, δ7, ε6"
```
Evidence: Diagram read square by square, FEN 6b1/p1np4/3kpB2/2p1N3/7r/5B2/7P/1Q3K2 w - - 0 1; the identical position is in YACPDB, entry 212136.

OLD:
```
By Francis Healey
```
NEW:
```
Frank Healey
```
Evidence: YACPDB entry 212136, same position, https://www.yacpdb.org/#212136 (read through its search https://www.yacpdb.org/json.php): «Healey, Frank» (no source given there).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρζ1, Ββ1, Αζ3, Αζ6, Ιε5, πιόνι θ2. <b>Μαύρα:</b> Ρδ6, Πθ4, Αη8, Ιγ7, πιόνια α7, γ5, δ7, ε6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βθ7</b>. Η βασίλισσα θυσιάζεται: μπορεί να την πάρει ο αξιωματικός ή ο πύργος. Απειλούνται 2. Β×δ7# και 2. Βε7#.</p>
<ul>
<li>Αν 1… Α×θ7, τότε 2. Ιζ7#.</li>
<li>Αν 1… Αζ7, τότε 2. Ι×ζ7#.</li>
<li>Αν 1… Π×θ7, τότε 2. Ιγ4#.</li>
<li>Αν 1… γ4, τότε 2. Βε7#.</li>
<li>Σε κάθε άλλη κίνηση: 2. Β×δ7#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qh7, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 39 — Ματ σε 2 κινήσεις του E. Umnov (1947): Δύο πύργοι και δύο ίπποι γύρω από το ε4

OLD:
```
alt="▪ Ματ σε δύο κινήσεις (E. Umnov, 1947)"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρε6, Βα6, Πδ1, Πε1, Αζ4, Ιδ3, Ιε3. Μαύρα: Ρε4, Βθ2, Πα4, Πθ5, πιόνια α5, δ5, ε5, ζ3, η3, η6"
```
Evidence: Diagram read square by square, FEN 8/8/Q3K1p1/p2pp2r/r3kB2/3NNpp1/7q/3RR3 w - - 0 1; the identical position is in YACPDB, entry 83048.

OLD:
```

</article>
```
NEW:
```

<div style="text-align: right;">E. Umnov, <i>Trud</i>, 1947 (1ο βραβείο)</div>
<p><b>Λευκά:</b> Ρε6, Βα6, Πδ1, Πε1, Αζ4, Ιδ3, Ιε3. <b>Μαύρα:</b> Ρε4, Βθ2, Πα4, Πθ5, πιόνια α5, δ5, ε5, ζ3, η3, η6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βγ6</b>. Απειλείται 2. Β×δ5#.</p>
<ul>
<li>Αν 1… Ρδ4, τότε 2. Ιζ2#.</li>
<li>Αν 1… ε×ζ4, τότε 2. Ιγ5#.</li>
<li>Αν 1… Πδ4, τότε 2. Ιη2#.</li>
<li>Αν 1… Βθ3+, τότε 2. Ιζ5#.</li>
<li>Αν 1… Βα2, τότε 2. Ιγ2#.</li>
<li>Σε κάθε άλλη κίνηση: 2. Β×δ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qc6, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py). YACPDB entry 83048, same position, https://www.yacpdb.org/#83048 (read through its search https://www.yacpdb.org/json.php): «Умнов, Евгений Иванович … Труд, 1947 … 1st Prize».


## 40 — Ματ σε 2 κινήσεις του L. Kubbel (1941): Βασίλισσα και δύο πύργοι με επτά κομμάτια

OLD:
```
alt="▪ Ματ σε δύο κινήσεις (L. Kubbel, 1941)"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη1, Βγ8, Πη4, Πη8. Μαύρα: Ρθ6, Πδ5, Αδ3"
```
Evidence: Diagram read square by square, FEN 2Q3R1/8/7k/3r4/6R1/3b4/8/6K1 w - - 0 1; the identical position is in YACPDB, entry 135871.

OLD:
```

</article>
```
NEW:
```

<div style="text-align: right;">L. Kubbel, 1941</div>
<p><b>Λευκά:</b> Ρη1, Βγ8, Πη4, Πη8. <b>Μαύρα:</b> Ρθ6, Πδ5, Αδ3.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βζ5</b>. Η βασίλισσα θυσιάζεται στο σημείο όπου τέμνονται οι γραμμές του πύργου και του αξιωματικού (θέμα Novotny). Απειλούνται 2. Πθ8# και 2. Πθ4#.</p>
<ul>
<li>Αν 1… Π×ζ5, τότε 2. Πθ8#.</li>
<li>Αν 1… Α×ζ5, τότε 2. Πθ4#.</li>
<li>Αν 1… Πδ8 ή 1… Πδ7, τότε 2. Πθ4#.</li>
<li>Αν 1… Πδ4 ή 1… Αε2, τότε 2. Πθ8#.</li>
<li>Σε κάθε άλλη κίνηση: 2. Πθ8#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qf5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py). YACPDB entry 135871, same position, https://www.yacpdb.org/#135871 (read through its search https://www.yacpdb.org/json.php): «Куббель, Карл Артур Леонид Иванович», printed in his selected problems (1958). The year 1941 is the one of the old post title; the database has no first publication.


## 41 — Ματ σε 2 κινήσεις του Jerzy Konikowski (1967): Μαύρος βασιλιάς στο ε2

OLD:
```
alt="▪ 2 - Ματ σε δύο κινήσεις"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρθ1, Βε7, Αγ1, Αε6, Ιδ3. Μαύρα: Ρε2, πιόνι γ6"
```
Evidence: Diagram read square by square, FEN 8/4Q3/2p1B3/8/8/3N4/4k3/2B4K w - - 0 1; the identical position is in YACPDB, entry 13011.

OLD:
```

</article>
```
NEW:
```

<div style="text-align: right;">Jerzy Konikowski, <i>Leninska Molod</i>, 1967</div>
<p><b>Λευκά:</b> Ρθ1, Βε7, Αγ1, Αε6, Ιδ3. <b>Μαύρα:</b> Ρε2, πιόνι γ6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βγ5</b>. Ο μαύρος βασιλιάς έχει τέσσερις κινήσεις, όλες διαγώνιες, και κάθε μία έχει άλλο ματ. Δεν υπάρχει απειλή, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… Ρζ3, τότε 2. Βε3#.</li>
<li>Αν 1… Ρ×δ3, τότε 2. Βγ4#.</li>
<li>Αν 1… Ρζ1, τότε 2. Βζ2#.</li>
<li>Αν 1… Ρδ1, τότε 2. Αη4#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qc5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py). YACPDB entry 13011, same position, https://www.yacpdb.org/#13011 (read through its search https://www.yacpdb.org/json.php): «Konikowski, Jerzy … Ленінська молодь, 1967».


## 42 — Ματ σε 2 κινήσεις του Werner Speckmann (1968): Μαύρος πύργος στο δ8

OLD:
```
alt="▪ Ματ σε δύο κινήσεις (V. Shpekman, 1968)"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη6, Βη3, Πγ4, Αα2. Μαύρα: Ρη8, Πδ8, πιόνι ζ6"
```
Evidence: Diagram read square by square, FEN 3r2k1/8/5pK1/8/2R5/6Q1/B7/8 w - - 0 1; the identical position is in YACPDB, entry 81388.

OLD:
```

</article>
```
NEW:
```

<div style="text-align: right;">Werner Speckmann, <i>Aachener Nachrichten</i>, 1968</div>
<p><b>Λευκά:</b> Ρη6, Βη3, Πγ4, Αα2. <b>Μαύρα:</b> Ρη8, Πδ8, πιόνι ζ6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ββ8</b>. Η βασίλισσα θυσιάζεται και απειλεί 2. Β×δ8#.</p>
<ul>
<li>Αν 1… Π×β8, τότε 2. Πγ8# (διπλό σαχ).</li>
<li>Αν 1… Πζ8, τότε 2. Πθ4#.</li>
<li>Αν 1… Πε8, τότε 2. Β×ε8#.</li>
<li>Αν 1… Πγ8, τότε 2. Π×γ8#.</li>
<li>Αν 1… Ρθ8, 1… Ρζ8 ή 1… ζ5, τότε 2. Β×δ8#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qb8, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py). YACPDB entry 81388, same position, https://www.yacpdb.org/#81388 (read through its search https://www.yacpdb.org/json.php): «Speckmann, Werner … Aachener Nachrichten, 29/3/1968, problem 2321»: the old title had the garbled name «V. Shpekman».


## 43 — Ματ σε 2 κινήσεις του George E. Carpenter (1873): Βασίλισσα και πύργος με μόνο βασιλιά

OLD:
```
alt="http://books.google.com/books?id=ByYVAAAAYAAJ"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρδ6, Βζ3, Πγ2. Μαύρα: Ρδ4"
```
Evidence: Diagram read square by square, FEN 8/8/3K4/8/3k4/5Q2/2R5/8 w - - 0 1; the identical position is in YACPDB, entry 3921.

OLD:
```
George E. Carpenter
```
NEW:
```
George E. Carpenter, <i>Dubuque Chess Journal</i>, 1873
```
Evidence: YACPDB entry 3921, same position, https://www.yacpdb.org/#3921 (read through its search https://www.yacpdb.org/json.php): «Carpenter, George Edward … Dubuque Chess Journal, 10/1873, problem 724».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρδ6, Βζ3, Πγ2. <b>Μαύρα:</b> Ρδ4.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βθ3</b>. Η βασίλισσα αφήνει στον βασιλιά μία μόνο κίνηση.</p>
<ul>
<li>Αν 1… Ρε4, τότε 2. Πγ4#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qh3, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 44 — Ματ σε 2 κινήσεις του Comins Mansfield (1953): Δύο μαύροι πύργοι στα δ7 και ζ5

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
```
NEW:
```
<div style="text-align: justify;">
```
Evidence: Text inside div.separator is broken by the theme.

OLD:
```
alt="▪ Σκάκι - Πρόβλημα 1"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρβ1, Βε2, Πδ5, Πζ7, Αζ3, Ιε4, Ιε5, πιόνια β5, η7, θ7. Μαύρα: Ρε6, Πζ5, Πδ7, πιόνια β6, ζ4"
```
Evidence: Diagram read square by square, FEN 8/3r1RPP/1p2k3/1P1RNr2/4Np2/5B2/4Q3/1K6 w - - 0 1; the identical position is in YACPDB, entry 32393.

OLD:
```
American Chess Bulletin, 1953
```
NEW:
```
<i>American Chess Bulletin</i>, 1953 (έπαινος)
```
Evidence: YACPDB entry 32393, same position, https://www.yacpdb.org/#32393 (read through its search https://www.yacpdb.org/json.php): «Mansfield, Comins … American Chess Bulletin, 3/1953 … HM».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρβ1, Βε2, Πδ5, Πζ7, Αζ3, Ιε4, Ιε5, πιόνια β5, η7, θ7. <b>Μαύρα:</b> Ρε6, Πζ5, Πδ7, πιόνια β6, ζ4.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ιγ6</b>. Απειλείται 2. Ιη5#.</p>
<ul>
<li>Αν 1… Ρ×ζ7, τότε 2. η8=Β#.</li>
<li>Αν 1… Ρ×δ5, τότε 2. Βα2#.</li>
<li>Αν 1… Πδ×ζ7, τότε 2. Πδ6#.</li>
<li>Αν 1… Πδ×δ5, τότε 2. Πε7#.</li>
<li>Αν 1… Πζ×ζ7, τότε 2. Πε5#.</li>
<li>Αν 1… Πζ×δ5, τότε 2. Πζ6#.</li>
<li>Αν 1… Πη5, τότε 2. Ι×η5#.</li>
<li>Σε κάθε άλλη κίνηση: 2. Ιη5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Nc6, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 45 — Ματ σε 2 κινήσεις του G. F. Anderson (1919): Μαύρος βασιλιάς στη γωνία α1

OLD:
```
alt="▪ Σκάκι - Πρόβλημα 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ1, Πε1, Πα4, Αα2, Αθ8, πιόνια β3, γ2. Μαύρα: Ρα1, Πβ2, Ιγ3, πιόνι ε2"
```
Evidence: Diagram read square by square, FEN 7B/8/8/8/R7/1Pn5/BrP1p3/k1K1R3 w - - 0 1; the identical position is in YACPDB, entry 84428.

OLD:
```
G F Anderson
```
NEW:
```
G. F. Anderson
```
Evidence: YACPDB entry 84428, same position, https://www.yacpdb.org/#84428 (read through its search https://www.yacpdb.org/json.php): «Anderson, Gerald Frank … Good Companions, 1919».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ργ1, Πε1, Πα4, Αα2, Αθ8, πιόνια β3, γ2. <b>Μαύρα:</b> Ρα1, Πβ2, Ιγ3, πιόνι ε2.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Πα3</b>. Δεν υπάρχει απειλή, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… Π×β3, τότε 2. Α×β3#.</li>
<li>Αν 1… Π×γ2+, τότε 2. Ρ×γ2#.</li>
<li>Αν 1… Π×α2, τότε 2. Α×γ3#.</li>
<li>Αν 1… Πβ1+, τότε 2. Α×β1#.</li>
<li>Αν 1… Ι×α2+, τότε 2. Ρδ2#.</li>
<li>Αν 1… Ιδ1 ή 1… Ια4, τότε 2. Αβ1#.</li>
<li>Αν ο ίππος πάει αλλού, τότε 2. Α×β2#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Ra3, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 46 — Η Πυραμίδα του A. C. White: Ματ σε 2 κινήσεις με δεκαέξι κομμάτια σε τρίγωνο (1906)

OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρθ3, Βγ3, Πη3, Αε5, Αε6, Ιδ3, Ιζ4, πιόνια δ4, δ5, ε3. Μαύρα: Ρε4, Ιβ3, Ιη4, πιόνια γ4, ζ3, ζ5"
```
Evidence: Diagram read square by square, FEN 8/8/4B3/3PBp2/2pPkNn1/1nQNPpRK/8/8 w - - 0 1; the identical position is in YACPDB, entry 179061.

OLD:
```
Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις.
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Τα δεκαέξι κομμάτια σχηματίζουν μια πυραμίδα (<i>The Pyramid</i>).
```
Evidence: Name of the problem, from the deleted double sk2#1 and YACPDB («Motto 'The Pyramid'»); 1+3+5+7 = 16 pieces.

OLD:
```
AC White, από το British Chess Magazine
```
NEW:
```
A. C. White, <i>British Chess Magazine</i>, 1906
```
Evidence: YACPDB entry 179061, same position, https://www.yacpdb.org/#179061 (read through its search https://www.yacpdb.org/json.php): «White, Alain Campbell … British Chess Magazine, 2/1906, p. 91 … Motto 'The Pyramid'»; 1+3+5+7 = 16 pieces on ε6, δ5–ζ5, γ4–η4, β3–θ3.

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρθ3, Βγ3, Πη3, Αε5, Αε6, Ιδ3, Ιζ4, πιόνια δ4, δ5, ε3. <b>Μαύρα:</b> Ρε4, Ιβ3, Ιη4, πιόνια γ4, ζ3, ζ5.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>δ6</b>. Δεν υπάρχει απειλή, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… Ρ×ε3, τότε 2. Βε1#.</li>
<li>Αν 1… γ×δ3, τότε 2. Β×δ3#.</li>
<li>Αν 1… ζ2, τότε 2. Αδ5#.</li>
<li>Αν 1… Ι×δ4, τότε 2. Β×δ4#.</li>
<li>Αν 1… Ιγ5, τότε 2. Ι×γ5#.</li>
<li>Αν ο ίππος β3 πάει αλλού, τότε 2. Ιγ5#.</li>
<li>Αν 1… Ιζ2+, τότε 2. Ι×ζ2#.</li>
<li>Αν ο ίππος η4 πάει αλλού, τότε 2. Ιζ2#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key d6, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 47 — Ματ σε 2 κινήσεις του Jan Dobruský (1887): Δύο μαύροι πύργοι δίπλα στον βασιλιά

OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ2, Βε2, Πγ6, Ιβ1. Μαύρα: Ρα4, Πβ4, Πα5, πιόνια β2, γ3"
```
Evidence: Diagram read square by square, FEN 8/8/2R5/r7/kr6/2p5/1pK1Q3/1N6 w - - 0 1; the identical position is in YACPDB, entry 5839.

OLD:
```
J. Dobrusky
```
NEW:
```
J. Dobruský, <i>České úlohy šachové</i>, 1887
```
Evidence: YACPDB entry 5839, same position, https://www.yacpdb.org/#5839 (read through its search https://www.yacpdb.org/json.php): «Dobruský, Jan … České úlohy šachové, 1887, no. 2».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ργ2, Βε2, Πγ6, Ιβ1. <b>Μαύρα:</b> Ρα4, Πβ4, Πα5, πιόνια β2, γ3.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βε8</b>. Η βασίλισσα κρύβεται πίσω από τον πύργο γ6, στη διαγώνιο του μαύρου βασιλιά. Δεν υπάρχει απειλή, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… Ρβ5, τότε 2. Ι×γ3#.</li>
<li>Αν 1… Πα6, τότε 2. Π×α6#.</li>
<li>Αν ο πύργος α5 φύγει αλλού, τότε 2. Πα6#.</li>
<li>Αν 1… Πγ4, τότε 2. Π×γ4#.</li>
<li>Αν ο πύργος β4 φύγει αλλού, τότε 2. Πγ4#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qe8, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 48 — Ματ σε 2 κινήσεις του V. Alexeev (1993): Δύο πύργοι και ίππος εναντίον δύο πιονιών

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
Παίζουν τα λευκά και κάνουν ματ σε δύος κινήσεις.
```
NEW:
```
<div style="text-align: justify;">Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
```
Evidence: Typo «δύος»; text inside div.separator is broken by the theme.

OLD:
```
alt="▪ Σκάκι - Πρόβλημα 22"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρθ2, Πε1, Πζ6, Ιζ3. Μαύρα: Ρη4, πιόνια η5, θ6"
```
Evidence: Diagram read square by square, FEN 8/8/5R1p/6p1/6k1/5N2/7K/4R3 w - - 0 1; the identical position is in YACPDB, entry 36234.

OLD:
```
V.Alexeev, Kudeshnik, 1993
```
NEW:
```
V. Alexeev, <i>Kudesnik</i>, 1993
```
Evidence: YACPDB entry 36234, same position, https://www.yacpdb.org/#36234 (read through its search https://www.yacpdb.org/json.php): «Алексеев, В. Е. … Кудесник, 18/3/1993»: the magazine is Kudesnik (с, not ш).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρθ2, Πε1, Πζ6, Ιζ3. <b>Μαύρα:</b> Ρη4, πιόνια η5, θ6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Πθ1</b>. Ο πύργος στέκεται πίσω από τον βασιλιά του. Δεν υπάρχει απειλή, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… Ρθ5, τότε 2. Ρη3# (σαχ από τον πύργο θ1).</li>
<li>Αν 1… θ5, τότε 2. Πη1#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Rh1, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 49 — Ματ σε 2 κινήσεις του O. Saks (1991): Μαύρο πιόνι έτοιμο για προαγωγή στο γ2

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
```
NEW:
```
<div style="text-align: left;">
```
Evidence: Text inside div.separator is broken by the theme.

OLD:
```
alt="▪ Σκάκι - Πρόβλημα 24"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ2, Πβ2, Αα2, Αε3. Μαύρα: Ρδ1, πιόνια γ2, ζ3"
```
Evidence: Diagram read square by square, FEN 8/8/8/8/8/4Bp2/BRp2K2/3k4 w - - 0 1; the identical position is in YACPDB, entry 36217.

OLD:
```
O.Saks, Kudeshnik, 1991
```
NEW:
```
O. Saks, <i>Kudesnik</i>, 1991
```
Evidence: YACPDB entry 36217, same position, https://www.yacpdb.org/#36217 (read through its search https://www.yacpdb.org/json.php): «Сакс, Олег Павлович … Кудесник, 9/10/1991»: the magazine is Kudesnik (с, not ш).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρζ2, Πβ2, Αα2, Αε3. <b>Μαύρα:</b> Ρδ1, πιόνια γ2, ζ3.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Αδ5</b>. Απειλείται 2. Α×ζ3#. Το μαύρο πιόνι μπορεί να προαχθεί με τέσσερις τρόπους.</p>
<ul>
<li>Αν 1… γ1=Β, 1… γ1=Π ή 1… γ1=Α, τότε 2. Α×ζ3#.</li>
<li>Αν 1… γ1=Ι, τότε 2. Πδ2#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Bd5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 50 — Ματ σε 2 κινήσεις του F. J. Kovács (1975): Δύο πύργοι, δύο ίπποι και βασίλισσα

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
```
NEW:
```
<div style="text-align: justify;">
```
Evidence: Text inside div.separator is broken by the theme.

OLD:
```
alt="▪ Σκάκι - Πρόβλημα 26"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ8, Βα4, Πβ3, Πβ5, Αθ3, Ιζ3, Ιζ5, πιόνια γ5, γ6, ε7, η3. Μαύρα: Ρδ5, Αβ4, πιόνι ζ6"
```
Evidence: Diagram read square by square, FEN 5K2/4P3/2P2p2/1RPk1N2/Qb6/1R3NPB/8/8 w - - 0 1; the identical position is in YACPDB, entry 38748.

OLD:
```
J.Kovacs, Magyar Sakkszvetseg, 1975
```
NEW:
```
F. J. Kovács, <i>Magyar Sakkszövetség</i>, 1975 (έπαινος)
```
Evidence: YACPDB entry 38748, same position, https://www.yacpdb.org/#38748 (read through its search https://www.yacpdb.org/json.php): «Kovács, Flórián János … Magyar Sakkszövetség, 1975 … HM»: letter ö missing in the post.

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρζ8, Βα4, Πβ3, Πβ5, Αθ3, Ιζ3, Ιζ5, πιόνια γ5, γ6, ε7, η3. <b>Μαύρα:</b> Ρδ5, Αβ4, πιόνι ζ6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>ε8=Ι</b>. Το πιόνι προάγεται σε ίππο και όχι σε βασίλισσα. Δεν υπάρχει απειλή, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… Ρε6, τότε 2. Ιγ7#.</li>
<li>Αν 1… Ρ×γ6, τότε 2. Ιε7#.</li>
<li>Αν 1… Ρε4, τότε 2. Ι×ζ6#.</li>
<li>Αν 1… Ργ4, τότε 2. Ιε3#.</li>
<li>Αν ο αξιωματικός παίξει (και με σαχ στο γ5), τότε 2. Ιε7#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key e8=N, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 51 — Ματ σε 2 κινήσεις του B. J. da Costa Andrade (1924): Μαύρος βασιλιάς στο β8

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
```
NEW:
```
<div style="text-align: justify;">
```
Evidence: Text inside div.separator is broken by the theme.

OLD:
```
alt="▪ Σκάκι - Πρόβλημα 28"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη2, Βα2, Πγ2, Πβ6, Αβ3, Αη3, Ιε7, πιόνι β7. Μαύρα: Ρβ8, Βδ8, Αα7, Ιγ7, πιόνι δ7"
```
Evidence: Diagram read square by square, FEN 1k1q4/bPnpN3/1R6/8/8/1B4B1/Q1R3K1/8 w - - 0 1; the identical position is in YACPDB, entry 627.

OLD:
```
B.J. Da Costa Andrade, The Review, 1924
```
NEW:
```
B. J. da Costa Andrade, <i>The Review</i>, 1924
```
Evidence: YACPDB entry 627, same position, https://www.yacpdb.org/#627 (read through its search https://www.yacpdb.org/json.php): «da Costa Andrade, Barry Jack … The Review, 5/1924».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρη2, Βα2, Πγ2, Πβ6, Αβ3, Αη3, Ιε7, πιόνι β7. <b>Μαύρα:</b> Ρβ8, Βδ8, Αα7, Ιγ7, πιόνι δ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Αη8</b>. Ο αξιωματικός πιάνει το τετράγωνο η8. Αν σταματήσει νωρίτερα, π.χ. 1. Αδ5, τα μαύρα σώζονται με 1… Βη8. Δεν υπάρχει απειλή, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… Β×η8, τότε 2. Β×η8#.</li>
<li>Αν 1… Βγ8, τότε 2. β×γ8=Β#.</li>
<li>Αν 1… Β×ε7, 1… Βε8 ή 1… Βζ8, τότε 2. Α×γ7#.</li>
<li>Αν 1… Α×β6, τότε 2. Βα8#.</li>
<li>Αν 1… δ6 ή 1… δ5, τότε 2. Ιγ6#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Bg8, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 52 — Ματ σε 2 κινήσεις του D. A. Smedley (British Chess Federation, 1976–77)

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
```
NEW:
```
<div style="text-align: justify;">
```
Evidence: Text inside div.separator is broken by the theme.

OLD:
```
alt="▪ Σκάκι - Πρόβλημα 29"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρα8, Βε4, Πε3, Πθ5, Αη1, Αζ7, Ιη5, Ιδ6, πιόνια α3, β5, γ2. Μαύρα: Ργ5, Πδ5, Αθ1, Αβ6, Ιβ8, πιόνια γ4, δ3"
```
Evidence: Diagram read square by square, FEN Kn6/5B2/1b1N4/1Pkr2NR/2p1Q3/P2pR3/2P5/6Bb w - - 0 1; the identical position is in YACPDB, entry 30074.

OLD:
```
D.Smedley, 1st Pr., British Chess Federation, 1978
```
NEW:
```
D. A. Smedley, British Chess Federation, 1976–77 (1ο βραβείο)
```
Evidence: YACPDB entry 30074, same position, https://www.yacpdb.org/#30074 (read through its search https://www.yacpdb.org/json.php): «Smedley, Donald A. … British Chess Federation, 1977 … British Chess Federation Tourney No. 139, 1976-1977 … 1st Prize» (1978 is the year of the printed award).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρα8, Βε4, Πε3, Πθ5, Αη1, Αζ7, Ιη5, Ιδ6, πιόνια α3, β5, γ2. <b>Μαύρα:</b> Ργ5, Πδ5, Αθ1, Αβ6, Ιβ8, πιόνια γ4, δ3.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βε7</b>. Απειλούνται 2. Ιε6# και 2. Πε5#. Ο πύργος δ5 μπορεί να δώσει σαχ με πέντε τρόπους, αλλά κάθε φορά τα λευκά κόβουν το σαχ με ματ.</p>
<ul>
<li>Αν 1… Π×δ6+, τότε 2. Ιζ3#.</li>
<li>Αν 1… Πδ4+, τότε 2. Ιηε4#.</li>
<li>Αν 1… Πζ5+, τότε 2. Πζ3#.</li>
<li>Αν 1… Πε5+ ή 1… Π×η5+, τότε 2. Πε4#.</li>
<li>Αν 1… Ρδ4, τότε 2. Π×δ3#.</li>
<li>Αν 1… Αε4 ή 1… Ιγ6, τότε 2. Ιε6#.</li>
<li>Σε κάθε άλλη κίνηση: 2. Πε5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qe7, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 53 — Ματ σε 2 κινήσεις του F. Salazar (The Problemist, 1980): Μαύρη βασίλισσα στο δ1

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
```
NEW:
```
<div style="text-align: justify;">
```
Evidence: Text inside div.separator is broken by the theme.

OLD:
```
</a>΄</div>
```
NEW:
```
</a></div>
```
Evidence: Stray accent mark after the picture.

OLD:
```
alt="▪ Σκάκι - Πρόβλημα 31"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ6, Βα5, Αζ2, Αθ5, Ιδ4, Ιδ8, πιόνια γ5, δ3. Μαύρα: Ρδ5, Βδ1, Αα7, Ια2, Ιθ8, πιόνια β7, γ3, δ2, η5"
```
Evidence: Diagram read square by square, FEN 3N3n/bp6/5K2/Q1Pk2pB/3N4/2pP4/n2p1B2/3q4 w - - 0 1; the identical position is in YACPDB, entry 30296.

OLD:
```
F.Salazar, 1st Pr., The Problemist, 1980
```
NEW:
```
F. Salazar, <i>The Problemist</i>, 1980 (1ο–2ο βραβείο)
```
Evidence: YACPDB entry 30296, same position, https://www.yacpdb.org/#30296 (read through its search https://www.yacpdb.org/json.php): «Salazar López, Francisco … The Problemist, 1980 … 1st-2nd Prize».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρζ6, Βα5, Αζ2, Αθ5, Ιδ4, Ιδ8, πιόνια γ5, δ3. <b>Μαύρα:</b> Ρδ5, Βδ1, Αα7, Ια2, Ιθ8, πιόνια β7, γ3, δ2, η5.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ι×β7</b>. Απειλείται 2. Βδ8#.</p>
<ul>
<li>Αν 1… Α×γ5, τότε 2. Β×γ5#.</li>
<li>Αν 1… Αβ6, τότε 2. γ×β6#.</li>
<li>Αν 1… Αβ8, τότε 2. γ6#.</li>
<li>Αν 1… Ιζ7, τότε 2. Α×ζ7#.</li>
<li>Αν 1… Βα4, τότε 2. Αζ3#.</li>
<li>Αν 1… Βη4, τότε 2. Β×α2#.</li>
<li>Αν 1… Βζ3+, τότε 2. Α×ζ3#.</li>
<li>Σε κάθε άλλη κίνηση: 2. Βδ8#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Nxb7, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 54 — Ματ σε 2 κινήσεις του G. L. de Boer (1872): Δύο λευκοί ίπποι εναντίον βασίλισσας

OLD:
```
alt="de boer chess problem"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρδ8, Ιδ3, Ιε6, πιόνια γ4, δ5, ε4. Μαύρα: Ρδ6, Βδ1, πιόνια γ5, ε5"
```
Evidence: Diagram read square by square, FEN 3K4/8/3kN3/2pPp3/2P1P3/3N4/8/3q4 w - - 0 1; the identical position is in YACPDB, entry 5079.

OLD:
```
Gerke Luiten De Boer
```
NEW:
```
Gerke Luiten de Boer, <i>Sissa</i>, 1872
```
Evidence: YACPDB entry 5079, same position, https://www.yacpdb.org/#5079 (read through its search https://www.yacpdb.org/json.php): «de Boer, Gerke Luiten … Sissa, 1872»; also Futility Closet, https://www.futilitycloset.com/2013/02/15/ «From Sissa, 1872».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρδ8, Ιδ3, Ιε6, πιόνια γ4, δ5, ε4. <b>Μαύρα:</b> Ρδ6, Βδ1, πιόνια γ5, ε5.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ιδ4</b>. Ο ίππος θυσιάζεται ανάμεσα σε δύο πιόνια. Απειλούνται 2. Ιβ5# και 2. Ιζ5#.</p>
<ul>
<li>Αν 1… γ×δ4, τότε 2. γ5#.</li>
<li>Αν 1… ε×δ4, τότε 2. ε5#.</li>
<li>Αν 1… Βθ5, 1… Βη4, 1… Βζ3 ή 1… Βζ1, τότε 2. Ιβ5#.</li>
<li>Σε κάθε άλλη κίνηση: 2. Ιζ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Nd4, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 55 — Ματ σε 2 κινήσεις του William Shinkman (1874): Βασίλισσα και πύργος εναντίον τριών πιονιών

OLD:
```
alt="shinkman chess problem"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρα1, Βε4, Πα5. Μαύρα: Ργ8, πιόνια γ6, γ7, δ7"
```
Evidence: Diagram read square by square, FEN 2k5/2pp4/2p5/R7/4Q3/8/8/K7 w - - 0 1; the identical position is in YACPDB, entry 38431.

OLD:
```
William Shinkman
```
NEW:
```
William Shinkman, 1874
```
Evidence: YACPDB entry 38431, same position, https://www.yacpdb.org/#38431 (read through its search https://www.yacpdb.org/json.php): «Shinkman, William Anthony … The Favorite, 28/2/1874», reprinted in Deutsche Schachzeitung 1874; Futility Closet, https://www.futilitycloset.com/2013/02/01/ «From Deutsche Schachzeitung, 1874».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρα1, Βε4, Πα5. <b>Μαύρα:</b> Ργ8, πιόνια γ6, γ7, δ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Πβ5</b>. Ο πύργος θυσιάζεται και κλείνει τη στήλη β στον βασιλιά. Απειλείται 2. Βε8#.</p>
<ul>
<li>Αν 1… γ×β5, τότε 2. Βα8#.</li>
<li>Αν 1… Ρδ8, τότε 2. Πβ8#.</li>
<li>Αν 1… γ5, 1… δ6 ή 1… δ5, τότε 2. Βε8#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Rb5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 56 — Ματ σε 2 κινήσεις του T. M. Brown (1868): Μαύρος βασιλιάς στο β2 δίπλα σε λευκό πύργο

OLD:
```
alt="brown chess problem"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη3, Βθ1, Πα1, Αη6, πιόνια β3, δ2. Μαύρα: Ρβ2, Αα2, πιόνι β4"
```
Evidence: Diagram read square by square, FEN 8/8/6B1/8/1p6/1P4K1/bk1P4/R6Q w - - 0 1; the identical position is in YACPDB, entry 3279.

OLD:
```
Theodore Morris Brow</span>n
```
NEW:
```
Theodore Morris Brown, <i>American Chess-Nuts</i>, 1868</span>
```
Evidence: YACPDB entry 3279, same position, https://www.yacpdb.org/#3279 (read through its search https://www.yacpdb.org/json.php): «Brown, Theodore Morris … American Chess-Nuts, 1868, no. 70, p. 12», reprinted in The Torch 1878. The markup of the name was cut before the last letter.

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρη3, Βθ1, Πα1, Αη6, πιόνια β3, δ2. <b>Μαύρα:</b> Ρβ2, Αα2, πιόνι β4.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βα8</b>. Η βασίλισσα απειλεί 2. Β×α2#.</p>
<ul>
<li>Αν 1… Ρ×α1, τότε 2. Βθ8#.</li>
<li>Αν 1… Α×β3, τότε 2. Βθ8#.</li>
<li>Αν 1… Ρ×β3, τότε 2. Β×α2#.</li>
<li>Αν 1… Αβ1, τότε 2. Π×β1#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qa8, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## 57 — Ματ σε 2 κινήσεις του J. O. Howard Taylor (1872): Μαύρος βασιλιάς στη γωνία θ8

OLD:
```
alt="taylor chess problem"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ6, Βα1, Αβ2, Αη8. Μαύρα: Ρθ8, Πθ7"
```
Evidence: Diagram read square by square, FEN 6Bk/7r/5K2/8/8/8/1B6/Q7 w - - 0 1; the identical position is in YACPDB, entry 124174.

OLD:
```
I.O. Howard Taylor
```
NEW:
```
J. O. Howard Taylor, <i>The Westminster Papers</i>, 1872
```
Evidence: YACPDB entry 124174, same position, https://www.yacpdb.org/#124174 (read through its search https://www.yacpdb.org/json.php): «Taylor, John Odin Howard … The Westminster Papers, 1/6/1872, problem 132»: the initial is J., not I..

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρζ6, Βα1, Αβ2, Αη8. <b>Μαύρα:</b> Ρθ8, Πθ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βθ1</b>. Η βασίλισσα θυσιάζεται και απειλεί 2. Β×θ7#.</p>
<ul>
<li>Αν 1… Ρ×η8, τότε 2. Βα8#.</li>
<li>Αν 1… Π×θ1, τότε 2. Ρζ7# (σαχ από τον αξιωματικό β2).</li>
<li>Αν ο πύργος πάει αλλού, τότε 2. Ρζ7#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qh1, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed (sk1B_chk.py).


## TITLE 29: Ματ σε 2 κινήσεις του Jacob Schumer (1906): Βασίλισσα και αξιωματικός
## TITLE 30: Ματ σε 2 κινήσεις του C. S. Kipping (1910): Ποια ήταν η τελευταία κίνηση των μαύρων;
## TITLE 31: Ματ σε 2 κινήσεις του Stanislav Marek (1984): Δύο λευκοί πύργοι και μαύρος βασιλιάς στο δ5
## TITLE 32: Ματ σε 2 κινήσεις του Karol Mlynka (1995): Μαύρος βασιλιάς στο δ4
## TITLE 33: Ματ σε 2 κινήσεις του W. Timbrell Pierce (1873): Βασίλισσα, πύργος και ίππος
## TITLE 34: Ματ σε 2 κινήσεις της Bianca Fleischmann (1876): Βασίλισσα, δύο αξιωματικοί και ίππος
## TITLE 35: Ματ σε 2 κινήσεις του F. C. Collins (1881): Μαύρος βασιλιάς στο ε5
## TITLE 36: Ματ σε 2 κινήσεις του H. van Beek (1926): Βασίλισσα και ίππος εναντίον ίππου
## TITLE 37: Ματ σε 2 κινήσεις του Philipp Klett (1878): Βασίλισσα, ίππος και δύο πιόνια
## TITLE 38: Ματ σε 2 κινήσεις του Frank Healey: Βασίλισσα και δύο αξιωματικοί, μαύρος πύργος στο θ4
## TITLE 39: Ματ σε 2 κινήσεις του E. Umnov (1947): Δύο πύργοι και δύο ίπποι γύρω από το ε4
## TITLE 40: Ματ σε 2 κινήσεις του L. Kubbel (1941): Βασίλισσα και δύο πύργοι με επτά κομμάτια
## TITLE 41: Ματ σε 2 κινήσεις του Jerzy Konikowski (1967): Μαύρος βασιλιάς στο ε2
## TITLE 42: Ματ σε 2 κινήσεις του Werner Speckmann (1968): Μαύρος πύργος στο δ8
## TITLE 43: Ματ σε 2 κινήσεις του George E. Carpenter (1873): Βασίλισσα και πύργος με μόνο βασιλιά
## TITLE 44: Ματ σε 2 κινήσεις του Comins Mansfield (1953): Δύο μαύροι πύργοι στα δ7 και ζ5
## TITLE 45: Ματ σε 2 κινήσεις του G. F. Anderson (1919): Μαύρος βασιλιάς στη γωνία α1
## TITLE 46: Η Πυραμίδα του A. C. White: Ματ σε 2 κινήσεις με δεκαέξι κομμάτια σε τρίγωνο (1906)
## TITLE 47: Ματ σε 2 κινήσεις του Jan Dobruský (1887): Δύο μαύροι πύργοι δίπλα στον βασιλιά
## TITLE 48: Ματ σε 2 κινήσεις του V. Alexeev (1993): Δύο πύργοι και ίππος εναντίον δύο πιονιών
## TITLE 49: Ματ σε 2 κινήσεις του O. Saks (1991): Μαύρο πιόνι έτοιμο για προαγωγή στο γ2
## TITLE 50: Ματ σε 2 κινήσεις του F. J. Kovács (1975): Δύο πύργοι, δύο ίπποι και βασίλισσα
## TITLE 51: Ματ σε 2 κινήσεις του B. J. da Costa Andrade (1924): Μαύρος βασιλιάς στο β8
## TITLE 52: Ματ σε 2 κινήσεις του D. A. Smedley (British Chess Federation, 1976–77)
## TITLE 53: Ματ σε 2 κινήσεις του F. Salazar (The Problemist, 1980): Μαύρη βασίλισσα στο δ1
## TITLE 54: Ματ σε 2 κινήσεις του G. L. de Boer (1872): Δύο λευκοί ίπποι εναντίον βασίλισσας
## TITLE 55: Ματ σε 2 κινήσεις του William Shinkman (1874): Βασίλισσα και πύργος εναντίον τριών πιονιών
## TITLE 56: Ματ σε 2 κινήσεις του T. M. Brown (1868): Μαύρος βασιλιάς στο β2 δίπλα σε λευκό πύργο
## TITLE 57: Ματ σε 2 κινήσεις του J. O. Howard Taylor (1872): Μαύρος βασιλιάς στη γωνία θ8

## NOTES
- All 29 positions are in YACPDB with the pieces on the same squares, so the diagrams are read correctly. All problems have exactly one key.
- #30: FEN with en passant right (…b6). The answer depends on it; without it there is no mate in 2.
- #36: Futility Closet writes «Chemnitzer Wochenschach, 1926 (special prize)», YACPDB «Allgemeine Zeitung (Chemnitz), 1st Prize»; the second is used.
- #39, #41, #48, #49: names of Russian and Ukrainian publications are in Latin transcription, as in the posts.
- The pictures of #29, #36, #37, #43, #54, #55, #56, #57 are served from www.futilitycloset.com; all answer 200 over https.

## UNVERIFIED
- #40: the year 1941 (from the old title). YACPDB, entry 135871, names only the 1958 collection of Kubbel’s problems.

## DESC
- 29: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Τέσσερα κομμάτια, πρόβλημα του J. Schumer από το 1906.
- 30: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρώτα πρέπει να βρείτε την τελευταία κίνηση των μαύρων. Πρόβλημα του C. S. Kipping (1910).
- 31: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του Stanislav Marek (1984) με είκοσι κομμάτια στη σκακιέρα.
- 32: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του Karol Mlynka (1995) με τον μαύρο βασιλιά στο δ4.
- 33: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του W. Timbrell Pierce (1873) με βασίλισσα, πύργο και ίππο.
- 34: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα της Bianca Fleischmann από το 1876, με επτά κομμάτια.
- 35: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του F. C. Collins (1881) με τον μαύρο βασιλιά στο ε5.
- 36: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Μινιατούρα του H. van Beek (1926) με επτά κομμάτια.
- 37: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του Philipp Klett από τη συλλογή του 1878.
- 38: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του Frank Healey με τον μαύρο βασιλιά στο δ6.
- 39: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του E. Umnov, πρώτο βραβείο της εφημερίδας Trud το 1947.
- 40: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Μινιατούρα του L. Kubbel με βασίλισσα και δύο πύργους.
- 41: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Μινιατούρα του Jerzy Konikowski (1967) με τον μαύρο βασιλιά στο ε2.
- 42: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Μινιατούρα του Werner Speckmann (1968) με τον μαύρο βασιλιά στο η8.
- 43: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Τα μαύρα έχουν μόνο τον βασιλιά τους. Πρόβλημα του George E. Carpenter (1873).
- 44: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του Comins Mansfield από το American Chess Bulletin (1953).
- 45: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του G. F. Anderson (1919) με τον μαύρο βασιλιά στο α1.
- 46: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Τα κομμάτια σχηματίζουν πυραμίδα. Πρόβλημα του A. C. White (1906).
- 47: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του Jan Dobruský (1887) με τον μαύρο βασιλιά στο α4.
- 48: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Μινιατούρα του V. Alexeev (1993) με δύο πύργους και έναν ίππο.
- 49: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Μινιατούρα του O. Saks (1991): το μαύρο πιόνι γ2 είναι έτοιμο για προαγωγή.
- 50: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του F. J. Kovács (1975) με τον μαύρο βασιλιά στο δ5.
- 51: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του B. J. da Costa Andrade (1924) με τον μαύρο βασιλιά στο β8.
- 52: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του D. A. Smedley, πρώτο βραβείο της British Chess Federation (1976–77).
- 53: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Βραβευμένο πρόβλημα του F. Salazar από το περιοδικό The Problemist (1980).
- 54: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του G. L. de Boer (1872): δύο ίπποι εναντίον βασίλισσας.
- 55: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του William Shinkman (1874) με τρία μαύρα πιόνια.
- 56: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του Theodore Morris Brown (1868) με τον μαύρο βασιλιά στο β2.
- 57: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Πρόβλημα του J. O. Howard Taylor (1872) με τον μαύρο βασιλιά στο θ8.
