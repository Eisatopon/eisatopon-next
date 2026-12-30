# sk1 group A: posts 0–28

## DUP sk1#1 5500213200688761611 sk1#3 1197520888628282747
KEEP sk1#1 5500213200688761611, DELETE sk1#3 1197520888628282747. The same picture file and the same text (FEN Nk4bR/N4Q2/8/8/8/P7/KPP5/3q2BB).

## DUP sk1#6 7674086322640434992 sk3#77 124670802401422194
KEEP sk1#6 7674086322640434992, DELETE sk3#77 124670802401422194. The same position (FEN B5KR/1r5B/6R1/2b1p1p1/2P1k1P1/1p2P2p/1P2P2P/3N1N2, both pictures read) and the same question; neither has more text.

## DUP sk1#10 1755216064833593131 sk3#83 5137082044017258081
KEEP sk1#10 1755216064833593131, DELETE sk3#83 5137082044017258081. The same position (58 black queens, white Kh8 and pawn h7). The text of sk3#83 is wrong («18 Βασίλισσες» in the title, «1 Λευκή Βασίλισσα» in the text; White has no queen).

## DUP sk3#85 6203797047485628316 sk1#2 6319019855624117400
KEEP sk3#85 6203797047485628316, DELETE sk1#2 6319019855624117400. Infinite chess: sk1#2 is one question and a picture, sk3#85 is a full article on the same subject, clearly more.

## DUP live 3841717763921135909 sk1#11 4967405910941083119
KEEP 3841717763921135909 (live-done, «Η περιοδεία του ίππου»), DELETE sk1#11 4967405910941083119. The kept post has the same animation Knights-Tour-Animation.gif, the move of the knight, Euler, a full tour and the closed tours. The sentence «ο Euler ήταν ο πρώτος» of sk1#11 is also inexact (Wikipedia, Knight's tour: «After Nilakantha, one of the first mathematicians to investigate the knight's tour was Leonhard Euler»).

Inside the collections (no post is deleted): posts 19 and 20 had three problems in common (chesspuzzle 299204, 299197, 299196) and posts 21 and 22 one (299140). They stay in 19 and 21 and are removed from 20 and 22 by the edits below.

## 0 — Caro-Kann, mate in 1
OLD:
```
Τα λευκά κάνουν ματ σε μία κίνηση.<br />
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε μία κίνηση.<br />
```
Evidence: full sentence, side to move.

OLD:
```
alt="▪ Σκάκι - 8"/></a></div></div>
```
NEW:
```
alt="Σκακιστική θέση ανοίγματος: μαύρος βασιλιάς στο ε8, λευκή βασίλισσα στο ε2 και λευκός ίππος στο ε4"/></a></div><p style="text-align:left;"><b>Λευκά:</b> Ρε1, Βε2, Πα1, Πθ1, Αγ1, Αζ1, Ιε4, Ιη1, πιόνια α2, β2, γ2, δ4, ζ2, η2, θ2. <b>Μαύρα:</b> Ρε8, Βδ8, Πα8, Πθ8, Αγ8, Αζ8, Ιδ7, Ιζ6, πιόνια α7, β7, γ6, ε7, ζ7, η7, θ7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιδ6#</b> Είναι πνιγηρό ματ: τα διπλανά τετράγωνα του μαύρου βασιλιά είναι όλα πιασμένα από δικά του κομμάτια. Το πιόνι ε7 δεν μπορεί να πάρει τον ίππο, γιατί είναι καρφωμένο από τη βασίλισσα του ε2.</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details><p style="text-align:left;">Στη θέση φτάνουμε στην άμυνα Caro-Kann: 1.ε4 γ6 2.δ4 δ5 3.Ιγ3 δ×ε4 4.Ι×ε4 Ιδ7 5.Βε2 Ιηζ6.</p></div>
```
Evidence: mate.py (full search): one key Nd6#. python-chess: 1.e4 c6 2.d4 d5 3.Nc3 dxe4 4.Nxe4 Nd7 5.Qe2 Ngf6 gives exactly this position; e7 pawn pinned on the e-file.

## 1 — mate in 1
OLD:
```
alt="Ματ σε 1"/></a></div>
```
NEW:
```
alt="Σκακιστική θέση: μαύρος βασιλιάς στο β8, λευκοί ίπποι στα α7 και α8, λευκή βασίλισσα στο ζ7"/></a></div><p style="text-align:left;"><b>Λευκά:</b> Ρα2, Βζ7, Πθ8, Αη1, Αθ1, Ια7, Ια8, πιόνια α3, β2, γ2. <b>Μαύρα:</b> Ρβ8, Βδ1, Αη8.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ββ3#</b> Η λευκή βασίλισσα είναι καρφωμένη από τον αξιωματικό η8, άρα κινείται μόνο πάνω στη διαγώνιο η8–α2. Από το β3 δίνει σαχ στη στήλη β. Ο αξιωματικός η8 δεν μπορεί να την πάρει, γιατί είναι και αυτός καρφωμένος, από τον πύργο θ8.</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details>
```
Evidence: mate.py (full search): one key Qb3#; tries: Qxg8+ Qd8, Rxg8+ Qd8, Bh2+ Qd6. Bg8 pinned on the 8th rank, Qf7 pinned on g8–a2.

## 4 — rook ending, White wins
OLD:
```
Παίζουν τα λευκά και κερδίσζουν.
```
NEW:
```
Παίζουν τα λευκά και κερδίζουν.
```
Evidence: typo.

OLD:
```
alt="Ματ σε 1"/></a></div>
```
NEW:
```
alt="Σκακιστική θέση: λευκός πύργος στο δ4 και πιόνι στο θ6, μαύρος πύργος στο α7 και μαύρος βασιλιάς στο ε7"/></a></div><p style="text-align:left;"><b>Λευκά:</b> Ρθ2, Πδ4, πιόνια η2, θ3, θ6. <b>Μαύρα:</b> Ρε7, Πα7, πιόνια ε6, ζ7, η6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πδ8!</b> Τα λευκά θυσιάζουν τον πύργο, για να κάνει βασίλισσα το πιόνι θ.<br />• 1…Ρ×δ8 2.θ7 και το πιόνι γίνεται βασίλισσα στο θ8: ο μαύρος βασιλιάς και ο πύργος δεν προλαβαίνουν.<br />• 1…Πα8 2.Π×α8 και τα λευκά έχουν έναν πύργο παραπάνω.<br />• Σε άλλη κίνηση του μαύρου πύργου στη στήλη α, π.χ. 1…Πα4, πάλι 2.θ7 και το πιόνι γίνεται βασίλισσα.<br />Το αμέσως 1.θ7; δεν κερδίζει, γιατί 1…Πα8 και ο πύργος φυλάει το θ8.</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details>
```
Evidence: mate.py --sf (Stockfish, 15 s): 1.Rd8 +342 cp, next best 1.g4 +20; after 1.h7 Ra8 the score is −6. After 1.Rd8 every black reply is +340 or more. It is not a mate in 1 (the old title was wrong): White has no mating move.

## 5 — mate in 1
OLD:
```
alt="Ματ σε 1"/></div>
```
NEW:
```
alt="Σκακιστική θέση: μαύρος βασιλιάς στο δ7, λευκός βασιλιάς στο ζ7, λευκό πιόνι στο γ7"/></div><p style="text-align:left;"><b>Λευκά:</b> Ρζ7, Πδ1, πιόνια β6, γ7. <b>Μαύρα:</b> Ρδ7, Βδ8, Πβ8, Πη8, Αγ8, Αδ6, Αθ7, Ιγ5, Ιε6, πιόνια α7, ε2, ζ6, θ5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.γ×β8=Ι#</b> Το πιόνι παίρνει τον πύργο και γίνεται ίππος, όχι βασίλισσα. Ο ίππος δίνει σαχ στο δ7 και ελέγχει και το γ6. Ο αξιωματικός δ6 δεν μπορεί να πάρει τον ίππο, γιατί είναι καρφωμένος από τον πύργο δ1. Αν 1.γ×δ8=Β+, τα μαύρα απαντούν 1…Ρ×δ8.</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details>
```
Evidence: mate.py (full search): one key cxb8=N#; cxd8=Q+ is answered by Kxd8, Kc6, Rxd8, Nxd8+. Bd6 pinned by Rd1.

## 6 — Fabel, the move that does not mate
OLD:
```
Παίζουν τα λευκά. Όλες οι κινήσεις οδηγούν σε ματ σε μία κίνηση, εκτός από μία. Μπορείτε να τη βρείτε;
```
NEW:
```
Παίζουν τα λευκά. Έχουν 14 νόμιμες κινήσεις και όλες κάνουν αμέσως ματ, εκτός από μία. Ποια κίνηση δεν κάνει ματ;
```
Evidence: python-chess: 14 legal moves, 13 are mate, only Rc6+ is not (Rxh7).

OLD:
```
alt="Ματ σχεδόν από παντού"/></a></div>
```
NEW:
```
alt="Σκακιστική θέση: μαύρος βασιλιάς στο ε4, λευκοί αξιωματικοί στα α8 και θ7, λευκοί πύργοι στα η6 και θ8"/></a></div><p style="text-align:left;"><b>Λευκά:</b> Ρη8, Πη6, Πθ8, Αα8, Αθ7, Ιδ1, Ιζ1, πιόνια β2, γ4, ε2, ε3, η4, θ2. <b>Μαύρα:</b> Ρε4, Πβ7, Αγ5, πιόνια β3, ε5, η5, θ3.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πγ6+</b> είναι η μόνη κίνηση που δεν κάνει ματ. Ο πύργος φεύγει από το η6 και ο αξιωματικός θ7 δίνει σαχ, αλλά στο γ6 ο πύργος κλείνει τη διαγώνιο α8–ε4. Έτσι ο μαύρος πύργος β7 δεν είναι πια καρφωμένος και παίζει 1…Π×θ7.</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details><p style="text-align:left;">Το πρόβλημα είναι του Karl Fabel (<i>Rätselstunde</i>, Ιούνιος 1952).</p>
```
Evidence: python-chess: non-mating move Rc6+, only reply Rxh7. Source: https://en.chessbase.com/post/chessbase-chrismas-puzzles-2014-solutions-2 : «Dr. Karl Fabel, Rätselstunde, June 1952 … Solution: 1. Rc6+ is the only move that does not deliver …».

## 7 — mate in 1
OLD:
```
alt="Ματ σε 1"/></div>
```
NEW:
```
alt="Σκακιστική θέση: μαύρος βασιλιάς στο ε5 ανάμεσα σε λευκούς ίππους στα δ5 και ζ5"/></div><p style="text-align:left;"><b>Λευκά:</b> Ρδ1, Βη6, Πβ5, Πθ5, Αα7, Αε4, Ιδ5, Ιζ5, πιόνια β7, δ3, δ7, ζ3, ζ7, θ7. <b>Μαύρα:</b> Ρε5, Βα6, Πβ2, Πθ2, Αε8, Αη3, Ιβ3, Ιη4.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιθ4#</b> Ο ίππος φεύγει από το ζ5 και ανοίγει την 5η γραμμή για τον πύργο θ5. Κάθε άλλη κίνηση αυτού του ίππου δίνει επίσης σαχ, αλλά τα μαύρα απαντούν 1…Π×θ5. Στο θ4 ο ίππος κλείνει τη στήλη θ στον πύργο θ2.</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details>
```
Evidence: mate.py (full search): one key Nh4#; Ng7, Nfe7, Nh6, Nd6, Nd4, Nxg3, Nfe3 are all checks answered by Rxh5.

## 8 — nine queens
OLD:
```
΄Παίζουν
```
NEW:
```
Παίζουν
```
Evidence: stray accent.

OLD:
```
alt="Ματ σε 1"/></a></div>
```
NEW:
```
alt="Σκακιστική θέση με εννέα λευκές βασίλισσες και μαύρο βασιλιά στο ζ4"/></a></div><p style="text-align:left;"><b>Λευκά:</b> Ρε2, Βα3, Βα5, Βγ2, Βγ8, Βδ1, Βε6, Βζ8, Βθ1, Βθ3, Πα4, Πη8, Αα1, Αβ1, Ιε1, Ιε7. <b>Μαύρα:</b> Ρζ4, Βα8, Ββ8, Πγ4, Πζ6, Αη1, Αθ7, Ιθ5, Ιθ6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βη5#</b> Παίζει η βασίλισσα του α5. Στο η5 την υποστηρίζει ο πύργος η8, άρα ο βασιλιάς δεν μπορεί να την πάρει, και κανένα άλλο μαύρο κομμάτι δεν φτάνει εκεί. Τα υπόλοιπα σαχ των λευκών αντικρούονται με πάρσιμο ή με παρεμβολή.</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details>
```
Evidence: mate.py (full search): one key Qg5# (from a5); all the other checks (listed by script) have at least one legal reply.

## 9 — six queens
OLD:
```
΄Παίζουν
```
NEW:
```
Παίζουν
```
Evidence: stray accent.

OLD:
```
alt="Ματ σε 1"/></a></div>
```
NEW:
```
alt="Σκακιστική θέση με έξι λευκές βασίλισσες και μαύρο βασιλιά στο ε3"/></a></div><p style="text-align:left;"><b>Λευκά:</b> Ρε1, Βδ1, Βδ8, Βε8, Βζ1, Βζ8, Βθ6, Πβ4, Πθ3, Αα7, Ια1, Ιζ2, Ιη7, πιόνια β2, η3. <b>Μαύρα:</b> Ρε3, Βη5, Πγ5, Αα5, Αα6, Αδ6, Ιε7, Ιζ6, Ιθ7, πιόνια β3, θ5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιζ5#</b> Τρία μαύρα κομμάτια κοιτάζουν το ζ5, αλλά είναι και τα τρία καρφωμένα: ο πύργος γ5 από τον αξιωματικό α7, η βασίλισσα η5 από τη βασίλισσα θ6 και ο ίππος ε7 από τη βασίλισσα ε8.</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details>
```
Evidence: mate.py (full search): one key Nf5#; attackers of f5: Rc5, Qg5, Ne7, all pinned (python-chess pin()).

