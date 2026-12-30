# sk2 group B: posts 29–57

## DUP sk2#29 9119145267742611899 sk2#31 7293401101464493698
KEEP sk2#29 9119145267742611899, DELETE sk2#31 7293401101464493698. Same FEN 3brrb1/2N4B/8/2p4Q/2p2k2/5P2/4P1KR/2N2RB1. #31 only has the composer's name in addition; the name goes into #29 by an edit below.

## DUP sk1#71 2231494800098677602 sk2#32 5430155449985531220
KEEP sk1#71 2231494800098677602, DELETE sk2#32 5430155449985531220. Same FEN 8/4p3/1N2p1B1/1P2k2K/1P6/8/5P2/7Q, both signed George E. Carpenter. Nothing to move.

## DUP sk1#64 1979784230126050856 sk2#43 5954803455500628335
KEEP sk1#64 1979784230126050856, DELETE sk2#43 5954803455500628335. Same FEN 8/8/8/7K/8/2R3P1/3R2Pk/2Q5. sk1#64 has no composer; the credit (Adolf Kraemer, Deutsche Tageszeitung, 1922) is given in sk2_live_B.md.

## 29 — Ματ σε 2 κινήσεις του Thomas Taverner (Dubuque Chess Journal, 1889)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη2, Βθ5, Πζ1, Πθ2, Αη1, Αθ7, Ιγ1, Ιγ7, πιόνια ε2, ζ3. Μαύρα: Ρζ4, Πε8, Πζ8, Αδ8, Αη8, πιόνια γ4, γ5"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Chess Journal, 1889
```
NEW:
```
Thomas Taverner, Dubuque Chess Journal, 1889
```
Evidence: https://www.futilitycloset.com/2024/11/06/black-and-white-291/ : «Thomas Taverner published this remarkable problem in the Dubuque Chess Journal in 1889 … 1. Rh1! … he has 19 legal moves». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρη2, Βθ5, Πζ1, Πθ2, Αη1, Αθ7, Ιγ1, Ιγ7, πιόνια ε2, ζ3. <b>Μαύρα:</b> Ρζ4, Πε8, Πζ8, Αδ8, Αη8, πιόνια γ4, γ5.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Πθ1</b>. Μια ήσυχη κίνηση που δεν απειλεί τίποτα. Τα μαύρα όμως είναι σε τσούγκτσβανγκ: έχουν 19 νόμιμες κινήσεις και η καθεμία επιτρέπει ματ.</p>
<p>1…Α×θ7, Πζ7 ή Πε6 2.Ιδ5#<br/>
1…Αζ7 ή Αζ6 2.Βζ5# · 1…Πζ5 2.Β×ζ5#<br/>
1…Αε6 ή Αε7 2.ε3# · 1…Αδ5 2.Ι×δ5#<br/>
1…Πζ6, Πε7 ή Α×γ7 2.Πθ4#<br/>
1…Αθ4 2.Π×θ4# · 1…Αη5 2.Βθ2#<br/>
1…Πε5 2.Βη4# · 1…Πε4 2.ζ×ε4#<br/>
1…Πε3 2.Αθ2# · 1…Π×ε2+ 2.Ι×ε2#<br/>
1…γ3 2.Ιδ3#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 3brrb1/2N4B/8/2p4Q/2p2k2/5P2/4P1KR/2N2RB1 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Rh1, no mate in 1; 19 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2024/11/06/black-and-white-291/ : «Thomas Taverner published this remarkable problem in the Dubuque Chess Journal in 1889 … 1. Rh1! … he has 19 legal moves».

## 30 — Ματ σε 2 κινήσεις
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρα5, Πα6, Πγ8, Αε4, πιόνι β5. Μαύρα: Ρα8, Πβ8, πιόνια α7, β7"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρα5, Πα6, Πγ8, Αε4, πιόνι β5. <b>Μαύρα:</b> Ρα8, Πβ8, πιόνια α7, β7.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Παγ6</b>. Θυσία πύργου χωρίς απειλή. Τα μαύρα είναι σε τσούγκτσβανγκ: έχουν τέσσερις νόμιμες κινήσεις και καθεμία επιτρέπει ματ.</p>
<p>1…β×γ6 2.Α×γ6#<br/>
1…β6+ 2.Π×β6#<br/>
1…α6 2.Π×α6#<br/>
1…Π×γ8 2.Π×γ8#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN krR5/pp6/R7/KP6/4B3/8/8/8 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Rac6, no mate in 1; 4 black replies, every line of the answer replayed to checkmate by sk2B_gen.py.

## 33 — Ματ σε 2 κινήσεις του J. Paul Taylor (Elementary Chess Problems, 1880)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρε7, Βα5, Αδ3, Ιγ5, πιόνια δ2, θ3, θ4. Μαύρα: Ρε5, πιόνι δ5"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
J. Paul Taylor
```
NEW:
```
J. Paul Taylor, Elementary Chess Problems, 1880
```
Evidence: https://www.futilitycloset.com/2022/04/29/black-and-white-282/ : «By J. Paul Taylor … 1. Be4! … From Elementary Chess Problems, 1880». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρε7, Βα5, Αδ3, Ιγ5, πιόνια δ2, θ3, θ4. <b>Μαύρα:</b> Ρε5, πιόνι δ5.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Αε4</b>. Θυσία αξιωματικού χωρίς απειλή· τα μαύρα είναι σε τσούγκτσβανγκ.</p>
<p>1…δ×ε4 2.Ιε6#<br/>
1…Ρδ4 2.Βγ3#<br/>
1…Ρζ4 ή δ4 2.Βγ7#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/4K3/8/Q1Npk3/7P/3B3P/3P4/8 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Be4, no mate in 1; 4 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2022/04/29/black-and-white-282/ : «By J. Paul Taylor … 1. Be4! … From Elementary Chess Problems, 1880».

