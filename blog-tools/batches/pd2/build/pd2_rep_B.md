# pd2 group B: posts 17–33

## 17 — Monty Hall (only if it is NOT deleted, see DUP)
OLD:
```
alt="An illustration of the Monty Hall paradox with three doors, a prize, and a goat, representing a counterintuitive probability problem."
```
NEW:
```
alt="Τρεις πόρτες 1, 2, 3, ένα έπαθλο και μια κατσίκα, με τις ενδείξεις 1 in 3 chance και 2 in 3 chance"
```
Evidence: Image 17_00 viewed.

OLD:
```
επειδή η επιλογή του δεν είναι τυχαία.
```
NEW:
```
επειδή η επιλογή του δεν είναι τυχαία: ξέρει πού είναι το έπαθλο και ανοίγει πάντα άδεια πόρτα.
```
Evidence: Assumption needed for 2/3 (it is in the post only as «γνωρίζει»): Wikipedia «Monty Hall problem», standard assumptions.

OLD:
```
<hr />

<p style="font-size: 14px;">
This post is part of the series
<b>Strange Mathematics: Problems That Defy Intuition</b>,
exploring counterintuitive and non-trivial mathematical ideas.
</p>
```
NEW:
```
<script>
function setLang(lang){
  document.getElementById('lang-gr').style.display = (lang === 'gr') ? 'block' : 'none';
  document.getElementById('lang-en').style.display = (lang === 'en') ? 'block' : 'none';
}
</script>
```
Evidence: The two buttons call setLang(), but the post has no <script> at all: the English half can never be opened. The English footer about a «series» is dropped.


## 18 — Χάντρα σε σύρμα
OLD:
```
alt="Bead sliding on a curved wire under gravity"
```
NEW:
```
alt="Διακοσμητική εικόνα: μπλε χάντρες σε σπειροειδή διάταξη"
```
Evidence: Image 18_00 viewed: blue beads in a spiral, no wire, no gravity.

