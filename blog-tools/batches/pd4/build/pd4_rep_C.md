# pd4 group C: posts 34–49

## 35 — π = 0
OLD:
```
<div class="separator" style="clear: both; text-align: justify;">Βρείτε σε ποιο από τα παρακάτω βήματα υπάρχει λάθος, με αποτέλεσμα να έχουμε αυτό το λανθασμένο αποτέλεσμα.</div>
```
NEW:
```
<div style="text-align: justify;">Από τη σωστή ταυτότητα του Euler \(e^{i\pi}+1=0\) η παρακάτω «απόδειξη» καταλήγει στο \(\pi=0\). Βρείτε ποιο βήμα είναι λάθος.</div>
```
Evidence: Layout: text stood inside a div.separator; clumsy sentence («λανθασμένο αποτέλεσμα» twice). Image 35_00 viewed: starts from e^{iπ}+1=0, ends in π=0.

OLD:
```
alt="$π=0$"/></a></div>
</article>
```
NEW:
```
alt="Τα βήματα μιας ψευδοαπόδειξης ότι π = 0, με αρχή την ταυτότητα του Euler"/></a></div>
<h3>Τα βήματα</h3>
<ol style="line-height: 2;">
<li>\(e^{i\pi}+1=0\), άρα \(e^{i\pi}=-1\)</li>
<li>\(\left(e^{i\pi}\right)^2=(-1)^2\), άρα \(e^{2i\pi}=1\)</li>
<li>\(e^{2i\pi}e=e\), άρα \(e^{2i\pi+1}=e\)</li>
<li>\(\left(e^{2i\pi+1}\right)^{2i\pi+1}=e\)</li>
<li>\(e^{(2i\pi+1)(2i\pi+1)}=e\)</li>
<li>\(e^{-4\pi^2+4i\pi+1}=e\)</li>
<li>\(e^{-4\pi^2}e^{4i\pi}e^1=e\), άρα \(e^{-4\pi^2}e^{4i\pi}=1\)</li>
<li>\(e^{-4\pi^2}=1\)</li>
<li>\(\ln\left(e^{-4\pi^2}\right)=\ln 1\), άρα \(-4\pi^2=0\) και \(\pi=0\)</li>
</ol>
<h3>Πού είναι το λάθος</h3>
<p style="text-align: justify;">Στο βήμα 5. Ο κανόνας \(\left(e^x\right)^y=e^{xy}\) ισχύει για πραγματικούς \(x,y\), όχι όμως γενικά για μιγαδικούς. Το βήμα 4 είναι σωστό με την κύρια τιμή της δύναμης, γιατί η βάση \(e^{2i\pi+1}\) είναι απλώς ο αριθμός \(e\). Αντίθετα, στο βήμα 5 ισχύει</p>
<div>\[ e^{(2i\pi+1)^2}=e\cdot e^{-4\pi^2}\approx 1{,}95\cdot 10^{-17}, \]</div>
<p style="text-align: justify;">αριθμός πολύ διαφορετικός από το \(e\). Όλα τα υπόλοιπα βήματα είναι σωστά. Το παράδοξο αυτό το είχε βρει ο Thomas Clausen το 1827.</p>
</article>
```
Evidence: Transcription of image 35_00 (the picture was the only content) and the missing resolution. pd4C_calc.py (mpmath, 30 digits): principal value (e^z)^z = 2.71828182846 for z=1+2πi, but e^(z·z) = 1.94551938331e-17; e^(-4π²) = 7.15716583519e-18; e^(4πi)=1. Source: Wikipedia raw «Exponentiation»: «The identity (e^x)^y = e^{xy} holds for real numbers x and y, but assuming its truth for complex numbers leads to the following paradox, discovered in 1827 by Clausen» with the same steps (n=1).

