# ar7 group D: posts 73–96

## DUP ar7#79 3373701172035356429 ar7#80 1577934891040086800
KEEP ar7#79, DELETE ar7#80: the same bilingual article published twice, with the same title; ar7#79 has the longer text and a readable picture, the picture of ar7#80 has garbled pseudo-labels.

## DUP ar7#79 3373701172035356429 ar7#78 5965082605031798984
KEEP ar7#79, DELETE ar7#78: a short general introduction to topological data analysis (clusters, loops, voids, list of uses, three questions without answers). Its only own point, the industrial uses, is moved into ar7#79 by an edit.

## DUP ar7#91 3218056644893677551 ar7#90 5684251512549669822
KEEP ar7#91, DELETE ar7#90: the same three points (Einstein, loss landscapes, information geometry); ar7#91 also has the Ricci flow and a real scientific figure, the picture of ar7#90 has meaningless formulas. The sentence on distances between distributions is moved into ar7#91.

## DUP ar7#93 9151969771832547907 live 4075252836560765231
KEEP ar7#93, DELETE live 4075252836560765231 («Εσωτερικό γινόμενο: Πώς μετρά την ομοιότητα δύο διανυσμάτων»): the same subject (dot product, sign, cosine similarity, AI); the live one has nothing more except the definition with coordinates, which is moved into ar7#93.

## DUP live 7327019085572446582 live 2416659971762357228
KEEP live 7327019085572446582 (all 24 letters by science, more complete), DELETE live 2416659971762357228 (same list, fewer uses). ar7#75 stays: only physics, with formulas. Corrections for 7327019085572446582 are in ar7_live_D.md.

Checked and kept, own angle: ar7#81 (manifold learning beside TDA), ar7#82 (general introduction to topology; the live 2345514254094855739 treats only the cup and the doughnut), ar7#77 (origin of the recycling symbol; the live Möbius posts treat the strip), ar7#88 (geometry of GPS; ar6#40 6831461243457591037 treats relativity). All kept posts answer 200 (curl, 30 Dec 2026).

## 73 — Suspension bridges, Tacoma
OLD:
```
300 έως 2.300 μέτρων
```
NEW:
```
από μερικές εκατοντάδες έως 2.023 μέτρα
```
Evidence: https://en.wikipedia.org/w/index.php?title=List_of_longest_suspension_bridge_spans&action=raw : «The 1915 Çanakkale Bridge in Turkey holds the record since opening to traffic in March 2022, with a span of 2023 m»; the 2300 m Zhangjinggao bridge is still «under construction», expected 2028.

OLD:
```
Γέφυρα Ρίου-Αντιρρίου
```
NEW:
```
Γέφυρα Ρίου–Αντιρρίου. Είναι καλωδιωτή και όχι κρεμαστή: τα καλώδια συνδέουν απευθείας το κατάστρωμα με τους πυλώνες.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Rio–Antirrio_Bridge&action=raw : «is one of the world's longest multi-span cable-stayed bridges».

OLD:
```
ώστε να αποφύγουν καταστροφικές ταλαντώσεις
```
NEW:
```
ώστε να αποφύγουν επικίνδυνες ταλαντώσεις
```
Evidence: Wording: not every oscillation avoided is catastrophic.

OLD:
```
alt="Όταν η Αρχιτεκτονική Συναντά τα Μαθηματικά"
```
NEW:
```
alt="Η γέφυρα Ρίου–Αντιρρίου με τους πυλώνες και τα καλώδιά της"
```
Evidence: Alt text describes the photo.

OLD:
```
ενισχύονται εκθετικά, οδηγώντας σε <strong
```
NEW:
```
μεγαλώνουν πολύ· χωρίς απόσβεση το πλάτος αυξάνεται ανάλογα με τον χρόνο, ενώ με απόσβεση σταθεροποιείται σε μια μέγιστη τιμή, τόσο μεγαλύτερη όσο μικρότερο είναι το c. Το αποτέλεσμα μπορεί να είναι <strong
```
Evidence: For m y″ + k y = F0 cos ω0t the solution is y = F0 t sin(ω0t)/(2mω0): linear growth, not exponential (sympy check in ar7D_calc.py). With damping the steady amplitude is F0/(cω0).

OLD:
```
δομική αστάθεια
```
NEW:
```
σοβαρή βλάβη της κατασκευής
```
Evidence: Resonance is a large forced response, not an instability in the strict sense.

OLD:
```
κατέρρευσε εξαιτίας <strong data-end="1971" data-start="1956">συντονισμού</strong> που προκλήθηκε από ανέμους μόλις <strong data-end="2019" data-start="2005">67 χλμ/ώρα</strong>.
```
NEW:
```
κατέρρευσε στις 7 Νοεμβρίου 1940 με ανέμους μόλις 64 χλμ/ώρα περίπου (40 μίλια/ώρα). Πολλά βιβλία την παρουσιάζουν ως παράδειγμα συντονισμού, όμως η πραγματική αιτία ήταν ο <strong>αεροελαστικός πτερυγισμός</strong> (flutter): η ίδια η στρεπτική κίνηση του καταστρώματος αντλούσε ενέργεια από τον σταθερό άνεμο, σαν να υπήρχε αρνητική απόσβεση (c &lt; 0), και το πλάτος μεγάλωνε μέχρι τη θραύση.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Tacoma_Narrows_Bridge_(1940)&action=raw : «collapsed in 40 mph winds on the morning of November 7, 1940»; «presented as an example of elementary forced mechanical resonance, but it was more complicated in reality; the bridge collapsed because moderate winds produced aeroelastic flutter that was self-exciting and unbounded … with a negative damping factor» (Billah & Scanlan 1991). 40 × 1.609344 = 64.37 km/h.

OLD:
```
Εισήχθη η <strong data-end="2124" data-start="2100">αεροδυναμική ανάλυση</strong> στις γέφυρες.
```
NEW:
```
Η <strong>αεροδυναμική ανάλυση</strong> καθιερώθηκε στη μελέτη των γεφυρών.
```
Evidence: Same page: «The collapse boosted research into bridge aerodynamics-aeroelastics».

OLD:
```
Η έννοια του συντονισμού έγινε <strong data-end="2249" data-start="2228">κεντρικό κριτήριο</strong> στον σχεδιασμό.
```
NEW:
```
Οι ταλαντώσεις από τον άνεμο έγιναν <strong>βασικό κριτήριο</strong> στον σχεδιασμό.
```
Evidence: Consistent with the cause given above.

OLD:
```
Ιξώδη αποσβεστήρια:
```
NEW:
```
Ιξώδεις αποσβεστήρες:
```
Evidence: Correct Greek term (as in «αποσβεστήρες μάζας»).

OLD:
```
2. Ενεργά Συστήματα
```
NEW:
```
2. Ενεργά και ημιενεργά συστήματα
```
Evidence: Magnetorheological dampers are semi-active devices.

OLD:
```
Αλλάζουν δυσκαμψία μέσω μαγνητικών πεδίων, επιτρέποντας <strong data-end="2722" data-start="2704">άμεση απόκριση</strong>.
```
NEW:
```
Αλλάζουν ιξώδες μέσα σε μαγνητικό πεδίο, άρα ρυθμίζεται γρήγορα η απόσβεση.
```
Evidence: A magnetorheological fluid changes its apparent viscosity in a magnetic field, https://en.wikipedia.org/wiki/Magnetorheological_fluid : «when subjected to a magnetic field, the fluid greatly increases its apparent viscosity».

OLD:
```
παρουσίασε <strong data-end="3052" data-start="3029">πλευρικό συντονισμό</strong> λόγω του συγχρονισμένου βηματισμού των πεζών. Το πρόβλημα λύθηκε με την τοποθέτηση ειδικών αποσβεστήρων.
```
NEW:
```
άνοιξε τον Ιούνιο του 2000 και έκλεισε δύο ημέρες αργότερα, επειδή ταλαντωνόταν <strong>πλευρικά</strong>. Οι μικρές κινήσεις της έκαναν τους πεζούς να συγχρονίζουν το βήμα τους και ο συγχρονισμός μεγάλωνε την ταλάντωση (θετική ανάδραση). Το πρόβλημα λύθηκε με 37 ιξώδεις αποσβεστήρες και 52 αποσβεστήρες μάζας.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Millennium_Bridge,_London&action=raw : «opened on 10 June 2000 … closed on 12 June»; «positive feedback phenomenon, known as synchronous lateral excitation»; «retrofitting 37 viscous fluid dampers … Additionally, 52 tuned mass dampers».

OLD:
```
Με άνοιγμα <strong data-end="3225" data-start="3209">1.991 μέτρων</strong>, αντέχει σε σεισμούς μεγέθους <strong data-end="3270" data-start="3256">8.5 Ρίχτερ</strong> και ανέμους <strong data-end="3298" data-start="3283">286 χλμ/ώρα</strong>, ενσωματώνοντας όλα τα σύγχρονα επιτεύγματα της μηχανικής.
```
NEW:
```
Με κεντρικό άνοιγμα <strong>1.991 μέτρων</strong> ήταν από το 1998 έως το 2022 η κρεμαστή γέφυρα με το μεγαλύτερο άνοιγμα στον κόσμο. Σχεδιάστηκε για σεισμούς μεγέθους έως <strong>8,5</strong> και ανέμους <strong>286 χλμ/ώρα</strong>, και έχει αποσβεστήρες μάζας συντονισμένους στη συχνότητά της.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Akashi_Kaikyo_Bridge&action=raw : «completed in 1998 … longest central span … at 1991 m. Currently, it is the second-longest, behind the 1915 Çanakkale Bridge»; «designed … to withstand winds of 286 km/h, earthquakes measuring up to magnitude 8.5»; «tuned mass dampers that are designed to operate at the resonance frequency».

OLD:
```
<div class="separator" style="clear: both; text-align: center;">Millennium Bridge</div>
```
NEW:
```
<div style="text-align: center;">Η γέφυρα Millennium στο Λονδίνο</div>
```
Evidence: Caption outside a separator (layout rule); Greek.

OLD:
```
<div class="separator" style="clear: both; text-align: center;">AKASHI KAIKYO BRIDGE (2025)</div>
```
NEW:
```
<div style="text-align: center;">Η γέφυρα Akashi Kaikyo τη νύχτα</div>
```
Evidence: Caption outside a separator; «(2025)» is wrong for a bridge of 1998, the file name of the photo says 20181124.

OLD:
```
Η επόμενη γενιά κρεμαστών γεφυρών θα διαθέτει <strong data-end="3481" data-start="3465">AI συστήματα</strong> που θα προβλέπουν κινδύνους, θα <strong data-end="3531" data-start="3514">αυτορυθμίζουν</strong> τη συμπεριφορά της κατασκευής και θα αποτρέπουν τον συντονισμό <strong data-end="3616" data-start="3595">πριν αυτός συμβεί</strong>.
```
NEW:
```
Οι ερευνητές δοκιμάζουν συστήματα <strong>τεχνητής νοημοσύνης</strong> που επεξεργάζονται τις μετρήσεις των αισθητήρων, ώστε να εντοπίζονται νωρίς φθορές και ασυνήθιστες ταλαντώσεις.
```
Evidence: An unsupported promise («will prevent resonance») reduced to structural health monitoring, which exists as a research field.

OLD:
```
είναι <strong data-end="3706" data-start="3673">θαύματα μαθηματικής μηχανικής</strong> και <strong data-end="3764" data-start="3711">εμβληματικά παραδείγματα εφαρμοσμένων μαθηματικών</strong>.
```
NEW:
```
είναι από τα πιο καθαρά παραδείγματα <strong>εφαρμοσμένων μαθηματικών</strong>.
```
Evidence: Hype removed.

OLD:
```
η κατανόηση του συντονισμού θα παραμένει <strong data-end="4061" data-start="4050">κρίσιμη</strong>
```
NEW:
```
η κατανόηση των ταλαντώσεων θα παραμένει <strong>κρίσιμη</strong>
```
Evidence: Consistent with the corrected cause of the Tacoma collapse.

## 74 — What a mathematician does
OLD:
```
<div class="separator" style="clear: both; text-align: justify;"><span
```
NEW:
```
<div style="text-align: justify;"><span
```
Evidence: Text inside a separator div (the theme breaks it into columns).

OLD:
```
Χρησιμοποιεί <strong data-end="878" data-start="865">επαγωγική</strong> και <strong data-end="902" data-start="883">αναλογική σκέψη</strong>.
```
NEW:
```
Χρησιμοποιεί <strong>επαγωγική</strong> και <strong>αναλογική σκέψη</strong> για να μαντέψει και <strong>παραγωγική</strong> για να αποδείξει.
```
Evidence: Induction and analogy give conjectures, proofs are deductive (Pólya, Induction and Analogy in Mathematics, distinguishes demonstrative and plausible reasoning).

OLD:
```
(κυμάτων, θερμότητας, δομικών αναλύσεων)
```
NEW:
```
(κύματα, θερμότητα, ανάλυση κατασκευών)
```
Evidence: Grammar: genitives without a noun.

OLD:
```
Η μαθηματική σκέψη εφαρμόζεται σε κάθε πεδίο της γνώσης:
```
NEW:
```
Η μαθηματική σκέψη εφαρμόζεται σε πολλά πεδία της γνώσης:
```
Evidence: Overstatement softened.

OLD:
```
(μοντελοποίηση βιολογικών διαδικασιών)
```
NEW:
```
(απεικόνιση, στατιστική κλινικών δοκιμών, μοντέλα επιδημιών)
```
Evidence: «Medicine» was explained only with biology, which has its own line below; standard uses.

OLD:
```
alt="Αφηρημένη καλλιτεχνική απεικόνιση μαθηματικού που μελετά σχέσεις και μοτίβα ανάμεσα σε σύμβολα και γεωμετρικές μορφές."
```
NEW:
```
alt="Σκίτσο ανθρώπου με γυαλιά που κοιτάζει έναν κόκκινο πίνακα γεμάτο τρίγωνα και σύμβολα"
```
Evidence: Alt text describes the picture.

## 75 — Greek letters in physics
OLD:
```
width="453" /></div>
  <br />
  Το Ελληνικό Αλφάβητο στη Φυσική – Τα Σύμβολα που Περιγράφουν το Σύμπαν
```
NEW:
```
width="453" /></div>
  <br />
  Τα ελληνικά γράμματα στη Φυσική
```
Evidence: Shorter heading; the long one repeats the title.

OLD:
```
Η σύγχρονη Φυσική δεν θα μπορούσε να υπάρξει χωρίς το ελληνικό αλφάβητο.
```
NEW:
```
Η Φυσική χρησιμοποιεί σχεδόν όλα τα γράμματα του ελληνικού αλφαβήτου ως σύμβολα.
```
Evidence: Overstatement: a notation is a convention, not a condition for the science.

OLD:
```
τα ελληνικά γράμματα αποτελούν την παγκόσμια γλώσσα των φυσικών νόμων.
```
NEW:
```
τα ίδια γράμματα χρησιμοποιούνται διεθνώς, και συχνά ένα γράμμα έχει διαφορετική σημασία σε κάθε κλάδο.
```
Evidence: Same.

OLD:
```
Η δεύτερη μορφή είναι η <strong>σταθερά λεπτής υφής</strong>
```
NEW:
```
Η τελευταία μορφή είναι η <strong>σταθερά λεπτής υφής</strong>
```
Evidence: Three meanings are listed, the fine-structure constant is the third. Value checked: e²/(4πε₀ħc) = 1/137.036 (scipy constants).

OLD:
```
Επίσης συμβολίζει σωματίδια άλφα (ακτινοβολία).
```
NEW:
```
Επίσης συμβολίζει τα σωματίδια άλφα (πυρήνες ηλίου-4).
```
Evidence: Alpha particle = helium-4 nucleus.

OLD:
```
σωματίδια βήτα (ηλεκτρόνια από ραδιενέργεια)
```
NEW:
```
τα σωματίδια βήτα (ηλεκτρόνια ή ποζιτρόνια από ραδιενεργή διάσπαση)
```
Evidence: β⁺ decay emits positrons.

OLD:
```
λόγο θερμοχωρητικοτήτων (Cp/Cv)
```
NEW:
```
τον λόγο των θερμοχωρητικοτήτων \(C_p/C_V\)
```
Evidence: Formula in math mode.

OLD:
```
συμβολίζει τη διηλεκτρική σταθερά υλικού: \(
```
NEW:
```
συμβολίζει τη διαπερατότητα ενός υλικού: \(
```
Evidence: ε = ε_r ε₀ is the (absolute) permittivity; the dielectric constant is the pure number ε_r.

OLD:
```
Σπάνιο στην κλασική φυσική, αλλά εμφανίζεται σε ορισμένες εξειδικευμένες σημειώσεις (π.χ. μονάδες ρεύματος i).
```
NEW:
```
Χρησιμοποιείται σπάνια, επειδή μοιάζει με το λατινικό i, που ήδη συμβολίζει το ρεύμα ή τη φανταστική μονάδα.
```
Evidence: «μονάδες ρεύματος i» is wrong: i is the symbol of the quantity, Latin, and not a unit; the unit is A.

OLD:
```
Κυματικός αριθμός, θερμική αγωγιμότητα, συντελεστής ελατηρίου ή καμπυλότητα σύμπαντος:
```
NEW:
```
Θερμική αγωγιμότητα, καμπυλότητα ή σταθερά στρέψης. Ο κυματικός αριθμός και η σταθερά του ελατηρίου γράφονται συνήθως με το λατινικό k:
```
Evidence: k = 2π/λ is written with Latin k; the chart in the post gives κ = «torsion constant».

OLD:
```
σταθερά αποσύνθεσης σε πυρηνική φυσική
```
NEW:
```
τη σταθερά διάσπασης στην πυρηνική φυσική
```
Evidence: Correct term (decay constant).

OLD:
```
(Στην κβαντική φυσική συχνά αντικαθίσταται από το f).
```
NEW:
```
(Στη μηχανική και στην τεχνολογία γράφεται συχνά f. Στην κβαντική φυσική μένει συνήθως το ν, όπως στον τύπο \(E=h\nu\).)
```
Evidence: The remark was reversed: E = hν is the usual form in quantum physics.

OLD:
```
\rho \text{ (resistivity)}
```
NEW:
```
\rho \text{ (ειδική αντίσταση)}
```
Evidence: English word in a Greek line.

OLD:
```
Απόδοση συστήματος ή ιξώδες (viscosity) σε ρευστά
```
NEW:
```
Απόδοση συστήματος ή ιξώδες ρευστού
```
Evidence: English gloss not needed.

OLD:
```
Κάθε γράμμα κρύβει έναν φυσικό νόμο, μια σταθερά ή μια βαθιά συμμετρία του σύμπαντος.
```
NEW:
```
Τα περισσότερα γράμματα έχουν δύο ή τρεις σημασίες, γι’ αυτό κάθε κείμενο πρέπει να λέει τι συμβολίζει το καθένα.
```
Evidence: «Each letter hides a law» contradicts the entries for Ι and Ο.

OLD:
```
EisatoponAI – The Language of Mathematics &amp; Physics
```
NEW:
```
EisatoponAI – Η γλώσσα των μαθηματικών και της φυσικής
```
Evidence: English footer in a Greek post.

OLD:
```
alt="Ελληνικό αλφάβητο στη Φυσική"
```
NEW:
```
alt="Αφίσα στα αγγλικά με 23 ελληνικά γράμματα και μια έννοια της φυσικής για το καθένα"
```
Evidence: Alt text; the chart has 23 letters (ι is missing).

OLD:
```
\alpha = \text{γωνιακή επιτάχυνση}, \quad \alpha = \text{συντελεστής γραμμικής θερμικής διαστολής}
```
NEW:
```
\begin{gathered} \alpha = \text{γωνιακή επιτάχυνση} \\ \alpha = \text{συντελεστής γραμμικής} \\ \text{θερμικής διαστολής} \end{gathered}
```
Evidence: The line was 534 px wide on a 390 px phone (Chromium).

OLD:
```
\delta x \quad \text{(απειροστή μεταβολή)}, \qquad \Delta x \quad \text{(πεπερασμένη διαφορά)}
```
NEW:
```
\begin{gathered} \delta x \quad \text{(απειροστή μεταβολή)} \\ \Delta x \quad \text{(πεπερασμένη διαφορά)} \end{gathered}
```
Evidence: The line was 451 px wide on a 390 px phone.

## 76 — Mathematics as a language
OLD:
```
<em data-end="329" data-start="264">«Το βιβλίο της φύσης είναι γραμμένο στη γλώσσα των μαθηματικών»</em> — <strong data-end="353" data-start="332">Γαλιλαίος Γαλιλέι</strong>
```
NEW:
```
<em>Το βιβλίο της φύσης είναι γραμμένο στη γλώσσα των μαθηματικών.</em> — <strong>Γαλιλαίος</strong>, <em>Ο Δοκιμαστής</em> (1623), ελεύθερη απόδοση
```
Evidence: https://en.wikipedia.org/w/index.php?title=The_Assayer&action=raw : «It is written in the language of mathematics, and its characters are triangles, circles, and other geometrical figures». The sentence of the post is a paraphrase, not the exact words.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhOPq4C6ch3Fwc9-lVkZLF6uc-PcrKfjCg7NKNMbc3w4L1nYozW2QVLjw2rPeVylJre9IZMKgBDKjkhA-A6AJuZIFbvyIgGreykyODXNAU7F8LCGujV5Mo27D_U1Y2FJ-kX1LTFG4d2YvXaxCTCbDCtum5y2fBMHY-mDqr6K5frZh6RQkoQ9sJ5rGAHZRg/s770/euler_mosaic.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="650" data-original-width="770" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhOPq4C6ch3Fwc9-lVkZLF6uc-PcrKfjCg7NKNMbc3w4L1nYozW2QVLjw2rPeVylJre9IZMKgBDKjkhA-A6AJuZIFbvyIgGreykyODXNAU7F8LCGujV5Mo27D_U1Y2FJ-kX1LTFG4d2YvXaxCTCbDCtum5y2fBMHY-mDqr6K5frZh6RQkoQ9sJ5rGAHZRg/s1600/euler_mosaic.png" alt="Γιατί τα Μαθηματικά Είναι η Μοναδική Παγκόσμια Γλώσσα"/></a></div><p></p>
```
NEW:
```

```
Evidence: The picture is a stock image with visible «dreamstime» watermarks and a broken formula, tg(α−β) = (tgα − tg )/(1 + t  αt).

OLD:
```
κάθε φαινόμενο γύρω μας υπακούει σε <strong data-end="536" data-start="526">νόμους</strong> που εκφράζονται μέσα από <strong data-end="575" data-start="562">εξισώσεις</strong>.
```
NEW:
```
πολλά φαινόμενα γύρω μας περιγράφονται με <strong>νόμους</strong> που γράφονται ως <strong>εξισώσεις</strong>.
```
Evidence: Overstatement («every phenomenon») softened.

OLD:
```
Για να είναι κάτι «γλώσσα», χρειάζεται: <strong data-end="891" data-start="879">αλφάβητο</strong>, <strong data-end="907" data-start="893">γραμματική</strong>, <strong data-end="923" data-start="909">συντακτικό</strong> και <strong data-end="937" data-start="928">νόημα</strong>. Τα μαθηματικά τα έχουν όλα:
```
NEW:
```
Μια γραπτή γλώσσα έχει <strong>αλφάβητο</strong>, <strong>γραμματική</strong>, <strong>συντακτικό</strong> και <strong>νόημα</strong>. Στα μαθηματικά βρίσκουμε κάτι αντίστοιχο για το καθένα:
```
Evidence: Many natural languages have no script; the list is an analogy.

OLD:
```
δεν χρειάζεται να γνωρίζουμε αγγλικά ή γερμανικά για να καταλάβουμε το νόημά της. Η ενέργεια, η μάζα και η ταχύτητα του φωτός «μιλούν» την ίδια <strong data-end="1378" data-start="1359">καθολική γλώσσα</strong>.
```
NEW:
```
δεν χρειάζεται να γνωρίζουμε αγγλικά ή γερμανικά για να την καταλάβουμε· αρκεί να ξέρουμε τι συμβολίζουν τα γράμματα: E η ενέργεια, m η μάζα, c η ταχύτητα του φωτός.
```
Evidence: The formula is understood only with the convention for the letters.

OLD:
```
<mover accent="true"><mtext>η</mtext><mo>ˊ</mo></mover>
```
NEW:
```
<mtext>ή</mtext>
```
Evidence: The accent was a separate symbol over the letter. Roots checked: x² − 3x + 2 = (x−1)(x−2).

OLD:
```
Τα μαθηματικά αποτελούν <strong data-end="1715" data-start="1689">τη γέφυρα επικοινωνίας</strong> που θα μπορούσε να κατανοήσει ακόμη και ένας εξωγήινος πολιτισμός.
```
NEW:
```
Γι’ αυτό πολλοί επιστήμονες σκέφτηκαν τα μαθηματικά και ως <strong>γέφυρα επικοινωνίας</strong> με έναν εξωγήινο πολιτισμό.
```
Evidence: Speculation stated as a possibility; e.g. Freudenthal, Lincos (1960), https://en.wikipedia.org/wiki/Lincos_language .

OLD:
```
Αν κάποτε λάβουμε σήμα από τα άστρα, το πιο πιθανό είναι να περιέχει… <strong data-end="1869" data-start="1855">μαθηματικά</strong>.
```
NEW:
```
Το μήνυμα του Αρεσίμπο, που στάλθηκε το 1974 προς το σμήνος M13, άρχιζε με τους αριθμούς από το 1 έως το 10.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Arecibo_message&action=raw : «sent to the globular cluster Messier 13 (M13) in 1974»; first item «The numbers one to ten». Replaces the unsupported «most probable».

OLD:
```
Οι λέξεις συχνά περιορίζουν τη σκέψη.
```
NEW:
```
Οι λέξεις δεν είναι το μόνο μέσο της σκέψης.
```
Evidence: Overstatement softened.

OLD:
```
Ο Αϊνστάιν έλεγε ότι όταν σκεφτόταν, <strong data-end="2027" data-start="1992">δεν άκουγε λέξεις στο μυαλό του</strong>, αλλά «έβλεπε» <strong data-end="2054" data-start="2043">σχήματα</strong> και <strong data-end="2070" data-start="2059">σύμβολα</strong>.
```
NEW:
```
Ο Αϊνστάιν έγραψε στον μαθηματικό Ζακ Ανταμάρ ότι οι λέξεις δεν φαίνεται να παίζουν ρόλο στον μηχανισμό της σκέψης του· στοιχεία της ήταν «ορισμένα σημεία και λιγότερο ή περισσότερο καθαρές <strong>εικόνες</strong>».
```
Evidence: https://sites.pitt.edu/~jdnorton/Goodies/Einstein_think/index.html : «The words or the language, as they are written or spoken, do not seem to play any role in my mechanism of thought. The psychical entities … are certain signs and more or less clear images».

OLD:
```
μπορείς να το «δεις» με μία ματιά, αν τοποθετήσεις τους αριθμούς σε <strong data-end="2370" data-start="2359">τρίγωνα</strong> ή <strong data-end="2386" data-start="2373">κουκκίδες</strong>:<br data-end="2390" data-start="2387" />
η εικόνα αποκαλύπτει άμεσα τον τύπο:
```
NEW:
```
μπορείς να το «δεις» αν βάλεις τους αριθμούς ως σειρές από <strong>κουκκίδες</strong>. Δύο ίδια τρίγωνα σχηματίζουν ένα ορθογώνιο με n γραμμές και n + 1 στήλες, άρα το ένα τρίγωνο έχει τις μισές κουκκίδες:
```
Evidence: sum(range(1,101)) = 5050; the picture is described so that the formula follows from it.

