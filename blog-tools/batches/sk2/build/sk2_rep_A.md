# sk2 group A: posts 0–28

## DUP sk2#16 sk2#0 (7354531232985975965, 5213246127747108644)
KEEP sk2#0 5213246127747108644, DELETE sk2#16 7354531232985975965. Same FEN 8/8/2bNkP2/2K2R2/2R2n2/2pNrB2/8/8 and same picture; #0 also names the composer (G.A.W. Cumming).

## DUP sk2#1 sk1#46 (5312611209854757064, 8349831687073286094)
KEEP sk1#46 8349831687073286094, DELETE sk2#1 5312611209854757064. Same FEN 8/8/4B3/3PBp2/2pPkNn1/1nQNPpRK/8/8 (A.C. White, key d6); sk1#46 has the lower index and also names the source (British Chess Magazine).


## 0 — Ματ σε 2 κινήσεις: Πρόβλημα του G.A.W. Cumming με δύο πύργους και δύο ίππους
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ5, Πγ4, Πζ5, Αζ3, Ιδ3, Ιδ6, πιόνι ζ6. Μαύρα: Ρε6, Πε3, Αγ6, Ιζ4, πιόνι γ3"
```
Evidence: Diagram read square by square, FEN 8/8/2bNkP2/2K2R2/2R2n2/2pNrB2/8/8 (drawn back with python-chess and compared with the picture).

OLD:
```
<div style="text-align: right;">G.A.W. Cumming</div>
```
NEW:
```
<div style="text-align: right;">G.A.W. Cumming (<i>Noah’s Sunday Times</i>· στο <i>Unique Chess Problems</i> του Charles F. Wadsworth, 1890)</div>
```
Evidence: Futility Closet, the source of the picture, https://www.futilitycloset.com/2021/08/23/ : «A tidy problem by G.A.W. Cumming … From Noah’s Sunday Times, via Charles F. Wadworth’s Unique Chess Problems, 1890.» Spelling Wadsworth: Google Books id Rl5AAAAAYAAJ, title «… - Charles F. Wadsworth».

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ργ5, Πγ4, Πζ5, Αζ3, Ιδ3, Ιδ6, πιόνι ζ6. <b>Μαύρα:</b> Ρε6, Πε3, Αγ6, Ιζ4, πιόνι γ3.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ρ×γ6</b>. Ο λευκός βασιλιάς παίρνει τον αξιωματικό και απειλεί δύο ματ: 2. Ιγ5# και 2. Ι×ζ4#.</p>
<ul>
<li>Αν ο ίππος ζ4 πάρει τον ίππο δ3, τότε 2. Αδ5#.</li>
<li>Αν ο ίππος ζ4 φύγει αλλού, τότε 2. Ιγ5#.</li>
<li>Αν 1… Πε5, τότε 2. Ι×ζ4#.</li>
<li>Αν 1… Πε4, τότε 2. Π×ε4#.</li>
<li>Αν 1… Π×ζ3 ή 1… Π×δ3, τότε 2. Πε4#.</li>
<li>Αν 1… Πε2, 1… Πε1 ή 1… γ2, τότε 2. Ιγ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Kxc6, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 2 — Ματ σε 2 κινήσεις του J.G. Campbell (1861): Βασίλισσα και αξιωματικός
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ2, Βζ6, Αθ7. Μαύρα: Ρη4, πιόνι η5"
```
Evidence: Diagram read square by square, FEN 8/7B/5Q2/6p1/6k1/8/5K2/8 (drawn back with python-chess and compared with the picture).

OLD:
```

Joseph Graham Campbell
```
NEW:
```

<div style="text-align: right;">Joseph Graham Campbell (<i>Chess Player’s Chronicle</i>, 1861)</div>
```
Evidence: Futility Closet, the source of the picture, https://www.futilitycloset.com/2013/04/26/ : «By Joseph Graham Campbell … From the Chess Player’s Chronicle, 1861.»

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρζ2, Βζ6, Αθ7. <b>Μαύρα:</b> Ρη4, πιόνι η5.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βθ8</b>. Η βασίλισσα πηγαίνει στη γωνία και δεν απειλεί τίποτα. Τα μαύρα όμως πρέπει να παίξουν (τσούγκτσβανγκ), και μόνο ο βασιλιάς τους έχει κινήσεις.</p>
<ul>
<li>Αν 1… Ρζ4, τότε 2. Βδ4#.</li>
<li>Αν 1… Ρθ3, 1… Ρθ4 ή 1… Ρθ5, τότε 2. Αζ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qh8, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 3 — Ματ σε 2 κινήσεις του K.L.J. Jespersen (1884): Βασίλισσα και πύργος
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ3, Βγ2, Πα4. Μαύρα: Ρβ5"
```
Evidence: Diagram read square by square, FEN 8/8/8/1k6/R7/2K5/2Q5/8 (drawn back with python-chess and compared with the picture).

OLD:
```
<div style="text-align: justify;">Karl Lorenz Jesper Jespersen</div>
```
NEW:
```
<div style="text-align: right;">Karl Lorenz Jesper Jespersen (<i>Ottawa Citizen</i>, 1884)</div>
```
Evidence: Futility Closet, the source of the picture, https://www.futilitycloset.com/2013/04/19/ : «By Karl Lorenz Jesper Jespersen … From the Ottawa Citizen, 1884.»

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ργ3, Βγ2, Πα4. <b>Μαύρα:</b> Ρβ5.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βη6</b>. Η βασίλισσα αφήνει τον πύργο απροστάτευτο. Ο μαύρος βασιλιάς έχει μόνο δύο κινήσεις.</p>
<ul>
<li>Αν 1… Ρ×α4, τότε 2. Βα6#.</li>
<li>Αν 1… Ργ5, τότε 2. Πα5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qg6, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 4 — Ματ σε 2 κινήσεις του A. Hummel (1887): Ο μαύρος αξιωματικός στο δ7
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρβ8, Πδ1, Αθ6, Ιη7, πιόνι ζ6. Μαύρα: Ρδ8, Αδ7"
```
Evidence: Diagram read square by square, FEN 1K1k4/3b2N1/5P1B/8/8/8/8/3R4 (drawn back with python-chess and compared with the picture).