## 36 — Το κινέζικο δωμάτιο
OLD:
```
</iframe></div></div>
</article>
```
NEW:
```
</iframe></div></div>
<p style="text-align: justify;">Το <strong>κινέζικο δωμάτιο</strong> είναι ένα νοητικό πείραμα που δημοσίευσε ο Αμερικανός φιλόσοφος John Searle το 1980. Ο Searle φαντάζεται τον εαυτό του κλεισμένο σε ένα δωμάτιο. Κάτω από την πόρτα τού περνούν σημειώματα στα κινέζικα, γλώσσα που δεν ξέρει καθόλου. Ακολουθώντας τις οδηγίες ενός προγράμματος, επιστρέφει τα σωστά κινέζικα σύμβολα, και όσοι είναι έξω νομίζουν ότι μέσα υπάρχει κάποιος που μιλά κινέζικα.</p>
<p style="text-align: justify;">Το συμπέρασμά του είναι ότι ένα πρόγραμμα μπορεί να δίνει την εντύπωση της κατανόησης χωρίς να υπάρχει πραγματική κατανόηση. Το επιχείρημα αμφισβητείται ακόμη. Μια συνηθισμένη απάντηση είναι ότι ο άνθρωπος δεν καταλαβαίνει κινέζικα, τα καταλαβαίνει όμως το σύστημα ως σύνολο.</p>
<p style="text-align: justify;">Το σύντομο βίντεο είναι στα αγγλικά, από τη σειρά «60-Second Adventures in Thought» του Ανοικτού Πανεπιστημίου της Βρετανίας (κανάλι OpenLearn).</p>
</article>
```
Evidence: Bare video, alive (oembed: «The Chinese Room - 60-Second Adventures in Thought (3/6)», channel «OpenLearn from The Open University»). SEP https://plato.stanford.edu/entries/chinese-room/ : «first published in a 1980 article by American philosopher John Searle … Searle imagines himself alone in a room following a computer program for responding to Chinese characters slipped under the door … programming a digital computer may make it appear to understand language but could not produce real understanding»; «“perhaps the most common reply” is the Systems Reply … while the man running the program does not understand Chinese, the system as a whole does». No other post of the blog has this subject.

## 41 — Δίδυμοι: πλήρης λύση
OLD:
```
</iframe></div></div>
</article>
```
NEW:
```
</iframe></div></div>
<p style="text-align: justify;">Ένας από δύο διδύμους ταξιδεύει με σταθερή ταχύτητα κοντά σε εκείνη του φωτός, γυρίζει και επιστρέφει. Κατά την ειδική σχετικότητα, το ρολόι που κινείται πηγαίνει πιο αργά, άρα ο ταξιδιώτης θα είναι νεότερος. Για εκείνον όμως κινείται η Γη. Γιατί δεν βρίσκει νεότερο τον αδελφό του;</p>
<p style="text-align: justify;"><strong>Η εξήγηση.</strong> Οι δύο ρόλοι δεν είναι συμμετρικοί, γιατί μόνο ο ταξιδιώτης αλλάζει ταχύτητα. Στη στροφή αλλάζει και το ποια γεγονότα στη Γη θεωρεί ταυτόχρονα με το δικό του «τώρα».</p>
<p style="text-align: justify;"><strong>Παράδειγμα.</strong> Με ταχύτητα \(0{,}6c\), σε \(10\) χρόνια της Γης το ρολόι του ταξιδιώτη γράφει</p>
<div>\[ 10\sqrt{1-0{,}6^2}=8\ \text{χρόνια}. \]</div>
<p style="text-align: justify;">Στη διάρκεια των δύο σκελών ο ταξιδιώτης υπολογίζει ότι στη Γη πέρασαν \(8\cdot 0{,}8=6{,}4\) χρόνια. Τα \(3{,}6\) που λείπουν αντιστοιχούν στη στροφή. Συμφωνούν λοιπόν και οι δύο ότι ο ταξιδιώτης γέρασε λιγότερο.</p>
<p style="text-align: justify;">Το βίντεο, στα αγγλικά, είναι του καναλιού minutephysics και εξηγεί την ίδια ιδέα με διαγράμματα χώρου και χρόνου.</p>
</article>
```
Evidence: Bare video, alive (oembed: «Complete Solution To The Twins Paradox», minutephysics). Computation: 10·sqrt(1−0,36)=8, 8·0,8=6,4, 10−6,4=3,6. Caption transcript at https://rosetta.to/u/minutephysics/complete-solution-to-the-twins-paradox : «10 seconds would pass for me and I'd calculate 8 seconds as passing for you 8 seconds would pass for you and you'd calculate 6.4 seconds as passing for me during your outward and return Journeys and 3.6 seconds … during your acceleration». Wikipedia raw «Twin paradox»: «This contention assumes that the twins' situations are symmetrical and interchangeable, an assumption that is not correct».