## 34 — Ματ σε 2 κινήσεις του Frank Healey
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρδ7, Βε1, Ιδ6, πιόνι γ3. Μαύρα: Ρδ5, Ιη5, Ιθ6, πιόνια ζ4, γ5"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Frank Healey
```
NEW:
```
Frank Healey, A Collection of Two Hundred Chess Problems, 1866
```
Evidence: https://www.futilitycloset.com/2020/03/26/black-and-white-251/ : «By Frank Healey … 1. Qa1! … From A Collection of Two Hundred Chess Problems, 1866». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρδ7, Βε1, Ιδ6, πιόνι γ3. <b>Μαύρα:</b> Ρδ5, Ιη5, Ιθ6, πιόνια ζ4, γ5.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Βα1</b>. Η βασίλισσα πάει στη γωνία και απειλεί γ4#: το πιόνι ανοίγει τότε τη διαγώνιο α1–θ8. Μόνο μία άμυνα αποτρέπει την απειλή.</p>
<p>1…γ4 2.Βα5#<br/>
Σε κάθε άλλη κίνηση 2.γ4#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/3K4/3N3n/2pk2n1/5p2/2P5/8/4Q3 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Qa1, no mate in 1; 13 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2020/03/26/black-and-white-251/ : «By Frank Healey … 1. Qa1! … From A Collection of Two Hundred Chess Problems, 1866».

## 35 — Ματ σε 2 κινήσεις του Rudolf L’Hermet
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ2, Βη6, Πε4, Ιδ7, πιόνι η4. Μαύρα: Ρδ5, Ιη7, πιόνι γ7"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
κάνουν μαρτ σε 2
```
NEW:
```
κάνουν ματ σε 2
```
Evidence: Typo.

OLD:
```
Rudolf L’Hermet
```
NEW:
```
Rudolf L’Hermet, από το βιβλίο του B. G. Laws «The Two-Move Chess Problem» (1890)
```
Evidence: https://www.futilitycloset.com/2018/10/11/black-and-white-226/ : «By Rudolf L’Hermet … 1. Qa6! … From Benjamin Glover Laws, The Two-Move Chess Problem, 1890». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρζ2, Βη6, Πε4, Ιδ7, πιόνι η4. <b>Μαύρα:</b> Ρδ5, Ιη7, πιόνι γ7.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Βα6</b>. Η βασίλισσα αφήνει τον πύργο απροστάτευτο. Τα μαύρα είναι σε τσούγκτσβανγκ και έχουν πέντε ειδών απαντήσεις.</p>
<p>1…Ιε8, Ιθ5 ή Ιζ5 2.Βε6#<br/>
1…Ιε6 2.Β×ε6#<br/>
1…Ρ×ε4 2.Βγ4#<br/>
1…γ6 2.Βδ3#<br/>
1…γ5 2.Ιζ6#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/2pN2n1/6Q1/3k4/4R1P1/8/5K2/8 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Qa6, no mate in 1; 7 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2018/10/11/black-and-white-226/ : «By Rudolf L’Hermet … 1. Qa6! … From Benjamin Glover Laws, The Two-Move Chess Problem, 1890».

## 36 — Ματ σε 2 κινήσεις του Eugene Neuhaus Jr. (American Chess Bulletin, 1940)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρδ4, Βα2, Αθ5, Ιβ3. Μαύρα: Ργ2, πιόνι β2"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Eugene Neuhaus Jr. White
```
NEW:
```
Eugene Neuhaus Jr., American Chess Bulletin, Σεπτέμβριος–Οκτώβριος 1940
```
Evidence: https://www.futilitycloset.com/2018/07/12/black-and-white-222/ : «By Eugene Neuhaus Jr. White to mate in two moves … 1. Qa5! … From American Chess Bulletin, September-October 1940 (the word «White» belongs to the next sentence, not to the name)». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρδ4, Βα2, Αθ5, Ιβ3. <b>Μαύρα:</b> Ργ2, πιόνι β2.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Βα5</b>. Η βασίλισσα αφήνει ακάλυπτο τον ίππο. Το μαύρο πιόνι προάγεται και το ματ εξαρτάται από το νέο κομμάτι: ο ίππος στο β1 φυλάει το γ3, οπότε χρειάζεται άλλο ματ.</p>
<p>1…Ρ×β3 2.Αδ1#<br/>
1…Ρβ1 2.Αη6#<br/>
1…β1=Β, β1=Π ή β1=Α 2.Βγ3#<br/>
1…β1=Ι 2.Βα2#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/8/8/7B/3K4/1N6/Qpk5/8 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Qa5, no mate in 1; 6 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2018/07/12/black-and-white-222/ : «By Eugene Neuhaus Jr. White to mate in two moves … 1. Qa5! … From American Chess Bulletin, September-October 1940 (the word «White» belongs to the next sentence, not to the name)».

## 37 — Ματ σε 2 κινήσεις του Hermann von Gottschall
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρβ6, Βθ7, Πγ2, Αη2, Ιε3, πιόνι θ2. Μαύρα: Ρη1"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Hermann Von Gottschall
```
NEW:
```
Hermann von Gottschall
```
Evidence: https://www.futilitycloset.com/2017/04/24/black-and-white-201/ : «By Hermann Von Gottschall … 1. Bh1! Kxh1 2. Rc1#». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρβ6, Βθ7, Πγ2, Αη2, Ιε3, πιόνι θ2. <b>Μαύρα:</b> Ρη1.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Αθ1</b>. Ο αξιωματικός πάει στη γωνία και προσφέρεται για θυσία. Τα μαύρα έχουν μία μόνο νόμιμη κίνηση.</p>
<p>1…Ρ×θ1 2.Πγ1#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/7Q/1K6/8/8/4N3/2R3BP/6k1 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Bh1, no mate in 1; 1 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2017/04/24/black-and-white-201/ : «By Hermann Von Gottschall … 1. Bh1! Kxh1 2. Rc1#».

