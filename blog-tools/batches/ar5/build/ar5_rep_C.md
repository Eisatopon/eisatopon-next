# ar5 group C: posts 49–72

## DUP ar5#54 59205756273681577 ar5#53 6602332514477226524
KEEP ar5#54, DELETE ar5#53 (same story of 0.506127 → 0.506; ar5#54 also has the 1963 paper, its reception and the 1972 talk; the clarification about the title is moved from ar5#53 by an edit; the picture of ar5#53 is an AI scene with an invented portrait).

## DUP ar5#54 59205756273681577 ar5#52 118217338282199617
KEEP ar5#54, DELETE ar5#52 (same subject; ar5#52 has a wrong number, 2,564012 instead of 0,506127, the three-equation system instead of the 12-variable model, and general life advice; its clean picture of the attractor is moved into ar5#54: do not delete the image file).

## DUP LIVE 8133789021289025284 ar5#63 345450991205194001
KEEP live 8133789021289025284 (already checked in batch bi4, much more exact: three teams, dates, odds, German side), DELETE ar5#63 (same subject, nothing essential of its own).

## DUP ar5#68 5040477187535614392 ar5#69 4263122487209984922
KEEP ar5#68, DELETE ar5#69 (same outline: Navier–Stokes, grid, butterfly effect, limits; ar5#68 is up to date and has sources; ar5#69 says that the missing closed solution of Navier–Stokes is the Millennium problem and gives a world-wide grid of 1 km³ blocks, both wrong).

Kept apart on purpose: ar5#61 (pyrocumulus, own wind) and ar5#62 (heat equation, power law, percolation); ar5#66 (three hard phenomena, ensembles, AI) and ar5#68 (Navier–Stokes, chaos); ar5#67 (tornadoes); ar5#50 (science of the Netflix series) and the live posts 8630976645037496093, 958649400409721945 (history of the three-body problem); ar5#54 and the live post 8235846708555013437 (equations of the Lorenz attractor); ar5#56 and the live posts 3967549591354456946, 4086377593762306050.

## DRAFT 58
The main claim is false and cannot be repaired by small edits. The article says that «όλη η αριθμητική των σημερινών υπολογιστών βασίζεται στον ε–δ λογισμό», that AI uses «τον λάθος τύπο αριθμών» and that networks only have finite steps instead of derivatives, therefore «μαθηματική τύφλωση». In fact computers use floating-point arithmetic, not ε–δ, and neural networks compute derivatives by automatic differentiation (the chain rule, exact up to rounding), not by finite differences: https://en.wikipedia.org/w/index.php?title=Automatic_differentiation&action=raw. The «real infinitesimals» of the proposal are the dual numbers with ε² = 0, the standard tool of the same automatic differentiation. The only source is the personal blog of Jose Crespo (josecrespophd.org, dev.to); the promised benefits («βελτιώνοντας ριζικά την απόδοση», «γεωμετρική όραση») have no published evidence. All sections repeat the claim, so nothing useful remains after the cuts. Title and description are given below only for completeness.

## 49 — Bak–Sneppen
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEinuULZAVDAcva0MVCUGL4oh6K4c3GDMomBOIY_Kvr-zUs3CSpZLAGbBLhlaCXIRSAM2_G0DXm-FoOl6BxTjlQObn21YEV-6G0v9XnequDjhd3z8NtnRbE55EdIOlXbvJy3IHMcXzs-ksypZbYhgWN5HaQVxuECBZkwvGX75eiNLwn_h-mhWET_HePMNss/s540/ssstwitter.com_1761019924376.gif" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:540px;max-width:100%;" alt="Γραφική απεικόνιση ειδών σε κύκλο, το πιο αδύναμο επισημαίνεται και μαζί οι γείτονές του — Παρουσίαση του μοντέλου Bak–Sneppen." border="0" data-original-height="540" data-original-width="540" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEinuULZAVDAcva0MVCUGL4oh6K4c3GDMomBOIY_Kvr-zUs3CSpZLAGbBLhlaCXIRSAM2_G0DXm-FoOl6BxTjlQObn21YEV-6G0v9XnequDjhd3z8NtnRbE55EdIOlXbvJy3IHMcXzs-ksypZbYhgWN5HaQVxuECBZkwvGX75eiNLwn_h-mhWET_HePMNss/s1600/ssstwitter.com_1761019924376.gif" /></a></div>
```
NEW:
```
<figure style="margin: 18px auto; max-width: 600px; text-align: center;"><svg aria-label="Σημεία με την τιμή fitness 60 ειδών. Σχεδόν όλα βρίσκονται πάνω από τη διακεκομμένη γραμμή 0,667· το πιο αδύναμο είδος είναι κόκκινο και οι δύο γείτονές του πορτοκαλί." role="img" style="display: block; height: auto; max-width: 100%; width: 100%;" viewBox="0 0 480 290" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="480" height="290" fill="#ffffff"></rect><line x1="44" y1="250" x2="470" y2="250" stroke="#90a4ae" stroke-width="1.5"></line><line x1="44" y1="250" x2="44" y2="34" stroke="#90a4ae" stroke-width="1.5"></line><text x="38" y="255" font-family="Arial, sans-serif" font-size="15" text-anchor="end" fill="#37474f">0</text><text x="38" y="150" font-family="Arial, sans-serif" font-size="15" text-anchor="end" fill="#37474f">0,5</text><text x="38" y="45" font-family="Arial, sans-serif" font-size="15" text-anchor="end" fill="#37474f">1</text><line x1="44" y1="109.93" x2="470" y2="109.93" stroke="#c62828" stroke-width="2" stroke-dasharray="7 5"></line><circle cx="50" cy="83.5" r="3.4" fill="#1565c0"></circle><circle cx="57" cy="52.3" r="3.4" fill="#1565c0"></circle><circle cx="64" cy="96.8" r="3.4" fill="#1565c0"></circle><circle cx="71" cy="74" r="3.4" fill="#1565c0"></circle><circle cx="78" cy="54.5" r="3.4" fill="#1565c0"></circle><circle cx="85" cy="102.4" r="3.4" fill="#1565c0"></circle><circle cx="92" cy="58" r="3.4" fill="#1565c0"></circle><circle cx="99" cy="57.7" r="3.4" fill="#1565c0"></circle><circle cx="106" cy="62.4" r="3.4" fill="#1565c0"></circle><circle cx="113" cy="54.5" r="3.4" fill="#1565c0"></circle><circle cx="120" cy="54.8" r="3.4" fill="#1565c0"></circle><circle cx="127" cy="97.4" r="3.4" fill="#1565c0"></circle><circle cx="134" cy="98.5" r="3.4" fill="#1565c0"></circle><circle cx="141" cy="90.8" r="3.4" fill="#1565c0"></circle><circle cx="148" cy="76.3" r="3.4" fill="#1565c0"></circle><circle cx="155" cy="53.4" r="3.4" fill="#1565c0"></circle><circle cx="162" cy="50.8" r="3.4" fill="#1565c0"></circle><circle cx="169" cy="102.5" r="3.4" fill="#1565c0"></circle><circle cx="176" cy="111.9" r="3.4" fill="#1565c0"></circle><circle cx="183" cy="58.6" r="3.4" fill="#1565c0"></circle><circle cx="190" cy="62" r="3.4" fill="#1565c0"></circle><circle cx="197" cy="52.8" r="3.4" fill="#1565c0"></circle><circle cx="204" cy="68.1" r="3.4" fill="#1565c0"></circle><circle cx="211" cy="99.4" r="3.4" fill="#1565c0"></circle><circle cx="218" cy="84.9" r="3.4" fill="#1565c0"></circle><circle cx="225" cy="42.4" r="3.4" fill="#1565c0"></circle><circle cx="232" cy="89.4" r="3.4" fill="#1565c0"></circle><circle cx="239" cy="95.4" r="3.4" fill="#1565c0"></circle><circle cx="246" cy="52.3" r="3.4" fill="#1565c0"></circle><circle cx="253" cy="106.5" r="5" fill="#ef6c00"></circle><circle cx="260" cy="167.7" r="5" fill="#c62828"></circle><circle cx="267" cy="45.9" r="5" fill="#ef6c00"></circle><circle cx="274" cy="64.4" r="3.4" fill="#1565c0"></circle><circle cx="281" cy="61.8" r="3.4" fill="#1565c0"></circle><circle cx="288" cy="67" r="3.4" fill="#1565c0"></circle><circle cx="295" cy="50.9" r="3.4" fill="#1565c0"></circle><circle cx="302" cy="123.7" r="3.4" fill="#1565c0"></circle><circle cx="309" cy="45" r="3.4" fill="#1565c0"></circle><circle cx="316" cy="66.4" r="3.4" fill="#1565c0"></circle><circle cx="323" cy="46" r="3.4" fill="#1565c0"></circle><circle cx="330" cy="101.9" r="3.4" fill="#1565c0"></circle><circle cx="337" cy="93.5" r="3.4" fill="#1565c0"></circle><circle cx="344" cy="106.9" r="3.4" fill="#1565c0"></circle><circle cx="351" cy="100.6" r="3.4" fill="#1565c0"></circle><circle cx="358" cy="99.7" r="3.4" fill="#1565c0"></circle><circle cx="365" cy="82.2" r="3.4" fill="#1565c0"></circle><circle cx="372" cy="78.4" r="3.4" fill="#1565c0"></circle><circle cx="379" cy="55.8" r="3.4" fill="#1565c0"></circle><circle cx="386" cy="106.8" r="3.4" fill="#1565c0"></circle><circle cx="393" cy="60.5" r="3.4" fill="#1565c0"></circle><circle cx="400" cy="76.9" r="3.4" fill="#1565c0"></circle><circle cx="407" cy="63.7" r="3.4" fill="#1565c0"></circle><circle cx="414" cy="85" r="3.4" fill="#1565c0"></circle><circle cx="421" cy="56.1" r="3.4" fill="#1565c0"></circle><circle cx="428" cy="40.8" r="3.4" fill="#1565c0"></circle><circle cx="435" cy="45.4" r="3.4" fill="#1565c0"></circle><circle cx="442" cy="114.9" r="3.4" fill="#1565c0"></circle><circle cx="449" cy="70.5" r="3.4" fill="#1565c0"></circle><circle cx="456" cy="75.3" r="3.4" fill="#1565c0"></circle><circle cx="463" cy="41" r="3.4" fill="#1565c0"></circle><text x="257" y="278" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">60 είδη στη σειρά (ο κύκλος ανοιγμένος)</text><text x="50" y="24" font-family="Arial, sans-serif" font-size="15" text-anchor="start" fill="#37474f">fitness</text></svg><figcaption style="color: #546e7a; font-size: 0.9em; margin-top: 8px;">Στιγμιότυπο υπολογιστικής προσομοίωσης με 60 είδη: το πιο αδύναμο (κόκκινο) και οι δύο γείτονές του (πορτοκαλί) θα αντικατασταθούν. Η διακεκομμένη γραμμή είναι το κατώφλι 0,667.</figcaption></figure>
```
Evidence: The image link is dead (HTTP 404). Replaced by an exact inline SVG: state of my own simulation with 60 species (numpy, script ar5C_svg.py) at a moment when 4 species are below 0.667.

OLD:
```
είναι μια από τις πιο κομψές αποδείξεις ότι η πολυπλοκότητα δεν χρειάζεται πολύπλοκους κανόνες. Αναπτύχθηκε το 1993 από τους φυσικούς Per Bak και Kim Sneppen, αυτό το μαθηματικό μοντέλο προσομοιώνει την εξέλιξη ως μια διαδικασία
```
NEW:
```
δείχνει με κομψό τρόπο ότι η πολυπλοκότητα δεν χρειάζεται πολύπλοκους κανόνες. Το πρότειναν το 1993 οι φυσικοί Per Bak και Kim Sneppen και παρουσιάζει την εξέλιξη ως μια διαδικασία
```
Evidence: Grammar («Αναπτύχθηκε …, αυτό το μοντέλο προσομοιώνει») and «αποδείξεις» for a model. https://en.wikipedia.org/w/index.php?title=Bak%E2%80%93Sneppen_model&action=raw : «Bak, P., Kim Sneppen, 1993, Punctuated equilibrium and criticality in a simple model of evolution, Physical Review Letters 71»; «not designed so much to be an accurate model of evolutionary biology».

OLD:
```
το σύστημα αυτο-οργανώνεται: η ελάχιστη τιμή fitness σταθεροποιείται γύρω από ένα
```
NEW:
```
το σύστημα αυτο-οργανώνεται: σχεδόν όλα τα είδη έχουν πια τιμή fitness πάνω από ένα
```
Evidence: The minimum does not settle at the threshold; it keeps jumping between 0 and the threshold. ar5C_calc.py output: N=300, 1.5 million steps: histogram density about 0.01 below 0.3 and 2.6–3.0 above 0.67; mean of the minimum 0.217, largest minimum 0.6626.

OLD:
```
f_c ≈ 0.667 (για μονοδιάστατο δίκτυο).
```
NEW:
```
\(f_c \approx 0{,}667\) (όταν τα είδη είναι διατεταγμένα σε κύκλο). Η ελάχιστη τιμή συνεχίζει να αλλάζει σε κάθε βήμα, αλλά μένει κάτω από αυτό το όριο.
```
Evidence: Raw subscript to math. Threshold 0.66702(3): https://arxiv.org/pdf/2306.08895 (WebSearch excerpt); the second sentence follows from the same simulation (largest minimum 0.6626).

OLD:
```
ένας «κατακλυσμός» (avalanche)
```
NEW:
```
μια «χιονοστιβάδα» (avalanche)
```
Evidence: avalanche = χιονοστιβάδα, not cataclysm.

OLD:
```
Το εκπληκτικό; Το μέγεθος αυτών των καταρρακτών ακολουθεί
```
NEW:
```
Το μέγεθος αυτών των καταρρακτών ακολουθεί
```
Evidence: Hype word.

OLD:
```
Μικροί κατακλυσμοί είναι συχνοί, μεγάλοι είναι σπάνιοι—αλλά συμβαίνουν. Όπως ακριβώς οι μαζικές εξαφανίσεις στη βιολογική εξέλιξη (σκεφτείτε τους δεινόσαυρους), οι οικονομικές κρίσεις ή οι σεισμοί.
```
NEW:
```
Οι μικρές χιονοστιβάδες είναι συχνές, οι μεγάλες σπάνιες, αλλά συμβαίνουν. Παρόμοια στατιστική εικόνα έχουν οι σεισμοί, και το μοντέλο προτάθηκε ως απλή εξήγηση για το πώς κατανέμονται οι εξαφανίσεις ειδών στα απολιθώματα. Δεν είναι όμως ακριβές βιολογικό μοντέλο: η εξαφάνιση των δεινοσαύρων, για παράδειγμα, συνδέεται με πρόσκρουση αστεροειδούς.
```
Evidence: «Όπως ακριβώς» is too strong and the dinosaurs are the classical example of an external cause. Same Wikipedia page: «It is a minimalistic model, designed not so much to be an accurate model of evolutionary biology, as it is to show that bursty avalanche phenomena …»; https://en.wikipedia.org/wiki/Cretaceous%E2%80%93Paleogene_extinction_event (asteroid impact).

OLD:
```
Το σύστημα είναι ντετερμινιστικό (δεν έχει κρυφές μεταβλητές), αλλά 
```
NEW:
```
Ο κανόνας είναι απλός, αλλά οι νέες τιμές είναι τυχαίες, άρα το σύστημα είναι στοχαστικό, όχι ντετερμινιστικό, και 
```
Evidence: False: the model draws three new random numbers at each step (the article itself says «με τυχαίες τιμές fitness»). Same page: «with a new random fitness».

OLD:
```
πότε θα έρθει ο επόμενος «μεγάλος» κατακλυσμός—μόνο ότι
```
NEW:
```
πότε θα έρθει η επόμενη «μεγάλη» χιονοστιβάδα—μόνο ότι
```
Evidence: Agreement with the corrected term.

OLD:
```
Τρεις αριθμοί, ένας κύκλος, ένας κανόνας.
```
NEW:
```
Τρεις νέοι αριθμοί σε κάθε βήμα, ένας κύκλος, ένας κανόνας.
```
Evidence: Precision (three replaced values per step).

## 50 — Three-body problem
OLD:
```
<blockquote data-end="662" data-start="482"><p data-end="662" data-start="484"></p><div style="text-align: justify;"><em data-end="602" data-start="484">"Δεν είναι η φαντασία που υπερβαίνει την επιστήμη – είναι η ίδια η επιστήμη που πολλές φορές ξεπερνά κάθε φαντασία."</em></div><div style="text-align: justify;">— <em data-end="662" data-start="609">Απόσπασμα εμπνευσμένο από τη σειρά "3 Body Problem"<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjMF5gK11Zml5ucK-vKG6oDIOfwT-mVLsRt0QJ08NMzeKOCSFO36KFfA0Fqe9CevtJvmyn40sYUm9OoFmxdYGZpvErEYkSX1VD53W22Ju_43AV9swDpQnKaCqpzcr2LQkC-JZ4CTw06JhvYyXpnh4D9haVVoc6zb2FDNHkWGWghRcMcilUOST3nTiamQwA/s1920/image_7396_1e-LTT-1445Ab.jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="1080" data-original-width="1920" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjMF5gK11Zml5ucK-vKG6oDIOfwT-mVLsRt0QJ08NMzeKOCSFO36KFfA0Fqe9CevtJvmyn40sYUm9OoFmxdYGZpvErEYkSX1VD53W22Ju_43AV9swDpQnKaCqpzcr2LQkC-JZ4CTw06JhvYyXpnh4D9haVVoc6zb2FDNHkWGWghRcMcilUOST3nTiamQwA/s1600/image_7396_1e-LTT-1445Ab.jpg" alt="📡 Το Πρόβλημα των Τριών Σωμάτων: Η Χαοτική Φυσική πίσω από την επιτυχία του Netflix"/></a></div></em></div><p></p>
</blockquote>
```
NEW:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjMF5gK11Zml5ucK-vKG6oDIOfwT-mVLsRt0QJ08NMzeKOCSFO36KFfA0Fqe9CevtJvmyn40sYUm9OoFmxdYGZpvErEYkSX1VD53W22Ju_43AV9swDpQnKaCqpzcr2LQkC-JZ4CTw06JhvYyXpnh4D9haVVoc6zb2FDNHkWGWghRcMcilUOST3nTiamQwA/s1920/image_7396_1e-LTT-1445Ab.jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="1080" data-original-width="1920" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjMF5gK11Zml5ucK-vKG6oDIOfwT-mVLsRt0QJ08NMzeKOCSFO36KFfA0Fqe9CevtJvmyn40sYUm9OoFmxdYGZpvErEYkSX1VD53W22Ju_43AV9swDpQnKaCqpzcr2LQkC-JZ4CTw06JhvYyXpnh4D9haVVoc6zb2FDNHkWGWghRcMcilUOST3nTiamQwA/s1600/image_7396_1e-LTT-1445Ab.jpg" alt="Καλλιτεχνική απεικόνιση του τριπλού αστρικού συστήματος LTT 1445 με έναν πλανήτη"/></a></div>
```
Evidence: Invented motto («Απόσπασμα εμπνευσμένο από τη σειρά») cannot be traced; removed, picture kept. Alt text from https://www.sci.news/astronomy/three-body-problem-12844.html : «An artist’s impression of the triple-star system LTT 1445. Image credit: Sci.News.»

OLD:
```
Η νέα σειρά του Netflix 
```
NEW:
```
Η σειρά του Netflix 
```
Evidence: It is from 2024. https://en.wikipedia.org/w/index.php?title=3_Body_Problem_(TV_series)&action=raw : «was released on Netflix on March 21, 2024».

OLD:
```
, βασισμένη στην τριλογία του Κινέζου
```
NEW:
```
 (2024), βασισμένη στην τριλογία του Κινέζου
```
Evidence: Same source.

OLD:
```
Το 2000, ανακαλύφθηκε μια λύση
```
NEW:
```
Το 1993 ο Cristopher Moore βρήκε αριθμητικά, και το 2000 οι Alain Chenciner και Richard Montgomery απέδειξαν, μια λύση
```
Evidence: https://en.wikipedia.org/w/index.php?title=Three-body_problem&action=raw : «In 1993 physicist Cris Moore … found a zero angular momentum solution with three equal masses moving around a figure-eight shape. In 2000, mathematicians Alain Chenciner and Richard Montgomery proved its formal existence.»

OLD:
```
κινούνται σε συμμετρική κυκλική πορεία, κυνηγώντας το ένα το άλλο!
```
NEW:
```
κινούνται πάνω στην ίδια κλειστή τροχιά σε σχήμα 8, κυνηγώντας το ένα το άλλο.
```
Evidence: The orbit is a figure eight, not a circle (same source).

OLD:
```
Dr. Shane Ross, η παρουσία
```
NEW:
```
Shane Ross (Virginia Tech), η παρουσία
```
Evidence: Affiliation as in Sci.News, 10 Apr 2024: «it would either collide with one or be ejected from the system».

OLD:
```
Οι επιστήμονες επισημαίνουν ότι η κλιματική σταθερότητα που απολαμβάνουμε στη Γη είναι 
```
NEW:
```
Ο Ross επισημαίνει ότι η κλιματική σταθερότητα των τελευταίων περίπου 10.000 ετών στη Γη είναι 
```
Evidence: Same page: «We have been fortunate to have had about 10,000 years of the most stable climate in Earth’s history … when in fact, it’s the exception.»

OLD:
```
Σύμφωνα με τους ειδικούς, απαιτούνται 
```
NEW:
```
Κατά τον ίδιο, απαιτούνται 
```
Evidence: One expert, not «the experts».

OLD:
```
>πάνω από 100 παράγοντες<
```
NEW:
```
>τουλάχιστον εκατό ανεξάρτητοι παράγοντες<
```
Evidence: Same page: «there are at least a hundred independent factors that are required to create an Earth-like planet that supports life as we know it».