## 43 — Παράδοξο του Hooper
OLD:
```
δημοσίευσε το παράδοξο αυτό το 1774. Το επάνω
```
NEW:
```
δημοσίευσε το παράδοξο αυτό το 1774, στο βιβλίο του <em>Rational Recreations</em>. Δεν ήταν ο πρώτος: το βιβλίο του ήταν σε μεγάλο βαθμό διασκευή ενός γαλλικού έργου του Edmé-Gilles Guyot (1769). Το επάνω
```
Evidence: Wikipedia raw «Hooper's paradox»: «William Hooper published the paradox in 1774 in his book Rational Recreations … However Hooper was not the first to publish this geometric fallacy, since Hooper's book was largely an adaption of Edmé-Gilles Guyot's Nouvelles récréations physiques et mathématiques, which had been published in France in 1769».

OLD:
```
δίνοντας ένα εμβαδόν $30$
```
NEW:
```
με εμβαδόν $30$
```
Evidence: Language. 10·3=30.

OLD:
```
<div style="text-align: justify;">Από πού προήλθαν οι δύο επιπλέον μονάδες;</div>
```
NEW:
```
<div style="text-align: justify;">Από πού προήλθαν οι δύο επιπλέον μονάδες;</div>
<h3>Η εξήγηση</h3>
<p style="text-align: justify;">Τα κομμάτια του κάτω σχήματος δεν είναι ίδια με τα επάνω. Στο επάνω ορθογώνιο η διαγώνιος έχει κλίση $\frac{3}{10}$. Το ορθογώνιο τρίγωνο με οριζόντια πλευρά $6$ έχει λοιπόν ύψος $6\cdot\frac{3}{10}=1{,}8$ και όχι $2$, όπως σχεδιάστηκε κάτω.</p>
<p style="text-align: justify;">Με τα πραγματικά κομμάτια τα δύο κάτω ορθογώνια έχουν εμβαδά</p>
<div>$$\begin{aligned} 6\cdot 1{,}8&=10{,}8\\ 4\cdot(3+1{,}8)&=19{,}2 \end{aligned}$$</div>
<p style="text-align: justify;">με άθροισμα ακριβώς $30$. Στο σχέδιο το πρώτο παρουσιάζεται μεγαλύτερο κατά $1{,}2$ και το δεύτερο κατά $0{,}8$, δηλαδή μαζί κατά $2$.</p>
```
Evidence: Resolution was missing. pd4C_calc.py: triangle 6×1,8 has area 27/5, trapezoid (3 and 1,8, width 4) 48/5, twice their sum = 30; excess 12−10,8=6/5 and 20−19,2=4/5. Image 43_00: cuts at 4 and 6 units, lower slopes 2/6 and 1/4 against 3/10 above. Wikipedia raw: «measures 2 units in the original shape but only 1.8 units in the rectangle».

OLD:
```
alt="Hooper's paradox"
```
NEW:
```
alt="Παράδοξο του Hooper: ορθογώνιο 10×3 με εμβαδόν 30 και κάτω δύο ορθογώνια 6×2 και 4×5 με εμβαδόν 32"
```
Evidence: English alt.