## 38 — Ματ σε 2 κινήσεις του Hans Georg Matthäus
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ1, Πζ2, Ιδ3. Μαύρα: Ρθ1, Αθ8, πιόνι θ2"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρζ1, Πζ2, Ιδ3. <b>Μαύρα:</b> Ρθ1, Αθ8, πιόνι θ2.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Πζ6</b>. Η απειλή είναι Ιζ2#. Σε οποιοδήποτε άλλο τετράγωνο της στήλης ζ ο πύργος επιτρέπει 1…Αδ4, που φυλάει το ζ2. Στο ζ6 κλείνει τη διαγώνιο του αξιωματικού.</p>
<p>1…Α×ζ6 ή Αη7 2.Ιζ2#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 7b/8/8/8/8/3N4/5R1p/5K1k w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Rf6, no mate in 1; 2 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2017/06/06/black-and-white-203/ : «By Hans Georg Matthäus … moving the rook out of the way gives Black time to play 1. … Bd4 … The answer is 1. Rf6».

## 39 — Ματ σε 2 κινήσεις του Carl Bilfinger
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ1, Βζ8, Πδ8, Αη1, πιόνι β3. Μαύρα: Ρε4, πιόνι ε5"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ργ1, Βζ8, Πδ8, Αη1, πιόνι β3. <b>Μαύρα:</b> Ρε4, πιόνι ε5.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Πδ3</b>. Θυσία πύργου. Η απειλή είναι Βζ3# και τα μαύρα έχουν μία μόνο νόμιμη κίνηση.</p>
<p>1…Ρ×δ3 2.Βζ3#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 3R1Q2/8/8/4p3/4k3/1P6/8/2K3B1 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Rd3, no mate in 1; 1 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2018/03/06/black-and-white-216/ : «By Carl Bilfinger … 1. Rd3! The king is forced to take the rook, and 2. Qf3 is mate».

## 40 — Ματ σε 2 κινήσεις του Samuel Reshevsky (1920)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ργ2, Ββ7, Αα7. Μαύρα: Ρβ4, πιόνι β5"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Sammy Reshevsky
```
NEW:
```
Samuel (Sammy) Reshevsky, American Chess Bulletin, 1920
```
Evidence: https://www.futilitycloset.com/2018/05/31/black-and-white-220/ : «A sneaky puzzle by grandmaster Sammy Reshevsky … 1. Qa8! … From the American Chess Bulletin, 1920». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ργ2, Ββ7, Αα7. <b>Μαύρα:</b> Ρβ4, πιόνι β5.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Βα8</b>. Η βασίλισσα κρύβεται στη γωνία, πίσω από τον αξιωματικό. Όταν εκείνος φύγει από τη στήλη α, αποκαλύπτεται το σαχ της. Τα μαύρα μπορούν να παίξουν μόνο τον βασιλιά.</p>
<p>1…Ρα5, Ρα4 ή Ρα3 2.Αγ5#<br/>
1…Ργ4 2.Βε4#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/BQ6/8/1p6/1k6/8/2K5/8 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Qa8, no mate in 1; 4 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2018/05/31/black-and-white-220/ : «A sneaky puzzle by grandmaster Sammy Reshevsky … 1. Qa8! … From the American Chess Bulletin, 1920».

## 41 — Ματ σε 2 κινήσεις του Paul Helweg Mikkelsen (Skakbladet, 1912)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρθ4, Πδ4, Πζ4, Αε1, Αβ7, Ια4, πιόνι β3. Μαύρα: Ρε5, πιόνια ε2, ε3, ε6"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Paul Helweg Mikkelsen
```
NEW:
```
Paul Helweg Mikkelsen, Skakbladet, Ιούλιος 1912
```
Evidence: https://www.futilitycloset.com/2016/05/02/42772/ : «By Paul Helweg Mikkelsen … 1. Be4! and the dark-squared bishop will mate. From Skakbladet, July 1912». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρθ4, Πδ4, Πζ4, Αε1, Αβ7, Ια4, πιόνι β3. <b>Μαύρα:</b> Ρε5, πιόνια ε2, ε3, ε6.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Αε4</b>. Ο αξιωματικός μπαίνει δίπλα στον βασιλιά και τα μαύρα πρέπει να πάρουν έναν από τους δύο πύργους. Και στις δύο περιπτώσεις κάνει ματ ο αξιωματικός του ε1.</p>
<p>1…Ρ×δ4 2.Αγ3#<br/>
1…Ρ×ζ4 2.Αη3#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/1B6/4p3/4k3/N2R1R1K/1P2p3/4p3/4B3 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Be4, no mate in 1; 2 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2016/05/02/42772/ : «By Paul Helweg Mikkelsen … 1. Be4! and the dark-squared bishop will mate. From Skakbladet, July 1912».

