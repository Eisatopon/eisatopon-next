# ar6 group A: posts 0–24

## DUP ar6#7 5548126597386864647 2071067001222274112
KEEP ar6#7, DELETE the live-done post 2071067001222274112 «Κοραλλιογενείς ύφαλοι και υπερβολική γεωμετρία». Same subject and structure (logistic model, hyperbolic plane, Taimiņa 1997). ar6#7 has the formula of the circumference, the Crochet Coral Reef project and sources; the other has none of these and gives an unsupported biological explanation of the shapes.

## DUP ar6#9 6297478464775735628 3112376371168967256
KEEP the live post 3112376371168967256 «Ιστορία του αριθμού e: Από τον ανατοκισμό του Bernoulli στο σύμβολο του Euler», DELETE ar6#9: same story (Bernoulli 1683, limit), much shorter, with an AI «portrait» and an advertisement block for a quiz.

## DUP ar6#12 3608133606250414620 ar6#10 8021919636375876226
KEEP ar6#12, DELETE ar6#10: same subject (e in growth processes); its example with bacteria and dN/dt = kN is moved into ar6#12 by an edit (both languages).

## DUP ar6#12 3608133606250414620 ar6#11 8951574938579413513
KEEP ar6#12, DELETE ar6#11: a generic summary of e with nothing of its own; its only picture is wrong (it states (1+1/1000000)^1000000 = 2,718281; python gives 2.71828046909…).

## DUP ar6#17 6789219191270830987 ar6#16 3909212352509331721
KEEP ar6#17, DELETE ar6#16: both explain E = mc². ar6#16 adds only the calculation for 1 kg (moved into ar6#17 by an edit) and an empty comparison «Einstein with pencil / AI in nanoseconds», with an AI picture of Einstein at a laptop.

## DUP 1854580804604341466 ar6#22 8371194642626674071
KEEP the live post 1854580804604341466 «Johannes Kepler — Όταν άφησε την Αστρονομία για να σώσει τη μητέρα του», DELETE ar6#22: same story; the kept one has the correct details (1615 accusation, 14 months in custody, release October 1621), and the three laws have their own live post 6755649368602596666. ar6#22 says «έναν χρόνο» and «one of the very few saved», without source.

No other duplicates start in this range: ar6#0/#2/#6, ar6#13 (maximum product), ar6#20, ar6#23, ar6#24 have their own angle; ar6#4 is about the equation, ar5#15 about the life of d’Alembert.

## 0 — Δx και dx

OLD:
```
διαφορικές εξισώσεις και υπολογιστικές προσομοιώσεις
```
NEW:
```
εξισώσεις διαφορών και υπολογιστικές προσομοιώσεις
```
Evidence: A finite step Δx belongs to difference equations; differential equations contain dx, as the text itself says two lines below. https://mathworld.wolfram.com/DifferenceEquation.html

OLD:
```
alt="Δx vs dx: Διακριτό vs Συνεχές"
```
NEW:
```
alt="Χειρόγραφη ερώτηση: είναι το Δf/Δx ίσο με το df/dx;"
```
Evidence: Seen in the picture 00_00.jpg.

## 1 — Μαθηματικά f(x), Φυσική f′(x), Χημεία f″(x), Βιολο

OLD:
```
alt="Colorful infographic showing mathematics, physics, chemistry and biology with f(x) and its derivatives"
```
NEW:
```
alt="Τέσσερις λωρίδες: Mathematics f(x), Physics f′(x), Chemistry f″(x), Biology f‴(x)"
```
Evidence: Greek alt; seen in 01_00.jpg.

## 2 — Ρυθμός μεταβολής και παράγωγος

OLD:
```
<span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">x</span></span></span>
```
NEW:
```

```
Evidence: Leftover KaTeX copy: the letter x was printed twice («xx»).

OLD:
```
η παράγωγος της διαδρομής δείχνει πόσο γρήγορα επιταχύνεις!
```
NEW:
```
η παράγωγος του ύψους ως προς την οριζόντια απόσταση είναι η κλίση του δρόμου. Όσο πιο απότομη είναι, τόσο μεγαλύτερη είναι η επιτάχυνση!
```
Evidence: The derivative of the profile y(x) is the slope tan θ, not the acceleration; without friction a = g·sin θ, which increases with the slope.

OLD:
```
ποια είναι η ταχύτητά του τη χρονική στιγμή <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi><mo>=</mo><mn>2</mn></mrow></semantics></math></span></span>;</div><p></p>
```
NEW:
```
ποια είναι η ταχύτητά του τη χρονική στιγμή <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi><mo>=</mo><mn>2</mn></mrow></semantics></math></span></span>;</div><p></p>
<details><summary>Απάντηση</summary><p>\(s'(t)=2t+3\), άρα \(s'(2)=2\cdot 2+3=7\). Με το \(s\) σε μέτρα και το \(t\) σε δευτερόλεπτα, η ταχύτητα είναι 7 m/s.</p></details>
```
Evidence: Exercise had no answer. ar6A_calc.py prints «2: v(2)= 7».

OLD:
```
alt="Κατανόηση του Ρυθμού Μεταβολής: Πώς η Παράγωγος Μας Βοηθά"
```
NEW:
```
alt="Δύο καμπύλες, μπλε και κόκκινη, πάνω σε πλέγμα και ο τίτλος «Ρυθμός Μεταβολής»"
```
Evidence: Seen in 02_00.jpg.

## 3 — Carl Jacobi

OLD:
```
ήταν ένας **πρωτοπόρος που εισήγαγε νέες ιδέες**
```
NEW:
```
ήταν ένας <strong>πρωτοπόρος που εισήγαγε νέες ιδέες</strong>
```
Evidence: Raw markdown asterisks visible in the page.

OLD:
```
**ελλειπτικές συναρτήσεις**
```
NEW:
```
<strong>ελλειπτικές συναρτήσεις</strong>
```
Evidence: Raw markdown asterisks.

OLD:
```
ήταν ένας **μεταμορφωτικός στοχαστής**, ένας άνθρωπος που
```
NEW:
```
ήταν ένας άνθρωπος που
```
Evidence: Raw markdown asterisks and the literal translation «μεταμορφωτικός στοχαστής».

OLD:
```
Παρά τις δυσκολίες που αντιμετώπισε λόγω της οικονομικής κατάστασης της οικογένειάς του, 
κατάφερε να συνεχίσει την ακαδημαϊκή του πορεία και σύντομα εξελίχθηκε σε μια από τις 
μεγάλες φυσιογνωμίες της ευρωπαϊκής μαθηματικής κοινότητας.
```
NEW:
```
Ο πατέρας του ήταν τραπεζίτης και η οικογένεια ευημερούσε. Το 1821 μπήκε στο Πανεπιστήμιο του Βερολίνου,
όπου μελέτησε σε μεγάλο βαθμό μόνος του τον Lagrange και άλλους κορυφαίους μαθηματικούς. Σύντομα εξελίχθηκε σε μια από τις
μεγάλες φυσιογνωμίες της ευρωπαϊκής μαθηματικής κοινότητας.
```
Evidence: MacTutor: «His father, Simon Jacobi, was a banker and his family were prosperous»; «Jacobi entered the University of Berlin in 1821 … had to study on his own reading the works of Lagrange and other leading mathematicians». (He lost his money in a bankruptcy only much later.) https://mathshistory.st-andrews.ac.uk/Biographies/Jacobi/

OLD:
```
Δεν υπάρχει σύγχρονο πεδίο —από τη γεωμετρία μέχρι τα machine learning μοντέλα μεταβολής μεταβλητών— 
που να μη χρησιμοποιεί τον Jacobian.
```
NEW:
```
Τον συναντάμε από τη γεωμετρία και τις πιθανότητες μέχρι τη μηχανική ρευστών και τα μοντέλα μηχανικής μάθησης
που βασίζονται σε αλλαγή μεταβλητών.
```
Evidence: «There is no modern field that does not use it» is an overstatement; the new list is that of the English version of the post.

OLD:
```
μέσα από το 
<strong>στοχαστικό κριτήριο Jacobi</strong>
```
NEW:
```
μέσα από τον
<strong>«τελευταίο πολλαπλασιαστή» (last multiplier)</strong>
```
Evidence: No «stochastic criterion of Jacobi» exists. Wikipedia: «His theory of the last multiplier is treated in Vorlesungen über Dynamik, edited by Alfred Clebsch (1866)». https://en.wikipedia.org/wiki/Carl_Gustav_Jacob_Jacobi

OLD:
```
Οι ιδέες του οδήγησαν αργότερα στη διατύπωση της αρχής Jacobi–Hamilton στη μηχανική.
```
NEW:
```
Στη μηχανική, το όνομά του φέρει η εξίσωση Hamilton–Jacobi.
```
Evidence: Wikipedia: «fundamental contributions in the study of differential equations and to classical mechanics, notably the Hamilton–Jacobi theory». https://en.wikipedia.org/wiki/Carl_Gustav_Jacob_Jacobi

OLD:
```
Στην αφηρημένη άλγεβρα, ο Jacobi εισήγαγε τη θεμελιώδη σχέση:
```
NEW:
```
Μελετώντας διαφορικές εξισώσεις, ο Jacobi απέδειξε για τις αγκύλες Poisson μια ταυτότητα που δημοσιεύτηκε το 1862, μετά τον θάνατό του. Την ίδια ταυτότητα ικανοποιεί και το εξωτερικό γινόμενο διανυσμάτων:
```
Evidence: Wikipedia, Jacobi identity: «He derived the Jacobi identity for Poisson brackets in his 1862 paper on differential equations»; «The cross product a×b and the Lie bracket operation [a,b] both satisfy the Jacobi identity». https://en.wikipedia.org/wiki/Jacobi_identity

OLD:
```
His abilities quickly surpassed the traditional curriculum, and despite economic difficulties,  
he pursued an academic career that made him a central figure of European mathematics.
```
NEW:
```
His father was a banker and the family was prosperous. He entered the University of Berlin in 1821, studied Lagrange
and other masters largely on his own, and became a central figure of European mathematics.
```
Evidence: Same source as in the Greek version (MacTutor).

OLD:
```
Jacobi made major contributions to differential equations through criteria of integrability  
and formulations that later led to the Hamilton–Jacobi principle — 
a cornerstone of classical mechanics.
```
NEW:
```
Jacobi made major contributions to differential equations, among them his theory of the last multiplier,
and to classical mechanics, where the Hamilton–Jacobi equation bears his name.
```
Evidence: Same source as in the Greek version (Wikipedia). There is no «Hamilton–Jacobi principle».

OLD:
```
In abstract algebra, Jacobi introduced the identity:
```
NEW:
```
While studying differential equations, Jacobi proved an identity for Poisson brackets, published in 1862 after his death. The cross product of vectors satisfies the same identity:
```
Evidence: Same source as in the Greek version.

OLD:
```
alt="Carl Gustav Jacob Jacobi – The Mathematician Who Transformed Elliptic Functions and Modern Algebra"/>
```
NEW:
```
alt=""/>
```
Evidence: Decorative 20-pixel flag: the alt text (the whole English title) was shown/read inside the button.

OLD:
```
alt="Carl Gustav Jacob Jacobi – The Mathematician Who Transformed Elliptic Functions and Modern Algebra - Εικόνα 2"/>
```
NEW:
```
alt=""/>
```
Evidence: Same.

OLD:
```
alt="Portrait of Carl Gustav Jacob Jacobi with mathematical formulas."
```
NEW:
```
alt="Προσωπογραφία του Carl Gustav Jacob Jacobi και πέντε τύποι: η μέθοδος Jacobi, η ορίζουσα Jacobi, η γωνία περιστροφής, η αγκύλη Lie και η ταυτότητα Jacobi"
```
Evidence: Seen in 03_00.jpg; the five formulas are correct.

OLD:
```
<h2>Carl Gustav Jacob Jacobi: Ο Μαθηματικός που Μετέτρεψε την Ανάλυση και την Άλγεβρα</h2>
```
NEW:
```
<h2>Carl Gustav Jacob Jacobi: Ο μαθηματικός των ελλειπτικών συναρτήσεων</h2>
```
Evidence: «Μετέτρεψε την Ανάλυση» is not Greek for «reshaped».

OLD:
```
Στις μερικές παραγώγους, το όνομα του Jacobi εμφανίζεται στον γνωστό 
<strong>προσδιοριστή Jacobi</strong> (Jacobian determinant).
```
NEW:
```
Στις μερικές παραγώγους, το όνομα του Jacobi εμφανίζεται στη γνωστή 
<strong>ορίζουσα Jacobi</strong> (Jacobian determinant).
```
Evidence: The Greek term for determinant is «ορίζουσα».

OLD:
```
Ο προσδιοριστής αυτός περιγράφει πώς αλλάζει ο όγκος
```
NEW:
```
Η ορίζουσα αυτή περιγράφει πώς αλλάζει (τοπικά) ο όγκος
```
Evidence: Same.

OLD:
```
<h3>Ο προσδιοριστής Jacobi και ο μετασχηματισμός συναρτήσεων</h3>
```
NEW:
```
<h3>Η ορίζουσα Jacobi και η αλλαγή συντεταγμένων</h3>
```
Evidence: Same.