## 44 — The Portal Paradox
OLD:
```
</iframe></div></div>
</article>
```
NEW:
```
</iframe></div></div>
<p style="text-align: justify;">Στο βιντεοπαιχνίδι <em>Portal</em> δύο πύλες συνδέουν δύο σημεία του χώρου: ό,τι μπαίνει από τη μία βγαίνει αμέσως από την άλλη, με την ίδια ταχύτητα. Τι γίνεται όμως αν ο κύβος είναι ακίνητος και κινείται η πύλη, πέφτοντας γρήγορα επάνω του;</p>
<ul>
<li><strong>Α.</strong> Ο κύβος βγαίνει χωρίς ταχύτητα, αφού δεν είχε καμία πριν.</li>
<li><strong>Β.</strong> Ο κύβος εκτοξεύεται, αφού κινούνταν ως προς την πύλη.</li>
</ul>
<p style="text-align: justify;">Η ταχύτητα ορίζεται μόνο σε σχέση με κάτι άλλο. Το ερώτημα λοιπόν είναι ως προς τι τη μετράμε: ως προς το περιβάλλον (Α) ή ως προς την κάθε πύλη (Β).</p>
<p style="text-align: justify;">Στο βίντεο (στα αγγλικά, κανάλι minutephysics) ο Henry Reich θεωρεί φυσικότερη τη Β. Προσθέτει όμως ότι δεν πρόκειται για πραγματικό παράδοξο: οι πύλες είναι φανταστικές και η απάντηση εξαρτάται από το πώς θα ορίσουμε ότι λειτουργούν.</p>
</article>
```
Evidence: Bare video, alive (oembed: «The Portal Paradox», minutephysics). Transcript at https://rosetta.to/u/minutephysics/the-portal-paradox : «if objects have to enter and exit the portals with the same speed, then what's that speed being measured relative to?»; «My personal opinion is that the most physically natural option is B»; «the portal paradox is not a paradox - the answer depends on how the portals themselves actually work, which, since they're fictional, is up to you to decide».

## 45 — Another Portal Paradox
OLD:
```
</iframe></div></div>
</article>
```
NEW:
```
</iframe></div></div>
<p style="text-align: justify;">Οι πύλες του βιντεοπαιχνιδιού <em>Portal</em> μεταφέρουν αμέσως ένα αντικείμενο από το ένα άκρο στο άλλο. Το βίντεο εξετάζει δύο ακόμη ερωτήματα:</p>
<ul>
<li>Μια πύλη πέφτει πάνω σε έναν ακίνητο κύβο και σταματά στη μέση του. Ο κύβος μένει στη θέση του, κόβεται στα δύο ή περνά;</li>
<li>Κλείνουμε έναν κύβο ανάμεσα σε δύο συνδεδεμένες πύλες. Τι γίνεται όταν ο κύβος συναντήσει τον εαυτό του;</li>
</ul>
<p style="text-align: justify;">Κατά το βίντεο, στην πρώτη περίπτωση ο κύβος πιθανότατα βγαίνει ολόκληρος με τη μισή ταχύτητα, εκτός αν είναι τόσο εύθραυστος που σπάει. Στη δεύτερη ο κύβος σπρώχνει τον εαυτό του. Αν είναι αδύναμος, συνθλίβεται. Αν είναι ανθεκτικός, οι πύλες σταματούν ή απωθούνται, όπως ζητά ο τρίτος νόμος του Νεύτωνα.</p>
<p style="text-align: justify;">Οι πύλες είναι φανταστικές, επομένως δεν υπάρχει μία σωστή απάντηση. Το βίντεο είναι στα αγγλικά, από το κανάλι minutephysics.</p>
</article>
```
Evidence: Bare video, alive (oembed: «Another Portal Paradox», minutephysics). Transcript at https://rosetta.to/u/minutephysics/another-portal-paradox : «if the cube is super fragile it should tear in half but more likely it'll just shoot out of the blue portal with half the speed»; «until the cube hits itself at which point if the cube is weak it'll crumple but if it's strong the portals should stop or even get pushed back apart»; «obviously portals are fictional and there's no correct answer».