## 42 — Ματ σε 2 κινήσεις του J. Berger
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρβ5, Βγ2, Ιβ4, πιόνι ζ2. Μαύρα: Ρδ4, Ιβ2, πιόνια ε5, β6, β7"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
J. Berger
```
NEW:
```
J. Berger, από το βιβλίο του B. G. Laws «The Two-Move Chess Problem» (1890)
```
Evidence: https://www.futilitycloset.com/2017/02/28/black-and-white-198/ : «By J. Berger … 1. Qc8! and the queen will mate. From Benjamin Glover Laws, The Two-Move Chess Problem, 1890». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρβ5, Βγ2, Ιβ4, πιόνι ζ2. <b>Μαύρα:</b> Ρδ4, Ιβ2, πιόνια ε5, β6, β7.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Βγ8</b>. Ήσυχη κίνηση της βασίλισσας· τα μαύρα είναι σε τσούγκτσβανγκ.</p>
<p>1…Ρε4 2.Βη4#<br/>
1…Ιγ4 2.Β×γ4#<br/>
1…Ια4, Ιδ3 ή Ιδ1 2.Βγ4#<br/>
1…ε4 2.Βθ8#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/1p6/1p6/1K2p3/1N1k4/8/1nQ2P2/8 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Qc8, no mate in 1; 6 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2017/02/28/black-and-white-198/ : «By J. Berger … 1. Qc8! and the queen will mate. From Benjamin Glover Laws, The Two-Move Chess Problem, 1890».

## 44 — Ματ σε 2 κινήσεις του Arthur William Daniel
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρθ6, Πδ6, Αη2, Ιδ7. Μαύρα: Ρα8, Ββ7, πιόνι α7"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Άρθουρ Γουίλιαμ Ντάνιελ
```
NEW:
```
Arthur William Daniel, The British Chess Magazine, 1906
```
Evidence: https://www.futilitycloset.com/2015/11/23/black-and-white-183/ : «By Arthur William Daniel … Only 1. Rc6! leads reliably to mate. From The British Chess Magazine, 1906». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρθ6, Πδ6, Αη2, Ιδ7. <b>Μαύρα:</b> Ρα8, Ββ7, πιόνι α7.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Πγ6</b>. Θυσία πύργου με απειλή Πγ8#. Ο πύργος κλείνει τη διαγώνιο α8–η2 και η μαύρη βασίλισσα ελευθερώνεται από το κάρφωμα, αλλά καμία άμυνα δεν αρκεί.</p>
<p>1…Β×γ6+ 2.Α×γ6#<br/>
1…Βγ8 2.Π×γ8#<br/>
1…Βγ7 2.Π×γ7#<br/>
1…Ββ6 2.Π×β6#<br/>
1…Βα6 ή α6 2.Π×α6#<br/>
1…α5 2.Πα6#<br/>
Σε κάθε άλλη κίνηση 2.Πγ8#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN k7/pq1N4/3R3K/8/8/8/6B1/8 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Rc6, no mate in 1; 14 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2015/11/23/black-and-white-183/ : «By Arthur William Daniel … Only 1. Rc6! leads reliably to mate. From The British Chess Magazine, 1906».

## 45 — Ματ σε 2 κινήσεις του Henri Weenink (Good Companion, 1919)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρδ7, Βθ4, Ιε7, πιόνι δ3. Μαύρα: Ρε5, πιόνι γ5"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Henri Gerard Marie Weenink
```
NEW:
```
Henri Gerard Marie Weenink, Good Companion, Απρίλιος 1919
```
Evidence: https://www.futilitycloset.com/2016/02/11/black-and-white-187/ : «Henri Gerard Marie Weenink … 1. Nd5! (threatening 2. Qe4#) Kf5 2.Qh5# From Good Companion, April 1919». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρδ7, Βθ4, Ιε7, πιόνι δ3. <b>Μαύρα:</b> Ρε5, πιόνι γ5.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Ιδ5</b>. Θυσία ίππου. Η απειλή είναι Βε4#.</p>
<p>1…Ρ×δ5 ή γ4 2.Βε4#<br/>
1…Ρζ5 2.Βθ5#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/3KN3/8/2p1k3/7Q/3P4/8/8 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Nd5, no mate in 1; 3 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2016/02/11/black-and-white-187/ : «Henri Gerard Marie Weenink … 1. Nd5! (threatening 2. Qe4#) Kf5 2.Qh5# From Good Companion, April 1919».

## 46 — Ματ σε 2 κινήσεις του Berthold Weiß
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη6, Βθ1, Αε4. Μαύρα: Ρα7, Βη3, πιόνια β5, η5, β6, ε6"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Berthold Weiß
```
NEW:
```
Berthold Weiß, The Good Companion, 1917
```
Evidence: https://www.futilitycloset.com/2017/02/03/black-and-white-197/ : «By Berthold Weiß … 1. Qh8!, threatening 2. Qa8#. If 1. … Qb8 then 2. Qa1#! From The Good Companion, 1917». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρη6, Βθ1, Αε4. <b>Μαύρα:</b> Ρα7, Βη3, πιόνια β5, η5, β6, ε6.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Βθ8</b>. Η βασίλισσα πηγαίνει από τη μία γωνία στην άλλη και απειλεί Βα8#. Μία μόνο κίνηση αποτρέπει την απειλή, και τότε το ματ έρχεται από την τέταρτη γωνία.</p>
<p>1…Ββ8 2.Βα1#<br/>
Σε κάθε άλλη κίνηση 2.Βα8#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/k7/1p2p1K1/1p4p1/4B3/6q1/8/7Q w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Qh8, no mate in 1; 23 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2017/02/03/black-and-white-197/ : «By Berthold Weiß … 1. Qh8!, threatening 2. Qa8#. If 1. … Qb8 then 2. Qa1#! From The Good Companion, 1917».

## 47 — Ματ σε 2 κινήσεις
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρβ2, Βζ2, Αβ7. Μαύρα: Ρθ1, Βη2, Πθ2"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρβ2, Βζ2, Αβ7. <b>Μαύρα:</b> Ρθ1, Βη2, Πθ2.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Ρα1</b>. Ο λευκός βασιλιάς πηγαίνει στο μοναδικό τετράγωνο όπου τα μαύρα δεν μπορούν να του δώσουν σαχ. Η μαύρη βασίλισσα είναι καρφωμένη στη διαγώνιο β7–θ1 και δεν μπορεί να πάρει τη λευκή. Η απειλή είναι Βζ1# ή Βε1#.</p>
<p>1…Πθ8, Πθ7, Πθ6, Πθ5, Πθ4 ή Πθ3 2.Β×η2#<br/>
1…Βζ3, Βε4, Βδ5, Βγ6 ή Β×β7 2.Βζ1#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/1B6/8/8/8/8/1K3Qqr/7k w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Ka1, no mate in 1; 11 black replies, every line of the answer replayed to checkmate by sk2B_gen.py.