OLD:
```
<em>mgV(x)</em>;
</p>

```
NEW:
```
<em>mgV(x)</em>;
</p>

<details style="margin-top: 15px;">
<summary style="cursor: pointer; font-weight: bold;">Δείτε τη λύση</summary>
<p><b>Ακίνητο σύρμα.</b> Η ενέργεια διατηρείται και η κατακόρυφη ταχύτητα είναι \(\dot y = V'(x)\,\dot x\). Άρα η ποσότητα
\[\tfrac12\left(1+V'(x)^2\right)\dot x^2 + gV(x)\]
είναι σταθερή. Παραγωγίζουμε ως προς τον χρόνο και διαιρούμε με \(\dot x\):
\[\ddot x = -\frac{V'(x)\left(g+V''(x)\,\dot x^2\right)}{1+V'(x)^2}.\]
Η επιτάχυνση εξαρτάται λοιπόν και από την κλίση, την καμπυλότητα και την ταχύτητα.</p>
<p><b>Σύρμα που κινείται.</b> Ναι, υπάρχει τρόπος: κινούμε το σύρμα κατακόρυφα έτσι ώστε η χάντρα να μένει στο ίδιο ύψος. Τότε η κατακόρυφη συνιστώσα της δύναμης του σύρματος είναι \(mg\). Η δύναμη είναι κάθετη στο σύρμα, άρα η οριζόντια συνιστώσα της είναι \(-mgV'(x)\) και προκύπτει \(\ddot x=-gV'(x)\).</p>
</details>

```
Evidence: The answer was missing. sympy Euler–Lagrange with y=V(x)+h(t): x'' = -(g + V'' x'^2 + h'')·V'/(V'^2+1); h=0 gives the first formula; constant height means V''x'^2+V'x''+h''=0, which gives x''=-gV'. Same result in the solution of Week 23 of the Harvard Problem of the Week (sol23, slideshare.net/slideshow/sol23/26633863), read through WebSearch only.

OLD:
```
result due to the one-dimensional potential <em>mgV(x)</em>?
</p>

```
NEW:
```
result due to the one-dimensional potential <em>mgV(x)</em>?
</p>

<details style="margin-top: 15px;">
<summary style="cursor: pointer; font-weight: bold;">View the solution</summary>
<p><b>Fixed wire.</b> Energy is conserved and the vertical velocity is \(\dot y = V'(x)\,\dot x\), so
\[\tfrac12\left(1+V'(x)^2\right)\dot x^2 + gV(x)\]
is constant. Differentiating with respect to time and dividing by \(\dot x\):
\[\ddot x = -\frac{V'(x)\left(g+V''(x)\,\dot x^2\right)}{1+V'(x)^2}.\]</p>
<p><b>Moving wire.</b> Yes: move the wire vertically so that the bead stays at the same height. The vertical component of the force from the wire is then \(mg\). The force is perpendicular to the wire, so its horizontal component is \(-mgV'(x)\), and \(\ddot x=-gV'(x)\).</p>
</details>

```
Evidence: Same as above, English half.


## 19 — 0/0 = 2 (only if it is NOT deleted, see DUP)
OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<p>Η «απόδειξη» της εικόνας γράφει το \(\frac{0}{0}\) ως εξής:</p>
\[\begin{aligned}\frac{0}{0}&=\frac{100-100}{100-100}=\frac{10^2-10^2}{10\,(10-10)}\\&=\frac{(10+10)(10-10)}{10\,(10-10)}=\frac{20}{10}=2.\end{aligned}\]
<p><strong>Το λάθος</strong> είναι στην απλοποίηση του παράγοντα \(10-10\). Ο παράγοντας αυτός ισούται με \(0\) και η διαίρεση με το \(0\) δεν επιτρέπεται. Με τον ίδιο τρόπο θα «αποδεικνύαμε» ότι το \(\frac{0}{0}\) ισούται με οποιονδήποτε αριθμό, γιατί \(0=k\cdot 0\) για κάθε \(k\). Γι’ αυτό το \(\frac{0}{0}\) δεν ορίζεται ως αριθμός.</p>
</article>
```
Evidence: Image 19_00 transcribed line by line; every line up to the cancellation is 0/0, the cancellation divides by 10-10=0.

OLD:
```
alt="Καθηγητής μαθηματικών μου είπε ότι 0/0 δεν έχει τιμή… του έδειξα αυτή την απόδειξη και έπαθε σοκ!"
```
NEW:
```
alt="Χειρόγραφη λανθασμένη απόδειξη ότι 0/0 = 2, με απλοποίηση του 10−10"
```
Evidence: Image viewed.


## 20 — Ταξίδι στον χρόνο
OLD:
```
alt="Abstract time loop illustration with clocks bending in spacetime."
```
NEW:
```
alt="Σιλουέτα ανθρώπου μπροστά σε σήραγγα από καμπύλες γραμμές στο διάστημα"
```
Evidence: Image 20_00 viewed: no clocks.

OLD:
```
alt="Are Time Travel Paradoxes Proof That Time Travel Is Impossible?"
```
NEW:
```
alt="Σημαία Ελλάδας"
```
Evidence: It is the flag icon.

OLD:
```
alt="Are Time Travel Paradoxes Proof That Time Travel Is Impossible? - Εικόνα 2"
```
NEW:
```
alt="Σημαία Ηνωμένου Βασιλείου"
```
Evidence: It is the flag icon.

OLD:
```
<h3>🔹 Παράδοξο Αυτο-Ακύρωσης</h3>
```
NEW:
```
<h3>🔹 Παράδοξο αυτοακύρωσης («παράδοξο του παππού»)</h3>
```
Evidence: Usual name; SEP «Time Machines»: «the grandfather paradox and similar logical puzzles». The described situation is exactly this.

OLD:
```
Ο χρόνος γίνεται λογικός βρόχος χωρίς αρχή.<span>
```
NEW:
```
Άρα θα υπήρχατε και θα ταξιδεύατε. Προκύπτει αντίφαση.<span>
```
Evidence: A self-cancelling action is a contradiction, not a loop; the loop without origin is the bootstrap paradox of the next section (Wikipedia «Temporal paradox»).

OLD:
```
If the event stops, you would never exist to prevent it — forming a causal loop with no stable origin.
```
NEW:
```
If you succeed, you would never exist to prevent it, so the event would happen after all: a contradiction.
```
Evidence: As above, English half.

OLD:
```
αποκαλύπτουν άγνωστα στη φυσική μας:</b>
```
NEW:
```
δείχνουν τα όρια των μοντέλων μας. Μερικές απαντήσεις που έχουν προταθεί:</b>
```
Evidence: Attribution of the three proposals; it also matches the English half («limits of our models»).

OLD:
```
μη μεταβάλλομενο
```
NEW:
```
μη μεταβαλλόμενο
```
Evidence: Accent.

OLD:
```
αυτο-συνεκτικά γεγονότα (Novikov)
```
NEW:
```
αυτοσυνεπή γεγονότα (αρχή του Novikov, δεκαετία του 1980)
```
Evidence: Wikipedia raw: «developed by Russian physicist Igor Dmitriyevich Novikov in the mid-1980s».

OLD:
```
• Ίσως η αλλαγή παρελθόντος δημιουργεί
```
NEW:
```
• Ίσως η αλλαγή του παρελθόντος δημιουργεί
```
Evidence: Article missing.

OLD:
```
Δεν αποτελούν τεκμήριο αδυναμίας, αλλά <b>πρόσκληση για βαθύτερη φυσική και μαθηματική εξερεύνηση</b>.
```
NEW:
```
Η γενική σχετικότητα έχει λύσεις με «κλειστές χρονοειδείς καμπύλες», δηλαδή διαδρομές που επιστρέφουν στο παρελθόν τους. Αν τέτοιες διαδρομές μπορούν να υπάρξουν στη φύση, δεν το γνωρίζουμε.
```
Evidence: Wikipedia raw «Novikov self-consistency principle»: «some solutions to the theory of general relativity contain closed timelike curves—for example the Gödel metric».


## 21 — Εκλογικά συστήματα
OLD:
```
alt="Illustration of a ballot box with preference arrows showing paradoxes in voting systems."
```
NEW:
```
alt="Κάλπη από την οποία βγαίνουν βέλη προς διαφορετικές κατευθύνσεις, με πλήθος ψηφοφόρων γύρω της"
```
Evidence: Image viewed.

OLD:
```
alt="Greek flag"
```
NEW:
```
alt="Σημαία Ελλάδας"
```
Evidence: Greek alt.

OLD:
```
alt="UK flag"
```
NEW:
```
alt="Σημαία Ηνωμένου Βασιλείου"
```
Evidence: Greek alt.

OLD:
```
<button onclick="setLang('gr','octopus-color')"
```
NEW:
```
<button id="btn-gr" onclick="setLang('gr')"
```
Evidence: The script reads getElementById('btn-gr'), which does not exist (TypeError on every click); «octopus-color» is residue.

OLD:
```
<button onclick="setLang('en','octopus-color')"
```
NEW:
```
<button id="btn-en" onclick="setLang('en')"
```
Evidence: Same for btn-en.

OLD:
```
<strong>κύκλο</strong>
    και όχι λογική σειρά. Η «πλειοψηφία» συμπεριφέρεται παράδοξα.
```
NEW:
```
<strong>κύκλο</strong>
    και όχι σειρά. Παράδειγμα με τρεις ψηφοφόρους: ο πρώτος έχει σειρά A, B, C, ο δεύτερος B, C, A και ο τρίτος C, A, B. Τότε κάθε μία από τις παραπάνω προτιμήσεις έχει δύο ψήφους στις τρεις.
```
Evidence: No example was given. Script: A>B 2 of 3, B>C 2 of 3, C>A 2 of 3.

OLD:
```
</a></strong> έδειξε ένα θεμελιώδες αποτέλεσμα:
```
NEW:
```
</a></strong> απέδειξε το 1952 ένα θεμελιώδες αποτέλεσμα:
```
Evidence: Wikipedia raw «May's theorem»: «The theorem was first published by Kenneth May in 1952».

OLD:
```
<li>αν κάποιοι ψηφοφόροι αλλάξουν υπέρ ενός υποψηφίου, να μην χειροτερεύει η θέση του (θετική ανταπόκριση),</li>
```
NEW:
```
<li>αν ένας υποψήφιος είναι ισόπαλος ή προηγείται και ένας ψηφοφόρος μετακινηθεί υπέρ του, τότε να κερδίζει (θετική ανταπόκριση),</li>
```
Evidence: ERROR in the theorem. With «does not get worse» uniqueness is false (the rule «always a tie» also passes). Brute force for 3 voters: 6 anonymous neutral rules satisfy the weak version, only 1 the strong one, and it is majority. Definition: Wikipedia raw «Positive responsiveness: If the social choice was indifferent between A and B, but a voter who previously preferred B changes their preference to A, then the social choice becomes A».

OLD:
```
<li>not harm a candidate when voters change in their favor (positive responsiveness),</li>
```
NEW:
```
<li>if a candidate is tied or ahead and one voter shifts in their favor, let that candidate win (positive responsiveness),</li>
```
Evidence: Same error, English half.

OLD:
```
Ανεξαρτησία άσχετων εναλλακτικών</strong>: το πώς νιώθουμε για A έναντι B δεν πρέπει να εξαρτάται από το αν υπάρχει και ο C στη λίστα.</li>
```
NEW:
```
Ανεξαρτησία άσχετων εναλλακτικών</strong>: η κοινωνική σειρά των A και B πρέπει να εξαρτάται μόνο από το πώς κατατάσσει ο κάθε ψηφοφόρος τους A και B, όχι από τη θέση του C.</li>
    <li><strong>Καθολικότητα</strong>: το σύστημα πρέπει να δίνει μια πλήρη σειρά κατάταξης για όλους τους δυνατούς συνδυασμούς προτιμήσεων.</li>
```
Evidence: The condition concerns the social ranking, not how voters feel; unrestricted domain and a full ordering are needed for the conclusion. SEP «Arrow’s Theorem», conditions U, SO, WP, D, I («Unrestricted Domain»).

OLD:
```
</strong>: how we feel about A versus B should not depend on whether C is also on the ballot.</li>
```
NEW:
```
</strong>: society’s ranking of A and B should depend only on how each voter ranks A and B, not on where they place C.</li>
    <li><strong>Unrestricted domain</strong>: the rule must produce a complete ranking for every possible combination of preferences.</li>
```
Evidence: Same, English half.

OLD:
```
Άρα, όταν έχουμε πολλές επιλογές, δεν υπάρχει «τέλειο» εκλογικό σύστημα:
```
NEW:
```
Άρα, όταν έχουμε τρεις ή περισσότερες επιλογές, κανένα σύστημα που βασίζεται σε σειρές προτίμησης δεν ικανοποιεί όλες τις συνθήκες:
```
Evidence: Precise scope: Wikipedia raw «no group decision-making procedure based on ordinal utilities (citizens' rankings) …».

OLD:
```
<strong>κάτι πρέπει πάντα να θυσιάσουμε</strong> (δίκαιο για όλους, συνέπεια, μη χειραγώγηση κ.λπ.).
```
NEW:
```
<strong>κάποια από αυτές πρέπει να θυσιάσουμε</strong>.
```
Evidence: Non-manipulability is not one of Arrow’s conditions (SEP list above).

OLD:
```
So when we have many options, there is no “perfect” voting system:
```
NEW:
```
So with three or more options, no system based on rankings satisfies all the conditions:
```
Evidence: English half.

OLD:
```
<strong>something must always be sacrificed</strong> (fairness, consistency, resistance to manipulation, etc.).
```
NEW:
```
<strong>at least one of them must be sacrificed</strong>.
```
Evidence: English half.


## 22 — Γάτα του Schrödinger
OLD:
```
alt="Illustration of Schrödinger’s cat used to explain how quantum observation challenges our understanding of reality."
```
NEW:
```
alt="Γάτα μπροστά σε σφαίρα Bloch και στην εξίσωση του Schrödinger"
```
Evidence: Image viewed.

OLD:
```
Η «γάτα του Schrödinger» δεν δημιουργήθηκε
```
NEW:
```
Η «γάτα του Schrödinger» είναι ένα νοητικό πείραμα που περιέγραψε ο Erwin Schrödinger το 1935. Δεν δημιουργήθηκε
```
Evidence: Date missing. Wikipedia raw: «devised by physicist Erwin Schrödinger in 1935», Naturwissenschaften 23 (48), 807–812.

OLD:
```
Στην κβαντομηχανική, ένα σωματίδιο μπορεί να βρίσκεται σε πολλές καταστάσεις ταυτόχρονα — μέχρι τη στιγμή που το παρατηρούμε.
```
NEW:
```
Σύμφωνα με τη συνηθισμένη περιγραφή της κβαντομηχανικής, ένα σωματίδιο μπορεί να βρίσκεται σε υπέρθεση πολλών καταστάσεων, μέχρι να γίνει μια μέτρηση.
```
Evidence: Attribution: Wikipedia raw «Different interpretations of the mathematics of quantum mechanics have been proposed that give different explanations for this process».

OLD:
```
ένα ραδιενεργό άτομο
```
NEW:
```
ελάχιστη ποσότητα ραδιενεργού υλικού
```
Evidence: Original text (raw wikitext): «a tiny amount of radioactive substance, so tiny that in the course of an hour one of the atoms will perhaps decay, but also, with equal probability, that none of them will».

OLD:
```
Αν το άτομο διασπαστεί, ενεργοποιείται
```
NEW:
```
Σε μία ώρα είναι εξίσου πιθανό να διασπαστεί ένα άτομο ή κανένα. Αν διασπαστεί, ενεργοποιείται
```
Evidence: Same quotation.

OLD:
```
Άρα, με την ίδια λογική, η γάτα είναι
```
NEW:
```
Αν εφαρμόσουμε την ίδια περιγραφή σε ολόκληρο το σύστημα, η γάτα είναι
```
Evidence: Attribution: this is the consequence that Schrödinger called «quite ridiculous».

OLD:
```
σε δύο καταστάσεις.Ήθελε
```
NEW:
```
σε δύο καταστάσεις. Ήθελε
```
Evidence: Missing space.

OLD:
```
Το παράδειγμα ήταν φιλοσοφικό — όχι κυριολεκτικό.
```
NEW:
```
Το παράδειγμα ήταν νοητικό πείραμα, όχι πρόταση για πραγματικό πείραμα. Το πότε και αν «τελειώνει» η υπέρθεση απαντιέται διαφορετικά από κάθε ερμηνεία της κβαντομηχανικής, και η συζήτηση παραμένει ανοιχτή.
```
Evidence: The status of the question was missing. Same article: «asks how long quantum superpositions last and when (or whether) they collapse».


## 23 — Burali-Forti
OLD:
```
<h3 data-end="272" data-start="238"><div class="separator" style="clear: both; text-align: center;"><br /></div>
```
NEW:
```

```
Evidence: Picture inside a heading, preceded by an empty separator.

OLD:
```
1f5f4970-7130-429b-82c2-4fd3768da45f.png" /></a></div></h3>
```
NEW:
```
1f5f4970-7130-429b-82c2-4fd3768da45f.png" /></a></div>
```
Evidence: Closing tag of the same heading.

OLD:
```
alt="Δρόμος που συνεχίζεται χωρίς τελικό σημείο.."
```
NEW:
```
alt="Άνθρωπος περπατά σε δρόμο που χάνεται στον ορίζοντα"
```
Evidence: Image viewed.

OLD:
```
Ο Cantor όρισε το πρώτο άπειρο διατακτικό:
```
NEW:
```
Το πρώτο άπειρο διατακτικό το εισήγαγε ο Cantor. Με τον σημερινό ορισμό του von Neumann γράφεται:
```
Evidence: The set form ω={0,1,2,…} is von Neumann’s definition (Wikipedia raw «Burali-Forti paradox»: «the von Neumann definition, under which each ordinal is identified as the set of all preceding ordinals»).

OLD:
```
Ο Cesare Burali–Forti ρώτησε: <em>«Τι γίνεται αν συγκεντρώσουμε όλα τα διατακτικά σε μία συλλογή;»</em>
```
NEW:
```
Το ερώτημα είναι: <em>τι γίνεται αν συγκεντρώσουμε όλα τα διατακτικά σε ένα σύνολο;</em> Ο Cesare Burali-Forti δημοσίευσε το 1897 ένα επιχείρημα που οδηγεί εδώ, αν και ο ίδιος δεν το είδε ως παράδοξο. Την αντίφαση την επισήμανε ο Bertrand Russell, που τη δημοσίευσε το 1903.
```
Evidence: Invented quotation and wrong history. Wikipedia raw: «in 1897, published a paper proving a theorem which, unknown to him, contradicted a previously proved result by Georg Cantor. Bertrand Russell subsequently noticed the contradiction, and when he published it in his 1903 book …». SEP «Paradoxes and Contemporary Logic»: he «attempted to prove that the ordinal numbers are not linearly ordered».

OLD:
```
<li>Κάθε συλλογή διατακτικών είναι καλά διατεταγμένη, άρα θα έμοιαζε κι η ίδια με διατακτικό.</li>
```
NEW:
```
<li>Τα διατακτικά είναι καλά διατεταγμένα. Αν όλα μαζί αποτελούσαν σύνολο, το σύνολο αυτό θα ήταν και το ίδιο διατακτικό.</li>
```
Evidence: As written it is false for arbitrary collections ({1,3} is a set of ordinals but not an ordinal); it is true for the set of all of them.


## 24 — Παράδοξο των δορυφόρων
OLD:
```
alt="Απεικόνιση δορυφόρου που κινείται σε σπειροειδή τροχιά γύρω από τη Γη, συμβολίζοντας το αεροδυναμικό παράδοξο κατά την είσοδο στην ατμόσφαιρα."
```
NEW:
```
alt="Δορυφόρος με ηλιακά πάνελ πάνω από τη Γη"
```
Evidence: Image 24_00 viewed: no spiral path.

OLD:
```
στην περίπτωση δορυφόρων ή μετεωριτών που κινούνται στην
```
NEW:
```
στην περίπτωση δορυφόρων σε σχεδόν κυκλική τροχιά στην
```
Evidence: The effect needs a bound, nearly circular orbit (v²=GM/R); a meteoroid is not in orbit and simply slows down.

OLD:
```
δηλαδή μέσα σε <strong data-end="966" data-start="951">αραιό αέριο</strong>.<br data-end="970" data-start="967" />
Αυτό είναι το περίφημο
```
NEW:
```
δηλαδή μέσα σε <strong data-end="966" data-start="951">αραιό αέριο</strong>.<br data-end="970" data-start="967" />
Αυτό είναι το λεγόμενο
```
Evidence: Tone; the literature calls it «satellite paradox» (Mills, Am. J. Phys. 1959, doi 10.1119/1.1934766; Blitzer 1971, doi 10.1119/1.1986317; Crossref).

OLD:
```
επιβραδύνεται λόγω της <strong data-end="1189" data-start="1166">αντίστασης του αέρα</strong>.
```
NEW:
```
δέχεται μια δύναμη αντίθετη στην κίνησή του, την <strong data-end="1189" data-start="1166">αντίσταση του αέρα</strong>.
```
Evidence: «Slows down» and «its speed increases» in the same paragraph contradict each other.

OLD:
```
Όταν ο δορυφόρος επιβραδύνεται, <strong
```
NEW:
```
Όταν ο δορυφόρος χάνει ενέργεια λόγω της αντίστασης, <strong
```
Evidence: Same reason.

OLD:
```
κινείται προς χαμηλότερη τροχιά, όπου η ταχύτητα τροχιάς είναι <strong data-end="1463" data-start="1449">μεγαλύτερη</strong>.</p>
```
NEW:
```
κινείται προς χαμηλότερη τροχιά, όπου η ταχύτητα τροχιάς είναι <strong data-end="1463" data-start="1449">μεγαλύτερη</strong>.</p><p>Σε κυκλική τροχιά ακτίνας \(R\) η ταχύτητα είναι \(v=\sqrt{\dfrac{GM}{R}}\), άρα μεγαλώνει όταν μικραίνει το \(R\). Σε ύψος 400 km είναι περίπου 7,67 km/s και σε ύψος 300 km περίπου 7,73 km/s.</p>
```
Evidence: The key formula was missing. Script (GM=398600.4418 km³/s², R_E=6378.137 km): h=400 v=7.668558…, h=300 v=7.725760….

OLD:
```
Παρόλο που η δύναμη αυτή <strong data-end="2489" data-start="2474">επιβραδύνει</strong> τον δορυφόρο, η
```
NEW:
```
Παρόλο που η δύναμη αυτή <strong data-end="2489" data-start="2474">αφαιρεί ενέργεια</strong> από τον δορυφόρο, η
```
Evidence: Same contradiction.

OLD:
```
Η απώλεια δυναμικής ενέργειας στη βαρύτητα <strong data-end="2749" data-start="2738">ξεπερνά</strong> την απώλεια κινητικής ενέργειας λόγω αντίστασης.
```
NEW:
```
Όταν η τροχιά χαμηλώνει, η δυναμική ενέργεια μειώνεται κατά το διπλάσιο της αύξησης της κινητικής. Η υπόλοιπη μισή γίνεται θερμότητα λόγω της αντίστασης.
```
Evidence: The sentence spoke of a «loss of kinetic energy», but the kinetic energy increases. Circular orbit: K=GMm/2R, U=-GMm/R, E=-GMm/2R, so dU=-2dK and dE=-dK.

OLD:
```
Οι σφαιρικοί δορυφόροι <strong data-end="3410" data-start="3398">Explorer</strong> χρησιμοποιήθηκαν γι’ αυτόν τον σκοπό.
```
NEW:
```
Οι σφαιρικοί δορυφόροι <strong data-end="3410" data-start="3398">Explorer 9 και Explorer 19</strong> χρησιμοποιήθηκαν γι’ αυτόν τον σκοπό.
```
Evidence: Not all Explorers were spherical. Wikipedia «Explorer 9» (Feb 1961, 3.66 m balloon, «selected for use in determining upper atmospheric densities») and «Explorer 19», the next in the series.

OLD:
```
Στα 200 km το φαινόμενο είναι ήπιο, αλλά στα 150 km η αντίσταση προκαλεί <strong data-end="3651" data-start="3631">κατακόρυφη πτώση</strong>, οδηγώντας σε <strong data-end="3701" data-start="3666">θερμική και μηχανική καταστροφή</strong>.</p>
```
NEW:
```
Σε ύψος 200 km ένας μεγάλος δορυφόρος αντέχει περίπου μία εβδομάδα. Κάτω από τα 150 km περίπου δεν μπορεί πια να ολοκληρώσει έναν πλήρη κύκλο χωρίς προώθηση. Στα πυκνότερα στρώματα το παράδοξο παύει: η αντίσταση γίνεται τόσο ισχυρή που η ταχύτητα πέφτει απότομα, και συνήθως ο δορυφόρος καίγεται.</p>
```
Evidence: «Vertical fall at 150 km» is wrong. Wikipedia raw «Orbital decay»: «the lowest altitude … at which an object in a circular orbit can complete at least one full revolution without propulsion is approximately 150 km»; table: 200 km, 1 week; «usually burns on re-entry». Own simulation with drag: 250 km 7.755 km/s, 150 km 7.814, 125 km 7.826, 100 km 7.784, 80 km 5.834.

OLD:
```
Ένα σώμα μπορεί να φαίνεται ότι επιβραδύνεται, ενώ στην πραγματικότητα
```
NEW:
```
Μια δύναμη που φρενάρει ένα σώμα μπορεί τελικά να το κάνει πιο γρήγορο: ο δορυφόρος
```
Evidence: Logic of the sentence (it does not «seem to slow down»).


## 25 — Simpson
OLD:
```
alt="Εικαστική αναπαράσταση του Παραδόξου του Simpson: δύο γραφήματα που δείχνουν αντίθετες τάσεις όταν συνδυάζονται, συμβολίζοντας την παραπλάνηση από τα δεδομένα."
```
NEW:
```
alt="Δύο ραβδογράμματα με αντίθετες τάσεις, το ένα μπλε και το άλλο πορτοκαλί, και η επιγραφή Simpson’s Paradox"
```
Evidence: Image viewed.

OLD:
```
Το ίδιο αποτέλεσμα είχε ήδη παρατηρηθεί σε διάφορα παραδείγματα, όπως σε αγώνες κρίκετ ή εξετάσεις φοιτητών. Το 1980, ο Alan Fekete
```
NEW:
```
Παρόμοια φαινόμενα είχε αναφέρει ήδη ο Udny Yule το 1903, ενώ το όνομα «παράδοξο του Simpson» το έδωσε ο Colin Blyth το 1972. Το 1977 ο Alan Fekete, μαθητής λυκείου στο Σίδνεϊ,
```
Evidence: Year is 1977, not 1980. Source PDF read page by page: https://www.parabola.unsw.edu.au/sites/default/files/2025-05/vol13_no3_1.pdf (Parabola 13(3), 1977, Alan Fekete). Footnote there: «Alan is in Year 12 at Sydney Grammar School». Yule/Blyth: Wikipedia raw «Simpson's paradox»: «Udny Yule (in 1903) had mentioned similar effects earlier. The name … was introduced by Colin R. Blyth in 1972».

OLD:
```
δημοσίευσε στην «Parabola» το περίφημο άρθρο
```
NEW:
```
δημοσίευσε στο περιοδικό «Parabola» το άρθρο
```
Evidence: Hype.

OLD:
```
δίνοντας απλά αλλά εντυπωσιακά παραδείγματα.
```
NEW:
```
από το οποίο προέρχονται τα δύο παραδείγματα που ακολουθούν.
```
Evidence: Source PDF read page by page: https://www.parabola.unsw.edu.au/sites/default/files/2025-05/vol13_no3_1.pdf (Parabola 13(3), 1977, Alan Fekete).

OLD:
```
<p>Δύο παίκτες, ο Smith και ο Jones, παίζουν σε δύο innings. Η απόδοση μετριέται από τον λόγο:</p>
```
NEW:
```
<p>Δύο ρίπτες (bowlers), ο Black και ο White, παίζουν σε δύο innings. Η απόδοση μετριέται από τον παρακάτω λόγο και καλύτερος είναι ο μικρότερος:</p>
```
Evidence: The Smith/Jones numbers of the post do not show the paradox: second innings Smith 18/1=18, Jones 60/6=10, so Jones is better there, not Smith. Fekete’s own reversal example is Black and White. Source PDF read page by page: https://www.parabola.unsw.edu.au/sites/default/files/2025-05/vol13_no3_1.pdf (Parabola 13(3), 1977, Alan Fekete).

OLD:
```
<li>Smith: 5 για 60 → 1:12</li>
<li>Jones: 3 για 57 → 1:19</li>
```
NEW:
```
<li>Black: 3 wickets για 72 runs → 24 runs ανά wicket</li>
<li>White: 3 wickets για 75 runs → 25 runs ανά wicket</li>
```
Evidence: 72/3=24, 75/3=25. «Black takes 3 for 72, while White takes 3 for 75». Source PDF read page by page: https://www.parabola.unsw.edu.au/sites/default/files/2025-05/vol13_no3_1.pdf (Parabola 13(3), 1977, Alan Fekete).

OLD:
```
<p>Ο Smith φαίνεται καλύτερος. Στο δεύτερο inning:</p>
```
NEW:
```
<p>Ο Black είναι καλύτερος. Στο δεύτερο inning:</p>
```
Evidence: As above.

OLD:
```
<li>Smith: 1 για 18</li>
<li>Jones: 6 για 60</li>
```
NEW:
```
<li>Black: 1 για 16 → 16 runs ανά wicket</li>
<li>White: 3 για 51 → 17 runs ανά wicket</li>
```
Evidence: 16/1=16, 51/3=17. «in the second innings they take 1 for 16 and 3 for 51 respectively».

OLD:
```
<p>Ξανά, ο Smith είναι πιο αποδοτικός (λιγότερα runs ανά wicket). Όμως συνολικά:</p>
```
NEW:
```
<p>Ξανά, ο Black είναι πιο αποδοτικός (λιγότερα runs ανά wicket). Όμως συνολικά:</p>
```
Evidence: As above.

OLD:
```
<p>Smith: 6 για 78 (1:13) και Jones: 9 για 117 (1:13)</p>
```
NEW:
```
<p>Black: 4 για 88 (22 runs ανά wicket) και White: 6 για 126 (21 runs ανά wicket)</p>
```
Evidence: 72+16=88, 3+1=4, 88/4=22; 75+51=126, 3+3=6, 126/6=21. «White with 6 for 126 clearly outscores Black with 4 for 88».

OLD:
```
<p>Το αποτέλεσμα είναι <strong>ίδιο</strong>! Κανείς δεν είναι καλύτερος συνολικά, παρότι ο Smith ήταν ανώτερος σε κάθε ξεχωριστή περίσταση.</p>
```
NEW:
```
<p>Το αποτέλεσμα <strong>αντιστρέφεται</strong>: συνολικά καλύτερος είναι ο White, παρότι ο Black ήταν ανώτερος σε κάθε inning χωριστά.</p>
```
Evidence: As above.

OLD:
```
Dr. Hoetzel
```
NEW:
```
Dr. Hoetzl
```
Evidence: Spelling in the article: «Dr Hoetzl of the N.S.W. Institute of Technology».

OLD:
```
<th>Πέρασαν Αγόρια</th>
```
NEW:
```
<th>Σύνολο Αγοριών</th>
```
Evidence: The column in the source is «Sat» (sat the exam), not «passed»: 102+98=200 and 155+45=200 are the 200 candidates of each hall. With «passed» the percentages would be 6/108=5.56% etc. and disagree with the totals 257 and 143. Source PDF read page by page: https://www.parabola.unsw.edu.au/sites/default/files/2025-05/vol13_no3_1.pdf (Parabola 13(3), 1977, Alan Fekete).

OLD:
```
<th>Πέρασαν Κορίτσια</th>
```
NEW:
```
<th>Σύνολο Κοριτσιών</th>
```
Evidence: Same.

OLD:
```
<tr><td>Hall A</td>
```
NEW:
```
<tr><td>Α</td>
```
Evidence: English in the Greek table.

OLD:
```
<tr><td>Hall B</td>
```
NEW:
```
<tr><td>Β</td>
```
Evidence: Same.

OLD:
```
<li>Στην Hall A: τα αγόρια αποτυγχάνουν λιγότερο (6.6% έναντι 7.1%)</li>
```
NEW:
```
<li>Στην αίθουσα Α τα αγόρια αποτυγχάνουν λιγότερο (5,9% έναντι 7,1%)</li>
```
Evidence: 6/102=5.882…%, 7/98=7.142…%. The 6.6% is a slip of the original article.

OLD:
```
<li>Στην Hall B: πάλι τα αγόρια φαίνονται καλύτερα (10.4% έναντι 11.6%)</li>
```
NEW:
```
<li>Στην αίθουσα Β πάλι τα αγόρια φαίνονται καλύτερα (11,6% έναντι 13,3%)</li>
```
Evidence: 18/155=11.612…%, 6/45=13.333…%; the article too has 11.6% and 13.3%.

OLD:
```
257 → 9.33%
```
NEW:
```
257 → 9,34%
```
Evidence: 24/257=9.3385…%.

OLD:
```
143 → 9.09%
```
NEW:
```
143 → 9,09%
```
Evidence: 13/143=9.0909…%.

OLD:
```
<strong>οι γυναίκες φαίνονται καλύτερες!</strong>
```
NEW:
```
<strong>τα κορίτσια φαίνονται καλύτερα!</strong>
```
Evidence: Same groups as in the table.

OLD:
```
περισσότερα αγόρια κάθισαν στην «δύσκολη» αίθουσα, άρα
```
NEW:
```
τα περισσότερα αγόρια (155 από τα 257) έγραψαν στη «δύσκολη» αίθουσα Β, ενώ τα περισσότερα κορίτσια (98 από τα 143) στην Α. Άρα
```
Evidence: From the table; the article’s possible explanation is a jackhammer outside Hall B.

OLD:
```
το συνολικό τους ποσοστό επηρεάστηκε δυσανάλογα.
```
NEW:
```
το συνολικό ποσοστό των αγοριών επιβαρύνθηκε περισσότερο.
```
Evidence: Clarity after the previous edit.

OLD:
```
<li>Η στατιστική <strong>δεν αποδεικνύει αιτιακές σχέσεις</strong> — δείχνει μόνο συσχετίσεις.</li>
```
NEW:
```
<li>Μια συσχέτιση στα δεδομένα <strong>δεν αποδεικνύει από μόνη της αιτιακή σχέση</strong>.</li>
```
Evidence: Overstated as a claim about all statistics.

OLD:
```
<p>Όπως έγραψε ο Fekete: <em>«Οι αριθμοί δεν ψεύδονται — αλλά μπορεί να ψεύδεται η οπτική μας πάνω τους.»</em></p>
```
NEW:
```
<p>Στο ίδιο συμπέρασμα καταλήγει και ο Fekete: τα δεδομένα δείχνουν συνδέσεις και πρέπει να ψάχνουμε από πού προέρχονται, αντί να υποθέτουμε αμέσως αιτιακή σχέση.</p>
```
Evidence: The quotation does not exist in the article (all 3 pages read). Real text: «we must be on the lookout for connections of this kind instead of assume a direct, causal link».


## 26 — Giffen
OLD:
```
<div class="separator" style="clear: both; text-align: justify;">
```
NEW:
```
<div style="text-align: justify;">
```
Evidence: The whole article stood inside a separator div (the theme splits it into columns).

OLD:
```
η ζήτηση τους μειώνεται
```
NEW:
```
η ζήτησή τους μειώνεται
```
Evidence: Accent.

OLD:
```
Έλλειψη υποκατάστατων
```
NEW:
```
Έλλειψη υποκαταστάτων
```
Evidence: Accent.

OLD:
```
Ο Σερ Ρόμπερτ Giffen παρατήρησε τον 19ο αιώνα ότι, στην Αγγλία και την Ιρλανδία, όταν αυξήθηκε η τιμή του <strong data-end="2375" data-start="2365">ψωμιού</strong>, οι φτωχές οικογένειες άρχισαν να καταναλώνουν <strong data-end="2443" data-start="2423">περισσότερο ψωμί</strong> και <strong data-end="2466" data-start="2448">λιγότερο κρέας</strong>.</p>
```
NEW:
```
Ο Alfred Marshall, στο βιβλίο του <em>Principles of Economics</em>, απέδωσε στον Sir Robert Giffen την εξής παρατήρηση: όταν ακριβαίνει το <strong>ψωμί</strong>, οι φτωχές οικογένειες περιορίζουν το κρέας και τρώνε <strong>περισσότερο ψωμί</strong>, γιατί παραμένει η φθηνότερη τροφή. Παλιότερα αναφερόταν ως παράδειγμα και η πατάτα στον μεγάλο λιμό της Ιρλανδίας, αλλά νεότερες μελέτες το αμφισβήτησαν.</p>
```
Evidence: The observation is known through Marshall, and Ireland concerns potatoes, not bread. Wikipedia raw «Giffen good»: «to whom Alfred Marshall attributed this idea»; Marshall 1895: «As Mr. Giffen has pointed out, a rise in the price of bread … they consume more, and not less of it»; potatoes: «Dwyer and Lindsay challenged this idea in their 1984 article», «later discredited by Sherwin Rosen … 1999».

OLD:
```
Σε ορισμένες περιοχές του αναπτυσσόμενου κόσμου, η αύξηση της τιμής του <strong data-end="2582" data-start="2572">ρυζιού</strong> ή των <strong data-end="2600" data-start="2589">πατατών</strong> έχει προκαλέσει <strong data-end="2641" data-start="2617">παρόμοια συμπεριφορά</strong>:<br data-end="2645" data-start="2642" />
οι οικογένειες μειώνουν την κατανάλωση πιο ακριβών τροφίμων και στρέφονται σε ακόμη <strong data-end="2754" data-start="2729">μεγαλύτερη κατανάλωση</strong> του βασικού αγαθού.</p>
```
NEW:
```
Οι Robert Jensen και Nolan Miller (2008) επιδότησαν την τιμή βασικών τροφίμων σε πολύ φτωχά νοικοκυριά δύο επαρχιών της Κίνας. Βρήκαν ισχυρές ενδείξεις συμπεριφοράς Giffen για το <strong>ρύζι</strong> στη Χουνάν και ασθενέστερες για το <strong>σιτάρι</strong> στην Κανσού. Γενικά, τα τεκμηριωμένα παραδείγματα είναι λίγα.</p>
```
Evidence: No evidence was named; «potatoes» is unsupported. Abstract (Europe PMC, PMID 21031158, AER 98(4)): «the first real-world evidence of Giffen behavior … Subsidizing the prices of dietary staples for extremely poor households in two provinces of China, we find strong evidence of Giffen behavior for rice in Hunan, and weaker evidence for wheat in Gansu». Wikipedia: «Evidence for the existence of Giffen goods has generally been limited».

OLD:
```
<p data-end="2896" data-start="2815">Στη μικροοικονομική, η ζήτηση ενός αγαθού επηρεάζεται από δύο κύριους παράγοντες:</p>
```
NEW:
```
<p>Ένα παράδειγμα με αριθμούς: κάποιος έχει 6 ευρώ την ημέρα και χρειάζεται τρία γεύματα. Το ψωμί κοστίζει 1 ευρώ το γεύμα και το γλυκό 4 ευρώ, που το προτιμά πάντα. Παίρνει 2 ψωμιά και 1 γλυκό: \(2\cdot 1+4=6\). Αν το ψωμί ακριβύνει στα 2 ευρώ, το γλυκό δεν χωρά πια, και αγοράζει 3 ψωμιά: \(3\cdot 2=6\). Η τιμή ανέβηκε και η ζήτηση για ψωμί ανέβηκε.</p>
<p>Στη μικροοικονομική, η επίδραση μιας αλλαγής τιμής στη ζήτηση χωρίζεται σε δύο μέρη:</p>
```
Evidence: The section «mathematical view» had no mathematics. Example from Wikipedia raw «Giffen good» (budget $6, bread $1, cake $4 → bread $2). Check: 2·1+1·4=6; at price 2, two breads + cake = 8 > 6, three breads = 6.

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mrow><mtext>Συνολικ</mtext><mover accent="true"><mtext>η</mtext><mo>ˊ</mo></mover><mtext>&nbsp;Επ</mtext><mover accent="true"><mtext>ι</mtext><mo>ˊ</mo></mover><mtext>δραση</mtext></mrow><mo>=</mo><mrow><mtext>Επ</mtext><mover accent="true"><mtext>ι</mtext><mo>ˊ</mo></mover><mtext>δραση&nbsp;Υποκατ</mtext><mover accent="true"><mtext>α</mtext><mo>ˊ</mo></mover><mtext>στασης</mtext></mrow><mo>+</mo><mrow><mtext>Επ</mtext><mover accent="true"><mtext>ι</mtext><mo>ˊ</mo></mover><mtext>δραση&nbsp;Εισοδ</mtext><mover accent="true"><mtext>η</mtext><mo>ˊ</mo></mover><mtext>ματος</mtext></mrow></mrow><annotation encoding="application/x-tex">\text{Συνολική Επίδραση} = \text{Επίδραση Υποκατάστασης} + \text{Επίδραση Εισοδήματος}</annotation></semantics></math></span></span></span>
```
NEW:
```
\[\begin{aligned}\text{συνολική επίδραση}={}&\text{επίδραση υποκατάστασης}\\&+\text{επίδραση εισοδήματος}\end{aligned}\]
```
Evidence: MathML with broken accents (Συνολικ + η + ˊ …) and too wide for 390 px.


## 27 — Λίντα
OLD:
```
alt="Γιατί όλοι κάνουν λάθος στο Παράδοξο της Λίντα: Το σφάλμα που ξεγελά ακόμη και μαθηματικούς"
```
NEW:
```
alt="Η Λίντα κρατά ζυγαριά ανάμεσα σε μια τράπεζα και στο φεμινιστικό σύμβολο, με τις ενδείξεις P(A) και P(A και B)"
```
Evidence: Image viewed.

OLD:
```
Μόνο το 15% των ανθρώπων βρίσκει τη σωστή απάντηση με την πρώτη προσπάθεια
```
NEW:
```
Στην έρευνα των Tversky και Kahneman μόνο το 15% περίπου απάντησε σωστά
```
Evidence: The 85% refers to the participants of one study, not to people in general; with another wording it drops: Wikipedia raw «Conjunction fallacy»: «Whereas previously 85% of participants gave the wrong answer …, in experiments done with this questioning the proportion of incorrect answers is dramatically reduced (to ~20%)».

OLD:
```
Έχει σπουδάσει φιλοσοφία και ενδιαφέρεται βαθιά για κοινωνικά θέματα, όπως η ισότητα και η δικαιοσύνη.
```
NEW:
```
Έχει σπουδάσει φιλοσοφία. Ως φοιτήτρια την απασχολούσαν έντονα οι διακρίσεις και η κοινωνική δικαιοσύνη.
```
Evidence: Original: «She majored in philosophy. As a student, she was deeply concerned with issues of discrimination and social justice, and also participated in anti-nuclear demonstrations.»

OLD:
```
Κατά τη διάρκεια των σπουδών της συμμετείχε ενεργά σε φεμινιστικές και αντιπυρηνικές εκστρατείες.
```
NEW:
```
Συμμετείχε επίσης σε αντιπυρηνικές διαδηλώσεις.
```
Evidence: The original has no feminist campaigns: adding them spoils the test.

OLD:
```
Δηλαδή, είναι πιο πιθανό <strong data-end="1948" data-start="1923">να είναι απλώς ταμίας</strong>, παρά να είναι <strong data-end="1990" data-start="1964">ταμίας και φεμινίστρια</strong> ταυτόχρονα.</p>
```
NEW:
```
Δηλαδή, το να είναι <strong>ταμίας</strong> (φεμινίστρια ή όχι) είναι τουλάχιστον τόσο πιθανό όσο το να είναι <strong>ταμίας και φεμινίστρια</strong>.</p>
```
Evidence: The formula gives ≤, not <, and statement 1 does not say «only» a teller. Same source: «the probabilities are at most equal».

OLD:
```
το να συμβούν και τα δύο μαζί είναι πάντα <strong data-end="2240" data-start="2221">λιγότερο πιθανό</strong>.
```
NEW:
```
το να συμβούν και τα δύο μαζί <strong data-end="2240" data-start="2221">δεν είναι ποτέ πιο πιθανό</strong> από το να βρέξει.
```
Evidence: P(A∩B) ≤ P(A).

OLD:
```
Είναι μια απόδειξη ότι ο ανθρώπινος εγκέφαλος <strong data-end="2444" data-start="2416">δεν σκέφτεται στατιστικά</strong>, αλλά <strong data-end="2466" data-start="2451">αφηγηματικά</strong>.
```
NEW:
```
Οι Tversky και Kahneman την εξήγησαν με την «αντιπροσωπευτικότητα»: κρίνουμε πόσο <strong data-end="2444" data-start="2416">μοιάζει</strong> η Λίντα με την περιγραφή, όχι πόσο πιθανή είναι η πρόταση. Δεν συμφωνούν όλοι. Ο Gerd Gigerenzer και άλλοι αποδίδουν μεγάλο μέρος του λάθους στη διατύπωση, και με ερώτηση για συχνότητες («πόσες από 100 γυναίκες…») τα λάθη έπεσαν στο 20% περίπου.
```
Evidence: Not a «proof»; explanation and criticism from Wikipedia raw: «representativeness heuristic»; «Critics such as Gerd Gigerenzer and Ralph Hertwig criticized the Linda problem on grounds such as the wording and framing»; «(to ~20%)».

OLD:
```
Ο Tversky και ο Kahneman — που τιμήθηκαν με το <strong data-end="2830" data-start="2809">Νόμπελ Οικονομίας</strong> — απέδειξαν ότι τέτοια λάθη είναι συστηματικά.
```
NEW:
```
Ο Tversky και ο Kahneman έδειξαν με πειράματα ότι τέτοια λάθη είναι συστηματικά. Ο Kahneman τιμήθηκε με το <strong data-end="2830" data-start="2809">Νόμπελ Οικονομίας</strong> το 2002, ενώ ο Tversky είχε πεθάνει το 1996.
```
Evidence: ERROR: Tversky never got the prize. nobelprize.org Economic Sciences 2002: laureates Daniel Kahneman, Vernon L. Smith; Wikipedia: Amos Tversky (1937–1996).

OLD:
```
Η ανθρώπινη κρίση <strong data-end="2924" data-start="2898">υποτιμά την πιθανότητα</strong> απλών γεγονότων και <strong data-end="2959" data-start="2945">υπερεκτιμά</strong> τις αφηγηματικές λεπτομέρειες.</p>
```
NEW:
```
Στο πρόβλημα αυτό η πιο λεπτομερής πρόταση φάνηκε στους περισσότερους πιο πιθανή, μόνο επειδή ταίριαζε καλύτερα με την περιγραφή.</p>
```
Evidence: General claim («underestimates the probability of simple events») without support; the text of the study says what the new sentence says.

OLD:
```
Αυτό το φαινόμενο επηρεάζει όχι μόνο
```
NEW:
```
Παρόμοια λάθη μπορεί να επηρεάζουν όχι μόνο
```
Evidence: Softened.

OLD:
```
<strong data-end="3258" data-start="3232">η πιθανότητα μειώνεται</strong> — ποτέ δεν αυξάνεται.
```
NEW:
```
<strong data-end="3258" data-start="3232">η πιθανότητα μειώνεται ή μένει ίδια</strong>, ποτέ δεν αυξάνεται.
```
Evidence: P(A∩B)=P(A) when A implies B.


## 29 — Γαλιλαίος
OLD:
```
alt="Το Παράδοξο του Γαλιλαίου: Όταν τα Άπειρα Δεν Συμπεριφέρονται Όπως Νομίζουμε"
```
NEW:
```
alt="Εικονογράφηση του Γαλιλαίου που γράφει με φτερό, δίπλα στο σύμβολο του απείρου"
```
Evidence: Image viewed.

OLD:
```
Ο Γαλιλαίος παρατήρησε ότι, αν συγκρίνουμε
```
NEW:
```
Στο βιβλίο του <em>Διάλογοι για δύο νέες επιστήμες</em> (1638) ο Γαλιλαίος παρατήρησε ότι, αν συγκρίνουμε
```
Evidence: Source and date missing. Wikipedia raw «Galileo's paradox»: «In his final scientific work, Two New Sciences» (orig-year 1638).

OLD:
```
Το σύνολο των τετραγώνων αριθμών:
```
NEW:
```
Το σύνολο των τετράγωνων αριθμών:
```
Evidence: Adjective accent, as elsewhere in the post.

OLD:
```
«Υπάρχουν περισσότερα φυσικοί αριθμοί από τετράγωνους αριθμούς»
```
NEW:
```
«Υπάρχουν περισσότεροι φυσικοί αριθμοί από τετράγωνους»
```
Evidence: Grammar.

OLD:
```
είναι <strong data-end="1406" data-start="1390">ένα προς ένα</strong> (bijection).
```
NEW:
```
είναι <strong data-end="1406" data-start="1390">ένα προς ένα και επί</strong> (αμφιμονοσήμαντη).
```
Evidence: bijection = one-to-one and onto.

OLD:
```
Άρα, το πλήθος των τετραγώνων και των φυσικών αριθμών είναι <strong data-end="1489" data-start="1482">ίσο</strong>.</p>
```
NEW:
```
Από αυτή την πλευρά, τα τετράγωνα δεν είναι λιγότερα από τους φυσικούς αριθμούς.</p><p>Ο ίδιος ο Γαλιλαίος δεν συμπέρανε ότι τα δύο πλήθη είναι ίσα. Κατέληξε ότι οι έννοιες «ίσο», «μεγαλύτερο» και «μικρότερο» δεν εφαρμόζονται στα άπειρα πλήθη, παρά μόνο στα πεπερασμένα.</p>
```
Evidence: His real conclusion was missing. Quoted in the article: «the attributes "equal", "greater", and "less", are not applicable to infinite, but only to finite, quantities».

OLD:
```
πρέπει να εγκαταλείψουμε την καθημερινή μας λογική.
```
NEW:
```
η εμπειρία μας από τα πεπερασμένα σύνολα δεν αρκεί.
```
Evidence: Logic is not abandoned.


## 31 — Get Off the Earth
OLD:
```
alt="Το Παράδοξο Παζλ του Sam Loyd: «Get Off The Earth»"
```
NEW:
```
alt="Το παζλ Get Off the Earth: δίσκος με την υδρόγειο που περιστρέφεται και φιγούρες γύρω της"
```
Evidence: Image viewed.

OLD:
```
από τον Αμερικανό Sam Loyd το 1898 και έγινε μια από τις μεγαλύτερες εμπορικές επιτυχίες του: πούλησε πάνω από
```
NEW:
```
από τον Αμερικανό Sam Loyd, που το κατοχύρωσε με δίπλωμα ευρεσιτεχνίας το 1896. Έγινε μια από τις μεγαλύτερες εμπορικές επιτυχίες του: λέγεται ότι κυκλοφόρησαν πάνω από
```
Evidence: Date wrong. MathWorld «Get Off the Earth Puzzle»: Loyd, U.S. Patent 563,778, July 14, 1896; the card itself speaks of a prize to be claimed in Sept. 1896. The 10 million appear only as «reportedly».

OLD:
```
</strong>. Το παζλ αποτελείται από δύο κομμάτια χαρτονιού που περιστρέφονται.
```
NEW:
```
</strong>. Το παζλ αποτελείται από έναν κυκλικό δίσκο που περιστρέφεται πάνω σε ένα σταθερό χαρτόνι.
```
Evidence: Only the disc turns. Wikipedia raw «Sam Loyd»: «a circular card connected to a cardboard backdrop with a pin, letting it rotate»; all 6 frames of the GIF checked.

OLD:
```
όταν περιστρέφεται το εξωτερικό κομμάτι,
```
NEW:
```
όταν περιστρέφεται ο εσωτερικός δίσκος,
```
Evidence: MathWorld: «turning an inner disk changes how fragments of people align across its boundary».

OLD:
```
Το παζλ εκμεταλλεύεται την <strong data-end="1053" data-start="1031">οπτική ψευδαίσθηση</strong> και την <strong data-end="1092" data-start="1062">έξυπνη γεωμετρική κατανομή</strong> των σχημάτων:
```
NEW:
```
Κανένας πολεμιστής δεν εξαφανίζεται. Αλλάζει ο τρόπος που ενώνονται τα κομμάτια τους:
```
Evidence: The old answer (outlines absorbed into the background) is wrong; next edits.

OLD:
```
Όταν ο εξωτερικός δίσκος περιστραφεί, οι πολεμιστές ανακατανέμονται.
```
NEW:
```
Κάθε πολεμιστής είναι κομμένος στα δύο από την άκρη του δίσκου: ένα μέρος του βρίσκεται πάνω στον δίσκο και το υπόλοιπο στο χαρτόνι.
```
Evidence: David Darling, daviddarling.info: «Parts of a number of men … are on each piece».

OLD:
```
Οι φιγούρες σχεδιάστηκαν με τέτοιο τρόπο ώστε τα περιγράμματα να «μοιράζονται» σημεία. Έτσι, με την ελάχιστη μετατόπιση, κάποιος πολεμιστής μπορεί να «απορροφηθεί» στο φόντο ή να «ξεχωρίσει» από αυτό.
```
NEW:
```
Όταν ο δίσκος στραφεί λίγο, τα κομμάτια ενώνονται με άλλα κομμάτια. Στη θέση με τις 12 φιγούρες, καθεμία έχει πάρει μια λεπτή φέτα από τη γειτονική της. Η 13η φιγούρα έχει μοιραστεί στις υπόλοιπες.
```
Evidence: Same page: «each of the 12 Chinamen gains a sliver of a Chinaman from his neighbor».

OLD:
```
Το τελικό αποτέλεσμα είναι ότι ο παρατηρητής μετρά άλλοτε 12 και άλλοτε 13 φιγούρες, χωρίς ποτέ να καταλάβει ότι πρόκειται για <strong data-end="1538" data-start="1517">ανακατανομή χώρου</strong> και όχι για πραγματική προσθαφαίρεση.
```
NEW:
```
Το συνολικό «υλικό» μένει ίδιο. Αν μια φιγούρα έχει κατά μέσο όρο μέγεθος \(a\) στη θέση των 13, στη θέση των 12 έχει \(\frac{13a}{12}\), δηλαδή είναι κατά \(\frac{1}{12}\) μεγαλύτερη. Η διαφορά είναι μικρή και δεν τη βλέπουμε εύκολα.
```
Evidence: Conservation: 13a = 12b, b = 13a/12.


## 32 — Σπόγγος του Menger
OLD:
```
Δείτε το <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Menger+Sponge&amp;bbid=7136655045781905113&amp;bpid=3102690569865103007" target="_blank">Menger Sponge</a> — ένα τρισδιάστατο φράκταλ που εντυπωσιάζει με τις ιδιότητές του. Στο παρακάτω animation παρουσιάζονται τα πρώτα 5 βήματα της κατασκευής του.
```
NEW:
```
Ο σπόγγος του Menger (Menger sponge) είναι ένα τρισδιάστατο φράκταλ που περιέγραψε ο Karl Menger το 1926. Χωρίζουμε έναν κύβο σε 27 ίσους κύβους και αφαιρούμε τον κεντρικό και τους 6 στα κέντρα των εδρών. Μένουν 20 κύβοι, και επαναλαμβάνουμε το ίδιο σε καθέναν. Η κινούμενη εικόνα δείχνει τα 5 πρώτα βήματα.
```
Evidence: The construction was not explained. Wikipedia raw: «20^n smaller cubes, each with a side length of (1/3)^n»; «in the 1926 construction». All 18 frames of the GIF checked: Level 0 to Level 5.

OLD:
```
alt="Μηδενικός Όγκος αλλά Άπειρη Επιφάνεια"
```
NEW:
```
alt="Τα στάδια 0 έως 5 της κατασκευής του σπόγγου του Menger"
```
Evidence: Image viewed.

OLD:
```
Το απίστευτο με αυτό το αντικείμενο είναι ότι:
```
NEW:
```
Για κύβο πλευράς 1 συμβαίνουν τα εξής:
```
Evidence: Hype; sets the unit for the formulas.

OLD:
```
η επιφάνεια του "σφουγγαριού" μεγαλώνει ολοένα και περισσότερο.<span>
```
NEW:
```
η επιφάνεια μεγαλώνει ολοένα και περισσότερο. Μετά από \(n\) βήματα είναι \(2\left(\frac{20}{9}\right)^n+4\left(\frac{8}{9}\right)^n\), δηλαδή \(6,\ 8,\ 13{,}04,\ 24{,}76,\dots\)<span>
```
Evidence: Wikipedia raw formula 2(20/9)^n+4(8/9)^n; script: 6.0, 8.0, 13.037…, 24.757….

OLD:
```
μέχρι που τείνει στο μηδέν!
```
NEW:
```
και τείνει στο μηδέν: μετά από \(n\) βήματα είναι \(\left(\frac{20}{27}\right)^n\).
```
Evidence: Same source; script: 1, 0.7407…, 0.5487….

OLD:
```
Στο μαθηματικό όριο αυτής της διαδικασίας, το Menger Sponge έχει την παράδοξη ιδιότητα να διαθέτει:
```
NEW:
```
Στο όριο της διαδικασίας, ο σπόγγος του Menger έχει:
```
Evidence: Language.

OLD:
```
<strong data-end="704" data-start="684">άπειρη επιφάνεια</strong>, αλλά
```
NEW:
```
<strong data-end="704" data-start="684">άπειρη επιφάνεια</strong>, με την έννοια ότι η επιφάνεια των διαδοχικών σταδίων ξεπερνά κάθε όριο, αλλά
```
Evidence: Precision: the formula concerns the stages.


## 33 — Άπειρο δώρο
OLD:
```
οπότε το άθροισμα<p></p>
```
NEW:
```
οπότε το άθροισμα των επιφανειών όλων των κύβων είναι<p></p>
```
Evidence: The sentence was then «το άθροισμα … αποτελεί την αρμονική σειρά».

OLD:
```
αποτελεί την <strong data-end="478" data-start="460">αρμονική σειρά</strong>, η οποία αποκλίνει. Άρα η συνολική επιφάνεια είναι
```
NEW:
```
Μέσα στην παρένθεση είναι η <strong data-end="478" data-start="460">αρμονική σειρά</strong>, η οποία αποκλίνει. Άρα η συνολική επιφάνεια είναι
```
Evidence: The sum is 6 times the harmonic series.

OLD:
```
<ul data-end="573" data-start="545">
```
NEW:
```
<p>Στον πύργο οι κύβοι ακουμπούν μεταξύ τους και ένα μέρος κάθε έδρας κρύβεται. Το συμπέρασμα δεν αλλάζει: μόνο οι τέσσερις πλαϊνές έδρες κάθε κύβου δίνουν \(4\left(1+\frac12+\frac13+\cdots\right)=\infty\).</p>
<ul data-end="573" data-start="545">
```
Evidence: The formula 6/n counts also the hidden contact faces; the four side faces alone have area 4/n, and Σ4/n diverges (harmonic).

OLD:
```
που συγκλίνει στο άπειρο. Άρα
```
NEW:
```
που αποκλίνει στο άπειρο, αφού \(\frac{1}{\sqrt n}\ge\frac1n\). Άρα
```
Evidence: ERROR: a series does not «converge to infinity». Comparison with the harmonic series.

OLD:
```
alt="🎁 Το Άπειρο Δώρο: Άπειρη Επιφάνεια – Πεπερασμένος Όγκος!"
```
NEW:
```
alt="Πύργος από κύβους που μικραίνουν, με τα αθροίσματα της επιφάνειας και του όγκου"
```
Evidence: Image viewed.


## DUP 17 b304
KEEP 5084333720825418911 (https://www.eisatopon.gr/2026/04/monty-hall.html, live 200) / DELETE 5817204180612228244 (#17).
Reason: #17 is the bare three-door problem with the 1/3–2/3 argument. The kept post has the same argument plus a case check and the 100-door version. #17 has no comments, an English title, and its language buttons do not work. The blog has further Greek posts on it (230835087316984264, 5792239045090265482, 692444785281086700, 7554425265821565774).

## DUP 19 pd5#44
KEEP 3574652091271605231 (pd5#44, 1 comment, text in LaTeX) / DELETE 1121871031284162243 (#19).
Reason: a bare picture with exactly the same «proof» (100−100, 10²−10², cancel 10−10, 20/10 = 2). pd5#44 only asks «Που βρίσκεται το λάθος;»: move the explanation written above for #19 there.

## DUP 23 28
KEEP 2607854324383900697 (#23) / DELETE 7294831119478820072 (#28).
Reason: same article twice, same title, same steps (ω, 1897, x+1, sets and proper classes), no comments on either. #23 is longer, with numbered steps and a table. #28 has nothing of its own; its picture is an unrelated logo with the misspelt word INIFINITY.

## TITLE 17: Το πρόβλημα του Monty Hall με τρεις πόρτες: Γιατί συμφέρει η αλλαγή;
## TITLE 18: Χάντρα σε σύρμα χωρίς τριβές: Ποια είναι η οριζόντια επιτάχυνσή της;
## TITLE 19: Πού είναι το λάθος στην «απόδειξη» ότι 0/0 = 2;
## TITLE 20: Παράδοξο του παππού και bootstrap: Αποκλείουν το ταξίδι στον χρόνο;
## TITLE 21: Παράδοξα στις εκλογές: Condorcet, May και το θεώρημα του Arrow
## TITLE 22: Η γάτα του Schrödinger: Τι ήθελε να δείξει το νοητικό πείραμα του 1935
## TITLE 23: Παράδοξο Burali-Forti: Γιατί δεν υπάρχει το σύνολο όλων των διατακτικών
## TITLE 24: Παράδοξο των δορυφόρων: Γιατί η αντίσταση του αέρα αυξάνει την ταχύτητα
## TITLE 25: Παράδοξο του Simpson: Δύο παραδείγματα από το κρίκετ και τις εξετάσεις
## TITLE 26: Παράδοξο του Giffen: Πότε η ακρίβεια αυξάνει τη ζήτηση ενός αγαθού;
## TITLE 27: Το πρόβλημα της Λίντα: Ταμίας ή ταμίας και φεμινίστρια;
## TITLE 28: Burali-Forti: Γιατί δεν υπάρχει μεγαλύτερος διατακτικός αριθμός
## TITLE 29: Παράδοξο του Γαλιλαίου: Είναι τα τετράγωνα λιγότερα από τους φυσικούς;
## TITLE 31: Παζλ «Get Off the Earth» του Sam Loyd: Πού πήγε ο 13ος πολεμιστής;
## TITLE 32: Σπόγγος του Menger: Μηδενικός όγκος και άπειρη επιφάνεια
## TITLE 33: Πύργος από κύβους πλευράς 1/√n: Άπειρη επιφάνεια, πεπερασμένος όγκος

## UNVERIFIED
- #31: the figure of 10 million copies. Sources repeat it («reportedly»), none gives a primary source; softened to «λέγεται».
- #24: «συντελεστής οπισθέλκουσας ≈ 2» was left as an approximation, not checked in a source.

## NOTES
- #18: the picture (a spiral of blue beads) has nothing to do with the problem; harmless decoration. A sketch of a curved wire with a bead would be better.
- #17 image: correct, 1 in 3 against 2 in 3. #33 image: the cubes are labelled √1, √2, …, meaning edge 1/√n; area and 2.61 are right (ζ(3/2)=2.61237…). #27 image: the inscription «P(A» lacks its bracket and «TRAPEZA» is in Latin letters. The other pictures are decorative.
- #24, #26, #27, #28, #29, #33 contain MathML/KaTeX markup; the OLD strings are taken from the raw content, so apply the edits BEFORE katex2tex. #26 replaces one whole formula.
- #18, #20, #21: working Greek/English toggle, keep the script. #21 needed ids on the buttons.
- #29 and pd3#12: same subject, different content (cubes, evens, Cantor’s hierarchy): keep both. #20 and pd4#48 (English, grandfather only): #20 covers it; decide in pd4. #25 and #35: different examples, keep both.
- pd4#38 and pd6#6 are the same video (youtube d1tn56vWU_g), one of them can go.
- pd4#21 ends with «το ζεύγος ΑΑ», but the question is about the gold pair ΧΧ: check in pd4.
- #30 was deleted already and skipped.
- #17, #18, #20, #21: the pictures have a fixed width (520–640 px) without max-width; the page overflows at 390 px unless the theme limits images. Check after publishing.

## DESC
- 17: Ο παίκτης διαλέγει μία από τρεις πόρτες, ο παρουσιαστής ανοίγει μια άδεια, και η λύση δείχνει ότι η αλλαγή διπλασιάζει την πιθανότητα νίκης.
- 18: Μια χάντρα γλιστρά σε σύρμα ύψους V(x): βρίσκουμε την οριζόντια επιτάχυνσή της και πώς πρέπει να κινηθεί το σύρμα για να γίνει −gV′(x).
- 19: Μια χειρόγραφη «απόδειξη» ότι 0/0 = 2 και η εξήγηση του λάθους: η απλοποίηση του 10−10 είναι διαίρεση με το μηδέν.
- 20: Δύο παράδοξα του ταξιδιού στον χρόνο, η αυτοακύρωση και το bootstrap, και τρεις απαντήσεις που έχουν προταθεί, σε ελληνικά και αγγλικά.
- 21: Ο κύκλος του Condorcet, το θεώρημα του May για δύο υποψηφίους και το θεώρημα του Arrow για τρεις ή περισσότερους, σε ελληνικά και αγγλικά.
- 22: Ο Schrödinger περιέγραψε τη γάτα στο κουτί για να δείξει πόσο παράξενο είναι να εφαρμόζουμε την κβαντική υπέρθεση σε καθημερινά αντικείμενα.
- 23: Τι είναι τα διατακτικά, γιατί το σύνολο όλων των διατακτικών οδηγεί σε αντίφαση και πώς το αποφεύγουν οι γνήσιες κλάσεις.
- 24: Η αντίσταση του αέρα χαμηλώνει την τροχιά ενός δορυφόρου και τον κάνει ταχύτερο: η εξήγηση με τη δυναμική και την κινητική ενέργεια.
- 25: Ο Black είναι καλύτερος σε κάθε inning αλλά χειρότερος συνολικά, και τα αγόρια αποτυγχάνουν λιγότερο σε κάθε αίθουσα αλλά περισσότερο στο σύνολο.
- 26: Τι είναι τα αγαθά Giffen, γιατί η ζήτησή τους ανεβαίνει μαζί με την τιμή και τι έδειξε η έρευνα των Jensen και Miller στην Κίνα.
- 27: Η Λίντα είναι πιθανότερο να είναι ταμίας ή ταμίας και φεμινίστρια; Το πρόβλημα των Tversky και Kahneman και η πλάνη της σύζευξης.
- 28: Γιατί το σύνολο όλων των διατακτικών αριθμών οδηγεί σε αντίφαση και πώς η διάκριση συνόλων και κλάσεων λύνει το πρόβλημα.
- 29: Οι τέλειοι τετράγωνοι φαίνονται λιγότεροι από τους φυσικούς, κι όμως αντιστοιχίζονται ένας προς έναν: τι είπε ο Γαλιλαίος και τι ο Cantor.
- 31: Όταν στρέφουμε τον δίσκο στο παζλ του Sam Loyd, οι 13 πολεμιστές γίνονται 12: η εξήγηση είναι ότι τα κομμάτια τους ξαναμοιράζονται.
- 32: Πώς κατασκευάζεται ο σπόγγος του Menger και γιατί στο όριο ο όγκος του μηδενίζεται ενώ η επιφάνειά του ξεπερνά κάθε όριο.
- 33: Κύβοι πλευράς 1/√n σχηματίζουν πύργο με άπειρο ύψος και άπειρη επιφάνεια, αλλά με συνολικό όγκο ζ(3/2), περίπου 2,61.