## 46 — Geometricaly Crisis
OLD:
```
alt="Geometricaly Crisis"/></a></div>
</article>
```
NEW:
```
alt="Δύο ορθογώνια τρίγωνα 5×12 σε τετραγωνισμένο χαρτί, χωρισμένα σε χρωματιστά κομμάτια· στο αριστερό υπάρχει ένα επιπλέον καφέ τετράγωνο"/></a></div>
<p style="text-align: justify;">Τα δύο τρίγωνα μοιάζουν ίδια: κάθετες πλευρές \(5\) και \(12\). Το αριστερό αποτελείται από το μπλε, το πράσινο, το κίτρινο, το πορτοκαλί κομμάτι και ένα καφέ τετραγωνάκι. Το δεξί σχηματίζεται από τα ίδια κομμάτια, χωρίς το καφέ. «Λοιπόν, πού είναι;» ρωτά το ένα. «Πού είναι <em>τι</em>;» απαντά το άλλο. Πού πήγε το τετραγωνάκι;</p>
<h3>Η εξήγηση</h3>
<p style="text-align: justify;">Κανένα από τα δύο σχήματα δεν είναι ακριβώς τρίγωνο. Η μεγάλη πλευρά του μπλε τριγώνου έχει κλίση \(\frac52=2{,}5\), του πράσινου \(\frac73\approx 2{,}33\), ενώ του τριγώνου \(5\times 12\) είναι \(\frac{12}{5}=2{,}4\). Η «υποτείνουσα» σπάει λοιπόν λίγο: αριστερά προς τα έξω, δεξιά προς τα μέσα.</p>
<p style="text-align: justify;">Ένα πραγματικό τρίγωνο θα είχε εμβαδόν \(30\). Τα κομμάτια δίνουν</p>
<div>\[ \begin{aligned} \text{αριστερά: } & 5+10{,}5+15=30{,}5\\ \text{δεξιά: } & 5+10{,}5+14=29{,}5 \end{aligned} \]</div>
<p style="text-align: justify;">Η διαφορά είναι \(1\), όσο ακριβώς το καφέ τετραγωνάκι.</p>
</article>
```
Evidence: Bare picture with English speech bubbles. Cells counted in image 46_00 (cell 24,15 px): both outlines 5×12; blue 2×5 (area 5), green 3×7 (10,5), left block 3×5=15 = yellow 8 + orange 6 + brown 1, right block 2×7=14 = yellow 8 + orange 6. pd4C_calc.py: 61/2 and 59/2, true triangle 30, slopes 5/2, 7/3, 12/5. Left the steeper piece is at the bottom: at 2 units the border is at 5 > 4,8 (outwards); right at 7 < 7,2 (inwards).