## 10 — 58 black queens
OLD:
```
alt="Ματ σε 1"/></div>
```
NEW:
```
alt="Σκακιέρα γεμάτη μαύρες βασίλισσες· λευκός βασιλιάς στο θ8, λευκό πιόνι στο θ7, μαύρος βασιλιάς στο θ6"/></div><p style="text-align:left;"><b>Λευκά:</b> Ρθ8, πιόνι θ7. <b>Μαύρα:</b> Ρθ6, Πζ7, Ιζ8, Ιη7 και 58 βασίλισσες σε όλα τα υπόλοιπα τετράγωνα.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.θ×η8=Ι#</b> Το πιόνι παίρνει τη βασίλισσα του η8 και γίνεται ίππος, που δίνει σαχ στο θ6. Οι δρόμοι προς το η8 είναι κλεισμένοι από τα μαύρα κομμάτια στα ζ8, ζ7 και η7, άρα καμία βασίλισσα δεν μπορεί να πάρει τον ίππο. Γύρω από τον μαύρο βασιλιά όλα τα τετράγωνα έχουν δικά του κομμάτια, εκτός από το θ7, που το φυλάει ο λευκός βασιλιάς.</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details><p style="text-align:left;">Η θέση είναι φτιαγμένη για το πρόβλημα: σε πραγματική παρτίδα δεν μπορούν να υπάρξουν 58 μαύρες βασίλισσες.</p>
```
Evidence: mate.py (full search): one key hxg8=N#; 58 black queens, all 64 squares are occupied.

## 12 — NRK trick problem
OLD:
```
alt="Έχει κόλπο"/></div></div>
```
NEW:
```
alt="Σκακιστική θέση: τα μαύρα κομμάτια και τα οκτώ μαύρα πιόνια στις δύο κάτω γραμμές, λευκά κομμάτια από πάνω τους"/></div></div>
```
Evidence: alt text describes the picture.

OLD:
```
Τα λευκά κάνουν ματ σε μία κίνηση (<i>υπάρχει ένα τέχνασμα</i>).</div>
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε μία κίνηση (<i>υπάρχει ένα τέχνασμα</i>).</div><details><summary>Απάντηση</summary><p style="text-align:left;">Η εικόνα μοιάζει να δείχνει τη σκακιέρα από την πλευρά των μαύρων. Αυτό όμως δεν γίνεται: τότε η μαύρη βασίλισσα και ο μαύρος βασιλιάς θα είχαν αλλάξει θέσεις χωρίς να έχει κινηθεί κανένα πιόνι. Άρα βλέπουμε τη σκακιέρα από την πλευρά των λευκών και τα μαύρα πιόνια έχουν φτάσει στη 2η γραμμή.<br />Με αυτή την οπτική, <b>Λευκά:</b> Ρε8, Βδ4, Πε3, Αθ4, Ιγ5, Ιζ5, πιόνι γ3. <b>Μαύρα:</b> Ρε1, Βδ1, Πα1, Πθ1, Αγ1, Αζ1, Ιβ1, Ιη1 και πιόνια στα α2, β2, γ2, δ2, ε2, ζ2, η2, θ2.<br /><b>1.Ιδ3#</b> Τα πιόνια γ2 και ε2 παίρνουν προς τα κάτω, άρα δεν μπορούν να πάρουν τον ίππο. Το πιόνι ζ2 το φυλάνε ο ίππος και ο αξιωματικός θ4, και κανένα άλλο μαύρο κομμάτι δεν φτάνει στο δ3.</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details>
```
Evidence: mate.py (full search): FEN with White at the bottom: one key Nd3#; turned by 180° there is no mate in 1. Source of the trick: https://www.futilitycloset.com/2024/07/18/black-and-white-288/ «Black could not have swapped king and queen without moving a pawn … So 1. Nd3#».

OLD:
```
<a href="https://www.futilitycloset.com/">futilitycloset</a>
```
NEW:
```
<a href="https://www.futilitycloset.com/2024/07/18/black-and-white-288/">Futility Closet</a>
```
Evidence: the exact page (200).

## 13 — 14×26 board
OLD:
```
alt="Ματ σε 1 Κίνηση σε Χαοτική Σκακιέρα – Μπορείς να το Βρεις;"/>
```
NEW:
```
alt="Σκακιέρα με 14 στήλες (a–n) και 26 γραμμές, γεμάτη κομμάτια· μαύρος βασιλιάς στο m15, λευκός βασιλιάς στο k23"/>
```
Evidence: alt text describes the picture.

OLD:
```
♟️ Σκακιστικό Puzzle
```
NEW:
```
Το πρόβλημα
```
Evidence: English word, emoji.

OLD:
```
White to move: Mate in 1!
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε μία κίνηση.
```
Evidence: English → Greek.

OLD:
```
Η παραπάνω σκακιέρα είναι εξαιρετικά ασυνήθιστη, με μεγάλο αριθμό κομματιών και πολύπλοκη διάταξη.
```
NEW:
```
Η σκακιέρα έχει 14 στήλες (a–n) και 26 γραμμές, με 232 κομμάτια: βασιλιάδες, βασίλισσες, πύργους, αξιωματικούς και ίππους, χωρίς πιόνια. Ο μαύρος βασιλιάς είναι στο m15 και ο λευκός στο k23. Τα κομμάτια κινούνται όπως στο κανονικό σκάκι.
```
Evidence: script sk1A_big.py: 232 pieces (n 55, R 49, r 36, b 36, B 22, Q 13, q 11, N 8, K, k), no pawns.

OLD:
```
<h2>❓ Ζητούμενο</h2>
```
NEW:
```
<h2>Ζητούμενο</h2>
```
Evidence: emoji.

OLD:
```
<h2>🧠 Σκέψη</h2>
```
NEW:
```
<h2>Υπόδειξη</h2>
```
Evidence: emoji.

OLD:
```
<p>Η λύση είναι πιο απλή απ’ όσο φαίνεται.</p>
```
NEW:
```
<p>Η λύση είναι πιο απλή απ’ όσο φαίνεται.</p>
<details><summary>Απάντηση</summary><p>Ο λευκός ίππος του j18 παίρνει τον αξιωματικό στο k16 και κάνει ματ: <b>1.Ιj18×k16#</b>.</p><p>Κανένα μαύρο κομμάτι δεν μπορεί να πάρει τον ίππο στο k16. Γύρω από τον μαύρο βασιλιά τα πέντε τετράγωνα l15, m14, m16, n14 και n15 έχουν δικά του κομμάτια. Από τα ελεύθερα, τα l16 και n16 τα φυλάει ο λευκός αξιωματικός του m17 και το l14 ο ίππος του k16.</p><p>Υπάρχουν κι άλλα σαχ, αλλά αντικρούονται: για παράδειγμα, το 1.Ιj18×l17+ απαντιέται με πάρσιμο του ίππου.</p></details>
```
Evidence: script sk1A_big.py (all 378 legal white moves on the 14×26 board): 6 checks, only N j18xk16 is mate; Nxl17+ has 3 replies (Bxl17, Nxl17, Rxl17).

## 14 — Kipping
OLD:
```
Τα λευκά κάνουν ματ σε δύο κινήσεις.
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
```
Evidence: full sentence.

OLD:
```
alt="Σκακιστικός γρίφος 1: ματ σε δύο κινήσεις"></div></div>
```
NEW:
```
alt="Σκακιστική θέση: μαύρος βασιλιάς στο θ8, λευκός βασιλιάς στο α2 και ένα λευκό πιόνι στο δ7"></div><i>James Kipping</i><p style="text-align:left;"><b>Λευκά:</b> Ρα2, πιόνι δ7. <b>Μαύρα:</b> Ρθ8, Βθ6, Πη8, Πθ3, Αβ4, Αθ7, Ιζ8, Ιη6, πιόνια α4, γ3, δ2, ε5, ζ2, ζ4, η2, η7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.δ8=Ι!</b> Το πιόνι γίνεται ίππος και όχι βασίλισσα. Ο μαύρος βασιλιάς είναι κλεισμένος από τα δικά του κομμάτια και κανένα μαύρο κομμάτι δεν ελέγχει το ζ7. Απειλεί 2.Ιζ7#. Καμία κίνηση των μαύρων δεν τη σταματά.</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details></div>
```
Evidence: mate.py (full search): one key d8=N, no mate in 1, all 36 black replies checked. https://www.futilitycloset.com/2011/08/27/ «Outmanned. By James Kipping. White to mate in two moves … underpromotes to a knight».

OLD:
```
http://www.futilitycloset.com/wp-content/uploads/2011/08/2011-08-27-outmanned.png
```
NEW:
```
https://www.futilitycloset.com/wp-content/uploads/2011/08/2011-08-27-outmanned.png
```
Evidence: https works (200 image/png), avoids mixed content.

## 15 — Loyd 1885
OLD:
```
Τα λευκά κάνουν ματ σε δύο κινήσεις.
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
```
Evidence: full sentence.

OLD:
```
alt="Σκακιστικός γρίφος 2: ματ σε δύο κινήσεις"></div><i>Sam Loyd</i></div></div>
```
NEW:
```
alt="Σκακιστική θέση: μαύρος βασιλιάς στο θ7, λευκός βασιλιάς στο η3, λευκή βασίλισσα στο ζ8"></div><i>Sam Loyd, Sunny South, 1885</i><p style="text-align:left;"><b>Λευκά:</b> Ρη3, Βζ8, Αζ7, Ιη4. <b>Μαύρα:</b> Ρθ7, Πη6, πιόνι η5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βα8!</b> Από τη γωνία α8 η βασίλισσα κοιτάζει και την 8η γραμμή (για το η8) και τη διαγώνιο προς το θ1. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ρη7, Πθ6, Πζ6, Πε6, Πδ6, Πγ6, Πβ6, Πα6 → 2.Βη8#<br />• 1…Πη8 → 2.Β×η8#<br />• 1…Πη7 → 2.Βθ1#</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details></div></div>
```
Evidence: mate.py (full search): one key Qa8, no mate in 1, all 10 black replies checked. https://www.futilitycloset.com/2011/08/02/ «By Sam Loyd … 1. Qa8 … From Sunny South, 1885».

OLD:
```
http://www.futilitycloset.com/wp-content/uploads/2011/08/2011-08-02-black-and-white.png
```
NEW:
```
https://www.futilitycloset.com/wp-content/uploads/2011/08/2011-08-02-black-and-white.png
```
Evidence: https works (200 image/png), avoids mixed content.

## 16 — Wurzburg
OLD:
```
Τα λευκά κάνουν ματ σε δύο κινήσεις.
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
```
Evidence: full sentence.

OLD:
```
alt="Σκακιστικός γρίφος 3: ματ σε δύο κινήσεις"></div><i>Otto Wurzburg</i></div>
```
NEW:
```
alt="Σκακιστική θέση: ο μαύρος βασιλιάς μόνος στο δ4 απέναντι σε δεκαέξι λευκά κομμάτια"></div><i>Otto Wurzburg</i><p style="text-align:left;"><b>Λευκά:</b> Ρζ1, Βη7, Πβ1, Πε8, Αβ8, Αγ2, Ιβ4, Ιθ3, πιόνια α3, α4, β6, δ3, δ6, ε2, ε6, ζ6. <b>Μαύρα:</b> Ρδ4.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πδ1!</b> Ο μαύρος βασιλιάς έχει μόνο τέσσερις κινήσεις και σε καθεμία υπάρχει ματ. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ργ5, Ρε3 → 2.Βη1#<br />• 1…Ρε5 → 2.δ4#<br />• 1…Ργ3 → 2.ζ7#</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details></div>
```
Evidence: mate.py (full search): one key Rd1, no mate in 1, all 4 black replies checked. https://www.futilitycloset.com/2011/07/17/ «By Otto Wurzburg. White to mate in two moves».

OLD:
```
http://www.futilitycloset.com/wp-content/uploads/2011/07/2011-07-17-black-and-white.png
```
NEW:
```
https://www.futilitycloset.com/wp-content/uploads/2011/07/2011-07-17-black-and-white.png
```
Evidence: https works (200 image/png), avoids mixed content.

## 17 — Loyd 1877
OLD:
```
Τα λευκά κάνουν ματ σε δύο κινήσεις.
```
NEW:
```
Παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
```
Evidence: full sentence.

OLD:
```
alt="Σκακιστικός γρίφος 4: ματ σε δύο κινήσεις"></div><div style="text-align: right;"><i>Sam Loy</i>d</div></div>
```
NEW:
```
alt="Σκακιστική θέση: μαύρος βασιλιάς στο θ1, μαύρη βασίλισσα στο η2, λευκή βασίλισσα στο ζ3"></div><div style="text-align: right;"><i>Sam Loyd, Hartford Globe, 1877</i></div><p style="text-align:left;"><b>Λευκά:</b> Ρβ5, Βζ3, Πζ4, Πη3. <b>Μαύρα:</b> Ρθ1, Βη2, Πη5, πιόνια ζ5, θ2, θ3.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βα8!</b> Αν η μαύρη βασίλισσα κινηθεί ή πάρει τη λευκή, το ζ1 μένει στον πύργο· αν δώσει σαχ ή πάει στο ζ3, τη χάνει με ματ. Απειλεί 2.Πζ1#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Ββ7+ → 2.Β×β7#<br />• 1…Βγ6+ → 2.Β×γ6#<br />• 1…Βδ5+ → 2.Β×δ5#<br />• 1…Βζ3 → 2.Β×ζ3#<br />• 1…Ρη1 → 2.Βα1#</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details></div>
```
Evidence: mate.py (full search): one key Qa8, no mate in 1, all 13 black replies checked. https://www.futilitycloset.com/2011/07/02/ «By Sam Loyd … 1. Qa8!, threatening 2. Rf1# … From the Hartford Globe, 1877».