## 51 — Aizawa attractor
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjy55-9nxU6yu7QJWmjsPlJddP9jeIVUu1IM5GZiy-RRAuYj1EPpJRpRXTEdro6qsDdrhgeYyxtRbEOMvO-5usEAEaASbHe0L8z7H10RBgOacRx6BbABPz0lgfXs0n4P0HFQ4MmOBzNuzyU0f1H2DCjyodNUaDndMip8jacyPAXkBSV2aOv7o4e5Jhu4zQ/s420/ssstwitter.com_1760800561344.gif" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:420px;max-width:100%;" border="0" data-original-height="360" data-original-width="420" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjy55-9nxU6yu7QJWmjsPlJddP9jeIVUu1IM5GZiy-RRAuYj1EPpJRpRXTEdro6qsDdrhgeYyxtRbEOMvO-5usEAEaASbHe0L8z7H10RBgOacRx6BbABPz0lgfXs0n4P0HFQ4MmOBzNuzyU0f1H2DCjyodNUaDndMip8jacyPAXkBSV2aOv7o4e5Jhu4zQ/s1600/ssstwitter.com_1760800561344.gif" alt="🌌 Ο Ελκυστής του Aizawa — Όταν η Απλότητα Γεννά το Χάος"/></a></div>
```
NEW:
```
<figure style="margin: 18px auto; max-width: 520px; text-align: center;"><svg aria-label="Πλάγια όψη του ελκυστή του Aizawa: μια γραμμή που τυλίγεται γύρω από μια σφαιρική επιφάνεια και περνά ξανά και ξανά από έναν στενό κεντρικό σωλήνα." role="img" style="display: block; height: auto; max-width: 100%; width: 100%;" viewBox="0 0 480 310" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="480" height="310" fill="#ffffff"></rect><polyline points="224,264 245,262 263,261 277,258 287,256 292,253 293,249 290,245 283,241 274,236 263,231 251,225 240,219 229,212 219,205 212,197 206,189 203,181 203,172 206,163 211,153 218,144 227,135 238,126 250,117 262,109 274,102 284,96 292,90 297,85 298,81 294,78 285,75 270,74 249,73 225,74 198,75 170,77 143,80 122,84 109,89 105,96 114,103 135,111 168,119 210,127 259,136 308,146 354,157 392,167 417,176 427,186 421,195 400,205 367,214 325,223 279,231 233,238 192,245 159,250 136,255 124,259 122,262 130,264 146,266 166,267 190,267 215,267 239,267 259,265 276,264 287,262 294,260 296,257 293,254 287,250 278,246 267,242 255,237 243,232 232,226 222,220 214,213 209,206 205,198 205,190 207,182 211,173 217,164 225,154 235,145 245,136 256,126 266,118 275,110 282,102 287,95 289,89 287,84 280,80 269,77 254,74 234,73 212,72 189,72 166,73 147,74 132,77 125,81 128,86 142,91 166,97 200,103 243,110 289,119 335,128 376,137 408,146 427,156 430,165 417,175 388,186 348,197 299,208 248,218 200,228 158,237 127,244 108,251 101,257 107,262 123,266 146,269 173,271 202,273 230,274 255,275 275,275 290,274 299,274 302,272 300,271 294,269 284,267 272,264 260,261 247,258 236,254 226,250 218,245 212,240 209,235 209,229 211,223 214,216 220,208 226,201 234,192 241,183 249,174 256,165 261,155 266,145 269,136 270,126 268,117 265,109 259,101 251,94 240,87 229,82 216,77 204,73 192,70 183,68 178,67 177,66 181,66 192,66 210,67 233,69 261,71 292,74 324,78 352,82 375,87 389,92 390,99 379,106 353,116 314,127 266,139 212,152 159,165 112,178 76,192 56,206 52,219 64,230 91,241 127,250 169,257 212,264 251,270 285,275 310,278 326,281 333,284 331,286 323,287 309,288 292,288 274,288 255,287 239,286 225,285 214,284 207,282 204,280 203,278 206,275 211,272 217,269 224,266 232,263 239,259 245,254 251,250 255,245 257,239 258,233 258,227 256,220 253,213 250,205 246,197 242,188 237,179 233,169 229,159 226,149 224,139 223,129 223,119 224,110 227,102 231,94 236,87 243,81 250,75 257,71 265,67 271,64 276,61 278,59 278,58 273,57 265,56 253,56 237,57 218,57 197,59 177,60 158,63 144,66 137,69 138,74 148,78 169,84 200,90 239,97 283,105 328,113 370,122 403,132 425,141 431,150 421,161 395,172 356,185 306,197 253,209 201,221 156,231 121,241 100,249 92,257 97,263 113,268 137,272 166,276 197,278 227,280 254,282 275,283 291,283 300,283 303,283 301,282 294,281 285,279 273,277 260,275 248,273 237,270 227,267 220,264 215,260 212,256 212,252 214,247 218,242 223,237 228,231 235,224 241,217 246,210 251,202 255,194 258,185 259,175 259,166 258,156 256,146 252,136 247,126 241,117 234,108 227,100 221,92 215,86 210,80 207,75 207,71 209,67 214,65 223,62 235,61 250,60 267,59 284,59 301,60 315,61 325,62 329,64 325,66 312,70 290,74 260,79 223,85 182,92 141,100 104,110 76,121 60,133 60,147 76,160 106,172 149,184 199,195 251,206 300,216 341,226 371,234 387,242 390,248 381,254 361,259 334,263 303,266 270,269 240,270 214,271 193,272 179,272 171,272 170,271 174,269 183,268 195,266 209,263 223,260 237,257 250,253 260,249 268,245 273,240 275,235 275,229 272,223 267,216 260,209 252,201 244,193 235,185 227,176 220,166 214,157 210,147 208,138 208,128 211,119 216,111 223,103 233,96 244,89 257,84 270,79 283,75 294,72 302,70 306,68 305,67 298,67 284,68 263,69 237,72 206,75 173,78 141,83 114,90 95,97 86,106 91,116 110,125 142,135 185,146 235,156 287,167 335,178 376,188 404,198 417,207 416,216 399,224 371,232 335,239 294,245 253,250 215,255 183,259 160,261 146,264 141,265 144,266 154,266 170,266 189,265 209,264 230,262 248,260 264,258 276,255 284,252 288,248 288,244 285,239 278,234 269,229 259,223 248,216 237,209 227,202 219,194 211,186 207,177 204,168 204,159 207,149 212,140 219,131 229,122 240,114 253,106 265,99 278,93 289,87 297,83 302,79 302,76 297,74 286,73 268,72 245,73 218,74 188,76 158,80 131,84 110,90 98,97 97,104 110,113 136,121 173,130 219,140 269,150 319,160 364,171 398,181 418,191 423,200 413,209 389,217 354,226 312,233 268,240 225,246 188,251 159,255 140,259 131,261 132,263 141,265 156,265 176,265 199,265 221,264 243,263 261,261 276,259 286,256 292,253 293,250 290,246 284,242 275,237 264,232 253,226 241,220 230,214 220,206 213,199 207,191 204,182 203,174 205,164 210,155 217,146 226,137 237,128 248,119 260,111 272,103 283,97 291,91 296,86 298,81 294,78 286,75 271,74 252,73 228,73 201,74 174,76 147,79 125,83 111,88 106,94 113,101 132,108 164,116 205,125 253,134 302,144 349,154 388,164 415,174 427,183 423,193 404,202 372,212 331,221 285,229 238,237 196,243 162,249 137,254 123,258 121,262 128,264 142,266 163,267 187,268 212,268 236,267 257,266 274,265 287,263 294,261 296,258 294,255 288,252 279,248 269,244 257,239 245,234 233,229 223,223 215,216 209,209 206,201 205,194 207,185 211,176 217,167 225,158 234,148 244,139 254,130 264,121 273,113 281,105 286,98 288,91 286,86 280,81 270,78 255,75 237,73 216,72 193,71 171,72 151,73 136,76 129,79 130,83 142,88 164,93 197,99 237,106 283,114 328,123 370,132 404,141 424,150 430,159 419,169 393,180 354,192 306,203 255,214 204,224 161,233 127,242 106,249 98,255 103,261 117,265 140,269 168,271 198,273 226,275 252,276 274,276 289,276 299,276 303,275 301,273 295,272 286,270 274,267 261,264 249,261 237,258 227,254 218,250 213,245 210,240 209,235 211,229 214,222 220,215 226,208 233,200 240,192 248,183 254,174 260,164 264,155 267,145 267,135 266,126 263,116 258,108 251,100 242,93 231,87 220,81 209,76 199,73 190,70 185,67 183,66 187,65 196,65 211,65 231,66 256,67 284,69 312,72 339,76 361,79 376,84 380,89 371,95 349,103 315,113 270,124 219,136 167,148 118,161 80,175 55,189 47,203 56,216 80,228 116,238 159,247 204,255 247,262 284,268 313,273 332,277 341,280 341,282 332,284 318,285 300,286 279,286 259,286 241,286 225,285 213,284 204,282 200,280 200,278 202,276 207,274 214,271 222,268 230,264 238,260 245,256 251,252 256,247 258,242 260,236 259,230 258,224 255,216 251,209 247,201 242,192 238,183 233,174 229,164 226,154 223,144 222,134 222,124 223,115 226,106 230,98 235,91 242,84 249,78 257,73 265,69 272,66 277,63 279,61 279,59 275,58 267,57 255,57 239,57 219,58 198,59 177,61 158,63 143,66 134,70 134,75 144,80 165,85 195,92 234,99 278,107 324,115 367,125 401,134 424,143 432,153 423,163 399,175 360,187 312,199 259,211 207,222 162,232 127,242 104,250 95,257 99,263 113,268 136,272 164,275 195,278 224,280 251,281 272,282 288,282 298,282 302,281 301,280 295,279 285,277 274,276 262,273 249,271 238,268 228,265 220,261 215,258 212,253 212,249 214,244 217,239 222,233 227,227 234,220 240,213 246,205 251,197 255,188 258,179 260,169 261,159 260,150 257,140 253,130 248,120 242,111 235,103 227,95 220,88 213,82 207,77 204,73 203,69 205,66 210,64 220,62 233,61 249,60 268,60 287,61 306,62 322,63 334,65 339,67 335,70 322,74 299,79 266,85 227,93 183,101 139,110 100,121 70,133 54,147 53,161 70,174 101,187 144,199 194,210 245,220 292,229 332,238 360,245 376,252 379,258 371,263 353,267 328,270 300,272 271,274 243,275 219,275 200,275 187,275 180,274 178,273 181,271 188,269 199,267 211,264 224,261 236,257 247,254 257,249 264,245 269,240 271,234 271,228 268,222 264,215 258,208 252,200 244,192 237,183 229,174 223,164 218,154 214,145 211,135 211,126 213,117 217,108 224,100 232,93 242,87 254,81 266,77 278,73 289,70 297,68 301,66 301,65 295,65 283,65 264,66 240,68 211,71 181,74 150,78 123,84 103,90 93,98 95,107 111,116 140,126 180,136 229,146 280,157 330,168 372,178 404,189 420,198 422,207 408,216 380,225 344,233 302,240 258,246 218,252 184,256 158,260 142,263 135,265 137,266 148,267 164,267 183,267 205,267 227,265 246,264 263,262 276,260 285,257 289,254 290,250 286,246 280,241 271,237 261,231 250,225 239,219 229,212 220,205 213,197 208,189 206,180 206,172 208,162 213,153 220,143 229,134 239,125 250,116 261,108 272,101 282,94 290,89 294,83 295,79 290,76 281,74 267,72 247,71 224,71 198,72 171,74 146,77 126,81 114,85 111,91 120,98 141,105 173,113 215,121 262,130 311,140 357,150 395,160 419,170 429,179 423,189 402,199 367,209 324,218 276,227 229,235 187,242 153,249 130,254 118,259 117,262 126,265 143,267 165,269 190,269 216,270 240,270 261,269 278,268 289,266 296,264 297,262 294,259 287,256 278,253 266,249 254,245 242,240 231,235 222,229 215,223 209,216 207,209 207,202 209,193 214,185 220,176 227,167 236,157 245,148 255,138 263,129 271,120 277,112 281,104 281,97 279,90 273,85 263,80 250,76 234,74 215,71 196,70 177,70 160,70 148,71 143,73 145,76 157,80 178,84 208,88 246,94 287,101 330,108 369,116 401,124 420,132 425,141 415,151 388,162 348,174 298,187 244,199 192,211 146,222 112,233 90,242 83,250 90,257 108,263 135,268 166,272 199,275 231,278 259,280 281,281 297,282 306,282 309,282 305,282 298,281 287,279 274,278 260,276 246,274 234,271 225,268 217,265 212,262 210,258 210,254 213,250 217,245 222,239 229,234 235,227 242,221 247,213 252,206 256,198 259,189 260,180 260,170 258,161 255,151 251,141 246,131 240,121 233,112 226,104 220,96 214,89 210,83 207,77 207,73 210,69 216,66 225,64 237,62 252,61 269,60 286,60 302,60 315,61 324,62 327,64 321,66 308,69 285,74 254,79 217,84 177,91 137,99 101,109 75,120 61,132 63,145 81,158 113,170 157,182 207,193 260,204 308,214 348,224 376,232 391,240 392,247 381,252 359,257 331,262 299,265 266,267 235,269 209,271 189,271 175,271 168,271 168,270 173,269 183,267 196,265 210,263 225,260 239,256 252,253 262,249 270,244 275,240 277,234 276,229 272,222 266,216 259,209 251,201 242,193 234,184 226,175 219,166 213,156 209,147 207,137 208,128 211,119 216,110 224,103 234,96 246,89 259,84 273,79 286,75 296,72 304,70 308,69 305,68 297,68 281,69 259,70 232,73 200,76 167,80 136,85 109,92 91,100 85,109 92,119 113,129 148,139 192,149 243,160 295,170 342,181 381,192 406,201 417,210 413,219 394,227 365,234 328,241 287,247 246,252 210,256 180,259 158,262 145,264 142,265 146,266 157,266 173,265 193,264 213,263 233,261 251,259 266,256 277,253 285,250 288,246 288,242 283,237 277,232 268,226 257,220 247,213 236,206 226,199 217,190 210,182 206,173 203,164 204,155 207,145 212,136 220,127 230,119 242,110 255,103 268,96 281,90 292,85 300,81 304,78 303,75 297,73 284,73 265,73 241,74 212,75 182,78 151,82 124,87 104,93 94,100 96,109 111,117 140,126 179,136 227,145 278,156 327,166 370,177 401,187 419,196 421,205 408,214 382,222 345,230 304,237 260,243 219,249 184,253 158,257 141,260 133,262 135,264 145,264 161,265 181,265 203,264 225,263 246,261 263,259 277,257 286,254 291,251 292,247 288,243 282,238 273,233 262,228 251,222 239,215 228,208 219,201 211,193 206,185 203,176 203,167 205,158 210,148 218,139 227,130 238,121 251,113 263,106 276,99 286,93 295,87 300,83 301,79 296,76 286,75 270,74 249,74 223,74 194,76 165,78 138,82 116,87 103,93 100,100 110,108 133,116 168,125 212,134 261,143 311,154 357,164 393,174 417,184 425,193 418,202 396,211 362,220 321,228 276,236 231,242 192,248 161,253 139,257 128,260 127,262 135,264 150,265 170,266 193,266 217,265 240,264 259,263 275,261 286,259 293,256 294,253 292,249 286,245 277,241 266,236 255,231 243,225 232,219 222,212 214,205 208,197 204,189 204,181 205,172 210,163 216,153 225,144 235,135 246,126 258,117 269,109 279,102 287,95 293,89 295,84 292,80 285,77 272,75 255,73 233,73 208,73 181,74 156,76 134,79 119,83 112,89 117,95 133,101 161,109 199,116 245,125 294,134 341,144 382,154 412,164 427,173 427,183 412,192 382,202 341,212 294,222 246,230 201,238 163,245 135,251 119,256 114,260 120,263 134,266 155,268 180,269 206,270 232,270 255,269 273,269 287,267 295,266 298,264 296,261 291,258 282,255 271,251 259,247 247,243 235,238 225,233 217,227 211,220 207,214 206,206 208,199 212,190 217,182 225,173 233,163 242,154 251,144 260,135 268,126 275,117 279,109 281,101 280,94 275,88 267,83 255,79 240,75 223,73 204,71 185,70 168,70 154,70 146,72 145,74 153,77 171,81 197,85 232,90 272,96 314,103 354,111 389,118 413,127 424,135 420,144 399,155 364,167 317,179 264,192 210,204 161,216 121,227 95,237 82,246 84,254 99,260 123,266 153,270 187,274 220,277 250,279 275,281 293,282 305,283 309,283 308,283 302,282 291,281 279,280 265,278 251,276 239,274 228,271 219,268 214,265 210,262 210,258 212,254 215,249 220,244 226,239 233,233 239,227 245,220 251,213 255,205 258,197 259,188 260,179 258,169 256,159 252,149 248,139 242,130 236,120 229,111 223,103 218,95 213,88 210,82 209,77 211,72 215,68 223,65 233,63 246,61 261,60 277,60 292,59 306,60 316,60 321,62 319,63 309,66 291,69 265,73 232,78 194,84 155,90 119,98 89,108 70,119 65,131 76,144 102,156 141,168 189,179 241,190 292,201 337,211 372,221 393,229 400,237 394,244 375,250 348,255 315,259 280,263 246,265 216,267 192,269 175,270 165,270 162,269 165,269 174,267 187,266 202,264 218,261 234,259 248,255 260,252 270,248 276,243 279,239 279,233 276,227 271,221" fill="none" stroke="#1565c0" stroke-width="0.8" stroke-linejoin="round"></polyline></svg><figcaption style="color: #546e7a; font-size: 0.9em; margin-top: 8px;">Πλάγια όψη (άξονες \(x\) και \(z\)) μιας λύσης που υπολογίστηκε αριθμητικά με \(a=0{,}95\), \(b=0{,}7\), \(c=0{,}6\), \(d=3{,}5\), \(e=0{,}25\), \(f=0{,}1\).</figcaption></figure>
```
Evidence: The image link is dead (HTTP 404). Replaced by an SVG computed from the equations of the article (Runge–Kutta, step 0.01, 13,000 steps, script ar5C_svg.py). Parameters: https://www.dynamicmath.xyz/strange-attractors/ : «a = 0.95, b = 0.7, c = 0.6, d = 3.5, e = 0.25, f = 0.1».

OLD:
```
Ο ελκυστής αυτός προτάθηκε από τον 
```
NEW:
```
Ο ελκυστής αυτός είναι γνωστός με το όνομα του 
```
Evidence: The name and year were invented («Hiroshi Aizawa (1990)»). WebSearch (researchgate.net/publication/348937729, Modeling Dynamical Systems for 3D Printing): «usually credited to Yoji Aizawa, but … it cannot be found within his published work, and was in fact developed by Langford [Lan84]». dynamicmath.xyz cites Y. Aizawa (1982) and «Langford, W. F. (1984). Numerical studies of torus bifurcations».

OLD:
```
>Hiroshi Aizawa (1990)<
```
NEW:
```
>Yoji Aizawa<
```
Evidence: Same.

OLD:
```
 και ανήκει στην ίδια οικογένεια με τους διάσημους 
```
NEW:
```
, αλλά οι εξισώσεις του αποδίδονται στον William F. Langford (1984). Μοιάζει στη συμπεριφορά με τους διάσημους 
```
Evidence: Same; «ανήκει στην ίδια οικογένεια» is not literally true (different equations).

OLD:
```
>Lorenz<
```
NEW:
```
>ελκυστές Lorenz<
```
Evidence: Greek wording.

OLD:
```
>Rössler attractors<
```
NEW:
```
>Rössler<
```
Evidence: Greek wording.

OLD:
```
τη «υπογραφή»
```
NEW:
```
την «υπογραφή»
```
Evidence: Typo.

OLD:
```
χαοτικού ελκυστήρα
```
NEW:
```
χαοτικού ελκυστή
```
Evidence: Same term in the whole text. Chaos checked: ar5C_calc.py output: largest Lyapunov exponent about +0.094 for these parameters.

OLD:
```
Μικρές αλλαγές στις αρχικές συνθήκες οδηγούν σε τελείως διαφορετικές τροχιές, χωρίς ποτέ να ξεφεύγουν
```
NEW:
```
Μικρές αλλαγές στις αρχικές συνθήκες οδηγούν με τον χρόνο σε τελείως διαφορετικές τροχιές, που όμως δεν ξεφεύγουν
```
Evidence: Syntax and precision.

OLD:
```
>πάντα στο τέλος θα καταλήγει στο ίδιο σημείο<
```
NEW:
```
>λόγω της τριβής θα καταλήγει στο τέλος στο ίδιο σημείο<
```
Evidence: Without friction there is no attractor; needed for the example.

OLD:
```
πάνω σε μια επιφάνεια. Όσο
```
NEW:
```
μέσα σε μια λεκάνη. Όσο
```
Evidence: On a general surface there may be several low points; a bowl has one.

OLD:
```
στο χαμηλότερο σημείο της επιφάνειας
```
NEW:
```
στον πάτο
```
Evidence: Agreement.

## 54 — Lorenz 1961
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgM_ncl7QXTf2qJCqCcmMDQzX-zswYbJzBH9tqki3kLYeuxuBOlp1tgXjmyXuhZFURTXekG3-uUG4A1AMheKS5qwTwEtb4_Cm_sz4lXvlRx6lxh17K26elgNVcrhCvJ6EXeJQxyMvw-CD9DhlhtanHJ3jOI9uFKJ1kG5xLRNCNWVCGuNg1GqMPpweqFqm0/s1280/image.jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img alt="Color portrait of elderly scientist Edward Lorenz (smiling, gray hair, dark suit) on the left, next to a colorful multi-hued (blue-purple to green-orange) Lorenz butterfly attractor diagram on the right, both on clean backgrounds, side-by-side layout." border="0" data-original-height="720" data-original-width="1280" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgM_ncl7QXTf2qJCqCcmMDQzX-zswYbJzBH9tqki3kLYeuxuBOlp1tgXjmyXuhZFURTXekG3-uUG4A1AMheKS5qwTwEtb4_Cm_sz4lXvlRx6lxh17K26elgNVcrhCvJ6EXeJQxyMvw-CD9DhlhtanHJ3jOI9uFKJ1kG5xLRNCNWVCGuNg1GqMPpweqFqm0/s1600/image.jpg" /></a></div>
```
NEW:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiH2y_Lq4j4q4MwF2r4aK176ladmXg7OyMFWe8GaMmnekudZm-ksGTPhpCA42rjKpXXH6AbxE6AwZ6NVumi7Tf30kMceYO48J8yCmoUEvGzROG8_-6sNYMvlizpqBTTY7LRWjqoyl-YES8yMcTD_xzbeC9KCQURtM1x8GBFQt845IVDx28nqSFDQb3Y3Mk/s623/1_ig6VrJF597HrjimMu46HoA.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:623px;max-width:100%;" border="0" data-original-height="432" data-original-width="623" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiH2y_Lq4j4q4MwF2r4aK176ladmXg7OyMFWe8GaMmnekudZm-ksGTPhpCA42rjKpXXH6AbxE6AwZ6NVumi7Tf30kMceYO48J8yCmoUEvGzROG8_-6sNYMvlizpqBTTY7LRWjqoyl-YES8yMcTD_xzbeC9KCQURtM1x8GBFQt845IVDx28nqSFDQb3Y3Mk/s1600/1_ig6VrJF597HrjimMu46HoA.webp" alt="Ο ελκυστής Lorenz: μια τροχιά που σχηματίζει δύο λοβούς σαν φτερά πεταλούδας"/></a></div>
```
Evidence: The portrait is an AI-altered version of a photograph of Lorenz: same pose and jacket as Lorenz_Edward_2.jpeg at https://mathshistory.st-andrews.ac.uk/Biographies/Lorenz_Edward/pictdisplay/ , but the tie is missing, a shirt button was invented and the skin is synthetic. Replaced by the clean picture of the attractor from the duplicate ar5#52.

OLD:
```
☕ Ένας καφές που άλλαξε την επιστήμη
```
NEW:
```
Ο υπολογισμός που δεν βγήκε ίδιος δύο φορές
```
Evidence: The text says nothing about a coffee; hype.

OLD:
```
έτρεχε προσομοιώσεις καιρού σε έναν παλιό υπολογιστή.
```
NEW:
```
έτρεχε προσομοιώσεις καιρού με 12 μεταβλητές σε έναν υπολογιστή Royal McBee LGP-30.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Edward_Norton_Lorenz&action=raw : «In 1961, Lorenz … was using a simple digital computer, a Royal McBee LGP-30, to simulate weather patterns by modeling 12 variables».

OLD:
```
Όταν επανέλαβε έναν υπολογισμό που είχε ήδη κάνει, πήρε
```
NEW:
```
Όταν επανέλαβε ένα μέρος ενός υπολογισμού, ξεκινώντας από τη μέση, πήρε
```
Evidence: Same: «to save time, he started the simulation in the middle of its course».

OLD:
```
(είχε στρογγυλοποιήσει το 0,506127 σε 0,506, νομίζοντας ότι η διαφορά ήταν αμελητέα). Αυτή η ελάχιστη διαφορά, στο έκτο δεκαδικό ψηφίο, παρήγαγε
```
NEW:
```
(πληκτρολόγησε το 0,506 που είχε τυπωθεί στο χαρτί, αντί για το 0,506127 που είχε ο υπολογιστής στη μνήμη του). Αυτή η διαφορά, μικρότερη από δύο δεκάκις χιλιοστά, παρήγαγε
```
Evidence: 0.506127 − 0.506 = 0.000127: the difference is in the fourth decimal, not in the sixth; the printout was already rounded (same Wikipedia page: «entering a printout of the data … The culprit was a rounded decimal»).