## 49 — Peirce–Putnam
OLD:
```
Διαιρέστε το διάστημα γραμμής AΔ στο σημείο P και διαχωρίστε τα μισά σε μικρή απόσταση.
```
NEW:
```
Κόψτε το ευθύγραμμο τμήμα ΑΔ στο σημείο P και απομακρύνετε λίγο τα δύο κομμάτια.
```
Evidence: Literal machine translation of «Divide line interval AD at point P and separate the halves by a short distance» (https://www.futilitycloset.com/2024/04/09/the-peirce-putnam-paradox/); Latin A in «AΔ».

OLD:
```
Τι συνέβη στο σημείο P ; Έγινε σημείο Β ή Γ ;
```
NEW:
```
Τι συνέβη στο σημείο P; Έγινε το σημείο Β ή το Γ;
```
Evidence: Spaces before the question mark; same source «Did it become point B or C?».

OLD:
```
τα δύο σημεία B και Γ , πώς
```
NEW:
```
τα δύο σημεία Β και Γ, πώς
```
Evidence: Latin B, stray space.

OLD:
```
ήταν ένα αδιάστατο αντικείμενο;</div>
```
NEW:
```
ήταν ένα αδιάστατο αντικείμενο;</div>
<p style="text-align: justify;"><strong>Μια μαθηματική απάντηση.</strong> Αν η ευθεία είναι το σύνολο των πραγματικών αριθμών, το σημείο P δεν διπλασιάζεται. Όπως διατύπωσε ο Dedekind το 1872, κάθε χωρισμός των αριθμών σε «αριστερά» και «δεξιά» γίνεται από έναν και μόνο αριθμό. Το P ανήκει λοιπόν σε ένα μόνο από τα δύο κομμάτια, και το άλλο μένει χωρίς άκρο:</p>
<div>\[ [\text{Α},\text{P}]\ \text{ και }\ (\text{P},\text{Δ}] \]</div>
<p style="text-align: justify;">ή το αντίστροφο. Αν σχεδιάσουμε και τα δύο κομμάτια με άκρο, έχουμε προσθέσει ένα σημείο.</p>
<p style="text-align: justify;">Ο Charles Sanders Peirce δεν δεχόταν αυτή την εικόνα. Γι’ αυτόν ένα συνεχές δεν μπορεί να είναι απλή συλλογή από ξεχωριστά σημεία.</p>
```
Evidence: The post stopped at the question. SEP «Continuity and Infinitesimals» (https://plato.stanford.edu/entries/continuity/), Dedekind 1872 §5: «if the system ℜ of all real numbers divides into two classes … such that every number a1 of the class A1 is less than every number a2 of the class A2, then there exists one and only one number by which this separation is produced»; on Peirce: «he held that the cohesiveness of a continuum rules out the possibility of it being a mere collection of discrete individuals, or points, in the usual sense». A partition puts P in exactly one class, so [A,P]∪(P,Δ] or [A,P)∪[P,Δ].

OLD:
```
εκδ., Peirce and Contemporary Thought: Philosophical Inquiries , 1995, via Piotr Łukowski, 
```
NEW:
```
επιμ., Peirce and Contemporary Thought: Philosophical Inquiries, 1995, μέσω του Piotr Łukowski, 
```
Evidence: Citation confirmed at the futilitycloset page above; stray space, English «via».

OLD:
```
http://www.futilitycloset.com/?action=user_content_redirect&amp;uuid=2a0bfeb247c5f069f15ab9b010dec4308e59fd7ae1363d16f15f893f771e83b9&amp;blog_id=91506090&amp;post_id=67185&amp;user_id=0&amp;subs_id=526462641&amp;signature=d8dee749b4d9f871aac678985290ec20&amp;email_name=new-post&amp;user_email=x&amp;encoded_url=aHR0cHM6Ly9hcmNoaXZlLm9yZy9kZXRhaWxzL3BhcmFkb3hlczAwMDBsdWtvL3BhZ2UvMTgwL21vZGUvMnVwP3ZpZXc9dGhlYXRlcg=
```
NEW:
```
https://www.futilitycloset.com/2024/04/09/the-peirce-putnam-paradox/
```
Evidence: PRIVACY: the href is a newsletter tracking link that contains a private e-mail address and signature. Replaced by the public source page (HTTP 200). The tracking target, decoded from encoded_url, is https://archive.org/details/paradoxes0000luko (HTTP 200).

OLD:
```
</a> , 2011.)
```
NEW:
```
</a>, 2011.)
```
Evidence: Stray space.

## DUP 34 41
KEEP 41 (post 8543779916077558819) / DELETE 34 (post 6418535321592034405)
Reason: Bare embed of the 60-second video oOL2d-5-pJ8 (alive), no text. #41 now explains the paradox and its resolution. The same video is also in pd6#7 (5942226334986372394), also a bare embed: suggest deleting that one too; pd6#5 (comment, own story) stays.

## DUP 37 pd2#20
KEEP pd2#20 (post 8473676034104562976) / DELETE 37 (post 4318517596031293956)
Reason: Bare embed of the video Y6RjjaEy59I (alive), no text. The published Greek pd2#20 states the grandfather paradox and the proposed answers. The same video is also in pd6#8 (4030203043848181271), bare embed: suggest deleting it too.

## DUP 38 pd2#22
KEEP pd2#22 (post 2089744446208676009) / DELETE 38 (post 5503930627627033828)
Reason: Bare embed of the video d1tn56vWU_g (alive), no text; pd2#22 is a full Greek article. The same video is also in pd6#6 (3988517455940285746), bare embed: suggest deleting it too.

## DUP 39 pd1#37
KEEP pd1#37 (post 7703388494715925545) / DELETE 39 (post 3839851697889274085)
Reason: Bare embed of the video faQBrAQ87l4 (alive), no text; pd1#37 is a full Greek article (pd3#5 and #19 also exist).

## DUP 40 pd2#4
KEEP pd2#4 (post 6136538534171369240) / DELETE 40 (post 3357053328318960771)
Reason: Only a picture with an English text (one envelope holds twice the other, you open one and find $100, would you switch?), without solution. pd2#4 has the same question with 500 euro, the expected value 5N/4 and the resolution.

## DUP 42 3611141393141959609 (batch-less, labels Γρίφοι/Λογική)
KEEP 3611141393141959609 (batch-less, labels Γρίφοι/Λογική) (post 3611141393141959609) / DELETE 42 (post 8097587643795047118)
Reason: «Το αίνιγμα του κουρείου του Lewis Carroll: Πού είναι το λάθος;», https://www.eisatopon.gr/2025/01/lewis-carroll_23.html, HTTP 200: the same story (Allen, Brown, Carr, 1894) in Greek with hint and correct solution. #42 is the English futilitycloset text and stops at «But what is the error?». Own check of the logic: with Carr out the allowed states are only those with Allen in, so there is no contradiction.

## DUP 47 6532002204390168399 (label Προβλήματα Φυσικής)
KEEP 6532002204390168399 (label Προβλήματα Φυσικής) (post 6532002204390168399) / DELETE 47 (post 6029189547865546270)
Reason: https://www.eisatopon.gr/2024/05/the-spool-paradox_22.html, HTTP 200: the same video WFuHB9C6DW8 and in addition a correct Greek text. #47 is the bare embed.

## DUP 48 4
KEEP 4 (post 2924056017038260547) / DELETE 48 (post 8939359187424350951)
Reason: The English text is sentence for sentence the text of pd4#4, which is in Greek. If #4 itself is deleted, the keeper is pd2#20 (8473676034104562976). Its picture (superposition «|alive>+|dead>», title «Solution to the Grandfather Paradox») is not explained anywhere in the post.

## TITLE 34: Παράδοξο των διδύμων σε 60 δευτερόλεπτα: Ποιος αδελφός γερνά λιγότερο; (βίντεο)
## TITLE 35: «Απόδειξη» ότι π = 0 από την ταυτότητα του Euler: Ποιο βήμα είναι λάθος;
## TITLE 36: Το κινέζικο δωμάτιο του Searle: Καταλαβαίνει ένα πρόγραμμα όσα γράφει; (βίντεο)
## TITLE 37: Παράδοξο του παππού σε 60 δευτερόλεπτα: Μπορούμε να αλλάξουμε το παρελθόν; (βίντεο)
## TITLE 38: Η γάτα του Schrödinger σε 60 δευτερόλεπτα (βίντεο στα αγγλικά)
## TITLE 39: Το ξενοδοχείο του Hilbert με τα άπειρα δωμάτια σε 60 δευτερόλεπτα (βίντεο)
## TITLE 40: Δύο φάκελοι, στον έναν βρήκατε 100 δολάρια: Συμφέρει να πάρετε τον άλλο;
## TITLE 41: Παράδοξο των διδύμων: Γιατί γερνά λιγότερο εκείνος που ταξιδεύει και επιστρέφει;
## TITLE 42: Παράδοξο του κουρείου του Lewis Carroll (1894): Μπορεί ο Καρ να βγει από το μαγαζί;
## TITLE 43: Παράδοξο του Hooper: Πώς ένα ορθογώνιο 10×3 δίνει δύο άλλα με εμβαδόν 32;
## TITLE 44: Παράδοξο του Portal: Πύλη πέφτει σε ακίνητο κύβο, με ποια ταχύτητα βγαίνει;
## TITLE 45: Πύλες του Portal: Τι γίνεται αν μια πύλη σταματήσει στη μέση ενός κύβου;
## TITLE 46: Δύο τρίγωνα 5×12 από τα ίδια κομμάτια: Πού πήγε το ένα τετραγωνάκι;
## TITLE 47: Παράδοξο του καρουλιού: Προς τα πού κυλά όταν τραβάμε το νήμα; (βίντεο)
## TITLE 48: Παράδοξο του παππού: Τι αντίφαση κρύβει μια αλλαγή στο παρελθόν;
## TITLE 49: Παράδοξο Peirce–Putnam: Όταν κόβουμε ένα τμήμα, πού πηγαίνει το σημείο της τομής;

## UNVERIFIED
(none)

## NOTES
- #44 and #45 are two different videos with different questions: keep both. The contents were read in third-party caption transcripts (rosetta.to), not on YouTube itself (watch pages refused scripts); all nine embeds answer in oembed.
- #46 is not the same as pd4#1 (triangle 10×12 with a visible gap of 2 squares, i.e. the same Curry pieces doubled) nor as pd1#3 (13×5): different picture and no visible gap. Keep.
- #43 is the only Hooper post of the blog. The picture is right.
- #49: the original archive.org link carried a reader's e-mail address in a tracking URL; it is live now, so this edit should go first.
- Post 6532002204390168399 (kept instead of #47, outside this batch) still has the English title «Φυσική: The Spool Paradox» and ends with the question «Γιατί η διαφορά;». Suggested title: «Παράδοξο του καρουλιού: Προς τα πού κυλά όταν τραβάμε το νήμα; (βίντεο)». Suggested answer: «Για γωνία θ του νήματος με το οριζόντιο δάπεδο, το καρούλι κυλά προς το μέρος μας όταν συν θ > r/R και αντίθετα όταν συν θ < r/R (r η ακτίνα του τυλίγματος, R η ακτίνα του καρουλιού). Όταν συν θ = r/R, η ευθεία του νήματος περνά από το σημείο επαφής και το καρούλι δεν κυλά.» Source: https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/28.21.html «for all angles where cos θ exceeds r/R, α is positive … For the angle whose cosine equals r/R … the drum slides».
- pd6#6, #7, #8 are bare embeds of the same videos as #38, #34, #37 (see DUP).

## DESC
- 34: Σύντομο βίντεο του βρετανικού Ανοικτού Πανεπιστημίου, στα αγγλικά, για το παράδοξο των διδύμων.
- 35: Από την ταυτότητα του Euler μια σειρά βημάτων καταλήγει στο π = 0· δείχνουμε ποιος κανόνας δυνάμεων δεν ισχύει για τους μιγαδικούς.
- 36: Το νοητικό πείραμα του John Searle (1980) για το αν ένα πρόγραμμα μπορεί να καταλαβαίνει γλώσσα, με σύντομο βίντεο στα αγγλικά.
- 37: Σύντομο βίντεο του βρετανικού Ανοικτού Πανεπιστημίου, στα αγγλικά, για το παράδοξο του παππού.
- 38: Σύντομο βίντεο του βρετανικού Ανοικτού Πανεπιστημίου, στα αγγλικά, για τη γάτα του Schrödinger.
- 39: Σύντομο βίντεο του βρετανικού Ανοικτού Πανεπιστημίου, στα αγγλικά, για το ξενοδοχείο του Hilbert.
- 40: Ο ένας φάκελος έχει διπλάσια χρήματα από τον άλλο και στον πρώτο βρίσκετε 100 δολάρια: κρατάτε ή αλλάζετε;
- 41: Γιατί ο δίδυμος που ταξιδεύει γερνά λιγότερο, παρότι για εκείνον κινείται η Γη: η εξήγηση με αριθμητικό παράδειγμα και βίντεο.
- 42: Το πρόβλημα του Lewis Carroll με τους τρεις κουρείς και τον συλλογισμό που φαίνεται να απαγορεύει στον Καρ να βγει.
- 43: Ορθογώνιο με εμβαδόν 30 κόβεται σε τέσσερα κομμάτια που μοιάζουν να δίνουν εμβαδόν 32: από πού βγαίνουν οι δύο μονάδες.
- 44: Μια κινούμενη πύλη του παιχνιδιού Portal πέφτει σε ακίνητο κύβο: βγαίνει χωρίς ταχύτητα ή εκτοξεύεται; Με βίντεο στα αγγλικά.
- 45: Δύο ερωτήματα για τις πύλες του Portal: μια πύλη που σταματά στη μέση ενός κύβου και ένας κύβος κλεισμένος ανάμεσα σε δύο πύλες.
- 46: Δύο φαινομενικά ίδια τρίγωνα 5×12 από τα ίδια κομμάτια, αλλά το ένα έχει ένα τετραγωνάκι παραπάνω: η εξήγηση με τις κλίσεις.
- 47: Βίντεο στα αγγλικά για το καρούλι που αλλάζει κατεύθυνση ανάλογα με τη γωνία με την οποία τραβάμε το νήμα.
- 48: Το παράδοξο του παππού και το λογικό πρόβλημα που δημιουργεί ένας ταξιδιώτης του χρόνου όταν αλλάζει το παρελθόν.
- 49: Αν κόψουμε ένα ευθύγραμμο τμήμα σε ένα σημείο, γίνεται το σημείο δύο; Το ερώτημα του Putnam και η απάντηση με τους πραγματικούς.