OLD:
```
http://www.futilitycloset.com/wp-content/uploads/2011/06/2011-07-02-black-and-white.png
```
NEW:
```
https://www.futilitycloset.com/wp-content/uploads/2011/06/2011-07-02-black-and-white.png
```
Evidence: https works (200 image/png), avoids mixed content.

## 26 — Mussini
OLD:
```
alt="http://books.google.com/books?id=p1pAAAAAYAAJ&amp;rview=1"
```
NEW:
```
alt="Σκακιστική θέση: μαύρος βασιλιάς στο δ6, λευκός βασιλιάς στο α8, λευκή βασίλισσα στο δ4"
```
Evidence: alt text described nothing.

OLD:
```
http://www.futilitycloset.com/wp-content/uploads/2012/04/2012-04-20-black-and-white.png
```
NEW:
```
https://www.futilitycloset.com/wp-content/uploads/2012/04/2012-04-20-black-and-white.png
```
Evidence: https works (200 image/png), avoids mixed content.

OLD:
```
L. Mussini</div></div></div>
```
NEW:
```
L. Mussini</div><p style="text-align:left;"><b>Λευκά:</b> Ρα8, Βδ4, Αα4, πιόνια β4, γ6, ζ5. <b>Μαύρα:</b> Ρδ6, Αδ8, πιόνια δ5, ζ6, ζ7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.γ7!</b> Το πιόνι προσφέρεται: αν το πάρει ο αξιωματικός, αφήνει απροστάτευτο το ζ6. Απειλεί 2.γ×δ8=Β#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Ρε7, Ρ×γ7 → 2.Βγ5#<br />• 1…Αε7 → 2.Βζ4#<br />• 1…Α×γ7 → 2.Β×ζ6#</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details></div></div>
```
Evidence: mate.py (full search): one key c7, no mate in 1, all 4 black replies checked. https://www.futilitycloset.com/2012/04/20/ «By L. Mussini … 1. c7 and the queen will mate».

## 27 — Andrade
OLD:
```
alt="andrade chess problem"
```
NEW:
```
alt="Σκακιστική θέση: μαύρος βασιλιάς στο δ5, μαύρος ίππος στο ε5, λευκή βασίλισσα στο ε2"
```
Evidence: alt text described nothing.

OLD:
```
http://www.futilitycloset.com/wp-content/uploads/2012/06/2012-06-13-black-and-white.png
```
NEW:
```
https://www.futilitycloset.com/wp-content/uploads/2012/06/2012-06-13-black-and-white.png
```
Evidence: https works (200 image/png), avoids mixed content.

OLD:
```
J. da C. Andrade, Empire Review, 1923</div></div></div>
```
NEW:
```
J. da C. Andrade, Empire Review, 1923</div><p style="text-align:left;"><b>Λευκά:</b> Ρε8, Βε2, Πζ6, πιόνια γ3, δ4. <b>Μαύρα:</b> Ρδ5, Ιε5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πε6!</b> Ο πύργος προσφέρεται στον βασιλιά. Τα μαύρα μπορούν μόνο να τον πάρουν ή να κινήσουν τον ίππο. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ιζ7, Ιδ7, Ιη6, Ιγ6, Ιη4, Ιζ3, Ιδ3 → 2.Βα2#<br />• 1…Ιγ4 → 2.Βε4#<br />• 1…Ρ×ε6 → 2.Β×ε5#</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details></div></div>
```
Evidence: mate.py (full search): one key Re6, no mate in 1, all 9 black replies checked. https://www.futilitycloset.com/2012/06/13/ «By J. da C. Andrade, Empire Review, 1923 … 1. Re6 and White will mate by 2. Qxe5, 2. Qa2, or 2. Qe4».

## 28 — Jakab
OLD:
```
alt="jakab chess problem"
```
NEW:
```
alt="Σκακιστική θέση: μαύρος βασιλιάς στο β1, λευκός ίππος στο γ1, λευκή βασίλισσα στο ζ6"
```
Evidence: alt text described nothing.

OLD:
```
http://www.futilitycloset.com/wp-content/uploads/2012/06/2012-06-07-black-and-white.png.png
```
NEW:
```
https://www.futilitycloset.com/wp-content/uploads/2012/06/2012-06-07-black-and-white.png.png
```
Evidence: https works (200 image/png), avoids mixed content.

OLD:
```
A. Jakab, Good Companion, 1922</div></div></div>
```
NEW:
```
A. Jakab, Good Companion, 1922</div><p style="text-align:left;"><b>Λευκά:</b> Ρδ3, Βζ6, Ιγ1. <b>Μαύρα:</b> Ρβ1, πιόνι ζ7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ργ3!</b> Τα μαύρα έχουν μόνο δύο κινήσεις. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ρ×γ1 → 2.Βζ1#<br />• 1…Ρα1 → 2.Ργ2#</p><p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p></details></div></div>
```
Evidence: mate.py (full search): one key Kc3, no mate in 1, all 2 black replies checked. https://www.futilitycloset.com/2012/06/07/ «By A. Jakab, Good Companion, 1922. White to mate in two moves».

## 18 — collection of mates in 2
OLD:
```
<div style="text-align: left;"><div style="text-align: center;"></div></div><div style="text-align: left;"><div style="text-align: center;"><span style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span style="background-color: #ffe599; border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; font-family: inherit; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><u><img alt="Σκάκι αριθμός πρόβλημα 299 308" src="http://chesspuzzle.ru/chess/board299308.gif" /></u></span></span></div><div style="text-align: center;"><span style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span style="background-color: #ffe599; border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; font-family: inherit; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><u>Ματ σε 2 κινήσεις</u></span></span></div></div><div style="text-align: center;"><br />
</div><div style="text-align: left;"><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/38470" style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; font-family: Tahoma; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px; text-decoration: none;"><img alt="Σκάκι αριθμός πρόβλημα 38 470" src="http://chesspuzzle.ru/chess/board38470.gif" style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; font-family: Tahoma; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px; text-decoration: none;" /></a></div></div><div style="text-align: left;"><div style="text-align: center;"><span class="Apple-style-span" style="font-family: inherit;"><u><span style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;">Ματ σε 2 </span></span><span class="Apple-style-span">κινήσεις</span></u></span></div>
```
NEW:
```
<p style="text-align:left;">Στις πέντε παρακάτω θέσεις παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Κάθε πρόβλημα έχει μία μόνο σωστή πρώτη κίνηση.</p>
<h3 style="text-align:center;">Πρόβλημα 1</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299308"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299308.gif" alt="Σκακιστική θέση με 7 κομμάτια: μαύρος βασιλιάς στο α8, λευκός βασιλιάς στο γ7"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ργ7, Βα1, πιόνι β6. <b>Μαύρα:</b> Ρα8, Ιγ8, πιόνια α7, β7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βα6!</b> Τα μαύρα μπορούν να πάρουν τη βασίλισσα, αλλά και τότε γίνεται ματ. Απειλεί 2.Β×β7#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Ιδ6 → 2.Β×α7#<br />• 1…β×α6 → 2.β7#</p></details>
<h3 style="text-align:center;">Πρόβλημα 2</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/38470"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board38470.gif" alt="Σκακιστική θέση με 7 κομμάτια: μαύρος βασιλιάς στο η6, λευκός βασιλιάς στο δ6"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρδ6, Βθ8, Πζ1, Αγ2, Ιε4. <b>Μαύρα:</b> Ρη6, Ιζ4.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Αδ1!</b> Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ρζ7, Ιε6, Ιδ5, Ιθ3, Ιδ3, Ιη2 → 2.Αθ5#<br />• 1…Ιθ5 → 2.Α×θ5#<br />• 1…Ρζ5 → 2.Βθ7#<br />• 1…Ιε2 → 2.Πζ6#</p></details>
```
Evidence: FEN of every picture read by script and equal to the FEN on https://chesspuzzle.ru/problem/<number>; mate.py (full search): exactly one key each: 299308 Qa6; 38470 Bd1; 299135 Ke4; 299254 c8=Q; 299337 Rc6. All black replies checked.

OLD:
```
</div><div style="text-align: left;"><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/299135" style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; font-family: Tahoma; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px; text-decoration: none;"><img alt="Σκάκι αριθμός πρόβλημα 299 135" src="http://chesspuzzle.ru/chess/board299135.gif" style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; font-family: Tahoma; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px; text-decoration: none;" /></a></div></div><div style="text-align: left;"><div style="text-align: center;"><span class="Apple-style-span" style="font-family: inherit;"><u><span style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;">Ματ σε 2&nbsp;</span></span>κινήσεις</u></span></div><div style="text-align: center;"><span class="Apple-style-span" style="font-family: inherit;"><u><br />
</u></span></div><div style="text-align: center;"><span class="Apple-style-span" style="font-family: inherit;"><u><img alt="Σκάκι αριθμός πρόβλημα 299 254" src="http://chesspuzzle.ru/chess/board299254.gif" /></u></span></div><div style="text-align: center;"><u><span style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;">Ματ σε 2&nbsp;</span></span>κινήσεις</u></div><div style="text-align: center;"><span class="Apple-style-span" style="font-family: inherit;"><u><br />
</u></span></div><div style="text-align: center;"><span class="Apple-style-span" style="font-family: inherit;"><u><img alt="Σκάκι αριθμός πρόβλημα 299 337" src="http://chesspuzzle.ru/chess/board299337.gif" /></u></span></div><div style="text-align: center;"><u><span style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;"><span style="border-bottom-width: 0px; border-color: initial; border-left-width: 0px; border-right-width: 0px; border-style: initial; border-top-width: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; margin-top: 0px; padding-bottom: 0px; padding-left: 0px; padding-right: 0px; padding-top: 0px;">Ματ σε 2&nbsp;</span></span>κινήσεις</u></div></div>
```
NEW:
```
<h3 style="text-align:center;">Πρόβλημα 3</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299135"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299135.gif" alt="Σκακιστική θέση με 14 κομμάτια: μαύρος βασιλιάς στο γ3, λευκός βασιλιάς στο ζ3"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρζ3, Ββ6, Πγ1, Πζ2, Αδ5, Αζ4, πιόνια γ2, ε5. <b>Μαύρα:</b> Ργ3, Αβ5, Αη5, πιόνια α3, α4, β3.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ρε4!</b> Απειλεί 2.Βδ4#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Αγ4 → 2.γ×β3#<br />• 1…Αδ3+ → 2.γ×δ3#<br />• 1…Ρβ4 → 2.γ3#<br />• 1…Ρβ2 → 2.γ4#</p></details>
<h3 style="text-align:center;">Πρόβλημα 4</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299254"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299254.gif" alt="Σκακιστική θέση με 21 κομμάτια: μαύρος βασιλιάς στο δ5, λευκός βασιλιάς στο ζ3"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρζ3, Βθ1, Πα5, Πθ5, Αα2, Αη3, Ιγ5, Ιη4, πιόνια β3, β7, γ7, δ6, ε2, ζ5, ζ6. <b>Μαύρα:</b> Ρδ5, Αβ5, πιόνια β4, δ4, ε3, ε7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.γ8=Β!</b> Το πιόνι γίνεται βασίλισσα, αλλά το ματ το δίνει σχεδόν κάθε φορά άλλο κομμάτι. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Αε8 → 2.Ιδ7#<br />• 1…Αδ7 → 2.Ι×δ7#<br />• 1…ε6, ε5 → 2.ζ×ε6#<br />• 1…Αγ6 → 2.Βε6#<br />• 1…Αα6 → 2.Ι×α6#<br />• 1…Αγ4 → 2.β×γ4#<br />• Επίσης: 1…Αα4 → 2.Ι×α4# · 1…Αδ3 → 2.Ι×δ3# · 1…Α×ε2+ → 2.Ρ×ε2# · 1…ε×ζ6 → 2.Ι×ζ6# · 1…ε×δ6 → 2.Ρζ4# · 1…δ3 → 2.Ρ×ε3#</p></details>
<h3 style="text-align:center;">Πρόβλημα 5</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299337"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299337.gif" alt="Σκακιστική θέση με 6 κομμάτια: μαύρος βασιλιάς στο γ8, λευκός βασιλιάς στο θ6"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρθ6, Βγ4, Πη6, πιόνι γ7. <b>Μαύρα:</b> Ργ8, πιόνι θ7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πγ6!</b> Ο πύργος αφήνει στον βασιλιά ακριβώς δύο κινήσεις. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ρδ7 → 2.Βε6#<br />• 1…Ρβ7 → 2.Βα6#</p></details>
<p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p>
<p style="text-align:left;"><i>Πηγή των θέσεων: chesspuzzle.ru</i></p>
```
Evidence: as above (second half of the same rewrite, after the <!--more--> mark).