OLD:
```
χωρίς τυχαιότητα).</p>
```
NEW:
```
χωρίς τυχαιότητα).</p><figure style="margin: 18px auto; max-width: 600px; text-align: center;"><svg aria-label="Δύο καμπύλες του x ως προς τον χρόνο που ξεκινούν από 0,506127 και 0,506: στην αρχή συμπίπτουν και αργότερα χωρίζουν τελείως." role="img" style="display: block; height: auto; max-width: 100%; width: 100%;" viewBox="0 0 480 312" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="480" height="312" fill="#ffffff"></rect><line x1="44" y1="130" x2="472" y2="130" stroke="#cfd8dc" stroke-width="1"></line><line x1="44" y1="20" x2="44" y2="240" stroke="#90a4ae" stroke-width="1.5"></line><line x1="44" y1="240" x2="44" y2="246" stroke="#90a4ae" stroke-width="1.5"></line><text x="44" y="262" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">0</text><line x1="186" y1="240" x2="186" y2="246" stroke="#90a4ae" stroke-width="1.5"></line><text x="186" y="262" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">10</text><line x1="328" y1="240" x2="328" y2="246" stroke="#90a4ae" stroke-width="1.5"></line><text x="328" y="262" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">20</text><line x1="470" y1="240" x2="470" y2="246" stroke="#90a4ae" stroke-width="1.5"></line><text x="470" y="262" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">30</text><line x1="44" y1="240" x2="472" y2="240" stroke="#90a4ae" stroke-width="1.5"></line><polyline points="44,127.5 44.9,125.2 45.7,120.4 46.6,110.9 47.4,92.6 48.3,62.1 49.1,33.7 50,48 50.8,94.2 51.7,130 52.5,149.1 53.4,158.8 54.2,164.7 55.1,169.6 55.9,174 56.8,177.5 57.6,178.7 58.5,177.2 59.3,173.6 60.2,169.7 61,166.7 61.9,165.7 62.7,166.7 63.6,169.4 64.4,173.3 65.3,177 66.2,179.1 67,178.4 67.9,175.2 68.7,170.8 69.6,167.2 70.4,165.4 71.3,165.7 72.1,168 73,171.8 73.8,176 74.7,179 75.5,179.4 76.4,176.8 77.2,172.3 78.1,168 78.9,165.3 79.8,164.8 80.6,166.6 81.5,170.1 82.3,174.6 83.2,178.5 84,180.1 84.9,178.4 85.7,174.1 86.6,169.2 87.5,165.6 88.3,164.2 89.2,165.2 90,168.4 90.9,172.9 91.7,177.5 92.6,180.4 93.4,179.9 94.3,176.1 95.1,170.9 96,166.4 96.8,163.9 97.7,164 98.5,166.5 99.4,170.9 100.2,176 101.1,180 101.9,181 102.8,178.2 103.6,172.9 104.5,167.6 105.3,164 106.2,163.1 107,164.8 107.9,168.6 108.8,173.9 109.6,179 110.5,181.7 111.3,180.2 112.2,175.3 113,169.3 113.9,164.7 114.7,162.5 115.6,163.1 116.4,166.3 117.3,171.5 118.1,177.3 119,181.5 119.8,182 120.7,178.1 121.5,171.8 122.4,165.9 123.2,162.4 124.1,161.8 124.9,164 125.8,168.7 126.6,174.7 127.5,180.4 128.3,183 129.2,180.8 130.1,174.8 130.9,168 131.8,163 132.6,160.9 133.5,161.9 134.3,165.7 135.2,171.6 136,178.2 136.9,183 137.7,183.2 138.6,178.3 139.4,171 140.3,164.4 141.1,160.7 142,160.2 142.8,162.8 143.7,168 144.5,174.9 145.4,181.5 146.2,184.6 147.1,182 147.9,174.9 148.8,167 149.6,161.4 150.5,159.1 151.4,160.1 152.2,164.2 153.1,170.7 153.9,178.4 154.8,184.3 155.6,185.1 156.5,179.6 157.3,171 158.2,163.4 159,158.9 159.9,158.1 160.7,160.5 161.6,166 162.4,173.7 163.3,181.7 164.1,186.4 165,184.4 165.8,176.6 166.7,167.2 167.5,160.2 168.4,156.9 169.2,157.4 170.1,161.2 170.9,167.9 171.8,176.7 172.7,184.7 173.5,187.8 174.4,183 175.2,173.3 176.1,163.6 176.9,157.4 177.8,155.3 178.6,156.8 179.5,161.7 180.3,169.6 181.2,179.3 182,187.3 182.9,188.6 183.7,181.4 184.6,170.2 185.4,160.5 186.3,155 187.1,153.6 188,156 188.8,161.8 189.7,170.7 190.5,181.3 191.4,189.4 192.2,189.5 193.1,180.4 194,167.9 194.8,157.9 195.7,152.7 196.5,151.7 197.4,154.5 198.2,160.7 199.1,170.3 199.9,181.9 200.8,191.1 201.6,191.2 202.5,180.9 203.3,166.9 204.2,156.1 205,150.4 205.9,149.2 206.7,151.7 207.6,157.6 208.4,167.3 209.3,179.9 210.1,191.6 211,194.4 211.8,184.6 212.7,168.8 213.5,155.8 214.4,148.4 215.3,145.9 216.1,147.2 217,151.8 217.8,160 218.7,172.3 219.5,187.2 220.4,197.5 221.2,193.7 222.1,177.4 222.9,160 223.8,148.3 224.6,142.7 225.5,141.3 226.3,143 227.2,147.6 228,155.6 228.9,168.4 229.7,185.4 230.6,200.4 231.4,199.9 232.3,181.7 233.1,160 234,145.1 234.8,137.3 235.7,134.1 236.6,133.3 237.4,133.8 238.3,135.4 239.1,138.5 240,144 240.8,153.7 241.7,169.9 242.5,193.1 243.4,212.2 244.2,204.4 245.1,174 245.9,146.3 246.8,129.9 247.6,121.3 248.5,115.6 249.3,109.7 250.2,101.5 251,89.8 251.9,75.4 252.7,64.2 253.6,65.4 254.4,79.8 255.3,97.1 256.1,109.4 257,115.7 257.9,117.4 258.7,115.8 259.6,111.2 260.4,103.1 261.3,90.4 262.1,73.9 263,60.3 263.8,61.9 264.7,79.7 265.5,100.1 266.4,114.1 267.2,121.2 268.1,123.8 268.9,123.9 269.8,122.2 270.6,118.5 271.5,111.9 272.3,100.8 273.2,83.5 274,62.1 274.9,50.8 275.7,65.1 276.6,93.1 277.4,115.3 278.3,127.8 279.2,134.3 280,138.5 280.9,142.7 281.7,148.9 282.6,158.6 283.4,173.2 284.3,191.3 285.1,203.3 286,196.2 286.8,174.3 287.7,153.6 288.5,140.9 289.4,134.7 290.2,132.1 291.1,131.2 291.9,131.2 292.8,131.6 293.6,132.5 294.5,134.1 295.3,137.2 296.2,142.7 297,152.9 297.9,170.6 298.7,196.8 299.6,217.8 300.5,205.3 301.3,169 302.2,139.2 303,122.5 303.9,113.4 304.7,106.8 305.6,99.6 306.4,90.3 307.3,79.7 308.1,71.3 309,70.5 309.8,78.9 310.7,91.2 311.5,101.2 312.4,106.8 313.2,107.9 314.1,105.4 314.9,99.4 315.8,90.1 316.6,78.6 317.5,69.4 318.3,68.9 319.2,78.7 320,92.4 320.9,103.2 321.8,109 322.6,110.3 323.5,107.9 324.3,102 325.2,92.5 326,80.1 326.9,68.7 327.7,66 328.6,75.7 329.4,91.1 330.3,103.9 331.1,111.1 332,113.4 332.8,112 333.7,107.3 334.5,98.8 335.4,86.4 336.2,72 337.1,62.8 337.9,67.7 338.8,84 339.6,100.7 340.5,111.7 341.3,116.7 342.2,117.6 343.1,115.4 343.9,110.2 344.8,101.2 345.6,87.6 346.5,70.7 347.3,58.8 348.2,64.1 349,83.8 349.9,103.6 350.7,116.2 351.6,122.4 352.4,124.5 353.3,124.4 354.1,122.7 355,119.1 355.8,112.7 356.7,101.7 357.5,84.4 358.4,62.5 359.2,49.9 360.1,63.7 360.9,92.3 361.8,115.4 362.6,128.6 363.5,135.4 364.4,139.9 365.2,144.6 366.1,151.5 366.9,162 367.8,177.2 368.6,194.2 369.5,202.2 370.3,191.2 371.2,169.6 372,151.4 372.9,140.8 373.7,136 374.6,134.5 375.4,134.8 376.3,136.5 377.1,139.9 378,146 378.8,156.5 379.7,173.5 380.5,196.2 381.4,211.3 382.2,199.3 383.1,169.7 383.9,144.9 384.8,130.6 385.7,123.1 386.5,118.1 387.4,112.8 388.2,105.2 389.1,93.8 389.9,78.5 390.8,63.9 391.6,60.9 392.5,74.7 393.3,94.6 394.2,109.8 395,118.2 395.9,121.4 396.7,121.5 397.6,119.3 398.4,114.7 399.3,106.6 400.1,93.4 401,74.8 401.8,57.2 402.7,56.4 403.5,76.9 404.4,101.5 405.2,118.3 406.1,127.1 407,131.4 407.8,134 408.7,136.5 409.5,140.1 410.4,146 411.2,156.1 412.1,172.2 412.9,193.8 413.8,209.4 414.6,200.3 415.5,172.6 416.3,148 417.2,133.4 418,125.8 418.9,121.2 419.7,116.8 420.6,110.6 421.4,101.1 422.3,86.8 423.1,69.3 424,57.8 424.8,64.4 425.7,85.2 426.5,105.3 427.4,117.7 428.3,123.8 429.1,126 430,126.3 430.8,125.2 431.7,122.9 432.5,118.7 433.4,111.2 434.2,98.4 435.1,78.3 435.9,55.2 436.8,48.5 437.6,70.9 438.5,101.7 439.3,122.9 440.2,134.4 441,140.8 441.9,146.1 442.7,152.7 443.6,162.4 444.4,175.8 445.3,190.6 446.1,198.2 447,190.6 447.8,172.8 448.7,156.4 449.6,146.3 450.4,141.8 451.3,141.3 452.1,143.6 453,148.9 453.8,157.9 454.7,171.7 455.5,189.3 456.4,202.2 457.2,197.3 458.1,176.7 458.9,155.9 459.8,142.6 460.6,136.1 461.5,133.5 462.3,132.9 463.2,133.4 464,135 464.9,138 465.7,143.3 466.6,152.6 467.4,168.5 468.3,191.8 469.1,212.3 470,206.3" fill="none" stroke="#1565c0" stroke-width="1.8" stroke-linejoin="round"></polyline><polyline points="44,127.5 44.9,125.2 45.7,120.4 46.6,110.9 47.4,92.6 48.3,62.1 49.1,33.7 50,48 50.8,94.2 51.7,130 52.5,149.1 53.4,158.8 54.2,164.7 55.1,169.6 55.9,174 56.8,177.5 57.6,178.7 58.5,177.2 59.3,173.6 60.2,169.7 61,166.7 61.9,165.7 62.7,166.7 63.6,169.4 64.4,173.3 65.3,177 66.2,179.1 67,178.4 67.9,175.2 68.7,170.8 69.6,167.2 70.4,165.4 71.3,165.7 72.1,168 73,171.8 73.8,176 74.7,179 75.5,179.4 76.4,176.8 77.2,172.3 78.1,168 78.9,165.3 79.8,164.8 80.6,166.6 81.5,170.1 82.3,174.6 83.2,178.5 84,180.1 84.9,178.4 85.7,174.1 86.6,169.2 87.5,165.6 88.3,164.2 89.2,165.2 90,168.4 90.9,172.9 91.7,177.5 92.6,180.4 93.4,179.9 94.3,176.1 95.1,170.9 96,166.4 96.8,163.9 97.7,164 98.5,166.5 99.4,170.9 100.2,176 101.1,180 101.9,181 102.8,178.2 103.6,172.9 104.5,167.6 105.3,164 106.2,163.1 107,164.8 107.9,168.6 108.8,173.9 109.6,179 110.5,181.7 111.3,180.2 112.2,175.3 113,169.3 113.9,164.7 114.7,162.5 115.6,163.1 116.4,166.3 117.3,171.5 118.1,177.3 119,181.5 119.8,182 120.7,178.1 121.5,171.8 122.4,165.9 123.2,162.4 124.1,161.8 124.9,164 125.8,168.7 126.6,174.7 127.5,180.4 128.3,183 129.2,180.8 130.1,174.8 130.9,168 131.8,163 132.6,160.9 133.5,161.9 134.3,165.7 135.2,171.6 136,178.2 136.9,183 137.7,183.2 138.6,178.3 139.4,171 140.3,164.4 141.1,160.7 142,160.2 142.8,162.8 143.7,168 144.5,174.9 145.4,181.5 146.2,184.6 147.1,182 147.9,174.9 148.8,167 149.6,161.4 150.5,159.1 151.4,160.1 152.2,164.2 153.1,170.7 153.9,178.4 154.8,184.3 155.6,185.1 156.5,179.6 157.3,171 158.2,163.4 159,158.9 159.9,158.1 160.7,160.5 161.6,166 162.4,173.7 163.3,181.7 164.1,186.4 165,184.4 165.8,176.6 166.7,167.2 167.5,160.2 168.4,156.9 169.2,157.4 170.1,161.2 170.9,167.9 171.8,176.7 172.7,184.7 173.5,187.8 174.4,183 175.2,173.3 176.1,163.6 176.9,157.4 177.8,155.3 178.6,156.8 179.5,161.7 180.3,169.6 181.2,179.3 182,187.3 182.9,188.6 183.7,181.4 184.6,170.2 185.4,160.5 186.3,155 187.1,153.6 188,156 188.8,161.8 189.7,170.7 190.5,181.3 191.4,189.4 192.2,189.5 193.1,180.4 194,167.9 194.8,157.9 195.7,152.7 196.5,151.7 197.4,154.5 198.2,160.7 199.1,170.3 199.9,181.9 200.8,191.1 201.6,191.2 202.5,180.9 203.3,166.9 204.2,156.1 205,150.4 205.9,149.2 206.7,151.7 207.6,157.6 208.4,167.3 209.3,179.9 210.1,191.6 211,194.4 211.8,184.6 212.7,168.8 213.5,155.8 214.4,148.4 215.3,145.9 216.1,147.2 217,151.8 217.8,160 218.7,172.3 219.5,187.2 220.4,197.5 221.2,193.7 222.1,177.4 222.9,160 223.8,148.3 224.6,142.7 225.5,141.3 226.3,143 227.2,147.6 228,155.6 228.9,168.4 229.7,185.4 230.6,200.4 231.4,199.9 232.3,181.7 233.1,160 234,145.1 234.8,137.3 235.7,134.1 236.6,133.3 237.4,133.8 238.3,135.4 239.1,138.5 240,144 240.8,153.7 241.7,169.9 242.5,193.1 243.4,212.2 244.2,204.4 245.1,173.9 245.9,146.3 246.8,129.9 247.6,121.3 248.5,115.6 249.3,109.7 250.2,101.5 251,89.8 251.9,75.4 252.7,64.2 253.6,65.4 254.4,79.8 255.3,97.1 256.1,109.4 257,115.7 257.9,117.4 258.7,115.8 259.6,111.2 260.4,103.1 261.3,90.4 262.1,73.9 263,60.3 263.8,61.9 264.7,79.7 265.5,100.1 266.4,114.1 267.2,121.2 268.1,123.8 268.9,123.9 269.8,122.2 270.6,118.5 271.5,112 272.3,100.9 273.2,83.5 274,62.1 274.9,50.8 275.7,65 276.6,93 277.4,115.2 278.3,127.8 279.2,134.3 280,138.5 280.9,142.8 281.7,148.9 282.6,158.6 283.4,173.2 284.3,191.3 285.1,203.3 286,196.2 286.8,174.3 287.7,153.6 288.5,140.9 289.4,134.7 290.2,132.1 291.1,131.3 291.9,131.2 292.8,131.7 293.6,132.6 294.5,134.4 295.3,137.6 296.2,143.5 297,154.3 297.9,172.9 298.7,199.5 299.6,218.1 300.5,202.2 301.3,165.6 302.2,137.3 303,121.6 303.9,113 304.7,106.4 305.6,99 306.4,89.6 307.3,78.8 308.1,70.7 309,70.7 309.8,79.8 310.7,92.2 311.5,102 312.4,107.3 313.2,108.2 314.1,105.4 314.9,99.1 315.8,89.5 316.6,77.9 317.5,68.9 318.3,69 319.2,79.4 320,93.2 320.9,103.9 321.8,109.5 322.6,110.7 323.5,108.1 324.3,102.1 325.2,92.4 326,79.7 326.9,68.2 327.7,65.8 328.6,75.9 329.4,91.6 330.3,104.4 331.1,111.6 332,113.9 332.8,112.5 333.7,107.8 334.5,99.4 335.4,87 336.2,72.2 337.1,62.5 337.9,66.9 338.8,83.5 339.6,100.6 340.5,111.9 341.3,117.3 342.2,118.4 343.1,116.5 343.9,111.7 344.8,103.3 345.6,90.1 346.5,73 347.3,59.1 348.2,61.4 349,80.5 349.9,101.5 350.7,115.6 351.6,122.8 352.4,125.6 353.3,126.1 354.1,125.3 355,123.1 355.8,119.1 356.7,112.1 357.5,99.9 358.4,80.7 359.2,57.5 360.1,48.1 360.9,67.8 361.8,98.6 362.6,120.9 363.5,133.1 364.4,139.8 365.2,144.9 366.1,151.2 366.9,160.3 367.8,173.3 368.6,188.5 369.5,198.3 370.3,193.3 371.2,176 372,158.4 372.9,147 373.7,141.6 374.6,140.4 375.4,142.1 376.3,146.4 377.1,154.2 378,166.6 378.8,183.9 379.7,200.2 380.5,201.8 381.4,184 382.2,161.2 383.1,145.1 383.9,136.5 384.8,132.7 385.7,131.3 386.5,130.8 387.4,130.9 388.2,131.4 389.1,132.2 389.9,133.8 390.8,136.7 391.6,142.1 392.5,151.9 393.3,169.4 394.2,196 395,218.4 395.9,207.2 396.7,170 397.6,139 398.4,121.6 399.3,112.2 400.1,105.4 401,98.2 401.8,89.3 402.7,79.4 403.5,72.1 404.4,72.1 405.2,80.2 406.1,91.5 407,100.5 407.8,105.4 408.7,106.1 409.5,103.2 410.4,96.9 411.2,87.6 412.1,77.2 412.9,70 413.8,71.6 414.6,81.6 415.5,93.9 416.3,103.1 417.2,107.6 418,107.9 418.9,104.6 419.7,97.8 420.6,87.8 421.4,76.2 422.3,68.2 423.1,70.1 424,81.6 424.8,95.2 425.7,105.1 426.5,109.9 427.4,110.4 428.3,107.3 429.1,100.7 430,90.4 430.8,77.6 431.7,67.1 432.5,66.7 433.4,78.4 434.2,94 435.1,105.9 435.9,112.2 436.8,113.8 437.6,111.9 438.5,106.6 439.3,97.5 440.2,84.4 441,69.9 441.9,62.2 442.7,69.3 443.6,86.7 444.4,103 445.3,113.1 446.1,117.6 447,118.1 447.8,115.7 448.7,110.3 449.6,101 450.4,87 451.3,69.7 452.1,58.1 453,64.3 453.8,84.9 454.7,104.8 455.5,117.3 456.4,123.4 457.2,125.6 458.1,125.8 458.9,124.5 459.8,121.8 460.6,117 461.5,108.5 462.3,94.1 463.2,72.8 464,51.8 464.9,52.1 465.7,78.4 466.6,107.1 467.4,125.4 468.3,135.1 469.1,140.8 470,145.9" fill="none" stroke="#ef6c00" stroke-width="1.8" stroke-linejoin="round" stroke-dasharray="6 3"></polyline><text x="36" y="34" font-family="Arial, sans-serif" font-size="16" text-anchor="end" fill="#37474f">x</text><text x="258" y="282" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">χρόνος t</text><line x1="70" y1="296" x2="100" y2="296" stroke="#1565c0" stroke-width="3"></line><text x="106" y="301" font-family="Arial, sans-serif" font-size="15" text-anchor="start" fill="#37474f">αρχή 0,506127</text><line x1="270" y1="296" x2="300" y2="296" stroke="#ef6c00" stroke-width="3" stroke-dasharray="6 3"></line><text x="306" y="301" font-family="Arial, sans-serif" font-size="15" text-anchor="start" fill="#37474f">αρχή 0,506</text></svg><figcaption style="color: #546e7a; font-size: 0.9em; margin-top: 8px;">Αριθμητική λύση των τριών εξισώσεων του Lorenz (σ = 10, ρ = 28, β = 8/3) με αρχικές τιμές \(x=0{,}506127\) και \(x=0{,}506\) (\(y=z=1\) και στις δύο). Οι δύο καμπύλες σχεδόν συμπίπτουν ως \(t\approx 22\) και μετά ακολουθούν διαφορετική πορεία.</figcaption></figure>
```
Evidence: Exact figure instead of the removed picture: Runge–Kutta, step 0.005 (ar5C_svg.py); printed «first |dx|>1 at t= 21.93». Drawn with the three-variable Lorenz system, not with the 12-variable model of 1961; the caption says so.

OLD:
```
πέρασε σχεδόν απαρατήρητο για μια δεκαετία — αναφέρθηκε μόλις τρεις φορές από ερευνητές εκτός μετεωρολογίας μέσα στα επόμενα δέκα χρόνια.
```
NEW:
```
πέρασε σχεδόν απαρατήρητο έξω από τη μετεωρολογία: στα επόμενα δέκα χρόνια αναφέρθηκε εκεί μόλις τρεις φορές.
```
Evidence: Science News, https://www.sciencenews.org/article/born-half-century-ago-chaos-theory-languished-years : «referenced only three times in the following 10 years outside of the island of meteorology» (WebSearch excerpt).

OLD:
```
— έναν τίτλο που, σύμφωνα με τις πηγές, πρότεινε ο συνάδελφός του Philip Merilees.</p>
```
NEW:
```
— έναν τίτλο που, όπως έλεγε ο ίδιος, σκέφτηκε ο Philip Merilees, όταν ο Lorenz δεν είχε στείλει δικό του.</p>
<p>Ο τίτλος είναι ερώτηση, όχι ισχυρισμός: δεν σημαίνει ότι μια συγκεκριμένη πεταλούδα «προκαλεί» έναν συγκεκριμένο ανεμοστρόβιλο, αλλά ότι μια απειροελάχιστη διαταραχή μπορεί να αλλάξει τη μελλοντική εξέλιξη ενός χαοτικού συστήματος.</p>
```
Evidence: https://en.wikipedia.org/w/index.php?title=Butterfly_effect&action=raw : «According to Lorenz, when he failed to provide a title for a talk … in 1972, Philip Merilees concocted …». The second paragraph is moved from the duplicate ar5#53.

OLD:
```
🔄 Μια στροφή καριέρας
```
NEW:
```
Τι άλλαξε στην πρόγνωση του καιρού
```
Evidence: The «career change» is not supported: he spent «the entirety of his scientific career» at MIT, head of the Department of Meteorology 1977–81.

OLD:
```
<p>Μετά από αυτή την ανακάλυψη, ο Lorenz στράφηκε όλο και περισσότερο προς τα μαθηματικά, μεταφέροντας μεγάλο μέρος της έρευνάς του από τη μετεωρολογία στη μαθηματική θεωρία των δυναμικών συστημάτων — ένα πεδίο που σήμερα θεωρείται θεμέλιο της σύγχρονης <strong>Θεωρίας του Χάους</strong>, με εφαρμογές που εκτείνονται πολύ πέρα από τον καιρό: στη βιολογία, την αστρονομία, ακόμη και την ιατρική.</p>
```
NEW:
```
<p>Αν οι μικρές αβεβαιότητες μεγαλώνουν με αυτόν τον τρόπο, η λεπτομερής πρόγνωση του καιρού έχει όρια: πέρα από δύο ή τρεις εβδομάδες δεν μπορεί, απ’ ό,τι φαίνεται, να είναι αξιόπιστη. Γι’ αυτό οι μετεωρολόγοι τρέχουν σήμερα πολλές προσομοιώσεις με ελαφρώς διαφορετική αρχή και συγκρίνουν τα αποτελέσματα. Οι ιδέες του Lorenz επηρέασαν από τη δεκαετία του 1970 πολλά ακόμη πεδία, από τη βιολογία ως τη φυσική, και ο ίδιος τιμήθηκε το 1991 με το Βραβείο Κιότο.</p>
```
Evidence: https://en.wikipedia.org/w/index.php?title=Edward_Norton_Lorenz&action=raw : «it may be fundamentally impossible to predict weather beyond two or three weeks with a reasonable degree of accuracy»; «many simulations starting from slightly different conditions, called ensemble forecasting»; «from biology to geology to physics»; «Kyoto Prize … in 1991».

