# sk3 group B: posts 29–57

## DUP sk3#36 2826319559456139802 live 3841717763921135909
KEEP 3841717763921135909, DELETE sk3#36 2826319559456139802. #36 is only the Wikipedia animation of an open knight's tour (file «Knight's tour anim 2.gif») and an English link; the kept post has the same animation, the question, a hint and a full tour as answer. (sk1#11 4967405910941083119 «Knight's Tours» is a third post on the subject, 5×5 animation: group of sk1 decides.)

## DUP sk3#39 5229148993516960246 sk3#22 2304042456314803082
KEEP sk3#22 2304042456314803082, DELETE sk3#39 5229148993516960246. The same picture, square by square (White Kc1, Rb1, Na1, pawns b2, c2, d2; Black Ka2), and the same question; #39 has no text at all. The computed answer is in NOTES, for use in #22 (group A).

## DUP sk3#57 3148944381843965977 live 7185524708877165767
KEEP 7185524708877165767 «Ο αριθμός του Shannon 10¹²⁰: Πόσες διαφορετικές παρτίδες σκάκι υπάρχουν;», DELETE sk3#57 3148944381843965977. Same subject and question, nothing of its own; there is also the live post 7721230609720054640 with Shannon's own calculation. #57 has besides errors (a game of «40–80 κινήσεις ή 20–40 γύρους»; Shannon used about 40 moves of each side; «άνω προσέγγιση» although Wikipedia calls 10^120 a conservative lower bound; 35^80 ≈ 10^123.5 belongs to Allis, not to Shannon). sk3#58 (Kraitchik's calculation, group C) has its own angle and stays.

## 29 — δώδεκα ίπποι
OLD:
```
Ο ελάχιστος αριθμός ίππων (και οι θέσεις τους) που απαιτούνται για να καταλάβουν ή επιτεθούν σε κάθε τετράγωνο.
```
NEW:
```
Πόσοι ίπποι χρειάζονται το λιγότερο, ώστε κάθε τετράγωνο της σκακιέρας 8×8 είτε να έχει επάνω του ίππο είτε να απειλείται από έναν; Η εικόνα δείχνει μια διάταξη με τον μικρότερο δυνατό αριθμό.
```
Evidence: Διατύπωση· το παλιό κείμενο δεν ήταν πλήρης πρόταση.