## 19 — collection of mates in 2
OLD:
```
<br />
<div style="text-align: center;"><u><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Шахматная задача №299204" src="http://chesspuzzle.ru/chess/board299204.gif" /></u></div><div style="text-align: center;"><u><span class="Apple-style-span" style="-webkit-text-decorations-in-effect: none;"><u>Ματ σε 2 κινήσεις</u></span></u></div><div style="text-align: center;"><u><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 299 200" src="http://chesspuzzle.ru/chess/board299200.gif" /></u></div><div style="text-align: center;"><u>Ματ σε 2 κινήσεις</u></div>
```
NEW:
```
<p style="text-align:left;">Στις πέντε παρακάτω θέσεις παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Κάθε πρόβλημα έχει μία μόνο σωστή πρώτη κίνηση.</p>
<h3 style="text-align:center;">Πρόβλημα 1</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299204"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299204.gif" alt="Σκακιστική θέση με 13 κομμάτια: μαύρος βασιλιάς στο α1, λευκός βασιλιάς στο ε6"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρε6, Βα8, Πβ4, Αγ4, πιόνια δ6, θ7. <b>Μαύρα:</b> Ρα1, Πα4, Αζ6, Ιθ6, πιόνια β5, γ6, ε7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.θ8=Β!</b> Η νέα βασίλισσα κοιτάζει τη μεγάλη διαγώνιο θ8–α1, ενώ η παλιά κοιτάζει τη στήλη α, όπου βρίσκεται ο μαύρος πύργος. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ιη8, Ιζ7, Ιζ5, Ιη4, γ5 → 2.Βθ1#<br />• 1…Α×θ8 → 2.Β×θ8#<br />• 1…Αη7 → 2.Β×η7#<br />• 1…Αε5 → 2.Β×ε5#<br />• 1…Αδ4 → 2.Β×δ4#<br />• 1…Αγ3 → 2.Β×γ3#<br />• Επίσης: 1…Αβ2 → 2.Β×β2# · 1…Π×α8 → 2.Β×α8# · 1…Πα7 → 2.Β×α7# · 1…Πα6 → 2.Β×α6# · 1…Πα5 → 2.Β×α5# · 1…Πα3 → 2.Β×α3# · 1…Πα2 → 2.Β×α2# · 1…ε×δ6 → 2.Β×ζ6# · 1…β×γ4 → 2.Β×α4#</p></details>
<h3 style="text-align:center;">Πρόβλημα 2</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299200"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299200.gif" alt="Σκακιστική θέση με 14 κομμάτια: μαύρος βασιλιάς στο θ6, λευκός βασιλιάς στο γ1"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ργ1, Βε8, Πδ6, Πη3, Αβ2, Αη8, Ιζ6, πιόνια θ4, θ5. <b>Μαύρα:</b> Ρθ6, Πγ7, Αγ8, πιόνια ε7, θ7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ρδ1!</b> Απειλεί 2.Βζ8# και 2.Ιη4#. Οι κινήσεις που σταματούν τις απειλές:</p><p style="text-align:left;">• 1…Πγ1+ → 2.Α×γ1#<br />• 1…ε×ζ6 → 2.Π×ζ6#<br />• 1…ε×δ6 → 2.Βε3#<br />• 1…ε5 → 2.Ιδ7#</p></details>
```
Evidence: FEN of every picture read by script and equal to the FEN on https://chesspuzzle.ru/problem/<number>; mate.py (full search): exactly one key each: 299204 h8=Q; 299200 Kd1; 299197 h3; 299196 h3; 299195 Re8. All black replies checked.

OLD:
```
<br />
<div style="text-align: center;"><u><span class="Apple-style-span" style="-webkit-text-decorations-in-effect: none;"><u><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 299 197" src="http://chesspuzzle.ru/chess/board299197.gif" /></u></span></u></div><div style="text-align: center;"><u><span class="Apple-style-span" style="-webkit-text-decorations-in-effect: none;"><u>Ματ σε 2 κινήσεις</u></span></u></div><div style="text-align: center;"><u><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 299 196" src="http://chesspuzzle.ru/chess/board299196.gif" /></u></div><div style="text-align: center;"><u>Ματ σε 2 κινήσεις</u></div><div style="text-align: center;"><u><span class="Apple-style-span" style="-webkit-text-decorations-in-effect: none;"></span></u></div><div style="text-align: center;"><u><u><span class="Apple-style-span" style="-webkit-text-decorations-in-effect: none;"><u><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" alt="Σκάκι αριθμός πρόβλημα 299 195" src="http://chesspuzzle.ru/chess/board299195.gif" /></u></span></u></u></div><div style="text-align: center;"><u><u><span class="Apple-style-span" style="-webkit-text-decorations-in-effect: none;"><u>Ματ σε 2 κινήσεις</u></span></u></u></div><br />
```
NEW:
```
<h3 style="text-align:center;">Πρόβλημα 3</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299197"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299197.gif" alt="Σκακιστική θέση με 15 κομμάτια: μαύρος βασιλιάς στο θ5, λευκός βασιλιάς στο α8"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα8, Ββ6, Πβ5, Πδ6, Αδ1, Αδ8, Ιε4, Ιθ8, πιόνια ε5, θ2. <b>Μαύρα:</b> Ρθ5, Πζ1, Αζ3, πιόνια γ7, θ6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.θ3!</b> Το πιόνι κλείνει στον μαύρο βασιλιά το τετράγωνο η4. Απειλεί 2.Π×θ6#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…γ×δ6 → 2.ε×δ6#<br />• 1…γ×β6 → 2.ε6#<br />• 1…γ6 → 2.Ιη3#</p></details>
<h3 style="text-align:center;">Πρόβλημα 4</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299196"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299196.gif" alt="Σκακιστική θέση με 15 κομμάτια: μαύρος βασιλιάς στο θ5, λευκός βασιλιάς στο α8"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα8, Ββ6, Πβ5, Πδ6, Αδ1, Αδ8, Ιε4, Ιθ8, πιόνια ε5, θ2. <b>Μαύρα:</b> Ρθ5, Βζ3, Πζ1, πιόνια γ7, θ6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.θ3!</b> Η θέση διαφέρει από την προηγούμενη μόνο στο ζ3 (μαύρη βασίλισσα αντί για αξιωματικό), αλλά η λύση είναι η ίδια. Απειλεί 2.Π×θ6#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…γ×δ6 → 2.ε×δ6#<br />• 1…γ×β6 → 2.ε6#<br />• 1…γ6 → 2.Ιη3#</p></details>
<h3 style="text-align:center;">Πρόβλημα 5</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299195"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299195.gif" alt="Σκακιστική θέση με 19 κομμάτια: μαύρος βασιλιάς στο ε3, λευκός βασιλιάς στο β3"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρβ3, Βδ1, Πα3, Πζ8, Αδ5, Ιε6, Ιθ3, πιόνια γ4, γ6, ζ4. <b>Μαύρα:</b> Ρε3, Βζ2, Πη4, Αβ5, Αβ6, πιόνια α5, δ7, ζ3, ζ6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πε8!</b> Απειλεί ματ με σαχ από αποκάλυψη: φεύγει ο ίππος ε6, π.χ. 2.Ιζ8#. Οι κινήσεις που σταματούν τις απειλές:</p><p style="text-align:left;">• 1…Α×γ4+ → 2.Ρ×γ4#<br />• 1…Αα4+ → 2.Ρ×α4#<br />• 1…Π×ζ4 → 2.Ιε×ζ4#<br />• 1…Βδ2 → 2.Β×ζ3#<br />• 1…Βγ2+ → 2.Ρ×γ2#<br />• 1…Ββ2+ → 2.Ρ×β2#<br />• Επίσης: 1…Βα2+ → 2.Ρ×α2# · 1…δ×ε6 → 2.Π×ε6# · 1…α4+ → 2.Ρβ4#</p></details>
<p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p>
<p style="text-align:left;"><i>Πηγή των θέσεων: chesspuzzle.ru</i></p>
```
Evidence: as above (second half of the same rewrite, after the <!--more--> mark).

## 20 — collection of mates in 2
OLD:
```
<div style="text-align: center;">1)<a href="http://chesspuzzle.ru/problem/299224"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299224.gif" alt="▪ Ματ σε 2 κινήσεις (ΙΙΙ)"/></a>&nbsp;2)&nbsp;<a href="http://chesspuzzle.ru/problem/299204"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299204.gif" alt="▪ Ματ σε 2 κινήσεις (ΙΙΙ) - Εικόνα 2"/></a></div><div style="text-align: center;">3)<a href="http://chesspuzzle.ru/problem/299197"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299197.gif" alt="▪ Ματ σε 2 κινήσεις (ΙΙΙ) - Εικόνα 3"/></a>&nbsp;4)&nbsp;<a href="http://chesspuzzle.ru/problem/299196"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299196.gif" alt="▪ Ματ σε 2 κινήσεις (ΙΙΙ) - Εικόνα 4"/></a></div><div style="text-align: center;">5)<a href="http://chesspuzzle.ru/problem/299194"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299194.gif" alt="▪ Ματ σε 2 κινήσεις (ΙΙΙ) - Εικόνα 5"/></a>&nbsp;6) &nbsp;<a href="http://chesspuzzle.ru/problem/299193"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299193.gif" alt="▪ Ματ σε 2 κινήσεις (ΙΙΙ) - Εικόνα 6"/></a></div>
```
NEW:
```
<p style="text-align:left;">Στις τρεις παρακάτω θέσεις παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Κάθε πρόβλημα έχει μία μόνο σωστή πρώτη κίνηση.</p>
<h3 style="text-align:center;">Πρόβλημα 1</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299224"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299224.gif" alt="Σκακιστική θέση με 9 κομμάτια: μαύρος βασιλιάς στο α5, λευκός βασιλιάς στο α3"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα3, Πθ5, Πθ6, Αη5, Ιγ7, πιόνια α6, γ3. <b>Μαύρα:</b> Ρα5, Ιδ5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πγ6!</b> Ο μαύρος ίππος είναι το μόνο κομμάτι που μπορεί να κινηθεί: οι οκτώ κινήσεις του οδηγούν σε οκτώ διαφορετικά ματ. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ιε7 → 2.Α×ε7#<br />• 1…Ι×γ7 → 2.Αδ8#<br />• 1…Ιζ6 → 2.Α×ζ6#<br />• 1…Ιβ6 → 2.Πγ5#<br />• 1…Ιζ4 → 2.Α×ζ4#<br />• 1…Ιβ4 → 2.γ×β4#<br />• Επίσης: 1…Ιε3 → 2.Α×ε3# · 1…Ι×γ3 → 2.Αδ2#</p></details>
<h3 style="text-align:center;">Πρόβλημα 2</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299194"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299194.gif" alt="Σκακιστική θέση με 11 κομμάτια: μαύρος βασιλιάς στο θ8, λευκός βασιλιάς στο ζ8"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρζ8, Πβ2, Πθ2, Αα1, Ιβ8, Ιγ3, πιόνια α2, θ7. <b>Μαύρα:</b> Ρθ8, Πα8, Πθ1.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιβ1!</b> Τα μαύρα μπορούν να πάρουν τον ίππο, αλλά και τότε γίνεται ματ. Απειλεί ματ με σαχ από αποκάλυψη: φεύγει ο πύργος β2, π.χ. 2.Πβ7#. Οι κινήσεις που σταματούν τις απειλές:</p><p style="text-align:left;">• 1…Π×β8+ → 2.Π×β8#<br />• 1…Π×α2 → 2.Π×α2#<br />• 1…Π×θ2 → 2.Π×θ2#<br />• 1…Π×β1 → 2.Π×β1#</p></details>
<h3 style="text-align:center;">Πρόβλημα 3</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299193"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299193.gif" alt="Σκακιστική θέση με 11 κομμάτια: μαύρος βασιλιάς στο θ8, λευκός βασιλιάς στο θ6"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρθ6, Πβ2, Αα1, Ιγ3, Ιγ8, πιόνια α2, θ2, θ7. <b>Μαύρα:</b> Ρθ8, Πα8, Πθ1.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιβ1!</b> Τα μαύρα μπορούν να πάρουν τον ίππο, αλλά και τότε γίνεται ματ. Απειλεί ματ με σαχ από αποκάλυψη: φεύγει ο πύργος β2, π.χ. 2.Πβ8#. Οι κινήσεις που σταματούν τις απειλές:</p><p style="text-align:left;">• 1…Π×α2 → 2.Π×α2#<br />• 1…Π×θ2+ → 2.Π×θ2#<br />• 1…Π×β1 → 2.Π×β1#</p></details>

<p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p>
<p style="text-align:left;"><i>Πηγή των θέσεων: chesspuzzle.ru</i></p>
```
Evidence: FEN of every picture read by script and equal to the FEN on https://chesspuzzle.ru/problem/<number>; mate.py (full search): exactly one key each: 299224 Rc6; 299194 Nb1; 299193 Nb1. All black replies checked.

## 21 — collection of mates in 2
OLD:
```
1)&nbsp;<a href="http://chesspuzzle.ru/problem/299184"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299184.gif" alt="▪ Ματ σε 2 κινήσεις (ΙV)"/></a>&nbsp; 2)&nbsp;<a href="http://chesspuzzle.ru/problem/299183"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299183.gif" alt="▪ Ματ σε 2 κινήσεις (ΙV) - Εικόνα 2"/></a><br />
3)&nbsp;<a href="http://chesspuzzle.ru/problem/299172"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299172.gif" alt="▪ Ματ σε 2 κινήσεις (ΙV) - Εικόνα 3"/></a>&nbsp; 4)&nbsp;<a href="http://chesspuzzle.ru/problem/299145"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299145.gif" alt="▪ Ματ σε 2 κινήσεις (ΙV) - Εικόνα 4"/></a><br />
```
NEW:
```
<p style="text-align:left;">Στις επτά παρακάτω θέσεις παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Κάθε πρόβλημα έχει μία μόνο σωστή πρώτη κίνηση.</p>
<h3 style="text-align:center;">Πρόβλημα 1</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299184"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299184.gif" alt="Σκακιστική θέση με 15 κομμάτια: μαύρος βασιλιάς στο α8, λευκός βασιλιάς στο γ7"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ργ7, Βθ3, Πδ5, Αθ1, Ιγ8, πιόνια ζ3, ζ7. <b>Μαύρα:</b> Ρα8, Βθ8, Ια3, Ιβ3, πιόνια α7, γ4, ε7, θ4.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.ζ4!</b> Απειλεί ματ με σαχ από αποκάλυψη: φεύγει ο πύργος δ5, π.χ. 2.Πδ8#. Μία μόνο κίνηση σταματά τις απειλές:</p><p style="text-align:left;">• 1…Β×γ8+ → 2.Β×γ8#</p></details>
<h3 style="text-align:center;">Πρόβλημα 2</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299172"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299172.gif" alt="Σκακιστική θέση με 16 κομμάτια: μαύρος βασιλιάς στο η1, λευκός βασιλιάς στο η3"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρη3, Βδ8, Πα1, Πγ5, Αα7, Αθ3, Ιγ1, Ιη5, πιόνια α2, β3, δ3, ε2, ζ3. <b>Μαύρα:</b> Ρη1, Αδ7, Ιδ4.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Αη2!</b> Οι οκτώ κινήσεις του μαύρου ίππου οδηγούν σε οκτώ διαφορετικά ματ. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Αε8, Αγ8, Αε6, Αγ6, Αζ5, Αβ5, Αη4, Αα4, Αθ3 → 2.Β×δ4#<br />• 1…Ιε6 → 2.Ιθ3#<br />• 1…Ιγ6 → 2.Π×γ6#<br />• 1…Ιζ5+ → 2.Π×ζ5#<br />• 1…Ιβ5 → 2.Π×β5#<br />• 1…Ι×ζ3 → 2.Ι×ζ3#<br />• Επίσης: 1…Ι×β3 → 2.Ι×β3# · 1…Ι×ε2+ → 2.Ι×ε2# · 1…Ιγ2 → 2.Π×γ2#</p></details>
```
Evidence: FEN of every picture read by script and equal to the FEN on https://chesspuzzle.ru/problem/<number>; mate.py (full search): exactly one key each: 299184 f4; 299172 Bg2; 299145 Qa7+; 299143 Qc1; 299141 Bc2; 299140 Nge6; 299173 Bf2. All black replies checked.