## 55 — Mound Springs
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgQUGWIDLB3gD5Q4Du9EPpRxadl7igAhI4OcZR8u8XDl_VppZI473E1UNUWnk46yfJrO2I4k8v_4yntpCKayQsmuYdzP1FLrTdrqKIMNtmN0AERYrNZLLSoDgdtTlJ5LYXJJQtex5UAmLAI3_Nq3j1eUeOgJEKmuCKBoJtuhALY8DUO0fQxBCxGfOCyZQQ/s1536/ba713898-bea9-49c9-86a9-666012d41ed3.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:460px;max-width:100%;" alt="Ψηφιακή απεικόνιση μαθηματικού μοντέλου ροής υπόγειου νερού στις ερήμους της Αυστραλίας." border="0" data-original-height="1024" data-original-width="1536" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgQUGWIDLB3gD5Q4Du9EPpRxadl7igAhI4OcZR8u8XDl_VppZI473E1UNUWnk46yfJrO2I4k8v_4yntpCKayQsmuYdzP1FLrTdrqKIMNtmN0AERYrNZLLSoDgdtTlJ5LYXJJQtex5UAmLAI3_Nq3j1eUeOgJEKmuCKBoJtuhALY8DUO0fQxBCxGfOCyZQQ/s1600/ba713898-bea9-49c9-86a9-666012d41ed3.png" /></a></div>
```
NEW:
```
<figure style="margin: 18px auto; max-width: 560px; text-align: center;"><svg aria-label="Σχηματική τομή του εδάφους: νερό υπό πίεση κάτω από στεγανό πέτρωμα ανεβαίνει στην επιφάνεια από μια φυσική πηγή αριστερά και από μια γεώτρηση δεξιά." role="img" style="display: block; height: auto; max-width: 100%; width: 100%;" viewBox="0 0 480 300" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="480" height="300" fill="#ffffff"></rect><rect x="0" y="0" width="480" height="70" fill="#e3f2fd"></rect><rect x="0" y="70" width="480" height="75" fill="#d7a86e"></rect><rect x="0" y="145" width="480" height="60" fill="#8d9aa3"></rect><rect x="0" y="205" width="480" height="65" fill="#64b5f6"></rect><rect x="0" y="270" width="480" height="30" fill="#6d4c41"></rect><polygon points="70,70 100,52 124,52 154,70" fill="#c98f4e"></polygon><rect x="107" y="52" width="10" height="160" fill="#64b5f6"></rect><ellipse cx="112" cy="52" rx="14" ry="5" fill="#1e88e5"></ellipse><rect x="352" y="40" width="12" height="172" fill="#eceff1" stroke="#455a64" stroke-width="2"></rect><line x1="112" y1="200" x2="112" y2="100" stroke="#0d47a1" stroke-width="3"></line><polygon points="112.0,90.0 117.5,102.9 106.5,102.9" fill="#0d47a1"></polygon><line x1="358" y1="200" x2="358" y2="66" stroke="#0d47a1" stroke-width="3"></line><polygon points="358.0,56.0 363.5,68.9 352.5,68.9" fill="#0d47a1"></polygon><text x="112" y="34" font-family="Arial, sans-serif" font-size="17" text-anchor="middle" fill="#37474f">πηγή</text><text x="358" y="30" font-family="Arial, sans-serif" font-size="17" text-anchor="middle" fill="#37474f">γεώτρηση</text><text x="236" y="115" font-family="Arial, sans-serif" font-size="16" text-anchor="middle" fill="#3e2723">έδαφος</text><text x="236" y="181" font-family="Arial, sans-serif" font-size="16" text-anchor="middle" fill="#ffffff">στεγανό πέτρωμα</text><text x="236" y="243" font-family="Arial, sans-serif" font-size="17" text-anchor="middle" fill="#0d47a1">νερό υπό πίεση</text></svg><figcaption style="color: #546e7a; font-size: 0.9em; margin-top: 8px;">Σχηματική τομή: το ίδιο νερό υπό πίεση τροφοδοτεί και τις πηγές και τις γεωτρήσεις. Όσο αντλείται, η πίεση πέφτει.</figcaption></figure>
```
Evidence: AI picture with meaningless formulas («√(∇·q = f)», «R = √x − …», «x = y») and the old title burnt in. Replaced by a schematic section (labelled as schematic).

OLD:
```
 ηλικίας χιλιάδων ετών, προσφέροντας
```
NEW:
```
, κυρίως από τη Μεγάλη Αρτεσιανή Λεκάνη, όπου το νερό έχει ηλικία από λίγες χιλιάδες έως σχεδόν δύο εκατομμύρια χρόνια, προσφέροντας
```
Evidence: https://en.wikipedia.org/w/index.php?title=Great_Artesian_Basin&action=raw : «The age of the groundwater … ranges from several thousand years for the recharge areas in the north to nearly 2 million years in the south-western discharge zones.»

OLD:
```
Ωστόσο, τα τελευταία χρόνια 
```
NEW:
```
Ωστόσο, από τα τέλη του 19ου αιώνα, όταν άρχισαν οι γεωτρήσεις, πολλές από αυτές 
```
Evidence: Not «in the last years». Powell et al., Groundwater 2015 (WebSearch excerpt): «water extraction through uncapped (open) bores since the late nineteenth century has reduced aquifer pressure, dewatering many natural springs».

OLD:
```
>στερεύουν με ανησυχητικό ρυθμό<
```
NEW:
```
>έχουν στερέψει ή εξασθενήσει<
```
Evidence: Survey (WebSearch excerpt): «30.0% of discharge (artesian) springs in the Great Artesian Basin are entirely inactive and another 11.8% are partially inactive».

OLD:
```
 χρησιμοποιούν <strong
```
NEW:
```
 μελετούν την περιοχή με <strong
```
Evidence: Flinders thesis on a quantitative model of mound spring formation (M. Keppel 2013, flex.flinders.edu.au) and project «Allocating Water and Maintaining Springs».

OLD:
```
 για να κατανοήσουν τις μεταβολές των υπόγειων υδάτων. Μέσω εξισώσεων ροής και 
```
NEW:
```
, για παράδειγμα για το πώς σχηματίζονται οι ανάγλυφες αποθέσεις ανθρακικού ασβεστίου γύρω από τις πηγές. Γενικότερα, με εξισώσεις ροής του υπόγειου νερού οι ερευνητές 
```
Evidence: Same thesis, chapter 5: «dome-shaped structures composed predominantly of CaCO3». «μοντέλα διασποράς υγρασίας» was not found in any source.

OLD:
```
<strong data-end="1066" data-start="1035">μοντέλων διασποράς υγρασίας</strong>, 
```
NEW:
```

```
Evidence: Term without a source, see above.

OLD:
```
και να προτείνουν
```
NEW:
```
και να συγκρίνουν
```
Evidence: Agreement with the next edit.

OLD:
```
όπως η ανακατεύθυνση ροών ή η αποκατάσταση του φυσικού εδάφους.
```
NEW:
```
όπως το κλείσιμο των ανεξέλεγκτων γεωτρήσεων, που επαναφέρει μέρος της πίεσης.
```
Evidence: The documented measure is bore capping: «considerable progress has been made in restoring aquifer pressure over the past decade» (Response of spring wetlands to restored aquifer pressure, S0022169422007260, WebSearch excerpt).

OLD:
```
>προβλέψουν σενάρια μελλοντικής ξηρασίας<
```
NEW:
```
>υπολογίσουν σενάρια μελλοντικής άντλησης<
```
Evidence: The pressure depends on extraction (Goyder Institute project: reduced extraction, aquifer pressure and spring flow).

## 56 — Cardiology
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgcseGl6ftOU2IrYDVzB1_anQC4Z1ZXRdSgiEkNLKM_vbN3W-IGxRIOiOKPlWc-mRSkqROrOYbhhwlNwbaKKJvM7hK47mweRyd2EqM5cBMNpAHFHUO04QDE2fCnHsIcg_taXufUf0HHnVunsKKOBqOrMsoC2Vrh6a_g8t2HJQrbML1nKUcNDGiFijTMazE/s1024/0f297675-9bca-4512-9987-f4cd944c6c69.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" data-original-height="1024" data-original-width="1024" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgcseGl6ftOU2IrYDVzB1_anQC4Z1ZXRdSgiEkNLKM_vbN3W-IGxRIOiOKPlWc-mRSkqROrOYbhhwlNwbaKKJvM7hK47mweRyd2EqM5cBMNpAHFHUO04QDE2fCnHsIcg_taXufUf0HHnVunsKKOBqOrMsoC2Vrh6a_g8t2HJQrbML1nKUcNDGiFijTMazE/s1600/0f297675-9bca-4512-9987-f4cd944c6c69.png" alt="🫀 Μαθηματικά και Καρδιολογία: Όταν οι Εξισώσεις Χτυπούν στην Καρδιά της Ιατρικής"/></a></div>
```
NEW:
```
<figure style="margin: 18px auto; max-width: 560px; text-align: center;"><svg aria-label="Σχηματική καμπύλη ηλεκτροκαρδιογραφήματος με τέσσερις παλμούς. Η απόσταση δύο διαδοχικών κορυφών R είναι 0,8 δευτερόλεπτα." role="img" style="display: block; height: auto; max-width: 100%; width: 100%;" viewBox="0 0 480 215" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="480" height="215" fill="#ffffff"></rect><polyline points="20,170 30.3,170 32.8,169.2 34.7,166.6 37.6,157.7 38.3,156.2 39.1,155.6 39.8,156.2 40.5,157.7 43.5,166.6 45.3,169.2 47.5,169.9 55.9,170 57,170.3 57.8,172.1 59.6,184.3 60.7,175.4 61.8,152.2 63.3,72.4 64,50 64.7,72.5 66.2,154.1 67.3,183.2 68.4,196.3 70.2,175.5 71.3,170.5 72.4,170 86,169.8 88.2,169.1 90,167.5 91.9,164.3 93.3,160.2 98.5,139.9 99.6,137.3 100.7,136.4 101.8,137.3 103.2,141.1 108.7,162.5 110.6,166.5 112.8,168.8 115,169.7 118.3,170 149.1,169.7 150.5,168.9 151.6,167.3 154.9,157.7 155.7,156.2 156.4,155.6 157.1,156.2 157.9,157.7 160.8,166.6 162.6,169.2 164.8,169.9 173.3,170 174.4,170.3 175.1,172.1 176.9,184.3 178,175.4 179.1,152.2 180.6,72.4 181.3,50 182.1,72.5 183.5,154.1 184.6,183.2 185.7,196.3 187.6,175.5 188.7,170.5 189.8,170 203.3,169.8 205.5,169.1 207.4,167.5 209.2,164.3 210.7,160.2 215.8,139.9 216.9,137.3 218,136.4 219.1,137.3 220.6,141.1 226.1,162.5 227.9,166.5 230.1,168.8 232.3,169.7 235.6,170 266.4,169.7 267.9,168.9 269,167.3 272.3,157.7 273,156.2 273.7,155.6 274.5,156.2 275.2,157.7 278.1,166.6 280,169.2 282.2,169.9 290.6,170 291.7,170.3 292.4,172.1 294.3,184.3 295.4,175.4 296.5,152.2 297.9,72.4 298.7,50 299.4,72.5 300.9,154.1 302,183.2 303.1,196.3 304.9,175.5 306,170.5 307.1,170 320.7,169.8 322.9,169.1 324.7,167.5 326.5,164.3 328,160.2 333.1,139.9 334.2,137.3 335.3,136.4 336.4,137.3 337.9,141.1 343.4,162.5 345.2,166.5 347.4,168.8 349.6,169.7 352.9,170 383.7,169.7 385.2,168.9 386.3,167.3 389.6,157.7 390.3,156.2 391.1,155.6 391.8,156.2 392.5,157.7 395.5,166.6 397.3,169.2 399.5,169.9 407.9,170 409,170.3 409.8,172.1 411.6,184.3 412.7,175.4 413.8,152.2 415.3,72.4 416,50 416.7,72.5 418.2,154.1 419.3,183.2 420.4,196.3 422.2,175.5 423.3,170.5 424.4,170 438,169.8 440.2,169.1 442,167.5 443.5,165.1 445,161.4 450.1,141.1 451.9,136.8 452.7,136.4 453.4,136.8 454.9,139.9 460,160.2" fill="none" stroke="#c62828" stroke-width="2.2" stroke-linejoin="round"></polyline><line x1="64" y1="28" x2="64" y2="44" stroke="#546e7a" stroke-width="1.5"></line><line x1="181.333" y1="28" x2="181.333" y2="44" stroke="#546e7a" stroke-width="1.5"></line><line x1="64" y1="36" x2="181.333" y2="36" stroke="#546e7a" stroke-width="1.5"></line><text x="122.667" y="24" font-family="Arial, sans-serif" font-size="17" text-anchor="middle" fill="#37474f">0,8 s</text><text x="48" y="62" font-family="Arial, sans-serif" font-size="16" text-anchor="middle" fill="#37474f">R</text><text x="197.333" y="62" font-family="Arial, sans-serif" font-size="16" text-anchor="start" fill="#37474f">R</text></svg><figcaption style="color: #546e7a; font-size: 0.9em; margin-top: 8px;">Σχηματική καμπύλη ΗΚΓ (όχι πραγματική καταγραφή). Αν δύο διαδοχικές κορυφές R απέχουν 0,8 δευτερόλεπτα, η καρδιά χτυπά 60 : 0,8 = 75 φορές το λεπτό.</figcaption></figure>
```
Evidence: AI picture with false formulas («√2 = 0», «x² − y² = cos(α)», «a = 1/0 ∫…»). Replaced by a schematic ECG curve; 60/0.8 = 75.

OLD:
```
Μπορούν να διαγνώσουν έγκαιρα μια καρδιοπάθεια; Η απάντηση είναι ένα ηχηρό <
```
NEW:
```
Μπορούν να βοηθήσουν τον γιατρό να εντοπίσει έγκαιρα μια καρδιοπάθεια; Η απάντηση είναι <
```
Evidence: Health rule: mathematics supports the diagnosis, it does not make it.

OLD:
```
Η σύγχρονη καρδιολογία δεν μπορεί να υπάρξει χωρίς τη δύναμη των Μαθηματικών.
```
NEW:
```
Η σύγχρονη καρδιολογία στηρίζεται σε πολλά σημεία στα Μαθηματικά.
```
Evidence: Overstated.

OLD:
```
Οι παλμοί της καρδιάς μετατρέπονται σε ηλεκτρικά σήματα.
```
NEW:
```
Το ΗΚΓ καταγράφει τα ηλεκτρικά σήματα που συντονίζουν τους παλμούς της καρδιάς.
```
Evidence: Reversed cause: the electrical signal triggers the beat. https://en.wikipedia.org/w/index.php?title=Electrocardiography&action=raw : «a graph of voltage versus time of the electrical activity of the heart».

OLD:
```
>πρώιμες ενδείξεις εμφράγματος.<
```
NEW:
```
>ενδείξεις εμφράγματος.<
```
Evidence: The ECG shows changes during or after ischaemia; «early» is not generally supported.