OLD:
```
<div style="text-align: justify;">A. Hummel</div>
```
NEW:
```
<div style="text-align: right;">A. Hummel (<i>Basler Nachrichten</i>, 1887)</div>
```
Evidence: Futility Closet, the source of the picture, https://www.futilitycloset.com/2013/04/12/ : «By A. Hummel … From Basler Nachrichten, 1887.»

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρβ8, Πδ1, Αθ6, Ιη7, πιόνι ζ6. <b>Μαύρα:</b> Ρδ8, Αδ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Αδ2</b>. Στην αρχική θέση ο μαύρος αξιωματικός είναι καρφωμένος από τον πύργο και τα μαύρα δεν έχουν καμία νόμιμη κίνηση. Ο λευκός αξιωματικός μπαίνει μπροστά στον πύργο, ώστε ο μαύρος να μπορεί να κινηθεί.</p>
<ul>
<li>Όπου κι αν πάει ο μαύρος αξιωματικός, 2. Αα5#.</li>
</ul>
<p style="text-align: justify;">Το ματ είναι διπλό σαχ, από τον αξιωματικό και από τον πύργο.</p>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Bd2, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 5 — Ματ σε 2 κινήσεις του Sam Loyd (1890): Μαύρος βασιλιάς στο α1
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρα4, Βα8, Πβ5. Μαύρα: Ρα1, πιόνια γ5, β7, ε7"
```
Evidence: Diagram read square by square, FEN Q7/1p2p3/8/1Rp5/K7/8/8/k7 (drawn back with python-chess and compared with the picture).

OLD:
```
<div style="text-align: right;">Sam Loyd</div>
```
NEW:
```
<div style="text-align: right;">Sam Loyd (<i>New York Evening Telegram</i>, 1890)</div>
```
Evidence: Futility Closet, the source of the picture, https://www.futilitycloset.com/2013/04/05/ : «By Sam Loyd … From the New York Evening Telegram, 1890.»

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρα4, Βα8, Πβ5. <b>Μαύρα:</b> Ρα1, πιόνια γ5, β7, ε7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ρα5</b>. Ο λευκός βασιλιάς απειλεί να μπει μπροστά στον πύργο, στο β6, και να ανοίξει τη στήλη α για τη βασίλισσα.</p>
<ul>
<li>Αν 1… β6+, τότε 2. Ρ×β6#.</li>
<li>Σε κάθε άλλη κίνηση (Ρα2, γ4, ε6, ε5), 2. Ρβ6#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Ka5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 6 — Ματ σε 2 κινήσεις: Πρόβλημα του Richard Wright Johnson (1874)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη7, Βζ1, Πα8, Ιζ3, Ιδ5, πιόνια δ2, η2, θ3, ε6. Μαύρα: Ρθ5, Αδ8, Ιγ6, πιόνια η3, ε5, η5, ε7"
```
Evidence: Diagram read square by square, FEN R2b4/4p1K1/2n1P3/3Np1pk/8/5NpP/3P2P1/5Q2 (drawn back with python-chess and compared with the picture).