OLD:
```
<br />
5)&nbsp;<a href="http://chesspuzzle.ru/problem/299143"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299143.gif" alt="▪ Ματ σε 2 κινήσεις (ΙV) - Εικόνα 5"/></a>&nbsp; 6)&nbsp;<a href="http://chesspuzzle.ru/problem/299141"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299141.gif" alt="▪ Ματ σε 2 κινήσεις (ΙV) - Εικόνα 6"/></a><br />
7)&nbsp;<a href="http://chesspuzzle.ru/problem/299140"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299140.gif" alt="▪ Ματ σε 2 κινήσεις (ΙV) - Εικόνα 7"/></a>&nbsp; 8)&nbsp;<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299173.gif" alt="▪ Ματ σε 2 κινήσεις (ΙV) - Εικόνα 8"/>  
```
NEW:
```
<h3 style="text-align:center;">Πρόβλημα 3</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299145"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299145.gif" alt="Σκακιστική θέση με 10 κομμάτια: μαύρος βασιλιάς στο ζ7, λευκός βασιλιάς στο θ8"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρθ8, Βη1, Πα6, Πβ5, Αα4, Αη7, Ιε4. <b>Μαύρα:</b> Ρζ7, Ιβ4, Ιγ6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βα7+!</b> Τα μαύρα μπορούν να πάρουν τη βασίλισσα, αλλά και τότε γίνεται ματ.</p><p style="text-align:left;">• 1…Ρε8 → 2.Πβ8#<br />• 1…Ρη6 → 2.Πη5#<br />• 1…Ρε6 → 2.Πε5#<br />• 1…Ιε7 → 2.Πζ5#<br />• 1…Ι×α7 → 2.Πβ7#</p></details>
<h3 style="text-align:center;">Πρόβλημα 4</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299143"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299143.gif" alt="Σκακιστική θέση με 14 κομμάτια: μαύρος βασιλιάς στο γ5, λευκός βασιλιάς στο ζ6"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρζ6, Βη1, Πβ3, Πδ3, Αγ3, Ιδ6, Ιδ8, πιόνια α3, ε3, ε4. <b>Μαύρα:</b> Ργ5, Αα8, Ιγ4, πιόνι α6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βγ1!</b> Οι οκτώ κινήσεις του μαύρου ίππου οδηγούν σε οκτώ διαφορετικά ματ. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Αβ7 → 2.Ι6×β7#<br />• 1…Αγ6 → 2.Ιε6#<br />• 1…Αδ5 → 2.Π×δ5#<br />• 1…Α×ε4 → 2.Ι×ε4#<br />• 1…Ι×δ6 → 2.Αδ4#<br />• 1…Ιβ6 → 2.Αβ4#<br />• Επίσης: 1…Ιε5 → 2.Α×ε5# · 1…Ια5 → 2.Α×α5# · 1…Ι×ε3 → 2.Β×ε3# · 1…Ι×α3 → 2.Β×α3# · 1…Ιδ2 → 2.Α×δ2# · 1…Ιβ2 → 2.Α×β2# · 1…α5 → 2.Πβ5#</p></details>
<h3 style="text-align:center;">Πρόβλημα 5</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299141"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299141.gif" alt="Σκακιστική θέση με 14 κομμάτια: μαύρος βασιλιάς στο β4, λευκός βασιλιάς στο ε1"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρε1, Βδ5, Πθ4, Αδ8, Αη6, Ιβ1, Ιη4, πιόνια α4, β2. <b>Μαύρα:</b> Ρβ4, Πα8, Πβ8, Αδ4, πιόνι α5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Αγ2!</b> Απειλεί 2.Β×δ4#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Π×δ8, Πγ8, Αβ6 → 2.Ββ5#<br />• 1…Αθ8, Αη7, Α×β2 → 2.Αε7#<br />• 1…Αε3 → 2.Ι×ε3#<br />• 1…Αη1 → 2.Ιε3#<br />• 1…Αα7 → 2.Α×α5#<br />• 1…Αζ6 → 2.Ι×ζ6#<br />• Επίσης: 1…Αε5 → 2.Ι×ε5# · 1…Αγ5 → 2.Ββ3# · 1…Αγ3+ → 2.β×γ3# · 1…Αζ2+ → 2.Ι×ζ2#</p></details>
<h3 style="text-align:center;">Πρόβλημα 6</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299140"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299140.gif" alt="Σκακιστική θέση με 18 κομμάτια: μαύρος βασιλιάς στο δ5, λευκός βασιλιάς στο β1"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρβ1, Ββ8, Πδ1, Πθ5, Αε5, Αη2, Ιγ5, Ιη5, πιόνια δ3, ζ3. <b>Μαύρα:</b> Ρδ5, Βδ8, Πα4, Πε8, Ιε2, πιόνια γ6, ε7, θ2.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιηε6!</b> Απειλεί ματ με σαχ από αποκάλυψη: φεύγει ο αξιωματικός ε5, π.χ. 2.Αθ8#. Οι κινήσεις που σταματούν τις απειλές:</p><p style="text-align:left;">• 1…Β×β8+ → 2.Α×β8#<br />• 1…Πθ4 → 2.ζ4#<br />• 1…Πη4 → 2.ζ×η4#<br />• 1…Πε4 → 2.ζ×ε4#</p></details>
<h3 style="text-align:center;">Πρόβλημα 7</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299173"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299173.gif" alt="Σκακιστική θέση με 15 κομμάτια: μαύρος βασιλιάς στο ζ1, λευκός βασιλιάς στο ζ3"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρζ3, Βγ8, Πα1, Πβ5, Αα6, Αη3, Ιβ1, Ιζ5, πιόνια α3, γ3, δ2, ε3. <b>Μαύρα:</b> Ρζ1, Αγ7, Ιγ4.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Αζ2!</b> Οι οκτώ κινήσεις του μαύρου ίππου οδηγούν σε οκτώ διαφορετικά ματ. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Αδ8, Αβ8, Αδ6, Αβ6, Αε5, Αα5, Αζ4, Αη3, Αθ2 → 2.Β×γ4#<br />• 1…Ιδ6 → 2.Ιη3#<br />• 1…Ιβ6 → 2.Π×β6#<br />• 1…Ιε5+ → 2.Π×ε5#<br />• 1…Ια5 → 2.Π×α5#<br />• 1…Ι×ε3 → 2.Ι×ε3#<br />• Επίσης: 1…Ι×α3 → 2.Ι×α3# · 1…Ι×δ2+ → 2.Ι×δ2# · 1…Ιβ2 → 2.Π×β2#</p></details>
<p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p>
<p style="text-align:left;"><i>Πηγή των θέσεων: chesspuzzle.ru</i></p>
```
Evidence: as above (second half of the same rewrite, after the <!--more--> mark).

## 22 — collection of mates in 2
OLD:
```
<span class="Apple-style-span" style="background-color: #ffe599;">&nbsp; 1)<a href="http://chesspuzzle.ru/problem/299140"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299140.gif" alt="▪ Ματ σε δύο κινήσεις - (V)"/></a>&nbsp; 2)<a href="http://chesspuzzle.ru/problem/299138"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299138.gif" alt="▪ Ματ σε δύο κινήσεις - (V) - Εικόνα 2"/></a><br />
&nbsp; 3)<a href="http://chesspuzzle.ru/problem/299125"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299125.gif" alt="▪ Ματ σε δύο κινήσεις - (V) - Εικόνα 3"/></a>&nbsp; 4)<a href="http://chesspuzzle.ru/problem/299113"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299113.gif" alt="▪ Ματ σε δύο κινήσεις - (V) - Εικόνα 4"/></a>&nbsp;</span><br />
```
NEW:
```
<p style="text-align:left;">Στις επτά παρακάτω θέσεις παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Κάθε πρόβλημα έχει μία μόνο σωστή πρώτη κίνηση.</p>
<h3 style="text-align:center;">Πρόβλημα 1</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299138"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299138.gif" alt="Σκακιστική θέση με 20 κομμάτια: μαύρος βασιλιάς στο δ4, λευκός βασιλιάς στο η4"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρη4, Βα1, Πβ5, Πθ4, Αβ7, Αη5, Ια5, Ιγ1, πιόνια α3, β2, ζ2, ζ4, θ5. <b>Μαύρα:</b> Ρδ4, Πβ3, Αθ6, πιόνια α4, γ2, η6, η7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.ζ5!</b> Τα μαύρα μπορούν να πάρουν το πιόνι, αλλά και τότε γίνεται ματ. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Πβ4 → 2.Ρθ3#<br />• 1…Πθ3 → 2.Ρ×θ3#<br />• 1…Α×η5 → 2.Ρ×η5#<br />• 1…Π×β5 → 2.β4#<br />• 1…Πη3+ → 2.Ρ×η3#<br />• 1…Πζ3 → 2.Ρ×ζ3#<br />• Επίσης: 1…Πε3 → 2.ζ×ε3# · 1…Πδ3 → 2.Ιε2# · 1…Πγ3 → 2.β×γ3# · 1…Π×α3 → 2.β×α3# · 1…Π×β2 → 2.Β×β2# · 1…η×θ5+ → 2.Ρ×θ5# · 1…η×ζ5+ → 2.Ρ×ζ5#</p></details>
<h3 style="text-align:center;">Πρόβλημα 2</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299125"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299125.gif" alt="Σκακιστική θέση με 11 κομμάτια: μαύρος βασιλιάς στο θ8, λευκός βασιλιάς στο α2"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα2, Βζ7, Πα3, Πγ2, Πγ3, Αα1, Ιδ8, πιόνι θ4. <b>Μαύρα:</b> Ρθ8, Πα8, Πθ1.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πγ1!</b> Τα μαύρα μπορούν να πάρουν τον πύργο, αλλά και τότε γίνεται ματ. Απειλεί ματ με σαχ από αποκάλυψη: φεύγει ο πύργος γ3, π.χ. 2.Πγ8#. Οι κινήσεις που σταματούν τις απειλές:</p><p style="text-align:left;">• 1…Π×α3+ → 2.Π×α3#<br />• 1…Π×γ1 → 2.Π×γ1#</p></details>
```
Evidence: FEN of every picture read by script and equal to the FEN on https://chesspuzzle.ru/problem/<number>; mate.py (full search): exactly one key each: 299138 f5; 299125 Rc1; 299113 Nh8; 299078 Qe1; 298814 Nc1; 299137 Qf8; 298720 Be1. All black replies checked.