OLD:
```
έναν ταλαντωτή που συντονίζεται με μεγάλη ακρίβεια.
```
NEW:
```
έναν ταλαντωτή του οποίου ο ρυθμός προσαρμόζεται συνεχώς.
```
Evidence: A healthy heart rate varies from beat to beat (https://en.wikipedia.org/w/index.php?title=Heart_rate_variability&action=raw : «variation in the time interval between heartbeats»).

OLD:
```
 βασίζεται σε <strong
```
NEW:
```
 αξιοποιεί και τη <strong
```
Evidence: Softened.

OLD:
```
: κάθε καρδιά μοντελοποιείται ξεχωριστά για βελτιστοποίηση της θεραπείας.
```
NEW:
```
: σε ερευνητικά προγράμματα φτιάχνεται υπολογιστικό μοντέλο για την καρδιά ενός συγκεκριμένου ασθενή, ώστε να συγκριθούν θεραπείες.
```
Evidence: Not every heart is modelled in practice; it is a research approach («digital twin»).

OLD:
```
οι αριθμοί προσφέρουν μια δεύτερη ευκαιρία για ζωή.
```
NEW:
```
οι αριθμοί βοηθούν τους γιατρούς να αποφασίζουν καλύτερα.
```
Evidence: Promise without support.

## 57 — Cars
OLD:
```
alt="Illustration of mathematics applied to modern car design, safety and braking distance."
```
NEW:
```
alt="Γραμμή παραγωγής αυτοκινήτων με ρομποτικούς βραχίονες"
```
Evidence: Alt describes what is seen, in Greek.

OLD:
```
Όλα αυτά προκύπτουν από <strong>μαθηματικά μοντέλα ροής</strong>, όχι από δοκιμές τύπου «βλέποντας και κάνοντας».
```
NEW:
```
Τα <strong>μαθηματικά μοντέλα ροής</strong> περιορίζουν τις δοκιμές και το τελικό σχήμα ελέγχεται σε αεροδυναμική σήραγγα.
```
Evidence: Cars are still tested in wind tunnels: https://en.wikipedia.org/w/index.php?title=Automotive_aerodynamics&action=raw («Automotive aerodynamics is studied using both computer modelling and wind tunnel testing»).

OLD:
```
All of this is based on <strong>mathematical flow models</strong>, not on trial-and-error experiments.
```
NEW:
```
<strong>Mathematical flow models</strong> reduce the number of tests, and the final shape is checked in a wind tunnel.
```
Evidence: Same correction in the English version.

OLD:
```
(27,8)<sup>2</sup> ≈ 771,6
```
NEW:
```
(100/3,6)<sup>2</sup> ≈ 771,6
```
Evidence: ar5C_calc.py output: (100/3.6)² = 771.6049, but 27.8² = 772.84.

OLD:
```
(27.8)<sup>2</sup> ≈ 771.6
```
NEW:
```
(100/3.6)<sup>2</sup> ≈ 771.6
```
Evidence: Same.

OLD:
```
Πίσω από κάθε βελτίωση στην παθητική ασφάλεια κρύβεται ένα
```
NEW:
```
Πίσω από πολλές βελτιώσεις στην παθητική ασφάλεια κρύβεται ένα
```
Evidence: Overstated.

OLD:
```
Behind every improvement in passive safety lies a
```
NEW:
```
Behind many improvements in passive safety lies a
```
Evidence: Same.

OLD:
```
Άρα η απόσταση φρεναρίσματος είναι περίπου <strong>49 μέτρα</strong>.
```
NEW:
```
Άρα η απόσταση φρεναρίσματος είναι περίπου <strong>49 μέτρα</strong>, χωρίς την απόσταση που διανύει το αυτοκίνητο όσο ο οδηγός αντιδρά.
```
Evidence: s = v²/(2μg) starts when the brakes are applied. Results 49.21 and 65.61 confirmed.

OLD:
```
So the braking distance is approximately <strong>49 meters</strong>.
```
NEW:
```
So the braking distance is approximately <strong>49 meters</strong>, not counting the distance covered while the driver reacts.
```
Evidence: Same.

## 59 — Joints and weather
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhXtD-muosZCUMtXOdMHDgrNC_KIAaS15R-su0yhvRgMlcQpDpwWnbIaHW8mWWtflgk_xW7wzRFPLXwhOlXYt2GRdvj_mxVskO7PdFKoW2tHexJIfX1dL8CtANRVwwmN1xskLB1lSbr0S24bFcoNQaN347iajKUU_YOyKqTnXsrzC4vaoDtRdDcdAgAdWQ/s1440/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" alt="Educational diagram illustrating the mathematical correlation of barometric low (L) and joint pain. It shows how the drop in atmospheric pressure causes swelling." border="0" data-original-height="816" data-original-width="1440" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhXtD-muosZCUMtXOdMHDgrNC_KIAaS15R-su0yhvRgMlcQpDpwWnbIaHW8mWWtflgk_xW7wzRFPLXwhOlXYt2GRdvj_mxVskO7PdFKoW2tHexJIfX1dL8CtANRVwwmN1xskLB1lSbr0S24bFcoNQaN347iajKUU_YOyKqTnXsrzC4vaoDtRdDcdAgAdWQ/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" /></a></div>
```
NEW:
```

```
Evidence: AI picture with garbled inscriptions («Low pressure Pressure», «cP») that presents an unproven mechanism as fact.

OLD:
```
Αρθρώσεις και Καιρός: Η Μαθηματική Εξήγηση του Πόνου&nbsp;
```
NEW:
```
Αρθρώσεις και καιρός: Τι δείχνουν τα δεδομένα
```
Evidence: No «mathematical explanation» exists. npj Digital Medicine 2, 105 (2019), https://www.nature.com/articles/s41746-019-0180-3 : «daily data from 2658 patients collected over a 15-month period … significant yet modest relationships between pain and relative humidity, pressure and wind speed»; «there remains no scientific consensus». Ann. Med. 2023, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10120534/ : «Barometric pressure and relative humidity were positively correlated to OA pain intensity, while temperature was negatively correlated». Semin. Arthritis Rheum. 2024, https://pubmed.ncbi.nlm.nih.gov/38340613/ (WebSearch excerpt): humidity, pressure, temperature, precipitation «were not associated» with rheumatoid arthritis, knee pain or low back pain.

OLD:
```
1. Ο Κύριος Ένοχος: Η Ατμοσφαιρική Πίεση (Βαρομετρικό)
```
NEW:
```
1. Ο βασικός ύποπτος: Η ατμοσφαιρική πίεση
```
Evidence: «Κύριος ένοχος» is not established (see above).

OLD:
```
Η Εξήγηση της Διαστολής
```
NEW:
```
Η υπόθεση της διαστολής
```
Evidence: Hypothesis, not explanation.

OLD:
```
<p>Όταν πλησιάζει ένα <strong>βαρομετρικό χαμηλό</strong>, η ατμοσφαιρική πίεση πέφτει. Αυτή η διαφορά πίεσης οδηγεί σε **διόγκωση** των ιστών γύρω από την άρθρωση, ασκώντας **πίεση στους νευρικούς υποδοχείς** και προκαλώντας πόνο.</p>
```
NEW:
```
<p>Όταν πλησιάζει ένα <strong>βαρομετρικό χαμηλό</strong>, η ατμοσφαιρική πίεση πέφτει. Μια διαδεδομένη υπόθεση λέει ότι τότε οι ιστοί γύρω από την άρθρωση <strong>διαστέλλονται</strong> ελαφρά, πιέζουν τους νευρικούς υποδοχείς και προκαλούν πόνο. Η υπόθεση δεν έχει αποδειχθεί.</p>
```
Evidence: Raw ** marks; mechanism presented as fact. npj Digital Medicine 2, 105 (2019), https://www.nature.com/articles/s41746-019-0180-3 : «daily data from 2658 patients collected over a 15-month period … significant yet modest relationships between pain and relative humidity, pressure and wind speed»; «there remains no scientific consensus». Ann. Med. 2023, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10120534/ : «Barometric pressure and relative humidity were positively correlated to OA pain intensity, while temperature was negatively correlated». Semin. Arthritis Rheum. 2024, https://pubmed.ncbi.nlm.nih.gov/38340613/ (WebSearch excerpt): humidity, pressure, temperature, precipitation «were not associated» with rheumatoid arthritis, knee pain or low back pain.

OLD:
```
<th>Επίδραση στην Άρθρωση</th>
```
NEW:
```
<th>Τι λέει η υπόθεση</th>
```
Evidence: Same reason.

OLD:
```
<td>**Χαμηλή πίεση**, μεταβολή, υγρασία.</td>
```
NEW:
```
<td>Χαμηλή πίεση, μεταβολή, υγρασία.</td>
```
Evidence: Raw markdown.

OLD:
```
<td>Η εξωτερική πίεση **μειώνεται**.</td>
```
NEW:
```
<td>Η εξωτερική πίεση <strong>μειώνεται</strong>.</td>
```
Evidence: Raw markdown.

OLD:
```
για να ποσοτικοποιήσουν τη σχέση, συνήθως με την <strong>Πολλαπλή Γραμμική Παλινδρόμηση</strong>:</p>
```
NEW:
```
για να μετρήσουν τη σχέση. Το απλούστερο είναι η <strong>πολλαπλή γραμμική παλινδρόμηση</strong>:</p>
```
Evidence: «Συνήθως» is not supported: the largest study used conditional logistic regression (npj article: «Conditional logistic regression was used to estimate the odds ratio»).

OLD:
```
<p>Όπου $\mathbf{X_1}$ είναι η Ατμοσφαιρική Πίεση. Ένας <strong>αρνητικός</strong> συντελεστής $\mathbf{\beta_1}$ υποδηλώνει ότι η πτώση της πίεσης (μείωση του $X_1$) οδηγεί σε **αύξηση** του πόνου ($Y$).</p>
```
NEW:
```
<p>Εδώ \(Y\) είναι η ένταση του πόνου, \(X_1\) η ατμοσφαιρική πίεση, \(X_2\) π.χ. η υγρασία και \(\epsilon\) το σφάλμα. Ένας <strong>αρνητικός</strong> συντελεστής \(\beta_1\) σημαίνει ότι χαμηλότερη πίεση συνοδεύεται, κατά μέσο όρο, από <strong>περισσότερο</strong> πόνο. Δείχνει συσχέτιση, όχι αιτία.</p>
            <p>Τα αποτελέσματα των μελετών δεν συμφωνούν. Στη βρετανική μελέτη «Cloudy with a Chance of Pain» (2019), με 2.658 ασθενείς και καθημερινές καταγραφές 15 μηνών, βρέθηκε μικρή σχέση του πόνου με την υγρασία, τη χαμηλότερη πίεση και τον άνεμο. Μια μετα-ανάλυση του 2023 για την οστεοαρθρίτιδα βρήκε το αντίθετο πρόσημο για την πίεση, ενώ μια ανασκόπηση του 2024 δεν βρήκε σχέση του καιρού με τον πόνο στο γόνατο, στη μέση ή στη ρευματοειδή αρθρίτιδα.</p>
```
Evidence: Correlation presented as «οδηγεί σε»; the actual results were missing. npj Digital Medicine 2, 105 (2019), https://www.nature.com/articles/s41746-019-0180-3 : «daily data from 2658 patients collected over a 15-month period … significant yet modest relationships between pain and relative humidity, pressure and wind speed»; «there remains no scientific consensus». Ann. Med. 2023, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10120534/ : «Barometric pressure and relative humidity were positively correlated to OA pain intensity, while temperature was negatively correlated». Semin. Arthritis Rheum. 2024, https://pubmed.ncbi.nlm.nih.gov/38340613/ (WebSearch excerpt): humidity, pressure, temperature, precipitation «were not associated» with rheumatoid arthritis, knee pain or low back pain.

OLD:
```
<li><strong>Θερμοκρασία (Κρύο):</strong> Η πτώση της θερμοκρασίας προκαλεί <strong>σύσπαση</strong> των αιμοφόρων αγγείων (αγγειοσυστολή), μειώνοντας τη ροή αίματος και αυξάνοντας τη **δυσκαμψία**.</li>
```
NEW:
```
<li><strong>Θερμοκρασία (κρύο):</strong> Στο κρύο τα αιμοφόρα αγγεία <strong>συστέλλονται</strong> (αγγειοσυστολή) και αρκετοί ασθενείς αναφέρουν μεγαλύτερη <strong>δυσκαμψία</strong>.</li>
```
Evidence: Raw markdown; causal claim softened. npj Digital Medicine 2, 105 (2019), https://www.nature.com/articles/s41746-019-0180-3 : «daily data from 2658 patients collected over a 15-month period … significant yet modest relationships between pain and relative humidity, pressure and wind speed»; «there remains no scientific consensus». Ann. Med. 2023, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10120534/ : «Barometric pressure and relative humidity were positively correlated to OA pain intensity, while temperature was negatively correlated». Semin. Arthritis Rheum. 2024, https://pubmed.ncbi.nlm.nih.gov/38340613/ (WebSearch excerpt): humidity, pressure, temperature, precipitation «were not associated» with rheumatoid arthritis, knee pain or low back pain.

OLD:
```
<li><strong>Υγρασία:</strong> Η <strong>υψηλή σχετική υγρασία</strong> συχνά συνδέεται με το βαρομετρικό χαμηλό και μπορεί να επηρεάσει την ελαστικότητα των συνδετικών ιστών.</li>
```
NEW:
```
<li><strong>Υγρασία:</strong> Στη μελέτη του 2019 η <strong>υψηλή σχετική υγρασία</strong> είχε την ισχυρότερη, αν και μικρή, σχέση με τον πόνο.</li>
```
Evidence: npj article: «relative humidity had the strongest association with pain, and temperature the least». The claim about elasticity has no source.

OLD:
```
Συμβουλευτείτε τον γιατρό σας για προληπτική χρήση αναλγητικών κατά την αλλαγή του καιρού.</li>
```
NEW:
```
Αν ο πόνος επιμένει ή αλλάζει, μιλήστε με τον γιατρό σας πριν πάρετε οποιοδήποτε φάρμακο. Το άρθρο δεν αντικαθιστά τη συμβουλή γιατρού.</li>
```
Evidence: Health rule (d): no suggestion of preventive drugs.

OLD:
```
<strong>Πρόληψη:</strong>
```
NEW:
```
<strong>Γιατρός:</strong>
```
Evidence: Agreement.

OLD:
```
Για τη μείωση των επιπτώσεων του καιρού:
```
NEW:
```
Απλά πράγματα που ανακουφίζουν πολλούς ανθρώπους:
```
Evidence: No promise.

OLD:
```
Joints and Weather: The Mathematical Explanation of Pain (Educational Article)
```
NEW:
```
Joints and Weather: What the Data Show
```
Evidence: Same corrections in the English version.

OLD:
```
such as **osteoarthritis** or **rheumatoid arthritis**,
```
NEW:
```
such as <strong>osteoarthritis</strong> or <strong>rheumatoid arthritis</strong>,
```
Evidence: Raw markdown.

OLD:
```
1. The Main Culprit: Atmospheric Pressure (Barometric Pressure)
```
NEW:
```
1. The main suspect: atmospheric pressure
```
Evidence: See the Greek version.

OLD:
```
is **atmospheric pressure** –
```
NEW:
```
is <strong>atmospheric pressure</strong> –
```
Evidence: Raw markdown.

OLD:
```
The Expansion Explanation
```
NEW:
```
The expansion hypothesis
```
Evidence: See the Greek version.

OLD:
```
<p>When a **barometric low** approaches, the atmospheric pressure drops. This pressure difference leads to **swelling** of the tissues around the joint, putting **pressure on the nerve receptors** and causing pain.</p>
```
NEW:
```
<p>When a <strong>barometric low</strong> approaches, the atmospheric pressure drops. A common hypothesis says that the tissues around the joint then <strong>expand</strong> slightly, press on the nerve receptors and cause pain. This has not been proved.</p>
```
Evidence: See the Greek version.

OLD:
```
<th>Effect on the Joint</th>
```
NEW:
```
<th>What the hypothesis says</th>
```
Evidence: See the Greek version.

OLD:
```
<td>External pressure **compresses**.</td>
```
NEW:
```
<td>External pressure <strong>compresses</strong>.</td>
```
Evidence: Raw markdown.

OLD:
```
<td>**Low pressure**, change, humidity.</td>
```
NEW:
```
<td>Low pressure, change, humidity.</td>
```
Evidence: Raw markdown.

OLD:
```
<td>External pressure **decreases**.</td>
```
NEW:
```
<td>External pressure <strong>decreases</strong>.</td>
```
Evidence: Raw markdown.

OLD:
```
<p>Researchers use **mathematical models** to quantify the relationship, typically using **Multiple Linear Regression**:</p>
```
NEW:
```
<p>Researchers use <strong>mathematical models</strong> to measure the relationship. The simplest is <strong>multiple linear regression</strong>:</p>
```
Evidence: Raw markdown; see the Greek version.

OLD:
```
<p>Where $\mathbf{X_1}$ is the Atmospheric Pressure. A **negative** coefficient $\mathbf{\beta_1}$ indicates that a drop in pressure (decrease in $X_1$) leads to an **increase** in pain ($Y$).</p>
```
NEW:
```
<p>Here \(Y\) is the pain intensity, \(X_1\) the atmospheric pressure, \(X_2\) e.g. the humidity and \(\epsilon\) the error. A <strong>negative</strong> coefficient \(\beta_1\) means that lower pressure goes together, on average, with <strong>more</strong> pain. It shows correlation, not cause.</p>
            <p>The studies do not agree. The British study “Cloudy with a Chance of Pain” (2019), with 2,658 patients and daily records over 15 months, found a small relation of pain with humidity, lower pressure and wind. A 2023 meta-analysis on osteoarthritis found the opposite sign for pressure, and a 2024 review found no relation between weather and knee pain, low back pain or rheumatoid arthritis.</p>
```
Evidence: See the Greek version. npj Digital Medicine 2, 105 (2019), https://www.nature.com/articles/s41746-019-0180-3 : «daily data from 2658 patients collected over a 15-month period … significant yet modest relationships between pain and relative humidity, pressure and wind speed»; «there remains no scientific consensus». Ann. Med. 2023, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10120534/ : «Barometric pressure and relative humidity were positively correlated to OA pain intensity, while temperature was negatively correlated». Semin. Arthritis Rheum. 2024, https://pubmed.ncbi.nlm.nih.gov/38340613/ (WebSearch excerpt): humidity, pressure, temperature, precipitation «were not associated» with rheumatoid arthritis, knee pain or low back pain.

OLD:
```
<li><strong>Temperature (Cold):</strong> A drop in temperature causes **constriction** of blood vessels (vasoconstriction), reducing blood flow and increasing **stiffness**.</li>
```
NEW:
```
<li><strong>Temperature (cold):</strong> In the cold, blood vessels <strong>constrict</strong> (vasoconstriction), and quite a few patients report more <strong>stiffness</strong>.</li>
```
Evidence: Raw markdown; softened.

OLD:
```
<li><strong>Humidity:</strong> **High relative humidity** is often associated with barometric low and may affect the elasticity of connective tissues.</li>
```
NEW:
```
<li><strong>Humidity:</strong> In the 2019 study <strong>high relative humidity</strong> had the strongest, though small, relation with pain.</li>
```
Evidence: See the Greek version.

OLD:
```
To mitigate the effects of the weather:
```
NEW:
```
Simple things that relieve many people:
```
Evidence: No promise.

OLD:
```
<strong>Prevention:</strong> Consult your doctor about the proactive use of analgesics during weather changes.
```
NEW:
```
<strong>Doctor:</strong> If the pain persists or changes, talk to your doctor before taking any medicine. This article does not replace medical advice.
```
Evidence: Health rule (d).

## 60 — Knee
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhp8zB6yq2zU1f60QhBpXAMrbSvyjPZ4H0WHI1SLT7lZZAle8aYQChejcjo5TNP6IM9OmKbiYmsM3CA7V6CMXJu_4wZ8aQe3JoTmc6kJQv6bxyFtXE1leDy97NOejx7NqhpKo90OjLRgVmTeLZRdLXV3RzHyq8cA4RQ2Egk0TfOxyZ5CFSd3C_M-5bsFu4/s1024/unnamed%20(2).jpg" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" alt="Διάγραμμα γόνατος με δυνάμεις και γωνίες που δείχνουν την πίεση στην επιγονατίδα" border="0" data-original-height="1024" data-original-width="1024" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhp8zB6yq2zU1f60QhBpXAMrbSvyjPZ4H0WHI1SLT7lZZAle8aYQChejcjo5TNP6IM9OmKbiYmsM3CA7V6CMXJu_4wZ8aQe3JoTmc6kJQv6bxyFtXE1leDy97NOejx7NqhpKo90OjLRgVmTeLZRdLXV3RzHyq8cA4RQ2Egk0TfOxyZ5CFSd3C_M-5bsFu4/s1600/unnamed%20(2).jpg" /></a></div>
```
NEW:
```
<figure style="margin: 18px auto; max-width: 560px; text-align: center;"><svg aria-label="Δύο σχήματα δυνάμεων στην επιγονατίδα, για κάμψη 60 και 90 μοιρών. Οι δύο ίσες δυνάμεις F των τενόντων δίνουν συνισταμένη R που μεγαλώνει με τη γωνία." role="img" style="display: block; height: auto; max-width: 100%; width: 100%;" viewBox="0 0 480 280" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="480" height="280" fill="#ffffff"></rect><line x1="180" y1="125" x2="147.5" y2="68.7083" stroke="#1565c0" stroke-width="4"></line><polygon points="142.5,60.0 153.7,68.5 144.2,73.9" fill="#1565c0"></polygon><line x1="180" y1="125" x2="147.5" y2="181.292" stroke="#1565c0" stroke-width="4"></line><polygon points="142.5,190.0 144.2,176.1 153.7,181.5" fill="#1565c0"></polygon><line x1="180" y1="125" x2="115" y2="125" stroke="#c62828" stroke-width="5"></line><polygon points="105.0,125.0 117.9,119.5 117.9,130.5" fill="#c62828"></polygon><circle cx="180" cy="125" r="9" fill="#455a64"></circle><text x="156.5" y="66.0481" font-family="Arial, sans-serif" font-size="18" text-anchor="start" fill="#1565c0">F</text><text x="156.5" y="195.952" font-family="Arial, sans-serif" font-size="18" text-anchor="start" fill="#1565c0">F</text><text x="138.5" y="113" font-family="Arial, sans-serif" font-size="18" text-anchor="middle" fill="#c62828">R</text><text x="150" y="262" font-family="Arial, sans-serif" font-size="16" text-anchor="middle" fill="#37474f">60°: R = F</text><line x1="410" y1="125" x2="364.038" y2="79.0381" stroke="#1565c0" stroke-width="4"></line><polygon points="357.0,72.0 369.9,77.2 362.2,84.9" fill="#1565c0"></polygon><line x1="410" y1="125" x2="364.038" y2="170.962" stroke="#1565c0" stroke-width="4"></line><polygon points="357.0,178.0 362.2,165.1 369.9,172.8" fill="#1565c0"></polygon><line x1="410" y1="125" x2="313.934" y2="125" stroke="#c62828" stroke-width="5"></line><polygon points="303.9,125.0 316.8,119.5 316.8,130.5" fill="#c62828"></polygon><circle cx="410" cy="125" r="9" fill="#455a64"></circle><text x="370.967" y="77.967" font-family="Arial, sans-serif" font-size="18" text-anchor="start" fill="#1565c0">F</text><text x="370.967" y="184.033" font-family="Arial, sans-serif" font-size="18" text-anchor="start" fill="#1565c0">F</text><text x="352.967" y="113" font-family="Arial, sans-serif" font-size="18" text-anchor="middle" fill="#c62828">R</text><text x="380" y="262" font-family="Arial, sans-serif" font-size="16" text-anchor="middle" fill="#37474f">90°: R ≈ 1,41·F</text></svg><figcaption style="color: #546e7a; font-size: 0.9em; margin-top: 8px;">Οι δύο ίσες δυνάμεις \(F\) των τενόντων πάνω στην επιγονατίδα και η συνισταμένη τους \(R\), που την πιέζει προς τον μηρό.</figcaption></figure>
```
Evidence: AI picture with wrong labels («QUARICEPS FORCE», «PATELLAR LIGIAMENT», the Q-angle drawn as a force, the flexion angle drawn twice). Replaced by an exact force diagram: ar5C_calc.py output: R/F = 2·sin(θ/2) = 1.0000 at 60°, 1.4142 at 90°.

OLD:
```
<strong data-end="437" data-start="407">τελειοποιημένος μηχανισμός</strong>
```
NEW:
```
<strong>μηχανισμός</strong>
```
Evidence: Overstated.

OLD:
```
συνεργάζονται με απόλυτη ακρίβεια.
```
NEW:
```
συνεργάζονται.
```
Evidence: Overstated.

OLD:
```
η δύναμη πίεσης στο γόνατο,
```
NEW:
```
η δύναμη του φορτίου (π.χ. το βάρος της κνήμης και ό,τι σηκώνει το πόδι),
```
Evidence: In a lever balance the second force is the load; the pressure in the joint is the reaction at the fulcrum and has no moment.

OLD:
```
ο μοχλοβραχίονας πίεσης.
```
NEW:
```
ο μοχλοβραχίονας του φορτίου.
```
Evidence: Same.

OLD:
```
<p data-end="1210" data-start="1010">Από αυτήν την εξίσωση φαίνεται ότι, αν η <strong data-end="1067" data-start="1051">γωνία κάμψης</strong> του γόνατος αλλάξει έστω και λίγο, ο λόγος <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac><msub><mi>L</mi><mi>m</mi></msub><msub><mi>L</mi><mi>p</mi></msub></mfrac></mrow><annotation encoding="application/x-tex">\frac{L_m}{L_p}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord"><span class="mopen nulldelimiter"></span><span class="mfrac"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="sizing reset-size6 size3 mtight"><span class="mord mtight"><span class="mord mtight"><span class="mord mathnormal mtight">L</span><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="sizing reset-size3 size1 mtight"><span class="mord mathnormal mtight">p</span></span></span><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span><span class="pstrut"></span><span class="frac-line"></span><span class="pstrut"></span><span class="sizing reset-size6 size3 mtight"><span class="mord mtight"><span class="mord mtight"><span class="mord mathnormal mtight">L</span><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="sizing reset-size3 size1 mtight"><span class="mord mathnormal mtight">m</span></span></span><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span><span class="mclose nulldelimiter"></span></span></span></span></span> αλλάζει επίσης — και έτσι η <strong data-end="1170" data-start="1161">πίεση</strong> στο γόνατο μπορεί να αυξηθεί δραματικά.</p>
```
NEW:
```
<p style="text-align: justify;">Η δύναμη του μυός είναι λοιπόν \(F_m = F_p \cdot \dfrac{L_p}{L_m}\). Ο μυς πιάνει πολύ κοντά στην άρθρωση, δηλαδή ο \(L_m\) είναι μικρός, γι’ αυτό η \(F_m\) βγαίνει πολλαπλάσια του φορτίου. Όταν αλλάζει η <strong>γωνία κάμψης</strong>, αλλάζουν οι μοχλοβραχίονες και μαζί τους η δύναμη που πιέζει το γόνατο.</p>
```
Evidence: The KaTeX fallback printed the fraction twice («LpLm» upside down); the conclusion referred to the pressure, which is not in the equation. Solved from F_m·L_m = F_p·L_p.

OLD:
```
Οι γωνίες που προκαλούν πόνο
```
NEW:
```
Πώς αλλάζει η δύναμη με τη γωνία
```
Evidence: A normal angle does not cause pain by itself; the section speaks of forces.

OLD:
```
<ul data-end="1511" data-start="1258">
<li data-end="1339" data-start="1258">
<p data-end="1339" data-start="1260">Όταν το γόνατο είναι <strong data-end="1294" data-start="1281">τεντωμένο</strong> (0°), η δύναμη πίεσης είναι σχετικά μικρή.</p>
</li>
<li data-end="1421" data-start="1340">
<p data-end="1421" data-start="1342">Όταν το γόνατο κάμπτεται στις <strong data-end="1379" data-start="1372">60°</strong>, η πίεση αυξάνεται περίπου <strong data-end="1418" data-start="1407">2 φορές</strong>.</p>
</li>
<li data-end="1511" data-start="1422">
<p data-end="1511" data-start="1424">Στις <strong data-end="1436" data-start="1429">90°</strong>, η δύναμη πίεσης μπορεί να φτάσει έως και <strong data-end="1508" data-start="1479">6 φορές το σωματικό βάρος</strong>.</p>
</li>
</ul><p data-end="1712" data-start="1513">Δηλαδή, ένα άτομο <strong data-end="1543" data-start="1531">80 κιλών</strong> μπορεί να επιβαρύνει το γόνατό του με δύναμη περίπου <strong data-end="1610" data-start="1597">480 κιλών</strong> κάθε φορά που σηκώνεται από μια καρέκλα!<br data-end="1654" data-start="1651" />
Κι όλα αυτά εξηγούνται με <strong data-end="1711" data-start="1680">απλές τριγωνομετρικές αρχές</strong>.</p>
```
NEW:
```
<ul>
<li><p style="text-align: justify;">Όταν το γόνατο είναι <strong>τεντωμένο</strong>, η δύναμη στην επιγονατίδα είναι σχετικά μικρή.</p></li>
<li><p style="text-align: justify;">Στις <strong>σκάλες</strong> φτάνει περίπου τις <strong>3,3 φορές το σωματικό βάρος</strong>.</p></li>
<li><p style="text-align: justify;">Σε <strong>βαθύ κάθισμα</strong> μπορεί να φτάσει έως και τις <strong>7,8 φορές το σωματικό βάρος</strong>.</p></li>
</ul><p style="text-align: justify;">Για ένα άτομο <strong>80 κιλών</strong> αυτό σημαίνει δύναμη όση το βάρος 264 κιλών στις σκάλες και έως 624 κιλών στο βαθύ κάθισμα. Οι αριθμοί είναι εκτιμήσεις από μηχανικά μοντέλα και διαφέρουν από μελέτη σε μελέτη.</p>
```
Evidence: «60°: 2 φορές», «90°: 6 φορές» and «480 κιλά κάθε φορά που σηκώνεται από μια καρέκλα» have no source. PMC5095937, https://pmc.ncbi.nlm.nih.gov/articles/PMC5095937/ : «3.3 times BW during stair ambulation, 5.6 times BW during running, and up to 7.8 times BW during a deep knee bend or squat» (from Reilly & Martens 1972). ar5C_calc.py output: 80·3.3 = 264, 80·7.8 = 624.

OLD:
```
Η θέση του τετρακεφάλου, του μηριαίου οστού και της επιγονατίδας σχηματίζει ένα 
```
NEW:
```
Η επιγονατίδα μοιάζει με τροχαλία: από πάνω την τραβά ο τένοντας του τετρακεφάλου και από κάτω ο επιγονατιδικός τένοντας. Αν δεχτούμε ότι οι δύο δυνάμεις είναι ίσες με \(F\), σχηματίζουν ένα 
```
Evidence: See next edit.

OLD:
```
.<br data-end="1859" data-start="1856" />
Οι συνιστώσες των δυνάμεων που ασκούνται στην επιγονατίδα μπορούν να υπολογιστούν με:</p><p>









<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>F</mi><mrow><mi>κ</mi><mover accent="true"><mi>α</mi><mo>ˊ</mo></mover><mi>θ</mi><mi>ε</mi><mi>τ</mi><mi>η</mi></mrow></msub><mo>=</mo><mi>F</mi><mo>⋅</mo><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><mi>θ</mi><mo stretchy="false">)</mo></mrow></semantics></math></span></span></span><span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>F</mi><mrow><mi>ο</mi><mi>ρ</mi><mi>ι</mi><mi>ζ</mi><mover accent="true"><mi>ο</mi><mo>ˊ</mo></mover><mi>ν</mi><mi>τ</mi><mi>ι</mi><mi>α</mi></mrow></msub><mo>=</mo><mi>F</mi><mo>⋅</mo><mi>sin</mi><mo>⁡</mo><mo stretchy="false">(</mo><mi>θ</mi><mo stretchy="false">)</mo></mrow></semantics></math></span></span></span></p><p data-end="2232" data-start="2029">όπου <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>θ</mi></mrow><annotation encoding="application/x-tex">\theta</annotation></semantics></math></span></span>&nbsp;είναι η γωνία κάμψης του γόνατος.<br data-end="2083" data-start="2080" />
```
NEW:
```
 με συνισταμένη που πιέζει την επιγονατίδα προς τον μηρό:</p><p style="text-align: center;">\[R = 2F\,\sin\frac{\theta}{2}\]</p><p style="text-align: justify;">όπου \(\theta\) είναι η γωνία κάμψης του γόνατος. Στις 0° η \(R\) μηδενίζεται, στις 60° είναι \(R=F\) και στις 90° \(R\approx 1{,}41\,F\). Το μοντέλο είναι απλοποιημένο: στην πραγματικότητα οι δύο δυνάμεις δεν είναι ακριβώς ίσες.<br />
```
Evidence: The formulas F·cosθ and F·sinθ with θ = flexion angle give 0 vertical force at 90°, against the text above. For two equal forces F whose directions form the angle 180° − θ the resultant is 2F·sin(θ/2): ar5C_calc.py output: 60° → 1.0000, 90° → 1.4142.

OLD:
```
Σήμερα, οι φυσικοθεραπευτές και οι γιατροί χρησιμοποιούν 
```
NEW:
```
Στην εμβιομηχανική χρησιμοποιούνται 
```
Evidence: Not routine in the clinic; it is a research field.

OLD:
```
 για να προβλέψουν τον κίνδυνο πόνου.
```
NEW:
```
 για να εκτιμηθεί η καταπόνηση του γόνατος.
```
Evidence: Pain cannot be predicted from forces alone.

OLD:
```
γωνία βάδισης
```
NEW:
```
γωνία κάμψης
```
Evidence: «γωνία βάδισης» is not a parameter of the text.

OLD:
```
Ο πόνος στα γόνατα δεν είναι τυχαίος· είναι το αποτέλεσμα μιας 
```
NEW:
```
Οι δυνάμεις στο γόνατο ακολουθούν απλούς νόμους 
```
Evidence: False generalisation: knee pain has many medical causes.

OLD:
```
<strong data-end="2843" data-start="2808">ακριβούς μαθηματικής ισορροπίας</strong> που διαταράσσεται.
```
NEW:
```
<strong>της μηχανικής</strong>, αλλά ο πόνος έχει πολλές αιτίες, που μόνο ένας γιατρός μπορεί να ξεχωρίσει.
```
Evidence: Same.

OLD:
```
μπορούμε να προλάβουμε, να αναλύσουμε και να μειώσουμε τον πόνο — με τη δύναμη των Μαθηματικών!
```
NEW:
```
καταλαβαίνουμε γιατί κάποιες κινήσεις καταπονούν το γόνατο περισσότερο. Το άρθρο δεν αντικαθιστά τη συμβουλή γιατρού.
```
Evidence: No promise (rule d).

OLD:
```
είναι και <strong
```
NEW:
```
έχει και μια πλευρά <strong
```
Evidence: Softened.

OLD:
```
>μαθηματικό</strong>
```
NEW:
```
>μηχανική και μαθηματική</strong>
```
Evidence: Agreement.

## 61 — Mega fires: own weather
OLD:
```
<p>
Αυτό δημιουργεί μια ισχυρή ανοδική στήλη αέρα, γνωστή ως <strong>πυροσωρείτης (pyrocumulus)</strong>, ένα σύννεφο που σχηματίζεται πάνω από πολύ μεγάλες πηγές θερμότητας.
</p>
```
NEW:
```
<p>Έτσι σχηματίζεται μια ισχυρή ανοδική στήλη αέρα και καπνού. Όταν η υγρασία της συμπυκνωθεί ψηλά, δημιουργείται ένα σύννεφο που ονομάζεται <strong>πυροσωρείτης (pyrocumulus)</strong>. Στις πιο ακραίες περιπτώσεις εξελίσσεται σε καταιγίδα με κεραυνούς (pyrocumulonimbus).</p>
```
Evidence: The column itself is not the pyrocumulus; the cloud is. https://en.wikipedia.org/w/index.php?title=Flammagenitus_cloud&action=raw : «a flammagenitus, pyrocumulus cloud, or fire cloud, is a dense cumuliform cloud associated with fire»; https://en.wikipedia.org/w/index.php?title=Cumulonimbus_flammagenitus&action=raw : «pyrocumulonimbus … a type of cumulonimbus cloud that forms above a source of heat … the most extreme manifestation».

OLD:
```
μπορεί να συμβεί κάτι εντυπωσιακό:
```
NEW:
```
συμβαίνει και το αντίστροφο:
```
Evidence: Hype word.

OLD:
```
<p>
Ο όρος <strong>mega fire</strong> χρησιμοποιείται για να περιγράψει ακραίες δασικές πυρκαγιές τεράστιας έκτασης και έντασης.
</p>
```
NEW:
```
<p>Ο όρος <strong>mega fire</strong> χρησιμοποιείται για ακραίες δασικές πυρκαγιές τεράστιας έκτασης και έντασης. Δεν υπάρχει ένας ενιαίος επιστημονικός ορισμός· συχνά αναφέρεται ως όριο έκταση 10.000 εκταρίων (100.000 στρεμμάτων).</p>
```
Evidence: https://en.wikipedia.org/w/index.php?title=Megafire&action=raw : «There is no precise scientific definition»; «in the United States and elsewhere, they may be classified beginning at 10,000 hectares».

## 62 — Mega fires: mathematics
OLD:
```
(π.χ. πυροσωρείτες, τα σύννεφα Pyrocumulus)
```
NEW:
```
(π.χ. με πυροσωρείτες, τα σύννεφα pyrocumulus)
```
Evidence: Wording.

OLD:
```
το \(\alpha\) η θερμική διαχυτότητα του καυσίμου,
```
NEW:
```
το \(\alpha\) η θερμική διαχυτότητα,
```
Evidence: In an equation with wind transport the medium is the air–fuel mixture, not the fuel alone.

OLD:
```
Όταν η παραγωγή θερμότητας \(S\) ξεπεράσει ένα κρίσιμο όριο, η φωτιά περνάει σε «εκρηκτική διάδοση» — η ακτινοβολία προθερμαίνει την ύλη σε μεγάλη απόσταση πριν καν φτάσουν οι φλόγες.
```
NEW:
```
Σε ακραίες συνθήκες η ακτινοβολία και ο ζεστός αέρας ξηραίνουν και προθερμαίνουν τη βλάστηση μπροστά από το μέτωπο, ενώ οι καύτρες ανάβουν νέες εστίες πιο μακριά, και η διάδοση επιταχύνεται απότομα.
```
Evidence: No source for a single critical value of S; radiation acts at short range and the long-range mechanism is spotting, https://en.wikipedia.org/w/index.php?title=Wildfire&action=raw : «Spotting can create spot fires as hot embers and firebrands ignite …».

OLD:
```
δεν ακολουθούν την κανονική κατανομή (καμπύλη Gauss), αλλά τον Νόμο των Δυνάμεων (Power Law):
```
NEW:
```
δεν ακολουθούν την κανονική κατανομή (καμπύλη Gauss). Σε πολλές περιοχές προσεγγίζονται καλά από έναν νόμο δύναμης (power law):
```
Evidence: Approximation over a range of sizes; see next edit.

OLD:
```
συνήθως μεταξύ 1,3 και 1,5. Αυτό σημαίνει μαθηματικά ότι το 1% των πυρκαγιών (οι megafires) ευθύνεται για πάνω από το 80–90% των συνολικών καμένων εκτάσεων παγκοσμίως.
```
NEW:
```
μεταξύ 1,3 και 1,5 στα δεδομένα των Malamud, Morein και Turcotte (1998) από τις ΗΠΑ και την Αυστραλία. Αυτό σημαίνει ότι λίγες πολύ μεγάλες πυρκαγιές ευθύνονται για δυσανάλογα μεγάλο μέρος της καμένης έκτασης. Για παράδειγμα, με \(\gamma=1{,}4\) και εκτάσεις από 1 έως 100.000 μονάδες, το μεγαλύτερο 1% των πυρκαγιών καίει περίπου το 64% του συνόλου.
```
Evidence: Exponent range: arXiv 1810.07868 (WebSearch excerpt): «areas burned by wildland fires in the USA and Australia … exponent β ranging from 1.3 to 1.5». The world-wide «80–90%» has no source and does not follow from the exponent: ar5C_calc.py output: share of the top 1% for γ=1.4 and range 1–10⁵: 0.644 (for other ranges between 0.28 and 0.91).

OLD:
```
Για να προβλέψουν αν μια φωτιά θα σβήσει γρήγορα ή θα μετατραπεί σε megafire, οι επιστήμονες χρησιμοποιούν τη
```
NEW:
```
Για να μελετήσουν πότε μια φωτιά σβήνει γρήγορα και πότε εξαπλώνεται, οι επιστήμονες χρησιμοποιούν, μεταξύ άλλων, τη
```
Evidence: Percolation is a theoretical toy model, not an operational forecast.

OLD:
```
η φωτιά «διηθεί» ολόκληρο το δάσος, μετατρεπόμενη σε megafire.
```
NEW:
```
η φωτιά μπορεί να «διηθήσει» το πλέγμα, δηλαδή να το διασχίσει από άκρη σε άκρη.
```
Evidence: Above the threshold the crossing has positive probability, not certainty; it does not burn every cell.

OLD:
```
τις ημέρες ανομβρίας και την ταχύτητα
```
NEW:
```
τη βροχόπτωση και την ταχύτητα
```
Evidence: FWI inputs are temperature, relative humidity, wind speed and 24-hour rain (Natural Resources Canada source-code report, publications.gc.ca Fo133-1-424-eng.pdf, WebSearch excerpt: «Noon temperature (°C), noon relative humidity (%), noon wind speed (km/h), and rainfall in open over previous 24 hours»).

OLD:
```
καθαρά πολυμεταβλητές μαθηματικές συναρτήσεις
```
NEW:
```
συναρτήσεις πολλών μεταβλητών
```
Evidence: Wording.

OLD:
```
καθιστώντας την κατάσβεση πρακτικά αδύνατη.
```
NEW:
```
κάνοντας την κατάσβεση πολύ δύσκολη.
```
Evidence: Overstated.

OLD:
```
Ο βασικός μαθηματικός κανόνας που διαχωρίζει μια κοινή πυρκαγιά από μια megafire αποτυπώνεται μέσω της θεωρίας διήθησης και ενός ορίου έκτασης:
```
NEW:
```
Δεν υπάρχει ένας ενιαίος ορισμός της megafire. Ένα όριο που χρησιμοποιείται στις ΗΠΑ είναι τα 40.000 εκτάρια, δηλαδή 400.000 στρέμματα· αλλού αναφέρονται 10.000 εκτάρια:
```
Evidence: https://en.wikipedia.org/w/index.php?title=Megafire&action=raw : «There is no precise scientific definition … beginning at 10,000 hectares … Another figure used in the United States is 40000 ha». The percolation condition is not part of any definition.

OLD:
```
A \ge 400.000 \text{ στρέμματα} \quad \text{και} \quad p \ge p_c
```
NEW:
```
A \ge 400.000 \text{ στρέμματα}
```
Evidence: Same.

OLD:
```
Όταν οι περιβαλλοντικές συνθήκες ξεπεράσουν το κρίσιμο κατώφλι \(p_c\), η φωτιά παύει να ελέγχεται από τις επίγειες δυνάμεις και καθοδηγείται αποκλειστικά από τους νόμους της θερμοδυναμικής των ρευστών.
```
NEW:
```
Τα μοντέλα δείχνουν γιατί μια μικρή αλλαγή στις συνθήκες (ξηρασία, άνεμος, πυκνότητα της βλάστησης) μπορεί να κάνει μεγάλη διαφορά: κοντά στο κρίσιμο κατώφλι \(p_c\) η φωτιά περνά από το «σβήνει μόνη της» στο «εξαπλώνεται παντού».
```
Evidence: Extinction does not stop at p_c; p_c belongs to the lattice model.

## 64 — 30% chance of rain
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><p data-end="576"
```
NEW:
```
<div><p data-end="576"
```
Evidence: Layout rule: the whole article was inside a div.separator, which the theme breaks into columns.

OLD:
```
πρόκειται για κάτι πιο τεχνικό — βασισμένο σε στατιστική και ιστορικά δεδομένα.
```
NEW:
```
σημαίνει ότι στο συγκεκριμένο σημείο και χρονικό διάστημα υπάρχει 30% πιθανότητα να πέσει μετρήσιμη βροχή.
```
Evidence: The definition was missing. US National Weather Service, https://www.weather.gov/ffc/pop : «the probability that the forecast grid/point in question will receive at least 0.01" of rain».

OLD:
```
) υπολογίζεται ως το γινόμενο δύο παραγόντων:
```
NEW:
```
) μπορεί να γραφτεί ως το γινόμενο δύο παραγόντων:
```
Evidence: https://en.wikipedia.org/w/index.php?title=Probability_of_precipitation&action=raw (PoP = C × A in the older explanation of the NWS); today it comes mostly from ensembles.

OLD:
```
Η πρόβλεψη «30%» βασίζεται σε παρελθούσες ημέρες με παρόμοιες καιρικές συνθήκες: σε 100 τέτοιες περιπτώσεις, τις 30 έβρεξε. Αυτό 
```
NEW:
```
Αν οι προγνώσεις είναι σωστά ρυθμισμένες, τότε από 100 ημέρες με πρόβλεψη «30%» θα βρέξει περίπου στις 30. Αυτό 
```
Evidence: The number comes from model runs (ensembles), not from a list of past similar days; what is true is the calibration statement. ECMWF, https://www.ecmwf.int/en/research/modelling-and-prediction/quantifying-forecast-uncertainty

OLD:
```
αλλά αποτελεί 
```
NEW:
```
αλλά είναι ένας 
```
Evidence: Agreement with the next edit.

OLD:
```
>στατιστικό οδηγό<
```
NEW:
```
>στατιστικός οδηγός<
```
Evidence: Same.

OLD:
```
 βασισμένο σε δορυφορικά δεδομένα, ιστορικά μοντέλα και εμπειρία. Το 30% 
