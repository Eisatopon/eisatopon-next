# un3 group D: posts 75–99

## DUP live 4568528809690263883 un3#75 8298718057943893083
KEEP 4568528809690263883, DELETE un3#75 8298718057943893083. The same photograph of Einstein (three years old, 1882) is the first of the two pictures of the kept post; #75 is this picture and nothing else. Captions for the kept post in un3_live_D.md.

## DUP live 4514836073066007869 un3#80 6634083510528949828
KEEP 4514836073066007869, DELETE un3#80 6634083510528949828. #80 is only a photo of a packet of Leibniz biscuits; the kept post is an article on the name of the biscuits.

## DUP un3#81 180575841984105223 live 9171073712608484183 live 5815926121367997039
KEEP un3#81 180575841984105223, DELETE 9171073712608484183, DELETE 5815926121367997039 (both live, outside the batch, label «Μαθηματικά γραμματόσημα»). 9171073712608484183 is only the 1980 stamp (also in #81 and #82); 5815926121367997039 is only the Romanian stamp of 1966 (also in #81) and one portrait (also in #82).

## DUP live 5369354938595064044 un3#85 3746140913055149925
KEEP 5369354938595064044, DELETE un3#85 3746140913055149925. The origin of ∫ is told better there; df/dx and f′(x) are in the live post 5880325846395334339. #85 also explains «summa» wrongly («το υψηλότερο, το κορυφαίο»).

## DUP un3#86 7743012547042794107 un3#87 1460877028500221775
KEEP un3#86 7743012547042794107, DELETE un3#87 1460877028500221775. Same problem, word for word; #86 names the source (Quantum).

## DUP live 3309171995585975060 un3#93 688298882652545406
KEEP 3309171995585975060, DELETE un3#93 688298882652545406. Same title and same TIME cover. Text for the kept post in un3_live_D.md.

## DUP live 2129582974357465072 un3#96 5236942615076563389
KEEP 2129582974357465072, DELETE un3#96 5236942615076563389. Same picture and subject (Dirichlet, x⁵ + y⁵ = z⁵); the kept post is more exact (the 1825 proof was partial, Legendre completed it), #96 says he proved it alone at 20.

## DUP live 754008687871249806 un3#97 3815166468290697362
KEEP 754008687871249806, DELETE un3#97 3815166468290697362. Same proof of ln(1/a) = −ln a with areas under y = 1/x; the kept post has an interactive figure and a full proof.

The kept posts outside the batch (4568528809690263883, 4514836073066007869, 5369354938595064044, 3309171995585975060, 2129582974357465072, 754008687871249806) answer 200 (curl) and are not marked DELETE in the un1/un2 reports. No other duplicates start in this range.

## 76 — letters and numbers
OLD:
```
 alt="▪ Γράμματα - γρίφος (3)"
```
NEW:
```
 alt="Τρεις σειρές με τρεις κάρτες: H, C, N, από κάτω 26, 15, 20 και στην τρίτη σειρά R, L και ένα ερωτηματικό"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
Ποιο είναι το γράμμα που λείπει; <br />
```
NEW:
```
Στον πίνακα υπάρχουν γράμματα του λατινικού αλφαβήτου και αριθμοί. Ποιο γράμμα πρέπει να μπει στη θέση του ερωτηματικού; <br />
```
Evidence: The picture holds only Latin letters and numbers.

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><p>Πρώτη σειρά: H, C, N. Δεύτερη σειρά: 26, 15, 20. Τρίτη σειρά: R, L, ?</p>
<details><summary>Απάντηση</summary>
<p>Το γράμμα F.</p>
<p>Αντικαθιστούμε κάθε γράμμα με τη θέση του στο λατινικό αλφάβητο. Σε κάθε στήλη ο μεσαίος αριθμός είναι το άθροισμα των δύο γραμμάτων: H + R = 8 + 18 = 26 και C + L = 3 + 12 = 15. Στην τρίτη στήλη N = 14, άρα λείπει το γράμμα με αριθμό 20 − 14 = 6, δηλαδή το F.</p>
</details></div>
</article>
```
Evidence: python (un3D_calc.py): positions H, C, N, R, L = 8, 3, 14, 18, 12; 8+18 = 26, 3+12 = 15, 20−14 = 6 → F.

## 77 — cables
OLD:
```
 alt="Ποιο από όλα;"
```
NEW:
```
 alt="Ένα κινητό συνδεδεμένο με το μεσαίο από τρία καλώδια που μπλέκονται μεταξύ τους και καταλήγουν στα βύσματα 1, 2 και 3"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><p>Τρία καλώδια είναι μπλεγμένα μεταξύ τους. Πάνω, μόνο το μεσαίο είναι συνδεδεμένο με το κινητό. Σε ποιο από τα βύσματα 1, 2 και 3 καταλήγει το καλώδιο αυτό;</p>
<details><summary>Απάντηση</summary>
<p>Στο βύσμα 3.</p>
<p>Ακολουθούμε το μεσαίο καλώδιο από το κινητό. Κατεβαίνει, στρίβει δεξιά και ανεβαίνει ως τη δεξιά πλευρά. Από εκεί γυρίζει προς τα κάτω, περνά αριστερά, κάνει τη μεγάλη θηλιά στην αριστερή πλευρά και επιστρέφει προς τα δεξιά, όπου καταλήγει στο βύσμα 3. Το αριστερό καλώδιο καταλήγει στο βύσμα 1 και το δεξί στο βύσμα 2.</p>
</details></div>
</article>
```
Evidence: The three cables were followed on enlargements of the picture (un3D_77.png, un3D_77b.png); at every crossing the strand goes on in its own direction. Result: left–1, middle–3, right–2, each end used once.

## 78 — Leibniz in the Harz mines
OLD:
```
 alt="Ο Gottfried Wilhelm Leibniz σε ηλικία 30 ετών"
```
NEW:
```
 alt="Χαρακτικό πορτρέτο του Λάιμπνιτς με μακριά σγουρή περούκα και λευκό λαιμοδέτη"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
την χρήση των
```
NEW:
```
τη χρήση των
```
Evidence: Spelling (final ν).

OLD:
```
την λειτουργία
```
NEW:
```
τη λειτουργία
```
Evidence: Spelling (final ν).

OLD:
```
ο Λάμπνιτς
```
NEW:
```
ο Λάιμπνιτς
```
Evidence: Typo; the name is written Λάιμπνιτς in the rest of the text.

OLD:
```
την δουλειά
```
NEW:
```
τη δουλειά
```
Evidence: Spelling (final ν).

OLD:
```
Martin Daνis «Μαθηματικά και Βιογραφία» (Ευκλείδης Β΄ τ. 87)</div>
```
NEW:
```
Martin Davis, «Μαθηματικά και Βιογραφία» (Ευκλείδης Β΄, τ. 87)</div>
<div style="text-align: justify;"><em>Σημείωση: ο Λάιμπνιτς γεννήθηκε το 1646. Στα χρόνια 1680–1685 ήταν επομένως 34 ως 39 ετών και όχι τριάντα.</em></div>
```
Evidence: Greek ν inside the Latin name. Dates: en.wikipedia «Gottfried Wilhelm Leibniz» raw: «From 1680 to 1685, he struggled to overcome the chronic flooding that afflicted the ducal silver mines in the Harz mountains, but did not succeed» and «Leibniz began promoting a project to use windmills … was shut down by Duke Ernst August in 1685.{{sfnp|Davis|2018|p=9}}»; born 1646, 1680−1646 = 34, 1685−1646 = 39.

## 79 — named after Leibniz
OLD:
```
<a href="https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz">Gottfried Wilhelm Leibniz</a> (1646–1716) was a German philosopher and mathematician.
```
NEW:
```
Ο <a href="https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz">Gottfried Wilhelm Leibniz</a> (1646–1716) ήταν Γερμανός φιλόσοφος και μαθηματικός. Το όνομά του έχουν πάρει θεωρήματα, μέθοδοι, ιδρύματα, ένας αστεροειδής, ακόμη και ένα μπισκότο.
```
Evidence: English text → Greek. Source https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
 alt="List of things named after Gottfried Leibniz"
```
NEW:
```
 alt="Κολάζ με εννέα πορτρέτα: οκτώ του Λάιμπνιτς και, κάτω δεξιά, ένα του Christiaan Huygens"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
In engineering, the following concepts are attributed to Leibniz:
```
NEW:
```
<p><em>Στο κολάζ, το πορτρέτο κάτω δεξιά με το πορτοκαλί ρούχο δεν είναι του Λάιμπνιτς. Είναι ο Christiaan Huygens, ο δάσκαλός του στα μαθηματικά στο Παρίσι.</em></p>
<strong>Μηχανική</strong>
```
Evidence: The portrait was compared with the pictures of https://mathshistory.st-andrews.ac.uk/Biographies/Huygens/pictdisplay/ : it is the same painting as Huygens_5.jpeg. en.wikipedia Leibniz raw: «With Huygens as his mentor, he began a program of self-study».

OLD:
```
In mathematics, several results and concepts are named after Leibniz:
```
NEW:
```
<strong>Μαθηματικά</strong>
```
Evidence: English → Greek.

OLD:
```
In philosophy, the following concepts are attributed to Leibniz:
```
NEW:
```
<strong>Φιλοσοφία</strong>
```
Evidence: English → Greek.