## 48 — Ματ σε 2 κινήσεις
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρδ8, Ββ1, Πα2, Πβ2. Μαύρα: Ρβ8, Πα7, Πβ7"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρδ8, Ββ1, Πα2, Πβ2. <b>Μαύρα:</b> Ρβ8, Πα7, Πβ7.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Βθ7</b>. Η βασίλισσα πιέζει τους δύο μαύρους πύργους από το πλάι, στην έβδομη γραμμή. Τα μαύρα είναι σε τσούγκτσβανγκ: μόλις ο ένας πύργος φύγει, η βασίλισσα παίρνει τον άλλον.</p>
<p>1…Πα6, Πα5, Πα4, Πα3, Π×α2 ή Ρα8 2.Β×β7#<br/>
1…Πβ6, Πβ5, Πβ4, Πβ3 ή Π×β2 2.Β×α7#<br/>
1…Πα8 2.Β×β7# ή Π×β7# ή Βγ7# ή Βθ2#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 1k1K4/rr6/8/8/8/8/RR6/1Q6 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Qh7, no mate in 1; 12 black replies, every line of the answer replayed to checkmate by sk2B_gen.py.

## 49 — Ματ σε 2 κινήσεις από θέση παρτίδας
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρε1, Βδ2, Πα1, Πθ1, Αθ4, πιόνια β2, γ2, η2, δ3, β4, ε4, η4, ζ5. Μαύρα: Ρη7, Βδ8, Πα8, Πη8, Αα7, Αγ8, πιόνια β5, ε5, α6, γ6, δ6, ζ6, ζ7"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρε1, Βδ2, Πα1, Πθ1, Αθ4, πιόνια β2, γ2, η2, δ3, β4, ε4, η4, ζ5. <b>Μαύρα:</b> Ρη7, Βδ8, Πα8, Πη8, Αα7, Αγ8, πιόνια β5, ε5, α6, γ6, δ6, ζ6, ζ7.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Βθ6+</b>. Θυσία βασίλισσας με σαχ. Ο μαύρος βασιλιάς πρέπει να την πάρει και βγαίνει στη στήλη θ. Μετά ο αξιωματικός φεύγει από τη στήλη και ο πύργος του θ1 δίνει αποκαλυπτόμενο σαχ.</p>
<p>1…Ρ×θ6 2.Α×ζ6#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN r1bq2r1/b4pk1/p1pp1p2/1p2pP2/1P2P1PB/3P4/1PPQ2P1/R3K2R w KQ - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Qh6+, no mate in 1; 1 black replies, every line of the answer replayed to checkmate by sk2B_gen.py.

## 50 — Ματ σε 2 κινήσεις του H. F. L. Meyer
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρη1, Αα6, Ιε6, πιόνια θ2, ζ3. Μαύρα: Ρθ3, Πη4, Πζ5, πιόνια η2, θ4"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Heinrich Friedrich Ludwig Meyer
```
NEW:
```
Heinrich Friedrich Ludwig Meyer, Boy’s Own Paper, 1908
```
Evidence: https://www.futilitycloset.com/2016/07/18/black-white-189-5/ : «By Heinrich Friedrich Ludwig Meyer … 1. Bc8! half-pins both black rooks. Now Black has his choice of 23 different rook moves … From the Boy’s Own Paper, 1908». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρη1, Αα6, Ιε6, πιόνια θ2, ζ3. <b>Μαύρα:</b> Ρθ3, Πη4, Πζ5, πιόνια η2, θ4.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Αγ8</b>. Ο αξιωματικός ημικαρφώνει τους δύο μαύρους πύργους: μόλις κινηθεί ο ένας, ο άλλος μένει καρφωμένος. Τα μαύρα έχουν 23 κινήσεις πύργων και όλες επιτρέπουν ματ με τον ίππο.</p>
<p>1…Πζ8, Πζ7, Πζ6, Π×ζ3, Πε4, Πδ4, Πγ4, Πβ4 ή Πα4 2.Ιη5#<br/>
1…Πη8, Πη7, Πη6, Πη3, Πθ5, Πε5, Πδ5, Πγ5, Πβ5 ή Πα5 2.Ιζ4#<br/>
1…Πζη5 ή Πηη5 2.Ι×η5# ή Ιζ4#<br/>
1…Πζζ4 ή Πηζ4 2.Ι×ζ4# ή Ιη5#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/8/B3N3/5r2/6rp/5P1k/6pP/6K1 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Bc8, no mate in 1; 23 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2016/07/18/black-white-189-5/ : «By Heinrich Friedrich Ludwig Meyer … 1. Bc8! half-pins both black rooks. Now Black has his choice of 23 different rook moves … From the Boy’s Own Paper, 1908».

## 51 — Ματ σε 2 κινήσεις του Octave H. Chatillon
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρε2, Βε3, Ιδ5, Ιζ5, πιόνια ε4, ε5. Μαύρα: Ρε6, πιόνια δ6, ζ6"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Octave H. Chatillon
```
NEW:
```
Octave H. Chatillon, La Presse, 1895
```
Evidence: https://www.futilitycloset.com/2018/01/24/black-and-white-214/ : «By Octave H. Chatillon … 1. Qa7! followed by 2. Qe7#. From La Presse, 1895». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρε2, Βε3, Ιδ5, Ιζ5, πιόνια ε4, ε5. <b>Μαύρα:</b> Ρε6, πιόνια δ6, ζ6.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Βα7</b>. Η βασίλισσα απειλεί Βε7#. Τα μαύρα έχουν τρεις νόμιμες κινήσεις και καμία δεν αποτρέπει την απειλή. Η θέση είναι συμμετρική ως προς τη στήλη ε, αλλά το συμμετρικό τετράγωνο του α7 θα έπεφτε έξω από τη σκακιέρα.</p>
<p>1…Ρ×ε5 ή δ×ε5 2.Βε7#<br/>
1…ζ×ε5 2.Βε7# ή Ιη7#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/8/3pkp2/3NPN2/4P3/4Q3/4K3/8 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Qa7, no mate in 1; 3 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2018/01/24/black-and-white-214/ : «By Octave H. Chatillon … 1. Qa7! followed by 2. Qe7#. From La Presse, 1895».