```
NEW:
```
 που στηρίζεται σε μετρήσεις, αριθμητικά μοντέλα και στην εμπειρία των μετεωρολόγων. Το 30% 
```
Evidence: «ιστορικά μοντέλα» wrong; see above.

OLD:
```
<strong data-end="2346" data-start="2289">δεν σημαίνει "μάλλον δε θα βρέξει" ή "θα βρέξει λίγο"</strong> — σημαίνει ότι <strong data-end="2412" data-start="2362">πρέπει να ξέρεις πώς να διαβάζεις την πρόγνωση</strong>.
```
NEW:
```
<strong>δεν σημαίνει ούτε «δεν θα βρέξει» ούτε «θα βρέξει λίγο»</strong>· σημαίνει ότι η βροχή είναι λιγότερο πιθανή από την ξηρασία, αλλά καθόλου απίθανη.
```
Evidence: Contradiction: a few lines above the article says that 20–30% means «μάλλον δε θα βρέξει».

## 65 — J.-L. Lions
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiqtGkEjVvsWEazBvE7blk6pp-r6m0WOUvjME3O55WNYezSM1bBEWb2YtuElFT-RYd62udMB_P-ZRsHP-I55NZsbekSE-J6Lp6puxc0jTpBTqEVYEvRW0w79LXahYa3gA58os4csmdCdUVkYfR_dITpSkhhvEMV2CAt2AU_MZdrlTLKe2K2B79L14RupV0/s1672/%CE%91%CE%BA%CE%B1%CE%B4%CE%B7%CE%BC%CE%B1%CF%8A%CE%BA%CF%8C%20%CE%A0%CE%B1%CE%BD%CF%8C%CF%81%CE%B1%CE%BC%CE%B1%20%CF%84%CE%BF%CF%85%20%CE%96%CE%B1%CE%BA-%CE%9B%CE%BF%CF%85%CE%AF%20%CE%9B%CE%B9%CE%BF%CE%BD%CF%82.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img alt="Επιστημονική απεικόνιση 16:9 αφιερωμένη στον Γάλλο μαθηματικό Jacques-Louis Lions. Αριστερά παρουσιάζεται το ασπρόμαυρο πορτρέτο του, καθισμένου σε γραφείο με μαθηματικά χειρόγραφα και βιβλία. Δεξιά δεσπόζει η Γη με πολύχρωμες ατμοσφαιρικές και ωκεάνιες ροές, υπολογιστικά πλέγματα και αριθμητικές προσομοιώσεις. Μαθηματικές εξισώσεις και διαγράμματα συμβολίζουν τη συμβολή του στις μερικές διαφορικές εξισώσεις, την αριθμητική ανάλυση και τη θεωρία ελέγχου. Κάτω δεξιά εμφανίζεται το λογότυπο eisatopon.gr." border="0" data-original-height="941" data-original-width="1672" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiqtGkEjVvsWEazBvE7blk6pp-r6m0WOUvjME3O55WNYezSM1bBEWb2YtuElFT-RYd62udMB_P-ZRsHP-I55NZsbekSE-J6Lp6puxc0jTpBTqEVYEvRW0w79LXahYa3gA58os4csmdCdUVkYfR_dITpSkhhvEMV2CAt2AU_MZdrlTLKe2K2B79L14RupV0/s1600/%CE%91%CE%BA%CE%B1%CE%B4%CE%B7%CE%BC%CE%B1%CF%8A%CE%BA%CF%8C%20%CE%A0%CE%B1%CE%BD%CF%8C%CF%81%CE%B1%CE%BC%CE%B1%20%CF%84%CE%BF%CF%85%20%CE%96%CE%B1%CE%BA-%CE%9B%CE%BF%CF%85%CE%AF%20%CE%9B%CE%B9%CE%BF%CE%BD%CF%82.png" /></a></div>
```
NEW:
```

```
Evidence: AI-made «portrait» of a real person (Jacques-Louis Lions), books with invented titles on the spines. Real photo: Wikimedia Commons Jacques-Louis_Lions.jpeg («Lions in 1970»).

OLD:
```
Για τον Γάλλο μαθηματικό <strong>Jacques-Louis Lions</strong>,
```
NEW:
```
Για τον Γάλλο μαθηματικό <strong>Jacques-Louis Lions</strong> (1928–2001),
```
Evidence: https://en.wikipedia.org/w/index.php?title=Jacques-Louis_Lions&action=raw : birth 2 May 1928, death 17 May 2001.

OLD:
```
τον αριθμητικό υπολογισμό και τη θεωρία ελέγχου.
```
NEW:
```
την αριθμητική ανάλυση και τη θεωρία ελέγχου. Διηύθυνε το INRIA και ήταν πρόεδρος της γαλλικής υπηρεσίας διαστήματος CNES από το 1984 έως το 1992.
```
Evidence: Same page: «In 1979, he was appointed director of … INRIA»; «director of … CNES from 1984 to 1992» (infobox: President).

OLD:
```
🧩 Μοντελοποίηση, προσομοίωση, έλεγχος
```
NEW:
```
🧩 Μοντελοποίηση, ανάλυση και προσομοίωση, έλεγχος
```
Evidence: Brèves de Maths, 2 Jan 2014: «la combinaison de trois outils conceptuels : la modélisation, l’analyse et la simulation et enfin l’optimisation et le contrôle».

OLD:
```
\[
\text{μοντελοποίηση}
\longrightarrow
\text{προσομοίωση}
\longrightarrow
\text{έλεγχος}
\]
```
NEW:
```
\[
\begin{gathered}
\text{μοντελοποίηση}\\
\downarrow\\
\text{ανάλυση και προσομοίωση}\\
\downarrow\\
\text{βελτιστοποίηση και έλεγχος}
\end{gathered}
\]
```
Evidence: Same source; written vertically so that it fits a 390 px phone.

OLD:
```
Ο Lions υπογράμμιζε ακριβώς αυτή τη σύνδεση:
```
NEW:
```
Τη δεκαετία του 1990 ο Lions, μαζί με τους Roger Temam και Shouhong Wang, έβαλε τις βάσεις μιας μαθηματικής θεωρίας για το σύστημα ωκεανού και ατμόσφαιρας. Η προσέγγισή του δείχνει ακριβώς αυτή τη σύνδεση:
```
Evidence: Same page: «Dans les années 90, avec R. Temam et S. Wang, il pose les jalons d’une théorie mathématique du système océan/atmosphère.»

OLD:
```
Brèves de Maths, «Jacques-Louis Lions et l’étude mathématique de la planète Terre : application d’une trilogie universelle».
```
NEW:
```
<a href="http://www.breves-de-maths.fr/jacques-louis-lions-et-letude-mathematique-de-la-planete-terre-application-dune-trilogie-universelle/" rel="noopener" target="_blank">Jesus Ildefonso Diaz, «Jacques-Louis Lions et l’étude mathématique de la Planète Terre : application d’une trilogie universelle»</a>, Brèves de Maths, 2014.
```
Evidence: The page opens (200) and gives author and date (02/01/2014).

## 66 — Why forecasts miss
OLD:
```
είναι ένα από τα πιο πολύπλοκα και χαοτικά συστήματα στο σύμπαν.
```
NEW:
```
είναι ένα εξαιρετικά πολύπλοκο και χαοτικό σύστημα.
```
Evidence: Unsupported superlative.

OLD:
```
⏱️ ~6 λεπτά ανάγνωσης
```
NEW:
```
🎲 Πιθανότητες
```
Evidence: The text (about 4,000 characters) takes about 3 minutes, not 6.

OLD:
```
πρέπει να ξέρει με απόλυτη
ακρίβεια τι
```
NEW:
```
πρέπει να ξέρει όσο γίνεται
ακριβέστερα τι
```
Evidence: Absolute precision is neither possible nor required.

OLD:
```
«Super-Difficult» Φαινόμενα
```
NEW:
```
δύσκολα φαινόμενα
```
Evidence: English residue.

OLD:
```
πλευράς 10–13 χιλιομέτρων.
```
NEW:
```
πλευράς περίπου 9–13 χιλιομέτρων.
```
Evidence: ECMWF, https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational : «the physics-based ensemble system (9 km)»; GFS 13 km.