OLD:
```
&nbsp; 5)<a href="http://chesspuzzle.ru/problem/299078"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board299078.gif" alt="▪ Ματ σε δύο κινήσεις - (V) - Εικόνα 5"/></a>&nbsp; 6)<a href="http://chesspuzzle.ru/problem/298814"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board298814.gif" alt="▪ Ματ σε δύο κινήσεις - (V) - Εικόνα 6"/></a><br />
<span class="Apple-style-span" style="background-color: #ffe599;">&nbsp; 7)<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" alt="Σκάκι πρόβλημα αριθμό 299 137" src="http://chesspuzzle.ru/chess/board299137.gif" />&nbsp; 8)<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" alt="Σκάκι πρόβλημα αριθμό 298 720" src="http://chesspuzzle.ru/chess/board298720.gif" /></span>
```
NEW:
```
<h3 style="text-align:center;">Πρόβλημα 3</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299113"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299113.gif" alt="Σκακιστική θέση με 17 κομμάτια: μαύρος βασιλιάς στο δ8, λευκός βασιλιάς στο θ7"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρθ7, Βζ2, Πε4, Αδ6, Ιβ8, Ιη6, πιόνια β6, γ6, δ7, ζ6. <b>Μαύρα:</b> Ρδ8, Βα3, Πγ1, Πε1, Αβ3, Αθ2, Ιδ5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιθ8!</b> Οι οκτώ κινήσεις του μαύρου ίππου σταματούν την απειλή, αλλά καθεμία επιτρέπει άλλο ματ. Απειλεί 2.Ιζ7#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Ιε7 → 2.ζ×ε7#<br />• 1…Ιγ7 → 2.β×γ7#<br />• 1…Ι×ζ6+ → 2.Β×ζ6#<br />• 1…Ι×β6 → 2.Β×β6#<br />• 1…Ιζ4 → 2.Αγ7#<br />• 1…Ιβ4 → 2.Αε7#<br />• Επίσης: 1…Ιε3 → 2.Πε8# · 1…Ιγ3 → 2.γ7#</p></details>
<h3 style="text-align:center;">Πρόβλημα 4</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299078"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299078.gif" alt="Σκακιστική θέση με 9 κομμάτια: μαύρος βασιλιάς στο θ2, λευκός βασιλιάς στο γ1"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ργ1, Βγ3, Πβ2, Πβ3, πιόνι γ2. <b>Μαύρα:</b> Ρθ2, Πβ4, πιόνια δ4, θ3.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βε1!</b> Απειλεί 2.γ3# και 2.γ4#. Οι κινήσεις που σταματούν τις απειλές:</p><p style="text-align:left;">• 1…Π×β3 → 2.γ×β3#<br />• 1…δ3 → 2.γ×δ3#</p></details>
<h3 style="text-align:center;">Πρόβλημα 5</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/298814"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board298814.gif" alt="Σκακιστική θέση με 15 κομμάτια: μαύρος βασιλιάς στο α4, λευκός βασιλιάς στο γ2"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ργ2, Βδ1, Πβ6, Ια2. <b>Μαύρα:</b> Ρα4, Πα1, Αγ8, Ιβ1, Ιζ4, πιόνια α3, α5, β2, β7, ε5, ε6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιγ1!</b> Τα μαύρα μπορούν να πάρουν τον ίππο, αλλά και τότε γίνεται ματ. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ιη6, Ιθ5, Ιδ5, Ιθ3, Ιη2, Ιε2 → 2.Ρδ3#<br />• 1…Ιδ3 → 2.Ρ×δ3#<br />• 1…β×γ1=Β+, β×γ1=Π+, β×γ1=Α, β×γ1=Ι → 2.Ρ×γ1#<br />• 1…Αδ7 → 2.Β×δ7#<br />• 1…Ιγ3 → 2.Ρ×γ3#<br />• 1…Ιδ2 → 2.Ρ×δ2#<br />• Επίσης: 1…Πα2 → 2.Ρ×β1# · 1…ε4 → 2.Βδ4# · 1…α2 → 2.Ρ×β2#</p></details>
<h3 style="text-align:center;">Πρόβλημα 6</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/299137"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board299137.gif" alt="Σκακιστική θέση με 10 κομμάτια: μαύρος βασιλιάς στο β6, λευκός βασιλιάς στο ε4"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρε4, Βθ6, Πη6, Πθ7, Αβ5, Αζ6, πιόνια α4, α6. <b>Μαύρα:</b> Ρβ6, Ιε7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βζ8!</b> Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ιη8, Ιγ8, Ι×η6, Ιγ6, Ιζ5, Ιδ5 → 2.Αδ8#<br />• 1…Ργ7 → 2.Αε5#<br />• 1…Ρα7 → 2.Αδ4#<br />• 1…Ργ5 → 2.Α×ε7#<br />• 1…Ρα5 → 2.Αγ3#</p></details>
<h3 style="text-align:center;">Πρόβλημα 7</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/298720"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board298720.gif" alt="Σκακιστική θέση με 17 κομμάτια: μαύρος βασιλιάς στο ε3, λευκός βασιλιάς στο β7"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρβ7, Βδ5, Πα3, Πγ2, Αγ3, Αδ3, πιόνια β4, γ4, ε5, ζ5, η2, η3. <b>Μαύρα:</b> Ρε3, Βη4, πιόνια β3, ζ3, η7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Αε1!</b> Απειλεί 2.Αζ2#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Βδ4 → 2.Β×ζ3#<br />• 1…Β×η3 → 2.Βε4#<br />• 1…β×γ2 → 2.Αζ1#</p></details>
<p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p>
<p style="text-align:left;"><i>Πηγή των θέσεων: chesspuzzle.ru</i></p>
```
Evidence: as above (second half of the same rewrite, after the <!--more--> mark).

## 23 — collection of mates in 2
OLD:
```
<div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/88452"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board88452.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙ)"/></a> <a href="http://chesspuzzle.ru/problem/88451"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board88451.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙ) - Εικόνα 2"/></a></div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/88446"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board88446.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙ) - Εικόνα 3"/></a> <a href="http://chesspuzzle.ru/problem/88445"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board88445.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙ) - Εικόνα 4"/></a><br />
```
NEW:
```
<p style="text-align:left;">Στις εννέα παρακάτω θέσεις παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Κάθε πρόβλημα έχει μία μόνο σωστή πρώτη κίνηση.</p>
<h3 style="text-align:center;">Πρόβλημα 1</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/88452"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board88452.gif" alt="Σκακιστική θέση με 17 κομμάτια: μαύρος βασιλιάς στο ε5, λευκός βασιλιάς στο δ7"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρδ7, Πα4, Πδ2, Αα7, Αβ3, Ιβ2, Ιθ5, πιόνια ε4, ζ2. <b>Μαύρα:</b> Ρε5, Πη4, Αβ1, Αε1, Ιζ5, Ιθ2, πιόνια ε6, ε7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πε2!</b> Απειλεί 2.Ιγ4#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Α×ε4 → 2.Ιδ3#<br />• 1…Αδ3 → 2.Ι×δ3#<br />• 1…Ιδ6 → 2.Αδ4#<br />• 1…Ιε3 → 2.Αβ8#<br />• 1…Π×ε4 → 2.ζ4#</p></details>
<h3 style="text-align:center;">Πρόβλημα 2</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/88451"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board88451.gif" alt="Σκακιστική θέση με 14 κομμάτια: μαύρος βασιλιάς στο δ5, λευκός βασιλιάς στο α3"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα3, Βη7, Πα6, Πη4, Αθ8, Ια4, Ιη8. <b>Μαύρα:</b> Ρδ5, Βζ6, Ια2, Ιβ3, πιόνια γ3, ε6, ε7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Β×ε7!</b> Τα μαύρα μπορούν να πάρουν τη βασίλισσα, αλλά και τότε γίνεται ματ. Απειλεί 2.Βδ6#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Βζ4, Βδ4, Ρε5 → 2.Β×ε6#<br />• 1…Βζ8 → 2.Πδ6#<br />• 1…Β×ε7+ → 2.Ι×ε7#<br />• 1…Βε5 → 2.Ββ7#<br />• 1…Ιδ4 → 2.Βγ5#<br />• 1…ε5 → 2.Ι×ζ6#</p></details>
```
Evidence: FEN of every picture read by script and equal to the FEN on https://chesspuzzle.ru/problem/<number>; mate.py (full search): exactly one key each: 88452 Re2; 88451 Qxe7; 88446 Bc1; 88445 Rb2; 88444 Nd6; 88443 Nh3; 88410 cxd3; 88409 Ne7; 88407 Na3. All black replies checked.

OLD:
```
 </div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/88444"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board88444.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙ) - Εικόνα 5"/></a> <a href="http://chesspuzzle.ru/problem/88443"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board88443.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙ) - Εικόνα 6"/></a></div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/88410"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board88410.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙ) - Εικόνα 7"/></a> <a href="http://chesspuzzle.ru/problem/88409"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board88409.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙ) - Εικόνα 8"/></a> </div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/88407"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board88407.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙ) - Εικόνα 9"/></a></div>
```
NEW:
```
<h3 style="text-align:center;">Πρόβλημα 3</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/88446"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board88446.gif" alt="Σκακιστική θέση με 10 κομμάτια: μαύρος βασιλιάς στο ζ8, λευκός βασιλιάς στο α8"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα8, Βθ5, Πη7, Αδ5, Αθ6. <b>Μαύρα:</b> Ρζ8, Βα1, Αβ2, Ιδ8, πιόνι α2.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Αγ1!</b> Τα μαύρα μπορούν να πάρουν τον αξιωματικό, αλλά και τότε γίνεται ματ. Απειλεί 2.Βθ8#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Ρ×η7 → 2.Βθ6#<br />• 1…Ιζ7 → 2.Β×ζ7#<br />• 1…Α×η7 → 2.Αα3#</p></details>
<h3 style="text-align:center;">Πρόβλημα 4</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/88445"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board88445.gif" alt="Σκακιστική θέση με 12 κομμάτια: μαύρος βασιλιάς στο γ4, λευκός βασιλιάς στο γ6"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ργ6, Πβ3, Αδ1, Ιδ3, Ιδ5, πιόνι ε3. <b>Μαύρα:</b> Ργ4, Αα1, Ια8, Ιθ1, πιόνια α5, ε4.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πβ2!</b> Τα μαύρα μπορούν να πάρουν τον πύργο, αλλά και τότε γίνεται ματ. Απειλεί 2.Ιε5#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Ρ×δ3 → 2.Αε2#<br />• 1…Α×β2 → 2.Ι×β2#<br />• 1…ε×δ3 → 2.Αβ3#</p></details>
<h3 style="text-align:center;">Πρόβλημα 5</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/88444"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board88444.gif" alt="Σκακιστική θέση με 11 κομμάτια: μαύρος βασιλιάς στο ε5, λευκός βασιλιάς στο β8"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρβ8, Πα4, Πζ1, Αε7, Αη8, Ιβ2, Ιζ5. <b>Μαύρα:</b> Ρε5, Πθ3, Αθ1, Ιβ5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιδ6!</b> Τα μαύρα μπορούν να πάρουν τον ίππο, αλλά και τότε γίνεται ματ. Απειλεί 2.Πζ5#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Πθ5, Αζ3 → 2.Ιδ3#<br />• 1…Πζ3 → 2.Πε4#<br />• 1…Αε4 → 2.Π×ε4#<br />• 1…Ι×δ6 → 2.Αζ6#<br />• 1…Ιδ4 → 2.Ιβγ4#</p></details>
<h3 style="text-align:center;">Πρόβλημα 6</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/88443"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board88443.gif" alt="Σκακιστική θέση με 18 κομμάτια: μαύρος βασιλιάς στο δ5, λευκός βασιλιάς στο α1"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα1, Βα4, Πα5, Πε2, Αη4, Αθ8, Ιγ2, Ιη5, πιόνια β3, γ5. <b>Μαύρα:</b> Ρδ5, Πε7, Πζ7, Αβ8, Αθ1, Ιε5, Ιζ5, πιόνι δ3.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιθ3!</b> Απειλεί 2.Ιζ4#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Ιη7, Ιθ6, Ιδ6, Ιθ4, Ιη3 → 2.Ιε3#<br />• 1…Ιε3 → 2.Ι×ε3#<br />• 1…Ιδ4, Ιδ7, Ιη6, Ι×η4, Ιγ4, Ιζ3 → 2.Ιβ4#<br />• 1…Ιγ6 → 2.Βγ4#</p></details>
<h3 style="text-align:center;">Πρόβλημα 7</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/88410"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board88410.gif" alt="Σκακιστική θέση με 21 κομμάτια: μαύρος βασιλιάς στο γ3, λευκός βασιλιάς στο ε8"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρε8, Βε2, Πβ1, Πβ2, Αα6, Αγ5, Ιδ6, Ιε7, πιόνια β3, γ2, ζ3. <b>Μαύρα:</b> Ργ3, Βζ1, Πδ1, Πε1, Αδ3, Ιε3, πιόνια δ2, δ7, ζ2, η6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.γ×δ3!</b> Απειλεί 2.Ιβ5# και 2.Ιε4#. Μία μόνο κίνηση σταματά τις απειλές:</p><p style="text-align:left;">• 1…Π×β1 → 2.Β×δ2#</p></details>
<h3 style="text-align:center;">Πρόβλημα 8</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/88409"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board88409.gif" alt="Σκακιστική θέση με 18 κομμάτια: μαύρος βασιλιάς στο γ5, λευκός βασιλιάς στο α1"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα1, Βη2, Πα6, Πβ3, Αβ7, Αη1, Ια3, Ιγ6. <b>Μαύρα:</b> Ργ5, Πη4, Πθ3, Αδ3, Αθ8, Ιζ6, Ιη3, πιόνια β5, δ4, δ6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιε7!</b> Απειλεί 2.Πγ6# και 2.Βγ6#. Μία μόνο κίνηση σταματά τις απειλές:</p><p style="text-align:left;">• 1…Αε4 → 2.Π×β5#</p></details>
<h3 style="text-align:center;">Πρόβλημα 9</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/88407"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board88407.gif" alt="Σκακιστική θέση με 12 κομμάτια: μαύρος βασιλιάς στο δ4, λευκός βασιλιάς στο θ7"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρθ7, Βθ2, Πγ5, Πε5, Αε7, Αη6, Ιβ1. <b>Μαύρα:</b> Ρδ4, Πδ1, Πδ6, Ιδ3, Ιζ4.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ια3!</b> Απειλεί 2.Ιβ5# και 2.Ιγ2#. Οι κινήσεις που σταματούν τις απειλές:</p><p style="text-align:left;">• 1…Πδ5 → 2.Πε4#<br />• 1…Ιδ5 → 2.Πγ4#<br />• 1…Ι×ε5 → 2.Βζ2#<br />• 1…Ι×γ5 → 2.Ββ2#</p></details>
<p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p>
<p style="text-align:left;"><i>Πηγή των θέσεων: chesspuzzle.ru</i></p>
```
Evidence: as above (second half of the same rewrite, after the <!--more--> mark).