## 52 — Ματ σε 2 κινήσεις του Pierre Auguste d’Orville (1842)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρθ1, Βζ2, Πα5, Ιδ8, πιόνι γ3. Μαύρα: Ρε4"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Pierre Auguste D'Orville
```
NEW:
```
Pierre Auguste d’Orville, Problèmes d’échecs, 1842
```
Evidence: https://www.futilitycloset.com/2017/01/15/black-and-white-196/ : «By Pierre Auguste D’Orville … 1. Rd5! Kxd5 2. Qd4# From Problèmes d’Échecs, 1842». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρθ1, Βζ2, Πα5, Ιδ8, πιόνι γ3. <b>Μαύρα:</b> Ρε4.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Πδ5</b>. Θυσία πύργου. Τα μαύρα έχουν μία μόνο νόμιμη κίνηση.</p>
<p>1…Ρ×δ5 2.Βδ4#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 3N4/8/8/R7/4k3/2P5/5Q2/7K w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Rd5, no mate in 1; 1 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2017/01/15/black-and-white-196/ : «By Pierre Auguste D’Orville … 1. Rd5! Kxd5 2. Qd4# From Problèmes d’Échecs, 1842».

## 53 — Ματ σε 2 κινήσεις του Theophilus Thompson (Chess Problems, 1873)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρα4, Ββ1, Αθ1, Ιγ6. Μαύρα: Ργ5, πιόνι α5"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Theophilus Thompson
```
NEW:
```
Theophilus Thompson, Chess Problems, 1873
```
Evidence: https://www.futilitycloset.com/2018/02/14/black-and-white-215/ : «By Theophilus Thompson … 1. Qh7! and the queen will mate. From Chess Problems, 1873». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρα4, Ββ1, Αθ1, Ιγ6. <b>Μαύρα:</b> Ργ5, πιόνι α5.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Βθ7</b>. Η βασίλισσα ελέγχει από μακριά την έβδομη γραμμή και τη διαγώνιο β1–θ7. Τα μαύρα μπορούν να παίξουν μόνο τον βασιλιά.</p>
<p>1…Ρδ6 2.Βε7#<br/>
1…Ρβ6 2.Βα7#<br/>
1…Ργ4 2.Βγ2#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/8/2N5/p1k5/K7/8/8/1Q5B w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Qh7, no mate in 1; 3 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2018/02/14/black-and-white-215/ : «By Theophilus Thompson … 1. Qh7! and the queen will mate. From Chess Problems, 1873».

## 54 — Ματ σε 2 κινήσεις του Friedrich Köhnlein (Tägliche Rundschau, 1904)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρδ1, Βζ8, Πβ7, πιόνια δ2, θ2, θ3, η4. Μαύρα: Ρε4, πιόνια δ3, γ4, γ5, ε5, η5, ε6"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Friedrich Köhnlein
```
NEW:
```
Friedrich Köhnlein, Tägliche Rundschau, 1904
```
Evidence: https://www.futilitycloset.com/2018/01/03/black-and-white-213/ : «By Friedrich Köhnlein … 1. Qa8! and Black can’t evade the rook. From Tägliche Rundschau, 1904». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρδ1, Βζ8, Πβ7, πιόνια δ2, θ2, θ3, η4. <b>Μαύρα:</b> Ρε4, πιόνια δ3, γ4, γ5, ε5, η5, ε6.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Βα8</b>. Η βασίλισσα κρύβεται στη γωνία, πίσω από τον πύργο. Κάθε ματ δίνεται με κίνηση του πύργου, που ανοίγει συγχρόνως τη διαγώνιο α8–θ1 για τη βασίλισσα.</p>
<p>1…Ρδ5 ή Ρδ4 2.Πδ7#<br/>
1…Ρζ4 ή Ρζ3 2.Πζ7#<br/>
1…γ3 2.Πβ4#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 5Q2/1R6/4p3/2p1p1p1/2p1k1P1/3p3P/3P3P/3K4 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Qa8, no mate in 1; 5 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2018/01/03/black-and-white-213/ : «By Friedrich Köhnlein … 1. Qa8! and Black can’t evade the rook. From Tägliche Rundschau, 1904».

## 55 — Ματ σε 2 κινήσεις του Josef Kling (The Chess Euclid, 1849)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρθ5, Πδ4, Πζ6, Αγ3, πιόνι ζ7. Μαύρα: Ρε5, πιόνια δ5, ε6"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Josef Kling
```
NEW:
```
Josef Kling, The Chess Euclid, 1849
```
Evidence: https://www.futilitycloset.com/2017/12/17/black-and-white-212/ : «By Josef Kling … 1. f8=B! Kxf6 2. Rf4# From The Chess Euclid, 1849». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρθ5, Πδ4, Πζ6, Αγ3, πιόνι ζ7. <b>Μαύρα:</b> Ρε5, πιόνια δ5, ε6.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.ζ8=Α</b>. Προαγωγή σε αξιωματικό. Αν το πιόνι γινόταν βασίλισσα, τα μαύρα δεν θα είχαν νόμιμη κίνηση και η παρτίδα θα έληγε ισόπαλη με πατ. Τώρα έχουν ακριβώς μία.</p>
<p>1…Ρ×ζ6 2.Πζ4#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/5P2/4pR2/3pk2K/3R4/2B5/8/8 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key f8=B, no mate in 1; 1 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2017/12/17/black-and-white-212/ : «By Josef Kling … 1. f8=B! Kxf6 2. Rf4# From The Chess Euclid, 1849».