OLD:
```
0.5°C στην ανώτερη ατμόσφαιρα
```
NEW:
```
0,5°C στα χαμηλότερα στρώματα της ατμόσφαιρας
```
Evidence: Rain or snow is decided by the temperature between the melting level and the ground, not in the upper atmosphere (https://en.wikipedia.org/w/index.php?title=Rain_and_snow_mixed&action=raw : «when the temperature in the lowest part of the atmosphere is slightly above the freezing point»).

OLD:
```
το τρέχουν π.χ. 50 φορές την ίδια στιγμή
```
NEW:
```
το τρέχουν π.χ. 50 φορές παράλληλα
```
Evidence: ECMWF runs 51 members (same page).

OLD:
```
προσθέτοντας 0.1 βαθμό
```
NEW:
```
προσθέτοντας 0,1 βαθμό
```
Evidence: Greek decimal comma.

OLD:
```
η πρόγνωση είναι «κλειδωμένη».
```
NEW:
```
η πρόγνωση είναι πολύ πιο βέβαιη, όχι όμως σίγουρη.
```
Evidence: Agreement of the members raises the confidence, it does not guarantee the event.

OLD:
```
τότε ο καιρός είναι απολύτως αβέβαιος και η πιθανότητα λάθους τεράστια.
```
NEW:
```
τότε η αβεβαιότητα είναι μεγάλη και η σωστή πρόγνωση είναι «50% πιθανότητα καταιγίδας».
```
Evidence: Probabilistic meaning of 25 of 50 members.

OLD:
```
«διάβασαν» και αποστήθισαν τα ιστορικά δεδομένα του καιρού των τελευταίων δεκαετιών. Έμαθαν
```
NEW:
```
εκπαιδεύτηκαν με τα ιστορικά δεδομένα του καιρού των τελευταίων δεκαετιών και έμαθαν
```
Evidence: They do not memorise. arXiv 2212.12794: «can be trained directly from reanalysis data».

OLD:
```
το AI τη
```
NEW:
```
το GraphCast τη
```
Evidence: Precision: the next numbers refer to this model.

OLD:
```
μέσα σε λίγα δευτερόλεπτα και, σε πολλές περιπτώσεις, με πολύ μεγαλύτερη ακρίβεια στις
5 με 10 ημέρες μπροστά.
```
NEW:
```
σε λιγότερο από ένα λεπτό για 10 ημέρες μπροστά και, σύμφωνα με τους δημιουργούς του, ξεπέρασε
το καλύτερο συμβατικό μοντέλο στο 90% των 1.380 μεγεθών που ελέγχθηκαν.
```
Evidence: arXiv 2212.12794, abstract: «over 10 days at 0.25 degree resolution globally, in under one minute … significantly outperforms the most accurate operational deterministic systems on 90% of 1380 verification targets».

OLD:
```
Όλα τα παραπάνω, όμως, αλλάζουν ριζικά με την είσοδο της Τεχνητής Νοημοσύνης.
```
NEW:
```
Η Τεχνητή Νοημοσύνη αλλάζει γρήγορα την εικόνα. Από το 2025 το Ευρωπαϊκό Κέντρο ECMWF χρησιμοποιεί επιχειρησιακά και δικό του σύστημα AI (AIFS), δίπλα στο φυσικό μοντέλο.
```
Evidence: Same ECMWF page: single version operational «at the end of February» 2025, ensemble version 1 July 2025; the physics-based system «remains indispensable». The three difficulties (local storms, snow, relief) do not disappear: AIFS ENS runs at 31 km.

OLD:
```
μόλις προσπάθησε
να λύσει ένα από τα δυσκολότερα μαθηματικά προβλήματα του πλανήτη!
```
NEW:
```
μόλις προσπάθησε
να λύσει ένα πολύ δύσκολο μαθηματικό πρόβλημα.
```
Evidence: Unsupported superlative.

## 67 — Tornadoes
OLD:
```
Φυσικμαθηματικής
```
NEW:
```
Φυσικομαθηματικής
```
Evidence: Typo.

OLD:
```
alt="🌀 Μαθηματικά στην Καρδιά της Καταιγίδας: Πώς οι Εξισώσεις Προβλέπουν Ανεμοστρόβιλους"
```
NEW:
```
alt="Ανεμοστρόβιλος με χοάνη που φτάνει στο έδαφος πάνω από χωράφια"
```
Evidence: Alt describes what is seen.

OLD:
```
πώς τα μαθηματικά προβλέπουν ακραία καιρικά φαινόμενα όπως οι ανεμοστρόβιλοι.
```
NEW:
```
πώς τα μαθηματικά βοηθούν στην πρόβλεψη ακραίων καιρικών φαινομένων όπως οι ανεμοστρόβιλοι.
```
Evidence: The place and time of a single tornado cannot be predicted hours ahead.

OLD:
```
θα χτυπήσει ένας ανεμοστρόβιλος;
```
NEW:
```
είναι πιθανό να χτυπήσει ένας ανεμοστρόβιλος;
```
Evidence: Same.

OLD:
```
<p data-end="1405" data-start="1379"><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ρ</mi></mrow><annotation encoding="application/x-tex">\rho</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">ρ</span></span></span></span>: πυκνότητα αέρα
```
NEW:
```
<p style="text-align: justify;">\(\rho\): πυκνότητα αέρα</p>
</li>
<li>
<p style="text-align: justify;">\(\nu\): κινηματικό ιξώδες
```
Evidence: The KaTeX fallback printed ρ twice; the symbol ν of the formula was not explained.

OLD:
```
Οι υπερυπολογιστές της NASA και της NOAA κάνουν 
```
NEW:
```
Οι δύο υπερυπολογιστές πρόγνωσης της NOAA στις ΗΠΑ κάνουν ο καθένας πάνω από 
```
Evidence: See next edit.

OLD:
```
>δισεκατομμύρια υπολογισμούς<
```
NEW:
```
>12 τετράκις εκατομμύρια πράξεις<
```
Evidence: «Billions per day» is wrong by many orders (any phone does more). NOAA, June 2022: Dogwood and Cactus «operate at a speed of 12.1 petaflops» each (datacenterdynamics.com, WebSearch excerpt; 14.5 petaflops after the 2023 upgrade) = 12.1·10¹⁵ per second.

OLD:
```
 την ημέρα, εφαρμόζοντας
```
NEW:
```
 το δευτερόλεπτο, εφαρμόζοντας
```
Evidence: Same.

OLD:
```
<ul data-end="2272" data-start="2151">
<li data-end="2223" data-start="2151">
<p data-end="2223" data-start="2153" style="text-align: justify;">20% πιθανότητα εμφάνισης EF2 ανεμοστρόβιλου σε ακτίνα 50 χιλιομέτρων</p>
</li>
<li data-end="2272" data-start="2224">
<p data-end="2272" data-start="2226" style="text-align: justify;">5% πιθανότητα για EF4 ή δυνατότερο φαινόμενο</p>
</li>
</ul>
```
NEW:
```
<ul>
<li><p style="text-align: justify;">10% πιθανότητα να εμφανιστεί ανεμοστρόβιλος σε απόσταση έως 25 μίλια (περίπου 40 χιλιόμετρα) από ένα σημείο.</p></li>
</ul>
```
Evidence: Invented examples. The US Storm Prediction Center gives probabilities «of one or more events occurring within 25 miles of a point during the outlook period», https://www.spc.noaa.gov/misc/about.html ; it does not issue percentages for EF4. 25 mi = 40.2 km.

OLD:
```
μαθηματική προσομοίωση και τρέχουσες παρατηρήσεις.
```
NEW:
```
μαθηματική προσομοίωση, τρέχουσες παρατηρήσεις και στην κρίση του μετεωρολόγου.
```
Evidence: Same page: «subjective probabilities. The forecaster makes their best estimate».

OLD:
```
Χωρίς αυτά, δεν θα μπορούσαμε να προειδοποιήσουμε έγκαιρα τις κοινότητες ή να εκκενώσουμε περιοχές.
```
NEW:
```
Χωρίς αυτά, θα ήταν πολύ πιο δύσκολο να προειδοποιηθούν έγκαιρα οι κάτοικοι.
```
Evidence: For tornadoes the advice is shelter, the warning comes minutes ahead; evacuation is not the usual measure.

## 70 — Black or white clothes
OLD:
```
Έρευνες με θερμογραφικές κάμερες έχουν δείξει ότι τα λευκά ρούχα μένουν πιο δροσερά σε σχέση με τα μαύρα, τα οποία θερμαίνονται περισσότερο.
```
NEW:
```
Αν μετρήσουμε στον ήλιο δύο ίδια μπλουζάκια, η επιφάνεια του μαύρου ζεσταίνεται περισσότερο από την επιφάνεια του λευκού.
```
Evidence: «Έρευνες με θερμογραφικές κάμερες» without a source; the fact itself follows from the higher absorption of black.

OLD:
```
Το μαύρο ύφασμα απορροφά τη θερμότητα, αλλά επειδή είναι φαρδύ και χοντρό, η θερμότητα δεν φτάνει στο δέρμα. Επιπλέον, τα φαρδιά μαύρα ρούχα ενισχύουν την κυκλοφορία του αέρα και επιτρέπουν τη δροσερή αναπνοή του δέρματος.
```
NEW:
```
Μια μικρή μελέτη στο περιοδικό Nature (1980) μέτρησε ότι ένας Βεδουίνος δέχεται την ίδια θερμότητα είτε φορά μαύρη είτε λευκή ρόμπα: η επιπλέον θερμότητα που απορροφά το μαύρο ύφασμα χάνεται πριν φτάσει στο δέρμα, καθώς η ρόμπα είναι φαρδιά και ο αέρας κυκλοφορεί από κάτω. Άρα το μαύρο δεν δροσίζει περισσότερο· απλώς, σε φαρδύ ρούχο, το χρώμα παίζει μικρό ρόλο.
```
Evidence: Shkolnik, Taylor, Finch & Borut, Nature 283, 373 (1980), https://www.nature.com/articles/283373a0 : «the amount of heat gained by a Bedouin exposed to the hot desert is the same whether he wears a black or a white robe. The additional heat absorbed by the black robe was lost before it reached the skin.»

OLD:
```
<p data-end="1790" data-start="1732" style="text-align: justify;"><strong data-end="1753" data-start="1732">Λινό και βαμβάκι:</strong> Αναπνεύσιμα, αλλά στεγνώνουν αργά.</p>
```
NEW:
```
<p data-end="1790" data-start="1732" style="text-align: justify;"><strong>Λινό και βαμβάκι:</strong> Αφήνουν τον αέρα να περνά και απορροφούν τον ιδρώτα, αλλά το βαμβάκι κρατά την υγρασία και στεγνώνει αργά.</p>
```
Evidence: Cotton takes up about 8% moisture, polyester 0.4% (US patent 4307152, WebSearch excerpt); cotton dries more slowly (0.13 against 0.30–0.35 g/h).

OLD:
```
<p data-end="1901" data-start="1793" style="text-align: justify;"><strong data-end="1820" data-start="1793">Πολυεστέρας και νάιλον:</strong> Στεγνώνουν γρήγορα και απορροφούν την υγρασία, αλλά μπορεί να διατηρούν οσμές.</p>
```
NEW:
```
<p data-end="1901" data-start="1793" style="text-align: justify;"><strong>Πολυεστέρας και νάιλον:</strong> Απορροφούν ελάχιστη υγρασία και στεγνώνουν γρήγορα, αλλά μπορεί να κρατούν οσμές.</p>
```
Evidence: The article said that they absorb moisture; the opposite is true (0.4%, same source).

OLD:
```
<p data-end="2005" data-start="1904" style="text-align: justify;"><strong data-end="1921" data-start="1904">Φυσικά υλικά:</strong> Είναι προτιμότερα γιατί βοηθούν την αναπνοή του δέρματος και μειώνουν την εφίδρωση.</p>
```
NEW:
```
<p data-end="2005" data-start="1904" style="text-align: justify;"><strong>Ύφανση:</strong> Σε κάθε υλικό μετρά και η ύφανση: ένα αραιό, ελαφρύ ύφασμα αερίζεται καλύτερα από ένα πυκνό.</p>
```
Evidence: «Natural materials reduce sweating» has no source and repeats the first bullet.

OLD:
```
Φόρα μία στρώση ρούχων για να διευκολύνεις
```
NEW:
```
Φόρα μία μόνο στρώση ρούχων για να διευκολύνεις
```
Evidence: Wording.

OLD:
```
με καπέλο και αντηλιακό.
```
NEW:
```
με καπέλο και αντηλιακό. Τα σκούρα ή έντονα χρώματα προστατεύουν καλύτερα από την UV απ’ ό,τι τα ανοιχτά, γι’ αυτό ένα λεπτό λευκό μπλουζάκι δεν αρκεί για πολλές ώρες στον ήλιο.
```
Evidence: Skin Cancer Foundation, https://www.skincancer.org/skin-cancer-prevention/sun-protection/sun-protective-clothing/ : «Dark or bright colors keep UV rays from reaching your skin by absorbing them … these colors offer better protection than lighter shades.»

OLD:
```
Με αυτά τα tips θα μπορείς να μένεις δροσερός και άνετος ακόμα και τις πιο καυτές μέρες του καλοκαιριού!
```
NEW:
```
Στον καύσωνα πιο σημαντικά από το χρώμα των ρούχων είναι η σκιά, το νερό και η αποφυγή των μεσημεριανών ωρών.
```
Evidence: Promise removed (rule d); standard heat advice (WHO, Heat and health, https://www.who.int/news-room/fact-sheets/detail/climate-change-heat-and-health ).

OLD:
```
>Λευκό vs Μαύρο:
```
NEW:
```
>Λευκό ή μαύρο:
```
Evidence: English residue.

## 71 — Oxygen
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj4wk2F1Pxmvid4dgpByhWSNbqSmq1mawJh0r74m1yLzacY19Rc4HlYvBSp0KkrUyudUtJ9vhdmk7EoKk7Ry7_wwtPPTawBKHyhI_VzTnvMg0NVn1TPltduF3gjgpwOlDdJ4l5iNcv5On0ovCxirXQgy3I7Mg8Kf5dK3jf14r3DFYgm2gY2_aey9G6LGPU/s600/2399e49e-47e7-487d-86d1-4e18715e3df8.jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:600px;max-width:100%;" border="0" data-original-height="600" data-original-width="600" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj4wk2F1Pxmvid4dgpByhWSNbqSmq1mawJh0r74m1yLzacY19Rc4HlYvBSp0KkrUyudUtJ9vhdmk7EoKk7Ry7_wwtPPTawBKHyhI_VzTnvMg0NVn1TPltduF3gjgpwOlDdJ4l5iNcv5On0ovCxirXQgy3I7Mg8Kf5dK3jf14r3DFYgm2gY2_aey9G6LGPU/s1600/2399e49e-47e7-487d-86d1-4e18715e3df8.jpg" /></a></div>
```
NEW:
```

```
Evidence: AI picture with a garbled, mirrored «O2» («OS»). Replaced by the figure below.

OLD:
```
Οι επιστήμονες προβλέπουν το μέλλον της ατμόσφαιρας και το τέλος της ζωής όπως τη γνωρίζουμε
```
NEW:
```
Πόσο θα κρατήσει η ατμόσφαιρα με οξυγόνο
```
Evidence: Shorter, sober heading.

OLD:
```
Σύμφωνα με νέα μελέτη στο περιοδικό
```
NEW:
```
Σύμφωνα με μελέτη του 2021 στο περιοδικό
```
Evidence: Published 1 March 2021. Ozaki & Reinhard, Nature Geoscience 14 (2021), https://www.nature.com/articles/s41561-021-00693-5 : «the mean future lifespan of Earth’s atmosphere, with oxygen levels more than 1% of the present atmospheric level, is 1.08 ± 0.14 billion years (1σ)»; «dropping sharply»; «terminally CO2-limited biospheres and rapid atmospheric deoxygenation».

OLD:
```
(Ινστιτούτο Τεχνολογίας της Georgia, ΗΠΑ)
```
NEW:
```
(Georgia Tech, ΗΠΑ)
```
Evidence: Name.

OLD:
```
 θα γίνει αδύνατη.</p>
```
NEW:
```
 θα γίνει αδύνατη.</p><figure style="margin: 18px auto; max-width: 600px; text-align: center;"><svg aria-label="Άξονας χρόνου: σήμερα στο 0, η εκτίμηση 1,08 δισεκατομμύρια χρόνια και γύρω της η ζώνη από 0,94 έως 1,22." role="img" style="display: block; height: auto; max-width: 100%; width: 100%;" viewBox="0 0 480 220" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="480" height="220" fill="#ffffff"></rect><line x1="40" y1="110" x2="460" y2="110" stroke="#546e7a" stroke-width="3"></line><rect x="322" y="92" width="84" height="36" fill="#ffcc80"></rect><line x1="364" y1="84" x2="364" y2="136" stroke="#c62828" stroke-width="4"></line><circle cx="40" cy="110" r="8" fill="#1565c0"></circle><text x="40" y="80" font-family="Arial, sans-serif" font-size="16" text-anchor="start" fill="#37474f">σήμερα</text><text x="364" y="72" font-family="Arial, sans-serif" font-size="20" text-anchor="middle" fill="#c62828">1,08</text><text x="322" y="152" font-family="Arial, sans-serif" font-size="16" text-anchor="middle" fill="#37474f">0,94</text><text x="406" y="152" font-family="Arial, sans-serif" font-size="16" text-anchor="middle" fill="#37474f">1,22</text><text x="150" y="152" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">οξυγόνο πάνω από 1%</text><text x="150" y="170" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">του σημερινού</text><text x="250" y="204" font-family="Arial, sans-serif" font-size="16" text-anchor="middle" fill="#37474f">δισεκατομμύρια χρόνια από σήμερα</text></svg><figcaption style="color: #546e7a; font-size: 0.9em; margin-top: 8px;">Η εκτίμηση των Ozaki και Reinhard: 1,08 ± 0,14 δισεκατομμύρια χρόνια (μία τυπική απόκλιση).</figcaption></figure>
```
Evidence: Figure with the numbers of the paper. Ozaki & Reinhard, Nature Geoscience 14 (2021), https://www.nature.com/articles/s41561-021-00693-5 : «the mean future lifespan of Earth’s atmosphere, with oxygen levels more than 1% of the present atmospheric level, is 1.08 ± 0.14 billion years (1σ)»; «dropping sharply»; «terminally CO2-limited biospheres and rapid atmospheric deoxygenation».

OLD:
```
Αυτή η θερμότητα θα επηρεάσει τη 
```
NEW:
```
Η θέρμανση θα επιταχύνει την αποσάθρωση των πετρωμάτων, που δεσμεύει διοξείδιο του άνθρακα, και θα αλλάξει τη 
```
Evidence: The missing link why CO₂ falls: carbonate–silicate cycle. Ozaki & Reinhard, Nature Geoscience 14 (2021), https://www.nature.com/articles/s41561-021-00693-5 : «the mean future lifespan of Earth’s atmosphere, with oxygen levels more than 1% of the present atmospheric level, is 1.08 ± 0.14 billion years (1σ)»; «dropping sharply»; «terminally CO2-limited biospheres and rapid atmospheric deoxygenation».

OLD:
```
 της ατμόσφαιρας και θα αλλάξει τους 
```
NEW:
```
 της ατμόσφαιρας και τους 
```
Evidence: Agreement.

OLD:
```
Χωρίς φυτά, χωρίς οξυγόνο — και χωρίς ζωή.
```
NEW:
```
Χωρίς φυτά δεν ανανεώνεται το οξυγόνο. Τα μικρόβια που ζουν χωρίς οξυγόνο θα μπορούσαν να επιβιώσουν.
```
Evidence: «χωρίς ζωή» is wrong. EurekAlert 825455 (WebSearch excerpt): Ozaki expects «a world of anaerobic life forms».

OLD:
```
<p data-end="1541" data-start="1339">Η Γη θα επιστρέψει σε μια <strong data-end="1388" data-start="1365">αρχέγονη ατμόσφαιρα</strong>: πλούσια σε <strong data-end="1412" data-start="1401">μεθάνιο</strong> και <strong data-end="1442" data-start="1417">διοξείδιο του άνθρακα</strong>, όπως ήταν πριν από δισεκατομμύρια χρόνια, στην εποχή πριν την εμφάνιση των πολύπλοκων οργανισμών.</p>
```
NEW:
```
<p data-end="1541" data-start="1339">Η Γη θα αποκτήσει μια ατμόσφαιρα που θυμίζει την <strong>αρχέγονη</strong>: πολύ περισσότερο <strong>μεθάνιο</strong>, λίγο <strong>διοξείδιο του άνθρακα</strong> και χωρίς στρώμα όζοντος, όπως πριν από δισεκατομμύρια χρόνια, πριν εμφανιστούν οι πολύπλοκοι οργανισμοί.</p>
```
Evidence: The article said «rich in CO₂», against the study and against its own previous paragraph. Ozaki, EurekAlert 825455 (WebSearch excerpt): «elevated methane, low-levels of CO2, and no ozone layer».

OLD:
```
Το αποτέλεσμα έδειξε πως, σε περίπου 
```
NEW:
```
Έτρεξαν το μοντέλο περισσότερες από 400.000 φορές, αλλάζοντας τις παραμέτρους. Το αποτέλεσμα έδειξε πως, σε περίπου 
```
Evidence: EurekAlert 825455 (WebSearch excerpt): «ran the simulation more than 400,000 times».

OLD:
```
<p data-end="1966" data-start="1889">Αν χρησιμοποιήσουμε έναν απλοποιημένο εκθετικό τύπο με βάση τα δεδομένα τους:</p><p>












<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>O</mi><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo><mo>=</mo><msub><mi>O</mi><mn>0</mn></msub><mo>⋅</mo><msup><mi>e</mi><mrow><mo>−</mo><mi>k</mi><mi>t</mi></mrow></msup></mrow><annotation encoding="application/x-tex">O(t) = O_0 \cdot e^{-kt}</annotation></semantics></math></span></span></span></p><p data-end="2005" data-start="2000">όπου:</p><ul data-end="2176" data-start="2006">
<li data-end="2048" data-start="2006">
<p data-end="2048" data-start="2008"><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>O</mi><mn>0</mn></msub></mrow><annotation encoding="application/x-tex">O_0</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>: τα σημερινά επίπεδα οξυγόνου,</p>
</li>
<li data-end="2089" data-start="2049">
<p data-end="2089" data-start="2051"><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi></mrow><annotation encoding="application/x-tex">t</annotation></semantics></math></span></span>: χρόνος σε δισεκατομμύρια έτη,</p>
</li>
<li data-end="2176" data-start="2090">
<p data-end="2176" data-start="2092"><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>≈</mo><mn>4.6</mn></mrow><annotation encoding="application/x-tex">k ≈ 4.6</annotation></semantics></math></span></span>&nbsp;(ρυθμός μείωσης λόγω ηλιακής φωτεινότητας και θερμοκρασιακής μεταβολής),</p>
</li>
</ul><p data-end="2317" data-start="2178">τότε, για <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">t = 1</annotation></semantics></math></span></span>, παίρνουμε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>O</mi><mo stretchy="false">(</mo><mn>1</mn><mo stretchy="false">)</mo><mo>≈</mo><mn>0.01</mn><msub><mi>O</mi><mn>0</mn></msub></mrow><annotation encoding="application/x-tex">O(1) ≈ 0.01O_0</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>. Δηλαδή, σχεδόν <strong data-end="2263" data-start="2244">ολική εξαφάνιση</strong> του οξυγόνου σε χρονική κλίμακα δισεκατομμυρίων ετών.</p>
```
NEW:
```
<p style="text-align: justify;">Η μείωση δεν θα είναι ομαλή. Το μοντέλο δείχνει ότι το οξυγόνο θα μείνει ψηλά για πολύ καιρό και μετά θα πέσει <strong>απότομα</strong>. Η εκτίμηση έχει αβεβαιότητα περίπου ±140 εκατομμύρια χρόνια.</p>
```
Evidence: The formula O(t) = O₀e^(−kt) with k ≈ 4.6 is not in the paper: k is just ln 100 = 4.605 (ar5C_calc.py output: 4.60517), chosen to give 1% at t = 1, and an exponential fall contradicts the result («dropping sharply»). Ozaki & Reinhard, Nature Geoscience 14 (2021), https://www.nature.com/articles/s41561-021-00693-5 : «the mean future lifespan of Earth’s atmosphere, with oxygen levels more than 1% of the present atmospheric level, is 1.08 ± 0.14 billion years (1σ)»; «dropping sharply»; «terminally CO2-limited biospheres and rapid atmospheric deoxygenation».

OLD:
```
οποιαδήποτε μεταβολή στον Ήλιο μπορεί να ανατρέψει όλο το οικοσύστημα.
```
NEW:
```
μια μεγάλη και μόνιμη μεταβολή στον Ήλιο μπορεί να ανατρέψει ολόκληρο το οικοσύστημα.
```
Evidence: «Any change» is false (the 11-year cycle does not do so).

## 72 — Carbon-14
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiCs8lomJ4GofBNBxjmMemyVvYBhtVJO2clyH9f_gx0UOlNbAD0erQGnB540sLsso9sdVdor9dMLR114NxjtuEOf3Sa6WiiGYDUt8BX2phR8u5XoA6z48uwjx4pdXs48chsgkNKsAxePGLj-4DBW0pytLpkW9IrAW3eN3_-TK5rmUyeXXDrQlII8xdgLT8/s600/cc52431f-5b40-40a7-8011-2902ce8a4f04.jpg" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:600px;max-width:100%;" border="0" data-original-height="600" data-original-width="600" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiCs8lomJ4GofBNBxjmMemyVvYBhtVJO2clyH9f_gx0UOlNbAD0erQGnB540sLsso9sdVdor9dMLR114NxjtuEOf3Sa6WiiGYDUt8BX2phR8u5XoA6z48uwjx4pdXs48chsgkNKsAxePGLj-4DBW0pytLpkW9IrAW3eN3_-TK5rmUyeXXDrQlII8xdgLT8/s1600/cc52431f-5b40-40a7-8011-2902ce8a4f04.jpg" /></a></div>
```
NEW:
```

```
Evidence: AI picture of an excavation in a forest that has nothing to do with Ötzi (found in ice at 3,210 m) or with the method; replaced below by the decay curve.

OLD:
```
οι αρχαιολόγοι ανακάλυψαν μια 
```
NEW:
```
δύο Γερμανοί πεζοπόροι, η Έρικα και ο Χέλμουτ Ζίμον, βρήκαν στον πάγο μια 
```
Evidence: https://en.wikipedia.org/w/index.php?title=%C3%96tzi&action=raw : «Ötzi was discovered on 19 September 1991 by German tourists Helmut and Erika Simon»; «c. 3275 BC – 3230 BC»; «around 3230 BCE, Ötzi was about 45 years old».

OLD:
```
>3300 π.Χ.<
```
NEW:
```
>3250 π.Χ.<
```
Evidence: https://en.wikipedia.org/w/index.php?title=%C3%96tzi&action=raw : «Ötzi was discovered on 19 September 1991 by German tourists Helmut and Erika Simon»; «c. 3275 BC – 3230 BC»; «around 3230 BCE, Ötzi was about 45 years old».

OLD:
```
>ο Άνθρωπος του Ότζι<
```
NEW:
```
>Ότζι (Ötzi)<
```
Evidence: The name is Ötzi, from the Ötztal Alps; «the man of Ötzi» is wrong. https://en.wikipedia.org/w/index.php?title=%C3%96tzi&action=raw : «Ötzi was discovered on 19 September 1991 by German tourists Helmut and Erika Simon»; «c. 3275 BC – 3230 BC»; «around 3230 BCE, Ötzi was about 45 years old».

OLD:
```
ότι στην ατμόσφαιρα υπάρχουν δύο σταθερές μορφές άνθρακα:
```
NEW:
```
ότι ο άνθρακας της ατμόσφαιρας δεν είναι όλος ίδιος. Για τη χρονολόγηση μετρούν δύο ισότοπα:
```
Evidence: ¹⁴C is radioactive, not stable; the article says so two lines below. Stable are ¹²C and ¹³C, https://en.wikipedia.org/w/index.php?title=Radiocarbon_dating&action=raw

OLD:
```
με 6 πρωτόνια και 6 νετρόνια, και
```
NEW:
```
με 6 πρωτόνια και 6 νετρόνια, που είναι σταθερός, και
```
Evidence: Same.

OLD:
```
με δύο επιπλέον νετρόνια — ένας 
```
NEW:
```
με δύο επιπλέον νετρόνια — ένα 
```
Evidence: Gender.

OLD:
```
>ραδιενεργός ισότοπος<
```
NEW:
```
>ραδιενεργό ισότοπο<
```
Evidence: Gender (το ισότοπο).

OLD:
```
🔹 Ο «ρολόι» του άνθρακα
```
NEW:
```
🔹 Το «ρολόι» του άνθρακα
```
Evidence: Gender.

OLD:
```
με άζωτο.<br
```
NEW:
```
με τα άτομα του αζώτου.<br
```
Evidence: Wording.

OLD:
```
η «μισή ζωή»
```
NEW:
```
ο χρόνος ημιζωής
```
Evidence: Term.

OLD:
```
<p>


<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>t</mi><mrow><mn>1</mn><mi mathvariant="normal">/</mi><mn>2</mn></mrow></msub><mo>=</mo><mn>5730</mn><mrow><mtext>&nbsp;</mtext><mover accent="true"><mtext>ε</mtext><mo>ˊ</mo></mover><mtext>τη.</mtext></mrow></mrow><annotation encoding="application/x-tex">t_{1/2} = 5730 \text{ έτη.}</annotation></semantics></math></span></span></span></p>
```
NEW:
```
<p style="text-align: center;">\[t_{1/2} = 5730 \text{ έτη.}\]</p><figure style="margin: 18px auto; max-width: 600px; text-align: center;"><svg aria-label="Φθίνουσα εκθετική καμπύλη του άνθρακα-14 με σημεία στα 5730, 11460, 17190 και 22920 χρόνια, όπου απομένει 50%, 25%, 12,5% και 6,25%." role="img" style="display: block; height: auto; max-width: 100%; width: 100%;" viewBox="0 0 480 288" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="480" height="288" fill="#ffffff"></rect><line x1="56" y1="230" x2="470" y2="230" stroke="#90a4ae" stroke-width="1.5"></line><line x1="56" y1="230" x2="56" y2="25" stroke="#90a4ae" stroke-width="1.5"></line><text x="50" y="40" font-family="Arial, sans-serif" font-size="15" text-anchor="end" fill="#37474f">100%</text><text x="50" y="137.5" font-family="Arial, sans-serif" font-size="15" text-anchor="end" fill="#37474f">50%</text><text x="50" y="186.25" font-family="Arial, sans-serif" font-size="15" text-anchor="end" fill="#37474f">25%</text><line x1="137.857" y1="230" x2="137.857" y2="132.5" stroke="#b0bec5" stroke-width="1.5" stroke-dasharray="4 4"></line><circle cx="137.9" cy="132.5" r="5" fill="#c62828"></circle><text x="137.857" y="250" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">5.730</text><line x1="219.714" y1="230" x2="219.714" y2="181.25" stroke="#b0bec5" stroke-width="1.5" stroke-dasharray="4 4"></line><circle cx="219.7" cy="181.2" r="5" fill="#c62828"></circle><text x="219.714" y="250" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">11.460</text><line x1="301.571" y1="230" x2="301.571" y2="205.625" stroke="#b0bec5" stroke-width="1.5" stroke-dasharray="4 4"></line><circle cx="301.6" cy="205.6" r="5" fill="#c62828"></circle><text x="301.571" y="250" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">17.190</text><line x1="383.429" y1="230" x2="383.429" y2="217.812" stroke="#b0bec5" stroke-width="1.5" stroke-dasharray="4 4"></line><circle cx="383.4" cy="217.8" r="5" fill="#c62828"></circle><text x="383.429" y="250" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">22.920</text><polyline points="56,35 61.7,44.2 67.4,53 73.1,61.3 78.9,69.3 84.6,76.9 90.3,84.1 96,91 101.7,97.6 107.4,103.8 113.1,109.8 118.9,115.5 124.6,120.9 130.3,126 136,131 141.7,135.6 147.4,140.1 153.1,144.3 158.9,148.4 164.6,152.2 170.3,155.9 176,159.4 181.7,162.7 187.4,165.9 193.1,168.9 198.9,171.8 204.6,174.6 210.3,177.2 216,179.7 221.7,182.1 227.4,184.3 233.1,186.5 238.9,188.5 244.6,190.5 250.3,192.4 256,194.1 261.7,195.8 267.4,197.5 273.1,199 278.9,200.5 284.6,201.9 290.3,203.2 296,204.4 301.7,205.7 307.4,206.8 313.1,207.9 318.9,208.9 324.6,209.9 330.3,210.9 336,211.8 341.7,212.6 347.4,213.5 353.1,214.2 358.9,215 364.6,215.7 370.3,216.4 376,217 381.7,217.6 387.4,218.2 393.1,218.8 398.9,219.3 404.6,219.8 410.3,220.3 416,220.8 421.7,221.2 427.4,221.6 433.1,222 438.9,222.4 444.6,222.7 450.3,223.1 456,223.4" fill="none" stroke="#1565c0" stroke-width="3" stroke-linejoin="round"></polyline><text x="262" y="276" font-family="Arial, sans-serif" font-size="15" text-anchor="middle" fill="#37474f">χρόνια μετά τον θάνατο</text><text x="300" y="60" font-family="Arial, sans-serif" font-size="16" text-anchor="middle" fill="#37474f">ποσοστό ¹⁴C που απομένει</text></svg><figcaption style="color: #546e7a; font-size: 0.9em; margin-top: 8px;">Κάθε 5.730 χρόνια το ποσοστό του ¹⁴C που απομένει πέφτει στο μισό: 50%, 25%, 12,5%, 6,25%.</figcaption></figure>
```
Evidence: The MathML version of «έτη» puts the accent beside the letter; figure computed from N/N₀ = 2^(−t/5730).

OLD:
```
από ένα απολίθωμα.
```
NEW:
```
από ένα αρχαίο εύρημα.
```
Evidence: Fossils are far beyond the range of the method (about 50,000 years).

OLD:
```
>1.3×10⁻¹²<
```
NEW:
```
>1,2×10⁻¹²<
```
Evidence: ar5C_calc.py output: with 1.2·10⁻¹²: N₀ = 6.0166·10¹⁰ atoms, R₀ = 13.84 per minute; with 1.3·10⁻¹² they would be 6.52·10¹⁰ and 14.99, not the «6×10¹⁰» and «13» of the text.

OLD:
```
<p>


<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>R</mi><mn>0</mn></msub><mo>=</mo><mi>λ</mi><msub><mi>N</mi><mn>0</mn></msub><mo>≈</mo><mn>13</mn><mrow><mtext>&nbsp;διασπ</mtext><mover accent="true"><mtext>α</mtext><mo>ˊ</mo></mover><mtext>σεις&nbsp;το&nbsp;λεπτ</mtext><mover accent="true"><mtext>ο</mtext><mo>ˊ</mo></mover><mtext>.</mtext></mrow></mrow><annotation encoding="application/x-tex">R_0 = λ N_0 ≈ 13 \text{ διασπάσεις το λεπτό.}</annotation></semantics></math></span></span></span></p>
```
NEW:
```
<p style="text-align: center;">\[R_0 = \lambda N_0 \approx 14 \text{ διασπάσεις το λεπτό.}\]</p>
```
Evidence: ar5C_calc.py output: λN₀ = 13.84 decays per minute.

OLD:
```
<p data-end="2002" data-start="1941">Αν σήμερα μετράμε μόνο <strong data-end="1988" data-start="1964">1 διάσπαση ανά λεπτό</strong>, τότε η σχέση</p><p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>R</mi><mo>=</mo><msub><mi>R</mi><mn>0</mn></msub><msup><mi>e</mi><mrow><mo>−</mo><mi>λ</mi><mi>t</mi></mrow></msup></mrow><annotation encoding="application/x-tex">R = R_0 e^{-\lambda t}</annotation></semantics></math></span></span></span></p><p data-end="2114" data-start="2032">δίνει ηλικία περίπου <strong data-end="2070" data-start="2053">25.000 χρόνια</strong> — η εποχή των πρώτων ανθρώπινων πολιτισμών.</p>
```
NEW:
```
<p style="text-align: justify;">Αν σήμερα μετράμε μόνο <strong>1 διάσπαση ανά λεπτό</strong>, τότε λύνουμε ως προς τον χρόνο:</p><p style="text-align: center;">\[t = \frac{1}{\lambda}\ln\frac{R_0}{R} = \frac{5730}{\ln 2}\,\ln 14\]</p><p style="text-align: justify;">Βγαίνει ηλικία περίπου <strong>22.000 χρόνια</strong>, δηλαδή η εποχή των παγετώνων, πολύ πριν από τους πρώτους πολιτισμούς.</p>
```
Evidence: «25.000 χρόνια» is wrong: ar5C_calc.py output: ln(14)/λ = 21816 years. 22,000 years ago is the Last Glacial Maximum, not «the first human civilisations».

OLD:
```
Αν, για παράδειγμα, η αναλογία ¹⁴C μειωνόταν 
```
NEW:
```
Αν, για παράδειγμα, η αναλογία ¹⁴C στην ατμόσφαιρα ήταν στο παρελθόν μικρότερη 
```
Evidence: Sign made clear, see next edit.

OLD:
```
 στο παρελθόν, η εκτιμώμενη ηλικία ενός δείγματος θα 
```
NEW:
```
 όσο πάμε προς τα πίσω, και εμείς τη θεωρούσαμε σταθερή, η ηλικία ενός δείγματος θα 
```
Evidence: A smaller initial ratio means less ¹⁴C today, so the sample looks older: t_est = τ·ln(R_today/R) > t. With the old wording («falling in the past») the opposite reading is equally possible.

OLD:
```
τότε η ηλικία θα ταλαντωνόταν γύρω από την πραγματική τιμή — μια περιοδική «αναπνοή» του χρονολογικού ρολογιού της Γης.
```
NEW:
```
τότε η υπολογισμένη ηλικία θα ταλαντωνόταν γύρω από την πραγματική τιμή, με σφάλμα έως περίπου 400 χρόνια.
```
Evidence: ar5C_calc.py output: τ·ln(1.05) = 403 and −τ·ln(0.95) = 424 years.

OLD:
```
Κάθε μόριο άνθρακα που αποσυντίθεται είναι ένας «παλμός» που χτυπάει στο ρολόι του Σύμπαντος.
```
NEW:
```
Κάθε άτομο ¹⁴C που διασπάται είναι ένας χτύπος σε αυτό το ρολόι.
```
Evidence: Atom, not molecule; decays, not decomposes.

OLD:
```
έως τα απολιθώματα της προϊστορίας — μάς θυμίζει ότι ο χρόνος είναι, όπως είπε ο Wheeler,
```
NEW:
```
έως τα ευρήματα της τελευταίας εποχής των παγετώνων — μάς θυμίζει τη φράση που ανέφερε ο φυσικός John Wheeler και που υπήρχε ήδη σε διήγημα του Ray Cummings το 1919: ο χρόνος είναι
```
Evidence: https://en.wikiquote.org/w/index.php?title=John_Archibald_Wheeler&action=raw : «Wheeler quoted this saying … attributing it to graffiti … The earliest known source is Ray Cummings» ; https://en.wikiquote.org/w/index.php?title=Time&action=raw : «“Time,” he said, “is what keeps everything from happening at once." Cummings, … Originally published in All-Story Weekly, 1919 03 15».

OLD:
```
με πρότυπα δέντρων (δενδροχρονολόγηση)
```
NEW:
```
με τους ετήσιους δακτυλίους δέντρων (δενδροχρονολόγηση)
```
Evidence: The annual rings are compared, https://en.wikipedia.org/w/index.php?title=Radiocarbon_dating&action=raw

## TITLE 49: Μοντέλο Bak–Sneppen: Εξέλιξη ειδών, αυτο-οργανωμένη κρισιμότητα και το κατώφλι 0,667
## TITLE 50: Το πρόβλημα των τριών σωμάτων: Τι είναι σωστό στη σειρά «3 Body Problem» του Netflix
## TITLE 51: Ο ελκυστής του Aizawa: Οι τρεις διαφορικές εξισώσεις και το χαοτικό του σχήμα
## TITLE 52: Το φαινόμενο της πεταλούδας: Μικρές αλλαγές, μεγάλες διαφορές στον καιρό και στη ζωή
## TITLE 53: Edward Lorenz 1961: Από το 0,506127 στο 0,506 και η θεωρία του χάους
## TITLE 54: Φαινόμενο της πεταλούδας: Πώς το 0,506 αντί για 0,506127 έφερε τη θεωρία του χάους
## TITLE 55: Mound Springs της Αυστραλίας: Πώς τα μαθηματικά μοντέλα μελετούν πηγές που στερεύουν
## TITLE 56: Μαθηματικά στην καρδιολογία: Ηλεκτροκαρδιογράφημα, ροή αίματος και πρόβλεψη κινδύνου
## TITLE 57: Μαθηματικά στο αυτοκίνητο: Αεροδυναμική, ανάρτηση και απόσταση φρεναρίσματος
## TITLE 58: Απειροστά και τεχνητή νοημοσύνη: Χρειάζεται η AI άλλα μαθηματικά;
## TITLE 59: Πονούν οι αρθρώσεις όταν αλλάζει ο καιρός; Τι δείχνουν η στατιστική και οι μελέτες
## TITLE 60: Πόση δύναμη δέχεται το γόνατο; Μοχλοί, γωνία κάμψης και επιγονατίδα
## TITLE 61: Πυροσωρείτης: Πώς μια μεγάλη δασική πυρκαγιά δημιουργεί δικούς της ανέμους
## TITLE 62: Μαθηματικά των μεγάλων πυρκαγιών: Διάδοση θερμότητας, νόμος δύναμης και διήθηση
## TITLE 63: Η πρόγνωση του καιρού για την απόβαση στη Νορμανδία, 6 Ιουνίου 1944
## TITLE 64: Τι σημαίνει «30% πιθανότητα βροχής» στην πρόγνωση του καιρού;
## TITLE 65: Jacques-Louis Lions: Τα μαθηματικά μοντέλα της ατμόσφαιρας και των ωκεανών
## TITLE 66: Γιατί πέφτουν έξω οι προγνώσεις καιρού; Πλέγματα, ensembles και τεχνητή νοημοσύνη
## TITLE 67: Πώς προβλέπονται οι ανεμοστρόβιλοι: Εξισώσεις Navier–Stokes και πιθανότητες
## TITLE 68: Γιατί δεν προβλέπεται ο καιρός ενός μήνα: Navier–Stokes, χάος και σύνολα προβλέψεων
## TITLE 69: Πρόβλεψη καιρού: Εξισώσεις, υπερυπολογιστές και θεωρία του χάους
## TITLE 70: Μαύρα ή άσπρα ρούχα στη ζέστη; Τι ισχύει για το χρώμα, το ύφασμα και τον ήλιο
## TITLE 71: Πότε θα τελειώσει το οξυγόνο στη Γη; Τι υπολόγισαν οι Ozaki και Reinhard
## TITLE 72: Ραδιοχρονολόγηση με άνθρακα-14: Ημιζωή, εκθετική διάσπαση και παράδειγμα ηλικίας

## IMG 49, 51: image files return HTTP 404 (and were animated GIFs); replaced by computed SVGs in the edits.
## IMG 53: AI scene with an invented face for Edward Lorenz; the post is deleted as a duplicate.
## IMG 54: AI-altered copy of a real photograph of Lorenz (tie removed, skin redrawn); replaced by the attractor picture of ar5#52 and a computed graph.
## IMG 55, 56, 60: AI pictures with false formulas or garbled labels; replaced by schematic SVGs.
## IMG 59: AI picture with garbled inscriptions; removed without replacement.
## IMG 65: AI portrait of Jacques-Louis Lions; removed without replacement. If the owner wants a picture: Wikimedia Commons, Jacques-Louis_Lions.jpeg (1970), licence to be checked on the file page.
## IMG 71: AI picture with a mirrored, unreadable «O2»; replaced by a time axis.
## IMG 72: AI picture of an excavation unrelated to Ötzi; replaced by the decay curve.

## UNVERIFIED
- 55: that the lost springs hurt the «πολιτιστική κληρονομιά των αυτόχθονων κοινοτήτων»: supported only in general (Wikipedia, Great Artesian Basin: the springs «supported extensive Aboriginal communities and trade routes»); kept.
- 54: «αναφέρθηκε τρεις φορές» rests on Science News and on course slides (G. Herman), read as WebSearch excerpts because the site blocks scripts (403).
- 71: the details «400.000 runs» and «anaerobic life» come from the EurekAlert release 825455, read as WebSearch excerpts (403 for scripts); the main numbers were read in the abstract.
- 60: PMC5095937 gives 1.3 body weights for walking, other reviews 0.5 (for the same 1972 paper); the walking value is therefore not used.

## NOTES
- 57 and 59: English titles become Greek; both language versions are corrected alike. Buttons tested in Chromium, see the final check.
- 68: every statement and link checked, no edit needed. Clay page: status «Active»; OpenAI page dated 8 September 2026; all four source links answer 200.
- 61: no mathematics in the text, but the physics is right after two edits.
- 70: the claim about the Bedouins is now what the Nature letter says; it was measured on very few subjects, so «μικρή μελέτη».
- Pictures 50, 52, 57, 61, 62, 64, 66, 67, 68, 69, 70 looked at: no wrong content.

## DESC
- 49: Το μοντέλο Bak–Sneppen του 1993: σε κάθε βήμα αλλάζει το πιο αδύναμο είδος και οι δύο γείτονές του, και εμφανίζονται χιονοστιβάδες κάθε μεγέθους.
- 50: Τι λέει το πρόβλημα των τριών σωμάτων, ποια είναι η λύση σε σχήμα οκτώ και πόσο ρεαλιστικός είναι ο πλανήτης της σειράς του Netflix.
- 51: Οι εξισώσεις του ελκυστή Aizawa, από πού προέρχονται, πώς μοιάζει η τροχιά του και τι σημαίνει ο όρος ελκυστής στα δυναμικά συστήματα.
- 52: Πώς μια στρογγυλοποίηση οδήγησε τον Edward Lorenz στο φαινόμενο της πεταλούδας και τι σημαίνει αυτό για τις προβλέψεις.
- 53: Η επανάληψη ενός υπολογισμού με 0,506 αντί για 0,506127 έδειξε στον Lorenz την ευαίσθητη εξάρτηση από τις αρχικές συνθήκες.
- 54: Ο υπολογισμός του Lorenz το 1961, το άρθρο του 1963, η ομιλία του 1972 με την πεταλούδα και γιατί η πρόγνωση του καιρού έχει όρια.
- 55: Γιατί εξασθενούν οι πηγές της Μεγάλης Αρτεσιανής Λεκάνης στην Αυστραλία και πώς τα μοντέλα υπόγειας ροής βοηθούν στην προστασία τους.
- 56: Πού χρησιμοποιούνται τα μαθηματικά στην καρδιολογία: ανάλυση Fourier στο ΗΚΓ, εξισώσεις ροής του αίματος, εικόνες και μοντέλα κινδύνου.
- 57: Ο ρόλος των μαθηματικών στον σχεδιασμό αυτοκινήτων και υπολογισμός της απόστασης φρεναρίσματος στα 100 km/h με δύο συντελεστές τριβής.
- 58: Η πρόταση να στηριχθεί η τεχνητή νοημοσύνη σε απειροστά και υπερπραγματικούς αριθμούς αντί για τον κλασικό λογισμό των ορίων.
- 59: Η υπόθεση για την ατμοσφαιρική πίεση και τον πόνο στις αρθρώσεις, το μοντέλο της παλινδρόμησης και τα αντικρουόμενα αποτελέσματα των μελετών.
- 60: Το γόνατο ως μοχλός και η επιγονατίδα ως τροχαλία: πώς η δύναμη μεγαλώνει με τη γωνία κάμψης, στις σκάλες και στο βαθύ κάθισμα.
- 61: Πώς η θερμότητα μιας τεράστιας πυρκαγιάς γεννά ανοδικά ρεύματα, νέους ανέμους και το σύννεφο που λέγεται πυροσωρείτης.
- 62: Η εξίσωση διάδοσης της θερμότητας, ο νόμος δύναμης για τις καμένες εκτάσεις, η θεωρία διήθησης και ο δείκτης κινδύνου FWI.
- 63: Πώς ο μετεωρολόγος James Stagg και η ομάδα του οδήγησαν στην αναβολή της απόβασης στη Νορμανδία κατά μία ημέρα.
- 64: Τι μετρά η πιθανότητα βροχής, πώς γράφεται ως γινόμενο βεβαιότητας και έκτασης και πώς διαβάζουμε σωστά ένα 30%.
- 65: Η προσέγγιση του Jacques-Louis Lions: μοντελοποίηση, ανάλυση και προσομοίωση, έλεγχος, με εφαρμογή στην ατμόσφαιρα και στους ωκεανούς.
- 66: Γιατί δυσκολεύουν οι τοπικές καταιγίδες, το χιόνι και το ανάγλυφο της Ελλάδας, πώς βοηθούν τα πολλαπλά τρεξίματα και τι κάνει το GraphCast.
- 67: Διάλογος καθηγητή και φοιτητή για το πώς οι εξισώσεις Navier–Stokes, οι υπερυπολογιστές και οι πιθανότητες βοηθούν στην πρόβλεψη ανεμοστρόβιλων.
- 68: Οι εξισώσεις Navier–Stokes, το υπολογιστικό πλέγμα, η θεωρία του χάους και τα σύνολα προβλέψεων που δείχνουν πόσο βέβαιη είναι μια πρόγνωση.
- 69: Γιατί η πρόβλεψη του καιρού είναι δύσκολη: εξισώσεις Navier–Stokes, αριθμητικές προσομοιώσεις και φαινόμενο της πεταλούδας.
- 70: Τι χρώμα και τι ύφασμα βοηθούν στη ζέστη, τι έδειξε η μελέτη του 1980 για τις μαύρες ρόμπες των Βεδουίνων και τι ισχύει για την ακτινοβολία UV.
- 71: Η μελέτη του 2021 που εκτιμά ότι η ατμόσφαιρα της Γης θα έχει αρκετό οξυγόνο για περίπου 1,08 δισεκατομμύρια χρόνια ακόμη, και γιατί θα πέσει.
- 72: Πώς ο άνθρακας-14 δείχνει την ηλικία ενός ευρήματος, με τον νόμο της διάσπασης, την ημιζωή των 5730 ετών και ένα λυμένο παράδειγμα.
