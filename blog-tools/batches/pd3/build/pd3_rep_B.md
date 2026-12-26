# pd3 group B: posts 17–33 (deleted, skipped: 21 23 25 29)

## 17 — Τροχός του Αριστοτέλη (εξάγωνα)
OLD:
```
alt="🔍 Τι Είναι το Παράδοξο;"
```
NEW:
```
alt="Τροχός με δύο ομόκεντρους κύκλους σε ράγα, με τίτλο «Aristotle’s Paradox About Wheels»"
```
Evidence: Image 17_00 viewed; the alt was a copied heading.

OLD:
```
κάθε σημείο του εξωτερικού κύκλου διανύει μήκος τόξου: $s=Rθ$
```
NEW:
```
κάθε σημείο του εξωτερικού κύκλου διαγράφει ως προς το κέντρο τόξο μήκους: $s=R\theta$
```
Evidence: Rθ is the arc relative to the centre; relative to the ground the point moves on a cycloid (Wikipedia «Aristotle's wheel paradox», second solution: «Both Pb and Ps travel in a cycloid path»).

OLD:
```
<p data-end="2239" data-start="2175">Για μία πλήρη περιστροφή (<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>θ</mi><mo>=</mo><mn>2</mn><mi>π), το τόξο είναι: s=2πR</mi></mrow></semantics></math></span></span></p>
```
NEW:
```
<p>Για μία πλήρη περιστροφή είναι $\theta=2\pi$ και το τόξο έχει μήκος $s=2\pi R$.</p>
```
Evidence: Broken markup: Greek words and the closing parenthesis were inside the MathML element <mi>.

OLD:
```
το αντίστοιχο μήκος τόξου είναι: $s=r=2πR$
```
NEW:
```
το αντίστοιχο μήκος τόξου είναι $s=r\theta=2\pi r$,
```
Evidence: Error: with θ=2π the inner arc is rθ=2πr. «s=r=2πR» is false (r≠2πR) and contradicts the text above («Η περιφέρειά του είναι 2πr»).

OLD:
```
Όταν το εξωτερικό εξάγωνο κυλάει στο έδαφος, τα εσωτερικά εξάγωνα δεν κυλούν ανεξάρτητα. Αντίθετα, <strong data-end="2910" data-start="2898">σύρονται</strong> μαζί του. Έτσι, γίνεται φανερό ότι <strong data-end="3004" data-start="2946">η κίνηση των εσωτερικών μορφών δεν είναι καθαρά κύλιση</strong>, αλλά περιέχει ολίσθηση.
```
NEW:
```
Όταν το εξωτερικό εξάγωνο γυρίζει από πλευρά σε πλευρά, ένα εσωτερικό εξάγωνο δεν ακουμπά συνεχώς στη δική του ευθεία. <strong>Πηδά</strong> ένα μικρό διάστημα και ακουμπά ξανά με την επόμενη πλευρά του. Αυτά τα διαστήματα είναι τα κενά στις κόκκινες γραμμές του παραπάνω σχήματος. Αν το εξωτερικό εξάγωνο έχει πλευρά $a$ και το εσωτερικό $b$, κάθε κενό έχει μήκος $a-b$, και σε μια πλήρη περιστροφή $6b+6(a-b)=6a$. Το παράδειγμα είναι του Γαλιλαίου: όσο περισσότερες πλευρές έχει το πολύγωνο, τόσο μικρότερα γίνονται τα κενά.
```
Evidence: The old text said that the inner hexagon slides. Wikipedia «Aristotle's wheel paradox» (raw): «Galileo notices that the inner hexagon "jumps" a little space with each roll of the outer onto a new face … the little space that is "jumped" by the inner polygon becomes smaller and smaller». Image 17_01 shows the red lines with gaps. Each turn of 60° moves the figure by a, contact length b, gap a−b; 6b+6(a−b)=6a.

OLD:
```
όλα τα σημεία του τροχού διανύουν την ίδια οριζόντια απόσταση</strong>
```
NEW:
```
σε μια πλήρη περιστροφή όλα τα σημεία του τροχού μετατοπίζονται οριζόντια το ίδιο</strong>
```
Evidence: True only after a full turn: x(θ)=Rθ−ρ·sin(θ+φ), equal for all ρ, φ only when θ is a multiple of 2π.

OLD:
```
alt="⚙️ Η Εξήγηση: Κύλιση vs Ολίσθηση"
```
NEW:
```
alt="Τρία ομόκεντρα εξάγωνα: το εξωτερικό αφήνει συνεχή γραμμή, τα εσωτερικά γραμμές με κενά"
```
Evidence: Image 17_01 viewed.

## 19 — Ξενοδοχείο του Hilbert
OLD:
```
Κάθε λεωφορείο <em data-end="1883" data-start="1880">k</em> αντιστοιχίζεται στον <em data-end="1908" data-start="1905">k</em>-οστό πρώτο αριθμό <em data-end="1931" data-start="1927">pₖ</em>.
```
NEW:
```
Πρώτα αδειάζουμε δωμάτια: ο επισκέπτης του δωματίου <em>n</em> πηγαίνει στο δωμάτιο $2^n$. Κάθε λεωφορείο <em>k</em> αντιστοιχίζεται στον <em>k</em>-οστό <strong>περιττό</strong> πρώτο αριθμό <em>pₖ</em> (3, 5, 7, 11, …).
```
Evidence: The hotel is full, so without moving the old guests the rooms p^n are occupied. Wikipedia «Hilbert's paradox of the Grand Hotel» (raw), Prime powers method: «Send the guest in room i to room 2^i, then put the first coach's load in rooms 3^n, the second coach's load in rooms 5^n … p_c is the cth odd prime number».

OLD:
```
Κάθε φυσικός αριθμός έχει
```
NEW:
```
Κάθε φυσικός αριθμός μεγαλύτερος του 1 έχει
```
Evidence: The fundamental theorem of arithmetic is about integers > 1.

OLD:
```
τότε υπάρχει δωμάτιο για όλους — όσοι κι αν είναι.
```
NEW:
```
τότε υπάρχει δωμάτιο για όλους. Αυτό όμως δεν ισχύει για κάθε άπειρο πλήθος: αν έφταναν τόσοι επισκέπτες όσοι και οι πραγματικοί αριθμοί, δεν θα χωρούσαν, γιατί το σύνολο των πραγματικών αριθμών δεν είναι αριθμήσιμο.
```
Evidence: «όσοι κι αν είναι» is false for uncountable sets. Wikipedia «Countable set» (raw): «Georg Cantor showed that not all infinite sets are countably infinite. For example, the real numbers cannot be put into one-to-one correspondence with the natural numbers».

OLD:
```
<h2 data-end="2927" data-start="2905">Σύγχρονες Εφαρμογές</h2>
<h3 data-end="2961" data-start="2929">Πληροφορική και Αλγόριθμοι</h3>
<p data-end="3019" data-start="2962">Οι τεχνικές διαχείρισης του απείρου βρίσκουν εφαρμογή σε:</p>
<ul data-end="3140" data-start="3020">
<li data-end="3062" data-start="3020">
<p data-end="3062" data-start="3022"><strong data-end="3062" data-start="3022">Hashing και κατακερματισμό δεδομένων</strong></p>
</li>
<li data-end="3090" data-start="3063">
<p data-end="3090" data-start="3065"><strong data-end="3090" data-start="3065">Αλγορίθμους συμπίεσης</strong></p>
</li>
<li data-end="3140" data-start="3091">
<p data-end="3140" data-start="3093"><strong data-end="3114" data-start="3093">Διαχείριση μνήμης</strong> σε υπολογιστικά συστήματα</p>
</li>
</ul>
<h3 data-end="3184" data-start="3142">Θεωρία Συνόλων και Μαθηματική Λογική</h3>
<p data-end="3219" data-start="3185">Το παράδοξο του Hilbert ενέπνευσε:</p>
<ul data-end="3341" data-start="3220">
<li data-end="3262" data-start="3220">
<p data-end="3262" data-start="3222">Τη δημιουργία <strong data-end="3262" data-start="3236">αξιωματικών συστημάτων</strong></p>
</li>
<li data-end="3300" data-start="3263">
<p data-end="3300" data-start="3265">Την εξέλιξη της <strong data-end="3300" data-start="3281">θεωρίας συνόλων</strong></p>
</li>
<li data-end="3341" data-start="3301">
<p data-end="3341" data-start="3303">Τους <strong data-end="3341" data-start="3308">τυπικούς ορισμούς του απείρου</strong></p>
</li>
</ul>

```
NEW:
```
<h2>Από πού προέρχεται το παράδειγμα</h2>
<p style="text-align: justify;">Ο Χίλμπερτ παρουσίασε την ιδέα σε διάλεξή του το 1924–1925, με τίτλο «Über das Unendliche» («Για το άπειρο»). Η διάλεξη δημοσιεύτηκε μόλις το 2013. Το ξενοδοχείο έγινε γνωστό από το βιβλίο του George Gamow <em>One Two Three… Infinity</em> (1947).</p>
<p style="text-align: justify;">Η θεωρία συνόλων του Cantor και το πρώτο της αξιωματικό σύστημα, του Zermelo (1908), είναι παλαιότερα. Το ξενοδοχείο δεν τα ενέπνευσε: είναι ένας απλός τρόπος να εξηγηθούν.</p>

```
Evidence: The removed block claimed that the paradox «ενέπνευσε» axiomatic systems, set theory and the definitions of infinity: chronologically impossible. Wikipedia «Zermelo set theory» (raw): «as set out in a seminal paper in 1908»; the hotel: «introduced by David Hilbert in a 1924–1925 lecture "Über das Unendliche" [Published only in 2013] … popularized through George Gamow's 1947 book». Applications to hashing, compression and memory management: WebSearch found no source (see UNVERIFIED), so the section is removed.

OLD:
```
alt="Ένα Ξενοδοχείο με Άπειρα Δωμάτια: Το Παράδοξο του Hilbert"
```
NEW:
```
alt="Διάδρομος με σειρές από πόρτες που χάνονται στο βάθος"
```
Evidence: Image 19_00 viewed.

OLD:
```
alt="1. Το Αριθμήσιμο Άπειρο και η Παράδοξη Πληρότητα"
```
NEW:
```
alt="Κλειδιά δωματίων ξενοδοχείου με αριθμούς 203 έως 207"
```
Evidence: Image 19_01 viewed.

OLD:
```
alt="3. Η Μαγεία της Αντιστοίχισης"
```
NEW:
```
alt="Φωτογραφία του Ντάβιντ Χίλμπερτ, 1932"
```
Evidence: Photo identified by image matching, see NOTES.

## 20 — Λαχείο με αρμονική σειρά
OLD:
```
👉 1/3 δολάριο την επόμενη εβδομάδα,
```
NEW:
```
👉 1/3 δολάριο τη μεθεπόμενη,
```
Evidence: Two different payments were both «την επόμενη εβδομάδα».

OLD:
```
👉 1/4 δολάριο τη μεθεπόμενη...
```
NEW:
```
👉 1/4 δολάριο την εβδομάδα μετά από αυτή...
```
Evidence: Same.

OLD:
```
Το συνολικό ποσό είναι η άθροιση:
```
NEW:
```
Το συνολικό ποσό είναι το άθροισμα:
```
Evidence: Language: the sum, not the act of adding.

OLD:
```
<strong data-end="1589" data-start="1575">238 χρόνια</strong>
```
NEW:
```
<strong>237 χρόνια</strong>
```
Evidence: Script: H(n)>10 first at n = 12367 payments, i.e. 12366 weeks after the first = 236.9987 years (365.2425 days). 238 comes from 12367/52.

OLD:
```
χρειάζονται <strong data-end="1645" data-start="1628">15.000 χρόνια</strong>!
```
NEW:
```
χρειάζονται περίπου \(2{,}9\cdot 10^{41}\) χρόνια! Σε 15.000 χρόνια θα έχει πάρει συνολικά μόλις 14 δολάρια και 15 σεντς.
```
Evidence: Script (mpmath, 30 digits): H(n)=100 at n = exp(100−γ)−1/2 = 1.50926886221e+43 payments = 2.8925665e+41 years. After 15000 years (782663 payments) the sum is 14.147674.

## 22 — Καρυοθραύστης
OLD:
```
<strong data-end="447" data-start="442">Κ</strong>
```
NEW:
```
<strong>Καρυοθραύστης</strong>
```
Evidence: Both names begin with Κ, so «Κ» did not tell who speaks; the speakers alternate (question/answer), and the last line «Οπότε διαλέξτε έναν ακέραιο» belongs to the Καρυοθραύστης (image 22_00 shows him saying it).

OLD:
```
<strong data-end="538" data-start="533">Κ</strong>
```
NEW:
```
<strong>Κάρυος</strong>
```
Evidence: Both names begin with Κ, so «Κ» did not tell who speaks; the speakers alternate (question/answer), and the last line «Οπότε διαλέξτε έναν ακέραιο» belongs to the Καρυοθραύστης (image 22_00 shows him saying it).

OLD:
```
<strong data-end="554" data-start="549">Κ</strong>
```
NEW:
```
<strong>Καρυοθραύστης</strong>
```
Evidence: Both names begin with Κ, so «Κ» did not tell who speaks; the speakers alternate (question/answer), and the last line «Οπότε διαλέξτε έναν ακέραιο» belongs to the Καρυοθραύστης (image 22_00 shows him saying it).

OLD:
```
<strong data-end="664" data-start="659">Κ</strong>
```
NEW:
```
<strong>Κάρυος</strong>
```
Evidence: Both names begin with Κ, so «Κ» did not tell who speaks; the speakers alternate (question/answer), and the last line «Οπότε διαλέξτε έναν ακέραιο» belongs to the Καρυοθραύστης (image 22_00 shows him saying it).

OLD:
```
<strong data-end="744" data-start="739">Κ</strong>
```
NEW:
```
<strong>Καρυοθραύστης</strong>
```
Evidence: Both names begin with Κ, so «Κ» did not tell who speaks; the speakers alternate (question/answer), and the last line «Οπότε διαλέξτε έναν ακέραιο» belongs to the Καρυοθραύστης (image 22_00 shows him saying it).

OLD:
```
<strong data-end="947" data-start="942">Κ</strong>
```
NEW:
```
<strong>Κάρυος</strong>
```
Evidence: Both names begin with Κ, so «Κ» did not tell who speaks; the speakers alternate (question/answer), and the last line «Οπότε διαλέξτε έναν ακέραιο» belongs to the Καρυοθραύστης (image 22_00 shows him saying it).

OLD:
```
<strong data-end="975" data-start="970">Κ</strong>
```
NEW:
```
<strong>Καρυοθραύστης</strong>
```
Evidence: Both names begin with Κ, so «Κ» did not tell who speaks; the speakers alternate (question/answer), and the last line «Οπότε διαλέξτε έναν ακέραιο» belongs to the Καρυοθραύστης (image 22_00 shows him saying it).

OLD:
```
<strong data-end="1152" data-start="1147">Κ</strong>
```
NEW:
```
<strong>Κάρυος</strong>
```
Evidence: Both names begin with Κ, so «Κ» did not tell who speaks; the speakers alternate (question/answer), and the last line «Οπότε διαλέξτε έναν ακέραιο» belongs to the Καρυοθραύστης (image 22_00 shows him saying it).

OLD:
```
<strong data-end="1187" data-start="1182">Κ</strong>
```
NEW:
```
<strong>Καρυοθραύστης</strong>
```
Evidence: Both names begin with Κ, so «Κ» did not tell who speaks; the speakers alternate (question/answer), and the last line «Οπότε διαλέξτε έναν ακέραιο» belongs to the Καρυοθραύστης (image 22_00 shows him saying it).

OLD:
```
<strong data-end="1335" data-start="1330">Κ</strong>
```
NEW:
```
<strong>Κάρυος</strong>
```
Evidence: Both names begin with Κ, so «Κ» did not tell who speaks; the speakers alternate (question/answer), and the last line «Οπότε διαλέξτε έναν ακέραιο» belongs to the Καρυοθραύστης (image 22_00 shows him saying it).

OLD:
```
<strong data-end="1462" data-start="1457">Κ</strong>
```
NEW:
```
<strong>Καρυοθραύστης</strong>
```
Evidence: Both names begin with Κ, so «Κ» did not tell who speaks; the speakers alternate (question/answer), and the last line «Οπότε διαλέξτε έναν ακέραιο» belongs to the Καρυοθραύστης (image 22_00 shows him saying it).

OLD:
```
Ότι η πιθανότητα να διαλέξουμε το ένα ή το άλλο είναι το άθροισμα των πιθανοτήτων είτε;
```
NEW:
```
Ότι δηλαδή η πιθανότητα να διαλέξουμε το ένα ή το άλλο είναι το άθροισμα των δύο πιθανοτήτων;
```
Evidence: Broken machine translation. 1/10+1/10=2/10.

OLD:
```
να διαλέξουμε οποιονδήποτε από ένα σύνολο εναλλακτικών ακεραίων από το σύνολο όλων των ακεραίων είναι μηδέν;
```
NEW:
```
να διαλέξουμε κάποιον από μια ομάδα ακεραίων, αντί για έναν μόνο, είναι πάλι μηδέν;
```
Evidence: Unreadable translation («οποιονδήποτε από ένα σύνολο εναλλακτικών ακεραίων από το σύνολο όλων»).

OLD:
```
<span style="color: #990000;"><b>(Γκράχαμ Κλέβερλι, 2004)</b></span></p>
```
NEW:
```
<span style="color: #990000;"><b>(Γκράχαμ Κλέβερλι, 2004)</b></span></p>
<p style="text-align: justify;"><strong>Πού είναι το λάθος;</strong> Για δύο, τρεις ή οποιοδήποτε πεπερασμένο πλήθος ακεραίων, το άθροισμα των μηδενικών είναι πράγματι μηδέν. Ο Κάρυος όμως δέχτηκε το ίδιο για <em>όλους</em> τους ακεραίους μαζί. Αφού κάποιος ακέραιος θα επιλεγεί σίγουρα, η συνολική πιθανότητα πρέπει να είναι \(1\).</p>
<p style="text-align: justify;">Στη συνηθισμένη θεωρία πιθανοτήτων οι πιθανότητες προστίθενται και όταν οι περιπτώσεις είναι αριθμήσιμα άπειρες. Αν όλοι οι ακέραιοι είχαν την ίδια πιθανότητα \(p\), το άθροισμα θα ήταν \(0\) για \(p=0\) και άπειρο για \(p\gt 0\), ποτέ \(1\). Άρα <strong>δεν γίνεται να διαλέξουμε έναν ακέραιο έτσι ώστε όλοι να είναι εξίσου πιθανοί</strong>. Μπορούμε να διαλέξουμε έναν με άνισες πιθανότητες, π.χ. τον θετικό ακέραιο \(n\) με πιθανότητα \(\frac{1}{2^n}\), γιατί \(\frac12+\frac14+\frac18+\cdots=1\).</p>
```
Evidence: The resolution was missing. Proof: by countable additivity the total is Σp = 0 if p=0 and ∞ if p>0, never 1; Σ 2^(−n) = 1.

OLD:
```
alt="Διάλογος: Ο Κάρυος και ο Καρυοθραύστης"
```
NEW:
```
alt="Ένας καρυοθραύστης-στρατιώτης ζητά από έναν αμήχανο άνδρα να διαλέξει έναν ακέραιο"
```
Evidence: Image 22_00 viewed.

## 24 — Απόφθεγμα von Baeyer
OLD:
```
ένα συναρπαστικό μαθηματικό συμπέρασμα ενάντια στη συνηθισμένη κοινή λογική
```
NEW:
```
έναν πειστικό μαθηματικό συλλογισμό ενάντια στη συνηθισμένη κοινή λογική
```
Evidence: Original at https://libquotes.com/hans-christian-von-baeyer/quotes/science : «Paradox is the sharpest scalpel in the satchel of science. Nothing concentrates the mind as effectively, regardless of whether it pits two competing theories against each other, or theory against observation, or a compelling mathematical deduction against ordinary common sense.» compelling = πειστικός, not συναρπαστικός.

OLD:
```
-- Hans Christian von Baeyer, The new Language of Science
```
NEW:
```
Hans Christian von Baeyer, φυσικός, <i>Information: The New Language of Science</i>
```
Evidence: Wikipedia «Hans Christian von Baeyer» (raw): «Chancellor Professor of Physics at the College of William and Mary. His books include Information: The New Language of Science». The title was cut.

OLD:
```
alt="Το Παράδοξο: Το Αιχμηρό Νυστέρι της Επιστήμης"
```
NEW:
```
alt="Μαυροπίνακας γεμάτος σύμβολα με τη λέξη Paradox"
```
Evidence: Image 24_00 viewed.

## 26 — Matsuyama
OLD:
```
Καθώς τα τέσσερα όμοια τετράπλευρα περιστρέφονται γύρω από τα κέντρα τους, η συνολική επιφάνειά τους φαίνεται να αυξάνεται.
```
NEW:
```
Τέσσερα ίσα τετράπλευρα και ένα μικρό πορτοκαλί τετράγωνο σχηματίζουν ένα μεγάλο τετράγωνο. Καθένα από τα τετράπλευρα κάνει μισή στροφή γύρω από το κέντρο του και το μικρό τετράγωνο εξαφανίζεται, ενώ το μεγάλο φαίνεται ίδιο.
```
Evidence: All 16 frames of the GIF viewed: the four pieces turn by 180° (the yellow marks go from the outer to the inner corner), the small square is orange. Wikipedia «Missing square puzzle» (raw): «Mitsunobu Matsuyama's paradox uses four congruent quadrilaterals and a small square, which form a larger square. When the quadrilaterals are rotated about their centers they fill the space of the small square, although the total area of the figure seems unchanged.»

OLD:
```
</a></div>Τι απέγινε το κόκκινο τετράγωνο;</div>
```
NEW:
```
</a></div><p>Τι απέγινε το πορτοκαλί τετράγωνο;</p>
<p><strong>Εξήγηση.</strong> Τα δύο μεγάλα τετράγωνα δεν είναι ίσα: το δεύτερο είναι λίγο μικρότερο. Έστω \(S\) η πλευρά του πρώτου και \(\theta\) η γωνία που σχηματίζουν οι δύο απέναντι πλευρές κάθε τετραπλεύρου. Τότε το δεύτερο έχει πλευρά \(S\cos\theta\) και το μικρό τετράγωνο έχει πλευρά \(S\sin\theta\). Τα εμβαδά συμφωνούν:</p>
<p>\[S^2\cos^2\theta+S^2\sin^2\theta=S^2\]</p>
<p>Στο σχήμα η γωνία είναι περίπου \(5^\circ\). Αν το αρχικό τετράγωνο έχει πλευρά \(10\) cm, το τελικό έχει πλευρά περίπου \(9{,}96\) cm. Αυτή η διαφορά δύσκολα φαίνεται με το μάτι, αλλά αντιστοιχεί ακριβώς στο εμβαδόν του μικρού τετραγώνου, που έχει πλευρά περίπου \(0{,}87\) cm.</p></div>
```
Evidence: Derivation: in the second position the two cuts cross at the centre, each piece has inner sides S′/(2cosθ); after the half turn two of them make the outer side, so S = S′/cosθ. Wikipedia (raw): «the side of the new large square is a little smaller than the original one … the ratio of the two areas is given by sec²θ. For θ = 5°, this is approximately 1.00765». Angle in the picture: cut from (716,44) to (733,238) in the sheet, atan(17/194) = 5.01°. Script: 10cos5° = 9.9619, 10sin5° = 0.8716, squares 99.24039 + 0.75961 = 100.00000.

OLD:
```
alt="Το παράδοξο του Mitsunobu Matsuyama"
```
NEW:
```
alt="Τέσσερα τετράπλευρα και ένα μικρό πορτοκαλί τετράγωνο που εξαφανίζεται όταν τα τετράπλευρα περιστραφούν"
```
Evidence: GIF viewed.

## 27 — Τροχός του Αριστοτέλη (ταχύτητες)
OLD:
```
βρίσκεται στο βιβλίο <b>Προβλήματα - Μηχανικά</b> (η γνησιότητά του είναι αμφισβητούμενη).
```
NEW:
```
βρίσκεται στο αρχαίο έργο <b>Μηχανικά</b> (πρόβλημα 24). Το έργο αποδιδόταν στον Αριστοτέλη, αλλά σήμερα θεωρείται ευρέως ότι το έγραψε κάποιος μεταγενέστερος της σχολής του.
```
Evidence: Wikipedia «Aristotle's wheel paradox» (raw): «described in the Greek work Mechanica, traditionally attributed to Aristotle, but widely believed to have been written by a later member of his school … In the Aristotelian version it appears as "Problem 24"».

OLD:
```
Ας πούμε ότι ο μεγάλος τροχός έχει διάμετρο \( R_1 \) και ο μικρότερος \( R_2 \).
```
NEW:
```
Ας πούμε ότι ο μεγάλος τροχός έχει ακτίνα \( R_1 \) και ο μικρότερος \( R_2 \). Στην αρχή ο μεγάλος ακουμπά στο κάτω επίπεδο με το σημείο του \( A \) και ο μικρός στο πάνω επίπεδο με το σημείο του \( B \).
```
Evidence: Error: with perimeters 2πR₁, 2πR₂ (used below) R₁, R₂ are radii, not diameters. A and B were used without definition; they are not marked in image 27_00.

OLD:
```
(ίσες με την περιφέρεια του)
```
NEW:
```
(ίση με την περιφέρειά του)
```
Evidence: Grammar, accent.

OLD:
```
απόσταση ίση με την περιφέρεια του. Το οποίο
```
NEW:
```
απόσταση ίση με την περιφέρειά του. Αυτό
```
Evidence: Grammar, accent.

OLD:
```
\vec{V}_{AK} = -V_0 \cos\left( \frac{V_0 t}{R_1} \right) \hat{i} + V_0 \sin\left( \frac{V_0 t}{R_1} \right) \hat{j}.
```
NEW:
```
\begin{aligned}\vec{V}_{AK} = {}&-V_0 \cos\left( \frac{V_0 t}{R_1} \right) \hat{i}\\ &+ V_0 \sin\left( \frac{V_0 t}{R_1} \right) \hat{j}.\end{aligned}
```
Evidence: Layout for 390 px. Formula checked: position relative to K is (−R₁ sin φ, −R₁ cos φ), φ=V₀t/R₁; its derivative is (−V₀ cos φ, V₀ sin φ).

OLD:
```
\vec{V}_{BK} = -V_0 \frac{R_2}{R_1} \cos\left( \frac{V_0 t}{R_1} \right) \hat{i} + V_0 \frac{R_2}{R_1} \sin\left( \frac{V_0 t}{R_1} \right) \hat{j}.
```
NEW:
```
\begin{aligned}\vec{V}_{BK} = {}&-V_0 \frac{R_2}{R_1} \cos\left( \frac{V_0 t}{R_1} \right) \hat{i}\\ &+ V_0 \frac{R_2}{R_1} \sin\left( \frac{V_0 t}{R_1} \right) \hat{j}.\end{aligned}
```
Evidence: Layout; same check with radius R₂.

OLD:
```
\vec{V}_{AK} = V_0 - V_0 = 0 $$
```
NEW:
```
\vec{V}_{AK} = V_0\hat{i} - V_0\hat{i} = \vec{0} $$
```
Evidence: Vectors were set equal to numbers.

OLD:
```
$$ \vec{V}_B = \vec{V}_K + \vec{V}_{BK} = V_0 - V_0 \frac{R_2}{R_1} \neq 0 $$
```
NEW:
```
$$ \vec{V}_B = \vec{V}_K + \vec{V}_{BK} = V_0\left(1-\frac{R_2}{R_1}\right)\hat{i} \neq \vec{0} $$
```
Evidence: Same; nonzero because R₂ < R₁.

OLD:
```
alt="Το Παράδοξο του Τροχού του Αριστοτέλη"
```
NEW:
```
alt="Δύο ομόκεντροι τροχοί με κίτρινα και μαύρα τόξα και δύο παράλληλες ευθείες ίσου μήκους"
```
Evidence: Image 27_00 viewed.

## 30 — Συλλογή PDF
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><div style="text-align:center;margin:18px 0 0;">
```
NEW:
```
<p>Συλλογή του Θανάση Δρούγα (2021, 138 σελίδες, PDF στα ελληνικά) με πάνω από 100 σύντομα θέματα. Περιέχει ψευδοαποδείξεις όπως «2 = 3», «14 = 15» και «π = 3», γεωμετρικά σχήματα που ξεγελούν, και γνωστά παράδοξα: του κουρέα, των γενεθλίων, του Yablo, της Αγίας Πετρούπολης, του Simpson, του Parrondo και της Ωραίας Κοιμωμένης.</p>
<p>Σε αρκετά θέματα ζητείται να βρείτε εσείς το λάθος. Ένα μικρό δείγμα είναι η «απόδειξη» ότι \(-1=1\):</p>
<p>\[\begin{aligned}-1&=i\cdot i=\sqrt{-1}\,\sqrt{-1}\\ &=\sqrt{(-1)(-1)}=\sqrt{1}=1\end{aligned}\]</p>
<p>Το λάθος είναι στο τρίτο βήμα: η ιδιότητα \(\sqrt{a}\,\sqrt{b}=\sqrt{ab}\) ισχύει για \(a,b\ge 0\), όχι όταν και οι δύο αριθμοί είναι αρνητικοί.</p>
<div style="text-align: center;"><div style="text-align:center;margin:18px 0 0;">
```
Evidence: The post had no text, and the embed stood inside div.separator (layout rule). PDF downloaded (Drive, 200): 138 pages, dated 27 Dec 2021, «Δρούγας Θανασής», entries numbered to 107; titles read in the text layer: 3 «-1=1», 14 «2=3», 32 «Μια απόδειξη ότι 14=15», 37 «Θα δείξουμε ότι π=3», 31 κουρέα, 47 γενεθλίων, 46 Yablo, 44 Αγίας Πετρούπολης, 76 Simpson-Yule, 88 Parrondo, 94 Ωραίας Κοιμωμένης; entry 48 «Που είναι το λάθος;». Sample: (−1)(−1)=1, √1=1, while i·i=−1.

## 33 — Πεπερόνι
OLD:
```
"Νίκο, δεν μπορείς να μετράς τα ίδια πεπερόνι δύο φορές! Τα μέτρησες ήδη, είναι έξι συνολικά."
```
NEW:
```
"Νίκο, όταν μετράς ανάποδα, το «τέσσερα» είναι ο αριθμός που πήρε το τελευταίο πεπερόνι, όχι το πλήθος τους. Στη δεύτερη πίτσα είναι τρία, άρα έξι συνολικά."
```
Evidence: See the next item.

OLD:
```
Το λάθος του Νίκου είναι ότι μέτρησε τα πεπερόνι της δεύτερης πίτσας δύο φορές.
```
NEW:
```
Το λάθος του Νίκου είναι ότι πρόσθεσε έναν αριθμό σειράς σαν να ήταν πλήθος. Μετρώντας «έξι, πέντε, τέσσερα» είπε τρεις αριθμούς, άρα μέτρησε τρία πεπερόνι: \(3+3=6\), όχι \(3+4=7\). Όταν μετράμε, ο τελευταίος αριθμός δείχνει το πλήθος μόνο αν ξεκινήσουμε από το ένα.
```
Evidence: The explanation was wrong: counting the 3 pieces twice would give 3+3+3=9, not 7. The 7 comes from 3+4, where 4 is the label at which the backward count 6,5,4 stops; len([6,5,4]) = 3.

OLD:
```
να είμαστε προσεκτικοί όταν μετράμε και να μην μετράμε τα ίδια πράγματα δύο φορές.
```
NEW:
```
να είμαστε προσεκτικοί όταν μετράμε και να ξεχωρίζουμε τη σειρά από το πλήθος.
```
Evidence: Follows from the correction above.

OLD:
```
alt="Το παράδοξο των πεπερόνι"
```
NEW:
```
alt="Έξι πίτσες στη σειρά, σε δύο ομάδες των τριών"
```
Evidence: Image 33_00 viewed.

## DUP 18
KEEP 6124651301323977958 (https://www.eisatopon.gr/2025/09/23.html, «Το Παράδοξο των Γενεθλίων: Γιατί 23 Άτομα Αρκούν», live).
DELETE #18 (1417875968744898970, https://www.eisatopon.gr/2025/06/blog-post_214.html).
Reason: same question, same product 365/365·364/365·…·343/365, same values 0,4927 and 0,5073 (recomputed: 0.4927027657 and 0.5072972343, both correct) and the same «pairs» explanation; the newer post also has the 253 pairs, applications and proper LaTeX. #18 has nothing of its own and its formulas are broken over three lines. No comments.

## DUP 28 pd3#14
KEEP pd3#14 (3862186574601194244) and pd5#24 (2474656796468958338).
DELETE #28 (3940140157093699987, https://www.eisatopon.gr/2025/04/blog-post_78.html).
Reason: finite pieces, two equal balls and «not possible in the physical world» are all in the other two; #28 never mentions the Axiom of Choice and has wrong or empty sentences («άπειρα μικρά υποσύνολα», «χωρίς … κοπής», «αφηρημένος χώρος», «συνήθεις περιορισμοί της γεωμετρίας δεν ισχύουν»: the pieces move by ordinary rotations and translations). No comments. Its only own item is a live link; move it to pd5#24 or pd3#14: «Για την απόδειξη: <a href="http://www.math.ntua.gr/~sofia/dissertations/Kiouvrekis.pdf">Γ. Κιουβρέκης, Το παράδοξο του Banach–Tarski: προεκτάσεις και συνέπειες</a> (2008, 33 σελίδες, PDF)». Checked: 200, 33 pages, dated July 16, 2008.

## DUP 31
KEEP 1267084077562368619 (https://www.eisatopon.gr/2026/01/a-logarithmic-comedy-fake-proof-that-2.html, live, Greek/English).
DELETE #31 (5115841112836289304, https://www.eisatopon.gr/2025/04/3-2.html).
Reason: #31 is a bare picture. It shows (1/2)³ < (1/2)², log(1/2)³ < log(1/2)², 3log(1/2) < 2log(1/2), 3 < 2. The kept post has the same argument written from the other side, (1/2)² > (1/2)³ to 2 > 3, with the error explained: log(1/2) = −0.30103 < 0, so dividing by it reverses the inequality. No comments.

## DUP 32
KEEP 3162621211130161811 (https://www.eisatopon.gr/2023/12/blog-post_512.html, live) and 6233878552579514673 (https://www.eisatopon.gr/2026/08/nash.html, live).
DELETE #32 (480505968829089678, https://www.eisatopon.gr/2025/04/blog-post_92.html).
Reason: #32 is a short text without numbers. The first kept post has Flood, Dresher, RAND 1950, Tucker's name and worked sentences (0, 1, 5, 20 years); the second has the payoff table, the dominant strategy and the Nash equilibrium. #32 also explains the choice only by «fear» and misses the point that confessing is better whatever the other does. No comments.

## IMG 20: μέσα στα συννεφάκια και στο δελτίο υπάρχουν λατινικά ή λάθος γράμματα: «POΣO» αντί «ΠΟΣΟ» και «ΑΑΧΕΙΟ» αντί «ΛΑΧΕΙΟ», ενώ το «*ΑΠΕΙΡΟ*» έχει αστερίσκους. Η σειρά 1 + 1/2 + 1/3 + 1/4 … είναι σωστή. Πρέπει να γράφει «ΜΑ… ΕΙΝΑΙ ΑΥΤΟ ΟΝΤΩΣ ΑΠΕΙΡΟ ΧΡΗΜΑΤΙΚΟ ΠΟΣΟ;» και «ΛΑΧΕΙΟ».
## IMG 22: το συννεφάκι γράφει «Διαλέξτε ένα ακέραιο»· το σωστό είναι «Διαλέξτε έναν ακέραιο».
## IMG 33: δείχνει έξι ολόκληρες πίτσες (τρεις και τρεις), ενώ η ιστορία έχει δύο πίτσες με τρία πεπερόνι η καθεμία. Πρέπει να δείχνει δύο πίτσες με τρία πεπερόνι, αριθμημένα 1–3 και 4–6.


## TITLE 17: Παράδοξο του τροχού του Αριστοτέλη: Κύλιση, ολίσθηση και τα εξάγωνα του Γαλιλαίου
## TITLE 18: Παράδοξο των γενεθλίων: Πόσο πιθανό είναι δύο από 23 μαθητές να έχουν ίδια γενέθλια;
## TITLE 19: Ξενοδοχείο του Hilbert: Πώς χωρούν άπειρα λεωφορεία με τη βοήθεια των πρώτων αριθμών
## TITLE 20: Λαχείο με άπειρο έπαθλο: Σε πόσα χρόνια η αρμονική σειρά δίνει 100 δολάρια;
## TITLE 22: Διαλέξτε έναν ακέραιο στην τύχη: Μπορούν όλοι να είναι εξίσου πιθανοί;
## TITLE 24: Ο φυσικός von Baeyer για το παράδοξο: «Το πιο αιχμηρό νυστέρι» της επιστήμης
## TITLE 26: Παράδοξο του Matsuyama: Πού πήγε το μικρό τετράγωνο ανάμεσα στα τέσσερα τετράπλευρα;
## TITLE 27: Τροχός του Αριστοτέλη: Απόδειξη με ταχύτητες ότι ο μικρός τροχός ολισθαίνει
## TITLE 28: Παράδοξο Banach–Tarski: Από μία σφαίρα δύο ίδιες με πεπερασμένα κομμάτια
## TITLE 30: Παράδοξα και ψευδοαποδείξεις: Συλλογή με πάνω από 100 θέματα (PDF)
## TITLE 31: Λογάριθμοι και η «απόδειξη» ότι 3 < 2: Ποιο βήμα είναι λάθος;
## TITLE 32: Δίλημμα του φυλακισμένου: Γιατί ομολογούν και οι δύο, ενώ τους συμφέρει η σιωπή;
## TITLE 33: Τρία και τρία πεπερόνι, αλλά ο Νίκος βρίσκει επτά: Πού είναι το λάθος στο μέτρημα;


## UNVERIFIED
- #22: the author «Γκράχαμ Κλέβερλι, 2004». Two WebSearch queries (English wording of the dialogue, Graham Cleverley, nutcracker) and the Futility Closet search gave nothing. Left as it is.
- #19: applications of the hotel to hashing, compression and memory management. One WebSearch query found no source; the section is removed.
- #24: quote confirmed on libquotes; the book page (p. 204 according to an aggregator) was not seen in the book.

## NOTES
- #19: the photo IS Hilbert, not Freud. SIFT matching against the MacTutor gallery (https://mathshistory.st-andrews.ac.uk/Biographies/Hilbert/pictdisplay/): 45 matches with Hilbert_1932.jpeg, at most 10 with any other file there. The caption is right. The date 1932 in the new alt comes from that file name.
- #19 against pd1#37 (published) and pd3#5: keep. #19 has the prime-power method in full; pd1#37 only mentions it, pd3#5 is about uncountably many guests.
- #17, #27 against pd1#48 (published, interactive): keep all. #17 has the hexagons, #27 the proof with velocities. pd5#20 (one GeoGebra picture, no text, 9139642446519400494) looks like a later DUP of this cluster: the group of pd5 should check it.
- #26: the same GIF and a short explanation without numbers are inside the published post 5746114210302451065 (end of the article). I propose KEEP, because with the edits #26 has the angle, both sides and the areas, which the other lacks, and it is the only post under the name Matsuyama. If you want one post only, delete #26.
- #30: the PDF is a text by its author with 107 numbered entries (some numbers repeated); its content was not checked entry by entry. In the Drive file the credits joke about the «επιστημονική επιμέλεια».
- #20: the harmonic values for 1, 10 and 80 years are 4.56, 6.84 and 8.91 dollars, if a longer example is wanted.

## DESC
- 17: Δύο ομόκεντροι κύκλοι κάνουν μαζί μια πλήρη στροφή και προχωρούν το ίδιο, αν και έχουν άλλη περιφέρεια. Η εξήγηση με κύλιση, ολίσθηση και εξάγωνα.
- 18: Υπολογίζουμε βήμα βήμα την πιθανότητα να έχουν δύο τουλάχιστον από 23 μαθητές τα ίδια γενέθλια και βλέπουμε γιατί ξεπερνά το 50%.
- 19: Ένα γεμάτο ξενοδοχείο με άπειρα δωμάτια δέχεται έναν, άπειρους ή άπειρα λεωφορεία επισκεπτών. Οι τρεις μέθοδοι και η ιστορία του παραδείγματος.
- 20: Ένα λαχείο πληρώνει 1, 1/2, 1/3, 1/4 δολάρια και συνεχίζει για πάντα. Το άθροισμα δεν έχει όριο, αλλά μεγαλώνει εξαιρετικά αργά.
- 22: Ένας διάλογος για την πιθανότητα να διαλέξουμε έναν αριθμό από όλους τους ακεραίους, και το σημείο όπου ο συλλογισμός χάνει.
- 24: Ένα απόσπασμα του φυσικού Hans Christian von Baeyer για το τι προσφέρουν τα παράδοξα στην επιστήμη, από το βιβλίο του για την πληροφορία.
- 26: Τέσσερα ίσα τετράπλευρα περιστρέφονται και ένα μικρό τετράγωνο εξαφανίζεται. Κινούμενο σχήμα και εξήγηση με τη γωνία και τα εμβαδά.
- 27: Το παράδοξο των δύο ομόκεντρων τροχών από τα Μηχανικά και μια λύση με ταχύτητες: μόνο ο ένας μπορεί να κυλά χωρίς ολίσθηση.
- 28: Μια σφαίρα χωρίζεται σε πεπερασμένα κομμάτια που σχηματίζουν δύο ίδιες σφαίρες. Τι λέει το θεώρημα και γιατί δεν εφαρμόζεται στην ύλη.
- 30: Συλλογή του Θανάση Δρούγα σε PDF 138 σελίδων, με ψευδοαποδείξεις, γεωμετρικές απάτες και γνωστά παράδοξα από τα μαθηματικά και τη λογική.
- 31: Ξεκινάμε από μια σωστή ανισότητα με δυνάμεις του 1/2, παίρνουμε λογαρίθμους και καταλήγουμε στο 3 < 2. Ποιο βήμα δεν επιτρέπεται;
- 32: Δύο ύποπτοι ανακρίνονται χωριστά και διαλέγουν αν θα ομολογήσουν ή θα σιωπήσουν. Πώς η ατομική λογική συγκρούεται με το κοινό συμφέρον.
- 33: Ο μικρός Νίκος μετρά τα πεπερόνι σε δύο πίτσες, πρώτα κανονικά και μετά ανάποδα, και τα έξι γίνονται επτά. Ποιο είναι το λάθος του;