## 24 — collection of mates in 2
OLD:
```
<div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/83314"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83314.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙ)"/></a> <a href="http://chesspuzzle.ru/problem/83313"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83313.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙ) - Εικόνα 2"/></a></div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/83312"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83312.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙ) - Εικόνα 3"/></a> <a href="http://chesspuzzle.ru/problem/83311"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83311.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙ) - Εικόνα 4"/></a><br />
```
NEW:
```
<p style="text-align:left;">Στις εννέα παρακάτω θέσεις παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Κάθε πρόβλημα έχει μία μόνο σωστή πρώτη κίνηση.</p>
<h3 style="text-align:center;">Πρόβλημα 1</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83314"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83314.gif" alt="Σκακιστική θέση με 12 κομμάτια: μαύρος βασιλιάς στο ε5, λευκός βασιλιάς στο θ6"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρθ6, Βε3, Πδ4, Πζ4, Αθ1, Ια6, Ιη7, πιόνια γ2, ε4. <b>Μαύρα:</b> Ρε5, πιόνια ε6, θ2.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βε1!</b> Τα μαύρα έχουν μόνο δύο κινήσεις. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ρ×ζ4, Ρ×δ4 → 2.ε5#</p></details>
<h3 style="text-align:center;">Πρόβλημα 2</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83313"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83313.gif" alt="Σκακιστική θέση με 13 κομμάτια: μαύρος βασιλιάς στο δ8, λευκός βασιλιάς στο γ1"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ργ1, Ββ4, Πε7, Ιζ6, πιόνι η5. <b>Μαύρα:</b> Ρδ8, Βθ8, Αδ7, Αζ8, πιόνια β7, γ6, γ7, θ3.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βη4!</b> Τα μαύρα μπορούν να πάρουν τη βασίλισσα, αλλά και τότε γίνεται ματ. Απειλεί 2.Β×δ7#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Ργ8, Αγ8, Αε6, Αζ5, Α×η4 → 2.Πε8#<br />• 1…Αε8 → 2.Π×ε8#</p></details>
```
Evidence: FEN of every picture read by script and equal to the FEN on https://chesspuzzle.ru/problem/<number>; mate.py (full search): exactly one key each: 83314 Qe1; 83313 Qg4; 83312 Qg4; 83311 Nd6; 83310 Qf8; 83309 Rd3; 83308 Nc6; 83307 Qh6; 83306 Rb3. All black replies checked.

OLD:
```
</div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/83310"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83310.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙ) - Εικόνα 5"/></a> <a href="http://chesspuzzle.ru/problem/83309"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83309.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙ) - Εικόνα 6"/></a></div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/83308"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83308.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙ) - Εικόνα 7"/></a> <a href="http://chesspuzzle.ru/problem/83307"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83307.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙ) - Εικόνα 8"/></a></div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/83306"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83306.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙ) - Εικόνα 9"/></a></div>
```
NEW:
```
<h3 style="text-align:center;">Πρόβλημα 3</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83312"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83312.gif" alt="Σκακιστική θέση με 15 κομμάτια: μαύρος βασιλιάς στο β6, λευκός βασιλιάς στο β4"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρβ4, Βγ8, Ιγ3, πιόνια β5, γ7, δ2, δ6. <b>Μαύρα:</b> Ρβ6, Πα2, Πθ4, Αα7, Ιζ4, πιόνια β3, β7, δ3.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βη4!</b> Τα μαύρα μπορούν να πάρουν τη βασίλισσα, αλλά και τότε γίνεται ματ. Απειλεί 2.Βη1# και 2.γ8=Ι#. Οι κινήσεις που σταματούν τις απειλές:</p><p style="text-align:left;">• 1…Ιδ5+ → 2.Ι×δ5#<br />• 1…Πα4+ → 2.Ι×α4#</p></details>
<h3 style="text-align:center;">Πρόβλημα 4</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83311"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83311.gif" alt="Σκακιστική θέση με 9 κομμάτια: μαύρος βασιλιάς στο ε7, λευκός βασιλιάς στο θ6"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρθ6, Αδ7, Ιε8, Ιζ6, πιόνια β6, γ7, δ4, η7. <b>Μαύρα:</b> Ρε7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιδ6!</b> Τα μαύρα έχουν μόνο δύο κινήσεις και μετά από καθεμία το ματ γίνεται με προαγωγή σε ίππο. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ρ×ζ6 → 2.η8=Ι#<br />• 1…Ρ×δ6 → 2.γ8=Ι#</p></details>
<h3 style="text-align:center;">Πρόβλημα 5</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83310"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83310.gif" alt="Σκακιστική θέση με 14 κομμάτια: μαύρος βασιλιάς στο δ4, λευκός βασιλιάς στο β1"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρβ1, Βα3, Πγ3, Πθ5, Αδ5, Αη7, Ιδ3, Ιε5, πιόνια β3, η4. <b>Μαύρα:</b> Ρδ4, πιόνια β6, ε4, ε6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βζ8!</b> Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ρ×δ5 → 2.Βδ8#<br />• 1…Ρε3 → 2.Βζ2#<br />• 1…Ρ×γ3 → 2.Ββ4#<br />• 1…ε×δ5 → 2.Ιγ4#<br />• 1…ε×δ3 → 2.Π×δ3#<br />• 1…β5 → 2.Βγ5#<br />• 1…ε3 → 2.Ιγ6#</p></details>
<h3 style="text-align:center;">Πρόβλημα 6</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83309"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83309.gif" alt="Σκακιστική θέση με 18 κομμάτια: μαύρος βασιλιάς στο γ5, λευκός βασιλιάς στο α5"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα5, Βε3, Πδ1, Πθ6, Αβ7, Αθ4, Ιζ7, πιόνια α3, ζ5. <b>Μαύρα:</b> Ργ5, Πη5, Αη6, Ιζ3, πιόνια α4, γ4, δ4, δ5, ε4.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πδ3!</b> Τα μαύρα μπορούν να πάρουν τον πύργο, αλλά και τότε γίνεται ματ. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Πθ5, Π×ζ5, Πη4, Πη3, Πη2, Πη1 → 2.Αε7#<br />• 1…Ιε5, Ι×θ4, Ιθ2, Ιδ2, Ιη1, Ιε1 → 2.Β×δ4#<br />• 1…Αθ7, Α×ζ7, Αθ5, Α×ζ5 → 2.Πγ6#<br />• 1…ε×δ3 → 2.Βε7#<br />• 1…δ×ε3 → 2.Π×δ5#<br />• 1…γ×δ3 → 2.Βγ1#<br />• 1…γ3 → 2.Π×γ3#</p></details>
<h3 style="text-align:center;">Πρόβλημα 7</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83308"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83308.gif" alt="Σκακιστική θέση με 12 κομμάτια: μαύρος βασιλιάς στο δ5, λευκός βασιλιάς στο α6"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα6, Βε2, Πζ6, Αα7, Ια2, Ιδ4, πιόνι β3. <b>Μαύρα:</b> Ρδ5, Ιδ6, Ιε3, πιόνια γ7, ζ7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιγ6!</b> Τα μαύρα μπορούν να πάρουν τον ίππο, αλλά και τότε γίνεται ματ. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ιε4, Ιεζ5, Ιη4, Ιεγ4, Ιη2, Ιζ1, Ιδ1 → 2.Ιαβ4#<br />• 1…Ιε8, Ιγ8, Ιβ7, Ιδζ5, Ιβ5, Ιδγ4 → 2.Βζ3#<br />• 1…Ρ×γ6 → 2.Ββ5#<br />• 1…Ρε4 → 2.Ιγ3#<br />• 1…Ιγ2 → 2.Ιε7#</p></details>
<h3 style="text-align:center;">Πρόβλημα 8</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83307"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83307.gif" alt="Σκακιστική θέση με 10 κομμάτια: μαύρος βασιλιάς στο ε5, λευκός βασιλιάς στο ζ2"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρζ2, Βγ1, Πε8, Αε4, Αε7, πιόνι β3. <b>Μαύρα:</b> Ρε5, πιόνια γ5, δ5, ζ5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βθ6!</b> Απειλεί 2.Α×γ5#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Ρ×ε4 → 2.Βε3#<br />• 1…Ρδ4 → 2.Αζ6#<br />• 1…ζ×ε4 → 2.Βζ6#<br />• 1…δ×ε4 → 2.Βδ6#</p></details>
<h3 style="text-align:center;">Πρόβλημα 9</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83306"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83306.gif" alt="Σκακιστική θέση με 15 κομμάτια: μαύρος βασιλιάς στο δ5, λευκός βασιλιάς στο ζ5"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρζ5, Βα2, Πε4, Πη3, Αη1, Ια7, Ιη8. <b>Μαύρα:</b> Ρδ5, Αζ8, Ιβ4, Ιθ7, πιόνια β5, γ4, δ6, ε5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πβ3!</b> Τα μαύρα μπορούν να πάρουν τον πύργο, αλλά και τότε γίνεται ματ. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Αη7, Αθ6 → 2.Ιε7#<br />• 1…Αε7 → 2.Ι×ε7#<br />• 1…Ιγ6, Ιγ2, Ι×α2 → 2.Π×β5#<br />• 1…Ιζ6 → 2.Ι×ζ6#<br />• 1…Ιη5 → 2.Ιζ6#<br />• 1…Ια6 → 2.Πδ3#<br />• Επίσης: 1…Ιδ3 → 2.Π×δ3# · 1…γ×β3 → 2.Β×β3# · 1…γ3 → 2.Πβ×β4#</p></details>
<p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p>
<p style="text-align:left;"><i>Πηγή των θέσεων: chesspuzzle.ru</i></p>
```
Evidence: as above (second half of the same rewrite, after the <!--more--> mark).

## 25 — collection of mates in 2
OLD:
```
<div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/83305"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83305.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙΙ)"/></a> <a href="http://chesspuzzle.ru/problem/83304"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83304.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙΙ) - Εικόνα 2"/></a></div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/83303"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83303.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙΙ) - Εικόνα 3"/></a> <a href="http://chesspuzzle.ru/problem/83302"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83302.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙΙ) - Εικόνα 4"/></a><br />
```
NEW:
```
<p style="text-align:left;">Στις εννέα παρακάτω θέσεις παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις. Κάθε πρόβλημα έχει μία μόνο σωστή πρώτη κίνηση.</p>
<h3 style="text-align:center;">Πρόβλημα 1</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83305"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83305.gif" alt="Σκακιστική θέση με 18 κομμάτια: μαύρος βασιλιάς στο ε6, λευκός βασιλιάς στο ε8"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρε8, Βγ1, Πδ8, Αα1, Ιβ5, Ιθ3, πιόνια ε4, ε7, η7, θ6. <b>Μαύρα:</b> Ρε6, Βδ6, Πα8, Πη1, Αα2, Ιδ7, πιόνια ζ3, θ7.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βη5!</b> Τα μαύρα μπορούν να πάρουν τη βασίλισσα, αλλά και τότε γίνεται ματ. Απειλεί 2.Βζ5# και 2.η8=Β# και 2.η8=Α#. Οι κινήσεις που σταματούν τις απειλές:</p><p style="text-align:left;">• 1…Π×δ8+ → 2.ε×δ8=Ι#<br />• 1…Ιζ6+ → 2.Β×ζ6#<br />• 1…Β×ε7+ → 2.Β×ε7#<br />• 1…Βζ4 → 2.Ι×ζ4#<br />• 1…Π×η5 → 2.Ι×η5#</p></details>
<h3 style="text-align:center;">Πρόβλημα 2</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83304"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83304.gif" alt="Σκακιστική θέση με 13 κομμάτια: μαύρος βασιλιάς στο ε5, λευκός βασιλιάς στο α4"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα4, Βη4, Αγ5, Αη8, Ιβ8, Ιθ7, πιόνι β3. <b>Μαύρα:</b> Ρε5, Πδ6, Ιγ7, Ιθ1, πιόνια α6, η3.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Αδ5!</b> Τα μαύρα μπορούν να πάρουν τον αξιωματικό, αλλά και τότε γίνεται ματ. Απειλεί 2.Βη5# και 2.Βε4#. Οι κινήσεις που σταματούν τις απειλές:</p><p style="text-align:left;">• 1…Ι×δ5 → 2.Αδ4#<br />• 1…Π×δ5 → 2.Ιγ6#<br />• 1…Ρ×δ5 → 2.Βζ5#</p></details>
```
Evidence: FEN of every picture read by script and equal to the FEN on https://chesspuzzle.ru/problem/<number>; mate.py (full search): exactly one key each: 83305 Qg5; 83304 Bd5; 83303 Rd4; 83302 Nf5+; 83301 Be8; 83300 Rxb5; 83299 Kd5; 83298 Qxh6; 83297 Qh1. All black replies checked.