OLD:
```
alt="Δώδεκα ίπποι"
```
NEW:
```
alt="Σκακιέρα 8×8 με δώδεκα μαύρους ίππους που ελέγχουν όλα τα τετράγωνα"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;"><b>Θέση των ίππων:</b> ζ7, β6, γ6, ε6, ζ6, γ5, ζ4, γ3, δ3, ζ3, η3, γ2.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Χρειάζονται $12$ ίπποι. Στη διάταξη της εικόνας οι $12$ ίπποι απειλούν $56$ τετράγωνα, ανάμεσά τους και τα $52$ άδεια. Μένουν οκτώ τετράγωνα που δεν απειλούνται, αλλά σε αυτά στέκονται ίπποι. Με $11$ ίππους δεν γίνεται· αυτό ελέγχεται με υπολογιστή.</p>
<p style="text-align: justify;">Αν ζητήσουμε να απειλούνται και τα τετράγωνα των ίππων, ο ελάχιστος αριθμός γίνεται $14$.</p>
</details>
</article>
```
Evidence: python (sk3B_basic.py, sk3B_x.py): covered 64, attacked 56, not attacked exactly the 8 knights f7 b6 c6 f6 c3 f3 g3 c2, no empty square uncovered. Integer programme (scipy milp, optimal): min 12; with «every square attacked» min 14. OEIS A006075 (https://oeis.org/A006075): 1,4,4,4,5,8,10,12 — a(8)=12, «How many knights are needed to occupy or attack every square of an n X n board?»

## 30 — Charge of the Light Brigade
OLD:
```
Εδώ είναι οι αρχικές θέσεις μιας μυστηριώδους παραλλαγής σκακιού που ονομάζεται <b><span style="color: #990000;">"Charge of the Light Brigade"</span></b>.
```
NEW:
```
Εδώ είναι η αρχική θέση μιας σκακιστικής παραλλαγής που ονομάζεται <b><span style="color: #990000;">«Charge of the Light Brigade»</span></b> («Η έφοδος της ελαφράς ταξιαρχίας»). Την περιγράφει ο H. G. Muller στον ιστότοπο The Chess Variant Pages. Ο Λευκός έχει τρεις βασίλισσες, ο Μαύρος επτά ίππους.
```
Evidence: https://www.chessvariants.com/rules/charge-of-the-light-brigade : «By H. G. Muller»; «Setup e1, e8 Kings; b1, d1, g1 Queens; a8-d8, f8-h8 Knights; a2-h2, a7-h7 Pawns». The picture agrees.

OLD:
```
alt="Charge of the Light Brigade"
```
NEW:
```
alt="Σκακιέρα με μαύρο βασιλιά και επτά μαύρους ίππους στην 8η γραμμή, λευκό βασιλιά και τρεις λευκές βασίλισσες στην 1η, και όλα τα πιόνια στη θέση τους"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;"><b>Λευκά:</b> Ρε1, Ββ1, Βδ1, Βη1 και τα οκτώ πιόνια στη 2η γραμμή. <b>Μαύρα:</b> Ρε8, Ια8, Ιβ8, Ιγ8, Ιδ8, Ιζ8, Ιη8, Ιθ8 και τα οκτώ πιόνια στην 7η γραμμή.</p>
<p style="text-align: justify;">Τα κομμάτια κινούνται όπως στο κανονικό σκάκι. Ροκέ δεν υπάρχει, αφού λείπουν οι πύργοι. Τα λευκά πιόνια προάγονται μόνο σε βασίλισσα και τα μαύρα μόνο σε ίππο.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Με τη συνηθισμένη βαθμολογία (βασίλισσα $9$, ίππος $3$) ο Λευκός υπερτερεί με $27$ έναντι $21$. Ο Muller όμως αναφέρει ότι στις δοκιμές οι τρεις βασίλισσες χάνουν τις περισσότερες φορές από τους επτά ίππους.</p>
<p style="text-align: justify;">Η εξήγησή του: μια βασίλισσα δεν μπορεί να σταθεί σε τετράγωνο που ελέγχει ένας ίππος, γιατί θα ανταλλασσόταν με κομμάτι πολύ μικρότερης αξίας. Με επτά ίππους στη σκακιέρα, οι βασίλισσες έχουν λίγα ασφαλή τετράγωνα. Η δύναμη ενός στρατού δεν είναι λοιπόν απλό άθροισμα των αξιών των κομματιών.</p>
</details>
</article>
```
Evidence: Same page: «the fact that 3 Queens lose to 7 Knights more often than not»; «White Pawns can only promote to Queen, black Pawns only to Knight»; «they can never move onto squares covered by the latter»; «the strength of an army cannot simply be calculated by adding the value of the individual pieces». 3·9 = 27, 7·3 = 21. See NOTES for my own engine test.

## 31 — ελάχιστες κινήσεις ίππου
OLD:
```
alt="Ελάχιστες κινήσεις"
```
NEW:
```
alt="Σκακιέρα 8×8 με ίππο στο δ5 και σε κάθε άλλο τετράγωνο έναν αριθμό από το 1 έως το 4"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
Τα ψηφία στη σκακιέρα υποδεικνύουν τον ελάχιστο αριθμό κινήσεων που απαιτούνται για να φτάσει αυτός ο ίππος σε ένα συγκεκριμένο τετράγωνο.
```
NEW:
```
Ο ίππος βρίσκεται στο δ5. Ο αριθμός σε κάθε τετράγωνο δείχνει τις λιγότερες κινήσεις με τις οποίες φτάνει εκεί ο ίππος.
```
Evidence: Διατύπωση· ίππος στο d5 στην εικόνα.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Πώς βρίσκονται οι αριθμοί: γράφουμε $1$ στα τετράγωνα όπου πηγαίνει ο ίππος με μία κίνηση. Από αυτά βρίσκουμε όσα φτάνει με δύο κινήσεις και γράφουμε $2$ στα κενά, και συνεχίζουμε έτσι μέχρι να γεμίσει η σκακιέρα.</p>
<p style="text-align: justify;">Με μία κίνηση φτάνει σε $8$ τετράγωνα, με δύο σε άλλα $26$, με τρεις σε άλλα $24$ και με τέσσερις στα τελευταία $5$, τα β3, β7, ζ3, ζ7 και θ1. Μαζί με το δ5 είναι $1+8+26+24+5=64$. Σε κάθε κίνηση ο ίππος αλλάζει χρώμα τετραγώνου, γι’ αυτό οι άρτιοι αριθμοί βρίσκονται σε τετράγωνα με το χρώμα του δ5 και οι περιττοί στα υπόλοιπα.</p>
</article>
```
Evidence: python breadth-first search from d5 (sk3B_basic.py): all 64 numbers of the picture agree; Counter({2: 26, 3: 24, 1: 8, 4: 5, 0: 1}), distance 4: b3 f3 h1 b7 f7.

## 32 — σκάκι τεσσάρων
OLD:
```
alt="Σκάκι τεσσάρων παικτών!"
```
NEW:
```
alt="Σταυροειδής σκακιέρα με τέσσερις πλήρεις στρατούς: μαύρο επάνω, λευκό κάτω, πορτοκαλί αριστερά, μπλε δεξιά"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
<div style="text-align: justify;"><a href="https://en.wikipedia.org/wiki/Four-player_chess">Four-player chess</a></div>
```
NEW:
```
<p style="text-align: justify;">Στο <a href="https://en.wikipedia.org/wiki/Four-player_chess">σκάκι τεσσάρων παικτών</a> η συνηθισμένη σκακιέρα 8×8 αποκτά σε κάθε πλευρά άλλες τρεις σειρές των $8$ τετραγώνων. Έτσι έχει $64+4\cdot 24=160$ τετράγωνα. Κάθε παίκτης ξεκινά με έναν πλήρη στρατό, $16$ κομμάτια, άρα στη σκακιέρα υπάρχουν στην αρχή $64$ κομμάτια.</p>
<p style="text-align: justify;">Παίζεται με δύο τρόπους: σε ζευγάρια, όπου συνήθως οι συμπαίκτες κάθονται απέναντι, ή όλοι εναντίον όλων. Οι κανόνες μοιάζουν με του κανονικού σκακιού, αλλά υπάρχουν αρκετές παραλλαγές. Η παλαιότερη γνωστή αναφορά στη νεότερη μορφή του παιχνιδιού είναι ένα φυλλάδιο από το Ντεσάου της Γερμανίας, του 1784. Το 1884 ο George Hope Lloyd-Verney ίδρυσε στο Λονδίνο λέσχη για το παιχνίδι αυτό.</p>
```
Evidence: https://en.wikipedia.org/wiki/Four-player_chess : «typically made of a standard 8×8 square, with 3 rows of 8 cells each extending from each side»; «teams, typically with the two partners across from each other … free-for-all»; «The earliest known mention of four-player chess in its modern form is a pamphlet from Dessau, Germany, in 1784»; «Four-Handed Chess Club, which was founded by George Hope Lloyd-Verney in 1884 in London». Counted in the picture: 160 cells, 4×16 men.

## 33 — Mastrovasilis – Marechal
OLD:
```
Μια από τις αθάνατες κινήσεις στο σκάκι.
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Η εικόνα δείχνει ήδη την πρώτη κίνηση, από το θ5 στο η6. Η βασίλισσα στέκεται εκεί όπου τη χτυπούν τρία μαύρα κομμάτια. Γιατί κανένα δεν σώζει τον βασιλιά;
```
Evidence: mate.py: Qg6+ the only key, mate in 2; the queen is attacked by f7, Ne7, Re6.

OLD:
```
alt="Με θαυμαστικό!"
```
NEW:
```
alt="Σκακιέρα με τη λευκή βασίλισσα στο η6 και βέλος από το θ5 στο η6"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
Mastrovasilis A. vs. Marechal A. (2011)
```
NEW:
```
Αθανάσιος Μαστροβασίλης – Andy Marechal, Capelle-la-Grande 2011
```
Evidence: Washington Times, 8 March 2011 (https://m.washingtontimes.com/news/2011/mar/8/theres-a-payoff-for-amazing-moves/; the page itself answers 403 to scripts, text read in the search index): «Greek GM Athanasios Mastrovasilis … at the end of his game against Belgian FM Andy Marechal at the recent Capelle-la-Grande Open in France», 35.Qg6+, «covered by a Black rook, knight and pawn».

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;"><b>Θέση πριν από την κίνηση.</b> <b>Λευκά:</b> Ρθ2, Βθ5, Πζ2, Αδ4, Ιζ5, πιόνια α2, δ3, η4, θ3. <b>Μαύρα:</b> Ρη8, Βγ6, Πε6, Πζ8, Ιε7, Ιθ7, πιόνια α7, β5, ζ7, θ6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">1.Βη6+ Ο ίππος ζ5 και ο αξιωματικός δ4 κάνουν τα υπόλοιπα:</p>
<p style="text-align: justify;">1.Βη6+ ζ×η6 2.Ι×θ6#<br/>1.Βη6+ Ι×η6 2.Ι×θ6#<br/>1.Βη6+ Π×η6 2.Ι×ε7#</p>
<p style="text-align: justify;">Ο αξιωματικός δ4 ελέγχει τα η7 και θ8. Άλλη απάντηση από τις τρεις αυτές δεν υπάρχει, γιατί ο βασιλιάς δεν έχει τετράγωνο φυγής.</p>
</details>
</article>
```
Evidence: mate.py "5rk1/p3np1n/2q1r2p/1p3N1Q/3B2P1/3P3P/P4R1K/8 w" 2: ΚΛΕΙΔΙ Qg6+, κλειδιά 1; Nxg6 → Nxh6#, Rxg6 → Nxe7#, fxg6 → Nxh6#.

## 34 — θυσία βασίλισσας στο ε5
OLD:
```
alt="Η κίνηση της ημέρας !"
```
NEW:
```
alt="Σκακιέρα με τη λευκή βασίλισσα στο ε5 και βέλος από το θ2 στο ε5"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Η εικόνα δείχνει την πρώτη κίνηση: η βασίλισσα πηγαίνει από το θ2 στο ε5 και προσφέρεται στον βασιλιά και στον ίππο. Ποιο είναι το ματ;</p>
<p style="text-align: justify;"><b>Θέση πριν από την κίνηση.</b> <b>Λευκά:</b> Ρη2, Βθ2, Πδ7, Αζ8, Ιε2, πιόνια α3, β4, δ3, ε4, θ4. <b>Μαύρα:</b> Ρζ6, Βγ6, Πγ8, Αε3, Ιζ7, πιόνια α6, β7, ε6, η6, θ5.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">1.Βε5+ Ι×ε5 2.Αη7#<br/>1.Βε5+ Ρ×ε5 2.Αη7#</p>
<p style="text-align: justify;">Ο αξιωματικός δίνει το ίδιο ματ και στις δύο περιπτώσεις. Αν πάρει ο ίππος, ο πύργος δ7 ελέγχει ολόκληρη την 7η γραμμή. Αν πάρει ο βασιλιάς, το σαχ έρχεται από τη διαγώνιο η7–ζ6–ε5 και ο πύργος κλείνει τη στήλη δ.</p>
</details>
</article>
```
Evidence: mate.py "2r2B2/1p1R1n2/p1q1pkp1/7p/1P2P2P/P2Pb3/4N1KQ/8 w" 2: ΚΛΕΙΔΙ Qe5+, κλειδιά 1; Kxe5 → Bg7#, Nxe5 → Bg7#.

## 35 — 37 μαύρες βασίλισσες
OLD:
```
Παίζουν τα λευκά και κερδίσζουν.
```
NEW:
```
<p style="text-align: justify;">Παίζουν τα λευκά και κερδίζουν, αν και τα μαύρα έχουν $37$ βασίλισσες. Βρείτε και σε πόσες κινήσεις γίνεται το ματ.</p>
```
Evidence: Τυπογραφικό («κερδίσζουν»)· το πλήθος μετρήθηκε στο FEN με python: 37.

OLD:
```
alt="Φιλοβασιλική παρτίδα"
```
NEW:
```
alt="Σκακιέρα γεμάτη με μαύρες βασίλισσες· στην 1η γραμμή ο λευκός βασιλιάς, η λευκή βασίλισσα και έξι λευκοί πύργοι"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;"><b>Λευκά:</b> Ρα1, Ββ1, Πγ1, Πδ1, Πε1, Πζ1, Πη1, Πθ1, πιόνια η2, η6. <b>Μαύρα:</b> Ρη8, Πβ2, Πε6, Ια2, πιόνια η3, η4, η5, η7 και βασίλισσες στα α8–ε8, α7–ε7, α6–δ6, ζ6, α5–ζ5, α4–ζ4, α3–ζ3, γ2–ζ2. Η θέση είναι επινοημένη: σε κανονική παρτίδα κάθε παίκτης φτάνει το πολύ τις $9$ βασίλισσες.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Τα μαύρα απειλούν Π×β1#, γι’ αυτό κάθε λευκή κίνηση πρέπει να είναι σαχ. Η στήλη θ είναι ανοιχτή και καμία βασίλισσα δεν μπορεί να παρεμβληθεί, γιατί την κλείνουν τα ίδια τα πιόνια της στήλης η.</p>
<p style="text-align: justify;">1.Πθ8+ Ρ×θ8 2.Πηθ1+ Ρη8 3.Πθ8+ Ρ×θ8 4.Πζθ1+ Ρη8 5.Πθ8+ Ρ×θ8 6.Πεθ1+ Ρη8 7.Πθ8+ Ρ×θ8 8.Πδθ1+ Ρη8 9.Πθ8+ Ρ×θ8 10.Πγθ1+ Ρη8 11.Πθ8+ Ρ×θ8 12.Βθ1+ Ρη8 13.Βθ7+ Ρζ8 14.Βθ8#.</p>
<p style="text-align: justify;">Οι έξι πύργοι θυσιάζονται ένας ένας για να ανοίξει ο δρόμος της βασίλισσας. Όλες οι απαντήσεις των μαύρων είναι αναγκαστικές, και το ματ στη 14η κίνηση είναι το συντομότερο.</p>
</details>
</article>
```
Evidence: sk3B_35.py: after every white check exactly one legal reply (Kxh8, Kg8, …, Kf8), 14.Qh8 is checkmate; with Black to move «Rxb1#» exists, so every white move must be a check; full search over checking moves: no mate in 1–13, mate in 14 True. mate.py is not usable here (position has no quiet moves that survive).

## 37 — Β×θ6+
OLD:
```
alt="Κίνηση-παγίδα ή κίνηση εξαιρετική ;"
```
NEW:
```
alt="Σκακιέρα με κόκκινο βέλος από τη λευκή βασίλισσα στο δ2 προς τον μαύρο ίππο στο θ6"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Παίζουν τα λευκά και εξετάζουν την κίνηση του βέλους: η βασίλισσα παίρνει τον ίππο στο θ6 με σαχ, αν και ο βασιλιάς μπορεί να την πάρει. Είναι παγίδα για τα λευκά ή εξαιρετική κίνηση;</p>
<p style="text-align: justify;"><b>Λευκά:</b> Ργ1, Βδ2, Πζ1, Πθ1, Αε2, Ιδ4, πιόνια α2, β2, γ2, η4, θ4. <b>Μαύρα:</b> Ρη7, Βα5, Πδ7, Πζ7, Αβ6, Ιθ6, πιόνια β4, γ5, ζ6, η6, θ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Είναι εξαιρετική. Αν ο βασιλιάς πάρει τη βασίλισσα, γίνεται ματ:</p>
<p style="text-align: justify;">1.Β×θ6+ Ρ×θ6 2.Ιε6 και απειλείται η5+. Για παράδειγμα 1.Β×θ6+ Ρ×θ6 2.Ιε6 Πδ1+ 3.Α×δ1 Β×α2 4.η5+ ζ×η5 5.θ×η5#.</p>
<p style="text-align: justify;">Ο ίππος στο ε6 κόβει την έξοδο του βασιλιά προς το η7. Το τελικό ματ το δίνει το πιόνι, με τη βοήθεια του πύργου θ1.</p>
<p style="text-align: justify;">Σωστό είναι να μην πάρει ο βασιλιάς: 1…Ρη8 ή 1…Ρθ8. Και τότε όμως τα λευκά έχουν κερδίσει έναν ίππο και υπερέχουν καθαρά, π.χ. 1.Β×θ6+ Ρη8 2.Αγ4. Χωρίς τη θυσία τα μαύρα θα ήταν καλύτερα, γιατί απειλούν τον ίππο δ4 και το πιόνι α2.</p>
</details>
</article>
```
Evidence: Stockfish 16: after 1.Qxh6+ Kxh6 2.Ne6 mate in 4 («#+4»: Ne6 Rd1+ Bxd1 Qxa2 g5+ fxg5 hxg5#, played through python-chess); 1…Kh8 +4.9, 1…Kg8 +6.7 (2.Bc4); best other first move 1.Bc4 −3.4.

## 38 — Karpov – Taimanov
OLD:
```

Ng3 ! <div style="text-align: center;">
```
NEW:
```

<p style="text-align: justify;">Anatoly Karpov – Mark Taimanov, Λένινγκραντ 1977. Παίζουν τα μαύρα. Η εικόνα δείχνει τη σκακιέρα από την πλευρά των μαύρων και το βέλος δείχνει την κίνηση του Taimanov: ο ίππος πηγαίνει από το ζ5 στο η3 με σαχ. Γιατί τα λευκά χάνουν, ό,τι κι αν πάρουν;</p><div style="text-align: center;">
```
Evidence: English text → Greek statement. Position: h1 is at the top left of the picture. Game, year and the move 38...Ng3+: https://www.chess.com/blog/Tomgschulte/chapter-9-taimanovs-knight-check, https://www.pressreader.com/south-africa/cape-argus/20210826/282106344729632 (search index: «After 36.Rb3 Qd4 37.b6 … 37...Ra1, and after 38.Rb1 the knight check 38...Ng3+»).

OLD:
```
alt="Move of the Day🔥| Karpov vs Taimanov (1977)"
```
NEW:
```
alt="Σκακιέρα από την πλευρά των μαύρων, με πράσινο βέλος από το ζ5 στον μαύρο ίππο στο η3"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
$0-1$
```
NEW:
```

```
Evidence: Το αποτέλεσμα γράφεται στο κείμενο που ακολουθεί.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;"><b>Θέση πριν από την κίνηση.</b> <b>Λευκά:</b> Ρθ1, Βε1, Πβ1, Αζ1, πιόνια β6, δ5, η2, θ2. <b>Μαύρα:</b> Ρη7, Βδ4, Πα1, Ιζ5, πιόνια δ6, ε5, η6.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Μετά 38…Ιη3+ ο ίππος δίνει σαχ, και ο βασιλιάς θ1 δεν έχει τετράγωνο φυγής. Τα λευκά πρέπει να πάρουν τον ίππο.</p>
<p style="text-align: justify;">Αν 39.θ×η3 Πα8, η στήλη θ έχει ανοίξει και απειλείται Πθ8#. Τα λευκά μπορούν μόνο να το καθυστερήσουν.</p>
<p style="text-align: justify;">Αν 39.Β×η3 Π×β1, τα μαύρα κερδίζουν τον πύργο και έχουν αποφασιστικό πλεονέκτημα.</p>
<p style="text-align: justify;">Η παρτίδα τελείωσε με νίκη του Taimanov (0–1).</p>
</details>
</article>
```
Evidence: Stockfish 16: 39.hxg3 Ra8 mate in 7 at the latest; python-chess: after 39.hxg3 Ra8 the threat is Rh8#; 39.Qxg3 Rxb1 decisive (−6.9 and lower). Only 38...Ng3+ wins (38...Rxb1 +0.6, 38...Ra8 +2.3).

## 40 — θυσία πύργου στο β8
OLD:
```
alt="Εντυπωσιακή θυσία πύργου, αλλά γιατί;"
```
NEW:
```
alt="Σκακιέρα με τον λευκό πύργο στο β8 δίπλα στον μαύρο βασιλιά και βέλος από το β5 στο β8"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Παίζουν τα λευκά και κάνουν ματ σε τέσσερις κινήσεις. Η εικόνα δείχνει την πρώτη: ο πύργος από το β5 στο β8 με σαχ. Γιατί αξίζει η θυσία; Βρείτε τη συνέχεια.</p>
<p style="text-align: justify;"><b>Θέση πριν από την κίνηση.</b> <b>Λευκά:</b> Ρβ1, Ββ2, Πβ5, Αε4, Ιγ5, πιόνια α2, γ6, ζ3, θ4. <b>Μαύρα:</b> Ρα8, Βγ8, Πζ8, Ιγ7, Ιζ7, πιόνια α7, ζ4, η7, θ7.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">1.Πβ8+ Β×β8 2.Ββ7+ Β×β7+ 3.γ×β7+ Ρβ8 4.Ιδ7#</p>
<p style="text-align: justify;">Ο βασιλιάς δεν μπορεί να πάρει τον πύργο, γιατί τον στηρίζει η βασίλισσα β2. Η μαύρη βασίλισσα αναγκάζεται να μπει στο β8 και μετά να πάρει και τη λευκή βασίλισσα στο β7. Έτσι το πιόνι γ6 φτάνει στο β7 και ανοίγει τη διαγώνιο του αξιωματικού ε4. Όλες οι απαντήσεις των μαύρων είναι οι μόνες νόμιμες.</p>
</details>
</article>
```
Evidence: mate.py n=4: ΚΛΕΙΔΙ Rb8+, συντομότερο ματ 4, κλειδιά 1. python-chess: legal replies exactly one at every step (Qxb8, Qxb7+, Kb8), then Nd7#.

## 41 — Averbakh – Spassky
OLD:
```
href="http://timkr.home.xs4all.nl/chess/022.gif"
```
NEW:
```
href="https://timkr.mijnweb.site/chess/022.gif"
```
Evidence: curl: timkr.home.xs4all.nl answers 301 → https://timkr.mijnweb.site/… (200).

OLD:
```
src="http://timkr.home.xs4all.nl/chess/022.gif"
```
NEW:
```
src="https://timkr.mijnweb.site/chess/022.gif"
```
Evidence: curl: https://timkr.mijnweb.site/chess/022.gif 200 image/gif; all ten files tested.

OLD:
```
alt="▪Φανταστικές κινήσεις στο σκάκι - 1η"
```
NEW:
```
alt="Διάγραμμα της θέσης πριν από την κίνηση 16…Ιγ6"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<div style="clear: both;"><p style="text-align: justify;">Λευκά ο Yuri Averbakh, μαύρα ο Boris Spassky. Η παρτίδα τελείωσε ισόπαλη. Ο Tim Krabbé, στον κατάλογο «The 110 Most Fantastic Moves Ever Played» (1998), βάζει την κίνηση στη θέση 1.</p><p style="text-align: justify;"><b>Η θέση του διαγράμματος, πριν από την κίνηση 16…Ιγ6.</b> <b>Λευκά:</b> Ρε1, Βδ1, Πα1, Πθ1, Αδ2, Ιγ3, Ιζ3, πιόνια α4, β2, γ4, δ5, ε4, ζ2, η5, θ5. <b>Μαύρα:</b> Ρη8, Βγ8, Πα8, Πζ8, Αη7, Ιβ8, Ιγ7, πιόνια α6, β7, γ5, δ6, ε5, ζ4, η6, θ7.</p><p style="text-align: justify;">Ο Spassky δίνει ολόκληρο ίππο χωρίς άμεσο αντάλλαγμα. Μετά 16…Ιγ6 17.δ×γ6 β×γ6 ανοίγει η στήλη β, και τα μαύρα κομμάτια, που ήταν κλεισμένα, αποκτούν τα τετράγωνα β8, ε6 και δ4. Ο υπολογιστής (Stockfish 16) δίνει στα λευκά καθαρό πλεονέκτημα και πριν και μετά τη θυσία. Η κίνηση δεν είναι αντικειμενικά η καλύτερη, αλλά έκανε την παρτίδα πολύπλοκη και ο Spassky έσωσε την ισοπαλία.</p><p style="text-align: justify;"><small>Στην παρτίδα οι κινήσεις είναι γραμμένες με τα αγγλικά αρχικά (K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, N ίππος). Στην εξήγηση χρησιμοποιούνται τα ελληνικά: Ρ, Β, Π, Α, Ι και στήλες α–θ.</small></p></div>
</article>
```
Evidence: All moves of the game played through python-chess: legal (145 half-moves); score and result as in Krabbé, https://timkr.mijnweb.site/chess/fant100.htm. Stockfish 16 (4 s): before 16...Nc6 best line +2.6, after it +3.2; the final position is drawn (−0.3).

OLD:
```
(About his #1 greatest move, Spassky wrote to me: I have played 16...Nc6 because I did not see any other practical resources because my position was so passive. I was very surprised that Yuri Averbakh was thinking about 1 hour (!!) (55 min.) I considered that after 17.dxc6 bxc6 18.h6! Bh8 White would have two pieces up and they could manage the win very easy.
```
NEW:
```
 (Για την κίνηση αυτή ο Spassky έγραψε στον Krabbé: «Έπαιξα 16...Nc6 γιατί δεν έβλεπα άλλη πρακτική δυνατότητα, τόσο παθητική ήταν η θέση μου. Με εξέπληξε πολύ ότι ο Averbakh σκεφτόταν περίπου μία ώρα (55 λεπτά). Πίστευα ότι μετά 17.dxc6 bxc6 18.h6! Bh8 ο Λευκός θα είχε δύο κομμάτια παραπάνω και θα κέρδιζε πολύ εύκολα».
```
Evidence: English → Greek; original: Krabbé, https://timkr.mijnweb.site/chess/fant100.htm «I have played 16...Nc6 because I did not see any other practical resources …».

OLD:
```
Mark Taimanov: "I would rather resign the game than to make such a move...")
```
NEW:
```
Και ο Mark Taimanov: «Θα προτιμούσα να εγκαταλείψω παρά να παίξω τέτοια κίνηση…».)
```
Evidence: English → Greek, same source.

OLD:
```
73.Kb6 draw 
```
NEW:
```
73.Kb6 και η παρτίδα τελείωσε ισόπαλη.
```
Evidence: English → Greek.

## 42 — Topalov – Shirov
OLD:
```
href="http://timkr.home.xs4all.nl/chess/fant100.htm#1"
```
NEW:
```
href="https://timkr.mijnweb.site/chess/fant100.htm#1"
```
Evidence: curl: timkr.home.xs4all.nl answers 301 → https://timkr.mijnweb.site/… (200).

OLD:
```
src="http://timkr.home.xs4all.nl/chess/021.gif"
```
NEW:
```
src="https://timkr.mijnweb.site/chess/021.gif"
```
Evidence: curl: https://timkr.mijnweb.site/chess/022.gif 200 image/gif; all ten files tested.

OLD:
```
alt="▪Φανταστικές κινήσεις στο σκάκι - 2η"
```
NEW:
```
alt="Διάγραμμα της θέσης πριν από την κίνηση 47…Αθ3"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<div style="clear: both;"><p style="text-align: justify;">Λευκά ο Veselin Topalov, μαύρα ο Alexei Shirov, που κέρδισε. Ο Tim Krabbé, στον κατάλογο «The 110 Most Fantastic Moves Ever Played» (1998), βάζει την κίνηση στη θέση 2.</p><p style="text-align: justify;"><b>Η θέση του διαγράμματος, πριν από την κίνηση 47…Αθ3.</b> <b>Λευκά:</b> Ρη1, Αγ3, πιόνια η2, θ4. <b>Μαύρα:</b> Ρε6, Αζ5, πιόνια α4, δ5, ζ6, η6.</p><p style="text-align: justify;">Στο φινάλε υπάρχουν αξιωματικοί διαφορετικού χρώματος, που συνήθως οδηγεί σε ισοπαλία, αν και τα μαύρα έχουν δύο πιόνια παραπάνω. Για να κερδίσουν, ο βασιλιάς πρέπει να φτάσει γρήγορα στο ε4. Ο Shirov δίνει τον αξιωματικό για να κερδίσει τον χρόνο που χρειάζεται:</p>
<p style="text-align: justify;">47…Αθ3 48.η×θ3 Ρζ5 49.Ρζ2 Ρε4 50.Α×ζ6 δ4 και τα πιόνια α και δ δεν σταματούν.</p>
<p style="text-align: justify;">Αν τα λευκά δεν πάρουν τον αξιωματικό, χάνουν πιόνι και ο μαύρος βασιλιάς φτάνει πάλι έγκαιρα, π.χ. 47…Αθ3 48.Ρζ2 Ρζ5 49.Ρε3 Α×η2. Ο υπολογιστής δίνει την 47…Αθ3 ως τη μόνη κίνηση που κερδίζει καθαρά.</p><p style="text-align: justify;"><small>Στην παρτίδα οι κινήσεις είναι γραμμένες με τα αγγλικά αρχικά (K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, N ίππος). Στην εξήγηση χρησιμοποιούνται τα ελληνικά: Ρ, Β, Π, Α, Ι και στήλες α–θ.</small></p></div>
</article>
```
Evidence: All moves of the game played through python-chess: legal (106 half-moves); score and result as in Krabbé, https://timkr.mijnweb.site/chess/fant100.htm. Stockfish 16: 47...Bh3 −4.2 (depth 24), next best 47...Bb1 and 47...Be4 −0.97; after 48.gxh3 Kf5 −6.4.

OLD:
```
<div -="" 1998"text-align:="" dir="ltr" left;"="" linares="" shirov,="" trbidi="on">
```
NEW:
```
<div dir="ltr" style="text-align: left;" trbidi="on">
```
Evidence: Broken HTML attributes.

OLD:
```
and White resigned
```
NEW:
```
και τα λευκά εγκατέλειψαν.
```
Evidence: English → Greek.

## 43 — Levitzky – Marshall
OLD:
```
href="http://timkr.home.xs4all.nl/chess/fant100.htm#2"
```
NEW:
```
href="https://timkr.mijnweb.site/chess/fant100.htm#2"
```
Evidence: curl: timkr.home.xs4all.nl answers 301 → https://timkr.mijnweb.site/… (200).

OLD:
```
src="http://timkr.home.xs4all.nl/chess/005.gif"
```
NEW:
```
src="https://timkr.mijnweb.site/chess/005.gif"
```
Evidence: curl: https://timkr.mijnweb.site/chess/022.gif 200 image/gif; all ten files tested.

OLD:
```
alt="▪Φανταστικές κινήσεις στο σκάκι - 3η"
```
NEW:
```
alt="Διάγραμμα της θέσης πριν από την κίνηση 23…Βη3"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<div style="clear: both;"><p style="text-align: justify;">Λευκά ο Stepan Levitsky, μαύρα ο Frank Marshall, που κέρδισε. Η παρτίδα παίχτηκε στις 20 Ιουλίου 1912 στο Breslau, το σημερινό Βρότσλαβ της Πολωνίας. Ο Tim Krabbé, στον κατάλογο «The 110 Most Fantastic Moves Ever Played» (1998), βάζει την κίνηση στη θέση 3.</p><p style="text-align: justify;"><b>Η θέση του διαγράμματος, πριν από την κίνηση 23…Βη3.</b> <b>Λευκά:</b> Ρη1, Βη5, Πγ5, Πζ1, πιόνια α2, γ2, ζ2, η2, θ2. <b>Μαύρα:</b> Ρη8, Βγ3, Πζ8, Πθ3, Ιδ4, πιόνια α7, β7, ε6, η7, θ7.</p><p style="text-align: justify;">Η μαύρη βασίλισσα μπαίνει σε τετράγωνο όπου μπορούν να την πάρουν τρία λευκά κομμάτια, και απειλεί Β×θ2#. Καμία απάντηση δεν σώζει τα λευκά:</p>
<p style="text-align: justify;">23…Βη3 24.θ×η3 Ιε2#<br/>23…Βη3 24.ζ×η3 Ιε2+ 25.Ρθ1 Π×ζ1#<br/>23…Βη3 24.Β×η3 Ιε2+ 25.Ρθ1 Ι×η3+ 26.Ρη1 Ι×ζ1 27.η×θ3 Ιδ2 και τα μαύρα έχουν έναν ίππο παραπάνω.</p>
<p style="text-align: justify;">Ο θρύλος λέει ότι οι θεατές έριξαν χρυσά νομίσματα στη σκακιέρα. Ο Marshall το υποστήριζε, η γυναίκα του όμως, που ήταν παρούσα, το διέψευσε.</p><p style="text-align: justify;"><small>Στην παρτίδα οι κινήσεις είναι γραμμένες με τα αγγλικά αρχικά (K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, N ίππος). Στην εξήγηση χρησιμοποιούνται τα ελληνικά: Ρ, Β, Π, Α, Ι και στήλες α–θ.</small></p></div>
</article>
```
Evidence: All moves of the game played through python-chess: legal (46 half-moves); score and result as in Krabbé, https://timkr.mijnweb.site/chess/fant100.htm. https://en.wikipedia.org/wiki/Levitsky_versus_Marshall : «played in Breslau (now Wrocław) on July 20, 1912»; «24.hxg3 Ne2#», «24.fxg3 Ne2+ 25.Kh1 Rxf1#», «24.Qxg3 (relatively best) Ne2+ 25.Kh1 Nxg3+ 26.Kg1 … Nxf1 27.gxh3 Nd2»; «contested by other accounts, including by Marshall’s wife who was present at the time». Stockfish 16 agrees (#-1, #-2, −5.3).

OLD:
```
7.OO Be7 8.Bg5 OO 9.dxc5 BE6 10 . Nd4
```
NEW:
```
7.O-O Be7 8.Bg5 O-O 9.dxc5 Be6 10.Nd4
```
Evidence: Typos of notation; Krabbé, https://timkr.mijnweb.site/chess/fant100.htm.

OLD:
```
BB4 15.
```
NEW:
```
Bb4 15.
```
Evidence: Typo; same source.

OLD:
```
QC5 17.
```
NEW:
```
Qc5 17.
```
Evidence: Typo; same source.

OLD:
```
RH6 22.
```
NEW:
```
Rh6 22.
```
Evidence: Typo; same source.

## 44 — Brzozka – Bronstein
OLD:
```
href="http://timkr.home.xs4all.nl/chess/fant100.htm#3"
```
NEW:
```
href="https://timkr.mijnweb.site/chess/fant100.htm#3"
```
Evidence: curl: timkr.home.xs4all.nl answers 301 → https://timkr.mijnweb.site/… (200).

OLD:
```
src="http://timkr.home.xs4all.nl/chess/049.gif"
```
NEW:
```
src="https://timkr.mijnweb.site/chess/049.gif"
```
Evidence: curl: https://timkr.mijnweb.site/chess/022.gif 200 image/gif; all ten files tested.

OLD:
```
alt="▪Φανταστικές κινήσεις στο σκάκι - 4η"
```
NEW:
```
alt="Διάγραμμα της θέσης πριν από την κίνηση 48…Π×β3+"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<div style="clear: both;"><p style="text-align: justify;">Λευκά ο Brzozka, μαύρα ο David Bronstein, που κέρδισε. Ο Tim Krabbé, στον κατάλογο «The 110 Most Fantastic Moves Ever Played» (1998), βάζει την κίνηση στη θέση 4.</p><p style="text-align: justify;"><b>Η θέση του διαγράμματος, πριν από την κίνηση 48…Π×β3+.</b> <b>Λευκά:</b> Ργ3, Πδ5, Αβ1, πιόνια α2, β3, γ4, ε3, ζ4, η3, θ4. <b>Μαύρα:</b> Ρε7, Πα6, Πβ8, πιόνια α3, γ5, δ6, ε4, ζ5, η6, θ5.</p><p style="text-align: justify;">Η θέση είναι κλειστή και τα λευκά περιμένουν. Ο Bronstein δίνει τον ένα πύργο για ένα πιόνι, ώστε ο δεύτερος να περάσει πίσω από τα λευκά πιόνια:</p>
<p style="text-align: justify;">48…Π×β3+ 49.Ρ×β3 Πβ6+ 50.Ργ2 Πβ2+ 51.Ργ1 Πε2 και ο πύργος κερδίζει τα πιόνια ε3 και γ4.</p>
<p style="text-align: justify;">Αν 50.Ρ×α3 Π×β1, τα μαύρα παίρνουν πίσω τον αξιωματικό. Στο τέλος κρίνουν τα ελεύθερα πιόνια στο κέντρο: το πιόνι ε έγινε βασίλισσα στην 70ή κίνηση.</p><p style="text-align: justify;"><small>Στην παρτίδα οι κινήσεις είναι γραμμένες με τα αγγλικά αρχικά (K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, N ίππος). Στην εξήγηση χρησιμοποιούνται τα ελληνικά: Ρ, Β, Π, Α, Ι και στήλες α–θ.</small></p></div>
</article>
```
Evidence: All moves of the game played through python-chess: legal (140 half-moves); score and result as in Krabbé, https://timkr.mijnweb.site/chess/fant100.htm. Stockfish 16: 48...Rxb3+ is the first choice in one 4 s run and level with the best in another (−0.7 to −1.05); 50.Kxa3 Rxb1 −1.8.

## 45 — Ivanchuk – Shirov
OLD:
```
href="http://timkr.home.xs4all.nl/chess/fant100.htm#4"
```
NEW:
```
href="https://timkr.mijnweb.site/chess/fant100.htm#4"
```
Evidence: curl: timkr.home.xs4all.nl answers 301 → https://timkr.mijnweb.site/… (200).

OLD:
```
src="http://timkr.home.xs4all.nl/chess/020.gif"
```
NEW:
```
src="https://timkr.mijnweb.site/chess/020.gif"
```
Evidence: curl: https://timkr.mijnweb.site/chess/022.gif 200 image/gif; all ten files tested.

OLD:
```
alt="▪Φανταστικές κινήσεις στο σκάκι - 5η"
```
NEW:
```
alt="Διάγραμμα της θέσης πριν από την κίνηση 21.Βη7"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<div style="clear: both;"><p style="text-align: justify;">Λευκά ο Vassily Ivanchuk, μαύρα ο Alexei Shirov. Κέρδισε ο Ivanchuk. Ο Tim Krabbé, στον κατάλογο «The 110 Most Fantastic Moves Ever Played» (1998), βάζει την κίνηση στη θέση 5.</p><p style="text-align: justify;"><b>Η θέση του διαγράμματος, πριν από την κίνηση 21.Βη7.</b> <b>Λευκά:</b> Ρη1, Βη4, Πα1, Πζ1, Αε3, Αη2, Ια4, πιόνια β2, ζ2, ζ6, η3, θ2. <b>Μαύρα:</b> Ργ8, Ββ5, Πδ7, Πθ8, Αβ7, Αζ8, Ιγ5, πιόνια α7, β4, γ4, δ5, ζ7.</p><p style="text-align: justify;">Ο Ivanchuk δίνει τη βασίλισσα αντί να πάρει απλώς τον ίππο στο γ5. Μετά 21.Βη7 Α×η7 22.ζ×η7 Πη8 23.Ι×γ5 έχει δύο ελαφρά κομμάτια για τη βασίλισσα, ένα πιόνι στο η7 που δένει τον πύργο η8, και επίθεση στον βασιλιά γ8.</p>
<p style="text-align: justify;">Ο υπολογιστής (Stockfish 16) βρίσκει τη θέση μετά τη θυσία ισορροπημένη, αν τα μαύρα παίξουν τέλεια· το ήρεμο 21.Ι×γ5 ήταν λίγο καλύτερο. Στην πράξη η άμυνα αποδείχθηκε πολύ δύσκολη και ο Shirov εγκατέλειψε στην 35η κίνηση.</p><p style="text-align: justify;"><small>Στην παρτίδα οι κινήσεις είναι γραμμένες με τα αγγλικά αρχικά (K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, N ίππος). Στην εξήγηση χρησιμοποιούνται τα ελληνικά: Ρ, Β, Π, Α, Ι και στήλες α–θ.</small></p></div>
</article>
```
Evidence: All moves of the game played through python-chess: legal (69 half-moves); score and result as in Krabbé, https://timkr.mijnweb.site/chess/fant100.htm. Stockfish 16: before the move 21.Nxc5 +0.74, 21.Bxc5 +0.71; after 21.Qg7 Bxg7 0.00 (depth 21), other replies +3.3 and more. Material counted: queen for bishop f8 and knight c5.

## 46 — Anand – Ivanchuk
OLD:
```
href="http://timkr.home.xs4all.nl/chess/fant100.htm#5"
```
NEW:
```
href="https://timkr.mijnweb.site/chess/fant100.htm#5"
```
Evidence: curl: timkr.home.xs4all.nl answers 301 → https://timkr.mijnweb.site/… (200).

OLD:
```
src="http://timkr.home.xs4all.nl/chess/182.gif"
```
NEW:
```
src="https://timkr.mijnweb.site/chess/182.gif"
```
Evidence: curl: https://timkr.mijnweb.site/chess/022.gif 200 image/gif; all ten files tested.

OLD:
```
alt="▪Φανταστικές κινήσεις στο σκάκι - 6η"
```
NEW:
```
alt="Διάγραμμα της θέσης πριν από την κίνηση 14.Π×θ4"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<div style="clear: both;"><p style="text-align: justify;">Λευκά ο Viswanathan Anand, μαύρα ο Vassily Ivanchuk. Κέρδισε ο Anand. Ο Tim Krabbé, στον κατάλογο «The 110 Most Fantastic Moves Ever Played» (1998), βάζει την κίνηση στη θέση 6.</p><p style="text-align: justify;"><b>Η θέση του διαγράμματος, πριν από την κίνηση 14.Π×θ4.</b> <b>Λευκά:</b> Ρη1, Βθ5, Πα1, Πε4, Αα4, Αγ1, Ιδ5, πιόνια α2, β2, γ4, δ4, ζ2, η2, θ2. <b>Μαύρα:</b> Ρη8, Βδ8, Πα8, Πζ8, Αγ8, Αθ4, Ιη6, πιόνια α6, β7, γ6, δ6, ζ7, η7, θ7.</p><p style="text-align: justify;">Ο Anand δίνει τον πύργο για τον αξιωματικό και αλλάζει και βασίλισσες, αν και έχει λιγότερο υλικό: 14.Π×θ4 Β×θ4 15.Β×θ4 Ι×θ4 16.Ιβ6.</p>
<p style="text-align: justify;">Ο ίππος στο β6 χτυπά τον πύργο α8 και δεν αφήνει την πλευρά της βασίλισσας να αναπτυχθεί. Αν ο πύργος πάει στο β8, ακολουθεί Αζ4 με πίεση στο πιόνι δ6.</p>
<p style="text-align: justify;">Τον ίππο δ5 τα μαύρα δεν μπορούν να τον πάρουν: 14.Π×θ4 γ×δ5 15.Β×θ7#.</p><p style="text-align: justify;"><small>Στην παρτίδα οι κινήσεις είναι γραμμένες με τα αγγλικά αρχικά (K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, N ίππος). Στην εξήγηση χρησιμοποιούνται τα ελληνικά: Ρ, Β, Π, Α, Ι και στήλες α–θ.</small></p></div>
</article>
```
Evidence: All moves of the game played through python-chess: legal (91 half-moves); score and result as in Krabbé, https://timkr.mijnweb.site/chess/fant100.htm. Stockfish 16: 14.Rxh4 is the best move (+0.27; next 14.Nc3 −0.29); 14...cxd5 15.Qxh7# checked; 16...Rb8 17.Bf4 is the game.

OLD:
```
Bd534.Bc2+
```
NEW:
```
Bd5 34.Bc2+
```
Evidence: Missing space.

## 47 — Vladimirov – Epishin
OLD:
```
href="http://timkr.home.xs4all.nl/chess/fant100.htm#6"
```
NEW:
```
href="https://timkr.mijnweb.site/chess/fant100.htm#6"
```
Evidence: curl: timkr.home.xs4all.nl answers 301 → https://timkr.mijnweb.site/… (200).

OLD:
```
src="http://timkr.home.xs4all.nl/chess/111.gif"
```
NEW:
```
src="https://timkr.mijnweb.site/chess/111.gif"
```
Evidence: curl: https://timkr.mijnweb.site/chess/022.gif 200 image/gif; all ten files tested.

OLD:
```
alt="▪Φανταστικές κινήσεις στο σκάκι - 7η"
```
NEW:
```
alt="Διάγραμμα της θέσης πριν από την κίνηση 26.Αθ6"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<div style="clear: both;"><p style="text-align: justify;">Λευκά ο Vladimirov, μαύρα ο Epishin. Κέρδισαν τα λευκά. Ο Tim Krabbé, στον κατάλογο «The 110 Most Fantastic Moves Ever Played» (1998), βάζει την κίνηση στη θέση 7.</p><p style="text-align: justify;"><b>Η θέση του διαγράμματος, πριν από την κίνηση 26.Αθ6.</b> <b>Λευκά:</b> Ρβ1, Πη1, Πη7, Αε3, Αθ3, πιόνια α2, γ2, ε4, ζ7, θ4. <b>Μαύρα:</b> Ρζ8, Ββ3, Πα8, Πθ8, Αβ7, Αε7, Ιζ6, πιόνια α6, β2, δ5.</p><p style="text-align: justify;">Τα μαύρα μόλις πήραν τη λευκή βασίλισσα στο β3. Αντί να πάρει πίσω με το πιόνι, ο Vladimirov παίζει μια ήσυχη κίνηση με τον αξιωματικό, που τη χτυπά ο πύργος θ8. Αν τον πάρουν, γίνεται ματ:</p>
<p style="text-align: justify;">26.Αθ6 Π×θ6 27.Πη8+ Ρ×ζ7 28.Π1η7#.</p>
<p style="text-align: justify;">Στην παρτίδα τα μαύρα έπαιξαν 26…Ιη4 και εγκατέλειψαν μετά 27.Πθ7+ Ι×θ6 28.Π×θ8+ Ρ×ζ7 29.Πθ7+. Τα λευκά παίρνουν στη συνέχεια και τη βασίλισσα με α×β3, και τους μένει νικηφόρα θέση.</p><p style="text-align: justify;"><small>Στην παρτίδα οι κινήσεις είναι γραμμένες με τα αγγλικά αρχικά (K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, N ίππος). Στην εξήγηση χρησιμοποιούνται τα ελληνικά: Ρ, Β, Π, Α, Ι και στήλες α–θ.</small></p></div>
</article>
```
Evidence: All moves of the game played through python-chess: legal (57 half-moves); score and result as in Krabbé, https://timkr.mijnweb.site/chess/fant100.htm. Stockfish 16: 26.Bh6 +4.5, 26.axb3 +3.2; 26...Rxh6 mate in 2 more moves; final position +5.2 with 30.axb3.

## 48 — Kholmov – Bronstein
OLD:
```
href="http://timkr.home.xs4all.nl/chess/fant100.htm#7"
```
NEW:
```
href="https://timkr.mijnweb.site/chess/fant100.htm#7"
```
Evidence: curl: timkr.home.xs4all.nl answers 301 → https://timkr.mijnweb.site/… (200).

OLD:
```
src="http://timkr.home.xs4all.nl/chess/034.gif"
```
NEW:
```
src="https://timkr.mijnweb.site/chess/034.gif"
```
Evidence: curl: https://timkr.mijnweb.site/chess/022.gif 200 image/gif; all ten files tested.

OLD:
```
alt="▪Φανταστικές κινήσεις στο σκάκι - 8η"
```
NEW:
```
alt="Διάγραμμα της θέσης πριν από την κίνηση 18.Ιγ6"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<div style="clear: both;"><p style="text-align: justify;">Λευκά ο Ratmir Kholmov, μαύρα ο David Bronstein. Κέρδισε ο Kholmov. Ο Tim Krabbé, στον κατάλογο «The 110 Most Fantastic Moves Ever Played» (1998), βάζει την κίνηση στη θέση 8.</p><p style="text-align: justify;"><b>Η θέση του διαγράμματος, πριν από την κίνηση 18.Ιγ6.</b> <b>Λευκά:</b> Ργ1, Βθ6, Πδ1, Πη1, Αζ1, Ιγ3, Ιδ4, πιόνια α2, β2, γ2, ε4, ζ5, θ2. <b>Μαύρα:</b> Ρθ8, Βε7, Πα8, Πζ8, Αγ8, Αζ6, Ιε5, πιόνια α6, β4, δ6, ε6, ζ7, θ7.</p><p style="text-align: justify;">Ο ίππος πηγαίνει στο γ6 και χτυπά τη βασίλισσα ε7, ενώ μένει χτυπημένος και ο άλλος ίππος στο γ3. Μετά 18.Ιγ6 Ι×γ6 19.ε5 ανοίγει το τετράγωνο ε4 για τον ίππο γ3, και το πιόνι ε5 χτυπά τον αξιωματικό ζ6, που προστατεύει τον μαύρο βασιλιά.</p>
<p style="text-align: justify;">Αν τα μαύρα πάρουν τον ίππο γ3, χάνουν αμέσως: 18.Ιγ6 β×γ3 19.Ι×ε7 Αη5+ 20.Π×η5 γ×β2+ 21.Ρβ1 Ιη6 22.Ι×η6+ ζ×η6 23.Β×ζ8#.</p>
<p style="text-align: justify;">Ο υπολογιστής δίνει την 18.Ιγ6 ως τη μόνη κίνηση που κρατά το πλεονέκτημα των λευκών.</p><p style="text-align: justify;"><small>Στην παρτίδα οι κινήσεις είναι γραμμένες με τα αγγλικά αρχικά (K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, N ίππος). Στην εξήγηση χρησιμοποιούνται τα ελληνικά: Ρ, Β, Π, Α, Ι και στήλες α–θ.</small></p></div>
</article>
```
Evidence: All moves of the game played through python-chess: legal (67 half-moves); score and result as in Krabbé, https://timkr.mijnweb.site/chess/fant100.htm. Stockfish 16: 18.Nc6 +1.4, next best 18.Na4 −0.8, 18.Nce2 −1.2; the line 18...bxc3 19.Nxe7 … 23.Qxf8# played through python-chess.

## 49 — Hindle – Möhring
OLD:
```
href="http://timkr.home.xs4all.nl/chess/fant100.htm#8"
```
NEW:
```
href="https://timkr.mijnweb.site/chess/fant100.htm#8"
```
Evidence: curl: timkr.home.xs4all.nl answers 301 → https://timkr.mijnweb.site/… (200).

OLD:
```
src="http://timkr.home.xs4all.nl/chess/139.gif"
```
NEW:
```
src="https://timkr.mijnweb.site/chess/139.gif"
```
Evidence: curl: https://timkr.mijnweb.site/chess/022.gif 200 image/gif; all ten files tested.

OLD:
```
alt="▪Φανταστικές κινήσεις στο σκάκι - 9η"
```
NEW:
```
alt="Διάγραμμα της θέσης πριν από την κίνηση 69…Αε3"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<div style="clear: both;"><p style="text-align: justify;">Λευκά ο Hindle, μαύρα ο Möhring. Κέρδισαν τα μαύρα. Ο Tim Krabbé, στον κατάλογο «The 110 Most Fantastic Moves Ever Played» (1998), βάζει την κίνηση στη θέση 9.</p><p style="text-align: justify;"><b>Η θέση του διαγράμματος, πριν από την κίνηση 69…Αε3.</b> <b>Λευκά:</b> Ρη6, Αζ7, πιόνια ζ2, θ5. <b>Μαύρα:</b> Ρβ2, Αζ4, πιόνια α3, η5, θ6.</p><p style="text-align: justify;">Το πιόνι ζ2 είναι το μόνο που σταματά το πιόνι η. Ο αξιωματικός προσφέρεται ακριβώς σε αυτό. Αν 70.ζ×ε3 η4, το πιόνι η τρέχει ελεύθερο, και ο λευκός αξιωματικός δεν προλαβαίνει να φυλάει και το α2 και το η1.</p>
<p style="text-align: justify;">Στην παρτίδα τα λευκά πήραν πρώτα στο θ6, αλλά το αποτέλεσμα ήταν το ίδιο: 70…η4+ 71.ζ×ε3 η3. Σύμφωνα με τον υπολογιστή η 69…Αε3 είναι η μόνη κίνηση που κερδίζει· οι άλλες οδηγούν σε ισοπαλία.</p><p style="text-align: justify;"><small>Στην παρτίδα οι κινήσεις είναι γραμμένες με τα αγγλικά αρχικά (K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, N ίππος). Στην εξήγηση χρησιμοποιούνται τα ελληνικά: Ρ, Β, Π, Α, Ι και στήλες α–θ.</small></p></div>
</article>
```
Evidence: All moves of the game played through python-chess: legal (154 half-moves); score and result as in Krabbé, https://timkr.mijnweb.site/chess/fant100.htm. Stockfish 16: 69...Be3 −5.0; 69...g4 −0.2, 69...a2 0.0; after 70.fxe3 g4 −5.5.

## 50 — Bischoff – Nogueiras
OLD:
```
href="http://timkr.home.xs4all.nl/chess/fant100.htm#9"
```
NEW:
```
href="https://timkr.mijnweb.site/chess/fant100.htm#9"
```
Evidence: curl: timkr.home.xs4all.nl answers 301 → https://timkr.mijnweb.site/… (200).

OLD:
```
src="http://timkr.home.xs4all.nl/chess/056.gif"
```
NEW:
```
src="https://timkr.mijnweb.site/chess/056.gif"
```
Evidence: curl: https://timkr.mijnweb.site/chess/022.gif 200 image/gif; all ten files tested.

OLD:
```
alt="▪Φανταστικές κινήσεις στο σκάκι - 10η"
```
NEW:
```
alt="Διάγραμμα της θέσης πριν από την κίνηση 38.Β×θ7+"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
</article>
```
NEW:
```
<div style="clear: both;"><p style="text-align: justify;">Λευκά ο Klaus Bischoff, μαύρα ο Jesús Nogueiras. Κέρδισε ο Bischoff. Ο Tim Krabbé, στον κατάλογο «The 110 Most Fantastic Moves Ever Played» (1998), βάζει την κίνηση στη θέση 10.</p><p style="text-align: justify;"><b>Η θέση του διαγράμματος, πριν από την κίνηση 38.Β×θ7+.</b> <b>Λευκά:</b> Ρβ1, Βζ5, Πη1, Πθ1, Αβ2, πιόνια γ5, ε3, η5, θ6. <b>Μαύρα:</b> Ρη8, Βα7, Πα3, Πε8, Αβ3, πιόνια β4, γ6, θ7.</p><p style="text-align: justify;">Τα λευκά δίνουν τη βασίλισσα για ένα πιόνι. Μετά 38.Β×θ7+ Β×θ7+ 39.η6 το πιόνι κόβει το σαχ, χτυπά τη μαύρη βασίλισσα και ανοίγει τη στήλη η για τον πύργο. Απειλείται αμέσως η×θ7+.</p>
<p style="text-align: justify;">Αν 38…Ρ×θ7 39.η6+, η επίθεση των λευκών είναι αποφασιστική. Στην παρτίδα τα μαύρα εγκατέλειψαν μετά 39…Αα2+ 40.Ργ1. Ο υπολογιστής βρίσκει ότι μπορούσαν ακόμη να αμυνθούν με 40…Πα7, αν και τα λευκά έχουν το πλεονέκτημα.</p><p style="text-align: justify;"><small>Στην παρτίδα οι κινήσεις είναι γραμμένες με τα αγγλικά αρχικά (K βασιλιάς, Q βασίλισσα, R πύργος, B αξιωματικός, N ίππος). Στην εξήγηση χρησιμοποιούνται τα ελληνικά: Ρ, Β, Π, Α, Ι και στήλες α–θ.</small></p></div>
</article>
```
Evidence: All moves of the game played through python-chess: legal (79 half-moves); score and result as in Krabbé, https://timkr.mijnweb.site/chess/fant100.htm. Stockfish 16: 38.Qxh7+ +1.3, the next best moves 0.00; 38...Kxh7 39.g6+ +8.2; final position 40...Ra7 +1.9.

## 51 — Chad
OLD:
```
alt="Chad (chess variant)"
```
NEW:
```
alt="Πίνακας 12×12 με δύο σκούρα «τείχη»· μέσα στο καθένα ένας βασιλιάς με οκτώ πύργους γύρω του"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
Το Τσαντ είναι μια παραλλαγή σκακιού για δύο παίκτες που δημιουργήθηκε από τον Κρίστιαν Φρίλινγκ το 1979 — παίζεται σε έναν πίνακα παιχνιδιού 12×12. Το παιχνίδι παιζόταν για πολλά χρόνια στο κλαμπ παιχνιδιών Fanaat στην Ολλανδία.
```
NEW:
```
Το Chad (Τσαντ) είναι μια παραλλαγή σκακιού για δύο παίκτες, που δημιούργησε ο Christian Freeling το 1979. Παίζεται σε πίνακα 12×12 με μονόχρωμα τετράγωνα. Κάθε πλευρά έχει έναν βασιλιά και οκτώ πύργους. Παιζόταν για πολλά χρόνια στη λέσχη παιχνιδιών Fanaat της Ολλανδίας.
```
Evidence: https://en.wikipedia.org/wiki/Chad_(chess_variant) : «created by Christian Freeling in 1979 … uncheckered 12×12 gameboard with one king and eight rooks per side»; «played for many years at the Fanaat games club in the Netherlands».

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;"><b>Οι κανόνες με λίγα λόγια</b></p>
<ul style="text-align: justify;"><li>Κάθε παίκτης έχει ένα κάστρο 3×3, με τείχος από $12$ τετράγωνα γύρω του. Ο βασιλιάς δεν βγαίνει ποτέ από το κάστρο.</li><li>Ο βασιλιάς κινείται και σαν βασιλιάς και σαν ίππος του σκακιού.</li><li>Οι πύργοι κινούνται όπως στο σκάκι. Όποιος σταματήσει μέσα στο αντίπαλο κάστρο γίνεται βασίλισσα.</li><li>Πύργοι και βασίλισσες αιχμαλωτίζουν μόνο όταν το ένα κομμάτι βρίσκεται στο τείχος του αντιπάλου και το άλλο μέσα στο κάστρο του. Αλλού απλώς εμποδίζουν το ένα το άλλο.</li><li>Ο βασιλιάς αιχμαλωτίζει μόνο μέσα στο κάστρο του.</li><li>Παίζουν πρώτα τα λευκά και κερδίζει όποιος κάνει ματ.</li></ul>
</article>
```
Evidence: Same page, «Game rules» (all six points). Picture: walls of 12 squares round c3–e5 and h8–j10, agrees.

## 52 — Balbo's game
OLD:
```
alt="Balbo's Game"
```
NEW:
```
alt="Σκακιέρα σε σχήμα ρόμβου με 70 τετράγωνα και τους δύο στρατούς στις θέσεις τους, με επτά πιόνια ο καθένας"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
<a href="https://en.wikipedia.org/wiki/Balbo%27s_game">Balbo's game</a> is a chess variant invented by G. Balbo in $1974$.
```
NEW:
```
Το <a href="https://en.wikipedia.org/wiki/Balbo%27s_game">παιχνίδι του Balbo</a> είναι μια παραλλαγή σκακιού που επινόησε ο G. Balbo το 1974.
```
Evidence: English → Greek; https://en.wikipedia.org/wiki/Balbo%27s_game.

OLD:
```
The chessboard has a novel shape comprising $70$ squares, and each player commands a full chess army minus one pawn. The game was featured in Le Courrier des Echecs magazine, September $1974$.
```
NEW:
```

```
Evidence: Moved in Greek to the end (text must not stand in div.separator).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Η σκακιέρα έχει $70$ τετράγωνα. Οι δέκα σειρές της έχουν μήκος $3$, $5$, $7$, $9$, $11$, $11$, $9$, $7$, $5$ και $3$. Κάθε παίκτης έχει τον συνηθισμένο στρατό με ένα πιόνι λιγότερο, δηλαδή $15$ κομμάτια. Το παιχνίδι παρουσιάστηκε στο γαλλικό περιοδικό Le Courrier des Échecs τον Σεπτέμβριο του 1974.</p>
<p style="text-align: justify;">Ισχύουν οι κανόνες του σκακιού, με δύο διαφορές. Δεν υπάρχει ροκέ. Η προαγωγή εξαρτάται από τη στήλη: στις στήλες d έως h το πιόνι προάγεται κανονικά, στις c και i μόνο σε αξιωματικό ή ίππο, και στις τέσσερις εξωτερικές στήλες (a, b, j, k) δεν προάγεται.</p>
</article>
```
Evidence: Wikipedia, same page: «70 squares … full chess army minus one pawn»; «featured in Le Courrier des Echecs magazine, September 1974»; «no castling»; «At the end of the d- through h-files, pawns have normal promotion options … c- and i-files … only to a bishop or knight … outer four files, pawns may not promote». Rows counted in the picture: 3+5+7+9+11+11+9+7+5+3 = 70.

## 53 — σκάκι τριών
OLD:
```
Το σκάκι τριών ατόμων εφευρέθηκε από τον Robert Zubrin το $1972$. Όλοι μας
```
NEW:
```
Σκάκι για τρεις παίκτες υπάρχει εδώ και αιώνες: ήδη το 1722 ο Filippo Marinelli παρουσίασε στην Ιταλία ένα τέτοιο παιχνίδι. Μια γνωστή νεότερη μορφή του, με σκακιέρα $96$ τετραγώνων, είναι του Robert Zubrin, που πήρε γι’ αυτήν αμερικανικό δίπλωμα ευρεσιτεχνίας το 1972. Όλοι μας
```
Evidence: https://en.wikipedia.org/wiki/Three-player_chess : Zubrin «US patent 3,652,091 Three-Player Chess board … (1971)», «Played on a 96-cell board»; https://en.wikipedia.org/wiki/Four-player_chess : «Filippo Marinelli’s three-player chess game invented in Italy in 1722» (with his book Il giuoco degli scacchi fra tre, 1722). https://patents.google.com/patent/US3652091A/en : «Three player chess board», inventor Robert Zubrin, filed January 6, 1971, granted March 28, 1972, 96 play spaces.

OLD:
```
Ωστόσο, μια μελέτη που διεξήχθη το $2007$ αποκάλυψε ότι υπάρχουν περισσότερες από $2000$ παραλλαγές παιχνιδιού σκακιού. Έτσι, αυτό το σκάκι τριών παικτών είναι μόνο μία από τις πολλές παραλλαγές τριών παικτών.
```
NEW:
```
Ωστόσο, η εγκυκλοπαίδεια «The Classified Encyclopedia of Chess Variants» του David Pritchard (2η έκδοση, 2007) καταγράφει γύρω στις $2000$ παραλλαγές. Ανάμεσά τους είναι και πολλές για τρεις παίκτες.
```
Evidence: https://en.wikipedia.org/wiki/Chess_variant : «The Classified Encyclopedia of Chess Variants catalogues around two thousand …»; it is a book, not a study.

OLD:
```
Το εξαγωνικό σκάκι του Gliński, που αναπτύχθηκε από τον Władysław Gliński (1936), ήταν για ένα διάστημα πολύ δημοφιλές στην Ανατολική Ευρώπη. Είναι γνωστό ότι έχει μισό εκατομμύριο παίκτες.
```
NEW:
```
Το εξαγωνικό σκάκι του Władysław Gliński (1936) είναι για δύο παίκτες. Ήταν για ένα διάστημα πολύ δημοφιλές στην Ανατολική Ευρώπη και είχε κάποτε πάνω από μισό εκατομμύριο παίκτες.
```
Evidence: https://en.wikipedia.org/wiki/Hexagonal_chess : «invented by Władysław Gliński in 1936 and first launched in Britain in 1949 … popular in Eastern Europe … At one point there were more than half a million players». The picture shows two armies only.

OLD:
```
μη τυποποιημένο πίνακα
```
NEW:
```
ειδικό πίνακα
```
Evidence: Μετάφραση κατά λέξη.

OLD:
```
τα σχήματα στο έδαφος δεν είναι τετράγωνα
```
NEW:
```
τα κελιά της σκακιέρας δεν είναι ακριβώς τετράγωνα
```
Evidence: Μετάφραση κατά λέξη.

OLD:
```
υπάρχουν 96 τετράγωνα στο σκάκι τριών ατόμων. Επομένως, μια κίνηση που κάνετε στον πίνακα θα σας αναγκάσει να κινηθείτε με καμπύλο τρόπο και όχι γραμμικά.
```
NEW:
```
υπάρχουν $3\cdot 32=96$ κελιά στη σκακιέρα της πρώτης φωτογραφίας. Γι’ αυτό μια «ευθεία» κίνηση μπορεί να στρίβει, όταν περνά από το κέντρο.
```
Evidence: 96 = 3·(4×8); https://en.wikipedia.org/wiki/Three-player_chess: «96-cell hexagonal chessboard».

OLD:
```
Τα κελιά στον αγωνιστικό χώρο είναι
```
NEW:
```
Τα κελιά του πίνακα είναι
```
Evidence: Μετάφραση κατά λέξη.

OLD:
```
Τι είδους παιχνίδι είναι το Σκάκι Τριών Παικτών;
```
NEW:
```
<b>Τι είδους παιχνίδι είναι το σκάκι τριών παικτών;</b>
```
Evidence: Επικεφαλίδα.

OLD:
```
που έρχεται στο μυαλό του είναι
```
NEW:
```
που έρχονται στο μυαλό μας είναι
```
Evidence: Γραμματική.

OLD:
```
Ειλικρινά, πρέπει να παραδεχτούμε ότι αυτό το παιχνίδι είναι πραγματικά μπερδεμένο και δύσκολο.
```
NEW:
```

```
Evidence: Γέμισμα χωρίς πληροφορία.

OLD:
```
Οι περισσότεροι άνθρωποι συμφωνούν ότι αυτό το παιχνίδι τελειώνει όταν ο ένας παίκτης κάνει ματ τον άλλον.
```
NEW:
```
Σε μια συνηθισμένη εκδοχή το παιχνίδι τελειώνει όταν ένας παίκτης κάνει ματ σε έναν άλλον.
```
Evidence: No source for «most people agree»; https://en.wikipedia.org/wiki/Three-player_chess: rules differ (first mate wins; half point for the third; last king wins).

OLD:
```
Στις αρχές της δεκαετίας του 2000, ο Ρώσος σκακιστής Ilshat Tagiev εισήγαγε τον «κανόνα της ουδετερότητας» σε αυτό το παιχνίδι. Σύμφωνα με αυτόν τον κανόνα, όποιος δέχεται επίθεση από έναν παίκτη που βλέπει ως αντίπαλο μπορεί να επιτεθεί σε αυτό το άτομο.
```
NEW:
```
Ο Ρώσος Ilshat Tagiev, που κατοχύρωσε το 2008 μια δική του παραλλαγή με τριγωνικά κελιά, πρόσθεσε τον «κανόνα της ουδετερότητας»: δεν επιτρέπεται να πάρω κομμάτι ενός αντιπάλου, αν ο τρίτος παίκτης πήρε κομμάτι του στην αμέσως προηγούμενη κίνηση, εκτός αν αυτός ο αντίπαλος είχε πάρει δικό μου κομμάτι. Έτσι δύο παίκτες δεν μπορούν να χτυπούν στη σειρά τον τρίτο.
```
Evidence: https://en.wikipedia.org/wiki/Three-player_chess : «A variant patented in 2008 by Russian Ilshat Tagiev uses a hexagonal board with triangular cells»; «can capture an enemy man only if the third player did not capture a man of that enemy on the previous move, or if that enemy captured a man of the player».

OLD:
```
Κανόνες εν συντομία
```
NEW:
```
<b>Κανόνες εν συντομία</b>
```
Evidence: Επικεφαλίδα.

OLD:
```
Το παιχνίδι τελειώνει όταν κάποιος έχει ματ: αυτός που κάνει ματ κερδίζει (1 πόντος), αυτός που κάνει ματ χάνει (0 πόντοι) και ο τρίτος παίκτης παίρνει 1/2 πόντο.
```
NEW:
```
Σε πολλές εκδοχές το παιχνίδι τελειώνει με το πρώτο ματ: όποιος κάνει το ματ παίρνει $1$ πόντο, όποιος το δέχεται $0$ και ο τρίτος παίκτης $1/2$.
```
Evidence: The original gives the same words to winner and loser.

OLD:
```
Τα πιόνια κινούνται όσο το δυνατόν περισσότερο όπως στο τυπικό σκάκι.
```
NEW:
```

```
Evidence: Επανάληψη· αντιφάσκει με την πρόταση για τα πιόνια πιο κάτω.

OLD:
```
Τα πιόνια μπορούν να κινηθούν προς οποιαδήποτε κατεύθυνση σε κάθετες ή οριζόντιες γραμμές. Στο κέντρο του πίνακα υπάρχουν συγκεκριμένοι κανόνες λεπτομερείς για κάθε κομμάτι. Σε αυτήν την παραλλαγή που σχεδιάστηκε από τον Zubrin, το παιχνίδι δεν τελειώνει όταν απειλείται ένας βασιλιάς. Ο τελευταίος βασιλιάς που παραμένει στο παιχνίδι κερδίζει το παιχνίδι.
```
NEW:
```
Για το κέντρο του πίνακα υπάρχουν ειδικοί κανόνες για κάθε κομμάτι. Στην παραλλαγή του Zubrin οι βασιλιάδες αιχμαλωτίζονται, και κερδίζει όποιος έχει τον τελευταίο βασιλιά στη σκακιέρα.
```
Evidence: https://en.wikipedia.org/wiki/Three-player_chess : «Pawns can move in any direction on vertical or horizontal lines» belongs to Tagiev’s triangular variant, not to the 4×8 board; Zubrin: «kings are captured, and the player with the last-remaining king wins».

OLD:
```
Κάθε παίκτης πρέπει να σκεφτεί δύο φορές μπροστά. Πρέπει δηλαδή να προσπαθήσει
```
NEW:
```
Κάθε παίκτης πρέπει να σκεφτεί διπλάσιες κινήσεις μπροστά, δηλαδή να προσπαθήσει
```
Evidence: https://en.wikipedia.org/wiki/Three-player_chess : «Each player must think twice as far ahead».

OLD:
```
τους σχετικές πηγές
```
NEW:
```
τις σχετικές πηγές
```
Evidence: Τυπογραφικό.

OLD:
```
alt="Σκάκι τριών παικτών"
```
NEW:
```
alt="Ξύλινη εξαγωνική σκακιέρα με λευκό, κόκκινο και μαύρο στρατό σε παράταξη"
```
Evidence: Η εικόνα ελέγχθηκε.

OLD:
```
alt="Σκάκι τριών παικτών - Εικόνα 2"
```
NEW:
```
alt="Εξαγωνική σκακιέρα με τρία χρώματα κελιών και δύο στρατούς, το εξαγωνικό σκάκι του Gliński"
```
Evidence: Η εικόνα ελέγχθηκε.

## 54 — Parallel Worlds Chess
OLD:
```
alt="Parallel Worlds Chess"
```
NEW:
```
alt="Τρεις σκακιέρες 8×8 κάτω από τον τίτλο Parallel worlds chess: δύο με πλήρεις στρατούς και μία άδεια στη μέση"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
R. W. Schmittberger τη
```
NEW:
```
R. Wayne Schmittberger τη
```
Evidence: https://en.wikipedia.org/wiki/Parallel_worlds_chess : «invented by R. Wayne Schmittberger in the 1980s».

OLD:
```
και παίκτες μπορούν
```
NEW:
```
και οι παίκτες μπορούν
```
Evidence: Γραμματική.

OLD:
```
<h3 style="text-align: justify;">Οι ειδικοί κανόνες κινήσεων:</h3>
```
NEW:
```
<h3 style="text-align: justify;">Οι ειδικοί κανόνες κινήσεων</h3>
```
Evidence: Επικεφαλίδα.

OLD:
```
<p style="text-align: justify;">Οι κανόνες του <strong>επιπέδου 2</strong> προσθέτουν μια ενδιαφέρουσα διάσταση στο παιχνίδι. Για παράδειγμα, τα κομμάτια μπορεί να έχουν τη δυνατότητα να κινούνται σε και από το επίπεδο 2 με διαφορετικό τρόπο ή να ενεργούν ως "διάδρομοι" για να μεταφερθούν στρατηγικά από το επίπεδο 1 ή 3 σε άλλες θέσεις.</p>
```
NEW:
```
<ul style="text-align: justify;"><li>Σε κάθε γύρο ο παίκτης κινεί έως τρία κομμάτια του, το καθένα μία φορά. Οι κινήσεις πρέπει να καταλήγουν σε διαφορετικά επίπεδα. Στον πρώτο γύρο ο Λευκός κινεί το πολύ δύο.</li><li>Όλα τα κομμάτια εκτός από τους βασιλιάδες μπορούν να ανεβούν ή να κατεβούν ένα επίπεδο, κατακόρυφα, σε άδειο τετράγωνο.</li><li>Στα επίπεδα 1 και 3 ισχύουν οι γνωστοί κανόνες για κινήσεις, αιχμαλωσίες και προαγωγές.</li><li>Στο <strong>επίπεδο 2</strong> όλα τα κομμάτια κινούνται σαν βασίλισσες, αλλά δεν επιτρέπονται αιχμαλωσίες ούτε προαγωγή.</li></ul>
```
Evidence: https://en.wikipedia.org/wiki/Parallel_worlds_chess : «a player may move up to three of their pieces … (On the first turn, however, White may move no more than two pieces.) … none of these moves may end on the same level»; «All pieces except kings can move straight up or down one level to an empty square»; «On level 2 … All pieces move as chess queens; Captures are not permitted; A pawn that moves to the last rank does not promote»; «The first player to capture either enemy king wins the game». The old text gave no real rule («μπορεί να έχουν τη δυνατότητα …»).

OLD:
```
<p style="text-align: justify;">Η ιδέα πίσω από αυτή την παραλλαγή είναι να προσφέρει <strong>τρισδιάστατο σκάκι</strong>, το οποίο απαιτεί από τους παίκτες να σκέφτονται σε πολλαπλά επίπεδα και να αναπτύσσουν στρατηγικές που λαμβάνουν υπόψη τη θέση σε τρία επίπεδα ταυτόχρονα, αντί για ένα.</p>
```
NEW:
```
<p style="text-align: justify;">Κερδίζει όποιος πρώτος αιχμαλωτίσει έναν από τους δύο αντίπαλους βασιλιάδες. Το μεσαίο επίπεδο λειτουργεί σαν πέρασμα: ένα κομμάτι ανεβαίνει εκεί, κινείται γρήγορα σαν βασίλισσα και κατεβαίνει ή ανεβαίνει σε άλλο σημείο του επόμενου κόσμου. Έτσι το παιχνίδι ανήκει στα <strong>τρισδιάστατα</strong> σκάκια.</p>
```
Evidence: https://en.wikipedia.org/wiki/Parallel_worlds_chess : «a player may move up to three of their pieces … (On the first turn, however, White may move no more than two pieces.) … none of these moves may end on the same level»; «All pieces except kings can move straight up or down one level to an empty square»; «On level 2 … All pieces move as chess queens; Captures are not permitted; A pawn that moves to the last rank does not promote»; «The first player to capture either enemy king wins the game». The old text gave no real rule («μπορεί να έχουν τη δυνατότητα …»).

OLD:
```
<hr style="text-align: justify;" /><p style="text-align: justify;"><strong>Αν σκεφτούμε τον Magnus Carlsen να παίζει σε αυτή την παραλλαγή με μια τεχνητή νοημοσύνη</strong>, θα ήταν μια εκπληκτική πρόκληση, καθώς πρέπει να σκεφτεί σε τρία διαφορετικά επίπεδα ταυτόχρονα, κάτι που απαιτεί πολύπλοκο στρατηγικό σχεδιασμό και εξαιρετική αντίληψη του χώρου.</p>
```
NEW:
```

```
Evidence: The Carlsen paragraph is a hypothetical with no content; removed.

## 55 — Διπλό σκάκι
OLD:
```
alt="Διπλό Σκάκι: Η Σκακιστική Πρόκληση του Julian S. Grant Hayward"
```
NEW:
```
alt="Σκακιέρα με 16 στήλες και 12 γραμμές και δύο πλήρεις στρατούς δίπλα δίπλα για κάθε πλευρά"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
Φανταστείτε έναν κόσμο όπου το κλασικό παιχνίδι του σκακιού αποκτά μια εντελώς νέα διάσταση. Το 1916
```
NEW:
```
Το 1916
```
Evidence: Διαφημιστική εισαγωγή χωρίς πληροφορία.

OLD:
```
"Διπλό Σκάκι"</a>, μια συναρπαστική παραλλαγή που αλλάζει τις ισορροπίες του παιχνιδιού και απαιτεί ακόμα μεγαλύτερη στρατηγική σκέψη.
```
NEW:
```
«διπλό σκάκι»</a>, μια παραλλαγή όπου κάθε παίκτης έχει δύο στρατούς. Οι κανόνες δημοσιεύτηκαν στο British Chess Magazine τον Ιανουάριο του 1929.
```
Evidence: https://en.wikipedia.org/wiki/Double_chess : «invented by Julian S. Grant Hayward in 1916 … The rules were published in the January 1929 issue of British Chess Magazine».

OLD:
```
Το παιχνίδι παίζεται σε μια σκακιέρα διαστάσεων 12×16, μια εντυπωσιακά μεγαλύτερη εκδοχή της παραδοσιακής 8×8 σκακιέρας.
```
NEW:
```
Το παιχνίδι παίζεται σε σκακιέρα με $16$ στήλες και $12$ γραμμές, δηλαδή $16\cdot 12=192$ τετράγωνα, τριπλάσια από τα $64$ της συνηθισμένης.
```
Evidence: 192 = 3·64; board as in the picture (a–p, 1–12).

OLD:
```
Διπλά πιόνια, βασίλισσες, πύργους, αξιωματικούς και άλογα, με όλες τις γνωστές κινήσεις και κανόνες.
```
NEW:
```
Διπλάσια κομμάτια: δύο βασιλιάδες, δύο βασίλισσες, από τέσσερις πύργους, αξιωματικούς και ίππους και $16$ πιόνια, με τις γνωστές κινήσεις.
```
Evidence: Counted in the picture: 32 men each side.

OLD:
```
Σκοπός: Ο κάθε παίκτης προσπαθεί να ΄κάμει ματ στους δύο βασιλιάδες του αντιπάλου, κάτι που απαιτεί συνδυαστική σκέψη και επιδέξιο σχεδιασμό.</li>
```
NEW:
```
Σκοπός: κερδίζει όποιος κάνει ματ σε <b>έναν</b> από τους δύο αντίπαλους βασιλιάδες.</li><li>Στην πρώτη του κίνηση το πιόνι προχωρά έως και τέσσερα τετράγωνα. Ισχύει και το αν πασάν.</li><li>Κάθε βασιλιάς κάνει ροκέ μόνο στη δική του μισή σκακιέρα.</li>
```
Evidence: https://en.wikipedia.org/wiki/Double_chess : «A player wins by checkmating either enemy king»; «Pawns have an initial up-to-four step option. En passant captures are permitted»; «A king may castle only on its own half of the board». The old text said both kings: wrong.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Τον Απρίλιο του 1929 ο J. R. Capablanca και ο Géza Maróczy έπαιξαν στο Λονδίνο αγώνα τεσσάρων παρτίδων διπλού σκακιού. Ο Capablanca κέρδισε δύο παρτίδες και οι άλλες δύο έληξαν ισόπαλες.</p>
</article>
```
Evidence: https://en.wikipedia.org/wiki/Double_chess : «a four-game match was held with Géza Maróczy on 22nd to 26th April 1929 at the Royal Automobile Club, Pall Mall, London. Capablanca won the match (+2−0=2)».

## 56 — σκάκι κοινωνικής απόστασης
OLD:
```
alt="♟️ Σκάκι Κοινωνικής Απόστασης (Social Distancing Chess Variant)"
```
NEW:
```
alt="Σκακιέρα με 15 στήλες και 12 γραμμές, όπου τα κομμάτια και τα πιόνια απέχουν ένα τετράγωνο μεταξύ τους"
```
Evidence: Η εικόνα ελέγχθηκε· το παλιό alt επαναλάμβανε τον τίτλο.

OLD:
```
Το βασικό concept:
```
NEW:
```
Η βασική ιδέα:
```
Evidence: Αγγλική λέξη.

OLD:
```
Η αρχική θέση είναι ίδια με το κλασικό σκάκι.
```
NEW:
```
Κάθε παίκτης έχει τον συνηθισμένο στρατό, στη συνηθισμένη σειρά. Ανάμεσα σε δύο γειτονικά κομμάτια όμως μένει μία άδεια στήλη, και ανάμεσα στα κομμάτια και στα πιόνια μία άδεια γραμμή.
```
Evidence: The picture shows it: pieces on files a, c, e, g, i, k, m, o and ranks 1, 3, 10, 12. With the normal array on 8×8 every man has neighbours, so the rule of the article would be broken before the first move.

OLD:
```
Το ταμπλό είναι 8×8.
```
NEW:
```
Γι’ αυτό η σκακιέρα της εικόνας έχει $15$ στήλες (a–o) και $12$ γραμμές, δηλαδή $180$ τετράγωνα.
```
Evidence: Counted in the picture: files a–o (15), ranks 1–12; 15·12 = 180.

OLD:
```
Δεν επιτρέπεται ροκέ αν ο βασιλιάς περνά δίπλα από άλλο κομμάτι.
```
NEW:
```
Το συνηθισμένο ροκέ δεν επιτρέπεται, γιατί στο τέλος του ο βασιλιάς και ο πύργος στέκονται δίπλα δίπλα.
```
Evidence: After castling king and rook are always on adjacent squares (g1/f1, c1/d1), which the rule forbids.

OLD:
```
Φαγώματα (Captures)
```
NEW:
```
Αιχμαλωσίες
```
Evidence: Αγγλική λέξη.

OLD:
```
<strong data-end="1791" data-start="1769">τηρεί την απόσταση</strong>.</p>
```
NEW:
```
<strong data-end="1791" data-start="1769">τηρεί την απόσταση</strong>. Επομένως ο βασιλιάς και τα πιόνια δεν παίρνουν ποτέ κομμάτι και ένα πιόνι δεν δίνει ποτέ σαχ: για να γίνει αυτό, θα έπρεπε να βρίσκονται ήδη σε γειτονικά τετράγωνα.</p>
```
Evidence: A king captures only on an adjacent square and a pawn only on a diagonally adjacent one, so both men would already stand next to each other, which rule 2 forbids.

OLD:
```
Το παιχνίδι είναι πιο αργό και απαιτεί μεγαλύτερη στρατηγική σκέψη.
```
NEW:
```
Στη μεγαλύτερη σκακιέρα χρειάζονται περισσότερες κινήσεις για να συναντηθούν οι δύο στρατοί.
```
Evidence: «requires more strategic thinking» has no support; the new sentence follows from the 12 ranks.

OLD:
```
<span style="font-size: small;">🧩</span>
```
NEW:
```

```
Evidence: Emoji στην επικεφαλίδα.

OLD:
```
<span style="font-size: small;">♞</span>
```
NEW:
```

```
Evidence: Emoji στην επικεφαλίδα.

OLD:
```
style="text-align: justify;">📏 Φανταστείτε
```
NEW:
```
style="text-align: justify;">Φανταστείτε
```
Evidence: Emoji.

## TITLE 29: Πόσοι ίπποι χρειάζονται για να ελέγχουν όλα τα τετράγωνα της σκακιέρας;
## TITLE 30: Τρεις βασίλισσες εναντίον επτά ίππων: Η παραλλαγή «Charge of the Light Brigade»
## TITLE 31: Σε πόσες κινήσεις φτάνει ο ίππος από το δ5 σε κάθε τετράγωνο της σκακιέρας;
## TITLE 32: Σκάκι τεσσάρων παικτών: Η σταυροειδής σκακιέρα με τα 160 τετράγωνα
## TITLE 33: Μαστροβασίλης – Marechal (2011): Ματ σε 2 κινήσεις με θυσία της βασίλισσας
## TITLE 34: Θυσία βασίλισσας στο ε5 και ματ σε 2 κινήσεις: Πού γίνεται το ματ;
## TITLE 35: Τα μαύρα έχουν 37 βασίλισσες, παίζουν τα λευκά: Σε πόσες κινήσεις κάνουν ματ;
## TITLE 37: Η βασίλισσα παίρνει τον ίππο στο θ6: Παγίδα ή εξαιρετική κίνηση;
## TITLE 38: Karpov – Taimanov, Λένινγκραντ 1977: Το σαχ με τον ίππο στο η3
## TITLE 40: Θυσία πύργου στο β8 και ματ σε 4 κινήσεις: Ποια είναι η συνέχεια;
## TITLE 41: Averbakh – Spassky, Λένινγκραντ 1956: Θυσία ίππου από δύσκολη θέση
## TITLE 42: Topalov – Shirov, Linares 1998: Θυσία αξιωματικού στο φινάλε
## TITLE 43: Levitzky – Marshall, Breslau 1912: Η βασίλισσα που παίρνεται με τρεις τρόπους
## TITLE 44: Brzozka – Bronstein, Miskolc 1963: Θυσία πύργου σε κλειστή θέση
## TITLE 45: Ivanchuk – Shirov, Wijk aan Zee 1996: Θυσία βασίλισσας στο η7
## TITLE 46: Anand – Ivanchuk, Las Palmas 1996: Θυσία πύργου και αλλαγή βασιλισσών
## TITLE 47: Vladimirov – Epishin, ΕΣΣΔ 1987: Ήσυχη κίνηση αντί για τη βασίλισσα
## TITLE 48: Kholmov – Bronstein, Κίεβο 1964: Θυσία ίππου στο γ6
## TITLE 49: Hindle – Möhring, Τελ Αβίβ 1964: Θυσία αξιωματικού σε φινάλε με πιόνια
## TITLE 50: Bischoff – Nogueiras, Αβάνα 1998: Θυσία βασίλισσας στο θ7
## TITLE 51: Chad: Σκακιστική παραλλαγή με έναν βασιλιά και οκτώ πύργους σε πίνακα 12×12
## TITLE 52: Το παιχνίδι του Balbo: Σκάκι σε ρόμβο με 70 τετράγωνα (1974)
## TITLE 53: Σκάκι τριών παικτών: Η σκακιέρα με τα 96 τετράγωνα και οι κανόνες
## TITLE 54: Σκάκι Παράλληλων Κόσμων: Κανόνες της παραλλαγής με τρεις σκακιέρες
## TITLE 55: Διπλό σκάκι: Δύο στρατοί για κάθε παίκτη σε σκακιέρα 16×12 (1916)
## TITLE 56: Σκάκι κοινωνικής απόστασης: Κανένα κομμάτι δίπλα σε άλλο

## UNVERIFIED
- #34, #37, #40: the games (ChessMood and chess.com style pictures) were searched by position and moves (WebSearch, four queries), no players found; the text names nobody.
- #38: the chess.com blog, the pressreader column and chessgames.com answer 403 to scripts; names, year and the move 38...Ng3+ come from the search index of these pages; the analysis is my own.
- #33: same for the Washington Times column.
- #56: no source for the rules found (searches «social distancing chess» on chessvariants, chess.com, ChessBase); a chess.com «SDC» has quite different rules. The post does not claim an inventor. The rules were made to agree with the picture.

## NOTES
- #39 / sk3#22, answer for the kept post (sk3B_retro.py, all unmoves by program): the last move was White's Ρδ1×γ1, capturing a black knight. Black did not move last: the king could only have come from α3 or β3, which the pawns β2 and γ2, still on their starting squares, attack. The pawns have not moved and the rook β1 has no square to come from. If the knight had just played β3–α1, or the king δ1–γ1 without capturing, Black's previous move would have been impossible (his king could only have come from an attacked square, and there is no other black man). So the king captured on γ1 the man that had just moved there, and only a knight can reach γ1 (from β3, δ3 or ε2). The king on α2 is now stalemated.
- #30: my own test with Stockfish 16 (12 games of 0.08 s a move, two random pawn moves first, normal promotion rules): 4 wins for the queens, 5 for the knights, 3 draws; static evaluation +6 for White. Too fast and with other promotion rules, so it does not refute Muller; the text says «ο Muller αναφέρει».
- #41–#50: img src and links moved from timkr.home.xs4all.nl (301) to https://timkr.mijnweb.site (200). The series order 1η–10η is Krabbé's ranking 1–10; the rank is in each text.
- #41, #42, #44–#50: move lists identical with Krabbé's page and legal; only #43 had notation errors (and #46 a missing space).
- #33, #34, #37, #38, #40: the picture itself shows the first move, so the statement names it.
- 1501743440853031322 (live, «Διπλό Σκάκι», two moves per turn) is a different game from #55: no duplicate.

## DESC
- 29: Μια διάταξη ίππων που ελέγχει και τα 64 τετράγωνα της σκακιέρας, με το ελάχιστο πλήθος ίππων και τον έλεγχό του.
- 30: Η αρχική θέση και οι κανόνες μιας παραλλαγής όπου ο Λευκός έχει τρεις βασίλισσες και ο Μαύρος επτά ίππους. Ποιος υπερτερεί;
- 31: Σκακιέρα με τον ελάχιστο αριθμό κινήσεων που χρειάζεται ένας ίππος για να πάει από το δ5 σε κάθε άλλο τετράγωνο.
- 32: Πώς είναι η σκακιέρα για τέσσερις παίκτες, με ποιους δύο τρόπους παίζεται και από πότε είναι γνωστό το παιχνίδι.
- 33: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις στην παρτίδα Μαστροβασίλης – Marechal, Capelle-la-Grande 2011.
- 34: Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις, αφού προσφέρουν τη βασίλισσα στο ε5 σε βασιλιά και ίππο.
- 35: Μια επινοημένη θέση με 37 μαύρες βασίλισσες, όπου τα λευκά έχουν βασίλισσα και έξι πύργους και παίζουν πρώτα.
- 37: Παίζουν τα λευκά και η βασίλισσα μπορεί να πάρει τον ίππο στο θ6 με σαχ. Τι γίνεται αν ο βασιλιάς την πάρει;
- 38: Παίζουν τα μαύρα στην παρτίδα Karpov – Taimanov του 1977: γιατί το σαχ του ίππου στο η3 κερδίζει;
- 40: Παίζουν τα λευκά και κάνουν ματ σε τέσσερις κινήσεις, αρχίζοντας με θυσία πύργου δίπλα στον μαύρο βασιλιά.
- 41: Ολόκληρη η παρτίδα Averbakh – Spassky (1956) με τη θυσία ίππου που ο Tim Krabbé έβαλε πρώτη στον κατάλογό του.
- 42: Ολόκληρη η παρτίδα Topalov – Shirov (Linares 1998) και εξήγηση της θυσίας αξιωματικού στην 47η κίνηση.
- 43: Ολόκληρη η παρτίδα Levitzky – Marshall (1912) και οι βαριάντες μετά την τελευταία κίνηση της μαύρης βασίλισσας.
- 44: Ολόκληρη η παρτίδα Brzozka – Bronstein (1963) και η θυσία πύργου που άνοιξε την κλειστή θέση στην 48η κίνηση.
- 45: Ολόκληρη η παρτίδα Ivanchuk – Shirov (1996), όπου τα λευκά έδωσαν τη βασίλισσα για δύο ελαφρά κομμάτια.
- 46: Ολόκληρη η παρτίδα Anand – Ivanchuk (1996) και εξήγηση της θυσίας πύργου για αξιωματικό στη 14η κίνηση.
- 47: Ολόκληρη η παρτίδα Vladimirov – Epishin (1987), όπου τα λευκά δεν πήραν πίσω τη βασίλισσα αλλά έπαιξαν αξιωματικό.
- 48: Ολόκληρη η παρτίδα Kholmov – Bronstein (1964) και οι βαριάντες μετά τη θυσία του ίππου στην 18η κίνηση.
- 49: Ολόκληρη η παρτίδα Hindle – Möhring (1964) και εξήγηση της θυσίας αξιωματικού στην 69η κίνηση του φινάλε.
- 50: Ολόκληρη η παρτίδα Bischoff – Nogueiras (1998) και τι ακολουθεί μετά τη θυσία βασίλισσας στην 38η κίνηση.
- 51: Οι βασικοί κανόνες του Chad, της παραλλαγής του Christian Freeling (1979) με βασιλιά και οκτώ πύργους ανά παίκτη.
- 52: Η σκακιέρα των 70 τετραγώνων του G. Balbo και οι δύο διαφορές στους κανόνες: ροκέ και προαγωγή πιονιού.
- 53: Πώς παίζεται το σκάκι με τρεις παίκτες, ποια σκακιέρα χρησιμοποιείται και πώς αποφεύγεται η συμμαχία των δύο.
- 54: Οι κανόνες του Parallel Worlds Chess του R. Wayne Schmittberger, που παίζεται σε τρεις σκακιέρες 8×8 με δύο στρατούς.
- 55: Οι κανόνες του διπλού σκακιού του Julian S. Grant Hayward και ο αγώνας Capablanca – Maróczy του 1929.
- 56: Οι κανόνες μιας παραλλαγής όπου κανένα κομμάτι δεν στέκεται δίπλα σε άλλο, σε σκακιέρα με 15 στήλες και 12 γραμμές.