OLD:
```
<div style="text-align: right;">Richard Wright Johnson</div>
```
NEW:
```
<div style="text-align: right;">Richard Wright Johnson (<i>The Westminster Papers</i>, 1874)</div>
```
Evidence: Futility Closet, the source of the picture, https://www.futilitycloset.com/2013/03/29/ : «By Richard Wright Johnson … From The Westminster Papers, 1874.»

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρη7, Βζ1, Πα8, Ιζ3, Ιδ5, πιόνια δ2, η2, θ3, ε6. <b>Μαύρα:</b> Ρθ5, Αδ8, Ιγ6, πιόνια η3, ε5, η5, ε7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ββ5</b>. Η βασίλισσα δεν απειλεί αμέσως ματ. Κάθε κίνηση των μαύρων όμως χαλάει την άμυνά τους (τσούγκτσβανγκ).</p>
<ul>
<li>Αν φύγει ο αξιωματικός δ8, τότε 2. Πθ8#.</li>
<li>Αν φύγει ο ίππος γ6, τότε 2. Βε8#.</li>
<li>Αν 1… ε4 ή 1… η4, τότε 2. Ιζ4#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qb5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 7 — Ματ σε 2 κινήσεις του H.J.C. Andrews (1887): Δύο πύργοι στη στήλη δ
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρβ3, Βδ1, Πδ4, Πδ8, Ιβ4. Μαύρα: Ρβ6"
```
Evidence: Diagram read square by square, FEN 3R4/8/1k6/8/1N1R4/1K6/8/3Q4 (drawn back with python-chess and compared with the picture).

OLD:
```
<div style="text-align: right;">Henry John Clinton Andrews</div>
```
NEW:
```
<div style="text-align: right;">Henry John Clinton Andrews (<i>The Chess Problem</i>, 1887)</div>
```
Evidence: Futility Closet, the source of the picture, https://www.futilitycloset.com/2013/03/22/ : «By Henry John Clinton Andrews … From The Chess Problem, 1887.»

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρβ3, Βδ1, Πδ4, Πδ8, Ιβ4. <b>Μαύρα:</b> Ρβ6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βη1</b>. Η βασίλισσα στέκεται πίσω από τον πύργο δ4, στη διαγώνιο η1–α7. Με όποια κίνηση του βασιλιά, ο πύργος αυτός δίνει το ματ.</p>
<ul>
<li>Αν ο βασιλιάς πάει στην 7η γραμμή (Ρα7, Ρβ7, Ργ7), τότε 2. Π4δ7#.</li>
<li>Αν ο βασιλιάς πάει στην 5η γραμμή (Ρα5, Ρβ5, Ργ5), τότε 2. Π4δ5#.</li>
</ul>
<p style="text-align: justify;">Κάθε φορά κινείται ο πύργος δ4, όχι ο πύργος δ8.</p>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qg1, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 8 — Ματ σε 2 κινήσεις με τέσσερα λευκά πιόνια στη στήλη ζ
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρε7, Βθ1, Πε1, πιόνια ζ2, ζ3, δ4, ζ4, γ5, ζ5, β6. Μαύρα: Ρη8, Βα8, Πθ8, Ιβ8, πιόνια δ5, γ6, β7, η7, θ7"
```
Evidence: Diagram read square by square, FEN qn4kr/1p2K1pp/1Pp5/2Pp1P2/3P1P2/5P2/5P2/4R2Q (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρε7, Βθ1, Πε1, πιόνια ζ2, ζ3, δ4, ζ4, γ5, ζ5, β6. <b>Μαύρα:</b> Ρη8, Βα8, Πθ8, Ιβ8, πιόνια δ5, γ6, β7, η7, θ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βθ6</b>. Η βασίλισσα θυσιάζεται και απειλεί 2. Βε6#.</p>
<ul>
<li>Αν 1… η×θ6, τότε 2. Πη1#.</li>
<li>Αν 1… η6 ή 1… η5, τότε 2. Βζ8#.</li>
<li>Σε κάθε άλλη κίνηση, 2. Βε6#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qh6, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 9 — Ματ σε 2 κινήσεις με πύργο και αξιωματικό: Μαύρος βασιλιάς στο θ7
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ6, Πθ5, Αζ5. Μαύρα: Ρθ7, Πθ8, Αη8, πιόνια θ4, η6, θ6, ζ7"
```
Evidence: Diagram read square by square, FEN 6br/5p1k/5Kpp/5B1R/7p/8/8/8 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρζ6, Πθ5, Αζ5. <b>Μαύρα:</b> Ρθ7, Πθ8, Αη8, πιόνια θ4, η6, θ6, ζ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Αθ3</b>. Ο αξιωματικός απομακρύνεται, ενώ ο πύργος μένει εκεί όπου μπορεί να τον πάρει το πιόνι. Τα μαύρα έχουν μόνο δύο νόμιμες κινήσεις, και τις δύο με το πιόνι η6.</p>
<ul>
<li>Αν 1… η×θ5 ή 1… η5, τότε 2. Αζ5#.</li>
</ul>
<p style="text-align: justify;">Ο αξιωματικός γυρίζει στο ζ5, από όπου ξεκίνησε: η διαγώνιος προς τον βασιλιά έχει ανοίξει.</p>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Bh3, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 10 — Ματ σε 2 κινήσεις με βασίλισσα και πύργο: Μαύρος βασιλιάς στη γωνία θ8
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρα5, Βδ4, Πη1, πιόνι α6. Μαύρα: Ρθ8, Πη8, πιόνια η7, θ7"
```
Evidence: Diagram read square by square, FEN 6rk/6pp/P7/K7/3Q4/8/8/6R1 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρα5, Βδ4, Πη1, πιόνι α6. <b>Μαύρα:</b> Ρθ8, Πη8, πιόνια η7, θ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Πη6</b>. Ο πύργος θυσιάζεται στο η6. Τα μαύρα δεν μπορούν να περιμένουν: κάθε κίνησή τους επιτρέπει ένα ματ (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… θ×η6, τότε 2. Βθ4#.</li>
<li>Αν 1… θ6, τότε 2. Π×θ6#.</li>
<li>Αν 1… θ5, τότε 2. Πθ6#.</li>
<li>Αν φύγει ο πύργος η8, τότε 2. Β×η7#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Rg6, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 11 — Ματ σε 2 κινήσεις με έναν ίππο και ένα πιόνι στην έβδομη γραμμή
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρε1, Ιε2, πιόνι η7. Μαύρα: Ρθ1, πιόνια θ2, θ3"
```
Evidence: Diagram read square by square, FEN 8/6P1/8/8/8/7p/4N2p/4K2k (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρε1, Ιε2, πιόνι η7. <b>Μαύρα:</b> Ρθ1, πιόνια θ2, θ3.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>η8=Α</b>. Το πιόνι γίνεται αξιωματικός και απειλεί 2. Αδ5#. Αν γινόταν βασίλισσα ή πύργος, θα έλεγχε το η2 και τα μαύρα θα έμεναν χωρίς νόμιμη κίνηση (πατ).</p>
<ul>
<li>Η μόνη απάντηση είναι 1… Ρη2, και 2. Αδ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key g8=B, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 12 — Ματ σε 2 κινήσεις με πύργο, αξιωματικό και ίππο: Μαύρος βασιλιάς στο θ6
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη3, Πε7, Αγ3, Ιθ3, πιόνια η4, ζ5. Μαύρα: Ρθ6, πιόνια η5, ζ6, θ7"
```
Evidence: Diagram read square by square, FEN 8/4R2p/5p1k/5Pp1/6P1/2B3KN/8/8 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρη3, Πε7, Αγ3, Ιθ3, πιόνια η4, ζ5. <b>Μαύρα:</b> Ρθ6, πιόνια η5, ζ6, θ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ι×η5</b>. Ο ίππος θυσιάζεται στο η5. Τα μαύρα έχουν μόνο δύο νόμιμες κινήσεις.</p>
<ul>
<li>Αν 1… Ρ×η5, τότε 2. Αδ2#.</li>
<li>Αν 1… ζ×η5, τότε 2. Αη7#.</li>
</ul>
<p style="text-align: justify;">Στη δεύτερη περίπτωση κάνει ματ και η κίνηση 2. Πε6#.</p>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Nxg5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 13 — Ματ σε 2 κινήσεις με πύργο και δύο αξιωματικούς: Μαύροι πύργοι στη 2η γραμμή
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη1, Πβ8, Αζ4, Αα8, πιόνια ε3, δ4, η5. Μαύρα: Ρθ7, Πα2, Πε2, Αη7, πιόνια θ5, ε6, ζ7"
```
Evidence: Diagram read square by square, FEN BR6/5pbk/4p3/6Pp/3P1B2/4P3/r3r3/6K1 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρη1, Πβ8, Αζ4, Αα8, πιόνια ε3, δ4, η5. <b>Μαύρα:</b> Ρθ7, Πα2, Πε2, Αη7, πιόνια θ5, ε6, ζ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Αε4+</b>. Το σαχ του αξιωματικού έχει μόνο μία νόμιμη απάντηση, το διπλό βήμα του πιονιού ζ7.</p>
<ul>
<li>Μετά από 1… ζ5, 2. η×ζ6#.</li>
</ul>
<p style="text-align: justify;">Το λευκό πιόνι παίρνει εν διελεύσει (en passant): το πιόνι η5 πηγαίνει στο ζ6 και το μαύρο πιόνι φεύγει από το ζ5.</p>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Be4+, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 14 — Ματ σε 2 κινήσεις: Μαύρος βασιλιάς στο α8 και μαύρος αξιωματικός στο α5
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ7, Βγ1, Πα1, πιόνι ε3. Μαύρα: Ρα8, Αα5, πιόνια ε4, β6, β7"
```
Evidence: Diagram read square by square, FEN k7/1pK5/1p6/b7/4p3/4P3/8/R1Q5 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ργ7, Βγ1, Πα1, πιόνι ε3. <b>Μαύρα:</b> Ρα8, Αα5, πιόνια ε4, β6, β7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βγ5</b>. Η βασίλισσα προσφέρεται στο πιόνι β6. Τα μαύρα είναι σε τσούγκτσβανγκ, με τρεις νόμιμες κινήσεις.</p>
<ul>
<li>Αν 1… β×γ5+, 1… β5+ ή 1… Ρα7, τότε 2. Π×α5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qc5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 15 — Ματ σε 2 κινήσεις με βασίλισσα, αξιωματικό και ίππο: Μαύρος βασιλιάς στο α5
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ3, Βε6, Αε8, Ιβ2. Μαύρα: Ρα5, Πβ4, πιόνι β3"
```
Evidence: Diagram read square by square, FEN 4B3/8/4Q3/k7/1r6/1pK5/1N6/8 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ργ3, Βε6, Αε8, Ιβ2. <b>Μαύρα:</b> Ρα5, Πβ4, πιόνι β3.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βγ6</b>. Η βασίλισσα δεν απειλεί αμέσως ματ, αλλά τα μαύρα πρέπει να παίξουν (τσούγκτσβανγκ), και μόνο ο πύργος τους έχει κινήσεις.</p>
<ul>
<li>Αν 1… Πβ8 ή 1… Πβ7, τότε 2. Ιγ4#.</li>
<li>Αν 1… Πγ4+, τότε 2. Ι×γ4#.</li>
<li>Αν 1… Πβ6, τότε 2. Βα4#.</li>
<li>Αν 1… Πβ5, τότε 2. Β×β5#.</li>
<li>Αν ο πύργος πάει αλλού στην 4η γραμμή, τότε 2. Ββ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qc6, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 17 — Ματ σε 2 κινήσεις με έναν πύργο και δύο ίππους: Μαύρος βασιλιάς στο γ3
OLD:
```
Παίζουν τα λευκά και κάνου ματ σε δύο κινήσεις.
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
```
Evidence: Typo.

OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ1, Πε4, Ιζ4, Ιδ6. Μαύρα: Ργ3, Πβ3, Πγ5, πιόνια γ2, β4"
```
Evidence: Diagram read square by square, FEN 8/8/3N4/2r5/1p2RN2/1rk5/2p5/2K5 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ργ1, Πε4, Ιζ4, Ιδ6. <b>Μαύρα:</b> Ργ3, Πβ3, Πγ5, πιόνια γ2, β4.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Πγ4+</b>. Ο πύργος θυσιάζεται με σαχ. Η μόνη νόμιμη απάντηση είναι να τον πάρει ο μαύρος πύργος, που τότε δεν ελέγχει πια το β5.</p>
<ul>
<li>Μετά από 1… Π×γ4, 2. Ιβ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Rc4+, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 18 — Ματ σε 2 κινήσεις με αξιωματικό και ίππο: Μαύρος βασιλιάς στο ε5
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ3, Αη2, Ιε8, πιόνια γ3, η4. Μαύρα: Ρε5, πιόνια γ4, γ5, ε6"
```
Evidence: Diagram read square by square, FEN 4N3/8/4p3/2p1k3/2p3P1/2P2K2/6B1/8 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρζ3, Αη2, Ιε8, πιόνια γ3, η4. <b>Μαύρα:</b> Ρε5, πιόνια γ4, γ5, ε6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Αθ1</b>. Ο αξιωματικός πηγαίνει στη γωνία, αλλά μένει στην ίδια διαγώνιο. Τα μαύρα έχουν μία μόνο νόμιμη κίνηση (τσούγκτσβανγκ).</p>
<ul>
<li>Μετά από 1… Ρδ5, 2. Ρζ4#.</li>
</ul>
<p style="text-align: justify;">Ο λευκός βασιλιάς φεύγει από τη διαγώνιο και ο αξιωματικός δίνει το ματ από μακριά.</p>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Bh1, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 19 — Ματ σε 2 κινήσεις: Λευκή βασίλισσα στο α8 και μαύρος βασιλιάς στο η5
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρβ8, Βα8, Πζ2, Πζ8, Αγ8, Ιγ7, πιόνι η3. Μαύρα: Ρη5, Πδ7, Αθ5, Ιζ4, Ιζ6, πιόνια η4, η6, θ6"
```
Evidence: Diagram read square by square, FEN QKB2R2/2Nr4/5npp/6kb/5np1/6P1/5R2/8 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρβ8, Βα8, Πζ2, Πζ8, Αγ8, Ιγ7, πιόνι η3. <b>Μαύρα:</b> Ρη5, Πδ7, Αθ5, Ιζ4, Ιζ6, πιόνια η4, η6, θ6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βθ1</b>. Η βασίλισσα διασχίζει όλη τη διαγώνιο. Μένει να κλείσει το τετράγωνο ζ5, και αυτό το κάνουν τα ίδια τα μαύρα, γιατί κάθε κίνησή τους ανοίγει μια λευκή γραμμή (τσούγκτσβανγκ).</p>
<ul>
<li>Αν φύγει ο πύργος δ7 (ανοίγει η διαγώνιος του Αγ8), τότε 2. Βθ4#.</li>
<li>Αν φύγει ο ίππος ζ6 (ανοίγει η στήλη του Πζ8), τότε 2. Βθ4#.</li>
<li>Αν 1… Ιε6, τότε 2. Ι×ε6#.</li>
<li>Αν ο ίππος ζ4 πάει αλλού (ανοίγει η στήλη του Πζ2), τότε 2. Ιε6#.</li>
<li>Αν 1… Ρζ5, τότε 2. Βδ5#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qh1, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 20 — Ματ σε 2 κινήσεις με πύργο και δύο αξιωματικούς: Μαύρος βασιλιάς στο α8
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρδ6, Πγ8, Αε4, Αβ8, πιόνι γ6. Μαύρα: Ρα8, Πγ7"
```
Evidence: Diagram read square by square, FEN kBR5/2r5/2PK4/8/4B3/8/8/8 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρδ6, Πγ8, Αε4, Αβ8, πιόνι γ6. <b>Μαύρα:</b> Ρα8, Πγ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Αδ5</b>. Ο αξιωματικός κάνει μια κίνηση αναμονής στην ίδια διαγώνιο. Ο μαύρος βασιλιάς δεν έχει καμία νόμιμη κίνηση, άρα πρέπει να κινηθεί ο πύργος (τσούγκτσβανγκ).</p>
<ul>
<li>Αν 1… Πα7, τότε 2. Αγ7#.</li>
<li>Αν 1… Πβ7, τότε 2. γ×β7#.</li>
<li>Αν 1… Πδ7+, τότε 2. γ×δ7#.</li>
<li>Αν 1… Π×γ6+, τότε 2. Α×γ6#.</li>
<li>Σε κάθε άλλη κίνηση του πύργου, 2. γ7#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Bd5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 21 — Ματ σε 2 κινήσεις σε δύο συμμετρικές θέσεις του C.S. Kipping (1923)
OLD:
```
<div class="separator" style="clear: both; text-align: justify;"><div class="separator" style="clear: both; text-align: center;">
```
NEW:
```
<div style="text-align: justify;">Οι δύο θέσεις είναι συμμετρικές, σαν να βλέπουμε τη μία σε καθρέφτη. Και στις δύο παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.</div><div class="separator" style="clear: both; text-align: center;">
```
Evidence: Layout: the statement stood inside div.separator. Symmetry a↔h of the two FENs checked by script.

OLD:
```
</div>Και στις δύο περιπτώσεις παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.</div>
```
NEW:
```
</div>
<p><b>Θέση 1.</b> <b>Λευκά:</b> Ρδ1, Πα1, Πη3, Αβ5, Ιδ5, Ιθ6. <b>Μαύρα:</b> Ρδ8, Πα8, πιόνια ε3, α7, β7, η7.</p>

```
Evidence: FEN 1: r2k4/pp4p1/7N/1B1N4/8/4p1R1/8/R2K4

OLD:
```
alt="Μέσα από καθρέπτη"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρδ1, Πα1, Πη3, Αβ5, Ιδ5, Ιθ6. Μαύρα: Ρδ8, Πα8, πιόνια ε3, α7, β7, η7"
```
Evidence: As above.

OLD:
```
alt="Μέσα από καθρέπτη - Εικόνα 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρε1, Πθ1, Πβ3, Αη5, Ιε5, Ια6. Μαύρα: Ρε8, Πθ8, πιόνια δ3, β7, η7, θ7"
```
Evidence: FEN 2: 4k2r/1p4pp/N7/4N1B1/8/1R1p4/8/4K2R w Kk

OLD:
```
<div style="text-align: right;"><a href="https://www.futilitycloset.com/2024/09/27/through-the-looking-glass-2/">CS Kipping (Chess Amateur,1923)</a></div>
```
NEW:
```
<p><b>Θέση 2.</b> <b>Λευκά:</b> Ρε1, Πθ1, Πβ3, Αη5, Ιε5, Ια6. <b>Μαύρα:</b> Ρε8, Πθ8, πιόνια δ3, β7, η7, θ7.</p>
<div style="text-align: right;"><a href="https://www.futilitycloset.com/2024/09/27/through-the-looking-glass-2/">C.S. Kipping (<i>Chess Amateur</i>, 1923)</a></div>
```
Evidence: Futility Closet, page of the link: «C.S. Kipping published this unusual problem in Chess Amateur in 1923. In each position, White is to mate in two moves.»

OLD:
```
<p></p>
</article>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><b>Θέση 1.</b> Η πρώτη κίνηση είναι 1. <b>Π×ε3</b>. Ο πύργος παίρνει το πιόνι και απειλεί 2. Πε8#.</p>
<ul>
<li>Ό,τι κι αν παίξουν τα μαύρα, 2. Πε8#.</li>
</ul>
<p style="text-align: justify;"><b>Θέση 2.</b> Η πρώτη κίνηση είναι 1. <b>0-0</b>. Το μικρό ροκέ των λευκών απειλεί 2. Ιγ7# και εμποδίζει και το ροκέ των μαύρων, γιατί ο πύργος ελέγχει το ζ8.</p>
<ul>
<li>Αν 1… β×α6, τότε 2. Πβ8#.</li>
<li>Σε κάθε άλλη κίνηση, 2. Ιγ7#.</li>
</ul>
<p style="text-align: justify;">Η λύση της θέσης 1 εδώ δεν αρκεί: μετά από 1. Π×δ3 τα μαύρα σώζονται με 1… 0-0. Στη θέση 1 οι βασιλιάδες στέκονται στη στήλη δ, άρα κανείς δεν μπορεί να κάνει ροκέ.</p>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py: position 1 key Rxe3, «συντομότερο ματ: 2 | κλειδιά: 1»; position 2 (castling rights Kk) key O-O, «συντομότερο ματ: 2 | κλειδιά: 1». sk2A_thr.py: after 1.Rxd3 the only reply without a mate is O-O. The page of the link gives the same two solutions and says that castling counts as legal when king and rook stand on their original squares.


## 22 — Ματ σε 2 κινήσεις: Ένα σκακιστικό πρόβλημα του Vladimir Nabokov (1970)
OLD:
```
Παίζουν τα λευκά και κάνουν ματ σ δύο κινήσεις.
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
```
Evidence: Typo.

OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ4, Βδ1, Πα8, Πθ8, Αβ8, Ιδ5, Ιη7, πιόνι β5. Μαύρα: Ρδ7, Αζ7, πιόνια β7, ε7"
```
Evidence: Diagram read square by square, FEN RB5R/1p1kpbN1/8/1P1N4/2K5/8/8/3Q4 (drawn back with python-chess and compared with the picture).

OLD:
```
>Vladimir Nabokov, 1970</a></div>
```
NEW:
```
>Vladimir Nabokov (<i>The Problemist</i>, Ιανουάριος 1970)</a></div>
```
Evidence: Futility Closet, the source of the picture, https://www.futilitycloset.com/2024/09/01/ : «wrote Vladimir Nabokov in 1970. He had composed it a year earlier in Montreux … From The Problemist, January 1970, via Nabokov’s Poems and Problems.»

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ργ4, Βδ1, Πα8, Πθ8, Αβ8, Ιδ5, Ιη7, πιόνι β5. <b>Μαύρα:</b> Ρδ7, Αζ7, πιόνια β7, ε7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βθ5</b>. Η βασίλισσα προσφέρεται στον αξιωματικό ζ7. Τα μαύρα είναι σε τσούγκτσβανγκ.</p>
<ul>
<li>Αν 1… Α×θ5 ή 1… Αη6, τότε 2. Ιβ6#.</li>
<li>Αν 1… Α×δ5+, τότε 2. Β×δ5#.</li>
<li>Αν 1… Αε8, τότε 2. Β×ε8#.</li>
<li>Αν 1… Αε6 ή 1… Αη8, τότε 2. Βε8#.</li>
<li>Αν 1… ε6 ή 1… ε5, τότε 2. Β×ζ7#.</li>
<li>Αν 1… β6, τότε 2. Πα7#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qh5, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 23 — Ματ σε 2 κινήσεις: Βασίλισσα και αξιωματικός εναντίον βασίλισσας και πύργου
OLD:
```
<div class="separator" style="clear: both; text-align: justify;">Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις (σε 2 min).</div>
```
NEW:
```
<div style="text-align: justify;">Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Βρείτε τη λύση μέσα σε 2 λεπτά.</div>
```
Evidence: Layout: text inside div.separator; «min» → Greek.

OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη7, Βγ7, Αζ3. Μαύρα: Ρα8, Ββ7, Πα7"
```
Evidence: Diagram read square by square, FEN k7/rqQ3K1/8/8/8/5B2/8/8 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρη7, Βγ7, Αζ3. <b>Μαύρα:</b> Ρα8, Ββ7, Πα7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ρθ8</b>. Η βασίλισσα β7 είναι καρφωμένη από τον αξιωματικό. Ο λευκός βασιλιάς πηγαίνει στη γωνία και απειλεί 2. Βγ8# και 2. Βδ8#.</p>
<ul>
<li>Αν η μαύρη βασίλισσα κινηθεί στη διαγώνιο, έστω και παίρνοντας τον αξιωματικό, τότε 2. Βγ8#.</li>
<li>Αν κινηθεί ο πύργος, τότε 2. Β×β7#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Kh8, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 24 — Ματ σε 2 κινήσεις με βασίλισσα και δύο πύργους: Μαύρος βασιλιάς στο δ6
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ8, Βε2, Πε5, Πζ6, πιόνια β2, γ3. Μαύρα: Ρδ6, πιόνια β3, γ4, δ5, ε6"
```
Evidence: Diagram read square by square, FEN 2K5/8/3kpR2/3pR3/2p5/1pP5/1P2Q3/8 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ργ8, Βε2, Πε5, Πζ6, πιόνια β2, γ3. <b>Μαύρα:</b> Ρδ6, πιόνια β3, γ4, δ5, ε6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Β×γ4</b>. Η βασίλισσα θυσιάζεται στο γ4 και απειλεί, ανάμεσα σε άλλα, 2. Πζ×ε6#.</p>
<ul>
<li>Αν 1… δ×γ4 ή 1… δ4, τότε 2. Πζ×ε6#.</li>
<li>Αν 1… Ρ×ε5, τότε 2. Βζ4#.</li>
<li>Αν 1… Ρε7, τότε 2. Πε×ε6#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qxc4, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 25 — Ματ σε 2 κινήσεις με δύο πύργους και αξιωματικό: Μαύρος βασιλιάς στο θ7
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρθ5, Πη1, Πα8, Αε5, πιόνι η7. Μαύρα: Ρθ7, Πη8"
```
Evidence: Diagram read square by square, FEN R5r1/6Pk/8/4B2K/8/8/8/6R1 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρθ5, Πη1, Πα8, Αε5, πιόνι η7. <b>Μαύρα:</b> Ρθ7, Πη8.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Πζ8</b>. Ο πύργος μπαίνει δίπλα στον μαύρο πύργο και προσφέρεται. Τα μαύρα έχουν μόνο τρεις νόμιμες κινήσεις.</p>
<ul>
<li>Αν 1… Π×ζ8, τότε 2. η×ζ8=Ι#.</li>
<li>Αν 1… Π×η7, τότε 2. Π×η7#.</li>
<li>Αν 1… Πθ8, τότε 2. Π×θ8#.</li>
</ul>
<p style="text-align: justify;">Στην πρώτη περίπτωση το πιόνι γίνεται ίππος: καμία άλλη προαγωγή δεν κάνει ματ.</p>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Rf8, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 26 — Ματ σε 2 κινήσεις με δύο λευκούς πύργους: Μαύρος βασιλιάς στο θ3
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρθ5, Πθ1, Πη4, πιόνια ζ2, θ2. Μαύρα: Ρθ3, πιόνια ζ3, ζ4, θ4"
```
Evidence: Diagram read square by square, FEN 8/8/8/7K/5pRp/5p1k/5P1P/7R (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρθ5, Πθ1, Πη4, πιόνια ζ2, θ2. <b>Μαύρα:</b> Ρθ3, πιόνια ζ3, ζ4, θ4.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ρη6</b>. Ο λευκός βασιλιάς αφήνει τον πύργο η4 απροστάτευτο. Τα μαύρα έχουν μία μόνο νόμιμη κίνηση.</p>
<ul>
<li>Μετά από 1… Ρ×η4, 2. θ3#.</li>
</ul>
<p style="text-align: justify;">Το ματ το δίνει το πιόνι θ2, με ένα απλό βήμα.</p>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Kg6, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 27 — Ματ σε 2 κινήσεις με βασίλισσα και πύργο: Μόνος ο μαύρος βασιλιάς στο β6
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ4, Βγ3, Πα5. Μαύρα: Ρβ6"
```
Evidence: Diagram read square by square, FEN 8/8/1k6/R7/2K5/2Q5/8/8 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ργ4, Βγ3, Πα5. <b>Μαύρα:</b> Ρβ6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Βη7</b>. Η βασίλισσα αφήνει τον πύργο απροστάτευτο. Ο μαύρος βασιλιάς έχει μόνο δύο κινήσεις.</p>
<ul>
<li>Αν 1… Ρ×α5, τότε 2. Βα7#.</li>
<li>Αν 1… Ργ6, τότε 2. Πα6#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Qg7, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).


## 28 — Ματ σε 2 κινήσεις με πύργο, αξιωματικό και δύο ίππους: Μαύρος βασιλιάς στο β5
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρα7, Πγ8, Αη8, Ιβ4, Ιγ5. Μαύρα: Ρβ5, Πγ1, Πα4, Αα3, Ιγ2, πιόνια α5, α6"
```
Evidence: Diagram read square by square, FEN 2R3B1/K7/p7/pkN5/rN6/b7/2n5/2r5 (drawn back with python-chess and compared with the picture).

OLD:
```

</article>
```
NEW:
```

<p><b>Λευκά:</b> Ρα7, Πγ8, Αη8, Ιβ4, Ιγ5. <b>Μαύρα:</b> Ρβ5, Πγ1, Πα4, Αα3, Ιγ2, πιόνια α5, α6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η πρώτη κίνηση είναι 1. <b>Ιε4</b>. Ο ίππος ανοίγει τη στήλη γ για τον πύργο και απειλεί 2. Πβ8#. Τα μαύρα μπορούν να πάρουν τον άλλο ίππο, στο β4, με πέντε κομμάτια, και κάθε φορά το ματ είναι διαφορετικό.</p>
<ul>
<li>Αν 1… Π×β4, τότε 2. Ιγ3#.</li>
<li>Αν 1… Α×β4, τότε 2. Αγ4#.</li>
<li>Αν 1… Ι×β4, τότε 2. Ιδ6#.</li>
<li>Αν 1… α×β4, τότε 2. Πγ5#.</li>
<li>Αν 1… Ρ×β4, και σε κάθε άλλη κίνηση, τότε 2. Πβ8#.</li>
</ul>
<p style="font-size:15px;">Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος· + σαχ, # ματ, × παίρνει.</p>
</details>
</article>
```
Evidence: mate.py, full search of 2 moves: key Ne4, «συντομότερο ματ: 2 | κλειδιά: 1». Every defence is covered by the list and each mate was replayed by script (sk2A_build.py).

## TITLE 0: Ματ σε 2 κινήσεις: Πρόβλημα του G.A.W. Cumming με δύο πύργους και δύο ίππους
## TITLE 2: Ματ σε 2 κινήσεις του J.G. Campbell (1861): Βασίλισσα και αξιωματικός
## TITLE 3: Ματ σε 2 κινήσεις του K.L.J. Jespersen (1884): Βασίλισσα και πύργος
## TITLE 4: Ματ σε 2 κινήσεις του A. Hummel (1887): Ο μαύρος αξιωματικός στο δ7
## TITLE 5: Ματ σε 2 κινήσεις του Sam Loyd (1890): Μαύρος βασιλιάς στο α1
## TITLE 6: Ματ σε 2 κινήσεις: Πρόβλημα του Richard Wright Johnson (1874)
## TITLE 7: Ματ σε 2 κινήσεις του H.J.C. Andrews (1887): Δύο πύργοι στη στήλη δ
## TITLE 8: Ματ σε 2 κινήσεις με τέσσερα λευκά πιόνια στη στήλη ζ
## TITLE 9: Ματ σε 2 κινήσεις με πύργο και αξιωματικό: Μαύρος βασιλιάς στο θ7
## TITLE 10: Ματ σε 2 κινήσεις με βασίλισσα και πύργο: Μαύρος βασιλιάς στη γωνία θ8
## TITLE 11: Ματ σε 2 κινήσεις με έναν ίππο και ένα πιόνι στην έβδομη γραμμή
## TITLE 12: Ματ σε 2 κινήσεις με πύργο, αξιωματικό και ίππο: Μαύρος βασιλιάς στο θ6
## TITLE 13: Ματ σε 2 κινήσεις με πύργο και δύο αξιωματικούς: Μαύροι πύργοι στη 2η γραμμή
## TITLE 14: Ματ σε 2 κινήσεις: Μαύρος βασιλιάς στο α8 και μαύρος αξιωματικός στο α5
## TITLE 15: Ματ σε 2 κινήσεις με βασίλισσα, αξιωματικό και ίππο: Μαύρος βασιλιάς στο α5
## TITLE 17: Ματ σε 2 κινήσεις με έναν πύργο και δύο ίππους: Μαύρος βασιλιάς στο γ3
## TITLE 18: Ματ σε 2 κινήσεις με αξιωματικό και ίππο: Μαύρος βασιλιάς στο ε5
## TITLE 19: Ματ σε 2 κινήσεις: Λευκή βασίλισσα στο α8 και μαύρος βασιλιάς στο η5
## TITLE 20: Ματ σε 2 κινήσεις με πύργο και δύο αξιωματικούς: Μαύρος βασιλιάς στο α8
## TITLE 21: Ματ σε 2 κινήσεις σε δύο συμμετρικές θέσεις του C.S. Kipping (1923)
## TITLE 22: Ματ σε 2 κινήσεις: Ένα σκακιστικό πρόβλημα του Vladimir Nabokov (1970)
## TITLE 23: Ματ σε 2 κινήσεις: Βασίλισσα και αξιωματικός εναντίον βασίλισσας και πύργου
## TITLE 24: Ματ σε 2 κινήσεις με βασίλισσα και δύο πύργους: Μαύρος βασιλιάς στο δ6
## TITLE 25: Ματ σε 2 κινήσεις με δύο πύργους και αξιωματικό: Μαύρος βασιλιάς στο θ7
## TITLE 26: Ματ σε 2 κινήσεις με δύο λευκούς πύργους: Μαύρος βασιλιάς στο θ3
## TITLE 27: Ματ σε 2 κινήσεις με βασίλισσα και πύργο: Μόνος ο μαύρος βασιλιάς στο β6
## TITLE 28: Ματ σε 2 κινήσεις με πύργο, αξιωματικό και δύο ίππους: Μαύρος βασιλιάς στο β5

## NOTES
- All 29 posts have a sound problem: exactly one key and no shorter mate in every position (mate.py, full search of 2 moves; #21 has two positions). No drafts, no dead links; both links (#21, #22) answer 200 and are the source of the pictures.
- #1 (deleted) is the problem that its source calls «The Pyramid» (Futility Closet, 2 Feb 2021: «“The Pyramid,” by A.C. White, from the British Chess Magazine»). The kept post sk1#46 can use the name «Η πυραμίδα» in its title. Key 1. d6, checked here too.
- #3 and #27 are not the same FEN, but #27 is the position of #3 moved one row up (key Qg6 / Qg7, same two mates). By the FEN rule (same, mirrored, colours changed) they are not duplicates, so both have edits; if the coordinator counts the shift as a duplicate, KEEP #3 (composer Jespersen, 1884) and DELETE #27.
- #21: the first picture (kings on the d file) is «(b)» in the source, the second (kings on the e file, castling possible) is «(a)». The text of the post follows the order of the post.
- Years come from Futility Closet, which gives the place of publication; for #7 it is the book «The Chess Problem» (1887), for #0 the collection of 1890 and not the year of composition, so #0 has no year in the title.
- The unnamed problems (#8–#15, #17–#20, #23–#28) stay without a composer: the YACPDB position search failed with a server error today («Table 'yacpdb.matrix1107' doesn't exist») and the PDB (dieschwalbe) search asks for a login.

## DESC
- 0: Τα λευκά, με δύο πύργους, δύο ίππους και αξιωματικό, κάνουν ματ σε δύο κινήσεις σε ένα πρόβλημα του G.A.W. Cumming από συλλογή του 1890.
- 2: Ένα πρόβλημα του Joseph Graham Campbell από το 1861: τα λευκά έχουν βασίλισσα και αξιωματικό, τα μαύρα μόνο ένα πιόνι, και το ματ γίνεται σε δύο κινήσεις.
- 3: Τα λευκά, με βασίλισσα και πύργο απέναντι σε μόνο βασιλιά, κάνουν ματ σε δύο κινήσεις σε ένα πρόβλημα του Karl Lorenz Jesper Jespersen από το 1884.
- 4: Σε ένα πρόβλημα του A. Hummel από το 1887 τα λευκά κάνουν ματ σε δύο κινήσεις με πύργο, αξιωματικό, ίππο και πιόνι απέναντι σε έναν αξιωματικό.
- 5: Τα λευκά, με βασιλιά, βασίλισσα και πύργο, κάνουν ματ σε δύο κινήσεις σε ένα πρόβλημα του Sam Loyd που δημοσιεύτηκε το 1890 σε εφημερίδα της Νέας Υόρκης.
- 6: Τα λευκά έχουν βασίλισσα, πύργο και δύο ίππους και κάνουν ματ σε δύο κινήσεις, σε ένα πρόβλημα του Richard Wright Johnson από το περιοδικό The Westminster Papers.
- 7: Σε ένα πρόβλημα του Henry John Clinton Andrews από το 1887 τα λευκά κάνουν ματ σε δύο κινήσεις με βασίλισσα, δύο πύργους και ίππο σε μόνο βασιλιά.
- 8: Τα λευκά, με βασίλισσα, πύργο και τέσσερα πιόνια στην ίδια στήλη, κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά του η8.
- 9: Τα λευκά έχουν μόνο πύργο και αξιωματικό και κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά, που είναι κλεισμένος από τα δικά του κομμάτια.
- 10: Τα λευκά, με βασίλισσα, πύργο και ένα πιόνι, κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά της γωνίας, που έχει κοντά του πύργο και δύο πιόνια.
- 11: Τα λευκά έχουν μόνο έναν ίππο και ένα πιόνι έτοιμο για προαγωγή και κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά του θ1.
- 12: Τα λευκά, με πύργο, αξιωματικό, ίππο και δύο πιόνια, κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά του θ6.
- 13: Τα λευκά, με πύργο και δύο αξιωματικούς, προλαβαίνουν τους δύο μαύρους πύργους και κάνουν ματ σε δύο κινήσεις στον βασιλιά του θ7.
- 14: Τα λευκά, με βασίλισσα, πύργο και ένα πιόνι, κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά του α8.
- 15: Τα λευκά, με βασίλισσα, αξιωματικό και ίππο, κάνουν ματ σε δύο κινήσεις. Τα μαύρα έχουν μόνο έναν πύργο και ένα πιόνι.
- 17: Τα λευκά, με πύργο και δύο ίππους, κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά του γ3, που έχει δίπλα του δύο πύργους και δύο πιόνια.
- 18: Τα λευκά έχουν αξιωματικό, ίππο και δύο πιόνια και κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά του ε5.
- 19: Τα λευκά, με βασίλισσα, δύο πύργους, αξιωματικό και ίππο, κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά του η5.
- 20: Τα λευκά, με πύργο, δύο αξιωματικούς και ένα πιόνι, κάνουν ματ σε δύο κινήσεις. Τα μαύρα έχουν μόνο έναν πύργο.
- 21: Ένα διπλό πρόβλημα του C.S. Kipping από το 1923: δύο θέσεις, η μία καθρέφτης της άλλης, και ματ σε δύο κινήσεις στην καθεμία, με διαφορετική λύση.
- 22: Ένα πρόβλημα του συγγραφέα Vladimir Nabokov, δημοσιευμένο στο The Problemist το 1970: παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
- 23: Τα λευκά, με βασίλισσα και αξιωματικό, κάνουν ματ σε δύο κινήσεις. Τα μαύρα έχουν βασίλισσα και πύργο δίπλα στον βασιλιά της γωνίας α8.
- 24: Τα λευκά, με βασίλισσα, δύο πύργους και δύο πιόνια, κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά του δ6, που έχει μόνο πιόνια.
- 25: Τα λευκά, με δύο πύργους, αξιωματικό και ένα πιόνι στην έβδομη γραμμή, κάνουν ματ σε δύο κινήσεις. Τα μαύρα έχουν μόνο έναν πύργο.
- 26: Τα λευκά, με δύο πύργους και δύο πιόνια, κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά του θ3, που έχει τρία πιόνια.
- 27: Τα λευκά έχουν βασίλισσα και πύργο, τα μαύρα μόνο τον βασιλιά τους στο β6. Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
- 28: Τα λευκά, με πύργο, αξιωματικό και δύο ίππους, κάνουν ματ σε δύο κινήσεις στον μαύρο βασιλιά του β5.