OLD:
```
</div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/83301"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83301.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙΙ) - Εικόνα 5"/></a> <a href="http://chesspuzzle.ru/problem/83300"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83300.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙΙ) - Εικόνα 6"/></a></div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/83299"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83299.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙΙ) - Εικόνα 7"/></a> <a href="http://chesspuzzle.ru/problem/83298"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83298.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙΙ) - Εικόνα 8"/></a></div><div style="text-align: center;"><a href="http://chesspuzzle.ru/problem/83297"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://chesspuzzle.ru/chess/board83297.gif" alt="▪ Ματ σε δύο κινήσεις - (VΙΙΙ) - Εικόνα 9"/></a></div>
```
NEW:
```
<h3 style="text-align:center;">Πρόβλημα 3</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83303"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83303.gif" alt="Σκακιστική θέση με 10 κομμάτια: μαύρος βασιλιάς στο ε6, λευκός βασιλιάς στο θ4"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρθ4, Βδ3, Πα4, Αα1, Ιθ6. <b>Μαύρα:</b> Ρε6, Αδ7, Ια5, πιόνια ε7, ζ5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Πδ4!</b> Απειλεί 2.Β×ζ5#. Οι κινήσεις που σταματούν την απειλή:</p><p style="text-align:left;">• 1…Ρζ6 → 2.Πδ6#<br />• 1…Ρε5 → 2.Πε4#</p></details>
<h3 style="text-align:center;">Πρόβλημα 4</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83302"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83302.gif" alt="Σκακιστική θέση με 11 κομμάτια: μαύρος βασιλιάς στο ε4, λευκός βασιλιάς στο η1"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρη1, Πε1, Αγ1, Ιδ7, Ιε3, πιόνι β3. <b>Μαύρα:</b> Ρε4, Βη6, Πγ6, Αγ2, πιόνι η4.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ιζ5+!</b> Τα μαύρα μπορούν να πάρουν τον ίππο, αλλά και τότε γίνεται ματ.</p><p style="text-align:left;">• 1…Ρ×ζ5, Ρδ5 → 2.Πε5#<br />• 1…Ρζ3 → 2.Ιε5#<br />• 1…Ρδ3 → 2.Πε3#</p></details>
<h3 style="text-align:center;">Πρόβλημα 5</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83301"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83301.gif" alt="Σκακιστική θέση με 15 κομμάτια: μαύρος βασιλιάς στο ζ5, λευκός βασιλιάς στο θ1"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρθ1, Βη8, Πα1, Πζ1, Αβ5, Ιδ2, πιόνια δ4, ζ4, θ3. <b>Μαύρα:</b> Ρζ5, Αη5, Ιγ5, Ιδ5, πιόνια γ7, ζ6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Αε8!</b> Απειλεί 2.Β×δ5# και 2.Αη6#. Μία μόνο κίνηση σταματά τις απειλές:</p><p style="text-align:left;">• 1…Ιε7 → 2.ζ×η5#</p></details>
<h3 style="text-align:center;">Πρόβλημα 6</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83300"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83300.gif" alt="Σκακιστική θέση με 9 κομμάτια: μαύρος βασιλιάς στο α4, λευκός βασιλιάς στο θ2"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρθ2, Βα8, Πβ2, Ια2, Ιε5. <b>Μαύρα:</b> Ρα4, Αα5, πιόνια β5, γ5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Π×β5!</b> Τα μαύρα μπορούν να πάρουν τον πύργο, αλλά και τότε γίνεται ματ. Απειλεί 2.Β×α5#. Μία μόνο κίνηση σταματά την απειλή:</p><p style="text-align:left;">• 1…Ρ×β5 → 2.Βγ6#</p></details>
<h3 style="text-align:center;">Πρόβλημα 7</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83299"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83299.gif" alt="Σκακιστική θέση με 11 κομμάτια: μαύρος βασιλιάς στο α8, λευκός βασιλιάς στο γ6"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ργ6, Βθ1, Πδ4, Πθ8, Αβ8, Ιβ7, πιόνια α4, γ7. <b>Μαύρα:</b> Ρα8, πιόνια α5, α6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Ρδ5!</b> Τα μαύρα έχουν μία μόνο κίνηση. Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ρ×β7 → 2.Ργ5#</p></details>
<h3 style="text-align:center;">Πρόβλημα 8</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83298"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83298.gif" alt="Σκακιστική θέση με 15 κομμάτια: μαύρος βασιλιάς στο γ5, λευκός βασιλιάς στο ζ2"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρζ2, Βδ2, Πδ4, Αζ7, πιόνια α4, β2, ε5. <b>Μαύρα:</b> Ργ5, Ια3, Ιβ5, πιόνια α5, β3, β6, γ6, θ6.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Β×θ6!</b> Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Ιγ7, Ια7, Ι×δ4, Ιγ3 → 2.Βδ6#<br />• 1…Ιδ6 → 2.Β×δ6#<br />• 1…Ιγ4 → 2.Π×γ4#<br />• 1…Ιγ2, Ιβ1 → 2.Πγ4#<br />• 1…Ρ×δ4 → 2.Βε3#</p></details>
<h3 style="text-align:center;">Πρόβλημα 9</h3>
<div style="text-align:center;"><a href="https://chesspuzzle.ru/problem/83297"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:300px;max-width:100%;" src="https://chesspuzzle.ru/chess/board83297.gif" alt="Σκακιστική θέση με 11 κομμάτια: μαύρος βασιλιάς στο θ5, λευκός βασιλιάς στο α2"/></a></div>
<p style="text-align:left;"><b>Λευκά:</b> Ρα2, Βδ5, Πη6, Αδ8, Αθ7, Ιζ1, πιόνι ζ4. <b>Μαύρα:</b> Ρθ5, Αθ2, Αθ3, πιόνι ζ5.</p><details><summary>Απάντηση</summary><p style="text-align:left;"><b>1.Βθ1!</b> Δεν υπάρχει άμεση απειλή: τα μαύρα βρίσκονται σε τσούγκτσβανγκ και κάθε κίνησή τους επιτρέπει ματ.</p><p style="text-align:left;">• 1…Αη4, Αη2, Αη1 → 2.Ιη3#<br />• 1…Αη3 → 2.Ι×η3#<br />• 1…Α×ζ1 → 2.Βζ3#<br />• 1…Α×ζ4 → 2.Β×θ3#</p></details>
<p style="font-size:15px;"><i>Συμβολισμός: Ρ βασιλιάς, Β βασίλισσα, Π πύργος, Α αξιωματικός, Ι ίππος, × πάρσιμο, + σαχ, # ματ.</i></p>
<p style="text-align:left;"><i>Πηγή των θέσεων: chesspuzzle.ru</i></p>
```
Evidence: as above (second half of the same rewrite, after the <!--more--> mark).

## TITLE 0: Ματ σε 1 κίνηση στο άνοιγμα Caro-Kann: Παίζουν τα λευκά
## TITLE 1: Ματ σε 1 κίνηση: Λευκοί ίπποι στα α7 και α8, μαύρος βασιλιάς στο β8
## TITLE 4: Παίζουν τα λευκά και κερδίζουν: Φινάλε πύργων με λευκό πιόνι στο θ6
## TITLE 5: Ματ σε 1 κίνηση: Τέσσερα λευκά κομμάτια εναντίον 13 μαύρων
## TITLE 6: Ποια λευκή κίνηση δεν κάνει ματ; Σκακιστικό πρόβλημα του Karl Fabel (1952)
## TITLE 7: Ματ σε 1 κίνηση: Μαύρος βασιλιάς ανάμεσα σε δύο λευκούς ίππους στην 5η γραμμή
## TITLE 8: Ματ σε 1 κίνηση με εννέα λευκές βασίλισσες
## TITLE 9: Ματ σε 1 κίνηση με έξι λευκές βασίλισσες και μαύρο βασιλιά στο ε3
## TITLE 10: Ματ σε 1 κίνηση: Λευκός βασιλιάς και ένα πιόνι εναντίον 58 μαύρων βασιλισσών
## TITLE 12: Ματ σε 1 κίνηση με τέχνασμα: Το πρόβλημα του NRK στο Παγκόσμιο Πρωτάθλημα 2021
## TITLE 13: Ματ σε 1 κίνηση σε σκακιέρα 14 × 26 με 232 κομμάτια
## TITLE 14: Ματ σε 2 κινήσεις του James Kipping: Ένα λευκό πιόνι εναντίον 16 μαύρων κομματιών
## TITLE 15: Ματ σε 2 κινήσεις του Sam Loyd (Sunny South, 1885)
## TITLE 16: Ματ σε 2 κινήσεις του Otto Wurzburg: 16 λευκά κομμάτια εναντίον ενός βασιλιά
## TITLE 17: Ματ σε 2 κινήσεις του Sam Loyd (Hartford Globe, 1877)
## TITLE 18: Πέντε προβλήματα ματ σε 2 κινήσεις: Από 6 έως 21 κομμάτια στη σκακιέρα
## TITLE 19: Πέντε προβλήματα ματ σε 2 κινήσεις: Δύο θέσεις διαφέρουν σε ένα μόνο κομμάτι
## TITLE 20: Τρία προβλήματα ματ σε 2 κινήσεις με τον μαύρο βασιλιά στην άκρη της σκακιέρας
## TITLE 21: Επτά προβλήματα ματ σε 2 κινήσεις: Δύο από τις θέσεις μοιάζουν πολύ μεταξύ τους
## TITLE 22: Επτά προβλήματα ματ σε 2 κινήσεις: Από 9 έως 20 κομμάτια στη σκακιέρα
## TITLE 23: Εννέα προβλήματα ματ σε 2 κινήσεις: Από 10 έως 21 κομμάτια στη σκακιέρα
## TITLE 24: Εννέα προβλήματα ματ σε 2 κινήσεις: Από μοναχικό μαύρο βασιλιά έως 18 κομμάτια
## TITLE 25: Εννέα προβλήματα ματ σε 2 κινήσεις: Από 9 έως 18 κομμάτια στη σκακιέρα
## TITLE 26: Ματ σε 2 κινήσεις του L. Mussini: Βασίλισσα, αξιωματικός και τρία λευκά πιόνια
## TITLE 27: Ματ σε 2 κινήσεις του J. da C. Andrade (Empire Review, 1923)
## TITLE 28: Ματ σε 2 κινήσεις του A. Jakab (Good Companion, 1922)

## UNVERIFIED
- Composers of the problems in posts 18–25 (chesspuzzle.ru gives none) and of 0, 1, 4, 5, 7–10, 13. YACPDB (https://www.yacpdb.org/gateway/ql, Matrix search) answered every query with a database error today, so nothing was added.
- 16 Wurzburg, 26 Mussini and 14 Kipping: Futility Closet gives no year; none is written.

## NOTES
- 4: the old title said «Ματ σε 1». There is no mate in 1; the text («κερδίζουν») is right. Checked with Stockfish, not with a full search.
- 21, second problem (chesspuzzle 299183, FEN B7/8/Q6n/2p2pbn/4R3/5K2/2pP3p/q4N1k) has no mate in 2: full search finds no key, the nearest try 1.Kf2 fails to 1…Qxa6, and the three votes on the source page say «Отсутствует решение». It is removed from the post; seven problems remain.
- 13: board 14×26, so a script of my own was used (sk1A_big.py), not python-chess; coordinates stay in Latin letters as in the picture.
- All pictures of chesspuzzle.ru and futilitycloset.com are now called by https (200).
- 18–25: rewritten in full from the parts before and after the <!--more--> mark, which is not touched. Post 20 has no such mark.

## DESC
- 0: Παίζουν τα λευκά και κάνουν ματ σε μία κίνηση σε θέση από το άνοιγμα Caro-Kann, με 15 κομμάτια σε κάθε πλευρά.
- 1: Παίζουν τα λευκά και κάνουν ματ σε μία κίνηση, με μαύρο βασιλιά στο β8 και λευκούς ίππους στα α7 και α8· με απάντηση.
- 2: (διαγράφεται ως διπλό)
- 3: (διαγράφεται ως διπλό)
- 4: Φινάλε με έναν πύργο σε κάθε πλευρά και λευκό πιόνι στο θ6: παίζουν τα λευκά και κερδίζουν. Με την απάντηση και τις βασικές βαριάντες.
- 5: Παίζουν τα λευκά και κάνουν ματ σε μία κίνηση με βασιλιά, πύργο και δύο πιόνια εναντίον δεκατριών μαύρων κομματιών.
- 6: Τα λευκά έχουν 14 νόμιμες κινήσεις και οι 13 κάνουν αμέσως ματ. Ποια δεν κάνει; Πρόβλημα του Karl Fabel από το 1952.
- 7: Παίζουν τα λευκά και κάνουν ματ σε μία κίνηση, με τον μαύρο βασιλιά στο ε5 ανάμεσα σε δύο λευκούς ίππους· με απάντηση.
- 8: Παίζουν τα λευκά και κάνουν ματ σε μία κίνηση σε θέση με εννέα λευκές βασίλισσες, όπου μόνο ένα σαχ είναι ματ.
- 9: Παίζουν τα λευκά και κάνουν ματ σε μία κίνηση σε θέση με έξι λευκές βασίλισσες και μαύρο βασιλιά στο ε3· με απάντηση.
- 10: Η σκακιέρα είναι γεμάτη με 58 μαύρες βασίλισσες, αλλά τα λευκά, με έναν βασιλιά και ένα πιόνι, κάνουν ματ σε μία κίνηση.
- 11: (διαγράφεται ως διπλό)
- 12: Το πρόβλημα που παρουσίασε το NRK στο Παγκόσμιο Πρωτάθλημα Σκακιού 2021: ματ σε μία κίνηση, με ένα τέχνασμα στη θέση.
- 13: Παίζουν τα λευκά και κάνουν ματ σε μία κίνηση σε σκακιέρα με 14 στήλες, 26 γραμμές και 232 κομμάτια· με απάντηση.
- 14: Πρόβλημα του James Kipping: παίζουν τα λευκά, με βασιλιά και ένα πιόνι, και κάνουν ματ σε δύο κινήσεις εναντίον 16 κομματιών.
- 15: Πρόβλημα του Sam Loyd από το 1885, με επτά κομμάτια: παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
- 16: Πρόβλημα του Otto Wurzburg: ο μαύρος βασιλιάς είναι μόνος του και τα λευκά κάνουν ματ σε δύο κινήσεις.
- 17: Πρόβλημα του Sam Loyd από το 1877, με δέκα κομμάτια: παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
- 18: Πέντε θέσεις όπου παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις, με τα κομμάτια γραμμένα και τις απαντήσεις.
- 19: Πέντε προβλήματα ματ σε δύο κινήσεις με απαντήσεις· το τρίτο και το τέταρτο διαφέρουν μόνο στο κομμάτι του ζ3.
- 20: Τρία προβλήματα ματ σε δύο κινήσεις, με τον μαύρο βασιλιά στο α5 ή στο θ8, και οι απαντήσεις με τις βασικές βαριάντες.
- 21: Επτά προβλήματα όπου παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις, με 10 έως 18 κομμάτια το καθένα, και οι απαντήσεις.
- 22: Επτά προβλήματα ματ σε δύο κινήσεις με 9 έως 20 κομμάτια: οι θέσεις με λόγια και οι απαντήσεις με τις βαριάντες.
- 23: Εννέα προβλήματα όπου παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις, με 10 έως 21 κομμάτια, και οι απαντήσεις.
- 24: Εννέα προβλήματα ματ σε δύο κινήσεις με απαντήσεις· σε ένα από αυτά ο μαύρος βασιλιάς είναι μόνος του.
- 25: Εννέα προβλήματα όπου παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις, με 9 έως 18 κομμάτια, και οι απαντήσεις.
- 26: Πρόβλημα του L. Mussini: παίζουν τα λευκά, με βασίλισσα, αξιωματικό και τρία πιόνια, και κάνουν ματ σε δύο κινήσεις.
- 27: Πρόβλημα του J. da C. Andrade από το Empire Review (1923): παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
- 28: Πρόβλημα του A. Jakab από το 1922, με πέντε μόνο κομμάτια: παίζουν τα λευκά και κάνουν ματ σε δύο κινήσεις.