## 4 — Η εξίσωση της δονούμενης χορδής

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjKfkNFtjDyJDPE1Zn5DhsR_pzrGcvqP9Q69wh0IJCEHFhvl6fSplbup_a-OKzV017TJdFuf_P6yayFffkTJcMbULgK5Pm7xlu6bABjMZFcjeBU8ITgtnXa7HiLqkU87Pw9yEwSidA2d9Nm-XIGVuJv3z_2LjfxIv_JguGs-2zC2ivrqwSbn7yl7ga9aJI/s1672/%CE%9D%CF%84%CE%B1%CE%BB%CE%B1%CE%BC%CF%80%CE%AD%CF%81_%20%CE%97%20%CE%B5%CE%BE%CE%AF%CF%83%CF%89%CF%83%CE%B7%20%CF%84%CF%89%CE%BD%20%CE%BA%CF%85%CE%BC%CE%AC%CF%84%CF%89%CE%BD.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img alt="Ιστορική επιστημονική απεικόνιση 16:9 αφιερωμένη στον Γάλλο μαθηματικό και φυσικό Jean le Rond d’Alembert (1717–1783). Στα αριστερά εμφανίζεται το πορτρέτο του, ενώ στο κέντρο μια δονούμενη χορδή βιολιού συνοδεύεται από δύο φωτεινά κύματα, μπλε και πορτοκαλί, που διαδίδονται σε αντίθετες κατευθύνσεις. Στο επάνω μέρος παρουσιάζονται η μερική διαφορική εξίσωση του κύματος και η λύση d’Alembert, ενώ στο φόντο απεικονίζονται ρεύματα ανέμου και ανεμόμυλοι. Η σύνθεση συνδυάζει την επιστημονική ατμόσφαιρα του Διαφωτισμού με σύγχρονα μαθηματικά γραφικά και το λογότυπο eisatopon.gr κάτω δεξιά." border="0" data-original-height="941" data-original-width="1672" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjKfkNFtjDyJDPE1Zn5DhsR_pzrGcvqP9Q69wh0IJCEHFhvl6fSplbup_a-OKzV017TJdFuf_P6yayFffkTJcMbULgK5Pm7xlu6bABjMZFcjeBU8ITgtnXa7HiLqkU87Pw9yEwSidA2d9Nm-XIGVuJv3z_2LjfxIv_JguGs-2zC2ivrqwSbn7yl7ga9aJI/s1600/%CE%9D%CF%84%CE%B1%CE%BB%CE%B1%CE%BC%CF%80%CE%AD%CF%81_%20%CE%97%20%CE%B5%CE%BE%CE%AF%CF%83%CF%89%CF%83%CE%B7%20%CF%84%CF%89%CE%BD%20%CE%BA%CF%85%CE%BC%CE%AC%CF%84%CF%89%CE%BD.png" /></a></div>
```
NEW:
```
<div style="margin:18px auto;max-width:560px;"><svg viewBox="0 0 400 292" role="img" aria-label="Πάνω, ένα ύψωμα της χορδής τη στιγμή μηδέν. Κάτω, δύο υψώματα με το μισό ύψος, που απομακρύνονται αριστερά και δεξιά." xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:100%;height:auto;"><text x="200" y="22" font-family="Arial,sans-serif" font-size="15" text-anchor="middle" fill="#263238">t = 0: το αρχικό σχήμα φ(x)</text><polyline points="10,130.0 14,130.0 18,130.0 22,130.0 26,130.0 30,130.0 34,130.0 38,130.0 42,130.0 46,130.0 50,130.0 54,130.0 58,130.0 62,130.0 66,130.0 70,130.0 74,130.0 78,130.0 82,130.0 86,130.0 90,130.0 94,130.0 98,130.0 102,130.0 106,130.0 110,129.9 114,129.9 118,129.8 122,129.6 126,129.3 130,128.8 134,128.2 138,127.1 142,125.6 146,123.6 150,120.8 154,117.2 158,112.6 162,107.1 166,100.6 170,93.3 174,85.4 178,77.4 182,69.6 186,62.5 190,56.6 194,52.5 198,50.3 202,50.3 206,52.5 210,56.6 214,62.5 218,69.6 222,77.4 226,85.4 230,93.3 234,100.6 238,107.1 242,112.6 246,117.2 250,120.8 254,123.6 258,125.6 262,127.1 266,128.2 270,128.8 274,129.3 278,129.6 282,129.8 286,129.9 290,129.9 294,130.0 298,130.0 302,130.0 306,130.0 310,130.0 314,130.0 318,130.0 322,130.0 326,130.0 330,130.0 334,130.0 338,130.0 342,130.0 346,130.0 350,130.0 354,130.0 358,130.0 362,130.0 366,130.0 370,130.0 374,130.0 378,130.0 382,130.0 386,130.0 390,130.0" fill="none" stroke="#263238" stroke-width="3"></polyline><text x="200" y="168" font-family="Arial,sans-serif" font-size="15" text-anchor="middle" fill="#263238">Λίγο αργότερα: δύο κύματα με το μισό ύψος</text><polyline points="10,250.0 14,250.0 18,250.0 22,250.0 26,249.9 30,249.8 34,249.7 38,249.5 42,249.3 46,248.8 50,248.2 54,247.3 58,246.1 62,244.5 66,242.5 70,240.0 74,237.0 78,233.5 82,229.7 86,225.7 90,221.7 94,217.9 98,214.7 102,212.2 106,210.5 110,210.0 114,210.5 118,212.2 122,214.7 126,217.9 130,221.7 134,225.7 138,229.7 142,233.5 146,237.0 150,240.0 154,242.5 158,244.5 162,246.1 166,247.3 170,248.2 174,248.8 178,249.3 182,249.5 186,249.7 190,249.8 194,249.9 198,250.0" fill="none" stroke="#e07b00" stroke-width="3"></polyline><polyline points="202,250.0 206,249.9 210,249.8 214,249.7 218,249.5 222,249.3 226,248.8 230,248.2 234,247.3 238,246.1 242,244.5 246,242.5 250,240.0 254,237.0 258,233.5 262,229.7 266,225.7 270,221.7 274,217.9 278,214.7 282,212.2 286,210.5 290,210.0 294,210.5 298,212.2 302,214.7 306,217.9 310,221.7 314,225.7 318,229.7 322,233.5 326,237.0 330,240.0 334,242.5 338,244.5 342,246.1 346,247.3 350,248.2 354,248.8 358,249.3 362,249.5 366,249.7 370,249.8 374,249.9 378,250.0 382,250.0 386,250.0 390,250.0" fill="none" stroke="#1565c0" stroke-width="3"></polyline><path d="M140 190 H80 M90 183 L80 190 L90 197" fill="none" stroke="#e07b00" stroke-width="3"></path><path d="M260 190 H320 M310 183 L320 190 L310 197" fill="none" stroke="#1565c0" stroke-width="3"></path><text x="105" y="278" font-family="Arial,sans-serif" font-size="16" text-anchor="middle" fill="#b86200">½ φ(x + t)</text><text x="295" y="278" font-family="Arial,sans-serif" font-size="16" text-anchor="middle" fill="#1565c0">½ φ(x − t)</text></svg></div>
```
Evidence: The picture is an AI-made portrait of a real person with an invented document («Essai sur le Calcul intégral, 1747» is not the title of any of the two 1747 works named in the text; MacTutor lists «Réflexions sur la cause générale des vents» and the article on vibrating strings), and its two waves have different heights and shapes, although the formula splits φ into two equal halves. The SVG is computed from ½φ(x+t) and ½φ(x−t), φ a Gaussian bump. https://mathshistory.st-andrews.ac.uk/Biographies/DAlembert/

OLD:
```
Από τη δεκαετία του 1760, ο d’Alembert και ο Euler άρχισαν πλέον να μελετούν τέτοιες εξισώσεις όχι μόνο ως εργαλεία της Φυσικής αλλά και ως αυτοτελή μαθηματικά αντικείμενα. :chatgpt-content-reference{index="6"}
```
NEW:
```
Ο Euler διέκρινε τη δύναμη των νέων μεθόδων και τις ανέπτυξε σύντομα πολύ περισσότερο από τον ίδιο τον d’Alembert.
```
Evidence: Removes the visible residue «:chatgpt-content-reference{index="6"}» and the date «1760s», for which no accessible source was found; MacTutor: «Euler, however, saw the power of the methods introduced by d’Alembert and soon developed these far further than had d’Alembert». https://mathshistory.st-andrews.ac.uk/Biographies/DAlembert/

## 5 — Δέκα μέθοδοι επίλυσης διαφορικών εξισώσεων

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhJ25QN2xVK_5WyQSpeVQ7baLnTgytMNiQA_lq5sd1SAThhYgnhBKK1oqRGMwQaENXAGbDHIjt4wjvMNJhjTFRj_DXRZWQYzR1NHHspAwCEjQ7km281ZQALV0vvvM6r1Bq9UYBRjR44isHCZydRj5gCTKsBj_OUGOQOyIdTkfRap0zyp84SQqa9rmlkl0k/s1564/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="1062" data-original-width="1564" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhJ25QN2xVK_5WyQSpeVQ7baLnTgytMNiQA_lq5sd1SAThhYgnhBKK1oqRGMwQaENXAGbDHIjt4wjvMNJhjTFRj_DXRZWQYzR1NHHspAwCEjQ7km281ZQALV0vvvM6r1Bq9UYBRjR44isHCZydRj5gCTKsBj_OUGOQOyIdTkfRap0zyp84SQqa9rmlkl0k/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" /></a></div>
```
NEW:
```

```
Evidence: AI-made picture with faults: «La lace transforms» (missing p), «dx/dx», «x = 1/x», «dy/dx = g(y» without bracket. The text lists the same ten methods. The picture had no alt.

OLD:
```
μετατρέπει τις διαφορικές εξισώσεις σε 
```
NEW:
```
μετατρέπει τις γραμμικές διαφορικές εξισώσεις με σταθερούς συντελεστές σε 
```
Evidence: Only linear equations with constant coefficients become algebraic; with coefficients containing t, the transform gives a differential equation in s (L{t f} = −F′(s)). https://mathworld.wolfram.com/LaplaceTransform.html

OLD:
```
εφαρμόζουμε την <strong data-end="2818" data-start="2790">αντίστροφη μετασχημάτιση
```
NEW:
```
εφαρμόζουμε τον <strong data-end="2818" data-start="2790">αντίστροφο μετασχηματισμό
```
Evidence: Greek term.

OLD:
```
Οι μαθητές και ερευνητές
```
NEW:
```
Οι φοιτητές και οι ερευνητές
```
Evidence: These methods are taught at university level.

## 6 — Τι είναι οι διαφορικές εξισώσεις και πού χρησιμοπο

OLD:
```
. Η εξίσωση λέει: η ταχύτητα παραμένει σταθερή.
```
NEW:
```
. Η εξίσωση λέει: η ταχύτητα παραμένει σταθερή. Λύσεις της είναι όλες οι συναρτήσεις \(y=70x+c\). Αν στην αρχή η απόσταση είναι μηδέν, τότε \(c=0\) και παίρνουμε τη δική μας \(y=70x\).
```
Evidence: Integration of dy/dx = 70: y = 70x + c; y(0) = 0 gives c = 0.

OLD:
```
alt="🔍 Τι είναι οι Διαφορικές Εξισώσεις και σε τι χρησιμεύουν;"
```
NEW:
```
alt="Μαυροπίνακας με τη διαφορική εξίσωση d²f/dx² = x² − 2 και τις συνθήκες f(0) = 0, f(3) = 2"
```
Evidence: Seen in 06_00.jpg.

OLD:
```
alt="🚗 Ένα απλό παράδειγμα: Οδήγηση με σταθερή ταχύτητα"
```
NEW:
```
alt="Τυπωμένη σελίδα με τη διαφορική εξίσωση d²y/dt² + dy/dt + y = u και μια γραφική παράσταση"
```
Evidence: Seen in 06_01.jpg.

## 7 — Κοράλλια και υπερβολική γεωμετρία

OLD:
```
Εντυπωσιακός υποθαλάσσιος κοραλλιογενής ύφαλος που μεταμορφώνεται σε πολύχρωμες πλεκτές υπερβολικές επιφάνειες, αναδεικνύοντας τη σχέση των φυσικών σχημάτων των κοραλλιών με τη μη ευκλείδεια γεωμετρία και το έργο της μαθηματικού Daina Taimiņa.
```
NEW:
```
Κοραλλιογενής ύφαλος με πολύχρωμα πλεκτά μοντέλα υπερβολικών επιφανειών ανάμεσα στα κοράλλια (ψηφιακή εικόνα)
```
Evidence: Alt text says what is seen.

## 8 — Λογάριθμοι στα οικονομικά

OLD:
```
<span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">t</span></span></span>
```
NEW:
```

```
Evidence: Leftover KaTeX copy: the letter t was printed twice («tt»).

OLD:
```
Μικρές μεταβολές εμφανίζονται πιο ευδιάκριτα
```
NEW:
```
Ίσες ποσοστιαίες μεταβολές εμφανίζονται με ίσο ύψος
```
Evidence: log(1,1·x) − log x = log 1,1 for every x: equal ratios give equal distances. Small changes of large values are not easier to see.

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>2</mn><mo>=</mo><msup><mi>e</mi><mrow><mn>0,05</mn><mi>t</mi></mrow></msup><mo>⇒</mo><mi>ln</mi><mo>⁡</mo><mo stretchy="false">(</mo><mn>2</mn><mo stretchy="false">)</mo><mo>=</mo><mn>0,05</mn><mi>t</mi><mo>⇒</mo><mi>t</mi><mo>=</mo><mfrac><mrow><mi>ln</mi><mo>⁡</mo><mo stretchy="false">(</mo><mn>2</mn><mo stretchy="false">)</mo></mrow><mn>0,05</mn></mfrac><mo>≈</mo><mfrac><mn>0,6931</mn><mn>0,05</mn></mfrac><mo>≈</mo><mn>13,86 έτη</mn></mrow></semantics></math></span></span></span>
```
NEW:
```
<div>\[\begin{aligned}2&=e^{0{,}05t}\\ \ln 2&=0{,}05\,t\\ t&=\frac{\ln 2}{0{,}05}\approx\frac{0{,}6931}{0{,}05}\approx 13{,}86\ \text{έτη}\end{aligned}\]</div>
```
Evidence: One line with four equalities is wider than a 390 px phone; same content in three lines. ln2/0.05 = 13.862943611198904.

OLD:
```
alt="🔍 Η Έννοια των Λογάριθμων και η Χρήση τους στα Οικονομικά"
```
NEW:
```
alt="Μαύρος πίνακας με τη λέξη Log και τις βασικές ιδιότητες των λογαρίθμων"
```
Evidence: Seen in 08_00.jpg.

## 12 — Ο αριθμός e σε τόκους, ψύξη τσαγιού, ραδιενέργεια 

OLD:
```
<h2>The story of e: Το πιο “ήσυχο” νούμερο που κυβερνά τον κόσμο</h2>
```
NEW:
```
<h2>Η ιστορία του e: Ένας αριθμός πίσω από κάθε εκθετική μεταβολή</h2>
```
Evidence: Leftover English and an overstatement in the Greek heading.

OLD:
```
Είναι σαν ένας “αόρατος νόμος” που εμφανίζεται κάθε φορά που κάτι
    <b>αλλάζει συνεχώς</b>:
    το χρήμα, η θερμοκρασία, τα βακτήρια, η ραδιενέργεια, ακόμη και το σχήμα ενός σχοινιού.
```
NEW:
```
Εμφανίζεται κάθε φορά που κάτι
    <b>αλλάζει με ρυθμό ανάλογο προς την ποσότητα που υπάρχει ήδη</b>:
    το χρήμα, η διαφορά θερμοκρασίας, τα βακτήρια, η ραδιενέργεια. Τον συναντάμε ακόμη και στο σχήμα ενός σχοινιού.
```
Evidence: Not every continuous change is exponential (e.g. y = 70t); the text itself gives the right condition in the next section.

OLD:
```
<b>Αυτό δεν είναι γραμμική αύξηση… είναι “χιονοστιβάδα”.</b>
  </p>
```
NEW:
```
<b>Αυτό δεν είναι γραμμική αύξηση… είναι “χιονοστιβάδα”.</b>
  </p>

  <p>
    Παράδειγμα: ένας πληθυσμός βακτηρίων διπλασιάζεται κάθε 20 λεπτά.
    Ο ρυθμός μεταβολής είναι ανάλογος του πληθυσμού, \(\frac{dN}{dt}=kN\), άρα \(N=N_0\,e^{kt}\).
    Από το \(e^{20k}=2\) βρίσκουμε \(k=\frac{\ln 2}{20}\approx 0{,}0347\) ανά λεπτό.
  </p>
```
Evidence: The one example of the deleted ar6#10, moved here. ln2/20 = 0.03465735902799726 (python).

OLD:
```
<b>It’s not linear growth—it’s a snowball effect.</b>
  </p>
```
NEW:
```
<b>It’s not linear growth—it’s a snowball effect.</b>
  </p>

  <p>
    Example: a population of bacteria doubles every 20 minutes.
    The rate of change is proportional to the population, \(\frac{dN}{dt}=kN\), so \(N=N_0\,e^{kt}\).
    From \(e^{20k}=2\) we get \(k=\frac{\ln 2}{20}\approx 0.0347\) per minute.
  </p>
```
Evidence: English version of the same paragraph.

OLD:
```
It is the hidden law behind anything that changes continuously:
    money, temperature, bacteria, radioactivity, and even the shape of a hanging rope.
```
NEW:
```
It appears whenever something changes at a rate proportional to the amount already present:
    money, temperature differences, bacteria, radioactivity. We even meet it in the shape of a hanging rope.
```
Evidence: Same as in Greek.

OLD:
```
<b>κατενάριο</b> (catenary)
```
NEW:
```
<b>αλυσοειδή καμπύλη</b> (catenary)
```
Evidence: Greek term for catenary: αλυσοειδής.

OLD:
```
<b>Πηγή:</b> Το άρθρο βασίστηκε στο βίντεο:
    <a href="https://youtu.be/McPZvt6v7m4" rel="noopener" target="_blank">The story of e</a>.
```
NEW:
```
<b>Πηγή:</b> Το άρθρο βασίστηκε στη διάλεξη του Robin Wilson
    <a href="https://youtu.be/McPZvt6v7m4" rel="noopener" target="_blank">The story of e</a> (Gresham College, βίντεο).
```
Evidence: https://youtu.be/McPZvt6v7m4 (oEmbed title: «the story of e, professor robin wilson», channel The Gresham Archive)

OLD:
```
<b>Source:</b> Based on the video:
    <a href="https://youtu.be/McPZvt6v7m4" rel="noopener" target="_blank">The story of e</a>.
```
NEW:
```
<b>Source:</b> Based on Robin Wilson’s lecture
    <a href="https://youtu.be/McPZvt6v7m4" rel="noopener" target="_blank">The story of e</a> (Gresham College, video).
```
Evidence: https://youtu.be/McPZvt6v7m4 (oEmbed title: «the story of e, professor robin wilson», channel The Gresham Archive)

OLD:
```
alt="Exponential Growth, Interest, Cooling, and the Most Important Number in Nature"
```
NEW:
```
alt="Μεγάλο κόκκινο e πάνω σε δεκαδικά ψηφία του αριθμού και η φράση The Story of a Number"
```
Evidence: Seen in 12_00.jpg.

## 13 — Αριθμός e

OLD:
```
είναι ένας <b>άρρητος</b> (δεν γράφεται ως κλάσμα)
```
NEW:
```
είναι <b>άρρητος</b> (δεν γράφεται ως κλάσμα ακεραίων)
```
Evidence: Every number e = e/1 is a fraction; the definition needs integers.

OLD:
```
is <b>irrational</b> (it cannot be written as a fraction)
```
NEW:
```
is <b>irrational</b> (it cannot be written as a fraction of integers)
```
Evidence: Same.

OLD:
```
Ένα πολύ έξυπνο σημείο από το κείμενο της εικόνας είναι το εξής:
```
NEW:
```
Ο e εμφανίζεται και στο εξής πρόβλημα:
```
Evidence: No picture with such a text is in the post.

OLD:
```
One brilliant idea in the scanned excerpt is this:
```
NEW:
```
The number e also appears in this problem:
```
Evidence: Same: there is no scanned excerpt.

OLD:
```
Η θεωρία (και ο λογισμός) δείχνουν κάτι εκπληκτικό:
    <b>το καλύτερο είναι τα μέρη να έχουν μέγεθος όσο γίνεται πιο κοντά στο e</b>.
```
NEW:
```
Ο λογισμός δείχνει ότι
    <b>το γινόμενο μεγιστοποιείται όταν τα μέρη έχουν μέγεθος κοντά στο e</b>: το πλήθος τους είναι ένας από τους δύο ακεραίους γύρω από το πηλίκο του αριθμού με το e.
```
Evidence: ar6A_calc.py: for S = 3.00…59.99 the best number of parts is always one of the two integers around S/e (0 exceptions), but the rule «part size closest to e» fails in 173 of 5700 cases, e.g. S = 3.9: one part gives 3.9, two parts 1.95² = 3.8025 although 1.95 is closer to e.

OLD:
```
Δηλαδή το \( 10 / e \approx 3.678 \),
    άρα επιλέγουμε περίπου <b>4</b> μέρη:
```
NEW:
```
Εδώ \( 10 / e \approx 3.679 \),
    άρα δοκιμάζουμε 3 και 4 μέρη. Νικούν τα <b>4</b>:
```
Evidence: 10/e = 3.6787944117144233 rounds to 3.679.

OLD:
```
Mathematics (and calculus) reveals something unexpected:
    <b>the best part size is as close to e as possible</b>.
```
NEW:
```
Calculus shows that
    <b>the product is largest when the parts have size near e</b>: their number is one of the two integers around the quotient of the number by e.
```
Evidence: ar6A_calc.py: for S = 3.00…59.99 the best number of parts is always one of the two integers around S/e (0 exceptions), but the rule «part size closest to e» fails in 173 of 5700 cases, e.g. S = 3.9: one part gives 3.9, two parts 1.95² = 3.8025 although 1.95 is closer to e.

OLD:
```
Since \( 10 / e \approx 3.678 \),
    we choose roughly <b>4</b> equal parts:
```
NEW:
```
Here \( 10 / e \approx 3.679 \),
    so we try 3 and 4 parts. The winner is <b>4</b>:
```
Evidence: Same as in Greek.

OLD:
```
alt="The Number e: The Most Important Constant After π (and Why It Appears Everywhere)"
```
NEW:
```
alt="Ο αριθμός e = 2,718… με τους τύπους ln x, y = eˣ και y = a·e^(kt)"
```
Evidence: Seen in 13_00.jpg.

## 14 — Ανανίας ο Σιρακηνός

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhzjZRnGiPNBjb0FHJB0Lb4zH5b3VOcngllozaCYV7_Ons492IVoNU0u_4bbcYlKCFuMmswB6VKuWdnuNUHWp47HD2kt6GoG1O-DWb3e9ToKfmhpIsFWhU2DWazaTut6WA9dUxH9YI2nPRoaRJ75TaHYwsnLLCZyMjUy4JGpGCmGCs06IqNX9arvvVlGik/s1024/3badec81-52f2-442f-81b0-a9523f6ab97b.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" alt="Πορτρέτο–κολάζ του Ανανία με χειρόγραφα και μικρές εξισώσεις ποσοστών, κίνησης και ισοζυγίων, εμπνευσμένο από την αρμενική παράδοση." border="0" data-original-height="1024" data-original-width="1024" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhzjZRnGiPNBjb0FHJB0Lb4zH5b3VOcngllozaCYV7_Ons492IVoNU0u_4bbcYlKCFuMmswB6VKuWdnuNUHWp47HD2kt6GoG1O-DWb3e9ToKfmhpIsFWhU2DWazaTut6WA9dUxH9YI2nPRoaRJ75TaHYwsnLLCZyMjUy4JGpGCmGCs06IqNX9arvvVlGik/s1600/3badec81-52f2-442f-81b0-a9523f6ab97b.png" /></a></div>
```
NEW:
```
<div style="margin:18px auto;max-width:560px;"><svg viewBox="0 0 400 158" role="img" aria-label="Ράβδος χωρισμένη σε μισό, τέταρτο, έβδομο και ένα υπόλοιπο με 45 ψάρια." xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:100%;height:auto;"><text x="200" y="24" font-family="Arial,sans-serif" font-size="17" text-anchor="middle" fill="#263238">Πρόβλημα 7: τα ψάρια του Αχουριάν</text><rect x="15.0" y="42" width="185.0" height="56" fill="#4f8fc0" stroke="#ffffff" stroke-width="2"></rect><text x="107.5" y="77" font-family="Arial,sans-serif" font-size="18" text-anchor="middle" fill="#ffffff">1/2</text><rect x="200.0" y="42" width="92.5" height="56" fill="#e5a04a" stroke="#ffffff" stroke-width="2"></rect><text x="246.2" y="77" font-family="Arial,sans-serif" font-size="18" text-anchor="middle" fill="#ffffff">1/4</text><rect x="292.5" y="42" width="52.9" height="56" fill="#7fae6b" stroke="#ffffff" stroke-width="2"></rect><text x="318.9" y="77" font-family="Arial,sans-serif" font-size="18" text-anchor="middle" fill="#ffffff">1/7</text><rect x="345.4" y="42" width="39.6" height="56" fill="#b0455a" stroke="#ffffff" stroke-width="2"></rect><text x="365.2" y="77" font-family="Arial,sans-serif" font-size="18" text-anchor="middle" fill="#ffffff">45</text><text x="200" y="124" font-family="Arial,sans-serif" font-size="15" text-anchor="middle" fill="#263238">με το πεζόβολο: ½ + ¼ + 1/7</text><text x="385" y="146" font-family="Arial,sans-serif" font-size="15" text-anchor="end" fill="#b0455a">με την απόχη: 45</text></svg></div>
```
Evidence: The AI picture shows an invented portrait, false Armenian writing and meaningless equalities («1/2 = 1/4 = …», «1/1 + 1/3 = 1/5», «1/8 = 1/5»). The bar shows problem 7 to scale (1/2, 1/4, 1/7, rest 3/28).

OLD:
```
Ο Ανανίας πίστευε πως «<strong data-end="502" data-start="463">χωρίς αριθμό, φιλοσοφία δεν γίνεται</strong>». Γι’ αυτό ταξίδεψε
```
NEW:
```
Ο Ανανίας θεωρούσε τον αριθμό «<strong>μητέρα κάθε φιλοσοφίας</strong>». Γι’ αυτό ταξίδεψε
```
Evidence: His autobiography (Conybeare’s translation): «no discourse is in keeping with wisdom in the absence of number, which I regarded as the mother of all philosophies». https://tertullian.org/fathers/ananias_of_shirak_autobiography.htm

OLD:
```
Πραγματεία Προβλημάτων και Λύσεων</strong> που παντρεύει λογισμό με λαογραφία.
```
NEW:
```
Συλλογή Προβλημάτων και Λύσεων</strong> με 24 προβλήματα, πολλά από τη ζωή και την ιστορία της Αρμενίας.
```
Evidence: «The second section consists of 24 problems along with their answers». Aslanyan, «The mathematical work of Anania Shirakatsi», https://arxiv.org/html/2404.15945v1

OLD:
```
κομψά τεχνάσματα και καθαρές μεθόδους αναγωγής
```
NEW:
```
και στο βιβλίο σώζονται μόνο οι απαντήσεις, όχι οι λύσεις τους
```
Evidence: «They are called “solutions” there and it is possible that originally complete solutions were provided of which only these answers are extant». Aslanyan, «The mathematical work of Anania Shirakatsi», https://arxiv.org/html/2404.15945v1

OLD:
```
<strong data-end="861" data-start="836">Αριθμητική ως ιστορία</strong>: Ο πρίγκιπας Ζαουράκ κατατροπώνει στρατεύματα «κατά το ήμισυ, κατ’ ένα τέταρτο, κατ’ ένα ενδέκατο» — κι εσύ ανακτάς το αρχικό μέγεθος με <strong data-end="1030" data-start="999">αντίστροφη αλυσιδωτή μείωση</strong>:<br data-end="1034" data-start="1031" />
Αν μένει τελικά <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>R</mi></mrow><annotation encoding="application/x-tex">R</annotation></semantics></math></span></span>, τότε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>=</mo><mstyle displaystyle="true" scriptlevel="0"><mfrac><mi>R</mi><mrow><mo stretchy="false">(</mo><mn>1</mn><mo>−</mo><mfrac><mn>1</mn><mn>2</mn></mfrac><mo stretchy="false">)</mo><mo stretchy="false">(</mo><mn>1</mn><mo>−</mo><mfrac><mn>1</mn><mn>4</mn></mfrac><mo stretchy="false">)</mo><mo stretchy="false">(</mo><mn>1</mn><mo>−</mo><mfrac><mn>1</mn><mn>11</mn></mfrac><mo stretchy="false">)</mo></mrow></mfrac></mstyle></mrow><annotation encoding="application/x-tex">N = \dfrac{R}{(1-\tfrac12)(1-\tfrac14)(1-\tfrac1{11})}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="mfrac"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span><span class="mclose nulldelimiter"></span></span></span></span></span>.</p>
</li>
```
NEW:
```
<strong>Αριθμητική ως ιστορία</strong> (πρόβλημα 1): Ο Ζοράκ Καμσαρακάν επιτέθηκε στους Πέρσες τρεις φορές. Την πρώτη εξόντωσε το μισό στράτευμα, τη δεύτερη το ένα τέταρτο και την τρίτη το ένα ενδέκατο. Σώθηκαν 280. Πόσοι ήταν στην αρχή; Όλα τα κλάσματα είναι μέρη του <strong>αρχικού</strong> πλήθους, άρα
\[N\left(1-\tfrac12-\tfrac14-\tfrac1{11}\right)=280.\]</p>
</li>
```
Evidence: Problem 1: «During the first attack he destroyed half of the enemy troops, the second time he killed a quarter, and the third time – an eleventh. The rest, two hundred eighty in number, fled»; answer «1760 cavalry». The product formula of the post gives 280/(1/2·3/4·10/11) = 821.33, not a whole number; the sum gives 1760 (python). Aslanyan, «The mathematical work of Anania Shirakatsi», https://arxiv.org/html/2404.15945v1

OLD:
```
</strong>: Αγγελιαφόρος φεύγει με 
```
NEW:
```
</strong> (πρόβλημα 8): Αγγελιαφόρος φεύγει με ταχύτητα 
```
Evidence: «The messenger walked 50 miles per day. Fifteen days later … They travelled 80 miles per day». Aslanyan, «The mathematical work of Anania Shirakatsi», https://arxiv.org/html/2404.15945v1

OLD:
```
<strong data-end="1402" data-start="1383">Ζύγιση μετάλλων</strong>: Ένα δίσκο τον λιώνεις και τον μοιράζεις σε κλάσματα (1/3, 1/4, 1/5, 1/6) και σταθερό υπόλοιπο. Στήνεις <strong data-end="1534" data-start="1507">εξίσωση ισοζυγίου μάζας</strong> και βρίσκεις τη συνολική μάζα.
```
NEW:
```
<strong>Ζύγιση μετάλλων</strong> (πρόβλημα 18): Ένα μεταλλικό αγγείο κόβεται σε κομμάτια και γίνεται άλλα σκεύη: το 1/3 και το 1/4 δύο καζάνια, το 1/5 δύο κύπελλα, το 1/6 δύο δίσκοι. Με τις 210 δραχμές που περίσσεψαν έγινε μια κούπα. Από το <strong>ισοζύγιο μάζας</strong> βρίσκουμε πόσο ζύγιζε το αγγείο.
```
Evidence: «I had a metal pot which I broke into pieces … I used a third to make a cauldron, and a quarter to make another cauldron. I made two cups with a fifth of the pot, and two trays with a sixth. Finally, I used the remaining 210 drams to make a mug». Aslanyan, «The mathematical work of Anania Shirakatsi», https://arxiv.org/html/2404.15945v1

OLD:
```
<strong data-end="1596" data-start="1568">Αλιεία με καθαρά ποσοστά</strong>: «Πιάσαμε το μισό και το τέταρτο, τα υπόλοιπα ήταν 45». Το τέχνασμα: το «μισό και το τέταρτο» σημαίνει διαδοχικές αφαιρέσεις, όχι άθροισμα 3/4. Άρα<br data-end="1747" data-start="1744" />
<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo stretchy="false">(</mo><mn>1</mn><mo>−</mo><mfrac><mn>1</mn><mn>2</mn></mfrac><mo stretchy="false">)</mo><mo stretchy="false">(</mo><mn>1</mn><mo>−</mo><mfrac><mn>1</mn><mn>4</mn></mfrac><mo stretchy="false">)</mo><mo>=</mo><mfrac><mn>1</mn><mn>2</mn></mfrac><mo>⋅</mo><mfrac><mn>3</mn><mn>4</mn></mfrac><mi>N</mi><mo>=</mo><mfrac><mn>3</mn><mn>8</mn></mfrac><mi>N</mi><mo>=</mo><mn>45</mn><mo>⇒</mo><mi>N</mi><mo>=</mo><mn>120</mn></mrow><annotation encoding="application/x-tex">N(1-\tfrac12)(1-\tfrac14)=\tfrac12\cdot\tfrac34 N=\tfrac38 N=45 \Rightarrow N=120</annotation></semantics></math></span></span>.</p>
</li>
```
NEW:
```
<strong>Ψάρεμα στον Αχουριάν</strong> (πρόβλημα 7): Με το πεζόβολο πιάστηκαν το μισό, το ένα τέταρτο και το ένα έβδομο των ψαριών. Τα υπόλοιπα 45 πιάστηκαν με την απόχη. Άρα
\[\begin{aligned}N\left(1-\tfrac12-\tfrac14-\tfrac17\right)&=\tfrac{3}{28}N=45\\ N&=420.\end{aligned}\]</p>
</li>
```
Evidence: Problem 7: «With a cast net I caught a half, a quarter, and a seventh of the fish. The rest, 45 in number, were caught by a hand net»; answer «There were 420 fish in total». The post had left out the seventh and invented a «trick» (successive fractions, N = 120). Aslanyan, «The mathematical work of Anania Shirakatsi», https://arxiv.org/html/2404.15945v1

OLD:
```
<strong data-end="1907" data-start="1871">Διαδοχικοί παράγοντες διατήρησης</strong>: πολλαπλασιάζεις ή διαιρείς με <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">(</mo><mn>1</mn><mo>−</mo><mi>α</mi><mo stretchy="false">)</mo></mrow><annotation encoding="application/x-tex">(1-\alpha)</annotation></semantics></math></span></span>&nbsp;σε κάθε στάδιο.
```
NEW:
```
<strong>Το υπόλοιπο ως κλάσμα του όλου</strong>: αφαιρείς από τη μονάδα το άθροισμα των κλασμάτων και διαιρείς με αυτό που μένει.
```
Evidence: Agrees with the preserved answers of problems 1, 7, 18 (1760, 420, 4200; python).

OLD:
```
κάθε πρόβλημα «αποθήκης» οδηγεί
```
NEW:
```
κάθε πρόβλημα με μέρη και υπόλοιπο οδηγεί
```
Evidence: Meaningless «αποθήκης».

OLD:
```
Χτίζει <strong data-end="2418" data-start="2394">αριθμητική διαίσθηση</strong>: ποσοστά σε αλυσίδες, όχι μεμονωμένα.
```
NEW:
```
Χτίζει <strong>αριθμητική διαίσθηση</strong>: πρέπει να δεις αν τα κλάσματα αναφέρονται στο αρχικό σύνολο ή στο υπόλοιπο.
```
Evidence: The former sentence repeated the false idea of chained percentages. (In problem 11, the merchant, the fractions do refer to the remainder: «In the second city a half and a third of the remaining goods were levied». Aslanyan, «The mathematical work of Anania Shirakatsi», https://arxiv.org/html/2404.15945v1)

OLD:
```
Από 280 διασωθέντες, βρες τους αρχικούς με το μοντέλο παραπάνω.
```
NEW:
```
Από 280 διασωθέντες, βρες τους αρχικούς με την εξίσωση παραπάνω. <span style="white-space:nowrap;">(Απάντηση: 1760.)</span>
```
Evidence: 280/(1−1/2−1/4−1/11) = 1760; preserved answer 1760. Aslanyan, «The mathematical work of Anania Shirakatsi», https://arxiv.org/html/2404.15945v1

OLD:
```
Δίσκος μετάλλου</em>
```
NEW:
```
Μεταλλικό αγγείο</em>
```
Evidence: See problem 18.

OLD:
```
και μένουν 210 δράμια, λύσε
```
NEW:
```
και μένουν 210 δραχμές βάρος (απάντηση: 4200), λύσε
```
Evidence: 210/(1−57/60) = 4200; preserved answer «4200 dram». Aslanyan, «The mathematical work of Anania Shirakatsi», https://arxiv.org/html/2404.15945v1

OLD:
```
</strong>. Κι αυτό κάνει το βιβλίο του — διασωσμένο με φροντίδα αιώνων — να παραμένει φρέσκο:
```
NEW:
```
</strong>. Κι αυτό κάνει το βιβλίο του, που σώζεται σε χειρόγραφο του 1283 στο Ματενανταράν του Ερεβάν, να παραμένει φρέσκο:
```
Evidence: «Manuscript dated to 1283, currently kept in Matenadaran in Yerevan». Aslanyan, «The mathematical work of Anania Shirakatsi», https://arxiv.org/html/2404.15945v1

OLD:
```
κλασική μέθοδος για κλάσματα με αριθμητή 1 (aliquots)
```
NEW:
```
κλασική μέθοδος για κλάσματα με αριθμητή 1
```
Evidence: Leftover English term.

OLD:
```
απλά κλάσματα (aliquots)
```
NEW:
```
απλά κλάσματα με αριθμητή 1
```
Evidence: Leftover English term.

## 15 — Παράδοξο του Vavilov

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhZfudONpk9S5xDFUHtDyQgMLpZ8sIRBdPTu4HylbYw-J_CS6Yh1QduEbEiMQjs2Lbb869mDpZjjpFijf9jNeNL4-0u0IROInZNevoY8ZTj-2lrnBYGOBPohYU_2O0dl9f6PHkMhzTW4y-Pk6U8SyxxdfRImY81N79rcD0KTtYGS09OpB7OHJlaBMzNqqA/s600/6fa49165-1a4b-4d65-aa84-c4085adfd76c.jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" alt="Δύο συνεκτικές δέσμες φωτός που τέμνονται, δημιουργώντας φωτεινές και σκοτεινές ζώνες συμβολής, απεικόνιση του παραδόξου του Vavilov." border="0" data-original-height="600" data-original-width="600" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhZfudONpk9S5xDFUHtDyQgMLpZ8sIRBdPTu4HylbYw-J_CS6Yh1QduEbEiMQjs2Lbb869mDpZjjpFijf9jNeNL4-0u0IROInZNevoY8ZTj-2lrnBYGOBPohYU_2O0dl9f6PHkMhzTW4y-Pk6U8SyxxdfRImY81N79rcD0KTtYGS09OpB7OHJlaBMzNqqA/s1600/6fa49165-1a4b-4d65-aa84-c4085adfd76c.jpg" /></a></div>
```
NEW:
```
<div style="margin:18px auto;max-width:560px;"><svg viewBox="0 0 400 274" role="img" aria-label="Καμπύλη έντασης με φωτεινά μέγιστα και σκοτεινά ελάχιστα γύρω από έναν σταθερό μέσο όρο. Μια στενή κίτρινη περιοχή περιέχει μόνο ένα μέγιστο." xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:100%;height:auto;"><rect x="180" y="40" width="40" height="150" fill="#ffe9b0"></rect><polyline points="10,190.0 13,189.2 16,186.7 19,182.6 22,177.1 25,170.2 28,162.0 31,152.8 34,142.8 37,132.2 40,121.2 43,110.0 46,99.0 49,88.3 52,78.2 55,68.9 58,60.7 61,53.6 64,47.9 67,43.7 70,41.0 73,40.0 76,40.7 79,42.9 82,46.8 85,52.2 88,59.0 91,67.0 94,76.1 97,86.0 100,96.6 103,107.6 106,118.7 109,129.8 112,140.5 115,150.7 118,160.1 121,168.5 124,175.7 127,181.5 130,185.9 133,188.8 136,190.0 139,189.5 142,187.4 145,183.7 148,178.5 151,171.8 154,163.9 157,155.0 160,145.1 163,134.6 166,123.7 169,112.5 172,101.4 175,90.6 178,80.4 181,70.9 184,62.4 187,55.1 190,49.0 193,44.5 196,41.5 199,40.1 202,40.4 205,42.3 208,45.8 211,50.9 214,57.4 217,65.1 220,74.0 223,83.7 226,94.2 229,105.1 232,116.2 235,127.3 238,138.2 241,148.5 244,158.1 247,166.7 250,174.2 253,180.4 256,185.1 259,188.3 262,189.8 265,189.7 268,188.0 271,184.6 274,179.7 277,173.4 280,165.8 283,157.1 286,147.4 289,137.0 292,126.1 295,115.0 298,103.9 301,93.0 304,82.6 307,73.0 310,64.2 313,56.6 316,50.3 319,45.4 322,42.0 325,40.3 328,40.2 331,41.7 334,44.9 337,49.6 340,55.8 343,63.3 346,71.9 349,81.5 352,91.8 355,102.6 358,113.7 361,124.9 364,135.8 367,146.2 370,156.0 373,164.9 376,172.6 379,179.1 382,184.2 385,187.7 388,189.6" fill="none" stroke="#1565c0" stroke-width="3"></polyline><line x1="10" y1="115" x2="390" y2="115" stroke="#b0455a" stroke-width="2" stroke-dasharray="7 5"></line><line x1="10" y1="190" x2="390" y2="190" stroke="#263238" stroke-width="2"></line><text x="200" y="24" font-family="Arial,sans-serif" font-size="15" text-anchor="middle" fill="#263238">Ένταση του φωτός κατά μήκος της οθόνης</text><text x="105" y="214" font-family="Arial,sans-serif" font-size="14" text-anchor="middle" fill="#263238">σκοτεινή ζώνη</text><text x="295" y="214" font-family="Arial,sans-serif" font-size="14" text-anchor="middle" fill="#263238">σκοτεινή ζώνη</text><text x="200" y="238" font-family="Arial,sans-serif" font-size="15" text-anchor="middle" fill="#8a6100">κίτρινο: στενή περιοχή, μόνο φως</text><text x="200" y="262" font-family="Arial,sans-serif" font-size="15" text-anchor="middle" fill="#b0455a">διακεκομμένη γραμμή: μέσος όρος</text></svg></div>
```
Evidence: The AI picture shows a person with a lens and coloured rays, no two crossing beams and no interference zones, although the alt says so. The SVG is the curve I = 2I₀(1 + cos), mean 2I₀ (python: mean of 2(1+cos) = 2.0000).

OLD:
```
που διατυπώθηκε από τον Ρώσο φυσικό
```
NEW:
```
που οφείλει το όνομά του στον Σοβιετικό φυσικό
```
Evidence: Wikipedia: «Sergey Ivanovich Vavilov … was a Soviet physicist». https://en.wikipedia.org/wiki/Sergey_Vavilov ; the paradox: V. Fabrikant, «Парадокс Вавилова», Kvant 2020, no. 1, 59–61, https://www.mathnet.ru/eng/kvant1070

OLD:
```
είναι ένα από τα πιο εντυπωσιακά νοητικά πειράματα
```
NEW:
```
είναι ένα ωραίο νοητικό πείραμα
```
Evidence: Overstatement without source.

OLD:
```
Αν η γωνία αυτή μικραίνει, το <strong data-end="1417" data-start="1387">πλάτος της σκοτεινής ζώνης</strong> περιορίζεται τόσο πολύ, ώστε τελικά <strong data-end="1487" data-start="1454">όλο το πεδίο φαίνεται φωτεινό</strong>!
```
NEW:
```
Όσο μικραίνει η γωνία, τόσο <strong>φαρδαίνουν οι φωτεινές και οι σκοτεινές ζώνες</strong>: για μήκος κύματος \(\lambda\) και μικρή γωνία \(\theta\), η απόσταση δύο διαδοχικών φωτεινών ζωνών είναι περίπου \(\lambda/\theta\). Αν οι δέσμες είναι πιο στενές από μία ζώνη, μπορεί <strong>όλη η περιοχή όπου συναντώνται να είναι φωτεινή</strong>!
```
Evidence: The post said the dark zone gets narrower when the angle decreases; it is the opposite: fringe spacing Λ = λ/(2 sin(θ/2)) ≈ λ/θ grows when θ → 0. https://en.wikipedia.org/wiki/Interference_(wave_propagation) (standard formula of two plane waves; follows from k·θ·Λ = 2π).

OLD:
```
Αν, αντίθετα, οι δέσμες ξεκινούν <strong data-end="1662" data-start="1637">με διαφορά φάσης 180°</strong>, τότε <strong data-end="1702" data-start="1669">όλο το πεδίο γίνεται σκοτεινό</strong>, σαν να εξαφανίστηκε η ενέργεια!
```
NEW:
```
Αν, αντίθετα, οι δέσμες φτάνουν εκεί <strong>με διαφορά φάσης 180°</strong>, τότε <strong>όλη η περιοχή είναι σκοτεινή</strong>, σαν να εξαφανίστηκε η ενέργεια!
```
Evidence: Wording follows the previous sentence.

OLD:
```
Η <strong data-end="1875" data-start="1850">μαθηματική απλοποίηση</strong> του προβλήματος (παράλληλες δέσμες, τέλεια συνεκτικότητα, ιδανικές συνθήκες) <strong data-end="1999" data-start="1953">αγνοεί τα φυσικά όρια διάδοσης των κυμάτων</strong> και την <strong data-end="2036" data-start="2008">ενεργειακή αλληλεπίδραση</strong> εκτός του σημείου παρατήρησης.
```
NEW:
```
Το λάθος βρίσκεται στην υπόθεση ότι υπάρχουν δέσμες τόσο στενές και συγχρόνως παράλληλες. Μια δέσμη πλάτους \(D\) ανοίγει λόγω <strong>περίθλασης</strong> κατά γωνία περίπου \(\lambda/D\). Για να είναι πραγματικά δύο ξεχωριστές δέσμες, η γωνία τους πρέπει να είναι μεγαλύτερη από αυτό το άνοιγμα, δηλαδή \(\theta&gt;\lambda/D\). Τότε όμως \(\lambda/\theta&lt;D\), και μέσα στο πλάτος \(D\) χωρά τουλάχιστον μία φωτεινή και μία σκοτεινή ζώνη.
```
Evidence: The former explanation («energy interaction outside the point of observation») said nothing. Check with Gaussian beams of radius w (ar6A_calc.py): the total energy of two crossed beams differs from the sum by the factor exp(−(kθw)²/8), i.e. 0.7 % for θ = λ/w, 0.03 % for θ = 4λ/(πw), 3·10⁻⁹ for θ = 2λ/w: separated beams conserve energy.

OLD:
```
Στην πραγματικότητα, η ενέργεια <strong data-end="2141" data-start="2102">ανακατανέμεται σε τρισδιάστατο χώρο</strong>
```
NEW:
```
Έτσι η ενέργεια <strong>ανακατανέμεται ανάμεσα στις ζώνες</strong>
```
Evidence: Follows from the corrected explanation.

OLD:
```
</strong> δεν είναι απλά γεωμετρικά σχήματα — είναι <strong data-end="2312" data-start="2292">κύματα ενέργειας</strong> που απαιτούν προσεκτική φυσική ερμηνεία.
```
NEW:
```
</strong> δεν αφορούν γεωμετρικές ακτίνες χωρίς πάχος, αλλά κύματα, που δεν μπορούν να μένουν όσο στενά και όσο παράλληλα θέλουμε.
```
Evidence: «Equations are waves of energy» has no meaning.

## 17 — Τι είναι η μάζα; Αδρανειακή, βαρυτική και η σχέση 

OLD:
```
θεμέλιο λίθο της θεωρίας της σχετικότητας
```
NEW:
```
θεμέλιο λίθο της γενικής θεωρίας της σχετικότητας
```
Evidence: The equality of inertial and gravitational mass is the equivalence principle, basis of general relativity. https://en.wikipedia.org/wiki/Equivalence_principle

OLD:
```
<strong data-end="1658" data-start="1643">αστροφυσική</strong>.</p>
```
NEW:
```
<strong data-end="1658" data-start="1643">αστροφυσική</strong>.</p><p style="text-align: justify;">Για μάζα 1 κιλού και \(c\approx 3\times10^8\) m/s:</p><div>\[E=1\cdot(3\times10^8)^2=9\times10^{16}\ \text{J}\]</div><p style="text-align: justify;">Τόση ενέργεια απελευθερώνεται από την έκρηξη περίπου 21,5 εκατομμυρίων τόνων TNT.</p>
```
Evidence: The one example of the deleted ar6#16, moved here. 9·10¹⁶/(4.184·10⁹ J per ton TNT) = 21.51 million tons (python).

OLD:
```
alt="Το Βαρυφορτωμένο Ερώτημα του Ορισμού της Μάζας"
```
NEW:
```
alt="Ζυγαριά με δύο άδειους δίσκους πάνω σε μια παλάμη"
```
Evidence: Seen in 17_00.jpg.

OLD:
```
Παρά την διαφορετική
```
NEW:
```
Παρά τη διαφορετική
```
Evidence: Spelling.

## 18 — Ραδιοσήμα υδρογόνου από γαλαξία που το φως του ταξ

OLD:
```
Τον Ιανουάριο 2023, το <strong data-end="65" data-start="23">Giant Metrewave Radio Telescope (GMRT)</strong> στην Ινδία
```
NEW:
```
Τον Ιανουάριο του 2023 ανακοινώθηκε ότι το <strong>Giant Metrewave Radio Telescope (GMRT)</strong> στην Ινδία
```
Evidence: January 2023 is the date of the publication (arXiv 2301.05987), not of the observation. https://arxiv.org/abs/2301.05987

OLD:
```
εντόπισε για πρώτη φορά το σήμα 21 εκ. (της ουδέτερης υδρογόνου) από τον μακρινό γαλαξία <strong data-end="184" data-start="166">SDSSJ0826+5630</strong>, σε απόσταση περίπου <strong data-end="244" data-is-last-node="" data-start="206">8,8 – 9 δισεκατομμυρίων ετών φωτός</strong></span>
```
NEW:
```
εντόπισε το σήμα του ουδέτερου υδρογόνου (μήκος κύματος εκπομπής 21 εκ.) από τον μακρινό γαλαξία <strong>SDSSJ0826+5630</strong>. Το φως του ταξίδεψε σχεδόν <strong>9 δισεκατομμύρια χρόνια</strong> ώσπου να φτάσει σε εμάς</span>
```
Evidence: «a star-forming galaxy at redshift z∼1.3 (nearly 9 billion years ago)», https://arxiv.org/abs/2301.05987 . 8.8–9 billion years is the travel time; because of the expansion the galaxy is now farther: for z = 1.29 the computation (H₀ = 67.4, Ωm = 0.315) gives 8.96 Gyr travel time and 13.3 billion light-years comoving distance.

OLD:
```
(<a href="https://www.cbsnews.com/news/radio-signal-9-billion-light-years-away-captured-telescope-india-giant-metrewave-radio-telescope/?utm_source=chatgpt.com">Wikipedia+13cbsnews.com+13Global News+13</a>)
```
NEW:
```
(<a href="https://www.cbsnews.com/news/radio-signal-9-billion-light-years-away-captured-telescope-india-giant-metrewave-radio-telescope/" rel="noopener" target="_blank">CBS News</a>).
```
Evidence: ChatGPT citation residue «Wikipedia+13cbsnews.com+13Global News+13» and tracking parameter. Link opens (200).

OLD:
```
alt="📡 Τι συνέβη;"
```
NEW:
```
alt="Καλλιτεχνική απεικόνιση ραδιοκυμάτων που φτάνουν από μακρινή πηγή σε μεγάλο ραδιοτηλεσκόπιο"
```
Evidence: Seen in 18_00.jpg.

OLD:
```
</a></div><p></p><p></p>
</li>
```
NEW:
```
</a></div><div style="font-size:14px;text-align:center;">Καλλιτεχνική απεικόνιση. Το ραδιοτηλεσκόπιο της εικόνας είναι το Green Bank στις ΗΠΑ, όχι το GMRT.</div>
</li>
```
Evidence: The dish in the picture has the off-axis feed arm of the Green Bank Telescope; the GMRT consists of thirty 45-m dishes with four feed legs. https://en.wikipedia.org/wiki/Green_Bank_Telescope

OLD:
```
Ένας ενδιάμεσος γαλαξίας "έλαινε" το σήμα, ενισχύοντας την έντασή του σχεδόν
```
NEW:
```
Η βαρύτητα ενός ενδιάμεσου γαλαξία εκτρέπει το σήμα και το ενισχύει περίπου
```
Evidence: «έλαινε» is not a word. «magnification of the signal by a factor of 30», https://www.cbsnews.com/news/radio-signal-9-billion-light-years-away-captured-telescope-india-giant-metrewave-radio-telescope/

OLD:
```
Είναι η <strong data-end="22" data-start="8">πρώτη φορά</strong> που έχει καταγραφεί σήμα 21 cm τόσο μακρινού γαλαξία.
```
NEW:
```
Όταν δημοσιεύτηκε, ήταν η <strong>πιο μακρινή</strong> ανίχνευση εκπομπής 21 εκ. από έναν μεμονωμένο γαλαξία.
```
Evidence: «This is the highest redshift HI detection in emission from an individual galaxy to date». https://arxiv.org/abs/2301.05987

OLD:
```
για την <strong data-end="71" data-start="50">ουδέτερη υδρογόνο</strong>, πρώτιστο καύσιμο για τον σχηματισμό άστρων, σε ένα μακρινό γαλαξία – μοναδικό παράθυρο στο πρώιμο Σύμπαν
```
NEW:
```
για το <strong>ουδέτερο υδρογόνο</strong>, την πρώτη ύλη των άστρων, σε έναν μακρινό γαλαξία. Η μάζα του υδρογόνου εκεί είναι σχεδόν διπλάσια από τη μάζα των άστρων του
```
Evidence: Grammar (το υδρογόνο). «The measured HI mass … is almost twice the inferred stellar mass of the galaxy». https://arxiv.org/abs/2301.05987

OLD:
```
(<a href="https://www.livemint.com/science/news/groundbreaking-discovery-scientists-capture-radio-signal-from-galaxy-9-billion-light-years-away-at-mcgill-university-and-the-indian-institute-of-science-11674400053242.html?utm_source=chatgpt.com">Fox News+6mint+6Reddit+6</a>)
```
NEW:
```
(<a href="https://www.livemint.com/science/news/groundbreaking-discovery-scientists-capture-radio-signal-from-galaxy-9-billion-light-years-away-at-mcgill-university-and-the-indian-institute-of-science-11674400053242.html" rel="noopener" target="_blank">Mint</a>).
```
Evidence: ChatGPT citation residue and tracking parameter. Link opens (200).

OLD:
```
κοσμικής ιστορίας της βαρυτικής ύλης
```
NEW:
```
κοσμικής ιστορίας του ουδέτερου αερίου
```
Evidence: «probing the cosmic evolution of neutral gas». https://arxiv.org/abs/2301.05987

OLD:
```
ένα από τα πιο εντυπωσιακά καθημερινά κατόρθωματα της αστρονομίας
```
NEW:
```
ένα αξιόλογο επίτευγμα της ραδιοαστρονομίας
```
Evidence: Misspelled and meaningless «εντυπωσιακά καθημερινά κατόρθωματα».

OLD:
```
με επικεφαλής τους Arnab Chakraborty και Nirupam Roy</span>&nbsp;(<a href="https://arxiv.org/abs/2301.05987?utm_source=chatgpt.com">Wikipedia+4arxiv.org+4mint+4</a>)
```
NEW:
```
από τους Arnab Chakraborty και Nirupam Roy</span>&nbsp;(<a href="https://arxiv.org/abs/2301.05987" rel="noopener" target="_blank">arXiv:2301.05987</a>)
```
Evidence: ChatGPT citation residue. The paper has exactly these two authors. https://arxiv.org/abs/2301.05987

## 19 — Αστεροσκοπείο Vera Rubin

OLD:
```
μόλις αποκάλυψε την <strong data-end="484" data-start="464">πρώτη του εικόνα</strong> — και μας έκοψε την ανάσα.
```
NEW:
```
παρουσίασε τις <strong>πρώτες του εικόνες</strong> στις 23 Ιουνίου 2025.
```
Evidence: «released its first imagery today», June 23, 2025. https://rubinobservatory.org/news/first-imagery-rubin

OLD:
```
ψηφιδωτό 1.185 εκθέσεων, τραβηγμένες σε επτά νύχτες παρατήρησης, το οποίο απεικονίζει το <strong data-end="654" data-start="631">Σμήνος της Παρθένου</strong> με εκπληκτική λεπτομέρεια
```
NEW:
```
ψηφιδωτό 1.185 λήψεων σε επτά νύχτες, το οποίο απεικονίζει το νότιο τμήμα του <strong>Σμήνους της Παρθένου</strong>
```
Evidence: «the southern region of the Virgo Cluster»; «The 1185 exposures combined to make this image were taken over a period of just 7 nights». https://rubinobservatory.org/gallery/image-releases/rubin-first-look/cosmic-treasure-chest

OLD:
```
Πρόκειται για ένα φωτογραφικό
```
NEW:
```
Η πιο γνωστή είναι ένα φωτογραφικό
```
Evidence: Several images were released that day. https://rubinobservatory.org/news/first-imagery-rubin

OLD:
```
Και το πιο απίστευτο;
```
NEW:
```
Πόσοι γαλαξίες χωρούν εδώ;
```
Evidence: Hype.

OLD:
```
>Περισσότεροι από 10.000.000 γαλαξίες<
```
NEW:
```
>Περίπου 10.000.000 γαλαξίες<
```
Evidence: «zooms out to reveal about 10 million galaxies». https://rubinobservatory.org/news/first-imagery-rubin

OLD:
```
είναι η μεγαλύτερη ψηφιακή κάμερα στην ιστορία της αστρονομίας
```
NEW:
```
είναι η μεγαλύτερη ψηφιακή κάμερα που έχει κατασκευαστεί
```
Evidence: «the largest digital camera ever built». https://rubinobservatory.org/news/first-imagery-rubin

OLD:
```
ισοδύναμο με 300 τηλεοράσεις 4K, τοποθετημένες η μία δίπλα στην άλλη
```
NEW:
```
όσα δηλαδή χωρούν σε περίπου 386 οθόνες 4K
```
Evidence: 3.2·10⁹/(3840·2160) = 385.8 (python); the observatory says «hundreds of ultra-high-definition TV screens», https://rubinobservatory.org/explore/how-rubin-works/technology/camera

OLD:
```
Το Vera Rubin ξεκινά μια <strong data-end="1308" data-start="1290">10ετή αποστολή</strong> γνωστή ως
```
NEW:
```
Στις 30 Ιουνίου 2026 ανακοινώθηκε η έναρξη της <strong>δεκαετούς χαρτογράφησης</strong> που είναι γνωστή ως
```
Evidence: LSST has started: «Rubin Observatory begins capturing greatest cosmic movie ever made», 30 June 2026. https://rubinobservatory.org/news/action-rubin-lsst-begins , https://www.cmu.edu/physics/news-events/2026/0630_rubin-lsst-officially-begins.html

OLD:
```
Κάθε 3-4 νύχτες θα σαρώνει τον νότιο ουρανό, δημιουργώντας ένα <strong data-end="1440" data-start="1426">time-lapse</strong> της κοσμικής εξέλιξης του σύμπαντος: αστέρες
```
NEW:
```
Το τηλεσκόπιο σαρώνει τον ορατό νότιο ουρανό κάθε 3-4 νύχτες και καταγράφει ό,τι αλλάζει: αστέρες
```
Evidence: «cover the entire visible Southern sky every three to four nights». https://rubinobservatory.org/news/first-imagery-rubin

OLD:
```
Και ήδη, μέσα στις πρώτες 10 ώρες παρατήρησης, εντόπισε:
```
NEW:
```
Ήδη στις δοκιμές του 2025, σε περίπου 10 ώρες παρατήρησης, εντόπισε:
```
Evidence: «In about 10 hours of observations». https://rubinobservatory.org/news/first-imagery-rubin

OLD:
```
<strong data-end="1657" data-start="1629">2.100 νέους αστεροειδείς</strong>, εκ των οποίων οι 7 πλησιάζουν τη Γη (χωρίς όμως να αποτελούν απειλή)
```
NEW:
```
<strong>2.104 νέους αστεροειδείς</strong>, από τους οποίους 7 είναι κοντά στη Γη (χωρίς να αποτελούν απειλή)
```
Evidence: «discovered 2104 never-before-seen asteroids in our Solar System, including seven near-Earth asteroids (which pose no danger)». https://rubinobservatory.org/news/first-imagery-rubin

OLD:
```
τότε πόσοι ακόμα βρίσκονται εκεί έξω;
```
NEW:
```
τότε πόσοι ακόμα βρίσκονται εκεί έξω; Στα δέκα χρόνια το Rubin αναμένεται να καταγράψει περίπου 20 δισεκατομμύρια· τα 10 εκατομμύρια είναι μόλις το 0,05%.
```
Evidence: «Those 10 million galaxies are roughly 0.05% of the approximately 20 billion galaxies Rubin Observatory will capture during its 10-year Legacy Survey». https://rubinobservatory.org/news/first-imagery-rubin

OLD:
```
alt="📸 Δέκα Εκατομμύρια Γαλαξίες σε Μία Μόνο Εικόνα!"
```
NEW:
```
alt="Λήψη του αστεροσκοπείου Rubin: δύο μεγάλοι ελλειπτικοί γαλαξίες και χιλιάδες μικρότεροι στο Σμήνος της Παρθένου"
```
Evidence: Seen in 19_00.jpg.

OLD:
```
<em data-end="182" data-start="171">Wikipedia</em> (Vera C. Rubin Observatory, 2025)
```
NEW:
```
<a href="https://rubinobservatory.org/news/first-imagery-rubin" rel="noopener" target="_blank">Vera C. Rubin Observatory, First imagery</a> (23/6/2025)
```
Evidence: The official page that supports the numbers; opens (200).

## 20 — Ασυμφωνία του Hubble και σκοτεινή ενέργεια

OLD:
```
μία από τις πιο φιλόδοξες αποστολές χαρτογράφησης του Σύμπαντος
```
NEW:
```
μία από τις μεγαλύτερες χαρτογραφήσεις του Σύμπαντος. Γίνεται με το τηλεσκόπιο Mayall των 4 μέτρων στην Αριζόνα
```
Evidence: DESI is a ground instrument, not a (space) mission. https://en.wikipedia.org/wiki/Dark_Energy_Spectroscopic_Instrument

OLD:
```
<p data-end="1916" data-start="1810">Τον <strong data-end="1871" data-start="1814">σταθερά
```
NEW:
```
<p data-end="1916" data-start="1810">Τη <strong data-end="1871" data-start="1814">σταθερά
```
Evidence: Grammar.

OLD:
```
μια μυστηριώδη δύναμη: τη
```
NEW:
```
μια άγνωστης φύσης μορφή ενέργειας: τη
```
Evidence: Dark energy is not a force.

OLD:
```
3️⃣ Η Αντίθεση του Hubble: Ένα Σύγχρονο Κοσμικό Παράδοξο
```
NEW:
```
3️⃣ Η ασυμφωνία του Hubble: Ένα ανοιχτό πρόβλημα
```
Evidence: «Tension» here means disagreement of measurements (ασυμφωνία), not opposition.

OLD:
```
>αντίθεση του Hubble (Hubble tension)<
```
NEW:
```
>ασυμφωνία του Hubble (Hubble tension)<
```
Evidence: «Tension» here means disagreement of measurements (ασυμφωνία), not opposition.

OLD:
```
4️⃣ Είναι η Αντίθεση του Hubble το Ίδιο με τη Σκοτεινή Ενέργεια;
```
NEW:
```
4️⃣ Είναι η ασυμφωνία του Hubble το ίδιο με τη σκοτεινή ενέργεια;
```
Evidence: «Tension» here means disagreement of measurements (ασυμφωνία), not opposition.

OLD:
```
>αντίθεση του Hubble<
```
NEW:
```
>ασυμφωνία του Hubble<
```
Evidence: «Tension» here means disagreement of measurements (ασυμφωνία), not opposition.

OLD:
```
Και αν η αντίθεση του Hubble είναι
```
NEW:
```
Και αν η ασυμφωνία του Hubble είναι
```
Evidence: «Tension» here means disagreement of measurements (ασυμφωνία), not opposition.

OLD:
```
>χαμηλότερη τιμή</strong>.
```
NEW:
```
>χαμηλότερη τιμή</strong>, περίπου 67,4 km/s ανά megaparsec.
```
Evidence: «Planck mission published in 2018 gives a value for H0 of 67.4±0.5 (km/s)/Mpc». https://en.wikipedia.org/wiki/Hubble%27s_law

OLD:
```
>υψηλότερη τιμή</strong>.
```
NEW:
```
>υψηλότερη τιμή</strong>, περίπου 73 km/s ανά megaparsec.
```
Evidence: «“Late universe” measurements using calibrated distance ladder techniques have converged on a value of approximately 73 (km/s)/Mpc». https://en.wikipedia.org/wiki/Hubble%27s_law

OLD:
```
Η διαφορά αυτή είναι στατιστικά σημαντική και υποδηλώνει ότι ίσως
```
NEW:
```
Η διαφορά ξεπερνά τις 5 τυπικές αποκλίσεις και η αιτία της παραμένει άγνωστη. Ίσως
```
Evidence: «The “early” and “late” measurements disagree at the >5σ level»; «The cause of the Hubble tension is unknown». https://en.wikipedia.org/wiki/Hubble%27s_law

OLD:
```
κοσμικού μας μοντέλου.
```
NEW:
```
κοσμολογικού μας μοντέλου, ίσως όμως πρόκειται για συστηματικά σφάλματα των μετρήσεων.
```
Evidence: Term, and the second possibility discussed in the literature: Freedman 2021, «Measurements of the Hubble Constant: Tensions in Perspective», cited in https://en.wikipedia.org/wiki/Hubble%27s_law

OLD:
```
Το DESI και οι μελλοντικές αποστολές, όπως το <strong data-end="3963" data-start="3953">Euclid</strong> και το <strong data-end="4008" data-start="3971">Nancy Grace Roman Space Telescope</strong>, επιχειρούν
```
NEW:
```
Το DESI και δύο διαστημικά τηλεσκόπια, το <strong>Euclid</strong> (από το 2023) και το <strong>Nancy Grace Roman Space Telescope</strong> (εκτοξεύτηκε στις 30 Αυγούστου 2026), επιχειρούν
```
Evidence: They are not future missions any more. Roman: «launched … on 30 August 2026», https://en.wikipedia.org/wiki/Nancy_Grace_Roman_Space_Telescope ; https://www.nasa.gov/news-release/nasas-dark-universe-seeking-nancy-grace-roman-space-telescope-launches/ . Euclid was launched on 1 July 2023, https://www.esa.int/Science_Exploration/Space_Science/Euclid

OLD:
```
παραμένει σταθερή ή εξελίσσεται με τον χρόνο,
```
NEW:
```
παραμένει σταθερή ή εξελίσσεται με τον χρόνο. Τα δεδομένα του DESI που ανακοινώθηκαν τον Μάρτιο του 2025, μαζί με άλλες μετρήσεις, έδειξαν προτίμηση 2,8–4,2 τυπικών αποκλίσεων για μεταβολή, κάτω από το όριο των 5 που απαιτείται για ανακάλυψη·
```
Evidence: Collaboration’s announcement of March 2025: combinations range from 2.8 to 4.2 sigma, not reaching 5 sigma. https://news.ucsc.edu/2025/03/desi-dark-energy-evolve/

## 21 — Κενό του Βοώτη (Boötes Void)

OLD:
```
ένα από τα μεγαλύτερα <strong data-end="416" data-start="396">κοσμικά μυστήρια</strong>
```
NEW:
```
ένα από τα μεγαλύτερα γνωστά <strong>κοσμικά κενά</strong>
```
Evidence: «one of the largest known voids in the visible universe». https://en.wikipedia.org/wiki/Bo%C3%B6tes_Void

OLD:
```
</a></strong>, γνωστό και ως
```
NEW:
```
</a></strong> (Κενό του Βοώτη), γνωστό και ως
```
Evidence: Greek name of the constellation.

OLD:
```
Πρόκειται για μια περιοχή <strong data-end="528" data-start="503">ασύλληπτων διαστάσεων</strong> — πάνω από <strong data-end="569" data-start="540">330 εκατομμύρια έτη φωτός</strong> σε έκταση — όπου, αντί για <strong data-end="618" data-start="597">χιλιάδες γαλαξίες</strong>, εντοπίζονται μόλις… <strong data-end="659" data-start="640">μερικές δεκάδες</strong>.<span>
```
NEW:
```
Πρόκειται για μια σχεδόν σφαιρική περιοχή με διάμετρο περίπου <strong>330 εκατομμύρια έτη φωτός</strong>. Σε τόσο χώρο θα περιμέναμε περίπου 2.000 γαλαξίες, εκεί όμως έχουν βρεθεί μόλις <strong>60</strong>. Την ανακάλυψαν το 1981 ο Robert Kirshner και οι συνεργάτες του, χαρτογραφώντας αποστάσεις γαλαξιών. Το κέντρο της απέχει περίπου 700 εκατομμύρια έτη φωτός από τη Γη.<span>
```
Evidence: «It contains just 60 galaxies, which is significantly fewer than the approximately 2,000 galaxies expected»; «discovered in 1981 by astronomer Robert Kirshner as part of a survey of galactic redshift»; «Its center is located 700 million light-years from Earth»; 330 million light-years: title of the BBC Science Focus article cited there. https://en.wikipedia.org/wiki/Bo%C3%B6tes_Void

OLD:
```
Οι επιστήμονες προσπαθούν να εξηγήσουν αυτό το <strong data-end="731" data-start="711">κοσμικό παράδοξο</strong>:</p><ul data-end="962" data-start="735">
<li data-end="800" data-start="735">
<p data-end="800" data-start="737" style="text-align: justify;">Είναι απλώς μια <strong data-end="772" data-start="753">φυσική ανωμαλία</strong> στο καταμερισμό της ύλης;</p>
</li>
<li data-end="871" data-start="801">
<p data-end="871" data-start="803" style="text-align: justify;">Μήπως πρόκειται για <strong data-end="868" data-start="823">αποτέλεσμα γιγαντιαίων βαρυτικών δυνάμεων</strong>;</p>
</li>
<li data-end="962" data-start="872">
<p data-end="962" data-start="874" style="text-align: justify;">Ή, πιο τολμηρά, θα μπορούσε να κρύβει κάτι που <strong data-end="959" data-start="921">δεν μπορούμε ακόμη να αντιληφθούμε</strong>;</p>
</li>
</ul>
```
NEW:
```
Πώς δημιουργήθηκε; Η ύλη στο Σύμπαν δεν είναι μοιρασμένη ομοιόμορφα: η βαρύτητα τη συγκεντρώνει σε νήματα και σμήνη και αφήνει ανάμεσά τους κενά. Κατά μία υπόθεση, το Κενό του Βοώτη σχηματίστηκε όταν <strong>μικρότερα κενά ενώθηκαν</strong> μεταξύ τους. Η ύπαρξή του δεν φαίνεται να συγκρούεται με το καθιερωμένο κοσμολογικό μοντέλο.</p>
```
Evidence: The questions suggested a mystery where there is an accepted explanation: «The existence of the Boötes Void does not appear to conflict with the Lambda-CDM model»; «It is hypothesized that the Boötes Void formed through the coalescence of smaller voids». https://en.wikipedia.org/wiki/Bo%C3%B6tes_Void

OLD:
```
Άλλοι ψιθυρίζουν: <em data-end="1086" data-start="1052">«Κι αν δεν είναι καθόλου άδειο;»</em>
```
NEW:
```
Το όνομα όμως υπερβάλλει: το Κενό δεν είναι εντελώς άδειο.
```
Evidence: It contains 60 galaxies. https://en.wikipedia.org/wiki/Bo%C3%B6tes_Void

OLD:
```
Είναι <strong data-end="1131" data-start="1096">σφάλμα στον ιστό του χωροχρόνου</strong>; Ένα <strong data-end="1163" data-start="1137">κολοσσιαίο μαύρο χάσμα</strong>; Ή κάτι που <strong data-end="1189" data-start="1176">περιμένει</strong> να το ανακαλύψουμε;
```
NEW:
```
Δεν είναι ούτε μαύρη τρύπα ούτε «ρωγμή» στον χωροχρόνο: είναι μια περιοχή με πολύ λιγότερους γαλαξίες από τον μέσο όρο.
```
Evidence: Invented speculation («error in the fabric of spacetime», «colossal black chasm»). https://en.wikipedia.org/wiki/Bo%C3%B6tes_Void

OLD:
```
alt="Boötes Void: Το «Μεγάλο Κενό» του Σύμπαντος – Μυστήριο 330 Εκατομμυρίων Ετών Φωτός 🌌"
```
NEW:
```
alt="Ψηφιακή απεικόνιση ενός κοσμικού κενού ανάμεσα σε νήματα γαλαξιών, με σημειωμένη διάμετρο 330 εκατομμύρια έτη φωτός"
```
Evidence: Seen in 21_00.jpg.

## 23 — Γιατί κλείνουν οι τροχιές των πλανητών; Θεώρημα Be

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiOlHPnkjuuHrn4OF-OuDvwmTILlpB067stnfQT5s_XYcClswOSjHZkLCUoxrwRyBH6s6P8fZ7ydBMft7_ZZm1U4aIfWC1PIWT9JfnFH8l5GLPWSZJVXhfn7enIP0TSG6mr66QWDPn6mViAN_DKJCrNlDu1FJmzvJBRU6EVfM1rcWXy0lD0DQkuU4guJLU/s1536/14f76f6c-4920-44c8-a4cb-8eb6c783bac8.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="1024" data-original-width="1536" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiOlHPnkjuuHrn4OF-OuDvwmTILlpB067stnfQT5s_XYcClswOSjHZkLCUoxrwRyBH6s6P8fZ7ydBMft7_ZZm1U4aIfWC1PIWT9JfnFH8l5GLPWSZJVXhfn7enIP0TSG6mr66QWDPn6mViAN_DKJCrNlDu1FJmzvJBRU6EVfM1rcWXy0lD0DQkuU4guJLU/s1600/14f76f6c-4920-44c8-a4cb-8eb6c783bac8.png" /></a></div>
```
NEW:
```

```
Evidence: AI picture with faults: the rosette is drawn around a second body, not around the Sun, and the background has garbled formulas («C/d·dt»). The animated GIF below shows the subject correctly (all 114 frames checked). The picture had no alt.

OLD:
```
Μια μαθηματική ματιά στο γιατί το σύμπαν προτιμά τις ελλείψεις
```
NEW:
```
Μια μαθηματική ματιά στις ελλειπτικές τροχιές
```
Evidence: Overstatement.

OLD:
```
Γιατί οι πλανήτες δεν ακολουθούν “ροζετικές τροχιές”;
```
NEW:
```
Γιατί οι πλανήτες δεν διαγράφουν εμφανείς “ροζέτες”;
```
Evidence: They do trace very slow rosettes (precession, see below).

OLD:
```
γύρω από το κέντρο του Ήλιου
```
NEW:
```
γύρω από τον Ήλιο
```
Evidence: Wording.

OLD:
```
Αυτό το μοτίβο είναι εντυπωσιακό, συμμετρικό και αισθητικά τέλειο — αλλά η φύση <strong data-end="1236" data-start="1217">δεν το επιλέγει</strong>.
```
NEW:
```
Το μοτίβο είναι εντυπωσιακό, αλλά στους πλανήτες η στροφή είναι τόσο μικρή, που <strong>δεν φαίνεται</strong>.
```
Evidence: For Mercury the total is about 575″ per century (532″ + 43″). https://en.wikipedia.org/wiki/Apsidal_precession

OLD:
```
>, χωρίς αυτόν τον κυκλικό “χορό”.
```
NEW:
```
>: η μετατόπιση είναι πάρα πολύ αργή.
```
Evidence: All planets precess. «The apsidal precessions of the Earth and other planets are the result of a plethora of phenomena». https://en.wikipedia.org/wiki/Apsidal_precession

OLD:
```
οι τροχιές των σωμάτων που έλκονται από αυτή
```
NEW:
```
οι φραγμένες τροχιές των σωμάτων που έλκονται από αυτή
```
Evidence: Bertrand’s theorem speaks of bound orbits; parabolas and hyperbolas do not close. https://en.wikipedia.org/wiki/Bertrand%27s_theorem

OLD:
```
μόνο δύο είδη δυνάμεων μπορούν να παράγουν σταθερές, κλειστές τροχιές:
```
NEW:
```
μόνο για δύο είδη κεντρικών δυνάμεων <strong>όλες</strong> οι φραγμένες τροχιές είναι κλειστές:
```
Evidence: «there are only two types of central-force (radial) scalar potentials with the property that all bound orbits are also closed orbits». https://en.wikipedia.org/wiki/Bertrand%27s_theorem

OLD:
```
Όλες οι άλλες δυνάμεις — όπως <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi mathvariant="normal">/</mi><msup><mi>r</mi><mn>3</mn></msup></mrow><annotation encoding="application/x-tex">1/r^3</annotation></semantics></math></span></span>, <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi mathvariant="normal">/</mi><msup><mi>r</mi><mn>1.8</mn></msup></mrow><annotation encoding="application/x-tex">1/r^{1.8}</annotation></semantics></math></span></span>&nbsp;ή άλλες παραλλαγές — παράγουν <strong data-end="2354" data-start="2334">ανοιχτές τροχιές</strong>, δηλαδή <strong data-end="2383" data-start="2363">ροζετικά σχήματα</strong>.
```
NEW:
```
Για κάθε άλλη δύναμη υπάρχουν φραγμένες τροχιές που <strong>δεν κλείνουν</strong>. Με δύναμη ανάλογη του <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi mathvariant="normal">/</mi><msup><mi>r</mi><mn>1.8</mn></msup></mrow><annotation encoding="application/x-tex">1/r^{1.8}</annotation></semantics></math></span></span>, για παράδειγμα, οι σχεδόν κυκλικές τροχιές είναι <strong>ροζέτες</strong>: ο πλανήτης πηγαίνει από το πλησιέστερο στο μακρινότερο σημείο σε γωνία περίπου 164,3° αντί για 180°.
```
Evidence: Apsidal angle π/√(3−n) for F ∝ 1/rⁿ: n = 2 gives 180°, n = 1.8 gives 164.3168° (ar6A_calc.py). The other example of the post, 1/r³, is wrong: there non-circular orbits spiral to the centre or to infinity (n = 3 gives no stable circular orbit).

OLD:
```
Από την Ουράνια Αρμονία στο Χάος
```
NEW:
```
Αν η βαρύτητα ήταν λίγο διαφορετική
```
Evidence: «Chaos» is wrong: a rosette in a central field is a regular orbit.

OLD:
```
το Ηλιακό μας Σύστημα θα ήταν <strong data-end="2546" data-start="2511">ένα χάος από ροζετικές καμπύλες</strong>.<br data-end="2550" data-start="2547" />
Οι πλανήτες δεν θα ακολουθούσαν σταθερές πορείες· οι εποχές θα ήταν απρόβλεπτες, και η ζωή στη Γη ίσως δεν θα είχε ποτέ σταθερό ρυθμό να αναπτυχθεί.
```
NEW:
```
οι τροχιές των πλανητών θα ήταν <strong>ροζέτες</strong>. Κάθε πλανήτης θα επέστρεφε στο πλησιέστερο σημείο του προς τον Ήλιο κάθε φορά σε άλλη κατεύθυνση.
```
Evidence: The motion would stay regular and predictable; «unpredictable seasons» has no basis (seasons come from the tilt of the axis).

OLD:
```
δεν είναι απλώς μαθηματικό καπρίτσιο — είναι <strong data-end="2827" data-start="2794">η μαθηματική εγγύηση της ζωής</strong>.
```
NEW:
```
είναι συνέπεια του <strong>αντίστροφου τετραγώνου</strong>.
```
Evidence: Unsupported «mathematical guarantee of life».

OLD:
```
Υπάρχει, όμως, μια μικρή εξαίρεση:
```
NEW:
```
Στην πράξη οι έλξεις των άλλων πλανητών στρέφουν αργά όλες τις τροχιές. Πιο γνωστή είναι μια περίπτωση:
```
Evidence: See above. https://en.wikipedia.org/wiki/Apsidal_precession

OLD:
```
στο διάστημα.</p>
```
NEW:
```
στο διάστημα. Οι έλξεις των άλλων πλανητών εξηγούν περίπου 532″ (δεύτερα της μοίρας) ανά αιώνα, αλλά έμεναν ακόμη 43″ χωρίς εξήγηση.</p>
```
Evidence: «the perihelion precession rate due to general relativistic effects is 43″ per century. By comparison, the precession due to perturbations from the other planets in the Solar System is 532″ per century». https://en.wikipedia.org/wiki/Apsidal_precession

OLD:
```
η ισχυρή καμπύλωση του χωροχρόνου κοντά στον Ήλιο προκαλεί τη μικρή αυτή μετατόπιση
```
NEW:
```
η καμπύλωση του χωροχρόνου κοντά στον Ήλιο προκαλεί ακριβώς τα 43″ που έλειπαν
```
Evidence: «42.9799 … gravitoelectric effects … a general relativity effect». https://en.wikipedia.org/wiki/Tests_of_general_relativity

OLD:
```
Οι πλανήτες δεν χορεύουν ροζετικά γύρω από τον Ήλιο, επειδή το Σύμπαν υπακούει σε μια <strong data-end="3528" data-start="3499">τέλεια ισορροπία δυνάμεων</strong>.<br data-end="3532" data-start="3529" />
Αν η βαρύτητα ήταν ελάχιστα διαφορετική, η γεωμετρία του ουρανού θα άλλαζε ριζικά.
```
NEW:
```
Οι πλανήτες διαγράφουν σχεδόν ακριβείς ελλείψεις, επειδή η έλξη του Ήλιου μειώνεται με το <strong>τετράγωνο της απόστασης</strong>. Με λίγο διαφορετικό εκθέτη, οι τροχιές δεν θα έκλειναν.
```
Evidence: «Perfect balance of forces» is not the reason; the exponent 2 is (Bertrand). https://en.wikipedia.org/wiki/Bertrand%27s_theorem

OLD:
```
Η ελλειπτική τροχιά είναι η <strong data-end="3673" data-start="3646">υπογραφή της συμμετρίας</strong>, ο φυσικός τρόπος του σύμπαντος να μας λέει:</p><blockquote data-end="3778" data-start="3721">
<p data-end="3778" data-start="3723">«Η τάξη γεννιέται εκεί όπου οι νόμοι είναι ακριβείς.»
```
NEW:
```
Η ελλειπτική τροχιά είναι η <strong>υπογραφή του νόμου του Νεύτωνα</strong>:</p><blockquote>
<p>δύναμη \(1/r^2\) και φραγμένη κίνηση σημαίνουν έλλειψη.
```
Evidence: The «saying of the universe» is invented; replaced by the content.

OLD:
```
Mémoire sur l’intégration des équations du mouvement d’un point matériel attiré vers un centre fixe
```
NEW:
```
Théorème relatif au mouvement d’un point attiré vers un centre fixe
```
Evidence: Title of the 1873 paper: «Théorème relatif au mouvement d’un point attiré vers un centre fixe», C. R. Acad. Sci. 77, 849–853. https://en.wikipedia.org/wiki/Bertrand%27s_theorem

OLD:
```
alt="Ροζετική Τροχιά — Μια Εναλλακτική Κοσμική Συμφωνία"
```
NEW:
```
alt="Κινούμενο σχέδιο: σημείο που κινείται γύρω από ακίνητο κέντρο και σχηματίζει ροζέτα"
```
Evidence: Seen in all frames of the GIF.

OLD:
```
Ροζετική Τροχιά — Μια Εναλλακτική Κοσμική Συμφωνία</h2>
```
NEW:
```
Τι είναι η ροζετική τροχιά</h2>
```
Evidence: Heading says what follows.

## 24 — Ακτίνα Schwarzschild και πυκνότητα

OLD:
```
το <strong data-end="281" data-start="264">όριο διαφυγής</strong>
```
NEW:
```
η <strong>ταχύτητα διαφυγής</strong>
```
Evidence: v_e is the escape velocity.

OLD:
```
από ένα σώμα μάζας M και ακτίνας R είναι
```
NEW:
```
από ένα σφαιρικό σώμα μάζας M και ακτίνας R είναι
```
Evidence: Needed for the formula.

OLD:
```
είναι ~1 cm·
```
NEW:
```
είναι περίπου 9 χιλιοστά·
```
Evidence: python (G = 6.6743e-11, c = 299792458): 2GM/c² = 0.00887 m for the Earth, 2953 m for the Sun.

OLD:
```
>αστερόμαζες</strong> μαύρες τρύπες απαιτούν
```
NEW:
```
>αστρικές</strong> μαύρες τρύπες απαιτούν
```
Evidence: «Αστερόμαζες» is not a word (stellar-mass).

OLD:
```
ακόμη και συγκρίσιμες με το νερό. Αυτό είναι κεντρικό: σε τόσο «ήπιες» πυκνότητες δεν υπάρχει γνωστή φυσική που να σταματά τη βαρυτική κατάρρευση.
```
NEW:
```
ακόμη και συγκρίσιμες με του νερού ή μικρότερες: περίπου 1843 kg/m³ για 100 εκατομμύρια ηλιακές μάζες και μόλις 18 kg/m³ για ένα δισεκατομμύριο. Άρα για να σχηματιστεί μια τέτοια μαύρη τρύπα δεν χρειάζονται άγνωστες, ακραίες καταστάσεις της ύλης.
```
Evidence: python (G = 6.6743e-11, c = 299792458): ρ = M/(4/3·π·R_s³): 1842.85 kg/m³ for 10⁸ and 18.43 kg/m³ for 10⁹ solar masses.

OLD:
```
ισχύει η <strong data-end="1312" data-start="1288">αρχή της ισοδυναμίας</strong>: κάθε μορφή <strong data-end="1338" data-start="1325">ενέργειας</strong> (μάζα ηρεμίας, θερμική, πίεση) βαρυτικά «ζυγίζει».
```
NEW:
```
κάθε μορφή <strong>ενέργειας</strong> και η ίδια η πίεση παράγουν βαρύτητα.
```
Evidence: Pressure enters the field equations through the stress–energy tensor (ρ + 3p/c²); this is not the equivalence principle. https://en.wikipedia.org/wiki/Stress%E2%80%93energy_tensor

OLD:
```
στο βαρυτικό πεδίο (μέσω <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>E</mi><mo>=</mo><mi>m</mi><msup><mi>c</mi><mn>2</mn></msup></mrow><annotation encoding="application/x-tex">E=mc^2</annotation></semantics></math></span></span>), 
```
NEW:
```
στο βαρυτικό πεδίο, 
```
Evidence: Same: the pressure term is not derived from E = mc².

OLD:
```
Γι’ αυτό τα «μοντέλα πίεσης» δεν σώζουν ένα σώμα που πλησιάζει το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>R</mi><mi>s</mi></msub></mrow><annotation encoding="application/x-tex">R_s</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>, εκτός αν είναι πολύ «μακριά» από ισχυρά πεδία (όπως είμαστε εμείς, ο Ήλιος κ.λπ.).
```
NEW:
```
Γι’ αυτό καμία πίεση δεν σώζει ένα σώμα που πλησιάζει πολύ το \(R_s\): σύμφωνα με το θεώρημα του Buchdahl, μια στατική σφαίρα ρευστού πρέπει να έχει ακτίνα μεγαλύτερη από \(\tfrac98R_s\).
```
Evidence: The old sentence («unless it is far from strong fields, as we are, the Sun etc.») had no meaning. Buchdahl’s theorem: 2GM/(Rc²) < 8/9, i.e. R > 9/8·R_s. https://en.wikipedia.org/wiki/Buchdahl%27s_theorem

OLD:
```
οι μάζες του «αόρατου» αντικειμένου υπερβαίνουν σαφώς το θεωρητικό όριο <strong data-end="1931" data-start="1909">αστεριών νετρονίων</strong> (~3 – 3.5 <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>M</mi><mo>⊙</mo></msub></mrow><annotation encoding="application/x-tex">M_\odot</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>), 
```
NEW:
```
η μάζα του «αόρατου» αντικειμένου (για τον Cyg X-1, εκτιμήσεις από 14 έως 21 ηλιακές μάζες) υπερβαίνει σαφώς το θεωρητικό όριο των <strong>αστέρων νετρονίων</strong> (περίπου 2 έως 3 ηλιακές μάζες), 
```
Evidence: Limit: «additional work in the same year gave a more precise range of 2.2 to 2.9 solar masses», https://en.wikipedia.org/wiki/Tolman%E2%80%93Oppenheimer%E2%80%93Volkoff_limit ; Cygnus X-1: «about 21.2 times the mass of the Sun» (2021), «13.8 to 17.5» (2025), https://en.wikipedia.org/wiki/Cygnus_X-1

OLD:
```
Σ’ αυτές, όταν το σύστημα φτάνει το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>R</mi><mi>s</mi></msub></mrow><annotation encoding="application/x-tex">R_s</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>, η απαιτούμενη πυκνότητα είναι τόσο χαμηλή που η κατάρρευση είναι… <strong data-end="2275" data-start="2260">αναπόφευκτη</strong>.
```
NEW:
```
Σε αυτές, όπως είδαμε, η πυκνότητα που αντιστοιχεί στο \(R_s\) είναι χαμηλή. Αν μια τόσο μεγάλη μάζα συγκεντρωθεί μέσα σε αυτή την ακτίνα, η κατάρρευση είναι <strong>αναπόφευκτη</strong>.
```
Evidence: Logic: not the low density makes the collapse inevitable, but the mass inside R_s.

OLD:
```
Γρήγορα νοητικά πειράματα (για την τάξη ή το blog)
```
NEW:
```
Γρήγορα νοητικά πειράματα
```
Evidence: Leftover note to the author.

OLD:
```
είναι πολύ μικρότερο από ατομικό πυρήνα.
```
NEW:
```
για 70 κιλά είναι περίπου \(10^{-25}\) μέτρα, ενώ ένας ατομικός πυρήνας έχει μέγεθος περίπου \(10^{-15}\) μέτρα.
```
Evidence: python (G = 6.6743e-11, c = 299792458): 70 kg → 1.04e-25 m.

OLD:
```
Αφηρημένη απεικόνιση μαύρης τρύπας: ακτίνα Schwarzschild, καμπύλωση χωροχρόνου και εισροή ύλης.
```
NEW:
```
Ψηφιακή σύνθεση: ένα ρολόι τσέπης στο κέντρο μιας πολύχρωμης σπειροειδούς δίνης στο διάστημα
```
Evidence: Seen in 24_00.jpg: a clock, no Schwarzschild radius.

OLD:
```
αλλά όχι κοντά στο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>R</mi><mi>s</mi></msub></mrow><annotation encoding="application/x-tex">R_s</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span>;
```
NEW:
```
αλλά όχι κοντά στο \(R_s\); (Επειδή εκεί η ίδια η πίεση ενισχύει το βαρυτικό πεδίο.)
```
Evidence: The question had no answer; it follows from the text.

OLD:
```
Η <strong data-end="2331" data-start="2303">Γεωμετρία του χωροχρόνου</strong> (ΓΘΣ) + το απλό <strong data-end="2371" data-start="2348">ενεργειακό ισοζύγιο</strong> οδηγούν σε μαύρες τρύπες <strong data-end="2406" data-start="2397">χωρίς</strong> να χρειάζεται να ξέρουμε την «εξωτική» μικροφυσική ακραίων πυκνοτήτων.
```
NEW:
```
Η <strong>γεωμετρία του χωροχρόνου</strong> στη ΓΘΣ οδηγεί σε μαύρες τρύπες <strong>χωρίς</strong> να χρειάζεται να ξέρουμε την «εξωτική» μικροφυσική ακραίων πυκνοτήτων.
```
Evidence: «simple energy balance» belongs to nothing in the text.

OLD:
```
<span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord"><span class="mord mathnormal">R</span><span class="msupsub"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist"><span class="pstrut"></span><span class="sizing reset-size6 size3 mtight"><span class="mord mathnormal mtight">s</span></span></span><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span> 
```
NEW:
```
</span> 
```
Evidence: Leftover KaTeX copy: «Rs» was printed twice.

## IMG 4: AI-made portrait of d’Alembert with an invented document «Essai sur le Calcul intégral 1747» and two waves that are not the two halves of φ; removed, replaced by an exact SVG (edit above).
## IMG 5: garbled inscriptions («La lace», «dx/dx», «x = 1/x»); removed, the text has the same list.
## IMG 14: AI portrait, false Armenian script, false equalities; removed, replaced by an SVG of problem 7.
## IMG 15: shows neither two beams nor interference; removed, replaced by an SVG.
## IMG 18: kept; the dish is the Green Bank Telescope (USA), not the GMRT; said in a caption.
## IMG 23: first picture (rosette around the wrong body, garbled formulas) removed; the GIF (114 frames) is right and stays.

## TITLE 0: Δx και dx: Ποια είναι η διαφορά και πώς συνδέονται με την παράγωγο;
## TITLE 1: Μαθηματικά f(x), Φυσική f′(x), Χημεία f″(x), Βιολογία f‴(x): Τι λέει το αστείο;
## TITLE 2: Ρυθμός μεταβολής και παράγωγος: Ταχύτητα, κλίση και μονάδες με παραδείγματα
## TITLE 3: Carl Jacobi: Ελλειπτικές συναρτήσεις, ορίζουσα Jacobi και ταυτότητα Jacobi
## TITLE 4: Η εξίσωση της δονούμενης χορδής: Η λύση του d’Alembert (1747) και η διαμάχη με τον Euler
## TITLE 5: Δέκα μέθοδοι επίλυσης διαφορικών εξισώσεων: Από χωριζόμενες μεταβλητές έως Laplace
## TITLE 6: Τι είναι οι διαφορικές εξισώσεις και πού χρησιμοποιούνται;
## TITLE 7: Κοράλλια και υπερβολική γεωμετρία: Από το λογιστικό μοντέλο στα πλεκτά της Taimiņa
## TITLE 8: Λογάριθμοι στα οικονομικά: Χρόνος διπλασιασμού, λογαριθμικές αποδόσεις και κλίμακες
## TITLE 9: Πώς ο Jacob Bernoulli έφτασε στον αριθμό e μελετώντας τον ανατοκισμό (1683)
## TITLE 10: Γιατί ο αριθμός e θεωρείται «φυσικός»; Εκθετική αύξηση και η εξίσωση dN/dt = kN
## TITLE 11: Αριθμός e = 2,71828…: Ορισμός ως όριο, άρρητος και υπερβατικός
## TITLE 12: Ο αριθμός e σε τόκους, ψύξη τσαγιού, ραδιενέργεια και κρεμασμένο σχοινί
## TITLE 13: Αριθμός e: Πώς χωρίζουμε το 10 σε ίσα μέρη με το μέγιστο γινόμενο;
## TITLE 14: Ανανίας ο Σιρακηνός: Αριθμητικά προβλήματα με κλάσματα από την Αρμενία του 7ου αιώνα
## TITLE 15: Παράδοξο του Vavilov: Παραβιάζει η συμβολή του φωτός τη διατήρηση της ενέργειας;
## TITLE 16: Πόση ενέργεια περιέχει μάζα 1 κιλού; Υπολογισμός με τον τύπο E = mc²
## TITLE 17: Τι είναι η μάζα; Αδρανειακή, βαρυτική και η σχέση της με την ενέργεια (E = mc²)
## TITLE 18: Ραδιοσήμα υδρογόνου από γαλαξία που το φως του ταξίδεψε σχεδόν 9 δισ. χρόνια
## TITLE 19: Αστεροσκοπείο Vera Rubin: Η πρώτη εικόνα με 10 εκατομμύρια γαλαξίες
## TITLE 20: Ασυμφωνία του Hubble και σκοτεινή ενέργεια: Σε τι διαφέρουν;
## TITLE 21: Κενό του Βοώτη (Boötes Void): 60 γαλαξίες σε διάμετρο 330 εκατομμυρίων ετών φωτός
## TITLE 22: Johannes Kepler: Η δίκη της μητέρας του για μαγεία και οι τρεις νόμοι των πλανητών
## TITLE 23: Γιατί κλείνουν οι τροχιές των πλανητών; Θεώρημα Bertrand και προήγηση του Ερμή
## TITLE 24: Ακτίνα Schwarzschild και πυκνότητα: Πότε μια μάζα γίνεται μαύρη τρύπα;

## UNVERIFIED
- 15: the text of Fabrikant’s article «Парадокс Вавилова» (Kvant 2020/1) could not be opened (mathnet.ru and kvant.digital 403); only its existence and subject heading are confirmed. The physics in the edit is checked by computation.
- 4: «from the 1760s d’Alembert and Euler studied PDEs as objects in their own right»: searched with WebSearch and MacTutor, Britannica answers 403; no support found, sentence replaced.
- 7: the Smithsonian page answers 403 to scripts (bot block); Wikipedia (Daina Taimiņa) confirms the 1997 workshop and the crocheted hyperbolic planes; text kept.

## NOTES
- For deleted posts (9, 10, 11, 16, 22) no edits are given; titles and descriptions are listed only for completeness.
- 8: the picture has a small notation slip (log_n M = 1/log_m N mixes small and capital letters); kept.
- 19: links to Skyviewer, CBS, Mint, arXiv, Maths Careers, TED, McGill and YouTube were opened (200).
- 20: DESI map checked against NOIRLab noirlab2512c: colours, «less than 0.1 %» and credit C. Lamman are right.
- 13, 12, 3, 1: language buttons tested in Chromium, each shows only its own text.

## DESC
- 0: Τι σημαίνουν το Δx και το dx, πώς τα συνδέει ο ορισμός της παραγώγου και πότε το πηλίκο Δf/Δx προσεγγίζει το df/dx.
- 1: Ένα αστείο αντιστοιχίζει Μαθηματικά, Φυσική, Χημεία και Βιολογία με την f και τις τρεις πρώτες παραγώγους της. Δίγλωσσο κείμενο.
- 2: Η παράγωγος ως στιγμιαία ταχύτητα και ως κλίση καμπύλης, με μονάδες μέτρησης, παραδείγματα και μια λυμένη άσκηση.
- 3: Η ζωή και το έργο του Carl Jacobi: ελλειπτικές συναρτήσεις, ορίζουσα Jacobi, εξίσωση Hamilton–Jacobi και ταυτότητα Jacobi.
- 4: Η κυματική εξίσωση της χορδής, η λύση του d’Alembert με δύο αντίθετα κύματα και η διαμάχη με τον Euler για την έννοια της συνάρτησης.
- 5: Δέκα αναλυτικές και αριθμητικές μέθοδοι για διαφορικές εξισώσεις, με τη μορφή εξίσωσης στην οποία ταιριάζει η καθεμία.
- 6: Εισαγωγή στις διαφορικές εξισώσεις με το παράδειγμα της σταθερής ταχύτητας, εφαρμογές στις επιστήμες και τρόπους λύσης.
- 7: Ένα απλό μοντέλο ανάπτυξης κοραλλιών, η περιφέρεια κύκλου στο υπερβολικό επίπεδο και τα πλεκτά μοντέλα της Daina Taimiņa.
- 8: Ορισμός του λογαρίθμου και χρήσεις στα οικονομικά: συνεχής ανατοκισμός, λογαριθμικές αποδόσεις, λογαριθμικές κλίμακες.
- 9: Πώς το ερώτημα του Jacob Bernoulli για τον όλο και συχνότερο ανατοκισμό οδήγησε στον ορισμό του αριθμού e ως όριο.
- 10: Ο αριθμός e ως όριο της (1 + 1/n)ⁿ και η εμφάνισή του όπου ο ρυθμός μεταβολής είναι ανάλογος του μεγέθους.
- 11: Σύντομη παρουσίαση του αριθμού e: ο ορισμός του ως όριο, τα πρώτα ψηφία του και οι ιδιότητές του.
- 12: Πού εμφανίζεται ο αριθμός e: συνεχής ανατοκισμός, ψύξη, ραδιενεργή διάσπαση και αλυσοειδής καμπύλη. Δίγλωσσο κείμενο.
- 13: Ο αριθμός e ως όριο, η σχέση του με τον ανατοκισμό και το πρόβλημα του μέγιστου γινομένου όταν χωρίζουμε το 10 σε ίσα μέρη.
- 14: Τέσσερα προβλήματα του Ανανία του Σιρακηνού με κλάσματα και κίνηση, οι εξισώσεις τους και οι απαντήσεις που σώζονται.
- 15: Δύο στενές δέσμες φωτός φαίνεται να δίνουν μόνο φως ή μόνο σκοτάδι. Η περίθλαση εξηγεί γιατί η ενέργεια διατηρείται.
- 16: Υπολογισμός της ενέργειας που αντιστοιχεί σε μάζα ενός κιλού με τον τύπο του Einstein E = mc².
- 17: Διαφορετικοί τρόποι να περιγράψουμε τη μάζα, αδρανειακή και βαρυτική μάζα, και η ενέργεια που αντιστοιχεί σε ένα κιλό.
- 18: Το ραδιοτηλεσκόπιο GMRT κατέγραψε εκπομπή υδρογόνου από πολύ μακρινό γαλαξία χάρη στην ενίσχυση ενός βαρυτικού φακού.
- 19: Η εικόνα του Σμήνους της Παρθένου από το αστεροσκοπείο Rubin, η κάμερα των 3,2 gigapixel και η δεκαετής χαρτογράφηση LSST.
- 20: Ο χάρτης του DESI, οι δύο ασύμβατες τιμές της σταθεράς του Hubble και σε τι διαφέρει το πρόβλημα από τη σκοτεινή ενέργεια.
- 21: Τι είναι το Κενό του Βοώτη, πόσο μεγάλο είναι, πόσους γαλαξίες περιέχει και πώς πιστεύεται ότι σχηματίστηκε.
- 22: Ο Johannes Kepler υπερασπίστηκε τη μητέρα του σε δίκη για μαγεία και διατύπωσε τους τρεις νόμους της κίνησης των πλανητών.
- 23: Γιατί η δύναμη 1/r² δίνει κλειστές τροχιές, τι λέει το θεώρημα του Bertrand και γιατί η τροχιά του Ερμή στρέφεται αργά.
- 24: Ταχύτητα διαφυγής, ακτίνα Schwarzschild και πυκνότητα: γιατί η πίεση δεν σταματά την κατάρρευση κοντά σε αυτή την ακτίνα.