OLD:
```
<p data-end="2498" data-start="2455">Η <strong data-end="2478" data-start="2457">
```
NEW:
```
<svg viewBox="0 0 360 260" role="img" aria-label="Ορθογώνιο με 5 γραμμές των 6 κουκκίδων, χωρισμένο σε δύο ίσα τρίγωνα των 15 κουκκίδων" style="display: block; height: auto; margin: 16px auto; max-width: 100%; width: 420px;" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="360" height="260" fill="#f4f7f8"></rect><circle cx="75" cy="30" r="12" fill="#1f77b4"></circle><circle cx="117" cy="30" r="12" fill="#f2a33a"></circle><circle cx="159" cy="30" r="12" fill="#f2a33a"></circle><circle cx="201" cy="30" r="12" fill="#f2a33a"></circle><circle cx="243" cy="30" r="12" fill="#f2a33a"></circle><circle cx="285" cy="30" r="12" fill="#f2a33a"></circle><circle cx="75" cy="66" r="12" fill="#1f77b4"></circle><circle cx="117" cy="66" r="12" fill="#1f77b4"></circle><circle cx="159" cy="66" r="12" fill="#f2a33a"></circle><circle cx="201" cy="66" r="12" fill="#f2a33a"></circle><circle cx="243" cy="66" r="12" fill="#f2a33a"></circle><circle cx="285" cy="66" r="12" fill="#f2a33a"></circle><circle cx="75" cy="102" r="12" fill="#1f77b4"></circle><circle cx="117" cy="102" r="12" fill="#1f77b4"></circle><circle cx="159" cy="102" r="12" fill="#1f77b4"></circle><circle cx="201" cy="102" r="12" fill="#f2a33a"></circle><circle cx="243" cy="102" r="12" fill="#f2a33a"></circle><circle cx="285" cy="102" r="12" fill="#f2a33a"></circle><circle cx="75" cy="138" r="12" fill="#1f77b4"></circle><circle cx="117" cy="138" r="12" fill="#1f77b4"></circle><circle cx="159" cy="138" r="12" fill="#1f77b4"></circle><circle cx="201" cy="138" r="12" fill="#1f77b4"></circle><circle cx="243" cy="138" r="12" fill="#f2a33a"></circle><circle cx="285" cy="138" r="12" fill="#f2a33a"></circle><circle cx="75" cy="174" r="12" fill="#1f77b4"></circle><circle cx="117" cy="174" r="12" fill="#1f77b4"></circle><circle cx="159" cy="174" r="12" fill="#1f77b4"></circle><circle cx="201" cy="174" r="12" fill="#1f77b4"></circle><circle cx="243" cy="174" r="12" fill="#1f77b4"></circle><circle cx="285" cy="174" r="12" fill="#f2a33a"></circle><text x="180" y="236" text-anchor="middle" font-family="Arial,sans-serif" font-size="18" fill="#263238">2 · (1+2+3+4+5) = 5 · 6 = 30</text></svg><p data-end="2498" data-start="2455">Η <strong data-end="2478" data-start="2457">
```
Evidence: Exact drawing of the dots of which the text speaks: 5 rows of 6, two triangles of 15 (n = 5), generated by ar7D_svg.py.

OLD:
```
Το όραμα του Leibniz γίνεται πραγματικότητα:
```
NEW:
```
Ένα μέρος του οράματος του Leibniz έγινε πραγματικότητα στη μαθηματική λογική και στους υπολογιστές:
```
Evidence: The full characteristica universalis (a calculus that decides every dispute) was not realised; https://en.wikipedia.org/w/index.php?title=Characteristica_universalis&action=raw : «Leibniz said that his goal was an alphabet of human thought, a universal symbolic language».

OLD:
```
η <strong data-end="2901" data-start="2875">σκέψη μέσω μαθηματικών</strong> έχει γίνει η <strong data-end="2935" data-start="2915">παγκόσμια γλώσσα</strong> της ανθρωπότητας.
```
NEW:
```
ένας υπολογισμός γράφεται με σύμβολα και ελέγχεται <strong>μηχανικά</strong>, βήμα προς βήμα.
```
Evidence: Rhetorical claim replaced by the fact.

OLD:
```
(Η απάντηση κρύβεται στον τύπο του Γκάους… 😉)
```
NEW:
```
(Βοηθά ο παραπάνω τύπος. Μια γνωστή ιστορία λέει ότι ο Γκάους τον βρήκε μόνος του ως μαθητής.)
```
Evidence: The formula is older than Gauss; the school anecdote is known from Sartorius von Waltershausen, https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss . 1+…+50 = 1275 checked.

OLD:
```
<h3 data-end="3894" data-start="3872"><strong data-end="3894" data-start="3876">Call-to-action</strong></h3>
```
NEW:
```

```
Evidence: Leftover heading of a template.