## 56 — Ματ σε 2 κινήσεις του Thomas Tarrant (Westminster Papers, 1877)
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρζ2, Πβ4, Ιδ4, Ιδ8, πιόνια ζ3, θ5. Μαύρα: Ρε5, πιόνια γ4, ζ4, ζ6"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
Thomas Tarrant
```
NEW:
```
Thomas Tarrant, Westminster Papers, 1877
```
Evidence: https://www.futilitycloset.com/2017/11/02/black-and-white-210/ : «By Thomas Tarrant … 1. Nf5! and 2. Rb5 will mate. From the Westminster Papers, 1877». Same diagram, same key.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρζ2, Πβ4, Ιδ4, Ιδ8, πιόνια ζ3, θ5. <b>Μαύρα:</b> Ρε5, πιόνια γ4, ζ4, ζ6.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Ιζ5</b>. Θυσία ίππου με απειλή Πβ5#. Τα μαύρα δεν έχουν κίνηση που να την αποτρέπει.</p>
<p>1…Ρ×ζ5, Ρδ5 ή γ3 2.Πβ5#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 3N4/8/5p2/4k2P/1RpN1p2/5P2/5K2/8 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Nf5, no mate in 1; 3 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2017/11/02/black-and-white-210/ : «By Thomas Tarrant … 1. Nf5! and 2. Rb5 will mate. From the Westminster Papers, 1877».

## 57 — Ματ σε 2 κινήσεις του Robert A. Lincoln
OLD:
```
alt="Ματ σε 2"
```
NEW:
```
alt="Σκακιέρα. Λευκά: Ρβ6, Βα7, Πβ3, πιόνια α2, δ4, γ7. Μαύρα: Ρα1"
```
Evidence: The diagram was read square by square; the alt text gives the position.

OLD:
```
</article>
```
NEW:
```
<p><b>Λευκά:</b> Ρβ6, Βα7, Πβ3, πιόνια α2, δ4, γ7. <b>Μαύρα:</b> Ρα1.</p>
<p>Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος. Οι στήλες α, β, γ, δ, ε, ζ, η, θ είναι οι a, b, c, d, e, f, g, h του διαγράμματος.</p>
<details><summary>Απάντηση</summary>
<p>Η πρώτη κίνηση είναι <b>1.Ρα5</b>. Ο βασιλιάς μπαίνει μπροστά στη δική του βασίλισσα, ώστε το πιόνι στο α2 να μείνει ακάλυπτο. Στην επόμενη κίνηση φεύγει από τη στήλη α και το σαχ της βασίλισσας αποκαλύπτεται.</p>
<p>1…Ρ×α2 2.Ρβ4#</p>
<p>+ σημαίνει σαχ, # ματ, × παίρνει κομμάτι.</p>
</details>
</article>
```
Evidence: FEN 8/Q1P5/1K6/8/3P4/1R6/P7/k7 w - - 0 1 . Full search (python-chess, mate.py logic, sk2B_solve.py): exactly one key Ka5, no mate in 1; 1 black replies, every line of the answer replayed to checkmate by sk2B_gen.py. Published solution agrees: https://www.futilitycloset.com/2017/09/21/black-and-white-208/ : «By Robert A. Lincoln … 1. Ka5! Kxa2 2. Kb4#».

## TITLE 29: Ματ σε 2 κινήσεις του Thomas Taverner (Dubuque Chess Journal, 1889)
## TITLE 30: Ματ σε 2 κινήσεις: Δύο λευκοί πύργοι απέναντι στον βασιλιά του α8
## TITLE 33: Ματ σε 2 κινήσεις του J. Paul Taylor (Elementary Chess Problems, 1880)
## TITLE 34: Ματ σε 2 κινήσεις του Frank Healey: Βασίλισσα απέναντι σε δύο ίππους (1866)
## TITLE 35: Ματ σε 2 κινήσεις του Rudolf L’Hermet: Μαύρος βασιλιάς στο δ5
## TITLE 36: Ματ σε 2 κινήσεις του Eugene Neuhaus Jr. (American Chess Bulletin, 1940)
## TITLE 37: Ματ σε 2 κινήσεις του Hermann von Gottschall: Μαύρος βασιλιάς μόνος στο η1
## TITLE 38: Ματ σε 2 κινήσεις του Hans Georg Matthäus: Πύργος και ίππος εναντίον αξιωματικού
## TITLE 39: Ματ σε 2 κινήσεις του Carl Bilfinger: Μαύρος βασιλιάς στο ε4 και ένα πιόνι
## TITLE 40: Ματ σε 2 κινήσεις του Samuel Reshevsky (1920): Πέντε κομμάτια στη σκακιέρα
## TITLE 41: Ματ σε 2 κινήσεις του Paul Helweg Mikkelsen (Skakbladet, 1912)
## TITLE 42: Ματ σε 2 κινήσεις του J. Berger: Μαύρος βασιλιάς στο δ4 και ίππος στο β2
## TITLE 44: Ματ σε 2 κινήσεις του Arthur William Daniel: Καρφωμένη βασίλισσα στο β7 (1906)
## TITLE 45: Ματ σε 2 κινήσεις του Henri Weenink (Good Companion, 1919)
## TITLE 46: Ματ σε 2 κινήσεις του Berthold Weiß: Βασίλισσα εναντίον βασίλισσας (1917)
## TITLE 47: Ματ σε 2 κινήσεις: Καρφωμένη μαύρη βασίλισσα στο η2, μαύρος βασιλιάς στο θ1
## TITLE 48: Ματ σε 2 κινήσεις: Βασίλισσα και δύο πύργοι εναντίον δύο πύργων
## TITLE 49: Ματ σε 2 κινήσεις από θέση παρτίδας: Λευκή βασίλισσα στο δ2, αξιωματικός στο θ4
## TITLE 50: Ματ σε 2 κινήσεις του H. F. L. Meyer: Δύο μαύροι πύργοι και ένας ίππος (1908)
## TITLE 51: Ματ σε 2 κινήσεις του Octave H. Chatillon: Δύο ίπποι στα δ5 και ζ5 (1895)
## TITLE 52: Ματ σε 2 κινήσεις του Pierre Auguste d’Orville (1842): Μαύρος βασιλιάς στο ε4
## TITLE 53: Ματ σε 2 κινήσεις του Theophilus Thompson (Chess Problems, 1873)
## TITLE 54: Ματ σε 2 κινήσεις του Friedrich Köhnlein (Tägliche Rundschau, 1904)
## TITLE 55: Ματ σε 2 κινήσεις του Josef Kling (The Chess Euclid, 1849)
## TITLE 56: Ματ σε 2 κινήσεις του Thomas Tarrant (Westminster Papers, 1877)
## TITLE 57: Ματ σε 2 κινήσεις του Robert A. Lincoln: Μαύρος βασιλιάς μόνος στο α1

## UNVERIFIED
- #30, #47, #48, #49: the posts give no composer or source and none was found (WebSearch for the positions of #30, #47 and #49; #48 not searched on the web; the 200+ «mate in two» posts of futilitycloset.com; YACPDB answered «server error» to position queries, see sk2B_y2.out). Nothing is claimed in the text. #30, #47 and #48 are sound (one key each); #49 looks like a position from a game.

## NOTES
- All 29 positions: legal, mate in 2, exactly one key, no mate in 1 (sk2B_solve.py, output reproducible). The reading of the 25 diagrams in the same drawing style was also checked by image comparison of the squares (sk2B_nn.py: 1600 squares, 3 mismatches, the two single black queens and a square of the pale picture #41, all three looked at again and right).
- Sources and years come from futilitycloset.com, a secondary source, whose diagrams and keys agree with ours; the original journals were not seen.
- #36: «Eugene Neuhaus Jr. White» was a copying fault («White to mate in two moves» follows the name in the source).
- #44: the composer's name was in Greek letters; written in the original, as in the other posts.


## DESC
- 29: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Thomas Taverner από το Dubuque Chess Journal του 1889, με δεκαεπτά κομμάτια στη σκακιέρα.
- 30: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Έχουν δύο πύργους, αξιωματικό και πιόνι απέναντι σε πύργο και δύο πιόνια, με τον μαύρο βασιλιά στο α8.
- 33: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του J. Paul Taylor: βασίλισσα, αξιωματικός, ίππος και τρία πιόνια απέναντι σε βασιλιά και ένα πιόνι.
- 34: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Frank Healey: βασίλισσα, ίππος και πιόνι απέναντι σε δύο μαύρους ίππους και δύο πιόνια.
- 35: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Rudolf L’Hermet: βασίλισσα, πύργος, ίππος και πιόνι απέναντι σε ίππο και πιόνι.
- 36: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Eugene Neuhaus Jr. με μόλις έξι κομμάτια, ανάμεσά τους ένα μαύρο πιόνι έτοιμο να προαχθεί.
- 37: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Hermann von Gottschall, όπου τα μαύρα έχουν μόνο τον βασιλιά τους.
- 38: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Hans Georg Matthäus με έξι κομμάτια: πύργος και ίππος απέναντι σε αξιωματικό και πιόνι.
- 39: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Carl Bilfinger: βασίλισσα, πύργος, αξιωματικός και πιόνι απέναντι σε βασιλιά και πιόνι.
- 40: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του γκρανμέτρ Samuel Reshevsky με πέντε κομμάτια, δημοσιευμένο το 1920.
- 41: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Paul Helweg Mikkelsen με δύο πύργους και δύο αξιωματικούς γύρω από τον μαύρο βασιλιά.
- 42: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του J. Berger: βασίλισσα, ίππος και πιόνι απέναντι σε ίππο και τρία πιόνια.
- 44: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Arthur William Daniel (1906): πύργος, αξιωματικός και ίππος απέναντι σε μαύρη βασίλισσα.
- 45: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Henri Gerard Marie Weenink με έξι κομμάτια: βασίλισσα, ίππος και πιόνι απέναντι σε ένα πιόνι.
- 46: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Berthold Weiß (1917): βασίλισσα και αξιωματικός απέναντι σε βασίλισσα και τέσσερα πιόνια.
- 47: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Έχουν βασίλισσα και αξιωματικό απέναντι σε βασίλισσα και πύργο, με τον μαύρο βασιλιά στη γωνία θ1.
- 48: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Έχουν βασίλισσα και δύο πύργους απέναντι σε δύο μαύρους πύργους στα α7 και β7, με τον βασιλιά στο β8.
- 49: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις, σε θέση παρτίδας με 26 κομμάτια: ο λευκός βασιλιάς είναι ακόμη στο ε1 και ο μαύρος στο η7.
- 50: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Heinrich Friedrich Ludwig Meyer (1908): αξιωματικός και ίππος απέναντι σε δύο πύργους.
- 51: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Octave H. Chatillon (La Presse, 1895): βασίλισσα και δύο ίπποι σε συμμετρική θέση.
- 52: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Pierre Auguste d’Orville από το 1842, όπου τα μαύρα έχουν μόνο τον βασιλιά τους.
- 53: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Theophilus Thompson με έξι κομμάτια: βασίλισσα, αξιωματικός και ίππος απέναντι σε ένα πιόνι.
- 54: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Friedrich Köhnlein (1904): βασίλισσα, πύργος και τέσσερα πιόνια απέναντι σε έξι πιόνια.
- 55: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Josef Kling (1849): δύο πύργοι, αξιωματικός και πιόνι στο ζ7 απέναντι σε δύο πιόνια.
- 56: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Thomas Tarrant (1877): πύργος, δύο ίπποι και δύο πιόνια απέναντι σε τρία πιόνια.
- 57: Παίζουν τα λευκά και κάνουν ματ σε 2 κινήσεις. Πρόβλημα του Robert A. Lincoln: βασίλισσα, πύργος και τρία πιόνια απέναντι στον μαύρο βασιλιά στη γωνία α1.