OLD:
```
Additionally, the following are named after Leibniz:
```
NEW:
```
<strong>Ιδρύματα, βραβεία, ουράνια σώματα και άλλα</strong>
```
Evidence: English → Greek.

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_wheel">Leibniz wheel</a>, a cylinder used in a class of mechanical calculators</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_wheel">Τροχός του Leibniz</a>: βαθμιδωτός κύλινδρος που χρησιμοποιήθηκε σε μια κατηγορία μηχανικών αριθμομηχανών</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Stepped_reckoner">Leibniz calculator</a>, a digital mechanical calculator based on the Leibniz wheel</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Stepped_reckoner">Υπολογιστική μηχανή του Leibniz</a>: μηχανική αριθμομηχανή που στηρίζεται στον τροχό του Leibniz</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_algebra">Leibniz algebra</a>, an <a href="https://en.wikipedia.org/wiki/Algebraic_structure">algebraic structure</a><a href="https://en.wikipedia.org/wiki/Zinbiel_algebra">Dual Leibniz algebra</a></li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_algebra">Άλγεβρα Leibniz</a>: μια <a href="https://en.wikipedia.org/wiki/Algebraic_structure">αλγεβρική δομή</a>. Υπάρχει και η <a href="https://en.wikipedia.org/wiki/Zinbiel_algebra">δυϊκή άλγεβρα Leibniz</a></li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Madhava_series">Madhava–Leibniz series</a><a href="https://en.wikipedia.org/wiki/Leibniz_formula_for_%CF%80">Leibniz formula for π</a>, an inefficient method for calculating $π$<span><!--more--></span></li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Madhava_series">Σειρά Madhava–Leibniz</a> και <a href="https://en.wikipedia.org/wiki/Leibniz_formula_for_%CF%80">τύπος του Leibniz για το π</a>: απλή σειρά, αλλά αργή για τον υπολογισμό του $π$<span><!--more--></span></li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_formula_for_determinants">Leibniz formula for determinants</a>, an expression for the determinant of a matrix</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_formula_for_determinants">Τύπος του Leibniz για τις ορίζουσες</a>: έκφραση της ορίζουσας ενός πίνακα</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_harmonic_triangle">Leibniz harmonic triangle</a></li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_harmonic_triangle">Αρμονικό τρίγωνο του Leibniz</a></li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_integral_rule">Leibniz integral rule</a>, a rule for differentiation under the integral sign<a href="https://en.wikipedia.org/wiki/Reynolds_transport_theorem">Leibniz–Reynolds transport theorem</a>, a generalization of the Leibniz integral rule</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_integral_rule">Κανόνας του Leibniz για ολοκληρώματα</a>: παραγώγιση κάτω από το σύμβολο του ολοκληρώματος. Γενίκευσή του είναι το <a href="https://en.wikipedia.org/wiki/Reynolds_transport_theorem">θεώρημα μεταφοράς Leibniz–Reynolds</a></li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Ordinary_differential_equation#Linear_to_the_nth_order_equations">Leibniz's linear differential equation</a>, a first-order, linear, inhomogeneous differential equation</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Ordinary_differential_equation#Linear_to_the_nth_order_equations">Γραμμική διαφορική εξίσωση του Leibniz</a>: πρώτης τάξης, γραμμική, μη ομογενής</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz%27s_notation">Leibniz's notation</a>, a notation in calculus</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz%27s_notation">Συμβολισμός του Leibniz</a>: ο συμβολισμός dy/dx στον Λογισμό</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_operator">Leibniz operator</a>, a concept in abstract logic</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_operator">Τελεστής Leibniz</a>: έννοια της αφηρημένης λογικής</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Transcendental_law_of_homogeneity">Leibniz law</a>, see <a href="https://en.wikipedia.org/wiki/Product_rule">product rule</a> of calculus</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Transcendental_law_of_homogeneity">Νόμος του Leibniz</a>: δείτε τον <a href="https://en.wikipedia.org/wiki/Product_rule">κανόνα παραγώγισης γινομένου</a></li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Product_rule">Leibniz rule</a>, a formula used to find the derivatives of products of two or more functions<a href="https://en.wikipedia.org/wiki/General_Leibniz_rule">General Leibniz rule</a>, a generalization of the product rule</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Product_rule">Κανόνας του Leibniz</a>: η παράγωγος του γινομένου δύο ή περισσότερων συναρτήσεων. Ο <a href="https://en.wikipedia.org/wiki/General_Leibniz_rule">γενικός κανόνας του Leibniz</a> δίνει την παράγωγο οποιασδήποτε τάξης</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz%27s_test">Leibniz's test</a>, also known as Leibniz's rule or Leibniz's criterion</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz%27s_test">Κριτήριο του Leibniz</a> για τις εναλλασσόμενες σειρές</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Fundamental_theorem_of_calculus#Second_part">Newton–Leibniz axiom</a></li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Fundamental_theorem_of_calculus#Second_part">Τύπος Newton–Leibniz</a>: το δεύτερο μέρος του θεμελιώδους θεωρήματος του Λογισμού</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz%27s_gap">Leibniz's gap</a>, a problem in the philosophy of mind</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz%27s_gap">Χάσμα του Leibniz</a>: ένα πρόβλημα στη φιλοσοφία του νου</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Identity_of_indiscernibles">Leibniz's law</a>, an ontological principle about objects' properties</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Identity_of_indiscernibles">Νόμος του Leibniz</a>: οντολογική αρχή για τις ιδιότητες των αντικειμένων (ταυτότητα των μη διακρίσιμων)</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/5149_Leibniz">5149 Leibniz</a>, an asteroid</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/5149_Leibniz">5149 Leibniz</a>: ένας αστεροειδής</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/List_of_libraries_in_Germany#Specialized_libraries">Gottfried Wilhelm Leibniz Bibliothek</a> in Hanover, Germany</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/List_of_libraries_in_Germany#Specialized_libraries">Gottfried Wilhelm Leibniz Bibliothek</a>: βιβλιοθήκη στο Ανόβερο</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz_Prize">Gottfried Wilhelm Leibniz Prize</a>, a German research prize</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz_Prize">Βραβείο Gottfried Wilhelm Leibniz</a>: γερμανικό βραβείο έρευνας</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibnitz_(crater)">Leibnitz</a>, a lunar crater</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibnitz_(crater)">Leibnitz</a>: κρατήρας της Σελήνης</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li>The <a href="https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz_Scientific_Community">Leibniz Association</a>, a union of German research institutes</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz_Scientific_Community">Ένωση Leibniz</a> (Leibniz-Gemeinschaft): ένωση γερμανικών ερευνητικών ινστιτούτων</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/The_Leibniz_Review">The Leibniz Review</a>, a peer-reviewed academic journal devoted to scholarly examination of Gottfried Leibniz's thought and work</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/The_Leibniz_Review">The Leibniz Review</a>: επιστημονικό περιοδικό με κριτές, αφιερωμένο στη σκέψη και στο έργο του</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_University_of_Hannover">Leibniz University of Hannover</a>, a German university</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_University_of_Hannover">Πανεπιστήμιο Leibniz του Ανοβέρου</a></li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_Institute_of_Agricultural_Development_in_Transition_Economies">Leibniz Institute of Agricultural Development in Transition Economies</a>, a research institute located in Halle (Saale)</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_Institute_of_Agricultural_Development_in_Transition_Economies">Ινστιτούτο Leibniz για την αγροτική ανάπτυξη στις οικονομίες σε μετάβαση</a>, στο Halle (Saale)</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_Institute_for_Astrophysics_Potsdam">Leibniz Institute for Astrophysics Potsdam</a>, a German research institute in the area of astrophysics</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_Institute_for_Astrophysics_Potsdam">Ινστιτούτο Leibniz για την αστροφυσική</a>, στο Πότσνταμ</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz-Forschungsinstitut_f%C3%BCr_Molekulare_Pharmakologie">Leibniz institute for molecular pharmacology</a>, a research institute in the Leibniz Association</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz-Forschungsinstitut_f%C3%BCr_Molekulare_Pharmakologie">Ινστιτούτο Leibniz για τη μοριακή φαρμακολογία</a></li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_Institute_for_Science_and_Mathematics_Education_at_the_University_of_Kiel">Leibniz Institute for Science and Mathematics Education at the University of Kiel</a>, a scientific institute in the field of Education Research</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_Institute_for_Science_and_Mathematics_Education_at_the_University_of_Kiel">Ινστιτούτο Leibniz για τη διδακτική των φυσικών επιστημών και των μαθηματικών</a>, στο Κίελο</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_Institute_for_Solid_State_and_Materials_Research">Leibniz Institute for Solid State and Materials Research</a>, a research institute in the Leibniz Association</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_Institute_for_Solid_State_and_Materials_Research">Ινστιτούτο Leibniz για τη στερεά κατάσταση και τα υλικά</a></li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_Society_of_North_America">Leibniz Society of North America</a>, a philosophical society whose purpose is to promote the study of the philosophy of Gottfried Wilhelm Leibniz</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz_Society_of_North_America">Leibniz Society of North America</a>: φιλοσοφική εταιρεία για τη μελέτη της φιλοσοφίας του</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz-Keks">Leibniz-Keks</a>, a German brand of biscuit, although the only connection is that Leibniz lived in Hannover, where the manufacturer is based.<a href="https://en.wikipedia.org/wiki/List_of_things_named_after_Gottfried_Leibniz#cite_note-1">[1]</a></li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz-Keks">Leibniz-Keks</a>: γερμανικά μπισκότα. Η μόνη σχέση είναι ότι ο Leibniz έζησε στο Ανόβερο, όπου έχει έδρα η εταιρεία</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz%E2%80%93Clarke_correspondence">Leibniz–Clarke correspondence</a>, Leibniz' debate with the English philosopher Samuel Clarke</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz%E2%80%93Clarke_correspondence">Αλληλογραφία Leibniz–Clarke</a>: η αντιπαράθεσή του με τον Άγγλο φιλόσοφο Samuel Clarke</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz%E2%80%93Newton_calculus_controversy">Leibniz–Newton calculus controversy</a>, the debate over whether Leibniz or Isaac Newton invented calculus</li>
```
NEW:
```
<li><a href="https://en.wikipedia.org/wiki/Leibniz%E2%80%93Newton_calculus_controversy">Διαμάχη Leibniz–Newton</a>: ποιος από τους δύο επινόησε πρώτος τον απειροστικό λογισμό</li>
```
Evidence: English → Greek; same item in the raw wikitext of https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><em>Πηγή: Wikipedia, «List of things named after Gottfried Leibniz».</em></div>
</article>
```
Evidence: Source of the list (https://en.wikipedia.org/w/index.php?title=List_of_things_named_after_Gottfried_Leibniz&action=raw): the English text of the post is the text of that page.

## 81 — stamps and monuments
OLD:
```
<a href="https://www.dreamstime.com/gottfried-wilhelm-leibniz-europa-important-personalities-serie-circa-moscow-russia-february-stamp-printed-germany-federal-image144019880"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/gottfried-wilhelm-leibniz-europa-important-personalities-serie-circa-moscow-russia-february-stamp-printed-germany-federal-144019880.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments"/></a>
```
NEW:
```
<p style="text-align: justify;">Ο Gottfried Wilhelm Leibniz (1646–1716) τιμήθηκε με γραμματόσημα και μνημεία. Παρακάτω βλέπετε γραμματόσημα από τη Γερμανία και τη Ρουμανία, το άγαλμά του στη Λειψία και μια προτομή.</p><a href="https://www.dreamstime.com/gottfried-wilhelm-leibniz-europa-important-personalities-serie-circa-moscow-russia-february-stamp-printed-germany-federal-image144019880"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/gottfried-wilhelm-leibniz-europa-important-personalities-serie-circa-moscow-russia-february-stamp-printed-germany-federal-144019880.jpg" alt="Γερμανικό γραμματόσημο Europa 1980 αξίας 60 με πορτρέτο του Λάιμπνιτς"/></a><div>Γραμματόσημο της Δυτικής Γερμανίας, σειρά Europa, 60 πφένιχ (1980).</div>
```
Evidence: The stamp shows «EUROPA», «60», «1980».

OLD:
```
<a href="https://www.dreamstime.com/may-leipzig-germany-monument-to-gottfried-wilhelm-leibniz-german-scientist-philosopher-education-leipzig-may-leipzig-image174017342"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/may-leipzig-germany-monument-to-gottfried-wilhelm-leibniz-german-scientist-philosopher-education-leipzig-may-leipzig-174017342.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 2"/></a>
```
NEW:
```
<a href="https://www.dreamstime.com/may-leipzig-germany-monument-to-gottfried-wilhelm-leibniz-german-scientist-philosopher-education-leipzig-may-leipzig-image174017342"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/may-leipzig-germany-monument-to-gottfried-wilhelm-leibniz-german-scientist-philosopher-education-leipzig-may-leipzig-174017342.jpg" alt="Ορειχάλκινο άγαλμα του Λάιμπνιτς σε ψηλό βάθρο μπροστά σε σύγχρονο κτίριο"/></a><div>Το μνημείο του Λάιμπνιτς στην αυλή του Πανεπιστημίου της Λειψίας, σε σχέδιο του Ernst Hähnel (1883).</div>
```
Evidence: de.wikipedia «Leibnizdenkmal (Leipzig)» raw: «Das klassizistische Standbild wurde 1883 nach einem Entwurf von Ernst Hähnel errichtet» … «im Universitätshof in Leipzig».

OLD:
```
<a href="https://www.dreamstime.com/bust-gottfried-wilhelm-leibniz-tuerkenlouis-walhalla-templ-donaustauf-germany-circa-june-philosopher-mathematician-image266059101"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/bust-gottfried-wilhelm-leibniz-tuerkenlouis-walhalla-templ-donaustauf-germany-circa-june-philosopher-mathematician-266059101.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 3"/></a>
```
NEW:
```
<a href="https://www.dreamstime.com/bust-gottfried-wilhelm-leibniz-tuerkenlouis-walhalla-templ-donaustauf-germany-circa-june-philosopher-mathematician-image266059101"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/bust-gottfried-wilhelm-leibniz-tuerkenlouis-walhalla-templ-donaustauf-germany-circa-june-philosopher-mathematician-266059101.jpg" alt="Λευκή μαρμάρινη προτομή του Λάιμπνιτς χωρίς περούκα σε κόκκινο τοίχο"/></a><div>Προτομή στο μνημείο Walhalla, κοντά στο Ρέγκενσμπουργκ (Schadow, 1808).</div>
```
Evidence: en.wikipedia «Walhalla (memorial)» raw: «113. Gottfried Wilhelm Leibniz – philosopher and mathematician (Schadow, 1808)».

OLD:
```
<a href="https://www.dreamstime.com/editorial-stock-image-stamp-printed-german-reich-shows-gottfried-wilhelm-von-leibniz-polymath-mathematician-philosopher-circa-moscow-russia-image79634944"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/stamp-printed-german-reich-shows-gottfried-wilhelm-von-leibniz-polymath-mathematician-philosopher-circa-moscow-russia-79634944.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 4"/></a>
```
NEW:
```
<a href="https://www.dreamstime.com/editorial-stock-image-stamp-printed-german-reich-shows-gottfried-wilhelm-von-leibniz-polymath-mathematician-philosopher-circa-moscow-russia-image79634944"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/stamp-printed-german-reich-shows-gottfried-wilhelm-von-leibniz-polymath-mathematician-philosopher-circa-moscow-russia-79634944.jpg" alt="Μοβ γραμματόσημο Deutsches Reich αξίας 40 με το πρόσωπο του Λάιμπνιτς και διάτρηση"/></a><div>Γραμματόσημο του Γερμανικού Ράιχ, 40 πφένιχ (1926).</div>
```
Evidence: Stamp shows «40», «Deutsches Reich»; year 1926: caption of the live post 1020158630950986470 and https://mathshistory.st-andrews.ac.uk stamp of the same design.

OLD:
```
<a href="https://www.dreamstime.com/monument-to-gottfried-wilhelm-leibniz-courtyard-leipzig-university-leipzig-germany-monument-to-gottfried-wilhelm-leibniz-image167901371"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/monument-to-gottfried-wilhelm-leibniz-courtyard-leipzig-university-leipzig-germany-monument-to-gottfried-wilhelm-leibniz-167901371.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 5"/></a>
```
NEW:
```

```
Evidence: The same Leipzig statue again; repeated picture removed.

OLD:
```
<div style="text-align: center;"><a href="https://www.dreamstime.com/moscow-russia-october-stamp-printed-germany-federal-republic-shows-gottfried-wilhelm-leibniz-europa-important-personalities-image106529853"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/moscow-russia-october-stamp-printed-germany-federal-republic-shows-gottfried-wilhelm-leibniz-europa-important-personalities-106529853.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 6"/></a></div>
```
NEW:
```

```
Evidence: The same 1980 stamp again; repeated picture removed.

OLD:
```
<div style="text-align: center;"><a href="https://www.dreamstime.com/monument-to-gottfried-wilhelm-leibniz-courtyard-leipzig-university-leipzig-germany-monument-to-gottfried-wilhelm-leibniz-image167304169"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/monument-to-gottfried-wilhelm-leibniz-courtyard-leipzig-university-leipzig-germany-monument-to-gottfried-wilhelm-leibniz-167304169.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 7"/></a></div>
```
NEW:
```

```
Evidence: The same Leipzig statue again; repeated picture removed.

OLD:
```
<div style="text-align: center;"><a href="https://www.dreamstime.com/monument-to-gottfried-wilhelm-leibniz-courtyard-leipzig-university-leipzig-germany-monument-to-gottfried-wilhelm-leibniz-image167304237"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/monument-to-gottfried-wilhelm-leibniz-courtyard-leipzig-university-leipzig-germany-monument-to-gottfried-wilhelm-leibniz-167304237.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 8"/></a></div>
```
NEW:
```

```
Evidence: The same Leipzig statue again; repeated picture removed.

OLD:
```
<a href="https://www.dreamstime.com/leibniz-romania-circa-stamp-printed-show-gottfried-wilhelm-image179609907"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/leibniz-romania-circa-stamp-printed-show-gottfried-wilhelm-179609907.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 9"/></a>
```
NEW:
```
<a href="https://www.dreamstime.com/leibniz-romania-circa-stamp-printed-show-gottfried-wilhelm-image179609907"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/leibniz-romania-circa-stamp-printed-show-gottfried-wilhelm-179609907.jpg" alt="Γαλάζιο ρουμανικό γραμματόσημο 1,35 λέι του 1966 με πορτρέτο του Λάιμπνιτς"/></a><div>Γραμματόσημο της Ρουμανίας, 1,35 λέι (1966), για τα 250 χρόνια από τον θάνατό του.</div>
```
Evidence: Stamp shows «MARILE ANIVERSARI CULTURALE», «1,35 LEI», «1966»; 1966 − 1716 = 250.

OLD:
```
<a href="https://www.dreamstime.com/divnoe-stavropol-territory-russia-postage-stamp-germany-th-anniversary-death-gottfried-wilhelm-leibniz-philosopher-image194560184">&nbsp;<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/divnoe-stavropol-territory-russia-postage-stamp-germany-th-anniversary-death-gottfried-wilhelm-leibniz-philosopher-194560184.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 10"/></a>
```
NEW:
```
<a href="https://www.dreamstime.com/divnoe-stavropol-territory-russia-postage-stamp-germany-th-anniversary-death-gottfried-wilhelm-leibniz-philosopher-image194560184">&nbsp;<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/divnoe-stavropol-territory-russia-postage-stamp-germany-th-anniversary-death-gottfried-wilhelm-leibniz-philosopher-194560184.jpg" alt="Κόκκινο γερμανικό γραμματόσημο αξίας 30 με οβάλ πορτρέτο και τις χρονολογίες 1646-1716"/></a><div>Γραμματόσημο της Δυτικής Γερμανίας, 30 πφένιχ (1966), για την ίδια επέτειο.</div>
```
Evidence: Stamp shows «30», «1646–1716»; live post 1020158630950986470: «1966. 250th Death anniversary of Gottfried Leibniz SG1423 30 pfennig».

OLD:
```
<div style="text-align: center;"><a href="https://www.dreamstime.com/stock-photo-leibniz-denkmal-leipzig-monument-to-german-philosopher-gottfried-wilhelm-stands-campus-university-image42213630"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/leibniz-denkmal-leipzig-monument-to-german-philosopher-gottfried-wilhelm-stands-campus-university-42213630.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 11"/></a></div>
```
NEW:
```

```
Evidence: The same Leipzig statue again; repeated picture removed.

OLD:
```
<a href="https://www.dreamstime.com/stock-photo-leibniz-denkmal-leipzig-monument-to-german-philosopher-gottfried-wilhelm-stands-campus-university-image41783249"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/leibniz-denkmal-leipzig-monument-to-german-philosopher-gottfried-wilhelm-stands-campus-university-41783249.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 12"/></a>
```
NEW:
```
<a href="https://www.dreamstime.com/stock-photo-leibniz-denkmal-leipzig-monument-to-german-philosopher-gottfried-wilhelm-stands-campus-university-image41783249"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/leibniz-denkmal-leipzig-monument-to-german-philosopher-gottfried-wilhelm-stands-campus-university-41783249.jpg" alt="Το άγαλμα του Λάιμπνιτς από κοντά και στο βάθρο ανάγλυφη γυναικεία μορφή με καθρέφτη"/></a><div>Λεπτομέρεια από το μνημείο της Λειψίας. Η γυναικεία μορφή στο βάθρο, με τον καθρέφτη και την κουκουβάγια, συμβολίζει τη Φιλοσοφία.</div>
```
Evidence: de.wikipedia raw: «Bei der Philosophie auf der Vorderseite dient der Spiegel als Attribut der Selbsterkenntnis und die Eule als das der Gelehrsamkeit».

OLD:
```
<div style="text-align: center;"><a href="https://www.dreamstime.com/stock-photo-leibniz-denkmal-leipzig-monument-to-german-philosopher-gottfried-wilhelm-stands-campus-university-image43180394"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/leibniz-denkmal-leipzig-monument-to-german-philosopher-gottfried-wilhelm-stands-campus-university-43180394.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 13"/></a></div>
```
NEW:
```

```
Evidence: The same Leipzig statue again; repeated picture removed.

OLD:
```
<div style="text-align: center;"><a href="https://www.dreamstime.com/stock-photo-leibniz-denkmal-leipzig-monument-to-german-philosopher-gottfried-wilhelm-stands-campus-university-black-image52069832"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="https://thumbs.dreamstime.com/b/leibniz-denkmal-leipzig-monument-to-german-philosopher-gottfried-wilhelm-stands-campus-university-black-52069832.jpg" alt="Gottfried Wilhelm Leibniz (1646-1716): Stamps - Monuments - Εικόνα 14"/></a></div>
```
NEW:
```

```
Evidence: The same Leipzig statue again; repeated picture removed.

## 82 — portraits
OLD:
```
 alt="Gottfried Wilhelm von Leibniz - PICTURES"
```
NEW:
```
 alt="Ασπρόμαυρο πορτρέτο του Λάιμπνιτς με μακριά σκούρα περούκα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
 alt="Gottfried Wilhelm von Leibniz - PICTURES - Εικόνα 2"
```
NEW:
```
 alt="Χαρακτικό του Λάιμπνιτς χωρίς περούκα, με σκούφο και ανοιχτό γιακά"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
 alt="Gottfried Wilhelm von Leibniz - PICTURES - Εικόνα 3"
```
NEW:
```
 alt="Χαρακτικό του Λάιμπνιτς με σγουρή περούκα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
 alt="Gottfried Wilhelm von Leibniz - PICTURES - Εικόνα 4"
```
NEW:
```
 alt="Έγχρωμος πίνακας του Λάιμπνιτς με δαντελένιο λαιμοδέτη"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
 alt="Gottfried Wilhelm von Leibniz - PICTURES - Εικόνα 5"
```
NEW:
```
 alt="Έγχρωμος πίνακας του Λάιμπνιτς με καφέ φόρεμα και μαύρη περούκα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
 alt="Gottfried Wilhelm von Leibniz - PICTURES - Εικόνα 6"
```
NEW:
```
 alt="Η αριθμομηχανή του Λάιμπνιτς μέσα σε ξύλινο κουτί με ανοιχτό καπάκι"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
 alt="Gottfried Wilhelm von Leibniz - PICTURES - Εικόνα 7"
```
NEW:
```
 alt="Λευκή προτομή του Λάιμπνιτς με μεγάλη περούκα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
 alt="Gottfried Wilhelm von Leibniz - PICTURES - Εικόνα 8"
```
NEW:
```
 alt="Χαρακτικό του Λάιμπνιτς με το χέρι στον μανδύα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
 alt="Gottfried Wilhelm von Leibniz - PICTURES - Εικόνα 9"
```
NEW:
```
 alt="Μοβ γραμματόσημο Deutsches Reich αξίας 40 με τον Λάιμπνιτς"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
 alt="Gottfried Wilhelm von Leibniz - PICTURES - Εικόνα 10"
```
NEW:
```
 alt="Γερμανικό γραμματόσημο Europa 1980 αξίας 60 με τον Λάιμπνιτς"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
<div style="text-align: center;"><a href="https://el.wikipedia.org/wiki/%CE%93%CE%BA%CF%8C%CF%84%CF%86%CF%81%CE%B9%CE%BD%CF%84_%CE%92%CE%AF%CE%BB%CF%87%CE%B5%CE%BB%CE%BC_%CE%9B%CE%AC%CE%B9%CE%BC%CF%80%CE%BD%CE%B9%CF%84%CF%82">Γκότφριντ Βίλχελμ Λάιμπνιτ</a>ς</div>
```
NEW:
```
<div style="text-align: justify;"><p>Εικόνες του <a href="https://el.wikipedia.org/wiki/%CE%93%CE%BA%CF%8C%CF%84%CF%86%CF%81%CE%B9%CE%BD%CF%84_%CE%92%CE%AF%CE%BB%CF%87%CE%B5%CE%BB%CE%BC_%CE%9B%CE%AC%CE%B9%CE%BC%CF%80%CE%BD%CE%B9%CF%84%CF%82">Γκότφριντ Βίλχελμ Λάιμπνιτς</a> (1646–1716): πίνακες, χαρακτικά, μια προτομή, η αριθμομηχανή του και δύο γραμματόσημα. Ο έγχρωμος πίνακας με τον δαντελένιο λαιμοδέτη είναι του Johann Wentzel (1670–1729).</p></div>
```
Evidence: The last letter of the name was outside the link. Pictures and painter: https://mathshistory.st-andrews.ac.uk/Biographies/Leibniz/pictdisplay/ («leibniz_3.jpg … Painting by Johann Wentzel (1670 - 1729)», «leibniz_calculator_2.jpg Leibniz's calculator»).

OLD:
```
Leibniz's calculator
```
NEW:
```
Η αριθμομηχανή του Λάιμπνιτς, η πρώτη που έκανε και τις τέσσερις πράξεις
```
Evidence: English → Greek. en.wikipedia «Stepped reckoner» raw: «It was the first calculator that could perform all four basic arithmetic operations».

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><em>Πηγή εικόνων: MacTutor History of Mathematics, Πανεπιστήμιο St Andrews. Τα δύο γραμματόσημα είναι του 1926 (40 πφένιχ) και του 1980 (60 πφένιχ).</em></div>
</article>
```
Evidence: Same pictures in the same order at https://mathshistory.st-andrews.ac.uk/Biographies/Leibniz/pictdisplay/ ; values and «1980» are read on the stamps, 1926 as in live post 1020158630950986470.

## 83 — foundations of calculus
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhFaLOip5P9QAlcvoqqipAGc-CcM73S3g5fgd7HYu45i04TRozsc8DSHMuAYeKxlixALEkQW_03SQ1WiuzhGG3s3tBHL-bo4G6BV8tF5AMToFSnNdlIFQaoMbCiJ6m3X5o-wiQp493H1dl7KgFDFHTCywaLr5f2L3k4kHTb3HoS7YNeouns5Z5lVVy2JiQ/s1440/AQOnvESuHJfkSR3NN86KcMt25cGAZrKk7FX_-gq17s6YkLuFKa9ilOpXMoVEHxQXosmFrw6KinpUfcbSusQ3m0qzDSSExflFg-wDu4DC-ZYqGp6Ahs9H7XmCF6OklB6bMx27OB9bLaDRAdWkcsdKoENCl4cfHw.jpeg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" alt="alt=&quot;Isaac Newton και Gottfried Wilhelm Leibniz — η γέννηση του Απειροστικού Λογισμού τον 17ο αιώνα με ιστορικά χειρόγραφα και μαθηματικούς τύπους." border="0" data-original-height="810" data-original-width="1440" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhFaLOip5P9QAlcvoqqipAGc-CcM73S3g5fgd7HYu45i04TRozsc8DSHMuAYeKxlixALEkQW_03SQ1WiuzhGG3s3tBHL-bo4G6BV8tF5AMToFSnNdlIFQaoMbCiJ6m3X5o-wiQp493H1dl7KgFDFHTCywaLr5f2L3k4kHTb3HoS7YNeouns5Z5lVVy2JiQ/s1600/AQOnvESuHJfkSR3NN86KcMt25cGAZrKk7FX_-gq17s6YkLuFKa9ilOpXMoVEHxQXosmFrw6KinpUfcbSusQ3m0qzDSSExflFg-wDu4DC-ZYqGp6Ahs9H7XmCF6OklB6bMx27OB9bLaDRAdWkcsdKoENCl4cfHw.jpeg" /></a></div>
```
NEW:
```
<div style="margin: 18px auto; max-width: 420px; text-align: center;"><svg viewBox="0 0 380 300" role="img" aria-label="Η παραβολή y = x² με μια τέμνουσα και την εφαπτομένη στο σημείο (1, 1)" style="height: auto; max-width: 100%; width: 100%;" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="380" height="300" fill="#ffffff"></rect><line x1="10" y1="250" x2="370" y2="250" stroke="#607d8b" stroke-width="1.5"></line><line x1="80" y1="290" x2="80" y2="10" stroke="#607d8b" stroke-width="1.5"></line><polyline points="14.0,232.0 19.5,234.9 25.0,237.5 30.5,239.9 36.0,242.0 41.5,243.9 47.0,245.5 52.5,246.9 58.0,248.0 63.5,248.9 69.0,249.5 74.5,249.9 80.0,250.0 85.5,249.9 91.0,249.5 96.5,248.9 102.0,248.0 107.5,246.9 113.0,245.5 118.5,243.9 124.0,242.0 129.5,239.9 135.0,237.5 140.5,234.9 146.0,232.0 151.5,228.9 157.0,225.5 162.5,221.9 168.0,218.0 173.5,213.9 179.0,209.5 184.5,204.9 190.0,200.0 195.5,194.9 201.0,189.5 206.5,183.9 212.0,178.0 217.5,171.9 223.0,165.5 228.5,158.9 234.0,152.0 239.5,144.9 245.0,137.5 250.5,129.9 256.0,122.0 261.5,113.9 267.0,105.5 272.5,96.9 278.0,88.0 283.5,78.9 289.0,69.5 294.5,59.9 300.0,50.0 305.5,39.9 311.0,29.5" fill="none" stroke="#1565c0" stroke-width="3"></polyline><line x1="129.5" y1="282.5" x2="322.0" y2="20.0" stroke="#c62828" stroke-width="2" stroke-dasharray="7 5"></line><line x1="102.0" y1="280.0" x2="360.5" y2="45.0" stroke="#2e7d32" stroke-width="2.5"></line><circle cx="190" cy="200" r="5" fill="#263238"></circle><circle cx="300" cy="50" r="5" fill="#263238"></circle><text x="190" y="272" text-anchor="middle" font-size="16" fill="#263238">1</text><text x="300" y="272" text-anchor="middle" font-size="16" fill="#263238">2</text><text x="92" y="24" font-size="16" fill="#263238">y</text><text x="358" y="242" font-size="16" fill="#263238">x</text><text x="376" y="215" text-anchor="end" font-size="15" fill="#2e7d32">εφαπτομένη: κλίση 2</text><text x="118" y="62" font-size="16" fill="#c62828">τέμνουσα: κλίση 3</text><text x="14" y="185" font-size="16" fill="#1565c0">y = x²</text></svg><div>Η παραβολή y = x². Η τέμνουσα από το (1, 1) ως το (2, 4) έχει κλίση 3. Όσο το δεύτερο σημείο πλησιάζει το πρώτο, η κλίση πλησιάζει το 2.</div></div>
```
Evidence: AI-made picture with invented «portraits»: the man on the left has a beard and resembles no portrait of Newton; the handwriting is meaningless. Replaced by an exact drawing: slopes (4−1)/(2−1) = 3 and 2·1 = 2, points of y = x² computed by script.

OLD:
```
επανάστατικές κατακτήσεις
```
NEW:
```
επαναστατικές κατακτήσεις
```
Evidence: Typo.

OLD:
```
Γεννήθηκε στα τέλη του <strong data-end="713" data-start="699">17ου αιώνα</strong>, μέσα
```
NEW:
```
Διαμορφώθηκε στο <strong>δεύτερο μισό του 17ου αιώνα</strong>, μέσα
```
Evidence: en.wikipedia «Leibniz–Newton calculus controversy» raw: Newton «in 1666 at the age of 23»; «Gottfried Wilhelm Leibniz raw»: «He began working on calculus in 1674; the earliest evidence of its use in his surviving notebooks is 1675».

OLD:
```
</a></strong> στη Γερμανία.
```
NEW:
```
</a></strong>, που ανέπτυξε τις ιδέες του όσο ζούσε στο Παρίσι (1672–1676).
```
Evidence: en.wikipedia Leibniz raw: «Thus Leibniz went to Paris in 1672 … including discovering his version of the differential and integral calculus»; «He left Paris in October 1676».

OLD:
```
«ποιος το ανακάλυψε πρώτος»
```
NEW:
```
«ποιος τον ανακάλυψε πρώτος»
```
Evidence: Gender (ο λογισμός).

OLD:
```
Αν αυξήσουμε το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>x</mi></mrow><annotation encoding="application/x-tex">x</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">x</span></span></span></span> κατά ένα μικρό ποσό <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">Δ</mi><mi>x</mi></mrow><annotation encoding="application/x-tex">\Delta x</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord">Δ</span><span class="mord mathnormal">x</span></span></span></span>, τότε το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>y</mi></mrow><annotation encoding="application/x-tex">y</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">y</span></span></span></span> μεταβάλλεται κατά:
```
NEW:
```
Αν αυξήσουμε το $x$ κατά ένα μικρό ποσό $\Delta x$, τότε το $y$ μεταβάλλεται κατά:
```
Evidence: The formula was displayed twice (MathML and its hidden copy); seen on the live page, e.g. «xx», «ΔxΔx», «yy».

OLD:
```
Αν αφήσουμε το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">Δ</mi><mi>x</mi></mrow><annotation encoding="application/x-tex">\Delta x</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord">Δ</span><span class="mord mathnormal">x</span></span></span></span> να «τείνει στο μηδέν»
```
NEW:
```
Αν αφήσουμε το $\Delta x$ να «τείνει στο μηδέν»
```
Evidence: The formula was displayed twice (MathML and its hidden copy); seen on the live page, e.g. «xx», «ΔxΔx», «yy».

OLD:
```
“ροής” (fluent)</strong> και του <strong data-end="1963" data-start="1934">“ροϊκού ρυθμού” (fluxion)</strong>.<br data-end="1967" data-start="1964" />
Η ροή ήταν η μεταβαλλόμενη ποσότητα, ενώ η ροϊκή της παράγωγος ήταν η ταχύτητα με την οποία μεταβάλλεται.
```
NEW:
```
“ρέουσας ποσότητας” (fluent)</strong> και του <strong>“ρυθμού ροής” (fluxion)</strong>.<br />
Ρέουσα ήταν η μεταβαλλόμενη ποσότητα, ενώ η fluxion ήταν η ταχύτητα με την οποία μεταβάλλεται, δηλαδή αυτό που σήμερα λέμε παράγωγο.
```
Evidence: en.wikipedia «Fluxion» raw: «A fluxion is the instantaneous rate of change, or gradient, of a fluent (a time-varying quantity…)». https://parabola.unsw.edu.au/sites/default/files/2024-03/vol41_no1_1.pdf (M. A. B. Deakin, Parabola 41(1), 2005): «the word 'fluxion' carries the meaning of today's term 'derivative'».

OLD:
```
(infinitesimals).<br
```
NEW:
```
(infinitesimals), με το βιβλίο του <em>The Analyst</em> (1734).<br
```
Evidence: en.wikipedia «The Analyst» raw: «It was first published in 1734».

OLD:
```
εισήγαγε την <strong data-end="3339" data-start="3311">έννοια του ορίου (limit)</strong> και όρισε με αυστηρό τρόπο την παράγωγο:
```
NEW:
```
έβαλε στη βάση του λογισμού την <strong>έννοια του ορίου (limit)</strong> και όρισε με αυτήν την παράγωγο:
```
Evidence: The idea of a limit is older. https://parabola.unsw.edu.au/sites/default/files/2024-03/vol41_no1_1.pdf (M. A. B. Deakin, Parabola 41(1), 2005): «there were many contributors. One, however, is outstanding. He is Augustin Louis Cauchy … it is this definition of the derivative that is now taught».

OLD:
```
Η νέα θεμελίωση ήταν απολύτως συνεπής και άνοιξε τον δρόμο
```
NEW:
```
Η νέα θεμελίωση απέφευγε τις αντιφάσεις και, με το έργο και άλλων μαθηματικών του 19ου αιώνα, άνοιξε τον δρόμο
```
Evidence: https://parabola.unsw.edu.au/sites/default/files/2024-03/vol41_no1_1.pdf (M. A. B. Deakin, Parabola 41(1), 2005): «It is this account that enabled Cauchy and later mathematicians to avoid falling into self-contradiction».

OLD:
```
όχι με την καμπύλη.<br data-end="3956" data-start="3953" />
Ο λογισμός έγινε γνωστός πλέον ως <strong data-end="4039" data-start="3990">“Διαφορικός Λογισμός” (Differential Calculus)</strong>.
```
NEW:
```
όχι με την καμπύλη.
```
Evidence: The sentence that calculus was only then named «differential» is unsupported in this form: en.wikipedia «Differential (mathematics)» raw: «it was Gottfried Leibniz who coined the term differentials … still used today».

OLD:
```
Έτσι γεννήθηκαν τα <strong
```
NEW:
```
Έτσι απέκτησαν νέα σημασία τα <strong
```
Evidence: Same source: the term «differentials» is due to Leibniz; here only its later meaning (finite quantities of the tangent, Deakin p. 4–5) is meant.

OLD:
```
Η Αναγέννηση των Απειροστά: Robinson
```
NEW:
```
Η Αναγέννηση των Απειροστών: Robinson
```
Evidence: Grammar.

OLD:
```
είχε απορρίψει ως “φανταστική” βρήκε
```
NEW:
```
είχε απορρίψει βρήκε
```
Evidence: The word «φανταστική» in quotation marks is not in Berkeley's text quoted by Deakin or in en.wikipedia «The Analyst».

OLD:
```
μετά από δύο αιώνες!
```
NEW:
```
μετά από περισσότερους από δύο αιώνες!
```
Evidence: 1961 − 1734 = 227.

OLD:
```
Michael A. B. Deakin, <em data-end="5515" data-start="5462">History of Mathematics: The Foundations of Calculus</em>
```
NEW:
```
Michael A. B. Deakin, <a href="https://parabola.unsw.edu.au/sites/default/files/2024-03/vol41_no1_1.pdf"><em>History of Mathematics: The Foundations of Calculus</em></a>, Parabola, τόμος 41, τεύχος 1 (2005). Το άρθρο ακολουθεί κυρίως αυτή την πηγή.
```
Evidence: https://parabola.unsw.edu.au/sites/default/files/2024-03/vol41_no1_1.pdf (M. A. B. Deakin, Parabola 41(1), 2005); same title, same order of ideas and examples (y = x², fluent/fluxion, Berkeley, Cauchy, differentials, Robinson).

OLD:
```
 (1961)
```
NEW:
```
 (άρθρο 1961, βιβλίο 1966)
```
Evidence: en.wikipedia «Nonstandard analysis» raw: «Abraham Robinson's book Non-standard Analysis was published in 1966. Some of the topics … were already present in his 1961 article by the same title».

OLD:
```
L. A. Steen, <em data-end="5663" data-start="5632">Infinitesimals in Mathematics</em>, Scientific American (1971)
```
NEW:
```
L. A. Steen, <em>New Models of the Real-Number Line</em>, Scientific American (Αύγουστος 1971)
```
Evidence: https://www.scientificamerican.com/author/lynn-arthur-steen/ : «New Models of the Real-Number Line», August 1, 1971.

OLD:
```
American Mathematical Monthly, “Selected Papers in Calculus”
```
NEW:
```
<em>Selected Papers on Calculus</em>, επιμ. T. M. Apostol κ.ά., Mathematical Association of America (1969)
```
Evidence: Mathematical Gazette, https://cambridge.org/core/journals/mathematical-gazette/ : «Selected papers on Calculus. Edited by T.M. Apostol etc. Pp xv, 397. 1969. (Mathematical Association of America)».

## 84 — what is calculus
OLD:
```
 alt="▪ Tι είναι ο απειροστικός λογισμός;"
```
NEW:
```
 alt="Οι λέξεις ΑΠΕΙΡΟΣΤΙΚΟΣ ΛΟΓΙΣΜΟΣ πάνω σε χρωματιστά τετράγωνα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
Eίναι τα μαθηματικά
```
NEW:
```
Είναι τα μαθηματικά
```
Evidence: Latin capital letter inside a Greek word.

OLD:
```
O απειροστικός λογισμός αναπτύχθηκε
```
NEW:
```
Ο απειροστικός λογισμός αναπτύχθηκε
```
Evidence: Latin capital letter inside a Greek word.

OLD:
```
O διαφορικός
```
NEW:
```
Ο διαφορικός
```
Evidence: Latin capital letter inside a Greek word.

OLD:
```
Aυτό οδήγησε
```
NEW:
```
Αυτό οδήγησε
```
Evidence: Latin capital letter inside a Greek word.

OLD:
```
O ολοκληρωτικός
```
NEW:
```
Ο ολοκληρωτικός
```
Evidence: Latin capital letter inside a Greek word.

OLD:
```
Aυτό επέτρεψε
```
NEW:
```
Αυτό επέτρεψε
```
Evidence: Latin capital letter inside a Greek word.

OLD:
```
Eλπίζουμε
```
NEW:
```
Ελπίζουμε
```
Evidence: Latin capital letter inside a Greek word.

OLD:
```
πάνω τουØ ακόμη
```
NEW:
```
πάνω του· ακόμη
```
Evidence: Wrong character for the Greek semicolon.

OLD:
```
στην αρχή</div>
<div style="text-align: justify;">
της εξέλιξης
```
NEW:
```
στην αρχή της εξέλιξης
```
Evidence: The sentence was cut into two blocks.

OLD:
```
της οποίας ο</div>
<div style="text-align: justify;">
ρυθμός μεταβολής
```
NEW:
```
της οποίας ο ρυθμός μεταβολής
```
Evidence: The sentence was cut into two blocks.

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><em>Πηγή: R. L. Finney, M. D. Weir, F. R. Giordano, «Thomas, Απειροστικός Λογισμός», από το κείμενο «Προς τον φοιτητή». Απόδοση στα ελληνικά: Μανώλης Αντωνογιαννάκης, Πανεπιστημιακές Εκδόσεις Κρήτης.</em></div>
</article>
```
Evidence: The text is «Προς τον φοιτητή» in the Greek edition, https://eclass.uoa.gr/modules/document/file.php/PHS391/ (Finley_ΑΠΕΙΡΟΣΤΙΚΟΣ ΛΟΓΙΣΜΟΣ_ΠΕΚ.pdf): «Tι είναι ο απειροστικός λογισμός; Eίναι τα μαθηματικά της κίνησης και της μεταβολής…», word for word; «Aπόδοση στα ελληνικά – Επιστημονική επιμέλεια Mανώλης Aντωνογιαννάκης»; first edition in two volumes May 2004.

## 86 — rotated cubic
OLD:
```
 alt="Περιστροφή γραφήματος (για τους φίλους του απειροστικού λογισμού)"
```
NEW:
```
 alt="Επιγραφή I love Calculus με κόκκινη καρδιά"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
Περιστρέφουμε κατά $45°$ γύρω από κάποιο οημείο το γράφημα της&nbsp;
```
NEW:
```
Περιστρέφουμε κατά $45°$, αντίθετα από τη φορά των δεικτών του ρολογιού, γύρω από κάποιο σημείο το γράφημα της&nbsp;
```
Evidence: Typo (οημείο). The sense of rotation must be said, because the answer depends on it: |α| ≤ 3√6 for +45°, |α| ≤ 2√15 for −45° (un3D_calc.py).

OLD:
```
$y = χ^3 + αχ^2 + 19χ + 97$
```
NEW:
```
$y = x^3 + \alpha x^2 + 19x + 97$
```
Evidence: Greek letters χ, α typed inside the formula.

OLD:
```
$y = f(χ)$
```
NEW:
```
$y = f(x)$
```
Evidence: Greek letter χ inside the formula.

OLD:
```
τιμή τού $χ$
```
NEW:
```
τιμή του $x$
```
Evidence: Greek letter χ inside the formula.

OLD:
```
Βρεiτε όλη τα $α$
```
NEW:
```
Βρείτε όλα τα $\alpha$
```
Evidence: Typos, Latin i in a Greek word.

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><details><summary>Απάντηση</summary>
<p>Για $|\alpha|\le 3\sqrt6$.</p>
<p>Το νέο γράφημα παριστά συνάρτηση όταν κάθε κατακόρυφη ευθεία το τέμνει σε ένα μόνο σημείο. Πριν από την περιστροφή, οι ευθείες αυτές ήταν οι $y=x+b$. Πρέπει λοιπόν η εξίσωση $$x^3+\alpha x^2+18x+97=b$$ να έχει μία μόνο λύση για κάθε $b$.</p>
<p>Το πρώτο μέλος είναι πολυώνυμο τρίτου βαθμού και παίρνει κάθε πραγματική τιμή. Παίρνει την καθεμία μία φορά ακριβώς όταν είναι γνησίως αύξον, δηλαδή όταν $3x^2+2\alpha x+18\ge 0$ για κάθε $x$. Αυτό σημαίνει $4\alpha^2-216\le 0$, άρα $\alpha^2\le 54$.</p>
<p>Αν η περιστροφή γίνει κατά τη φορά των δεικτών, οι ευθείες είναι οι $y=-x+b$ και με τον ίδιο τρόπο προκύπτει $\alpha^2\le 60$, δηλαδή $|\alpha|\le 2\sqrt{15}$.</p>
</details></div>
</article>
```
Evidence: python (un3D_calc.py): discriminant of the derivative 4(a² − 54) for slope 1 and 4(a² − 60) for slope −1; (−3√6 ≤ a ≤ 3√6), (−2√15 ≤ a ≤ 2√15); for a = 7.35 the derivative has two real roots, for a = 7.3 none.

## 88 — satellite dish
OLD:
```
 alt="Δορυφορικό πιάτο"
```
NEW:
```
 alt="Λευκό δορυφορικό πιάτο με βραχίονα ακουμπισμένο στο πάτωμα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
είναι $80$cm.
```
NEW:
```
είναι $80$ cm; (Τα $x$ και $y$ μετριούνται σε cm.)
```
Evidence: Question mark missing; the unit of x and y must be given, otherwise the volume is not determined.

OLD:
```
($1cm^3 = 1ml$)
```
NEW:
```
($1\text{ cm}^3 = 1\text{ ml}$)
```
Evidence: Units in upright letters.

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><details><summary>Απάντηση</summary>
<p>Περίπου $40$ λίτρα.</p>
<p>Στο χείλος η ακτίνα είναι $40$ cm. Από $10\sqrt{x}=40$ βρίσκουμε $x=16$, άρα το πιάτο έχει βάθος $16$ cm. Ο όγκος του στερεού εκ περιστροφής είναι $$\begin{aligned}V&amp;=\pi\int_0^{16}\left(10\sqrt{x}\right)^2dx\\&amp;=100\pi\int_0^{16}x\,dx\\&amp;=12800\pi\approx 40212\text{ cm}^3.\end{aligned}$$ Αυτά είναι περίπου $40{,}2$ λίτρα.</p>
</details></div>
</article>
```
Evidence: python (un3D_calc.py): V = 12800π = 40212.3859660, x at y = 40: 16.

## 89 — rotation by 90 degrees
OLD:
```
 alt="Περιστροφή 90° στο επίπεδο συντεταγμένων & οι κλίσεις των κάθετων ευθειών"
```
NEW:
```
 alt="Κινούμενη εικόνα: ορθογώνιο τρίγωνο με κορυφή (3, 4) στρέφεται 90° γύρω από την αρχή και η κορυφή πηγαίνει στο (−4, 3)"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
@TimBrzezinski</div>
```
NEW:
```
@TimBrzezinski</div>
<div style="text-align: justify;"><p>Στην κινούμενη εικόνα ένα ορθογώνιο τρίγωνο στρέφεται κατά $90^\circ$ γύρω από την αρχή των αξόνων, αντίθετα από τους δείκτες του ρολογιού. Η κορυφή $(3,4)$ πηγαίνει στο $(-4,3)$. Γενικά $$(a,b)\to(-b,a).$$</p>
<p>Η ευθεία από την αρχή ως το $(3,4)$ έχει κλίση $\dfrac43$. Η ευθεία ως το $(-4,3)$ έχει κλίση $-\dfrac34$. Οι δύο ευθείες είναι κάθετες και το γινόμενο των κλίσεων είναι $\dfrac43\cdot\left(-\dfrac34\right)=-1$.</p>
<p>Το ίδιο ισχύει για κάθε $a,b\neq0$, αφού $\dfrac{b}{a}\cdot\dfrac{a}{-b}=-1$. Αυτό λέει και η φράση της εικόνας «Slopes of ⊥ lines are opposite reciprocals»: οι κλίσεις κάθετων ευθειών είναι αντίθετες και αντίστροφες. Εξαιρούνται οι οριζόντιες και οι κατακόρυφες ευθείες, γιατί οι κατακόρυφες δεν έχουν κλίση.</p>
<p>Η δραστηριότητα υπάρχει στο GeoGebra: <a href="https://www.geogebra.org/m/kbjdfg9r">geogebra.org/m/kbjdfg9r</a>.</p></div>
```
Evidence: The post had no text. Frames of the GIF (724) viewed: (3,4), (−4,3), «90°», «Slopes of ⊥ lines are opposite reciprocals!», «tinyurl.com/Rot90ggb», which redirects (curl 200) to https://www.geogebra.org/m/kbjdfg9r . python: 4/3 · (−3/4) = −1.

## 90 — conformal maps
OLD:
```
<!--MathJax-->
<script>
window.MathJax = {
  tex: {
    inlineMath: [['\\(', '\\)']],
    displayMath: [['\\[', '\\]']]
  }
};
</script>

```
NEW:
```

```
Evidence: <script> with a MathJax setting: leftover, the theme already renders \( \).

OLD:
```
το πλέγμα μετασχηματίζεται σε σχήμα «δακρύου» με ακτινικές γραμμές

```
NEW:
```
οι ευθείες του πλέγματος γίνονται παραβολές και το τετράγωνο παίρνει σχήμα «φακού»

```
Evidence: python (un3D_calc.py, un3D_90.png): the picture is reproduced exactly with the square −1 ≤ x, y ≤ 1. z² = x² − y² + 2xyi: x = c gives u = c² − v²/(4c²), y = c gives u = v²/(4c²) − c² (parabolas); no radial lines and no drop.

OLD:
```
γίνονται κύκλοι, και οι

```
NEW:
```
γίνονται τόξα κύκλων, και οι

```
Evidence: |e^z| = e^x: x = c, −1 ≤ y ≤ 1 gives an arc of 2 radians, not a whole circle.

OLD:
```
οριζόντιες γίνονται ακτίνες
```
NEW:
```
οριζόντιες γίνονται τμήματα ακτίνων
```
Evidence: The image stays between the radii e^(−1) and e.

OLD:
```
(τομέας κύκλου)
```
NEW:
```
(τομέας δακτυλίου)
```
Evidence: Radii from e^(−1) = 0.37 to e = 2.72: sector of a ring, as in the picture.

OLD:
```
το αποτέλεσμα είναι ένα
σχήμα με δύο πυκνούς λοβούς, έναν γύρω από κάθε πόλο.
```
NEW:
```
οι πόλοι βρίσκονται
έξω από το τετράγωνο. Οι δύο πλευρές που είναι κοντά στους πόλους απλώνονται σε δύο άνισους λοβούς.
```
Evidence: The poles −1.3 and 1.6 lie outside the square −1 ≤ x, y ≤ 1; near a pole the values become large, so the lines spread there. The dense places of the picture are the two points above and below, near the critical points 0.15 ± 1.45i (un3D_calc.py), not «around each pole».

OLD:
```
(εκτός από τα κρίσιμα σημεία, όπως
```
NEW:
```
(εκτός από τα κρίσιμα σημεία, όπου η παράγωγος μηδενίζεται, όπως
```
Evidence: Definition added: a conformal map needs f′(z) ≠ 0.

OLD:
```
<strong>δυναμική ροή</strong> γύρω
```
NEW:
```
<strong>ιδανική, αστρόβιλη ροή</strong> (potential flow) σε δύο διαστάσεις γύρω
```
Evidence: «Δυναμική ροή» is a wrong rendering of «potential flow»; en.wikipedia «Conformal map» raw: harmonic functions stay harmonic under a conformal map, so potentials can be transformed; this holds in the plane.

OLD:
```
Η πιο διάσημη τέτοια

```
NEW:
```
Μια γνωστή τέτοια

```
Evidence: Unsupported superlative.

OLD:
```
διατηρώντας παράλληλα τις μαθηματικές ιδιότητες της ροής γύρω του.
```
NEW:
```
ώστε από τη γνωστή ροή γύρω από τον κύκλο να βρίσκουμε τη ροή γύρω από την αεροτομή.
```
Evidence: Vague and too strong (speeds change); what the method gives is said instead.

OLD:
```
 ακόμη κι όταν το συνολικό σχήμα αλλάζει δραματικά
```
NEW:
```
 ακόμη κι όταν το συνολικό σχήμα αλλάζει πολύ
```
Evidence: Wording.

OLD:
```
 alt="Σύμμορφες Απεικονίσεις -- Πώς οι Μιγαδικές Συναρτήσεις Λυγίζουν το Επίπεδο"
```
NEW:
```
 alt="Πέντε εικόνες ενός τετράγωνου πλέγματος σε μαύρο φόντο: f(z) = z, z², e^z, 1/(z+1.3) + 1/(z−1.6) και z³"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

## 91 — Riemannian geometry
OLD:
```
Το άθροισμα των γωνιών ενός τριγώνου μπορεί να είναι πάνω από 180 μοίρες!
```
NEW:
```
Το άθροισμα των γωνιών ενός τριγώνου είναι πάντα πάνω από 180 μοίρες!
```
Evidence: On a sphere the angle sum is always greater than 180° (en.wikipedia «Elliptic geometry» raw).

OLD:
```
Αυτή η «ελλειπτική» γεωμετρία που εισήγαγε ο Ρίμαν έγινε το κλειδί για τη θεωρία της Γενικής Σχετικότητας του Αϊνστάιν. Με λίγα λόγια, μας βοήθησε να καταλάβουμε ότι το σύμπαν μας δεν είναι επίπεδο, αλλά καμπυλώνεται από τη βαρύτητα! 
```
NEW:
```
Η γεωμετρία της σφαίρας είναι το πιο απλό παράδειγμα. Ο Ρίμαν όμως μελέτησε χώρους με οσεσδήποτε διαστάσεις, όπου η καμπυλότητα μπορεί να αλλάζει από σημείο σε σημείο. Αυτή η γενική γεωμετρία έγινε το κλειδί για τη θεωρία της Γενικής Σχετικότητας του Αϊνστάιν: η μάζα και η ενέργεια καμπυλώνουν τον χωρόχρονο και αυτό το αντιλαμβανόμαστε ως βαρύτητα. 
```
Evidence: Elliptic geometry has constant positive curvature; general relativity uses the general (variable curvature) geometry. en.wikipedia «Riemannian geometry» raw: «Bernhard Riemann's … inaugural lecture «Über die Hypothesen» … It enabled the formulation of Einstein's general theory of relativity»; en.wikipedia «Shape of the universe» raw: «the observable universe is spatially flat to within a 0.4% margin of error», so «το σύμπαν δεν είναι επίπεδο» is wrong as a general statement.

OLD:
```
Σκέψου ένα τρίγωνο πάνω σε μια μπάλα: οι γωνίες του ξεπερνούν τις 180 μοίρες.
```
NEW:
```
Σκέψου ένα τρίγωνο πάνω σε μια μπάλα, με μία κορυφή στον πόλο και δύο κορυφές στον ισημερινό που απέχουν 90 μοίρες. Έχει τρεις ορθές γωνίες, άρα άθροισμα 270 μοίρες.
```
Evidence: 90° + 90° + 90° = 270°; en.wikipedia «Shape of the universe» raw: «A triangle drawn from the equator to a pole will have at least two angles equal 90°».

OLD:
```
Είναι ο χώρος γύρω μας επίπεδος ή καμπύλος;
```
NEW:
```
Είναι ο χώρος γύρω μας επίπεδος ή καμπύλος; (Οι μετρήσεις δείχνουν ότι σε πολύ μεγάλη κλίμακα το παρατηρήσιμο σύμπαν είναι σχεδόν επίπεδο, με ακρίβεια περίπου 0,4%.)
```
Evidence: en.wikipedia «Shape of the universe» raw: «Observational evidence (WMAP, BOOMERanG, and Planck, for example) indicates that the observable universe is spatially flat to within a 0.4% margin of error».

OLD:
```
 alt="Τι είναι η Γεωμετρία του Ρίμαν στην πιο απλή της μορφή;"
```
NEW:
```
 alt="Φωτεινή γαλάζια σφαίρα ανάμεσα σε μπλε πυραμίδες, καλλιτεχνική εικόνα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
<img style="font-style: inherit;font-variant-caps: inherit;font-variant-ligatures: inherit;font-weight: inherit;text-align: inherit;vertical-align: -20%;white-space: inherit;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,460px);" alt="🎯" class="r-4qtqp9 r-dflpy8 r-k4bwe5 r-1kpi4qh r-pp5qcn r-h9hxbl" draggable="false" src="https://abs-0.twimg.com/emoji/v2/svg/1f3af.svg" title="Direct hit" />
```
NEW:
```

```
Evidence: Emoji picture from twimg.com: the theme enlarges it to the full width of the page (seen in Chromium, 390 px).

OLD:
```
<img style="vertical-align: -20%;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,460px);" alt="📍" class="r-4qtqp9 r-dflpy8 r-k4bwe5 r-1kpi4qh r-pp5qcn r-h9hxbl" draggable="false" src="https://abs-0.twimg.com/emoji/v2/svg/1f4cd.svg" title="Round pushpin" />
```
NEW:
```

```
Evidence: Emoji picture from twimg.com: the theme enlarges it to the full width of the page (seen in Chromium, 390 px).

OLD:
```
<img style="vertical-align: -20%;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,460px);" alt="🌍" class="r-4qtqp9 r-dflpy8 r-k4bwe5 r-1kpi4qh r-pp5qcn r-h9hxbl" draggable="false" src="https://abs-0.twimg.com/emoji/v2/svg/1f30d.svg" title="Earth globe europe-africa" />
```
NEW:
```

```
Evidence: Emoji picture from twimg.com: the theme enlarges it to the full width of the page (seen in Chromium, 390 px).

OLD:
```
<img style="vertical-align: -20%;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,460px);" alt="🔍" class="r-4qtqp9 r-dflpy8 r-k4bwe5 r-1kpi4qh r-pp5qcn r-h9hxbl" draggable="false" src="https://abs-0.twimg.com/emoji/v2/svg/1f50d.svg" title="Left-pointing magnifying glass" />
```
NEW:
```

```
Evidence: Emoji picture from twimg.com: the theme enlarges it to the full width of the page (seen in Chromium, 390 px).

OLD:
```
<img style="vertical-align: -20%;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,460px);" alt="💡" class="r-4qtqp9 r-dflpy8 r-k4bwe5 r-1kpi4qh r-pp5qcn r-h9hxbl" draggable="false" src="https://abs-0.twimg.com/emoji/v2/svg/1f4a1.svg" title="Electric light bulb" />
```
NEW:
```

```
Evidence: Emoji picture from twimg.com: the theme enlarges it to the full width of the page (seen in Chromium, 390 px).

OLD:
```
<img style="vertical-align: -20%;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,460px);" alt="🚀" class="r-4qtqp9 r-dflpy8 r-k4bwe5 r-1kpi4qh r-pp5qcn r-h9hxbl" draggable="false" src="https://abs-0.twimg.com/emoji/v2/svg/1f680.svg" title="Rocket" />
```
NEW:
```

```
Evidence: Emoji picture from twimg.com: the theme enlarges it to the full width of the page (seen in Chromium, 390 px).

OLD:
```
<img style="vertical-align: -20%;display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,460px);" alt="📌" class="r-4qtqp9 r-dflpy8 r-k4bwe5 r-1kpi4qh r-pp5qcn r-h9hxbl" draggable="false" src="https://abs-0.twimg.com/emoji/v2/svg/1f4cc.svg" title="Pushpin" />
```
NEW:
```

```
Evidence: Emoji picture from twimg.com: the theme enlarges it to the full width of the page (seen in Chromium, 390 px).

## 92 — overhanging house
OLD:
```
Αυτό το σπίτι είναι ένα συναρπαστικό μείγμα μηχανικής εφευρετικότητας και αρχιτεκτονικής τόλμης, που ξεπερνά τα όρια της φυσικής με τρόπους που θα προκαλούσαν ενδιαφέρον ακόμη και στον Αϊνστάιν.
```
NEW:
```
Κάθε όροφος αυτού του σπιτιού προεξέχει περισσότερο από τον κάτω όροφο. Γιατί δεν πέφτει;
```
Evidence: The sentence «ξεπερνά τα όρια της φυσικής» is not true and the old title (NASA, Αϊνστάιν, Άγιο Πνεύμα) has no relation to the picture. The picture was viewed.

OLD:
```
 alt="Φυσική - Μαθηματικά - Μηχανική - Χρόνος - Χώρος, NASA, Αϊνστάιν και Άγιο Πνεύμα !"
```
NEW:
```
 alt="Στενό σπίτι σε απότομο δρόμο, που οι πάνω όροφοί του προεξέχουν πολύ από το ισόγειο"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><p>Ένα σώμα που στηρίζεται στο έδαφος δεν ανατρέπεται όσο η κατακόρυφη από το κέντρο βάρους του περνά μέσα από τη βάση στήριξης. Όταν ο πάνω όροφος προεξέχει, το κοινό κέντρο βάρους μετακινείται προς τα έξω.</p>
<p>Ένα απλό παράδειγμα: δύο ίδια κουτιά πλάτους 4 μέτρων, το ένα πάνω στο άλλο, με το πάνω μετατοπισμένο κατά 1 μέτρο. Το κέντρο βάρους και των δύο μαζί μετατοπίζεται κατά μισό μέτρο. Πέφτει λοιπόν μέσα στη βάση, γιατί από το κέντρο της ως την άκρη είναι 2 μέτρα.</p>
<p>Σε ένα κτίριο δεν αρκεί αυτό. Οι δοκοί που προεξέχουν (πρόβολοι) πρέπει να αντέχουν το βάρος, και η φωτογραφία δεν δείχνει αν η κατασκευή είναι ασφαλής.</p></div>
</article>
```
Evidence: Elementary statics; arithmetic: (0 + 1)/2 = 0.5 m < 4/2 = 2 m; top box alone: 1 m < 2 m.

## 94 — Dirac belt trick
OLD:
```

    Κινήσεις και σχήματα που επεξηγούν το λεγόμενο <em>Κόλπο της Ζώνης του Ντιράκ</em> (Dirac Belt Trick).
```
NEW:
```

    Στην κινούμενη εικόνα το άκρο της ζώνης στρέφεται πρώτα κατά 720° («First, give the belt two full twists»). Ύστερα η ζώνη ξετυλίγεται χωρίς να περιστραφούν τα άκρα της («Next, remove the kink without moving the ends»).
```
Evidence: All 156 frames checked: «First, give the belt two full twists.», angle 0 → 720 deg, «Next, remove the kink without moving the ends.»

OLD:
```
μπορεί να επιστρέψει στην αρχική της κατάσταση χωρίς να στρίψει πραγματικά το άκρο της.
```
NEW:
```
μπορεί να επιστρέψει στην αρχική της κατάσταση χωρίς να περιστρέψουμε πάλι το άκρο της: αρκεί να περάσουμε τη ζώνη γύρω από αυτό. Με μία μόνο περιστροφή (360°) αυτό δεν γίνεται.
```
Evidence: en.wikipedia «Plate trick» raw: after 360° «no maneuvering of the buckle that keeps it horizontal and pointed in the same direction can undo the twist»; a second 360° turn makes it possible.

OLD:
```
μια περιστροφή κατά 360° δεν είναι το ίδιο με καμία περιστροφή, αλλά μια περιστροφή κατά 720° είναι.
```
NEW:
```
η συνεχής διαδρομή μιας περιστροφής κατά 360° δεν μπορεί να παραμορφωθεί συνεχώς στην ακινησία, ενώ η διαδρομή κατά 720° μπορεί.
```
Evidence: As a position, 360° is the same as no rotation; the difference is in the path. en.wikipedia «Plate trick» raw: «a path in rotation space (SO(3)) that produces a 360 degree rotation is not homotopic to a null rotation, but a path that produces a double rotation (720°) is null-homotopic».

OLD:
```
<meta content="Μια εντυπωσιακή απεικόνιση του λεγόμενου Κόλπου της Ζώνης του Ντιράκ (Dirac Belt Trick), που δείχνει πώς οι περιστροφές 720° συνδέονται με τα spinors και τη γεωμετρία του χώρου." name="description"></meta>
```
NEW:
```

```
Evidence: SEO leftover (meta tags inside the post).

OLD:
```
<meta content="Το Κόλπο της Ζώνης του Ντιράκ – Dirac Belt Trick: Μαθηματική και Φυσική Επεξήγηση" name="title"></meta>
```
NEW:
```

```
Evidence: SEO leftover (meta tags inside the post).

## 95 — How round is your circle
OLD:
```
Εκεί που συναντώνται η Μηχανική και τα Μαθηματικά.&nbsp;
```
NEW:
```
Το βίντεο «How round is your circle?!» είναι του μαθηματικού Chris Sangwin (YouTube, στα αγγλικά). Συνοδεύει το βιβλίο των John Bryant και Chris Sangwin <em>How Round Is Your Circle? Where Engineering and Mathematics Meet</em> (Princeton University Press, 2008).
```
Evidence: oEmbed: «How round is your circle?!  www.howround.com», author Chris Sangwin; en.wikipedia «How Round Is Your Circle?» and https://press.princeton.edu/node/61766 (WebSearch): John Bryant and Chris Sangwin, Princeton University Press, 2008.

OLD:
```
http://www.youtube.com/embed/270qEZKXAfQ
```
NEW:
```
https://www.youtube.com/embed/270qEZKXAfQ
```
Evidence: http frame is blocked on an https page.

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><p>Πώς ελέγχουμε αν ένας δίσκος είναι πραγματικά κυκλικός; Δεν αρκεί να μετρήσουμε το πλάτος του σε όλες τις διευθύνσεις. Υπάρχουν σχήματα που δεν είναι κύκλοι και έχουν παντού το ίδιο πλάτος.</p>
<p>Το πιο γνωστό είναι το τρίγωνο Reuleaux. Σχεδιάζουμε ισόπλευρο τρίγωνο πλευράς $d$ και από κάθε κορυφή ένα τόξο ακτίνας $d$ που ενώνει τις άλλες δύο. Το σχήμα έχει πλάτος $d$ σε κάθε διεύθυνση και περίμετρο $3\cdot\dfrac{\pi}{3}d=\pi d$, όση και ο κύκλος διαμέτρου $d$. Έχει όμως μικρότερο εμβαδόν.</p></div>
</article>
```
Evidence: sympy: 3·(π/3)·d = πd; area of the Reuleaux triangle (π − √3)/2 · d² = 0.7048 d² < π/4 · d² = 0.7854 d². Constant width: https://webhomes.maths.ed.ac.uk/~csangwin/howroundcom/roundness/index.html (page «roundness» of the book).

## 98 — 0 < 1
OLD:
```
<div dir="ltr" style="text-align: left;" trbidi="on">
```
NEW:
```
<div style="text-align: justify;"><p>Το $0\lt 1$ φαίνεται αυτονόητο. Μπορεί όμως να αποδειχθεί από τα αξιώματα των πραγματικών αριθμών. Το μονοσέλιδο PDF (στα αγγλικά, από το μάθημα Math 431 του Πανεπιστημίου Duke, άνοιξη 2015) δίνει μια τέτοια απόδειξη. Τη μεταφέρουμε στα ελληνικά.</p>
<p><strong>Λήμμα.</strong> Για κάθε πραγματικό αριθμό $x$ ισχύει $x^2\ge 0$.</p>
<p>Αν $x\ge 0$, τότε $x^2=x\cdot x\ge 0\cdot 0=0$. Αν $x\lt 0$, τότε $-x\ge 0$, οπότε $x^2=(-x)(-x)\ge 0\cdot 0=0$.</p>
<p><strong>Πρόταση.</strong> Ισχύει $0\lt 1$.</p>
<p>Από το λήμμα, $1=1\cdot 1=1^2\ge 0$. Μένει να δείξουμε ότι $0\neq 1$. Έστω ότι $0=1$. Παίρνουμε έναν αριθμό $x\neq 0$. Τότε $x=x\cdot 1=x\cdot 0=0$, άτοπο. Άρα $0\neq 1$ και επομένως $0\lt 1$.</p></div>
<div dir="ltr" style="text-align: left;" trbidi="on">
```
Evidence: The PDF was downloaded and read (1 page): «Duke Math 431, Spring 2015, Proof that zero is less than one»; lemma x² ≥ 0 by two cases, then 1 = 1·1 ≥ 0 and 0 ≠ 1 by contradiction. Every step checked.

## 99 — -2 = 2
OLD:
```
Που βρίσκεται το λάθος;
```
NEW:
```

```
Evidence: Moved to a block of its own: no text inside div.separator.

OLD:
```
 alt="Μια Λανθασμένη Απόδειξη που… Μοιάζει Σωστή! -2 = 2"
```
NEW:
```
 alt="Αλυσίδα ισοτήτων σε μαύρο φόντο που ξεκινά από το −2, περνά από την κυβική ρίζα του −8 και την έκτη ρίζα του 64 και καταλήγει στο 2"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</article>
```
NEW:
```
<div style="text-align: justify;"><p>Με λίγα βήματα φτάνουμε από το $-2$ στο $2$:</p>
$$\begin{aligned}-2&amp;=\sqrt[3]{-8}=(-8)^{\frac13}=(-8)^{\frac26}\\&amp;=\sqrt[6]{(-8)^2}=\sqrt[6]{64}=2\end{aligned}$$
<p>Πού βρίσκεται το λάθος;</p>
<details><summary>Απάντηση</summary>
<p>Στο πέρασμα από το $(-8)^{\frac26}$ στο $\sqrt[6]{(-8)^2}$.</p>
<p>Ο κανόνας $a^{\frac{m}{n}}=\sqrt[n]{a^m}$ ισχύει για $a\gt 0$. Τότε το αποτέλεσμα δεν αλλάζει, όποιο κλάσμα και αν γράψουμε στη θέση του $\frac{m}{n}$. Για αρνητική βάση αυτό δεν ισχύει: με τον εκθέτη $\frac13$ βγαίνει $\sqrt[3]{-8}=-2$, ενώ με τον $\frac26$ το τετράγωνο σβήνει το πρόσημο και βγαίνει $\sqrt[6]{64}=2$.</p>
<p>Γι’ αυτό στο σχολείο οι δυνάμεις με κλασματικό εκθέτη ορίζονται μόνο για μη αρνητική βάση. Εκεί ούτε το σύμβολο $\sqrt[3]{-8}$ χρησιμοποιείται· λέμε απλώς ότι η εξίσωση $x^3=-8$ έχει μοναδική πραγματική λύση το $-2$.</p>
</details></div>
</article>
```
Evidence: sympy (un3D_calc.py): real cube root of −8 = −2, 64^(1/6) = 2; the picture shows exactly this chain.

## TITLE 76: Κάρτες με τα γράμματα H, C, N, R, L και τους αριθμούς 26, 15, 20: Ποιο γράμμα λείπει;
## TITLE 77: Τρία μπλεγμένα καλώδια: Ποιο βύσμα είναι συνδεδεμένο με το κινητό;
## TITLE 78: Ο Λάιμπνιτς στα ορυχεία του Χαρτς: Γιατί απέτυχε το σχέδιό του με τους ανεμόμυλους
## TITLE 79: Τι έχει πάρει το όνομά του από τον Leibniz: Θεωρήματα, μηχανές, ιδρύματα και μπισκότα
## TITLE 81: Leibniz (1646–1716) σε γραμματόσημα και μνημεία: Γερμανία, Ρουμανία, Λειψία, Walhalla
## TITLE 82: Πορτρέτα του Λάιμπνιτς: Πίνακες, χαρακτικά, η αριθμομηχανή του και γραμματόσημα
## TITLE 83: Τα θεμέλια του Απειροστικού Λογισμού: Newton, Leibniz, Berkeley, Cauchy και Robinson
## TITLE 84: Απειροστικός λογισμός, τα μαθηματικά της κίνησης: Κείμενο από το βιβλίο του Thomas
## TITLE 86: Περιστροφή 45° της y = x³ + αx² + 19x + 97: Για ποια α προκύπτει πάλι συνάρτηση;
## TITLE 88: Παραβολικό δορυφορικό πιάτο με διάμετρο 80 cm: Πόσα λίτρα νερό χωρά;
## TITLE 89: Περιστροφή 90° γύρω από την αρχή των αξόνων και κλίσεις κάθετων ευθειών (GeoGebra)
## TITLE 90: Σύμμορφες απεικονίσεις: Πώς οι z², z³ και e^z μετασχηματίζουν ένα τετράγωνο πλέγμα
## TITLE 91: Τι είναι η γεωμετρία του Riemann; Τρίγωνα στη σφαίρα, σέλα και γενική σχετικότητα
## TITLE 92: Σπίτι με ορόφους που προεξέχουν: Τι ρόλο παίζει το κέντρο βάρους για να μην πέσει
## TITLE 94: Το κόλπο της ζώνης του Dirac: Γιατί χρειάζονται δύο πλήρεις περιστροφές (720°)
## TITLE 95: Πόσο στρογγυλός είναι ένας κύκλος; Σχήματα σταθερού πλάτους και τρίγωνο Reuleaux
## TITLE 98: Απόδειξη ότι 0 < 1 από τα αξιώματα των πραγματικών αριθμών
## TITLE 99: Πού είναι το λάθος στην «απόδειξη» ότι −2 = 2 με κυβική και έκτη ρίζα;

## IMG 79
The collage shows Christiaan Huygens (bottom right) among the portraits of Leibniz. The picture stays, a note under it says so.

## IMG 83
AI-made picture with invented portraits of Newton and Leibniz: removed, replaced by an exact inline SVG (parabola, secant, tangent).

## UNVERIFIED
- 78: the wording of the quotation (Martin Davis, Ευκλείδης Β΄ τ. 87) was not found online (WebSearch for the title «Μαθηματικά και Βιογραφία», Davis and the Harz); the facts agree with Wikipedia.
- 95: the content of the video was not seen (only title, channel); nothing about it is claimed.

## NOTES
- 81: all pictures are loaded from thumbs.dreamstime.com (all 14 answer 200); if that site blocks them later, the post loses its pictures.
- 83: the article follows closely M. A. B. Deakin's paper in Parabola (2005); the source is now named and linked. «Function»/howround.com are not linked: www.howround.com is now a domain for sale.
- 91: the decorative picture is AI-made, without text or formulas; it stays.
- No link of this range goes to spacemath.gsfc.nasa.gov, so there is no HOLD, and no DEADLINK.

## LABELS
- 76: Γρίφοι | Αριθμογρίφοι
- 77: Γρίφοι | Puzzles
- 78: Ιστορικά στοιχεία
- 79: Ιστορικά στοιχεία | Μαθηματικά
- 81: Μαθηματικά γραμματόσημα | Μαθηματικά αναμνηστικά
- 82: Ιστορικά στοιχεία | Μαθηματικά γραμματόσημα
- 83: Ανάλυση | Ιστορικά στοιχεία | Άρθρα Eisatopon
- 84: Ανάλυση | Βιβλία
- 86: Συναρτήσεις | Πολυώνυμα | Μαθηματικά κατεύθυνσης Γ Λυκείου
- 88: Ολοκληρώματα | Στερεομετρία | Μαθηματικά κατεύθυνσης Γ Λυκείου
- 89: Αναλυτική Γεωμετρία | Geogebra
- 90: Μιγαδικοί αριθμοί | Ανάλυση
- 91: Μη Ευκλείδειες Γεωμετρίες | Riemann | Γεωμετρία
- 92: Φυσική
- 94: Τοπολογία | Φυσική
- 95: Γεωμετρία | Video
- 98: Απόδειξη | Ανισότητες | Αριθμοί
- 99: Παράδοξα | Άλγεβρα

## DESC
- 76: Γρίφος με τα λατινικά γράμματα H, C, N, R, L και τους αριθμούς 26, 15, 20. Ζητείται το γράμμα που λείπει. Με απάντηση.
- 77: Τρία καλώδια μπλέκονται μεταξύ τους και μόνο το μεσαίο συνδέεται με το κινητό. Βρείτε σε ποιο βύσμα καταλήγει. Με απάντηση.
- 78: Απόσπασμα του Martin Davis για την προσπάθεια του Λάιμπνιτς να βάλει ανεμόμυλους στα ορυχεία του Χαρτς στα χρόνια 1680–1685.
- 79: Κατάλογος με θεωρήματα, μηχανές, φιλοσοφικές αρχές, ιδρύματα, έναν αστεροειδή και μπισκότα που έχουν το όνομα του Leibniz.
- 81: Γραμματόσημα του 1926, του 1966 και του 1980 με τον Leibniz, το μνημείο του στη Λειψία και η προτομή του στη Walhalla.
- 82: Πίνακες, χαρακτικά, μια προτομή, η αριθμομηχανή και δύο γραμματόσημα του Λάιμπνιτς, από τη συλλογή του MacTutor.
- 83: Πώς ο λογισμός των Newton και Leibniz δέχτηκε την κριτική του Berkeley και απέκτησε θεμέλια με τον Cauchy και τον Robinson.
- 84: Τι μελετούν ο διαφορικός και ο ολοκληρωτικός λογισμός και πού χρησιμεύουν, από την ελληνική έκδοση του βιβλίου του Thomas.
- 86: Στρέφουμε κατά 45° το γράφημα μιας συνάρτησης τρίτου βαθμού. Ζητούνται οι τιμές του α για τις οποίες μένει γράφημα συνάρτησης. Με λύση.
- 88: Ένα πιάτο που προκύπτει από την περιστροφή της y = 10√x είναι γεμάτο νερό. Ο όγκος βρίσκεται με ορισμένο ολοκλήρωμα. Με λύση.
- 89: Κινούμενη εικόνα και σύντομη εξήγηση: το σημείο (3, 4) πηγαίνει στο (−4, 3) και οι κλίσεις των κάθετων ευθειών έχουν γινόμενο −1.
- 90: Πώς πέντε μιγαδικές συναρτήσεις μετασχηματίζουν ένα πλέγμα κρατώντας τις γωνίες τοπικά, και η χρήση τους στη ροή γύρω από αεροτομές.
- 91: Απλή εισαγωγή στη γεωμετρία του Riemann με τρίγωνα στη σφαίρα και στη σέλα, και η σχέση της με τη γενική σχετικότητα.
- 92: Φωτογραφία σπιτιού με ορόφους που προεξέχουν και μια σύντομη εξήγηση για το κέντρο βάρους και τη βάση στήριξης.
- 94: Κινούμενη εικόνα και εξήγηση: μια ζώνη ξετυλίγεται ύστερα από δύο πλήρεις περιστροφές, όχι ύστερα από μία. Σχέση με το spin 1/2.
- 95: Βίντεο του Chris Sangwin και σύντομη εξήγηση για σχήματα που έχουν παντού το ίδιο πλάτος χωρίς να είναι κύκλοι.
- 98: Μονοσέλιδη απόδειξη από το Πανεπιστήμιο Duke ότι το 1 είναι μεγαλύτερο από το 0, με μεταφορά των βημάτων στα ελληνικά.
- 99: Μια αλυσίδα ισοτήτων με δυνάμεις και ρίζες δίνει −2 = 2. Βρείτε το βήμα που δεν επιτρέπεται. Με εξήγηση.