## 77 — Recycling symbol and Möbius strip
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg-wKVdY-WHJ7laTivBQszJGRik3tYqAO05_7yJR6v6lRSNiDaj5gJBmywud7iZAWdMx5TVHwnBHyqgm9voXxUxK7IsljaUtDT_XlaV3WgzpFyh-FTWtfxMb7CTsn8ZfDvDP3LFjMv6cDh2ihLEms5CuY8VvAc56ALS0oSybXC3l6WuvI6qS-ixQ7aO4bo/s1344/Gemini_Generated_Image_wb9fk5wb9fk5wb9f.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img alt="ΕΙΚΟΝΑ: αριστερά το πράσινο διεθνές σύμβολο ανακύκλωσης με τα τρία βέλη σε σχήμα τριγώνου, δεξιά μια τρισδιάστατη απεικόνιση ταινίας Möbius σε τιρκουάζ χρώμα — δείχνοντας οπτικά την έμπνευση πίσω από το σχέδιο του συμβόλου" border="0" data-original-height="796" data-original-width="1344" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg-wKVdY-WHJ7laTivBQszJGRik3tYqAO05_7yJR6v6lRSNiDaj5gJBmywud7iZAWdMx5TVHwnBHyqgm9voXxUxK7IsljaUtDT_XlaV3WgzpFyh-FTWtfxMb7CTsn8ZfDvDP3LFjMv6cDh2ihLEms5CuY8VvAc56ALS0oSybXC3l6WuvI6qS-ixQ7aO4bo/s1600/Gemini_Generated_Image_wb9fk5wb9fk5wb9f.png" /></a></div>
```
NEW:
```
<svg viewBox="0 0 360 216" role="img" aria-label="Ταινία Möbius: λωρίδα με μισή στροφή, κολλημένη στα άκρα" style="display: block; height: auto; margin: 16px auto; max-width: 100%; width: 460px;" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="360" height="216" fill="#f4f7f8"></rect><polygon points="196,34 180,33 180,3 199,4" fill="#94c0b7" stroke="#94c0b7"></polygon><polygon points="212,36 196,34 199,4 219,7" fill="#93beb6" stroke="#93beb6"></polygon><polygon points="180,33 164,34 161,3 180,3" fill="#94c1b8" stroke="#94c1b8"></polygon><polygon points="228,39 212,36 219,7 238,12" fill="#92bdb4" stroke="#92bdb4"></polygon><polygon points="164,34 149,35 144,4 161,3" fill="#94c1b8" stroke="#94c1b8"></polygon><polygon points="243,44 228,39 238,12 256,18" fill="#91bbb3" stroke="#91bbb3"></polygon><polygon points="193,64 180,64 180,33 196,34" fill="#8fb8b0" stroke="#8fb8b0"></polygon><polygon points="180,64 167,65 164,34 180,33" fill="#90bab2" stroke="#90bab2"></polygon><polygon points="167,65 153,66 149,35 164,34" fill="#91bbb3" stroke="#91bbb3"></polygon><polygon points="206,65 193,64 196,34 212,36" fill="#8db6ae" stroke="#8db6ae"></polygon><polygon points="149,35 134,38 127,7 144,4" fill="#94c0b7" stroke="#94c0b7"></polygon><polygon points="257,49 243,44 256,18 274,26" fill="#90bab1" stroke="#90bab1"></polygon><polygon points="153,66 140,68 134,38 149,35" fill="#91bcb3" stroke="#91bcb3"></polygon><polygon points="218,67 206,65 212,36 228,39" fill="#8cb4ac" stroke="#8cb4ac"></polygon><polygon points="169,95 158,97 153,66 167,65" fill="#88afa7" stroke="#88afa7"></polygon><polygon points="158,97 147,99 140,68 153,66" fill="#8ab2aa" stroke="#8ab2aa"></polygon><polygon points="180,94 169,95 167,65 180,64" fill="#86aca4" stroke="#86aca4"></polygon><polygon points="190,94 180,94 180,64 193,64" fill="#84a8a0" stroke="#84a8a0"></polygon><polygon points="147,99 136,102 128,72 140,68" fill="#8bb3ab" stroke="#8bb3ab"></polygon><polygon points="140,68 128,72 120,41 134,38" fill="#91bbb3" stroke="#91bbb3"></polygon><polygon points="229,69 218,67 228,39 243,44" fill="#8ab2aa" stroke="#8ab2aa"></polygon><polygon points="134,38 120,41 112,11 127,7" fill="#93beb6" stroke="#93beb6"></polygon><polygon points="199,94 190,94 193,64 206,65" fill="#81a49d" stroke="#81a49d"></polygon><polygon points="136,102 124,105 116,76 128,72" fill="#8bb3ab" stroke="#8bb3ab"></polygon><polygon points="269,56 257,49 274,26 290,34" fill="#8fb9b1" stroke="#8fb9b1"></polygon><polygon points="208,94 199,94 206,65 218,67" fill="#7ea099" stroke="#7ea099"></polygon><polygon points="128,72 116,76 108,46 120,41" fill="#8fb9b1" stroke="#8fb9b1"></polygon><polygon points="240,73 229,69 243,44 257,49" fill="#89b0a8" stroke="#89b0a8"></polygon><polygon points="124,105 114,110 105,81 116,76" fill="#8bb2aa" stroke="#8bb2aa"></polygon><polygon points="120,41 108,46 99,16 112,11" fill="#91bbb3" stroke="#91bbb3"></polygon><polygon points="216,95 208,94 218,67 229,69" fill="#7c9c96" stroke="#7c9c96"></polygon><polygon points="281,63 269,56 290,34 304,45" fill="#8fb9b0" stroke="#8fb9b0"></polygon><polygon points="114,110 103,115 95,86 105,81" fill="#89afa7" stroke="#89afa7"></polygon><polygon points="249,77 240,73 257,49 269,56" fill="#88afa7" stroke="#88afa7"></polygon><polygon points="116,76 105,81 97,51 108,46" fill="#8db6ae" stroke="#8db6ae"></polygon><polygon points="222,96 216,95 229,69 240,73" fill="#7a9993" stroke="#7a9993"></polygon><polygon points="108,46 97,51 88,22 99,16" fill="#8eb7ae" stroke="#8eb7ae"></polygon><polygon points="103,115 94,120 87,92 95,86" fill="#85aaa3" stroke="#85aaa3"></polygon><polygon points="105,81 95,86 87,58 97,51" fill="#8ab1a9" stroke="#8ab1a9"></polygon><polygon points="257,81 249,77 269,56 281,63" fill="#88aea7" stroke="#88aea7"></polygon><polygon points="290,71 281,63 304,45 316,56" fill="#8fb9b0" stroke="#8fb9b0"></polygon><polygon points="228,98 222,96 240,73 249,77" fill="#799891" stroke="#799891"></polygon><polygon points="94,120 85,126 79,99 87,92" fill="#81a49d" stroke="#81a49d"></polygon><polygon points="97,51 87,58 79,29 88,22" fill="#89b0a8" stroke="#89b0a8"></polygon><polygon points="95,86 87,92 79,64 87,58" fill="#85aaa3" stroke="#85aaa3"></polygon><polygon points="264,86 257,81 281,63 290,71" fill="#88afa7" stroke="#88afa7"></polygon><polygon points="234,99 228,98 249,77 257,81" fill="#789791" stroke="#789791"></polygon><polygon points="298,80 290,71 316,56 326,68" fill="#90bab1" stroke="#90bab1"></polygon><polygon points="85,126 78,133 74,106 79,99" fill="#7b9b95" stroke="#7b9b95"></polygon><polygon points="238,101 234,99 257,81 264,86" fill="#799791" stroke="#799791"></polygon><polygon points="87,92 79,99 74,72 79,64" fill="#80a29b" stroke="#80a29b"></polygon><polygon points="269,91 264,86 290,71 298,80" fill="#89b0a8" stroke="#89b0a8"></polygon><polygon points="87,58 79,64 72,37 79,29" fill="#84a8a1" stroke="#84a8a1"></polygon><polygon points="303,89 298,80 326,68 333,81" fill="#91bbb3" stroke="#91bbb3"></polygon><polygon points="78,133 72,140 70,114 74,106" fill="#74908b" stroke="#74908b"></polygon><polygon points="241,102 238,101 264,86 269,91" fill="#7a9992" stroke="#7a9992"></polygon><polygon points="79,99 74,106 70,79 74,72" fill="#799892" stroke="#799892"></polygon><polygon points="273,97 269,91 298,80 303,89" fill="#8bb2aa" stroke="#8bb2aa"></polygon><polygon points="79,64 74,72 68,44 72,37" fill="#7e9f98" stroke="#7e9f98"></polygon><polygon points="243,104 241,102 269,91 273,97" fill="#7b9b95" stroke="#7b9b95"></polygon><polygon points="72,140 68,148 68,121 70,114" fill="#6c847f" stroke="#6c847f"></polygon><polygon points="307,98 303,89 333,81 338,94" fill="#92bdb5" stroke="#92bdb5"></polygon><polygon points="74,106 70,114 68,87 70,79" fill="#718c87" stroke="#718c87"></polygon><polygon points="276,102 273,97 303,89 307,98" fill="#8cb5ad" stroke="#8cb5ad"></polygon><polygon points="74,72 70,79 66,52 68,44" fill="#76938d" stroke="#76938d"></polygon><polygon points="245,106 243,104 273,97 276,102" fill="#7e9f98" stroke="#7e9f98"></polygon><polygon points="68,148 66,156 68,129 68,121" fill="#637773" stroke="#637773"></polygon><polygon points="308,108 307,98 338,94 339,108" fill="#94c0b7" stroke="#94c0b7"></polygon><polygon points="70,114 68,121 68,95 68,87" fill="#687f7a" stroke="#687f7a"></polygon><polygon points="276,108 276,102 307,98 308,108" fill="#8fb8b0" stroke="#8fb8b0"></polygon><polygon points="245,108 245,106 276,102 276,108" fill="#81a49d" stroke="#81a49d"></polygon><polygon points="70,79 68,87 66,60 66,52" fill="#6d8681" stroke="#6d8681"></polygon><polygon points="66,156 66,164 70,137 68,129" fill="#596865" stroke="#596865"></polygon><polygon points="276,114 276,108 245,108 245,110" fill="#91bcb4" stroke="#91bcb4"></polygon><polygon points="68,121 68,129 70,102 68,95" fill="#5f706d" stroke="#5f706d"></polygon><polygon points="307,118 308,108 276,108 276,114" fill="#96c3ba" stroke="#96c3ba"></polygon><polygon points="338,122 339,108 308,108 307,118" fill="#98c6bc" stroke="#98c6bc"></polygon><polygon points="68,87 68,95 68,68 66,60" fill="#647874" stroke="#647874"></polygon><polygon points="273,119 276,114 245,110 243,112" fill="#94c1b8" stroke="#94c1b8"></polygon><polygon points="66,164 68,172 74,144 70,137" fill="#4e5856" stroke="#4e5856"></polygon><polygon points="68,129 70,137 74,110 70,102" fill="#54605e" stroke="#54605e"></polygon><polygon points="303,127 307,118 276,114 273,119" fill="#98c6bd" stroke="#98c6bd"></polygon><polygon points="333,135 338,122 307,118 303,127" fill="#99c8bf" stroke="#99c8bf"></polygon><polygon points="68,95 70,102 72,76 68,68" fill="#5a6966" stroke="#5a6966"></polygon><polygon points="269,125 273,119 243,112 241,114" fill="#97c5bc" stroke="#97c5bc"></polygon><polygon points="68,172 72,179 79,152 74,144" fill="#434746" stroke="#434746"></polygon><polygon points="70,137 74,144 79,117 74,110" fill="#49504e" stroke="#49504e"></polygon><polygon points="298,136 303,127 273,119 269,125" fill="#9ac9c0" stroke="#9ac9c0"></polygon><polygon points="264,130 269,125 241,114 238,115" fill="#9ac9bf" stroke="#9ac9bf"></polygon><polygon points="70,102 74,110 78,83 72,76" fill="#4f5856" stroke="#4f5856"></polygon><polygon points="326,148 333,135 303,127 298,136" fill="#9bcac1" stroke="#9bcac1"></polygon><polygon points="72,179 79,187 87,158 79,152" fill="#3f4141" stroke="#3f4141"></polygon><polygon points="74,144 79,152 87,124 79,117" fill="#3e3f3e" stroke="#3e3f3e"></polygon><polygon points="290,145 298,136 269,125 264,130" fill="#9cccc2" stroke="#9cccc2"></polygon><polygon points="257,135 264,130 238,115 234,117" fill="#9cccc2" stroke="#9cccc2"></polygon><polygon points="74,110 79,117 85,90 78,83" fill="#434746" stroke="#434746"></polygon><polygon points="316,160 326,148 298,136 290,145" fill="#9cccc3" stroke="#9cccc3"></polygon><polygon points="249,139 257,135 234,117 228,118" fill="#9ecfc5" stroke="#9ecfc5"></polygon><polygon points="79,152 87,158 95,130 87,124" fill="#454a49" stroke="#454a49"></polygon><polygon points="281,153 290,145 264,130 257,135" fill="#9dcec4" stroke="#9dcec4"></polygon><polygon points="79,187 88,194 97,165 87,158" fill="#4b5351" stroke="#4b5351"></polygon><polygon points="79,117 87,124 94,96 85,90" fill="#404241" stroke="#404241"></polygon><polygon points="240,143 249,139 228,118 222,120" fill="#9fd0c6" stroke="#9fd0c6"></polygon><polygon points="304,171 316,160 290,145 281,153" fill="#9dcec4" stroke="#9dcec4"></polygon><polygon points="87,158 97,165 105,135 95,130" fill="#515b59" stroke="#515b59"></polygon><polygon points="269,160 281,153 257,135 249,139" fill="#9ecfc5" stroke="#9ecfc5"></polygon><polygon points="87,124 95,130 103,101 94,96" fill="#4c5452" stroke="#4c5452"></polygon><polygon points="88,194 99,200 108,170 97,165" fill="#566461" stroke="#566461"></polygon><polygon points="229,147 240,143 222,120 216,121" fill="#9fd0c7" stroke="#9fd0c7"></polygon><polygon points="97,165 108,170 116,140 105,135" fill="#5c6c69" stroke="#5c6c69"></polygon><polygon points="257,167 269,160 249,139 240,143" fill="#9ed0c6" stroke="#9ed0c6"></polygon><polygon points="95,130 105,135 114,106 103,101" fill="#576562" stroke="#576562"></polygon><polygon points="290,182 304,171 281,153 269,160" fill="#9dcec4" stroke="#9dcec4"></polygon><polygon points="218,149 229,147 216,121 208,122" fill="#9ecfc5" stroke="#9ecfc5"></polygon><polygon points="99,200 112,205 120,175 108,170" fill="#617470" stroke="#617470"></polygon><polygon points="105,135 116,140 124,111 114,106" fill="#627672" stroke="#627672"></polygon><polygon points="108,170 120,175 128,144 116,140" fill="#677c78" stroke="#677c78"></polygon><polygon points="243,172 257,167 240,143 229,147" fill="#9ecfc5" stroke="#9ecfc5"></polygon><polygon points="206,151 218,149 208,122 199,122" fill="#9cccc3" stroke="#9cccc3"></polygon><polygon points="274,190 290,182 269,160 257,167" fill="#9dcec4" stroke="#9dcec4"></polygon><polygon points="116,140 128,144 136,114 124,111" fill="#6d8681" stroke="#6d8681"></polygon><polygon points="193,152 206,151 199,122 190,122" fill="#99c8be" stroke="#99c8be"></polygon><polygon points="112,205 127,209 134,178 120,175" fill="#6c847f" stroke="#6c847f"></polygon><polygon points="120,175 134,178 140,148 128,144" fill="#718c86" stroke="#718c86"></polygon><polygon points="228,177 243,172 229,147 218,149" fill="#9cccc2" stroke="#9cccc2"></polygon><polygon points="128,144 140,148 147,117 136,114" fill="#77958f" stroke="#77958f"></polygon><polygon points="180,152 193,152 190,122 180,122" fill="#95c1b8" stroke="#95c1b8"></polygon><polygon points="167,151 180,152 180,122 169,121" fill="#8fb9b0" stroke="#8fb9b0"></polygon><polygon points="140,148 153,150 158,119 147,117" fill="#80a39c" stroke="#80a39c"></polygon><polygon points="153,150 167,151 169,121 158,119" fill="#88afa7" stroke="#88afa7"></polygon><polygon points="134,178 149,181 153,150 140,148" fill="#7a9a94" stroke="#7a9a94"></polygon><polygon points="212,180 228,177 218,149 206,151" fill="#99c8bf" stroke="#99c8bf"></polygon><polygon points="256,198 274,190 257,167 243,172" fill="#9cccc2" stroke="#9cccc2"></polygon><polygon points="127,209 144,212 149,181 134,178" fill="#75928c" stroke="#75928c"></polygon><polygon points="196,182 212,180 206,151 193,152" fill="#95c2b9" stroke="#95c2b9"></polygon><polygon points="149,181 164,182 167,151 153,150" fill="#83a69f" stroke="#83a69f"></polygon><polygon points="164,182 180,183 180,152 167,151" fill="#8ab1aa" stroke="#8ab1aa"></polygon><polygon points="180,183 196,182 193,152 180,152" fill="#90bbb2" stroke="#90bbb2"></polygon><polygon points="238,204 256,198 243,172 228,177" fill="#9ac9bf" stroke="#9ac9bf"></polygon><polygon points="144,212 161,213 164,182 149,181" fill="#7e9f99" stroke="#7e9f99"></polygon><polygon points="219,209 238,204 228,177 212,180" fill="#96c4bb" stroke="#96c4bb"></polygon><polygon points="161,213 180,213 180,183 164,182" fill="#86aba4" stroke="#86aba4"></polygon><polygon points="199,212 219,209 212,180 196,182" fill="#92bdb5" stroke="#92bdb5"></polygon><polygon points="180,213 199,212 196,182 180,183" fill="#8cb5ad" stroke="#8cb5ad"></polygon></svg><div style="text-align: center;">Ταινία Möbius: μισή στροφή (180°) και κόλλημα των άκρων</div>
```
Evidence: The AI picture labels as «Ταινία Möbius» a thick ring with several twists and many edges; replaced by an exact drawing of the strip with one half-twist (x = (1+w cos(u/2))cos u …, ar7D_svg.py).

OLD:
```
Λίγοι όμως γνωρίζουν ότι η έμπνευσή του δεν είναι απλώς ένας «κύκλος» γενικά, αλλά ένα συγκεκριμένο μαθηματικό αντικείμενο:
```
NEW:
```
Η έμπνευσή του όμως δεν είναι απλώς ένας «κύκλος», αλλά ένα συγκεκριμένο μαθηματικό αντικείμενο:
```
Evidence: Teaser wording.

OLD:
```
Ο ίδιος έχει δηλώσει ότι εμπνεύστηκε από την ταινία Möbius και την αίσθηση του άπειρου βρόχου που αυτή αναδίδει, καθώς και από την τέχνη του <strong>M. C. Escher</strong>, ο οποίος συχνά χρησιμοποιούσε το ίδιο σχήμα στα έργα του.
```
NEW:
```
Ο ίδιος είπε το 1999 ότι το σχεδίασε ως ταινία Möbius, για να συμβολίσει τη συνέχεια μέσα σε κάτι πεπερασμένο. Αναφέρει επίσης ως επιρροή την τέχνη του <strong>M. C. Escher</strong>, που σχεδίασε και έργα με ταινίες Möbius. Στο αρχικό σχέδιο το τρίγωνο πατούσε στην κορυφή του· η εταιρεία το γύρισε κατά 60°, ώστε να πατά στη βάση. Προσοχή: σε πολλές σημερινές παραλλαγές διπλώνουν με τον ίδιο τρόπο και τα τρία βέλη, οπότε η ταινία έχει τρεις μισές στροφές αντί για μία· και αυτή έχει μία μόνο πλευρά.
```
Evidence: Interview in Resource Recycling, May 1999: «The figure was designed as a Möbius strip to symbolize continuity within a finite entity» (WebSearch excerpt, cited at https://en.wikipedia.org/wiki/Recycling_symbol ). https://en.wikipedia.org/w/index.php?title=Recycling_symbol&action=raw : «Anderson's original proposal had the arrows form a triangle standing on its tip … CCA … rotated it 60° to stand on its base»; «Both Anderson's proposal and CCA's designs form a Möbius strip with one half-twist by having two of the arrows fold over each other and one fold under»; «most variants … have all the arrows folding over themselves, producing a Möbius strip with three half-twists». Escher as influence: https://en.wikipedia.org/w/index.php?title=Gary_Anderson_(designer)&action=raw .

OLD:
```
ένα σχήμα με μια εκπληκτική ιδιότητα: έχει <strong>μόνο μία πλευρά</strong> και <strong>μόνο ένα άκρο</strong>.
```
NEW:
```
ένα σχήμα με μια ασυνήθιστη ιδιότητα: έχει <strong>μόνο μία πλευρά</strong> και <strong>μόνο μία ακμή</strong> (ένα σύνορο).
```
Evidence: «άκρο» was used a line above for the two ends of the paper strip; the property concerns the boundary (one closed edge). MathWorld, https://mathworld.wolfram.com/MoebiusStrip.html

OLD:
```
(ανεξάρτητα, την ίδια περίπου εποχή το ανακάλυψε και ο συμπατριώτης του Johann Benedict Listing)
```
NEW:
```
(την ίδια χρονιά και ανεξάρτητα το βρήκε ο συμπατριώτης του Johann Benedict Listing). Ως σχέδιο είναι πολύ παλιότερο: υπάρχει σε ρωμαϊκά ψηφιδωτά του 3ου αιώνα μ.Χ
```
Evidence: https://en.wikipedia.org/w/index.php?title=M%C3%B6bius_strip&action=raw : «attributed independently to … Listing and … Möbius in 1858. However, it had been known long before … in several Roman mosaics from the third century CE».

OLD:
```
Το <strong>1923</strong> κατοχυρώθηκε δίπλωμα ευρεσιτεχνίας για ιμάντες μετάδοσης κίνησης (conveyor belts) σε σχήμα Möbius, ακριβώς επειδή, έχοντας μία μόνο συνεχή επιφάνεια, φθείρονται πιο ομοιόμορφα και διαρκούν περισσότερο από τους συμβατικούς ιμάντες.
```
NEW:
```
Οι μηχανικοί έστριβαν τους ιμάντες κίνησης ήδη τον 19ο αιώνα (γραπτή περιγραφή του 1871), επειδή έτσι φθείρεται όλη η επιφάνεια και ο ιμάντας διαρκεί περισσότερο. Το <strong>1957</strong> ο James Trinkle κατοχύρωσε για την εταιρεία B. F. Goodrich μεταφορική ταινία με μισή στροφή, και το 1923 ο Lee De Forest είχε κατοχυρώσει κινηματογραφικό φιλμ Möbius με ήχο και στις «δύο» πλευρές.
```
Evidence: MathWorld, https://mathworld.wolfram.com/MoebiusStrip.html : «James O. Trinkle patented a conveyor belt with a half-twist for the B. F. Goodrich Company (Trinkle 1957)», «U.S. Patent 2784834, Mar. 12, 1957». Science News, https://www.sciencenews.org/?p=25565 (WebSearch excerpt): «Lee De Forest obtained a 1923 U.S. patent for a Möbius filmstrip that records sound on both sides». Wikipedia, Möbius strip: «An early written description of this technique dates to 1871». The 1923 patent was not for belts.

OLD:
```
Η ίδια ιδέα χρησιμοποιήθηκε αργότερα και σε ταινίες εκτύπωσης γραφομηχανών, ώστε να αξιοποιείται και οι δύο «πλευρές» της μελανοταινίας — που, χάρη στο στρίψιμο, είναι στην πραγματικότητα μία.
```
NEW:
```
Η ίδια ιδέα χρησιμοποιήθηκε και σε μελανοταινίες εκτυπωτών: σε κάθε γύρο το πάνω μισό της ταινίας γίνεται κάτω, οπότε η φθορά και το μελάνι μοιράζονται σε όλο το πλάτος.
```
Evidence: Patent text (US 4304496 / EP 0017961, WebSearch excerpt): «the upper half front portion of the ribbon during one cycle, becomes the lower rear portion of the ribbon during the following cycle. Thus, different halves of the width of the ribbon are presented for printing». Also a grammar error («αξιοποιείται και οι δύο»).

OLD:
```
ένα εξάρτημα τυλιγμένο σε σχήμα Möbius που ακυρώνει τη δική του αυτεπαγωγή, χρήσιμο σε ευαίσθητα κυκλώματα.
```
NEW:
```
μια αγώγιμη λωρίδα πάνω σε μονωτική ταινία Möbius, φτιαγμένη έτσι ώστε να εξουδετερώνεται η αυτεπαγωγή της.
```
Evidence: https://en.wikipedia.org/w/index.php?title=M%C3%B6bius_strip&action=raw : «The Möbius resistor, a strip of conductive material covering the single side of a dielectric Möbius strip, in a way that cancels its own self-inductance».

## 79 — TDA in biology
OLD:
```
alt="Topological Data Analysis in Life Sciences: A Mathematical Breakthrough"
```
NEW:
```
alt="Σκίτσο: από ένα κύτταρο με σημεία δεδομένων (Biological Data) σε καμπύλες και βρόχους (Loops and Structures)"
```
Evidence: Alt text describes the picture.

OLD:
```
Κατανοώντας τη Ζωή με την Τοπολογία: Πώς η Topological Data Analysis αλλάζει τις Βιολογικές Επιστήμες
```
NEW:
```
Τοπολογική ανάλυση δεδομένων στις βιολογικές επιστήμες
```
Evidence: Shorter heading in Greek.

OLD:
```
οδήγησε σε μία από τις πιο ενδιαφέρουσες συναντήσεις ανάμεσα
```
NEW:
```
οδήγησε σε μια ενδιαφέρουσα συνάντηση ανάμεσα
```
Evidence: Hype.

OLD:
```
δύο αντικείμενα θεωρούνται ίδια αν μπορούν να μεταμορφωθούν το ένα στο άλλο χωρίς κόψιμο ή σκίσιμο.
```
NEW:
```
δύο αντικείμενα θεωρούνται ίδια αν μπορούν να παραμορφωθούν συνεχώς το ένα στο άλλο, χωρίς κόψιμο και χωρίς κόλλημα.
```
Evidence: Without the ban on gluing a disc could become a ring. Homeomorphism, MathWorld https://mathworld.wolfram.com/Homeomorphism.html

OLD:
```
Φαντάσου 20 σημεία τοποθετημένα πάνω σε έναν κύκλο.
```
NEW:
```
Η TDA ψάχνει τρία είδη δομής: <strong>ομάδες</strong> σημείων (συνεκτικά κομμάτια), <strong>βρόχους</strong> και <strong>κενά</strong> (κοιλότητες). Φαντάσου 20 σημεία τοποθετημένα σε ίσες αποστάσεις πάνω σε έναν κύκλο.
```
Evidence: The three features come from ar7#78 (deleted as duplicate): components, loops, voids = homology in dimensions 0, 1, 2.

OLD:
```
Μεγαλώνοντας λίγο, οι δίσκοι ενώνονται και σχηματίζουν έναν δακτύλιο — μία τοπολογική δομή με μία τρύπα.
```
NEW:
```
Όταν η ακτίνα φτάσει περίπου το 0,16 της ακτίνας του κύκλου, οι δίσκοι αγγίζονται και σχηματίζουν έναν δακτύλιο — μία τοπολογική δομή με μία τρύπα.
```
Evidence: 20 equally spaced points on a unit circle: neighbours at distance 2·sin(π/20), discs meet at r = sin(π/20) = 0.1564 (ar7D_calc.py).

OLD:
```
Με πολύ μεγάλη ακτίνα, όλα ενώνονται σε ένα ενιαίο σχήμα χωρίς τρύπα.
```
NEW:
```
Όταν η ακτίνα των δίσκων γίνει ίση με την ακτίνα του κύκλου, το κέντρο καλύπτεται και μένει ένα ενιαίο σχήμα χωρίς τρύπα.
```
Evidence: The centre is at distance 1 from all points, so the hole closes exactly at r = 1.

OLD:
```
Το εντυπωσιακό είναι ότι αυτό το τοπολογικό αποτύπωμα παραμένει όμοιο ακόμα κι αν ο κύκλος είναι παραμορφωμένος.
```
NEW:
```
Εδώ η τρύπα «ζει» από το 0,16 ως το 1. Αν τα σημεία μετακινηθούν λίγο, το barcode αλλάζει επίσης λίγο: αυτό λέει το θεώρημα ευστάθειας της μεθόδου.
```
Evidence: Stability theorem: https://en.wikipedia.org/w/index.php?title=Topological_data_analysis&action=raw : «Stability is desirable because it provides robustness against noise». A strong deformation does change the barcode.

OLD:
```
Ένα από τα πρώτα εντυπωσιακά αποτελέσματα ήρθε το 2011, όταν μαθηματικοί εντόπισαν μια <strong>νέα υποομάδα καρκίνου του μαστού</strong> χρησιμοποιώντας TDA σε γονιδιακά δεδομένα. 
Η συγκεκριμένη υποομάδα παρουσίασε <strong>100% ποσοστό επιβίωσης</strong> — πληροφορία ζωτικής σημασίας.
```
NEW:
```
Ένα γνωστό αποτέλεσμα δημοσιεύτηκε το 2011: οι Monica Nicolau, Arnold Levine και Gunnar Carlsson εφάρμοσαν TDA σε δεδομένα γονιδιακής έκφρασης και ξεχώρισαν μια <strong>υποομάδα καρκίνων του μαστού</strong> (θετικών στους υποδοχείς οιστρογόνων, με υψηλή έκφραση του γονιδίου c-MYB). Στα δεδομένα της μελέτης η ομάδα αυτή, 22 όγκοι, είχε <strong>100% επιβίωση</strong> και καμία μετάσταση. Είναι στατιστικό εύρημα σε μικρό δείγμα και όχι πρόγνωση για μια συγκεκριμένη ασθενή· δεν αντικαθιστά τη συμβουλή γιατρού.
```
Evidence: PNAS 108(17), 2011, https://pmc.ncbi.nlm.nih.gov/articles/PMC3084136 : «This identified a unique subgroup of Estrogen Receptor-positive (ER+) breast cancers that express high levels of c-MYB and low levels of innate inflammatory genes. These patients exhibit 100% survival and no metastasis»; «this group of 22 tumors has 100% survival».

OLD:
```
Γιατί η TDA ξεχωρίζει
```
NEW:
```
Γιατί η TDA είναι χρήσιμη
```
Evidence: Hype.

OLD:
```
Δεν βασίζεται σε ανθρώπινη εποπτεία.
```
NEW:
```
Δεν χρειάζεται δεδομένα με έτοιμες ετικέτες (είναι μη εποπτευόμενη μέθοδος).
```
Evidence: «Unsupervised» concerns labels, not human control. PNAS: «No supervised step beyond distinction between tumor and healthy patients was used».

OLD:
```
Αγνοεί ασήμαντες παραμορφώσεις.
```
NEW:
```
Επηρεάζεται λίγο από μικρές μετακινήσεις των σημείων, όχι όμως και από απομονωμένα ακραία σημεία, που συνήθως αφαιρούνται πρώτα.
```
Evidence: arXiv 1412.7197 (Chazal et al., Robust Topological Inference), abstract: «the empirical distance function is highly non-robust to noise and outliers. Even one outlier is deadly», so «ignores irrelevant distortions» holds only for small movements.

OLD:
```
Ενώνει καθαρά μαθηματικά με πρακτικές βιολογικές εφαρμογές.
```
NEW:
```
Χρησιμοποιείται και εκτός βιολογίας, π.χ. στη βιομηχανία, για τον εντοπισμό ανωμαλιών και ελαττωμάτων από μετρήσεις πολλών αισθητήρων.
```
Evidence: Moved from ar7#78 (deleted as duplicate).

OLD:
```
Η TDA είναι ένα εξαιρετικό παράδειγμα όπου η θεωρητική μαθηματική σκέψη βρίσκει πραγματική, ζωτικής σημασίας χρήση.
```
NEW:
```
Η TDA είναι ένα καλό παράδειγμα θεωρητικών μαθηματικών που βρήκαν πρακτική χρήση.
```
Evidence: Hype.

OLD:
```
Η τοπολογία, κάποτε καθαρά θεωρητική, αποδεικνύει πλέον ότι μπορεί να αλλάξει τον τρόπο με τον οποίο κατανοούμε τη βιολογία.
```
NEW:
```
Η τοπολογία, κάποτε καθαρά θεωρητική, έχει σήμερα θέση και στη μελέτη της βιολογίας.
```
Evidence: Hype.

OLD:
```
Understanding Life Through Topology: How Topological Data Analysis Transforms the Biological Sciences
```
NEW:
```
Topological data analysis in the biological sciences
```
Evidence: Same as the Greek heading.

OLD:
```
one of the most fascinating intersections between
```
NEW:
```
a fruitful meeting between
```
Evidence: Same as the Greek version.

OLD:
```
Two objects are considered the same if they can be continuously deformed into one another without cutting or tearing.
```
NEW:
```
Two objects are considered the same if they can be continuously deformed into one another without cutting or gluing.
```
Evidence: Same as the Greek version.

OLD:
```
Imagine 20 points arranged roughly on a circle.
```
NEW:
```
TDA looks for three kinds of structure: <strong>clusters</strong> (connected pieces), <strong>loops</strong> and <strong>voids</strong>. Imagine 20 equally spaced points on a circle.
```
Evidence: Same as the Greek version.

OLD:
```
A bit later, they merge into a ring — a topological structure with one hole.
```
NEW:
```
When the radius reaches about 0.16 of the radius of the circle, the disks touch and form a ring — a topological structure with one hole.
```
Evidence: sin(π/20) = 0.1564.

OLD:
```
With a large radius, everything merges into a single shape without holes.
```
NEW:
```
When the disks are as large as the circle itself, its center is covered and a single shape without holes remains.
```
Evidence: Same as the Greek version.

OLD:
```
The beauty is that this fingerprint remains almost the same even if the circle is distorted.
```
NEW:
```
Here the hole “lives” from 0.16 to 1. If the points move a little, the barcode also changes only a little: this is the stability theorem of the method.
```
Evidence: Same as the Greek version.

OLD:
```
A major early success came in 2011, when mathematicians discovered a <strong>new subtype of breast cancer</strong> using TDA on genetic data. 
This subtype showed a <strong>100% survival rate</strong> — a critical insight.
```
NEW:
```
A well-known result was published in 2011: Monica Nicolau, Arnold Levine and Gunnar Carlsson applied TDA to gene expression data and singled out a <strong>subgroup of breast cancers</strong> (estrogen-receptor positive, with high c-MYB expression). In the data of the study this group, 22 tumors, had <strong>100% survival</strong> and no metastasis. This is a statistical finding in a small sample, not a prognosis for an individual patient, and it does not replace medical advice.
```
Evidence: Same source as the Greek version (PMC3084136).

OLD:
```
Why TDA Stands Out
```
NEW:
```
Why TDA is useful
```
Evidence: Same as the Greek version.

OLD:
```
Works in high dimensions without human supervision,
```
NEW:
```
Works in high dimensions and needs no labeled data (it is unsupervised),
```
Evidence: Same as the Greek version.

OLD:
```
Ignores irrelevant distortions,
```
NEW:
```
Is little affected by small movements of the points, though isolated outliers do matter and are usually removed first,
```
Evidence: Same as the Greek version.

OLD:
```
Combines pure mathematics with real biological applications.
```
NEW:
```
Is also used outside biology, for example in industry, to detect anomalies and defects from the readings of many sensors.
```
Evidence: Moved from ar7#78.

OLD:
```
Topology, once purely theoretical, is now proving capable of reshaping the way we understand biological systems.
```
NEW:
```
Topology, once purely theoretical, now has a place in the study of biology too.
```
Evidence: Same as the Greek version.

## 81 — Topology, manifolds and machine learning
OLD:
```
alt="Πώς Συνδέονται η Αλγεβρική Τοπολογία και η Διαφορική Γεωμετρία με τη Μηχανική Μάθηση"
```
NEW:
```
alt="Σύνθεση με τόρο, κύκλο, τρίγωνο, επιφάνεια με πλέγμα και εγκέφαλο, με τις λέξεις AI και Topology"
```
Evidence: Alt text describes the picture.

OLD:
```
Η αλγεβρική τοπολογία μελετά τις ιδιότητες των σχημάτων που δεν αλλάζουν όταν αυτά παραμορφώνονται (π.χ. τρύπες, συνδεσιμότητα).
```
NEW:
```
Η αλγεβρική τοπολογία μελετά με αριθμούς και ομάδες τις ιδιότητες των σχημάτων που δεν αλλάζουν όταν αυτά παραμορφώνονται συνεχώς (π.χ. τρύπες, συνεκτικότητα).
```
Evidence: The old sentence defined topology in general; MathWorld, https://mathworld.wolfram.com/AlgebraicTopology.html : the study of intrinsic qualitative aspects of spatial objects with algebraic invariants.

OLD:
```
να ανακαλύψει κρυφές δομές σε πολύπλοκα σύνολα δεδομένων.
```
NEW:
```
να βρει βρόχους, κενά και ομάδες σε πολύπλοκα σύνολα δεδομένων.
```
Evidence: Concrete wording.

OLD:
```
Η TDA μπορεί να εντοπίσει αν αυτά τα σημεία σχηματίζουν κύκλους (π.χ. γύρω από μια λίμνη) ή αν υπάρχουν περιοχές χωρίς ζώα (τρύπες).
```
NEW:
```
Η TDA μπορεί να εντοπίσει αν αυτά τα σημεία σχηματίζουν έναν βρόχο γύρω από μια περιοχή χωρίς ζώα, π.χ. γύρω από μια λίμνη, ή αν χωρίζονται σε ξεχωριστές ομάδες.
```
Evidence: In the plane a loop of points and the empty region inside it are the same feature (one class in H1); the old text counted it twice.

OLD:
```
Αυτές οι πληροφορίες βοηθούν στη βαθύτερη κατανόηση της συμπεριφοράς των ζώων και στη βελτίωση των μοντέλων μηχανικής μάθησης.
```
NEW:
```
Αυτές οι πληροφορίες μπορούν να δοθούν ως επιπλέον χαρακτηριστικά σε ένα μοντέλο μηχανικής μάθησης.
```
Evidence: Overstatement softened.

OLD:
```
Η διαφορική γεωμετρία ασχολείται με την μελέτη καμπυλών και επιφανειών (manifolds). Τα περισσότερα σύνολα δεδομένων σε πραγματικές εφαρμογές ζουν σε τέτοιες πολύπλοκες γεωμετρικές δομές.
```
NEW:
```
Η διαφορική γεωμετρία μελετά με τον διαφορικό λογισμό καμπύλες, επιφάνειες και τις γενικεύσεις τους σε περισσότερες διαστάσεις, τις <strong>πολλαπλότητες</strong> (manifolds). Πολλές μέθοδοι ξεκινούν από την «υπόθεση της πολλαπλότητας»: ότι τα πραγματικά δεδομένα, αν και έχουν πολλές συντεταγμένες, βρίσκονται κοντά σε μια πολλαπλότητα μικρής διάστασης.
```
Evidence: It is a hypothesis, not a fact about most data: https://en.wikipedia.org/wiki/Manifold_hypothesis : «The manifold hypothesis posits that many high-dimensional data sets that occur in the real world actually lie along low-dimensional latent manifolds». «Manifold» is πολλαπλότητα, not only curves and surfaces.

OLD:
```
Το <strong data-end="1781" data-start="1760">Manifold Learning</strong> είναι μια τεχνική που «ξεδιπλώνει» αυτά τα πολύπλοκα σχήματα σε λιγότερες διαστάσεις, διατηρώντας τη βασική γεωμετρία. Αυτό βοηθά στην καλύτερη οπτικοποίηση, ανάλυση και ταξινόμηση των δεδομένων.
```
NEW:
```
Το <strong>Manifold Learning</strong> είναι μια οικογένεια μεθόδων (π.χ. Isomap, LLE, t-SNE) που «ξεδιπλώνουν» αυτά τα σχήματα σε λιγότερες διαστάσεις και προσπαθούν να διατηρήσουν τις σχέσεις γειτονίας ή τις αποστάσεις. Αυτό βοηθά στην οπτικοποίηση, την ανάλυση και την ταξινόμηση των δεδομένων.
```
Evidence: scikit-learn, https://scikit-learn.org/stable/modules/manifold.html : «Manifold learning is an approach to non-linear dimensionality reduction», with Isomap, LLE, t-SNE; no method keeps all distances.

OLD:
```
σε μια πιο απλή μορφή, χωρίς να χάσουμε την ουσία τους.
```
NEW:
```
σε μια πιο απλή μορφή, με όσο γίνεται μικρότερη απώλεια πληροφορίας.
```
Evidence: Overstatement softened.

OLD:
```
να κατανοήσουν και να επεξεργαστούν δεδομένα με τρόπους που ήταν αδύνατοι πριν. Η ανάπτυξη αυτών των διασταυρώσεων υπόσχεται πιο έξυπνα, αξιόπιστα και αποτελεσματικά μοντέλα μηχανικής μάθησης στο μέλλον.
```
NEW:
```
να δουν στα δεδομένα δομές που οι κλασικές μέθοδοι συχνά δεν δείχνουν.
```
Evidence: Unsupported promises for the future removed.

## 82 — What is topology
OLD:
```
alt="Η Τοπολογία με Απλά Λόγια: Όταν η Γεωμετρία Αποκτά Ευλυγισία"
```
NEW:
```
alt="Μια κούπα που παραμορφώνεται βήμα βήμα σε ντόνατ, και από κάτω το σκίτσο κούπα → ντόνατ"
```
Evidence: Alt text describes the picture.

OLD:
```
μας λέει ότι από τοπλογική άποψη είναι <em data-end="513" data-start="497">το ίδιο πράγμα</em>!
```
NEW:
```
μας λέει ότι από τοπολογική άποψη είναι <em>το ίδιο πράγμα</em>!
```
Evidence: Typo.

OLD:
```
το stretching, το λύγισμα, ακόμη και το τύλιγμα επιτρέπονται — αλλά όχι το σκίσιμο ή το κόλλημα.
```
NEW:
```
το τέντωμα, το λύγισμα και το ζάρωμα επιτρέπονται — αλλά όχι το σκίσιμο ή το κόλλημα.
```
Evidence: English word; «τύλιγμα» (rolling up) suggests gluing the edges into a tube.

OLD:
```
(το γνωστό torus) έχουν και τα δύο μία τρύπα — άρα είναι «ίδια» για έναν τοπολόγο!
```
NEW:
```
(στερεός <em>τόρος</em>) έχουν και τα δύο μία τρύπα και το ένα μπορεί να παραμορφωθεί συνεχώς στο άλλο — άρα είναι «ίδια» για έναν τοπολόγο! Η τρύπα της κούπας είναι στο χερούλι· το κοίλο μέρος για τον καφέ είναι απλό βαθούλωμα.
```
Evidence: The number of holes alone is not a proof; the deformation is. MathWorld, https://mathworld.wolfram.com/Homeomorphism.html . Greek term τόρος.

OLD:
```
Αν το τεντώσεις, το διπλώσεις ή το κάνεις σαν χωνί, <em data-end="1735" data-start="1713">το σχήμα του αλλάζει</em>, αλλά <em data-end="1773" data-start="1742">παραμένει το ίδιο αντικείμενο</em> για την τοπολογία, αν δεν το έσκισες ή δεν το κόλλησες.
```
NEW:
```
Αν το τεντώσεις, το λυγίσεις ή το κάνεις σαν μπολ, <em>το σχήμα του αλλάζει</em>, αλλά <em>παραμένει το ίδιο αντικείμενο</em> για την τοπολογία, εφόσον δεν το έσκισες και δεν το κόλλησες.
```
Evidence: A funnel (χωνί) needs a hole or gluing; a bowl does not. «ή» after negation gave the wrong condition.

OLD:
```
Στους <strong data-end="1891" data-start="1877">χάρτες GPS</strong>, όταν το ενδιαφέρον είναι οι <em data-end="1932" data-start="1921">συνδέσεις</em> και όχι οι αποστάσεις.
```
NEW:
```
Στους <strong>χάρτες του μετρό</strong>, όπου μας ενδιαφέρουν οι <em>συνδέσεις</em> και όχι οι αποστάσεις.
```
Evidence: A GPS map does show distances; the standard example is the metro map: https://en.wikipedia.org/w/index.php?title=Topological_map&action=raw : «A good example are the transit maps for the London Underground and the New York City Subway».

OLD:
```
Στην <strong data-end="1986" data-start="1963">αναγνώριση προσώπου</strong> και εικόνων.
```
NEW:
```
Στην <strong>ανάλυση εικόνων</strong>, π.χ. για να μετρηθούν τα ξεχωριστά κομμάτια ή οι τρύπες σε μια ψηφιακή εικόνα.
```
Evidence: Face recognition does not rest on topology; counting components and holes (Euler number) is a standard image operation, https://www.mathworks.com/help/images/ref/bweuler.html .

OLD:
```
ή το ανθρώπινο εγκέφαλο
```
NEW:
```
ή ο ανθρώπινος εγκέφαλος
```
Evidence: Grammar.

OLD:
```
Παίζει ρόλο στην <strong data-end="1463" data-start="1442">τεχνητή νοημοσύνη</strong> και στη <strong data-end="1491" data-start="1472">μηχανική μάθηση</strong>, όταν θέλουμε να κατανοήσουμε πολύπλοκες δομές δεδομένων πέρα από την ευκλείδεια γεωμετρία.
```
NEW:
```
Εμφανίζεται και στη <strong>μηχανική μάθηση</strong>, όταν θέλουμε να περιγράψουμε το «σχήμα» πολύπλοκων δεδομένων.
```
Evidence: Overstatement softened.

## 83 — AI and capitalism
OLD:
```
alt="Editorial hero with glowing AI brain and balance scale, left bright city with drones and supply chain efficiency, right dark corporate towers with surveillance cameras and data streams, 16:9.  Ελληνικά: Editorial hero 16:9 με φωτεινό εγκέφαλο AI και ζυγαριά στο κέντρο, αριστερά φωτεινή πόλη με drones και αποδοτικές εφοδιαστικές, δεξιά σκοτεινοί ουρανοξύστες με κάμερες επιτήρησης και ροές δεδομένων."
```
NEW:
```
alt="Φωτεινός εγκέφαλος και ζυγαριά στο κέντρο· αριστερά φωτεινή πόλη με drones, δεξιά σκοτεινοί ουρανοξύστες με κάμερες"
```
Evidence: The alt text was the prompt of the image generator in two languages.

OLD:
```
Επιχειρήματα υπέρ της βελτίωσηςα
```
NEW:
```
Επιχειρήματα υπέρ της βελτίωσης
```
Evidence: Typo.

OLD:
```
Επιχειρήματα υπέρ επιδείνωσης προβλημάτων
```
NEW:
```
Επιχειρήματα ότι τα προβλήματα θα χειροτερέψουν
```
Evidence: Awkward: nobody argues «in favour of» a worsening.

OLD:
```
ένα φαινόμενο που ορισμένοι κοινωνικοί επιστήμονες ονομάζουν «καπιταλισμό της επιτήρησης» (surveillance capitalism).
```
NEW:
```
ένα φαινόμενο που η Shoshana Zuboff ονόμασε «καπιταλισμό της επιτήρησης» (surveillance capitalism).
```
Evidence: Named source: https://en.wikipedia.org/w/index.php?title=Surveillance_capitalism&action=raw : «The concept of surveillance capitalism, as described by Shoshana Zuboff …».

OLD:
```
Μια παλιά οικονομική συζήτηση, γνωστή ως <em>«socialist calculation debate»</em> των δεκαετιών 1920-1940, αφορούσε
```
NEW:
```
Μια παλιά οικονομική συζήτηση, γνωστή ως <em>«διαμάχη για τον σοσιαλιστικό υπολογισμό»</em> (socialist calculation debate, κυρίως 1920–1945), αφορούσε
```
Evidence: Greek name; from Mises 1920 to Hayek, The Use of Knowledge in Society, 1945: https://en.wikipedia.org/w/index.php?title=Socialist_calculation_debate&action=raw

OLD:
```
Ορισμένοι οικονομολόγοι υποστηρίζουν σήμερα ότι η τεράστια υπολογιστική ισχύς της AI θα μπορούσε τελικά να κάνει εφικτό κάτι που παλιότερα θεωρούνταν αδύνατο σε πραγματικό χρόνο — ανοίγοντας ξανά τη συζήτηση για εναλλακτικά οικονομικά μοντέλα πέρα από την παραδοσιακή αγορά.
```
NEW:
```
Ορισμένοι μελετητές υποστηρίζουν σήμερα ότι η μεγάλη υπολογιστική ισχύς θα μπορούσε να κάνει εφικτό αυτό που τότε θεωρούνταν αδύνατο. Άλλοι απαντούν ότι το πρόβλημα δεν είναι οι πράξεις αλλά η πληροφορία: οι προτιμήσεις και οι τοπικές γνώσεις φανερώνονται μέσα από τις ίδιες τις αγορές.
```
Evidence: The counter-argument (Hayek 1945: knowledge is dispersed) was missing in a text that promises both sides.

## 84 — Workflow automation
OLD:
```
alt="Futuristic digital illustration showing AI systems and neural networks automating workflows with glowing data streams and vibrant colors."
```
NEW:
```
alt="Ανθρωπόμορφο ρομπότ με λευκό κράνος σε χώρο εργοστασίου"
```
Evidence: The alt text describes another picture, in English.

OLD:
```
έχουν αλλάξει ριζικά τον τρόπο με τον οποίο οργανώνονται και εκτελούνται οι επιχειρησιακές ροές εργασίας.
```
NEW:
```
αλλάζουν τον τρόπο με τον οποίο οργανώνονται πολλές ροές εργασίας στις επιχειρήσεις.
```
Evidence: Overstatement softened.

OLD:
```
Η μετάβαση από χειροκίνητες διαδικασίες σε <strong data-end="917" data-start="877">αυτόνομες, αυτοβελτιούμενες υποδομές</strong> δεν αποτελεί πλέον μελλοντική προοπτική, αλλά <strong data-end="993" data-start="964">πραγματικότητα σε εξέλιξη</strong>.
```
NEW:
```
Η πλήρης αυτοματοποίηση παραμένει στόχος: στην πράξη αυτοματοποιούνται επιμέρους βήματα και ο άνθρωπος ελέγχει το αποτέλεσμα.
```
Evidence: No source was found for fully autonomous, self-improving workflows as an established reality; softened.

OLD:
```
Οι παραδοσιακές μέθοδοι αυτοματοποίησης, όπως τα cron jobs ή τα απλά scripts, έχουν πλέον ξεπεραστεί.<br data-end="1164" data-start="1161" />
Στη θέση τους εισέρχονται <strong data-end="1209" data-start="1190">ευφυή συστήματα</strong> που συνδυάζουν ανάλυση δεδομένων, ταξινόμηση, πρόβλεψη και αυτοπροσαρμογή.
```
NEW:
```
Οι παραδοσιακές μέθοδοι αυτοματοποίησης, όπως τα cron jobs (εργασίες που ξεκινούν σε καθορισμένη ώρα) ή τα απλά scripts, εξακολουθούν να χρησιμοποιούνται παντού, γιατί είναι απλές και προβλέψιμες. Πάνω τους προστίθενται σήμερα συστήματα που κάνουν και <strong>ταξινόμηση</strong> ή <strong>πρόβλεψη</strong>.
```
Evidence: Cron is not obsolete: it is documented and in use, e.g. Kubernetes CronJob https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/ , GitHub Actions «schedule».

OLD:
```
η καθαριότητα δεδομένων, η επισημείωση, η παρακολούθηση μοντέλων ή η ανίχνευση σφαλμάτων μπορούν να εκτελούνται <strong data-end="1494" data-start="1460">αυτόματα και με υψηλή ακρίβεια</strong>.
```
NEW:
```
ο καθαρισμός δεδομένων, η επισημείωση, η παρακολούθηση μοντέλων ή η ανίχνευση σφαλμάτων μπορούν να γίνονται <strong>σε μεγάλο βαθμό αυτόματα</strong>. Η ακρίβεια εξαρτάται από τα δεδομένα και πρέπει να μετριέται.
```
Evidence: «καθαριότητα» is not the term; accuracy is not guaranteed.

OLD:
```
Τα συστήματα αυτά μαθαίνουν από προηγούμενα δεδομένα και βελτιώνουν συνεχώς τη συμπεριφορά τους, μειώνοντας δραματικά την ανθρώπινη παρέμβαση.
```
NEW:
```
Τα συστήματα αυτά μαθαίνουν από προηγούμενα δεδομένα. Δεν βελτιώνονται όμως μόνα τους: όταν αλλάζουν τα δεδομένα, χρειάζονται έλεγχο και νέα εκπαίδευση.
```
Evidence: Data/concept drift: https://en.wikipedia.org/wiki/Concept_drift : predictions become less accurate as time passes.

OLD:
```
<strong data-end="1789" data-start="1769">Μείωση σφαλμάτων</strong> χάρη σε προγνωστικά και αυτοδιορθωτικά μοντέλα.
```
NEW:
```
<strong>Λιγότερα σφάλματα απροσεξίας</strong> σε επαναλαμβανόμενα βήματα, με τον κίνδυνο όμως νέων λαθών από το ίδιο το μοντέλο.
```
Evidence: «Self-correcting models» unsupported.

OLD:
```
Η σύνδεση της αυτοματοποίησης με το AI δημιουργεί ένα <strong data-end="2066" data-start="2043">κλειστό οικοσύστημα</strong> που μπορεί να επιτηρεί, αξιολογεί και αναβαθμίζει τη ροή εργασίας χωρίς συνεχή εποπτεία.
```
NEW:
```
Όσο πιο σημαντική είναι μια απόφαση, τόσο περισσότερο χρειάζεται <strong>ανθρώπινη εποπτεία</strong>. Για τα συστήματα υψηλού κινδύνου την απαιτεί και ο κανονισμός της Ευρωπαϊκής Ένωσης για την τεχνητή νοημοσύνη (άρθρο 14).
```
Evidence: Regulation (EU) 2024/1689, Article 14 «Human oversight», https://artificialintelligenceact.eu/article/14/ : «High-risk AI systems shall be designed and developed in such a way … that they can be effectively overseen by natural persons».

OLD:
```
Η εξέλιξη της <strong data-end="2265" data-start="2221">τεχνητής νοημοσύνης γενικού σκοπού (AGI)</strong> και των <strong data-end="2320" data-start="2274">αυτόνομων πρακτόρων λογισμικού (AI Agents)</strong> αναμένεται να οδηγήσει σε <strong data-end="2392" data-start="2347">πλήρη αυτονομία επιχειρησιακών συστημάτων</strong>.
```
NEW:
```
Οι <strong>πράκτορες λογισμικού (AI agents)</strong> εκτελούν σειρές από βήματα με λιγότερες οδηγίες. Το αν θα οδηγήσουν κάποτε σε πλήρη αυτονομία, ή στη λεγόμενη τεχνητή γενική νοημοσύνη (AGI), είναι ανοιχτό ζήτημα.
```
Evidence: AGI = artificial general intelligence, not «general purpose AI»; the forecast is not established.

OLD:
```
<strong data-end="2731" data-start="2693">αποδεικνύεται στρατηγικής σημασίας</strong> για την αποδοτικότητα και τη βιωσιμότητα των σύγχρονων οργανισμών.
```
NEW:
```
μπορεί να εξοικονομήσει χρόνο, αρκεί κάθε βήμα να ελέγχεται.
```
Evidence: Overstatement softened.

OLD:
```
Η μετάβαση από τον χειροκίνητο έλεγχο στην <strong data-end="2864" data-start="2844">έξυπνη αυτονομία</strong> δεν είναι απλώς τεχνολογική εξέλιξη — είναι <strong data-end="2947" data-start="2909">νέο μοντέλο σκέψης και λειτουργίας</strong>.
```
NEW:
```
Το πρακτικό ερώτημα δεν είναι «όλα ή τίποτα», αλλά ποια βήματα αξίζει να αυτοματοποιηθούν και ποιος απαντά για το αποτέλεσμα.
```
Evidence: Hype replaced; consistent with the corrected text.

## 85 — Python
OLD:
```
<h3 data-end="184" data-start="129"><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgl6iMS1nbiASr0oBq5HEfIM7YK4KnFGHDgaxJ_ALg0rtP9RGiXkDnXQgrc0y-EQXTk4rjUSxW9Lshv5O-dUrCabS52PUvFhUMFLtczYVDE5tdoUOQGjY5EtoT0C5W1Nc3fDPkdgWabEmJCMqHWQCtRkJm1EjZsC6YO8CrDEVJI_azteUKQVPoSTtlvSns/s1072/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-10-22%20075618.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" alt="Λογότυπο της Python με δύο φίδια και τη λέξη Python στο κέντρο" border="0" data-original-height="715" data-original-width="1072" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgl6iMS1nbiASr0oBq5HEfIM7YK4KnFGHDgaxJ_ALg0rtP9RGiXkDnXQgrc0y-EQXTk4rjUSxW9Lshv5O-dUrCabS52PUvFhUMFLtczYVDE5tdoUOQGjY5EtoT0C5W1Nc3fDPkdgWabEmJCMqHWQCtRkJm1EjZsC6YO8CrDEVJI_azteUKQVPoSTtlvSns/s1600/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-10-22%20075618.png" /></a></div>
```
NEW:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgl6iMS1nbiASr0oBq5HEfIM7YK4KnFGHDgaxJ_ALg0rtP9RGiXkDnXQgrc0y-EQXTk4rjUSxW9Lshv5O-dUrCabS52PUvFhUMFLtczYVDE5tdoUOQGjY5EtoT0C5W1Nc3fDPkdgWabEmJCMqHWQCtRkJm1EjZsC6YO8CrDEVJI_azteUKQVPoSTtlvSns/s1072/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-10-22%20075618.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" alt="Λογότυπο της Python με δύο φίδια και τη λέξη Python στο κέντρο" border="0" data-original-height="715" data-original-width="1072" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgl6iMS1nbiASr0oBq5HEfIM7YK4KnFGHDgaxJ_ALg0rtP9RGiXkDnXQgrc0y-EQXTk4rjUSxW9Lshv5O-dUrCabS52PUvFhUMFLtczYVDE5tdoUOQGjY5EtoT0C5W1Nc3fDPkdgWabEmJCMqHWQCtRkJm1EjZsC6YO8CrDEVJI_azteUKQVPoSTtlvSns/s1600/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-10-22%20075618.png" /></a></div><h3>
```
Evidence: A block element was inside the heading.

OLD:
```
Δημιουργήθηκε το 1991 από τον <strong data-end="336" data-start="316">Guido van Rossum</strong> και σχεδιάστηκε
```
NEW:
```
Τη δημιούργησε ο Ολλανδός <strong>Guido van Rossum</strong>, που άρχισε να τη γράφει τον Δεκέμβριο του 1989 και την κυκλοφόρησε για πρώτη φορά τον Φεβρουάριο του 1991. Σχεδιάστηκε
```
Evidence: https://en.wikipedia.org/w/index.php?title=Python_(programming_language)&action=raw : «Python implementation began in December 1989. Van Rossum first released it in 1991 as Python 0.9.0» (released 20 February 1991).

OLD:
```
Ήταν μεγάλος θαυμαστής της σειράς <em data-end="777" data-start="745">“Monty Python’s Flying Circus”</em>, που ξεχώριζε για το <strong data-end="826" data-start="799">χιούμορ και τη φαντασία</strong> της.<br data-end="834" data-start="831" />
Ήθελε, λοιπόν, η νέα του γλώσσα να είναι <strong data-end="912" data-start="875">έξυπνη, ευχάριστη και δημιουργική</strong> — όχι υπερβολικά σοβαρή όπως πολλές άλλες.
```
NEW:
```
Όταν άρχισε να γράφει τη γλώσσα, διάβαζε τα σενάρια της σειράς του BBC <em>“Monty Python’s Flying Circus”</em>.<br />
Ήθελε ένα όνομα <strong>σύντομο, μοναδικό και λίγο μυστηριώδες</strong>.
```
Evidence: Official FAQ, https://docs.python.org/3/faq/general.html : «When he began implementing Python, Guido van Rossum was also reading the published scripts from “Monty Python’s Flying Circus”, a BBC comedy series from the 1970s. Van Rossum thought he needed a name that was short, unique, and slightly mysterious».

OLD:
```
Ο κώδικας της μοιάζει με φυσική γλώσσα, γεγονός που την κάνει <strong data-end="1182" data-start="1157">ιδανική για αρχάριους</strong>, ενώ παράλληλα προσφέρει <strong data-end="1233" data-start="1208">τεράστιες δυνατότητες</strong> για επαγγελματίες προγραμματιστές και ερευνητές.
```
NEW:
```
Ο κώδικάς της διαβάζεται εύκολα, γι’ αυτό είναι <strong>κατάλληλη για αρχάριους</strong>, ενώ με τις βιβλιοθήκες της τη χρησιμοποιούν και επαγγελματίες προγραμματιστές και ερευνητές.
```
Evidence: Typo (κώδικάς της) and hype.

OLD:
```
<span aria-hidden="true" class="ms-0.5 inline-block align-middle leading-none"><svg class="block h-[0.75em] w-[0.75em] stroke-current stroke-[0.75]" data-rtl-flip="" fill="currentColor" height="20" viewbox="0 0 20 20" width="20" xmlns="http://www.w3.org/2000/svg"><path d="M14.3349 13.3301V6.60645L5.47065 15.4707C5.21095 15.7304 4.78895 15.7304 4.52925 15.4707C4.26955 15.211 4.26955 14.789 4.52925 14.5293L13.3935 5.66504H6.66011C6.29284 5.66504 5.99507 5.36727 5.99507 5C5.99507 4.63273 6.29284 4.33496 6.66011 4.33496H14.9999L15.1337 4.34863C15.4369 4.41057 15.665 4.67857 15.665 5V13.3301C15.6649 13.6973 15.3672 13.9951 14.9999 13.9951C14.6327 13.9951 14.335 13.6973 14.3349 13.3301Z"></path></svg></span>
```
NEW:
```

```
Evidence: Copied icon of a chat interface inside the link.

OLD:
```
Μέσα σε λίγα λεπτά μπορείς να γράψεις το πρώτο σου πρόγραμμα και να κάνεις το πρώτο βήμα στον κόσμο του προγραμματισμού!
```
NEW:
```
Σε λίγα λεπτά μπορείς να γράψεις το πρώτο σου πρόγραμμα. Για παράδειγμα, άλλαξε το <code>x = 5</code> σε <code>x = 12</code>: το αποτέλεσμα γίνεται 144.
```
Evidence: 12**2 = 144; the program of the post was run and prints «Το τετράγωνο του 5 είναι 25».

OLD:
```
<pre class="overflow-visible!" data-end="1771" data-start="1655">
```
NEW:
```
<pre style="overflow-x: auto;">
```
Evidence: The code line made the page 544 px wide on a 390 px phone; now only the box scrolls.

OLD:
```
<pre class="overflow-visible!" data-end="1847" data-start="1812">
```
NEW:
```
<pre style="overflow-x: auto;">
```
Evidence: Same.

## 86 — Master degrees after mathematics
OLD:
```
alt="Από το Μαθηματικό στην Αγορά Εργασίας: Ποιες Μεταπτυχιακές Εξειδικεύσεις Ανοίγουν Νέους Δρόμους"
```
NEW:
```
alt="Νέος άνδρας διαβάζει σε γραφείο με λάμπα, μπροστά σε πίνακα με σημειώσεις"
```
Evidence: Alt text describes the picture.

OLD:
```
Ωστόσο, στη σημερινή αγορά εργασίας, αυτό το θεμέλιο από μόνο του σπάνια αρκεί. Το ερώτημα που απασχολεί τους περισσότερους νέους αποφοίτους είναι ξεκάθαρο:
```
NEW:
```
Εκτός από την εκπαίδευση, πολλές θέσεις ζητούν και εξειδικευμένες γνώσεις. Το ερώτημα για έναν νέο απόφοιτο είναι:
```
Evidence: «rarely enough» and «most graduates» have no source; teaching, the usual path, was not mentioned.

OLD:
```
Η απάντηση συχνά κρύβεται στο <strong data-end="753" data-start="737">μεταπτυχιακό</strong>. Όχι όμως σε οποιοδήποτε, αλλά σε εκείνο
```
NEW:
```
Μια συνηθισμένη απάντηση είναι ένα <strong>μεταπτυχιακό</strong>, και ιδίως εκείνο
```
Evidence: Overstatement softened.

OLD:
```
Σήμερα, κάθε εταιρεία – από τράπεζες μέχρι πλατφόρμες κοινωνικών δικτύων – στηρίζεται στα δεδομένα.
```
NEW:
```
Σήμερα πολλές εταιρείες – από τράπεζες μέχρι πλατφόρμες κοινωνικών δικτύων – στηρίζονται στα δεδομένα.
```
Evidence: Overstatement softened.

OLD:
```
Η ζήτηση για αποφοίτους που συνδυάζουν μαθηματικά και οικονομικά μεγαλώνει συνεχώς. Ειδικοί
```
NEW:
```
Οι τράπεζες και οι ασφαλιστικές χρειάζονται ανθρώπους που συνδυάζουν μαθηματικά και οικονομικά. Ειδικοί
```
Evidence: «demand grows continuously» has no source in the text and none was found for Greece.

OLD:
```
εργάζονται σε τράπεζες, ασφαλιστικές εταιρείες και χρηματοπιστωτικά ιδρύματα, σχεδιάζοντας μοντέλα υπολογισμού πιθανότητας ζημιών και αποδόσεων επενδύσεων.
```
NEW:
```
σχεδιάζουν μοντέλα που υπολογίζουν την πιθανότητα ζημιών και την απόδοση επενδύσεων. Στην Ελλάδα το επάγγελμα του αναλογιστή απαιτεί ειδικές εξετάσεις (Π.Δ. 53/2013).
```
Evidence: Π.Δ. 53/2013, https://www.taxheaven.gr/law/Π.Δ. 53/2013/arthro/4 (WebSearch excerpt): «υπόκειται σε εξετάσεις που διενεργούνται δύo (2) φορές το χρόνο … ενώπιον εξεταστικής επιτροπής». Also the repetition of the banks and insurers is removed.

OLD:
```
Οι αλγόριθμοι AI, όπως το <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=what+is+machine+learning&amp;bbid=7136655045781905113&amp;bpid=6463352385876552592" target="_blank">machine learning</a> και το deep learning, βασίζονται άμεσα στα μαθηματικά.
```
NEW:
```
Η μηχανική μάθηση (machine learning) και η βαθιά μάθηση (deep learning) βασίζονται άμεσα στα μαθηματικά: γραμμική άλγεβρα, πιθανότητες, βελτιστοποίηση.
```
Evidence: Machine learning is a field, not an algorithm.

OLD:
```
υπάρχουν και εξειδικεύσεις που κερδίζουν έδαφος με ταχύ ρυθμό:
```
NEW:
```
υπάρχουν και νεότερες ή πιο ειδικές κατευθύνσεις:
```
Evidence: Overstatement softened.

OLD:
```
Μαθηματική Βιολογία και Περιβαλλοντική Μοντελοποίηση (Mathematical Biology &amp; Environmental Modeling)
```
NEW:
```
Περιβαλλοντική Μοντελοποίηση (Environmental Modeling)
```
Evidence: Mathematical biology is already in the first list.

OLD:
```
Το πτυχίο Μαθηματικών δεν είναι ποτέ περιορισμός. Είναι η <strong data-end="3703" data-start="3693">πυξίδα</strong> που δείχνει τον δρόμο. Η σωστή εξειδίκευση είναι η <strong data-end="3765" data-start="3755">γέφυρα</strong> που μετατρέπει τη θεωρητική γνώση σε επαγγελματική ευκαιρία.
```
NEW:
```
Το πτυχίο Μαθηματικών δίνει τη βάση και η εξειδίκευση τη συνδέει με ένα επάγγελμα.
```
Evidence: Overstatement softened.

OLD:
```
οι δυνατότητες για τους αποφοίτους Μαθηματικών είναι σήμερα περισσότερες από ποτέ.
```
NEW:
```
υπάρχουν αρκετοί δρόμοι πέρα από τη διδασκαλία. Πριν από μια αίτηση αξίζει να δει κανείς το πρόγραμμα σπουδών, τα δίδακτρα και το πού εργάζονται οι απόφοιτοι.
```
Evidence: «more than ever» unsupported.

## 87 — Gauss, Ceres, least squares
OLD:
```
alt="Από τον Ουρανό στη Μηχανική Μάθηση: Πώς ο Gauss Εφηύρε τη Λειτουργία Απώλειας"
```
NEW:
```
alt="Φανταστική σκηνή: άνθρωπος με χαρτί στο χέρι κοιτάζει έναν τεράστιο πλανήτη πάνω από μια πόλη"
```
Evidence: Alt text; the figure is seen from behind, it is not a portrait.

OLD:
```
Το 1801, ο Ιταλός αστρονόμος <strong data-end="423" data-start="404">Giuseppe Piazzi</strong> παρατήρησε ένα νέο ουράνιο σώμα, που έμοιαζε με μικρό πλανήτη. Το ονόμασε <strong data-end="507" data-start="498">Ceres</strong>.<br data-end="511" data-start="508" />
Για 40 ημέρες, οι αστρονόμοι κατέγραφαν τη θέση του με προσοχή, ώσπου μια μέρα, το σώμα <strong data-end="633" data-start="599">εξαφανίστηκε πίσω από τον Ήλιο</strong>.<br data-end="637" data-start="634" />
Η ανακάλυψη κινδύνευε να χαθεί — μαζί της κι ένα κομμάτι της ανθρώπινης περιέργειας για το σύμπαν.
```
NEW:
```
Την 1η Ιανουαρίου 1801 ο Ιταλός αστρονόμος <strong>Giuseppe Piazzi</strong> είδε από το Παλέρμο ένα άγνωστο ουράνιο σώμα, τη <strong>Δήμητρα</strong> (Ceres), που σήμερα κατατάσσεται στους πλανήτες νάνους. Την παρατήρησε 24 φορές ως τις 11 Φεβρουαρίου. Ώσπου να μάθουν το νέο οι άλλοι αστρονόμοι, η Δήμητρα είχε χαθεί <strong>μέσα στη λάμψη του Ήλιου</strong>.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Ceres_(dwarf_planet)&action=raw : «Piazzi observed Ceres twenty-four times, the final sighting occurring on 11 February 1801»; «too close to the Sun's glare for other astronomers to confirm Piazzi's observations». Only Piazzi observed it, not «the astronomers».

OLD:
```
Ο Νεαρός που Υπολόγισε την Τροχιά του Αόρατου Πλανήτη
```
NEW:
```
Πώς ξαναβρέθηκε η Δήμητρα
```
Evidence: Hype.

OLD:
```
Ο Gauss είχε μια πρωτοποριακή ιδέα: τα λάθη στις αστρονομικές παρατηρήσεις δεν είναι τυχαία, αλλά <strong data-end="1096" data-start="1048">κατανέμονται σύμφωνα με έναν μαθηματικό νόμο</strong>.<br data-end="1100" data-start="1097" />
Υπέθεσε ότι τα σφάλματα των μετρήσεων ακολουθούν μια <strong data-end="1185" data-start="1153">κανονική (Gaussian) κατανομή</strong> — μια καμπύλη συμμετρική γύρω από τη μέση τιμή.
```
NEW:
```
Ο Gauss υπολόγισε την τροχιά με δική του μέθοδο, ξεκινώντας από λίγες παρατηρήσεις του Piazzi. Τον Δεκέμβριο του 1801 οι von Zach και Olbers ξαναβρήκαν τη Δήμητρα κοντά στη θέση που είχε προβλέψει.</p><p style="text-align: justify;">Αργότερα ο ίδιος είπε ότι χρησιμοποιούσε από το 1795 τη <strong>μέθοδο των ελαχίστων τετραγώνων</strong>. Δεν είναι όμως βέβαιο σε ποιο βαθμό την εφάρμοσε στη Δήμητρα, γιατί το 1801 δεν εξήγησε πώς δούλεψε. Πρώτος τη δημοσίευσε ο Γάλλος <strong>Legendre</strong>, το 1805. Ο Gauss τη δημοσίευσε το 1809 και τη συνέδεσε με τις πιθανότητες: τα σφάλματα είναι τυχαία, αλλά ακολουθούν έναν νόμο, την <strong>κανονική κατανομή</strong>.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Ceres_(dwarf_planet)&action=raw : «On 31 December 1801, von Zach and … Olbers found Ceres near the predicted position» (MacTutor gives 7 December, https://mathshistory.st-andrews.ac.uk/Biographies/Gauss/ : «Although he did not disclose his methods at the time, Gauss had used his least squares approximation method»). https://math.berkeley.edu/~mgu/MA221/Ceres_Presentation.pdf (WebSearch excerpt): «ambiguous whether Gauss applied theory of least squares to Ceres». https://en.wikipedia.org/w/index.php?title=Least_squares&action=raw : «The first clear and concise exposition of the method of least squares was published by Legendre in 1805 … In 1809 Gauss published his method … he claimed to have been in possession of the method of least squares since 1795 … connecting the method of least squares with the principles of probability and to the normal distribution». «Errors are not random» was wrong.

OLD:
```
Με βάση αυτή την ιδέα, διατύπωσε μια αρχή:<br data-end="1282" data-start="1279" />
η πιο πιθανή τροχιά του Ceres είναι εκείνη που <strong data-end="1387" data-start="1329">ελαχιστοποιεί το άθροισμα των τετραγώνων των σφαλμάτων</strong> — δηλαδή τη σημερινή <strong data-end="1437" data-start="1409">Mean Squared Error (MSE)</strong>.
```
NEW:
```
Με κανονικά σφάλματα, η πιο πιθανή τροχιά είναι εκείνη που <strong>ελαχιστοποιεί το άθροισμα των τετραγώνων των σφαλμάτων</strong>. Αν το διαιρέσουμε με το πλήθος n των μετρήσεων, παίρνουμε το σημερινό <strong>μέσο τετραγωνικό σφάλμα</strong> (Mean Squared Error, MSE), που ελαχιστοποιείται στο ίδιο σημείο:</p><p>\[ \text{MSE}=\frac{1}{n}\sum_{i=1}^{n}\left(y_i-\hat{y}_i\right)^2 \]
```
Evidence: The sum and the mean differ by the factor 1/n; same minimiser. For normal errors the likelihood is ∏exp(−e²/2σ²), so maximum likelihood = minimum of Σe². https://mathworld.wolfram.com/LeastSquaresFitting.html

OLD:
```
Με τη βοήθεια αυτού του μοντέλου, ο Gauss <strong data-end="1515" data-start="1484">προέβλεψε τη θέση του Ceres</strong> με εκπληκτική ακρίβεια, επιτρέποντας στους αστρονόμους να το ξαναβρούν όταν βγήκε πίσω από τον Ήλιο.<br data-end="1619" data-start="1616" />
Ήταν μια στιγμή όπου τα μαθηματικά <strong data-end="1681" data-start="1654">έδωσαν σχήμα στο αόρατο</strong>.
```
NEW:
```
Εδώ y είναι οι τιμές που μετρήσαμε και ŷ οι τιμές που προβλέπει το μοντέλο.
```
Evidence: The recovery is told above; the symbols of the new formula are explained.

OLD:
```
Η ιδέα του Gauss δεν έμεινε στα τηλεσκόπια.<br data-end="1785" data-start="1782" />
Η ίδια αρχή — η <strong data-end="1833" data-start="1801">ελαχιστοποίηση του σφάλματος</strong> — έγινε ο θεμέλιος λίθος των <strong data-end="1895" data-start="1863">αλγορίθμων μηχανικής μάθησης</strong> δύο αιώνες αργότερα.
```
NEW:
```
Η ίδια αρχή, η <strong>ελαχιστοποίηση του σφάλματος</strong>, είναι σήμερα βασική στους αλγορίθμους μηχανικής μάθησης.
```
Evidence: Overstatement softened.

OLD:
```
κάνει το ίδιο πράγμα που έκανε ο Gauss:<br data-end="2032" data-start="2029" />
προσπαθεί
```
NEW:
```
κάνει κάτι παρόμοιο: προσπαθεί
```
Evidence: A network has a non-linear model and an iterative search.

OLD:
```
Αυτή η διαφορά μετριέται από τη <strong data-end="2230" data-start="2213">Loss Function</strong> — τη «λειτουργία απώλειας».<br data-end="2261" data-start="2258" />
Και η πιο κλασική μορφή της, η <strong data-end="2299" data-start="2292">MSE</strong>, είναι ακριβώς η μαθηματική σκιά της ανακάλυψης του Gauss.
```
NEW:
```
Αυτή η διαφορά μετριέται από τη <strong>συνάρτηση απώλειας</strong> (loss function). Μια από τις πιο κλασικές είναι το MSE, δηλαδή τα ελάχιστα τετράγωνα των Legendre και Gauss. Ο ίδιος ο όρος είναι νεότερος: καθιερώθηκε στη στατιστική από τον Abraham Wald, στα μέσα του 20ού αιώνα.
```
Evidence: «function» is συνάρτηση, not λειτουργία. https://en.wikipedia.org/w/index.php?title=Loss_function&action=raw : «The concept, as old as Laplace, was reintroduced in statistics by Abraham Wald in the middle of the 20th century». So Gauss did not «invent the loss function».

OLD:
```
Ουσιαστικά, ο Gauss έθεσε τις βάσεις για την ιδέα της <strong data-end="2531" data-start="2462">Εμπειρικής Ελαχιστοποίησης Κινδύνου (Empirical Risk Minimization)</strong>.
```
NEW:
```
Τα ελάχιστα τετράγωνα είναι ειδική περίπτωση μιας γενικότερης αρχής, της <strong>ελαχιστοποίησης του εμπειρικού κινδύνου</strong> (Empirical Risk Minimization), που μελετήθηκε συστηματικά στον 20ό αιώνα, κυρίως από τον Vladimir Vapnik.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Empirical_risk_minimization&action=raw  cites V. Vapnik, Principles of Risk Minimization for Learning Theory (1992); Gauss did not lay its foundations. The Greek translation is corrected: the risk is empirical, not the minimisation.

OLD:
```
, όπως ο Gauss ελαχιστοποίησε το άθροισμα των αποκλίσεων στις παρατηρήσεις του Ceres.
```
NEW:
```
.
```
Evidence: Not documented for Ceres; and the sum of squares, not «of deviations».

OLD:
```
είναι μια διαφορετική μαθηματική εκδοχή αυτής της ίδιας φιλοσοφίας:<br data-end="2886" data-start="2883" />
να ανακαλύπτουμε την <strong data-end="2959" data-start="2907">πιο πιθανή αλήθεια μέσα σε έναν ωκεανό δεδομένων</strong>.
```
NEW:
```
ορίζει με διαφορετικό τρόπο τι σημαίνει «μεγάλο λάθος». Το MSE αντιστοιχεί στην υπόθεση κανονικών σφαλμάτων και το cross-entropy σε πιθανότητες κατηγοριών. Το hinge loss δεν προέρχεται από πιθανότητες, αλλά από το περιθώριο που χωρίζει δύο κατηγορίες.
```
Evidence: Hinge loss is the margin loss of support vector machines, not a likelihood: https://en.wikipedia.org/wiki/Hinge_loss : «used for "maximum-margin" classification».

OLD:
```
Στην αστρονομία του 19ου αιώνα, το σφάλμα ήταν εμπόδιο.<br data-end="3210" data-start="3207" />
Στη μηχανική μάθηση του 21ου, το σφάλμα είναι <strong data-end="3276" data-start="3256">πηγή πληροφορίας</strong>.<br data-end="3280" data-start="3277" />
Κάθε βήμα βελτιστοποίησης, κάθε gradient descent, είναι ένας μικρός φόρος τιμής στη στιγμή που ένας νεαρός Γερμανός υπολόγισε την τροχιά ενός αόρατου κόσμου.
```
NEW:
```
Στη μηχανική μάθηση το σφάλμα είναι <strong>πηγή πληροφορίας</strong>: η κλίση της συνάρτησης απώλειας δείχνει προς τα πού πρέπει να αλλάξουν οι παράμετροι (gradient descent).
```
Evidence: Rhetoric replaced by the fact.

OLD:
```
Από τον Ceres στα Νευρωνικά Δίκτυα
```
NEW:
```
Από τη Δήμητρα στα νευρωνικά δίκτυα
```
Evidence: Greek name of Ceres.

OLD:
```
Η τροχιά του Ceres δεν ήταν απλώς μια ανακάλυψη στον ουρανό· ήταν ένα <strong data-end="3579" data-start="3557">πνευματικό ορόσημο</strong>.<br data-end="3583" data-start="3580" />
Από εκείνη τη στιγμή, ο άνθρωπος κατάλαβε ότι μπορεί να <strong data-end="3663" data-start="3639">προβλέψει το άγνωστο</strong> όχι μόνο με όραση, αλλά με μαθηματική λογική.
```
NEW:
```
Η πρόβλεψη για τη Δήμητρα έκανε τον Gauss γνωστό σε όλη την Ευρώπη. Δεν ήταν η πρώτη πρόβλεψη της αστρονομίας: η επιστροφή του κομήτη του Halley είχε προβλεφθεί ήδη τον 18ο αιώνα. Έδειξε όμως πόσα μπορεί να δώσει μια καλή μέθοδος από λίγα δεδομένα.
```
Evidence: «From that moment man understood…» is false: Halley predicted the return of the comet, seen in 1758, https://en.wikipedia.org/wiki/Halley%27s_Comet . Fame through Ceres: https://thatsmaths.com/2021/06/24/gauss-predicts-the-orbit-of-ceres/ .

OLD:
```
Κάθε φορά που ένα μοντέλο AI ελαχιστοποιεί τη loss function του, συνεχίζει εκείνο το έργο.<br data-end="3806" data-start="3803" />
Αναζητά, όπως και ο Gauss, <strong data-end="3905" data-start="3833">το μονοπάτι της αρμονίας ανάμεσα στα δεδομένα και την πραγματικότητα</strong>.
```
NEW:
```
Κάθε φορά που ένα μοντέλο AI ελαχιστοποιεί τη συνάρτηση απώλειάς του, εφαρμόζει μια συγγενική ιδέα: διαλέγει εκείνες τις παραμέτρους που ταιριάζουν καλύτερα στα <strong>δεδομένα</strong>.
```
Evidence: Same.

## 88 — Differential geometry and GPS
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgXhY6qOo0sITt4m1F-Sg65GD9Sd5A6zBsA6-WrLxLvHOcHn1UKgzus7dHv_gW2yEelHeCblv-7jB5NU-eWBOnZT_DAV-eYRq1qvI3RE3SAYU8WdNUG2AIaq2eFMU7phhRkmE-NQZn13sC-l4VEi3mZHdLKgjPEcev-5zCX3T-XNg2Sl-p-L8AP2p3uVpQ/s600/0ee7b34f-ce39-421f-aaa5-a9aafb0ca346.jpg" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:600px;max-width:100%;" alt="Εικονογράφηση δορυφόρων GPS γύρω από τη Γη με καμπύλες γεωδαιτικές γραμμές." border="0" data-original-height="600" data-original-width="600" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgXhY6qOo0sITt4m1F-Sg65GD9Sd5A6zBsA6-WrLxLvHOcHn1UKgzus7dHv_gW2yEelHeCblv-7jB5NU-eWBOnZT_DAV-eYRq1qvI3RE3SAYU8WdNUG2AIaq2eFMU7phhRkmE-NQZn13sC-l4VEi3mZHdLKgjPEcev-5zCX3T-XNg2Sl-p-L8AP2p3uVpQ/s1600/0ee7b34f-ce39-421f-aaa5-a9aafb0ca346.jpg" /></a></div>
```
NEW:
```
<svg viewBox="0 0 360 260" role="img" aria-label="Τέσσερις δορυφόροι στέλνουν ευθύγραμμα σήματα σε έναν δέκτη στην επιφάνεια της Γης, ενώ η διαδρομή από τον δέκτη προς τον προορισμό ακολουθεί την καμπύλη επιφάνεια" style="display: block; height: auto; margin: 16px auto; max-width: 100%; width: 480px;" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="360" height="260" fill="#eef4f8"></rect><circle cx="180" cy="330" r="190" fill="#cfe3d2" stroke="#6b8f71" stroke-width="2"></circle><line x1="30" y1="70" x2="134.0" y2="145.6" stroke="#1f77b4" stroke-width="2" stroke-dasharray="6 5"></line><rect x="23" y="63" width="14" height="14" fill="#344e63"></rect><rect x="9" y="66" width="11" height="8" fill="#5b8bb0"></rect><rect x="40" y="66" width="11" height="8" fill="#5b8bb0"></rect><line x1="100" y1="34" x2="134.0" y2="145.6" stroke="#1f77b4" stroke-width="2" stroke-dasharray="6 5"></line><rect x="93" y="27" width="14" height="14" fill="#344e63"></rect><rect x="79" y="30" width="11" height="8" fill="#5b8bb0"></rect><rect x="110" y="30" width="11" height="8" fill="#5b8bb0"></rect><line x1="190" y1="40" x2="134.0" y2="145.6" stroke="#1f77b4" stroke-width="2" stroke-dasharray="6 5"></line><rect x="183" y="33" width="14" height="14" fill="#344e63"></rect><rect x="169" y="36" width="11" height="8" fill="#5b8bb0"></rect><rect x="200" y="36" width="11" height="8" fill="#5b8bb0"></rect><line x1="280" y1="34" x2="134.0" y2="145.6" stroke="#1f77b4" stroke-width="2" stroke-dasharray="6 5"></line><rect x="273" y="27" width="14" height="14" fill="#344e63"></rect><rect x="259" y="30" width="11" height="8" fill="#5b8bb0"></rect><rect x="290" y="30" width="11" height="8" fill="#5b8bb0"></rect><path d="M134.0 145.6 A190 190 0 0 1 286.2 172.5" fill="none" stroke="#c0392b" stroke-width="5"></path><circle cx="134.0" cy="145.6" r="6" fill="#263238"></circle><circle cx="286.2" cy="172.5" r="6" fill="#c0392b"></circle><g font-family="Arial,sans-serif" font-size="15" fill="#263238"><text x="180" y="17" text-anchor="middle">δορυφόροι</text><text x="130" y="172" text-anchor="middle">δέκτης</text><text x="254" y="204" text-anchor="middle">προορισμός</text><text x="180" y="225" text-anchor="middle">Γη</text></g></svg><div style="text-align: center;">Τα σήματα (μπλε) ταξιδεύουν σχεδόν σε ευθεία. Καμπύλη είναι η διαδρομή πάνω στη Γη (κόκκινη).</div>
```
Evidence: The AI picture has garbled map names («Tringyed Nerve Centing Madgganee», «Warsail») and shows no satellites, although the alt text says so. Exact drawing instead: straight signals, curved path on the surface (ar7D_svg.py).

OLD:
```
μέσω της χρήσης του λογισμού. Παρόλο που μοιάζει με ένα καθαρά θεωρητικό πεδίο, αποτελεί το θεμέλιο πάνω στο οποίο λειτουργούν σύγχρονες τεχνολογίες — με πιο χαρακτηριστική το <strong data-end="657" data-start="613">Παγκόσμιο Σύστημα Εντοπισμού Θέσης (GPS)</strong>.
```
NEW:
```
με τον διαφορικό λογισμό. Μοιάζει καθαρά θεωρητική, όμως χρησιμεύει και στην τεχνολογία, π.χ. στο <strong>Παγκόσμιο Σύστημα Εντοπισμού Θέσης (GPS)</strong>.
```
Evidence: The position itself is found by solving four distance equations; geometry of surfaces enters in coordinates, routes and relativity.

OLD:
```
Για να υπολογίσει τη θέση μας, το GPS πρέπει να λάβει υπόψη ότι
```
NEW:
```
Για να δώσει τη θέση μας σε πλάτος, μήκος και ύψος, το GPS πρέπει να λάβει υπόψη ότι
```
Evidence: The computation runs in Cartesian coordinates (ECEF); the ellipsoid enters at the conversion, https://en.wikipedia.org/wiki/Geographic_coordinate_conversion .

OLD:
```
Μια <strong data-end="1048" data-start="1027">γεωδαιτική γραμμή</strong> είναι το "ευθύγραμμο μονοπάτι" πάνω σε μια καμπύλη επιφάνεια. Για τη Γη, οι γεωδαιτικές αντιστοιχούν σε <strong data-end="1173" data-start="1153">μεγάλους κύκλους</strong>, όπως ο ισημερινός ή οι μεσημβρινοί — οι συντομότερες διαδρομές μεταξύ δύο σημείων στην επιφάνεια του πλανήτη.
```
NEW:
```
Μια <strong>γεωδαιτική γραμμή</strong> είναι το «ευθύγραμμο μονοπάτι» πάνω σε μια καμπύλη επιφάνεια· η συντομότερη διαδρομή ανάμεσα σε δύο σημεία είναι γεωδαιτική. Αν θεωρήσουμε τη Γη σφαίρα, οι γεωδαιτικές είναι τα τόξα <strong>μεγάλων κύκλων</strong>. Στο ελλειψοειδές γεωδαιτικές είναι ακόμη ο ισημερινός και οι μεσημβρινοί, οι υπόλοιπες όμως γενικά δεν κλείνουν.
```
Evidence: https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid : «If the Earth is treated as a sphere, the geodesics are great circles (all of which are closed) … slightly oblate ellipsoid: in this case, the equator and the meridians are the only simple closed geodesics».

OLD:
```
Από τη Γεωμετρία στη Πλοήγηση
```
NEW:
```
Πώς βρίσκεται η θέση
```
Evidence: Typo (στη Πλοήγηση) and concrete heading.

OLD:
```
Κάθε δορυφόρος του GPS γνωρίζει τη δική του θέση στο διάστημα και μετρά τον χρόνο που χρειάζεται ένα ραδιοσήμα να φτάσει στη συσκευή του χρήστη.<br data-end="1476" data-start="1473" />
Από τις χρονικές αυτές καθυστερήσεις, το σύστημα υπολογίζει αποστάσεις, οι οποίες <strong data-end="1595" data-start="1558">δεν είναι ευθείες σε επίπεδο χώρο</strong>, αλλά <strong data-end="1614" data-start="1602">καμπύλες</strong> λόγω της γεωμετρίας της Γης.
```
NEW:
```
Κάθε δορυφόρος του GPS εκπέμπει τη θέση του και την ώρα της εκπομπής. <strong>Ο δέκτης</strong> (π.χ. το κινητό) συγκρίνει την ώρα άφιξης και βρίσκει πόσο ταξίδεψε το σήμα. Το σήμα κινείται σχεδόν σε <strong>ευθεία</strong>, με την ταχύτητα του φωτός c, άρα η απόσταση από τον δορυφόρο είναι μια συνηθισμένη ευκλείδεια απόσταση στον χώρο. Για έναν δορυφόρο στη θέση (x<sub>i</sub>, y<sub>i</sub>, z<sub>i</sub>):</p><p>\[ \begin{aligned} &amp;\sqrt{(x-x_i)^2+(y-y_i)^2+(z-z_i)^2} \\ &amp;\qquad = c\,(t_i-b) \end{aligned} \]</p><p style="text-align: justify;">όπου t<sub>i</sub> ο χρόνος διαδρομής που μετρά ο δέκτης και b το σφάλμα του ρολογιού του. Οι άγνωστοι είναι τέσσερις (x, y, z, b), γι’ αυτό χρειάζονται τουλάχιστον <strong>τέσσερις δορυφόροι</strong>.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Global_Positioning_System&action=raw : «at a minimum, four satellites must be in view of the receiver for it to compute four unknown quantities (three position coordinates and the deviation of its own clock from satellite time)». The receiver measures, not the satellite; the ranges are straight chords in space, the curvature of the Earth does not bend them (this is the error named in the brief).

OLD:
```
Η <strong data-end="1672" data-start="1649">διαφορική γεωμετρία</strong> επιτρέπει τη μετάβαση από τις ευκλείδειες εξισώσεις σε <strong data-end="1753" data-start="1728">γεωδαιτικές εξισώσεις</strong>, ώστε οι υπολογισμοί να αντιστοιχούν στην πραγματική μορφή του πλανήτη.
```
NEW:
```
Η <strong>διαφορική γεωμετρία</strong> μπαίνει στο επόμενο βήμα: όταν το σημείο (x, y, z) γίνεται πλάτος, μήκος και ύψος πάνω στο ελλειψοειδές και όταν θέλουμε το μήκος μιας διαδρομής πάνω στην επιφάνεια.
```
Evidence: Same source; the claim of «curved» satellite distances was the main error of the article.

OLD:
```
Οι δορυφόροι κινούνται σε διαφορετικά βαρυτικά πεδία και με διαφορετικές ταχύτητες από τους παρατηρητές στη Γη.<br data-end="2137" data-start="2134" />
Η <strong data-end="2162" data-start="2139">διαφορική γεωμετρία</strong>, η οποία αποτελεί και τη μαθηματική βάση της σχετικότητας, επιτρέπει τον <strong data-end="2274" data-start="2236">υπολογισμό των χρονικών διορθώσεων</strong> στα σήματα ώστε το GPS να διατηρεί ακρίβεια έως και μερικά εκατοστά.
```
NEW:
```
Λόγω της ασθενέστερης βαρύτητας εκεί ψηλά, το ρολόι ενός δορυφόρου πηγαίνει μπροστά περίπου 46 μικροδευτερόλεπτα την ημέρα· λόγω της ταχύτητάς του μένει πίσω περίπου 7. Συνολικά κερδίζει περίπου <strong>38 μικροδευτερόλεπτα την ημέρα</strong>, που αντιστοιχούν σε πάνω από 11 χιλιόμετρα διαδρομής του φωτός. Η διόρθωση αυτή έχει ενσωματωθεί στο σύστημα. Η διαφορική γεωμετρία είναι η μαθηματική γλώσσα της γενικής σχετικότητας.
```
Evidence: Computed (ar7D_calc.py), orbit radius 26 561 km: gravity +45.72 μs/day, speed −7.21, sum +38.51; × c = 11.54 km. https://en.wikipedia.org/wiki/Error_analysis_for_the_Global_Positioning_System gives 45.9 − 7.2 = 38 μs. Relativity does not give «accuracy of centimetres».

OLD:
```
Οι γεωδαιτικοί επιστήμονες χρησιμοποιούν <strong data-end="2478" data-start="2453">ελλειψοειδές αναφοράς</strong> και <strong data-end="2514" data-start="2483">σύστημα συντεταγμένων WGS84</strong>
```
NEW:
```
Οι γεωδαίτες χρησιμοποιούν ένα <strong>ελλειψοειδές αναφοράς</strong>· στο GPS είναι αυτό του συστήματος <strong>WGS84</strong>
```
Evidence: Term (γεωδαίτης); a reference ellipsoid is part of WGS84.

OLD:
```
Με εργαλεία της διαφορικής γεωμετρίας, υπολογίζονται <strong data-end="2624" data-start="2600">τοπικές καμπυλότητες</strong>, <strong data-end="2649" data-start="2626">μετρικές αποστάσεις</strong> και <strong data-end="2680" data-start="2654">σφαλματικές αποκλίσεις</strong> που επιτρέπουν στο GPS να "μεταφράζει" τη θέση ενός σημείου σε πραγματικές συντεταγμένες (γεωγραφικό πλάτος, μήκος και υψόμετρο).
```
NEW:
```
Με εργαλεία της διαφορικής γεωμετρίας υπολογίζονται οι <strong>καμπυλότητες</strong> του ελλειψοειδούς και τα <strong>μήκη</strong> πάνω σε αυτό, ώστε η θέση ενός σημείου να «μεταφράζεται» σε γεωγραφικό πλάτος, μήκος και ύψος.
```
Evidence: «σφαλματικές αποκλίσεις» has no meaning; the height is above the ellipsoid.

OLD:
```
Η συμβολή της διαφορικής γεωμετρίας στο GPS είναι τεράστια και πολυεπίπεδη:
```
NEW:
```
Η γεωμετρία του ελλειψοειδούς χρησιμεύει σε πολλές εφαρμογές:
```
Evidence: Overstatement softened.

OLD:
```
υπολογισμός θέσης με αποκλίσεις κάτω του ενός μέτρου.
```
NEW:
```
ένα κινητό έχει συνήθως σφάλμα περίπου 5 μέτρων σε ανοιχτό ουρανό· δέκτες δύο συχνοτήτων με πρόσθετες διορθώσεις φτάνουν σε λίγα εκατοστά.
```
Evidence: https://archive.gps.gov/systems/gps/performance/accuracy/ : «GPS-enabled smartphones are typically accurate to within a 4.9 m (16 ft.) radius under open sky»; «dual-frequency receivers and/or augmentation systems. These can enable real-time positioning within a few centimeters».

OLD:
```
διορθώσεις διαδρομών σε πραγματικό χρόνο.
```
NEW:
```
υπολογισμός της συντομότερης διαδρομής ανάμεσα σε μακρινά σημεία.
```
Evidence: This is where geodesics are used.

OLD:
```
αναπαράσταση του εδάφους με μαθηματική ακρίβεια.
```
NEW:
```
μέτρηση και απεικόνιση του εδάφους.
```
Evidence: Overstatement softened.

OLD:
```
χρήση γεωδαιτικών μοντέλων για ασφαλή πλοήγηση.
```
NEW:
```
συνδυασμός του GPS με κάμερες, άλλους αισθητήρες και λεπτομερείς χάρτες.
```
Evidence: «geodesic models for safe navigation» unsupported.

OLD:
```
αποτελεί σήμερα αναπόσπαστο κομμάτι της τεχνολογίας αιχμής.<br data-end="3497" data-start="3494" />
Το GPS, τα δίκτυα δορυφόρων, τα συστήματα χαρτογράφησης και οι εφαρμογές πλοήγησης των κινητών μας λειτουργούν χάρη στις <strong data-end="3655" data-start="3618">εξισώσεις των καμπυλών επιφανειών</strong> που εκείνοι διατύπωσαν.
```
NEW:
```
χρησιμοποιείται σήμερα στη γεωδαισία, στη χαρτογραφία και στη σχετικότητα. Ο Gauss μάλιστα διηύθυνε ο ίδιος τη γεωδαιτική αποτύπωση του Αννόβερου.
```
Evidence: MacTutor, https://mathshistory.st-andrews.ac.uk/Biographies/Gauss/ : in 1818 Gauss was asked to carry out a geodesic survey of the state of Hanover.

OLD:
```
Η <strong data-end="3732" data-start="3709">διαφορική γεωμετρία</strong> είναι το αόρατο μαθηματικό υπόβαθρο πίσω από κάθε εντοπισμό θέσης στο κινητό μας.<br data-end="3817" data-start="3814" />
Ενοποιεί τη γεωμετρία της Γης, τη θεωρία της σχετικότητας και την τεχνολογία δορυφόρων σε ένα ενιαίο πλαίσιο που επιτρέπει την <strong data-end="3963" data-start="3944">ακριβή πλοήγηση</strong> σε παγκόσμια κλίμακα.
```
NEW:
```
Το GPS βρίσκει τη θέση μας με ευθύγραμμες αποστάσεις από δορυφόρους. Η <strong>διαφορική γεωμετρία</strong> χρειάζεται για δύο άλλα πράγματα: για τις συντεταγμένες και τις διαδρομές πάνω στην καμπύλη Γη και για τη θεωρία της σχετικότητας, που διορθώνει τα ρολόγια.
```
Evidence: Consistent with the corrected text.

OLD:
```
Από τα θεωρήματα του Gauss έως τις εφαρμογές στο GPS, αποδεικνύει ότι η καθαρή μαθηματική σκέψη μπορεί να αλλάξει τον τρόπο που κινούμαστε στον κόσμο.
```
NEW:
```
Μαθηματικά του 19ου αιώνα χρησιμεύουν έτσι σήμερα κάθε φορά που ανοίγουμε έναν χάρτη.
```
Evidence: Overstatement softened.

## 89 — Amari, Kyoto Prize
OLD:
```
alt="🏆 Το Βραβείο Κιότο 2025 για την Προηγμένη Τεχνολογία στον Shun-ichi Amari"
```
NEW:
```
alt="Ο Shun-ichi Amari μιλά μπροστά σε πίνακα στις διαλέξεις Takagi, Πανεπιστήμιο του Κιότο, 2019"
```
Evidence: Caption printed in the photo: «Shun-ichi Amari at the 23rd Takagi Lectures, RIMS, Kyoto University, 2019».

OLD:
```
κορυφαίο Ιάπωνα μαθηματικό μηχανικό, για την <strong data-end="1035" data-start="943">πρωτοποριακή του συμβολή στην οικοδόμηση των θεωρητικών θεμελίων της Τεχνητής Νοημοσύνης</strong> και την καθιέρωση του νέου πεδίου της <strong data-end="1127" data-start="1074">Γεωμετρίας της Πληροφορίας (Information Geometry)</strong>.
```
NEW:
```
Ιάπωνα μαθηματικό μηχανικό (γεννήθηκε το 1936), για την πρωτοποριακή του συμβολή στα <strong>θεωρητικά θεμέλια της Τεχνητής Νοημοσύνης</strong> και τη θεμελίωση της <strong>Γεωμετρίας της Πληροφορίας (Information Geometry)</strong>. Η τελετή απονομής έγινε στο Κιότο στις 10 Νοεμβρίου 2025 και το βραβείο συνοδεύεται από 100 εκατομμύρια γεν.
```
Evidence: https://www.kyotoprize.org/en/laureates/shun-ichi_amari/ : «Pioneering Contributions to Opening Up Theoretical Foundations of Artificial Intelligence and Establishment of Information Geometry»; https://www.kyotoprize.org/en/251110 (WebSearch excerpt): ceremony on November 10, 2025, prize of 100 million yen. The field is not new: it dates from the 1980s.

OLD:
```
Μια διάκριση με παγκόσμια σημασία
```
NEW:
```
Για ποιο έργο βραβεύτηκε
```
Evidence: Hype.

OLD:
```
που συνδυάζει <strong data-end="1280" data-start="1257">διαφορική γεωμετρία</strong> και <strong data-end="1307" data-start="1285">θεωρία πιθανότητας</strong>, με σκοπό την κατανόηση των στατιστικών μοντέλων και των αλγορίθμων μηχανικής μάθησης μέσω γεωμετρικών δομών.
```
NEW:
```
που μελετά τα στατιστικά μοντέλα με εργαλεία της <strong>διαφορικής γεωμετρίας</strong>.
```
Evidence: Same page: «information geometry, which studies statistical models using the techniques of differential geometry».

OLD:
```
Ο Amari ανέπτυξε αυτή τη θεωρία για να περιγράψει τις οικογένειες πιθανοτήτων και τις παραμέτρους τους ως καμπυλωμένες πολλαπλότητες. Η προσέγγιση αυτή έχει επηρεάσει βαθιά:
```
NEW:
```
Ο Amari την ανέπτυξε από τη δεκαετία του 1980. Μια οικογένεια κατανομών πιθανότητας, π.χ. όλες οι κανονικές κατανομές, αντιμετωπίζεται ως χώρος (πολλαπλότητα Riemann) με συντεταγμένες τις παραμέτρους της. Η προσέγγιση αυτή έχει επηρεάσει:
```
Evidence: Same page: «In the 1980s, Amari began to promote research on statistical models from the perspective of differential geometry»; «considers sets of statistical models and probability distribution as Riemannian manifolds».

OLD:
```
σε καμπύλους χώρους παραμέτρων
```
NEW:
```
σε καμπύλους χώρους παραμέτρων (μέθοδος της φυσικής κλίσης, 1998)
```
Evidence: S. Amari, Natural Gradient Works Efficiently in Learning, Neural Computation 10 (1998), https://doi.org/10.1162/089976698300017746 ; Kyoto page: «In the 1990s, Amari conducted research on optimization methods for machine learning».

OLD:
```
ενός θεσμού ισάξιου με τα Νόμπελ
```
NEW:
```
ενός θεσμού που συχνά αποκαλείται «το ιαπωνικό Νόμπελ»
```
Evidence: https://en.wikipedia.org/w/index.php?title=Kyoto_Prize&action=raw : «It is regarded by many as Japan's version of the Nobel Prize».

OLD:
```
Ο Shun-ichi Amari δεν είναι τόσο γνωστός στο ευρύ κοινό όσο προσωπικότητες της Silicon Valley, όμως είναι ένας <strong data-end="2326" data-start="2301">«αθόρυβος θεμελιωτής»</strong> της σύγχρονης AI.
```
NEW:
```
Ο Shun-ichi Amari δεν είναι πολύ γνωστός στο ευρύ κοινό. Το 1967 εκπαίδευσε με τον μαθητή του H. Saito νευρωνικό δίκτυο με στοχαστική κλίση και το 1972 δημοσίευσε το δίκτυο μνήμης που έγινε γνωστό ως <strong>δίκτυο Hopfield</strong>, δέκα χρόνια πριν από τον John Hopfield (Νόμπελ Φυσικής 2024).
```
Evidence: https://en.wikipedia.org/w/index.php?title=Shun%27ichi_Amari&action=raw : «In 1967 … Amari and his student H. Saito reported the first multilayer perceptron (MLP) neural network trained by SGD»; «first published by Amari in 1972. It was rediscovered by John Hopfield in 1982 as the Hopfield network». Nobel 2024: https://www.nobelprize.org/prizes/physics/2024/hopfield/facts/

## 91 — Differential geometry, Einstein to neural networks
OLD:
```
<span style="text-align: left;">Πίσω από την καθαρή μορφή των εξισώσεών της κρύβεται μια ισχυρή ιδέα: ο κόσμος δεν είναι επίπεδος. Είναι </span><strong data-end="674" data-start="632" style="text-align: left;">καμπύλος, δυναμικός και μεταβαλλόμενος</strong><span style="text-align: left;">.</span></div>
```
NEW:
```
</div><div style="font-size: 15px; text-align: center;">Εικόνα από την εργασία A. Baptista κ.ά., <em>Deep learning as Ricci flow</em>, Scientific Reports (2024)</div><p>Η βασική της ιδέα: ένας χώρος μπορεί να μην είναι επίπεδος, και η <strong>καμπυλότητά</strong> του μετριέται από μέσα, χωρίς να βγούμε από αυτόν.</p>
```
Evidence: Text stood inside the separator div (the theme breaks it into columns). «Ο κόσμος είναι καμπύλος, δυναμικός» is rhetoric; intrinsic curvature is the point (Theorema Egregium, https://mathworld.wolfram.com/GaussTheoremaEgregium.html ). Source of the figure: Fig. 1 of https://arxiv.org/html/2404.14265v1 : «Deep learning and Ricci flow. A. An example of deep learning. The structure of two non-linearly separable, entwined, manifolds is learned by a deep neural network» (Scientific Reports, Oct. 2024).

OLD:
```
όπου η <strong data-end="1007" data-start="995">βαρύτητα</strong> δεν είναι δύναμη, αλλά <strong data-end="1071" data-start="1031">παραμόρφωση του ίδιου του χωροχρόνου</strong>.
```
NEW:
```
όπου η <strong>βαρύτητα</strong> δεν περιγράφεται ως δύναμη, αλλά ως <strong>καμπυλότητα του χωροχρόνου</strong>.
```
Evidence: Term and wording: curvature, a description in the theory.

OLD:
```
Με τη <strong data-end="1105" data-start="1082">μετρική του Riemann</strong>, ο Einstein περιέγραψε μαθηματικά πώς η ύλη “καμπυλώνει” τον χώρο γύρω της, μια από τις πιο συγκλονιστικές εφαρμογές των καθαρών μαθηματικών στη φυσική πραγματικότητα.
```
NEW:
```
Με τη γεωμετρία του <strong>Riemann</strong>, προσαρμοσμένη στον τετραδιάστατο χωροχρόνο, ο Einstein περιέγραψε το 1915 πώς η ύλη και η ενέργεια τον καμπυλώνουν.
```
Evidence: The metric of spacetime is Lorentzian (pseudo-Riemannian), and matter curves spacetime, not only space. https://mathworld.wolfram.com/EinsteinFieldEquations.html

OLD:
```
Στα <strong data-end="1453" data-start="1433">νευρωνικά δίκτυα</strong>, τα δεδομένα δεν διατάσσονται σε επίπεδες επιφάνειες, αλλά σε <strong data-end="1570" data-start="1516">πολύπλοκα καμπύλα τοπία απώλειας (loss landscapes)</strong>.<br data-end="1574" data-start="1571" />
Η κατανόηση της γεωμετρίας αυτών των τοπίων επιτρέπει στους επιστήμονες να σχεδιάζουν πιο <strong data-end="1721" data-start="1664">σταθερούς και αποδοτικούς αλγορίθμους βελτιστοποίησης</strong>.
```
NEW:
```
Εδώ εμφανίζονται δύο διαφορετικοί χώροι. Τα <strong>δεδομένα</strong> συχνά βρίσκονται κοντά σε μια καμπύλη πολλαπλότητα. Το <strong>τοπίο απώλειας</strong> (loss landscape) είναι κάτι άλλο: η «επιφάνεια» που δείχνει πώς αλλάζει το σφάλμα ενός νευρωνικού δικτύου όταν αλλάζουν τα βάρη του.<br />
Η μελέτη του σχήματός της βοηθά να σχεδιαστούν πιο σταθεροί και αποδοτικοί <strong>αλγόριθμοι βελτιστοποίησης</strong>.
```
Evidence: Error: a loss landscape is the graph of the loss over the parameters, data are not placed on it. Li et al., Visualizing the Loss Landscape of Neural Nets, https://arxiv.org/abs/1712.09913 .

OLD:
```
Μάλιστα, ένας ολόκληρος νέος κλάδος, η <strong data-end="1817" data-start="1765">γεωμετρία της πληροφορίας (information geometry)</strong>, χρησιμοποιεί τα εργαλεία της διαφορικής γεωμετρίας για να μελετήσει <strong data-end="1909" data-start="1887">χώρους πιθανοτήτων</strong> — μια γέφυρα μεταξύ μαθηματικών, φυσικής και μηχανικής μάθησης.
```
NEW:
```
Ένας ξεχωριστός κλάδος, η <strong>γεωμετρία της πληροφορίας</strong> (information geometry), που θεμελίωσε από τη δεκαετία του 1980 ο Shun-ichi Amari, μελετά <strong>χώρους κατανομών πιθανότητας</strong>. Κάθε κατανομή είναι ένα σημείο και ορίζεται πόσο «απέχουν» δύο κατανομές.
```
Evidence: Kyoto Prize 2025, https://www.kyotoprize.org/en/laureates/shun-ichi_amari/ : «In the 1980s, Amari began to promote research on statistical models from the perspective of differential geometry … established a new academic field that he named “information geometry”». The remark on distances comes from ar7#90 (deleted as duplicate).

OLD:
```
Η <strong data-end="2051" data-start="2038">ροή Ricci</strong> είναι μια εξίσωση που “εξομαλύνει” την καμπυλότητα ενός χώρου, επιτρέποντας στις γεωμετρικές ανωμαλίες να «ρέουν» προς πιο ομαλές μορφές.<br data-end="2192" data-start="2189" />
Αυτή η ιδέα, που υπήρξε καθοριστική στην απόδειξη της <strong data-end="2271" data-start="2246">Εικασίας του Poincaré</strong>, έχει βρει πλέον αναλογίες και στην <strong data-end="2329" data-start="2308">τεχνητή νοημοσύνη</strong>.
```
NEW:
```
Η <strong>ροή Ricci</strong> είναι μια εξίσωση που αλλάζει σιγά σιγά τη μετρική ενός χώρου, ώστε να μοιράζεται η καμπυλότητά του, όπως η θερμότητα απλώνεται σε ένα σώμα:</p>
<p>\[ \frac{\partial g_{ij}}{\partial t}=-2R_{ij} \]</p>
<p>Την εισήγαγε ο Richard Hamilton το 1982 και τη χρησιμοποίησε ο Grigori Perelman, το 2002–2003, για να αποδείξει την <strong>εικασία του Poincaré</strong>.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Ricci_flow&action=raw : «∂g_t/∂t = −2 Ric»; «often said to be analogous to the diffusion of heat»; «In 2002 and 2003, Grigori Perelman presented …»; Hamilton 1982, Three-manifolds with positive Ricci curvature. A flow of the metric, not of «anomalies».

OLD:
```
Στο παρακάτω διάγραμμα φαίνεται πώς τα <strong data-end="2391" data-start="2371">νευρωνικά δίκτυα</strong> μαθαίνουν να "επιπεδώνουν" και να "διαχωρίζουν" καμπύλες πολλαπλότητες δεδομένων, με τρόπο που <strong data-end="2511" data-start="2487">θυμίζει τη ροή Ricci</strong> στη γεωμετρία.
```
NEW:
```
Στην εικόνα, στην αρχή του άρθρου, δύο ομάδες δεδομένων τυλιγμένες σαν ρολό «ξετυλίγονται» και χωρίζονται καθώς περνούν από τα κρυφά επίπεδα ενός νευρωνικού δικτύου. Οι ερευνητές μέτρησαν πόσο μοιάζει αυτή η διαδικασία με μια διακριτή <strong>ροή Ricci</strong>. Είναι αναλογία και όχι ταύτιση: το δίκτυο έχει λίγα διακριτά βήματα, η ροή Ricci είναι συνεχής.
```
Evidence: The figure is above, not below. https://arxiv.org/abs/2404.14265 (Deep Learning as Ricci Flow): transformations «resembling» Hamilton’s Ricci flow; the layers are a discrete sequence.

## 92 — TikTok recommendations
OLD:
```
alt="Γιατί ο Αλγόριθμος του TikTok Είναι Βασισμένος στα Μαθηματικά"
```
NEW:
```
alt="Χέρι κρατά κινητό και φωτογραφίζει έναν πράσινο πίνακα"
```
Evidence: Alt text describes the picture.

OLD:
```
δεν κρατά εκατομμύρια χρήστες «κολλημένους» τυχαία. Πίσω από τις προτάσεις βίντεο κρύβεται μια μαθηματική «μηχανή» που προβλέπει τι θα μας αρέσει περισσότερο. Για να καταλάβουμε πώς λειτουργεί, πρέπει να δούμε βήμα–βήμα τα μαθηματικά που χρησιμοποιούνται.
```
NEW:
```
δεν δείχνει βίντεο στην τύχη: ένα σύστημα προτάσεων προβλέπει πόσο πιθανό είναι να μας αρέσει το καθένα. Ο ακριβής αλγόριθμος <strong>δεν είναι δημόσιος</strong>. Η εταιρεία έχει δημοσιεύσει μόνο τις γενικές αρχές, και εδώ βλέπουμε τις τυπικές μαθηματικές μεθόδους τέτοιων συστημάτων.
```
Evidence: https://www.tiktok.com/transparency/recommendation-system/ : «a prediction score for different videos. This score is an estimate of how likely you are to interact with each of those videos». No weights or formulas are given there.

OLD:
```
2) Η Καρδιά: Παραγοντοποίηση Μητρώων
```
NEW:
```
2) Μια κλασική μέθοδος: Παραγοντοποίηση πινάκων
```
Evidence: No source says that matrix factorization is the core of TikTok; it became known through the Netflix prize (https://en.wikipedia.org/w/index.php?title=Matrix_factorization_(recommender_systems)&action=raw).

OLD:
```
<strong data-end="1890" data-start="1884">U:</strong> πίνακας χαρακτηριστικών χρηστών (π.χ. προτίμηση σε κωμωδία, μουσική, tutorials)
```
NEW:
```
<strong>U:</strong> πίνακας χαρακτηριστικών χρηστών
```
Evidence: The factors are found by the method and have no given names (latent factors).

OLD:
```
<strong data-end="1981" data-start="1975">V:</strong> πίνακας χαρακτηριστικών βίντεο (π.χ. κατηγορία, στυλ, διάρκεια)
```
NEW:
```
<strong>V:</strong> πίνακας χαρακτηριστικών βίντεο
```
Evidence: Same.

OLD:
```
Έτσι, ο αλγόριθμος «προβλέπει» άγνωστες προτιμήσεις.
```
NEW:
```
Έτσι, ο αλγόριθμος «προβλέπει» άγνωστες προτιμήσεις. Τα χαρακτηριστικά δεν τα ορίζει κανείς από πριν· προκύπτουν από τα δεδομένα και συχνά δεν έχουν όνομα. Μικρό παράδειγμα: με U = (2, 1) για έναν χρήστη και V = (0,5, 3) για ένα βίντεο, η πρόβλεψη είναι 2·0,5 + 1·3 = 4.
```
Evidence: 2*0.5+1*3 = 4 (computed). Koren, Bell, Volinsky 2009: latent factors.

OLD:
```
Η πλατφόρμα δεν σταματά εδώ. Χρησιμοποιεί πιο εξελιγμένα μοντέλα:
```
NEW:
```
Το TikTok λέει ότι το σύστημά του αποτελείται από πολλά μοντέλα μηχανικής μάθησης. Στα σύγχρονα συστήματα προτάσεων χρησιμοποιούνται συνήθως:
```
Evidence: https://www.tiktok.com/transparency/recommendation-system/ : «the recommendation system, which is made up of different machine learning models». Which ones is not said.

OLD:
```
Επεξεργάζονται εικόνα, ήχο και κείμενο ώστε να καταλάβουν το περιεχόμενο κάθε βίντεο.
```
NEW:
```
Επεξεργάζονται εικόνα, ήχο και κείμενο ώστε να ταξινομήσουν το περιεχόμενο κάθε βίντεο.
```
Evidence: Wording: «understand».

OLD:
```
Έτσι καταλαβαίνουν όχι μόνο τι σου αρέσει, αλλά και πότε.
```
NEW:
```
Έτσι λαμβάνουν υπόψη και τη <strong>σειρά</strong> με την οποία είδες τα βίντεο.
```
Evidence: Sequence models use the order of events.

OLD:
```
Ο αλγόριθμος υπολογίζει έναν <strong data-end="2883" data-start="2864">δείκτη εμπλοκής</strong> (<a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+engagement+score&amp;bbid=7136655045781905113&amp;bpid=3119159870218625660" target="_blank">engagement score</a>) που συνδυάζει views, likes, σχόλια, διάρκεια θέασης.
```
NEW:
```
Για κάθε χρήστη και βίντεο υπολογίζεται μια <strong>βαθμολογία πρόβλεψης</strong>, που συνδυάζει τις πιθανότητες για like, σχόλιο, κοινοποίηση ή προσπέραση. Αν δεις ένα μεγάλο βίντεο ως το τέλος, αυτό μετρά ως ισχυρή ένδειξη ενδιαφέροντος.
```
Evidence: https://www.tiktok.com/transparency/recommendation-system/ : «the probability of liking, sharing, commenting, or skipping a given video. By combining prediction scores … overall score for each video». https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/ : «A strong indicator of interest, such as whether a user finishes watching a longer video from beginning to end, would receive greater weight».

OLD:
```
Αν ο δείκτης ξεπεράσει ένα όριο, το βίντεο προωθείται μαζικά.
```
NEW:
```
Τα βίντεο ταξινομούνται με αυτή τη βαθμολογία και προτείνονται πρώτα τα υψηλότερα. Ο αριθμός των ακολούθων δεν μετρά άμεσα.
```
Evidence: https://www.tiktok.com/transparency/recommendation-system/ : «The ranking process sorts videos by their prediction scores». https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/ : «neither follower count nor whether the account has had previous high-performing videos are direct factors». A threshold for «mass promotion» is not documented.

OLD:
```

<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mrow><mtext>Περισσ</mtext><mover accent="true"><mtext>ο</mtext><mo>ˊ</mo></mover><mtext>τεροι&nbsp;θεατ</mtext><mover accent="true"><mtext>ε</mtext><mo>ˊ</mo></mover><mtext>ς</mtext></mrow><mtext>  </mtext><mtext>  </mtext><mo>⇒</mo><mtext>  </mtext><mtext>  </mtext><mrow><mtext>περισσ</mtext><mover accent="true"><mtext>ο</mtext><mo>ˊ</mo></mover><mtext>τερη&nbsp;προ</mtext><mover accent="true"><mtext>ω</mtext><mo>ˊ</mo></mover><mtext>θηση</mtext></mrow><mtext>  </mtext><mtext>  </mtext><mo>⇒</mo><mtext>  </mtext><mtext>  </mtext><mrow><mtext>ακ</mtext><mover accent="true"><mtext>ο</mtext><mo>ˊ</mo></mover><mtext>μη&nbsp;περισσ</mtext><mover accent="true"><mtext>ο</mtext><mo>ˊ</mo></mover><mtext>τεροι&nbsp;θεατ</mtext><mover accent="true"><mtext>ε</mtext><mo>ˊ</mo></mover><mtext>ς</mtext></mrow></mrow><annotation encoding="application/x-tex">\text{Περισσότεροι θεατές} \;\;\Rightarrow\;\; \text{περισσότερη προώθηση} \;\;\Rightarrow\;\; \text{ακόμη περισσότεροι θεατές}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><div style="text-align: justify;"><span class="base"><span class="mord text"><span class="mord">Περισσ</span><span class="mord accent"><span class="vlist-t"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="mord">ο</span><span class="pstrut"></span><span class="accent-body"><span class="mord">ˊ</span></span></span></span></span></span><span class="mord">τεροι&nbsp;θεατ</span><span class="mord accent"><span class="vlist-t"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="mord">ε</span><span class="pstrut"></span><span class="accent-body"><span class="mord">ˊ</span></span></span></span></span></span><span class="mord">ς</span></span><span class="mspace"></span><span class="mspace"></span><span class="mspace"></span><span class="mrel">⇒</span><span class="mspace"></span><span class="mspace"></span><span class="mspace"></span></span><span class="base"><span class="strut"></span><span class="mord text"><span class="mord">περισσ</span><span class="mord accent"><span class="vlist-t"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="mord">ο</span><span class="pstrut"></span><span class="accent-body"><span class="mord">ˊ</span></span></span></span></span></span><span class="mord">τερη&nbsp;προ</span><span class="mord accent"><span class="vlist-t"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="mord">ω</span><span class="pstrut"></span><span class="accent-body"><span class="mord">ˊ</span></span></span></span></span></span><span class="mord">θηση</span></span><span class="mspace"></span><span class="mspace"></span><span class="mspace"></span><span class="mrel">⇒</span><span class="mspace"></span><span class="mspace"></span><span class="mspace"></span></span><span class="base"><span class="strut"></span><span class="mord text"><span class="mord">ακ</span><span class="mord accent"><span class="vlist-t"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="mord">ο</span><span class="pstrut"></span><span class="accent-body"><span class="mord">ˊ</span></span></span></span></span></span><span class="mord">μη&nbsp;περισσ</span><span class="mord accent"><span class="vlist-t"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="mord">ο</span><span class="pstrut"></span><span class="accent-body"><span class="mord">ˊ</span></span></span></span></span></span><span class="mord">τεροι&nbsp;θεατ</span><span class="mord accent"><span class="vlist-t"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="mord">ε</span><span class="pstrut"></span><span class="accent-body"><span class="mord">ˊ</span></span></span></span></span></span><span class="mord">ς</span></span></span></div></span></span></span>
```
NEW:
```

<p>Περισσότεροι θεατές ⇒ περισσότερα θετικά σήματα ⇒ περισσότερες προτάσεις ⇒ ακόμη περισσότεροι θεατές.</p>

```
Evidence: The line stood twice (MathML and its hidden copy, without the styles), with loose accents, and is wider than a phone.

OLD:
```
👉 Αυτό μοιάζει με <strong data-end="3264" data-start="3245">εκθετική αύξηση</strong>: μια μικρή σπίθα γίνεται χιονοστιβάδα.
```
NEW:
```
👉 Στην αρχή αυτό μοιάζει με <strong>εκθετική αύξηση</strong>. Αν κάθε θεατής φέρνει κατά μέσο όρο r νέους και r &gt; 1, σε κάθε γύρο οι νέοι θεατές πολλαπλασιάζονται με r· αν r &lt; 1, η διάδοση σβήνει. Και με r &gt; 1 η αύξηση σταματά, γιατί το κοινό είναι πεπερασμένο.
```
Evidence: Geometric growth r^n; logistic saturation: https://mathworld.wolfram.com/LogisticEquation.html .

OLD:
```
Ο αλγόριθμος του TikTok δεν είναι μαγικός. Είναι η εφαρμογή:
```
NEW:
```
Πίσω από ένα τέτοιο σύστημα προτάσεων βρίσκονται έννοιες:
```
Evidence: The internals are not known; follows the introduction.

OLD:
```
ενώ οι περισσότεροι βλέπουν μόνο χορούς, challenges και memes, τα μαθηματικά είναι αυτά που κρύβονται πίσω
```
NEW:
```
ανάμεσα σε χορούς, challenges και memes, υπάρχουν και μαθηματικά πίσω
```
Evidence: Wording.

## 93 — Dot product
OLD:
```
alt="Πώς το Εσωτερικό Γινόμενο Συνδέεται με τη Μηχανική Μάθηση"
```
NEW:
```
alt="Δύο μοναδιαία διανύσματα x και y με γωνία α: το εσωτερικό γινόμενό τους ισούται με το συνημίτονο της α"
```
Evidence: Alt text; picture checked: for ‖x‖ = ‖y‖ = 1, ⟨x,y⟩ = Σxᵢyᵢ = cos α.

OLD:
```
είναι η γωνία ανάμεσά τους.
```
NEW:
```
είναι η γωνία ανάμεσά τους. Με συντεταγμένες υπολογίζεται πολύ απλά: πολλαπλασιάζουμε τις αντίστοιχες συντεταγμένες και προσθέτουμε, u·v = u<sub>1</sub>v<sub>1</sub> + u<sub>2</sub>v<sub>2</sub> + … + u<sub>n</sub>v<sub>n</sub>.
```
Evidence: The coordinate form, used in section 3 without being given; it comes from the live post 4075252836560765231 (deleted as duplicate). https://mathworld.wolfram.com/DotProduct.html

OLD:
```
<strong data-end="874" data-start="853">Μεγάλο και θετικό</strong> → τα διανύσματα έχουν παρόμοια κατεύθυνση → <strong data-end="938" data-start="919">υψηλή ομοιότητα</strong>.
```
NEW:
```
<strong>Θετικό</strong> → η γωνία είναι οξεία → τα διανύσματα δείχνουν λίγο ή πολύ προς την ίδια πλευρά.
```
Evidence: The size also depends on the lengths: (100, 0)·(1, 5) = 100 with an angle of 78.7°. Sign ⇔ sign of cos θ.

OLD:
```
<strong data-end="1028" data-start="1016">Αρνητικό</strong> → δείχνουν σε αντίθετες κατευθύνσεις → <strong data-end="1080" data-start="1068">αντίθεση</strong>.
```
NEW:
```
<strong>Αρνητικό</strong> → η γωνία είναι αμβλεία → τείνουν προς αντίθετες πλευρές.
```
Evidence: Negative means θ > 90°, not opposite directions.

OLD:
```
, που μετρά αποκλειστικά τη γωνιακή ομοιότητα.
```
NEW:
```
 (ομοιότητα συνημιτόνου), που μετρά μόνο τη γωνία: από −1 ως 1. Χωρίς κανονικοποίηση το αποτέλεσμα επηρεάζεται και από τα μήκη: το (100, 0)·(1, 5) = 100 είναι μεγάλο, αν και η γωνία είναι περίπου 79°.
```
Evidence: acos(1/√26) = 78.69° (ar7D_calc.py).

OLD:
```
<p data-end="2576" data-start="2399">Ένα θετικό και σχετικά μεγάλο dot product δείχνει ότι οι εικόνες είναι <strong data-end="2483" data-start="2470">παρόμοιες</strong>.<br data-end="2487" data-start="2484" /></p><div style="text-align: justify;">Αν τα κανονικοποιήσουμε, το ίδιο αποτέλεσμα μας δίνει απευθείας το <strong data-end="2575" data-start="2554">cosine similarity</strong>.</div>
```
NEW:
```
Για να δούμε αν οι εικόνες μοιάζουν, διαιρούμε με τα μήκη. Το A έχει μήκος 1 και το B έχει μήκος √0,97 ≈ 0,985, άρα η ομοιότητα συνημιτόνου είναι 0,86 : 0,985 ≈ <strong>0,873</strong>. Η γωνία είναι περίπου 29°, δηλαδή τα δύο διανύσματα έχουν <strong>αρκετά παρόμοια</strong> κατεύθυνση.
```
Evidence: 0.6·0.9 + 0.8·0.4 = 0.86; |A| = 1, |B| = √(0.81+0.16) = 0.98489; cos = 0.873198, angle 29.17° (ar7D_calc.py). «The same result» was wrong: 0.86 ≠ 0.873.

OLD:
```
υπολογίζουν τη συσχέτιση λέξεων μέσω dot products
```
NEW:
```
υπολογίζουν πόσο σχετίζονται τα κομμάτια του κειμένου (tokens) μέσω dot products
```
Evidence: Attention works on tokens; Vaswani et al. 2017, https://arxiv.org/abs/1706.03762 : «scaled dot-product attention».

OLD:
```
σε υψηλές διαστάσεις και εμφανίζεται σε κάθε γωνιά της Μηχανικής Μάθησης:
```
NEW:
```
σε πολλές διαστάσεις και εμφανίζεται πολύ συχνά στη Μηχανική Μάθηση:
```
Evidence: Overstatement softened.

## 94 — Machine learning in marketing
OLD:
```
<div class="separator" style="clear: both; text-align: justify;"><span
```
NEW:
```
<div style="text-align: justify;"><span
```
Evidence: Text inside a separator div.

OLD:
```
alt="Οπτικοποίηση μηχανικής μάθησης στο ψηφιακό μάρκετινγκ με νευρωνικά δίκτυα, καλάθια αγορών και ανάλυση δεδομένων πελατών"
```
NEW:
```
alt="Δύο καλάθια αγορών σε γραφικό με κυκλώματα και τη φράση AI &amp; ML in Marketing"
```
Evidence: Alt text describes the picture.

OLD:
```
αποτελεί τη ραχοκοκαλιά των σύγχρονων εφαρμογών τεχνητής νοημοσύνης στο μάρκετινγκ. Επιτρέπει στις επιχειρήσεις να αναλύουν τεράστιες ποσότητες δεδομένων για να κατανοήσουν καλύτερα τους πελάτες τους και να βελτιώσουν δραστικά τις στρατηγικές τους.
```
NEW:
```
χρησιμοποιείται πολύ στο μάρκετινγκ: βοηθά τις επιχειρήσεις να αναλύουν μεγάλες ποσότητες δεδομένων και να προβλέπουν τι θα ενδιαφέρει κάθε πελάτη.
```
Evidence: Hype.

OLD:
```
ώστε να προβλέψει με ακρίβεια ποιοι πελάτες είναι πιο πιθανό να αγοράσουν ένα νέο προϊόν. Αλλά πώς λειτουργεί αυτό στην πράξη; Ας δούμε πώς τρεις από τους μεγαλύτερους παγκόσμιους οργανισμούς έχουν μετατρέψει τη θεωρία σε εντυπωσιακά αποτελέσματα.
```
NEW:
```
ώστε να εκτιμήσει ποιοι πελάτες είναι πιο πιθανό να αγοράσουν ένα νέο προϊόν. Πώς λειτουργεί αυτό στην πράξη; Ας δούμε γνωστά παραδείγματα, κρατώντας μόνο τα στοιχεία που έχουν γνωστή πηγή.
```
Evidence: The figures of the article were checked one by one; those without a source are removed below.

OLD:
```
Εφαρμογές στην Πράξη με Αποδεδειγμένα Αποτελέσματα
```
NEW:
```
Εφαρμογές στην πράξη
```
Evidence: The results are not proven.

OLD:
```
1. Amazon: Οι Προτάσεις που Αξίζουν Δισεκατομμύρια
```
NEW:
```
1. Amazon: Προτάσεις προϊόντων
```
Evidence: Hype.

OLD:
```
αποτελεί την πιο εμβληματική περίπτωση χρήσης μηχανικής μάθησης στο <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+e-commerce&amp;bbid=7136655045781905113&amp;bpid=5582619220064092034" target="_blank">e-commerce</a>. Κάθε φορά που επισκέπτεστε την πλατφόρμα, το σύστημα συστάσεων της εργάζεται αόρατα στο παρασκήνιο, αναλύοντας:
```
NEW:
```
είναι το πιο γνωστό παράδειγμα συστήματος προτάσεων στο <strong>ηλεκτρονικό εμπόριο</strong>. Το σύστημα λαμβάνει υπόψη στοιχεία όπως:
```
Evidence: Hype.

OLD:
```
<p class="whitespace-normal break-words"><strong>Η Τεχνολογία Πίσω από τη Μαγεία</strong></p><p class="whitespace-normal break-words">Το σύστημα A10 της Amazon χρησιμοποιεί προηγμένους αλγόριθμους όπως:</p><ul class="[&amp;:not(:last-child)_ul]:pb-1 [&amp;:not(:last-child)_ol]:pb-1 list-disc space-y-2.5 pl-7">
<li class="whitespace-normal break-words"><strong>Deep Neural Networks (DNNs)</strong> για την πρόβλεψη της πιθανότητας κλικ σε κάθε προϊόν</li>
<li class="whitespace-normal break-words"><strong>Multi-Layer Perceptrons (MLPs)</strong> και <strong><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+Deep+Autoencoders&amp;bbid=7136655045781905113&amp;bpid=5582619220064092034" target="_blank">Deep Autoencoders</a></strong> για την κατανόηση των προτιμήσεων</li>
<li class="whitespace-normal break-words"><strong>Recurrent Neural Networks (RNN)</strong> με αρχιτεκτονικές <strong><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+LSTM&amp;bbid=7136655045781905113&amp;bpid=5582619220064092034" target="_blank">LSTM</a></strong> και <strong><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+GRU&amp;bbid=7136655045781905113&amp;bpid=5582619220064092034" target="_blank">GRU</a></strong> για την ανάλυση των χρονικών δυναμικών της συμπεριφοράς των χρηστών</li>
</ul><p class="whitespace-normal break-words"><strong>Μετρήσιμα Αποτελέσματα που Εντυπωσιάζουν</strong></p><p class="whitespace-normal break-words">Τα νούμερα μιλούν από μόνα τους:</p><ul class="[&amp;:not(:last-child)_ul]:pb-1 [&amp;:not(:last-child)_ol]:pb-1 list-disc space-y-2.5 pl-7">
<li class="whitespace-normal break-words"><strong>35% των συνολικών πωλήσεων</strong> της Amazon προέρχονται από το σύστημα προτάσεών της</li>
<li class="whitespace-normal break-words">Οι χρήστες που αλληλεπιδρούν με τις προτάσεις έχουν κατά μέσο όρο <strong>740% υψηλότερο ποσοστό μετατροπής</strong></li>
<li class="whitespace-normal break-words">Η μέση αξία παραγγελίας (AOV) για αυτές τις συνεδρίες είναι σημαντικά υψηλότερη</li>
</ul><p class="whitespace-normal break-words">Με απλά λόγια: Για κάθε 3 προϊόντα που αγοράζετε από την Amazon, το ένα προέρχεται από μια πρόταση του συστήματος ML.</p>
```
NEW:
```
<p><strong>Η μαθηματική ιδέα</strong></p>
<p>Το 2003 τρεις μηχανικοί της εταιρείας (Linden, Smith, York) περιέγραψαν τη μέθοδο «<strong>από προϊόν σε προϊόν</strong>» (item-to-item collaborative filtering). Κάθε προϊόν γίνεται ένα διάνυσμα με μία συντεταγμένη για κάθε πελάτη. Δύο προϊόντα μοιάζουν όταν τα διανύσματά τους σχηματίζουν μικρή γωνία, δηλαδή όταν τα αγόρασαν σε μεγάλο βαθμό οι ίδιοι πελάτες:</p>
<p>\[ \text{sim}(A,B)=\cos(A,B)=\frac{A\cdot B}{\|A\|\,\|B\|} \]</p>
<p>Παράδειγμα: από πέντε πελάτες το προϊόν Α αγόρασαν οι 1, 2, 3 και το προϊόν Β οι 2, 3, 4, 5. Οι κοινοί πελάτες είναι δύο, άρα η ομοιότητα είναι 2/√(3·4) ≈ <strong>0,577</strong>.</p>
<p><strong>Πόσο μετρούν οι προτάσεις;</strong></p>
<p>Κυκλοφορεί πολύ η εκτίμηση ότι το <strong>35%</strong> των αγορών στην Amazon προέρχεται από προτάσεις του συστήματος. Αποδίδεται σε άρθρο της McKinsey του 2013. Δεν είναι στοιχείο που ανακοίνωσε η ίδια η εταιρεία, και δεν σημαίνει ότι αυτές οι αγορές δεν θα γίνονταν χωρίς την πρόταση.</p>

```
Evidence: Linden, Smith, York, Amazon.com Recommendations: Item-to-Item Collaborative Filtering, IEEE Internet Computing, Jan–Feb 2003, https://www.cs.umd.edu/~samir/498/Amazon-Recommendations.pdf : «item-to-item collaborative filtering», «measure the cosine of the angle between the two vectors», «use the cosine measure … in which each vector corresponds to an item». 2/√12 = 0.57735 (ar7D_calc.py). «A10» is a name used by sellers, not by Amazon (https://www.sellerlabs.com/blog/understanding-amazon-a10-algorithm/ : «there was no "official" update from A9 to A10»). 35%: https://www.mdm.com/articles/amazons-secret-to-ai-powered-product-recommendations cites a 2013 McKinsey article (WebSearch excerpt); «740%» not found in any source.

OLD:
```
2. Target: Προβλέποντας το Μέλλον με 87% Ακρίβεια
```
NEW:
```
2. Target: Η πρόβλεψη της εγκυμοσύνης
```
Evidence: The 87% is not an accuracy, see below.

OLD:
```
έγινε διάσημη—και κάπως αμφιλεγόμενη—για το προηγμένο σύστημα πρόβλεψης εγκυμοσύνης που ανέπτυξε ο στατιστικολόγος της, <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Andrew+Pole+Target&amp;bbid=7136655045781905113&amp;bpid=5582619220064092034" target="_blank">Andrew Pole</a>.
```
NEW:
```
έγινε γνωστή το 2012, όταν οι New York Times έγραψαν ότι ο στατιστικολόγος της Andrew Pole είχε φτιάξει ένα μοντέλο που εκτιμά από τις αγορές αν μια πελάτισσα είναι έγκυος.
```
Evidence: New York Times Magazine, 16–19 Feb 2012 (C. Duhigg), PDF https://moglen.law.columbia.edu/twiki/pub/CompPrivConst/HowCompaniesLearnOurConsumingSecrets/How_Companies_Learn_Your_Secrets_-_NYTimes.com.pdf : «Andrew Pole had just started working as a statistician for Target in 2002 …».

OLD:
```
Ο Pole ανακάλυψε ότι υπάρχουν 25 προϊόντα που, όταν αγοράζονται σε συγκεκριμένο συνδυασμό, υποδηλώνουν εγκυμοσύνη με εκπληκτική ακρίβεια. Αυτά περιελάμβαναν:
```
NEW:
```
Ο Pole βρήκε περίπου <strong>25 προϊόντα</strong> που, αν εξεταστούν μαζί, δίνουν σε κάθε πελάτισσα μια βαθμολογία «πρόβλεψης εγκυμοσύνης». Το άρθρο αναφέρει ανάμεσα σε άλλα:
```
Evidence: New York Times Magazine, 16–19 Feb 2012 (C. Duhigg), PDF https://moglen.law.columbia.edu/twiki/pub/CompPrivConst/HowCompaniesLearnOurConsumingSecrets/How_Companies_Learn_Your_Secrets_-_NYTimes.com.pdf : «he was able to identify about 25 products that, when analyzed together, allowed him to assign each shopper a “pregnancy prediction” score».

OLD:
```
(πρώτες 20 εβδομάδες)
```
NEW:
```
(στις πρώτες 20 εβδομάδες)
```
Evidence: Wording; «in the first 20 weeks, pregnant women loaded up on supplements like calcium, magnesium and zinc».

OLD:
```
<p class="whitespace-normal break-words"><strong>Εντυπωσιακά Αποτελέσματα</strong></p><ul class="[&amp;:not(:last-child)_ul]:pb-1 [&amp;:not(:last-child)_ol]:pb-1 list-disc space-y-2.5 pl-7">
<li class="whitespace-normal break-words">Το σύστημα μπορούσε να εκτιμήσει την προβλεπόμενη ημερομηνία γέννησης με <strong>ακρίβεια 87-90%</strong></li>
<li class="whitespace-normal break-words">Οι πελάτες που έλαβαν στοχευμένες προσφορές ξόδεψαν κατά μέσο όρο <strong>πάνω από $50 στο κατάστημα</strong></li>
<li class="whitespace-normal break-words">Το τμήμα Guest Analytics συνέβαλε με επιπλέον <strong>$600 εκατομμύρια ετησίως</strong> στα έσοδα της Target</li>
</ul>
```
NEW:
```
<p><strong>Τι σημαίνει το «87%»</strong></p>
<p>Ο αριθμός που συνήθως αναφέρεται ως «ακρίβεια 87%» <strong>δεν είναι μέτρηση</strong>. Στο άρθρο είναι ένα υποθετικό παράδειγμα: μια φανταστική πελάτισσα, η Jenny Ward, που με βάση όσα αγόρασε έχει «ας πούμε, 87% πιθανότητα» να είναι έγκυος. Την πραγματική ακρίβεια του μοντέλου δεν τη γνωρίζουμε.</p>

```
Evidence: New York Times Magazine, 16–19 Feb 2012 (C. Duhigg), PDF https://moglen.law.columbia.edu/twiki/pub/CompPrivConst/HowCompaniesLearnOurConsumingSecrets/How_Companies_Learn_Your_Secrets_-_NYTimes.com.pdf : «One Target employee I spoke to provided a hypothetical example. Take a fictional Target shopper named Jenny Ward … There’s, say, an 87 percent chance that she’s pregnant and that her delivery date is sometime in late August». «Over $50 per customer» and «$600 million a year» were not found in any source.

OLD:
```
Η Έξυπνη Στρατηγική
```
NEW:
```
Το ζήτημα της ιδιωτικότητας
```
Evidence: Neutral heading.

OLD:
```
Η λύση; Ανέμιξαν τις στοχευμένες διαφημίσεις για μωρά με άλλες, φαινομένως τυχαίες προσφορές (όπως χλοοκοπτικά μηχανήματα ή κρασί), μειώνοντας το "creep factor" ενώ διατηρούσαν την αποτελεσματικότητα.
```
NEW:
```
Έτσι ανακάτευε τις προσφορές για μωρά με άλλες άσχετες, π.χ. για μηχανές του γκαζόν ή ποτήρια κρασιού, ώστε να φαίνονται τυχαίες. Το παράδειγμα συζητιέται ως σήμερα, γιατί μια τέτοια πρόβλεψη αποκαλύπτει <strong>ευαίσθητα προσωπικά δεδομένα</strong> που η πελάτισσα δεν έδωσε ποτέ.
```
Evidence: New York Times Magazine, 16–19 Feb 2012 (C. Duhigg), PDF https://moglen.law.columbia.edu/twiki/pub/CompPrivConst/HowCompaniesLearnOurConsumingSecrets/How_Companies_Learn_Your_Secrets_-_NYTimes.com.pdf : «We’d put an ad for a lawn mower next to diapers. We’d put a coupon for wineglasses next to infant clothes. That way, it looked like all the products were chosen by chance».

OLD:
```
<p class="whitespace-normal break-words"><strong>Η Μακροχρόνια Επίπτωση</strong></p><p class="whitespace-normal break-words">Όταν το τμήμα analytics ιδρύθηκε το 2002, τα έσοδα της Target ήταν $39.9 δισεκατομμύρια. Το 2017, είχαν σχεδόν <strong>διπλασιαστεί στα $71.9 δισεκατομμύρια</strong>.</p>
```
NEW:
```
<p><strong>Τα έσοδα</strong></p>
<p>Το άρθρο αναφέρει ότι από το 2002 ως το 2010 τα έσοδα της Target αυξήθηκαν από 44 σε 67 δισεκατομμύρια δολάρια, δηλαδή κατά 52% περίπου. Πόσο συνέβαλε το μοντέλο δεν είναι γνωστό: στο ίδιο διάστημα άλλαξαν και πολλά άλλα.</p>

```
Evidence: New York Times Magazine, 16–19 Feb 2012 (C. Duhigg), PDF https://moglen.law.columbia.edu/twiki/pub/CompPrivConst/HowCompaniesLearnOurConsumingSecrets/How_Companies_Learn_Your_Secrets_-_NYTimes.com.pdf : «… was hired — and 2010, Target’s revenues grew from $44 billion to $67 billion». 67/44 = 1.5227. The article’s own sentence implied that the department doubled the revenues. Also two dollar signs in one text (read as math by the theme).

OLD:
```
3. Sephora: Η Εξυπηρέτηση του Μέλλοντος
```
NEW:
```
3. Sephora: Εικονική δοκιμή και chatbots
```
Evidence: Hype.

OLD:
```
επένδυσε σημαντικά σε chatbots με τεχνητή νοημοσύνη από το 2016, δημιουργώντας το "<a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Sephora+Virtual+Artist&amp;bbid=7136655045781905113&amp;bpid=5582619220064092034" target="_blank">Sephora Virtual Artist</a>" και άλλα καινοτόμα εργαλεία.
```
NEW:
```
παρουσίασε το 2016 το «Sephora Virtual Artist», για εικονική δοκιμή μακιγιάζ, και εργαλεία συνομιλίας (chatbots) στο Facebook Messenger.
```
Evidence: PR Newswire, Nov 2016, https://prnewswire.com/news-releases/sephora-debuts-two-new-bot-powered-beauty-tools-for-messenger-300356227.html : «Sephora Reservation Assistant … Color Match for Sephora Virtual Artist».

OLD:
```
Δυνατότητες που Εντυπωσιάζουν
```
NEW:
```
Τι προσέφεραν
```
Evidence: Hype.

OLD:
```
Τα chatbots της Sephora προσφέρουν:
```
NEW:
```
Τα εργαλεία εκείνα προσέφεραν:
```
Evidence: They date from 2016–2018; the present state of the Messenger bots is not confirmed.

OLD:
```
<strong>Αναγνώριση προσώπου</strong> και ανάλυση τόνου δέρματος
```
NEW:
```
<strong>Αντιστοίχιση χρωμάτων</strong>: το Color Match βρίσκει σε μια φωτογραφία την απόχρωση και προτείνει παρόμοιο προϊόν
```
Evidence: Same press release: «a shade matching addition to the Sephora Virtual Artist bot that scans any photo and instantly provides …». Face recognition (identification) is not mentioned.

OLD:
```
<p class="whitespace-normal break-words"><strong>Τεχνολογία Αιχμής</strong></p><p class="whitespace-normal break-words">Το σύστημα χρησιμοποιεί προηγμένη <strong>επεξεργασία φυσικής γλώσσας (NLP)</strong> και έχει εκπαιδευτεί με εκτεταμένα δεδομένα για προϊόντα ομορφιάς, επιτρέποντάς του να κατανοεί και να απαντά αποτελεσματικά σε πολύπλοκα ερωτήματα πελατών.</p><p class="whitespace-normal break-words"><strong>Μετρήσιμα Οφέλη που Μετράνε</strong></p><p class="whitespace-normal break-words">Τα αποτελέσματα είναι εντυπωσιακά:</p><p class="whitespace-normal break-words"><strong>Αποδοτικότητα:</strong></p><ul class="[&amp;:not(:last-child)_ul]:pb-1 [&amp;:not(:last-child)_ol]:pb-1 list-disc space-y-2.5 pl-7">
<li class="whitespace-normal break-words"><strong>75% των ημερήσιων ερωτημάτων</strong> επιλύονται αυτόματα από το chatbot</li>
<li class="whitespace-normal break-words"><strong>Μείωση χρόνου απόκρισης</strong> από λεπτά σε λιγότερο από <strong>10 δευτερόλεπτα</strong></li>
<li class="whitespace-normal break-words"><strong>72% των ρουτινών ερωτημάτων</strong> διεκπεραιώνονται αυτόνομα</li>
</ul><p class="whitespace-normal break-words"><strong>Ικανοποίηση Πελατών:</strong></p><ul class="[&amp;:not(:last-child)_ul]:pb-1 [&amp;:not(:last-child)_ol]:pb-1 list-disc space-y-2.5 pl-7">
<li class="whitespace-normal break-words"><strong>73% των αλληλεπιδράσεων</strong> χαρακτηρίστηκαν χρήσιμες από τους χρήστες</li>
<li class="whitespace-normal break-words"><strong>44% αύξηση αλληλεπίδρασης</strong> πελατών με το chatbot</li>
</ul><p class="whitespace-normal break-words"><strong>Οικονομικά Αποτελέσματα:</strong></p><ul class="[&amp;:not(:last-child)_ul]:pb-1 [&amp;:not(:last-child)_ol]:pb-1 list-disc space-y-2.5 pl-7">
<li class="whitespace-normal break-words"><strong>18% μείωση εγκατάλειψης καλαθιού</strong> για χρήστες που αλληλεπίδρασαν με το chatbot</li>
<li class="whitespace-normal break-words"><strong>25% αύξηση στις μετατροπές πωλήσεων</strong> από συνεδρίες που περιλαμβάνουν το chatbot</li>
<li class="whitespace-normal break-words"><strong>20% μείωση λειτουργικών κοστών</strong> εξυπηρέτησης πελατών</li>
<li class="whitespace-normal break-words">Μηνιαίες εξοικονομήσεις περίπου <strong>€3,000</strong> από την αυτοματοποίηση</li>
</ul><p class="whitespace-normal break-words"><strong>Η Μεγάλη Εικόνα:</strong></p><ul class="[&amp;:not(:last-child)_ul]:pb-1 [&amp;:not(:last-child)_ol]:pb-1 list-disc space-y-2.5 pl-7">
<li class="whitespace-normal break-words"><strong>11% αύξηση παραγγελιών</strong> στις ΗΠΑ μετά τη χρήση chatbots</li>
<li class="whitespace-normal break-words">Πάνω από <strong>200 εκατομμύρια εικονικές δοκιμές</strong> έως το 2018</li>
<li class="whitespace-normal break-words">Τα έσοδα e-commerce αυξήθηκαν από <strong>$580 εκατομμύρια το 2016 σε πάνω από $3 δισεκατομμύρια το 2022</strong> (αύξηση 4x σε 6 χρόνια)</li>
</ul>
```
NEW:
```
<p><strong>Αποτελέσματα</strong></p>
<p>Η εταιρεία ανακοίνωσε ότι ως το 2018 είχαν δοκιμαστεί εικονικά πάνω από <strong>200 εκατομμύρια αποχρώσεις</strong>. Για τις διαδικτυακές πωλήσεις του sephora.com υπάρχουν εκτιμήσεις τρίτων: περίπου 0,58 δισεκατομμύρια δολάρια το 2016 και 3,06 δισεκατομμύρια το 2022, δηλαδή πάνω από πενταπλάσιες. Στο μεταξύ όμως μεσολάβησε η πανδημία και αυξήθηκε όλο το ηλεκτρονικό εμπόριο, οπότε η αύξηση δεν μπορεί να αποδοθεί στα chatbots.</p>

```
Evidence: TechRepublic, https://www.techrepublic.com/article/how-sephora-is-leveraging-ar-and-ai-to-transform-retail-and-help-customers-buy-cosmetics (WebSearch excerpt): «200 million shades tried on, and over 8.5 million visits to the feature, according to the company» (shades, not trials by users). Statista/ecommerceDB, https://www.statista.com/statistics/1383797/sephora-revenue-development-ecommercedb/ (excerpt): 2016: 580, 2022: 3062.5 million; 3062.5/580 = 5.28. The figures 75%, 72%, 73%, 44%, 18%, 25%, 20%, €3,000 and 11% were not found in any Sephora source.

OLD:
```
Άλλες Σημαντικές Εφαρμογές
```
NEW:
```
Άλλες εφαρμογές
```
Evidence: Wording.

OLD:
```
Ανάλυση Συναισθήματος: Starbucks
```
NEW:
```
Εξατομίκευση: Starbucks
```
Evidence: See the next edit.

OLD:
```
<p class="whitespace-normal break-words">Η <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Starbucks+machine+learning+marketing&amp;bbid=7136655045781905113&amp;bpid=5582619220064092034" target="_blank">Starbucks</a> χρησιμοποιεί εργαλεία ανάλυσης συναισθήματος για να παρακολουθεί τα μέσα κοινωνικής δικτύωσης σε πραγματικό χρόνο. Αυτό της επιτρέπει να:</p><ul class="[&amp;:not(:last-child)_ul]:pb-1 [&amp;:not(:last-child)_ol]:pb-1 list-disc space-y-2.5 pl-7">
<li class="whitespace-normal break-words">Εντοπίζει τάσεις στις προτιμήσεις πελατών</li>
<li class="whitespace-normal break-words">Προσαρμόζει το μενού της ανάλογα</li>
<li class="whitespace-normal break-words">Ανταποκρίνεται άμεσα σε αρνητικά σχόλια</li>
<li class="whitespace-normal break-words">Δημιουργεί καμπάνιες που συντονίζονται με το συναίσθημα του κοινού</li>
</ul>
```
NEW:
```
<p>Η Starbucks παρουσίασε το 2019 την πλατφόρμα <strong>Deep Brew</strong>. Σύμφωνα με την εταιρεία, στόχος ήταν να τροφοδοτεί τις εξατομικευμένες προτάσεις, να βοηθά στον προγραμματισμό των βαρδιών και να οργανώνει τα αποθέματα των καταστημάτων.</p>

```
Evidence: diginomica, https://diginomica.com/when-ai-meets-burger-and-bean-starbucks-and-mcdonalds-pursuit-personalization : «Deep Brew will increasingly power our personalization engine, optimize store labor allocations, and drive inventory management in our stores». For the sentiment analysis of social media no source was found.

OLD:
```
<p class="whitespace-normal break-words">Η <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Audi+machine+learning+marketing&amp;bbid=7136655045781905113&amp;bpid=5582619220064092034" target="_blank">Audi</a> χρησιμοποιεί αλγόριθμους μηχανικής μάθησης για:</p><ul class="[&amp;:not(:last-child)_ul]:pb-1 [&amp;:not(:last-child)_ol]:pb-1 list-disc space-y-2.5 pl-7">
<li class="whitespace-normal break-words">Στόχευση χρηστών που έχουν δείξει ενδιαφέρον για πολυτελή οχήματα</li>
<li class="whitespace-normal break-words">Ανάλυση συμπεριφορών χρηστών σε πραγματικό χρόνο</li>
<li class="whitespace-normal break-words">Προσαρμογή διαφημιστικών μηνυμάτων ανάλογα με το στάδιο του customer journey</li>
<li class="whitespace-normal break-words">Βελτιστοποίηση προϋπολογισμού διαφήμισης δυναμικά</li>
</ul>
```
NEW:
```
<p>Για το μοντέλο Q2 η Audi χρησιμοποίησε τις επιλογές των επισκεπτών στον «διαμορφωτή» αυτοκινήτου της ιστοσελίδας της και έφτιαξε αυτόματα πάνω από 6.000 παραλλαγές μιας διαφήμισης. Σύμφωνα με τη Google, που πουλά την υπηρεσία, οι διαφημίσεις που αγοράστηκαν αυτόματα (programmatic) είχαν κατά μέσο όρο τετραπλάσιο ποσοστό μετατροπής από όσες αγοράστηκαν με τον παραδοσιακό τρόπο.</p>

```
Evidence: Google Marketing Platform case study, https://marketingplatform.google.com/about/resources/audi-dynamic-creative-ads-reinforce-car-customization-possibilities/ : «create more than 6,000 variations of the ad»; «Buying ads programmatically led, on average, to a conversion rate four times higher than ads bought using traditional methods».

OLD:
```
Τα Οικονομικά Οφέλη της Μηχανικής Μάθησης
```
NEW:
```
Τι λένε οι έρευνες
```
Evidence: Hype.

OLD:
```
<p class="whitespace-normal break-words">Η υιοθέτηση της ML στο μάρκετινγκ προσφέρει πολλαπλά, μετρήσιμα οφέλη:</p><h3 class="text-lg font-bold text-text-100 mt-1 -mb-1.5">1. Αυτοματοποίηση Εργασιών</h3><p class="whitespace-normal break-words">Μείωση χρόνου και κόστους διαχείρισης μεγάλου όγκου δεδομένων και πελατειακών ερωτημάτων. Ήδη, <strong>69.1% των marketers</strong> έχουν ενσωματώσει AI στις λειτουργίες τους (στατιστικά 2024).</p><h3 class="text-lg font-bold text-text-100 mt-1 -mb-1.5">2. Βελτιωμένη Εμπειρία Πελάτη</h3><p class="whitespace-normal break-words">Η εξατομίκευση είναι πλέον αναμενόμενη, όχι προαιρετική:</p><ul class="[&amp;:not(:last-child)_ul]:pb-1 [&amp;:not(:last-child)_ol]:pb-1 list-disc space-y-2.5 pl-7">
<li class="whitespace-normal break-words"><strong>91% των καταναλωτών</strong> είναι πιο πιθανό να αγοράσουν από brand που θυμάται τις προτιμήσεις τους</li>
<li class="whitespace-normal break-words"><strong>75% των πελατών</strong> είναι πιο πιθανό να αγοράσουν βάσει εξατομικευμένων προτάσεων</li>
<li class="whitespace-normal break-words"><strong>44% των καταναλωτών</strong> νιώθουν απογοητευμένοι όταν τα brands δεν προσφέρουν εξατομικευμένες εμπειρίες</li>
</ul><h3 class="text-lg font-bold text-text-100 mt-1 -mb-1.5">3. Αύξηση Πωλήσεων</h3><p class="whitespace-normal break-words">Με στοχευμένες και εξατομικευμένες καμπάνιες, η μετατροπή υποψήφιων πελατών σε αγοραστές αυξάνεται δραματικά. <strong>54% των retailers</strong> αναφέρουν ότι οι προτάσεις προϊόντων είναι ο βασικός οδηγός της μέσης αξίας παραγγελίας.</p><h3 class="text-lg font-bold text-text-100 mt-1 -mb-1.5">4. Οικονομική Δυναμική</h3><p class="whitespace-normal break-words">Ο τομέας AI marketing προβλέπεται να φτάσει τα <strong>$40 δισεκατομμύρια έως το 2024</strong>, υπογραμμίζοντας την ταχεία επέκταση και τη σημασία του στον ψηφιακό μετασχηματισμό.</p>
```
NEW:
```
<ul>
<li>Σε έρευνα του Influencer Marketing Hub το 2024, με 1.290 συμμετέχοντες, το <strong>69,1%</strong> των ανθρώπων του μάρκετινγκ δήλωσε ότι χρησιμοποιεί τεχνητή νοημοσύνη στη δουλειά του.</li>
<li>Σε έρευνα της Accenture το 2018, με 8.000 καταναλωτές σε οκτώ χώρες, το <strong>91%</strong> δήλωσε ότι είναι πιθανότερο να αγοράσει από μια εταιρεία που το αναγνωρίζει, το θυμάται και του κάνει σχετικές προσφορές.</li>
</ul>
<p>Και στις δύο περιπτώσεις πρόκειται για δηλώσεις και όχι για μετρημένες αγορές. Οι έρευνες έγιναν από εταιρείες του ίδιου κλάδου.</p>

```
Evidence: https://influencermarketinghub.com/ai-marketing-benchmark-report/ (WebSearch excerpt): 2024 AI adoption 69.1%, survey of 1,290 marketers. https://newsroom.accenture.com/news/2018/widening-gap-between-consumer-expectations-and-reality-in-personalization-signals-warning-for-brands-accenture-interactive-research-finds : «91 percent of consumers are more likely to shop with brands that recognize, remember, and provide them with relevant offers and recommendations»; «surveyed 8,000 consumers from United States, United Kingdom, Canada, France, Germany, Sweden, Italy and Spain». 75%, 44%, 54% not traced to a source; the «$40 billion by 2024» forecast has passed.

OLD:
```
Τα παραδείγματα της Amazon, Target και Sephora αποδεικνύουν ότι η μηχανική μάθηση δεν είναι απλώς ένα buzzword—είναι μια πραγματική, μετρήσιμη επένδυση που μετασχηματίζει τον τρόπο που οι επιχειρήσεις κατανοούν και εξυπηρετούν τους πελάτες τους.
```
NEW:
```
Τα παραδείγματα δείχνουν πού χρησιμοποιείται η μηχανική μάθηση στο μάρκετινγκ: στις προτάσεις προϊόντων, στην πρόβλεψη αναγκών και στην προσαρμογή των διαφημίσεων.
```
Evidence: Overstatement softened.

OLD:
```
Από το 35% των πωλήσεων της Amazon που προέρχονται από προτάσεις, έως τα $600 εκατομμύρια επιπλέον έσοδα της Target, και τη 4x αύξηση των e-commerce εσόδων της Sephora, τα αποτελέσματα μιλούν από μόνα τους.
```
NEW:
```
Για τους εντυπωσιακούς αριθμούς που κυκλοφορούν αξίζει κάθε φορά μια ερώτηση: ποιος το μέτρησε, πώς, και τι θα είχε συμβεί χωρίς τον αλγόριθμο;
```
Evidence: The three figures are removed or corrected above.

## 95 — Clustering
OLD:
```
alt="Clustering: Ομαδοποίηση Δεδομένων με Μηχανική Μάθηση"
```
NEW:
```
alt="Αριστερά μαύρα σημεία (Original Data), δεξιά τα ίδια σημεία χρωματισμένα σε τρεις ομάδες (Clustered Data)"
```
Evidence: Alt text describes the picture.

OLD:
```
Αντί να του “λέμε” τι ψάχνει, ο αλγόριθμος ανακαλύπτει <strong data-end="579" data-start="569">μοτίβα</strong> και <strong data-end="595" data-start="584">σχέσεις</strong> μόνος του, εντοπίζοντας ποια δεδομένα είναι <strong data-end="673" data-start="640">περισσότερο όμοια μεταξύ τους</strong>.
```
NEW:
```
Δεν του δίνουμε έτοιμες κατηγορίες: ο αλγόριθμος βάζει μαζί τα δεδομένα που είναι <strong>περισσότερο όμοια μεταξύ τους</strong>. Εμείς όμως διαλέγουμε πώς μετριέται η ομοιότητα και συχνά και το πλήθος των ομάδων, γι’ αυτό διαφορετικές επιλογές δίνουν διαφορετικές ομαδοποιήσεις.
```
Evidence: scikit-learn, https://scikit-learn.org/stable/modules/clustering.html : k-means «requires the number of clusters to be specified». The algorithm does not find patterns wholly «on its own».

OLD:
```
υπάρχουν και άλλες μέθοδοι όπως <strong data-end="1092" data-start="1065"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=hierarchical+clustering&amp;bbid=7136655045781905113&amp;bpid=8006941239872318496" target="_blank">hierarchical clustering</a></strong> και <strong data-end="1107" data-start="1097"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=DBSCAN&amp;bbid=7136655045781905113&amp;bpid=8006941239872318496" target="_blank">DBSCAN</a></strong>.
```
NEW:
```
υπάρχουν και άλλες μέθοδοι, όπως το <strong>hierarchical clustering</strong> και το <strong>DBSCAN</strong>. Στο k-means διαλέγουμε από πριν τον αριθμό k των ομάδων. Ο αλγόριθμος επαναλαμβάνει δύο βήματα, ώσπου να μην αλλάζει τίποτα: κάθε σημείο πηγαίνει στο πλησιέστερο κέντρο και κάθε κέντρο μετακινείται στον μέσο όρο των σημείων του. Για παράδειγμα, τα 1, 2, 3, 10, 11, 12 με k = 2 και αρχικά κέντρα 1 και 2 καταλήγουν στις ομάδες {1, 2, 3} και {10, 11, 12} με κέντρα 2 και 11.
```
Evidence: The post named the algorithm without saying what it does. Example run in ar7D_calc.py: centres 1, 2 → 1, 7.6 → 2, 11 (stable).

OLD:
```
με παρόμοιες λειτουργίες ή χαρακτηριστικά.
```
NEW:
```
με παρόμοια έκφραση, που ίσως έχουν και συγγενικές λειτουργίες.
```
Evidence: Clustering in genomics works on expression profiles; common function is a hypothesis from it (Eisen et al., PNAS 1998, Cluster analysis and display of genome-wide expression patterns, https://www.pnas.org/doi/10.1073/pnas.95.25.14863 ).

OLD:
```
είναι ένα ισχυρό εργαλείο που μας βοηθά να <strong data-end="1823" data-start="1792">ανακαλύψουμε την κρυφή δομή</strong> των δεδομένων.
```
NEW:
```
μας βοηθά να δούμε αν τα δεδομένα χωρίζονται σε φυσικές ομάδες. Οι ομάδες που βγάζει χρειάζονται έλεγχο, γιατί ο αλγόριθμος δίνει ομάδες ακόμη και σε τυχαία σημεία.
```
Evidence: k-means always returns k groups, also for uniform random points.

## 96 — Hexapawn
OLD:
```
και μπορούν να αιχμαλωτίσουν διαγώνια.
```
NEW:
```
κατά ένα τετράγωνο, αν είναι άδειο, και αιχμαλωτίζουν διαγώνια. Κερδίζει όποιος φτάσει ένα πιόνι στην απέναντι σειρά, πάρει όλα τα πιόνια του αντιπάλου ή τον αφήσει χωρίς νόμιμη κίνηση.
```
Evidence: Gardner, A Matchbox Game-Learning Machine, https://www.gwern.net/doc/reinforcement-learning/model-free/1991-gardner-ch8amatchboxgamelearningmachine.pdf : «The game is won in any of three ways: 1. By advancing a pawn to the third row. 2. By capturing all enemy pieces. 3. By achieving a position in which the enemy cannot move». The goal was missing.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh-LIEXhbbOXNt_eoV7inKmJYJUcMl6UzN-syjpLgJfU_m-QZ8Vgj1JrhI9YQirnP82tixlaN5HU0s4EY_Sbpl3q-VtlBUfZPT8cwYToQZvPZfFgHxb2WU-nmsMteB_AeC0VxVvY7McoBoSjKYN2kEqYv6lqmb1S5nxo3rJYSIQZqShv0tq77ttBM0dA28/s960/image%20(5).jpg" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" alt="Diagram of the Hexapawn 3x3 chessboard showing three white and three black pawns in their starting positions." border="0" data-original-height="960" data-original-width="960" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh-LIEXhbbOXNt_eoV7inKmJYJUcMl6UzN-syjpLgJfU_m-QZ8Vgj1JrhI9YQirnP82tixlaN5HU0s4EY_Sbpl3q-VtlBUfZPT8cwYToQZvPZfFgHxb2WU-nmsMteB_AeC0VxVvY7McoBoSjKYN2kEqYv6lqmb1S5nxo3rJYSIQZqShv0tq77ttBM0dA28/s1600/image%20(5).jpg" /></a></div>
```
NEW:
```
<svg viewBox="0 0 300 300" role="img" aria-label="Αρχική θέση του Hexapawn: τρία μαύρα πιόνια στην πάνω σειρά, τρία λευκά στην κάτω, η μεσαία σειρά άδεια" style="display: block; height: auto; margin: 16px auto; max-width: 100%; width: 340px;" xmlns="http://www.w3.org/2000/svg"><rect x="40" y="15" width="80" height="80" fill="#d9b98c" stroke="#7a5c33"></rect><rect x="120" y="15" width="80" height="80" fill="#f5e6cc" stroke="#7a5c33"></rect><rect x="200" y="15" width="80" height="80" fill="#d9b98c" stroke="#7a5c33"></rect><rect x="40" y="95" width="80" height="80" fill="#f5e6cc" stroke="#7a5c33"></rect><rect x="120" y="95" width="80" height="80" fill="#d9b98c" stroke="#7a5c33"></rect><rect x="200" y="95" width="80" height="80" fill="#f5e6cc" stroke="#7a5c33"></rect><rect x="40" y="175" width="80" height="80" fill="#d9b98c" stroke="#7a5c33"></rect><rect x="120" y="175" width="80" height="80" fill="#f5e6cc" stroke="#7a5c33"></rect><rect x="200" y="175" width="80" height="80" fill="#d9b98c" stroke="#7a5c33"></rect><g fill="#263238" stroke="#000000" stroke-width="2"><path d="M58 83 L102 83 L98 73 Q87 63 87 49 L73 49 Q73 63 62 73 Z"></path><circle cx="80" cy="40" r="12"></circle></g><g fill="#263238" stroke="#000000" stroke-width="2"><path d="M138 83 L182 83 L178 73 Q167 63 167 49 L153 49 Q153 63 142 73 Z"></path><circle cx="160" cy="40" r="12"></circle></g><g fill="#263238" stroke="#000000" stroke-width="2"><path d="M218 83 L262 83 L258 73 Q247 63 247 49 L233 49 Q233 63 222 73 Z"></path><circle cx="240" cy="40" r="12"></circle></g><g fill="#ffffff" stroke="#263238" stroke-width="2"><path d="M58 243 L102 243 L98 233 Q87 223 87 209 L73 209 Q73 223 62 233 Z"></path><circle cx="80" cy="200" r="12"></circle></g><g fill="#ffffff" stroke="#263238" stroke-width="2"><path d="M138 243 L182 243 L178 233 Q167 223 167 209 L153 209 Q153 223 142 233 Z"></path><circle cx="160" cy="200" r="12"></circle></g><g fill="#ffffff" stroke="#263238" stroke-width="2"><path d="M218 243 L262 243 L258 233 Q247 223 247 209 L233 209 Q233 223 222 233 Z"></path><circle cx="240" cy="200" r="12"></circle></g><g font-family="Arial,sans-serif" font-size="18" fill="#263238" text-anchor="middle"><text x="22" y="61">3</text><text x="80" y="280">a</text><text x="22" y="141">2</text><text x="160" y="280">b</text><text x="22" y="221">1</text><text x="240" y="280">c</text></g></svg><div style="text-align: center;">Η αρχική θέση του Hexapawn</div>
```
Evidence: The AI picture shows four white pawns and two black ones (each side has three), a white pawn already in front, and squares of wrong colour and size; the alt text says «starting positions». Exact drawing instead (ar7D_svg.py).

OLD:
```
τη δεκαετία του 1960, μαζί με οδηγίες για το πώς να φτιάξει κανείς έναν <strong data-end="1239" data-start="1214">«μηχανικό υπολογιστή»</strong> από <strong data-end="1274" data-start="1244">κουτιά σπίρτων και χάντρες</strong> που «μαθαίνει» να παίζει.
```
NEW:
```
τον Μάρτιο του 1962, μαζί με οδηγίες για μια «μηχανή» από <strong>24 κουτιά σπίρτων και χάντρες</strong> που μαθαίνει να το παίζει. Την ονόμασε HER (Hexapawn Educable Robot). Η ιδέα δεν ήταν δική του: το 1961 ο Βρετανός ερευνητής <strong>Donald Michie</strong> είχε φτιάξει με περίπου 300 σπιρτόκουτα τη μηχανή MENACE, που μάθαινε τρίλιζα. Ο Gardner σχεδίασε το Hexapawn για να χρειάζονται λιγότερα κουτιά.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Hexapawn&action=raw : «Mathematical Games, Scientific American, March 1962». Gardner, A Matchbox Game-Learning Machine, https://www.gwern.net/doc/reinforcement-learning/model-free/1991-gardner-ch8amatchboxgamelearningmachine.pdf : «the happy invention of Donald Michie … a ticktacktoe learning machine called MENACE … constructed with three hundred matchboxes»; «I have designed hexapawn, a much simpler game that requires only twenty-four boxes». MENACE: 304 boxes, https://en.wikipedia.org/wiki/Matchbox_Educable_Noughts_and_Crosses_Engine . So Hexapawn was not the first self-learning machine, as the title said.

OLD:
```
Μέσα σε αυτό υπάρχουν <strong data-end="1485" data-start="1452">χάντρες διαφορετικών χρωμάτων</strong>, καθεμία αντιστοιχεί σε μία πιθανή κίνηση.
```
NEW:
```
Μέσα του υπάρχουν <strong>χάντρες διαφορετικών χρωμάτων</strong>: μία για κάθε νόμιμη κίνηση.
```
Evidence: Grammar; Gardner, A Matchbox Game-Learning Machine, https://www.gwern.net/doc/reinforcement-learning/model-free/1991-gardner-ch8amatchboxgamelearningmachine.pdf : «place a single bead to match the color of each arrow».

OLD:
```
Ο άνθρωπος παίζει πρώτος και επιλέγει το κατάλληλο κουτί.
```
NEW:
```
Ο άνθρωπος παίζει πρώτος. Ύστερα πιάνει το κουτί που δείχνει τη θέση που προέκυψε.
```
Evidence: Clearer; Gardner, A Matchbox Game-Learning Machine, https://www.gwern.net/doc/reinforcement-learning/model-free/1991-gardner-ch8amatchboxgamelearningmachine.pdf : «Pick up the matchbox that shows the position on the board».

OLD:
```
Ο υπολογιστής τραβά <strong data-end="1666" data-start="1645">μια τυχαία χάντρα</strong> και εκτελεί τη συγκεκριμένη κίνηση.
```
NEW:
```
Βγάζει στην τύχη <strong>μία χάντρα</strong> και κάνει για λογαριασμό της μηχανής την κίνηση που δείχνει το χρώμα της.
```
Evidence: The boxes do not move by themselves.

OLD:
```
Αν χάσει, <strong data-end="1729" data-start="1718">αφαιρεί</strong> τη χάντρα — η κίνηση «ξεχνιέται».
```
NEW:
```
Αν η μηχανή χάσει, αφαιρείται για πάντα <strong>μόνο η χάντρα της τελευταίας της κίνησης</strong>. Αν κάποιο κουτί μείνει άδειο, η μηχανή εγκαταλείπει και αφαιρείται η χάντρα της προηγούμενης κίνησης.
```
Evidence: Gardner, A Matchbox Game-Learning Machine, https://www.gwern.net/doc/reinforcement-learning/model-free/1991-gardner-ch8amatchboxgamelearningmachine.pdf : «If it loses, punish it by confiscating only the bead that represents its last move … If you should find an empty box … it resigns. In this case confiscate the bead of the preceding move».

OLD:
```
Αν κερδίσει, <strong data-end="1791" data-start="1782">κρατά</strong> όλες τις χάντρες — η κίνηση «μαθαίνεται».
```
NEW:
```
Αν κερδίσει, όλες οι χάντρες επιστρέφουν στα κουτιά τους.
```
Evidence: Gardner, A Matchbox Game-Learning Machine, https://www.gwern.net/doc/reinforcement-learning/model-free/1991-gardner-ch8amatchboxgamelearningmachine.pdf : «If the robot wins, replace all the beads and play again».

OLD:
```
Μετά από πολλές παρτίδες, ο υπολογιστής θα έχει εξαλείψει όλες τις επιλογές που οδηγούν σε ήττα.<br data-end="1936" data-start="1933" />
Το αποτέλεσμα; Ένας «τέλειος παίκτης» που δεν κάνει λάθη.
```
NEW:
```
Σε μια δοκιμή του Gardner η μηχανή έπαιζε τέλεια ύστερα από 36 παρτίδες, από τις οποίες είχε χάσει τις 11. Αυτό είναι δυνατό επειδή στο 3×3 <strong>ο δεύτερος παίκτης έχει στρατηγική νίκης</strong>, και η μηχανή παίζει πάντα δεύτερη.
```
Evidence: Gardner, A Matchbox Game-Learning Machine, https://www.gwern.net/doc/reinforcement-learning/model-free/1991-gardner-ch8amatchboxgamelearningmachine.pdf : «After thirty-six games (including eleven defeats for the robot) it has learned to play a perfect game». Full game tree in ar7D_hex.py: the first player loses with best play; 19 positions up to mirror image, as Gardner says («otherwise nineteen boxes would suffice»); 8 simulated runs of 3000 games: 21–25 defeats, all in the first 585 games, against a random opponent.

OLD:
```
Το Hexapawn είναι ένα <strong data-end="2107" data-start="2048">μοντέλο μάθησης μέσω ενίσχυσης (reinforcement learning)</strong>.
```
NEW:
```
Η μηχανή του Hexapawn είναι ένα απλό παράδειγμα <strong>ενισχυτικής μάθησης (reinforcement learning)</strong>.
```
Evidence: The game is not a model of learning, the machine is; usual Greek term.

OLD:
```
Η μηχανή μαθαίνει μέσω <strong data-end="2151" data-start="2134">πειραματισμού</strong> και <strong data-end="2175" data-start="2156">εξάλειψης λαθών</strong>, όχι μέσω προγραμματισμού ή κανόνων.
```
NEW:
```
Τους κανόνες του παιχνιδιού τούς ξέρει (είναι γραμμένοι στα κουτιά), όχι όμως και τη στρατηγική: αυτή προκύπτει από <strong>δοκιμές</strong> και <strong>διαγραφή λαθών</strong>.
```
Evidence: The rules are built in: Gardner, A Matchbox Game-Learning Machine, https://www.gwern.net/doc/reinforcement-learning/model-free/1991-gardner-ch8amatchboxgamelearningmachine.pdf : «the robot can therefore make all possible moves and only legal moves».

OLD:
```
Αυτή η απλή ιδέα αποτέλεσε το <strong data-end="2258" data-start="2244">πρώτο βήμα</strong> προς τις τεχνικές που χρησιμοποιούν σήμερα τα <strong data-end="2316" data-start="2305"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=AlphaGo&amp;bbid=7136655045781905113&amp;bpid=7419823664925795919" target="_blank">AlphaGo</a></strong> και <strong data-end="2334" data-start="2321"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=AlphaZero&amp;bbid=7136655045781905113&amp;bpid=7419823664925795919" target="_blank">AlphaZero</a></strong> της <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=DeepMind&amp;bbid=7136655045781905113&amp;bpid=7419823664925795919" target="_blank">DeepMind</a>:<br data-end="2351" data-start="2348" />
μηχανές που <strong data-end="2392" data-start="2363">παίζουν με τον εαυτό τους</strong>, <strong data-end="2417" data-start="2394">αναγνωρίζουν μοτίβα</strong>, και <strong data-end="2447" data-start="2423">βελτιώνονται συνεχώς</strong> μέσα από την εμπειρία.
```
NEW:
```
Η ίδια γενική αρχή, σε πολύ πιο σύνθετη μορφή, υπάρχει στα <strong>AlphaGo</strong> και <strong>AlphaZero</strong> της DeepMind, που βελτιώθηκαν παίζοντας με τον εαυτό τους. Παλαιότερο παράδειγμα είναι το πρόγραμμα ντάμας του Arthur Samuel, που δημοσιεύτηκε το 1959.
```
Evidence: «First step» is false: Samuel, Some Studies in Machine Learning Using the Game of Checkers, IBM Journal, 1959 (the paper is also a post of the blog, 1935801429597493661); Gardner names it too.

OLD:
```
Αν και το Hexapawn δε θα μπορούσε να λύσει περίπλοκα προβλήματα όπως <strong data-end="2612" data-start="2589">αναγνώριση προσώπων</strong> ή <strong data-end="2638" data-start="2615">επεξεργασία εικόνας</strong>, έδειξε έναν θεμελιώδη δρόμο:<br data-end="2671" data-start="2668" />
ότι μια μηχανή μπορεί να <strong data-end="2722" data-start="2696">μάθει από την αποτυχία</strong> και να <strong data-end="2761" data-start="2730">βελτιώνει τη στρατηγική της</strong>.
```
NEW:
```
Τα σπιρτόκουτα δεν μπορούν βέβαια να αναγνωρίσουν πρόσωπα ή εικόνες. Δείχνουν όμως με απλό τρόπο ότι μια μηχανή μπορεί να <strong>μάθει από την αποτυχία</strong> και να βελτιώσει τη στρατηγική της.
```
Evidence: Wording.

## TITLE 73: Κρεμαστές γέφυρες και ταλαντώσεις: Γιατί κατέρρευσε η γέφυρα Tacoma Narrows το 1940;
## TITLE 74: Τι κάνει ένας μαθηματικός; Παρατήρηση, γενίκευση, απόδειξη και εφαρμογές
## TITLE 75: Ελληνικά γράμματα στη Φυσική: Τι συμβολίζει κάθε γράμμα από το α ως το ω
## TITLE 76: Είναι τα μαθηματικά παγκόσμια γλώσσα; Σύμβολα, κανόνες και το όραμα του Leibniz
## TITLE 77: Σύμβολο της ανακύκλωσης και ταινία Möbius: Ποιος το σχεδίασε το 1970 και πώς
## TITLE 79: Τοπολογική ανάλυση δεδομένων (TDA) στη βιολογία: Βρόχοι, κενά και barcode
## TITLE 81: Τοπολογία και διαφορική γεωμετρία στη μηχανική μάθηση: TDA και manifold learning
## TITLE 82: Τι είναι η τοπολογία; Γιατί μια κούπα και ένα ντόνατ θεωρούνται το ίδιο σχήμα
## TITLE 83: Τεχνητή νοημοσύνη και καπιταλισμός: Επιχειρήματα υπέρ και κατά
## TITLE 84: Αυτοματοποίηση εργασιών με τεχνητή νοημοσύνη: Τι γίνεται αυτόματα και τι όχι
## TITLE 85: Τι είναι η Python; Από πού πήρε το όνομά της, πού χρησιμοποιείται και πρώτο πρόγραμμα
## TITLE 86: Μεταπτυχιακά μετά το Μαθηματικό: Εξειδικεύσεις και θέσεις εργασίας
## TITLE 87: Gauss, Δήμητρα και ελάχιστα τετράγωνα: Από την αστρονομία στη συνάρτηση απώλειας
## TITLE 88: Πώς βρίσκει τη θέση μας το GPS; Τέσσερις δορυφόροι, γεωδαιτικές και σχετικότητα
## TITLE 89: Shun-ichi Amari: Βραβείο Κιότο 2025 για τη γεωμετρία της πληροφορίας
## TITLE 91: Διαφορική γεωμετρία: Από τον Einstein στα νευρωνικά δίκτυα και τη ροή Ricci
## TITLE 92: Πώς προτείνει βίντεο το TikTok; Τα μαθηματικά των συστημάτων προτάσεων
## TITLE 93: Εσωτερικό γινόμενο και ομοιότητα συνημιτόνου στη μηχανική μάθηση, με παράδειγμα
## TITLE 94: Μηχανική μάθηση στο μάρκετινγκ: Τι ισχύει για Amazon, Target και Sephora
## TITLE 95: Τι είναι το clustering; Ομαδοποίηση δεδομένων και ο αλγόριθμος k-means
## TITLE 96: Hexapawn: Πώς 24 σπιρτόκουτα του Martin Gardner μαθαίνουν να παίζουν τέλεια

## IMG 76: stock picture with «dreamstime» watermarks and a broken formula tg(α−β); removed, exact dot drawing instead.
## IMG 77: AI picture, the «Möbius strip» is a ring with several twists; removed, exact drawing instead.
## IMG 88: AI globe with garbled place names, no satellites; removed, exact drawing instead.
## IMG 96: AI picture with four white and two black pawns; removed, exact starting position instead.

## UNVERIFIED
- 94: «740% higher conversion» (Amazon), «over 50 dollars» and «600 million a year» (Target), 75%, 72%, 73%, 44%, 18%, 25%, 20%, 3,000 euro, 11% (Sephora), 75%, 44%, 54% (consumers, retailers): searched by WebSearch with the figures and company names, no source found; all removed.
- 94: the 35% of Amazon is attributed to McKinsey (2013) only by secondary sources; the McKinsey page did not open from here. The text says so.
- 77: the 1999 interview sentence of Anderson, the 1923 patent of De Forest and the printer ribbon patents were read as search excerpts, not as full pages (403).

## NOTES
- 75: the chart is a humorous children’s poster in English: ι is missing, υ (upsilon) is given as «frequency» (usually ν), ξ as «Riemann Xi function». It is kept. The box of portify.gr at the end is left, the same as in 26 other posts.
- 79: both language buttons tested in Chromium, each shows its own text.
- 87: 7 December (MacTutor) and 31 December 1801 (Wikipedia) are both given for the recovery of Ceres; the text says «December».
- 88: a receiver measures pseudoranges; atmospheric delays are not mentioned in the text beyond «almost straight».
- 90, 78, 80: deleted as duplicates, no title.
- Drawings are generated by /tmp/claude-0/s/436192197584/scratchpad/ar7D_svg.py, numbers by ar7D_calc.py and ar7D_hex.py.
- Rendered with MathJax at 390 px: no wide formula and no MathJax error.

## DESC
- 73: Τι είναι ο συντονισμός, γιατί ο πτερυγισμός και όχι ο απλός συντονισμός έριξε την Tacoma Narrows, και πώς αποσβένονται οι ταλαντώσεις στις γέφυρες.
- 74: Τι κάνει στην πράξη ένας μαθηματικός: παρατηρεί, γενικεύει, μοντελοποιεί και αποδεικνύει, και σε ποιους κλάδους εφαρμόζεται η δουλειά του.
- 75: Όλα τα ελληνικά γράμματα με τις συνηθισμένες σημασίες τους στη Φυσική και τους βασικούς τύπους, από τη γωνιακή επιτάχυνση α ως τη συχνότητα ω.
- 76: Σε τι μοιάζουν τα μαθηματικά με γλώσσα, τι έγραψε ο Αϊνστάιν για τη σκέψη χωρίς λέξεις και πώς οι κουκκίδες δίνουν τον τύπο n(n+1)/2.
- 77: Το σύμβολο της ανακύκλωσης σχεδιάστηκε το 1970 από τον φοιτητή Gary Anderson ως ταινία Möbius: τι είναι η ταινία και πού χρησιμοποιείται.
- 79: Πώς η τοπολογική ανάλυση δεδομένων βρίσκει ομάδες, βρόχους και κενά, με παράδειγμα 20 σημείων σε κύκλο και μια μελέτη του 2011.
- 81: Πώς η τοπολογική ανάλυση δεδομένων και το manifold learning περιγράφουν το σχήμα των δεδομένων στη μηχανική μάθηση, με απλά παραδείγματα.
- 82: Απλή εισαγωγή στην τοπολογία: ποιες ιδιότητες μένουν ίδιες όταν παραμορφώνουμε ένα σχήμα και πού χρησιμεύει, από το μετρό ως τα δίκτυα.
- 83: Επιχειρήματα και από τις δύο πλευρές: αποδοτικότητα και οικονομικός υπολογισμός, αλλά και συγκέντρωση ισχύος, θέσεις εργασίας και επιτήρηση.
- 84: Ποια βήματα μιας ροής εργασίας μπορεί να αναλάβει η τεχνητή νοημοσύνη, ποια οφέλη έχει και γιατί χρειάζεται ακόμη ανθρώπινος έλεγχος.
- 85: Σύντομη γνωριμία με την Python: ποιος τη δημιούργησε, γιατί ονομάστηκε έτσι, πού χρησιμοποιείται και ένα πρώτο πρόγραμμα με το αποτέλεσμά του.
- 86: Μεταπτυχιακές κατευθύνσεις για αποφοίτους Μαθηματικών: δεδομένα, χρηματοοικονομικά, βιοστατιστική, εκπαιδευτική τεχνολογία και μηχανική μάθηση.
- 87: Πώς ξαναβρέθηκε η Δήμητρα το 1801, ποιος δημοσίευσε πρώτος τα ελάχιστα τετράγωνα και τι σχέση έχουν με τη συνάρτηση απώλειας MSE.
- 88: Πώς το GPS υπολογίζει τη θέση από τέσσερις δορυφόρους, πού χρειάζονται οι γεωδαιτικές του ελλειψοειδούς και γιατί διορθώνονται τα ρολόγια.
- 89: Ο Ιάπωνας Shun-ichi Amari τιμήθηκε με το Βραβείο Κιότο 2025: τι είναι η γεωμετρία της πληροφορίας και ποια ήταν η συμβολή του στα νευρωνικά δίκτυα.
- 91: Η καμπυλότητα από τον Gauss και τον Riemann ως τη γενική σχετικότητα, τα τοπία απώλειας, τη γεωμετρία της πληροφορίας και τη ροή Ricci.
- 92: Τι έχει δημοσιεύσει το TikTok για τις προτάσεις βίντεο και πώς λειτουργούν η ομοιότητα διανυσμάτων, η παραγοντοποίηση πινάκων και η διάδοση.
- 93: Τι δείχνει το πρόσημο του εσωτερικού γινομένου, πώς υπολογίζεται η ομοιότητα συνημιτόνου και πού εμφανίζεται σε προτάσεις και νευρωνικά δίκτυα.
- 94: Προτάσεις προϊόντων της Amazon, πρόβλεψη εγκυμοσύνης της Target και εργαλεία της Sephora: ποιοι αριθμοί έχουν πηγή και τι σημαίνουν.
- 95: Τι είναι η ομαδοποίηση χωρίς ετικέτες, πώς δουλεύει βήμα βήμα ο k-means σε έξι αριθμούς και πού χρησιμοποιείται.
- 96: Οι κανόνες του Hexapawn σε σκακιέρα 3×3 και η μηχανή από σπιρτόκουτα και χάντρες του Gardner, που μαθαίνει αφαιρώντας τις χαμένες κινήσεις.
- 78: Διαγράφεται ως διπλότυπο του 79: σύντομη γενική εισαγωγή στην τοπολογική ανάλυση δεδομένων.
- 80: Διαγράφεται ως διπλότυπο του 79: το ίδιο δίγλωσσο άρθρο για την τοπολογική ανάλυση δεδομένων.
- 90: Διαγράφεται ως διπλότυπο του 91: διαφορική γεωμετρία από τον Αϊνστάιν ως τη μηχανική μάθηση.
